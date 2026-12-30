*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is the first version of `NOTE-EVEN-DIMENSIONS.md`; [U] is `NOTE-ODD-DIMENSIONS.md`, ALLDIM is `NOTE-EVERY-DIMENSION.md`. The findings F1 to F4 are carried out in the note; F5 is about notation only. sha256 of the original report: 63a66cf9683e58411d9fc7c63e10bfb80536731cf7d68ed4a14538fbc50c6431.*

# Audit A of `NOTE-EVEN-DIMENSIONS.md`: Sections 1, 2, 3 and the interface of Proposition 4 with Section 5

Object: the first version of `NOTE-EVEN-DIMENSIONS.md`, sha256 3fb1fb5d…918fc842 (checked). 30 December 2026.

## 1. Verdict

**Part as a whole: VALID WITH MINOR FIXES.** I found no gap. All statements of Sections 1–3 are true as stated, and their proofs are complete after one sentence in the proof of Proposition 4 is corrected (F1) and one convention about constants is added (F2). No exponent, no order of constants and no hypothesis has to be changed.

| Item | Verdict |
|---|---|
| (T1)–(T5), (T7) as quotations | VALID |
| (T6) as a quotation | VALID WITH MINOR FIXES (F3: "𝒢 Borel" is missing) |
| (1.2)–(1.7) | VALID |
| (L1)–(L5) | VALID |
| (2.1), (2.2) | VALID |
| Proposition 1 (a) | VALID |
| Proposition 1 (b) | VALID |
| Lemma 1 (i), (ii) | VALID |
| Lemma 2 (i), (ii) | VALID |
| (3.3), (3.4) | VALID |
| Proposition 2 | VALID |
| Proposition 3 | VALID |
| Proposition 4 | VALID WITH MINOR FIXES (F1; the statement is correct as it stands) |
| Form of Proposition 4 used in Section 5 | VALID (exact match) |

The verdicts are for my part, given the statements of [U] and ALLDIM. I checked that those are quoted exactly and that their hypotheses hold where they are used; I did not audit their proofs. I did not check Sections 4 and 6, and I did not read P402 (it is not used in Sections 1–3). I looked at no other report.

## 2. Findings

**F1 (minor, wording). Section 3, proof of Proposition 4, Step 1.** "*Every branch has a leaf of level ≤ k₁*" is not literally true. A vertex that is not a leaf may have no classes at all, for example if the law of X₁^TV_i is spread over the Grassmannian. The branch then ends in a vertex that is not a leaf. Nothing breaks: the sum in (3.9) is empty and (3.9) reads 𝒥 ≤ e₀. What is needed, and what the proof shows, is that every vertex of level k₁ is a leaf.
*Corrected text:* "*Every vertex of level k₁ is a leaf.* […proof as before…] So every branch ends at a level ≤ k₁, either in a leaf or in a vertex without classes; in the second case the sum in (3.9) is empty."

**F2 (minor, convention). Lemma 2, Propositions 1–3.** They are stated for supports in B(0,C₀) and ‖H‖ ≤ C₀. They are applied with ‖X−X′‖ ≤ 2C₀^k and with measures on larger balls (ν_i⁰ lives in B(0,2C₀), the measures of the tree in B(0,C)).
*Text to add at the beginning of Section 3:* "The statements below are applied with C₀ replaced by a larger constant that depends only on C₀ and k. This changes only the lower bound M₀."

**F3 (cosmetic). (T6).** [U, Proposition 3.1] has "let 𝒢 be a *Borel* set". In Step 3 of Proposition 1 the set 𝒢₂ is Borel by Fubini's theorem, so the use is correct. Add "for a Borel set 𝒢".

**F4 (cosmetic). Propositions 2–4.** M₀ depends also on p, η, κ (and ε in Proposition 2). In Proposition 2, "the assertion follows" hides the choice of ε₆; for example ε₆=κε·2^{-(k₁′+k₁″)}/(512p), which depends only on p, η, κ, ε.

**F5 (cosmetic). Notation.** ω is an exponent, the weights ω_{a,a′}(b), a vector (1.3) and a parameter (2.2). P is a probability, a measure and a projection. c is a constant, a matrix (Proposition 3) and a class (Proposition 4). w is a width and the weights w_a. No error results.

## 3. The points of special care

### (a) Section 1

