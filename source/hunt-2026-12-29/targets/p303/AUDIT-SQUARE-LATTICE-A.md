*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text, except that three paragraphs of Section 4 follow replacement texts from its first audit (see Section 1 of this report). No human has checked it. The object is the audited version of `SQUARE-LATTICE.md` (sha256 `4cd3a536...`), Sections 0 to 4 and 11; "the note" and "the text" mean this version. The finding M1 and the remarks R1 to R10 are carried out in the published version (R1 with a small change of wording). Section 4 was read a second time by another auditor, see `AUDIT-SQUARE-LATTICE-E.md`. In the published version of [T1] = `GENERIC-SIMPLICITY.md` three pointers were added on 30 December 2026, so its sha256 is no longer the one given here. sha256 of the original report: `0a8f6fd4966cac4c0f43d6acceffd8ed336966c66d77a3971786381fc977a26c`.*

# Audit A of `SQUARE-LATTICE.md`: Sections 0 to 4 and 11 (Theorems B and C, Theorem A from C and D)

30 December 2026. Written by an AI agent; no human has checked this report.

Object: the audited version of `SQUARE-LATTICE.md`, 112585 bytes, sha256 `4cd3a536c195deb572e683c459e300c59534e11e628c5eb2f7376ec5bbce6c8b`. Quoted note [T1]: `GENERIC-SIMPLICITY.md`, sha256 `ca6b9b4b6a9b2420e42e9077804a7d260237a818db1795307cb047b5d7691da9`. I checked both hashes.

## 1. Verdict

**Part A as a whole: VALID WITH MINOR FIXES.**

- There is one finding, M1 (Section 2 below): in 4.4, paragraph "Uniformity", the reason for one step is missing. I give the reason; the repair is complete. No statement, formula or constant changes.
- With this addition Theorem C is proved. Theorem B is proved as it stands.
- My findings F1 to F7 on an earlier version are carried out correctly.
- Theorem A follows from Theorems C and D. Theorem D itself (Sections 5 to 10) is not part of this audit.
- The fold point defined in Section 0 is exactly what Theorem C uses and exactly what the proof of Lemma 10.2 (Section 10.4) delivers.
- Section 11 lists every computer calculation that a proof uses. There are two. I confirmed both with my own programs, the second one also without reduction modulo a prime.
- Ten further remarks (R1 to R10, Section 8) concern wording only.

| Statement | Verdict | See |
|---|---|---|
| Section 0: definitions, plan | VALID | R8 |
| Section 1 with [T1, 3.1, 3.2] for d = 4 | VALID | |
| Lemma 2.1 with the new Supplement | VALID | |
| Theorem B | VALID | |
| 3.1 normal form, (3.1), (3.2) | VALID | |
| 3.2 A_2 stratum, 16 pieces, A_3^- points | VALID | R9 |
| 3.3 no other critical point on the level | VALID | |
| 3.4 three independent vectors | VALID | |
| 4.1 the cone D | VALID | |
| 4.2 local form (4.1), formulas for $`b_j`$, Submersions | VALID | R1, R3 |
| 4.3 meridian lemma | VALID | R5 |
| Corollary 4.1 and its continuation along a piece | VALID | R6 |
| 4.4 Uniformity | **VALID WITH MINOR FIXES** | **M1** |
| 4.4 formulas (4.3), (4.4) | VALID | R4 |
| 4.5 exact zeros (4.5), constants, determinants | VALID | R2, R7 |
| 4.6 end of the proof | VALID | |
| **Theorem C** | **VALID WITH MINOR FIXES** | M1 |
| **Theorem A, given Theorem D** | **VALID** | |
| Section 11 | VALID | R10 |

**How independent this check is.** The passages for F1 to F6 are almost word for word the replacement text of my first audit. For "Submersions" (4.2), "Near the critical values" (4.3) and "Uniformity" (4.4) I am therefore not a second reader. M1 shows the danger: the missing reason was already missing in my own replacement text. I derived these three paragraphs again and tested them in new ways, but somebody else should read them. The proof of (4.5) has a new first half, written by the author; that half I checked as a second reader.

## 2. Finding M1 (Section 4.4, "Uniformity")

**Place.** "For |eps| < eps_1(lambda) it is the Y of Corollary 4.1 and lies in D".

