*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is the first version of `NOTE-SPHERES-OF-HALF-DIMENSION.md` (Sections 3, 4, 5 and the end of the proof of Theorem C). [E] is `NOTE-EVEN-DIMENSIONS.md`, [U] is `NOTE-ODD-DIMENSIONS.md`, ALLDIM is `NOTE-EVERY-DIMENSION.md`, P402 is `NOTE.md`, all in this folder. Findings 1 to 3 and the optional remarks are carried out in the published version. sha256 of the original report: e5871ca8539465872f60ab0759e56462be9a952774894d1169619e99499fd86c.*

# Audit B of `NOTE-SPHERES-OF-HALF-DIMENSION.md`: Sections 3, 4, 5 and the end of the proof of Theorem C

30 December 2026. Written by an AI agent.

- Object: the first version of `NOTE-SPHERES-OF-HALF-DIMENSION.md`, sha256 51cfc6ee3a9a27f83c367ee2aa6d9f09c898a84196c4a52f287a8c4fe5a259ef (checked).
- Corrections of the author: a list of two items that is not published separately (sha256 0141320a3264e4480caa71be913e46018b4f08b814e37a38caaa6ac00808ab20). Section 2 says what they are.
- Companions, published versions: [E] = `NOTE-EVEN-DIMENSIONS.md` (a617cf52…), [U] = `NOTE-ODD-DIMENSIONS.md` (8f754fb4…), ALLDIM = `NOTE-EVERY-DIMENSION.md` (d521fca5…), P402 = `NOTE.md` (ae588851…). Line numbers ("l.") refer to these files.
- Used as given, because another auditor reads them (`AUDIT-A-SPHERES-OF-HALF-DIMENSION.md`): (1.2), (1.3), Lemma 2 and (2.7) of the object.

## 1. Result

**I found no gap.** Three sentences need a change of wording; one of them is the author's correction 1. No statement, no constant and no step of a proof changes.

| Item | Verdict |
|---|---|
| Proposition 4 (growth; replaces [E, Proposition 1]) | VALID |
| Proposition 5 (multilinear estimate, odd d) | VALID |
| Theorem C for odd d ≥ 3 (Section 4, with (4.3)) | VALID |
| §5.1: [E, Proposition 2] with (5.1) in place of (3.2) | VALID |
| §5.1: [E, Proposition 4] with (5.1) in place of (3.2) | VALID WITH MINOR FIXES (finding 1) |
| §5.2: [E, Lemma 3, (4.2), Lemmas 5, 6, 7, Proposition 5] with c₂=β/20000 | VALID |
| §5.3: Theorem C for even d ≥ 4 | VALID WITH MINOR FIXES (finding 3) |
| End of the proof of Theorem C (d=1, d=2, the gap) | VALID |
| **Sections 3, 4, 5 and the end of the proof as a whole** | **VALID WITH MINOR FIXES** |

## 2. The two corrections of the author: they are enough

I compared the original versions of the companions, which the object cites by hash, with the published versions by a complete `diff` (all hashes recomputed). My audit used the published versions from the beginning.

**Correction 1 (§5.1, item 3): correct and enough.** It is the published text ([E], l. 262). I had recorded the same point before the author's list existed. The proof with the new hypothesis:
- Only non-leaves have children. So the measures ν_0,…,ν_{k₁−1} above a vertex of level k₁ all have Q>ϱ^{p−1/4}.
- These are the measures of Proposition 4 for ν_i⁰ and θ_j = law of X_jᵀ given X_j∈c_j. The θ_j satisfy (3.1) with the factor ϱ^{-ε₅-ε″}, because P(c_j) ≥ ϱ^{ε″}. The measure ν_i⁰ satisfies it with M^{ε′+ε₅}. Both ε₅+ε″ and ε′+ε₅ are ≤ ½ε₅^{(1)}.
- By Proposition 4(a) with ε=¼ one of ν_0,…,ν_{k₁} has Q ≤ ϱ^{p−1/4}. So this is ν_{k₁}, and the vertex is a leaf.
- A branch that ends in a vertex without classes contributes only e₀ in (3.9). (3.10) and Steps 2, 3 use only leaves.

