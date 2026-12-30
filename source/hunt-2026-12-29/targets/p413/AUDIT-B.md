*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version (version 1) of `NOTE.md`, Sections 9 to 12, the Appendix, and Section 24 for the cosine. The findings F1 to F8 are corrected in the published version. The proof in Section 6 is the source of Subsection 24.6 (Proposition 24.4) and of the example in Remark (2) of 1.2 there. The programs are in `checks/main-audit-b`. sha256 of the original report: d1ca2c50ddc5acfef9d0e48d4ec98007b135479a2439f132bfaa99d1c583ddc4.*

# Audit B of P413 (two interacting quasi-periodic particles at the excluded energies)

Object: the audited version of `NOTE.md`, 233531 bytes, sha256 994fec4a2f691c904d214a9250b4eecd564c2c97534d78d4af759dc4b124f707 (hash checked). Date: 30 December 2026.
My part: Sections 9, 10, 11, 12, the Appendix, and Section 24 for the cosine.

## 1. Result

**My part as a whole: VALID WITH MINOR FIXES.**

- The mathematics of Sections 9, 10, 11, 24 (cosine) and of the Appendix is **VALID as it stands**. I re-derived every step several times (five complete readings, the last one without my notes) and found no gap, no wrong constant and no circle. I also give a second, different proof of the critical step (Section 5 below).
- The fixes concern only sentences in Sections 0, 1.2, 12 and 24.1. One sentence about the necessity of the condition on θ₂−θ₁ is only partly proved in the text. I give a complete short proof that closes it (Section 6 below). The others are a missing "almost every", one paper that the author could not read but which is openly available, one missing reference, the wording of the novelty claim, and three cosmetic points.
- Consequence: *if* Sections 1–8 (subject of `AUDIT-A.md`) and the quoted theorems (Q1)–(Q4) are correct as stated, then Theorem 1, Corollary 2 and Theorem 5 for the cosine are proved, at **all** energies, including full neighbourhoods of all values f(k) of the interaction. (The proof of (Q5), BK, Theorem 5.1, I re-read at the source; together with the Appendix it is complete.)

What I took as given: the statements of Sections 1–5 and (Q1)–(Q4). Sections 6–8 are not my part, but because Section 9 rests on them I re-derived Lemmas 6.1, 6.2, 6.3, 7.1–7.4, 8.1, 8.2 as well; I found them correct. I opened reports of others only after a complete draft of this report was written; what changed by the comparison is said in Section 11.

## 2. Verdicts

| Place | Statement | Verdict |
|---|---|---|
| 9.0, 9.1 | (9.1); (9.2)–(9.5), reflection, energies e_ac, slopes | VALID |
| 9.2 | reduction to T(s) | VALID |
| 9.3 | (9.6); Claim (9.7) | VALID |
| 9.4 | (9.8)–(9.10); (a) (9.11); (b) (9.12), (9.13) | VALID |
| 9.5 | reference point | VALID |
| 9.6 | (9.14)–(9.17); (8.1) with 𝗇 = 2𝗋 | VALID |
| 9.7 | **Proposition 9.1** | VALID |
| 10 | (10.1), (10.2); **Proposition 10.1** (Step 1, Step 2) | VALID |
| 11.1 | **Proposition 11.1** | VALID |
| 11.2, 11.3, 11.4 | decay for E ≠ 0; energy 0; generalized eigenfunctions | VALID |
| 11.5 | **Theorem 1** (a), (b), (c) | VALID |
| 1.2 | **Corollary 2** | VALID |
| 12.1, 12.2 | delicate steps, use of hypotheses | VALID |
| 12.5 | dependencies | VALID WITH MINOR FIXES (F8) |
| 12.3, 12.4 | open points; what is known, what is new | VALID WITH MINOR FIXES (F1, F3, F4, F5) |
| Appendix | step (4) in the proof of (Q5) | VALID |
| 24.2–24.4 | (24.3); **Lemmas 24.1, 24.2, 24.3**; (24.4) | VALID |
| 24.5 | (24.5), (24.6); **Theorem 5** (d), (e) for the cosine | VALID |
| 24.1 | sentence "The condition on φ cannot be dropped" | VALID WITH MINOR FIXES (F1) |
| 0; Remark (2) in 1.2 | summary; necessity | VALID WITH MINOR FIXES (F1, F2) |
| **Whole part** | | **VALID WITH MINOR FIXES** |

## 3. Findings

None of them touches a proof in Sections 9–11, 24.2–24.5 or the Appendix.

**F1 (minor). "Some condition on θ₂−θ₁ is necessary."** *Places:* Section 0 (first and second paragraph), Remark (2) in 1.2, 24.1, 12.3(3).
*What is wrong.* Section 0 explains localization as "pure point spectrum, exponentially decaying eigenfunctions, and dynamical localization" and says that a condition on θ₂−θ₁ is necessary by Remark 2. But the solution ψ in Remark 2 is bounded and not in ℓ². It shows that the condition is necessary for the statement on *all polynomially bounded solutions*. It contradicts neither a pure point spectrum with a basis of exponentially decaying eigenfunctions nor, by itself, dynamical localization. (Example: f = 0, φ ≡ ½, λ ≥ λ₁(c₀), ω ∈ DC(c₀), θ₁ ∈ 𝒟, that is a.e. θ₁. By Lemma 3.2 and (3.10) the products ψ_a⊗φ_c are a basis of exponentially decaying eigenfunctions, and sup_F|⟨δ_l,F(H)δ_n⟩| ≤ C_ne^{−c|l|}. So both properties hold, although ψ exists.) For dynamical localization the text refers to the unrefereed text P412, Theorem 2(b); for the type of the spectrum only P412, Theorem 1 says something, and only for |u| > 4+2λ.
*Repair (complete for dynamical localization, for every λ > 0 and every m > 0):* the self-contained proof in Section 6 below. It can replace the reference to P412 in 24.1 and 12.3(3). For the statement "all eigenfunctions decay exponentially" there is a counterexample in two lines with f = 0 (end of Section 6).
*Corrected text for Section 0:* "Some condition on θ₂−θ₁ is necessary, both for the statement on all eigenfunctions and all polynomially bounded solutions (Remark 2 in 1.2) and for dynamical localization (24.1)." *For 24.1:* "The condition on φ cannot be dropped: for the cosine, φ ≡ ½ and f = uδ₀ with u outside a countable set (which depends on ω and λ) the moments of order > 1 are unbounded in time for a.e. θ₁, for all ω and λ", followed by the proof.
*Two additions.* (i) For given φ ≢ ½ mod 1 only countably many ω satisfy φ ∈ ½+ωℤ+ℤ. So for statements about a.e. ω the necessity concerns only φ ≡ ½. (ii) The sentence "So for m > 2 the number λ₀ in Corollary 2 must depend on η" (Remark (2)), the last sentence of Remark (5) and the corresponding sentence in 12.3(2) rest completely on P412, Theorem 1, which I have not checked. They should be marked as conditional on it.

