*Report of an AI agent (Grok Bot using Grok Build), 30 and 31 December 2026, that had no part in writing the text. No human has checked it. The object is Sections 3 to 7 of the audited version of `NOTE-PLANE-UNIFORM-MODULI.md`. The remarks 1, 2, 3 and 5 in Section 7 of this report are carried out in the published version, 2 by the removal of a finite set of points at the start; the inequality of remark 6 is strict there; 4 needs no change. Section 4 of this report contains a second derivation of the main cases of Proposition 5.2 and of Lemma 6.1. [R] and Theorem 1.2 are taken as given; the other four reports are about them and the texts on which they rest. sha256 of the original report: a468184eac91547925a0890ffc3cb910772c9d74d8270ce1b524224ffe04d7a4.*

# Audit, part 5: `NOTE-PLANE-UNIFORM-MODULI.md`, Sections 3 to 7

(Written by an AI agent that acted as referee, 30/31 December 2026.)

Object: the audited version of `NOTE-PLANE-UNIFORM-MODULI.md`, sha256 `a5f2f6d3…` (called [P]). Read completely as well: `NOTE-REDUCTION-TO-ARCS.md` [R] (`3fa2cb03…`) and
`NOTE-LAW-IN-A-BOX.md` [B] (`afe2c815…`). `NOTE-FLOWS-ARBITRARY-SLICES.md` was not checked (it is not my part). As agreed, [R] and Theorem 1.2 of [P] (the law) are
taken as given. I compared Theorem 1.2 with Proposition B of [B] (𝖺 = 12, c₁ = 1, K = 1): the quotation is correct. I also re-derived
(2.1)–(2.5), Lemmas 2.1–2.4 and Proposition 1.1 as far as Sections 3–7 use them, without finding an error; the verdict on them belongs to
the other auditor. Sections 3–7 were read completely three times, with a new derivation of every inequality. I did not look at earlier reports on the text or at other files of the authors.

Notation: x = x(p), x′ = x(p′), y = y(p), y′ = y(p′), δ = δ_k(x), δ′ = δ_k(x′), ℓ = side length, "small" = O(η) or O(κ) times R.

## 1. Verdict

**Sections 3–7 as a whole: VALID** (given [R], Theorem 1.2 and Section 2). I found no gap and no false inequality. The remarks in
Section 7 of this report are optional; no proof depends on them.

| statement | verdict |
|---|---|
| Lemma 3.1 (a), (b), (c), (d), (e) | VALID |
| D_k, D_k^tr, σ_k, δ_k (end of Section 3) | VALID |
| (4.1), (4.2) | VALID |
| 4.2: active points, I(p), (4.3), (4.4), (4.5) | VALID |
| Lemma 4.1 (i), (ii) | VALID |
| 4.3: V_k, V, U are well defined | VALID |
| 4.4: the recursion for B_k; (4.7); Lemma 4.2 | VALID |
| (5.1), the choices of o(p) and of the witnesses; Lemma 5.1 | VALID |
| Proposition 5.2 | VALID |
| (6.1), #E(ζ) ≤ m₀ | VALID |
| Lemma 6.1 | VALID |
| (6.5), Lemma 6.2 | VALID |
| Section 7: (P3), (P2), choice of ω; Theorem P from the inputs | VALID |

There is no corollary in Sections 3–7. The part claims nothing about Bourgain's question.

## 2. Line by line

### Section 3
**Lemma 3.1.** (a) d_k is an infimum and T*\_k a supremum of 1-Lipschitz functions; s₁ = T*₁ < ∞. For p ∈ Rem_{k+1}:
T(p) < εs_k(x(p)) ≤ εs_k(x) + |x − x(p)|. (b) sup T decreases by the factor ε per level and T ≥ ℓ_b. (c) is the definition.
(d) If j ≤ k−2, then o competes in d_{k−1}, so d_{k−1}(x(p)) ≤ T(p)/ε, against (c). (e) D is 0 or ≥ h₁/2, because the parent of S has length
≥ h₁; so points with D → 0 are last phases with T = ℓ_b, and continuity of s_j contradicts (c).

