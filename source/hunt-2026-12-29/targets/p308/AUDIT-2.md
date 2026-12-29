*Written by an independent AI agent (Grok Bot using Grok Build) for the version before the corrections, sha256 `30d8c9b90b14f7332f44f579ed2aedd42bbaf4b3abc013985219b2e1c0036892`; line numbers refer to that version. The required corrections are carried out in `RESULT.md` in this folder (its Section 10 lists them). No human has checked the proof or this report.*

# Referee report on `RESULT.md` (P308), second half: Sections 7, 8 and 9

Date: 29 December 2026. Text checked: `RESULT.md`, 787 lines, sha256 `30d8c9b90b14f7332f44f579ed2aedd42bbaf4b3abc013985219b2e1c0036892`
(hash verified). Line numbers refer to this file. Sections 1, 2, 3, 4 and 6 were read as far as Sections 7 and 8 use
them. Every step of Sections 7 and 8 was derived again line by line, several times; the numerical tests use my own code (not included here).

## Summary

* **Theorem D: VALID WITH MINOR FIXES. Theorem E: VALID WITH MINOR FIXES.** I found no gap in inequality (8.3), in Lemma 13, in the conditioning,
  in the random order, or in the dependence of the constants on `W` and `N`. The exponents `1 + 10/s` and `3 + 20/s` are what the proof gives.
* **One wrong statement in a proof** (step 11 below; line 524, used again in 8.4, line 709). The observation constant `kap` is treated as a function of
  the potentials minus `E` at the sites *without* port. It also depends on `E` through the sites *with* a port. The repair takes two lines and
  changes only the constant `K_0` by the factor `1 + max_I |E|`.
* **Attribution is incomplete** (step 41). The manuscript credits only Lemma 11 to the OpenAI planar manuscript. The ports, the scattering
  matrix, the energy, the comparison when a port is closed, the smoothly truncated Cauchy law and the 0-1 path cost are also there.
* **The statement about the Shmalo-Sodin note** ("withdrawn on 24 December 2026", line 787) has no source, and I could not confirm it. If that note is
  correct, it is much stronger than Theorem E for the Gaussian law.
* **P308 as posed is not solved**, and the manuscript says so. It asks for all bounded densities; Theorems D and E cover a natural subclass, which
  contains the Gaussian law of every variance at every real energy.
* **A free improvement.** The shift `V -> V - a`, `E -> E - a` turns Theorem E into a condition near the energy only (remark at the end of Section 2).

---

## 1. Claims as stated

Model: `H = A + V` on `Z x (Z/WZ)`, `A` = adjacency matrix, `V_x` i.i.d. with density `rho <= K`; `gamma_W(E)` = smallest non-negative Lyapunov exponent.
Condition (L): `rho` is bounded and `E|V|^beta < infinity` for some `beta in (0,1]`. `s_0 = min(1/4, beta/9)`, `0 < s <= min(s_0, 1/8)`.

* **Theorem D** (lines 480-489). (L) and `rho(v) >= c_0/(1+v^2)` for almost every `v`. Then for every compact set `I` of energies there is
  `c(rho,I) > 0` with `gamma_W(E) >= c W^{-1-10/s}` for all `W >= 3`, `E in I`.
* **Theorem E** (lines 582-592). There is a non-decreasing function `d_*`, independent of the law, such that: if (L) holds and
  `ess inf_{|v| <= d_*(E_0)} rho > 0`, then `gamma_W(E) >= c(rho,E_0) W^{-3-20/s}` for all `W >= 3`, `|E| <= E_0`. In particular this holds on
  every compact set of energies if `rho` is bounded below by a positive constant on every bounded interval.
* **Section 9**: general bounded densities, in particular laws with small support, are not settled unconditionally; Bernoulli laws are not covered;
  the exponent is not optimal.

## 2. Do they answer the question

**The question.** The sheet asks for a "polynomial-in-W lower bound for Lyapunov exponents of the Anderson model on a strip". The source is Bourgain,
arXiv:1305.0176v1 (1 May 2013). There `H = lambda V + Delta` on `Z x Z_W` with periodic boundary conditions, `V` i.i.d. "with bounded density distribution"; no
condition on the support or the tail. The best bound there is `C^{-W (log W)^4}` (Corollary 6).

**Same model?** Yes: periodic strip, adjacency matrix, coupling constant absorbed in the density, smallest non-negative exponent, fixed disorder.

