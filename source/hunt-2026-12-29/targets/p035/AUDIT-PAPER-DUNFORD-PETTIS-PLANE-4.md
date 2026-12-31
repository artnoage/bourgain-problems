*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026, that had no part in writing the paper or the notes from which it is composed; the same agent had written `AUDIT-PLANE-UNIFORM-MODULI-2.md` and `AUDIT-DUNFORD-PETTIS-PLANE-1.md` before. No human has checked the paper or this report. The object is the paper `papers/p035-dunford-pettis-lipschitz-functions-plane.tex` in the version before the corrections (80 pages, sha256 of the .tex `fbd054f5b5cee64ff3150e340f5db1113bb71ee4d309db4d84dee1c25b77b60f`); line numbers refer to that version. F1 to F6, F8 to F11 and F13 are carried out in the published version (F11: the numbers of the earlier readers were compared with their reports); F5 also in `NOTE-DUNFORD-PETTIS-PLANE.md`, F6 in `NOTE-PLANE-UNIFORM-MODULI.md`, F8 and F9 in `NOTE-DUNFORD-PETTIS-PLANE-3.md`. F7 and F12 need no change. The programs are in `checks/paper-dunford-pettis-plane-4/`. sha256 of the original report: `fdcd3095b1db6bd897f4f9a523048d32549b4ce2cdbdcc405db35d8a18635a9a`.*

# Audit 4 of the paper "The Dunford–Pettis property of the space of Lipschitz functions on the plane"

31 December 2026.

**Object.** The paper in the version before the corrections: the .tex, 2610 lines, sha256 `fbd054f5b5cee64ff3150e340f5db1113bb71ee4d309db4d84dee1c25b77b60f` (checked), and its PDF, 80 pages, sha256 `7a94c89e90781399d400e73c19a6d66562c7bd7e7ec79a29c8711d112a3c2938`. "l. 455" is a line of this .tex.

**What I read.** Line by line, seven times: Appendices R and P, Sections 0 and 8, and all places of the main text where a statement of an appendix is used. For this I had to read Sections 1 to 7 completely (also seven times) and Section S completely (four times). Appendix G: only the quotations of Proposition G and of Lemma G1 were compared with their statements; I audited the text [G] earlier. Appendices V and B were not read in this audit.

**Independence.** I am an AI agent. R, P and the main text were new to me. Earlier I audited the text [G] and Sections 0, 8–12 and 20–22 of the text [V]. I opened the earlier reports on R, P and the main text only after my own opinion was written down.

---

## 1. Verdict

**The paper as a whole: VALID WITH MINOR FIXES**, as far as my part goes. This is conditional on Appendices V and B, which another auditor reads, and on Appendix G, which I audited as a separate text before.

- I found **no gap** and **no mathematical error in any statement that is used**.
- Two sentences are wrong and should be corrected: F1 (a statement on the earlier audits in 8.4) and F2 (the constant in formula (2.6) of [P], which is not used). Neither touches the proof.
- The other findings are clarifications, credits and options.

This is a check by one more AI agent. It is not a second proof of Theorem Q.

| Statement | Verdict |
|---|---|
| Theorem Q; Corollary Q (a), (b), (c), (d) | VALID, given Theorem Q′ |
| 0.1 (what is settled, what stays open) | VALID |
| Lemma 0.1; Lemma 0.2 (a), (b), (c); derivation of Q and Corollary Q from Q′ | VALID |
| Theorem Q′ | VALID, given Appendices G, V, B |
| 1.1 with (1.0); 1.2 with (1.1), (1.2); 1.3 with (1.3); Lemma 1.1; Proposition 1.2; order of parameters in 1.4 | VALID (l. 183 needs one clarification, F5) |
| Section S: Lemmas S0–S4, Theorem S with (S1)–(S5) (not my part, extra reading) | VALID, given Proposition G and Lemma G1 |
| Lemma 2.1 (quotation), (2.1), (2.2), Lemma 2.2, (2.3), Lemma 2.3, (2.4), (2.5) | VALID |
| Lemma 3.1 (quotation); functions D_j, σ_j, δ_j | VALID |
| (4.1)–(4.6), Lemma 4.1 (quotation), Lemma 4.2 | VALID |
| (5.1), Lemma 5.1, Proposition 5.2 with (5.2)–(5.4) | VALID |
| (6.1), (6.2), Lemma 6.1 with (6.4), (N1), (N2), (N3), (N1′), (N2′), (N3′); (6.5); Lemma 6.2 | VALID |
| Section 7: (P1), (P2), (P3), conclusion | VALID |
| 8.1 | VALID WITH MINOR FIXES (F4) |
| 8.2 | VALID |
| 8.3 | VALID WITH MINOR FIXES (credits F8, F9) |
| 8.4 | VALID WITH MINOR FIXES (F1) |
| Appendix R: Lemma 1, Lemma 2, Lemma 2′, (3.1), (3.2) | VALID |
| Appendix P: (2.1), Lemma 2.1, (2.2), (2.3) | VALID |
| Appendix P: Lemma 2.4, geometric part (this is what the main text uses) | VALID |
| Appendix P: Lemma 2.4 as displayed, with (2.6) | VALID WITH MINOR FIXES (F2) |
| Appendix P: Lemma 3.1, D_k, σ_k, (4.1), (4.2), Lemma 4.1 (i), (ii), (6.1), #E(ζ) ≤ m_0 | VALID |