- **(T1)** agrees with ALLDIM (2.1), Lemma 1, (2.3)–(2.5), Lemma 2 and with [U, (Q1)(a)–(c)]. "F ≥ 0" follows from bounded F by monotone convergence.
- **(T2)** agrees with ALLDIM §9.1, Step 2. There h=2/T. If the neighbourhood exponent ρ is ≥ 3/4, the translations are ≤ C₁h^{3/4}+2h ≤ T^{-1/2} for small h.
- **(T3)** = ALLDIM (Q4)(ii). **(T4)** = [U, Lemma 2.1(i)]. **(T5)** = [U, Proposition 2.3], as ‖Z(b;y,x)‖=ζ(b;y,x). **(T6)** = [U, Proposition 3.1] up to F3.
- **(T7)** I opened the sources: W. He, arXiv:1611.09639v2, Lemma 10 (Plünnecke–Ruzsa) and Lemma 30 (approximate ring; I counted the numbering from the TeX file); O. Khalil, arXiv:2305.00527v3, subsection "Asymmetric Balog–Szemerédi–Gowers Lemma", quoting Tao–Vu, Corollary 2.36. The hypotheses hold in Proposition 1: 𝖠 is bounded, I lies in the approximate ring because N(𝖠+𝖠) ⪅ N(𝖠), and the inverses used have bounded norm. Ruzsa's triangle inequality for covering numbers follows from the injection (d,y)↦(x_d−y,y−z_d) on separated sets.
- **(1.2)–(1.7)** re-derived by hand. They also hold in exact rational arithmetic for 297 random configurations, d=1,2,3,4,6. In (1.2), "e=0 ⇒ g₁g₂=1" needs the trivial stabiliser of ∞; this is part of "normalised".
- **(L1)–(L5)** re-derived. In (L4), second bound, read ϵ as C·d(F(x,U),F(x′,U′)), since |D_xh| ≤ C.

### (b) Proposition 1

**It is true for all d>p ≥ 1 as stated.** p<d is needed only so that part (b) is not empty. For p=1 one has W={0} in Step 4, which is fine.

*Exponents.* p(c₆+ε₀)=ε/4. #F ⪅ ϱ^{-p−ε/8}·ϱ^{p−ε/4}=ϱ^{-3ε/8}. The pairs near W: ϱ^{c₆η−ε₅} ≤ ϱ^{c₆η/2}.

*The conditions (\*).* There are four: Cε₃ ≤ ε₄ (Step 3), Cε₃<c₆η/2 and Cε₃ ≤ 3ε/4 (Step 4), Cε₃<5ε/8 (Step 5). Each C depends only on d, p, η, κ, ε, because s and ε₄ depend only on d, κ, ε₀=ε/(8p). So ε₃ can be chosen last; k₁=⌈(p+2)/ε₃⌉ comes after it, and ε₅=min(ε₄,c₆η/2) does not involve ε₃. There is no circle.

*Logic.* All estimates are derived from "Q(ν_j)>ϱ^{p+ε/8} for all j ≤ k₁". Under this assumption (a) and the existence of a heavy plane are shown. If the assumption fails, both conclusions are trivial. This is correct.

*Descent.* ν_i(E^{(σ)}) is an average over g, g′, ξ′ of ν_{i−1}{ξ: gξ∈(E+g′ξ′)^{(σ)}}, and this set lies in (g^{-1}(E+g′ξ′))^{(C₀σ)}. So for some g, g′, ξ′ the mass does not drop. Only the width grows, by a factor C₀ per step. After ≤ k₁ steps the width is C″ϱ ≤ ϱ^{1−ε} and the mass is ≥ ϱ^{3ε/8+Cε₃} ≥ ϱ^ε. So a plane that is heavy for the image measure does give a plane that is heavy for ν₀. It is another plane, which is all that is claimed.

*Scalar laws, finite rotation groups.* Only the norms of the matrices enter, through (T6), whose proof in [U] allows any rotational parts. For scalars and ν₀ on a linear p-plane V there is no growth beyond p, but then V is heavy, so (b) does not apply. If a finite group moves V, the measures may grow, which is no contradiction.

### (c) Lemmas 1 and 2

