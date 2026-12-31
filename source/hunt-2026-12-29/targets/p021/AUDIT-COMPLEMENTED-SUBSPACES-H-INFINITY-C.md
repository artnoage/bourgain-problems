*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version of `NOTE-COMPLEMENTED-SUBSPACES-H-INFINITY.md`, Sections 4 to 8 and the comparison with the literature. Its findings 1 to 9 are carried out in the published version; Finding 10 needs no action. Proposition A in Section IV.2 is used in a remark after the proof of Theorem 4; for square matrices it is Proposition 3.1 of `NOTE-NORM-ONE-PROJECTIONS-AND-MULTIPLIERS.md`, and it was audited there. Line numbers refer to the audited version. sha256 of the original report: 94287bef032345d1a31c65087ff035d074f96a62e68b9445b36f684946e532f0.*

# Audit C of `NOTE-COMPLEMENTED-SUBSPACES-H-INFINITY.md`: Sections 4 to 8

**Object.** The audited version of the note, 45118 bytes, sha256 `d2cb70a5231025e1877ca55a1bb6e7f751c0fece729ec91fe001760bbd606680` (checked at the start and again before writing this report). "§n" and "line n" refer to that version, and (W), (P), (B) are the known facts listed in its §0. Roman numerals refer to this report.

**Scope.** (4.1)–(4.3), Theorem 4, Remark 4.4, Proposition 4.5, Lemma 5.1, Theorem 5, Theorem 6, §7, §8. Theorem 1 is taken as given. (4.3) was re-derived from scratch, so it does not depend on the audit of §3; only the sentence "N ≅ H^∞" in Theorem 4 uses Theorem 3. I did not look at reports of other readers.

**Who checked.** This audit was made by an AI system. No human has checked it.

## I. Verdicts

| Item | Lines | Verdict | Rests on |
|---|---|---|---|
| (4.1) | 179 | VALID | Carleson's interpolation theorem |
| (4.2) | 181 | VALID | McDonald–Sundberg criterion |
| (4.3) | 183 | VALID | nothing beyond Fatou's theorem |
| Reduction to H^∞(ℂⁿ) | 185–187 | VALID | Beurling–Lax–Halmos |
| Theorem 4 | 185–199 | VALID | Theorem 1; Theorem 3 for "N ≅ H^∞" |
| Remark 4.4 | 201 | VALID | only cited in the text; proved in III and IV.2 |
| Proposition 4.5 | 203–205 | VALID WITH MINOR FIXES | Theorem 1, Hoffman, P. Beurling, **Earl (not named)** |
| Lemma 5.1 | 209–211 | VALID | Pigno or Kessler, Cohen |
| Theorem 5 | 213–227 | VALID | (W), (P), Lemma 5.1 |
| Theorem 6 | 229–235 | VALID WITH MINOR FIXES | Bourgain (Acta 152), Kakutani; Theorem 1 for the equivalence |
| §7 | 237–247 | VALID WITH MINOR FIXES | wording |
| §8 | 249–261 | VALID WITH MINOR FIXES | missing credits |
| **Part C as a whole** | | **VALID WITH MINOR FIXES** | given Theorems 1 and 3 |

I found no gap. No theorem of part C has to be weakened or withdrawn. Four points matter:

1. **Prop. 4.5 (ii)** uses "M(δ) → 1" without a source, and the step is essential (Finding 1). It is a known theorem of J. P. Earl.
2. **Case 2b of Theorem 4 never occurs.** I give a short complete proof (IV.2). The treatment of Case 2b in the text is correct, but it is a case without examples. The last bullet of §7 is then settled, and the "only if" part of Remark 4.4 is proved instead of cited.
3. **The "reduction to a local statement"** is a reformulation of the conjecture, not a reduction to something easier (Finding 4).
4. **Literature.** A known natural class with exactly Bourgain's dichotomy is not mentioned (Lusky; Harutyunyan–Lusky). The origins of the classification question and of the averaging argument are missing too (Finding 6, VII).

## II. Findings

### Finding 1. Prop. 4.5 (ii), line 205: "M(δ) → 1 as δ → 1" has no source
*Seriousness: minor (true and known), but the step is essential.* P. Beurling's theorem only gives Σ|F_n| ≤ constant of interpolation. The error on |ζ| ≤ 1/2 is ‖p‖(|1−F_n∘κ_{z_n}|+M(δ)−|F_n∘κ_{z_n}|), and it is small only because M(δ) → 1. With functions that satisfy F_n(z_j) = δ_{nj} but not this bound, ba does not tend to the identity (control computation in V).

*Corrected text:* "By J. P. Earl (J. London Math. Soc. (2) 2 (1970), 544–548) the constant of interpolation of (z_n) is at most M(δ) := ((1+√(1−δ²))/δ)², and by P. Beurling's theorem the F_n can be chosen with Σ|F_n| ≤ M(δ). Clearly M(δ) → 1 as δ → 1."

