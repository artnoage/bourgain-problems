*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. Part D: the whole text. It read version 1 of `NOTE-SIGN-PARTNERS.md` (sha256 c21b3fa010bd3cf0b7fe200a3c62ad7e2fec91288c6524b275e02fc88c82e34f); line and section numbers refer to that version, whose numbering is the same. The findings are carried out in the public version. The original of this report has the sha256 2632981db87b532ed01ff79db411f00530050c02ddde05e9a3dc35963e8e723d; internal file names were removed.*

# Audit D: the whole of the note on sign partners with different winding numbers

Object: version 1 of the note, 71807 bytes, sha256 c21b3fa010bd3cf0b7fe200a3c62ad7e2fec91288c6524b275e02fc88c82e34f (checked).
Date: 30 December 2026. I read the text five times from beginning to end and re-derived every step. I did not look for or read any report of the author's own readers or of the other referees.

## 1. Verdict

**The whole text: VALID.** The Main Theorem is proved as stated: all pairs (a,b), n = 0 included, and the addition about one residue class mod K. I found no gap, no circular choice and no wrong step. My findings are cosmetic (Section 11).

The theorem answers the question in Bourgain–Kozma, arXiv:math/0612192v1, Introduction, after the Theorem ("Another interesting question which we cannot address at this is time is whether one can strengthen |f^(n)| = |g^(n)| to f^(n) = ±g^(n)"). I read it there.

| Item | Verdict | What I checked in particular |
|---|---|---|
| Theorem 1 | VALID | all junction values of p_1..p_4, (1.2) on every piece, the permutation (1.3), the factor 2i h^(k), the increments of arg F_l/G_l |
| Addendum | VALID | even K ≥ 4, coefficient (8i/K) h^(k), the extra sheets give increment 0 |
| Remark in Section 1 (not used) | VALID | ∫_C q dh = π/8 |
| Lemma 2.1 | VALID | |
| Lemma 2.2 | VALID | the constant does not see the allowed set |
| Lemma 2.3 | VALID | own second, direct proof (Section 9) |
| Lemma 2.4 | VALID | induction, exponent s+1 of 1/c, reality |
| Lemma 2.5 | VALID | |
| Sign patterns, Lemma 2.6 | VALID | by hand, and by brute force for e = 7, 8, 9 |
| Lemma 3.1 | VALID | |
| Lemma 3.2 | VALID | own second proof (Section 9); exact ranks for P = 27, 81, 243 |
| Lemma 3.3 | VALID | |
| Lemma 3.4 | VALID | the one common frequency (0,0) of the π²-pair; n_c and C do not depend on Y', Φ |
| Lemma 4.1 | VALID | |
| 4.2 Sparse labels | VALID | mean 1 in u for every t; the recursion for the measure of On(u) |
| Lemma 4.3 | VALID | |
| Lemma 4.4 | VALID | exact rational check for R = 8, 9, 10 |
| 4.5 Smooth version, (4.1) | VALID | |
| 5.1 Kink, 5.2 Definition | VALID | the conditions are consistent; states exist (Lemma 6.1) |
| 5.4 Order of choices, (5.1) | VALID | dependency graph, Section 3 |
| 5.5 Step A | VALID | |
| 5.6 Step B (1)–(7) | VALID | (5.2)–(5.10) recomputed |
| 5.7 Step C (1)–(6) | VALID | signs, flux, frozen set and sizes recomputed; own explicit ε_2, δ_1 |
| 5.8 Step D (1)–(3) | VALID | |
| 5.9 Step E, (S1)–(S6), (a), (b), (c) | VALID | Section 4 |
| Proposition 5.3 | VALID | |
| Lemma 6.1 | VALID | moduli p and 3^7 together, constant independent of L |
| Section 7: solution of (RR) | VALID | |
| Main Theorem | VALID | |

## 2. Mechanism, and what could be a hidden obstruction (point (a))

