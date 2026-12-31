*Written by an independent AI agent (Grok Bot using Grok Build) about the first version of the note, a working text of 29 December 2026 with the sha256 given below. Corrections 1-13, 15 and 16 of Section 6 are made in `GENERIC-SIMPLICITY.md`; of 14, a remark on the notation was added. No human has checked this report.*

# Referee report on P303: generic simplicity of the site return operator R(C)

29 December 2026, 23:16 UTC. Audited: `RESULT.md`, sha256 74f5b6551561271eecb00928cf9706bf89892bf0f78c8c99cd14545edc0166ab (checked
at the start and at the end), with `NOTE.md` and `code/`. I assumed that the proof is wrong somewhere and looked for the place.

## 0. Verdicts and main issues

- **Theorem 1 (triangular lattice, U(3)): VALID WITH MINOR FIXES.**
- **Theorem 2 (both lattices): VALID WITH MINOR FIXES.**

I found no error and no gap in the two proofs. I went through every step by hand four times, read the certificate line by line, reran it, wrote a
second rigorous certificate with other code, and tested the statements on components with my own programs. All fixes are changes of text; none changes
an argument. The most serious issues are:

1. **A false statement outside the proofs** (Section 9, last bullet). "For two-state walks with constant coin on the line ... R is a multiple of the
   identity for every coin" is proved in the cited place for steps +1, -1 and is false in general. For steps +2, -1 and the coin that exchanges the
   two channels, R = diag(1,0) exactly. So the conclusion "Theorem 1 is a two-dimensional phenomenon" has no basis. Nothing depends on it.
2. **Missing credit.** Kollar, Stefanak, Kiss, Jex (arXiv:1005.0688v2, 2010) studied exactly this walk. Their Eqs. (33) and (35) are the equations of
   4.2, and their coin C_Rec, Eq. (38), is C_0^3, already shown there to be quasi one-dimensional. The claim does not cite them, although [E], which
   it does cite, names them for the lattice. Section 7 also does not say that the project's own scout report (5 December 2026) had these explanations
   of the four doublings first.
3. **Wording inside the proofs**: the cut-off in Lemma 2.1, two sentences in Step 1 of Proposition 3.1, the domain of F in Proposition 3.2(3), the
   unproved remark "so G is not connected", and "two simple" eigenvalues in Section 7, which is numerical.

## 1. Claim as stated

U = S(1 x C) on l^2(Z^2) x C^d, P = projection on one site, Q = 1-P, a_n = PU(QU)^{n-1}P, R(C) = sum_{n>=1} a_n^\*a_n; Delta = discriminant of R(C).

- *Theorem 1.* d = 3, steps v_1, v_2, v_0 = -v_1-v_2. For Haar-almost every C in U(3), R(C) has three different eigenvalues. More precisely: there is
  an explicit closed semialgebraic set Sigma of dimension <= 8 such that R is real-analytic on U(3) \ Sigma and Delta is not identically 0 on any
  component of it.
- *Theorem 2.* d = 3 (triangular) and d = 4 (square). R is real-analytic on an open set G of full Haar measure. On each component of G either Delta =
  0 identically or Delta /= 0 almost everywhere; the second case holds if the closure of the component contains a coin C' with R(C') simple and almost
  every level regular.
- Generic simplicity for U(4) is *not* claimed (8.3).

## 2. Does it answer the question?

**Source.** Bourgain, Grunbaum, Velazquez, Wilkening, Section 4.2 (read in arXiv:1302.7286v1; Comm. Math. Phys. 329 (2014), 1031-1067): "there is
always an eigenvalue with multiplicity two ... This points to a general property whose explanation and implications deserve future research." The
problem sheet names the remaining item: "Whether R has simple spectrum for generic coins (for example Haar-almost-every coin) ... and which coins
produce a repeated eigenvalue remain open."

The passage begins "Each of these two-dimensional coined walks", so it also covers the Fourier coin C_F^3 of the source's Figure 4, which is not in
the table (correction 16).

**Definitions agree.**
- Operator: the source has a_n = PU((1-P)U)^{n-1}P and R(psi) = sum ||a_n psi||^2 = <psi|R psi>. This is the R of the claim.
- Coin: the source has U = SC, coin first, then the shift. Same in the claim.
- Square lattice: the source orders the channels east, north, west, south. The claim uses E, W, N, S in Section 1 and E, N, W, S in 7.3; this is only
  a relabelling.
