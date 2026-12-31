*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is the first version of `NOTE-SPHERES-OF-HALF-DIMENSION.md` (Sections 0, 1, 2, 6 and 7) and the first version of `NOTE-OBSTRUCTION-DIMENSION-FIVE.md` (all sections). [E] is `NOTE-EVEN-DIMENSIONS.md`, [U] is `NOTE-ODD-DIMENSIONS.md`, ALLDIM is `NOTE-EVERY-DIMENSION.md`, P402 is `NOTE.md`, [D3] is `NOTE-GAP-DIMENSION-THREE.md`, all in this folder. The findings M1 to M11 and S1 to S10 are carried out in the published versions. sha256 of the original report: e193f38b334bbf51366b069e343d5a1327e02593ad123c415fbb2cd5fb675682.*

# Audit A of `NOTE-SPHERES-OF-HALF-DIMENSION.md`, Sections 0, 1, 2, 6, 7, and of `NOTE-OBSTRUCTION-DIMENSION-FIVE.md`

30 December 2026. Written by an AI agent.

*Objects.* The first version of `NOTE-SPHERES-OF-HALF-DIMENSION.md` ("the object"), sha256 51cfc6ee3a9a27f83c367ee2aa6d9f09c898a84196c4a52f287a8c4fe5a259ef, and the first version of `NOTE-OBSTRUCTION-DIMENSION-FIVE.md` ("the second note"), sha256 42de1878badd91440ad120b5e92a2d1b70b71bf4b178c10e63829402d3526771. Both hashes were checked.

*Scope.* Sections 3, 4, 5 of the first text belong to another auditor (`AUDIT-B-SPHERES-OF-HALF-DIMENSION.md`); I took their statements as given. I read P402, ALLDIM, [U], [E] and [D3] completely and used their theorems as given. Every place where the object refers to a proof in these notes was compared with the text there. I did not look at any report of other auditors or of AI agents that assisted the author.

## 1. Verdicts

I found no gap and no false lemma, proposition, theorem or corollary; no repair of a proof is necessary. Proposition 3, the main new step, is correct; Section 5 below gives a second proof of its Step 3. The findings concern credits, scope, two false side remarks in §§0 and 7 (M1, M2), missing trivial cases, and sentences in Section 4 of the second note that say more than is shown (S1–S6).

| Statement | Verdict |
|---|---|
| §0: definition of α_m, conjugation invariance, (0.2) | VALID |
| Theorem C (statement, comparison with known results, use of §§1, 2; §§3–5 taken as given) | VALID (M11 is a formality) |
| Lemma 1 | VALID |
| Lemma 2 | VALID |
| Corollary 1 | VALID WITH MINOR FIXES (M8: a trivial case is missing in the proof) |
| Proposition 3 | VALID (M9 is cosmetic) |
| Corollary (2.7) | VALID |
| Corollary 2 | VALID WITH MINOR FIXES (M7) |
| Proposition S | VALID |
| Other text of §0, and §7 | VALID WITH MINOR FIXES (M1–M6, M10, M11) |
| Second note, Lemma 1 | VALID |
| Second note, Proposition 2 | VALID (S10 is cosmetic) |
| Second note, Proposition 3 | VALID WITH MINOR FIXES (S9) |
| Second note, Section 4 and first paragraph | VALID WITH MINOR FIXES (S1–S8) |
| **My part as a whole** | **VALID WITH MINOR FIXES** |

## 2. Findings on `NOTE-SPHERES-OF-HALF-DIMENSION.md`

None of them affects the truth or the proof of Theorem C.

**M1. §7, "Search": a false sentence about sources. Minor.** The text says that Badalucco–Franchi and Jin–Zhang–Zhang "are not mentioned in [U], [E]". But [U, §9] quotes Proposition 3.16 of Jin–Zhang–Zhang and compares it with Theorem G; P402, §11, names both papers.
*Corrected text:* "One paper found there is not mentioned in [U], [E] (but in P402, §11): Badalucco–Franchi, arXiv:2612.35433v1 (an elementary proof of Cohen's theorem in R^d); only the abstract was read. Jin–Zhang–Zhang, arXiv:2601.19663v1 (explicit exponents in Cohen's theorem in terms of porosity, and a gap for quasi-Fuchsian groups), is quoted in [U, §9]; the exponents there depend on porosity constants."

**M2. §0, after Proposition S: false as written. Minor.** The text asks "whether a small exponent α_m(Γ) can really make the improvement small; for d=3 it cannot, by [D3, Theorem V]". By (0.2) α_m(Γ) is small whenever δ_Γ is small, and then the improvement can be small in every dimension d ≥ 2: the groups of Peng–Wu (doi:10.5281/zenodo.25736469, v1.0.1, Theorem 1.3 and the section "Degeneration of the gain") have δ→0 and a gain ≤ (d+1)δ. [D3, Theorem V] assumes δ_Γ ≥ δ₀.
*Corrected text:* "For the *gap* it remains open for d ≥ 4 whether α_m(Γ_n)→0 with δ_{Γ_n} bounded below can make the improvement tend to 0; for d=3 it cannot, by [D3, Theorem V]. (If δ_{Γ_n}→0, the improvement can tend to 0 in every dimension d ≥ 2, by the examples of Peng and Wu.)"

