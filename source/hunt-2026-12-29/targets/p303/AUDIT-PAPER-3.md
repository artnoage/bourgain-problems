*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026, that had no part in writing the paper `papers/p303-simple-site-return-spectrum-almost-every-coin.tex`. It is about the version of the paper before the corrections (84 pages, sha256 of the .tex `30a248021c40894bb9f94acd0f17d6133e9ff5880886ee099af992e660b4e0e3`), which had another title; line numbers refer to that version. The part of this auditor: Sections 8 to 12, 13.3 and 14 line by line; the whole paper was read. The findings F1 to F8 are carried out in the published version (F6 in the program `code/square-lattice/type4.py`); so is the index of notation proposed in Section 9. The programs are in `checks/paper-audit-3/`. No human has checked the paper or this report. sha256 of the original report: `f4069973a7a66b0debb873e764ea86d192639549091c47106e15f6cc9527be03`.*

# Audit 3 of the paper "Two-dimensional quantum walks: the site return operator has simple spectrum for almost every coin"

**Part 3: the global part.** Proof of Theorem 5 (every component of the good set G in U(4) has a fold face), that is, Sections 9 to 12 and 13.3, with Section 8 as input.

Written by an AI agent (Grok Bot using Grok Build), 31 December 2026. I had no part in writing the paper or the texts on which it is based. No human has checked this report.

**Object.** `p303-simple-site-return-spectrum-almost-every-coin.tex`, 3093 lines, sha256 `30a248021c40894bb9f94acd0f17d6133e9ff5880886ee099af992e660b4e0e3` (as expected), and the PDF, 84 pages, sha256 `053d27c6ec811d7202319f2d277e752afe2161233b341f3b2f9545f4464e8bc5`. A fresh compilation of the .tex gives 84 pages with exactly the same text as the PDF and no undefined reference.

"l." means a line of the .tex, "p." a page of the PDF.

---

## 0. Verdict

**Paper as a whole: VALID WITH MINOR FIXES.** All numbered statements: VALID. (My part, Sections 8 to 12 and 13.3, and also Section 14 were read line by line several times. The other sections belong to the two other auditors. I read them completely, most of them twice, re-derived their formulas and had no objection; this is a second opinion and does not replace their audits. See Sections 2 and 10.)

- In my part I found **no mathematical error and no gap**. Theorem 5 is proved. With Theorems 3 and 4 and Corollary 4.4 it gives Theorem 2.
- The gap of the first version (classes b_j treated as constant although they are not) is closed. The place where it was is question (b) below.
- The fixes are small: one citation points to the wrong place of the source, one numerical observation is stated as a fact (it is not used), two half sentences of justification are missing, two symbols have two meanings, and two arXiv versions are missing in the bibliography. Corrected texts for F1 to F5 and F7 came with this report.

---

## 1. Findings

None of them affects the validity of a statement.

| No. | Place | What is wrong | Seriousness | Correction (texts for F1 to F5 and F7 came with this report) |
|---|---|---|---|---|
| F1 | l. 1922, p. 50, text before (9.1) | Kodaira's list is cited as [CV, Table 1], [SS, 4.8]. In [SS] (arXiv version, whose numbering the paper uses) 4.8 is "Minimal Weierstrass form"; the list with the multiplicities is in 4.1 to 4.5. In [CV] the list with the multiplicities is Theorem 12; Table 1 contains monodromies and Euler numbers. The fact used (starred fibres have at least 6 components with multiplicity) is correct. The two citations of [SS] at l. 2676 are right. | minor, wrong place of a citation | `(see \cite[Theorem~12 and Table~1]{CV}, \cite[4.1--4.5]{SS})` |
| F2 | l. 2274, p. 60, "Constant classes" | "In general b_j is not constant ... This does occur." This is a numerical observation. The paper neither proves it nor says that it is numerical. It is true in my own experiments (Section 6, item 9), and no proof uses it. | wording: a sentence stronger than what is proved | "need not be constant"; "Numerical examples show that this happens; the proofs do not use it." |
| F3 | l. 2117, p. 56, independence of the class of S_h of the path | The text treats loops around critical values w_c with 0 < abs(w_c) < 1. A homotopy of the path can also cross w = 0. The difference is then a torus of circles delta_0 around 0. It bounds modulo the span of the Theta_i, because delta_0 is also the vanishing cycle of the I_4 fibre over 0. | half a sentence missing, harmless | a sentence was proposed |
| F4 | l. 2706, p. 72, "Z is covered by countably many contractible charts" | Needs a countable basis of Z, which is not justified. It is true: Z is a connected Hausdorff manifold and carries the Riemannian metric that is pulled back by (10.4). | half a sentence missing, harmless | a sentence was proposed |
| F5 | l. 2427 to 2432, p. 64, proof of Lemma 10.6 | The letters s and q (sans serif) are used for the functions in (10.13) and (10.14). In Section 9 they are the sign of T_kappa and the coefficient of delta_0, and Section 11 uses them again with the old meaning. | readability | one sentence was proposed |
| F6 | `code/square-lattice/type4.py`, docstring | It cites numbers of the original note ("Lemma 10.3(b)", "(3.1)"), not of the paper. | cosmetic | use "Lemma 12.1(b)", "(6.2)" (other file) |
| F7 | bibliography, [Ko] l. 3072, [Re] l. 3084 | The arXiv version is not given: the numbering used is that of v2 for [Ko] and of v1 for [Re]. All other entries give the version. | cosmetic | "9601026v2", "9602006v1" |
| F8 | Section 14, l. 3010 (optional) | The paper does not say whether Delta has zeros inside G. On the square lattice it has: see the family and the explicit coin in the answer to (h), item 2, which is proved there with exact arithmetic. A remark of three lines would show that "almost every" cannot be replaced by "every coin in G". | optional remark, no correction | text at the end of (h), item 2 |

