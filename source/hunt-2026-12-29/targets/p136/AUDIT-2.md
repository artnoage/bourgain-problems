*Written by a second independent AI agent (Grok Bot using Grok Build) about Section 4 of `NOTE.md`, the counterexample. No human has checked the proof or this report. sha256 of the original report: 19134a9bbe7cc9fad5b82cf9d4373c7a6f8241f881a906cd3cd10ea840eb754b; only names of files are changed here. The programs named in it are in the folder `checks` (names that begin with `audit2-`).*

# Audit B of p136, version 1: Section 4, the proof of Theorem 3

Object: `NOTE.md`, sha256 `1bde2bbd61562f0625e8d7171fa010f4d72efde262a2d5375d86897c72cface4` (checked on my copy).
Part: Section 4 in full, with the weight on 4.6-4.11. Date: 30 December 2026. I have not looked at the author's folder or at any
other report on this note.

## 0. Verdict

**My part as a whole (Section 4, proof of Theorem 3): VALID WITH MINOR FIXES.**
The fixes are changes of wording. I found no mathematical error, no gap, no constant that is used before it is chosen, and no
hidden dependence on eps, m or on the step. Theorem 3 is proved as it is stated, also if the text is left as it is.

| Item | Verdict |
|---|---|
| 4.1 The perturbation, F in P(C_0) | VALID |
| 4.2 The slow system (4.5)-(4.7) | VALID |
| Lemma 4.1 | VALID |
| 4.4 Parameters, (4.8) | VALID |
| 4.5 Reduction, truncation, (W1)-(W4), (4.9)-(4.11), values of A_a | VALID |
| (4.12), Lemma 4.2 (Maupertuis-Jacobi) | VALID (one optional sentence, F2) |
| Lemma 4.3 (a)-(d) | VALID |
| (4.13), (4.14), Lemma 4.4 (subsolutions) | VALID |
| Lemma 4.5 (test curves), (4.16), (4.17) | VALID |
| Lemma 4.6 (confinement) | VALID |
| Lemma 4.7 (a), (b), (c) | VALID WITH MINOR FIXES (place of a proviso in (c), F1) |
| Lemma 4.8 (splitting) | VALID (one optional sentence for S^-, F3) |
| 4.10, (4.19), Step 1, Step 2, Step 3 | VALID |
| 4.11, (4.20), truncation inactive, change of J_4, time, data | VALID |
| Theorem 3 | VALID |
| 4.12, Corollary 4.9 | VALID (optional remark on the normalisation, F4) |

## 1. Findings

All findings are of the lowest degree of seriousness (presentation). None of them changes a statement that is used later.

**F1. Lemma 4.7(c), place of the proviso (wording; the only change that I ask for).**
The condition "provided that M_1 is so large that kappa^{-D-1} ell^{-1/3} <= rho_Q^2" stands at the end of (c) and can be read as a
condition for the second claim only (the bound for the excess of a minimal curve). The proof of the lower bound in the FIRST claim uses "it is of
type (B)", which is this second claim. So with the narrow reading the proof of the first claim is incomplete when the proviso fails.
In 4.10 the proviso is required explicitly, so nothing else is affected.
*Corrected text:* "(c) Let M_1 >= 3D be so large that kappa^{-D-1} ell^{-1/3} <= rho_Q^2, ell = kappa^{-M_1}, and let X(g')-X(g) = ell' e with
ell/2 <= ell' <= 2 ell. Then |d(g,g') - R ell' - S_e^+(g) - S_e^-(g')| <= kappa^{-D-1} ell^{-1/3}, and every curve gamma of minimal length from g
to g' satisfies E_e(gamma) <= S(4) + C_3 rho_Q^2 with an absolute constant C_3."
*Remark (complete repair for the narrow reading too):* if the proviso fails, then by Lemma 4.4 with f = -4 and by (4.16)
S_e^+(g) + S_e^-(g') - E_e(gamma) <= S(4) - S(-4) + C rho_Q^2 <= C rho_Q^2 <= C kappa^{-D-1} ell^{-1/3}, so the first claim holds anyway after D
is replaced by D+1.

**F2. Lemma 4.2, proof (optional).** "dD_x is a smooth hypersurface with positive curvature" is stated without the one-line reason, which
matters because W depends on p. *Text to add:* "By convexity p.d_pH(p,x) >= H(p,x) - H(0,x) = E + W(0,x) >= E > 0 on dD_x; so the level is
regular, and its curvature is positive because the Hessian of H(.,x) is >= 1/2." (The same inequality is used later in the proof of
Lemma 4.3(d) and in "Time" of 4.11.)

