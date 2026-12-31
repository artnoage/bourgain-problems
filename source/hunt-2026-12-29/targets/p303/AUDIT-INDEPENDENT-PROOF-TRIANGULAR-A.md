*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is `INDEPENDENT-PROOF-TRIANGULAR.md`, Sections 0 to 5 and 9. The report calls the first version of the text v1 and the final version of its author v2; the published text is v2 with the changes named in its first paragraph. Findings F1 and F3 and the order of the constants in F2 are repaired in v2; the optional additions (F2: overlaps, F4 and F5) are made in the published version. sha256 of the original report: `f7af804ba3639baab9c262d4a83b8e59fbedd2a105ef9f8eb3304ce5e6dc42d8`.*

# Audit by auditor A: Sections 0 to 5 and 9

Text under review: "The return operator of the three-direction coined walk on the plane has three different eigenvalues for almost every coin" (`INDEPENDENT-PROOF-TRIANGULAR.md`), an independent proof written by an AI agent.
Date of the audit: 30 December 2026.

## 1. Verdict

- **Final version (v2, sha256 dc60a477...): VALID.** Everything that Sections 0 to 5 and 9 claim to prove is proved as written. I found no gap and no error.
- **First version (v1, sha256 855af228...): VALID WITH MINOR FIXES.** Two places needed a small correction (F1 and F2 below). Neither put a result in danger, and both are corrected in v2.

This verdict covers my part only. Theorem 1 also rests on Proposition 9 (Section 6), on the continuity of $`R`$ at $`C_*`$ (Section 7) and on Theorem 2, which is stated in Section 0 and proved in Section 8. Auditor B judges those.

| Statement | v1 | v2 (final) |
|---|---|---|
| (1.1)-(1.4), formula for $`R`$ and symmetries | VALID | VALID |
| (2.1)-(2.3), invariants | VALID | VALID |
| Lemma 1 (a) and (b) | VALID (remark F3) | VALID |
| (3.1)-(3.5) | VALID | VALID |
| Lemma 2 | VALID | VALID |
| Lemma 3 | VALID | VALID |
| Lemma 4 | VALID | VALID |
| 5.1, (5.1)-(5.5) | VALID (remark F4) | VALID (remark F4) |
| Lemma 5 | VALID | VALID |
| Lemma 6 | VALID WITH MINOR FIXES (F1) | VALID |
| Lemma 7 | VALID | VALID |
| Proposition 8 | VALID WITH MINOR FIXES (F2) | VALID |
| Section 9: Theorem 1, given Proposition 9, Section 7 and Theorem 2 | VALID | VALID |
| **Part as a whole** | **VALID WITH MINOR FIXES** | **VALID** |

I write "minor fixes" only where a sentence is wrong as it stands. Where just an obvious half-sentence is missing, I list a remark and keep the label VALID. My part contains no corollaries.

## 2. What was read

- v1: the first version, 52484 bytes, sha256 855af2284d0663ffecce987a60fe78fca42a8b561943e26b75dd37972cf4db55. F1, F2 and F3 come from my first reading, before I was told that a second version exists. I fixed the complete list before I opened v2 or the diff.
- v2: the final version of the author, 55002 bytes, sha256 dc60a4773f4e8d4cc34b090b6da7cc08ab5e60dfae665a44a269c5c451e24ae3, and the word diff v1-v2.
- I read all of v1 once, my sections of both versions line by line, and Sections 6 and 7 of v2 for the interface.
- I did not open any other text on this question, the earlier proof in the public repository, the author's scripts, or any report of other agents that worked for the author. Nothing in this report comes from another text.

## 3. Findings

### F1. Lemma 6, formula (5.8): orientation of the Morse chart (minor)