- "Hexagonal" lattice: the source describes "a two-dimensional hexagonal lattice already used by other authors for different purposes [20]" with
  "three internal degrees of freedom that control a conditional shift S to the three nearest neighbors". Reference [20] is Kollar et al., who take
  three displacement vectors with sum zero (their Eqs. (4), (5)) and U = S(1 x C) (Eq. (6)): the *oriented triangular* lattice of Theorem 1.

**Numerical confirmation of this reading.** The eigenvalues of R_N = sum_{n<=N} a_n^\*a_n, cut to four digits, equal *all four* rows of the source's
table for every N from 102 to 107; so the table contains finite-time values. With the honeycomb lattice the values are different (for C_G^3: 0.2778,
0.3679, 0.3679 instead of 0.2411, 0.2411, 0.8017). I also compared the plotted data of the source's figures (EPS files in the arXiv source) with my
own curves, one affine map per figure. Square lattice: all 12 curves agree up to 6e-5 with U = SC. "Hexagonal" lattice (Figure 4): the site and state
curves agree with the oriented triangular lattice and U = SC up to 7e-6 (C_G^3) and 1.3e-4 (C_F^3), and the spacing of the axis ticks comes out as
0.0500 and 0.0200, provided that the entry (1+i)/sqrt2 in the caption is read as (-1+i)/sqrt2 (apparently a misprint of the source). The honeycomb
lattice is off by at least 0.04 for every choice of signs. The curve "dim 2" of that figure I could not reproduce; it does not concern R.

**Answer.** Theorem 1 answers "is R simple for Haar-almost every coin?" with yes for the triangular ("hexagonal") lattice. Open remain: the same
question for U(4) on the square lattice, and which coins have a repeated eigenvalue. The claim says both correctly. That doubling is not universal was
already proved by Eriksson [E].

## 3. Step-by-step check

**1. Formulas of Section 2, (2.1). OK.** (1-zU)^{-1}+(1-zU)^{-\*}-1 = (1-|z|^2)(1-zU)^{-1}(1-zU)^{-\*} >= 0, so 2 Re M >= 1. M = 1+MA is the
first-return equation and N = 1-A, with |N| <= 2 and |A| <= 1. The sum R converges because its partial sums increase and are bounded by 1. A(0) = 0
gives int N^\*N = 1+R, and N^\*rho N = N+N^\*-N^\*N = 1-A^\*A.

**2. Symmetries (S1)-(S4). OK.** For d = 3 the phases (a_0,a_1,a_2) are a+(-k_1-k_2,k_1,k_2) with a = (a_0+a_1+a_2)/3, so every diagonal unitary is
e^{ia}D(k_0).

**3. Regular levels. OK.** Eigenvalues of a smooth unitary family are Lipschitz, so p_C vanishes to second order at a multiple eigenvalue; such points
are critical.

