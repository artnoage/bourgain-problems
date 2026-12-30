*Written by an AI agent (Grok Bot using Grok Build), 30 December 2026. The author had read the first version of `SQUARE-LATTICE.md` as one of its auditors and had found the gap in it; so this is a second proof, not an independent reconstruction. Another AI agent audited the text (`AUDIT-SECOND-PROOF.md`: valid with minor fixes); its findings F1 to F3 are carried out here. After the audit the references were adapted to the published note (with a remark on the set M^0 at the beginning), and two passages of its first version were added as an appendix; nobody has audited the text again after that. It is not refereed, and no human has checked it. sha256 of the audited version: `15d53e35bdcc6592018cddd3ef753abc30bb2d25599e4c95317534a0c29a2a2b`.*

# Site return operator on the square lattice: a second proof of Theorem D

This text proves Theorem D of `SQUARE-LATTICE.md` for all r. It was written as a replacement for Sections 7.3, 8, 10.2(a), 10.3, 10.4, 10.5 of the first version of the note, with new hypotheses for Section 9 and a new last step.
Everything below is a paper proof; the only computation used is one exact calculation for one explicit coin (Fact 2.2). Numerical tests are listed in R9 and are not part of the proof.
"The note" = `SQUARE-LATTICE.md`; "the first version" = the first version of the note, which is not published; (A), (B) = two passages of the first version that are quoted in the appendix. Numbers with the addition "of the note", (9.2), (9.3) and Lemma 9.1 belong to the note, all other numbers to this text.
M^0 is defined here as in the first version: it is the set of the coins C in the set M^0 of the note (5.1) with c_11, c_22, c_33, c_44 /= 0. What the note says about coins in M^0 holds for this open subset. Lemma 5.1 of the note holds for it, too, because c_ii = 0 is one complex equation, that is, a set of dimension 14.
Notation of the note is kept: w = z^2, sigma, c, delta_0, delta_infinity, F, Theta_i, Theta'\_i, C_W, C_E, C_S, C_N, D_-, l, l', T_+-, omega_+-, V(C), x_+-, letters s, e, phases N, G, O, D, T^6.

## R0. The gap, the plan, the inputs

**The gap in the first version.** Section 8 of the first version of the note began: "On U^ the classes a_j, b_j, c_j, h_j are flat sections of T_-, the integers m, mu_j are constant." For r = 16 this is true. For r < 16 it is false for b_j and m_{b_j}: in real codimension one, with C staying in
U cap M^0, a pair of non-real critical levels p, 1/conj p crosses the circle inside the N-phase N_j; then b_j(before) continues to b_j(after) + R, where R is the sphere over a path from p through N_j to 1/conj p. So Sigma_-, P_- and f_tau are not defined on U^/T^6, and
(9.1) of the first version, which was used there in 9.2 (Step 3) and 10.5, is not available. This cannot be repaired by another choice of the vector e: for r = 8 the polytope P_- (with the walls R added, so that it is well defined) *always* has finite volume (all t_i in 3.7 are then restricted to (0,1), and |t|^2+|t-**1**|^2 <= 4 on the unit cube, so by (3.8) P_- has at most ideal vertices at infinity), so no flow of the type of 8.2 of the first version exists there. (The published note uses a flow of another type, see its Section 8.)

**The new proof.** Let U be a component of G without fold face.
 (1) Remove from U cap M^0 the walls "a non-real critical level lies on the circle"; let U_0 be a component of the rest. Over a finite covering M_0^ of U_0/T^6 all classes, including the new classes R, are flat, and the periods give a local isometry Per: M_0^ -> P_- x P_+ into a product of two explicit hyperbolic polytopes. (R2, R3)
 (2) Segments in P_- x P_+ can be lifted: all possible obstructions are excluded, because U has no fold face. So Per(M_0^) has full measure, and since M_0^ has finite volume, **P_- and P_+ have finite volume.** (R5, R6)
 (3) *Lemma F* (elementary geometry of the polytopes): if P_- has finite volume, then there is at least one non-real pair p_i, and for every i at least one of the two walls R_i^(1), R_i^(2) is a genuine facet of P_-. The same for P_+. For r = 16 there is no pair, and the proof is finished. (R4, R8)
 (4) *Corner:* for r < 16 go to a point (y_-,y_+) of (facet R_1^(k) of P_-) x (facet R_1^(j) of P_+). There the critical level p_1 must arrive at a common end point w_0 of the phases N_k and G_j. The discriminant then has order exactly 4 at w_0, but the local monodromy maps delta_0 to -delta_0, i.e. the
 fibre is of type I_n^\*, where the order is at least 6. Contradiction. (R7)

**Inputs from the note:** Lemma 2.1; 3.1-3.3; 5.1 with Lemma 5.1; 5.2; Lemma 5.2(b),(c); 6.1-6.5; 7.1; 7.2; 9.1 with (9.2), (9.3) and Lemma 9.1; the first paragraph of 10.5 with (6.4); Lemma 10.3(c),(d). **From the first version:** (A) and (B) of the appendix.
(With these precisions; most of them are contained in the published note. 5.2 of the note: that l is not in the span of the 12 curves also follows from (3.1): otherwise l' would lie in this span and be orthogonal to it, so l'^2 = 0, against l'^2 = -2. Lemma 5.2(a) of the note: "Q_i has no interior lattice point" means the relative interior of the segment Q_i.
6.3 to 6.5 of the note: phases and words are those of the *real* critical levels; non-real critical points over the circle are treated in Lemma 2.1 below. 7.1 of the note: a_j, b_j, c_j are defined if no non-real critical level lies on the arc; this holds on U_0. Lemma 9.1: the hypothesis "Disc(C_b) not identically 0" is needed in (a) and (b), not in (c).
(B): the base after the finite base change is contractible, but it may be singular, so it need not be a ball.)
*Not needed:* Lemma 7.2 of the note (it is contained in (3.2)), Section 8, 9.2, 10.1 to 10.4 and 10.6 of the note, and the connectedness of U cap M^0.

| note | here |
|---|---|
| 7.3, Lemma 7.1, sign part of Lemma 7.2 | R1 |
| 7.1(ii), Lemma 7.2 | R3 (new classes R, larger lattices V_-, V_+) |
| 8 | R2, R3.6-R3.7, R4 |
| 9.2 | R5 |
| 10.1 to 10.4, 10.6 | R6 |
| - | R7 (corner), R8 (r = 16) |

## R1. Signs (replaces 7.3 and Lemma 7.1 of the note)

Let C be in G cap M^0, det C = 1 (T^6-action).

**1.1 Forms.** P_C := p_C/w, eta := Res_{E_w}(dk_1dk_2/P_C) on E_w, Omega := -i dlog w ^ eta (a constant multiple of the form of 5.2 of the note). From conj p_C(sigma(.)) = p_C/(w^2 det C) and conj(w o sigma) = 1/w we get conj(P_C o sigma) = P_C; moreover conj sigma^\*(dk_1dk_2) = dk_1dk_2 and conj sigma^\*(dlog w) = -dlog w. Hence
 (1.1) conj(sigma^\*Omega) = Omega, i.e. Omega = omega_+ + i omega_-, sigma^\*omega_+- = +-omega_+-;   int_{c gamma} eta = conj(int_gamma eta) for |w| = 1.
If a surface S is swept by cycles gamma_w over a path in the w-plane, oriented by (direction of the path, orientation of gamma), then int_S Omega = int (-i dlog w) int_{gamma_w} eta. On the circle -i dlog w = d theta.

**1.2 Positive orientation.** per(a) := int_a eta /= 0 for a /= 0 in H_1 of a smooth fibre, and <a,b> = Im(conj per(a) per(b))/A, A > 0 the area of a period parallelogram. For regular w on the circle per(r) is real and per(v) imaginary. *r and v are always oriented such that per(r) > 0 and per(v)/i > 0.* Then g := <r,v> is 1 or 2
(positive!); g = 2 iff there is exactly one oval (6.3 of the note; an antiholomorphic involution without fixed points exists only on rectangular tori, so g = 1 if there is no oval). Write delta_0 = x r + y v.

**1.3 Crossing a letter.** Move counterclockwise through a real critical level w_0 and identify H_1 on both sides through |w| < 1. The mirror path outside, followed by the inner path backwards, is a counterclockwise loop around w_0, and c exchanges the two paths; so c' = T c with the counterclockwise monodromy T(a) = a + <kappa,a>kappa
(kappa = vanishing cycle; sign check: C^\*/q^Z has the lattice Z+Z tau, tau = log q/(2 pi i), kappa = 1, <1,tau> = 1, and a counterclockwise turn of q maps tau to tau+1). [The fibre over w_0 has only one singular point: Lemma 2.1(b) below; its proof uses 1.3 only for coins with 16 different levels.]
At s: kappa = +-v, c'v = -v, and r - (g/2)v is c'-invariant. At e: kappa = +-r, c'r = r, and v + (g/2)r is c'-anti-invariant. Making these vectors primitive:
 (1.2) s, g = 1: r' = 2r-v, g' = 2, (x',y') = (x/2, y+x/2);   s, g = 2: r' = (r-v)/2, g' = 1, (x',y') = (2x, y+x);
       e, g = 1: v' = 2v+r, g' = 2, (x',y') = (x-y/2, y/2);   e, g = 2: v' = (v+r)/2, g' = 1, (x',y') = (x-y, 2y).
