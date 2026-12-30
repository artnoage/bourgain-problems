*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version of `NOTE-MARYLAND-MODEL.md`, Sections 4, 6, 7 and 8. The four optional remarks of Section 7 are carried out in the published version. The programs are in `checks/maryland-audit-b`. sha256 of the original report: 082ae4630fdbff460ad31e14b7452270eb28f8d1b5b098dd53a1a4561436c63c.*

# Audit B of `NOTE-MARYLAND-MODEL.md`: Sections 4, 6, 7, 8

Object: the audited version of `NOTE-MARYLAND-MODEL.md` (118194 bytes, sha256 ac94fb2b273eee5f14d12255a61a187bb745e3fb6168762cc80aeb419071ed5b, verified).
Date: 30 December 2026. The companions are called [A] = `RESULT.md` and [D] = `NOTE-GIVEN-DATUM.md`, as in the note.
I read the whole text once, and then Sections 4, 6, 7, 8 line by line, three times, recomputing every formula. I did not look for or read any other report on the text.

## 1. Verdicts

| Item | Verdict |
|---|---|
| Section 4.1, scales, (4.1)-(4.3), relation "prec" | VALID |
| Section 4.2, (4.4), (R1), (R2), (R3) | VALID |
| Lemma 7 (brackets of polynomials) | VALID |
| Lemma 8 (brackets of series) | VALID |
| Section 6.1, 6.2, (6.1)-(6.5) | VALID |
| Lemma 10 | VALID |
| Lemma 11 (first exclusion) | VALID |
| Section 7.1: quotation of [A], Lemmas 1 and 2; (7.4) | VALID (quoted correctly, hypotheses satisfied) |
| Lemma 12, (7.6), (7.7) | VALID |
| Lemma 13, (7.8)-(7.10) | VALID |
| Given point, (7.11) | VALID |
| Lemma 14, (8.3)-(8.5) | VALID |
| **The part as a whole (Sections 4, 6, 7, 8)** | **VALID** |

I found no gap, no wrong formula and no circular choice of constants. Section 7 of this report contains four remarks on the wording; none of them is needed for the correctness of the proof.

## 2. Section 4

**Scales.** With beta = varsigma/M and n\_\* = 1+(p-3)(1-beta)/4 one has M(n\_\*-1) = (p-3)(M-varsigma)/4, so M(n\_\*-1) > d is equivalent to (1.8). Since this is an open condition, kappa exists. The four relations (4.3) are correct: 2(n\_\*-kappa) = (2n\_\*-4kappa)+2kappa, 2n\_\* = (2n\_\*-4kappa)+4kappa, 2n\_\* = 2+(p-3)(1-beta)/2, and the sum converges by (4.1). (4.2): tau_j <= A^{n\_\*-2kappa} <= A^{1+kappa} <= A^{kappa/10} <= 2^{-m_0}.

**The relation "prec".**
* It is transitive (split delta), and compatible with finite sums, products and positive powers.
* The number of successive uses is bounded by given quantities: recursion over n <= p with at most K_1+1 brackets (Lemmas 9, 10), recursion over q <= K_2 with at most K_2+1 brackets (Lemma 14). So the constants do not accumulate beyond a bound which depends on the given quantities.
* Sums over infinitely many supports occur in two forms only. Inside a quasi-norm, "prec" is applied to the whole quasi-norm and not to the single terms. The other form is Sum_k a_k^x with x > d/M, after "prec" was replaced by "<=" with one fixed delta (Lemma 11, Lemma 12(b), (8.5)). These sums are bounded uniformly in N.

**(R1)-(R3).** (R1): w_k <= w_j(1+|j-k|), and |j-k| may be bounded by l rho_k or by l rho_j. (R2): for k in A the union has diameter <= 5 l rho_k, for k in A_i one passes to a common point j of A and A_i and gets 5 l rho_j <= 10 l rho_k; the number of the sets is irrelevant. This is used essentially (Lemma 13 and (8.3), where the number of the sets is unbounded). (R3): (2 l rho_k+1)^d, and log Omega(r) = o(r) gives Omega(l rho_k) <= C_delta a_k^{-delta}.

