*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is the first version of `NOTE-TWO-FREQUENCIES.md`; the findings F1 to F9 are corrected in the published version, where [V2] is called [GP2]. Line numbers refer to the audited version. The programs are in `checks/two-frequencies-audit-b`. sha256 of the original report: 41ef165009b9483151a8ee7ce9c1dbfb9e36c21bc4557a105715b3fe3c27ac16.*

# Audit B of `NOTE-TWO-FREQUENCIES.md`: Sections 4–9, 14 and 15

30 December 2026.

Object: the first version of `NOTE-TWO-FREQUENCIES.md`, 99390 bytes, sha256 e0ce66d1f5132dd8641ed743be670e0767bb965f6d6485ad21f3e3fbdcfbbcfb. Companion [V2] = the audited version of `NOTE-GENERAL-POTENTIALS-2.md`, sha256 2c675699…b45c59. I checked both hashes. I did not look for other reports on this text. "Line n" means line n of the object; [BGS], [BK], [JLS] are used as there.

## 1. Result

**My part as a whole: VALID WITH MINOR FIXES.**

Theorem 5 is proved, given Proposition 10.4. I found no gap, and no proof in Sections 4–9 has to be changed. The fixes are:
- one sentence, in the Summary and in Section 14, that says more than Theorem 1 (F1);
- an incomplete list of common parts in Section 15, which also contradicts the header (F2);
- credits that are missing or can be made exact (F3, F6, F7);
- small points of wording (F4, F5, F8, F9).

| Statement | Verdict |
|---|---|
| Section 4 (i), integer translations | VALID |
| Section 4 (ii), constants that depend on ω | VALID |
| (5.1), (5.2), (5.3), (5.4), (5.5) | VALID |
| Lemma 5.2 | VALID |
| Lemma 6.1 (Cartan type) | VALID |
| Lemma 6.2 (Wegner type) | VALID |
| Lemma 6.3 (decay) | VALID |
| Lemma 6.4 (from decay to goodness) | VALID |
| Lemma 7.1 (count at every phase) | VALID, given Proposition 10.4 |
| Proposition 7.2, definition of 𝗆(ω) and ε₀(ω) | VALID |
| Proposition 8.1 (i), with the measurability of F_N | VALID |
| Proposition 8.1 (ii), with (8.2) | VALID |
| The set F (Borel–Cantelli, Fubini) | VALID |
| Lemma 9.1 | VALID |
| Corollary to Lemma 9.1 | VALID |
| 9.2 (generalized eigenfunctions) | VALID |
| 9.3 (localization) | VALID |
| 9.4 (dynamical localization) | VALID |
| **Theorem 5** | **VALID**, given Proposition 10.4 |
| Section 14, remark on the separable form | VALID |
| Section 14, the rest | VALID WITH MINOR FIXES (F1, F3, F4, F6, F7, F8) |
| Section 15 and the header (line 3) | VALID WITH MINOR FIXES (F2) |
| Summary, as far as it concerns my part | VALID WITH MINOR FIXES (F1, F9) |

## 2. Findings

All findings are minor. None of them touches a proof.

### F1. One sentence is stronger than Theorem 1

*Place.* Summary, last sentence of the first paragraph (line 9). Section 14, "What is proved" (line 668): "the result holds in 𝓔₊(ω)".

*What is wrong.* Theorem 1 gives localization only in 𝓘_δ(ω), and only if sup|U|+‖W‖ ≤ ε₀(ω,δ). Nothing is proved about ε₀(ω,δ) for δ → 0. The constants (γ,M_*) of (LD₂) may degenerate when E approaches the complement of 𝓔₊(ω), because one of the exponents L_i vanishes there. So for given U, W one gets localization in those sets 𝓘_δ(ω) for which sup|U|+‖W‖ ≤ ε₀(ω,δ), but not in the whole open set 𝓔₊(ω), except if 𝓔₊(ω) = R.

*How serious.* Wording only. Theorem 1 and the corollaries are stated correctly.

*Corrected text, Summary.*
> More generally, for every δ ∈ (0,1] all energies E whose distance to R∖𝓔₊(ω) is at least δ are localized if sup|U| ≤ ε₀(ω,δ). Here 𝓔₊(ω) is the open set of all energies E for which e₁+e₂ = E, e_i ∈ Σ_i, implies L₁(e₁) > 0 and L₂(e₂) > 0.

*Corrected text, Section 14.*
> If L₁ or L₂ vanishes on a part of the spectrum, the result holds in the sets 𝓘_δ(ω), δ > 0, with a bound ε₀(ω,δ) that depends on δ. The proof does not give one bound for the whole set 𝓔₊(ω).

### F2. The list of common parts is incomplete, and the header contradicts it

*Place.* Header (line 3) and Section 15 (lines 680–685).

