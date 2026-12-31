*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is the first version of `NOTE-ODD-DIMENSIONS.md`; the findings F1 to F10, F13 and F14 are carried out there, except for the last two items of F10; F11 and F12 are optional and were not used. sha256 of the original report: 73ca9a98a09d3baac5510e3679352b0a05154a30c2f724fc607b9761595d1f63.*

# Audit B of `NOTE-ODD-DIMENSIONS.md`: Sections 4, 5, 7, 8, 9 and 0

30 December 2026. Object: the first version of `NOTE-ODD-DIMENSIONS.md`, 74973 bytes, sha256 eefa661450b6fb608fa7e968b7d51582049f46e994fa38ed88569859ba5a8b4e (checked). P402 has the hash 954a6585…, ALLDIM 47630851….

## 1. Verdict

**Part as a whole: VALID WITH MINOR FIXES.** I found no gap. The proofs in Sections 4, 5 and 7 are correct as written. The fixes concern sentences in Sections 0, 1, 8 and 9. No fix changes a theorem or a proof. These matter most:

- F13: parallel work of 27 and 28 December 2026 on closed hyperbolic manifolds is missing. If its proofs are correct, it changes what may be called new or open near δ_Γ=d/2.
- F1: §8 lists as open a case that is trivial.
- F4, F6: missing credits.
- F14: a sentence on regular sets holds only for the Fourier transform.

I take Propositions 2.3 and 3.1, Lemmas 6.1 and 6.2 and Theorem G as stated; their proofs belong to the other referee.

| Statement | Verdict |
|---|---|
| (4.1) and the facts on Q(ν) before it | VALID |
| Proposition 4.1 (growth) and the remark after it | VALID |
| Proposition 5.1, including (5.2), (5.3), (5.4) | VALID |
| Theorem U, given Propositions 2.3 and 3.1 | VALID |
| Remark after the proof of Theorem U | VALID |
| Normalisation (start of §7) | VALID |
| Corollary 1 (a), (b), (c) | VALID |
| Lemma 7.1 | VALID |
| Corollary 2 (i), (ii), (iii), (iv) and the statement on the resolvent | VALID |
| Corollary 3 | VALID |
| Remarks 1, 2, 3 of §0 | VALID |
| (Q1)(b), (c), (d), (Q4), (Q6), (Q7), (Q8), (Q9) as quotations | VALID |
| (Q2) as a quotation | VALID WITH MINOR FIXES (F5) |
| Section 0 (text) | VALID WITH MINOR FIXES (F3, F7, F8) |
| Section 8 | VALID WITH MINOR FIXES (F1, F2, F10, F13) |
| Section 9 | VALID WITH MINOR FIXES (F4, F6, F12, F13, F14) |

## 2. Findings

**F1. §8, "Not settled" (2). A false statement; minor.** The text says for even d: "For d/2−1<δ_Γ<d we do not know it". For d/2<δ_Γ<d it is known and trivial: Lemma 6.2 gives β_d^\*(Λ_Γ) ≥ 0, so e(Γ) ≥ δ_Γ−d/2>0. This is also Corollary 2(i) with p=d. The open range is d/2−1<δ_Γ ≤ d/2. The parenthesis "(so for δ_Γ ≥ d−1+η)" then becomes empty, because d−1+η>d/2.
*Corrected text:* "For d/2<δ_Γ<d the bound β_d^\* ≥ 0 gives e(Γ) ≥ δ_Γ−d/2. For d/2−1<δ_Γ ≤ d/2 we do not know it, except for α(Γ) ≥ α₀ and for the groups of Corollary 2." Then add the sentence on Peng–Wu from F13.

**F2. §8 (2), last part. Imprecise; minor.** "§5 would need slightly more than d/2" is true only if both measures are made to grow. §5 lets one of them grow and leaves the other at dimension p−1+η; then one needs p+1−η+ε″, as the remark at the end of §5 says.
*Corrected text:* "they give growth to dimension d/2−ε′, while the last step of §5 needs two measures whose dimensions add up to more than d."

**F3. §0, definition of β_S^*. Wrong for p=1; minor.** "φ:S→S^p conformal" is no condition for p=1, since every diffeomorphism of a circle is conformal, and Lemma 6.1 covers only Möbius maps. The case p=1 is used in Theorem G and Remark 2.
*Corrected text:* "where φ is the restriction to S of a Möbius map of S^d with φ(S)=S^p".

**F4. §9, the parenthesis on Cantor sets. Missing credit; minor for the mathematics, but it should be fixed before the text is made public.** The remark is correct (§6 below). The example is due to Dyatlov and Jin, arXiv:1608.02238v3, Proposition 3.17: for the alphabet a₀+{0,…,L−1}, 2 ≤ L ≤ 2√M, the exponent is ≤ 1/2−δ+𝐊L²/(M log M). With L=⌊M^δ⌋ this is a gain O(M^{2δ−1}/log M) for the same sets. The object's bound O(M^{4δ−2}/log M) is a sharper form, obtained by centring the digits. Two papers that the object cites name this proposition for the same purpose: Bourgain–Dyatlov (arXiv:1704.02909v2, Remark 5 after Theorem 1) and Cohen–Dyatlov (arXiv:2609.30261v2, §1.1).
*Suggested text:* "This example is due to Dyatlov and Jin (arXiv:1608.02238v3, Proposition 3.17), who obtain O(M^{2δ−1}/log M); centring the digits gives O(M^{4δ−2}/log M). For 1/2<δ<1 see Kangabire (arXiv:2406.06815v1, Theorem 1), who has a gain that is exponentially small in M^{2δ−1}."

