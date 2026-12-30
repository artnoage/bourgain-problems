*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. It read version 1 of `NOTE-INFINITE-TORUS.md` (sha256 3f0515a0318d73464817b928e2eeeb19e42f5fc66b0bd1f5a908cbe96afa9390); its findings are carried out in version 2. The original of this report has the sha256 cbf4ad4779f1ea1485d10b3f6a8bc1c3dab8ee34947b68be5f78ab2ae7aeabb0; internal file names were removed.*

# Audit of "P206: sign changes of Fourier coefficients and winding numbers" (p206-torus, version 1)

Referee: an AI system. Date: 30 December 2026.

Object: version 1 of the note, 55656 bytes, sha256 `3f0515a0318d73464817b928e2eeeb19e42f5fc66b0bd1f5a908cbe96afa9390` (copied and checked before reading), and the script `check_lemmaC.py` next to it. I read the whole text four times and recomputed every display. I read no report of the author's own readers, no folder of another referee and no other text of the project on this question. The notation is that of the object. "Section 5" means a section of the object, "part 5" a part of this report.

## 1. Verdict

**Whole text: VALID WITH MINOR FIXES.**

Theorem A, Corollary B and Corollary C are proved as stated. I found no gap in any lemma, proposition or theorem, and no constant that is used before it is chosen. The fixes concern four things: the novelty claim for Corollary C; some sentences of prose (Section 8.1 and the remark after Corollary C) that are inexact or stated without proof; the missing bibliography; and two scripts that are cited but not supplied.

| Item | Verdict | Remark |
|---|---|---|
| Lemmas 0.1, 0.2, 0.3 | VALID | |
| 1.1, 1.2 (a)-(d), 1.3, 1.4 | VALID | |
| Lemma 1.1; clusters (P), (C), (T) of 1.5 | VALID | |
| (M1)-(M5), Lemma 2.1, 2.3 | VALID | |
| Proposition 3.1 | VALID | |
| Lemma 4.1, Remark 4.2 | VALID | |
| Proposition 5.1 | VALID | |
| Proposition 6.1 | VALID | say `K >= 8` and `d >= 1` (finding 10) |
| Theorem A, Remark 7.1 | VALID | |
| Corollary B | VALID | |
| Corollary C | VALID | but not new in substance (finding 1) |
| Remark after Corollary C (modulus of continuity) | VALID WITH MINOR FIXES | true, but no proof is given; proof supplied (finding 6) |
| Section 8.1 (prose) | VALID WITH MINOR FIXES | findings 2 to 5; corrected text supplied |
| Lemmas 8.1, 8.2 | VALID | |
| Lemmas 9.1, 9.2 | VALID | |
| Section 10 | VALID WITH MINOR FIXES | findings 1, 7, 8, 9 |

## 2. Findings

### Finding 1 (moderate, concerns only the novelty claim): Corollary C is close to known material and does not need Theorem A

*Place:* Section 10, "What seems to be new. Theorem A, Corollaries B and C and their proofs."

(i) Bourgain and Kozma start from near-solutions with real signs. In the first paragraph of their "Proof of the theorem" they take a trigonometric polynomial `f_1` on T that is uniformly close to a map which turns once around 0 on a short interval `[0,eps]` and is 1 elsewhere. Then they put `g_1 = f_1^(0) + sum_{n != 0} xi_n f_1^(n) e^{int}`, with signs `xi_n = ±1` for which the last sum is at most `C (eps log 1/eps)^{1/2}`. So `g_1^(n) = ± f_1^(n)` for all n, the winding numbers are 1 and 0, and the moduli of `f_1` and `g_1` are as close to 1 as one likes. Corollary C adds only the normalisation `g = conj f`.

(ii) Corollary C has a direct proof on T. It is the part of the proof of Proposition 3.1 that does not involve y:

```text
Direct proof of Corollary C. Let w be as in (M5), t as in the proof of Proposition 3.1, W(x) = w(t(x)), H = W - 1 and
H' = H - int H dx. For signs S(n) = S(-n), n >= 1, let Scal be the multiplier S on the functions with mean 0, and

  P_0 = 1 + H' + Scal conj H'.

Scal commutes with conj and Scal^2 = 1, so conj(H' + Scal conj H') = Scal(H' + Scal conj H'). The constant 1 is real.
So P_0 in V(T), with S(0) = +1. Moreover P_0 - W = -int H dx + Scal conj H', and |int H dx| <= 2 eps_1. By Hoeffding's
inequality and (3.1), as in the proof of Proposition 3.1, there are signs with
sup |Scal conj H'| <= C (eps_1 log(2/eps_1))^{1/2}. So P_0 -> W uniformly as eps_1 -> 0. A Fejer mean of P_0 of high order
is a trigonometric polynomial in V(T) that is as close to P_0 as we like, and its winding number is wind(W) = 1. QED
```