**M3. §0 ("New are…") and §7 ("What is new"): for d=3 the statement on i(Γ) is not new. Minor.** By (0.2) α_1(Γ) ≥ α₀ implies δ_Γ ≥ α₀, and [D3, Theorem V] gives i(Γ) ≥ ε(α₀). For every d ≥ 3 the same holds by [D3, Corollary 2] if Λ_Γ lies in a round 3-sphere.
*Add:* "For d=3 the statement on i(Γ) is contained in [D3, Theorem V], because α_1(Γ) ≤ δ_Γ; only the bound for e(Γ) is new there." After Corollary 2 one can add: "If p_n=3 for infinitely many n, then even δ_{Γ_n}→0 for these n, by [D3, Corollary 2]."

**M4. §0: the example "Λ_Γ may be contained in a round (d−1)-sphere" is partly known. Minor.** If Λ_Γ lies in a round p-sphere S, p<d, then [U, Corollary 2(ii)–(iv)] bounds e(Γ) from below if p ≤ 2 (in terms of a lower bound for δ_Γ), if p is odd and δ_Γ ≥ (p−1)/2+η, or if p is minimal and α_S(Γ) ≥ α₀. For even p and δ_Γ>p/2−1 see the proof of [E, Corollary 3].
*Corrected text:* "New are the groups with δ_Γ ≤ ⌊(d−1)/2⌋ and small or vanishing α(Γ), except for those with limit set in a round sphere of smaller dimension that are covered by [U, Corollary 2(ii)–(iv)] or the proof of [E, Corollary 3]."

**M5. §7, "What the proof depends on": not exact. Minor.** "§§1, 2 and Proposition 5 are complete in this text, up to the formulas quoted from [E, §1] and [E, Lemma 4]." The proof of Corollary 1 also uses ALLDIM, Lemma S(i). The Corollary in §2 also uses [U, (Q1)(b)]. Proposition 5 uses Proposition 4, hence the proof of [E, Proposition 1] and [U, Proposition 3.1], and also [E, Lemmas 1, 2, (3.3), (3.4)].
*Corrected text:* "Lemmas 1, 2 and Proposition 3 are complete in this text, up to the facts quoted from [E, §1] and [E, Lemma 4]. Corollary 1 uses ALLDIM, Lemma S(i). Proposition 5 uses Proposition 4 and [E, Lemmas 1, 2, (3.3), (3.4)]. For d ≤ 2 Theorem C is quoted from Bourgain–Dyatlov and P402, and the step from e(Γ) to i(Γ) is the theorem of Dyatlov and Zahl."

**M6. §7, credits. Minor.**
 (a) Khalil, arXiv:2305.00527, is cited for "affine hyperplanes" only. In v3 (28 December 2024), Remark 1.3 says that the exponent "depends only on non-concentration parameters of Patterson-Sullivan (PS) measures near proper generalized sub-spheres of the boundary at infinity"; see Definition 11.1 and Corollary 12.3 there. This is the earlier statement that is closest to the title of the object, and ALLDIM, §11, and P402, §11, describe it in this way. It does not contain Theorem C: the parameters there are three functions and not one exponent, and the hypothesis is on all proper sub-spheres, so in effect on those of dimension d−1.
 (b) For j=d−1 the first statement of Corollary 1 (and of ALLDIM, Lemma S(i)) follows from a theorem of Stratmann and Urbański, Math. Proc. Cambridge Philos. Soc. 140 (2006), 297–304, as quoted in Das–Fishman–Simmons–Urbański, arXiv:1508.05592v3, Theorem 1.11: the Patterson–Sullivan measure of a convex cocompact group that preserves no generalised sphere is absolutely friendly. (A non-elementary Γ preserves a proper generalised sphere if and only if Λ_Γ lies in one. From hyperplanes to spheres of radius R: in a ball of radius (Rw)^{1/2} the sphere is within Cw of a hyperplane.)
 (c) Peng–Wu: the constant is the directional spread *in the smallest round sphere that contains the limit set*.
*Corrected text:* "Among them Baker–Khalil–Sahlsten, arXiv:2407.16699v3, use non-concentration near affine hyperplanes, and Khalil, arXiv:2305.00527v3, Remark 1.3, non-concentration near proper generalised sub-spheres, with constants that enter the result; Peng–Wu … depends on the regularity constant and on the directional spread of the limit set in the smallest round sphere that contains it. For j=d−1 the first statement of Corollary 1 follows from a theorem of Stratmann and Urbański (2006), quoted here from arXiv:1508.05592v3, Theorem 1.11."

**M7. Corollary 2: two formal points. Minor.** (a) p_n=d, S_n=S^d has to be allowed, but round m-spheres were defined only for m ≤ d−1. (b) [U, Corollary 2] is stated for d ≥ 3. For d ≤ 2 the two facts that are used, (7.1) and e(Γ) ≥ δ_Γ−p/2, follow from [U, Theorem G and Lemma 6.2], which hold for all d.
*Add:* "(S_n=S^d is allowed.)", and in §6: "for d ≤ 2 use [U, Theorem G and Lemma 6.2] directly".

**M8. Corollary 1: the case Λ_Γ=S^d is missing. Minor.** The proof is written for normalised groups. The case is trivial.
*Add:* "If Λ_Γ=S^d, then α_j(Γ) ≥ d−j>0 by (0.2), and Λ_Γ is not contained in a round j-sphere."

**M9. Proposition 3 for d=1. Cosmetic.** The coding [U, (Q1)], [E, (T1)] is formulated for d ≥ 2. For d=1 the facts used here have the same proofs, and this case is not used.
*Add:* "(For d=1 the facts from [E, §1] that are used here have the same proofs.)"