*Why it can work.* Disjoint spectra of q and h mean ∫q(y)h(y+t)dy = 0 for all t: a condition on averages. qh = 0 is a pointwise condition. With infinitely many scales one can be turned into the other. At a finite stage the product xy of the active parts is not 0, but its average over a finite group K of translations of the fast variables is 0 (S6). So points with xy = +α² can be paired with points with xy = −α², and on a pair one plays a martingale: x is multiplied by X and y by X', both of mean 1, with E(XX') = 0. With probability l·2^{-l} the pair jumps to a point of the axes {xy = 0} with one coordinate of size about 2^l α (frozen for ever). Otherwise both coordinates are multiplied by O(C_1/R). Means, that is the coefficients at the old frequencies, do not change. The new frequencies of Q and of H are told apart by a parity (class of k mod 2 under the pairing translation), by a Legendre symbol (walls, labels) or, far out, by n mod 3^e. None of this is a condition on size, so it survives. What is only approximately right is repaired exactly by Q → Q − θw. This is possible because the frozen set {θ = 0} is thin in every P-fibre.

*Possible hidden obstructions, and what happens to them.*
1. **Area.** Disjoint spectra give ∫Q dH = 0, but the kink alone gives ∫Q_K dH_K = (1/2)∫_0^{π/2} cos²b db = π/8. So in every state the active part must give exactly −π/8 (derivative along (1,N)) although |x|, |y| ≤ α_i. This forces frequencies of size at least c·α_i^{-2} and excludes solutions in BV or H^{1/2}. The text claims only continuity and has no control on N. No contradiction. I checked the balance numerically on the first state with the real kink (p = 101 and p = 401): ∫Q_K dH_K = 0.392699082, ∫x~ dy~ = −0.392699082, π/8 = 0.392699082.
2. **Flux.** ∫QH = 0 is one number, (S6) is a condition at every point. Moving flux needs products AB with separated spectra. If these had a further cokernel, the scheme would fail. Lemma 3.2 shows that the cokernel consists exactly of the constants, and the constant is 0 because ∫Q_K H_K = 0 (this is why b overshoots π/2).
3. **Rigidity.** If the signs are periodic off a finite set, the winding numbers agree ([E], Theorem 1; I read its proof, it works on r-fibres for one fixed period r). So a scheme with bounded level e must fail somewhere. It does: (5.1) needs ν_M(F) ≤ 1.1·10^{-3} M for the new frozen set, which is resolved only at the scale 1/N_1. So e_+ must grow with every stage, and the signs of the limit are not eventually periodic. Consistent.
4. **Frozen points in fibres.** For v_G near A ∪ B a whole circle in t would be frozen. The labels u (passive for ever) prevent this: E^♯ lies in {t ∈ On(u)}, of measure ≤ 5·10^{-4} for every u. The price is the factor C_1, paid by R ≥ 256 C_1. C_1 is astronomically large (more than 3^{15000}) but absolute.
5. **Uniformity in N_1** of the constant in step D. True: two proofs, and Toy IV below.
6. **Summability.** 2^{l_i} α_i is of size i² 2^{-i} α_1 with an absolute factor; α_1 is made small by p, on which no other constant depends.

## 3. Order of the choices and constants

I wrote down all choices with all their dependencies (82 objects, 223 dependencies, `deps.py`) and checked by machine: no cycle; none of the 38 design objects depends on L_1,…,L_J, L_P, L_G, N_1; each positivity constant c_0 is fixed before the parameter that has to beat it:

| constant | depends on | beaten by |
|---|---|---|
| c_0 in step A, substep j | θ, P, L_{j-1} | L_j |
| c_0 in step B | θ, P | L_P |
| c_0 in step C | θ_C, P | L_G |
| c_0, N_* in step D | θ_D, P, L = max(L_J, L_P, L_G) | N_1 |
| n_c, C(P), K_n in step E | design only | smallness of φ_0 (L_1,…,N_1) |