*What is wrong.*
1. Section 15 lists only Sections 5–9 and 11. Large parts of Sections 1–4 and of 13.1 are also in [V2].
2. The header says "New are Sections 10–12". Section 15 says that Sections 10 and 12 are new, that Lemma 11.2 is Lemma 13.2 of [V2], and that Lemmas 11.3 and 11.4 are standard. The second version is right.
3. "only (5.3) and (5.5) are changed": the clause "(If m = 0 …)" in Lemma 6.1 is also new.
4. Three changes in Sections 7 and 8 are not listed: σ = c₃/30 (in [V2] the minimum of c₃/30 and σ₀); the exponents [−N³,N³] in the discriminant; 𝒵_N contains the condition for both frequencies.
5. `RESULT.md` is mentioned (line 682) but not identified in this text.

*How serious.* It concerns only the fair description of the text.

*Corrected text, header.*
> Sections 1–4 contain the definitions, the quoted results and the first reductions of [V2], adapted to two frequencies. Sections 5, 6 and 9 are taken from [V2] with small changes, and Sections 7, 8 are adapted from it; they have the same numbers there. New are Sections 10 and 12, parts of Section 11, and 13.2–13.4. Section 15 lists what is common.

*Text to add in Section 15.*
> Also from [V2] are: in Section 1 the operators, the class 𝒰_∞(C_int) with examples (i), (ii), the definition of localization, (DL) with (1.1), and the Lyapunov exponent; in Section 2 the hypothesis (LD₂) (there (LD), for all directions), Theorem 5 (there Theorem R), the paragraph on small sets of excluded frequencies, and the example for equal frequencies ([V2], Proposition 7 (a); [BK], Remark 2.4 (5)); in Section 3 (Q6) and (Q7); Section 4 (ii); the second paragraph of 13.1 ([V2], Section 10). In Sections 7 and 8 also these points are changed: σ = c₃/30, because (LD₂) has the fixed exponent 1/2; the exponents of z lie in [−N³,N³]; 𝒵_N contains the condition for both frequencies.

### F3. Bourgain 2007 is not mentioned

*Place.* Section 14, "Relation to large coupling results" (line 672).

*What is wrong.* J. Bourgain, *Anderson localization for quasi-periodic lattice Schrödinger operators on Z^d, d arbitrary*, Geom. Funct. Anal. 17 (2007), 682–706, is the step between [BGS] and [JLS]: Z^d with d independent frequencies at large coupling. [JLS] credits it on pp. 1–4. I found no open copy and have not read it, so I quote it from [JLS].

*Corrected text.* See F6.

### F4. The non-degeneracy condition is stated too loosely

*Place.* Section 14 (line 672): "V real analytic and non-constant in each variable".

*What is wrong.* [JLS], p. 2, requires that for each j and for *every* value of the other variables the function of x_j is not constant. [BGS], p. 42, says "nonconstant on any horizontal or vertical line". The words in the object also admit V = sin2πx₁·sin2πx₂, which is constant on the line x₁ = 0.

*Corrected text.*
> … with V real analytic and non-constant on every horizontal and every vertical line (for V = v₁(x₁)+v₂(x₂) this means that v₁ and v₂ are not constant).

### F5. Dependence of "N large" in Section 9

*Place.* Section 8, first paragraph (line 280): "In this section and the next one 'N large' and the constants C, c may depend on 𝗊, but not on ω ∈ Ω_𝗊 and not on θ".

*What is wrong.* The number N₀ in Lemma 9.1 depends on ω, θ, U, W, δ_K, p, as Section 9 itself says. This is trivial, but the two sentences contradict each other.

*Text to add after the sentence.*
> In Section 9 the number N₀ depends also on ω, θ, U, W, on K and on p.

### F6. [BGS] is openly available, so the comparison can be exact

*Place.* Section 14 (lines 672, 674) and Remark (2) in Section 10 (line 474): "I have not been able to read", "I have not seen [BGS]".