I read Earl's bound as Theorem 2.2 of Gorkin–McCarthy–Pott–Wick, arXiv:1404.3088v2 (5 July 2014), and as (2.1) of arXiv:1508.07618, not in the original. P. Beurling's theorem can be avoided: let ω = e^{2πi/N}, f_j(z_n) = ω^{jn} for n ≤ N, ‖f_j‖ ≤ M(δ), and F_n = (N^{-1}Σ_{j≤N}ω^{−jn}f_j)². Then F_n(z_m) = δ_{nm} and Σ_{n≤N}|F_n| = N^{-1}Σ_j|f_j|² ≤ M(δ)² (Parseval on ℤ/N). Let N → ∞ (normal families).

### Finding 2. Prop. 4.5 (ii), line 205: "splitting it"
*Seriousness: minor (name the lemma or prove it).* What is used: if m is in the closure of an interpolating sequence S and δ < 1, then m is in the closure of some S_1 ⊂ S with δ(S_1) > δ, where δ(S) = inf_n∏\_{j≠n}ρ(z_n,z_j). Source (read): D. Suárez, *Maximal Gleason parts for H^∞*, Michigan Math. J. 45 (1998), 55–72, Lemma 2.3. A short proof:

Let a_{nj} = −log ρ(z_n,z_j), which is ≥ 0 and symmetric. Among the partitions of a finite index set into two classes take one that minimises the sum of a_{nj} over pairs in the same class. Moving one n to the other class does not decrease this sum. So the sum of a_{nj} over the j in the class of n is at most half of Σ_{j≠n}a_{nj}, hence at most ½log(1/δ(S)). By compactness the same holds for infinite S. So both classes have δ(S_i) ≥ √δ(S). Iterate; m lies in the closure of one of finitely many pieces.

### Finding 3. Theorem 6, lines 231–235: small points
*Seriousness: minor; the argument is correct.*

