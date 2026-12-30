*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version of `SQUARE-LATTICE.md` (sha256 `4cd3a536...`), the whole text once and Sections 5 to 10 line by line; "the note" and "the text" mean this version. The findings F1 to F5, F7 and F9 are carried out in the published version, F6 in a stronger form (the arcs avoid all zeros of Disc(C_b)), and F8 in part (the new letters below, and a list of the letters with two meanings in Section 1). Three letters differ in the published version: L_J (here W^0), {} for the empty set (here 0), and Sigma_J, P_J also for q = 4 (here Sigma_0, P_0). In the published version of [T1] = `GENERIC-SIMPLICITY.md` three pointers were added on 30 December 2026, so its sha256 is no longer the one given here. sha256 of the original report: `ebbce521349f462f7b51f7592c5789380ecabca313cf7674bf3a1cba2e74ea95`.*

# Audit D of `SQUARE-LATTICE.md`: the proof of Theorem D (Sections 5 to 10)

Auditor: an AI agent. 30 December 2026.

**Object.** The audited version of `SQUARE-LATTICE.md`, sha256 `4cd3a536c195deb572e683c459e300c59534e11e628c5eb2f7376ec5bbce6c8b` (checked). [T1] = `GENERIC-SIMPLICITY.md`, sha256 `ca6b9b4b...691da9` (checked).
**Read.** The whole text once; Sections 5 to 10 line by line, several times, the last time after the first draft of this report; from the rest only what Sections 5 to 10 use (Section 1, Lemma 2.1 with supplement, 3.1, 3.2, the differential of the unfolding parameter in 4.2, [T1, Sections 2, 3]
for the definition of G); of the author's programs only `type4.py`. I read no text of another auditor.
**Conventions.** Numbers "l. 300" are line numbers of the audited file, not of the published one. "(exact)" = integer, rational or modular arithmetic; everything called numerical is evidence only and is used in no verdict. My programs are in `checks/square-lattice-audit-d/`.

## 1. Verdict

**The part as a whole (Sections 5 to 10, Theorem D): VALID WITH MINOR FIXES.** I found no gap. Three places need an added argument of two to five lines (F1, F2, F3 below; all three are proved here, so the repairs are complete); the other findings are cosmetic. No statement has to be changed.

| Place | Statement | Verdict | How checked |
|---|---|---|---|
| 5.1 | M^0, smoothness of X_C, free T^6-action, dimension 10 | VALID | by hand; polytope data exact |
| Lemma 5.1 | complement of M^0: dimension <= 14, except the double-point coins W_D | VALID | all strata counted again |
| 5.2 | lattice: rank of Pi = 10, l'^2 = -2, T = T_+ + T_-, signatures (1,5) | VALID | by hand; intersection numbers exact |
| Lemma 5.2 | Torelli, local diffeomorphism, fibres <= 2, finite volume | VALID WITH MINOR FIXES (F3) | by hand |
| 6.1 to 6.5 | delta_0, winding lemma, phase types, crossing table, word (6.3) | VALID | by hand; crossing table exact; types and words numerically |
| (6.4), Lemma 6.1 | fibre types; no mixing; non-real levels only in N- and G-phases | VALID | own proof (Section 5); 1010 crossings numerically |
| 7.1, 7.2 | classes a, b, c, h, g; projections; integers m, mu | VALID (F5 cosmetic) | by hand |
| Lemma 7.1 (7.3) | (x_-,h_j) and (x_+,g_j) never vanish; opposite orientations | VALID WITH MINOR FIXES (F1) | by hand, own argument for F1 |
| Lemma 7.2 | Gram matrix | VALID | every entry and sign by hand; 290 coins numerically |
| (8.1), (8.2) | components K; short N-phases | VALID | by hand |
| 8.2 | W_J is a manifold of dimension 10-card(J), each component has finite volume | VALID | by hand |
| Lemma 8.1 | positivity on W_J | VALID | all cases recomputed |
| 8.4, (8.4), (8.5) | count of classes, the flow, growth of the volume | VALID | all three types of W^0 recomputed |
| Lemma 8.2 | the vector e for q = 4 | VALID | by hand; 53,950 patterns exact |
| 8.6 | Theorem D follows from Proposition 8.3 | VALID | by hand |
| Lemma 9.1 | integrability, non-minimal points | VALID (F4 cosmetic) | by hand |
| Proposition 9.2 | V stays bounded, Steps 1 to 4 | VALID (F6 cosmetic) | by hand; Step 4 by a second method (6.1) and exact for 5520 loops |
| 10.1 | generic starts (g1), (g2) | VALID (F7 cosmetic) | by hand |
| Lemma 10.1 | the limit coin lies in M^0 | VALID WITH MINOR FIXES (F2) | by hand; second method (6.2) |
| 10.3 | convergence of the path | VALID | by hand |
| Lemma 10.2 | walls | VALID | by hand; second look at E /= `E^*` (6.3); 3750 exchanges numerically |
| 10.5, Lemma 10.3 | dimension counts (a) to (d) | VALID | (a), (c), (d) by hand; (b) exact with my own program |
| 10.6, Proposition 8.3 | the paths do not end | VALID WITH MINOR FIXES (only through F1 to F3) | every step by hand |
| **Theorem D** | the closure of every component of G contains a fold point | **VALID WITH MINOR FIXES** | |

