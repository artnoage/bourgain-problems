*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text; it is the agent that wrote report B, and this is its addendum. No human has checked it. The object is the audited version of `SQUARE-LATTICE.md` (sha256 `4cd3a536...`), Sections 3.4 and 4, and the text of finding M1 in `AUDIT-SQUARE-LATTICE-A.md`; "the note" and "the text" mean this version. The insertion (ii) and S2 are carried out in the published version in other words. (i), (iii), S1 and S3 are carried out there with the words of this report; in S1 it is also said what y_c and "numerator" mean. [T1] is `GENERIC-SIMPLICITY.md`. sha256 of the original report: `8571f286e6bd141dd7a0522c22899200ce9a2dbba0b40ff38c142876f42ce613`.*

# Audit E of `SQUARE-LATTICE.md`: Sections 3.4 and 4, second reading (three paragraphs and finding M1 of report A)

Auditor: an AI agent, 30 December 2026. Not peer review by a person.

**Object.** The audited version of `SQUARE-LATTICE.md`, sha256 `4cd3a536c195deb572e683c459e300c59534e11e628c5eb2f7376ec5bbce6c8b`, Sections 3.4 and 4, and the replacement text of finding M1 (Section 2 of `AUDIT-SQUARE-LATTICE-A.md`; sha256 of the original report: `0a8f6fd4966cac4c0f43d6acceffd8ed336966c66d77a3971786381fc977a26c`). Notation as in the text.

**Method.** I had no part in the wording of these paragraphs. I derived every step of 3.4 and Section 4 again on paper. My test programs are new. For 4.3 and 4.4 they take real coins, continue the double integral that defines M(z) to all six sheets, and do not use (4.1). Numerical results are evidence only; no verdict rests on them.

---

## 1. Verdicts

| Item | Verdict | What to do |
|---|---|---|
| "Submersions" (4.2) | **VALID** | nothing |
| "Near the critical values" (4.3) | **VALID** | two half sentences recommended (S1, S2; S2 is R5 of audit A) |
| "Uniformity" (4.4), as printed | **VALID WITH MINOR FIXES** | the reason named in M1 is missing, and it is needed |
| Replacement text of M1 | **VALID WITH MINOR FIXES** | correct and sufficient; three short insertions (Section 4.2 below) |
| 3.4 and the rest of Section 4 | **VALID** | one remark on notation (S3); I agree with R1 to R7 of audit A |

I found no gap and no false statement. No statement, formula or constant changes. With the text of Section 4.1 (or 4.2) below, everything that Sections 3.4 and 4 claim is proved, given Sections 1 to 3.3, [T1], and the ball arithmetic for p and c.

---

## 2. Answers to five questions

**Is every step proved?** In "Submersions" yes. In "Near the critical values" yes, but two reasons are not written down: why W has rank one at s_c, and why the inner integral returns to itself although the contour passes through the two critical values. In "Uniformity" no: audit A is right, the sentence "For |eps| < eps_1(lambda) it is the Y of Corollary 4.1" has no proof in the text. M1 supplies it.

**Are the domains right?** Yes.
- Section 4.3 works at the coin C(lambda,0) for |sigma| <= r. Nothing is said about how r depends on lambda. Section 4.4 works on |sigma| = rho. The bound |N| <= 2 excludes poles between the two circles only for 0 <= arg sigma <= pi, one twelfth of the six-fold cover. So a reason is needed.
- The region of M1, K|eps|^{3/2} <= |sigma| <= 2rho, contains both circles. Only the two small critical values lie inside its inner boundary; the third one is near -27.
- The six-fold cover is right: T_0, T_1+pi, T_2-2pi are periods over one cycle of the vanishing A_2-lattice, where T^3 = -1. So M, N and N' are single-valued after six turns.
- The splitting must be the one with Phi_lambda, the critical vector of the A_2 point at C(lambda,0). With phi+phi^perp the argument works only for |sigma| >> lambda^6, because J_1^(1) = T_0+T_1 and J_2^(1) = T_0+2T_1+T_2 grow like T_0. With Phi_lambda all terms with T_0 stand in the first diagonal entry, up to O(lambda^2).

