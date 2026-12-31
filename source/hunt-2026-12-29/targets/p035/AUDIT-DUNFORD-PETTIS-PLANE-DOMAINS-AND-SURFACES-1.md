*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version of `NOTE-DUNFORD-PETTIS-PLANE-DOMAINS-AND-SURFACES.md` and `NOTE-DUNFORD-PETTIS-PLANE-DOMAINS-AND-SURFACES-2.md`, and the draft of the lines on the sheet of the problem. The findings are carried out in the published version. F1: with the texts of this report, also in the lines on the sheet; a sentence after Theorem 3 says that the condition on the boundary cannot be omitted, and the example is written out in the remark at the end of 7.4, which the author added after this report. F2 and F5: there are pointers in 3.3 and in Section 6 to Section 4 and to Section 3, (g), of this report. F3 and F4: in (3.2) and in Section 8, item 4. Section 4 contains second derivations of (3.3) and (3.4). The programs are in `checks/plane-domains-and-surfaces-1/`. sha256 of the original report: 38a4df37ce9802f352767bdcadb63927f26c54787d2f81cfdc750a40328a93f9.*

# Audit of `NOTE-DUNFORD-PETTIS-PLANE-DOMAINS-AND-SURFACES.md`, Sections 0 to 4 and 6

31 December 2026. Object: the audited version of `NOTE-DUNFORD-PETTIS-PLANE-DOMAINS-AND-SURFACES.md` and `NOTE-DUNFORD-PETTIS-PLANE-DOMAINS-AND-SURFACES-2.md` (one text, 65801 bytes, sha256 `a8b2fd6bac1f9dc1a4b284f1b01b78ea6c3fdc811f89b6d4ed404a5ad5713736`; the hash was checked). $`Y=\mathrm{Lip}_0(ℝ^2)`$. Theorem Q and Theorem Q′ of [Q] are taken as given. I have not looked at any other report on this text.

## 1. Result

I derived every step of Sections 0, 1, 2, 3, 4 and 6 again, and then read these sections two more times with all constants. I found no gap and no wrong estimate. The main new point, Section 3.3, is correct, also for thin tubes, cusps, compact surfaces and non-orientable surfaces.

One correction of the statements is necessary (F1 below). In Theorem 1(b) and in Proposition 4 the surfaces must be *without boundary*. With boundary Theorem 1(b) is false, even for flat surfaces.

| Item | Verdict |
|---|---|
| Section 0: definitions and comments | VALID |
| 1.1: (K), (P) and the facts derived from them | VALID |
| 1.2: condition (D), Lemma 1 | VALID |
| 1.3: Lemma 2 | VALID |
| Proposition 6, Theorem 1(a) | VALID |
| Lemma 7 | VALID |
| 3.2: Theorem 1(b), second sentence (metric spaces) | VALID |
| 3.3: the proof with (3.1) to (3.4) | VALID |
| Theorem 1(b), first sentence (surfaces) | VALID WITH MINOR FIXES (F1) |
| 3.4: Proposition 4, with "Large $`r`$" | VALID WITH MINOR FIXES (F1) |
| Theorem 1(d) | VALID |
| (4.1) to (4.4), Proposition 5 | VALID |
| Corollary 2(i) | VALID (given Theorem Q; for the spaces of Theorem 1(c) also given Section 5) |
| Corollary 2(ii) | VALID (given Theorem Q′) |
| **My part as a whole** | **VALID WITH MINOR FIXES** |

## 2. Findings

**F1 (necessary, minor). "Without boundary" is missing.**

*Place:* Theorem 1(b), Proposition 4, the first lines of 3.3 and 3.4, Section 8 item 1, and the sheet text.

*What is wrong:* The proof uses $`\exp_a`$ on all of $`T_aS`$, so $`S`$ has no boundary. The statements do not say this. A reader who comes from the companion notes may read them otherwise: in the note on further spaces "$`S`$ always denotes a compact smooth connected surface with or without boundary", and Corollary Q(b) of [Q] also allows a boundary. Read in this way, Theorem 1(b) would also cover many plane domains with smooth boundary and infinitely many complementary components (curvature 0), and Section 0 lists such domains as not settled.

*With boundary the statement is false:*