**F2 (minor). Explicit set of frequencies.** *Place:* Section 0, first paragraph: "for v(t) = cos 2πt this is true with an explicit set of frequencies that does not depend on λ." Theorem 1(c) is a statement for a.e. (ω,θ₁) ∈ Ω(φ,c₀)×ℝ. The null set of ω may depend on φ, λ and f. The second paragraph of Section 0 has it right.
*Corrected text:* "… this is true for almost every ω in an explicit set that does not depend on λ."

**F3 (minor). Chulaevsky.** *Place:* 12.4, last sentence ("I could not read"). The paper is openly available on the journal page (CC BY 4.0): V. Chulaevsky, "Uniform decay of unimodal states and non-local Minami estimates for a class of Fermionic Anderson models with deterministic potentials", J. Spectr. Theory 14 (2024), 891–931, doi 10.4171/JST/491. I read the abstract and the introduction. (An earlier paper of the same author with the same kind of potentials is arXiv:1402.6869v1; version 2 of the text now cites it, correctly.) The abstract of the 2024 paper says that "in contrast to" Bourgain and Kachkovskiy "the sampling function on the phase space of the dynamical system generating the external potential is not even continuous". So there is no overlap. There is a later paper that 12.4 does not mention: V. Chulaevsky, "Inverse spectral problem for Hamiltonians of interacting fermionic systems in almost-periodic media", J. Spectr. Theory 16 (2026), 1109–1142, doi 10.4171/JST/600 (abstract read: inverse problem, a class of limit-periodic potentials with comments on quasi-periodic ones; no overlap).
*Corrected text for the last sentence of 12.4:* "V. Chulaevsky, J. Spectr. Theory 14 (2024), 891–931, proves localization for interacting Fermi particles in deterministic potentials with sampling functions that are not continuous; J. Spectr. Theory 16 (2026), 1109–1142, treats an inverse problem. Neither covers analytic potentials of the present type."

**F4 (minor). Missing reference.** *Place:* 12.4. Cao, Shi, Zhang, arXiv:2603.07180v2 (13 April 2026), prove Anderson localization for εΔ+v(θ+x·ω) on ℤ^d with *one* phase θ ∈ 𝕋, every nonconstant real analytic v, every Diophantine ω ∈ ℝ^d (‖x·ω‖ ≥ γ|x|^{−τ} for all x ≠ 0) and a.e. θ, for ε ≤ ε₀. It does not apply here (two phases; for the frequency vector (ω,ω) the Diophantine condition fails at x = (1,−1)). It is the nearest general result of 2026 and should be mentioned. *Corrected text (to be added in 12.4):* "Cao, Shi and Zhang, arXiv:2603.07180v2, prove localization for εΔ+v(θ+x·ω) on ℤ^d with one phase θ, for every nonconstant real analytic v and every Diophantine ω ∈ ℝ^d. Here there are two phases, and the frequency vector (ω,ω) is resonant, so their theorem does not apply." Optional context: Shamis, Sodin, arXiv:2111.10902v1 (moment bounds uniform in the phase; for ν = k = 2 they need a function that is nonconstant on every segment, so cos+cos is excluded); Frahm, Shepelyansky, arXiv:1509.02788v2 (numerically observed delocalized pairs in the interacting Harper model, one of the motivations of Bourgain and Kachkovskiy; no contradiction, since λ₀ is not computed and typical phases are considered here).

**F5 (minor). Scope of the novelty claim.** *Place:* 12.4, "New here: … the energies excluded in BK, Theorem 2.3, for the cosine". BK, Theorem 2.3 treats every pair of phases and all interactions of low complexity. P413 treats U = f(n₁−n₂) of finite range, ‖φ−½‖ ≥ η and a.e. (ω,θ₁). *Corrected text:* add "for interactions f(n₁−n₂) of finite range, ‖θ₂−θ₁−½‖ ≥ η and typical (ω,θ₁)". With this addition the claim is fair.

**F6 (cosmetic).** Section 0, third paragraph: "a loss that does not depend on the number of resonant modes". True for the exponent in the lower bound for the determinant (that is the point of Lemma 8.1). The *measure* of the exceptional set in 9.7 contains a factor Ck. It is harmless, since log k is small compared with K. *Corrected text:* add "(in the exponent)".

**F7 (cosmetic).** "Polynomially bounded" is defined with the fixed power 2 in 1.1. The proofs in 11.2, 11.3 and 24.2–24.4 work for every fixed power. *Text to be added in 1.1:* "The power 2 plays no role: the proofs work for every fixed power."

**F8 (cosmetic).** *Place:* 12.5, fifth item, "… Lemmas 6.2, 6.3, 7.3, 7.4 (i) → Proposition 11.1 → 11.2". The list is incomplete: the proof of 11.2 uses Lemmas 7.3 and 7.4(i) also directly, at the scale M_♯ = ⌈N^{6ε}⌉. (The proof itself says so, and there is no circle.) *Corrected text:* "… → Proposition 11.1. Proposition 11.1 and, at the scale M_♯ = ⌈N^{6ε}⌉, Lemmas 7.3, 7.4 (i) → 11.2." I had overlooked this; an AI agent who had read an earlier draft found it, I checked it, and it is repaired in version 2.

## 4. Record of the check, in seven groups of questions

### (a) The crossing lemma

