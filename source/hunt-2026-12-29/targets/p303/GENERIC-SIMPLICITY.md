# P303: generic simplicity of the site return operator

Status: 29 December 2026. Written by an AI agent (Grok Bot using Grok Build); the certificate of Section 5 is a computer calculation in exact and ball
arithmetic. An independent AI agent audited the first version (`AUDIT.md`: both theorems valid with minor fixes); its corrections 1-13, 15 and 16 are
made in this version. No human has checked the text. Two other AI agents, who were given only the statement, have proved Theorem 1 independently: `INDEPENDENT-PROOF-TRIANGULAR.md` and
`INDEPENDENT-PROOF-TRIANGULAR-2.md`. Three further AI agents audited these two texts (added on 31 December 2026). The paper `papers/p303-simple-site-return-spectrum-almost-every-coin.pdf`
contains the proof of Theorem 1 once more, in greater detail (sentence added on 31 December 2026).

## 1. Setting and statements

d channels with steps v_1,...,v_d in Z^2, S = shift, U = S(1 x C) on l^2(Z^2) x C^d, C in U(d). P = projection on the site 0,
Q = 1-P, a_n = P U (QU)^{n-1} P in Mat_d, R(C) = sum_{n>=1} a_n^\* a_n.
- Triangular lattice: d = 3, channels 0,1,2, v_1 = e1, v_2 = e2, v_0 = -e1-e2. This is the lattice called hexagonal in [BGVW], taken from
  Kollar et al. [K, Eqs. (4)-(6)]; it is not the honeycomb lattice.
- Square lattice: d = 4, channels E, W, N, S with steps e1, -e1, e2, -e2.
"Simple" means: d different eigenvalues. Delta(C) = discriminant of the characteristic polynomial of R(C).

**Theorem 1 (triangular lattice).** For Haar-almost every C in U(3), R(C) has three different eigenvalues. More precisely there is
an explicit closed semialgebraic set Sigma in U(3) of dimension <= 8 (Section 6) such that R is real-analytic on U(3) \ Sigma and Delta
is not identically zero on any connected component of U(3) \ Sigma.