**Correction 2 (§5.3, item 5): correct and enough.** The proof of (5.7) uses only that all ω_{a_{j−1},a_j}(b_j)≠0, and (1.2) of [E]. It uses neither "A good" nor a bound for δ. The general form is really needed in [E, §5.4]: w(g) is a sum over all (A,B) with W̃_{AB}≠0 and E_{AB}=g, and there |z−q_g| ≥ c comes from (5.7). The object only cites (5.7).

**The author's list also says that no other place of [E] or [U] quoted in the object was changed in its mathematical content: true.** The other differences are clarifications (for example a Borel set in (T6) and in [U, Proposition 3.1], the convention on C₀ after (3.2), an explicit ε₆ in [E, Proposition 2], the weight in [U, (Q1)(b)], the torsion remark in [U, (Q2)]), remarks and credit.

**One more quotation was re-worded, without effect:** P402, Theorem 6(a), used at the end of the proof for d=2. The published form gives the estimate of Dyatlov–Zahl with h^{1−δ+ε−ε₁} for every ε₁>0. With the definition of β_d^* in [U, §0], which allows every real exponent, this is exactly e(Γ) ≥ ε.

## 3. Findings

**Finding 1 (wording, needed; = correction 1).** §5.1, item 3, "Every branch has a leaf of level ≤ k₁": false as a sentence for a branch that ends in a vertex without classes. No effect. Corrected text:
> "Every vertex of level k₁ is a leaf" follows from Proposition 4(a) with ε=1/4. So every branch ends at a level ≤ k₁, either in a leaf or in a vertex without classes; in the second case the sum in (3.9) is empty.

**Finding 2 (wording).** Remark after Proposition 4, "which implies (3.1) with β=η": true only up to a constant factor. E^{(r)}∩B(0,C₀) is covered by ≤ C(d,C₀)r^{-(p−1)} balls of radius r, so the old hypothesis gives ν₀(E^{(r)}) ≤ C(d,C₀)ϱ^{-ε₅}r^η. The remark is not used. Corrected text:
> …which implies (3.1) with β=η up to a constant factor (so with any larger ε₅, if ϱ is small).

**Finding 3 (wording).** §5.3, item 5, "(5.7), (5.8), 5.4 there do not use a bound for δ, except through Proposition 5": [E, §5.4] also uses (5.6), whose proof used (T4). This is treated in item 4, so nothing is missing. Corrected text:
> …except through Proposition 5 and (5.6), see item 4.

**Optional remarks.**
- In [E, §5] the letter β denotes 4^{-(k₁+1)}. §5.1 of the object calls this number β′. Say in §5.3 that the same convention holds there.
- Proposition 5 applies (4.1) to ν_j, P_{j′} and X−X′, whose supports and norms are bounded by C(C₀,k), not by C₀. This is harmless, because k,ε₅,ε₆ do not depend on C₀. The published [E] states this convention after (3.2); one could refer to it.
- d=1, α₀=1: nothing is to be proved, because δ_Γ<1.
- Proposition 4 for p=d and Proposition 5 for d=1 are correct, but Theorem C does not need them, since d=1 is quoted.
- The title block gives the hashes of the original versions together with the names of the published files. Give both hashes.

## 4. All places where the replaced hypotheses are used

I searched [E, §§2–5] and [U, §§3, 5] for η, p−1, "δ ≥", (T4), (T5), (2.3), (2.4), (3.2), ball masses, [U, Lemma 2.1] and [U, Proposition 2.3], and read the proofs completely four times ([E, §4] five times). The object treats every place.