- **Place (v1):** "With a real $`N`$ such that $`N^TH_0N=\epsilon`$ put $`Y=N^{-1}B\xi`$", and then (5.8).
- **What is wrong:** (5.8) is an oriented integral over $`\mathsf s\mapsto\chi_0(\mathsf s;p)`$. It equals the part of (5.5) over $`\Phi_1(\mathsf D)`$ only if $`\mathsf s\mapsto\mathsf K(\mathsf s,0)`$ preserves the orientation, that is, if $`\det N>0`$. If $`\det N<0`$, then (5.8) and the formula $`b(0,p)=-\pi J(0,p)\det E`$ have the wrong sign.
- **How serious:** harmless. Later only $`\varpi(p)\neq0`$ is used (Lemma 7), and this does not depend on the sign.
- **Corrected text:** "With a real $`N`$, $`\det N>0`$, such that $`N^TH_0N=\epsilon`$". This is always possible: replace $`N`$ by $`N\,\mathrm{diag}(1,-1)`$ if necessary, which does not change $`N^TH_0N`$.
- **v2:** repaired ("$`\det\mathsf N>0`$", "$`\det\partial_kY>0`$ for real arguments"). I confirmed the resulting value of $`b(0,0)`$, including its sign, numerically at 56 critical values (Section 9).

### F2. Proposition 8: order of the constants (minor)

- **Place (v1):** "with common $`\rho,\rho'`$ ... By Lemma 5 and compactness $`M^{-1}`$ extends to a bounded holomorphic function ... $`|p|<\rho'`$".
- **What is wrong:** the compactness argument runs over $`\{|\arg z-\theta_j|\ge\rho/2\}`$. So the radius in $`p`$ that it gives depends on $`\rho`$, and it can be smaller than the $`\rho'`$ that was fixed before. The moving end points $`\theta_{c,j}(p)\pm\rho`$ also need $`|\theta_{c,j}(p)-\theta_j|<\rho/2`$.
- **How serious:** harmless, one clause is missing.
- **Corrected text:** "By Lemma 5 and compactness, after decreasing $`\rho'`$ once more (so that also $`|\theta_{c,j}(p)-\theta_j|<\rho/2`$), ..."
- **v2:** repaired ("after decreasing $`\rho'`$ once more"). The condition in brackets then holds by continuity.
- **Remark, still not said in v2 (optional):** the local extensions from Lemma 5 agree on overlaps. Two overlapping discs with centres on $`S^1`$ have common points on the chord between the centres, so with $`|z|<1`$. There both extensions equal $`M^{-1}`$ for real $`p`$, and the identity theorem gives the rest.

### F3. Lemma 1(b): where the vector $`\gamma'(t)`$ lives (remark)

- **Place (v1):** "Solve $`C'(t)=h_{C(t)}(\gamma'(t))`$". Here $`\gamma'(t)`$ is tangent at $`\gamma(t)`$, but it is used at $`\Pi(C(t))`$ before $`\Pi(C(t))=\gamma(t)`$ is known.
- **Corrected text:** identify all tangent spaces of $`ℂ^3\times S^1`$ with $`ℂ^3\times ℝ`$.
- **v2:** repaired in exactly this way.

### F4. Section 5.1: size of $`𝒲`$ (remark)

- The implicit function theorem gives $`\vartheta`$ only locally. To glue the pieces one takes $`𝒲`$ so small that $`e^{i\vartheta(k)}\in B_0`$ for $`k\in 𝒲`$. Then each local function gives the only zero in $`B_0`$, so they agree on overlaps.
- The statement in the text is correct. **v2:** unchanged. A half-sentence could be added, but it is not necessary.

### F5. Section 0: list of textbook facts (remark)

- "Only textbook facts are used (Stokes, identity theorem, ...)" is not a complete list. The proof also uses the existence theorem for ordinary differential equations (Lemma 1), Fubini (Lemma 4) and the additivity of Newton polygons (Lemma 2). All are textbook facts. **v2:** unchanged. "among them" would make the sentence exact.

There are no other findings. Since there is no gap, there was nothing for me to repair beyond the texts above.

## 4. What was checked, in six groups of questions, (a) to (f)

Everything below was derived again by hand. Polynomial identities were also checked with exact computer algebra (37 of 37 correct).