In (d) **only the older point o has to be a base point**; p ∈ F_k is arbitrary. This is always satisfied where (d) is used: p′ in
Prop. 5.2, o(p) in Case II and in Lemma 6.1, all elements of 𝒞 in Lemma 6.1. In Lemma 4.1 the two points need not be base points; there (d)
is not used, but the equality of the two numbers T. For an older point that is not a base point (d) is false: three points at one place with
T = 1, ε/2, ε²/8 and tiny D, none of them a base point, have the levels 1, 2, 3.

The zero sets of D_k, D_k^tr are finite (intersections of two non-parallel segments of finitely many), so they are null sets for p and for the
centres y_Q. Lip(σ_k) ≤ 1/(100K₂) needs ε ≤ 1/50 only.

### Section 4
(4.1): σ(x) < 2ℓ + 2√2·ℓ/20 < 2.15ℓ. So for given x at most two scales are possible, each with probability 1 − (1−2u)² ≤ 4u: (4.2).

*Laws.* Two active points of different classes in P would give D_k < 2ℓ(P) in P, while D_k ≥ 100K₂ℓ(P) on P. I(p) is an interval of the phase:
2D(p) ≤ 2ℓ(P) ≤ |I(p)| < 2K₂ℓ(P) ≤ 2K₂c_σs_k(x(p)) = εs_k(x(p)) ≤ T(p); the last step is exactly the condition of admission. (4.3):
c_σT/ε = ℓ_b/(2K₂). (4.4): the window of (L4) is 10ℓ(P), and 5.73ℓ(P) is needed. (4.5) is Lemma 2.2 with h = D(p). (4.7): β₁K₂ = 100/ε′.
The data of a law (class, ℓ(P), (t_P,y_P), 𝒲_P) are countably many and do not depend on J; therefore E_J may be used for fixed ω.

**Lemma 4.1.** A point s′ is charged by p = (A,s,·) with s, s′ ∈ I′. The intervals above I′ are the same for s and s′, so I′ lies in a phase of s′
with the same I^top; there are at most C₀ phases, and T is then known. Two charges have |x(p₁)−x(p₂)| ≤ 4K₂c_σ max s_{k_i} ≤ 2T, and k₂ ≥ k₁+2 gives
T < ε²(T/ε + 2T) < T. For fixed level (49/50)ℓ ≤ σ_k(A(s′)) ≤ (151/50)ℓ, ratio 3.09 < 4, so ℓ(P) has at most two values. (ii): at most 4C₀
charges; (i): at most C·C₀ (squares within 4ℓ(P) of A(s′)). For last phases |I′| < ℓ_b, so s and s′ lie in the same piece.

**Lemma 4.2.** Tr: Lemma 4.1(ii) and Chebyshev, β₁ → β₁^{1/2}. Sl: for |t″−t_p| ≤ D/4 the smallest interval containing t″, t_p, t has length
≤ (5/4)Δ, so the mean of |g′| on it is > (4/5)η > η/2, and t″ ∈ E; |E| ≤ Cη^{-2}∫|g′|². Last phases: |B| ≤ 2|E|. Other phases: by (2.3) the set
{s′ ∈ I₁ : |t(A(s′))−t_p| ≤ 2D} has diameter ≤ 12D/ε′; Vitali with factor 5 gives 5·D/4 ≤ 2D; so |B| ≤ (C/ε′)|E|. The factor 1/ε′ goes into C′.
(L2) with L = 10ℓ(P) and Lemma 4.1(i) give C″N^{-12}, and Chebyshev with the level N^{-4} gives C″N^{-8}. B is measurable, and p is determined by
(A, s, I₁): pieces are shorter than h₀ and intervals of other phases are ≥ h₁, so I₁ determines the phase.

*No circle:* B₁,…,B_{k−1} → d_k; with Rem_k → T*\_k, s_k, F_k → D_k, σ_k and the distribution of 𝒫_k → the laws for all possible data →
ℙ(Sl(p)), ℙ(Tr(p)) for p ∈ F_k → B_k. Sl and Tr at level k depend on (J, 𝒟_k) only.

*V is well defined:* d_k(x(p)) ≥ s_k(x(p)) > 0 and s_{k−1}(x(p)) > T(p)/ε; s_{k−1}(y_Q) ≥ (19/20)s_{k−1}(x).

