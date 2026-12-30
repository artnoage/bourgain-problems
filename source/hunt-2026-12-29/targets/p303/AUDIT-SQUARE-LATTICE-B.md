*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version of `SQUARE-LATTICE.md` (sha256 `4cd3a536...`), Sections 5, 6, 7 and Lemma 8.2; "the note" and "the text" mean this version. The findings F1, F2 and F4 to F13 are carried out in the published version; F3 is a correct remark on a shorter argument, and the case distinction of the text is kept. The same agent had audited the first version and had then written a second proof of Theorem D (`SQUARE-LATTICE-SECOND-PROOF.md`). Its addendum on Section 4 is `AUDIT-SQUARE-LATTICE-E.md`. Three letters differ in the published version: L_J (here W^0), {} for the empty set (here 0), and Sigma_J, P_J also for q = 4 (here Sigma_0, P_0). In the published version of [T1] = `GENERIC-SIMPLICITY.md` three pointers were added on 30 December 2026, so its sha256 is no longer the one given here. sha256 of the original report: `d133793cc6a118261e0f811008e766835f599ef9cb1e7f40e6062dafee0a3b79`.*

# Audit B of `SQUARE-LATTICE.md`: Sections 5, 6, 7 and Lemma 8.2, and their interface to Sections 8-10

Auditor: an AI agent, 30 December 2026. Not peer review by a person.

**Object.** The audited version of `SQUARE-LATTICE.md`, 112585 bytes, sha256 `4cd3a536c195deb572e683c459e300c59534e11e628c5eb2f7376ec5bbce6c8b`; [T1] = `GENERIC-SIMPLICITY.md`, sha256 `ca6b9b4b6a9b2420e42e9077804a7d260237a818db1795307cb047b5d7691da9`.

**Method.** Every statement of the part was derived again on paper, line by line. I had audited the same sections of an earlier version before; I compared the two texts word by word myself (the list in Section 13 of the audited version is complete for my part) and checked changed and unchanged passages alike. In Sections 8-10 I looked up every place where Sections 5-7 are used. Numerical tests are in Section 8 of this report; they are evidence only and no verdict rests on them. The files of the other auditors were not opened. Notation as in the text; "F1", "F2", ... are the findings of this report, not the labels (F1)-(F7) in Section 13 of the audited version.

---

## 1. Verdict

**The part as a whole: VALID WITH MINOR FIXES.** I found no gap and no false statement of a lemma or proposition. No statement has to be changed. All findings are short additions to proofs; each one is repaired completely in Section 2. Sections 8-10 use the results of Sections 5-7 as they are proved.