**F5. (Q2). Wrong place of a citation; minor.** Sullivan's Theorem 7 is quoted in [DZ] in §1.3, not in §5; §5.1 cites Sullivan without a number. ALLDIM adds here that for groups with torsion one passes to a torsion-free subgroup of finite index, which has the same μ. The object allows torsion and [DZ] treats manifolds, so the remark is needed; it is missing in the object.
*Corrected text:* "(Sullivan 1979, Theorem 7, as quoted in [DZ, §1.3]; if Γ has torsion, pass to a torsion-free subgroup of finite index, which has the same μ)".

**F6. §9. Related work is missing. Minor for the mathematics, but it should be added before the text is made public.**
- *Z. Tao*, arXiv:2403.19550v2, Theorem A.1 (appendix), is named neither here nor in P402 and ALLDIM. It gives an essential gap for every convex cocompact Γ\H^{d+1} whose limit set contains no round circle, without a condition on δ_Γ; the size depends on Γ. Tao calls it an open problem whether manifolds whose limit set contains a round circle have an essential gap. For δ_Γ ≤ d/2 the answer is yes by Peng–Wu (doi:10.5281/zenodo.25736469, Theorem 1.1; in §1.3 they derive the mere existence of the gap from Dyatlov–Jin and Backus–Leng–Tao by passing to the smallest sphere). Corollary 1(c) gives it for odd d ≥ 3 and δ_Γ ≤ d/2+ε(d), with a size that depends only on d. §9 should say so, and §8(4) should name Tao's theorem.
- *Jin–Zhang–Zhang*, arXiv:2601.19663v1, Proposition 3.16, prove the exponent 1/2 for Λ=S¹ ⊂ S² by treating the normal variable as a parameter. This is the inequality "≥" of Theorem G for d=2, p=1, Λ=S. It belongs beside the example of Bourgain–Dyatlov, §1.1, who state this case.
- Backus–Leng–Tao (arXiv:2302.11708v3), Naud, Stoyanov, Khalil (arXiv:2404.09424v2) and Cohen (arXiv:2305.05022v2) are not mentioned, although ALLDIM §11 (the first four) and P402 (Cohen) credit them. Add them, or refer to the lists there.
- One could also quote Baker–Khalil–Sahlsten (arXiv:2407.16699v3, introduction), who say of an improvement independent of the doubling constant "à la Bourgain and Dyatlov" that the question "remains open in higher dimensions". Theorem U answers it for odd d and δ_Γ>(d−1)/2.

*Suggested text:* "Tao (arXiv:2403.19550v2, Theorem A.1) obtains from Cohen's theorem (arXiv:2305.05022v2) an essential gap if Λ_Γ contains no round circle, without a condition on δ_Γ; its size depends on Γ. Corollary 1(c) has no condition on Λ_Γ, but needs odd d and δ_Γ ≤ d/2+ε(d). For Λ=S¹ ⊂ S² the exponent 1/2 is proved by Jin–Zhang–Zhang (arXiv:2601.19663v1, Proposition 3.16)."

**F7. Theorem U, scope. Not an error.** For δ_Γ ≥ d/2+ε(d,η) the statement follows from β_d^* ≥ 0. Its content is the range (d−1)/2+η ≤ δ_Γ<d/2+ε(d,η). §8(4) says this for the gap only; one sentence in §0 would help.

**F8. §0, sentence after Corollary 1. Missing word.** "a hyperbolic 4-manifold" should be "a convex cocompact hyperbolic 4-manifold".

**F9. §0, "0 ≤ e(Γ) ≤ δ_Γ". Correct, not sharp.** [DZ], remark after Definition 1.1 and §5.1, shows that no exponent above d/2−δ_Γ/2 is possible. So e(Γ) ≤ δ_Γ/2.

**F10. Cosmetic.**
- §8, "Not settled" (1): "nor a family of groups along which it degenerates" should read "nor a family of groups with fixed δ_Γ along which it degenerates". For δ→0 Peng and Wu have such a family, as §9 says.
- §8(4): "≤ 0" is "<0".
- Step 1 of Proposition 4.1: the difference a−b−m lies in {0,ϱ}^d; the larger set in the text is harmless.
- Proof of Theorem U: the letter B denotes both the operator and the tuple (b₁,…,b_k).

**F11. Remark 2. Correct; optional addition.** A deposit of 28 December 2026 (Wu–Peng, doi:10.5281/zenodo.25705508, version 1.1.0, Theorem 1.2) claims the exponent (4−7δ)/12 for 2/5<δ<4/7. By (7.1) it would give e(Γ) ≥ (5δ_Γ−2)/12, that is 1/24 instead of 1/40 at δ_Γ=1/2. I did not check that proof.