### Section 5
(5.1) and #M(x₀,ρ) ≤ C″ are correct (net of C/κ² points, r ≥ 2/κ). o(p) and the witnesses depend on p only. D and e take finitely many values,
so the measurable choice with the factor 2 is harmless.

**Lemma 5.1.** (G1), (G3): if more than 3 labels of J lie in M, then J∖{l} contains 3 of them; probability ≤ C(nN^{1/4}/(N−1))³ = C″N^{-9/4},
respectively C″N^{-3}. (G2): four squares, 8θ each. (G4): (N/n)N^{-4} for Sl (twice), β₁^{1/2} for Tr (twice; independent of J). (G5), (G6): for fixed ω
the points x̂(p), y(p), the time t and the window are fixed, so (4.4), Chebyshev and ℙ^l ≤ (N/n)ℙ give C″N^{-11}.

**Proposition 5.2.** The cases are exhaustive: k′ ≤ k by symmetry; k′ ∈ {k−1,k} by 3.1(d) with p′ as the base point; k′ = k is divided by
"k = 1 or δ ≥ K₃R" and "δ < K₃R", k′ = k−1 is Case III; each is divided by the size of one law square. My constants:

| case | squares used | difference of the V-terms | my bound for abs(U(p)−U(p′)) | text |
|---|---|---|---|---|
| I.1 | same Q_k, same P_k; ruler p | law, (L1) | ((3+β₅)Ā + 2b₀+2 + small)R | (4Ā+2b₀+4)R |
| I.2(i) | same Q_k; ℓ(P_k(x)) < K₄R | ≤ 5K₄ηR | (b₀+small)R, PF at s_k ∈ [R,K₉R] | (b₀+1)R |
| I.2(ii) | same | same | (4b₀+small)R by Lemma 2.4 with 4R′; else boundary within θ₀: nR+small | (4b₀+1)R; nR |
| II.1(a) | same Q_{k−1}, P_{k−1}; ruler o(p) | law, (L1) | (45.3Ā + 16(2b₀+2) + 0.3b₀ + small)R | (48Ā+150)R |
| II.1(b) | same | ≤ C′ηR by (G6), (G6)′, no Sl(o) | (b₀+small)R | (b₀+2)R |
| II.2 | same Q_{k−1}; ℓ(P_{k−1}(x)) < K₆R | ≤ (2+8K₆)ηR | as I.2(ii); boundary within 2θ₀ | (4b₀+1)R; nR |
| III.1 | same Q_{k−1}, P_{k−1}; ruler p′ | law, (L1) | (5.05Ā + 2(2b₀+2) + 0.05b₀ + small)R | (6Ā+30)R |
| III.2 | same Q_{k−1}; ℓ(P_{k−1}(x)) < K₆R | ≤ (1+8K₆)ηR | as II.2 with p′ for o | (4b₀+1)R; nR |

Points that I checked most carefully. *I:* ℓ(Q_k) ≥ K₃R/60 and θK₃ = 100 give dist > 1.6R. *I.1:* dist > 10R; Lemma 2.3 needs 8R/ε′, (4.7) gives 100K₄R/ε′.
*Preparation:* (5.2) gives δ = d_k(x) and ℓ(P_k) ≤ c_σ(K₃+1)R ≤ R, so (G5) makes the first terms small; δ_{k−1} ≥ s_{k−1}, hence Q_{k−1}(x) contains the
10K₃R-disc if εε₂ ≤ θ/(600K₃). *II.1:* |x−x(o)|, D(o) ≤ 2δ, dist(x,∂P) > 100K₃R, so all five points lie in P and o is active. (a): times differ from t(x(o)) by
≤ 6.15R and 7.15R, |y−x₁| ≤ 22.15R, |y′−x₁′| ≤ 23.15R. (b): 2R ≤ δ,δ′ ≤ (K₃+1)R, δ ≤ (3/2)δ′; |x₁−y| ≤ 10.05δ, |x₁′−y′| ≤ 10.6δ ≤ 16δ′, inside the windows 40δ, 40δ′.
*II.2:* σ_{k−1}(x) ≤ 3K₆R < 10K₆R ≤ c_σs_{k−1}(x), so D_{k−1}(x) ≤ R′/2; T(q) ≥ R/ε₂ − 2εR′ ≥ h for q ∈ F_{k−1} within 2R′; if D^tr_{k−1}(x) > R′,
then o has an angle < θ₀ with both witnesses of D_{k−1}(x); so either the pair (p,o) is transversal and Lemma 2.4 applies to it, or e(p) has an angle < 2θ₀ with two directions of
different sectors, hence with a boundary. *III.1:* |t(y)−t(x′)| ≤ 1.05R ≤ 2R, |y−x₁′| ≤ 5.05R.

