*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version (version 1) of `NOTE-EVERY-PHASE-DIFFERENCE.md`, 25.1 to 25.5. No correction was necessary. The eight remarks of Section 2 are carried out in the published version. The programs are in `checks/phases-audit-a`. sha256 of the original report: 5281602b6fb88b1497638ec49d9a229b40594f8988de64d80cc6047bdd4d924c.*

# Audit A of "P413, extension: every phase difference for the cosine": 25.1 to 25.5

Written by an AI agent, 30 December 2026.

**Object.** The audited version of `NOTE-EVERY-PHASE-DIFFERENCE.md`, sha256 34b7dbd1…db8818 (checked), called the extension here. The main text is `NOTE.md`. My part: 25.1 (all statements, Corollary 7, Proposition 8, Remarks (1)–(5)), 25.2, 25.3 (Lemmas 25.1–25.3), Lemma 25.5, 25.5 (small N). Sections 25.6–25.9 are the subject of `AUDIT-PHASES-B.md`; I read them only to see whether the lemmas of my part are used with their hypotheses.

**Result.** I found no error and no gap. All lemmas, propositions and corollaries of my part are VALID. There are eight remarks on the presentation (Section 2); none of them is needed for the validity.

**How I worked.** Five complete readings, line by line, with the main text (version 2, sha256 cad68ed3…) and [P412] open beside the extension; own derivation of every formula; a second derivation of the step that I find most critical (Section 4); numerical attempts to break the statements (Section 5). I did not see any report on earlier drafts of the text.

---

## 1. Verdicts

| Item | Verdict | Remark |
|---|---|---|
| Theorem 6 (statement; Ω′, 𝔄, consistency with the examples) | VALID | as a statement; its proof is in 25.6–25.8, which are the subject of `AUDIT-PHASES-B.md` |
| Corollary 7 | VALID | given Theorem 6 |
| Proposition 8, first part (ac spectrum in every neighbourhood of f(k), every θ₁) | VALID | uses Section 3 of the unrefereed [P412]; I checked that section with the additional term |
| Proposition 8, last part (all ac spectrum is in the window) | VALID | given Theorem 6(a) |
| Remarks (1)–(5) of 25.1 | VALID | |
| 25.2: weights, (25.2)–(25.7) | VALID | |
| Lemma 25.1 (a), (b), (c) | VALID | |
| 25.3: (25.8)–(25.11) | VALID | |
| Lemma 25.2 | VALID | |
| Lemma 25.3 (i), (ii), (iii) | VALID | second derivation in Section 4 |
| Lemma 25.5 | VALID | |
| 25.5 (Proposition 25.4 for small N) | VALID | |
| **My part as a whole** | **VALID** | with the limits in Section 6 |

---

## 2. Findings

No finding affects the validity. The following points are cosmetic. "Seriousness: none" means: the text is correct as it stands.

