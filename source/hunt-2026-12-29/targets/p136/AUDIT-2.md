*Written by a second independent AI agent (Grok Bot using Grok Build) about Section 4 of `NOTE.md`, the counterexample. This is the final version of the report; it replaces an earlier version of the same day, with the same verdicts. No human has checked the proof or this report. sha256 of the original report: 53229462cdd57d71a66d34b48bf065cdb912b6d10dd41aceb60af7ed265501ef; only names of files are changed here. The programs named in it are in the folder `checks` (names that begin with `audit2-`).*

# Audit B of p136, version 1: Section 4, the proof of Theorem 3

Object: `NOTE.md`, sha256 `1bde2bbd61562f0625e8d7171fa010f4d72efde262a2d5375d86897c72cface4` (checked on my copy).
Part: Section 4 in full, with the weight on 4.6–4.11. Date: 30 December 2026.
I have not looked at the author's folder or at any other report on this note.

Notation: as in the note. W = W_P + W_L is the potential of (4.10), H the reduced Hamiltonian (4.9), E = R²/2, L the Jacobi metric, L° the metric without
the pendulum, E_e(γ) the excess, S_f(q) and C(Q) the functions of 4.7.

## 0. Verdict

**My part as a whole (Section 4, proof of Theorem 3): VALID WITH MINOR FIXES.**

The only change that I ask for is one sentence (F1, the place of a condition in Lemma 4.7(c)). I found no mathematical error, no gap, no constant that is used
before it is chosen, and no hidden dependence on ε, on m or on the step. The proof of Theorem 3 is complete also with the text as it is, because the condition of F1 is
required explicitly where the lemma is used.

| Item | Verdict |
|---|---|
| 4.1 The perturbation, F in P(C₀) | VALID |
| 4.2 The slow system, (4.5)–(4.7) | VALID |
| Lemma 4.1 | VALID |
| 4.4 Parameters, (4.8) | VALID |
| 4.5 Reduction, truncation, (W1)–(W4), (4.9)–(4.11), values of A_a | VALID |
| (4.12), Lemma 4.2 (Maupertuis–Jacobi) | VALID (optional sentence F2) |
| Lemma 4.3 (a)–(d) | VALID |
| (4.13), (4.14), Lemma 4.4 (subsolutions) | VALID |
| Lemma 4.5 (test curves), (4.16), (4.17) | VALID |
| Lemma 4.6 (confinement) | VALID |
| Lemma 4.7 (a), (b), (c) | VALID WITH MINOR FIXES (F1) |
| Lemma 4.8 (splitting) | VALID (optional sentence F3) |
| 4.10: (4.19), Steps 1, 2, 3 | VALID |
| 4.11: (4.20), truncation inactive, change of J₄, time, data | VALID |
| Theorem 3 | VALID |
| 4.12, Corollary 4.9 | VALID (optional remark F4) |

## 1. Findings

All findings concern the presentation. None of them changes a statement that is used later.

**F1. Lemma 4.7(c), place of a condition (minor; the only change that I ask for).**
The condition "provided that M₁ is so large that κ^{−D−1}ℓ^{−1/3} ≤ ρ_Q²" stands at the end of (c). It can be read as a condition for the second claim only (the bound for the
excess of a minimal curve). But the proof of the lower bound in the first claim uses "It is of type (B)", and this is the second claim. With this narrow reading the proof of the first claim
is incomplete when the condition fails. In 4.10 the condition is required explicitly, so nothing else is affected.

*Corrected text:* "(c) Let M₁ ≥ 3D be so large that κ^{−D−1}ℓ^{−1/3} ≤ ρ_Q², where ℓ = κ^{−M₁}. Let X(g′) − X(g) = ℓ′e with ½ℓ ≤ ℓ′ ≤ 2ℓ. Then
|d(g,g′) − Rℓ′ − S_e⁺(g) − S_e⁻(g′)| ≤ κ^{−D−1}ℓ^{−1/3}, and every curve γ of minimal length from g to g′ satisfies E_e(γ) ≤ S(4) + C₃ρ_Q² with an absolute constant C₃."

*Repair for the narrow reading (complete):* if the condition fails, then Lemma 4.4 with f = −4 and (4.16) give S_e⁺(g) + S_e⁻(g′) − E_e(γ) ≤ S(4) − S(−4) + Cρ_Q² ≤ Cρ_Q² ≤ Cκ^{−D−1}ℓ^{−1/3}.
So the first claim is true in this case, too, after D is replaced by D + 1.