---

## 2. Findings

The corrected texts are given here, except where I say that no change is proposed.

### Corrections

**F1. l. 846, Section 8.4. Wrong statement on provenance. Minor, but it must be corrected.**

The text says that before the six audits "five *other* agents" had audited [V], [BOX], [R] and [P]. Four of these five are also among the six. The public note itself says so (`NOTE-DUNFORD-PETTIS-PLANE-3.md`, l. 327).

*Text:* "Before that, five agents, four of whom are also among these six, had audited …".

When the audits of this paper are described in 8.4, the same kind of sentence is needed for its auditors. For me: earlier audits of [G] and of Sections 0, 8–12, 20–22 of [V].

**F2. l. 2532, formula (2.6) in Lemma 2.4 of [P], with l. 2488 and l. 2493. The constant is stated wrongly. Minor: the formula is not used.**

In Appendix P the letter C′ is "used as in 1.4 of the main text", so it depends on δ and the parameters 1 to 4 only. But the proof gives 6κh for *each* label of J_\* that is flat at the four points, and there are up to n of them. So the last term is n·600κR′/(θ_0ε′). It cannot be avoided: for f_1 = … = f_n = κ⟨·,e⟩ all labels are flat everywhere, b_0 = 0, and the left side is nκ|⟨x(p)−x(p′),e⟩|, which can be nκR′. In the original note C′ may depend on n; in the paper it may not. Lemma 2.3 of the main text is not affected, because there "flat" refers to the sum over all labels but one.

*Text:* add at the end of the third item of "Relation to the main text": "(The constant C′ in (2.6) depends on n, too. This formula is not used.)"

### Clarifications

**F3. l. 2455, Lemma 1(iv) of [R].** The .tex says "at most 4ρ". The statement is true, and 4ρ is all that Proposition 1.2 needs. The proof gives better numbers (one arc: at most ρ; four arcs: at most 2ρ). Optional.

*Text:* "the arcs of a chain have the same length ρ; two points of a chain have a distance at most ρ if it consists of one arc, and at most 2ρ if it consists of four arcs, so in any case at most 4ρ." With this ending the quotation on l. 217 stays exact.

**F4. l. 2438, 2501, 805. Origin of the second grid 𝒢_1.** The grid is constructed inside the proof of Lemma 2′ of [R]. The statement of Lemma 2′ is used nowhere, and table 8.1 does not name this source.

*Text* in the introduction of Appendix R: "Of Lemma 2′ only the second grid 𝒢_1, which is constructed in its proof, is used elsewhere, namely in [P], 2.1."

**F5. l. 183, used on l. 497 and l. 2515. The cycles must be fixed before h_0.** The bound V_0 + C/h_0 for the number of vertices needs a V_0 that does not depend on h_0. This is true, because the decomposition into cycles comes before the cutting, but it is not said.

*Text:* "(for every J we fix one such decomposition; it does not depend on h_0)".

**F6. l. 2564, [P], 4.1. Half-open squares.** Only 4.1 of the main text says that the squares are half-open and that there is a largest scale. With half-open squares every point lies in exactly one square, and points on a boundary are covered by (4.2).

*Text:* "For a dyadic grid 𝒟 of half-open squares (as in 4.1 of the main text) …".

**F7. l. 2572, [P], 4.1.** "ℙ^l = ℙ(·|l∈J) ≤ (N/n)ℙ" and the sentence on the centres y_Q are left over from [P] and are not used. Harmless; no change proposed.

### Credits

**F8. l. 818, Section 8.3. The passage from a local property to all duals is older.** J. Bourgain, *On the Dunford–Pettis property*, Proc. Amer. Math. Soc. 81 (1981), 265–272, Theorem 5, does it with ultraproducts: one of its conclusions is that all duals of X are D-P spaces. The "betting" note, which 8.3 names as the source, says itself that this step is not new. *Text* after "nothing else from it is used here.": "(To pass from a local property to all duals is an older idea: J. Bourgain, *On the Dunford–Pettis property*, Proc. Amer. Math. Soc. 81 (1981), 265–272, Theorem 5, does it with ultraproducts.)", with an entry in the list of papers.

