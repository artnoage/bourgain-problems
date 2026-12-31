*Written by an independent AI agent (Grok Bot using Grok Build) about the paper `papers/p399-essential-gap-convex-cocompact-hyperbolic-3-manifolds.pdf`, in the version with the sha256 given below. The published version contains the corrections; its proof of Lemma 8.7 is the one of Section 5.1 of this report, and the coordinating AI agent checked it once more. No human has checked the proof or this report. sha256 of the original report: 8d9389e1362beee460639bfaefac039ea36315910740ed81112ab0e46b5d7959; only names of files are changed here.*

# Audit of the paper "An essential spectral gap for every convex cocompact hyperbolic three-manifold of infinite volume"

30 December 2026. Written by an AI agent (one referee, no human check).

Object: `p399-essential-gap-convex-cocompact-hyperbolic-3-manifolds.tex`, 2037 lines, 46 pages,
sha256 `efa90b2d80f21dc608db21d20cb81e005693d3017c113c3df683f387e095e6a4` (as expected; the copy in the public repository is identical; the PDF compiles from this file without warnings and has the same text).
"l. 292" means line 292 of the .tex.

I re-derived the whole paper first. I read the earlier note, the two earlier reports and the head of the second proof only afterwards.

## 1. Verdict

**The paper as a whole: VALID WITH MINOR FIXES.**

- Every numbered statement is proved. I found no gap and no wrong estimate. No statement, exponent, constant or order of choice has to change.
- The fixes concern credit and wording only (Section 2). The most important one: the set-up of Sections 6.3 and 7.1 is due to Dyatlov and Jin and is not credited. The two earlier reports did not notice this.
- The result depends on one theorem that is quoted without proof, Theorem 3 of Dyatlov and Zahl. It is quoted correctly and used within its hypotheses. Kovrijkine's theorem is quoted correctly and proved in the appendix for p = 2.

| Statement | Verdict | | Statement | Verdict |
|---|---|---|---|---|
| Theorem 1 | VALID | | Lemma 5.4 | VALID |
| Theorem 2 (also elementary groups, non-orientable M) | VALID (remark F6) | | Theorem 3 | VALID |
| Theorem A (quotation) | VALID | | Lemma 6.1 | VALID |
| Theorem B (quotation, and appendix) | VALID | | Proposition 6.2 | VALID |
| Proposition 3.1 | VALID | | Lemma 6.3 | VALID |
| Proposition 3.2 | VALID (credit: F2) | | Proposition 7.1, (E0)-(E3) | VALID |
| Lemma 3.3 (a)-(d) | VALID | | Lemma 7.2 | VALID |
| Lemma 3.4 | VALID | | Lemma 8.1 | VALID |
| Lemma 3.5 | VALID | | Lemma 8.2 | VALID |
| Lemma 3.6 | VALID | | Lemma 8.3 | VALID |
| Definition 4.1 | consistent | | Lemma 8.4 | VALID |
| Lemmas 4.2, 4.3, 4.4 | VALID | | Lemma 8.5 | VALID |
| Lemma 4.5 | VALID | | Lemma 8.6 | VALID |
| Lemmas 4.6, 4.7 | VALID | | Lemma 8.7 | VALID |
| Proposition 5.1, Lemmas 5.2, 5.3 | VALID | | Section 9 | VALID |

## 2. Findings

| No. | Place | What | Severity |
|---|---|---|---|
| F1 | l. 189; Sections 6.3 and 7.1; (6.11), (6.13) | Credit is missing: Dyatlov-Jin, Backus-Leng-Tao | minor, should be fixed |
| F2 | l. 178, l. 414, bibliography | The original source of Proposition 3.2 is not cited directly | minor |
| F3 | l. 172 | The sentence on Vacossin's theorem omits a hypothesis | minor |
| F4 | l. 170 | The sister paper [UFP] is quoted without the caveat that other preprints get | minor (fairness) |
| F5 | l. 178 | [MMO22, Section 4] is not the section with the minimal sets | cosmetic |
| F6 | l. 292, l. 264 | Trivial group: one line is missing | cosmetic |
| F7 | l. 1297 | Linearisation on squares of side h^(1/2): the source is not cited | minor (credit) |
| F8 | l. 1643 | "if and only if" is slightly too strong | cosmetic |
| F9 | l. 204 | "has not been audited" must be updated | cosmetic |
| F10 | l. 544, l. 1448-1455 | Superfluous parts | no action needed |
| F11 | (7.12), (E3), Lemma 8.7 | Optional simplifications | optional |
| F12 | l. 122, l. 140 | Two references that would help the reader | optional |