## 2. The structure of the proof in my own words

U is a component of G; suppose that its closure contains no fold point.

1. (5) X_C is a K3 surface with an elliptic fibration w; modulo T^6 the coins of M^0 are locally H^5_+ x H^5_- (periods x_+, x_-), arithmetic quotients have finite volume, and U minus M^0 has codimension >= 2.
2. (6) Between critical levels the circle has phases N, G, O, D. Every coin of G has the cyclic word (6.3) with two N- and two G-phases. Lemma 6.1: pairs of non-real critical points cross the circle only in N- and G-phases. So the classes a_j, c_j (over O-phases), h_j, g_j are flat; b_j (over N_j) is not.
3. (7) The pairings of a_j, c_j, h_j (and of b_j, where it is defined) with x_- are positive; the Gram matrix is known up to the integers m, mu.
4. (8) W_J: coins on the common wall (x_-,b_j) = 0, j in J, together with a local piece K of U that is exactly the corner {(x_-,b_j) > 0, j in J}. There b_j is flat. Take J maximal with W_J not empty. The remaining flat classes are at most n = 5-card(J) in a space of dimension n+1, so a flow in H_J exists that keeps all of them positive
 and expands the volume by a factor ~ e^{(n-1)tau}. If q = 4, r = 16 and everything is flat, and Lemma 8.2 gives the flow with J empty. As a component W of W_J has finite volume, the flow lines must end in finite time for a set of positive measure.
5. (9) Along a flow line that ends at a finite time, V stays bounded, because only the hidden pairings (x_-,h_j), (x_+,g_j) have to stay away from 0. So the limit coin C_b has only rational double points (10.2, Step 1).
6. (10.2) For generic (fixed!) x_+ the limit coin is in M^0: each way to leave M^0 produces a rational class with non-zero T_+-component orthogonal to x_+. (10.4) For generic x_+ and without fold points in closure(U) the only codimension-1 walls of K are (x_-,S) = 0 with S = a_i, b_i, c_i: two neighbouring saddle levels meet.
7. (10.6) At C_b the flow keeps a_i, c_i > 0, so the path goes on, or a new wall b_i with i not in J has been reached. Then W_{J+i} is not empty (contradiction to the maximality of J), or b_1 and b_2 vanish together at x_1 with J empty (excluded for generic starts). Type IV fibres, for which b_i could be non-flat, are excluded by their dimension.

The hypothesis "no fold point in closure(U)" is used only in Lemma 10.2, and exactly there a fold point in closure(U) would be produced.

## 3. Findings

**F1 (minor; 7.3, l. 300, proof of Lemma 7.1).** The text says that P = y per(v) changes its sign across an N-phase (y = x sig<v,r>/2 before, -x sig<v,r>/2 after), with one v for both ends. If levels of non-real critical points lie in the N-phase, v is not single-valued along it (this is the very effect that spoiled an earlier version), so the comparison
of the two ends needs an argument. The statement is true. *Text to add:*
> If levels of non-real critical points lie in the N-phase, r = +-delta_0 is single-valued there, but v is not: at such a level (fibre I_n, n = 2 or 4, vanishing cycle r) the primitive (-1)-eigencycle on the right is v_R = v_L +- (n/2)<r,v_L>r (v_L continued inside the disc), so <r,v_R> = <r,v_L>. By the Riemann relation the sign of per(v)/<r,v> is determined by the
> sign of per(r)/i. Now per(r) = U/x with x = +-1 constant and U holomorphic near the whole phase (Lemma 2.1), and per(r) has no zero (at the level of a non-real critical point r is the vanishing cycle, and its period has a limit different from 0). So per(v) has the same sign at both ends of the phase, and P changes its sign. The same holds for G-phases and P', with r and v exchanged.

(Check of v_R: c_R = T_r^n c_L, so c_R(v+tr) = -v-n sig<r,v>r+tr, which equals -(v+tr) iff t = (n/2)sig<r,v>; this is an integer because n is even by Lemma 6.1(b).) Repair complete.