**F2. Lemma 4.2, proof (optional).** "∂D_x is a smooth hypersurface with positive curvature" is stated without its one-line reason. It deserves a line because W depends on p.
*Text to add:* "By convexity p·∂_pH(p,x) ≥ H(p,x) − H(0,x) = E + W(0,x) ≥ E > 0 on ∂D_x. So the level is regular, and its curvature is positive because the Hessian of H(·,x) is ≥ ½."
(The same inequality is used in the proof of Lemma 4.3(d) and in "Time" of 4.11.)

**F3. Lemma 4.8, the case S_e⁻ (optional).** "The proof is the same with the direction of the curves reversed" is correct. Since the metric is not symmetric, a sentence helps.
*Text to add:* "For S_e⁻ let γ run from Π_l to g and let d(t) = |q(t) − πl|. For t₁ with d(t₁) > 0, d(t₁)² ≥ δ′ let t₂ < t₁ be the last time before t₁ with d(t₂) = ½d(t₁); the claim is Λ(t₁) − Λ(t₂) ≤ C₅/μ.
The competitor has the same y(t), it agrees with γ for t ≥ t₁, it has q̃ = πl as long as Λ(t) ≤ Λ(t₁) − 1, and q̃ is affine in Λ in between. The orientation of the curves is not changed, and Lemmas 4.3(c), (d) and 4.4 hold for all oriented curves."

**F4. Corollary 4.9 (optional).** Pöschel's Lemma 3.4 is formulated for ‖z‖_p ≤ 1. The solutions of the corollary have |z_k(0)| ≤ Ce^{−ak} with C = C(a), possibly > 1. This is harmless:
with z = ϱz′ and ϵ′ = ϱ²ϵ the system keeps exactly its form (the time is multiplied by a constant). So one can have ‖z(0)‖₁ ≤ 1 and a change of I₄ by at least a constant c(a) > 0 instead of 0.08.

**F5. Notation (cosmetic).** Inside Section 4 the same letters are used for different objects: g = J_s (4.2, 4.4) and points g, g_l of the sections (4.8–4.10); calligraphic A for the set of modes (4.2) and for the sum of the lengths (4.10);
Λ for the quadratic Hamiltonian and Λ(t) for the length of y in the proof of Lemma 4.8; H for a bound of the displacement in Lemma 4.7. In 4.11, "p_U = Re₀ + O(κ⁶ + 1/(κℓ))" is meant with the fixed vector e₀ = e(0) and not with the
direction of the arc γ₀ from (4.19). It is correct because |e_l − e(α_l)| ≤ C/(κℓ).

## 2. Answers to the points of special care

### (a) Order of the parameters

Order of choice, and why each step uses only earlier ones:

1. β₁ (absolute). It must satisfy β₁B ≥ 2D_* + 20. D_* comes from (W4) and Lemma 4.1(b) only: the exponent of κ in the lower bound W_L ≥ c|Q|² is at most
   1/10 + (16B+14)/40 + 8(B+1) + 46 + o(1) = 8.4B + 54.45 + o(1) as m → ∞. It does not contain β. So there is no circle. For example D_* = 18B is possible for all B ≥ 2, and then β₁ = 46 is possible.
   β₁ enters the definition of P, so it must not depend on a, B, m, ε. It does not.
2. λ, then P and F with C₀(λ); then a; then B and a′ by (4.5).
3. ε, then m = 2^i with κ^{1/40} ≤ ε ≤ κ^{1/80}. This is an interval [x, 2x] for m, so there is such a power of two, and m → ∞ as ε → 0.
4. κ, g, μ, ε₀, c_*, ρ_Q by explicit formulas.
5. D of Lemma 4.7: only κ^{−D} ≥ Cc_\*^{−2} is needed, for example D = 2D_\* + 1. Then c₄ (absolute) and c₆ (absolute; it depends on c₄ and on the constant of Lemma 4.1(c)).
6. M₁: M₁ ≥ 3D, and all terms with negative powers of ℓ together are ≤ ½c₄ε₀√μ, where ε₀√μ ≥ κ^{β+10}. For example M₁ = 3(β + D + 13). It is bounded by an absolute constant times B.
7. ℓ, N₀, δ_e.

C₃ in Lemma 4.6 is fixed through (4.16) and is absolute, so m₀ may depend on it.

μ = κ^{1/10}B^{−(2B+1)/10}ε^{14} has an exponent between 0.275 and 0.45, plus (2B+1)/(10m). So κ^{1/2} ≤ μ ≤ κ^{1/4} for m ≥ 2(2B+1). ε₀ has an exponent between β + 8.2 and β + 8.4.
In (4.8): ε₀ ≤ κ^{β+8}; ρ_Q²/(κ^{20}c_\*) = 24ε₀√μ c_\*^{−2}κ^{−20} ≤ 24κ^{8.125}; and ε₀√μ ≤ ρ_Q² is trivial.