*Setting.* At t_\* with 2t_\*+φ+pω ≡ ½ the reflection (𝖱ψ)(n) = (−1)^nψ(p−n) satisfies h(φ+t_\*+s/2)𝖱 = −𝖱h(t_\*−s/2). I checked this for all complex s; it needs only cos2π(½−x) = −cos2πx and that the hopping changes sign under (−1)^n. So φ_{p−a} = ±𝖱ψ_a has energy −ℰ(x_a), and Φ_a = ψ_a⊗φ_{p−a} has energy exactly 0. These are the flat modes, one for each a.
- *(9.4).* For a+c ≠ p the difference |‖x_a‖−‖x_{p−c}‖| is at least the minimum of ‖(a+c−p)ω‖ and ‖φ−½−(a−c)ω‖. The first is controlled by DC(c₀), the second by (Φ). Then (3.9) gives the exponent 2.5·1.01 = 2.525 ≤ 2.6. Correct. This is the place where (Φ) is indispensable.
- *(9.6).* On supp W we have |n₁−a|+|n₂−(p−a)| ≥ 2|a−p/2|−R, so ‖WΦ_a‖ ≤ Ck⁵e^{−2γ₂|a−p/2|}. With K₀ = ⌈11K⌉ and 2γ₂ = 10 this gives e^{−110K} up to powers of k. Correct.
- *(9.7).* Lemma 7.3 holds at *every* phase, so it may be used at the single phase t_\*; its other hypothesis k/4 ≤ exp(m₀^σ/4) is in (9.1), and W_k ∈ 𝒲. If 𝗋 were larger than m₀⁶+2K₀+1, there would be u ≠ 0 in 𝖥₁ that vanishes at the bad sites and is orthogonal to the near flat modes. Then ‖W_ku‖ ≤ Cke^{−m₀^b}‖u‖, so ‖H₀u‖ is tiny; but u contains no flat mode, so ‖H₀u‖ ≥ ck^{−2.6}‖u‖. The term (1−P)W_ku and the block P_fW_ku are taken into account. Correct.
- *(9.8).* Exact: the off-diagonal elements vanish by orthogonality in *both* factors, the diagonal ones are ⟨ψ_a,(h(t_\*+s/2)−h(t_\*−s/2))ψ_a⟩ = (sinπs/π)g_a.

*Why is the resonant block monotone after division, and is it self-adjoint?* For real u all blocks are real symmetric, so 𝖲̂(u) = uG−E+ℛ(u) and 𝖬(u) = 𝖲̂(u)/u are self-adjoint. G = diag(g_a) has eigenvalues of both signs, so 𝖲̂ itself is *not* monotone. In 𝖬 = G−E/u+ℛ(u)/u the matrix G is constant and disappears from the derivative. What remains is (E/u²)·1, which is definite, and (ℛ/u)′, which is at most |E|/(4u²) for |u| ≤ u_\* = (η₀|E|/C₁₄)^{1/2} by Cauchy's estimate (I recomputed 4·(13/4)/52 = ¼). For |u| > u_\* no monotonicity is needed, because |ug_a| dominates E and ℛ and 𝖲̂ is invertible. For u < 0 the division reverses the signature; the text counts the two sides separately.

*Relation between E and s.* None is assumed. |E| ≤ ρ² is used four times: B−E stays invertible (ρ ≪ η₀), u_\* ≤ ρ/64, |E|/u_\* ≤ g_min/4, and |E| ≪ ρg_min in 9.5. The size of E matters only for the distinction |E| ≥ e^{−K} (Lemma 8.1) and |E| < e^{−K} (Lemma 8.2 on the annulus |u| ≥ e^{−K/4}; the rest is thrown away).

*Determinants, defect 2𝗋, common zeros.* T̂ is a compression of T of codimension 𝗋, so 0 ≤ n_T−n_T̂ ≤ 𝗋 at every real u. On each side of 0 all zeros of g = det T̂ change n_T̂ in the same direction, by their multiplicity. A zero of f may leave n_T unchanged, but |Δn_T| is a lower bound for the number of zeros of f. So (8.1) holds with 𝗋 on each side, 2𝗋 together. Common zeros and high multiplicities do no harm: in Lemma 8.1 only counting with multiplicity is used, and Hall's theorem respects the multiplicities.

*Measure.* The excluded set in u has measure ≤ e^{−K/5} with K = N^{3σ} (sum of (2𝗋+2)ρe^{−K}, Cke^{−K}, and C₀ρe^{−K}+2e^{−K/4} in the second case); in s at most twice as much, which is ≤ e^{−N^{2σ}}. The exponent of the bound is K²Ξ ≤ N^{6σ+0.02} = N^{0.0206} ≤ N^{0.025} < N^{0.03}. Correct.

*Attempts to break it:* Section 8. No counterexample; when I violated the hypothesis that q is small compared with u_\*², the monotonicity did fail, so this hypothesis is really used.

### (b) Are all sites and all energies covered?

*Sites.* In Step 2 of Section 10 the four cases in (D1) cover Q_N(x₀):
1. |n₁−n₂| ≤ 3m₀ (this contains the whole interaction strip): at most m₀⁶ bad sites, by Lemma 7.3 at every phase. Sites near the diagonal but away from the antidiagonal are here.
2. |n₁−n₂| > 3m₀ and |n₁+n₂−p| > m₀: all good for *every* |s| < ρ², by Lemma 5.1 and (9.4), without exclusion of phases.
3. |n₁+n₂−p| ≤ m₀ and |n₁−n₂| > 3M₁: all M₁-good after the exclusion of a small set of t (Lemma 7.1).
4. |n₁+n₂−p| ≤ m₀ and |n₁−n₂| ≤ 3M₁: at most Cm₀M₁ sites, all counted as bad.

For these bad sites only the bound (D2) on squares is needed, and it comes from Proposition 9.1. Nothing is omitted.

