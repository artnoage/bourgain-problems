*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. Part C: Sections 5.4, 5.8, 5.9, 7, 8 and 9. It read version 1 of `NOTE-SIGN-PARTNERS.md` (sha256 c21b3fa010bd3cf0b7fe200a3c62ad7e2fec91288c6524b275e02fc88c82e34f); line and section numbers refer to that version, whose numbering is the same. The findings are carried out in the public version. The original of this report has the sha256 dd655730df151b08c0a5c2e0cd5ff4612d372dbc1a942786c668d4a6d7a37b8e; internal file names were removed.*

# Audit C of the note on sign partners: descent, exact flux, limit, credits (Sections 5.4, 5.8, 5.9, 7, 8, 9)

**Object.** Version 1 of the note, 71807 bytes, sha256 `c21b3fa010bd3cf0b7fe200a3c62ad7e2fec91288c6524b275e02fc88c82e34f` (checked). Date of the audit: 30 December 2026.

The text was written by an AI system; nobody outside the author's own team has checked it. This report was also written by an AI system. It does not replace a human referee.

## 1. Result

**My part as a whole: VALID WITH MINOR FIXES.**

* I found no mathematical error, no gap and no circle in the order of the choices. The 13 findings in Section 3 and the two additions in Section 12 concern wording, missing references and credit. None of them changes a statement, a constant or the order of the choices.
* The Main Theorem follows from my part if Sections 1–4, 5.5–5.7 and 6 are correct. Those sections belong to the other referees. I also re-derived them by hand and found no error, but I give no verdict on them.
* The step that I find most critical is the lower bound in 5.8 (3) with a constant that does not depend on N_1. I give a second, different proof of it (Section 6). It confirms the text.
* I found no answer to the question of Bourgain and Kozma by others (search up to 30 December 2026, Section 9).

## 2. Verdicts

| Item | Verdict |
|---|---|
| 5.4: order of the choices, (5.1), rules for "negligible" | VALID WITH MINOR FIXES (A2 in Section 12) |
| 5.8 (1): (5.13), definition of S^D | VALID |
| 5.8 (2): errors are O(N_1^{−A}) | VALID (F10 only adds a reason) |
| 5.8 (3): (5.14), correction with a constant independent of N_1 | VALID |
| 5.9: exact flux | VALID |
| New state, (S1)–(S6), m ≥ 1 | VALID |
| The case m = 0 in 5.8 and 5.9 | VALID WITH MINOR FIXES (F1) |
| Proposition 5.3 (a), (b), (c) | VALID |
| Summary of the choices | VALID WITH MINOR FIXES (F9) |
| Proposition 5.3 as a whole (given 5.5–5.7) | VALID |
| Section 7: choice of R_i, l_i, R_0, p | VALID WITH MINOR FIXES (F2) |
| Section 7: q and h satisfy (RR) | VALID |
| Main Theorem (given Proposition 5.3, Lemma 6.1, Theorem 1 and its Addendum) | VALID |
| Section 8 | VALID WITH MINOR FIXES (F3, F4, F5) |
| Section 9 | VALID WITH MINOR FIXES (F5–F8, and A1 in Section 12) |
| **Part as a whole** | **VALID WITH MINOR FIXES** |

## 3. Findings

Seriousness: **[1]** the mathematics is affected (there is no such finding); **[2]** the sentence is false or not supported as it stands, and the repair is immediate; **[3]** clarity or credit.

**F1 [3]. 5.8 and 5.9, the case m = 0.** Definition 5.2 allows m = 0. Then N, (5.13) and the distinction "M ≤ N_1 or M > N_1" in (S5) have no content, and the text does not say what happens. Everything is true and trivial. The case never occurs in Section 7, because the first state has m = 10. Add:
> If m = 0, then Φ = id, Q^↓ = Q^C, H^↓ = H^C and S^D = S^C. In (2) and (3) there is nothing to correct (w = w' = 0), and (S5) follows for all M = 3^{e'}, e' ≥ e_+, directly from (5.1). This case does not occur in Section 7.

**F2 [2]. Section 7, first paragraph.** "We fix R_0 such that the last sum is ≤ 10^{−4}." The last sum is Σ_i (R_0+4+2log_2(i+1))(i+1)^{−2}, and it is larger than 1. The factor 2^{−R_0−2} in front of it is meant. Replace by:
> We fix R_0 such that the right-hand side, including the factor 2^{−R_0−2}, is ≤ 10^{−4}.

