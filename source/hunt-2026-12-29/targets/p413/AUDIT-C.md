*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version (version 1) of `NOTE.md`, Sections 13 to 19. The four findings of Section 5 are corrected in the published version. Of the optional simplifications the last one is made; the other two are not carried out, because the proof is correct as it stands. The programs are in `checks/main-audit-c`. sha256 of the original report: 94af701ea186eefcb002d88549ab9dc023f6f7b79a45c1777842f93fbff84ac6.*

# Audit C of P413: Sections 13 to 19

Object: the audited version of `NOTE.md`, 233531 bytes, sha256 994fec4a2f691c904d214a9250b4eecd564c2c97534d78d4af759dc4b124f707 (checked). Report of 30 December 2026.

## 1. Result

**Sections 13 to 19 as a whole: VALID.**

I read the whole text once. Then I derived Sections 13–19 line by line twice, and checked them completely two more times, the last time against this report. I found no error, no gap and no circular step. For the critical step (17.6, Case 2) I also give a second proof that does not use the division by z^d (Section 3). No constant depends on something it must not depend on (λ, ω ∈ DC(c₀), φ, E, f, phases). There are four editorial findings (Section 5). None of them changes the statement or the proof of a lemma, proposition or theorem.

| Item | Verdict |
|---|---|
| 13.1: normalization, group G, (13.5) | VALID |
| 13.3: constants (13.4); 22.5 items 1 and 4 | VALID |
| Lemma 14.1 (o), (i), (ii), (iii) | VALID |
| Corollary 14.2 | VALID |
| 15.1: (15.1), (15.2), (15.3) | VALID |
| Lemma 15.1 | VALID |
| Lemma 15.2 | VALID |
| Lemma 15.3 | VALID |
| Proposition 15.4, (A)\_M | VALID |
| (16.1), Lemma 16.1 | VALID |
| Lemma 16.2 and its remark | VALID |
| 17.2, initial scales | VALID |
| Lemma 17.2 | VALID |
| (17.1), Lemma 17.3; 22.5 item 2 | VALID |
| 17.5: (Δ)\_M and (S)\_M | VALID |
| 17.6: (P)\_M, Cases 1 and 2; 22.5 item 3 | VALID |
| Proposition 17.1 | VALID |
| Lemma 18.1; 22.5 item 5 | VALID |
| Proposition 18.2, (F)\_M | VALID |
| Definition 19.1, Lemma 19.2 | VALID |
| Proposition 19.3 | VALID |
| 22.5 item 7, dependencies: no circle, one imprecise arrow (finding 2) | VALID WITH MINOR FIXES |

Theorem 3 is stated in Section 13 but proved in Sections 20–22 (subject of `AUDIT-D.md`). I confirm only what it takes from Sections 13–19.

## 2. Record of the check, in eight groups of questions

**(a) 13.1, 13.3.**
- *Normalization.* If v₀ has smallest period 1/q, mean c and A = max|v₀−c|, then λv₀(θ) = (Aλ)v(qθ)+λc. This gives exactly the stated change of ω, θ, φ, λ, m and the energy shift 2λc. The maps ω ↦ qω and φ ↦ qφ mod 1 preserve Lebesgue measure. So every nonconstant real analytic periodic v is covered.
- *Group.* A translation x+c in G gives v(x+2c) = v(x), so 2c ∈ ℤ. The case c = ½, χ = 1 would give the period ½. Two reflections with the same χ differ by a translation with χ = 1, the identity. So |G| ≤ 4, with at most one reflection for each χ.
- *(13.5)* holds for the potential, v(Tx+nω) = χ(T)v(x+ε_T nω), and for the hopping term, because conjugation with (−1)ⁿ changes its sign.
- *Constants.* The order is c₀ → (M₁, λ₁) → (M₂, λ₂) → M₃ → M₄ → λ₀. Each M_i is fixed by conditions that do not contain λ, and only then the λ-threshold is chosen. I checked 49 inequalities between exponents in exact rational arithmetic, including the list in 22.5(4). All hold. Two of the tight ones are 2σ₀+12η+β/2 = 0.32 < ζ = 0.4 (17.6) and 0.66 < 0.675 (18.1(d)).