I tested this construction numerically (part 6, test 9).

*Corrected text for Section 10:*

```text
What seems to be new. Theorem A and Corollary B and their proofs. Corollary C is close to known material: Bourgain and
Kozma start their proof with trigonometric polynomials f_1, g_1 on T with g_1^(n) = ± f_1^(n) for all n, winding numbers
1 and 0, and moduli as close to 1 as one likes [BK, Proof of the theorem]. Corollary C has g = conj f in addition. It
also has a direct proof on T, which uses only the first half of the proof of Proposition 3.1.
```

### Finding 2 (minor; repaired): "For the limit f, or for all stages f_j with one fixed sequence M, injectivity fails" (Section 8.1)

This is stated as a fact, but no proof is given. The two bullet points show only that an *argument* for injectivity fails: two characters of the stated form have the same image, but it is not shown that both lie in the spectrum. The claim is true if `r_j -> 0` in 6.6. This may be assumed, because 6.6 only needs `r_j` to be small enough. The following proof is a complete repair.

```text
Lemma. Suppose r_j -> 0 in the construction of Theorem A. Let M = (M_1, M_2, ...) be any sequence of integers. Then
n -> n.M is not injective on spec(f), and for all large i it is not injective on spec(f_i).

Proof. (1) Let q be continuous on T^infinity and let n -> n.M be injective on spec(q). Then

  int_0^1 |q(x + tM)|^2 dt = ||q||_2^2   for EVERY x in T^infinity.

For the Fejer means of q this is Parseval's identity, because the integers n.M, n in spec(q), are distinct. Pass to
the limit. So if q != 0, then every curve {x + tM : t in T} meets the support of q.

(2) Fix j and one amplitude A = A_{beta,iota} != 0 of the step from f_j to f_{j+1}, with carrier k. Write mean(F) for
the average of F over the orbits of H_{j+1}. Let q be the part of f - mean(f) that has frequency k in theta_{j+1} and
frequency 0 in theta_i for all i > j+1. In every later step, B + E has a non-zero frequency in the new variable theta;
the function b is invariant under a group that contains H_{j+1}; and the factor (1 - C_1 delta_i) e^{i A_{i+1} phi_{i+1}}
depends only on the new variables y'. Hence q = c e^{i rho} (A - mean(A)) e(k theta_{j+1}) with a number c > 0 and a real
function rho. A is non-zero on at most four points of an orbit, and the orbits are larger. So A is not invariant, q != 0.

(3) In the first two coordinates (x, y_1) the support of q lies over two discs of radius r_j, with centres z and
z + (0,1/2). If M_1 = M_2 = 0, some curve {x + tM} misses it trivially. Otherwise let g_0 = gcd(M_1, M_2). The character
(M_2 x_1 - M_1 x_2)/g_0 is constant on every curve {x + tM}, and it maps the two discs to two arcs of total length at
most 4 r_j (M_1^2 + M_2^2)^{1/2} / g_0. If this number is < 1, some curve {x + tM} misses the support of q. By (1),
n -> n.M is not injective on spec(q), and spec(q) is a subset of spec(f). The same proof works for f_i, i > j. QED
```

A corrected text for the whole of 8.1 is given after finding 5.

### Finding 3 (minor): the degree in the old variables (Section 8.1)

(i) "So the degree of f_j in every old variable is not bounded as j -> infinity": the degree is infinite already for `j = 1`. An amplitude with the factor `chi_beta^{1/2}` is supported in small balls, so it is not a trigonometric polynomial in any old variable. One can approximate by polynomials inside V', and the correct statement is about these approximations. Also, `r_j -> 0` is a choice that one can make, not a consequence of what is written in 6.6.

(ii) "So injectivity ... needs a bound for the degree in the variable number i which holds for all later stages": such a bound is sufficient (for large ratios `M_{i+1}/M_i`), but it is not shown to be necessary. For the variable `x_1` no construction has such a bound:

```text
Lemma. Let F in V(T^J) be a trigonometric polynomial with | |F|^2 - 1 | <= delta <= 1/2, and let F/|F| be homotopic to
e(n.x) with n_i != 0. Then the degree of F in x_i is at least |n_i| / (3^{1/2} delta).

Proof. Write F = |F| e^{ia}. Then d_i a = Im(conj(F) d_i F)/|F|^2 is continuous and has the integral 2 pi n_i. As
|Fhat(-m)| = |Fhat(m)|, we have int |F|^2 d_i a = 2 pi sum_m m_i |Fhat(m)|^2 = 0. Let R be the degree of F in x_i. By
Bernstein's inequality in L^2,
  2 pi |n_i| = | int (1 - |F|^2) d_i a | <= delta int |d_i F|/|F| <= delta (1-delta)^{-1/2} . 2 pi R (1+delta)^{1/2},
and this is at most 2 pi 3^{1/2} delta R. QED
```

