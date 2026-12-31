# Second referee report: APPENDIX-FINAL.md (Appendix A = Theorem P, Appendix B = the example)

*Report of an AI agent (Grok Bot using Grok Build) on an earlier version of the appendices of [P122.md](../P122.md). No human has checked it. The scripts named below are in this folder only in part.*

30 December 2026. File read: 261 lines, sha256 185d832abe35a311d82f16e3314a89486b8dd600cecb75a2d2e12394d3f53f3d. I reread the whole text and
compared the formulas with the version verified before. The new parts were recomputed by hand and with `scripts/ref2_final.py` (`out2_final.txt`).

## Verdict: correct

No error and no gap. The repairs R1-R8 are all in the text. What remains are the wording slips S1-S8 below: harmless, one clause each, optional.

| item | verdict |
|---|---|
| 1. Step 7 for all k ≥ 2 | OK, for d = 1, 2, 3, 4 |
| 2. (L3), (L4) | OK as stated, and applied correctly in Steps 1, 5, 6, 9 |
| 3. (c) at s = 2: κ = 1, 1+ε, 2, 3 | OK |
| 4. Appendix B: ce^{st}, persistence of H^s | OK |
| 5. Renaming and shortening | OK; one sentence became slightly too strong (S1) |

## Details

**1. Step 7.** Derivatives of F: order ≤ k+1 in R_k, ≤ k in ∇^{k-1}g, 3 in ∇A and A_t, ≤ k+1 in the Strichartz parts (∇^j g, j ≤ k); enumerated for k = 2..8.
Level j < k of the induction needs order ≤ j+1. So C^{k,1} is enough at every level. ∂^βF_ν = (∂^βF)*ρ_ν for |β| ≤ k+1 gives the uniform bounds, F_ν is real,
and the data are ≤ M in H^1 and ≤ ‖u(0)‖\_{H^k} in H^k; so the constants of Steps 3-6 do not depend on ν, τ, T.
The order of the argument is correct and not circular: τ (smooth and ≤ 2M) → H^k bound → K (depends on T, not on ν, τ) → H³ bound (depends on ν, used only to
continue u_ν) → w → 0 in H^1 uniformly on [0,τ) → ‖u_ν‖\_{H^1} ≤ M+o(1) < 2M → τ = T → weak limit in H^k.
Range: any p for d ≤ 2; p < 6 for d = 3; p = 3 for d = 4 (the example |u|^p then gives k ≤ 4 for d = 3 and only k = 2 for d = 4, unless p is even).

**2. Lemmas.** (L3): Y ≥ N²/C + 1, N² ≤ CY, Y' ≤ (C^{1-σ}P + P_1')Y^{1-σ}. (L4): N_j² ≤ (C+P(T)²)Y_j with Y_j = E(t_j)+P_1(T), so (L2) applies with constant P(T), and
j ≤ T+1. The worst case (equality everywhere) was also integrated numerically for σ = 1/4, 1/6, 9/20: never above the bound. Exponents: 3/2 = 2-2/4 (Steps 1, 5, 9),
5/3 = 2-2/6 (Step 6, k ≥ 4), 1+9η = 2-2σ with σ = (1-9η)/2 (Step 6, k = 3).

**3. Wave equation.** N' ≤ C; N' ≤ C(1+log(2+N))^{m/2}; ((1+N)^{1/2})' ≤ C(1+‖⟨u⟩‖\_{12}²); ((1+N)^{1/3})' ≤ C(1+‖⟨u⟩‖\_6). This gives 1, 1+ε, 2, 3. The new inequality on l. 207,
‖u‖\_∞ ≤ C‖u‖\_{H^1}^{1/2}‖u‖\_{H³}^{1/2} on T⁴, is true (2 = (1+3)/2; lattice sums checked).

**4. Appendix B.** The interpolation inequality holds for s > 1/2; its power 2s turns e^{t/2} into e^{st}, and c > 0 for u_0 ≠ 0. Persistence: one L² step multiplies the H^s norm by
at most a fixed factor (Gronwall), so the sentence is enough. H on l. 251 is right and conserved. Numerical solution with W ≠ 0: growth rates 0.599, 0.750, 1.000,
1.500, 2.000, 3.000 for s = 0.6, 0.75, 1, 1.5, 2, 3.

**5. Renaming, shortening.** κ is only the power of t, σ only the exponent of the lemmas. (A1)-(A8), (E), (S), (S') are defined once and cited correctly; no old label is left.
The new proof on l. 230-232 is exact, and the shorter list of bounds on l. 234-235 is enough for every term. H on l. 211 (without the factor 1/2) and the phase on l. 238 are right.

## Slips (harmless, optional)

- **S1**, l. 170-171: "in all other products every factor has order ≤ k-2" is not literally true if F depends on x: R_k then contains the single factor
  (∂_x∂_u g)∇^{k-1}u. It is ≤ P in L², so nothing changes. Add "(apart from the single factor ∇^{k-1}u, which is ≤ P in L²)".
- **S2**, l. 34-35: say "(L2) with C = P(T)" and "the last interval is cut at T" (in Step 7: at τ).
- **S3**, l. 27: in the final bounds (l. 45, 85, 142, 178, 197-203, 219) C also depends on the data. Say so once.
- **S4**, l. 167-168 and 235-236: the corrections are ≤ PN, so N² ≤ C(E+P) holds after absorbing PN ≤ N²/(2C) + C'P². On l. 168 add σ = (1-9η)/2. N_0 is used on l. 160 but defined on l. 167.
- **S5**, l. 17: M is never defined for (d); it is sup(‖u‖_{H^1}+‖n‖_2+‖V‖_2). On l. 29, n and V are interpolated with L², not H^1.
- **S6**, l. 177: add "p arbitrary if d ≤ 2". On l. 182 M > 0 is used (M = 0 is trivial).
- **S7**, l. 187-188: r ≥ 4 means z ≤ e^{-8}. This persists on [0,τ) for small ν, because z(t) ≤ z(0)^{exp(-Ct)}.
- **S8**, l. 192: "these are the hypotheses of Bourgain" → "for k = 2 this contains the hypotheses of Bourgain": they concern uF(|u|²) only (in the form quoted in THEOREM-P.md, l. 155).

## Not checked

The sources GAFA 3 (1993) and GAFA 5 (1995) (l. 192, l. 244-247) and the numbering of "the text" (l. 22). They are not used in the proofs.