| Place | Use | Replacement | Object |
|---|---|---|---|
| [E] l. 125 | constant ε₅ (and ε₃, k₁) | β for η | Prop. 4 |
| [E] l. 133 | masses of ν, ν′ after (2.4) | sup over planes g⁻¹(E+g′ξ′) | Prop. 4, item 1 |
| [E] l. 139, 141 | end of Step 1; inherited by 𝖠 in Step 2 | count of cubes that meet E^{(r)} | Prop. 4, item 2 |
| [E] l. 153 | Step 4, independent directions | one affine (p−1)-plane ⊃ b′+W | Prop. 4, item 3 |
| [U] l. 297–337 | masses of ν₀,P₀ in Prop. 5.1, for P in (5.4) | Prop. 5, growth on both sides | §4 |
| [U] l. 339, 365 | constants; pairs without (2.4) | (2.7), no exceptional pairs | §4, "Good tuples" |
| [U] l. 371 | norms of X_j; "As δ ≥ p−1+η" | (2.7); (4.3) | §4, "The good A" |
| [E] l. 205–209 | Prop. 2, only through Prop. 1 | Prop. 4 | §5.1 |
| [E] l. 238–242 | constants | β for η | §5.1, item 1 |
| [E] l. 246, 254 | rest R; ν_i⁰,P_{i′}⁰ | the same with E^{(r)} | item 2 |
| [E] l. 258–262 | (3.8), children, level k₁ | new (3.8), Prop. 4(a) | item 3 |
| [E] l. 264, 268, 274 | the measure P (also ν_λ as P), ∗, ν^♭ | new (3.8), one affine (p−1)-plane | items 3, 4 |
| [E] l. 288, 300–304 | c₂; Lemma 3 by (T4); (4.2) | (1.2) | §5.2, item 1 |
| [E] l. 312 | 4.2(a), δ ≥ 1 | δ/4 ≥ β/4>c₂ | item 2 |
| [E] l. 352 | Lemma 5(ii), near pairs, δ ≥ 1 | c₅δ ≥ β/72>2c₂ | item 3 |
| [E] l. 342–346, 370, 384, 402, 404 | Lemma 5(i), Case 1, Lemmas 6, 7 | Lemma 3, (4.2) with β | item 4 |
| [E] l. 414, 434, 436, 446 | constants; ν_A,P_A; A not good; (3.1),(3.2) | (2.7), (4.3) | §5.3, items 1–3 |
| [E] l. 456 | (5.6) by (T4) | (1.2), 4ω<β/192 | item 4 |

Not affected: the choice of j, the decomposition f₁+f₂+f₃, Balog–Szemerédi–Gowers, the Cauchy–Schwarz argument of Step 2, Step 3 and Step 5 of [E, Proposition 1]; (T6) and its proof in [U, §3]; [E, Lemmas 1, 2, 4, (3.3), (3.4), Proposition 3]; (T2); [U, (5.5)–(5.7)]; [E, (5.7)–(5.9)] and w(g) ≤ Cr^δ. These hold for every δ>0.

## 5. Section 3

**The three replacements in Proposition 4.** (1) gξ−g′ξ′∈E^{(r)} implies ξ∈(g⁻¹(E+g′ξ′))^{(C₀r)}, and this is again an affine (p−1)-plane. After ≤ k₁ steps the constant is C(C₀,k₁). (2) Cubes that meet E^{(r)}, r ≥ ϱ, lie in E^{(Cr)} and have ν′-mass ⪆ q. So their number is ⪅ q⁻¹ϱ^{-ε₅}r^β, and N(𝖠′) ≈ q⁻¹. (3) The number of a′ is ⪅ ϱ^{c₆β−ε₅}N₁ ≤ ϱ^{c₆β/2}N₁, because ε₅ ≤ c₆β/2. For small ε₃ this is less than #𝒫/N₁, as needed. The old proof lost ϱ^{-c₆(p−1)} by covering with balls; now there is no loss.