**F12. §9, Cantor remark. Optional.** With K=⌊M^δ⌋ the dimension δ_M is not exactly δ. For a statement at one fixed rational δ=a/b take K=n^a, M=n^b; then δ_M=δ.

**F13. §8(2), §8(3), §9. Parallel work on closed hyperbolic manifolds is missing. No effect on the proofs, but important for what may be called new or open.** Three recent preprints, as far as I know none of them refereed, treat the operator with the phase w log|x−y| between two subsets of the boundary sphere when the two dimensions add up to about the dimension of the sphere. (Their n is our d.)
- *Wu–Peng*, doi:10.5281/zenodo.25676373, version 1.0.0 (27 December 2026): closed hyperbolic three-manifolds, that is d=2.
- *Peng–Wu*, "A uniform gap above half entropy for quantum limits on closed hyperbolic manifolds", version 2.0.0 (27 December 2026): every d ≥ 2, with an explicit increment.
- *Wu–Peng*, "An explicit polynomial excess over half entropy on closed real hyperbolic manifolds", version 1.0.0 (28 December 2026): d ≥ 3, with the larger increment 2^{−3256}d^{−88}.

They prove lower bounds for the entropy of quantum limits and do not mention limit sets. But the second one isolates a statement about arbitrary sets X,Y (Section 2.4 there, the two exclusions under condition (I)). Suppose N_{h^v}(Y∩B(y,h^u)) ≤ h^{−(f(v)−f(u))−o(1)} for 0 ≤ u ≤ v ≤ 1, and the same for X with g; suppose also that f and g are close to one line pt and that f(1)+g(1) is close to d. Then ‖1_XB_h1_Y‖ ≥ h^{o(1)} is impossible, for odd and for even d.

*Consequence for limit sets.* (I derived it myself. The authors do not state it, and I did not check their proofs.) Take X=Y=Λ_Γ(C₁h^ρ), with ρ<1 close to 1 depending only on d, and f(t)=g(t)=p′t, p′=max(δ_Γ,d/2).
- The covering bounds hold by regularity. The constant of Γ is absorbed in h^{−o(1)}, and the scales below h^ρ cost only a factor h^{−d(1−ρ)}.
- The excess f(1)+g(1)−d=2p′−d is as small as required if δ_Γ ≤ d/2+c(d).
- Their inequalities (7) and (9) hold automatically, because g(t)−[dt−f(1)+f(1−t)]=(2p′−d)t.
- Their sampling step (Section 3.1) needs only a norm ≥ h^{τ/40}, τ the number of condition (I). It depends only on d here: for odd d take k=(d+1)/2, z=1, γ=1/8, τ=1/(8C⁴) and the first exclusion; for even d take k=p=d/2, z=1, γ=1/8, τ=Γ and the second one (C and Γ are their constants).

So their argument, if it is correct, gives for every d ≥ 2 a number c(d)>0 such that
 (i) β_d^*(Λ_Γ) ≥ c(d) for every convex cocompact Γ with δ_Γ ≤ d/2+c(d), hence by (Q8), for torsion-free Γ, an essential gap of every size below c(d);
 (ii) e(Γ) ≥ c(d)/2 if |δ_Γ−d/2| ≤ c(d)/2.

This is Corollary 1(c), and Theorem U near δ_Γ=d/2, also for even d. It does not give Theorem U for (d−1)/2<δ_Γ<d/2−c(d), because there one needs a gain over the positive exponent d/2−δ_Γ and not over 0. There is no conflict with ALLDIM, Theorem D(b), where δ_Γ ≤ (d−1)/2.

The constructions are related too: scalars from words in conformal matrices |t_x|²R_{t_x}R_{t_0} (their Section 5; Proposition 3.1 allows arbitrary rotational parts, but needs norms that do not concentrate), growth of both sets beyond dimension d/2 against the total dimension d (their Section 7; compare Propositions 4.1 and 5.1), and a common round sphere (their Section 6; compare P402 for d=2).

*Suggested text for §9:* "Wu–Peng (doi:10.5281/zenodo.25676373, version 1.0.0, and *An explicit polynomial excess over half entropy on closed real hyperbolic manifolds*, version 1.0.0) and Peng–Wu (*A uniform gap above half entropy for quantum limits on closed hyperbolic manifolds*, version 2.0.0), of 27 and 28 December 2026, bound the entropy of quantum limits from below. For this they exclude a norm ≥ h^{o(1)} of the operator with the phase w log|x−y| between two sets with covering bounds and total dimension close to d, for every d ≥ 2. They do not treat limit sets. With f(t)=g(t)=max(δ_Γ,d/2)t their argument would give Corollary 1(c), and Theorem U for δ_Γ close to d/2, also for even d. We have not checked these proofs. Theorem U contains in addition the range (d−1)/2<δ_Γ<d/2−c(d), d odd."
*§9, "New":* "Theorem U and Corollary 1 for d ≥ 3 (for δ_Γ close to d/2 see the remark on Wu–Peng and Peng–Wu below)".
*Addition to §8(2):* "For δ_Γ close to d/2 the argument of Peng–Wu (see §9) would settle the case of even d."
*Addition to §8(3), optional:* Wu–Peng (28 December 2026) give an explicit constant for the corresponding entropy bound.

