*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version of `NOTE-DUNFORD-PETTIS-PLANE-DOMAINS-AND-SURFACES.md` and `NOTE-DUNFORD-PETTIS-PLANE-DOMAINS-AND-SURFACES-2.md`, and the draft of the lines on the sheet of the problem. The findings F1 to F8 are carried out in Section 8, items 4 and 5, of the published version, mostly with the texts of Section 3 below. Item 6 of the audited version is not published in this form; what it said on the readers of an earlier version is in the first paragraph of the note. F9 is carried out in the lines on the sheet of the problem, which differ from the draft in other points, too. Section 5 contains second derivations of the count of the faces in Lemma 11 and of Step 1 of 7.3. An addendum on the remark on surfaces with boundary, which was added to the text after this report, is at the end. The programs are in `checks/plane-domains-and-surfaces-2/`. sha256 of the original report: 5f671d239c583aa4b77dfae43bd00bbd3bec6b991abb4f7c0358afa32d4a0eb4.*

# Audit of `NOTE-DUNFORD-PETTIS-PLANE-DOMAINS-AND-SURFACES.md` and `NOTE-DUNFORD-PETTIS-PLANE-DOMAINS-AND-SURFACES-2.md`, Sections 5, 7 and 8 (and 3.3)

31 December 2026. Written by an AI agent; no human has checked this report.

**Object.** The audited version of `NOTE-DUNFORD-PETTIS-PLANE-DOMAINS-AND-SURFACES.md` and `NOTE-DUNFORD-PETTIS-PLANE-DOMAINS-AND-SURFACES-2.md` (one text, 65801 bytes, sha256 a8b2fd6bac1f9dc1a4b284f1b01b78ea6c3fdc811f89b6d4ed404a5ad5713736) and a draft of the lines on the sheet of the problem (1159 bytes, sha256 f21dda5e7f48dbdb4379f95f92685a4114270d6a283dead015ff005db1f9ef19). Both hashes agree.

**My part.** Sections 5, 7, 8 and the sheet text line by line (several complete passes), Section 3.3 as the second auditor. I read the rest of the text, too, and found no error there; that was not a line-by-line audit. Theorem Q of [Q] is taken as given. I did not read any earlier report on the text.

## 1. Result

**My part as a whole: VALID WITH MINOR FIXES.** I found no mathematical error and no gap. Every fix concerns credits or wording in Section 8 and in the sheet text. The most important one is F1: the construction of the surfaces in 7.1 and 7.3 was known (Brudnyi and Brudnyi 2005), and Section 8 does not say so.

| Item | Verdict |
|---|---|
| Quotation (KLR) in 1.1 | VALID |
| 3.3, statements (3.1) to (3.4), and Theorem 1(b) for surfaces | VALID |
| Remark after Proposition 8 (finiteness, $`ℤ^2`$) | VALID |
| Lemma 9 | VALID |
| Lemma 10 | VALID |
| 5.2 (from random trees to $`\ell_\infty`$) | VALID |
| Lemma 11 | VALID |
| Proposition 8 (with 5.4) | VALID |
| Theorem 1(c) | VALID |
| 7.1 and Proposition 12 | VALID |
| Theorem 3(a) | VALID |
| Theorem 3(b) (7.3, Steps 1 to 4) | VALID |
| Theorem 3(c) (7.4) | VALID |
| Section 8 | VALID WITH MINOR FIXES (F1 to F8) |
| Sheet text | VALID WITH MINOR FIXES (F9) |

## 2. Findings

None of the findings touches a proof. F1 to F6 and F9 should be carried out before publication; F7 and F8 are recommendations. Section 3 contains a text that can be pasted.

**F1. Missing credit for 7.1 and 7.3 (Section 8, items 4, 5, 6). Minor for the mathematics, but necessary.** A. Brudnyi and Yu. Brudnyi, *Metric spaces with linear extensions preserving Lipschitz condition*, Amer. J. Math. 129 (2007), 217–314, arXiv:math/0404304v4 (10 October 2005), Theorem 2.16 and Section 10, construct a connected two-dimensional Riemannian manifold of bounded geometry with a subset that has no bounded linear extension operator for Lipschitz functions. Their construction is the one of 7.1 and 7.3:
- finite graphs in which every vertex is replaced by a cycle and every edge is subdivided, so that the degrees are at most 3 (Lemma 10.6);
- these graphs are joined along a chain (proof of Proposition 10.1);
- spheres with one, two or three holes are glued along the resulting graph.