**Constants.** c₆=ε₀=ε/(8p); ε₄ from (T6) depends on d,κ,ε₀; ε₃ depends on d,p,β,κ,ε; k₁=⌈(p+2)/ε₃⌉; ε₅=min(ε₄,c₆β/2). C₀ enters only through "ϱ small". So k₁ and ε₅ do not depend on C₀.

**p=d.** The supposition Q(ν_j)>ϱ^{d+ε/8} is then automatically true. Steps 1–4 do not use p<d (V=R^d in Step 4). Step 5 is needed only for (b).

**Proposition 5.** (4.1) holds in every dimension: |I|² ≤ ‖ν∗φ_ϱ‖₂²·C_N∫∫(1+M|H(u−u′)|)^{-N}dPdP ≤ Cϱ^{-d}Q(ν)·ρ₀^{-d}Q(P). With d=2p−1 and ρ₀=ϱ^{1/(4d)} the exponent is −(2p−1)/2−1/8+p−1/8=1/4. The opposite event has probability ≤ Cϱ^{κ/(4d)−κ/(8d)}. Since j+j′ ≤ 2k₁=k−1, at least one factor remains, and one factor is enough for (3.3) (condition on the others) and for (3.4). [E, Lemma 1] gives growth for P by transposition, with the laws of X_k, X_{k−1},…, as stated. (3.3) and (3.4) do not use the parity of d. The exponent obtained is 2^{-2k₁−4}κ/d; ε₆ is half of it, which absorbs the constant.

## 6. Section 4

- **Reduction.** Tsτ^{2k}=M, s ≤ τ, the errors C(s+T^{-1/3}+τ)s^δ and the bound for ΣW̃_{AB} hold for every δ>0.
- **Not good tuples.** By (2.7) for r∈{s,τ} and all pairs, only |θ_j|<M^{-ε₂} is left. The contribution is ≤ Cs^{2δ}M^{-2ε₂}.
- **Norms.** For ρ ≤ M^{-ε_b} use (2.7) and |θ_j| ≥ M^{-ε₂}; for ρ ≥ M^{-ε_b} use 1 ≤ M^{ε_bκ}ρ^κ. And ε₂+ε_bκ ≤ ε₅/2.
- **(4.3) for ν₀.** For fixed x′ the condition says that J(x−v₂−v₀) is within r/a of an affine plane of the same dimension, a=M^{-1}σ_AT ≍ 1. We have x−v₂−v₀=x₁−v₀+(v₁−v₂), |v₁−v₂| ≤ 2T^{-1/2} ≤ 2M^{-1} ≤ 2r, and J is Lipschitz on {|v| ≥ c/2}. So J(x₁−v₀) is within Cr of the plane, and Lemma 2 applies with x₀=v₀. For Cr>1 the claim is trivial. The constants do not depend on a₀, A, v₁, v₂, T.
- **(4.3) for P₀.** The density is ≤ C and |z−q_{a_k}| ≥ 1/C₁ where it is not 0. Lemma 2 applies with x₀=q_{a_k}.
- **Normalisation.** Lebesgue measure gives E^{(r)}∩B(0,1) mass ≤ Cr^{d−p+1} ≤ Cr^β. The new measures satisfy ν₀ ≤ C₀ν, P₀ ≤ C₀P, and the integrand is ≥ 0.
- **Order of choices.** β → κ → (k,ε₅,ε₆) → ε_b=ε₂ → T large (depending on Γ). No circle. M=T^{1/(24k+3)}, so the final exponent depends only on d and β.

## 7. Section 5