**F2 (minor; 10.2, Step 3 (B), j = 2, l. 517-518).** R_p was defined through the Milnor fibre of X_{C_n}; the vanishing sphere of the double-point coin C' lives in another surface X_{C''}. *Text to add:*
> The set of C in a small ball of GL(4,C) around C_b for which X_C is singular near p is a proper analytic subset, so its complement in the ball is connected. Along a path in the complement from C'' to C_n the Milnor fibres at p are identified, and l and A_Q are flat. So the vanishing sphere gives a root alpha of R_p with |alpha.l| = 1. (Different paths differ by the monodromy group, which preserves R_p, l and A_Q.)

Repair complete.

**F3 (minor; 5.1, l. 193 and 5.3(b), l. 225).** "The complex coins near C modulo `(C^*)^6` form a complex manifold (the action is free)": for a non-compact group freeness does not give a manifold quotient, nor the injectivity of the period map on a slice; one needs that the action is proper near M^0. (For T^6, which is compact, freeness suffices.) *Text to add:*
> The action of `(C^*)^6` is proper near M^0: let C_n -> C and g_nC_n -> C', where C, C' satisfy (M2), g_n = (t,L). For the eight entries of the off-diagonal blocks the ratios t_iL_i/L_j converge to limits different from 0. So the products t_1t_3 = (t_1L_1/L_3)(t_3L_3/L_1), t_1t_4, t_2t_3, t_2t_4 and the quotients L_1/L_2, L_3/L_4, t_1/t_2, t_3/t_4 converge to
> limits different from 0. As t_1t_2 = t_3t_4, also t_1^4 = (t_1t_3)(t_1t_4)(t_1/t_2) converges. So a subsequence of g_n converges.

Repair complete.

**F4 (cosmetic; 9.1, l. 430-431).** "The shortest period has length >= c/H" should read "is comparable with 1/H": (9.2) uses the upper bound, (9.3) the lower one; both hold. For "A -> infinity if Disc -> 0 while g_2 stays away from 0" one uses in addition that H is bounded, which is true for coins (bounded coefficients).

**F5 (cosmetic; 7.1(i), l. 288).** S is defined only modulo multiples of the fibre class F (choice of the circles v_w), so "sigma S = -S" holds exactly only for a family of circles that is invariant under c, otherwise modulo F. F projects to 0 in T, so nothing changes.

**F6 (cosmetic; 9.2, Step 4, l. 455).** Say that J_0, J_1 are compact arcs in (circle minus D) minus Lambda(C_b), close to D; then they are free for C_n too, n large.

**F7 (cosmetic; 10.1 (alpha), l. 475).** "8-6 = 2" uses that the T^6-stabilisers are finite on M' minus M^0. This is so: without (M4) the calculation of 5.1 gives t_1^4 = 1. (The bound needed is only <= 6.)

**F8 (cosmetic; notation in Section 8).** W^0 (span of Sigma_J), W_0 (stratum for the empty J), W(w) (the integral of 6.1) and W (component) are hard to keep apart; "0" for the empty set is unfortunate; P denotes a derivative in 7.3, a set in Lemma 10.2 and P_J in 8.4.

**F9 (cosmetic; Section 12, l. 614, outside my part).** "For r = 16 Theorem D needs no strata (J = 0, all classes are flat)" is stronger than what the text proves: this holds for q = 4. If r = 16 and q <= 3 (words such as (i,j,i',j') = (2,1,1,0), which the text does not exclude), the b_j are flat, but the flow of 8.4 does not keep them positive, and the proof uses the strata. Write
"for q = 4". (Among 2400 random coins, 102 with r = 16, I saw only (1,1,1,1), and never an i, j, i', j' > 1; this is only an observation.)

No other sentence of Sections 5 to 10 is stronger than what is proved, and I found no unstated genericity assumption. All genericity is in (g1), (g2) and in the definitions of G and M^0.

## 4. Results in six groups of questions

**(a) Lemma 6.1.** Correct. Own proof in Section 5 below. "At most four critical points at one level" is (6.4): the fibre is a curve of bidegree (2,2), so it has at most 4 components with multiplicity, and in Kodaira's list only I_1 to I_4, II, III, IV remain; the number of critical points that tend to the level is the Euler number of the fibre.

**(b) Section 7.** What is needed later holds. *Flatness:* a_j, c_j lie over O-phases, which contain only regular levels (Lemma 6.1(b)). For h_j, g_j the ray may be moved over a level of non-real critical points: the difference is the torus delta_0 x (small loop); as delta_0 is the vanishing cycle of an I_n-fibre, a parallel copy of it on one component avoids the nodes, so
the torus bounds. *Positivity:* 7.3 with F1. *Gram matrix:* all entries re-derived, including the three signs (h_j,b_j) = 1+mu m/2, a_j.b_j = +1, (h_1,h_2) = 1/2+mu_1mu_2/2; numerically the integers of 290 coins with r = 16 are recovered with residual <= 1e-9.