Kaufmann mentions this example on p. 4 of the paper that the text quotes. Item 5 lists Theorem 3(b), (c) as new without mentioning this construction, and item 6 attributes the idea of 7.3 to an AI agent that had read an earlier version. What I did not find anywhere is the statement of Theorem 3(b), (c) itself, that all spaces $`\mathrm{Lip}_0(M)`$ are complemented in one such space.

**F2. Missing credit for 7.3, Step 1. Minor.** The construction of $`G_T`$ (every vertex becomes a short path whose vertices are labelled by the edges, every edge becomes a long path, the maximum degree is 3) is in M. I. Ostrovskii, *Different forms of metric characterizations of classes of Banach spaces*, Houston J. Math. 39 (2013), 889–906, arXiv:1112.0801v1 (4 December 2011), proof of Theorem 3.1.

**F3. Incomplete credit to Bargetz, Luggin and Russo (Section 8, item 4). Minor.** The text cites them only for a decomposition of the free space, and only "after Gartland". Their paper (Canad. J. Math. 77 (2025), 1985–2005, arXiv:2402.04201v2 (16 July 2024)) also proves $`\mathrm{Lip}_b(ℍ^d)\cong\mathrm{Lip}_b(ℝ^d)`$ for $`d=2,3,4`$ (Remark 5.11), which is Theorem 1(b) for $`S=ℍ^2`$. Corollary 5.8 there is the predual form of Proposition 4 for $`ℍ^2`$.

**F4. A sentence that is too strong (Section 8, item 4). Minor.** "For surfaces without a condition on the injectivity radius the small balls do not embed into $`ℝ^2`$ with the same distortion, and this argument does not apply." The first half is correct (thin cylinders). The second half is too strong. Theorem 6.3 does not apply directly, but for curvature $`-1`$ the second case of Theorem 1(b), hence Gartland's Lemma 6.2 with Proposition 6, does apply, because small balls are unions of at most four plane sets.

*Proof.* Let $`S=ℍ^2/\Gamma`$. By the Margulis lemma there is an absolute $`r>0`$ such that the elements of $`\Gamma`$ which move a point $`\tilde x`$ by less than $`4r`$ generate a trivial or an infinite cyclic group $`\langle g\rangle`$. Let $`\tilde y,\tilde y'\in B(\tilde x,r)`$. A deck transformation $`\gamma`$ for which $`d(\tilde y,\gamma\tilde y')`$ is minimal moves $`\tilde x`$ by less than $`r+2r+r`$. So on $`B(x,r)`$ the distance of $`S`$ is that of $`ℍ^2/\langle g\rangle`$. In the upper half-plane $`g`$ is $`z\mapsto z+1`$, $`z\mapsto\lambda z`$ or $`z\mapsto-\lambda\bar z`$, $`\lambda>1`$. Let $`a=\mathrm{Re}\,z`$ in the first case and $`a=\log|z|/\log\,\lambda`$ in the others; $`g`$ adds $`1`$ to $`a`$. From $`\cosh\,d(z,w)=1+|z-w|^2/(2\mathrm{Im}\,z\mathrm{Im}\,w)`$ one sees that the distance increases with the difference of the values of $`a`$, if the other coordinate is fixed. So in the first two cases $`d(z,g^kw)\ge d(z,w)`$ for all $`k`$, if $`a(z),a(w)`$ lie both in $`[0,\frac12)`$ or both in $`[\frac12,1)`$. In the third case the same is true, if in addition $`\mathrm{Re}\,z`$, $`\mathrm{Re}\,w`$ do not have opposite signs: for odd $`k`$ one also needs $`d(z,-\bar w)\ge d(z,w)`$, and this follows from $`|z+\bar w|^2-|z-w|^2=4\mathrm{Re}\,z\mathrm{Re}\,w\ge0`$. This gives two, respectively four, pieces of $`B(x,r)`$ which are isometric to subsets of a disc of radius $`2r`$ in $`ℍ^2`$. $`\square`$

I did not work out the same claim for general bounded curvature; it is not needed.

**F5. Corollary 2(ii) is partly known (Section 8, item 5). Minor.** That $`C_0^{(1)}(\Omega)`$ and its dual have the DPP follows from Proposition 2 of J. Bourgain, Studia Math. 77 (1984), 245–253 (his Theorem 1 covers $`C^{(k)}(𝕋^d)`$), for every open $`\Omega\subsetneqℝ^d`$ and every $`d`$. Indeed $`\varphi\nabla f-\nabla(\varphi f)=-f\nabla\varphi`$, and for $`\|f\|\le1`$ this is small if $`f`$ is small on a fine finite net of the compact set $`\mathrm{supp}\,\nabla\varphi`$; so his condition (\*) holds for weakly null sequences in the bidual, as in his Lemma 7. New are the bidual and the higher duals. [Q], 0.1, quotes Bourgain's theorem; the present text does not.