*What is wrong.* Nothing in the statements: what the object says about [BGS] agrees with the paper. But the paper is open at Project Euclid ([doi 10.1007/BF02392795](https://doi.org/10.1007/BF02392795)), and an exact comparison is better than a second-hand one. It also shows how close Section 10 is to [BGS].

*Corrected text.* It replaces the first half of "Relation to large coupling results" and Remark (2). The author should check it against the sources.
> [BGS] is J. Bourgain, M. Goldstein, W. Schlag, *Anderson localization for Schrödinger operators on Z² with quasi-periodic potential*, Acta Math. 188 (2002), 41–86. Theorem 6.2 there (p. 81): let V be real analytic on the torus and non-constant on every horizontal and every vertical line. For every θ, ε > 0 and λ ≥ λ₀(ε,V) the operator Δ+λV(θ₁+n₁ω₁,θ₂+n₂ω₂) has pure point spectrum with exponentially decaying eigenfunctions for all ω outside a set of measure < ε. J. Bourgain (Geom. Funct. Anal. 17 (2007), 682–706; quoted from [JLS]) extended this to Z^d with d frequencies, and [JLS] to more general families of frequencies. Lines parallel to the axes are sufficient already in [BGS]: Proposition 4.6 (p. 72) at fixed energy, Proposition 5.1 (pp. 73–74) for the elimination of the energy.
>
> Proposition 10.4 is a version of Lemma 3.3 of [BGS] (p. 58). There 𝒜 is a semialgebraic set of degree ≤ B whose horizontal and vertical sections have measure < η, with log B ≪ log N ≪ log(1/η). The frequency ω is in a set Ω_N that does not depend on 𝒜 and whose complement in [0,1]² has measure < N^{−ε} for some small ε > 0 (Lemma 3.1, p. 55). The conclusion is that fewer than N^{1−δ₀} of the points (n₁ω₁,n₂ω₂) mod 1, |n₁|, |n₂| < N, are in 𝒜. In Proposition 10.4 the arithmetic condition (A1), (A2) does not depend on the scale, the exponent 0.7 is explicit, and the dependence on B is polynomial. The idea is the same: many points near a curve of low degree give many small triangles with small area, and the arithmetic condition excludes them.

### F7. A closely related induction theorem should be cited

*Place.* Section 14.

*What is wrong.* W. Liu, *Quantitative inductive estimates for Green's functions of non-self-adjoint matrices*, [arXiv:2007.00578v1](https://arxiv.org/abs/2007.00578v1) (1 July 2020), Analysis & PDE 15 (2022), 2061–2108, is not mentioned.
- Theorem 2.4 is an induction on scales at fixed energy for quasi-periodic operators on Z^d plus an operator of low complexity. The exceptional sets are measured only on sections in the coordinate directions, and the sublinear count is a hypothesis. Remark 2 (1), on the case without the additional operator, says that the property at the initial scales may come from non-perturbative methods. Proposition 7.2 is a statement of the same kind, with approximate inverses in place of Green's functions.
- Lemma 8.8 is [BK], Theorem 5.1, for two different frequencies. It needs only a Diophantine condition on each frequency, but short segments in *all* directions.
- Theorem 3.20 (d = b = 2) is for large coupling and v non-constant on *every* segment. So it does not contain cos2πx₁+cos2πx₂.

None of these contains Theorem 1, and the object does not claim that Proposition 7.2 is new.

*Text to add.*
> An induction theorem at fixed energy of the same kind as Proposition 7.2, for operators with an additional term of low complexity and with exceptional sets measured only in the coordinate directions, is Theorem 2.4 of W. Liu, arXiv:2007.00578v1. Its hypotheses are the estimate at two initial scales and a sublinear count of bad sites.

*Optional.* [BK], p. 1, recall a decoupling result for random operators: if one particle is localized for some λ, then the multi-particle system is localized for small interaction, where the smallness depends on λ. They say that "a similar question in the quasiperiodic case remains largely open". Theorem 1 is a statement of this kind for independent frequencies. This would explain the interest of Theorem 1 better than the comparison with large coupling.

### F8. "is false in general"

*Place.* Section 14, "What is not proved" (line 670).

*What is wrong.* The example shows that part (b) of the definition of localization fails: there is a bounded solution that does not decay. It does not contradict pure point spectrum, and [BK], Remark 2.4 (5), says this explicitly. A reader may misunderstand the sentence.

*Corrected text.*
> For equal frequencies the statement "for every θ and a.e. ω all energies are localized" is false in general, because (b) fails in the example after Corollary 4. (The example does not contradict pure point spectrum; see [BK], Remark 2.4 (5).)

(Remark 2.4 (5) in arXiv v2 prints θ₁ = θ₂ = 1/4. With these phases the function is not a solution; one needs θ₂ = θ₁+½ modulo 1, as in the object.)

### F9. "a semialgebraic set" in the Summary

*Place.* Summary, second paragraph (line 11).

*What is wrong.* Proposition 10.4 is proved for sets given by *one* polynomial inequality on a rectangle, with the factor C(c)B³. The Summary says it for every semialgebraic set and without a factor. Only the special case is used.

*Corrected text.*
> For independent frequencies a set that is given by one polynomial inequality of degree B on a rectangle in [0,1]², and contains no long segments parallel to the axes, contains at most C(ω)B³L^{0.7} of the points …

## 3. Line-by-line check of the proof of Theorem 5

I went through Sections 4–9 six times (one reader). These are the points where a mistake was possible, with the numbers that I obtained.

### 3.1 Section 4

- **(i).** P(ω+l) has the coefficients a₀, a₁+a₀l₂, a₂+a₀l₁, a₃+a₁l₁+a₂l₂+a₀l₁l₂. They are integers and not all 0, because the map is triangular with 1 on the diagonal. Their moduli are ≤ (1+|l|)²𝗁, which is better than the bound in the text. So 𝖣_\*+l = 𝖣_\*. The operator does not change under ω → ω+l, so (LD₂) keeps its constants (γ,M_\*).
- **ε₀ on the parts.** Every ω lies in exactly one cell l+[0,1)², so ε₀ is well defined. No measurability of ε₀ is needed.
- **(ii).** The exceptional set is contained in a countable union of null sets. The delicate point is the exponent of (DL). It is ε₁/200 with ε₁ = min(c₃ε_a/2,σ²/12) and σ = c₃/30, and it does not depend on γ₃ = 1/i. So "an exponent that depends only on C_int" is correct. In [V2] this is different, because there the parts also have σ₀ = 1/i. The rate γ₃/20 of the decay depends on i, hence on ω; the definition of localization allows this.
- **Measurability.** Ω₀, Ω₀^{(i)} and Ω_𝗊 may be non-measurable. The proof never uses a measure of these sets. The exceptional ω lie in the section F(θ) of a Borel set, and F is defined without Ω₀, 𝓔(·) and 𝗊.

### 3.2 Section 5

- (5.1): √2·(1+¼) = 1.77 ≤ 2.
- (5.2): δ_x−(H−E)g lives on Q_{M+1}(x), which has (2M+3)² points.
- (5.4): the minimum is 1−δ_x^⊤T(T^⊤T+κ₀²)^{−1}T^⊤δ_x, and both determinants have degree ≤ 2(2M+1)² in the numbers V(y)−E.
- (5.5): needs e^{−2γ₃M} ≤ 3/16.
- Lemma 5.2: 9/16+1/4 = 13/16 < 1.
- The norm of the approximate inverse is controlled by e^{M^b} with b = 0.95, the same exponent as in (LD₂).
- There is no resolvent expansion in this text. Its place is taken by (5.2), which is iterated in Lemma 6.3 and in Lemma 9.1.

### 3.3 Section 6

Complex energies do not occur in Part I. Only s (Lemma 6.2) and ζ (Section 8) are complex. A(s) = T(s)^⊤T(s) is holomorphic because the transpose has no conjugation, and positivity is used only for real s.

- **Lemma 6.1.** m ≤ 2Ξ/log(7/6) = 12.97Ξ. The Harnack ratio is 2, so log|f/B| ≥ Ξ−4Ξ. sup_ζ∫|s−ζ|^{−1/2}ds = √2 ≤ 2. Finally 3+26K ≤ 30K.
- **Lemma 6.2.**
  - d ≤ 𝔪, because a function in 𝖧₀ is determined by its values at the sites that are not weakly good.
  - r = η²/(4C_A) ≤ ρ₀/4, and r/8 ≥ e^{−4γ₃M₀} if C₇ is large.
  - |det 𝖲(s₁)| ≥ ‖𝖲(s₁)^{−1}‖^{−d} ≥ e^{−2M̃𝔪}.
  - ‖A^{−1}‖ ≤ (9/4)‖𝖲^{−1}‖+2η^{−2}, which is better than the text.
  - The exceptional measure is ≤ (8|I|+2r)e^{−K} ≤ 18e^{−K}.
- **Lemma 6.3.**
  - Merging: Σr_i ≤ 10pl_j+(p−1)(5l_j+1) ≤ 16pl_j.
  - The points n′ in (i) have distance > 8l_j−1 from the other squares, and Q_{l_j+1}(n′) ⊂ S_i⁺. (D2) is used for squares with l₀ ≤ L ≤ N inside Q_N(x₀), as assumed.
  - At most Σ(2r_i+4l_j) ≤ 36pl_j radii are not good.
  - The final exponent is 0.8+0.05+0.0962−1 = −0.0538 < 0. Also c₃/20 = 0.0048 > ϖ = 0.00104.
- **Lemma 6.4.** ‖f‖² = f(x₀), because f is orthogonal to (H−E)g. The gain (γ_{M₀}−γ_N)N ≥ cN^{1−ε₁ϖ} beats the loss CN^{1−ϖ₁}, because ε₁ϖ < ϖ₁.

### 3.4 Section 7

- **First scale and size of U.** (LD₂) enters only for M₂ ≤ M ≤ M₂^{1/ε₁}+1, through (5.5) and Lemma 5.2. There sup|U|+‖W‖ ≤ exp(−2γ₃(M₂^{1/ε₁}+1)) ≤ e^{−2γ₃M}. It is used at all phases θ+n∘ω, in the directions 𝐞₁ and 𝐞₂ and in no other direction.
- **Lemma 7.1, constants.** The error in (7.3) is ≤ 3exp(−M²+γ_MM+M^b). The Taylor error is ≤ (2πe/50)^{d+1} ≤ 0.342^{d+1}. The thresholds are 2−⅛ = 15/8, 15/8−¼ = 13/8 ≥ 3/2, 3/2−¼ = 5/4 and 5/4−⅛ = 9/8 > 1.
- **Lemma 7.1, patterns and degree.** There are at most (2M+1)^{C_int} patterns. For each pattern P the set 𝒜_P is given by *one* inequality of degree ≤ CM⁴ on [0,1]², so B³ = CM^{12}.
- **Lemma 7.1, hypothesis of Proposition 10.4.** By (7.1)_M for i = 1 and i = 2, all horizontal and all vertical segments in 𝒜_P have length ≤ e^{−M^σ} ≤ L^{−20} ≤ c₁L^{−12}. The last step uses L ≥ M⁴ and M ≥ C(ω). The four rectangles are closed and may degenerate; Proposition 10.4 allows this.
- **Lemma 7.1, exponents.** L^{0.7} times the power of M is ≤ L^{0.8} for ε_a = min(1/4,1/(10(C_int+14))).
- **Proposition 7.2.**
  - There is no circle: M₂ ≤ M₀ ≤ M̃ < N, and (7.2)\_{M₀} follows from (7.1)_{M₀} alone.
  - (7.4): ε₁/ε_a ≤ c₃/2 and 2ε₁/σ ≤ c₃/180 < c₃/25.
  - 0.04+0.8+0.04 = 0.88 < 0.9, and 360N³exp(−N^{c₃/25}) ≤ exp(−N^{c₃/30}).
- **Dependence of constants.** M₂(ω) depends on ω only through c(ω) in (A1), (A2) and M_*(ω). It does not depend on θ, n, E ∈ 𝓔(ω), U, W.

### 3.5 Section 8

- **What is frozen.** For given x only ω_i with i = i(x) varies, over |s| ≤ 1 in the scale 1/𝖶. The other frequency and θ are fixed. Near x the i-th phase is (θ_i+sτ)+n_iω⁰_i+(n_i−x_i)s/𝖶 with τ = x_i/𝖶. So a change of the frequency acts like a translation of the phase parallel to an axis, up to an error CM/𝖶. This is why (LD₂) for 𝐞₁ and 𝐞₂ is enough.
- **Steepness.** The line is s ↦ (ω⁰_i+s/𝖶, θ_i+sτ) in the plane of ω_i and θ_i. Its slope is x_i, with 𝖶/4 ≤ |x_i| ≤ 4𝖶. The slope enters in two ways: through the factor 1/|τ| ≤ 4, which with eight unit segments gives 4·8 in (W2), and through the errors CM/𝖶 (potential) and CN/𝖶 (eigenvalue).
- **Where the frozen operator is not enough.** It is used only at the scales M₀ and M̃. At the scale M the error 𝖶^{−1/2} is much larger than e^{−γ_MM}. So M-goodness has to come from Lemmas 6.2–6.4 for the exact operator H(s), and the text does this.
- **Information at the true frequency only.** (7.1) and (7.2) are used only at the frequency ω⁰ and the energy 𝖤(0) ∈ 𝓔(ω⁰). Nothing is needed at neighbouring frequencies, which may lie outside Ω_𝗊 or outside Ω₀. So the argument works for an arbitrary set Ω₀.
- **Both frequencies have to vary.** For one x only one of them is moved. But sites with |x₁| = |x| need ω₁, and the other sites need ω₂. A site x = (0,x₂) is not moved by ω₁ at all. So the method gives "almost every pair" and not "for every ω₂ almost every ω₁".
- **(8.1).** σC₄ = σ²/(4ε₁) ≥ 3, and M̃ ≤ C(log𝖶)^{1/2} because C₄·2ε₁/σ = ½.
- **Measure and union bound.** One-dimensional sections of 𝐁^♭ have measure ≤ e^{−(log𝖶)³}, and there are ≤ CN³𝖶² triples (N′,j,x). The discriminant has ≤ 2N³(2N+1)⁴ zeros z ≠ 0, so |𝒵_N(θ)| ≤ CN^{−92}. The sum is ≤ N^{−2}.
- **Measurability.** 𝐁 is relatively open, 𝐁^♭ is Borel (Tonelli), 𝒵_N is σ-compact. Fubini is applied only to these sets. The definition of 𝐁^♭ avoids every statement on the measurability of Ω_𝗊.
- **(8.2) ⇒ (ii).** If (ω⁰,θ) were in 𝐁, then (8.2) would put it into 𝐁^♭ ⊂ F_N. Correct.
- **Eigenvalue branches.** For |ζ| ≤ 8/𝖶 the number of different eigenvalues is constant and equal to d₀. So the branches are holomorphic, real for real ζ, and keep their order. 5ρ₀ = 5h₀/8 < h₀.
- **Dependence of the null set.** F depends on U, W, C_int, γ₃, v₁, v₂, h₀. It does not depend on 𝗊, 𝓔(·) or K. |F(θ)| = 0 for *every* θ.

### 3.6 Section 9

- **Lemma 9.1.** There are more than i^{1−ε₁}/50 > i^{4/5} disjoint annuli. The distance of E to the spectrum of H^{(N′)} is ≤ Ci^{1/2}e^{−1.25γ₃M₄} ≤ ½e^{−γ₃M₄}. The number E_j^{N′} is in 𝓔(ω), because its distance to K is < δ_K. The final rate is γ₃/8 minus small terms, and ≥ γ₃/10. (i+1)^{100} ≤ 4i^{100} for i ≥ 72. N₀ does not depend on E, ψ, y.
- **Every polynomially bounded solution.** p ≥ 0 is arbitrary; only N₀ depends on it. With K = {E} the corollary covers every energy in the interior of 𝓔(ω), with the rate γ₃/20 for all of them, as (b) requires.
- **9.2, 9.3.** The spectral theorem argument is complete. It gives solutions with growth (1+|n|)^{3/2}, which are covered.
- **9.4.** #𝖩_N ≤ 2(N^{100}+1)². The condition c ≤ ε₁/200 gives ε₁/100 ≥ 2c. As 100c ≤ ε₁/2, the number 2^{100c} is < 1.1, so the polynomial factor and exp(1.1|n|^{100c}) are absorbed in C_*exp(2|n|^{100c}). (1.1) follows as stated.
- **Independence of K.** N₀ and C_* depend on K, the null set does not.

### 3.7 Quoted statements that enter

I also derived Lemmas 10.1, 10.2, 10.3 and Proposition 10.4 again, although they are not my part. I found no error. The exponents are max(1.01/2.01, 2.02/3) = 0.6733 < 0.7. Theorem 5 does not need Lemma 10.1. I did not check Theorem 6.

### 3.8 The remark on the separable form (Section 14)

It is correct. Sections 5–9 use the free potential only through (5.3), its analyticity in each phase and each frequency, and its Fourier truncation. All this holds for V(θ+n∘ω) with V ∈ 𝒜(h₀).

## 4. Comparison with [V2]

I compared Sections 4–9 with [V2] word by word, twice (by a program, then reading every difference). This is the complete list of real changes.

- **Section 4.** (i) is rewritten for (A2); the cells are l+[0,1)²; σ₀ has disappeared.
- **Section 5.** (5.3), (5.5) and the name of the hypothesis.
- **Section 6.** Only the clause "(If m = 0 …)".
- **Section 7.** σ = c₃/30; directions 𝐞₁, 𝐞₂; L ≤ exp(M^σ/20) in place of exp(M^σ/4); Proposition 10.4 with η = L^{−20} in place of [BK], Theorem 5.1; L^{0.7} in place of L^{0.78}; explicit sentences on M₀ ≥ C₇log(2N+3), ε₁ < c₃/2 and |Im s| < h₀; no Diophantine condition in the definition of 𝗆(ω). The last change is harmless, because in Section 8 the arithmetic of ω is used only through (7.1) and (7.2).
- **Section 8.** i(x) and ω[i,s]; sections in the variable ω_{i(x)} and Fubini; 𝒵_N for i ∈ {1,2}; exponents in [−N³,N³]; at most 2N³(2N+1)⁴ zeros; an explicit proof that the number of different eigenvalues is d₀ on the whole disc; τ = x_i/𝖶; eight unit segments and the factor 4·8.
- **Section 9.** References, short explanations, and the remark that ε₁ depends only on C_int.

Every change that two frequencies force is made at every place. I found no remaining formula with one frequency.

## 5. Second derivation of the most critical step

The most critical step is Section 8. There the argument for one frequency changes most, and there a hidden measurability problem would be fatal. I derived the elimination of the energy a second time by another method. It uses no frozen operator, no holomorphic branches, no set 𝐁^♭ and nothing from Section 6. It uses (5.1), (5.3), (5.4), and (7.1)_M at the true frequency and the true energy.

**Quoted.**
- [BGS], Theorem 7.2 (p. 84): projections of semialgebraic sets of degree B in Rⁿ have degree ≤ B^{C(n)}.
- [BGS], Proposition 5.1 (pp. 73–74): let 𝒜 ⊂ 𝕋⁴ be semialgebraic of degree < B, let all sections of 𝒜 in the variables θ₁ and θ₂ (all other variables fixed) have measure < η, and log B ≪ log K ≪ log(1/η). Then for all ω outside a set of measure < K^{−1/100} no point (ω,n₁ω₁,n₂ω₂) mod Z⁴ with max(|n₁|,|n₂|) ≍ K is in 𝒜.

**Statement.** There is an absolute constant C₅ with the following property. Put 𝖶 = N^{C₅} and M = ⌈(log𝖶)^{C₄}⌉, σC₄ ≥ 3. Let U, W, 𝗊, Ω_𝗊 be as in Section 8, θ ∈ [0,1]², N ≥ N(𝗊). There is a semialgebraic set 𝒢_N ⊂ [0,1]², |𝒢_N| ≤ N^{−2}, that depends on θ, U, W but not on 𝗊, 𝓔(·), such that: if ω ∈ Ω_𝗊∖𝒢_N and E = E_j^{N′}(ω,θ) ∈ 𝓔(ω), N/2 ≤ N′ ≤ N, then all x with 𝖶/4 ≤ |x| ≤ 4𝖶 are *fairly* M-good for (H_{ω,θ,U,W},E).

**Proof.**

1. *The eigenvalue is semialgebraic in ω.* Fix N′ in steps 1–3. In the matrix H̃^{(N′)}_{ω,θ} replace e^{2πikn_iω_i}, |kn_i| ≤ N³, by its Taylor polynomial of degree 50N³, and take real parts. The eigenvalues change by ≤ e^{−N²}; call the new ones Ê_j(ω). Let χ(ω,E) be the characteristic polynomial, D ≤ (2N+1)² its degree in E. All its roots are real. So by Descartes' rule the number of roots > E is the number of sign changes in (χ,∂_Eχ,…,∂_E^Dχ)(ω,E). Hence {E ≥ Ê_j(ω)} is the union, over all sign vectors s with at most D−j changes, of the sets {s_k∂_E^kχ ≥ 0 for all k}. The set {E ≤ Ê_j(ω)} is similar. So the graph of Ê_j is a closed semialgebraic set of degree ≤ CN⁷.

2. *The bad set.* For a pattern P let J_P^{pol}(ω,φ,E) be as in Lemma 7.1, now with Taylor polynomials of degree 100M³ in (ω,φ). It is a quotient of polynomials of degree ≤ CM⁵ with positive denominator. Put μ = e^{−2γ_MM}, f(ω,φ) = J_P^{pol}(ω,φ,Ê_j(ω)) and η₁ = 2exp(−(log𝖶)³). For ω, φ ∈ [0,1]² and P = P_x the number f(ω,φ) differs from 𝒥_{M,γ_M}(x;H_{ω,φ−x∘ω,U,W},E_j^{N′}(ω,θ)) by at most (⅛+¼)μ. Let 𝒜_{P,j} be the set of all (ω,φ) ∈ [0,1]⁴ with f(ω,φ) ≥ (3/2)μ such that for i = 1 and i = 2 there is t ∈ [0,η₁] with

   φ_i+t ≥ 1 or f(ω,φ+t𝐞_i) ≤ (23/16)μ.

   This is the projection of a closed semialgebraic set in R⁷ (variables ω, φ, E, t₁, t₂) of degree ≤ CN⁷. So its degree is ≤ N^C.

3. *Sections.* Fix ω and the coordinate of φ different from φ_i. The set {φ_i : f ≥ (3/2)μ} has at most CM⁵ components [α,β]. If φ_i ∈ [α,β] and (ω,φ) ∈ 𝒜_{P,j}, then φ_i ≥ β−η₁ or φ_i ≥ 1−η₁. So the section has measure ≤ (CM⁵+1)η₁ =: η, and log(1/η) ≥ ½(log𝖶)³.

4. *Measure.* Let 𝒢_N be the set of all ω such that (ω,θ+x∘ω mod 1) ∈ 𝒜_{P,j} for some N′, j, P and some x with 𝖶/4 ≤ |x| ≤ 4𝖶. Apply [BGS], Proposition 5.1, to the translates of 𝒜_{P,j} by θ (four pieces). There are ≤ N⁴ triples (N′,j,P). So |𝒢_N| ≤ CN⁴𝖶^{−1/100} ≤ N^{−2} if C₅ is large enough.

5. *Conclusion.* Let ω ∈ Ω_𝗊∖𝒢_N, E = E_j^{N′}(ω,θ) ∈ 𝓔(ω), M ≥ 𝗊. Suppose that x, 𝖶/4 ≤ |x| ≤ 4𝖶, is not fairly M-good for (H_{ω,θ,U,W},E). Let P = P_x and φ = θ+x∘ω mod 1. Then f(ω,φ) ≥ (2−3/8)μ > (3/2)μ. As (ω,φ) ∉ 𝒜_{P,j}, for one i we have φ_i+t < 1 and f(ω,φ+t𝐞_i) > (23/16)μ for all t ∈ [0,η₁]. So 𝒥_{M,γ_M}(x;H_{ω,θ+t𝐞_i,U,W},E) ≥ (17/16)μ > μ, and x is not M-good on a segment of length η₁. By (7.1)_M for ω and E we get η₁ ≤ e^{−M^σ} ≤ exp(−(log𝖶)³) = η₁/2, a contradiction. ∎

**What this confirms.**
- The structure of Proposition 8.1, and that (LD₂) for the two directions 𝐞₁, 𝐞₂ is sufficient.
- That (7.1) is needed only at the true frequency and energy, so Ω₀ may be arbitrary.
- That the exceptional set may depend on θ, U, W but not on K.
- Lemma 9.1 needs only "fairly M-good", by (5.1). So Section 9 works with C₅ in place of 100, also in (DL), and with c ≤ ε₁/(2C₅).

It does not confirm the number 100. That number comes from the better measure estimate in the text, which I checked directly (3.5).

Lemma 2.4 of [JLS] (r = l = 2, J = 2) can replace Proposition 5.1 of [BGS] for sites with |x₁|, |x₂| ≥ 𝖶^{1/2}. The remaining sites follow from the case r = l = 1 of the same lemma and Fubini.

## 6. Attempts to break the statements

1. **U = W = 0, separable eigenfunctions.** The products φ_a⊗χ_b are eigenfunctions with E = e_a+f_b. Part (b) would fail if one E had infinitely many representations, because then infinite sums of products can be bounded without decay. For equal frequencies and θ₂ = θ₁+½ this happens: E = 0, Ψ(n) = (−1)^{n₁} on the diagonal. For independent frequencies I know no mechanism that forces it, and (A2) excludes ω₁ = ω₂.
2. **Resonances e₁+e₂ = e₁′+e₂′.** A finite number of coincidences is compatible with Theorem 1, which does not claim simple eigenvalues. Near-coincidences at large distance are handled by Proposition 8.1.
3. **ω₁ close to ω₂.** By (A2) with (0,1,−1,0), |ω₁−ω₂| ≥ c(ω). So c(ω) → 0, M₂(ω) → ∞ and ε₀(ω) → 0 as ω₁−ω₂ → 0. For |ω₁−ω₂| small the function Ψ, cut off, is an approximate eigenfunction on a long but finite part of the diagonal. This only makes C_ψ large.
4. **One constant potential.** If v₁ is constant, then L₁ = 0 on Σ₁, 𝓔₊(ω) does not meet Σ₁+Σ₂, and nothing is claimed on the spectrum for U = W = 0. This is right, because the operator is then not localized.
5. **Interactions that are too complex.** U(n) = εcos2πn₁α with irrational α is not in 𝒰_∞(C_int): at precision e^{−M²} it has more than polynomially many patterns. Periodic and Sturmian type U are allowed. This agrees with [BK].
6. **Symmetric phases.** v_i even and θ = 0 give mirror pairs of states. This affects only C_ψ, and the null set of ω may depend on θ.
7. **Order of the quantifiers.** The text never claims that one null set of ω works for all θ or for all U. Correct.
8. **Delocalized pairs in numerical work.** K. Frahm and D. Shepelyansky, [arXiv:1509.02788v2](https://arxiv.org/abs/1509.02788v2) (29 October 2015), report delocalized pairs of two interacting particles in the localized phase of the Harper model. Their case is λ_i = 1.25 in the notation of Corollary 2, equal frequencies, and a strong interaction (for contact interaction U = 4.5, 7.2, 7.8). This is no contradiction, because Theorem 1 needs a small interaction and independent frequencies. It suggests that a smallness condition on U cannot simply be dropped at fixed coupling.

Theorem 1 passed all these tests.

## 7. Numerical tests (sanity checks, not proof)

Scripts and outputs are in `checks/two-frequencies-audit-b`.

- **Formulas of Sections 5, 6.** (5.4): 200 random cases, relative difference ≤ 1.2·10^{−10}. (5.2): 2000 cases without violation. Lemma 6.1: 1200 polynomials without violation; this test is not sharp, because the constant 30 is generous. Block inverse in Lemma 6.2: at most half of the bound.
- **Section 8.** The difference between the potentials of H(s) and of the frozen operator is ≤ 0.4983·Lip·2M/𝖶 in 2000 random cases (Lip is the Lipschitz constant of the potential). For N = 1, in exact arithmetic, the discriminant has 28, 48 and 72 different zeros z ≠ 0 for three choices of U; the bound of the text is 162.
- **Proposition 10.4.** Largest number of points near about 8000 lines and parabolas without horizontal pieces: for L = 100, 1000, 10000 it is 16, 38, 52 for independent frequencies and 201, 2001, 20001 for equal ones. L^{0.7} is 25, 126, 631.
- **(LD₂).** Independent frequencies, λ = 2, γ = ¼, fraction of bad t on lines parallel to the axes: ≤ 0.038, 0.008, 0.007, 0.004 for M = 4, 8, 10, 12. e^{−√M} is 0.135, 0.059, 0.042, 0.031.
- **(7.2).** Sites of Q₄₀(0) that are not fairly M-good, θ₂ = θ₁+½, E = 0, U = 0, for M = 4, 6, 8, 10, 12, 14: 79, 45, 29, 12, 1, 0 for independent frequencies. For equal frequencies all 81 diagonal sites are bad for every M.
- **Eigenfunctions on [−20,20]², λ = 2, four choices of U.** The radius that contains the mass 1−10^{−6} is at most 19 for independent frequencies and at most 22 for |ω₁−ω₂| = 0.0087. For equal frequencies and θ₂ = θ₁+½ some states fill the whole box.

## 8. Literature and credits

- **What I read.** [BGS]: pp. 41–42, 55–59, 72–81, 83–84. [BK]: [arXiv:1811.09692v2](https://arxiv.org/abs/1811.09692v2) (24 December 2018), Sections 1, 2 and Theorem 5.1. [JLS]: [arXiv:1908.03805v1](https://arxiv.org/abs/1908.03805v1) (10 August 2019), Section 1 and Section 2 up to Lemma 2.4. W. Liu: arXiv:2007.00578v1, the statements named in F7 and their context.
- **Compared with the sources and correct:** the statements in the object on [BK] (Definition 2.1, Remark 2.4 (4), (5), Section 2.4), on [JLS] (Theorem 1.1 apart from F4, p. 4), and the second-hand statements on [BGS].
- **[BGS].** Credited fairly, also for the idea of Section 10. It can be quoted exactly (F6).
- **[BK].** Credited fairly. Journal reference: Geom. Funct. Anal. 29 (2019), 3–43.
- **Bourgain 2007.** Missing (F3).
- **[JLS].** Credited fairly, with one loose condition (F4). Journal reference: Geom. Funct. Anal. 30 (2020), 457–481.
- **W. Liu, arXiv:2007.00578.** Missing (F7).
- **Novelty.** On 30 December 2026 I searched the arXiv listings (math-ph, math.SP), OpenAlex, zbMATH Open and the web for two or several interacting quasi-periodic particles. In OpenAlex I also went through the titles of all works that cite [BK] (22), [JLS] (53) or W. Liu's paper (44). I found no text that contains Theorem 1. This is not a proof of novelty. The claim in Section 14, that fixed coupling is the new point, agrees with what I found.
- **List of common parts.** Incomplete (F2).

## 9. Limits of this audit

- One reader made all passes. The second derivation in Section 5 is independent of the text in its method, not in its reader.
- I did not check Theorem 6. I used Proposition 10.4 as given; I also derived it again and found no error.
- I have not read Bourgain 2007.
- In Section 5 I quote Proposition 5.1 and Theorem 7.2 of [BGS] without checking their proofs.
- The numerical tests are on small boxes and small scales.
