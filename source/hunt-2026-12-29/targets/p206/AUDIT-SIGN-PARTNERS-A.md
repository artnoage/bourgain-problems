*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. Part A: Sections 1, 2, 3 and 6, and their use in Sections 5 and 7. It read version 1 of `NOTE-SIGN-PARTNERS.md` (sha256 c21b3fa010bd3cf0b7fe200a3c62ad7e2fec91288c6524b275e02fc88c82e34f); line and section numbers refer to that version, whose numbering is the same. The findings are carried out in the public version. The original of this report has the sha256 7ae142844613b1562248e7cbc6d47e6c756d167a09d4ba9a5be5ab2018d46352; internal file names were removed.*

# Audit A: Sections 1, 2, 3 and 6 of the note on sign partners, and their use in Sections 5 and 7

**Object.** Version 1 of the note, 71807 bytes, sha256 c21b3fa010bd3cf0b7fe200a3c62ad7e2fec91288c6524b275e02fc88c82e34f (checked on my copy).
Claim: for all integers a, b there are continuous f, g : T → S¹ with ĝ(n) = ±f̂(n) for every integer n, wind f = a, wind g = b; if a ≠ b, then for every K ≥ 1 with ĝ(n) = f̂(n) outside one residue class mod K.

**How I worked.** I read the whole text once, then my part twice line by line and recomputed every formula by hand. In a separate pass I went through all places in Sections 5 and 7 where a statement of my part is used. I wrote my own test programs. I did not use the author's programs, and I did not read any report of the author's own readers or of the other referees.

## 1. Verdict

**My part as a whole: VALID.** I found no gap and no false statement. Section 2 lists ten remarks on wording; the proof is correct without them.

| Statement | Verdict |
|---|---|
| Theorem 1 (four sheets) | VALID |
| Addendum (K sheets) | VALID |
| Remark after the Addendum (not used in the proof) | VALID |
| Lemma 2.1 (independence, W(A)∩W(B) = W(A∩B)) | VALID |
| Lemma 2.2 (positivity on restricted spectrum) | VALID |
| Lemma 2.3 (positivity uniform in N) | VALID (second proof in 9.1) |
| Lemma 2.4 (corrections) | VALID |
| Lemma 2.5 (fibre counts) | VALID |
| Lemma 2.6 (sign patterns) | VALID |
| Lemma 3.1 (carrier) | VALID |
| Lemma 3.2 (two factors on Z/P) | VALID (second proof of the key step in 9.2) |
| Lemma 3.3 | VALID |
| Lemma 3.4 (flux removal) | VALID |
| Lemma 6.1 (first state) | VALID |
| Use of these statements in Section 5 | VALID: the hypotheses hold at every place (Section 7 below) |
| Use of these statements in Section 7, reduction to all pairs (a,b) and all K | VALID |

## 2. Findings (all cosmetic; none affects the proof)

1. **Sentence before Lemma 2.3** ("allows finitely many exceptional frequencies"). The exceptional set of the lemma is {(n,k) : dist(n, N_1Z) ≤ L} with arbitrary k, so it is infinite. The lemma itself is stated and proved correctly. Suggested text: "The next lemma allows an exceptional set of frequencies (all n within distance L of N_1Z, for m = 0 all |n| ≤ L, with arbitrary k) and fast variables; c does not depend on N."
2. **Proof of Lemma 2.3, "coset t_0 + Z/N_1".** Z/N_1 also denotes the cyclic group in the same proof. Write "t_0 + N_1^{−1}Z/Z".
3. **Lemma 2.4 needs c ≤ 1, Lemmas 2.2 and 2.3 only give some c > 0.** One may replace c by min(c,1). In 6.1(2) write "there is c ∈ (0,1]".
4. **Lemma 3.2, definition of B_0.** For z_i ∈ T the factor 2 sin π(x−z_i) is defined only up to sign. Add "fix representatives z_i ∈ [0,1)".
5. **Proof of Lemma 3.4, the bound |J_β|, |J'_γ| ≤ 2s** has no reason given. Add: "all sheets with index in J_β lie in F^(2), all sheets with index in J'_γ lie in F^(3), and ν_P(F^(3)) ≤ 2s".
6. **Proof of Lemma 3.4, α_i = Σ_γ ω'_γ α_i^{J'_γ}.** On one P-fibre the numberings that belong to different γ differ by a shift. The properties in Lemma 3.3 do not change under shifts, so all is well. Replace "(they are preserved by convex combinations)" by "(they are preserved by shifts of the numbering and by convex combinations)".
7. **Lemma 3.4 and Lemma 6.1(3).** Lemma 6.1 needs n_c = 5 independently of p. This follows from the proof of Lemma 3.4, not from its statement; the text says so openly. It would be cleaner to add to Lemma 3.4: "One can take n_c = 1 + 2b, where b is the number of sets in any finite open cover of the orbit space such that each set is evenly covered and each sheet which meets F^(1) is contained in F^(2)."
8. **6.1(3), the two covers.** They have the required property because different translates of {|t| ≤ 3/(300p)} by multiples of 1/P are disjoint, that is p > P/50 = 43.7. This holds since p ≥ 10^4, but it should be said.
9. **Theorem 1, Step 4.** "F_l = e^{i|b|}" uses |sin b| = sin|b|, which holds because |b| ≤ π. This is where the upper bound π for b in (RR)(2) enters. Add half a line.
10. **Remark after the Addendum.** It treats only h of bounded variation. If q has bounded variation, use −∫h dq = ½∫_0^{π/2} sin²b db = π/8 in the same way.