All conditions "m ≥ m₀" have the form (constant depending on B)·(power of m)·(positive power of κ) ≤ 1, or they are super-exponentially small (4^{−n} and exp(−c√μ/κ), with n ≥ cκ^{−1/2}).
λ enters only through T = σ₁/(|λ|ε²) and through P, F and the map Φ, that is, only in C₀ and in ε₀(a). I wrote down 35 inequalities of 4.4–4.11 with the explicit constants of my own derivation and checked them together
in logarithms, at both ends of the interval for ε (`parameters.py`). With D_* = 18B, β₁ = 46, M₁ = 3(β+D+13) they hold at the same time for all powers of two m from 1024 to 2^{39} (B = 2, 3, 4) and from 512 to 2^{39} (B = 5, 8).
So the regime is not empty. The most expensive one is W_L ≤ μ|Q|² in (W3), i.e. 64(B+1)²κ^{1/100} ≤ 1.

### (b) Lemma 4.2

The Maupertuis principle is used correctly, and W = 0 is not a special case. The reason: the energy E = R²/2 is strictly above max(−W) = 0, so there is no boundary of a Hill region anywhere. In detail:

* H(0,x) = −W(0,x) ≤ 0 < E. So 0 is an interior point of D_x, uniformly: the ball of radius R lies in D_x.
* On ∂D_x we have p·∂_pH ≥ E > 0, hence |∂_pH| ≥ E/(2R) = R/4, and the Hessian of H(·,x) is between ½ and 3/2. So ∂D_x is a smooth, strongly convex hypersurface which depends smoothly on x, although W depends on p.
  L(x,·) is its support function. It is smooth for v ≠ 0, L²/2 has a positive definite Hessian in v, and R|v| ≤ L ≤ 2R|v|. This is a complete Finsler metric (not reversible), and the Hopf–Rinow theorem holds.
* Let γ be locally minimizing, parametrized by L = 1, and p = ∂_vL(x,x′). Then p is in ∂D_x and (x,p) solves the Hamiltonian system of (L*)²/2 with L* = 1. In phase space {L* = 1} = {H = E}, both functions have non-zero gradients there, and both gradients point out of {H < E}.
  So ∇H = r∇L* with r > 0. After the change of time ds = r dσ the curve is a solution of (4.9) with H = E, with the same orientation, and p·x′ = L(x,x′).
* On Π_j we have W(p,x) = 0 for all p, so D_x is the ball of radius R and L = R|v|. The minimal curves inside Π_j are straight lines with speed R. These are the exact solutions p = Re, x′ = p of (4.9) on the sheet, where ∂_xW = 0 and ∂_pW = 0. So the energy is right there, too.

The asymmetry of L is respected everywhere: all distances and excesses are used with the orientation g_l → g_{l+1}, Lemma 4.3(b) gives both directions, and the order of the arguments in 4.7(c) and in Step 3 is right.

### (c) The subsolutions of 4.7 for large |Q|

They are subsolutions for all Q. For p = Re + ςϖ_f(q)k_P + ς′∇C(Q) we have H(p,x) = R²/2 + 10ϖ_f² + ½|∇C|² − W_P − W_L.
For |Q| < r₁ one uses W_L ≥ c_*²|Q|² = |∇C|². For |Q| > r₁ the function C is constant, and only W_L ≥ 0 is needed. So other zeros of sin²(k_i·Q), even common zeros of all locks, do not harm the inequality.
On {|Q| = r₁} the function C is not differentiable, but at almost all times with |Q(t)| = r₁ the derivative of |Q(t)|² vanishes, and p without the C-term is admissible.
The bound W_L ≥ c_*²|Q|² holds on the full ball |Q| ≤ r₁, because |k_i·Q| ≤ π/2 there.

Whether curves can *profit* from other zeros of the locks is a different question. Lemma 4.6 excludes it: a curve which leaves |Q| < r₁ pays at least ½c_\*(r₁² − ρ_Q²) before and again afterwards, while the possible gain anywhere is at most
S(4) − S(−4) + Cρ_Q² ≤ Cρ_Q², and ρ_Q² ≤ κ^{20}c_\*. It is important that the lower bound with f = −4 holds for all Q and X. It does: ΣA_a(p) ≤ 3.26 + Cκ ≤ 4 for the momentum p above.
For ς = −1 one needs that m_P is even in ϖ. It is.

### (d) The test curves of 4.8