**(b) Section 14.**
- The constants in (ii) come from compactness in the five numbers (x₀,y₀,μ₁,μ₂,E). Neither ω nor λ occurs.
- *Upper bound* |f| ≤ C𝔡 on the complex neighbourhood: from (14.2).
- *Lower bound* max|f| ≥ c𝔡: by contradiction. If 𝔡 > 0 in the limit, then v(x(t))+ςv(y(t)) ≡ E. Equal smallest periods give |μ₁| = |μ₂|, the mean value gives E = 0, so y = Tx with T ∈ G_ς and 𝔡 = 0. If 𝔡 = 0 in the limit, the normalized limit is −ε_T d̂(t)v′(x(t))−Ê. A zero of v′ gives Ê = 0, and then d̂ ≡ 0, which is impossible.
- Only v′ ≢ 0 is used, so degenerate critical points are covered. They make the exponent c smaller. There is one exponent c = 1/(30Ξ) for all parameters, with Ξ from compactness.
- *Corollary 14.2.* For T = id the distance is ‖(n−n′)ω‖ ≥ δ^{1/2} by the Diophantine condition. A reflection costs a set of measure ≤ 2δ^{1/2}.

**(c) Section 15.**
- *Lemma 15.1* is Lemma 6.2 with r = e^{−2γ₂M₀}/(4C_A). The exceptional measure is ≤ (4|𝒳|/r+1)·2re^{−K} ≤ 40e^{−K}.
- *Lemma 15.2.* At most about 16ℓN^{0.01} radii are not good, so the rate is β_M(1−CN^{−0.19}) and exceeds Γ_N by cN^{−0.03ϖ}. Complex E is harmless: the conjugate of F solves the equation with E.
- *Lemma 15.3.* The map from bad sites to pairs (window w, arc) is injective, which gives (2M+4)²·CM³ ≤ M⁶.
- *Proposition 15.4.* A Neumann series works for λ ≥ e^{2√M}. If λ ≥ λ₁, this covers M₁ ≤ M ≤ M₁^{2/ε₂}. The induction to N uses only (A) at M₀ = ⌈N^{ε₂}⌉ and M̃ ~ N^{0.02} < N.
- Everything is uniform in λ ≥ λ₁, E ∈ [−E₁,E₁] and the interval I. The elimination is in x at fixed E. No duality is used. ω ∈ DC(c₀) enters only in Lemma 15.3.

**(d) Section 16.**
- Several modes with almost the same energy can exist, and they are treated correctly. A disc of radius about e^{−6m} may contain up to m⁶ eigenvalues of h_Λ(x), arbitrarily close to each other, and for complex x they can coincide. The text never labels them there. It uses only the coefficients of ∏(e−e_i(x)), which are holomorphic because the Riesz projection has constant rank.
- *Lemma 16.1.* The two end blocks exist because m⁷/25 > m⁶. The bound d ≤ m⁶ holds because a function in the spectral subspace that vanishes at the exceptional sites is 0.
- *Lemma 16.2.* There are about 3m⁶ disjoint blocks for ϱ and at most m⁶ exceptional sites. The commutator lives on 4 points, and w̃/12 ≥ M̃^{ζ′}.