**F14. §9, item on Cladek–Tao. Imprecise; minor.** "For arbitrary regular sets the gain has to depend on the regularity constant, already for d=1" holds for the Fourier transform, which the example uses. It does not hold in general for the phase log|y−y′| of the object. For d=1 and 2/5<δ<8/15, Cohen and Dyatlov (arXiv:2609.30261v2, Theorem 1.4) have an exponent that depends only on δ, for all δ-regular sets; only the factor in front depends on the regularity constant. They stress this difference between the two phases. For δ close to 1/2 see also their arXiv:2610.37549v1, Theorem 1.1. If the argument in F13 is correct, the same is true for every d ≥ 2 and δ close to d/2, because it uses only covering bounds. So the dependence can disappear for two reasons, the group structure or the nonlinear phase, and the text names only the first.
*Corrected text:* "For the Fourier transform and arbitrary regular sets the gain has to depend on the regularity constant, already for d=1. (…) For the phase log|y−y′| this is not so in general: for d=1 and 2/5<δ<8/15 see Cohen–Dyatlov, Theorem 1.4."

All repairs are complete; they are changes of text only.

## 3. Section 4

**Preliminaries.** Splitting a cube into boundedly many pieces of diameter ≤ ϱ gives Q(ν) ≤ C∫ν(B(x,ϱ))dν; the other inequality is 2uv ≤ u²+v². In (4.1) the first bound holds because g^{-1}□_m meets boundedly many cubes, the second by convexity, the third by the second applied to translates.

**Order of the constants.** ε₀=c₆=ε′/(4p) → (s,ε₄) from Proposition 3.1, which do not depend on C₀ → ε₃ → k₁=⌈(p+1)/ε₃⌉ and ε₅=ε₄ → ϱ₀. The exponents hidden in ⪅ depend on d, η, κ, ε′ (through s and p), not on ε₃ or k₁. The bounded constants do depend on k₁, hence on ε₃, but they are absorbed by small ϱ. There is no circle. The conditions on ε₃ are Cε₃<ε₄, Cε₃<c₆η and Cε₃<ε′/2.

**Choice of j.** If every step gained ϱ^{ε₃}, then Q(ν_{k₁})<ϱ^{p+1}. This contradicts Q(ν_{k₁})>ϱ^{p−ε′}. Then (4.3) follows from (4.1).

**Step 1 (from measures to sets).**
- Q(ν_j) ≤ C‖f∗f^-‖₂² is correct.
- Young's inequality leaves 1−0.2−0.02 ≥ 1/2 of K₀^{-1/2}q^{1/2}.
- The levels lie in [K₀^{-2},K₀²], so one pair of level sets has energy ⪆ q^{-3} and both sets have ≈ q^{-1} elements.
- (Q4) is used with α, L ≈ 1 and ε′=1, so its exponents are absolute. Since the two sets have comparable size, the symmetric theorem would also suffice.
- Ruzsa's and Plünnecke's inequalities give (4.4). The ball bound for 𝖠′ follows from ν′(□_m) ⪆ q and the ball bound for ν′.

**Step 2.** Cauchy–Schwarz gives g₀, and θ(𝒢₂) ≥ u²/2. 𝒢₂ is a Borel set. Markov's inequality gives ν(H) ≤ u²/4 with λ ⪅ q. After removing H the set still has mass ≥ u²/4, and each ball of radius ϱ/2 that meets it has mass ≤ λ; this is (4.5). Ruzsa's inequality with X=𝖠, Y=𝖡, Z=g̃𝖠 gives N(𝖠+g̃𝖠) ⪅ N(𝖠).

**Step 3.** g^{-1}g′=g̃(g̃′)^{-1} is correct. Lemma 30 of He is used a number of times that depends only on s. I re-derived its part (ii): sums by Plünnecke–Ruzsa, products by covering b𝖠 with ⪅ 1 translates of 𝖠−𝖠. The error ϱ in Proposition 3.1 is allowed by part (i). This gives (4.7).

**Step 4.** The number of quadruples, the passage to pairs, Fubini in t, (4.8) and the Jacobian ≥ ϱ^{pc₆} are correct. pc₆+pε₀=ε′/2, and (4.9) is impossible if Cε₃<ε′/2.

**Integers.** The proposition gives growth from a ball condition of dimension p−1+η, η>0, up to p−ε′, and no more.
- A (p−1)-plane with scalar matrices does not grow; it violates the hypothesis.
- A p-plane with scalar matrices does not grow beyond p, so p is the natural end.
- A (p−1)-plane times a Cantor set of dimension η satisfies the hypothesis and grows to p. The Cantor set supplies the last independent direction in (4.8).
- A set invariant under all rotations, such as {|x|∈C} ⊂ R³, has dimension ≥ 2, so p=3 there. A set invariant under rotations about an axis can have dimension between 1 and 2 (p=2); it grows at least to 2.
- Cantor sets with few digits in a large base M satisfy the ball condition with a constant that depends on M. This affects only ϱ₀.

I could not break the statement.

## 4. Second derivation of the critical step (Step 4 of Proposition 4.1)

I regard the passage from (4.7) to the contradiction as the critical step. Here is a proof by duality. It uses neither Plünnecke's inequality for p𝖠−p𝖠 nor the sets T(a′,b′).