(4.17) is correct. I recomputed H₁ − H_\* = μm_P(ϖ)ε₀[f\* − ΣA_a(p)cos2ψ_a]sin²q, H_\*(p\*) = E, ∇H_\*(p\*) = v₀ = (0, Re, q′), Δ ≥ cμε₀sin²q, |ζ| ≤ Cκ^{−1}με₀sin²q. The Taylor inequality with Hessian ≥ ½, and p·Q′ = (p−p\*)·Q′ (p\* has no V-component), give
p·x′ ≤ p\*·v₀ + μ|Q|² − Δ + 2|ζ|² + 2|Q′|², and 2|ζ|² ≤ Δ because κ^{−2}με₀ is small by (4.8). So the loss is at most 3|Q₀|² for 0 ≤ σ ≤ 1 and zero afterwards. The term −Δ is really needed: it pays for the dependence of A_a on p, whose derivative is of size κ^{−1}.

Transitions: a half crossing ends at distance ≤ 2exp(−c√μϱ_\*/R) from the sheet, and Lemma 4.3(b) closes this gap at the cost of its square. In Lemma 4.7(c) the two half crossings are joined by a straight segment inside Π_{l+1}, where the metric is exactly R|v|. Its excess is
R(|ℓ′e+Δ| − e·(ℓ′e+Δ)) ≤ R|Δ|²/ℓ′ ≤ ℓ^{2/3}/ℓ. The displacements are controlled by Lemma 4.7(a): the part before the first point with |Q|² + sin²q ≤ δ₁² has length ≤ c_\*^{−2}δ₁^{−2} by Lemma 4.3(a). All this is correct.

### (e) The minimal excess functions of 4.9

* *Dependence on X.* W depends on X only through the two phases 2ψ_a, so the functions S_e^± are periodic in X. By Lemma 4.1(c) the periods form a lattice in U; its shortest vectors have length about 0.75/κ and 1.06/κ (up to the factor σ_m between 1 and 1.16). The set of the minima 𝒳 is a translate of this lattice, and a gate contains exactly one of its points.
* *Size.* At the points of 𝒳: S_e^± ≤ ½S(f_e+0.01) + exponentially small. Where Θ ≥ 0.1: S_e^± ≥ ½S(f_e+0.04) − C√μ4^{−n}. The difference is ≥ ½·0.3·0.03 ε₀√μ minus negligible terms. The numbers are right: 2√20/500 = 0.0179 and half its square is 1.6·10^{−4} ≤ 2·10^{−4}; 2·1.63·2·10^{−4} = 6.5·10^{−4} ≤ 10^{−3};
  0.59·0.088 = 0.0519 ≥ 0.042; 0.0045 ≥ 0.004; in Case 1, 3 − 1.4 = 1.6. The splitting is a power of ε because the phases are slow: during a crossing (time ~1/√μ) they move by at most Cκ/√μ ≤ Cκ^{3/4}.
* *No cheaper curve.* The claim in the proof of Lemma 4.8 is the decisive step, and it is correct. Suppose that a curve goes from distance d to distance ½d of the sheet while y moves by more than C₅/μ. Then it can be replaced by a curve with the same y(t) which goes to the sheet at once. The unknown part L°(Q,ẏ) appears with exactly the same value in the lower bound 4.3(c) and in the upper bound 4.3(d), so it cancels.
  The competitor saves cC₅d²/16 and pays Cd². After n = c₈μ/κ halvings the phases have moved by at most 0.006, and the rest of the crossing is worth only √μ4^{−n} with n ≥ cκ^{−1/2}. This excludes waiting for a better phase, at q = π(l+½) or close to the sheet. Moving Q, or going back to Π_l and crossing elsewhere, is excluded by Lemma 4.6.
* *Dependence on e.* Lemma 4.7(b) gives a Hölder bound with exponent ½ and constant 2κ^{−D}. It is correct (take H = |e−e′|^{−1/2} in (a)) and sufficient, because the directions change by C/(κℓ) only.
* *"Strict and uniformly separated".* The note neither claims nor needs non-degenerate minima. It needs only this: on the part of a gate with |Q| ≥ ½ρ_Q or Θ ≥ 0.1, which contains the whole boundary of the gate (1 − cos1 = 0.46), both S_e⁺ and S_e⁻ exceed their values at the centre by c₄ε₀√μ, with c₄ absolute and for all e. This is Lemma 4.8, and it is proved.

### (f) The chain of crossings of 4.10