**(a) Section 1.**
- With $`\hat\psi(k)=\sum\psi(x)e^{ik\cdot x}`$ a shift by $`v_j`$ is multiplication by $`e^{ik\cdot v_j}`$, so $`D(k)`$ is right, and $`PU^nP`$ is the mean of $`(D(k)C)^n`$.
- First return: induction on $`n`$; $`P(QU)^nP=0`$ for $`n\ge1`$. So $`M=1+MA`$, with the factors in this order.
- (1.2) gives $`\mathrm{Re}\langle M\phi,\phi\rangle\ge\frac12\|\phi\|^2`$, hence $`\|M^{-1}\|\le2`$. So $`A`$ is bounded, and the series for $`R`$ converges. The bound $`R\le1`$ is not needed in my part.
- $`\int M^{-1}dm=M(0)^{-1}=1`$, so $`\int A^*A\,dm=1-1-1+\int(M^{-1})^*M^{-1}dm`$, which is (1.3).
- $`R(ECF)=F^*R(C)F`$: $`1-zDECF=F^*(1-zFDE\,C)F`$, $`FDE=\zeta D'`$, $`\zeta^3=\det(EF)`$. Any of the three cube roots works, because $`𝕋`$ contains the scalar cube roots of unity. The phase $`\zeta`$ only rotates the circle.

**(b) Section 2 and Lemma 1.**
- (2.1) and (2.2) follow from the row and column sums and from $`C_{01}C_{10}=c_0c_1-\delta\bar c_2`$.
- Lemma 1(a): the condition on $`(w,\mu)`$ is correct. All cases are covered. If $`w=0`$, then $`\mu=0`$. If no $`w_j`$ vanishes, then $`\prod(q_j+s)=\prod(q_j-s)`$ with nonnegative factors, which is impossible for $`s\ne0`$. If exactly one $`w_i`$ vanishes, row $`i`$ is trivial. If exactly two vanish, the column $`j`$ with $`w_j\ne0`$ is trivial. The last two cases give $`s=0`$.
- Lemma 1(b): the solution stays in $`\Pi^{-1}(\gamma([0,1]))`$, a compact subset of $`\{s\ne0\}`$, so it exists on the whole interval. Any metric works, and $`\gamma`$ may be piecewise $`C^1`$. The sign of $`s`$ is constant because $`s`$ is continuous and $`4s^2=S>0`$.

**(c) Section 3.**
- (3.2) and (3.3) hold for both values of $`\Theta`$; the change $`\Theta\to\Theta+\pi`$ acts as stated, and $`\sum\varphi_j-\Theta`$ does not change modulo $`2\pi`$. (3.4) is an exact identity. (3.5): a multiple eigenvalue gives $`K=\lambda`$, so $`S=0`$.
- Lemma 2(i): all cases of $`L`$ are covered. If two of the three points have the same first coordinate, then $`L=0`$ cannot be an irreducible graph and the second case applies. An irreducible curve of degree 2 in each variable contains no line, so the restriction to a line is not identically zero.
- Lemma 2(ii): the six edge vectors are primitive, so each edge belongs to exactly one factor. The zero-sum subsets are the three pairs, their complements and the two triples. Three or more factors, or repeated factors, are covered, because any splitting into two non-constant factors is allowed. The six coefficient equations give $`\omega=i\kappa`$, $`v=\kappa v_M`$ and so $`\cos\beta=v_M`$. The moduli $`1/r_2:1/r_0:1/r_1`$ are right.
- Lemma 3: at a zero of $`h`$, $`2h'=(b+c)^3-b^3-c^3>0`$. So $`h`$ has at most one zero, and it has one exactly if $`h(0)<0`$. The four values $`\pm\beta_1,\pm\beta_3`$ are complete.
- For the most critical step, Lemma 2, I give a second proof in Section 7.

**(d) Section 4.**
- Closed: (N4) and (N5) pass to the limit away from (N1)-(N3), also at $`V=1`$.
- Null: (N1) by the standard fact of Section 9. The rest by the submersion on $`\{s\neq0\}`$ and Fubini; for fixed $`(c_0,c_1,c_2)`$ at most six values of $`\delta`$ occur.
- Every bad coin is covered: a multiple eigenvalue at a zero, by (N1) and (N2) through (3.5); $`r_j=0`$ or equal $`r_j`$, by (N2); two or more critical zeros for one $`z`$, by (N2), (N3), (N4); a degenerate critical zero, by (N2), (N3), (N5). Three critical zeros for one $`z`$ are a special case of two.