**M10. §0, "Idea of the proof": "at three kinds of places". Cosmetic.** By 5.2, items 2 and 3, the bound δ ≥ 1 is used at two further places in [E, §4].
*Corrected text:* "mainly at three kinds of places … (two further places are in 5.2, items 2 and 3; there δ ≥ β is enough)".

**M11. §0, Theorem C for d ≤ 2: torsion and orientation. Cosmetic.** Theorem C allows torsion and orientation reversing elements. Bourgain and Dyatlov treat surfaces Γ\H², that is, torsion-free Γ ⊂ PSL₂(R), and P402, Theorem 6, is stated for Γ ⊂ PSL₂(C).
*Add:* "(e(Γ) depends only on Λ_Γ and δ_Γ; so by Selberg's lemma one can pass to a torsion-free and orientation preserving subgroup of finite index.)"

## 3. Findings on `NOTE-OBSTRUCTION-DIMENSION-FIVE.md`

**S1. 4.5, last sentence, and first paragraph: the endpoint is wrong. Minor.** Let p=⌊(d−2)/3⌋, and let G_k act cocompactly on the hyperbolic subspace with boundary C_k. Then Λ_{G_k}=C_k and δ₁=p, and §§2, 3 hold word for word. So three linked p-spheres can all carry sets of dimension p, and the obstruction exists for families with δ_Γ↓p.
*Corrected text:* "For ⌊(d−2)/3⌋<δ ≤ ⌊(d−1)/2⌋ it does not exist in this form, because there three mutually linked spheres cannot all carry sets of dimension δ." In the first paragraph: "0<δ ≤ 1; more generally 0<δ ≤ ⌊(d−2)/3⌋".

**S2. 4.1: quantifiers. Minor.** (a) The k for which |S_k(δ_Γ+iT)| is small can depend on T. To get a statement on one group, take three copies of the same group; then S_0=S_1=S_2. (b) δ_Γ depends on D, so c has to be a function of d and of a *lower bound* for δ_Γ. (c) C₁ in (2) is not mentioned; c must not depend on it. (d) Absolute value bars are missing in "(S_0S_1S_2)^q(δ_Γ+iT) ≤ …".
*Corrected text:* "…(3) gives |S_0S_1S_2|^q(δ_Γ+iT) ≤ T^{-c}+C(Γ)T^{-2θ₀}. Let Γ_0^{(D)},Γ_1^{(D)},Γ_2^{(D)} be copies of one group. Then S_0=S_1=S_2, and |S_k(δ_Γ+iT)| ≤ T^{-min(c,θ₀)/(6q)} for all T ≥ T₁(Γ)."

**S3. First paragraph ("½<θ<1"), 4.1 ("For shorter sums their argument does not apply"), 4.3 ("blocks of length <log T", "The proofs for d ≤ 3 use neither"): the range is too large. Minor.** The method of Bourgain and Dyatlov also gives a uniform saving for λ_g≈T^{-θ} with 1−c(δ) ≤ θ ≤ 1, for some c(δ)>0.
*Sketch.* Write g=g₁g₂g₃ with λ_{g₁},λ_{g₃}≈T^{-η}, λ_{g₂}≈T^{-θ₂}, η small. By [E, (1.2)]
 log λ_{g₁g₂g₃}=A(g₁,g₂)+B(g₂,g₃)+2λ_{g₂}⟨J(q_{g₁}−p_{g₂}),O_{g₂}J(p_{g₃}−q_{g₂})⟩+O(λ_{g₂}²).
For fixed g₂ apply the Cauchy–Schwarz inequality in g₁ and in g₃; this removes A and B. Then write g₂=a₀b₁a₁⋯b_ka_k with 2k+1 blocks of size τ=T^{-θ₂/(2k+1)} and average over b₁,…,b_k. The norms do not concentrate at scales ≥ τ^{1/6}; so Bourgain–Dyatlov, Proposition 3.2, gives a power saving if T^{1−θ₂} ≤ τ^{-1/6}, and k depends only on δ.
[D3, Proposition 20] is an estimate of this kind: its windows have N₀−K′ letters and λ_𝐦 ≍ T^{-1}r^{-K′} with r^{-K′} ≥ T^{2κb₁}. So the proof for d=3 does use cancellation in windows that are shorter than log T by a fixed proportion.
The obstruction is not affected, because θ₀ is free (for example ½+θ₀=2/3).
*Corrected text:* "½<θ<1−c(δ)" for "½<θ<1"; "For much shorter sums (θ<1−c(δ))" for "For shorter sums"; "<(1−c)log T" for "<log T" in 4.3; with this change, and with c not smaller than the number 2κ of [D3], the sentence on the proofs for d ≤ 3 is correct. In 4.1 write "follows by the method of Bourgain and Dyatlov", because S_k is a sum with sharp cut-offs and not an integral with respect to μ.

**S4. 4.3, "a proof of a gap that depends only on δ must use…": stronger than what is shown. Minor, but this sentence will be quoted.** It is shown that a uniform bound T^{-c} for the part 𝒲 of the iterated sum (8.2) of [D3] would give a uniform saving for S_k. Nothing is shown about proofs that do not estimate this sum.
*Corrected text:* "What is shown is: for d ≥ 5 a proof that bounds the iterated sum (8.2) of [D3] by estimating classes of words separately must use cancellation inside blocks of length <(1−c)log T, uniformly for all Fuchsian groups; the alternative is to use cancellation between different classes of words. We say nothing about proofs of another kind."

