*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026, that had no part in writing the paper; it wrote `AUDIT-COMPLEMENTED-SUBSPACES-H-INFINITY-A.md`, whose second proofs are printed in Section 3 of the paper, and `AUDIT-NORM-ONE-PROJECTIONS-AND-MULTIPLIERS-A.md`, in which it found Theorem D, before. No human has checked the paper or this report. The object is the paper `papers/p021-projections-of-norm-one-h-infinity.tex` in the version before the corrections (33 pages, sha256 of the .tex `7dfd353893d99f81cfe0592cd2fed208c6affc87c66c5b9f1c31232e0e132a62`); line numbers refer to that version. The part of this auditor: Theorem A, Corollaries 1 and 2 and Sections 4 and 5 line by line, the other sections as a reader. Its findings W1, W2 and W4 and its three optional additions are carried out, some of them in other words; Remark 4.7 of the paper refers to its second derivations in Section 5. The programs are in `checks/paper-projections-of-norm-one-2/`. sha256 of the original report: `5a73cb19ad932225a3c89c936308f6e11822bf5cc589f0517c71af85dbf0db7b`.*

# Audit of the paper "Projections of norm one in H^∞ and Bourgain's conjecture on its complemented subspaces"

**Auditor 2 of 4.** My part, line by line: Sections 4 and 5, Theorem A, Corollaries 1 and 2. Everything else: as a reader.

**Object.** `p021-projections-of-norm-one-h-infinity.tex`, 1249 lines, sha256 `7dfd353893d99f81cfe0592cd2fed208c6affc87c66c5b9f1c31232e0e132a62`; PDF, 33 pages, sha256 `c13378b00767656149ff3ff2d431e9399a1fecf21d0dddaa60fa0a1d3550953d`. "Line n" is line n of this .tex.

**Auditor, date.** An AI agent (Grok Bot using Grok Build), 31 December 2026. I had no part in writing the paper or the notes. Earlier I audited the first note (it contains Theorem B) and Sections 0 to 3 of the second note. I opened the third note, the supplement and their audits only after two complete passes through my part. This is not a check by a human.

## 1. Verdict

**The paper as a whole: VALID.** **My part: VALID**, for every numbered statement. I found no error, no gap, no circle in the logic, no constant that is used before it is chosen, and no sentence that claims more than is proved. The findings W1, W2, W4 in Section 2 are matters of wording; no proof depends on them.

| Statement | Lines | Verdict | Remarks |
|---|---|---|---|
| Section 4.1: N(r), 𝒦 versus 𝒦\~, property (R) | 486–499 | VALID | W1, W4 (wording) |
| Proposition 4.1 | 501–503, 621–631 | VALID | |
| Corollary 4.2, strip example | 507–515 | VALID | "three" is sharp |
| Reduction, (4.1) | 520–524 | VALID | |
| Lemma 4.3 | 526–572 | VALID | W2; second derivation in Section 5 |
| Lemma 4.4 | 574–583 | VALID | W2 |
| Lemma 4.5 (new) | 587–619 | VALID | second derivation in Section 5 |
| Remark 4.6 (bidisc) | 633–635 | VALID | |
| Theorem 5.1 (new form) | 641–816 | VALID | |
| Lemma 5.2, facts (1)–(3), (5.1), (5.2) | 649–686 | VALID | |
| Lemma 5.3 | 692–710 | VALID | |
| Lemma 5.4 | 715–781 | VALID | |
| Lemma 5.5 | 785–795 | VALID | |
| Fibres, Lemma 5.6, "X is 1-injective" | 797–816 | VALID | |
| Theorem A, range; (5.7) | 102–109, 818–829 | VALID | |
| Theorem A, kernel | 108, 1022 | VALID | no circle, see 3 (f) |
| Corollary 1 | 113–115, 831–836 | VALID | |
| Corollary 2 (new proof) | 117–119, 838–849 | VALID | two of its assertions rest on a preprint, see 3 (e) |
| Remark 5.7 | 851–853 | VALID | I checked the appendix named there |
| Theorem B, Lemmas 3.1–3.3 | 123–125, 250–482 | VALID | reader; re-derived |
| Theorem C, Lemmas 6.1, 6.3, 6.4, Propositions 6.2, 6.5 | 129–145, 855–1019 | VALID | reader; re-derived |
| Section 7 (examples) | 1024–1055 | VALID | reader; re-derived |
| Theorem D, Remark 8.1 | 151–156, 1056–1113 | VALID | reader; re-derived |
| Sections 1, 2, 9, Provenance | | nothing wrong found | read only |