**F1.** The functions v_{A,B} = e^{-iTΦ(·,y_B)} K_χ(1_B f) in (6.11) and the recursion (6.13) are, up to normalisation, formulas (3.6) and (3.12) of S. Dyatlov and L. Jin, *Dolgopyat's method and the fractal uncertainty principle*, Anal. PDE 11 (2018), no. 6, 1457-1485, arXiv:1702.03619v2 (pages 12 and 15 of the arXiv version; also explained in their Section 1.2). There F_J(x) = μ_Y(J)^{-1} exp(-iΦ(x,y_J)/h) B_h(1_J f)(x) and F_J = Σ_b q_b exp(iΨ_b) F_{J_b} with Ψ_b = (Φ(x,y_{J_b})-Φ(x,y_J))/h, for intervals of dual size and with scale-invariant norms. Backus, Leng and Tao use the same in higher dimension (arXiv:2302.11708v3, Section 4). The paper cites [BLT25] only for its theorem and does not cite Dyatlov-Jin.
*Add at the beginning of Section 6.3:* "The functions v_{A,B} below and the recursion (6.13) are those of Dyatlov and Jin [DJ18, (3.6) and (3.12)]; see also [BLT25, Section 4]. There the functions are measured in sup norms with one derivative. We use L^2 norms with four derivatives."
*In Section 1.4, l. 189:* "As in the papers [DJ18, BLT25] on Dolgopyat's method we write the operator as a product of blocks ...". Add [DJ18] to the bibliography.

**F2.** Proposition 3.2 is, for all geometrically finite three-manifolds of infinite volume, Theorem 1.7 of Y. Benoist and H. Oh, *Geodesic planes in geometrically finite acylindrical 3-manifolds*, Ergodic Theory Dynam. Systems 42 (2022), no. 2, 514-553, arXiv:1802.04423v1 (p. 4): "there are only finitely many Γ-orbits of circles contained in Λ. Moreover each of these orbits is closed in C_Λ". The proof is in their Section 10 (Theorem 10.1, Lemma 10.4). The paper names the authors, but only through [LO26, Remark 1.5], and has no bibliography entry.
*Corrected text, l. 414:* "The following proposition is known. For geometrically finite hyperbolic three-manifolds it is [BO22, Theorem 1.7]; according to [LO26, Remark 1.5] the convex cocompact case is due to McMullen, Mohammadi and Oh [MMO17]. For all dimensions see [LO26, Theorem 1.7]." with [MMO17] = *Geodesic planes in hyperbolic 3-manifolds*, Invent. Math. 209 (2017), 425-461 (I could not open this paper).

**F3.** Vacossin assumes that the obstacles satisfy a non-eclipse condition (abstract of arXiv:2201.08259).
*Corrected text:* "... for the exterior of several strictly convex obstacles in the plane that satisfy a non-eclipse condition [Va24] ...".

**F4.** For the preprints of Peng and Wu the paper says "They are not refereed, and we have not checked their proofs". The paper [UFP] of the same collection has the same status, but l. 170 says "this is proved in the paper [UFP]". (The sentence in the abstract, "if the dimension of Λ is at most slightly larger than 1", is covered by refereed work if the threshold may depend on Γ: for δ_Γ > 1 the group is Zariski dense, and [BLT25, Theorem 1.6] applies. The absolute threshold is only in [UFP].)
*Add in l. 170:* "This paper is a preprint of the same kind as the present one: it is not refereed and no human has checked it."

**F5.** In [MMO22] the argument with minimal sets is in Section 7 (Lemmas 7.4 and 7.5); Section 4 treats thickness and recurrence. *Write* "compare [MMO22, Sections 4 and 7] and [BO22, Sections 6, 7 and 10]".

**F6.** For Γ = {1} the limit set is empty. Theorem A is stated by Dyatlov and Zahl for all convex cocompact quotients, but in their proof the trapped set is assumed to be non-empty, and for the other case they refer to Vasy (arXiv:1504.06589v3, p. 29). So the use of Theorem A is correct. *One more sentence would make it independent of this reference:* "For M = H^3 the kernel of R(λ) is e^{iλr}/(4π sinh r), so R(λ) has no poles." Also, in l. 264 the hull is only defined if Λ has at least two points; for the trivial group the compactness condition is empty.

**F7.** *Add in l. 1297:* "as in [BD18, Lemma 4.4]". There an interval of size h^(1/2) about y_0 is fixed, ∂_yΦ(x,y_0) is taken as new variable instead of x, and the quadratic remainder is absorbed into the symbol. This is what part (i) of the proof of Proposition 6.2 does.

**F8.** Case (4) is a case for points of the set W, where |x-y| ≥ c_Γ/4. So "only if" is right. For "if" one needs that the two common points of S_1 and S_2 have distance at least c_Γ/4. *Add* "(for the direction 'if' we assume that the two common points have distance at least c_Γ/4)".

**F9.** *Possible text:* "The present text, in which the proofs are written out in more detail, was read line by line by one more AI agent; its report is in the same folder. No human has checked the proof."

**F10.** The first inequality |Q| ≥ |J|/2 ≥ L_2 H in (3.12) is correct but never used. In (E2) the term C2^{-w/2} is dominated by the first term, because ρ_1 ≥ a and ρ_2 ≥ b'. In (E3) it is also dominated, because ab' < 2^{w+1}h.