**Is the Schur complement argument uniform in eps and lambda?** Yes. All constants come from a, b_j, B and the reduction term h, which are holomorphic in one fixed neighbourhood of (z_0,C_3), and from periods of the scaled curve, which do not depend on lambda. Order of choice: K large and rho small; then eps_0 with K eps_0^{3/2} < rho/4; then lambda_0. The argument holds for complex eps and complex lambda /= 0. This also proves "lambda = 0 included": M has a pole at lambda = 0, but N is bounded, so lambda = 0 is a removable singularity of N.

**Is it enough for step 10 in Section 4 of report A?** Yes. D is the zero set of polynomials f in the matrix entries. For fixed lambda, f(Y(lambda,.)) is holomorphic in |eps| < eps_0 and vanishes for real |eps| < eps_1(lambda), so it vanishes for all |eps| < eps_0. It does no harm that eps_1(lambda) may tend to 0 with lambda. Section 4.6 needs one fixed eps /= 0 and lambda -> 0, and eps_0 does not depend on lambda.

**Does the same hold for N'?** Yes, and it has to be said: for complex eps the integrand is N'N, not N^\*N. We have N'(sigma;eps,lambda) = N(conj sigma;conj eps,conj lambda)^\*, and the region is invariant under conjugation.

---

## 3. The check in detail

### 3.1 "Submersions" (4.2)

1. For real k the matrix U = zD(k)C is unitary, so C -> C exp(ihH) changes its eigenvalue e^{i Omega} by the factor 1+ih<Phi,H Phi>/|Phi|^2+O(h^2).
2. Modulo the Jacobian ideal (X,Y^2), resp. (X,Y^3), the h-derivative of the family X^2+P is sigma'+delta'Y, resp. s'+v'Y+u'Y^2. On X = 0 we have |Phi|^2 = 1+Y^2|psi|^2+O(Y^3). This gives the three formulas, with the term -|psi|^2<phi,H phi>.
3. Differentiate z_0D(k(Y))C Phi(Y) = e^{i Omega(Y)}Phi(Y) at Y = 0, where Omega' = 0: (1-U)psi = i(xi.V)phi. This is not 0, because xi /= 0 and phi has four non-zero entries (|phi_E| = |phi_W| and |phi_N| = |phi_S| at a critical point, and both are not 0 by assumption).
4. H = psi phi^\*+phi psi^\* gives d delta = dv = 2|psi|^2. H = psi psi^\* gives dv = 0, du = |psi|^4. So delta, resp. (u,v), is a submersion. It has a real-analytic right inverse; this gives the family C(lambda,eps) with C(0,eps) = C_3 that 4.4 uses.

### 3.2 "Near the critical values" (4.3)

1. J_j(e^6 s,+-e^4) = e^{2j-1}J_j(s,+-1), so the formula for eM is right, with a, b_0, b_1 taken at (e^6 s,+-e^4). For the sign - the critical values are +-2i/(3 sqrt3), not real. For the sign + they are s_c = -+2/(3 sqrt3), at y_c = +-1/sqrt3.
2. *Rank one.* L_1(s_c) = y_cL_0(s_c), so W(s_c) = L_0(s_c)(b_0+Y_cb_1) with Y_c = e^2y_c. Before the reduction of the higher J_j the numerator is b(Y) = b_0+b_1Y+h'P+hP'/2, and P = P' = 0 at Y_c. So b_0+Y_cb_1 = b(Y_c), a multiple of B(0,Y_c) = Phi_cPhi_c'^\*. This is the missing half sentence S1.
3. *Blocks.* In the adapted bases W has off-diagonal blocks O(e^2) and lower block O(e^4), and they vanish at s_c. So there the logarithm has a factor s-s_c. Hence eM = [[kappa_0J_0(1+O(e^2))+O(e), O(e)],[O(e), e(delta_0+O(e))]] and N = [[O(e),O(e)],[O(e),delta_0^{-1}+O(e)]], uniformly in s and theta.
4. |J_0| >= c > 0 for bounded real s, because P^{-1/2} has its argument in [-pi/2,0]. On the rest of the rotated part (|sigma| >= Lambda|delta|^{3/2}, Lambda large) the splitting phi+phi^perp suffices: |J_0| ~ |sigma|^{-1/6}, J_1 = O(|sigma|^{1/6}), and the other entries of b_0J_0 are O((|sigma|+|delta|)|sigma|^{-1/6}) = O(|sigma|^{5/6}+|delta|^{3/4}).
5. N' is the same with conj e.
6. *Return after four turns.* For fixed s, N(e^6 s;+-e^4) is a single-valued analytic function of e, so it returns when e makes one turn. The same holds for N'. As N'N is bounded, the integral over the fixed interval of s is analytic in e and returns, too (S2). In this form one need not speak of poles crossing the contour near s_c.
7. Spirals: the left one is a six-fold loop with density -F^-/sigma, traversed counterclockwise; the right one has density F^+/sigma, traversed clockwise. Both contributions are as stated: -12 pi i F^- and -12 pi i F^+.