## 3. Section 1 (points (a) and (b))

**Theorem 1, Step 1.** cos φ^± = 1−2h^±, so ΣP_l/4 = (ir/2)(cos φ^− − cos φ^+) = irh = ih, because r = 1 if h ≠ 0. If a = 0, then |P_l| = 1; if h = 0, then P_l = ±i√(1−a²) and |P_l ± a|² = 1−a²+a² = 1. This is (1.1).
Values (p_1,…,p_4) at the junctions, computed from both sides:

| point | value |
|---|---|
| v, c_0, u+1 | (i, i, −i, −i) |
| c_2 | (i, i, i, −i) |
| c_3 | (i, i, 1, −1) |
| 1 | (i, −i, −i, i) |

On [c_0,c_1] the sum i(|sin b|+sin b) is 0 = 4ih, on [c_1,c_2] it is 2i sin b = 4ih, on [c_2,c_3] it is 2i = 4ih, on I it is 0. Where q ≠ 0 all p_l are purely imaginary with |p_l|² = 1−q², so |p_l ± q| = 1; where q = 0 one has |p_l| = 1. The last row gives p_l(1) = p_{l+1}(0), so f and g are continuous.

**Step 3.** f−g = 2q(4x) has only frequencies 4k, with coefficients 2q̂(k). The part of f+g with frequencies 4k is ¼Σ_j(f+g)(x+j/4) = 2ih(4x). So f̂ = ĝ off 4Z, and at n = 4k (n = 0 included) (f̂−ĝ)(f̂+ĝ) = 4i q̂(k)ĥ(k) = 0.

**Step 4.** On [c_0,c_2] all p_l are imaginary, so G_l = −conj(F_l) and F_l/G_l = −F_l². With |b| ≤ π one has F_1 = F_2 = e^{i|b|}, F_4 = e^{−i|b|}, F_3 = e^{ib}. So the increment of the argument is 2π for l = 3 and 0 for l = 1, 2, 4 (|b| = π/2 at both ends), also if b exceeds π/2. On [c_2,c_3] the quotient is 1. On each component of [0,1]∖C it is 1 at both ends and never −1 (|F_l−G_l| = 2|q| < 2), so the increment is 0. Total: wind f − wind g = 1.

**Addendum.** The extra sheets add 0 to the sum. At u+1 the K values are i and −i, K/2 of each kind, and the values needed at 1 are a cyclic permutation of them; so finitely many exchanges on I are enough. On C the extra sheets satisfy F_l/G_l = −e^{±2i|b|}, increment 0.

**(b) Remark; consistency with known obstructions.**
* (1) is equivalent to ∫q(y)h(y+t)dy = 0 for all t. If h has bounded variation, the derivative at t = 0 is ∫q dh. Off C it is 0, because h = 0 on the open set {q ≠ 0}∖C. On C it is ½∫_0^{π/2}cos²b db = π/8, whatever detours b makes.
* ∫qh = ¼∫_{c_1}^{c_2} sin 2b dt = 0 is compatible with the kink exactly because b may exceed π/2. If b stayed in [−π/2,π/2], then ∫qh > 0 and (1) would fail at k = 0. So the range [−π/2,π] in (RR) is essential, and 5.1 uses it correctly (b ≤ 3π/4).
* Periodic signs: I give in 9.3 a short proof that (RR) with b of bounded variation has no solution whose signs are periodic outside a finite set. So the relaxed problem has the same obstruction as the original one, as it must. The construction is not in conflict with this: the default sign at stage i has period 3^{e_i} with e_i → ∞.