- In 7.1 replace the pieces $`P_1,P_2,P_3`$ by flat plane pieces with 1, 2, 3 end strips $`[0,1]\times[0,\frac1{10}]`$ and an otherwise smooth boundary, and glue them along the end edges.
- As in 7.4, multiply all lengths in the pieces which belong to the $`n`$-th graph $`G_n`$ by $`\varepsilon_n`$, and let the width of the strip which leads to them decrease smoothly from $`\frac1{10}`$ to $`\frac{\varepsilon_n}{10}`$.
- The result is a complete connected flat surface with smooth boundary. The map $`q`$ and the operators $`E,\alpha',\beta'`$ of 7.1 and 7.4 work without change.
- So $`\mathrm{Lip}_0(M)`$ is complemented in $`W^{1,\infty}`$ of this surface for every separable $`M`$. In particular $`\ell_2`$ is complemented there, and the space does not have the DPP. By Theorem Q it is not isomorphic to a complemented subspace of $`Y`$.

*How serious:* minor. The proof is complete for surfaces without boundary, and one sentence repairs all places.

*Corrected text*, in Section 0 after the definition of a domain: "A *Riemannian surface* is a smooth two-dimensional Riemannian manifold without boundary; it need not be orientable." In Section 8 item 1: "complete Riemannian manifolds without boundary and with bounded sectional curvature". In the sheet: "$`W^{1,\infty}(S)`$ for every complete surface $`S`$ without boundary and with bounded curvature". A useful remark after Theorem 3: "With boundary Theorem 1(b) fails even for flat surfaces: use thin flat strips instead of tubes in 7.1 and 7.4."

**F2 (optional). A shorter proof of (3.3).** A comparison of areas gives (3.3) from the first part of (3.2) alone, see Section 4 below. Then the second part of (3.2) and the homotopy are not needed.

**F3 (optional). "Continuous family" in (3.2).** Say that $`(\sigma,t)\mapsto c_\sigma(t)`$ is continuous on $`[0,1]^2`$. This is what the proof uses, and it is true in (3.3).

**F4 (optional). Thin tubes and the second sentence of Theorem 1(b).** The two halves of a thin flat cylinder are isometric to subsets of $`ℝ^2`$, and the two halves of a cusp to subsets of $`ℍ^2`$. So small balls there are unions of two $`K`$-planar sets with an absolute $`K`$, and the second sentence of Theorem 1(b) applies. This is an independent confirmation of 3.3 for thin tubes. I expect the same for all surfaces with bounded curvature, with a larger number of sets (I have only a sketch, which I have not checked in detail). It does not affect correctness. It only concerns the words "this argument does not apply" in Section 8 item 4: they are right for the argument with one embedding of each small ball. The proof in 3.3 has the advantage that it works in every dimension.

**F5 (optional). The bidual in Corollary 2(ii).** One could add that $`C_0^{(1)}(\Omega)^{**}`$ is not $`\mathrm{Lip}_{00}(\Omega)`$ for $`\Omega\neq\emptyset`$, see (g) below.

## 3. Single points

**(a) Quoted theorems.**