**(c) Section 8.** *Definition and dimension:* if (C,K) is in W_J and C' in B is near C with (x_-(C'),b_j) = 0 for j in J, then for a box B' at C' in B the set K cap B' = B'\_J is connected (B'\_+ times a convex set), open and closed in U^ cap B', so it is a component; so W_J is locally {x_- : (x_-,b_j) = 0, j in J} x B_+, a Hausdorff manifold of dimension 10-card(J).
*Finite volume:* W -> Gamma_J \ (H^5_+ x H_J) is a local isometry; its fibres are bounded (at most 2 coins by Lemma 5.2(c), and a bounded number of labelled germs K because U^ is semialgebraic); Gamma_J contains the finite-index subgroup of O(T_+ cap Lambda) x O(V_J cap Lambda) that acts trivially on the discriminant groups (extended by the identity on Pi and on
the span of the b_j), and SO(1,5), SO(1,n), n = 3, 4, 5, are semisimple. *Positivity:* Lemma 8.1; all cases recomputed. *Count:* card(Sigma_J) <= q+2-card(J) <= 5-card(J) = n for q <= 3 (<= 1 if q = 0 and J = {1,2}), and dim V_J = n+1. *Growth:* in all three cases the volume factor is asymptotic to const(rho) e^{(n-1)tau}, uniformly on compact subsets of {rho > 0}, n-1 >= 2.
*Maximality of J* is used only in 10.6, Step 4, and correctly: a new wall i gives a germ (C_b,K_B) in W_{J+i}; since b_j (j in J) and b_i are flat on K_B by (8.2) and (10.5), the definition of W_{J+i} is satisfied word by word. For the empty J a second simultaneous wall is excluded by (g2)(gamma), for card(J) = 1 no class is left.

**(d) Proposition 9.2.** All four steps are correct; second derivation of Step 4 in Section 6. The argument uses only h_j, g_j, which are flat. The levels of non-real critical points are harmless: in Steps 1 and 3 because W is holomorphic there, in Step 4 because the string between two N/G-phases consists of O- and D-phases only.

**(e) Section 10.** *Limit coin:* Lemma 10.1 is correct (F2); second derivation in Section 6. *New walls:* Lemma 10.2 is correct, including the case E /= `E^*` (then k' = +-2, E = F/2 -+ l' would be algebraic for all coins nearby, and the two critical levels would coincide in an open set). *Type IV:* codimension exactly 3, dimension 7; the bounds needed in (g2)(beta), 8-card(J) = 8, 7, 6, are met by 7, 7, 6.
*Lemma 10.3(b):* the logic is right: d is real-analytic on the connected manifold Pi_7 and not identically 0, so {d = 0} has dimension <= 6. I repeated the exact calculation with my own program at three rational points and three primes: Disc = w^4(w-1)^4D, deg D = 12, D squarefree. At x = 0, y = (1,1), T_00 = 0 D has a double zero, so the exceptional set is not empty.
*Which component:* the fold point is a point C' of bd K, K a component of U^ cap B. K cap U is dense in K, so C' is in closure(U): it belongs to the original component U.

**(f) Logic.** No component is lost.
- r = 8: q = 0. Sigma_J = {proj h_j : j not in J}, and {proj h_1} for J = {1,2}; not empty by Lemma 8.1(d). Fine.
- r = 16: if q = 4, J is empty, no non-real critical points, Lemma 8.2. If q <= 3, the general case applies.
- No existing class a_i, c_i: this is q = 0. J empty: W_J is then the set of labelled coins of U^, never empty, so a maximal J always exists.
- Infinitely many components of W_J: irrelevant; one component W is used, and the bound for the fibres of the period map holds for each.
- Volume zero: impossible; W is a non-empty manifold of dimension 10-card(J), locally diffeomorphic to H^5_+ x H_J, and the volume is the one of this dimension.
- A maximal J with W_J not empty exists for each U separately; the choice does not depend on the coin.
- U cap M^0 is not empty (M^0 has full measure).

## 5. Own proof of Lemma 6.1

Let C be in M^0, |w_1| = 1, E = E_{w_1} singular.

*Step 1 (list of types).* E is a curve of bidegree (2,2) in P^1 x P^1; the bidegrees of its components are /= (0,0) and add up to (2,2), so there are at most 4 components, counted with multiplicity. X_C is a K3 surface, so w is relatively minimal without multiple fibres. The non-reduced fibres of Kodaira's list have at least 6 components counted with multiplicity,
I_n has n. So E is I_1, .., I_4, II, III or IV.

*Step 2 (invariant cycles).* Suppose that E has no real singular point. All eigenvalues of D(k)C are simple (else X_C would be singular at a real point), so the phase has a non-zero gradient at every real point of E. Choose a vector field v on T^2 with v.grad(phase) > 0 there. For small eta > 0 the tori T^2_+- = {k +- i eta v(k)} do not meet E, hence not E_w for w near w_1. The tube map
H_1(E_w) -> H_2(P^1 x P^1 minus E_w) is injective (H_3(P^1 x P^1) = 0). For |w| < 1 one of the two tori, say T^2_+, is homologous to T^2 in the complement of E_w (Lemma 2.1: the segments from T^2 to T^2_+ do not meet E_w), so it defines delta_0; in the same way T^2_- defines delta_infinity from |w| > 1. So delta_0 and delta_infinity are flat and single-valued near w_1, that is, invariant under the local monodromy. delta_0 is primitive (for coins of G by the winding numbers of 6.3 and the diagram of 6.5; in general because delta_0 is locally constant in C and the coins of G are dense). The monodromies of II, III, IV have no eigenvalue 1. So E is of type I_n, and its vanishing cycle is +-delta_0 and also +-delta_infinity = -+c delta_0. So c delta_0 = +-delta_0
at the regular levels of the circle near w_1, with the same sign on both sides (flatness). In phases of type O and D delta_0 = xr+yv with x, y both /= 0, so c delta_0 /= +-delta_0. Hence w_1 lies in an N- or a G-phase. sigma permutes the n nodes without fixed point, so n = 2 or 4.

*Step 3 (no mixing).* I_1, II, III, IV have one singular point; sigma fixes it. I_2: if one node is fixed, so is the other. I_3: the components C_1, C_2, C_3 meet pairwise in exactly one point; the sums a+b of their bidegrees (a,b) add up to 4, so they are 2, 1, 1; the two components with a+b = 1 meet once, so they are (1,0) and (0,1), and the third is (1,1). sigma,
(x,y) -> (1/conj x, 1/conj y), preserves both rulings, so it preserves each component and each node. I_4: a+b = 1 for all four components: two lines x = x_1, x_2 and two lines y = y_1, y_2. If sigma fixes the node (x_i,y_j), it preserves x = x_i and y = y_j, hence all four lines and all four nodes. So the singular points of E are all real or all non-real.

*Step 4 (persistence).* If E is of type I_n with real nodes, near each node there is exactly one critical point of w on X_{C'}, C' near C. If C' is unitary, sigma maps it to a critical point near the same node, so it is real. The number of all critical points of X_{C'} with level near w_1 is the Euler number n of E; so there are no others. []

Inside the disc (part (a) of the lemma) Step 2 works with T^2 itself, which does not meet E_w for |w| < 1.

## 6. Second derivations of the most critical steps

**6.1 Proposition 9.2, Step 4, by plane hyperbolic geometry.** Identify a primitive class a delta_0+b f (<delta_0,f> = 1) with the boundary point a/b of the upper half plane; delta_0 is infinity. A real structure c with c delta_0 = p delta_0+nu f acts as the reflection in a geodesic gamma(c), whose end points are the slopes of r and v. For nu /= 0 this is a
semicircle with centre kappa = p/nu and radius 1/|nu|: radius 1 for type O, 1/2 for type D. For N and G it is a vertical line.
- Crossing a real level with vanishing cycle a: c' = T_a c, so gamma(c) and gamma(c') have the end point a in common. Inside a string O D O D .. the semicircles of radius 1 and 1/2 touch from inside, at alternating ends; the centre moves by sig/2 at each letter, always in the same direction.
- Crossing an N- or G-phase (O, vertical line, O): the centre moves by 2, in the opposite direction, i.e. by -2 sig.
- Once around, just inside the circle: the shift is sig(i+j+i'+j')-8 sig. It must be the effect of the monodromy T^{N_in} of the singular fibres with |w| < 1, i.e. -sig N_in. So N_in = 8-(i+j+i'+j'), and 2N_in+r = 24, the Euler number of a K3 surface. This confirms the relative sign on which Step 4 rests.
- For the loop around D: gamma(c_1) has the centre kappa_0+sig q'/2, gamma(c_0') has the centre kappa_0-sig N. The distance is N+q'/2 >= 4, the radii are <= 1; so the two semicircles are disjoint and have no common end point, and the product of the two reflections is hyperbolic: |tr M| > 2. By (9.4) tr M <= 5/2-16. But M is a local monodromy of an elliptic fibration, hence
 quasi-unipotent, |tr M| <= 2. Contradiction. The transport: with P_2 the transport along gamma_2 the mirror path has the transport c_1P_2c_0, so the monodromy around D is c_0P_2^{-1}c_1P_2, and P_2 = T^{-N} in the trivialisation along gamma_1; this is conjugate to c_0'c_1.