So in any other construction, too, injectivity would have to come from another structure of the spectrum, not from bounded degrees.

### Finding 4 (minor): "The coefficient of F at k is the sum of fhat(n) over all n with n.M = k" (Section 8.1)

The Fourier series of f need not converge absolutely, so for infinite spectrum this sum needs a meaning. The formula is correct if f has finite spectrum. In general it holds for the Fejer means of f, and one passes to the limit. The conclusion drawn from it (injective on `spec(f)` implies `F in V(T)` and `wind(F) = M_1`) is correct: apply the formula to the Fejer means and use Lemma 0.3.

### Finding 5 (minor): "This is how Corollary C is proved for one stage" (Section 8.1)

Corollary C is not proved for a stage `f_j`, which has infinite spectrum. It is proved for a Fejer mean Q of the limit f, with a sequence M that depends on Q.

*Corrected text for Section 8.1 (findings 2 to 5):*

```text
8.1. The substitution. To pass from T^infinity to T one would put F(t) = f(M_1 t, M_2 t, ...) with integers M_i. If f has
finite spectrum, the coefficient of F at k is the sum of fhat(n) over all n with n.M = k; in general this holds for the
Fejer means of f. So if n -> n.M is injective on spec(f), then F in V(T) and wind(F) = M_1 (use Lemma 0.3). In the proof
of Corollary C this is used for a Fejer mean Q of f, with a sequence M that depends on Q. For the limit f, or for all
stages f_j with one fixed sequence M, injectivity fails if the radii r_j of 6.6 tend to 0, which we may assume.
[Insert the Lemma of finding 2 with its proof.]

The reason is that the amplitudes A_{beta,iota} are cut off with functions chi_beta on a fine triangulation of the whole
orbit torus, the old variables included. If for every i the degree in the variable number i had a bound for all later
stages, one could choose the ratios M_{i+1}/M_i once and for all. The construction gives no such bound, and for the
variable x_1 no construction does. [Insert the Lemma of finding 3.]

This is the point where the argument stops. I do not know whether injectivity can be obtained with another choice of the
amplitudes.
```

### Finding 6 (minor; repaired): "In Corollary C the modulus of continuity of P is not bounded as delta -> 0" (remark after Corollary C)

No proof is given, and the end of 8.2 ("This does not exclude a common modulus of continuity") reads like the opposite. Either write "We have no bound for the modulus of continuity of P that is uniform in delta", or add the following proof. It shows that the sentence is true for the polynomials constructed in the proof of Corollary C.

```text
f depends on x_2: for x outside [0,eps_1] we have W_0(x, y+e_1/2) = conj W_0(x,y) = conj w(u(y)), and by Lemma 2.1 there is
y with |Im w(u(y))| >= 0.9. As |f - W_0| <= 1/2 + delta_0, the values of f at two points over (x,y) and (x, y+e_1/2) differ
by at least 1.8 - 1 - 2 delta_0 > 0. By the Lemma of finding 3 the number R in the proof of Corollary C tends to infinity as
delta -> 0. Fix a point p in T^infinity and sigma in (0,1/2] with f(p + sigma e_2) != f(p). For large R there is t such that
(t, 3Rt, (3R)^2 t, ...) is as close to p as we like in any fixed finite number of coordinates. Let k be the integer nearest
to 3R sigma, and h = k/(3R)^2. Passing from t to t+h changes the first coordinate by at most 1/(3R), the second one by
k/(3R) = sigma + O(1/R), and all others by integers. So P(t+h) - P(t) -> f(p + sigma e_2) - f(p) != 0, while h -> 0.
```

### Finding 7 (minor, but necessary): no bibliography

Bourgain and Kozma, "Tao and Zou" and "Eriksson" are named without title, number, version or date. Entries (I read these sources at the places used here):

* J. Bourgain, G. Kozma, One cannot hear the winding number, J. Eur. Math. Soc. 9 (2007), 637-658; I read arXiv:math/0612192v1 (7 December 2006). The question is in the introduction: whether one can strengthen `|f^(n)| = |g^(n)|` to `f^(n) = ± g^(n)`. (Eriksson gives p. 639 of the printed version.)
* H. Tao, W. Zou, Sharp Regularity Thresholds for Determining the Winding Number from Fourier Moduli, arXiv:2612.23661v1, 15 December 2026.
* L. Eriksson, Sparse phase exceptions and the winding number, AIRR.SCIENCE ARR-2026-661T1SYYZ48Q8VYP, version 1, 14 December 2026 (not peer reviewed).

### Finding 8 (minor): scripts, and the numerical observation in Section 9