**S5. 4.2: for L=3, the value in [D3], the bilinear part is not o(1). Minor.** The equation 3q(½+θ₀)=3 with 0 ≤ θ₀<½ has only the solution q=2, θ₀=0, and then the error in Proposition 2 is O(K₀^{-2}). For large K₀ this is enough for "no gain", but 4.1 needs θ₀>0.
*Corrected text:* "(there L=3, but any fixed L is possible; for L=3 only q=2, θ₀=0 is possible, and the bilinear part is O(K₀^{-2}); for L=4 one can take q=2, θ₀=1/6, and then it is o(1))".

**S6. 4.2, "No choice of the windows (i₁,i₂) of length ≤ log T gives a gain". Minor.** The argument covers only windows that are longer than one block. A window inside one block could give a gain; this would be a saving for S_k. The windows in [D3, Proposition 16] have ≥ N₀−2K letters with K/N₀ ≤ 1/200; so they are covered if θ₀<0.49.
*Corrected text:* "No choice of windows that are longer than one block and not longer than log T gives a gain; the windows in [D3, Proposition 16] are of this kind."

**S7. 4.2: the point y. Minor; the repair is complete.** In [D3] y runs through Λ_Γ and is integrated against μ, but Proposition 2 is for y∈C₀, in general a set of measure 0.
*Add:* "If dist(y,C₀) ≤ K₀^{-2}T^{-1}, the left side in Proposition 2 changes by at most 2K₀^{-2}, because |Σ_kv_1^{(k)}|<ξ₁ and ⟨ι(y),ge₀⟩ ≥ ½ξ₁. These y∈Λ_Γ have measure ≥ c(K₀²T)^{-(δ_Γ−δ₁)} ≥ T^{-ε} for large D and T, by the argument at the end of 4.3."

**S8. 4.1, "λ_g≈T^{-(1/2+θ₀)}, with the phases λ_g^{iT}". Cosmetic.** This is right for λ_g:=1/cosh d_g, but not for the λ_g of [E], [D3]. In the chart R^d with o=(0,1) one has exactly 2λ_g cosh d_g=(1+|p_g|²)(1+|q_g|²)−2λ_g⟨p_g,O_gq_g⟩+λ_g². So the two phases differ by functions of p_g and of q_g *and* by a term of size Tλ_g=T^{1−θ}. Define λ_g:=1/cosh d_g in 4.1.

**S9. Proposition 3: dependence of the constants. Minor.** D(ε) depends also on q (this is said only in the proof) and on the groups G_k. c(Γ) and T₀ depend also on K₀, C₁, θ₀. In the first step it should be said that the first claim of Proposition 2 is used; (3) is for s=σ+iT with T ≥ q, and here s=δ_Γ is real.
*Corrected text:* "If D ≥ D(ε,q,G₀,G₁,G₂), Γ=Γ^{(D)}, C₁ ≥ C₁(Γ), K₀ ≥ K₀(q,d), T ≥ T₀(Γ,ε,q,K₀,C₁,θ₀), then …", and in the proof "by the first claim of Proposition 2".

**S10. Proposition 2, after (3). Cosmetic.** Write "a constant that depends only on d" for "an absolute constant (depending on d)".

**Is the word "obstruction" justified?** Yes, as an obstruction to the *method*. The content of 4.2 can be stated precisely: *for d ≥ 5 the main estimate [D3, Proposition 16] has no analogue with an exponent ε\* that depends only on d and a lower bound for δ.* Let ε>0 and D ≥ D(ε). Consider the paths (y;𝐞) with dist(y,C₀) ≤ K₀^{-2}T^{-1} whose product lies in 𝒲 up to a bounded factor; their measure is ≥ T^{-ε}. For a window 𝐦 that contains the end of a block, Proposition 2 and [D3, 8.4] show that the bilinear phase in (4.5), restricted to these paths, is a function of (y′,𝐦) plus a function of (𝐦,x) plus O(K₀^{-2}); so suitable α_𝐦, β_𝐦 remove it. As the number of classes is bounded, there is one class 𝒬 with 𝒮(𝒬;i₁,i₂) ≥ T^{-2ε} for *all* windows that are longer than one block. (If this becomes a proposition, the bounded cancellations at the ends of the letters have to be written out.) It is not an obstruction to the truth of a uniform gap, and the note says so clearly.

*Other sentences on [D3]* are correct: the coefficients in (8.2); that the cut-offs couple only neighbouring letters ((8.3) there); that windows are not longer than log T; that the bilinear part is the part of the phase that couples letters before and after the window (8.4 there); the statement on d=3 in the first paragraph.

## 4. What was checked