- *Lemma 1.* The square roots are correct: one for each step ν ↦ ν^{(1)}. The transposition is consistent: X₁^T acts on ξ, X_k acts on u.
- *Lemma 2(i).* |I|² ≤ C(ϱ^{-d}Q(ν))(ρ₀^{-d}Q(P)), and d=2p gives the stated bound.
- *Lemma 2(ii).* For fixed ζ₂, u₂ the phase splits into M⟨ζ₁,P_VHP_Wu₁⟩ and functions of one variable. By the singular value decomposition the kernel is a product of p one-dimensional kernels. The largest singular value gives (2πϱ/σ)^{1/2}; the others, which may vanish, give C. The variables ζ₂∈V^⊥, u₂∈W^⊥ run through sets of volume ≤ Cw^{d−p}=Cw^p each; Cauchy–Schwarz gives w^{p/2}·w^{p/2}. So the power w^p is correct.
- *Sharpness (p=1).* Let ν=P be uniform on |s| ≤ (ϱ/σ)^{1/2}, |t| ≤ w. Take H=σe₁e₁^T, V=W=Re₁. Then |I| ≥ cos 1, and the bound is ≍ 1. So for p=1 the bound is sharp up to constants.

### (d) Propositions 2 and 3

- *Proposition 2.* The exponent is −p−ε/64+p+ε/16−ε/32=ε/64. The event |‖X‖−‖X′‖|<ρ₀ has probability ≤ Cϱ^{κε/(128p)}. At least one matrix remains, because j+j′ ≤ k₂−1. ε₆ does not depend on k.
- *Proposition 3.* −2p+(p−1/64)+1/2+(p−1/4)−1/16=11/64. The four pairs are in 𝒮 with probability ≥ ω₁⁴=M^{-8ω}/16. The two bad events have total probability ≤ M^{-8ω}/32, because κ/96−κ/2000>κ/250 ≥ 8ω. The exponent of α is 1/8−2/96=5/48>1/12.
- *Where d=2p is used:* dim G^⊥=d−p must equal p, so that y₁^TV and y₁′^TV are both close to G^⊥. For d>2p the statement itself can fail: for d=3, p=1, ℓ=2 there are conformal X₁, X₂ with X₁^Tv=(1,s,0), X₂w=(1,0,t), whose norms are spread, while ⟨v,X₁X₂w⟩=1 for all s, t.
- *Where ℓ ≥ 2 is used:* for one matrix X=tO(t) the rotation could compensate the factor t. Two independent factors exclude this.
- *Conformality:* ‖P_Vy₁y₂P_W‖=‖y₁‖‖y₂‖α, since products are conformal. The matrix y₂−y₂′ is not conformal, but it is injective with |(y₂−y₂′)w| ≥ ρ₀|w|, and only this is used.

### (e) Proposition 4

- **Constants.** k₁ and ω₀ depend only on d, η, κ. ε′, k₃, ε₇, ε₅, k are chosen after ω and depend on it. Each inequality that is needed holds: ε′+ε₅ ≤ ε₅^{(1)}/2 and ≤ ε₅^{(2)}/2; ε″+ε₅ ≤ ε₅^{(1)}/2; ε₅+ε₇ ≤ ε₅^{(3)}/2; ε′−ε₇ ≥ ε′/2; ε₂<min(ε″/2,aη/4) and ε₂ ≤ a; (k₁+1)a<1/(64p).
- **Step 0.** The D_i are disjoint and finite in number. The rest has no heavy plane with ε=ε′/2, because ε′ ≤ a. The factors 2 in (3.6) are correct. V_i∈𝒱(ν₀), because ε′ ≤ ω and 1−a/2 ≥ 1/2.
- **Tree.** The classes are disjoint by construction, and there are ≤ ϱ^{-ε″} of them at each vertex. w_j=ϱ^aw_{j+1} and ϑ_{j+1}=ϱ^{a/2}w_{j+1}, so (3.8) passes to the children. For levels, see F1.
- **The rest ∗.** Correct. If x is a value with d(x^TV,V′)>ϑ_{j+1}, the top singular vector shows that the admissible ξ lie in a slab of V of thickness Cw_j/ϑ_{j+1}=Cϱ^{a/2}. By (3.2) its mass is ≤ CM^{ε′+ε₅}ϱ^{aη/2} ≤ Cϱ^{aη/4}. The remaining x have conditional probability ≤ ϱ^{ε″/2}. So ν^♭ has no heavy plane and Proposition 2 applies; at least k₂ matrices remain.
- **(3.9), (3.10), Hölder.** Correct. With n levels left the coefficient of e₀^{2^{-n}} is ≤ 1+√(n−1) ≤ n.
- **Step 2.** The second tree depends only on P_{i′}⁰ and on the laws of X_k, X_{k−1},…. The number of remaining matrices is ≥ k−2k₁ ≥ k₂.
- **Step 3.** Two different leaves separate at a common vertex into disjoint classes, so the events 𝓔_{λλ′} are disjoint. The three blocks of indices are disjoint, so independence is correct. The errors are ≤ Cϑ_{k₁} ≤ Cϱ^{63/64}, so M^{-1/12} becomes M^{-1/13}. Hence Σ_{bad}P(λ)P(λ′) ≤ 2M^{2ω}π.
- **Number of leaves.** No constant depends on the number of sets D_i, classes or leaves. They enter only through ΣP(c) ≤ 1, ΣP(λ) ≤ 1 and disjointness.