**§5.1.** The branch ∗ is the critical point; see derivation C in Section 9. The relations are: w_j/ϑ_{j+1}=ϱ^{a/2}; ε′+ε₅ ≤ aβ/4, so the mass is ≤ Cϱ^{aβ/2−aβ/4}; ϱ^{1−ε₂} ≤ w_j; ε₂ ≤ aβ/8 and ε₂ ≤ ε″/8; ε′+ε₅ ≤ ½ε₅^{(2)}; ε₅+ε₇ ≤ ½ε₅^{(3)}. The constant ε₂ is fixed before ω, ε′ and ε₅, as it must be. In Step 2 the measure ν_λ plays the role of P, and the new (3.8) is what is needed. Step 3 uses only the supports, Q and (3.1). Since k−2k₁ ≥ k₂+2, enough matrices remain.

**§5.2.** Relations, checked exactly: 6c₂<β/400; 2c₂<β/72; 2c₂<11β/576; 7c₂<3β/3200; 4c₂<β/800; c₂<β/4. For small δ the counts remain consistent: Lemma 3 is used only for t ≤ ϵ, and ϵ^βt^{-δ} ≥ 1 there, because β ≤ δ. The hypothesis p ≥ 2 enters through 3 ≤ p+1 (Case 1) and p+2 ≤ d (use of (L5)); both are sharp for d=4 and correct. In 4.2(a) the exponent δ/4 may be tiny, but it is compared only with c₂=β/20000 and β ≤ δ. c₂ does not depend on n₀.

**§5.3.** (5.6): (L2) gives a subspace of dimension p+1 and the neighbourhood 3M^{-1/3+7/24}=3M^{-1/24}. So (1.2) gives even CM^{-β/24}. Order of choices: β → κ → (k₁,ω₀) → c₂ → ω → (k,ε₅,ε₆) → ε_b=ε_g → n₀=384k+33 → (C,ρ₀) → T. No circle. The exponent of M in (5.5) and the final exponent depend only on d and β.

## 8. End of the proof; does ε depend only on d and α₀?

Yes.
- **d ≥ 3:** β=α₀/9, κ=κ(d,β), and all exponents above are functions of d and β. Γ, δ and the constant in (0.1) enter only C and the size of T.
- **d=1:** m=0 and α_0(Γ)=δ. A torsion-free orientation preserving subgroup of finite index has the same limit set and exponent. In arXiv:1704.02909v2 the operator norm is ≤ Ch^{1/2−δ+ε₁/4−(1−δ)(1−ρ)} for every ρ∈(0,1), for every δ∈(0,1), and by remark 3 after Theorem 2 ε₁ can be chosen increasing in δ. So e(Γ) ≥ ε₁(α₀)/4.
- **d=2:** Γ⁺ has index ≤ 2, is normalised, and has the same Λ, δ, μ. P402, Theorem 6(a), with δ₀=min(α₀,½)∈(0,1) applies, as δ₀ ≤ δ<2.
- **Gap:** δ ≤ d/2<d gives Λ_Γ≠S^d. e, i and α_m are conjugacy invariants. arXiv:1504.06589v3, Theorem 3, needs a positive exponent, and d/2−δ+e(Γ)>0. Orientation reversing elements are treated in [U, (Q8)].

## 9. Second derivations

**A. The growth step (Proposition 4(a)), the most critical step of Section 3.** It replaces Step 4 of [E, Proposition 1]; it avoids the sets 𝒫, T(a′,b′) and Y, and it works for p=d. Notation of [E, §2].

By (2.6) and part (iv) of He, arXiv:1611.09639v2, Lemma 30, N(𝖠+t₁𝖠+⋯+t_p𝖠) ⪅ N₁ for all t∈[0,ϱ^{ε₀}]^p. Let a_i,b_i (0 ≤ i ≤ p) be independent and uniform on 𝖠_ϱ (N₁ points), t uniform on [0,ϱ^{ε₀}]^p, y_i=a_i−b_i. For each t the points a₀+Σt_ia_i lie in ⪅ N₁ balls of radius ϱ, so by the Cauchy–Schwarz inequality

 P(|a₀−b₀+Σt_iy_i| ≤ 2ϱ) ⪆ 1/N₁.