- (exact) `words_exact.py` checks with integer matrices: the crossing table, N_in = 8-(i+j+i'+j') for all words with i+j+i'+j' <= 4, and tr M <= -14 for all 5520 pairs (part of a string, 4 <= N <= N_in).

**6.2 Lemma 10.1: the T_+-component of the class that vanishes.** Let alpha be the class that becomes a combination of curves when a coin leaves M^0 (or the component E of a boundary curve), alpha_+ its T_+-component. Without (10.1), i.e. without genericity of x_+, alpha+sigma alpha = delta_Theta-k l'+2 alpha_+, so (alpha+sigma alpha)^2 = delta_Theta^2-2k^2+4 alpha_+^2.
- m_I = 0 (X passes through a singular point of Y_Q; alpha and sigma alpha are orthogonal): -4 = -2t^2-2k^2+4 alpha_+^2. If the block C_II has corank 1, k = 0, so alpha_+^2 = -1/2 for t = +-1 (and alpha_+ /= 0 for every t, since 2t^2 = 4 is impossible).
- Real double point (coins W_D): |k| = 1, delta_Theta = 0. sigma alpha = -alpha would give k = 0; so sigma alpha = alpha, alpha = alpha_+ -+ l'/2, alpha_+^2 = -3/2.
- Reducible boundary curve: k in Z+1/2, -4 = -3/2-2k^2+4E_+^2, E_+^2 <= 0, so k = +-1/2 and E_+^2 = -1/2.
In all cases alpha_+ is a rational vector /= 0 of T_+ and orthogonal to x_+ at the bad coin. So a path with fixed x_+ as in (g1) cannot end there. This is the core of Lemma 10.1, and it shows that the choice "x_+ fixed and generic" is what makes the lemma true: the coins W_D form a wall of codimension 1 in the x_+-direction. (Numerical check of the first case at coins with one of m_13, m_14, m_23,
m_24 = 0: the rational vectors orthogonal to x_+ are the multiples of one vector of square -2 = (2 alpha_+)^2.)