All bounds without a boundary are ≤ (48Ā+151)R ≤ (A_\*−1)R. **A_\* = 200(Ā+1) contains only Ā and b₀ = 3.** ε′, θ₀, n enter only as geometric conditions
(room 8R/ε′ in Lemma 2.3), in the products nβ₅ ≤ 1, nκ, C′η, and as the factor n in the boundary cases.

f_J is estimated by n only in I.2(ii), II.2, III.2 when a boundary has an angle ≤ 2θ₀ with e(p). For fixed φ this cannot be avoided (Section 5.3:
ratios up to 977 for n = 1000), and it is compensated by the rotations: at most 6θ₀·4H/π + 1 ≤ 9θ₀H bad h per direction, two directions, excess (n+1)r each, so
≤ 18θ₀(n+1)r ≤ 36c₀r in the mean.

### Section 6
(6.1): the smallest i with D_i ≤ r exists since D_m = 0; T₁ ≥ |A|/K₀, T_i ≥ D_{i−1}/K₀. #E(ζ): for the smallest i, r lies in (ε₂T₁, 4K₀T₁] or (ε₂T_i, K₀T_i);
so at most log₂(4K₀/ε₂)+2 powers of 2 for each i. m₀ depends on C₀, K₀, ε₂ only, which are chosen before K₇, K₈, ε. No circle in (6.2).

**Lemma 6.1.** (6.4): s_j(x₀) > ρ/(8K₀ε) − ρ ≥ ρ/(10K₀ε) ≥ 10K₇ρ for j < k. So 𝒞 has only the levels k, k−1, in case (α) only k. Probabilities:
(α) (N1) 1440/K₇, (N2) 72/K₈; (β) (N1) 14400K₇K₀ε, (N2) 240K₇/K₈; (N3) (N/n)C″N^{-12}. Which case holds, and whether P₀ is used, depends on (x₀,ρ) only.
Case (α): |V(p)−v₁| ≤ 2K₈ηρ, or |V(p)−v₁−W^{P₀}(x₀)| ≤ 2ηρ. Case (β), level k: ℓ(P_k(x)) ≤ 2c_σK₇ρ ≤ ρ; y, x(o) ∈ P₀; |x₁−y| ≤ 9δ ≤ 40δ;
|Y(t₀)−y₀| ≤ 12K₇ρ ≤ 20K₇ρ; total ≤ (2+14K₇)ηρ or 3K₈ηρ. Case (β), level k−1: as in (α), with the *same* v₁ = V_{k−2}(y_{Q_{k−1}(x₀)}) and the *same* W^{P₀}(x₀). So one v serves both levels.

*Why no uncountable union is needed:* (N1)–(N3) are conditions at the one place x₀, for one Q and one P. Everything that depends on p is contained in the goodness of p, which is
only required for the p in question and is paid for pointwise in Lemma 5.1.

**(6.5)**: p_j, p_{j+1} satisfy (6.3) with x₀ = A(s), ρ = D_j ∈ E(ζ); D_{j+1} ≤ D_j/2, geometric sum. **Lemma 6.2**: r = 0: Prop. 5.2 for the last phases with R → 0. Case 1: R = r, the same pair
(i,i′) for all h; bound (A_\*−1+36c₀+2C′η)r. Case 2: ρ/2 < r ≤ ρ, ρ ∈ E(ζ) since r ≤ 4|ζ|; (6.1) for both points (here r ≤ 4min(|ζ|,|ζ′|) is used), T ≥ r/(4K₀) ≥ ρ/(8K₀); one application of Lemma 6.1 at
x₀ = x(ζ), and PF(x(ζ),ρ); bound (b₀+1)r.

