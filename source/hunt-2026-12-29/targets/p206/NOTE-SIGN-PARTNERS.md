*Proof by an AI agent (Grok Bot using Grok Build), 30 December 2026. No human has checked it. This is version 3 of the agent's text (sha256 f5b5c5f3454735f812e755fcda80f91ee6923fad4f27eb4b5d992ef96a81ddeb); only the title, the paragraph on the status and the names of files were changed for this folder. The audits `AUDIT-SIGN-PARTNERS-A.md` to `AUDIT-SIGN-PARTNERS-D.md` read version 1 (sha256 c21b3fa010bd3cf0b7fe200a3c62ad7e2fec91288c6524b275e02fc88c82e34f). Version 3 differs from it by the corrections that these audits and the author's own readers proposed; no statement was changed, and no step of the proof was wrong.*

# Sign partners: circle maps with ghat(n) = ± fhat(n) for all n and different winding numbers

**Result: the answer to the question of Bourgain and Kozma is yes, for every pair of winding numbers.** Written by an AI agent. **Status: four audits by AI agents, no human check.** The four audits were made by other AI agents of the same project, who had no part in writing the text: A (Sections 1, 2, 3, 6 and their use in Sections 5 and 7), B (Section 4 and 5.1–5.7), C (5.4, 5.8, 5.9, 7, 8, 9), D (the whole text). None of them found a gap or a mathematical error in the proof; the verdict of A, B and D is "valid", that of C is "valid with minor fixes". Their findings concern wording, missing references, credits and small omissions. They read version 1 of this text. This is version 3; it contains the corrections which they proposed. A fifth audit, of the special form (`NOTE-SPECIAL-FORM.md`) for a given solution of (RR), found no gap in the proof of Theorem S; it found one false sentence in a remark, which no proof uses (it is corrected there). In addition, several AI agents started by the author checked the text internally. A second, independent proof for winding numbers of equal parity is in `INDEPENDENT-PROOF.md`. No human has checked the proof.

Notation. T = R/Z, e(x) = exp(2πix), fhat(n) = ∫_T f(x) e(−nx) dx, wind(f) = winding number of a continuous f : T → S^1.
"Sign partners" means: for every integer n (n = 0 included) ghat(n) = fhat(n) or ghat(n) = −fhat(n).

> **MAIN THEOREM.** For all integers a, b there are continuous functions f, g : T → S^1 with ghat(n) ∈ {fhat(n), −fhat(n)} for every integer n, wind(f) = a and wind(g) = b.
> If a ≠ b, then for every K ≥ 1 they can be chosen such that ghat(n) = fhat(n) for all n outside one residue class mod K.

## 0. Plan of the proof

* Section 1 replaces the nonlinear problem by a problem (RR) for two REAL functions q, h on T: disjoint spectra; (q,h) runs through a fixed loop ("kink") on an interval C; off C we have qh = 0 and |q| < 1. This gives a pair with wind(f) − wind(g) = 1, and all other pairs follow.
* (RR) is solved by an iteration. Stage i has two smooth functions Q, H on a torus T × T^m (t = slow variable, a ∈ T^m = fast variables) with exactly disjoint spectra; the spectra are separated by a sign S(n,k) = ±1. On a closed "frozen" set F we already have QH = 0 (or the kink).
 Off F both functions are at most α_i in size ("active part" x, y). One stage makes the active part half as large, changes the values by at most C·2^l·α_i, and freezes a new set of measure ≤ l2^{−l}, where 2^l grows like i². At the end of a stage the old fast variables a are replaced by Nt = (N_1t,…,N_mt) with huge powers N_j of 3.
* Two obstacles: (1) *Flux.* Disjoint spectra imply ∫QH = 0; in the fast variables a stronger form of this is needed: xy has average 0 over the orbits of a group K ≅ (Z/2)^{m''} (condition (S6)). It is carried along exactly.
 (2) *Exactness.* The substitution a = Nt produces tiny errors in the disjointness of the spectra. They are removed by corrections that vanish near F. This needs bounds ∫θ|h|² ≥ c∫|h|² for functions h with restricted spectrum, where θ vanishes near F; this is the reason for the 3^e-periodic "default" sign patterns.

Conventions. All functions are C^∞ and real-valued unless something else is said (e(·) and Fourier coefficients are complex, of course). On T^d the distance is the maximum of the distances ||·|| to the nearest integer of the coordinates.
For a closed set F, F^[r] is the closed r-neighbourhood. For a function f on T^d, spec f ⊂ Z^d is the set of frequencies with non-zero Fourier coefficient. A **sign** on Z^d is a function S : Z^d → {1,−1} with S(−ξ) = S(ξ).
If spec Q ⊂ {S = 1} and spec H ⊂ {S = −1} then ∫QH = 0. A set 𝒱 ⊂ Z^d is symmetric if −𝒱 = 𝒱; P_𝒱 is the orthogonal projection of L²(T^d) onto the functions with spectrum in 𝒱; for symmetric 𝒱 it maps real functions to real functions.
|r|_P is the distance of the integer r to PZ. For functions f on Z/P: fhat(r) = P^{−1} Σ_j f(j) e(−rj/P). |E| is the measure of E or the number of elements of a finite set E. "avg" is an average, 𝔼 an average over a finite set of signs.
Some letters have more than one meaning. The main cases are:
* K is an integer in the Main Theorem (a modulus) and in Section 1 (the number of sheets), and a group of translations in Section 5.
* b is a function in (RR) and in 5.1, while b^ν, b^G, b_+^ν are variables.
* C = [c_0,c_3] is an arc, while C_1, C_2, C_3, C_*, C_K, C(P) are constants. c_0 is always the first point of this arc; the positivity constants of Section 5 are called c_pos.
* p is a prime in Sections 6 and 7, and a point of T^D in 5.6. q is a function in (RR) and in Section 7, and a prime in Lemma 4.1 and in 5.6 (q_0 and q^♯ in 5.6 are functions).
* f is a map from T to S^1 in the theorems and in Section 1, and the cut-off function f(v) in 4.5 and 5.7. F is a closed set, but F_l in Step 4 of Section 1 is a function.
* φ is a function whose sum or integral is 0 in Section 3, 5.9 and 6.1(3), and the function Rw_1+w_2+…+w_l of the gadget in Lemma 4.4 and in 4.5 (φ̃ in 4.5 and 5.7); φ^± in Section 1 are angles.
* J is a set of indices in Sections 2 and 3, and the number e_+−e of substeps in 5.5. R is a set of residues in Section 2 and in 6.1(2) (R^−_e, R^+_e, R^0_e also in Section 5), and an integer in Lemma 4.4, in Proposition 5.3 and in Section 7.
* A, B are functions in Section 3, sets of residues in Lemma 2.1, and sets of points of a cube in Lemma 4.4, in 4.5 and in 5.7; A_ν, B_ν, A_G, B_G are functions. As upper indices A, B, C, D stand for the steps in 5.5–5.8.
* M is the number of points of a fibre in Lemma 2.5, (S5), (5.1) and (5.14), and the integer in the definition of the cells in 5.6(2). m is the number of fast variables, and a weight in the proof of Lemma 4.4.
* δ is the small number of Proposition 5.3, and δ_i is its value at the i-th stage in Section 7; δ_* is a parameter inside one stage (5.4–5.7).
* H, H_f, H_K are functions, while H^s is a Sobolev space. q_1 is a prime in 4.2 and 5.6, while q_i (i ≥ 1) is a function in Section 7. Some letters have a further meaning in one place only: K is a finite set in Lemma 4.3, b is a point of T² in Lemma 3.1, φ is a function on Z/P in Lemma 2.1(iii), δ is a small number in the proof of Lemma 2.3 and in Lemmas 2.5 and 4.3, and A is an exponent in O(N_1^{−A}) in 5.8.

## 1. The relaxed problem

**(RR)** Continuous functions q, h : T → R such that

 (1) qhat(k) hhat(k) = 0 for every integer k (k = 0 included);
 (2) there are points c_0 < c_1 < c_2 < c_3 of an arc C = [c_0,c_3] ≠ T and a continuous b : [c_0,c_2] → [−π/2, π] with b(c_0) = −π/2, b ≤ 0 on [c_0,c_1], b(c_1) = 0, b ≥ 0 on [c_1,c_2], b(c_2) = π/2 such that
 q = cos b, h = 0 on [c_0,c_1]; q = cos b, h = ½ sin b on [c_1,c_2]; q = 0, h = ½ on [c_2,c_3];
 (3) off C: q h = 0 and |q| < 1, |h| ≤ 1;
 (4) q = h = 0 on some open interval I disjoint from C.

**Theorem 1.** If (RR) has a solution, then there are continuous f, g : T → S^1 which are sign partners and satisfy wind(f) − wind(g) = 1.

Proof. *Step 1, four functions p_l.* For (a,h) ∈ [−1,1]² with ah = 0 put h^+ = max(h,0), h^− = max(−h,0), φ^± = arccos(1−2h^±) ∈ [0,π], r = sqrt(1−a²) and
 P_1 = i r e^{iφ^−}, P_2 = i r e^{−iφ^−}, P_3 = −i r e^{iφ^+}, P_4 = −i r e^{−iφ^+}.
These are continuous functions of (a,h) on the closed set {ah = 0}. We have
 (P_1+P_2+P_3+P_4)/4 = i r (cos φ^− − cos φ^+)/2 = i r (h^+ − h^−) = i r h = i h,
because r = 1 when h ≠ 0. If a = 0 then |P_l| = 1. If a ≠ 0 then h = 0, φ^± = 0 and P_l = ± i sqrt(1−a²). So in all cases
 |P_l + a| = |P_l − a| = 1. (1.1)
For (a,h) = (0,0): (P_1,…,P_4) = (i,i,−i,−i). For (a,h) = (0,½): φ^+ = π/2 and (P_1,…,P_4) = (i,i,1,−1).

Let y_0 be the midpoint of I = (u,v). We may translate q and h (this does not change (1)–(4)), so let y_0 = 0; identify T with [0,1]. Then (0,v) and (u+1,1) are the two halves of I, and C ⊂ (0,1). We define continuous p_1,…,p_4 on [0,1] such that everywhere
 (p_1+…+p_4)/4 = i h and |p_l + q| = |p_l − q| = 1. (1.2)
 * Outside C and I: p_l(y) = P_l(q(y),h(y)).
 * On [c_0,c_2]: with s = |sin b| let (p_1,p_2,p_3,p_4) = (is, is, i sin b, −is). The sum is i(s + sin b), that is 0 on [c_0,c_1] and 2i sin b = 4ih on [c_1,c_2]; |p_l ± q|² = sin²b + cos²b = 1. At c_0 we get (i,i,−i,−i), as in the first case. At c_2 we get (i,i,i,−i).
 * On [c_2,c_3]: (p_1,p_2,p_3,p_4) = (i, i, e^{iψ}, −e^{iψ}) with a continuous ψ from π/2 (at c_2) to 0 (at c_3). The sum is 2i = 4ih and q = 0. At c_3 we get (i,i,1,−1), as in the first case.
 * On [0,v]: constant = (i,i,−i,−i). On [u+1,1]: p_1 = i, p_3 = −i, p_2 = i e^{iψ}, p_4 = −i e^{iψ} with a continuous ψ from 0 to π. Here q = h = 0 and the sum is 0. At u+1 we have (i,i,−i,−i), and at 1 we have (i,−i,−i,i). Hence
 p_l(1) = p_{l+1}(0) for l = 1,…,4 (indices mod 4). (1.3)

*Step 2, f and g.* For x = (y+l−1)/4, y ∈ [0,1], l = 1,…,4, put f(x) = p_l(y) + q(y), g(x) = p_l(y) − q(y). By (1.3) and the periodicity of q these are well defined continuous functions T → S^1.

*Step 3, signs.* f(x) − g(x) = 2q(4x), and Σ_{j=0}^{3} (f+g)(x+j/4) = 2 Σ_l p_l(4x mod 1) = 8 i h(4x). So for n not divisible by 4: fhat(n) − ghat(n) = 0. For n = 4k:
 fhat(n) − ghat(n) = 2 qhat(k) and fhat(n) + ghat(n) = 2 i hhat(k).
By (1) one of the two is 0. So ghat(n) = ± fhat(n) for all n.

*Step 4, winding numbers.* Let F_l = p_l + q, G_l = p_l − q on [0,1]. We follow the argument of F_l/G_l. At all points with q = 0 we have F_l = G_l; such points are 0, 1, c_0, c_2, c_3 and all of [c_2,c_3].
On [c_0,c_2]: F_3 = e^{ib}, G_3 = −e^{−ib}, F_3/G_3 = −e^{2ib}, and the argument increases by 2π. For l = 1, 2: F_l = e^{i|b|} (since |b| ≤ π, we have |sin b| = sin|b|), G_l = −e^{−i|b|}, F_l/G_l = −e^{2i|b|}; for l = 4: F_4/G_4 = −e^{−2i|b|}. Since |b| = π/2 at c_0 and at c_2, the increment is 0 for l = 1, 2, 4.
Off C: |F_l − G_l| = 2|q| < 2, so F_l/G_l never equals −1. So along each of the two components of [0,1]∖C the function F_l/G_l has the value 1 at both end points and avoids −1; the increment of its argument is 0.
Altogether the argument of f/g increases by 2π along T: wind(f) − wind(g) = wind(f/g) = 1. ∎

**Addendum.** For every even K ≥ 4 one can choose f, g in Theorem 1 such that moreover ghat(n) = fhat(n) for all n not divisible by K.

Proof. Use K sheets instead of 4: outside I let p_1,…,p_4 be as above, and for l = 5,…,K let p_l = ε_l i sqrt(1−q²), where ε_l = ±1 with K/2−2 signs of each kind. Then Σ_{l≤K} p_l = 4ih and |p_l ± q| = 1. On I we have q = h = 0, and a value i and a value −i can be interchanged by (ie^{iψ}, −ie^{iψ}), 0 ≤ ψ ≤ π, while the other values are constant.
By finitely many such steps we get p_l(1) = p_{l+1}(0), indices mod K. For x = (y+l−1)/K let f(x) = p_l(y)+q(y), g(x) = p_l(y)−q(y). As in Step 3: fhat(n) = ghat(n) if K ∤ n, fhat(Kk)−ghat(Kk) = 2qhat(k), fhat(Kk)+ghat(Kk) = (8i/K)hhat(k). In Step 4 the sheets l ≥ 5 contribute 0, because on [c_0,c_2] F_l/G_l = −e^{±2i|b|}. ∎

(Remark, not used. (1) means ∫ q(y)h(y+t)dy = 0 for all t. If h had bounded variation, the derivative of this integral at t = 0 would be ∫q dh = ∫_C q dh = π/8, since q dh = 0 off C. If q had bounded variation, the derivative would be −∫h dq = −∫_C h dq = ½∫_0^{π/2} sin²b db = π/8 in the same way. So in a solution neither q nor h has bounded variation: infinitely many scales are needed.
This is the form of the known obstruction "f − g of bounded variation implies equal winding numbers" in the relaxed problem.)