**(e) Section 5.**
- (5.2)-(5.4) hold at points with $`0<\psi<1`$ too, because the bound contains $`\psi(k)|\nabla\vartheta(k)|^2`$ and $`\eta`$ is chosen after $`\psi`$ and $`\rho_0`$.
- Lemma 5: the slices $`p=`$ const are intersections of two discs with a common point, so the set is connected and the identity theorem applies. It contains all points with $`|z|<1`$, $`p`$ real.
- Lemma 6: $`\mathsf B^TH_0\mathsf B=H`$ is correct. I derived (5.9) again for saddles and for extrema: the three terms are $`-4\eta g_0|\mathsf s|^2`$, $`-|\mathsf s|^2/\sqrt2`$ and $`-|\mathsf s|^2`$, up to smaller errors, and $`p\ne0`$ costs $`O(|p||\mathsf s|+|p|^2)`$. On the lateral surface $`\mathrm{Im}\,\mathsf Q\le-\frac12c\rho_0^2`$, so its contribution is holomorphic. For $`\mathrm{Im}\,w>0`$ the number $`-iw`$ has positive real part, so $`\mathrm{Log}`$ is on its principal branch. $`b(0,p)=-\pi J(0,p)\det\iota`$, and $`J(0,p)`$ is a non-zero multiple of the spectral projection at $`k_c(p)`$.
- Lemma 7 holds for complex $`p`$, because $`\Upsilon(p)`$ moves the range and the kernel of $`\mathsf P(p)`$ to those of $`\mathsf P(0)`$, and $`w\Lambda\to0`$. The lower bound for $`a(0,0)_{22}`$ comes from (1.2) at $`p=0`$, where $`\Upsilon=1`$.
- Proposition 8: $`ℳ(e^{i\bar\theta},\bar p)^*`$ is holomorphic in $`(\theta,p)`$. For real $`p`$ the formula is (1.3) with the circle cut at $`\theta_{c,j}(p)\pm\rho`$. In the first sum the integrand is holomorphic in $`p`$ for each real $`w\ne0`$ and uniformly bounded, so the integral is holomorphic.
- For the second critical step, Lemmas 5 and 6, I give a second proof in Section 8.

**(f) Section 9.** The proof that the zero set is null is complete. An open subset of $`U(3)`$ has at most countably many components. (1.4) transfers the continuity from $`C_*`$ to $`E\pi C_*\pi^*F`$ and keeps the discriminant. An open set of full measure is dense. So Theorem 1 follows as stated, and it follows from the statements in exactly the form in which they are proved.

## 5. The changes from v1 to v2 in my part

I read the complete diff and then Sections 0 to 5 and 9 of v2 in full. Sections 4 and 9 are identical in both versions.

- **Theorem 1, last sentence** ("contained in a closed null set"): correct. The complement of $`𝒩\cup\{C\in\Omega:\mathrm{disc}(C)=0\}`$ is open and has full measure.
- **Section 1** (Fourier convention, $`\zeta^3=\det(EF)`$): correct.
- **Lemma 2** ($`p_3\ne p_1,p_2`$; $`c+dx_1\neq0`$ on $`L=0`$; segment and triangle; "three complex numbers with these moduli have sum 0"): correct, and clearer than before.
- **Section 5** (closed 2-form; $`\rho_0<1`$; domain of (5.7); $`|t|<4\rho_0^2`$; $`m_{22}+m_{22}^*\ge1`$; isolated critical zeros by (3.5); the case without critical zeros): correct.
- **Renamed letters:** consistent. I found no old letter left over.
- The changes bring in no new error.

## 6. Interface with the part of auditor B