1. **Proposition 8, statement.** The notion "non-trivial absolutely continuous spectrum in an interval" is not defined in the extension (it is defined in [P412] after Theorem 1). Seriousness: none. Suggested addition: "Non-trivial means, as in P412, that the spectral subspace of the interval contains a non-zero vector whose spectral measure is absolutely continuous. We do not claim that the spectrum in the window is purely absolutely continuous."
2. **Proposition 8, proof, "another constant".** One can name it. For real θ₁, z with |z−u| < 2ε₀ one has β/2 ≤ z−G_Q ≤ C₂ := u+4+2λ+max|f|+2. Then 2/C₂ ≤ M_θ(z) ≤ 4/β and N_θ(z) ≥ β/4. Seriousness: none.
3. **Lemma 25.5, choice of c₉.** The conditions on c₉ are scattered over the proof. Suggested addition: "We take c₉ ≤ min{1/(6C_T), 1/(8C₁₃), C₁₄/4096, 1/(4√C₁₄)} and c₉ ≤ 1/20. By (T5) ρ_\* ≤ c₉η_\*g_\* ≤ c₉², so |s(u)| ≤ 1 for |u| ≤ 3ρ_\*/2, and (T1), (T2) may be used there." Seriousness: none.
4. **Remark (3), numerical observation.** I reproduced it. The largest standard deviation for |E−14| ≥ 0.1 is 2.82. Between 0.078 and 0.1 there are eigenfunctions of intermediate size (E−14 = −0.0871, −0.0860, −0.0788 with standard deviations 3.3, 4.9, 7.1), and the extended ones occur only for E ≤ 14. This can be added; it agrees with the sign rule in Remark (5)(iii), because 14 < √2λ|sinπω| = 26.4. Seriousness: none.
5. **Remark (4), "of the much smaller width".** This needs μ < 1. The statement of Theorem 2.3 in BK (arXiv:1811.09692v2, pp. 3–4) says only μ > 0. Their proof gives an exponent < 1: Theorem 3.10 there has μ ∈ (0,1) in |E−U_j| ≥ λexp(−σ(Λ)^{bμ}), with log λ ≥ σ(Λ)^b (pp. 10–11; see also the end of the proof of Corollary 6.5, pp. 20–21). Suggested addition: "(in BK the proof gives an exponent μ < 1)". Seriousness: none.
6. **Remark (1), "Theorem 1 is contained".** Correct up to the value of λ₀. Suggested addition: "(with another λ₀)". Seriousness: none.
7. **Corollary 7.** λ₀(R+|k|,m,c₀,α) grows with |k|, so for a fixed λ the corollary is a statement about finitely many k. One sentence would help the reader. Seriousness: none.
8. **Remark (5)(iii).** "Not decided" is the right wording. My strip numerics (Section 5) favour the second heuristic argument: for f = 14δ₀, λ = 20 there are energies inside the window where the smallest Lyapunov exponent is about 0 for the strip |n₁−n₂| ≤ 1, but positive (about 0.001 to 0.05) for |n₁−n₂| ≤ 3 and ≤ 5. This is not a proof. The main text reports a similar observation in 12.3, item 2; Remark (5)(iii) could refer to it. Seriousness: none.

---

## 3. Account of the check

### (a) 25.2 and Lemma 25.1

*Weights.* Since 0 < 𝗐 ≤ 1, exactly one i ≥ 0 satisfies ½𝗐 < 2^{−i} ≤ 𝗐. If |E′−E| ≤ 𝗐(E)/4, then ¼𝗐(E′) ≤ (5/16)𝗐(E) < β^{−2} ≤ 𝗐(E) ≤ (4/3)𝗐(E′); so β(E) is admissible for E′.

*Where max(|E−f₀|,𝖺) ≥ λ^{−2+α} is used.* Only in β² ≤ 4/𝗐(E) ≤ 4λ^{2−α}. This gives the matrix elements λ^{−1}β ≤ 2λ^{−α/2} and (25.3). It then enters through (25.3): in Lemma 25.1(b), in the requirement that the matrix elements are ≤ 1 (λ ≥ 4^{1/α}), and in (T3), (T4) of 25.5. In (25.6) the weaker bound β² ≤ 4λ² is used.

*(25.4).* If |E−f₀| ≥ 2𝖺, then |Ṽ_t| ≥ β²(|E−f₀|−𝖺) ≥ ½β²𝗐 ≥ 1/8. If |E−f₀| < 2𝖺, then 𝗐 ≤ 2𝖺 and β²𝖺 ≥ ½β²𝗐 ≥ 1/8. Correct. The bound |Ṽ_t| ≤ C for |Im t| ≤ 1 holds because β²max(𝖺,|f₀−E|) ≤ max(4, 4max(2,m+E_max)).

*What Sections 5 and 6 need about the hopping.*

| Place | What is used |
|---|---|
| (5.1) | both operators have the same hopping |
| (5.2), (6.1) | symmetry, range 1, norm ≤ 4 |
| (5.4) | V(y)−E stands only on the diagonal of T, all other entries are constants; so the degree ≤ 2(2M+1)² is unchanged |
| Lemma 6.2 | the hopping does not depend on s and has norm ≤ 4, so A(s) = T(s)^⊤T(s) is holomorphic, bounded and Lipschitz |
| Lemma 6.3 | at most two outer neighbours with entries ≤ 1 in step (i); symmetry in "End" |

All this is true for Δ_β. The translation formula (5.3) is false for H̃ in general. The text does not claim it; Lemma 25.1(c) uses only translations along the diagonal, and they leave B and U invariant. Lemma 5.1, Proposition 5.2 and Lemmas 7.1, 7.4 are used only where B = 1 and U = 0, by (25.5).

*(25.5)–(25.7).* On Q_{M+1}(n) we have |y₁−y₂| ≥ 3M+1−2(M+1) = M−1 ≥ R+1. In (25.6) the factors are 2β² ≤ 8λ² and 2β ≤ 8λ². (25.7) is B ≥ 1. Correct.

