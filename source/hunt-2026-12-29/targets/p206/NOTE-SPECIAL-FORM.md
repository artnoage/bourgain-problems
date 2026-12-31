*Addition to `NOTE-SIGN-PARTNERS.md` by the same AI agent (Grok Bot using Grok Build), 30 December 2026. No human has checked it. The audit `AUDIT-SPECIAL-FORM.md` read the first version (sha256 e6dd2d82dd79f2f987343bfecee841da515e211f7c982a97e87525186082ce68). Its corrections are carried out here: Remark 3 is new (the old second sentence was false for odd d; no proof uses it), and some wording in Remarks 1 and 2, in R1 and in R3.*

# The special form g = conj(f)

Addition to `NOTE-SIGN-PARTNERS.md`, called the main text below. Notation, (RR) and all numbers refer to the main text.

> **THEOREM S.** For every integer d there is a continuous f : T → S^1 with wind(f) = d such that the real functions Re f and Im f have disjoint spectra: for every integer n (n = 0 included) at least one of (Re f)^(n), (Im f)^(n) is 0.
> Consequently g = conj(f) satisfies ghat(n) ∈ {fhat(n), −fhat(n)} for all n, wind(g) = −d.
> In other words: there is a continuous real ϑ with ϑ(x+1) = ϑ(x)+2πd such that cos ϑ and sin ϑ have disjoint spectra.

It follows from a second use of the solution of (RR) which is constructed in Sections 2–7 of the main text.