*Energies near f(k).* After the normalization the potential on the diagonal n₁−n₂ = k is 2cosπ(φ−kω)·cos(2πt+π(φ+(n₁+n₂)ω))+f(k)/λ. By (Φ) the amplitude is at least 4c₀(1+|k|)^{−1.01} in modulus. So no diagonal is resonant as a whole. A site on this diagonal with E close to f(k)/λ is an ordinary nondegenerate resonance of a single site; it is treated by Lemmas 7.2 and 7.3 like every other energy. The antidiagonal n₁+n₂ = p is flat only at the energy 0; for |E| ≥ ρ² it is off resonance by at least ρ² (first alternative in (7.2), 𝒯 is the whole circle), and no crossing lemma is needed. If f(k)/λ itself is ≤ ρ² in modulus, then E near f(k)/λ is an energy near 0 and Proposition 9.1 applies; it uses only |f| ≤ mλ and the range R.
*Precise answer:* localization (exponential decay of all polynomially bounded solutions) is proved for every E ≠ 0, so for E = f(k) ≠ 0 and for a full neighbourhood of f(k) minus the point 0 if it is contained in it, for every θ₁ and a.e. ω ∈ Ω(φ,c₀). At E = 0 there is no such solution for every ω ∈ Ω(φ,c₀) and a.e. θ₁. No energy near f(k) is excluded in the proof. The words "all energies" in Theorem 1(c) are justified.

### (c) Induction

- *Initial scales.* Lemma 7.2 needs λ ≥ e^{2√M}; with λ₀ ≥ exp(2M₂^{1/ε}) this covers M₂ ≤ M ≤ M₂^{2/ε}. For N > M₂^{2/ε} we have m₀ ≥ N^ε > M₂² and M̃ < N, so all three scales are in the range of the induction hypothesis.
- *Order of the constants.* σ, c₃, γ's absolute → ε_a absolute (from (Q5) with δ₀ = 0.01; the constants that depend on c₀ go into "M ≥ C") → ε absolute → M₂(R,m,c₀) → λ₀. No circle. No constant depends on λ, ω, φ, f, E, θ. C₇ in Lemma 6.2 depends only on the bound of the potential, so on m.
- *(10.2)* recomputed: 6ε/ε_a ≤ 0.3c₃; 12ε/σ ≤ 1.2·10⁻⁵ < c₃/25 = 0.0038; M₀^{1/5} = N^{1.2ε} > 2m₀+1; M₀^{σ₀} = N^{0.06ε} ≤ 2m₀; M₁^{σ₀} ≥ N^{0.0003} = N^{3σ}.
- *Step 1.* ≤ 22N arcs are removed, each remaining interval is longer than e^{−2γ₃M₀}; Lemma 6.2 is applied with L^{1/25} in place of K: 0.04+0.8+0.04 = 0.88 < 0.9; exceptional measure ≤ CN⁴e^{−N^{0.0038}} ≤ ½e^{−N^σ}.
- *Step 2.* p is within 5N of j₀, so |n_i−p/2| ≤ 6N ≤ 10N and Proposition 9.1 applies; ≤ 22N pairs (p,t_\*); measure ≤ 22Ne^{−N^{2σ}/2} ≤ ½e^{−N^σ}; N^{0.03} ≤ l₀^{0.9} because 0.03 < 0.9·0.0961.
- *Clusters.* Lemma 6.3 needs only the number of bad sites (≤ N^{4/5}) and (D2) for all squares of side between l₀ and N; it makes no assumption on the structure of the clusters. The count 0.8+48/960+0.0961−1 < 0 is right.

### (d) Localization

- *Elimination.* For δ′ > 0 fixed, |E| ≥ 3δ′/4, the eigenvalue branches of H^{(N′)}\_ω are holomorphic on discs of radius 8/𝖶 outside a set of measure CN^{−94}. (The discriminant is a Laurent polynomial in e^{2πiω} with at most 2N(2N+1)⁴ zeros; working with the product of the *different* irreducible factors is correct and needed, because eigenvalues can have constant multiplicity.) Then Lemma 6.2 is applied in s, ω = ω₀+s/𝖶; the energy branch moves by ≤ CN/𝖶 and the phases by se_i with ¼ ≤ max|e_i| ≤ 4. The semialgebraic input enters only through Lemma 7.4(i) at the scale M₀ (degree ≤ CM₀⁴), whose hypothesis |E₀| ≥ 𝔬 = δ′/2 holds. Case A (|x₁−x₂| ≤ 3M) and Case B are complete.
- *Every θ₁, a.e. ω.* 𝐁_N(θ) is estimated for each fixed θ₁ (|𝐁_N∩Ω| ≤ N^{−2}); Borel–Cantelli; the null set for all E ≠ 0 is the union over δ′ = 1/i. Correct.
- *11.3.* The set T_M of phases t for which some site |n| ≤ exp(M^σ/8) is not M-good for (H_t^U,0) has summable measure. "a.e. t" is used exactly once: t belongs to only finitely many T_M (Borel–Cantelli). In the example of Remark (3) every site of the antidiagonal has potential 0 = E and is not M-good for any M, so t belongs to all T_M; there is no contradiction. The energy has to be fixed in this argument; that is why it gives nothing for E ≠ 0 (the text says so).
- *11.4* is a correct proof of the expansion theorem. *11.5(a):* ν is carried by the set of eigenvalues together with 0, a countable set; so the spectrum is pure point also for those θ₁ for which E = 0 has a bounded solution. Correct. *11.5(c):* the sets are projections of σ-compact sets, hence Borel; Fubini is used in the two directions correctly (𝐁_N: fixed θ₁, measure in ω; T_M: fixed ω, measure in t).

### (e) Dynamical localization

- *Scales.* log𝖶_N = (log N)^{K₁}, K₁ = 100/σ². Then M₀ ≥ (log N)^{25/σ}, so δ′\_N ≤ 4exp(−(log N)^{5/σ}), while M′ ≈ (log N)^{2/σ}. So the two regimes overlap: |E| ≥ δ′\_N is covered by the elimination (𝔬 = δ′\_N/2 = 2exp(−M₀^{1/5}) is exactly the smallest value allowed in Lemma 7.4(i)), and |E| ≤ δ′\_N by goodness at E = 0 at the scale M′. Correct.
- *(24.4).* If |ψ(y)| is not small, then |E| > δ′\_i for *all* i ≥ N by Lemma 24.3, so Lemma 24.2 applies at all scales i ≥ N, and the annuli overlap because 𝖶_{i+1}/𝖶_i → 1. Correct. The constants in Lemma 24.2 do not depend on ψ; this is the purpose of the assumption |ψ(y)| ≥ exp(−γ₃N^{6ε}/4).
- *(24.5).* Each j ∈ 𝖩_N has mass ≥ ½ in |x| < 𝖶_N/2, so #𝖩_N ≤ 2(𝖶_N+1)². Correct.
- *(24.6).* log𝖶_{i+1} is a power of log i and the decay is exp(−γ₃i^{6ε}/4); the sum over i ≥ N converges and is ≤ exp(−γ₃N^{6ε}/8). The bound is uniform in Borel F with |F| ≤ 1, since only |F(E_j)| ≤ 1 is used. (24.1) for all q follows, since N^{6ε} exceeds every power of log|l|.
- *(d) versus (e).* (e) holds for every θ₁ and a.e. ω, for |E| ≥ δ, with the bound exp(−|l|^{ε/20}) (0.06ε > ε/20). (d) contains also the energies near 0, for a.e. (ω,θ₁), with a weaker bound exp(−exp(c(log|l|)^{1/K₁})). The loss comes only from E → 0.
- *E near f(k), k ≠ 0:* yes, included in both, with no special treatment, for the reason given in (b).