**F3. Lemma 4.8, the case S_e^- (optional).** "The proof is the same with the direction of the curves reversed" is correct, but
the metric is not symmetric, so one sentence helps: "For S_e^- let gamma run from Pi_l to g, d(t) = |q(t) - pi l|, and use the claim backwards in t: tilde gamma has the same
y(t), it agrees with gamma after t_1, tilde q = pi l until the length Lambda is at distance 1 before t_1, and tilde q is affine in Lambda in between. The orientation of the curves is
not changed; Lemmas 4.3(c),(d) and 4.4 hold for all oriented curves."

**F4. Corollary 4.9 (optional).** Poeschel's Lemma 3.4 is formulated for ||z||_p <= 1, while the solutions of the corollary have |z_k(0)| <= C e^{-ak}
with C = C(a), possibly > 1. This is harmless: with z = rho z' and eps' = rho^2 eps the system keeps exactly its form (time is multiplied by a constant), so one can have ||z(0)||_1 <= 1 and a change
of I_4 by at least a constant c(a) > 0 (instead of 0.08).

**F5. Notation (cosmetic).** The same letters are used for different objects inside Section 4: g = J_s (4.2, 4.4) and points g, g_l of the sections (4.8-4.10); calligraphic A for the set of modes (4.2)
and for the sum of lengths (4.10); Lambda for the quadratic Hamiltonian and Lambda(t) for the length of y in the proof of Lemma 4.8; H for the Hamiltonian and for the bound of the displacement in Lemma 4.7; e_0 is the fixed vector
e(0), but in 4.11 (with e_l from (4.19)) it could be read as the direction of the arc gamma_0. In 4.11, "p_U = R e_0 + O(kappa^6 + 1/(kappa ell))" is meant with the fixed vector, and this is correct because |e_l - e(alpha_l)| <= C/(kappa ell).

## 2. Answers to the points of special care

### (a) Order of the parameters

Order of choice, with the reason why each step only uses earlier ones:

1. beta_1 (absolute). It has to satisfy beta_1 B >= 2 D_* + 20. D_* comes from (W4) and Lemma 4.1(b) only: the exponent of kappa in W_L >= c |Q|^2 is at most
   1/10 + (16B+14)/40 + 8(B+1) + 46 + o(1) = 8.4B + 54.45 + o(1) (m -> infinity), it does not contain beta. So 2D_* > 8.4B + 54.45 is needed; D_* = 18B is possible for all B >= 2, and then beta_1 = 46 is possible. No circle. beta_1 is part of the definition
   of P, hence it must not depend on a, B, m, eps: it does not.
2. lambda, then P and F (with C_0(lambda)); then a; then B and a' by (4.5).
3. eps, then m = 2^i with kappa^{1/40} <= eps <= kappa^{1/80} (an interval [x,2x] for m, so there is such a power of two, and m -> infinity).
4. kappa, g, mu, eps_0, c_*, rho_Q (explicit formulas).
5. D of Lemma 4.7: only kappa^{-D} >= C c_*^{-2} is needed, D = 2D_* + 1 is possible. Then c_4, c_6 (absolute; c_6 depends on c_4 and on the absolute constant of Lemma 4.1(c)).
6. M_1: M_1 >= 3D and all terms with negative powers of ell are <= (1/2) c_4 eps_0 sqrt(mu) >= kappa^{beta+10}; M_1 = 3(beta + D + 13) is possible. It is bounded by an absolute constant times B.
7. ell, N_0, delta_e.

The constant C_3 of Lemma 4.6 is fixed by (4.16) through Lemma 4.7 and is absolute; so m_0 in Lemma 4.6 is allowed to depend on it.

With beta = beta_1 B: mu = kappa^{1/10} B^{-(2B+1)/10} eps^14 has an exponent between 0.275 and 0.45 plus (2B+1)/(10m), so kappa^{1/2} <= mu <= kappa^{1/4} for m >= 2(2B+1). eps_0 has an exponent between beta + 8.2 and beta + 8.4.
(4.8): eps_0 <= kappa^{beta+8}; rho_Q^2/(kappa^20 c_*) = 24 eps_0 sqrt(mu) c_*^{-2} kappa^{-20} <= 24 kappa^{8 + beta - 2D_* - 20 + 1/8} <= 24 kappa^{8.125}; eps_0 sqrt(mu) <= rho_Q^2 is trivial.