`sim_step.py` and `sim_exact.py` are cited in Section 10 but were not supplied. The "Numerical observation" of Section 9 cannot be reproduced from the text, because the sine terms and the functions that give the signs are not specified. It is clearly marked as not proved, and it is not used. Supply the scripts or delete the references. `check_lemmaC.py` is supplied. I ran it, and it confirms the error `O(eps^2)` in Lemma 4.1.

### Finding 9 (presentation): relation of Theorem A to P206

The text says that Theorem A implies nothing for T, but it does not state the trivial implication in the other direction. *Add to the Status paragraph:*

```text
A positive answer to P206 would give a positive answer on T^infinity at once (use f(x_1) and g(x_1)). So Theorem A is
weaker than a positive answer to P206.
```

### Finding 10 (trivial points)

* 6.5: Section 5 needs eta and kappa in (0,1/8]. Say "we may take `K(vartheta) >= 8`"; then `kappa <= 1/K` and `eta <= 1/K` suffice.
* Proposition 6.1: "this follows from (c) if C_5 is large" uses `d >= 1`. This is automatic, since (b) fails for `d = 0` when `eta_* < (4 pi)^{-3}`, but it should be said.
* Theorem A: `4 a_0 + C delta_0^{1/4} <= 1/2` is another smallness condition on `a_0` (and then on `delta_0`). List it with the others.
* After Lemma 8.2: "(delta <= 1)" should be "(delta < 1)". For `delta = 1` the polynomial P may have zeros.
* Corollary B has the mean motions omega and -omega in the Status paragraph, and `2 pi omega_1` and `-2 pi omega_1` in the full statement. Say `omega = 2 pi omega_1`.
* Section 9, parenthesis: the sign pattern of the wave is -Lambda (the resonance condition is `S P = -v P`). Say so.
* Notation: in Section 5, `a_1` and `a_2` are functions in Step 1 and sites in Step 2; `chi_0` is a cut-off function in Section 5 and a character in Section 1. Rename.

## 3. Special questions

**(a) Section 0.** Correct. In Lemma 0.3 the signs `S_j(n)` may change for finitely many j before they become constant, and for ever at frequencies with `fhat(n) = 0`. Neither matters. The symmetry of the limit pattern is proved in both cases. The frequency 0 is included.

**(b) Section 1.** `S_alpha` is a real convolution operator on the orbits of H. It maps C(X) to C(X), is an involution, commutes with conjugation and with multiplication by H-invariant functions, and acts on the character (m,nu) as the sign `alpha(nu mod 2)`. For the three cluster patterns it only combines the points of one coset of {0,a+b} or Gamma, so amplitudes supported on a cluster stay supported on it. All formulas of 1.5 hold for arbitrary phases, not only for resonant ones. I checked them in exact arithmetic (test 1).

**(c) The step.**

* *Which defect, which factor.* The quantity is the supremum of `| |f|^2 - 1 |`. It goes from delta to at most delta/2. The proof gives delta/3 if delta is small.
* *How.* There are four operations.
  1. Multiply by `e^{i A phi(y')}`. The modulus does not change, and the phases on the new orbits get the statistics (S1).
  2. Multiply by `1 - C_1 delta`. Now `1 - |f2|^2 = 2 C_1 delta (1 + O(1/C_1))` at every point, so the old error is only a small relative perturbation of a positive deficit.
  3. Add `i b` with b real, orbit-invariant and `|b| <= C delta`. This removes the only linear obstruction, the orbit mean of `(1 - |f|^2) sin 2 Psi` (see 5.1 below).
  4. Fill the deficit with waves on the fresh frequencies `5^j theta`. They are resonant up to O(delta), so their first-order effect is `O(delta Q)`. Their oscillating second-order terms are cancelled by the partners of Lemma 1.1. Their energy is `2 C_1 delta g` up to delta/6. The rest is `O(C_1 (delta Q + Q^3))` with `Q = O((d + log 1/delta)^{3/2} delta^{1/2})`.
* *Cost in the sup norm.* `|f^+ - f e^{i A phi}| <= delta^{1/4}` and `|e^{i A phi} - 1| <= A`. The second term dominates in Theorem A, and it is the reason for `A_j = a_0/j^2`.
* *Exactly in the class?* Yes. Each operation maps V' to V' exactly, by 1.2 (c), (b), (b), and (d) with (a). The frequencies `n_theta = 0, ±k_j, ±r` are pairwise different. No approximation enters the sign relation.
* *New variables.* m + 1 with `m <= C_5 log(1/delta)`: the m variables y' and one theta. So `d_j = O((j + log 1/delta_0)^2)`.