**(a) Section 0.** A Möbius map φ of S^d is bi-Lipschitz, φ(Σ^{(w)}) ⊂ φ(Σ)^{(Cw)}, and the measures of Γ and φΓφ^{-1} correspond to each other up to a bounded density; so α_m is a conjugacy invariant. (0.2): Σ^{(w)} is covered by Cw^{-m} balls of radius 2w, uniformly in the radius of Σ; α_0=δ_Γ follows from both ball estimates.
*Special cases, compared word by word.* [U, Theorem U]: d ≥ 3 odd, δ_Γ ≥ (d−1)/2+η, η∈(0,1], and m=(d−1)/2. [E, Theorem E]: d ≥ 4 even, δ_Γ ≥ d/2−1+η, and m=d/2−1. In both cases α_m ≥ η by (0.2). ALLDIM, Theorem D(a): "sphere" there means a round (d−1)-sphere of radius ≥ R₁ *or a hyperplane*. For m ≤ d−2 every round m-sphere of R^d, and every m-plane, lies in a hyperplane; so already the hyperplanes give α_m(Γ) ≥ α(Γ), and the clause on (d−1)-spheres of radius ≥ 1 is not needed. The metrics of S^d and R^d are comparable near Λ_Γ, and spheres far from Λ_Γ do not matter. So the three results are special cases. ALLDIM, Theorem D(b), and "α(Γ_n)→0" are quoted correctly.

**(b) Tools.** I read [E, §1] for hypotheses on δ. Only (T4) and (T5) need a lower bound, and exactly these two are not on the list in §1 of the object; so its sentence "None of them needs a lower bound for δ" is correct. Lemma 1 and (2.7) replace (T4) and (T5).
**Lemma 1.** *S={0}:* E=∅ for w<1, because |𝐯| ≥ 1. *dim S=1:* if 𝐯(x₀) is within w of S, then ‖ℓ₀‖ ≤ Cw; so only Case 1 occurs. *dim S=2:* Σ_S has at most two points. *Degenerate S:* 𝔅 is a Lorentz form up to sign, so isotropic subspaces have dimension ≤ 1, and a degenerate S contains exactly one isotropic line; a point lies in a round j-sphere for every j ≥ 0. *Case 1:* μ(E) ≤ Cw^{δ/8}, and δ ≥ α_j(Γ)>α by (0.2). *Case 2:* 𝔅(l₀,u) ≥ ½w^{1/4}, f(t₀) and f(−t₀) have different signs, |l₁−𝐯(x₀)| ≤ Cw^{3/4}, and the last coordinate of l₁ is close to 1. So Σ_S≠∅ is proved, not assumed. The exponent is 3α/4 ≥ α/8. From R^d to S^d only the Lipschitz property of the stereographic projection near Λ is used.
**Lemma 2.** With y=J(x−x₀)=y₀+v+e, |y|²𝐯(x)=|y|²𝐯(x₀)+(D_{x₀}y₀+𝐨)+D_{x₀}v+D_{x₀}e and |y|^{-2} ≤ R². The space has dimension ≤ 1+1+(p−1)=p+1, as (1.2) requires. α₀/9<α/8 for α∈(8α₀/9,α₀), and Lemma 1 with j=m covers dim S ≤ m+2=p+1. (1.3) is correct.

**(c) Corollary 1.** I went through ALLDIM, Lemma S(i), with round j-spheres of S^d. The maps γ_n^{-1} send round j-spheres to round j-spheres. A limit of round j-spheres is a round j-sphere or a point (limits of (j+1)-planes that meet the closed ball). A point is impossible, because a non-empty relatively open subset of Λ is infinite. For the same reason the sphere T of smallest dimension has dimension ≥ 1; for j=0 the contradiction is immediate. T∩g^nT is T or a sphere of smaller dimension or has at most one point; minimality gives g^nT=T, and the sets Λ∩g^nV ⊂ T exhaust Λ without the attracting point. This uses only that g is a loxodromic Möbius map, so orientation plays no role. The counting step needs no lower bound for the radius of Σ, and the iteration gives α=log(1+c)/log(6/ε₀).

**(d) Proposition 3.** *Step 1.* All hypotheses of [E, Lemma 4] hold: t₁=ρ² and t_{i+1}/t_i=ς are small, and λ_b/t_{L+1} ≤ Kρ^{6−2−1/16}. This holds for every b∈𝓑. (2.1) is the list of relations of that lemma. λ_{b₃} ≤ Cρ^{4−1/16} ≤ ρ³, so |p_b−p_{b₁}| ≤ Cρ² and |q_b−q_{b₃}| ≤ Cρ³, and λ_b is constant up to a factor 1+O(ρ) for given b₁,b₃. (2.2) follows from (1.2). The hypothesis ρ ≥ τ^{1/6} is used only here, and it is more than enough.
*Step 2.* The order of the variables is right: b₁ and b₃ stay single variables. For the variable c₁ the quoted inequality is applied to f=1_𝒯. Then c₁^0,c₁^1 are fixed, it is applied to the product of the two functions and the variable c₂, and Jensen's inequality is used for the average over c₁^0,c₁^1. After L steps the probability is ≥ κ̃^{2^L}. A configuration with all sequences in 𝒯 contains no dummy elements; so near-coincidences have to be counted only for elements that are not dummies, and by (T1) their probability is ≤ Cς^δ(ρ^{a₂}/ς)^δ=Cρ^{a₂δ}. N₁N₂^LN₃ ≤ Cτ^{-δ} is correct, because the three numbers without rounding are ≥ 1.
*Step 3.* Every product g_{i,j}h_i′ that is used has its sequence in 𝒯. (2.5) and the formula for 𝔅(𝐯(z),𝗐_{i+1,j}) are correct, with signs. The powers of ρ: |u−p_c| ≥ ½ρ^{a₂} (since ς=ρ^{4a₂}), |z−q_c| ≤ Cρ^{3a₂}, |(c^{-1})′(u)| ≤ Cρ^{2a₂}, 𝔅(𝐯(z),𝗐_{i+1,0}) ≤ Cρ^{6a₂}, 𝔅(𝐯(z),𝗐_{i+1,i+1}) ≥ cρ^{2a₂}; (2.6) follows. If |σ_{i+1}|=1 or i=0, (2.6) gives 𝔪_{i+1} ≥ cρ^{2a₂}−ρ, and (2.4) follows from 𝔪_i ≤ C. Otherwise ‖c̃‖ ≤ C/ς gives (2.4). L(2a+2a₂)=5/32, so 𝔪_L ≥ cρ^{5/32}−Cρ>0: d+3 independent vectors in R^{d+2}, a contradiction.
*Dependence.* κ₁=δ₀/(64(d+3)2^{d+3}) depends only on d and δ₀. Torsion and orientation reversing elements are allowed, because only (1.2), (1.3), (T1) and [E, Lemma 4] are used, and they hold for O_γ∈O(d). There is no hidden genericity: x,y are arbitrary points of B₀.