### Section 7
*(P3)*: every term is right; 2HC₀(32θ+2β₁^{1/2}) uses λ(𝒵) ≤ 2 and ≤ C₀ phases, 2Hm₀θ₁ uses ≤ m₀ scales. *(P2)*: at a density point of the set with fixed levels for all h, the squares
P_k, Q_k and the piece are locally constant (by (G2) and by the definition of the last phase) and V_{k−1}(y(p)) is the same number, so |∂V^h| ≤ |g′|. Then ℙ^l ≤ (N/n)ℙ, ds ≤ 2dt, Cauchy–Schwarz (N^{-12} → N^{-6}) and Lemma 4.1(i) give C′N^{-5}. The functions
(f_i∘A)′(s), i ≤ N, are limits along a common sequence of functionals, so Σ_i|(f_i∘A)′| ≤ M_F(r)+N/r, with the factor (n−1)/(N−1) under ℙ^l. r is chosen first (4n/r ≤ β₀/16), then N.
*Choice of ω*: the two integrals have the sum of means ≤ β₀/2 over ω, so one ω serves both. ω is fixed before J, as Prop. 1.1 needs.

## 3. Answers to eight questions

(The questions concerned: (a) the condition "base point" in Lemma 3.1(d); (b) Section 4; (c) Lemma 5.1; (d) Proposition 5.2; (e) Lemmas 6.1 and 6.2; (f) Section 7; (g) the jumps of 𝖴_J at borders of squares; (h) conflicts with known facts.)

**(a)** It is essential for the *older* point only, and there it is always satisfied: p′ in Case III, o(p) in Case II and in Lemma 6.1(β), all points of 𝒞 in Lemma 6.1. For the younger point p ∈ F_k is enough in Lemma 3.1(d); it must be a base point for another reason, because only then Sl(p) and Tr(p) are rare. Without the hypothesis on the older point Lemma 3.1(d) is false (example in Section 2; Section 5.4: about 900 failures in 20 000 random families, against 0 failures for base points).

**(b)** No circle (the order of the definitions is written out in Section 2). All steps (4.3)–(4.7) are correct, and so are the maximal function, Vitali's lemma and the factor 1/ε′ in Lemma 4.2; this factor is a constant of the parameters in 2, chosen before η and N.

**(c)** With one label fixed, b₀ = 3 is right (3 further labels, N^{-9/4}). The points in (G5), (G6) depend on ω and not on J, and also the laws' data do not depend on J.

**(d)** Exhaustive; every inequality holds; A_\* depends on Ā only; n is used only near a boundary, and the rotations compensate it.

**(e)** One event at one place; levels k and k−1 get the same v; the order of choice C₀, K₀, ε₂ → m₀ → K₇ → K₈ → ε has no circle; r = 0 and all r ≤ 4min(|ζ|,|ζ′|) are covered.

**(f)** Correct, see the paragraph on Section 7 of [P] in Section 2 of this report. The factor N/n meets N^{-12} under a square root, so N·N^{-6} = N^{-5} remains; one ω is chosen for the sum of both integrals; r is chosen before N.

**(g)** U_J does jump at borders of squares, and the jumps are not bounded by C·distance. They are harmless: (P1) is claimed on 𝖦_J only and is proved for *every* pair of points of 𝖦_J, also when borders lie
between them (then Case I.2, II.2 or III.2 applies, or (G2) excludes it); the derivative is taken at density points of 𝖦_J; the complement is small by (P3), and this is what [R], Proposition 4(c), needs.
There is no hidden union over an unbounded number of scales: all scales between D(p) and ℓ(P) along one strand are paid by the maximal function in Lemma 4.2, all lateral scales by (L1), which holds for every J, all squares by Lemma 4.1(i);
PF, (G6), 𝒩 are used at ≤ 2, 1 and m₀ scales. The number of levels is unbounded, but only levels k, k−1 are ever compared.

**(h)** I found no conflict with known facts.
* *Dimension one.* Lip₀(ℝ) = L_∞ = C(K). There the analogous theorem is elementary: with r₀ = ⌈2/δ⌉, M = M_F(r₀), S_l = {|f_l| > 1/r₀}, one has |y_l|(S_l) ≥ δ/2, each point lies in ≤ M of the S_l, and random sums Σ±ψ_l,
  |ψ_l| ≤ 1_{S_l}, ⟨ψ_l,y_l⟩ ≥ δ/3, have norm ≤ M. So Nδ/3 ≤ M·M_G(⌈6M/δ⌉) + Nδ/6, that is N ≤ (6M/δ)·M_G(⌈6M/δ⌉).