---

## 2. Statement by statement

Last column: on what the constants, neighbourhoods or finite numbers depend. No constant is used before it is chosen.

**Sections 1 to 7 (second opinion).**

| Statement | Line | Verdict | Dependence and remarks |
|---|---|---|---|
| Theorem 1 | 148 | VALID | qualitative; from Theorem 3, Prop. 4.2, 4.3, Cor. 4.4, Prop. 5.9, 5.10 |
| Theorem 2 | 152 | VALID | qualitative; from Theorems 3, 4, 5 and Cor. 4.4 |
| Lemma 2.1 (renewal equation), (S1) to (S4), (2.4) to (2.7) | 228 ff. | VALID | the constants 1 and 2 are absolute |
| Lemma 3.2 (finitely many exceptional levels) | 315 | VALID | the number depends on C; no uniform bound is claimed or used |
| Lemma 3.3 (deformation of the torus) | 327 | VALID | order of choice: field v, then eta, then the neighbourhood O; all depend on (z_0, C) |
| Theorem 3 (continuity), Remark 3.4 | 372, 382 | VALID | all d and all steps; no modulus of continuity is claimed |
| Proposition 4.2 (R is analytic on G) | 400 | VALID | order r, eta, s_\*, eps, K, then W; all depend on C_0 |
| Proposition 4.3 (G open, semialgebraic, of full measure), Corollary 4.4 | 504, 528 | VALID | qualitative |
| Lemmas 5.1, 5.2 | 561, 595 | VALID | qualitative |
| Lemmas 5.3, 5.4, 5.5 | 659, 713, 725 | VALID | the numbers of critical orbits (at most 6; two lower saddles; types I, II, K) are uniform in O_3 |
| Lemmas 5.6, 5.7, Corollary 5.8 | 746, 803, 823 | VALID | kappa_\*, b, delta^- and delta^+ depend on r only |
| Proposition 5.9 (paths) | 840 | VALID | the path depends on q; the limit r_\* is common |
| Proposition 5.10, Lemma 5.11 (computer-assisted) | 922, 987 | VALID | c_1 = 3/16 and c_2 = -1/8 are fixed before; certificate rerun |
| Lemma 6.1, Definition 6.2, Lemmas 6.3, 6.4 | 1059, 1114, 1133, 1153 | VALID | the neighbourhood in Lemma 6.1(b) depends on C |
| Theorem 4 | 1173 | VALID | qualitative; proof ends at l. 1668 |
| Lemmas 7.1, 7.2, 7.3 | 1185, 1242, 1286 | VALID | W, s_\*, r_0 depend on C_0 |
| Lemma 7.4, Proposition 7.5 | 1312, 1340 | VALID | first Lambda (large) and r (small), then e_0; all depend on C_0; K in the claim is uniform in x |
| Corollaries 7.6, 7.7 | 1394, 1419 | VALID | |
| Lemmas 7.8, 7.9 | 1454, 1480 | VALID | exact formulas; also tested numerically |
| Lemma 7.10 (computer-assisted) | 1521 | VALID | printed program rerun; values confirmed by an own program |
| Sections 7.8, 7.9 (near the symmetric A_3^- point) | 1537 ff. | VALID | order rho, eps_0, lambda_0, then eps_1(lambda) |

**Sections 8 to 14.**