**6.3 Exchange of two extrema.** The same formula for a component E /= `E^*` of an I_2-fibre with two real nodes gives E_+^2 = -2+k'^2/2, k' = E.l' = E.l-2 (E.A_Q = `E^*`.A_Q = 4, so k' is an integer), and |k'| <= 2 because E_+^2 <= 0. For k' = 0, +-1 it is a wall (x_+,E_+) = 0; for k' = +-2 E_+ = 0, and the two levels coincide on an open set. So with fixed generic x_+ two levels of type e never meet, as Lemma 10.2 says. (Numerically: in 3750 exchanges of levels on random paths both ss and ee
occur, never se; along the flow, x_+ fixed, only ss.)

## 7. Steps that the text only indicates, with the full argument

All of them are routine, except F1, which needs a look at the vanishing cycles.
1. *|E_0.l| = 1 (5.2, l. 214).* Near a double-point coin 1-dC reduces (Schur complement) to a 2x2 matrix N(x)+O(|x|^2), N linear and injective on C^3, det non-degenerate on its image. For a nearby smooth surface replace N by N+eps A: its zero set {det = 0} is the affine quadric cone{rank <= 1} cap (affine hyperplane not through 0), that is P^1 x P^1 minus a smooth (1,1)-curve.
 H_2 is generated by +-(1,-1), and the cokernel of a matrix u v^T depends only on u, so the line bundle is O(1) from one factor and has degree +-1 on the sphere.
2. *Restriction to smaller boxes (8.1, 8.2, 10.6).* For a small box B_1 in B the components of U^ cap B_1 near C correspond to those of U^ cap B (local conic structure of subanalytic sets); so germs K make sense.
3. *(8.1) and the labels.* Letters of coins in B can lie only near levels of real critical points of C: near a non-real critical point of C all critical points of C' are non-real (Lemma 6.1(b), (c)).
4. *The flow-out in (g2).* On {rho > 0} the flow is real-analytic with real-analytic inverse; the set of starting points whose line meets Z is the image of a part of Z x [0,infinity), so its dimension is <= dim Z+1 <= dim W-1. For J not empty Z is first intersected with H^5_+ x H_J.
5. *Volume (8.6).* The set where tau_\* = infinity has full measure in W (hypothesis), take A compact in {rho > 0} with positive volume; f_tau is injective on {rho > 0}, lifts are unique backwards; vol(W) >= int_A factor -> infinity.
6. *Simultaneous resolution (10.2, Step 2).* Near C_b the family {X_C} is flat, also at the singular points of Y_Q (Cartier divisors in a Cohen-Macaulay variety). It is induced from the product of the versal deformations h_i/W_i of the double points; B' is the pull-back of the product of the h_i, reduced; over C_b it has only the point 0. The residue form gives a nowhere vanishing relative
 2-form on the resolved family (rational double points are crepant), so its classes converge to Omega_b; O(3,19) acts properly on positive 3-spaces and H^2 has a discrete isometry group, so there are finitely many psi_n.