**(e) Corollary (2.7).** With ρ₁=max(ρ,τ^{1/6}) we have ρ₁ ≤ ρ^{2/3}, because ρ ≥ τ^{1/4}, and ρ₁ ≤ ρ₀ for small τ, because ρ ≤ τ^{ε_b/4}. The constants of Proposition 3 are uniform in x,y∈B₀ and t; so (2.7) is uniform in t, a, a′, also for a∈S_s. τ₀ depends on Γ and ε_b, κ only on d and β. The step from Cρ^{2κ₁/3} to ρ^{κ₁/2} is correct for small τ.

**(f) Section 6.** *Corollary 2.* [U, Lemma 7.1] and [U, (7.1)] are quoted with their hypotheses. Λ_{Γ_n}=S_n gives e ≥ n₀/2, which excludes this case for large n. After a conjugation the measures of Γ_n and of its restriction agree, and round m′-spheres of S_n are round m′-spheres of S^d; so α_{m′}(Γ_n) ≤ α_{m′}(Γ_n′), and this is the direction that is needed. In the last statement w<C^{-1/η}→0. *Proposition S.* α_{m−1}(Γ) ≥ δ−m+1>0 by (0.2), and this bound does not depend on ε₁.

**(g) Section 7.** See M1–M6 and Section 7 below. The remaining sentences are correct, in particular (1), (2), (3) under "What is not settled" and the credits for Proposition 3 with d ≤ 3.

**(h) Second note.** *Lemma 1.* (1) follows from ⟨g_iv,e₀⟩=⟨v,g_i^{-1}e₀⟩. As k_{i+1}≠k_i, |v_{i+1}^{(k_i)}|<ξ_{i+2} ≤ 2ξ_{i+1}/cosh d_{g_{i+1}}, and cosh D₀ ≥ 4 gives the induction. The orbit map is a quasi-isometric embedding, because every syllable has d_{g_i} ≥ D₀ and the Γ_k^{(D)} are convex cocompact. δ_{Γ^{(D)}}→δ₁ follows from the geometric series. *Proposition 2.* As k_i,k_{i+1},k_{i+2} are different, v_{i+1}^{(k_i)}=v_{i+3}^{(k_i)} and |η_i| ≤ 4K₀^{-2}T^{-1−2θ₀} ≤ ¼; the total error is ≤ (24q+8)K₀^{-2}T^{-2θ₀} ≤ 40qK₀^{-2}T^{-2θ₀}. For T ≥ q the modulus changes by a factor bounded in terms of d; so (3) holds with a constant that depends only on d. *Proposition 3* is correct (S9). In *4.3* the bound α_m(Γ^{(D)}) ≤ δ_Γ−δ₁ is correct. *4.4* is correct; it is an explanation and claims no theorem. In *4.5* the statement on the density of the exponents δ₁ is quoted correctly from ALLDIM (Theorem C there, and the text after it).

## 5. Second derivation of Step 3 of Proposition 3

It replaces (2.4)–(2.6) by one determinant at the last level L and does not use the maps c̃. The assumptions and constants are those of the text: a configuration b₁, c_i^0, c_i^1 (1 ≤ i ≤ L), b₃ with all 2^L sequences in 𝒯 and with (2.3); L=d+3, ς=ρ^a=ρ^{4a₂}; C,c depend on Γ,K,c₁; ρ is small. From [E, (1.2)] we use λ_{gh}=λ_gλ_h|p_h−q_g|^{-2}, |p_{gh}−p_g|=λ_g/|p_h−q_g|, |q_{gh}−q_h|=λ_h/|p_h−q_g|, p_{gh}=g(p_h), q_{gh}=h^{-1}(q_g). Put

 g_j=g_{L,j} (0 ≤ j ≤ L), k_i=c_{i+1}^0⋯c_L^0 (0 ≤ i<L), k_L=1, h^{(i)}=k_i^{-1}h_i′, u_i=p_{h_i′}, z_i=p_{h^{(i)}} (0 ≤ i<L), Θ=τt|p_{b₁}−y|²|q_{b₃}−x|² ≍ τ.

**(A) A matrix of small rank.** For 0 ≤ i<L and 0 ≤ j ≤ L let

 M_{ij}=𝔅(𝐯(z_i),𝐯(q_{g_j}))/(λ_{h^{(i)}}λ_{g_j}).

As 𝔅 is a bilinear form on R^{d+2}, rank(M_{ij}) ≤ d+2. By (1.2) M_{ij}=1/λ_{g_jh^{(i)}} if g_jh^{(i)}≠1.