## 2. Positivity on restricted spectra, corrections, sign patterns

For J ⊂ Z/P and R ⊂ Z/P let V_j = (e(−rj/P))_{r∈R} ∈ C^R (j ∈ Z/P), W(J) = span{V_j : j ∈ J}. A **progression** in Z/P is a set {r_0 + id : 0 ≤ i < |R|} with gcd(d,P) = 1, |R| ≤ P.

**Lemma 2.1.** Let R ⊂ Z/P; in (i) and (ii) let R be a progression. (i) If |J| ≤ |R|, then the vectors V_j, j ∈ J, are linearly independent. (ii) If |A ∪ B| ≤ |R|, then W(A) ∩ W(B) = W(A∩B).
(iii) If φ : Z/P → C is supported in J and φhat(r) = 0 for r ∈ R, and (V_j)_{j∈J} is independent, then φ = 0.

Proof. The i-th entry of V_j is e(−r_0 j/P) z_j^i with z_j = e(−dj/P); the z_j are distinct. So (i) is Vandermonde. (ii) follows from (i) for A∪B. (iii): Σ_{j∈J} φ(j) V_j = 0. ∎

The *P-fibre* of (t,x) ∈ T × X is {(t+j/P, x) : j ∈ Z/P}. For θ ≥ 0 on T × X let ν_P(θ) be the maximal number of zeros of θ in a P-fibre. For a closed set F ⊂ T×X let ν_P(F) be the maximal number of points of F in a P-fibre.

**Lemma 2.2.** Let X be a torus, θ ≥ 0 continuous on T × X, R ⊂ Z/P. Suppose that for every (t,x) the vectors V_j with θ(t+j/P,x) = 0 are independent in C^R (for a progression R it is enough that |R| ≥ ν_P(θ)). Then there is c = c(θ,P,R) > 0 with
 ∫ θ |h|² ≥ c ∫ |h|² for all h ∈ L²(T×X) with spec h ⊂ {(n,k) : n mod P ∉ R}.

Proof. For almost all (t,x) the vector v_j = h(t+j/P,x) satisfies P^{−1} Σ_j v_j e(−rj/P) = Σ_{n≡r} h_n(x) e(nt) = 0 for r ∈ R (h_n = n-th Fourier coefficient in t). On the compact set of all (t,x,v), |v| = 1, vhat = 0 on R, the continuous function
Σ_j θ(t+j/P,x)|v_j|² is positive by Lemma 2.1(iii). So it is ≥ c for some c ∈ (0,1]. Integrate over (t,x). ∎

Note that c does not depend on the set of allowed frequencies. The next lemma allows an exceptional set of frequencies (all (n,k) such that n has at most the distance L from N_1Z; for m = 0 all (n,k) with |n| ≤ L) and fast variables; c does not depend on N.

**Lemma 2.3.** Let θ ≥ 0 be continuous on T × T^m × X (X a torus, m ≥ 0), R a progression in Z/P with |R| ≥ 2ν_P(θ), and L ≥ 0. There are c ∈ (0,1] and N_* such that for all integers P | N_1 | N_2 | … | N_m with N_1 ≥ N_*, N = (N_1,…,N_m), and all h ∈ L²(T×X) with
 spec h ⊂ {(n,k) : n mod P ∉ R or dist(n, N_1 Z) ≤ L}
we have ∫ θ(t,Nt,x)|h(t,x)|² dt dx ≥ c ∫|h|². For m = 0 this holds for spec h ⊂ {n mod P ∉ R or |n| ≤ L}.

Proof. On a coset t_0 + N_1^{−1}Z/Z the vector Nt is constant. By restriction to these cosets it is enough to prove the following (for m = 0 use one N_1 ≥ N_* with P | N_1):

*Claim.* There are c, N_* such that for P | N_1, N_1 ≥ N_*, (t_0,y,x) ∈ T×T^m×X and v : Z/N_1 → C with vhat(s) = 0 for all s with s mod P ∈ R and |s|_{N_1} > L: Σ_i θ(t_0+i/N_1,y,x)|v(i)|² ≥ c Σ_i |v(i)|².

Suppose not. Then there are N_1 → ∞, (t_0,y,x) → (t*,y*,x*) and v = v^{(N_1)} with avg|v|² = 1 and avg θ|v|² → 0. For r ∈ R let v_r(i) = P^{−1} Σ_j v(i + jN_1/P) e(−rj/P) = Σ_{s≡r mod P} vhat(s) e(si/N_1); here only |s| ≤ L contributes, and |vhat(s)| ≤ 1.
After passing to a subsequence v_r(i) − p_r(i/N_1) → 0 uniformly, where p_r is a trigonometric polynomial with frequencies s ≡ r mod P, |s| ≤ L. Put p = (p_r)_{r∈R} : T → C^R.

For τ ∈ T let J(τ) = {j : θ(t\*+τ+j/P,y\*,x\*) = 0}; |J(τ)| ≤ ν = ν_P(θ). Every τ_0 has a neighbourhood U such that θ(t_0+τ+j/P,y,x) ≥ δ > 0 for τ ∈ U, j ∉ J(τ_0) and N_1 large. So
 the average over i of 1[i/N_1 ∈ U]|v(i+jN_1/P)|² tends to 0 for j ∉ J(τ_0). (2.1)
Since (v_r(i))\_r = P^{−1} Σ_j v(i+jN_1/P) V_j, (2.1) shows that every linear functional ℓ on C^R which vanishes on W(J(τ_0)) satisfies ∫_U |ℓ(p(τ))|² dτ = 0. The trigonometric polynomial ℓ∘p vanishes on U, so everywhere. Hence p(τ) ∈ W(J_1) for ALL τ, with one fixed J_1 = J(τ_0).
Moreover p_r(τ+g/P) = e(rg/P) p_r(τ), and diag(e(rg/P)) maps V_j to V_{j−g}. So p(τ) ∈ W(J_1 − g) for all g ∈ Z/P. As |R| ≥ 2ν, repeated use of Lemma 2.1(ii) gives p(τ) ∈ W(∩_g (J_1 − g)) = W(∅) = 0 (J_1 ≠ Z/P because |J_1| ≤ |R|/2 < P). So v_r → 0 uniformly for r ∈ R.
Now let τ_0 and U be as above. By (2.1), Σ_{j∈J(τ_0)} v(i+jN_1/P) V_j → 0 in the mean square over i/N_1 ∈ U, and the V_j, j ∈ J(τ_0), are independent. So (2.1) holds for all j. Cover T by finitely many such U: avg|v|² → 0, a contradiction. ∎

**Lemma 2.4 (corrections).** Let θ ∈ C^∞(T^d), θ ≥ 0, let 𝒱 ⊂ Z^d be symmetric and c ∈ (0,1] with ∫θ|h|² ≥ c∫|h|² for all h ∈ L² with spec h ⊂ 𝒱. Let ψ ∈ C^∞(T^d) be real with spec ψ ⊂ 𝒱. Then there is a real w ∈ C^∞(T^d) with spec w ⊂ 𝒱 and P_𝒱(θw) = ψ, and for all s
 ||w||\_{H^s} ≤ C(s,d) c^{−s−1} (1+||θ||\_{C^s})^s ||ψ||_{H^s}.

Proof. On L²_𝒱 = {h : spec h ⊂ 𝒱} the operator A h = P_𝒱(θh) is selfadjoint and ≥ c, so w = A^{−1}ψ exists, is unique, and is real because its complex conjugate is also a solution. P_𝒱 commutes with translations. Taking difference quotients of P_𝒱(θw) = ψ we get w ∈ H^1 and
P_𝒱(θ ∂_i w) = ∂_i ψ − P_𝒱((∂_iθ) w); by induction w ∈ H^s for all s and P_𝒱(θ∂^β w) = ∂^β ψ − Σ_{0≠γ≤β} binom(β,γ) P_𝒱(∂^γθ ∂^{β−γ}w), so ||∂^βw|| ≤ c^{−1}(||∂^βψ|| + C||θ||\_{C^s}||w||_{H^{|β|−1}}), |β| ≤ s. ∎

*How it is used.* If a real function Q has a small part ψ = P_𝒱 Q in a forbidden set 𝒱, then Q − θw (with w from the lemma) has no spectrum in 𝒱, and it is equal to Q where θ = 0. Note that θw can have spectrum outside 𝒱.

**Lemma 2.5 (fibre counts).** Let X be a torus and F ⊂ T×X closed, F_x = {t : (t,x) ∈ F}. (i) For every δ > 0 there is M_0 with ν_M(F) ≤ (sup_x |F_x| + δ) M for all M ≥ M_0. (ii) For every M there is r > 0 with ν_M(F^[r]) = ν_M(F).