**(e) Section 17.**
- *Lemma 17.2.* If an eigenfunction had a second peak, it would give a second M̃-mode with the same energy e_i. If the peak is farther than 3M̃/2, (T2) excludes this. If it is nearer, the two pieces have disjoint supports and span a two-dimensional space forbidden by (T1). Separation of two eigenvalues follows in the same way.
- *Is 𝖱 holomorphic at z = 0?* Yes. The proof in the text is correct. Section 3 has another one that needs no good points.
- *Is 𝖱 not small on a large set?* Yes. The measure excluded at scale M̃ is CM²e^{−M̃^{σ₀}}+CMe^{−10m} < r₀ = e^{−9m}/100, so every 𝒯_k contains a good point. The crossings caused by a reflection in G_{−1} are included in this count; they cost only CMe^{−10m}. At a good point |𝖱| ≥ e^{−3d²M̃^ζ}. Cartan with Ξ = 10m¹²M̃^ζ and K = M^{0.008} loses at most CM^{0.22} in the exponent, and e^{16m−K} is the total exceptional measure.
- *Is d controlled?* Yes, d ≤ m⁶. All factors C^{d²} and e^{10md} are ≤ exp(CM^{0.013}).
- *Case 1.* The shifts add up to ≤ 0.6M+3M̃/4 ≤ 3M/4, which is why 𝔬_{ς,M} contains the shifts |j| ≤ 3M/4. The excluded measure is 8z₀ for each triple (T,j,q).
- *Case 2.* The conjugated mode lives in ε_T j+[−M/4,M/4] ⊂ [−M,M]. The number of eigenvalues below the disc does not depend on real x, so Weyl's inequality compares eigenvalues with equal indices. The labelling is used only there, for real parameters. Only one triple with max(|d₀|,|ν|) < z₀ is needed, because the argument uses only 𝔬 ≤ 2z.

**(f) Section 18.**
- *(a)* If |u_i(0)| ≥ e^{−M/4}, then 0 is not N-good for N = ⌊M/8⌋, since (5/2)/8 > 1/4. So (D2) fails and gives a real M-mode, with L^{0.9} ≥ N^{0.675} ≥ M^{ζ′}.
- *(b), (c)* The endpoints ζ_k avoid at most M⁴ numbers by e^{−M^{0.66}}, so the resolvents on the contour are ≤ e^{M^{0.66}}, also near eigenvalues outside 𝓘 and 𝓙. The residues are correct. If two poles coincide, the residue is 0 and both indicator functions are equal.
- *(d)* Lemma 15.2 is applied at ±M with a window that leaves Λ. Off Λ the operator is 2E₁, and spectra of h_{S∩Λ} belong to the avoided set. The energies ζ and E−ζ have real parts of modulus ≤ E_max+3 < E₁.
- No slope occurs in the proof. So Proposition 18.2 holds for all |E| ≤ E_max, also at phases where slopes vanish.

**(g) Section 19.**
- *Lemma 19.2.* For fixed M the exceptional measure is ≤ C·exp(2M^{σ₃}−M^{σ₀})+C·exp(M^{σ₃}−M^{2σ₃}) ≤ e^{−M^{σ₃}}. The bound is the same for all λ ≥ λ₂; the set itself depends on λ, as the text says. The set is Borel: each violated condition is a countable union of closed sets.
- *Proposition 19.3.* I rederived (o)–(v). In (i) and (ii), (5/2)(r−M−1−M/8) ≥ r for r ≥ 2M and r ≥ 27, and the ranges [2M, ¼exp(M^{σ₃})] overlap for M ≥ M₃. In (iv), (t1) is used at scale 2M. The count in (v) follows from Σ_i|ψ_i(n)|² = 1.

**(h) Dependencies.** The order I verified is:

1. Lemma 6.1 → Lemma 14.1 → Corollary 14.2.
2. Lemma 14.1(i), Lemmas 15.1–15.3 → (A)\_M, by induction from M₀, M̃ < N to N.
3. (A)\_m → Lemma 16.1 → Lemma 16.2.
4. Lemma 14.1(ii), (iii), Corollary 14.2 → Section 17 at the initial scales.
5. (Δ), (S), (P) at the scale M̃ = ⌈√M⌉, with 16.1, 16.2, 6.1 → (Δ)\_M, (S)\_M, (P)\_M.
6. (A)\_m, Lemma 15.2 → Lemma 18.1. With (P)\_M → Proposition 18.2.
7. (Δ), (S), (P) at all scales ≥ M₃ → Lemma 19.2. Definition 19.1, (A)\_m, Lemma 15.2 → Proposition 19.3.