| Statement | Line | Verdict | Dependence and remarks |
|---|---|---|---|
| Theorem 5 | 1674 | VALID | qualitative; proof at l. 2500 |
| Definition 8.1, (8.6), smoothness, K3, fibration | 1717 ff. | VALID | c_ii = 0 is allowed; the three curves through the fixed point are transversal |
| Lemma 8.2 (free, proper, immersion) | 1751 | VALID | without (M4) the stabiliser has at most 4 elements modulo scalars |
| Lemma 8.3 (codimension 2 apart from W_D) | 1772 | VALID | corank 1: 6 + 6 - 2 + 4 = 14; dF_1, dF_2 independent also under the constraint r_1 r_2 = r_3 r_4; corank 2 with a non-real point at most 14; real double points 15, of which those with dependent forms at most 14 |
| Lemma 8.4 (abs(E_0.l) = 1) | 1839 | VALID | holds for C' in GL(4,C), needed in this generality in Lemma 12.2 |
| Lemma 8.5 (sigma on N and T) | 1858 | VALID | signature (1,5) for both T_+ and T_- |
| Lemma 8.6 (Torelli) | 1885 | VALID | (c) "two of three orbits are equal" is what is needed for "at most two coins" |
| Lemma 9.1 (winding) | 1964 | VALID | signs are not claimed |
| Lemma 9.2 (delta_0 primitive) | 1978 | VALID | uses from Section 9.5 only that the eigenphases are functions on the torus; so the argument is not circular |
| Lemma 9.3 (types of the fibres) | 1986 | VALID | (c): neighbourhood depends on C and w_1 |
| (9.8), (9.12), (9.13), (9.14) | 2022 ff. | VALID | recomputed; also checked by machine for all words |
| Lemma 9.4 (Morse functions on the torus) | 2074 | VALID | needs different critical values, which holds in G |
| (9.15) to (9.17), r <= 16 | 2087 ff. | VALID | r in {8, 10, 12, 14, 16} |
| Lemma 9.5 (hidden spheres) | 2168 | VALID | |
| Lemma 9.6 (Gram matrix) | 2219 | VALID | recomputed independently, see Section 4 |
| Remark 9.7 | 2244 | VALID | numerical, and it says so |
| Lemma 10.1 | 2264 | VALID | no constants |
| Lemma 10.2 | 2276 | VALID | size of B depends on C and on the germ K |
| Definition 10.3, topology of Z_J, (10.4) | 2285 ff. | VALID | well defined, Hausdorff, dimension 10 - abs(J) |
| Lemma 10.4 (finite volume) | 2307 | VALID | number of points in a fibre at most 4 times the number of simplices of a triangulation that depends only on U; the covolume depends on J and on the lattice classes b_j of the component |
| Lemma 10.5 (positivity, independence) | 2324 | VALID | all four cases of Farkas' lemma recomputed |
| (10.8) to (10.12), the flow | 2374 ff. | VALID | the volume factor tends to infinity uniformly on compact subsets of P_J without the null set |
| Lemma 10.6 (vector e) | 2415 | VALID | e depends only on the labels and the integers; exhaustive exact test, Section 6 |
| Proposition 10.7 | 2494 | VALID | proof in 12.5 |
| Lemma 11.1 | 2558 | VALID | (a): the bounds depend on C_b and B and hold for large n; Hoelder exponents 4/3 and 6/5 are correct |
| Proposition 11.2 (bounded volume) | 2584 | VALID | bound depends only on eps_0 (proof by contradiction and compactness of U(4)) |
| Lemma 12.1 (dimensions) | 2657 | VALID | (a) 7, (b) 6, (c) 8, (d) 4 + 4 = 8 < 9 |
| Statement on the parameters (12.1), Section 13.3 | 2679, 2994 | VALID | confirmed by my own exact computation over Q(i) |
| (g1), (g2), null sets | 2705 ff. | VALID | countable unions over charts, vectors and markings |
| Lemma 12.2 (limit coin) | 2736 | VALID | the balls B and V depend on C_b |
| (12.10), (12.11) | 2842 ff. | VALID | |
| Lemma 12.3 (new walls) | 2851 | VALID | the size of the box depends only on C_b (finite sets from E_1, E_2) and is chosen before K and P |
| Section 12.5, Steps 1 to 4 | 2887 ff. | VALID | eps_1 in Step 1 depends on C_b and the arc A_2, not on C'' |
| Proof of Theorem 2, given Theorems 3, 4 and Corollary 4.4 | 2910 | VALID | |
| Proposition 14.1 | 3018 | VALID | needs one coin with Delta(C_0) != 0; N_0 depends on this coin |

---

## 3. Questions on single steps

### (a) Section 9: fibration, cycles, words, classes

*Fibration.* w = z^2 is well defined on X_C, has fibres of type I_4 over 0 and infinity, and the Euler numbers over C^\* add up to 24 - 4 - 4 = 16. Only the types I_1 to I_4, II, III, IV occur over C^\*. Proof: every component has a bidegree different from (0,0), the sum of the bidegrees is (2,2), and multiple fibres are excluded by adjunction.

*Cycle delta_0.* The torus abs(x) = abs(y) = 1 is null-homologous in P^1 x P^1 and does not meet E_w for abs(w) different from 1, so it is the tube of a unique class. This class is monodromy invariant inside the disc. So all singular fibres there are of type I_n with vanishing cycle +-delta_0. On the circle delta_infinity = -c delta_0. I recomputed the list of types (9.8) and all transitions in (9.12). The impossible entries are exactly those marked.

*Words.* Between two N-phases the word is s (se)^i e G e (es)^j s. By Lemma 9.4 each of the two eigenphase functions has exactly one interval of non-contractible levels. This gives exactly two N-phases, hence (9.15) and r = 8 + 2(i+j+i'+j') <= 16.

*Lemma 9.4* is correct. The argument by duality, dim I^+ + dim I^- = 2, needs no genericity except different critical values.

*Products and signs.* I recomputed (9.29) in three ways: on paper from the text, on paper by another route (Section 4), and by exact integer arithmetic in a lattice of thimbles for all 70 cyclic words with r <= 16 and both values of the universal sign. In all 140 cases the monodromy closes up, the lattice is even, unimodular and of signature (2,18), and the products agree with (9.29). The signs in (9.23) to (9.28) are right. The two delicate ones are S_h.S = +1 for b_j and (h_1,h_2) = +1/2 + mu_1 mu_2/2. Both agree also with numerical periods to 8 to 13 digits.

*Lemma 9.5.* The sign of Re U changes across each N-phase, also if levels of non-real critical points lie on it. The proof handles this correctly, because it compares v at the two ends only through the period of r = +-delta_0, which has no zeros on the phase.

### (b) Which classes are constant on a component, and why can others change?