Quoted theorems were taken as quoted (list in Section 8).

## 2. Findings

All findings are cosmetic.

**W1. Line 496 (Section 4.1), used in lines 626–630.** The text shows that N(r) is the same measure on 𝕋, on 𝒦 and on 𝒦\~. The application of Lemma 4.5 also needs that the norms ‖g‖ and ‖Im g‖ are the same. This is true, because they are the masses of N(g) for the Lipschitz functions N(x) = |x| and N(x) = |Im x|, but it is not said. *Add:* "In particular the norm ‖r‖ and, for a vector r of complex measures, the norm ‖Im r‖ do not depend on the point of view: they are the masses of the measures N(r) for N(x) = |x| and for N(x) = |Im x|."

**W2. Lines 527 and 575 (Lemmas 4.3, 4.4).** Lemma 4.3 does not say on what C_δ depends, and Lemma 4.4 uses the letter without a reference. It is important that C_δ does not depend on g and h. *Write* in Lemma 4.3 "a number C_δ, which depends only on δ and N," and in Lemma 4.4 "let C_δ be the number in Lemma 4.3".

**W3.** No finding. In my notes this was a doubt about the form in which Marshall's theorem is quoted (line 1015); the quotation is right (Section 8).

**W4. Line 486.** "C(L) is the dual of a Banach space" should be "is, isometrically, the dual of a Banach space".

**Optional additions** (three places where I had to stop as a reader):

- before Lemma 4.5, why it is stated for complex g although (R) concerns real measures: H¹_0 contains no real function ≠ 0, so real annihilating measures on 𝒦 have to be approximated by functions with small imaginary parts;
- after Theorem 5.1, where (R) is used: only in Lemma 5.3 and, through Corollary 4.2, for the fibres in Section 5.6;
- in Section 7.1, the example of the third note (Remark 1.8 (3) there) in which a two-point fibre and degenerate points occur. Without it one may ask whether Lemma 5.3 and the case 𝖽 = 2 of Lemma 5.6 are needed. They are.

## 3. The main points

**(a) Sections 4.1 and 4.2 up to the Reduction.**

- *N(r) is well defined.* If βρ = β'ρ', write ρ = fσ, ρ' = f'σ with σ = ρ+ρ'. Then βf = β'f' σ-a.e., and N(β)f = N(βf) = N(β'f') = N(β')f' by homogeneity. The Lipschitz bound follows with a common ρ. If the r_j are normal, N(r) is normal, because N(r) ≪ Σ|r_j| and `C(L)_*` is a closed C(L)-module.
- *𝒦 versus 𝒦\~.* For continuous β the embedding ι : C(𝒦) → C(𝒦\~) is a \*-homomorphism, so N(ι(β)) = ι(N(β)). The general case follows by density in L¹(ρ) and the Lipschitz bound. The functions (4.1) are Lipschitz, so this is enough for the proof.
- *Reduction.* Correct: Stone–Weierstrass on the sphere, odd part, homogenisation with powers of |x|². The error is at most sup_{|x|=1}|N−N'|·‖r‖. The exponent 2k is even, so N(z) = p(z)/(z·z)^k is single-valued. Here "odd" enters, and it cannot be omitted: for N(t) = |t| and the two measures of the strip example, N(ν₁−ν₂) = ν₁+ν₂.