| Item | Verdict | Findings |
|---|---|---|
| 5.1 (M^0 by (M1)-(M4), smoothness at the boundary, free action, I_4 fibres) | VALID | F7, F8 (wording) |
| Lemma 5.1 | VALID WITH MINOR FIXES | F2, F3 |
| 5.2 (rank and signature of Pi, l'^2 = -2, sphere E_0, real structure, T_+, T_-) | VALID WITH MINOR FIXES | F5 |
| Lemma 5.2 (a) | VALID | |
| Lemma 5.2 (b) | VALID WITH MINOR FIXES | F6 |
| Lemma 5.2 (c) | VALID | |
| End of 5.3 (U cap M^0 connected, finite volume) | VALID | |
| 6.1 (delta_0, delta_infinity, (6.1)) | VALID | F9 (wording) |
| 6.2 (winding lemma) | VALID | |
| 6.3 (states) | VALID | F10 (wording) |
| 6.4 (transitions, (6.2)) | VALID | F11 (wording) |
| 6.5 (exactly two N-phases, (6.3)) | VALID | |
| 6.6 ((6.4), at most four critical points per level) | VALID WITH MINOR FIXES | F4 |
| Lemma 6.1 (a), (b), (c) and "Consequences" | VALID | |
| 7.1, 7.2 (classes, integers m, mu) | VALID | F12 (wording) |
| 7.3 and Lemma 7.1 | VALID WITH MINOR FIXES | F1 |
| Lemma 7.2 | VALID | |
| Lemma 8.2 | VALID | |
| Interface to Sections 8, 9, 10 | no mismatch found | F13 (wording) |

---

## 2. Findings

**F1 (7.3, proof of Lemma 7.1). Minor.**
*Place:* "across an N-phase P changes its sign (y = x sig<v,r>/2 before, y = -x sig<v,r>/2 after, x, r taken in the N-phase)".
*What is wrong:* one and the same v is used on the whole N-phase. If levels of non-real critical points lie on the phase, v is not single-valued there: behind such a level (fibre I_n, n = 2 or 4) the primitive anti-invariant cycle is v +- (n/2)r (Section 5.6 below). The remark in brackets in 7.3 treats only the zeros of P and P', not the change of sign. The conclusion is correct.
*Corrected text (add after the formula):* "If levels of non-real critical points lie on the N-phase, then v is replaced behind each of them by v +- (n/2)r (n = 2, 4). This does not change <v,r>. It does not change the sign of per(v) either: per(r) = +-per(delta_0) is continuous and /= 0 on the whole phase, also at these levels, and the sign of the real number i per(r)per(v)<r,v> is fixed by Riemann's bilinear relation. So P changes its sign across the N-phase in this case, too. The same holds for P' and the G-phases, with r and v exchanged."
*Second repair, without v:* let f = per(delta_0) on the N-phase, for the form that is real on real ovals. f is real, continuous and /= 0 on the whole phase, also at these levels; say f > 0. At both ends delta_0 = +-r meets the vanishing cycle v, so f = f_a+beta log(zeta), beta real and /= 0, and beta < 0 because f stays > 0 inside the phase. The calculation in the proof of Lemma 7.2 gives Im f = -pi beta > 0 just after the phase, and in the same way Im f = pi beta < 0 just before it. Up to a constant factor P is Im f. So P changes its sign. Both repairs are complete.

**F2 (Lemma 5.1, "Boundary"). Minor.**
*Place:* "Each failure of (M1) or (M2) is a complex equation: codimension 2."
*What is wrong:* one complex equation on the real manifold U(4) can have a zero set of real codimension 1, so a reason is needed.
*Corrected text:* "c_ij = 0 says that the j-th column of C, a point of P^3, lies in a coordinate hyperplane; m_ij = 0 and [I|J] = 0 say that the plane spanned by two columns, a point of Gr(2,4), lies in a Schubert divisor. The maps U(4) -> P^3 and U(4) -> Gr(2,4) are fibre bundles, and the hyperplane and the divisor have complex codimension 1. So each failure has real codimension 2."

**F3 (Lemma 5.1, corank 1, kappa = 1). Remark, not an error.** The case distinction ("They are dependent only if ...") is correct, but it is not needed: the differentials of the two conditions are independent everywhere on this set. Proof in Section 5.2.

**F4 (6.6). Minor.**
*Place:* "In Kodaira's list the fibres with multiple components ..."; (6.4).
*What is missing:* Kodaira's list assumes that the fibration is relatively minimal, and it also contains the multiple fibres mI_b, for which the sentence is false (all their components are multiple, but there can be fewer than 6). Neither point is mentioned.
*Corrected text:* "The fibration is relatively minimal, because a K3 surface contains no (-1)-curve. There are no multiple fibres: a (2,2)-curve mE' with m >= 2 would have m = 2 and E' of bidegree (1,1), which has arithmetic genus 0 and not 1. So the fibres are those of Kodaira's list without the multiple ones." (Alternatively: canonical bundle formula.)

**F5 (5.2, "A vanishing sphere of odd degree"). Minor.**
*Place:* "|E_0.l| = 1, because the kernel bundle of a non-degenerate 2x2 cone det(ds+dk.V|_E) = 0 has degree -1 on the conic".
*What is missing:* the step from the conic to the vanishing sphere, and from the kernel bundle to the cokernel Lambda_C. The statement is used at a decisive place (10.2, Step 3, j = 2), so the proof should be given.
*Corrected text:* "Near the point 1-dC is equivalent to diag(M(q),1_2), where q -> M(q) is an immersion of (C^3,0) into Mat_2(C) with the tangent space {tr(M Phi) = 0}, det Phi /= 0. So the Milnor fibre is Z = {det M = 0, tr(M Phi) = eps}, eps /= 0. The map Z -> P^1, M -> ker M, is a bundle of affine lines (M = a (x) n^perp with n^perp Phi a = eps, and n^perp Phi /= 0). So it is a homotopy equivalence, and it maps the vanishing sphere to P^1 with degree +-1. The kernel bundle is the pull-back of O(-1). From im M = C^2/ker M one gets c_1(coker M) = -c_1(im M) = c_1(ker M). So |E_0.l| = 1." (Second proof by explicit matrices in Section 5.3.)

**F6 (Lemma 5.2(b)). Minor.**
*Place:* "By (a) (complex version) the map between these 10-dimensional complex manifolds is injective near C"; "Restrict to the real form".
*What is missing:* (a) and freeness give that two coins C', C'' near C with the same data lie in one orbit of (C^\*)^6; one still needs that the group element is close to 1. Also, that the unitary coins modulo T^6 are immersed in the complex coins modulo (C^\*)^6.
*Corrected text:* "Let C', C'' lie in a slice near C, C'' = diag(t)LC'L^{-1}. Then t_iL_i/L_j = c''_ij/c'_ij is close to 1 for the eight entries of (M2) and one further entry; by the calculation of 5.1 t and L (modulo scalars) are close to 1, so C'' = C' by the slice property. If aC+Cb (a, b diagonal) is tangent to U(4), then C^\*(Re a)C+Re b = 0, and as in the proof of (a) Re a is a scalar and Re b = -Re a; so the vector is tangent to the T^6-orbit, and the unitary coins modulo T^6 are immersed, as a totally real submanifold of dimension 10."

**F7 (5.1, "T^6 acts freely"). Wording.** The element (a,k_0) = (pi,(pi,pi)) of T^6 acts trivially. Precisely: T^6 modulo this element of order 2 acts freely. Nothing changes.

**F8 (5.1, c_ii = 0 allowed). Wording.** If c_ii = 0, three of the 12 boundary curves pass through the same point, any two of them transversally; this point is also a node of the I_4 fibre over 0 or infinity. This does no harm: all later uses of the 12 curves are homological. It would help the reader to say so.

**F9 (6.1). Wording.** "By Picard-Lefschetz all vanishing cycles at critical values 0 <= |w| < 1 are proportional to delta_0" is immediate for non-degenerate critical points. For degenerate ones it needs Lemma 6.1(a), which excludes them. Add "(degenerate critical points do not occur there, Lemma 6.1(a))".

**F10 (6.3, delta_0 primitive). Wording.** The reason given ("a phase of type O occurs, see 6.5") points forward to 6.5, which uses 6.4, whose definition of a phase uses 6.6, which uses that delta_0 is primitive. There is no circle, because only the levels at the end of the interval of 6.5 and the formula for N -s-> O_- are used. A direct reason is better: "Near a non-degenerate maximum of one of the functions omega_a the curve E_w(R) contains a contractible oval r, and <delta_0,r> = +-1 by 6.2; so delta_0 is primitive for C in G cap M^0, and for all C in M^0 because G cap M^0 is dense and delta_0 is locally constant."

**F11 (6.4, "no other transitions are possible"). Wording.** For N -e-> and G -s-> the formulas give (|x|,|y|) = (1,0) and (0,1), which are values that do occur in 6.3. They are excluded because |<r,v>| has become 2, so that there is one oval and 6.3 requires (1/2,1/2). Add "(for the new value of |<r,v>|)".

**F12 (7.1(i), "Likewise (e,e') gives spheres"). Wording.** If the arc (e,e') is a G-phase, the same restriction as for b_j is needed (no level of a non-real critical point on it). These spheres are not used anywhere in the text.

**F13 (10.1(alpha); interface). Wording.** On M' \ M^0 the T^6-action is not free modulo F7; the calculation of 5.1 gives t_1^4 = 1, so the stabilisers are finite and the orbits have dimension 6. This is what "8-6 = 2" needs. Half a sentence would be enough.

*From my audit of the earlier version.* Its only serious finding in these sections was that b_j is not flat if r < 16. The present text takes this into account correctly: b_j is defined only if no non-real level lies on N_j (7.1), and 8.1 says how it jumps.

---

## 3. Results in six groups of questions

**(a) 5.1 with (M1)-(M4), c_ii = 0 allowed.** Yes. Smoothness and transversality at the boundary, freeness and Lemma 5.1 are proved with this definition. (M4) is exactly what freeness needs: without it the calculation leaves t_1^4 = 1, that is, a finite stabiliser. The conditions c_ii /= 0 of the earlier version are used nowhere any more. Details: 5.1, 5.2 below.

**(b) 5.2, 5.3.** rank Pi = 10 with signature (1,9), l'^2 = -2, |E_0.l| = 1, tr(sigma|T) = 0, signatures (1,5) of T_+ and T_-: all correct; for rank Pi and |E_0.l| = 1 I also have second proofs (Section 5.3). Lemma 5.2 (a), (b), (c) correct; F5, F6 are additions.

**(c) 6.6 and Lemma 6.1.** Every part is correct. An independent complete proof, which does not use Lemma 2.1 on the circle, bidegrees or the monodromy of the types II, III, IV, is in Section 4. Fibres with several singular points and fibres I_n with several nodes are treated (all n nodes have the same vanishing cycle up to sign). Critical points on the boundary curves (x or y in {0,infinity}) are ordinary points of the (2,2)-curve in P^1 x P^1 outside T^2; the proof covers them, and nothing special happens there. The numerical search for a counterexample (5600 coins with a non-real critical level on the circle, coins with I_4 fibres over the circle, a descent towards a degenerate critical point inside the disc) found none.

**(d) 6.3, 6.5, 7.1, 7.2 with non-real levels on the circle.** At such a level the real curve E_w(R) stays smooth, so the number and the topology of the ovals do not change; by Lemma 6.1(b) x, y and |<r,v>| do not change either. So a phase and its type are well defined, and 6.4, 6.5 only see real critical levels. b_j: the restriction is necessary (the vanishing cycle is +-r, and <r,v> = +-1). h_1, h_2, g_1, g_2: the reason given in 7.1(ii) is correct. In detail: delta_0 can be moved into the smooth part of the I_n fibre, where it is the core of a component C^\*, and extended over a small disc around the level; so the torus over the small loop is the boundary of a solid torus, and the class of S_h modulo Theta, Theta' does not depend on the side on which the ray passes. Lemma 7.1 (with F1) and Lemma 7.2 hold for all r. Lemma 7.2 was tested with numerical periods for coins with r = 8, 10, 12, 14, 16, also with a pair of non-real critical points at distance 6e-6 to 6e-3 from the circle on N- and on G-phases, before and after the crossing.

**(e) Lemma 8.2.** All cases, also the degenerate ones (nu = mu, m_{b2} = 0, k_4 = 0, k_4 = -k_5, e proportional to n_0), are correct. Section 5.11.

**(f) Interface.** Table in Section 7: no mismatch.

**Is any sentence stronger than what is proved?** Only the wording items F7, F9, F12. **Is a genericity assumption used without being stated?** No. 6.1-6.3 (at regular levels), 6.6 and Lemma 6.1 hold for every C in M^0; 6.4, 6.5, 7.1-7.3 and Lemmas 7.1, 7.2 hold for every C in G cap M^0, also if non-real levels lie on the circle.

---

## 4. The critical step: Lemma 6.1, with an independent second proof

I consider Lemma 6.1 the critical step of the part, because (8.2), Proposition 9.2, Lemma 10.2 and 10.6 depend on it.

**Check of the proof in the text.** (a) tube: H_1(E_w) -> H_2(P^1xP^1 \ E_w) is injective because H_3(P^1xP^1) = 0; T^2 is disjoint from E_w for 0 < |w| < 1; so delta_0 is invariant under the local monodromy. The monodromies of II, III, IV have the orders 6, 4, 3 and no eigenvalue 1. For I_n the invariant classes are the multiples of the vanishing cycle; delta_0 is primitive (F10). (b) C in M^0 implies that all eigenvalues of D(k)C, k real, are simple, so by the supplement to Lemma 2.1 T^2_+ and T^2_- do not meet E_w for w in a full neighbourhood of w_1; so delta_0 and delta_infinity are both invariant. (c) For I_3 the three bidegrees are /= (0,0), have the sum (2,2) and pairwise intersection numbers 1; the only solution is (1,1), (1,0), (0,1). For I_4 four bidegrees /= (0,0) with the sum (2,2) are two times (1,0) and two times (0,1). sigma preserves bidegrees. The last assertion follows from the implicit function theorem and the count (6.4). All steps are correct.

**Second proof.** Let C be in M^0, 0 < |w_1| <= 1, E_{w_1} singular. Used: X_C is smooth, the fibres over C^\* are reduced (2,2)-curves (6.6), T^2 = {|x| = |y| = 1} does not meet E_w for |w| < 1, delta_0 is primitive. The points of E_{w_1} on T^2 are the real points if |w_1| = 1; there are none if |w_1| < 1.

*Step 1. For |w| < 1, w near w_1, let kappa be a 1-cycle in E_w and Sigma a 2-chain in P^1xP^1 with boundary kappa, in general position. Then <delta_0,kappa> = +-T^2.Sigma with a universal sign.* The number T^2.Sigma is defined because kappa lies in E_w and T^2 cap E_w = 0, and it does not depend on Sigma because T^2 is null-homologous. By definition of delta_0, T^2 - tube(delta_0) is the boundary of a 3-chain Xi in the complement of E_w. So (T^2 - tube(delta_0)).Sigma = +-Xi.kappa = 0. tube(delta_0) is the boundary of the disc bundle N over delta_0, so tube(delta_0).Sigma = +-N.kappa, and N meets E_w transversally in delta_0, so N.kappa = +-<delta_0,kappa>.

*Step 2. Let p be a singular point of E_{w_1} outside T^2. Then every class that vanishes at p is a multiple of delta_0.* Choose a small ball B around p in a chart of P^1xP^1 with B cap T^2 = 0. Classes that vanish at p are represented by cycles in E_w cap B; they bound in B, and T^2.Sigma = 0 for Sigma in B. So <delta_0,kappa> = 0. As delta_0 is primitive in H_1(E_w) = Z^2, kappa is a multiple of delta_0. (It does not matter whether p lies on a boundary curve.)

*Step 3. p is a node.* The singular points in Kodaira's list (6.4) are A_1, A_2 (II), A_3 (III), D_4 (IV). For A_2, A_3, D_4 there are two vanishing cycles in the Milnor fibre with intersection number +-1. Two multiples of delta_0 have intersection number 0. So p is of type A_1.

*Step 4. E_{w_1} is of type I_n, and its n vanishing cycles are +-delta_0.* Fibres of type II, III, IV have only one singular point, and it is not a node. For I_n the n vanishing cycles cut the torus E_w into n annuli; so they are +- one primitive class. By Step 2 this class is a multiple of delta_0, so it is +-delta_0. This proves (a).

*Step 5. Let |w_1| = 1 and let p be not real. Then no singular point of E_{w_1} is real.* Suppose p' is a real one. By Step 4 it is a node. Write w = w_1 e^{i zeta}. Near p' zeta is a holomorphic function of k, real for real k, with a non-degenerate critical point; so zeta = e_1a^2+e_2b^2 in holomorphic coordinates (a,b) that are real for real k, e_1, e_2 = +-1. |w| < 1 means Im zeta > 0. Take zeta = it, t > 0. The vanishing cycle is {(alpha cos phi, beta sin phi)}, alpha^2 = it e_1, beta^2 = it e_2, and it bounds the disc Sigma = {(alpha s_1, beta s_2): s_1, s_2 real, s_1^2+s_2^2 <= 1}. alpha and beta have arguments pi/4 mod pi/2, so they are not real, and Sigma meets the real plane T^2 only in the origin, transversally. By Step 1 <delta_0,kappa'> = +-1. But kappa' = +-delta_0 by Step 4: contradiction. This proves the first sentence of (c).

*Step 6. (b).* Let no singular point be real. sigma permutes the n nodes without a fixed point, so n = 2 or 4. At a regular level w of the circle near w_1, c maps the Milnor fibre at a node p to the one at sigma(p), so it maps +-delta_0 to +-delta_0: c delta_0 = +-delta_0 on both sides of w_1. Let c, c' be the real structures on the two sides, with H_1 identified through |w| < 1. As in 6.4, c' = Tc with the local monodromy T = T_{delta_0}^n, which fixes delta_0. So c' delta_0 = T(+-delta_0) = +-delta_0 with the same sign.

*Step 7. Last assertion of (c).* If all singular points are real and the type is I_n, there are n non-degenerate critical points. For C' near C there is exactly one critical point of w near each of them, and it is non-degenerate; for unitary C' it is fixed by sigma because of uniqueness. The total number near the level w_1 is n, because the Euler number of the part of X_{C'} over a small disc around w_1 is constant. []

*By-product (local rule).* At a non-degenerate real critical point <delta_0,kappa> = +-1, at a non-real one kappa is a multiple of delta_0. The first half gives x<r,v> = +-1 at an s and y<r,v> = +-1 at an e (with the values before the crossing) and excludes N -e-> and G -s-> directly.

---

## 5. Derivations (including the steps that the text only indicates)

*Are the indicated steps routine?* Written out here, because the text only indicates them: smoothness at three-valent vertices and freeness (5.1); the dimension counts of Lemma 5.1; sigma l' = l' and the traces (5.2); injectivity and the real form in Lemma 5.2(b); the winding number in 6.2; c' = Tc and the table of transitions (6.4), also at non-real levels; the interval in 6.5; S_h at non-real levels, the parity of S_h.D_- and the A_3-parts (7.1, 7.2); the behaviour of P and P' at e, at s and across a phase (7.3); the sign of S_h.b_j (Lemma 7.2); (8.6), (8.7). I consider all of them routine for a reader who knows the subject, with two exceptions, for which the text should say more: |E_0.l| = 1 (F5) and the change of sign across an N-phase with non-real levels (F1).

### 5.1 Section 5.1

*Polytope.* e_1, e_2, e_3 is a basis of L = {i+j+l even} (determinant -2 = index of L in Z^3); the only relation is e_1+e_2 = e_3+e_4 = (0,0,2), the centre. Of the 16 sums e_S, S = {1,2} and {3,4} give the centre; the other 14 are the vertices. S = 0, {1,3}, {1,4}, {2,3}, {2,4}, {1,2,3,4} are four-valent, {i} and {i,j,k} three-valent. Every edge is a translate of [0,e_i], has lattice length 1 and joins a four-valent with a three-valent vertex. The 12 faces: directions (i,j), i in {1,2}, j in {3,4}, at the base 0, and the four opposite ones; directions (1,2) at the bases {3}, {4}; directions (3,4) at the bases {1}, {2}. Every face has lattice distance 1 from the centre, so O(Q) = -K and X_C is anticanonical. At a three-valent vertex the edge vectors form a basis of L (at {1}: -e_1, e_3, e_4), so Y_Q is smooth there and along the open edges; at a four-valent vertex there is one relation a+b = c+d.

*(M1), (M2).* The coefficient of chi^{e_S} is (-1)^{|S|}m_S, so (M1) says that the six four-valent coefficients are /= 0. A face polynomial m_S - m_{Si}s - m_{Sj}t + m_{Sij}st is irreducible iff m_Sm_{Sij} /= m_{Si}m_{Sj}. Base 0: m_{ij}-m_im_j = -c_ijc_ji. Base {3}, directions 1, 2: m_3m_{123}-m_{13}m_{23} = -[13|23][23|13] (Sylvester's identity). Base {1}, directions 3, 4: -[13|14][14|13]. The other six follow from m_{S^c} = det C conj(m_S) and Jacobi's identity. This is the list in (M2).

*Smoothness and transversality.* An irreducible curve of bidegree (1,1) is smooth. So the restriction of p_C to D_f has a non-zero differential at every point of D_f cap X_C, also on the edges, and X_C is smooth and transversal to D_f there. On an edge p_C restricts to a binomial a+bs with a /= 0 (four-valent end): one simple zero, or none in the open edge if b = 0. If c_11 = 0, X_C passes through the point of the vertex {1}; in the coordinates s = chi^{-e_1}, t = chi^{e_3}, u = chi^{e_4} there, p_C chi^{-e_1} = -c_11+s+m_{13}t+m_{14}u+(order >= 2). With c_11 = 0 and (M1) the linear part has three non-zero coefficients, so X_C is smooth, transversal to the three divisors and the three edges, and the three boundary curves meet pairwise transversally. The same holds for the vertices {i,j,k}, whose coefficient is -det C conj(c_ll).

*K3, fibration.* K_X = 0 by adjunction; H^1(O_X) = 0 from H^1(O) = H^2(O(-Q)) = 0. w = chi^{(0,0,2)} vanishes of order 1 on the four Theta, has poles of order 1 on the four Theta', and is not constant 0 or infinity on the other D_f. The faces of Theta and Theta' have only four-valent vertices in common, so w is a morphism. Two Theta meet iff their normals differ in one sign: a 4-cycle, I_4.

*Freeness.* t_iL_i = L_j for the eight entries: t_1L_1 = t_2L_2 = L_3 = L_4 and t_3L_3 = t_4L_4 = L_1 = L_2. So t_1 = t_2 = L_3/L_1, t_3 = t_4 = L_1/L_3. One more entry in a diagonal block, which exists by (M4), gives t_1 = 1 or t_3 = 1, so t = 1 and L is scalar. (Without (M4), t_1t_2 = t_3t_4 gives t_1^4 = 1.) The same for complex t, L.

### 5.2 Lemma 5.1

*Boundary:* F2. (M4) fails on U(2) x U(2), dimension 8.

*Corank 1.* At a singular point adj(1-dC) = const u v^T, const /= 0, and dp_C = -const' sum_i v_iu_i dlog d_i. The tangent vectors (a_i) = (dlog d_i) are those with a_1+a_2 = a_3+a_4. So dp_C = 0 iff (v_iu_i) = kappa(1,1,-1,-1). *kappa = 0:* let A be the support of u; v is supported in A^c. Cu = d^{-1}u and unitarity: if |A| = 1 or 3, some |c_jj| = 1 (codimension 6); if |A| = 2, a 2x2 off-diagonal block is singular, a Schubert condition (codimension 2). *kappa = 1:* all u_i, v_i /= 0. If u were proportional to conj v, all v_iu_i would have the same argument; so u, conj v are independent. C exists iff the Gram matrices of (u,conj v) and (d^{-1}u, conj(d)conj(v)) agree; the mixed products are both sum u_iv_i = 0; so the conditions are
 f = sum t_i(1-r_i^{-2}) = 0, g = sum t_i^{-1}(1-r_i^2) = 0, with t_i = |u_i|^2, |v_i|^2 = 1/t_i.
C is then determined up to U(2). If all r_i = 1, then u and conj v are both in the kernel, corank >= 2. *df and dg are independent if not all r_i = 1 (F3):* let lambda df+mu dg = 0. The t_i-derivatives give (1-r_i^{-2})(lambda+mu r_i^2/t_i^2) = 0. For the i with r_i /= 1 this gives t_i = c r_i with one constant c > 0 and lambda = -mu/c^2; mu /= 0. The derivatives with respect to log r_i are 2lambda t_i/r_i^2 - 2mu r_i^2/t_i = -2mu(t_i/(c^2r_i^2)+r_i^2/t_i), for all four i. They must be proportional to (1,1,-1,-1), because of the constraint r_1r_2 = r_3r_4; but they all have the same strict sign. Contradiction. So the stratum has dimension 6 (d)+6 (u mod C^\*)-2+4 = 14.

*Corank 2.* C = d^{-1} on a plane E, and |d^{-1}x| = |x| on E, so E is isotropic for h = diag(1-r_i^{-2}). All r_i = 1: 3+8+4 = 15. No r_i = 1: h must have the signature (2,2), the isotropic planes have dimension 4: 6+4+4 = 14. Exactly one r_i = 1: 5+3+4 = 12. Exactly two: d has 4 parameters; signature (1,1) on the other two coordinates gives E of dimension <= 5: 13; (2,0) or (0,2) gives E = kernel of h: 4+0+4 = 8. Three is impossible. The values agree with the bounds in the text. *Corank >= 3:* 3+6+1 = 10 if all r_i = 1; 4+1+1 otherwise. *Independence fails only on a proper algebraic subset:* 1, V_1, V_2 restricted to span((1,0,1,0),(0,1,1,0)) are independent. If it holds, p_C is a unit times det(ds+dk.V|_E+order 2), a non-degenerate quadratic form in (ds,dk): A_1.

*Closed:* M^0 is open, because by (M1), (M2) there are no singular points near the boundary and X_C is compact; U(4) \ M^0 is a finite union of projections of semialgebraic sets.

### 5.3 Section 5.2

*The 12 curves.* Their Gram matrix is A-2, A the adjacency matrix of the cuboctahedron, eigenvalues 4, 2^3, 0^3, (-2)^5; so rank 9 and signature (1,8), in agreement with 12-3 = 9.

*Degrees.* The rank of B restricted to D_f is 4 generically, because p_C is not 0 on D_f; so the restricted sequence is exact. chi(D_f; O, O, O(1,0), O(0,1)) = 1+1+2+2, minus 4 gives 2 = l.Theta_f+1. chi(Y_Q,O(Q_i)) = number of lattice points of Q_i = 2; chi(Lambda_C) = 8-4 = 4 = 2+l^2/2. A_Q = sum Theta_f (all lattice distances are 1), A_Q^2 = 3! vol Q = 24. l.A_Q = 12. So l'^2 = 4-12+6 = -2, and l'.Theta_f = 1-(1/2)A_Q.Theta_f = 1-1 = 0. So rank Pi = 10 with signature (1,9), T has the signature (2,10).

*Second proof of rank Pi = 10 (for generic C).* Let v span the left kernel. Then d v = Kv, K = C^{-T}, so d_i = (Kv)_i/v_i, and d_1d_2 = d_3d_4 becomes the quartic (Kv)_1(Kv)_2v_3v_4 = (Kv)_3(Kv)_4v_1v_2 in P^3. l is the hyperplane class. The quartic contains the 16 lines A_i = B_j = 0 (A = (Kv)_1, (Kv)_2, v_3, v_4; B = (Kv)_3, (Kv)_4, v_1, v_2): the 12 boundary curves and the four curves v_i = (Kv)_i = 0. On a smooth quartic their Gram matrix is J(x)1+1(x)J-4 (J the 4x4 matrix of ones) with the eigenvalues 4, 0^6, (-4)^9: rank 10, signature (1,9). This agrees.

*The sphere E_0.* Full argument in F5. *Second proof by matrices:* take M = ((s+1, ik_1+k_2),(ik_1-k_2, s-1)), so that tr(M diag(1,-1))/2 = 1 and det M = s^2+k_1^2+k_2^2-1. The vanishing sphere of {det M = 0} is the real unit sphere, and ker M is spanned by (-(ik_1+k_2), s+1), that is, stereographic projection: a map of degree +-1 onto P^1. The statement is local at the double point; it does not need that C is in W_D. This matters in 10.2.

*Real structure.* conj p_C(sigma(.)) = det(1-d^{-1}conj C) = det(1-C^{-1}d^{-1}) = p_C/(z^4 det C), because conj C = C^{-T}. For C in M^0 all eigenvalues of D(k)C, k real, are simple (a double one would be a singular point of X_C). So {(k,z) real} is a 4-fold unramified covering of T^2, and its quotient by a free involution has chi = 0. Opposite boundary divisors are exchanged and disjoint, so there are no other real points. Lefschetz: 2+tr(sigma|H^2) = 0.
*Traces.* sigma is antiholomorphic, so [Theta_f] -> -[Theta_{-f}]. On Z^12 the trace is 0; a relation sum <n_f,m>[f] is mapped to itself; so the trace on the span is 0-3 = -3. *sigma l' = l':* on the torus part X^0 let K, N be the bundles of right and left kernels. adj(1-dC) trivialises K(x)N, and Lambda^\* = N; so c_1(Lambda) = -c_1(N) = c_1(K). From (1-dC)u = 0 one gets conj(u)^T(1-conj(d)^{-1}C) = 0, so sigma^\*N = conj K, sigma^\*c_1(Lambda) = -sigma^\*c_1(N) = c_1(K) = c_1(Lambda) on X^0. The kernel of H^2(X) -> H^2(X^0) is spanned by the 12 curves. So sigma l-l is in their span, and the orthogonal projection l' is fixed. tr(sigma|T) = -2+3-1 = 0, so rank T_+ = rank T_- = 6. omega_+^2 = omega_-^2 > 0 and signature (2,10) give (1,5) and (1,5).

### 5.4 Lemma 5.2 and the end of 5.3

*(a)* For a lattice polytope P, H^k(Y_Q,O(-P)) = 0 for k /= dim P, and for k = dim P its dimension is the number of lattice points in the relative interior of P; for the segment Q_i this is 0. H^0(O(Q_j-Q_i)) = 0 for i /= j. So h^0(Lambda(-Q_i)) = h^0(O) = 1. The j-th column of 1-dC is the relation s_jg_j = sum_i c_ij s_i'g_i. An isomorphism of the data rescales s_i, s_i', g_i; so C changes to diag(t)LCL^{-1}; t_1t_2 = t_3t_4 because d_1d_2 = d_3d_4 holds on both surfaces. If C and A'CB' are unitary, A', B' > 0 diagonal, then A'^2C = CB'^{-2}, so a_i^2 = b_j^{-2} whenever c_ij /= 0; (M2) and (M4) give that A', B' are scalar and A'B' = 1. Correct.

*(b)* The 12 curves and l span a lattice of rank 10 and signature (1,9) that contains the ample class A_Q. By local Torelli the deformations that keep it algebraic form a smooth family of dimension 20-10 = 10. A (-2)-curve deforms in a unique way as long as its class stays algebraic (its normal bundle O(-2) has no sections, and the only obstruction is the (0,2)-part of the class); H^1(O) = 0, so Lambda deforms uniquely, too. The dimension of complex coins modulo (C^\*)^6 is 16-6 = 10. With F6 the map is an injective holomorphic map between manifolds of the same dimension, so biholomorphic onto its image. The unitary coins are mapped into {[omega_+ + i omega_-]}, which has the dimension 5+5. Correct.

*(c)* An isometry in Gamma that maps the line of Omega_1 to that of Omega_2 is a Hodge isometry and maps the ample class A_Q to the ample class A_Q; strong Torelli gives an isomorphism that induces it. Classes determine (-2)-curves, and also line bundles since H^1(O) = 0; so (a) applies. For given ([omega_+],[omega_-]) the line of Omega is one of two (Omega, conj Omega). Parallel transport in U_1 changes markings by elements of Gamma; so connectedness of U_1 is enough. Gamma acts trivially on Pi, so it is embedded in O(T_+) x O(T_-) as an arithmetic subgroup. SO(1,5) is semisimple; Borel and Harish-Chandra. Correct.

*End of 5.3.* A coin of W_D has a real point with a double eigenvalue; this is a critical point that is excluded in G. So U \ M^0 is closed, semialgebraic, of dimension <= 14 in the connected 16-dimensional manifold U; so U cap M^0 is connected. (c) and (b) give finite volume. Correct.

### 5.5 Sections 6.1-6.3

*6.1.* T^2 bounds {|x| <= 1, |y| = 1}. delta_0 is unique because tube is injective. W(w) = const times the residue period over delta_0, W(0) = 1. The 3-chain {k+i eta'v(k): |eta'| <= eta} meets E_w exactly in E_w(R) (Lemma 2.1 for |z| = 1, 0 < eta' <= eta, and the supplement for -eta'), transversally since the phase increases along v. So T^2_+ - T^2_- = +-tube([E_w(R)]). c maps k+i eta v to k-i eta v and preserves the orientation of T^2, and it reverses the complex orientation of the normal discs: c tube(delta) = -tube(c delta). So tube(delta_infinity) = T^2_- = c T^2_+ = -tube(c delta_0). This gives (6.1).

*6.2.* By Step 1 of Section 4, with T^2_+ for T^2, <delta_0,r> = +-T^2_+.Sigma. If r is contractible, Sigma is the disc in T^2; T^2_+ meets it in the zeros of v. If r is not contractible, let (a,b) be its primitive class, L = {(x_0tau^a, y_0tau^b): |tau| = 1} and Sigma = homotopy in T^2 from r to L, plus the disc {|tau| <= 1} (a, b may be negative; the disc lies in P^1xP^1). Near L the disc consists of the points k+is(a,b), k in L, s > 0; T^2_+ meets it where v is a positive multiple of the tangent vector (a,b) of L. The number of these points, counted with sign, is the winding number of v along L; the number of zeros in the homotopy is the difference of the winding numbers along r and L. (The two signs fit, because the sum does not depend on v and Sigma.) So the total is the winding number of v along r. On r the field v is homotopic without zeros to the gradient, that is, to the normal of r. Its winding number is +-1 for a contractible simple loop, 0 otherwise. Correct.

*6.3.* c has determinant -1 on H_1 = Z^2; H_1 = Zr+Zv or an overlattice of index 2; so |<r,v>| is 1 or 2. One oval: 2; two ovals or no oval: 1 (for a free c the quotient is a Klein bottle). (6.1) gives 2|x| = 1 for one oval; 2x in {0,+-2} for two; 0 for none. 6.2 gives y<v,r> = +-1 or 0. One oval cannot be non-contractible, because delta_0 = +-r/2 would not be integral. For two ovals, both are +-r, so both are contractible or both are not; in the second case x = 0 would give delta_0 = 0. This is the table

| type | ovals | abs(<r,v>) | (abs(x),abs(y)) | abs(<delta_0,c delta_0>) |
|---|---|---|---|---|
| O | 1 contractible | 2 | (1/2,1/2) | 1 |
| N | 2 non-contractible | 1 | (1,0) | 0 |
| G | 0, or 2 contractible | 1 | (0,1) | 0 |
| D | 2 contractible | 1 | (1,1) | 2 |

### 5.6 Section 6.4, also at non-real levels

Let P_in, P_out be the transports from the arc before to the arc after the level through |w| < 1 and through |w| > 1. c commutes with transport up to exchanging the two ways: c' P_in = P_out c. With H_1 identified through P_in: c' = P_in^{-1}P_out c = Tc, T the local monodromy, counterclockwise.

*At s* (vanishing cycle v): c'v = -v; r^ = r+(sig<v,r>/2)v is fixed by c'. delta_0 = xr+yv = x r^ + (y-x sig<v,r>/2)v. If |<v,r>| = 1, the primitive vector is 2r^, x' = x/2, |<r',v>| = 2; if |<v,r>| = 2, it is r^/2, x' = 2x, |<r',v>| = 1. In both cases y' = y-x sig<v,r>/2.
*At e* (vanishing cycle r): v^ = v+(sig<r,v>/2)r, x' = x-y sig<r,v>/2, y' = y/2 (1 -> 2) or 2y (2 -> 1).
With eps = sign(xy<v,r>):

| from | s | e |
|---|---|---|
| N (1,0;1) | (1/2,1/2;2), xy<v,r> has the sign -sig: O_- | (1,0;2) impossible |
| O_- (1/2,1/2;2) | (1,1;1), D_- | (0,1;1), G |
| D_- (1,1;1) | y' = 3/2, impossible | (1/2,1/2;2), O_- |
| G (0,1;1) | (0,1;2) impossible | (1/2,1/2;2), sign +sig: O_+ |
| O_+ (1/2,1/2;2) | (1,0;1), N | (1,1;1), D_+ |
| D_+ (1,1;1) | (1/2,1/2;2), O_+ | x' = 3/2, impossible |

(entries (|x|,|y|;|<r,v>|)). These are the eight transitions of the text and no others. So between two N-phases the word is (6.2).

*At a level of a non-real critical point* (|w_1| = 1, fibre I_n, n = 2, 4, vanishing cycles +-delta_0): c' = T_{delta_0}^n c. In an N-phase delta_0 = +-r: r' = r, and c'(v+mu r) = -v-(n sig<r,v>-mu)r, so v' = v+(n sig<r,v>/2)r = v+-(n/2)r, integral and primitive. In a G-phase delta_0 = +-v: v' = v, r' = r+-(n/2)v. In both cases delta_0 has the same coordinates, |<r,v>| = 1 as before, and E_w(R), which is smooth at the level, does not change its topology. So the type is the same on both sides, as 6.4 and 6.6 say.

### 5.7 Section 6.5

*Four functions.* Extend omega_a by omega_{a+4} = omega_a+2pi. A loop in T^2 acts as a -> a+s. The sum of four consecutive ones is constant (det(D(k)C) = det C), and the shift would add 2pi s; so s = 0. D(k+(pi,pi)) = -D(k) gives omega_a(k+(pi,pi)) = omega_{a+s'}(k)-pi, and the sum gives s' = 2.

*The interval.* Let f be a Morse function on T^2 with different critical values and i(t) the rank of H_1({f <= t}) -> H_1(T^2). i(t) does not decrease, goes from 0 to 2 and increases by at most 1 at a critical value (one handle). For a regular t the image of H_1({f >= t}) is the orthogonal complement of the image of H_1({f <= t}), so it has the rank 2-i(t). If the level t has a non-contractible component, both ranks are >= 1, so i(t) = 1. If all components are contractible, one of the two sides contains the complement of finitely many discs, so i(t) is 0 or 2. So the levels with a non-contractible component form one non-empty open interval; its ends are critical values. The boundary of {f <= t} is null-homologous, so the number of non-contractible components is even; E_w(R) has at most two ovals, so it is 2, and E_w(R) contains nothing else.

*No real critical level inside:* on both sides the type would be N, but N -s-> O_-, and N -e-> is impossible. So the interval of each function is one N-phase (non-real levels on it do not interrupt it, 5.6). The intervals of omega_1 and omega_2 are different phases, because otherwise there would be four ovals. Every N-phase comes from one of the two functions. So there are exactly two. With (6.2): (6.3), r = 8+2(i+j+i'+j'). r <= 16 because the Euler numbers over C^\* add up to 24-8 = 16. In (6.3) two letters s are neighbours only at N_1 and N_2: this is used in 10.4.

### 5.8 Section 6.6

Over C^\* only the rays (+-1,0,0), (0,+-1,0) of the fan matter; the faces of C_W, C_E on the one hand and of C_S, C_N on the other hand have only four-valent vertices in common. So the part of Y_Q over C^\* is C^\* x (P^1xP^1 minus the four corners), and the values of the (2,2)-form at the corners are, up to sign and powers of w, m_13, m_14, m_23, m_24. So E_{w_1} is the whole curve, as a scheme. At most four components with multiplicity, because every component has a bidegree /= (0,0). Fibres of Kodaira's list with multiple components: I_b^\* (4+2(b+1) >= 6), IV^\* (12), III^\* (18), II^\* (30 components with multiplicity); I_n with n >= 5 has too many components. With F4 this gives (6.4). All these fibres are reduced, so the critical points of w on them are isolated, and the Euler number of a fibre is the sum of the Milnor numbers. For C' near C the part of X_{C'} over a small disc around w_1 has the same Euler number. So at most four critical points tend to one level. Real critical points at different positions of one fibre are allowed here. "Consequences": for C in G cap M^0 a level with a real critical point has, by Lemma 6.1(c), only real singular points; they are critical points at the same level, so there is only one, and it is non-degenerate: I_1. Correct.

### 5.9 Sections 7.1 and 7.2

*(i)* On an arc of regular levels between s and s' the cycle v is unique up to sign and vanishes at both ends (6.4). The vanishing cycles of two neighbouring s are the same v, because v is primitive and anti-invariant on the arc between them. S^2 = -2; sigma maps w to itself on the circle and v to -v: sigma S = -S.
*(ii)* On the ray through w_1 delta_0 is constant for |w| < 1 (levels of non-real critical points: see 3(d)); outside it is -+delta_infinity. It vanishes at the I_4 fibres, because it is invariant under their monodromy. sigma reverses the ray and maps delta to c delta: sigma S_h = -S_h for c delta_0 = delta_0 (N), +S_h for c delta_0 = -delta_0 (G), modulo Theta, Theta'. Different nodes change S_h by combinations of Theta (Theta'), which are orthogonal to T.
*7.2.* The four curves C_W, C_E, C_S, C_N are pairwise disjoint (their faces share no edge), so D_-^2 = 4(-2) = -8; D_-.F = 2+2-2-2 = 0; every Theta and every Theta' meets one of C_W, C_E and one of C_S, C_N, so D_-.Theta = D_-.Theta' = 0. div(x^2) = sum <n_f,(2,0,0)>D_f = 2C_W-2C_E+sum(+-Theta)+sum(+-Theta'). For S as in (i) S.Theta = S.Theta' = 0, so S.C_W = S.C_E, S.C_S = S.C_N, S.D_- = 2m, m = S.C_W-S.C_S. The D_--component is (2m/-8)D_- = -(m/4)D_-. For S_h: near a node between Theta_i and Theta_{i+1}, S_h.Theta_i = -S_h.Theta_{i+1} = +-1; div(x^2).S_h = 0 gives S_h.(C_W-C_E) = 0 or +-1 for each node, and exactly one of the two signs (x, y) changes at a node; the sum over two nodes gives S_h.(C_W+C_E) = S_h.(C_S+C_N) mod 2, so mu is an integer.
*A_3-parts.* In span(Theta) write Theta_i = e_i-e_{i+1}, e_i.e_j = -delta_ij. The vector with the products +1, -1 with Theta_i, Theta_{i+1} and 0 with the others is e_{i+1}-(1/4)sum e, with the square -3/4; for two different nodes the product is +1/4, with opposite orientations -1/4.

### 5.10 Section 7.3, Lemmas 7.1 and 7.2

*Periods.* Let eta be the holomorphic form on E_w that is real on real ovals. per(r) and per(v) are real and imaginary (or the other way round, depending on the constant factor), and by Riemann's relation both are /= 0. At an s the period over v has a finite limit /= 0.

*Hidden classes.* The part of the pairing of S_h with Omega over |w| < 1 is const times the integral of W(w)dw from 0 to w_1, that is, const I(w_1); the other half is its mirror image under sigma. So one gets 2i Im I (N) or 2 Re I (G). On the circle dI/dtheta = iwW = iU, U = x per(r)+y per(v), per(r) in iR, per(v) in R. So d Im I/dtheta = y per(v) = P, d Re I/dtheta = i x per(r) = P'. P = 0 iff y = 0 iff type N; P' = 0 iff x = 0 iff type G. At a non-real level on an N-phase per(r) = +-per(delta_0) = +-2 pi i times the residue at the node, /= 0; so P' /= 0 there. The same for P on a G-phase.
*Sign of P between two N-phases:* at an s outside the N-phases y' = 2y or y/2 (table in 5.6), and per(v) is continuous and /= 0 at the level. At an e U = A+B log(zeta) with A analytic; the divergent part of U is y per(v), which is real on both sides, so B is real, and P -> +-infinity with the same sign on both sides. *Across an N-phase:* y = x sig<v,r>/2 before and -x sig<v',r>/2 after, x and r taken in the phase; with F1, sign(<v,r>per(v)) is the same at both ends; so P changes its sign. The same for P' with r, v and s, e exchanged.
*Conclusion.* I is holomorphic in the disc and continuous on the closed disc (only logarithmic singularities of W), I(0) = 0, so Im I has mean value 0 on the circle. It is constant on each N-phase, strictly increasing on one of the two arcs between them and strictly decreasing on the other. So its maximum, > 0, is taken on one N-phase and its minimum, < 0, on the other. This is Lemma 7.1. The same for Re I and the G-phases.

*Lemma 7.2.* (S,S') = S.S'-S_Pi.S'_Pi.
- S, S' of type (i): S_Pi.S'_Pi = (mm'/16)(-8) = -mm'/2. a+b (same v) is the class of a sphere over a path that passes the common end point on one side (the difference bounds the union of the v_w over a half disc), so (a+b)^2 = -2 and a.b = 1. Spheres over disjoint arcs: 0.
- h_j^2 = -2-(-3/4-3/4-mu^2/2) = (mu^2-1)/2.
- (h_1,h_2): with different nodes at both ends S_{h1}.S_{h2} = 0. By Lemma 7.1 the positive orientations use delta_0 with opposite signs, on both halves, because delta_infinity = -delta_0 for both N-phases. So the A_3-parts have the products -1/4, -1/4, and (h_1,h_2) = 1/4+1/4+mu_1mu_2/2.
- (h_j,S) = S_h.S+mu m/2; S_h.S = 0 for S /= b_j because the ray does not meet the arc.
- *Sign of S_h.b_j.* Tangent vectors (d_rho,delta) and (d_theta,v): exchanging two of them gives S_h.S_b = -<delta,v> with (d_rho,d_theta) positive. Let Omega = dlog w ^ eta. int_{S_b}Omega = i int dtheta int_v eta > 0 gives int_v eta = -iq, q > 0. int_{S_h}Omega = 2Re J, dJ/dtheta = if, f = int_delta eta, d Re J/dtheta = -Im f. Positive orientation: Re J has its maximum on N_j, so Im f > 0 just after N_j. Near s_c, zeta = theta-theta_c, Im zeta > 0 inside: f = f_a+beta log zeta. For zeta < 0 (on N_j) f is real: so beta is real and Im f_a = -pi beta. For zeta > 0 Im f = -pi beta > 0, so beta < 0, and f -> +infinity as zeta -> 0-. f has no zero on N_j, so f > 0 there. Riemann: Im(conj(per_a)per_b) > 0 if <a,b> = 1. With per_delta = f > 0, per_v = -iq the imaginary part is -fq < 0; so <delta,v> = -1, S_h.S_b = +1. If the constant factor of Omega is replaced by its negative, both orientations change and the product stays the same.
All formulas of Lemma 7.2 are confirmed.

### 5.11 Lemma 8.2

*Formal algebra.* A^{-1} for A = A_3 is (1/4)((3,2,1),(2,4,2),(1,2,3)), so q(y) = (3alpha^2+4beta^2+3gamma^2+4alpha beta+2alpha gamma+4beta gamma)/4 = s^2/4+(alpha^2+gamma^2)/2. By Lemma 7.2 the Gram matrix of the 8 vectors is G_0+(1/2)M(x)M. With w_j = (a_j+2b_j+c_j)/2: G_0(w_j,.) is -1 on b_j, 1 on h_j and 0 on the other six; so u_j = h_j+w_j is orthogonal to the triples; u_j^2 = h_j^2+2(h_j,w_j)+w_j^2 = -1/2+2-1 = 1/2; (u_1,u_2) = (h_1,h_2)\_0 = 1/2. So G_0 has rank 7, signature (1,6), kernel u_1-u_2. Since the 8 vectors span T_- (rank 6, signature (1,5)), the Gram matrix has rank 6. If M(u_1-u_2) /= 0, it has rank 8. So M(u_1) = M(u_2) = nu, and u_1 = u_2 in T_-. On the 7-dimensional quotient G_0 is non-degenerate, and G_0+(1/2)M(x)M is singular iff 1+(1/2)G_0^{-1}(M,M) = 0, G_0^{-1}(M,M) = -q(m_1)-q(m_2)+2nu^2. This is (8.6); its second form follows from s(m_j)/2 = nu-mu_j.
*(8.7).* Values (y_j,z_j) belong to a vector e of T_- iff they vanish on the kernel of the Gram matrix, spanned by u_1-u_2 and G_0^{-1}M = (-A^{-1}m_1,-A^{-1}m_2,2nu u). The first gives z_1+s(y_1)/2 = z_2+s(y_2)/2 = t/2, the second sum m_j^TA^{-1}y_j = nu t; polarisation of q gives m^TA^{-1}y = ((nu-mu)s(y)+m_a alpha+m_c gamma)/2. Then e^2 = G_0^{-1}(e,e) = 2(t/2)^2-q(y_1)-q(y_2). Correct.

*HH.* With mu_j = 0 (8.7) becomes sum(m_a alpha+m_c gamma) = 2nu(z_1+z_2), and (8.6) becomes sum m_{a,c}^2 = 4. First case: z_j = 0, s(y_j) = t: e^2 = t^2/2-2(t^2/4)-(1/2)sum(alpha^2+gamma^2) < 0; beta_j >= 0 for large t. Second case (all four equal, w.l.o.g. 1): x_- has positive values, so nu > 0; nu = 1+m_{b1} is an integer, so nu >= 1; the vector in the text satisfies (8.7) (t/2 = 1+(nu-1) = nu; sum = 2nu) and e^2 = 2nu^2-(nu-1)^2-3nu^2 = -2nu^2+2nu-1 < 0.

*D'D'.* The six spheres are a basis of T_- because W^0 = T_-. det = det(-A)^2(1-(q(m_1)+q(m_2))/2) = 16(-nu^2). Sherman-Morrison: (Gram^{-1})_{bb} = -1-(1/2)(nu-mu_j)^2/(-nu^2). If both are >= 0: 4nu^2 <= 2+2nu^2, |nu| in {1/2,1}. |nu| = 1: both squares equal 2, impossible in (1/2)Z. |nu| = 1/2: nu-mu_j is half-odd with square >= 1/2, so >= 9/4; 9/2 <= 5/2 is false. So one dual vector has e^2 < 0; its values are 1 on b_j and 0 on the other five, and no h_j is in Sigma_0.

*D'H.* n_0 = 2h_2+b_2 (mu_2 = 0): n_0^2 = -2+4-2+m_{b2}^2/2. If m_{b2} = 0: values 1, 1 on a_2, c_2 and 0 on a_1, b_1, c_1, b_2, h_2. With z_2 = beta_2 = 0: t = alpha_2+gamma_2, z_1 is determined and unrestricted, and (8.7) is k.y = 0 with k as in the text. *Not all k_i > 0:* for x = x_- (8.7) reads k.y = 2nu(beta_2+2z_2) with positive values, so nu >= 1/2; m_{a2}, m_{c2} > nu and nu = m_{b2}+(m_{a2}+m_{c2})/2 give m_{b2} <= -1 and (m_{a2}^2+m_{c2}^2)/2 >= (nu+|m_{b2}|)^2; (8.6) gives (nu-mu)^2+2nu|m_{b2}|+m_{b2}^2 <= 2; since 2nu|m_{b2}|+m_{b2}^2 >= 2 this forces nu = mu, but k_2 = 2(nu-mu) > 0. All k_i < 0: replace D_- by -D_-. So k.y = 0 has a solution y >= 0, y /= 0; e /= 0 is orthogonal to n_0. If m_{b2} /= 0, n_0^2 > 0 and e^2 < 0. If m_{b2} = 0, n_0 is isotropic and e^2 < 0 unless e is a multiple of n_0; then alpha_2 = gamma_2, k_4 = -k_5, and the replacement in the text works: k_4 = k_5 = 0: only alpha_2 /= 0; k_4 /= 0: beta_1 = 1 together with alpha_2 or gamma_2 (whichever has the sign of k opposite to k_2) if nu /= mu, beta_1 = 1 alone if nu = mu. None of these is a multiple of n_0. (e,S) >= 0 on Sigma_0 = {a_1,b_1,c_1,a_2,b_2,c_2,h_2} in all cases. The case mu_1 = 0 /= mu_2 is the same after exchanging the labels.

All constructions depend only on the integers and the labels. The hypothesis "x_- is in P_0", which the proof uses (positive values), is given by Lemma 8.1(a), (c) in 8.4. So the lemma is valid as it is used.

---

## 6. Quoted theorems and their hypotheses

| Theorem | Where | Hypotheses satisfied? |
|---|---|---|
| Toric vanishing for O(-P) (Batyrev-Borisov form) | 5.2, 5.3(a) | yes; Y_Q is a complete (projective) toric variety, O(P) is generated by sections (P = 0, Q_i, Q); relative interior points are meant, as the text says |
| Local Torelli, deformations with given algebraic classes | 5.3(b) | yes; projective K3, the 13 classes span a lattice of rank 10 that contains an ample class |
| Strong Torelli (Piatetski-Shapiro, Shafarevich) | 5.3(c) | yes; Hodge isometry of H^2(X,Z) that maps an ample class to an ample class |
| Rigidity of (-2)-curves | 5.3(b), 10.4 | yes; smooth rational curves on K3 surfaces |
| Borel, Harish-Chandra | 5.3(c), 8.2 | yes; SO(1,5), and SO(1,n), n >= 3, are semisimple; T_+, T_-, V_J are rational |
| Kodaira's list of fibres and monodromies | 6.6, Lemma 6.1 | yes, with F4 |
| Picard-Lefschetz | 6.1, 6.4, 7.1 | yes for non-degenerate critical points of w on the smooth surface X_C; F9 |
| Morse theory on T^2 | 6.5 | yes; for C in G all critical points of omega_1, omega_2 are non-degenerate with different values |
| Riemann's bilinear relation | 7.3, Lemma 7.2 | yes; smooth fibres |
| Lefschetz fixed point formula for sigma | 5.2 | yes; sigma is a smooth involution of a compact manifold, the fixed point set is a closed surface with chi = 0 |

Brieskorn's theorem and the semialgebraic facts are used only in Sections 8-10.

---

## 7. Interface to Sections 8-10

| Place | What is used | Proved in | Result |
|---|---|---|---|
| 8, intro | q = 4 => r = 16 => no non-real critical points | 6.3, 6.6 | ok |
| 8.1 boxes | period map is a local diffeomorphism on M^0/T^6 | 5.2(b) | ok (all of M^0) |
| 8.1 labels | critical levels of nearby coins lie near those of C; at most 4 per arc | 6.6 | ok |
| 8.1 flat classes | a_j, c_j, h_j, g_j, m, mu flat; b_j only if no non-real level on N_j; jump of b_j | 7.1, 7.2, 6.6 | ok; the jump formula is correct (vanishing cycle +-r, <r,v> = +-1) |
| (8.2) | four critical points at one level: I_4 or IV; I_4 with one real node has only real ones; IV has one singular point | (6.4), Lemma 6.1(c) | ok |
| 8.2, finite volume | at most two coins per point, for the connected image of W; Gamma_J arithmetic | 5.2(c) | ok; connected subset is what 5.2(c) states |
| Lemma 8.1(a) | the pairing is the maximum of Im I (Re I) over the disc | 7.3 | ok |
| Lemma 8.1(b)-(d), (8.3) | products of Lemma 7.2 for classes that are defined at the same coin | 7.2 | ok; (8.3) re-derived |
| 8.4, q = 4 | h_j^2 >= 0 if mu_j /= 0; Lemma 8.2 with x_- in P_0 | 7.2, 8.2 | ok |
| 9.1 (9.3) | per(r)per(v) = +-A abs(<r,v>), abs(<r,v>) in {1,2} | 6.3 | ok |
| 9.2, Steps 1-3 | pairings of h_j, g_j are Im I, Re I on the phase; x, y bounded; only the four phases N_1, G, N_2, G' | 7.3, 6.3, 6.5 | ok, also with non-real levels on the circle |
| 9.2, Step 4 | vanishing cycles inside the disc are +-delta_0, N = sum of Euler numbers; steps of 6.4 | 6.1(a), 6.4 | ok; (9.4) and the step sig/2 of kappa re-derived |
| 10.1(alpha) | dimension 2 of M' \ M^0 modulo T^6 | 5.1 | ok with F13 |
| 10.2 | A_Q, l'^2 = -2, sigma l' = l', sigma Theta_f = -Theta_{-f}, E.l' in (1/2)Z | 5.2 | ok |
| 10.2, Step 3, j = 2 | abs(E_0.l) = 1 at a double point of a coin C' near C_b that need not lie in W_D | 5.2 | ok, because statement and proof are local (F5) |
| 10.4 | multiple real singular points => I_n with real nodes; exactly n real letters near the level; neighbouring letters s only at N_1, N_2; pairing = integral of abs(per(v)); S /= 0 | (6.4), 6.1(c), 6.5, 7.3 | ok |
| 10.5 | no fibre is singular along a line | (6.4) | ok |
| 10.6, Step 1 | per(v) /= 0 and continuous on compact arcs of regular levels; at most 4 critical points per level | 7.3, (6.4) | ok |
| 10.6, Steps 1, 3 | b_j constant and positive on K_B cap U | 7.1, 7.3, (8.2) | ok |

I checked these places only as uses of my part. This is not an audit of Sections 8-10.

---

## 8. Attempts to break the statements numerically (evidence, not proof)

All programs are my own (`checks/square-lattice-audit-b/`); they share no code with the author's.

1. **Coins with a non-real critical level on the circle** (`wall.py`, `wall2.py`, `wall3.py`). Explicit construction: choose the critical point (x,y,z), |z| = 1, not real, and unitary C with Cu = d^{-1}u, C conj(v) = conj(d)conj(v), v_iu_i = (al,al,be,be). 5600 random coins in two families, r = 8 to 14. Types on the two sides of the level: N-N or G-G; the cyclic word is of the form (6.3). In 46 cases double precision gave another type or another word (mostly because a real level lies within 1e-10 to 1e-3 of the non-real one or two real levels nearly coincide, in a few cases because a real critical point was missed). Repeated with 60 digits (44 cases) and 240 digits (2 cases, both near a coin with a double eigenvalue): N-N or G-G and a correct word in every case. No exception to Lemma 6.1(b), (c).
2. **Fibres I_4 over the circle** (`i4.py`), 210 coins with p_C a product A(k_1)B(k_2) at one level, then perturbed. Nodes all non-real: four non-real critical points, type N or G on both sides; nodes all real: four real critical points. No mixture.
3. **Vanishing cycles** (`vcyc.py`). At 24 non-real levels on the circle and 79 critical values inside the disc the shortest period is +-2 pi i w W(w), the period over delta_0, with relative error < 1e-15.
4. **Search for a degenerate critical point inside the disc** (`cusp2.py`). Descent over U(4) for |det Hess w| at a non-real critical point in local coordinates, with an upper bound for |w|. Bound 0.9, 75 starts: the smallest value was 0.57. Bound 0.7, 10 starts: 9.1. Bound 0.97, 10 starts: 0.27. The bound was active at the end of every run, so small values were found only for |w| -> 1; there they are possible, because a pair p, sigma(p) can merge at a real point. In logarithmic coordinates the determinant also tends to 0 when the point runs to a boundary curve; this is an effect of the coordinates.
5. **State diagram** (`states.py`): exact integer calculation of all transitions: the eight of 6.4 and no others; (9.4) with the step sig/2 of kappa: no mismatch.
6. **Words**: 12000 Haar coins (r = 8: 5608, 10: 3265, 12: 1885, 14: 813, 16: 429), and 240 coins with one, two or three c_ii = 0: always two N- and two G-phases and a word of the form (6.3).
7. **Lemma 7.2 with numerical periods, products without the m-terms** (`gramcheck.py`, `zerodiag.py`, `gramwall2.py`, `gramwall3.py`). From some pairings and the Gram matrix all other pairings and the square of omega_- are predicted; the test is omega_-^2 = omega_+^2 and the remaining pairings. 20 Haar coins with r = 8, ..., 16: 11-12 digits. 16 coins with some c_ii = 0: 1e-14. Coins with a non-real pair at distance 6e-6 to 6e-3 from the circle, on N- and on G-phases, on both sides of the crossing, r = 8, 10, 12. First integrator (`gramwall2.py`, 40 coins, 80 tests): 67 tests agree better than 1e-9; 10 have a visible quadrature error of the integral I (up to 4e-5) and a deviation of the same order (up to 1.2e-4); 3 failures of the program. Better integrator (`gramwall3.py`, 72 coins, 144 tests): in 136 tests the agreement is better than 1.2e-9 (median 4e-14); 8 failures of the program, no wrong value. (The Gram matrix used is that of 7 classes in T_-+Q D_-; its signature was (1,6) every time.) Two coins were counted with r = 6 in double precision, which would contradict (6.3). With 60 digits both have r = 8, the type N on both sides of the crossing and a correct word; in double precision two real critical points with levels only 3e-4 and 3e-5 apart had not been recognised as real.
8. **Jump of b_j** (`jump.py`, `kink.py`): when a pair crosses N_j, the pairing of b_j has a kink of exactly the size predicted by Picard-Lefschetz. So the restriction in 7.1 is necessary.
9. **F1 directly** (`f1test.py`, `f1test4.py`). Coins with a non-real level exactly on a phase; the cycles r, v before and behind the level were compared by continuing W and the periods through |w| < 1. I_2, 24 coins: N-phase (11) v' = +-(v+-r), r' = +-r; G-phase (13) r' = +-(r+-v), v' = +-v. I_4, 16 coins: N-phase (5) v' = +-(v+-2r); G-phase (11) r' = +-(r+-2v). delta_0 is unchanged in all cases. This is the rule v +- (n/2)r of F1.
10. **The integers m, mu, nu and (8.6), (8.7) on real coins.** These tests see the m- and mu-terms of Lemma 7.2, which the test in item 7 does not see. The integers are determined from the numerical pairings as the shortest integer relation "x_- is orthogonal to D_-" (entries of size <= 2; the next relation has an entry >= 11); then exact conditions are tested.
   - *All r* (`relgen.py`, `rel8coins.py`): bases of 7 classes out of h_j, b_j, the existing a_j, c_j and spheres from N_1 to critical values inside the disc, Haar coins, in T_- and in T_+: 602 tests (r = 8: 281, r = 10 to 16: 321). M^T G^{-1} M = -2, that is, D_-^2 = -8 with S.D_- = 2m, holds exactly in all of them, and the m of the other classes are integers. (Two tests, both with the same coin, needed a better quadrature; 28 failures of the integrator are not counted.)
   - *r = 16, the case of Lemma 8.2* (`lemma82coins.py`): 120 tests in T_- and T_+. (8.6) holds exactly, all parities are right, z_1+s(y_1)/2 = z_2+s(y_2)/2 up to 2e-11 or better. In 111 tests (HH and D'H) the vector e of the text exists, (e,S) >= 0 and e^2 < 0. In 9 tests (D'D') nu = 0 and a, b, c have rank 5, so W^0 /= T_-; then the lemma does not apply ("so nu /= 0" in its proof), and 8.4 uses its formulas for W^0 /= T_- (here W^0 is negative definite of dimension 5). So this case distinction in 8.4 is really needed. nu = 0 in all 120 tests.
11. **Lemma 8.2, all patterns in a box** (`lemma82.py`, exact rational arithmetic). All integer patterns that satisfy the hypotheses with |m| <= 3, |mu| <= 4 (836 D'H, 1128 D'D', 82 HH) and with |m| <= 4, |mu| <= 3 (1470, 1922, 108): the vector e of the text exists, (e,S) >= 0, e^2 < 0. No exception. (Patterns without any x with positive values, or with W^0 /= T_-, occur; they do not satisfy the hypotheses.)
12. **Rank**: the differential of the period map has rank 10 (3 coins); the quartic with 16 lines (Section 5.3) was checked numerically.

---

## 9. What this audit does not cover

- Sections 1-4 (except Lemma 2.1 with its supplement, which I checked because Lemma 6.1 uses it) and Sections 8-10, except Lemma 8.2 and the uses listed in Section 7.
- The theorems of Section 6 of this report are quoted, not proved.
- [T1] was used only for the definition of G.

**Final verdict for part B: VALID WITH MINOR FIXES.** The fixes are F1, F2, F4, F5, F6 (short additions to proofs, complete texts in Section 2). The other findings concern wording only.