The new vectors are positively oriented: per(v) is holomorphic and non-zero at a letter s (limit const/|det Hess|^{1/2}), and <r',v> > 0; similarly at e.
By 6.3 of the note only the following (x,y;g) occur: N = (+-1,0;1), O = (+-1/2,+-1/2;2), D = (+-1,+-1;1), G = (0,+-1;1). Start in an N-phase with delta_0 = r and call it N_1. At each step (1.2) leaves exactly the following possibilities (every other letter would give a value that is not in the list):
 (1.3) N_1(1,0) -s-> O(1/2,1/2) [-s-> D(1,1) -e-> O(1/2,1/2)]^i -e-> G_1(0,1) -e-> O(-1/2,1/2) [-e-> D(-1,1) -s-> O(-1/2,1/2)]^j -s-> N_2(-1,0) -s-> ... (the same with (x,y) replaced by (-x,-y)) ... G_2(0,-1) ... -s-> N_1(1,0).
(x, y are intrinsic, since delta_0 is defined in all of |w| < 1; there are exactly two N-phases by 6.5 of the note.) So, counterclockwise: **y > 0 from N_1 to N_2, y < 0 from N_2 to N_1, y = 0 on N_1, N_2; x > 0 from G_2 to G_1, x < 0 from G_1 to G_2, x = 0 on G_1, G_2;** delta_0 = r on N_1, -r on N_2, v on G_1, -v on G_2.
The normalisation det C = 1 leaves C -> iC free; this changes the sign of Omega and exchanges N_1 with N_2 and G_1 with G_2. On the covering of 2.4 the names are fixed by continuity, and over each of its points we take the representative C with delta_0 = r on N_1.

