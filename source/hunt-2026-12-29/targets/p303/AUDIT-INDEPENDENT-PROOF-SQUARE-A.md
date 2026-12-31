*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is `INDEPENDENT-PROOF-SQUARE.md`, Parts 0 to 3 and 9. The report lists twelve points of version 1. F1 and F2 add a few lines to two proofs, F3 to F12 are missing half-sentences and slips. An addendum is about version 2, the final version of the author, who has repaired F2, F11, a part of F6 and the remark on Section 5.3 himself. All other points, and two remarks of the addendum, are carried out in the published version. sha256 of the original report: `ca9f964988142d80f81880617530263097fe3cb0a23f7889bb8089521cbacbe1`.*

# Audit by auditor A: Parts 0 to 3 of "Coined quantum walks on Z^2: the site return operator has four different eigenvalues for almost every coin"

30 December 2026. Final version. Report on Parts 0, 1, 2 and 3, and on the use of these parts in Parts 4 to 9.

## 1. Object and independence

- Complete text (version 1): 101948 bytes, sha256 **eba5b190c5b00cf1759875d0a9322ffe027b299258e53cfe536d91262f422f84**.
- Version on which the audit of Parts 0 to 3 was made: an earlier version that ended with Part 3, 35641 bytes, sha256 56f3a53daa9c7da517f5dfc2b98de7fa5d64cbb93aae501d9074701b7074f120. The first 35641 bytes of the complete text have the same sha256. So Parts 0 to 3 of the complete text are byte for byte the audited version; there is no changed passage. (A still earlier version with Parts 0 to 2, sha256 ec4ef781..., is the first 25589 bytes of the same text.)
- I opened no other text on the question: no other text on Problem P303, not the working notes of the author, not the proof in the public repository, no report of other agents that worked for the author. Read besides the text: Bierstone-Milman 1988 in the open numdam version. The verdict on Parts 0 to 3 was fixed (and written to my notes) before I opened Parts 4 to 9.
- Nothing was filled in from another text. Where I filled something in myself, it is said so (F1 to F12).

## 2. Verdict

**Parts 0 to 3 as a whole: VALID WITH MINOR FIXES.** I found no gap. Two places (F1, F2) need a few more lines in a proof; both repairs are complete and given below. The other findings are half-sentences and slips without influence on a later statement.