*Lemma 25.1.*
(a) For a free site |n₁−n₂| > 3M, so n₁−n₂+j ≠ 0 for |j| ≤ M.
(b) λ^{α/2} ≥ 8e^{2√M} is the same as 8λ^{−α/2} ≤ δ_M². The k-th term of g is ≤ δ_M^{k−1}, the sum telescopes, and the remainder is (Δ_βṼ^{−1})^{M+1}δ_n with norm ≤ δ_M^{M+1}. The estimate of the exceptional set uses |{t : |a cos(2πt+b)+w| < δ}| ≤ C(δ/|a|)^{1/2}, uniformly in w; so it holds for all E ∈ 𝔈, also at |E−f₀| = λ^{−2+α}, and for all 𝖺, also 𝖺 = 0.
(c) There is one function J_d for each |d| ≤ 3M, and (6M+1)·4(2M+1)² ≤ M⁶.

*(Φ′) instead of (Φ).* The places of the main text where the condition with j = 0 was used are: Lemma 7.1 and Lemma 7.4(ii) (now only free sites, where j = 0 does not occur), Lemma 7.2 (replaced by Lemma 25.1(b)), 9.1 with (9.4) (replaced by 25.3), and Section 10, Step 2, item 2 of (D1), which uses 9.1 and (9.4) for free sites (replaced in 25.7 by a regular phase near t_\*). Lemma 7.4(i) and Sections 11 and 24 do not use it. I found no other place.

### (b) 25.3

*(25.8)* follows from 2t_\*+φ+pω ≡ ½ alone. *(25.9):* x_a(±s) ∈ DC_ω(κ) with κ = ϱ(1+|2a−p|)^{−τ}; (3.7) gives κ^{−2} = ϱ^{−2}(1+|2a−p|)^{2.02}. The function 𝖱ψ^{[−s]}\_{p−c} is centred at c, with the same factor because |2(p−c)−p| = |2c−p|. Completeness (Lemma 3.2) needs only that x_a(s) ∈ 𝒟.

*(25.11).* x_a(s)+x_b(s′) contains η only in the combination (a+b−p)ω−η with a+b−p ≠ 0. So the bound is the same for η = 0, for very small η, and for moderate η: values of η close to jω, j ≠ 0, are excluded by (Φ′) with the same constant. The exponent is 1.01·2.5 = 2.525 < 2.6. The condition a+b ≠ p cannot be dropped.

*Lemma 25.2.* If Z_j ≠ ∅, j ≠ 0, then 1+|j| ≥ D = (c₀/4r)^{1/τ}, and two such j differ by at least D. So Σ(1+|j|)^{−τ} ≤ 2ζ(1.01)D^{−τ} ≤ Cr/c₀. c₅ depends only on c₀. Correct, also for η = 0.

*Lemma 25.3.* s₂ exists by Lemma 25.2 and is c₅k^{−3}-regular. The weighted row sums of 𝖵 are ≤ Ck^{−3}(k^{0.2}+k^{−3.6}(1+log k)) ≤ Ck^{−2.8}, against gaps ≥ c₆k^{−2.6} inside 𝖡, where b+b′ > p. So the eigenvalue in the disc is simple, P_a(s) is holomorphic, and ‖P_a(s)−P_a^{(0)}‖ ≤ Ck^{−0.2} for the projection P_a^{(0)} onto ψ_a^{(2)}.
(i) The cut at 0.22L₀ gives e^{−0.011L₀} against e^{−L₀/100}; enough if L₀ ≥ C log k.
(ii) 1/160−1/500 = 0.00425 > 1/300. The label b₁ = a follows from (25.11) for the pair (s,s₂), which are regular with different ϱ; (25.11) allows this.
(iii) The function 𝖾_a(s)−𝖾_a(−s) is odd, so its remainder is Ck⁶|s|³. With s ~ c′k^{−12} the main term cs^{3/2} dominates Ck⁶s² by the choice of c′, and |g_a| ≥ ck^{−18} ≥ k^{−20}.
The order of the choices is c₅, c₆, c′, C₁₇; all depend only on c₀.

### (c) Lemma 25.5 against 9.4, 9.6, 9.7