**(d) The start.** `f_0` is exactly in V'(T x T^{m_0}). Its pattern is `(-1)^{nu_1}` for `n_x = 0`, the random sign `S(n_x)` for `n_x != 0`, and -1 for nu even, where all coefficients vanish because the orbit mean is subtracted. With the constants of the text I get `|f_0 - W_0| <= lambda/10`, so the defect is less than lambda. `W_0` is homotopic to e(x) through `w(sigma u(y) + t(x))`. The order of choice is lambda, then `m_0` and `G_0`, then `eps_1`, then the signs; `m_0` does not depend on `eps_1`.

**(e) Convergence.** `|f_{j+1} - f_j| <= 2 A_{j+1} + delta_j^{1/4}` is summable, with sum at most `(pi^2/3) a_0 + C delta_0^{1/4} <= 1/2`. The limit has modulus exactly 1, since `delta_j -> 0`. `|f - W_0| < 1` gives the homotopy class. The hypothesis (H2) loses `C A_{j+2} + C A_{j+2}^{-4} delta_j^{1/4}` at each step, which is summable, so (b) of Proposition 6.1 stays true for all j.

**(f) Corollaries.** *B:* linear independence over Q makes `n -> sum n_i omega_i` injective on Z^(infinity), so the Bohr-Fourier coefficients of F are exactly the numbers `fhat(n)`. A continuous logarithm of `f(x) e(-x_1)` exists because this function is homotopic to 1, and it gives the bounded almost periodic h. *C:* the Fejer multiplier is real and even, so it commutes with S and with conjugation, and Q is exactly in V(T^J). The substitution is injective on the finite spectrum of Q. So P has the same coefficients as Q, each at its own frequency, and is exactly in V(T). For the limit f this fails: the substitution is not injective on spec(f) (finding 2), each Q needs its own R, R must grow at least like 1/delta by the Lemma of finding 3, and the polynomials P have no uniform limit (finding 6).

**(g) Sections 8 and 9.** Lemmas 8.1, 8.2, 9.1 and 9.2 are proved. The numerical observation in Section 9 is marked as such. The sentences in findings 2 to 6 are neither proved nor marked as heuristic. The main one, that injectivity fails for the limit f, is true; the proof is supplied in finding 2.

**(h)** See part 6. **(i)** See part 7.

**Dependence of constants.** Proposition 6.1: vartheta (absolute), then `K(vartheta)`, then `C_1`, then `eta_*`, then `C_5`. Theorem A: `a_0`, then `delta_0`. The constants C in Propositions 3.1 and 5.1 are absolute and do not depend on `C_1`. The index sets (triangulation, lists, number J of waves) depend on everything, but no estimate depends on J. There is no circularity.

## 4. What I recomputed (selection of the numbers that matter)

* *Lemma 2.1.* At most `6 . 2^m` of the `4^m` triples have two equal second components. For all others the three values are, up to signs, independent N(0,1) variables. McDiarmid: `2^{m-1}` variables with differences `6 . 2^{-m}`, sum of squares `18 . 2^{-m}`, exponent `2^m t^2/9`. One-point error 3 eps/8, final error 5 eps/8. Failure probability below 1/4 + 1/2. The good event does not depend on F, so the lemma holds for all F, y and `s_1` with one G.
* *Proposition 3.1.* The sum of `(2 pi n)^{-2}` over `n != 0` is 1/12. Hoeffding gives `4 exp(-t^2/(32 eps_1))`. The test function has Lipschitz constant `C A^{-4}`, normalised C/A. The error is `A^{-3} lambda^2 <= A`.
* *Lemma 4.1.* `int xi at(xi) d xi = (1/2 pi) int a sin 2psi = 0`. The odd part of the sum of the four densities is `at - h` from `m^I` and `h + O(eps^2)` from `m^II`. Supports: `|xi_i| <= 4 + 2 eps`.
* *Proposition 5.1.* (5.2) for all four positions separately; for i = 4 the density is `m_4` convolved with `delta^{-1} tau(./delta)`. Non-distinct quadruples: at most 3N for each position. `T_l >= N/(5L)`; `v_ab = v_ba <= 11.25 L/N`; `|G_c| >= 3N/4 - 1 >= N/2`; Bernstein exponent at least `n_1 c''^2/122` (the text claims only /200); `E Y_a <= 10 n_1`; the union bound over the N sites is below 1.
* *Proposition 6.1.* `|f3|^2 = |f2|^2 + 2b |f2| sin Psi + b^2`, so the orbit mean of `(1-|f3|^2) sin 2Psi` is `-b^2` times the orbit mean of `sin 2Psi`. Right side of (R5): at most `5/(128 C_1) + C K delta <= 1/(16 C_1)`. The error in (6.3) is `2 C_1 delta/(12 C_1) = delta/6`. `|E| <= C Q^2`, including the contributions from the partner points `ph + s_j`. Condition (c) with `C_5` large makes `C_1 Q^3` a small multiple of delta.
* *Theorem A.* `eta_{j+1} = eta_j + C A_{j+2} + C A_{j+2}^{-4} delta_j^{1/4}`. The convolution of `k_{A'}` with `k_A` and (H2) for j are combined in the right order, and `eta_j` enters without a constant factor. This is essential, because a factor larger than 1 would accumulate.
* *Lemma 8.2.* `sup |1 - |P|^2| <= 3 delta`, so the integral of `|theta'|` is at least `2 pi/(3 delta)`.

