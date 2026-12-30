*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version of `SQUARE-LATTICE-SECOND-PROOF.md`. The findings F1 to F3 are carried out in the published version (F3: the missing modules were added, and all programs named in R9 run); the remarks F4 need no correction. In this report "the note" is the first version of `SQUARE-LATTICE.md`, which is not published. Its passages 10.1 and 10.2(b) are quoted in the appendix of the second proof as (A) and (B); 10.6(b), (c) are now Lemma 10.3(c), (d) of the published note, and 10.6(a) is replaced by the first paragraph of 10.5 there; the numbers in Sections 0 to 7 and 9 are the same. sha256 of the original report: `2fe27e150b9a2291f0110ae383254919d103cbe500f947bed1ebb9e84921b614`.*

# Audit of `SQUARE-LATTICE-SECOND-PROOF.md` (second proof of Theorem D)

30 December 2026. Written by an AI auditor. I read the object and the note completely, made my own pass through R1 to R8 with my own programs, and opened the author's notes and programs only after that. I have not seen a report of any other auditor.

Object: the audited version of `SQUARE-LATTICE-SECOND-PROOF.md`, 55297 bytes, sha256 15d53e35... (checked). "The note": the first version of `SQUARE-LATTICE.md`, sha256 6fa8e770... (checked). "T1": `GENERIC-SIMPLICITY.md`.

## 1. Verdict

**The object as a whole (R1 to R8, second proof of Theorem D): VALID WITH MINOR FIXES.** The proof of Theorem D is complete. I recomputed every line several times and found no gap and no wrong statement in R1 to R8. The fixes concern the text only: a list of corrections that the text refers to does not exist (F1), one sentence on the normalisation det C = 1 is missing (F2), and some programs named in R9 cannot be run because files are missing (F3).

Answers to three questions:

1. *The object line by line:* correct and complete. Details in the table and in Section 3.
2. *The inputs from the note:* each input is used in the form in which the note states and proves it, and its hypotheses hold at the place of use. Six wordings should be made precise (F1). Table in Section 5.
3. *Theorem A:* it follows from Theorem C of the note and the object. Nothing is missing (Section 5). Theorem C itself was not part of my check.

| Part | Statement | Verdict |
|---|---|---|
| R0 | explanation of the gap in Section 8 of the note; plan | VALID |
| R0 | list of inputs | VALID WITH MINOR FIXES (F1) |
| R1 | 1.1 with (1.1); 1.4 with (1.4); 1.5 with (1.5) | VALID |
| R1 | 1.2, 1.3 with (1.2), (1.3) | VALID WITH MINOR FIXES (F2, one sentence) |
| R1 | Lemma 1.1 | VALID |
| R2 | Lemma 2.1 (a), (b) | VALID |
| R2 | Fact 2.2 | VALID (own exact computation) |
| R2 | 2.3 (walls **H**, U_0), 2.4 (finite covering) | VALID |
| R3 | 3.1 with (3.1); 3.2; 3.3; 3.4 with (3.2), (3.3); 3.5; 3.6 with (3.4), (3.5); 3.7 with (3.6) to (3.10) | VALID |
| R4 | 4.1; 4.2 (i), (ii), (iii); 4.3 (iv), (v) | VALID |
| R4 | Lemma F | VALID |
| R5 | Proposition 5.1 (Steps 1 to 4) | VALID |
| R5 | Lemma 5.2 | VALID |
| R6 | Proposition 6.1 (E0 to E5) | VALID |
| R6 | Corollary 6.2 | VALID |
| R7 | corner, Steps 1 to 4: Theorem D for r < 16 | VALID |
| R8 | Theorem D for r = 16 | VALID |
| R7, R8 | Theorem D; Theorem A from Theorem C and Theorem D | VALID |
| R9 | list of numerical checks (not part of the proof) | VALID WITH MINOR FIXES (F1, F3) |

## 2. Findings

All findings are minor. None of them changes a step of the proof.

**F1. R0 and R9 (6).** The audited version refers in both places to a separate list of corrections of the inputs. This list does not exist. So the text does not say which corrected statements it uses. Every input is correct in the form in which it is used, so it is enough to complete the text. Proposed replacement for the bracket in R0:

> (with these precisions. 5.2: that l is not in the span of the 12 curves also follows from (3.1): otherwise l' would lie in this span and be orthogonal to it, so l'^2 = 0, against l'^2 = -2. Lemma 5.2(a): "Q_i has no interior lattice point" means the relative interior of the segment Q_i. 6.3 to 6.5: phases and words are those of the *real* critical levels; non-real critical points over the circle are treated in Lemma 2.1 below. 7.1: a_j, b_j, c_j are defined if no non-real critical level lies on the arc; this holds on U_0. Lemma 9.1: the hypothesis "Disc(C_b) not identically 0" is needed in (a) and (b), not in (c). 10.2(b): the base after the finite base change is contractible, but it may be singular, so it need not be a ball.)

**F2. R1, first line, and 1.2, 1.3.** "det C = 1 (T^6-action)" does not fix C. The change C -> iC keeps det C = 1, replaces w by -w and changes the signs of P_C, eta and Omega. So r and v change their signs and delta_0 does not: N_1 and N_2 are exchanged, and G_1 and G_2 too. The names are therefore no functions on U_0/T^6, only on the covering of 2.4. Nothing else depends on this, because (3.2) to (3.10) and Lemma F are symmetric under the exchange. Proposed sentence at the end of 1.3:

> The normalisation det C = 1 leaves C -> iC free; this changes the sign of Omega and exchanges N_1 with N_2 and G_1 with G_2. On the covering of 2.4 the names are fixed by continuity, and over each of its points we take the representative C with delta_0 = r on N_1.

**F3. R9 and the programs.** corner.py, exits3.py, gramcheck.py and jump.py cannot be run: they import ints_plus, gcross, exits and robustW, and these modules are missing. exits.py, named in R9 (6), is missing too. The programs that belong to the proof (cert16.py, cert16b.py) and states.py, lemmaF.py, cross.py, kink.py run; the first four give what the text says. Add the missing files or drop the references.

**F4. Remarks (no correction necessary).**
- *3.3, last sentence.* With R_i^(k) oriented positively before the crossing, the new class is b_k + R_i^(k); the sign minus is impossible, since (b_k - R_i^(k))^2 = -6. The author's own table of jumps agrees with this.
- *lemmaF.py.* His filter m_S >= -1 is called necessary; for M = 0 it is not. It drops two patterns: m_b = -1, m = (-2;0,0,0), kind A and three double indices, and m_b = 0, m = (2;0,0,0), kind B and three double indices. Both are the negatives delta -> -delta of patterns in his list and give the same polytopes. So his list has 49 patterns and mine 51 (47 without empty index and 4 with one empty and three double indices). Nothing else differs.
- *cross.py.* With the arguments "1 6" it reports for coin 4 a crossing in a phase of type O, which would contradict Lemma 2.1(b). This is an artefact of the step size: the position of the pair at s = 0.124 is compared with the phases at s = 0.126. In 256-bit arithmetic the pair meets the circle at s = 0.12438, at the angle 4.855652, inside the N-phase (4.842247, 4.855854).
- *R7, Step 4.* That the Weierstrass data of C_b are minimal at w_0 also follows from (7.2) alone, since 4 < 12.
- *R6, E5.* The proof uses only that C_b is a limit of coins of U_0. So it shows more: the closure of *every* component U_0 of (U cap M^0) minus **H** contains a fold point.
- *Lemma 2.1(b).* The use of (1.3) in its proof is not circular: it concerns only coins with 16 different levels, and for them every critical fibre has one node.
- *R8, last sentence.* The remark that the flow of Section 8 of the note also works for r = 16 is not needed, and I did not check it.

## 3. Report on eight groups of questions

**(a) R1.** Recomputed: (1.1) from conj p_C(sigma(.)) = p_C/(w^2 det C); the sign rule <a,b> = Im(conj per(a) per(b))/A; the rule c' = T c (the outer path followed by the inner path backwards is a counterclockwise loop); T(a) = a + <kappa,a>kappa; the four lines of (1.2). In (1.3) the four excluded letters (e after N, s after G, s after D(1,1), e after D(-1,1)) give values of (x,y;g) that are not in the list, so the table is forced, and with it the signs on N_1, G_1, N_2, G_2. Lemma 1.1: Re J is monotone between the N-phases because d Re J/d theta = -y|per(v)| and y has one sign there; the signs of the extrema come from the mean value J(0) = 0. (1.5) recomputed with orientations. Test with explicit coins: 480 random coins, r = 8 to 16, no exception (Section 6).

**(b) R2.** Lemma 2.1(a): only I_n has trace 2. (b): among the possible fibres of bidegree (2,2) only I_2, I_3, I_4 have more than one singular point; the class +-kappa is the core of an annulus, so it is flat on B'; B'_- is connected, because {Disc = 0} is there a finite union of graphs of real codimension 2; one coin in B with 16 different levels then gives kappa = +-delta_0; a letter over w_0 would have a neighbouring phase of type O, where delta_0 = +-r/2 +- v/2. All correct. Fact 2.2: recomputed with my own program exactly over Q(i), not only modulo primes: order 4 at 0, degree 20, gcd(Disc/w^4, derivative) of degree 0. **H** is closed in U cap M^0, because a real limit of the q_n would be a degenerate point, and nowhere dense by Fact 2.2. 2.4: the monodromy fixes n and b_1, which span a plane of signature (1,1), and preserves a lattice in the negative definite complement, so it is finite. Test: random coins were moved along geodesics to a wall **H** (256 bits, 200 events, r = 8, 10, 12). The meeting point of p and p^\* lies inside an N-phase in 93 cases and inside a G-phase in 107 cases, never in another phase; at all 200 points g_2^3/Disc > 1e18, so the fibre is of type I_2 and not a fold.

**(c) R3.** l.C_n = 1 (the kernel on C_n is O(-1), so the cokernel has degree 1); l^2 = 4 (chi(Lambda_C) = 8 - 4 = 4); A_Q.C_n = 2 and A_Q^2 = 24; so l'^2 = 4 - 12 + 6 = -2, and D_-^2 = -8. The Gram matrix (3.2), with the components +-(e_{a+1} - (1/4)sum e) of S_h in A_Theta and the sign -<alpha,beta> for "outward against counterclockwise"; (3.3); 3.5 (each node of S_h changes exactly one of the two sums by +-1); (3.4). The count in 3.7: P + sum i_q = 4 = P + (single) + (empty). (3.7) from the projection of b_1, with beta^2 = -m/2 for m empty indices; (3.8) to (3.10) by direct expansion. All correct. Test with own periods: 112 coins with r = 8, 10, 12, 14, 16 (Section 6).

**(d) R4.** 4.1: in the case (S,S') = 0 one gets m^2 + m'^2 = 4 with non-zero integers, in the case (S,S') = 2 one gets |m_b| = 1/(1+c); both are impossible. A generic segment then shows that a whole set of walls without facet can be dropped at once. 4.2: Pi lies in cl B, otherwise P contains a neighbourhood of an ideal point. (i), (ii), (iii) recomputed, with the complete list of vertices and the last step (sum m_i^2 = 0 mod 4 against 1, 2, 3, 5). 4.3: (iv), (v) recomputed.
*Finite volume* is used in the right form. Ideal vertices are allowed: 4.2 uses only X^2 >= 0 on cl Pi, and the cases with X^2 = 0 are treated (q = 3/2 and q = 2 in (ii)). For M = 0 finite volume gives "L is bounded, and no t in L has |t|^2 > 2 and |t-**1**|^2 > 2"; both follow from the volume element dt dy/y^5.
*Empty indices* are treated correctly. The vectors rho_i are chosen, they are not classes, and the m_i of two or more empty indices need not be integers. (i) and (ii) use no integrality of these m_i; (iv) uses integrality only after (3.6) has excluded that the index 1 is empty; in (iii) and (v) no index is empty.
Own exact enumeration of integer patterns: 92917 checks, no counterexample (Section 6).

**(e) R5.** (5.2) recomputed from c = ((p,(1-p^2)/nu),(nu,-p)). nu = -2xyg has the values -1, -2, 1, 2 and one sign in each quadrant. kappa = p/nu increases by 1/2 at each of the four kinds of letters. Recomputed: the orientation of the turn, Mon = T^{-N}c_aT^Nc_b, and kappa(T^{-N}cT^N) = kappa(c) - N. N >= 4 because of the fibre I_4 at w = 0. nu/nu' + nu'/nu <= 5/2 and nu nu' >= 1 give tr <= 5/2 - (N+q/2)^2 < -2. Exact test: 2520 cases, no exception, largest trace -14. An independent consistency check: a non-minimal point takes at least 12 of the 16 levels, and after minimalisation the fibre has Euler number at most 4, so its trace is at least -1; the formula gives at most -14. Lemma 5.2: H^{-1} times the logarithm is bounded in L^{1+eps} of the circle, uniformly in n; f_n has only logarithmic singularities, so it lies in H^{1+eps} with bounded norm; hence |J_n'| <= const (1-|w|)^{-1/(1+eps)}, and the Hardy-Littlewood lemma gives a uniform Hoelder bound on the closed disc.

**(f) R6.** *E1:* Z is T^6-invariant with dim Z <= 14 and the action is locally free, so the periods of the coins in Z form a countable union of images of dimension <= 8; the cone from Per(m_0) has dimension <= 9 < 10. The psi_n are finitely many, because the isometry group of the lattice acts properly discontinuously on positive 3-planes and both sequences of 3-planes converge. The exceptional set does not depend on the target. *E2:* (6.2) recomputed. With S = eps S~, kappa' = eps kappa~ all critical points near q_0 stay in a bounded region, and the two limits are S~ = +-(1-|alpha|^2)^{-1/2}. |alpha| < 1 gives two extrema, |alpha| > 1 a non-real pair; |alpha| = 1 is excluded by (Z2), and dim (Z2) <= 14 because Q_E is non-degenerate for one E. In the second case the argument with many points w_1 is correct: the left-hand limits come from a finite list of positive numbers, and the right-hand sides tend to 0. (Here the phase is always of type G: each of the two real branches of the hyperbola meets the core of the annulus once, so c kappa_0 = -kappa_0. My test agrees.) *E3:* the limit coin lies in U and in **H**, and Lemma 2.1(b) applies to it. *E4, E5:* correct; E5 produces a fold point in the closure of U, exactly as defined in Section 0 of the note. *Corollary 6.2:* Per is a local isometry whose image has full measure, so vol(P_-)vol(P_+) <= vol(M_0^) < infinity by Lemma 5.2(c) of the note, applied to the connected set U_0.

**(g) R7.** Proposition 5.1 and Lemma 5.2 apply, because the facets in (7.1) are walls R, not walls a, b, c, h. The limit coin C_b exists because U(4) is compact. Step 1: the four phases keep positive length. Step 2: p_1 must tend to a point where Re J_b and Im J_b are both extremal; this is the common end point w_0 of N_k^b and G_j^b. Step 3: only s, e, p_1, p_1^\* tend to w_0. So the order of the discriminant is 4, while the monodromy maps delta_0 to -delta_0 and has trace -2. The comparison is correct: in Kodaira's list the trace is -2 only for I_m^\*, with order 6 + m. In Section 4 I give two other ways to the contradiction, one through Euler numbers and lattices, one through the exact monodromy matrix.

**(h)** Search for a component without a fold point: see Section 7.

## 4. The most critical step: own second derivation of R7, Steps 3 and 4

I consider the corner to be the most critical step: everything else prepares it. Steps 1 to 3 of R7 are used up to the statement that exactly the four levels p_1, p_1^\*, one letter s and one letter e tend to w_0. The trace, the order of the discriminant and Weierstrass data are not used.

Let D be a small closed disc around w_0, symmetric under w -> 1/conj w, such that w_0 is the only zero of Disc(C_b) in D, and let n be large. In D the coin C_n has exactly four critical levels in four different fibres of type I_1: p_1 and p_1^\* with the cycle delta_0, and the two letters with the cycles x and 2delta_0 - x, <delta_0,x> = 1, up to signs. (From N_k to G_j these are v and then 2delta_0 - v or its analogue; from G_j to N_k the same with r. This follows from (1.2) in all four quadrants.)

1. *The part N_n of X_{C_n} over D.* It is E x D^2 with four 2-handles along these cycles. So its Euler number is 4, and H_1(N_n) = Z^2/<delta_0,x> = 0.
2. *Limit.* S_b has only rational double points (10.1), so near C_b there is a simultaneous resolution over a base B' as in E1. If B' is small, no surface of this family has a critical point of w over the boundary of D. So along an arc in B' from C_n to C_b Ehresmann's theorem for manifolds with boundary applies: N_n is diffeomorphic to the part N_b over D of the K3 surface of C_b. Its fibration is relatively minimal, as every elliptic fibration on a K3 surface, and N_b retracts to the fibre F_0 over w_0. Hence e(F_0) = 4 and H_1(F_0) = 0.
3. *Kodaira's list.* Euler number 4 occurs only for I_4 and IV. H_1(I_4) = Z, so F_0 is of type IV, and H_2(N_b) modulo the fibre class F is the lattice A_2 (negative definite).
4. *Contradiction.* The paths of R_1^(k) and R_1^{+(j)} can be chosen inside D. This gives two classes S_-, S_+ in H_2(N_n)/ZF with square -2, sigma S_- = -S_- and sigma S_+ = S_+. The antiholomorphic map sigma maps N_n to itself and preserves the orientation, so it preserves the intersection form, and S_-.S_+ = -S_-.S_+ = 0. But two roots of A_2 have the product +-1 or +-2, never 0. []

(H_1 is needed to exclude I_4: the lattice A_3 does contain two orthogonal roots.)

*A third way.* The product of the four twists around the boundary of D is exactly -T^{-2}, T the twist along delta_0 (this is the author's own check at the end of R7; I confirmed it for all four quadrants, also from the real structures, in exact arithmetic). For M = -T^m one has <a,-Ma> = -m<delta_0,a>^2. For a fibre I_m^\*, m >= 0, this is never positive; for -T^{-2} it is positive for some a. The sign does not change under conjugation in SL(2,Z). So -T^{-2} is not the monodromy of any Kodaira fibre, and the contradiction follows without the order of the discriminant.

## 5. Inputs, Theorem A, order of the constants

**Inputs (question 2).** I re-derived all of them (3.1 to 3.3 as far as they are used: the formulas (3.1) to (3.3), the codimensions, and the fact that a cusp is the only singular point of its level curve). All are VALID as used. The audited version of `SQUARE-LATTICE.md` changes only the wording of these inputs.

| Input from the note | Used in | Hypotheses at the place of use |
|---|---|---|
| Lemma 2.1 | 1.4, 5.1 Step 1, Lemma 5.2 | holds for every C in U(4) |
| 3.1 to 3.3 | only inside 10.6 (E1, E5) | critical vector with full support, by 10.6(a) |
| 5.1, Lemma 5.1 | definition of M^0; E1 (Z1), E2 | none; the set outside W_D has dimension <= 14, W_D has dimension 15 |
| 5.2 | 3.1, 3.6 | C in M^0; signature (1,5) of T_+-, sigma l' = l' |
| Lemma 5.2(b) | (3.5), E3 | local statement on M^0/T^6 |
| Lemma 5.2(c) | Corollary 6.2 | needs a connected subset of M^0: U_0 is one |
| 6.1 to 6.5 | R1, Lemma 2.1, 5.1 | C in G cap M^0 |
| 7.1 | 3.2 | needs that no non-real level lies on the arcs: true on U_0, false on U cap M^0 |
| 7.2 | 3.1, 3.5 | C in M^0; D_-^2 = -8 and the divisors of x^2, y^2 |
| 9.1, (9.2), (9.3), Lemma 9.1 | 5.1, Lemma 5.2, E0 | (a), (b) are used after Disc(C_b) /= 0 has been shown; (c) does not need it (Fatou, because g_2(0) is a non-zero constant) |
| 10.1 | E0, E1 | V(C_n) bounded, by Proposition 5.1 |
| 10.2(b) | E1 | only the simultaneous resolution; the base must be contractible, which it is |
| 10.6(a) to (c) | E1 (Z3), E5 | sets of dimension <= 14 |

**Theorem A (question 3).** By T1, Propositions 3.1 and 3.2, G is open of full measure and R is real-analytic on G. The coin that E5 produces is literally a fold point in the sense of Section 0 of the note, and it lies in the closure of the component U. So by Theorem C the discriminant of R is not identically zero on any component of G. There are countably many components, and on each the zero set of a real-analytic function that is not identically zero is a null set. So Theorem A follows, given Theorem C.

**Order of the constants (general points).** I looked for constants that are used before they are chosen, and for forbidden dependences, and found none.
- The disc D (5.1 Step 3, E2, R7 Step 4) depends only on C_b and is fixed before n.
- The exponent 1 + eps in Lemma 5.2 is universal: (3/4)(1+eps) < 1 and (5/6)(1+eps) < 1 suffice.
- c_1 in Lemma 5.2 does not depend on n, because H is bounded on the circle uniformly on U(4).
- In E2, |alpha| > 1, first w_1 is fixed, then n tends to infinity, then w_1 tends to w_0.
- In E1 the cover by the sets B, the markings and the exceptional set are fixed before the target; they depend only on m_0 and Z. M_0^ and m_0 are fixed first.
- 2.4 refers forward to 3.3. This is no circle: 3.2 and 3.3 need only the labels of the first covering.
- Genericity is used only as "almost every target" (E1) and "16 different levels" (Fact 2.2). Both are stated.
- The quoted theorems are used with their hypotheses: Kodaira's list and quasi-unipotence for relatively minimal elliptic fibrations; Borel and Harish-Chandra for the semisimple group O(1,5) x O(1,5); strong Torelli with an ample class that is preserved; Fatou; Hardy-Littlewood; simultaneous resolution for rational double points.
- The remark in R0 that P_- always has finite volume for r = 8 is correct.

## 6. Tests with own programs

These are floating-point tests unless "exact" is written. They are not proofs.

- *R1:* 480 random coins (r = 8: 208, 10: 142, 12: 78, 14: 34, 16: 18). For each coin: the values (x,y;g), every step of (1.2) and (1.3), two N- and two G-phases in the right order, Lemma 1.1 with signs, and W against a direct torus integral at one interior point (1e-9). No exception.
- *Fact 2.2, exact over Q(i):* order 4, degree 20, gcd of degree 0; also modulo four primes near 2^61. Numerically 16 zeros, 8 of them on the circle, smallest distance 0.133.
- *R3:* 112 coins (r = 8: 24, 10: 24, 12: 24, 14: 23, 16: 17), periods by my own program. V computed from the Gram matrix of V_- and from that of V_+ agrees to 3.7e-13; (3.7) holds to 1.2e-12, (3.3) to 1.6e-16. In all 224 cases (both lattices) there is an integer vector M, mu_1, m_i, m_b orthogonal to the period (residual at most 4e-13) that satisfies (3.9); |M| is 0 in 196 and 1 in 28 cases. For the first 6 coins V also agrees with an area integral (4 to 5 digits).
- *3.7:* among 4000 random coins always i_q <= 1. So I never saw an empty index. The proof treats this case anyway, correctly.
- *Lemma F, exact enumeration:* 92917 checks of integer patterns, no counterexample. Number of patterns with finite volume (D = double, A, B = single with rho_i resp. rho'_i in Sigma, E = empty): DDDD 13, DDDA 8, DDDB 8, DDAB 6, DDAA 3, DDBB 3, DABB 3, DAAB 3, AABB 0, DDDE 4, all other kinds with E 0. DDDE is excluded by (3.6), as 4.3(iv) predicts. Always M = 0 or 1. Ranges: M <= 4 for the eight kinds with two or three D or with DABB, DAAB, AABB; M <= 3 for DDDD and DDDE; M <= 2 for the other seven kinds with E.
- *R5, exact:* transitions, kappa + 1/2, (5.2) and the trace of Mon in 2520 cases, no exception, largest trace -14.
- *Lemma 5.2(b) of the note:* the Jacobian of the periods has rank 10 for 77 coins (10th singular value at least 0.12, 11th at most 4e-7).
- *E2, coins near W_D:* |alpha| < 1: 223 coins, always two letters e, e; |alpha| > 1: 123 coins, always a non-real pair, inside a G-phase. The pairing that must vanish is at most 3.2e-6 at distance parameter 1e-6.
- *Proposition 6.1, segments in P_- x P_+ to random boundary points:* 40 coins (8 for each r), 240 segments. 177 can be followed to s = 0.999, 63 end in a fold, nothing else happens. At the end the predicted pair of levels is the closest one: s, s on walls a, b, c of V_- (79 of 80), e, e on those of V_+ (76 of 76), p, p^\* on walls R (21 of 21). The one exception ends close to a fold.
- *R7, segments to corners (7.1):* 36 coins with r = 8, 10, 12, 14, 180 segments. All 180 run into a fold before the corner, 96 with p, p^\* and 84 with s, e. This is what R7 predicts: a corner cannot be reached.

## 7. Search for a component without a fold point

*Method.* From a coin I follow a random geodesic C exp(itH) until the first degeneration. If it is not a fold, I step back to a random earlier point of the geodesic, choose a new direction and repeat, at most 200 times. The walk stays in one component U_0 (it stops at walls **H**), or, in a second mode, in one component of G (it passes the walls **H**). A fold is recognised by g_2^3/Disc -> 1 at the merging pair (fibre of type II); at a crossing of equal letters or at a wall **H** this quotient tends to infinity (type I_2).

*Random coins.*

| Run | Coins | Fold reached | Remarks |
|---|---|---|---|
| quadruple precision, inside U_0 | 900 | 899 | r = 8: 445, 10: 237, 12: 136, 14: 53, 16: 29 |
| 256 bits, inside U_0 | 180 | 180 | \|g_2^3/Disc - 1\| <= 2.7e-6 at all folds |
| 256 bits, inside the component of G | 120 | 120 | walls **H** are passed |

The one failure of the first run (r = 14) is a numerical artefact: the walk got stuck at a crossing of two letters e. From the same start coin, segments with prescribed periods find folds in 11 of 24 cases. In the first run the first degeneration was a fold for 222 coins, a wall **H** for 191, two letters e, e for 212 and s, s for 204; 71 geodesics reached my step limit (those I looked at were unresolved folds). So walls **H** are met often, in agreement with the explanation of the gap in R0.

*Coins near eight special coins* (Grover, Hadamard x Hadamard, Fourier, identity, exchange E <-> W and N <-> S, Hadamard blocks on and off the diagonal, a four-cycle), each multiplied by exp(i eps H) with eps = 0.2 and 0.02.
- Six of the eight families: 280 of 280 coins reach a fold.
- Hadamard blocks on the diagonal (all r = 8): inside U_0 the walk finds a fold for 46 of 50 coins; if it may pass walls **H**, for 50 of 50. From each of the other four coins there are segments to corners (7.1) that stay inside U_0 and end in a fold (three of these coins were first moved away from the walls inside U_0; some further segments stop for numerical reasons; in 256-bit arithmetic |g_2^3/Disc - 1| <= 1.2e-6 at the folds). So for every coin of this family the closure of U_0 itself contains a fold, as the remark on E5 in F4 says.
- **Hadamard blocks off the diagonal (all r = 16): this looked like a counterexample.** For eps = 0.2 the walk finds a fold for only 2 of 25 coins in 200 steps; it meets only pairs e, e and s, s. The reason is that these coins lie close to a vertex of P_- x P_+, where many walls are near and the folds are far away. Here the proof itself says where to look: for r = 16 both polytopes have infinite volume (Lemma F), but M_0^ has finite volume, so in general segments that run far out towards ideal points cannot be lifted. From each coin I followed segments to ideal points. **All 50 segments whose target is ideal in both factors end in a fold**, one segment for each of the 25 coins with eps = 0.2 and each of the 25 coins with eps = 0.02. (Five coins with eps = 0.02 lie so near to a vertex that double-precision periods fail; I first moved them away from the walls inside U_0.) Of the 105 segments whose target is ideal in one factor only, 59 end in a fold; the other 46 stop for numerical reasons, with two letters at a distance below 7e-4. At all 109 folds |g_2^3/Disc - 1| <= 3.6e-6 in 256-bit arithmetic. So all 50 coins of this family reach a fold.

I found no component of G without a fold point in its closure.

## 8. Limits of this audit

- Theorem C (Sections 3.4 and 4 of the note, with the computed constants of 4.5) was not checked. Sections 8 and 10 of the audited version of `SQUARE-LATTICE.md` contain another proof of Theorem D; I did not check it.
- Standard theorems (Torelli, Brieskorn and Tyurina, Borel and Harish-Chandra, Kodaira, Hardy and Littlewood) are quoted, not proved again. I did not read the papers behind the problem and cite nothing from them.
- Four of the author's programs could not be run (F3).
- One optional extra run of my own (some of the 46 stopped segments of Section 7 again, with larger tolerances) was stopped before it ended. I did not repeat it, and nothing in this report depends on it.
- Random coins may miss very small components, and floating-point computations are no proof. The verdict rests on the derivation by hand, not on the tests.

Programs and results: `checks/square-lattice-second-proof-audit/`.