| Step of the main text | Property used |
|---|---|
| X(s), B(s)−B(0) small; (9.10) | (T1), (T2) |
| ∣B(0)∣ ≥ η₀ on 𝖥₂ | (T3) |
| D(s) = u(s)diag(g_a), g_min ≤ ∣g_a∣ ≤ 2π | (T2) |
| ℛ(ū) = ℛ(u)\* | T symmetric, real for real s |
| (a), (b), (9.11)–(9.13) | (T5) |
| reference point 9.5 | (T4) |
| (9.14)–(9.17): Schur complement, Cauchy, Haynsworth | T real symmetric for real u; dim 𝖥₁ = 𝗋 |
| 9.7, number of eigenvalue branches | dim 𝖥_f+𝗋 ≤ e^{K/10} in (T5) |

Nothing else is used. In detail:
- *Defect 2𝗋.* On each side of 0 the index of T̂ changes monotonically, so the count on (0,u_\*] and on [−u_\*,0) has defect 𝗋 each; g(0) ≠ 0. My tests show that the defect 2𝗋 occurs, so it cannot be replaced by 𝗋.
- *Common zeros.* (8.1) counts the zeros of f and of g separately, and Lemma 8.1 chooses zeros of f by Hall's theorem. Common zeros do no harm.
- *Multiplicities.* All eigenvalue branches of ς𝖬 have positive derivative, so the order of a zero of g is dim ker 𝖬. A zero of f is counted at least once for each branch that changes its sign.
- *Case |E| < e^{−K}.* u_m = e^{−K/4} ≤ c₉²ρ_\*² ≤ ρ_\*/64 and u_mg_\* ≥ e^{−3K/8} ≥ 8e^{−K} by (T5). Lemma 8.2 applies in the annulus, and |u| < u_m is put into the exceptional set.
- *Measure.* (2𝗋+2)ρ_\*e^{−K}+4dim 𝖥_f·e^{−K}, or C₀ρ_\*e^{−K}+2e^{−K/4}; both are ≤ ½e^{−K/6}.

### (d) 25.5

*(25.17)* holds for every f with |f| ≤ mλ and every E, because the bound for the arcs does not depend on w_j: on a line n₁−n₂ = j the set {|a_j sinπy+w_j| < k^{−3.5}} consists of at most two arcs of length ≤ Ck^{−1.75}, and this is smaller than ‖iω‖ ≥ c₀(4k)^{−1.01} for 0 < |i| ≤ 4k. So there are at most two points on each line. On the diagonal (25.4) gives |a₀| ≥ 1/8 or no bad point at all. For |j| > R one has w_j = −E with |E| ≤ e^{−2m₀}, so |Ṽ| ≥ k^{−3.5} unless n₁+n₂ = p.

*(T2).* The potential of h₁(0) separates the points of I₊ by 8‖(n−n′)ω‖·‖(n+n′−p)ω−η‖ ≥ ck^{−2.02}. The blocks I₊×I₋ and I₋×I₊ have distance > 1, and there B = 1 and U = 0. ℛ_f = 0 is exact, by (25.8) and (3.11). |g_a| ≥ 4πc₀(1+2k)^{−1.01}−Cλ^{−1/2} ≥ k^{−2}.
*(T3).* The linear conditions number at most 4R+2+K₀+1, and u = 0 follows from ‖u‖ ≤ (2k^{−1/2}+Ckλ^{−1/2})‖u‖.
*(T4).* (2k+1)²·Ck^{−12.45} < k^{−10}/100.
The final exponent is CK⁴ = CN^{0.0012} ≤ N^{0.03}. λ₂ depends on α because powers of k are compared with λ^{α/100}; C does not depend on α.

### (e) Corollary 7 and Proposition 8

*Corollary 7.* With n₂′ = n₂+k: θ₂+n₂ω = θ₁+½+η+n₂′ω, and the interaction is f_k(j) = f(j+k) with support in |j| ≤ R+|k| and f_k(0) = f(k). The new phase difference ½+η does not depend on ω, so "a.e. ω" keeps its meaning. λ₀ depends on |k| only through the range R+|k|. A translation of ℤ² changes only constants in the bounds.

*Proposition 8, signs.* ψ(n,m) = (−1)^mA(n,m) gives the hopping signs +,+,−,− and λcos2π(θ₁+½+mω) = −a(θ₁+mω). The map (−1)^{n+m} turns −H into the operator with −a, −f; so (ii) for f is (i) for −f. Finite support gives f(k) > 4+2λ in case (i).