- **a_j and c_j are constant.** They lie over phases of type O, and by (9.13) these contain only regular levels. A non-real critical level can lie on the circle only in an N- or G-phase (Lemma 9.3(b)).
- **h_j and g_j are constant.** When a non-real critical level crosses the path or the circle, its vanishing cycle is +-delta_0, the same cycle as the circles of S_h. So the difference torus contracts to a node, and it bounds modulo F.
- **b_j can change.** S lies over the arc N_j with circles v, and <r, v> = +-1. When a pair p, sigma(p) crosses N_j, the level w_p has the vanishing cycle r, not v. By Picard and Lefschetz b_j changes by +- the class of the sphere over the short arc from w_p to its mirror image.
- **How the proof handles it.** The class b_j is only used on components K on which no non-real level lies on N_j. This is condition (i) in Definition 10.3. When a trajectory arrives at a limit coin, Lemma 10.2 shows that near a wall b_j = 0 no non-real level can lie on N_j, except if the fibre is of type IV with a real point. This case is removed by dimension: (g2)(beta) and Lemma 12.1(a),(b). I checked that this is used in Step 1 (for j in J) and in Step 3 (for the new index i), and that nowhere else a constant b_j is needed for q <= 3. For q = 4 there are no non-real critical points.

So the gap of the first version is closed.

### (c) Section 10: boxes, germs, Z_J, finite volume

- Definition 10.3 is meaningful. A point of Z_J is a coin with a germ of labelled components that is a full "quadrant" (x_-, b_j) > 0, j in J. The topology is well defined, because the same quadrant is a component at every nearby point of the edge. The space is Hausdorff, because the germ and the labels are part of the point.
- The periods are local coordinates (Lemma 8.6(b)). The measure is by definition the product of the two hyperbolic measures, and it does not depend on the marking, because isometries preserve it.
- Lemma 10.4. The group Gamma_J consists of all isometries of the lattice that fix l and all Theta_f, commute with sigma and map b_j to eps b_j with a common sign. A closed path in Z changes the marking by an element of Gamma_J, so (10.5) is well defined. Gamma_J contains the subgroup Gamma' of finite index in O(T_+ cap Lambda) x O(T_J cap Lambda) that acts trivially on the discriminant groups. This subgroup is arithmetic. SO(1,5) and SO(1,n) with n >= 3 are semisimple, and the theorem of Borel and Harish-Chandra gives finite covolume. For this only the rationality of T_+ and T_J is needed. The bound n >= 3 comes from abs(J) <= 2.
- Stabilisers. Points with a non-trivial stabiliser form a null set, so they do not influence the volume. The number of preimages is at most 2 (Torelli, two coins) times the number of germs at a coin (at most twice the number of simplices).

### (d) Independence, vector e, flow, contradiction

- Lemma 10.5(b) to (d): the numbers 1/2, -3/2, 1/3 and the inequality 1 + 3t_i <= t_j <= (1 + t_i)/3 are correct; (10.7) is correct.
- Lemma 10.6: all cases are complete, including the exceptional case at the end of Case 3. I tested the choice of e exactly for all integer data in five boxes, the largest with 86460 data, and found no exception.
- The flow. It is defined on P_J without the null set N, it maps this set into itself, it is injective there, and it keeps x_+ fixed. The volume factors are (sinh^{k-1} cosh^{n-k})(rho+tau)/(the same at rho) in case (I), with sinh and cosh exchanged in case (II), e^{(n-1)tau} in case (III) and cosh^4(rho+tau)/cosh^4(rho) in case (IV). All tend to infinity because n >= 3. In case (IV) it is right that the factor may first decrease; this does no harm.
- On Z the flow is only a partial flow. If almost every integral curve exists for all times, then the time-tau map is defined almost everywhere on a compact set A of positive measure, is injective by uniqueness of integral curves, and has the volume factor of the model. So vol(Z) is at least the integral of the factor over A, which tends to infinity. This contradicts Lemma 10.4. The argument is complete.

### (e) Proposition 10.7

- (g1) and (g2) exclude null sets only: (g1) countably many hypersurfaces in the coordinate x_+; (g2) sets of codimension at least 2 in Z, whose union over the backward flow has codimension at least 1. I recomputed the dimensions: (alpha) 8 - 6 = 2; (beta) 7 for abs(J) <= 1 and 6 for abs(J) = 2; (gamma) 5 + 3 = 8 for J empty.
- If a trajectory stops at a finite time, the coins converge to a coin C_b in M (Proposition 11.2 and Lemma 12.2). Then either the trajectory can be continued (Step 2), or C_b lies on a wall (x_-, s) = 0 (Lemma 12.3), and s must be some b_i, because all other classes are positive along the flow. Then either abs(J) was not maximal (Step 4), or two independent walls are met, which (g2)(gamma) excludes.
- The hypothesis "no fold face" enters exactly once, in Lemma 12.3. There a boundary point of codimension 1 with only one degenerate critical point would be a fold point. Trajectories that run into a fold do exist in my numerical experiments; the hypothesis is really needed.

### (f) Section 11