Nothing later is used earlier, and no statement about the interacting operator is used. There is no circle.

**General points.** No constant is used before it is chosen. I found no sentence stronger than what is proved, and no unstated genericity or smallness assumption. From Part I, Sections 13–19 use only 5.1 with (5.4), Lemma 6.1, the proof of Lemma 6.2, and 11.4. The outside facts are Montel's theorem, Riesz projections, Weyl's inequality for real symmetric matrices of equal size, and the expansion theorem quoted in 11.4. Their hypotheses are satisfied where they are used.

## 3. Own second derivation of the critical step (17.4 and Case 2 of 17.6)

*Setting.* Let d(t) = d₀+νt, z = max(|E|,|d₀|,|ν|) ∈ (0, e^{−M̃^β/2}), d̂ = ε_T d/z, Ê = E/z, x = x(t), x\* = x+zd̂(t). By (13.5) an M-mode of y(t) with energy e′ becomes, after a shift, an approximate eigenfunction of h(x\*) with energy e″ = −ςe′ and support in [−M,M]. So e+ςe′−E = e−e″−zÊ. Let 𝔬 ≥ e^{−M^β}, so z ≥ 𝔬/2 ≥ ½e^{−M^β}, and suppose |e+ςe′−E| < 𝔬e^{−M^ζ}. Then |e−e″| ≤ 3z. Up to errors e^{−M^{ζ′}}, e is an eigenvalue e_i = e_i(x) of h_Λ(x) and e″ an eigenvalue e_j\* = e_j(x\*) of h_Λ(x\*), both in one disc D(e₀,r₁) that contains d ≤ m⁶ eigenvalues.

**One mode for each particle (d = 1).** Here e₁(x)−e₁(x\*)−zÊ = z𝖱(t,z) with

  𝖱(t,z) = −d̂(t)∫₀¹e₁′(x+szd̂(t))ds − Ê.

This is holomorphic in (t,z), also at z = 0, where it is −(d̂g₁+Ê), the quantity in (S). Its modulus is ≤ e^{10m}, and at a good point of 𝒯_k it is ≥ ¼e^{−M̃^ζ}. Lemma 6.1 with Ξ ≤ CM^{0.2} and K = M^{0.008} gives |𝖱(t,z)| ≥ exp(−CM^{0.208}) in each 𝒯_k outside a set of measure e^{−K}. Since z ≥ ½e^{−M^β} and β < ζ′,

  |e+ςe′−E| ≥ z·exp(−CM^{0.208})−2e^{−M^{ζ′}} ≥ 𝔬e^{−M^ζ},

a contradiction.

**One close pair (d = 2).** Let s = (e₁+e₂)/2 and D = (e₁−e₂)²/4. Both are holomorphic in x, also where e₁ = e₂. Put D\* = D(x\*) and σ = s(x)−s(x\*)−zÊ. Then

  𝒬 = ∏(σ±√D±√D\*) = (D−D\*)²−2σ²(D+D\*)+σ⁴.

D−D\* and σ are O(z), so 𝒬 = z²𝖱 with 𝖱 holomorphic. No good point is needed. At z = 0

  𝖱(t,0) = (d̂D′)²−4D(d̂s′+Ê)² = −4D(d̂g₁+Ê)(d̂g₂+Ê),

which is (17.2).

- *Lower bound.* At a good point the factors with i ≠ j are ≥ ½e^{−2M̃^ζ}, and those with i = j are ≥ ¼ze^{−M̃^ζ}. So |𝖱| ≥ e^{−12M̃^ζ} there, and Lemma 6.1 gives |𝖱(t,z)| ≥ e^{−M^ζ/3} for most t.
- *Upper bound.* Suppose |e_i−e_j\*−zÊ| ≤ 3ze^{−M^ζ} for one pair. Number both pairs increasingly, so |e_l−e_l\*−zÊ| ≤ C′z for l = 1, 2. If i = j, then |𝖱| ≤ 3C′e^{−M^ζ}. If i ≠ j, then |𝖱| ≤ 3C′²ze^{−M^ζ}.