*Does the proof of Theorem 11 in P412 allow the additional interaction?* Yes. In P412 the potential is a(θ_n)−a(θ_m)+w(θ_m); in the audited version of the extension w = 0, and the only new term is W = f(n−m)1_{n≠m} (a second potential "b" does not occur; in P412 it would be b = −a+w). I went through Section 3 of P412 with W inserted:
- (3.2): W commutes with the projection onto the diagonal and vanishes there, so both equations are unchanged, with W inside G_Q.
- Lemma 12: u−G_Q ≥ β = u−(4+2λ)−max_{j≠0}f(j) > 0. W commutes with e^{κφ}, so the Combes–Thomas estimate is unchanged. N ≥ β/4 uses only the lower bound for z−G_Q. G_Q stays symmetric, real for real θ, holomorphic with period 1, and covariant under (n,m) ↦ (n+1,m+1), because W depends only on n−m.
- Lemma 13 uses Lemma 12 and (3.2). Lemma 14 uses the decay, the symmetry and the covariance of N. The normal form uses p₀ ≥ β/4 and ω ∈ DC(c₀).
- Eliasson's theorem (Theorem 15 there) is quoted correctly. I compared it with four sources: Avila–Krikorian, Theorem 2.7 (arXiv:math/0306382v3, 26 April 2007, pp. 10–11); Avila–Jitomirskaya, Theorem A.1 (arXiv:0805.1761v1, 12 May 2008, p. 28); Puig, Theorem 11 (arXiv:math/0503356v1, 17 March 2005, p. 14); You–Zhou, Theorem 1.4 (arXiv:1202.2911v2, 16 February 2012, pp. 7–8). The smallness condition depends on the Diophantine constants of ω, not on those of the rotation number.
- Lemmas 16–18 and the wave packets do not see W.

*Every θ₁?* Yes. The Bloch functions d_φ(θ) are defined on the whole circle and have no real zero (Lemma 18(ii) there), so the overlap with δ_{(k,k)} is positive for every θ. The result is non-trivial ac spectrum for every θ₁; pure ac spectrum is neither proved nor claimed.

*Consistency.* By Theorem 6(a) the range of χ_𝔄(H) is spanned by eigenfunctions. So it is orthogonal to the ac subspace, and the ac subspace lies in the range of χ_W(H). Proposition 8 with ζ < λ^{−1+α} puts ac spectrum into W. There is no conflict. The numerics agree (Section 5).

### (f) Remarks (1)–(5)

(1) Ω(φ,c₀) ⊂ Ω′(φ,c₀), and one takes c₀ = min(1/10, ϵ/C). Proved.
(2) The bounded solution, Proposition 8, Theorem 6(a), and Weyl sequences far from the diagonal (the spectrum of the one-particle operator does not depend on the phase). Proved.
(3) The strip computation is exact. I derived it again: (E²−d_n²)J_n = −2E(A(n+1,n+1)−A(n,n)), the formula for d_n², and the coupling μ. The passage from the strip to the full operator is marked as motivation.
(4) See finding 5.
(5) (i) is Proposition 8. (ii) is P412, Theorem 5 with d = 1, p > 1 and Remark 7, and (24.1) with F = e^{−it(·)}g. Both are quoted with the right hypotheses. (iii) is marked as heuristic. The rule for the side is correct: in the strip |n₁−n₂| ≤ 1 the extended states lie on the side of f(k) away from 0 if |f(k)| > √2λ|sinπω|, and on the side towards 0 if |f(k)| is smaller.

### Constants and hidden assumptions

No constant is used before it is chosen. In 25.2, 25.3 and Lemma 25.5 nothing depends on λ, ω, η, f, E, p or the scales, except where it is written. α enters only through conditions on λ. I found no unstated genericity assumption.

---

## 4. Second derivation of the most critical step

I find Lemma 25.3 (ii), (iii) most critical: the label a must not jump to p−a, although the potential is almost symmetric about p/2, and the slope g_a must not degenerate, for every η, also η = 0. Lemma 3.3 of the main text gives nothing here, because its constant κ can be arbitrarily small. The following derivation uses neither the space 𝖦 nor A(s), P_a(s), 𝖾_a(s). It transfers the method of Lemma 3.3 to a regular phase next to the crossing.