* *Interior.* Yes. If g_l were in the bad part of G_l, then moving it to g_l° would lower the sum of the two adjacent distances by at least 2c₄ε₀√μ − R|Δ𝔩| − err. Here |Δ𝔩| ≤ (δ_e + C/(κℓ))·C/κ, δ_e ≤ πc₆κε₀√μ, and all other terms have negative powers of ℓ. So the sum decreases, a contradiction.
  Step 2 is needed because a minimal curve might cross the section q = π(l+½) several times. It shows that all these points lie within ¼ρ_Q of g_l, hence inside the gate. Then Step 3 shows that the broken curve is minimal among all nearby curves, and by Lemma 4.2 it is a smooth orbit without corners.
* *Errors do not add up.* Each comparison moves one point and changes only the two adjacent arcs. The points X_l° are chosen near prescribed points, and the directions α_l are prescribed; they are not computed recursively from the orbit. So |e_l − e(α_l)| ≤ C/(κℓ) for every l, independently of N₀. (4.20) is an estimate on each arc separately.
* *Change of direction.* α_l = lδ_e, δ_e = π/N₀. The first arc has the direction e₀ + O(1/(κℓ)), the last one e(π−δ_e) + O(1/(κℓ)) = −e₀ + O(κ). By (4.20) p_U follows Re_l up to κ⁶. So the change by π is reached up to O(κ).
* *Time.* N₀ ≤ κ^{−β−12}, the length of an arc is ≤ 3ℓ, |x′| ≥ R/4. So σ₁ ≤ 192N₀ℓ ≤ κ^{−(β+M₁+13)}, and κ^{−1} ≤ ε^{−80}. Hence T ≤ ε^{−M} with M = 80(β+M₁+13)+3, which is linear in B and so ≤ C₁e^{20a}. (With the choices of (a), which are not optimized, M = 23360B + 4403.)

### (g) Attempts to break the construction

* *Sheets.* On {Q = 0, q = πj, p_V = 0, ϖ = 0} the exact solutions are p_U = const, X = X₀ + p_Uσ. The Jacobi metric gives the same. The excess E_e vanishes exactly for the straight lines with direction e. Consistent.
* *b = 0.* Then W does not depend on X, p_U is an exact integral, and there is no drift. The proof fails exactly where it must: the gain in Lemma 4.8 is proportional to ε₀, so Step 1 has no positive term, and N₀ would be infinite.
* *One coupling only.* Then p_U moves only along the projection of Y₁ to U, and no motion along the circle is possible. The proof fails here, too: 𝒳 consists of lines and the gates are unbounded. Two couplings which span U are really used (Lemma 4.1(c)).
* *Integrals.* The motion of J stays in J⁰ + ℍ, so all linear integrals are respected. |p_U| = R at both ends is what the energy demands. J₄ changes from 1 + r to 1 − r with r = 0.043…0.050 (depending on B).
* *Known stability bounds.* With about 5m ~ log(1/ε) degrees of freedom the finite dimensional Nekhoroshev bounds exp(cμ^{−1/(2n)}) are bounded for fixed B. No contradiction. There is also none with Theorem 1 of the note: M grows here like B, while Corollary 1.1 for the width a′ (e^{a′} = B^{1/20}) gives stability only for M < 2N+4 with N < B^{1/20}/(6√5).
* *Fast phases.* If κ is not small compared with √μ, then the statement of Lemma 4.8 need not hold: in the model of Section 5 it fails numerically for κ = 1.6√μ, because the phases move during the crossing. The proof needs more, namely κ small compared with μ (then 4^{−n} is negligible). The construction has μ/κ ≥ κ^{−1/2}.
* *Numerical models.* A model with 4 degrees of freedom, and the reduced Hamiltonian of the note itself for B = 2, m = 4 (20 degrees of freedom) with larger μ, ε₀ and locks: in both cases the chain of 4.10 was computed as one orbit without corners which turns by π (Section 5; that these orbits are minimal was not tested).

## 3. Line by line

I re-derived every displayed formula and every inequality of Section 4. Here are the steps where something had to be computed.

**4.1.** (x−1)³ divides all polynomials and the frequencies are affine in n, so all vectors are in 𝓡. The two blocks of (x−1)³(Bx⁵−1) do not overlap, so |k_i|₁ = 8 + 8B. (Im z)² = ½|z|² − ¼(z²+z̄²). Every monomial of P contains exactly one odd frequency ≥ 9, which gives (B,m), and the terms inside W_{B,m} have different exponents.
So all coefficients are ≤ |λ|. The lowest degree is 2 + 16 = 18. (Λ+Z₄)∘Φ^{−1} = H_λ − R₆∘Φ^{−1}, so F = (P−R₆)∘Φ^{−1} starts with degree 6. Coefficients: (4|χ|)^k·C(j+k−1,k) ≤ 2^{j−1}(8|χ|)^k.

