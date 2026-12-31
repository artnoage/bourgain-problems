# Referee report on THEOREM-P.md ("Theorem P", Sections 0-8)

*Report of an AI agent (Grok Bot using Grok Build) on an earlier version of the appendices of [P122.md](../P122.md). No human has checked it. The scripts named below are in this folder only in part.*

30 December 2026. Text refereed: THEOREM-P.md, 205 lines, sha256 a63ff94cc1a19eb4e93a64fca5df585f8a760c733ffc627b2de2552e2591c037.
"l." = line number of that file. The author's own checks were not opened. Every step was recomputed by hand; all identities and exponents were
also recomputed by my own scripts (folder `scripts/`, outputs `scripts/out_*.txt`, see the end of this report).

## 1. Overall verdict

**Correct after the listed repairs.** I found no error. All identities, all exponents and all stated powers of t are right, and I found no case in
which the statement is false. The repairs R1-R8 (Section 5) are of one to a few lines each: a missing map in the list of time reversals, an
understood hypothesis, missing brackets, and a few places where a true claim is stated too briefly. None of them changes a statement, an exponent or
the structure of the proof. **There is no real problem to report.**

| item | text | verdict |
|---|---|---|
| 1 | Section 0: (L1), (L2), time reversal | (L1), (L2) OK. GAP (trivial): the reversal for the Zakharov system is not listed; for NLS it changes F (R1) |
| 2 | Section 1: gKdV | OK |
| 3 | Section 2: identity (E) | OK |
| 4 | Section 3: NLS, H^2, d ≤ 3 | OK |
| 5 | Section 4: NLS, k ≥ 3, d ≤ 3 | OK (wording slip for d = 1, R3) |
| 6 | Section 4b: NLS on T^4 | s = 2: OK. k ≥ 4: OK. k = 3: GAP (trivial): the bootstrap threshold must be ≥ P(T) (R4) |
| 7 | Section 4c: non-smooth powers | GAP (small): true, but three points need a sentence each; completed in R5 |
| 8 | Section 5: NLW | OK (wording slip for d = 1, R3; the cut-off argument is written out in R6) |
| 9 | Section 6: Zakharov | OK (brackets missing in H, l. 171; "n, V real, c ≠ 0" is used, R2) |
| 10 | Section 8: example | OK. GAP (trivial): persistence of H^s along the L^2 iteration is used but not said (R7) |

## 2. The items in detail

### Item 1. Section 0 (l. 27-34): lemmas OK, one trivial gap
- (L1): (Y^κ)' = κY^{κ-1}Y' ≤ κP(t); integrate, P is nondecreasing. For Y = E_k + P(t) the extra term P' is ≥ 0 and again ≤ P Y^{1-κ}.
- (L2): Y_{j+1}^κ ≤ Y_j^κ(1+CY_j^{-κ})^κ ≤ Y_j^κ + κC. It is also used with C = P(T) (l. 142), which is fine for the finitely many steps in [0,T].
- Reversal. (a) u(-t,-x): OK. (c) u(-t,x): OK. (b) v = ū(-t,x) satisfies i v_t + Δv = conj(g) = ∂F/∂u, that is, NLS with F(x,ū,u) in place of
  F(x,u,ū). The equation changes, but the new F is real and satisfies the same hypotheses with the same constants, so the reduction is valid.
  (d) None of the three listed maps is the one for (d). The right one is (ū, n, -V)(-t,x) (checked symbolically). See R1.
- Interpolation with H^1 (for n, V: with L^2) gives real s. OK.