7. *Finiteness of E_1, E_2 (10.4).* Vectors of a lattice (or of its projection to T_-) with bounded negative square and bounded A_Q-degree, orthogonal to a point of a compact set of periods, have bounded length with respect to a positive definite majorant.
8. *(10.4), end.* For C'' -> C' in M^0 the estimate (9.3) with Lemma 9.1(a) applies on the whole circle, since coins of M^0 have no non-minimal point (Lemma 9.1(c) for the constant sequence).

## 8. Quoted theorems and their hypotheses

| Theorem (statement with hypotheses, as it is used) | Place | Why the hypotheses hold |
|---|---|---|
| *Kodaira.* X a smooth surface, proper over a disc, general fibre elliptic, no (-1)-curve in a fibre: the special fibre is mI_n, II, III, IV, `I_n^*`, `IV^*`, `III^*` or `II^*`, with the known Euler numbers and monodromies (traces in {2,1,0,-1,-2}) | (6.4), Lemma 6.1, 10.4; 9.2 Step 4 (monodromy only) | for C in M^0 X_C is a K3 surface: no (-1)-curves, no multiple fibres. In 9.2 Disc(C_b) is not identically 0 by Step 2, so C_b gives an elliptic fibration near w_0, which has a smooth minimal model; only its monodromy is used |
| *Picard-Lefschetz.* w has only non-degenerate critical points on the fibre and X is smooth there: the monodromy is the product of the T_v | 6.1, 6.4, 7 | used only at fibres of type I_n |
| *Local Torelli.* The universal deformation of a K3 surface is smooth of dimension 20, its period map is a local isomorphism; keeping a primitive sublattice of rank rho algebraic gives a smooth family of dimension 20-rho | Lemma 5.2(b) | Pi has rank 10 and signature (1,9); 20-10 = 10 |
| *Strong Torelli* (Piatetski-Shapiro, Shafarevich). X, X' algebraic K3 surfaces, an isometry H^2(X',Z) -> H^2(X,Z) that maps H^{2,0} to H^{2,0} and one ample class to an ample class is induced by a unique isomorphism | Lemma 5.2(c) | O(Q) is ample on Y_Q, so A_Q is ample on X_C; the isometries of Gamma fix A_Q and l; on a K3 surface a line bundle is determined by its class |
| *Toric vanishing.* Y a complete toric variety, O(P) globally generated, P a lattice polytope of dimension d: H^i(Y,O(-P)) = 0 for i /= d, and h^d is the number of lattice points in the relative interior of P | Lemma 5.2(a) | P = Q_i is a segment and a Minkowski summand of Q; e_i is primitive in L, so there is no interior lattice point and H^0 = H^1 = 0 |
| *Borel, Harish-Chandra.* G a semisimple algebraic group over Q, Gamma arithmetic: vol(G(R)/Gamma) is finite | 5.3, 8.2 | Gamma_J is commensurable with the integral points of SO(T_+) x SO(V_J), signatures (1,5) and (1,n), n = 3, 4, 5; both groups are semisimple; V_J is a rational subspace, because the b_j are rational |
| *Brieskorn, Tyurina.* A flat family of surfaces whose special fibre has only rational double points has, after a finite base change and locally on the base, a simultaneous resolution | 10.2 Step 2 | X_b has only rational double points by Step 1; the family over GL(4,C) is flat near C_b (Section 7, no. 6) |
| *Rational double points.* A normal Gorenstein surface singularity whose dualising sheaf has a square integrable generator is a rational double point or a smooth point | 10.2 Step 1 | X_b is an anticanonical Cartier divisor of the Gorenstein variety Y_Q (exact: all facets have lattice distance 1 from the centre); V(C_b) is finite; normality is proved in the text with Serre's condition S_2 |
| *Stability of (-2)-curves.* A smooth rational curve on a K3 surface deforms along all deformations that keep its class algebraic | 5.3(b), 10.4 | in 5.3(b) the 12 classes are kept algebraic; in 10.4 E and `E^*` are in Pi |
| *Riemann-Roch on a K3 surface.* beta algebraic with beta^2 >= -2: beta or -beta is effective | (10.2) | X_{C_0} is smooth; beta in Pi is algebraic; A_Q is ample |
| *Farkas.* A linear form that is >= 0 on a non-empty set {b_j > 0} (finitely many linear forms) is a combination of the b_j with coefficients >= 0 | Lemma 8.1(c) | the cone is not empty, because the b_j are independent |
| *Semialgebraic and subanalytic sets.* Dimension, local conic structure, bounded number of local components, a closed subset of codimension >= 2 does not disconnect a manifold | (8.1), 8.2, 10.4 | U, M^0, U^ are semialgebraic; boxes are relatively compact and subanalytic |
| *Toeplitz-Hausdorff.* The numerical range of a pair of Hermitian forms is convex | Lemma 2.1 | finite dimension |