**(b) Lemmas 4.3 and 4.4.**

- *Order of the constants:* χ is fixed; then A = A(N,χ,d); C₁ from C₁c₁ ≥ A+A²/(4δ); C₃ = C₃(C₁,A,δ); C₂ = max(4C₃,C₁); last C_δ. The number A does not depend on C₁, so there is no circle.
- *(iii), (iv)* hold as stated; (iv) is exact.
- *(v)* holds. The decisive point is D_y²𝖿(𝐧,·) = 0, because 𝖿 is homogeneous of degree 1 in y. In exact terms (Section 5) the cross term is at most 5|α||a'|/|z|, and the a'a'-part is ≥ −|a'|²/(2|y|).
- *Absorption:* first the |α|²-terms by C₁, then the cross term by δℒ(|z|) at the cost of |a'|²/|z| ≤ |a'|²/|y|, then all |a'|²-terms by C₂. Outside of U the same argument works.
- *Points with y = 0:* the three cases are complete. (a = 0. Or a is not a complex multiple of a real vector: then y ≠ 0 for λ ≠ 0, and one point is removable for a continuous function. Or a is real.) For real a and smooth G the Laplacian of |Im λ|·G is 2G dt on the real axis plus a bounded function; so C₂ ≥ C₁ ≥ C₁H is what is needed. A point z = 0 is a single λ and is removable.
- *Lemma 4.4:* u is defined for |w| < 2, so it is continuous up to |h| = 1. The limit ϱ → 1 is generalised dominated convergence, because g(ϱ·) → g in L¹. The value at 0 is u(0,h(0)) = 0.

**(c) Lemma 4.5 and its two applications.** All steps are correct:

- L has a base of clopen sets, so disjoint compact sets E_i lie in disjoint clopen sets W_i, on which h varies by at most 2ε.
- The density is meant in σ(M(L),C(L)), and M(L) = C(L)\* is the bidual of `C(L)_*`. In the Hahn–Banach argument a real φ is enough because all measures are positive. The supremum over the normal probability measures on W_i is max φ, because every non-empty clopen set W' carries one (`C(L)_*` separates the points of C(L), and |ω| restricted to W' is normal).
- One index set: there are n+1 nets, so the product of the directed sets does it.
- The dual of (`C(L)_*`/ℰ)^d is 𝒜^d. So Mazur's theorem is applied in the right space, and convex combinations of the *tuples* keep l_i ≥ 0, the carrier W_i, the mass ρ_i(L) and the bound of e.
- Because the carriers are disjoint, ‖Σb_il_i‖ = Σ|b_i|ρ_i(L) = ‖Σb_iρ_i‖ exactly, and the same holds for the imaginary parts. This is the point of the discretisation: norms are not weak\* continuous, but here nothing is lost.
- The constants C depend on N, d, δ, C_δ, ‖g‖ only. So C_δ and δ are the same before and after the transfer.
- *First application* (L¹(𝕋) → M(𝒦)): ℰ = H¹_0, 𝒜 = H^∞, and (4.4) on ℰ^d is Lemma 4.4.
- *Second application* (M(𝒦) → M(𝒦\~)): ℰ is the annihilator of H^∞ in M(𝒦), and 𝒜 is the weak\* closure of H^∞. **(4.4) is available there:** it is needed for all h in the unit ball of (H^∞)\*\*. Goldstine's theorem gives a net h_γ → h in the unit ball of H^∞; (4.5) holds for (g,h_γ); and N(Re g) is a fixed element of M(𝒦), so the left side converges.

A remark on the design: a transfer which uses only real measures is impossible. L¹(𝕋) contains no real annihilating measure ≠ 0, but M(𝒦) does. The term C_δ‖Im g‖ is what makes the passage possible.