### (f) Appendix

Correct and complete. The leftmost and the rightmost vertex of a parallelogram without vertical sides are opposite; one of the other two vertices, b, is not below the chord ad; ab and bd leave 𝒜 through the upper boundary, because they lie in {θ₂ ≥ Θ₋}; the chord q₁q₂ lies in the convex set 𝒪 = {θ₂ > Θ₊(θ₁)} and passes not above b; so b ∈ 𝒪, a contradiction to b ∈ 𝒜. The degenerate case (four collinear points) is included. I re-read the complete proof of BK, Theorem 5.1 (arXiv:1811.09692v2). Step (4) is the only step that is just a sketch there. One harmless detail: BK assume the Diophantine condition for |k| ≤ N but use it for differences up to 4N; here ω ∈ DC(c₀) for all k, so nothing is missing.

### (g) Section 12 and Section 0

The citations in 12.4 are correct: I checked at the source BK, Theorem 2.3, Remark 2.4(5), Section 1, Propositions 4.2 and 10.1; arXiv:1908.03805v1; arXiv:2007.00578v1, Theorems 3.20, 3.21; arXiv:2212.02411v1, Theorem 4.6; arXiv:2012.11827. The correction of the phases in BK, Remark 2.4(5) is right. The numbers 17 and 26 of citing papers are right today. I found no paper that treats the energies excluded in BK, Theorem 2.3 (Section 9 below). The claim of novelty is fair, with the addition F5. Section 0 is supported by the proofs except for F1, F2 (and F6). (The sentences about general v are a subject of `AUDIT-C.md` and `AUDIT-D.md`.)

## 5. Second derivation of the critical step

The critical step is: *the determinant F = det T/det T̂ is not small outside a set of tiny measure, although g = det T̂ has about 2k ≈ 200N zeros.* A plain Cartan estimate for det T would lose e^{CKN}. Here is a proof that differs from 9.4(b), 9.6 and from Lemma 8.1 (no Hall theorem, no limit of quotients).

**5.1 Zeros of g through the variable w = E/u.** Let e^{−K} ≤ |E| ≤ ρ², 0 < |u| ≤ u_\*, w = E/u, so |w| ≥ w_\* := |E|/u_\*. Then

 𝖲̂(u) = −u(w−𝖭(w)), 𝖭(w) := G+ℛ(u)/u.

As du/dw = −u²/E, (9.13) says ‖𝖭′(w)‖ = (|u|²/|E|)·‖(ℛ/u)′‖ ≤ ¼. So for real w the ordered eigenvalues μ₁(w) ≤ μ₂(w) ≤ … of 𝖭(w) are Lipschitz with constant ¼ on each of the rays w ≥ w_\* and w ≤ −w_\*, and w−μ_j(w) is strictly increasing with slope between ¾ and 5/4. Hence each j gives at most one zero on each ray. At w = ±w_\* we have |w| ≤ g_min/4 and |μ_j−g_{(j)}| ≤ g_min/4, where g_{(1)} ≤ g_{(2)} ≤ … are the ordered slopes; for |w| → ∞ the term w dominates. So the index j has exactly one zero, on the ray with the sign of g_{(j)}: w ≈ g_{(j)}, that is u ≈ E/g_{(j)}. Altogether there are exactly dim 𝖥_f real zeros. For non-real w, |Im⟨h,𝖭(w)h⟩| ≤ ½·¼·π|Im w| < ½|Im w| for unit vectors h (join w̄ to w by an arc of length ≤ π|Im w|), so w−𝖭(w) is invertible. All sign changes of 𝖲̂ go in the same direction when |u| increases from 0 (for E > 0 from negative to positive: at u = 0 the matrix is ≈ −E, and −u(w−μ_j(w)) can only cross upwards; for E < 0 the reverse). With 0 ≤ n_T−n_T̂ ≤ 𝗋 this gives

 #{zeros of f in J} ≥ #{zeros of g in J}−𝗋 for compact intervals J on one side of 0, and (8.1) with 𝗇 = 2𝗋.

**5.2 Lower bound for F = f/g.** Let α and β be the counting measures of the zeros of g and f in [−u_\*,u_\*]; (8.1) says α(J)−β(J) ≤ 𝗇 for all compact intervals J ⊂ [−u_\*,u_\*].

*Queue.* Go through the points from left to right and let ξ be the length of a queue with α as arrivals and β as possible services: ξ(t) = max(0, ξ(t−)+α{t}−β{t}), ξ = 0 to the left of all points. Then ξ(t) = max(0, max_{s≤t}(α−β)([s,t])), so 0 ≤ ξ ≤ 𝗇. The number of services that are really used at t is σ{t} = ξ(t−)+α{t}−ξ(t) ∈ [0,β{t}]. So σ selects zeros of f, none more often than its multiplicity, and ξ(t) = (α−σ)((−∞,t]). Let ξ_∞ be the final value.

*Formula.* Let Q(u) = ∏\_σ(u−ζ)/∏\_α(u−π). Summation by parts gives for real u outside the points

 log|Q(u)| = −ξ_∞log|u−u_\*| + PV∫\_{−u_\*}^{u_\*}ξ(t)/(t−u)dt.