## 4. Section 2 (points (c), (d), (e))

**Lemma 2.1.** (i) Vandermonde with nodes e(−dj/P), distinct since gcd(d,P) = 1. (ii) Coordinate subspaces with respect to the independent family (V_j)_{j∈A∪B}. (iii) clear.

**Lemma 2.2.** For almost every (t,x) the vector v_j = h(t+j/P,x) has v̂ = 0 on R. The minimum of Σ_jθ(t+j/P,x)|v_j|² over the compact set {(t,x,v) : |v| = 1, v̂|_R = 0} is positive by (iii). Integration gives the claim. c depends on θ, P, R only.

**Lemma 2.3.**
* Reduction to cosets: N_1 | N_j, so Nt is constant on t_0+N_1^{−1}Z. If s mod P ∈ R and |s|\_{N_1} > L, then no n ≡ s mod N_1 is an allowed frequency (here P | N_1 is used), so v̂(s) = 0.
* Limits of v_r: for r ∈ R only the finitely many s with |s| ≤ L contribute, with |v̂(s)| ≤ 1; compactness of the coefficients gives uniform convergence to p_r(i/N_1).
* (2.1): |v(i+jN_1/P)|² ≤ δ^{−1}(θ|v|²)(i+jN_1/P) for i/N_1 ∈ U, j ∉ J(τ_0). Correct.
* "Vanishes on U, so everywhere": ℓ∘p is a trigonometric polynomial of degree ≤ L. Correct. So p(τ) ∈ W(J_1) for all τ, with one J_1.
* Covariance: p_r has only frequencies ≡ r mod P, so p(τ+g/P) = D_g p(τ) with D_g = diag(e(rg/P)), and D_gV_j = V_{j−g}. So p(τ) ∈ W(J_1−g) for all g. In each intersection step the union has at most 2ν ≤ |R| elements, so Lemma 2.1(ii) applies, and ∩_g(J_1−g) = ∅.
* Last step: independence of (V_j)_{j∈J(τ_0)} gives (2.1) for all j; a finite cover of T finishes the proof.
* The constant is independent of N_1 ≥ N_*, N_2,…,N_m: these numbers enter only through y = Nt_0, and y runs through the compact set T^m. It depends on θ, P, R, L.
* I consider this the most critical step of my part. A second, direct proof without contradiction argument is in 9.1.

**Lemma 2.4.** A = P_𝒱θ on L²_𝒱 is bounded, selfadjoint and ≥ c. The solution is unique, and 𝒱 = −𝒱 gives reality. Difference quotients are allowed because P_𝒱 commutes with translations. The recursion ||w||\_{H^s} ≤ Cc^{−1}(||ψ||\_{H^s}+||θ||\_{C^s}||w||_{H^{s−1}}) gives the stated bound.

**(d) Spectrum of θw outside 𝒱.**
* In 5.5, 5.8(3) and 6.1(2) the set 𝒱 is the whole complement of the allowed set. There P_𝒱(Q−θw) = 0 is all that is needed, and other spectrum of θw is harmless.
* In 5.6(7) and 5.7(6) the set 𝒱 is only a part of the forbidden set. There it would be harmful if θ changed the band (k_new, or k̂ mod 2 and k_gad). It does not: θ depends only on (t,a) and is K-invariant, so it changes k'' only by even vectors and leaves k_new alone; θ_C depends in addition only on u, and S_gad does not depend on k_u. So θw has only frequencies with k_new ≠ 0, S_new = 1 (k_gad ≠ 0, S_gad = 1), and the parts k_new = 0, k_gad = 0 are untouched. The text says exactly this.

**Lemma 2.5.** (i) x ↦ ∫g_r(t,x)dt is continuous and decreases to |F_x|, so Dini's argument applies; g_r has Lipschitz constant 1/r, which controls the fibre averages uniformly in x. (ii) There are finitely many J ⊂ Z/M, and F is closed. Correct.

**Lemma 2.6.** Lengths: ≥ P/4−1 ≥ P/5; ⌊s/2⌋ ≥ P/32−1 ≥ 3P/100 for P ≥ 800; ≥ P/4−1. (i) For π ∈ Π_e, π(n) = −1 gives |n|\_P ≤ P/8; for g_{e+1} it gives |n|\_P ≤ 3P/8. (ii) n ≡ 2r mod 3P with 1 ≤ r ≤ s/2 gives 0 < 2r ≤ s, so all five functions are −1. (iii) is the definition. I checked all cases by computer for e = 7, 8, 9. The modulus 3P in (ii) is necessary for g_{e+1}; the text uses 3P.