**4.2.** dθ/dσ = −(λε²)^{−1}(ν² + 2λM − λI_ν + ∂_IP) gives dϑ/dσ = J − ∂_JW; dJ/dσ = ∂_θP/(λε⁴) = ∂_ϑW. The phases satisfy k·ϑ = k·θ since k is orthogonal to (1) and (ν²). Powers of ε: 2+16−4 = 14, coupling 16, locks 2+16(B+1)−4 = 16B+14. The other switch modes vanish on the invariant space and enter quadratically. Correct for both signs of λ.

**Lemma 4.1.** (a) The recurrence (S−1)³(BS⁵−1)x = 0 has order 8; quadratic polynomials and E_y give 3 + 5 dimensions; 1 is not a root of Bx⁵−1. (b) log(8(B+1))/log B is largest for B = 2: 4.585 ≤ 4.6. (c) Gram matrix (20, −15; −15, 20), eigenvalues 5 and 35.

**4.5.** J⁰ ⊥ ℍ gives (4.9); |k_P|² = 20 gives the pairing. (W2): the support of k_i has 9 consecutive indices in at most 3 blocks, so J⁰ varies by a factor ≤ B²; two derivatives cost at most C_B(J⁰)^{−2}, and |k_i|₁ ≥ 24. (W3): sin²t ≤ t², so W_L ≤ μ|Q|² for all Q. (W4): J⁰ ≥ κ and Υ ≥ ¼. A_a(Re) is in [(15/16)⁸, (17/16)⁸] = [0.597, 1.624].

**(4.12), Lemma 4.3.** (a) √(R²+2w) ≥ R + cw. (b) On the straight path W ≤ Cμδ² and |v|² ≤ 1 + 2δ², and the displacement of X is exactly e. (c) p = (1+τ)p° has ϖ = 0; φ_Q grows by ≤ Cτ and W_P ≥ ½4^{−8}μsin²q. (d) φ_Q(p_⊥) + 10ϖ² ≤ E + Cμsin²q, convexity at p°, |∇φ_Q(p°)| in [R/4, 3R], then the maximum of −c|v°|ϖ² + ϖq̇. All constants are absolute, and (c), (d) hold for all Q.

**(4.13), (4.14).** The left side of (4.13) increases in ϖ and the right side decreases. dS/df = (ε₀√μ/√10)(1+O(μ+ε₀)), and 1/√10 = 0.316 is in (0.3, 0.35).

**Lemma 4.5.** See (d). q′ ≥ 20ϖ because m_P′ ≤ 0. p*·v₀ = R² + ϖq′, so the excess is ≤ ∫ϖdq + 3|Q₀|² ≤ ½S(f*) + 3|Q₀|². For S⁻ the curve is defined for σ ≤ 0 and has the right orientation. (4.16): 2·1.63 ≤ 4 − 10^{−3}.

**Lemma 4.6.** 2dist(h,[h₁,h₂]) + 2C(Q(x)) ≤ S(4) − S(−4) + C₃ρ_Q² + c_\*ρ_Q², so min(|Q|,r₁)² ≤ Cρ_Q²/c_\* ≤ Cκ^{20}. An excursion of q by 0.1 beyond a zero of sin q costs at least c√μ, which is much more than Cρ_Q².

**Lemma 4.7.** (a) δ₁² = 2c_*^{−2}/H; the first point with |Q|²+sin²q ≤ δ₁² is near Π_{l+1} and not near Π_l by Lemma 4.6. (b) and (c): see (e), (d) and F1.

**Lemma 4.8.** See (e). The curve γ depends on δ′, but all bounds are uniform, so δ′ → 0 is allowed. Lemma 4.4 is applied on [0,t*] only, where the condition on the phases holds, and E_e ≥ 0 is used for the rest.

**4.10.** The covering radius of 𝒳 is ≤ C/κ. In a gate |X − X_l°| ≤ 0.37/κ. Lemma 4.7(c) is applied to the four pairs (g_{l−1},g_l), (g_l,g_{l+1}), (g_{l−1},g_l°), (g_l°,g_{l+1}), and 4.7(b) to changes of direction ≤ C/(κℓ) ≤ κ^{2D}. 1−cosφ < 0.1 gives |φ| < 0.4511 < ½.
Step 3: the set of points of γ̂ on the section is compact and lies in the relative interior of G_l, so every nearby curve crosses the section inside G_l.