**4. Lemma 2.1 (extension in (z,C)). OK, one sentence to repair (correction 7).** Needed is that 1-zU_C(k+i eta'v) stays invertible for |z| < 1 near
z_0 during the deformation. Near L this follows from v.grad omega > 0, also for C near C_0; away from L it follows from the distance of 1/z_0 to the
spectrum. So the lemma is correct. The displayed estimate "exp(-eta' chi|grad omega|^2+O(eta'^2 chi^2)) is <= 1" does not follow in this form where
grad omega is small, and for C /= C_0 it can fail there. A cut-off supported in {grad omega /= 0} removes the point. Stokes and the uniqueness of the
extension (U(d) is totally real in GL(d,C)) are correct.

**5. Lemma 2.2 (continuity of R). OK.** Dominated convergence with |A_C| <= 1.

**6. Proposition 3.1, preparation. OK.** For unitary C, p_C(z,k) = 0 iff p_C(1/conj z,conj k) = 0, so by uniqueness the continued critical points are
real with |z_j| = 1. By compactness no other critical points appear. The lattice shifts g (triangular) and (pi,pi) (square) multiply z by e^{-2 pi
i/3} and -1, so they do not violate (ii).

**7. Step 1, M = a+b Log s. OK, two sentences to complete (corrections 8, 9).** e_i(1+ie_i eta)^2 = e_i(1-eta^2)+2i eta, so Im e(theta) = 2 eta' > 0
for all angles at every stage eta' > 0 of the deformation. The mean G over x and -x is even, hence holomorphic in u = |x|^2; the difference quotient
is holomorphic in (u,s,C). int dtheta/e(theta) = 2 pi/sqrt(AB) /= 0 because A, B lie in the upper half plane.

**8. Step 2, bound for N. OK.** The entry beta Log s+O(1) tends to infinity, the complementary block tends to a_1 with Re a_1 >= 1/2, and the Schur
complement gives |N| <= K uniformly in C near C_0.

**9. Step 3, outer function. OK.** M'\_C(z) = M_{C^+}(1/conj z)^\* with C^+ = (C^{-1})^\*. The singular points conj(1/z_j(C^+)) are holomorphic in C and
equal z_j(C) on U(d), hence everywhere.

**10. Step 4. OK.** On the critical arcs dz/(2 pi i z) = ds/2 pi does not depend on C and the integrand is bounded by K^2 and holomorphic in C for s
/= 0. On the joining arcs it is holomorphic in (z,C), and the end points are holomorphic in C. So R is holomorphic near C_0 in GL(d,C) and
real-analytic on U(d).

**11. Proposition 3.2 (full measure). OK; state the domain of F in (3) (correction 10).** (1) Codimension 3 minus 2 parameters k gives a null set. (2)
For d = 4 a critical eigenvector with a zero entry lives on {E,W} or {N,S}, and C maps it to a vector with the same support, so a 2x2 off-diagonal
block is singular. (3) First-order perturbation theory gives every vector orthogonal to phi as a derivative; v_j.e constant and sum|phi_j|^2v_j = 0
give e = 0. Parametric transversality has the right dimensions (2 and 2). (4) Equal differentials give phi' = c phi, then D(k) = D(k') because phi has
full support.

**12. Theorem 2. OK.** It follows from 6-11 and Lemma 2.2. The remark after the proof, "so G is not connected", is not proved there: a hypersurface
need not separate (correction 11). For d = 3 it is true, since the number of critical orbits is locally constant on G and equals 4 or 6 by 4.5. It is
not used in the proofs.

**13. 4.1 (moduli). OK.** m_kl m_lk from cofactors; m_01, m_10 = (1-Sr2+2r_2^2 +- J)/2; (a) follows. In (b), Hermitian part zero gives CW-W^\*C^\* = 2i
beta, and the cyclic chain of quotients < 1 forces W = 0. The factorisation of J^2(r,0) is right, Omega is connected, and a path with J^2 > 0 cannot
reach r_2 = 1. The map to Omega is a proper submersion (J is bounded away from 0 over compact sets), so paths lift from any starting coin.

**14. 4.2 (critical points). OK.** I derived F from det(1-X) = 1-tr X+det X conj(tr X)-det X; sum psi_j = X-delta. (4.1), (4.2), F_omega =
(3/2)(c-kappa) and the determinant e_2 are right. J /= 0 implies c /= kappa, hence simple eigenvalues. The sum of the eigenphases is constant, so
there is no monodromy, and critical orbits are the critical points of omega_1.

**15. 4.3 (at most six). OK.** 4x beta p = Y^2-q_w; at a singular point d_w q_w = 4x beta Q_1 /= 0 (otherwise an eigenphase would increase by 2 pi
along a closed loop). Hence Disc vanishes to order mu; w^3 divides Disc and deg Disc <= 9. The coefficient of w^3 vanishes only for delta = 0, r_0 =
r_1r_2, where there are four non-degenerate points. *Second proof of the bound:* critical orbits solve |(Cu)\_0| = |(Cu)\_1| = 1, u = (1,X,Y), two
Laurent polynomials with the same hexagon of area 3 as Newton polygon, so there are at most 6 (Bernstein-Kushnirenko).

**16. 4.4 (two saddles with sigma_1 sigma_2 < 0). OK.** e_2 < 0 in both sign cases; sigma_1 is never 0, so the set is open and closed; the limit r_0
-> 0 gives two.

**17. 4.5 (types I, II, K). OK.** The other orbits have total Milnor number <= 4 and index 2. All cases checked, including two degenerate points
(index 0, impossible).

**18. 4.6 (coinciding levels). OK.** A1 = A^\*1 = 1, z' is a permutation of z, B = 1+(e^{it}-1)nn^\*. Identity: J = 0. Transposition: r_i = r_k.
3-cycle: J = +-(1-Sr2), i.e. f = 0, and strict triangle inequality for 1/r_j. K and T are null and K u T is closed in Omega: a limit of T outside T
has 1/r_0 = 1/r_1+1/r_2 and f = 0, and is a point of K.