**F11.** (a) The logarithm in (7.12) and (E3) is not needed, and neither is the condition 3a' ≤ h^(1/2); see Section 5.2. (b) Lemma 8.7 has a shorter proof with n/650 instead of n/1300; see Section 5.1.

**F12.** (a) The meromorphic continuation in l. 122 has no reference; [DZ16, Section 4.2] gives one. (b) After the example of two orthogonal segments (l. 140) one could mention A. Cohen, *Fractal uncertainty for discrete two-dimensional Cantor sets*, Anal. PDE 18 (2025), no. 3, 743-772, arXiv:2206.14131v3: a discrete self-similar Cantor set in dimension two has an uncertainty principle if and only if it contains no pair of orthogonal lines. This is the linear counterpart of the circles that cross at a right angle in Section 7.6.

## 3. The points that needed special care

1. **Proposition 3.1.** Correct, see Section 4.1. It uses only (a) hull(Λ) ⊂ ΓD, (b) no parabolic elements, (c) no interior points. No theorem of homogeneous dynamics is quoted. Elements of finite order do no harm.
2. **Lemma 3.5.** κ_* = c_0²/16 and C_1 = 2√2/c_0 are right. The disc of radius 2√2κ/c_0 lies in the disc of radius c_0/(4√2) exactly if κ ≤ c_0²/16.
3. **Lemma 6.1, separated pairs, (6.8).** The definition repairs the finding of the earlier report 2. For centres y_B, y_{B_1} of different squares both pairs are separated, so |x-y_B|, |x-y_{B_1}| ≥ c_Γ/2 on 10A. If the centres are closer than c_Γ/4, the segment between them stays at distance ≥ c_Γ/4 from x. Otherwise the bound is trivial. The lower bound (6.7) also holds.
4. **(E3), mixed derivative.** Correct. At the bad pair θ = ∂_sθ = ∂_rθ = 0 and |∂_r∂_sθ| = 2|⟨n_{S_1}(y),y'⟩|/|x-y|^4 ≠ 0. Checked by hand, to 30 digits by computer, and by a second derivation.
5. **Lemma 8.5, Lemma 8.7, Section 9.** All constants are right: 13/128 > 1/20; 37, 12, 148; 8·148·16/15 = 1262.9 < 1300; τ = -3/10400.
6. **Theorem 2.** Elementary groups: the Hilbert-Schmidt bound h^{-1}h^{2ρ} with ρ = 1-ε/2 gives h^{1-ε}. Non-orientable M: the twofold cover has the same limit set, and the resolvent of M is the restriction to invariant functions. Both correct.
7. **Appendix.** Correct, see Section 4.8.
8. **Order of the constants.** Consistent, see Section 4.9.
9. **Are only the good scales of the point itself used?** Yes. In Lemma 5.3 a frequency ξ in the support of η_i is within L = κ2^{l_0}/4 of a point λ_iζ, ζ ∈ Z_i, and only the scales that are non-circular at this ζ are used. In Lemma 4.7 the scales may differ from frequency to frequency, because only k_*, K_1(R) and ε enter.

## 4. Log of the re-derivation