| Item | Verdict | Findings |
|---|---|---|
| Part 0: (0.1), (0.2), (0.3), covering, energy mod pi, (i)-(iv), (S1)-(S5) | VALID | F5 (wording), F11 |
| Part 1: definition of W, W open, full support in W | VALID | - |
| Lemma 1.1 | VALID | - |
| Lemma 1.2 | VALID | - |
| Lemma 1.3 | VALID WITH MINOR FIXES | F1 |
| Proposition 1.4 | VALID WITH MINOR FIXES | F1, F3 |
| Remark 1.5 | VALID WITH MINOR FIXES | F4 |
| Theorem 1 | VALID WITH MINOR FIXES | F2 (and F1) |
| Lemma 2.1, definition of a Dirac point | VALID | F6 |
| 2.2, formulas (2.1)-(2.4) | VALID | - |
| Lemma 2.2, completeness of (z1)-(z5) | VALID | - |
| Lemma 2.3 | VALID | F6 |
| 2.4, (2.5), classes (A), (B), (C0), (C0') | VALID | F12 (wording) |
| Lemma 2.4 (a), (b), (c), (d) | VALID | - |
| Lemma 2.5 | VALID | - |
| Proposition 2 | VALID | F7 |
| 3.1, 3.2 (second Dirac point) | VALID | F8, F9 |
| 3.3 (further critical point) | VALID | F9 |
| Lemma 3.4 | VALID | - |
| Lemma 3.5 | VALID | F10 |
| 3.6, Proposition 3 | VALID | F11 |
| Use of Parts 0-3 in Parts 4-9; logic of Part 9 | VALID | Section 7 |

## 3. Findings

**F1. Lemma 1.3 (and its use in Prop. 1.4): holomorphy of G in C. Minor; repair complete.**
Place: "this part of the integral is holomorphic", and in Prop. 1.4 "The discs may depend analytically on C; this does not matter in Lemma 1.3".
What is missing: the chain Phi_eta(T^2 \ union int B_j) depends on C. If Phi_eta(k;C) is only *smooth* in C, as the lemma allows, the outer integral is holomorphic in s but in C only smooth: its boundary curves Phi_eta(∂B_j; C) move, and by Stokes the integral depends on them. Analyticity in C is used in Theorem 1 and everywhere in Parts 5 and 6.
Corrected text. Add to the hypotheses of Lemma 1.3: "the boundary curves beta_j(theta;C) = Phi_eta(∂B_j(C);C) are, for fixed eta and theta, holomorphic in C near C_0 (for instance independent of C)". Add to the proof: "Let Gamma_0 be the outer chain for C = C_0. 1-e^{is}D(k)C is invertible for k in a complex neighbourhood of Gamma_0 and (s,C) near (s_0,C_0). For C in U(4) near C_0 the outer chain Gamma_C can be deformed in this neighbourhood to Gamma_0 together with the strips (1-t)beta_j(theta;C_0)+t beta_j(theta;C), 0<=t<=1. By Stokes the integral over Gamma_C is the integral over Gamma_0 plus or minus the integrals over these strips. The former has an integrand holomorphic in (s,C) on a fixed chain; the latter are integrals over the fixed square {(t,theta)} of functions holomorphic in (s,C)."
In Prop. 1.4 the hypothesis holds: with the inverse k(y;C) of the Morse coordinates, beta_j = k((r cos theta, r sin theta);C) for an extremum and beta_j = k((r cos theta,(1+i eta) r sin theta);C) for a saddle, and k(y;C) is holomorphic in (y,C). The same holds for the chains used in 5.2.

**F2. Proof of Theorem 1: the splitting must move with C. Minor; repair complete.**
Place: "P_F a_1 P_F, P_F a_1, a_1 P_F are O(sigma) at C=C_0; ... In the decomposition Cu_1 + F, M = [[d_1|u_1|^2 l+O(1), O(1)],[O(1), D_0+O(sigma l)]] ..., uniformly for C in a complex neighbourhood of C_0."
What is wrong: with F = u_1(C_0)^⊥ fixed, for C ≠ C_0 one has P_F a_1(omega_1(C),C) ≠ 0, of size |C-C_0|. So the off-diagonal blocks contain O(|C-C_0|) l and are not O(1), and the lower block is not D_0+O(sigma l).
Corrected text. "Let P_1(C) be the Riesz projection of 1 for T_1(C)C at the critical point x_1(C), continued holomorphically to complex C near C_0. By (1.5) and the identity theorem a_1(omega_1(C),C) = delta(C)P_1(C), delta holomorphic, delta(C_0) = d_1|u_1|^2 ≠ 0. Put X(C) = [P_1(C)P_1(C_0)+(1-P_1(C))(1-P_1(C_0))]X_0 with X_0 unitary, X_0e_1 parallel to u_1(C_0). X is holomorphic and invertible near C_0 and X^{-1}P_1(C)X = |e_1><e_1|. So a_1(omega_1(C)+sigma,C) = X(delta(C)|e_1><e_1|+O(sigma))X^{-1} and
 X^{-1}M X = [[delta(C) l+O(1), O(1)],[O(1), D(C)+O(sigma l)]], D(C) = D_0+O(|C-C_0|), Re D_0 >= 1/2,
uniformly for C in a complex neighbourhood of C_0. The lower block has a bounded inverse, the Schur complement on e_1 is delta(C) l+O(1), and |l| is large for |sigma| <= r. So |N| is bounded." For N^# use omega_1(C~) = conj(omega_1(C)), so that N^#(omega_1(C)+sigma,C) = N(omega_1(C~)+sigma,C~)^\*.
(In 6.1/6.3 of the complete text the splitting is chosen t-dependent, V(t), F(t), i.e. correctly.)

**F3. (1.4): branch of the logarithm not stated. Cosmetic.** Add: "log is the branch on Im > 0 which is real for s > omega_j, 0 <= arg <= pi". (It is the branch used later: l_1 = log|s| + i pi for s < 0, 6.2.)

**F4. Remark 1.5: cycle for a maximum. Cosmetic.** For a maximum E = omega - y_1^2 - y_2^2, so {E = s} is y = sqrt(-s')(cos theta, sin theta), not sqrt(s')(...). With this cycle the stated form -1/2 d theta is correct. No later statement is affected: (6.3) needs only that the mean of kappa_a kappa_b over the vanishing cycle is (s-omega)(H^{-1})\_ab + ..., which is correct for all three types, and Remark 1.5 is used literally only for saddles (8.4).

**F5. 0.4: "with the same type". Cosmetic.** (iv) sends E(kappa) to -E(-kappa), so H to -H: minima and maxima are exchanged. "Same type" has to be read as simple / nondegenerate / saddle or extremum / fold / Dirac. The text uses it in this sense (beginning of Part 5).

**F6. 2.1 and 2.3, Dirac points. Cosmetic.** (a) "one (hence each) balanced ray of the kernel is regular": regularity depends only on the form det on the kernel, but "regular" was defined for points of X, i.e. for full support; the second balanced ray could lack full support only for coins of (z1). (b) "then u_1,u_2 span ker(1-T_1C)": one has to exclude dim ker >= 3. If u is balanced of full support and dim ker >= 3, then ker ∩ u^⊥ has real dimension >= 4 and the two real equations Re<v,Z_a u> = 0 have a solution v ≠ 0; so x is not regular.

**F7. End of the proof of Prop. 2: "the folds have dimension 15 (one condition on K in 2.2)". Cosmetic.** That is the dimension of the set of points of X; for the coins use Lemma 2.3(iii) ({g=0} is a hypersurface of U(4)) and the existence of one fold, e.g. K_11 = K_22 = 1, K_12 = -1+i, K_31 = i, K_32 = 0: then e is proportional to (b^,a^) and q_3 = -(1/2)a^^2 b^^2 ≠ 0. (The complete text has an explicit fold coin in 8.2.)

**F8. 3.2: "Then y = i tan(Theta/2)x". Cosmetic.** Meaningless if some theta_m ≡ pi. Only x = -i cot(Theta/2)y is used, which is defined for m not in 𝔪. For the last line: the identity H_D = 0 follows also if w_1 = 0 or w_2 = 0, i.e. if sin of a half sum vanishes: with A+B ≡ A'+B' mod pi use sin(A+B) = sinA sinB(cotA+cotB), cos(A+B) = sinA sinB(cotA cotB-1) and cross-multiply.

**F9. 3.1/3.3. Cosmetic.** That F contains exactly two balanced rays follows from the signature (1,1) of Pi^⊥ (its two null lines N_1,N_2); it could be said that they have full support by (g2). The requirement "contain a balanced vector" in the definition of 𝒢 follows from (g1).

**F10. Lemma 3.5(i): why h''' = 0. Cosmetic.** At a degenerate critical point with simple eigenvalue and rank H = 1, h''' (for fixed e,n, near a given point of S) is the third derivative of E in the direction of ker H up to a non-zero factor, all other terms containing H t = 0. So h''' = 0 iff q_3 = 0.

**F11. 3.6: (S3), (S4) for subsets of 𝒫. Cosmetic.** (S3), (S4) are for relatively compact subsets of Euclidean spaces. Use the embedding p -> (T,P_𝔈,Phi(p)); then 𝒫_H, 𝒪, the set of pairs (p,e') are bounded semialgebraic sets. Components of 𝒪 are, by (S2), semianalytic, which is enough: for a stratum Y the closure of its image is the image of its closure, so of dimension <= dim Y. "Dimension <= 13 in 𝒫_H" and "in U(4)" are the same, because Phi is an injective immersion on 𝒫_H.

**F12. 2.4. Cosmetic.** "Each class has dimension 15" is the dimension of the manifold of data (13-2+4); it is used as an upper bound. In (1.2) add "s near s_0" (1-e^{i(s-E_j)} vanishes also for s ≡ E_j mod 2 pi; both are near s_0, so only s = E_j matters).

## 4. What was checked, line by line

The letters (b) to (i) are groups of questions.

**Part 0.** (0.1): the identity for contractions, Re M >= 1/2, |N| <= 2. (0.2): both renewal equations M = 1+Ma = 1+aM, N = 1-a, Parseval for a in H^2; constants. (0.3): D(k+(pi,pi)) = -D(k). The covering (k,omega) -> T and T_E T_W = e^{2 i omega}; energy mod pi. ∂E = -<u,Zu>/|u|^2. Symmetries (i)-(iv). (S1)-(S4) compared with Bierstone-Milman (Theorem 1.5, Corollary 1.8 and the lines after it, Corollaries 2.7, 2.11, Remark 2.12, Lemma 3.6): quoted correctly. The *selection* after (S4): pi(X) is a finite union of images of immersed pieces; if all had dimension < d, the image would have dimension < d. (S5): transversality of a generic path with fixed end points in the open complement; also correct for submanifolds that are not closed.

**Theorem 1, Lemmas 1.1-1.3, Prop. 1.4** (b). Toeplitz-Hausdorff proof. Sign in Lemma 1.2: D(k+i eta e) = D(k)exp(-eta e.Z), so Vu = exp(tau+eta e.Z+...)u, and both terms have the same sign. (1.1) is preserved by partitions of unity. Prefactor i/4 pi^2 in (1.3). Morse coordinates analytic in (k,C), real for C in U(4). Extremum: no deformation is needed near k_j since {E_j = s_0} = {k_j} there, and (1.2) holds trivially for C in U(4), Im s > 0. Saddle: rotation y_2 -> e^{i theta}y_2; Im(s'-y_1^2+e^{2 i theta}v^2) > 0; lateral surface |y_1^2-e^{2 i theta}v^2| >= c r^2 (theta >= arctan eta), holomorphic; at theta = pi/2 the factor i and the polar integral; "up to rescaling v" is harmless for the same reason. Constants (sigma/2, i/2, 8 pi^2), Jacobian 2/|det H|^{1/2}, d_j = i, -i, -1 over 2 pi |det H|^{1/2}|u|^2. Reflection #: N^# N is holomorphic and equals N^\*N for real arguments. Invertibility for complex C: (0.1) at real C plus continuity (regular points), F2 (critical points). End points omega_i(C)±r move holomorphically. Energies mod pi: by (b) in the definition of W exactly one critical point per critical energy. The two preimages of a point T under the covering belong to s_0 and to s_0+pi, so near s_0 each critical point contributes exactly once to (1.3), (1.4) (a factor 2 could be lost here; the numerical test confirms the constant).
Also checked: kernels of dimension >= 2 *without* balanced vectors are covered by Lemma 1.2 and do no harm.

**Lemma 2.1** (c): dim 𝒳 = 3+4+9; (2.1) with delta = 0; (i); (ii): normality of 1-TC, solvability kappa.zeta = 0, dependence over R; det of (kappa.Z)|\_𝔈 = -|kappa.zeta|^2 where u is balanced; exactly two balanced rays.
**2.2** (d): (2.2), (2.3) and (2.4) re-derived by hand, twice for (2.4) (Section 5), and checked with 60 digits.
**Lemma 2.2** (e): (z1) 1+2+9 = 12; (z2) 6+3+1 = 10; (z3) 3+4+7 = 14, the function Im(conj(zeta_1)zeta_2) is well defined on pairs of rays, the manifold is connected, u' = Z_1u+iZ_2u gives |Z_1u|^2, -i|Z_2u|^2; (z4) three independent conditions K_11 = K_22 = Re K_12 = 0; (z5) rank 1 is a smooth hypersurface in the space of Re K', and q_3 = 0 is one further condition on it (e_1e_2 = 0 or Im K_12 = 0 or the third factor = 0). Completeness: C not in W. If (a) fails with a multiple eigenvalue: outside (z1)-(z3) a regular Dirac point, i.e. an event (D); if (a) fails with a simple eigenvalue: outside (z4),(z5) a fold; if (b) fails: a pair, whose points are regular by the previous cases. Dimension <= 14 of the images: (S4).
**Lemma 2.3** (f): (i) sign; (ii) nu ≠ 0; for T_1 = T_2 the manifold {(C,T,𝔈')} has dimension 15, the immersion property (1, Z_1, Z_2 independent on 𝔈 since det 1 > 0 and det < 0 on span(Z_1,Z_2)), and the identification of the two hypersurfaces; (iii) phi = O(xi^2), h'' = 0 defines xi_0(C), dg = -2Re<w,A u>/|u|^2, w ≠ 0; two / no critical points for g q_3 < 0 / > 0, energies differ by ~ |g|^{3/2}.
**2.4** (g): Sum_m conj(u_1m)u_2m(1-e^{-i theta_m}) = 0 from unitarity, (2.5), the case distinction including kappa_j = pi; 3 (T_1) + 4 ([u_1]) + 2 (kappa) + 4 ([u_2]) = 13 parameters; T_1 ≠ T_2 and energy equality are built in after the use of the deck transformation.
**Lemma 2.4** (h): (b) (2.6) and the three cases; each time a proper analytic subset of *every* component, since phi_1-phi_2 resp. chi_1 are free there. (c), (d): ranges of the rank two forms, evaluation at u; in (d) both cases (u' = u+i rho w, u' = w), w_m-ib_mu_m = (Cw)\_m, <f_1,KBu> = sqrt2 i b e_2 Im K_12.
**Lemma 2.5** (h): also for pairs which contain a Dirac point, for three points of equal energy (two events (P) with common point), fold and Dirac point (Lemma 2.4(c)), fold and another point of the same energy; selection by (S4).
**Proposition 2** (i): Sigma closed semialgebraic of dimension <= 14; W^c near C is exactly the hypersurface of the event (all other critical points continue uniquely and stay simple, nondegenerate, with different energies; near a Dirac coin the coins off the hypersurface have simple eigenvalues and det H ≠ 0 by Lemma 2.1(i)); both sides in W; finitely many components; (S5) gives a wall point outside Sigma for every component, and W^c \ Sigma is not empty.

**Part 3.**
3.1: Cauchy-Binet and complementary minors; dim 𝒫 = 15; (g2),(g3) fail in dimension <= 7; the four forms are independent iff the four points of the sphere are not on a circle; coordinates (w,y).
3.2: all cases |𝔪| = 0,1,2,3,4 (𝔪 = set of m with theta_m ≡ 0), angles pi, w_j = 0 (F8). (g2) is what makes |𝔪| = 1, 2 harmless.
3.3: signature (1,3) of det on Herm(F); det negative definite on Pi (the coefficient of y_1y_2 is the same for 𝔈 and F, those of y_1^2, y_2^2 are exchanged); Pi^⊥ of signature (1,1), null lines = balanced eta'; alpha_i, beta_i > 0 from b(I_j|\_F,N_i) > 0; independence from (g3); df ≠ 0; the construction of x_3: K''y = (t.Z)|\_F y, x = -i cot(Theta/2)y, Cv = e^{-i Theta}v, balance, energy 0, T_3 ≠ 1 because kappa_j in (0,2 pi).
3.4: all sectors, small and large lambda; see also the second derivation in Section 5.
3.5: the three covectors; the case distinction by ranks. *x_3 may be x_1 or x_2*: the proof does not use u_3 outside 𝔈, so this case is included.
3.6: Phi injective on 𝒫_H; 𝒪 open; W_i lies on one side along the whole component 𝒪_1; Ω contains a 14-dimensional piece of {f = 0}, which is disjoint from 𝒪; so dim Fr = 14 and Fr is disjoint from 𝒪. Choice of p_1: the removed sets have dimension <= 13; the finitely many events of C_1 extend along Fr near p_1. r >= 1: every way in which p_1 can fail to be in 𝒪 is one of the events e'\_j (degenerate point: fold; second double eigenvalue: impossible; equal energies, also with x_1, x_2: a pair with T_3 ≠ T_4). Transversality by Lemma 2.4(a),(c). Near C_1, W^c = 𝒟 ∪ S'\_1 ∪ ... ∪ S'\_r: the two critical points born at a fold have different energies and no other critical point of C_1 has the energy of the fold (Lemma 3.5(ii)). S'\_j = {h = g psi_j} since S'\_j contains {g=h=0} and is transversal to {g=0}. The region {0<g, h<g min psi_j} is connected, does not meet W^c and touches {g=0,h<0} from the side of W_i, so it lies in W_i. Its boundary points on h = g min psi_j form a 15-dimensional set; outside Sigma they have exactly one event, and it is the continuation of some e'\_j: a fold, or a pair with T_3 ≠ T_4 (T_3 ≠ T_4 is an open condition).

## 5. Second derivations

**(1.5) through the density of states.** For real s outside the critical energies, 2Re M(s+i0)-1 = Sum_j ∫ 2 pi delta_{2 pi}(s-E_j(k))P_j(k)dk with dk = dk_1dk_2/4 pi^2. Near a nondegenerate critical point the area of {omega < E < omega+x} is 2 pi x/sqrt(det H) at a minimum; so 2Re M jumps by +(1/sqrt(det H))P_j when s passes omega upwards. d l = -i pi for the logarithm in that direction, and d_j|u|^2 = i/(2 pi sqrt(det H)) gives 2Re(-i pi d_j|u|^2) = +1/sqrt(det H). Correct. A maximum gives the same with the opposite sign. At a saddle the density is -(1/(pi |det H|^{1/2}))log|s'|, i.e. 2Re d_j|u|^2 = -1/(pi|det H|^{1/2}). Correct. For real s the coefficient is d_j u_ju_j^\* with d_j real or imaginary, so these real parts determine it (for extrema by the jump).

**(2.4), twice.** (a) Differentiate e^{i Theta}Cu(xi) = u(xi), Theta = xi B+E, three times at xi = 0 and pair with u. With u' = (1/2)(g+iBu), g = KBu, one gets iE'''|u|^2 = -3<B^2u,u'>-3i<Bu,u''> = -(3i/2)<g,Bg>, so q_3 = E'''/6 = -<g,Bg>/(4|u|^2), as in the text. (b) From the exact formula (4.1), (4.3) of the complete text (which I checked numerically to 1e-12): near kappa = 0, 8E(1+O(kappa)) = kappa_1^2 kappa_2^2 P(r), r = (2b^/kappa_1, -2a^/kappa_2)(1+O(kappa^2)). The quadratic part of P gives E = -(1/2)(a^^2K_11kappa_1^2+2a^b^ Re K_12 kappa_1kappa_2+b^^2K_22kappa_2^2), i.e. (2.3). If He = 0, the linear part gives for kappa = xi e: E = (xi^3/2)e_1e_2(b^e_2m_1-a^e_1m_2) with m = Re(adj(K')k), and He = 0 reduces the bracket to -Im K_12 Im(a^e_1K_31+b^e_2K_32). This is (2.4) with its sign.

**Critical step of Part 3 (3.3/3.4).** I regard Proposition 3 as the most critical statement of my part, and in it the claim that on every component of {H_D ≠ 0} a further critical point reaches the Dirac energy.
*(a) A complete description of the components.* Fix 𝔈 and y and use polar coordinates w = lambda(cos phi, sin phi). H_D(lambda w) = lambda(c_1+lambda^2c_3). For a direction phi the set {H_D > 0} is: the whole ray if c_1 >= 0, c_3 >= 0, not both 0; 0 < lambda < lambda_0(phi) if c_1 > 0 > c_3; lambda > lambda_0(phi) if c_1 < 0 < c_3; empty if c_1, c_3 <= 0. c_1 = m_2w_1-m_1w_2 > 0 is the open half plane which contains (1,0) and (0,-1), hence the closed fourth quadrant without 0; c_3 > 0 is the union of S_1 = {w_1<0<w_2}, S_2 = {w_1>w_2>0}, S_3 = {w_2<w_1<0}. S_2 and S_3 are adjacent to (1,0) and (0,-1), where c_1 > 0. So the parts over the half plane {c_1 > 0}, S_2 and S_3 form one connected set, which contains t(1,-rho) for small t > 0; on S_1 c_1 < 0, and the part over S_1 is a second connected set, which contains t(-1,rho) for large t > 0. So for each y {H_D > 0} has exactly two components, each meets both lines w_2 = -rho_i w_1 of {f = 0}, and by H_D(-w) = -H_D(w) the same is true for {H_D < 0}. As everything depends continuously on y in R^2, for fixed (T,𝔈) {H_D ≠ 0} has exactly four components, and each contains a 3-dimensional piece of each of the two sheets of f = 0. This is Lemma 3.4.
*(b) Converse of 3.3.* On 𝒫_H a critical point with the Dirac energy and T_3 ≠ T exists *only if* f(K'') = 0. Let T = 1, e^{i Theta}Cv = v, Theta = kappa.Z ≢ 0, v balanced, y = (1-C)v = (1-e^{-i Theta})v. If kappa_1 ≡ 0, then y is supported in {N,S}; y in F and (g2) give y = 0, v in 𝔈, and v supported in {E,W}, against (g2). The same for kappa_2. So y is balanced, P_F cot(Theta/2)y = K''y, i.e. (K''-t.Z)|\_F has the balanced kernel vector y, so it is a multiple of |y'><y'|, y' ⊥ y in F, one of N_1,N_2; so K'' in Pi+RN_i, f = 0. So {f = 0} is exactly the set where a third point reaches the Dirac energy. The numerical walks confirm this (Section 6).

## 6. Numerical tests (evidence, not part of the proof; the programs are in `checks/independent-proof-square-audit-a/`, the file `README.md` there gives the commands)

- R(C) from the walk itself (first return amplitudes a_n on the lattice, 800 steps) against (0.3): eigenvalues 0.243221, 0.297737, 0.359116, 0.740928 against 0.243231, 0.297748, 0.359125, 0.740931; the difference is positive and falls like 1/n, as it must (`direct_walk.py`).
- Theorem 1: R(C(t)) on a segment in W on which eight critical energies move: Chebyshev coefficients 9e-1, 1e-2, 3e-4, 5e-6, 1e-7, 3e-9, 1e-10, 4e-12, then rounding (`Ranal.py`).
- (1.5): all 26 critical energies of three Haar coins: coefficient of the logarithm (matrix, sign, branch) agrees to 3e-9 ... 9e-6; on pair walls of the classes A, B, C0, C0' it is a_1+a_2 to 1e-11 ... 6e-9 (`msc.py`, `test_pairlog.py`).
- A coin with a two-dimensional kernel without balanced vector: M is analytic across it (coefficients 2, 6e-3, 4e-5, 1e-7, 5e-10, 3e-12) (`type2.py`).
- (2.3), (2.4) with 60 digits: difference < 1.5e-35 (`test_cubic.py`).
- Conormals of 12 pair coins and 4 Dirac coins by finite differences; T_1 = T_2 persists on the Dirac hypersurface; folds: 2 / 0 critical points on the predicted sides (`walls.py`).
- 2000 random planes: (g1) for 𝔈 iff for F, alpha_i, beta_i > 0, third critical point on f = 0; 2000 second double eigenvalues: H_D = 0, also with angles pi and with w_j = 0 (`dirac.py`).
- Lemma 3.4: 3000 random paths, cases alpha (2528), beta in the sectors 1, 2, 3 (393, 36, 43): H_D keeps its sign (`walk.py`).
- (4.1), (4.3) at 200 random K, kappa: relative error 7e-13 (`chk41.py`). Random coins of the classes (A), (B), (C0), (C0') of 2.4 satisfy det K' ≠ 0, det K' = 0, q = 0, p = 0 in the normal form of Part 4, and P = 0, grad P = 0 at the second point (`p4check.py`).
- 55 random walks on Dirac walls to the first further event C_1, then a small circle around C_1 in a transversal plane. First events: a third critical point at the Dirac energy (r = 2; 6 rays of W^c on the circle: 𝒟 twice, {omega_1=omega_3} and {omega_2=omega_3} twice each); equality of two other energies (r = 1, 4 rays); a fold (r = 1, 4 rays). This is the local picture of 3.6: next to the Dirac sheet h < 0 there is always a sheet of another event. Third points occur exactly at f = 0 (|f|/|w|^2 < 1e-9). (`walk2.py`, `walk3.py`, `fcheck.py`)

## 7. The complete text: use of Parts 0 to 3 in Parts 4 to 9

**7.1 Part 9.** The proof of the Theorem uses: W^c is a null set and W has finitely many components (Prop. 2; W^c \ Sigma is locally a hypersurface, dim Sigma <= 14); the discriminant is real-analytic on W (Theorem 1); Prop. 3 for the bad component; Prop. 5.4 and Prop. 8. This is exactly what is proved. *Proposition 3 gives, for every component W_i of W, bad or not, a point of ∂W_i in W^c \ Sigma whose event is a fold or a pair with T_1 ≠ T_2*; the point obtained in 3.6 is chosen outside Sigma, so Prop. 2 applies to it (exactly one event, all other critical points simple, nondegenerate, with different energies, both sides in W). If ∂W_i ∩ (W^c \ Sigma) contains a coin whose event is not Dirac, there is nothing to prove; otherwise it contains a Dirac coin by Prop. 2, and 3.6, started there, produces the point. The two alternatives are excluded by Prop. 5.4 (fold) and Prop. 8 (pair, T_1 ≠ T_2). The conclusion is correct. (Validity of Prop. 5.4 and Prop. 8 themselves: other auditors.)

**7.2 4.4 and (4.6): one coin for each class.** The step "if ∂W_i contains a point C_0 of W^c \ Sigma whose event belongs to the stratum 𝒯, then ∂W_i contains the image of a non-empty open subset of 𝒯" uses Prop. 2 correctly: near C_0, W^c is a connected analytic hypersurface with both sides in W; W_i meets, hence contains, at least one side; so the whole hypersurface near C_0 is in ∂W_i; the image of a neighbourhood in 𝒯 under the immersion is a 15-dimensional subset of W^c, so an open piece of that hypersurface. Sigma is closed, so near C_0 all these coins are outside Sigma. An analytic function which is ≠ 0 at one point of the connected manifold 𝒯 is ≠ 0 on a dense open set, so at a point of ∂W_i ∩ (W^c \ Sigma). Correct. (Half a sentence is missing in 4.4: 𝒯 is immersed in U(4) because x_1 is a regular point, so 𝒳 -> U(4) is a local diffeomorphism at (C,x_1), Lemma 2.1; for folds because of Lemma 2.3(iii): the hypersurface {g=0} is parametrised by the fold points.)
The functions G, a_j are used at coins of 𝒯 "whatever happens at other energies". This is allowed: the hypotheses of Lemma 1.3 and Prop. 1.4 concern only the critical points *of energy s_0*. So a certificate coin need not lie outside Sigma. G and a_j are unique (monodromy in s), so they do not depend on the discs and chains and are defined on the whole of 𝒯. Real-analyticity in C is the point of F1.

**7.3 List of the other uses.**
| Place | Used | Result |
|---|---|---|
| 4.1, 4.2 | normal form 2.2, (2.3): det H = a^^2b^^2 det Re K'; (2.4), e_1e_2 ≠ 0, Im K_12 ≠ 0 for folds | as proved |
| 4.2, Lemma 4.2 | Prop. 2 (x_1,x_2 simple, nondegenerate, full support); "two events, so C in Sigma" (Lemma 2.5 and the definition of Sigma) | as proved; the case T_1 ≠ T_2 only |
| 4.3 | "as in 3.3": v = (1-e^{-i Theta})^{-1}y | as proved |
| 5 (start), 5.1 | 0.4 (i), (iv) (E -> -E(-kappa)); h of Lemma 2.3(iii), dg ≠ 0 | as proved |
| (5.1) | Lemma 1.3 with Phi_eta(x,y) = (x-i eta chi(x),y) | hypotheses checked: (1.1) on {E=0}, x<0; E ≠ 0 on \|y\| = r'; (1.2): Im h(x-i eta chi) = -eta chi(3x^2-3t)+(eta chi)^3 <= 0 for \|x\| >= r/4, small t, eta; constant i(-i pi) = pi correct. *Prop. 1.4 is not used at folds.* Needs F1 for analyticity in C |
| 5.3, 6.2 | "as in the proof of Theorem 1": the rest of the integral is analytic in t | correct because C_0 is outside Sigma (Prop. 2) |
| 5.3, 6.1 | Re P_F M P_F >= 1/2 from (0.1) | as proved. In 5.3 the splitting Cu_0 + F has to be read with u_0 = u_0(tau), F = F(tau) (same remark as F2); then 𝒜_00(tau) = u_0(tau)u_0(tau)^# has no off-diagonal part and (5.4) is correct |
| 6.1 | (1.4), (1.5) with m = 2; transversal curve, omega_1 = 0, omega_2 = t (Lemma 2.3(ii), 0.4(i)); C(t) in W_i for t > 0 after a choice of labels; both orders are then checked | as proved; T_1 ≠ T_2 is needed here (simple eigenvalues) and is what Prop. 3 provides |
| (6.3) | Remark 1.5, mean of kappa_a kappa_b = (s-omega)(H^{-1})\_ab | correct for minimum, maximum, saddle (F4 has no influence) |
| 8.4 | Remark 1.5 and (1.5) for saddles: factor 1/(pi delta_\*), d_1 = -1/(pi\|delta_\*\|), d_2 = -1/(pi\|delta_\*\|(1+v_0^2)), sigma_1 = -sigma_2 = sgn delta_\* | re-derived: correct |
| 8.3 | (1.4), (1.5): rho_j = -pi d_ju_ju_j^\* | consistent with (1.5) |
| 7.11 | 0.4 (iii), (iv) | as proved |
No place was found where Lemmas 2.4, 2.5, 3.5, or the exceptional sets are used beyond Prop. 2 and Prop. 3.

**7.4 Parts 4 and 5, additional reading (not part of this audit; it does not replace the work of their auditors).** To judge the uses above I went through Parts 4 and 5 line by line.
*Part 4:* I found no error. (4.1), (4.2), (4.3) re-derived; (4.1), (4.3) also numerically. Lemma 4.1: pq ≠ 0, smooth parabola, 16 components, transitivity of the symmetries on the four signs. Lemma 4.2: the list (A), (B), (C0) is complete for coins outside Sigma (kappa_1, kappa_2 ≢ 0: the centre of the conic P = 0; kappa_1 ≡ 0: q = 0; kappa_2 ≡ 0: p = 0, the axis swap), the numbers of components (4, 2, 2, 4; 4, 4; 4, 4) and the transitivity within each of the eight classes are right. In a numerical test the eight coins of 8.5 have exactly two critical points at energy 0, at the stated places and of the stated types, and the coin of 8.2 has only the fold there (`p4check.py`).
*Consistency with my part:* Lemma 4.1 shows by a different method that a fold *never* has another critical point, or a Dirac point, of the same energy; so the second half of Lemma 2.5 and Lemma 3.5(ii) treat empty cases. The proof of Lemma 4.2 shows that for a simple nondegenerate critical point x_1 further critical points (or Dirac points) of the same energy exist at no more than three other places T: one with kappa_1, kappa_2 ≢ 0 (the centre of the conic), one with kappa_1 ≡ 0 iff q = 0, one with kappa_2 ≡ 0 iff p = 0; two of them together need two independent conditions, in agreement with Lemma 2.5.
*Part 5:* I found no error in Lemma 5.1, (5.1), Lemma 5.2, (5.3)-(5.5), Prop. 5.3 (including B_2 = 0: phases of A_0, A_1, A_2 = 0, c_11 = 0) and in the deduction of Prop. 5.4 from the certificate. I did not check the certificate 8.2.

## 8. Limits of this report

I did not audit Parts 6 to 8 (only their use of my part), and I read Parts 4 and 5 only once. The numerical tests are floating point tests. Standard facts used without proof by the text and accepted by me: Toeplitz-Hausdorff is proved in the text; Morse lemma with parameters, Riesz projections, transversality theorem, identity theorem on the totally real submanifold U(4) of GL(4,C).

## Addendum: version 2, the final version of the author

30 December 2026. Sections 1 to 8 are unchanged and refer to version 1. Line numbers below are those of version 2; the published version has the same lines up to Section 8.5.

**Object.** Version 2, 111049 bytes, sha256 **74bdc5e18eeaeb7287300a165a017d93a8dfe1bf637da91ba3bd836ff7fee6a5**. The word diff between the two versions, which I had, is complete: I checked by program that its 22 places reproduce both versions and that the files are identical everywhere else. The statements of Theorem 1, Propositions 2, 3, 5.4 and 8 and the proof of the Theorem in Part 9 are unchanged, so 7.1 applies as it stands. The changed passages of Parts 6 to 8 do not touch the uses listed in 7.3, except one paragraph in 8.4 (see the end). I did not open the programs that belong to version 2, nor any other text or report.

### Verdict for version 2

**Parts 0 to 3 as a whole: VALID WITH MINOR FIXES.** No gap, and no error in the changed passages of these parts. One open finding needs text: F1. All other open findings are cosmetic.

- **Theorem 1 is now VALID** (before: VALID WITH MINOR FIXES). Its own proof is complete; it uses Prop. 1.4, where F1 still has to be inserted.
- All other verdicts of Section 2 stay: Lemma 1.3 and Prop. 1.4 VALID WITH MINOR FIXES (F1, F3), Remark 1.5 VALID WITH MINOR FIXES (F4), every other item VALID, including the use of Parts 0 to 3 in Parts 4 to 9 and the logic of Part 9.

### The changes in Parts 0 to 3

**1. Status table and idea of the proof (lines 3-18): correct.** The table agrees with the status lines of the parts and with the names of the results. The idea agrees with Theorem 1, Prop. 2, Prop. 3, Prop. 5.4, Lemmas 4.1 and 4.2 (1 + at most 8 classes) and (4.6). Two cosmetic remarks:
- "At C_0 R is not analytic" is not proved for every such C_0, and it is not used. Better: "In general R is not analytic at C_0".
- Prop. 8, which Part 9 uses, is missing in the table. Add it in the line of Part 8.

**2. Proof of Theorem 1 (lines 83-85): correct and complete.** Checked line by line.
- Put a(C) = a_1(omega_1(C),C). Its 2x2 minors vanish on U(4), hence identically near C_0 (identity theorem), and a(C_0) ≠ 0. So rank a(C) = 1 for complex C near C_0.
- The text does not say why S_1, S_2 exist, but this is immediate. With e = u_1/|u_1|, alpha(C) = <e,a(C)e> (alpha(C_0) = d_1|u_1|^2 ≠ 0), x = a(C)e/alpha(C), y^\* = e^\*a(C)/alpha(C) one has a = alpha x y^\* and e^\*x = y^\*e = 1. Then S_1 = (alpha(C_0)/alpha(C))(1-(x-e)e^\*) and S_2 = 1-e(y^\*-e^\*) are holomorphic, equal to 1 at C_0, and S_1aS_2 = d_1u_1u_1^\*. (This formula is mine; it could be added in one line, but need not be.)
- S_1MS_2 = S_1GS_2 + d_1u_1u_1^\* l + O(sigma l). So for all C near C_0, not only at C_0, the coefficient of l at sigma = 0 has only an upper left entry. This is what was missing in version 1. The blocks, the inverse of the lower right block, the Schur complement d_1|u_1|^2 l + O(1) and the uniform bound of N follow as stated.
- "The same holds for N^#": yes, since omega_1^# = omega_1, so C -> N^#(omega_1(C)+sigma,C) is the reflection of C -> N(omega_1(C)+sigma,C).

**3. Definition of a Dirac point (line 98): correct.** "One (hence each)" follows from Lemma 2.1(ii), whose criterion depends only on 𝔈. The new condition of full support loses nothing: the excluded coins belong to (z1), hence to Sigma. It agrees with all later uses: the two points of an event (D) lie in 𝒳, and the planes of 𝒢 satisfy it by (g2).

**4. The new parenthesis in 3.1 (line 149): correct.** p -> (T,𝔈,Phi(p)) is injective, its image {(T,𝔈,C): 𝔈 in 𝒢, ker(1-TC) = 𝔈} is a semialgebraic subset of a compact set, and K'' is a rational function on it. So (S1)-(S4) may be applied to subsets of 𝒫.

### The findings of this report

| Finding | In version 2 | What is still missing |
|---|---|---|
| **F1** Lemma 1.3 (lines 65-70), Prop. 1.4 (line 76): G holomorphic in C | **not at all** | **needed:** the hypothesis on the boundary curves and the strip argument. The text given in F1 fits version 2 verbatim |
| **F2** proof of Theorem 1: the splitting must move with C | **completely** (by S_1(C), S_2(C), simpler than my repair) | nothing |
| F3 branch of log in (1.4) (line 73) | not at all; cosmetic | half a sentence |
| F4 Remark 1.5, cycle for a maximum (line 79) | not at all; cosmetic | sqrt(-s') instead of sqrt(s') for a maximum |
| F5 "with the same type" (line 38) | not at all; cosmetic | "(iv) exchanges minima and maxima" |
| **F6** Dirac points | **partly** | (a) full support of the second balanced ray: completely repaired (line 98). (b) why dim ker(1-T_1C) = 2 (line 115): not repaired; one sentence, cosmetic |
| F7 dimension 15 of the fold coins (line 137) | not at all at its place; cosmetic | a reference to Lemma 2.3(iii) and to the fold in 8.2; the argument itself now stands in 4.4 (line 206) |
| F8 y = i tan(Theta/2)x (line 155) | not at all; cosmetic | start from x = -i cot(Theta/2)y |
| F9 balanced rays of F (line 157) | not at all; cosmetic | half a sentence |
| F10 h''' = 0 (line 168) | not at all; cosmetic | half a sentence |
| **F11** (S3), (S4) for subsets of 𝒫 | **completely** (line 149) | nothing; the rest of F11 was explanation |
| F12 "dimension 15" (line 125), (1.2) (line 66) | not at all; cosmetic | half a sentence each |
| Remark in 7.2: why the strata are immersed (4.4) | **completely** (line 206) | nothing |
| Remark in 7.3: the splitting in 5.3 depends on tau | **completely** (lines 232, 236) | nothing |

### Changes in Parts 4 and 5 (which I had read in addition)

All correct.
- 4.2, line 198: simplicity at x_1 and x_2. A multiple eigenvalue at a regular point outside (z1) is a Dirac event, so there would be a second event.
- 4.2, line 203: det K' ≠ 0 gives rank 𝒦(r) >= 2, so simple eigenvalues; c' and the converse for (C0) re-derived.
- 4.4, line 206: see the table.
- 5.2, line 217: the sign of y makes the square root in û real.
- 5.3, lines 232 and 236: with u_0(tau) and the kernel of u_0^#(tau) the coefficient of 1/ς has no off-diagonal block, and Re >= 1/4 holds for small tau, tau' by continuity.

### Limits of this addendum

I did not check the changes in Parts 6, 7 and 8 or the list of tests in 9.4. In the new paragraph of 8.4 (line 447) I only looked at the use of (1.5), a_j(0,0) = d_ju_ju_j^\*; it is correct.