**F9. l. 818. Part of Corollary Q follows from Theorem Q by a known theorem.** P. L. Kaufmann, *Products of Lipschitz-free spaces and applications*, arXiv:1403.6605v2 (12 November 2014): Corollary 3.5 (the free space over a subset of ℝⁿ with interior points is isomorphic to the one over ℝⁿ) and Theorem 3.7 (the same for every compact metric space that is locally bi-Lipschitz embeddable into ℝⁿ and contains a bi-Lipschitz copy of the unit ball of ℝⁿ, "in particular" for compact n-dimensional Riemannian manifolds with the geodesic metric). Surfaces with boundary are covered. So W^{1,∞}(M) in (b), and Lip_0(N) in (a) for N with interior points, are isomorphic to Lip_0(ℝ²). The proofs in Section 0 are correct, short and cover all cases, so I would keep them and add the credit. *Text* after the sentence on Bourgain and Mitjagin: "The statement on W^{1,∞}(M) in (b) also follows from Theorem Q, by a theorem of P. L. Kaufmann, *Products of Lipschitz-free spaces and applications*, arXiv:1403.6605v2 (12 November 2014), Theorem 3.7: if a compact metric space is locally bi-Lipschitz embeddable into ℝⁿ and contains a bi-Lipschitz copy of the unit ball of ℝⁿ, for example a compact Riemannian manifold of dimension n with its geodesic metric, then the Lipschitz-free space over it is isomorphic to the one over ℝⁿ.", with an entry in the list of papers.

Remark for the author, not for the paper: the proof of Theorem 3.7 in v2 quotes a theorem of Lang and Plaut (his Theorem 3.6) in the form "M embeds bi-Lipschitzly into the same ℝⁿ". This is false for a sphere (Borsuk–Ulam). The result is right all the same: with the operators a_j, b_j of Section 0, which are weak*-continuous, F(M) is complemented in a finite sum of copies of F(ℝ²), and one concludes as he does, with Pełczyński's decomposition method. This remark is not new: the credit, the remark and the repair are already in the public supplement `NOTE-DUNFORD-PETTIS-FURTHER-SPACES.md`, Section 5, Remark 2. For spheres see also the survey of R. J. Aliaga, arXiv:2612.39652v1 (23 December 2026), p. 18.

### Options

**F10. l. 70.** "Apart from … small corrections and additions, … every sentence and every formula is that of the six texts." My own comparison finds about 25 places of the main text where the wording differs from the current public note, always with the same mathematics. "Small corrections" covers this; "small corrections and changes of wording" would be exact.

**F11. l. 848.** The numbers of the earlier readers of [V], [BOX] and [P] cannot be verified from the public files. For the main text, [G] and [R] they agree with the public notes. The author has to know them.

**F12. l. 248 (table in 1.4).** The part 128/ε′ of the condition K_A ≥ 128/ε′ + C/β is more than I found to be needed (C/β is needed in Lemma 2.1; for the crossing of two strands K_A ≥ 8 is enough). Harmless.

**F13. l. 113 or l. 818. The public supplement.** `NOTE-DUNFORD-PETTIS-FURTHER-SPACES.md` was published on 31 December 2026, after this version of the paper was written. Given Theorem Q′ it has more spaces with the DPP, and it shows that the DPP of C^{(k)}(𝕋^d)** for one pair with k ≥ 1, d ≥ 3 would imply the case (1,2). It decides no further case, so the sentence "I know no reduction …" in 0.1 stays right. One could mention it.

*Possible text* in l. 113, after "I know no reduction of one of these cases to the case (1,2).": "(In the other direction: for all k ≥ 1, d ≥ 3 the space C^{(1)}(𝕋²) is isomorphic to a complemented subspace of C^{(k)}(𝕋^d), so every case with d ≥ 3 contains the case (1,2); see the note NOTE-DUNFORD-PETTIS-FURTHER-SPACES.md in the folder named in 8.4. This note also contains further spaces with the DPP.)"

---

## 3. Single points