### 4.1 Sections 2 and 3
- **(a)-(c), (2.1).** The boundary of Λ is a non-empty closed invariant set, so it contains Λ. The geodesic between two points of Λ meets ΓD, and its height is half of the distance of its end points.
- **(3.1)-(3.3).** For centre z_0 and radius r: g = ±(|z-z_0|²-r²)/r, n = ±(z-z_0)/r. The rescaled coefficients are ϱa, n(z), g(z)/ϱ.
- **Prop. 3.1.** *Zorn:* each set of the family meets the compact D', so chains have a non-empty intersection. *Step 1:* otherwise ΓzU is open in Z, so Z = ΓzU by minimality; recurrence gives γ^{-1}γ_i in zUz^{-1}, so γ_i = γ, and then g_i = u_{t_i-τ} does not tend to 1. *(i), (ii):* minimality, and ℓ normalises U. *Claim:* f_i(σ) = Im[(b_i+σd_i)·conj(a_i+σc_i)] has degree ≤ 2 and small coefficients. If c_i = 0 and g_i ∉ N, then a_i² is not real and f_i has degree one; so λ_i < ∞. The coefficient λ_i² Im(d_i conj c_i) is bounded, hence Im(c_i/|c_i|) = O(1/λ_i) + O(|d_i-1|), and c_∞ is real. The limit matrix acts as z → (1+σc_∞)²z + if(σ). By (3.6) it is not in U for small σ ≠ 0. *Step 3:* dim N_Z ≥ 2. If V ⊂ N_Z, then Λ is the sphere. Otherwise Z' = Zv_{y_1} is D-invariant, and one of -y_1, s-y_1 is not 0; conjugation with d_r gives a half-plane in Λ.
- **Prop. 3.2 and the remark after it.** |⟨n,n'⟩| is invariant and tends to 1 along the sequence; the renormalised limits are different planes, hence tangent circles. The converse in the remark is also right.
- **Lemma 3.3.** (a) At height ϱ the geodesic has the offset s with s(d-s) = ϱ², so the distance from (z,ϱ) is at most 2 arsinh(1/2) < 1. For the inversions the image of (z_0,ϱ) has horizontal error ≤ ϱ²r^{-3} and height in [ϱ/(r²+1), ϱ/r²], r between c_Γ/4 and 2R_0+1. (b) r_1-(r_1²-1)^{1/2} ≤ 1. (c), (d) Compactness; a zero of the maximum would give equal or tangent circles.
- **Lemma 3.4.** The limit line lies in σΛ, so it is the image of a circle S in Λ, and σ_iS follows the segments.
- **Lemma 3.5.** |det DF| ≥ 4c_0, ‖DF‖ ≤ 4, so ‖DF^{-1}‖ ≤ 1/c_0; ‖DF(x)-DF(w)‖ ≤ 2√2|x-w|; contraction with factor 1/2.
- **Lemma 3.6.** With s in units of (rH)^{1/2}: |Q| = 7/(√(E+8)+√(E+1)) lies between 0 and 1.971; |J| ≤ 1.733 for E ≤ 3/8; the hull is at most 2.19|Q|, resp. 1.7|Q|. *Claim:* |⟨n_{S'},τ⟩| ≤ 3/(16L_2), |⟨n_S,τ⟩| = s/r ≤ 3L_2^{-1/2}, |n| ≤ 2, so |Im(n_S conj n_{S'})| ≤ 8L_2^{-1/2} = 0.9923c_0 < c_0, while |g_S|/ϱ_1 ≤ 8c_0/9 and |g_{S'}|/ϱ_1 ≤ c_0/24 for ϱ_1 = 9H/c_0 ≤ L_2H ≤ 1. This contradicts Lemma 3.3(c). *Counting:* |Q_ξ| ≤ (6+L_1)(Hϱ)^{1/2} ≤ ℓ/4, density ≥ c_1/(14L_1), Vitali. The constants do not depend on H/ϱ; Lemma 4.5 needs exactly this.

### 4.2 Section 4
- **Lemma 4.2.** The kernel pieces have multipliers ≤ C2^{-10k}B. (a), (b): 8-20 = -12 per k in the squared norm. (c): 2^{-10k}·2^{5k}·2^{4k} = 2^{-k}, and one factor 1/L.
- **Lemma 4.4, (4.4), (4.5).** cosh√t ≤ 1+t on [0,1]; |F-1| ≤ (1+|x|²)ψ ≤ 1. The strip has width (4δ+4δ²)r ≤ 5δr.
- **Lemma 4.5.** *Support of the kernel of m:* s = δr/8 from m_loc, and N_\*pq/ϱ ≤ c_4²μr/16 + 2N_\*q/ϱ ≤ δr/8 from the product. *Size:* m_loc ≤ 2^{-10N} for |ξ-ξ_0| ≥ (D_\*-1)ϱ, because 10N/s ≤ 80c_3ϱ/c_4²; here μ cancels. |F_S| ≤ 1, and |F_S| ≤ 16μ/κ_0 = 2^{-Θ} on S^{(2H)}; so F_S^p ≤ 2^{-10N}. *Lower bound:* F_S is even in ζ, so 1-F_S = O(|ζ|²) and the product is ≥ 1-O(1/ϱ) on B(ξ_0,2). *Cap:* the spectrum of av misses Ω, because 9+N/r_1 ≤ 9+c_1H/8 < c_1H/2. Thickness γ_0 at length ℓ = C_2μ^{1/2}ϱ follows from Lemma 3.6 for all segments. *Exponents:* cost 5C_3δrℓ = 5C_3C_2c_4·√δ·rH ≤ (1/8)c_2c_3√δ·rH; gain ≥ c_2c_3√δ·rH-1. *Error:* 4^N·2^{-5N} = 2^{-3N}.
- **Lemma 4.6.** (1+δ/2)r^{(j)} and (1+δ/4)r^{(j)} are consecutive radii; K^{(1)}...K^{(j-1)}ε_j ≤ C_4^{k_*}e^{-c_5ϱ_j/2} by lacunarity. Only K_1 depends on R.
- **Lemma 4.7.** b_{ξ_0} = ηa_{ξ_0}/Σa² has square-summable derivatives. C_7 does not depend on ε and R.

### 4.3 Section 5
- The scale 2^l for Y_i is s_{i+l} for Λ'. Lemma 5.2: α-α/4-α/2 = α/4.
- Lemma 5.3: dist(ξ,S) ≥ κ2^l-L ≥ (3/4)κ2^l ≥ κ_0 2^l, and |ξ| ≤ 3λ_i/(2c_Γ)+L < 2λ_i/c_Γ.
- Lemma 5.4: W_{i+1}^{1/2} = W_i^{1/2}e^{c_\*η²}, e^{c_\*η²} = 1+c_\*η̃². The gain -c_8‖1_U g‖² pays for Cc_\*C_7K_1²‖1_U g‖². The errors are c_\*(C_7ε²+L^{-2}), so they carry the same factor c_\* as the reward. Total exponent -c_\*αn̄/2+c_\*αn̄/4.

### 4.4 Section 6
- Theorem 3 ⇒ Theorem 1: the stereographic factors and |γ'|^{±i/h} are unimodular; f → |γ'|(f∘γ) is an isometry of L²; ρ = (1+ρ_0)/2.
- Lemma 6.1: 2^{-j}T2^{-(n-j)} = 2^{-n}T ∈ [2,4). (a) kernel C_χh^{-2}(1+|y-y'|/h)^{-3}. (b) lattice sum with exponent 3 > 2. (c) identity; if (A,B') is not separated, then v_{A',B'} = 0 by (6.6).
- Prop. 6.2(i): Tb² ≤ 4; at most C_10+1 scales are lost; X_1 lies in the Ca-neighbourhood of the model set -ι_{y_0}(Λ), and t_min ≥ (π/4)2^{C_10}a. (ii): 1/(aM) ≤ πb, bounded overlap; t_min ≥ 2^{C_9}h^{ρ_0}, and this is where ρ_0 < 1 enters; only C(κ) scales are lost by Lemma 6.3. In both parts Z ⊂ B(0,3/(2c_Γ)), t_max ≤ 1, t_min·M ≥ K_0, and n/4 ≤ n̄ ≤ n/2. So β_1 = β_0/4 does not depend on ρ_0.

### 4.5 Section 7
- (E0): #𝓑 ≤ 2^{2w} against 2^{-w|l|}, |l| ≥ 1; Lemma 6.1(b) for l = 0. (E1): Sobolev on A.
- Lemma 7.2: a'·b^{-1}·a^{-2} = 1/(ab').
- (7.6), (7.7): from ∂_sϑ = Im(x''/x'-2x'/(x-y)).
- (E2): |K| ≤ C(hρ_1/|r-r'|)^{1/2} in both cases; (ab')^{-1}(hρ_1b')^{1/2} = (h/(ab')·ρ_1/a)^{1/2} ≤ (2^{-w}ρ_1/a)^{1/2}.
- (E3): the four alternatives are exhaustive. If S_1 = S_2, then ϑ is constant and x'y'/(x-y)² = ±1/(4ρ²) at antipodal points, so θ ≠ 0. In case (4) r and r' lie on the same side of r_0, |ψ''| ≥ T|v-u|((c/2)(u+v)-C|z|), and the integral is ≤ 4+C log(2/h).