**Laws covered.**

| law | covered? |
|---|---|
| Gaussian, every variance and mean; Laplace, logistic, Student t with any number `nu > 0` of degrees of freedom | yes, every real energy (Theorem E). For the Gaussian law `s = 1/9` is allowed, so the exponent is 183 |
| bounded densities with `rho >= c_0/(1+v^2)` and some finite moment (then necessarily `beta < 1`) | yes, exponent `1 + 10/s` (Theorem D) |
| uniform law on `[-h,h]` | only if `h >= d_*(E_0)`, a large number that is not explicit |
| uniform law with small `h`; every density that vanishes on part of `[-d_*,d_*]`, for example two separated bumps | no |
| one-sided densities, for example the exponential law | not by the text; for large energies by the remark below |
| bounded densities without any finite absolute moment | no |
| Bernoulli and other singular laws | no (they are also outside the question) |

**Energies.** All real energies, locally uniformly. Not uniformly on R: `d_*` and the constant depend on `E_0`.

**Widths.** All `W >= 3`. For `W >= W_0(rho,E_0)` by the new argument; for the finitely many `3 <= W < W_0` by the Goldsheid-Margulis theorem. The constant
`c(rho,I)` is not effective in either range (compactness argument for `K_0`, step 11; positivity without a rate for `W < W_0`). The manuscript says this for `d_*` only.

**Conclusion.** The answer is "yes" for a natural and large subclass of Bourgain's class. The question for *every* bounded density stays open, and the manuscript
says so correctly (lines 33-37 and 783).

**Remark (a sharper statement at no cost).** `H - E = A + (V - a) - (E - a)`. Apply Theorem E as stated to the law of `V - a` and the energy `E - a`, `|E - a| <= 1`. With the
number `d_1 := d_*(1)`, which depends on nothing, the condition becomes `ess inf{rho(v) : |v - a| <= d_1} > 0`. So: *if (L) holds and `rho` is bounded below on
`[E_1 - d_1, E_1 + d_1]`, then the bound holds for `|E - E_1| <= 1`.* Consequences: `d_*(E_0) = E_0 + d_1` is admissible; the exponential law is covered for all `E >= d_1`; the uniform
law on `[-h,h]` is covered for `|E| <= h - d_1`. The author may want to state the theorem in this form.

---

## 3. Step-by-step check

### A. What Sections 7 and 8 take from the earlier sections

1. **Lemmas 1-4 (a priori bound, decoupling, one step). OK as used.** The constants `C_s`, `D_s`, `C~` depend on `(K, beta, M_beta, s)` only. They do not
   depend on the graph, on `W`, `N` or `E`.
2. **Quasi-one-dimensional criterion (3.4), Lemmas 5 and 6. OK.** For the cell `[-N,N] x Z_W` there are `2W` boundary pairs, the iteration stays inside
   `[-2n,3n]`, and the max-min principle gives the `W`-th singular value. (3.3) and (4.1) were tested (T7).
3. **Lemma 9 (closing a port with an exact Cauchy value). OK.** The defect is `m (f_a - weighted mean)^2 >= 0`. Tested (T1).
4. **Lemma 10 and 6.4, inequality (6.3). OK.** Tested: largest ratio left/right 0.81.
5. **6.5. OK.** With `s <= 1/8` one has `2 tau <= 8/15 < 1`; the passage from `E sum |G^abs|^2 <= C W/N` to `b_{N,W}(E) <= C W^5 (W/N)^{s/2}` uses only (L).

### B. Section 7 (Theorem D)

6. **7.1, single-site ports and the mixture. OK.** `p = pi c_0 <= 1/2`, `rho_1` is a bounded density, `(chi_x, C_x, Y_x)` are independent, `V` has the density `rho`.
7. **Lemma 11 (a), choice of the radius. OK.** The number of steps is `J >= l/(m+1) - 1`; growth `exp(c l^{1/4})` against at most `(6l+3)^2` points.
8. **Lemma 11 (b), counting. OK.** The path from `x` to an observed zero stays in the square `B_r`. The `l^1`-ball of radius `m+2` has `2m^2+10m+13 <= 25 m^2`
   points. The equations at the points of `Z'` are non-trivial and involve disjoint sets of coordinates. So `dim L = m' - k < p'`.