*Given:* a ϱ-separated set 𝖠_ϱ ⊂ B(0,C) with N₁ points and normalised counting measure σ; σ(B(x,r)) ⪅ r^{p−1+η} for ϱ ≤ r ≤ 1; N(𝖠_ϱ+t𝖠_ϱ) ⪅ N₁ for 0 ≤ t ≤ t₀=ϱ^{ε₀}. *Claim:* if Cε₃<c₆η, then N₁ ⪆ ϱ^{-p+p(ε₀+c₆)}.

1. Let Φ ≥ 0 be a Schwartz function with Φ ≥ 1 on B(0,2) and Φ̂ ≥ 0 supported in a ball B(0,R_d). There are ⪆ N₁³ quadruples with |a+ta′−b−tb′| ≤ 2ϱ, so N₁^{-1} ⪅ ∫Φ((x+tx′−y−ty′)/ϱ)dσ⁴=(2π)^{-d}∫|σ̂(tξ)|²dω(ξ), where dω=ϱ^dΦ̂(ϱξ)|σ̂(ξ)|²dξ. As 𝖠_ϱ is ϱ-separated, ω(R^d)=(2π)^d∫∫Φ((x−y)/ϱ)dσdσ lies between cN₁^{-1} and CN₁^{-1}. Let ω₁=ω/ω(R^d). Then ∫|σ̂(tξ)|²dω₁ ⪆ 1 for all t∈[0,t₀].
2. Average over t. With E_ξ={(x,y): |ξ·(x−y)| ≤ R} we have t₀^{-1}∫₀^{t₀}|σ̂(tξ)|²dt ≤ σ²(E_ξ)+2/(t₀R). Take R=ϱ^{-ε₀−C″ε₃} with C″ large. Then ∫σ²(E_ξ)dω₁ ⪆ 1.
3. By Jensen's inequality and Fubini, 1 ⪅ ∫σ²(E_ξ)^pdω₁=∫ω₁{ξ: |ξ·z_i| ≤ R for 1 ≤ i ≤ p}dσ^{2p}, z_i=x_i−y_i.
4. Let w=ϱ^{c₆}. The tuples for which some z_i is within w of span(z₁,…,z_{i−1}) have σ^{2p}-mass ⪅ w^{-(p−1)}w^{p−1+η}=w^η. This is negligible if Cε₃<c₆η. So there is a tuple with |z₁∧⋯∧z_p| ≥ w^p and ω{ξ: |ξ·z_i| ≤ R for all i} ⪆ N₁^{-1}.
5. Since dω ≤ Cϱ^d1_{|ξ| ≤ R_d/ϱ}dξ, the left side is ≤ Cϱ^d·ϱ^{-(d−p)}·R^p/|z₁∧⋯∧z_p| ⪅ ϱ^{p−pε₀−pc₆}. ∎

With ε₀=c₆=ε′/(4p) this is N₁ ⪆ ϱ^{-p+ε′/2}, against N₁ ⪅ ϱ^{-p+ε′}. The numbers are the same as in the object.

## 5. Section 5

**Proposition 5.1.**
- *Normalisation.* Correct; the double integral changes at most by the factor C₀².
- *(5.2), (5.3).* Correct. ν_j is the law of the difference of two independent copies of ν′_j, and θ_j is the law of X_j^T.
- *One matrix is left.* As j ≤ k₁=k−1, the matrix X_{j+1} is still available for the last step.
- *(5.4).* Correct. With Mϱ=1 the factor φ̂(w) is the right one, and P_H(B(w,Rϱ)) ≤ C(Rϱ/ρ₀)^{p−1+η} for w in the support of P_H.
- *Exponents.* [−(2p−1)+(p−η/2)+(p−1+η)]/2=η/4. With ρ₀=ϱ^{η/(4p)} there remain ϱ^{η/8} and ϱ^{κη/(4p)−ε₅}. So c=κη/(16p) and ε₆=2^{-k₁−1}c are correct. Decreasing ε₅ at the end only strengthens the hypothesis of Proposition 4.1.

*Second derivation of (5.4), with the roles of ν and P_H exchanged.* Let ν̂_M(w)=∫e^{iM⟨ζ,w⟩}dν(ζ). Then |I(H)|² ≤ ∫|ν̂_M|²dP_H. Since ν has compact support, |ν̂_M(w)|² ≤ C∫|ν̂_M(w−ϱv)|²ψ(v)dv with a rapidly decreasing ψ. So |I(H)|² ≤ C∫|ν̂_M|²D, where D ≤ Cϱ^{-d}(ϱ/ρ₀)^{p−1+η}, and D is O(ϱ^{2d}) outside a fixed ball, with rapid decay. Finally ∫_{|w| ≤ C}|ν̂_M|²dw ≤ CQ(ν). This is (5.4) again.

**Role of odd d.** For d=2p−1 the two dimensions p−η/2 and p−1+η add up to d+η/2>d. For d=2p they add up to d−1+η/2, and even two measures of dimension p−ε′ give only d−2ε′.