Proof. (i) Let g_r = max(0, 1 − dist(·,F)/r). As r ↓ 0 the continuous functions x ↦ ∫ g_r(t,x)dt decrease to |F_x|. By compactness (as in Dini's theorem) there is r with ∫g_r(t,x)dt ≤ sup|F_x| + δ/2 for all x. The average of g_r over an M-fibre differs from ∫g_r(t,x)dt by at most the modulus of continuity of g_r at 1/M.
(ii) Otherwise there are r_l → 0, points (t_l,x_l) → (t,x) and a fixed J ⊂ Z/M with |J| > ν_M(F) and (t_l+j/M,x_l) ∈ F^[r_l] for j ∈ J. In the limit (t+j/M,x) ∈ F for j ∈ J, a contradiction. ∎

**Sign patterns.** Let e ≥ 7, P = 3^e, s = s_e = ⌊P/16⌋. We define four even functions Z → {±1} with period P:
 g_e(n) = −1 iff |n|_P ≤ P/8;
 π^0_e(n) = −1 iff |n|_P ≤ s;
 π^1_e(n) = −1 iff n ≡ 2r mod P for some |r| ≤ s;
 π^2_e(n) = −1 iff 0 < |n|_P ≤ 2s;
and Π_e = {g_e, π^0_e, π^1_e, π^2_e}.

**Lemma 2.6.** Let e ≥ 7, P = 3^e. The set R^−_e = {r ∈ Z/P : 3P/8 < r < 5P/8} is a progression in Z/P of length ≥ P/5. The set R^+\_e = {2,4,…,2⌊s_e/2⌋} is a progression in Z/3P of length ≥ 3P/100. The set R^0_e = {|r|\_P ≤ P/8} is a progression in Z/P of length ≥ P/5.
 (i) If π ∈ Π_e ∪ {g_{e+1}} and π(n) = −1, then n mod P ∉ R^−_e. (ii) If π ∈ Π_e ∪ {g_{e+1}} and π(n) = 1, then n mod 3P ∉ R^+_e. (iii) If g_e(n) = 1, then n mod P ∉ R^0_e.

Proof. P ≥ 2187. The lengths are ≥ P/4 − 1, ≥ P/32 − 1 ≥ 3P/100 and ≥ P/4 − 1; the differences 1, 2, 1 are prime to 3. (i) For π ∈ Π_e, π(n) = −1 implies |n|\_P ≤ P/8. If g_{e+1}(n) = −1 then n ≡ j mod 3P with |j| ≤ 3P/8, so |n|\_P ≤ 3P/8. (ii) Let n ≡ 2r mod 3P, 1 ≤ r ≤ s/2. Then 0 < 2r ≤ s, so all
π ∈ Π_e have π(n) = −1, and g_{e+1}(n) = −1 since 2r ≤ 3P/8. (iii) is the definition. ∎

## 3. Carriers and the exact removal of a small flux

**Lemma 3.1 (carrier).** For b = (b_1,b_2) ∈ T² let c_i = cos 2πb_i, s_i = sin 2πb_i and
 ρ(b) = (c_1 + c_2 + s_1 s_2) / sqrt(c_1² + c_2² + s_1² s_2²).
ρ is real, smooth, |ρ| ≤ √3. The averages of ρ and of ρ² over the orbits of {0,½}² are 0 and 1. All frequencies of ρ lie in Z² ∖ (2Z)², in particular they are ≠ 0.

Proof. The denominator is not 0 (c_1 = c_2 = 0 implies s_1²s_2² = 1) and invariant under {0,½}². The shifts change (c_1,c_2,s_1s_2) to (ε_1c_1, ε_2c_2, ε_1ε_2 s_1s_2), ε_i = ±1. Averaging over the four choices gives 0 for the sum and c_1²+c_2²+s_1²s_2² for its square. |ρ| ≤ √3 is Cauchy–Schwarz.
A function whose averages over the orbits of {0,½}² are 0 has no frequencies in (2Z)². ∎

*Use.* If x, y do not depend on b, then (x + ρ(b)A)(y + ρ(b)B) has {0,½}²-average xy + AB: with a carrier we can change the flux by AB, and the spectra of ρA, ρB are in new bands, where we can prescribe the signs.

In the rest of the section P = 3^e, e ≥ 7, s = ⌊P/16⌋.

**Lemma 3.2.** Let J ⊂ Z/P, |J| ≤ 2s. There are real functions B_0, B_1 on Z/P, both zero exactly on J, with B̂_0(r) = 0 unless |r|_P ≤ s and B̂_1(r) = 0 unless r ∈ {2r' : |r'| ≤ s} (mod P), and linear maps φ ↦ A_0, A_1 from the space of real functions φ on Z/P with φ = 0 on J, Σφ = 0, to
real functions on Z/P such that
 φ = A_0 B_0 + A_1 B_1, A_0 = A_1 = 0 on J, Â_0(r) = 0 for |r|_P ≤ s, Â_1(2r') = 0 for |r'| ≤ s.

Proof. Choose 2s − |J| different g ∈ Z/P, and let z_1,…,z_{2s} ∈ T be the points j/P (j ∈ J) and (g+1/3)/P; we fix representatives z_i ∈ [0,1), because the factor 2 sin π(x−z_i) below is determined by the point z_i of T only up to its sign. Since P is odd and 2/3 is not an integer, the 4s points z_i, z_i+½ are different, and among them only the j/P, j ∈ J, lie in P^{−1}Z/Z. Put on T
 B_0(x) = ∏_i 2 sin π(x−z_i), B_1(x) = ∏_i 2 sin 2π(x−z_i).
These are real trigonometric polynomials with frequencies in {|r| ≤ s} and {2r' : |r'| ≤ s}, and on P^{−1}Z/Z both vanish exactly on J. We also write B_i(j) = B_i(j/P).

Let V be the space of all A_0B_0 + A_1B_1 with complex-valued A_0, A_1 which satisfy the last three conditions of the lemma. Let μ : J^c → C be orthogonal to V: Σ_{j∉J} μ(j)φ(j) = 0 for φ ∈ V. The functions A_0 on J^c are exactly those orthogonal to e(rj/P)|_{J^c}, |r| ≤ s. So there is a trigonometric polynomial p_0 with frequencies |r| ≤ s and μB_0 = p_0 on J^c;
similarly μB_1 = p_1 on J^c, where p_1 has frequencies in {2r' : |r'| ≤ s}. So p_0B_1 − p_1B_0 = 0 at all points of P^{−1}Z/Z (on J because B_0 = B_1 = 0 there). It is a trigonometric polynomial of degree ≤ 3s, and 6s+1 ≤ P. So p_0B_1 = p_1B_0 on T.
At z_i+½: B_1 = 0, B_0 ≠ 0, so p_1(z_i+½) = 0, and p_1(z_i) = 0 because p_1 has only even frequencies. So p_1B_0 has a zero of order ≥ 2 at z_i, while the zero of B_1 at z_i is simple. So p_0(z_i) = 0 for i = 1,…,2s. Since p_0 has degree ≤ s and B_0 is not 0, p_0 = const·B_0.
So μ is constant on J^c. Hence V contains all φ with φ = 0 on J and Σφ = 0. Choose a linear right inverse, and take real parts (B_0, B_1 are real and the conditions are symmetric under r → −r). ∎

**Lemma 3.3.** Let J ⊂ Z/P, |J| ≤ 2s. There are real functions α_1, α_2 on Z/P, zero on J, with α̂_1(0) = α̂_2(0) = 1, α̂_1(r) = 0 for 0 < |r|_P ≤ 2s and α̂_2(r) = 0 for |r|_P > 2s. (So avg α_1α_2 = 1.)

Proof. α_2 = B_0²/avg(B_0²) with B_0 from Lemma 3.2. For α_1: the 4s+1 functions e(rj/P), |r| ≤ 2s, are independent on J^c, since |J^c| ≥ P−2s ≥ 4s+1 (Vandermonde). So there is a function on J^c with the prescribed values of α̂_1(r), |r| ≤ 2s; take the real part. ∎

**Lemma 3.4 (flux removal).** Let Y, Y' be tori (or points), F^(1) ⊂ F^(2) ⊂ F^(3) ⊂ T×Y closed, F^(i) ⊂ int F^(i+1), ν_P(F^(3)) ≤ 2s. Let Φ : T×Y' → T×Y, Φ(t,y') = (t,G(t,y')) be smooth with G(t+1/P,y') = G(t,y'). There are a constant C = C(P) and an integer n_c = n_c(P,F^(1),F^(2),F^(3)) (both do not depend on Y', Φ) with the following property.
Let φ ∈ C^∞(T×Y') be real, ∫φ = 0 and φ = 0 on Φ^{−1}(F^(2)). Then there are real A_ν, B_ν ∈ C^∞(T×Y'), ν = 1,…,n_c, zero on Φ^{−1}(F^(1)), such that
 Σ_ν A_νB_ν = φ, |A_ν|, |B_ν| ≤ C ||φ||_∞^{1/2},
and for each ν there is π ∈ {π^0_e, π^1_e, π^2_e} such that spec A_ν ⊂ {(n,k) : π(n) = 1}, spec B_ν ⊂ {(n,k) : π(n) = −1}, with one exception: if π = π^2_e, then the frequency (0,0) is allowed for B_ν and forbidden for A_ν.
Moreover, let (U_β) be any finite open cover of the orbit space of the action t → t + j/P of Z/P on T×Y such that the part of T×Y over each U_β is a disjoint union of P open sets W_β + j/P, j ∈ Z/P ("sheets"), and every sheet which meets F^(1) is contained in F^(2). Then one can take n_c = 1 + 2·#{β}.

Proof. The group Z/P acts freely on T×Y by t → t + j/P. Let 𝒪 be the orbit space, a compact manifold. By compactness there is a finite cover of 𝒪 by open sets U_β such that the part of T×Y over U_β is a disjoint union of P sheets {σ_β + j/P}, j ∈ Z/P (σ_β a smooth local section), and every sheet which meets F^(1) is contained in F^(2). (Only these two properties of the cover are used below. If U_β and W_β are given as at the end of the lemma, then the projection W_β → U_β is a bijective local diffeomorphism, and its inverse is a smooth local section σ_β.)
There is a similar cover (U'\_γ) such that each sheet which meets F^(2) is contained in F^(3). Let J_β, J'\_γ ⊂ Z/P be the sets of these sheets. We have |J_β|, |J'\_γ| ≤ 2s, since each P-fibre over U_β or U'\_γ has one point in each of these sheets, and these points lie in F^(3). Let (ω_β), (ω'\_γ) be smooth partitions of unity subordinate to the covers, and ω̃_β ∈ C^∞(𝒪) with values in [0,1], support in U_β, ω̃_β = 1 on supp ω_β. We regard these as
Z/P-invariant functions on T×Y, and by composition with Φ as functions on T×Y'; they are invariant under t → t+1/P. In the same way a function on Z/P gives, by the numbering of the sheets, a function on the part over U_β. For a function f on T×Y' the component Σ_{n≡r mod P} f_n(y')e(nt) is P^{−1}Σ_j f(t+j/P,y')e(−rj/P).
So conditions on n mod P can be checked on each P-fibre of T×Y', and Φ maps P-fibres to P-fibres, respecting the numbering.

If φ = 0, take all A_ν = B_ν = 0. Otherwise let λ = ||φ||_∞^{1/2} > 0. Let α_i = Σ_γ ω'_γ α_i^{J'_γ} (i = 1,2) with the functions of Lemma 3.3. On each P-fibre α_1, α_2 have the properties listed there (they are preserved by shifts of the numbering of the sheets and by convex combinations), avg α_1α_2 = 1, and α_1 = α_2 = 0 on F^(2). Let φ̄(t,y') = P^{−1}Σ_jφ(t+j/P,y'). The first pair is
 A = φ̄α_1/λ, B = λα_2, π = π^2_e.
A has frequencies with |n|_P > 2s, and n ≡ 0 mod P, where the component is φ̄/λ; its (0,0)-coefficient is ∫φ/λ = 0. B has frequencies with 0 < |n|_P ≤ 2s, and the component n ≡ 0 is the constant λ. So the spectra are as claimed.
The function ψ = φ − φ̄α_1α_2 is zero on Φ^{−1}(F^(2)) and its sum over each P-fibre is 0. On each fibre over U_β it vanishes on J_β; so Lemma 3.2 with J = J_β gives smooth functions A_0^β, A_1^β over U_β (fixed linear combinations of the values of ψ on the sheets) with ψ = A_0^βB_0^β + A_1^βB_1^β. The other pairs are
 (ω_βA_i^β/λ, λ ω̃_βB_i^β), i = 0, 1, π = π^i_e.
The sum of all products is φ. All functions vanish on Φ^{−1}(F^(1)). The bounds are clear; C depends only on P (there are finitely many J) and n_c = 1 + 2·#{β}. ∎

## 4. Walls, labels, dyadic vectors, gadgets

For a prime q ≡ 1 mod 4 let S_q(n) = (n/q) (Legendre symbol) if q ∤ n, and S_q(n) = 1 if q | n. S_q is even. We also write S_q for the operator with multiplier S_q(n) on L²(T).

**Lemma 4.1.** (i) S_q f(y) = f(y)/q + T_q f(y), T_q f(y) = Σ_{j=1}^{q−1} κ_q(j) f(y+j/q), with real κ_q(j), |κ_q(j)| ≤ 2/√q.
(ii) Let X be a torus, ζ ∈ C^∞(T×X), 0 ≤ ζ ≤ 1, and suppose that for every x every q-fibre {(y+j/q,x)} contains at most √q/16 points of supp ζ. Then there are real c, c' ∈ C^∞(T×X) with
 (1−ζ)/2 ≤ c ≤ 3(1−ζ), (1−ζ)/2 ≤ c' ≤ 3(1−ζ), ∫c(y,x)dy = ∫c'(y,x)dy = 1 for all x,
and such that all frequencies n ≠ 0 of c in the variable y have S_q(n) = 1, all frequencies n ≠ 0 of c' in y have S_q(n) = −1.

Proof. (i) κ_q(j) = q^{−1}Σ_{r mod q} S_q(r)e(rj/q) = (1 + (j/q)√q)/q for j ≢ 0 by the Gauss sum, and κ_q(0) = 1/q. (ii) Consider the equations
 b = (1+1/q)^{−1} ζ (1 − T_q b), b' = (1−1/q)^{−1} ζ (1 + T_q b')
(T_q acts in y). On each q-fibre this is a system of q linear equations. If v is supported in supp ζ, then |T_q v| ≤ (√q/16)(2/√q) max|v| = max|v|/8. So the homogeneous equations have only the solution 0, the inhomogeneous equations have unique solutions, which are smooth functions of (y,x) and supported in supp ζ, with
max|b| ≤ 1 + max|b|/8, so |b| ≤ 8/7, |T_qb| ≤ 1/7; similarly, since (1−1/q)^{−1} ≤ 5/4, max|b'| ≤ (5/4)(1 + max|b'|/8), so |b'| ≤ 2, |T_qb'| ≤ 1/4. Put
 c = (1 − (1+S_q)b)/(1 − 2∫b dy), c' = 1 − (1−S_q)b'.
Since (1+S_q)b = (1+1/q)b + T_qb = ζ(1−T_qb) + T_qb, we get 1 − (1+S_q)b = (1−ζ)(1−T_qb). Similarly (1−S_q)b' = ζ(1+T_qb') − T_qb' and c' = (1−ζ)(1+T_qb'). |∫b dy| ≤ (8/7)(√q/16)/q ≤ 1/14·1/√q, so the denominator lies in [9/10, 11/10]. This gives the inequalities.
The multiplier of 1+S_q is 2 or 0, that of 1−S_q is 0 or 2 (and 0 at n = 0). This gives the means and the frequencies. ∎

**4.2 Sparse labels.** Fix once and for all a prime q_1 ≥ 1000, q_1 ≡ 1 mod 4, and ζ_1 ∈ C^∞(T), 0 ≤ ζ_1 ≤ 1, ζ_1(z) = 1 for ||z|| ≤ 1/(4q_1), supp ζ_1 ⊂ {||z|| < 1/(2q_1)}. Let c_1, c_1' be the functions of Lemma 4.1 for q_1, ζ_1 (X a point). For integers n_1 ≥ 1, M_1 ≥ 2, u ∈ T^{n_1} and t ∈ T put
 c_S(u,t) = Π_ν c_1(u_ν − M_1^ν t), c'\_S(u,t) = Π_ν c'\_1(u_ν − M_1^ν t), ϱ_S(u,t) = Π_ν (1 − ζ_1(u_ν − M_1^ν t)) (ν = 1,…,n_1),
 On(u) = {t : ||u_ν − M_1^ν t|| ≥ 1/(4q_1) for all ν}.
Then ϱ_S(u,t) = 0 for t ∉ On(u), ∫c_S du = ∫c'\_S du = 1 for every t, and the frequencies k_u of c_S (of c'\_S) in u have only components k with k = 0 or S_{q_1}(k) = 1 (k = 0 or S_{q_1}(k) = −1).
|On(u)| is small: the set {t : ||u_ν − M_1^νt|| ≥ 1/(4q_1)} consists of M_1^ν arcs, is periodic with period M_1^{−ν} and has density d = 1−1/(2q_1). So its intersection with an arc of length a has measure ≤ d a + M_1^{−ν}. The intersection of the first ν sets consists of at most M_1+…+M_1^ν ≤ 2M_1^ν arcs.
By induction |On(u)| ≤ d^{n_1} + (2/M_1)/(1−d). We fix n_1 and then M_1 such that |On(u)| ≤ 5·10^{−4} for all u. So q_1, n_1, M_1, and C_1 := 3^{n_1+1} are absolute constants.

**Lemma 4.3 (dyadic isotropic vectors).** Let K be a finite set, x, y : K → [−1,1], Σ_κ x(κ)y(κ) = 0, 0 < δ ≤ 1. There are σ ∈ N and x°, y° : K → 2^{−σ}Z ∩ [−1,1] with |x−x°| ≤ δ, |y−y°| ≤ δ, Σ_κ x°(κ)y°(κ) = 0, and x°(κ) = y°(κ) = 0 whenever x(κ) = y(κ) = 0. (The same σ can be used for finitely many pairs (x,y).)

Proof. Multiply x, y by 1−δ/2; so we may assume |x|,|y| < 1 and look for approximations in Z[½] (without the bound 1). If x(κ)y(κ) = 0 for all κ, approximate all non-zero values. Otherwise let x(κ_1)y(κ_1) ≠ 0. Choose an odd integer m_1 and i with x°(κ_1) = m_1/2^i close to x(κ_1).
For κ ≠ κ_1 choose x°(κ) ∈ m_1Z[½] close to x(κ) and y°(κ) ∈ Z[½] close to y(κ), equal to 0 if x(κ) = 0 or y(κ) = 0, respectively. Put y°(κ_1) = −Σ_{κ≠κ_1} x°(κ)y°(κ)/x°(κ_1). This number lies in Z[½], and it is close to −Σ_{κ≠κ_1}x(κ)y(κ)/x(κ_1) = y(κ_1) if the approximations are good enough. ∎

**Lemma 4.4 (gadget).** Let R ≥ 8 be an integer, l = R+2, W = {±1}^{l+1} with elements (w_1,…,w_l,w_0) and normalised counting measure; 𝔼 is the mean with respect to it. Let 𝒞_0 = {w_1,…,w_l} (as characters of W), φ = Rw_1 + w_2 + … + w_l, Z = {φ = 1}, A = {φ = 1, w_0 = 1}, B = {φ = 1, w_0 = −1}. Then |A| = |B| = l, and there are functions χ, χ', χ_0 on W such that
 (i) 𝔼χ = 𝔼χ' = 𝔼χ_0 = 1, and χ, χ', χ_0 are orthogonal to all characters in 𝒞_0;
 (ii) χ = 0 on A, χ' = 0 on B, χ_0 = 0 on A ∪ B, 𝔼(χχ') = 0;
 (iii) |χ| ≤ 4/R outside B, |χ'| ≤ 4/R outside A, |χ|, |χ'| ≤ 2^l, |χ_0| ≤ 2.

Proof. In {±1}^l the points with φ = 1 are: w_1 = 1 and exactly one of w_2,…,w_l equal to 1 (l−1 = R+1 points; weight m = 1/(2R)); w_1 = −1, w_2 = … = w_l = 1 (one point; weight m = (R−1)/(2R)). Then
 Σm = 1, Σm w_1 = 1/R, Σm w_j = (1−R)/(2R) + (R−1)/(2R) = 0 (j ≥ 2).