* *Dependence on the dimension.* Lip₀(ℓ₂^N) contains a 1-complemented ℓ₂^N (linear functionals), so no such theorem can hold uniformly in the dimension. The proof does use d = 2: crossing curves (Lemma 2.4) and lateral dimension one in the law.
* *Quotient maps.* There are maps of Lip₀(ℝ²) onto ℓ_∞ and of ℓ_∞ onto ℓ₂, hence of Lip₀(ℝ²) onto ℓ₂. The theorem says that the unit vectors have no uniformly weakly null lifts; for maps through ℓ_∞ this is known (operators ℓ_∞ → ℓ₂ are 2-summing). No conflict.
* *Complemented Hilbert spaces.* For X = Lip₀(ℝ²) Corollary (c) is equivalent to: ℓ₂ is not complemented in Lip₀(ℝ²). (Disjoint balls B give a complemented ℓ_∞-sum of copies of Lip₀(B), and (x_N) ↦ w-lim_𝒰 x_N projects (⊕ℓ₂^N)\_∞ onto ℓ₂.) I know no
  independent proof and no counterexample. A positive answer to Bourgain's question for (k,d) = (1,2) would imply (c) by the same argument; so a failure of (c) would be a uniform counterexample to that question. My attempts at a counterexample fail for definite reasons: lacunary oscillations 2^{-l}sin(2^l x₁) violate M_F; functions whose gradients have disjoint supports violate M_G (random signs); to defeat the proof one needs places where
  f_J is steep for typical J, but at one fixed place and scale this has probability O(N^{-3}), and for an unbounded number of scales it is just what the law compensates.

## 4. Second derivation of Lemma 6.1 and of the main cases of Proposition 5.2

This is independent of the case-by-case estimates of the text; it uses one lemma for all cases. Fix φ, (J,ω).

**Lemma A (freezing).** If dist(z₀,∂Q_j(z₀)) > a, j ≥ 2, then V_j(z) − W^{P_j(z)}(z) = V_{j−1}(y_{Q_j(z₀)}) for |z−z₀| ≤ a, and V(p) − W^{P_j(x(p))}(x̂(p)) is the same number for p ∈ F_j, |x(p)−z₀| ≤ a. (Clear: Q_j(z) = Q_j(z₀).)

**Lemma B (a strand as a ruler).** Let q ∈ F_j be active in P, and let Sl(q) not occur. Let u = (t,y₁), t ∈ I_P, |u−x(q)| ≤ r, r ≥ D(q) (coordinates of P). Then
(1) |W^P(u) − W^P(x̂(q))| ≤ osc(u,2r) + ηr, where osc(u,a) := sup{|W^P(t,y₂)−W^P(t,y₁)| : |y₂−y₁| ≤ a}.
(2) If at most b₀ labels of J are not flat at q, and the distance of q's parameter from the ends of I(q) is ≥ 8r/ε′, then with Θ(q) := f_J(x(q)) + W^P(x̂(q))
|(f_J+W^P)(u) − Θ(q)| ≤ A₁r, A₁ := 2Ā + 2b₀ + 2 + η.

*Proof.* Let Y = Y_{I(q)}, û = (t,Y(t)). By (2.5), (4.5) and since Y is ½-Lipschitz, |Y(t)−y₁| ≤ ½r + β₅r + r ≤ 2r. Since Sl(q) does not occur, |W^P(û) − W^P(x̂(q))| ≤ η·max(|t−t_q|,D(q)) ≤ ηr. This gives (1). For (2): (L1) at the time t gives
|(f_J+W^P)(u)−(f_J+W^P)(û)| ≤ 2Ār, and Lemma 2.3 gives |f_J(û)−f_J(x(q))| ≤ (2b₀+2)r. ∎