**Reduction of the FUP to (5.5).** I re-derived Step 2 of ALLDIM §9.1. It uses only the bound for B, uniformly in v₁,v₂. One covers Λ(C₁h^ρ) by ≤ Ch^{-d(1−ρ)} translates of Λ(h) and loses the factor h^{-2d(1−ρ)}, which is allowed since ρ may tend to 1.

**Proof of Theorem U.**
- Tsτ^{2k}=M, because 1/3−2k/(6k+3/4)=(1/4)/(6k+3/4). Also s ≤ τ.
- ‖B_{a₀}‖⁴ ≤ ∫∫|K|², and (5.6) implies (5.5).
- The linearisation, 𝖽, and the error s+T^{-1/3}+τ in (5.7) are correct.
- The tuples that are not good contribute ≤ Cs^{2δ}(M^{-ε_bκ}+M^{-2ε₂}). Proposition 2.3 is used exactly as stated: with the same M=τ^{-1/4}, for the fixed a₀∈S_s, and for every a_{j−1}∈S_τ.
- (5.1) holds with ε_b=ε₂=ε₅/2.
- ν₀ and P₀ satisfy the ball bounds uniformly in a₀, A, v₁, v₂ and T. The linearisation error in the exponent is O(τM)=O(τ^{3/4}).

**Does ε depend on Γ? No.** The chain is (d,η) → κ=κ₁(d,η) → (k,ε₅,ε₆) → ε_b=ε₂=ε₅/2. (5.6) holds with c=min{ε_bκ, 2ε₂, ε₆, 3}. So ‖B‖ ≤ CM^{-c/4}=CT^{-ε} with ε=c/(96k+12). The conditions τ ≤ τ₀(Γ,ε_b), M ≥ M₀(C₀) and "τ small depending on Γ and k" only mean T ≥ T₀(Γ,χ). Smaller T are covered by the constant C.

## 6. Quoted results, and the Cantor remark

- **(Q1)(b), (c), (d)** are ALLDIM, (2.3)–(2.5), Lemma 2 and §9.1, Step 2. Exact. The parts of (Q1)(a) that §5 uses agree with ALLDIM, Lemma 1(iii).
- **(Q4)** agrees with Khalil, arXiv:2305.00527v3. **(Q5)**, which Section 4 uses, agrees with He, arXiv:1611.09639v2, Lemma 10 and Lemma 30.
- **(Q6)** is P402, Theorem 6(a); **(Q7)** is ALLDIM, Theorem D(a), (b). Exact. In D(b) the group has δ_Γ=δ exactly, as Corollary 1(a) needs.
- **(Q8).** [DZ], arXiv:1504.06589v3, Definition 1.1 and Theorem 3, are stated for β>0 and for every convex cocompact Γ in "the isometry group PSO(1,n)" (§4). Non-orientable quotients are not discussed there, and the appendix works with positively oriented frames; so I read the theorem as one for orientable manifolds. The object covers the other case by the subgroup Γ⁺, and this argument is correct. It states the condition β>0, and β>0 holds wherever (Q8) is used.
- **(Q9)** agrees with Cohen–Dyatlov, arXiv:2609.30261v2, Theorem 1.2; ρ depends only on δ and β.
- **The Cantor remark in §9 is correct.** Centring the digits multiplies the matrix entries by unimodular functions of the row and of the column. The cross terms whose powers of M add up to ≥ k are trivial. Each of the k factors is ≥ M^{-(1/2−δ_M)}(1−CM^{4δ−2}).

## 7. Section 7

- **Normalisation.** Correct (Baire).
- **Corollary 1(a).** For δ ≤ (d−1)/2 the infimum is 0 by (Q7)(b), applied for every η′>0, together with e(Γ) ≥ 0. For δ>(d−1)/2 use Theorem U.
- **Corollary 1(b).** Correct. **(c)** Both cases are correct. In the second case δ_Γ ≥ (d−1)/2+1/4, δ_Γ<d, and the exponent is ≥ ε₀−ε(d)=ε(d)>0.
- **Lemma 7.1.** Correct. The kernel fixes the points of H_S, so it is finite; it changes neither the limit set nor the exponent. The map g ↦ g⊕r^{σ(g)}, σ the orientation character, is a homomorphism because r²=1.
- **Corollary 2.** (7.1) is Theorem G and the definition of e. In (ii) and (iii) the case Λ_Γ=S and the change to an orientation preserving group are handled correctly. In (iv) the sphere exponent does not depend on the normalisation (ALLDIM §9.1). Λ_Γ=S^d is excluded automatically in the last statement, because then d/2−δ_Γ+e(Γ)=β_d^*(S^d)=0.
- **Corollary 3.** The passage to a constant p and the three exclusions are correct.
- **Remark 1.** Correct: the phase is constant on Σ and the condition on ∇φ in ALLDIM's definition of κ(Γ) holds. **Remark 2.** 2/5−3δ/4−1/2+δ=δ/4−1/10. **Remark 3.** Correct.