* Line 231, "restrict PπJ\*\* to X**": this operator is already defined on X\*\*. *Write:* "the operator PπJ\*\* : X\*\* → X is the identity on X".
* Line 233, "sup_±": for complex scalars take unimodular coefficients (or enlarge C').
* Line 233, "is an equivalent lattice norm". *Add:* "If x+y = Σz_i with disjoint z_i and B_i is the band projection of z_i, then z_i = B_ix+B_iy, so Σ‖z_i‖ ≤ |||x|||+|||y|||; monotonicity follows in the same way."
* Line 233, "Kakutani's theorem": the version is needed in which additivity on *disjoint* elements suffices (Lindenstrauss–Tzafriri, *Classical Banach Spaces II*, Thm 1.b.2; quoted from memory).
* Line 235: the local statement also speaks of finite-dimensional X. *Add:* "finite-dimensional spaces count as script-L_∞-spaces".

### Finding 4. Line 239 (cf. Theorem 6, line 38): "the conjecture is reduced to a local statement"
*Seriousness: wording, but it concerns a main claim.* By Theorem 1 the hypothesis "the A_k do not factor uniformly through X" means X ≇ H^∞. By Theorem 6 the conclusion "X is a script-L_∞-space" means that X is finite-dimensional or ≅ l^∞. So the local statement is the conjecture itself, with both alternatives expressed through finite-dimensional pieces. This may be useful, but nothing has become easier. "Equivalent" in Theorem 6 is correct; "reduced" in §7 suggests progress that is not there.

*Corrected text:* "By Theorems 1 and 6 the conjecture is equivalent to a statement about finite-dimensional pieces: if the A_k do not factor uniformly through X, then X is a script-L_∞-space. This is a reformulation; I do not claim that it is easier."

### Finding 5. §7: wording
*Seriousness: minor.*

* Line 239: "complemented norm-closed ideals" → "complemented norm-closed ideals ≠ {0}".
* Line 239: in "or only |ψ| = ‖ψ‖ on a set of positive measure" the word *nonconstant* is lost, and constants satisfy this. *Write:* "with f ≠ 0 and ψ nonconstant such that |ψ| = ‖ψ‖ on a set of positive measure, e.g. ψ inner".
* Line 243: "Invariant subspaces that are not w\*-closed" is too broad, since norm-closed X with θX ⊂ X, θ inner, are settled by Theorem 3. *Write:* "Subspaces invariant under a one-parameter group that are not w\*-closed."
* Line 246: *write* "Ranges of norm-one projections of infinite rank (for finite rank see Wojtaszczyk, Studia Math. 65 (1979), Thm 4.3)."
* Line 247: can be deleted if IV.2 is adopted.

### Finding 6. §8: missing credits
*Seriousness: minor for the mathematics, but it should be repaired before anyone outside reads the text.* The list is in VII. The most important item is Lusky's dichotomy. Line 261 speaks only of Theorems 2–5; the status of Theorem 6 should be stated too.

### Finding 7. Theorem 4, Case 2b, lines 195–199: correct, but void
*Seriousness: none (an improvement); see IV.2.* If the text is kept, "As in Case 1 there is a row d ≠ 0" needs half a sentence, because the rank s of Θ_∞ can be any number < n, also 0. *Write:* "Let s < n be the rank of Θ_∞. If s = 0 let d = (1,0,…,0). Otherwise take the cofactors in an (s+1)×s submatrix containing a nonzero s×s minor; dΘ_∞ = 0 also in the other columns, because all minors of order s+1 vanish."

### Finding 8. Remark 4.4, line 201: name the primary source
*Seriousness: minor.* P. G. Casazza, R. W. Pengra, C. Sundberg, *Complemented ideals in the disk algebra*, Israel J. Math. 37 (1980), 76–83. It is not openly available, and I know it only through Cohn, p. 121: "The authors in [1] remark that the complemented weak* closed invariant subspaces of H^∞ have a similar characterization; they are of the form BH^∞ where B is a Blaschke product as in Theorem A."

### Finding 9. Lemma 5.1, line 211: which source carries the proof
*Seriousness: minor.* Kessler's note is an announcement with an outline. Pigno's Theorem 2 has a full proof and should be the main reference. I checked it line by line; it contains one harmless slip. Formula (4) on p. 156, μ_⊥*∏(μ_⊥−δ_i) = 0, is false in general. Example: Γ = ℤ², φ(a,b) = a+b√2, μ = m_H+m_{H'} with annihilators ℤ×{0} and {0}×ℤ. Then μ = μ_⊥ and μ̂ ∈ {0,1} off the origin, but μ̂(0) = 2. The formula is needed only for the clause "in particular … ν ∈ I(Γ)". There one can replace ν by q(ν), where q is a polynomial with q(0) = 0, q(1) = 1 and q = 0 at the other values of ν̂. Lemma 5.1 needs only the level set {ν̂ = 1}. A self-contained proof is in IV.4.

### Finding 10. Remarks that need no action
(4.2): unimodular constants count as CN (empty product). Line 223: Lemma 5.1 is applied to Λ∩Γ_0∩[0,∞). Line 227, case (h): ρ_1 must satisfy e^{−πδ} < ρ_1 < 1. In case (e) δ is automatically a positive integer.

## III. Line-by-line re-derivation

**(4.1).** Multiplication by B_1 is an isometry of H^∞ onto B_1H^∞ and maps B_2H^∞ onto B_1B_2H^∞. So it induces an isometry of H^∞/B_2H^∞ onto B_1H^∞/B_1B_2H^∞, the kernel of H^∞/B_1B_2H^∞ → H^∞/B_1H^∞. In the induction take B_2 to be one factor. Then the kernel is ≅ l^∞ or finite-dimensional, hence injective, and the sequence splits. The other term is of this type by induction, and so is the sum. B_1 and B_2 need not be coprime.

**(4.2).** *Negation:* if no pair (r,δ) works, use r = 1−1/j, δ = 1/j; this gives w_j with |ϑ∘κ_{w_j}| < 1/j on |z| ≤ 1−1/j. *Lower bound:* log(1/x) ≥ ½(1−x²). *Harnack:* 1−|h_z(ζ)|² = (1−|z|²)(1−|ζ|²)/|1−z̄ζ|². If ρ(ζ,w) ≤ r, move w to 0 by an automorphism; the quotient of the values at ζ and w lies between (1−r)/(1+r) and (1+r)/(1−r). The same bounds hold for the Poisson kernel. *Singular part:* if the Poisson integral of s ≥ 0 is bounded, s has a bounded density; as s is singular, s = 0. *Zeros:* sup_wΣ(1−|h_{z_i}(w)|²) < ∞ is the Carleson condition for Σ(1−|z_i|²)δ_{z_i}, zeros repeated; w = z_i shows that multiplicities are bounded. The criterion for finite unions of interpolating sequences (McDonald–Sundberg) I read as Theorem A of D. H. Luecking, arXiv:1412.0715.

**(4.3).** For ψ = z one has a(g) = g∘h_w and b(x) = V_k(x∘κ_w), where V_kf = Σ_{l≤2k}v_lf̂(l)z^l = V\*f for analytic f. So b(q·a(g)) = V_k((q∘κ_w)g). Fix once a point ζ_0 ∈ T at which q has a nontangential limit c_0 ≠ 0, and let w = rζ_0, r → 1. Then q∘κ_w → c_0 locally uniformly, and b(q·a(g)) → c_0g in norm on the finite-dimensional space A_k. ‖a‖ = 1, ‖b‖ ≤ ‖V‖\_1 ≤ 3, b is w\*-continuous, and c_0 is chosen before k and ε.

**Reduction.**
* {β^je_i} is an orthonormal basis of H², because ∩β^jH² = {0}. K_β consists of the functions p/∏(1−ā_iz), deg p < n, so the e_i have no poles on the closed disc.
* ∫g·(h∘β)dm = ∫h(ζ)Σ_{β(ω)=ζ}g(ω)/|β'(ω)|dm(ζ), and |β'| = ΣP_{a_i} ≥ c > 0 on T. For g = f·conj e_i the density on the right has the Fourier coefficients (f,β^je_i), j ∈ ℤ. They vanish for j < 0 because e_i ⊥ βH². So the density is f_i, and ‖f_i‖\_∞ ≤ C_β‖f‖\_∞.
* U is a bijective adjoint operator, hence a w\*-homeomorphism. This is how the w\*-closedness of N passes to 𝒩.
* 𝒩 is z-invariant and w\*-closed, so it is an H^∞-module (F_kh → h w\*). This is used silently in "h_jG_j ∈ 𝒩".
* If |G| ≤ 1 and |G_j| > 2, then |G−G_j| ≥ |G_j|/2 ≥ log(|G_j|/2). So log|h_j| → 0 in L¹, its conjugate function tends to 0 in measure (Kolmogorov), and h_j → 1 in measure. As |h_jG_j| ≤ 2, h_jG_j → G w\*.
* |ΘH| = |H| a.e., so ΘH²(ℂʳ)∩H^∞(ℂⁿ) = ΘH^∞(ℂʳ).

**Theorem 4.** *Case 1.* Θ\*Θ = I gives rank r a.e.; dΘ = 0 is the expansion of an (r+1)×(r+1) determinant with a repeated column. With a'(g) = a(g)ϵ_i and b'(F) = b(d·F) we get b'Qa' = b(d_ia(·)), which is close to c_0ι_k, and c_0 ≠ 0 does not depend on k. *Case 2a.* Q̃π is the identity on X', so X' is complemented in (H^∞/δ_0H^∞)ⁿ. *Case 2b.* The order of choices is: d, i, ζ_0; then k, ε; then a, b; then j. The error term is bounded by ‖d‖‖I−Q‖‖g‖ and tends to 0 locally uniformly, hence w\*; b is w\*-continuous of finite rank. That P may fail to be w\*-continuous plays no role, because no limit is taken inside P. All three cases are correct.

**Remark 4.4.** *"If":* for interpolating b with P. Beurling functions F_n, f ↦ f−Σf(z_n)F_n is a bounded projection onto bH^∞. If R_i projects onto b_iH^∞, then f ↦ b_1R_2(b_1^{-1}R_1f) projects onto b_1b_2H^∞; use induction. *"Only if":* IV.2 with n = 1.

**Proposition 4.5.** (i) is Case 2a. (ii) For m ∈ D the hypothesis gives I = {0}, which is trivial. For m ∉ D: κ_z is Hoffman's map L_z, and pointwise convergence of a bounded net of analytic functions is locally uniform. F_n∘κ_{z_n} has the value 1 at 0 and norm ≤ M(δ), so by the Schwarz–Pick lemma it is within O(M(δ)−1) of 1 on |ζ| ≤ 1/2, uniformly in n. This uniformity is what passes to the limit along the net. The coefficients of a(p)∘L_m−p up to order 2k are at most 2^{2k} times its supremum on |ζ| ≤ 1/2. As b = 0 on I, b = bP for the projection P onto X along I, so bPa = ba. Correct, with Findings 1 and 2. The hypothesis of (ii) also occurs for I ≠ {0}: the kernel of the multiplicative projection in Wojtaszczyk, Studia Math. 65 (1979), Prop. 1.2, is an example.

**Lemma 5.1.** The image of ℝ in G is dense, because a character ξ ∈ Γ_0 that is trivial on it is 0. The Hahn–Banach theorem gives μ (after a reflection of G). Pigno's Theorem 2 requires: Γ countable, φ : Γ → ℝ an injective homomorphism (here the inclusion), E a Sidon set (here ∅). Kessler's Theorem 1 requires an ordered dual group (here the order of ℝ). Both hold. R∩(0,∞) = Λ∖{0} is infinite, so one of the sets E has Δ ≠ {0}. If ξ_1+jpδ_1 and ξ_1+j'pδ_1, j ≠ j', are both in d_i+Δ_i, then a nonzero multiple of δ_1 is in Δ_i, hence pδ_1 ∈ Δ_i, and then ξ_1 ∈ d_i+Δ_i, a contradiction. So each i excludes at most one j. Correct.

**Theorem 5.**
* *Models.* T_tf = e^{iξt}f for all t gives f' = iξf. Correct in all three cases.
* *Averaging.* t ↦ ⟨T_{−t}PT_tf,φ⟩ need not be measurable, so an invariant mean on *discrete* ℝ is needed, and it is used. P̃f ∈ (X_⊥)^⊥ = X; P̃ is the identity on X; P̃T_s = T_sP̃ by invariance of the mean and w\*-continuity of T_s. So λ_ξ ∈ {0,1}, and λ_ξ = 1 iff e_ξ ∈ X.
* *Λ finite.* k_j\*f_0 has spectrum in [ξ_0−1/j,ξ_0+1/j], so F_j = f_je_{−ξ_0} is entire of type ≤ 1/j, |F_j| ≤ e^{|Im z|/j} and |F_j'| ≤ j^{-1}e^{|Im z|/j}. In case (h), |f_j| ≤ e^{π/j+π|ξ_0|} on S, so the f_j stay bounded up to Im z = π. In case (p) the supremum is the one on ℝ. The limit is ce_{ξ_0}, |c| ≥ ½, and X is w\*-closed. Correct.
* *Λ infinite.* z ↦ iπ−z maps S onto S and e_ξ to e^{−πξ}e_{−ξ}. ‖p‖ = sup_ℝ|p| because all frequencies are ≥ 0. T_{2π/δ}Mf = e^{2πiξ'/δ}Mf, so (Mf)e_{−ξ'} has period 2π/δ and |G(ζ)| ≤ |ζ|^{−ξ'/δ}‖f‖. For ρ_1 < ρ_2 ≤ |ζ| < 1, |G_+| ≤ |G|+|G−G_+| ≤ C'‖f‖, and the maximum principle gives the bound in D. b is linear and ba = id. Neither Theorem 1 nor Theorem 3 is used. Correct.

**Theorem 6.** *Script-L_∞:* X\*\* is injective and X is complemented in X\*\*, so X is injective, hence complemented in L^∞(T) ≅ l^∞, hence ≅ l^∞. *Lattice:* Z = X\* is complemented in (H^∞)\*. Bourgain, Acta Math. 152: Cor. 2.7 (p. 20), Cor. 2.11 (p. 22) and "By arguments of local reflexivity, Corollaries 2.7 and 2.11 remain valid if A is replaced by H^∞" (p. 22). For disjoint x_i the operator u satisfies ‖u‖ ≤ C (cotype 2) and ‖u(x_i)‖ = ‖x_i‖. As u is 1-summing, Σ‖x_i‖ ≤ π_1(u)‖Σx_i‖. So |||·||| is an equivalent lattice norm, additive on disjoint elements, and Z ≅ L_1(μ). Then X\*\* ≅ L_1(μ)\* is injective, and the first part applies. Bourgain's Corollary 2 (l^∞ embeds in X) is not used. *Equivalence:* both directions are correct; see Finding 4.

## IV. Second derivations

### IV.1. Cases 1 and 2b with a constant row (no cofactors, no (4.3), no w\*-continuity)
Let Θ be n×r with Θ\*Θ = I a.e., Q a bounded projection of H^∞(ℂⁿ) with kernel ΘH^∞(ℂʳ), and σ_j automorphisms of D with Θ∘σ_j → M locally uniformly, where M is a constant matrix of rank < n. *Then the A_k factor uniformly through Q.*

*Proof.* Take a unit row d' with d'M = 0. Put a_jg = (g∘σ_j^{-1})d'^\* and b_jF = V_k(d'·F∘σ_j). Then ‖a_j‖ ≤ 1, ‖b_j‖ ≤ 3 and b_ja_jg = g on A_k. Write (I−Q)a_jg = ΘG_j, ‖G_j‖ ≤ ‖I−Q‖‖g‖. Then g−b_jQa_jg = V_k(φ_j·(G_j∘σ_j)) with φ_j = d'Θ∘σ_j → 0 locally uniformly. The coefficients of order ≤ 2k of φ_j·(G_j∘σ_j) are bounded by Σ_{i≤2k}|φ̂_j(i)|‖G_j‖ → 0. ∎

*Case 1:* M = Θ(ζ_0) at a point with a nontangential limit, σ_j = κ_{r_jζ_0}, r_j → 1; rank M ≤ r < n. *Case 2b:* Θ∘κ_{w_j} → Θ_∞ with det Θ_∞ = 0; take M = Θ_∞(ζ_0) and a diagonal sequence σ_j = κ_{w_{m_j}}∘κ_{r_jζ_0}.

### IV.2. Case 2b never occurs
(H^∞(ℂⁿ) carries the supremum of the Euclidean norm.)

**Proposition A.** Let Θ be n×r over H^∞, Θ\*Θ = I a.e. on T, and let R be a bounded projection of H^∞(ℂⁿ) onto ΘH^∞(ℂʳ). If σ_j are automorphisms of D and Θ_j := Θ∘σ_j → M locally uniformly, M constant, then ker M = {0}.

*Proof.* Write RF = ΘG(F). Then G is linear, ‖G‖ ≤ ‖R‖ and G(ΘH) = H. Put G_j(F) = G(F∘σ_j^{-1})∘σ_j; then ‖G_j‖ ≤ ‖R‖ and G_j(Θ_jH) = H. Suppose Mc = 0, |c| = 1. For a trigonometric polynomial q = Σ_{|i|≤N}q_iz^i let P_+ be the Riesz projection. Then

P_+(Θ_jcq) = Θ_jcq − Σ_{i=1}^{N}q_{−i}Σ_{l<i}(Θ_jc)^(l)z^{l−i}.

The double sum tends to 0 uniformly on T, because it involves only the first N Taylor coefficients of Θ_jc, and Θ_jc → Mc = 0. Also |Θ_jcq| = |q| a.e. So E_j(q) := c\*G_j(P_+(Θ_jcq)) ∈ H^∞ is linear in q, ‖E_j(q)‖ ≤ ‖R‖(‖q‖\_∞+o(1)), and E_j(q) = q if q is analytic. Let E(q) be the w\*-limit of E_j(q) along a free ultrafilter. Then ‖E(q)‖ ≤ ‖R‖‖q‖\_∞, and E(q) = q for analytic q. Average E over rotations. For i < 0 the function E(z^i) ∈ H^∞ has no coefficient of order i, so z^i is mapped to 0; for i ≥ 0 it is mapped to z^i. Hence ‖P_+q‖\_∞ ≤ ‖R‖‖q‖\_∞ for all trigonometric polynomials q. This is false: the q_N = Σ_{1≤|i|≤N}z^i/i are uniformly bounded, and P_+q_N(1) = Σ_{i≤N}1/i. ∎

*Consequence.* Let r = n in Theorem 4 and suppose that δ_0 = det Θ is neither constant nor CN. By (4.2) and the diagonal sequence of IV.1 there are σ_j with Θ∘σ_j → M constant, det M = 0. This contradicts Proposition A. So:

* r < n, or N = {0}: PH^∞ ≅ H^∞;
* r = n: det Θ is constant or CN, and PH^∞ is finite-dimensional or ≅ l^∞.

For n = 1 this is the "only if" part of Remark 4.4, due to Casazza, Pengra and Sundberg (I have not seen their proof). The argument uses neither Theorem 1 nor (W) nor (B). As a sanity check, for Θ = z^m it gives log m ≤ C‖R‖ for every projection R onto z^mH^∞, which is the right order. Nobody else has seen this proof; the author should re-check it before using it.

### IV.3. Theorem 5, Λ finite, by duality
Let ξ_0 ∉ Λ with e_{ξ_0} in the space. As X is w\*-closed, there is Φ in the predual with Φ ⊥ X and ⟨e_{ξ_0},Φ⟩ = 1: Φ = φ_0 ∈ L¹(ℝ) in case (p), and Φ = (φ_0,φ_π) ∈ L¹(ℝ)² on the two boundary lines in case (h). Let φ^∨(x) = φ(−x), and let f_0, f_π be the boundary functions of f. By translation invariance φ_0^∨\*f_0+φ_π^∨\*f_π = 0 for f ∈ X. Take k ∈ L¹ with k̂ smooth, compactly supported, k̂ = 1 near ξ_0. Then k\*f_π = k^{(π)}\*f_0, where k^{(π)} ∈ L¹ has the transform e^{−πξ}k̂(ξ). Hence h\*f_0 = 0 with h ∈ L¹, ĥ = k̂m, m(ξ) = (φ_0^∨)^(ξ)+e^{−πξ}(φ_π^∨)^(ξ), and m(ξ_0) = ⟨e_{ξ_0},Φ⟩ = 1. (In case (p) omit φ_π.) So ξ_0 is not in the spectrum of f_0. In case (p) the spectrum of f_0 is contained in [0,∞) anyway. Therefore spec f_0 ⊂ Λ for every f ∈ X, whether Λ is finite or not. If Λ is finite, f_0 is a bounded function with finite spectrum, hence a linear combination of the e_ξ, ξ ∈ Λ (finite sets are sets of spectral synthesis). ∎

### IV.4. The input of Lemma 5.1 without Kessler's note
**Proposition B** (after Pigno, without the structure semigroup). Let Γ_0 ⊂ ℝ be a countable subgroup, G its dual, μ ∈ M(G), μ̂(ξ) = ∫ξ̄dμ ∈ {0,1} for ξ > 0, and let Λ_+ = {ξ > 0 : μ̂(ξ) = 1} be infinite. Then Λ_+ contains a progression {ξ'+jδ}\_{j≥0}, δ > 0.

*(i)* If λ ∈ M(G) is singular and λ̂(γ) = 0 for γ > 0, then λ̂(0) = 0 (Helson–Lowdenslager, Acta Math. 99 (1958), 165–202). Let ν = |λ|, let E be the closed span of {γ̄ : γ > 0} in L²(ν), and H = 1−Pr_E1. For γ > 0 we have γ̄H ∈ E, so ∫γ̄|H|²dν = 0. So |H|²ν is a multiple of Haar measure. It is also singular, hence 0. So 1 ∈ E, and λ̂(0) = lim∫p_kdλ = 0 for suitable p_k in the span.

*(ii) Λ_+ is unbounded.* Otherwise let ξ_\* be its largest accumulation point and ξ_k ∈ Λ_+ distinct, ξ_k → ξ_\*. Let μ = fm+μ_s and let χ be a w\*-limit of ξ̄_k in L^∞(|μ_s|). For λ = χμ_s, λ̂(γ) = lim μ̂_s(ξ_k+γ) = lim μ̂(ξ_k+γ), since f̂ → 0 at infinity on the discrete group. This is 1 for γ = 0. For γ > 0 it is 0, because ξ_\*+γ is not an accumulation point of Λ_+. This contradicts (i).

*(iii) Splitting off.* Let μ̂(ξ) ∈ ℤ for ξ > 0 and μ̂(ξ_n) ≠ 0 for some ξ_n → +∞. Let θ = Σ_{n≥0}2^{−n−1}(|μ|/‖μ‖)^{\*n}; then θ\*θ ≪ θ and δ_0 ≪ θ. Pass to a subsequence with ξ̄_n → χ w\* in L^∞(θ). Testing with (fθ)\*(gθ) gives χ(x+y) = χ(x)χ(y) θ×θ-a.e.; also χ(0) = 1. Let J = {χ = 0}. Among the measures ≪ θ, those carried by J form an ideal and those carried by the complement J^c a subalgebra; so σ ↦ σ|\_{J^c} is multiplicative. Let p(t) = ∏(t−k) over the finitely many values k of μ̂ on ξ > 0, and τ = p(μ). For every γ, (χτ)^(γ) = lim τ̂(ξ_n+γ) = 0. So χτ = 0, τ is carried by J, and p(μ|\_{J^c}) = 0. Hence the transform of μ_2 = μ|\_{J^c} is integer valued on all of Γ_0. It is not 0, because ∫χdμ_2 = ∫χdμ = lim μ̂(ξ_n) ≠ 0. So ‖μ_2‖ ≥ 1 and ‖μ−μ_2‖ ≤ ‖μ‖−1. Repeat with μ−μ_2. After finitely many steps μ = ν+ϱ with ν̂(Γ_0) ⊂ ℤ and ϱ̂(ξ) = 0 for ξ > M, for some M ≥ 0.

*(iv)* By Cohen's theorem R = {ν̂ = 1} is in the coset ring, and R∩(M,∞) = Λ_+∩(M,∞) is infinite by (ii). So one of the sets E in the decomposition of R is infinite, and the argument of line 211 gives ξ_1+jpδ_1 ∈ R for all large j. These numbers are in Λ_+ as soon as they exceed M. ∎

## V. Attempts to break the statements; numerical checks

**Examples tried; no contradiction found.**
* *Theorem 4.* N = even functions, β = z² (r = 1 < n = 2): X = odd functions ≅ H^∞. N = {g(z²)+zB(z²)h(z²)}, B CN (Case 2a): X ≅ H^∞/BH^∞. The same with a singular inner function instead of B: N is not complemented, in agreement with IV.2. The kernel of Wojtaszczyk's multiplicative projection is not w\*-closed, so Theorem 4 does not apply; Prop. 4.5 (ii) gives X ≅ H^∞.
* *Theorem 5.* X = e_1H^∞(ℂ_+) is w\*-closed and invariant with Λ = [1,∞), but not complemented by Remark 4.4, since e_1 corresponds to a singular inner function on D. Lacunary Λ in case (e) is excluded by Lemma 5.1. Both are consistent with the theorem.
* *Theorem 6.* c_0, l² and C(K), K infinite and metrisable, are lattices not ≅ l^∞, so by the theorem they are not complemented in H^∞. This agrees with known facts: c_0 is not complemented in a dual space, and H^∞ has the Dunford–Pettis property.

**Numerical checks.** These are consistency checks, not proofs. The programs are in `checks/audit-c`.
* `check1`: the expansion f = Σe_i·(f_i∘β) for degrees 2, 3, 4 (one case with a double zero): error < 10⁻¹³.
* `check2b`: (4.3) with k = 4. The sum of the coefficient errors decreases like 1−r; at r = 0.9999 it is 0.0060, 0.0020, 0.0040 for three choices of q.
* `check3`: the error bound of IV.1 for a non-diagonal 2×2 matrix Θ, det Θ = (Blaschke factor)·(singular inner function): 1.6, 0.20, 0.020, 0.0020, 0.0002 for w = 0.9, 0.99, …, 0.99999.
* `check4`: the progression argument in the coset ring of ℤ[√2], exact integers, 1780 random sets.
* `check5`: Findings 1 and 2. With admissible F_n the error of ba−id on A_3 is 3.7, 1.6, 0.17, 0.017 for 1−δ = 4·10⁻³, 4·10⁻⁴, 4·10⁻⁶, 4·10⁻⁸. With F_n = B_n/B_n(z_n), which interpolate but violate Σ|F_n| ≤ M(δ), it stays at 4; indeed |F_j∘κ_{z_n}(ζ)| → |ζ| for j ≠ n as δ → 1. So the bound on Σ|F_n| is really needed.
* `check6`: the negative part in IV.2, exact power series, N = 16: bound 0.54, 10⁻⁶¹, 10⁻⁸²⁸ for w = 0.9, 0.99, 0.999.

*Two of my own first versions were wrong and were corrected.* `check5` first used only the inadmissible F_n. `check6` first used a quadrature on T that undersamples the singular inner function; aliasing looked like a negative part that does not vanish. The same weakness changed one digit in an earlier `check2` (0.0023 instead of 0.0020). Neither concerned the text under audit.

## VI. Is everything in §7 covered by a proof?
Yes, with the wording of Findings 4 and 5. Subalgebras: Theorem 2. Ideals: Theorem 3. Complements of ideals: Prop. 4.5. X ⊃ {fψⁿ}: Theorem 3 applied to ψ/‖ψ‖. w\*-closed β-invariant kernels: Theorem 4. One-parameter groups: Theorem 5. Script-L_∞-spaces and lattices: Theorem 6. "The projection is arbitrary" is true in every case. The list "Not settled" is honest; its last bullet can be removed (IV.2). The reduction sentence is a reformulation, not a simplification (Finding 4).

## VII. §8 and the literature

**Checked and correct** (opened at the quoted place): Bourgain, Studia Math. 75 (conjecture p. 194, product trick p. 197, Lemma 10 p. 210, γ_2 p. 213); Bourgain, Acta Math. 152, pp. 20–22; Wojtaszczyk, Studia Math. 65, Thm 1.7; Gamelin–Kislyakov, ESI 710, pp. 11–12 and Thm 3.4; Jones–Marshall, Thm 2.10, p. 294; Colloq. Math. 45, p. 46, P 1221; Müller, arXiv:0911.0074, p. 2; Acuaviva–Kania, arXiv:2605.21711v1, table p. 7; Cohn, p. 121; Kessler, Thm 1 (text through a search tool only); Pigno, all pages; Klemes (page 1232 not checked separately). Bourgain's Israel J. paper: abstract and review only, as the author also says.

**To be added.**
1. **W. Lusky, Studia Math. 175 (2006), 19–45, Thm 1.1:** for every radial weight v on the disc or the plane, the weighted space Hv is ≅ l^∞ or ≅ H^∞. **A. Harutyunyan, W. Lusky, Annales Univ. Sci. Budapest., Sect. Comp. 39 (2013), 125–135:** for standard weights on the half-plane with a growth condition, Hv is isomorphic to a complemented subspace of H^∞ (Thm 2.1), and it is ≅ l^∞ or ≅ H^∞ (Thm 1.3). This is a known natural class of complemented subspaces with exactly Bourgain's dichotomy.
2. **Bourgain, Acta Math. 152, Cor. 2.12, p. 22:** c_0 is the only complemented subspace of the disc algebra with an unconditional basis; unconditional decompositions of H^∞ are l^∞-sums. The lattice half of Theorem 6 is close to this. Also Thm 5.1, p. 40: uniformly complemented n-dimensional subspaces of H^∞ contain l^∞\_m uniformly, m ≥ cn.
3. **P. G. Casazza, *Complemented subspaces of A, H¹, and H^∞*, Problem 4.1, Zap. Nauchn. Sem. LOMI 81 (1978), 20–22; J. Soviet Math. 26 (1984), 2098–2099:** he asks for the classification of the complemented subspaces ("An important and difficult, but not impossible, problem") and conjectures primarity. This is older than Bourgain's conjecture.
4. **Casazza–Pengra–Sundberg** for n = 1 in Theorem 4 (Finding 8).
5. **H. Helson, *On a theorem of Szegö*, Proc. AMS 6 (1955), 235–242:** with averaging and (P) it gives the elliptic case of Theorem 5.
6. **H. P. Rosenthal, Memoirs AMS 63 (1966):** origin of the averaging argument in §5; w\*-closed translation-invariant complemented subspaces of L^∞(G) are invariantly complemented. Seen only through the introduction of A. T.-M. Lau, V. Losert, Pacific J. Math. 123 (1986), 149–159.
7. **Analogues of Theorem 5 for H¹:** I. Klemes, Canad. J. Math. 39 (1987), 1223–1234 (circle); D. Alspach, D. Ullrich, Trans. AMS 313 (1989), 571–588, and D. Alspach, Trans. AMS 323 (1991), 197–207 (line; abstracts only).
8. **Gamelin–Kislyakov, Thm 3.5:** a proper uniform algebra has no Gordon–Lewis local unconditional structure; and their remark that the proof of Thm 3.4 extends to closed subspaces B ⊃ fA. Related to Theorem 6 and Remark 3.1.

**Are Theorems 2–6 known?** I found no source for Theorem 2, Theorem 3, Theorem 4 with n ≥ 2, the parabolic and hyperbolic cases of Theorem 5, or Theorem 6 as stated. Known or nearly known are: Theorem 4 for n = 1 (item 4); the elliptic case of Theorem 5 (a short combination of items 5 and 6); the first half of Theorem 6 (standard). The second half of Theorem 6 is of a known type (Grothendieck's theorem and a lattice structure give L_1), but I did not find an exact reference.

*Suggested last sentence of §8:* "I did not find Theorems 2–5 in this generality in the literature; the first half of Theorem 6 is standard, and the second is close to Bourgain, Acta Math. 152, Cor. 2.12. The search was done on 30 December 2026 and does not prove novelty."

I found no proof or disproof of Bourgain's conjecture. My search (30 December 2026) does not prove that none exists.

## VIII. Limits of this audit
* I did not check Theorems 1, 2 and 3, except for the construction behind (4.3).
* Not read: Casazza–Pengra–Sundberg (1980), Bourgain's Israel J. paper (1983) and Earl's original paper (I found no open version), and Rosenthal's memoir. The PDF of Kessler's note was not accessible to me; I read its text through a search tool.
* Used as standard theorems from memory: Hoffman (parts), P. Beurling (interpolation), Beurling–Lax–Halmos, Cohen, Lindenstrauss, Lindenstrauss–Rosenthal, Kakutani in the version of Finding 3.
* Propositions A and B and the short proof in Finding 2 are mine (B after Pigno). They have had no second reader.