### (f) The case where the integral does not decay

d=4, p=2, X₁⋯X_k maps W into V^⊥, ν₀ on V, P₀ on W. Then ⟨ξ,X₁⋯X_ku⟩=0 and 𝒥=1. Also P_VX₁⋯X_kP_W=0, V∈𝒱(ν₀), W∈𝒱(P₀), so π=1 and the bound of Proposition 4 is ≥ 1. So the proposition is consistent, and it isolates exactly this mechanism.

### Interface with Section 5

Proposition 4 is stated exactly as it is used.

- (3.1) for X_j=O_{a_{j−1}}Z_j(b_j): from (T5) and |θ_j| ≥ M^{-ε_g} for ρ ≤ M^{-ε_b}; for ρ ≥ M^{-ε_b} from 1 ≤ M^{ε_bκ}ρ^κ; ε_b=ε_g ≤ ε₅/4.
- (3.2): from CM^{ε_g}r^δ ≤ M^{ε₅}r^{p−1+η}.
- 𝒱 with width M^{-1/2} and mass M^{-ω} is used in this form in (5.8).
- The threshold M^{-1/13} gives CM^{-1/13}+Cτ ≤ M^{-1/16}=ρ in 5.4.
- M₀ depends only on C₀ and ω (and d, η, κ), so it is the same for all tuples A.
- ω=min(ω₀,c₂/1000) is chosen after k₁ and ω₀, which do not depend on ω, so β is fixed before ω.

### General points

- No constant is used before it is chosen, and none depends on something it must not depend on. The orders are listed in (b) and (e).
- The only sentence that is stronger than what is proved is the one in F1.
- I found no unstated genericity assumption. All smallness assumptions are "ϱ small" or "M large" in terms of C₀ and the fixed constants, and they are stated.
- Measurability is not discussed in the text. It causes no problem: the classes, the D_i and 𝒢₂ are Borel sets, and there are finitely many classes and D_i.

## 4. Second derivations

I regard as most critical (A) the heavy plane in Proposition 1(b) and (B) the smallness of c in Proposition 3. I also re-derived (C) the iteration (3.10).

**(A) Heavy plane, without the covering argument.** Use the notation of Step 5. Let 𝖠_ϱ, Y_ϱ be maximal ϱ-separated subsets of 𝖠, Y. The sums a+y, a∈𝖠_ϱ, y∈Y_ϱ, lie in 𝖠+Y, which is covered by N(𝖠+Y) balls of radius ϱ. So some ball B(z,ϱ) contains a+y for ≥ #𝖠_ϱ#Y_ϱ/N(𝖠+Y) ⪆ N(Y) ⪆ ϱ^{-p+ε/4} pairs, by (2.7). For such a pair a∈z−y+B(0,ϱ) ⊂ (z+V)^{(ϱ)}, since Y ⊂ V. For given a there are ≤ C such y. So ⪆ ϱ^{-p+ε/4} points of 𝖠_ϱ lie in (z+V)^{(ϱ)}. Their images under g₀ are cϱ-separated points of 𝖠′, so they lie in ⪆ ϱ^{-p+ε/4} different cubes □_m, m∈A′. Each has ν′-mass ⪆ q ⪆ ϱ^{p+ε/8} by (2.5) and (2.4). Hence ν′((g₀z+g₀V)^{(Cϱ)}) ⪆ ϱ^{3ε/8}. This is the exponent of the text. The descent to ν₀ is as in 3(b). ∎