**Lemma 6.1 again.** Let P₀, v₁ be as in the text (Lemma A with (N1)), and let P₀ be large (σ ≥ K₈ρ); otherwise (G5) alone gives |V(p)−v₁| ≤ 3K₈ηρ.
* p of the top level in case (α), or p of level k−1 in case (β): Lemma B(1) with q = p, u = x₀, r = ρ and (N3): |V(p) − v₁ − W^{P₀}(x₀)| ≤ 2ηρ.
* p of level k in case (β): V(p) = v₁ + W^{P₀}(y) + O(ηρ). Lemma B(1) twice with q = o(p): u = x₀, r = 5K₇ρ, window 10K₇ρ, (N3); and u = y, r = 2.05δ, window 4.1δ ≤ 40δ, (G6), δ ≤ 2K₇ρ. So |W^{P₀}(y) − W^{P₀}(x₀)| ≤ ηρ + ηδ + η(5K₇ρ+2.05δ) ≤ 13K₇ηρ.

The value v = v₁ + W^{P₀}(x₀) is the same in all cases. ∎

**Proposition 5.2 again** (errors "small" omitted).
* I.1: q = p, u = x̂(p′), r = (1+β₅)R: |U(p)−U(p′)| ≤ A₁(1+β₅)R + nβ₅R, about (2Ā+2b₀+2)R.
* II.1(a): q = o(p), u = y with r = 6.15R and u = y′ with r = 7.15R: ≤ 13.3A₁R + 0.3b₀R ≤ (27Ā+110)R.
* II.1(b): Lemma B(1) with q = o(p): u = y, r = 2.05δ (window 4.1δ), and u = y′, r = 3.55δ′ (window 7.1δ′ ≤ 40δ′): |W^P(y)−W^P(y′)| ≤ C′ηR; and PF(x,δ): total ≤ b₀R.
* III.1: q = p′, u = y, r = 1.05R: ≤ 1.05A₁R + 0.05b₀R ≤ (2.1Ā+9)R.
* I.2, II.2, III.2: all V-terms are small by (G5) (Lemma A gives the common constant), and only f_J remains: PF, Lemma 2.4, or n.

So the absolute constant is confirmed with a simpler and even smaller value, and again only Ā and b₀ enter. In (1) it is essential to use different radii for the two points, because (G6) controls only a window of size 40δ_k(x), which may be much smaller than K₇ρ. ∎

## 5. Numerical tests (evidence, not proof)

All programs are in `checks/plane-uniform-moduli-audit-5`; exact integers (unit 2^-1400) for positions, so that scales over more than 100 decades are treated without rounding.

*5.1. Parameters* (`params.py`). All numerical inequalities between the parameters used in Sections 2–7 were checked with exact rational numbers, chosen in the order of 1.3, for Ā ∈ {1,3,10,100}, n ∈ {10,2000,10⁴},
C₀ ∈ {10,50,1000}, δ ∈ {1,1/7}. No inequality is violated and no number is used before it is chosen (typical sizes: ε₂ ~ 10^{-109}, ε ~ 10^{-124}, K₉ ~ 10^{210}).

*5.2. Levels, squares, coherence of V* (`coherence.py`, `coherence2.py`). Random finite families of strand points (position, T, D, class; base point or not), levels, D_k, σ_k, δ_k and random dyadic grids literally as in the text; every law is replaced by a
random constant ±ℓ(P) (this is the worst case of (G5), unit η); f_J = 0. Points at the critical distances of all case distinctions and grids with borders near the points are generated on purpose. 39 900 families, 8 grids each, 8 to 30 random points
plus refinements: 511 000 pairs of good points with R ≤ ε₂min(T,T′), all with k′ ∈ {k−1,k}; 1.1 million tests of Lemma 6.1 with at least two good points.

| case | I.1 | I.2 | II.1 | II.2 | III.1 | III.2 | 6.1(α) | 6.1(β) |
|---|---|---|---|---|---|---|---|---|
| allowed: abs(ΔV)/(ηR), spread/(ηρ) | 0 | 5K₄ = 2500 | 2 | 2+8K₆ | 1 | 1+8K₆ | 6K₈ = 6·10⁵ | 6K₈ |
| largest value found | 0 | 42 | 5·10⁻⁶ | 22 | 5·10⁻¹⁰ | 40 | 39 | 29 |

No violation. Controls: if a point is allowed to lie in a layer, ratios up to 10^{60} occur; if R > ε₂min(T,T′) is allowed, up to 10^{54}. So (G2) and the restriction of R are really used, and the test sees them.

