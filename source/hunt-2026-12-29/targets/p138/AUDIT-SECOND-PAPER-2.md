*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026, that had no part in writing the paper `papers/p138-invariant-measure-nls-circle-second-proof.tex`. The part of this auditor: Sections 2 and 8 to 12 line by line; it also checked Sections 3 to 7 line by line and read the rest. The report is about the version of the paper before the corrections (29 pages, sha256 of the .tex `583d2126f8d5aac95a57329f167e38f20163a1fe1e3f7ae6f004ce92b511bfdc`); line numbers refer to that version. The findings F1, F2, F3, F5, F6, F8 and F9 are carried out in the published version; F4 and F7 ask for no change. The second derivations in Part 11 are not repeated in the paper. The programs are in `checks/second-paper-audit-2/`. No human has checked the paper or this report. sha256 of the original report: `c3ad1dfcddf58e18717f9ad4f977bd532b917a822909d820b3187a160c9ad9ec`.*

# Audit 2 of the paper "An invariant measure on smooth functions for the nonlinear Schrödinger equation on the circle: a proof without invariant tori"

Object: `p138-invariant-measure-nls-circle-second-proof.tex`, the version before the corrections, 29 pages, 1299 lines, sha256 `583d2126f8d5aac95a57329f167e38f20163a1fe1e3f7ae6f004ce92b511bfdc`. Date: 31 December 2026. "l." means the line of the .tex, and numbers of formulas are those of the pdf. "Section" always means a section of the paper, "Part" a part of this report.

My part: Section 2, Sections 8 to 11 and Section 12 with Theorem 2, line by line. These sections rest on Sections 3 to 7, so I checked those line by line as well. Section 1, Section 13, the appendix and the provenance I read as a reader.

Method: three complete passes through Sections 2 to 12, a fourth reading when I compared this report with the text, and at the end a fifth complete reading of the whole .tex, again with all estimates. I derived Theorem 2 myself before I read Section 12. I opened the public notes and the three older audits only after my verdict was written down (Part 13). The auditor is an AI agent.

## Part 1. Verdict

**The paper as a whole: VALID.** I found no gap, no wrong inequality, no constant that is used before it is chosen, and no hidden dependence on N, T, κ, on the step i, on the centre ξ or on a mode.

**Theorem 2 and Section 12, which were not in the text that was audited earlier: VALID.**

There are nine findings. All of them are remarks on wording or optional. None is needed for the correctness.

| Statement | l. | Verdict | The constants depend on |
|---|---|---|---|
| Theorem 1 | 107 | VALID | λ\_\*(f,θ) |
| Theorem 2 (a), (b) | 121 | VALID | λ\_\*(f,θ,δ) |
| Remarks (1) to (3) after Theorem 2 | 132 | VALID | – |
| Lemma 2.1 (a), (b), (c) | 217 | VALID | δ\_0(f) |
| Proposition 2.2 | 244 | VALID | only α, β, γ |
| Proposition 2.3 (= (1.4)) | 285 | VALID; 3/4 is proved in place of 1/4 | λ\_\*(f,θ); uniform in N, T |
| Lemma 3.1, (3.6) | 318, 350 | VALID | C(f) |
| Lemma 4.1 (a) to (f) | 383 | VALID | large λ\_0 by θ only |
| Lemma 5.1 | 422 | VALID | absolute; equality 2.2 |
| Lemma 5.2 (a) to (e) | 433 | VALID | C\_1(θ), then λ\_0(θ) |
| Remark after Lemma 5.2 | 513 | VALID | – |
| Lemma 6.1 | 559 | VALID | no constant |
| Lemma 6.2 (a), (b) | 595 | VALID | absolute |
| Lemma 6.3 | 637 | VALID | no constant |
| Lemma 7.1 (a), (b) | 663 | VALID | absolute |
| Lemma 7.2 | 699 | VALID | absolute; large λ\_0 by θ |
| Section 8.3, (8.5), (8.6) | 778 | VALID | absolute |
| Proposition 8.1 (A), (B), (C) | 763 | VALID | λ\_0(f,θ); uniform in N, κ, i, ξ |
| Lemma 9.1 | 942 | VALID | λ\_0(f,θ) |
| Lemma 9.2 | 993 | VALID | λ\_0(f,θ); uniform in N, κ, i |
| Lemma 10.1 | 1028 | VALID | λ\_0(θ) |
| Lemma 10.2 | 1059 | VALID | λ\_0(f,θ); uniform in N, κ, i |
| Section 11, Steps 1 to 4 | 1097 | VALID | ε\_1, ε\_2, ε\_3 depend on λ\_0, θ only |
| Section 12 | 1161 | VALID | λ\_0(f,θ,δ) |
| Section 13 (1) to (5) | 1177 | VALID (F3: one word) | – |
| Appendix A (order of the choices, table) | 1196 | VALID, complete | – |

## Part 2. Findings

All are harmless. For F1, F2, F3, F5, F8 and F9 I also proposed exact texts. The file with these changes compiles without errors and has again 29 pages.

