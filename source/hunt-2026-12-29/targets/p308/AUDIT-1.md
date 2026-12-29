*Written by an independent AI agent (Grok Bot using Grok Build) for the version before the corrections, sha256 `30d8c9b90b14f7332f44f579ed2aedd42bbaf4b3abc013985219b2e1c0036892`; line numbers refer to that version. The required corrections are carried out in `RESULT.md` in this folder (its Section 10 lists them). No human has checked the proof or this report.*

# Referee report on RESULT.md (P308), Sections 0-6

**Object.** "P308 - the smallest non-negative Lyapunov exponent on the periodic strip", version of 29 December 2026, 787 lines,
sha256 `30d8c9b90b14f7332f44f579ed2aedd42bbaf4b3abc013985219b2e1c0036892` (checked). "l. n" = line n of that file. Sections 7-9
belong to another referee; I use Section 9 only where it draws conclusions from Sections 0-6.

**Method.** Every step of Sections 1-6 was derived again by hand. Every identity and inequality that can be tested on a small
cylinder was tested with my own programs (tests, not proofs). The quoted sources were opened at the places quoted. This review was
done by an AI agent; it is not a human review and nothing in it is formally verified.

---

## 0. Result

| | verdict |
|---|---|
| **Theorem A** | **VALID WITH MINOR FIXES** |
| **Theorem B** | **VALID WITH MINOR FIXES as a conditional statement**; its truth rests on unrefereed, mostly AI-generated planar theorems |
| **Theorem C** | **VALID WITH MINOR FIXES**; the proof is complete, the missing credit in Section 6 is a required fix |

I found **no mathematical error in Sections 1-6**. The problems are in the coverage, the credit and some statements about what is known.

Most serious issues, in this order:

1. **The question (every bounded density) is not answered** by A, B, C. The class of Theorem C contains no law with a finite first
   moment, so neither the Gaussian law nor any law with compact support; its power of W is worse than W^{-91}.
2. **Theorem C: missing credit, and superseded in W if a recent preprint is right.** The main step (Lemma 9) is in the OpenAI manuscript (Section 3, p. 7)
   and, in exactly this form, in S. Hokanson's Cauchy paper of 22 December 2026. If that paper is right, it gives for the laws of
   Theorem C a bound that does not depend on W, for the strip with free sides directly and for the cylinder through Theorem A.1.
3. **The coverage of Theorem A is described too pessimistically.** For *every* law with (L), Theorem A is already *unconditional* at large
   disorder, at large energy and, if the law is bounded on that side, at the outer edge of the spectrum (2.3). The manuscript does not say so,
   and l. 367, 783 and 785 say the contrary; for example the energies E = +-(4+h) of case B3 are not open.
4. **Theorem B omits two available inputs** (B4: Cauchy component, Hokanson; B5: a large class of regular densities, Zenodo 24404912) and
   does not say that its inputs are not independent: Barez and Yang-Yin both build on the method of the OpenAI manuscript.
5. **An unverified lead** (5.6) says that a bound of order 1/W for Cauchy potentials was already known to others. No novelty should be
   claimed for Theorem C before this is cleared up.
