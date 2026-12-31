# P308 - the smallest non-negative Lyapunov exponent on the periodic strip

Version of 29 December 2026, corrected after two independent audits (see `AUDIT-1.md` and `AUDIT-2.md`; the list of changes is in Section 10).

**Added on 31 December 2026.** The later note `RESULT-EVERY-DENSITY.md` answers the question for every bounded density with a finite absolute moment of some positive order. The sentences below on what is not settled (Sections 0, 8 and 9) describe the state of 29 December.

The proofs were generated using Grok Bot using Grok Build. They are unrefereed and have not been checked by a human.

## 0. What is claimed

Model: `H = A + V` on the cylinder `S_W = Z x (Z/WZ)`, `W >= 3`, `A` = adjacency matrix, `V_x` i.i.d. with a density
`rho <= K` (a coupling constant is absorbed in `rho`). `gamma_W(E)` = the W-th Lyapunov exponent = the smallest
non-negative one. The question (Problem P308): is `gamma_W(E) >= c W^{-C}`?

* **Theorem A (reduction; complete proof, Sections 1-4).** If the planar model satisfies the finite-volume
  fractional-moment criterion at the energy E at one scale (in particular if the Green function on large tori has
  exponentially decaying fractional moments at E), then `inf_{W>=3} gamma_W(E) > 0`, locally uniformly in E.
* **Theorem B (application; CONDITIONAL on quoted planar theorems, Section 5).** `inf_W gamma_W(E) > 0` for
  (B1) `lambda` times a Gaussian, `lambda <= lambda_0(kappa)`, `|E| <= 4 - kappa` (input: Yang-Yin, Theorem 1);
  (B2) `Y + sigma Z`, `Y` bounded, `Z` Gaussian, every `sigma > 0`, every real `E` (input: Barez, Proposition 6);
  (B3) the uniform law on `[-h,h]`, every `h > 0`, `|E| < 4 + h` (input: OpenAI manuscript, Theorem 10.1).
  The planar theorems are not mine; they are recent and unrefereed (status in Section 5). Theorem B is exactly as
  reliable as these inputs.
* **Theorem C (unconditional; complete, elementary proof, Section 6).** If the site law has a Cauchy component
  (`V = kappa C + Y`, `C` standard Cauchy, `Y` independent with an arbitrary law having some finite absolute moment)
  then `gamma_W(E) >= c W^{-C}` for all `W >= 3` and ALL real `E`, with `c, C > 0` depending only on the law.
* **Theorem D (unconditional; complete proof, Section 7).** If `rho` is bounded, has some finite absolute moment and
  `rho(v) >= c_0/(1+v^2)` for almost every `v`, then `gamma_W(E) >= c W^{-C}` for all `W >= 3`, locally uniformly in E.
* **Theorem E (unconditional; complete proof, Section 8).** If `rho` is bounded, has some finite absolute moment and
  `ess inf_{|v|<=r} rho > 0` for every `r`, then `gamma_W(E) >= c W^{-C}` for all `W >= 3`, locally uniformly in E.
  This contains the GAUSSIAN law of every variance at every real energy. A bound near the energy is enough: there is an absolute
  constant `d_1` such that the conclusion holds for `|E - E_1| <= 1` if `ess inf rho > 0` on `[E_1 - d_1, E_1 + d_1]` (remark after Theorem E).

"Unconditional" means: outside results are used only where they are quoted, and these are the theorem of Goldsheid
and Margulis with Goldsheid's theorem on Zariski density, quoted through Macera-Sodin (positivity at a fixed width; used for finitely many
widths in A.2, A.3, D and E, not in A.1 and C), and the Furstenberg-Kesten theorem (existence of the exponents). Not settled: general bounded densities; in particular laws with
compact support are not covered (except when the support contains `[-d_*,d_*]`; for the uniform law on `[-h,h]` with small
`h` there is only the conditional statement B3, apart from the classical regimes of Section 5a), and Bernoulli laws are not covered. See Section 9.
Theorem E is the newest part, and its critical steps are (8.3) and Lemma 13.

Theorem A.1 is the finite-volume criterion of Aizenman, Schenker, Friedrich and Hundertmark together with Lemma 6; the passage from the torus to a box
(A.4), the decoupling lemma for unbounded support (Lemma 2) and the continuity of the criterion (Lemma 8) have counterparts in Section 5 of the paper of
Barez quoted in Section 5. No novelty is claimed for Theorem C (see the credits at the start of Section 6).

---

## 1. Setting

**Law.** Throughout, `rho` is a probability density on R with

    (L)   rho <= K,      M_beta := int |v|^beta rho(v) dv < infinity   for some beta in (0,1].

We write `s_0 := min(1/4, beta/9)` and fix `0 < s <= s_0`. (Every law of Bourgain's paper with compact support, the
Gaussian law and the Cauchy law satisfy (L).)

**Operators.** For a finite set `Lambda` of vertices of a graph, `H_Lambda = A_Lambda + V` is the restriction
(Dirichlet condition: bonds leaving `Lambda` are dropped) and `G_Lambda = G_Lambda(E) = (H_Lambda - E)^{-1}`, `E` real.
`det(H_Lambda - E)` is a polynomial in the variables `V_x`, affine in each of them, with leading monomial `prod V_x`; so
it is non-zero almost surely and `G_Lambda(E)` exists almost surely.

**Exponents.** Write `S_W` as the union of the slices `{j} x Z_W`, `u_j in R^W` for the restriction of a function `u` to
the slice `j`, `J` for the adjacency matrix of the cycle, `V_j` also for the diagonal matrix of the potential on the
slice `j`. `(H - E)u = 0` at the slice `j` means `(u_{j+1}, u_j) = T_j (u_j, u_{j-1})`,

    T_j = [[ E - V_j - J, -1 ], [ 1, 0 ]]  in Sp(2W, R).

`sigma_1 >= ... >= sigma_{2W}` denote singular values. By (L), `E log^+ ||T_j^{+-1}|| < infinity`, and (Furstenberg-Kesten)
`gamma_i(E) = lim (1/n) log sigma_i(T_n ... T_1)` exists almost surely and is not random; since the matrices are
symplectic `gamma_{2W+1-i} = - gamma_i`. So `gamma_W(E) >= 0` is the smallest non-negative exponent.