## 5. Section 3 (point (f))

**Lemma 3.1.** c_1²+c_2²+s_1²s_2² = 1+c_1²c_2² ≥ 1, so ρ is smooth. The shifts multiply (c_1, c_2, s_1s_2) by (ε_1, ε_2, ε_1ε_2); this gives the averages 0 and 1 and excludes frequencies in (2Z)².

**Lemma 3.2.** The 4s points z_i, z_i+½ are distinct (parity of P, and 1/3, 2/3 ∉ Z), and only f/P, f ∈ J, lie in P^{−1}Z. B_0 has frequencies |r| ≤ s, B_1 has frequencies 2r', |r'| ≤ s. If μ is orthogonal to V, then μB_0 = p_0 and μB_1 = p_1 on J^c with p_0, p_1 as stated. p_0B_1−p_1B_0 has degree ≤ 3s and vanishes at P ≥ 6s+1 points, so it is 0. At z_i+½ one has B_1 = 0 ≠ B_0, so p_1(z_i+½) = 0 and by ½-periodicity p_1(z_i) = 0. So p_1B_0 has at least a double zero at z_i, while B_1 has a simple zero there; so p_0(z_i) = 0 for all 2s values of i and p_0 = const·B_0. B_0 ≠ 0 on J^c, so μ is constant. Real parts are allowed because the conditions are symmetric under r → −r. Everything is correct; see also 9.2.

**Lemma 3.3.** |J^c| ≥ P−2s ≥ 4s+1 gives α_1; avg α_1α_2 = Σ_r α̂_1(r)α̂_2(−r) = 1, because for r ≠ 0 one factor is 0.

**Lemma 3.4.**
* Covers exist by compactness, since F^(i) ⊂ int F^(i+1). |J_β| ≤ ν_P(F^(2)), |J'_γ| ≤ ν_P(F^(3)), both ≤ 2s.
* Functions on the orbit space, composed with Φ, are invariant under t → t+1/P, because Φ(t+1/P,y') = Φ(t,y')+(1/P,0). So the conditions on n mod P are conditions on each P-fibre.
* First pair: the component of A = φ̄α_1/λ in the class r mod P is φ̄/λ times the component of α_1. It is 0 for 0 < |r|_P ≤ 2s and φ̄/λ for r = 0. The component of B = λα_2 is 0 for |r|_P > 2s and the constant λ for r = 0. So B has at most the frequency (0,0) in the class n ≡ 0, and A does not have it since ∫φ = 0. This is exactly the stated exception.
* ψ = φ−φ̄α_1α_2 vanishes on Φ^{−1}(F^(2)) and has sum 0 on each P-fibre (avg α_1α_2 = 1). So Lemma 3.2 applies on each fibre over U_β with one set J_β, and A_i^β is a fixed linear combination of the values of ψ on the sheets, hence smooth.
* ω_β and ω̃_β do not change classes mod P. Sum of products: φ̄α_1α_2+Σ_βω_βψ = φ. All factors vanish on Φ^{−1}(F^(1)).
* |A|, |B| ≤ C(P)||φ||_∞^{1/2}: only sup norms of φ̄, ψ enter, no derivative of φ, Φ or of the partitions. n_c = 1+2·#{β} is determined on T×Y, before Φ and φ are given.

## 6. Section 6, Lemma 6.1 (point (g))

1. (1±S_p)f = (1±1/p)f ± T_pf by Lemma 4.1(i), whose kernel I recomputed: κ_p(j) = (1+(j/p)√p)/p for j ≠ 0, κ_p(0) = 1/p. supp Q_K ⊂ [−ι,ι] with 2ι = 1/(200p) < 1/p, so the translates by j/p are disjoint and |T_pQ_K|, |T_pH_K| ≤ max_j|κ_p(j)| ≤ 2p^{−1/2}. They vanish for |t| ≤ 1/(100p).
2. Positivity: Lemma 2.2 with modulus pP. The zeros of θ_0 in a pP-fibre are at most P/50+1 < 45 consecutive points. R = {r ≡ 1 mod p, |r|\_P > P/8}: there S_p = g_7 = 1, so S_1 = 1 **for every L**. For r = 1+pr' one has e(−rj/(pP)) = e(−j/(pP))e(−r'j/P), r' runs through a progression in Z/P of length ≥ 3P/4−1, and the j are distinct mod P; so the vectors are independent. The same with a non-residue r_\* and |r|_P ≤ P/8 (length ≥ P/4−1 = 545.75). So c does not depend on L, and L can be chosen after c. No circularity.
3. ∫φ = −∫Q̃H̃+∫Q_KH_K = 0 by disjoint spectra, by x̃ = ỹ = 0 on the supports of Q_K, H_K, and by (5.0). F^(i) = {|t| ≤ i/(300p)}; ν_P(F^(3)) = 1 since 1/(50p) < 1/P. The two covers with two sets each have the required property. So n_c = 5 and C(3^7) is absolute.
4. (S1): the 0-band by step 2, the bands with exactly one k_{b^ν} ≠ 0 by Lemma 3.4 with S(0,k) = −1 for π = π^2_7; there are no other bands. (S2): g_7 or π^i_7 for |n| > L. (S3): x = y = 0 for |t| ≤ 1/(300p), and F_0 = {|t| ≤ 1/(400p)}. (S4): C_* = 3+15√3C(3^7). (S5): M/(200p)+1 ≤ M/400 for M ≥ 3^7. (S6): x̃ỹ+ΣA_νB_ν = 0.