**19. 4.7 (fixed r). OK.** S' = kappa G and delta' = -(1-kappa/c)G recomputed. On L one has c < kappa < -c/3, so delta increases and J^2 decreases.
This gives a = -kappa_\*, excludes components with delta < 0, and gives the list of types. sin delta(kappa_\*) > 0 and f = kappa^3(3kappa-2c) on K are
right.

**20. 4.8 (every component reaches r_\*). OK in all cases.** The cases are exhaustive: type II; type I with 1/r_0 >= 1/r_1+1/r_2 (B3), f < 0 (B4), f >
0 and L non-empty (B1, B2), f > 0 and L empty (B5).
- *Type II:* J^2 = (c-kappa)^2(4-theta^2)D^2/3 and f = (kappa^2+h)(theta^2-1)D^2/3 recomputed. With theta fixed, T (theta = +-1) is avoided; the
  middle saddle excludes K. At the end 3h ~ 2q/3 < 2q-q^2.
- *B1, B2:* on K, J^2 = c^4(1-theta)^3(1+3theta) and f = c^4 theta^3(3theta-2). So -1/3 < theta < 0 or 2/3 < theta < 1, and both signs are kept.
- *B3:* the set is convex and has r_\* in its closure; no K, no T there.
- *B4:* at delta = 0, f = 2r_0r_1r_2(g-1); g is homogeneous and convex in r_0, so g < 1 on the way to (B3).
- *B5, g >= 1:* g = t(cot A_0+cot A_1+cot A_2); the t-interval is non-empty because tan is superadditive; both ends tend to r_\*.
- *B5, g < 1:* on T, Sr2 = h^2E, J^2 = (1-h^2E)^2, kappa = +-(h/2)(4E-1)^{1/2}, and (4.1) holds with e^{-i delta} = S+ic. One maximum and one minimum
  force h^2E > 1. If the path meets K, this happens at delta^-, and (B1) or (B2) applies just before.

**21. 5.1 (levels of C_\*). OK.** Both sign cases recomputed; the squared equation reduces to 19y^2 = 20y^2. Only z^3 = +-1 is critical, so R is
continuous at C_\*.

**22. 5.2 (density). OK.** All Jacobians recomputed. (5.1) agrees with my own boundary values of M to 1e-10 ... 5e-8 at nodes from x = 0.05 to 3.12.

**23. 5.3 (inequalities). OK.** Superadditivity of det^{1/m}; Fatou applies because log|det N| is bounded above; Jensen with the probability measure
pi dm; pi >= 3/8.

**24. 5.4 and `cert_cstar.py`. OK, the arithmetic is rigorous.**
- R_60 is computed in integers. The cut-off of the propagation is allowed: one step changes each of a, b, a-b by at most 1.
- Densities are replaced by lower bounds on each cell: right end points for the decreasing ones, ball evaluation for the others, the s_0-cell always
  as a ball. The determinant is that of a smaller measure, and the cross terms use the lower end of H.
- The tail s_0 >= 16 is bounded with the correct powers (s_0^{-2}), with s_0^3 <= 32/(pi-x), a negative logarithm (asserted in the code) and the
  maximum of the weight.
- The rounding of the 25-digit strings is covered by 1e-15. The last step (1-lambda_max)(1-lambda_min) >= S^2 is right. The infinite series needs no
  estimate of its own: R >= R_60 is used from below, and Szego/Jensen from above.

**25. Section 6. OK.** Sigma is closed because the preimage of K u T is closed in the open set where all r_j are positive and different and J /= 0.
The limit coin is D_1C_\*D_2 (rows 0,1 give 1+2e^{ia}+e^{ib} = 0, so e^{ib} = 1, e^{ia} = -1). R is continuous there, so Delta(C_n) /= 0 for large n,
Delta is not identically 0 on the component, and its zero set is null.

**26. Section 7. OK, with a wording point (correction 12).** Relations of rows 1-3 and the reduction of row 4 verified: PCP^{-1} = iD^{-1}CD^{-1},
W_0^4 = -1, I W_0 I = -iW_0^{-1}, |F|^2 = 2/pi, |u^2|^2 = 8/pi-2. For rows 1-3 the symmetry proves only multiplicity *at least* two; that the other
eigenvalues differ is numerical. The fifth walk of the source, C_F^3, is not mentioned (correction 16).