**Setting.** a, k, L₀ as in the lemma, a > p/2, ϱ₀ = e^{−L₀/1000}. Call s *regular* if it is ϱ₀-regular and |s| ≤ 4k^{−3}. Write b∼a if |b−a| ≤ L₀/8. If b, b′∼a and b ≠ b′, then b+b′ > p and |b−p/2|, |b′−p/2| ≤ 3k; so (25.11) applies to b, b′ and any two regular points.

**Step 1 (the label does not jump).** Let s, s′ be regular and c_b = ⟨ψ_b^{[s′]},ψ_a^{[s]}⟩. By Lemma 3.2 Σc_b² = 1. The eigenvalue equations give

  (ℰ(x_b(s′))−ℰ(x_a(s)))c_b = ⟨ψ_b^{[s′]},(h₁(s′)−h₁(s))ψ_a^{[s]}⟩, ‖h₁(s′)−h₁(s)‖ ≤ π|s−s′|.  (A1)

For b∼a, b ≠ a the bracket on the left is ≥ c₆k^{−2.6} in modulus. By Bessel's inequality the sum of c_b² over these b is ≤ Ck^{5.2}|s−s′|². For |b−a| > L₀/8, (25.9) gives |c_b| ≤ k⁵e^{L₀/250}(1+|b−a|)⁴e^{−5|b−a|}, and the sum of the squares is ≤ e^{−L₀}. Hence

  1−c_a² ≤ Ck^{5.2}|s−s′|²+e^{−L₀}, ‖ψ_a^{[s]}−ςψ_a^{[s′]}‖ ≤ Ck^{2.6}|s−s′|+2e^{−L₀/2} (ς = ±1), |ℰ(x_a(s))−ℰ(x_a(s′))| ≤ 2π|s−s′|.  (A2)

As |s−s′| ≤ 8k^{−3}, the second bound is ≤ Ck^{−0.4}+2e^{−L₀/2}. This holds also if s and s′ have different signs. So the exact eigenfunction with the label a stays close to one fixed function at all regular phases, on both sides of the crossing. With s′ = s₂ and ‖χ_a(s)−ψ_a^{[s₂]}‖ ≤ Ck^{−0.2} this gives |⟨χ_a(s),ψ_a^{[s]}⟩| ≥ ½, hence b₁ = a in part (ii).

**Step 2 (base point).** Let r₃ = ϱ₀/c₅. By Lemma 25.2 there is a ϱ₀-regular s₃ ∈ [r₃/2,r₃]. Put ψ = ψ_a^{[s₃]}, ψ_b = ψ_b^{[s₃]}, ε_b = ℰ(x_b(s₃)), h′ = h′(t_\*), g̃ = ⟨ψ,h′ψ⟩, and

  ξ = ½Σ_{b∼a, b≠a}(ε_a−ε_b)^{−1}⟨ψ_b,h′ψ⟩ψ_b, a real function with ‖ξ‖ ≤ Ck^{2.6}.

**Step 3 (first order).** Let s be regular, s₃ ≤ s ≤ k^{−4}, and ψ_± = ψ_a^{[±s]} with signs such that ⟨ψ,ψ_±⟩ ≥ 0. Then

  ψ_± = ψ±sξ+r_±, ‖r_±‖ ≤ δ(s) := C(k^{5.2}s²+k^{2.6}s₃+e^{−L₀/3}).  (A3)

Proof. For b∼a, b ≠ a, (A1) gives ⟨ψ_b,ψ_±⟩ = ⟨ψ_b,(h₁(±s)−h₁(s₃))ψ_±⟩/(ℰ(x_a(±s))−ε_b). Here h₁(±s)−h₁(s₃) = ±½sh′+O(s²+s₃), and ψ_± = ψ+O(k^{2.6}s+e^{−L₀/2}) by (A2). So the numerator is ±½s⟨ψ_b,h′ψ⟩+⟨ψ_b,y_±⟩ with ‖y_±‖ ≤ C(k^{2.6}s²+s₃+se^{−L₀/2}). By (A2) the denominator differs from ε_a−ε_b by at most 4πs, and both are ≥ c₆k^{−2.6} in modulus; so the reciprocals differ by ≤ Ck^{5.2}s. The other b ≠ a contribute ≤ e^{−L₀/2}, and ⟨ψ,ψ_±⟩ = 1+O(k^{5.2}s²+e^{−L₀}). Sum over b. ∎