**1.4 The function J.** f(w) := int_{delta_0} eta, |w| < 1. Since T^2 = +-tube(delta_0), f = kappa_0 w W(w), kappa_0 /= 0 a universal constant; put J(w) = int_0^w f(w')dw'/w' = kappa_0 int_0^w W. J is holomorphic in |w| < 1, J(0) = 0, J'(0) = kappa_0 /= 0. f continues holomorphically across the circle outside the real critical levels
(Lemma 2.1 of the note), where it has at most logarithmic singularities; so J is continuous on |w| <= 1. On the circle dJ/d theta = i f = i x per(r) + i y per(v), that is
 (1.4) d Re J/d theta = -y|per(v)|,   d Im J/d theta = x|per(r)|.

**Lemma 1.1.** Re J is constant on N_1 and on N_2 and strictly monotone in between; max_{|w|<=1} Re J = Re J(N_1) > 0 and min = Re J(N_2) < 0. Im J is constant on G_1 and on G_2 and strictly monotone in between; max Im J = Im J(G_1) > 0 and min = Im J(G_2) < 0.
*Proof.* (1.3), (1.4), the maximum principle, and: the mean value over the circle is J(0) = 0. []

**1.5 Reflection.** Let p = 0 or let p be a level in 0 < |p| < 1 where delta_0 vanishes at a critical point q, let beta be a path in |w| < 1 (avoiding critical levels) from p to a point w_1 of an N- or G-phase, and D the thimble swept by delta_0 over beta. As c delta_0 = +-delta_0 at w_1 (+: N, -: G), D -+ sigma(D) closes up to a sphere S; it is swept
*outward* by delta_0, sigma S = -+S, and from (1.1)
 (1.5) int_S Omega = -2i Re(J(w_1)-J(p)) for type N,   int_S Omega = 2 Im(J(w_1)-J(p)) for type G.
(int_D Omega = -i(J(w_1)-J(p)) and int_{sigma D}Omega = conj int_D Omega.) The gluing in the fibre over w_1 is unique up to multiples of F.

## R2. Non-real critical points on the circle, walls, covering

Critical points = critical points of w on the smooth surface X_C over w /= 0, infinity; c = sigma permutes them; *real* = fixed by sigma (these are the critical points (k,z) of Section 1 of the note; sigma has no fixed points on the boundary curves). A *phase* of C is a component of the circle minus the real critical levels.

**Lemma 2.1.** Let C be in G cap M^0. (a) Every singular fibre over 0 < |w| < 1 is of type I_n; all critical points there are nodes (w = uv in local coordinates) with vanishing cycle +-delta_0. (b) Let q be a non-real critical point with |w(q)| = 1, w_0 = w(q). Then no real critical point lies over w_0;
w_0 is an interior point of an N-phase or a G-phase; all critical points over w_0 are nodes with vanishing cycle +-delta_0.

**Fact 2.2.** There is a coin in U(4) for which Disc(w)/w^4 has 16 different zeros. Consequently the coins without this property are the zero set in U(4) of a polynomial which does not vanish identically on U(4); this set is closed and nowhere dense.
*Proof.* C = (1-iH)(1+iH)^{-1}, H Hermitian with upper triangle (1, 1+i, 2, i; -2, -i, 1+2i; 3, 1; -1), has entries in Q(i). Reduce modulo a prime p = 1 mod 4 with i -> a root of -1: for p = 10^12+61 Disc has order 4 at 0 and degree 20, and gcd(Disc/w^4, (Disc/w^4)') = 1 (cert16.py; the same for p = 998244353 and p = 1000033 with a second program, cert16b.py).
A multiple zero over C would give a non-trivial gcd modulo p, as the degree does not drop. []

*Proof of Lemma 2.1.* (a) delta_0 is primitive (6.3 of the note) and invariant under the monodromy in 0 < |w| < 1 (6.1 of the note). In Kodaira's list only the types I_n have a local monodromy with trace 2. All vanishing cycles of an I_n fibre are +- the primitive invariant class.
(b) q and c(q) /= q are two singular points of the fibre E_{w_0}. X_C is a K3 surface, so the fibration is relatively minimal, and E_{w_0} is a curve of bidegree (2,2) in P^1 x P^1, so it has at most 4 components counted with multiplicity. The Kodaira fibres with this property are I_1,...,I_4, II, III, IV, and only I_2, I_3, I_4 among them have more
than one singular point. So all critical points over w_0 are nodes and all their vanishing cycles are +-kappa for one primitive class kappa.
 *kappa = +-delta_0.* Let B = (small disc around w_0) x (small ball around C in G cap M^0), and B' = B minus {Disc = 0}. For (w,C') in B' the class +-kappa in H_1(E_w(C')) is the core of the annulus E_w(C') cap (ball around q), so it is flat over B'; the same holds for the vanishing cycles at the other nodes of E_{w_0}, which are therefore +-kappa over all of B'. The set B'\_- = {(w,C') in B': |w| < 1} is connected, since {Disc = 0} is a finite union of graphs over the ball, of real codimension 2; delta_0 is flat on it.
By Fact 2.2 there are coins C' in B with 16 different levels. The critical points of C' that continue q and c(q) are exchanged by c and have different levels, so one of the levels is inside the circle; by (a) for C' its vanishing cycle +-kappa is +-delta_0. So kappa = +-delta_0 on B'\_-.
 *No real critical point over w_0.* A real critical point of C over w_0 would continue to a letter of C' with vanishing cycle +-kappa = +-delta_0. But this vanishing cycle is +-v (letter s) or +-r (letter e) of the adjacent phases, and by (1.3) one of the adjacent phases has type O, where delta_0 = +-r/2 +- v/2. Contradiction.
 *Type.* So w_0 is an interior point of a phase. c maps q to c(q), hence c kappa = +-kappa, c delta_0 = +-delta_0 at the points of the circle near w_0. By 6.3 of the note the type is N (+) or G (-). []

**2.3 Walls.** Let U be a component of G. The set **H** = {C in U cap M^0: some non-real critical point lies on |w| = 1} is closed in U cap M^0: a limit of non-real critical points q_n with |w(q_n)| = 1 is a critical point q of the limit coin with |w(q)| = 1, and q is not real, because otherwise q_n and c(q_n) /= q_n would both converge to q and q would
be a degenerate real critical point, which does not exist in G. **H** is nowhere dense by Fact 2.2 (for C in **H** the level w(q) = w(c(q)) is a multiple zero of Disc). *Let U_0 be a connected component of (U cap M^0) minus **H**.* It is open and T^6-invariant.

For C in U_0 the Euler number 24 = 4+4+16 and Lemma 2.1 give exactly 16 critical points over w /= 0, infinity: the r real ones, P = (16-r)/2 non-real ones q_1,...,q_P with levels p_i = w(q_i), 0 < |p_i| < 1, and their mirror images c(q_i) with levels p_i^\* = 1/conj p_i. (The fibres over the circle are of type I_1 by Lemma 2.1(b) and the definition of G; a fibre I_n has Euler number n and n nodes.) All are non-degenerate, so they depend analytically on C in U_0 and never collide (p_i = p_l for i /= l
is allowed and harmless). The cyclic word is constant on U_0. p_i never tends to 0 inside M^0, because the fibre over 0 is of type I_4 for every C in M^0.

**2.4 Covering.** T^6/{+-1} acts freely on M^0 (c_ii /= 0, and c_ij /= 0 for i in {1,2}, j in {3,4}); so M_0 := U_0/T^6 is a connected manifold of dimension 10. Let M_0^ -> M_0 be a finite connected covering on which N_1, N_2, G_1, G_2, all letters and q_1,...,q_P are labelled consistently, and on which moreover the lattices V_-, V_+ of R3 are trivial local systems. *Such a finite
covering exists:* on the first covering the classes of R3 are flat (R3.3); n and b_1 span a subspace of signature (1,1) of V_- (of signature (1,6)) on which the monodromy acts trivially; so the monodromy acts faithfully on the negative definite complement, where it preserves a lattice; hence it is finite. The same for V_+.

## R3. The lattices V_-, V_+, the classes, the polytopes P_-, P_+

**3.1 Definition.** K := span_Q(F, Theta_i, Theta'\_i) in H^2(X_C,Q), of dimension 7 with radical QF. VV := K^perp/QF has dimension 22-7-1 = 14 and signature (2,12), and F^perp/F = A_Theta + A_Theta' + VV (orthogonal sum), A_Theta, A_Theta' = the spans of the Theta_i, Theta'\_i modulo F, both of type A_3 (negative definite). sigma acts on VV; let V_-, V_+ be the eigenspaces
for the eigenvalues -1, +1. With
 delta_- := D_-/2 = (C_W+C_E-C_S-C_N)/2,   delta_+ := l'
we have T in VV and VV = T + Q delta_- + Q delta_+, sigma delta_-+ = -+delta_-+, so V_-+ = T_-+ + Q delta_-+ (orthogonal), dim V_-+ = 7, signature (1,6), and
 (3.1) delta_-^2 = delta_+^2 = -2.
For delta_-: D_-^2 = -8 (7.2 of the note). *For delta_+:* (i) **l.C_n = 1 for each of the 12 curves.** On the toric divisor D_Phi = P^1 x P^1 of a face Phi two of the rows of 1-dC are constant (the indices i for which the face of Q_i is a point), and they are independent, since otherwise p_C would vanish on D_Phi. So the restriction of Lambda_C to C_n is the cokernel of a 2x2 matrix whose rows are
sections of O(1,0)^2 and of O(0,1)^2 and whose determinant is the equation of the smooth (1,1)-curve C_n = P^1. No row vanishes at a point of C_n (a common zero s_0 of the two entries of the first row would give a component {s = s_0}). So the kernel on C_n is O(-1), and the degree of the cokernel is (1+1)-1 = 1. (ii) **l^2 = 4:** from 0 -> O^4 -> sum_i O(Q_i) -> Lambda_C -> 0 on Y_Q,
2+l^2/2 = chi(Lambda_C) = sum_i #(Q_i cap L) - 4 = 8-4 = 4. (iii) A_Q = sum of the 12 curves has A_Q.C_n = -2+4 = 2, A_Q^2 = 24, l.A_Q = 12. So l-A_Q/2 is orthogonal to the 12 curves, l' = l-A_Q/2 and l'^2 = 4-12+6 = -2.

**3.2 The classes** (C in U_0; r, v positively oriented as in 1.2).
 * a_k, b_k, c_k in V_- (k = 1, 2; a_k, c_k as far as they exist): the spheres over the arcs between consecutive letters s, s' around N_k (7.1 of the note), swept counterclockwise by v.
 * h_k in V_- (k = 1, 2): the projection to VV of the sphere S_h over a path from 0 to infinity which crosses the circle once, in N_k, swept outward by -r at N_k (7.1(ii) of the note).
 * R_i^(k) in V_- (i = 1..P, k = 1, 2): the class in VV of the sphere of 1.5 over a path from p_i (starting at q_i) to N_k, continued by its mirror image to p_i^\*, swept outward by -r at N_k.
 * In V_+ the same with the roles of (s, v, N, -r) and (e, r, G, +v) exchanged: a_j, b_j, c_j over the arcs between consecutive letters e, e' around G_j, swept counterclockwise by r; h_j, R_i^(j) through G_j, swept outward by v. If necessary we write a_j^+, R_i^{+(j)}, etc.
They lie in V_-, resp. V_+, because c v = -v, c r = r, and by 1.5.

**3.3 The classes are well defined in VV and flat.** (Path) If the path for h_k or R_i^(k) is moved across a level p_l inside the disc, S changes by the torus swept by delta_0 over a small loop around p_l; near the node uv = w-p_l this torus is {|u| = |v| = const}, which bounds {|u| = |v| <= const}: no change modulo F. If the path of R_i^(k) is moved across 0, the class changes
by a class that is supported near the fibre over 0 and is orthogonal to K, i.e. by an element of span(Theta_i) cap K^perp = QF. For h_k another choice of the nodes over 0, infinity changes S_h by a combination of the Theta_i, Theta'\_i. The mirror half of the path behaves in the same way. (If p_i = p_l, the thimble stays in the Morse chart of q_i near its end.) (Flatness) For C in U_0
the critical levels do not cross the arcs of a_k, b_k, c_k (no non-real level on the circle), and q_i, N_k, G_j move continuously. So on M_0^ all these classes are flat sections. *This is the point where the walls **H** are needed:* at a crossing of p_i through N_k the sphere over the arc N_k is replaced by b_k + R_i^(k) or b_k - R_i^(k).

**3.4 Gram matrix.** In V_- and in V_+ separately:
 (3.2) a_k^2 = b_k^2 = c_k^2 = (R_i^(k))^2 = -2,  h_k^2 = -1/2,  (h_1,h_2) = 1/2,  (a_k,b_k) = (b_k,c_k) = (h_k,b_k) = (R_i^(k),b_k) = 1,  (R_i^(1),R_i^(2)) = 2,  all other products are 0;
 (3.3) h_1+h_2 = R_i^(1)+R_i^(2) =: n for every i;   n^2 = 0, (n,b_k) = 1, and n is orthogonal to all a_k, c_k, h_k, R_i^(k).
*Proof.* Spheres over a path between two nodes with the same vanishing cycle have square -2. *h_k:* S_h^2 = -2. Write A_Theta = {x in Q^4: sum x_a = 0} with minus the standard form, Theta_a = e_a-e_{a+1} (a mod 4). If S_h passes through the node of Theta_a, Theta_{a+1}, then S_h.Theta_a = -S_h.Theta_{a+1} = +-1, and its component is +-(e_{a+1}-(1/4)sum e), where the sign is given by the orientation of delta_0 and is the same for the four nodes (delta_0 is homologous in each Theta_a to small circles around both nodes); the square of this component is -3/4, the same for A_Theta'. So
h_k^2 = -2+3/4+3/4 = -1/2. For h_1, h_2 take different nodes over 0 and over infinity; then S_{h_1}.S_{h_2} = 0. The orientations of delta_0 in h_1, h_2 are opposite (-r = -delta_0 on N_1, -r = +delta_0 on N_2 by (1.3); for V_+: v = delta_0 on G_1, v = -delta_0 on G_2), so the components have the product -1/4 in A_Theta and in A_Theta', and (h_1,h_2) = 0+1/4+1/4.
*(3.3):* because of the opposite orientations h_1+h_2 and R_i^(1)+R_i^(2) are both represented by a torus swept by delta_0 over a closed path which goes inward through N_1 and outward through N_2 (for V_+: outward through G_1 and inward through G_2); smooth the path at 0, infinity, resp. at p_i, p_i^\*, and use the argument of 3.3. Hence n^2 = -1/2-1/2+1 = 0, and (R_i^(1),R_i^(2)) = 2 follows from n^2 = 0.
*Products with b_k:* the path of h_k or R_i^(k) crosses the arc of b_k once, outward. The orientation of X_C is (base) x (fibre), so the intersection number of a surface swept outward by alpha with one swept counterclockwise by beta is -<alpha,beta>. V_-: -<-r,v> = g = 1 on N_k. V_+: -<v,r> = g = 1 on G_j. *(a_k,b_k) = 1:* a_k+b_k is the sphere over a path that avoids the common
level (same v on both sides), so (a_k+b_k)^2 = -2. *The zeros:* the paths can be chosen disjoint (a cut from 0 or from p_i to the circle does not disconnect the disc); classes R have no component in A_Theta, A_Theta'; vanishing cycles of different nodes in one fibre are disjoint. []

**3.5 Integers.** (S,delta_-) and (S',delta_+) are integers for all classes S in V_-, S' in V_+ of 3.2.
*Proof.* div(x^2) = 2C_W-2C_E + sum_{s,t} s(Theta_{st}+Theta'\_{st}) with the signs s, t = +-1 of the normals, and similarly for y^2 with t. For a sphere S orthogonal to K this gives S.C_W = S.C_E, S.C_S = S.C_N, so (S,delta_-) = S.C_W-S.C_S and (S,delta_+) = S.l-S.A_Q/2 = S.l-S.C_W-S.C_S are integers. For S_h: S_h.F = 0, and at the node of two components, which differ in exactly one of the
signs s, t, S_h has the intersection numbers +1, -1 with them. So each of the two nodes contributes +-1 to exactly one of the numbers S_h.(C_W-C_E), S_h.(C_S-C_N) and 0 to the other. Hence S_h.(C_W+C_E) = S_h.(C_S+C_N) mod 2, and (h,delta_-) = S_h.D_-/2, (h,delta_+) = S_h.l-S_h.(C_W+C_E+C_S+C_N)/2 are integers. []

**3.6 Positivity; the polytopes.** omega_- in V_- (x R), omega_+ in V_+, both orthogonal to delta_-, delta_+. By 1.1, 1.2, (1.5) and Lemma 1.1, for every C in U_0:
 (3.4) (omega_-,S) = int_arc |per(v)|d theta > 0 for S = a_k, b_k, c_k;  (omega_-,h_k) = 2|Re J(N_k)| > 0;  (omega_-,R_i^(k)) = 2|Re J(N_k)-Re J(p_i)| > 0;
       (omega_+,S) = int_arc |per(r)|d theta > 0 for S = a_j^+, b_j^+, c_j^+;  (omega_+,h_j^+) = 2|Im J(G_j)| > 0;  (omega_+,R_i^{+(j)}) = 2|Im J(G_j)-Im J(p_i)| > 0.
(On N_1, Re J is the maximum over the closed disc, J is not constant, so Re J(N_1) > Re J(p_i): the sphere swept by -delta_0 = -r has the imaginary part +2Re(J(N_1)-J(p_i)) of the period. On N_2 the minimum, swept by +delta_0 = -r. In the same way for G_1, G_2.)
Let Sigma_- be the set of all existing classes a_k, b_k, c_k, h_k, R_i^(k) in V_-, Sigma_+ the corresponding set in V_+, and
 P_-+ := {x in V_-+ x R: x^2 = 1, (x,delta_-+) = 0, (x,S) > 0 for all S in Sigma_-+}.
Since (x,n) = (x,h_1)+(x,h_2) > 0 fixes a sheet of the hyperboloid, P_- and P_+ are open convex polytopes with finitely many walls in the hyperbolic spaces H^5_-, H^5_+ of T_-, T_+. By (3.4) and Lemma 5.2(b) of the note the normalised periods define a local diffeomorphism, and local isometry for the pulled back metric,
 (3.5) Per = (x_-,x_+): M_0^ -> P_- x P_+.

**3.7 The four indices, coordinates.** (V = V_- or V_+, delta = delta_- or delta_+; everything is the same for both.) The word consists of four *quadrants* s(se)^{i_q}e (read from N to G) between neighbouring phases N and G; r = 8+2 sum i_q, so P = 4-sum_q i_q. In a quadrant with i_q >= 1 there is exactly one of the classes a_k, c_k of V_- (two letters s, s next to N) and exactly one of V_+ (e, e next to G); if i_q = 0 there is none.
We use four *indices*: P **double** indices (for q_i: rho_i := R_i^(1), rho'\_i := R_i^(2)); one **single** index for each existing class a_1, c_1 (rho := this class, rho' := n-rho) and for each existing a_2, c_2 (rho' := this class, rho := n-rho'); and sum_q max(i_q-1,0) **empty** indices. (Total P+sum i_q = 4.) So:
 (3.6) *if an index is empty, then some i_q >= 2; hence P <= 2, and there is also a single index.*
By (3.2), (3.3): rho_i^2 = -2, (rho_i,b_1) = 1, (rho_i,b_2) = 0, and rho_i is orthogonal to n, h_1, h_2 and to rho_l, l /= i. For the empty indices *choose* real vectors rho_i with these properties; this is possible: the existing vectors n, b_2, h_1, rho_l (l not empty) span a non-degenerate subspace whose complement is negative definite of dimension m = number of empty indices, and
the component beta of b_1 in this complement has beta^2 = -m/2; so there is an orthogonal basis rho_i of the complement with rho_i^2 = -2 and -(1/2)sum rho_i = beta. In all cases n, b_2, h_1, rho_1,...,rho_4 is a basis of V x R and
 (3.7) b_1 = b_2+2n-2h_1-(1/2)(rho_1+rho_2+rho_3+rho_4).
*Coordinates.* For X in V x R with (X,n) = 1 put t_0 = (X,h_1), t_i = (X,rho_i), t = (t_0;t_1,...,t_4) in R^5. Then (X,h_2) = 1-t_0, (X,rho'\_i) = 1-t_i. With |s|^2 := 2s_0^2+(1/2)(s_1^2+...+s_4^2), <s,t> the corresponding bilinear form, and **1** = (1;1,1,1,1), the basis expansion gives
 (3.8) 2(X,b_2) = X^2+|t|^2-2,   2(X,b_1) = X^2+|t-**1**|^2-2.
(X = alpha n+(b_2+n)-2t_0h_1-(1/2)sum t_i rho_i with alpha = (X,b_2+n), X^2 = 2 alpha-|t|^2; then use (3.7).) So H^6 is the upper half space {(t,y): y > 0}, y^2 = X^2, and the walls b_1, b_2 are the half spheres of radius sqrt2 around **1** and 0.
Put M = (delta,n), mu_1 = (delta,h_1), m_i = (delta,rho_i), m_b = (delta,b_2). These are integers (m_i for an empty index is only real if there are two or more empty indices; if there is exactly one, (3.7) shows that it is an integer). delta^2 = -2 reads
 (3.9) 4mu_1^2+m_1^2+...+m_4^2 = 4M^2+4M m_b+4,
and for X with (X,n) = 1 the condition (X,delta) = 0 reads
 (3.10) M /= 0: X^2 = 2/M^2-|t-tau|^2, tau := (mu_1;m_1,...,m_4)/M;     M = 0: 4mu_1t_0+sum m_it_i = 2m_b.
Replacing delta by -delta changes nothing, so we assume M >= 0.

## R4. Lemma F

Let V, delta, Sigma, P be V_-, delta_-, Sigma_-, P_- or V_+, delta_+, Sigma_+, P_+. A class S in Sigma is called a **facet** of P if there is y with y^2 = 1, (y,delta) = 0, (y,S) = 0 and (y,S') > 0 for all S' in Sigma, S' /= S.

**Lemma F.** Suppose that P is not empty and has finite volume. Then the number P = (16-r)/2 of pairs is at least 1, and for every double index i at least one of R_i^(1), R_i^(2) is a facet of P.

The proof is by hand for all integer patterns; no enumeration is used.

**4.1 Dropping walls.** *If RR is a set of classes a_k, c_k, R_i^(k) in Sigma none of which is a facet, then P is already defined by Sigma minus RR.*
*Proof.* First, two different S, S' among the classes a, c, R never give the same hyperplane of delta^perp. (S and S' are not multiples of delta and do not give opposite half spaces, because P is not empty.) Suppose they give the same half space. Then S' - cS = d delta with c > 0; put m = (delta,S), m' = (delta,S'), integers. By (3.2) (S,S') is 0 or 2. If (S,S') = 0: taking products with S', S and squaring gives dm' = -2, dm = 2c, d^2 = 1+c^2; so m, m' /= 0 and m^2+m'^2 = 4, impossible for non-zero integers. If (S,S') = 2:
{S,S'} = {R_i^(1),R_i^(2)}, say S = R_i^(1), S' = n-S; then d^2 = (1+c)^2, dm' = -2-2c, dm = 2+2c, so M = m+m' = 0; the product of n-(1+c)S = d delta with b_2 is 1 = d m_b, |m_b| = 1/(1+c) in (0,1), not an integer. *Now* let P' be the polytope defined by Sigma minus RR and suppose P' /= P. P' is open and convex and contains P, so there are x in P and x' in P' with (x',S) < 0 for some S in RR,
both generic, so that the segment from x to x' meets the finitely many different hyperplanes S^perp, S in RR, in different points. At the first of these points exactly one S in RR has (y,S) = 0, and all other classes of Sigma are positive. So S is a facet, contradiction. []

Let I_0 be the set of all indices i such that neither rho_i nor rho'\_i is a facet belonging to Sigma (it contains the empty indices). By 4.1 we may remove from Sigma all rho_i, rho'\_i, i in I_0. In the coordinates t of 3.7 the remaining classes a, c, R, h define a box
 Box = {0 < t_0 < 1;  t_i > 0 if rho_i is in Sigma,  t_i < 1 if rho'\_i is in Sigma  (i not in I_0);  no condition on t_i for i in I_0}.

**4.2 The case M > 0.** Here t is an affine coordinate on delta^perp (Klein model), H^5 = B := {|t-tau|^2 < 2/M^2}, and by (3.8), (3.10)
 lambda_2(t) := (X,b_2) = <t,tau> + const,   lambda_1(t) := (X,b_1) = <t,tau-**1**> + const'
are affine functions. So P = B cap Pi with the open polyhedron Pi = {t in Box: lambda_1 > 0, lambda_2 > 0}. *Pi is contained in the closed ball cl B*: otherwise a segment from a point of P to a point of Pi outside cl B would meet the sphere dB in a point of Pi, and P would contain a neighbourhood of an ideal point: infinite volume. In particular Pi is bounded.
 (i) *I_0 has at most one element.* If 1, 2 are in I_0, there is v /= 0 in the (t_1,t_2)-plane with <v,tau> >= 0 and <v,tau-**1**> >= 0 (two closed half planes always have a common ray). Then Pi+R_+v is in Pi: unbounded.
 (ii) *I_0 is empty.* Suppose I_0 = {1}. The derivatives of lambda_2, lambda_1 in the direction t_1 are tau_1/2 and (tau_1-1)/2. If tau_1 >= 1 or tau_1 <= 0, Pi is unbounded in the direction +t_1 or -t_1. So 0 < tau_1 < 1. Write t = (t_1,t'). Over t' the conditions lambda_2 > 0, lambda_1 > 0 mean ell(t') < t_1 < u(t'), and ell(t') < u(t') iff lambda_0(t') > 0, where
lambda_0 := (1-tau_1)lambda_2+tau_1lambda_1 does not depend on t_1. So the projection of Pi is {t' in Box': lambda_0 > 0}, Box' the box in the variables t_0, t_2, t_3, t_4. It is bounded, so lambda_0 has a positive maximum on cl Box' and attains it at a vertex t' of Box' (each of the indices 2, 3, 4 has at least one condition), i.e. at a point t' in {0,1}^4. Then ell := ell(t') < u := u(t'), and (ell,t'), (u,t') are in cl Pi,
hence in cl B, where X^2 >= 0. Put q = 2t_0+(t_2+t_3+t_4)/2 in (1/2)Z. At t_1 = ell: 0 = 2lambda_2 = X^2+ell^2/2+q-2, so q <= 2-ell^2/2. At t_1 = u: 0 = 2lambda_1 = X^2+(1-u)^2/2+(7/2-q)-2, so q >= 3/2+(1-u)^2/2. So q = 3/2 or q = 2. If q = 3/2, then u = 1 and X^2 = 0 at (u,t'), so there 2lambda_2 = 0+1/2+3/2-2 = 0, i.e. u = ell. If q = 2, then ell = 0 and X^2 = 0 at (ell,t'),
so there 2lambda_1 = 0+1/2+3/2-2 = 0, i.e. ell = u. Both contradict ell < u.
 So every index has a facet; in particular the statement of the lemma about double indices holds, and no index is empty.
 (iii) *P >= 1.* Suppose that there is no double index. By (ii) there is no empty one, so all four indices are single, i_q = 1 for all q, r = 16, and (after renumbering) Box = {0 < t_0 < 1, t_1 > 0, t_2 > 0, t_3 < 1, t_4 < 1}. Let Y := {t in Box: |t|^2 > 2, |t-**1**|^2 > 2}. By (3.8) Y cap cl B is contained in Pi; so Y does not meet dB (Pi is open and contained in cl B). On the unit cube |t|^2+|t-**1**|^2 <= 4,
so at a point of Y we have t_1 > 1 or t_2 > 1 or t_3 < 0 or t_4 < 0, and moving this coordinate further away from [0,1] increases both |t|^2 and |t-**1**|^2: every component of Y is unbounded. Hence **Y cap cl B is empty**.
 Consider the concave, piecewise affine function g = 2min(lambda_1,lambda_2) = X^2-max(2-|t|^2, 2-|t-**1**|^2), X^2 := 2/M^2-|t-tau|^2. Pi = {t in Box: g > 0} is not empty and bounded, so g has a positive maximum on cl Box, and it is attained at a vertex v of the subdivision of cl Box by the hyperplane lambda_1 = lambda_2, i.e. 4t_0+t_1+t_2+t_3+t_4 = 4; and v is in cl Pi, hence in cl B. The vertices are
 v_1 = (1;0,0,1,1), v_2 = (0;0,0,1,1), v_0 = (1/2;0,0,1,1), and (0;2,0,1,1), (0;0,2,1,1), (1;0,0,-1,1), (1;0,0,1,-1).
At the last four |t|^2 = |t-**1**|^2 = 3, so points of Pi near v would lie in Y cap cl B: impossible. At v_1, v_2, v_0 the number max(2-|v|^2, 2-|v-**1**|^2) is 1, 1, 1/2. So 2/M^2-|v-tau|^2 > 1, 1, 1/2 respectively; hence M = 1, tau = (mu_1;m_1,...,m_4) is integral, and |v-tau|^2 < 1, 1, 3/2. As 2(1/2-mu_1)^2 >= 1/2, in each case
k := m_1^2+m_2^2+(m_3-1)^2+(m_4-1)^2 < 2. If k = 0, then sum m_i^2 = 2; if k = 1, then sum m_i^2 is 1, 3 or 5. But (3.9) with M = 1 gives sum m_i^2 = 0 mod 4. Contradiction.

**4.3 The case M = 0.** By (3.9), (3.10): 4mu_1^2+sum m_i^2 = 4, and delta^perp is the upper half space over the hyperplane LL = {4mu_1t_0+sum m_it_i = 2m_b} of R^5. Put L = LL cap Box, not empty and open in LL. P = {(t,y): t in L, y^2 > max(0, 2-|t|^2, 2-|t-**1**|^2)}, with the volume element dt dy/y^5 up to a constant. So finite volume implies: no point t of L has |t|^2 > 2 and |t-**1**|^2 > 2 (\*); and
(since y^2 <= 2 on the lower boundary) L has finite 4-dimensional volume, so the convex set L is bounded.
 (iv) *Suppose that 1 is in I_0.* t_1 is not restricted in Box, so m_1 /= 0 (otherwise L is unbounded in the direction t_1) and L projects bijectively to the box Box' in the other variables. So Box' is bounded: the indices 2, 3, 4 are double. By (3.6) the index 1 is not empty. If it is single, there is nothing to prove (P = 3, and the double indices are not in I_0). *If it is double*, all m_i are integers, and since the walls rho_1, rho'\_1
were superfluous, 0 < t_1 < 1 on all of L. On L, t_1 = (2m_b-4mu_1t_0-m_2t_2-m_3t_3-m_4t_4)/m_1 with (t_0,t_2,t_3,t_4) arbitrary in (0,1)^4; so 4|mu_1|+|m_2|+|m_3|+|m_4| <= |m_1|. With 4mu_1^2+sum m_i^2 = 4 this leaves only m_1 = +-2, mu_1 = m_2 = m_3 = m_4 = 0, and t_1 = +-m_b is an integer in (0,1). Contradiction. So no double index is in I_0.
 (v) *P >= 1.* Suppose that there is no double index. By (iv) I_0 is empty, so all four indices are single as in (iii). Put s_1 = t_1, s_2 = t_2, s_3 = 1-t_3, s_4 = 1-t_4, all > 0 without further restriction, and eps = (m_1,m_2,-m_3,-m_4): LL is 4mu_1t_0+sum eps_is_i = 2m_b-m_3-m_4. L is bounded only if there is no s >= 0, s /= 0, with sum eps_is_i = 0; so all eps_i are different from 0 and have the same sign, and
4mu_1^2+sum m_i^2 = 4 gives eps_i = 1 for all i (replace delta by -delta if necessary) and mu_1 = 0. Then LL is s_1+s_2+s_3+s_4 = 2m_b+2 =: 2 nu, nu an integer >= 1. The point t_0 = 1, s = (0,0,2nu,0) of cl L has |t-**1**|^2 = (1+1+4nu^2)/2 >= 3 and |t|^2 = 2+((1-2nu)^2+1)/2 >= 3. Nearby points of L contradict (\*). This proves Lemma F. []

## R5. The volume V stays bounded; convergence of J (replaces 9.2 of the note)

**Proposition 5.1.** Let C_n in U_0 converge to C_b in U(4), and let the periods Per(m_n) of points m_n in M_0^ over C_n converge to (y_-,y_+) in H^5_- x H^5_+ (possibly on the boundary of P_- x P_+). Suppose
 (5.1) (y_-,S) /= 0 for all existing S = a_k, b_k, c_k, h_k in V_-, and (y_+,S) /= 0 for all existing S = a_j^+, b_j^+, c_j^+, h_j^+.
Then V(C_n) is bounded, Disc(C_b) is not identically 0, C_b has no non-minimal point, and V(C_n) >= const > 0.

*Proof* (this is 9.2 of the note with other hypotheses; Lemma 9.1 of the note is used unchanged). Omega_n has the pairings V(C_n)^{1/2}(x_-(m_n),S) (times i), V(C_n)^{1/2}(x_+(m_n),S). If V(C_n) is bounded, the rest is Lemma 9.1(c), and liminf V(C_n) >= V(C_b) > 0 by Fatou. Suppose V(C_n) -> infinity for a subsequence. Then all pairings of Omega_n with the classes in (5.1) tend to infinity.
*Step 1.* Let I be a compact arc of the circle outside the finite set Lambda(C_b) of Lemma 2.1 of the note. For large n it contains no real critical level of C_n, so it lies in one phase of C_n, and W_{C_n} is bounded, uniformly in n, near I and on compact subsets of |w| < 1. So J_n(w_1), w_1 in I, is bounded. By (3.4) for h_k, h_j^+ this phase is not of type N or G. So it is of type O or D for large n.
*Step 2.* Disc(C_b) is not identically 0: otherwise the area A(w;C_n) of the period parallelogram tends to infinity for almost all w in I by (9.2), while |<delta_0,delta_infinity>| A <= |per(delta_0)||per(delta_infinity)| is bounded there. So <delta_0,c delta_0> = 0, type N or G, against Step 1.
*Step 3.* By Lemma 9.1(b),(c) there is exactly one non-minimal point w_0, and it lies on the circle. Let D be a small disc around w_0. An N-phase or G-phase of C_n contains no fixed arc by Step 1; so (after passing to a subsequence) it shrinks to a point of Lambda(C_b). If this point were not w_0, the pairing of b_k (b_j^+) would be bounded by (9.3) and Lemma 9.1(a), a contradiction. So for large n
all four phases N_1, N_2, G_1, G_2 lie in D. The arc of the circle outside D lies in one quadrant s(se)^{i_q}e, and the letters on it alternate, since two consecutive letters s, s or e, e outside D would give a bounded pairing of a class a, c. So on this arc only the types O and D of one quadrant occur.
*Step 4.* Choose f in H_1 of a fibre with <delta_0,f> = 1. If c delta_0 = p delta_0+nu f, nu = <delta_0,c delta_0> /= 0, put kappa(c) = p/nu. Since c^2 = 1, det c = -1: c f = ((1-p^2)/nu)delta_0-p f, and for two such structures
 (5.2) tr(c c') = nu/nu'+nu'/nu-nu nu'(kappa(c)-kappa(c'))^2.
In the four quadrants nu is, by (1.3), nu = -2xy g: it has a constant sign and values +-1 (type O), +-2 (type D). *At every letter of an alternating string kappa increases by 1/2* (counterclockwise): from c' delta_0 = c delta_0+<kappa_0,c delta_0>kappa_0 (kappa_0 the vanishing cycle) one finds O(1/2,1/2) -s-> D: c'delta_0 = 2c delta_0-delta_0; D(1,1) -e-> O: c'delta_0 = (c delta_0-delta_0)/2;
O(-1/2,1/2) -e-> D: c'delta_0 = 2c delta_0+delta_0; D(-1,1) -s-> O: c'delta_0 = (c delta_0+delta_0)/2; nu = -1, -2, 1, 2 before the letter. The other two quadrants differ by the sign of delta_0.
Let a, b be the points where the circle leaves and enters D (counterclockwise), c_a, c_b the real structures there, q >= 0 the number of letters on the arc from a to b outside D. Identify the fibres along this arc, inside |w| < 1: kappa(c_b) = kappa(c_a)+q/2. The transport from b to a along the arc of dD in |w| < 1, followed by this identification, is one full counterclockwise turn in |w| < 1, i.e. T^N, T(x) = x+<delta_0,x>delta_0, N = 4+(number of the p_i outside D) >= 4
(I_4 at w = 0; Lemma 2.1(a)). As in 1.3, the monodromy of C_n around dD, based at b, is Mon = T^{-N}c_aT^N c_b, and kappa(T^{-N}c_aT^N) = kappa(c_a)-N. So by (5.2) tr Mon <= 5/2-(N+q/2)^2 <= 5/2-16 < -2. But for large n Mon is conjugate to the local monodromy of the elliptic fibration of C_b at w_0, which is quasi-unipotent, so |tr Mon| <= 2. Contradiction. []

**Lemma 5.2.** In the situation of Proposition 5.1 (V(C_n) bounded), J_n := J_{C_n} converges to J_b := J_{C_b} uniformly on the closed disc |w| <= 1; J_b is continuous there, holomorphic inside, not constant. The integrals of |per(v)|, |per(r)| of C_n over arcs of the circle tend to 0 with the length of the arc, uniformly in n. There is c_1 > 0, independent of n, with |per(v)|, |per(r)| >= c_1 at all regular points of the circle.
*Proof.* By Lemma 9.1(a), with B = P^1 (there is no non-minimal point), and by the proof given there, the right-hand side of (9.3) is bounded in L^{1+eps} of the circle, uniformly in n; this gives the statement on arcs. f_n = x per(r)+y per(v), |x|, |y| <= 1, is therefore bounded in L^{1+eps} of the circle. f_n is holomorphic in |w| < 1 with at most logarithmic singularities on the circle, so f_n is in the Hardy space H^{1+eps},
with bounded norm, and so is J_n' = f_n/w. Hence |J_n'(w)| <= const (1-|w|)^{-1/(1+eps)}, and by the Hardy-Littlewood lemma the J_n are uniformly Hoelder continuous on |w| <= 1. Moreover W_{C_n} -> W_{C_b} uniformly on compact subsets of |w| < 1, because |p_C(k,z)| = |det(1-zD(k)C)| >= (1-|z|)^4. So J_n -> J_b uniformly on |w| <= 1. J_b'(0) = kappa_0 /= 0. The lower bound: a non-zero lattice vector has length >= c/H, and
H is bounded on the circle uniformly on U(4). []

## R6. Lifting of segments (replaces 10.1 to 10.4 and 10.6 of the note)

P_- and P_+ are convex in the affine coordinates X_-+ = x_-+/(x_-+,n_-+) (Klein model); *segment* means a straight segment in the product of these two models.

**Proposition 6.1.** Suppose that U has no fold face. Let m_0 be in M_0^. For almost every (y_-,y_+) in P_- x P_+ the segment from Per(m_0) to (y_-,y_+) can be lifted to a path m(s), 0 <= s <= 1, in M_0^ with m(0) = m_0, Per(m(s)) = the point of the segment with parameter s.

*Proof.* Per is a local diffeomorphism, so there is a unique maximal lift m(s) on [0,s_\*) (or on [0,1]). Suppose that it does not extend to s_\*. Let s_n -> s_\*, C_n in U_0 a coin over m(s_n); after passing to a subsequence C_n -> C_b in U(4). The periods Per(m(s_n)) converge to the point (y^\*\_-,y^\*\_+) of the segment with parameter s_\*. It lies in P_- x P_+, so
 (6.1) (y^\*\_-,S) > 0 for all S in Sigma_-,  (y^\*\_+,S) > 0 for all S in Sigma_+.
We now go through all possibilities for C_b.

**E0. V -> infinity** is excluded by Proposition 5.1. So V(C_n) lies in a compact subset of (0,infinity), pairings with Omega_n tend to 0 iff the corresponding pairings with x_-+(m(s_n)) do, Lemma 5.2 holds, and (A) applies: S_b = {q = 0} in (P^1)^3 is irreducible and normal with only rational double points, and T^6 acts locally freely at C_b.

**E1. Small sets.** *Let Z in U(4) be semialgebraic and T^6-invariant, dim Z <= 14. For almost every (y_-,y_+), C_b is not in Z.* Let C_\* be a coin as in (A). By (B), over a neighbourhood of C_\* in the space of complex matrices there is, after a finite base change B' -> B, a simultaneous resolution of the surfaces S_C: a smooth family over B', whose fibres over C in M^0 are the K3 surfaces X_C; we take B' contractible and
trivialise H^2. Countably many such B cover all coins as in (A). If C_b is in B, lift C_n to C'\_n in B', C'\_n -> C'\_b. The comparison psi_n between the marking of H^2(X_{C_n},Z) by transport along (a lift to U_0 of) the path m(s) and the marking over B' is an isometry of lattices of signature (3,19) that fixes the class H_S of the pull-back of O(1,1,1) from (P^1)^3 (a fixed combination of the 12 curves, H_S^2 = 12) and maps the positive 3-planes
<Re Omega_n,Im Omega_n,H_S>, which converge to a positive 3-plane, to 3-planes which also converge to a positive 3-plane. The isometry group of the lattice acts properly discontinuously on positive 3-planes, so only finitely many psi_n occur, and we may assume psi_n = psi. So (y^\*\_-,y^\*\_+) corresponds to the period of a point of B' over C_b in Z, in one of countably many markings. Near C_\* let SS be a slice of dimension 10 transversal to the T^6-orbits (the action is locally free);
then dim(Z cap SS) <= 8, and coins in one T^6-orbit have the same period up to a change of the marking. So the possible (y^\*\_-,y^\*\_+) for C_b in Z lie in a countable union Q_Z of smooth images of manifolds of dimension <= 8, which does not depend on the target. For fixed m_0 the targets (y_-,y_+) for which the segment from Per(m_0) meets Q_Z lie in the cone over Q_Z with vertex Per(m_0), of dimension <= 9: a null set in the 10-dimensional P_- x P_+.
We apply this to the following sets Z, all of dimension <= 14:
 (Z1) the part of U(4) minus M^0 of dimension <= 14 in Lemma 5.1 of the note (so if C_b is not in M^0, then C_b is in W_D);
 (Z2) the coins in W_D having a real double eigenvalue point with eigenspace E for which the quadratic form Q_E(xi) = det(xi_1V_1|\_E+xi_2V_2|\_E) is degenerate. W_D is parametrised by (k,z) (3 parameters), E in Gr(2,4) (8), C on E^perp (4), together 15; degeneracy of Q_E is an analytic condition on E which is not always satisfied: for E = span((1,1,1,0),(1,-1,0,1)) one has V_1|\_E = (2/3)sigma_1, V_2|\_E = (1/3)sigma_3, Q_E = -(4xi_1^2+xi_2^2)/9;
 (Z3) the sets of Lemma 10.3(c) and (d) of the note: the coins in M^0 with a degenerate real critical point which is not of type A_2, and those with two degenerate real critical points of type A_2 with different levels (dimension <= 8 modulo T^6).

**E2. C_b in W_D** (and not in Z1, Z2). Let q_0 = (k_0,z_0) be a real point with a double eigenvalue, w_0 = z_0^2. For (k,z,C) near (k_0,z_0,C_b), z = z_0e^{is}, the restriction of z_0D(k)C to the 2-dimensional spectral subspace near the eigenvalue 1 is e^{iH(k,C)} with an analytic 2x2 matrix H, Hermitian for real k and unitary C, H(k_0,C_b) = 0, and p_C = unit * det(s+H) = unit * ((s+H_0)^2-|H'|^2), H = H_0+H'.sigma. At C_b,
H = sum kappa_jV_j|\_E+O(kappa^2), kappa = k-k_0. By the definition of W_D (Lemma 5.1 of the note) the traceless parts of V_1|\_E, V_2|\_E are independent; so after a rotation of the Pauli matrices two components of H' can be used as coordinates kappa' in k-space, and the surface is (with |kappa'|^2 = kappa'.kappa' also for complex arguments)
 (6.2) (s+H_0(kappa',C))^2 = |kappa'|^2+H_3(kappa',C)^2,  H_0 = alpha.kappa'+o(1), dH_0 = alpha+o(1), dH_3 = o(1) as (kappa',C) -> (0,C_b);
Q_E is (alpha.kappa')^2-|kappa'|^2, so |alpha| /= 1 since C_b is not in Z2. For C in M^0, eps := H_3(0,C) /= 0 (no double eigenvalue at a real point). *Critical points of s on (6.2) near q_0:* with S = s+H_0 the equation is kappa' = S dH_0-H_3dH_3 = S(alpha+o(1))+o(1)H_3, and (6.2) gives S^2(1-|alpha|^2+o(1))+o(1)S H_3 = (1+o(1))H_3^2; so S, kappa' = O(H_3), H_3 = eps(1+o(1)): all of them are at distance O(eps). Put S = eps S~, kappa' = eps kappa~, s = -H_0(0,C)+eps s~ (H_0(0,C) is real for unitary C and tends to 0). For C -> C_b the equations converge to those of
S~^2 = |kappa~|^2+1, s~ = S~-alpha.kappa~, which has exactly the two critical points S~ = +-(1-|alpha|^2)^{-1/2}, kappa~ = S~ alpha, both non-degenerate, with values s~ = +-(1-|alpha|^2)^{1/2}. So for C = C_n, n large, there are exactly two critical points near q_0, both nodes, with levels -> w_0:
 *|alpha| < 1:* both are real, and both are extrema (minimum and maximum of s = -H_0+-(|kappa'|^2+H_3^2)^{1/2});   *|alpha| > 1:* the critical values of s are not real; the two points are q, c(q), with levels p, 1/conj p.
The fibre over w_0 for C_b has an ordinary double point at q_0, because Q_E is non-degenerate. So for (w,C) near (w_0,C_b), w not a critical level, E_w(C) near q_0 is an annulus; let kappa_0 be its core. The vanishing cycles of the two critical points are +-kappa_0; it is a primitive class (a vanishing cycle of a node of X_{C_n}). All other critical points of C_n with levels -> w_0 converge to other singular points of the fibre over w_0; their vanishing cycles
are disjoint from the annulus, so <.,kappa_0> = 0 and they are +-kappa_0, too. Let D be a small disc around w_0 (containing no other critical level of C_b).
 *Case |alpha| < 1.* For n large the letters of C_n in D form a string of consecutive letters; it contains at least two letters e. If it contained a letter s, there would be two consecutive letters s, e in it, and the vanishing cycles v, r of the phase between them would both be +-kappa_0, impossible. So it contains two consecutive letters e, e'; the class S in {a_j^+,b_j^+,c_j^+} over the arc between them has (omega_+,S) -> 0 by Lemma 5.2, because the length
of the arc tends to 0. So (y^\*\_+,S) = 0, against (6.1).
 *Case |alpha| > 1.* One of the two critical points is one of the q_i (i fixed, after passing to a subsequence), and p_i -> w_0. We may also assume that V(C_n) converges. By Lemma 2.1(a) kappa_0 = +-delta_0 in D cap {|w| < 1}. Let w_1 be any point of D cap (circle), w_1 /= w_0. For n large w_1 is regular for C_n, and c kappa_0 = +-kappa_0 in H_1(E_{w_1}), since c maps the annulus to itself. So c delta_0 = +-delta_0: w_1 lies in a phase N_k or G_j of C_n. By (3.4) and Lemma 5.2
(omega_-,R_i^(k)) -> 2|Re J_b(w_1)-Re J_b(w_0)|, resp. (omega_+,R_i^{+(j)}) -> 2|Im J_b(w_1)-Im J_b(w_0)|. The left-hand limits are fixed positive numbers from a finite list (k, j = 1, 2) by (6.1), while the right-hand sides tend to 0 for w_1 -> w_0. Contradiction.
So C_b is in M^0.

**E3. C_b in G cap M^0.** If C_b is in U_0, then a subsequence of m(s_n) converges in M_0^ (finite covering) to a point m_\* over C_b with Per(m_\*) = (y^\*\_-,y^\*\_+). Per maps a neighbourhood of m_\* diffeomorphically onto a ball around this point; for large n the lift from m(s_n) stays in this neighbourhood, so m(s) -> m_\* for s -> s_\* and the lift extends to s_\* (and beyond, if s_\* < 1); contradiction. So C_b is not in U_0. As U is a component of the open set G and C_b is in cl U cap G, C_b is in U; since U_0 is a component of the open set (U cap M^0) minus **H**, C_b is in **H**.
Let q be a non-real critical point of C_b with w_0 = w(q), |w_0| = 1. By Lemma 2.1(b) w_0 is an interior point of an N-phase or a G-phase of C_b, hence of the corresponding phase N_k or G_j of C_n for n large. q and c(q) continue to critical points of C_n, one of which is q_i for some i; p_i -> w_0. So (omega_-,R_i^(k)) = 2|Re J_n(w_0)-Re J_n(p_i)| -> 0, resp. (omega_+,R_i^{+(j)}) -> 0, against (6.1).

**E4. Two real critical points of C_b (in M^0) at the same level w_0** (degenerate or not). The fibre over w_0 has two singular points; as in the proof of Lemma 2.1(b) it is of type I_n, all critical points in it are nodes with vanishing cycle +-kappa. So for n large the letters of C_n near w_0 form a consecutive string of at least two letters with the vanishing cycle +-kappa. As in E2 all of them are of the same kind, and two consecutive ones s, s' or e, e' give a class S in Sigma_-
or Sigma_+ over an arc whose length tends to 0. So (y^\*\_-,S) = 0 or (y^\*\_+,S) = 0, against (6.1).

**E5. The rest.** C_b is in M^0 but not in G, and all real critical points of C_b have different levels. All eigenvalues of D(k)C_b, k real, are simple, since X_{C_b} is smooth. So C_b has a degenerate critical point. By E1 with (Z3) every degenerate critical point is of type A_2, and there is only one; phi_E phi_N /= 0 by the first paragraph of 10.5 of the note. So C_b is a fold point, and it lies in the closure of U: against the assumption that U has no fold face. (Definition of Section 0 of the note: the closure of U contains no fold point.)
All cases are impossible, so the lift extends. []

**Corollary 6.2.** If U has no fold face, then Per(M_0^) contains almost all of P_- x P_+, and **P_- and P_+ have finite volume.**
*Proof.* The first statement is Proposition 6.1. Per is a local isometry, so vol(P_-)vol(P_+) = vol(P_- x P_+) <= vol(M_0^) = deg(M_0^/M_0) vol(U_0/T^6), and vol(U_0/T^6) <= 2vol(Gamma\(H^5_+ x H^5_-)) < infinity by Lemma 5.2(c) of the note, applied to the connected open set U_0. P_- and P_+ are open and not empty, so both volumes are positive, hence finite. []

## R7. The corner, end of the proof of Theorem D

Suppose that U has no fold face. By Corollary 6.2, P_- and P_+ have finite volume. By Lemma F, P >= 1 (so r = 16 is finished), and for the double index i = 1 there are k, j in {1,2} such that R_1^(k) is a facet of P_- and R_1^{+(j)} is a facet of P_+. So there are y_- in cl P_-, y_+ in cl P_+ with
 (7.1) (y_-,R_1^(k)) = 0, (y_-,S) > 0 for all other S in Sigma_-;   (y_+,R_1^{+(j)}) = 0, (y_+,S) > 0 for all other S in Sigma_+.
Per(M_0^) is dense in P_- x P_+; choose m_n in M_0^ with Per(m_n) -> (y_-,y_+), C_n in U_0 over m_n, and a subsequence with C_n -> C_b in U(4). (7.1) contains (5.1). So Proposition 5.1 and Lemma 5.2 hold: V(C_n) is bounded and bounded below, Disc(C_b) is not identically 0, there is no non-minimal point, J_n -> J_b uniformly on |w| <= 1.

*Step 1. The phases.* (omega_-,b_l) = int_{N_l}|per(v)|d theta and (omega_+,b_l^+) = int_{G_l}|per(r)|d theta have positive limits, l = 1, 2. By Lemma 5.2 the lengths of N_1, N_2, G_1, G_2 (for C_n) are bounded below. After passing to a subsequence the closures of these phases converge to arcs N_1^b, G_1^b, N_2^b, G_2^b of positive length, in this cyclic order, with disjoint interiors. By (1.4), (1.3) and Lemma 5.2 |d Re J_n/d theta| >= c_1/2 outside the
N-phases, |d Im J_n/d theta| >= c_1/2 outside the G-phases. So in the limit, *on the circle Re J_b takes its maximum exactly on N_1^b and its minimum exactly on N_2^b, Im J_b its maximum exactly on G_1^b and its minimum exactly on G_2^b*, and these are the extrema over the closed disc.

*Step 2. Where p_1 goes.* Let p_1(C_n) -> p_b, |p_b| <= 1. By (3.4), (7.1): Re J_b(p_b) = Re J_b(N_k^b), an extremal value of Re J_b, and Im J_b(p_b) = Im J_b(G_j^b), an extremal value of Im J_b. J_b is not constant, so |p_b| = 1 and p_b is in N_k^b cap G_j^b. Put w_0 := p_b. The circle minus (N_k^b union G_j^b) consists of two gaps; one of them contains the other N-phase and the other G-phase (the cyclic order is N G N G), so it has positive length. So
the other gap, i.e. the quadrant of C_n between N_k and G_j, shrinks to the point w_0, and w_0 is the common end point of N_k^b and G_j^b.

*Step 3. All critical levels that tend to w_0.* Real ones: only the letters of the quadrant s(se)^{i_q}e between N_k and G_j, as N_k and G_j do not shrink. If i_q >= 1, the two letters s, s next to N_k give a class S = a_k or c_k in Sigma_- over an arc whose length tends to 0, so (y_-,S) = 0, against (7.1). So i_q = 0: exactly one letter s and one letter e. Non-real ones: p_1 and p_1^\*. If p_l -> w_0 for some l /= 1, then
(omega_-,R_l^(k)) = 2|Re J_n(N_k)-Re J_n(p_l)| -> 0, against (7.1). So exactly four critical points of C_n have levels tending to w_0; for C_n in U_0 all critical points are nodes, and each of the four levels is a simple zero of Disc(C_n). Hence
 (7.2) **ord_{w_0}Disc(C_b) = 4.**

*Step 4. Monodromy.* Let D be a small disc around w_0 containing no other zero of Disc(C_b), n large. dD meets the circle in a point w_N of N_k and a point w_G of G_j. Let beta be the arc of dD from w_N to w_G in |w| < 1 and beta^\* its mirror image. Transport along beta maps delta_0 to delta_0. The transport along beta^\* is c_{w_G} o (transport along beta) o c_{w_N}; since c delta_0 = delta_0 at w_N (type N) and c delta_0 = -delta_0 at w_G (type G), it maps delta_0
to -delta_0. So the monodromy of C_n around dD maps delta_0 to -delta_0; its determinant is 1, so **its trace is -2.** For n large it is conjugate to the local monodromy at w_0 of the elliptic fibration of C_b. The Weierstrass data of C_b are minimal at w_0. In Kodaira's list trace -2 occurs only for the types I_m^\*, m >= 0, where the order of the discriminant is 6+m >= 6. This contradicts (7.2).

So every component U of G has a fold face. **Theorem D is proved for all r**, and with Theorem C, Theorem A follows. []

*(Check of Step 4 by the Picard-Lefschetz formula: with v and delta_0 = r in N_k, <delta_0,v> = 1, the four vanishing cycles are delta_0, delta_0 (p_1, p_1^\*), v (letter s) and 2delta_0-v (letter e, from (1.2)); in the basis (delta_0,v): T_{2delta_0-v}T_vT_{delta_0}^2 = -T_{delta_0}^{-2}, of trace -2. Four nodes with this product exist, but they cannot come together in one fibre.)*

## R8. The case r = 16

For r = 16 there are no non-real critical points. Then **H** is empty, U_0 is a component of U cap M^0, the classes a, b, c, h are flat, Sigma_- = {a_k,b_k,c_k,h_k}, and P = 0. R7 ends with Lemma F ("P >= 1"), i.e. with 4.2(iii) and 4.3(v). For r = 16 the classes a, b, c, h are flat on (a finite covering of) U cap M^0,
so the original argument of Section 8 of the first version (its Lemma 8.1, which I checked line by line and by enumeration, and its flow 8.2) also applies; with the present text no separate treatment is necessary.

## R9. What was checked numerically (not part of the proof), what was not checked

*Numerical checks (own programs, folder `code/square-lattice-second-proof/`).* (1) cross.py, kink.py, jump.py: pairs p, p^\* do cross the circle inside N-phases within one component of G; (omega_-,b_k) has a kink there of exactly the size (omega_-,R); the integers jump as predicted by b -> b +- R (4 coins, norm (3.9) satisfied on both sides). (2) gramcheck.py: the Gram matrix (3.2) in V_- and V_+: for 20 coins, r = 8, 10, 12, 14, 16, omega_-^2 = omega_+^2 = V to 11 digits (V to 5 digits by an area integral), signature (1,6),
all further pairings (2 to 10 per coin) predicted correctly to 1e-13. (3) states.py: (1.2), (1.3), (5.2) and the trace formula with N+q/2, exact arithmetic. (4) lemmaF.py: exact enumeration of the integer patterns in two finite ranges (25160 patterns with M <= 5; 33951 patterns with M <= 2 and larger |m_i|): finite volume occurs in 49 cases (the same in both), all with M = 0 or 1; every double index has a facet; the only finite cases with an index without facet have M = 0, one empty index and
three double ones (excluded by (3.6)), as predicted by 4.2(ii) and 4.3(iv). (5) corner.py: for 9 coins with r = 8 the path towards a corner of the type (7.1) always runs into a fold before the corner. (6) exits.py, exits3.py: random segments in P_- x P_+; no result is quoted here (for independent tests of this kind see `AUDIT-SECOND-PROOF.md`, Section 6).
*Not checked by me in detail:* Sections 1-4, Lemma 5.1, 9.1 and Lemma 10.3(d) of the note were only read (in the first version; no error seen); they are inputs here.

## Appendix. Two passages of the first version of the note

They are quoted unchanged, except for the names of the references. C_b is the limit of coins C_n in G cap M^0 with bounded volumes V(C_n); q is the (2,2)-form of 9.1 of the note, and S_C = {q = 0} in (P^1)^3.

(A) (10.1 of the first version, "The limit coin") By Lemma 9.1(c) of the note C_b has minimal Weierstrass data with Disc not identically 0. The surface S_b = {q = 0} in (P^1)^3 (degree (2,2,2), anticanonical) contains no fibre {w = const} (that would be a non-minimal point), is irreducible, and its residue form Omega is square integrable. If S_b were singular along a curve, Omega would have a pole along the conductor on
the normalisation; so S_b is normal, and it has only rational double points (ADE), since these are the Gorenstein singularities for which the residue form is square integrable. The minimal resolution X~\_b is a K3 surface. T^6 acts locally freely at C_b: a one-parameter stabiliser either gives a holomorphic vector field on X~\_b or commutes with C, C block diagonal and S_b reducible.

(B) (from 10.2(b) of the first version) Near a coin C_b as in (A) the surfaces S_C have a simultaneous resolution after a finite base change (Brieskorn, Tyurina): a smooth family over a ball B' with fibres X_{C} for C in M^0. (See the precision on (B) in R0.)
