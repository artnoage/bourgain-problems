*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version of `SQUARE-LATTICE.md` (sha256 `4cd3a536...`), Lemma 5.1, Section 8 without Lemma 8.2, Sections 9 and 10, and the logic of Theorem D; "the note" and "the text" mean this version. [T1] is `GENERIC-SIMPLICITY.md`. The findings F1 to F7 and the remark R2 are carried out in the published version (F3 with a group Gamma_J that preserves the classes b_j up to a common sign, the second possibility named in the report); R1 and R3 need no change. The auditor's own proof for r < 16, which the report mentions, is not published; it is not the proof in `SQUARE-LATTICE-SECOND-PROOF.md`. Three letters differ in the published version: L_J (here W^0), {} for the empty set (here 0), and Sigma_J, P_J also for q = 4 (here Sigma_0, P_0). sha256 of the original report: `76bb12a05855782ff89fec048a9bcabd629467314daa6fffa74aed301c368eff`.*

# Audit C of `SQUARE-LATTICE.md`: Lemma 5.1, Section 8 without Lemma 8.2, Sections 9 and 10, logic of Theorem D

30 December 2026. AI-written audit (independent of the author; no other audit of this text was read).
Object: the audited version of `SQUARE-LATTICE.md`, 112585 bytes, sha256 4cd3a536c195deb572e683c459e300c59534e11e628c5eb2f7376ec5bbce6c8b (checked).
Notation of the text; (n.m), "Step n", "Lemma n.m" refer to it. "dim" of a T^6-invariant set of coins = dimension modulo T^6, except where "in U(4)" is said.

## 0. Verdict

| item | verdict |
|---|---|
| Lemma 5.1 | VALID WITH MINOR FIXES (F5: two counts are only indicated) |
| 8.1: U^, (8.1), labels, flat classes, (8.2) | VALID WITH MINOR FIXES (F2) |
| 8.2: W_J is a manifold of dimension 10-\|J\| and of finite volume | VALID WITH MINOR FIXES (F3) |
| Lemma 8.1 (a)-(d) | VALID |
| 8.4: the flows, (8.4), (8.5) | VALID |
| 8.6: Proposition 8.3 implies Theorem D | VALID WITH MINOR FIXES (F4) |
| Lemma 9.1 and 9.1 | VALID WITH MINOR FIXES (F1) |
| Proposition 9.2 | VALID |
| 10.1: (g1), (g2) | VALID WITH MINOR FIXES (F7) |
| Lemma 10.1 | VALID WITH MINOR FIXES (F6) |
| 10.3, (10.4) | VALID |
| Lemma 10.2 | VALID |
| Lemma 10.3 (a)-(d) | VALID |
| Proposition 8.3 (10.6) | VALID |
| Theorem D, logic of the whole proof (given the statements of Section 5 below) | VALID |
| **the part as a whole** | **VALID WITH MINOR FIXES** |

No gap was found. All fixes are additions of a reason or of a definition; no statement has to be changed. For the most critical step (Lemma 10.1, Steps 3 and 4) Section 4 gives a second derivation which uses neither the corank argument
at the singular points of Y_Q nor the numbers |E_0.l| = 1 and l'^2 = -2. For r < 16 I have written another proof of Theorem D by a different route (my own work on an earlier version; it is not published, and nobody else has checked it). The numerical tests (Section 7) agree with the text everywhere; they are not part of any proof.

## 1. Findings

**F1 (9.1, sentence after "At w = 0, q = ..."). Missing reason; minor.** "g_2(0) is a non-zero absolute constant" does not imply "Disc vanishes at 0 to order >= 4 for every C in U(4)"; it only gives order >= 1. The sentence is true. It is used in Lemma 10.3(b) (Disc is divisible by w^4 for all parameters pi, also for coins outside M^0) and in Lemma 9.1(b), where order >= 1 would already be enough (12+12+1+1 > 24).
Corrected text: "For C in M^0 the fibre w = 0 is of type I_4 and g_2(0) /= 0, so Disc has order 4 at w = 0. The coefficients of w^0, .., w^3 in Disc are polynomials in the entries of C and vanish on M^0, which is dense in U(4) (Lemma 5.1); so they vanish on U(4)."

**F2 (8.1, "Labels"; also 8.2, 10.3, 10.6). A choice is not mentioned; minor.** Boxes lie in M^0/T^6, but the levels of a coin are not functions on M^0/T^6: the phase e^{ia} in T^6 rotates all levels. So "the levels lie in short disjoint arcs" has no meaning for a box as it stands.
Corrected text (at the beginning of "Labels"): "T^6 is compact and acts freely, so M^0 -> M^0/T^6 is a principal bundle and has a smooth section over the ball B. Levels, letters and arcs are those of the coins of a fixed section. For another section all levels of a coin are multiplied by the same number of modulus 1; the cyclic word, the labels and the classes do not change."

**F3 (8.2, definition of W_J and the map to Gamma_J \ (H^5_+ x H_J)). Four facts are used without a reason; minor.** (i) W_J is Hausdorff; (ii) the manifold structure; (iii) the number of germs is bounded; (iv) x_- is defined only up to sign, and the positive orientation of b_j depends on this sign, so a closed path in W could a priori carry b_j to -b_j.
Corrected text: "Topology: a neighbourhood of (C,K) consists of the pairs (C',K'), C' in B with (x_-(C'),b_j) = 0 for j in J, K' = the germ of K at C'. (K cap B' = {C'' in B' : (x_-(C''),b_j) > 0, j in J} is connected, and open and closed in U^ cap B', for every small box B' at C'; so it is one component, and (C',K') is in W_J.) If two such neighbourhoods
of (C,K_1), (C,K_2) meet, then K_1 and K_2 are components of U^ cap B with a common point and with the same labels there, so K_1 = K_2; hence W_J is Hausdorff. U^ is semialgebraic (the condition dim(B \ U) <= 8 is a condition on the local dimension of a semialgebraic set); in a finite triangulation of (M^0/T^6, U^) every local component of U^ at C contains an open
simplex of the star of C, so the number of local components is at most the number of simplices. Sign: the label N_1 fixes the sign of Omega (for det C = 1 let Im I have its maximum on N_1, see 7.3; C -> iC changes the sign of Omega and exchanges maximum and minimum). So x_- and the positively oriented classes are single-valued on W_J."
(Without the last remark one has to replace Gamma_J by {gamma in Gamma : gamma b_j = +-b_j, j in J, with a common sign}, which contains Gamma_J with index <= 2. The volume is finite in any case.)

**F4 (8.6, proof of Theorem D). Wording; minor.** (i) The flow is not defined on a null set, so a compact set A of positive volume need not be mapped. (ii) Uniformity is not needed. (iii) Less than Proposition 8.3 is enough.
Corrected text: "Let A in W be a measurable set with 0 < vol(A) < infinity. For almost every point of A the path exists for all tau >= 0, and the volume factor tends to infinity. The time-tau map is injective on this part of A, so vol(W) >= int_A (volume factor of f_tau), and by Fatou's lemma the right-hand side tends to infinity."
(The argument needs only that {tau_\* = infinity} has positive measure. The text proves more, that it has full measure.)

**F5 (Lemma 5.1, proof). Two counts are only indicated; minor.** (i) "Each failure of (M1) or (M2) is a complex equation: codimension 2" needs a reason, because the zero set of a complex polynomial on U(4) can have real codimension 1 or 4. (ii) "or similar" hides a case distinction. Both counts are written out in 2.1; the results are those of the text.
Corrected text for (i): "{c_ij = 0}: C e_j is a unit vector in a coordinate hyperplane: 5+9 = 14. A 2x2 minor with rows I and columns K vanishes iff C maps a unit vector u in C^K into C^{I^c}: 2 (u modulo phase) + 3 (Cu) + 9 (U(3)) = 14." For (ii): "They are dependent only if t_i = c r_i for all i with r_i /= 1; then sum(r_i-1/r_i) =
(sum r_i)(1-1/rho) = 0, rho = r_1r_2 = r_3r_4, so rho = 1; either all r_i /= 1 (5+3+4 = 12), or r_1 = r_2 = 1, r_3r_4 = 1 (4+5+4 = 13), or the same with the pairs exchanged; one or three r_i = 1, or r_1 = r_3 = 1, would imply that all r_i = 1."