**What is wrong.** No reason is given that the two definitions of Y agree. In 4.3, Y is a Laurent coefficient on a small circle whose size depends on the coin, hence on $`\lambda`$. In 4.4, Y is defined on $`|\sigma|=\rho`$, and the paragraph excludes poles of N only for $`\rho/2\le|\sigma|\le2\rho`$. A pole of N between the two circles, on one of the six sheets, could make the two coefficients different. The obvious argument "$`J_0`$ dominates in the splitting $`\varphi\oplus\varphi^\perp`$" is not sufficient: for fixed $`\lambda`$ and $`\sigma\to0`$ also $`J_1^{(1)}`$ and $`J_2^{(1)}`$ grow like $`\sigma^{-1/6}`$.

**How serious.** Minor. The claim is true and the proof is short. It is needed for step 10 in the table of Section 4.

**Replacement text** for "For |eps| < eps_1(lambda) it is the Y of Corollary 4.1 and lies in D":

```text
For |eps| < eps_1(lambda) it is the Y of Corollary 4.1 and lies in D, because M is invertible on the whole six-fold cover of
K|eps|^{3/2} <= |sigma| <= 2rho for 0 < lambda < lambda_0 (K large), so that the circle |sigma| = rho can be shrunk to a circle
used in 4.3. Proof: with y = lambda(1+t), T_j = int t^j(sigma+eps t-4t^3-t^4)^{-1/2}dt (so T_0 = J_0^(1)) and
Phi_lambda = Phi(0,lambda),
 sum_j b_jJ_j = lambda^{-1}(b_0+lambda b_1+lambda^2b_2)T_0 + (b_1+2lambda b_2)T_1 + lambda b_2T_2.
Here T_1, T_2 are bounded and T_0 = sigma^{-1/6}x_0(1+small). Let b(y) be the numerator before the higher J_j are reduced; the
reduction changes b(y) by terms h'P+hP'/2. If sigma = eps = 0, then P = P' = 0 at y = lambda, so
b_0+lambda b_1+lambda^2b_2 = b(lambda) = kappa_0(1+O(lambda))Phi_lambda Phi_lambda'^*. In general this holds up to
O(lambda^3(|sigma|+|eps|)). Hence, with respect to Phi_lambda and a complement, the first diagonal entry of M is
lambda^{-1}kappa_0T_0(1+O(lambda))+O(1), the off-diagonal blocks are O(1), and the last block is delta_0+O(lambda). By the Schur
complement M is invertible for small lambda.
```

**Check of the replacement text.**

- $`b(\lambda)`$ has rank one: it is $`\kappa_0(1+O(\lambda))`$ times the spectral projection at the critical point $`y=\lambda`$.
- The $`b_j`$ are holomorphic in $`(s,C)`$; $`s`$ changes by $`\lambda^4(\sigma-\varepsilon)`$ and $`v`$ by $`\lambda^3\varepsilon`$. This gives the error term. Multiplied by $`\lambda^{-1}T_0`$ it is $`O(\lambda^2)`$, because $`|\varepsilon||\sigma|^{-1/6}\le|\varepsilon|^{3/4}`$ for $`|\sigma|\ge|\varepsilon|^{3/2}`$.
- On the complement $`b_1`$ is $`O(\lambda)`$, and $`\delta_0`$ is invertible since $`\mathrm{Re}\,\delta_0\ge\frac12`$.
- The same holds for $`N'`$. So $`N'N\,dm`$ is holomorphic between the two circles, and its six-fold loop integral does not depend on the circle or on the level coordinate.

**Numerical test** (`shrink.py`, `shrink2.py`; evidence, not proof). In three random models with the exact structure (4.1) near an A_3^- point, with $`\lambda`$ from 0.2 to 0.001, I computed Y on circles from $`|\sigma|=0.5`$ down to $`10^{-7}`$. Y was the same on all circles up to a relative difference of $`6\cdot10^{-20}`$, and $`|N|<3`$. At $`|\sigma|=10^{-7}`$ the off-diagonal blocks have size 50 to 136 in the splitting $`\varphi\oplus\varphi^\perp`$, but only 3 to 9 in the splitting of the replacement text.

I looked for other places where an object is defined on one domain and used on another (4.3; Y along the piece A; $`S_{ij}(\varepsilon)`$ on $`|\sigma|=\rho`$; the identity theorem in $`\varepsilon`$). I found no further case.

## 3. Changes against the earlier version