9. **Lemma 11 (c), null set. OK.** Smooth image of an open subset of a space of dimension `< p'`; finitely many patterns `(P, r, Z')`. The exceptional set is
   a null set for Lebesgue measure and does not depend on `E` when it is written in the variables `Y_x - E`.
10. **Probability of (Net). OK.** At least `m^2 >= l^{1/2}` sites in the ball of radius `m`.
11. **Corollary to Lemma 11 (lines 523-525). ERROR, minor; the statement of the Corollary is true.** The text says: "Now `kap` is a function `kap(chi,tau)` of `chi` and
    `tau_x = Y_x - E`, `chi_x = 0`." This is false. At a site `x in O` one has `v_x = 0`, so the diagonal entry of `A + v - E` in (7.2) is `-E`; the vectors `u` in (7.2) are arbitrary and need not
    vanish on `O`. So `kap` also depends on `E` directly, and the argument "one fixed function of `(chi,tau)`, a compact family of densities of `tau`" does not
    apply to it. Test T6: for fixed `(chi,tau)` the number `kap` changes with `E` by factors up to 5.5.
    *Repair.* Let `kap^0(chi,tau)` be the constant in (7.2) for the operator with the diagonal `tau_x` outside `O` and `0` on `O`. Since
    `||(A+tau)u|| <= ||(A+v-E)u|| + |E| ||u||_{l^2(O)}`, one gets `kap <= (1+|E|) kap^0(chi,tau)`. For `u = 0` on `O` the two operators agree, so Lemma 11 gives `kap^0 < infinity` for
    almost every `tau`, for every `chi` with (Net). Now the compactness argument of the text applies to `kap^0`; put `K_0 = (1 + max_I |E|) K_0'`. Nothing else changes.
12. **7.3, geometry. OK.** Injectivity of `z + B_{3l+1}` for `W >= 6l+3`; a cell with its neighbours lies in `D_z`; the last, shorter cell at the seam does no harm.
13. **7.3, probability of `Good`. OK.** The coarse path stays in admissible columns. The step made at the first visit to a good cell has cost 1, and different
    cells give different steps. A box meets at most `13 * 15 = 195 <= 225` others, so `(n+1)/450` independent bad events are available; `W` starting points, `4^n` paths,
    `2^{n+1}` subsets; the sum converges and `N >= 8l` is what the last inequality needs. Tested on random configurations (T10).
14. **7.3, cut-off function. OK.** `phi` depends on `chi` and on `Y_x`, `chi_x = 0`, only. It does not depend on the values `C_x` that are used later for the closing.
15. **7.4, open system on `Good`. OK.** Multiplicity `7 * 8 = 56`; `1008 K_0^2 <= (32 K_0)^2`; `||B||_HS^2 <= 192 l^2 W/N`. The transposition argument uses that `Gc` is symmetric.
16. **7.4, complement of `Good`, and (7.4). OK.** Here unitarity gives `Q <= |P|/2 <= 4NW`; `N >= max(8l, l log W)` is enough.
17. **7.5, closing. OK.** Conditionally on `(chi,Y)` the variables `C_x`, `x in O`, are independent standard Cauchy variables and `phi` is fixed. So Lemma 9 applies at each step for any order. All
    matrices are invertible almost surely.
18. **7.5, choice of `N`. OK.** `C_2` depends on `rho` and `I`, not on `W` or `N`. `N = ceil((2C_2)^{2/s} W^{1+10/s})` gives `b <= 1/2` and the stated exponent.

### C. Section 8 (Theorem E)

19. **8.1, formulas for one port, (8.1), (8.2). OK.** Derived again; the cross term uses `sum_{k != a} conj(S_jk) S_ak = -b conj(S_ja)`. Tested to `2 * 10^-14` (T1).
20. **Lemma 12, error from truncating the Cauchy law. OK.** (i) The mean of `chi_d w` is a difference quotient of the Cauchy transform of the cut-off function. It is bounded up to the real axis; the
    cases `|Z-i| >= 1` and `< 1` are both needed and both treated. (ii) On `|t| >= d`, `|Z| <= eps d`: `|t-Z| >= |t|/2`, `|w| <= 2(1+|Z|)`, `m|w|^2 <= 16|Z|`, `P(|t| >= d) <= 1/d`. The constants depend on
    the cut-off function only. Tested (T2).