**F6 (Lemma 10.1). Two small additions; minor.** Step 1, last sentence: that the minimal resolution is a K3 surface needs H^1(O) = 0; add "(H^1(X_b,O) = 0, since H^1(Y_Q,O) = 0 and H^2(Y_Q,O(-Q)) is dual to H^1(Y_Q,O) = 0; rational double points are rational)".
Step 3(B), j = 2: C'' may lie in another chamber of the complement of the discriminant than C_n. Add: "Join C_n and C'' by a path of complex coins near C_b with smooth surfaces (the complement of the discriminant is connected). The transport along it maps l to l and R_p to the lattice of the Milnor fibre at p of X_{C''}; so the vanishing sphere of X_{C'} corresponds to a root alpha of R_p with |alpha.l| = 1."

**F7 (10.1, (g2)(alpha)). Missing reason; minor.** "dimension 8-6 = 2" needs finite stabilisers, and T^6 does not act freely on these coins. Add: "(the calculation of 5.1 gives t_1 = t_2 = 1/t_3 = 1/t_4 and t_1^4 = 1, so the stabilisers are finite)". Only dimension <= 6 is needed (|J| = 2).

**Remarks without a finding.** (R1) Lemma 10.2, case E^\* /= E (with T_+-component of E equal to 0): the argument of the text shows that no coin near C' is in G. As G is dense in U(4), this case is impossible for every coin of M^0, not only for C' in closure(U).
(R2) 10.2: "after applying elements of T^6" is not needed, U(4) is compact. (R3) In 8.4 the flow for W^0 of signature (1,k-1) is not defined at rho = 0 (u is undefined there); this is a closed null set, as the text says.

Findings of my audit of the earlier version (b_j is not flat; "move the C_n a little"; N counted fibres inside D; coins with singular X_C in B'; hypothesis of Lemma 9.1(c)): all are corrected in the present text.

## 2. Line-by-line check

Comparison with the earlier version (own diff). Unchanged and already checked by me there: Lemma 5.1 except its paragraph "(Boundary)"; 9.1 and Lemma 9.1 except the bracket in (c); Proposition 9.2, Steps 1, 2 and the algebra of Step 4; Lemma 10.3(c), (d) (= 10.6(b), (c) of the earlier version); the four flow formulas of 8.4. I have nevertheless read all of them again with
the text open. New and checked here for the first time: 5.1 "(Boundary)", 8.1, 8.2, Lemma 8.1, the use of the flow in V_J, 8.6, Step 3 and the loop in Step 4 of 9.2, 10.1-10.4, Lemma 10.3(a), (b), 10.6.
Below, "OK" means: re-derived and correct as stated. Arguments are written out where the text only indicates them.

### 2.1 Lemma 5.1

*Boundary.* c_ij = 0: 5+9 = 14. A 2x2 minor [I|K] = 0 iff some unit vector u in C^K has Cu in C^{I^c}: 2+3+9 = 14; this covers m_13, .., m_24 and the minors in (M2). (M4) fails on U(2)xU(2), dimension 8. (M2) is equivalent to irreducibility: the face polynomial a+bs+ct+dst is reducible iff ad = bc;
m_{}m_ij-m_im_j = -c_ijc_ji, m_1m_134-m_13m_14 = -[13|14][14|13], and by Jacobi the same for the other faces. OK.
*Corank 1.* adj(1-dC) = const u v^T, dp/dlog d_i = -const v_iu_i, and the tangent directions are {D_1+D_2 = D_3+D_4}; so v_1u_1 = v_2u_2 = -v_3u_3 = -v_4u_4 = kappa. C conj(v) = conj(d) conj(v) follows from v^TdC = v^T and unitarity.
kappa = 0: supp u and supp v are disjoint, and C maps C^{supp u} into itself on u, the same for conj v. A support with one element: |c_jj| = 1, dimension 1+9 = 10. Both supports with two elements: an off-diagonal 2x2 block (rows A^c, columns A) is singular, 2+3+9 = 14.
kappa = 1: v = (+-1/u_i). If conj v = cu then |d_i| = 1 for all i and conj(c)|u_i|^2 = +-1 with both signs, impossible; so u, conj v are independent (and orthogonal, sum u_iv_i = 0). C exists iff u -> d^{-1}u, conj v -> conj(d)conj(v) is isometric; <d^{-1}u, conj(d)conj(v)> = sum conj(u_i)conj(v_i) = 0 holds automatically; so the two conditions are
F = sum t_i(r_i^{-2}-1) = 0, G = sum t_i^{-1}(r_i^2-1) = 0. dF/dt_i = r_i^{-2}-1, dG/dt_i = (r_i/t_i)^2 dF/dt_i. So dF, dG are proportional only if t_i = c r_i for all i with r_i /= 1; then the case distinction of F5. In general 6+6-2+4 = 14, in the dependent cases 12 or 13. OK.
*Corank 2.* C = d^{-1} on E, E isotropic for h = diag(1-r_i^{-2}). All r_i = 1: 3+8+4 = 15. Four h_i /= 0: signature (2,2), the isotropic planes form a U(2), 6+4+4 = 14. Exactly one r_i = 1: e_i is in E, plus an isotropic line of signature (2,1): 5+3+4 = 12. r_1 = r_2 = 1, r_3r_4 = 1: E = <e_1,e_2>: 4+0+4 = 8, otherwise 1+2+2 = 5 parameters for E: 4+5+4 = 13.
r_1 = r_3 = 1: h_2, h_4 have the same sign, E = <e_1,e_3>: 8. For all r_i = 1 and independent 1|_E, V_1|_E, V_2|_E the space of the Hermitian forms ds+dk.V|_E is a 3-dimensional subspace of a space of signature (1,3) which contains the positive form 1; so det is non-degenerate on it, and X_C has an A_1 point. The dependent case is a proper algebraic subset of Gr(2,4) (it does not
contain <(1,0,1,0),(0,1,1,0)>), so <= 14. *Corank >= 3:* 3+6+1 = 10. OK.
*Consequence (end of 5.3):* coins of G have simple eigenvalues for real k, so G cap W_D is empty, and U \ M^0 has codimension >= 2; U cap M^0 is connected. OK.

### 2.2 Section 8.1

*U^.* Open by definition; U cap M^0 is dense in it because dim(B \ U) <= 8 for a small box; so U^ is connected. OK.
*(8.1).* O \ bd K = (O cap K) + (O \ closure K) is a decomposition into two open sets, O \ bd K is connected (codimension >= 2), O cap K is not empty; so O is in K cup bd K. At each point of O a small box B' has dim(B' \ U) <= 8, because K \ U and bd K cap O have dimension <= 8. So O is in U^, connected, and meets K. OK.
*Labels.* K \ U is closed in K and of dimension <= 8, so K cap U is connected and dense. On K cap U the real critical points are non-degenerate with different levels; none can leave its arc, since real critical points of coins near C are near real critical points of C (compactness). A cyclic word whose letters stay in disjoint proper arcs is not permuted by a closed path. OK with F2.
*Flat classes.* The arcs of a_j, c_j are phases of type O, which contain no levels of non-real critical points (Lemma 6.1(b)), so a_j, c_j are locally constant. For h_j (g_j) let a non-real level w_p cross the ray through w_1. Its vanishing cycle is +-delta_0. The torus swept out by delta_0 over a small loop around w_p can be moved into a small ball around the node (local model x^2+y^2 = w-w_p:
delta_0 = (w-w_p)^{1/2} times the unit circle, mapped to itself with the same orientation after one turn), so it bounds, and S_h does not change modulo the curves over 0 and infinity. The same holds when the two levels w_p, 1/conj(w_p) meet the circle inside N_j. So h_j, g_j are constant on K cap U even if non-real pairs cross N- or G-phases, and mu_j, m_a, m_c are constant because D_- is. OK.
*b_j* is constant as long as no non-real level lies on N_j; when a pair crosses N_j, b_j jumps (I have seen 219 such crossings numerically). OK.
*(8.2).* If s_b, s_c lie in one short arc I around theta_j, then the arc from s_b to s_c without other letters is inside I, or all other letters are in I; the second case would give r >= 8 critical points near one level, against (6.4). If non-real pairs p_n, sigma(p_n) have levels in N_j(C_n) for C_n -> C, four critical points tend to the level theta_j, so by (6.4) the fibre is I_4 or IV.
For I_4 the limit of s_b is a real node, by Lemma 6.1(c) all critical points near the fibre are real, contradiction. For IV the only singular point is fixed by sigma. OK.