| Used in | Statement used | Used as proved? |
|---|---|---|
| Section 6, reduction | (2.3), Lemma 1(a) (open map), invariance of $`𝒩`$ | yes |
| Section 6, lifting | Lemma 1(b) for a piecewise linear path with $`S>0`$ | yes |
| Section 6 | $`𝒩`$ depends only on $`(r,\beta)`$ and on whether $`s=0`$ | yes |
| Section 6, coordinates | Lemma 3(b) and its proof (also: no zero of $`h`$ in $`(0,r_0^2)`$ if $`h(0)=0`$, so the cone $`𝒦`$ is mapped exactly onto region II) | yes |
| (6.4) | (3.4) as an algebraic identity with $`\varepsilon_2=0`$, $`\lambda=\pm\ell`$ | yes |
| Section 7 | (3.3), needs only $`g>0`$ | yes |
| Section 7 | Lemma 5 at $`C_*`$, needs only "no critical zero for $`z_0`$", not $`s\ne0`$ | yes |
| Sections 7, 8 | (1.2), (1.3), (1.4) | yes |
| Section 9 | Propositions 8 and 9, Section 7, Theorem 2 | yes |

## 7. Second derivation of Lemma 2 (my own)

This proof uses neither an auxiliary curve $`L`$ nor Newton polygons. It uses only that a certain quartic is a perfect square.

Let $`|z|=1`$, $`r_0,r_1,r_2>0`$ pairwise different, $`x=d_1`$, $`y=d_2`$, $`d_0=1/(xy)`$. Then
```math
x\,\Delta=q(x)=\mathsf Ax^2+\mathsf Bx+\Gamma,\quad \mathsf A=z^2\delta\bar c_0y-zc_1,\quad \Gamma=z^2\delta\bar c_1-\frac{zc_0}y,\quad \mathsf B=1-z^3\delta-zc_2y+\frac{z^2\delta\bar c_2}y .
```
For $`|y|=1`$: $`|\mathsf A|,|\Gamma|\ge|r_0-r_1|>0`$. With $`𝒟=\mathsf B^2-4\mathsf A\Gamma`$ one has $`q=\mathsf A(x+\frac{\mathsf B}{2\mathsf A})^2-\frac{𝒟}{4\mathsf A}`$. So $`(x_0,y_0)`$ is a critical zero iff $`x_0=-\mathsf B/(2\mathsf A)`$ and $`y_0`$ is a multiple zero of $`𝒟`$ (with $`|x_0|=|y_0|=1`$). Since $`y_0`$ determines $`x_0`$, two critical zeros for the same $`z`$ have different $`y`$.

Now $`y^2𝒟=𝒬(y)=𝔟^2-4y\,𝔞\,𝔤`$ with
```math
𝔟=z^2\delta\bar c_2+(1-z^3\delta)y-zc_2y^2,\quad 𝔞=z^2\delta\bar c_0y-zc_1,\quad 𝔤=z^2\delta\bar c_1y-zc_0 .
```
$`𝒬`$ has degree 4 and leading coefficient $`z^2c_2^2`$. With two double zeros $`y_1\ne y_2`$ it is a square: $`𝒬=𝔭^2`$, $`𝔭=zc_2(y-y_1)(y-y_2)`$. Hence
```math
(𝔟+𝔭)(𝔟-𝔭)=4y\,𝔞\,𝔤 .
```
The right side has three simple zeros, of moduli $`0,\ r_1/r_0,\ r_0/r_1`$. The first factor has degree at most 1 and the second has degree 2. So $`𝔟+𝔭=\mu\cdot(\text{one of }y,𝔞,𝔤)`$, and $`𝔟-𝔭=\frac4\mu\cdot(\text{product of the other two})`$.

- *$`𝔟+𝔭=\mu 𝔞`$.* The constant coefficients give $`|\mu|=2r_2/r_1`$, those of $`y^2`$ give $`|\mu|=2r_1/r_2`$. So $`r_1=r_2`$: excluded.
- *$`𝔟+𝔭=\mu 𝔤`$.* In the same way $`r_0=r_2`$: excluded.
- *$`𝔟+𝔭=\mu y`$, $`𝔟-𝔭=\mu'𝔞𝔤`$, $`\mu'=4/\mu`$.* Constant coefficient: $`\mu'=\frac{2r_2}{r_0r_1}e^{i\beta}`$. Coefficient of $`y^2`$: $`z^3\delta=-e^{-2i\beta}`$. Coefficient of $`y`$: $`2(1-z^3\delta)=\frac4{\mu'}-\mu'z^3\delta(r_0^2+r_1^2)`$. Multiply by $`\frac12e^{i\beta}`$:
```math
2\cos\beta=\frac{r_0r_1}{r_2}+\frac{r_2(r_0^2+r_1^2)}{r_0r_1}=\frac{e_2}g,\qquad\text{that is, }\cos\beta=v_M .
```