**(B) Positions.** By (2.1) and |q_{g_{i+1,0}}−q_{c_{i+1}^0}| ≤ Cς we have |p_{c_{i+2}^0}−q_{c_{i+1}^0}| ≥ c. By (1.2) and induction downwards in i, λ_{k_i} ≍ ς^{L−i} and |p_{k_i}−p_{c_{i+1}^0}| ≤ Cς; hence |p_{k_i}−q_{g_{i,j}}| ≥ c for 0 ≤ j ≤ i<L, by (2.1). As |u_i−p_{c_{i+1}^1}| ≤ Cς, (2.3) gives |u_i−p_{k_i}| ≥ ½ρ^{a₂}. Since λ_{h_i′} ≍ τρ^{-2}ς^{-i} is much smaller than λ_{k_i}, h^{(i)}≠1, and by (1.2)

 λ_{h^{(i)}}=λ_{k_i}λ_{h_i′}|u_i−p_{k_i}|^{-2} ≤ Cς^{L−2i}τρ^{-2−2a₂}.

**(C) Entries with j ≤ i.** Then g_j=g_{i,j}k_i, so g_jh^{(i)}=g_{i,j}h_i′. Its sequence is in 𝒯, with the same b₁ and b₃; so 1/M_{ij}=Θ(1+O(ρ)) by the estimate before (2.2). Let A_{ij}=ρ²ς^Lλ_{h^{(i)}}(M_{ij}−M_{i0}) for 1 ≤ j ≤ L. With (B)

 |A_{ij}| ≤ Cρ²ς^L·ς^{L−2i}τρ^{-2−2a₂}·ρτ^{-1}=Cρ^{1−2a₂}ς^{2(L−i)} for 1 ≤ j ≤ i.

**(D) Entries with j>i are bounded.** By definition A_{ij}=|z_i−q_{g_j}|²/F_L(g_j)−|z_i−q_{g_0}|²/F_L(g_0), and the values of F_L are in [C^{-1},C]. For j>i let x_{ij}=(c_{i+1}^0⋯c_j^0)^{-1}(u_i). Then z_i=k_j^{-1}(x_{ij}), q_{g_j}=k_j^{-1}(q_{g_{j,j}}), q_{g_0}=k_j^{-1}(q_{g_{j,0}}). By (2.3) |x_{i,i+1}−q_{c_{i+1}^0}| ≤ Cς/ρ^{a₂}=Cρ^{3a₂}, and then |x_{ij}−q_{c_j^0}| ≤ Cς for j ≥ i+2 by (B). So for j<L these three points have distance ≥ c from p_{k_j}. By |k^{-1}(x)−k^{-1}(x′)|=λ_k|x−x′||x−p_k|^{-1}|x′−p_k|^{-1}

 |A_{ij}| ≤ Cς^{2(L−j)} for i<j ≤ L (for j=L this is trivial).

**(E) Entries with j=i+1 are large.** By (2.3) and |q_{g_{i+1,i+1}}−q_{c_{i+1}^1}| ≤ Cς we have |x_{i,i+1}−q_{g_{i+1,i+1}}| ≥ ½ρ^{a₂}; hence |z_i−q_{g_{i+1}}|² ≥ cς^{2(L−i−1)}ρ^{2a₂}. On the other hand z_i=k_i^{-1}(u_i) and q_{g_0}=k_i^{-1}(q_{g_{i,0}}), so by (B) |z_i−q_{g_0}|² ≤ Cς^{2(L−i)}ρ^{-2a₂}=Cς^{2(L−i−1)}ρ^{6a₂}. Therefore A_{i,i+1} ≥ cς^{2(L−i−1)}ρ^{2a₂}.

**(F) The determinant.** Let B_{ij}=ς^{-2(L−j)}A_{ij} (rows 0 ≤ i<L, columns 1 ≤ j ≤ L). By (D) |B_{ij}| ≤ C for j>i. By (E) B_{i,i+1} ≥ cρ^{2a₂}. By (C) |B_{ij}| ≤ Cρ^{1−2a₂}ς^{-2(i−j)} ≤ Cρ^{1−2a₂−2(L−2)a} for j ≤ i. A bijection i↦j(i) with j(i)>i for all i is i↦i+1; so every other term of the determinant contains a factor with j ≤ i, and

 |det B| ≥ cρ^{2a₂L}−Cρ^{1−2a₂−2(L−2)a}.

Here 2a₂L=1/32, and the second exponent is >7/8, because 2a₂+2(L−2)a=1/8−7/(32L). So det B≠0 for small ρ, and (M_{ij}−M_{i0})\_{0 ≤ i<L, 1 ≤ j ≤ L} has rank L=d+3. But its columns are linear combinations of the columns of (M_{ij}), whose rank is ≤ d+2. This contradiction proves Step 3, with the same a, a₂ and κ₁ as in the text. ∎

## 6. Numerical tests (no part of a proof; programs and outputs in `checks/spheres-of-half-dimension-audit-a`)