Write ξ = Σ_{j=1}^{𝗇}1_{E_j}, E_j = {t ∈ [−u_\*,u_\*] : ξ(t) ≥ j}, a finite union of intervals. By Boole's identity (Stein–Weiss) |{u ∈ ℝ : |PV∫\_{E_j}dt/(t−u)| > Λ}| = 2|E_j|/sinhΛ ≤ 4u_\*/sinhΛ. With Λ = K+1 and u_\* ≤ ρ/64 all 𝗇 integrals are ≤ K+1 in modulus outside a set of measure ≤ (𝗇/16)ρe^{−K}. Since |u−u_\*| ≤ ρ for |u| ≤ ρ/16,

 |Q(u)| ≥ ρ^{−ξ_∞}e^{−𝗇(K+1)} for |u| ≤ ρ/16 outside this set.

*Conclusion.* F₁ := ρ^{−ξ_∞}F/Q is holomorphic in D(0,ρ). For complex u with |u| ≥ 2u_\* one has | log|Q(u)|+ξ_∞log|u−u_\*| | ≤ 2𝗇u_\*/(|u|−u_\*). On |u| = ρ/2 this gives |F₁| ≤ e^{Ξ+𝗇}; at u₁ (ρ/32 ≤ |u₁| ≤ ρ/16) it gives |F₁(u₁)| ≥ e^{−Ξ}64^{−ξ_∞}e^{−2𝗇} ≥ e^{−Ξ−7𝗇}. Lemma 6.1 for z ↦ F₁(ρz/2) yields

 |F(u)| ≥ exp(−30K(Ξ+7𝗇)−𝗇(K+1)) for |u| ≤ ρ/16 outside a set of measure ≤ (1+𝗇/16)ρe^{−K}. ∎

This contains Lemma 8.1. It shows clearly why only the interlacing defect 𝗇 counts: the ~200N zeros of g enter only through ξ, and ξ is bounded by 𝗇.

**5.3 The case |E| < e^{−K}.** Here T̂ is invertible for e^{−K/4}/2 ≤ |u| ≤ ρ, so F is holomorphic in this annulus with |F| ≤ e^Ξ, and |F(u₁)| ≥ e^{−Ξ}. I re-derived Lemma 8.2 (three circles, then a chain of ≤ 52 discs, then Lemma 6.1); the loss is the factor log(ρ/u_m) ≤ K. The end 9.7 (block formula, ‖𝖲₁^{−1}‖ ≤ ‖𝖲₁‖^{𝗋−1}/|det 𝖲₁|, the separate estimate of T̂^{−1} by the monotonicity at rate ≥ C₁₄/(2η₀) ≥ 1) is correct.

## 6. A short proof that a condition on φ is necessary for dynamical localization

This replaces the reference to P412, Theorem 2(b) in 24.1 and 12.3(3). The idea (conservation of the pairing with ψ, the ergodic theorem, countability by orthogonality) is the one of P412. The statement there is stronger: the time averages of the moments tend to infinity. Below only their supremum is shown to be infinite, which is all that is needed here.

**Claim.** Let λ > 0, ω ∈ ℝ, k ∈ ℤ, φ ≡ ½+kω mod 1, D = {n : n₁−n₂ = k}, let f(j), j ≠ k, be fixed and bounded, and f(k) = u. For all u ∈ ℝ outside a countable set the following holds for a.e. θ₁: for every n ∈ D and every q > 1,

 sup_{T≥0}Σ_l(1+|l|)^q|⟨δ_l,e^{−iTH}δ_n⟩|² = ∞, H = H_{ω,(θ₁,θ₁+φ)}.

**Proof.** Let ψ(l) = (−1)^{l₂}1_D(l), so Hψ = uψ (Remark (2) in 1.2).

*(i) If the supremum is finite for some n ∈ D, q > 1, then u is an eigenvalue of H.* Let A be the supremum, g_T = e^{−iT(H−u)}δ_n and ψ_L = ψ1_{|l|≤L}, L large. (H−u)ψ_L vanishes except at four points l with |l| ≥ L, where it is ±1. So |(d/dT)⟨ψ_L,g_T⟩| ≤ 4A^{1/2}(1+L)^{−q/2}. By the Cauchy–Schwarz inequality Σ_{l∈D,|l|>L}|g_T(l)| ≤ A^{1/2}ε_L with ε_L² = Σ_{l∈D,|l|>L}(1+|l|)^{−q} → 0, because D is one-dimensional and q > 1. For fixed T let L → ∞: Σ_{l∈D}ψ(l)g_T(l) = ψ(n) for every T ≥ 0. Hence |⟨ψ_L,g_T⟩−ψ(n)| ≤ A^{1/2}ε_L for all T. Average over T ∈ [0,S] and let S → ∞. By von Neumann's ergodic theorem the averages of g_T converge to P_uδ_n, where P_u is the projection onto ker(H−u). So |⟨ψ_L,P_uδ_n⟩−ψ(n)| ≤ A^{1/2}ε_L < 1 for L large, and P_uδ_n ≠ 0.

*(ii) For all u outside a countable set, u is not an eigenvalue of H^{(u)}\_{θ₁} := H for a.e. θ₁.* We have H^{(u)}−u = H^{(0)}−u1_{D^c}. If (H^{(u)}−u)χ = 0 and (H^{(u′)}−u′)χ′ = 0 with χ, χ′ ∈ ℓ², u ≠ u′, then u⟨1_{D^c}χ,χ′⟩ = ⟨H^{(0)}χ,χ′⟩ = ⟨χ,H^{(0)}χ′⟩ = u′⟨χ,1_{D^c}χ′⟩, so 1_{D^c}χ ⟂ 1_{D^c}χ′. Moreover 1_{D^c}χ ≠ 0 if χ ≠ 0: otherwise the equation at the points next to D shows that |χ| is constant along D. Suppose u is an eigenvalue of H^{(u)}\_{θ₁} for a set of θ₁ ∈ [0,1] of positive measure. Then there is n(u) ∈ ℤ² such that X_u(θ₁) := 1_{D^c}P_u(θ₁)δ_{n(u)} is different from 0 on a set of θ₁ of positive measure. (P_u(θ₁) is measurable in θ₁, being a strong limit of averages of e^{−iT(H−u)}.) The functions X_u for different u are nonzero and pairwise orthogonal in the separable space L²([0,1];ℓ²(ℤ²)). So there are only countably many such u. ∎

