# Radial solutions of -ΔW + W = W³ in R² with 0, 1, 2, 3 zeros: rigorous masses

Computer-assisted proof. Files: `certificate.json` (data), `verify_arb.py` (first program, ball arithmetic),
`verify_int.py` (second program, exact integers, other method), `out_arb.txt`, `out_int.txt` (printed output, copied in
Section 8). 30 December 2026.

## 0. Statement

For β ∈ R let u = u_β be the solution of

    (1)   u'' + u'/r - u + u³ = 0  (r > 0),    u(0) = β,  u'(0) = 0,

and let H = H_β = u'²/2 - u²/2 + u⁴/4. "Zero of u" means a zero r ∈ (0,∞).

**Theorem.** Let β_k^- = m_k/10^50 and β_k^+ = (m_k+1)/10^50 with

    m_0 = 220620086465074607478363406457894019661027452060219     (β_0 = 2.20620086465074607478...)
    m_1 = 333198926658490461678437757786675431799603880206770     (β_1 = 3.33198926658490461678...)
    m_2 = 415009403624616994206414236832183520679637796126080     (β_2 = 4.15009403624616994206...)
    m_3 = 482960282015828974368840362177680934942539248400230     (β_3 = 4.82960282015828974368...)

For each k = 0,1,2,3 there is β_k ∈ (β_k^-, β_k^+) such that W_k(x) = u_{β_k}(|x|), x ∈ R², is a real radial solution of
-ΔW + W = W³ in R², W_k ∈ C^∞, W_k and all its derivatives decay exponentially (so W_k is a Schwartz function), and u_{β_k}
has exactly k zeros. Its mass ||W_k||² = ∫_{R²} W_k² dx = 2π ∫_0^∞ u_{β_k}² r dr satisfies

    11.7008965245596538  <  ||W_0||²  <   11.7008965245596540
    77.172879276825916   <  ||W_1||²  <   77.172879276825917
    195.84609840487103   <  ||W_2||²  <  195.84609840487105
    367.362079107554     <  ||W_3||²  <  367.362079107566

and

     6.5954672032902371  <  ||W_1||²/||W_0||²  <   6.5954672032902372
    16.737700226115059   <  ||W_2||²/||W_0||²  <  16.737700226115061
    31.3960625441374     <  ||W_3||²/||W_0||²  <  31.3960625441386 .

(The ratio intervals are computed from the unrounded enclosures of the masses, see Section 8.)

W_0 is positive. The positive radial solution of -ΔW + W = W³ in H¹(R²) is unique (Kwong 1989, see Section 7), so W_0 = Q is
the ground state. Hence **none of the three numbers ||W_k||²/||Q||², k = 1, 2, 3, is an integer.**

The proof has a mathematical part (Lemmas 1-5) and a finite list of strict inequalities (Section 6), which each of the two
programs verifies with rigorous error bounds. The two programs use different arithmetics and different error estimates:
`verify_arb.py` uses Lemmas 3 and 4, `verify_int.py` uses Lemma 5. Each of them alone proves the theorem.

Not claimed: that β_k is the only value of β for which u_β has exactly k zeros and decays. "k-th excited state" is only a name
for the solution W_k found here.

## 1. The initial value problem

**Lemma 1.** For each β ∈ R there is exactly one u = u_β ∈ C²([0,∞)) which satisfies (1). Moreover:

(a) (β,r) ↦ (u_β(r), u_β'(r)) is continuous on R × [0,∞);
(b) H_β' = -u'²/r ≤ 0 on (0,∞), so H_β is nonincreasing;
(c) if β ≠ 0, then u_β and u_β' have no common zero in [0,∞); hence the zeros of u_β are simple, each compact interval
contains finitely many of them, and H_β > 0 at each of them;
(d) W(x) = u_β(|x|) is a real-analytic solution of -ΔW + W = W³ in R².

*Proof.* Equation (1) is (r u')' = r(u - u³). A function u ∈ C([0,∞)) satisfies

    u(r) = β + ∫_0^r s log(r/s) (u(s) - u(s)³) ds                                                            (2)

if and only if u ∈ C²([0,∞)) and u solves (1). (If (2) holds, then u(0) = β and u'(r) = (1/r)∫_0^r s(u-u³)ds, so |u'(r)| ≤ (r/2) sup_{[0,r]}|u-u³|,
u'(0) = 0, and u'' = u - u³ - u'/r has the limit (β-β³)/2 as r → 0; thus u ∈ C². The converse follows by integrating twice.) Since
∫_0^r s log(r/s) ds = r²/4, for β in a bounded set there is r_* > 0 such that the right side of (2) maps X = {u ∈ C([0,r_*]) : |u - β| ≤ 1} into
{|u - β| ≤ 1/2} and is a contraction with constant 1/2 on X in the maximum norm. So there is exactly one solution in X. Every solution of (2) on [0,r_*]
lies in X: otherwise there is a first ρ < r_* with |u(ρ) - β| = 1, but |u - β| ≤ 1 on [0,ρ] implies |u(ρ) - β| ≤ 1/2. This gives existence, uniqueness and
continuous dependence on β on [0,r_*] (of u - β by the contraction on a set which does not depend on β, of u' by the formula for u').
For r ≥ r_* equation (1) is a regular equation with smooth right side, and the classical theory applies as long as u, u' stay
bounded. Now H' = u'(u'' - u + u³) = -u'²/r, which is (b), and

    H = u'²/2 + (u²-1)²/4 - 1/4 ,

so H ≤ H(0) bounds u and u'. Hence u exists on [0,∞), and (a) holds. (c) If u(ρ) = u'(ρ) = 0 with ρ > 0, then u = 0 on (0,∞) by
uniqueness for the regular equation, so β = 0; and u_β(0) = β ≠ 0. So zeros are simple; they cannot accumulate at a finite point
(an accumulation point would be a common zero of u and u'); at a zero, H = u'²/2 > 0. (d) By Lemma 3 below u is near r = 0 the sum
of a convergent power series in r², so W is real-analytic near 0; for r > 0 the solution of the analytic equation (1) is analytic;
and ΔW = u'' + u'/r. ∎

## 2. Existence of a decaying solution with k zeros and the tail of its mass

**Lemma 2.** Let k ≥ 0 be an integer, 0 < β_- < β_+, B = [β_-, β_+], and 0 < r_1 ≤ r_-, r_1 ≤ r_+. Assume

(A) for every β ∈ B: u_β has exactly k zeros in (0,r_1], 0 < |u_β(r_1)| < 1, and u_β(r_1) u_β'(r_1) < 0;
(B) u_{β_-} has exactly k zeros in (0,r_-], and H_{β_-}(r_-) < 0;
(C) u_{β_+} has at least k+1 zeros in (0,r_+].

Then there is β* ∈ (β_-, β_+) such that u = u_{β*} has exactly k zeros in (0,∞), all of them in (0,r_1), |u| is strictly decreasing
on [r_1,∞), and with κ = (1 - u(r_1)²/2)^{1/2}

    |u(r)| ≤ |u(r_1)| exp(-κ(r - r_1))   for r ≥ r_1,                                                        (3)
    0 < ∫_{r_1}^∞ u² r dr ≤ u(r_1)² ( r_1/(2κ) + 1/(4κ²) ).                                                   (4)

W(x) = u(|x|) is a Schwartz function on R².

*Proof.* By (A) and Lemma 1(a), β ↦ u_β(r_1) is continuous and does not vanish on B, so its sign σ is constant on B. Put w_β = σ u_β.
Then w_β solves the same equation, and for all β ∈ B: 0 < w_β(r_1) < 1, w_β'(r_1) < 0. Let

    T(β) = sup{ R > r_1 : w_β > 0 and w_β' < 0 on [r_1,R] } ∈ (r_1, ∞]

(the set is not empty, by continuity at r_1). If T = T(β) < ∞, then w_β(T) ≥ 0, w_β'(T) ≤ 0, and at least one of the two numbers is 0; by Lemma 1(c) not both. So B is the disjoint
union of

    Z = {β : T(β) < ∞, w_β(T) = 0, w_β'(T) < 0},    N = {β : T(β) < ∞, w_β(T) > 0, w_β'(T) = 0},    D = {β : T(β) = ∞}.

*Step 1: Z is open in B.* Let β_0 ∈ Z, T = T(β_0). There is ε > 0 with w_{β_0}' < 0 on [r_1,T+ε] and w_{β_0}(T+ε) < 0. By Lemma 1(a) (uniform
continuity on compact sets) the same two inequalities hold for β ∈ B near β_0. For such β the first zero of w_β after r_1 lies before
T+ε, and w_β' < 0 up to it. So β ∈ Z.

*Step 2: N is open in B.* Let β_0 ∈ N, T = T(β_0), w = w_{β_0}. Then 0 < w(T) < w(r_1) < 1 and w'(T) = 0, so w''(T) = w(T) - w(T)³ > 0. There is ε > 0
with w > 0 on [r_1,T+ε] and w'(T+ε) > 0. The same holds for β ∈ B near β_0. For such β, w_β' has a first zero in (r_1,T+ε), and w_β > 0 up to it. So
β ∈ N.

*Step 3: if β ∈ N, then u_β has no zero in [r_1,∞).* There is no zero in [r_1,T]. At T: H_β(T) = w(T)²(w(T)² - 2)/4 < 0. As H_β is nonincreasing,
H_β < 0 on [T,∞), while H_β ≥ 0 at a zero.

*Step 4: if β ∈ D, then w = w_β → 0, H_β ≥ 0 on (0,∞).* On [r_1,∞) we have 0 < w ≤ w(r_1) < 1 and w' < 0. So (r w')' = r(w - w³) > 0: the function r w' is
increasing and negative, and has a limit c ≤ 0. If c < 0, then w' ≤ c/r on [r_1,∞) and w → -∞, a contradiction. So

    r w'(r) → 0.                                                                                             (5)

w decreases to a limit l ∈ [0,1). If l > 0, then w - w³ ≥ μ := min{s - s³ : l ≤ s ≤ w(r_1)} > 0 and (r w')' ≥ μ r, which contradicts (5). So l = 0. Hence
w → 0, w' → 0, H_β → 0, and H_β ≥ 0 because it is nonincreasing.

*Step 5: β_+ ∈ Z, β_- ∈ N.* By (A) and (C), u_{β_+} has a zero in (r_1,r_+]. So β_+ ∉ N by Step 3, and β_+ ∉ D because w_β > 0 on [r_1,∞) for β ∈ D. Thus
β_+ ∈ Z. By (A) and (B), u_{β_-} has no zero in (r_1,r_-], and it has none in [r_-,∞) because H_{β_-} ≤ H_{β_-}(r_-) < 0 there. So β_- ∉ Z. By Step 4,
β_- ∉ D. Thus β_- ∈ N.

*Step 6.* B is connected and Z, N are disjoint, open in B and not empty. So D is not empty. Let β* ∈ D; β* ≠ β_±. Then u = u_{β*} has exactly k zeros in
(0,r_1] by (A), none of them at r_1, and none in [r_1,∞). |u| = w is strictly decreasing on [r_1,∞). By Step 4, H ≥ 0, i.e.

    w'² ≥ w² - w⁴/2 = w²(1 - w²/2) ≥ κ² w²   on [r_1,∞),

because w ≤ w(r_1) there. As w' < 0 < w, this is -w'/w ≥ κ, and integration gives (3). By (3) the integral in (4) is at most
u(r_1)² ∫_0^∞ e^{-2κt}(r_1+t) dt = u(r_1)²(r_1/(2κ) + 1/(4κ²)); it is positive because w > 0.

*Step 7: decay of the derivatives.* By (5), -r w'(r) = ∫_r^∞ s(w - w³) ds ≤ ∫_r^∞ s w ds, so by (3) w' = O(e^{-κr}). From u'' = u - u³ - u'/r one gets by
induction that each u^{(n)} is, for r ≥ r_1, a polynomial in u, u', 1/r in which each monomial contains u or u'; so u^{(n)} = O(e^{-κr}). For
|x| ≥ r_1 every partial derivative of W is a finite sum of terms a(x) u^{(n)}(|x|) with bounded a. With Lemma 1(d), W is a Schwartz function. ∎

*Remark.* The assumption 0 < κ is part of (A): |u(r_1)| < 1.

## 3. First step: the power series at r = 0 (used by `verify_arb.py`)

For a sequence (a_n) write b_n = Σ_{i=0}^n a_i a_{n-i} and c_n = Σ_{i=0}^n a_i b_{n-i} (coefficients of the square and of the cube). We use

    #{(i,j) : i+j = n} = n+1,     #{(i,j,l) : i+j+l = n} = (n+1)(n+2)/2,                                      (6)
    Σ_{n>N} x^n = x^{N+1}/(1-x),  Σ_{n>N} n x^n = x^{N+1}((N+1) - N x)/(1-x)²   (0 ≤ x < 1).                  (7)

**Lemma 3.** Let β ∈ R, a_0 = β, a_{n+1} = (a_n - c_n)/(4(n+1)²). Let C ≥ |β| and q ≥ (1+C²)/4. Then |a_n| ≤ C q^n and |b_n| ≤ C²(n+1)q^n for all
n ≥ 0, and u_β(r) = Σ_{n≥0} a_n r^{2n} for 0 ≤ r < q^{-1/2}. For h > 0 with x := q h² < 1 and every N ≥ 0:

    |u_β(h) - Σ_{n≤N} a_n h^{2n}|                       ≤  C Σ_{n>N} x^n,
    |u_β'(h) - Σ_{1≤n≤N} 2n a_n h^{2n-1}|               ≤  (2C/h) Σ_{n>N} n x^n,
    |∫_0^h u_β² r dr - Σ_{n≤N} b_n h^{2n+2}/(2n+2)|      ≤  (C²h²/2) Σ_{n>N} x^n.

If β ≠ 0 and x < 1/2, then u_β has no zero in [0,h].

*Proof.* Induction: |a_0| ≤ C. If |a_i| ≤ C q^i for i ≤ n, then |b_n| ≤ C²(n+1)q^n, |c_n| ≤ C³ q^n (n+1)(n+2)/2 by (6), and

    |a_{n+1}| ≤ C q^n [1/(4(n+1)²) + C²(n+2)/(8(n+1))] ≤ C q^n (1+C²)/4 ≤ C q^{n+1}.

So the series converges for r < q^{-1/2}. For its sum U we have U'' + U'/r = Σ_{n≥1} 4n² a_n r^{2n-2} = Σ_{n≥0} 4(n+1)² a_{n+1} r^{2n} = Σ (a_n - c_n) r^{2n} = U - U³,
U(0) = β, U'(0) = 0, and U = u_β by uniqueness (Lemma 1; the uniqueness argument there is local). The three remainders are sums over n > N of terms
bounded by C x^n, 2n C q^n h^{2n-1} = (2C/h) n x^n and C²(n+1)q^n h^{2n+2}/(2n+2) = (C²h²/2) x^n. For the last claim apply the bounds with C = |β| (the
given q is large enough for it): |u_β(r) - β| ≤ |β| Σ_{n≥1} x^n = |β| x/(1-x) < |β| for 0 ≤ r ≤ h. ∎

## 4. Taylor steps with a majorant (used by `verify_arb.py`)

**Lemma 4.** Let ρ > 0, a_0, a_1 ∈ R, and for n ≥ 0 (with a_{-1} = c_{-1} = 0)

    a_{n+2} = [ a_n - c_n + (a_{n-1} - c_{n-1})/ρ - (n+1)² a_{n+1}/ρ ] / ((n+1)(n+2)).                         (8)

Let C, q > 0 satisfy |a_0| ≤ C, |a_1| ≤ C q and

    ( 1/q² + 1/(ρ q³) ) (1 + C²)/2 + 1/(ρ q) ≤ 1.                                                             (9)

Then |a_n| ≤ C q^n and |b_n| ≤ C²(n+1)q^n for all n ≥ 0, and the solution u of u'' + u'/r - u + u³ = 0 with u(ρ) = a_0, u'(ρ) = a_1 is
u(ρ+t) = Σ_{n≥0} a_n t^n for 0 ≤ t < 1/q. For h > 0 with x := q h < 1, every N ≥ 1 and every t ∈ [0,h]:

    |u(ρ+t) - Σ_{n≤N} a_n t^n|                 ≤  C Σ_{n>N} x^n,
    |u'(ρ+t) - Σ_{1≤n≤N} n a_n t^{n-1}|        ≤  (C/h) Σ_{n>N} n x^n,
    |∫_ρ^{ρ+h} u² r dr - Σ_{n≤N} b_n (ρ h^{n+1}/(n+1) + h^{n+2}/(n+2))|  ≤  C² h (ρ+h) Σ_{n>N} x^n.

*Proof.* Induction. Let n ≥ 0 and |a_i| ≤ C q^i for i ≤ n+1. By (6), |c_n| ≤ C³q^n(n+1)(n+2)/2 and |c_{n-1}| ≤ C³q^{n-1}n(n+1)/2 ≤ C³q^{n-1}(n+1)(n+2)/2. So by (8)

    |a_{n+2}| ≤ (C q^n + C q^{n-1}/ρ)/((n+1)(n+2)) + (C³q^n + C³q^{n-1}/ρ)/2 + (n+1) C q^{n+1}/((n+2)ρ)
             ≤ C q^{n+2} { (1/q² + 1/(ρq³)) (1 + C²)/2 + 1/(ρq) }  ≤  C q^{n+2},

where 1/((n+1)(n+2)) ≤ 1/2 was used. So the power series converges for |t| < 1/q. Comparing coefficients of t^n shows that (8) is
equivalent to (ρ+t)u'' + u' = (ρ+t)(u - u³) for the sum u(ρ+t) of the series: the left side has the coefficient
ρ(n+1)(n+2)a_{n+2} + n(n+1)a_{n+1} + (n+1)a_{n+1}, and n(n+1) + (n+1) = (n+1)². As ρ+t > 0 for t ≥ 0, the sum solves the differential equation on
[ρ,ρ+1/q), and it is the solution with the given data by uniqueness. The remainders for u and u' are bounded by Σ_{n>N} C q^n h^n and
Σ_{n>N} n C q^n h^{n-1}. For the integral: u² = Σ b_n t^n, r = ρ+t, and |b_n| (ρh^{n+1}/(n+1) + h^{n+2}/(n+2)) ≤ C²(n+1)q^n h^{n+1}(ρ+h)/(n+1)
= C² h (ρ+h) x^n. ∎

**Sets of initial data.** If a_0, a_1 are only known to lie in intervals, then C, q are chosen such that the hypotheses hold for all points of the
intervals, and the finite sums are evaluated in interval (ball) arithmetic. By the inclusion property the results contain the values for
all these initial data.

**Counting zeros.** Consider one step [ρ,ρ+h], a set of solutions, and intervals U ∋ u(ρ+t), V ∋ u'(ρ+t), valid for all t ∈ [0,h] and all solutions of
the set. Suppose the signs of u(ρ) and u(ρ+h) are certified (the enclosures do not contain 0). If 0 ∉ U, there is no zero in the step. If 0 ∈ U but 0 ∉ V, then
u is strictly monotone in the step, so it has exactly one zero if the signs of u(ρ), u(ρ+h) differ, and none if they agree. In all other cases the programs
stop with an error. So the count is exact, and it is the same number for all solutions of the set. (`verify_int.py` counts in the same way.)

## 5. A posteriori error bound (used by `verify_int.py`)

Let h > 0, s ≥ 0, ρ = s h, and let u solve (1) on [ρ,ρ+h] (if s = 0: with u'(0) = 0). Put v(τ) = u(h(s+τ)), 0 ≤ τ ≤ 1. Then

    ((s+τ)v')' = h²(s+τ)(v - v³)     (' = d/dτ).                                                              (10)

**Lemma 5.** Let P be a real polynomial, with P'(0) = 0 if s = 0, and let

    R(τ) = (s+τ)P'' + P' - h²(s+τ)(P - P³)

be its defect. Let d ≥ 0 with |R(τ)| ≤ d (s+τ) on [0,1], A ≥ max_{[0,1]}|P|, e_0 ≥ |v(0) - P(0)|, e_1 ≥ |v'(0) - P'(0)| (e_1 = 0 if s = 0). Let η > 0 and
L ≥ h² max(1, 3(A+η)² - 1), and suppose

    L < 2,   e_0 < η,   μ := (e_0 + e_1 + d/2)/(1 - L/2) < η.

Then, with G = L μ + d, for all τ ∈ [0,1]

    |v - P| ≤ μ,   |v' - P'| ≤ e_1 + G,   and at τ = 1:   |v - P| ≤ e_0 + e_1 + G/2,   |v' - P'| ≤ s e_1/(s+1) + G.

*Proof.* Let δ = v - P. Subtracting the definition of R from (10),

    ((s+τ)δ')' = h²(s+τ)[δ - (v³ - P³)] - R,      δ - (v³ - P³) = δ (1 - (v² + vP + P²)).                      (11)

If |δ| ≤ η at a point, then |v|, |P| ≤ A+η there, so 0 ≤ v² + vP + P² ≤ 3(A+η)² and h²|δ - (v³ - P³)| ≤ L|δ|.
Let τ* be the largest number in [0,1] with |δ| ≤ η on [0,τ*] (it exists since |δ(0)| ≤ e_0 < η), and let m* = max_{[0,τ*]}|δ|. Integrating (11), for
0 < τ ≤ τ*

    (s+τ)|δ'(τ)| ≤ s e_1 + ∫_0^τ (s+σ)(L m* + d) dσ ≤ s e_1 + τ(s+τ)(L m* + d),

so |δ'(τ)| ≤ s e_1/(s+τ) + τ(L m* + d) and |δ(τ)| ≤ e_0 + τ e_1 + (τ²/2)(L m* + d). Hence m* ≤ e_0 + e_1 + (L m* + d)/2, that is m* ≤ μ < η. If τ* < 1, then by
continuity |δ| ≤ η on a longer interval, a contradiction. So τ* = 1, m* ≤ μ, and the bounds for δ and δ' just proved give all claims. ∎

**How it is used.** h = 2^{-j}, s is an integer, and P(τ) = 2^{-F} Σ_{n≤K} c_n τ^n with integers c_n (c_n = 0 for n > K). Then R(τ) = 2^{-(3F+2j)} Σ R_n τ^n with integers

    R_n = 2^{2F+2j} [ s(n+1)(n+2)c_{n+2} + (n+1)²c_{n+1} ] - s g_n - g_{n-1},      g_n = 2^{2F}c_n - Σ_{i+l+p=n} c_i c_l c_p,   g_{-1} = 0,   0 ≤ n ≤ 3K+1,

computed exactly. If s ≥ 1, then |R(τ)|/(s+τ) ≤ 2^{-(3F+2j)} Σ|R_n|/s. If s = 0, then R_0 = 2^{2F+2j} c_1 = 0 and |R(τ)|/τ ≤ 2^{-(3F+2j)} Σ|R_n|. This is d. A is
2^{-F} Σ|c_n|. The next step starts at τ = 1 with P(1), P'(1), which are exact sums of integers; if h is doubled (only when the new s is an integer), P' and e_1
are multiplied by 2. The integral over the step is

    ∫_ρ^{ρ+h} u² r dr = h² ∫_0^1 v²(s+τ)dτ,    ∫_0^1 P²(s+τ)dτ = 2^{-2F} Σ_n p_n (s/(n+1) + 1/(n+2)),   p_n = Σ_{i+l=n} c_i c_l,

and |∫_0^1 (v² - P²)(s+τ)dτ| ≤ (2A μ + μ²)(s+1). On the whole step |v| ≥ 2^{-F}(|c_0| - Σ_{n≥1}|c_n|) - μ and |v'| ≥ 2^{-F}(|c_1| - Σ_{n≥2} n|c_n|) - (e_1+G), which is
used for counting zeros as in Section 4. The interval of initial values β is contained in |v(0) - P(0)| ≤ e_0 of the first step, s = 0. The integers c_n are rounded
Taylor coefficients, but the proof does not use this.

## 6. What the programs check

For each k the data are m_k, r_1 = 24, r_- = r_+ = 72 (`certificate.json`). Each program verifies, with β_± = β_k^±:

| check | `verify_arb.py` | `verify_int.py` |
|---|---|---|
| (A) one integration on (0,24] with the initial datum β = the whole interval [β_-,β_+]: exactly k zeros, 0 < \|u(24)\| < 1, u(24)u'(24) < 0 | yes | yes |
| (B) integration on (0,72] with β = β_-: exactly k zeros, H(72) < 0 | yes | yes |
| (C) integration on (0,72] with β = β_+: at least k+1 zeros | yes | yes |
| enclosure of ∫_0^{24} u² r dr for all β ∈ [β_-,β_+] | yes | yes |

By Lemma 2 there is β_k ∈ (β_-,β_+) with the properties in the theorem, and

    ||W_k||² ∈ 2π ( ∫_0^{24} u² r dr + [0, tail] ),     tail = u(24)²(r_1/(2κ) + 1/(4κ²)),  κ² = 1 - u(24)²/2,

where for all quantities the enclosures of (A) are used (`verify_int.py` uses the larger value U²(r_1/2 + 1/4)/(1 - U²/2), U ≥ |u(24)|, which is correct since
κ² ≤ κ ≤ 1). Finally the programs divide the enclosures, check n < ||W_k||²/||W_0||² < n+1 with an integer n, and check that the
enclosures of the masses and of the ratios lie strictly inside the intervals of the theorem, which are also stored in `certificate.json`.

Parameters. `verify_arb.py`: 400 bits; N = 100; first step h = 1/8 (Lemma 3; the program checks x < 1/2); then in each step q is the first number 1, 9/8, (9/8)², ...
for which (9) holds with C = max(|a_0|, |a_1|/q) (upper bounds over the balls), and h is the largest of 1/8, 1/16, ... with q h ≤ 1/8 (the last step is shortened to end at 24 or 72). The proof does not depend on
how q and h are chosen: (9) and x < 1 are checked by the program with balls. `verify_int.py`: F = 320, K = 80, h = 1/16 on (0,1], h = 1/8 afterwards, η = 2^{-20}.
r and h are dyadic rationals and are represented exactly in both programs.

How the numbers β_k were found (not part of the proof): secant method for u'(R) + u(R)K_1(R)/K_0(R) = 0, R = 42.

All checks are `assert` statements; the programs refuse to run with `python3 -O`.

Trust. `verify_arb.py`: Python 3.12, python-flint 0.9.0, FLINT/Arb 3.6.0. `verify_int.py`: only the integer arithmetic of Python. Negative test: if one of the numbers
m_k is replaced by m_k ± 1, both programs stop with a failed assertion ((B) or (C) fails; `scratch/neg.py`, `scratch/out_neg.txt`).

An independent referee run (30 December 2026) confirmed the four statements (A), (B), (C) and the intervals of the theorem with a third rigorous program (MPFR intervals with directed
rounding, unknowns u and r u', a priori boxes by Picard's operator; `referee/third_picard.py`, `referee/REPORT.md`).

## 7. The ground state

W_0 = u_{β_0}(|x|) has no zero and u_{β_0}(0) > 0, so W_0 > 0; it is radial, in H¹(R²), and solves -ΔW + W = W³. By the uniqueness theorem for positive radial
solutions, W_0 = Q. Reference: M. K. Kwong, Uniqueness of positive solutions of Δu - u + u^p = 0 in R^n, Arch. Rational Mech. Anal. 105 (1989), 243-266
(all n ≥ 1 and all subcritical p > 1). We did not have access to the paper; we read the statement in T. Cazenave, An overview of the nonlinear Schrödinger
equation (23 September 2021), Section 5, p. 11: "Radially symmetric, positive solutions of (5.2) are unique, see [76, 84]. In fact, any positive solution of (5.2) is
radially symmetric about some point of R^N, see [44]", where (5.2) is -Δφ + ωφ = η|φ|^α φ, [76] is Kwong's paper and [84] is K. McLeod, Trans. Amer. Math. Soc. 339 (1993),
495-505; and in F. Merle, P. Raphaël, J. Szeftel, arXiv:1010.5168, Section 1.1: "let now Q be the unique H¹ nonzero positive radial solution to ΔQ - Q + Q³ = 0".
Uniqueness is used only for the name Q: without it the theorem says that ||W_k||²/||W_0||² is not an integer, where W_0 is a positive radial solution.

## 8. Printed output

`python3 verify_arb.py` (CPU time 25 s):

    k = 0:  beta* in (220620086465074607478363406457894019661027452060219, 220620086465074607478363406457894019661027452060220) / 10^50
      (A) zeros in (0,24]: 0;  u(24) in [2.6972026e-11 +/- 4.97e-19],  u'(24) in [-2.7528320e-11 +/- 3.35e-19]
      (B) beta_-: zeros in (0,72]: 0;  H(72) in [-2.6361e-45 +/- 1.20e-50] < 0
      (C) beta_+: zeros in (0,72]: 1
      mass ||W_0||^2 in [11.7008965245596538786 +/- 5.52e-20]
    k = 1:  beta* in (333198926658490461678437757786675431799603880206770, 333198926658490461678437757786675431799603880206771) / 10^50
      (A) zeros in (0,24]: 1;  u(24) in [-6.3786336e-10 +/- 2.77e-18],  u'(24) in [6.5101917e-10 +/- 3.63e-18]
      (B) beta_-: zeros in (0,72]: 1;  H(72) in [-2.4932e-46 +/- 2.89e-51] < 0
      (C) beta_+: zeros in (0,72]: 2
      mass ||W_1||^2 in [77.1728792768259164 +/- 2.98e-17]
    k = 2:  beta* in (415009403624616994206414236832183520679637796126080, 415009403624616994206414236832183520679637796126081) / 10^50
      (A) zeros in (0,24]: 2;  u(24) in [1.4802892e-8 +/- 1.81e-16],  u'(24) in [-1.5108199e-8 +/- 1.55e-16]
      (B) beta_-: zeros in (0,72]: 2;  H(72) in [-3.9335e-49 +/- 1.18e-54] < 0
      (C) beta_+: zeros in (0,72]: 3
      mass ||W_2||^2 in [195.84609840487104 +/- 8.72e-15]
    k = 3:  beta* in (482960282015828974368840362177680934942539248400230, 482960282015828974368840362177680934942539248400231) / 10^50
      (A) zeros in (0,24]: 3;  u(24) in [-3.4306145e-7 +/- 1.52e-15],  u'(24) in [3.5013703e-7 +/- 1.92e-15]
      (B) beta_-: zeros in (0,72]: 3;  H(72) in [-4.0041e-52 +/- 1.15e-57] < 0
      (C) beta_+: zeros in (0,72]: 4
      mass ||W_3||^2 in [367.36207910756 +/- 5.09e-12]
    ||W_1||^2/||W_0||^2 in [6.59546720329023718 +/- 1.50e-18]:  strictly between 6 and 7, not an integer
    ||W_2||^2/||W_0||^2 in [16.737700226115060 +/- 8.31e-16]:  strictly between 16 and 17, not an integer
    ||W_3||^2/||W_0||^2 in [31.396062544138 +/- 5.93e-13]:  strictly between 31 and 32, not an integer
    ALL CHECKS PASSED  (24.8 s, CPU 24.8 s)

`python3 verify_int.py` (CPU time 23 s):

    k = 0: zeros (A) 0, (B) 0 with H < 0, (C) 1;  mass in [11.7008965245596538785991, 11.7008965245596538786552]
    k = 1: zeros (A) 1, (B) 1 with H < 0, (C) 2;  mass in [77.1728792768259163702802, 77.1728792768259164015967]
    k = 2: zeros (A) 2, (B) 2 with H < 0, (C) 3;  mass in [195.8460984048710312832024, 195.8460984048710481490865]
    k = 3: zeros (A) 3, (B) 3 with H < 0, (C) 4;  mass in [367.3620791075549128328839, 367.3620791075639714060963]
    ratio 1/0 in [6.59546720329023717878, 6.59546720329023718150]:  strictly between 6 and 7, not an integer
    ratio 2/0 in [16.73770022611505938926, 16.73770022611506083077]:  strictly between 16 and 17, not an integer
    ratio 3/0 in [31.39606254413740721458, 31.39606254413818139245]:  strictly between 31 and 32, not an integer
    ALL CHECKS PASSED  (22.9 s, CPU 22.9 s)

In the first output [x +/- e] is a ball which contains the exact value. The intervals in the theorem contain the enclosures of both programs.

## 9. What is not proved here

* Uniqueness of the solutions with k ≥ 1 zeros. If there were another decaying solution with exactly one zero, nothing is said about its mass.
* Nothing is said about k ≥ 4 or about non-radial solutions.
* The theorem depends on the correctness of the programs and of the arithmetic below them. This is why there are two programs with different arithmetic and different
  error estimates.