*Bad event:* dist(y_i,span(y₁,…,y_{i−1})) ≤ ϱ^{c₆} for some i. By the new hypothesis its probability is ⪅ ϱ^{c₆β−ε₅} ≤ ϱ^{c₆β/2}. It does not involve a₀, and a₀ lies in a given ball of radius 2ϱ with probability ≤ C/N₁. So its part is ⪅ ϱ^{c₆β/2}/N₁, which is negligible for small ε₃. *Good event:* |y₁∧⋯∧y_p| ≥ ϱ^{pc₆}, so for fixed a_i,b_i the set of the t has probability ≤ Cϱ^{p−pc₆−pε₀}=Cϱ^{p−ε/4}. Hence 1/N₁ ⪅ ϱ^{p−ε/4}, and Q(ν_j) ≈ 1/N₁ ⪅ ϱ^{p−ε/4}. ∎

**B. (4.3) directly from (0.1), without Lemmas 1 and 2 of the object.** This is the new input of Sections 4 and 5.3. Let y=J(x−v₀), 1/R ≤ |y| ≤ R, E₁ affine, dim E₁ ≤ p−1=m, e∈E₁, |y−e| ≤ r ≤ 1/(2R). Put x̃=v₀+J(e). As |J(y)−J(e)|=|y−e|/(|y||e|), we get |x−x̃| ≤ 2R²r. The point x̃ lies in v₀+J(E₁), that is, in a round sphere or plane of dimension ≤ m. By (0.1) the μ-measure of these x is ≤ Cr^α for every α<α_m(Γ), in particular for α=β=α₀/9, uniformly in v₀ and E₁. The same holds with q_{a_k}. ∎

**C. The branch ∗ (§5.1, item 4).** Let x be a value of X with d(x^TV,V′)>ϑ_{j+1} and T=P_{V′^⊥}x^T|\_V. Since x is conformal, ‖T‖=‖x‖d(x^TV,V′) ≥ C₀^{-1}ϑ_{j+1}. Let 𝗇∈V be a unit singular vector of T for ‖T‖. If ξ,ξ₁∈V^{(w_j)} and x^Tξ,x^Tξ₁∈E^{(w_j)}, then v=P_Vξ and v₁=P_Vξ₁ satisfy ‖T‖|⟨v−v₁,𝗇⟩| ≤ |T(v−v₁)| ≤ Cw_j. So all these ξ lie within Cϱ^{a/2} of the affine (p−1)-plane v₁+(V∩𝗇^⊥). ∎

## 10. Attempts to break the theorem

- **The obstruction is exactly the excluded class.** If |x−y|²=f(x)g(y) on A×B, then 𝔅 has rank one on span𝐯(A)×span𝐯(B). So the dimensions of these spans add up to ≤ d+3, and A, B lie in round spheres of dimensions a, b with a+b ≤ d−1. Hence min(a,b) ≤ m.
- **One heavy sphere; Λ=S^j.** e=j/2; α_m=j−m>0 for j>m, and α_m=0 for j ≤ m. No contradiction (no converse is claimed). For the groups of ALLDIM, Theorem D(b), α_m is small together with e.
- **δ → 0.** α₀ ≤ δ. The error terms are powers of T whose exponents do not depend on δ. I found no hidden lower bound for δ other than β.
- **d=3 (m=1, p=2).** If Λ lies in a 2-sphere but not in a circle, then α₂=0 and α₁>0. Growth reaches dimension 2−1/8 for both measures inside the plane, and d=3 needs only a total dimension >3. Consistent with [U, Corollary 2(ii)].
- **d=4 (m=1, p=2), Λ near two orthogonal 2-spheres.** Heavy planes occur, so growth alone fails, and §5.2 is needed. In the model Σ₁=R²×0, Σ₂=0×R² the matrix P_VR_{x−y}P_W has rank one and norm 2|x||y|/(|x|²+|y|²). So it is not small for most pairs, and [E, Proposition 3] needs only one large singular value. If Σ₁ is replaced by a circle at constant distance, there is no decay, but then α₁ is small.