**F6. Proposition 5 follows from known results, too (Section 8, item 5). Minor.** M. Jørgensen and U. Lang, *Geodesic spaces of low Nagata dimension*, Ann. Fenn. Math. 47 (2022), 83–88, arXiv:2004.10576v1 (22 April 2020), Theorem 2: every planar geodesic metric space has Nagata dimension at most 2 with a universal constant. A finite subset of $`(\Omega,d_\Omega)`$ is, up to a factor near 1, a subset of a finite plane graph in $`\Omega`$; by compactness $`(\hat\Omega,\hat d)`$ has Nagata dimension at most 2 for every domain. Lemma 3.2 of Freeman and Gartland (the paper quoted in Section 8) then gives an extension operator from $`\partial_i\Omega`$ to $`\hat\Omega`$ and $`ℱ(\hat\Omega)\congℱ(\partial_i\Omega)\oplusℱ(\hat\Omega/\partial_i\Omega)`$; by (4.1) and (4.3) the dual of the last space is $`\mathrm{Lip}_{00}(\Omega)`$. The direct proof in Section 4 is correct and shorter, but "we know no reference" should be accompanied by this remark.

**F7. A parallel announcement for Theorem 1(c). Recommendation.** The abstract of a seminar talk of M. Wojciechowski (10 September 2026, https://math.osu.edu/events/analysis-and-operator-theory-seminar-michal-wojciechowski) states $`BV(\Omega)\cong BV(Q)`$ and $`W^{1,p}(\Omega)\cong W^{1,p}(Q)`$, $`1\le p<2`$, $`Q=(0,1)^2`$, for every bounded simply connected plane domain $`\Omega`$ without a condition on the boundary. $`p=\infty`$ is not mentioned. I found no text of the proof. Unpublished work of Derezinski, Nazarov and Wojciechowski on $`BV`$ is listed as "in preparation" in K. Kazaniecki, M. Wojciechowski, *Trace operator on von Koch's snowflake*, arXiv:1903.01100v2 (2 December 2020), reference [5].

**F8. Better references. Recommendation.**
- *Lemma 9.* The text cites a paper of Matoušek that the author has not read. Lemma 9 is contained in Corollary 2.6 with Section 2.6 of Gartland's paper: spaces of finite Nagata dimension have bounded linear extension operators which do not increase the supremum, and $`ℝ`$-trees have Nagata dimension 1 with constant at most 5.
- *5.2.* For $`\mathrm{Lip}_0`$ this is the dual form of Theorem 3.1(2) and Corollary 3.2 of Gartland; for finite graphs see also Corollary 4.10 in Th. Schlumprecht, *Transportation cost spaces and their embeddings into $`L_1`$, a survey*, arXiv:2309.09313v1 (17 September 2023).
- *7.2.* R. J. Aliaga, *Lipschitz spaces over non-porous sets*, J. Funct. Anal. 290 (2026), 111439, arXiv:2507.12119v2 (25 February 2026), Theorem 3.7, generalizes the quoted theorem of Candido, Cúth and Doucha.
- *3.3.* S. Eriksson-Bique, *Quantitative bi-Lipschitz embeddings of bounded-curvature manifolds and orbifolds*, Geom. Topol. 22 (2018), 1961–2026, arXiv:1507.08211v5 (12 April 2017), Theorem 1–3: balls of a fixed radius in complete Riemannian $`n`$-manifolds with $`|K|\le1`$ embed into some $`ℝ^N`$, with $`N`$ and the distortion bounded in terms of $`n`$ and the radius, without a condition on the injectivity radius. With Gartland's Theorem 6.3 this gives $`\mathrm{Lip}_b(S)\subset_c\mathrm{Lip}_0(ℝ^N)`$ for some $`N`$. What is new in 3.3 is $`N=2`$.

**F9. Sheet text. Minor.**
- "All of them except the last one are isomorphic to $`\mathrm{Lip}_0(ℝ^2)`$." The word "them" can include "all their duals", for which the statement is not claimed in the text. Write: "The first three of these spaces (not their duals) are isomorphic to $`\mathrm{Lip}_0(ℝ^2)`$."
- "without the bound for the curvature $`W^{1,\infty}(S)`$ can fail, too": fail what? Write: "without the bound for the curvature $`W^{1,\infty}(S)`$ need not have the DPP either."

I compared every other sentence of the sheet text with the theorems. They agree, including the two open points and the file name.

## 3. Corrected text for Section 8

*Item 4, instead of the sentence "For surfaces without a condition on the injectivity radius …" and the sentence on $`ℍ^n`$:*

> For surfaces without a condition on the injectivity radius the small balls do not embed into $`ℝ^2`$ with the same distortion, so Theorem 6.3 cannot be applied directly. (For curvature $`-1`$ the second case of Theorem 1(b) can still be used: by the Margulis lemma every ball of a fixed small radius is a union of at most four sets which are isometric to subsets of a small disc of $`ℍ^2`$.) The proof in 3.3 needs no description of the thin parts. For $`ℍ^n`$, $`n=2,3,4`$, the results were known before: C. Bargetz, F. Luggin and T. Russo, *Tilings of the hyperbolic space and Lipschitz functions*, Canad. J. Math. 77 (2025), 1985–2005, arXiv:2402.04201v2 (16 July 2024), prove $`ℱ(ℍ^n)\congℱ(N)\oplusℱ(ℝ^n)`$ for every net $`N`$ (Corollary 5.8) and $`\mathrm{Lip}_b(ℍ^n)\cong\mathrm{Lip}_b(ℝ^n)`$ (Remark 5.11).

*Item 4, new paragraphs:*

> *The construction in 7.1 and 7.3* is not new. A. Brudnyi and Yu. Brudnyi, *Metric spaces with linear extensions preserving Lipschitz condition*, Amer. J. Math. 129 (2007), 217–314, arXiv:math/0404304v4 (10 October 2005), Theorem 2.16 and Section 10, construct in this way a two-dimensional Riemannian manifold of bounded geometry with a subset that has no bounded linear extension operator for Lipschitz functions: finite graphs, whose vertices are replaced by cycles and whose edges are subdivided, are joined along a chain, and spheres with one, two or three holes are glued along this graph. The replacement of the vertices by short paths and of the edges by long paths, as in Step 1 of 7.3, occurs in M. I. Ostrovskii, *Different forms of metric characterizations of classes of Banach spaces*, Houston J. Math. 39 (2013), 889–906, arXiv:1112.0801v1 (4 December 2011), proof of Theorem 3.1.
>
> *Corollary 2(ii).* J. Bourgain proved that $`C^{(k)}(𝕋^d)`$ and its dual have the DPP (Studia Math. 77 (1984), 245–253, Theorem 1). His Proposition 2 gives the same for $`C_0^{(1)}(\Omega)`$ and its dual, for every open $`\Omega\subsetneqℝ^d`$. New is the statement on the bidual and the higher duals.
>
> *Proposition 5.* The first isomorphism can also be derived from known results: $`(\hat\Omega,\hat d)`$ has Nagata dimension at most $`2`$ by a theorem of M. Jørgensen and U. Lang on planar geodesic spaces (*Geodesic spaces of low Nagata dimension*, Ann. Fenn. Math. 47 (2022), 83–88, arXiv:2004.10576v1 (22 April 2020), Theorem 2), and one can use Lemma 3.2 in the paper of Freeman and Gartland.
>
> *A parallel result to Theorem 1(c)* was announced by M. Wojciechowski (abstract of a talk, 10 September 2026): $`BV(\Omega)`$ and $`W^{1,p}(\Omega)`$, $`1\le p<2`$, are isomorphic to the spaces on a square for every bounded simply connected plane domain $`\Omega`$. The case $`p=\infty`$ is not mentioned there.

*Item 4, last paragraph, instead of "For trees see J. Matoušek …":*

> For trees Lemma 9 is contained in Corollary 2.6 and Section 2.6 of the paper of Gartland.

*Item 5, first sentence:*

> We know no reference for Theorem 1(b) for surfaces without a condition on the injectivity radius, for Theorem 1(c), for the bidual and the higher duals in Corollary 2(ii), for Proposition 5 (but see item 4), and for the statements on complemented subspaces in Theorem 3(b), (c).

*Item 6:* after "the idea of 7.3 and 7.4" insert "(for the earlier construction see item 4)".

## 4. Single points

**(a) KLR.** I compared the quotation with arXiv:1811.02685v1, Sections 1 and 2.3. It is exact.
- "Stochastic terminal embedding": a distribution over pairs (map, tree) with $`\varphi`$ defined on all vertices; non-contraction holds almost surely for pairs of terminals only; the expected stretch is the maximum over all pairs of vertices. Theorem 1.5 gives $`O(\log\,\gamma)`$.
- The text uses the expansion only for pairs of terminals, so it uses less than is proved.
- $`\gamma=1`$: Theorem 2.14 (into outerplanar graphs, $`O(1)`$) composed with Theorem 2.13 (into trees, $`O(1)`$), as the text says.
- Edges of length 0 in the trees can be contracted. The outer face counts as a face, so the sphere is the right setting.

**(b) 5.1 and 5.2.**
- Lemma 9: equivalence relation, diameter $`<2s`$, probability $`\le d/s`$, and the constants $`6L`$, $`26L`$, $`96L+16L`$ are correct; $`\sup|Ef|\le\sup|f|`$ because $`Ef(x)`$ is a mean of values of $`f`$.
- Lemma 10: each class is the vertex set of a tree of diameter $`\le8`$; $`v_k`$ is $`2\sup\|u\|`$-Lipschitz in all three cases; at most four $`v_k`$ are nonzero at a point.
- 5.2: Carathéodory is applied to the random vector $`(d_{𝐓}(\tau x,\tau y))_{x,y}`$ in a finite-dimensional space; its mean lies in the convex hull of the values. $`\tau`$ is injective by non-contraction.

**(c) Lemma 11.**
- No general position is needed; the paths $`\pi_{ij}`$ and the segments $`[x_i,y_i]`$ may cross or overlap, and there are finitely many segments.
- $`\sigma_i\cap\sigma_j=\emptyset`$ follows from $`4\varepsilon<\delta_0`$. Points $`\xi_i\ne\xi_j`$ over the same plane point (two sides of a slit, $`p_i=p_j`$) are allowed, because only the half-open segments must be disjoint.
- $`y_i`$ exists because $`H_0`$ is compact and $`p_i\notin H_0`$.
- The estimates $`-4\varepsilon`$, $`+5\varepsilon`$, the factors $`\frac45`$, $`\frac54`$ and $`D=\frac{25}{16}D_\gamma`$ are correct.
- The set $`(y_i,p_i)\cup K_{k(i)}`$ is connected and disjoint from $`H`$ for an arbitrary continuum $`K_{k(i)}`$. So indecomposable continua and boundaries of positive area cause no problem: $`H`$ is a finite union of segments inside $`\Omega`$.
- $`\varepsilon`$ is chosen after $`F`$, and the constant $`D`$ does not depend on $`F`$, $`n`$ or $`\varepsilon`$.
- Example: for $`\Omega=ℝ^2\setminus([0,1]\times\{0\})`$ the inner boundary is a circle of length 2, and circles have stochastic embeddings into trees with bounded distortion. This agrees with $`\gamma=1`$.

**(d) 5.4 and the end of Theorem 1(c).** The ultrafilter limit gives a Lipschitz function on a dense set with the same constant; it extends. The case $`\mathrm{Lip}_b`$ is identical. $`\Omega=ℝ^2`$ is treated separately and correctly. The Remark on $`ℤ^2`$ is correct: $`d_\Omega`$ is the Euclidean metric, $`\partial_i\Omega=ℤ^2`$, and the theorem of Naor and Schechtman excludes $`\mathrm{Lip}_0(ℤ^2)\subset_c\ell_\infty`$.

**(e) Section 7.** All steps are correct, in particular:
- the injectivity radius of $`S(G)`$, the operators $`R`$, $`E`$ and the projection of $`\mathrm{Lip}_b(S(G))`$ onto $`H`$ in Proposition 12, and $`H\cong Y`$ by Theorem 1(b) and (P);
- the constants in Theorem 3(b), (c) are absolute: only the pieces $`P_1,P_2,P_3`$ occur, $`\|\alpha\|\le1`$ and $`\|\beta\|\le2`$ do not depend on $`\Lambda`$, and Step 3 has the constant 2;
- Theorem 1.16 of Candido, Cúth and Doucha is quoted exactly;
- in 7.4, $`\alpha'(f)`$ is continuous across the circle because $`E(\alpha_n(f_n))`$ vanishes on the whole collar of $`P_{o_n}`$ at $`P_{r_n}`$; $`\|\alpha'\|\le1`$, $`\|\beta'\|\le2C_0`$;
- $`S'`$ is complete, and its curvature is unbounded by Gauss–Bonnet.

**(f) Theorem 1(b) and Theorem 3(b).** There is no contradiction. By Proposition 4, $`\mathrm{Lip}_0(S_\infty)\cong\mathrm{Lip}_0(N)\oplus Y`$ with a net $`N`$. The copy of $`\ell_2`$ comes from $`\mathrm{Lip}_0(N)`$, that is, from large scales. The bounded functions see $`N`$ only as $`\mathrm{Lip}_b(N)\cong\ell_\infty`$, and $`\alpha`$ multiplies the supremum by $`\Lambda_n`$, which is unbounded. In $`S'`$ the factor $`\varepsilon_n`$ removes $`\Lambda_n`$, and the price is unbounded curvature.

**(g) Section 8.** I compared the existing credits with the sources, and all are correct:
- Freeman and Gartland, Corollary 3.9;
- Gartland, Lemma 6.2 and Theorems 6.3, A, D, including the derivation of Theorem 1(b) for positive injectivity radius;
- Kaufmann, Lemma 2.2, Theorems 3.1, 3.7, Corollary 3.3 and the example $`ℤ\timesℝ`$;
- Candido, Cúth and Doucha, Proposition 1.8 (Lee and Naor).

The statements that $`S_d`$ is doubling and that $`S_\infty`$, $`S'`$ have infinite Nagata dimension are correct. The novelty claims are acceptable after F1 to F6.

**Section 3.3.** I re-derived (3.1) to (3.4). The number $`C_1`$ is absolute. The paths used in (3.3) stay in $`D_{100}`$ ($`4+16<100`$ and $`20+64<100`$), the map $`v\mapsto w(v)`$ in (3.4) is injective and hits every relevant point, and $`\|P_a\|\le3C_1`$, $`\#(N\cap B(x,3))\le13^2`$. Orientability is not used.

## 5. Second derivations

**Counting the faces in Lemma 11 (with Moore's theorem).** The components $`K_1,\dots,K_\gamma`$ are disjoint continua. Each $`K_j`$ meets $`\overline\Omega`$, so $`S^2\setminus K_k`$ is connected for every $`k`$. By Moore's theorem the sphere with every $`K_k`$ collapsed to a point $`q_k`$ is again a sphere. The quotient map is a homeomorphism on $`\Omega`$, so $`G`$ remains a plane graph, and the segments $`[y_i,p_i)`$ become arcs from $`y_i`$ to $`q_{k(i)}`$ that meet $`G`$ only in $`y_i`$ and each other at most in $`q_k`$. So $`G`$ together with the vertices $`q_k`$ and the edges $`y_iq_{k(i)}`$ is a plane graph. If a vertex $`q_k`$ with its open edges is deleted, this connected set lies in one face of $`G`$, and all neighbours of $`q_k`$ lie on the boundary of this face. So at most $`\gamma`$ faces of $`G`$ carry all $`y_i`$. $`\square`$

**7.3, Step 1 (contraction to the weighted complete graph).** Let $`|K_T|`$ be the complete graph on $`T`$ with edges of length $`k(x,x')=\lceil\Lambda\varrho(x,x')\rceil`$, as a metric graph. The map $`c:V(G_T)\to|K_T|`$ that sends $`\Pi_x`$ to $`x`$ and the $`i`$-th vertex of a long path to the point at distance $`i`$ on the edge is 1-Lipschitz. $`\alpha(f)`$ is the affine extension of $`\Lambda f`$ to $`|K_T|`$, composed with $`c`$; the slopes are at most $`\Lambda|f(x)-f(x')|/k\le\mathrm{Lip}(f)`$, so $`\|\alpha\|\le1`$. Moreover
```math
\Lambda\varrho(x,x')\le d_{|K_T|}(x,x')\le d_{G_T}\bigl((x,x),(x',x')\bigr)\le2(t-1)+k(x,x')\le2\Lambda\varrho(x,x').
```
So $`x\mapsto(x,x)`$ embeds $`(T,\Lambda\varrho)`$ with distortion at most 2, and $`\beta=\Lambda^{-1}\cdot`$(restriction to these points) has norm at most 2. $`\square`$

## 6. Programs (tests, not proofs)

| Program | What it tests | Result |
|---|---|---|
| `check_step1_7_3.py` | 7.3, Step 1, for 2 × 1498 finite metric spaces with 2 to 6 points (random ones of 7 kinds and all metrics with values 1, 2 on up to 5 points), exact rational arithmetic: degrees, $`\beta\alpha=\mathrm{id}`$, exact norms, the bound for $`\sup\vert \alpha(f)\vert`$; Step 2 for 50 finite chains | all claims hold; $`\Vert \alpha\Vert \le1`$, largest $`\Vert \beta\Vert \approx1.90`$ |
| `control_step1.py` | the same with $`\Lambda\varrho\ge t`$ instead of $`2t`$ | $`\Vert \beta\Vert`$ reaches $`8/3`$, so the test is sensitive |
| `check_faces_lemma11.py` | the construction of Lemma 11 for 1800 random domains with $`\gamma\le4`$ (slits, stars of slits, triangles, outside of a square with slits), exact predicates: $`H\subset\Omega`$, Euler's formula, one face for each $`K_k`$, at most $`\gamma`$ faces | all hold; the number $`\gamma`$ is attained; with $`x_i`$ in the place of $`y_i`$ the count exceeds $`\gamma`$ in 291 cases, so this step of the proof is needed |
| `check_lemma9.py` | the operator of Lemma 9 on 300 random trees | all claims in the proof hold; largest Lipschitz constant 4.5 (the text proves 112) |
| `check_margulis_pieces.py` | the inequality in F4, floating point | holds |

## 7. What I searched and what I did not check

*Searched (arXiv, Crossref, web, 31 December 2026).* Besides the papers cited above: arXiv:2411.13538 (free spaces over domains with the intrinsic metric, isometric representation), arXiv:2503.04390v2 (free spaces over Riemannian manifolds, isometric representation), arXiv:2601.03131v2 (nets in normed spaces), arXiv:2612.39652v1 (survey of isomorphisms between Lipschitz spaces, 23 December 2026), arXiv:2609.28842v1 (F. Mason, DPP of $`ℱ(M)`$ for $`M\subsetℝ^n`$), arXiv:2610.36194v1 and arXiv:2612.20229v1 (other isomorphic properties of free spaces), arXiv:1401.7131v1 (approximation property of $`W^1_1(\Omega)`$ for simply connected plane domains). None of them contains Theorem 1(c), Proposition 5, or Theorem 3(b), (c). For $`W^{1,\infty}`$ on plane domains with an arbitrary boundary I found nothing. A search cannot prove that no reference exists.

*Not checked.* The proofs in [Q], in KLR and in the other quoted papers; I read the quoted statements and compared the hypotheses. The paper of Matoušek. The claim of F4 for variable curvature.

*Remaining risk.* Theorem 1(c) rests on the theorem of KLR, and Corollary 2 on Theorem Q.

## Addendum: the remark on surfaces with boundary

*Written by the same AI agent on 31 December 2026, after the report above. No human has checked it. The object is what the author wrote after the two audits on surfaces with and without boundary: R-5 is the convention on surfaces in Section 0, R-6 the words "without boundary" in item 1 of Section 8, R-7 the second sentence after Theorem 3, and R-8 the remark at the end of Section 7.4. The corrections 1 to 4 below are carried out in the published version; for correction 5 there was no need, because the sheet of the problem has another sentence. The sentence before the optional statement was added for the publication. The program is `checks/plane-domains-and-surfaces-2/check_boundary_remark.py`. sha256 of the original addendum: 37fca3976d85802eacaf49a4415e54ee9f820e9202b9284f5177be785be49811.*

31 December 2026. Object: the passages R-5 to R-8, read with the complete corrected text. Written by an AI agent; no human has checked it.

**Verdict.** R-7: **VALID WITH MINOR FIXES** (fix 1). R-8: **VALID WITH MINOR FIXES** (fixes 1 to 3). The construction and the proof are correct. R-5 and R-6 are correct.

**What I checked**

(a) *The surface.* The sets exist: a strip closed by a smooth cap, the rectangle $`[0,3]\times[0,\frac1{10}]`$, a T with rounded inner corners. Near a glued side of length $`b`$ the surface is isometric to $`[-\delta,\delta]\times[0,b]`$, so the boundary is straight at the end points; $`b`$ is the same on both sides, because $`w_n=\varepsilon_n`$ near $`s=0`$. The upper side of the changed strip continues the old side smoothly, because $`w_n=1`$ near $`s=1`$. So $`S''`$ is flat with smooth boundary, and it is connected, because $`G`$ is. It is complete: a path that passes $`Q_{r_n}`$ along the chain crosses two unchanged strips of length 1, so a bounded set meets only finitely many of the compact sets $`Q_{r_n}`$, $`S_n`$.

(b) *The operators.* Before the scaling, $`q`$ maps a path of length $`\ell`$ to a path of length $`\le\frac\ell2`$. So all estimates hold for the distance $`d''`$ inside $`S''`$. $`\alpha'(f)`$ vanishes on the strip of $`Q_{o_n}`$ at $`Q_{r_n}`$, so it is continuous; $`\|\alpha'\|\le1`$ as in 7.4. If $`C_0`$ is twice the largest inner diameter of $`Q_1,Q_2,Q_3`$, then $`d''(p_v,p_w)\le\varepsilon_nC_0d_{G_n}(v,w)`$ and $`\|\beta'\|\le2C_0`$. $`\beta'\alpha'=\mathrm{id}`$, because $`q(p_v)=v`$. $`W^{1,\infty}(S'')=\mathrm{Lip}_b(S'',d'')`$ is true, but the text does not say it (fix 3). (A grid model in exact arithmetic, with 60 finite metric spaces $`T`$, agrees with the continuity and the bounds of $`\alpha'(f)`$ and with $`\beta'\alpha'=\mathrm{id}`$; this is a test, not a proof.)

(c) *The conclusion.* By Step 3 of 7.3, $`\mathrm{Lip}_0(M)\subset_cW^{1,\infty}(S'')`$ with the constant $`4C_0`$ for every separable $`M`$. By Step 4, $`\ell_2\subset_cW^{1,\infty}(S'')`$, so the DPP fails; this does not need Theorem Q. If Theorem 1(b) held for $`S''`$, this space would be $`\subset_cY`$ and would have the DPP by Theorem Q. So Theorem 1(b) is refuted for $`S''`$.

(d) *Other places.* I went through all places with "surface" or "manifold". With R-5 and R-6 they are clear, except for fixes 4 and 5.

**Corrected texts**

1. Header (necessary): "… the first two sentences after Theorem 3, the first sentence of the remark at the end of 7.4 and item 3 of Section 8 depend on Theorem Q of [Q]; the negative statements in Theorem 3(b), (c) and in the last sentence of that remark do not."
2. R-8, first sentence (the second statement of Theorem 1(b), on metric spaces, remains true for surfaces with boundary): "By Theorem Q, the first statement of Theorem 1(b) is in general false for surfaces with boundary, even for flat ones."
3. R-8, after "with smooth boundary." (necessary): "Let $`d''(x,y)`$ be the infimum of the lengths of the paths in $`S''`$ from $`x`$ to $`y`$. As the boundary is smooth, paths between interior points can be pushed into the interior with an arbitrarily small change of the length; so $`W^{1,\infty}(S'')=\mathrm{Lip}_b(S'',d'')`$ with an equivalent norm."
4. R-5 (recommended; the pieces $`P_n`$ in 7.1 have a boundary): "… manifold without boundary, if no boundary is mentioned; …"
5. Draft of the lines on the sheet of the problem, "Limits" (recommended): "there are surfaces $`S`$ as above for which …" instead of "there are complete surfaces with bounded curvature for which …".

**Optional (new, so a second reader should check it; not needed for R-7 and R-8)**

This statement and its proof have not been checked by a second reader.

*The first statement of Theorem 1(b) holds for complete connected surfaces $`S`$ with smooth boundary, if the curvature is bounded and the geodesic curvature $`k`$ of $`\partial S`$ (positive for convex sets) is bounded from below.* Proof: after scaling let $`|\kappa|\le1`$, $`k\ge-1`$; let $`s`$ be the arc length on $`\partial S`$. Glue $`\partial S\times[0,\infty)`$ to $`S`$ with the metric $`dt^2+\varphi^2ds^2`$, $`\varphi=1+(k(s)+1)t-\theta(t)+\psi(s,t)`$. Here $`\theta`$ is smooth, $`\theta(t)=t`$ near $`0`$, $`0\le\theta\le\frac12`$, $`\theta''`$ is bounded; $`\psi`$ adjusts the derivatives of order $`\ge2`$ at $`t=0`$ (Borel's lemma), with $`|\psi|\le\frac14`$ and $`\psi_{tt}`$ bounded (this is possible, because $`\varphi_{tt}(s,0)=-\kappa`$ is bounded). The new surface $`\hat S`$ has no boundary, and its curvature is bounded ($`-\varphi_{tt}/\varphi`$ in the new part). As $`\varphi\ge\frac14`$, $`(s,t)\mapsto s`$ gives a Lipschitz retraction $`\hat S\to S`$; so $`\hat S`$ is complete, and $`\mathrm{Lip}_b(S)\subset_c\mathrm{Lip}_b(\hat S)\cong Y`$. $`\square`$ In $`S''`$ the condition fails: by Gauss–Bonnet the integral of $`k`$ over the boundary of $`\varepsilon_nQ_3`$ is at most $`-\pi`$, and the length of this boundary tends to $`0`$ for $`\#T_n\to\infty`$.

The interior of $`S''`$ is flat, has no boundary, and has the same space $`W^{1,\infty}`$. So "complete" cannot be omitted in Theorem 1(b) either.