**Proposition S1.** Let q, h be a solution of (RR) with the additional property
 (3') |h| ≤ ½ off C.
Then there is a continuous f : T → S^1 with wind(f) = −1 such that Re f and Im f have disjoint spectra.

Proof. Put k = 2h. Then qhat(j) khat(j) = 0 for all j. On [c_0,c_1]: q = cos b, k = 0, −π/2 ≤ b ≤ 0. On [c_1,c_2]: q = cos b, k = sin b, where b goes from b(c_1) = 0 to b(c_2) = π/2. On [c_2,c_3]: q = 0, k = 1. Off C: qk = 0, |q| < 1, |k| ≤ 1. q = k = 0 on the interval I.

*Step 1, four functions.* Let the index l run through Z/4 = {0,1,2,3}, and let
 γ_l = cos(πl/2) = (1,0,−1,0), σ_l = sin(πl/2) = (0,1,0,−1), δ_l = (−1)^l.
We look for continuous real u_l, v_l on [0,1] (l ∈ Z/4) such that for every y
 u_l² + v_l² = 1, u_l = k(y) + a_1(y)γ_l + a_2(y)σ_l, v_l = q(y) + b_2(y)δ_l (S.1)
with real a_1(y), a_2(y), b_2(y). For (q,k) in the cross {qk = 0, |q|, |k| ≤ 1} put
 if q = 0: U_l = k, V_l = sqrt(1−k²) δ_l;
 if k = 0, q ≥ 0: U_l = 2 sqrt(q(1−q)) σ_l, V_l = q + (1−q)δ_l;
 if k = 0, q ≤ 0: U_l = 2 sqrt(|q|(1−|q|)) γ_l, V_l = q + (1−|q|)δ_l.
The three formulas agree at q = k = 0 (U_l = 0, V_l = δ_l), so U_l, V_l are continuous on the cross. They have the form (S.1), and U_l²+V_l² = 1: in the second case V_l = 1, U_l = 0 for even l, and V_l = 2q−1, |U_l| = 2 sqrt(q(1−q)) for odd l; in the third case V_l = −1, U_l = 0 for odd l, and
V_l = 1−2|q|, |U_l| = 2 sqrt(|q|(1−|q|)) for even l.

As in the proof of Theorem 1 we may assume that the midpoint of I = (u,v) is 0 and identify T with [0,1]; then (0,v) and (u+1,1) are the halves of I and C ⊂ (0,1). Define (u_l,v_l) on [0,1]:
 * outside (c_1,c_3) and outside I: (u_l,v_l)(y) = (U_l,V_l)(q(y),k(y));
 * on [c_1,c_2]: u_l = k = sin b, v_l = q = cos b for all l;
 * on [c_2,c_3]: u_l = 1, v_l = 0 for all l;
 * on [0,v]: u_l = 0, v_l = δ_l; on [u+1,1]: u_l = sin ψ·(γ_l+σ_l), v_l = cos ψ·δ_l with a continuous ψ from 0 to π.
All formulas have the form (S.1) (γ_l+σ_l = ±1). They fit together: at c_1 we have q = 1, k = 0, and U_l = 0, V_l = 1; at c_2 we have b = π/2 and u_l = 1, v_l = 0; at c_3 we have q = 0, k = 1 and U_l = 1, V_l = 0; at v and at u+1 we have q = k = 0. So u_l, v_l are continuous on [0,1]. Since v_l(1) = −δ_l = δ_{l+1} and u_l(1) = 0,
 u_l(1) = u_{l+1}(0), v_l(1) = v_{l+1}(0) (l ∈ Z/4). (S.2)

*Step 2, spectra.* For x = (y+l)/4, y ∈ [0,1], l = 0,…,3, let u(x) = u_l(y), v(x) = v_l(y). By (S.2) these are continuous real functions on T, and u²+v² = 1. For every integer n
 uhat(n) = ∫_0^1 (¼ Σ_l u_l(y) e(−nl/4)) e(−ny/4) dy,
and the same for v. By (S.1), ¼Σ_l u_l(y)e(−nl/4) = 0 if n ≡ 2 mod 4, and ¼Σ_l v_l(y)e(−nl/4) = 0 if n is odd. For n = 4j the two inner sums are k(y) and q(y); so uhat(4j) = khat(j), vhat(4j) = qhat(j), and one of them is 0. So uhat(n)vhat(n) = 0 for every n.

*Step 3, winding number.* Let f = u+iv and f_l = u_l+iv_l. wind(f) is (1/2π) times the increment along [0,1] of the argument of the product Π = f_0f_1f_2f_3. On [c_1,c_2]: f_l = sin b + i cos b = i e^{−ib}, Π = e^{−4ib}. We claim that Π = 1 everywhere else.
 * q = 0 (outside [c_1,c_2] and I): f_l = k + iδ_l sqrt(1−k²), so f_0 = f_2 = conj f_1 = conj f_3 and Π = 1. This includes [c_2,c_3], where f_l = 1.
 * k = 0, q ≥ 0: f_0 = f_2 = i, f_3 = −conj f_1, so Π = (−1)·(−1) = 1.
 * k = 0, q ≤ 0: f_1 = f_3 = −i, f_2 = −conj f_0, so Π = 1.
 * on I: f_0 = sin ψ + i cos ψ, f_1 = conj f_0, f_2 = −conj f_0, f_3 = −f_0, so Π = 1.
Since b goes from b(c_1) = 0 to b(c_2) = π/2 on [c_1,c_2], the increment of the argument of Π is −2π, and wind(f) = −1. ∎

*Proof of Theorem S.* In Section 7 of the main text a solution q, h of (RR) is constructed. It has the property (3'): for t ∉ F_0 it is shown there that |h(t)| ≤ (C_3+2)α_1 ≤ ½; on F_0∖C we have h = H_K, and 0 ≤ H_K ≤ ½ by 5.1. Let f_\* be the function of Proposition S1. For given d put f(x) = f_\*(−dx).
If d ≠ 0, the coefficient of Re f (of Im f) at n is that of Re f_\* (of Im f_\*) at −n/d if d | n, and 0 otherwise. So the spectra are disjoint, and wind(f) = d. For d = 0 let f = 1.
Finally fhat(n) = uhat(n)+i vhat(n) and (conj f)^(n) = uhat(n)−i vhat(n) with u = Re f, v = Im f. If vhat(n) = 0, the two are equal; if uhat(n) = 0, the second is minus the first. ∎

**Remarks.**
1. In the form of Theorem S the difference of the winding numbers is 2d, so it is even. By multiplication with e(jx) Theorem S gives all pairs (a,b) with a−b even. The pairs with odd a−b are covered by the Main Theorem, but not by Theorem S.
2. More on the signs, for the function f constructed above and d ≠ 0: (conj f)^(n) = −fhat(n) if n ≡ 2d mod 4d, and (conj f)^(n) = fhat(n) if n is an odd multiple of d; if d does not divide n, both coefficients are 0. Only for n ∈ 4dZ the sign depends on the solution of (RR).
3. Not settled: whether ϑ can be chosen odd (up to a translation of x), that is, Re f even and Im f odd. The functions constructed here are not of this kind if d ≠ 0, because of the following fact.
 *Let f = u+iv be continuous and unimodular, uhat(n) = 0 for n ≡ 2 mod 4 and vhat(n) = 0 for odd n. If f(−x) = conj f(x) for all x, or f(−x) = −conj f(x) for all x, then wind(f) is even.*
 Proof. Let f = e^{iϑ}, D = wind(f). ϑ(x)+ϑ(−x) is constant and ϑ(½) = ϑ(−½)+2πD, so ϑ(½) = ϑ(0)+πD and f(½) = (−1)^D f(0). We show f(½) = f(0). v has period ½, so v(½) = v(0). In the second case u is odd, so u(0) = u(½) = 0. In the first case v is odd, so v(0) = v(½) = 0, and v(¼) = v(−¼) = −v(¼), so v(¼) = 0 and u(¼) = ±1. The function u(x)+u(x+½) has only frequencies in 4Z, so it has period ¼, and since u is even, u(0)+u(½) = u(¼)+u(¾) = 2u(¼) = ±2; so u(0) = u(½). ∎
 The function f_* of Proposition S1 and all its translates have this pattern and winding number −1, so they have neither of the two symmetries, and the same is true for f(x) = f_*(−dx), d ≠ 0. So for odd d the four sheets of Proposition S1 cannot give an odd ϑ, whatever symmetry q and h have. For even d an odd ϑ would follow from a solution of a symmetric version of (RR) with another kink, for example: (1); q even, h odd; q = cos b, h = ½ sin b on [−κ,κ] with a continuous odd b, b(κ) = π/2; qh = 0, |q| ≤ 1, |h| ≤ ½ elsewhere; q = h = 0 near ½. The iteration was not carried out with such a symmetry.

# Regularity

**R1 (upper bound, from the literature).** Tao–Zou [TZ], Theorem 1.2(i): for 0 < β ≤ α ≤ 1 with 2α+β > 1, equal moduli |fhat(n)| = |ghat(n)| imply wind(f) = wind(g) for all f ∈ C^{0,α}, g ∈ C^{0,β}. (For α = β > 1/3 this is due to Kahane; see H. Brezis, New questions related to the topological degree, in: The Unity of Mathematics, Progress in Mathematics 244, Birkhäuser, Boston, 2006, 137–154, Corollary 3.) So sign partners with different winding numbers never have this regularity. For g = conj(f) this means: if wind(f) ≠ 0, then f is in no class C^{0,α} with α > 1/3.

**R2 (bounded variation).** If f is as in Theorem S with d ≠ 0, then f is not of bounded variation: otherwise, with u = Re f, v = Im f, 2πd = ∫(u dv − v du) = 2∫u dv, and ∫u dv = lim_{N→∞} Σ_{|n|<N}(1−|n|/N)·2πin·vhat(n)·uhat(−n) = 0, because uhat(−n) = conj(uhat(n)) and the spectra are disjoint.

**R3 (what the method gives).** The functions of the Main Theorem and of Theorem S are continuous. The proof gives no explicit modulus of continuity, for the reason (1), and no Hölder class, for the reasons (1) and (2). (1) The constant c of Lemma 2.3 and the number N_* are obtained by a compactness argument, so the proof gives no bound for the numbers N^{(i)}. (2) In stage i the number of fast variables grows and N^{(i)} has components N_1^j for all j up to the number of old variables, while the change of the functions is only bounded by C·2^{l_i}·α_i with α_i = 2^{1−i}α_1;
a Hölder estimate would need N^{(i)} ≤ C^i. So even with explicit constants the present scheme would not give a Hölder class. Whether there are sign partners with different winding numbers in some class C^{0,α}, α > 0, remains open here.