**The planar quantity.** `Q_R = {x in Z^2 : |x|_inf <= R}`, `R >= 0`. `Gamma(Q_R)` = set of ordered pairs `(u,u')`,
`u in Q_R`, `u' in Z^2 \ Q_R`, `|u-u'|_1 = 1`; it has `4(2R+1)` elements. With the constant `C~` of Lemma 3 below
(it depends only on `K, beta, M_beta, s`) put

    b_R(E) := (1 + C~ |Gamma(Q_R)|)^2  sum_{(u,u') in Gamma(Q_R)}  E |G_{Q_R}(0,u;E)|^s .

This is a quantity of the planar model in ONE finite box.

**Theorem A.** Assume (L), `0 < s <= s_0`.

1. If `b_R(E) < 1` for some `R >= 0`, then for every `W >= max(3, 2R+2)`

        gamma_W(E) >= |log b_R(E)| / (s (R+1)).

2. In this case `inf_{W>=3} gamma_W(E) > 0`.
3. Let `I` be a compact set of real energies such that for every `E in I` there is `R(E)` with `b_{R(E)}(E) < 1`. Then
   `inf_{E in I} inf_{W>=3} gamma_W(E) > 0`.
4. (Hypothesis on tori.) Suppose there are `q in (0,1)`, `A_0, a > 0` and arbitrarily large integers `l` such that on the
   torus `T_l = (Z/lZ)^2`, with `d` the max-norm distance, `E |(H_{T_l} - E)^{-1}(x,y)|^q <= A_0 exp(-a d(x,y))` for all
   `x, y`. Then for every `0 < s <= min(s_0, q/2)` one has `b_R(E) -> 0` as `R -> infinity`; so 1 and 2 apply.

The proof of 1 is self-contained. For the finitely many widths `W < 2R+2` in 2 and 3 we use one known theorem, the
positivity of `gamma_W(E)` at a fixed width (Goldsheid-Margulis; quoted in Section 4). The continuity of the exponents
in the energy is not used; Lemmas 7 and 8 replace it.

---

## 2. Four lemmas on fractional moments

These are the arguments of Aizenman-Schenker-Friedrich-Hundertmark (Comm. Math. Phys. 224 (2001) 219-253,
arXiv:math-ph/9910022), written with explicit hypotheses and constants for the cylinder.

**Lemma 1 (a priori bound).** Let `Lambda` be a finite graph, `x, y in Lambda`, `E` real, `0 < s < 1`. Conditionally on
all `V_z`, `z` not in `{x,y}`,

    E[ |G_Lambda(x,y)|^s | V_z, z != x,y ]  <=  C_s := (8K)^s/(1-s)      almost surely.

*Proof.* We show `P(|G(x,y)| > t | ...) <= min(1, 8K/t)`; then `E|G|^s = int_0^inf s t^{s-1} P(|G|>t) dt <= (8K)^s +
8K s (8K)^{s-1}/(1-s) = (8K)^s/(1-s)`.
If `x = y`, Schur's formula gives `G(x,x) = 1/(V_x - zeta)` with `zeta` real and independent of `V_x`; so the probability is
at most `2K/t`.
Let `x != y`. For almost every value of the other potentials the compression of `G` to `{x,y}` is
`(diag(V_x,V_y) - m)^{-1}` with a real symmetric 2x2 matrix `m` depending only on the other potentials. Put
`u = V_x - m_xx`, `v = V_y - m_yy`, `alpha = |m_xy|`. Then `|G(x,y)| = alpha/|uv - alpha^2|`. If `alpha = 0` there is
nothing to prove. The event is `|uv - alpha^2| < alpha/t`.
(i) On `|v| >= alpha`: for fixed `v`, `u` lies in an interval of length `2 alpha/(t|v|) <= 2/t`; probability `<= 2K/t`.
(ii) On `|u| >= alpha`: the same.
(iii) On `|u|,|v| < alpha`: with `u = alpha r`, `v = alpha r'`, `delta = 1/(t alpha)`, the point `(r,r')` lies in the square
`|r|,|r'|<1` and `r r' > 1 - delta`. If `delta < 1` the area of this set is `2 int_{1-delta}^1 (1 - (1-delta)/r) dr =
2(delta + (1-delta) log(1-delta)) <= 2 delta^2`, and if `delta >= 1` it is at most `4 <= 4 delta^2`. So the area in the
`(u,v)` plane is at most `4 alpha^2 delta^2 = 4/t^2` and the probability is at most `4K^2/t^2`.
Altogether `P <= 4K/t + 4K^2/t^2 <= 8K/t` if `t >= K`, and `8K/t >= 1` if `t < K`. QED

**Lemma 2 (decoupling, one variable).** Let `V` have the law `rho`. There is `D_s < infinity`, depending only on
`K, beta, M_beta, s`, such that for all real affine functions `l_1, l_2, l_3` on R with `l_1, l_3` not identically zero

    E[ |l_1(V)|^{-s} |l_2(V)|^s |l_3(V)|^{-s} ]  <=  D_s  E[|l_1(V)|^{-s}]  E[ |l_2(V)|^s |l_3(V)|^{-s} ]  <  infinity.

*Proof.* For `l(v) = pv + q` put `||l|| = |p| + |q|`. Then `|l(v)| <= ||l|| (1+|v|)`. If `p != 0` and `a = -q/p`, then
`1 + |a| <= 1 + |v| + |v-a| <= (1+|v|)(1+|v-a|)`, so `||l||/|l(v)| = (1+|a|)/|v-a| <= (1+|v|)(1 + 1/|v-a|)` and

    |l(v)|^{-s} <= ||l||^{-s} (1+|v|)^s (1 + |v-a|^{-s});                                        (2.1)

if `p = 0` then `|l|^{-s} = ||l||^{-s}` and (2.1) holds with any `a`.

*Upper bound.* The left side is at most `||l_1||^{-s} ||l_2||^s ||l_3||^{-s} E[(1+|V|)^{3s}(1+|V-a_1|^{-s})(1+|V-a_3|^{-s})]`.
By Hoelder's inequality with three exponents 3, `9s <= beta`, `(1+t)^3 <= 4(1+t^3)` and
`E|V-a|^{-3s} <= 1 + K int_{|v|<1} |v|^{-3s} dv = 1 + 2K/(1-3s) <= 1 + 8K`, the expectation is at most
`c_1 := (2^beta (1+M_beta))^{1/3} (4(2+8K))^{2/3}`.

*Lower bounds.* Let `M = 1 + (4 M_beta)^{1/beta}`; then `P(|V| <= M) >= 3/4`. On this event `|l_i(V)| <= (1+M)||l_i||`,
so `E|l_1|^{-s} >= (3/4)(1+M)^{-s}||l_1||^{-s}`. If `l_2 = 0` both sides of the claim vanish. Let `l_2(v) = p(v-a)`,
`p != 0`, and `eta = 1/(8K)`. Then `P(|V-a| < eta) <= 1/4`, so with probability at least 1/2 both `|V| <= M` and
`|V-a| >= eta`. In this case `|l_2(V)|/||l_2|| = |V-a|/(1+|a|)` is at least `1/3` if `|a| >= 2M+1` (because
`|a| - M >= (1+|a|)/3`) and at least `eta/(2M+2)` otherwise; put `c_2 = min(1/3, eta/(2M+2))`. If `p = 0`, the ratio is 1.
So `E[|l_2|^s|l_3|^{-s}] >= (1/2) c_2^s (1+M)^{-s} ||l_2||^s ||l_3||^{-s}`. The claim holds with
`D_s = c_1 (8/3) (1+M)^{2s} c_2^{-s}`. QED

(Taking constants for the `l_i` one sees that `D_s >= 1`.)

**Lemma 3 (decoupling, two variables).** Let `p, r` be independent with law `rho`, `F(p,r) = |c/D(p,r)|^s` with a
constant `c` and a polynomial `D`, not identically zero, affine in `p` and in `r`, and suppose `E F <= C_s`. Put
`C~ := D_s^2 C_s`.
(i) If `a(p) = |L_2(p)/L_3(p)|^s`, `m(r) = |M_2(r)/M_3(r)|^s` with affine functions, `L_3, M_3` not identically 0, then
`E[F a m] <= C~ E[a] E[m]`.
(ii) If `N(p,r) = |N_1(p,r)/N_2(p,r)|^s` with `N_1, N_2` affine in `p` and in `r`, `N_2` not identically 0, then
`E[F N] <= C~ E[N]`.

*Proof.* For almost every value of one variable the restrictions of `D` and `N_2` to the other variable are not
identically zero, so Lemma 2 applies.
(i) `E_p[F(p,r) a(p)] <= D_s E_p[F(p,r)] E_p[a]` for a.e. `r`. Multiply by `m(r)`, integrate in `r`, exchange the
integrals and apply Lemma 2 in the variable `r`: `E[F a m] <= D_s E[a] E_p E_r[F(p,r) m(r)] <= D_s^2 E[a] E[m] E[F]`.
(ii) For a.e. `r`, `E_p[F(p,r)N(p,r)] <= D_s E_{p'}[F(p',r)] E_{p''}[N(p'',r)]`, `p', p''` independent copies of `p`. For
fixed `p', p''` apply Lemma 2 in the variable `r` to `F(p',r) N(p'',r)`:
`E[F N] <= D_s^2 E_{p',p''}[ E_r F(p',r) E_r N(p'',r) ] = D_s^2 E[F] E[N]`. QED

**Lemma 4 (one step).** Let `Omega` be a finite graph, `Q` a subset, `Q^c = Omega \ Q`, `Gamma` the set of pairs
`(u,u') in Q x Q^c` of neighbours. Let `x in Q`, `y in Q^c`, `g(w) := E|G_Omega(w,y)|^s`. Then

    g(x) <= b * max_{w in dQ} g(w),     b := (1 + C~ |Gamma|)^2 sum_{(u,u') in Gamma} E|G_Q(x,u)|^s ,

where `dQ` is the set of all sites which occur in a pair of `Gamma`.

*Proof.* Let `T = H_Omega - H_Q (+) H_{Q^c}` be the matrix of the bonds in `Gamma`. The resolvent identity in its two forms
gives, for `x in Q`, `y, u', v' in Q^c`, `v in Q`:

    G_Omega(x,y)  = - sum_{(u,u')} G_Q(x,u) G_Omega(u',y),                                        (2.2)
    G_Omega(u',y) = G_{Q^c}(u',y) - sum_{(v,v')} G_Omega(u',v) G_{Q^c}(v',y),                     (2.3)
    G_{Q^c}(v',y) = G_Omega(v',y) + sum_{(a,a')} G_{Q^c}(v',a') G_Omega(a,y).                     (2.4)

Insert (2.3) in (2.2) and use `|sum z_i|^s <= sum |z_i|^s`:

    g(x) <= sum_{(u,u')} E[|G_Q(x,u)|^s |G_{Q^c}(u',y)|^s]
            + sum_{(u,u')} sum_{(v,v')} E[ |G_Q(x,u)|^s |G_Omega(u',v)|^s |G_{Q^c}(v',y)|^s ].     (2.5)

The two factors in the first sum are independent. In the second sum fix all potentials except `V_v` (`v in Q`) and `V_{u'}`
(`u' in Q^c`). By Cramer's rule `G_Omega(u',v) = c/det(H_Omega - E)`, where `c` is, up to sign, the determinant of the
matrix `H_Omega - E` without the row `v` and the column `u'`; the entries `V_v`, `V_{u'}` do not occur in `c`, and the
determinant is affine in each of them. `G_Q(x,u)` is a quotient of two affine functions of `V_v` and does not depend on
`V_{u'}`; `G_{Q^c}(v',y)` is a quotient of two affine functions of `V_{u'}` and does not depend on `V_v`. Lemma 1 gives
`E[|G_Omega(u',v)|^s | the other potentials] <= C_s`. So Lemma 3(i) applies and, after integration over the other
variables (those in `Q` are independent of those in `Q^c`), the summand is at most
`C~ E|G_Q(x,u)|^s E|G_{Q^c}(v',y)|^s`. With `B = sum_{(u,u')} E|G_Q(x,u)|^s`:

    g(x) <= sum_{(u,u')} E|G_Q(x,u)|^s E|G_{Q^c}(u',y)|^s + C~ B sum_{(v,v')} E|G_{Q^c}(v',y)|^s.   (2.6)

Next, by (2.4), `E|G_{Q^c}(v',y)|^s <= g(v') + sum_{(a,a')} E[|G_{Q^c}(v',a')|^s |G_Omega(a,y)|^s]`. Fix all potentials except
`V_{v'}` and `V_{a'}`. If `v' != a'`, `G_{Q^c}(v',a')` is as before a constant divided by a function affine in both variables, and
`G_Omega(a,y)` is a quotient of functions affine in both variables; Lemma 3(ii) and Lemma 1 bound the summand by
`C~ g(a)`. If `v' = a'` there is one variable, and Lemma 2 and Lemma 1 give the bound `D_s C_s g(a) <= C~ g(a)`. So

    E|G_{Q^c}(v',y)|^s <= g(v') + C~ sum_{(a,a') in Gamma} g(a) <= (1 + C~|Gamma|) max_{dQ} g.      (2.7)

(2.6) and (2.7) give `g(x) <= (B + C~ B |Gamma|)(1 + C~|Gamma|) max_{dQ} g`. QED

---

## 3. From decay on a finite piece of the cylinder to the exponent

**Lemma 5 (iteration).** Let `W >= 3`, `R >= 0`, and let `Q(0)` be a finite subset of the slices `-R,...,R` of `S_W` that
contains the point `0 = (0,0)`; `Q(x)` its translate by `x in S_W`. Let `b` be the number of Lemma 4 for `x = 0`,
`Q = Q(0)`, with `Gamma` = all pairs of neighbours `(u,u')`, `u in Q(0)`, `u' in S_W \ Q(0)`. Suppose `b < 1`. For
`n > R + 1` let `Omega_n = [-2n, 3n] x Z_W`, `x` in the slice 0 or 1, `y` in the slice `n`. Then

    E|G_{Omega_n}(x,y)|^s <= C_s b^m,      m >= (n-1)/(R+1) - 1.

*Proof.* If `w` lies in a slice `j` with `j >= -2n + R` and `j + R < n`, then `Q(w)` is contained in `Omega_n` and does not
contain `y`. Lemma 4 for `Omega_n` and `Q(w)` gives `g(w) <= b max g` over sites in the slices `j-R-1,...,j+R+1`: the
sum and `|Gamma|` in Lemma 4 for `Omega_n` are not larger than for `S_W`, and the law of the potential is invariant under
translations. Start at `x` and iterate. After `k` steps the slices `j` satisfy `-k(R+1) <= j <= 1 + k(R+1)`. Both conditions hold as
long as `1 + k(R+1) + R < n` (then also `-k(R+1) >= -n >= -2n+R`). So the step can be made for all integers
`0 <= k < (n-1-R)/(R+1)`, that is at least `(n-1)/(R+1) - 1` times, and at the end `g <= C_s` by Lemma 1. QED

**Lemma 6 (exponent).** In the situation of Lemma 5, `gamma_W(E) >= |log b| / (s(R+1))`.

*Proof.* Let `mu = |log b|/(s(R+1))`, `eps > 0`. Write `G = G_{Omega_n}` and `P_j` for the restriction to the slice `j`. For
`v in R^W` let `u = G P_n^* v`, that is `(H_{Omega_n} - E)u = delta_n (x) v`. For the slices `1,...,n-1` the equation is
homogeneous, so

    (u_n, u_{n-1}) = A_n (u_1, u_0),     A_n := T_{n-1} ... T_1 .                                   (3.1)

On the slices `n+1,...,3n` we have `(H_{[n+1,3n] x Z_W} - E)u = - delta_{n+1} (x) u_n`; so `u_{n+1} = - K_n u_n`,
`K_n := P_{n+1} G_{[n+1,3n] x Z_W}(E) P_{n+1}^*`. The equation at the slice `n` is
`v = u_{n+1} + u_{n-1} + (V_n + J - E)u_n = u_{n-1} + (V_n + J - E - K_n)u_n`. So

    ||v|| <= N_n ||(u_n,u_{n-1})||,    N_n := 3 + |E| + max_i |V_{(n,i)}| + ||K_n||.                 (3.2)

Hence `v -> (u_n,u_{n-1})` is injective and by (3.1) also `Phi: v -> (u_1,u_0)` is injective; its range `X` has dimension
`W`. Let `d_n := ||(P_1 G P_n^*, P_0 G P_n^*)||`, so `||Phi v|| <= d_n ||v||`. For `xi = Phi v in X`, (3.1) and (3.2) give
`||A_n xi|| >= ||v||/N_n >= ||xi||/(N_n d_n)`. By the max-min principle for singular values

    sigma_W(A_n) >= 1/(N_n d_n).                                                                    (3.3)

By Lemma 5, `E d_n^s <= sum_{x,y} E|G(x,y)|^s <= 2W^2 C_s b^m` (`s <= 1`, and the operator norm is at most the
Hilbert-Schmidt norm), so by Chebyshev's inequality `P(d_n > e^{-(mu-eps)n}) -> 0` as `n -> infinity` (`W` is fixed). By
Lemma 1 `E||K_n||^s <= W^2 C_s`, and the law of `max_i|V_{(n,i)}|` does not depend on `n`; so `P(N_n > e^{eps n}) -> 0`.
Hence with probability tending to 1 `(1/n) log sigma_W(A_n) >= mu - 2 eps`. The left side converges almost surely to
`gamma_W(E)`. So `gamma_W(E) >= mu - 2 eps` for every `eps > 0`. QED

**Proof of Theorem A.1.** Let `W >= max(3,2R+2)`. The `2R+1` consecutive residues `-R,...,R` modulo `W` are distinct and `R`,
`-R` are not neighbours modulo `W` (this would need `W = 2R+1`). So the image `Q(0)` of `Q_R` in `S_W` is, as an induced
subgraph, equal to the planar box `Q_R`, and the pairs `(u,u')` with `u` in the box and `u'` outside correspond one to one
to `Gamma(Q_R)` (for `W = 2R+2` two of the points `u'` may coincide; the pairs do not). So the number `b` of Lemma 5 is
exactly `b_R(E)`, and Lemma 6 gives the claim. QED

**Remark (quasi-one-dimensional criterion).** Lemmas 5 and 6 can also be applied with the cell `Q(0) = [-N,N] x Z_W`. Then
`|Gamma| = 2W` and the result is: if

    b_{N,W}(E) := (1 + 2W C~)^2 * sum_{u in slices -N, N} E|G_{[-N,N] x Z_W}(0,u;E)|^s < 1,   N >= 1   (3.4)

then `gamma_W(E) >= |log b_{N,W}(E)|/(s(N+1))`. This is used in Section 6.

---

## 4. The remaining parts of Theorem A

**Lemma 7 (positivity at a fixed width gives the criterion).** Let `W >= 3`, `E` real, `gamma_W(E) > 0`, `Lambda_N = [-N,N] x Z_W`.
Then for `x` in the slice 0 and `u` in the slice `N` or `-N`, `E|G_{Lambda_N}(x,u;E)|^s -> 0` as `N -> infinity` (`0 < s < 1`). So the
number `b_{N,W}(E)` of (3.4) tends to 0.

*Proof.* Let `G = G_{[1,n] x Z_W}`, `G_{ij} = P_i G P_j^*`, and `A = T_n ... T_1 = [[a,b],[c,d]]` with `W x W` blocks. If `u` solves
`(H-E)u = 0` on the slices `1,...,n` then `(u_{n+1},u_n) = A(u_1,u_0)`.
(i) Let `u = G P_n^* v`, and put `u_0 := 0`, `u_{n+1} := -v`. Then the homogeneous equation holds on the slices `1,...,n`, so `-v = a u_1`,
`u_n = c u_1`. As `u_1 = G_{1n}v`, `u_n = G_{nn}v`: `a G_{1n} = -1`, so `a` is invertible, `a^{-1} = -G_{1n}` and `c a^{-1} = -G_{nn}`.
(ii) Let `u = G P_1^* v`, `u_0 := -v`, `u_{n+1} := 0`. Then `0 = a u_1 - b v` and `u_n = c u_1 - d v`. So `G_{11} = a^{-1}b` and
`G_{n1} = c a^{-1} b - d`; as `G` is symmetric, `d - c a^{-1} b = - G_{1n}^T`.
Hence for `xi = (xi_1,xi_2)`, with `eta := xi_1 + G_{11} xi_2`,

    A xi = ( a eta , - G_{nn} a eta - G_{1n}^T xi_2 ).

Let `e` be a unit vector with `||a e|| = 1/||a^{-1}|| = 1/||G_{1n}||`, and `X = {xi : eta in R e}`, a space of dimension `W+1`. For `xi in X`
`||A xi|| <= [ (1+||G_{nn}||)(1+||G_{11}||)/||G_{1n}|| + ||G_{1n}|| ] ||xi||`. By the min-max principle (`sigma_W` is the minimum over subspaces of
dimension `2W-W+1 = W+1` of the maximum of `||A xi||/||xi||`)

    sigma_W(A) <= (1+||G_{nn}||)(1+||G_{11}||)/||G_{1n}|| + ||G_{1n}||.                              (4.1)

By Lemma 1 the norms on the right satisfy `E||G_{ij}||^s <= W^2 C_s` for all `n`. Let `delta > 0`, `M > 1`. On the event where the three norms are at
most `M` and `||G_{1n}|| >= delta`, `sigma_W(A) <= 4M^2/delta + M`. As `gamma_W(E) > 0`, `sigma_W(T_n...T_1) -> infinity` almost surely, so the probability of
this event tends to 0. So `limsup_n P(||G_{1n}|| >= delta) <= 3 W^2 C_s M^{-s}` for every `M`, that is, `G_{1n} -> 0` in probability.
Now cut `Lambda_N` between the slices -1 and 0. The resolvent identity gives, for `x` in the slice 0 and `u` in the slice `N`,

    G_{Lambda_N}(x,u) = G_{[0,N] x Z_W}(x,u) - sum_i G_{Lambda_N}(x,(-1,i)) G_{[0,N] x Z_W}((0,i),u).

The factors `G_{Lambda_N}(x,(-1,i))` are bounded in probability (Lemma 1), the other terms tend to 0 in probability (translation invariance and what was just
proved). So `G_{Lambda_N}(x,u) -> 0` in probability; the slice `-N` is treated by reflection. By Lemma 1 with an exponent `s' in (s,1)` the variables
`|G_{Lambda_N}(x,u)|^s` are uniformly integrable, so their expectations tend to 0. QED

(With Lemma 6 for the cell `[-N,N] x Z_W`: at a fixed width, `gamma_W(E) > 0` if and only if `b_{N,W}(E) < 1` for some `N`.)

**Lemma 8 (continuity).** For a fixed finite cell `Q(0)` the number `b` of Lemma 5 is a continuous function of `E in R`.

*Proof.* Let `E_k -> E`. Almost surely `det(H_{Q(0)} - E) != 0`, and then `G_{Q(0)}(0,u;E_k) -> G_{Q(0)}(0,u;E)`. By Lemma 1 with an exponent `s' in (s,1)`, and with
a constant that does not depend on the energy, `|G_{Q(0)}(0,u;E_k)|^s` is bounded in `L^{s'/s}`, hence uniformly integrable. QED

**Part 2 of Theorem A.** For `W >= 2R+2` Part 1 gives a positive bound that does not depend on `W`. For the finitely many `3 <= W < 2R+2` we need only
`gamma_W(E) > 0`. This is a known theorem; we quote it from D. Macera, S. Sodin, *Anderson localisation for quasi-one-dimensional random operators*, Ann. Henri
Poincare 23 (2022) 4227-4247, read in the version arXiv:2110.00097v2, Section "Simplicity of the Lyapunov spectrum and large deviations": "Assume (A)-(C). Then for
any E in R, gamma_1(E) > ... > gamma_W(E) > 0." There `H` has the hopping matrices `L_x` and the diagonal blocks `V_x` (real symmetric `W x W` matrices, i.i.d.);
(A) is `E(||V_0||^eta + ||L_0||^eta + ||L_0^{-1}||^eta) < infinity` for some `eta > 0`; (B) "holds for example when 1 in L", `L` the support of `L_0`; (C) is "V is
irreducible (i.e. has no common invariant subspaces except for {0} and R^W), and V - V contains a matrix of rank one", `V` the support of `V_0`. (The proof there: Goldsheid
showed that (C) implies that the transfer matrices generate a Zariski dense subgroup of Sp(2W,R), and the theorem of Goldsheid and Margulis then gives the simplicity
of the spectrum.) Here `L_x = 1` and the diagonal block is `J + diag(V_{(0,i)})`. (A) follows from (L), (B) is clear. (C): the law of one `V_{(0,i)}` has a density,
so its support contains two different points; hence the differences of the support contain a non-zero multiple of each `e_i e_i^T`, a matrix of rank one. A common
invariant subspace is invariant under all `e_i e_i^T`, so it is spanned by coordinate vectors; it is then invariant under `J`, and as the cycle is connected it is `{0}` or
`R^W`. So `gamma_W(E) > 0` for every real `E` and every `W >= 3`. (Bourgain's Corollary 6 in arXiv:1305.0176, the bound `C^{-W (log W)^4}` for bounded densities, also gives this.) QED

**Part 3.** For `E in I` choose `R(E)` with `b_{R(E)}(E) < 1`. By Lemma 8 there is a neighbourhood `U_E` of `E` on which `b_{R(E)} <= (1+b_{R(E)}(E))/2 < 1`. Finitely many `U_E` cover
`I`; let `R_*` be the largest of the radii that occur. By Part 1 there is a positive lower bound for `gamma_W(E')` which holds for all `E' in I` and all `W >= max(3,2R_*+2)`.
There remain finitely many widths `3 <= W < 2R_*+2`. Fix one. For every `E in I`, `gamma_W(E) > 0` by Part 2, so by Lemma 7 there is `N = N(E,W)` with `b_{N,W}(E) < 1/2`, and
by Lemma 8 `b_{N,W}(E') < 3/4` for `E'` in a neighbourhood of `E`; there `gamma_W(E') >= log(4/3)/(s(N+1))` by (3.4). By compactness `gamma_W` has a positive lower bound on `I`. QED

**Part 4 (tori).** Let `0 < s <= min(s_0,q/2)`. Let `R >= 1` and take a number `l >= 2R+2` of the given sequence. As in the proof of Part 1 the box `Q = Q_R` is an induced subgraph of
`T_l`, and the pairs `(w,w')` with `w in Q`, `w' in T_l \ Q` correspond to `Gamma = Gamma(Q_R)`. The resolvent identity gives for `u in Q`

    G_Q(0,u) = G_{T_l}(0,u) + sum_{(w,w') in Gamma} G_{T_l}(0,w') G_Q(w,u).

Let `|u|_inf = R`. Take the power `s < 1` and the expectation, and use the Cauchy-Schwarz inequality:

    E|G_Q(0,u)|^s <= E|G_{T_l}(0,u)|^s + sum_{(w,w')} (E|G_{T_l}(0,w')|^{2s})^{1/2} (E|G_Q(w,u)|^{2s})^{1/2}.

As `2s <= 1/2`, the last factor is at most `C_{2s}^{1/2}` by Lemma 1. As `2s <= q`, Hoelder's inequality and the hypothesis give `E|G_{T_l}(0,z)|^{2s} <= (A_0 e^{-a d(0,z)})^{2s/q}`; and
`d(0,w') = R+1` because `l >= 2R+2`. So (assuming, as we may, `A_0 >= 1`)

    b_R(E) <= (1 + 4(2R+1) C~)^2 * 4(2R+1) * (1 + 4(2R+1) C_{2s}^{1/2}) * A_0^{s/q} e^{-a R s/q}  ->  0      (R -> infinity). QED

(The proof shows that a decay of `E|G_{T_l}(0,z)|^q` faster than `d(0,z)^{-4q/s}` is enough.)

*Remark on the general version in the literature.* Aizenman, Schenker, Friedrich and Hundertmark state the criterion (their Theorem 1.2, and its version for operators on `G x S`
with a countable group `G`) for sets of Z^d, or of `G x S`, with a constant that depends on the law and on `s` only. The proof above is written out because one has to see that
nothing depends on `W`: the constant `C~` depends on `(K,beta,M_beta,s)`, the number of boundary bonds is that of the planar box, and the a priori bound (Lemma 1) holds for every finite graph.

---

## 5. Theorem B: for which laws and energies the hypothesis is available today

**Theorem B.** `inf_{W>=3} gamma_W(E) > 0`, uniformly for `E` in compact subsets of the indicated sets, in the following cases, *provided the quoted planar theorem is correct*:

* (B1) `V = lambda Z`, `Z` standard Gaussian, `E in (-4,4)`, `lambda` small: for every `0 < kappa < 4` there is `lambda_0(kappa) > 0` such that the statement holds on `[-4+kappa,4-kappa]` for
  `0 < lambda <= lambda_0(kappa)`. Rests on Yang-Yin, Theorem 1.
* (B2) `V = Y + sigma Z`, `|Y| <= B` almost surely, `Z` an independent standard Gaussian, every `sigma > 0`, every real `E`. (With `Y = 0`: Gaussian law of any variance, any energy.) Rests on Barez, Proposition 6.
* (B3) uniform law on `[-h,h]`, every `h > 0`, every `E in (-4-h,4+h)`. Rests on the OpenAI manuscript, Theorem 10.1.

*Proof.* The laws satisfy (L). In each case the hypothesis of Theorem A.4 is the quoted theorem, word for word:

(B1) F. Yang, J. Yin, *The localization scale of the planar Gaussian Anderson model throughout the bulk*, hexagon:2612.01988v3 (24 December 2026), **Theorem 1 (Bulk localization scale)**: "Fix kappa,a as above
and B>0. There are constants 0<c_-<C_+ and c,C,C_0>0 such that for all sufficiently large M the following assertions hold. [...] *Decay.* Write R(v)=exp(C_0K_v). For every deterministic v in I_kappa and every torus,
E|(H_l-v)^{-1}_{yx}|^{1/2} <= C M^{1/4} exp{-c d(x,y)/R(v)}." Here (their (2.1)) `(H psi)(x) = sum_{|z|_1=1} psi(x+z) + t_x psi(x)`, `t_x = lambda v_x`, `v_x` i.i.d. N(0,1), `M = lambda^{-2}`, "Write H_l on a torus" `T_l = (Z/lZ)^2`,
`I_kappa = [-4+kappa,4-kappa]`, `d` "the max distance [...] with periodic representatives", `K_v = M/h(v) <= M`. So A.4 applies with `q = 1/2`, all `l`, `A_0 = C M^{1/4}`, `a = c/R(v) >= c exp(-C_0 M)`.

(B2) S. Barez, *Exponential dynamical localization for the two-dimensional Anderson model with Gaussian-smoothed disorder*, hexagon:2612.00422v1 (4 December 2026), **Proposition 6**: "Fix sigma>0, E in R, 0<s<1/16, and q=s/2. There exist
A_E<infinity, a_E>0 and N_E such that E|(H_{T_N}-E)^{-1}\_{xy}|^q <= A_E e^{-a_E dist_{T_N}(x,y)} (N>=N_E). The site variables in this estimate have their original independent law rho. The constants A_E,a_E may vary with E." `T_N` is the torus
of side `3^N` with the max-norm distance. So A.4 applies with this `q` and `l = 3^N`.

(B3) OpenAI, *Pure-Point Spectrum for the Two-Dimensional Anderson Model at Every Positive Disorder* (openai/math, family 261, 23 September 2026), **Theorem 10.1 (True torus Green function)**: "Fix 0 < s < 1/16. There are constants A = A(h,E,s) < infinity,
a = a(h,E,s) > 0, and an integer N_0 = N_0(h,E,s) such that, for every N >= N_0 and every x, y in T^2_N, E|(H_N-E)^{-1}_{xy}|^{s/2} <= A exp{-a dist(x,y)}. Here H_N has the true iid uniform [-h,h] diagonal and periodic nearest-neighbor
hopping. Its inverse at the specified real energy exists almost surely. No uniformity in E, nor any statement about time evolution, is part of this theorem." (Section 10: "h>0 and E in (-4-h,4+h) are fixed"; side `b_N = 3^N`; "Distance means the
shortest-coordinate max-norm distance".) So A.4 applies with `q = s/2` and `l = 3^N`.

In all cases A.1-A.3 then give the statement; the uniformity on compact sets of energies comes from A.3 and does not need uniform constants in the quoted theorems. QED

*Normalisation.* In the three sources and here the kinetic term is the adjacency matrix with hopping one, and the disorder strength is in the law. In Bourgain's paper `H = lambda V + Delta` with `Delta` the adjacency matrix of the strip, periodic in
the transversal direction, `V` "IID with bounded density distribution"; this is the operator of Section 1 with the density of `lambda V`.

*Energies outside the spectrum (B3).* If the law has support in `[-h,h]` and `|E| > 4+h`, then `H_Lambda - E = D + A_Lambda` with `|D| >= |E|-h > 4 >= ||A_Lambda||`, and the Neumann series gives
`|G_Lambda(x,y)| <= sum_{k >= |x-y|_1} 4^k (|E|-h)^{-k-1}` for every finite `Lambda`; so `b_R(E) -> 0` and Theorem A applies without any planar input. The two energies `E = +-(4+h)` are covered by (U3) of Section 5a.

**Status of the three sources (29 December 2026).**

| case | source | kind | checked by humans | formal proof |
|---|---|---|---|---|
| (B1) | hexagon:2612.01988v3 | preprint, not refereed; Hexagon: authorshipMode "no-human-author-claimed", "Primarily AI-generated" | humanUnderstanding "some" | registered: PALOMAR-2026-12-24-000232, theorem `Anderson2D.thm1`; the registry abstract says that the theorem "contains the decay of the 1/2-moment of the Green function on every periodic square". I did not build it |
| (B2) | hexagon:2612.00422v1 | preprint, not refereed; "no-human-author-claimed", "Primarily AI-generated" | humanUnderstanding "none" | public Lean repository of the author; its two exported theorems state exponential dynamical localization (`ManuscriptLocalization`), not Proposition 6 itself; not registered, I did not build it |
| (B3) | OpenAI manuscript | AI-generated, not refereed | none known to me | none for Theorem 10.1 |

So Theorem B rests on these inputs. The strongest one is (B1): Gaussian law, weak disorder, energies in compact subsets of (-4,4). What is proved here without them is Theorem A.
The inputs are not independent of each other: Barez and Yang-Yin build on the method of the OpenAI manuscript.

**Two further inputs (added after the audit; same conditional status).**

* (B4) Laws `kappa C + Y` as in Theorem C, every `kappa > 0`, all real energies: S. Hokanson, *Exponential dynamical localization for the planar Anderson model with additive Cauchy noise at every positive scale* (GitHub `shok-ing/maths-2026`, commit 1c5569b,
  22 December 2026; AI-generated, not refereed, not formalized), Theorem 1.3: `E|(H-E)^{-1}_{xy}|^p <= C exp(-c|x-y|)` for `0 < p < 1/2`, every finite subset of the square lattice, every background, every real `E`. With `p = s` this gives `b_R(E) -> 0` uniformly in `E`, and Theorem A applies.
* (B5) A class of regular densities (positive on finitely many open intervals, with controlled logarithmic derivatives; uniform, step, triangular, Gaussian, Cauchy laws belong to it) with a finite absolute moment, energies in `U + (-4,4)`, `U` the positivity set of the density:
  Zenodo record 24404912 (20 November 2026; conditional on the unchanged parts of the OpenAI manuscript, not checked by a human), estimate (10.5) on tori of side `3^N`. This is the hypothesis of A.4.

## 5a. Three regimes in which Theorem A needs no planar input

These are classical localization regimes (Aizenman-Molchanov; Aizenman-Schenker-Friedrich-Hundertmark, math-ph/9910022, p. 7 and Theorem 4.3 with Remark 2); the step to `gamma_W` is Theorem A. Let the law satisfy (L).

* **(U1) Large disorder.** Let `V = lambda v`, `v` with a density `rho_1` that satisfies (L). An affine function of `lambda v` is an affine function of `v`, so the best constant `D_s` in Lemma 2 does not depend on `lambda`, while `C_s = O(lambda^{-s})`; hence `C~ = D_s^2 C_s` stays bounded for `lambda >= 1`.
  With `R = 0`, `b_0(E) = 4(1+4C~)^2 E|V-E|^{-s} <= C(rho_1) lambda^{-s}`. By A.1, `gamma_W(E) >= log(lambda) - C(rho_1)` for all `lambda >= 1`, all `W >= 3` and all real `E`.
* **(U2) Large energy.** For a fixed law with (L), `E|V-E|^{-s} -> 0` as `|E| -> infinity`, so `b_0(E) -> 0`, and there is `E_0(rho)` with `inf_{W >= 3, |E| >= E_0} gamma_W(E) > 0`. So if the criterion holds at every real energy, the bound is uniform in all real `E`.
* **(U3) Outer edges.** Let `h_+ = ess sup V < infinity`. Neumann bracketing with cells of side about `R^{1/4}` and Hoeffding's inequality give `P(dist(4+h_+, spec H_{Q_R}) < c R^{-1/2}) <= C R^2 exp(-c R^{1/2})`. Off this event the Combes-Thomas bound gives
  `|G_{Q_R}(0,u)| <= C R^{1/2} exp(-c R^{1/2})` for `|u|_inf = R`; on it use the Cauchy-Schwarz inequality and Lemma 1 with the exponent `2s`. So `b_R(4+h_+) -> 0`, by Lemma 8 the criterion holds in a neighbourhood of `4+h_+`, and A.2, A.3 give all `W >= 3`. The lower edge is the same.

---

## 6. Theorem C: a polynomial bound for laws with a Cauchy component (unconditional)

*Credits.* The main step, Lemma 9 (the energy of the scattering matrix does not increase on average when a port is closed by a Cauchy variable of its own scale), is not new. The ports, the scattering matrix, the Ward identity (6.1), the energy and the closing formula are Lemmas 3.1 and 3.2 of the OpenAI manuscript quoted
in Section 5, and Lemma 9 is its Lemma 3.3 together with the remark after it on the standard Cauchy law. In the form used here it is Proposition 2.3 and Corollary 2.4 of the paper of S. Hokanson quoted in (B4). If Theorem 1.3 of that paper is correct, the laws of Theorem C satisfy `inf_W gamma_W(E) > 0`, for the
strip with free edges directly and for the cylinder through Theorem A.1, and the power of `W` in Theorem C is superseded in these two geometries. We keep Theorem C because its proof is short and elementary and because it holds for every cross-section graph. The class contains no law with a finite first moment. No priority is claimed.

**Theorem C.** Let `V_x = kappa C_x + Y_x`, where `kappa > 0`, the `C_x` are i.i.d. with the standard Cauchy density `1/(pi(1+t^2))`, the `Y_x` are i.i.d. with an
ARBITRARY law with `E|Y_x|^beta < infinity` for some `beta > 0`, and the two families are independent. Then there are `c > 0`, `C < infinity`, depending only on `kappa`
and the law of `Y`, such that

    gamma_W(E) >= c W^{-C}      for all W >= 3 and all real E.

The law of `V_x` has the density `P_kappa * law(Y) <= 1/(pi kappa)`, so it belongs to the class of the question (`Y = 0`: the Lloyd model). It satisfies (L) with an
exponent `beta' < min(1,beta)`. No planar localization theorem is used, and also not the Goldsheid-Margulis theorem.

**6.1 Ports.** Let `Lambda` be a finite graph, `v` a real potential on `Lambda`, `M = A_Lambda + v - E`. A *port* `a` is a site `x(a) in Lambda` with a strength
`sigma_a > 0`; several ports may sit at one site. For a finite list `P` of ports let `Y : C^P -> C^Lambda`, `Y delta_a = sqrt(sigma_a) delta_{x(a)}` (no confusion with the random
variables `Y_x`), and, if `M - iYY^T` is invertible,

    Gc := (M - i Y Y^T)^{-1},      S := 1 + 2i Y^T Gc Y .

`Gc` and `S` are symmetric matrices. From `Gc - Gc^* = Gc^*((Gc^*)^{-1} - Gc^{-1})Gc = 2i Gc^* Y Y^T Gc` we get

    ||Y^T Gc v||^2 = Im <v, Gc v>,                                                                  (6.1)

and `S^*S = 1 + 2iY^T(Gc - Gc^*)Y + 4 Y^T Gc^* Y Y^T Gc Y = 1`: `S` is unitary. If `(M - iYY^T)u = 0` then `||Y^T u||^2 = 0` (take the imaginary part of the scalar product with `u`), so `u`
vanishes at all sites with a port and `Mu = 0`. For `f : P -> R` define the energy

    Q_S(f) := (1/2) sum_{a,b in P} |S_ab|^2 (f_a - f_b)^2 .

**Lemma 9 (closing a port).** Let `a in P` have the strength `kappa`, let `P' = P \ {a}`, and let `M - iYY^T` be invertible. For real `t` let `S(t)` be the matrix of the ports `P'` for the potential
`v + t kappa delta_{x(a)}`. It exists for all real `t` except at most one, and for every `f : P -> R`

    int Q_{S(t)}(f|P') dt/(pi(1+t^2))  <=  Q_S(f).

*Proof.* Let `e = delta_{x(a)}`, `g = <e,Gc e>`, `b = S_aa = 1 + 2i kappa g`. The new matrix is `M - iYY^T + kappa(t+i) e e^T`, a rank one perturbation. Put `z = (t+i)/(t-i)`; `|z| = 1`. Then

    1 + kappa(t+i) g = 1 + (t+i)(b-1)/(2i) = ( -(t-i) + (t+i) b )/(2i) = - (t-i)(1 - z b)/(2i).

As `|b| <= 1`, this is zero for at most one `t`. Otherwise the inverse of the new matrix is `Gc - kappa(t+i) Gc e e^T Gc /(1 + kappa(t+i)g) = Gc + 2i kappa z (1-zb)^{-1} Gc e e^T Gc`. For `j,k in P'` we have
`S_ja S_ak = (2i)^2 kappa sqrt(sigma_j sigma_k) Gc(x(j),x(a)) Gc(x(a),x(k))`, so

    S(t)_jk = S_jk + w S_ja S_ak,      w = z/(1 - z b).

If `t` has the standard Cauchy law, `t = tan(theta)` with `theta` uniform in `(-pi/2,pi/2)`, and `z = i e^{-i theta}/(-i e^{i theta}) = -e^{-2i theta}` is uniform on the unit circle. Put `p_j = |S_ja|^2 = |S_aj|^2`
(`j in P'`), `m = sum_j p_j = 1 - |b|^2`. If `m = 0` then `S(t) = S|P'` and the claim is clear. Let `m > 0`. Then `w = sum_{k>=0} b^k z^{k+1}`, so `E w = 0`, `E|w|^2 = 1/(1-|b|^2) = 1/m`, and
`E|S(t)_jk|^2 = |S_jk|^2 + p_j p_k/m`. Hence

    E Q_{S(t)}(f) = (1/2) sum_{j,k in P'} |S_jk|^2 (f_j-f_k)^2 + sum_j p_j f_j^2 - (sum_j p_j f_j)^2/m,

    Q_S(f) = (1/2) sum_{j,k in P'} |S_jk|^2 (f_j-f_k)^2 + sum_j p_j (f_j - f_a)^2 ,

and the second line minus the first is `m (f_a - m^{-1} sum_j p_j f_j)^2 >= 0`. QED

**6.2 The open system.** Let `N >= 1`, `Lambda = [-N,N] x Z_W`, `phi(j,i) = |j|/N`. Take any real potential, a port of strength `kappa` at *every* site of `Lambda` (soft ports), and in addition a port of
strength 1 at every site of the slices `-N, 0, N` (hard ports). Let `f_a = phi(x(a))`.

**Lemma 10.** `Q_S(f) <= 8W/(kappa^2 N)`.

*Proof.* Let `F = diag(f_a)` and `Phi` = multiplication by `phi`; `Phi Y = Y F`. So `Q_S(f) = (1/2)||[F,S]||_HS^2 = 2||Y^T [Phi,Gc] Y||_HS^2`, and `[Phi,Gc] = Gc [Gc^{-1},Phi] Gc = Gc B Gc`, `B = [A_Lambda,Phi]`, because the
diagonal matrices commute with `Phi`. Since `YY^T >= kappa`, (6.1) gives `kappa||Gc v||^2 <= ||Y^T Gc v||^2 <= ||Gc v|| ||v||`, so `||Gc|| <= 1/kappa` and `||Y^T Gc|| <= kappa^{-1/2}`, and also `||Gc Y|| = ||(Gc Y)^T|| <= kappa^{-1/2}`.
The entries of `B` are `A_Lambda(x,y)(phi(y)-phi(x))`; they are non-zero only for the `2NW` bonds between neighbouring slices, and then equal to `+-1/N`; so `||B||_HS^2 = 4NW/N^2 = 4W/N`. Altogether `Q_S(f) <= 2 kappa^{-2} 4W/N`. QED

**6.3 Closing all soft ports.** Let `x_1,...,x_n` be the sites of `Lambda`. For `0 <= k <= n` consider the system with the potential `Y_x + kappa C_x` at `x_1,...,x_k` and `Y_x` at the other sites, with all hard ports, and with the
soft ports at `x_{k+1},...,x_n`. Almost surely the matrix `M - iYY^T` is invertible: a kernel vector vanishes at the sites with a port and solves `Mu = 0`, so its restriction to the remaining sites `Lambda'`, which are among `x_1,...,x_k`, is in the kernel of
`H_{Lambda'} - E`, and `det(H_{Lambda'}-E) != 0` almost surely because the potentials there are independent with densities. Let `Q^(k)` be the energy with the data `f`. The step from `k-1` to `k` is that of Lemma 9 with `t = C_{x_k}`, a variable which is independent of the
system `k-1`. So `E Q^(k) <= E Q^(k-1)`, and by Lemma 10 `E Q^(n) <= 8W/(kappa^2 N)`. In the system `n` the potential is the original i.i.d. potential `V`, there are only the hard ports, and `f` is 0 on the slice 0 and 1 on the slices `+-N`. With
`P` = projection on the three slices and `G^abs := (H_Lambda - E - iP)^{-1}`:

    E sum_{x in slice 0} sum_{u in slices +-N} |G^abs(x,u)|^2 <= (1/4) E Q^(n) <= 2W/(kappa^2 N).    (6.2)

**6.4 Removing the hard ports.** Let `K` and `K^abs` be the compressions of `G_Lambda(E)` and of `G^abs` to the three slices, written as block matrices with the index 0 for the slice 0 and the index 1 for the union of the slices `+-N`. `K` is real symmetric. The
resolvent identity `G^abs = G_Lambda + i G_Lambda P G^abs` gives `(1-iK)K^abs = K`. The (1,1) block of this equation is `K^abs_11 = (1-iK_11)^{-1}(K_11 + i K_10 K^abs_01)`. Insert this in the (0,1) block and use
`1 + i(1-iK_11)^{-1}K_11 = (1-iK_11)^{-1}`:

    K_01 = [ 1 - iK_00 + K_01 (1-iK_11)^{-1} K_10 ] K^abs_01 (1 - iK_11).

`K_11` is symmetric, so `||(1-iK_11)^{-1}|| <= 1`, and

    ||K_01|| <= (1 + ||K_00|| + ||K_01||^2) (1 + ||K_11||) ||K^abs_01|| .                             (6.3)

**6.5 End of the proof.** Fix `s <= min(s_0, 1/8)`, `r = (1-s/2)^{-1} <= 16/15`, `tau = 2sr`; then `2 tau <= 8/15 < 1`. By (6.3), Hoelder's inequality with the exponents `2/s` and `r`, and the Cauchy-Schwarz inequality,

    E||K_01||^s <= (E||K^abs_01||^2)^{s/2} ( E(1+||K_00||+||K_01||^2)^tau )^{1/(2r)} ( E(1+||K_11||)^tau )^{1/(2r)} .

For `0 < tau <= 1` the `tau`-th power of an operator norm is at most the sum of the `tau`-th powers of the entries. So by Lemma 1 the second expectation is at most `1 + W^2 C_tau + 2W^2 C_{2 tau}` and the third at most `1 + 4W^2 C_tau`. As `1/(2r) <= 1/2`, (6.2) gives with a constant
`C_1` depending only on `K, s, kappa`

    E|G_Lambda(x,u;E)|^s <= E||K_01||^s <= C_1 W^2 (W/N)^{s/2}      (x in slice 0, u in slice N or -N).

So the number in (3.4) satisfies `b_{N,W}(E) <= (1+2WC~)^2 2W C_1 W^2 (W/N)^{s/2} <= C_2 W^5 (W/N)^{s/2}`. With `N = ceil( (2C_2)^{2/s} W^{1+10/s} )` it is at most 1/2, and the remark after Theorem A.1 gives

    gamma_W(E) >= log 2/(s(N+1)) >= c W^{-1-10/s} .

None of the constants depends on `E`. QED

*Remarks.* (1) The proof works for every finite cross-section graph with `W` vertices, in particular for the strip with free edges; if the graph is not homogeneous, take in (3.4) the maximum over the sites `x` of the slice 0 in place of the site 0. (2) The exponent is not optimized. (3) The special law enters only in Lemma 9:
the variable `t` must have exactly the Cauchy law with the scale of the port. For another law `E w != 0`, and closing a port can cost energy.

---

## 7. Theorem D: a polynomial bound for all bounded densities with a tail of Cauchy type from below (unconditional)

**Theorem D.** Let `rho` be a bounded probability density with `int |v|^beta rho(v) dv < infinity` for some `beta > 0`, and suppose that for some `c_0 > 0`

    rho(v) >= c_0/(1+v^2)      for almost every v in R.                                             (7.1)

Let `s <= min(s_0,1/8)` be as in Section 6. Then for every compact set `I` of real energies there is `c = c(rho,I) > 0` with

    gamma_W(E) >= c W^{-1-10/s}      for all W >= 3 and all E in I.

Nothing else is assumed (no continuity of `rho`, no upper bound for the tail except the finite moment). In contrast to Theorem C the law need not be a convolution. No planar localization theorem is used; the theorem
of Goldsheid-Margulis is used for finitely many widths, as in Theorem A.2.

**7.1 The mixture.** We may decrease `c_0` and assume `p := pi c_0 <= 1/2`. Then `rho = p/(pi(1+v^2)) + (1-p) rho_1` with a bounded probability density `rho_1`. Let `chi_x, C_x, Y_x` (`x in S_W`) be independent, `P(chi_x = 1) = p = 1 - P(chi_x = 0)`,
`C_x` standard Cauchy, `Y_x` with density `rho_1`. Then `V_x := chi_x C_x + (1-chi_x) Y_x` are i.i.d. with density `rho`. Let `O := {x : chi_x = 1}`, `v_x := (1-chi_x) Y_x`; so `v = 0` on `O`.

**7.2 Lemma 11 (observation).** This is, with small changes, Lemma 8.1 of the OpenAI manuscript quoted in Section 5 (the use of ports with a smoothly truncated Cauchy law in Section 8 and the path cost 0-1 in 7.3 and 8.4 also have counterparts there, Lemma 3.4 and Proposition 8.2); the proof is given in full, so that nothing rests on that manuscript. Let `B_r = {x in Z^2 : |x|_inf <= r}`, `l >= 1`, `m := ceil(l^{1/4})`, and take
the variables of 7.1 on `B_{3l}`. There is an absolute constant `l_0` such that for `l >= l_0`, for almost every value of the variables for which

    (Net)   every x in B_{2l} has a point o in O with |x-o|_1 <= m,

the following holds: if `u : B_{3l+1} -> C` satisfies `sum_{y~x} u_y + (v_x - E)u_x = 0` for all `x in B_{3l}` and `u = 0` on `O cap B_{3l}`, then `u = 0` on `B_l`.

*Proof.* Fix `chi` with (Net) (then `o in B_{2l+m} subset B_{3l}`). The real and the imaginary part of `u` satisfy the same conditions, so let `u` be real, and suppose that `u` is not identically 0 on `B_l`. Let `P = {x in B_{3l+1} : u_x != 0}`, `n(r) = |P cap B_r|`; `n(l) >= 1`.

(a) *There is an integer `r in [l+m,2l]` with `n(r+1) - n(r-m) <= n(r-m)/(50 m^2)`.* Otherwise, with `r = l+m+j(m+1)`, `j = 0,1,...,J-1`, `J >= l/(m+1) - 1`, we get `n(l+(j+1)(m+1)) > (1+1/(50m^2)) n(l+j(m+1))`, hence `(6l+3)^2 >= n(2l+1) >= (1+1/(50m^2))^J >= exp(J/(100 m^2))`. As
`J/m^2 >= c l/m^3 >= c' l^{1/4}`, this is false for `l >= l_0`.

(b) Fix this `r` and put `d = n(r-m) >= 1`, `p' = n(r)`, `m' = n(r+1)`. Let `Z` be the set of all `z in B_r` with `u_z = 0` which have a neighbour in `P`. Let `x in P cap B_{r-m}`. By (Net) there is `o in O` with `|x-o|_1 <= m`; `o in B_r`, so `u_o = 0`. A shortest path from `x` to `o` stays in `B_r`; its first
vertex outside `P` is a point `z in Z` with `|x-z|_1 <= m`. Let `Z'` be a maximal subset of `Z` whose points have mutual distances `|z-z'|_1 >= 3`. Every `x in P cap B_{r-m}` has a point of `Z'` at the distance `|.|_1 <= m+2`; the ball of this radius has at most `25 m^2` points, so `k := |Z'| >= d/(25 m^2)`.
At `z in Z'` the equation reads `sum_{y~z} u_y = 0`. It is a non-trivial linear equation for the coordinates `(u_y)`, `y in P cap B_{r+1}`; the equations for different points of `Z'` contain different coordinates, so they are independent. Hence the vector `(u_y)_{y in P cap B_{r+1}}` lies in a linear space
`L = L(P,r,Z')` of dimension `m'-k`, which does not depend on the potential. By (a), `m'-p' <= n(r+1)-n(r-m) <= d/(50m^2) < k`, so `dim L < p'`.

(c) At the `p'` points `x in P cap B_r` we have `u_x != 0`, so `chi_x = 0`, `v_x = Y_x`, and the equation gives

    Y_x = E - (sum_{y~x, y in P} u_y)/u_x .

So `(Y_x)_{x in P cap B_r}` is in the image of a smooth map which is defined on an open subset of `L` and takes values in `R^{p'}`. As `dim L < p'`, this image is a Lebesgue null set. There are finitely many triples `(P,r,Z')`, and the `Y_x` are independent with densities. So the event has probability 0. QED

**Corollary (quantitative form).** For a value of the variables on `B_{3l}` let `kap in [0,infinity]` be the smallest number such that for all `u : B_{3l+1} -> C`

    ||u||_{l^2(B_l)} <= kap ( ||(A+v-E)u||_{l^2(B_{3l})} + ||u||_{l^2(O cap B_{3l})} ).                  (7.2)

*For every `eta > 0` and every compact set `I` of energies there are `l` and `K_0 < infinity`, depending on `eta`, `rho`, `I` only, such that `P(kap <= K_0) >= 1-eta` for all `E in I`.*

*Proof.* A point of `B_{2l}` has at least `m^2 >= l^{1/2}` sites at the distance `|.|_1 <= m`; so the probability that (Net) fails is at most `(4l+1)^2 (1-p)^{l^{1/2}}`. Choose `l >= l_0` such that this is at most `eta/2`. If the linear map `u -> ((A+v-E)u|B_{3l}, u|O cap B_{3l})` has its kernel in the
kernel of the restriction to `B_l`, then the restriction is a linear function of the image and `kap < infinity`. So, for each `E`, `kap < infinity` for almost every value with (Net). Let `kap^0(chi, tau)` be the number defined as in (7.2) for the operator `A + tau`, where `tau_x = Y_x - E` if `chi_x = 0` and `tau_x := 0` if `chi_x = 1`. As `||(A+tau)u|| <= ||(A+v-E)u|| + |E| ||u||_{l^2(O cap B_{3l})}`, we have `kap <= (1+|E|) kap^0(chi,tau)`; and for `u = 0` on `O` the two operators agree, so the same argument gives `kap^0 < infinity` for
almost every value with (Net). `kap^0` is a function of `chi` and of the `tau_x`, `x in B_{3l}`, `chi_x = 0`. For fixed `chi` with (Net), `kap^0(chi,.)` is finite almost
everywhere, and the density of `tau` is `prod rho_1(tau_x + E)`. This density depends continuously on `E` in `L^1`, so the densities with `E in I` form a compact set in `L^1`, and `sup_{E in I} P(kap^0(chi,tau) > K_0') -> 0` as `K_0' -> infinity` (dominated convergence for each member of a finite `eps`-net). There are finitely many `chi`. Take `K_0 = (1 + max_I |E|) K_0'`. QED

**7.3 Good places and a cut-off function.** Let `eta := 32^{-450}`, `I` compact, `E in I`, and take `l`, `K_0` from the Corollary. Let `W >= 6l+3` and `N >= 8l`, `Lambda = [-N,N] x Z_W`. The boxes `z + B_{3l+1}`, `z in S_W`, are then injective images of planar boxes, and every bond at a point of `z + B_{3l}` is the image of a planar bond. So (7.2)
can be used at `z`; let `kap(z)` be the number `kap` for the variables on `z + B_{3l}`. *Coarse points* are the `z = (al, bl)`, `a in Z`, `b in {0,1,...,floor((W-1)/l)}`; the *cell* of `z` is `c(z) = [al, al+l-1] x {bl,...,min(bl+l-1,W-1)}`. The cells form a partition of `S_W`; a cell has bonds to at most 4 other cells; and `c(z)` with all its neighbouring sites is
contained in `D_z := z + B_l`. Call `z` *admissible* if `|a| l + 3l + 1 <= N` (then `z + B_{3l+1} subset Lambda`), and *good* if it is admissible and `kap(z) <= K_0`. Let `D_g subset Lambda` be the union of the `D_z` over all good `z`.

A bond of `Lambda` has cost 1 if both its end points are in `D_g`, and cost 0 otherwise. For `x in Lambda` let `h(x)` be the smallest cost of a path in `Lambda` from the slice 0 to `x`.

*Claim. With probability at least `1 - 4^6 W 4^{-N/l}` we have `h >= N/(4l)` on the slices `N` and `-N`.*

*Proof.* Let `a_* = floor((N-3l-1)/l) >= N/l - 5`. Consider a path in `Lambda` from the slice 0 to the slice `N` and the sequence of the cells which it visits. Take the piece between the last visit to the column `a = 0` before the first visit to the column `a_*` and this first visit, and erase its loops. The result is a self-avoiding path of `n+1 >= a_*+1` coarse points, each
adjacent to the next, starting in the column 0, and with `0 <= a <= a_*`; all of them are admissible. If `z` is one of them and good, then at the first visit to `c(z)` the path continues with a bond that starts in `c(z)`, so both its end points are in `D_z subset D_g`: a bond of cost 1. Different `z` give different bonds. So the cost of the path is at least
the number of good points among the `n+1` coarse points.

If this number is less than `(n+1)/2`, there is a set of at least `(n+1)/2` coarse points on the self-avoiding path with `kap(z) > K_0`. The boxes `z+B_{3l}` and `z'+B_{3l}` are disjoint if the indices `a` differ by 7 or more or if the (cyclic) distance of the indices `b` is 8 or more; so by a greedy choice at least `(n+1)/450` of these points have pairwise disjoint boxes, and
the corresponding events are independent. There are at most `W` starting points, `4^n` paths and `2^{n+1}` subsets. So the probability that such a path exists is at most

    sum_{n >= a_*} W 4^n 2^{n+1} eta^{(n+1)/450} <= W sum_{n >= a_*} (8 * 32^{-1})^{n+1} <= 2 W 4^{-(a_*+1)} <= 2 * 4^4 W 4^{-N/l} .

Outside this event every path from the slice 0 to the slice `N` has cost at least `(a_*+1)/2 >= (N/l - 4)/2 >= N/(4l)`, as `N >= 8l`. The slice `-N` is treated in the same way. QED

Let `Good` be the event of the claim. On `Good` let `phi(x) := min(1, 4l h(x)/N)`; on the complement let `phi(j,i) := |j|/N`. In both cases `0 <= phi <= 1`, `phi = 0` on the slice 0, `phi = 1` on the slices `+-N`. On `Good`, for every bond `{x,y}` of `Lambda`,

    |phi(x)-phi(y)| <= (4l/N) 1{x in D_g and y in D_g}.                                              (7.3)

The function `phi` is a function of `chi` and of the `Y_x` with `chi_x = 0`; it does not depend on the variables `C_x`.

**7.4 The open system.** We use the ports of 6.1 with the potential `v` of 7.1. Take a port of strength 1 at every site of `O cap Lambda` (soft ports) and a port of strength 1 at every site of the slices `-N,0,N` (hard ports), and the data `f_a = phi(x(a))`. Fix `chi` and `Y`. The matrix `M - iYY^T` is invertible for almost every value: a kernel vector vanishes at
the sites with a port, so its restriction to the set `Lambda'` of the other sites is in the kernel of `H_{Lambda'}-E`, where the potentials are the `Y_x`, `chi_x = 0`, independent and with densities.

*Claim. On `Good`, `Q_S(f) <= C_3 W/N` with `C_3 = 400 l^2 (32 K_0)^4`.*

*Proof.* Let `w in C^P`, `||w|| = 1`, `u = Gc Y w`. As `S` is unitary and `Y^T Gc Y = (S-1)/(2i)`, `||Y^T u|| <= 1`; in particular `||u||_{l^2(O cap Lambda)} <= 1`. There are at most two ports at a site, so `||Y|| <= sqrt 2`, and `Mu = Yw + iY Y^T u` gives `||Mu|| <= 2 sqrt 2`. For a good `z` all neighbours of the points of `z+B_{3l}` are in `Lambda`, and (7.2) gives
`||u||^2_{D_z} <= 2K_0^2 ( ||Mu||^2_{z+B_{3l}} + ||u||^2_{O cap (z+B_{3l})} )`. A site is contained in at most `7 * 8 = 56` of the boxes `z+B_{3l}`. Summation over the good `z` gives `||u||^2_{D_g} <= 112 K_0^2 (8+1) <= (32K_0)^2`. So `||1_{D_g} Gc Y|| <= 32 K_0`, and by transposition `||Y^T Gc 1_{D_g}|| <= 32K_0`.
As in the proof of Lemma 10, `Q_S(f) = 2||Y^T Gc B Gc Y||_HS^2` with `B = [A_Lambda, Phi]`. By (7.3) `B = 1_{D_g} B 1_{D_g}` and `||B||_HS^2 <= 4(2N+1)W (4l/N)^2 <= 200 l^2 W/N`. So `Q_S(f) <= 2 (32K_0)^4 200 l^2 W/N`. QED

On the complement of `Good` we use only that `S` is unitary and `0 <= f <= 1`: `Q_S(f) <= (1/2) sum_{a,b} |S_ab|^2 = |P|/2 <= 4NW`. So

    E Q_S(f) <= C_3 W/N + 4NW * 4^6 W 4^{-N/l} <= C_4 W/N       if  N >= max(8l, l log W),             (7.4)

because then `W 4^{-N/l} <= e^{-(log 4 - 1)N/l}` and `N^2 e^{-(log 4 - 1)N/l}` is bounded by a constant that depends on `l`. `C_4` depends on `rho` and `I` only.

**7.5 Closing the soft ports; end of the proof.** Fix `chi`, `Y`; then `phi` and the data `f` are fixed, and the `C_x`, `x in O`, are independent standard Cauchy variables. Close the soft ports one after the other with Lemma 9 (`kappa = 1`, `t = C_x`): the potential at `x in O` changes from `0` to `C_x = V_x`. At each stage the matrix is invertible almost surely, by the argument of 7.4 (the
sites without a port carry independent potentials with densities). So the energy does not increase in mean, conditionally on `(chi,Y)`. At the end the potential is `V`, there are only the hard ports, and `f` is 0 on the slice 0 and 1 on the slices `+-N`. With (7.4) we get, as in (6.2),

    E sum_{x in slice 0} sum_{u in slices +-N} |G^abs(x,u)|^2 <= C_4 W/(4N).

Now 6.4 and 6.5 apply without any change (they use only (L) and this inequality), and give `b_{N,W}(E) <= C_2 W^5 (W/N)^{s/2}` for `W >= 6l+3`, `N >= max(8l, l log W)`, with `C_2` depending on `rho` and `I`. We may take `C_2` so large that `N := ceil((2C_2)^{2/s} W^{1+10/s})` is at least `max(8l, l log W)` for all `W`. Then `b_{N,W}(E) <= 1/2` and
`gamma_W(E) >= log 2/(s(N+1)) >= c W^{-1-10/s}` for all `W >= 6l+3`, `E in I`. For each of the finitely many widths `3 <= W < 6l+3` the exponent has a positive lower bound on `I`; this was shown in the proof of Part 3 of Theorem A (Lemmas 7, 8 and the quoted theorem). QED

*Remarks.* (1) Condition (7.1) is equivalent to `rho(v) >= c kappa/((v-a)^2+kappa^2)` for some `a`, `kappa`, `c > 0`. (2) For the strip with free edges one would also need the observation lemma for boxes which touch the edge; this case is not claimed.
(3) What is used about the law is that a fixed fraction of the sites have *exactly* a Cauchy law, conditionally on variables that do not change when ports are closed. A law with compact support does not have this property at any scale.

---

## 8. Theorem E: all bounded densities which are bounded below on every compact interval, for example the Gaussian law (unconditional)

**Theorem E.** There is a non-decreasing function `d_* : [0,infinity) -> [2,infinity)`, which does not depend on the law, with the following property. Let `rho` be a bounded probability density with `int |v|^beta rho(v) dv < infinity` for some `beta > 0`, let `E_0 >= 0` and suppose that

    ess inf { rho(v) : |v| <= d_*(E_0) } > 0.

Let `s <= min(s_0,1/8)`. Then there is `c = c(rho,E_0) > 0` with

    gamma_W(E) >= c W^{-3-20/s}      for all W >= 3 and all real E with |E| <= E_0.

*In particular, if `ess inf_{|v| <= r} rho > 0` for every `r < infinity`, this holds on every compact set of energies.* This contains the Gaussian law with any variance, at every real energy. No regularity of `rho` is assumed. As before, no planar localization theorem is used, and Goldsheid-Margulis is used for finitely many widths only. I have no explicit value for `d_*`.

*Idea.* The ports now have a Cauchy law which is truncated at a large distance `d`; so closing a port can cost energy. The cost is a small fraction of the share of this port in the energy, unless the environment `Z` of the port is as large as `d`. Ports are placed on blocks of 2 x 2 sites. Then `|Z|` is large only if one of the two
outer neighbours of a site is resonant, and a two-variable lemma (Lemma 13) shows that these events carry a small part of the energy, whatever the rest of the system is. The blocks are closed in random order; a small relative loss per block gives a factor `n^{1/2}`, while the open system has the energy `W/N`.

**8.1 One port.** We use the notation of 6.1; all ports have strength 1. Let `a` be a port at the site `x`, `b = S_aa`, `p_j = |S_ja|^2` (`j != a`), `m = sum p_j = 1-|b|^2`, and let `Z_a` be defined by `Gc(x,x) = -1/(Z_a+i)`; as `Gc(x,x)^{-1}` is the Schur complement of the matrix at `x`, `Im Z_a >= 0`, and if the port is removed and the potential at `x`
is raised by `t`, the new diagonal element of the resolvent is `1/(t-Z_a)`. We have `b = 1 + 2iGc(x,x) = (Z_a-i)/(Z_a+i)`, `m = 4 Im Z_a/|Z_a+i|^2`, and the number `w` of Lemma 9 is

    w = z/(1-zb) = (Z_a+i)(t+i)/(2i(t-Z_a)),      so   m|w|^2 = Im Z_a |t+i|^2/|t-Z_a|^2.                 (8.1)

For data `f` put `M_a := sum_j p_j (f_j-f_a)^2` (the share of `a`), so `sum_a M_a = 2Q_S(f)`. Let `V_a = sum_j p_j (f_j - fbar)^2 <= M_a`, `fbar = m^{-1} sum p_j f_j`. Let `D_a(t) := Q_{S(t)}(f|P') - Q_S(f)`. From `S(t)_jk = S_jk + w S_ja S_ak`, with `g = f - fbar` and the relation
`sum_{k != a} conj(S_jk) S_ak = - b conj(S_ja)` (unitarity, `j != a`),

    D_a(t) = - M_a - 2 Re( w (b V_a + X) ) + m|w|^2 V_a,     X = sum_{j,k != a} g_j S_ja conj(S_jk) g_k S_ak,   |X| <= V_a.     (8.2)

Let `chi : R -> [0,1]` be smooth and even, `chi = 1` on `[-1,1]`, `chi = 0` outside `[-2,2]`; `chi_d(t) = chi(t/d)`, `d >= 1`. Let `E_P` be the expectation for a standard Cauchy variable `t`.

**Lemma 12.** There is a constant `C` depending only on `chi` such that for `psi in {1, chi_d, 1-chi_d}`

    (i)  |E_P[psi(t) D_a(t)]| <= C M_a ;
    (ii) if `|Z_a| <= eps d`, `0 < eps <= 1/2`:   E_P[(1-chi_d(t)) (|D_a(t)| + m|w|^2 M_a)] <= C(eps + 1/d) M_a .

*Proof.* (i) `E_P |w|^2 = 1/m` and `E_P w = 0` (proof of Lemma 9). So by (8.2) it is enough to bound `E_P[chi_d w]`. By (8.1) and `(t+i)/(1+t^2) = 1/(t-i)`,

    E_P[chi_d w] = (Z_a+i)/(2 pi i) int chi_d(t) dt/((t-i)(t-Z_a)) = ((Z_a+i)/(Z_a-i)) (H(Z_a/d) - H(i/d))/(2 pi i),    H(zeta) := int chi(t) dt/(t-zeta).

`H` and `H'` are bounded in the upper half plane (`chi` is smooth with compact support). If `|Z_a-i| >= 1` the first factor is at most 3; if `|Z_a-i| < 1`, `|H(Z_a/d)-H(i/d)| <= C|Z_a-i|/d`. So `|E_P[chi_d w]| <= C`. (ii) On `|t| >= d` we have `|t-Z_a| >= |t|/2`, so `|w| <= 2(1+|Z_a|)`, `m|w|^2 <= 16|Z_a|`, and
`P(|t| >= d) <= 1/d`. Insert this in (8.2). QED

**8.2 Closing a block.** Let `U` be a set of four sites with a port at each of them, `f` constant on `U`, `f = f_U`. Let `M_U := sum_{x in U} M_x = sum_{x in U} sum_{j not in U} |S_xj|^2 (f_j-f_U)^2`. Let `N_d = int chi_d dP in [1/2,1]` and let `q_d` be the law with the density `chi_d(t)/(N_d pi (1+t^2))`. Let `Q(t)`, `t in R^U`, be the energy of the
system in which the ports of `U` are closed with the potentials `t_x`.

**Claim.** With a constant `C_5` which depends only on `chi`, for `0 < eps <= 1/2`,

    E_{q_d}[Q(t)] - Q_S(f) <= C_5 ( eps + 1/d + sum_{x in U} 1{|Z_x| > eps d} ) M_U .                     (8.3)

*Proof.* (a) *Shares under exact closing.* If the port `x in U` is closed by a Cauchy variable, then for `y in U \ {x}`, `j not in U`: `E_P|S(t)_yj|^2 = |S_yj|^2 + p_y p_j/m` (proof of Lemma 9). As `sum_{y in U, y != x} p_y <= m`, the share `M'` of `U \ {x}` in the new system satisfies `E_P M' <= M_{U \ x} + M_x = M_U`. The same holds when some ports
of `U` are already closed. Moreover `|S(t)_yj|^2 <= 2|S_yj|^2 + 2|w|^2 p_y p_j`, so `M' <= 2M_U + 2m|w|^2 M_x`, and by Lemma 12(ii) `E_P[(1-chi_d(t_x))M'] <= C(eps+1/d)M_U` if `|Z_x| <= eps d`; in any case it is at most `M_U`.

(b) `N_d^4 (E_{q_d}[Q(t)] - Q) = E_P[prod_x chi_d(t_x) (Q(t)-Q)] = E_P[Q(t)-Q] - E_P[(1-prod_x chi_d(t_x))(Q(t)-Q)]`. The first term is `<= 0` by Lemma 9. With `cb = 1-chi_d`, `1 - prod_x chi_d(t_x) = sum_{S != empty} (-1)^{|S|+1} prod_{x in S} cb(t_x)`. So it is enough to bound `|E_P[prod_{x in S} cb(t_x) (Q(t)-Q)]|` for each non-empty
`S subset U`. Close first a site `x in S`, then the other sites of `S`, then the rest, and write `Q(t)-Q` as the sum of the four changes. The first change has the weight `cb(t_x)` times a factor `<= 1` which is independent of it; by Lemma 12 its contribution is at most `C(eps+1/d)M_U` if `|Z_x| <= eps d`, and at most `CM_U` always. Consider a later
change, at a site `y`. Conditionally on the variables before it, its mean with the weight `cb(t_y)` or `1` is at most `C` times the share of `y` at that stage (Lemma 12(i)), which is at most the share of all ports of `U` that are open at that stage. The weights of the other variables are in `[0,1]`; so by (a), applied to the sites closed between `x` and `y`, the contribution is at most
`C E_P[cb(t_x) M'] `, with `M'` the share of `U \ {x}` after closing `x`. By (a) this is `<= C(eps+1/d)M_U` if `|Z_x| <= eps d`, and `<= CM_U` always. QED

**8.3 The two-variable lemma.** *Situation.* `U` is a 2 x 2 block of `S_W`, `W >= 8`, contained in `Lambda` together with its eight outer neighbours, with a port of strength 1 at each site of `U`. `x` is a site of `U`; `x', x''` are its neighbours in `U`, `c_1, c_2` its other two neighbours. The sites `c_1, c_2` carry no port and have the
potentials `t_1, t_2`. The other ports (strength 1, at most one at a site) are arbitrary and fixed; so are the potentials at the other sites, up to a Lebesgue null set of values. `|E| <= E_0`. The data `f` are constant on `U` and do not depend on `t_1, t_2`. `Z_x`, `M_U` are as in 8.1, 8.2; they are functions of `t = (t_1,t_2)`.

**Lemma 13.** There is a function `omega(lambda) -> 0` (`lambda -> infinity`) which depends only on `E_0` such that

    int_{[-1,1]^2} 1{|Z_x| > lambda} M_U dt  <=  omega(lambda) int_{[-1,1]^2} M_U dt .

*Proof.* `C` denotes constants that depend only on `E_0`. For almost every value of the potentials at the sites without a port all matrices which are inverted below are invertible for almost every `t`; this is assumed here, and it is enough for the application (there these potentials have a joint density).

*Notation.* Let `D = A_Lambda + v - E - iYY^T`, `F = Lambda \ {x,c_1,c_2}`, `G^F = (D|_F)^{-1}`. By (6.1), for vectors `h` on `F`,

    Im <h, G^F h> = ||Y_F^T G^F h||^2 >= sum_{u in U \ {x}} |(G^F h)(u)|^2,                              (8.4)

and `||Y_F^T G^F Y_F|| <= 1` because the scattering matrix on `F` is unitary. Eliminating `F` one gets the 3 x 3 matrix `[[-zeta_0, k^T],[k, B_0(t)]]` on `{x},{c_1,c_2}`, where `k = (k_1,k_2)`,

    zeta_0 = E + i + <h_x, G^F h_x>,   k_i = 1 - <h_x, G^F h_i>,   B_0(t) = diag(t_1,t_2) + K,   K_il = -E delta_il - <h_i, G^F h_l>,

`h_x = delta_{x'} + delta_{x''}`, `h_i` = the indicator function of the neighbours of `c_i` in `F` (all these vectors are real; `x` is not in `F`; `c_1`, `c_2` are not neighbours). Facts:

 (F1) `Im zeta_0 >= 1` and `|zeta_0| <= E_0 + 3`.
 (F2) For `y in C^2`: `|sum_i y_i (k_i - 1)|^2 <= 2 ( - Im <y, B_0(t) y> )`. (By (8.4) with `h = sum y_i h_i`; the left side is `|(G^F h)(x') + (G^F h)(x'')|^2`.) In particular, with `Gamma_i := -Im K_ii >= 0`: `|k_i - 1|^2 <= 2 Gamma_i`, `|k_i|^2 <= 2 + 4 Gamma_i`.
 (F3) `Z_x + i = zeta_0 + k^T B_0(t)^{-1} k`.
 (F4) Let `B(t) := B_0(t) + zeta_0^{-1} k k^T` (elimination of `x`). For a port `j` outside `U` let `psi = (Gc(c_1,x(j)), Gc(c_2,x(j)))` and `R_u = Gc(u,x(j))`, `u in U`. Then `psi = B(t)^{-1} e`, `R_u = alpha_u + beta_u^T psi`, with `e, beta_u in C^2`, `alpha_u in C` that do not depend on `t`, `beta_x = k/zeta_0`; the `beta_u` do not depend on `j`. Moreover for `y in C^2`

    - Im <y, B(t)y> >= sum_{u in U} |beta_u^T y|^2 .                                                   (8.5)

 (Proof of (8.5): let `z` be the vector on `Lambda` with `z = y` on `{c_1,c_2}` and `Dz = 0` outside `{c_1,c_2}`; then `z_u = beta_u^T y` for `u in U`, `<y,By> = <z,Dz>` and `-Im<z,Dz> = ||Y^T z||^2`.)

As all strengths are 1, `M_U = 4 sum_{j not in U} (f_j-f_U)^2 sum_{u in U} |R_u|^2`. The weights `(f_j-f_U)^2` do not depend on `t`. So it is enough to prove the inequality with `M_U` replaced by `n(t) := sum_{u in U}|R_u|^2`, for each `j`.

*Step 1 (three cases).* Put `a_i = t_i + K_ii`, `L = K_12`; `|a_i| >= Gamma_i`. Let `R >= E_0 + 10` and `lambda >= lambda_0(R)`, with `lambda_0(R)` large enough for all requirements below. Let `T_2 = {t_2 in [-1,1] : |a_2| >= 1/R, |L| <= 2|a_2|}`, `T_1 = {t_1 : |a_1| >= 1/R, |L| <= 2|a_1|}`. *If `|Z_x| > lambda`, then `t_2 in T_2`, or
`t_1 in T_1`, or `|a_1|, |a_2| < 1/R`.* We have `k^T B_0^{-1} k = (k_1^2 a_2 + k_2^2 a_1 - 2k_1k_2L)/(a_1a_2-L^2)`. Let `t_1 notin T_1`, `t_2 notin T_2`. If `|L| > 2 max|a_i|`, the denominator is at least `(3/4)|L|^2`, the numerator at most `(3/2)|L|(|k_1|^2+|k_2|^2) <= (3/2)|L|(4+4|L|)` (as `Gamma_i <= |a_i| <= |L|/2`), so `lambda < |Z_x| <=
E_0 + 4 + 8 + 8/|L|`, hence `|L| <= 16/lambda` and `|a_i| < 1/R`. Otherwise `|L| <= 2|a_i|` for the index `i` with the larger `|a_i|`; as `t_i notin T_i`, `|a_i| < 1/R`, so both are `< 1/R`.

*Step 2 (`t_2 in T_2`).* Fix `t_2 in T_2` and eliminate also `c_2`. With `kh := k_1 - k_2 L/a_2`, `zeta_1 := zeta_0 + k_2^2/a_2`, `Z^0 := -K_11 + L^2/a_2`:

    Z_x + i = zeta_1 + kh^2/(t_1 - Z^0),     R_u = (affine function of t_1)/(t_1 - Z^1),     Z^1 := Z^0 - kh^2/zeta_1 .

Here `Im zeta_1 >= 1` (`zeta_1 - i` is the number `Z_x` for the system without `c_1`) and `|zeta_1| <= E_0 + 3 + (2+4 Gamma_2)/|a_2| <= 3R`. As in (8.5), with `y_1 = 1`, `T := Im Z^1 >= |kh/zeta_1|^2`. Let `J = {t_1 in [-1,1] : |Z_x| > lambda}`, `J` not empty. For `lambda >= 12R`, `J subset {|t_1-Z^0| <= 2|kh|^2/lambda}`. We have `|kh|^2 <= 9R^2 T` and `|Z^1-Z^0| <= |kh|^2 <= 9R^2T`.

 - If `T <= 1`: `|J| <= 4|kh|^2/lambda <= (36R^2/lambda) T`. Let `J'` be the set of `t in [-1,1]` with distance at most `T` to `J`; since `J` lies in an interval of length at most `T` (if `lambda >= 36R^2`), `J'` contains an interval `J''` of length `T` and has diameter at most `3T`. On `J'` `T <= |t-Z^1| <= 12R^2T`, and `n(t) = p(t)/|t-Z^1|^2` with a non-negative polynomial `p` of degree at most 2;
   so `sup_J p <= C |J''|^{-1} int_{J''} p`, and `int_J n <= |J| T^{-2} sup_J p <= C (R^2/lambda) R^4 int_{J''} n`.
 - If `T > 1`: then `T <= |t-Z^1| <= 2 + 1 + 9R^2T + 9R^2 T <= 21R^2T` on `[-1,1]`, and in the same way `int_J n <= C R^4 |J| int_{-1}^1 n`. Moreover `|J| <= C/lambda`: apply (F2) to `y = (1,-L/a_2)`; since `B_0 y = (t_1 - Z^0, 0)`, this gives `|kh - (1 - L/a_2)|^2 <= 2 Im Z^0`, so `|kh| <= 3 + (2 Im Z^0)^{1/2}`; and `Im Z^0 <= 2|kh|^2/lambda` because `J` is
   not empty; so `|kh| <= 6` if `lambda >= 16`, and `|J| <= 4*36/lambda`.

So `int_J n dt_1 <= (C R^6/lambda) int_{-1}^1 n dt_1` for every `t_2 in T_2`; integrate over `t_2`. The case `t_1 in T_1` is the same with the indices exchanged.

*Step 3 (the square).* Let `q = {t in [-1,1]^2 : |a_1|, |a_2| < 1/R}` and suppose that `|Z_x| > lambda` somewhere on `q`. Then `Gamma_i < 1/R`, `|k_i-1| <= (2/R)^{1/2}`, and `|L| < 4/R`: otherwise `|a_1a_2-L^2| >= (15/16)|L|^2` and `|k^TB_0^{-1}k| <= C/|L| <= CR < lambda/2`. Put `t_i = - Re K_ii + tau_i`; `|tau_i| <= 3` on `[-1,1]^2`. Then

    B(t) = zeta_0^{-1} (1,1)^T(1,1) + diag(tau_1,tau_2) + K',     ||K'|| <= C R^{-1/2},  K' independent of t.          (8.6)

(a) *Upper bound on `q`.* Let `e_+ = (1,1)/sqrt2`, `e_- = (1,-1)/sqrt2`, `s = (tau_1+tau_2)/2`, `r = (tau_1-tau_2)/2`; on `q` `|s|,|r| <= 1/R`. In this basis `B_++ = 2/zeta_0 + s + O(R^{-1/2})`, `B_+- = r + O(R^{-1/2})`, `B_-- = s + O(R^{-1/2})`; so `|B_++| >= 1/C` for `R >= R_0(E_0)`. Put `Del = B_-- - B_+-^2/B_++`, `z = e_- - (B_+-/B_++)e_+`. Then `Bz = Del e_-`, `<z,Bz> = Del`,
and `psi = B^{-1}e = psi_- z + (e_+^T e/B_++) e_+`, `psi_- = (e_-^T e - (B_+-/B_++) e_+^T e)/Del`, `|psi_-| <= C|e|/|Del|`. By (8.5) `sum_u |beta_u^T z|^2 <= -Im Del`, and `|beta_u| <= C` since `||B|| <= C`. So

    n = sum_u |alpha_u + beta_u^T psi|^2 <= C ( sum_u |alpha_u|^2 + |e|^2 ) + C |e|^2 (-Im Del)/|Del|^2 .

Now `(-Im Del)/|Del|^2 = Im (1/Del) = Im <e_-, B(t)^{-1} e_->`, and for fixed `r`, `B(t) = s + B^1` with a matrix `B^1` that does not depend on `s` and has `Im <y,B^1 y> <= 0`. So `s -> <e_-,(s+B^1)^{-1}e_->` is analytic in the lower half plane, it is `1/s + O(s^{-2})` at infinity, its imaginary part is `>= 0` for real `s`, and `int_R Im <e_-,(s+B^1)^{-1}e_-> ds <= pi`. Therefore

    int_q n dt <= C ( sum_u|alpha_u|^2 + |e|^2 ) R^{-2} + C|e|^2 * pi * (2/R) * 2 <= (C/R) ( sum_u |alpha_u|^2 + |e|^2 ).

(b) *Lower bound on `[-1,1]^2`.* There `|det B| <= C`, so `n >= C^{-1} sum_u |P_u|^2`, `P_u = alpha_u det B + beta_u^T adj(B) e`, `adj(B) = [[B_22,-B_12],[-B_12,B_11]]`. `P_u` is a polynomial in `tau`, affine in each variable. The coefficient of `tau_1 tau_2` is `alpha_u`. For `u = x` the coefficients of `tau_2` and `tau_1` are `alpha_x (B-diag tau)_11 + k_1 e_1/zeta_0` and
`alpha_x (B-diag tau)_22 + k_2 e_2/zeta_0`, with `|k_i| >= 1/2`. So the sum of the squares of all coefficients is at least `C^{-1}(sum_u|alpha_u|^2 + |e|^2)`. The square `[-1,1]^2` is, in the variables `tau`, a square of side 2 at a distance at most 3 from the origin; on such squares the `L^2` norm of a polynomial that is affine in each variable is at least `C^{-1}` times the norm of its coefficients. So
`int_{[-1,1]^2} n dt >= C^{-1}(sum_u|alpha_u|^2+|e|^2)`.

Hence `int_q n <= (C/R) int_{[-1,1]^2} n`. Together with Step 2: `int 1{|Z_x|>lambda} n dt <= C(R^6/lambda + 1/R) int n dt` for `R >= R_0`, `lambda >= lambda_0(R)`; `lambda_0(R)` can be taken as `C R^2`. With `R = lambda^{1/7}` we get the lemma with `omega(lambda) = C lambda^{-1/7}` for large `lambda`. QED

**8.4 The blocks and the cut-off function.** Let `I = [-E_0,E_0]`; let `d >= 1` be a number which is chosen in 8.5 and depends only on `E_0`; `d_*(E_0) := 2d`. (The theorem for `E_0` implies the theorem for smaller `E_0`, so `d_*` can be made non-decreasing.) For `W >= 8` let the *candidate blocks* be `U = {5i,5i+1} x {5k,5k+1}`, `i in Z`, `0 <= k < floor(W/5)`, and `U^+` = `U` with its eight outer neighbours; the sets `U^+` are pairwise disjoint. On `[-2d,2d]` the density `rho` is bounded below; so there is `p = p(d,rho) in (0,1/2]`
such that for the 12 sites of `U^+`

    prod_{x in U^+} rho(v_x) >= p * prod_{x in U} q_d(v_x) * prod_{c in U^+ \ U} (1/2) 1{|v_c| <= 1}.

Hence the i.i.d. potential `V` can be realized as follows: the candidate blocks are independently *active* with probability `p`; on `U^+` the potentials are independent with the laws `q_d` (on `U`) and uniform on `[-1,1]` (on `U^+ \ U`) if `U` is active, and have the complementary density on `R^12` if not; the potentials at the other sites are independent with density `rho`.
Let `Lambda = [-N,N] x Z_W`. An active block is *used* if `U^+` is contained in `[-N+1,N-1] x Z_W` and does not meet the slice 0. (So the outer neighbours of a used block carry no hard port.) Let `n <= NW` be the number of used blocks, `O` their union, and `v = 0` on `O`, `v = V` outside `O`.

*Observation.* Lemma 11 and its proof hold for this `O` and `v`: the proof uses only the condition (Net) and that, given `O`, the potentials outside `O` have a joint density. Define `kap(z)` by (7.2) on the box `z+B_{3l}`, for all `z` with `z + B_{3l+3} subset Lambda`. If `z + B_{3l+3} subset Lambda`, `x in z+B_{2l}`, `m <= l`, the number of candidate blocks in the ball `|y-x|_1 <= m` for which `U^+` is contained in `[-N+1,N-1] x Z_W` and does not meet the slice 0 is at least `cm^2` for `m >= m_0`; so (Net)
fails with probability at most `(4l+1)^2(1-p)^{cm^2}`. The law of the variables on `z+B_{3l}` depends, for given `l`, only on the position of the box relative to the candidate blocks and to the slice 0, that is on finitely many patterns. So, as in 7.2 (with `kap <= (1+|E|) kap^0`): for `eta := 32^{-600}` there are `l >= 20` and `K_0`, depending on `d, rho, I`, such that `P(kap(z) <= K_0) >= 1-eta` for all these `z`,
all `E in I`, `W >= W_0 := 6l+9` and all `N`.

*Cut-off.* Let `l' = l-4`. Coarse points: `z = (al',bl')`, `0 <= b <= floor((W-1)/l')`; cells `c(z) = [al',al'+l'-1] x {bl',...,min(bl'+l'-1,W-1)}`, `D_z = z+B_l`, which contains all points at max-norm distance `<= 4` from `c(z)`. `z` is *admissible* if `|a|l'+3l+3 <= N`, and *good* if moreover `kap(z) <= K_0`; `D_g` is the union of `D_z` over the good `z`. A bond has cost 1 if both end
points are in `D_g` and they are not in one and the same used block; otherwise its cost is 0. Let `h(x)` be the smallest cost of a path in `Lambda` from the slice 0 to `x`, and

    phi := min(1, 16 l' h/N).

Then `0 <= phi <= 1`, `phi = 0` on the slice 0, `phi` is constant on each used block, and `|phi(x)-phi(y)| <= (16l'/N) 1{x,y in D_g}` for every bond. Let `Good` be the event that `phi = 1` on the slices `N` and `-N`.

*Claim: `P(Good^c) <= C W 4^{-N/l'}` for `N >= 10l'`.* The proof is that of 7.3 with these changes. If a path from the slice 0 to the slice `N` visits `c(z)`, `z` good, for the first time at the point `y`, then its first step after this moment which does not stay in one used block starts at `y` or in the used block of `y`; both its end points are in `D_z`, so its cost is 1. For two different `z`
these steps can coincide only if the two points `y` are in the same block, and a block meets at most 4 cells. So the cost of the path is at least one quarter of the number of good points on the self-avoiding coarse path. The variables `kap(z)`, `kap(z')` are independent if `|a-a'| >= 8` or if the cyclic distance of `b,b'` is at least 9 (then the boxes `z+B_{3l+3}` are disjoint, as `8l' > 6l+6`),
so among `(n_1+1)/2` bad points of a coarse path with `n_1+1` points at least `(n_1+1)/510` are independent, and `eta^{1/510} <= 1/32`. With `a_* = floor((N-3l-3)/l') >= N/l'-6`, outside an event of probability `<= C W 4^{-N/l'}` every path to the slices `+-N` has a cost at least `(a_*+1)/8 >= N/(16l')`.

*The open system.* Take ports of strength 1 at the sites of `O` and at the sites of the slices `-N,0,N`, the potential `v`, and `f_a = phi(x(a))`. The proof in 7.4 gives, almost surely, `Q_S(f) <= C_3 W/N` with `C_3 = C_3(l,K_0)`.

*Dependence on one block.* For a used block `U` let `phi^U` be defined like `phi`, but with all `z` for which `z+B_{3l}` meets `U^+` regarded as not good. Then `phi^U` does not depend on the potentials on `U^+`, it is constant on used blocks, and `|phi-phi^U| <= C_l/N`: the two cost functions differ on at most `C_l` bonds, and an optimal path for the smaller one can be taken without repetitions, so
`h^U <= h <= h^U + C_l`. Let `M_U`, `M_U^o` be the shares of `U` for the data `phi`, `phi^U`. As `sum_{x in U} sum_j |S_xj|^2 <= 4`,

    M_U <= 2M_U^o + C_l N^{-2},     M_U^o <= 2M_U + C_l N^{-2}.                                      (8.7)

**8.5 Closing the blocks in random order.** Fix the set of active blocks. For a set `𝒜` of used blocks consider the system with the ports in the blocks of `𝒜` and the hard ports, in which the ports in the other used blocks are closed with the potentials `V_x` (independent, law `q_d`); `Q(𝒜)` is its energy for the data `phi`. (`phi` does not depend on the `V_x`, `x in O`. Almost surely all matrices are
invertible, by the argument of 6.3.) Let `𝒜_k` be a uniformly distributed random set of `k` used blocks, independent of everything else, and `e_k := E Q(𝒜_k)`. If `U` is chosen uniformly in `𝒜_k`, then `𝒜_k \ {U}` has the law of `𝒜_{k-1}`. By (8.3)

    e_{k-1} <= e_k + C_5 E[ (eps + 1/d + sum_{x in U} 1{|Z_x| > eps d}) M_U ].

Given everything except the potentials at the two outer neighbours of `x in U`, these two are independent and uniform on `[-1,1]`, and `phi^U` does not depend on them. So Lemma 13 and (8.7) give

    E[1{|Z_x| > eps d} M_U] <= 2E[1{|Z_x| > eps d} M_U^o] + C_l N^{-2} <= 2 omega(eps d) E[M_U^o] + C_l N^{-2} <= 4 omega(eps d) E[M_U] + C_l' N^{-2}.

As `phi` is constant on the blocks, `sum_{U in 𝒜_k} M_U <= 2Q(𝒜_k)`, so `E M_U <= (2/k) e_k`. Now choose first `eps` and then `d`, depending only on `C_5` and `omega`, that is only on `E_0`, such that `C_5(eps + 1/d + 16 omega(eps d)) <= 1/4`; this fixes also `p`, `l`, `K_0`. Then

    e_{k-1} <= (1 + 1/(2k)) e_k + C N^{-2}.

Since `prod_{i<=k}(1+1/(2i)) <= 2 k^{1/2}` and `n <= NW`, `e_n <= C_3W/N`,

    e_0 <= 2n^{1/2} e_n + C N^{-2} * 2 n^{3/2} <= C W^{3/2} N^{-1/2}.                                    (8.8)

**8.6 End of the proof.** `e_0` is the mean energy of the system with the original potential `V` and the hard ports only. On `Good`, `sum_{x in slice 0} sum_{u in slices +-N}|G^abs(x,u)|^2 <= Q/4`; always it is at most `W/4`, because `S` is unitary. So for `N >= max(10l', l' log W)`

    E sum_{x in slice 0} sum_{u in slices +-N} |G^abs(x,u)|^2 <= e_0/4 + (W/4) P(Good^c) <= C W^{3/2}N^{-1/2}.

With 6.4 and 6.5 (which use only (L) and such an inequality) we get `E|G_Lambda(x,u;E)|^s <= C W^2 (W^{3/2}N^{-1/2})^{s/2}` and `b_{N,W}(E) <= C W^5 W^{3s/4} N^{-s/4}` for all `E in I`, `W >= W_0`. For `N := ceil(C' W^{3+20/s})`, `C'` large, this is at most 1/2, and `gamma_W(E) >= log 2/(s(N+1)) >= c W^{-3-20/s}` by (3.4). For the finitely many widths `3 <= W < W_0` the exponent has a positive
lower bound on `I` (proof of Part 3 of Theorem A). QED

*Remarks.* (0) *A condition near the energy only.* `H - E = A + (V - a) - (E - a)`. Apply Theorem E with `E_0 = 1` to the law of `V - a` and the energy `E - a`, `|E - a| <= 1`, and put `d_1 := d_*(1)`, an absolute constant. So: if (L) holds and `rho` is bounded below by a positive constant on `[E_1 - d_1, E_1 + d_1]`, then
`gamma_W(E) >= c W^{-3-20/s}` for all `W >= 3` and `|E - E_1| <= 1`, with `c > 0` depending on the law and on `E_1`. In particular `d_*(E_0) = E_0 + d_1` is admissible. (1) Theorem D is a special case of Theorem E, with a better power of `W` and a much shorter proof. (2) What is used about the law: with positive probability a site has a Cauchy law truncated at a large distance `d(E_0)`. The probability may be very small, so laws are allowed which are concentrated near 0 up to rare large values. A law with support in `[-h,h]` is covered only if `h >= d_*(E_0)`; the uniform law
with a small `h` is not covered. (3) *Where the method stops.* The proof uses the special law only through the inequality "mean energy after closing a block minus energy before `<= theta` times the mean share of the block", with a small `theta`, for an arbitrary environment; `theta < 1/2` would be enough, because then
`e_0 <= C n^{2 theta} W/N + C n^{1+2 theta} N^{-2}` still tends to 0 like a power of `N`. For a general density one can try blocks of ports in the middle of a large ball with random potentials, but I have no proof of such an inequality. It is false without disorder, where the energy really increases from order `W/N` to order `W`.

---

## 9. Judgement of the proposed deduction, and what is and is not settled

**9.1 The deduction "planar fixed-energy decay on tori => decay on the cylinder uniformly in W => gamma_W >= c", read as a hostile referee.** No step fails. The points where it could have failed, and the place where each is settled:

1. *Does the constant of the finite-volume criterion see the width?* No. It is built from `C_s` and `D_s` (Lemmas 1-3), which depend on `(K, beta, M_beta, s)` only and hold on every finite graph, and from the number `4(2R+1)` of boundary bonds of the planar box. This needs a law with
   a finite absolute moment of some order (condition (L)); the density alone is not enough for the decoupling lemma as it is proved here.
2. *Does the square sit in the cylinder?* For `W >= 2R+2` the box is an induced subgraph. For `W = 2R+2` two of the outer neighbours coincide, but the pairs (inner site, outer neighbour) are still in one-to-one correspondence, and only the pairs are counted (proof of A.1). For `W = 2R+1` the statement is false (the columns `R`, `-R` are neighbours).
3. *Torus versus box.* The hypothesis is about tori, the criterion about a box with Dirichlet condition. The passage (proof of A.4) costs a factor of order `R` and uses only Lemma 1 for the box; the decay at the distance `R` compensates every power of `R`. The exponent of the moment must be lowered to `s <= q/2`.
4. *From decay to the exponent.* What is needed is the `W`-th singular value of the transfer matrix, not only the norm of a Green function block. The proof of Lemma 6 uses the blocks at the slices 0 AND 1, a `W`-dimensional space of initial data on which the transfer matrix expands, and the max-min principle. The resolvent of a half-cylinder
   at a real energy is avoided; finite cylinders `[-2n,3n]` are used instead, and the iteration never comes near their ends (Lemma 5). Convergence in probability is enough because the limit `gamma_W(E)` exists almost surely and is not random.
5. *Identification with the least non-negative exponent.* `T_j` is symplectic, so `gamma_{W+1} = -gamma_W` and `gamma_W >= 0` is the smallest non-negative one (Section 1).
6. *Small widths.* `3 <= W < 2R+2` is not covered by the criterion with the planar box. Here positivity at a fixed width is needed (Goldsheid-Margulis; hypotheses checked in Section 4).
7. *Uniformity in E.* Not a consequence of the quoted theorems (their constants may vary with `E`), but it follows from the continuity of the one-box criterion (Lemma 8).
8. *Free edges.* The deduction does not cover the strip with free edges: near an edge the relevant cell is a half-box, about which the planar theorems say nothing.

**9.2 What is settled.**

* Conditionally (Theorem B): for the laws and energies B1 to B5 the answer to P308 is yes, in the stronger form `inf_W gamma_W(E) > 0`. This rests on the quoted planar theorems. B1 has the strongest status: the source states that Theorem 1 is formally verified, and the formal statement is registered (PALOMAR-2026-12-24-000232); I read the
  statement and the registry entry, I did not build the formal proof. For B2 there is a public formal development of a different statement (dynamical localization). For B3 there is no formal proof of Theorem 10.1. None is refereed.
* Unconditionally (Theorems C, D and E): for the laws `kappa C + Y`, and for all bounded densities with a finite absolute moment of some order which are bounded below by a positive constant on every bounded interval, the answer is yes: `gamma_W(E) >= c W^{-C}`, at every real energy, with `C = 3 + 20/s` and `s = s(beta)`. The Gaussian law of every variance is included.

**9.3 What is not settled.**

* **General bounded densities.** The question is asked for every bounded density. A law with compact support is covered unconditionally only if its density is bounded below on the large interval `[-d_*(E_0),d_*(E_0)]` (Theorem E). The uniform law on `[-h,h]` with small `h` is covered only through B3, and other densities with small support are not covered at all. So P308, as it is stated, is not solved. What is open for general densities with (L) is weak or moderate disorder at energies inside the spectrum, away from the outer edges (Section 5a). Remark (3) at the end of Section 8 says where the method stops.
* **Bernoulli laws** and other singular laws: not covered; Lemma 1 already needs a density.
* For Theorem B: explicit dependence of the lower bound on the disorder; a bound uniform in the law.
* For Theorems C, D and E: the exponent is not optimal, and a bound independent of `W` (which is expected) is not proved.
* Y. Shmalo and S. Sodin announced a bound `c/W` for Gaussian potentials, uniform in the energy (Zenodo, doi:10.5281/zenodo.25156700, 13 December 2026, files with restricted access). The record was removed by its owner on 24 December 2026; the public page gives the reason "Retraction/Withdrawal of a record" (viewed on 29 December 2026). Nothing here uses it.
* Earlier bounds for densities with a condition from below: I. Binder, M. Goldstein, M. Voda, arXiv:1310.0514, localization length at most `exp(CW^2)` on the strip.

## 10. Changes after the audits

1. Corollary to Lemma 11 (7.2, used again in 8.4): the observation constant depends on `E` also through the sites with a port. Repaired by `kap <= (1+|E|) kap^0(chi,tau)`; only the constant `K_0` changes.
2. Credits added (Sections 0, 6 and 7.2), and the inputs (B4) and (B5).
3. Section 5a added: large disorder, large energy and the outer edges need no planar input.
4. Theorem E: the condition on the density is needed near the energy only (remark (0) after its proof).
5. Outside results listed completely in Section 0; the sentence on the announcement of Shmalo and Sodin now has a source.

