# Radial solutions of -ΔW + W = |W|^{4/d} W in R^d, d = 3, 4, with 0, 1, 2 zeros: rigorous masses

Computer-assisted proof; companion of `CERT.md` (d = 2). The text is self-contained. Files: `certificate_d34.json` (data),
`verify_d34_arb.py` (first program, ball arithmetic), `out_d34_arb.txt` (its output, copied in Section 6); `verify_d34_second.py` (second program, Python integers, other
method, written without knowledge of the first), `METHOD_d34_second.md` (its method with complete proofs), `out_d34_second.txt` (its output); see Section 5.
30 December 2026.

## 0. Statement

Let d ∈ {3,4}, p = 1 + 4/d (p = 7/3 for d = 3, p = 2 for d = 4) and f(s) = |s|^{p-1} s = |s|^{4/d} s. The function f is odd and of class C¹,
f'(s) = p|s|^{p-1}, but it is not smooth at s = 0. For β ∈ R let u = u_β be the solution of

    (1)   u'' + (d-1)u'/r - u + f(u) = 0  (r > 0),    u(0) = β,  u'(0) = 0,

and let H = H_β = u'²/2 - u²/2 + |u|^{p+1}/(p+1). "Zero of u" means a zero r ∈ (0,∞).

**Theorem.** Let β_- = m/10^24 and β_+ = (m+1)/10^24 with m = m_{d,k} from the table.

| d | k | m_{d,k} | β |
|---|---|---|---|
| 3 | 0 |  4191723335108106725806636 |  4.191723335108106725806636... |
| 3 | 1 | 11176621485195510470100897 | 11.176621485195510470100897... |
| 3 | 2 | 19946350358219118911658482 | 19.946350358219118911658482... |
| 4 | 0 |  8671934299986792698110008 |  8.671934299986792698110008... |
| 4 | 1 | 37209564704899528176201827 | 37.209564704899528176201827... |
| 4 | 2 | 96333272419330719120145504 | 96.333272419330719120145504... |

For each row there is β_{d,k} ∈ (β_-, β_+) such that u = u_{β_{d,k}} has exactly k zeros and W_{d,k}(x) = u(|x|), x ∈ R^d, is a real radial solution of
-ΔW + W = |W|^{4/d} W in R^d, W_{d,k} ∈ C²(R^d), and W_{d,k}, ∇W_{d,k}, D²W_{d,k} decay exponentially (so W_{d,k} ∈ H²(R^d)). The masses
||W_{d,k}||² = ∫_{R^d} W_{d,k}² dx satisfy

    63.78311578439  <  ||W_{3,0}||²  <  63.78311578441
    473.69649324    <  ||W_{3,1}||²  <  473.69649325
    1533.447095     <  ||W_{3,2}||²  <  1533.447097
    408.8568866837  <  ||W_{4,0}||²  <  408.8568866839
    2894.80997223   <  ||W_{4,1}||²  <  2894.80997225
    10414.233196    <  ||W_{4,2}||²  <  10414.233198

and

    7.4266753421  <  ||W_{3,1}||²/||W_{3,0}||²  <  7.4266753423
    24.04158336   <  ||W_{3,2}||²/||W_{3,0}||²  <  24.04158338
    7.0802524465  <  ||W_{4,1}||²/||W_{4,0}||²  <  7.0802524467
    25.47158562   <  ||W_{4,2}||²/||W_{4,0}||²  <  25.47158563 .

(The ratio intervals are computed from the unrounded enclosures of the masses.)

W_{d,0} is positive. The positive radial solution in H¹(R^d) is unique (Kwong 1989 for all 1 < p < (d+2)/(d-2); here 7/3 < 5 and 2 < 3; M. K. Kwong,
Arch. Rational Mech. Anal. 105 (1989), 243-266; see Section 7 of `CERT.md` for the sources in which we have read this statement), so W_{d,0} = Q is the ground state. Hence **||W_{d,k}||²/||Q||² is not an integer for d = 3, 4 and k = 1, 2.**

Not claimed: uniqueness of β_{d,k} for k ≥ 1.

## 1. The initial value problem

In Sections 1 and 2, d ≥ 2 is any integer and p > 1 any real number, f(s) = |s|^{p-1}s.

**Lemma 1.** For each β ∈ R there is exactly one u = u_β ∈ C²([0,∞)) which satisfies (1). Moreover:

(a) (β,r) ↦ (u_β(r), u_β'(r)) is continuous on R × [0,∞);
(b) H_β' = -(d-1)u'²/r ≤ 0 on (0,∞), so H_β is nonincreasing;
(c) if β ≠ 0, then u_β and u_β' have no common zero in [0,∞); hence the zeros of u_β are simple, each compact interval contains finitely many of them, and
H_β > 0 at each of them;
(d) W(x) = u_β(|x|) is of class C² in R^d and -ΔW + W = |W|^{p-1}W.

*Proof.* Equation (1) is (r^{d-1}u')' = r^{d-1}(u - f(u)). A function u ∈ C([0,∞)) satisfies

    u(r) = β + ∫_0^r t^{1-d} ∫_0^t s^{d-1} (u(s) - f(u(s))) ds dt                                            (2)

if and only if u ∈ C²([0,∞)) and u solves (1). (If (2) holds, then u(0) = β and |u'(r)| = r^{1-d}|∫_0^r s^{d-1}(u - f(u))ds| ≤ (r/d) sup_{[0,r]}|u - f(u)|, so u'(0) = 0;
also u'(r)/r → (β - f(β))/d and u'' = u - f(u) - (d-1)u'/r → (β - f(β))/d as r → 0, so u ∈ C². The converse follows by integrating twice.) Since
∫_0^r t^{1-d}∫_0^t s^{d-1}ds dt = r²/(2d) and f is C¹, for β in a bounded set there is r_* > 0 such that the right side of (2) maps X = {u ∈ C([0,r_*]) : |u - β| ≤ 1} into
{|u - β| ≤ 1/2} and is a contraction with constant 1/2 on X. So there is exactly one solution in X. Every solution of (2) on [0,r_*] lies in X: otherwise there is a first
ρ < r_* with |u(ρ) - β| = 1, but |u - β| ≤ 1 on [0,ρ] implies |u(ρ) - β| ≤ 1/2. This gives existence, uniqueness and continuous dependence on β on [0,r_*], for u - β by the
contraction on a set which does not depend on β, and by the formula for u' also for u'. For r ≥ r_* equation (1) is a regular equation with a C¹ right side, and the classical
theory applies as long as u, u' stay bounded. Now H' = u'(u'' - u + f(u)) = -(d-1)u'²/r, which is (b). The function s ↦ |s|^{p+1}/(p+1) - s²/2 is bounded below and tends to
∞ as |s| → ∞, because p+1 > 2; so H ≤ H(0) bounds u and u'. Hence u exists on [0,∞), and (a) holds. (c) If u(ρ) = u'(ρ) = 0 with ρ > 0, then u = 0 on (0,∞) by
uniqueness, so β = 0; and u_β(0) = β ≠ 0. So zeros are simple, they cannot accumulate at a finite point, and H = u'²/2 > 0 there. (d) For x ≠ 0,
∂_i∂_jW = u'' x_ix_j/r² + (u'/r)(δ_ij - x_ix_j/r²), and this tends to u''(0)δ_ij as x → 0 because u'/r → u''(0). So W ∈ C², and ΔW = u'' + (d-1)u'/r. ∎

## 2. Existence of a decaying solution with k zeros and the tail of its mass

**Lemma 2.** Let k ≥ 0 be an integer, 0 < β_- < β_+, B = [β_-, β_+], and 0 < r_1 ≤ r_-, r_1 ≤ r_+. Assume

(A) for every β ∈ B: u_β has exactly k zeros in (0,r_1], 0 < |u_β(r_1)| < 1, and u_β(r_1)u_β'(r_1) < 0;
(B) u_{β_-} has exactly k zeros in (0,r_-], and H_{β_-}(r_-) < 0;
(C) u_{β_+} has at least k+1 zeros in (0,r_+].

Then there is β* ∈ (β_-, β_+) such that u = u_{β*} has exactly k zeros in (0,∞), all of them in (0,r_1), |u| is strictly decreasing on [r_1,∞), and with
κ = (1 - 2|u(r_1)|^{p-1}/(p+1))^{1/2} > 0

    |u(r)| ≤ |u(ρ)| exp(-κ(r - ρ))   for r ≥ ρ ≥ r_1,                                                        (3)
    0 < ∫_{r_1}^∞ u² r^{d-1} dr ≤ u(r_1)² Σ_{j=0}^{d-1} binom(d-1,j) j! r_1^{d-1-j}/(2κ)^{j+1} .              (4)

u' and u'' are O(e^{-κr}) as r → ∞. So W(x) = u(|x|) and its derivatives of order ≤ 2 decay exponentially.

*Proof.* By (A) and Lemma 1(a), β ↦ u_β(r_1) is continuous and does not vanish on B, so its sign σ is constant on B. Put w_β = σu_β. Then w_β solves the same equation
(f is odd), and for all β ∈ B: 0 < w_β(r_1) < 1, w_β'(r_1) < 0. Let

    T(β) = sup{ R > r_1 : w_β > 0 and w_β' < 0 on [r_1,R] } ∈ (r_1, ∞]

(the set is not empty, by continuity at r_1). If T = T(β) < ∞, then w_β(T) ≥ 0, w_β'(T) ≤ 0, and at least one of the two numbers is 0; by Lemma 1(c) not both. So B is the disjoint union of

    Z = {T(β) < ∞, w_β(T) = 0, w_β'(T) < 0},    N = {T(β) < ∞, w_β(T) > 0, w_β'(T) = 0},    D = {T(β) = ∞}.

*Step 1: Z is open in B.* Let β_0 ∈ Z, T = T(β_0). There is ε > 0 with w_{β_0}' < 0 on [r_1,T+ε] and w_{β_0}(T+ε) < 0. By Lemma 1(a) the same holds for β ∈ B near β_0. For such β the
first zero of w_β after r_1 lies before T+ε, and w_β' < 0 up to it. So β ∈ Z.

*Step 2: N is open in B.* Let β_0 ∈ N, T = T(β_0), w = w_{β_0}. Then 0 < w(T) < 1 and w'(T) = 0, so w''(T) = w(T) - w(T)^p > 0. There is ε > 0 with w > 0 on [r_1,T+ε] and
w'(T+ε) > 0. The same holds for β ∈ B near β_0. For such β, w_β' has a first zero in (r_1,T+ε), and w_β > 0 up to it. So β ∈ N.

*Step 3: if β ∈ N, then u_β has no zero in [r_1,∞).* There is none in [r_1,T]. At T: H_β(T) = w(T)²( w(T)^{p-1}/(p+1) - 1/2 ) < 0 because 0 < w(T) < 1 and p > 1. As H_β is
nonincreasing, H_β < 0 on [T,∞), while H_β ≥ 0 at a zero.

*Step 4: if β ∈ D, then w = w_β → 0 and H_β ≥ 0 on (0,∞).* On [r_1,∞) we have 0 < w ≤ w(r_1) < 1 and w' < 0. So (r^{d-1}w')' = r^{d-1}(w - w^p) > 0: the function r^{d-1}w' is increasing
and negative, and has a limit c ≤ 0. In particular w' → 0. Let l = lim w ∈ [0,1). If l > 0, then w - w^p ≥ ν := min{s - s^p : l ≤ s ≤ w(r_1)} > 0 and (r^{d-1}w')' ≥ ν r^{d-1}, so
r^{d-1}w' → ∞, a contradiction. So l = 0, H_β → 0, and H_β ≥ 0 because it is nonincreasing.

*Step 5: β_+ ∈ Z, β_- ∈ N.* By (A) and (C), u_{β_+} has a zero in (r_1,r_+]. So β_+ ∉ N by Step 3, and β_+ ∉ D because w_β > 0 on [r_1,∞) for β ∈ D. Thus β_+ ∈ Z. By (A) and (B),
u_{β_-} has no zero in (r_1,r_-], and it has none in [r_-,∞) because H_{β_-} < 0 there. So β_- ∉ Z. By Step 4, β_- ∉ D. Thus β_- ∈ N.

*Step 6.* B is connected and Z, N are disjoint, open in B and not empty. So D is not empty. Let β* ∈ D; then β* ≠ β_±. u = u_{β*} has exactly k zeros in (0,r_1], none of them at r_1,
and none in [r_1,∞). |u| = w is strictly decreasing on [r_1,∞). By Step 4, H ≥ 0, i.e.

    w'² ≥ w² - 2w^{p+1}/(p+1) = w²( 1 - 2w^{p-1}/(p+1) ) ≥ κ²w²   on [r_1,∞),

because w ≤ w(r_1) there; and κ² > 1 - 2/(p+1) > 0. As w' < 0 < w, this is -w'/w ≥ κ, and integration gives (3). By (3) with ρ = r_1 the integral in (4) is at most
u(r_1)²∫_0^∞ e^{-2κt}(r_1+t)^{d-1}dt, and ∫_0^∞ t^j e^{-2κt}dt = j!/(2κ)^{j+1}.

*Step 7: derivatives.* If the limit c of r^{d-1}w' in Step 4 were negative, then w' ≤ c r^{1-d} and w(r) = -∫_r^∞ w' ≥ |c|∫_r^∞ t^{1-d}dt, which contradicts (3). So c = 0 and, for r ≥ r_1,

    -r^{d-1}w'(r) = ∫_r^∞ s^{d-1}(w - w^p)ds ≤ ∫_r^∞ s^{d-1}w ds ≤ w(r)∫_0^∞ (r+t)^{d-1}e^{-κt}dt,

so |w'(r)| ≤ C w(r) with C = ∫_0^∞ (1+t/r_1)^{d-1}e^{-κt}dt. By (1), u'' = u - f(u) - (d-1)u'/r is also O(e^{-κr}). The formula for ∂_i∂_jW in the proof of Lemma 1(d)
completes the proof. ∎

## 3. A posteriori error bound for one step

Let h > 0, s ≥ 0, ρ = sh, and let u solve (1) on [ρ,ρ+h] (if s = 0: with u'(0) = 0). Put v(τ) = u(h(s+τ)), 0 ≤ τ ≤ 1, and x = s+τ. With ' = d/dτ,

    (x^{d-1}v')' = h²x^{d-1}(v - f(v)).                                                                      (5)

**Lemma 3.** Let P, Z be real polynomials, with P'(0) = 0 if s = 0, and R = xP'' + (d-1)P' - h²x(P - Z). Let D_1, ζ ≥ 0 satisfy |R| ≤ D_1x and |Z - f(P)| ≤ ζ on [0,1], and let
D ≥ D_1 + h²ζ, A ≥ max_{[0,1]}|P|, e_0 ≥ |v(0) - P(0)|, e_1 ≥ |v'(0) - P'(0)| (e_1 = 0 if s = 0). Let η > 0 and L ≥ h² max(1, p(A+η)^{p-1} - 1), and suppose

    L < 2,   e_0 < η,   μ := (e_0 + e_1 + D/2)/(1 - L/2) < η.

Then, with G = Lμ + D, for all τ ∈ [0,1]

    |v - P| ≤ μ,   |v' - P'| ≤ e_1 + G,   and at τ = 1:   |v - P| ≤ e_0 + e_1 + G/2,   |v' - P'| ≤ (s/(s+1))^{d-1}e_1 + G.

*Proof.* Let δ = v - P. The definition of R gives (x^{d-1}P')' = x^{d-2}(xP'' + (d-1)P') = h²x^{d-1}(P - Z) + x^{d-2}R. Subtract this from (5):

    (x^{d-1}δ')' = h²x^{d-1}[δ - (f(v) - f(P))] - x^{d-1}ε,      ε = R/x + h²(f(P) - Z),   |ε| ≤ D.           (6)

By the mean value theorem f(v) - f(P) = p|ξ|^{p-1}δ with ξ between v and P. If |δ| ≤ η at a point, then |ξ| ≤ A+η there, so 0 ≤ p|ξ|^{p-1} ≤ p(A+η)^{p-1} and
h²|δ - (f(v) - f(P))| ≤ L|δ|. Let τ* be the largest number in [0,1] with |δ| ≤ η on [0,τ*] (it exists since |δ(0)| ≤ e_0 < η), and let m* = max_{[0,τ*]}|δ|. Integrating (6), for
0 < τ ≤ τ*

    x^{d-1}|δ'(τ)| ≤ s^{d-1}e_1 + ∫_0^τ (s+σ)^{d-1}(Lm* + D)dσ ≤ s^{d-1}e_1 + τx^{d-1}(Lm* + D),

so |δ'(τ)| ≤ (s/(s+τ))^{d-1}e_1 + τ(Lm* + D) and |δ(τ)| ≤ e_0 + τe_1 + (τ²/2)(Lm* + D). Hence m* ≤ e_0 + e_1 + (Lm* + D)/2, that is m* ≤ μ < η. If τ* < 1, then by continuity
|δ| ≤ η on a longer interval, a contradiction. So τ* = 1, m* ≤ μ, and the bounds for δ and δ' just proved give all claims. ∎

**Lemma 4.** Let P, Z be real polynomials, P ≥ a > 0 and P ≤ A on [0,1], and |E| ≤ E_0 on [0,1] for E = PZ' - pP'Z. Then on [0,1]

    |Z - P^p| ≤ A^p ( |Z(0)/P(0)^p - 1| + E_0/a^{p+1} ).

*Proof.* y = ZP^{-p} satisfies y' = (Z'P - pP'Z)P^{-p-1} = EP^{-p-1}. So |y - 1| ≤ |y(0) - 1| + E_0/a^{p+1}, and |Z - P^p| = P^p|y - 1|. ∎

**The two kinds of steps.** Since f is odd, -u solves (1) if u does; so the program assumes u(ρ) > 0 (it changes the sign of u if necessary).

*Regular step.* The coefficients of P and Z are rounded Taylor coefficients of v and v^p (degree 64); this choice is not used in the proof. ζ comes from Lemma 4 with
a = P(0) - Σ_{n≥1}|P_n|. The program checks a > μ. So v ≥ P - μ > 0 on [0,1]: **u has no zero in [ρ,ρ+h].**

*Crossing step.* Z = 0 and ζ = A^p, since |f(P)| = |P|^p ≤ A^p. The program checks v(0) > 0, v(1) < 0 and v' ≤ P'(0) + Σ_{n≥2} n|P_n| + e_1 + G < 0 on [0,1]: **u has exactly one zero in
[ρ,ρ+h], and it is an interior point.** Near a zero r_0 of u the regular steps shrink geometrically (h|u'| ≤ |u|/5), and when |u|/|u'| · |u|^p < 10^{-40} a crossing step of length between
2|u/u'| and 4|u/u'| is made. The error of u' caused by dropping f(u) in this step is at most h A^p, less than about 2·10^{-38}
(A ≤ 5|u|). This is how the program avoids the point where f is not smooth.

So every step contains 0 or 1 zeros, known in advance, and the number of zeros is the same for all solutions of the set of initial values.

*Mass.* ∫_ρ^{ρ+h} u²r^{d-1}dr = h^d∫_0^1 v²x^{d-1}dτ. The polynomial P²x^{d-1} is integrated exactly, and |∫_0^1(v² - P²)x^{d-1}dτ| ≤ (2Aμ + μ²)(s+1)^{d-1}.

*Rounding.* Between two steps the state is a pair of balls U ∋ u(ρ), V ∋ u'(ρ), valid for all initial values in the given set. In a step P(0) = mid(U), e_0 = rad(U), P'(0) = mid(hV),
e_1 = rad(hV); the coefficients of P and Z are exact dyadic numbers; the coefficients of R and E, the numbers A, a, ζ, D, L, μ, G and the values P(1), P'(1) are computed in ball
arithmetic, and upper or lower bounds are used as needed. A polynomial is bounded on [0,1] by the sum of the absolute values of its coefficients. For s > 0 (all steps except the
first), D_1 = Σ|R_n|/s; for s = 0, R_0 = (d-1)P'(0) = 0 and D_1 = Σ|R_n|.

## 4. What the program checks

For each row (d,k): r_1 = 16, r_- = r_+ = 36, β_± as in the theorem.

* (A) one integration on (0,16] with the initial datum β = a ball containing [β_-,β_+]: exactly k zeros, 0 < |u(16)| < 1, u(16)u'(16) < 0; enclosure of ∫_0^{16}u²r^{d-1}dr.
* (B) integration on (0,36] with β = β_-: exactly k zeros, H(36) < 0.
* (C) integration on (0,36] with β = β_+: at least k+1 zeros.

By Lemma 2 there is β_{d,k} ∈ (β_-,β_+) with the properties in the theorem, and ||W_{d,k}||² ∈ |S^{d-1}|( ∫_0^{16}u²r^{d-1}dr + [0, tail] ), with the bound (4) for the tail, |S²| = 4π,
|S³| = 2π². The enclosures of (A) are valid for β_{d,k}. Finally the program divides the enclosures, checks n < ||W_{d,k}||²/||W_{d,0}||² < n+1 with an integer n, and
checks that the enclosures of the masses and of the ratios lie strictly inside the intervals of the theorem, which are also stored in `certificate_d34.json`. All checks are `assert` statements; the
program refuses to run with `python3 -O`.

Parameters: 256 bits, degree 64, h = 2^{-j} ≤ 1/8 chosen by a simple rule in `choose_step` (the proof does not depend on it), η = 2^{-20}. The last step is shortened to end at 16 or 36; so
ρ and h are exact rationals, and s = ρ/h is in general a ball.

How the numbers β were found (not part of the proof): bisection with the same integrator.

Tests. (1) The program also accepts d = 2. With the numbers β_0,...,β_3 of `CERT.md` cut to 24 decimals, r_1 = 16 and r_± = 40 all checks pass, and the four masses agree with those of `CERT.md`
within the printed error bounds (data with claimed intervals: `scratch/certificate_d2_short.json`, given on the command line; output: `scratch/out_d2_by_d34.txt`). (2) If m is replaced by m+1 or m-1, the program stops with a failed assertion for each of
the six rows (`scratch/neg34.py`, `scratch/out_neg34.txt`).

## 5. Second program

`verify_d34_second.py` proves the same statements (A), (B), (C), the mass enclosures and the ratio bounds for the same `certificate_d34.json`. It was written by another agent, who had only the
statements (A), (B), (C), the formula for the tail and the data, not the text above and not `verify_d34_arb.py`. The method is different; complete proofs are in `METHOD_d34_second.md`:

* arithmetic: only Python integers (fixed point, unit 2^{-200}, exact defects, outward rounding), no library;
* the error of a piecewise polynomial approximation U is propagated by the weighted energy (e'² + ω²e²)^{1/2}, e = u - U, with a weight ω adapted to each step (no majorant and no Lemma 3 of this text);
* at a zero of u the steps are not tiny: U is a polynomial in |r - z|^{1/3} for d = 3 (a polynomial in r - z on each side for d = 4), which is adapted to the singularity |r - z|^p of f(u).

It needs 32 to 78 steps per integration and about 2 s. Output (`out_d34_second.txt`), masses and ratios:

    d = 3, k = 0:
      mass in [63.783115784398071370, 63.783115784402871351]
           strictly inside the claimed [63.78311578439, 63.78311578441]
    d = 3, k = 1:
      mass in [473.696493245577258018, 473.696493246579254694]
           strictly inside the claimed [473.69649324, 473.69649325]
    d = 3, k = 2:
      mass in [1533.447095686053660887, 1533.447095808459261795]
           strictly inside the claimed [1533.447095, 1533.447097]
    d = 4, k = 0:
      mass in [408.856886683778257862, 408.856886683822543605]
           strictly inside the claimed [408.8568866837, 408.8568866839]
    d = 4, k = 1:
      mass in [2894.809972238264661233, 2894.809972244602761390]
           strictly inside the claimed [2894.80997223, 2894.80997225]
    d = 4, k = 2:
      mass in [10414.233196565310032199, 10414.233196995708936036]
           strictly inside the claimed [10414.233196, 10414.233198]
    d = 3: mass_1/mass_0 in [7.426675342213559105, 7.426675342229827433], strictly between 7 and 8
           strictly inside the claimed [7.4266753421, 7.4266753423]
    d = 3: mass_2/mass_0 in [24.041583369325355686, 24.041583371246255890], strictly between 24 and 25
           strictly inside the claimed [24.04158336, 24.04158338]
    d = 4: mass_1/mass_0 in [7.080252446565443008, 7.080252446581711916], strictly between 7 and 8
           strictly inside the claimed [7.0802524465, 7.0802524467]
    d = 4: mass_2/mass_0 in [25.471585622621176941, 25.471585623676624327], strictly between 25 and 26
           strictly inside the claimed [25.47158562, 25.47158563]
    ALL STATEMENTS (A), (B), (C), THE INTEGER BOUNDS FOR THE RATIOS AND 10 CLAIMED INTERVALS (mass, ratio)
    ARE VERIFIED (1.0 s, 4 processes)

A referee run (30 December 2026) confirmed the statements (A), (B), (C) and the intervals of the theorem with one more rigorous program (MPFR intervals, a priori boxes by Picard's operator;
`referee/third_d34.py`, `referee/REPORT_d34.md`).

## 6. Printed output

`python3 verify_d34_arb.py`:

    d = 3, k = 0: beta* in (4191723335108106725806636, 4191723335108106725806637) / 10^24;  (A) zeros in (0,16]: 0, u(16) in [5.29476e-8 +/- 3.23e-14], u'(16) in [-5.62569e-8 +/- 4.08e-14]
        (B) zeros in (0,36]: 0, H in [-3.477e-25 +/- 3.66e-29] < 0;  (C) zeros in (0,36]: 1;  mass in [63.78311578440 +/- 2.88e-12]
    d = 3, k = 1: beta* in (11176621485195510470100897, 11176621485195510470100898) / 10^24;  (A) zeros in (0,16]: 1, u(16) in [-7.64997e-7 +/- 3.86e-13], u'(16) in [8.12810e-7 +/- 2.80e-13]
        (B) zeros in (0,36]: 1, H in [-1.551e-27 +/- 4.76e-31] < 0;  (C) zeros in (0,36]: 2;  mass in [473.696493246 +/- 5.80e-10]
    d = 3, k = 2: beta* in (19946350358219118911658482, 19946350358219118911658483) / 10^24;  (A) zeros in (0,16]: 2, u(16) in [8.45527e-6 +/- 6.83e-13], u'(16) in [-8.98372e-6 +/- 3.24e-12]
        (B) zeros in (0,36]: 2, H in [-6.34e-28 +/- 9.40e-31] < 0;  (C) zeros in (0,36]: 3;  mass in [1533.447096 +/- 3.14e-7]
    d = 4, k = 0: beta* in (8671934299986792698110008, 8671934299986792698110009) / 10^24;  (A) zeros in (0,16]: 0, u(16) in [3.15607e-8 +/- 7.79e-15], u'(16) in [-3.45631e-8 +/- 1.96e-14]
        (B) zeros in (0,36]: 0, H in [-4.965e-27 +/- 1.43e-31] < 0;  (C) zeros in (0,36]: 1;  mass in [408.8568866838 +/- 2.26e-11]
    d = 4, k = 1: beta* in (37209564704899528176201827, 37209564704899528176201828) / 10^24;  (A) zeros in (0,16]: 1, u(16) in [-3.77567e-7 +/- 2.34e-13], u'(16) in [4.13485e-7 +/- 1.93e-13]
        (B) zeros in (0,36]: 1, H in [-9.421e-29 +/- 1.71e-33] < 0;  (C) zeros in (0,36]: 2;  mass in [2894.80997224 +/- 4.61e-9]
    d = 4, k = 2: beta* in (96333272419330719120145504, 96333272419330719120145505) / 10^24;  (A) zeros in (0,16]: 2, u(16) in [3.11136e-6 +/- 1.10e-12], u'(16) in [-3.40734e-6 +/- 3.67e-13]
        (B) zeros in (0,36]: 2, H in [-1.816e-29 +/- 2.12e-33] < 0;  (C) zeros in (0,36]: 3;  mass in [10414.233197 +/- 4.35e-7]
    d = 3: ||W_1||^2/||W_0||^2 in [7.4266753422 +/- 2.99e-11]:  strictly between 7 and 8, not an integer
    d = 3: ||W_2||^2/||W_0||^2 in [24.04158337 +/- 1.25e-9]:  strictly between 24 and 25, not an integer
    d = 4: ||W_1||^2/||W_0||^2 in [7.0802524466 +/- 3.46e-11]:  strictly between 7 and 8, not an integer
    d = 4: ||W_2||^2/||W_0||^2 in [25.471585623 +/- 6.77e-10]:  strictly between 25 and 26, not an integer
    ALL CHECKS PASSED  (27.7 s, CPU 27.8 s)

## 7. What is not proved here

* Uniqueness of the solutions with k ≥ 1 zeros; nothing is said about k ≥ 3, about other dimensions, or about non-radial solutions.
* The name Q for W_{d,0} uses Kwong's theorem. Without it the theorem says that ||W_{d,k}||²/||W_{d,0}||² is not an integer, where W_{d,0} is a positive radial solution.
* The theorem depends on the correctness of the program(s) and of the arithmetic below them.