Global order: q_1, n_1, M_1 → C_1 = 3^{n_1+1} → R_\* = max(8, 256 C_1), C_2 = 8C_1+3 → R_0 → C_3; separately C(3^7) → C_\*; then p; then the states. C_1, C_2, C_3, R_0, C_\* do not depend on p.

Margins of the numerical inequalities (condition against what is available):
* step A for Q: 2ν ≤ 2·3^{e+j-1}/400 against |R^-| ≥ 3^{e+j-1}/5; for H: 2ν ≤ 2·3^{e+j}/400 against |R^+| ≥ 3^{e+j}/100 (factor 2, the tightest one here);
* step C: P/400 + 6·10^{-4}P = 3.1·10^{-3}P against P/5; step D: 2·1.7·10^{-3}P against P/5; step E: 1.7·10^{-3}P against 2s, about P/8;
* (S5): 1.7·10^{-3} against 2.5·10^{-3}; |O_i| ≤ 5·10^{-7} + 2·10^{-4} against 5·10^{-4}.

## 4. The new state (point (b))

Φ(t,a_n) = (t,Nt,a_n). K_+ translates only a_+'' = (b^ν, v_G, b^G, b_+^ν); u is passive.
* **(S1)** Q^D, H^D have exactly the signs S^D (both forbidden sets are removed completely, not only their high part). A_ν(t,a_n) has only n with π(n) = 1, B_ν only π(n) = −1; ρ(b_+^ν) has only k ≠ 0, so exactly one k_{b_+^ν} is ≠ 0. The only frequency where A_ν and B_ν could meet is (0,0) for π²: there A_ν has the coefficient (∫φ)/λ = 0 and the sign is set to −1.
* **(S2)** k_{b_+} = 0: S_+ = g_{e_+}(n) for |n| > L(1+N_1+…+N_m), one threshold for all k. Exactly one k_{b_+^ν} ≠ 0: π^i_{e_+}(n) for |n| > 0. Otherwise g_{e_+}.
* **(S3)** O_+, E_+ are closed (preimages of closed sets). F_0 ⊂ O_+ since F_0 × T^m ⊂ F. x_+ = y_+ = 0 on Φ^{-1}((F^C)^{[r_1/5]}), a neighbourhood of F_+. For t in F_0 no U_G is present, so Q_f^D = Q_K. Q_f^C H_f^C = 0 off F_0: Q_f H_f = 0, the U_G do not meet F, on each 𝒲_G one of the factors is 0, and different 𝒲_G are disjoint.
* **(S4)** α/8 + small ≤ α/4 after step D; then + √3 n_c C(P) ||φ||^{1/2} ≤ α/2, with n_c, C(P) fixed before φ_0 is made small.
* **(S5)** (t,a_+) ∈ F_+^♯ implies (t,Nt) ∈ F or t ∈ On(u), and u is the same along the fibre and along K_+. Nt is constant on M-fibres for M | N_1. For M > N_1 split into N_1-fibres. E_+^♯ ⊂ {t ∈ On(u)}.
* **(S6)** average over b_+: x^D y^D + φ; then average over K_n: φ_0 − φ_0 = 0. The K_n-average of φ is −φ_0 also where the denominator avg(μ∘Φ) vanishes, because there φ_0 = 0 in a neighbourhood.
* ∫φ = −∫x^D y^D = −∫Q^D H^D + ∫Q_f^D H_f^D = 0 + ∫Q_K H_K = 0. The cross terms vanish exactly, since x^D, y^D vanish on Φ^{-1}(F^C).

(a), (b), (c) of Proposition 5.3 are correct. In (a) one needs that the part of Q^C with k_n = 0 is Q^A; true, since every added term has k_new ≠ 0 or k_gad ≠ 0. In (b): α/2 + 2C_1·2^{l+2}α + α + small. In (c): at most one gadget is active for given (t,Nt,a^Q,a^H,w), and v_G must lie in a set of measure ≤ l2^{-l}.

## 5. One frequency through a stage (point (c))