21. **(8.3), part (a), shares under exact closing. OK.** `E_P M' <= M_U` because `sum_{y in U} p_y <= m`. This holds at every later stage inside the block, so the share is a supermartingale.
22. **(8.3), part (b). OK.** `N_d^4 (E_{q_d} Q(t) - Q) = E_P[Q(t)-Q] - E_P[(1 - prod chi_d)(Q(t)-Q)]`. The first term is `<= 0` by Lemma 9. In the expansion over non-empty sets `S` a site `x in S` is closed first, so
    only `Z_x` of the *original* system occurs. A later change is bounded by `C E_P[cb(t_x) M']`: the weights of the other variables are in `[0,1]`, Lemma 12(i) bounds the conditional mean of the change,
    and (a) bounds the later shares. No absolute value is taken inside a conditional mean where only the mean is bounded. Tested with arbitrary unitary `S` (T3).
23. **Lemma 13, reduction, (F1)-(F4), (8.4), (8.5). OK.** `|zeta_0| <= E_0 + 3` uses that `x', x''` carry ports of strength 1. (8.5) is the identity `-Im<z,Dz> = ||Y^T z||^2`. `beta_u` does not depend on
    the source `j`, and the weights `(f_j - f_U)^2` do not depend on `t_1, t_2`. Tested on cylinders with entries of very different size (T9).
24. **Lemma 13, Step 1 (three cases). OK.** If `|L| > 2 max|a_i|` then `|Z_x| <= E_0 + 12 + 8/|L|`, so `|L| <= 16/lambda`.
25. **Lemma 13, Step 2 (one resonant neighbour). OK.** `|zeta_1| <= 3R`; the pole of `R_u` has the distance `T >= |kh/zeta_1|^2` from the real axis, while the set `J` where `|Z_x| > lambda` has the length
    `<= 4|kh|^2/lambda`. For `T <= 1` the integral over `J` is compared with an interval of length `T` inside `[-1,1]`; for `T > 1` one needs `|kh| <= 6`, which follows from (F2) with the vector `(1, -L/a_2)`.
    Both cases give `C R^6/lambda`.
26. **Lemma 13, Step 3(a) (both neighbours resonant, upper bound). OK.** The only small mode is `e_1 - e_2`; `sum_u |beta_u^T z|^2 <= -Im Del`; the integral over `s` of `Im <e_-,(s+B^1)^{-1}e_->` is `<= pi`.
    The Jacobian 2 is included.
27. **Lemma 13, Step 3(b) (lower bound). OK.** `P_u` is affine in each variable. The coefficients give `|alpha_u|` and, because `|k_i| >= 1/2`, also `|e_1|, |e_2|`. The square stays in a fixed compact set.
28. **Conclusion of Lemma 13. OK.** `omega(lambda) = C lambda^{-1/7}`, `C` depends on `E_0` only: not on `W`, `N`, on the other ports, or on the other potentials.
29. **8.4, choice of the 2 x 2 blocks and the mixture on `R^12`. OK.** The sets `U^+` (12 sites) are pairwise disjoint, also across the seam. `q_d` and the uniform law on `[-1,1]` live inside `[-2d,2d]`, `d_* = 2d`. The complementary
    density on `R^12` is not a product; only a joint density is needed.
30. **8.4, observation for blocks. OK after the repair of step 11** (the same sentence is used: "So, as in 7.2", line 709). Lemma 11 needs only a joint density outside `O`. An active block that is not used has `v = V` there, which
    is consistent. For fixed `l` finitely many positions of the box relative to the block lattice, the seam and the slice 0 occur, so `K_0` does not depend on `W`, `N`.
31. **8.4, cut-off function constant on blocks. OK.** The first step after the first visit that leaves the used block has cost 1. At most 4 cells share such a step, hence the factor 1/4. Independence: `15 * 17 = 255`, so `(n_1+1)/510`, and
    `8l' > 6l+6` for `l >= 20`. The final inequality needs `N >= 10l'`. Tested (T10).
32. **8.4, open system. OK.** The gradient bound for `phi` holds always, so `Q_S(f) <= C_3 W/N` almost surely, not only on `Good`.
33. **8.4, dependence of `phi` on one block, (8.7). OK.** `phi^U` does not depend on the 12 potentials on `U^+`; the two cost functions differ on at most `C_l` bonds; `|phi - phi^U| <= C_l/N`.
34. **8.5, conditional laws after some ports have been closed. OK. This was the point I tried hardest to break.** The set of active blocks is fixed first. Given it, the values used to close the blocks are independent of `phi`, of `v`, of the
    random set `𝒜_k` and of `U`. So at every stage the four values of the block that is closed next still have the product law `q_d`, and the two outer neighbours `t_1, t_2` are still independent and
    uniform on `[-1,1]` given everything else. No conditioning on a "good" environment is made anywhere; the bad event `|Z_x| > eps d` is only weighted.