6. Wording: "and nothing else" (l. 32) is not accurate (Furstenberg-Kesten and Goldsheid's Zariski-density theorem are also used).

---

## 1. Claims as stated

Setting: H = A + V on S_W = Z x Z_W, W >= 3, V i.i.d. with a density rho satisfying (L): rho <= K and int |v|^beta rho < infinity for
some beta in (0,1]; 0 < s <= s_0 = min(1/4, beta/9).

* **Theorem A.** Let b_R(E) = (1 + C~ |Gamma(Q_R)|)^2 sum_{Gamma(Q_R)} E|G_{Q_R}(0,u;E)|^s (planar box, Dirichlet condition).
  (1) b_R(E) < 1 implies gamma_W(E) >= |log b_R(E)|/(s(R+1)) for all W >= max(3, 2R+2). (2) Then inf_{W>=3} gamma_W(E) > 0.
  (3) The same uniformly on a compact set of energies on which the criterion holds pointwise. (4) Exponential decay of
  E|(H_{T_l}-E)^{-1}(x,y)|^q on arbitrarily large tori implies b_R(E) -> 0.
* **Theorem B (conditional).** inf_W gamma_W(E) > 0, locally uniformly in E, for (B1) lambda * Gaussian, lambda <= lambda_0(kappa),
  |E| <= 4-kappa; (B2) Y + sigma Z, Y bounded, Z Gaussian, all sigma > 0, all E; (B3) the uniform law on [-h,h], all h > 0, |E| < 4+h.
* **Theorem C (unconditional).** V = kappa C + Y, C standard Cauchy, Y independent with some finite absolute moment. Then
  gamma_W(E) >= c W^{-1-10/s} for all W >= 3 and all real E, with s <= beta'/9, beta' < min(1,beta), c depending only on the law.

## 2. Do they answer the question?

### 2.1 Same objects as in Bourgain's paper (arXiv:1305.0176v1)? Yes.

| | Bourgain | manuscript |
|---|---|---|
| operator | lambda V + Delta (introduction), V + Delta (Section 2) on Z x Z_W, "i.e. periodic bc"; by his (2.8) Delta is the adjacency matrix | A + V, the coupling constant is absorbed in the density |
| law | i.i.d., bounded density, nothing else stated | bounded density **and** a finite absolute moment |
| exponents | "its positive Lyapounov exponents", bound C^{-W (log W)^4} for all of them (Corollary 6) | gamma_1 >= ... >= gamma_2W, gamma_{2W+1-i} = -gamma_i, gamma_W = smallest non-negative one |
| widths | W >= 1 | W >= 3 |

W = 1, 2 are left out (for W = 2 the cycle degenerates). This is harmless for a question about large W. For W = 3 the planar criterion
can be used only with R = 0; in general all widths W < 2R+2 rest on the Goldsheid-Margulis theorem (A.2, A.3) or on Theorem C.

### 2.2 What is covered by Sections 0-6

| law | energies | widths | bound | status |
|---|---|---|---|---|
| any law with (L), V = lambda v | all real E | all W >= 3 | gamma_W >= log(lambda) - C(rho), non-trivial for large lambda | unconditional, classical regime; **not in the manuscript** (2.3) |
| any law with (L) | \|E\| >= E_0(rho) | all W >= 3 | independent of W | same |
| any law with (L), bounded above (below) | a neighbourhood of the top (bottom) of the planar spectrum, the edge included | all W >= 3 | independent of W | same |
| kappa C + Y | all real E | all W >= 3 | c W^{-1-10/s}, exponent > 91 | Theorem C, unconditional |
| B1, B2, B3 | as stated | all W >= 3 | independent of W | conditional on one planar theorem each |
| **B4** (missing): kappa C + Y, every kappa > 0 | all real E | all W >= 3 | independent of W | conditional on Hokanson, Theorem 1.3 (5.4) |
| **B5** (missing): the class R* of Zenodo 24404912, with a finite moment | E in O = U + (-4,4) | all W >= 3 | independent of W | conditional on that record and on the OpenAI manuscript (5.3) |
| **every other bounded density, weak or moderate disorder, energies inside the spectrum** | - | - | - | **not covered** (Sections 7-8 are not judged here) |

So P308 as posed is **not solved** by Theorems A-C; the manuscript says this itself (l. 32, 783). Bounded densities without any finite power moment
are outside all of this. The laws of Theorem C: if E|V| < infinity then, by Fubini, E|kappa C + y| < infinity for almost every value y of Y, which is
false. So no Gaussian law, no compact support.

### 2.3 Three unconditional cases of Theorem A that the manuscript omits

All three are classical localization regimes: see Aizenman-Schenker-Friedrich-Hundertmark (ASFH, arXiv:math-ph/9910022), p. 7 ("high disorder or extreme
energies", with reference to Aizenman-Molchanov) and Theorem 4.3 with Remark 2, pp. 31-32 (edges); for large |E| also Barez, p. 8. They need no recent
input. The step to gamma_W is Theorem A.1. The arguments are short and I checked them by hand:

* **(U1) Large disorder.** V = lambda v, v with density rho_1 satisfying (L). Affine functions of lambda v are affine functions of v, so the
  *best* constant D_s of Lemma 2 does not depend on lambda, while C_s = (8K_1/lambda)^s/(1-s) -> 0. With R = 0,
  b_0(E) = 4(1+4C~)^2 E|V-E|^{-s} <= 4(1+4C~)^2 C_s, so A.1 gives **gamma_W(E) >= log(lambda) - C(rho_1) for all lambda >= 1, all W >= 3
  and all real E.** (The constant printed at l. 139 grows with lambda; the invariance has to be stated.)
* **(U2) Large energy.** For a fixed law with (L), E|V-E|^{-s} -> 0 as |E| -> infinity. So b_0(E) -> 0, and there is E_0(rho) with
  inf_{W>=3, |E|>=E_0} gamma_W(E) > 0. Consequence: if the criterion holds at every real energy (case B2), then "locally uniformly in E" can be
  replaced by "uniformly in all real E".
* **(U3) Outer edges.** Let h_+ = ess sup V < infinity. Then b_R(4+h_+) -> 0. Neumann bracketing with cells of side about R^{1/4} and
  Hoeffding's inequality give P(dist(4+h_+, spec H_{Q_R}) < c R^{-1/2}) <= C R^2 exp(-c R^{1/2}) (Lifshitz tail). Off this event the
  Combes-Thomas bound gives |G_{Q_R}(0,u)| <= C R^{1/2} exp(-c R^{1/2}) for |u| = R; on it use Cauchy-Schwarz and Lemma 1 with exponent 2s.
  By Lemma 8 this extends to a neighbourhood, and A.2, A.3 give all W >= 3. The lower edge is the same. So in case B3 the energies
  **E = +-(4+h) are covered without any planar input**, and with l. 366-367 and (U2) case B3 becomes a statement uniform in *all* real E.

What stays open for general densities is therefore weak or moderate disorder at energies away from the outer edges.

---

## 3. Step-by-step check

38 items. No mathematical ERROR. Two GAPs: item 12 (cosmetic) and item 22 (closable). Three ERRORs of attribution or wording: items 33, 34, 35. Items 36-38 are
sentences to update.

**Section 1**

1. **Condition (L), l. 41-46. OK.** The moment is an assumption that the question does not have. Since beta <= 1, both minima (s_0 here, and
   s <= min(s_0,1/8) in 6.5) are redundant: s_0 = beta/9 <= 1/9.
2. **Existence of the Green functions, l. 48-51. OK.** det(H_Lambda - E) is affine in each V_x with leading monomial prod V_x, so it is not the
   zero polynomial, and its zero set has Lebesgue measure 0. The exceptional set depends on E; everywhere E is fixed first, so this is enough.
3. **Exponents, l. 53-61. OK.** E log^+ ||T^{+-1}|| < infinity follows from (L); T is symplectic; order and symmetry are correct.
4. **b_R(E), l. 63-69. OK.** |Gamma(Q_R)| = 4(2R+1).

**Section 2** (no constant depends on W, on the graph or on E)

5. **Lemma 1. OK.** One site: P <= 2K/t. Two sites: the three regions, the area 2(delta + (1-delta)log(1-delta)) <= 2 delta^2, and
   4K/t + 4K^2/t^2 <= 8K/t for t >= K are right; integration gives (8K)^s/(1-s). The bound is conditional on all other potentials, as used later.
6. **Lemma 2. OK.** (2.1) is right; Hoelder with exponents 3,3,3 needs (1+|V|)^{9s}, hence 9s <= beta; c_1, M, c_2 and
   D_s = c_1 (8/3)(1+M)^{2s} c_2^{-s} are right. l_2 = 0 is allowed; l_1, l_3 must not vanish identically, and they do not. Remark: this D_s is not
   invariant under V -> lambda V although the best constant is; see (U1).
7. **Lemma 3. OK.** (i) and (ii) use Lemma 2 once in each variable; for almost every value of one variable the restricted denominators are
   not identically zero; all integrands are non-negative, so Fubini applies.
8. **Lemma 4. OK.** (2.2)-(2.4) are right with their signs. In (2.5) the cofactor contains neither V_v nor V_{u'}, G_Q(x,u) depends only on V_v
   and G_{Q^c}(v',y) only on V_{u'} of this pair, so Lemma 3(i) applies; Q and Q^c are independent. In (2.7) the case v' = a' needs
   D_s C_s <= C~, which holds because D_s >= 1. The final constant is right.

**Section 3**

9. **Lemma 5. OK.** The cell stays inside Omega_n and away from y under the two stated conditions; the number of steps is at least
   (n-1)/(R+1) - 1; the ends of Omega_n are not reached; the largest value g <= C_s is used only at the last step.
10. **Lemma 6. OK.** (3.1)-(3.3) are right. The important point, a W-dimensional space of initial data that is expanded, is done correctly:
    v -> (u_1,u_0) is injective and max-min gives sigma_W(A_n) >= 1/(N_n d_n). W is fixed while n -> infinity, so the factor 2W^2 is harmless.
    Limits: the left side converges almost surely to gamma_W(E) (Furstenberg-Kesten), the lower bound holds with probability tending to 1;
    this is enough. No exchange of limits is needed.
11. **A.1. OK** for W >= max(3,2R+2). For W = 2R+2 two outer neighbours can coincide, the pairs do not.
12. **(3.4), l. 248-253. OK for N >= 1; GAP (cosmetic) for N = 0**, where the slice 0 has to be counted twice. Write "N >= 1"; only this is used.

**Section 4**

13. **Lemma 7. OK.** Block identities, dimension W+1, (4.1), then convergence in probability (this uses only gamma_W > 0 and tightness from
    Lemma 1), the cut between the slices -1 and 0, and uniform integrability with an exponent s' in (s,1).
14. **Lemma 8. OK.**
15. **A.2 (Goldsheid-Margulis). OK.** I checked the quotation in Macera-Sodin (Ann. Henri Poincare 23 (2022) 4227-4247, refereed; read as
    arXiv:2110.00097v2) and its hypotheses for this model. (A): (L), L_x = 1. (B): 1 is in the support of the hopping. (C): the support of
    one V_x contains two points, so V - V contains multiples of each e_i e_i^T (rank one); a common invariant subspace is spanned by coordinate
    vectors and invariant under J, and the cycle is connected. The simplicity of the spectrum gives gamma_W > 0. I did not open the two primary papers
    (Goldsheid-Margulis, Russian Math. Surveys 44 (1989) no. 5, 11-71; Goldsheid, Comm. Math. Phys. 174 (1995) 347-365).
16. **A.3. OK.** Continuity of the *criterion* (Lemma 8), not of the exponent, is used; finitely many radii, then finitely many widths. By (U2) the
    result is uniform on all of R if the criterion holds at every real E.
17. **A.4. OK.** For fixed R a torus with l >= 2R+2 is taken; the constants A_0, a do not depend on l. Cauchy-Schwarz with 2s <= 1/2 and 2s <= q, and
    d(0,w') = R+1, are right; the powers of R are right, also in the remark at l. 328.
18. **Remark on the literature, l. 330-333. OK, but say it more clearly**: A.1 is the finite-volume criterion of ASFH (Theorem 1.2, p. 7, and
    Theorem 3.2, p. 22, for G x S) plus Lemma 6. For unbounded support Lemma 2 is needed, because they verify their decoupling condition only for
    bounded support (Lemma C.3, p. 42).

**Section 5**

19. **B1. OK.** Yang-Yin, hexagon:2612.01988v3, Theorem 1 says what is used (moment 1/2, every torus, max-norm distance).
20. **B2. OK.** Barez, hexagon:2612.00422v1, Proposition 6 (p. 4) says what is used (moment s/2, tori of side 3^N, N >= N_E).
21. **B3. OK for |E| < 4+h and |E| > 4+h.** OpenAI manuscript (family 261, 23 September 2026), Theorem 10.1 (p. 67) says what is used. The Neumann series
    at l. 366-367 is right.
22. **"The two energies E = +-(4+h) are not covered", l. 367. GAP, closable** by (U3) with classical tools.
23. **"word for word", l. 345. OK in substance**; one has to match q (1/2 or s/2) and the sides l, so "after matching q and l" is more exact.
24. **Status table, l. 369-377. OK but incomplete.** The three inputs are not independent. Barez, p. 2: his bulk estimate "adapts the finite-volume mechanism in
    Sections 3-10 of the September 2026 OpenAI preprint"; Yang-Yin, p. 6: "follows the scattering method of [114, §§3-10] for uniform disorder"
    ([114] = the same manuscript). A systematic error of the method could hit all three. The strongest independent control is the formal proof registered for B1; for B2 there is
    an unregistered Lean development of a different statement; for B3 there is none.

**Section 6 (Theorem C)**

25. **The class, l. 383-390. OK.** Density <= 1/(pi kappa); (L) holds with beta' < min(1,beta).
26. **6.1. OK.** Gc - Gc^* = 2i Gc^* Y Y^T Gc gives (6.1) and S^*S = 1. The kernel statement is right.
27. **Lemma 9 (average over one Cauchy variable). OK.**
    *Analyticity.* w = z/(1-zb), z = (t+i)/(t-i). The closed lower half plane of t, with infinity, corresponds to |z| <= 1; there w is analytic if
    |b| < 1 (its pole is in the upper half plane) and it vanishes at t = -i. So E w = 0.
    *Integrability.* None is lost at infinity: |w| <= 1/(1-|b|) on the real line, and E|w|^2 = 1/(1-|b|^2) = 1/m.
    *Difference.* It is exactly m (f_a - mean of f)^2 >= 0. The case m = 0 is fine. Q_S(f) is finite by unitarity, so no expectation is undefined.
    The scale must be that of the port; with another law or another scale the inequality can fail (Section 4).
28. **Lemma 10. OK.** ||Gc|| <= 1/kappa, ||Y^T Gc||, ||Gc Y|| <= kappa^{-1/2}; ||B||_HS^2 = 4NW/N^2 (each of the 2NW longitudinal bonds gives two
    entries); transversal bonds do not contribute because phi depends only on |j|.
29. **6.3 (closing the ports one after the other). OK.** At step k the closing variable C_{x_k} is independent of the system k-1, which depends only on Y and
    C_{x_1},...,C_{x_{k-1}}; b, S and f do not contain C_{x_k}. So Lemma 9 is applied conditionally and then averaged; the integrands are non-negative and
    bounded. Invertibility: a kernel vector vanishes at all ports, and the restricted determinant is almost surely not 0. After the last step only the hard
    ports remain, and |S_ab|^2 = 4|G^abs|^2 gives (6.2) with the factor 1/4.
30. **6.4 (removing the hard ports). OK.** The block identity and (6.3) are right; ||(1-iK_11)^{-1}|| <= 1 because K_11 is real symmetric.
31. **6.5. OK.** Exponents 2/s and r; 2 tau = 4sr <= 8/15 < 1, so Lemma 1 applies to all moments used; powers W^2, then (1+2WC~)^2 * 2W * W^2 = O(W^5);
    N = ceil((2C_2)^{2/s} W^{1+10/s}) gives b <= 1/2. No constant depends on E or W.
32. **Remarks, l. 473-474. OK.** (1) is right for every cross-section graph: |Gamma| = 2W and ||B||_HS do not see the transversal bonds.
33. **Credit. ERROR (attribution, not mathematics).** Section 6 cites nothing. See 5.5 for what has to be cited.

**Statements in Sections 0 and 9 that depend on Sections 0-6**

34. **"and nothing else", l. 30-32. ERROR (wording).** Also used: the Furstenberg-Kesten theorem (l. 59) and, through Macera-Sodin, Goldsheid's theorem that (C)
    implies Zariski density (l. 302-303). Section 6 uses only the first.
35. **l. 783 "A law with compact support is covered unconditionally only if ..." and "other densities with small support are not covered at all". ERROR (wording).** Every law
    with compact support is covered unconditionally near and beyond the outer edges of the spectrum, and at large disorder at every energy (2.3); inside the spectrum it is
    covered conditionally if it belongs to the class of B5. The sentences are right only for "at every energy" and "unconditionally".
36. **l. 785, "energies E = +-(4+h)".** To be removed (U3).
37. **l. 773, free edges, "about which the planar theorems say nothing".** No longer true for laws with a Cauchy component (5.4).
38. **l. 786, "a bound independent of W ... is not proved".** For Theorem C add: it follows from Hokanson's Theorem 1.3, if that is correct.

**Optional strengthening of Theorem C** (checked by hand). Run Lemmas 2-6 and Section 6 for a *fixed* background Y = y, with a supremum over translates in place of
translation invariance, and average over Y only at the end, in Lemma 6. Lemma 1 has K = 1/(pi kappa), the best D_s is that of the Cauchy law, and (6.2) holds for every y.
So no moment of Y is needed beyond E log^+|Y| < infinity (which is needed for the exponents to exist), and the constants depend only on kappa:
gamma_W(E) >= c kappa^12 W^{-1-10/s} for 0 < kappa <= 1, for example with s = 1/10. (To apply Lemma 2 conditionally and to average at once would be wrong:
the two factors can be correlated through Y.)

---

## 4. Computations (tests, not proofs)

My own programs (not included here; Python 3.12, numpy, scipy, numba, mpmath; `quad.py` is a helper). Small widths (mostly W = 3 to 5);
double precision unless stated otherwise.

| script | tested | outcome |
|---|---|---|
| `t1_lemmas_1_2` | Lemmas 1, 2 | sup t P(\|G\|>t)/K found: 1.99 (claim <= 8). Largest ratio in Lemma 2: 1.02, against D_s = 55 to 187 |
| `t2_identities` | (2.2)-(2.4), (3.1), (3.3), Lemma 7, (4.1), (6.1), unitarity, (6.3) | identities hold to 6e-12 or better; largest left/right ratios: (3.3) 0.41, (4.1) 0.70, (6.3) 0.995 |
| `t2b_heavy_tails` | (3.1), (3.3), Lemma 7, (4.1) with \|V\| up to 1.4e19, 400 digits | errors < 1e-371; ratios (3.3) 0.924, (4.1) 0.9964 |
| `t3_lemma9` | Lemma 9 on 1376 random open systems, 1-\|b\| down to 1.2e-9, resolved quadrature | exact defect identity to 3.4e-11, **0 violations** (excess <= 5.3e-15). Controls with a wrong closing law do violate it: Cauchy scale x3 26/440, scale /3 84/440, Gauss 84/440, uniform 95/440 |
| `t4_section6_chain` | the whole chain 6.3, Lemma 10, (6.2); kappa from 0.02 to 5 | mean of Q^(n) + defects equals Q^(0) (12 cases, largest \|z\| = 2.2); largest Q/bound in Lemma 10 0.84 (3000 potentials); (6.2) holds in all cases. Controls (N=6, kappa=1, E=0.5, Q^(0) = 0.862): Cauchy 0.425, Gauss 1.025, constant 2.67, so the claim fails without the Cauchy law |
| `t4b_outside_spectrum` | the same for E = 30, E = -200, Y with very heavy tails, Y = 0 or 40; importance sampling and exact quadrature of single steps | 11 cases, largest \|z\| = 1.6; exact defect to 4.4e-14; no violation |
| `t5_lyapunov` | gamma_W from the transfer matrices | see below |
| `t6_from_dynamical_bound` | \|G(x,y;E)\| dist(E,spec) <= \|mu_xy\|(R), used in 5.4 | largest ratio 0.999998; the decay rates of \|mu\|(R) between slices are below min_E gamma_W for W = 1,2,3 |
| `t7_large_energy_box0` | (U2) with the manuscript's constants, Cauchy law | b_0(E) < 1 for E = 1e200 (bound 94, true value about 460), no information for E = 1e150: the constants are finite but useless in practice |
| `t8_classical_regimes` | (U1), (U3) | uniform law, lambda = 10, 100, 1e4: gamma_W - log(lambda) between -1.49 and -0.84 for W = 3,6,12. Edge E = 4+h: gamma_W = 0.932, 0.929, 0.925, 0.924 (h=1) and 0.534, 0.533, 0.532, 0.532 (h=0.3) for W = 3,6,12,24 |

**Attempts to break Theorem C (W = 3).** gamma_3 > 0 in all extreme cases: E=0, kappa=1: 0.245; E=0.5, kappa=0.03: 0.0077; E=30, kappa=1: 3.33; E=-200, kappa=0.3: 5.29;
kappa=0.1 with Y = +-10^6 (probability 0.1): 0.170; E=2, kappa=0.02, Y=+-1: 0.055. The programs reproduce the exact sum rule of the Lloyd model
(for example 1.8201 against 1.8190). The criterion (3.4) with the constants of the manuscript (W=3, kappa=1, E=0.5, s=1/18, C~ = 3338) gives no information at N=1000 and the lower bounds
0.056 (N=2000) and 0.152 (N=4000), both below gamma_3 = 0.2585, as they must be.

**W-dependence, only an observation.** For E=0.5, kappa=0.25: gamma_W = .0636, .0469, .0332, .0258, .0176, .0124 for W = 3,4,6,8,12,16, about 0.2/W. This does not contradict a W-independent bound,
which would be visible only at much larger W.

**Numerical traps I met, for whoever repeats this.** Plain sampling at E = 30 or -200 misses the rare resonances that carry the means; fixed quadrature does not resolve Lemma 9 when 1-|b| is
small; double precision loses sigma_W for very heavy tails. Each gave false alarms at first, which disappeared with importance sampling, adapted quadrature and 400 digits.

---

## 5. Literature, novelty, credit

### 5.1 Is a polynomial lower bound already known for some laws?

* **Classical regimes** (large disorder, large energy, outer edges): a bound independent of W follows for every law with (L) from ASFH and Lemma 6 (2.3).
* **Fixed disorder, energies inside the spectrum, independent site potentials:** I found **no published polynomial bound**. Bourgain (J. Stat. Phys. 153 (2013) 1-9): C^{-W(log W)^4}.
  Binder-Goldstein-Voda (arXiv:1310.0514v2, Theorem 1.2 and the remark after it; J. Spectr. Theory 5 (2015) 193-225): gamma_W >= exp(-C W^2) for densities that are not too small on a long interval,
  by another method; they say that fluctuation bounds could "in principle" give polynomial bounds. Binder-Goldstein-Voda (arXiv:1408.0538v1; Ergodic Theory Dynam. Systems 37 (2017) 369-388): a bound for the *sum* of the exponents; the order 1/W for gamma_W is called conjectural.
  Schulz-Baldes (arXiv:math-ph/0405018v1, Theorem 1; GAFA 14 (2004) 1089-1117): gamma_L >= lambda^2/(8L) + O(lambda^3) at a fixed width L and non-resonant energies; he names the missing control of the error in L
  as the main deficiency.
  Drogin (arXiv:2508.05802v2, p. 7) still lists the polynomial localization length of the strip as a conjecture, with Bourgain's bound as the best one.
* **Neighbouring models:** Drogin, arXiv:2608.22543v1, Theorem 1.2: gaps >= c/W for the *block* model with full GOE blocks. For random band matrices polynomial localization lengths
  are known (Schenker, Comm. Math. Phys. 290 (2009) 1065-1097; Cipolloni-Peled-Schenker-Shapiro, Comm. Math. Phys. 405 (2024); others). None covers one independent variable per site.
* **Withdrawn:** the note of Shmalo and Sodin (Zenodo 25156700, Gaussian law, c/W); record deleted on 24 December 2026, reason "retracted". The manuscript mentions this (l. 787).

So Theorem C may be the first polynomial bound of this kind that comes with a complete proof, but see 5.4 and 5.6: I would not claim it.

### 5.2 Status of the inputs of Theorem B (29 December 2026)

None is refereed; the table at l. 369-377 is correct as far as it goes.
B1: "Primarily AI-generated", human understanding "some"; registered as PALOMAR-2026-12-24-000232, theorem `Anderson2D.thm1`. I read the formal statement: `greenBound` is exactly the estimate that A.4 needs with
q = 1/2. I did not build the proof. B2: human understanding "none"; the public Lean development exports dynamical localization, not Proposition 6. B3: AI-generated, no formal proof of Theorem 10.1.
I checked what these theorems *say*, not their proofs.

### 5.3 A missing input: case B5

Zenodo record 24404912 ("Pure-point spectrum of the two-dimensional Anderson model for regular single-site densities at every disorder strength — an extension of the argument of openai/math #261(a), conditional on its unchanged parts", 20 November 2026, pseudonymous, 42 pp.; "No human expert has checked the argument"; conditional on the unchanged parts of the OpenAI manuscript) states in **(10.5), p. 28**, for each E in O and all
large N, E|(H_N-E)^{-1}_{xy}|^{s/2} <= A_E exp(-a_E dist(x,y)) on tori of side 3^N for a class R* of bounded densities: positive on finitely many open intervals, with controlled logarithmic derivatives (its Section 2;
uniform, step, triangular, beta(a,b) with a,b >= 1, Gaussian, Cauchy, ...). O = U + (-4,4), U the positivity set of the scaled density (p. 4). This is the hypothesis of A.4 with q = s/2, l = 3^N. So Theorem B can have a case
**B5: every law of R* with a finite absolute moment, every disorder strength, every E in O.** (R* also contains a law without any finite moment, which (L) excludes.) I read the statement, the definitions and Section 10, not the whole proof.

### 5.4 Comparison with S. Hokanson, "Exponential dynamical localization for the planar Anderson model with additive Cauchy noise at every positive scale"

GitHub `shok-ing/maths-2026`, commit 1c5569b (22 December 2026), folder `papers/cauchy-localization`, 27 pp. It is one week older than RESULT.md, which does not mention it.

**What it claims** (p. 2), for H = A + diag(b_x + C_x) on Gamma in Z^2, |A_xy| <= 1, any real background b, C_x i.i.d. centred Cauchy of scale lambda > 0:
* Theorem 1.1: E|mu_xy|(R) <= K exp(-c|x-y|), every Gamma finite or infinite; K, c depend only on lambda.
* **Theorem 1.3**: E|(H-E)^{-1}_xy|^p <= C exp(-c|x-y|) for 0 < p < 1/2, every *finite* Gamma, every b, every real E; C, c depend only on lambda and p.

Strips occur only as examples of subsets of the plane; it says nothing on Lyapunov exponents or cylinders.

**Status.** AI-generated; the README says that the author "has little to no understanding of the details of the proofs" and that the papers "have not undergone human review"; the paper says that its results "have not been formalized". I read it once in full
and found no error, but I do not certify it (the critical part is its Section 5). Everything below is "if Theorem 1.3 is correct".

**Strip with free (Dirichlet) sides, Z x {1,...,W}: a direct consequence.** Take Gamma = [-2n,3n] x {1,...,W} in (3.1)-(3.3). Theorem 1.3 gives E d_n^p <= 2W^2 C exp(-c(n-1)) and tightness of N_n, so
gamma_W(E) >= c/p. The abstract alone (Theorem 1.1) is enough too: |G_Gamma(x,y;E)| <= |mu_xy|(R)/dist(E, spec H_Gamma), and by the Wegner estimate dist(E, spec H_Gamma) >= n^{-2} with probability tending to 1. Result:

> for every kappa > 0 there is c_0(kappa) > 0 with gamma_W(E) >= c_0(kappa) for **all W >= 1, all real E and all Y** with E log^+|Y| < infinity.

No Theorem A, no decoupling lemma and no Goldsheid-Margulis theorem is needed. So for the free sides this is strictly stronger than Theorem C, in W and in the assumption on Y. The paper does not state it; the short step (3.1)-(3.3) has to be added.

**Cylinder Z x Z_W (the model of P308): only through Theorem A.** The cylinder is connected and 4-regular, and the only such subgraph of Z^2 is Z^2 itself; so the paper does not apply to it directly. But the box Q_R is a finite subset of Z^2: Theorem 1.3 with p = s
gives b_R(E) <= (1+4(2R+1)C~)^2 * 4(2R+1) * C exp(-cR) -> 0, uniformly in E in R. A.1 (A.4 is not needed) gives a bound independent of W for all W >= 2R_0+2 and all real E. For 3 <= W < 2R_0+2 use A.2, A.3 and (U2), or Theorem C. Result:

> for every law of Theorem C, inf_{W>=3} inf_{E in R} gamma_W(E) > 0.

This is the new case **B4** of Theorem B. It does not touch B1-B3 (these laws have no Cauchy component), nor Theorems D and E.

**Does Theorem C still add anything?** As a statement about the dependence on W for these two strips: no, it is superseded if Theorem 1.3 is right. It still adds:
1. *Certainty.* A two-page elementary proof that I checked line by line, against a 27-page unrefereed AI-generated one.
2. *Generality of the cross-section.* It holds for every graph with W vertices as cross-section, with the same constants. The planar paper says nothing there, and for cross-sections of dimension two or more a bound independent of W is not expected at weak disorder.
3. *Dependence on kappa.* It is a power of kappa (optional strengthening, end of Section 3). The planar constants come from a compactness argument, and the paper gives no dependence on the scale; heuristically c_0(kappa) is exponentially small in 1/kappa. So for widths that are
   not exponentially large in 1/kappa, Theorem C has the better form.
4. *Small widths of the cylinder* without the Goldsheid-Margulis theorem, with constants that depend only on kappa.

Recommendation: keep Theorem C as a short self-contained theorem, state it for all cross-section graphs, claim no novelty for its method and no optimality in W, and add B4.

**Credit sentence** (proposal, for the start of Section 6):

> The main step, Lemma 9 (the Dirichlet energy of the scattering matrix does not increase on average when a port is closed by a Cauchy variable of its own scale), is not new. It is Lemma 3.3 of the OpenAI manuscript of 23 September 2026 (p. 7) together with the remark after it on the standard Cauchy law, and it is proved in the form used here, for one and for several ports, as Proposition 2.3 and Corollary 2.4 of S. Hokanson, *Exponential dynamical localization for the planar Anderson model with additive Cauchy noise at every positive scale* (GitHub shok-ing/maths-2026, commit 1c5569b, 22 December 2026). That preprint (AI-generated, not refereed, not formalized) claims more: exponential decay of fractional moments of the Green function for every finite subset of Z^2, every background and every real energy, with constants that depend only on the Cauchy scale (its Theorem 1.3). If it is correct, then inf_W gamma_W(E) > 0 for the laws of Theorem C, directly for the strip with free sides and through Theorem A.1 for the cylinder, and the power of W in Theorem C is superseded in these two geometries. We keep Theorem C because its proof is short and elementary and because it holds for every cross-section graph. No priority is claimed.

**`papers/strip-decay-rate`** ("The exact decay rate of localized eigenfunctions on random strips", 24 pp., same archive and status; I read Section 1, not the proofs). Theorem 1.2 (p. 3): under Macera-Sodin's (A)-(C), almost surely every eigenvalue is simple and
|x|^{-1} log||psi(x)|| -> -gamma_W(E) for every eigenpair. It is *not an input* of the manuscript, so it does not need a citation for the proofs. It deserves one sentence of context, because it says what a lower bound for gamma_W means:

> By Macera and Sodin (Theorem 1, refereed) every eigenfunction with eigenvalue E decays at least at the rate gamma_W(E), so a lower bound for gamma_W is an upper bound for the localization length; S. Hokanson (same archive, strip-decay-rate, Theorem 1.2, unrefereed) states that the rate is exactly gamma_W(E).

### 5.5 Credit inside Section 6 (required)

Section 7 (l. 494) credits the OpenAI manuscript for its Lemma 8.1; Section 6 credits nobody. In the OpenAI manuscript: **Lemma 3.1** (p. 5) = the Ward identity (6.1) and the unitarity of S; **Lemma 3.2** (p. 6) = the closing formula
S(t) = S + w S_{.a} S_{a.}; **Lemma 3.3 with (3.7)** (p. 7) = the comparison E Q_{S(t)} <= Q_S + 2|mu| M_a, proved from the same exact identity; and p. 7: "A standard Cauchy law for w makes this conditional mean vanish." Lemma 9 is the case mu = 0. Hokanson (p. 3) credits
the same places. Removing the endpoint probes at the end of its Section 10 plays the role of 6.4.

For Theorem A a sentence is also in order: the passage from the torus to a box (A.4), the decoupling condition for unbounded support (Lemma 2), the continuity of the criterion (Lemma 8) and the case of large |E|
are carried out, for Gaussian-smoothed laws, in Section 5 of Barez, which the manuscript quotes only for Proposition 6.

### 5.6 An unverified lead

While I searched for the withdrawn note, a search engine returned, unasked, excerpts from an indexed copy of it. One excerpt attributes to Lohmann and Sodin a lower bound of order 1/W for independent Cauchy potentials on strips with an arbitrary transverse graph.
I did not open that text, and nothing in this report relies on it. I found no public version of such a theorem, so I can neither confirm nor cite it. If it exists, Theorem C is not the first polynomial bound for the Cauchy law and its power is far from the best. Until this is cleared up, claim no novelty for Theorem C.

### 5.7 Limits of the search

I searched arXiv, Hexagon, the Palomar registry, Zenodo and the general web (including GitHub), and used Crossref for bibliographic data. OpenAlex and Semantic Scholar were rate-limited. The search is not exhaustive.

---

## 6. Verdicts

**Theorem A: VALID WITH MINOR FIXES.**
1. (3.4): write N >= 1.
2. l. 30-32: replace "and nothing else" by the full list (Furstenberg-Kesten; Goldsheid-Margulis with Goldsheid's theorem, quoted through Macera-Sodin).
3. Say plainly that A.1 is the ASFH criterion plus Lemma 6, and that A.4, Lemma 2 and Lemma 8 have counterparts in Barez, Section 5.
4. Add the unconditional cases (U1)-(U3), with the remark that the best D_s is invariant under V -> lambda V; correct l. 367, 783, 785.
5. Cosmetic: the redundant minima in s_0; one line on W = 1, 2.

**Theorem B: VALID WITH MINOR FIXES as a conditional statement.** The quoted theorems say what is used, at the places cited, and the deduction is correct. Its truth is exactly that of the inputs; the strongest is B1 (registered formal proof, not built by me).
1. Disclose that Barez and Yang-Yin build on the method of the OpenAI manuscript.
2. Add B4 (Hokanson, Theorem 1.3) and B5 (Zenodo 24404912, (10.5)), with their status.
3. B3: the edges +-(4+h) are covered; with (U2), B2, B3 and B4 hold uniformly in all real E.
4. "word for word" -> "after matching q and l".

**Theorem C: VALID WITH MINOR FIXES.** The proof is complete and elementary; I found no gap.
1. **Required:** the credit of 5.4 and 5.5, and the comparison with Hokanson's Theorem 1.3; one sentence on it also in Sections 0 and 9.
2. Say that the class contains no law with a finite first moment and that the exponent is larger than 91.
3. N >= 1 in (3.4), which is used here.
4. No claim of novelty before 5.6 is cleared up.
5. Optional: every cross-section graph in the statement; constants that depend only on kappa (end of Section 3).

No theorem has a gap that threatens it. None of the three answers P308 for general bounded densities.

## 7. Not checked

The proofs of the planar inputs (Yang-Yin, Barez, OpenAI manuscript, Zenodo 24404912); Hokanson's Section 5 beyond one reading; the formal proofs (not built); the two primary papers behind A.2; Simon's Lifshitz-tail paper cited by ASFH (I used the short direct argument in (U3) instead);
Sections 7 and 8 of the manuscript.