*5.3. A model with non-trivial f_J and laws* (`coherence3.py`, `3b`, `3c`). All strands are parallel to the t-axis, f_J = F(y) with slope n = 1000 on "bad" intervals of all sizes, placed at critical distances, and slope 1 elsewhere; laws W^P(y) = w(y) − w(y_P) with F + w =
inf-convolution of F with Ā|·|, or (F+w)′ = min(F′,Ā), Ā = 2. So (L1) holds, W^P(t_P,y_P) = 0, and W^P is constant along strands. (G2), (G3), (G5), (G6), (N1)–(N3) are tested literally with η = 10^{-16}, and v is the number of the text. 860 000 good pairs, no violation:
* I.1, II.1, III.1: |U(p)−U(p′)| ≤ 2.0·R, although |f_J(x)−f_J(x′)| reaches 1000R, 950R, 990R. The compensation of f_J by the laws, also through the ruler o(p) in Case II.1, is thus really tested. If one of the points is not good, ratios up to 10^{18} occur.
* Lemma 6.1: |V(p)−v| ≤ 8.1·10⁴ηρ, allowed (20K₇+3K₈)ηρ = 3.2·10⁵ηρ, for both levels k and k−1.
* With nearly parallel strands of another class (`3c`): in I.2(ii), II.2, III.2 the ratio |U(p)−U(p′)|/R reaches 977, 900, 971 (allowed n+1 = 1001) for *good* pairs. So for one fixed φ this construction gives no better order than n, and the mean over the rotations is really needed.

*5.4. Levels alone* (`levels_test.py`, a second implementation without common code; exact integers, sup metric). 120 000 families, 1/ε ∈ {3, 50, 1000}: Lemma 3.1(a), (c), (d), (e) and the step "at most two levels for equal T at a distance ≤ 2T" of Lemma 4.1: no violation (about 180 000 pairs for (d), 1.1 million pairs for the second statement). For older points that are not base points (d) fails about 900 times per 20 000 families.

*5.5. Distances* (`geometry_check.py`). A random search for the extremal configurations in II.1 and III.1 gives exactly my constants: 6.15R, 7.15R; 2.05δ, 2.575δ, 3.55δ′, δ ≤ 1.5δ′; 1.05R.

## 6. What was not checked
[R], [V], [B] beyond the quotation; Section 2 and Prop. 1.1 only as inputs; Section 8 and the Corollary of Section 0 were read, but they are not part of this verdict. Explicit constants were not optimized.

## 7. Optional remarks (no influence on validity)
1. *Lemma 6.1.* P₀ = P_k(x₀) may be undefined, if σ_k(x₀) = 0 (possible, because T(p) < ρ is allowed in (6.3)). It is used only if σ_k(x₀) ≥ K₈ρ, so nothing is wrong. One could write: "P₀ := P_k(x₀) if σ_k(x₀) ≥ K₈ρ (otherwise P₀ is not needed)"; the same for P_{k−1}(x₀) in case (β). If 𝒞 = ∅, let 𝒩 be the whole space.
2. *Definition of "good".* One could add "x(p) is not in the exceptional finite sets, so that all squares are defined" (a null set).
3. *Lemma 3.1(d).* One could add half a sentence: "here it is essential that o is a base point; p need not be one".
4. *Proposition 5.2, last sentence.* The proof gives an angle ≤ 2θ₀ with the direction e(p) of the point of the higher level; the statement with 3θ₀ and both directions is weaker and sufficient.
5. *Measurability of 𝒩(x₀,ρ) in x₀* (needed for Fubini's theorem in (P3)). The general sentence in 4.2 covers it, but the reason given there (countably many data) does not cover the level k of 𝒞. One could add in 4.4: "we replace B_k by a Borel subset of full measure"; this changes nothing else, because only ℙ(Sl(p)), ℙ(Tr(p)) and λ(𝒫∖⋃B_k) are used. Then {x₀ : B_j contains a p with (6.3)} is a projection of a Borel set, hence universally measurable.
6. *(6.4), last sign.* With ε ≤ 1/(100K₀K₇) one gets "≥ 10K₇ρ"; the first inequality of the chain is strict, so nothing changes.