35. **8.5, random order. OK.** `sum_{U in 𝒜_k} M_U <= 2Q(𝒜_k)` because `phi` is constant on blocks, so the mean share of a uniformly chosen block is `<= (2/k) e_k`. The loss per closing is `<= (1/(2k)) e_k + C N^{-2}`.
36. **8.5, order of the choices. OK, no circularity.** `eps`, then `d`: depend on `C_5` and `omega`, so on `E_0` only. Then `p`, `l`, `K_0`, `W_0` (depend on the law). The constants `C_l`, `K_0` enter only `C_3` and the term `C N^{-2}`, never the
    relative loss `1/(2k)`. This is essential, because `l` depends on `d`.
37. **(8.8). OK.** `prod_{i<=k}(1+1/(2i)) <= 2k^{1/2}`, `n <= NW`: `e_0 <= C W^{3/2} N^{-1/2}`; both terms have this size.
38. **8.6, final choice of `N`. OK.** `b <= C W^{5+3s/4} N^{-s/4}`, so `N = ceil(C' W^{3+20/s})` and `gamma_W >= c W^{-3-20/s}`.
39. **Small widths and local uniformity in `E`. OK.** The quotation from Macera-Sodin, arXiv:2110.00097v2, is accurate: assumptions (A), (B), (C) and "for any E in R, gamma_1(E) > ... > gamma_W(E) > 0". (A) follows from the finite moment. (B) holds because the
    hopping blocks are 1. (C): the support of a law with a density has two different points, so differences of the diagonal blocks contain multiples of `e_i e_i^T`; irreducibility holds because the cycle is connected, also for `W = 3`.
    Positivity at each energy becomes a uniform bound on a compact set by Lemma 7 (criterion at a fixed width), Lemma 8 (continuity in `E`) and a finite cover. `W_0` depends on `(rho, I)` only, so only finitely many widths
    are concerned. For `W >= W_0` the constants of steps 11, 28 and 36 are uniform for `E in I`.
40. **Remarks after Theorem E (lines 754-756). OK.** A relative loss `theta < 1/2` would be enough, as stated.

### D. Section 9 and attribution

41. **Attribution. GAP in the credits, no effect on validity.** `RESULT.md` credits Lemma 11 to the OpenAI manuscript *Pure-Point Spectrum for the Two-Dimensional Anderson Model at Every Positive Disorder* (openai/math, family 261, 23 September 2026), its
    Lemma 8.1. The same manuscript also contains:
    * ports, scattering matrix, Ward identity: its Lemma 3.1; the energy `Q_S` and the share `M_a`: its (3.4);
    * closing a port and `E Q(S_z) <= Q(S) + 2|mu| M_a`: its Lemmas 3.2 and 3.3 (Lemma 9 here is the case `mu = 0`);
    * a port with a smoothly truncated Cauchy law and `|mu| <= C`: its Lemma 3.4 (compare Lemma 12);
    * "cost one to nearest-neighbor edges whose endpoints both belong to counted good cores": its Proposition 8.2 (compare 7.3 and 8.4).

    New here, as far as I can see: the use for the strip through (3.4), the bound `W/N` for the open system, blocks of four ports with Lemma 13, the reduction (8.3), and the random order with a constant relative loss.
42. **Section 9, scope. OK.** The list of what is not settled is accurate. The remark on the formal status of (B1) and (B2) (lines 777-778) agrees with the Hexagon pages of the two sources (viewed on 29 December 2026); I did not check the formal proofs.
43. **"Withdrawn on 24 December 2026" (line 787). NOT VERIFIED.** See Section 5. The sentence needs a source with a date of access, and the text should say what the abstract claims.

### E. Extreme configurations