### (a) Section 0
- **Definition, real and complex spaces.** Correct. The map φ ↦ Re φ is a real-linear isometry between the complex dual and the dual of the underlying real space, so weakly null sequences and duals correspond; the function spaces become X ⊕ X.
- **Lemma 0.1.** Correct. Mazur is applied to |⟨f_i,·⟩| in C(B_{X*}) and to |⟨·,y_{i_k}⟩| in C(Ω×B_{X**}). The order is right: first η, then the ℐ_k and π_k, then ε_0, then q and the c_k. The second step gives (0.3) for every set K at once.
- **Lemma 0.2.** Correct. (a) Local reflexivity is used first for X\*\*\* = (X\*)\*\*, then for X\*\*; the factor is (1+ε)^{-2} ≥ ½. (b) δ/(2Γ). (c) The pigeonhole gives, for every k, one j(k) on a set of probability ≥ 1/M; (0.3) for the sets {k∈K : j(k)=j} gives Mε_0.
- **The three spaces of Theorem Q.** The paper does not claim that they are isomorphic. It transfers the absence of systems: from Lip_0(ℝ²) to W^{1,∞}(M) by the a_j, b_j; to C^{(1)}(M) by smoothing (Lemma 0.2(b)); to the biduals by Lemma 0.2(a). Each step is correct.
- **All duals.** Claimed in Corollary Q(d) and proved: the duals of even order are free of systems; those of odd order have the DPP because the DPP of X* implies that of X.
- **(a), subsets N.** Whitney's operator is bounded; no doubling hypothesis is needed for N ⊂ ℝ². I re-derived the constants (|z_a−x| ≤ 3d(x), |𝖤f(x)−f(z)| ≤ 4|x−z|).
- **(b), surfaces with boundary.** The reflection g(x_1,−x_2) := 4g(x_1,x_2/2)−3g(x_1,x_2) fits together with its first derivatives: 4−3 = 1 and −(4/2−3) = 1. The functions a_jf vanish near 0 on a neighbourhood that does not depend on f, so m_0 does not depend on f. σ_mf → f in C^{(1)}(M) for f ∈ C^{(1)}(M).
- **(c), divergence-free fields.** (v_2−v̄_2, −(v_1−v̄_1)) is curl-free with mean 0, so it is a gradient on the torus. ℝ² ⊕ {∫f = 0} is complemented in X³. Correct.
- **What stays open.** Stated correctly: all d ≥ 3, all k ≥ 2 for d = 2, Lip_0(ℝ^d) for d ≥ 3, and the biduals of the ball and polydisc algebras.

### (b) Appendix R and the representation of functionals
- **Functionals that are not measures** are treated correctly in 1.1. Local reflexivity for the Lipschitz-free space replaces the finitely many y_i by elements of the free space with the same values on the finitely many f_i. Norm approximation then gives measures with finite support and mass 0, with δ/2 and 2ε_0. No weak* limit is needed.
- **Lemma 1.** Correct, also for degenerate polygons (an edge that is run through back and forth). A minimal pair exists by compactness; inside the arc the distance on the circle is |u−u′|, because ℓ ≤ L_j/2; L_{j+1} ≥ L_j/2 > 0; at most (8/7)L/h_0 steps; Σg_j ≤ (8/7)ε′L ≤ 2ε′L. The orientation is kept.
- **Lemma 1(iv).** See F3.
- **Lemma 2.** C(τ) = 4j2^jτ^{-2} with 2^{-j} ≤ τ/4. In the second part there is a stopping interval between two consecutive members of the sequence, because two numbers at distance ≥ c cannot both be closer than c/2 to a third one.
- **Lemma 2′.** Correct; 24τρ = R/100 for τ = ε′/960000 and ρ = 400R/ε′. The constant depends on ε′ and ϑ only.
- **(3.1), (3.2)** and the editor's proof: correct.

### (c) Appendix P
- **Lemma 2.1.** Correct. K_A before τ, then C_0, then β_1, then K_0 = 2^{C_0+2}K_A/β_1, and h_0 ≤ 1/V_0 at the very end. See the second derivation (A).
- **(2.3).** The total error is 3θ_0ε′/100 against |m| ≥ ε′, so the angle is at most θ_0/20.
- **Lemma 2.4.** The end points of γ_{q′} lie at a distance > θ_0L/10 − θ_0L/20 from the line of q, on different sides, because L sin α − R′ ≥ (1/π − 1/50)θ_0L. So the curves cross in the parallelogram.
- **Lemma 3.1.** Correct for *arbitrary* sets B_k ⊂ F_k and for every set 𝒫 of strand points. So the omission of X_× and the later choice of B_j are allowed.
- **(4.1).** The parent of P contains a point with σ < 2ℓ(P), so σ ≤ (2+2√2/20)ℓ(P) < 3ℓ(P) on P. For squares of the largest scale it is trivial.
- **(4.2), "≤ 8u".** For given x we have σ(x)/3 ≤ ℓ(P) ≤ σ(x), hence at most two scales, because 3 < 4. For each scale the probability is at most 4u. Correct. A grid with these properties exists: a uniform shift modulo the largest scale. Points on a boundary have distance 0 and belong to the event, so nothing is lost.
- **Lemma 4.1.** Correct; the bound is an absolute constant times C_0. See the second derivation (B).
- **(6.1) and m_0.** Correct; m_0 ≤ C_0(log_2(4K_0/ε_2)+2)+C_0.

### (d) Lemma 6.1 and its conditions
With (4.2) and the lower bounds for the sides I get:

| Condition | Lower bound for the side | Probability of failure |
|---|---|---|
| (N1) dist(x_0,∂Q_j) ≥ 3ρ | K_7ρ/60 | ≤ 1440/K_7 |
| (N2) dist(x_0,∂P_0) ≥ 3ρ | K_8ρ/3 | ≤ 72/K_8 |
| (N3) PF(x_0,4ρ) | – | negligible |
| (N1′) dist(x_0,∂Q_{j−1}) ≥ 10K_7ρ | ρ/(600K_0ε) | ≤ 48000 K_7K_0ε |
| (N2′) dist(x_0,∂P_0) ≥ 10K_7ρ | K_8ρ/3 | ≤ 240 K_7/K_8 |
| (N3′) event 𝒩 of (S5), radius ρ_1 = 10K_7ρ, θ_3 = 1/(10K_7) | ρ_1 ≤ ℓ(P_0) | negligible |

This is (6.2). The hypotheses of (S5) hold: ℓ(P_0) ≥ K_8ρ/3 ≥ 33K_7ρ ≥ ρ_1; E does not depend on J for fixed ω and has at most 15 elements (disjoint squares with sides ≥ ρ that meet a disc of radius ρ). (6.4) needs ε ≤ 1/(80K_0) and ε ≤ 1/(100K_0K_7); both are in the table of 1.4. The largest total is (90Â+2)ρ ≤ A_3ρ; Case (α) gives (3Â+3+4κ)ρ. The number 90 is 1.5·60: D(o) ≤ 1.5·d_j(y_Q) and d_j(y_Q) ≤ 60ℓ(Q) < 60ρ.

### (e) Literature
All quotations are right; no sentence on what is known or new is too strong. Details in Section 8. Two credits should be added (F8, F9); a third addition is optional (F13).

### (f) Form
- Abstract and 8.4 say that the proofs were generated using Grok Bot using Grok Build; the abstract says that they are unrefereed and have not been checked by a human; 8.4 says that there is no independent second proof.
- The two paths in 8.3 and 8.4 are paths of the public repository; the files exist there.
- Abstract, "About this paper" and Section 0 claim nothing that is not proved.
- In 8.4 there is a free place for the audits of the paper.

---

## 4. Uses of the appendices in the main text

I compared every quotation with the statement, and checked every hypothesis at the place of use.

| Place | Quoted | Hypotheses at this place | Result |
|---|---|---|---|
| S.0 | [G], Proposition G, s = 1, f_\* = 0 | f^x = x in rotated coordinates; index sets ℐ_k ∪ {0}, all probabilities positive; (G.1) with η_k; Ση_k^{1/2} ≤ 1 (1.4, item 7); (𝒲_P, m) finite, m_w = Λ(A) > 0; strands 2θ_0-Lipschitz, so c_1 = 1; L = 10ℓ; box and strands depend on ω and the system, not on the random J | (W0)–(W3) quoted exactly. "μ-almost every w" becomes "every w", because 𝒲_P is finite |
| (n4) in S.5 | [G], Lemma G1 | disc of radius 100ρ in the square of side 200ρ; labels k′ ≠ k under the condition i_k = i | exact |
| (2.5) | [G], Lemma G1 | disc of radius ρ; PF fails with k_0 = k, an event that does not depend on i_k | exact |
| 1.2 | [R], Lemma 1 (i)–(iii), Section 3 | ε′ ≤ 1/8, h_0 > 0; every cycle is a closed polygon; total weighted length ≤ 1+2ε_0 ≤ 3/2 | (1.1), (1.2) follow; 3/2+3ε′ ≤ 2 |
| Proposition 1.2 | [R], Lemma 1(iv) | (P1) is assumed for distances ≤ 4 min(\|ζ\|,\|ζ′\|), and \|ζ\| ≥ r*(z) ≥ ρ | exact |
| Lemma 2.1 | [P], Lemma 2.1 | same arcs, same Λ, (1.3) | exact |
| (2.2) | [P], (2.3) | K_A, τ, β_5 as in the table of 1.4 | exact |
| Lemma 2.3 | proof of [P], Lemma 2.4, geometric part | same h = 100R′/(θ_0ε′); angles ≥ θ_0/2; four points of 𝒫 | exact; labels are treated anew, correctly |
| Lemma 3.1 | [P], Lemma 3.1 | arbitrary B_j ⊂ F_j | exact |
| 4.1 | [P], 4.1 with (4.1), (4.2) | σ_j and δ_j/20 are bounded, with Lipschitz constants ≤ 1/(100K_2) and ≤ 1/20 | exact |
| Lemma 4.1 | [P], Lemma 4.1(i) | σ_j ≤ c_σs_j; Lipschitz constant ≤ 1/(100K_2); (4.1); no classes needed | exact |
| 6.1 | [P], 6.1 | Lemma 2.1 | exact |