**27. Section 8. OK.** 8.1 and 8.2 follow from [E, Theorem 1, end of Section 7] and Theorem 2. I checked the proof of [E, Theorem 1] as well (Section
5 below). R_2 = C^\*LC verified (error 5e-16). 8.3 describes the open point correctly.

**28. Section 9. ERROR in the last bullet (correction 1), not used anywhere.** Steps +2, -1, coin [[0,1],[1,0]]: from the first channel the walk
returns after 3 steps with probability 1, from the second it never returns, so R = diag(1,0). All levels of this walk are regular (omega' = 1/2), so R
stays simple for all coins near this one. For three-state walks on the line (steps 1, 1, -1) R is also simple in my numerics.

**29. Section 10. Incomplete** (corrections 2-6, 13).

## 4. Computations (all with my own code unless stated; numerical unless called rigorous)

**Reruns of the author's code.** All five scripts give output identical to the stored files.

**Eigenvalues of R(C_\*).** Two independent programs:

| Method | odd | even, small | even, large |
|---|---|---|---|
| Integral over the circle | 0.2273033 | 0.0609735 | 0.4327514 |
| Propagation, R_1200 (lower bound) | 0.2273017 | 0.0609718 | 0.4327496 |
| Claim (floating point) | 0.2273 | 0.0610 | 0.4327 |

**Second rigorous certificate** (exact R_60 from free amplitudes and the renewal equation; ball arithmetic over whole cells, no monotonicity used;
other grids):

| Quantity | Claim | Own certificate | True value (numerical) |
|---|---|---|---|
| int pi log det rho_even >= | -0.538283 | -0.528921 | -0.484398 |
| int log rho_odd >= | -0.326413 | -0.317953 | -0.292842 |
| S >= | 0.671637 | 0.674789 | 0.689983 |
| lambda_min(even) <= | 0.20505 | 0.19758 | 0.0610 |
| odd eigenvalue in | [0.22708, 0.27850] | [0.22708, 0.27237] | 0.2273 |
| lambda_max(even) >= | 0.43254 | 0.43254 | 0.4327 |

Both certify that R(C_\*) is simple.

**Statements of Section 4 on random coins.**
- 20000 Haar coins of U(3): 4 critical orbits in 16108 cases, 6 in 3892, never another number; sum of indices always 0.
- 4000 Haar coins: no violation of the J^2 formula, (4.1), (4.2), the sign of the Hessian, the rule for maxima, 4.4, 4.5 and 4.7.
- 3040 points of T: two levels coincide up to 1.7e-13. Points with f = 0 but without the triangle inequality: no coincidence.

**Paths of Proposition 4.8**, built from the text with my own code and followed by a tracker of all critical points (independent of Disc):
- 3000 random starts in all cases: number of critical orbits constant (4 on type I, 6 on type II) and no crossing of levels. Ten type II paths first
  stopped because my root finder lost a solution when two solutions had almost the same first coordinate. With another elimination all ten pass.
- 1500 further starts with the repaired solver: no failure.
- R at the ends of lifted paths tends to the spectrum of C_\*, for instance 0.060999, 0.227319, 0.432801 in case B1.

**Simplicity on random coins.** 4000 Haar coins of U(3), all eight component types present: all simple, smallest gap 0.0009, median 0.080. Three of
the coins with the smallest gaps were confirmed with the second program. 394 Haar coins of U(4), R_200: all simple, smallest gap 0.0027.

**Analyticity.** Chebyshev coefficients of R along segments with fixed r. Inside the components (type I on both sides of T, type II) they fall to the
noise level, about 2e-8, by order 8 to 12, as Proposition 3.1 predicts. Across T they decay slowly and independently of the resolution (8e-7 at order
12, 1e-7 at order 20), so T is a genuine wall. Across K my quadrature is not accurate enough for a conclusion.

**Square lattice.** 394 of 400 Haar coins passed the consistency tests (index sum 0, two grids agree); they have 16, 20, 24, 28 or 32 critical points.
So G has several components for d = 4 as well (numerical).

**Coins of the literature.** Source's four coins at N = 600: 0.6594083, 0.4069485 (twice), 0.2878883; 0.5518378, 0.3883359 (twice), 0.2884933;
0.8017246, 0.2411967 (twice); 0.6366178 (twice), 0.5464712. Eriksson's coins at N = 800: triangular 0.15114, 0.28789, 0.68798; square 0.17969,
0.47714, 0.62046, 0.72925, consistent with his gaps > 3/100.

## 5. Literature and credit

**L. Eriksson [E]**, AIRR ARR-2026-1SP3Q8Q68P8RQBSG v1, 15 December 2026, not peer reviewed (read in full; I found no later version). It proves gaps >
3/100 for one coin on each lattice and on open neighbourhoods, and says "It makes no assertion of almost sure simplicity."
- Used in the claim: only in Section 8 (Theorem 1 and the end of Section 7 of [E], for the square coin) and as comparison in Section 7. Theorems 1 and
  2 do not depend on it.
- Credit: right. Lemma 2.2 is Lemma 3 of [E] with the same hypothesis (almost every level regular), and the claim says so. "Only finitely many levels
  of C_sq are critical" is what the end of Section 7 of [E] proves. The PDF and the AIRR listing have different titles; give both.
- Proof of [E, Theorem 1]: checked completely, except the Lean files; no error. Text by hand. Symbols, determinants and free matrices of its Sections
  3 and 4 symbolically. In exact rational arithmetic with my own code: the blocks M_j (also against propagation in position space up to times 36 and
  34), the head energies 7775/4194304 and 1578453/536870912, all 19 coefficients of G (smallest 330904 and 94305/4), both Gram matrices, the signs of
  the determinants, 107/1000-625/8192 > 3/100. (The problem sheet says that the determinant displayed in its Section 3 lacks a factor t. In the PDF I
  read, v1, it is correct.)

**B. Kollar, M. Stefanak, T. Kiss, I. Jex**, Recurrences in three-state quantum walks on a plane, arXiv:1005.0688v2 (15 July 2010), Phys. Rev. A 82,
012303. *Not cited in the claim.* It contains the lattice and the walk (Eqs. (4)-(6)); for an arbitrary SU(3) coin the equation sin(3 omega/2) = sum
|C_jj| sin(-k.e_j+Arg C_jj+omega/2) (Eq. (33)), which is F = 0 of 4.2, and the stationarity condition (Eq. (35)), which is r_j cos psi_j = kappa; the
statement that saddle points are isolated unless two diagonal entries vanish; and the coin C_Rec = C_0^3 (Eq. (38)), whose walk is quasi
one-dimensional (Eq. (39)). [E] cites this paper for the lattice.

**Project scout report**, 5 December 2026 (repository history, commit cacdc69f). It has the symmetry lemma, the magnetic symmetry of the Fourier coin,
the one-dimensional reduction of C_0^3 with the numerical value 8/pi-2, and the conjecture of generic simplicity. [E, Section 8] credits these notes;
Section 7 of the claim does not.

**Standard theorems** (Poincare-Hopf, parametric transversality, Ehresmann, Morse lemma with parameters, Fatou, Jensen, concavity of det^{1/m}): the
hypotheses hold where they are used.

**Novelty.** I found no earlier result on the generic simplicity or multiplicity of this operator. Searched on 29 December 2026: arXiv (22 queries, 83
records), Hexagon (12 queries), AIRR catalogue (4749 records), zbMATH Open, Crossref, GitHub and the web. Not available: OpenAlex (daily limit
reached) and the Zenodo interface (access refused). The scout report had checked 26 works citing the source, none on this topic.

## 6. List of required corrections

*Statement and credit*
1. **Section 9, last bullet.** Replace "For two-state walks with constant coin on the line the statement is false: there R is a multiple of the
   identity for every coin ([BGVW], Section 4.1.3), so Theorem 1 is a two-dimensional phenomenon." by "For two-state walks with constant coin and
   steps +1, -1 on the line the statement is false: there R is a multiple of the identity for every coin ([BGVW], Section 4.1.3). For other steps this
   is not so: for steps +2, -1 and C = [[0,1],[1,0]], R = diag(1,0)."
2. **Section 1, "Triangular lattice".** Add: "This is the lattice called hexagonal in [BGVW], taken from Kollar et al. [K, Eqs. (4)-(6)]; it is not
   the honeycomb lattice."
3. **Section 4.2**, after "r_j cos psi_j = kappa for all j". Add: "(in the normalisation det C = 1 these are Eqs. (33) and (35) of [K])".
4. **Section 7, item 4**, after "*C_0^3*". Add: "(the coin C_Rec of [K, Eq. (38)], where it is shown that the walk is quasi one-dimensional)".
5. **Section 7, last paragraph.** Add: "The explanations of the four rows were first given, unaudited, in the project's scout report of 5 December
   2026; [E, Section 8] has proofs."
6. **Section 10.** Add [K]: B. Kollar, M. Stefanak, T. Kiss, I. Jex, Recurrences in three-state quantum walks on a plane, Phys. Rev. A 82, 012303
   (2010), arXiv:1005.0688v2.

*Precision in the proofs*

7. **Lemma 2.1.** Replace "chi = 1 near L, with support where omega is defined" by "chi = 1 near L, with support in the open set where omega is
   defined and grad omega /= 0 (possible since L is compact)".
8. **Proposition 3.1, Step 1.** Replace "with a field that vanishes at k_j only" by "with a field whose only zero on the level set {k: 1/z_j in spec
   U(k)} is k_j". (It also vanishes outside its support.)