(n,k) with S(n,k) = +1 for Q, −1 for H. "ev/odd" = parity under the translation in question. "Size" = maximum norm.

| step | Q | H | sign, and why it is never contradicted |
|---|---|---|---|
| A | (n,k), and what θw_j creates | same | S_j. 𝒱 is the whole set {S_j = ∓1}, so after substep j the forbidden part is exactly 0. A frequency beyond L_j with the wrong new sign is removed, not re-signed |
| B, k_new = 0 | Q^A | H^A | S^A. Every added term has k_new ≠ 0: c, c' have (u,w)-mean 1 for each (t,p), q^♯ has a^Q-mean 0, h^♯ has a^H-mean 0, ρ has mean 0 |
| B, k_b = 0 | (c−1)x: k_Q, k_H even, (k_u,k_w) in 𝒦_+; c q^♯: k_Q not in 2Z, k_H even | (c'−1)y: 𝒦_−; c'h^♯: k_H not in 2Z, k_Q even | S_new depends only on (k'' mod 2, k_new); 𝒦_+ ∩ 𝒦_− = ∅ since (0,0) is excluded |
| B, b^1 / b^2 / b^τ | k_Q not in 2Z / k_H even / e(k''·τ) = 1 | k_Q even / k_H not in 2Z / e(k''·τ) = −1 | θ is K-invariant and depends on (t,a) only: θw stays in {k_new ≠ 0, S_new = 1} (for H: = −1) |
| B, beyond L_P | g(n) = 1 | g(n) = −1 | the wrong part is removed with Lemma 2.2; in the class {k_new ≠ 0, S_new = ±1} nothing else is forbidden |
| C, type 1, v_G | x_ev(X−1): s = +, ev; x_od(Ψ−1): s = −, odd | y_od(X'−1): s = +, odd; y_ev(Ψ−1): s = −, ev | S_gad = s·e(k^·τ) = +1 for Q, −1 for H; type 2 with the opposite sign |
| C, b^G | A_G ev | B_G odd (c' ev, Γ_G odd) | S_gad = e(k^·τ) |
| C, singles | X−1: s = + (Q-single); Ψ−1: s = − (H-single) | Ψ−1: s = − (Q-single); X'−1: s = + (H-single) | S_gad = s for Q-singles, −s for H-singles |
| C, beyond L_G | g(n) = 1 | g(n) = −1 | θ_C depends on (t,a,u) and is K-invariant: k^ mod 2 and k_gad unchanged |
| D | n' = n + N·k | same | (n,k) of size ≤ L: S^D = S^C, the representation is unique by (5.13). Otherwise S^C = g(n) = g(n') as P divides N_j. A conflict needs (n,k) of size ≥ N_1/4 − L; that part is O(N_1^{-A}) and is removed exactly |
| E | (n',k_n,0) or (n',k_n,k_{b_+^ν}) | same | S^D or π^i(n') |

All signs are even: q, q_1 ≡ 1 mod 4, and classes mod 2 and the patterns are even.

## 6. The amplitude through a stage (point (d))

A: α + negligible. B: |x^B| ≤ C_1 ϱ(1+C_K √δ_1)α ≤ 2C_1 ϱα. C, active part, with s_2 = √ε_2, d = C_K√δ_1:
* ϱ ≤ 4ε_2: 8C_1 ε_2(2^{l+2}+2l)α + √3 C_1 max(1, 2^{2l+11}) s_2 α;
* ϱ > 4ε_2: (16 C_1/R)α + 2l C_1 d α + √3 C_1 max(s_2, 8 l² d²/s_2)α.

Here W_1 = avg_v(χ̃χ̃') = 0 for ϱ ≥ 4ε_2 is essential: without it Γ_G would be of size α² and B_G of size α/√ε_2.

An explicit admissible choice (mine): √ε_2 = 2^{-2l-18}/C_1, √δ_1 = √ε_2/(64 C_1 C_K l), with C_K ≥ 1. Then everything except 16C_1/R is together < 0.02α < α/16. With R ≥ 256 C_1 the active part is ≤ α/8. D: ≤ α/4. E: ≤ α/2.

Frozen part: ≤ 2C_1·2^{l+2}α. |K| enters only through C_K, which δ_1 beats. So C_2 = 8C_1+3 does not depend on |K|, P, m, that is on the stage. This is the point where a factor growing with the stage could have entered; it does not.

## 7. Smoothness (point (e))

* *Walls.* Functions that are locally constant on Ω jump at {ξ_i = 0}. c, c' and 1−ζ_W vanish on {||ξ_i|| ≤ ε for some i}, and Ω = {||ξ_i|| > ε/2 for all i}. The two open sets Ω and {some ||ξ_i|| < ε} cover everything, and cG is smooth on each. X−1, X'−1, Ψ−1 carry ϑ_1(ϱ), A_G carries c, B_G carries c'. x^A, x, Q_f are smooth everywhere and are not cut. c_W is smooth in p because the linear systems on the q-fibres are uniformly invertible.
* *Frozen sets.* F_G is compact (U_G is open and closed in Ω, {ϱ ≥ 3ε_2} is compact in Ω). On 𝒲_G ∖ F_G the functions x^{C*}, y^{C*} vanish: ϑ_2 = 0 for ϱ ≤ 3ε_2, and χ̃ = χ̃' = 0 off (A∪B)+supp η. So 1_{𝒲_G} x^{C*} is smooth.
* *Closedness.* F^C, O_+, E_+ are closed; all neighbourhoods used later (r_0, r_1) exist by compactness.
* φ in 5.9 is smooth, see (S6) above.

## 8. First state, limit, reduction (point (f))

* Lemma 6.1: with the modulus pP and R = {r ≡ 1 mod p, |r|\_P > P/8} both S_p and g_7 are +1 on R, so {S_1 = −1} avoids R for every L; |R| = 1640, at most 44 consecutive zeros of θ_0. For {S_1 = 1}: a class of a non-residue, |R| = 547. So c is independent of L, and L can be chosen after it. The amplitude is C_\* p^{-1/2} with C_\* absolute, because step (3) uses only the modulus 3^7, not p.
* Limit: the coefficient of q_i at k is the coefficient of Q_i at (k,0). By (S1) the product of the coefficients of q_i and h_i at k is 0 for every i and k, also k = 0; this passes to the limit. (7.1), that is (a) for states i+1 and i+2 and (b) at a_+ = N^{(i+1)}t, gives Σ_i (C_2 2^{l_i} α_i + δ_i + δ_{i+1}) ≤ C_3 α_1. For t ∉ F_0: Q_iH_i(t,a) is 0 or at most α_i² in absolute value, and q_{i+1}h_{i+1}(t) = Q_iH_i(t,N^{(i)}t) + O(δ_i) → 0. |q|, |h| ≤ (C_3+2)α_1 ≤ 1/2 off F_0, because state 1 has no frozen values there.
* Reduction: the kink is the only place where F_l/G_l can pass −1, only sheet 3 goes round, once. Off C this uses |q| < 1, which is why C_3 must not depend on p.
* All pairs: f(x) = e(jx)f_1(dx), g(x) = e(jx)g_1(dx), d = a−b, also for d < 0. The exceptional n lie in j+4KdZ ⊂ j+KZ.

## 9. Second derivations of the two steps I consider most critical

**Lemma 2.3 (constant independent of N_1), direct proof.** Fix (t_0,y,x); let v on Z/N_1 have v^(s) = 0 if s mod P ∈ R and |s| > L; put η = avg θ|v|². Claim: avg|v|² ≤ Cη for N_1 ≥ N_*.
1. By compactness there are δ, r > 0 such that for each (t,y,x) there is J ⊂ Z/P, |J| ≤ ν, with θ(t'+j/P,y,x) ≥ δ for |t'−t| ≤ r, j ∉ J.
2. Let I be an arc of length r with set J. Then N_1^{-1} Σ_{i: i/N_1 ∈ I} Σ_{j∉J} |v(i+jN_1/P)|² ≤ Pη/δ.
3. Let p(τ) = (Σ_{|s|≤L, s≡r mod P} v^(s)e(sτ))\_{r∈R}. Then p(i/N_1) = P^{-1}Σ_j v(i+jN_1/P)V_j. So for a unit vector ℓ orthogonal to W(J), the sum N_1^{-1}Σ_{i/N_1∈I}|ℓ·p(i/N_1)|² is O(η/δ). ℓ·p is a trigonometric polynomial of degree ≤ L. For N_1 ≥ N_\*(L,r) the sum controls the integral over I, and by Turán/Remez the norm on T is at most K(L,r) times the norm on I. Hence ∫_T dist(p(τ),W(J))² dτ ≤ K'η.
4. p(τ+g/P) = D_g p(τ) with D_g unitary, and D_g permutes the V_j by a shift of j. So the same bound holds for W(J+g), all g ∈ Z/P. As |R| ≥ 2ν, the intersection of all W(J+g) is W(∅) = 0 (Lemma 2.1(ii)), so Σ_g dist(u,W(J+g))² ≥ κ(P,R)|u|², and ||p||² ≤ K''η.
5. The rest v_1 = v − (part with s mod P ∈ R, |s| ≤ L) has no frequencies in R mod P, and Lemma 2.2 on the fibre gives avg|v_1|² ≤ c_1^{-1}(2η + 2 sup θ·K''η). ∎

The constant depends on θ, P, R, L only, exponentially on L. This is harmless: L is fixed before N_1, and the errors are O(N_1^{-A}) for every A.

**Lemma 3.2 (the cokernel is the constants).** 2 sin 2π(x−z) = 2 sin π(x−z)·2 cos π(x−z), so B_1(x) = B_0(x)B_0(x+½). Let μ on J^c annihilate all A_0B_0+A_1B_1. Then μB_0 = p_0 and μB_1 = p_1 on J^c with frequencies in |r| ≤ s and in 2r', |r'| ≤ s. p_0B_1 − p_1B_0 vanishes on P^{-1}Z/Z and has degree ≤ 3s < P/2, so it is 0, and p_1(x) = p_0(x)B_0(x+½). p_1 is ½-periodic and B_0 is 1-periodic, so p_0(x)B_0(x+½) = p_0(x+½)B_0(x): the quotient p_0/B_0 is ½-periodic. Its poles lie in {z_i}, hence also in {z_i+½}, and these two sets are disjoint. So p_0/B_0 has no poles. It is a quotient of trigonometric polynomials of degree ≤ s with a denominator of degree exactly s, so it is constant. Hence μ is constant on J^c. ∎

## 10. Numerical experiments (evidence, not proof)

All programs are my own and are in `checks/sign-partners-audit-d` with their logs.

**Single statements.** t1: Theorem 1 and Addendum for random (q,h) with the kink, K = 4, 6, 8, 12: winding difference 1, coefficient identities to 6·10^{-17}. t2: Lemma 2.3 for P = 27: with |R| = 2ν the smallest eigenvalue is stable for N_1 = 81,…,2187; with |R| = ν it can be 0, so some condition of this kind is needed. t3: Lemma 2.6 by brute force, e = 7, 8, 9. t4: Lemma 3.2, exact ranks modulo a prime for P = 27, 81, 243: always the number of points off J minus 1. t5: Lemma 4.1 for q = 1009, 4129, 16253. t6: Lemma 4.4 in exact rationals.

**Toy I: Lemma 6.1 with a real kink** (P = 81; p = 101, 401, 1009). Forbidden coefficients ≤ 10^{-19}; ∫x\~y~ about 10^{-21}; n_c = 5; ΣA_νB_ν = −x\~y~ to 2·10^{-17}. Area balance as in Section 2.

**Toy III: 5.6 and 5.7 literally, all variables continuous** (m'' = 1, 2, and 3 for 5.6 only; σ = 7; |K̂| = 32768 to 131072; q about 1.7·10^6; 450, 500 and 40 random points; all gadget types occur for m'' = 1, 2). (5.4) to 3·10^{-17}; (5.7) to 3·10^{-16}, also by brute force over the carriers; sign rule S_new to 6·10^{-17}, S_gad to 4·10^{-15}; flux claim 5.7(3) to 5·10^{-14} with frozen values up to 4·10³; the product is exactly 0 on the frozen sets.

**Toys II and II': a complete stage with small moduli** (one pair gadget, R = 8, l = 10, P = 81, one fast variable a, N = 3^f; formulas literally those of 5.7–5.9 and Lemmas 3.2–3.4; the threshold of g is P/4 instead of P/8, because ν/P is 9/81 in the toy). c_0 in step D is exponentially small in L. So in double precision one run cannot show both the exact correction of step D and a controlled amplitude for this gadget. I ran two regimes: II' (small L: exactness of all steps B–E) and II (large L: amplitude, without the correction in step D).

| quantity (place in the text) | II', type 1 | II', type 2 | II, type 1 | II, type 2 |
|---|---|---|---|---|
| N; L | 3^7; 16 | 3^7; 16 | 3^8; 1443 | 3^8; 1443 |
| wrong S_gad in Q^{C*}, H^{C*} (5.7(2)) | 4e-16 | 5e-16 | 7e-16 | 6e-16 |
| forbidden coefficients of Q^C, H^C (5.7(6)) | 2e-14 | 1e-14 | 6e-17 | 6e-17 |
| product on 𝒲_G; frozen values up to | 7e-11; 1067 | 7e-11; 1067 | 9e-11; 986 | 9e-11; 986 |
| largest wrong-sign coefficient after a = Nt | 2.5e-4 | 2.5e-4 | 9e-7 | 9e-7 |
| the same after the correction with θ_D | 2e-14 | 9e-15 | not done | not done |
| active part on the frozen set near F_0 | 4e-16 | 4e-16 | 4e-16 | 4e-16 |
| sup of φ_0; ∫φ | 0.75; 1e-13 | 0.75; 1e-13 | 1.2e-6; 1e-12 | 1.2e-6; 1e-12 |
| Lemma 3.4: sup of ΣA_νB_ν − φ; n_c | 9e-14; 217 | 9e-14; 217 | 3e-18; 649 | 3e-18; 649 |
| Lemma 3.4: forbidden part of the spectra, relative | 3e-14 | 3e-14 | 2e-14 | 2e-14 |
| (S6) of the new state | 7e-15 | 7e-15 | 3e-20 | 3e-20 |
| active part (before: 1) | not controlled | not controlled | 0.61, 0.53 | 0.61, 0.53 |

With N = 3^10, L = 6495 (type 1, steps B–D) the active part goes from 1 to 0.38 and 0.48 (here R = 8, far below 256C_1), the flux avg_n(x^Cy^C) is 2·10^{-9} and the wrong-sign part after the descent is at rounding level. With L = 30 instead of 16 (type 2) the exact correction still works (remaining forbidden coefficient ≤ 2·10^{-14}, (S6) to 2·10^{-14}), but the smallest Rayleigh quotient falls from 9·10^{-4} to 3·10^{-10}. This shows how strongly c_0 depends on L, and why the order "L first, then N_1" matters.

**Toy IV: step D alone in the regime of the text** (L fixed, N_1 grows; P = 81 with the true threshold P/8, |R^-| = 20, |R^0| = 21, ν_P(θ_D) = 3, θ_D depends on t and a). For L = 14, function H (sup 0.94):

| N_1 | largest wrong-sign coefficient | c_0 | sup of θ_D w | after the correction |
|---|---|---|---|---|
| 3^4 | 5.0e-5 | 3.65e-5 | 3.0e-3 | 2e-17 |
| 3^5 | 2.9e-6 | 4.56e-5 | 3.1e-4 | 1e-17 |
| 3^6 | 6.0e-10 | 4.54e-5 | 2.2e-8 | 2e-17 |
| 3^7 | 1e-16 | 4.54e-5 | 1.8e-13 | 2e-18 |

For Q the constant is c_0 = 0.113 for all four N_1. So c_0 does not depend on N_1 (it does depend on L: 0.14, 0.11, 0.044, 0.024 for Q with L = 8, 14, 20, 24), the errors decrease faster and faster, the correction is small in sup norm, it is exactly 0 on the frozen set, and it removes the wrong-sign part completely. This is what 5.8 claims.

## 11. Findings

None affects correctness.

1. **Section 7, choice of R_0** ("We fix R_0 such that the last sum is ≤ 10^{-4}"). *What is wrong:* meant is the whole right-hand side 2^{-R_0-2}Σ_i(R_0+4+2log_2(i+1))(i+1)^{-2}; the sum without the factor grows with R_0. *Severity:* cosmetic. *Corrected text:* "We fix R_0 such that the right-hand side is ≤ 10^{-4}; R_0 is an absolute constant."
2. **Double use of letters** (5.4–5.7, 5.9, 7, 3.4, 4.4). δ_1 is the parameter of 5.4–5.7 and also δ_i with i = 1 in Section 7; φ is the gadget function in 4.4/5.7 and the flux in 3.4/5.9; J is an index set and the number of substeps in 5.5; b, K, R, C, q have two or three meanings. *Severity:* cosmetic, but it costs the reader time. *Correction:* at least write δ_* for the parameter δ_1 of 5.4–5.7.
3. **5.7(5), choice of ε_2 and δ_1.** The text only says "so small that". *Severity:* optional. *Suggested text:* "For example √ε_2 = 2^{-2l-18}/C_1 and √δ_1 = √ε_2/(64 C_1C_Kl) with C_K ≥ 1; then the sum of the other terms is < 0.02α."
4. **5.7(1).** "Every gadget G gets new variables v_G, b^G": for singles b^G is not used (there is no carrier). *Severity:* cosmetic. *Suggested text:* "Every gadget gets v_G, every pair also b^G" (or leave it and say that b^G is idle for singles).
5. **5.8(3).** *Severity:* optional. *Suggested addition:* "c_0 may be exponentially small in L; this is harmless, since L is fixed before N_1 and the errors are O(N_1^{-A}) for all A."
6. **Header and Section 8** ("not yet checked by a referee") should be updated.

*Remarks on Sections 8 and 9 (not used in the proof).* The statement that the winding numbers agree if f−g has bounded variation is correct: with f = e^{iA}, g = e^{iB}, δ = (A−B)/2, p = (f+g)/2, q = (f−g)/2 one has Im(p̄ dq) = cos²δ dδ, and ∫p̄ dq = 0 by the disjoint spectra, so (π/2)(wind f − wind g) = 0. The description of [TZ] (six copies, difference independent of the copy, the pair ±i√(1−D²/4) with opposite signs on opposite copies, separate treatment of (0,H), permutation of the copies in a free interval) agrees with Sections 2.1–2.4 of arXiv:2612.23661v1. The quotation and the two theorems of [E] agree with its text (ARR-2026-661T1SYYZ48Q8VYP v1, open access).

## 12. What I did not check

* The author's numerical tables in Section 10 of the text (not part of the proof).
* The proofs of [BK], [TZ], and of [E] beyond its Theorem 1 (not used).
* Numerically: several consecutive stages, and the true sizes of the constants (impossible: l ≥ 256·3^{15000}). Two further toy runs (type 2 with N = 3^10; type 1 with N = 3^8, L = 30) were stopped before the end; they would only have repeated the tests above.

The proof is long but soft: every estimate has room, and the few numerical conditions that link different stages (Section 3) hold with a factor of at least 1.4. If a slip in a constant had escaped me, it could be absorbed by enlarging R_*, the level, or n_1, M_1.