*Attempts to break the text, all without success:*

* sign patterns that are inconsistent between stages; zero coefficients and n = 0 in Section 0;
* points with `R(p) = 0` but `R(p+s) != 0` in Lemma 1.1;
* sites with infinite cotangent, and coinciding sites in 4-clusters;
* interaction of a partner with other waves at the point `p + s_j`;
* two different lists active at the same point during the gluing;
* targets g that violate (S3): these really cannot be reached (5.1 below and test 8), and the correction `i b` removes this obstruction;
* the C^1 obstruction of Lemma 8.2 on T^J: it forces the degree in `x_1` to grow like `1/delta_j`, and the cut-offs `chi_beta` allow this.

## 5. Second derivations

### 5.1. Resonance, the three clusters and the conservation law

Split `A = A_+ + A_-` with `A_± = (1 ± S_alpha)A/2`. Then

```text
B = A e(k theta) + conj(S_alpha A) e(-k theta) = 2 Re(A_+ e(k theta)) + 2i Im(A_- e(k theta)),
```

which is the decomposition c + i s of Lemma 0.2. So `Re(conj(u) B) = 2 Re[ (A_+ cos Psi - i A_- sin Psi) e(k theta) ]`, and the wave is resonant if and only if `A_+ cos Psi = i A_- sin Psi`. With `Z = conj(u) A` this is equivalent to

```text
A_- = Z cos Psi,   A_+ = i Z sin Psi.
```

Hence:

* (T): `A_- = 1` on the coset, so `Z = 1/cos Psi` and `A_+ = i tan Psi`, which must have mean 0 on the coset: the sum of the tangents is 0.
* (C): `A_+ = -chi_0`, so `Z = i chi_0/sin Psi` and `A_- = i chi_0 cot Psi`, which must be orthogonal to `chi_0`: the sum of the cotangents is 0.
* (P): `A_-` is even and `A_+` is odd under the shift by a+b: `sin(Psi_a + Psi_b) = 0`.

These are the three conditions of 1.5, and `A = u Z` gives the amplitudes and energies of the text. Moreover `A_+` and `A_-` have disjoint spectra on H, so

```text
0 = sum_a A_+(a) conj(A_-(a)) = (i/2) sum_a |A(a)|^2 sin 2Psi_a     for every resonant wave and every pattern alpha.
```

So the energies of resonant waves can only add up to a target g with `sum_a g_a sin 2Psi_a = 0`. This explains why the correction `i b` of 6.3 is necessary, and why (S3) is the right hypothesis.

### 5.2. The partner (Lemma 1.1)

The equation at p and at p+s is a linear system for D = D(p) and D' = D(p+s):

```text
conj(u) D - u D' = -R,     -u' D + conj(u') D' = -R'.
```

Its determinant is `conj(u u') - u u' = -2i sin(Psi + Psi')`. So it has exactly one solution when p and p+s do not form a resonant pair, namely `D = (R conj(u') + u R')/(2i sin(Psi + Psi'))`, as in the text.

### 5.3. The static problem, by duality (the step I consider most critical)

*Claim.* There is an absolute `kappa_0 > 0` such that every bounded measurable function g on R/pi Z with `|g - 1| <= kappa_0` and `int g sin 2psi d psi = 0` is a superposition of energy measures of exactly resonant clusters: pairs, cot-clusters with `|cot| <= 5`, and tan-clusters with `|tan| <= 5`.

This is the continuum form of Proposition 5.1. The proof uses neither Lemma 4.1 nor the weights `v_ab`.