I compared Sections 0 to 4 word by word. The changes are exactly those listed in Section 13 of the audited version. The statements of Theorems A to D and the definitions of G, fold point and fold face are unchanged.

| Place | Carries out | Result of the check |
|---|---|---|
| Supplement to Lemma 2.1 | (needed in 6.1, 6.6) | Correct. $`(zD(k-i\eta v)C)^{-*}=\bar z^{-1}D(k+i\eta v)C`$ for unitary C, and $`1/\bar z`$ is near $`z_0`$. |
| 3.4, odd coordinates | F7 | Correct. $`PCP=C`$ makes the phase even in k, so the splitting lemma has an equivariant version. |
| 4.2, $`X^2+P(Y)`$ without unit factor | F7 | Correct. |
| 4.2, $`b_j`$ with $`\kappa_0=i\,\mathrm{Jac}/(4\pi)`$ | F2 | Correct. Factor $`1/(4\pi^2)`$ from dk, i from the pole, $`\pi P^{-1/2}`$ from the X-integral. See R3. |
| 4.2, Submersions | F1 | Correct. $`(1-U)\psi=i(\xi.V)\varphi\ne0`$; $`H=\psi\varphi^*+\varphi\psi^*`$ gives $`d\delta\ne0`$; $`H=\psi\psi^*`$ gives $`dv=0`$, $`du=\lvert\psi\rvert^4`$. |
| 4.3, $`N'(\sigma;\delta)=N(\bar\sigma;\bar\delta)^*`$ | F5 | Correct. |
| 4.3, Near the critical values | F4 | Correct. N is bounded uniformly in s and $`\theta`$ for small $`\lvert\delta\rvert`$. See R5. |
| 4.4, $`\kappa_0`$ in $`\nu,\mu',\hat\chi`$ and N | F2 | Correct. (4.3) derived again by the Schur complement. |
| 4.4, Uniformity, formula for Y | F3 | Correct, except for the missing reason M1. The factor $`1-e^{i\pi n/3}`$ also holds with the terms $`d_l\sigma^l`$. |
| 4.5, exact zeros | F6 | Correct. The argument is given in short below this table. |

**The new proof of (4.5) in short.** The curve $`\gamma`$ encloses exactly two branch points, because P has no real zero for $`\mathrm{Im}\,\sigma>0`$, two of the three small zeros lie in the upper half plane, and the fourth zero has imaginary part about $`-\mathrm{Im}\,\sigma/64`$. The half circle contributes 0, $`\pi`$ and the divergent term removed by the finite part. So $`J_0,\ J_1+\pi,\ J_2`$ are periods over one cycle of the vanishing A_2-lattice. The three leading coefficients of $`X_0`$ are $`x_0,\ x_0e^{i\pi/3},\ x_0e^{2\pi i/3}`$ with $`\arg x_0=-\pi/6`$; this gives the table for T. The three steps (1), (2), (3) and the bilinear expansion then give all eight zeros and both relations $`S_{12}=-\pi S_{02}`$, $`S_{13}=-\pi S_{03}`$. All ten are used in the formulas for $`G_{ij}`$.

## 4. The proof of Theorem C from beginning to end

Let U be a component of G with a fold point $`C_0`$ in its closure, and suppose $`\Delta\equiv0`$ on U.