In the last case put $`y=e^{i\alpha}Y`$ with $`e^{i\alpha}=e^{i(\alpha_0+\alpha_1)}/(z\delta)`$. The zeros of $`𝔭`$ are those of $`r_0r_1Y^2-(r_0^2+r_1^2-r_0^2r_1^2/r_2^2)Y+r_0r_1`$. They have modulus 1 iff $`|r_0^2+r_1^2-r_0^2r_1^2/r_2^2|\le2r_0r_1`$. With $`a_j=1/r_j`$ this says $`(a_0-a_1)^2\le a_2^2\le(a_0+a_1)^2`$, which is the triangle inequality for $`1/r_0,1/r_1,1/r_2`$. For $`r_0<r_1<r_2`$ it is $`\frac1{r_0}\le\frac1{r_1}+\frac1{r_2}`$. ∎

## 8. Second derivation of Lemmas 5 and 6 on $`\Omega`$ (my own)

This proof does one of the two integrations by residues. What remains is a contour integral in one variable with a square root, and a singularity arises only when two branch points pinch the contour. It does not use the Morse lemma in two variables, the deformation (5.2)-(5.4) or the rotation (5.9). It needs $`r_0\ne r_1`$, which holds on $`\Omega`$.

**Setup.** For complex $`p`$ near 0 let $`c_j(p)=C(p)_{jj}`$, $`\hat c_j(p)=(C(p)^{-1})_{jj}`$ and $`\delta(p)=\det C(p)`$; for real $`p`$, $`\hat c_j=\bar c_j`$. Use $`\mathsf A,\mathsf B,\Gamma`$ as in Section 7 with $`\bar c_j`$ replaced by $`\hat c_j(p)`$. Then $`x\,\mathrm{adj}(1-zDC(p))=P(x)=P_0+P_1x+P_2x^2`$, where the $`P_i`$ are Laurent polynomials in $`y`$.

**Step 1: integrate over $`x`$.** Let $`|z|<1`$ be near 1, $`p`$ real, $`|y|=1`$. Then $`q`$ has no zero on $`|x|=1`$ and exactly one, $`x_{in}`$, inside (this is true for small $`|z|`$, and the number cannot change). Put $`\varsigma=\mathsf A(x_{in}-x_{out})`$. Then $`\varsigma^2=𝒟`$, $`x_{in}=\frac{-\mathsf B+\varsigma}{2\mathsf A}`$, $`\frac1{x_{in}}=-\frac{\mathsf B+\varsigma}{2\Gamma}`$. The residues at $`0`$ and $`x_{in}`$ give
```math
M(z,p)=\oint_{|y|=1}\Bigl(\frac{P_0}{2\Gamma}+\frac{P_2}{2\mathsf A}+\frac{N_2}\varsigma\Bigr)\frac{dy}{2\pi iy},\qquad N_2=P_1-\frac{\mathsf BP_0}{2\Gamma}-\frac{\mathsf BP_2}{2\mathsf A}.
```

**Step 2: zeros of $`𝒟`$ on $`|y|=1`$.** For $`|z|<1`$, $`p`$ real, there are none, since $`|x_{in}|<1<|x_{out}|`$. At $`(z_0,0)`$ a zero $`y_0`$ belongs to a double zero $`x_0`$ of $`q`$, and $`|x_0|=1`$ by passing to the limit. By (3.5), $`z=e^{i\vartheta(k,p)}`$ describes the zeros near this point. Because $`\mathsf A\ne0`$, $`h_{11}:=\partial_1^2\vartheta\neq0`$. Let $`\vartheta_*(k_2,p)`$ be the critical value of $`k_1\mapsto\vartheta(k_1,k_2,p)`$. For $`z=e^{i\theta}`$ the squared difference of the two zeros $`x_\pm`$ is holomorphic and vanishes to first order exactly where $`\theta=\vartheta_*`$. So $`𝒟=(\theta-\vartheta_*(k_2,p))\cdot(\text{non-zero})`$. Since $`\partial_2\vartheta_*=\partial_2\vartheta`$, the zero $`y_0`$ is simple iff $`(x_0,y_0)`$ is not critical. At a nondegenerate critical zero $`\partial_2^2\vartheta_*=\det\partial^2\vartheta/h_{11}\ne0`$, so $`y_0`$ is exactly a double zero.