9. **Same step**, at "(interpolated between the charts of C and C_0)". Add: "i.e. on the chain k = chi_1(x)k_C(y)+(1-chi_1(x))k_{C_0}(y), y = ((1+ie_1
   eta)x_1,(1+ie_2 eta)x_2), k_C the inverse of the chart of C, chi_1 = 1 for |x| < r/2 and 0 for |x| > r; there the denominator stays away from 0".
10. **Proposition 3.2 (3).** Replace "consider F(k,C) = grad_k omega(k,C) in R^2" by "on the open set of (k,C,lambda), lambda a simple eigenvalue of
   D(k)C with eigenvector phi of full support, consider F = grad_k omega in R^2".
11. **End of Section 3 and 8.3, "so G is not connected".** Replace by "For d = 3, G is not connected, because the number of critical orbits is locally
   constant on G and takes the values 4 and 6 (4.5)." For d = 4 mark the statement as numerical (16, 20, 24, 28, 32 critical points occur) or delete
   it.
12. **Section 7, items 1-3, "one double, two simple", "one double, one simple".** Replace by "one eigenvalue of multiplicity at least two; that the
   other eigenvalues are different from it is numerical".

*References and presentation*

13. The text refers to `refs/scout.md`, `refs/bgvw/`, `refs/eriksson-p303.pdf` and (in `NOTE.md`) `LOG.md`; these are not in the delivered folder. Add
   them or delete the references. Give both titles of [E].