* **F1 (l. 791, Section 8.3; cosmetic).** "The functions P, P\_K, F and G are real analytic on 𝒰\_i(ξ)." The reason given after (8.2) covers i ≥ 0 only: for i = −1 a point of 𝒰\_{−1} has y(u) ∈ 𝒴\_{−1} and not y(u) ∈ 𝒴\_{−1}^{1/2}. There is nothing to prove, because for i = −1 all these functions are polynomials. Add "(for i = −1 they are polynomials)".
* **F2 (l. 1131, Section 11, Step 1; cosmetic).** "v\_{i+1} ∈ 𝒰\_{i+1}(ξ|) ⊂ 𝒱\_i(ξ|) by (A) and (8.3)." For i+1 = J the first relation is the claim proved a few lines before. For i+1 \< J it is (A) in the preceding step of the downward induction. Say so.
* **F3 (l. 1179, Section 13 (1); cosmetic).** The computation is for κ ≤ 𝔭\_0 e^{−2λ\_0}. So "Ξ\_0 is empty" should be "Ξ\_0 is empty for these κ". The other κ play no role, because there P\_κ{I ∈ 𝒯} = 0.
* **F4 (l. 1042, (10.3); no change needed).** (10.3) is stated with the factor 2p\_i, and both cases of the proof give 2p\_i^{1/2}.
* **F5 (l. 1255, Provenance; cosmetic).** "all three found the proof valid and no gap": reports A and B give a verdict only for their own parts, report C for the whole proof. Suggested: "They derived the steps again and found no gap, the first two in their parts and the third one in the whole proof."
* **F6 (l. 1259).** The open place for the audits of this paper has to be filled.
* **F7 (l. 285 and (11.8); optional).** Proposition 2.3 is stated with 1/4, and (11.8) proves 3/4. With 3/4 the bound in Theorem 1 would be 8e/5 in place of 8e. In Section 12 the same proof gives a quantitative form for λ\_0 ≥ λ\_\*(f,θ): density ≤ 1 + C/λ\_0, ρ(Y) ≥ 1 − C/λ\_0, and a change of the actions of at most 7e^{−0.1λ\_0}a\_n. The paper need not say this.
* **F8 (l. 153, Section 1.2; cosmetic).** "After i steps the Hamiltonian is h\_i(I)+P\_i." The iteration begins with the step −1, so H\_i arises after i+1 transformations. Write "At the beginning of the step i the Hamiltonian is h\_i(I)+P\_i".
* **F9 (l. 175, Section 1.4; literature, optional).** Theorem 2(b) also covers the integrable equation f(y) = by. There the actions are almost preserved for all times and all small data (Grébert and Kappeler, as quoted in [BP, p. 2]). The first paper [I1] says so, and one sentence here would be fair. I proposed a text, with the bibliography item of [I1].

## Part 3. Order of the choices

f, θ (and δ) → δ\_0(f), κ\_0(f) → σ\_\* = 10^{−5}, the ratio 1.01, φ, B\_i = 2200(i+1)(i+2), all absolute → C\_1(θ), p\_i = ℓ\_i^{C\_1} → λ\_0 → N, T, κ → J(N,T).

* C\_1 is fixed inside the proof of Lemma 5.2 by three conditions on powers of ℓ\_i: |k|+5 ≤ p\_i, #\_i ≤ p\_i, 12q²Q²+1 ≤ p\_i. The exponents depend on θ only. No circle.
* The quantities that depend on i are B\_i, δ\_i = 1/(8(i+2)²), σ\_{i+1}−σ\_i = σ\_\*/((i+1)(i+2)), ϱ\_i, p\_i and #\_i. They are polynomial in i or in ℓ\_i. Either they meet a factor e^{−cℓ\_i} with ℓ\_i = 1.01^i λ\_0, or (δ\_i and σ\_{i+1}−σ\_i) they are compared with each other. So "for large λ\_0 and all i" is legitimate. Example: (8.21) needs 32(i+2)² ≤ e^{0.008ℓ\_i} for all i; the worst step is i = 19, and λ\_0 ≥ 989 is sufficient.
* The only quantity that accumulates in the norms is ϱ\_i ≤ 1/2 + Σe^{−0.08ℓ\_i} ≤ 1. The terms that are not removed are transported with the exact factor e^{−4.4(ℓ\_{i+1}−ℓ\_i)}, without any constant. This is essential, and it is correct.
* J depends on N and T by (11.2). No estimate depends on J.
* The count in Lemma 5.2(d) needs λ\_0 of the order 10^{1500} for θ = 1/100 (confirmed; the worst step is near i = 20100). This is no logical problem.

## Part 4. Section 2

* Lemma 2.1. Σ1/(1+n²) = π coth π \< 4, so ‖u‖\_∞ ≤ 2‖u‖\_{H¹}. The bootstrap needs 17C'δ² \< 3 for δ ≤ 2δ\_0, i.e. 68C'δ\_0² \< 3. The ball of radius 2δ ≤ 1/2 lies in the range of the estimate for 𝖥. (b) Gronwall in H^s for every integer s. (c) Both solutions stay in the ball 4δ\_0, and {𝒩(u(s))} is compact in H¹.
* Proposition 2.2. The sets in (2.3) decrease in T, so ρ\_N{E⁺−E ≤ α} ≥ 1−β. S\_N is closed and invariant and contains the ball δ\_0. G\_Nρ\_N is invariant by Liouville, and Z\_N ≥ e^{−α}(1−β−γ). The densities g\_N are bounded by K uniformly in N. In the weak-\* limit φ(Φ^N\_tΠ\_Nu) converges pointwise on B, and the mass outside B tends to 0 by (2.5). So (2.7) holds for every t and all Borel sets.
* Step 4 (new). The Borel sets of C^∞ are the traces of the Borel sets of H¹, since ‖u−v‖\_{H^s} is a supremum of continuous functions on H¹. X is defined with all t, is a Borel set by rational t and continuity, and Φ\_sX = X. Correct and elementary.
* Theorem 1 from Proposition 2.3: 1−3/4−1/8 = 1/8 gives 8e.

## Part 5. Section 8, the iteration