### 3.3 "Uniformity" (4.4) and the replacement text of M1

1. *Formulas of the paragraph.* P = lambda^4(sigma+eps t-4t^3-t^4), J_j = lambda^{j-1}J_j^(1), the critical values, and Y = sum d_l(1-e^{i pi n/3})nu^\*\_{-6-6l-n}nu_n are correct. An equivalent form without coordinates is Y = (1/(12 pi i))(int_+ - int_-)N'N dm, with six counterclockwise turns starting at sigma > 0, resp. sigma < 0.
2. *T_0, T_1, T_2.* By 4.5, T_0, T_1+pi, T_2-2pi are the periods of dt/w, t dt/w, t^2dt/w over one vanishing cycle. With t = sigma^{1/3}tau they become sigma^{(2j-1)/6}F_j(eps sigma^{-2/3},sigma^{1/3}), F_j holomorphic near (0,0), F_0(0,0) = x_0 /= 0. So on all six sheets T_0 = sigma^{-1/6}x_0(1+O(K^{-2/3}+rho^{1/3})), T_1 = -pi+O(|sigma|^{1/6}), T_2 = 2pi+O(|sigma|^{1/2}). M1 says "T_1, T_2 are bounded" without a reason. The reason is needed, because J_1^(1) and J_2^(1) are not bounded.
3. *The displayed formula of M1* is the Taylor expansion of b_0+b_1y+b_2y^2 at y = lambda. Correct.
4. *First coefficient.* The reduction term h is holomorphic in all parameters: (b_0,b_1,b_2,h) -> b_0+b_1y+b_2y^2+h'P+hP'/2 is an isomorphism at the A_3^- point (functions holomorphic in |y| < R, with h and yh' bounded), hence also near it. Exactly, P = lambda^4 sigma and P' = lambda^3 eps at y = lambda, and b(lambda) is a multiple of B(0,lambda) up to O(P(lambda)). So b_0+lambda b_1+lambda^2b_2 = kappa_0(1+O(lambda))Phi_lambda Phi_lambda'^\*+O(lambda^4|sigma|+lambda^3|eps|), as M1 says. Multiplied by lambda^{-1}T_0 the error is O(lambda^2), because |eps||sigma|^{-1/6} <= |eps|^{3/4} for K >= 1.
5. *Blocks.* Left and right vectors differ for complex parameters, so two bases are needed: (Phi_lambda,E) on the left, (Phi_lambda',E) on the right, E a fixed basis of phi^perp. Then the first entry is lambda^{-1}kappa_0T_0(1+O(lambda))+O(1), the off-diagonal blocks are O(1), and the last block is delta_0+O(lambda) (b_1 has no component in phi^perp x phi^perp at the A_3^- point). |T_0| is bounded below by a constant times rho^{-1/6}. So the Schur complement is not 0 for small lambda, and N = [[O(lambda),O(lambda)],[O(lambda),delta_0^{-1}+O(lambda)]].
6. *The two circles and the two coordinates.* Both level coordinates are the phase of z plus a function of C. So the sigma of 4.3, for the coins C(lambda,eps) near the fold coin C(lambda,0), is lambda^4(sigma-(sigma_1+sigma_2)/2), where sigma_1, sigma_2 are the two small critical values and (sigma_1+sigma_2)/2 = eps^2/144+O(eps^3). For fixed lambda take a circle of radius r_1 < lambda^4 rho in 4.3. For |eps| < eps_1(lambda) it lies in the region of M1. N'N dm is a holomorphic 1-form on the six-fold cover of the region, so both six-fold integrals are equal.

---

## 4. Corrected texts

### 4.1 "Uniformity", first part (contains M1)

It replaces the paragraph from its beginning to "for all |eps| < eps_0, 0 < lambda < lambda_0." The rest, from "If N = sum nu_n sigma^{n/6}" on, stays.

```text
*Uniformity.* Take a real-analytic family of unitary coins C(lambda,eps), C(0,eps) = C_3 (the A_3^- coin), with u = 6lambda^2, v = (-8+eps)lambda^3 (Section 4.2, submersions), and put s = lambda^4(sigma+3-eps), y = lambda(1+t),
T_j = int t^j(sigma+eps t-4t^3-t^4)^{-1/2}dt (conventions as for J_j). Then J_j = lambda^{j-1}J_j^(1)(sigma,eps) with J_0^(1) = T_0, J_1^(1) = T_0+T_1, J_2^(1) = T_0+2T_1+T_2; the critical values are -+eps^{3/2}/(3 sqrt3)+O(eps^2) and -27+O(eps).
Choose K large and rho > 0 small, then eps_0 with K eps_0^{3/2} < rho/4, then lambda_0. Let Z = {sigma /= 0: K|eps|^{3/2} <= |sigma| <= 2rho}.
*Claim.* For all complex eps, lambda with |eps| < eps_0, 0 < |lambda| < lambda_0 the functions N and N' are holomorphic on the six-fold cover of Z and bounded there by a constant that does not depend on sigma, eps, lambda.
*Proof.* By 4.5, T_0, T_1+pi, T_2-2pi are the periods of dt/w, t dt/w, t^2dt/w, w^2 = sigma+eps t-4t^3-t^4, over one vanishing cycle. With t = sigma^{1/3}tau they become sigma^{(2j-1)/6}F_j(eps sigma^{-2/3},sigma^{1/3}), j = 0, 1, 2, with F_j holomorphic near (0,0), F_0(0,0) = x_0 /= 0.
So on all six sheets T_0 = sigma^{-1/6}x_0(1+small), T_1 = -pi+O(|sigma|^{1/6}), T_2 = 2pi+O(|sigma|^{1/2}). Now
 sum_j b_jJ_j = lambda^{-1}(b_0+lambda b_1+lambda^2b_2)T_0 + (b_1+2lambda b_2)T_1 + lambda b_2T_2.
Let b(y) = b_0+b_1y+b_2y^2+h'P+hP'/2 be the numerator before the higher J_j are reduced (h holomorphic in y and in all parameters). At y = lambda we have P = lambda^4sigma, P' = lambda^3eps, and b(lambda) is a multiple of B(0,lambda) up to O(P(lambda)).
So, with Phi_lambda = Phi(0,lambda), Phi_lambda' = Phi'(0,lambda),
 b_0+lambda b_1+lambda^2b_2 = kappa_0(1+O(lambda))Phi_lambda Phi_lambda'^* + O(lambda^4|sigma|+lambda^3|eps|).
Multiplied by lambda^{-1}T_0 the error is O(lambda^2), because |eps||sigma|^{-1/6} <= |eps|^{3/4} on Z. Let E be a fixed basis of phi^perp; take the bases (Phi_lambda,E) on the left and (Phi_lambda',E) on the right. The first diagonal entry of M is lambda^{-1}kappa_0T_0(1+O(lambda))+O(1),
the off-diagonal blocks are O(1), and the last block is delta_0+O(lambda), because b_1 has no component in phi^perp x phi^perp at the A_3^- point. |T_0| is bounded below on Z. So for |lambda| < lambda_0 the last block and its Schur complement are invertible, and
 N = [[O(lambda),O(lambda)],[O(lambda),delta_0^{-1}+O(lambda)]].
All O are uniform, because a, b_j, B, h are holomorphic in one neighbourhood of (z_0,C_3). Finally N'(sigma;eps,lambda) = N(conj sigma;conj eps,conj lambda)^*, and Z is invariant under conjugation. []
So N, N' are analytic in (sigma^{1/6},eps,lambda) for rho/2 <= |sigma| <= 2rho, |eps| < eps_0, |lambda| < lambda_0; lambda = 0 is included, because N, N' are bounded (removable singularity). Let
 Y(lambda,eps) = (1/(12 pi i))(int_+ - int_-)N'N dm,
where int_+, int_- run six times counterclockwise over |sigma| = rho, starting at sigma = rho, resp. sigma = -rho, with the boundary values there (N'N = N^*N for real eps). It is analytic for |eps| < eps_0, 0 < lambda < lambda_0.
Fix lambda. The level coordinate of 4.3 at C(lambda,0) is lambda^4(sigma-O(eps^2)), because both coordinates are the phase of z plus a function of C. Take in 4.3 a circle of radius < lambda^4rho. For |eps| < eps_1(lambda) it lies in Z (in the unit lambda^4), and N'N dm is a holomorphic 1-form
on the six-fold cover of Z, so its six-fold integrals over the two circles are equal. So for real eps with |eps| < eps_1(lambda), Y(lambda,eps) is the Y of Corollary 4.1 and lies in D. D is given by polynomial identities; so, by the identity theorem in eps, Y(lambda,eps) lies in D for all |eps| < eps_0, 0 < lambda < lambda_0.
```

### 4.2 Shorter variant: M1 with three insertions

(i) Replace "Here T_1, T_2 are bounded and T_0 = sigma^{-1/6}x_0(1+small)." by

```text
By 4.5, T_0, T_1+pi, T_2-2pi are the periods of dt/w, t dt/w, t^2dt/w over one vanishing cycle. So on all six sheets T_0 = sigma^{-1/6}x_0(1+small), T_1 = -pi+O(|sigma|^{1/6}), T_2 = 2pi+O(|sigma|^{1/2}).
```

(ii) Replace "with respect to Phi_lambda and a complement" by

```text
in the bases (Phi_lambda,E) on the left and (Phi_lambda',E) on the right, E a fixed basis of phi^perp,
```

(iii) Add at the end

```text
All this holds for complex lambda, 0 < |lambda| < lambda_0, with a uniform bound for N; so lambda = 0 is a removable singularity of N. The same holds for N', because N'(sigma;eps,lambda) = N(conj sigma;conj eps,conj lambda)^* and the region is invariant under conjugation.
So N'N dm is a holomorphic 1-form on the six-fold cover of the region, and its six-fold integrals depend neither on the circle nor on the level coordinate (the one of 4.3 is lambda^4(sigma-O(eps^2))).
```

### 4.3 Recommended half sentences

**S1** (4.3, after "W = b_0L_0+e^2b_1L_1 has rank one at s_c"):

```text
(at Y_c = e^2y_c we have P = P' = 0, and L_1(s_c) = y_cL_0(s_c); so W(s_c) is L_0(s_c) times the numerator at Y_c, a multiple of B(0,Y_c))
```

**S2** (4.3, after "the integrand on the inner part has returned to itself"; the same as R5 of audit A):

```text
For fixed s the integrand is analytic in e, and it is bounded; so the integral over the inner part is analytic in e and returns to its value when e makes one turn.
```

**S3** (3.4, proof, before "Solve (3.1)"; wording only). The letters psi, chi have two meanings in 3.4:

```text
(From here on psi and chi are the vectors of 3.1, chi = (C-1)psi, and not the Taylor coefficients in the statement.)
```

---

## 5. Section 3.4 and the rest of Section 4

I derived again and found correct:
- 3.4: the first two components (i rho/tau)(-1/v_1,1/v_2), the limit <phi,psi> -> 1/(2 tau v_1v_2ab), both parities, and the use of X = O(Y^2) on the level curve;
- 4.1; formula (4.1) with kappa_0 = i Jac/(4pi), the reduction J_3 = (u/2)J_1+(v/4)J_0, the b_j (the terms from the Y-dependence of the Jacobian, R3, only add terms of higher weight), the weights;
- 4.3: (4.2), the claim, Corollary 4.1 and its continuation along A;
- 4.4: (4.3), (4.4);
- 4.5: the case k = 2, the table for T, the zeros (4.5), all G_ij, both determinants, and c = 0.3017617 from the listed constants;
- 4.6: the orders lambda^6, lambda^6, lambda^8, O(lambda^10).

I looked for further places where something is proved on one domain and used on another (the definition of F^+-, Y along A, S_ij(eps) on |sigma| = rho, the identity theorem in eps). I found none.

---

## 6. Numerical tests (evidence only)

Programs and outputs: `checks/square-lattice-audit-e/`. Working precision 60 digits, except where noted.

**Submersions.** 15 A_2 coins and 15 A_3^- coins: the formulas for d delta, dv, du against the critical levels of C exp(ihH) agree up to a relative error 5e-13.

**Near the critical values.** Five coins with |delta| between about 1e-6 and 1e-4, theta in 33 steps from -8pi to 8pi, distances 1e-1 to 1e-9 (in s) from both critical values for the sign +, and s = -3, -0.5, 0, 0.5, 3 for the sign -. Throughout 1.74 <= |N| <= 1.99, while |M| goes up to 164. N(8pi) = N(-8pi) = N(0), but N(2pi), N(4pi), N(6pi) differ from N(0).

**M1.** Nine real coins C(lambda,eps) near five random symmetric A_3^- coins, lambda = 0.1, 0.05, 0.001, eps = 1e-6 to 0.05; two to four circles each, from |sigma| = 0.3 down to 1e-7; all six sheets.
- The winding number of det M along the six-fold circle is -1 on all 33 circles, as for sigma^{-1/6}. So det M has no zero between the circles on any sheet.
- max|N| is between 1.10 and 1.54.
- The off-diagonal blocks grow in the splitting phi+phi^perp (for example 4.2 -> 18.9) and stay bounded in the splitting of M1 (2.2 -> 1.8).
- Y is the same on all circles of a coin (relative differences at most 2e-10, in most cases below 1e-16; the number of nodes is the limit).
- The bound of the corrected text: max|N-diag(0,delta_0^{-1})|/lambda over the six-fold circle in the splitting phi+phi^perp, with delta_0 taken from M at C_3 itself, for eps = 1e-6 and lambda = 0.1, 0.05, 0.025, 0.0125. First coin: 3.77, 3.71, 3.70, 3.70 on |sigma| = 0.3 and 1.87, 1.88, 1.88, 1.89 on |sigma| = 1e-6. Second coin: 4.49, 4.39, 4.38, 4.37 and 2.33, 2.34, 2.35, 2.36. Third coin: 4.20, 4.14, 4.15, 4.15 and 2.07, 2.11, 2.13, 2.14. So the error is O(lambda), uniformly in sigma.

**End to end: (4.4) and 4.6.** Y computed from its definition on |sigma| = 0.3 for real coins C(lambda,0.1), against the leading term of (4.4) with a, kappa_0, phi, psi, chi of C_3 and my own values S_ij(0.1):

| lambda | 1st eigenvalue x 2pi/lambda^6 | 2nd x 2pi/lambda^6 | 3rd x 2pi/lambda^8 | 4th x 2pi/lambda^10 |
|---|---|---|---|---|
| 1e-3 | -3.334e-8 | 5.205e-7 | 1.000e-5 | -5.42e-8 |
| 1e-4 | -1.521e-8 | 5.503e-7 | 2.110e-5 | -5.42e-8 |
| 1e-5 | -1.354e-8 | 5.534e-7 | 2.362e-5 | -5.42e-8 |
| (4.4), lambda -> 0 | -1.335e-8 | 5.538e-7 | 2.393e-5 | (only O(1) claimed) |

The differences decrease like lambda. So the four eigenvalues have the orders and signs that 4.6 states. (For lambda >= 0.025 the terms O(lambda) in (4.4) still dominate; the text claims the error only for fixed eps and lambda -> 0.)

**Constants of 4.5.** From my own period integrals (double precision, eps = 0.01, 0.02, 0.04, extrapolated to 0): S_02, S_12, S_22, S_03, S_13, S_23, S_33 agree with the text up to relative errors 5e-7, c = 0.3017619. The eight quantities that vanish by (4.5), divided by eps^3, are below 1e-10.

**3.4.** Six random symmetric A_3^- points: the formulas of the proof hold with relative errors of the order rho (rho = 1e-6, 1e-7).

*A correction made on the way:* in the first test of "Near the critical values" one coin did not return after four turns. The reason was my contour: a pole of the integrand on the second sheet lay inside its rotating part. With a smaller rotating part the coin returns.

---

## 7. Limits

- Sections 1 to 3.3 and 5 to 13 are not part of this addendum. [T1, Prop. 3.1] was used as proved in [T1].
- I did not run the ball arithmetic of 4.5 again. That p /= 0 and c /= 0 rests on `foldball.py` and on the ball computations mentioned in the text; my own values are double precision.
- Small constants (rho, eps_0, lambda_0) were not made explicit; the proof does not need them.