**Step 3: simple zeros (Lemma 5).** The set $`\{(z,p)\text{ near }(z_0,0):|z|<1,\ p\text{ real}\}`$ is connected, and there the zero $`e(z,p)`$ of $`𝒟`$ near $`y_0`$ is never on $`|y|=1`$. So it stays on one side, and a short arc of the contour can be moved to the other side without changing $`M`$. If there is no critical zero, finitely many such moves give a fixed contour on which $`𝒟\ne0`$ near $`(z_0,0)`$. There $`\varsigma`$ extends holomorphically, and so does $`M`$.

**Step 4: the double zero (Lemma 6).** Let $`t=k_2-k_{c,2}(p)`$, $`w=\theta-\theta_c(p)`$. By Step 2 and the Weierstrass preparation theorem
```math
𝒟=𝒱\cdot\bigl((t-m)^2-h\bigr),\quad 𝒱\ne0,\quad m=0\text{ at }w=0,\quad h=w\,h_1,\quad h_1(0,0)=\frac{2h_{11}}{\det\partial^2\vartheta}\text{ real},\ne0 .
```
For $`p`$ real and $`\mathrm{Im}\,w>0`$ the zeros $`m\pm\sqrt h`$ are not real. For $`p=0`$, $`w=i\varepsilon`$ they lie on different sides of the real axis, so they do for all these $`(w,p)`$. The contour runs between them. (All other zeros of $`𝒟`$ on $`|y|=1`$ are simple and are treated as in Step 3.) Put $`Y=t-m`$, $`s^2=Y^2-h`$, $`\varsigma=\sqrt{𝒱}\,s`$, with the branch of $`\sqrt{𝒱}`$ for which $`s\approx Y`$ at the right end $`t=\tau`$. Then $`s\approx-Y`$ at the left end $`t=-\tau`$. The singular part of $`M`$ is $`\int_{-\tau}^{\tau}G\,\frac{dt}s`$ with $`G=N_2/(2\pi\sqrt{𝒱})=g_0(Y^2)+Yg_1(Y^2)`$.

- Odd part: $`\int Yg_1(Y^2)\frac{dY}s=\int g_1(s^2+h)\,ds`$ is holomorphic near $`(0,0)`$, because the end values of $`s`$ are.
- Even part: put $`v=Y+s`$, so $`Y-s=h/v`$, $`Y=\frac12(v+h/v)`$ and $`\frac{dY}s=\frac{dv}v`$. Expand $`g_0(Y^2)=\gamma_0(h)+\sum_{n\ge1}\gamma_n(h)\bigl(v^{2n}+(h/v)^{2n}\bigr)`$ and integrate. At the right end $`v\approx2\tau`$; at the left end $`v=h/(Y-s)`$ with $`Y-s\approx-2\tau`$. So for small $`\tau`$ the terms with $`n\ge1`$ form a uniformly convergent series of functions holomorphic near $`(0,0)`$, and $`[\log v]=-\log h+\text{holomorphic}=-\mathrm{Log}(-iw)+\text{holomorphic}`$.

This is (5.6) for all real $`p`$ near 0 and $`\mathrm{Im}\,w>0`$, with $`a,b`$ holomorphic for complex $`(w,p)`$ near 0 and
```math
b(w,p)=-\frac1\pi\int_0^\pi G\bigl(\sqrt{h}\cos\phi;w,p\bigr)d\phi,\qquad b(0,p)=-\frac{N_2}{2\pi\sqrt{𝒱}}\Big|_{\text{critical zero}} .
```