*What it gives and what not.*
- It covers every λ > 0 and every m > 0 and contradicts (24.1) for q > 1. For φ ≡ ½ (k = 0) it applies to every ω; by Fubini's theorem, for a.e. u the moments are unbounded for a.e. (ω,θ₁).
- A countable exceptional set of u is really needed: for f = 0, φ ≡ ½ and large λ the number u = 0 is an (infinitely degenerate) eigenvalue, and (24.1) is true for a.e. θ₁ (see the example in F1).
- For fixed T the partial sums of the moments are continuous in φ. So for such u, θ₁ the suprema tend to ∞ as φ → ½: at fixed λ the bounds in Theorem 5 cannot be uniform in η, for any m > 0.
- It does not show that the spectrum is not pure point, and it does not decide whether λ₀ must depend on η for m ≤ 2.

**The case f = 0: eigenfunctions without exponential decay.** Let φ ≡ ½, f = 0, λ ≥ λ₁(c₀), ω ∈ DC(c₀) and t = θ₁ ∈ 𝒟 (a.e. θ₁). By 3.1, h(t+½) = −𝖯h(t)𝖯 with (𝖯ψ)(n) = (−1)^nψ(n). So H(ψ_a⊗𝖯ψ_a) = 0 for all a ∈ ℤ, where (ψ_a) is the basis of Lemma 3.2. The function χ = Σ_a(1+|a|)^{−1}ψ_a⊗𝖯ψ_a is in ℓ²(ℤ²) and Hχ = 0. It does not decay exponentially: otherwise (1+|a|)^{−1} = ⟨ψ_a⊗𝖯ψ_a,χ⟩ would be exponentially small in |a| by (3.10). So for φ ≡ ½ the statement of Theorem 1(c) on all *eigenfunctions* is false for f = 0, for a.e. θ₁.

## 7. What was controlled line by line

Every inequality of 9.0–9.7, 10, 11.1–11.5, 24.2–24.5 was recomputed with the exact statements of 3.x–8.2 at hand. Use of the earlier statements:
- Section 9: Lemma 3.2, (3.7), (3.9), (3.11), Lemma 3.3 (for |a−p/2| ≤ k: κ_a ≥ ck^{−1.01}); Lemma 7.3 with M = m₀, W_k, E = 0, t = t_\*, j = p; (L)\_{M̃} with W_k and E; (6.1) in the version for arbitrary u ∈ ℓ²(ℤ²) (proof identical); Lemmas 8.1, 8.2 with all hypotheses satisfied.
- Section 10: Lemma 5.1 with M = m₀, κ ≥ cN^{−1.01} ≥ e^{−6γ₃m₀}, shift |s| ≤ ρ² ≤ e^{−5γ₃m₀}; Lemma 6.2 on ≤ 22N intervals; Lemma 6.3 with ε′ = ε (both M₀ and m₀, M₁ lie in [N^ε,2N^{0.03}]); Lemma 7.1 at M̃ and M₁; Lemma 7.4(ii) with M = M₀, 2e^{−M₀^{1/5}} ≤ 𝔬 = ρ² ≤ e^{−M₀^{σ₀}}.
- Section 11: Proposition 5.2 with 1/5 ≤ |e₁| ≤ 5 or ¼ ≤ max|e_i| ≤ 4, 𝔬 = δ′/2; Lemmas 7.3, 7.4(i) at M₀ and at M_♯ = ⌈N^{6ε}⌉; σC₄ = σ²/(24ε) ≥ 4.16, 6εC₄ = σ/4, M̃ ≤ C(log𝖶)^{1/2}.
- Section 24: the same with 𝖶_N, δ′\_N.

All are used exactly as stated. I found no constant that is used before it is chosen and no hidden genericity assumption.

## 8. Numerical experiments (own code; not a proof)

The programs `cross.py`, `run1.py`–`run11.py` and their outputs are in `checks/main-audit-b`. Double precision, except `run11.py` (256-bit ball arithmetic).

**Model of the crossing.** Box |n_i−p/2| ≤ 9…12 (symmetric, so (9.3) is exact), ω = (√5−1)/2, λ = 10 and 20, φ = 0.2137, 0, 0.377, p = 0, 1, interactions on up to five diagonals with |f|/λ up to 1.5, also of size 10⁻³ and 10⁻¹², E near 0 and at and near all f(k)/λ.
- (9.3), (9.8) hold to rounding (5·10⁻¹⁵; 3·10⁻⁷⁶ in high precision). ‖WΦ_a‖ decays as in (9.6).
- With all hypotheses of 9.4(b) checked (`run10`): the eigenvalues of sgn(E)𝖬(u) increase at 0.97–0.99 times |E|/u² (text: at least ½); ‖(ℛ/u)′‖u²/|E| ≤ 0.025 (text: ¼); the number of real zeros of g equals the winding number of g and dim 𝖥_f in all 8 cases; all sign changes on one side have the same direction.
- 0 ≤ n_T−n_T̂ ≤ 𝗋 always; (8.1) held with defect 0 in all examples (allowed 2𝗋).
- With q larger than u_\*² (hypothesis violated on purpose) the monotonicity fails.
- The measure of {|s| ≤ 0.05 : ‖(H(s)−E)^{−1}‖ > 1/δ} is between 8δ and 100δ for δ = 10⁻³,…,10⁻⁶, for all energies tried (E = 0, ±small, f(k)/λ, f(k)/λ+10⁻³, f(k)/λ−10⁻⁵, also for tiny f). No flat branch, neither at 0 nor at f(k). This agrees with Proposition 9.1, which claims much less.
- Lemma 8.1: 400 random admissible pairs (f,g) with clusters and multiple zeros; the constant needed was at most 0.18 (lemma: 200). The formula and the measure in 5.2 above: 2000 random trials, no deviation.