* **Domains.** For inner n: |u\_n|² ≤ ζ\_n²/4 + y\_n²/4. The sum of y\_n(u)/R\_n is at most 1/100+1/32+1/4 = 0.29125 \< 1/2, with room, so real analyticity on 𝒰\_i(ξ) is clear for i ≥ 0. (8.3): i = −1: 1/100+1/8+small \< 1/2; i ≥ 0: 1/32+1/100+1/32 = 0.0725 \< 1/8.
* **Centres and unions.** 𝒰^-\_{i+1} ⊂ 𝒱\_i, because ξ' ∈ Ξ^-\_{i+1} has its restriction in Ξ\_i. By definition all earlier restrictions are in the earlier Ξ\_{i'}. So every Z^{(i')}, i' \< i, has a series with (7.1) in the frame (i', ξ|). This is exactly what Sections 8.5 and 9 use.
* **Functions on unions.** H\_i, P\_i, Z^{(i)}, F\_i are defined by the decomposition into the characters of the torus action and do not depend on ξ. What depends on ξ (D(k), g\_k, y(u), J\_n) is used only in estimates. F\_i is one vector field on the open set 𝒰\_i, since |g\_k| ≤ D(k)/2 on every 𝒰\_i(ξ), ξ ∈ Ξ\_i. Hence Φ\_{F\_i} is injective on 𝒱\_i, which Section 11 needs.
* **Section 8.3.** The derivative of (h+P−(1−t)P\_K)∘Φ^t\_F is {P−(1−t)P\_K, F}∘Φ^t\_F. Lemma 6.2(a) with the loss δ, then Lemma 6.2(b) with the loss δ and the factor 1+8χ/δ ≤ 1+1/e give together 4χ/δ. The identity G\_t = G∘Φ^t\_F: t ↦ G(Φ^t\_F(u)) is analytic near [−1,1], since the orbit stays in 𝒰\_i(ξ). Its Taylor series at 0 converges for |t| \< 4, since y(u) ∈ 𝒴\_i^{1/2} ⊂ 𝒴\_i^{2δ}. The identity theorem gives the claim. Correct, also for i = −1, where 2δ = 1/2 and u ∈ 𝒱\_{−1}.
* **Step i = −1, (8.8), (8.9).** {h\_{−1},F\_{−1}} = −Q\_K with the sign convention (3.1): checked by hand and by exact computation. F\_{−1} is real. ⟨n\_1(k)⟩ ≤ p\_0|k·n²| in both cases (|k·n²| ≥ 2, or |k·n²| ≥ |n\_1|). ‖F\_{−1}‖\~ ≤ p\_0‖Q‖, because each weight t̃\_ν is at most ⟨n\_1(k)⟩. The part Q\_4 has four legs with the unit e^{−(1.1+11σ\_\*)λ\_0}, so it is of the size e^{−4.40044λ\_0}. The gap 44σ\_\* only has to beat a constant C(f).
* **New frequencies.** (8.11) at the point (ξ,0): the coordinates X\*\_n = ξ\_n for n ∈ In\_i∖In\_{i'} satisfy the hypothesis of Lemma 7.1(b) with w\_n = (ζ\_n/R\_n^{(i')})². (8.14): the part −b\_κΣk\_lJ\_l gives 2|b\_κ||k|e^{−2.08ℓ\_i}. The part from Z^{(i')} is Lemma 7.2, whose hypothesis ν ≠ l follows from k\_ν = 0.
* **(8.16) to (8.20).** |k| = 4 is never resonant. For ⟨n\_1(k)⟩ > p\_i the correction |k|e^{−λ\_0} is at most |k·n²|/2. In (8.20) the factor ⟨n\_1(k)⟩ from the weight t̃\_ν is paid by (8.17). D\_i(A(D−γ)^{−1}) ≤ 4D\_iA/D.
* **Flow.** Inner modes: 1/2+1/4 = 3/4 of ς\_i. Outer modes: 1/8+1/16 = 3/16 \< 1/4. So the orbit stays in a compact subset of 𝒰\_i(ξ).
* **Remainder in the units of the next step, (8.21).** Two mechanisms, both correct. (i) k ∉ K\_i: S\_n ≥ |k\_n| and Lemma 5.1 give the exact factor e^{−4.4(ℓ\_{i+1}−ℓ\_i)}. (ii) 𝓡\_i: 𝒴\_{i+1} ⊂ 𝒴\_i^{2δ\_i}, because 2(σ\_{i+1}−σ\_i)λ\_0 ≥ 2/((i+1)(i+2)) for σ\_\*λ\_0 ≥ 1, e^{−x} ≤ 1−x/2, and 1/((i+1)(i+2)) ≥ 2δ\_i. Then −4.53 \< −0.08−4.444.
* **No circle.** (B) and (C) up to i → ω\_i, Ξ\_i, F\_i → flow, (A) → 𝓡\_i → Z^{(i)}, h\_{i+1}, P\_{i+1}. Section 8.5 uses only Z^{(i')} with i' \< i.

**All inequalities between exponents** (units ℓ\_i; exact rational arithmetic, `exact_scales.py`; Lemma 4.1 at all break points of the piecewise linear functions for i \< 80, i'−i ≤ 200; the last column says which factor the gap has to beat for large λ\_0).

| Place | Inequality | Gap | Has to beat |
|---|---|---|---|
| Lemma 4.1(a) | 0.4+2σ\_\* = 0.40002; 0.55+11σ\_\* = 0.55011 \< 0.5502 | 9·10^{−5} | nothing |
| Lemma 4.1(b) | 1.04+18.4σ\_\* = 1.040184 \< 1.0402; min τ/ℓ\_i = 0.0198172 | 1.6·10^{−5} | nothing |
| Lemma 4.1(b) | 22/30+0.0046 \< 0.74 \< 1.06 | 0.32 | nothing |
| Lemma 4.1(c) | υ/ℓ\_i between 1.04 and 1.10022 \< 1.1004 | 1.8·10^{−4} | nothing |
| Lemma 4.1(d) | min(υ\_{i'}−υ\_i)/ℓ\_i = 0.0073333 > 0.007 | 3.3·10^{−4} | nothing |
| Lemma 4.1(e) | 0.2−4σ\_\* = 0.19996 > 0.1999 | 6·10^{−5} | nothing |
| Lemma 5.1 | 6·11/30 = 4·11/20 = 2200σ\_\*·100 = 2.2 | equality | nothing |
| (B), i = 0 | −4.8 \< −4.4; −4.40044 \< −4.4 | 0.4; 0.00044 | 𝔭\_0; C(f) |
| (C), i' = −1 | −4.8 \< −4.7 | 0.1 | C p\_0 |
| (8.11) | −4.53+2.2008 = −2.3292 \< −2.32; i' = −1: −3.1 | 0.0092 | 8 |
| (8.12) | −2 \< −1; −2.32 \< −1 | ≥ 1 | 𝔭\_0 |
| (8.13) | −4.53+4.4016 = −0.1284 \< −0.12; i' = −1: −1.5 | 0.0084 | nothing |
| (8.14) | −2.08 \< −2.07 \< −2.06 | 0.01; 0.01 | 𝔭\_i; 2 |
| (8.20) | 2.06−4.4 = −2.34 \< −2.339 | 0.001 | 4p\_i |
| Section 8.7 | −2.339 \< −2.12; 2.2008−2.339 = −0.1382 \< 0 | 0.219; 0.138 | 64#\_i⁴; 16 |
| χ\_i ≤ δ\_i/(8e) | −0.1382 \< −0.138 \< 0 | 0.0002; 0.138 | nothing; 64e(i+2)² |
| (8.21) | −4.4−0.138 = −4.538 \< −4.53 | 0.008 | 32(i+2)² |
| (B) for i+1 | −4.53 \< −0.08−4.4·1.01 = −4.524 | 0.006 | nothing |
| (9.1) | −0.12 \< −0.11; −2.32+2.12 = −0.2 \< −0.11 | 0.01; 0.09 | 9·2⁹; 256#⁴ |
| Lemma 9.2 | 2.02−2.06 = −0.04 \< −0.038; −0.032 \< −0.03 | 0.002; 0.002 | 𝔭\_i; nothing |
| (10.4) | 2^{0.01}−1 = 0.0069556 \< 0.007 \< 0.01 | 4·10^{−5} | nothing |
| Lemma 10.2 | −0.22 \< −0.2; −0.1392 \< −0.1; −2.1992 \< −2.199; −1.6 \< −0.1 | ≥ 0.0002 | 𝔭\_i |
| Section 11 | −2.2 \< −2.12; −4.4 \< −2.2; e^{−0.1}(1−1/8−1/100) = 0.78268 > 3/4 | 0.08; 2.2; 0.03 | 16#\_J⁴/100; (N,T); nothing |

The tiny gaps come from rounding and are not critical. The scheme has real room: with a divisor exponent γ in place of 2.06 it closes for all γ in (2.026, 2.08); see Part 11.1. I found no use of (1.6) that is missing in the table of the paper.

## Part 6. Section 9

* **Lemma 9.1.** The perturbation is compared with |k\_low|₂² and not with 1. This is necessary, because |k|₂ is not bounded in i, while the terms e^{−0.11ℓ\_{i'}} with small i' do not decrease in i. 36Σe^{−0.11ℓ\_{i'}} ≤ |b|/4 and 0.9−0.25 ≥ 1/2.
  * Case (a): the whole segment lies in 𝒱\_{i'}(ξ|), only ξ| ∈ Ξ\_{i'} is used, and one power series represents Z^{(i')} there, also at the other end point. The hypothesis of Lemma 7.1(b) holds with w\_n = 1/(64#³), and Σw\_n^{1/2} ≤ 1/(8√8)+1/100 \< 1/8.
  * Schur's test with ⟨n⟩^{−1/2} gives 4+4 = 8 (numerically 6.28 for |n| ≤ 4000).
  * Case (b): (8.11) at both points, each with its own centre in Ξ\_{i'}. Σ⟨l⟩^{−2} = π²/3−1 \< 4. The factor 4|t||d|₂/ς\_{i'} > 1 is inserted, and 4·4·16 = 256.
* **Conditional laws.** The density on the simplex is const·e^{−ΣI\_n/a\_n}, Σd\_n = 0 and d ≠ 0. On a segment the density of t is at most |s|+1/L. 𝔅\_k meets a segment in an interval of t of the length at most 4e^{−2.06ℓ\_i}/|b|, because for both points the restriction is in Ξ\_i^-.
* **Lemma 9.2.** |s| ≤ p\_ie^{2.02ℓ\_i} and 1/L ≤ λ\_0p\_i³e^{2.02ℓ\_i}. The new lower bound λ\_0^{−1}⟨n⟩^{−2}a\_n of the actions is used only here. It costs a factor λ\_0 ≤ ℓ\_i, which is absorbed in 𝔭\_i. It is needed for ε\_3 → 0 in Theorem 2.
* **Sum over k, uniform in N.** Only the k with |k| ≥ 6 and ⟨n\_1(k)⟩ ≤ p\_i need a condition, by Lemma 5.2(b). Their number is counted over all integer vectors on {⟨n⟩ ≤ p\_i}, so N does not enter: e^{(0.006−0.038)ℓ\_i} ≤ e^{−0.03ℓ\_i}.
* The auxiliary mode n\_0 of d lies in Λ. If n\_0 > N, then k = k\_low and s = 0. Correct.

## Part 7. Section 10

* **Typical points.** (10.1) gives |u\_n| ≤ y\*\_n and |J\_n| ≤ e^{−2τ\_n}(y\*\_n)², and y\* ∈ 𝒴\_i. So |P(u)| ≤ [P]\(y\*).
* **Lemma 10.1.** The test point is ŷ\_n = R\_n/4, ŷ\_l = e^{0.01λ\_l}y\*\_l. One factor y\_n and one factor y\_{n'} are split off, where n' has the largest |n'| among the remaining factors. (10.4) follows from the momentum and from (x+y)^θ ≤ x^θ+(2^θ−1)y^θ, x ≥ y. The rest pays, because 0.007 \< 0.01. If n occurs again in the rest, then 4ϖ\_n ≤ e^{−0.01λ\_n}. (10.3) holds in both cases λ\_{n'} ≤ λ\_n and λ\_{n'} > λ\_n.
* **θ ≤ 1/100 is used only in (10.4).** I checked the other places: θ \< 1/2 is sufficient there (Σ⟨w⟩^{2θ−2} \< ∞ and qQ ≤ X^{1/2} ≤ X^{1−θ}). The statement in Section 13 (4) is right.
* **Lemma 10.2, actions.** 1/D(k) ≤ p\_ie^{2.06ℓ\_i}/⟨n⟩ for k\_n ≠ 0. The factor 1/⟨n⟩ cancels ⟨n⟩ in ζ\_n² (inner modes) and gives λ\_n/⟨n⟩ ≤ λ\_0+1 (outer modes). 4η\_i(n) = 2.12ℓ\_i−2τ\_n gives the factor e^{−2τ\_n} that is needed for the inner modes.
* **Lemma 10.2, E.** For ⟨w⟩ > p\_i the divisor cancels completely against Lemma 5.2(c), a\_w cancels against ϖ\_w², and Σ\_wλ\_w⟨w⟩^{θ−2} ≤ C(λ\_0+1), independent of N. For ⟨w⟩ ≤ p\_i there are at most 2p\_i modes w, and 1/a\_n ≤ 1/a\_w. For i = −1 the same holds with e^{(1.6−3.2)λ\_0}.
* The bounds hold at each time at which the point is typical. Nothing about the future is used.

## Part 8. Section 11

* **Step 1, sum over all modes.** The change of E is not estimated by the sum of |ΔI\_n|/a\_n, which is not bounded uniformly in N. It is |∫(dE/ds)ds| ≤ e^{−0.1ℓ\_i} for each step, in total ε\_1.
* **Modes that are inner only from some step on.** The induction runs downward from i = J, where all modes are inner. For n ∈ In\_i: b\_i(n) ≤ (1/100+Σe^{−0.2ℓ\_j})e^{−2τ\_n^{(i)}}, because τ\_n^{(j)} ≥ τ\_n^{(i)} for j ≥ i. For n ∉ In\_i only I\_n ≤ 11λ\_na\_n is required, and b\_i(n) ≤ 1/2. So every point on the orbits is typical. The continuity argument (strict inequality for s \< 1, finitely many modes) is correct.
* **Modes with very small actions.** All estimates of Step 1 are multiples of a\_n. No lower bound of the action is used.
* **Step 2.** v(t) satisfies (11.3) with the same ξ, so Step 1 applies at each time t. The time T enters only through (11.2). M is preserved by Ψ and by H\_J, so (3.6) applies.
* **Step 3.** Ψ is injective and preserves the Lebesgue measure and M, hence m\_κ. P\_κ(K\_κ) ≥ e^{−ε\_1}P\_κ{I ∈ Ξ\_J}. The induction I|\_{In\_i} ∈ Ξ\_i for i = 0,…,J is correct.
* **Step 4.** The set A\_{N,T} does not depend on κ or J. For each single κ ≤ κ\_0 the bound (11.7) holds. It is integrated against the law of M, and no choice of κ is made. The result is ≥ 0.7827 for all N and T.

## Part 9. Theorem 2 and Section 12

My own derivation, made before I read Section 12. On A\_{N,T} the changes of E and of all I\_n/a\_n are at most η := 2ε\_1+e^{−2.2λ\_0} for |t| ≤ T, and ρ\_N(A\_{N,T}) ≥ e^{−ε\_1}(1−ε\_2−ε\_3). The numbers ε\_1 = O(e^{−0.1λ\_0}), ε\_2 = O(e^{−0.03λ\_0}) and ε\_3 = O(1/λ\_0) depend on λ\_0 and θ only, not on N, T, κ, J. Intersect over T: A'\_N is closed and has the same bound. (a) Proposition 2.2 with small α, β, γ gives the density e^α/(1−β−γ) → 1. (b) For u\_0 with Π\_Nu\_0 ∈ A'\_N for infinitely many N, pass to the limit in |v\_{N,n}(t)|² for fixed n and t by Lemma 2.1(c). The set of these u\_0 is a limsup of sets, and its measure is at least the limsup of the measures. This is exactly the proof in Section 12.

Checked in the text:

* e^x ≤ 1+x+x² ≤ (1+8x)(1−2x) for 0 ≤ x ≤ 1/8: the difference in the second step is 5x−17x² ≥ 0 for x ≤ 5/17. So g ≤ 1+8δ' = 1+δ.
* |μ(A)−ρ(A)| ≤ δ: ∫\_A(g−1)dρ ≤ δ, and the complement gives the other sign.
* ρ(Y\_N) ≥ 1−2δ', because ρ\_N is the image of ρ under Π\_N. ρ(⋃\_{N≥m}Y\_N) ≥ ρ(Y\_m) ≥ 1−2δ' for every m, so ρ(Y) ≥ 1−2δ' = 1−δ/4.
* "For all n and all t": the infinitely many N depend on u\_0 only, A'\_N contains the condition for all t ∈ ℝ and all |n| ≤ N, and δ' does not depend on n, t, N.
* Existence, uniqueness and smoothness on Y: Lemma 2.1(a), (b) with δ = 2δ\_0.
* The lower bound λ\_0^{−1}⟨n⟩^{−2}a\_n is what makes ε\_3 → 0. With a fixed constant in place of λ\_0^{−1}, Theorem 2 would not follow from this proof.
* The sentence on Theorem 2 in the abstract is not stronger than what is proved.

## Part 10. Attempts to break the scheme, and numerical tests

Numerical evidence is not proof. The verdict rests on the derivations.

**One resonant and one nonresonant monomial through the steps −1, 0, 1** (`two_steps.py`: modes |n| ≤ 2, f(y) = y+y², θ = 1/100, λ\_0 = 2000, random typical centre, all monomials, leading orders of the Lie series). Logarithms in units ℓ\_i:

| Quantity | Computed | Bound in the paper |
|---|---|---|
| ‖P\_{−1}‖ | −3.198 | −3.2 (up to a constant) |
| ‖𝓡\_{−1}+P^♯‖ | −4.797 | −4.8 (up to C p\_0) |
| ‖P\_0‖\_0 | −4.802 | −4.4 |
| divisor of k\* = 2e\_{−1}+e\_2−2e\_1−e\_{−2} at step 0 | −2.0005 | > −2.06 |
| ‖F\_0‖\_0 | −2.801 | −2.339 |
| change of I\_n/a\_n along F\_{−1}, F\_0 | −1.988, −1.982 | −0.1, −0.72 |
| change of E along F\_{−1}, F\_0 | −1.988, −3.977 | −0.1, −0.1 |
| ‖𝓡\_0‖ | −5.604 | −4.53 |
| gradient of Z^{(0)} | −6.002 | −2.32 |
| ‖P\_1‖\_1 | −5.553 | −4.4 |
| divisor of k\* at step 1 | −1.981 | > −2.06 |
| ‖F\_1‖\_1 | −3.573 | −2.339 |
| change of I\_n/a\_n, of E along F\_1 | −3.93, −5.91 | −0.74, −0.1 |

* Resonant: k\* has k·n² = 0. It appears in P\_0 with the coefficient 7/2 and is not touched at the step −1. Its divisor is moved only by the actions, −b(2ξ\_{−1}+ξ\_2−2ξ\_1−ξ\_{−2})+…, of the size e^{−2λ\_0}, above the threshold e^{−2.06λ\_0}. It is removed at the step 0.
* Nonresonant: e\_1+e\_{−1}−2e\_0 has k·n² = 2. It is removed at the step −1. Its brackets give sextic terms.
* Nothing in the scheme is violated. Five low modes leave a large reserve. The size e^{−4.4ℓ\_i} and the full price e^{2.2008ℓ\_i} of a bracket occur only for modes with λ\_n ≥ 5.5ℓ\_i, which this example does not contain. They are tested by hand below.

**Attempts that failed to break it**

* Four far legs, e\_m+e\_{m+3}−e\_{m+1}−e\_{m+2}: k·n² = 4 for all m, no gain. These terms are never removed, and Lemma 5.1 is an equality exactly there. Correct.
* Three far legs, also with nearly opposite large modes or with one much smaller far leg: T ≥ X in all cases, and (5.4) holds.
* Two-mode direction d = e\_a−e\_{n\_0} in Lemma 9.1: it would not be uniform in i. The paper uses the right vector.
* A monomial with one high leg and low partners: the momentum needs very many low legs, and they are paid by the factors e^{−0.01λ\_l} in Lemma 10.1.
* A second factor I\_ν without u\_ν (weight ⟨ν⟩): it appears only through brackets with F, whose weight t̃\_ν is paid by the large divisor. The re-expansion in Lemma 6.3 needs ⟨n⟩ξ\_n ≤ ζ\_n²/4, and ζ\_n contains the factor ⟨n⟩^{1/2} for this reason.
* Points with I\_l = 0: ∂\_{I\_l} is the derivative of the power series, and it is the same for all centres, because the series agree on a relatively open set of actions.
* Small N: N = 1 has k·n² ≠ 0 for all k ≠ 0. For n\_0 > N see Part 6.

**Programs** (all in `checks/second-paper-audit-2/`, with their outputs)

* `normalform5.py` (exact): Lemma 3.1, (3.4), b\_κ = b+6cκ, the homological equation at the step −1.
* `integrable_check.py` (exact): for the cubic equation the coefficient of the resonant sextic monomial k\* in P\_0 is 1/2 for N = 2 and exactly 0 for N = 3,…,8, as the integrability of the full equation requires. This checks signs and combinatorial factors independently.
* `lemma52.py`, `pairing.py`: Lemma 5.2(b), (c) with the true θ = 1/100 and integers with up to about 3000 digits. The quotient of the two sides of (5.4) is at most 0.01 (allowed 7).
* `majorants.py` (exact): Lemma 6.1 in 1500 random frames holds with the order in z and fails 2085 times with the order in y. The warning after (6.3) is right. Lemma 6.3: 4410 comparisons.
* `lemmas62_72.py`: Lemma 6.2(a), (b) and the stronger form in Part 11.1 on 150 random pairs (F, G) with exact brackets: no violation (worst quotients 0.16, 0.74, 0.43). The coefficientwise claim in the proof of Lemma 7.2 holds in 18649 comparisons with ν ≠ l and fails 3452 times for ν = l, as the paper says.
* `lemmas7_10.py`: Lemma 7.1, (9.2), (10.3), (10.4): no violation.
* `uniform_i.py`: conditions of the type "for large λ\_0 and all i". For those without a power p\_i the worst step is i ≤ 19, for those with p\_i it is i = 0. (The count in Lemma 5.2(d) is a separate matter, see Part 3.)
* `energy_sum.py`: at the first step |dE/ds| stays bounded for N = 5,…,160, while Σ|dI\_n/ds|/a\_n grows. This is the effect behind Lemma 5.2(c).
* `flow_test.py`, `mc_test.py`: direct integration of the truncated equation, f(y) = y+y², with moderate λ\_0. For θ = 0.45, λ\_0 = 2.5 and one sequence of Gaussian variables, sup\_{0≤t≤60}(E−E(0)) is 0.036 to 0.039 for N = 4, 8, 16, 32, 64, while E(0) grows from 7 to 131. For 200 random initial values, θ = 0.45 and 0.01, N = 4, 8, 16 (times up to 60, for N = 16 up to 30), the supremum is ≤ 1 in all cases with λ\_0 = 2 or 3; its median at λ\_0 = 3 is 0.002 to 0.005, of the order e^{−2λ\_0}. For λ\_0 = 1 this fails for a large part of the data (for θ = 0.01 and N = 16 for 77 percent), as one expects: the theorem is a statement for large λ\_0.

## Part 11. Second derivations of the two most critical steps

### 11.1 The step from P\_i to P\_{i+1}

*Lie series by a flow of majorants.* This replaces the iterated bracket in Lemma 6.2(b). Let G have a finite norm on 𝒴\_i^{δ'}, g = [G]^ν, V\_n = e^{2τ\_n}∂\_{y\_n}[F]^{\~ν}, and χ ≤ δ/2. By Lemma 6.1 and induction [ad\_F^rG]^ν ≼ (V·∂)^rg. On 𝒴\_i^{δ'} we have V\_n ≥ 0 and ΣV\_n/R\_n ≤ χ. So the flow ψ^t of ẏ = V(y) maps 𝒴\_i^{δ'+δ} into 𝒴\_i^{δ'+δ/2} for 0 ≤ t ≤ 1. All derivatives of t ↦ g(ψ^t(y)) are values of (V·∂)^rg, hence ≥ 0. So Taylor's formula with the integral remainder shows that every partial sum of Σt^r/r!·[ad\_F^rG]^ν(y) is at most g(ψ^t(y)). The remainder is nondecreasing in every y\_n, because (V·∂)^{r}g has nonnegative coefficients and ψ^s is monotone. So D\_i of the partial sums is at most D\_i(g∘ψ^t). For w = dψ^t(y)[R] and c(t) = max w\_n/R\_n we have ẇ\_n ≤ c·D\_iV\_n(ψ^t(y)) ≤ c·(2χ/δ)R\_n, by convexity as in the proof of Lemma 6.2(a). So c(t) ≤ e^{2χt/δ}, and

‖Σ\_r t^r/r!·ad\_F^rG‖\_{i,δ'+δ} ≤ e^{2χ/δ}‖G‖\_{i,δ'} for |t| ≤ 1.

This is stronger than Lemma 6.2(b) and gives (8.6) with e^{2χ/δ}·2χ/δ in place of 4χ/δ.

*The exponents.* Let α be the exponent of P\_i, γ that of the divisor, q = 1.01 the ratio ℓ\_{i+1}/ℓ\_i, and let 1/X̂\_n lie between e^{2.08ℓ} and e^{πℓ}, π = 2.2008. Then the conditions are:

* terms with k ∉ K\_i pass to the next units without loss if four legs with λ\_n ≥ 5.5ℓ\_{i+1} or six legs with λ\_n ≥ ℓ\_{i+1} gain α: 4·1.1 = 6·22/30 = 4.4 = α. With these units the value of α is forced, since four far legs cannot be removed;
* F: α−γ > 2.12 (inner modes stay in the domain) and α−γ > π (outer modes, χ\_i → 0), i.e. γ \< 2.1992;
* 𝓡 in the next units: 2α−γ−π > qα, i.e. γ \< 2.1552;
* Hessian of Z: 2α−γ−3π > 0, i.e. γ \< 2.1976; gradient of Z against the radius ς: 2α−γ−2π > 2.12, i.e. γ \< 2.2784;
* variation of the frequencies on the domain: γ \< 2.08;
* measure of the resonant sets: γ > 2q+0.006 = 2.026;
* actions and E along F: again γ \< α−π.

All conditions together say 2.026 \< γ \< 2.08, and γ = 2.06 satisfies them. Each condition is a strict inequality, so powers of ℓ\_i are absorbed, uniformly in i. The window is open because the domain in the actions (of the size e^{−2.08ℓ\_i} or smaller) is smaller than the action e^{−2.02ℓ\_i} of the low mode that moves the divisor.

### 11.2 The variation of E, uniformly in N

This is a proof of Lemma 5.2(c) by pairing, without the distinction D\_2 ≥ X^{1−θ} and without "small legs". Let k have at most three far legs (|n| ≥ Q), q = |k|, X = |n\_1(k)| ≥ 12q²Q², T = |k·n²|; by Lemma 5.2(b) T ≥ X.

(i) 1/a\_n = g(n²) with g(s) = e^{2λ\_0+2s^{θ/2}} and g'(s) = θs^{θ/2−1}g(s). On [1,X²] the function g' first decreases and then increases. So for X ≥ X\_0(θ) its maximum is g'(X²), and also g(1)−g(0) ≤ g'(X²). Hence for all integers |p|, |m| ≤ X

|1/a\_p−1/a\_m| ≤ θX^{θ−2}|p²−m²|/a\_X.

(ii) The legs of k can be paired, a leg p\_j with the sign + with a leg m\_j with the sign −, such that Σ\_j|p\_j²−m\_j²| ≤ 4T. Pairs of near legs contribute at most qQ²/2, and qQ² ≤ T/48.

* All far legs have the same sign: pair each with a near leg. The sum is at most Σ\_{far}f²+qQ²/2 ≤ T+3qQ²/2.
* Two far legs of opposite signs: pair them. |f\_1²−f\_2²| ≤ T+qQ².
* g\_1, g\_2 with the sign + and g\_3 with the sign −, D\_2 = |g\_3−g\_1| ≤ D\_1 = |g\_3−g\_2|: pair g\_1 with g\_3, and g\_2 with a near leg. By (5.2) T ≥ 2D\_1D\_2−2q²Q², so g\_2² ≤ (D\_2+qQ)² ≤ 2D\_1D\_2+2q²Q² ≤ T+4q²Q² ≤ 4T/3. By k·n² = g\_1²+g\_2²−g\_3²+R\_2 we get |g\_1²−g\_3²| ≤ T+g\_2²+qQ². The sum is at most 3.7T.

(iii) Since Σk\_n/a\_n = Σ\_j(1/a\_{p\_j}−1/a\_{m\_j}), we get |Σk\_n/a\_n| ≤ 4θX^{θ−2}T/a\_{n\_1(k)}. As X^{θ−2} ≤ 2(1+X)^{θ−2}, this is Lemma 5.2(c) with 8θ in place of 14.

(iv) For w = n\_1(k), ⟨w⟩ > p\_i, we have D(k) ≥ T/2 and |F\_{i,k}u^{(k)}| ≤ 2A\_k/D(k) ≤ 4A\_k/T. So T cancels, and the term contributes at most 16θX^{θ−2}A\_k/a\_w to |dE/ds|.

(v) ΣA\_k over these k is at most 𝔭\_iϖ\_w²e^{−4.4ℓ\_i}. Direct reason for far w: if there are two far legs w, w', then ||w|−|w'|| ≤ qQ and |λ\_w−λ\_{w'}| ≤ 1; if there are three, w, g', g'' with |g'| ≥ |g''|, then λ\_w ≤ λ\_{g'}+(2^θ−1)|g''|^θ+1, and the factor ϖ\_{g''} ≤ (40⟨g''⟩λ\_{g''})^{1/2}e^{−0.1999λ\_{g''}} (without ⟨g''⟩ for an outer mode, and far legs are outer) pays for the middle term. A partner argument that uses only one leg w' with |w'| ≥ |w|/|k| would lose e^{(1−|k|^{−θ})|w|^θ}, and this is not bounded. So the other factors of the monomial have to be used, as in Lemma 10.1.

(vi) ϖ\_w²/a\_w = 11λ\_w/X̂\_w. So a\_w cancels too, and these k contribute at most 𝔭\_ie^{(2.2008−4.4)ℓ\_i}Σ\_wλ\_w⟨w⟩^{θ−2} to |dE/ds|, a convergent series for θ \< 1/2. No divisor and no N are left. `pairing.py` tests (i) and (ii): the largest quotient in (ii) is 1.996.

## Part 12. Sections 3 to 7 (all steps re-derived)

* Section 3: the coefficient in (3.5) depends only on (k, m°), Newton's identities apply, and inserting s\_1 = M−Σ\_W I\_n does not create a pair (0,1). (3.6): gauge covariance of ℋ^κ.
* Lemma 6.1: one mode at a time. The factor (m+|κ|)e^{2τ} is at most S e^{2τ}. For the weights: v'' = J\_ν forces κ' = −κ.
* Lemma 6.2: the points y+(δ/χ)V and y+δR\_ne\_n lie in 𝒴\_i^{δ'}. r^r/r! ≤ e^r and x = 2eχ/δ ≤ 1/4. The constant terms are controlled by [{G',F}]^ν ≤ χD\_i[G']^ν. This addition of the author of the paper is correct and is needed for the first series in (b).
* Lemma 6.3: only the case k\_n = 0, m\_n = 1 for a new inner mode needs the factor ⟨n⟩ξ'\_n in (6.3).
* Lemma 7.1: 4+1 ≤ 8, 2⁸+2⁷ ≤ 2⁹. Lemma 7.2: 1/100+e^{−0.007λ\_0} ≤ 1/8.

## Part 13. Comparison with the public notes (opened after my verdict was settled)

I read `INDEPENDENT-PROOF.md`, `INDEPENDENT-PROOF-2.md` and the reports A, B, C. They agree with my view. The places that the author of the paper changed are all correct:

| Place | Change | Result |
|---|---|---|
| Lemma 5.2(c) | proof of report A, constant 14 in place of a power p\_i | correct (own proof in Part 11.2) |
| Lemma 6.1 | proof one mode at a time (report A) | correct |
| Lemma 6.2 | iterated bracket with the loss δ/r and χ ≤ δ/(8e), in place of the flow of majorants with χ ≤ δ/4; constant terms added | correct (own proof in Part 11.1) |
| Section 8.3 | δ ≤ 1/4, convergence for \|t\| \< 4, identity theorem | correct |
| Section 11, Step 4 | integration over κ in place of Markov's inequality | correct, and it allows ε → 0 |
| Section 2, Step 4 | elementary proof for the Borel sets of C^∞ | correct |
| Lemma 10.1 | test point of report B; Lemma 4.1(f) with the weight e^{0.01λ\_n} | correct |
| Typical set | λ\_0^{−1}⟨n⟩^{−2}a\_n in place of 10^{−3}⟨n⟩^{−2}a\_n | correct; needed for Theorem 2 |
| Section 11, Step 1 | also \|I\_n(Ψ(v))−I\_n(v)\| ≤ ε\_1a\_n | correct; needed for Theorem 2(b) |
| Constants | in (8.11), Lemma 7.1, Lemma 7.2, (8.17), (8.20) | correct |

## Part 14. Is the paper readable for an expert?

Yes. Every estimate can be followed with the text alone. The numbers are collected in one table, and "The delicate points" in Section 13 names exactly the places where a small change would break the proof. I found no superfluous passage and no sentence that claims more than is proved. The hardest places for a reader are the double role of ξ (centre and point) in Sections 8.5 and 9, and the four norms. Both are explained where they appear.

As a reader I also checked the following. The statements on the first paper [I1] in Section 1.3 agree with its text (Main Theorem, Theorem 4, the variances (1.8), (1.9), Section 1.4, Lemma 15.1, 72 pages). The credits to [BP, pp. 11 and 12, Lemmas 6.4, 6.5, 6.7], [BGR, Lemma 2.11], [BCGP, Theorem 2.3], [SY, Remark 1.7] and [BFG, abstract] agree with the arXiv versions that are cited. The quotation from [Bo98, p. 15] agrees word for word with the copy at Numdam, and the one from [Ku98, Section 2.1, p. 823] with the ICM proceedings on the site of the IMU. What is said on [Sy18] and [Sy19] agrees with their arXiv versions. What is said on [Zh], [TV] and [KS04] agrees with the descriptions in [Sy18] and [Sy19], and what is said on [Bo00] agrees with [BFG, p. 3] and [BP, p. 2].

## Part 15. Limits of this audit

* The audit was made by an AI agent. Nothing was verified formally by a computer. The programs check exponents and examples; they do not replace the proofs.
* I could not open [Bo02] from my machine, so its quotation is compared only with the catalogue of the repository. [Bo00], [KS04], [TV] and [Zh] I checked only through the papers after which they are quoted. I did not check the story in "Provenance" beyond the three reports.
* `two_steps.py` uses only the leading orders of the Lie series and five modes.

The file `README.md` in the folder of the programs says which program belongs to which part of this report.