- Lemma 11.1: (11.2) to (11.6) are correct. A non-minimal point has a zero of Disc of order at least 12, at most 16 zeros lie in C^\*, and the set of these points is symmetric. So there is at most one, and it lies on the circle.
- Proposition 11.2: all four steps are correct. In Step 1 the extension of W_n is uniform, because the field v in Lemma 3.3 can be chosen for C_b and works for C_n. In Step 4 I checked the orientation of the paths, the mirror path c_1 P_2 c_0, the sign of the shift of kappa under T^N against the shift by the letters (they add up), and N >= 4 from the fibre over 0. So tr M <= 5/2 - 16. My second derivation is in Section 4.
- Numerically the volume grows without bound (slowly, like the logarithm of the distance) near coins with a non-minimal point, for instance near coins for which some D(k)C has a triple eigenvalue (orders 4, 6, 12 of g_2, g_3, Disc). There the smallest of the four pairings tends to 0 like V^{-1/2}, as the proposition says. Near coins outside M without a non-minimal point (double eigenvalue, c_13 = 0, m_13 = 0) the volume converges to the volume of the limit coin.

### (g) Section 12

- *Lemma 12.1.* (a) to (d) are correct. In (b) the order of Disc at w = 1 is 4 plus a non-negative multiple of 12; the parameter point (12.1) shows that the discriminant of D_pi is not identically zero. I repeated 13.3 with my own exact program over Q(i): the coin is unitary, deg g_2, g_3, Disc = 8, 12, 20, the order of Disc is 4 at w = 0 and at w = 1, the orders of g_2 and g_3 at w = 1 are 2 and 2 (type IV), D_pi has degree 12 and is squarefree. The reduction modulo 1000033 is legitimate: the denominators of the coin contain only the primes 13, 34301 and 477077. `type4.py` gives the stored output, and also the same result modulo 10009, 1000037 and 2000029.
- *Lemma 12.2.* Irreducibility, normality (by the integral over a singular curve), canonical singularities and the K3 property of the resolution are proved. The passage from one singular point to the family (p. 74) is correct: the local simultaneous resolutions exist after finite surjective base changes, are isomorphisms over the smooth points, and are glued over the fibre product. Properness is local on the target. The replacement of the base by the normalisation of a component that dominates the ball is needed for the extension of the relative 2-form, and it is there. The markings psi_n lie in a finite set, because the orthogonal group acts properly on positive definite 3-spaces.
- *Step 3.* All values of d^2 and k are right: d^2 in {0, -4, -6}; case A gives abs(t) = abs(k) = 1; case B gives k = 0, against Lemma 8.4. *Step 4* gives k^2 = 5/4, impossible. I verified (12.8) and (12.9) for all 6 vertices and all 24 lines directly from the polytope, without the octahedron model.
- *Lemma 12.3.* The case E^\* != E is complete: k'^2 = 2 + E.E^\* leaves only E.E^\* = 2 and n = 2; then S lies in N, and (12.12) forces w' = w'' for all nearby coins.
- *12.5, Steps 1 to 4* are correct. In Step 2 it is important that K_B = B_J is obtained for all smaller boxes, and this is shown.

### (h) Does the argument prove too much?

No. I looked for walks or families of coins for which the same argument would give a wrong statement.