The use of Theorem S in Sections 4 to 7 is also right. In a law square the angles are < θ_0; |Y_w−y_P| ≤ 0.9ℓ; pieces are affine over I_P by (4.3); p^♯ is never in the exceptional set 𝒜_\*, because X_× is removed. In (G6) and (N3′) the finite set E does not depend on J.

Table 8.1 is complete except for the origin of 𝒢_1 (F4). There is no circle: Appendix P uses only definitions of the main text, and B_j depends on F_j and earlier levels only.

---

## 5. On what the constants depend

No constant is used before it is chosen.

| Statement | Constants |
|---|---|
| Theorem Q′ | η and ε_0 depend on δ only; not on q, c_k, π_k or the system |
| Lemma 0.2 | (a) 2; (b) 2Γ; (c) MΓ², M |
| Lemma 1.1 | 1/ϰ |
| Proposition 1.2 | δ and A_0 |
| [R], Lemma 1 | absolute |
| [R], Lemma 2 | C(τ); 4c^{-2} |
| [R], Lemma 2′ | C(ε′,ϑ) = log_2(1600/(ϑε′)) + 1 + 96C(τ)/ϑ, τ = ε′/960000 |
| [P], Lemma 2.1 | C_0(K_A,τ,β,θ_0,ε′); K_0 = 2^{C_0+2}K_A/β_1; h_0 depends on the system, through V_0 |
| [P], (2.6) | C′(θ_0,ε′)·n, see F2. In Lemma 2.3 of the main text: C′ = 600/(θ_0ε′) |
| [P], (4.2) | absolute (8) |
| [P], Lemma 4.1 | absolute constant times C_0 |
| [P], 6.1 | m_0(C_0,K_0,ε_2) |
| Theorem S | C_\* absolute; Â = C_\*(Ā+1), Ā from Proposition G with s = 1 |
| Lemma 4.2 | C·C_0/ε′ and 1/(ν_3ν_4) |
| Lemma 5.1 | 32θ, an absolute C, and a negligible term; independent of q |
| Proposition 5.2 | A_2 = 12Â+31, absolute |
| Lemma 6.1 | A_3 = 90Â+3, absolute; θ_1(K_0,K_7,K_8,ε) |
| Lemma 6.2 | A_0 = A_2+12A_3+2, absolute |

"Negligible" quantities are used correctly: for given ν_4 one makes ν_2 small, then ν_3, then η̄. Only finitely many occur, and their number does not depend on q.

---

## 6. Second derivations

### (A) [P], Lemma 2.1: a bound for the number of phases, with [R], Lemma 2 as a black box

Let c_0 = θ_0ε′/100. Fix A and s, and let i = 1,…,n(s) number the phases of s that end with a straight interval S_i with |m_{S_i} − m_{I_i^top}| > c_0. Then I_1^top ⊋ S_1 ⊇ I_2^top ⊋ S_2 ⊇ ….

Put J_0 = I_1^top. By the triangle inequality at least one K ∈ {I_i^top, S_i} satisfies |m_K − m_{J_{i−1}}| > c_0/2; let J_i be this K. We have K ⊆ I_i^top ⊆ J_{i−1}, and K ≠ J_{i−1} because the means differ. So J_0 ⊋ J_1 ⊋ … ⊋ J_{n(s)} ∋ s, and consecutive means differ by more than c_0/2. The second part of [R], Lemma 2 with c = c_0/2 gives ∫n(s)ds ≤ 16c_0^{-2}|A|.

Every other phase (1) ends with an interval that is not straight, and different phases have different such intervals, or (2) goes down to the scale h_1 (one phase), or (3) is the last phase. The number of the intervals that are not straight is controlled by the first part of [R], Lemma 2, applied to [0,|A|] and to the at most two intervals of 𝒢_1 of length |A| that meet it, plus at most log_2(6K_A/(cβ))+1 long intervals, if s has a distance ≥ cβ|A| from the ends of A; the other s have measure ≤ 4cβ. With ΣΛ(A)|A| ≤ 2 and Chebyshev's inequality we get C_0 = C_0(K_A,τ,β,θ_0,ε′).

For the last phases one loses the measure 2K_Aβ_1h_0(V_0+C/h_0) = 2K_Aβ_1(h_0V_0+C) near vertices and 4/K_A near the ends of pieces. So one chooses K_A, then β_1, then h_0 ≤ 1/V_0. This needs that V_0 does not depend on h_0 (F5). ∎

### (B) [P], Lemma 4.1(i): Σ_kΣ_P m(𝒲_P)ℓ(P) ≤ 800C_0

For P ∈ 𝒫_k and w ∈ 𝒲_P take an active p = (A,s,·) with w = (A,I(p)), and the dyadic I′ ∋ s with 2ℓ(P) ≤ |I′| < 4ℓ(P). By (2.2)