- Kaufmann, [arXiv:1403.6605v2](https://arxiv.org/abs/1403.6605v2), Theorem 3.1 (p. 5) and Corollary 3.3 (p. 6) say for every Banach space $`X`$: $`ℱ(X)`$ is isomorphic to the countable $`\ell_1`$-sum of copies of itself, and $`ℱ(X)\congℱ(B_1)`$ for the closed unit ball. Both are quoted correctly, and only the dual forms are used.
- For $`d=2`$ I also derived the dual forms from Lemma 9.4 of the note on further spaces and (P).
- (P) is the usual argument and holds for $`\ell_\infty`$-sums. For countable sums, scale to $`\|A_a\|\le1`$, $`\|B_a\|\le C`$ and use the diagonal operators. $`Y\oplus Y\cong Y`$ and $`\ell_\infty\subset_cY`$ are right.

**(b) Lemma 1, Lemma 2, Proposition 6.**

- *Lemma 1:* all numbers are right (at most 3 values of $`j`$, at most $`3D`$ terms, $`13L`$, $`205L`$, $`\frac7{32}`$, $`14`$, $`28`$). $`N`$ need not be closed, $`M`$ is arbitrary, and the constant depends only on $`D`$.
- *Lemma 2:* all numbers are right ($`\frac{21}{19}`$, $`\frac2{19}<\frac18`$, $`33^2=1089`$, $`\frac45`$, $`7`$, $`14n_0`$, $`3n_0`$). $`z_a\notin N_a`$, and $`(Ah)_a(0)=g_a(z_a)=0`$, so the base points are right. $`K`$ enters only through the change of the norm.
- *Proposition 6:* $`\tilde h`$ is well defined on $`N_m\cap M'`$, because $`\rho=0`$ there. $`\Phi`$ and $`\Psi`$ are inverse to each other in both orders. The induction has $`m`$ steps with constants that depend on $`m`$ and $`K`$ only.

**(c) Lemma 7.**

- At one point at most $`P`$, at two points at most $`2P`$ of the functions are not $`0`$. All sums are finite and there are no integrals, so measurability plays no role.
- The left inverse is right, because $`\chi_a=1`$ where $`\varphi_a\ne0`$. $`v_a`$ is Lipschitz also across the boundary of $`B(a,4)`$.
- Separability is used only to make $`N`$ countable. It is needed: for an uncountable set $`S`$ with all distances 1, $`\mathrm{Lip}_b(S)\cong\ell_\infty(S)`$ is not isomorphic to a subspace of $`Y`$, because $`Y`$ embeds into $`\ell_\infty`$ and $`c_0(S)`$ does not.

**(d) Section 3.3.**

- *(3.1):* the radial direction is isometric; the other one has a factor between $`\sin\,1=0.84`$ and $`\sinh\,1=1.18`$.
- *(3.2):* the lift stays in a compact subset of $`D_{100}`$, so it can be continued. The end point depends continuously on $`\sigma`$ and lies in a discrete set. No covering property is used.
- *(3.3):* the whole homotopy stays where lifts exist. The curves $`u+\sigma(\lambda-u)`$ lie in $`D_{12}`$. Their images are piecewise smooth loops at $`x`$ of length $`\le32`$, jointly continuous in $`(\sigma,t)`$. The lifts from $`v_0`$ stay in $`\{|w|<20+64\}\subset D_{100}`$. So the lift of $`c_v\overline{c_{v'}}`$ from $`v_0`$ is closed, and $`v=v'`$.
- *(3.4):* $`Z\ge n_{12}\ge1`$. Points $`v\in D_{18}\setminus D_{16}`$ contribute 0 for $`x`$, and points $`w(v)\notin D_{16}`$ contribute 0 for $`y`$. Every $`w\in D_{16}`$ over $`y`$ is reached, because $`16+2h\le18`$. $`\eta g`$, extended by 0, is $`\frac54\|g\|`$-Lipschitz. The constants add up to $`\frac52+\frac12=3`$.
- *Special surfaces:* orientation, compactness and the number of ends are never used. If $`S`$ is small, $`N`$ can be one point and the number of sheets is large; the proof does not change.

**(e) Proposition 4.** $`E_0`$ and $`E`$ have the stated bounds, on $`\mathrm{Lip}_0(N)`$ and on $`\mathrm{Lip}_b(N)`$, and $`E(f|_N)`$ vanishes at the base point because it lies in $`N`$. $`f-E(f|_N)`$ is bounded, because $`d(x,N)<1`$. $`H\cong Y`$ is right, also if $`N`$ is one point. "Large $`r`$": $`N`$ is $`r_0`$-separated, so $`N'\supset N`$ exists; the map and its inverse $`(g,h)\mapsto g\circ\pi+\tilde h`$ are bounded. For $`\kappa_0=0`$ every $`r_0`$ is allowed.

**(f) Section 4.**

- $`\mathrm{Lip}_{00}(\Omega)=H_\delta(\Omega)`$ isometrically for every open $`\Omega\neℝ^2`$. Connectedness and the measure of the complement play no role.
- (4.1) shows that the inner boundary is empty only for $`\Omega=ℝ^2`$. If it is one point, for example for the punctured plane, then $`\mathrm{Lip}_0(\partial_i\Omega)=\{0\}`$, and Proposition 5 remains true.
- (4.2): $`\frac54\cdot\frac43\le2`$, and $`\frac53\cdot\frac98+\frac18=2\le3`$ for $`x'`$. (4.3): the change from $`d_\Omega`$ to the Euclidean metric is right. (4.4) is right.

**(g) Section 6.**

- If $`BA=\mathrm{id}_X`$, then $`A^*B^*=\mathrm{id}_{X^*}`$. So all duals of $`X`$ are complemented in the duals of $`Y`$.
- The bound $`1+2+3`$ for $`|\nabla(\theta_mh)|`$, the supports, and $`\sigma_mz\to z`$ are right. Lemma 0.2(b) and (c) of [Q] apply.
- *Is $`\mathrm{Lip}_{00}(\Omega)`$ the bidual of $`C_0^{(1)}(\Omega)`$?* No, and the text does not claim it. The functionals $`f\mapsto\partial_1f(x)`$, $`x\in\Omega`$, span an isometric copy of $`\ell_1(\Omega)`$ in the dual. So the bidual has the quotient $`\ell_\infty(\Omega)`$ and at least $`2^{𝔠}`$ elements, but $`\mathrm{Lip}_{00}(\Omega)`$ has only $`𝔠`$. The proof uses the operators $`\sigma_m`$ and not such an identification.

## 4. Second derivation of (3.3) and (3.4)

**(3.3) by areas.** Let $`x\in B(a,4)`$ and $`U=B(x,1)`$, with area $`|U|`$. For $`y\in U`$ lift a shortest geodesic from $`x`$ to $`y`$ from every $`v`$ over $`x`$. This gives an injective map from the points over $`x`$ to the points over $`y`$, which moves points by less than 2. So $`n_R(x)\le n_{R+2}(y)`$, and in the same way $`n_R(y)\le n_{R+2}(x)`$, for $`R\le20`$. By (3.1) the Jacobian determinant of $`e_a`$ lies between $`\frac14`$ and $`4`$, and the area formula says $`\int_Un_R\,dA=\int_{D_R\cap e_a^{-1}(U)}|\det De_a|\,dv`$. Hence
```math
n_{20}(x)\,|U|\le\int_Un_{22}\,dA\le4\pi\cdot22^2,\qquad n_{12}(x)\,|U|\ge\int_Un_{10}\,dA\ge\tfrac14\,\pi\bigl(\tfrac12\bigr)^2 .
```
The last step holds because the disc of radius $`\frac12`$ around a point $`u\in D_4`$ over $`x`$ lies in $`D_{10}\cap e_a^{-1}(U)`$. So $`n_{20}(x)\le30976\,n_{12}(x)`$. The proof also works for $`x\in B(a,5)`$ and, with other numbers, in every dimension.

**(3.4) by duality, without matching the sheets.** For $`x\in B(a,5)`$ let $`S_g(x)`$ be the sum of $`\eta g`$ over the points of $`D_{16}`$ over $`x`$, so that $`Z=S_1`$ and $`P_ag=S_g/Z`$. $`S_g`$ is continuous, because $`\eta g`$ vanishes on $`\partial D_{16}`$. Let $`X`$ be a smooth vector field with compact support in $`B(a,5)`$, $`\tilde X`$ its lift to $`D_{100}`$, and let $`\tilde{\ }`$ also denote divergence and area for the metric pulled back by $`e_a`$. Then
```math
\int S_g\,\mathrm{div}X\,dA=\int_{D_{16}}\eta g\;\widetilde{\mathrm{div}}\tilde X\,d\tilde A=-\int_{D_{16}}d(\eta g)(\tilde X)\,d\tilde A .
```
By (3.1) the pulled back norm of $`d(\eta g)`$ is at most $`2\cdot\frac54\|g\|`$. So $`|\nabla S_g|\le\frac52\|g\|n_{16}`$ and $`|\nabla Z|\le\frac12n_{16}`$ almost everywhere, and
```math
|\nabla P_ag|\le\frac{|\nabla S_g|}Z+|P_ag|\frac{|\nabla Z|}Z\le3\|g\|\frac{n_{16}}Z\le3C\|g\| ,
```
where $`C`$ is the constant in (3.3). A shortest geodesic between two points of $`B(a,4)`$ with distance $`<1`$ lies in $`B(a,4.5)`$. So $`P_ag`$ is $`3C\|g\|`$-Lipschitz for such points, and for larger distances one uses $`\sup|P_ag|\le\|g\|`$.

## 5. Tests by hand

**Flat cylinder of circumference $`\varepsilon`$, $`a=0`$.** The points over $`x=(x_1,x_2)`$ are $`(x_1,x_2+k\varepsilon)`$, so $`n_R(x)=\frac2\varepsilon\sqrt{R^2-x_1^2}+O(1)`$. For $`\varepsilon\to0`$
```math
\frac{n_{20}(x)}{n_{12}(x)}\to\sqrt{\frac{400-x_1^2}{144-x_1^2}}\in\bigl[\tfrac53,\sqrt3\bigr)\qquad(|x_1|<4).
```
The loops $`c_v`$ run $`m`$ times around the cylinder, and $`u(v)=u+(0,m\varepsilon)`$, which is injective as claimed. $`P_ag(x)`$ tends to the weighted mean $`\int\eta(x_1,s)g(x_1,s)\,ds\,/\int\eta(x_1,s)\,ds`$, which is Lipschitz in $`x_1`$ with a constant independent of $`\varepsilon`$.

**Cusp of curvature $`-10^{-4}`$.** This is the upper half-plane with $`10^4(dx^2+dy^2)/y^2`$ modulo $`x\mapsto x+1`$, $`a=(0,y_a)`$. For a point $`(x,y)`$, $`y=y_ae^\tau`$, $`|\tau|<0.04`$, the points over it are $`(x+k,y)`$, and
```math
n_R=2\sqrt{2yy_a\bigl(\cosh\tfrac R{100}-\cosh\,\tau\bigr)}+O(1).
```
The quotient $`n_{20}/n_{12}`$ tends to a number between 1.668 and 1.734 far out in the cusp, where the circumference tends to 0.

## 6. Numerical tests (no proof)

- **(3.3) and (3.4)**, `checks/plane-domains-and-surfaces-1/t1_means_over_sheets.py`: flat cylinders (circumference 40 to 0.1), Möbius bands, flat tori, cusps, and the part near the equator of spindles with curvature $`+10^{-4}`$. The points over $`x`$ come exactly from the group. The norm of $`g\mapsto P_ag(x)-P_ag(y)`$ on the unit ball of $`\mathrm{Lip}_b(D_{16})`$ is a linear programme.
  - $`n_{20}/n_{12}\le3.5`$ in all samples. For cylinders it is $`\le2`$, and 1.73 for circumference 0.1.
  - The norm divided by $`d(x,y)`$ is $`\le1.14`$ in all samples and 1.07 for circumference 0.1. It does not grow for thin tubes.
  - Without the weight $`\eta`$ (sharp cut-off at $`|v|=16`$) quotients up to 13.4 occur, so the weight is really needed.
- **The other operators**, `checks/plane-domains-and-surfaces-1/t2_tools.py`: Lemma 1, Lemma 2, $`E`$ of 3.4 on thin cylinders, (4.1) to (4.3) on a slit plane, $`\theta_m`$ of Section 6. All identities hold up to rounding errors, and all bounds of the text are respected.

## 7. General points

- *Order of the constants:* $`C_1`$ and the radii are absolute, and $`r_0`$ depends only on $`\kappa_0`$. $`c_\Omega`$ in Section 6 only decides from which $`m`$ on $`\sigma_m`$ is defined; no bound contains it.
- *Hidden assumptions, sentences stronger than the proof:* only F1.
- *Quoted theorems:* their hypotheses are satisfied where they are used in my part.
- *Examples tried without success against the statements:* $`\Omega`$ empty, disconnected, with a complement of measure zero, $`ℝ^2\setminusℤ^2`$, punctured plane, slit plane; finite $`M`$; surfaces of diameter less than 1; nets with one point; thin tori, Möbius bands and cusps.

## 8. The rest of the text, read once

I found no error in Sections 5, 7, 8 and the sheet text, apart from F1 in the sheet and in Section 8 item 1. This was a careful reading, not a line-by-line audit. I looked up these quoted statements, and they agree with the papers:

- Krauthgamer, Lee, Rika, [arXiv:1811.02685v1](https://arxiv.org/abs/1811.02685v1), Theorem 1.5 (p. 5), Theorems 2.13 and 2.14 (p. 11). The proof there supposes $`\gamma>1`$, as the text says.
- Candido, Cúth, Doucha, [arXiv:1809.09957v2](https://arxiv.org/abs/1809.09957v2), Proposition 1.8 and Theorem 1.16.
- Freeman, Gartland, [arXiv:2212.08707v2](https://arxiv.org/abs/2212.08707v2), Corollary 3.9 (p. 11).
- Gartland, [arXiv:2406.10986v2](https://arxiv.org/abs/2406.10986v2), Theorem D, Lemma 6.2 (p. 42), Theorem 6.3 (p. 44).

The derivations of Theorem 1(a) and of a part of Theorem 1(b) from these papers in Section 8 item 4 are right. So both points which, according to the header of the audited version, only the author has checked ("Large $`r`$" in 3.4 and the derivation from Gartland's theorem) are now checked by one more reader.

## 9. Limits

[Q], the theorem of Krauthgamer, Lee and Rika and the other quoted theorems were not checked. Sections 5 and 7 belong to the other auditor (`AUDIT-DUNFORD-PETTIS-PLANE-DOMAINS-AND-SURFACES-2.md`). The counterexample in F1 uses the construction of 7.1, 7.3 and 7.4, which I checked only as a reader.