**(B) c is small, without the angles α, α′.** Let ϵ=2ϱ^{1/8}, κ₀=ϵ/ρ₀. Consider the linear maps A=y₁^T|_V, A′=y₁′^T|_V, B=y₂|_W, B′=y₂′|_W into R^d. The four matrices A\*B, A′\*B, A\*B′, A′\*B′ (maps W→V) differ from c by ≤ ϵ. A and A′ are ‖y₁‖ and ‖y₁′‖ times isometries, and |(B−B′)w| ≥ ρ₀|w|. So A\*(B−B′) and A′\*(B−B′) are O(ϵ). The images of A and A′ therefore lie within O(κ₀) of the orthogonal complement of (B−B′)W, whose dimension is d−p=p. All three spaces have dimension p, so the images of A and A′ are O(κ₀)-close. Put T=‖y₁‖^{-2}A\*A′: V→V. Then A′=AT+O(κ₀), and T\*T=λ²I+O(κ₀) with λ=‖y₁′‖/‖y₁‖. T is a square matrix, so also TT\*=λ²I+O(κ₀). Moreover c=A′\*B+O(ϵ)=T\*A\*B+O(κ₀)=T\*c+O(κ₀). Taking norms, ‖c‖=λ‖c‖+O(κ₀), so |1−λ|‖c‖ ≤ Cκ₀. As |1−λ| ≥ ρ₀/C, ‖c‖ ≤ Cϵρ₀^{-2}, which is a constant times ϱ^{5/48}. ∎

**(C) The iteration (3.10).** Put H₀(x)=x, H_n(x)=e₀+H_{n−1}(x)^{1/2}. Each H_n is increasing and concave with H_n(0) ≥ 0. So Σ_cP(c)H_n(x_c) ≤ H_n(Σ_cP(c)x_c) whenever ΣP(c) ≤ 1. For a vertex v of level j let Φ(v) be the integral at v and S(v) ≤ 1 the weighted sum over the leaves below v. Claim: Φ(v) ≤ H_n(S(v)), n=k₁−j. For a leaf Φ(v)=S(v) ≤ S(v)^{2^{-n}} ≤ H_n(S(v)). For another vertex, (3.9) and concavity give Φ(v) ≤ e₀+H_{n−1}(S(v))^{1/2}=H_n(S(v)), also if there are no classes. Finally H_n(x) ≤ x^{2^{-n}}+ne₀^{2^{-(n−1)}} for e₀ ≤ 1. This gives (3.10). ∎

## 5. Numerical evidence (not proof)

- **Exact arithmetic.** (1.2)–(1.7): no failure. All exponent inequalities of Propositions 1–4: no failure for 2100 random rational parameter sets, p=1,…,7.
- **(L1)–(L3), (L5).** No violation in random tests; (L3) is attained.
- **Lemma 1.** Finite laws, d=2,4: the ratio left side/right side is ≤ 1 up to rounding.
- **Lemma 2, d=2.** For each ϱ=1/16,…,1/256 the largest ratio left side/right side found lies between 0.7 and 5, with no growth as ϱ → 0.
- **Proposition 3, p=1,2.** For four products with ρ₀-separated norms, the smallest relative spread around a common c found by minimisation is about 0.34ρ₀² to 0.49ρ₀² (ρ₀=0.4,…,0.05). So the loss ρ₀^{-2} is real and the argument is sharp in this respect.
- **(3.11).** One level on each side, 400 random finite examples: maximal ratio 1.000.
- **Proposition 1, d=2, p=1, ϱ=2^{-8}.** Exponents log Q(ν_j)/log ϱ. A line through 0 with scalars stays near its dimension (1.13, 1.28, 1.35; at this scale constants account for the excess). A circular arc, a product Cantor set of dimension 1 and 16 parallel lines reach about 2. Six lines in a strip of width ϱ^{1/2} stop near 1.7 with scalars. One expects about 1.5 plus an excess from constants, since that strip is a heavy tube.
- **Case (f), M=10⁶.** 𝒥=1 for P_VXP_W=0, and 𝒥 ≈ 10^{-4} for ‖P_VXP_W‖=M^{-1/13}.

The scripts are in `checks/even-dimensions-audit-a`: exact_identities.py, linear_algebra.py, exponents.py, lemma12.py, prop3_tree.py, prop1_growth.py, case_f.py, d3_example.py.