*Tests.* Λ=S² ⊂ S³: β^\*=1/2, e=1. Λ=S¹ ⊂ S³: β^\*=1, e=1/2=δ−p/2; the analogous case S¹ ⊂ S² is the example in Bourgain–Dyatlov §1.1 and is proved by Jin–Zhang–Zhang, Proposition 3.16. For two linked circles in S³ the block of the operator has norm of order h^{-3/2}h²=h^{1/2}, so e=0. This is the threshold δ=(d−1)/2. An attempt to break Theorem U just above it: thicken both circles to tubes of radius h^{1−η/2}, 0<η<1, which have the volume of a set of dimension 1+η at the scale h. Up to a harmless smooth factor the kernel then splits into two restriction operators for the circle, and the norm of the block is ≲ h^{1/2−η/2}, against the volume bound h^{1/2−η}. So there is a gain h^{η/2}, and the attempt fails, as it should. (This is a computation at one scale, not a proof.)

## 8. Sections 0, 8, 9: novelty

**Theorem G seems to be new, and so does Theorem U for (d−1)/2<δ_Γ<d/2−c(d).** Near δ_Γ=d/2 the argument of Peng–Wu would also give Theorem U (F13). I found no stated gain for limit sets that depends only on δ and d for d ≥ 3, and no exact formula like Theorem G. The case Λ=S¹ ⊂ S² of Theorem G is known (Bourgain–Dyatlov, §1.1; Jin–Zhang–Zhang, Proposition 3.16). What the works contain:

| Work | Content, compared with the object |
|---|---|
| Bourgain–Dyatlov, arXiv:1704.02909v2 | d=1; the gain depends only on δ and can be chosen increasing. Quoted correctly. |
| Cladek–Tao, arXiv:2012.02747v4 | Gain for all regular sets, d odd, δ near d/2; depends on the regularity constant. Quoted correctly. |
| Peng–Wu, doi:10.5281/zenodo.25736469, v1.0.1 | Lower bound in terms of A and a; degeneration only through groups with δ→0; reduction of the gap to the smallest sphere. Described correctly, and credited. |
| Khalil, arXiv:2305.00527v3 | Flattening and exponential mixing; constants depend on the non-concentration parameters of μ, for the mixing theorem near proper generalised sub-spheres (Remark 1.3 there). Described correctly in substance. |
| Baker–Khalil–Sahlsten, arXiv:2407.16699v3 | Zariski dense Γ, δ ≤ d/2; ε depends on the constants (C,α) of affine non-concentration. Described correctly. |
| Backus–Leng–Tao, arXiv:2302.11708v3 | Zariski dense Γ; ε₀ depends on the regularity and nonorthogonality constants. Not mentioned (F6). |
| Cohen, arXiv:2305.05022v2 | FUP for sets that are porous on lines; the exponent depends on the porosity. Not mentioned (F6). |
| Tao, arXiv:2403.19550v2, Theorem A.1 | Essential gap if Λ_Γ contains no round circle, no condition on δ_Γ; its size depends on Γ. Not mentioned (F6). |
| Kim–Miller, arXiv:2503.01528v2 | Semiclassical measures on compact hyperbolic manifolds; no uniform gap. |
| Jin–Zhang–Zhang, arXiv:2601.19663v1 | Explicit gap for quasi-Fuchsian groups (d=2); depends on the porosity. Proposition 3.16 is the case Λ=S¹ ⊂ S² of Theorem G. Not mentioned (F6). |
| Cohen–Dyatlov, arXiv:2609.30261v2, Theorem 1.4 | d=1, phase log\|x−y\|: a gain that depends only on δ for all δ-regular sets, 2/5<δ<8/15. Only Theorem 1.2 is used (F14). |
| Wu–Peng, doi:10.5281/zenodo.25676373, v1.0.0 | Entropy of quantum limits on closed hyperbolic three-manifolds; d=2. Not mentioned (F13). |
| Peng–Wu, *A uniform gap above half entropy …*, v2.0.0 | The same for every d ≥ 2; would give Theorem U near δ_Γ=d/2. Not mentioned (F13). |
| Wu–Peng, *An explicit polynomial excess …*, v1.0.0 | The same for d ≥ 3 with an explicit constant. Not mentioned (F13). |

**Search up to 30 December 2026.** arXiv: "fractal uncertainty" (all 51 hits); combinations of essential spectral gap, resonances, convex cocompact, limit set, critical exponent, Patterson–Sullivan, Fourier decay, sum-product, flattening and hyperbolic manifolds; recent submissions by the main authors. Zenodo: "fractal uncertainty", "convex cocompact", "limit set", "essential spectral gap", "Patterson-Sullivan", and the versions of the deposits of Peng and Wu; two of these (25705508 and 25716828) concern d=1 only. Hexagon (hexagonmath.org): 27 queries, among them "fractal uncertainty" (three hits: Wu–Peng, 2612.10012v1 of 28 December 2026, the same work as the deposit in F11; Peng–Tang–Zheng and Wang, both on porous scales), "convex cocompact", "limit set", "spectral gap", "Patterson-Sullivan", "Fourier decay", "sum-product". Also a general web search, the reference lists of the works read, and the public GitHub repositories of Wu and Peng; the last two led to the texts of F6 and F13. In the list of these repositories, 66 mention hyperbolic geometry, spectral gaps or the uncertainty principle; I went through their titles and descriptions and looked into two more texts by Peng and Wu, on damped waves on closed manifolds (the gain depends on the metric and the damping) and on resonance gaps for prevalent metrics of negative curvature. Neither has a statement on limit sets of hyperbolic groups. Kelmer–Khalil–Sarkar (arXiv:2603.20552v1; Zariski dense Γ, δ>d/2, no bound in terms of δ alone) and Cunningham (arXiv:2609.28853v1; complex hyperbolic manifolds) contain nothing of this kind. No work found states a gain for limit sets that depends only on δ and d for d ≥ 3, or a formula like Theorem G. A search cannot prove novelty.