Let 1^c be the indicator function of W∖Z. The matrix (𝔼 1^c w_iw_j)\_{0≤i,j≤l} (with w_0 replaced by the constant 1 for the index 0) is I − G, where 0 ≤ G and ||G|| ≤ trace G ≤ l(l+1)2^{−l} ≤ 0.11. So for each v ∈ R^{l+1} there is an affine function λ = a_0 + Σ_{j≥1}a_jw_j with 𝔼(1^cλ) = v_0, 𝔼(1^cλw_j) = v_j;
and |a − v| ≤ (0.11/0.89)|v|, sup|λ| ≤ Σ|v_j| + √(l+1) l(l+1) 2^{−l}|v|/0.89 ≤ Σ|v_j| + ½|v| (the factor of |v| is decreasing in l ≥ 10, and is ≤ 0.41 for l = 10). Let λ belong to v = (0, −1/R, 0,…,0) and λ^0 to v = (1,0,…,0). So |λ| ≤ 3/(2R), |λ^0| ≤ 3/2. Let μ ≥ 0, μ² = 𝔼(1^cλ²)/𝔼(1^c); μ ≤ 3/(2R). Put
 χ = 2^{l+1} m 1_B + 1^c(λ + μw_0w_1), χ' = 2^{l+1} m 1_A + 1^c(λ − μw_0w_1), χ_0 = 1^cλ^0.
Since 1^c, λ do not depend on w_0, 𝔼χ = Σm + 0 = 1, 𝔼χw_1 = 1/R − 1/R = 0, 𝔼χw_j = 0 for j ≥ 2, and the same holds for χ' and χ_0. 𝔼(χχ') = 𝔼 1^c(λ² − μ²w_0²w_1²) = 0. The rest is clear. ∎

**4.5 Smooth version.** Let K_v = {0,½}^{l+1} ⊂ T^{l+1}; κ ∈ K_v corresponds to the point (e(κ_j))\_j of W, and we write χ(κ) etc. Fix η, η_1 ∈ C^∞(T^{l+1}) with values in [0,1], supports in the open cube (−¼,¼)^{l+1}, ∫η ≥ ½·2^{−(l+1)}, η_1 = 1 in a neighbourhood of supp η. For a function χ on W put
 χ̃(v) = Σ_κ χ(κ) η(v−κ)/(2^{l+1}∫η), φ̃(v) = Σ_κ φ(κ)η_1(v−κ), f(v) = 1 − Σ_{κ∈A∪B} η_1(v−κ).
For each v at most one term of each sum is not 0. The Fourier coefficient of χ̃ at k ∈ Z^{l+1} is 𝔼(χ·w^k) η̂(k)/∫η, w^k = Π w_j^{k_j}. We write [k] for the class of k mod 2, that is for the character w^k. So
 χ̃, χ̃', χ̃_0 have mean 1 and no frequencies k with [k] ∈ 𝒞_0; φ̃ has only frequencies k with [k] ∈ 𝒞_0. (4.1)
We have |χ̃|, |χ̃'| ≤ 2^{l+1}, |χ̃_0| ≤ 4, |φ̃| ≤ R+l. Near (A∪B)+supp η we have φ̃ = 1, χ̃_0 = 0, f = 0. Near A + supp η: χ̃ = 0; near B + supp η: χ̃' = 0. Outside B + supp η: |χ̃| ≤ 8/R; outside A + supp η: |χ̃'| ≤ 8/R. The set (A∪B)+supp η has measure ≤ 2l·2^{−(l+1)} = l2^{−l}.
Averages over K_v-orbits (written avg_v): avg_v(χ̃χ̃') = 0, avg_v(χ̃φ̃) = avg_v(χ̃'φ̃) = avg_v(χ̃_0φ̃) = 0, avg_v φ̃ = 0, avg_v χ̃ = avg_v χ̃' = avg_v χ̃_0, and avg_v(f²) ≥ 1 − 2l2^{−(l+1)} ≥ ½.

## 5. The inductive step

**5.1 Kink.** Fix ι ∈ (0,10^{−5}), F_0 = [−ι,ι] ⊂ T, (c_0,c_1,c_2,c_3) = (−ι/4, 0, ι/4, ι/2), C = [c_0,c_3], I = (−ι,−ι/2). Let b : [c_0,c_2] → [−π/2,3π/4] be smooth, b = −π/2 near c_0, b ≤ 0 on [c_0,c_1], b = 0 near c_1, b ≥ 0 on [c_1,c_2], b = π/2 near c_2 and ∫_{c_1}^{c_2} sin 2b dt = 0
(sin 2b is positive for 0 < b < π/2 and negative for π/2 < b < π; so such b exist). Let Q_K = cos b on [c_0,c_2] and Q_K = 0 elsewhere; H_K = ½ sin b on [c_1,c_2], H_K = ½ on [c_2,c_3], H_K = 0 outside [c_1,3ι/4], and 0 ≤ H_K ≤ ½ on [c_3,3ι/4], such that Q_K, H_K ∈ C^∞(T). So
 supp Q_K, supp H_K ⊂ F_0, |Q_K|, |H_K| ≤ 1, Q_KH_K = 0 off C, Q_K = 0 off C, Q_K = H_K = 0 on I, ∫Q_KH_K dt = ¼∫_{c_1}^{c_2} sin 2b dt = 0. (5.0)