14. Letters with several meanings: S (shift, sum of the sigma_j, bound in (5.2)); m (block size, measure dm, m_1, m_2, moments m_k, m_ij); A_j, B_j
   next to A(z), B; pi(x) next to pi; delta(g) next to delta; omega in 5.2. Rename at least S in (5.2), the weight pi(x) and the moments.
15. *Optional.* Say in Section 7 that the table of the source contains finite-time values (R_N, N about 105, cut to four digits). Otherwise a reader
   who compares 8/pi-2 = 0.5465 with 0.5462 sees a contradiction.
16. *Optional.* Section 7: add the coin C_F^3 = (w^{jk})/sqrt3, w = e^{2 pi i/3}, which the source's sentence includes. Text: "With D = diag(1,w,w^2):
   PCP^{-1} = wD^{-1}CD^{-1}, so R commutes with W_0 = D^{-1}P, W_0^3 = 1, with eigenvalues 1, w, w^2, and with I: j -> -j; I W_0 I = w^{-1}W_0^{-1},
   so I exchanges the eigenlines of 1 and w^2: an eigenvalue of multiplicity at least two (numerically 0.1895, 0.1895, 0.5086)." I verified these
   identities exactly. The scout report has this coin too (its Section 4.2(d)).

## 7. Verdicts

- **Theorem 1: VALID WITH MINOR FIXES** (corrections 7-10 for precision; 1-6 and 11-14 outside the logic of the proof).
- **Theorem 2: VALID WITH MINOR FIXES** (corrections 7-11).

*Limits of this audit.* The analytic steps were checked by hand, not formalised. The only computer-assisted part of the proof is the certificate of
Section 5, confirmed by a second rigorous program. Section 8 depends on [E, Theorem 1], which is not peer reviewed; I found no error in its proof. My
tests of components, paths and random coins are numerical and prove nothing by themselves.