## 7. Use of my statements in Sections 5 and 7

At each place I compared the hypotheses of the statement, as it is proved, with what is available there. All are met.

* **5.4: Lemma 2.5(i), (ii).** F and F^♯ are closed; sup_a|F_a| ≤ 10^{−3} and sup_u|On(u)| ≤ 5·10^{−4}; r_0 has to serve only the finitely many moduli M = 3^e,…,3^{e_+}. Correct.
* **5.5, Q_j: Lemmas 2.3 (m = 0), 2.6(i), 2.4.** Modulus P' = 3^{e+j−1}; exceptional frequencies |n| ≤ L_{j−1}; 2ν ≤ P'/200 ≤ |R^−|. c_0 depends on L_{j−1}, not on L_j. Correct.
* **5.5, H_j: Lemmas 2.3 (m = 0), 2.6(ii), 2.4.** Modulus M = 3^{e+j} ≤ 3^{e_+}; R^+\_{e+j−1} is a progression in Z/M with at least M/100 elements; 2ν ≤ M/200. Correct.
* **5.6(4), 5.7(1), 5.9: Lemma 3.1.** Different carriers use different variables, so the mixed terms average to 0. Correct.
* **5.6(7): Lemmas 2.2, 2.6(i), (iii), 2.4.** ν ≤ P/400; θ is K-invariant and independent of the new variables; the forbidden part is a tail of a function that is fixed before L_P. c_0 does not depend on L_P. Correct.
* **5.7(6): the same lemmas.** ν ≤ P/400+6·10^{−4}P; θ_C = θ(t,a)ϑ_3(t,u) keeps k̂ mod 2 and k_gad. Correct.
* **5.8(3): Lemmas 2.3 (general m, X = T^{m_n}), 2.5(ii), 2.6(i), (iii), 2.4.** N_j = N_1^j, so P | N_1 | N_2 | …; {S^D = −1} lies in {dist(n',N_1Z) ≤ L or n' mod P ∉ R^−}, and {S^D = 1} in the same set with R^0; 2ν ≤ 3.4·10^{−3}P ≤ P/5. c_0 depends on L = max(L_J,L_P,L_G), not on N_1. The norms ||θ_D∘Φ||\_{C^s} grow like a power of N_1, the errors decrease faster than every power. Correct.
* **5.9: Lemma 3.4.** Y = T^m×T^{m_n}, Y' = T^{m_n}, G(t,a_n) = (Nt,a_n), and P | N_j gives G(t+1/P,·) = G(t,·). F^(3) ⊂ (F^C)^{[r_1]} and ν ≤ 1.7·10^{−3}P ≤ 2s. ∫φ = 0, and φ = 0 on Φ^{−1}(F^(2)). C(P), n_c and |K_n| are fixed before L_1,…,N_1. The exception at (0,0) is built into S_+. Correct.
* **6.1: Lemmas 4.1(i), 2.2, 2.4, 3.1, 3.4.** See Section 6 above. Correct.
* **Section 7 of the text: Lemma 6.1, Theorem 1, Addendum.** (RR)(1)–(4) are verified for the limits q, h (I recomputed (7.1), the sums over i, and the bounds |q|, |h| ≤ ½ off F_0). The Addendum is used with 4K, which is even and ≥ 4. With d = a−b, j = a−d·wind f_1, f(x) = e(jx)f_1(dx), g(x) = e(jx)g_1(dx) one gets wind f = a and wind g = a−d = b, and f̂ = ĝ off j+4KdZ. Correct.

## 8. Search for hidden global failures

* **Contradictory conditions on a state.** (S1), (S3), (S6) and (5.0) are compatible: ∫QH = ∫Q_fH_f+∫xy = 0+0. A finer test is the "area" identity in 9.4: disjoint spectra force ∫x∂_ty = −π/8 at every stage, although |x|, |y| ≤ α_i → 0. The first state satisfies it exactly. No statement of the text bounds ∂_ty, so there is no contradiction; the frequencies must grow, and they do.
* **A constant that depends on something chosen later.** Order in my part: P = 3^7, then p, ι, θ_0, c, L, A_ν and B_ν. In Section 5: design objects (with P, F^(i), n_c, C(P), |K_n|, θ, θ_C, θ_D, μ), then L_1 < … < L_J, L_P, L_G, N_1. Each c_0 depends only on earlier choices.
* **Sets that are not closed.** F^C is closed: {ϱ ≥ 3ε_2} is compact in Ω and U_G is relatively closed in Ω. F^♯ is a finite union of translates of F.
* **Functions that are not smooth.** φ in 5.9 is 0 near the zeros of the denominator. A_i^β in Lemma 3.4 is multiplied by ω_β with support in U_β.
* **A frequency with two signs.** S^D is well defined because n+N·k determines (n,k) for |n|, |k| ≤ L < N_1/16. S_+ is even, also with the exception at (0,0), and (S2) is not disturbed because it concerns only |n| > L_0.
* **Bounds lost by a factor growing with the stage.** C(P), n_c, |K_n| and 1/c_0 grow, but they multiply only quantities that tend to 0 after these numbers are fixed. The factor ½ per stage comes from C_1/R with absolute C_1.

I found no such failure.

## 9. Second derivations

### 9.1 Lemma 2.3, direct proof of the Claim

Let Z = T×T^m×X, ν = ν_P(θ), |R| ≥ 2ν, V_j and W(J) as in the text. Constants:
* κ_0 > 0 with |Σ_{j∈J}u_jV_j| ≥ κ_0|u| for all J with |J| ≤ |R| (Lemma 2.1(i), finitely many J).
* κ_1 > 0 with max_g dist(u, W(J−g)) ≥ κ_1|u| for all u ∈ C^R and all J with |J| ≤ |R|/2. It exists because ∩_gW(J−g) = W(∩_g(J−g)) = 0 by Lemma 2.1(ii), and by compactness of the unit sphere.
* η ∈ (0,½), δ > 0 such that for every z = (t,y,x) ∈ Z there is J_z, |J_z| ≤ ν, with θ(t+τ+j/P,y,x) ≥ δ for |τ| ≤ η, j ∉ J_z. They exist by continuity of θ and a Lebesgue number of a finite cover of Z.
* 𝒦 and N_2 (depending on L, η) such that sup_T|ℓ|² ≤ 𝒦·N_1^{−1}Σ_{i/N_1∈U}|ℓ(i/N_1)|² for all trigonometric polynomials ℓ of degree ≤ L, all arcs U of length 2η, all N_1 ≥ N_2 (finite dimension, translation invariance, Riemann sums).

Let P | N_1, N_1 ≥ N_\* = max(2L+1,N_2), and let v be as in the Claim with avg|v|² = 1. Put ε² = avg θ|v|² and v_j(i) = v(i+jN_1/P). For p(τ) = (p_r(τ))\_{r∈R}, p_r(τ) = Σ_{|s|≤L, s≡r mod P} v̂(s)e(sτ), we have **exactly** p(i/N_1) = P^{−1}Σ_jv_j(i)V_j and p(τ+g/P) = D_gp(τ).

(a) Fix an arc U of length 2η and its set J_U (from the midpoint of U). Let S_U(i) = Σ_{j∉J_U}|v_j(i)|². Then N_1^{−1}Σ_{i/N_1∈U}S_U(i) ≤ Pε²/δ. By Cauchy–Schwarz dist(p(i/N_1), W(J_U))² ≤ S_U(i). The norm equivalence, applied to the components of p orthogonal to W(J_U), gives
 dist(p(τ), W(J_U)) ≤ (𝒦P/δ)^{1/2}ε for **all** τ ∈ T.
Since p(τ) = D_gp(τ−g/P) and D_gW(J_U) = W(J_U−g), the same bound holds for dist(p(τ), W(J_U−g)), all g. So |p(τ)| ≤ κ_1^{−1}(𝒦P/δ)^{1/2}ε for all τ.

(b) For any arc U of length 2η: Σ_{j∈J_U}v_jV_j = Pp−Σ_{j∉J_U}v_jV_j gives Σ_{j∈J_U}|v_j(i)|² ≤ 2P²κ_0^{−2}(|p(i/N_1)|²+S_U(i)) for i/N_1 ∈ U. With (a), N_1^{−1}Σ_{i/N_1∈U}|v(i)|² ≤ C_5ε². T is covered by at most 1/(2η)+2 such arcs, so 1 = avg|v|² ≤ (1/(2η)+2)C_5ε².

So avg θ|v|² ≥ c·avg|v|², where c depends only on P, R, ν, δ, η, L. In particular c is independent of N_1 ≥ N_*, of N_2,…,N_m and of (t_0,y,x). ∎

### 9.2 Key step of Lemma 3.2 without double zeros

2 sin 2πu = (2 sin πu)(2 cos πu), so B_1(x) = B_0(x)B_0(x+½). From p_0B_1 = p_1B_0 we get p_1(x) = p_0(x)B_0(x+½). Since p_1 is ½-periodic, p_0(x)B_0(x+½) = p_0(x+½)B_0(x). At x = z_i the right side is 0 and B_0(z_i+½) ≠ 0, so p_0(z_i) = 0 for i = 1,…,2s, and p_0 = const·B_0. ∎ (Since avg(A_0B_0) = avg(A_1B_1) = 0 by the spectral conditions, V is exactly {φ = 0 on J, Σφ = 0}.)

### 9.3 (RR) has no solution with periodic signs (point (b))

Claim. Let q, h satisfy (RR) with b of bounded variation. Then there are no M ≥ 1, no even M-periodic σ : Z → {±1} and no finite E ⊂ Z with q̂(k) = 0 if σ(k) = −1, k ∉ E, and ĥ(k) = 0 if σ(k) = 1, k ∉ E.

Proof. We may assume E = −E. Write q = q_1+T_1, h = h_1+T_2, where T_1, T_2 are the parts with frequencies in E. For all t, t' we have Σ_{j mod M}q_1(t+j/M)h_1(t'+j/M) = 0, since only pairs k+k' ≡ 0 mod M contribute and then σ(k') = σ(k). For a finite set 𝒫 ⊂ T that is invariant under translation by 1/M, with successor map s ↦ s⁺, let Σ_𝒫(u,v) = Σ_{s∈𝒫}u(s)(v(s⁺)−v(s)). Then Σ_𝒫(q_1,h_1) = 0. If the mesh tends to 0, then
Σ_𝒫(T_1,h_1)+Σ_𝒫(q_1,T_2)+Σ_𝒫(T_1,T_2) → −∫h_1T_1'+∫q_1T_2'+∫T_1T_2', and each Fourier term of these three integrals contains a factor q̂(k)ĥ(−k) = 0. So Σ_𝒫(q,h) → 0.
On the other hand, outside the open arc C° = (c_0,c_3) the point (q,h) moves on the cross {qh = 0}. Each τ_0 has arbitrarily small neighbourhoods V(τ_0) such that for τ ∈ V(τ_0) the points (q,h)(τ+j/M) and (q,h)(τ_0+j/M) lie in one common closed half-axis, for all j with both arguments outside C° (if (q,h)(τ_0+j/M) = (0,0), it lies in all four). Take the V(τ_0) to be arcs with centre τ_0, not containing c_0, c_3 if τ_0 ≠ c_0, c_3 (all mod 1/M), and take a minimal finite cover of the circle T/(M^{−1}Z) by such arcs V(τ_i); it contains V(c_0) and V(c_3). Let 𝒫 consist of the centres τ_i and of one point of V(τ_i)∩V(τ_{i+1}) between each two consecutive centres, and of all translates by j/M. Then c_0, c_3 ∈ 𝒫, and for s ∈ 𝒫 outside [c_0,c_3) the points (q,h)(s), (q,h)(s⁺) lie in one common half-axis, so q(s)(h(s⁺)−h(s)) = 0. So Σ_𝒫(q,h) is the sum over s ∈ [c_0,c_3), and it tends to ∫_Cq dh = π/8. Contradiction. ∎