All inequalities "for m >= m_0" have the form (constant depending on B) x (positive power of kappa) x (power of m) <= 1 or are super-exponentially small
(4^{-n}, exp(-c sqrt(mu)/kappa) with n >= c kappa^{-1/2}). lambda enters only through T = sigma_1/(|lambda| eps^2) and through the map Phi, that is, only in eps_0(a). I wrote down all of them (about 35)
with the explicit constants of my own derivation and checked them together in logarithms (`parameters.py`): for D_* = 18B, beta_1 = 46, M_1 = 3(beta + D + 13) they hold at the same time, at both ends of the interval for eps, for all
powers of two m = 2^i with 1024 <= m <= 2^39 (B = 2, 3, 4) and 512 <= m <= 2^39 (B = 5, 8). So the regime is not empty. The most expensive one is W_L <= mu |Q|^2 in (W3), i.e. 64(B+1)^2 kappa^{1/100} <= 1.

### (b) Lemma 4.2

The use of the Maupertuis principle is correct, and W = 0 is not special. The point is that the energy E = R^2/2 is strictly above max(-W) = 0, so there is no boundary of a Hill region anywhere. In detail:

* H(0,x) = -W(0,x) <= 0 < E, so 0 is an interior point of D_x, uniformly: the ball of radius R is contained in D_x.
* On dD_x convexity gives p.d_pH >= E > 0, hence |d_pH| >= E/(2R) = R/4, and the Hessian of H(.,x) is in [1/2, 3/2]. So dD_x is a smooth, strongly convex hypersurface which depends smoothly on x,
  although W depends on p. L(x,.) is its support function; it is smooth for v != 0, L^2/2 has a positive definite Hessian in v, and R|v| <= L <= 2R|v|. This is a (non-reversible) Finsler metric on a complete space: Hopf-Rinow holds (for the forward and for the backward distance).
* Let gamma be locally minimizing, parametrized by L = 1, and p = d_vL(x,x'). Then p is in dD_x, (x,p) is a solution for the Hamiltonian (L^*)^2/2, and L^* = 1 along it. The hypersurfaces {L^* = 1} and {H = E} of the phase space coincide, both have non-zero gradients there,
  and both gradients point out of {H < E}; so grad H = r grad L^* with r > 0, and after the change of time ds = r dsigma the curve is a solution of (4.9) with H = E. Orientation is preserved because r > 0, and
  p.x' = L(x,x').
* On Pi_j we have W(p,x) = 0 for all p, D_x is the ball of radius R and L = R|v|. The minimal curves inside Pi_j are straight lines run with speed R; these are the exact solutions p = R e = const, x' = p of (4.9) on the sheet (there d_xW = 0 and d_pW = 0). So the principle gives the right energy also there.

The asymmetry of L is respected everywhere: all d(.,.) and all excesses are used with the orientation g_l -> g_{l+1}; Lemma 4.3(b) gives both directions; in 4.7(c) and in Step 3 the order of the arguments is right.

### (c) Subsolutions (4.7), large |Q|

They are subsolutions for ALL Q. The momentum is p = R e + s varpi_f(q) k_P + s' grad C(Q), s, s' = +-1. H(p,x) = R^2/2 + 10 varpi_f^2 + |grad C|^2/2 - W_P - W_L.
For |Q| < r_1 we use W_L >= c_*^2 |Q|^2 = |grad C|^2. For |Q| > r_1 the function C is constant, grad C = 0, and only W_L >= 0 is needed; so other zeros of sin^2(k_i.Q), also common zeros of all locks, do no harm to the inequality. On {|Q| = r_1}
C is not differentiable, but at almost all times t with |Q(t)| = r_1 the derivative of |Q(t)|^2 vanishes, and p without the C-term is admissible. The bound W_L >= c_*^2|Q|^2 holds on the full ball |Q| <= r_1, because |k_i.Q| <= |k_i|_1 |Q| <= pi/2 there, so no other zero of a lock lies in this ball.