| Step | Statement | What is used |
|---|---|---|
| 1 | R(C) is in the cone D for all C in U | R is Hermitian; 4.1 |
| 2 | One may replace C by $`\bar C`$ (sign of $`X^2`$) | $`R(\bar C)=\overline{R(C)}`$; G, D and fold points are invariant; the sign is constant on each piece of 3.2 |
| 3 | Local form (4.1) near $`(z_0,C_0)`$ | type A_2 with simple eigenvalue; 3.3 (no other real or non-real singular point and no double eigenvalue on this level); Lemma 2.1 away from m; versal unfolding |
| 4 | $`\{\delta>0\}`$, $`\{\delta<0\}`$ are half balls contained in G, and U contains at least one of them | Submersions (needs $`\varphi_E\varphi_N\ne0`$); all other parts of the definition of fold point; compactness of the torus |
| 5 | (4.2): $`R=H(\delta)+\int N'N\,dm`$ with H holomorphic at $`\delta=0`$ | [T1, 3.1] near the other levels, which are levels of single non-degenerate critical points; Lemma 2.1 with Supplement elsewhere. Non-real critical points do not matter, even if their level lies on the circle |
| 6 | Four turns of $`\delta`$ change R into $`R-12\pi iY(\delta)`$ | homogeneity of $`J_j`$; $`J_0\ne0`$; $`\mathrm{Re}\,\delta_0\ge\frac12`$ from $`2\,\mathrm{Re}\,M\ge1`$; the bound near the two critical values |
| 7 | Corollary 4.1: Y is in D near $`C_0`$ | steps 1, 4, 6; D is closed, a cone, and given by polynomial identities |
| 8 | Y is in D near the whole piece A of the A_2 stratum that contains $`C_0`$ | 3.1, 3.2 (16 connected pieces); 3.3 at every point of A; Y does not depend on coordinates (six-fold loop integrals); identity theorem |
| 9 | Near a symmetric A_3^- coin $`C_3`$, A contains the branch $`\lambda>0`$ of $`u=6\lambda^2,\ v=-8\lambda^3`$ | last sentence of 3.2; the A_2 stratum has two branches there; $`Y\to-Y`$ exchanges them |
| 10 | $`Y(\lambda,\varepsilon)`$ is in D for $`\lvert\varepsilon\rvert<\varepsilon_0`$, $`0<\lambda<\lambda_0`$ | (u,v) is a submersion; Uniformity **with M1**; identity theorem in $`\varepsilon`$ |
| 11 | (4.3), (4.4) | Schur complement with weights; terms with $`n\equiv0`$ mod 6 drop out |
| 12 | (4.5), $`p\ne0`$, $`c\ne0`$ | monodromy of the A_2-lattice; ball arithmetic for p and c |
| 13 | At $`C_3`$: $`\langle\xi_0,\nu\rangle=0`$, $`h=\pi\lvert\nu\rvert^2>0`$, and $`\eta',\mu',\hat\chi`$ are independent | $`PCP=C`$; 3.4 |
| 14 | Y has eigenvalues of exact orders $`\lambda^6,\lambda^6,\lambda^8`$ and $`O(\lambda^{10})`$, the first two of opposite sign; so Y is not in D. Contradiction | steps 10 to 13 for one fixed small $`\varepsilon\ne0`$ and $`\lambda\to0`$ |

Nothing from Sections 5 to 10 is used, and Theorem B is not used.

**Fold point: used and delivered.** $`C'`$ is the coin in the proof of Lemma 10.2 (Section 10.4).

| Part of the definition in Section 0 | Used in step | Delivered in 10.4 by |
|---|---|---|
| all eigenvalues of D(k)C simple for real k | 3, 4, 5 | $`C'\in M^0`$, property (M3) |
| exactly one degenerate critical point | 4, 5 | $`C'\notin G`$ gives at least one if no two levels coincide; the choice of $`C'`$ by Lemma 10.3(d) and dim P = 9 gives at most one |
| it is of type A_2 | 3, 6 | Lemma 10.3(c) |
| $`\varphi_E\varphi_N\ne0`$ | 4, 8 | first paragraph of 10.5 |
| all critical levels different | 4, 5 | the assumption at the start of the paragraph "Two levels coincide" |
| $`C_0`$ in the closure of the component | 4, 7 | $`C'\in\mathrm{bd}\,K`$ and $`K\cap U`$ is dense in K |

So a component without a fold face has no such $`C'`$, and this is the only way in which Section 10 uses the word "fold". The match is exact.

## 5. Theorem A from Theorems C and D

1. G is open and has full Haar measure ([T1, 3.2]; I read the proof again for d = 4). It is an open subset of a manifold, so it has countably many components, and each is open and connected.
2. R is real-analytic on G ([T1, 3.1]). $`\Delta`$ is a polynomial in the entries of R, so it is real-analytic on G.
3. By C and D, $`\Delta\not\equiv0`$ on every component. The zero set of a real-analytic function that is not identically 0 on a connected manifold is a null set. Haar measure has a smooth positive density.
4. The complement of G and countably many null sets form a null set. Outside it $`\Delta(C)\ne0`$, and R(C) is Hermitian, so R(C) has four different eigenvalues.

[T1] asks for at most one critical point for each z. The text asks for different levels $`w=z^2`$ modulo $`(k+(\pi,\pi),-z)`$. These are the same condition, because the partner of a point at level z has level $`-z`$.