**F3 [2]. Section 8, "Consistency with known obstructions", first sentence.** "The winding numbers agree if f−g has bounded variation" has no reference. It is Theorem A of the project's paper *Signs of Fourier coefficients and the winding number: two rigidity theorems* (29 December 2026, file `papers/p206-signs-winding-number-rigidity.tex` of the project's repository), with c = 1 and s = 0. The sentence can also be read as if both conditions were needed together. See the text under F4.

**F4 [2]. The same paragraph, last sentence.** Two statements about the construction are not proved where they stand. (i) "the limit functions are not of bounded variation off the kink": the only argument is the remark at the end of Section 1. It is marked "not used" and treats only h. (ii) "the signs of the coefficients of stage i are g_{e_i}(n) for large n" is true for the frequencies (n,0), which are the ones that matter for q_i and h_i. For some k ≠ 0 the pattern is π^0, π^1 or π^2. And nothing is said about the signs of the limit. Both statements are true. Replace the paragraph by:
> Each of the following two conditions alone implies wind f = wind g for sign partners: f−g has bounded variation ([P], Theorem A); the signs are periodic off a finite set ([E], Theorem 1). Neither holds here. If h had bounded variation, then 0 = ∫q dh = ∫_C q dh = π/8 (remark at the end of Section 1). If q had bounded variation, then in the same way 0 = ∫h dq = ∫_C h dq = −π/8. On C both functions are smooth, so the unbounded variation is off the kink. For L_J^{(i)} < |n| < N_1^{(i)} − L^{(i)} the sign S(n,0) of state i+1 is g_{e_{i+1}}(n), and the later stages do not change it there. (We take L_1^{(i)} ≥ 3^{e_{i+1}} and L_1^{(i+1)} ≥ N_1^{(i)}.) So the limit sign contains, for every i, long blocks in which it has the period 3^{e_{i+1}} and runs of −1 of length 2⌊3^{e_{i+1}}/8⌋+1. As e_i → ∞, it is not periodic off a finite set.

**F5 [3]. Sections 8 and 9: references to an internal document.** Three phrases in these sections refer to a document that a reader does not have. Form (b) is already written out in the same line, so the bracket can be deleted. The finite form must be stated in full or dropped. In the same item, "any modulus of continuity" should be "any explicit modulus of continuity". In Section 9 write: "The reformulation … was suggested together with the question (it is not my own idea)."

**F6 [2]. Section 9, credit to [TZ].** I checked every item in arXiv:2612.23661v1. All statements on Section 2 are correct: subsections 2.1 and 2.4, six copies, f_l − g_l independent of l, formula (2.16), the pairs (0,H), the rotation in the last free interval. Three small points:
* "one of the copies carries the winding" is not in Section 2. It is at the beginning of Section 3 (p. 7: "Take (1,v) in five pairs and in the sixth pair up to zero. Continue the sixth pair with (−v,−1) …"). The reading list says "Sections 1, 2, 4, 5". Add "and the beginning of Section 3".
* Theorem 1.1 is quoted without its range. It holds for 1/3 ≤ α < 1/2 and β = 1−2α.
* "is due to Tao–Zou" is a statement about priority that three papers cannot support. "is taken from Tao–Zou" is safe.

**F7 [3]. Section 9, credit to [BK].** The credit "the general idea of an iteration with infinitely many scales" is too small. The whole architecture is already in [BK], Section 1.1 (p. 2–3 of arXiv:math/0612192v1): "We start with functions which take values outside T … At each stage the polynomials are extended so as to continue satisfying |f̂(n)| = |ĝ(n)| and preserve their winding number while getting closer and closer to T." Here, too, the Fourier condition holds exactly at every stage and the pointwise condition is reached only in the limit. Add:
> As in [BK], the Fourier condition holds exactly at every stage, and the pointwise condition is reached only in the limit. ([BK] say that their scheme was inspired by de Leeuw, Kahane and Katznelson.)

**F8 [3]. Section 9, standard tools and novelty.** Two pointers would be fair.
* To change the mean of a product by adding oscillating terms ρA and ρB (Section 3, "Use") is the basic device of convex integration. See T. Buckmaster, V. Vicol, *Convex integration and phenomenologies in turbulence*, arXiv:1901.09023v2, p. 20, (4.3)–(4.4).
* Lower bounds by folding onto the N points of a fibre, with invertible Vandermonde minors, are in G. Kozma, S. Nitzan, *Combining Riesz bases*, arXiv:1210.6383v2, Section 3, Lemma 2 (pp. 5–9). This is close in spirit to Lemmas 2.1 and 2.2. It does not contain Lemma 2.3.