### Item 2. Section 1 (l. 36-54): OK
- l. 40, 41, 43 hold for an abstract function f (Euler operator, so for all smooth periodic u at once); 1/2 - 5/12 = 1/12.
- l. 43-44: ∫|f'''||u_x|^5 ≤ C‖u_x‖_∞^3‖u_x‖_2^2, and u_x has a zero, so ‖u_x‖_∞^2 ≤ 2‖u_x‖_2‖u_xx‖_2. With Y = E+C: Y' ≤ CY^{3/4}, N ≤ C(1+t)^2.
- l. 46-49: products enumerated for k = 3..7. Coefficient k+1 correct; two factors of order k-1 need 2(k-1) ≤ k+1, i.e. k = 3 and u_xx^2 only.
  k = 3: R contains (2,2), (2,1,1), (1,1,1,1), R~ contains (2,1), (1,1,1). ‖u_xx^2‖_2 ≤ ‖u_xx‖_∞‖u_xx‖_2 ≤ PN^{1/2}. The rest is ≤ P.
- l. 51, 52 verified for k = 3..6 (abstract f). In l. 54 the cubic terms cancel. Only ∫u_xx^2 ∂³u (k = 3) costs N^{3/2}; for k ≥ 4 all terms are ≤ PN.

### Item 3. Section 2, identity (E) (l. 56-65): OK
- By hand: u_t = iΔu - ig. Re∫iΔw·w̄ = 0 and Re(-iB|w|^2) = 0 (B = ∂_u∂_ūF = Δ_{Re u,Im u}F/4 is real), so d/dt‖w‖^2 = 2Im∫(A w̄·w̄ + R_k·w̄).
  From v̄_t = -iΔv̄ + i∇^{k-1}ḡ: 2Re∫A v̄·v̄_t = 2Im∫A v̄·Δv̄ - 2Im∫A v̄·∇^{k-1}ḡ, and one integration by parts turns 2Im∫A v̄·Δv̄ into
  -2Im∫A w̄·w̄ - 2Im∫∇A·(v̄·∇v̄). The terms with w̄·w̄ cancel. This uses only that all d^k components of ∇^k u are summed. Any d, any k ≥ 2.
- Exact test (integer arithmetic, no rounding): 45 random cases, d = 1..4, k = 2..6, F a real polynomial with x-dependent coefficients, not gauge
  invariant; E_k' computed by the chain rule along the equation. Equality in all cases.
- Along true solutions (d = 1,2,3, k = 2,3, F with sin, exp, (1+|u|^2)^{3/2} and cos x): increment of E_k = ∫ right side of (E) dt, relative error 1e-12.

### Item 4. Section 3 (l. 67-106): OK
- (3.1). R_2 consists of g_xx, g_xu∇u, g_uu∇u∇u (and conjugates): |R_2| ≤ C[(1+|u|)^{q+1} + (1+|u|)^q|∇u| + (1+|u|)^{q-1}|∇u|^2];
  |∇A| ≤ C[(1+|u|)^q + (1+|u|)^{q-1}|∇u|]; |A_t| ≤ C(1+|u|)^{q-1}|u_t|; |A v̄·∇ḡ| ≤ C[(1+|u|)^{2q+1}|∇u| + (1+|u|)^{2q}|∇u|^2].
  The inequality of l. 71, and (1+|u|)^{2q+1}|∇u| ≤ (1+|u|)^{2q+2} + (1+|u|)^{2q}|∇u|^2, give exactly the four terms. This also holds for q = 1 (used in 4b).
- (3.2). ‖(1+|u|)^{q+1}‖_2 ≤ U^q‖1+|u|‖_2; ‖(1+|u|)^{q-1}|∇u|^2‖_2 ≤ U^{q-1}‖∇u‖_4^2 ≤ CU^qN. OK. |E_2 - ‖∇²u‖^2| ≤ CU^q OK.
- d = 1: first and second term ≤ C(1+‖u_x‖_∞)(1+‖u_x‖_2)‖u_xx‖_2, third ≤ C‖u_t‖_2‖u_x‖_∞‖u_x‖_2 with ‖u_t‖_2 ≤ CN, fourth ≤ C. So N^{3/2}, κ = 2. OK.
- Strichartz. The L^4 norm to the fourth is Σ_{m,τ}|Σ a_{n1}a_{n2}|^2; n_1 → 2n_1-m = n_1-n_2 is injective, lies on |x|^2 = 2τ-|m|^2 ≤ 4R^2. Cauchy-Schwarz gives
  S_d(R)‖φ‖_2^4. r_2(K) ≤ C_εK^ε, r_3(K) ≤ Σ_z r_2(K-z^2) ≤ C_εK^{1/2+ε}. OK (also checked exactly for random φ, d = 2,3).
- (3.3), (3.4). Loss S_d^{1/4} = R^{0+} (d = 2), R^{1/4+} (d = 3); Bernstein L^4 → L^∞ costs R^{3/4} in d = 3, total R^{1+}. The dyadic sums converge because
  of ε; the integral term is Minkowski with the factor 1_{s<t}. OK.
- One step, d = 3. (3.4) with ε = η gives X_J ≤ C_1N_0^η(1+|J|^{1-q/4}X_J^q), because q < 4. K(1-q/4) = q, so at the first point with X_J = 2C_1N_0^η
  one has |J|^{1-q/4}X_J^q ≤ c^{1-q/4}(2C_1)^q ≤ 1/2, a contradiction. X_J is continuous in |J| and starts at 0: correct. ∫_JU^q ≤ C(c + c^{1-q/4}(2C_1)^q)
  is small, Duhamel in H^2 gives N ≤ (3/2)N_0, so J = I. (3.3) with ε = η/2 gives N_0^{1/4+η/2}. The terms of (3.1), recomputed:
  first N_0 · N_0^{(q-3)_+/2} · N_0^{η min(q-1,2)} · N_0^{1/2+η} = N_0^{γ+≤3η} (time integrability: 2min(q-1,2) ≤ 4); second N_0^{q/2}; third
  sup U^{2q-4}∫U^4 ≤ N_0^{q-2+4η}; fourth N_0^{q-2} (2q+2 ≥ 6 is where q ≥ 2 is needed). γ = max(3/2, q/2) < 2 because q < 4.
- One step, d = 2. U^{2q} ≤ C_ηN_0^η, ∫_JU^qN ≤ Cc N_0^{1-η/2}, ‖∇u‖_{L^4} ≤ CN_0^η; first term N_0 · N_0^{η/2} · N_0^{2η}; second ≤ CN_0, third ≤ CN_0^η, fourth ≤ C. γ = 1. OK.
- Iteration. q/2 < 2, so Z = E_2+C_0 is comparable to N^2. (γ+4η)/2 = 1-κ. For t_j < T the step is ≥ c(N*)^{-Kη}, so there are ≤ 1+CT(N*)^{Kη} steps, and
  N* ≤ 2max N(t_j). Dividing by (N*)^{Kη} gives (N*)^{2κ-Kη} ≤ C(1+T), 2κ-Kη = 2-γ-(4+K)η > 0 for small η (K is fixed). Limit exponents: 1 (d = 2);
  max(2, 2/(4-q)) = max(2, 2/(6-p)) (d = 3), also for p ≤ 4, where it is 2. They agree with l. 22. OK.

### Item 5. Section 4 (l. 108-116): OK
- Products in R_k enumerated for k = 3..8, d = 1,2,3; best possible power of N: 1/2 for (d,k) = (3,3), 0+ for (2,3), 0 otherwise. The claims are met.
- k = 3: ‖∇²u∇u‖_2 ≤ ‖∇²u‖_3‖∇u‖_6 (H^{1/2} ⊂ L^3 for d = 3). Second term ≤ P(‖∇²u‖_2+‖∇u‖_6‖∇²u‖_3)N ≤ PN^{3/2}. Third ≤ P‖u_t‖_2‖∇²u‖_4^2 ≤ PN^{3/2}. Fourth ≤ P. OK.
- k ≥ 4: H^{k-1} ⊂ W^{k-3,∞}; two factors of order ≥ k-2 need k ≤ 4; (3,1) for k = 4 has only one such factor. 1/6+1/2+1/3 = 1 in the third term, and
  u_t ∈ H^1 ⊂ L^6 because k-1 ≥ 3. OK.
- Wording (l. 110): for d = 1 there is no growth hypothesis on F, so "‖u‖_∞ ≤ P" would not make the derivatives of F at u polynomially bounded (F may grow like
  exp|u|). What is needed is ‖u‖_∞ ≤ C(M), which l. 69 says. See R3.

### Item 6. Section 4b (l. 118-144): OK, one trivial gap at k = 3
- (S): I looked up arXiv:1403.5335v3, Theorem 2.4: for p ≥ 2(n+1)/(n-1) and |I| ≳ 1 the factor is N^{(n-1)/2-(n+1)/p+ε}|I|^{1/p}. For n = 5, p = 3 the
  exponent is 2-2+ε. The endpoint p = 3 is included and θ_i = 1 is allowed. The citation is correct.
- (S'): TT* gives L^{3/2} → L^3 with C_η^2R^{2η} for the integral over all of I; Christ-Kiselev for L^{3/2}(I;L^{3/2}) → L^3(I;L^3) needs 3/2 < 3 only. OK.
- Fixed-time bounds, exponents recomputed: 2/3 = 1/4+5/12; 5/12 = (1/2)(1/2)+(1/2)(1/3); 2/3 = 1/6+1/2; 1/6 = 5/12-1/4; 1/4+2·3/8 = 1; 3/8 = (1/2)(1/2)+(1/2)(1/4).
  In time: ‖∇u‖\_3^{1/2} and ‖∇u‖\_3^2 are in L^{3/2}\_t with norms ≤ CY^{1/2}, Y^2. OK.
- R ≤ N_0: linear part R^η‖∇u(t_0)‖\_2. R > N_0: linear part R^{η-1}N_0. The sums over R give N_0^{2η}(1+Y)^{1/2} + N_0^{2η-1}Y^2 (the text has the weaker N_0^{3η}).
- Bootstrap: at Y = N_0^{1/2} the right side is ≤ C(N_0^{1/4+3η}+N_0^{2η}) < N_0^{1/2}. So Y < N_0^{1/2}, the quadratic term is ≤ CN_0^{2η-1/2}Y ≤ Y/2, and Y ≤ CN_0^{6η}. OK.
- Bernstein 4(1/3-1/4) = 1/3; Σ_{R≤N_0}R^{1/3+2η} and N_0Σ_{R>N_0}R^{-2/3+2η} are both ≈ N_0^{1/3+2η}; Hölder in t. Increment N_0^{1+2/3+12η} = N_0^{5/3+12η}; Z^{5/6+6η}; κ = 1/6-6η;
  N ≤ C(1+t)^{3+ε}. The energy difference CN ≤ CN_0 is absorbed. N < 2N_0 uses ‖u‖\_{H^2} ≤ ‖∇²u‖\_2+C(M). OK.
- k = 3: with fixed-time norms the second and third term of (E) would give N^2, so Strichartz is really needed here, and it is used correctly. Recomputed:
  ‖∇²u‖\_{12/5} ≤ PN^{1/3}; ‖∇u‖\_{9/2} ≤ PN^{1/9}; 1/6 = 1/8+1/24; W^{1,3} ⊂ L^{12}; first and second term ≤ N_0∫P(1+‖∇²u‖\_3)^{3/2} ≤ PN_0^{1+9η/2}; third (u_t, ∇²u, ∇²u in L^3)
  and fourth ≤ PN_0^{9η}. |E_3-‖∇³u‖^2| ≤ PN. Fourth derivatives of F are bounded (p = 3), as needed for (∇u)^3. The conclusion "with (L2)" is right, but the
  threshold N_0 ≥ C now becomes N_0 ≥ P(T), which is not said. See R4.
- k ≥ 4: worst product (3,1) for k = 4: L^3·L^6, H^{2/3} ⊂ L^3, ∇u ∈ H^2 ⊂ L^6. For k ≥ 5 ∇u is bounded and ‖R_k‖\_2 ≤ P. Third term: L^4·L^{8/3}·L^{8/3}. E_k' ≤ PN^{5/3}, (L1) with κ = 1/6. OK.

### Item 7. Section 4c (l. 146-155): true; small gaps, completed in R5
- All estimates are right: |g_ν(u_ν)-g(u)|; Gronwall for d ≤ 3; for d = 4 Hölder with r, r' and ‖w‖\_{2r'}^2 ≤ ‖w‖\_2^{2-4/r}‖w‖\_4^{4/r} (exponent correct); ‖u‖\_r ≤ Cr‖u‖\_{H^2} (even
  r^{1/2}); with r = log(1/‖w‖\_2) the factor ‖w‖\_2^{-4/r} is e^4 and Osgood applies.
- Three points are too short: (i) F_ν satisfies the uniform bounds only for |β| ≤ 3; (ii) why u_ν stays smooth in d = 4, where H^2 is not in L^∞; (iii) the order of
  the continuity argument, since K, the smallness of w and the bound ‖u_ν‖\_{H^1} ≤ 2M depend on each other.
- l. 155: with G = ∫\_0^{|u|^2}F the third derivatives 2ūF'+|u|^2ūF'', 2uF'+u^2ūF'', u^3F'' are bounded and the second ones are O(|u|). So the hypotheses of 4c hold with p = 3. OK.

### Item 8. Section 5 (l. 157-167): OK
- N N' = -∫∇u_t·∇(f(x,u)), so N' ≤ ‖∇(f(x,u))‖\_2; the same for N_k. ‖∂\_xf‖\_2 ≤ C: (1+|u|)^3 ∈ L^2 for d = 3 (L^6), (1+|u|)^2 ∈ L^2 for d = 4 (L^4). OK.
- d = 1, 2: OK. From N ≤ C(1+t)(1+log(2+N))^{m/2} one gets l. 161.
- d = 3: 1/4+3/12 = 1/2 (scaling at H^1), 1/4+2/24 ≤ 1/2 (admissible). ‖(1+|u|)^2∇u‖\_2: 2/12+1/3 = 1/2. ‖∇u‖\_3 ≤ C(1+N)^{1/2}. ((1+N)^{1/2})' ≤ C(1+‖u‖\_12)^2, integrable over
  unit intervals with a fixed bound. N ≤ C(1+t)^2. OK.
- d = 4: 1/3+4/6 = 1, 1/3+3/12 ≤ 3/4. 1/6+1/3 = 1/2, ‖∇u‖\_3 ≤ C(1+N)^{2/3}. N ≤ C(1+t)^3. OK.
- Higher norms: Moser estimate OK. d = 4, k = 2: ‖f_uu|∇u|^2‖\_2 ≤ C‖∇u‖\_4^2 ≤ P, ‖f_u∇²u‖\_2 ≤ P(1+‖u‖\_∞), and ‖u‖\_∞ ≤ C‖u‖\_{H^2}^{1/2}‖u‖\_{H^3}^{1/2} is true in d = 4 (even with a
  logarithm). k ≥ 3: H^3 ⊂ L^∞. OK.
- Wording (l. 166): the sentence "for d ≤ 3, ‖u‖\_∞ ≤ P" is not enough for d = 1, where f has no growth condition; use ‖u‖\_∞ ≤ C(M). See R3.

### Item 9. Section 6 (l. 169-191): OK
- H is conserved if the leading 1/2 multiplies everything: H = (1/2)∫[ |u_x|^2 + (1/2)(n^2+c^2V^2) + n|u|^2 ]. Read as (1/2)∫|u_x|^2 + ∫[...] it is not conserved (checked
  numerically). The brackets should be written. Then 2H ≥ ‖u_x‖^2 + (1/4)‖n‖^2 + (c^2/2)‖V‖^2 - C‖u‖\_2^3‖u‖\_{H^1}. OK for n, V real and c ≠ 0 (R2).
- Level 2: d/dt‖u_t‖^2 = 2∫n_t Im(uū_t); Im(uū_t) = |u_x|^2-ρ_xx/2+nρ (pointwise); (1/2)d/dt(‖n_x‖^2+c^2‖V_x‖^2) = ∫n_tρ_xx; 2∫n n_tρ = d/dt∫n^2ρ - ∫n^2ρ_t. Line 175 is exact.
  Right side ≤ CN^{3/2}, κ = 1/4, N ≤ C(1+t)^2. OK.
- Level m+1: l. 180-185 verified for m = 2..5 with the Euler operator (all functions at once), for m = 2..8 with random trigonometric polynomials in exact
  arithmetic, and for m = 2,3,4 along a true solution. OK.
- Bounds: all terms of E' enumerated for m = 2..6; the best power is N^{3/2} for m = 2 (from ∂^{m-1}n ∂^{m-1}u_t ū_xx, ∂^{m-1}n ∂^m u ū_xt, ∂^m n u_t ∂^m ū, ∂^m u n_x ∂^{m-1}ū_t) and N for m ≥ 3.
  The four correction terms of E are ≤ PN (∫∂^m n ∂^m ρ), the others ≤ P. OK.
- l. 191 is right: ñ = n-m(t), ũ = e^{iμ}u, μ' = m, solve the same system with a periodic V. In (d) as stated ("on T") this case does not occur.

### Item 10. Section 8 (l. 199-205): OK, one trivial gap
- L = i(sin x ∂_x + (1/2)cos x) is symmetric; ρ_t = (sin x ρ)_x (the W term drops out because W*|u|^2 is real); φ_t = sin φ, φ_t = sin x φ_x; J = e^t cos²(y/2)/cos²(x/2);
  |u|^2 = J|u_0(φ_t)|^2; for t < 0 J = e^{|t|}sin²(y/2)/sin²(x/2). All verified symbolically, and against a numerical solution with W ≠ 0 up to |t| = 4.
- Lower bound: J ≥ e^t cos²(y/2), and max|cos(y/2)u_0(y)| > 0 for continuous u_0 ≠ 0. With H^s ⊂ L^∞, s > 1/2: OK. (Not sharp: with ‖u‖\_∞ ≤ C‖u‖\_2^{1-1/(2s)}‖u‖\_{H^s}^{1/(2s)} one gets
  ce^{s|t|}, which is also what the computation shows.)
- Upper bound: true, but "iteration gives" hides the fact that on each L^2 time step the H^s norm grows at most by a fixed factor. This needs an H^s estimate that is
  linear in ‖u‖\_{H^s}; it holds (R7). Also ‖u(t)‖\_{H^s} ≤ C^{|t|} should be C^{1+|t|}, C depending on the data.

## 3. Is the statement false in some case?

I found none. Hypotheses that are used:
- F real (B real, reversal): stated. No sign condition is needed, since M < ∞ is assumed. No condition on mean values is needed: the only places are
  ‖u_x‖_∞^2 ≤ 2‖u_x‖_2‖u_xx‖_2 and Poincaré for derivatives, which are automatic on T^d.
- Growth of the x-derivatives of F and f: needed, and stated (d ≥ 2). d = 1 needs no growth condition, but only because ‖u‖_∞ ≤ C(M), not ≤ P(t) (R3).
- (d): n, V real-valued (conservation of ‖u‖_2 and H), c real and ≠ 0 (coercivity in V, l. 171 and 190), V periodic. Not stated; standard for the system (R2).
- p < 6 (d = 3) and p = 3 (d = 4) enter through q < 4 and through bounded third derivatives of F. For d = 4, s > 2 and F = |u|^3 nothing is claimed (F is not smooth), consistently.

## 4. List of slips (all harmless)

| line | slip |
|---|---|
| 1, 19, 24, 193, 199, 202 | "the 1994 text", "the text", "the verdict", "reading (b)" are not defined in this self-contained file; give the reference |
| 5-6 | time stamp "05:40 UTC" is later than the time stamp of the file itself (05:32 UTC) |
| 19 | "n, V real, c ≠ 0" missing (R2) |
| 21-23 | no κ is given for (c) at s = 2; the proof gives 1 (d = 1), 1+ε (d = 2), 2 (d = 3), 3 (d = 4) |
| 24 / 73 | two different displays are called (3.1) |
| 29 | reversal for (d) missing; for (b) F becomes F(x,ū,u) (R1) |
| 21, 33-34, 104-106 | κ denotes both the power of t and the exponent in (L1), (L2); on l. 104-106 the two meet |
| 44, 116, 138, 144, 190 | (L1)/(L2) are applied to E + const or E_k + P(t), chosen ≥ 1 and with N^2 ≤ C(E+C), resp. P·(E_k+P); said only on l. 54 and 103 |
| 92 | J ⊂ I should be said |
| 101 | "the others less": the second term is ≤ CN_0, i.e. not larger; fine |
| 110 | d = 1: use ‖u‖_∞ ≤ C(M), not H^2 ⊂ L^∞ (R3) |
| 122 | Christ-Kiselev lemma without reference |
| 142 | threshold N_0 ≥ P(T) not said (R4) |
| 150-152 | "satisfy the same bounds" holds for abs(β) ≤ 3 only (R5) |
| 166 | d = 1: Q need not be a polynomial; use ‖u‖_∞ ≤ C(M) (R3) |
| 171 | brackets missing in H (R8) |
| 181 | C(m,j) = binomial coefficient: not defined, and C is also the generic constant |
| 187-188 | "move one x-derivative and the time derivative" is true for the term j = m-1 of the first sum; in the second sum only the time derivative is moved |
| 203 | C^{abs(t)} should be C^{1+abs(t)}; H^s persistence not said (R7) |

No wrong exponent and no wrong constant was found in any formula.

## 5. Repairs

**R1 (l. 29).** Add: "For (b), ū(-t,x) solves the equation with F(x,ū,u) instead of F(x,u,ū), which satisfies the same hypotheses. For (d) use (ū, n, -V)(-t,x)."

**R2 (l. 19).** Add: "n, V real-valued and C^∞, c ≠ 0 a real constant."

**R3 (l. 110, 166; d = 1).** Add: "If d = 1, H^1 ⊂ L^∞ gives ‖u‖_∞ ≤ C(M), so all derivatives of F (of f) at u are ≤ C, without any growth condition." With this, Sections 4 and 5
work for d = 1 as written.

**R4 (l. 140-142; d = 4, k = 3).** Fix T ≥ 1 and P = P(T). Let P_1 = P_1(T) be a large polynomial, t_j = j, N_0 = max(N(t_j), P_1), and J the largest initial interval of
[t_j, t_j+1]∩[0,T] with N ≤ 2N_0. The estimates of the text give on J: ‖∇³u(t)‖\_2^2 ≤ N_0^2 + PN_0 + PN_0^{1+9η}, hence N(t) ≤ N_0 + P + PN_0^{(1+9η)/2} < 2N_0 if P_1 is large
compared with a fixed power of P. So J is the whole interval. Let Z_j = E_3(t_j)+P_2(T), P_2 so large that Z_j ≥ 1 and N_0^2 ≤ P_2Z_j. Then Z_{j+1} ≤ Z_j + PZ_j^{(1+9η)/2}, and (L2)
with C = P(T), κ = (1-9η)/2 gives N ≤ P(T) on [0,T].

**R5 (Section 4c).** Let 0 < ν ≤ 1.
 (i) |∂^βF_ν(z)| ≤ C(1+|z|)^{max(p-|β|,0)} for |β| ≤ 3 with C independent of ν. For |β| ≥ 4 only |∂^βF_ν(z)| ≤ C_{β,ν}(1+|z|)^{max(p-3,0)}. The second bound is used only
     qualitatively, in (iii).
 (ii) The data are smooth and g_ν is smooth, so there is a maximal smooth solution u_ν on [0,T_ν), and T_ν < ∞ only if ‖u_ν‖\_{H^3} is unbounded (H^3 is an algebra for d ≤ 4).
     Let [0,τ) ⊂ [0,T]∩[0,T_ν) be the maximal interval with ‖u_ν‖\_{H^1} ≤ 2M. The proofs of Sections 3 and 4b for s = 2 are local in time (cut the last step at τ) and use only
     |β| ≤ 3, 2M and ‖u_ν(0)‖\_{H^2} ≤ ‖u(0)‖\_{H^2}. So ‖u_ν(t)‖\_{H^2} ≤ C(1+t)^κ ≤ K on [0,τ), with C, K independent of ν, and C independent of T.
 (iii) τ < T_ν or τ = T: for d ≤ 3, ‖u_ν‖\_∞ ≤ C_K and ‖u_ν‖\_{H^3} grows at most exponentially (constant depending on ν); for d = 4 use the k = 3 part of 4b on [0,τ) with constants
     depending on ν and K. In both cases ‖u_ν‖\_{H^3} is bounded on [0,τ); higher norms follow from ‖u_ν‖\_∞ ≤ C‖u_ν‖\_{H^3}.
 (iv) w ∈ C(H^2)∩C^1(L^2), so d/dt‖w‖\_2^2 = 2Im∫(g_ν(u_ν)-g(u))w̄ is legitimate. d ≤ 3: Gronwall. d = 4: put z = ‖w‖\_2^2+ν and r = (1/2)log(1/z) ≥ 4; then rz^{1-2/r} = e^4rz, so
     z' ≤ Cz log(1/z) and z(t) ≤ z(0)^{exp(-Ct)}. Since z(0) = ‖P_{≤1/ν}u(0)-u(0)‖\_2^2+ν → 0, sup_{[0,τ)}‖w‖\_2 ≤ ω(ν) → 0, where ω depends on K, T and u(0) only.
 (v) ‖w‖\_{H^1} ≤ (‖w‖\_2‖w‖\_{H^2})^{1/2} ≤ (2Kω(ν))^{1/2}, so ‖u_ν‖\_{H^1} ≤ M+(2Kω(ν))^{1/2} < 2M for small ν (M = 0 is trivial). By continuity and (iii), τ = T.
 (vi) u_ν(t) → u(t) in L^2 and ‖u_ν(t)‖\_{H^2} ≤ C(1+t)^κ imply ‖u(t)‖\_{H^2} ≤ C(1+t)^κ (Fatou on the Fourier side). T is arbitrary and C does not depend on it.

**R6 (l. 162, optional).** Let ũ be the periodic lift of u to R^d and χ a cut-off, χ = 1 for |x| ≤ π√d+1. By finite speed of propagation ũ equals on [t_0,t_0+1]×[-π,π]^d the
solution of the wave equation on R^d with data χ(ũ,ũ_t)(t_0) and right side -χf(x,ũ); its data are ≤ CM in Ḣ^1×L^2 and its right side is ≤ C in L^1_tL^2_x. Apply the
Strichartz estimate on R^d.

**R7 (l. 202-203).** For integer s: Re⟨∂^s(sin x u_x+(1/2)cos x u), ∂^s u⟩ = s∫cos x|∂^s u|^2 + O(‖u‖\_{H^{s-1}}‖u‖\_{H^s}), and ‖(W*|u|^2)u‖\_{H^s} ≤ C_s‖W‖\_{C^s}‖u‖\_2^2‖u‖\_{H^s}. As ‖u‖\_2 is constant,
d/dt‖u‖\_{H^s} ≤ C‖u‖\_{H^s} and ‖u(t)‖\_{H^s} ≤ e^{C|t|}‖u(0)‖\_{H^s}; real s by interpolation with L^2.

**R8 (l. 171).** Write H = (1/2)∫[ |u_x|^2 + (1/2)(n^2+c^2V^2) + n|u|^2 ].

## 6. What was computed (scripts/, run with ~/work/venv/bin/python)

- `ref_gkdv.py`: Section 1 for abstract f (Euler operator), k up to 7.
- `ref_nls_identity.py` (+ `ref_nls_identity_core.py`): identity (E), exact integer arithmetic, 45 cases.
- `ref_zakharov.py`: conservation laws, level 2, level m+1 (Euler operator m ≤ 5; exact random tests m ≤ 8).
- `ref_exponents.py`: 133 rational checks of all Hölder, Sobolev, Gagliardo-Nirenberg, Bernstein exponents and of the final powers of t.
- `ref_term_powers.py`: best fixed-time power of N for every multilinear term of the E' formulas, compared with the claims.
- `ref_strichartz.py`: lattice-point proof of the L^4 estimate, exact for random φ; growth of S_2, S_3.
- `ref_pde_numeric.py`: the energy identities along numerical solutions of gKdV, NLS (d = 1,2,3), Zakharov.
- `ref_example.py`: Section 8 (symbolic and numerical), time reversals (a), (d). `ref_misc.py`: l. 24, 29 (b), 153, 155, 159.

## 7. Not checked

- Whether the equations coincide with (3.1), (3.13), (3.14) of the 1994 text, and what exactly is stated in GAFA 3 (1993) and GAFA 5 (1995) (l. 155, R2 in Section 7): not opened. Not used in the
  proof.
- Quoted as known: Bourgain-Demeter Theorem 2.4 (statement looked up), Christ-Kiselev, Brezis-Gallouet, Agmon, Moser estimates, wave Strichartz estimates on R^3, R^4 (admissibility checked),
  and standard local well-posedness in H^k, k > d/2, for smooth nonlinearities.
- Remarks R1 and R3 of Section 7 are correct. (R1: u = 0 on the faces and the equation force all even normal derivatives to vanish there, so the odd extension is smooth. R3: the exponents of
  Theorem 2.4 for p = 4 are 0+ (d = 2) and 1/4+ (d = 3); Section 4b also carries over.)