**Numerical test (floating point; evidence only, no part of a proof).** Schottky groups G₁,G₂ with limit sets in given spheres, δ ≈ 0.52; norm of the operator with kernel |x−y|^{iT} from L²(μ_{G₂}) to L²(μ_{G₁}); largest value of 6 frequencies in [0.55T,T].

| Configuration | T=10^{2} | 10^{3} | 10^{4} | 10^{5} |
|---|---|---|---|---|
| d=3, two circles at constant distance (excluded) | 1.000 | 1.000 | 1.000 | 1.000 |
| d=3, generic set in a 2-sphere, and a circle | 0.604 | 0.457 | 0.310 | 0.250 |
| d=4, generic sets in two orthogonal 2-spheres | 0.599 | 0.466 | 0.314 | 0.206 |
| d=4, circle and orthogonal 2-sphere (excluded) | 1.000 | 1.000 | 1.000 | 1.000 |
| d=4, the same, first set 0.1-close to the circle | 0.892 | 0.592 | 0.428 | 0.319 |
| d=4, the same, 0.01-close | 0.999 | 0.891 | 0.592 | 0.425 |
| d=4, the same, 0.001-close | 1.000 | 0.999 | 0.891 | 0.592 |

The last three rows are shifted copies of each other: near the excluded class the constant degenerates, while no smaller exponent is seen. This is consistent with Theorem C, where ε does not depend on the constant in (0.1). I did not compute α₁ for these groups. A test with the measure of the whole group G₁∗G₂ (T ≤ 10^{4.5}) showed similar decay in all cases and does not separate the classes at these scales.

## 11. What was done, and the limits of this audit

- **Re-derived line by line:** Propositions 4 and 5; Section 4; §§5.1–5.3; the end of the proof; from [E]: (1.2)–(1.7), (L1)–(L5), Propositions 1–5, Lemmas 1–7, §5; from [U]: Proposition 3.1 with its lemmas, and §5; from ALLDIM: the coding (T1) (Lemmas 1 and 2, without the last bound of Lemma 1(ii), which is not used here) and the reduction (T2) (§9.1, Step 2).
- **Compared with the source, not re-proved:** He–de Saxcé, arXiv:1806.06375v3, Theorem 2.3; He, arXiv:1611.09639v2, Lemma 10, Theorem 13, Lemma 30; Bourgain–Dyatlov, arXiv:1704.02909v2, Theorems 1, 2 with the remarks and the section on the uncertainty principle; Dyatlov–Zahl, arXiv:1504.06589v3, Definition 1.1 and Theorem 3; the theorem of Balog, Szemerédi and Gowers in the form [U, (Q4)] with the source named there (Khalil, arXiv:2305.00527v3, subsection "Asymmetric Balog–Szemerédi–Gowers Lemma"), not with the book of Tao and Vu.
- **Used as given:** (1.2), (1.3), Lemma 2, (2.7) of the object; the statement of P402, Theorem 6.
- **Programs** (in `checks/spheres-of-half-dimension-audit-b`): `check_constants.py` (all relations between exponents in exact rational arithmetic: all correct); `check_identities.py` (the identities (1.2)–(1.7), (4.8), (5.7), Lemma 7 of [E] and those of derivation B, with 60 digits, d=3,…,6: errors <10^{-54}; the inequality (L2) on random samples: largest constant found 1.98, claimed 3); `norm_experiment.py`, `block_experiment.py` (the numerical tests).
- An early draft of my working notes claimed re-derivations before they had been made. They were made afterwards, and the draft was replaced; this report states only what was done.
- Theorem C as a whole also depends on Sections 1 and 2 of the object, which are not my part. I read Lemma 1, Lemma 2, Proposition 3 and its Corollary line by line and found no error; this does not replace the audit of these sections.