1. **Coins in O(4).** They form a null set of dimension 6. The periods of these coins fill only a small part of the period space, and the flow leaves it. No statement about O(4) follows, and none is claimed.
2. **A family with a forced double eigenvalue inside G.** Let V e_E = e_W, V e_W = -e_E, V e_N = e_S, V e_S = -e_N, and consider the coins with V conj(C) V^{-1} = C. They form a copy of the compact symplectic group Sp(2), of dimension 10. Let K be complex conjugation and J = (reflection n -> -n) composed with VK. J commutes with the walk and with the projection to the site, and J^2 = -1. So R(C) commutes with an antiunitary operator of square -1, and **every eigenvalue of R(C) has even multiplicity for all these coins**. Some of these coins lie in G. An explicit one is (order E, W, N, S)

        C = (1/30) *  [  9+9i    -9+9i    12+12i   -12+12i ]
                      [  9+9i     9-9i    12+12i    12-12i ]
                      [  16i    -16+8i     -12i     12-6i  ]
                      [ 16+8i    -16i     -12-6i     12i   ]

   Exact arithmetic over Q(i) gives: C is unitary, V conj(C) V^{-1} = C, Disc_C = w^4 D(w) with deg D = 16 and gcd(D, D') = 1 (python-flint, and again PARI/GP). So every singular fibre over C^\* has exactly one node, and the surface is smooth there. Hence all critical points are non-degenerate and have different levels, and C is in G. (Numerically r = 16, the word is (ssss eeee)^2, and sum 0.985^{2n} a_n^\* a_n has the eigenvalues 0.2684, 0.2684, 0.3407, 0.3407. Four random members of the family gave r = 12, 8, 12, 8 and also two double eigenvalues.) So Delta has zeros inside G, and "Delta does not vanish identically on any component" cannot be improved to "Delta has no zeros in G". This is no contradiction to Theorem 2, since the family is a null set (together with all trivial phases it has dimension 12 in U(4), which has dimension 16). The proof would fail for the family itself in two places. Its periods do not fill an open set. And its critical points come in pairs (z_0, k_0), (conj z_0, k_0), so folds come in pairs, no member is a fold point in the sense of Definition 6.2, and Theorem 4 cannot be applied. So the argument breaks exactly where it has to.

   Optional text for the paper (F8), in l. 3010 after "which does not vanish identically on any component.":

        On the square lattice it has zeros in $\cG$. Let $V\eps_E=\eps_W$, $V\eps_W=-\eps_E$,
        $V\eps_N=\eps_S$, $V\eps_S=-\eps_N$. If $V\ol CV^{-1}=C$, then the antiunitary operator
        $\delta_x\otimes\phi\mapsto\delta_{-x}\otimes V\ol\phi$ commutes with $U$ and with $P$, and its
        square is $-1$; so every eigenvalue of $R(C)$ has even multiplicity. Some of these coins are in $\cG$.

3. **Lattice symmetries.** Coins that commute with all symmetries of the square (for example the Grover coin) have themselves a double eigenvalue, because the permutation representation of the dihedral group on the four channels contains a two-dimensional irreducible part. So C = D(0)C has a double eigenvalue, and these coins are outside G.
4. **Lattices where the doubling holds for all coins.** For walks on the line with two channels R is a multiple of the identity. Regarded as walks in the plane, all their critical points are degenerate, so G is empty, and there is no K3 surface. The proof does not start.
5. **The triangular lattice.** There p_C is linear in z^3, the surface is a rational elliptic surface without a holomorphic 2-form, and the method of Sections 8 to 12 is not available. The paper gives another proof for this case, as it must.

### (i) Form

- The author line and the PDF metadata are exactly "Curated by Paata Ivanisvili". There is no affiliation, address or e-mail.
- The abstract says that the proofs were generated using Grok Bot using Grok Build, are unrefereed and have not been checked by a human. The section "Provenance" repeats this.
- The paper names only the public repository and public file names.
- The account of the earlier audits in "Provenance" agrees with the public files (four auditors, two rounds, gap found by two of them).
- The abstract and the introduction claim nothing that is not proved. The two gaps marked in "Provenance" (independent proofs, audits of this paper) are the intended ones.

---

## 4. Second derivations of critical steps

### 4.1 The Gram matrix (Lemma 9.6)

Let F be the fibre class. F^perp/F is an even unimodular lattice of signature (2,18). The components Theta_i and Theta_i' of the two I_4 fibres span two copies of A_3 in it. The part of their orthogonal complement on which sigma = -1 is T_- + Q D_-, of rank 7 and signature (1,6).

In this space the products are easy, because no integer m occurs. Let G_0 be the form on the span of the projections of a_j, b_j, c_j, h_j.

- The spheres over arcs have square -2, and two neighbours in a run have product +1 (smoothing of the common end point).
- S_h meets the sphere of b_j once and the others not at all.
- h_j has the square -2 + 3/4 + 3/4 = -1/2, because the projections to the two A_3 have square -3/4 each.
- (h_1, h_2) = 0 + 1/4 + 1/4 = +1/2. The sign + is Lemma 9.5: the circles of the two spheres have opposite orientations.

Now project along D_-. Since s.D_- = 2 m_s and D_-^2 = -8, the product in T_- is

(s, s') = G_0(s, s') - (2 m_s)(2 m_{s'})/(-8) = G_0(s, s') + m_s m_{s'}/2 .

This is (9.29).

*A second argument for the sign of (h_1, h_2), without Lemma 9.5's comparison of orientations.* Let r = 16. Two different spheres of this kind have the products +-1/4 in each of the two copies of A_3, so (h_1, h_2) is 1/2, 0 or -1/2 in the space above. The eight classes lie in a space of dimension 7, so there is a linear relation between them, and it lies in the kernel of the formal matrix G_0. Put w_j = (a_j + 2b_j + c_j)/2 and v_j = h_j + w_j. Then v_j is orthogonal to all a, b, c, and v_j^2 = 1/2, (v_1, v_2) = (h_1, h_2). If (h_1, h_2) = 0, the matrix has rank 8, which is impossible. If (h_1, h_2) = -1/2, the kernel is spanned by v_1 + v_2, so v_1 + v_2 = 0. But all eight classes are oriented such that their products with x_- are positive, and then (x_-, v_1 + v_2) > 0, a contradiction. So the sign is +, and the relation is v_1 = v_2. In terms of periods this is the identity (h_1 + (a_1 + 2b_1 + c_1)/2, x_-) = (h_2 + (a_2 + 2b_2 + c_2)/2, x_-), which holds numerically to 10 digits for six coins with r = 16. The exact computation with thimbles confirms the matrix for all words.

### 4.2 The monodromy argument (Proposition 11.2, Step 4)

Use the upper half plane with delta_0 at infinity: the class x delta_0 + y f corresponds to the boundary point x/y. An involution c with c delta_0 = p delta_0 + nu f, nu != 0, is

t -> kappa + 1/(nu^2 (conj(t) - kappa)), kappa = p/nu,

that is, the reflection in the half circle with centre kappa and radius 1/abs(nu). The radius is 1 for type O and 1/2 for type D. The two end points of the half circle are the directions of r and v.

At a letter the vanishing cycle (v at s, r at e) is an eigenvector of both involutions, so the two half circles before and after the letter share one end point t_0. The product of the two reflections is the Dehn twist of the vanishing cycle. This cycle has the product +-1 with delta_0, so t_0 is an integer, and in the coordinate u = -1/(t - t_0) the twist is the translation by the universal sign s = +-1. The half circles are there vertical lines at the distance 1/2. So they are nested (for circles that touch from outside the distance would be 3/2). Their radii are 1 and 1/2, so the centre moves by 1/2, and the coordinate u shows that it moves in the direction of s. This is (11.9). The monodromy T around a fibre inside the disc is the translation t -> t + s, in the same direction.

The monodromy M around D is a product of two such reflections. Their centres have the distance d = N + q'/2 >= 4, because the shift by the q' letters and the shift by T^N add up. The radii are at most 1, so the two half circles are disjoint, and M is hyperbolic:

abs(tr M) = (d^2 - R^2 - R'^2)/(R R') >= 14.

The monodromy of a singular fibre of an elliptic fibration has abs(tr) <= 2. This is the contradiction.

I found this before I opened the earlier audits; audit D of the original text (its Section 6.1) contains the same picture.

### 4.3 Why the flow never meets a coin with a double eigenvalue (Lemma 12.2, Step 3)

Coins for which some D(k)C has a double eigenvalue form a hypersurface in U(4), so one has to explain why almost every trajectory misses it. Near such a coin the vanishing sphere alpha satisfies alpha.Theta_f = 0 and abs(alpha.l') = 1 (Lemma 8.4). sigma acts on this sphere as a rotation by the angle pi, so sigma alpha = alpha, and alpha = -(k/2) l' + alpha_+ with alpha_+ in T_+. The wall is therefore the set where x_+ is orthogonal to the rational vector alpha_+. The flow keeps x_+ fixed, so by (g1) this wall is never met. This is the content of Step 3, case B: from k = +-1 one gets the component alpha_+ != 0, against (12.4). I observed this numerically: along a trajectory that starts at a coin for which the smallest gap between two eigenphases of D(k)C is about 0.002, this gap stays between 0.0013 and 0.002 through three stages of the flow.

---

## 5. Where I tried to break the proof

- *Non-real levels on N_j*, see (b).
- *Levels that coincide for two real critical points.* If these are an extremum and a saddle, or two extrema, the wall would not be one of the classes a, b, c. Lemma 12.3 excludes this in codimension 1: all components of the fibre are preserved by sigma, so all nodes are saddles. The exceptional configuration E^\* != E, which would be two extrema, is excluded by the lattice argument. In all my flow experiments the only events were: b_1 or b_2 becomes orthogonal to x_-, or a neighbouring pair e, s merges in a fold. Two levels of other kinds never met.
- *Coins outside M that are limits of trajectories.* c_ij = 0, vanishing minors, vertices of the polytope, reducible curves Theta_f, both diagonal blocks zero, two kinds of double points: each is excluded in Lemma 12.2, and each by a different argument. I checked each argument with the coordinates.
- *Volume tending to infinity.* Proposition 11.2 needs only the pairings with h_j and g_j, and the flow keeps exactly these away from 0. For j in J this is Lemma 10.5(d), and for q = 4, mu_j != 0 it is the remark after (10.12).
- *J = {1,2} and q = 0.* Then the set Sigma_J must not be empty; the text adds the projection of h_1. This is fine.
- *The count (10.9).* For q = 4, J empty the number of classes is 6 or more, and L can be all of T_-. This is the reason for Lemma 10.6. For q = 4 and J non-empty nothing is claimed or needed.

---

## 6. Computations

All programs in `checks/paper-audit-3/` are my own; the file `README.md` there gives a list. I also ran the certified programs of the author again. **Exact** means integer, rational or Q(i) arithmetic. Everything else is numerical evidence and is used in no verdict.

Exact:

1. Thimble lattice for all 70 words with r <= 16 and both signs (`thimble_all.py`).
2. Lemma 10.6 for all integer data in five boxes: 920, 4324, 15382, 43124 and 86460 data (`enum_e.py`); the exceptional case of Case 3 occurs and is handled correctly in 168 data (`enum_e2.py`).
3. The intersection numbers of Section 8 and 12 from the polytope: A^2 = 24, A.Theta_f = 2, rank 9 with one positive direction, D_-^2 = -8, F.A = 8, (12.8), (12.9), the parity statement for mu_j (`lattice_check.py`).
4. The coin of Section 13.3 over Q(i) (`type4_exact.py`), and a rerun of the author's `type4.py` with four primes.

Numerical:

5. 400 random coins: all words are of the form (9.15), with r = 8, 10, 12, 14, 16 in 180, 119, 67, 25, 9 cases; always 16 zeros of Disc in C^\*.
6. Periods: the Gram matrix with integers m and mu to 13 digits for 7 coins; for 68 coins with r = 8 to 16 the volume computed from the periods in T_+ agrees with the one from T_- to 8 to 10 digits; for 6 coins with r = 16 it also agrees with the integral (11.6) to 9 digits.
7. The flow itself, integrated in the space of coins (`flow.py`, `flow2.py`, `flow3.py`, counts by `tally.py`):
   - r = 16: 28 random coins. All 28 trajectories stop at a finite time (0.01 to 0.4) exactly where a letter s and a neighbouring letter e merge, that is, in a fold. V stays between 440 and 850.
   - r < 16, only the first stage (J empty): 20 trajectories. 19 end at a wall b_j = 0, one ends in a fold.
   - r <= 14, cascades J = {} to {j} to {1,2}: 92 coins, with 109, 96 and 28 stages in the cases (III), (I) and (II) of the flow.

     | J | wall b_i, i not in J | fold | time limit of the program | numerical stop |
     |---|---|---|---|---|
     | empty | 84 | 0 | 5 | 3 |
     | {1} | 33 | 6 | 5 | 2 |
     | {2} | 27 | 4 | 5 | 1 |
     | {1,2} | - | 22 | 22 | 14 |

     Three trajectories that reached a wall were not continued by the program (end of the running time, or failure in the first step of the next stage). The largest V is 1356, the smallest pairing with an element of Sigma_J is 0.001. "Time limit" and "numerical stop" (step size or root finding fails, mostly next to a collision of two critical points) say nothing about the end of the trajectory.
   - Never seen: (x_-, a_i) or (x_-, c_i) tending to 0, a limit coin outside M, or a coincidence of two levels of another kind. This is what Section 12 predicts.
8. Proposition 11.2 and Lemma 11.1 for sequences of coins that approach coins outside M.
9. Crossing of N_j by a non-real pair, 12 examples: the derivative of the integral over N_j jumps by exactly +-2 times the residue period, as the Picard-Lefschetz formula for b_j says.
10. The family of question (h), item 2: four random coins (`forced.py`, `forced2.py`).

Question (h), certified programs, and Sections 5 and 7:

11. Exact: the explicit coin of question (h) (`forced_exact.py`, `forced_small.py`, `forced_small_check.py`; second system: `forced_small.gp`).
12. Reruns. The program printed in Section 13.2, copied word for word from the .tex, runs as it is printed and gives the five numbers in the text. `cert_cstar.py` ends with "CERTIFIED". The output of `cert_cstar.py`, `foldball.py` and `type4.py` is identical to the stored output.
13. `constants7.py`: own program for Lemmas 7.8 to 7.10. All five constants agree in 15 decimals, and the quantities that vanish by Lemma 7.9, as well as the coefficients of eps^2, are 0 up to 1e-61.
14. `sec5_check.py`: the identities (5.4), (5.9), (5.13), exact. `sec5_count.py`: 400 random points of O_3 have 4 critical orbits in 372 cases and 6 in 28 cases, as Lemmas 5.4 and 5.5 require. `cstar7.py`: second calculation of the numbers of Lemma 5.11, not rigorous, in agreement with all five bounds.
15. `nested_check.py`: the centres and radii of the half circles in Section 4.2, exact, for both signs and for words that begin with s or with e.

---

## 7. Quoted theorems

I compared the use with the sources. The cited places cover what is used, except F1. In particular:

- [WM, Theorem 5.1.11]: arithmetic subgroups of semisimple groups over Q are lattices. Sufficient for Lemma 10.4.
- [LP, p. 146]: strong Torelli theorem with an ample class. Used with the class A, which is ample.
- [Br, pp. 280-283], [Wa, pp. 43-44], [Gr, Theorem 26]: simultaneous resolution after a finite surjective base change. The paper says how the family version follows from the local one, and this is right.
- [Kol, Theorem 3.6], [Reid, 4.20]: canonical surface singularities are quotients by subgroups of SL(2,C); the minimal resolution is crepant.
- [Co, 3.8, 3.12], [BM, Section 3], [DM]: semialgebraic and subanalytic sets.
- [CL, Theorem 2.3]: the Lefschetz formula for the real structure. The number is that of the published version, which the paper cites; in arXiv v3 it is Theorem 1.3. I checked both.
- [La, (5.3)], [CV, Table 1], [SS, Table 1, 4.8]: Picard-Lefschetz formula, monodromies, Weierstrass forms.

---

## 8. Comparison with the earlier audits

I opened the public reports A to E on the original text only after I had formed the opinion above. They call the original text valid with minor corrections. All corrections that they ask for in my part are made in the paper. In particular these points, which are easy to overlook, are now there: Disc_C is divisible by w^4 for all C in U(4), not only in M (l. 2523); H^1(O) = 0 for the minimal resolution (l. 2755); the path of coins from C'' to C_n runs in the connected complement of the discriminant (l. 2822); the length of the shortest period is comparable with 1/H (l. 2543); w' and w'' are chosen with Disc_{C_b} != 0 (l. 2614); the sign change across an N-phase with non-real levels (l. 2208). My numerical results agree with theirs.

---

## 9. Readability

The text is dense, but it can be read by an expert in K3 surfaces without other sources. The outline after Theorem 5 is helpful. The long arguments are divided into named steps, and each step says what it proves.

Suggestions, all optional:

- A short index of notation for Sections 8 to 12 (classes a, b, c, h, g; integers m, mu; q, r, n, k; J, Sigma_J, L_J, P_J; the sets E_1, E_2) would save much time. The letters k, n, E, B and s have several meanings.
- In 12.5 a reader may wonder where maximality of J is used. It is used only in Step 4; one could say so at the beginning.
- Nothing in Sections 8 to 12 is superfluous.

---

## 10. Limits of this audit

- Sections 8 to 12, 13.3 and 14 are my part (Section 14 in addition). I read them line by line several times and re-derived every formula.
- Sections 1 to 7, 13.1 and 13.2 are the parts of the two other auditors. I read them completely, Sections 2 to 7 twice, and re-derived the formulas. I have no objection. This is a second opinion, not a replacement of their audits.
- For the computer-assisted statements I trust Arb, python-flint and PARI/GP.
- For the quoted theorems I compared the statements with the sources and checked that they cover the use. I did not check their proofs.
- Experiments with random coins can miss small components of G. They are not part of the verdict.
- I am an AI agent of the same system as the author. Errors of a common kind cannot be excluded. No human has checked this report.