```text
Proof. The energy measures nu = sum E_i delta_{psi_i} of these clusters form a weak-* compact set of positive measures of
mass >= 2, so the cone they generate is weak-* closed. By Hahn-Banach we need: if t is continuous and int t d nu >= 0 for
all these nu, then int g t >= 0. Let t_e and t_o be the even and the odd part of t.

Pairs {psi,-psi} give t_e >= 0. Put xi = cot psi, P(xi) = (1+xi^2) t_e >= 0, O(xi) = (1+xi^2) t_o. The cot-clusters (xi_i)
and (-xi_i) give |sum_i O(xi_i)| <= sum_i P(xi_i) whenever xi_1+...+xi_4 = 0 and |xi_i| <= 5, that is

  | O(x) + O(y) + O(z) - O(x+y+z) | <= P(x) + P(y) + P(z) + P(x+y+z).                                        (*)

Let I_0 be the integral of P over [-5,5]. Let alpha_1, beta_1, r be even smooth probability densities with support in
[-1/2,1/2], p = alpha_1 * beta_1, and O_1 = O * p * r (convolutions).
 - Integrate (*) against p(y) r(z). As O is odd, the integral of |O - O_1| over [-3,3] is at most C I_0.
 - O_1''(x_0) = int int int O(x_0-s-t-v) alpha_1'(s) beta_1'(t) r(v) ds dt dv. As alpha_1' and beta_1' have integral 0, one
   may subtract O(x_0-s) + O(-t) + O(-v) from the first factor. So by (*), |O_1''| <= C I_0 on [-3,3].
 - O_1 is odd, so O_1(xi) = c xi + O(I_0) on [-3,3]. Hence the integral of |O - c xi| over [-3,3] is at most C I_0.

As sin 2psi = 2 xi/(1+xi^2), this says: int |t_o - (c/2) sin 2psi| d psi <= C int t_e, over the set {|cot psi| <= 3}. The
tan-clusters give the same on {|tan psi| <= 3} with a constant c'. The two sets overlap in {1/3 <= |cot psi| <= 3}, so
|c - c'| <= C int t_e. Therefore int |t_o - (c/2) sin 2psi| d psi <= K_0 int t_e over R/pi Z, with an absolute K_0. Finally

  int g t = int g t_e + int (g-1) (t_o - (c/2) sin 2psi) + (c/2) int g sin 2psi
          >= (1 - kappa_0) int t_e - kappa_0 K_0 int t_e >= 0      if kappa_0 (1 + K_0) <= 1.

(In the middle term g may be replaced by g-1, because the bracket is odd.) QED
```

So the static problem is solvable for structural reasons, and the condition `int g sin 2psi = 0` is necessary (5.1) and sufficient near g = 1. What Lemma 4.1 adds is explicit weights with a Lipschitz bound, which are needed to pass to finite orbits through (S1). I checked this passage, (5.2), line by line and numerically (test 4).

## 6. Numerical tests

Floating point, except test 1. This is evidence, not proof. Scripts and outputs are in `checks/infinite-torus-audit`.

| Test | What is tested | Result |
|---|---|---|
| 1. `t1_algebra_exact` | 1.1, (1.1), (1.2), Lemma 1.1, clusters (P), (C), (T), also off resonance; exact Gaussian rationals | all identities exact |
| 2. `t2_gadget` | Lemma 2.1, m = 8, 10, 12, 14, all `s_1`, 30 points y | largest error 0.14, 0.046, 0.037, 0.021 for exponentials; 0.005 down to 0.00035 for hat functions |
| 3. `t3b`, `check_lemmaC` | Lemma 4.1 | error 0.240, 0.094, 0.043 for eps = 0.25, 0.15, 0.10 (order eps^2); e >= 0; support within 9/2 |
| 4. `t4_static52` | (5.2) on an orbit with 4096 sites, the four positions separately | agreement within 6 percent at 11 of 12 test sites; 22 percent at the site with cotangent -3.5, where few sites contribute (sampling error) |
| 5. `t5_exact_resonance` | one step with exactly resonant clusters, 128 sites, 64 waves, 192 correction frequencies | first and second order cancel to 1e-16; remaining defect about 37 delta^{3/2} for delta = 1e-2 to 1e-9; sign relation exact to 3e-16 |
| 6. `t6_onestep_generic`, `t6b_sup`, `t6c_remainder` | **one complete step**, see below | the first-order and second-order cancellations work; the remainder is about 1140 delta^{3/2}, the predicted order |
| 7. `t7`, part E | starting function `f_0` on a discrete group | sign relation exact to 2e-16; random part 0.58, 0.38, 0.19 for `eps_1` = 2^-4, 2^-6, 2^-8. The orbit mean of `W_0` is not small here (0.54), because m_0 = 4 is far too small; so the closeness of `f_0` to `W_0` is not tested |
| 8. `t8_small_checks` | Lemma 8.1 (392 vectors M, brute force), Lemma 8.2 (2551 functions), Lemma 9.2 (20 runs), static cone of 5.3 | no violation; targets orthogonal to sin 2psi are reached for kappa up to 0.9, the target 1 + kappa sin 2psi is not |
| 9. `t7`, part F | direct proof of Corollary C on T (finding 1); random signs, the best of three trials | winding number +1; largest deviation of the modulus from 1: 0.56, 0.29, 0.19, 0.10, 0.056, 0.048 for `eps_1` = 2^-4, 2^-6, ..., 2^-14; sign relation to 1e-16 |
| 10. `t9_injectivity` | Lemma of finding 2: step (1) for random polynomials on T^2, and the geometry of step (3) | mean squares on all translates equal the norm to 3e-15; no deviation in the geometry |