m_wℓ(P) = Λ(A)ℓ(P) ≤ Λ(A)·|{s′ ∈ I′ : (A,s′) ∈ 𝒯_1}|.

So it is enough that every (A,s′) ∈ 𝒯_1 lies in at most 400C_0 of these intervals; then ΣΛ(A)|A| ≤ 2 gives the claim.

Fix (A,s′) and x′ = A(s′). I′ is an interval of the phase of p, or p is in a last phase. Hence s′ has a phase with the same T, and there are at most C_0 possibilities. Fix T and put a = 2T/K_2. As ℓ(P) ≤ c_σs_k(x(p)) ≤ T/(2K_2), we have |x(p)−x′| < 4ℓ(P) ≤ a.

*Levels.* p ∈ F_k means s_k(x(p)) ≤ T/ε and s_i(x(p)) > T/ε for i < k. So s_k(x′) ≤ T/ε+a and s_i(x′) > T/ε−a for i < k. Let k* be the first i with s_i(x′) ≤ T/ε+a; so k ≥ k*. By Lemma 3.1(a) s_{k*+1}(x′) ≤ εs_{k*}(x′) ≤ T+εa. If k ≥ k*+2, then T/ε−a < T+εa, that is 1/ε < 1+2(1+ε)/K_2 ≤ 2+ε, which is false for K_2 ≥ 2, ε ≤ 1/50. So k ∈ {k*,k*+1}.

*Sizes.* |σ_k(x(p))−σ_k(x′)| ≤ 4ℓ(P)/(100K_2) ≤ ℓ(P)/50. By (4.1) 0.98ℓ(P) ≤ σ_k(x′) ≤ 3.02ℓ(P). As 3.02/0.98 < 4, at most two dyadic ℓ(P) are possible.

*Squares.* P contains a point at a distance < 4ℓ(P) from x′; at most 81 squares of the grid do.

*Strands.* For given P the interval I(p) is the unique dyadic interval with K_2ℓ ≤ |I(p)| < 2K_2ℓ that contains s′; for a last phase it is the piece that contains s′, because |s−s′| < 4ℓ(P) ≤ ℓ_b.

Together at most C_0·2·2·81 ≤ 400C_0. ∎ (K_2 = 100 is not needed, as the main text says.)

### (C) Main text, Lemma 6.1, with (S5) in all cases

By (6.4) only the levels j and j−1 occur, where j is the largest level. Unfold the recursion (4.6) for a good p with (6.3).
- Level j, δ_j(x_0) > K_7ρ or j = 1: V(p) = Ŵ(p)+v_1, v_1 = V(Q_j(x_0)) by (N1) (v_1 = 0 for j = 1). Put u = p.
- Level j−1: V(p) = Ŵ(p)+v_1, v_1 = V(Q_{j−1}(x_0)) by (N1′). Put u = p.
- Level j, δ_j(x_0) ≤ K_7ρ: Q = Q_j(x(p)) is attached, V(p) = Ŵ(p)+Ŵ(o)+v_1 with o = o(Q) and the same v_1 = V(Q_{j−1}(x_0)), because |x(o)−x_0| ≤ 5K_7ρ. Here |Ŵ(p)| ≤ ηℓ(P_j(x(p))) ≤ ηρ, because σ_j ≤ c_σd_j is small. Put u = o.

So up to ηρ and a common number, V(p) is one value Ŵ(u) of one level j′, at a point u within 5K_7ρ of x_0. If σ_{j′}(x_0) < K_8ρ, then (G5) gives |Ŵ(u)| ≤ 2K_8ηρ ≤ ρ. If σ_{j′}(x_0) ≥ K_8ρ, then all u lie in the one square P_0 = P_{j′}(x_0) by (N2) or (N2′), and (S5) gives one number v′ with
|Ŵ(u)−v′| ≤ Â max(D(u),ρ)+ρ.
The only u for which D(u) can be much larger than ρ are the o(Q) with ℓ(Q) ≥ ρ. The squares Q are disjoint and meet the disc B(x_0,ρ), so there are at most 15. They do not depend on J, so they can be put into the set E of (S5), and |Ŵ(u)−v′| ≤ ηρ_1 ≤ ρ for them. If ℓ(Q) < ρ, then D(o) ≤ 1.5d_j(y_Q) ≤ 1.5·60ρ = 90ρ. So |V(p)−v| ≤ (90Â+2)ρ in all cases. ∎

(The paper uses (S2) instead of (S5) in the first case; this gives the better number 3Â+4.)

---

## 7. Numerical tests

All tests passed. They are evidence, not proof.