### 4.6 Section 8
- Lemma 8.1: (a) κ ≤ κ_1 2^{-N_κ}. (b) maximality of e_x(S_{k-1}). (c) 3κ_1 ≤ κ_* and 3C_1κ_1 ≤ 1/2.
- Lemma 8.2: type 0: (b_1-j_0)+Σ(b_k-e_{k-1})+(j_1-e_K) ≤ αn+K-1; intervals: 1+K+2(K-1)+1 = 3K.
- Lemma 8.3: three increasing sequences in {0,...,n} and r_1. Lemma 8.4: N_Γ(5) circles, 2N_Γ(5)² crossing points. The constants do not depend on κ and α; this is essential and true.
- Lemma 8.5: (L) w ≥ (3/4)n-(3/64)n, ab' ≥ 2^{-19n/64}, exponent -13n/128.
- Lemma 8.6: v_{A,B} = 0 if B misses X_{p'}; every pair is counted once.
- Lemma 8.7: j_1-j_0 ≤ (1+4+32)(G+𝓛)+(4+8)(j_0+αn)+w_0. The delicate step is (γ): the right end of a bad window W_1 in [b_k,i] is an interior point of F_k, so the y-type changes there, hence l_1 > l ≥ 1 and |W_1| < 2|R'\_{l_1}| with disjoint R'_{l_1} ⊂ [i_1',i]. Correct.

### 4.7 Section 9
𝓛 ≤ 2αn+2n/N_κ+2, 2^{j_0} ≤ C2^{n/10400}, τ = -1/1300+1/5200+3/15600+1/10400 = -3/10400 < -1/5200.

### 4.8 Appendix
Bad intervals carry at most Σ4^{-k} = 1/3 of the mass. |E_1| ≥ γ/2 and 2jd < γ/2 allow N points with |x_i-x_j| ≥ |i-j|d. The Lagrange polynomial is ≤ (2/d)^{N-1}/(N-1)! times the maximum, N^{N-1}/(N-1)! ≤ e^N. The remainder is ≤ 2^{1-N}(1+2πλ) ≤ 1/2 for N = ⌈4πe(λ+1)⌉.

### 4.9 Order of the constants (no circle)
Γ → R_0, c_Γ → N_Γ(·), c_0, ν_0 → L_2, L_1, c_1 → C_2, γ_0; κ_\*, C_1 → C_11, C_12, C_10, c_9, q_0, C_13, κ_1, C_9 → κ → α → [κ_0, r_\* → c_3, C_3, c_4, D_\*, N_\*, q → μ → δ → C_4, C_5, c_5, c_6 → k_\*, C_6, c_7 → C_7 → ε → l_0, L → l_1, R → K_0, K_1 → c_\* → β_0] → β_1 → ρ_0 → β → h_0. D_\*, N_\*, q do not depend on μ; C_7 does not depend on ε, R; C_13 does not depend on κ, α; β_1 does not depend on ρ_0. Each of these facts is used, and each is true.

## 5. Second derivations

### 5.1 Lemma 8.7 by covering
Let U be the set of all steps in windows of kind (0) and in windows counted in G, so |U| = G+𝓛. Let U_+ be the union of U and of the steps in [0,j_0+αn] and [n-j_0-αn,n]; so |U_+| ≤ G+𝓛+2(j_0+αn).

*Claim. Every bad window W = [i,i'] other than W_0 lies in an interval I_W ⊂ [0,n] with |I_W ∩ U_+| ≥ |I_W|/9.*

By the reflection j → n-j we may assume r_k ≥ q_0. Let I_W = [r_k,i']. By (8.8) |I_W| < 3(i-r_k). The steps in [r_k,b_k] belong to U_+: for k ≥ 2 by Lemma 8.2(b), for k = 1 since b_1 ≤ j_0+αn. The interval [b_k,i] is a union of windows of x-type F_k. If W_1 = [i_1,i_1'] is a bad one with y-type F'\_{l_1}, then i_1' is an interior point of F_k, so F'\_{l_1} ends there, i_1' = n-b̂_{l_1}, and l_1 > l because F'\_l lies to the right. So l_1 ≥ 2, r̂_{l_1} ≥ q_0, and (8.8) gives |W_1| < 2|R'\_{l_1}| with R'\_{l_1} ⊂ [i_1',i] ∩ U. These intervals R' are disjoint for different W_1. So i-b_k ≤ 3|U ∩ [b_k,i]|, and i-r_k ≤ 3|U_+ ∩ [r_k,i]|. This proves the claim.

Choose finitely many of the I_W with the same union such that no point is in more than two of them. Then all bad windows other than W_0 have total length ≤ 9·2·|U_+|, and

j_1-j_0 ≤ 19(G+𝓛)+36(j_0+αn)+w_0.

If w_0 < (3/4)(j_1-j_0), then G ≥ (j_1-j_0)/76-𝓛-2(j_0+αn), and Σg ≥ G/8 ≥ n/650-(𝓛+αn+j_0). If w_0 ≥ (3/4)(j_1-j_0), use (L). This is Lemma 8.7 with n/650; the classes (α)-(γ') are not needed.

### 5.2 The operators on pairs of circles, (7.12) and (7.10)
I found the following before I read the report AUDIT-2, whose Section 5 contains the same idea. New here is the treatment of z ≠ 0.

*Invariance.* For a Möbius map g we have |gx-gy| = |g'(x)|^{1/2}|g'(y)|^{1/2}|x-y|. So |x-y|^{iT} and |gx-gy|^{iT} differ by unimodular functions of x and of y.

*Circles that cross.* Let S_1 and S_2 cross in two points. For small z the circles S_1^z and S_2 cross in two points P_z, Q_z under an angle ω_z with |cos ω_z| ≤ 1-c. Send P_z to 0, Q_z to ∞ and S_1^z to the real line, by maps that are bounded uniformly in z. Then x = ±e^u, y = ±e^{iω_z}e^v, |dx| ≈ e^{-|u|}du, |dy| ≈ e^{-|v|}dv, and the phase is (u+v)/2+F(u-v) with F(t) = ½log(2cosh t-2γ), γ = ±cos ω_z. As x and y are separated, they are not both near P_z and not both near Q_z. Cut u and v at ±C. On each remaining product piece the density e^{-(|u|+|v|)/2} is e^{-|u-v|/2} times a bounded function of u and a bounded function of v (on |u|, |v| ≤ C one can omit the factor e^{-|u-v|/2}). Hence

‖T_z‖ ≤ C sup_ξ |∫_J e^{-|t|/2}e^{i(TF(t)-ξt)}dt|, F''(t) = (1-γcosh t)/(2(cosh t-γ)²), J an interval.

On k ≤ |t| ≤ k+1, at distance ≥ 1 from the zeros ±t_γ of F'', we have |F''| ≥ ce^{-2k}. Van der Corput gives min(e^{-k/2}, CT^{-1/2}e^{k/2}), with sum ≤ CT^{-1/4}. Near ±t_γ we have |F''| ≥ ce^{-2t_γ}||t|-t_γ|, which gives Ce^{-t_γ/2}min(1,(Te^{-2t_γ})^{-1/3}) ≤ CT^{-1/4}, for every t_γ. So ‖T_z‖ ≤ CT^{-1/4}, uniformly in the angle and in z.

*Disjoint circles* become concentric, F(t) = ½log(1+R²-2R cos t), and F'' has only simple zeros: O(T^{-1/3}). *Equal circles:* S_1^z and S_2 are concentric with R = 1+O(z), and F'' ≤ -c for |t| ≥ c: O(T^{-1/2}). Tangent circles do not occur, by Proposition 3.1.

So ‖T_z‖² ≤ Ch^{1/2} for all small z (there are only finitely many pairs S_1, S_2, so the constants are uniform). This is (7.12) without the logarithm and without |z| ≤ h^{1/2}.

*(7.10).* Let x = z_1+ρe^{iσ} and ζ = 1/(y-z_1). Then log|x-y| = log|y-z_1|+Re log(1-ρζe^{iσ}). For two points y, y' the phase difference is -Tρ|ζ-ζ'|(cos(σ+α)+O(ρ)) in C². So |ψ'|+|ψ''| ≥ cTρ|ζ-ζ'|, |ζ-ζ'| ≥ c|y-y'|, and |K| ≤ Cρ(Tρ|y-y'|)^{-1/2} = C(hρ/|y-y'|)^{1/2}, without a distinction of cases.

### 5.3 Lemma 3.6 is Proposition 3.1 in quantitative form
*Step 1: H/ϱ small.* Claim: with C_2 = 24 there is A ≥ 1 such that the lemma holds for H ≤ ϱ/A, with some positive constants in place of c_1/2 and γ_0. Suppose not. Then there are ε_i → 0, model sets Λ_i', scales with H_i/ϱ_i → 0 and segments I_i of length ℓ_i = 24(H_iϱ_i)^{1/2} on which the points with distance ≥ ε_iH_i from Λ_i^* have measure < ε_i²ℓ_i. A point with distance ≥ 2ε_iH_i produces an interval of length ≥ ε_iH_i of such points. So there are K_i → ∞ such that, outside of a set of relative measure → 0, every ξ in I_i has the property

(P) all points of I_i with distance ≤ K_iH_i from ξ are within 2ε_iH_i of Λ_i^*.

Rescale by H_i about a point ξ with (P). The limit of I_i is a line in σΛ. So near ξ the segment I_i follows a circle S_ξ of Λ_i', with radius r_ξ, r_ξ/H_i → ∞, at distance o(H_i). As Λ_i^* keeps the distance H_i from all circles of radius ≥ ϱ_i, we get r_ξ < ϱ_i. By (3.12) the component J and the set Q = {H_i ≤ g_{S_ξ} ≤ 8H_i} span an interval of length ≤ 6(r_ξH_i)^{1/2} ≤ ℓ_i/4, and Q is at least a third of it. By Vitali's lemma a fixed proportion of I_i consists of points ξ' with H_i ≤ g_{S_ξ}(ξ') ≤ 8H_i for some ξ, so one of these ξ' also has (P). The slope of S_ξ against I_i at ξ' tends to 0, as in the proof of the claim in Step 3 of the paper. Rescale by H_i about ξ'. The limits of I_i and of S_ξ are two different parallel lines, and both are contained in σ'Λ. These are two tangent circles, which contradicts Proposition 3.1.

*Step 2: H ≥ ϱ/A.* Use Lemma 3.4 with L_2 = A. A segment of length L_1H contains a point with distance ≥ c_1H from Λ', or it follows a circle of radius ≥ AH ≥ ϱ, and then its middle part is good. So it is enough that I contains such segments, that is, C_2 ≥ max(24, L_1). For larger C_2 Step 1 is applied to parts of I.

## 6. Quoted theorems and statements about the literature

I opened the source for each item.

| Item | Source | Result |
|---|---|---|
| Definition 1.1, Theorem 3, (1.2), remark after Definition 1.1 | arXiv:1504.06589v3 | quoted correctly; Γ ⊂ PSO(1,n), every n, no condition on δ; ρ ∈ (0,1) may be any number |
| Kovrijkine, Theorem 1 | arXiv:math/0012186v1 | correct, all p ∈ [1,∞] |
| Tao, Theorem A.1, Proposition A.7, quotation | arXiv:2403.19550v2 | correct, word by word |
| Tao's thesis, Corollary 4.7.7 | eScholarship 4jc1271q | correct |
| Badalucco-Franchi, Lemmas 2.1, 2.4, Remark 2.6, Section 3, Appendix A | arXiv:2612.35433v1 | correct; the credit for the method is fair |
| Cohen, Theorem 1.1; Kim-Miller, Proposition 4.14 | arXiv:2305.05022v2; 2503.01528v2 | correct |
| Backus-Leng-Tao, Theorem 1.6 | arXiv:2302.11708v3 | correct |
| Jin-Zhang-Zhang, Theorem 1.3, Remark 1.4 | arXiv:2601.19663v1 | correct |
| Lee-Oh, Theorem 1.7, Remark 1.5 | arXiv:2511.09377v3 | correct; see F2 |
| McMullen-Mohammadi-Oh, p. 20, Section 4 | arXiv:1802.03853v2 | p. 20 correct; Section 4: see F5 |
| Bourgain-Dyatlov, Section 1.1 (quotation); Zworski, Conjecture 3 | arXiv:1612.09040v2; 1609.03550 | correct |
| Peng-Tang-Zheng; Peng-Wu, Theorem 1.1 and quotation; Wu-Peng | hexagon:2612.08029v1; Zenodo 25736469, 25676373 | correct |
| Cunningham; Vacossin | arXiv:2609.28853v1; 2201.08259 | first correct; second: F3 |
| [UFP], Theorem 1, Corollary 1, Sections 1.6, 1.7 | in the repository | described correctly; see F4 |

Version dates agree with arXiv. The volume and page numbers of the journal articles agree with Crossref. A search on arXiv on 30 December 2026 gave no other result for this class of manifolds.

Is a sentence stronger than the theorem behind it? Only F3, and in a harmless way F8. The abstract, Theorem 1 and Theorem 2 say exactly what is proved. Section 1.5 states the limits correctly (dimension three, constant curvature, no cusps, no value for β).

## 7. Attempts to break the statements
- *Λ a circle:* one window W_0, equal circles, exponent 1/2 for the circle pair. *Λ a Cantor set in a circle:* no circles in Λ, all scales are non-circular. *Trivial and cyclic groups:* F6 and the area bound.
- *Two circles of Λ at a right angle:* the worst pair; the gain h^{1/4} is attained, so (E3) is sharp up to the logarithm. Nearly right angles: Section 5.2 shows that nothing is lost.
- *A circle of radius just below ϱ through ξ_0:* allowed in Lemma 4.5, not removed, and handled by Step 3 of Lemma 3.6. *H = ϱ, Λ^\* empty, F_k of length 0, windows of length 1, two double types at once:* all covered.
- *Does κ or α enter a block constant?* No: in Section 8 the points are κ_1-close to the circles that they follow, and κ_1 depends only on Γ.
- *Does Proposition 5.1 contradict the threshold a+b > 1 of Peng-Tang-Zheng?* No: here X is porous at all scales (a = 1).
- I found no counterexample to any statement.

## 8. Numerical checks (evidence only; scripts in the folder `checks`, names that begin with `paper-3-manifolds-`)

| Script | Result |
|---|---|
| test_basic | (3.1)-(3.3), (3.12), slope bound, (4.4), (4.5), bounds for F_S, constants of Sections 8, 9 and of the appendix: no violation |
| test_misc | (3.5) by computer algebra; (3.8) is an isometry; Lemma 3.5 on random pairs of circles: the distance of q and w is at most 0.33·C_1κ |
| test_constants45 | the chain of constants of Lemma 4.5 for 400 random sets: consistent |
| test_phase | (7.6), (7.7) and the formula for the mixed derivative of θ: errors < 10^{-30} |
| test_norms, test_norms2 | equal circles: local exponent 0.500; crossing at a right angle: T^{1/4}·norm grows more and more slowly up to T = 2.6·10^5, local exponent 0.226 |
| test_conv, test_conv2 | normal forms of Section 5.2: T^{1/4}·sup ≤ 3.35 for all angles tested, 2.33 at a right angle; T^{1/3} and T^{1/2} in the other cases |
| test_E2 | ‖T‖²/(hρb')^{1/2} between 0.7 and 14.9 for all radii, lengths and h tested |
| test_density, test_cover | 240000 random pairs of admissible patterns: Lemma 8.7, its intermediate inequality and the claim of Section 5.1 always true; worst ratio bad/(G+𝓛+j_0+αn) 2.3 |

## 9. Comparison with the earlier material
The paper is the note with more detail. All findings of the two earlier reports are carried out correctly in the paper: the hypotheses of Proposition 5.1 are checked, c_0 < 1, ϱ_*(ε) ≥ C_5, X_1 is a Borel set, separated pairs, the set W with c_Γ/4 in (E3), κ_1 ≤ 1 and the existence of b_1, C_9 ≥ q_0, the citation of Lee and Oh. I found no place where the longer text introduces an error.

## 10. What I did not check
- The proof of Theorem 3 of Dyatlov and Zahl (I read the statement, the set-up and the reduction in their Section 4.4).
- The proofs in [UFP], in the preprints of Peng and Wu and in the second proof of Theorem 2 in the repository. The paper does not use them.
- McMullen-Mohammadi-Oh, Invent. Math. 2017: not openly available to me.