Both upper bounds contradict the lower bound. So near an avoided crossing it does not matter which eigenvalue belongs to which mode.

**General d.** Let P(x,e) = ∏\_i(e−e_i(x)). It is monic in e with coefficients holomorphic in x. Put

  P₁(t,z,e) = [P(x(t)+zd̂(t), e−zÊ)−P(x(t),e)]/z.

This is holomorphic in (t,z) and a polynomial of degree ≤ d−1 in e. Since P(x,e_i) = 0, 𝒬 = ∏\_iP(x\*, e_i−zÊ) = z^d∏\_iP₁(t,z,e_i). Hence

  𝖱(t,z) = ∏\_iP₁(t,z,e_i(x(t))) = Res_e(P(x(t),·), P₁(t,z,·)).

This is a symmetric polynomial in the e_i(x(t)), so it is holomorphic on the whole bidisc, without simple eigenvalues or good points. At z = 0, P₁(t,0,e_i) = −(d̂g_i+Ê)∏\_{j≠i}(e_i−e_j), and the product over i is (17.2).

**A second proof of Case 2, without the division by z^d.** Keep ζ = 0.4 in (P), but prove (Δ) and (S) with the smaller exponent ζ₁ = 0.3. In 17.2 one only has to replace ζ by ζ₁ in the part on (Δ)\_M and (S)\_M.

- *Step A.* Put 𝖱₀(t) = Res_e(P, d̂∂\_xP−Ê∂\_eP) at x = x(t). This is holomorphic in t, bounded by e^{10md}, and equal to (17.2) where the eigenvalues are simple. The good points of 17.4 and Lemma 6.1 give |𝖱₀(t)| ≥ exp(−CM^{0.22}) ≥ e^{−M^{ζ₁}/3} for most t. As in 17.5 this proves (Δ)\_M and (S)\_M with ζ₁. It also gives |e_i−e_j| ≥ δ for i ≠ j and |d̂g_i+Ê| ≥ δ, where δ = e^{−M^{ζ₁}/2}.
- *Step B, z ≤ e^{−3M^{ζ₁}}.* For the same t, e_i\* = e_i+zd̂g_i+O(z²/δ). So |e_i−e_i\*−zÊ| ≥ zδ/2, and |e_i−e_j\*−zÊ| ≥ δ/2 for i ≠ j.
- *Step C, e^{−3M^{ζ₁}} ≤ z < z₀.* At a good point |𝒬(t₁,z)| ≥ z^d e^{−3d²M̃^ζ} ≥ exp(−CM^{0.306}). Lemma 6.1 for 𝒬(·,z) itself gives |𝒬(t,z)| ≥ exp(−CM^{0.314}) ≥ e^{−M^ζ/3} for most t. All factors are ≤ 1, so each of them is ≥ e^{−M^ζ/3}.

In both ranges |e+ςe′−E| ≥ 𝔬e^{−M^ζ}, because 𝔬 ≤ 2z, z ≥ ½e^{−M^β} and β < ζ′. No ordering of the eigenvalues is used. The exponents are checked exactly in `checks/main-audit-c/two_exponents.py`.

So the truth of (P)\_M does not depend on the division. In the text the division has a clear purpose, and it is correct: with one exponent ζ for all three statements, Step B needs log(1/z) ≥ 3M^{0.4} and Step C needs log(1/z) below about M^{0.386}. The division treats all z at once.

## 4. How I tried to break the statements