**Step 4 (slope).** (A1) for the pair (s,−s), b = a, and (3.11) give

  (ℰ(x_a(s))−ℰ(x_a(−s)))⟨ψ_−,ψ_+⟩ = u(s)⟨ψ_−,h′ψ_+⟩.

Insert (A3). The terms of first order are s(⟨ψ,h′ξ⟩−⟨ξ,h′ψ⟩) = 0, because all functions are real. So |⟨ψ_−,h′ψ_+⟩−g̃| ≤ Cδ(s). On the left ⟨ψ_−,ψ_+⟩ ≥ ½. Moreover x_a(s)−x_a(−s) = s, and x_a(s)+x_a(−s) ≡ (2a−p)ω−η has distance ≥ c₀(1+4k)^{−τ} ≥ s from ℤ by (Φ′); so (3.9) gives |ℰ(x_a(s))−ℰ(x_a(−s))| ≥ cs^{5/2}. As |u(s)| ≤ s,

  |g̃| ≥ ½cs^{3/2}−C(k^{5.2}s²+k^{2.6}s₃+e^{−L₀/3}).

Let r = c′k^{−10.4} and let s ∈ [r/2,r] be c₅r-regular (Lemma 25.2). Then k^{5.2}s² ≤ √c′·s^{3/2}, and the last two terms are negligible if L₀ ≥ C log k with C large. So |g̃| ≥ ¼cs^{3/2} ≥ k^{−16}.

**Comparison with the text.** By (i), (ii) at s₃ we have |g_a−g̃| ≤ C(k³s₃+e^{−L₀/300}), so |g_a| ≥ ½k^{−16} ≥ k^{−20}. The two derivations agree, and the exponent 20 has room. The derivation also shows where the lemma would fail: below the tunnelling scale, when s is not ϱ₀-regular, the bound for |b−a| > L₀/8 is lost, and ψ_a^{[s]} can be a mixture of states near a and near p−a. The numerics show exactly this (`onep.py`). ∎

---

## 5. Numerical tests

These are attempts to break the statements. They are evidence, not proof. The scripts are in `checks/phases-audit-a`. ω = (√5−1)/2 or its continued fraction approximants.

| Script | Test | Result |
|---|---|---|
| `identities.py` | (25.2), (25.8), (25.16), (3.11), formulas for 2x_a and x_a+x_b; (25.4) and uniqueness of β(E) | errors ≤ 1.5·10^{−37}; 2·10⁵ random cases without violation |
| `initial_scale.py` | Lemma 25.1(b): M = 5, λ = 10^{12}, α = ½, 150 random (t,n) for each of nine pairs (η,E) | with the weight at most 1 of 150 is not good, also at ∣E−f₀∣ = λ^{−2+α}; without it 39 to 87 of 150 are not good in the seven pairs with ∣E−f₀∣, 𝖺 < 0.01 |
| `lemma252.py` | Lemma 25.2, η = 0 and 10^{−9} | ≤ 0.5% non-regular points in [r/2,r] |
| `onep.py` | 60 digits, λ = 6, η = 0 and 10^{−12} | slope constant and nonzero above the tunnelling scale (a = 8: 2.0419; a = 5: −3.1136); hybrids of a and p−a below it |
| `second_deriv.py` | expansion (A3), λ = 6, η = 0, a = 6, 8, 10 | a = 10: error 5·10^{−3}, 5·10^{−5} at s = 10^{−2}, 10^{−3}, then the tunnelling floor 5·10^{−6}; for a = 8 and a = 6 the floor is higher (1.3·10^{−3} and 6.5·10^{−2}) |
| `lemma255.py` | 400 random matrices T(s) of the type (T1)–(T5), 𝗋 = 1, 2, 3 | zeros of det T̂ near 0 all real; (8.1) with 𝗇 = 2𝗋 never violated; the defect 2𝗋 occurs (42 times for 𝗋 = 1, once for 𝗋 = 2) |
| `sec255.py` | (25.17) with adversarial f(j), E, η; size of ‖T(s)^{−1}‖ | 3000 cases, at most 1 bad point per line (the bound is 2); ∣s∣·‖T(s)^{−1}‖ has the median 0.91 outside the window; inside (E = f₀, η = 0) ‖T(s)^{−1}‖ is > 10^{10} at ∣s∣ = 10^{−3} |
| `rem3_box.py` | Remark (3), box ∣n_i∣ ≤ 30 | reproduced, see finding 4 |
| `strip_lyap.py`, `strip_scan.py`, `strip_long.py` | smallest Lyapunov exponent of the strip ∣n₁−n₂∣ ≤ W, φ = ½ | W = 1 agrees with log∣μ∣ (1.6315 against 1.631 at E−u = −0.4, u = 14); the threshold is the same for W = 3, 5; inside see finding 8 |
| `prop8_bands.py` | total width of the Bloch bands, periodic approximants up to q = 144, with additional interaction | case (i): the width in (f(0),f(0)+ζ) stays constant in q, below f(0) it is at the roundoff level (≤ 3·10^{−13}); case (ii) mirrored; λ = 20, f(0) = 50: constant in f(0)+(0,0.1), decays to 10^{−11} in f(0)+(0.1,0.4) |
| `thr_phi.py` | the same for φ = ½+η, λ = 20, f = 50δ₀ | the width is 0.141 for η = 0, 0.024 for η = 6·10^{−4}, 8·10^{−4} for η = 10^{−3}, roundoff for η = λ^{−2} |
| `cor7_box.py` | Corollary 7: random f on ∣j∣ ≤ 2, k = 0, 1, ±2, λ = 20, box ∣n_i∣ ≤ 26 | every state with standard deviation > 6 has weight ≥ 0.94 on the line n₁−n₂ = k and ∣E−f(k)∣ ≤ 0.29; no such state for η = 0.005 |
| `thm6b_special.py` | Theorem 6(b) for φ = ½, f = uδ₀, E = 0 (first example below): smallest singular value of the matrix (∣ψ_j(n)∣²)\_{j,n} in boxes ∣n∣ ≤ N, N up to 800, λ = 5 and 20, eight random θ₁ | it decreases in steps as N grows, but stays ≥ 10·min_p‖2θ₁+pω‖ (minimum over ∣p∣ ≤ 2N); at exact symmetry 2θ₁+pω ∈ ℤ the rank is only half of the size |