**Theorem 2 (both lattices).** There is an open set G in U(d) of full Haar measure on which R is real-analytic. On each connected
component of G either Delta = 0 identically or Delta /= 0 almost everywhere. If the closure of a component contains a coin C' such
that R(C') is simple and almost every zeta on the circle is a regular level of C' (Section 2), then the second case holds.

For the square lattice this leaves open whether some component has Delta = 0; see Section 8. (Settled in the meantime: no component has Delta = 0, see `SQUARE-LATTICE.md`. Added on 30 December 2026.)

## 2. Generating functions, regular levels, continuity

For |z| < 1 put M(z) = P(1-zU)^{-1}P = int_{T^2} (1 - z D(k) C)^{-1} dk (normalised measure), D(k) = diag(e^{ik.v_j}),
A(z) = sum a_n z^n. First-return decomposition: M = 1 + M A, so N := M^{-1} = 1 - A. Since 2 Re (1-zU)^{-1} >= 1, 2 Re M >= 1.
Hence |N| <= 2, and with v = Mu: |Av|^2 = |Mu-u|^2 = |Mu|^2 - 2Re<u,Mu> + |u|^2 <= |v|^2, so |A| <= 1. By Parseval, with
dm = normalised arc length and boundary values almost everywhere,

(2.1)  R = int A^\*A dm = int N^\*N dm - 1,   1 - R = int N^\* rho N dm,  rho := M + M^\* - 1 >= 0,  N^\* rho N = 1 - A^\*A.

Symmetries. (S1) R(e^{ia}D(k_0)C) = R(C) (shift k and z). (S2) R(D^{-1}CD) = D^{-1}R(C)D for diagonal unitary D.
(S3) R(Pi C Pi^{-1}) = Pi R(C) Pi^{-1} for permutations Pi of the channels induced by linear automorphisms of the lattice.
(S4) R(conj C) = conj R(C). On the triangular lattice every diagonal unitary is of the form e^{ia}D(k_0), so R(DC) = R(C) and
R(CD) = D^{-1}R(C)D for all diagonal unitary D; (S3) holds for all six permutations.

Put p_C(z,k) = det(1 - zD(k)C). For |z| = 1 a point k in T^2 with p_C(z,k) = 0 and grad_k p_C(z,k) = 0 is called a critical point
at level z; z is a *regular level* of C if there is none. If z^{-1} is an eigenvalue of U(k) = D(k)C of multiplicity >= 2 then
p_C(z,.) vanishes to second order at k (product of two Lipschitz functions vanishing there), so k is critical. Hence at regular
levels the eigenvalue z^{-1} of U(k) is simple and its phase omega(k) has non-zero gradient.

**Lemma 2.1.** Let z_0 be a regular level of C_0 in U(d). Then M_C(z), |z|<1, extends holomorphically in (z,C) to a neighbourhood
of (z_0,C_0) in C x GL(d,C).
*Proof.* Near the compact level set L = {k: z_0^{-1} in spec U_{C_0}(k)} the eigenvalue of U_{C_0}(k) close to z_0^{-1} is simple and equal to
e^{i omega(k)}, omega real-analytic, grad omega /= 0. Let v = chi grad omega, chi >= 0 a cut-off function, chi = 1 near L, with support in the open
set where omega is defined and grad omega /= 0 (possible since L is compact), and replace the torus by {k + i eta v(k)}, eta > 0 small. |e^{i omega(k+i eta' v)}| = exp(-eta' chi |grad omega|^2 + O(eta'^2 chi^2)) is <= 1 for
0 <= eta' <= eta, and <= 1 - c eta near L for eta' = eta; away from L, z_0^{-1} has a positive distance from the spectrum of U_{C_0}. So for C = C_0,
1 - zU(k + i eta' v) is invertible for 0 <= eta' <= eta, z near z_0, |z| < 1, and by Stokes the integral over the deformed torus equals M_{C_0}(z). The same
holds for C in U(d) near C_0. For eta' = eta, 1 - zU_C(k + i eta v) is invertible for all (z,C) near (z_0,C_0), so the integral over the deformed
torus is holomorphic there. This is the extension. Extensions for different base points agree where both are defined, if the neighbourhoods are chosen as follows (added on 31 December 2026): if
the extension exists on the ball of radius 3 rho around (z_0,C_0), take the ball of radius rho. If two such balls, of radii rho >= rho', meet, then the centre of the second one lies in
the ball of radius 3 rho of the first one. So the intersection of the two larger balls is convex and contains points with |z| < 1 and C unitary close to this centre; there both
extensions are M_C(z), and a holomorphic function of C that vanishes on U(d) near a point vanishes identically near it. []

**Lemma 2.2 (continuity).** If almost every z on the circle is a regular level of C_0, then R is continuous at C_0 on U(d).
*Proof.* By Lemma 2.1 and |N| <= 2, A_C(z) -> A_{C_0}(z) for almost every z as C -> C_0. Use |A_C| <= 1 in (2.1). []
(This is Lemma 3 of Eriksson [E], with a proof by contour shift.)

## 3. Real-analyticity

**Proposition 3.1.** Let C_0 in U(d) satisfy: (i) every critical point k_c (at any level z_c, |z_c| = 1) has a simple eigenvalue
z_c^{-1} of U(k_c) and a non-degenerate Hessian of omega; (ii) for each z on the circle there is at most one critical point.
Then R is real-analytic in a neighbourhood of C_0 in U(d).

*Proof.* C ranges over a small neighbourhood W of C_0 in GL(d,C); a holomorphic function on W restricts to a real-analytic
function on U(d). Critical points are isolated by (i), so there are finitely many levels z_1,...,z_n. By the implicit function
theorem each continues to a critical point k_j(C) with level z_j(C), holomorphic in C; for unitary C they are real, |z_j(C)| = 1
(by uniqueness and the symmetry p_C(1/conj z, conj k) = 0 <=> p_C(z,k) = 0).

*Step 1: form of M at a critical level.* Fix j, write z = z_j(C)e^{is}. Claim: for Im s > 0, |s| small,
(3.1)   M_C = a(s,C) + b(s,C) Log s,   a, b holomorphic near (0,C_0),   b(0,C) = beta(C) Pi(C), beta /= 0,
where Pi(C) is the spectral projection (rank one) of U(k_j(C)) for the eigenvalue 1/z_j(C); Log is the principal branch
in the upper half plane.
Near (k_j,C_0): (1-zU(k))^{-1} = holomorphic + Pi(k,C)/(1-e^{i(s+Omega)}) with Omega(k,C) = omega(k,C) - omega(k_j(C),C), and
1/(1-e^{iu}) = i/u + holomorphic. By the holomorphic Morse lemma with parameters there are coordinates y = y(k,C), real for unitary C,
with Omega = e_1 y_1^2 + e_2 y_2^2, e_i = +-1. Deform the torus as in Lemma 2.1 with a field whose only zero on the
level set {k: 1/z_j in spec U(k)} is k_j and which is (e_1y_1, e_2y_2) near k_j. For real |x| < r the deformed torus is y = ((1+i e_1 eta)x_1, (1+i e_2 eta)x_2); there
Omega = u e(theta), u = |x|^2, e(theta) = e_1(1+i e_1 eta)^2 cos^2 + e_2(1+i e_2 eta)^2 sin^2, Im e = 2 eta > 0. So s + Omega /= 0 for
Im s >= 0, (s,x) /= 0, during and after the deformation. The part of the integral over |x| >= r/2 (interpolated between the charts
of C and C_0, i.e. on the chain k = chi_1(x)k_C(y)+(1-chi_1(x))k_{C_0}(y), y = ((1+ie_1 eta)x_1,(1+ie_2 eta)x_2), k_C the inverse of the chart of C,
chi_1 = 1 for |x| < r/2 and 0 for |x| > r; there the denominator stays away from 0) is holomorphic in (s,C) near (0,C_0). The part |x| < r/2 is, up to a constant,
int_0^{2pi} dtheta int_0^{r^2/4} G(u,theta;s,C) du/(s+u e(theta)), where G, the mean of the holomorphic amplitude over x and -x,
is holomorphic in u. Subtract G(-s/e(theta),theta;s,C): the difference quotient gives a holomorphic function of (s,C), and
int_0^{r^2/4} du/(s+ue) = (Log(s+er^2/4) - Log s)/e. This is (3.1) with
b(s,C) = -const int G(-s/e(theta),theta;s,C) dtheta/e(theta). At s = 0, G = const.Pi(C) with a non-zero constant and
int_0^{2pi} dtheta/e(theta) = 2pi/sqrt(AB) /= 0, A = e_1(1+ie_1eta)^2, B = e_2(1+ie_2eta)^2.

*Step 2: bound for N at a critical level.* Conjugate by a holomorphic V(C), V(C_0) = 1, such that V^{-1}Pi(C)V = Pi(C_0) = phi phi^\*.
In blocks with respect to phi + phi^perp, V^{-1}M_CV = [[beta Log s + O(1), O(1)],[O(1), a_1 + o(1)]] as (s,C) -> (0,C_0), where a_1 is the
compression of a(0,C_0) to phi^perp. For C = C_0, Re M >= 1/2 gives Re a_1 >= 1/2 (the term b Log s contributes O(|s Log s|) to
this block). By the Schur complement, after shrinking W and for 0 < |s| < eps, Im s >= 0, M_C is invertible and
N_C = M_C^{-1} is bounded by a constant K. It is holomorphic in C.

*Step 3: the outer function.* For |z| > 1 let M'\_C(z) = int (1 - z^{-1}C^{-1}D(k)^{-1})^{-1}dk, N'\_C = (M'\_C)^{-1}. For unitary C,
N'\_C(z) = N_C(1/conj z)^\*. For C in W, M'\_C(z) = M_{C^+}(1/conj z)^\* with C^+ = (C^{-1})^\*, so Lemma 2.1 and Steps 1, 2 hold for M', N' with
the lower half plane, and with the same points z_j(C), because conj(1/z_j(C^+)) is holomorphic in C and equals z_j(C) for unitary C.

*Step 4.* For C in W let Gamma_C consist of the arcs {z_j(C)e^{is}: -eps < s < eps} and of arcs joining their end points close to
the unit circle. Put R(C) = int_{Gamma_C} N'\_C N_C dz/(2 pi i z) - 1, N_C and N'\_C being the continuations from inside and
outside. For unitary C, Gamma_C can be the circle and this is (2.1). On the critical arcs the integrand is, for fixed real s /= 0,
holomorphic in C and bounded by K^2, so the integral is holomorphic in C. On the joining arcs N_C and N'\_C are holomorphic in
(z,C) (Lemma 2.1; M_{C_0} is invertible there since Re M_{C_0} >= 1/2), so the integral depends only on the end points, which are
holomorphic in C. Hence R is holomorphic on W. []

**Proposition 3.2 (full measure).** For both lattices the set G of coins satisfying (i), (ii) of Proposition 3.1 is open and has full
Haar measure.
*Proof.* Open: the critical set of C_0 is finite, critical points of nearby coins are near it, simple and non-degenerate, and different
levels stay different. Null complement: (1) The unitary matrices with a multiple eigenvalue form a semialgebraic set of codimension 3 in
U(d); (k,C) -> D(k)C is a submersion, so the pairs (k,C) with a multiple eigenvalue have codimension 3 in T^2 x U(d) and project
to a null set. (2) Let Y be the set of C for which some critical eigenvector phi vanishes in some channel. At a critical point with a
simple eigenvalue 0 = grad omega = sum_j |phi_j|^2 v_j (|phi| = 1). For d = 3 this forces |phi_j|^2 = 1/3. For d = 4 it gives
|phi_E| = |phi_W|, |phi_N| = |phi_S|, so if a component vanishes then phi lives on {E,W} or {N,S} and C maps this vector to one
with the same support; then a 2x2 off-diagonal block of C is singular, a proper algebraic condition. So Y is null.
(3) Off (1), (2), on the open set of (k,C,lambda), lambda a simple eigenvalue of D(k)C with eigenvector phi of full support, consider
F = grad_k omega in R^2. Under C -> Ce^{iH}, phi changes by an arbitrary vector orthogonal to phi
(H arbitrary Hermitian), so the derivative of sum |phi_j|^2 v_j . e in the direction H is 2 Re<(V.e)phi, delta phi>, V.e = diag(v_j.e).
If it vanishes for all H, (V.e)phi is a multiple of phi, so v_j.e is constant on the support of phi, i.e. on all channels; since
sum|phi_j|^2 v_j = 0 the constant is 0 and e = 0. So 0 is a regular value of F, and by parametric transversality for almost
every C the critical points are non-degenerate. (4) On the open set where (i) holds and all critical phi have full support, the levels
omega_j(C) are locally smooth functions, d omega_j(H) = <phi,H phi>. If two critical points k /= k' have the same level at C, the
differential of the difference is H -> <phi,H phi> - <phi',H phi'>. If it is 0 then phi' = c phi, and D(k)C phi = lambda phi,
D(k')C phi = lambda phi give D(k) = D(k') since phi has full support, a contradiction. So coincidences form a smooth hypersurface. []

Theorem 2 follows: Delta is real-analytic on G (Prop. 3.1), so on a component it vanishes identically or on a null set; and if C_n -> C',
C_n in the component, then Delta(C_n) -> Delta(C') /= 0 by Lemma 2.2.

The complement of G contains hypersurfaces (crossing levels, merging critical points, double eigenvalues of U(k)). For d = 3, G is not connected,
because the number of critical orbits is locally constant on G and takes the values 4 and 6 (4.5). So one simple coin does not settle all components. The rest of the proof deals with the components for d = 3.

## 4. Triangular lattice: every component of the good set reaches one explicit coin

d = 3, C in U(3). r_j = |c_jj|, delta = arg(det C . conj(c_00c_11c_22)), m_ij = |c_ij|^2 (doubly stochastic),
J = m_01-m_10 = m_12-m_21 = m_20-m_02 (row sums = column sums), Sr2 = r_0^2+r_1^2+r_2^2,
f = r_0^2r_1^2+r_0^2r_2^2+r_1^2r_2^2 - 2r_0r_1r_2 cos(delta). By (S1)-(S3), discarding null sets and permuting channels, we may assume
0 < r_0 < r_1 < r_2 < 1, J /= 0, and c_jj = r_j > 0, det C = e^{i delta}. (Multiplication of C by L = e^{ia}D(k_0) from the left or from the right also preserves G and the critical
points up to a shift: D(k)LC and D(k)CL have the same eigenvalues as e^{ia}D(k+k_0)C.)

**4.1 (moduli).** (a) J^2 = (1-Sr2)^2 - 4f. (b) If J /= 0, Psi: C -> (r,delta) is a submersion at C.
*Proof.* (a) Cofactors of a unitary matrix: c_klc_lk = c_kkc_ll - conj(c_jj) det C, {j,k,l} = {0,1,2}; so m_klm_lk = r_k^2r_l^2 + r_j^2 -
2r_0r_1r_2cos(delta). Row and column sums give m_01, m_10 = (1-Sr2+2r_2^2 +- J)/2; multiply out. (b) Take dC = iHC, H Hermitian. A linear
relation sum alpha_j dr_j + beta d delta = 0 for all H reads Re tr(iHCW) + beta tr H = 0 with W = diag(w_j), w_j = alpha_j + i beta/r_j,
i.e. CW - W^\*C^\* = 2i beta. Off the diagonal |c_ij||w_j| = |c_ji||w_i|. If J > 0 then |w_1| = |c_10/c_01||w_0|, |w_2| = |c_21/c_12||w_1|,
|w_0| = |c_02/c_20||w_2| with quotients < 1, so W = 0. J < 0: same. []

Omega := {(r,delta): 0<r_0<r_1<r_2<1, J^2(r,delta) > 0}, J^2(r,delta) defined by (a); it decreases in |delta| on [0,pi]. At delta = 0
J^2 = (1+r_0+r_1+r_2)(1+r_0-r_1-r_2)(1-r_0+r_1-r_2)(1-r_0-r_1+r_2), and the other factors being positive, J^2(r,0) > 0 iff r_1+r_2 < 1+r_0. So
Omega is connected (shrink delta to 0, then a convex set). At r_2 = 1 this product is negative, so a path with J^2 > 0 and
r_0<r_1<r_2 that starts in Omega stays in Omega. {C: r_0<r_1<r_2, r_0>0, +-J > 0} -> Omega is a proper submersion, hence paths in Omega
lift (Ehresmann). Both maps are onto (added on 31 December 2026): Omega is connected, and the two sets are not empty. For the permutation matrix with
c_01 = c_12 = c_20 = 1 we have J = 1, and the derivative of C -> (c_00,c_11,c_22) there is onto C^3; so there are coins near it with 0 < r_0 < r_1 < r_2 and J > 0.
The map C -> C^T changes the sign of J and keeps (r,delta).

**4.2 (critical points).** For unitary U(k)phi = e^{i omega}phi, phi_j' := arg e^{ik.v_j} (sum = 0): det(1-e^{-i omega}D(k)C) = 2i e^{-iX}F,
F = sin X - sum r_j sin psi_j, X = (3 omega-delta)/2, psi_j = (omega-delta)/2 + phi_j', sum psi_j = X - delta. At fixed omega, critical means
F = 0 and r_j cos psi_j = kappa for all j (in the normalisation det C = 1 these are Eqs. (33) and (35) of [K]). Put sigma_j = r_j sin psi_j, S = sum sigma_j = sin X, c = cos X, e_2 = sigma_0sigma_1+sigma_1sigma_2+sigma_2sigma_0. Then
(4.1) r_j^2 = kappa^2+sigma_j^2,   c^2+S^2 = 1,   r_0r_1r_2 e^{-i delta} = (c-iS) prod(kappa+i sigma_j),
and conversely real (kappa,sigma,c) with (4.1) is a critical point, (kappa,sigma,c,S) and -(kappa,sigma,c,S) being the same one. The shift
g: (omega,k) -> (omega+2pi/3, k+k_0), e^{ik_0.v_j} = e^{2pi i/3}, maps critical points to critical points; "critical orbit" = orbit of g;
(4.1) up to sign describes critical orbits. Expanding (4.1):
(4.2) f = (kappa^2-e_2)(3kappa^2-2c kappa-e_2),   J^2 = (c-kappa)^2[(c-kappa)(c+3kappa)+4e_2].
[1-Sr2 = c^2-3kappa^2+2e_2; Re((c-iS)prod) = c(kappa^3-kappa e_2)+S(kappa^2S-sigma_0sigma_1sigma_2); insert in f and in 4.1(a).]
Also F_omega = (3/2)(c-kappa), and the Hessian of F in the angles is sum sigma_j x_j^2 on sum x_j = 0, with determinant e_2 in (x_1,x_2).
If J /= 0 then c /= kappa, so (a double eigenvalue would be a critical point with F_omega = 0) all eigenvalues of all U(k) are simple.
The eigenphases omega_1<omega_2<omega_3<omega_1+2pi are then continuous real functions on T^2 (their sum is constant, so there is no
cyclic monodromy), g maps the graph of omega_i to that of omega_{i+1}, and critical orbits = critical points of omega_1 on T^2.
A critical point is an extremum if e_2 > 0 (index 1; then S /= 0, maximum iff S(c-kappa) > 0), a saddle if e_2 < 0 (index -1), degenerate if
e_2 = 0; then the Hessian has rank 1 (the sigma_j are not all 0), the point is of type A_mu, and its index is -1, 0 or 1, and 0 if mu = 2.

**4.3 (at most six).** For (r,delta) in Omega the Milnor numbers of all critical orbits add up to at most 6; their indices add up to 0.
*Proof.* The second statement is Poincare-Hopf for grad omega_1 on T^2 (finiteness follows from the first). Put w = e^{-3i omega},
x = e^{-i omega}e^{ik.v_1}, y = e^{-i omega}e^{ik.v_2}. Then xy det(1-e^{-i omega}D(k)C) = p(x,y;w) := xyP_0 - wQ_1, P_0 = 1-r_1x-r_2y+e^{i delta}r_0xy,
Q_1 = r_0-e^{i delta}(r_2x+r_1y-xy). Critical orbits correspond to singular points of {p(.;w)=0}, |x|=|y|=|w|=1, with the same Milnor
number (translation at fixed omega). As a polynomial in y, p = x beta y^2+(x alpha-w eta)y-w gamma, alpha = 1-r_1x, beta = e^{i delta}r_0x-r_2,
gamma = r_0-e^{i delta}r_2x, eta = e^{i delta}(x-r_1); so 4x beta p = Y^2-q_w(x), Y = 2x beta y+x alpha-w eta, q_w = (x alpha-w eta)^2+4wx beta gamma. On |x|=1,
beta /= 0. So a singular point (x_0,y_0) of Milnor number mu gives a root x_0 of q_{w_0} of multiplicity mu+1 (q_{w_0}(0) = (w_0 r_1)^2 e^{2i delta} /= 0,
so q_{w_0} is not 0), different ones over the same w_0 have different x_0 (Y = 0 determines y_0), and there
d_w q_w = 4x beta Q_1. Q_1(x_0,y_0) /= 0: otherwise P_0 = 0 too, p(x_0,y_0;w) = 0 for all w, and omega would be an eigenphase at
k(omega), e^{ik.v_1} = x_0e^{i omega}, e^{ik.v_2} = y_0e^{i omega}; going once around this loop omega increases by 2pi, but the omega_i are single-valued.
So the mu+1 roots near x_0 split like (w-w_0)^{1/(mu+1)}, and Disc(w) = disc_x q_w vanishes at w_0 at least to the order of the sum of
the mu over w_0. Disc has degree <= 12 in w. At w -> 0, two roots are x = w xi with (xi+e^{i delta}r_1)^2-4r_0r_2xi+O(w) = 0 and two tend to 1/r_1, so
w^3 | Disc. With t = 1/x, u = 1/w: t^4w^{-2}q_w = (e^{i delta}t(1-r_1t)-u(t-r_1))^2+4ut(e^{i delta}r_0-r_2t)(r_0t-e^{i delta}r_2) has two roots O(u) and two
roots tending to 1/r_1 as u -> 0, so its discriminant is O(u^3) and deg Disc <= 12-3 = 9. If Disc is not 0 the total is <= 6.
The coefficient of w^3 is a non-zero multiple of r_0r_2(r_0r_2-e^{i delta}r_1)(e^{i delta}r_0-r_1r_2)(r_0r_1-e^{i delta}r_2), which vanishes only for
delta = 0, r_0 = r_1r_2. In that case P_0 = (1-r_1x)(1-r_2y), Q_1 = (x-r_1)(y-r_2), w = xyP_0/Q_1 is a product of a function of x and one of y, whose
critical points are the simple roots of x^2-2r_1x+1, y^2-2r_2y+1: four non-degenerate critical points. []

**4.4 (two saddles with sigma_1sigma_2 < 0).** For every (r,delta) in Omega exactly two critical orbits have sigma_1sigma_2 < 0; they are
non-degenerate saddles. *Proof.* |sigma_0|<|sigma_1|<|sigma_2|. Let sigma_2>0>sigma_1. If sigma_0 <= 0, e_2 <= |sigma_0|sigma_2-sigma_2(|sigma_0|+|sigma_1|) < 0; if sigma_0 > 0,
e_2 = -sigma_0|sigma_1|-sigma_2(|sigma_1|-sigma_0) < 0. sigma_1 is never 0. So these orbits are non-degenerate, form an open and closed subset of all
critical orbits over Omega, and their number is constant on the connected set Omega (implicit function theorem, compactness).
Fix r_1<r_2, r_1+r_2<1 and let r_0 -> 0: |kappa| <= r_0, so S -> r_2-r_1 (sign sigma_2>0) and c -> +-(1-(r_2-r_1)^2)^{1/2}; at r_0 = 0,
F = sin X-r_1sin psi_1-r_2sin psi_2 in the coordinates (X,psi_1,psi_2) has non-degenerate critical points there, so there is exactly one critical
orbit near each of the two limits. []

**4.5 (trichotomy).** Normalise the other critical orbits by sigma_1,sigma_2 > 0. If sigma_0 >= 0 they are extrema. Call them *middle saddles* if
e_2 < 0 (then sigma_0 < 0). For (r,delta) in Omega exactly one of the following holds.
(II) there is a middle saddle; then it is unique, there are three extrema, and no degenerate critical point;
(I) no middle saddle and no degenerate critical point; then there are exactly two extrema, the maximum and the minimum of omega_1;
(K) there is a degenerate critical point; then it is unique, and there is no middle saddle.
*Proof.* The orbits with sigma_1sigma_2 > 0 have total Milnor number <= 4 and total index 2. With a middle saddle the remaining ones have total
Milnor number <= 3 and index 3, each index <= 1: three points with Milnor number 1. Two degenerate points would have Milnor
number 2 each, hence index 0 each: impossible. []

**4.6 (bad set).** T := {(r,delta) in Omega: f = 0, 1/r_0 < 1/r_1+1/r_2}. If (r,delta) in Omega is not in K or T, all C over it satisfy (i), (ii) of
Proposition 3.1. *Proof.* Only (ii) is left. Let k /= k' be critical at the same level, D(k)Cu = lambda u, D(k')Cu' = lambda u'.
Critical means sum|u_j|^2v_j = 0, so we may take |u_j| = |u'\_j| = 1. Let A = diag(conj(Cu)) C diag(u), z = conj(u)u' (entrywise). A is
unitary, A1 = 1, A^\*1 = 1, Az =: z' has unimodular entries, prod z'\_j/z_j = det D(k)/det D(k') = 1 and sum z'\_j = <1,Az> = <1,z> = sum z_j. So the
elementary symmetric functions e_1, e_3 and e_2 = e_3 conj(e_1) of z and z' agree, and z' = P_s z for a permutation s. z is not
proportional to 1 (else D(k) = D(k')). So B = P_s^{-1}A fixes 1 and z: B = 1+(e^{it}-1)nn^\*, |n| = 1, n orthogonal to 1 and z; |b_ij| = |b_ji|.
s = 1: J = 0. s = (i k): |a_ii| = |b_ki| = |b_ik| = |a_kk|, so r_i = r_k. Both are excluded. s a 3-cycle: r_j = |e^{it}-1||n_i||n_k| up to
relabelling, so 1/r_j is proportional to |n_{l(j)}|; sum conj(n_j) = sum conj(n_j)z_j = 0 with z not proportional to 1 means that the |n_j| satisfy the
strict triangle inequalities. The symmetry of |b_ij|^2 gives J = +-(1-Sr2), i.e. f = 0. []
K is the image of a 3-dimensional manifold {e_2 = 0} under a smooth map, T lies in {f = 0}; both are null, also their preimages under
Psi. K u T is closed in Omega: K is closed, and a limit of points of T outside T has f = 0 and 1/r_0 = 1/r_1+1/r_2; by 4.7 there is a point of K
over the same r with kappa = 0 = e_2, f = 0, and f(r,.) has at most one zero in [0,pi], so the limit is this point of K (or its conjugate).

**4.7 (fixed r).** Let G(x) = (r_0^2-x)^{-1/2}-(r_1^2-x)^{-1/2}-(r_2^2-x)^{-1/2}, 0 <= x < r_0^2. For sigma_0<0<sigma_1,sigma_2: e_2 = |sigma_0|sigma_1sigma_2G(kappa^2). If G(x) = 0 then
G'(x) > 0 (a = b+c implies a^3 > b^3+c^3); G -> +infinity at r_0^2. So if 1/r_0 > 1/r_1+1/r_2 all (r,delta) in Omega are of type I and not in T; if
equality holds, K occurs only for kappa = 0. Let now 1/r_0 < 1/r_1+1/r_2 and let kappa_\* in (0,r_0) be the zero of G(kappa^2). Middle saddles have
|kappa| < kappa_\*, degenerate points kappa = +-kappa_\*. S(kappa) has S' = kappa G, so 0 < S <= r_1+r_2-r_0 < 1 for |kappa| <= kappa_\*. The two signs of c are exchanged by
(kappa,sigma,c,delta) -> (-kappa,sigma,-c,-delta) (complex conjugation). Take c = -(1-S^2)^{1/2} and let delta(kappa) be defined by (4.1). From
delta = X-sum psi_j, dpsi_j = -dkappa/sigma_j, dX = -(kappa/c)sum dkappa/sigma_j: delta' = -(1-kappa/c)G(kappa^2). Let L = {|kappa|<kappa_\*: J^2(r,delta(kappa)) > 0}.
**Claim.** L is empty or an interval (-kappa_\*,b), delta is increasing on it with values in (0,pi), J^2(r,delta(-kappa_\*)) > 0, and b = kappa_\* or
J^2 = 0 at b. Hence, with delta^- = delta(-kappa_\*), delta^+ = delta(kappa_\*): the points (r,delta) in Omega with 0 <= delta <= pi of type II are those with
delta^- < delta < delta(b), those of type K are delta^- and (if b = kappa_\*) delta^+, all others have type I. If L is empty all are of type I.
*Proof.* On L, (4.2) with e_2 < 0 gives (c-kappa)(c+3kappa) > 0, so c < kappa < -c/3 and delta' > 0. delta = 0, pi do not occur on L: conjugation would give a
second middle saddle. At kappa = +-kappa_\*, e_2 = 0 and (4.1) gives r_0r_1r_2 sin(delta) = S kappa^3+|c|(kappa^2S+|sigma_0|sigma_1sigma_2), positive at kappa_\*. Let (a,b) be a component of L
with delta in (0,pi). If a > -kappa_\*, then J^2 = 0 at a and, J^2(r,.) being decreasing on [0,pi], J^2 < 0 right of a: contradiction. So a = -kappa_\*, and
J^2(r,delta^-) >= J^2(r,delta(kappa)) > 0. In a component with delta in (-pi,0) the same argument gives b = kappa_\*, but sin delta(kappa_\*) > 0: contradiction.
delta^- > 0, because at delta = 0 conjugation would give two degenerate points. If J^2 > 0 at kappa_\* or at -kappa_\*, then L contains points near it; so
delta^+ belongs to Omega only if b = kappa_\*, and if L is empty there are no points of K over r. The branch c > 0 gives the values -delta(kappa). []
On K, (4.2) reads f = kappa^3(3kappa-2c): f > 0 at delta^+; f = kappa_\*^3(3kappa_\*-2|c|) at delta^-. f is increasing in delta on [0,pi].

**Proposition 4.8.** Let r_\* = (1/3,2/3,2/3). Every point of Omega \ (K u T) can be joined in Omega \ (K u T) to points with
r -> r_\* and J -> 0.
*Proof.* By conjugation let 0 <= delta <= pi. Write e for a small positive continuous function on the path.
*Type II.* Coordinates: sigma in Sg = {sigma_0<0<-sigma_0<sigma_1<sigma_2, e_2<0, S<1, 3h<1-S^2}, h = |e_2|, a sign for c = +-(1-S^2)^{1/2}, and
kappa = (c+theta D)/3, D = (c^2-3h)^{1/2}. (4.2) becomes J^2 = (c-kappa)^2(4-theta^2)D^2/3, f = (kappa^2+h)(theta^2-1)D^2/3. (J^2 > 0 forces c^2 > 3h: the maximum of (c-kappa)(c+3kappa) is 4c^2/3.)
So type II is |theta| < 2, and T is theta = +-1. Keep
theta and the sign of c. Sg is star-shaped with respect to 0 and its directions (-a,b,1), b/(1+b) < a < b < 1, form a connected set, so Sg is
connected. (-1/3,2/3,2/3) is in its closure: b = 1-q, a = b/(1+b)+q/4, S = 1-q, q -> 0 (then 3h = 2q/3+O(q^2) < 1-S^2 = 2q-q^2). Along this path c, D, kappa -> 0, so
r -> r_\*, J -> 0. A middle saddle is present all the time, so K is avoided.
*Type I*, cases:
(B1) 1/r_0<1/r_1+1/r_2, L not empty, delta > delta^+. Lower delta to delta^+ +e (f > 0 there, so T is avoided). The point delta^+ is given by sigma with
e_2(sigma) = 0, c = -(1-S^2)^{1/2}, kappa = theta c, and J^2 = c^4(1-theta)^3(1+3theta) > 0, so -1/3 < theta < 0. Keep theta and move sigma = l(-b/(1+b),b,1), 0<b<1, S < 1,
to b -> 1, S -> 1. Then r = (kappa^2+sigma^2)^{1/2} -> r_\*, J -> 0, and along the path f > 0 on K and (r,delta^+ +e) has type I.
(B2) same, but delta < delta^- and f(r,delta) > 0. Raise delta to delta^- -e; f stays positive, so f = kappa^3(3kappa-2c) > 0 at delta^-, i.e. kappa = theta c with 2/3 < theta < 1. Keep
theta and move sigma as in (B1), with the points (r,delta^- -e).
(B3) 1/r_0 >= 1/r_1+1/r_2. After a small change of r_0 the inequality is strict; lower delta to 0. The set {r_0<r_1<r_2, r_1+r_2<1+r_0,
r_0 < r_1r_2/(r_1+r_2)} is convex (r_1r_2/(r_1+r_2) is concave) and r_\* is in its closure; go straight to r_\*, delta = 0. There are no points of K, T.
(B4) 1/r_0<1/r_1+1/r_2, f(r,delta) < 0. Then delta < delta^- or L is empty, since f > 0 for delta >= delta^+. Lower delta to 0: f decreases, the type stays I.
At delta = 0 all points are of type I (4.7), and f = 2r_0r_1r_2(g-1), g = (r_0r_1/r_2+r_0r_2/r_1+r_1r_2/r_0)/2; so g < 1. Scale r -> l r, l < 1 small (g is
homogeneous of degree 1), then lower r_0 to slightly below r_1r_2/(r_1+r_2), where g = (r_1^2+r_1r_2+r_2^2)/(r_1+r_2) < 1; g is convex in r_0, so g < 1
on the way. Continue with (B3).
(B5) 1/r_0<1/r_1+1/r_2, f(r,delta) > 0, L empty (all points over r have type I).
 If g(r) >= 1, make g(r) > 1 by a small scaling (if L becomes non-empty use (B1), (B2)) and lower delta to 0. Write r_j = t/sin A_j, A_0>A_1>A_2>0,
A_0+A_1+A_2 = pi. The conditions r_1+r_2<1+r_0, g > 1 are 1/(cot A_0+cot A_1+cot A_2) < t < 1/(csc A_1+csc A_2-csc A_0). This interval is not empty, because
csc A-cot A = tan(A/2) and cot(A_0/2) = tan((A_1+A_2)/2) > tan(A_1/2)+tan(A_2/2). So the set is connected; for A_1, A_2 -> 0, A_1/A_2 -> 1
both bounds are ~ 2A_2/3 and r -> r_\*. At delta = 0 type K does not occur and T is g = 1.
 If g(r) < 1, lower delta to delta_T+e, cos(delta_T) = g(r). On T put a_j = r_j^{-2}/sum r_i^{-2} (so a_0>a_1>a_2, sum a_j = 1), E = a_0a_1+a_0a_2+a_1a_2 > 1/4, and
r_j = h(a_0a_1a_2/a_j)^{1/2}. Then g = h/2, Sr2 = h^2E, and (4.1) is solved by sigma_j = h(1/2-a_j), S = h/2, c = -(1-h^2/4)^{1/2}, kappa = +-(h/2)(4E-1)^{1/2}:
two extrema (e_2 = kappa^2 > 0, S > 0), with c-kappa of the same sign if h^2E < 1. (r,delta_T) lies in Omega and has type I, i.e. one maximum and one
minimum, so h^2E > 1 there (h^2E = 1 would mean J = 0). T_+ = {(a,h): a_0>a_1>a_2>0, sum a_j = 1, sum a_j^2 < 1/2, E^{-1/2}<h<2} is connected, and a -> (4,1,1)/6, h -> 2 gives r -> r_\*, J^2 =
(1-h^2E)^2 -> 0. Follow such a path in T_+, shifted to delta_T+e. As long as the path in T_+ does not meet K, the type is I and f > 0. If it
meets K, the first time is at a point of K with f = 0, hence at delta^-, not delta^+; slightly before, L is not empty, the type is I and f > 0, so
(B1) or (B2) applies. []

## 5. The coin C_\* and a certificate that R(C_\*) is simple

C_\* = (1/3)[[1,2,2],[2,-2,1],[2,1,-2]] = 2nn^T - 1, n = (2,1,1)/sqrt(6).

**5.1 (regular levels).** The critical points of C_\* lie at levels z with z^3 = +-1 only. *Proof.* C_\* has r = r_\*, delta = 0, J = 0; (4.1), (4.2) do
not need J /= 0. sigma_1 = +-sigma_2. If sigma_1 = -sigma_2, (4.1) gives kappa+i sigma_0 = (1/3)e^{iX} and S = sigma_0 = sin X, so sin X = 0. If sigma_1 = sigma_2 = s: the imaginary
part of prod(kappa+i sigma_j) = (4/27)e^{iX} gives s(2kappa^2-8/27)+sigma_0(2kappa^2-16/27) = 0; with y = 27kappa^2, squaring:
(3-y)(8-y)^2 = (12-y)(4-y)^2, i.e. 19y^2 = 20y^2, y = 0, so s = +-2/3, sigma_0 = -+1/3, sin X = +-1. X = 3 omega/2 mod pi in both cases. []
By Lemma 2.2, R is continuous at C_\*.

**5.2 (density).** In this subsection omega denotes the argument of z: z = e^{i omega}, x = 3 omega in (0,pi), tau = tan(x/2), z e^{ik.v_j} = e^{i phi_j}, t_j = tan(phi_j/2), sum phi_j = x. By Sherman-Morrison,
(1-zU(k))^{-1} = (1+zD)^{-1} + (i/2)(n_jn_l(1+it_j)(1-it_l))\_{jl}/g, g = sum n_j^2t_j. So spectral points are g = 0 with eigenvector phi^\_j = n_j(1+it_j),
|phi^|^2 = 2 dg/d omega, and rho = (1/4pi) int delta(g) phi^ phi^^\* dphi_1dphi_2. With s = t_1+t_2, p = t_1t_2, t_0 = (tau(1-p)-s)/(1-p+tau s): g = 0 iff
1-p = s(4-tau s)/(4tau+s); then t_0 = -s/4, t_{1,2} = (s+-Y)/2, Y^2 = (s^3+12s-16tau)/(s+4tau), and collecting the Jacobians
(dphi_j = 2dt_j/(1+t_j^2), dt_1dt_2 = ds dY/2, (1+t_1^2)(1+t_2^2) = (1-p)^2+s^2, 1+t_0^2 = (1+tau^2)((1-p)^2+s^2)/(1-p+tau s)^2)
  rho = (24/pi) sum_{+-} int_{Y^2>0} phi^ phi^^\* dmu,   dmu = ds/(|s|(16+s^2)Y).
The exchange of channels 1, 2 commutes with C_\*, so R splits into the odd line (e_1-e_2)/sqrt2 and the even block span(e_0,(e_1+e_2)/sqrt2). The odd
component of phi^ is iY/sqrt(12), the even one is (sqrt(2/3)(1-is/4), (1+is/2)/sqrt3), so
(5.1)  rho_odd = (4/pi) int Y^2 dmu,   det rho_even = (288/pi^2)(m_0m_2-m_1^2),  m_k = int s^k dmu.
(Check: numerically the mean of rho over the circle is the identity, as it must be; code/szego.py.)

**5.3 (inequalities).** (In 5.3 and 5.4, S is the lower bound in (5.2), m_1, m_2 are the coefficients of log det M, and dm is the normalised measure on the
circle; the moments m_k of 5.2 are not meant.) B := 1-A^\*A = N^\* rho N on an invariant block of size m; det(1-R)^{1/m} >= int det(B)^{1/m} dm (concavity of det^{1/m}),
det B = det rho |det N|^2. det M has no zero in the disc and det M(0) = 1; let log det M = m_1w+m_2w^2+..., w = z^3. For a trigonometric
polynomial pi(x) = 1+2c_1cos x+2c_2cos 2x >= 0, Fatou (log|det N| is bounded above) gives int pi log|det N| dm >= -(c_1m_1+c_2m_2).
Jensen with the weight pi:
(5.2)  det(1-R_even) >= S^2,  log S >= (1/2)int pi log det rho_even - c_1m_1 - c_2m_2 - int pi log pi;   1-R_odd >= exp int log rho_odd.
Also R >= R_60 := sum_{n<=60} a_n^\*a_n, an exact rational matrix.

**5.4 (numbers).** `code/cert_cstar.py` (output `code/cert_cstar.out`) uses integers for R_60, m_1 = 4/9, m_2 = 8/81, and Arb balls for the
integrals, with c_1 = 3/16, c_2 = -1/8. m_0m_2-m_1^2 = (1/2)int int (s-s')^2 dmu dmu' and int Y^2dmu are monotone in the density, so on each cell of a
grid in s_0 (the real root of s^3+12s = 16tau, called z in the script) the density is replaced by a lower bound valid on the cell; the tail
s_0 >= 16 is estimated analytically. Details: put s = s_0+v^2 for s > s_0 and s = -u, u = 4tau+v^2, for s < -4tau. Then
  dmu = 2(s+4tau)^{1/2} dv/(s(16+s^2)(s^2+s s_0+s_0^2+12)^{1/2}),  resp.  dmu = 2v^2 dv/(u(16+u^2)(u^3+12u+16tau)^{1/2}),
  Y^2dmu = 2v^2(s^2+s s_0+s_0^2+12)^{1/2}dv/((s+4tau)^{1/2}s(16+s^2)),  resp.  Y^2dmu = 2(u^3+12u+16tau)^{1/2}dv/(u(16+u^2)),
and with A_j, B_j = int v^{2j} dmu over the two parts and H = s_0+4tau
  m_0m_2-m_1^2 = (A_0A_2-A_1^2)+(B_0B_2-B_1^2)+H^2A_0B_0+2H(A_1B_0+A_0B_1)+A_2B_0+2A_1B_1+A_0B_2.
The density of A and the density of B divided by v^2 are decreasing in v, so on a v-cell the value at the right end point is a lower bound; the other two
densities are bounded below by ball arithmetic over the cell. s_0 enters as a ball containing the whole s_0-cell. Cells: v in [0,1/512], then ratio 1.012 up
to 64, the rest is dropped; s_0 in [0,1/64], then ratio 1.006 up to 16. Tail: keep only s > s_0 and put s = s_0(1+v'^2); since 4tau >= s_0^3/4, the
integrals scale to det rho_even >= V s_0^{-2}, rho_odd >= V' s_0^{-2} with explicit constants V, V', and s_0^3 <= 16tau <= 32/(pi-x). Result:
  R_odd >= 0.22708, lambda_max(R_even) >= 0.43254;  int pi log det rho_even >= -0.53829, int log rho_odd >= -0.32642, S >= 0.67163.
Since (1-lambda_max)(1-lambda_min) >= S^2 on the even block: lambda_min(R_even) <= 1-S^2/(1-0.43254) <= 0.2051 and R_odd <= 1-e^{-0.32642} <= 0.2785. So
**the eigenvalues of R(C_\*) are <= 0.2051, in [0.2270,0.2785], >= 0.4325: R(C_\*) is simple.** (Floating-point values: 0.0610, 0.2273, 0.4328.)

## 6. Proof of Theorem 1

Let Sigma be the union of {r_j = 0}, {r_i = r_k}, {J = 0} and the preimages of K u T (for all orders of the r_j). It is closed (4.6),
semialgebraic (K and T are projections of semialgebraic sets) and null, and R is real-analytic off Sigma (4.6, Prop. 3.1). Let G_1 be a component of U(3) \ Sigma; after a permutation (S3) r_0<r_1<r_2 on G_1. Take C in G_1.
By 4.8 and path lifting (4.1) there are C_n in G_1 with r(C_n) -> r_\*, J(C_n) -> 0. Let C_n -> C' along a subsequence. The numbers r_j, J
determine all |c_ij|, so 3|C'| = [[1,2,2],[2,2,1],[2,1,2]]. Make the first row and column of 3C' positive by diagonal unitaries: orthogonality of
rows 0, 1 reads 2+4e^{ia}+2e^{ib} = 0, so e^{ib} = 1, e^{ia} = -1; same for rows 0, 2. So C' = D_1C_\*D_2, and R(C') = D_2^{-1}R(C_\*)D_2 is simple by
Section 5; R is continuous at C' (5.1, S1, S2). So Delta(C_n) /= 0 for large n, Delta is not identically 0 on G_1, and its zero set in G_1 is
null. There are at most countably many components. []

## 7. The four tabulated doublings of the source

**Lemma 7.1.** Let W be unitary or antiunitary with WP = PW and WUW^{-1} = mu U, |mu| = 1. Then R commutes with W_0 = W|\_{ran P}.
(W_0a_nW_0^{-1} = mu^n a_n or its conjugate version.) The eigenvalue doubles if such W_0 act irreducibly on a plane.
1. *Grover, square* (C = |1><1|/2-1). All permutations of channels commute with C; the symmetry group D_4 of the lattice acts, and
   C^4 = 1 + 1 + (plane spanned by E-W, N-S). One eigenvalue of multiplicity at least two; that the other eigenvalues are different from it is
   numerical (also in items 2 and 3).
2. *Grover, triangular.* S_3 acts, C^3 = 1 + 2-dimensional. One eigenvalue of multiplicity at least two.
3. *Fourier, square*, C_jk = i^{jk}/2, order E,N,W,S = 0,1,2,3 (rotation g by 90 degrees sends channel j to j+1). With Pe_j = e_{j+1}, D = diag(i^j):
   PCP^{-1} = iD^{-1}CD^{-1}. (S3) gives R(PCP^{-1}) = PR(C)P^{-1}; (S1), (S2) and D^{-2} = diag(1,-1,1,-1) = D(k_0), k_0 = (0,pi), give
   R(iD^{-1}CD^{-1}) = DR(C)D^{-1}. So R commutes with W_0 = D^{-1}P, W_0^4 = -1, with the four eigenvalues e^{i pi(2m+1)/4}. The reflection
   I: j -> -j (N <-> S) also commutes with C and R, and I W_0 I = -i W_0^{-1}, so I maps the eigenline of l to that of -i conj(l):
   it exchanges e^{i pi/4} and e^{5i pi/4} and fixes the two others. One eigenvalue of multiplicity at least two. (A "magnetic" symmetry: W is a
   lattice rotation combined with a phase that is not a symmetry of the coin alone.)
4. *C_0^3* (the coin C_Rec of [K, Eq. (38)], where it is shown that the walk is quasi one-dimensional): Ce_0 = (e_1+e_2)/sqrt2, Ce_1 = (e_1-e_2)/sqrt2, Ce_2 = e_0. For x = av_1+bv_2 the number q = b-1_{channel 2} (channel 0: q = b) is conserved, so
   the walk is a family of two-state walks on the line in the variable a; channel 1 is the right mover (1 time step), channel 2 followed by
   0 the left mover (2 steps). With t = z^3, the reflection amplitude F of a half line satisfies, for u = tF, u^2-sqrt2(1-t)u-t = 0,
   u = (1-t-(1+t^2)^{1/2})/sqrt2. e_0, e_1 at the origin are the two inputs of one node; after the node the right output returns only as
   left mover and the left output only as right mover, both with amplitude +-F times a power of z. So R = |F|\_2^2 1 on span(e_0,e_1),
   |F|^2 = (1/2)(1+sum_{k>=1} binom(1/2,k)^2) = 2/pi. The state e_2 is alone in its sector: A = -u^2/t, |u^2|^2 = 8/pi-2. So R(C_0^3) =
   (2/pi)1_2 + (8/pi-2): the doubling is the known scalarity of the return operator of two-state walks on the line (Section 4.1.3 of [BGVW]).
5. *C_F^3* (the Fourier coin of Figure 4 of the source, not in its table; added after the audit): C = (w^{jk})/sqrt3, w = e^{2 pi i/3}. With D = diag(1,w,w^2):
   PCP^{-1} = wD^{-1}CD^{-1}, so R commutes with W_0 = D^{-1}P, W_0^3 = 1, with eigenvalues 1, w, w^2, and with I: j -> -j; I W_0 I = w^{-1}W_0^{-1}, so I
   exchanges the eigenlines of 1 and w^2: an eigenvalue of multiplicity at least two (numerically 0.1895, 0.1895, 0.5086).
The table of the source contains finite-time values (sums over about 105 steps, cut to four digits); this is why it has 0.5462 and not 8/pi-2 = 0.5465.
The explanations of the four rows were first given, unaudited, in the project's scout report of 5 December 2026; [E, Section 8] has proofs.
So the doublings express symmetries (1-3) or a hidden reduction to one dimension (4). By Theorem 1 no such reason exists for almost every coin
on the triangular lattice. Comparison with [E, Section 8], which I had read: the symmetries in 1-3 are the same as there (3 is proved here from
(S1)-(S3) instead of an explicit operator on l^2; the plane is span(E+W, N-S)); 4 is proved here with reflection amplitudes of half lines, there by
computing the free return matrix; the values agree. `code/check_doublings.py` checks the commutation relations exactly for the finite-time operators
and compares 4 with a direct propagation.

## 8. Square lattice: what is proved, and where the proof stops

(State of 29 December 2026. `SQUARE-LATTICE.md` proves the statement that is missing in 8.3. Added on 30 December 2026.)

**8.1.** [E, Theorem 1] gives a coin C_sq in U(4) for which R has four different eigenvalues with gaps > 3/100, and [E, end of Section 7] shows
that only finitely many levels of C_sq are critical. With Theorem 2: *R(C) is simple for almost every C in every component of G whose closure
contains C_sq.* This uses [E, Theorem 1], which I have read but not re-computed; Theorem 1 above does not use [E].

**8.2 (finite time).** Let R_N(C) = sum_{n<=N} a_n^\*a_n. There is N_0 such that for almost every C in U(4) all R_N(C), N >= N_0, are simple; also R_2(C) is
simple for almost every C. *Proof.* R_N is a polynomial in the entries of C and conj C and U(4) is connected, so the discriminant of R_N is identically
zero or non-zero almost everywhere. R_N(C_sq) -> R(C_sq), which is simple by [E]; so the first case is excluded for N >= N_0. R_2 = C^\* L C with
L = diag(|c_WE|^2,|c_EW|^2,|c_SN|^2,|c_NS|^2) in the order E, W, N, S. [] The first statement also holds on the triangular lattice, with C_\* in place of C_sq. This says nothing about the limit N -> infinity.

**8.3 (the gap).** What is missing for U(4) is exactly this: *for every connected component of G in U(4), one coin in the component (or in its closure, with
almost every level regular) for which R is simple.* The complement of G contains hypersurfaces where two critical levels cross, where two critical points
merge, or where U(k) has a double eigenvalue, and numerically coins with 16, 20, 24, 28 and 32 critical points occur, so that G has several components. Lemma 2.2 gives continuity of R across such a wall, but I see no unique continuation:
when two levels cross, N has two logarithmic singularities that merge, and a formal calculation (not used here) gives a term of order t/log^4|t| in the
distance t to the wall. For d = 3 the difficulty is removed by Proposition 4.8, which moves every component to the same coin C_\*. For d = 4 the
moduli space has dimension 10 instead of 4, and I found neither a list of the components nor a coin that all of them approach. I also found no symmetry or
other reason that would force a double eigenvalue on an open set of U(4); numerically 60 random coins of U(4) and 60 of U(3) are simple (project scout report of 5 December 2026), and so are 394 Haar coins
of U(4) in the audit (sums over 200 steps); this is not a proof.

## 9. What this does and does not settle

Settled: on the oriented triangular lattice (the "hexagonal" lattice of [BGVW]) R(C) has simple spectrum for Haar-almost every C in U(3). So the doubled
eigenvalues in the two hexagonal rows of the table are exceptional; they come from a symmetry or a conserved quantity (Section 7) that almost no coin has.
Not settled:
- the same statement for U(4) on the square lattice (8.3), although it holds on some components of G and for all large finite times (settled in `SQUARE-LATTICE.md`; added on 30 December 2026);
- which coins are exceptional. Theorem 1 gives no information on a given coin, nor on coins in Sigma (for instance J = 0, which contains all real
  symmetric coins), and no lower bound for the gaps;
- other lattices and other walk classes. For two-state walks with constant coin and steps +1, -1 on the line the statement is false: there R is a multiple
  of the identity for every coin ([BGVW], Section 4.1.3). For other steps this is not so: for steps +2, -1 and C = [[0,1],[1,0]], R = diag(1,0).

## 10. References and computations

- [BGVW] J. Bourgain, F. A. Grunbaum, L. Velazquez, J. Wilkening, Quantum recurrence of a subspace and operator-valued Schur functions, Comm. Math. Phys. 329
  (2014) 1031-1067 (refereed); read in the version arXiv:1302.7286v1: Section 4.1.3 (constant coin on the line), Section 4.2 (table, question).
- [E] L. Eriksson, Open sets of coins with simple site-return spectra on the square and oriented triangular lattices, AIRR ARR-2026-1SP3Q8Q68P8RQBSG v1,
  15 December 2026 (listed there as "Resolution of the universal-doubling reading of Bourgain P303 on square and oriented triangular lattices"): working paper, not peer reviewed; according to the paper its arithmetic core is checked in Lean (I did not replay it). It proves the existence of open sets of
  simple coins on both lattices and says explicitly that it makes no assertion of almost sure simplicity. Used here only in Section 8. Our Lemma 2.2 is its Lemma 3.
- [K] B. Kollar, M. Stefanak, T. Kiss, I. Jex, Recurrences in three-state quantum walks on a plane, Phys. Rev. A 82, 012303 (2010), arXiv:1005.0688v2: the lattice and
  the walk, the equations of the critical points, and the coin C_Rec = C_0^3.
- Standard facts used without reference: Poincare-Hopf, Sard and parametric transversality, Ehresmann's fibration theorem, the Morse lemma with
  parameters, Fatou and Jensen, concavity of det^{1/m} on positive matrices.
- `code/cert_cstar.py` (needs `code/exactR.py` and python-flint 0.9.0; about 4 s), output `code/cert_cstar.out`: the certificate of Section 5. **Part of the proof.**
- `code/check_identities.py`, output `.out`: exact symbolic check of (4.2), of the discriminant facts in 4.3, of the formulas in 4.7, 4.8, 5.1, 5.2, 7.4. Check only.
- `code/check_geometry.py`, output `.out`: numerical check of 4.4, 4.5, 4.7 on 3000 random coins. Check only.
- `code/check_paths.py`, output `.out`: numerical test of Proposition 4.8. For 300 starting points covering all cases the path of the proof is built, and at
  57354 samples the critical levels are computed independently as roots of Disc(w)/w^3; their number is constant and they stay different. Check only.
- `code/check_doublings.py`, output `.out`: Section 7. Check only.
- The proof of Theorem 1 uses only that v_1, v_2 are linearly independent and v_0 = -v_1-v_2.