- *Other flat lines.* v(x)±v(y) = E on a segment forces equal smallest periods, E = 0 and T ∈ G_ς. So there are no others.
- *Degenerate critical point on the resonance.* v = sin³2πx has v′(0) = v″(0) = 0. The exponent drops to ½, and the constants do not change for z = 10⁻⁴ … 10⁻¹².
- *Two symmetry lines at once.* For v odd and of type II, y = −x and y = x+½ meet where v′ = 0. Case 2 fixes one triple and uses only 𝔬 ≤ 2z, so a second one does no harm.
- *Many modes with nearly equal energies, z comparable with the gap.* Covered by the product argument of Section 3, for every d ≤ m⁶.
- *Tunnelling, eigenfunctions with several peaks.* In 17 they are excluded only at good points, and only good points are used. In 18.1 no decay of single eigenfunctions is claimed.
- *Vanishing slopes.* (S)\_M removes a small set of t. (F)\_M contains no condition on slopes.
- *Edges.* I checked |E| = E_max, complex energies on the contour, windows that leave Λ, I = ∅ and I = ℤ, d = 0, G_ς = ∅, and z = 0.

## 5. Findings

All four are editorial.

**1. Section 22.6, together with Lemma 14.1: missing credit.** BK (arXiv:1811.09692v2, 24 December 2018), Section 3, is a forerunner of Lemma 14.1(ii). The text does not say so. Severity: attribution only.
*Suggested text:* "That v(x)+v(y) is constant only on the lines y = Tx, T ∈ G₊₁, is BK, Lemma 3.1 (same proof). For symmetric v, two-sided bounds for the maximal derivative of v(x)+v(y) along a line, in terms of its slope and offset, are BK, Lemma 3.4 and Corollary 3.5. A sublevel estimate for 0 < |E| ≤ 3 is BK, Theorem 3.9 (v analytic in |Im z| ≤ 20); there the exponent tends to 0 as E → 0. In Lemma 14.1(ii) E is part of the distance 𝔬_ς, and the constants do not depend on E."

**2. 22.5 item 7, first arrow.** It says "Lemma 14.1, Corollary 14.2 → Section 15". Section 15 uses only Lemma 14.1(i). Severity: editorial, no circle.
*Corrected text:* "Lemma 14.1(i) → Section 15, (A)\_M for M ≥ M₁ (induction over scales) → Lemmas 16.1, 16.2. These and, for the initial scales, Lemma 14.1(ii), (iii) and Corollary 14.2 → Section 17, …"

**3. Definition 19.1 and Lemma 19.2(ii).** Section 19 fixes ω ∈ DC(c₀), but 19.2(ii) speaks of all (ω,x) ∈ ℝ². The lemma is true in both readings, since DC(c₀) is closed. Severity: editorial.
*Suggested addition after Definition 19.1:* "The definition makes sense for every ω ∈ ℝ. It is used in this form in Lemma 19.2(ii)."

**4. Proposition 19.3(i).** It refers to 11.4, which is written for ℓ²(ℤ²). Severity: editorial.
*Corrected text:* "(see 11.4; the proof is the same on ℓ²(ℤ))".

*Optional simplifications.*
- h_Λ(x) on ℓ²(Λ) is a Jacobi matrix, so for real x its eigenvalues are simple. This alone gives the density of simple points used in the proof of 17.3(i), without good points. It also makes the bracket at the end of the proof of (Δ)\_M in 17.5 unnecessary.
- Or replace that proof by the resultant argument of Section 3.
- In 17.1 one could add that "M₂ large" includes ⌈M₂^η⌉ ≥ M₁. So far this is said only in 16.1.

## 6. Numerical tests

These are evidence, not proof. λ = 20, v₁ ~ sin2πx+0.5sin6πx (odd, type II), v₂ ~ sin2πx+0.5sin4πx (odd), both normalized to max|v| = 1. Scripts and outputs are in `checks/main-audit-c`.