**Order of the choices.** beta, n\_\* -> kappa -> a, nu, tau, I, m_0 -> C_0 by (4.4); separately epsilon_1 by (6.1), from d, gamma, b_0, b\_\*, M only -> K_1 by (5.1) -> l_0, n_max -> l_1 (Lemma 10) -> l_2 (Lemma 13) -> K_2 by (8.1) -> l^{(q)} and L (Lemma 14) -> finitely many delta -> A_0. Lemma 11 is formulated for arbitrary L; Lemmas 10, 12, 13 and the numbers l_1, l_2, K_2 do not involve L. No circularity. Only the threshold A_0 depends on L.

**Lemma 7.** A pair of monomials contributes to {G,H} only if it has a common site j. The union of the supports is in R_{10(l+l')}. If the resulting monomial contains k, all sites of both monomials lie in the ball of radius 10(l+l')rho_k around k, so there are "prec 1" pairs (also if j is cancelled and does not belong to the new support). Sum_j |a_j b'\_j - a'\_j b_j| <= nn'.

**Lemma 8.** |l_j m'\_j - m_j l'\_j| <= |lambda||mu|; the factor y_j^{-1} lowers |.| by one; n <= (4/delta)e^{s delta n}, because 1/(e s) = 3.68. For fixed j the sum over (lambda, mu) factorises, and j runs through "prec 1" sites. Correct.

**What is thrown away.** The terms with support not in R_1 are P^>. They are not neglected: they are kept in T_3 and estimated in the full weight W by A^{20} (Lemma 12(b)).

## 3. Section 6

**(6.1), (6.2).** ||.||_rho is submultiplicative; ||E_N-1||_rho <= e\_\* uniformly in N; |u_j|^2/a_j lies in [0.486, 1.0201].

**Law of u^{(N)}.** E_N is an invertible complex linear map, so the image of the uniform law on An_N is the uniform law on U_N. The Lebesgue measure is const * prod dv_j dtheta_j^0. If B x {theta^0} is contained in U_N, the conditional law of v in B is uniform. This is all that is used later.

**Lemma 10.** Each operator ad_{F_n} multiplies the size by a^{(n-2)(1-beta)/2}, so xi'\_j-J_j is of size a_j^{2-beta}. For Z_n one has n even, n >= 6, and 1+(n-4)(1-beta)/2 >= 2-beta. The union of a support of Z_n with arbitrarily many sets from the xi'\_i is again in some R_l by (R2). (b): |tau_i/v_i^0| <= C a_i^kappa; subtraction of the value at eta = 0 gains one factor tau_i/a_i, which is "prec" tau_j/a_j.

**Lemma 11, (1).** |u'\_j-u_j| <= C tau_j a_j^{-1/2}, |E_N^{-1}| <= 2e^{-gamma|x-j|/2}, so | |q'\_x|^2-|q_x|^2 | <= C_3 tau_x with C_3 independent of N. The probability of failure is at most Sum_x 4C_3 tau_x/a_x.

**Lemma 11, (2).** With s = |q_j|^2 (these variables are independent and uniform):
* |d_j-1| <= 2.43 e\_\*, |d_m| <= 1.43(1+|m-j|)^{M/2}|E_{mj}|, so Sum_m|d_m-delta_{mj}| <= 3.9 e\_\* (text: 5e\_\*).
* |l'\_m| <= (b\_\*+b_0/8)|l_j|, |l'\_j| >= (7/8)b_0|l_j|. Hence the main part of the derivative is at least (0.875-0.1)b_0|l_j| >= (3/4)b_0|l_j|.
* d r_i/ds is "prec" a_i^{2-beta-1/2}a_j^{-1/2}, i.e. a_j^{1-beta}, and tends to 0 as beta < 1.
* So |d(l.omega^B)/ds| >= b_0/2 on the whole interval, the function is monotone, the bad set has length <= 8nu(l)/b_0 and probability <= 16nu(l)/(b_0 a_j).
* There are "prec 1" vectors l for every j. The total is <= C_delta Sum_j a_j^{n\_\*-1-3kappa-delta}.

F_B, Z_B, xi', omega^B are functions of the point u only; they do not depend on the box. So the exclusion (2) and the partition into boxes do not interfere. The statement on Borel sets is correct (projection of a relatively open set along the compact box is open).

## 4. Section 7

**Quotation of [A].** Compared word by word with Sections 2.2-2.4 of RESULT.md: Lemma 1 needs c_s u_k <= s delta/4, Lemma 2 needs sup\<F> <= c_1 delta^2; both are quoted correctly with one constant c_1. W is there an arbitrary weight generated by two functions, and the family h = I or \hat I lies in (0,1]. I read the two proofs and found no error. CORRECTIONS.md does not concern them.

**(7.4).** I_j^{-s} g_{0,j'}^2 <= a_j^{-n\_\*/10} a_{j'}^{-2n\_\*}, which is <= a_k^{-3n\_\*} on sets of logarithmic diameter.

**(7.5).** i du/dt = dH/d\bar u gives dtheta/dt = dH/dJ, dJ/dt = -dH/dtheta; the bracket (4.5) is {.,.}\_{\hat I}. Correct signs.

**Lemma 12.** (a) (2.5*2^{-15})^{1/10}e^{1/5} = 0.4733 < 1/2. The domains do not shrink with j in the scaled variable: y_j is measured in units \hat I_j proportional to a_j. (b) For a term of P^> with diameter R > rho_k: e^{-gamma R/20} <= a_k^{gamma C_0/20}, and the weight of every subset of the support is <= (1+R)^{3Mn\_\*}a_k^{-3n\_\*}. With (4.4) the sum is <= C A^{23}. For T_2: exponent (1/10)(2+K_1(1-beta))-3n\_\*-delta >= 23+2d/M.

**(7.6), (7.7).** <F_B> is "prec" a_k^{s(1-beta)}; flow from D_{15/8} into D_2. Correct.

**Lemma 13.** Psi maps D_sigma into itself by (7.10), sigma <= 2. The part of degree one in y is exactly Sum omega_j^B(eta) I_j y_j by the definition (6.6). Z_{>=2} is "prec" a^{(n-4)(1-beta)/2}I^2 <= nu I a^{2kappa}; T_1 o Psi is "prec" a^{2n\_\*} = nu I a^{4kappa}. [T_4] <= [T_3] by (7.1), used once per factor.

**(7.11).** (K_1+1)(1-beta) >= n\_\*+2 gives a remainder a_j^{n\_\*+3}, hence y_j^1 of size a_j^{3+kappa}.

## 5. Section 8

**(8.3).** n(r_l) is "prec" tau_j = nu_j a_j^kappa for every j in supp l. So from |l.omega^B(eta^1)| >= 2nu(l) at one point of the box one gets |l.omega^B(0)| >= nu(l), and the geometric series converges. If the new support contains k, there is j in supp l or in supp lambda in a common set of logarithmic diameter with k; so nu(l)^{-1} is "prec" nu_k^{-1}.

**Recursion.** {N_0,F^{(q)}}\_I = Z^{(q)}-Y^{(q)}. The innermost factor has the size nu I a^{2q_n kappa}; every further bracket multiplies by I^{-1} * I a^{2q_i kappa}. So order q has the size nu I a^{2q kappa}. (8.2) is Taylor's formula sorted by orders. T' has finitely many terms.

**(8.4), (8.5).** \<F>^I is "prec" a^{2kappa s}; flow from D_{11/8} into D_{3/2}. In (8.5) the factor (nu I)^s absorbs C_delta a^{-delta}; (8.1) gives Sum_k a_k^{23+2d/M} <= A^{20}.

**What Section 9 needs.** I compared Theorem D with Theorem 3 of `NOTE-GIVEN-DATUM.md`: quoted correctly. (H2) needs only [[R_0]] <= 2^{-m_0/2}, about A^{kappa/20}, but in a weighted quasi-norm; (8.5) gives A^{20} in the stronger weight W, a large margin. (H3) needs [[Q_0]] <= 2^{-0.4m_0}, which is >= A^{0.04kappa}; the size nu I a^{2kappa} of Z gives C A^{0.06kappa}. (H1) needs, for the shift zeta^{(2)} of the frequencies which comes from Z, that tau_j^{-1}nu_j a_j^{2kappa} = a_j^kappa is small. These are the two places where the factor a^{2kappa} of Z in Lemma 14 is really used (without it (H1) would have a_j^{-kappa}), and it suffices for both. For the part r_j of the frequency shift (H1) uses the third estimate of Lemma 10(b), which gives tau_j^{-1}tau_j a_j^{1-beta} = a_j^{1-beta}.

## 6. Results of the check, in six groups of questions

(a) See Section 2. No constant depends on N. Sums over Lambda_N converge uniformly.

(b) Lemmas 7 and 8 are correct, including the case that the common site disappears from the new support.

(c) The independence that is lost by E is not needed: the estimate is made in |q_j|^2. The dependence of all |u_m|^2 on |q_j|^2 costs 10 b\_\* e\_\* = b_0/10 against 7b_0/8. The normal form does not depend on the parameter box. A second proof, which works directly in the dependent variables v_j, is given in Section 8.

(d) Lemma 12 holds in the full domain D_2, uniformly in j.

(e) L is defined after K_2, l_1, l_2, which are defined without L. The loss of sigma between 15/8 and 3/2 is distributed over finitely many brackets: K_2 steps, at most K_2+1 nested brackets in each step and in T', T''.

(f) (1.8) is used only as (4.1), and (4.1) is used only in Lemma 11 (and through its consequence n\_\* > 1+3kappa). Part (1) needs M(n\_\*-1-2kappa) > d, part (2) needs M(n\_\*-1-3kappa) > d. The result is c = n\_\*-1-3kappa-delta with any 0 < delta < n\_\*-1-3kappa-d/M; so this c is larger than d/M. The final c in Lemma 16 is the minimum of this number and 0.007kappa. As kappa < ((p-3)(M-varsigma)/4-d)/(3M), it tends to 0 at the threshold. The weaker consequence beta < 1 (M > varsigma) is used in (5.1) (K_1 exists) and in Lemmas 10, 12, 13.
Why the condition has this form: one needs I^2 << nu I (twist) and a^{2n\_\*} << nu I (remaining coupling), with I <= nu. So nu must be larger than a^{n\_\*}, and the resonances have the probability Sum nu_j/a_j. This is finite only if M(n\_\*-1) > d.

## 7. Remarks on the wording (optional)

1. *Section 4.1, definition of "prec"; seriousness: cosmetic.* The relation is defined for families with one index k, but it is used for families with further indices (j in (R1), monomials in Lemma 7, l in (8.3)). Suggested addition: "If the families depend on further indices (sites, monomials, vectors l), the constants C_delta do not depend on them."

2. *Proof of Lemma 10(a); cosmetic.* Lemma 7 is applied to J_j, which is one polynomial attached to the site j, and the monomials of the iterated brackets need not contain j. The text covers this by "come from sets of R_l which contain j". Clearer: "Let G be a sum of 'prec 1' monomials with coefficients 'prec' a_j^x, to each of which a set A in R_l with j in A is attached that contains its support. The proof of Lemma 7 shows the same for {G,F_n}, with x-(n-2)beta/2 in place of x and l' = 10(l+l_0) in place of l."

3. *Proof of (8.3); cosmetic.* For k in supp lambda, k not in supp l, one should say why nu(l)^{-1} is "prec" nu_k^{-1}: "take j in supp l; j and k belong to supp lambda in R_l, so nu(l)^{-1} <= nu_j^{-1}, which is 'prec' nu_k^{-1} by (R1)."

4. *Remark after Lemma 11; cosmetic.* "This is used only through (1)" is unclear. Better: "That U_N is not a product matters only for boxes at the boundary of U_N; these are excluded by (1)."

The condition kappa <= 1/8 in Section 4.1 is not used in Sections 4-9 as far as I see; it does no harm.

## 8. Second derivations

### 8.1 Lemma 11 (2), in the dependent variables v_j

I consider this the most critical step, because it is the only place where M > 4d/(p-3)+varsigma enters, and because the independence of the parameters is lost. The following proof does not use the variables |q_j|^2.

Fix l, and j with |l_j| = max|l_i|. Use the coordinates (v,theta^0), and let |.|' be the measure prod dv_i dtheta_i^0 (without dv_j for the projection). Let pi be the projection which forgets v_j, and H = {v_j : 0.48a_j <= v_j/B_jj <= 1.03a_j}. By (6.2) every fibre of U_N is contained in H.

*Step 1.* Let m in pi(U_N) and v_j in H. All |u_i|^2 are at most 1.03a_i, so Lemma 10(a) applies, although the point need not belong to U_N. By (6.7)

    d/dv_j (l.omega^B) = l_j + Sum_{i != j} l_i B^<=_{ij}/B_jj + Sum_i l_i dr_i/dv_j .

The second term is at most |l_j|(b_0/8)/b_0 = |l_j|/8. At fixed angles dr_i/dv_j is a sum of "prec 1" terms (e/(2v_j)) * monomial, so it is "prec" a_j^{1-beta}. For small A the modulus of the derivative is >= 1/2. So the set of v_j in H with |l.omega^B| < 2nu(l) has length <= 8nu(l).

*Step 2.* |pi(U_N)|' <= 6.7 |U_N|'/(b_0 a_j), uniformly in N. Let u = E_N q in U_N, and let u' differ from u only in v_j, within H. Then |u'\_j-u_j| <= (1.03^{1/2}-0.48^{1/2})a_j^{1/2} <= 0.33a_j^{1/2}, and E_N^{-1}u' = q' = q+(u'\_j-u_j)E_N^{-1}e_j. Let eps_x = (1+|x-j|)^{M/2}|(E_N^{-1}-1)\_{xj}|. Then Sum_x eps_x <= ||E_N^{-1}-1||_rho <= e\_\*/(1-e\_\*) <= 1/99. For x != j we get |q'\_x-q_x| <= 0.33 eps_x a_x^{1/2}, hence

    1/2-0.67 eps_x <= |q'\_x|^2/a_x <= 1+0.67 eps_x   (x != j),     |q'\_j|^2 <= 1.78 a_j .

So the union of the full fibres {m} x H, m in pi(U_N), is contained in the image under E_N of a product of slightly larger annuli and one disc. Its measure is at most 3.56 prod_x(1+2.68 eps_x)|U_N|' <= 3.56 e^{2.68/99}|U_N|' <= 3.66|U_N|'. On the other hand it is 0.55a_j|B_jj||pi(U_N)|'.

*Step 3.* P(|l.omega^B(u^{(N)})| < 2nu(l)) <= 8nu(l)|pi(U_N)|'/|U_N|' <= 54nu(l)/(b_0a_j). This is the estimate of the text up to the constant (16 there). The union bound is the same. QED

### 8.2 Lemma 14, by successive transformations

Let H_0 = N_0+P\_\*, and let H_{q-1} = N_0+Z_{q-1}+R_{q-1}, up to remainders of the final size, with Z_{q-1} "prec" nu I a^{2kappa} (only l = 0) and R_{q-1} "prec" nu I a^{2q kappa}. Let R' be the part of R_{q-1} with l != 0, and let {N_0,G_q}\_I = -R'. By (8.3) G_q is "prec" I a^{2q kappa}. Taylor's formula for H_q = H_{q-1} o phi^1_{G_q} gives Z_q = Z_{q-1}+(R_{q-1}-R'), and

    R_q = Sum_{k>=2} (1/k!) ad^{k-1}\_{G_q}(-R') + Sum_{k>=1} (1/k!) ad^k_{G_q}(Z_{q-1}+R_{q-1})   (finite sums).

A bracket with G_q multiplies the size by a^{2q kappa} (Lemma 8). So the terms are "prec" nu I a^{4q kappa} and nu I a^{2kappa+2q kappa}, i.e. R_q is "prec" nu I a^{2(q+1)kappa}. The Taylor remainder can be made "prec" nu I a^{2(K_2+1)kappa} by a finite order of expansion. After K_2 steps one has the statement needed in (8.4), (8.5), with phi_{G_1} o ... o phi_{G_{K_2}} in place of phi_F. The small parameter is twist/divisor = I/nu = a^{2kappa}. QED

## 9. Tests on small systems (evidence only, no part of a proof)

The programs are in `checks/maryland-audit-b`.

* *Exact algebra* (Q(i) modulo a 62 bit prime; P real, not gauge invariant, degrees 4 to 6; 3 to 5 modes; p = 4,...,7): (4.5), (4.6), recursion of Lemma 9, {N_lambda,F_n} = Z_n-Y_n, terms of degree <= p of the Taylor sum = N_lambda+Z_B, {J_j,F_n}, (6.7), lowest degrees of xi'\_j-J_j and r_j. For p = 8, 3 modes, all but the test of (6.7), which did not finish. Everything agrees.
* *Exact algebra for Lemma 14* (3 and 4 modes, K_2 = 3, 4, 5): {N_0,F^{(q)}}\_I = Z^{(q)}-Y^{(q)}, (8.2) order by order, reality. Everything agrees.
* *45 digits, 3 modes, A = 1e-2,...,1e-4*: (5.4); xi' against J o phi_{F_B}^{-1} (both errors about 0.01 to 0.04 times A^{K_1+2}); formula of Lemma 13 up to a function of eta; (7.11).
* *Lemma 10(b) in the quasi-norm with s = 1/10* (3 modes, p = 6, beta = 0, kappa = 1/16, A down to 1e-70): exponents 2.000, 2.000, 2.625, 1.625, equal to the claimed ones.
* *Lemma 11, constants* (6000 random and adversarial configurations, 2 to 24 sites): |d_j-1|/e\_\* <= 2.01, Sum|d_m-delta_{mj}|/e\_\* <= 2.01, |Sum l'\_m d_m|/(b_0|l_j|) >= 0.87 (claimed: 3, 5, 0.75). The constant of part (1) is <= 1.03 for 5 to 161 sites. The measure ratio |saturation of U_N along v_j|'/|U_N|' of Step 2 above lies between 1.08 and 1.12 for 3 to 65 sites (product case: 1.10; proved: 3.66). A first estimator of this ratio, with an unbounded variable, had given 1.18 +- 0.08 in one case (9 sites); I replaced it by an estimator with bounded variables.
* *Lemma 11, probability* (5 sites, all quartic monomials, exact resonances placed in the middle of the parameter domain, six vectors l): derivative >= 0.94b_0 (claimed: 0.5b_0), probabilities below 16nu(l)/(b_0a_j) in all cases. This bound is larger than 1, so the comparison is empty, for A = 1e-2 and, for two of the six l, for all A; in the other cases the probability is between 0.13 and 0.51 of the bound.
* *Lemma 14, sizes in the worst case* (l = (1,2,-3), l.lambda = 0, |l| = 6 > p = 5, given point tuned so that l.omega^B = 2nu; kappa = 1/16): observed exponents of Y^{(q)}/(nu I) for q = 1, 2, 3 at A = 1e-7: 0.16, 0.38, 0.51 (claimed at least 0.125, 0.25, 0.375).
* *Lemma 14, remainder with the flow of F computed numerically* (same resonance, A from 1e-3 down to 1e-10): the exponents decrease slowly with A, from 0.42, 0.63, 0.72 to 0.376, 0.518, 0.627 for K_2 = 1, 2, 3 (claimed at least 0.25, 0.375, 0.5).
  *A warning on this test.* My first version of it, for A >= 1e-6, gave 0.60 for K_2 = 3. When I extended it to smaller A, the remainder stopped decreasing, which would contradict Lemma 14. The reason was in my script and not in the text: it dropped the coefficients of F below 1e-12 max|F|, although nonresonant coefficients are smaller than the resonant one by the factor nu; and it computed N_0 o phi - N_0 with a cancellation of the omega_j. Only the variant with the truncation relative to the divisor and with N_0 o phi - N_0 = Int {N_0,F}\_I o phi^t dt is quoted above; the three other variants agree with it for A >= 1e-5 and are useless for small A. All variants are in `checks/maryland-audit-b/lemma14_flow_v2.log`.
* *(R1), (R2), Lemma 8*: random sets in d = 1, 2 and the explicit inequality in the proof of Lemma 8: no violation.

Attempts to break the statements: exact resonances with |l| > p; p = 4 with terms of degree 5; signs of B_jj mixed; M <= d (only Sum a_j^{n\_\*-1-3kappa-delta} and Sum a_k^{23+2d/M} are needed, never Sum a_j); unbounded lambda (only l.lambda enters, N_lambda is never estimated); matrices E which are only as small as ||E-1||_rho <= e\_\* allows. None of them succeeded.

## 10. Limits of this audit

Sections 1, 2, 3, 5 and 9 to 12 were read, and the results of Sections 5 and 9 were checked as far as they are connected with my part (Lemma 9 is used as stated; Theorem D is compared with its source). They are not covered by the verdicts above. The proof of Theorem 3 of [D] was not checked.