### 9.4 Area identity (consistency test)

For a state, disjoint spectra give ∫∫Q∂_tH = 0. Since x = y = 0 near F, and Q_fH_f = 0 for t ∉ F_0, this means ∫∫x∂_ty = −∫Q_KdH_K = −π/8 at every stage. For the first state before the default-sign correction: Σ_{j≠0}κ_p(j)² = 1−1/p² (Parseval), so ∫(Q_0−Q_K)∂_t(H_0−H_K) = −(1−1/p²)^{−1}(1−1/p²)π/8 = −π/8. This agrees.

## 10. Numerical tests (my own programs, in `checks/sign-partners-audit-a`; evidence only, not proof)

* **t1, Theorem 1 and Addendum.** 200 random pairs (q,h) with (2)–(4) but **without** (1), b up to π, K = 4, 6, 8, 10, 16, 30. The identities for the sums, the moduli, the gluing, f̂ = ĝ off KZ, f̂−ĝ = 2q̂ and f̂+ĝ = (8i/K)ĥ hold up to 5·10^{−15}. wind f − wind g = 1 in all cases (wind f = 1, wind g = 0 for K = 4).
* **t2, Lemma 2.3.** P = 27, three zero sets with ν = 3, L = 0, 6, 20, N_1 = 54, 108, 216, 432. For |R| = 2ν the smallest eigenvalue stays positive when N_1 grows and does not decrease to 0. For |R| = ν−1 it is 0. For N_1 = 54, L = 20 it is 0, so a condition N_1 ≥ N_* is needed.
* **t3, Lemma 2.6.** All residues mod 3P for e = 7, 8, 9, and all inequalities 2ν ≤ |R| used in Section 5: correct.
* **t4, Lemma 3.2.** Exact ranks modulo a prime for P = 27, 81, 243, 729, 2187 and many sets J with 0 ≤ |J| ≤ 2s: the orthogonal complement of V consists exactly of the constants.
* **t5b, Lemma 6.1.** The whole first state with the true P = 2187 and p = 53 (and with P = 243, p = 13): √p·sup|x̃| = 1.13 and √p·sup|ỹ| = 0.60 (claim: ≤ 3); forbidden spectra ≤ 5·10^{−16}; ∫x̃ỹ = 3·10^{−22}; n_c = 5; ΣA_νB_ν = φ up to 6·10^{−17}; A_ν = B_ν = 0 for |t| ≤ 1/(300p).
* **t5c, area identity 9.4 for the first state.** −0.390222363 on both sides (the discrete value of −π/8 on my grid).
* **t6, Lemma 3.4.** Φ(t,y') = (t,Nt+y'), a real cover of the orbit space, N = 27, 81, 216, 2700: products and spectra correct up to 4·10^{−14}; the bounds do not grow with N; the first B has mean λ and the first A has mean 0, which is the exception at (0,0).
* **t7, Lemma 3.1.** Correct.
* **t8, Claim in 6.1(2).** P = 81, p = 13, 17, 29, 37, L from 0 to half the grid size: the smallest eigenvalues are ≥ 0.51 on {S_1 = −1} and ≥ 0.24 on {S_1 = 1}, always above the L-independent bound obtained from R.
* **t9c, step 5.8.** Toy model with P = 27 (the text has P ≥ 3^7; the proofs of the lemmas used here only need 6s+1 ≤ P), one fast variable and ν = 2, so that 2ν = 4 ≤ |R^−| = 6, |R^0| = 7 and ν ≤ 2s: default sign, descent a = N_1t with N_1 = 3^5, 3^6, 3^7, sign S^D, correction. The errors before the correction are 2·10^{−4}, 4·10^{−7}, 10^{−13}. The smallest eigenvalues are 2.31·10^{−2} and 6.02·10^{−4} for all three N_1, the same as before the descent.
* **t10, step 5.9 for the same toy, N_1 = 3^5.** φ = −Q^DH^D, Φ(t) = (t,N_1t), a real cover of the orbit space. ΣA_νB_ν = φ up to 3·10^{−17}; forbidden spectra ≤ 2·10^{−14}; the first B has mean λ, the first A has mean 0; all factors are 0 on Φ^{−1}(F^(1)). The flux Q^DH^D+ΣA_νB_ν is ≤ 8·10^{−10}, which is the interpolation error of my grid on the frozen set (before the step it was 3·10^{−3}).

Two of my first tests used data that violate the hypotheses, and I repeated them with admissible data: the first run of t5 had p = 13 with P = 2187, against p > P/50 (finding 8), and the first version of t9 had ν = 4, so 2ν > |R|. In t9 and t9c small values (≤ 10^{−4}) on the frozen set after the descent are interpolation errors of my grid; they decrease on a finer grid (t9b).

## 11. What I did not check

* Section 4 and the parts of Section 5 that do not use my statements belong to the other referees. I read them completely, recomputed the main identities ((5.7), the flux in 5.7(3), the sizes in 5.7(5), (5.13)) and found no error, but this is an observation, not an audit.
* I did not check the statements about the literature in Sections 8 and 9 (they are not used in the proof), nor the numbers in Section 10.