**(d) Section 5.** Of 𝒜 one uses: it is an algebra with 1; it is weak\* closed (only for T' in line 816); and (R) (only in Lemma 5.3 and Corollary 4.2). No further property of H^∞ is used silently.

- *Lemma 5.2.* Chains have lower bounds, because the norm is weak\* lower semicontinuous. Minimality gives φ² = φ, and τ = id for contractions τ of Y which fix X. The extension of P exists because C(L) is 1-injective.
- *Facts (1)–(3).* (1): δ_s is an extreme point, and the equality passes from ν_s-a.e. to the support by continuity. (2), (3): correct; π is well defined and continuous because C(S) separates the points of S. (5.1) for Borel k follows from |ν_μ| ≤ ν_{|μ|} and π(ν_{|μ|}) = |μ|.
- *Lemma 5.3.* Re and Im of G₁, G₂ annihilate 𝒜, because h^♯ = 0 on S_deg. The function N(w₁,w₂) = w₁ψ(w₂/w₁) is continuous on ℝ⁴, odd and homogeneous. The density of N(G₁,G₂) is w'ē ψ(m').
- *Lemma 5.4.* Chosen before n and ε: q, g₀, μ, λ, (f_i), F, τ, m₁, s', σ_+, t, u₀. Then n and ε are given, then r is chosen, then i. The result is ‖a‖‖b‖ ≤ ‖f‖‖u‖‖m₁‖²‖q‖(3t(u₀)+1) and c = s'(u₀) ≠ 0, both independent of n and ε. I checked in particular: s₀ ≠ 0 (the integral is 1+z−z̄); (ii) with the character c+j ↦ c; q²m₁² ∈ ℐ; the estimate Q_w(ζ) ≤ 4P_w(v); (5.5); 𝒲_x(η) = η̄V_n(xη̄) for |η| = 1; and ζϰ(ζ)h_w(ζ)^i ∈ A(𝔻), so that the integrals which are added vanish.
- *Lemma 5.5.* (a) uses that ℐ_q is a C\*-algebra, and |q−t_nq| ≤ 1/(2√n). (b) uses commutativity. (c) splits μ into its parts on O, on Z₀∖O and on the rest, and the rest is carried by S_deg.
- *Lemma 5.6 and the end.* The fibres have at most two points, because the supports L_s are disjoint. Subspaces of ℓ^∞\_2 are isometric to ℓ^∞\_𝖽. p is a closed map. Only PT' is used, so P need not be weak\* continuous.
- *The alternative* is exact. If the A_n do not factor uniformly, X is 1-injective, hence isometric to C(S'). If they do, X ≅ H^∞ by Theorem B. Both cannot hold, because H^∞ is not injective (the averaging argument is correct); this includes finite dimension. In infinite dimension X ≅ ℓ^∞ by Lindenstrauss.

**(e) Corollaries 1 and 2.**

- *Corollary 1.* S₀(Qf) = Qf uses that S₀ is weak\* continuous and that the mean is invariant. Correct. The operator f ↦ ψ·(f∘φ) is weak\* continuous by the argument given.
- *Corollary 2.* QJ = id, so JQ is a projection of norm one of (H^∞)\*\* onto J(X\*\*), and Theorem 5.1 applies. *Case 1:* local reflexivity for X\* gives a weak\* continuous b' with b' = b on a(A_n); local reflexivity for X, with the finitely many x_i\* of b', gives a'. Then b'a' = b'a = ba. The order (first b', then a') is right. *Case 2:* P_jπ₀JT₁ extends T, and its norm is ≤ ‖P_j‖.
- *From Kania–Lewicki* (arXiv:2610.14121v2, 25 November 2026, Theorem A, p. 1: "Every complex (1+)-injective Banach space is 1-injective") one uses only: "X is 1-injective" if dim X = ∞, and "the infimum is attained". The dichotomy X ≅ H^∞ or X ≅ ℓ^∞ or X = ℓ^∞\_n (isometrically) does not depend on the preprint. By Remark 5.7 even the two assertions do not depend on it; I re-derived the appendix of the supplement to which the remark refers, and it is correct.

**(f) The kernel in Theorem A.** It is Theorem C (g), first sentence: apply Theorem C (f), first sentence, to I−P; its complement P satisfies ‖P‖ = 1 < 1+‖I−P‖ if P ≠ I. The chain is: (f) ← (P) and (e) ← (b), F. and M. Riesz, Marshall ← Lemma 6.1, Proposition 6.2, Theorem B ← Sections 2 and 3. Nothing from Sections 4 and 5 is used. The second sentence of (f) and the statement on involutions use the range part of Theorem A, but the kernel does not need them. **No circle.**

**(g) Attempts to break Theorem A.** None succeeded. For the examples in the table except the last row I computed S, e, ν_s, ℳ and h^♯ and compared them with the proof.

| Projection | What happens in the proof | Case |
|---|---|---|
| Pf = f(a)1 | S is one point, ℳ = ℂ | (ii), ℓ^∞\_1; kernel ≅ H^∞ |
| Pf = f'(0)z | e = z, ν = m, h^♯ = 0: the only point is degenerate | (ii), ℓ^∞\_1 |
| (f(z)+f(−z))/2, averages over finite groups | ν_s is the mean over an orbit, e = 1, ℳ ≅ H^∞ not self-adjoint | (i) |
| (f(z)−f(−z))/2 | e = z; if zk(z²) is the odd part of h, then h^♯ = s·k(s) with s = z² | (i) |
| conditional expectation for an inner function θ, and its weighted form (1.1) | e = 1, or e = F | (i), isometric to H^∞ |
| χ₁(f)((1+z)/2)²+χ₋₁(f)((1−z)/2)² (disjoint peak sets) | S has two points in different fibres | (ii), ℓ^∞\_2 |
| the ℓ^∞-version, Section 7.1 (2) | ℳ self-adjoint | (ii) |
| half-strip, two oscillating functions | one fibre with two points, both degenerate, ℳ = ℂ1 | (ii), ℓ^∞\_2 |
| F₁·LIM(f∘γⁿ)+χ₋₁(f)F₂ with n → ∞, γ hyperbolic with attracting point 1, F₁ = ((1+z)/2)², F₂ = ((1−z)/2)² | a non-self-adjoint part and an isolated point | (i), ≅ X_γ⊕ℂ ≅ H^∞ |
| Corollary 1: parabolic, hyperbolic automorphisms; all translations; multiplication by an inner ψ ≠ 1 | periodic functions; H^∞ of an annulus; constants; {0} | as claimed |

On H^∞(𝔻²) property (R), Corollary 4.2 and Theorem A fail; Remark 4.6 is right. The algebra {f ∈ H^∞ : f'(0) = 0} does not have (R) either: r₁ = Re ζ and r₂ = Im ζ annihilate it, but Re(ζ³) = N(r₁,r₂) does not. So (R) is a genuine restriction, and the paper is right not to claim Theorem 5.1 for all algebras.

## 4. Constants

| Statement | Constant | Depends on |
|---|---|---|
| Lemma 4.3 | C_δ (via A, C₁, C₃, C₂) | N, χ, d, δ |
| Lemma 4.4 | the same C_δ | not on g, h |
| Lemma 4.5 | C_δ, δ unchanged; auxiliary C | N, d, δ, C_δ, ‖g‖; not on ε, n |
| Lemma 5.4 | ‖f‖‖u‖‖m₁‖²‖q‖(3t(u₀)+1)/∣s'(u₀)∣ | P and the fixed choices; not on n, ε. No bound in terms of ‖P‖ is claimed |
| Lemma 5.6 | M; norms 1 and 1+ε | M on E, ε |
| Corollary 2, case 1 | at most 12 times the constant for X\*\* | factor 3 from (U5), 2·2 from local reflexivity |
| Lemma 3.2 | K, c | k, n₀, C, ϰ, ε; not on S, 𝒢 |
| Lemma 3.3 | M₀ | C, η only |
| Theorem B | C₁ = max(1, 6C_WC), then ε₀(C₁,γ), then K_r, M_r | in this order |
| Proposition 6.2 | c₀ and the bound 6 | c₀ on T, A, φ, fixed before k; ε, j, N, O, w, n after k |

Theorem A does not claim a bound for the constant of the isomorphism X ≅ H^∞, and the proof gives none.

## 5. Second derivations of the two most critical steps

### 5.1 Lemma 4.3, with one constant instead of three

Let y ≠ 0, s = |y|, 𝐧 = y/s, x = t𝐧+R𝐞 with a unit vector 𝐞 ⊥ 𝐧, r = |z|; so r² = R²+s²+t². Everything is invariant under real rotations. Write a = α𝐧+a₂𝐞+a'' and a' = a₂𝐞+a''. The Levi form of 𝗏 is

ℒ(𝗏;a) = v₁₁|α|² + 2Re(v₁₂αā₂) + v₂₂|a₂|² + v₃₃|a''|²,

where

- v₁₁ = 2sR⁴/r⁶ and |v₁₂|² = R⁶[(R²+5s²+t²)²+16s²t²]/(4r¹²),
- ½+s·v₂₂ = (3R⁶+10R⁴s²+6R⁴t²+15R²s⁴+18R²s²t²+3R²t⁴)/(4r⁶) ≥ 0,
- ½+s·v₃₃ = (R⁴+5R²s²+R²t²)/(4r⁴) ≥ 0.

Since 25r⁴−(R²+5s²+t²)²−16s²t² = 24R⁴+40R²s²+48R²t²+24s²t²+24t⁴ ≥ 0, we have |v₁₂|² ≤ 25R⁶/(4r⁸) ≤ (25/(8s))v₁₁. So 2|v₁₂||α||a₂| ≤ ½v₁₁|α|²+(25/(4s))|a₂|². With ℒ(|y|;a) = |a'|²/(4s) this gives

**ℒ(𝗏+28|y|; a) ≥ |y|R⁴|α|²/|z|⁶ + |a'|²/(4|y|) ≥ 0.**

On U we have |y|, R ≥ (√3/4)|z|, and the right side is ≥ c₂|a|²/|z| with c₂ = (√3/4)⁵. Put

u' = χRe(wN) + C₁(𝗏+28|y|) + δ|z|e^{|w|²}.

By (i), (iii) and A|a||b| ≤ δ|z||b|²+A²|a|²/(4δ|z|) the Levi form of u' is ≥ 0 for y ≠ 0 as soon as C₁c₂ ≥ A+A²/(4δ). For y = 0 one argues as in the paper; on a real line C₁(𝗏+28|y|) = C₁|a||Im λ|(28−H) and H ≤ 1. Estimate (4.2) holds because 𝗏 ≤ 0 and e < 4. So (v), C₂, C₃ and the term δ|z| are not needed. (The formulas were verified in exact arithmetic, tests T1 and T5.)

### 5.2 Lemma 4.5, with one separation argument

Take E_i, W_i, b_i, h_i, ρ_i from "Discretisation", without the i for which ρ_i = 0. So g = Σb_iρ_i+e with ‖e‖ ≤ ε' := ε(1+‖g‖). Let 𝒬 be the convex set of all tuples l = (l_i) of normal measures l_i ≥ 0 which are carried by W_i and have mass ρ_i(L). For real φ ∈ C(L) the infimum of ∫φ dl_i over these l_i is ρ_i(L)·min φ over W_i, because every non-empty clopen set carries a normal probability measure.

*Claim: the infimum η over l ∈ 𝒬 of dist(Σb_il_i, ℰ^d) is ≤ ε'.* Let η > 0. By Hahn–Banach, in the quotient (`C(L)_*`)^d/ℰ^d with the dual 𝒜^d, there is a ∈ 𝒜^d with |a| ≤ 1 on L and Re⟨a,Σb_il_i⟩ ≥ η for all l ∈ 𝒬. Let φ_i = Re Σ_j a_jb_{i,j}. The l_i can be chosen independently of each other, so

η ≤ Σ_i ρ_i(L) min_{W_i}φ_i ≤ Σ_i ∫φ_i dρ_i = Re⟨a,g−e⟩ = −Re⟨a,e⟩ ≤ ε',

because g_j ⊥ 𝒜. ∎

So there are l ∈ 𝒬 and g'' ∈ ℰ^d with ‖g''−Σb_il_i‖ ≤ 2ε', and "Comparison" is as in the paper. This needs no nets, no Goldstine theorem for e, no Mazur theorem and no convex combinations of tuples. It is an independent confirmation of the new lemma; the author may use it, but the printed proof is correct.

## 6. Tests

Scripts and logs are in `checks/paper-projections-of-norm-one-2/`. T2 to T4 and T6 are floating-point computations: evidence, not proof.

- **T1** (exact): the Levi matrices of |y|, |z| and 𝗏. They confirm (ii), (iii), (iv) and the estimates (v).
- **T2**: the Levi form of the complete function u for four functions N (d = 2 and 3), with C₁, C₂ chosen in the order of the proof. The smallest rescaled eigenvalue is +0.12. Without the term C₁𝗏 it is between −55 and −374; so in this construction the correction 𝗏 is needed.
- **T3**: the distance of N(Re g) from H¹_0, for two families of g ∈ (H¹_0)^d with ‖Im g‖/‖g‖ decreasing (from 0.44 to 0.15 and from 0.57 to 0.38). At the end of both families it is smaller than at the beginning for three odd N; it increases for two even N. This agrees with the lemma and with the role of "odd".
- **T4**: a projection of norm one onto ℓ^∞\_2 on the strip, with one two-point fibre and only degenerate points.
- **T5** (exact): the three polynomial identities in 5.1 of this report.
- **T6** (60 digits): the inequality in 5.1 at 4000 random points, with the Levi form computed by differences from the definition; the smallest quotient of the two sides is 1.9 (the claim is ≥ 1).

## 7. Readability

An expert can read Sections 4 and 5 without the notes. The new arrangement is clearer than the third note: (R) isolates what is special for H^∞, Theorem 5.1 serves both theorems, and Section 5.9 is shorter than a proof with ultraproducts. I found no wrong and no superfluous passage. The places where a first reader may stop are those named in Section 2. The paragraph on the audit of the paper, line 1133 (Provenance), has to be written.

## 8. Sources, comparison with the notes, limits

- *Read at the quoted places:* Kania–Lewicki, arXiv:2610.14121v2; Gamelin–Kislyakov, ESI preprint 710, Theorem 2.1 and pp. 11–12 (the extremal function F, the measure τ and the formula 1+2i Im are as quoted).
- *Marshall 1976:* the paper itself was not openly accessible to me. Garnett and Nicolau, Pacific J. Math. 173 (1996), no. 2, p. 501, quote it in the same form: "the unit ball of H^∞ is the uniformly closed convex hull of the set of Blaschke products (including B = 1)".
- *Taken as quoted, not checked in the sources:* (W), (B), local reflexivity, the characterisation of 1-injective spaces (Nachbin, Goodner, Kelley, Hasumi), Lindenstrauss, Rudin's averaging, Lusin–Novikov, Rudin–Carleson, Ky Fan's minimax theorem, and the standard facts on commutative von Neumann algebras.
- *Comparison with the third note and the supplement:* the paper follows Section 1 of the third note. New are Lemma 4.5 for general ℰ, Theorem 5.1 for general 𝒜, and Section 5.9. No statement became stronger without a proof, and the earlier audits of these notes do not contradict my findings.
- *Limits:* line by line I am responsible only for my part. I did not check the statements on literature and priority in Sections 1.2 and 9.