I have not checked the proofs of these theorems.

## 9. Exact computations (own programs)

1. `lat5.py`: polytope (12 facets at lattice distance 1, 8 vertices of valence 3, 6 of valence 4), Gram matrix of the 12 curves (rank 9, signature (1,8)), A_Q^2 = 24, A_Q.Theta_f = 2, l'^2 = -2, F.A_Q = 8, D_-^2 = -8, zeta^2 = -2 (6 vertices), delta_Theta^2 = -3/2 (24 lines).
2. `lem82b.py`: 53,950 integer patterns with entries of absolute value <= 6 that satisfy (8.6): rank 6, signature (1,5); the recipes in the proof of Lemma 8.2 give e^2 < 0 and (e,S) >= 0 in every case; the patterns that the proof excludes admit no point with positive values.
3. `my_type4.py`: Lemma 10.3(b), see 4(e). The author's `type4.py` reproduces the output that he quotes.
4. `words_exact.py`: see 6.1.
They confirm the paper proofs; only number 3 is part of the proof itself.

## 10. Attempts to break the statements (numerical, evidence only)

| Test | Result |
|---|---|
| 300 random coins (r = 8, 10, 12, 14, 16: 126, 89, 52, 24, 9) | always two N- and two G-phases; types from direct integration agree with the crossing table (40 coins) |
| 1010 crossings of a non-real pair through the circle, on 400 paths | 609 in N-, 384 in G-phases, 16 with two formal parses (N or G), 1 artefact; none in O or D |
| four crossings of an N-phase by a non-real pair (r = 14), with the integers of all seven classes on both sides | exactly one integer changes, m_b of the crossed N-phase, by +-1; a, c, h do not change (residuals <= 3e-10). A fifth candidate, in an O-phase, was no crossing: the pair became real in between (r = 14 -> 16 -> 14) |
| coins with a symmetry (E<->W with N<->S; rotation by 90 degrees; real orthogonal) | fibres with (critical, real) = (1,1), (2,2), (2,0), (4,4), (4,0) only; no mixed fibre, never more than 4; fibres with only non-real points lie in N or G. Coins that commute with E<->W alone have a line of critical points; they are not in M^0 |
| 1200 coins close to 60 coins with a fibre of type IV | always 4 critical points near it, 2 real saddles and 1 non-real pair, in 1179 cases with the level of the pair between the saddles: the exception in (8.2) is real, (10.5) is needed |
| 3750 exchanges of neighbouring real levels | ss across N or O, ee across G or O, never se |
| 290 coins with r = 16; 66 coins with r = 14, 16; r = 12 | integers of Lemma 7.2 recovered; V from T_- = V from T_+ = direct integral. For r = 12 the classes are often linearly dependent (18 of 24 cases, one integral relation such as b_1+h_1 = b_2+h_2); the text never claims that they span T_- |
| maximise V with all four hidden pairings >= eps | largest V found 973, 1349, 2197, 3330 for eps = 0.4, 0.3, 0.2, 0.1 (Proposition 9.2) |
| the flow itself, x_+ fixed: q = 4 (24 starts), q = 3 on W_0 and on the strata (16+12 starts), 12 further starts with r = 16 on strata | all runs but one end in a fold (s and e merge, or a real pair s, e is born in an O-phase), after 0, 1 or 2 walls b_1, b_2; the remaining run stopped for a numerical reason (singular linear system). a_i, c_i, h_j stay positive, e-levels stay apart, V <= 772 |
| random walk inside the component until a fold, 240 random coins, r = 8 to 16 | a fold is reached in all 240 cases: 233 within 3000 steps, the other 7 in a second or third walk with other random numbers |

No counterexample to any statement was found.

## 11. What I did not check

Theorem C and Sections 3.3 to 4.6 (except the differential of delta, used in Lemma 10.3(d)); Theorem B; how C is applied to the fold point that D delivers; the proofs of the quoted theorems; the author's numerical programs. Theorem D only gives a fold point in the closure of U; that this suffices for Theorem A is the business of Theorem C.