**Other sentences.** Apart from the findings, every statement of §§0, 8 and 9 that I could check is true. The sentence that §§2–6 were read a second time cannot be checked.

## 9. Numerical checks (evidence only, not part of any proof)

- `check3.py` gives 0.79838, 0.79766, 0.79789 against the predicted 0.79789. `cantor_gain.py` runs and agrees with the text.
- Own test of the Cantor remark for M=16,…,4096: (gain·log M)/(K⁴/M²) lies between 0.107 and 0.136. A Taylor expansion predicts the limit π²/72 ≈ 0.137.
- Own Monte Carlo test of Proposition 4.1 in R³ (1.5 million samples, slopes between the scales 2^{-4} and 2^{-6}, norms distributed on 1+C, C a Cantor set of dimension 1/2):

| ν₀ | matrices | dimension of ν₀, ν₁, ν₂, ν₃ |
|---|---|---|
| line | scalars | 1.00, 1.00, 1.00, 1.00 |
| line × C | scalars | 1.50, 1.99, 2.00, 2.00 |
| plane | scalars | 2.00, 2.00, 2.00, 2.00 |
| plane × C | scalars | 2.50, 2.98, 3.00, 3.00 |
| C on a line | scalars | 0.50, 0.99, 1.00, 1.00 |
| circle × C | rotations about the axis | 1.46, 2.97, 3.01, 2.99 |
| C on a line | all rotations | 0.50, 3.00, 3.01, 2.95 |

This agrees with the discussion of integers in §3.

## 10. Limits of this audit

- Sections 2, 3 and 6 are not my part. Their statements are used exactly as they are stated. I also went through their proofs once, line by line, and found no error; this does not replace the report of the other referee.
- P402 and ALLDIM were used only through the quoted statements. I re-derived ALLDIM §9.1, Step 2, and He's Lemma 30(ii).
- Not checked: the proofs of Kangabire, of Tao's Theorem A.1 (I read the appendix, but not line by line), of the deposits 25705508 and 25736469, and of the three entropy texts in F13; the original papers of Sullivan, Naud and Stoyanov.
- I read the three entropy texts of F13 in the authors' public GitHub repositories and did not compare them with the files on Zenodo.
- I did not read other reports on this text.

## 11. Sources

- *Read in the source files at the places cited:* Dyatlov–Zahl 1504.06589v3 (11 May 2016); Dyatlov–Jin 1608.02238v3 (22 March 2017); Bourgain–Dyatlov 1704.02909v2 (17 May 2017); He 1611.09639v2 (17 October 2017); He–de Saxcé 1806.06375v3 (27 January 2021); Cladek–Tao 2012.02747v4 (22 June 2021); Backus–Leng–Tao 2302.11708v3 (9 October 2023); Kangabire 2406.06815v1 (10 June 2024; introduction and Theorem 1); Khalil 2404.09424v2 (25 July 2024; introduction); Cohen 2305.05022v2 (5 October 2024); Baker–Khalil–Sahlsten 2407.16699v3 (20 December 2024); Khalil 2305.00527v3 (28 December 2024); Kim–Miller 2503.01528v2 (22 April 2025; introduction); Jin–Zhang–Zhang 2601.19663v1 (27 January 2026; introduction and Section 3.3); Tao 2403.19550v2 (11 February 2026; appendix); Kelmer–Khalil–Sarkar 2603.20552v1 (20 March 2026; introduction); Cohen–Dyatlov 2609.30261v2 (18 December 2026; Section 1) and 2610.37549v1 (27 October 2026; introduction and Section 3.1); Wu–Peng, Zenodo 25705508 v1.1.0 and 25716828 v1.0.0 (28 December 2026; introductions and statements); Peng–Wu, Zenodo 25736469 v1.0.1 (29 December 2026); Wu–Peng, Zenodo 25676373 v1.0.0 (27 December 2026; read on GitHub, commit cb1bb902); Peng–Wu, "A uniform gap above half entropy …", v2.0.0 (27 December 2026; GitHub, commit c155a6ee); Wu–Peng, "An explicit polynomial excess …", v1.0.0 (28 December 2026; GitHub, commit b92f5948; introduction).
- *Abstract and main theorem only:* Peng–Wu, "Damped wave essential spectral gaps beyond the topological pressure line in dimension at least three", v1.0.1 (29 December 2026; GitHub).
- *Abstract only:* Cunningham 2609.28853v1 (23 September 2026); Peng–Wu, "Prevalent Essential Scattering and Pollicott–Ruelle Resonance Gaps Beyond Half Topological Pressure", v1.0.0 (28 December 2026; GitHub).
- *Named after the lists in P402, ALLDIM and [DZ], not read:* Naud, Stoyanov, Sullivan.