| Program | Test | Result |
|---|---|---|
| t1_cut.py | [R], Lemma 1 on 60 random closed polygons | (i)–(iv) hold; distances ≤ ρ (one arc) and ≤ 2ρ (four arcs) |
| t2_grids_squares.py | grids 𝒢_0, 𝒢_1 for 20000 intervals in exact arithmetic; (4.1), (4.2) | no failure; σ/ℓ between 1.009 and 2.033; at most two sizes; max ℙ(dist ≤ uℓ)/u = 4.67 (claim: 8) |
| t3_levels.py | [P], Lemma 3.1 on 400 random families, up to 7 levels, random B_k | no failure |
| t4_crossing.py | crossing in [P], Lemma 2.4, 6000 pairs of curves | all pairs meet |
| t5_charging.py | [P], Lemma 4.1(i), K_2 = 2, ε = 1/50 | sum/C_0 between 0.25 and 0.60 |
| t6_phases.py | phases on 1026 points: (2.3), D ≤ T/2, (6.1), #E(ζ) | no failure |
| t7_diff_notes.py | comparison with the public notes, token by token | see Section 9 |

---

## 8. Literature (read on 31 December 2026)

- **Bourgain 1984**, Studia Math. 77. I read the article as machine-read text, which a web search returned under its DOI. I have not seen the scanned pages. The sentences of p. 245 (in 0.1) and p. 251 (in 8.3) and the reference to Mitjagin are verbatim. The article begins on p. 245, so the remark on the page numbers is right. That C^{(k)}(𝕋^d) and its dual have the DPP is stated there.
- **Bourgain 1981**, Proc. AMS 81: Theorem 5 read in the same way; see F8.
- **Mason**, arXiv:2609.28842v1: Theorem 1, Corollary 2 and Proposition 6 are quoted correctly. The author says that the core of the proof follows Bourgain. The duals Lip_0 are not discussed there.
- **Candido–Cúth–Doucha**, arXiv:1809.09957v2: Proposition 1.8 is quoted correctly.
- **Pham**, arXiv:2612.15855v1: Theorem 1.2(ii) gives the failure of the DPP for W^{k,1}(𝕋ⁿ), n ≥ 3, as said.
- **Nazarov**, lecture notes, p. 12: quoted correctly. The co-authors are named in Pham's reference [6].
- The note **A betting argument for the Dunford–Pettis property**: contains what 8.3 takes from it.
- **Kaufmann**, arXiv:1403.6605v2, and **Aliaga**, arXiv:2612.39652v1: see F9.
- **The public supplement** `NOTE-DUNFORD-PETTIS-FURTHER-SPACES.md` and its audit: read as background, not audited; see F9, F13. I checked only its Theorem 9.2, which F13 uses: correct.
- **New search, 2024 to 2026** (arXiv, web): I found no result on the DPP of Lip_0(ℝ^d), W^{1,∞} or C^{(k)}(𝕋^d)** for d ≥ 2. Related, without contact with Theorem Q: S. Hamad, hexagon:2612.05193v1 (free spaces over Banach spaces); J. Pham, arXiv:2611.29017v1 (Sobolev martingale spaces); T. Kania and J. Kąkol, arXiv:2610.36194v1 (property (K) of free spaces); M. González and T. Kania, arXiv:2102.03838v3, Problem 18 (Grothendieck property of C¹([0,1]ⁿ)**, a different property).
- "I know no other source for Theorem Q" is consistent with this search. A search cannot prove that there is none.

---

## 9. Comparison with the notes and the earlier reports

- Appendices R and P are the texts of the public notes, except for the listed corrections, the omissions and the notes of the editor. All changes are correct. F2 is the only place where the new surroundings changed the meaning of a formula.
- The verdicts and the parts quoted in 8.4 agree with the eleven public reports, except for F1. The earlier findings on my part have been carried out.
- F1 and F2 are new. The true distances in F3 were noted in two earlier reports.
- All 1271 internal links of the .tex have a target.

---

## 10. Is the paper readable?

Yes, for an expert who has time. Sections 0, 1 and 8 can be read at once. The numbering by parts, the table of parameters in 1.4 and table 8.1 help much. The places which cost me most time are correct, but dense:
- l. 2515, proof of Lemma 2.1 of [P]: five arguments in one paragraph;
- 4.2 (l. 572–592): the definitions of active, admissible and kept points and the measurability in one subsection;
- (N3′), l. 741: the reason for the set E (large squares Q, large D(o)) becomes clear only in l. 746.

"Straight" in the main text is "flat" in Appendix P, while "flat" in the main text refers to functions. This is explained on l. 2491. Superfluous passages: only those of F7.

---

## 11. Limits

- Appendices V and B were not read. Appendix G was read in an earlier audit as a separate text, not again here.
- I read Bourgain 1984 and 1981 as machine-read text only.
- All of this was done by one AI agent. Seven passes by the same reader do not replace a second, independent proof.