**5.2 Definition.** A **state** of level e ≥ 7 and amplitude α > 0 consists of integers m = m'+m'' (m',m'' ≥ 0; a = (a',a'') ∈ T^{m'}×T^{m''}; a' "passive", a'' "active" variables), a sign S on Z × Z^m, a number L_0, real C^∞ functions Q_f, H_f, x, y on T × T^m, closed sets O ⊂ T and E ⊂ T × T^m,
such that with Q = Q_f + x, H = H_f + y, F = (O×T^m) ∪ E, and with the group K = {0,½}^{m''} acting by translations of a'':
 (S1) spec Q ⊂ {S = 1}, spec H ⊂ {S = −1};
 (S2) for every k ∈ Z^m there is π_k ∈ Π_e with S(n,k) = π_k(n) for all |n| > L_0;
 (S3) F_0 ⊂ O; Q_f and H_f are supported in F; x = y = 0 in a neighbourhood of F; Q_f(t,a) = Q_K(t), H_f(t,a) = H_K(t) for t ∈ F_0; Q_fH_f = 0 for t ∉ F_0;
 (S4) |x| ≤ α, |y| ≤ α;
 (S5) for F^♯ = F+K, E^♯ = E+K: ν_M(F^♯) ≤ M/400 for all M = 3^{e'}, e' ≥ e; |{t : (t,a) ∈ E^♯}| ≤ 5·10^{−4} for all a;
 (S6) avg_{κ∈K} (xy)(t,a+κ) = 0 for all (t,a).

**5.3 Proposition (one stage).** There are absolute constants R_* ≥ 8 and C_2 with the following property. Let a state as above be given, with |O| ≤ 5·10^{−4}; let R ≥ R_* be an integer, l = R+2, δ > 0. Then there are a state (with index +) of level e_+ > e and amplitude α/2, and N ∈ N^m, such that for all t ∈ T and all values a_+ of the variables of the new state
 (a) |∫Q_+(t,a_+)da_+ − Q(t,Nt)| ≤ δ, |∫H_+(t,a_+)da_+ − H(t,Nt)| ≤ δ;
 (b) |Q_+(t,a_+) − Q(t,Nt)| ≤ C_2·2^l·α, |H_+(t,a_+) − H(t,Nt)| ≤ C_2·2^l·α;
 (c) |O_+| ≤ |O|+|E|+δ, |E_+| ≤ l 2^{−l}.

The constants R_* and C_2 do not depend on ι or on the functions Q_K, H_K. This is important in Section 7, where ι is fixed after them.

The rest of Section 5 is the proof. We may assume δ ≤ α.

**5.4 Order of the choices.** There will be numbers L_1 < … < L_J (with L_1 > L_0), L_P, L_G, N_1. They are chosen in this order at the end, each one large depending on everything chosen before it. An object is called **design** if it is constructed from the given state, R, δ and earlier design objects only, so that it does not depend on L_1,…,N_1; the design objects are listed at the end of 5.9.
(The functions Q_j, H_j, all functions with an upper index A, B*, B, C*, C, D or ↓, the signs S_j, S^A,…,S^D, the constants c_pos in 5.5 and 5.8, N_* in 5.8, and φ_0, φ and the A_ν, B_ν in 5.9 may depend on L_1,…,N_1; they are not design.) A function depending on L_1,…,N_1 is **negligible** if for each s and each ε > 0 its C^s-norm is < ε, provided that L_1 is large enough, L_2 is large enough depending on L_1, and so on;
it is **sup-negligible** if this holds for the sup norm. Sums of negligible functions are negligible, and so are the products of negligible functions with design functions that are smooth on the whole torus. (For bounded design functions which are not smooth on the whole torus, for example q_0 and 1_G, which are smooth only on the set Ω of 5.6(2), or 1_{𝒲_G}, such products are sup-negligible; in 5.7(3)–(6), where they occur, only sup norms are needed.) Sums of sup-negligible functions, and products of them with functions bounded uniformly in L_1,…,N_1, are sup-negligible. Smallness in all H^s, as given by Lemma 2.4, implies smallness in all C^s (Sobolev).

Design, first part. Let P = 3^{e_+}, where e_+ > e is so large that for all M = 3^{e'}, e' ≥ e_+,
 ν_M(F) ≤ 1.1·10^{−3}M, ν_M({(t,u) : t ∈ On(u)}) ≤ 6·10^{−4}M. (5.1)
This is possible by Lemma 2.5(i), since |{t : (t,a) ∈ F}| ≤ |O| + 5·10^{−4} ≤ 10^{−3} and, by 4.2(iii), |On(u)| ≤ 5·10^{−4}. Choose r_0 > 0 such that x = y = 0 on F^[4r_0] and ν_M(F^{♯[2r_0]}) ≤ M/400 for M = 3^e,…,3^{e_+} (Lemma 2.5(ii)). Let θ ∈ C^∞(T×T^m) be K-invariant with values in [0,1] and with zero set F^{♯[2r_0]}.
Let ε_2 = ε_2(l) ∈ (0,1/10) and then δ_* = δ_*(l,ε_2,|K|) ∈ (0,1) be small numbers; the conditions are given in 5.7(5). Constants C_1, q_1, n_1, M_1 are those of 4.2.

**5.5 Step A: the default sign g_{e_+}.** Let J = e_+ − e, S_0 = S, Q_0 = Q, H_0 = H (L_0 as in (S2)), and for j = 1,…,J
 S_j(n,k) = S_{j−1}(n,k) if |(n,k)| ≤ L_j, S_j(n,k) = g_{e+j}(n) if |(n,k)| > L_j (|·| = maximum norm).
*Claim.* There are real smooth Q_j, H_j with spec Q_j ⊂ {S_j = 1}, spec H_j ⊂ {S_j = −1}, Q_j = Q_{j−1}, H_j = H_{j−1} on {θ = 0}, and Q_j − Q_{j−1}, H_j − H_{j−1} → 0 in every C^s if L_j → ∞ and all earlier choices are fixed.
Proof. Let 𝒱 = {S_j = −1}. If (n,k) ∈ 𝒱 and |n| > L_{j−1}, then π(n) = −1 for some π ∈ Π_{e+j−1} ∪ {g_{e+j}} (for j = 1 by (S2)). By Lemma 2.6(i), n mod 3^{e+j−1} ∉ R^−_{e+j−1}. By (S5) and the choice of r_0, ν(θ) ≤ 3^{e+j−1}/400 for the modulus 3^{e+j−1}. So Lemma 2.3 (with X = T^m, and with 0 in place of m) gives
∫θ|h|² ≥ c_pos∫|h|² for spec h ⊂ 𝒱, where c_pos ∈ (0,1] depends on L_{j−1}, but not on L_j. The function ψ = P_𝒱Q_{j−1} has only frequencies with |(n,k)| > L_j; so its H^s-norms tend to 0 for L_j → ∞. Take w from Lemma 2.4 and Q_j = Q_{j−1} − θw. For H_j use 𝒱 = {S_j = 1}, Lemma 2.6(ii), the modulus 3^{e+j} and |R^+\_{e+j−1}| ≥ 3^{e+j}/100. ∎
Let S^A = S_J, Q^A = Q_J = Q_f + x^A, H^A = H_J = H_f + y^A. So S^A(n,k) = g_{e_+}(n) for |(n,k)| > L_J; x^A − x and y^A − y are negligible and vanish on {θ = 0} ⊃ F^[2r_0].

**5.6 Step B: active values close to 0, ±α.**

(1) *References.* Choose an integer M_0 ≥ 2/r_0, M_0 ≥ 32, such that |x(z)−x(z')|, |y(z)−y(z')| ≤ ½δ_*α if dist(z,z') ≤ 2/M_0. Let ϖ : T×T^m → T^{1+m}, ϖ(t,a',a'') = (t,a',2a''); this is a covering with group K. Let 𝒩 ⊂ T^{1+m} be a finite set such that every point has distance ≤ 1/M_0 from 𝒩. By (S6) we can apply Lemma 4.3
to x/α, y/α on the K-orbits ϖ^{−1}(β), β ∈ 𝒩. We get σ ∈ N and x°, y° : ϖ^{−1}(𝒩) → α2^{−σ}Z ∩ [−α,α] with |x−x°|, |y−y°| ≤ ½δ_*α on ϖ^{−1}(𝒩), Σ_{ϖ^{−1}(β)} x°y° = 0, and x° = y° = 0 at the points where x = y = 0.

(2) *New variables, walls, cells.* New variables: a^Q, a^H ∈ T^σ, u ∈ T^{n_1}, w ∈ T and b^ν ∈ T² for ν ∈ 𝔑 = {1,2} ∪ (K∖{0}). Let K_σ = {0,½}^σ; the group K̂ = K×K_σ×K_σ acts by translations of (a'',a^Q,a^H). Let D = 1+m+2σ and
 p = (p_1,…,p_D) = (t, a', 2a'', 2a^Q, 2a^H) ∈ T^D (a K̂-invariant function).
Choose an integer M ≥ 2M_0, a prime q ≡ 1 mod 4 with √q ≥ 16(M+D), ε ∈ (0,1/(4q)), and ζ_0 ∈ C^∞(T) with values in [0,1], {ζ_0 = 1} = {||z|| ≤ ε}, supp ζ_0 ⊂ {||z|| ≤ 2ε}. Put
 ξ_0 = Mw, ξ_i = Mp_i + w (1 ≤ i ≤ D), ζ_W = 1 − Π_{i=0}^D (1−ζ_0(ξ_i)).
For fixed p, supp ζ_W is contained in the union of M arcs of length 4ε/M and D arcs of length 4ε in the w-circle; so a q-fibre in w meets it in at most M+D points. Let c_W(w,p), c'_W(w,p) be the functions of Lemma 4.1 for q and ζ_W (y = w, x = p). Put
 c = c_S(u,t)c_W(w,p), c' = c'_S(u,t)c'_W(w,p), ϱ = ϱ_S(u,t)(1−ζ_W(w,p)); C_1^{−1}ϱ ≤ c, c' ≤ C_1ϱ. (5.2)
Let Ω be the open set {||ξ_i|| > ε/2, i = 0,…,D} in the space of all variables. If ϱ > 0, then ||ξ_i|| > ε for all i. Therefore: *if G is a smooth function on Ω, then cG and c'G, extended by 0, are smooth; the same holds for ϑ(ϱ)G, if ϑ ∈ C^∞(R) vanishes in a neighbourhood of (−∞,0].* (5.3)
c, c', ϱ are K̂-invariant.
Consider the map Λ : (t,a,a^Q,a^H,w) ↦ (p,w), a covering with group K̂, and the set {||ξ_i|| > ε/2 ∀i} of points (p,w). In a component Θ of this set (a **cell**), w runs through an open arc of length < 1/M, and for given w each p_i runs through an open arc of length < 1/M which depends continuously on w. So Θ is contractible and has diameter ≤ 2/M.
So Λ^{−1}(Θ) is a disjoint union of |K̂| open sets ("**sheets** over Θ"), which Λ maps homeomorphically to Θ; K̂ permutes them simply transitively, and they have diameter ≤ 2/M. (The variables u, b^ν are free.) We number the sheets over Θ by z = (κ,κ_Q,κ_H) ∈ K̂ such that z+z' is the translate of z by z'.
A function on Ω which is constant on each sheet is smooth on Ω.

(3) *The functions x°, y°, q_0, h_0 on Ω.* Let Θ be a cell. Choose β ∈ 𝒩 with distance ≤ 1/M_0 from a point of the projection of Θ to the coordinates (t,a',2a''). The projection of the sheet (κ,κ_Q,κ_H) to T×T^m depends only on κ, and there is exactly one point β_κ ∈ ϖ^{−1}(β) with distance ≤ 1/M_0 + 2/M ≤ 2/M_0 from all its points; β_{κ+κ'} = β_κ+κ'.
Define x°, y° on this sheet as x°(β_κ), y°(β_κ). So on Ω
 |x−x°| ≤ δ_*α, |y−y°| ≤ δ_*α, Σ_{κ∈K}(x°y°)(·+κ) = 0. (5.4)
If a sheet contains a point with (t,a) ∈ F^[2r_0], then (t,a) ∈ F^[4r_0] on the whole sheet and β_κ ∈ F^[4r_0] (2/M_0 ≤ r_0), so x = y = x° = y° = 0 on it. Let 𝒰 ⊂ Ω be the union of all other sheets, and let n_𝒰 (constant over each Θ) be the number of κ ∈ K such that the sheets (κ,·,·) belong to 𝒰.
For each Θ and κ choose functions q_0(κ,·), h_0(κ,·) : K_σ → {0,α,−α} with mean values x°(κ), y°(κ), and identically 0 if the mean value is 0. Let q_0 be the function on Ω with value q_0(κ,κ_Q) on the sheet (κ,κ_Q,κ_H), and h_0 the function with value h_0(κ,κ_H). Put q^♯ = q_0−x°, h^♯ = h_0−y°. Then
 q^♯ has average 0 over translations of a^Q by K_σ and is invariant under translations of a^H by K_σ; h^♯ has average 0 over translations of a^H by K_σ and is invariant under translations of a^Q by K_σ. (5.5)
For every Θ: Σ_{z∈K̂} q_0h_0 = 2^{2σ}Σ_κ x°y° = 0. (5.6)

(4) *Carriers.* On Ω let ε_x = x−x°, ε_y = y−y°, r = xy − x°y°, λ = √δ_\*, and for τ ∈ K∖{0} let 1_τ be the indicator function of the union of the sheets z ⊂ 𝒰 with z+τ ⊂ 𝒰. Put
 A_1 = −λq^♯, B_1 = ε_y/λ; A_2 = ε_x/λ, B_2 = −λh^♯; A_τ = λα 1_τ, B_τ = −1_τ (r − r(·+τ))/(λα n_𝒰),
where B_τ := 0 outside 𝒰; on 𝒰 we have n_𝒰 ≥ 1. These functions are smooth on Ω, zero outside 𝒰. On 𝒰: Σ_{τ≠0} 1_τ(r−r(·+τ)) = n_𝒰 r − Σ_{κ∈K} r(·+κ) = n_𝒰 r, because r = 0 outside 𝒰 and Σ_κ r(·+κ) = 0 by (S6) and (5.4). So Σ_ν A_νB_ν = −q^♯ε_y − ε_xh^♯ − r. Let
 x̂ = x + q^♯ + Σ_ν ρ(b^ν)A_ν, ŷ = y + h^♯ + Σ_ν ρ(b^ν)B_ν on Ω.
Let avg_b be the average over the translations of all b^ν by {0,½}². By Lemma 3.1, avg_b(x̂ŷ) = (x+q^♯)(y+h^♯) + ΣA_νB_ν. Since (x+q^♯)(y+h^♯) − q_0h_0 = r + ε_xh^♯ + q^♯ε_y, we get
 avg_b(x̂ŷ) = q_0h_0 on Ω. (5.7)
Moreover x̂ = q_0 + ε_x + Σρ(b^ν)A_ν etc., |r| ≤ 2δ_\*α², and so
 |x̂−q_0|, |ŷ−h_0| ≤ C_K √δ_\* α, C_K depends only on |K|. (5.8)

(5) *Definition.* Q^{B*} = Q^A + (c−1)x + c(q^♯+Σ_νρ(b^ν)A_ν), H^{B*} = H^A + (c'−1)y + c'(h^♯+Σ_νρ(b^ν)B_ν). By (5.3) these are smooth functions of all variables, and
 Q^{B*} − Q_f = c x̂ + (x^A−x), H^{B*} − H_f = c'ŷ + (y^A−y). (5.9)

(6) *Signs.* Let k_new = (k_Q,k_H,k_u,k_w,k_b), k_b = (k_{b^ν})\_ν, be the frequencies of the new variables, and k = (k',k'') those of a = (a',a''). Let 𝒦_± be the set of all (k_u,k_w) ≠ 0 such that each component k of k_u is 0 or has S_{q_1}(k) = ±1, and k_w = 0 or S_q(k_w) = ±1. 𝒦_+ ∩ 𝒦_− = ∅. For k_new ≠ 0 define S_new = S_new(k'' mod 2, k_new) ∈ {1,−1}:
 * k_b = 0: S_new = 1 if k_Q ∉ 2Z^σ, k_H ∈ 2Z^σ; S_new = −1 if k_Q ∈ 2Z^σ, k_H ∉ 2Z^σ; if k_Q,k_H ∈ 2Z^σ: S_new = 1 on 𝒦_+, S_new = −1 on 𝒦_−;
 * exactly one k_{b^ν} ≠ 0: for ν = 1: S_new = 1 iff k_Q ∉ 2Z^σ; for ν = 2: S_new = −1 iff k_H ∉ 2Z^σ; for ν = τ: S_new = e(k''·τ);
 * S_new = 1 in all other cases.
S_new is even. *Claim:* the part of Q^{B\*} (of H^{B\*}) with k_new = 0 is Q^A (is H^A); all frequencies of Q^{B\*} with k_new ≠ 0 have S_new = 1; all frequencies of H^{B\*} with k_new ≠ 0 have S_new = −1.
Proof. c_W and c'\_W contain a'', a^Q, a^H only through 2a'', 2a^Q, 2a^H; x and y do not depend on the new variables. (c−1)x: k_b = 0, k_Q,k_H ∈ 2Z^σ, and (k_u,k_w) ∈ 𝒦_+, because the mean of c over (u,w) is 1 (4.2, Lemma 4.1). cq^♯: k_b = 0, k_Q ∉ 2Z^σ, k_H ∈ 2Z^σ by (5.5).
For the carriers exactly one k_{b^ν} is ≠ 0 (Lemma 3.1). ν = 1: cA_1 has k_Q ∉ 2Z^σ. ν = 2: cA_2 = c(x−x°)/λ is invariant under translations of a^H by K_σ: k_H ∈ 2Z^σ. ν = τ: cA_τ is invariant under a'' → a''+τ: e(k''·τ) = 1. In the same way: (c'−1)y has (k_u,k_w) ∈ 𝒦_−, k_Q,k_H ∈ 2Z^σ;
c'h^♯ has k_H ∉ 2Z^σ, k_Q ∈ 2Z^σ; c'B_1 = c'(y−y°)/λ has k_Q ∈ 2Z^σ; c'B_2 has k_H ∉ 2Z^σ; c'B_τ changes its sign under a'' → a''+τ: e(k''·τ) = −1. ∎

(7) *Correction.* Let S^B = S^A for k_new = 0; for k_new ≠ 0 let S^B = S_new if |(n,k,k_new)| ≤ L_P and S^B = g_{e_+}(n) if |(n,k,k_new)| > L_P. Let 𝒱 = {k_new ≠ 0, S_new = 1, |(n,k,k_new)| > L_P, g_{e_+}(n) = −1}. By Lemma 2.6(i) and Lemma 2.2 (ν_P(θ) ≤ P/400 ≤ |R^−_{e_+}|), ∫θ|h|² ≥ c_pos∫|h|² for spec h ⊂ 𝒱,
where c_pos does not depend on L_P. P_𝒱Q^{B*} is a tail of a fixed smooth function; so it tends to 0 in all H^s for L_P → ∞. Lemma 2.4 gives w, and we put Q^B = Q^{B*} − θw. Since θ depends only on (t,a) and is K-invariant, multiplication by θ changes only n, k', and k'' by elements of (2Z)^{m''}. So all frequencies of θw have k_new ≠ 0 and
S_new = 1. Hence spec Q^B ⊂ {S^B = 1}. For H take 𝒱 = {k_new ≠ 0, S_new = −1, |·| > L_P, g_{e_+}(n) = 1} and Lemma 2.6(iii). Result: spec H^B ⊂ {S^B = −1}, and Q^B = Q_f + x^B, H^B = H_f + y^B with
 x^B = c x̂ + negligible, y^B = c'ŷ + negligible, x^B = y^B = 0 for (t,a) ∈ F^[2r_0]. (5.10)
The parts of Q^B, H^B with k_new = 0 are Q^A, H^A.

**5.7 Step C: gadgets.** Choose smooth functions ϑ_1, ϑ_2 : R → [0,1], ϑ_1(ϱ) = 0 for ϱ ≤ ε_2, = 1 for ϱ ≥ 2ε_2; ϑ_2(ϱ) = 0 for ϱ ≤ 3ε_2, = 1 for ϱ ≥ 4ε_2. In the following ϑ_i = ϑ_i(ϱ).

(1) *Gadgets.* Let Θ be a cell. By (5.6) the numbers of sheets over Θ with q_0h_0 = α² and with q_0h_0 = −α² are equal. Choose a bijection between them. This gives **pairs** {z,z'}; put τ = z'−z ∈ K̂, so z' = z+τ and z = z'+τ. A pair is of type 1 if q_0(z) = q_0(z'), h_0(z) = −h_0(z'), and of type 2 if q_0(z) = −q_0(z'), h_0(z) = h_0(z').
A sheet with q_0 = ±α, h_0 = 0 is a **Q-single**, a sheet with q_0 = 0, h_0 = ±α is an **H-single**. The gadgets G are all pairs and all singles over all cells; U_G ⊂ Ω denotes the union of the (one or two) sheets of G. The sets U_G are disjoint, U_G ⊂ 𝒰, and q_0h_0 = 0 on Ω∖∪U_G; there q_0 = h_0 = 0.
Every gadget G gets new variables v_G ∈ T^{l+1}, b^G ∈ T² (for singles b^G is not used). With the functions of 4.5 for R, l let
 X = 1 + ϑ_1·((1−ϑ_2)(χ̃_0(v_G)−1) + ϑ_2(χ̃(v_G)−1)), X' = the same with χ̃' instead of χ̃, Ψ = 1 − ϑ_1φ̃(v_G).
For a pair and a function ψ on U_G let ψ_ev = ½(ψ+ψ(·+τ)), ψ_od = ½(ψ−ψ(·+τ)). 1_G is the indicator function of U_G. We define x^{C*} = x^B, y^{C*} = y^B outside ∪U_G, and on U_G
 type 1: x^{C*} = x^B_ev X + x^B_od Ψ + ρ(b^G)A_G, y^{C*} = y^B_od X' + y^B_ev Ψ + ρ(b^G)B_G;
 type 2: x^{C*} = x^B_od X + x^B_ev Ψ + ρ(b^G)A_G, y^{C*} = y^B_ev X' + y^B_od Ψ + ρ(b^G)B_G;
 Q-single: x^{C*} = x^B X, y^{C*} = y^B Ψ; H-single: x^{C*} = x^B Ψ, y^{C*} = y^B X'.
Here, with f = f(v_G) from 4.5, λ' = √ε_2 α, and W_1 = avg_v(XX'), W_2 = avg_v(Ψ²),
 A_G = 1_G c λ' f, B_G = −1_G c' Γ_G f/(λ' avg_v(f²)),
 Γ_G = W_1 avg_b(x̂_ev ŷ_od) + W_2 avg_b(x̂_od ŷ_ev) (type 1), Γ_G = W_1 avg_b(x̂_od ŷ_ev) + W_2 avg_b(x̂_ev ŷ_od) (type 2).
(ϱ, c, c' are K̂-invariant.) Let Q^{C*} = Q_f + x^{C*}, H^{C*} = H_f + y^{C*}. Since X−1, X'−1, Ψ−1 contain the factor ϑ_1(ϱ), and A_G, B_G contain c, c', the functions Q^{C*}−Q^B and H^{C*}−H^B are smooth by (5.3). They are zero outside 𝒰, so for (t,a) ∈ F^[2r_0].

(2) *Signs.* Let k_gad = (k_{v_G},k_{b^G})\_G. For k ∈ Z^{l+1} let s(k) = 1 if [k] ∉ 𝒞_0 and s(k) = −1 if [k] ∈ 𝒞_0. Let k̂ = (k'',k_Q,k_H). For k_gad ≠ 0 define S_gad = S_gad(k̂ mod 2, k_gad): if there is exactly one G with (k_{v_G},k_{b^G}) ≠ 0, then
 pair of type 1, k_{b^G} = 0: S_gad = s(k_{v_G})e(k̂·τ); pair of type 2, k_{b^G} = 0: S_gad = −s(k_{v_G})e(k̂·τ); pair, k_{b^G} ≠ 0: S_gad = e(k̂·τ);
 Q-single, k_{b^G} = 0: S_gad = s(k_{v_G}); H-single, k_{b^G} = 0: S_gad = −s(k_{v_G});
and S_gad = 1 in all other cases. S_gad is even. *Claim:* the parts of Q^{C\*}, H^{C\*} with k_gad = 0 are Q^B, H^B; all frequencies of Q^{C\*} (of H^{C\*}) with k_gad ≠ 0 have S_gad = 1 (have S_gad = −1).
Proof. A function on U_G (extended by 0) which is even (odd) under translation by τ has only frequencies with e(k̂·τ) = 1 (= −1). By (4.1), X−1 and X'−1 have only frequencies k_{v_G} ≠ 0 with s = 1, and Ψ−1 has only frequencies with s = −1 (these are ≠ 0). For type 1, Q^{C\*}−Q^B = Σ over G of 1_G(x^B_ev(X−1) + x^B_od(Ψ−1) + ρ(b^G)A_G):
first term s = 1, e(k̂·τ) = 1; second term s = −1, e(k̂·τ) = −1; third term k_{b^G} ≠ 0, A_G even. H^{C\*}−H^B: y^B_od(X'−1): s = 1, e(k̂·τ) = −1; y^B_ev(Ψ−1): s = −1, e(k̂·τ) = 1; B_G is odd, because c' is even and Γ_G is odd. For type 2 the parities of the first two terms are exchanged. Singles: clear. ∎

(3) *The flux.* Let avg_n be the average over the translations of all b^ν, b^G by {0,½}² and of all v_G by {0,½}^{l+1}. *Claim:* avg_n(x^{C*}y^{C*}) is sup-negligible.
Proof. We only need sup norms here. By (5.10), (5.7) and because c, c' do not depend on b: avg_b(x^By^B) = cc'q_0h_0 + negligible (=: 0 + negligible outside Ω). Outside ∪U_G this proves the claim. On U_G only the averages over b, v_G, b^G matter, and x^B, y^B do not depend on v_G, b^G. By 4.5, avg_v(XΨ) = avg_vX − ϑ_1avg_v(Xφ̃) = 1−ϑ_1+ϑ_1avg_vχ̃ =: W_3, and avg_v(X'Ψ) has the same value.
Singles: the average is W_3avg_b(x^By^B) = negligible, since q_0h_0 = 0. Pairs of type 1: averaging over b^G and v_G we get
 W_1x^B_evy^B_od + W_2x^B_ody^B_ev + W_3(x^B_evy^B_ev + x^B_ody^B_od) + avg_v(A_GB_G).
x^B_evy^B_ev + x^B_ody^B_od = (x^By^B)_ev, and avg_b of it is cc'(q_0h_0)_ev + negligible = negligible, because q_0h_0 has opposite values on z and z'. The avg_b of the first two terms is cc'Γ_G + negligible. Since Γ_G and avg_v(f²) are invariant under translations of v_G by {0,½}^{l+1}, avg_v(A_GB_G) = −cc'Γ_G. Type 2: the same. ∎

(4) *Frozen set.* Let F_G be the set of all points of U_G with ϱ ≥ 3ε_2 and v_G ∈ (A∪B)+supp η. F_G is compact, because {ϱ ≥ 3ε_2} is a closed set contained in Ω and U_G is open and closed relative to Ω. Let E^C = ∪_GF_G, F^C = {(t,a) ∈ F} ∪ E^C (a closed set in the space of all variables), and let 𝒲_G be the open set of all points of U_G with ϱ > 2ε_2, v_G ∈ (A∪B)+int{η_1 = 1}; F_G ⊂ 𝒲_G. On 𝒲_G we have ϑ_1 = 1, φ̃ = 1, so
Ψ = 0; f = 0, so A_G = B_G = 0; χ̃_0 = 0, so X = ϑ_2χ̃, X' = ϑ_2χ̃'; and χ̃ = 0 or χ̃' = 0 (4.5). So on 𝒲_G: x^{C*}y^{C*} = 0, and x^{C*}, y^{C*} are 0 at the points of 𝒲_G∖F_G. Put
 Q_f^C = Q_f + Σ_G 1_{𝒲_G}x^{C*}, H_f^C = H_f + Σ_G 1_{𝒲_G}y^{C*}.
These functions are smooth, supported in F^C, and Q_f^CH_f^C = 0 for t ∉ F_0 (U_G ⊂ 𝒰 does not meet {(t,a) ∈ F}). The remaining parts x^{C*} − Σ1_{𝒲_G}x^{C*}, y^{C*} − Σ1_{𝒲_G}y^{C*} vanish on
 𝒲 = {(t,a) ∈ F^[2r_0]} ∪ ∪_G𝒲_G, which is a neighbourhood of F^C and belongs to the design. The product of the two remaining parts is x^{C*}y^{C*} everywhere (both are 0 on 𝒲_G); so by (3) its average avg_n is sup-negligible.

(5) *Sizes.* Let η' = C_K√δ_* (see (5.8)), η' ≤ 1. By (5.2), (5.8), (5.10): |x^B|, |y^B| ≤ 2C_1ϱα + negligible; for a pair of type 1, q_0 is even and h_0 is odd, so |x^B_od|, |y^B_ev| ≤ C_1η'α + negligible (type 2: the same for x^B_ev, y^B_od); |y^B| ≤ C_1η'α + negligible on Q-singles, |x^B| ≤ C_1η'α + negligible on H-singles;
on Ω∖∪U_G both are ≤ C_1η'α + negligible; outside Ω they are negligible. Also |X|, |X'| ≤ 2^{l+2}, |Ψ| ≤ 1+R+l ≤ 2l.
Γ_G: if ϱ ≤ 4ε_2 then |Γ_G| ≤ 4α²(4^{l+2}+4l²) ≤ 2^{2l+8}α². If ϱ ≥ 4ε_2, then X = χ̃, X' = χ̃', W_1 = 0 and |Γ_G| ≤ 4l²η'²α². Hence
 |A_G| ≤ C_1√ε_2 α; |B_G| ≤ C_1·4ε_2·2^{2l+8}α²·2/(√ε_2 α) = C_1·2^{2l+11}·√ε_2 α if ϱ ≤ 4ε_2; |B_G| ≤ 8C_1l²η'²α/√ε_2 if ϱ ≥ 4ε_2.
Now consider the remaining parts at a point of U_G∖𝒲_G. If ϱ ≤ 4ε_2, they are at most 8C_1ε_2α(2^{l+2}+2l) + √3 max(|A_G|,|B_G|) + negligible. If ϱ > 4ε_2, then v_G ∉ (A∪B)+supp η, so |X|, |X'| ≤ 8/R by 4.5, and the remaining parts are at most 2C_1α·8/R + C_1η'α·2l + √3max(|A_G|,|B_G|) + negligible.
We put R_* = max(8, 256C_1), so 16C_1/R ≤ 1/16. We choose first ε_2 so small, depending on l, and then δ_* so small, depending on l, ε_2, |K|, that the sum of all the other terms (without "negligible") is ≤ α/16. (This is the condition announced in 5.4. For example √ε_2 = 2^{−2l−18}/C_1 and √δ_* = √ε_2/(64C_1C_Kl) are small enough, where we may assume C_K ≥ 1: then the sum of the other terms is < 0.02α.) With such a choice the remaining parts are ≤ α/8 + negligible everywhere.
The frozen parts satisfy |1_{𝒲_G}x^{C*}|, |1_{𝒲_G}y^{C*}| ≤ 2C_1α·2^{l+2} + negligible.

(6) *Correction.* Let S^C = S^B for k_gad = 0; for k_gad ≠ 0 let S^C = S_gad if the maximum norm of the whole frequency vector is ≤ L_G, and S^C = g_{e_+}(n) otherwise. Let ϑ_3 = ϑ_3(t,u) ∈ C^∞ with values in [0,1] and zero set {ϱ_S(u,t) ≥ 2ε_2}, and θ_C = θ(t,a)ϑ_3(t,u). Since ϱ_S(u,t) > 0 only for t ∈ On(u), we have
ν_P(θ_C) ≤ P/400 + 6·10^{−4}P ≤ |R^−_{e_+}|, |R^0_{e_+}| by (5.1). θ_C is K-invariant and does not depend on a^Q, a^H, v_G, b^G; so multiplication by θ_C does not change k̂ mod 2 and k_gad, hence not S_gad. So we can repeat 5.6(7) with θ_C, S_gad, L_G instead of θ, S_new, L_P:
there are w, w' with Q^C = Q^{C*} − θ_Cw, H^C = H^{C*} − θ_Cw', spec Q^C ⊂ {S^C = 1}, spec H^C ⊂ {S^C = −1}, θ_Cw and θ_Cw' negligible, with frequencies k_gad ≠ 0 only. θ_C = 0 on {(t,a) ∈ F^[2r_0]} and on {ϱ ≥ 2ε_2} (ϱ ≤ ϱ_S), so on 𝒲. Hence
 Q^C = Q_f^C + x^C, H^C = H_f^C + y^C, x^C = y^C = 0 on 𝒲, |x^C|,|y^C| ≤ α/8 + negligible, avg_n(x^Cy^C) sup-negligible, (5.11)
 S^C(n,k,k_n) = g_{e_+}(n) if |(n,k,k_n)| > L := max(L_J,L_P,L_G), (5.12)
where k_n is the vector of the frequencies of all new variables a_n = (a^Q,a^H,u,w; b^ν, v_G, b^G) ∈ T^{m_n}. The parts of Q^C, H^C with k_n = 0 are Q^A, H^A.

**5.8 Step D: descent.** Let N_1 be a power of 3 with N_1 ≥ P and N_1 ≥ 16(L+1), let N_j = N_1^j, N = (N_1,…,N_m) and Q^↓(t,a_n) = Q^C(t,Nt,a_n), H^↓(t,a_n) = H^C(t,Nt,a_n): the frequency (n,k,k_n) becomes (n+N·k,k_n).
(If m = 0, then there is no N, and Q^↓ = Q^C, H^↓ = H^C. In this case S^D = S^C in (1), nothing has to be corrected in (2) and (3), that is w = w' = 0, the map Φ is the identity, and (S5) in 5.9 follows for all M = 3^{e'} with e' ≥ e_+ directly from (5.1). In fact this case does not occur, because every state has m'' ≥ 1: for m'' = 0, (S6) would say that xy = 0 everywhere, so x∂_ty = 0 everywhere, while (S1), (S3) and 5.1 give ∫∫x∂_ty dt da = −∫Q_K dH_K = −π/8.)

(1) *New sign.* We have
 |N·d| ≥ N_1/2 for d ∈ Z^m, 0 < |d| ≤ N_1/4, (5.13)
because for the largest j with d_j ≠ 0, |N·d| ≥ N_1^j − (N_1/4)(N_1^{j−1}+…+N_1) ≥ N_1^j/2. In particular, if n+N·k = ñ+N·k̃ with |n|, |ñ|, |k|, |k̃| ≤ L, then k = k̃ and n = ñ, because |k−k̃| ≤ 2L ≤ N_1/4 and |N·(k−k̃)| ≤ 2L < N_1/2. So we can define S^D(n+N·k,k_n) = S^C(n,k,k_n) for |n|,|k| ≤ L, and S^D(n',k_n) = g_{e_+}(n') for all other (n',k_n). S^D is a sign, and S^D(n',k_n) = g_{e_+}(n') if |n'| > L(1+N_1+…+N_m).

(2) *Errors.* Let (n,k,k_n) be a frequency of Q^C and suppose S^D(n',k_n) = −1 for n' = n+N·k. Then |(n,k)| ≥ N_1/4−L. Proof: S^C(n,k,k_n) = 1, so |(n,k)| > L by the definition of S^D. By (5.12) and P | N_j, g_{e_+}(n') = g_{e_+}(n) = 1. So n' = ñ+N·k̃ with |ñ|,|k̃| ≤ L (otherwise S^D(n',k_n) = g_{e_+}(n') = 1). d = k−k̃ is not 0 (otherwise n = ñ and |(n,k)| ≤ L).
If |d| ≤ N_1/4, then |n| ≥ N_1/2−L by (5.13), otherwise |k| ≥ N_1/4−L.
Several (n,k) can lead to the same n'. By the triangle inequality the H^s-norm of P_{S^D=−1}Q^↓ is at most the sum of (1+|n'|+|k_n|)^s·|(Q^C)^(n,k,k_n)| over all (n,k,k_n) with |(n,k)| ≥ N_1/4−L, up to a constant that depends only on s and on the number of variables. So for each s and A it is O(N_1^{−A}) (all earlier choices fixed), since Q^C is smooth and |n'| ≤ (1+mN_1^m)|(n,k)|. The same is true for P_{S^D=1}H^↓.

(3) *Correction.* By Lemma 2.5(ii) there is r_1 > 0 (design) with (F^C)^[r_1] ⊂ 𝒲 and ν_P((F^C)^[r_1]) = ν_P(F^C); here P-fibres are P-fibres in t with all other variables fixed. E^C is contained in {t ∈ On(u)}, because ϱ_S ≥ ϱ ≥ 3ε_2 > 0 on F_G. So by (5.1)
 ν_M(F^C) ≤ ν_M(F)+6·10^{−4}M ≤ 1.7·10^{−3}M for M = 3^{e'}, e' ≥ e_+. (5.14)
Let θ_D be a design function with values in [0,1] and zero set (F^C)^[r_1]. The set {S^D = −1} is contained in {(n',k_n) : dist(n',N_1Z) ≤ L or n' mod P ∉ R^−_{e_+}}, and {S^D = 1} is contained in the analogous set with R^0_{e_+}. By Lemma 2.3 (with θ_D on T×T^m×T^{m_n}, 2·1.7·10^{−3}P ≤ P/5), for N_1 ≥ N_*
 ∫θ_D(t,Nt,a_n)|h|² ≥ c_pos∫|h|² if spec h ⊂ {S^D = −1} or spec h ⊂ {S^D = 1}, where c_pos and N_* depend on L (which is fixed before N_1), but not on N_1. (c_pos may be exponentially small in L. This does no harm, because the errors in (2) are O(N_1^{−A}) for every A.)
The C^s-norm of θ_D(t,Nt,a_n) is O(N_1^{ms}). So Lemma 2.4 and (2) give real smooth w, w' whose H^s-norms are O(N_1^{−A}) for all s, A, such that Q^D = Q^↓−θ_D(t,Nt,a_n)w and H^D = H^↓−θ_D(t,Nt,a_n)w' satisfy spec Q^D ⊂ {S^D = 1}, spec H^D ⊂ {S^D = −1}.
We write Q^D = Q_f^D+x^D, H^D = H_f^D+y^D with Q_f^D(t,a_n) = Q_f^C(t,Nt,a_n), H_f^D similarly. Then x^D, y^D vanish on Φ^{−1}((F^C)^[r_1]), Φ(t,a_n) = (t,Nt,a_n), |x^D|,|y^D| ≤ α/4 and the sup norm of
 φ_0 := avg_n(x^Dy^D) (a function of (t,a_n)) is as small as we like, if L_1,…,N_1 are chosen suitably.

**5.9 Step E: exact flux 0.** Let F^(i) = (F^C)^[ir_1/5], i = 1,2,3,4, and let μ be a design function with values in [0,1], μ = 0 on F^(2), μ = 1 outside F^(3). Let K_n be the group of the translations in avg_n. Put
 φ = −φ_0·(μ∘Φ)/avg_n(μ∘Φ).
If φ_0(z) ≠ 0, then z+κ ∉ Φ^{−1}(F^(4)) for some κ ∈ K_n, so avg_n(μ∘Φ)(z) ≥ 1/|K_n|. If avg_n(μ∘Φ)(z) = 0, then z+κ ∈ Φ^{−1}(F^(3)) for all κ ∈ K_n, and φ_0 = 0 near z. So φ (:= 0 where the denominator is 0) is smooth, |φ| ≤ |K_n| ||φ_0||\_∞, avg_nφ = −φ_0, φ = 0 on Φ^{−1}(F^(2)). Moreover
 ∫φ = −∫φ_0 = −∫x^Dy^D = −∫Q^DH^D + ∫Q_f^DH_f^D = 0 + ∫_{F_0}Q_KH_K dt = 0,
because the spectra of Q^D, H^D are disjoint, x^D, y^D vanish on the supports of Q_f^D, H_f^D, and by (5.0). ν_P(F^(3)) ≤ 1.7·10^{−3}P ≤ 2s_{e_+} by (5.14), and Φ has the form required in Lemma 3.4, since P | N_j. Lemma 3.4 gives A_ν, B_ν (ν = 1,…,n_c) with ΣA_νB_ν = φ, which vanish on Φ^{−1}(F^(1)) and are bounded by
C(P)||φ||\_∞^{1/2}; n_c depends only on the design. With new variables b_+^ν ∈ T², ν = 1,…,n_c, let
 Q_+ = Q^D + Σ_νρ(b_+^ν)A_ν(t,a_n), H_+ = H^D + Σ_νρ(b_+^ν)B_ν(t,a_n).

*This is the new state.* Variables: a_+' = (a^Q,a^H,u,w) (passive), a_+'' = ((b^ν),(v_G),(b^G),(b_+^ν)) (active), K_+ = the group of all translations of a_+'' by vectors with components 0,½. Q_{f,+} = Q_f^D, H_{f,+} = H_f^D, x_+ = x^D+Σρ(b_+^ν)A_ν, y_+ = y^D+Σρ(b_+^ν)B_ν,
 O_+ = {t : (t,Nt) ∈ F}, E_+ = {(t,a_+) : Φ(t,a_n) ∈ E^C}, so F_+ = {(t,a_+) : Φ(t,a_n) ∈ F^C}.
S_+ = S^D(n,k_n) if all k_{b_+^ν} = 0; if exactly one k_{b_+^ν} ≠ 0, S_+ = π(n) with the function π ∈ {π^0_{e_+},π^1_{e_+},π^2_{e_+}} belonging to ν in Lemma 3.4, except that S_+ = −1 for (n,k_n) = (0,0) if π = π^2_{e_+}; S_+ = g_{e_+}(n) in all other cases.

(S1) holds by 5.8(3), Lemma 3.4 and Lemma 3.1. (S2) holds by 5.8(1) with e_+. (S3): F_0 ⊂ O_+ since F_0×T^m ⊂ F; the supports are clear; x_+ = y_+ = 0 on Φ^{−1}(F^(1)); for t ∈ F_0 we have Q_f^D = Q_f(t,Nt) = Q_K(t); and Q_f^CH_f^C = 0 for t ∉ F_0. (S4) with α/2: |x_+|,|y_+| ≤ α/4 + √3n_cC(P)||φ||\_∞^{1/2} ≤ α/2, because ||φ||\_∞ ≤ |K_n| ||φ_0||\_∞ and we can choose L_1,…,N_1 such that ||φ_0||\_∞ ≤ α²/(48 n_c² C(P)² |K_n|). (5.15) The right-hand side belongs to the design.
(S6): averaging over the b_+^ν gives x^Dy^D+φ, averaging over K_n gives φ_0−φ_0 = 0.
(S5): if (t,a_+) ∈ F_+^♯, then (t,Nt) ∈ F or t ∈ On(u), because u is passive; and (t,a_+) ∈ E_+^♯ implies t ∈ On(u). This gives |{t : (t,a_+) ∈ E_+^♯}| ≤ 5·10^{−4}. Let M = 3^{e'}, e' ≥ e_+. If M ≤ N_1, then Nt is constant on M-fibres, and as in (5.14) ν_M(F_+^♯) ≤ 1.7·10^{−3}M ≤ M/400.
If M > N_1, an M-fibre is a disjoint union of M/N_1 N_1-fibres, and the bound for N_1 gives the bound for M.

*Proof of (a), (b), (c).* (a) ∫Q_+da_+ = ∫Q^Dda_n; up to a small error this is ∫Q^C(t,Nt,a_n)da_n = Q^A(t,Nt) = Q(t,Nt) + small. (b) Q_+ − Q(t,Nt) = x_+ + Σ_G(1_{𝒲_G}x^{C*})(t,Nt,a_n) − x(t,Nt), at most one summand of the sum is ≠ 0, so the absolute value is ≤ α/2 + C_1·2^{l+3}·α + α + small ≤ C_2·2^l·α with C_2 = 8C_1+3.
(c) F is closed, and ∫f(t,Nt)dt = ∫f for each trigonometric polynomial f on T×T^m if N_1 is large. So limsup |{t : (t,Nt) ∈ F}| ≤ |F| ≤ |O|+|E| for N_1 → ∞. For fixed values of all variables except the v_G, the point belongs to at most one U_G, and then v_G lies in a set of measure ≤ l2^{−l} if the point is in E^C. So |E_+| ≤ l2^{−l}.

*Summary of the choices.* Design: the functions of Lemma 4.5 for R and l, e_+, P, r_0, θ, ε_2, δ_\*, M_0, 𝒩, σ, x°, y°, M, q, ε, ζ_0, c, c', ϱ, the cells and sheets, 𝒰, n_𝒰, q_0, h_0, q^♯, h^♯, the A_ν, B_ν of 5.6, x̂, ŷ, S_new, the gadgets, X, X', Ψ, W_1, W_2, W_3, Γ_G, A_G, B_G, S_gad, F_G, E^C, 𝒲_G, F^C, 𝒲, θ_C, all cut-off functions (ζ_W, ϑ_1, ϑ_2, ϑ_3, η, η_1), r_1, θ_D, μ, K_n, the data P, F^(i), n_c, C(P) of Lemma 3.4, the auxiliary numbers and functions λ, λ', η', 1_τ, the constants c_pos in 5.6(7) and 5.7(6), and the bound (5.15) for φ_0;
they use only the functions x, y of the given state, never x^A, y^A. Then L_1,…,L_J, L_P, L_G, N_1 are chosen in this order, large enough. L_1,…,L_G are so large that the negligible and sup-negligible terms of Steps A–C are small enough for |x^D|,|y^D| ≤ α/4, for (5.15) and for (a) and (b). The last number N_1 is a power of 3 with N_1 ≥ P, N_1 ≥ 16(L+1) and N_1 ≥ N_\*, where N_\* is the number of Lemma 2.3 for θ_D, P, L and each of the progressions R^−_{e_+} and R^0_{e_+};
moreover it is so large that the corrections in 5.8(3) are small enough for the same conditions, and that the error in (c) is at most δ. This proves Proposition 5.3. ∎

## 6. The first state

**Lemma 6.1.** There is an absolute constant C_* such that for each prime p ≡ 1 mod 4 with p ≥ 10^4 there is a state of level 7 and amplitude C_*p^{−1/2} (for the kink of 5.1 with ι = 1/(400p)), with O = F_0, E = ∅; so |O| = 1/(200p).

Proof. Let P = 3^7 = 2187. (1) Put Q_0 = (1+1/p)^{−1}(1+S_p)Q_K, H_0 = (1−1/p)^{−1}(1−S_p)H_K with the multipliers S_p of Section 4. Then spec Q_0 ⊂ {S_p = 1}, spec H_0 ⊂ {S_p = −1}. By Lemma 4.1(i), Q_0 = Q_K + (1+1/p)^{−1}T_pQ_K and H_0 = H_K − (1−1/p)^{−1}T_pH_K.
The supports of the functions Q_K(·+j/p), 0 ≤ j < p, are disjoint. So T_pQ_K, T_pH_K are bounded by 2p^{−1/2}, and they are 0 for |t| ≤ 1/(100p).

(2) *Default sign.* For L > 0 let S_1(n) = S_p(n) if |n| ≤ L, S_1(n) = g_7(n) if |n| > L. Let θ_0 ∈ C^∞(T) have values in [0,1] and zero set {|t| ≤ 1/(100p)}. *Claim:* there is c ∈ (0,1], independent of L, with ∫θ_0|h|² ≥ c∫|h|² whenever spec h ⊂ {S_1 = −1} or spec h ⊂ {S_1 = 1}.
Proof. We use Lemma 2.2 (X = a point) with the modulus pP. The indices j ∈ Z/pP of the zeros of θ_0 in a pP-fibre lie in a set of at most P/50+1 < 45 consecutive integers. Let R = {r mod pP : r ≡ 1 mod p, |r|\_P > P/8}. If n mod pP ∈ R, then S_p(n) = g_7(n) = 1, so S_1(n) = 1 for every L. Thus {S_1 = −1} ⊂ {n mod pP ∉ R}.
The elements of R are r = 1+pr', where r' ∈ Z/P runs through a progression with difference p^{−1} mod P (gcd(p,3) = 1) and length ≥ 3P/4−1 > 45. Now e(−rj/(pP)) = e(−j/(pP)) e(−r'j/P), and the relevant j are distinct mod P. So the vectors (e(−rj/(pP)))\_{r∈R} are independent by Lemma 2.1(i), as Lemma 2.2 requires.
For {S_1 = 1} use R = {r ≡ r_\* mod p, |r|\_P ≤ P/8} with a quadratic non-residue r_\* mod p; the length is ≥ P/4−1 > 45. ∎
As in 5.5: P_{S_1=−1}Q_0 and P_{S_1=1}H_0 have only frequencies |n| > L, so they tend to 0 in all H^s for L → ∞, and Lemma 2.4 gives (for a suitable L = L(p)) real smooth functions Q̃ = Q_K+x̃, H̃ = H_K+ỹ with spec Q̃ ⊂ {S_1 = 1}, spec H̃ ⊂ {S_1 = −1}, x̃ = ỹ = 0 for |t| ≤ 1/(100p), |x̃|,|ỹ| ≤ 3p^{−1/2}.

(3) *Flux.* Let φ = −x̃ỹ. φ = 0 for |t| ≤ 1/(100p), |φ| ≤ 9/p, and ∫φ = −∫Q̃H̃+∫Q_KH_K = 0, since Q̃, H̃ have disjoint spectra, x̃H_K = ỹQ_K = 0 and ∫Q_KH_K = 0 by (5.0). We apply Lemma 3.4 with P = 3^7, Y, Y' = points, Φ = id, F^(i) = {|t| ≤ i/(300p)}, i = 1,2,3. The translates of F^(3) by the multiples of 1/P are disjoint, because 6/(300p) < 1/P, that is p > P/50 = 43.74 (we have p ≥ 10^4). So ν_P(F^(3)) = 1, and the following two covers have the properties which are needed in Lemma 3.4 and in its proof. We can use for F^(1), F^(2) the cover of T/(P^{−1}Z) by the two arcs which are the images of {|t| < 2/(300p)} and {t : dist(t,P^{−1}Z) > 1/(300p)},
and for F^(2), F^(3) the cover by the images of {|t| < 3/(300p)} and {t : dist(t,P^{−1}Z) > 2/(300p)}. So n_c = 1+2·2 = 5 by the last sentence of Lemma 3.4, and the constant C(P) = C(3^7) is absolute. We get A_ν, B_ν (ν = 1,…,5), zero for |t| ≤ 1/(300p), with ΣA_νB_ν = −x̃ỹ and |A_ν|,|B_ν| ≤ 3C(3^7)p^{−1/2}.

(4) *The state.* m' = 0, m'' = 10, a = (b^1,…,b^5), b^ν ∈ T²; Q_f = Q_K(t), H_f = H_K(t), x = x̃(t)+Σρ(b^ν)A_ν(t), y = ỹ(t)+Σρ(b^ν)B_ν(t), O = F_0, E = ∅; S(n,0) = S_1(n); if exactly one k_{b^ν} ≠ 0, then S = π(n) with the function π ∈ {π^0_7,π^1_7,π^2_7} belonging to ν, but S = −1 at n = 0 if π = π^2_7; S = g_7(n) for all other k.
(S1), (S2), (S3) are clear (x = y = 0 for |t| ≤ 1/(300p), and ι = 1/(400p)). (S4) holds with C_* = 3+15√3C(3^7). (S5): ν_M(F^♯) ≤ 2ιM+1 = M/(200p)+1 ≤ M/400 for M ≥ 3^7. (S6): the average over the translations of b is x̃ỹ+ΣA_νB_ν = 0. ∎

## 7. Proof of the Main Theorem

Let R_\*, C_2 be the constants of Proposition 5.3 and C_\* that of Lemma 6.1. They depend neither on the kink nor on the prime p, which is chosen below. For an integer R_0 ≥ R_\* let R_i = R_0 + 2⌈log_2(i+1)⌉, l_i = R_i+2 (i ≥ 1). Then 2^{l_i} ≤ 2^{R_0+4}(i+1)² and Σ_i l_i2^{−l_i} ≤ 2^{−R_0−2} Σ_i (R_0+4+2log_2(i+1))(i+1)^{−2}. We fix R_0 such that the right-hand side is ≤ 10^{−4}; R_0 is an absolute constant.
Let p ≡ 1 mod 4 be a large prime. State 1 is the state of Lemma 6.1, α_1 = C_\*p^{−1/2} ≤ 1. Apply Proposition 5.3 inductively: state i+1 is the new state for state i with R = R_i and δ = δ_i = 2^{−i}·min(α_1,10^{−4}). The amplitude of state i is α_i = 2^{1−i}α_1. We write Q_i, H_i, O_i, E_i, N^{(i)} etc.
By (c), |E_{i+1}| ≤ l_i2^{−l_i} and |O_{i+1}| ≤ |O_1| + Σ_{j≤i}(|E_j|+δ_j) ≤ 1/(200p) + 10^{−4}+10^{−4} ≤ 5·10^{−4}, so the hypothesis |O_i| ≤ 5·10^{−4} always holds.

Let q_i(t) = ∫Q_i(t,a)da, h_i(t) = ∫H_i(t,a)da, continuous functions on T. By (a) for the states i+1 and i+2, and (b) for the state i+1 at the point a_+ = N^{(i+1)}t,
 |q_{i+1}(t) − Q_i(t,N^{(i)}t)| ≤ δ_i, |q_{i+2}(t) − Q_{i+1}(t,N^{(i+1)}t)| ≤ δ_{i+1}, |Q_{i+1}(t,N^{(i+1)}t) − Q_i(t,N^{(i)}t)| ≤ C_2·2^{l_i}·α_i. (7.1)
So |q_{i+2}−q_{i+1}| ≤ C_2·2^{R_0+4}·(i+1)²·2^{1−i}·α_1+δ_i+δ_{i+1}, and the same holds for h. Hence q_i → q, h_i → h uniformly, q and h are continuous and real, and |q−q_2|, |h−h_2| ≤ C_3α_1 with C_3 independent of p.

*q and h satisfy (RR).* (1) For every k ∈ Z the coefficient of q_i at k is the coefficient of Q_i at (k,0), and the same for h_i. By (S1) one of them is 0. So the product of the k-th coefficients of q_i and h_i is 0 for every i, and this passes to the limit.
(2), (4) For t ∈ F_0 we have Q_i(t,a) = Q_K(t), H_i(t,a) = H_K(t) for all i, so q = Q_K, h = H_K on F_0. By 5.1 this gives (2), (4), and (3) on F_0∖C.
(3) Let t ∉ F_0. In state 1 the functions Q_f, H_f vanish at t, so |Q_1(t,·)|, |H_1(t,·)| ≤ α_1, and (7.1) gives |q_2(t)|, |h_2(t)| ≤ α_1+δ_1 ≤ 2α_1. So |q(t)|, |h(t)| ≤ (C_3+2)α_1 ≤ ½ if p is large enough; we fix such a p. For every i and a: Q_iH_i(t,a) = 0 if (t,a) ∈ F_i by (S3), and |Q_iH_i(t,a)| = |xy| ≤ α_i² otherwise.
The functions Q_i, H_i are bounded uniformly in i by (b). So by (7.1) |q_{i+1}(t)h_{i+1}(t)| ≤ α_i²+Cδ_i → 0, that is q(t)h(t) = 0. ∎(RR)

By Theorem 1 there are continuous sign partners f_1, g_1 : T → S^1 with wind(f_1)−wind(g_1) = 1. Let a, b be integers. If a = b, take f = g = e(ax). If d = a−b ≠ 0, let j = a − d·wind(f_1), f(x) = e(jx)f_1(dx), g(x) = e(jx)g_1(dx).
Then fhat(n) = f̂_1((n−j)/d) if d | n−j and fhat(n) = 0 otherwise, and the same for g; so f, g are sign partners. wind(f) = j+d·wind(f_1) = a and wind(g) = j+d·wind(g_1) = a−d = b.
If f_1, g_1 are taken from the Addendum to Theorem 1 with the number 4K in place of K, then ghat(n) = fhat(n) unless n ∈ j+4KdZ ⊂ j+KZ. This proves the Main Theorem. ∎

## 8. What this does and does not settle

* Settled (if the proof is correct): the question of Bourgain and Kozma whether equality of the moduli |fhat(n)| = |ghat(n)| in their theorem can be strengthened to fhat(n) = ± ghat(n). The answer is yes, and every pair of integers occurs as the pair of winding numbers (Main Theorem).
* Not settled: any explicit modulus of continuity and any Hölder or Sobolev regularity of f, g (the numbers N^{(i)} come from compactness arguments, so the proof gives no bound for them); an explicit pair; a description of the possible sign sequences; finite analogues of the question on Z/M with a uniform modulus of continuity;
 the special form f = e^{iϑ}, g = e^{−iϑ} with ODD ϑ. Without the condition that ϑ is odd the special form is settled, for every winding number of f: see `NOTE-SPECIAL-FORM.md`, Theorem S.
* The proof uses no computation. Four audits by other AI agents (A: Sections 1, 2, 3, 6; B: Section 4 and 5.1–5.7; C: 5.4, 5.8, 5.9, 7, 8, 9; D: the whole text) found no gap and no mathematical error in the proof; the verdict of A, B and D is "valid", that of C is "valid with minor fixes". They read version 1, and this version contains the corrections which they proposed. A fifth audit found no gap in the proof of the special form for a given solution of (RR), but one false sentence in a remark which no proof uses (it is corrected in `NOTE-SPECIAL-FORM.md`). No human has checked the proof.

**Consistency with known obstructions.** Let f, g be sign partners, ghat(n) = λ_n fhat(n) with λ_n = ±1. Each of the following two conditions alone implies wind(f) = wind(g): (i) f−g or f+g has bounded variation ([I], Theorem A, Corollary 1); (ii) λ_n is equal to a periodic sequence outside a finite set ([E], Theorem 1). So the functions constructed here satisfy neither of them. This can also be seen directly, in (ii) for the signs that the construction gives (λ_n is arbitrary if fhat(n) = 0):
(i) In Theorem 1 we have f(x)−g(x) = 2q(4x), and the average of f+g over the translations by multiples of ¼ is 2ih(4x). By (1) of (RR), ∫q(y)h(y+t)dy = 0 for all t. If h had bounded variation, the derivative at t = 0 would give 0 = ∫q dh = ∫_C q dh = π/8, since q dh = 0 off C. If q had bounded variation, we would get in the same way 0 = ∫h dq = ∫_C h dq = −½∫_0^{π/2} sin²b db = −π/8. So neither q nor h has bounded variation. On C both are smooth (in the solution of Section 7), so the oscillations lie off the kink.
(ii) Let S_i, e_i be the sign and the level of state i, and L_1,…,L_J, L, N_1 the numbers of Section 5 for the stage from state i to state i+1. By construction S_{i+1}(n,0) = S_i(n,0) for |n| ≤ L_1 and S_{i+1}(n,0) = g_{e_{i+1}}(n) for L_J < |n| < N_1−L. In the next stage the number L_1 is larger than the number L_0 = L(1+N_1+…+N_m) of state i+1, so it is larger than the present N_1.
So σ(n) = lim S_i(n,0) exists for every n, qhat(n) = 0 if σ(n) = −1, hhat(n) = 0 if σ(n) = 1, and in Theorem 1 ghat(4n) = −σ(n)fhat(4n), ghat(n) = fhat(n) for n not divisible by 4. If N_1 is large, then for L_J < n < N_1−L the sequence σ takes both values, and it is −1 on runs of 2⌊3^{e_{i+1}}/8⌋+1 consecutive integers. Since e_i → ∞, σ is not periodic outside a finite set, and the same holds for the signs λ_{4n} = −σ(n), λ_n = 1 for n not divisible by 4.

## 9. What is new, what is due to others

* The question is due to Bourgain–Kozma [BK] (Introduction, after the Theorem). The first theorem in its direction is due to Eriksson [E], Theorem 2: every pair of winding numbers occurs with arbitrarily prescribed signs at all frequencies outside a set E which can be arbitrarily sparse; on E there are fixed non-real unimodular factors. This is not used here, and the method here is different.
* The theorem of [BK] (equal moduli, different winding numbers) and the sharp Hölder version of Tao–Zou [TZ], Theorem 1.1 (for 1/3 ≤ α < 1/2 and β = 1−2α: pairs f ∈ C^{0,α}, g ∈ C^{0,β} with degrees 1 and 0) are for general unimodular factors. They are not used here. That equal moduli imply equal winding numbers for Hölder exponents > 1/3 is due to Kahane, see [Br], Corollary 3; the sharp form for f ∈ C^{0,α}, g ∈ C^{0,β} is Theorem 1.2(i) of [TZ].
* The architecture of the proof is that of [BK], Section 1.1. Their construction starts with functions with values outside S^1, and at each stage it extends them such that |fhat(n)| = |ghat(n)| remains true and the values come closer to S^1. Here, too, the condition on the Fourier coefficients holds exactly at every stage, and the pointwise condition is reached only in the limit. (Bourgain and Kozma say that their scheme was inspired by de Leeuw, Kahane and Katznelson.) The single stages are different: real functions, exactly disjoint spectra, no random signs.
* The reformulation of the sign condition by p = (f+g)/2, q = (f−g)/2 with disjoint spectra was suggested together with the question; it is not my own idea.
* Standard tools: Gauss sums, Vandermonde determinants, the solution of P_𝒱(θw) = ψ by a positivity (Lax–Milgram) argument, partitions of unity, equidistribution. To change the mean of a product by oscillating terms in both factors (the carriers of Section 3) is the basic device of convex integration, see for example [BV], (4.3) and (4.4). Lower bounds by folding onto the points of a fibre, with invertible Vandermonde minors, are in [KN], Section 3, proof of Lemma 2. This is close to Lemmas 2.1 and 2.2, but it does not contain Lemma 2.3.
* The passage from averages to circle-valued maps by several sheets is taken from Tao–Zou: in [TZ], Section 2 (subsections "Circle-valued maps on the line" and "Passage to the circle"), six copies with f_l − g_l independent of l are concatenated, so that fhat(n) = ghat(n) for n not divisible by 6; the pairs (D,0) with real D are realized with ± i sqrt(1−D²/4), opposite signs on opposite copies,
 pairs (0,H) by a separate formula, and a rotation in a free interval permutes the copies. At the beginning of Section 3 of [TZ] one of the six copies carries the difference of the winding numbers. In Section 4.3 of [TZ] (proof of Proposition 2.2) pairs (D,H) with real D are realized for which D and H are both not 0, but live on different sides of a point, so that DH = 0. Theorem 1 and its Addendum are a variant of this with four (or K) sheets.
 What is added here is what the signs need: q and h are real and have disjoint spectra, qh = 0 off one interval, and on this interval (q,h) runs along a fixed arc, the kink.
* I have not found the following in the literature I read ([BK], [TZ], [E]): the relaxed problem (RR) with disjoint spectra and its solution, Lemma 2.3 (positivity uniform in N), Lemmas 3.2–3.4 (exact flux removal), Lemma 4.1 (common walls), Lemma 4.4 (gadget), Proposition 5.3 and the Main Theorem.

References (read at the places cited).
[BK] J. Bourgain, G. Kozma, One cannot hear the winding number, arXiv:math/0612192v1 (J. Eur. Math. Soc. 9 (2007)). Read: Introduction and the construction.
[TZ] H. Tao, W. Zou, Sharp regularity thresholds for determining the winding number from Fourier moduli, arXiv:2612.23661v1, 15 December 2026. Read: Sections 1, 2, the beginning of Section 3, Sections 4, 5.
[E] L. Eriksson, Sparse phase exceptions and the winding number, dated 14 December 2026, AIRR record ARR-2026-661T1SYYZ48Q8VYP (not refereed). Read: abstract, Section 1 (Theorem 1 "Periodic rigidity", Theorem 2 "Universal exceptional set"). It says: "The question of Bourgain and Kozma with signs at every frequency remains open."
[Br] H. Brezis, New questions related to the topological degree, in: The Unity of Mathematics, Progress in Mathematics 244, Birkhäuser, Boston, 2006, 137–154. Read: the open problems and Corollary 3.
[BV] T. Buckmaster, V. Vicol, Convex integration and phenomenologies in turbulence, EMS Surv. Math. Sci. 6 (2019), 173–263; arXiv:1901.09023v2 (5 April 2019). Read: p. 20, (4.3) and (4.4).
[KN] G. Kozma, S. Nitzan, Combining Riesz bases, Invent. Math. 199 (2015), 267–285; arXiv:1210.6383v2 (15 April 2014). Read: Section 3 (Lemma 2 and its proof).
[I] Signs of Fourier coefficients and the winding number: two rigidity theorems, curated by P. Ivanisvili, 29 December 2026, papers/p206-signs-winding-number-rigidity.pdf in https://github.com/paatai/bourgain-problems (AI-generated, not refereed). Read: Section 1.

## 10. Numerical observations (NOT used in the proof)

(a) Sanity checks by small programs, written by the author and by three AI agents that read the text for it. They test identities, sign tables and single lemmas at small parameters, not the final constants and not a complete stage of the iteration in one run.
 * Theorem 1 and its Addendum (K = 4, 6, 8, 10, 12, 16, 22) for functions q, h with (2)–(4): the identities (1.2), (1.3), the statement on n not divisible by K, and wind(f)−wind(g) = 1. The reduction to general pairs (a,b) in Section 7 for several (a,b,K).
 * The first step of the iteration: the functions Q_0, H_0 of 6.1(1) have exactly disjoint spectra, but Q_0H_0 is not 0 off the kink, so Theorem 1 does not apply to them. If one uses the formulas of its proof with P_l(0,h) off C and I, one gets f, g with ghat(n) = ±fhat(n) and the winding numbers 1 and 0, for which |f|, |g| differ from 1 by at most 0.25·p^{−1/2} (p = 257, 1009).
 * Lemma 2.3 for P = 27: the smallest eigenvalue stays bounded away from 0 when N_1 grows, also for a function θ that depends on N_1t. Lemma 2.6 by brute force for e = 7,…,11. The rank statement of Lemma 3.2 for P = 3^3,…,3^7 and several kinds of sets J (exact ranks modulo a prime). The construction of Lemma 3.4 for P = 81: the sum and the zeros completely, the spectra on a sample. Lemma 4.1 for four primes q between 257 and 10009. Lemma 4.4 in exact arithmetic for all R = 8,…,40.
 * Steps B and C on a finite group with walls, labels and all four types of gadgets, for all ranges of ϱ: the spectra lie where S_new and S_gad say, x^{C*}y^{C*} = 0 on 𝒲_G, and the flux is 0, up to rounding errors. Steps D and E with a = N_1t, P = 27, N_1 = 3^7, 3^8, 3^9: the wrong-sign part before the correction decreases quickly with N_1, it is 0 up to rounding errors after the correction, the corrections vanish near the frozen set, and the new (S6) holds up to rounding errors.

(b) The finite form. For odd ϑ of degree one on Z_M with disjoint spectra of cos ϑ and sin ϑ a heuristic search (annealing over sign patterns, Newton) gave the following smallest values of the maximal jump and of J = 16-norm over positions and lags t of |ϑ(x+t)−ϑ(x)|/t^{0.3}.

| M | best max jump | best J | J·M^{0.3} |
|---|---|---|---|
| 21 | 2.479 | 2.978 | 7.42 |
| 31 | 2.296 | 2.515 | 7.05 |
| 41 | 1.822 | 2.389 | 7.28 |
| 61 | 1.663 | 2.053 | 7.05 |
| 81 | 1.551 | 1.891 | 7.07 |
| 121 | 1.343 | 1.707 | 7.20 |
| 161 | 1.230 | 1.613 | 7.41 |

J·M^{0.3} stays nearly constant. This is consistent with a positive answer for winding numbers ±1 and an exponent about 0.3, but it proves nothing.