**4.11.** p̂ = Re_l + ϖ_{−4}k_P is in D_x. H(p̂) ≤ H(p) and Hessian ≥ ½ give (p−p̂)·x′ ≥ ¼|p−p̂|². The integral of p̂·x′ is Re_l·ΔX + S(−4). sup h ≤ (Cκ^{20})^{1/3} ≤ κ⁶. J_ν/J_ν⁰ = 1 + y_c + O(κ⁵). |y*|² = 1 − 1/5 − 1/10 − 1/14 = 22/35, y₁ ≥ (22/35·3/4)^{1/2} = 0.6866, 2R·0.68 = 0.085.
Decay: B^{−j} ≤ B·B^{−ν/10} for ν ≤ 10j+10, so |w_ν| ≤ 2√B ε B^{−ν/20}, and B^{1/20} = e^{a′} > e^a. For λ > 0 the orbit is run backwards. ||u₄|² − |w₄|²| ≤ C(a)ε⁴. So (0.5) holds with 1/20 for small ε.

**4.12.** With z = ϵ^{−1/2}w and after division by ϵ one gets Pöschel's form (6) with A = −λId, S = λ(ΣI)², ϵF = ϵ^{−2}P(√ϵ z) = O(ϵ⁷). Assumptions A(1) (p = 1, α_k = k²), A(2) (q = 0), A(3), A(4) and B (T₀ = 2π) hold.

## 4. The most dangerous points, and why they are harmless

* *The potential depends on the momenta, with |∂_pA_a| ~ 1/κ.* This is controlled in Lemma 4.4 (the shift of p is ≤ κ²), in Lemma 4.5 (the term Δ), in Lemma 4.8 (L° contains W_L exactly) and in 4.11 (p_U is close to Re_l up to κ⁶, so J/J⁰ stays in [½, 2]).
* *Gaps between resonances.* There are none: W and its first derivatives vanish on the sheets, which are filled by exact straight solutions for all directions e.
* *Exponentially small splitting.* It is avoided because κ ≪ μ ≪ √μ. The argument is by inequalities; there is no averaging and no expansion with an uncontrolled remainder.
* *Transversality of homoclinic orbits.* It is not assumed; the uniform gap of Lemma 4.8 replaces it.

## 5. Tests (evidence, not proof)

The scripts are in the folder `checks` (names that begin with `audit2-`).

1. `check_linalg.py`, exact arithmetic for (B,m) = (2,4), (3,4), (2,8), (5,4), (4,8): the vectors are in 𝓡, Lemma 4.1(a), (c), dimensions, det Γ ≥ 1, bounds of the eigenvalues, |y*|² = y₁* = 22/35, switch frequencies distinct for i < 60. All correct.
2. `check_reduction.py`: the complex equations of Λ+Z₄+P (B = 2, m = 4) against (4.6)/(4.7) for λ = 0.7 and λ = −1.3. Agreement up to 10^{−22}.
3. `parameters.py`: see (a).
4. `tg3.py`: random points in the true geometry (true k_i, Y_a, J⁰), half of them with |Q| up to 6, for (B,m) = (2,4), (3,4), (2,8) (20000, 20000, 10000 points): (4.12), Lemma 4.3(a), (c), (d), H(p,x) ≤ E in Lemma 4.4, (4.17). All inequalities hold at all points.
   Here the truncation is narrower than in the note and the locks are so weak that |∂_p²W_L| < 0.45 holds for all p by an explicit bound; so (W3) is satisfied and L(x,v) is computed reliably (every sample converged). (My first version, `true_geometry.py` alone, used stronger locks which violate (W3); many samples failed there, and these runs are not used.)
5. `lemma44_curves.py`, called from `tg3.py`: Lemma 4.4 on 3000 random polygonal curves with |Q| up to 4: excess/(right side) ≥ 1.05. For nearly optimal curves the bound is sharp up to the 10^{−3} in its hypothesis. In Lemma 4.3(b) the excess is ≤ 0.03δ².
6. `toy.py`, `toy_excess.py`, `toy_theta.py`, `toy_theta_grid.py`: model with 4 degrees of freedom (Q, X₁, X₂, q), where all coefficients depend on the momenta (R = 0.5, μ = 0.1, ε₀ = 0.2). S_e^± were computed by a boundary value problem.
   If the phases are slow, the minimum is near 2ψ_a = π mod 2π and the amplitude is ~ε₀√μ. On the curve Θ = 0.1 (32 points, 4 directions e) the smallest value of (S_e^±(g) − S_e^±(g°))/(ε₀√μ) is −0.003, 0.003, 0.006, 0.008, 0.009, 0.0095 for κ/√μ = 1.6, 1.1, 0.6, 0.3, 0.16, 0.06.
   On a full grid of 32×32 phases (κ/√μ = 1.6, 0.6, 0.16; two directions e) the smallest gap grows with Θ (for Θ ≥ 1 it is at least 0.076), so the curve Θ = 0.1 is the critical place.
   So in the model the statement of Lemma 4.8 *fails* when the phases are fast (they move during the crossing, and this shifts the minimum), and it holds with a limit near 0.01 when they are slow. This is no objection to the note: there κ/√μ ≤ κ^{3/4}, the proof uses exactly this, and the constant claimed is 0.004.