The last item of Section 9 ("I have not found the following in the literature I read ([BK], [TZ], [E])") is honest, but it rests on three papers. It must not be shortened to "new".

**F9 [3]. 5.4 and "Summary of the choices".** The order is right, but the list is not complete. Missing design objects: ϑ_1, ϑ_2, ϑ_3, λ = √δ_1, λ' = √ε_2 α, n_𝒰, 1_τ, η, η_1. Missing requirements: the bound that φ_0 must satisfy and the lower bounds for N_1. (L_1 > L_0 is not written down either; it is natural, but the proof does not need it.) Add at the end:
> Design, too: ϑ_1, ϑ_2, ϑ_3, λ, λ', η', n_𝒰, 1_τ, η, η_1, the constants c_0 of 5.6 (7) and 5.7 (6), and the bound ||φ_0||\_∞ ≤ α²/(48 n_c² C(P)² |K_n|), which is what (S4) needs. We take L_1 > L_0. N_1 = 3^f is chosen last, with f ≥ e_+, N_1 ≥ 16(L+1), N_1 ≥ N_\* (Lemma 2.3 for θ_D, P, R^−_{e_+}, R^0_{e_+}, L), and so large that the corrections in 5.8 (3) and the errors in (a) and (c) are small enough.

**F10 [3]. 5.8 (2).** Several (n,k) can go to the same n'. This does no harm, because the estimate is made for each frequency of Q^C separately. Add:
> By the triangle inequality the H^s-norm of P_{S^D=−1}Q^↓ is at most the sum of (1+|n'|+|k_n|)^s |Q̂^C(n,k,k_n)| over |(n,k)| ≥ N_1/4−L.

**F11 [3]. 5.1, Proposition 5.3, Section 7.** The kink depends on ι, and ι = 1/(400p) is fixed only at the end of Section 7. The argument needs that R_\*, C_2 and C_\* do not depend on ι. This is true (they come from q_1, n_1, M_1 and from C(3^7)), and "absolute" says it, but the reader should be told: "The constants R_\* and C_2 do not depend on ι or on the kink."

**F12 [3]. Notation.** Many letters have several meanings: n_1 (number of labels in 4.2; a frequency in 5.8), M, q (function; prime), f (function; exponent in N_1 = 3^f; gadget function), b, K (group; number of sheets), C, J, A, B, φ, m, H (function; H^s). In 5.8 this really disturbs. Write, for example, n' = ñ + N·k̃ for the second representation and N_1 = 3^r.

**F13 [3]. Status line.** It should say: "Written by an AI system. Nobody outside the author's own team has checked it."

## 4. Search for hidden global failures

| Possible failure | What I found |
|---|---|
| The conditions on a state contradict each other | No. (S1) and (S3) force ∫x ∂_t y = −∫Q_K dH_K = −π/8 and ∫x ∂_{a_j} y = 0. With \|x\|, \|y\| ≤ α this only means that derivatives are at least of size 1/α, and no condition bounds a derivative. The first state satisfies all conditions. |
| An object depends on a constant chosen later | No (Section 7). |
| A set is not closed | All are closed: F_G is compact, because {ϱ ≥ 3ε_2} is closed and contained in Ω, and U_G is open and closed in Ω. There are finitely many G. O_+ and E_+ are preimages of closed sets. F^♯, F^(i) and the zero sets of θ, θ_C, θ_D are closed. |
| A function is not smooth where it is used | cG and ϑ(ϱ)G are smooth because c and ϱ vanish on {\|\|ξ_i\|\| ≤ ε for some i}, a neighbourhood of the complement of Ω. For φ see 5.9 below. |
| A frequency has two signs | No. S^D is single-valued by (5.13). The exception at (0,0) for π^2 is built into S_+: B_ν may use it, A_ν may not. |
| A bound is lost by a factor that grows with the stage | The only growing factor is 2^{l_i} ≤ 2^{R_0+4}(i+1)², against α_i = 2^{1−i}α_1. The quantities n_c, C(P), \|K_n\|, C_K grow without control, but each enters only a smallness condition that is met later in the same stage. |

## 5. Line-by-line check of my part

**5.4.** By (S5), |{t : (t,a) ∈ F}| ≤ |O| + 5·10^{−4} ≤ 10^{−3} for every a. Lemma 2.5 (i) with δ = 10^{−4} gives (5.1) for all large M, for F and for On(u) with one e_+. The number r_0 is chosen after e_+, so Lemma 2.5 (ii) is needed for finitely many M only. The zero set F^{♯[2r_0]} is closed and K-invariant, so θ exists. Only finitely many smallness conditions are used in one stage, so the definition of "negligible" is harmless.

**5.8 (1).** For d ≠ 0, |d| ≤ N_1/4 and the largest j with d_j ≠ 0: (N_1/4)(N_1^{j−1}+…+N_1) ≤ N_1^j/2, which gives (5.13). Two representations with |n_i|, |k_i| ≤ L have |k_1−k_2| ≤ 2L ≤ N_1/4 and |N·(k_1−k_2)| ≤ 2L < N_1/2, so they are equal. S^D is even because −n' has the representation (−n,−k).

**5.8 (2).** Which frequencies of Q^C can land on a forbidden frequency? Let S^C(n,k,k_n) = 1 and S^D(n',k_n) = −1. If |(n,k)| ≤ L, then S^D = S^C, a contradiction. So |(n,k)| > L, hence g_{e_+}(n) = 1 by (5.12), and g_{e_+}(n') = 1 since P | N_j. Then S^D(n',k_n) = −1 is possible only if n' = n_1+N·k_1 with |n_1|, |k_1| ≤ L. The two representations are different, so (5.13) gives |n| ≥ N_1/2−L or |k| ≥ N_1/4−L. The coefficients of a fixed smooth function there are smaller than any power of N_1, and |n'| ≤ (1+mN_1^m)|(n,k)| costs only a power. The case of H^↓ is the same with the signs exchanged.

**5.8 (3).**
* On F_G we have ϱ_S ≥ ϱ ≥ 3ε_2 > 0, so t ∈ On(u). This gives (5.14) for all M = 3^{e'}, e' ≥ e_+. The number r_1 is chosen for the single modulus P.
* If S^D(n',k_n) = −1, then either n' ∈ N·k + [−L,L], so dist(n',N_1Z) ≤ L, or g_{e_+}(n') = −1, so n' mod P ∉ R^−. The case S^D = 1 is the same with R^0. Lemma 2.3 needs |R| ≥ 2ν, and 2·1.7·10^{−3}P < P/5 ≤ |R|.
* The constant c_0 depends on θ_D, P, R, L, but not on N_1 (second proof in Section 6). Lemma 2.4 gives ||w||_{H^s} ≤ C c_0^{−s−1}(1+O(N_1^{ms}))^s · O(N_1^{−A'}) with A' free. So the growth of the norms of θ_D(t,Nt,a_n) does no harm, and the correction tends to 0.
* The correction removes the forbidden part exactly, since P_𝒱(θw) = P_𝒱Q^↓. It vanishes on Φ^{−1}((F^C)^[r_1]).

**5.9.**
* φ is smooth: where avg_n(μ∘Φ) > 0 it is a quotient of smooth functions. Where avg_n(μ∘Φ)(z) = 0, all points z+κ lie in Φ^{−1}(F^(3)), hence in the interior of Φ^{−1}(F^(4)), where x^D = y^D = 0. So φ_0 = 0 near z.
* |φ| ≤ |K_n| ||φ_0||_∞, avg_nφ = −φ_0, and φ = 0 on Φ^{−1}(F^(2)).
* ∫φ = −∫x^Dy^D = −∫Q^DH^D + ∫Q_f^DH_f^D. The first integral is 0 because the spectra are exactly disjoint. The mixed terms vanish because x^D and y^D vanish on Φ^{−1}(F^C). Q_f^DH_f^D is 0 for t ∉ F_0 and equals Q_KH_K for t ∈ F_0, because U_G ⊂ 𝒰 does not meet {t ∈ F_0}. So the second integral is 0 by (5.0). This is an identity, not an estimate.
* Lemma 3.4 applies: F^(i) ⊂ int F^(i+1), ν_P(F^(3)) ≤ 1.7·10^{−3}P ≤ 2s, and Φ(t+1/P,a_n) = Φ(t,a_n)+(1/P,0,0) since P | N_j. Its constants n_c and C(P) do not depend on Φ, so they are known before N_1.

**The new state.**

| | Check |
|---|---|
| (S1) | k_{b_+} = 0: spectra of Q^D, H^D. Exactly one k_{b_+^ν} ≠ 0: Lemma 3.4, with S_+(0,0) = −1 for π^2; A_ν has no coefficient at (0,0). Other k_{b_+} do not occur, since ρ has no frequency 0. |
| (S2) | One pattern for each k: g_{e_+} if k_{b_+} = 0 (5.8 (1)); π^0, π^1 or π^2 if exactly one k_{b_+^ν} ≠ 0; g_{e_+} otherwise. All with the same L_0^+ = L(1+N_1+…+N_m). |
| (S3) | F_0 ⊂ O_+ since F_0×T^m ⊂ F. F_+ = (O_+×T^{m_+}) ∪ E_+. x_+ = y_+ = 0 on the neighbourhood Φ^{−1}(F^(1)) of F_+. |
| (S4) | α/8 + small ≤ α/4 for x^D, y^D, and √3 n_c C(P) \|\|φ\|\|^{1/2} ≤ α/4 by the bound in F9. |
| (S5) | K_+ moves only active variables; u and t are not moved. So (t,a_+) ∈ F_+^♯ implies (t,Nt) ∈ F or t ∈ On(u), and E_+^♯ ⊂ {t ∈ On(u)}. For M ≤ N_1 the point Nt is constant on M-fibres and ν_M ≤ 1.7·10^{−3}M. For M > N_1 an M-fibre is a disjoint union of N_1-fibres. So the bound ≤ M/400 holds for all M = 3^{e'}, e' ≥ e_+. |
| (S6) | The average over the translations of all b_+^ν gives x^Dy^D+φ. The average over K_n then gives φ_0−φ_0 = 0. K_+ is the product of the two groups. |

Passive and active variables are used consistently: a^Q, a^H, u, w become passive, and only b^ν, v_G, b^G, b_+^ν are averaged.

**Proposition 5.3 (a), (b), (c).** (a) The part of Q^C with k_n = 0 is Q^A, and ρ has mean 0. (b) At most one 𝒲_G contains a point, so the change is at most 2C_1·2^{l+2}α + α/2 + α + small ≤ (8C_1+3)2^lα. C_1 = 3^{n_1+1} is absolute, so C_2 is absolute. (c) For closed F and N_1 → ∞, limsup |{t : (t,Nt) ∈ F}| ≤ |F| ≤ |O|+|E|. U_G does not depend on v_G, so Fubini in v_G gives |E_+| ≤ l2^{−l}. The two different bounds for E (measure ≤ l2^{−l} in all variables, and t-sections ≤ 5·10^{−4}) are used in the right places. This is important: the sum of the |O_i| needs the first one.

**Section 7.**
* ⌈x⌉ ≤ x+1 gives 2^{l_i} ≤ 2^{R_0+4}(i+1)². With F2 the sums are right, and |O_i| ≤ 1/(200p)+2·10^{−4} ≤ 5·10^{−4} for all i. Also δ_i ≤ α_i and R_i ≥ R_*, so Proposition 5.3 applies at every stage.
* (7.1) is correct. Summation gives |q−q_2|, |h−h_2| ≤ C_3α_1 with C_3 = 11·2^{R_0+5}C_2 + 3/2. This depends only on C_2 and R_0, so p can be chosen after C_3. It is no contradiction that Lemma 6.1 "needs p first": state 1 is built after p is fixed, and C_* does not depend on p.
* The k-th coefficient of q_i is the coefficient of Q_i at (k,0), so q̂_i(k)ĥ_i(k) = 0. This passes to the limit for each k.
* On F_0, Q_i = Q_K and H_i = H_K for all i and all a. So the kink is not changed at all, and (2), (4) and (3) on F_0∖C hold in the limit.
* Off F_0: |q|, |h| ≤ (C_3+2)α_1 ≤ ½. Q_iH_i is 0 on F_i and is xy off F_i, so |Q_iH_i| ≤ α_i². The sup norms of Q_i, H_i are bounded uniformly by (b). So |q_{i+1}h_{i+1}| ≤ α_i²+Cδ_i → 0.
* Reduction: wind(e(jx)f_1(dx)) = j+d·wind f_1, also for d < 0. With 4K sheets the exceptional n lie in j+4KdZ ⊂ j+KZ. Correct.

## 6. Second derivation of the critical step (5.8 (3))

**Claim.** Let R ⊂ Z/P be a progression, 2ν ≤ |R|, L ≥ 0, δ_0 ∈ (0,1]. There are N_\* = N_\*(P,R,ν,L) and c = c(P,R,ν,L) > 0 such that for P | N_1, N_1 ≥ N_\*: if θ ≥ 0 on Z/N_1 has at most ν points with θ < δ_0 in each P-fibre {i+jN_1/P}, and v̂(s) = 0 for all s with s mod P ∈ R and |s|_{N_1} > L, then avg θ|v|² ≥ c δ_0 avg|v|².

This gives 5.8 (3). For continuous θ_D with ν_P(θ_D) ≤ ν there is δ_0 > 0 such that every P-fibre has at most ν points with θ_D < δ_0 (compactness). On a coset t_0+Z/N_1 the point Nt is constant. Restrict to these cosets and integrate.

*Proof.* Let N_1 > 2L and i_j = i+jN_1/P. Put z(i) = P^{−1}Σ_j v(i_j)V_j ∈ C^R. Its component r is Σ v̂(s)e(si/N_1) over |s| ≤ L, s ≡ r mod P. So z(i) = ζ(i/N_1) with ζ in the space 𝒯 of all ζ : T → C^R whose component r is a trigonometric polynomial with frequencies s ≡ r mod P, |s| ≤ L. The space 𝒯 has finite dimension and does not depend on N_1.

(1) *A constant on 𝒯.* Let m(ζ) be the distance of ζ ∈ C^R from the union of the spaces W(A), |A| ≤ ν, and let κ be the minimum of ∫_T m(ζ(τ))²dτ over ζ ∈ 𝒯 with ∫|ζ|² = 1. Then κ > 0. Otherwise T is the union of the finitely many closed sets {τ : ζ(τ) ∈ W(A)} for some such ζ. One of them has interior points, so ζ(τ) ∈ W(A_1) for all τ, because trigonometric polynomials that vanish on an open set are 0. From ζ(τ+g/P) = diag(e(rg/P))ζ(τ) we get ζ(τ) ∈ W(A_1+g) for all g. Lemma 2.1 (ii), with |R| ≥ 2ν, gives ζ(τ) ∈ W(∅) = 0, a contradiction.

(2) *From T to Z/N_1.* The functions m(ζ(τ))² and |ζ(τ)|² with ζ in the unit sphere of 𝒯 are equicontinuous. So for N_1 ≥ N_*: avg_i m(z(i))² ≥ (κ/2) avg_i|z(i)|².

(3) *Upper bound for m.* Let A_i = {j : θ(i_j) < δ_0} and T_0 = avg_i P^{−1}Σ_{j∉A_i}|v(i_j)|². Then T_0 ≤ δ_0^{−1} avg θ|v|². By Cauchy–Schwarz, m(z(i))² ≤ |R|P^{−1}Σ_{j∉A_i}|v(i_j)|². With (2), avg|z|² ≤ 2|R|T_0/κ.

(4) *The values on A_i.* Let σ > 0 be the smallest singular value of all systems (V_j)\_{j∈A}, |A| ≤ ν (positive by Lemma 2.1 (i)). Since Σ_{j∈A_i}v(i_j)V_j = Pz(i) − Σ_{j∉A_i}v(i_j)V_j, the average of P^{−1}Σ_{j∈A_i}|v(i_j)|² is at most (2P/σ²)(avg|z|²+|R|T_0).

Together: avg|v|² ≤ (1+(2P|R|/σ²)(1+2/κ)) T_0, which is the claim. ∎

This proof uses compactness only on the finite-dimensional sphere of 𝒯, not in N_1, and N_* does not depend on θ. (A third, shorter proof for powers of 3 is in Section 12.) Some condition between |R| and ν is needed: for R = {0} and ν = 1 the claim is false (take θ = 0, v = 1 for 0 ≤ i < N_1/P and θ = 1, v = 0 elsewhere). In the text the margin is large: |R| ≥ P/5 and ν ≤ 1.7·10^{−3}P.

## 7. The order of the choices

```text
absolute    q_1 → ζ_1, n_1, M_1 → C_1 → R_* = max(8, 256C_1),  C_2 = 8C_1+3          C(3^7) → C_*
Section 7   R_* → R_0 → R_i, l_i ;   (C_2, R_0) → C_3 ;   (C_3, C_*) → p → ι, α_1, δ_i, state 1 → state 2 → …

One stage (given: a state, R, δ)
  l = R+2 → η, η_1, χ, χ', χ_0, φ
  F, On(u) → e_+, P, J → r_0 → θ
  l → ε_2 → δ_1  (δ_1 also after |K|)
  x, y, r_0, δ_1 → M_0 → 𝒩 → σ, x°, y° → D
  M_0, D → M → q → ε, ζ_0 → c, c', ϱ → cells, sheets → 𝒰, q_0, h_0 → A_ν, B_ν, x̂, ŷ, S_new
  → gadgets, X, X', Ψ, Γ_G, A_G, B_G, S_gad → F_G, 𝒲_G, F^C, 𝒲 → θ_C → r_1 → θ_D, F^(i), μ
  P, F^(i), K_n → n_c, C(P) → required bound for ||φ_0||
  ------------------------------- end of the design -------------------------------
  L_1 < … < L_J → L_P → L_G → L → c_0, N_* → N_1 → S^D, Q^D, H^D → φ_0 → φ → A_ν, B_ν of 5.9 → new state
```

There is no circle. In particular:
* L is fixed before N_1. The constants c_0 and N_* depend on L, not on N_1.
* n_c and C(P) depend on P and on the sets F^(i) in T×T^m×T^{m_n}. These sets are design, and Lemma 3.4 is uniform in Φ. So the bound that φ_0 must satisfy is known before L_1 is chosen.
* φ_0, φ and the A_ν, B_ν of 5.9 depend on N_1, but nothing that is chosen in this stage depends on them.
* The design uses x, y and never x^A, y^A. I checked this in the definitions of Q^{B*}, x̂, ŷ, Γ_G, A_G and B_G.

I also entered all objects of one stage and of Section 7 with their dependencies into a small program (test T4: 74 objects and 294 arrows for one stage). It finds no circle.

## 8. Consistency with known theorems

* **Eriksson [E], Theorem 1** (signs periodic off a finite set). Respected automatically; see the text in F4. It is e_+ > e at each stage that makes the period grow.
* **Bounded variation; formula (A) of the project's paper.** For sign partners the right side of (A) is 0, so (A) must fail for a pair with different winding numbers, and g−cf(·+s) must have unbounded variation for all c, s. Direct check for f−g = 2q(4x) and for f+g, whose average over quarter translations is 2ih(4x): neither q nor h has bounded variation, by the two integrals in F4. In the construction this is visible at every stage through the identity ∫x ∂_t y = −π/8: the active part becomes small, but it always carries the full flux of the kink.
* **Theorem B and the Corollary of the project's paper** (2-periodic signs at both ends; Σ n²|f̂(n)|² = ∞ over each sign class). Respected for the same two reasons.
* **Tao–Zou, Theorem 1.2 (i)** (equal winding numbers if 2α+β > 1) and the W^{1/3,3} result of Brezis. The text claims no Hölder or Sobolev regularity, so there is no conflict. The examples cannot be in these classes.

I know of no other obstruction that the construction would violate.

## 9. Sections 8 and 9: sources and search

I read the three sources at the places cited.

| Statement of the text | Source | Result |
|---|---|---|
| The question, "Introduction, after the Theorem" | [BK] arXiv:math/0612192v1, p. 2 | correct |
| Iteration in [BK], random signs | [BK] Section 1.1, p. 2–3 | correct, credit too short (F7) |
| [TZ] date, Theorem 1.1, Section 2 | arXiv:2612.23661v1 (title page: December 14, 2026) | correct up to F6 |
| [E] title, date, record, Theorems 1 and 2, quoted sentence, "not refereed" | AIRR ARR-2026-661T1SYYZ48Q8VYP v1, 7 pp. (the checksum of my copy equals the one in the record) | correct |
| "Settled …", "Not settled …" in Section 8 | – | correct and not overstated; F5 |

The quotation of the question in arXiv v1 has a slip ("at this is time"). The journal version has "at this time", as quoted in the project's paper with p. 639.

**Search for an answer by others (up to 30 December 2026).**
* arXiv: 15 queries, among them all math.CA papers with "Fourier" and "signs" since 1 November, all math.CA papers with "Fourier" since 20 December, and "winding" in math.CA, math.FA and math.AP since 1 December. Six more queries at the end of the audit (30 December, 14:20 UTC) gave nothing new.
* The complete list of AIRR (4881 records), Hexagon (21 works with "winding number"), Crossref, and one web search.
* Result: no paper that answers the sign question or claims to. The nearest ones are [TZ], [E], arXiv:2607.25862 (Frank, Ivanisvili) and arXiv:2607.23598 (Cieszyński). The last two are on the summation of Σ n|f̂(n)|².
* Zenodo, OpenAlex and the code search of GitHub refused my requests (access or rate limits), so these three were not searched.

## 10. Numerical tests (not a proof)

All programs and outputs are in `checks/sign-partners-audit-c`.

| Test | What was tested | Result |
|---|---|---|
| T1 | Lemma 2.3 as used in 5.8 (3): smallest eigenvalue for P = 27, N_1 = 27, …, 2187 | constant for large N_1 (about 4.5·10^{−2} for R^−; about 4·10^{−2} for R^0 with L = 0 and 3·10^{−3} with L = 6). It is 0 for \|R\| = 1, ν = 2, and also for N_1 = 27, L = 6, R^0 (N_1 too small). So a condition between \|R\| and ν and a condition N_1 ≥ N_* are needed. (On a coset t_0+Z/N_1 the point Nt is constant, so θ is a function of t only in this test. T2 tests θ_D(t,N_1t,a_n).) |
| T2 | Finite model of 5.8 and 5.9 with P = 27, m = 1, N_1 = 81, 243, 729, 2187 | errors 10^{−2}, 2·10^{−3}, 3·10^{−5}, 3·10^{−7} before the correction; number of iterations constant; after the correction the spectra are disjoint, ∫φ = 0, ΣA_νB_ν = φ and (S6) hold up to 10^{−15} |
| T3 | Theorem 1, Addendum (K = 4, 6, 8, 12, 20), reduction to several (a,b) and K | all identities up to 10^{−15}, winding numbers as claimed |
| T4 | dependency graph | no circle |
| T5 | (5.13) and uniqueness of representations in exact integers; sums of Section 7 | as claimed |
| T6 | Steps B and C over one cell: (5.7), frequency bands S_new, flux after the gadget, product on the frozen set | errors of size 10^{−15}, no frequency in a wrong band. When I remove an ingredient on purpose, the test fails, as it should. |
| T7 | First state for p = 101 | spectra disjoint; ∫x ∂_t y = −∫Q_K dH_K to all digits |

## 11. Limits of this audit

* I read the whole text four times and derived every step of my part myself. This is not a formal verification.
* My verdict on the Main Theorem depends on the sections of the other referees.
* I did not open the reports of the author's own readers before Sections 1–11 were finished and stored. Then I read them, see Section 12. I have not read the notes of the other three referees.
* The numerical tests are small finite models. They can show an error, but they cannot prove the statements.

## 12. Addendum: comparison with the author's internal reports

Sections 1–11 were finished first. After that I read the author's list of changes and the four reports of the author's own readers. Then I made these changes above: the pointers to this section, the verdict for 5.4, a more exact sentence on L_1 > L_0 in F9, the remark in brackets at T1, and small corrections of wording in Sections 2, 9, 10 and 11.

**Result of the comparison.** The internal reports contain no objection to my part. They found F2, F13 and parts of F6 and F9 independently, and the author has repaired these in the current draft. F1, F3, F4, F5, F7, F8, F10, F11, F12, the rest of F6 (the range in Theorem 1.1, "is due to") and the rest of F9 (the bound for φ_0, the list of the conditions on N_1) are not repaired there. Two correct small points in these reports were missed by me:

**A1 [3]. Section 9, credit to [TZ] (reader A; item 16 of the change list).** Real D together with DH = 0 is already in [TZ], Section 4.3 (proof of Proposition 2.2, p. 20): "Since D_j is supported on the left, H_j on the right and both vanish at zero, use the three antipodal copies of (2.16) on the left." I checked this in the source. So the condition qh = 0 for real q is not completely new in the step from averages to circle-valued maps. The new text of the author is right:
> In Section 4.3 of [TZ] (proof of Proposition 2.2) pairs (D,H) with real D are realized for which D and H are both not 0, but live on different sides of a point, so that DH = 0.

**A2 [3]. 5.4, sup-negligible functions (reader A; item 13 of the change list).** A rule is used in 5.7 (3), in (5.11) and at the end of 5.8, but it is not stated. Add:
> Sums of sup-negligible functions, and products of them with functions bounded uniformly in L_1,…,N_1, are sup-negligible.

**A third proof of the lower bound in 5.8 (3) for powers of 3 (reader A).** I checked it, and it is correct. Let P | N_0 | N_1.
1. Let v on Z/N_1 satisfy the hypothesis of the claim in Section 6. Its restriction to a coset of (N_1/N_0)Z satisfies the same hypothesis on Z/N_0, because s' ≡ s mod N_0 implies s' ≡ s mod P and |s'|\_{N_1} ≥ |s|_{N_0}. So the best constant for N_1 is at least the best constant for N_0.
2. So one N_0 with a positive constant is enough. Let N_0 > 2^{P+1}L. The parameters (t_0,a,a_n) and the unit vectors v form a compact set. So it is enough to show: if v satisfies the hypothesis and vanishes where θ ≠ 0, then v = 0. For such v the polynomial vector ζ satisfies ζ(i/N_0) ∈ W(J(i)) for all i, where J(i) is the set of zeros of θ in the fibre. One set J_1 occurs for more than 2L values of i. A trigonometric polynomial of degree ≤ L with more than 2L zeros is 0, so ζ(τ) ∈ W(J_1) for all τ. As in Section 6 this gives ζ = 0 and then v = 0.

In 5.8 all numbers P, N_1 are powers of 3, so every N_1 ≥ N_0 is a multiple of N_0. The step that I find most critical now has three proofs.