That curves do not USE other zeros of the locks is a different question and it is answered by Lemma 4.6: a curve that leaves |Q| < r_1 pays at least c_* r_1^2/2 before and again after, whereas the gain which is possible anywhere is at most
S(4) - S(-4) + C rho_Q^2 <= C rho_Q^2, and rho_Q^2 <= kappa^20 c_*. Here f = -4 is important: this lower bound for the pendulum part holds for all Q and X. I also checked the inequality H(p,x) <= E at random points with |Q| up to 6 in the true geometry (Section 5).

The sign of m_P' is not needed here, but m_P must be even in varpi for s = -1: it is, m_P = (1-varpi^2)(1-9varpi^2)^3. For f = -4 one needs sum A_a(p) <= 4 for the shifted p: 3.26 + C kappa <= 4.

### (d) Test curves (4.8)

(4.17) is correct. I recomputed: H_1 - H_* = mu m_P(varpi) eps_0 [f^* - sum A_a(p) cos 2psi_a] sin^2 q, H_*(p^*) = E, grad H_*(p^*) = v_0 = (0, R e, q'), Delta >= c mu eps_0 sin^2 q, |zeta| <= C kappa^{-1} mu eps_0 sin^2 q. The Taylor inequality with Hessian >= 1/2 and
p.Q' = (p-p^*).Q' (p^* has no V-component) give p.x' <= p^*.v_0 + mu|Q|^2 - Delta + 2|zeta|^2 + 2|Q'|^2, and 2|zeta|^2 <= Delta because kappa^{-2} mu eps_0 <= c by (4.8). So the loss is at most 3|Q_0|^2 for 0 <= sigma <= 1 and zero afterwards.
The term -Delta is really used: it pays for the first order dependence of A_a on p, which is large (kappa^{-1}).

Transitions between two sheets: the half crossing from the section q = pi(l+1/2) to Pi_{l+1} ends at distance <= 2 exp(-c sqrt(mu) rho_*/R) from the sheet, and Lemma 4.3(b) closes this gap at the cost of its square. In Lemma 4.7(c) the two half crossings are joined by a straight segment inside Pi_{l+1},
where the metric is exactly R|v|; its excess is R(|ell' e + Delta| - e.(ell' e + Delta)) <= R|Delta|^2/ell' <= ell^{2/3}/ell. Between two neighbouring sheets the curve is not forced to follow anything: only the two displacements (<= ell^{1/3}) enter. The length is controlled by
Lemma 4.7(a): the part before the first point with |Q|^2 + sin^2 q <= delta_1^2 has length <= c_*^{-2} delta_1^{-2} by Lemma 4.3(a). Correct.

### (e) Minimal excess functions (4.9)

* *Dependence on X.* S_e^+-(g) for g = (0,X,pi(l+1/2)) depends on X only through the two phases 2psi_a = 2Y_a.X, so it is periodic with respect to the lattice {X in U: 2Y_a.X in 2 pi Z}. By Lemma 4.1(c) its generators have length between about pi/(sqrt(35) kappa) and C/kappa. The set X (minima) is a translate of this lattice, and a gate |2Y_a.(X - X_l^o)| <= 1 contains exactly one of its points.
* *Size.* Upper bound at the lattice points: S(f_e + 0.01)/2 + exponentially small; lower bound where Theta >= 0.1: S(f_e + 0.04)/2 - C sqrt(mu) 4^{-n}. The difference is at least 0.3 x 0.03/2 eps_0 sqrt(mu) minus negligible terms. The numbers are right: 2 sqrt(20)/500 = 0.0179, half its square is 1.6e-4 <= 2e-4;
  2 x 1.63 x 2e-4 = 6.5e-4 <= 1e-3; 0.59 x 0.088 = 0.0519 >= 0.042; 0.0045 >= 0.004. Case 1: 3 - 1.4 = 1.6.
  It is a power of eps because the phases are slow: during a crossing (time 1/sqrt(mu)) the phases move by kappa/sqrt(mu) <= kappa^{3/4}.