| configuration | where it is handled | result |
|---|---|---|
| very large Green function entry, `Im Z_x` tiny | (8.1): `m |w|^2 = Im Z |t+i|^2/|t-Z|^2` has mean 1 for every `Z`; Lemma 12, (8.3) | no loss of uniformity; T2, T3 |
| `|Z_x|` larger than the truncation `d` | not excluded, weighted by `M_U`; Lemma 13 | T4, T4b, T11, T12 |
| outer neighbours almost decoupled from `x` (`kh -> 0`) | Step 2: the resonance is narrow, but `|J| <= C R^2 T/lambda` is still small relative to its width `T` | T9 |
| two undamped, nearly degenerate outer neighbours | Step 3 (mode `e_1 - e_2`) | this is where the search finds the largest fractions; still decaying |
| energy far outside the spectrum | constants depend on `E_0` only | T5 with `E = 5`: the energy decreases from `10^-3` to `<= 1.5 * 10^-5` |
| `W = 3` | not by the block argument (`W >= W_0`), only by Goldsheid-Margulis | T8: positive |
| density very small far out | `p(d,rho)` is very small, so `l`, `K_0`, `W_0`, `C'` are very large, but finite and independent of `W`, `N` | only the constant suffers |
| no disorder except on the 12 sites of each `U^+` | the closing step needs only the two outer neighbours; the observation lemma needs the disorder | T5 with `sigma = 0`; T6 (B') shows that observation fails without disorder |

### F. Dependence of the constants

| constant | depends on | not on |
|---|---|---|
| `C` in Lemma 12, `C_5` in (8.3) | cut-off function | everything else |
| `omega` (Lemma 13), `eps`, `d`, `d_*` | `E_0` | law, `W`, `N` |
| `p`, `l`, `K_0`, `C_3`, `C_l`, `W_0` | law, `E_0` | `W`, `N` |
| `C_s`, `D_s`, `C~` | `K, beta, M_beta, s` | `E`, `W`, `N` |
| `P(Good^c)` | `C W 4^{-N/l'}` (explicit in `W`, `N`) | |

---

## 4. Computations (tests with my own code, not proofs)

| test | what was tested | result |
|---|---|---|
| T1 | unitarity, Lemma 9, (6.1), (8.1), (8.2), `|X| <= V_a`, (6.3); 200 random cylinders | identities to `2 * 10^-14`; (6.3): largest ratio 0.806 |
| T2 | Lemma 12, search over `Z` and `d >= 1` | `sup |E_P[chi_d w]|` about 0.656; constant in (i) about 4.6, in (ii) about 1.7 |
| T3 | (8.3) for arbitrary symmetric unitary `S` with narrow and degenerate resonances; 3 x 6000 environments and local search | largest value of `(E_{q_d}Q - Q)/(M_U b)`, `b = min(1, max|Z_x|/d) + 1/d`: 0.86. With the exact Cauchy law `<= 0.025` (should be `<= 0`; sampling error) |
| T4, T4b, T11, T12 | Lemma 13, adversarial search (CMA-ES) over environments more general than the lattice | table below |
| T5 | the whole closing chain of 8.5 in random order, all blocks active | table below |
| T6 | Lemma 11 and its Corollary | `kap` depends on `E` for fixed `(chi,tau)` (factors up to 5.1 at `E = 8`, 5.5 at `E = 6`); the bound `kap <= (1+|E|) kap^0` held in all samples; `kap` finite when the observation set is dense enough, numerically infinite for a non-random potential |
| T7 | (3.3), (4.1), 4000 samples | `sigma_W N_n d_n >= 1.75` (needed 1); ratio in (4.1) at most 0.855 (needed 1) |
| T8 | `gamma_W` by QR, Gaussian law, `sigma = 1`, `E = 0` | 0.094, 0.077, 0.051, 0.042, 0.030, 0.024 for `W = 3, 4, 6, 8, 12, 16`; so `W gamma_W` is between 0.28 and 0.39. At `E = 8`: about 1.74 for all these `W` |
| T9 | all identities and inequalities inside the proof of Lemma 13; 3000 cylinders `W = 8`, `N = 6`, potentials from `10^-3` to `10^2.5` | identities to `6 * 10^-14`; no violation of an inequality |
| T10 | combinatorics of the cut-off functions of 7.3 and 8.4; 120 random configurations | all checks passed (cost bound, constancy on blocks, support of the gradient, `h^U <= h <= h^U + C_l`) |

**Lemma 13.** Largest fraction of the integral of `M_U` that was found on `{|Z_x| > lambda}`:

| `lambda` | 10 | 30 | 100 | 300 | 1000 | 3000 | 10^4 | 3*10^4 | 10^5 |
|---|---|---|---|---|---|---|---|---|---|
| largest fraction found | 0.957 | 0.715 | 0.304 | 0.163 | 0.069 | 0.0269 | 0.0082 | 0.0028 | 0.0002 |
| `lambda` times fraction | 9.6 | 21 | 30 | 49 | 69 | 81 | 82 | 84 | 21 |

(Largest value over all searches, energies `|E| <= 2` to `8`. The searches for `lambda >= 3000` are less thorough, and the last one had probably not converged.)

The extremal environments have two nearly undamped and nearly degenerate outer neighbours whose resonance sits at a corner of the square `[-1,1]^2`; this is the case of Step 3. The author's own search had 0.19, 0.029, 0.005 for `lambda = 30, 100, 300`;
the true supremum is much larger than these values. The best values still decrease; from `lambda = 1000` on they look like a constant (about 80) divided by `lambda`. Lemma 13 claims only the rate `lambda^{-1/7}`. No contradiction.

**Closing chain.** `W = 10`, `N = 13`, 8 blocks, 4000 samples; background potential Gaussian with standard deviation `sigma`. Entries: `e_0/e_n` and, in brackets, the largest relative loss `theta_k = (e_{k-1}-e_k)/((2/k)e_k)`; the proof needs `theta_k <= 1/4`.

| `d` | `sigma=1, E=0` | `sigma=0, E=0.3` | `sigma=0.3, E=2` |
|---|---|---|---|
| 1 | 0.990 (+0.010) | 1.036 (+0.037) | 1.091 (+0.075) |
| 3 | 0.914 (-0.008) | 0.947 (-0.005) | 0.942 (-0.007) |
| 10 | 0.881 (-0.009) | 0.913 (-0.007) | 0.870 (-0.011) |
| 100 | 0.867 (-0.011) | 0.903 (-0.007) | 0.849 (-0.012) |
| exact Cauchy | 0.868 (-0.011) | 0.900 (-0.007) | 0.845 (-0.012) |

A larger cylinder (`W = 20`, `N = 28`, 40 blocks, 250 samples, `sigma = 0.3`, `E = 2`) gives 1.099 (+0.153), 0.876 (+0.009), 0.768 (-0.008) for `d = 1, 3, 30`. So a truncation at `d = 1` really costs energy, and the cost disappears for large `d`, as the proof says.

**Limits of these tests.** They are floating-point experiments on small systems. They could have refuted an identity or an inequality with a moderate constant; they did not. They say nothing about the size of the constants for the values of `l` and `W_0` that the proof uses.

---

## 5. Literature

**Read in full text (at the places used).**

* J. Bourgain, arXiv:1305.0176v1 (1 May 2013): bounded density, periodic strip, `C^{-W (log W)^4}`; "one could again conjecture that a powerlike behavior is the true answer".
* I. Binder, M. Goldstein, M. Voda, *On fluctuations and localization length for the Anderson model on a strip*, arXiv:1310.0514v2 (4 May 2014): bounded density "with considerable tails", localization length at most `exp(CW^2)`. They
  write that variance bounds "can lead to polynomial bounds", but "we only manage to obtain exponential bounds". This is the closest earlier result for densities with a condition from below. It should be cited.
* The same authors, arXiv:1408.0538v1 (3 August 2014): lower bound for the *sum* of the non-negative exponents. They call Bourgain's bound the best known one for `gamma_W` and expect the order `W^{-1}`.
* D. Macera, S. Sodin, arXiv:2110.00097v2 (17 April 2022): source of the quotation on simplicity of the spectrum; accurate.
* R. Drogin, arXiv:2508.05802v2 (27 August 2025), introduction: polynomial localization length on the strip is listed as a conjecture; best bound due to Bourgain.
* R. Drogin, arXiv:2608.22543v1 (23 August 2026), Theorem 1.2: all gaps between exponents are `>= c(E)/W` when the diagonal blocks are full GOE matrices. The strip has diagonal random blocks, so this does not apply.
* The OpenAI manuscript named in step 41: see there.

**Abstract only.** H. Schulz-Baldes, math-ph/0405018v1 (7 May 2004): small coupling, not uniform in the width. The following give polynomial localization lengths for Gaussian band matrices or full Gaussian blocks:
J. Schenker, arXiv:0809.4405v2 (7 January 2009); N. Chen, C. Smart, arXiv:2206.06439v1 (13 June 2022); G. Cipolloni, R. Peled, J. Schenker, J. Shapiro, arXiv:2206.05545v2 (5 July 2022); M. Goldstein, arXiv:2210.04346v1 (9 October 2022);
J. Yin, arXiv:2611.09776v1 (6 November 2026). Bourgain remarks that Schenker's method has no easy extension to diagonal disorder. L. Li, arXiv:2010.05900v3 (27 July 2026): polynomial bound for the Lorentz mirror model on a cylinder.

**Announcements that cannot be checked.**

* Y. Shmalo, S. Sodin, *An inverse-width lower bound for the least Lyapunov exponent of the Gaussian Anderson strip*, Zenodo, doi:10.5281/zenodo.25156700 (13 December 2026). The files are restricted. The abstract, as quoted in the problem sheet, claims `c/W` for independent Gaussian potentials,
  uniformly in the energy. The search index showed in the abstract of version 2 also a bound `c/W^2` for an arbitrary real symmetric transverse matrix, which would include the periodic strip. If it is correct, it is much stronger than Theorem E for the Gaussian law, and Theorem E is new only for the other laws. I could not open the Zenodo page (error 403), so I cannot confirm that the note was withdrawn; the search index showed version 2 of 13 December 2026 with restricted files.
* Lohmann and Sodin, *On the Lloyd-Anderson model in a strip* (December 2026): I know only the title, from a search result; I found no public copy. The title points to Cauchy potentials. So it concerns Theorem C, not D or E, and the author should look for it before claiming novelty for Theorem C.

**Consequences of the planar papers.** F. Yang, J. Yin, hexagon:2612.01988v3 (24 December 2026), and S. Barez, hexagon:2612.00422v1 (4 December 2026), state no bound for the strip (the first cites Bourgain and Binder-Goldstein-Voda for it). If the second one is correct, Theorem B gives `inf_W gamma_W > 0` for every Gaussian law at every real energy, which is stronger than Theorem E there; the first one gives the same for weak Gaussian disorder and energies in compact subsets of `(-4,4)`. Both are recent and not refereed.

**Search.** arXiv (several queries, 2013 to December 2026), the lists of papers that cite Bourgain 2013, Binder-Goldstein-Voda and Macera-Sodin in OpenAlex, the openai/math contents, and the Hexagon catalogue. I found no published or openly available proof of a polynomial lower bound for `gamma_W` with i.i.d. diagonal disorder at fixed
coupling, for the Gaussian law or for any other law. So Theorems D and E appear to be new for their general classes. This is the result of a search, not a proof of novelty.

---

## 6. Verdict

**Theorem D: VALID WITH MINOR FIXES.** **Theorem E: VALID WITH MINOR FIXES.**

Fixes needed for both:

1. **Corollary to Lemma 11 (line 524; reused in 8.4, line 709).** Replace the sentence that `kap` is a function of `(chi,tau)` by the comparison `kap <= (1+|E|) kap^0(chi,tau)`, and `K_0` by `(1+max_I|E|) K_0'` (step 11). Without it the uniformity in `E` is not proved as written.
   With it, statements and exponents are unchanged.
2. **Credits (step 41).** Name the OpenAI manuscript also for the ports, the energy, the closing inequality, the truncated Cauchy law and the path cost.
3. **Literature (Section 5).** Cite arXiv:1310.0514. State what Shmalo-Sodin announce for the Gaussian law, and give a source for "withdrawn" or delete the word.

Recommended, not required:

4. State Theorem E with the condition on `[E - d_1, E + d_1]` (remark in Section 2).
5. Say that `c(rho,I)` and `d_*` are not effective, and why.
6. Some letters have two meanings: `chi` (labels in 7.1 and cut-off function in 8.1), `S` (scattering matrix and subsets of `U`), `s` (moment exponent and `(tau_1+tau_2)/2`), `Y` (port matrix and random variables).

**Level of confidence.** The result rests on (8.3) and Lemma 13. I checked both line by line and tried to falsify them numerically without success. As the proof is new and not refereed, a second independent derivation of Lemma 13 from its statement alone would still be useful.

**What I could not do.** The Zenodo page answered with error 403; I did not try again. The search tool had stored copies of the restricted Shmalo-Sodin file; I did not open them, because the file is not openly available. So nothing in this report depends on its content, and I cannot compare the methods.