## 6. Constants of 4.5

`code/square-lattice/foldball.py` runs in 0.4 s and prints the values of the text. My program `sij_own.py` uses 300 bits and takes the regular parts of the $`J_j`$ from the monodromy argument.

| | author (256 bits) | own (300 bits) |
|---|---|---|
| p | $`9.9067301104301855942\cdot10^{-5}`$, radius $`4\cdot10^{-26}`$ | the same, radius $`5\cdot10^{-30}`$ |
| c | 0.30176172191726691320, radius $`5\cdot10^{-21}`$ | the same, radius $`5\cdot10^{-27}`$ |
| zeros of (4.5) | below $`10^{-70}`$ | below $`10^{-87}`$ |

So $`p\ne0`$ and $`c\ne0`$. A third calculation uses neither an expansion in $`\varepsilon`$ nor the lattice: I integrated $`J_0,J_1,J_2`$ numerically and continued them six times around $`|\sigma|=\rho`$ for six pairs $`(\varepsilon,\rho)`$ with $`\varepsilon`$ from $`-0.4`$ to 0.5. The eight zeros are below $`10^{-39}`$, $`S_{12}/S_{02}=S_{13}/S_{03}=-\pi`$ to at least 28 decimals, and $`S_{02}/\varepsilon^3`$ tends to p linearly in $`\varepsilon`$.

## 7. Section 11

**The list is complete.** I searched the whole text for programs, calculations and numerical values. Only (1) $`p\ne0`$, $`c\ne0`$ and (2) $`d(\pi)\ne0`$ enter a proof. The other finite calculations (spectrum of the cuboctahedron graph in 5.2, state diagram in 6.4, determinant in 8.5, octahedron products in 10.2) are small and are done by hand. All programs named in Section 11 exist in the two folders.

**`code/square-lattice/type4.py`** does what the text says. It gives the printed output for P = 1000033, 998244353 and 20000033.

**The conclusion modulo a prime is legitimate:**

- P is a prime with $`P\equiv1`$ mod 4, so $`i\mapsto g`$, $`g^2=-1`$, is a ring homomorphism from $`\mathbb Z[i]`$ localised at $`(P,i-g)`$ to $`\mathbb F_P`$. All data lie in this ring: the denominators of the parameters are prime to P, and $`\det(T-i)`$ is invertible mod P (otherwise the program stops). The factor $`6912=2^8\cdot3^3`$ between $`4I^3-J^2`$ and $`g_2^3-27g_3^2`$ is a unit.
- Division by the monic polynomial $`w^4(w-1)^4`$ commutes with the reduction. $`D_\pi`$ has degree at most 12, and its reduction has degree 12 and is squarefree. So the discriminant of $`D_\pi`$ as a polynomial of degree 12 is not 0 mod P, hence not 0.
- One point $`\pi`$ is enough, because $`d`$ is real-analytic on the connected manifold $`(0,1)\times\mathbb R^6`$. If the degree of $`D_\pi`$ drops for some $`\pi`$, a multiple zero still gives $`d(\pi)=0`$, so the use in Lemma 10.3(b) is right.

**Without a prime:** `type4_exact.py` repeats the calculation exactly over $`\mathbb Q(i)`$, with $`p_C`$ taken from a determinant of polynomials and with both eliminations. C is unitary and $`C\varphi=\varphi`$ exactly, $`\deg I=8`$, $`\deg J=12`$, $`\mathrm{Disc}=w^4(w-1)^4D`$ with $`\deg D=12`$, $`D(0)D(1)\ne0`$, $`\gcd(D,D')=1`$, $`\mathrm{disc}(D)\ne0`$.

## 8. Remarks on the wording

None of them affects a proof. The blocks contain replacement text in the notation of the source file.

**R1 (4.2, sentence on the unfolding parameters).** "the other parameters depend on C only after a further shift of sigma, s by a function of C" is ambiguous. Meant is:

```text
(versal unfoldings; delta, resp. u and v, depend on C only; sigma, resp. s, is the phase s of z plus a function of C, so it is
a level coordinate, holomorphic in (z,C), with non-zero z-derivative)
```

**R2 (4.5, before the table for T).** The table follows from leading terms only because a cycle is determined by the leading coefficient of its period. Add:

```text
A cycle of the lattice is determined by the leading coefficient of its period X_0, because x_0 and x_0 e^{i pi/3} are independent
over R; T multiplies this coefficient by e^{-i pi/3}. (arg x_0 = -pi/6: wrap the contour around the root of 1-4t^3 in the lower
half plane.)
```

**R3 (4.2, formulas for $`b_1,b_2`$).** The dots contain more than terms that vanish at the base point, because the Jacobian depends on Y:

```text
If Jac(0,Y) = Jac(1+c_1Y+c_2Y^2+...), then at the base point b_1 contains also kappa_0c_1 phi phi'^*, and b_2 also
kappa_0c_1(phi psi'^*+psi phi'^*)+kappa_0c_2 phi phi'^*. In (4.3) these terms have higher weight.
```

**R4 (4.4, formula (4.4)).** $`A_3`$ is not defined. For the index 3 only an order is claimed and used:

```text
(A_3 = the coefficient of f_3, of weight >= 3; for i = 3 or j = 3 formula (4.4) means G_ij = O(lambda^{4+w_i+w_j}))
```

**R5 (4.3, end of "Near the critical values").** Say why the inner integral returns to itself although the contour passes through two singular points:

```text
For fixed s the integrand is analytic in e, and it is bounded; so the integral over the inner part is analytic in e and returns
to its value when e makes one turn.
```

**R6 (after Corollary 4.1).** "Y is in D near all of A" is a statement on germs. Add: "(Y is a germ at a pair (coin, A_2 point); the set of pairs in A where this germ lies in D is open and closed.)"

**R7 (4.5, first paragraph).** "contain a constant factor and are linear terms" refers to a sentence of an earlier version that no longer exists. Write "contain a constant factor and do not contribute (4.4)".

**R8 (Section 0, fold point).** Critical points are counted modulo $`(k+(\pi,\pi),-z)`$; this is said only in Section 1. Add "(points modulo (k,z) ~ (k+(pi,pi),-z), see Section 1)".

**R9 (3.2).** "is modulo T^6 a product of intervals and has exactly 16 connected pieces" should be "is modulo T^6 a disjoint union of 16 products of intervals".

**R10 (names).** The names of the quoted note [T1] and of the folders of programs in the audited version do not agree with the names of the files. One program of the author is not mentioned in the text; it is not used in a proof.

## 9. Second derivation of the most critical step

I still consider 4.3 the most critical step of this part. This is my second proof from the first audit; it applies to the present text without change. It uses unitary coins only, so there is no moving contour. Let $`\delta`$ be real and $`e=|\delta|^{1/4}`$.

1. *Outer region* $`\Lambda|\delta|^{3/2}\le|\sigma|\le r`$. By homogeneity and the Schur complement $`N^*N\,dm/d\sigma=\sum_{n,k\ge0}c^\pm_{n,k}|\sigma|^{n/6}(\delta|\sigma|^{-2/3})^k`$, absolutely convergent. Integration term by term gives a power series in $`\delta`$ (upper end), a power series in $`e`$ (lower end), and exactly for $`n=4k-6`$ the term $`\delta^k(\log r-\log\Lambda-\frac32\log|\delta|)`$.
2. *Inner region* $`\sigma=e^6s`$, $`|s|\le\Lambda`$. N is bounded and analytic in $`e`$, so the integral is a power series in $`e`$.
3. Hence on each side of the fold, with the same analytic Y,
```math
R=H(\delta)+A_\pm(|\delta|^{1/4})-\tfrac32\log|\delta|\;Y(\delta).
```
Four turns leave $`|\delta|^{1/4}`$ unchanged and add $`8\pi i`$ to the logarithm: $`R\to R-12\pi iY`$.
4. Corollary 4.1 follows directly. If a polynomial identity $`f(R)=0`$ holds on one side, then $`f(H+A_\pm+tY)=0`$ for all t, because $`\log e`$ is transcendental over the convergent Laurent series in $`e`$. So $`Y=\lim(H+A_\pm+tY)/t`$ is in D.

The zeros (4.5) also have two proofs: the one in the text, and the one of my first audit by flat sections of the Picard-Fuchs system.

## 10. Attempts to break the statements

This is numerical evidence, not proof. Only the two calculations of Sections 6 and 7 are part of the proof.