### 2.3 Section 8.2

*Manifold.* F3 gives the topology. The b_j, j in J, are linearly independent (Lemma 8.1(b)), so {(x_-,b_j) = 0} is in period coordinates a product of a ball of H^5_+ with a piece of H_J, dimension 5+5-|J|. OK.
*Monodromy.* Along a loop in W the germ K returns to itself with its labels. The labels fix the sign of Omega (F3(iv)): for det C = 1, Omega has no free sign, and a closed path in M^0/T^6 lifts to a path from C to i^kC (up to D(k_0) and L). Under C -> iC one has I_{iC}(w) = -I_C(-w) and Omega -> -Omega; Im I keeps its maximum on N_1 along the path (Lemma 7.1), so k is even and Omega returns to itself. So the positively oriented b_j return to themselves; the 12 curves and l are flat, and the transport along unitary coins commutes with sigma. So the monodromy lies in Gamma_J. OK.
*Fibres.* If (C_1,K_1), (C_2,K_2) have the same image, there is an isometry H^2(X_{C_1}) -> H^2(X_{C_2}) which respects the curves, l, sigma and maps x_+-(C_1) to +-x_+-(C_2); by Lemma 5.2(c) there are at most two such coins, and by F3 a bounded number of labelled germs. OK.
*Volume.* Let Gamma' be the subgroup of O(T_+ cap Lambda) x O(V_J cap Lambda) that acts trivially on the two discriminant groups. It has finite index in the product, and its elements, extended by the identity on the orthogonal complement of T_+ + V_J (which contains Pi and the b_j), are isometries of Lambda in Gamma_J. T_+ and V_J are rational of signatures (1,5) and (1,n), n = 5-|J| >= 3; the groups SO(1,5),
SO(1,n) are semisimple, so Borel - Harish-Chandra applies: vol(Gamma_J \ (H^5_+ x H_J)) <= vol(Gamma' \ (H^5_+ x H_J)) < infinity, and vol(W) <= 2 (max. number of labelled germs) vol(Gamma_J \ (H^5_+ x H_J)). OK.

### 2.4 Lemma 8.1

(a) For C' in K cap U, V^{1/2}(x_-,h_j) = const |extremum of Im I_{C'} on the circle| = const max over the closed disc of +-Im I_{C'} (maximum principle; I_{C'} is continuous on the closed disc, W has only logarithmic singularities and jumps). I_{C'} -> I_C locally uniformly in |w| < 1, I_C(0) = 0, I_C'(0) = 1, so both one-sided maxima have a positive lower bound near C, and V is continuous at C in M^0.
The pairing with the constant class h_j is continuous on the box. So the limit is > 0. Non-real critical levels play no role. OK.
(b) (b_1,b_2) = m m'/2 by Lemma 7.2 (the spheres lie over disjoint arcs). Orthogonality to a positive vector and b_j /= 0 give b_j^2 = -2+m^2/2 < 0, so |m| <= 1, b_j^2 in {-2,-3/2}; dependence would give (b_1,b_2)^2 = b_1^2b_2^2 >= 9/4 > 1/4. OK.
(c) K = B_J contains, near C, exp_{x_-(C)}(eps xi) for every xi in x_-(C)^perp with (xi,b_j) > 0 for j in J; so (xi,S) >= 0 on this open cone (not empty by (b)). x_-(C)^perp is negative definite, S and the b_j lie in it, so Farkas gives S = sum t_jb_j, t_j >= 0. The four cases: J = 0: S = 0. J = {i}: 1/2 <= (S,b_i) = t_ib_i^2 <= 0. J = {j}: t_j <= 1/3, S^2 >= -2/9 > -3/2.
J = {1,2}: 1/2 <= -(3/2)t_i+t_j/2 and -1/2 <= -(3/2)t_j+t_i/2, so 1+3t_i <= t_j <= (1+t_i)/3, 8t_i <= -2. All impossible. I also ran through all 27 patterns of the m exactly (lemma81.py). For r = 16 all b_j are constant, and the case J = 0 applies to them. OK.
(d) (8.3): m = 0: (mu^2-1)/2+1/2 = mu^2/2. m = +-1: (mu^2-1)/2+(2/3)(1+mu m+mu^2/4) = (2/3)(mu^2+mu m+1/4). For J = {1,2} one projects b_j^perp further along the image of b_i, a vector of negative square, which does not decrease squares. A vector /= 0 of square >= 0 is not orthogonal to a vector of positive square in signature (1,n). OK.

### 2.5 Section 8.4

*Count.* q <= 3 classes a_i, c_i and 2-|J| classes h_j, together at most 5-|J| = n; for q = 0, J = {1,2} one class. dim V_J = 6-|J| = n+1. x_-(C) is in P_J by Lemma 8.1(a), (c), so W^0 /= 0. A proper non-zero subspace of a space of signature (1,n) is negative definite, Lorentzian, or degenerate with a null line as radical. OK.
*Negative definite.* P_J = {rho > 0, (u,S) > 0}; rho -> rho+tau maps it into itself. For k = n the vector y is fixed, the element is sinh^{n-1}. *Lorentzian.* (x,S) = cosh(rho)(y,S) increases. *Degenerate.* Square of the image: e^{2tau}-2e^tau sinh(tau) = 1; semigroup: e^s sinh(tau)+e^{-tau}sinh(s) = sinh(s+tau). With x = alpha n_0+beta n_1+xi, (n_0,n_1) = 1: height 1/beta -> e^{-tau}/beta, xi/beta fixed,
volume factor e^{-tau}e^{n tau}. *q = 4, W^0 = T_-.* (y,S)+tanh(rho)(e,S) is non-decreasing since (e,S) >= 0; the factor is cosh^4(rho+tau)/cosh^4(rho). Since n >= 3 the factors tend to infinity locally uniformly outside the null set where u is not defined. OK.
*(8.5).* f_tau maps P_J into P_J, so (x_1,S) > 0 for all S in Sigma_J; (x_1,b_j) = 0 because x_1 is in V_J; for j in J, (x_1,h_j) /= 0 by Lemma 8.1(d); for q = 4 and mu_j /= 0, h_j^2 = (mu_j^2-1)/2 >= 0. OK.

### 2.6 Section 8.6

The classes in Sigma_J are flat on W, so the generator of f_tau pulls back to a smooth vector field on W outside a closed invariant null set; maximal integral curves are unique, and the time-tau map is injective and open where it is defined, hence measurable. The Jacobian is the volume factor. With F4 the contradiction is complete. OK.

### 2.7 Section 9.1 and Lemma 9.1

x = zX, y = zY gives p_C/w = q/(XYw) and Omega = Res(dX dY dw/q). For the reduced period lattice with shortest period s and modulus t: H is comparable to 1/s (E_4 and E_6 have no common zero), A = s^2 Im t, |Disc| ~ s^{-12}e^{-2 pi Im t}; this gives (9.2) and (9.3). Order of Disc at 0: F1.
(a) ord g_2 <= 3 at a point of B: |g_2(w;C_n)|^{-1/2} <= c prod_{i<=3}|w-r_i|^{-1/2}, in L^p of the plane for 3p/2 < 2, p < 4/3; ord g_3 <= 5: prod_{i<=5}|w-r_i|^{-1/3}, p < 6/5. On the circle the exponents are 1/4 and 1/6: 3p/4 < 1, 5p/6 < 1, the same bounds. The logarithm is bounded by c+sum|log|w-d_i||, d_i the zeros of Disc(C_n), because Disc(C_b) is not identically 0. OK.
(b) A non-minimal point has ord Disc >= 12; 0 and infinity are minimal (g_2 /= 0); two such points would give 24+8 > 24; the set is invariant under w -> 1/conj w. OK. (c) Fatou; A >= c/H^2 >= c|w-w_0|^{-2}. OK.

### 2.8 Proposition 9.2

*Step 1.* Near a free arc W_{C_n} has a holomorphic extension which is bounded uniformly in n (Lemma 2.1), so I_n is bounded there and the pairing (x_-,h_j) = O(V_n^{-1/2}). OK. *Step 2.* |<delta_0,c delta_0>|A <= |W^in||W^out| is bounded on A_0, and A -> infinity for almost all w in A_0 if Disc(C_b) = 0. So n_0 = 0. OK.
*Step 3.* |dIm I_n/dtheta| = |y per(v)|, |y| <= 1; (9.3) and Lemma 9.1(a) on A_1, which contains no non-minimal point. So I_n is bounded on A_1, and an N- or G-phase with a point in A_1 would have a pairing O(V_n^{-1/2}). Only the flat classes h_j, g_j are used. The phases N_1, G, N_2, G' lie in D with their end points; so A_1 contains only letters of one alternating part (s e)^i or (e s)^j. OK.
*Step 4.* (9.4) by multiplication of the matrices. For O_- -s-> D_-: x<v,r> sig v = -2y v, so c'delta_0 = x r-3y v, nu = <delta_0,c delta_0> = 2xy<v,r> = -sig, nu' = 2nu, kappa'-kappa = -1/(2nu) = sig/2. The other letters in the same way (and checked for 12600 words by computer in my first audit).
*The loop, own derivation.* Let P_1, P_2 : H_1(J_0) -> H_1(J_1) be the transports along gamma_1, gamma_2. The closed way "gamma_1, then gamma_2 backwards" gives P_2^{-1}P_1 = T^N, all vanishing cycles in {|w| < 1} \ D being +-delta_0. The mirror image of gamma_2 has the transport c_1P_2c_0. So the monodromy of the boundary of D, first along gamma_2, then back outside, is
 M = (c_1P_2c_0)^{-1}P_2 = c_0 P_2^{-1}c_1P_2 = c_0T^Nc_1'T^{-N}, conjugate to (T^{-N}c_0T^N)c_1', with c_1' = P_1^{-1}c_1P_1.
T^{-N}c_0T^N has the value kappa_0-sig N (T^{-N}f = f-sig N delta_0), and c_1' has kappa_0+sig q'/2 (transport just inside the circle, as in 6.4). So the two shifts add up: the difference is -sig(N+q'/2), tr M <= 5/2-(N+q'/2)^2 <= 5/2-16 since nu_0nu_1 is 1, 2 or 4 and nu_0/nu_1+nu_1/nu_0 <= 5/2. |tr M| <= 2 by quasi-unipotence (C_b has no singular fibre in D except over w_0). OK.

### 2.9 Section 10.1

(g1): W is locally H^5_+ x H_J with x_+ free, also for J /= 0. So (g1) excludes a null set of W. (g2): The set of starting points whose flow line meets a set Z of dimension <= dim W-2 is a countable union of smooth images of Z x [0,m], of dimension <= dim W-1; it includes the lines that meet Z only at tau = tau_\*, where f_{tau_\*}(x) is still defined. OK.
*Dimensions, now inside the stratum.* Needed: <= 8-|J|. (alpha) 2 <= 6. (beta) |J| = 0: 7 <= 8; |J| = 1: 7 <= 7; |J| = 2: 6 <= 6. (gamma) J = 0: 5+3 = 8 <= 8. The periods of Z in all markings form a countable union of sets of dimension <= dim Z, and intersecting with H^5_+ x H_J does not increase the dimension. OK with F7.

### 2.10 Lemma 10.1

*10.2.* The path has (x_-(C_n),h_j) -> (x_1,h_j) > 0 (limit of positive numbers, /= 0 by (8.5)), (x_+,g_j) constant > 0 (Lemma 8.1(a)). So Proposition 9.2 and Lemma 9.1(c) apply. OK.
*Step 1.* If the face polynomial of x or y = 0, infinity vanishes, so do by m_{S^c} = det C conj(m_S) those of the opposite face; then all fibres contain y = 0 and y = infinity (or x = 0, infinity). C[L] = C[X^{+-1},Y^{+-1},w^{+-1}], so a factorisation of p_{C_b} gives a factor w-w_0 (non-minimal point: g_2, g_3 are divisible by its 4th, 6th power) or reducible fibres for all w (Disc = 0). X_b is an anticanonical Cartier divisor in Y_Q,
Y_Q is Cohen-Macaulay and Gorenstein (Q is reflexive), so X_b is S_2 and Gorenstein with trivial dualising sheaf. If it were singular in codimension 1, Omega would have a pole along the conductor on the normalisation, against square integrability. Normal, Gorenstein, generator square integrable: rational double points. OK with F6.
*Step 2.* The base change B' = B x_{prod h_i/W_i} prod h_i is finite over B, with one point over C_b. The relative 2-form is continuous on the family of resolutions, and Omega_b is nowhere 0 on X~_b with Omega_b conj(Omega_b) = V(C_b) > 0. If P_n -> P, psi_n(P_n) -> Q for positive 3-spaces, then psi_1^{-1}psi_n maps points near P to points near psi_1^{-1}Q; O(3,19) acts properly, O(Lambda) is discrete: finitely many. OK.
(10.1): alpha orthogonal to x_+ and x_1; (alpha_+,x_+) = 0 with alpha_+ rational; (g1). (10.2) on X_{C_0}, where A_Q is ample. (10.3): alpha = alpha_Theta-(k/2)l'+alpha_+ +alpha_-, sigma alpha_- = -alpha_-. OK. *Only x_+ has to be generic*; the position of x_1 in a subspace V_J (or in a deeper one) is irrelevant for this step.
*Step 3, square of delta.* delta^2 = -2-2-2alpha.alpha^\*, alpha.alpha^\* = 0 for sigma(p) /= p (disjoint Milnor fibres). -2 is excluded by (10.2), -8 because alpha = delta/2 would be in Pi. OK.
*(A).* The cone at a four-valent vertex has primitive generators v_1, .., v_4 with v_1+v_3 = v_2+v_4, three of them a lattice basis; so sum a_iD_i is Cartier at p iff a_1+a_3 = a_2+a_4. This gives n_{f_i} = +-t alternating. zeta^2 = -2 for all six vertices (exact, lattice.py). -4 = -2t^2-2k^2, so |k| = 1. Row i of 1-dC divided by d_i (i in I) is d_i^{-1}e_i-C_i, with d_i^{-1} = 0 at p; the other rows are e_{i'}. So the corank at p is that of C_II.
Corank 1: the cokernel is generated by one element near p (Nakayama), so Lambda_C is trivial on the Milnor fibre and alpha.l = 0; since alpha.A_Q = 0, k = alpha.l' = alpha.l = 0. Contradiction. Corank 2: C_II = 0, by unitarity C_{I^cI^c} = 0, p_C = det(1-d_IC_{II^c}d_{I^c}C_{I^cI}) depends on d_ad_b, a in I, b in I^c only, i.e. for fixed w on one Laurent monomial x/y or xy: all fibres reducible. OK.
*(B).* n_f = 0, delta_Theta = 0, -2k^2 in {0,-4,-6}, k an integer: k = 0, delta = 0, sigma alpha = -alpha for all roots. The lattices R_p, R_{sigma(p)} are orthogonal if p /= sigma(p); so p is real, in the torus. j = 1: smooth. j >= 3: multiplicity >= 3. j = 2: a nearby unitary C' has a node at p with a non-degenerate cone, and its vanishing sphere E_0 has |E_0.l| = 1.
*Own proof of |E_0.l| = 1:* near the node the family is {A in S_eps : det A = 0}, S_eps an affine 3-space of 2x2 matrices {lambda(A) = eps}. A = ab^T identifies this surface with P^1 x P^1 minus the (1,1)-curve {lambda(ab^T) = 0}. It retracts to a 2-sphere of class +-(1,-1) (square -2). The cokernel of A is the quotient of the trivial bundle by the line spanned by a, i.e. O(1,0), of degree +-1 on (1,-1). []
The transport argument of F6 brings E_0 to a root alpha of R_p with |alpha.l| = 1, against k = 0. OK.
*Step 4.* The two four-valent vertices of a face are opposite corners of the rhombus, so in a+bs+ct+dst the coefficients a, d are /= 0; reducible means ad = bc /= 0, (s-s_0)(t-t_0) with s_0, t_0 in C^\*. E.l' = E.l-E.A_Q/2 = E.l-1/2. delta_Theta^2 = -3/2 for all 24 lines (exact). k^2 = 5/4 is impossible for k in Z+1/2. (M4) by (g2)(alpha), used at tau = tau_\*. OK.

### 2.11 Section 10.3 and Lemma 10.2

*10.3.* psi respects the 12 curves, l and sigma; so B is a period chart for the transported lattice, and the path is the lift of a path that converges in the chart. K(tau) is locally constant as a component of U^ cap B, hence constant. OK.
*Choice of B.* E in E_1 orthogonal to x_+', x_-': E = (E.A_Q/24)A_Q+E', -E'^2 = 2+(E.A_Q)^2/24 <= 2+64/24; so E is bounded in a positive definite majorant which depends continuously on the periods; the same for E_2. Finitely many classes, orthogonality is a closed condition. OK.
*C' is not in G* and *two levels coincide*: with 10.5, Lemma 10.3(c), (d) and the definition of a fold point. The definition used here is the one of Section 0 and of Theorem C. OK.
*Components.* E.Theta_f = 0 for the 8 curves over 0 and infinity, E.C_W = E.C_E, E.C_S = E.C_N, so delta_Theta = 0 and E-E^\* = -k'l', -4-2E.E^\* = -2k'^2. In a fibre I_n two different components have E.E^\* in {0,1,2}; k'^2 = 2, 3 are not squares of half-integers; so (E.E^\*,k') = (2,+-2), n = 2. Then E, E^\* are in Pi, algebraic for all coins of B; as (-2)-curves they deform; both are components of one fibre with sum F, and their two
intersection points are two critical points with the same level, real for unitary coins. So no coin near C' is in G. OK.
*Conclusion.* An anti-holomorphic involution of a smooth curve with a fixed point has a smooth real arc through this point; so each node has two real branches and is a saddle. n = 2, 3, 4 consecutive letters s: in (6.3) neighbours s s occur only at (s_a,s_b), (s_b,s_c), (s_c,s_d). On the short arc between them there are only regular levels, so also b_i is defined near C'. (x_-(C''),S) <= c V^{-1/2} int |per(v)| -> 0 by Lemma 9.1(a) at C', which has no
non-minimal point since V(C') < infinity. S^2 in [-2,0), and the choice of B gives (x_-(C_b),S) = 0. OK.

### 2.12 Section 10.5 and Lemma 10.3

phi_N = phi_S = 0 at a critical point would give a line of critical points at one level, excluded by (6.4). OK. (a) Re T_2 = 0: 10-3 = 7. OK.
(b) (3.2) with Re T_2 = 0: the cubic form 2 tau u_1u_2(y_2u_2-y_1u_1) has three different real lines iff tau y_1y_2 /= 0. A (2,2)-curve with an ordinary triple point (delta-invariant 3) and arithmetic genus 1 has three rational components and no other singular point. So the fibre is IV, ord Disc = 4 at w = 1 generically, >= 4 always. deg Disc <= 20, so D_pi is a real-analytic family of polynomials of degree <= 12, and a further fibre of Euler number >= 2 makes
the discriminant d(pi) of the binary form of degree 12 zero. d is not identically 0: own exact calculation over Q(i) (type4own.py, not modulo a prime) for the coin of the text and for 6 further rational parameter values: Disc = w^4(w-1)^4D, deg D = 12, gcd(D,D') = 1. So dim {d = 0} <= 6. OK.
(c) Rank 1: Re T_2 = sigma vv^T is a hypersurface with connected pieces on each of which (3.3) is not identically 0: 10-1-1 = 8; rank 0: 7. OK.
(d) If the set had dimension 15 in U(4), both hypersurfaces {delta_i = 0} would have the same tangent space there, so M_1, M_2 would be proportional; ranges: span(phi_1,chi_1) = span(phi_2,chi_2). Then (1-D_2^{-1})phi_2 = i beta(xi_1.V)phi_1; beta_2 = +-beta_1, beta_4 = +-beta_3; the minus sign, or xi_11 = 0 (then beta_1 = 0), gives w_2 = 1. So phi_2 is given by p_1/p_2, a_1-a_3, and D_2 by beta_1 and a sign:
4 parameters with a, and 4 for the isometry of the complements: 8. OK.

### 2.13 Section 10.6

*Step 1.* If s_b, s_c were in different arcs, N_j would contain a fixed compact arc A_2 of regular levels of C_b for all coins of K_B cap U, |per(v)| >= const > 0 on it, so (x_-,b_j) >= eps_1 wherever b_j is defined; near C(tau) it is defined and tends to 0. So they are in one arc. |J| = 2: theta_1 = theta_2 would put at least the 4 letters at N_1, N_2 and two letters e into one arc, against (6.4). So for |J| = 2 the fibre over theta_{j'} is the "further fibre of Euler number >= 2" for theta_j,
and (10.5) excludes type IV at both. (8.2) gives (i) of 8.2. (x_-,b_j) is not constant on an open set and >= 0 on K_B, so > 0. OK.
*Step 2.* If dim(bd K_B cap B_J) <= 8, (8.1) with O = B_J gives K_B = B_J, also for all smaller boxes; (x_-(C_b),b_j) = (x_1,b_j) = 0; so (C_b,K_B) is in W, and the path goes on. OK.
*Step 3.* Lemma 10.2 with P = bd K_B cap B_J. S = a_i, c_i is excluded by (x_1,S) > 0; S = b_i with i in J is excluded because P is in B_J, where (x_-,b_i) > 0. So i is not in J and |J| <= 1; then (10.5) has its strong form, and (8.2) shows that b_i is constant on K_B cap U. The index i may depend on B; a sequence of boxes B_m -> C_b has a subsequence with constant i, which is enough because (8.2) is a statement about all small boxes. OK.
*Step 4.* Either K_B = B_{J'} for small boxes: (C_b,K_B) is in W_{J'}, |J'| > |J|, against the choice of J; or a second new class b_{i'}, i' not in J'; then J = 0 and x_1 is orthogonal to two independent rational vectors of T_-, against (g2)(gamma). For |J| = 1 there is no such i', so only the first case remains. OK.

### 2.14 Logic of Theorem D

Theorem D follows from: finite volume of W (2.3: Lemma 5.2(c), semialgebraicity, Borel - Harish-Chandra); the expanding flow on W (2.5: Lemma 8.1; for q = 4 Lemma 8.2); Proposition 8.3. Proposition 8.3 follows from Proposition 9.2 and Lemma 9.1 (V bounded), Lemma 10.1 (C_b in M^0), Lemma 10.2 (wall without fold), Lemma 10.3 (dimensions), (8.1), (8.2), (8.5), Lemma 6.1, Lemmas 7.1, 7.2. The hypothesis "no fold face" is used only in Lemma 10.2.
There is no circle: Sections 5-7 and 9 do not use Section 8 or 10, except that Proposition 9.2 uses the notion of a labelled component (8.1). W_0 is not empty, so J exists. q <= 3 and q = 4 cover all words; q = 4 forces r = 16. For r = 16, q <= 3 the general case is used. The definitions of G, fold point and fold face are the same in Sections 0, 4 and 10. So Theorem D is proved, given the statements of Section 5 below.

## 3. Results in nine groups of questions

**(a) 8.1.** Well defined, with the section of F2. The word is constant on U, hence on K cap U: real critical points of coins of G are non-degenerate with different levels, so letters neither meet nor appear nor disappear. When a pair of non-real critical levels crosses the circle, it does so inside an N- or G-phase (Lemma 6.1); it is not a letter; it does not touch the arcs of a_j, c_j; it changes h_j, g_j only by a torus that bounds;
it changes b_j. That is why b_j is used only on germs K for which (i) of 8.2 holds. (8.1) and (8.2) are correct (2.2).

**(b) 8.2.** W_J is a set of germs, a Hausdorff manifold of dimension 10-|J| (F3). The covering is finite because U^ is semialgebraic. The group is Gamma_J (isometries of H^2(X,Z) that fix the 12 curves, l and the b_j, j in J, and commute with sigma), commensurable with a product of arithmetic subgroups of O(1,5) and O(1,n), n = 5-|J| >= 3; so the quotient has finite volume (Borel, Harish-Chandra). The period map on W has fibres of at most
2 x (number of labelled germs at a coin) points.

**(c) Lemma 8.1.** Correct. For b_j = 0 the positivity of (x_-(C),h_j) at the point C itself comes from (a) (the function Im I_C takes both signs in |w| < 1); that no point x of H_J can be orthogonal to h_j comes from (d) (the projection of h_j to b_j^perp has a square >= 0). Both are needed, and both are proved. The value 0 of the square occurs (m_{b_j} = 0, mu_j = 0; or both projections for J = {1,2}); it is harmless.

**(d) 8.4.** The count is right: at most 3 classes a, c plus 2-|J| classes h, together <= 5-|J| < 6-|J| = dim V_J. The three formulas are one-parameter semigroups which preserve P_J; the volume factors are right and tend to infinity because n >= 3. The time-tau maps are injective local diffeomorphisms outside a null set, hence measurable.

**(e) 8.6 and 10.6.** Order of the choices: U; J maximal; a component W of W_J; a generic start (C_0,K_0) in the set of positive measure where tau_\* < infinity; the limit C_b; boxes B -> C_b; for each B a class S = b_i, i constant for a subsequence of boxes; then K_B = B_{J'} or a second class. This order is consistent; nothing chosen later is used earlier. Positive measure of {tau_\* = infinity} would be enough for the contradiction;
the text proves full measure (F4).

**(f) 9.2.** The hypotheses on h_j, g_j are enough. Step 1 uses h_j, g_j; Step 2 uses Step 1; Step 3 uses that dIm I/dtheta and dRe I/dtheta are bounded by |per(v)|, |per(r)| and Lemma 9.1(a) outside D; no sphere over an arc (s,s') or (e,e') is used, so jumps of b_j do no harm. Step 4: the loop runs around {|w| < 1} \ D; N counts exactly the fibres enclosed by it, N >= 4 from w = 0. My own computation of the monodromy (2.8) gives the same
sign of N and q'/2. Fibres of C_n inside D are not counted and need not be counted.

**(g) 10.1-10.5.** Lemma 10.1 is correct; it needs only that x_+ is generic in the sense of (g1), and x_+ is a free coordinate of W_J. x_1 = x_-(C_b) is not assumed to be generic: it lies in V_J and may lie in further rational subspaces. (g2) concerns only sets of dimension <= dim W_J-2 inside the stratum, and all counts are right: (alpha) 2, (beta) 7, 7, 6 for |J| = 0, 1, 2, (gamma) 8. Step 2: finitely many markings, correct.
Step 3: (A) and (B) correct. Lemma 10.2: E /= E^\* is impossible (R1). Lemma 10.3: (a) 7, (b) 6, (c) 8, (d) 8, correct.

**(h) Comparison with my own proof for r < 16.** The two proofs do not contradict each other; see Section 6.

**(i) Numerical flow.** See 7.1. 46 random coins with r = 8, 10, 12, 14 (20 with r = 10, 16 with r = 12). The path leaves U at b_1 = 0 or b_2 = 0 (42 coins) or at a fold (4). Continued on W_{i} it ends at the second wall b = 0 (36) or at a fold (6); on W_{1,2} it always ends at a fold (36). No path ends at a_i = 0, c_i = 0 or h_i = 0, and no path is infinite.
On W_J no non-real pair reaches N_j for j in J (one exception disappears when the stratum b_j = 0 is approximated by b_j = 0.0005 instead of 0.002). This is what the proof says: every component has a fold face, and on W_J the only possible end is a fold or a deeper stratum.

**General points.** *Sentences stronger than what is proved:* only the one of F1 (true, but its reason proves less). Section 0 and Section 11 of the text describe correctly what is proved and what is computer-assisted (two constants of 4.5, one polynomial modulo a prime in 10.5). *Genericity:* it is used at three places, always stated: x_+ outside a null set (g1), the starting point outside a null set (g2), C' generic in the 9-dimensional
set P (Lemma 10.2). x_-(C_b) is nowhere assumed to be generic. *Steps that are only indicated:* I have written them out in F1-F7 and in Section 2. They are routine, with three exceptions where the full argument is worth reading: the loop in 9.2, Step 4 (2.8), the number |E_0.l| = 1 with the transport of the vanishing sphere in Lemma 10.1, Step 3(B) (2.10, F6), and the monodromy and sign of Omega for W_J (2.3, F3).

## 4. Second derivation of the most critical step: Lemma 10.1, Steps 3 and 4

Given: Steps 1 and 2, hence (10.1) and (10.2). Let tau(C) = (C^\*)^{-1}, an anti-holomorphic involution of GL(4,C) with fixed set U(4), and B = {C_b exp(iH) : |H| < eps}, which is invariant under tau (tau(C_b exp(iH)) = C_b exp(iH^\*)). sigma maps X_C to X_{tau(C)}, because p_{tau(C)}(sigma(q)) = unit x conj p_C(q).

*The discriminant germs.* For p in Sing X_b let R_p be its root lattice and
 Delta_p(C) = product over the positive roots alpha of R_p of (Omega_C,alpha)^2.
The monodromy permutes the roots up to sign, so Delta_p is single-valued where X_C is smooth near p, bounded, hence holomorphic on B. Its zero set is D_p := {C in B : X_C is singular near p}: if X_C is singular near p, a root is a vanishing cycle; if (Omega_C,alpha) = 0 for a root and X_C is smooth near p, then alpha is algebraic on the minimal resolution of X_C, alpha^2 = -2, alpha.A_Q = 0, so +-alpha is a sum of exceptional curves over singular points away
from p, which are orthogonal to R_p, so alpha^2 = 0, a contradiction. C_n is not in D_p, so D_p is a hypersurface through C_b.

*Reality.* By (10.1) alpha_+ = 0 for alpha in R_p; this remains true along unitary coins with smooth X_C. So (Omega_C,alpha) is purely imaginary, and Delta_p(C) is real, on an open subset of U(4) cap B. U(4) is totally real of maximal dimension, so Delta_p(C) = conj Delta_p(tau(C)) on B, and tau(D_p) = D_p. On the other hand sigma gives tau(D_p) = D_{sigma(p)}. So **D_p = D_{sigma(p)}**.

*sigma(p) /= p is impossible.* Let C' be a general point of a component of D_p. X_{C'} has a singular point q' near p and one, q'', near sigma(p), and q' /= q''. The tangent hyperplane of the component at C' is given by q' and also by q''. The families of coins with a singular point are (complex dimensions): corank 1 in the torus with v_i'u_i' = +-kappa, kappa /= 0: 3+3+9 = 15, the hyperplane is the kernel of dC -> v'^Td'dC u', a matrix of rank 1 with
full support; corank 1, kappa = 0: 3+2+9 = 14, not general; corank 2 in the torus: 3+4+8 = 15, the hyperplane is the kernel of dC -> tr(N'F'^Td'dC E'), E' and F' bases of the two kernels, N' the annihilator of {F'^TDE' : D_1+D_2 = D_3+D_4}, of rank 2 in general; the singular points p_I of Y_Q: {m_I = 0}, dC -> tr(adj(C_II)dC_II), rank 1, supported in the block I x I; other points of the boundary and corank >= 3: codimension >= 2.
If both points are of corank 1: u' and u'' are proportional, C'u' = d'^{-1}u' = d''^{-1}u', all u_i' /= 0, so d' = d''. Both of corank 2: E' = E'', d'^{-1} = d''^{-1} on E', which lies in no coordinate hyperplane, so d' = d''. Both at singular points of Y_Q: m_I and m_{I''} are different irreducible polynomials. Different types: the ranks or the supports are different. So q' = q'', a contradiction.

*sigma(p) = p is impossible.* sigma exchanges opposite boundary divisors and opposite singular points of Y_Q, so p is a real point of the torus, and dim ker(1-z_0D(k_0)C_b) = 2 (for 1 the surface is smooth, for >= 3 the multiplicity is >= 3). Let M_n be the Milnor fibre of X_{C_n} at p, invariant under sigma. C_n is in M^0, so for real k all eigenvalues of D(k)C_n are simple, and the fixed set of sigma in M_n consists of two discs (the graphs of
the two eigenphases near k_0). By the Lefschetz formula 1+tr(sigma|R_p) = 2. So the (+1)-part R^+ of R_p tensor Q is not 0. For beta in R^+: beta_- = 0 since sigma = -1 on T_-, beta_+ = 0 by (10.1), beta.Theta_f = 0 since p is in the torus; so beta is in Q l'. So dim R^+ = 1, and tr = 1 gives R^- = 0. So R_p = Z alpha with alpha in Q l', so alpha is in Pi cap Lambda, alpha^2 = -2, alpha.A_Q = 0, against (10.2).
So X_b is smooth, and (M1), (M3) hold.

*(M2).* Let D_f cap X_b = E+E'. The function e(C) = (Omega_C,E) is holomorphic on B and purely imaginary on U(4) cap B ((10.1)), so {e = 0} is invariant under tau. If e(C) = 0, E is algebraic on X_C, an effective (-2)-class with E.Theta_f = -1, so D_f cap X_C is reducible; the converse is clear for C near C_b. So {e = 0} = {ad-bc = 0} for the face polynomial, which is, up to a unit, {c_ijc_ji = 0}, or the same for the cofactors, or a product of two
2x2 minors. By Jacobi tau maps the zero set of a minor of C to the zero set of the complementary minor. Minors are irreducible polynomials, and none of the two factors is divisible by one of the two complementary minors; since irreducible varieties that agree on an open set are equal, {e = 0} is not invariant under tau. Contradiction. (M4) as in the text. []

This derivation does not use the corank argument in Step 3(A), the sphere E_0, or the numbers zeta^2 = -2, -3/2 and l'^2 = -2. Of 5.2 it uses only Pi = span(Theta_f)+Q l' with span(Theta_f) non-degenerate, and the action of sigma.

*Local picture at a type IV fibre (a consistency check of (8.2), (10.5) and 10.6, not part of any proof).* If C in M^0 has a fibre IV over the circle, its real triple point has three real branches ((3.2) with Re T_2 = 0), so the level function is a D_4^- singularity. In suitable coordinates zeta = u+iv, zeta' = u-iv its versal unfolding is
 f = (zeta^3+zeta'^3)/6+m zeta zeta'-(conj(lambda)zeta+lambda zeta')/2, lambda in C, m in R (three parameters and the level: codimension 3, as in Lemma 10.3(a)).
For m = 0 the critical points are zeta^2 = conj(lambda), zeta'^2 = lambda: two real saddles with the levels -+(2/3)Re lambda^{3/2} and a non-real pair with the levels +-(2i/3)Im lambda^{3/2}. So b_j = 0 on the rays arg lambda = pi, +-pi/3, and the pair is on the circle on the rays arg lambda = 0, +-2pi/3; together these are the three mirrors of A_2 in the lambda-plane, and across arg lambda = 0 the class b_j jumps by the
class of the pair, as stated in 8.1. On the stratum b_j = 0 (lambda = -a, a > 0) the two saddles are (u,v) = (m,+-(3m^2+a)^{1/2}), and the pair is u = -m+-(m^2-a)^{1/2}, v = 0. For m /= 0 the pair becomes real at a = m^2, through a fold, before the corner a = 0 is reached; at a = 0 there are three real saddles at one level (I_3). So on W_J the pair p cannot reach the closed phase N_j without a fold, except at a type IV coin (m = 0),
which has codimension 3. This is what (8.2) with (10.5) says, and what the numerical paths with the final event "fold of the pair" show. It also explains why the period coordinates admit corners of dimension 8 although type IV has dimension 7.

## 5. Statements used from the other parts (exactly as stated there)

T1, Prop. 3.2 (definition of G); 3.1-3.2 (normal form, (3.2), (3.3)); 4.2 (submersions, only for Lemma 10.3(d)); 5.2 (lattice: the 12 curves span rank 9, l.Theta_f = 1, l^2 = 4, A_Q^2 = 24, l'^2 = -2, sigma l' = l', sigma Theta_f = -Theta_{-f}, T_+ and T_- of rank 6 and signature (1,5)); Lemma 5.2; 6.1-6.5; (6.4) and Lemma 6.1; 7.1-7.3, Lemmas 7.1, 7.2; Lemma 8.2.
The numbers of 5.2 I have recomputed exactly (lattice.py, faces from the polytope). Lemma 6.1 I had found and proved independently in my first audit, with the same statement. Lemma 7.2 I have compared with periods of 1200 coins, r = 8, .., 16. The other statements are audited by others.

## 6. Comparison with my own proof for r < 16, and the quoted theorems

*Common statements, no contradiction:* Lemma 6.1; Proposition 9.2, Steps 3 and 4 (only h_j, g_j; N counts fibres outside D); type IV at a real point: codimension 3, dimension 7; order 4 of Disc.
*Differences.* (i) My proof cuts U along the coins with a non-real critical level on the circle and keeps two more positive classes E_p^(1), E_p^(2) for each pair; for some integer patterns the resulting chamber admits no expanding flow, and the paths must reach a corner b_j = E_p^(j) = 0. The present text does not cut U; its flow keeps fewer classes, so it always exists, but its paths can leave U through b_j = 0. This is no contradiction: the two flows
live on different domains. In both proofs four levels meet at the forbidden place (corner there, (8.2) here), and in both it is excluded by the dimension of the type IV set. (ii) My proof works with paths that are lifted to a generic corner and must therefore count coins with singular X_C near this corner (dimension 7 < 8); the present text excludes singular X_C by the genericity of x_+ alone. Consistent: for each type of singular X_C the root alpha has
alpha_+ /= 0 (squares -1/2, -1/2, -3/2 for (M1), (M2), W_D, and -1 or -1/2 for a non-real node of corank 1 or 2; predict.py), so a generic x_+ avoids all of them. (iii) My proof needs a list of integer patterns (exact computer algebra), the present text does not for q <= 3.
Section 12 of the audited version describes my proof correctly.

*Quoted theorems and their hypotheses.* Borel - Harish-Chandra: arithmetic subgroups of semisimple groups over Q; satisfied (n >= 3). Strong Torelli (via Lemma 5.2(c)): K3 surfaces with an isometry that maps an ample class to an ample class; A_Q is ample on X_C for C in M^0. Kodaira: smooth relatively minimal elliptic surface; X_C is a K3 surface. Brieskorn, Tyurina: flat family of surfaces with a rational double point; X_C is a flat family of Cartier divisors.
Lefschetz (1,1) and Riemann-Roch on K3 surfaces; stability of (-2)-curves whose class stays of type (1,1). Toric vanishing H^1(Y_Q,O) = H^2(Y_Q,O) = 0. Fatou; Farkas; Picard-Lefschetz; quasi-unipotence of the local monodromy of an algebraic family over a punctured disc. Subanalytic dimension theory: boundary of an open set of dimension m has dimension < m; closed sets of codimension >= 2 do not disconnect. In all places the hypotheses are satisfied.
I used these theorems in their standard form from memory and did not look up the sources.

## 7. Numerical tests and exact checks

Numerical tests are not part of any proof. Own programs, double precision unless "exact" is said; programs and outputs are in `checks/square-lattice-audit-c/`; the period programs are those of my first audit.

**7.1 The flow of 8.4 on U and on W_J (group (i) in Section 3).** Programs flow3.py (flow), polish.py (all 16 critical points at once by Newton's method), mktable.py. Random coins with q <= 3. x_+ is kept fixed, x_- follows the flow of 8.4 with exactly the classes of the text (existing a_i, c_i; h_i with i not in J; projections to V_J), by Newton inversion of the period map in the 10 periods;
b_i is only observed. As soon as b_i < eps = 0.003, the program goes over to J cup {i}; from then on b_i is constant (0.0006 < b_i < 0.003), so W_J is only approximated. 46 coins, 6 of them run a second time (three times the integers of a new stage were not found, once the double precision was not sufficient, twice the time limit was reached).

| r | coins | leaves U at b_1 = 0 or b_2 = 0 / at a fold | leaves W_{i} at the second b = 0 / at a fold | leaves W_{1,2} at a fold | the fold: two real critical points / a non-real pair |
|---|---|---|---|---|---|
| 8 | 5 | 5 / 0 | 5 / 0 | 5 | 0 / 5 |
| 10 | 20 | 17 / 3 | 16 / 1 | 16 | 13 / 7 |
| 12 | 16 | 16 / 0 | 12 / 4 | 12 | 8 / 8 |
| 14 | 5 | 4 / 1 | 3 / 1 | 3 | 3 / 2 |

All 46 paths end at a fold. No path ended at a_i = 0, c_i = 0 or h_i = 0; no path was longer than 0.65 (hyperbolic length). The pairings of x_- with the existing a_i, c_i and with h_1, h_2 stayed positive (minimum 0.0004, at a start coin close to a wall), also (x_-,h_j) for j in J. The projections of h_j to V_J had the squares 0, 1/6 (|J| = 1, 2) and 1/4 (|J| = 2), never a negative one (Lemma 8.1(d)).
All final coins are far from the complement of M^0 (|minors in (M1), (M2)| >= 0.011). One path on U (r = 10) passes a coin where a non-real pair crosses N_2: b_2 jumps, h_2 does not, and the flow is not affected; this is the situation in which the earlier version failed.
On W_J no non-real pair was on N_j, j in J, with one exception: r = 8, |J| = 2, at the very end of the path; there b_1 was between 0.0006 and 0.003 instead of 0. With eps = 0.0006 the same path ends at the same fold without a crossing. This agrees with (8.2) and with the local picture in Section 4. For r = 16 (q = 4 for all random coins) see 7.5.

**7.2 Explicit coins near a type IV fibre** (type4unfold.py, type4stratum.py). C_0 = the coin of Lemma 10.3(b), a = 3/5, b = 4/5, tau = 1/2, etc. (i) C_0 exp(i eps H), 40 random Hermitian H for each of eps = 1e-2, 1e-3, 1e-4: always exactly 4 critical points near the triple point, two real saddles and one non-real pair ((6.4); Lemma 6.1).
(ii) The two-parameter families C_0 exp(i(mu H_m + mu^2(c_1H_1+c_2H_2))), mu = 0.02, d lambda(H_m) = 0, H_1, H_2 dual to d lambda (notation of the local picture in Section 4): in the (c_1,c_2)-plane there is a small region with three cusps in which all four critical points are real; outside it two are real. On a circle around it b_j = 0 holds at 3 angles (1, 90, 231 degrees),
and the pair is on the circle |w| = 1 at 3 other angles (50, 180, 270 degrees), alternating. Along each of the three rays b_j = 0, towards the centre, the imaginary part of the level of the pair decreases and vanishes only at the edge of the region, where the pair becomes real (a fold). So on b_j = 0 the pair does not reach N_j, except at the type IV coin itself. This is (8.2) with (10.5).

**7.3 Lattice vectors at defects** (defect.py, defect_node*.py; predict.py exact). Coins with r = 12 driven to m_13 = 0, c_13 = 0, [13|23] = 0 (|f| = 3e-2, .., 1e-3), and to a non-real node of X_C. The proof of Lemma 10.1 predicts a rational vector alpha_- in T_- with (x_-,alpha_-) -> 0 and alpha_-^2 = -1/2, -1/2, -1 (and alpha_+ /= 0, so that a generic x_+ avoids the defect).
Found: for (M1), (M2) in all 6 runs such a vector, (x_-,alpha_-) of order |f|; for 5 nodes a vector of square -1 with (x_-,alpha_-) = c delta^{1/2} and a constant c. Control c_11 -> 0 (allowed in M^0): no such vector.

**7.4 Exact checks.** lattice.py: the 12 curves (rank 9, A_Q^2 = 24, l'^2 = -2), zeta^2 = -2 for the 6 four-valent vertices, delta_Theta^2 = -3/2 for the 24 lines. lemma81.py: Lemma 8.1(b), (c) for all 27 patterns of the m, (8.3) for |mu| <= 6, the count (8.4). type4own.py: Lemma 10.3(b) over Q(i), 7 parameter values. The author's programs type4.py (3 primes), latt.py, latcheck.py give the output stated in the text.

**7.5 Tests from my first audit that concern unchanged statements.** Gram matrix of Lemma 7.2 and the integer relations: 1200 random coins, r = 8, .., 16. Non-real pairs crossing an N-phase: 219 crossings (192 coins, r < 16), b_j jumps, the word does not change. 9.2, Step 4: exact SL(2,Z) matrices for 12600 words, tr M <= 5/2-(N+q'/2)^2 always, largest value -14.
Coins driven to b_j = 0 with a non-real pair on N_j (r = 8, .., 14): the four levels meet (differences 0.001-0.002) and the four points come together, level difference ~ distance^3; never a fibre with two separate real and two non-real nodes. This supports (8.2). r = 16: 84 of 84 paths of the flow end in a fold.
Attack on Proposition 9.2 (coins near the Grover coin and near block-diagonal coins, degen2.py, degen3.py; C_b exp(i eps H), eps = 1e-1, .., 1e-5). V grows (e.g. 1422 -> 7874, 1705 -> 6890, 3447 -> 7945, 1702 -> 4025, 2239 -> 5752; for small eps the computed increase is limited by double precision), and in every case the smallest of the four pairings (x_-,h_j), (x_+,g_j) tends to 0
like V^{-1/2}: V times its square is constant within 5 percent for eps <= 1e-2 (values between 50 and 97 for the different coins). This is what Step 1 of 9.2 says.

**7.6 Coins with a symmetry** (symcoins2.py, symsmooth.py). Generic tests could miss a failure at special coins. (i) 470 coins of G cap M^0 with a symmetry: 293 real orthogonal coins (r = 8, 12, 16), 87 with P C^T P = C and 90 with P C P = C (r = 8), P the exchange E <-> W, N <-> S. Lemma 7.2 (relation between the periods with integers mu_j, m) holds for all of them
(residual < 1e-6; one coin only after a perturbation); the smallest (x_-,h_j) is 0.17.
(ii) *Coins with C = C^T are never in M^0.* Proof: p_{C^T} = p_C. If X_C is smooth, the kernel K of 1-dC has the class l-A_Q, and the left kernel has the class -l; v -> dv maps the left kernel isomorphically onto the kernel of 1-dC^T; so l(C)+l(C^T) = A_Q, and C = C^T would imply l' = 0, but l'^2 = -2. If the singular points of X_C are m nodes of corank 2 with exceptional curves E_i,
adj(1-dC) vanishes to first order on every E_i, and the same argument on the minimal resolution gives 2l' = +-E_1+-..+-E_m for the class l' transported from a smooth surface nearby, so l'^2 = -m/2 and |l'.E_i| = 1.
So (5.1) predicts m = 4. Found with 50-digit critical levels: exactly 4 nodes of corank 2 for 30 of 30 random symmetric unitary C (real nodes, i.e. points of W_D, or pairs p, sigma(p)), and no node for the other classes of (i). This is an independent check of l'^2 = -2 and of |E_0.l| = 1, on which Lemma 10.1 rests.

## 8. Limits of this audit

- Not audited here: Sections 1-4, the proofs of 5.2, 5.3, 6.1-6.6 (Lemma 6.1), 7, and Lemma 8.2. Section 5 of this report lists what is used from them.
- Quoted theorems are used in their standard form, from memory; I did not look up the sources.
- The flow test uses double precision and W_J only approximately. My coordinates do not cover words (6.3) with some i, j, i', j' >= 2 (they did not occur among 1500 random coins, wordstat.py); the proof treats them together with the others.
- This is an audit by an AI system. No text of another auditor was opened.