**Step 5: rank one.** At a double zero $`x_0=-\frac{\mathsf B}{2\mathsf A}`$, $`\frac1{x_0}=-\frac{\mathsf B}{2\Gamma}`$, so $`N_2=P(x_0)/x_0=\mathrm{adj}(1-zDC(p))=(1-z\mu_2)(1-z\mu_3)\,\mathsf P(p)`$, where $`\mu_2,\mu_3\ne z^{-1}`$ are the other two eigenvalues. So $`b(0,p)=\varpi(p)\mathsf P(p)`$ with $`\varpi(p)\ne0`$. ∎

At $`p=0`$ this is $`-\det\iota\;\mathsf P(0)/(2\pi\sqrt{|\det\partial^2\vartheta|})`$, the same constant as $`-\pi J(0,0)\det\iota`$ in the text. Lemma 7 and Proposition 8 then follow as in the text.

## 9. Attempts to break the statements numerically

This is evidence, not proof. All programs are mine. They are in `checks/independent-proof-triangular-audit-a/`; the file `README.md` there says which program belongs to which item.

- **Lemma 2.** For 1684 random triples $`r`$ I computed all pairs of critical zeros with the same $`z`$, for all $`\beta`$ at once. I found 1552 such pairs, and every one satisfies both conclusions of the lemma. In all 776 triples with $`\frac1{r_0}<\frac1{r_1}+\frac1{r_2}`$ and $`v_M\le1`$ there are exactly two values of $`\beta`$, with $`\cos\beta=v_M`$. In the 341 triples with $`v_M\le1`$ but $`\frac1{r_0}>\frac1{r_1}+\frac1{r_2}`$ there are none.
- **Lemma 4 and (3.3).** A direct Newton search on the torus finds the same critical zeros as (3.3) for 25 random coins. For 6000 random coins, close pairs and almost degenerate critical zeros occurred only near $`𝒩`$.
- **Lemma 1.** On 4000 random coins the smallest singular value of $`d\Pi`$ was at least $`1.06\,|s|`$, and the rank drops at $`s=0`$. 40 piecewise linear paths were lifted; the end points were right to $`10^{-6}`$.
- **Lemma 6.** For 56 critical values (31 saddles, 11 maxima, 14 minima) $`b(0,0)`$ agrees with the text in modulus and phase to $`1.2\cdot10^{-8}`$. With $`b(w,0)`$ from my Section 8, $`M-b\,\mathrm{Log}(-iw)`$ is analytic: at the smallest of three radii the error of a polynomial fit is at most $`7\cdot10^{-12}`$, against at least $`5\cdot10^{-3}`$ for $`M`$ alone. An earlier test with real $`p\neq0`$ also agreed.
- **Proposition 8.** I expanded $`R(C(t))`$ in Chebyshev polynomials along paths $`C(t)=C_0e^{itH}`$.
  - On 47 paths outside $`𝒩`$ (23 in region I, 24 in region II) the coefficients fall geometrically to rounding level, about $`10^{-15}`$. One path is slower and needed 64 nodes instead of 28 to get there.
  - On 48 control paths that cross exactly one of the walls (N4), (N5) with $`\beta_1`$, (N5) with $`\beta_3`$, they stop falling: the largest coefficient of degree 20 or more lies between $`2\cdot10^{-8}`$ and $`2\cdot10^{-5}`$. So the test does see singularities.
  - The slow path passes through a coin with $`\cos\beta=v_M`$ in region I. The coefficients still fall geometrically, in agreement with the restriction of (N4) to region II.
- **$`C_*`$.** The eigenvalues of $`R(C_*)`$ from the boundary integral are 0.0609736, 0.2273034, 0.4327514. This agrees with Theorem 2 and Section 12.

**An error of my own.** On one path outside $`𝒩`$ an earlier version of my program gave coefficients that stopped near $`10^{-7}`$, which looked like a counterexample to Proposition 8. The cause was in my program: near a band edge it chose the branch of $`\varsigma`$ by comparing two almost equal moduli. With the branch chosen from an exact formula, the coefficients on the same path fall to $`10^{-15}`$. All numbers above for Proposition 8 and $`C_*`$ come from the corrected program.

## 10. Limits of this audit

- I did not judge Sections 6, 7 and 8. I read them only for the interface.
- I did not check who proved what first (Section 11) or the comparison with the literature.
- Optional additions for the published version: the half-sentences in F2 (overlaps), F4 and F5. None of them is needed for correctness.