| Statement | Test | Result |
|---|---|---|
| (4.1) and the meridian lemma 4.3 | The integral $`\int_{-r}^{r}N^*N\,d\sigma`$ of (4.2) computed on both sides of the fold, at 60 + 60 values of $`\delta`$, for a random fold coin that has a non-real critical level at distance $`2.4\cdot10^{-5}`$ from the circle. The coefficients of $`\delta^k\log\lvert\delta\rvert`$ are fitted and compared with $`-\frac32Y`$ (Section 9). | (4.1) holds up to $`10^{-72}`$. No such term for k = 0, 1, 2. For k = 3, 4, 5 the relative differences are $`6\cdot10^{-27}`$, $`5\cdot10^{-20}`$, $`2\cdot10^{-13}`$ on both sides. |
| the same | another random fold coin (first audit) | $`2\cdot10^{-26}`$, $`9\cdot10^{-19}`$, $`5\cdot10^{-12}`$ |
| 4.3, "Near the critical values" | four models with the structure (4.1), both signs of $`\delta`$, $`\theta`$ from 0 to $`8\pi`$, points up to $`10^{-12}`$ from the critical values | $`\sup\lvert N\rvert`$ tends to $`\lvert\delta_0^{-1}\rvert`$ for $`\delta\to0`$; $`\lvert J_0\rvert\ge3.5`$. For large $`\lvert\delta\rvert`$ N has peaks (up to 264), so "small" is necessary; the text says it. |
| step 5: a non-real critical level exactly on the circle does not matter | 110 fold coins (78 random seeds) with $`T_{00}`$ or $`x_1`$ tuned so that a pair of non-real critical points has its level exactly on the circle. Decay rate of the Taylor coefficients of M at a point next to this level. | M continues holomorphically through this level in all cases: the rate is 0.18 to 0.20, and without a singularity at most 0.23 is expected. The same test at the level of a real critical point gives 0.73 to 0.79. |
| (4.3), (4.4), (4.5) together | two models near an A_3^- point: Y computed directly from N and compared with the leading form in (4.4) | relative deviation $`6.0\cdot10^{-4}`$ and $`3.4\cdot10^{-4}`$ at $`\lambda=10^{-6}`$, proportional to $`\lambda`$. The constant in $`O(\lambda)`$ is large (about 600 and 340) because p is small. This is harmless, since $`\lambda\to0`$ for fixed $`\varepsilon`$. |
| conclusion of 4.6 | 16 generic fold coins, two in each of the eight pieces with $`\sigma=+1`$ (complex conjugation gives the other eight). Y computed from M itself for $`\lvert\delta\rvert`$ between $`6\cdot10^{-8}`$ and $`3\cdot10^{-6}`$, both signs of $`\delta`$ | Y has four different eigenvalues in all 32 cases. For $`Y/\delta^3`$ the first two have opposite signs and absolute values 0.31 to 90 and 0.045 to 0.33, the third has absolute value 0.0006 to 0.017, the fourth is proportional to $`\delta`$ and below $`1.2\cdot10^{-7}`$. |
| the same near symmetric A_3^- points | four real coins (first audit), $`\lambda`$ down to $`10^{-6}`$ for one coin and to $`10^{-5}`$ for the others | The eigenvalues scale like $`\lambda^6,\lambda^6,\lambda^8,\lambda^{10}`$, the first two with opposite signs. |
| 3.2 and 3.3 | 3000 random coins of the A_2 stratum: all zeros of Disc | The A_2 level is always a zero of order exactly 2. In ten cases a third level lies within $`10^{-9}`$; these coins are close to an A_3 coin, and the distance agrees with the local form. 10, 12, 14 and 16 levels on the circle occur (the double level counted twice). |
| Theorem A | 600 random coins (308 with r = 8, 143 with r = 10, 103 with r = 12, 23 with r = 14, 23 with r = 16) | R(C) has four different eigenvalues in each case. The five smallest gaps are 0.0033 to 0.0055 with error estimates below $`10^{-4}`$; the largest error estimate of all coins is 0.0025. |

I found no counterexample to any statement of this part.

## 11. Scope and files

I read Sections 5 to 10 only for the interface: what they use from Sections 1 to 4 and what they deliver to Theorem C. The text quotes the versal unfolding theorem, the splitting lemma, the Toeplitz-Hausdorff theorem, the monodromy of the A_2 singularity ($`T^2-T+1=0`$) and standard facts on plane curves. Their hypotheses hold where they are used.

My programs and their logs are in `checks/square-lattice-audit-a/`.