| Test | Statement | Outcome |
|---|---|---|
| `lemma14` | 14.1(ii), (14.1) | The only lines with f ≡ 0 are those of G_ς. max\|f\|/𝔡 lies in [0.47, 30] for all sampled parameters. The sublevel measures are nearly the same for z = 10⁻² … 10⁻⁸. |
| `degenerate` | 14.1(ii), v = sin³2πx | For E = 0 the sublevel measure is ~ δ^{1/2}, with the same constants for z = 10⁻⁴ … 10⁻¹². |
| `divided` (60 digits) | 17.3 | The coefficients of z^l, l < d, have relative size ≤ 10⁻⁴⁶, also at complex t and at complex branch points. 𝖱(t,0) = (17.2) = resultant to 12 digits for d = 1, 2, 3. |
| `onepair` (exact, symbolic) | Section 3 above | The d = 2 identities hold with generic s, D (cubic polynomials in x). 𝒬 = z^d·Res(P,P₁) in rational examples for d = 1, 2, 3, 4. |
| `pairs`, all T ∈ G | (P)\_M | M = 32, j = 0, 3, 7. For z = 10⁻² … 10⁻¹⁰ the set where min\|e+ςe′−E\| < ε𝔬 has measure ≤ 3ε at ε = 0.018 and 0.001. (For 𝔬 below e^{−M^β} ≈ 3·10⁻⁴ (P)\_M claims nothing; the test goes further.) |
| `pairs`, avoided crossings | (P)\_M, d = 2 | Gaps 5·10⁻³ … 3·10⁻⁵, z/gap = 0.01 … 100, short windows around the crossing. The fraction with \|e_i−e_j\*−zÊ\| < εz for some i, j is roughly proportional to ε. For z ≤ 0.02 the factor at ε = 0.003 has median 10 and maximum 73. It is larger only where z itself is not small. |
| `green2d` | 18.1, (F)\_M | M = 40: residual ≤ 6.8·10⁻⁵ < e^{−M/5} = 3.4·10⁻⁴ for random E, near resonances and at vanishing slopes. M = 14, E = 0, y = −x+z: the bound holds for z ≥ 10⁻⁵ and fails from about z = 10⁻⁶ downwards. This is far below the threshold e^{−M^{1/5}} = 0.18 of (F)\_M. |
| `onebody` | 19.3 | 1500 random phases: log 𝓁_i ≤ 3.5 suffices for decay e^{−\|n−a_i\|}. The probabilities of a slope or a gap below δ are roughly proportional to δ. |

## 7. Use of my statements in other sections

I checked the places where Sections 20–24 use Sections 13–19. All uses agree with the statements:
- 20.1 and 20.4 use (F)\_M with 𝔬 ≥ e^{−M^{1/5}}. In 20.4 this is 𝔬/2 with 𝔬 ≥ 2e^{−M^{1/5}}, and 24.2 uses the smallest allowed value.
- 20.2 uses Lemma 14.1(ii) with |E−W| ≤ 2E_max.
- 21.1 uses (19.1) and the count in 19.3. 22.1, Step 2, uses (16.1), (t2) and Lemma 18.1. 22.4 uses Lemma 19.2.
- 23.2 says that ω ∈ DC(c₀) enters Section 15 only through Lemma 15.3. This is true.
- 23.3 says that Lemma 14.1(ii) holds for slopes up to 9 with the same proof. This is true, since 9ρ₁ = ρ₀/2.
- 23.6 says that (t3) is used only in step (iv) of 19.3. This is true.

The quotations of BK in Sections 13 and 22.6 agree with the TeX source of arXiv:1811.09692v2 (Theorems 2.2 and 2.3, types I and II). Of the other three papers cited in 22.6 I read only the abstracts; titles, authors and versions are correct.

## 8. Limits of this audit

- VALID means that I could derive every step myself. It is the reading of one auditor, not a formal verification.
- I took the statements of the other sections as given. I also reread the proofs of Lemmas 6.1 and 6.2 and Section 5.1, and agree with them. Section 8 is not used in 13–19.
- "M ≥ C" is not explicit. Since m = ⌈M^{0.001}⌉, the scales of the proof are far beyond any computation. The tests at λ = 20 check the mechanism, not the asymptotic statements.
- I did not look for reports on earlier drafts of the text.