**High precision (`run11`).** Box 21×21 (dimension 441), 256-bit ball arithmetic; the signs of all pivots in the counts of negative eigenvalues are certified. Far flat modes: |a−p/2| > 7. Three models, all with p = 0: A (λ = 10, φ = 0.2137, f/λ = 0.9, −0.5, 0.4 at k = 0, 1, −1), B (the same with f/λ = 10⁻¹², −2·10⁻¹² at k = 0, 1), C (λ = 20, φ = 0, f/λ = 1.5, 0.7, 0.7 at k = 0, 1, −1). Here "rate" is the smallest increase of an ordered eigenvalue of ς𝖬 between neighbouring grid points, in units of the increase of −|E|/u (text: at least ½). The numbers of real zeros are given for u > 0 and u < 0, the winding numbers on |u| = u_\*.

| Model, E | 𝗋 | dim 𝖥_f | q | u_\* | rate | zeros of g: real; winding | n_T−n_T̂ | zeros of f: real; winding |
|---|---|---|---|---|---|---|---|---|
| A, 10⁻¹⁰ | 15 | 7 | 5.6·10⁻¹¹ | 1.0·10⁻⁵ | 0.9997 | 4+3; 7 | 4 to 8 | 9+9; 18 |
| A, −10⁻¹³ | 15 | 7 | 5.6·10⁻¹¹ | 3.2·10⁻⁷ | 1.0000 | 3+4; 7 | 2 to 6 | 9+7; 16 |
| B, −10⁻²⁰ | 16 | 7 | 7.7·10⁻²³ | 1.0·10⁻¹⁰ | 1.0000 | 3+4; 7 | 4 to 9 | 11+10; 21 |
| C, 10⁻¹¹ | 10 | 8 | 2.5·10⁻¹⁴ | 2.3·10⁻⁶ | 0.9999 | 4+4; 8 | 4 to 10 | 8+10; 18 |

So all zeros of g are real and their number is dim 𝖥_f, as 9.4(b) says. On each side all sign changes of 𝖲̂ have the same direction (opposite for E > 0 and E < 0). The defect in (8.1) is 0 in all four cases; allowed are 𝗋 on each side. In model C the bound n_T−n_T̂ ≤ 𝗋 is attained. In the second row the hypothesis "q small compared with u_\*²" is not satisfied; the conclusions hold there nevertheless.
Case |E| < e^{−K}: for E = 0 and E = 10⁻⁴⁰ and real u, 10⁻⁹ ≤ |u| ≤ 10⁻³, I found ‖𝖲̂(u)⁻¹‖·|u|g_min ≤ 0.27 in all three models (text: at most 2), and T(u) was invertible at all grid points.

**Full boxes** (29×29, λ = 20, 40, three values of φ, 6 pairs (ω,θ₁) each, 2166 eigenvectors each): for φ = 0.2137 and 0.377 all eigenvectors with centre away from the boundary decay at a rate ≥ 1.32 (log λ = 3.0 and 3.7), also near E = 0 (≥ 1.52) and near f(0)/λ, f(2)/λ (≥ 1.67). For φ = 0 the exchange symmetry produces eigenvectors with two mirror centres (622 of 2166). This is not a counterexample: C_ψ depends on ψ, and the counts of bad sites need no separation of bad sites.
**Remark (3):** the antidiagonal function has ‖Hψ‖ = 4·10⁻¹⁵ if f vanishes on k ≡ p mod 2, and 1.5 = f(0)/λ otherwise. Correct as stated.
**Section 6 above:** the conservation law Σ_{l∈D}ψ(l)g_T(l) = ψ(n) holds to 10⁻¹² until the packet reaches the boundary of the box.

## 9. Literature search (30 December 2026)

arXiv (keywords "two interacting", "multi-particle", "several particles" with "quasi-periodic", "almost Mathieu", "Harper"; author lists of Kachkovskiy, Jitomirskaya, Liu, Shi, Zhang, Cao, Ge, Chulaevsky, Takase, Bourgain), the citation lists of BK in Semantic Scholar (26) and OpenCitations (17), Crossref, and the two papers of Chulaevsky at the journal. No paper treats the energies excluded in BK, Theorem 2.3. The joint work of Bourgain, Jitomirskaya and Kachkovskiy announced by BK is not on arXiv; by the announcement it concerns energies near u ≫ λ outside of the non-interacting spectrum. Additions to 12.4: see F3, F4.

## 10. Limits of this audit

Not checked: P411 and P412 (Section 6 above replaces the only place in my part where a result of P412 is used for a claim about Theorem 5; Remarks (2), (5) in 1.2 and 12.3(2) still use P412, Theorem 1); (Q1)–(Q4) and Sections 1–5, which I took as given; Part II, except that I read it once; the numerical programs of the author. No explicit value of λ₀ exists, and the scales are astronomically large (for instance K₁ = 10¹⁰), so no numerical experiment can test the theorem itself.

## 11. Comparison with other reports and with later versions (done after the draft)

The verdicts, the findings F1–F7 and the proofs in Sections 5 and 6 (without the case f = 0) were fixed in a complete draft of this report. After that I opened the reports of two AI agents who had read earlier drafts of my part (these reports are not published), the beginnings of the reports of the other readers, `AUDIT-D.md`, the author's list of changes, and version 3 of the text (sha256 8c5590d4…).

- *The two readers* read drafts of Sections 7–12 and 24. They report no gap and no error in a proof; their points on my part are repaired in version 1 (I looked up each place), except the one that is now F8. `AUDIT-D.md` gives the same argument as my Section 6 for all v of type II.
- *What I had missed:* F8. The verdict on 12.5 changed from VALID to VALID WITH MINOR FIXES. Nothing else changed.
- *What I did not find in the other reports:* the main point of F1 (another reader had criticized an earlier wording of the same sentence, for another reason), F2, F5.
- After the comparison I read Sections 5–11 and 24 (cosine) once more from the text, without my notes, and recomputed every step; I also checked Sections 5 and 6 of this report again. No new point.
- *State of version 3 with respect to my findings:* F8 is repaired. F1, F2, F3, F5, F6, F7 are still open there. F4 is half open: Cao, Shi, Zhang are cited in 22.6 for a tool, but 12.4 does not say that theirs is the nearest general result. The changes of versions 2 and 3 in Sections 0–12 and 24.1 contain no new error; the new end of 12.3(2) is better than the old one, which suggested more than the numerical observation shows. [Added for the publication: the published version is version 4. All findings F1 to F8 are carried out there.]