I ran all scripts twice, with the same results.

*Examples by hand.*
(1) φ = ½, f = uδ₀, λ^{−1+α} ≤ |u| ≤ mλ (so 0 ∈ 𝔄), E = 0; let θ₁ be such that h has simple pure point spectrum, with eigenvalues e_j and real eigenfunctions ψ_j. In the commutator form a real ℓ² solution satisfies hA−Ah = −uD, D = ΠA. So ⟨ψ_j,Dψ_j⟩ = 0, and ‖D‖² = ⟨D,A⟩ = −uΣ_{i≠j}D_{ij}²/(e_i−e_j) = 0 by antisymmetry (the sum converges absolutely). Hence D = 0, and A = Σ_ja_jψ_jψ_j^⊤ with Σ_ja_j|ψ_j(n)|² = 0 for all n. This condition does not contain u. Theorem 6(b) implies that for a.e. θ₁ there is no such a ≠ 0 in ℓ². I did not find a direct proof of this; the test `thm6b_special.py` agrees with it.
(2) Let φ = ½, f = uδ₀ and 2θ₁+pω ∈ ℤ, p odd. Then ψ(n) = (−1)^{n₂}1_{n₁+n₂=p} is a bounded solution at E = 0 (Remark (3) in 1.2 of the main text). So "a.e. θ₁" cannot be replaced by "every θ₁" in Theorem 6(b). These θ₁ are the crossing phases t_\* of 25.3 for η = 0 and odd p.
(3) For f = 0, φ = ½ there is at E = 0 the bounded solution (−1)^{n₂}1_{n₁=n₂} without decay, for every θ₁. This energy is in the excluded window.

---

## 6. Limits of this audit

- 25.6–25.9 are not audited. I checked only that Lemmas 25.1(c), 25.2, 25.3, 25.5 and (25.11) are used there with their hypotheses. They are.
- The main text was read, not audited. (Q1)–(Q5) are taken as quoted there.
- The first part of Proposition 8 rests on [P412], which is not refereed. I checked its Section 3 (with the additional term), and Theorem 5 with Remark 7. The Eliasson-type theorem was compared with the statements in the four sources above; I did not check its proof.
- BK: I read Sections 1–2, Theorem 3.10 and Corollary 6.5 of arXiv:1811.09692v2 (24 December 2018).
- Explicit constants were not pursued.