* *Why no cheaper curve exists.* The claim in the proof is the decisive step, and it is correct: a curve that goes from distance d to distance d/2 of the sheet while y moves by more than C_5/mu can be replaced by one with the SAME y(t), which goes to the sheet at once. The unknown part L^o(Q, y') appears with exactly the same value in the lower bound 4.3(c) and in the upper bound 4.3(d), so it cancels; the competitor saves
  c C_5 d^2/16 and pays C d^2. After n = c_8 mu/kappa halvings the phases have moved by at most 0.006, and the rest of the crossing is worth only sqrt(mu) 4^{-n}, n >= c kappa^{-1/2}. This excludes waiting for a better phase at q = pi(l+1/2), close to the sheet, or by moving Q. Going back to Pi_l and crossing elsewhere is excluded by Lemma 4.6.
* *Dependence on e.* Lemma 4.7(b), a Hoelder bound with exponent 1/2 and the constant 2 kappa^{-D}. It is correct (take H = |e-e'|^{-1/2} in (a)) and sufficient, because the directions change by C/(kappa ell) only.
* *"Strict and uniformly separated".* The note does not claim or use non-degeneracy of the minima. It uses only: on the part of a gate where |Q| >= rho_Q/2 or Theta >= 0.1 (this contains its whole boundary, since 1 - cos 1 = 0.46) both functions S_e^+- are larger by c_4 eps_0 sqrt(mu) than at the centre, with c_4 absolute and for all e. This is exactly Lemma 4.8, and it is proved.

### (f) The chain of crossings (4.10)

* *Interior.* Yes. If g_l were in the bad part of G_l, moving it to g_l^o lowers the sum of the two adjacent distances by at least 2 c_4 eps_0 sqrt(mu) - R|Delta l| - err. |Delta l| <= (delta_e + C/(kappa ell)) C/kappa; delta_e <= pi c_6 kappa eps_0 sqrt(mu) makes the first part <= C' c_6 eps_0 sqrt(mu), all other terms have negative powers of ell. So the sum decreases, a contradiction. Step 2 shows in addition that the arcs
  gamma_{l-1}, gamma_l meet the section q = pi(l+1/2) only at distance <= rho_Q/4 from g_l, hence only inside the gate. This is needed in Step 3, because a minimal curve might cross the section several times, and it is proved correctly (excess <= C rho_Q^2, rate of excess >= c mu near the section). With this, Step 3 shows that the broken curve is minimal among all nearby curves, and Lemma 4.2 gives a smooth orbit without corners.
* *Errors do not add up.* Each comparison changes one point g_l and only the two adjacent arcs. The planned points X_l^o are chosen near the prescribed points hat X_l, and the directions alpha_l are prescribed, not computed recursively from the orbit. So the deviation of the direction e_l from e(alpha_l) is <= C/(kappa ell) for every l, independently of N_0. Similarly (4.20) is an estimate on each arc separately.
* *Change of direction.* alpha_l = l delta_e, delta_e = pi/N_0. The first arc has the direction e_0 + O(1/(kappa ell)), the last one e(pi - delta_e) + O(1/(kappa ell)) = -e_0 + O(kappa). By (4.20) p_U follows R e_l up to kappa^6. So p_U changes from R e_0 to -R e_0 up to O(kappa).
* *Time.* N_0 <= kappa^{-beta-12}, length of an arc <= 3 ell, |x'| >= R/4; sigma_1 <= 192 N_0 ell <= kappa^{-(beta+M_1+13)}, and kappa^{-1} <= eps^{-80}. So T <= eps^{-M} with M = 80(beta + M_1 + 13) + 3, linear in B, hence <= C_1 e^{20a}. With the (not optimized) choices of (a) this is M = 23360 B + 4403.

### (g) Attempts to break the construction

* *Sheets.* On {Q = 0, q = pi j, p_V = 0, varpi = 0} the exact solutions are p_U = const, X = X_0 + p_U sigma. The Jacobi metric gives the same (see (b)). The excess is zero exactly for the straight lines in the direction e. Consistent.
* *b = 0.* Then W does not depend on X, so p_U is an exact integral and there is no drift. The proof fails exactly where it must: the gain in Lemma 4.8 is proportional to eps_0, Step 1 has no positive term, and delta_e would be 0, N_0 infinite. Nothing in the proof would produce drift without the coupling.
* *Only one coupling (a = 1).* Then p_U moves only along the projection of Y_1 to U, and no motion along the circle is possible. The proof fails in this case, too: X would consist of lines, the gates would be unbounded in one direction, Lemma 4.1(c) is lost. Two couplings which span U are really used.
* *Integrals.* All motion is in J^0 + H (span of the resonance vectors), so mass, momentum, Lambda and all other linear integrals of Lambda + Z_4 + P on the invariant space are respected; |p_U| = R at both ends is what energy conservation demands; J_4 changes from 1 + 0.043 to 1 - 0.043.
* *Finite dimensional Nekhoroshev bounds.* With n ~ 5m ~ log(1/eps) degrees of freedom the known lower bounds exp(c mu^{-1/(2n)}) for the stability time are bounded for fixed B, so there is no contradiction. There is no contradiction with Theorem 1 of the note either: M(B) >= c B, while Theorem 1 with e^{2a'} = B^{1/10} allows only N <= C B^{1/20}.
* *Fast phases.* If kappa were not small against sqrt(mu), 4^{-n} would not be negligible and Lemma 4.8 would fail. The construction has mu/kappa >= kappa^{-1/2}. Correct.
* *Model with 4 degrees of freedom*: the whole chain was computed as one orbit; see Section 5.

## 3. Line by line

I re-derived every displayed formula and every inequality of Section 4. Here are the main points of the derivation (only where something had to be computed).

**4.1.** (x-1)^3 divides all polynomials and the frequencies are affine in n, so all vectors are in R. The two blocks of (x-1)^3(Bx^5-1) do not overlap, so |k_i|_1 = 8 + 8B. (Im z)^2 = |z|^2/2 - (z^2 + bar z^2)/4. Every monomial of P contains exactly one odd frequency >= 9, which gives (B,m); the
terms inside W_{B,m} have different exponents. So all coefficients are <= |lambda|. Lowest degree 2 + 16 = 18. (Lambda+Z_4) o Phi^{-1} = (H_lambda o Phi - R_6) o Phi^{-1} = H_lambda - R_6 o Phi^{-1}, so F = (P - R_6) o Phi^{-1} starts with degree 6. Coefficients: (4|chi|)^k binom(j+k-1,k) <= 2^{j-1}(8|chi|)^k.

**4.2.** With |w_nu|^2 = eps^2 J_nu: d theta/d sigma = -(lambda eps^2)^{-1}(nu^2 + 2 lambda M - lambda I_nu + d_I P), so d vartheta/d sigma = J - d_J W; d J/d sigma = d_theta P/(lambda eps^4) = d_vartheta W. The phases k.vartheta = k.theta since k is orthogonal to (1) and (nu^2). Powers of eps: 2 + 16 - 4 = 14; coupling 16; locks 2 + 16(B+1) - 4 = 16B + 14.
The other switch modes vanish on the invariant space and enter quadratically. Correct for both signs of lambda.

**Lemma 4.1.** (a) The recurrence (S-1)^3(BS^5-1)x = 0 has order 8, Q and E_y give 3 + 5 dimensions, 1 is not a root of Bx^5 - 1. (b) log(8(B+1))/log B is largest for B = 2: 4.585 <= 4.6. (c) Gram matrix (20,-15;-15,20), eigenvalues 5 and 35; so |X| <= sigma_m |(Y_1.X, Y_2.X)|/(sqrt5 kappa).

**4.5.** x is the projection of vartheta, J^0 is orthogonal to H, so (4.9). |k_P|^2 = 20 gives the pairing p.v = p_V.Q' + p_U.X' + varpi q'. (W2): on the support of k_i (9 consecutive indices, at most 3 blocks) J^0 varies by a factor <= B^2, each p-derivative costs C_B/J^0, at most two of them, and |k_i|_1 >= 24. mu|Q|^2 bounds W_L for all Q since sin^2 t <= t^2.
(W4): |k_i.Q| <= pi/2 for |Q| <= r_1. A_a(Re) in [(15/16)^8,(17/16)^8] = [0.597,1.624]; f_e in [-3.25,-1.19].

**(4.12), Lemma 4.3.** (a) sqrt(R^2+2w) >= R + c w. (b) |v|^2 = |Q|^2 + 1 + (q-pi j)^2/20 and W <= C mu delta^2 on the straight path; the displacement of X is exactly e. (c) p = (1+tau)p^o has varpi = 0, phi_Q grows by <= C tau, W_P gains (1/2)4^{-8} mu sin^2 q. (d) phi_Q(p_perp) + 10 varpi^2 <= E + C mu sin^2 q, convexity at p^o, |grad phi_Q(p^o)| in [R/4,3R], then maximize -c|v^o|varpi^2 + varpi q'.
All constants are absolute, and (c), (d) hold for all Q.

**(4.13), (4.14).** The left side increases, m_P decreases on [0,1/6]; the sixth is far above C sqrt(mu). dS/df = (eps_0 sqrt(mu)/sqrt(10))(1+O(mu+eps_0)), 1/sqrt(10) = 0.316 in (0.3, 0.35).

**Lemma 4.5.** See (d). q' >= 20 varpi because m_P' <= 0; pi(l+1) - q <= 2 exp(-c sqrt(mu) sigma). p^*.v_0 = R^2 + varpi q', so the integral of the excess is int varpi dq <= S(f^*)/2. For S^- the curve runs backwards in sigma from g, but with the right orientation.

**Lemma 4.6.** 2 dist(h,[h_1,h_2]) + 2C(Q(x)) <= S(4) - S(-4) + C_3 rho_Q^2 + c_* rho_Q^2; so min(|Q|,r_1)^2 <= C rho_Q^2/c_* <= C kappa^20, |Q| <= kappa^9. An excursion of q by 0.1 beyond a zero of sin q costs c sqrt(mu) 0.1^2/2, much more than C rho_Q^2.

**Lemma 4.7.** (a) kappa^{-D} >= C c_*^{-2}; the first point with |Q|^2 + sin^2 q <= delta_1^2 is near Pi_{l+1} and not near Pi_l, by Lemma 4.6. (b), (c) see (d), (e), F1.

**Lemma 4.8.** See (e). The curve gamma depends on delta', but all bounds are uniform, so delta' -> 0 is allowed.

**4.10.** The covering radius of the lattice is <= C/kappa. For g_l in G_l: |X(g_l)-X_l^o| <= 0.37/kappa. Lemma 4.7(c) is applied to the four pairs (g_{l-1},g_l), (g_l,g_{l+1}), (g_{l-1},g_l^o), (g_l^o,g_{l+1}), and 4.7(b) to the four changes of direction by C/(kappa ell) <= kappa^{2D}. 1 - cos phi < 0.1 gives |phi| < 0.4511 < 1/2.
Step 3: the set of points of hat gamma on the section is compact and in the relative interior of G_l, so a nearby curve crosses the section in G_l. This gives minimality among nearby curves, hence for short arcs.

**4.11.** hat p = R e_l + varpi_{-4} k_P is in D_x. H(hat p) <= H(p) and Hessian >= 1/2 give (p-hat p).x' >= |p-hat p|^2/4. The integral of hat p.x' is R e_l.Delta X + S(-4). sup h <= (C kappa^20)^{1/3} <= kappa^6. J_nu/J_nu^0 = 1 + y_c + O(kappa^5). |y^*|^2 = 1 - 1/5 - 1/10 - 1/14 = 22/35, y_1 >= (22/35 x 3/4)^{1/2} = 0.6866. 2R x 0.68 = 0.085.
Decay: B^{-j} <= B B^{-nu/10} for nu <= 10j+10, so |w_nu| <= 2 sqrt(B) eps B^{-nu/20}, and B^{1/20} = e^{a'} > e^a. The orbit is run backwards for lambda > 0. | |u_4|^2 - |w_4|^2 | <= C(a) eps^4. So (0.5) holds with 1/20 for small eps.

**4.12.** Dividing by eps and with z = eps^{-1/2} w one gets Poeschel's form (6) with A = -lambda Id, S = lambda (sum I)^2, eps F = eps^{-2} P(sqrt(eps) z) = O(eps^7). Assumptions A(1) (p = 1, alpha_k = k^2), A(2) (q = 0), A(3), A(4), B (T_0 = 2 pi) hold.

## 4. What the proof does not need (and what I looked for in vain)

* No transversality or non-degeneracy of homoclinic orbits is assumed; the uniform gap in Lemma 4.8 replaces it.
* No "large gap" problem: W and dW vanish on the sheets, so the sheets are foliated by exact straight solutions for all directions e.
* No averaging of the pendulum and no expansion in eps_0 with uncontrolled remainder: all comparisons are inequalities.
* The dependence of the potential on the momenta, in particular |d_p A_a| ~ 1/kappa, is the most dangerous point. It is controlled in 4.4 (shift of p by kappa^2 only), in 4.5 (term Delta), in 4.8 (L^o contains all of W_L exactly) and in 4.11 (p_U is close to R e_l up to kappa^6, so J/J^0 stays in [1/2,2]).

## 5. Tests (evidence, not proof)

Scripts are in the same folder.

| Script | What | Result |
|---|---|---|
| `check_linalg.py` | exact arithmetic for (B,m) = (2,4),(3,4),(2,8),(5,4),(4,8): vectors in R, Lemma 4.1(a),(c), dimensions, det Gram >= 1, eigenvalue bounds, |y^*|^2 = y^*_1 = 22/35, switch frequencies distinct for i < 60 | all correct |
| `check_reduction.py` | the complex equations of Lambda + Z_4 + P (B = 2, m = 4) against (4.6)/(4.7), lambda = 0.7 and -1.3 | agreement to 1e-22 |
| `parameters.py` | about 35 inequalities of 4.4-4.11 with explicit constants, in logarithms | hold together for m = 2^i >= 1024 (B = 2,3,4), >= 512 (B = 5,8) |
| `true_geometry.py` | pointwise tests with the true k_i, Y_a, J^0 and truncation (B,m) = (2,4),(3,4), |Q| up to 6: (4.12), Lemma 4.3(a),(c),(d), H(p,x) <= E in Lemma 4.4, (4.17) | all inequalities hold in the regime mu << E |
| `lemma44_curves.py` | Lemma 4.4 on 60 random polygonal curves with |Q| up to 4; nearly optimal curves; Lemma 4.3(b) | excess/(right side) >= 1.92; for the nearly optimal curves the bound is sharp up to the 10^{-3} in the hypothesis; excess/delta^2 <= 0.11 |
| `toy.py`, `toy_excess.py` | model with 4 degrees of freedom (Q, X_1, X_2, q), all coefficients depend on the momenta; S_e^+- by a boundary value problem | minima exactly at 2psi_a = pi mod 2pi, amplitude ~ eps_0 sqrt(mu); (S^+-(g) - S^+-(g^o))/(eps_0 sqrt(mu)) >= 0.038, 0.061, 0.071 for kappa = 0.5, 0.2, 0.05 where Theta >= 0.1 (the note claims 0.004) |
| `toy_additivity.py` | Lemma 4.7(c) in the model: d(g,g') - R ell' - S^+ - S^- for random g, g', ell' = 50...800 | <= 6e-6 (mesh error), against S^+ + S^- ~ 0.15 |
| `toy_chain.py` | the chain of 4.10 with N_0 = 700 crossings, ell = 5000, solved as ONE boundary value problem on {H = E}, without corners | converges; the angle of p_U runs from 0 to 3.137, p_1 from +R to -R; all crossings inside the gates (|phi_a| <= 0.17, Theta <= 0.016) |
| `toy_control2.py` | the same with eps_0 = 0 | p_U is constant to 1e-16 and the orbit misses the gates |

Two observations in the model that look like contradictions and are none: (i) S^+(g^o) is slightly larger than S(f_e)/2 when A_a depends on p_V; this is the zeta-term of Lemma 4.5, of relative size mu eps_0 kappa^{-2}, which is tiny in the regime of the note and not in the model. (ii) S^-(g) for small |Q_0| can be slightly smaller than S^-(g^o); Lemma 4.8 claims the gap only for |Q_0| >= rho_Q/2 or Theta >= 0.1.

## 6. Sources and limits of this audit

* Read: the note (whole text once, Section 4 at least twice); J. Poeschel, On Nekhoroshev estimates for a nonlinear Schroedinger equation and a theorem by Bambusi, Nonlinearity 12 (1999), doi:10.1088/0951-7715/12/6/310, in the text version of the journal page that a web search returned: Section 3 with the set-up (6), Assumptions A and B, Lemmas 3.1 and 3.4, and Remark 3. The Hopf-Rinow theorem and the Euler-Lagrange theory for Finsler metrics are used as standard facts.
* I used Lemma 1.1 and (1.1), (1.2) of the note (part of the other referee); I checked what 4.1 and 4.11 need from them: Phi is the time one map of one chi in P_2, Phi - id is cubic in H^1 and in the norm |.|_a, and Phi maps solutions of Lambda + Z_4 + P to solutions of H_lambda + F.
* I did not check Sections 1-3, the statements on scope in Section 5, and the literature in Section 6 of the note.