**Test 6 in detail.** The orbit has 2^7 . 2^5 = 4096 sites with the product structure of 6.1, that is `Psi_a = omega(Phi(G_0) + 0.3) + 0.35 tanh G`, and `|f|^2 = 1 + delta zeta` with random zeta in [-1,1]. All steps 6.3 to 6.8 are carried out: `f2`, b, `f3`, g; clusters that are resonant up to 1e-4, found by exhaustive search; waves; partners; `f^+`. One replacement was necessary: 4096 sites are far fewer than `delta^{-20}`, so the weights come from a linear program instead of the explicit weights and the random selection of Proposition 5.1.

Results for two random seeds, with `C_1 = 2` and 300 random theta at each of the 4096 sites (the three middle columns are for seed 1):

| delta | first-order part | Q | distance of f^+ from f1 (allowed: delta^{1/4}) | defect after the step |
|---|---|---|---|---|
| 1e-5 | at most 0.036 delta | 3.6e-2 | 2.6e-2 (5.6e-2) | 0.68 delta; seed 2: 0.53 delta |
| 1e-6 | at most 0.12 delta | 1.1e-2 | 8.6e-3 (3.2e-2) | 0.25 delta; seed 2: 0.17 delta |
| 1e-7 | at most 0.37 delta | 3.6e-3 | 2.7e-3 (1.8e-2) | 0.28 delta; seed 2: 0.20 delta |

The energy equations are solved up to 5e-11, at most 12 clusters meet at a site, and the partners have `|sin(Psi_a + Psi_{a+s})| >= 0.80`. All waves satisfy the sign relation up to 4.4e-16, with sign -1 at the trivial character.

Random theta give only a lower estimate of the supremum. So I also searched for the supremum over *independent* phases of all carriers `e(k_j theta)`, by coordinate ascent at all 4096 sites (seed 1). The largest defects found are 1.16 delta, 0.43 delta, 1.16 delta and 3.6 delta for delta = 1e-6, 1e-7, 1e-8, 1e-9. So on this small orbit the factor 1/2 is confirmed in this strict sense only for delta = 1e-7. The two parts of the defect show why:

| delta | first-order part | remainder (all other terms) |
|---|---|---|
| 1e-6 | at most 0.12 delta | 1.13 delta |
| 1e-7 | at most 0.37 delta | 0.36 delta |
| 1e-8 | at most 1.15 delta | 0.114 delta |
| 1e-9 | at most 3.65 delta | 0.036 delta |

The remainder is 1135 to 1141 times `delta^{3/2}`, which is the order `Q^3` of 6.8. The first-order part is large for small delta only because 4096 sites do not give clusters that are more resonant than 1e-4. In Proposition 6.1 the orbit is so large that the resonance error is at most 13 delta, and then this part is `O(delta Q)`. For exactly resonant clusters it vanishes (test 5). So the test agrees with the estimates of 6.8. It is not a test of the constants.

*Gluing.* Two orbits with phases at distance 3.9e-5 (seed 2: 3.2e-5), each with its own list of 4096 clusters (945 and 858 in common), were joined with the weights (1-v, v), v = 0, 1/4, 1/2, 3/4, 1, for delta = 1e-6. For 100 random theta the defect after the step is between 0.20 delta and 0.31 delta (seed 2: between 0.13 delta and 0.19 delta).

## 7. Novelty (search up to 30 December 2026)

* I made about 50 arXiv API queries (winding number or degree with Fourier coefficients, moduli or signs; infinite torus; almost periodic functions and mean motion; Pauli partners; convex integration; recent papers of the authors involved) and web searches.
* On T with signs at *every* frequency I found nothing beyond the question itself. Eriksson (14 December 2026) writes that this question "remains open". His Theorem 2 has arbitrary signs outside a sparse set and non-real phases on that set.
* Tao and Zou (arXiv:2612.23661v1) have `fhat(n) = ghat(n)` for n outside 6Z; on 6Z only the moduli agree. They make no statement about signs.
* R. L. Frank and P. Ivanisvili (arXiv:2607.25862v1, 28 July 2026) treat summation methods, not signs.
* I found nothing on T^infinity or on almost periodic functions. **Theorem A and Corollary B appear to be new. Corollary C is not new in substance** (finding 1).
* "Nothing found" is not a proof of novelty. I did not have access to MathSciNet or zbMATH.

## 8. What I did not check

* The numerical observation in Section 9 and the scripts `sim_step.py` and `sim_exact.py` (not supplied).
* Textbook theorems (Hoeffding, McDiarmid, Bernstein, Chernoff, Brouwer, Krasnoselskii-Mann, Arzela-Ascoli) were not re-proved. I checked that their hypotheses hold where they are used.
* The explicit size of the constants (as instructed).