1. *The author's program* `checks/spheres-of-half-dimension/class_check.py` reproduces its results: largest relative errors 3.0·10^{-16}, 6.7·10^{-11}, 4.2·10^{-9}, 2.6·10^{-12}.
2. *Whole chains* (`test_chain.py`, own code, 420 digits; d=1,…,5, L=d+3, letters of both orientations, products computed from images of points and not from (1.2)). (1.2): errors ≤ 10^{-236}. (2.5) and the formula for 𝔅(𝐯(z),𝗐_{i+1,j}), for all i and all j ≤ i: ≤ 10^{-309}. The matrix (M_{ij}) has rank exactly d+2: s_{d+3}/s₁ ≤ 1.3·10^{-213}, s_{d+2}/s₁ ≥ 1.9·10^{-102}.
3. *Sizes in Section 5* (`test_extra.py`, `test_extra_c.py`): letters with the smallest separation ρ^{a₂} that (2.3) allows, d=1,…,5, ς=10^{-6},…,10^{-12}. The constant in (E) is stable within 10% when ς varies; the one in (D) does not grow.
4. *Lemma 1* (`test_extra.py`): 20000 random, nearly degenerate subspaces, d=2,…,5, w=10^{-9},…,10^{-4}. Case 2: |x₁−x₀| ≤ 2.6w^{3/4}. Case 1: the points of E that were found lie in B(x₀,0.39w^{1/8}).
5. *Concentration of ζ_τ(b;y,x) for groups* (`test_groups.py`): reflection groups, so with torsion and orientation reversing elements; the worst of 44 pairs (y,x). In all cases the concentration decays like a power of ρ, with an exponent far above κ₁≈10^{-5}.

| Group | δ (approx.) | τ | number of b | fitted exponent |
|---|---|---|---|---|
| 4 spheres on a circle in R³ | 0.344 | 10^{-14} | 63080 | 0.48 |
| 3 spheres on a circle in R³ | 0.292 | 10^{-16} | 74454 | 0.65 |
| 3+3 spheres on two linked circles | 0.338 | 10^{-16} | 81908 | 0.57 |
| the same with small spheres | 0.214 | 10^{-24} | 43122 | 0.22 |
| 8 spheres at the vertices of a cube | 0.432 | 10^{-8} | 3840 | 0.41 |
| 6 spheres at the vertices of an octahedron | 0.251 | 10^{-8} | 5184 | 0.32 |
| 3 discs on a line in R² | 0.248 | 10^{-22} | 149242 | 0.45 |

6. *Second note* (`test_obstruction.py`, 80 digits; p=1, d=5 and p=2, d=8; unfavourable directions). Lemma 1: smallest quotient of the two sides 2.0 (claim ≥ 1), 4000 words for each p. Proposition 2: largest quotient 0.048 and 0.053 (claim ≤ 1), 1500 words for each p. The exact identity in the Remark: error 1.3·10^{-79}. Pattern 0,1,0 with a middle block of cosh=50: the blocks interact by log(1−1/50), as expected.
7. *Identities in the findings.* S3 (`test_phase.py`): the error in the expansion of log λ_{g₁g₂g₃} is ≤ 100λ_{g₂}² for λ_{g₂}≈10^{-3},10^{-6},10^{-9}. S7 (`test_extra.py`): largest quotient 0.5 (claim ≤ 1). S8 (`test_extra.py`): error 4·10^{-121}.

## 7. Literature (up to 30 December 2026)

*Read at the cited places:*
- Bourgain–Dyatlov, arXiv:1704.02909v2: Theorem 2 with its remarks, Proposition 3.2, Lemma 2.16. The gain depends only on δ and can be chosen increasing; so the case d=1 of Theorem C is quoted correctly.
- Khalil, arXiv:2305.00527v3: Remark 1.3, Definitions 11.1 and 12.1, Corollary 12.3 (M6).
- Baker–Khalil–Sahlsten, arXiv:2407.16699v3: Definition 1.1, Remarks 1.2, 1.10(2), 1.23, Corollary 1.22. The improvement depends on (C,α); the object describes this correctly.
- Das–Fishman–Simmons–Urbański, arXiv:1508.05592v3: Theorem 1.11 (M6).
- Peng–Wu, doi:10.5281/zenodo.25736469, v1.0.1: Theorems 1.1–1.3, the lemma on directional spread, "Degeneration of the gain" (M2, M6).
- Jin–Zhang–Zhang, arXiv:2601.19663v1: abstract, Theorems 1.1, 1.2, last proposition of Section 3. Badalucco–Franchi, arXiv:2612.35433v1: abstract, introduction (M1).

*Search:* arXiv, newest first (fractal uncertainty; convex cocompact with spectral gap, resonances, Fourier decay; limit set with uncertainty principle; Patterson–Sullivan with spheres or non-concentration; sum-product with Fourier decay; exponential mixing; the 2026 papers of the main authors), OpenAlex (works since 2025 that cite the main papers), Zenodo, Hexagon, public repositories, web.

**I found no statement in which a gain for limit sets depends only on an exponent of non-concentration near round spheres, of any dimension, except ALLDIM.** The closest are Khalil, Remark 1.3; Baker–Khalil–Sahlsten, Corollary 1.22; Peng–Wu, Theorem 1.3. So the claim of novelty is plausible, with the restrictions M3, M4, M6.

## 8. Limits of this audit

- The proofs of [U], [E], ALLDIM, P402 and [D3] were not audited again, and §§3–5 of the object are not my part. The verdict on Theorem C is conditional on them.
- Stratmann–Urbański (2006) was not read. M6(b) rests on the quotation in arXiv:1508.05592v3.
- The argument in S3 is a sketch, and the precise form of 4.2 at the end of Section 3 is proved only up to the details named there.
- The numerical tests are a protection against misprints and no part of a proof.