7. `direct_min.py`, `direct_min2.py`: a hostile test of Lemma 4.8 in the same model. The excess was minimized directly over all discrete curves, for 150 points g (S⁺ and S⁻, three values of κ), each from 12 starting curves: direct crossing, waiting for a better phase at q = π(l+½) or close to the sheet,
   detours to other zeros of the lock, return to the other sheet, large random curves. No start gave a cheaper curve than the direct crossing. The minimum agrees with the boundary value problem up to the error of the mesh, which decreases like h² (1.7·10^{−4}, 4.2·10^{−5}, 1.1·10^{−5}).
8. `toy_additivity.py`: Lemma 4.7(c) in this model (κ = 0.5) for random g, g′ and ℓ′ = 50…800: the defect is ≤ 6·10^{−6} (error of the mesh), while S⁺+S⁻ ≈ 0.15.
9. `toy_chain.py`: the chain of 4.10 in this model (κ = 0.5) with N₀ = 700, ℓ = 5000, as one boundary value problem on {H = E} without corners. The direction of p_U turns by 3.137, p₁ goes from +R to −R, and all crossings are inside the gates.
10. `true_chain.py`, `true_chain_big.py`: the same for the reduced Hamiltonian of the note itself, B = 2, m = 4, R = 1/16 (20 degrees of freedom), with μ = 2·10^{−4}, ε₀ = 0.2, relative lock strength 10^{−4}, ℓ = 2·10⁵, N₀ = 2400, δ_e = π/2400. The result is one orbit of the discretized system without corners:
   the direction of p_U turns monotonically from 0 to 3.1403, J₄ goes from 1.04293 to 0.95707 (difference 0.0859 = 2R·0.687), all crossings are inside the gates (max|φ_a| = 0.33, maxΘ = 0.097), |p_V| ≤ 8.4·10^{−4}, J/J⁰ is in [0.954, 1.045]. `true_chain_conv.py`: when the steps are halved twice, the phases at the crossings change by 7·10^{−5} and 4·10^{−5}.
11. Control with ε₀ = 0 in both models (`toy_control2.py`, `true_chain.py`): p_U is constant up to round-off, and the orbit misses the gates by far.

In the tests 9 and 10 the orbits have the properties which are stated in 4.10 and 4.11 (one orbit on {H = E}, no corners, crossings inside the gates, turn by π). They were computed as solutions of the equations of motion; that they are minimal was not tested.

Two observations in the 4-dimensional model look like contradictions and are none. (i) S⁺(g°) is slightly larger than ½S(f_e) when A_a depends on p_V. This is the ζ-term of Lemma 4.5. In the note its relative size is at most Cμε₀κ^{−2}, which is tiny. In the model |∂_pA_a| ~ 1 and με₀ = 0.02, so it is visible there. (ii) S⁻(g) for small |Q₀| can be slightly smaller than S⁻(g°). Lemma 4.8 claims the gap only for |Q₀| ≥ ½ρ_Q or Θ ≥ 0.1.

The parameters of the note itself (m ≥ 1024, κ ≤ 2^{−1024}) are out of reach of any computation, so the tests 4–11 test the structure and the formulas, not the regime.

## 6. Sources and limits of this audit

* Read: the whole note once, Section 4 four times line by line. J. Pöschel, "On Nekhoroshev estimates for a nonlinear Schrödinger equation and a theorem by Bambusi", Nonlinearity 12 (1999), doi:10.1088/0951-7715/12/6/310, in the text version of the journal page returned by a web search on 30 December 2026: Remark 3, the set-up (6), Assumptions A and B, Lemmas 3.1 and 3.4.
* Standard facts used without a reference: existence and regularity of minimizers for smooth, strongly convex, complete Finsler metrics (Hopf–Rinow, Euler–Lagrange).
* From Section 1 of the note I used Lemma 1.1, (1.1) and (1.2) (part of the other referee). What Section 4 needs from them: Φ is the time one map of one χ in P₂, Φ − id is cubic in H¹ and in the norm |·|_a, and Φ maps solutions of Λ+Z₄+P to solutions of H_λ+F. I checked this.
* Not checked: Sections 1–3 otherwise, the statements on scope in Section 5, and the literature in Section 6 of the note.
