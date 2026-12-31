*Written on 30 December 2026 by an AI agent (Grok Bot using Grok Build). Two other AI agents audited complementary parts of this text in a hostile way: `AUDIT-A-ALL-ENERGIES.md` (Sections 1 to 5 and 9: valid) and `AUDIT-B-ALL-ENERGIES.md` (Sections 6, 7, 8 and 10: valid with minor fixes, which concern wording, quantifiers in Section 10, and credit). Their corrections are made in the text. The text is not refereed, and no human has checked it. sha256 of the audited version: 3f7ef748127a15bd672ec7c36f6f1b8952ded428169435defe4eea538f509f47.*

# Two weakly interacting almost Mathieu particles with equal couplings: localization at all energies for almost every phase, if the interaction is small depending on the phase difference, and failure of dynamical localization at resonant phase differences

## 0. Summary

**Result.** Let H = h_λ(θ₁)⊗1+1⊗h_λ(θ₂)+U on ℓ²(Z²), where h_λ is the almost Mathieu operator with λ > 1 fixed and U is an interaction that decays exponentially in |n₁−n₂| and has low complexity in the direction of the diagonal (class 𝒱(C_int) in 1.1). Examples are all pair interactions U(n) = u(n₁−n₂) with |u(d)| ≤ Ce^{−c|d|}, and all interactions of finite range in the class of Bourgain and Kachkovskiy. For every η ∈ (0,½] there is ε_η > 0, depending on η, λ and C_int only, such that sup|U| ≤ ε_η implies: for every phase difference φ = θ₂−θ₁ with ‖φ−½‖ ≥ η, for instance for two particles in the same potential (φ = 0), and for all (ω,θ₁) ∈ [0,1]² outside a set of measure ≤ η the spectrum of H is pure point, all generalized eigenfunctions, **at all energies including a neighbourhood of E = 0**, decay exponentially, and H is dynamically localized: all moments of e^{−itH}δ_n are bounded in time (Theorem 1, Corollary 2). The conditions are Diophantine conditions on ω and on θ₂−θ₁−½ relative to ω, and (ω,θ₁) has to avoid a null set that depends on U; how small U has to be is, for fixed ω, estimated in terms of the constant in the condition on θ₂−θ₁ (1.3). Some condition on θ₂−θ₁ is necessary:

**Second result (obstruction).** For θ₂−θ₁ ∈ ½+Zω the symmetry cos2π(x+½) = −cos2πx produces a true resonance. If for instance θ₂ = θ₁+½ and U = ε·1[n₁ = n₂], then for all ε outside a countable set the operator H is not dynamically localized: sup_tΣ_m(1+|m|)^q|⟨δ_m,e^{−itH}δ_n⟩|² = ∞ for n₁ = n₂ and all q > 1 (Theorem 3; for this contact interaction it is contained in the paper P412 of this project), while for ε = 0 (λ > 1, Diophantine ω, a.e. θ₁) this supremum is finite. The countable set depends on λ, ω, θ₁. So for these phase differences and a.e. θ₁ an arbitrarily weak interaction can destroy dynamical localization.

For interactions that decay away from the diagonal, and for nonresonant phase differences, this completes `RESULT.md` (called V1 here), where the energies |E| < δ had to be excluded for equal couplings.

**Status.** The proof is complete and uses V1 for the tools listed in 1.4. The new parts are Sections 2–7 and 9; Section 8 follows V1 with the changes written out; the uniform statement 8.4 and the dynamical localization 8.6 are not in V1. No numerical computation is used.

## 1. Model, theorem, and what is taken from version 1

**V1** denotes the file `RESULT.md` in the same folder. Its notation is kept, and its statements are cited by their numbers there, for example [V1, Lemma 6.2]. We use V1 only for λ₁ = λ₂ = λ.

**1.1 Notation.** ‖x‖_𝕋 is the distance of x ∈ R to Z; |n| = max(|n₁|,|n₂|) on Z²; Q_M(x) = {y ∈ Z² : |y−x| ≤ M}; |A| is Lebesgue measure. For λ > 1 let h(x) = h_λ(x) act on ℓ²(Z) by (h(x)ψ)(n) = ψ(n+1)+ψ(n−1)+2λcos2π(x+nω)ψ(n). For ω ∈ R, θ = (θ₁,θ₂) ∈ R² and bounded U: Z² → R let

  H_{ω,θ,U} = h(θ₁)⊗1+1⊗h(θ₂)+U on ℓ²(Z²),

i.e. (Hψ)(n) = Σ_{|m₁−n₁|+|m₂−n₂|=1}ψ(m)+[2λcos2π(θ₁+n₁ω)+2λcos2π(θ₂+n₂ω)+U(n)]ψ(n). Let τ = 1.01, DC(c) = {ω : ‖kω‖\_𝕋 ≥ c|k|^{−τ} for all k ≠ 0}, DC_\* = ∪_{c>0}DC(c), E_max = 4λ+5.

**Interactions.** For U: Z² → R and R ∈ {0,1,2,…}∪{∞} let U_R(n) = U(n) if |n₁−n₂| ≤ R and U_R(n) = 0 if |n₁−n₂| > R. Let C_int ≥ 3 be an integer. We write U ∈ 𝒱(C_int) if

- (1.1) |U(n)| ≤ C_int·e^{−|n₁−n₂|/C_int} for all n ∈ Z²;
- (1.2) for all integers M ≥ 1, R ≥ 0 there are at most (2M+2R+1)^{C_int} different functions among the restrictions of U_R(n+·), n ∈ Z², to Q_M(0).

*Examples.* (i) U(n) = u(n₁−n₂) with |u(d)| ≤ C′e^{−|d|/C′}, C′ ≥ 1: this is an arbitrary exponentially decaying pair interaction. Here U ∈ 𝒱(C_int) for every C_int ≥ max(3,C′). [U_R(n+·) on Q_M(0) is determined by n₁−n₂, and it is 0 if |n₁−n₂| > R+2M; so at most 4M+2R+2 functions occur.]
(ii) Let C′ ≥ 1 be an integer and U ∈ 𝒰(C′) in the sense of V1 (and BK, Definition 2.1): for every M ≥ 1 there are at most (2M+1)^{C′} different functions among the restrictions of U(n+·), n ∈ Z², to Q_M(0). If |U| ≤ 1 and U has finite range, U(n) = 0 for |n₁−n₂| > C′, then U ∈ 𝒱(C′+3). [For |n₁−n₂| ≤ C′ < C_int = C′+3 we have C_inte^{−|n₁−n₂|/C_int} ≥ C_int/e ≥ 1. The restriction of U_R(n+·) to Q_M(0) is determined by that of U(n+·) and by n₁−n₂, and it is 0 if |n₁−n₂| > R+2M; so at most (2M+1)^{C′}(4M+2R+1)+1 functions occur.] In the same way products of (i) with functions from 𝒰(C′), for example with periodic functions of n, are in a class 𝒱(C_int).
With U also ηU, |η| ≤ 1, is in 𝒱(C_int). So in Theorem 1 the condition on sup|U| can always be reached by a small coupling constant.
(iii) A function U ∈ 𝒰(C′) has only finitely many values (take M = 1). So if U tends to 0 uniformly as |n₁−n₂| → ∞, then it has finite range. In the class of BK the condition (1.1) therefore only says that the interaction disappears when the two particles are far from each other. (The class 𝒰(C′) contains also functions without this property, for example periodic ones. For them see Section 10.)

**1.2 The theorem.** A function ψ on Z² is called *polynomially bounded* if sup_n|ψ(n)|(1+|n|)^{−p} < ∞ for some p.

**Theorem 1.** Let λ > 1 and C_int ≥ 3. There is a function 𝗆 = 𝗆_{λ,C_int}: [0,1]×R → {2,3,…}∪{∞}, 1-periodic in the second variable and with closed sets {𝗆 ≤ 𝗊}, such that the following holds.

(0) For ω ∈ DC_*∩[0,1] there is a constant C(ω) = C(ω,λ,C_int) such that for all φ ∈ R

  𝗆(ω,φ) ≤ C(ω)(1+log(1/c₀))^{C₁₇} if c₀ := min{½, inf_{j∈Z}(1+|j|)^τ‖φ−½−jω‖_𝕋} > 0,  (1.3)

where C₁₇ depends only on C_int; and 𝗆(ω,φ) = ∞ if c₀ = 0 or ω ∉ DC_*. The condition c₀ > 0 is true for a.e. (ω,φ), and for every fixed φ ∉ ½+Z for a.e. ω.

Let U ∈ 𝒱(C_int).

(a) For every θ ∈ R² and a.e. ω ∈ [0,1] with 𝗆(ω,θ₂−θ₁) < ∞ and sup|U| ≤ exp(−𝗆(ω,θ₂−θ₁)) the spectrum of H = H_{ω,θ,U} is pure point, and every polynomially bounded ψ ≢ 0 with Hψ = Eψ, E ≠ 0, satisfies |ψ(n)| ≤ C_ψe^{−c|n|}, c = γ₃/20 = (log λ)/4000.

(b) For all (ω,φ) with 𝗆(ω,φ) < ∞ and sup|U| ≤ exp(−𝗆(ω,φ)), and for a.e. t ∈ R the equation H_{ω,θ,U}ψ = 0, θ = (t,φ+t), has no polynomially bounded solution ψ ≢ 0.

(c) Let φ ∈ R. For a.e. (ω,t) ∈ [0,1]×R with 𝗆(ω,φ) < ∞ and sup|U| ≤ exp(−𝗆(ω,φ)) the spectrum of H = H_{ω,θ,U}, θ = (t,φ+t), is pure point, and every polynomially bounded solution ψ ≢ 0 of Hψ = Eψ, for every E ∈ R, decays exponentially, with the rate c of (a). So there is Anderson localization at all energies. The same is true for a.e. (ω,θ) ∈ [0,1]×R² with 𝗆(ω,θ₂−θ₁) < ∞ and sup|U| ≤ exp(−𝗆(ω,θ₂−θ₁)).

(d) (Dynamical localization.) For a.e. (ω,t) and for a.e. (ω,θ) as in (c), for all n ∈ Z² and q ≥ 1

  Σ_{m∈Z²}exp((log(1+|m|))^q)·sup_f|⟨δ_m,f(H_{ω,θ,U})δ_n⟩| < ∞,  (1.4)

where the supremum is over all Borel functions f: R → C with |f| ≤ 1. In particular sup_{s∈R}Σ_m(1+|m|)^q|⟨δ_m,e^{−isH}δ_n⟩|² < ∞ for all q > 0 (s is the time). Away from the energy 0 there is more: for every θ ∈ R², for a.e. ω as in (a), for all δ > 0 and n ∈ Z²

  Σ_{m∈Z²}exp(|m|^{c₁₈})·sup_f|⟨δ_m,(f·1_{|E|≥δ})(H_{ω,θ,U})δ_n⟩| < ∞,  (1.5)

where c₁₈ > 0 depends only on C_int.

**Corollary 2.** Let λ > 1, C_int ≥ 3. For every η ∈ (0,½] there is ε_η = ε_η(λ,C_int) > 0 with the following property. Let U ∈ 𝒱(C_int), sup|U| ≤ ε_η, and let φ ∈ R with ‖φ−½‖\_𝕋 ≥ η. Then for all (ω,t) ∈ [0,1]² outside a set of measure ≤ η the operator H_{ω,θ,U}, θ = (t,φ+t), has pure point spectrum, all its polynomially bounded generalized eigenfunctions, at all energies, decay exponentially, and (1.4) holds for all n and q. In particular:
(i) for φ = 0 this is a statement about two particles in the same potential 2λcos2π(t+nω). Here the condition on φ is automatic: 𝗆(ω,0) < ∞ for every ω ∈ DC_\*∩[0,1], since ‖½+jω‖_𝕋 ≥ ½‖2jω‖_𝕋. So by Theorem 1 the conclusion holds for a.e. (ω,t) with sup|U| ≤ exp(−𝗆(ω,0));
(ii) the same conclusion holds for all (ω,θ) ∈ [0,1]³ outside a set of measure ≤ 3η.

**Remarks.** (0) In BK, Section 1, it is recalled that in the random case localization of one particle implies localization of the many-particle system for sufficiently small interactions of finite range, where the smallness depends on λ, and it is said that "a similar question in the quasiperiodic case remains largely open". For two particles in almost Mathieu potentials with equal couplings and for interactions U ∈ 𝒱(C_int), Corollary 2 gives a positive answer for most phases and frequencies, in the whole region λ > 1 of one-particle localization and at all energies. It is weaker than the almost sure statement for random potentials: for a fixed bound of sup|U| a set of phases and frequencies of small measure is left out. A statement for a.e. (ω,θ) is Theorem 1 (c), (d), but there the bound for sup|U| depends on (ω,θ₂−θ₁). (For unequal couplings and for other potentials see V1 and `NOTE-GENERAL-POTENTIALS-2.md` in the same folder.)

(1) V1 proves this for the energies |E| ≥ δ, with ε₀ depending on δ, for all U ∈ 𝒰(C_int) (no decay is needed there) and with 𝗆 depending on ω only. The new point is the neighbourhood of E = 0. The interactions of example (i) for which u has infinite support and the dynamical statement (d) are new also for |E| ≥ δ.

(2) *A condition on θ₂−θ₁ is necessary.* Let θ₂−θ₁ ≡ ½+kω mod 1 for some k ∈ Z and U(n) = u(n₁−n₂). Then for every θ₁ the function

  ψ(n) = (−1)^{n₂} for n₁−n₂ = k, ψ(n) = 0 otherwise,

solves Hψ = u(k)ψ. [On the line n₁−n₂ = k we have θ₂+n₂ω ≡ θ₁+n₁ω+½, so the two cosines cancel, and all neighbours are off the line. At a point with n₁−n₂ = k±1 the two neighbours on the line contribute with opposite signs.] For U = 0 this is BK, Remark 2.4(5) (the phases printed there contain a sign error). So for these phases there is a bounded solution without decay, for arbitrarily small U. Theorem 3 in Section 9 shows more: for every k there are arbitrarily weak interactions, for instance ε·1[n₁−n₂ = k] with ε outside a countable set, for which dynamical localization fails if θ₂−θ₁ = ½+kω. So for these phase differences (d) is not true under any condition of the form sup|U| ≤ ε₀ with ε₀ > 0.

(3) *A null set of θ₁ has to be excluded at E = 0, for every θ₂−θ₁.* If θ₁+θ₂+pω ≡ ½ mod 1, then ψ(n) = (−1)^{n₂} for n₁+n₂ = p, ψ(n) = 0 otherwise, solves H_{ω,θ,0}ψ = 0. It solves also H_{ω,θ,U}ψ = 0 if U(n) = u(n₁−n₂) and u(d) = 0 for all d ≡ p mod 2 (for instance p = 0 and u(d) = u₀ for |d| = 1, u(d) = 0 otherwise). So "a.e. t" in (b) and "E ≠ 0" in (a) cannot be dropped. The two solutions in (2) and (3) come from the two symmetries cos2π(½+x) = −cos2πx and cos2π(½−x) = −cos2πx, and Theorem 1 is consistent with both: in (2) c₀ = 0 and 𝗆(ω,θ₂−θ₁) = ∞, so that nothing is claimed; in (3) for given ω and φ = θ₂−θ₁ the number t = θ₁ is in the countable set {t : 2t+φ+pω ∈ ½+Z for some p ∈ Z}, and (b), (c), (d) are statements for a.e. t.

(4) The smallness condition depends on the phases through θ₂−θ₁ only. It becomes stronger when θ₂−θ₁ approaches one of the resonant values ½+kω: by (1.3) it is enough that log(1/sup|U|) is larger than C(ω) times a fixed (large) power of 1+log(1/c₀). In other words, let ω ∈ DC_*∩[0,1] and 𝗌 = sup|U| ≤ ½. The condition 𝗌 ≤ exp(−𝗆(ω,φ)) is satisfied if ‖φ−½−jω‖_𝕋 ≥ exp(1−(log(1/𝗌)/C(ω))^{1/C₁₇})·(1+|j|)^{−τ} for all j ∈ Z. The set of all φ ∈ [0,1] that violate this has measure ≤ C·exp(−(log(1/𝗌)/C(ω))^{1/C₁₇}); this is smaller than every power of 1/log(1/𝗌), but larger than every power of 𝗌.

(5) As in V1, the null sets depend on U.

**1.3 Constants.** C, c, C₁, … are positive constants. In Sections 2 and 3 they depend on λ and ω only, from Section 4 on also on C_int. In Sections 2–7 they never depend on E, θ, U, s, t, on the number c₀ in (Φ) or on scales. (In Section 8 the dependence on ω and φ matters; there it is discussed.) We put

  γ₂ = ½log λ, γ₃ = γ₂/100, b = 0.95, ϖ = 1/960, γ_M = ½γ₃(1+M^{−ϖ}), σ₀ = 0.01, σ = 10^{−4}, c₃ = (20/21)^{48} = 0.0961….

(The numbers σ₀ and σ are chosen anew, they differ from those of V1.)

**1.4 What is used from V1.** *Definitions:* the integrated density of states 𝒩 of h and the spectrum Σ of h; the functions w, v, v₂, G, Π of [V1, Section 4] (only in the proof of Proposition 2.1); 𝒥_{M,γ}(x;H,E), M-good, fairly M-good, weakly M-good ([V1, 5.1]):

  𝒥_{M,γ}(x;H,E) = min{‖(H−E)g−δ_x‖²+e^{−2γM−2M^b}‖g‖² : g real, supp g ⊂ Q_M(x)};

x is M-good if 𝒥_{M,γ_M} ≤ e^{−2γ_MM}, fairly M-good if 𝒥_{M,γ_M} ≤ 2e^{−2γ_MM}, and weakly M-good if there is a real g, supp g ⊂ Q_M(x), with ‖(H−E)g−δ_x‖ ≤ 2e^{−γ_MM}, ‖g‖ ≤ 2e^{M^b}.

*Statements:*
- [V1, Section 3]: 𝒩 is ½-Hölder continuous; for x ∈ DC_ω(κ) the normalized real eigenfunction Ψ_x of h(x) with eigenvalue ℰ(x) ∈ Σ, |Ψ_x(n)| ≤ C₁κ^{−2}e^{−γ₂|n|} (3.7); x ∈ DC_ω(κ) ⇒ x+aω ∈ DC_ω(κ(1+2|a|)^{−τ}) (3.6); completeness of the shifted eigenfunctions for a.e. x (3.8); 𝒩(ℰ(x)) = 1−2‖x‖_𝕋 (3.9). These rest on quoted theorems of Avila–Jitomirskaya, Leguil–You–Zhao–Zhou and Ge–You–Zhou, see [V1, Section 2].
- [V1, Prop. 4.1] and its proof, for Proposition 2.1.
- [V1, (5.1)–(5.4)] (perturbation of goodness; decay from goodness; covariance; 𝒥 as a quotient of polynomials) and [V1, Lemma 5.2] (stability under small U).
- [V1, (6.1)]: if n is weakly M-good for (H,E), then |u(n)| ≤ 2e^{M^b}‖1_{Q_M(n)}(H−E)u‖+2e^{−γ_MM}‖u‖ for all u ∈ ℓ²(Z²). [Take the scalar product of u with (H−E)g−δ_n.]
- [V1, Lemma 6.1] (Cartan), [V1, Lemma 6.2] (Wegner), [V1, Lemmas 6.3, 6.4] (decay, goodness at the next scale).
- (Q5) of V1: Bourgain–Kachkovskiy, arXiv:1811.09692v2, Theorem 5.1 and Remark 5.2 (the number of lattice points in semialgebraic sets that contain no long segments), used as in [V1, Lemma 7.1].
- [V1, Sections 8, 9] for the elimination of the energy (the changes are written out in Section 8), and [V1, 9.2] (existence of polynomially bounded generalized eigenfunctions, Berezanskii–Schnol).

**1.5 Plan and idea of the proof.** For E ≠ 0 the proof of V1 works with constants that depend on |E|. Near E = 0 it fails for one reason. Since cos2π(x+½) = −cos2πx, the free operator H₀ = H_{ω,θ,0} has the eigenvalues ℰ(θ₁+aω)+ℰ(θ₂+cω), and all those with a+c = p are close to 0 if θ₁+θ₂+pω is close to ½ mod 1. So for such θ a whole antidiagonal {n₁+n₂ = p} consists of resonant sites, and the count of bad sites, which is the basis of the induction, is false.

We fix φ = θ₂−θ₁ and use t = θ₁ as the only random parameter. Under the condition on φ in (0) the *diagonals* are never resonant, and the antidiagonal p is resonant only for t near the solutions t_* of 2t+φ+pω ≡ ½. Sites with |n₁−n₂| large feel U only exponentially weakly. So the only new situation is the crossing of one resonant antidiagonal with a strip around the diagonal n₁ = n₂, for t = t_*+s/2 with small s.

- Section 2: large deviations for H₀ at all energies off the resonant set (Proposition 2.3). This needs a version of the curve estimate of V1 with an additional parameter (Proposition 2.1).
- Section 3: the one-particle eigenfunctions at every nonresonant phase, and a lower bound for the slope ℰ′(x) = ⟨Ψ_x,h′(x)Ψ_x⟩ (Lemma 3.3). The slopes are the speeds with which the flat modes on the antidiagonal leave the energy 0 when s grows.
- Section 4: the large deviation statement (L)_M for the sites near the diagonal, and counts of bad sites.
- Section 5: a lemma on quotients f/g of functions whose real zeros almost interlace.
- Section 6: the crossing lemma (Proposition 6.1). The operator is compressed to the span of the eigenfunctions of H₀ at t_*. The flat modes far from the strip form a diagonal block u·diag(g_a) with u = sin(πs)/π, by an exact identity (6.8). They cannot be put into a Cartan estimate directly, because their number N is much larger than the gain. Instead we remove a core of dimension 𝗋 ≤ N^{0.02}. The determinant of the remaining matrix T̂ has only real zeros in a small disc, because its Schur complement divided by u is a monotone (Herglotz-like) function (6.12). By eigenvalue interlacing the real zeros of det T and det T̂ interlace up to 2𝗋 zeros. So det T/det T̂ satisfies a Cartan estimate with a loss that depends on 𝗋 and not on N.
- Section 7: the induction on scales. Section 8: elimination of the energy, localization, dynamical localization.
- Section 9 (independent of Sections 2–8, except that Lemma 3.2 is used for the comparison with ε = 0): the resonant phase differences θ₂−θ₁ ∈ ½+Zω, Theorem 3.

## 2. The energy curve for equal couplings, with an offset

**Proposition 2.1.** Let |E| ≤ E_max, μ ∈ [−1,1], β ∈ R, 0 < p ≤ 1/2, 0 < ε ≤ 1/2,

  X = {x ∈ Σ : dist(E−x,Σ) ≤ ε, |𝒩(E−x)−β−μ𝒩(x)| ≤ ε}, 𝔬 = min{1, max(|E|,|1+μ|,|1−β|)},

and 𝔬 > 0. If d𝒩(X) ≥ p, then log(1/ε) ≤ C(1+log(1/𝔬))²(log(1/p))^{37}.

For 𝔬 = |E| this is [V1, Prop. 4.1], up to the value of the exponent. If 𝔬 = 0, then E = 0, μ = −1, β = 1, and 𝒩(−x) = 1−𝒩(x) shows that X = Σ for every ε; so an offset is needed.

**Proof.** *Case μ ≥ 1/2.* The function x ↦ 𝒩(E−x)−β−μ𝒩(x) is nonincreasing, and for x < x′ it decreases at least by μ(𝒩(x′)−𝒩(x)). So 𝒩(X) lies in an interval of length ≤ 2ε/μ ≤ 4ε. The image of d𝒩 under 𝒩 is Lebesgue measure on [0,1]; hence p ≤ d𝒩(X) ≤ 4ε and log(1/ε) ≤ log(4/p) ≤ 3log(1/p).

*Case μ < 1/2.* We go through the proof of [V1, Prop. 4.1] with its notation (A = log(1/ε), 𝓛 = log(1/p)+log A, k₁ = ⌈C₂𝓛²⌉, R = C₂^{−3}𝓛^{−5}, w, w₂, v, v₂, G, Π, …) and show

  A ≤ C(1+log(1/𝔬))𝓛^{37}.  (2.1)

As in V1 this implies the claim. There are two changes.

*(i) The choice of the two gaps in Step 2.* If |E| > R nothing is changed. Let |E| ≤ R. The function 𝒩 varies by at most CR^{1/2} on I₀⁺ = (x₀−3R,x₀+3R), so by the argument of Step 2 at most one gap of Σ of order ≤ 4k₁ meets I₀⁺. Let G′ be this gap and 𝔫′ the value of 𝒩 on it (G′ = ∅, 𝔫′ = 1/2 if there is no such gap), and put G̃″ = −G′, 𝔫″ = 1−𝔫′. As d𝒩 is symmetric, −G_k is a gap of Σ of the same order as G_k, and 𝒩 = 1−𝔫′ on −G′. If a set E−G̃_k of the second family with order ≤ 4k₁ meets I₀, then the gap −G̃_k meets I₀−E ⊂ I₀⁺; so −G̃_k = G′ and G̃_k = G̃″. Thus it is still true that G′ and E−G̃″ are the only members of order ≤ 4k₁ of the two families that can meet I₀, and this is all that is used in Steps 3–7. These steps give, as in V1: there are signs ς, ς′ such that Q = ςv₂+ς′μv+c′, c′ = iπ(𝔫″−β−μ𝔫′), satisfies

  |Q| ≤ B₁exp(−cR⁷A/𝓛) on D(x₀+iY,Y/8), for some Y ∈ [1,2), |x₀| ≤ 2+2λ.  (2.2)

*(ii) The lower bound in Step 8.* We show, with 𝔬₁ = 𝔬 if |E| ≤ R and 𝔬₁ = R if |E| > R,

  sup{|Q(z)| : |z−x₀−iY| < 1/8} ≥ c𝔬₁.  (2.3)

Then (2.2) gives R⁷A/𝓛 ≤ C(1+log(1/𝔬₁)), and as R^{−7}𝓛 ≤ C𝓛^{36} and log(1/R) ≤ C𝓛 we get (2.1).

By the last paragraph of Step 8 of V1 (equal couplings; the derivative Q′ does not depend on 𝔫′, 𝔫″, β) and Cauchy's estimate we have, with μ′ = ςς′μ,

  sup{|Q(z)| : |z−x₀−iY| < 1/8} ≥ c·max(|1+μ′|,|E|).  (2.4)

If |E| > R this is (2.3). Let |E| ≤ R. If ςς′ = −1, then 1+μ′ = 1−μ ≥ 1/2 and (2.4) gives (2.3). Let ς = ς′. Since d𝒩 is symmetric, w(−z̄) = ∫log(−(z̄−s))d𝒩(s) = conj(w(z))+iπ for Im z > 0, so w₂(z) = conj(w(E−z̄)) = w(z−E)−iπ. Inserting v₂ = w(z−E)−log λ−iπ𝔫″, v = w−log λ−iπ(1−𝔫′) and 𝔫″ = 1−𝔫′ we find

  ςQ(z) = [w(z−E)−w(z)]+(1+μ)(w(z)−log λ−iπκ_ς)+ςiπ(1−β), κ_ς = 1−𝔫′+ς𝔫′ ∈ [−1,1].  (2.5)

The function w is not constant on any open set (w′(z) = z^{−1}+O(|z|^{−3}) at ∞). So for real (α₁,α₂) ≠ 0 the function α₁(w−log λ−iπκ′)+ςiπα₂ does not vanish identically on an open set, and by compactness (in κ′ ∈ [−1,1], |x₀| ≤ 2+2λ, Y ∈ [1,2], max(|α₁|,|α₂|) = 1) its supremum over |z−x₀−iY| < 1/8 is ≥ 2c₁max(|α₁|,|α₂|) with c₁ > 0. Moreover |w(z−E)−w(z)| ≤ C′|E| for Im z ≥ 1/2. Put α = max(|1+μ|,|1−β|). If C′|E| ≤ c₁α, then sup|Q| ≥ c₁α ≥ c𝔬. If C′|E| > c₁α, then sup|Q| ≥ c|E| ≥ c′𝔬 by (2.4). This is (2.3). ∎

**2.2 Goodness from modes.** For x, y ∈ 𝒟 write H_{x,y} = h(x)⊗1+1⊗h(y) (𝒟 and ψ_a^x as in [V1, 3.3]). The functions ψ_a^x (a ∈ Z) are an orthonormal basis of ℓ²(Z) for *every* x ∈ 𝒟; for a.e. x this is [V1, (3.8)], for the others it is Lemma 3.2 below (whose proof does not use Section 2).

**Lemma 2.2.** Let M ≥ C, κ ≥ e^{−6γ₃M}, x, y ∈ DC_ω(κ), E ∈ R, |E| ≤ E_max, and |ℰ(x+aω)+ℰ(y+cω)−E| ≥ e^{−M^b/2} for all |a|,|c| ≤ M/4. Then 𝒥_{M,γ₃}(0;H_{x,y},E) ≤ (1/16)e^{−2γ₃M}. If (θ₁,θ₂) satisfies |θ₁−x|+|θ₂−y| ≤ e^{−5γ₃M}, then 𝒥_{M,γ₃}(0;H_{ω,θ,0},E) ≤ ¼e^{−2γ₃M}.

Proof. This is the computation in the proof of [V1, Prop. 5.1]. Let χ = 1_{[−M,M]} and g = Σ_{|a|,|c|≤M/4}ψ_a^x(0)ψ_c^y(0)(ℰ(x+aω)+ℰ(y+cω)−E)^{−1}(χψ_a^x)⊗(χψ_c^y). By orthonormality ‖g‖ ≤ e^{M^b/2}. By [V1, (5.5)] the norms of (1−χ)ψ_a^x, [h,χ]ψ_a^x, |a| ≤ M/4, are ≤ e^{−60γ₃M}, and Σ_{|a|>M/4}|ψ_a^x(0)|² ≤ ½e^{−25γ₃M}; the same holds for y. By completeness ‖(H_{x,y}−E)g−δ₀‖ ≤ e^{−12γ₃M}+CM²e^{M^b/2−60γ₃M} ≤ 2e^{−12γ₃M}. So 𝒥_{M,γ₃}(0;H_{x,y},E) ≤ 4e^{−24γ₃M}+e^{−2γ₃M−M^b} ≤ (1/16)e^{−2γ₃M}. For the phase θ the potential changes by ≤ Ce^{−5γ₃M}, so with the same g the first norm is ≤ Ce^{−4γ₃M}, which gives the second claim. ∎

**2.3 Large deviations.** For 𝔬 > 0 and M ≥ 1 let

  𝔉_M(𝔬) = {θ ∈ R² : |‖θ₁+aω‖_𝕋+‖θ₂+cω‖_𝕋−½| ≤ 𝔬 for some integers |a|,|c| ≤ M/4}.

If θ ∈ 𝔉_M(𝔬), then there are a sign ± and j ∈ Z, |j| ≤ M/2, with ‖θ₁±θ₂+jω−½‖_𝕋 ≤ 𝔬. (2.6)
[‖z₁‖+‖z₂‖ ≡ ς₁z₁+ς₂z₂ mod 1 for suitable signs, and ‖−z−½‖_𝕋 = ‖z−½‖_𝕋.]

**Proposition 2.3.** Let σ₀ = 0.01. For M ≥ C the following statement (F)_M holds: for |E| ≤ E_max, e^{−M^{1/5}} ≤ 𝔬 ≤ 1, θ ∈ R² and e ∈ R² with ¼ ≤ max(|e₁|,|e₂|) ≤ 4: the set of t ∈ [0,1] with

  𝒥_{M,γ₃}(0;H_{ω,θ+te,0},E) > ¼e^{−2γ₃M} and (|E| ≥ 𝔬 or θ+te ∉ 𝔉_M(𝔬))

has measure ≤ e^{−M^{σ₀}}. (The constant C depends on λ and ω.)

Proof. We repeat the proof of [V1, Prop. 5.1]. Suppose that the set T_bad in question has measure > p₀ = e^{−M^{σ₀}}; we may assume |e₁| ≥ |e₂|. That proof (its claim is Lemma 2.2, with κ = e^{−6γ₃M}) gives integers a, c with |a|,|c| ≤ M/4 and a set T″ ⊂ T_bad of outer measure ≥ cp₀M^{−2} such that for t ∈ T″ there are s, r ∈ Σ with |r−(E−s)| < e^{−M^b/2},

  𝒩(s) = 1−2‖θ₁+te₁+aω‖_𝕋, 𝒩(r) = 1−2‖θ₂+te₂+cω‖_𝕋+O(κ), 𝒩(r) = β+μ𝒩(s)+O(κ),

where μ ∈ [−1,1] and β do not depend on t, and that d𝒩(X) ≥ p := cp₀M^{−2} for the set X of Proposition 2.1 with ε = e^{−M^b/5}. We claim max(|E|,|1+μ|,|1−β|) ≥ 𝔬/2. This is clear if |E| ≥ 𝔬. Otherwise θ+te ∉ 𝔉_M(𝔬) for t ∈ T″, so 2𝔬 ≤ |2−2‖θ₁+te₁+aω‖_𝕋−2‖θ₂+te₂+cω‖_𝕋−1| ≤ |𝒩(s)+𝒩(r)−1|+Cκ ≤ |β−1|+|1+μ|+Cκ, and Cκ ≤ 𝔬. Now Proposition 2.1 gives M^b/5 ≤ C(1+log(2/𝔬))²(2M^{σ₀})^{37} ≤ CM^{2/5+0.37}, which is false for M large, because b = 0.95. ∎

We shall use that 𝒥_{M,γ₃}(n;H,E) ≤ ¼e^{−2γ₃M} implies that n is M-good for (H,E) ([V1, Lemma 5.2]).

## 3. One particle at every nonresonant phase

Recall 𝒟 = ∪_{κ>0}DC_ω(κ), DC_ω(κ) = {x : ‖2x−mω‖_𝕋 ≥ κ(1+|m|)^{−τ} for all m ∈ Z}. From [V1, (3.7)–(3.9)]: for x ∈ DC_ω(κ), 0 < κ ≤ 1/2, Ψ_x is a real normalized eigenfunction of h(x) with eigenvalue ℰ(x) ∈ Σ and |Ψ_x(n)| ≤ C₁κ^{−2}e^{−γ₂|n|}; ℰ is even and 1-periodic; 𝒩(ℰ(x)) = 1−2‖x‖_𝕋. Since |𝒩(E)−𝒩(E′)| ≤ C|E−E′|^{1/2},

  |ℰ(x)−ℰ(x′)| ≥ c(‖x‖_𝕋−‖x′‖_𝕋)² for x, x′ ∈ 𝒟.  (3.1)

If x ∈ 𝒟, E ∈ Σ and 𝒩(E) = 𝒩(ℰ(x)), then E = ℰ(x).  (3.2)
[Otherwise 𝒩 is constant between E and ℰ(x), so these are the endpoints of a bounded gap, and 1−2‖x‖_𝕋 ≡ mω mod 1 for some m. Then 2x ≡ ±mω mod 1, which is excluded for x ∈ 𝒟.]

From Wh(x)W = −h(x+½), (Wφ)(n) = (−1)^nφ(n), the number −ℰ(x) is an eigenvalue of h(x+½) in Σ, and 𝒩(−ℰ(x)) = 1−𝒩(ℰ(x)) = 2‖x‖_𝕋 = 1−2‖x+½‖_𝕋. By (3.2)

  ℰ(x+½) = −ℰ(x) for x ∈ 𝒟.  (3.3)

**Lemma 3.1.** There is c₅ ∈ (0,1/2], depending only on ω, such that |[x−r,x+r]∖DC_ω(c₅κ)| ≤ r/10 for all 0 < κ ≤ 1/2, x ∈ DC_ω(κ), 0 < r ≤ 1.

Proof. Let 𝓜 be the set of all m for which A_m = {x′ : |x′−x| ≤ r, ‖2x′−mω‖\_𝕋 < c₅κ(1+|m|)^{−τ}} is not empty. If m ∈ 𝓜, then κ(1+|m|)^{−τ} ≤ ‖2x−mω‖\_𝕋 ≤ 2r+c₅κ(1+|m|)^{−τ}, so (1+|m|)^{−τ} ≤ 4r/κ and ‖2x−mω‖\_𝕋 ≤ 4r. For m ≠ m′ in 𝓜 we get ‖(m−m′)ω‖\_𝕋 ≤ 8r, hence |m−m′| ≥ D := cr^{−1/τ}. With m₀ = min_{𝓜}|m| therefore

  Σ_{m∈𝓜}(1+|m|)^{−τ} ≤ 2Σ_{j≥0}(1+m₀+jD)^{−τ} ≤ 2(1+m₀)^{−τ}+CD^{−1}(1+m₀)^{1−τ} ≤ 8r/κ+Cr^{1/τ}(4r/κ)^{(τ−1)/τ} ≤ C′r/κ.

Since |A_m| ≤ 6c₅κ(1+|m|)^{−τ}, the measure in question is ≤ 6c₅C′r ≤ r/10 if c₅ is small. ∎

**Lemma 3.2 (completeness at every nonresonant phase).** For every x ∈ 𝒟 the functions ψ_a^x(n) = Ψ_{x+aω}(n−a), a ∈ Z, form an orthonormal basis of ℓ²(Z).

Proof. By [V1, 3.3] they are orthonormal, and they form a basis for x ∈ 𝒟′ ⊂ 𝒟, where 𝒟′ has full measure. Let x ∈ DC_ω(κ). By Lemma 3.1 there are x_j ∈ DC_ω(c₅κ)∩𝒟′ with x_j → x. Fix a. By [V1, (3.6), (3.7)]

  |Ψ_{x_j+aω}(n)| ≤ C(c₅κ)^{−2}(1+2|a|)^{2τ}e^{−γ₂|n|},  (3.4)

so every subsequence of (Ψ_{x_j+aω})\_j has a subsequence that converges in ℓ²(Z) to a normalized Ψ_\*, while the eigenvalues ℰ(x_j+aω) converge to some E_\* ∈ Σ; then h(x+aω)Ψ_\* = E_\*Ψ_\*. As 𝒩 is continuous, 𝒩(E_\*) = lim(1−2‖x_j+aω‖\_𝕋) = 𝒩(ℰ(x+aω)), so E_\* = ℰ(x+aω) by (3.2), and Ψ_\* = ±Ψ_{x+aω} because eigenvalues of h are simple. Hence |ψ_a^{x_j}(p)|² → |ψ_a^x(p)|² for all a, p. By (3.4) and dominated convergence Σ_a|ψ_a^x(p)|² = lim_jΣ_a|ψ_a^{x_j}(p)|² = 1 for every p. For an orthonormal system this is completeness. ∎

**The derivative of ℰ.** For x ∈ 𝒟 let ℎ′(x) be the multiplication by −4πλsin2π(x+nω) and

  ℰ′(x) := ⟨Ψ_x,ℎ′(x)Ψ_x⟩.

This is only a notation (ℰ is not differentiable everywhere). By the addition theorem

  h(x+t)−h(x−t) = (sin(2πt)/π)·ℎ′(x) for all t ∈ C.  (3.5)

**Lemma 3.3.** There is C₈ ≥ 1 with |ℰ′(x)| ≥ C₈^{−1}κ^{C₈} for all 0 < κ ≤ 1/2, x ∈ DC_ω(κ).

Proof. In this proof C′ denotes constants that may be used as exponents; they may change from line to line. Let 0 < r ≤ κ⁷/C′, and choose t ∈ [r/2,r] with x±t ∈ DC_ω(c₅κ) (Lemma 3.1). Let ψ_b = ψ_b^x, ℰ_b = ℰ(x+bω), ψ = ψ₀ = Ψ_x and ψ_± = Ψ_{x±t}, with signs such that α_± := ⟨ψ,ψ_±⟩ ≥ 0. We use |ψ_b(n)| ≤ Cκ^{−2}(1+|b|)^{2.1}e^{−γ₂|n−b|}, |ψ_±(n)| ≤ Cκ^{−2}e^{−γ₂|n|}.

*(a) Small denominators.* For b ≠ 0 let d_b = κ(1+|b|)^{−τ}. We have |‖x+bω‖_𝕋−‖x‖_𝕋| ≥ min(‖bω‖_𝕋,‖2x+bω‖_𝕋) ≥ cd_b. So by (3.1) |ℰ_b−ℰ₀| ≥ cd_b² for all b ≠ 0, and also |ℰ_b−ℰ(x±t)| ≥ cd_b² for 0 < |b| ≤ B := (c′κ/r)^{1/τ} with a small constant c′, because then t ≤ r is small against d_b. As κ ≥ r^{1/7}, B ≥ cr^{−3/4}.

*(b) First order.* From the eigenvalue equations

  (ℰ(x±t)−ℰ_b)⟨ψ_b,ψ_±⟩ = ⟨ψ_b,(h(x±t)−h(x))ψ_±⟩.  (3.6)

The modulus of the right side is ≤ CtΣ_n|ψ_b(n)ψ_±(n)| ≤ Ctκ^{−4}(1+|b|)^{4}e^{−γ₂|b|}. With (a) we get

  |⟨ψ_b,ψ_±⟩| ≤ Ctκ^{−6}e^{−γ₂|b|/2} for all b ≠ 0;  (3.7)

for |b| > B this holds simply because |⟨ψ_b,ψ_±⟩| ≤ Cκ^{−4}(1+|b|)⁴e^{−γ₂|b|} and κ^{−4}(1+|b|)⁴e^{−γ₂|b|/2} ≤ Cr. By Lemma 3.2 and (3.7) α_±² ≥ 1−Ct²κ^{−12}, and t²κ^{−12} ≤ r²κ^{−12} ≤ κ²/C′²; so α_± = 1+O(t²κ^{−12}) ≥ ½ if C′ is large, and (3.6) for b = 0 gives |ℰ(x±t)−ℰ₀| ≤ Ct. Expanding ψ_±−ψ in the basis ψ_b we also get |(ψ_±−ψ)(n)| ≤ Ctκ^{−C′}e^{−γ₂|n|/3}.

*(c) Second order.* Let 0 < |b| ≤ B. In (3.6) insert h(x±t)−h(x) = ±tℎ′(x)+O(t²) and the last bound; the right side is ±t⟨ψ_b,ℎ′(x)ψ⟩+O(t²κ^{−C′}e^{−γ₂|b|/4}). On the left replace ℰ(x±t) by ℰ₀; since both differences are ≥ cd_b² in modulus, the reciprocal changes by O(td_b^{−4}). Hence with β_b = ⟨ψ_b,ℎ′(x)ψ⟩/(ℰ₀−ℰ_b), |β_b| ≤ Cκ^{−6}e^{−γ₂|b|/2},

  ⟨ψ_b,ψ_±⟩ = ±tβ_b+O(t²κ^{−C′}e^{−γ₂|b|/8}).

For |b| > B this is true as well, because then both terms are O(t²κ^{−C′}e^{−γ₂|b|/8}). So with the real function χ = Σ_{b≠0}β_bψ_b, which does not depend on the sign and has norm ≤ Cκ^{−6},

  ψ_± = ψ±tχ+O(t²κ^{−C′}) in ℓ²(Z).

*(d) Conclusion.* By the eigenvalue equations for ψ_± and (3.5)

  (ℰ(x+t)−ℰ(x−t))⟨ψ_−,ψ_+⟩ = (sin(2πt)/π)⟨ψ_−,ℎ′(x)ψ_+⟩ = (sin(2πt)/π)[ℰ′(x)+O(t²κ^{−C′})],

because the terms of order t, t⟨ψ,ℎ′(x)χ⟩−t⟨χ,ℎ′(x)ψ⟩, cancel. On the left ⟨ψ_−,ψ_+⟩ = 1+O(t²κ^{−C′}) ≥ ½ if r ≤ c′κ^{C′}, and |ℰ(x+t)−ℰ(x−t)| ≥ c(2t)² by (3.1), since x±t lie in the same half period (dist(x,½Z) ≥ κ/2 > t). So 2ct² ≤ 2t(|ℰ′(x)|+Ct²κ^{−C′}), i.e. |ℰ′(x)| ≥ ct−Ct²κ^{−C′}. Take r = c′κ^{C′} with a small constant c′. ∎

## 4. Large deviations on the diagonal lines: statement, counts, initial scales

**Setting of Sections 4–7.** Fix ω ∈ DC_*, an integer C_int ≥ 3, φ ∈ R and c₀ ∈ (0,1/2] such that

  (Φ) ‖φ−½−jω‖_𝕋 ≥ c₀(1+|j|)^{−τ} for all j ∈ Z,

and U ∈ 𝒱(C_int) with sup|U| ≤ 1. Put 𝔡 = 1+log(1/c₀). In Sections 4–7 the constants C, c may depend on λ, ω, C_int; they do not depend on φ, c₀ and U. The dependence on φ appears only in conditions of the form M ≥ C𝔡^{C′} and in explicit powers of c₀ in Sections 6 and 7. For α, β ∈ Z∪{±∞} and R ∈ {0,1,…}∪{∞} let U^{[α,β]}_R(n) = U(n) if α ≤ n₁+n₂ ≤ β and |n₁−n₂| ≤ R, and U^{[α,β]}_R(n) = 0 otherwise. Let 𝒲 be the set of all these functions. It contains U and 0 and is closed under these truncations. For t ∈ R, W ∈ 𝒲 put

  H_t^W = H_{ω,(t,φ+t),W} = h(t)⊗1+1⊗h(φ+t)+W.

It is 1-periodic in t. Let

  Υ = 4+⌈20(1+γ₃)C_int⌉.

At scale M a site n is called a *strip site* if |n₁−n₂| ≤ ΥM and a *free site* if |n₁−n₂| > ΥM. By (1.1) we have for M ≥ C, for all W ∈ 𝒲

  |W(m)| ≤ e^{−20(1+γ₃)M} if |m₁−m₂| ≥ (Υ−3)M,  (4.0)

in particular on Q_M(n) for every free site n, because |m₁−m₂| > ΥM−2M there. The number 𝒥_{M,γ}(n;H,E) depends only on the potential of H in Q_M(n). So all statements that compare two operators at the scale M need assumptions on the potentials only in this window; this applies also to [V1, (5.1), Lemma 5.2]. For M ≥ C, for all θ, E and all real functions W, W′ on Z² with |W−W′| ≤ e^{−20(1+γ₃)M} on Q_M(n) we have

  𝒥_{M,γ_M}(n;H_{ω,θ,W},E) ≤ (1+2e^{−10(1+γ₃)M})²·𝒥_{M,γ_M}(n;H_{ω,θ,W′},E).  (4.1)

[Let g be a minimizer for W′ and 𝒥′ the minimum. Then ‖g‖ ≤ e^{γ_MM+M^b}𝒥′^{1/2}, so ‖(W−W′)g‖ ≤ 2e^{−10(1+γ₃)M}𝒥′^{1/2}.]

Put σ₀ = 0.01 as before and σ = 10^{−4}. For integers M ≥ 1 consider the statement

**(L)_M** For all W ∈ 𝒲, |E| ≤ E_max and all strip sites n at scale M: |{t ∈ [0,1] : n is not M-good for (H_t^W,E)}| ≤ e^{−M^σ}.

**Lemma 4.1 (free sites).** Let M ≥ C𝔡⁶, |E| ≤ E_max, |n₁−n₂| ≤ exp(M^{1/6}). Then 𝒥_{M,γ₃}(n;H_t^0,E) ≤ ¼e^{−2γ₃M} for all t ∈ [0,1] outside a set of measure ≤ 2e^{−M^{σ₀}}. Consequently, if n is also a free site, then for every W ∈ 𝒲 the site n is M-good for (H_t^W,E) for these t (by (4.0) and [V1, Lemma 5.2]).

Proof. By [V1, (5.3)] 𝒥_{M,γ₃}(n;H_t^0,E) = 𝒥_{M,γ₃}(0;H_{ω,θ(t),0},E) with θ(t) = (t+n₁ω,φ+t+n₂ω). Apply Proposition 2.3 with e = (1,1), 𝔬 = e^{−M^{1/5}}. It remains to estimate the set of t with θ(t) ∈ 𝔉_M(𝔬). By (2.6) for such t either ‖2t+φ+(n₁+n₂+j)ω−½‖_𝕋 ≤ 𝔬 for some |j| ≤ M/2; these t form a set of measure ≤ 2(M+1)𝔬. Or ‖φ+(n₂−n₁+j)ω−½‖_𝕋 ≤ 𝔬 for some |j| ≤ M/2 (use ‖−z−½‖ = ‖z−½‖); this is impossible by (Φ), since c₀(1+exp(M^{1/6})+M)^{−τ} > 𝔬 for M ≥ C𝔡⁶ (note log(1/c₀) ≤ 𝔡 ≤ (M/C)^{1/6}). As 2(M+1)e^{−M^{1/5}} ≤ e^{−M^{σ₀}}, the claim follows. ∎

**Lemma 4.2 (initial scales).** If M ≥ C𝔡⁶ and sup|U| ≤ e^{−2γ₃M}, then (L)_M holds.

Proof. For a strip site |n₁−n₂| ≤ ΥM ≤ exp(M^{1/6}). By Lemma 4.1 and [V1, Lemma 5.2] (applied at the site n with the interaction W, |W| ≤ e^{−2γ₃M}) n is M-good for (H_t^W,E) outside a set of measure ≤ 2e^{−M^{σ₀}} ≤ e^{−M^σ}. ∎

**Lemma 4.3 (strip sites at every phase).** There is C₉, depending only on C_int, such that for M ≥ C the statement (L)_M implies: for all W ∈ 𝒲, |E| ≤ E_max, t ∈ R, j ∈ Z, at most M^{C₉} strip sites n at scale M with |n₁+n₂−j| ≤ exp(M^σ/4) are not fairly M-good for (H_t^W,E).

Proof. Write n = (n₁,n₁+d), |d| ≤ ΥM. By [V1, (5.3)] 𝒥_{M,γ_M}(n;H_t^W,E) = J_{d,w}(t+n₁ω) with

  J_{d,w}(t) = 𝒥_{M,γ_M}(0;h(t)⊗1+1⊗h(φ+dω+t)+w,E), w = W(n+·)|_{Q_M(0)}.

We have W = U^{[α,β]}\_{R″} with some α, β, R″. On Q_M(n) we have |m₁−m₂| ≤ R := (Υ+2)M. So with R′ = min(R″,R) the function w is determined by the restriction of U_{R′}(n+·) to Q_M(0) and by the position of the two levels α, β relative to n₁+n₂+[−2M,2M]; by (1.2) at most (2M+2R+1)^{C_int}(4M+3)² functions w occur. Fix d and w. By [V1, (5.4)] J_{d,w} is a quotient of two real trigonometric polynomials in t of degree ≤ 2(2M+1)², and the denominator is positive. So the set 𝒪 = {t ∈ R/Z : J_{d,w}(t) > 2e^{−2γ_MM}} is a union of at most 4(2M+1)² open arcs. By (L)_M, applied to a site with these d and w, |𝒪| ≤ e^{−M^σ}. Let two different sites n, n′ of the lemma with the same d and w be not fairly M-good for (H_t^W,E). Then t+n₁ω and t+n₁′ω are in 𝒪 (mod 1). If they lie in the same arc, then ‖(n₁−n₁′)ω‖_𝕋 ≤ e^{−M^σ}; but 0 < |n₁−n₁′| ≤ exp(M^σ/4), so ‖(n₁−n₁′)ω‖_𝕋 ≥ c·exp(−1.01M^σ/4), a contradiction. So each arc is visited at most once, and the number of the sites in question is ≤ (2ΥM+1)(2M+2R+1)^{C_int}(4M+3)²·4(2M+1)² ≤ M^{C₉} for M ≥ C. ∎

**Lemma 4.4 (free sites at given phase).** There is an absolute constant ε_a ∈ (0,1/4] with the following property. Let |E| ≤ E_max, 2e^{−M^{1/5}} ≤ 𝔬 ≤ 1, x ∈ Z², M^{1/ε_a} ≤ L ≤ exp(M^{σ₀}/4).
(i) Let M ≥ C. If |E| ≥ 𝔬, then for every θ ∈ R² at most ½L^{4/5} sites n ∈ Q_L(x) satisfy 𝒥_{M,γ_M}(n;H_{ω,θ,0},E) > (7/4)e^{−2γ_MM}. By (4.1) with W′ = 0 these include all sites n ∈ Q_L(x) that are not fairly M-good for (H_{ω,θ,W},E), if W is a function with |W| ≤ e^{−20(1+γ₃)M} on Q_M(n).
(ii) Let M ≥ C𝔡⁶, |x₁−x₂| ≤ exp(M^{σ₀}/4), and let t ∈ R be such that

  |E| ≥ 𝔬, or ‖2t+φ+jω−½‖_𝕋 ≥ 𝔬 for all integers j with |j−x₁−x₂| ≤ 2L+M.  (4.2)

Then for every W ∈ 𝒲 at most ½L^{4/5} free sites n ∈ Q_L(x) (free at scale M) are not fairly M-good for (H_t^W,E).

Proof. (ii) If (4.2) holds for some 𝔬, then it holds for every smaller number in place of 𝔬 (both alternatives become weaker), and the conclusion does not contain 𝔬. So we may assume 𝔬 = 2e^{−M^{1/5}}. (This is why no upper bound for 𝔬 is needed in (ii). The number 𝔬 has to be small only because ‖θ₁(n)−θ₂(n)+jω−½‖\_𝕋 ≥ 𝔬 is used below.) We modify the proof of [V1, Lemma 7.1]. Let J(θ) = 𝒥_{M,γ_M}(0;H_{ω,θ,0},E), θ ∈ R², and let J^{pol} be the function that is obtained from J if cos2πθ_i, sin2πθ_i are replaced by their Taylor polynomials of degree M²; as in V1, |J^{pol}−J| ≤ e^{−M²/2} on [0,1]², and an inequality J^{pol} ≥ a is a polynomial inequality of degree ≤ CM⁴. Let 𝒜 be the closed set of all θ ∈ [0,1]² with

  J^{pol}(θ) ≥ (3/2)e^{−2γ_MM}, and, in case |E| < 𝔬: ‖θ₁±θ₂+jω−½‖_𝕋 ≥ 𝔬 for both signs and all |j| ≤ M.

The conditions of the second type are ≤ CM inequalities (θ₁±θ₂+jω−½−m)² ≥ 𝔬² with integers m. So 𝒜 is semialgebraic of degree ≤ CM⁵ (for every usual convention for the degree; only a power of M matters). Let 𝒜 contain the segment {θ+t′e : 0 ≤ t′ ≤ t₀}, max|e_i| = 1, t₀ ≤ 1. At its points J > e^{−2γ_MM}, hence 𝒥_{M,γ₃}(0;H_{ω,·,0},E) > ¼e^{−2γ₃M} by [V1, Lemma 5.2], and |E| ≥ 𝔬 or the point is not in 𝔉_M(𝔬/2) by (2.6). So t₀ ≤ e^{−M^{σ₀}} by Proposition 2.3 with 𝔬/2 in place of 𝔬, and every segment in 𝒜 has length ≤ √2e^{−M^{σ₀}} < min_{1≤|k|≤2L}‖kω‖_𝕋.

Let n ∈ Q_L(x) be free and not fairly M-good for (H_t^W,E), and θ(n) = (t+n₁ω,φ+t+n₂ω). By (4.0) |W| ≤ e^{−20(1+γ₃)M} on Q_M(n), so (4.1) with W′ = 0 gives J(θ(n)) > (7/4)e^{−2γ_MM}. If |E| < 𝔬, then for |j| ≤ M we have ‖θ₁(n)+θ₂(n)+jω−½‖_𝕋 = ‖2t+φ+(n₁+n₂+j)ω−½‖_𝕋 ≥ 𝔬 by (4.2), and ‖θ₁(n)−θ₂(n)+jω−½‖_𝕋 = ‖φ−½−(n₁−n₂+j)ω‖_𝕋 ≥ c₀(1+2L+|x₁−x₂|+M)^{−τ} ≥ 𝔬 by (Φ). So θ(n) ∈ 𝒜+Z². As in V1 (Q5) with δ₀ = 0.01, applied to four translates of 𝒜, shows that the number of these n is ≤ CM^{C′}L^{0.78} with an absolute constant C′. This is ≤ ½L^{4/5} if L ≥ M^{1/ε_a}, ε_a small and M ≥ C.

(i) is proved in the same way, with 𝒜 = {θ ∈ [0,1]² : J^{pol}(θ) ≥ (3/2)e^{−2γ_MM}}; as |E| ≥ 𝔬, no other condition is needed. ∎

*Remark on the constants.* The constants C in Lemmas 4.1–4.4 depend only on λ, C_int, on a number c > 0 with ω ∈ DC(c), and on a number from which on (F)_M holds (this is used in Lemmas 4.1, 4.2 and 4.4). This is important in Section 8.

## 5. Function theory: quotients with a bounded interlacing defect

The number of zeros in a set is always counted with multiplicity.

**Lemma 5.1.** Let f be holomorphic in D(0,1), |f| ≤ e^Ξ there, Ξ ≥ 1, and |f(z₁)| ≥ e^{−Ξ} for some z₁ ∈ C with |z₁| ≤ 1/8. Then |{s ∈ [−1/8,1/8] : |f(s)| < e^{−30KΞ}}| ≤ 2e^{−K} for all K ≥ 1.

Proof. This is [V1, Lemma 6.1], where z₁ is real. The proof there uses only D(z₁,7/8) ⊂ D(0,1) and |s−z₁| ≤ 1/4 for s ∈ [−1/8,1/8], which is true for complex z₁ too. ∎

**Lemma 5.2.** Let ρ > 0, 0 < u_\* ≤ ρ/64, and let f, g be holomorphic in D(0,ρ), f ≢ 0, g ≢ 0. Suppose that all zeros of g in D(0,ρ) lie in the real interval [−u_\*,u_\*], and that for some integer 𝗇 ≥ 1

  #{zeros of f in J} ≥ #{zeros of g in J}−𝗇 for every compact interval J ⊂ [−u_\*,u_\*] (one point is allowed).  (5.1)

Let F = f/g, Ξ ≥ 1, |F| ≤ e^Ξ on the circle |u| = ρ/2, and |F(u₁)| ≥ e^{−Ξ} for some u₁ ∈ C with ρ/32 ≤ |u₁| ≤ ρ/16. Then for every K ≥ 1 there is a set of u ∈ [−ρ/16,ρ/16] of measure ≤ (𝗇+2)ρe^{−K} outside which |F(u)| ≥ exp(−200K(Ξ+𝗇+1)).

Proof. Let π₁ ≤ … ≤ π_P be the zeros of g (the set is finite, being contained in a compact subset of D(0,ρ)), and n′ = 𝗇+1.

*Step 1 (an injection).* For 1 ≤ i ≤ P−n′ let J_i = [π_i,π_{i+n′}]. We claim that one can choose zeros ζ_i ∈ J_i of f such that no zero is chosen more often than its multiplicity. By Hall's theorem it is enough that for each set 𝓘 of indices the set ∪_{i∈𝓘}J_i contains at least |𝓘| zeros of f. This union is a disjoint union of compact intervals. Let J be one of them, and let i₋ ≤ i₊ be the smallest and the largest i ∈ 𝓘 with J_i ⊂ J. Then J contains π_{i₋},…,π_{i₊+n′}, that is at least i₊−i₋+1+n′ zeros of g, and by (5.1) at least i₊−i₋+2 zeros of f; this is more than the number of i ∈ 𝓘 with J_i ⊂ J.

*Step 2 (interlacing quotients).* For j = 1,…,n′ let 𝓘_j = {i ≤ P−n′ : i ≡ j mod n′} and Q_j(u) = ∏_{i∈𝓘_j}(u−ζ_i)/(u−π_i) (Q_j = 1 if 𝓘_j = ∅). Here π_i ≤ ζ_i ≤ π_{i+n′}, so the zeros and the poles of Q_j interlace. Suppose first that all these inequalities are strict. Then

  1/Q_j(u) = 1+Σ_{i∈𝓘_j}c_i/(u−ζ_i), c_i = (ζ_i−π_i)∏_{i′≠i}(ζ_i−π_{i′})/(ζ_i−ζ_{i′}) > 0, Σc_i = Σ(ζ_i−π_i) ≤ 2u_*  (5.2)

(for i′ < i both factors of the quotient are positive, for i′ > i both are negative; the sum of the c_i is the coefficient of 1/u at ∞, and the intervals [π_i,ζ_i], i ∈ 𝓘_j, have disjoint interiors). In the same way Q_j(u) = 1−Σc′\_i/(u−π_i) with c′\_i > 0, Σc′\_i = Σ(ζ_i−π_i) ≤ 2u_\*.

*Boole's identity:* |{u ∈ R : |Σc_i/(u−ζ_i)| > Λ}| = 2Σc_i/Λ for Λ > 0. Indeed Σc_i/(u−ζ_i) decreases from +∞ to −∞ between two consecutive ζ_i and from +∞ to 0 to the right of the last one. So {Σc_i/(u−ζ_i) > Λ} is the union of intervals (ζ_i,r_i), where the r_i are all the roots of Λ∏(u−ζ_i)−Σ_ic_i∏_{i′≠i}(u−ζ_{i′}) = 0. By Vieta Σr_i = Σζ_i+Σc_i/Λ, so the measure is Σc_i/Λ. The set {Σc_i/(u−ζ_i) < −Λ} is treated in the same way.

Hence |{u : 1/|Q_j(u)| > 1+Λ}| ≤ 4u_*/Λ. If some of the inequalities π_i ≤ ζ_i ≤ π_{i+n′} are not strict, Q_j is, outside a finite set, the pointwise limit of quotients with strict inequalities and points in slightly larger intervals. By Fatou's lemma the last bound stays true, and so do the bounds

  |1/Q_j(u)| ≤ 1+2u_\*/(|u|−u_\*), |Q_j(u)| ≤ 1+2u_\*/(|u|−u_\*) for |u| > u_\*.  (5.3)

With Λ = e^K we get: outside a set of measure ≤ 4n′u_*e^{−K} we have |Q_j(u)| ≥ (1+e^K)^{−1} ≥ e^{−2K} for all j.

*Step 3 (a holomorphic function).* Let F₁(u) = F(u)∏_jQ_j(u)^{−1}∏_{i>P−n′, i≥1}(u−π_i)/ρ. This is f(u)/∏_{i≤P−n′}(u−ζ_i) times ∏_{i≤P}(u−π_i)/g(u) times a constant, so F₁ is holomorphic in D(0,ρ). On |u| = ρ/2 we have |1/Q_j| ≤ 2 by (5.3) and |u−π_i| ≤ ρ; so |F₁| ≤ 2^{n′}e^Ξ there and hence in D(0,ρ/2). At u₁ we have |u₁| ≥ ρ/32 ≥ 2u_*, so |Q_j(u₁)| ≤ 3 and |u₁−π_i|/ρ ≥ 1/64; hence |F₁(u₁)| ≥ e^{−Ξ}192^{−n′} ≥ e^{−Ξ−6n′}. Lemma 5.1 for z ↦ F₁(ρz/2) with Ξ+6n′ in place of Ξ gives |F₁(u)| ≥ e^{−30K(Ξ+6n′)} on [−ρ/16,ρ/16] outside a set of measure ≤ ρe^{−K}. Since |u−π_i| ≤ ρ,

  |F(u)| ≥ |F₁(u)|∏_j|Q_j(u)| ≥ exp(−30K(Ξ+6n′)−2Kn′) ≥ exp(−200K(Ξ+n′))

outside a set of measure ≤ ρe^{−K}+4n′u_*e^{−K} ≤ (n′+1)ρe^{−K}. ∎

**Lemma 5.3 (annulus).** There is an absolute constant C₀ with the following property. Let 0 < u_m ≤ ρ/64, let F be holomorphic with |F| ≤ e^Ξ, Ξ ≥ 1, in {u ∈ C : u_m/2 < |u| < ρ}, and let |F(u₁)| ≥ e^{−Ξ} for some u₁ ∈ C with ρ/32 ≤ |u₁| ≤ ρ/16. Then for every K ≥ 1

  |{u ∈ R : u_m ≤ |u| ≤ ρ/16, |F(u)| < exp(−C₀KΞlog(ρ/u_m))}| ≤ C₀ρe^{−K}.

Proof. Let 𝔐(r) = max_{|u|=r}log|F(u)|. By Hadamard's three circles theorem 𝔐 is a convex function of log r. Let r₁ = |u₁|, so 𝔐(r₁) ≥ −Ξ, and 𝔐 ≤ Ξ everywhere. For u_m ≤ r < r₁ convexity on [r,ρ/2] gives 𝔐(r) ≥ −2Ξlog(ρ/2r)/log(ρ/2r₁) ≥ −Ξlog(ρ/u_m), because ρ/2r₁ ≥ 8. For r₁ ≤ r ≤ ρ/16 convexity on [u_m,r] gives 𝔐(r) ≥ −2Ξlog(r/u_m)/log(r₁/u_m) ≥ −4Ξ, because r/r₁ ≤ 2 ≤ r₁/u_m. So 𝔐(r) ≥ −Ξ₂ for u_m ≤ r ≤ ρ/16, where Ξ₂ = Ξlog(ρ/u_m) ≥ 4Ξ.

Fix such an r and a sign ±. There is z₀ with |z₀| = r, log|F(z₀)| ≥ −Ξ₂. Join z₀ to ±r by points z₀,z₁,…,z_q = ±r of the circle |u| = r with |z_{j+1}−z_j| ≤ r/16, q ≤ 52. If log|F(w)| ≥ −X and |w−z_j| ≤ r/16, then D(z_{j+1},r/16) ⊂ D(w,r/4) ⊂ {r/2 < |u| < 3r/2}; the function Ξ−log|F| ≥ 0 is superharmonic, so its mean over D(w,r/4) is ≤ Ξ+X, its mean over D(z_{j+1},r/16) is ≤ 16(Ξ+X), and there is w′ with |w′−z_{j+1}| ≤ r/16, log|F(w′)| ≥ −16(Ξ+X). After q steps we have w with |w∓r| ≤ r/16 and log|F(w)| ≥ −CΞ₂. Lemma 5.1 for z ↦ F(±r+rz/2) gives |F(u)| ≥ e^{−CKΞ₂} for |u∓r| ≤ r/16 outside a set of measure ≤ re^{−K}. The intervals {|u∓r| ≤ r/16}, r = u_m(17/16)^j ≤ ρ/16, j = 0,1,…, cover {u_m ≤ |u| ≤ ρ/16}, and the sum of these r is ≤ Cρ. ∎

## 6. The crossing lemma

This section treats the place where a resonant antidiagonal crosses the region near the diagonal, where U is not small. The setting is that of Section 4.

**6.0 Scales.** Let ε > 0 be a small number that depends only on C_int; it is fixed in (7.1). For large N put

  m₀ = ⌈N^ε⌉, M₀ = ⌈N^{6ε}⌉, M̃ = ⌈M₀^{2/σ}⌉, K = N^{3σ}, k = 10ΥN, ρ = e^{−Γm₀}, Γ = 10(1+γ₃), η₀ = e^{−2m₀^b}.

We use only the following consequences of (7.1), valid for N ≥ C𝔡^{2/ε}:

  m₀^{C₉} ≤ N^{0.01}, M̃ ≤ N^{0.01}, M̃^σ ≥ m₀², K ≥ m₀², m₀ ≥ (log N)², k ≤ exp(m₀^σ/4), 𝔡 ≤ m₀^{1/2}.  (6.1)

So powers of k and of 1/c₀ are ≤ e^{Cm₀^{1/2}}; they are negligible against e^{±m₀^b}, η₀, ρ, e^{±K}. In this section k₊ := k/c₀.

**Proposition 6.1.** Let N ≥ C𝔡^{2/ε}, and let (L)\_{m₀} and (L)\_{M̃} hold. Let W ∈ 𝒲, |E| ≤ ρ², p ∈ Z, and let t_\* ∈ R satisfy 2t_\*+φ+pω ≡ ½ mod 1. Then for all real s with |s| ≤ ρ/20 outside a set of measure ≤ e^{−N^{2σ}} we have

  ‖(H^W_{t_*+s/2}−E)v‖ ≥ exp(−N^{0.03})‖v‖

for all v ∈ ℓ²(Z²) that are supported in {n : |n₁−p/2| ≤ ΥN, |n₂−p/2| ≤ ΥN}.

**6.1 Modes at the crossing.** Let x_a = t_\*+aω, y_c = φ+t_\*+cω. Then y_{p−a} ≡ ½−x_a mod 1. By (Φ)

  ‖2x_a−mω‖_𝕋 = ‖φ−½+(p−2a+m)ω‖_𝕋 ≥ c₀(1+|p−2a|)^{−τ}(1+|m|)^{−τ},

so x_a ∈ DC_ω(κ_a) with κ_a = c₀(1+|p−2a|)^{−τ}, and y_c ≡ ½−x_{p−c} is in DC_ω(κ_{p−c}). Let ψ_a = ψ_a^{t_\*}, φ_c = ψ_c^{φ+t_\*} be the eigenfunctions of h(t_\*), h(φ+t_\*); by (3.3) their eigenvalues are ℰ(x_a) and ℰ(y_c) = ℰ(½−x_{p−c}) = −ℰ(x_{p−c}). By [V1, (3.7)]

  |ψ_a(n)| ≤ Cc₀^{−2}(1+|a−p/2|)^{2.1}e^{−γ₂|n−a|}, |φ_c(n)| ≤ Cc₀^{−2}(1+|c−p/2|)^{2.1}e^{−γ₂|n−c|}.  (6.2)

*Reflection.* Let (𝖱ψ)(n) = (−1)^nψ(p−n). As cos2π(φ+t_\*+s/2+nω) = cos2π(½−t_\*+s/2−(p−n)ω) = −cos2π(t_\*−s/2+(p−n)ω),

  h(φ+t_*+s/2)𝖱 = −𝖱h(t_*−s/2) for all s ∈ C.  (6.3)

For s = 0 this gives φ_{p−a} = ±𝖱ψ_a, since the eigenvalues are simple.

*Two particles.* The functions Ψ_{ac} = ψ_a⊗φ_c, a, c ∈ Z, form an orthonormal basis of ℓ²(Z²) (Lemma 3.2). They are eigenfunctions of H₀ := H_{t_\*}^0 with the eigenvalues e_{ac} = ℰ(x_a)−ℰ(x_{p−c}). So e_{a,p−a} = 0 for all a; we call Φ_a := Ψ_{a,p−a} the *flat modes*. For a+c ≠ p we have |‖x_a‖\_𝕋−‖x_{p−c}‖\_𝕋| ≥ min(‖(a+c−p)ω‖\_𝕋,‖2t_\*+(a+p−c)ω‖\_𝕋), and 2t_\*+(a+p−c)ω ≡ ½−φ+(a−c)ω; so by (3.1), (Φ)

  |e_{ac}| ≥ cc₀²(1+|a−p/2|+|c−p/2|)^{−2.02} for a+c ≠ p.  (6.4)

*Slopes.* Let g_a = ⟨ψ_a,ℎ′(t_*)ψ_a⟩ = ℰ′(x_a). By Lemma 3.3 g_min := min{|g_a| : |a−p/2| ≤ k} ≥ k₊^{−C}; also |g_a| ≤ 4πλ.

*The mode space.* Let 𝓘 = {(a,c) : |a−p/2| ≤ k, |c−p/2| ≤ k}, 𝖥 = span{Ψ_{ac} : (a,c) ∈ 𝓘}, and P the orthogonal projection onto 𝖥. For f ∈ ℓ²(Z²)

  |((1−P)f)(m)| ≤ e^{−γ₂k/5}‖f‖ if |m₁−p/2| ≤ k/2, |m₂−p/2| ≤ k/2.  (6.5)

[The left side is ≤ ‖f‖(Σ_{(a,c)∉𝓘}|Ψ_{ac}(m)|²)^{1/2}, and by Σ_a|ψ_a(m₁)|² = Σ_c|φ_c(m₂)|² = 1 this sum is ≤ Σ_{|a−p/2|>k}|ψ_a(m₁)|²+Σ_{|c−p/2|>k}|φ_c(m₂)|². Use (6.2) and |a−m₁| ≥ ½|a−p/2|.] If v is supported in {|m_i−p/2| ≤ k/2}, then ‖(1−P)v‖² = ⟨v,(1−P)v⟩ ≤ (k+2)e^{−γ₂k/5}‖v‖², so ‖(1−P)v‖ ≤ e^{−γ₂k/12}‖v‖.

*The interaction.* Let W_k(n) = W(n) if |n₁+n₂−p| ≤ k/4 and |n₁−n₂| ≤ k/4, and W_k(n) = 0 otherwise; so W_k ∈ 𝒲. For n ∈ supp W_k we have |n_i−p/2| ≤ k/4. If |n_i−p/2| ≤ ΥN for i = 1, 2, then |n₁+n₂−p| ≤ 2ΥN ≤ k/4, |n₁−n₂| ≤ 2ΥN ≤ k/4 and W_k(n) = W(n). By (4.0) we have |W_k(n)| ≤ e^{−20(1+γ₃)M} at all free sites n at scale M, for M ∈ {m₀,M̃}; and supp W_k contains at most Ck² sites.

For s ∈ C let H(s) = H_{t_\*+s/2}^{W_k} = H₀+W_k+𝖵(s). Here 𝖵(s) = 𝖵¹(s)⊗1+1⊗𝖵²(s) with 𝖵¹(s) = h(t_\*+s/2)−h(t_\*), 𝖵²(s) = h(φ+t_\*+s/2)−h(φ+t_\*), and ‖𝖵(s)‖ ≤ C|s| for |s| ≤ 1. Let T(s) be the matrix of P(H(s)−E)P in the basis Ψ_{ac} of 𝖥. It is an entire function of s, complex symmetric, and real for real s.

**6.2 Reduction.** *If s is real, ‖T(s)^{−1}‖ ≤ Λ ≤ e^{γ₂k/20}, then ‖(H^W_{t_\*+s/2}−E)v‖ ≥ (2Λ)^{−1}‖v‖ for all v as in the proposition.* Indeed H^W_{t_\*+s/2}v = H(s)v, and ‖(H(s)−E)v‖ ≥ ‖P(H(s)−E)v‖ ≥ ‖T(s)Pv‖−C‖(1−P)v‖ ≥ (Λ^{−1}(1−e^{−γ₂k/12})−Ce^{−γ₂k/12})‖v‖. So we have to bound T(s)^{−1}.

**6.3 The far flat modes and the core.** Let K₀ = ⌈C₁₁K⌉ with a large constant C₁₁, 𝖥_f = span{Φ_a : K₀ < |a−p/2| ≤ k}, 𝖥_c = 𝖥⊖𝖥_f, and P_f, P_c the projections. We have |n₁−a|+|n₂−(p−a)|+|n₁−n₂| ≥ |2a−p| = 2|a−p/2|; so (6.2) and (1.1) give ‖W_kΦ_a‖ ≤ Ck₊^{C}e^{−c₄|a−p/2|} for |a−p/2| ≤ k, with c₄ = min(γ₂,1/C_int), and

  ‖W_kP_f‖ = ‖P_fW_k‖ ≤ q := e^{−100K},  (6.6)

if C₁₁ is large. Let A_c = P_cH(0)P_c = P_c(H₀+W_k)P_c on 𝖥_c, let 𝖥₁ be the spectral subspace of A_c for [−η₀,η₀], 𝗋 = dim 𝖥₁ and 𝖥₂ = 𝖥_c⊖𝖥₁, with the projections P₁, P₂.

*Claim:* 𝗋 ≤ m₀^{C₉}+2K₀+1.  (6.7)

Proof. By Lemma 4.3 for (L)\_{m₀}, with W_k, E = 0, t = t_\*, j = p, at most m₀^{C₉} strip sites (at scale m₀) of supp W_k are not fairly m₀-good for (H(0),0). Let u ∈ 𝖥₁ vanish at these sites and be orthogonal to Φ_a for |a−p/2| ≤ K₀. These are at most m₀^{C₉}+2K₀+1 linear conditions, so it is enough to show u = 0. Since H₀u ∈ 𝖥_c,

  H(0)u = A_cu+P_fW_ku+(1−P)W_ku, ‖A_cu‖ ≤ η₀‖u‖, ‖P_fW_ku‖ ≤ q‖u‖,

and the last term is ≤ Ce^{−γ₂k/5}‖u‖ at all m with |m_i−p/2| ≤ k/2, by (6.5). Let the strip site n ∈ supp W_k be fairly m₀-good for (H(0),0). By [V1, (6.1)], which holds for all u ∈ ℓ² with (H−E)u restricted to Q_M(n),

  |u(n)| ≤ 2e^{m₀^b}‖1_{Q_{m₀}(n)}H(0)u‖+2e^{−γ_{m₀}m₀}‖u‖ ≤ 5e^{−m₀^b}‖u‖.

At the free sites |W_k| ≤ e^{−20m₀}. So ‖W_ku‖ ≤ Cke^{−m₀^b}‖u‖ and ‖H₀u‖ = ‖A_cu−P_cW_ku‖ ≤ (η₀+Cke^{−m₀^b})‖u‖. But u is a combination of functions Ψ_{ac}, (a,c) ∈ 𝓘, a+c ≠ p, so ‖H₀u‖ ≥ ck₊^{−2.02}‖u‖ by (6.4). For N large this gives u = 0. ∎

**6.4 The comparison matrix T̂.** Let 𝖥̂ = 𝖥_f⊕𝖥₂; this is 𝖥 without the 𝗋-dimensional space 𝖥₁. Let T̂(s) be the compression of T(s) to 𝖥̂. With respect to 𝖥_f⊕𝖥₂ (real orthonormal bases)

  T̂(s) = [[D(s)−E+P_fW_kP_f, X(s)], [X(s)^⊤, B(s)−E]], D = P_f𝖵(s)P_f, X = P_f(W_k+𝖵(s))P₂, B = P₂H(s)P₂,

because H₀ vanishes on 𝖥_f. We have ‖X(s)‖ ≤ q+C|s|, ‖B(s)−B(0)‖ ≤ C|s| and |B(0)| ≥ η₀, for B(0) is the part of A_c in 𝖥₂.

*The block D(s) is explicit:*

  D(s) = u(s)·diag(g_a), u(s) = sin(πs)/π.  (6.8)

Indeed, for a ≠ a′ both factors of Φ_a = ψ_a⊗φ_{p−a} and Φ_{a′} are orthogonal to each other, so ⟨Φ_a,𝖵(s)Φ_{a′}⟩ = 0. By (6.3) ⟨φ_{p−a},𝖵²(s)φ_{p−a}⟩ = −⟨ψ_a,(h(t_\*−s/2)−h(t_\*))ψ_a⟩; hence ⟨Φ_a,𝖵(s)Φ_a⟩ = ⟨ψ_a,(h(t_\*+s/2)−h(t_\*−s/2))ψ_a⟩ = (sin(πs)/π)g_a by (3.5).

The map s ↦ u(s) is conformal near 0, real on R, with inverse s(u) = arcsin(πu)/π; for |u| ≤ 1/10 we have |u|/2 ≤ |s(u)| ≤ 2|u|, and 1 ≤ ds/du ≤ 2 for real u. From now on we use u as variable and write T(u), T̂(u), … for T(s(u)), …; all these functions are holomorphic for |u| < 2ρ. For |u| ≤ 3ρ/2 we have ‖(B(u)−E)^{−1}‖ ≤ 2/η₀, because ρ/η₀ is small. The Schur complement of B−E in T̂ is

  𝖲̂(u) = D−E+P_fW_kP_f−X(B−E)^{−1}X^⊤ = uG−E+ℛ(u), G = diag(g_a), ‖ℛ(u)‖ ≤ (C₁₃/η₀)(q+|u|²), |u| ≤ 3ρ/2.  (6.9)

ℛ is holomorphic and ℛ(ū) = ℛ(u)*. Further det T̂ = det(B−E)·det 𝖲̂, and by the block formula for the inverse

  ‖T̂(u)^{−1}‖ ≤ Cη₀^{−2}(1+‖𝖲̂(u)^{−1}‖).  (6.10)

*(a) A zero-free region.* Let 0 < u₀ ≤ ρ with |E| ≤ u₀g_min/4 and (C₁₃/η₀)q ≤ u₀g_min/8. Then

  ‖𝖲̂(u)^{−1}‖ ≤ 2/(|u|g_min) for all complex u with u₀ ≤ |u| ≤ ρ.  (6.11)

[|ug_a−E| ≥ ¾|u|g_min, and ‖ℛ(u)‖ ≤ |u|g_min/8+(C₁₃/η₀)ρ|u| ≤ |u|g_min/4, because (C₁₃/η₀)ρ ≤ g_min/8 for N ≥ C𝔡^{2/ε}.]

*(b) Monotonicity.* Let |E| ≥ e^{−K}, ς = sgn E, and u_\* = (η₀|E|/C₁₄)^{1/2}, C₁₄ = 52C₁₃. As |E| ≤ ρ², we have u_\* ≤ ρ/64 and |E|/u_\* = (C₁₄|E|/η₀)^{1/2} ≤ g_min/4; and q = e^{−100K} is small compared with η₀u_\*g_min and with η₀|E|. So (a) applies with u₀ = u_\*. *For real u with 0 < |u| ≤ u_\* the real symmetric matrix 𝖬(u) := u^{−1}𝖲̂(u) satisfies*

  ς𝖬′(u) ≥ |E|/(2u²),  (6.12)

*and 𝖲̂(u) is invertible for u = 0 and for all non-real u with |u| ≤ u_\*.*

Proof. 𝖬(u) = G−E/u+ℛ(u)/u. For complex u with 0 < |u| ≤ u_* Cauchy's estimate on the circle |z−u| = |u|/2 gives

  ‖(ℛ(u)/u)′‖ ≤ (4/|u|²)(C₁₃/η₀)(q+(9/4)|u|²) ≤ (4C₁₃/(η₀|u|²))·(13/4)·(η₀|E|/C₁₄) = |E|/(4|u|²).  (6.13)

For real u this gives (6.12). Let u = x+iy, y ≠ 0. For a unit vector f, Im⟨f,𝖬(u)f⟩ = ⟨f,(2i)^{−1}(𝖬(u)−𝖬(ū))f⟩. The term −E/u contributes Ey/|u|². The points ū and u are joined by an arc of the circle |z| = |u| of length ≤ π|y|; so by (6.13) the term ℛ(u)/u contributes at most ½π|y||E|/(4|u|²) < ½|E||y|/|u|². Hence Im⟨f,𝖬(u)f⟩ ≠ 0 and 𝖬(u) is invertible. Finally 𝖲̂(0) = −E+ℛ(0) with ‖ℛ(0)‖ ≤ C₁₃q/η₀ ≤ |E|/2. ∎

So for |E| ≥ e^{−K} all zeros of det T̂ in D(0,ρ) are real and lie in (−u_\*,u_\*)∖{0}.

**6.5 A reference point.** *There is u₁ ∈ [ρ/32,ρ/16] with ‖T(u₁)^{−1}‖ ≤ e^{3M̃}.*

Proof. By (L)_{M̃} all strip sites (at scale M̃) in supp W_k are M̃-good for (H_t^{W_k},E) for t outside a set of measure ≤ Ck²e^{−M̃^σ} ≤ Ck²e^{−m₀²} < ρ/1000. So there is s₁ ∈ [ρ/25,ρ/20] such that they are M̃-good for (H(s₁),E); let u₁ = u(s₁). Let v ∈ 𝖥, ‖v‖ = 1, and suppose δ₁ := ‖T(s₁)v‖ < e^{−3M̃}. As (H₀−E)v ∈ 𝖥, we have (H(s₁)−E)v = T(s₁)v+(1−P)(W_k+𝖵(s₁))v, and by (6.5) the last term is ≤ Ce^{−γ₂k/5} at the points m with |m_i−p/2| ≤ k/2. So [V1, (6.1)] with M = M̃ gives for the strip sites n ∈ supp W_k

  |v(n)| ≤ 2e^{M̃^b}(δ₁+CM̃e^{−γ₂k/5})+2e^{−γ_{M̃}M̃} ≤ e^{−c_\*M̃}, c_\* = min(1,γ₃/3),

and |W_k| ≤ e^{−20M̃} at the free sites. Hence ‖P(H₀+𝖵(s₁)−E)v‖ = ‖T(s₁)v−PW_kv‖ ≤ Cke^{−c_*M̃}. On the other hand write P(H₀+𝖵(s₁)−E)P in blocks with respect to the span of all flat modes Φ_a, |a−p/2| ≤ k, and the span of the other Ψ_{ac}, (a,c) ∈ 𝓘. The first diagonal block is u₁diag(g_a)−E by the proof of (6.8), and |u₁g_a−E| ≥ ρg_min/32−ρ² ≥ ρg_min/40. The second one is diag(e_{ac})−E+O(ρ), with inverse bounded by Ck₊^{2.02}, by (6.4). The off-diagonal blocks are O(ρ). So the Schur complement of the second block is u₁diag(g_a)−E+O(ρ²k₊^{2.02}), and P(H₀+𝖵(s₁)−E)P has an inverse on 𝖥 of norm ≤ k₊^C/ρ. We get 1 = ‖v‖ ≤ (k₊^C/ρ)Cke^{−c_*M̃} < 1, a contradiction. ∎

**6.6 The quotient.** Let 𝗋 ≥ 1 (if 𝗋 = 0, then T = T̂ and 6.7 is simpler). Let f = det T(u), g = det T̂(u), F = f/g. Neither f nor g vanishes identically, since T(u₁) is invertible by 6.5, and T̂(u) is invertible for |u| = ρ/2 by (6.10), (6.11), where (a) of 6.4 is applied with u₀ = u_* or with u₀ = u_m/2 as below. By the Schur complement formula F = det 𝖲₁, where

  𝖲₁(u) = P₁TP₁−P₁TP̂·T̂(u)^{−1}·P̂TP₁ is an 𝗋×𝗋 matrix, ‖𝖲₁‖ ≤ C(1+‖T̂^{−1}‖),  (6.14)

P̂ is the projection onto 𝖥̂, and 𝖲₁^{−1} = P₁T^{−1}P₁. In the case |E| < e^{−K} let u_m = e^{−K/4}. As K ≥ m₀², u_m ≤ ρ/64, and (a) of 6.4 applies with u₀ = u_m/2. So by (6.10), (6.11)

  ‖T̂(u)^{−1}‖ ≤ e^{CK} if |u| = ρ/2 and |E| ≥ e^{−K}, or if u_m/2 ≤ |u| ≤ ρ and |E| < e^{−K}.  (6.15)

For these u we have |F(u)| ≤ e^{C𝗋K}. At the point u₁ of 6.5 the operator T̂(u₁) is invertible by (6.10), (6.11), because u₁ ≥ ρ/32 is larger than u_* and u_m. So |F(u₁)| = |det 𝖲₁(u₁)| ≥ ‖𝖲₁(u₁)^{−1}‖^{−𝗋} ≥ e^{−3M̃𝗋}. So with Ξ = C₁₅(𝗋+1)(M̃+K)

  |F| ≤ e^Ξ for the u in (6.15), |F(u₁)| ≥ e^{−Ξ}, u₁ ∈ [ρ/32,ρ/16].  (6.16)

*Zeros of f and g for |E| ≥ e^{−K}.* We show (5.1) with 𝗇 = 2𝗋. For real u, |u| < ρ, let n_T(u), n_T̂(u) be the numbers of negative eigenvalues of T(u), T̂(u). As T̂ is a compression of T to a subspace of codimension 𝗋,

  n_T̂(u) ≤ n_T(u) ≤ n_T̂(u)+𝗋 (Cauchy's interlacing theorem).  (6.17)

n_T̂ is constant on intervals without zeros of g. By Haynsworth's formula n_T̂(u) is the number of negative eigenvalues of B(u)−E, which is constant on (−ρ,ρ), plus that of 𝖲̂(u) = u𝖬(u). By (6.12) the eigenvalues of ς𝖬(u) (real analytic branches) have positive derivatives on (0,u_\*] and on [−u_\*,0). So the order of a zero of g at u₀ ≠ 0 is dim ker 𝖬(u₀), and when u increases through u₀, n_T̂ changes by this number; the sign of the change is the same for all u₀ ∈ (0,u_\*), and the same for all u₀ ∈ (−u_\*,0). Let J be a compact interval in (0,u_\*] and let J′ = [α,β] ⊂ (0,ρ) be a slightly larger interval that contains no other zeros of f and g, f, g ≠ 0 at α, β. Then the number of zeros of g in J is |n_T̂(β)−n_T̂(α)|. The number of zeros of f in J is ≥ |n_T(β)−n_T(α)|, because f is the product of the real analytic eigenvalue branches of T(u). By (6.17), and since 0 ≤ n_T−n_T̂ ≤ 𝗋 at both points,

  #{zeros of f in J} ≥ #{zeros of g in J}−𝗋.

The same holds for J ⊂ [−u_\*,0). As g ≠ 0 in a neighbourhood of 0, a compact interval J ⊂ [−u_\*,u_\*] that contains 0 is split into two such intervals and a rest without zeros of g; so (5.1) holds with 𝗇 = 2𝗋.

**6.7 End of the proof of Proposition 6.1.** *Case |E| ≥ e^{−K}.* By (6.16) and 6.6, Lemma 5.2 applies: |F(u)| ≥ e^{−CKΞ} for u ∈ [−ρ/16,ρ/16] outside a set of measure ≤ (2𝗋+2)ρe^{−K}. We also need T̂(u)^{−1} for real u. If u_\* ≤ |u| ≤ ρ, then ‖𝖲̂(u)^{−1}‖ ≤ 2/(u_\*g_min) ≤ e^{2K}. If |u| ≤ |E|/(16πλ), |u| ≤ u_\*, then |ug_a| ≤ |E|/4, ‖ℛ(u)‖ ≤ |E|/4 and ‖𝖲̂(u)^{−1}‖ ≤ 2/|E| ≤ 2e^K. Let |E|/(16πλ) ≤ |u| ≤ u_\*. By (6.12) each of the at most 2k+1 ordered eigenvalues of ς𝖬(u) increases on (0,u_\*] and on [−u_\*,0) at least at the rate |E|/(2u_\*²) = C₁₄/(2η₀) ≥ 1. So outside a set of measure ≤ 4(2k+1)e^{−K} all of them are ≥ e^{−K} in modulus, and then ‖𝖲̂(u)^{−1}‖ ≤ |u|^{−1}e^K ≤ Ce^{2K}. By (6.10) ‖T̂(u)^{−1}‖ ≤ e^{3K} for real |u| ≤ ρ outside a set of measure ≤ Cke^{−K}.

*Case |E| < e^{−K}.* By (6.16) Lemma 5.3 applies with u_m = e^{−K/4}, log(ρ/u_m) ≤ K: |F(u)| ≥ e^{−C₀K²Ξ} for u_m ≤ |u| ≤ ρ/16 outside a set of measure ≤ C₀ρe^{−K}, and ‖T̂(u)^{−1}‖ ≤ e^{CK} there by (6.15). The set |u| < u_m has measure 2e^{−K/4}.

In both cases: for real u, |u| ≤ ρ/16, outside a set of measure ≤ e^{−K/5} we have |det 𝖲₁(u)| ≥ e^{−CK²Ξ} and ‖T̂(u)^{−1}‖ ≤ e^{CK}. Hence ‖𝖲₁(u)^{−1}‖ ≤ ‖𝖲₁(u)‖^{𝗋−1}/|det 𝖲₁(u)| ≤ e^{CK²Ξ}, and by the block formula ‖T(u)^{−1}‖ ≤ C(1+‖T̂(u)^{−1}‖)²(1+‖𝖲₁(u)^{−1}‖) ≤ e^{CK²Ξ}. By (6.7) and (6.1)

  K²Ξ ≤ CK²(m₀^{C₉}+K)(M̃+K) ≤ CN^{6σ+0.01+0.01} ≤ N^{0.025}, σ = 10^{−4}.

So ‖T^{−1}‖ ≤ ½exp(N^{0.03}). If |s| ≤ ρ/20, then |u(s)| ≤ ρ/20, and the measure in the variable s is at most twice that in u; 2e^{−K/5} ≤ e^{−N^{2σ}}. With 6.2 the proposition is proved. ∎

## 7. The induction

Let c₃ = (20/21)^{48} = 0.0961…, l₀ = ⌈N^{c₃}⌉ as in V1, let ε_a, C₉ be the constants of Lemmas 4.4, 4.3, and put

  ε = min{σ²/100, 1/(200C₉), c₃ε_a/20}, M₁ = ⌈N^{0.03}⌉.  (7.1)

So ε depends only on C_int. With m₀ = ⌈N^ε⌉, M₀ = ⌈N^{6ε}⌉, M̃ = ⌈M₀^{2/σ}⌉ we have for N ≥ C𝔡^{2/ε}: (6.1), and

  M₀^{1/ε_a} ≤ l₀, M₀^{C₉} ≤ ½l₀^{4/5}, M̃ ≤ N^{c₃/25}, 10N ≤ exp(M₀^σ/4), 2e^{−M₀^{1/5}} ≤ ρ² = e^{−2Γm₀}, M₁^{σ₀} ≥ N^{3σ}.  (7.2)

**7.1 A decay lemma with two window sizes.** We need a variant of [V1, Lemmas 6.3, 6.4]. Let H = Δ+V be real, |V−E| ≤ C_V.

**Lemma 7.1.** Let N ≥ C(C_V,ε,γ₃). Suppose

- (D1′) at most N^{4/5} sites of Q_N(x₀) are weakly M-good for (H,E) neither for M = m₀ nor for M = M₁;
- (D2) for every square S = Q_L(y) ⊂ Q_N(x₀) with l₀ ≤ L ≤ N: ‖(H−E)u‖ ≥ e^{−L^{0.9}}‖u‖ for all u supported in S.

Then x₀ is N-good for (H,E).

Proof. Let β′ = ½γ₃(1+½M₁^{−ϖ}). For M ∈ {m₀,M₁} we have γ_M ≥ ½γ₃(1+M₁^{−ϖ}) and γ_MM−β′(M+1) ≥ cM^{1−ϖ}−C ≥ log(2(2M+3)) [because γ_M−β′ = ½γ₃(M^{−ϖ}−½M₁^{−ϖ}) ≥ ¼γ₃M^{−ϖ} for M ≤ M₁]. So by [V1, (5.2)]: if y is weakly M-good and (H−E)f = 0 on Q_M(y), then |f(y)| ≤ e^{−β′(M+1)}max_{Q_{M+1}(y)}|f|.  (7.3)

We follow the proof of [V1, Lemma 6.3]; only the case j = 0 changes. Let all sites z of Q_{l₀}(y) be weakly M(z)-good with M(z) ∈ {m₀,M₁}, and (H−E)f = 0 on Q_{l₀}(y). Put y₀ = y, and as long as |y_i−y| ≤ l₀ and |y_i−y|+M(y_i) ≤ l₀ let y_{i+1} be a point of Q_{M(y_i)+1}(y_i) at which |f| is maximal. By (7.3) |f(y_i)| ≤ e^{−β′(M(y_i)+1)}|f(y_{i+1})|. If this never stops, f(y) = 0. If it stops at y_i, then Σ_{i′<i}(M(y_{i′})+1) ≥ |y_i−y| > l₀−M₁, so |f(y)| ≤ e^{−β′(l₀−M₁)}max_{Q_{l₀+1}(y)}|f|. Thus y is 0-regular with β₀ = β′(1−M₁/l₀) ≥ β′(1−CN^{−ϖ}), because c₃−0.03 > ϖ. The other steps are unchanged; they use (D2), the bound N^{4/5} for the number of bad sites, and β_j ≥ γ₃/4, and they lose a factor 1−CN^{−ϖ}. The result is: |f(x₀)| ≤ e^{−γ′N}max_{Q_{N+1}(x₀)}|f| for every real f on Q_{N+1}(x₀) with (H−E)f = 0 on Q_N(x₀), γ′ = β′(1−CN^{−ϖ}).

In the proof of [V1, Lemma 6.4] this is used with γ′−γ_N = ½γ₃(½M₁^{−ϖ}−N^{−ϖ})−β′CN^{−ϖ} ≥ cN^{−0.03ϖ}, so (γ′−γ_N)N ≥ cN^{1/2}, and the conclusion is that x₀ is N-good. ∎

**7.2 The result.**

**Proposition 7.2.** There is a constant C₁₆ (depending on λ, ω, C_int) with the following property. Let M₂ = C₁₆𝔡^{2/ε}. If sup|U| ≤ exp(−2γ₃M₂^{2/ε}), then (L)_M holds for all integers M ≥ M₂.

**Proof.** All conditions of Section 4 have the form M ≥ C or M ≥ C𝔡⁶, and 6 ≤ 2/ε; those of Sections 6 and 7 have the form N ≥ C𝔡^{2/ε}. So we can choose C₁₆ such that all these conditions hold for M, N ≥ M₂. Let sup|U| ≤ exp(−2γ₃M₂^{2/ε}). Then (L)\_M holds for M₂ ≤ M ≤ M₂^{2/ε} by Lemma 4.2. Let N > M₂^{2/ε} be an integer such that (L)\_M holds for all M with M₂ ≤ M < N. Then M₂ ≤ m₀ ≤ M₀ ≤ M̃ < N and (L)\_{m₀}, (L)\_{M₀}, (L)_{M̃} hold. We show (L)_N.

Fix W ∈ 𝒲, |E| ≤ E_max and a strip site x₀ at scale N, i.e. |x₀,₁−x₀,₂| ≤ ΥN. Let j₀ = x₀,₁+x₀,₂ and 𝔬 = ρ² = e^{−2Γm₀}. If |E| ≥ 𝔬 let 𝒯 = R/Z. If |E| < 𝔬 let

  𝒯 = {t ∈ R/Z : ‖2t+φ+jω−½‖_𝕋 ≥ 𝔬 for all integers j with |j−j₀| ≤ 5N}.

*Step 1 (t ∈ 𝒯).* Let S = Q_L(y) ⊂ Q_N(x₀), l₀ ≤ L ≤ N. For t ∈ 𝒯 the hypotheses of Lemma 4.4 (ii) hold with M = M₀ and x = y: |y₁−y₂| ≤ (Υ+2)N ≤ exp(M₀^{σ₀}/4), and |j−y₁−y₂| ≤ 2L+M₀ implies |j−j₀| ≤ 2(N−L)+2L+M₀ ≤ 5N. By Lemmas 4.3 and 4.4

  at most M₀^{C₉}+½L^{4/5} ≤ L^{4/5} sites of S are not fairly M₀-good for (H_t^W,E), for every t ∈ 𝒯.  (7.4)

By (L)_{M̃} for the strip sites and Lemma 4.1 for the free sites (at scale M̃) the set of t ∈ R/Z for which some site of Q_N(x₀) is not M̃-good for (H_t^W,E) has measure ≤ 2(2N+1)²e^{−M̃^σ} ≤ 2(2N+1)²e^{−M₀²} < e^{−4γ₃M₀}.  (7.5)

𝒯 is the circle or the complement of at most 22N arcs of length 𝔬, whose centres t satisfy 2t ≡ ½−φ−jω and have mutual distances ≥ ½min(½,min_{1≤|j|≤10N}‖jω‖_𝕋) ≥ cN^{−1.01}. So 𝒯 is an interval of length 1 (circle cut at a point) or a union of ≤ 22N intervals of length ≥ cN^{−1.01}. We apply [V1, Lemma 6.2] on each of these intervals I. There |I| ≥ 1 is supposed; the proof uses only that |I| is not smaller than the number r = e^{−2γ₃M₀}/(4C_A) in it, so that I∩[s₀−r/8,s₀+r/8] has length ≥ r/8 for s₀ ∈ I, and |I| ≤ 2. (W1) with 𝔪 = L^{4/5} is (7.4), and (W2) is (7.5). The condition M₀ ≥ C₇log(2L+3) there holds, because M₀ ≥ m₀ ≥ (log N)². With L^{1/25} in place of the K there we get, as in V1: for t ∈ 𝒯 outside a set of measure ≤ CN·e^{−L^{1/25}},

  ‖(H_t^W−E)u‖ ≥ exp(−C₇L^{1/25}L^{4/5}M̃)‖u‖ ≥ e^{−L^{0.9}}‖u‖ for all u supported in S.

There are ≤ 9N³ squares S. So for t ∈ 𝒯 outside a set of measure ≤ CN⁴e^{−N^{c₃/25}} condition (D2) of [V1, Lemma 6.3] holds, (D1) holds by (7.4) with L = N, and by [V1, Lemma 6.4] (with 6ε in place of ε₁) x₀ is N-good for (H_t^W,E). As c₃/25 > 2σ, the exceptional set has measure ≤ ½e^{−N^σ}. If |E| ≥ 𝔬 this proves (L)_N.

*Step 2 (t ∉ 𝒯).* Let |E| < 𝔬 = ρ² and t ∉ 𝒯. Then there are p ∈ Z with |p−j₀| ≤ 5N, t_\* with 2t_\*+φ+pω ≡ ½ mod 1 and a real s, |s| < ρ², with t ≡ t_\*+s/2. For given N, j₀ there are ≤ 22N pairs (p,t_\*) with t_\* ∈ [0,1). Fix one of them. We show that x₀ is N-good for all these s outside a set of measure ≤ exp(−½N^{2σ}); then the total measure of the exceptional t ∉ 𝒯 is ≤ 22N·exp(−½N^{2σ}) ≤ ½e^{−N^σ}, and (L)_N is proved.

*(D2).* For n ∈ Q_N(x₀) we have |n₁+n₂−p| ≤ 7N, |n₁−n₂| ≤ (Υ+2)N, hence |n_i−p/2| ≤ (Υ+9)N/2 ≤ ΥN. So Proposition 6.1 applies to all v supported in Q_N(x₀). Outside a set of s of measure ≤ e^{−N^{2σ}} we get ‖(H_t^W−E)v‖ ≥ exp(−N^{0.03})‖v‖ for these v. This implies (D2), because N^{0.03} ≤ l₀^{0.9}.

*(D1′).* We go through the sites n ∈ Q_N(x₀).
1. Strip sites at scale m₀, |n₁−n₂| ≤ Υm₀: by (L)_{m₀} and Lemma 4.3 at most m₀^{C₉} of them are not fairly m₀-good for (H_t^W,E).
2. |n₁−n₂| > Υm₀ and |n₁+n₂−p| > m₀. In the notation of 6.1 the phase of the site n at t_* is (x_{n₁},y_{n₂}), and x_{n₁}, y_{n₂} ∈ DC_ω(κ) with κ ≥ cc₀N^{−1.01} ≥ e^{−6γ₃m₀}. For |a|,|c| ≤ m₀/4 we have n₁+a+n₂+c ≠ p, so by (6.4) |ℰ(x_{n₁+a})+ℰ(y_{n₂+c})−E| = |e_{n₁+a,n₂+c}−E| ≥ cc₀²N^{−2.02}−ρ² ≥ e^{−m₀^b/2}, since 𝔡 ≤ m₀^{1/2}. As |t−t_*| ≤ ρ² ≤ ½e^{−5γ₃m₀}, Lemma 2.2 gives 𝒥_{m₀,γ₃}(n;H_t^0,E) ≤ ¼e^{−2γ₃m₀}; n is free at scale m₀, so n is m₀-good for (H_t^W,E) by (4.0) and [V1, Lemma 5.2].
3. |n₁+n₂−p| ≤ m₀ and |n₁−n₂| > ΥM₁. These are free sites at scale M₁, and there are ≤ CNm₀ of them. By Lemma 4.1 they are all M₁-good for (H_t^W,E) for t outside a set of measure ≤ CNm₀e^{−M₁^{σ₀}} ≤ e^{−N^{2σ}} (see (7.2)).
4. |n₁+n₂−p| ≤ m₀ and |n₁−n₂| ≤ ΥM₁: there are at most Cm₀M₁ such sites.

So for s outside a set of measure ≤ Ce^{−N^{2σ}} at most m₀^{C₉}+Cm₀M₁ ≤ N^{4/5} sites of Q_N(x₀) are weakly good neither at scale m₀ nor at scale M₁. This is (D1′), and Lemma 7.1 shows that x₀ is N-good for (H_t^W,E). ∎

**7.3 The sets 𝒦_𝗊.** For an integer 𝗊 ≥ 2 let 𝒦_𝗊 be the set of all (ω,φ) ∈ [0,1]×R such that
- ω ∈ DC(1/𝗊), and (Φ) holds with c₀ = e^{−𝗊};
- (F)_M of Proposition 2.3 holds for all integers M ≥ 𝗊;
- (L)_M holds for all integers M ≥ 𝗊 and all U ∈ 𝒱(C_int) with sup|U| ≤ e^{−𝗊}.

Let 𝗆(ω,φ) ∈ {2,3,…}∪{∞} be the smallest 𝗊 with (ω,φ) ∈ 𝒦_𝗊 (∞ if there is none).

**Lemma 7.3.** (1) 𝒦_𝗊 is closed, 1-periodic in φ, and 𝒦_𝗊 ⊂ 𝒦_{𝗊+1}. (2) The statement (0) of Theorem 1 is true with C₁₇ = 4/ε². (3) For ω ∈ DC_* and 0 < c ≤ ½ the set of all φ ∈ [0,1] with inf_j(1+|j|)^τ‖φ−½−jω‖_𝕋 < c has measure ≤ C(τ)c.

Proof. (1) Periodicity and monotonicity are clear. DC(1/𝗊) and (Φ) are closed conditions. For given M, W (built from a given U), n, E the set {(ω,φ,t) : 𝒥_{M,γ_M}(n;H_t^W,E) > e^{−2γ_MM}} is open, because 𝒥 is continuous ([V1, (5.4)]). So the measure of its t-section is a lower semicontinuous function of (ω,φ), and the condition that it is ≤ e^{−M^σ} is closed. (L)\_M is an intersection of such conditions. The same holds for (F)\_M, since 𝔉_M(𝔬) is defined by non-strict inequalities. (2), (3) Let ω ∈ DC_\*, and let c₀ > 0 be as in (1.3), so (Φ) holds. If 𝗊 ≥ C(ω)𝔡^{4/ε²} with a large constant C(ω), then ω ∈ DC(1/𝗊), e^{−𝗊} ≤ c₀, (F)_M holds for M ≥ 𝗊 by Proposition 2.3, and 𝗊 ≥ max(M₂,2γ₃M₂^{2/ε}), so (L)_M holds for M ≥ 𝗊 and all U in question by Proposition 7.2. Hence 𝗆(ω,φ) ≤ C(ω)𝔡^{4/ε²}+1. Conversely, if 𝗆(ω,φ) = 𝗊 < ∞, then ω ∈ DC(1/𝗊), and (Φ) holds with e^{−𝗊}, so c₀ ≥ e^{−𝗊} > 0; this is the last statement on 𝗆 in (0). For j ≠ 0 and fixed φ, and also for all j and fixed ω, the set where ‖φ−½−jω‖_𝕋 < c(1+|j|)^{−τ} has measure ≤ 2c(1+|j|)^{−τ}; the sum over j is ≤ C(τ)c. This is (3), and with c → 0 we see that c₀ > 0 for a.e. (ω,φ) and, for fixed φ ∉ ½+Z, for a.e. ω (for j = 0 use ‖φ−½‖_𝕋 > 0). ∎

## 8. Localization

In this section fix an integer 𝗊 ≥ 2 and U ∈ 𝒱(C_int) with sup|U| ≤ e^{−𝗊}. If (ω,φ) ∈ 𝒦_𝗊, then (L)_M and (F)_M hold for all M ≥ 𝗊, ω ∈ DC(1/𝗊), and (Φ) holds with c₀ = e^{−𝗊}. So by the remark at the end of Section 4 all lemmas of Section 4 hold with constants that are the same for all (ω,φ) ∈ 𝒦_𝗊. The constants C and the condition "N large" may depend on 𝗊, λ, C_int, on a number δ ∈ (0,1], and in 8.2–8.4 on an integer p ≥ 2 (the exponent in the polynomial bound for ψ), but not on (ω,φ) ∈ 𝒦_𝗊, on θ, on energies or on solutions ψ. The sets 𝐁_N(θ), T_N and F_𝗊 below do not depend on p.

**8.1 Elimination of the energies that are not too small.** For an integer N let

  C₄ = σ/(24ε), M = ⌈(log 𝖶)^{C₄}⌉, M₀ = ⌈M^{6ε}⌉, M̃ = ⌈M₀^{2/σ}⌉, l₀ = ⌈M^{c₃}⌉,

where the numbers 𝖶 = 𝖶_N and δ′ = δ′_N are chosen in one of two ways:

  (I) 𝖶_N = N^{100}, δ′_N = δ;
  (II) 𝖶_N = ⌈exp((log N)^{K₁})⌉ with K₁ = 100/σ², δ′_N = 4exp(−M₀^{1/5}).

The choice (I) gives better bounds for |E| ≥ δ; the choice (II) is needed for bounds that are uniform near E = 0. M₀, M̃, l₀ are the numbers of Section 7 with M in place of N; so (7.2) holds with M in place of N, for N large. As ε ≤ σ²/100, we have σC₄ > 4 and M^σ ≥ (log 𝖶)³; and M₀ ≤ M̃ ≤ C(log 𝖶)^{1/2}, hence for N large

  𝖶^{−1/2} ≤ ¼exp(−γ_{M′}M′−M′^b) for M′ ∈ {M₀,M̃}, and 𝖶^{−1/2} ≤ 4e^{−M₀^{1/5}} ≤ δ′_N ≤ 1.  (8.1)

In case (II) M₀ ≥ (log 𝖶)^{6εC₄} = (log 𝖶)^{σ/4} ≥ (log N)^{25/σ}, so

  δ′_N ≤ 4exp(−(log N)^{5/σ}).  (8.2)

Fix θ ∈ R², put φ = θ₂−θ₁, Ω = {ω ∈ [0,1] : (ω,φ) ∈ 𝒦_𝗊}. For y ∈ Z² let H^{(N′,y)}\_ω be the restriction (Dirichlet) of H_{ω,θ,U} to ℓ²(Q_{N′}(y)). Let 𝐁_N(θ) be the set of all ω ∈ [0,1] for which there are y ∈ Q_N(0), an integer N′ ∈ [N/2,N], an eigenvalue E of H^{(N′,y)}\_ω with 3δ′\_N/4 ≤ |E| ≤ E_max, and x ∈ Z² with 𝖶/4 ≤ |x| ≤ 4𝖶, such that x is not M-good for (H_{ω,θ,U},E).

**Proposition 8.1.** |𝐁_N(θ)∩Ω| ≤ N^{−2} for N large (for both choices).

**Proof.** *Step 1 (branches).* As in Step 1 of the proof of [V1, Prop. 8.1] (which does not use anything about ω, θ, U) there is a set 𝒵_N(θ) ⊂ [0,1], |𝒵_N(θ)| ≤ CN⁸/𝖶 ≤ CN^{−92}, such that for ω₀ ∈ [0,1]∖𝒵_N(θ), y ∈ Q_N(0) and N′ ∈ [N/2,N] the eigenvalues of H^{(N′,y)}_ω in D(ω₀,8/𝖶) are holomorphic functions E(ω) (at most (2N+1)² of them), bounded by C, real for real ω, with |E(ω)−E(ω′)| ≤ CN|ω−ω′| for real ω, ω′ in this disc. [In V1 the box is centred at 0. Here the sites n of the box satisfy |n_i| ≤ 2N, so the discriminant for one pair (N′,y) has at most 4N(2N+1)⁴ zeros in C∖{0}, and there are ≤ CN³ pairs.]

*Step 2 (one site and one branch).* Let ω₀ ∈ Ω∖𝒵_N(θ), let E(·) be one of these branches, 5δ′/8 ≤ |E(ω₀)| ≤ E_max with δ′ = δ′_N, and let 𝖶/4 ≤ |x| ≤ 4𝖶. We claim: for N large

  |{s ∈ [−1,1] : x is not M-good for (H(s),𝖤(s))}| ≤ e^{−M^σ} ≤ e^{−(log 𝖶)³}, where H(s) = H_{ω₀+s/𝖶,θ,U}, 𝖤(s) = E(ω₀+s/𝖶).  (8.3)

Put e = x/𝖶, so ¼ ≤ max|e_i| ≤ 4, and E₀ = E(ω₀). For n ∈ Q_{2M}(x) the phases of H(s) are

  θ_i+n_i(ω₀+s/𝖶) = (θ_i+se_i)+n_iω₀+(n_i−x_i)s/𝖶.

*Case A: |x₁−x₂| ≤ ΥM.* Then |e₁−e₂| ≤ ΥM/𝖶, so 1/5 ≤ |e₁| ≤ 5. Let H^{fr}(s) = H_{ω₀,(θ₁+se₁,θ₂+se₁),U}. This is the operator H_t^U of Section 4 for (ω₀,φ), with t = θ₁+se₁.
*Case B: |x₁−x₂| > ΥM.* Let H^{fr}(s) = H_{ω₀,θ+se,0}. For n ∈ Q_{M+M̃}(x) we have |n₁−n₂| > ΥM−2(M+M̃) ≥ (Υ−3)M, so |U(n)| ≤ e^{−20M} ≤ 1/𝖶 by (4.0).

In both cases the potentials of H(s) and H^{fr}(s) differ on Q_{M+M̃}(x) by at most CM/𝖶, and |𝖤(s)−E₀| ≤ CN/𝖶; the sum is ≤ 𝖶^{−1/2}. By [V1, (5.1)] and (8.1): *if n ∈ Q_M(x) is fairly M′-good for (H^{fr}(s),E₀), M′ ∈ {M₀,M̃}, then n is weakly M′-good for (H(s),𝖤(s)).*

We verify the assumptions of [V1, Lemma 6.2] for the pair (H(s),𝖤(s)), I = [−1,1], with M₀, M̃, and for S = Q_L(z) ⊂ Q_M(x), l₀ ≤ L ≤ M.
- Holomorphy: for s ∈ D(s₀,1), s₀ ∈ I, n ∈ Q_{2M}(x) we have |Im(n_is/𝖶)| ≤ 5 and |s| ≤ 2 < 8, so the potential and 𝖤(·) are holomorphic and bounded by C.
- (W1) with 𝔪 = L^{4/5}: for every s ∈ I at most L^{4/5} sites of S are not fairly M₀-good for (H^{fr}(s),E₀). In Case A, at most M₀^{C₉} ≤ ½L^{4/5} strip sites (at scale M₀) of S are not fairly M₀-good by Lemma 4.3 with j = z₁+z₂. For the free sites in Case A the interaction is ≤ e^{−20(1+γ₃)M₀} on the windows Q_{M₀}(n) by (4.0), and in Case B it is 0; by Lemma 4.4 (i) with 𝔬 = 2e^{−M₀^{1/5}} ≤ δ′/2 ≤ |E₀| at most ½L^{4/5} of them are not fairly M₀-good.
- (W2): the set of all s ∈ I for which some n ∈ Q_M(x) is not M̃-good for (H^{fr}(s),E₀) has measure ≤ CM²e^{−M̃^σ} ≤ CM²e^{−M₀²} < e^{−4γ₃M₀}. For the strip sites (at scale M̃) in Case A this is (L)\_{M̃}; the map s ↦ θ₁+se₁ has derivative of modulus ≥ 1/5 and covers R/Z at most 12 times. For the free sites in Case A and all sites in Case B we use (F)\_{M̃} on the lines s ↦ (θ₁+se₁,θ₂+se₁)+(n₁ω₀,n₂ω₀) and s ↦ θ+se+(n₁ω₀,n₂ω₀), with 𝔬 = δ′/2 ≥ e^{−M̃^{1/5}}, |E₀| ≥ 𝔬, and [V1, (5.3), Lemma 5.2], where in Case A the interaction on Q_{M̃}(n) is estimated by (4.0). (In Case A the vector (e₁,e₁) has entries of modulus between 1/5 and 5; we divide the interval I into parts and rescale s, so that (F)_{M̃} applies.)

So by [V1, Lemma 6.2] with L^{1/25} in place of the K there, applied to the ≤ 9M³ squares S (note M₀ ≥ C₇log(2L+3) for N large): for s ∈ I outside a set of measure ≤ CM³e^{−M^{c₃/25}} ≤ e^{−M^σ} condition (D2) of [V1, Lemma 6.3] holds for (H(s),𝖤(s)) on Q_M(x). (D1) holds for all s ∈ I by (W1) with L = M. By [V1, Lemma 6.4] (with M in place of N and ε₁ = 6ε) x is M-good for (H(s),𝖤(s)) for these s. This is (8.3).

*Step 3 (summation).* This is Step 3 of V1: for 0 ≤ l < 𝖶 let I_l = [l/𝖶,(l+1)/𝖶]. If I_l contains a point ω₀ ∈ Ω∖𝒵_N(θ), then every ω ∈ I_l∩𝐁_N(θ) lies, for some N′, y, some branch E(·) and some x, in the image of the set in (8.3) under s ↦ ω₀+s/𝖶; note that |E(ω₀)−E(ω)| ≤ CN/𝖶 < δ′/8 by (8.1) and |E(ω₀)| < E_max by the remark below. So

  |𝐁_N(θ)∩I_l| ≤ CN³·N²·𝖶²·𝖶^{−1}e^{−(log 𝖶)³} ≤ 𝖶^{−1}e^{−(log 𝖶)²},

and |𝐁_N(θ)∩Ω| ≤ |𝒵_N(θ)|+e^{−(log 𝖶)²} ≤ N^{−2}. ∎

*Remark.* For real ω we have ‖H^{(N′,y)}_ω‖ ≤ 4+4λ+sup|U| < E_max. So all eigenvalues satisfy |E| < E_max, and the condition |E| ≤ E_max in the definition of 𝐁_N(θ) is always satisfied.

**8.2 Decay if E is not too small.** *Let N be large, ω ∈ Ω∖𝐁_N(θ), H = H_{ω,θ,U}. Let Hψ = Eψ, |E| ≥ δ′_N, |ψ(n)| ≤ (1+|n|)^p for all n, and |ψ(y)| ≥ exp(−γ₃N^{6ε}/4) for some y with |y| ≤ N. Then |ψ(x)| ≤ e^{−γ₃|x|/20} for 𝖶_N/2 ≤ |x| ≤ 2𝖶_N.*

Proof. We have |E| ≤ ‖H‖ < E_max, since a polynomially bounded solution ψ ≢ 0 exists only for E in the spectrum of H (cut-offs of ψ give a Weyl sequence). Let M₄ = ⌈N^{6ε}⌉. By Lemma 4.3 (j = y₁+y₂) for the strip sites at scale M₄, and by (4.0) and Lemma 4.4 (i) for the free sites (x = y, L = N, 𝔬 = 2e^{−M₄^{1/5}} ≤ δ′_N, as M₀ ≤ C(log 𝖶)^{1/2} ≤ M₄) at most M₄^{C₉}+½N^{4/5} ≤ N^{4/5} sites of Q_N(y) are not fairly M₄-good for (H,E); here H = H_t^U with t = θ₁. There are more than N^{1−6ε}/50 > N^{4/5} disjoint annuli {n : ||n−y|−N′| ≤ 5M₄} with N/2+5M₄ ≤ N′ ≤ N−5M₄; so one of them consists of fairly M₄-good sites. For |n−y| ∈ {N′,N′+1} we can apply [V1, (5.2)] four times without leaving this annulus:

  |ψ(n)| ≤ (2(2M₄+3)e^{−γ_{M₄}M₄})⁴(2+2N)^p ≤ e^{−1.5γ₃M₄}.

Let u = ψ·1_{Q_{N′}(y)}. Then ‖(H^{(N′,y)}_ω−E)u‖ ≤ CN^{1/2}e^{−1.5γ₃M₄} and ‖u‖ ≥ |ψ(y)| ≥ e^{−γ₃M₄/4}. So H^{(N′,y)}_ω has an eigenvalue E′ with |E′−E| ≤ e^{−γ₃M₄} ≤ δ′_N/4, and |E′| ≥ 3δ′_N/4. As ω ∉ 𝐁_N(θ), all x with 𝖶/4 ≤ |x| ≤ 4𝖶 are M-good for (H,E′). In both cases M is at most a power of log N, so e^{−γ₃M₄} ≤ ¼e^{−γ_MM−M^b}, and by [V1, (5.1)] these x are weakly M-good for (H,E). For 𝖶/2 ≤ |x| ≤ 2𝖶 apply [V1, (5.2)] k = ⌊𝖶/(4(M+1))⌋ times:

  |ψ(x)| ≤ (2(2M+3)e^{−γ_MM})^k(1+4𝖶)^p ≤ e^{−γ₃𝖶/10} ≤ e^{−γ₃|x|/20}. ∎

**8.3 Small energies.** For an integer N let M′ = ⌈(log N)^{2/σ}⌉, and let T_N = T_N(ω,φ) be the set of all t ∈ [0,1] for which some x ∈ Q_{4N}(0) is not M′-good for (H_t^U,0). *Let (ω,φ) ∈ 𝒦_𝗊 and N large. Then |T_N| ≤ CN²e^{−(log N)²}. If t ∈ [0,1]∖T_N, H = H_t^U = H_{ω,(t,φ+t),U}, Hψ = Eψ, |ψ(n)| ≤ (1+|n|)^p for all n, and |E| ≤ δ′_N with the number δ′_N of case (II), then |ψ(y)| ≤ e^{−γ₃N/10} for all y ∈ Q_N(0).*

Proof. For |x| ≤ 4N we have |x₁−x₂| ≤ 8N ≤ exp(M′^{1/6}); so (L)\_{M′} for the strip sites and Lemma 4.1 for the free sites give |T_N| ≤ (8N+1)²·2e^{−M′^σ}. By (8.2) δ′\_N ≤ ¼e^{−γ_{M′}M′−M′^b}, because 2/σ < 5/σ. So for t ∉ T_N all x ∈ Q_{4N}(0) are weakly M′-good for (H,E) by [V1, (5.1)]. For y ∈ Q_N(0) apply [V1, (5.2)] k = ⌊N/(M′+1)⌋ times, starting at y: |ψ(y)| ≤ (2(2M′+3)e^{−γ_{M′}M′})^k(2+2N)^p ≤ e^{−γ₃N/10}. ∎

**8.4 A uniform statement for a.e. phase.** *Let φ ∈ R. For a.e. (ω,t) ∈ [0,1]² with (ω,φ) ∈ 𝒦_𝗊 there is for every p ≥ 2 a number N₀ such that the following holds for all integers N ≥ N₀, with 𝖶_N of case (II). Let H = H_{ω,θ,U}, θ = (t,φ+t), E ∈ R, Hψ = Eψ, |ψ(n)| ≤ (1+|n|)^p for all n, and |y| ≤ N. Then*

  |ψ(y)| ≤ exp(−γ₃N^{6ε}/4), or |ψ(x)| ≤ e^{−γ₃|x|/20} for all x with |x| ≥ 𝖶_N/2.  (8.4)

Proof. We use case (II) of 8.1. Let F_𝗊 be the set of all (ω,φ,t) ∈ [0,1]×R×[0,1] with (ω,φ) ∈ 𝒦_𝗊 for which, with θ = (t,φ+t), ω ∈ 𝐁_N(θ) for infinitely many N, or t ∈ T_N(ω,φ) for infinitely many N. It is a Borel set: 𝒦_𝗊 is closed, {(ω,φ,t) : ω ∈ 𝐁_N(θ)} is a finite union of projections along the compact E-range of sets {det(E−H^{(N′,y)}\_{ω,θ}) = 0, 3δ′\_N/4 ≤ |E| ≤ E_max, 𝒥_{M,γ_M}(x;H_{ω,θ,U},E) > e^{−2γ_MM}}, which are σ-compact because 𝒥 is continuous, and {(ω,φ,t) : t ∈ T_N(ω,φ)} is relatively open. Fix φ. For fixed t the set of all ω ∈ [0,1] with (ω,φ) ∈ 𝒦_𝗊 that belong to infinitely many 𝐁_N((t,φ+t)) is a null set by Proposition 8.1 and the Borel–Cantelli lemma. For fixed ω with (ω,φ) ∈ 𝒦_𝗊 the set of all t ∈ [0,1] that belong to infinitely many T_N(ω,φ) is a null set by 8.3. So by Fubini's theorem {(ω,t) : (ω,φ,t) ∈ F_𝗊} is a null set for every φ.

Let (ω,φ) ∈ 𝒦_𝗊, (ω,φ,t) ∉ F_𝗊, and let N₀ be so large that ω ∉ 𝐁_i(θ), t ∉ T_i(ω,φ), 𝖶_{i+1} ≤ 4𝖶_i, exp(−γ₃i^{6ε}/4) > e^{−γ₃i/10} for all i ≥ N₀, and that 8.2, 8.3 apply for these i. Let N ≥ N₀, |y| ≤ N, |ψ(y)| > exp(−γ₃N^{6ε}/4), and let i ≥ N. Then |ψ(y)| > exp(−γ₃i^{6ε}/4) > e^{−γ₃i/10}, so |E| > δ′_i by 8.3, and 8.2 gives |ψ(x)| ≤ e^{−γ₃|x|/20} for 𝖶_i/2 ≤ |x| ≤ 2𝖶_i. The union of these annuli over i ≥ N is {|x| ≥ 𝖶_N/2}. ∎

**8.5 Proof of Theorem 1 (a), (b), (c).** Let 𝗆 be the function of 7.3; (0) is Lemma 7.3. Let U be as in the theorem. By [V1, 9.2] there is a finite measure ν with ν(B) = 0 ⇔ χ_B(H) = 0, such that for ν-a.e. E there is ψ ≢ 0 with Hψ = Eψ and |ψ(n)| ≤ (1+|n|)². So if every polynomially bounded solution with E ≠ 0 decays exponentially, then ν-a.e. E ≠ 0 is an eigenvalue; there are at most countably many eigenvalues, so ν is carried by a countable set (which may contain 0), and the spectrum is pure point. (∗)

(a) Let θ ∈ R². We use case (I) of 8.1. For 𝗊 ≥ 2 with sup|U| ≤ e^{−𝗊} and δ = 1/i, i = 1,2,…, let 𝖭_{𝗊,i} be the set of ω with (ω,θ₂−θ₁) ∈ 𝒦_𝗊 that belong to infinitely many 𝐁_N(θ). These are null sets by Proposition 8.1 and the Borel–Cantelli lemma. Let sup|U| ≤ exp(−𝗆(ω,θ₂−θ₁)), 𝗆(ω,θ₂−θ₁) < ∞, and ω ∉ ∪𝖭_{𝗊,i}. Let ψ ≢ 0 be a polynomially bounded solution of Hψ = Eψ, E ≠ 0; we may assume |ψ(n)| ≤ (1+|n|)^p for some p ≥ 2. Let 𝗊 = 𝗆(ω,θ₂−θ₁), 1/i ≤ |E|, ψ(y) ≠ 0. For all large N we have |ψ(y)| ≥ exp(−γ₃N^{6ε}/4), and 8.2 with δ = 1/i shows |ψ(x)| ≤ e^{−γ₃|x|/20} for N^{100}/2 ≤ |x| ≤ 2N^{100}, hence for all large |x|. With (∗) this is (a).

(b) Let 𝗊 = 𝗆(ω,φ). By 8.3 a.e. t ∈ [0,1], and by periodicity a.e. t ∈ R (mod 1), belongs to only finitely many T_N. For such t let Hψ = 0, |ψ(n)| ≤ C_ψ(1+|n|)^p. Then 8.3 with E = 0, applied to ψ/C_ψ, gives |ψ(y)| ≤ C_ψe^{−γ₃N/10} for each fixed y and all large N. So ψ = 0.

(c) *Let 𝗊 ≥ 2 with sup|U| ≤ e^{−𝗊}, (ω,φ) ∈ 𝒦_𝗊, t ∈ [0,1] and (ω,φ,t) ∉ F_𝗊. Then the spectrum of H is pure point, and all polynomially bounded solutions decay exponentially.* (∗∗) For then we have (8.4). If ψ ≢ 0 is a polynomially bounded solution, normalized as in (a), and ψ(y) ≠ 0, then the first alternative in (8.4) is false for N large, so |ψ(x)| ≤ e^{−γ₃|x|/20} for all large |x|. The spectrum is pure point by (∗).

If 𝗆(ω,φ) < ∞ and sup|U| ≤ exp(−𝗆(ω,φ)), we take 𝗊 = 𝗆(ω,φ). The set of all (ω,φ,t) that belong to F_𝗊 for some 𝗊 with sup|U| ≤ e^{−𝗊} is a Borel set, and by 8.4 its section at φ is a null set for every φ. So for every fixed φ (∗∗) applies for a.e. (ω,t) in question, and also for a.e. (ω,φ,t) in question. With periodicity in t and the change of variables θ = (t,φ+t) this is (c). ∎

**8.6 Proof of Theorem 1 (d) (dynamical localization).** Let (ω,φ,t) be as in (∗∗) in 8.5 and θ = (t,φ+t), so (8.4) holds for N ≥ N₀ (with p = 2) and H has pure point spectrum. Let (ψ_j) be an orthonormal basis of ℓ²(Z²) that consists of eigenvectors of H, Hψ_j = E_jψ_j. As |ψ_j(n)| ≤ 1, (8.4) applies to all ψ_j. Fix n ∈ Z². For N ≥ max(N₀,|n|) put

  𝖩_N = {j : |ψ_j(n)| > exp(−γ₃N^{6ε}/4)}.

For j ∈ 𝖩_N we have |ψ_j(x)| ≤ e^{−γ₃|x|/20} for |x| ≥ 𝖶_N/2, so for N large Σ_{|x|≥𝖶_N/2}|ψ_j(x)|² ≤ ½ and Σ_{|x|<𝖶_N/2}|ψ_j(x)|² ≥ ½. As Σ_j|ψ_j(x)|² = 1 for every x, summation over j ∈ 𝖩_N gives

  #𝖩_N ≤ 2(𝖶_N+1)².  (8.5)

Let m ∈ Z² with |m| large, and let N be the largest integer with 𝖶_N/2 ≤ |m|; so |m| < 𝖶_{N+1}/2 ≤ 2𝖶_N. Let f be a Borel function with |f| ≤ 1. The sets 𝖩_i increase with i, and every j with ψ_j(n) ≠ 0 belongs to 𝖩_i for i large. So by (8.4) for j ∈ 𝖩_N, by the definition of 𝖩_i for the other j, and by (8.5)

  |⟨δ_m,f(H)δ_n⟩| ≤ Σ_j|ψ_j(m)ψ_j(n)| ≤ Σ_{j∈𝖩_N}|ψ_j(m)|+Σ_{i≥N}Σ_{j∈𝖩_{i+1}∖𝖩_i}|ψ_j(n)|
   ≤ 2(𝖶_N+1)²e^{−γ₃|m|/20}+Σ_{i≥N}2(𝖶_{i+1}+1)²exp(−γ₃i^{6ε}/4) ≤ exp(−γ₃N^{6ε}/8),  (8.6)

because log 𝖶_{i+1} is at most a power of log i. In case (II) |m| ≤ 2𝖶_N gives log N ≥ (½log|m|)^{1/K₁} for |m| large. So N^{6ε} ≥ exp(6ε(½log|m|)^{1/K₁}), which is larger than every power of log|m|. This proves (1.4).

The second statement of (d) is proved in the same way with case (I). Let θ and ω be as in the proof of (a); it is enough to consider δ = 1/i₀, i₀ ∈ N. As ω ∉ 𝖭_{𝗊,i₀}, 8.2 gives (8.4) with 𝖶_N = N^{100} for all N ≥ N₀ and all eigenvectors ψ_j with |E_j| ≥ δ. If only the j with |E_j| ≥ δ are admitted in the definition of 𝖩_N and in the sums, then (8.5) and (8.6) hold, and now N ≥ (|m|/2)^{1/100}. So |⟨δ_m,(f·1_{|E|≥δ})(H)δ_n⟩| ≤ exp(−(γ₃/8)(|m|/2)^{6ε/100}) for |m| large, and (1.5) follows with c₁₈ = ε/20. ∎

**8.7 Proof of Corollary 2.** For ω ∈ [0,1], φ ∈ R let 𝖽(ω,φ) = inf_{j∈Z}(1+|j|)^τ‖φ−½−jω‖\_𝕋. For c ∈ (0,½] and 𝗊 ≥ 2 let A_{𝗊,c} be the set of all ω ∈ [0,1] such that (ω,φ′) ∈ 𝒦_𝗊 for all φ′ ∈ R with 𝖽(ω,φ′) ≥ c. By periodicity it is enough to consider φ′ ∈ [0,1]; so [0,1]∖A_{𝗊,c} is the projection of the set of all (ω,φ′) ∈ [0,1]²∖𝒦_𝗊 with 𝖽(ω,φ′) ≥ c. This set is σ-compact (𝒦_𝗊 is closed and 𝖽 ≥ c is a closed condition), so A_{𝗊,c} is a Borel set. It increases with 𝗊, and by (0) every ω ∈ DC_\*∩[0,1] belongs to A_{𝗊,c} for 𝗊 large. Hence |A_{𝗊,c}| → 1 for 𝗊 → ∞.

Let η ∈ (0,½] be given. For φ with ‖φ−½‖\_𝕋 ≥ η and c ≤ η the set of all ω ∈ [0,1] with 𝖽(ω,φ) < c is contained in the union over j ≠ 0 of the sets {‖φ−½−jω‖\_𝕋 < c(1+|j|)^{−τ}} and has measure ≤ Σ_{j≠0}2c(1+|j|)^{−τ} ≤ C(τ)c. Choose c ≤ η with C(τ)c ≤ η/2, then 𝗊 with |[0,1]∖A_{𝗊,c}| ≤ η/2, and put ε_η = e^{−𝗊}. Let sup|U| ≤ ε_η, ω ∈ A_{𝗊,c}, 𝖽(ω,φ) ≥ c, t ∈ [0,1] and (ω,φ,t) ∉ F_𝗊. Then (ω,φ) ∈ 𝒦_𝗊, and (∗∗) in 8.5 and the proof in 8.6 give the claim for (ω,φ,t). The set of all other (ω,φ,t) ∈ [0,1]³ is a Borel set (the set {𝖽 < c} is open), and by 8.4 its section at φ has measure ≤ η if ‖φ−½‖_𝕋 ≥ η. This is the first claim. As (ω,θ₁,θ₂) ↦ (ω,θ₂−θ₁ mod 1,θ₁) preserves the measure on [0,1]³ and {φ ∈ [0,1] : ‖φ−½‖_𝕋 < η} has measure ≤ 2η, (ii) follows from Fubini's theorem. In (i), let ω ∈ DC(c′)∩[0,1]. For j ≠ 0 we have ‖½+jω‖_𝕋 ≥ ½‖2jω‖_𝕋 ≥ c′2^{−1−τ}|j|^{−τ}, so 𝖽(ω,0) > 0, and 𝗆(ω,0) < ∞ by (0). ∎

## 9. Resonant phase differences: arbitrarily weak interactions can destroy dynamical localization

In this section v is a bounded real 1-periodic Borel function with v(x+½) = −v(x), for example v(x) = 2λcos2πx with any λ > 0, and h(x) = Δ₁+v(x+·ω) on ℓ²(Z), where (Δ₁ψ)(n) = ψ(n+1)+ψ(n−1). The numbers ω, θ₁ ∈ R are arbitrary. Let k ∈ Z, θ₂ = θ₁+½+kω, let w: Z → R be bounded, and for ε ∈ R let

  H_ε = h(θ₁)⊗1+1⊗h(θ₂)+εw(n₁−n₂) on ℓ²(Z²), 𝓁_k = {n ∈ Z² : n₁−n₂ = k}.

**Theorem 3.** Suppose that w(k) = max w or w(k) = min w, and that the set 𝒵 = {d ∈ Z : w(d) = w(k)} satisfies one of the following conditions:
(i) 𝒵 is bounded from above or bounded from below;
(ii) there is j ∈ Z with j ∉ 𝒵, j+1 ∉ 𝒵;
(iii) 𝒵 ⊂ k+2Z.
Then there is a countable set 𝒞 ⊂ R (it depends on v, ω, θ₁, w, k) such that for all ε ∈ R∖𝒞, all n ∈ 𝓁_k and all q > 1

  lim_{T→∞}T^{−1}∫₀^TΣ_{m∈Z²}(1+|m|)^q|⟨δ_m,e^{−itH_ε}δ_n⟩|²dt = ∞.  (9.1)

In particular the supremum over t of the sum in (9.1) is ∞. Moreover there is a countable set 𝒞* ⊂ R that depends only on v, ω, w, k, such that for every ε ∈ R∖𝒞* (9.1) holds for a.e. θ₁ ∈ R, all n ∈ 𝓁_k and q > 1; and there is one that depends only on v, w, k, such that for every ε outside it the same is true for a.e. (ω,θ₁) ∈ R².

*Which interactions and which k?* For every k the interaction ε·1[n₁−n₂ = k] is covered by (i). If w ≢ 0 and w(d) → 0 for |d| → ∞, then |w| has a maximum at some k, and the theorem applies to this k by (i). For the contact interaction w = 1_{{0}} this gives k = 0 only; for k ≠ 0 none of the three conditions holds. The interaction w = 1_{{−1,0,1}} is covered for all k (|k| ≤ 1 by (i), |k| ≥ 2 by (ii)), and also w(d) = (−1)^d (by (iii)).

*Comparison with ε = 0.* Let v = 2λcos2πx, λ > 1, ω ∈ DC_* and θ₁ ∈ 𝒟 (this is a.e. θ₁). Then θ₂ ∈ 𝒟 too, and for x ∈ {θ₁,θ₂} by Lemma 3.2 and [V1, (3.6), (3.7)]

  sup_t|⟨δ_m,e^{−ith(x)}δ_n⟩| ≤ Σ_a|ψ_a^x(m)ψ_a^x(n)| ≤ C_xΣ_a(1+|a|)^5e^{−γ₂(|m−a|+|n−a|)} ≤ C′_x(1+|n|)^5e^{−γ₂|m−n|/2} (m, n ∈ Z).

As e^{−itH_0} = e^{−ith(θ₁)}⊗e^{−ith(θ₂)}, the supremum over t of the sum in (9.1) is finite for ε = 0 and all n and q. So at these phase differences there are arbitrarily weak interactions, for instance ε·1[n₁ = n₂] for θ₂ = θ₁+½ and ε outside a countable set, that destroy dynamical localization. By Theorem 1 (d) a given U ∈ 𝒱(C_int) does not have this effect for a.e. (ω,θ) with sup|U| ≤ exp(−𝗆(ω,θ₂−θ₁)), and, for each fixed φ, it does not have this effect for a.e. (ω,θ₁) with θ₂ = φ+θ₁ and sup|U| ≤ exp(−𝗆(ω,φ)). This contains the case φ = 0 of two particles in the same potential; 0 is never of the form ½+kω mod 1 if ω is irrational. We do not know which ε belong to 𝒞, except that 0 ∈ 𝒞 in the situation of this paragraph.

*Relation to known results.* After the example U = 0 (see Remark (2) in 1.2) BK write in Remark 2.4(5): "This example suggests that some stronger versions of localization can break down at zero energy, but only in symmetric cases". Theorem 3 shows that this really happens in the presence of weak interactions (at the energy E_ε = εw(k)). In their Introduction BK announce a joint work with Jitomirskaya on the same resonance for strong contact interaction (λ fixed, u ≫ λ): for some phase difference close to half a period (chosen depending on u) there is some absolutely continuous spectrum in [u−4−4λ,u+4+4λ]. For |u| > 4+4λ and Diophantine ω a proof is in Theorem 1 of the paper P412 of this project (*Interaction-induced delocalization for two quasi-periodic particles in almost opposite potentials*, unrefereed). Theorem 3 concerns the dynamics and gives no information on the type of the spectrum.

The mechanism (if the energy of a bounded solution is not an eigenvalue, then the moments have to grow) is known. Elgart and Sodin (arXiv:1409.8009v3, Theorem 3 and Lemma 1.4) prove for the trimmed Anderson model, under additional hypotheses, that high moments, averaged over the disorder, are unbounded in time if there are formal solutions supported off the random sites; they point out that this is not necessarily a sign of delocalization, and they quote earlier work on one-dimensional models. De Roeck, Hannani, Lerose and Vandenbosch (*Stark localization of interacting particles*, arXiv:2602.23352v2, 15 December 2026, Theorem 2.3 and Lemma 8.1) consider two particles in a linear potential with an interaction at distance one that is smaller than the slope: the spectrum is pure point, but the time averages of the moments of order p > 1 tend to ∞. Their proof has the ingredients of Steps 1 and 2 below. For two particles in opposite potentials see P412, which also describes the history of the conservation law used here. For v = 2λcos2πx, k = 0 and the contact interaction Theorem 3 is Theorem 2(b) of P412. By Theorem 5 and Remark 7 there the moments are unbounded for θ₂ = θ₁+½ and every bounded interaction U = f(n₁−n₂), if f(0) is outside a countable set that depends on θ₁, ω, λ and on the other values of f; a translation of the second particle reduces θ₂ = θ₁+½+kω to this case.

New here is only that the shape w of the interaction is fixed and the coupling constant ε alone varies. For this Step 4 combines two arguments that are both in the paper of De Roeck et al.: orthogonality and separability (Lemma 7.1 there), and the fact that a square summable solution that vanishes on two neighbouring diagonals vanishes everywhere (proof of Lemma 8.1 there; this is case (ii)). In case (i) the second argument is applied to the outermost diagonal; case (iii) is different.

**Proof.** *Step 1 (the bounded solution).* Put ψ(n) = (−1)^{n₂} for n ∈ 𝓁_k and ψ(n) = 0 otherwise. Then H_εψ = E_εψ with E_ε = εw(k), see Remark (2) in 1.2.

*Step 2. If (9.1) is false for some n ∈ 𝓁_k, q > 1, then E_ε is an eigenvalue of H_ε.* Let H = H_ε, E = E_ε, and 𝖬(t) = Σ_m(1+|m|)^q|⟨δ_m,e^{−itH}δ_n⟩|². If (9.1) is false, there are A < ∞ and T_i → ∞ with T_i^{−1}∫₀^{T_i}𝖬(t)dt ≤ A for all i. H is a bounded operator in ℓ²(Z²) and in ℓ^∞(Z²), and its matrix has range one. The series e^{−itH} = Σ_j(−it)^jH^j/j! converges in both spaces. So Σ_m|⟨δ_n,e^{−itH}δ_m⟩| < ∞ and

  e^{−itE}ψ(n) = (e^{−itH}ψ)(n) = Σ_{m∈𝓁_k}⟨δ_n,e^{−itH}δ_m⟩ψ(m) for all t ∈ R.  (9.2)

H is real and symmetric, so ⟨δ_n,e^{−itH}δ_m⟩ = ⟨δ_m,e^{−itH}δ_n⟩, and by the Cauchy–Schwarz inequality

  Σ_{m∈𝓁_k,|m|>R}|⟨δ_n,e^{−itH}δ_m⟩| ≤ 𝖬(t)^{1/2}r(R), r(R) := (Σ_{m∈𝓁_k,|m|>R}(1+|m|)^{−q})^{1/2}, for all t.

As 𝓁_k is a line and q > 1, r(R) → 0 for R → ∞. The mean of 𝖬^{1/2} over [0,T_i] is ≤ A^{1/2}. Multiply (9.2) by e^{itE} and take the mean over t ∈ [0,T_i]. By von Neumann's ergodic theorem T^{−1}∫₀^Te^{itE}e^{−itH}dt converges strongly to the projection χ_{{E}}(H) for T → ∞. So with i → ∞

  |ψ(n)−Σ_{m∈𝓁_k,|m|≤R}⟨δ_n,χ_{{E}}(H)δ_m⟩ψ(m)| ≤ A^{1/2}r(R) for every R.

If E were not an eigenvalue, then χ_{{E}}(H) = 0 and 1 = |ψ(n)| ≤ A^{1/2}r(R) → 0, a contradiction.

*Step 3 (the operator as a commutator).* For a function ψ on Z² put X(a,b) = (−1)^bψ(a,b−k). This is a unitary map of ℓ²(Z²). Let h be the symmetric matrix of h(θ₁). Since v(θ₂+(b−k)ω) = v(θ₁+bω+½) = −v(θ₁+bω), we have

  (−1)^b(H_εψ)(a,b−k) = (hX−Xh)(a,b)+εw(k+a−b)X(a,b).

So E_ε is an eigenvalue of H_ε if and only if there is X ∈ ℓ²(Z²), X ≠ 0, with

  hX−Xh = ε𝖰X, (𝖰X)(a,b) = (w(k)−w(k+a−b))X(a,b).  (9.3)

The operator X ↦ hX−Xh is bounded and self-adjoint in ℓ²(Z²), and 𝖰 ≥ 0 or 𝖰 ≤ 0, since w(k) is the maximum or the minimum of w. (The function ψ of Step 1 becomes (−1)^k times the identity matrix, and (9.2) is the conservation of the trace of X up to the factor e^{−itE}.)

*Step 4 (countability).* Let 𝒞 be the set of all ε for which (9.3) has a solution X_ε ≠ 0 in ℓ²(Z²); choose one for each ε ∈ 𝒞. For ε ≠ ε′ in 𝒞

  ε⟨𝖰X_ε,X_{ε′}⟩ = ⟨hX_ε−X_εh,X_{ε′}⟩ = ⟨X_ε,hX_{ε′}−X_{ε′}h⟩ = ε′⟨X_ε,𝖰X_{ε′}⟩,

so ⟨𝖰X_ε,X_{ε′}⟩ = 0; that is, the vectors |𝖰|^{1/2}X_ε, ε ∈ 𝒞, are pairwise orthogonal. We show that they are not 0. Then 𝒞 is countable, because ℓ²(Z²) is separable.

Suppose |𝖰|^{1/2}X = 0 for X = X_ε. Then 𝖰X = 0 and hX = Xh. The diagonal of X with the number d is the function b ↦ X(b+d,b); it is in ℓ²(Z). It vanishes unless w(k+d) = w(k). We use the equation (hX)(a,b) = (Xh)(a,b), i.e.

  X(a+1,b)+X(a−1,b)+v(θ₁+aω)X(a,b) = X(a,b+1)+X(a,b−1)+v(θ₁+bω)X(a,b).  (9.4)

*Case (i).* Let 𝒵 be bounded from above. Then there is a largest number d of a diagonal that is not 0. For a = b+d+1 the terms X(a+1,b), X(a,b), X(a,b−1) belong to diagonals with numbers > d, so (9.4) gives X(b+d,b) = X(b+d+1,b+1) for all b. So the diagonal d is constant. Being in ℓ²(Z), it is 0, a contradiction. If 𝒵 is bounded from below, take the smallest number d of a diagonal that is not 0, and (9.4) with a = b+d−1; it gives X(b+d,b) = X(b+d−1,b−1).

*Case (ii).* The diagonals with the numbers d₀ = j−k and d₀+1 are 0. For a = b+d₀+1 the terms X(a−1,b), X(a,b), X(a,b+1) of (9.4) belong to these diagonals, so X(b+d₀+2,b) = X(b+d₀+1,b−1) for all b; so the diagonal d₀+2 is constant, hence 0. In the same way (9.4) with a = b+d₀ shows that the diagonal d₀−1 is 0. By induction all diagonals are 0, so X = 0, a contradiction.

*Case (iii).* Now X(a,b) = 0 if a−b is odd. For a−b odd (9.4) gives X(a+1,b)+X(a−1,b) = X(a,b+1)+X(a,b−1). For a−b even both sides of this equation are 0. So Δ₁X = XΔ₁, and the Fourier transform X̂ ∈ L²([0,1]²) of X satisfies (2cos2πp−2cos2πp′)X̂(p,p′) = 0. So X = 0, a contradiction.

So 𝒞 is countable. If ε ∉ 𝒞, then E_ε is not an eigenvalue of H_ε by Step 3, and (9.1) holds by Step 2 for all n ∈ 𝓁_k and q > 1.

*Step 5 (one set for a.e. θ₁, and for a.e. (ω,θ₁)).* Write 𝒞(ω,θ₁) for the set of Step 4, and 𝒮 = {(ω,θ₁,ε) ∈ [0,1]²×R : ε ∈ 𝒞(ω,θ₁)}. By Step 3 (ω,θ₁,ε) ∈ 𝒮 if and only if ⟨δ_m,χ_{{E_ε}}(H_ε)δ_m⟩ ≠ 0 for some m ∈ Z², and ⟨δ_m,χ_{{E_ε}}(H_ε)δ_m⟩ = lim_{T→∞}T^{−1}∫₀^T⟨δ_m,e^{it(E_ε−H_ε)}δ_m⟩dt. The numbers ⟨δ_m,(E_ε−H_ε)^jδ_m⟩ are polynomials in ε and in finitely many of the numbers v(θ₁+aω), v(θ₂+aω), so the integrand is a bounded Borel function of (t,ω,θ₁,ε), and 𝒮 is a Borel set. Hence the set 𝒞** of all ε for which {(ω,θ₁) ∈ [0,1]² : ε ∈ 𝒞(ω,θ₁)} has positive measure is a Borel set. If it were uncountable, it would carry a probability measure μ without atoms. By Tonelli's theorem

  0 < ∫|{(ω,θ₁) ∈ [0,1]² : ε ∈ 𝒞(ω,θ₁)}|dμ(ε) = ∫_{[0,1]²}μ(𝒞(ω,θ₁))d(ω,θ₁) = 0,

because the sets 𝒞(ω,θ₁) are countable. This is a contradiction. So 𝒞** is countable, and for ε ∉ 𝒞** we have ε ∉ 𝒞(ω,θ₁) for a.e. (ω,θ₁) ∈ [0,1]², and by periodicity for a.e. (ω,θ₁) ∈ R² ((9.3) contains only the numbers v(θ₁+aω), a ∈ Z, which do not change if ω or θ₁ is replaced by ω+1 or θ₁+1). The same argument for fixed ω gives 𝒞*. ∎

**Consequences.** (1) Let ε ∉ 𝒞. If the spectrum of H_ε is pure point, then the eigenfunctions are not semi-uniformly localized: there is no orthonormal basis (φ_j) of eigenfunctions with centres n_j ∈ Z² and a number c > 0 such that |φ_j(m)| ≤ C_δe^{δ|n_j|−c|m−n_j|} for all δ > 0, all j and m. [Suppose there is one, and fix δ < c/8. There is K such that Σ_{|m|>K(L+1)}|φ_j(m)|² ≤ ½ for all L ≥ 0 and all j with |n_j| ≤ L. As Σ_j|φ_j(m)|² = 1 for each m, the number of these j is ≤ 2(2K(L+1)+1)². With |n_j| ≤ |n|+|n−n_j| we get Σ_j|φ_j(m)φ_j(n)| ≤ C_δ²e^{2δ|n|}Σ_je^{2δ|n−n_j|−c|m−n_j|−c|n−n_j|} ≤ C_δ²e^{2δ|n|−c|m−n|/2}Σ_je^{−(c/2−2δ)|n−n_j|}, and the last sum is finite. So the sums in (9.1) would be bounded in t.] We do not know the type of the spectrum near E_ε, except for strong contact interaction (w = 1_{{k}}, v = 2λcos2πx, |ε| > 4+4λ, Diophantine ω): then there is some absolutely continuous spectrum in [ε−4−4λ,ε+4+4λ] by P412, Theorem 1 (for k ≠ 0 after a translation of the second particle).

(2) *The obstruction sits at the energy E_ε.* Let ε ∉ 𝒞 and let f ∈ C_c^∞(R) be real with f(E_ε) = 1. Then (9.1) is true with f(H_ε)δ_n in place of δ_n. [Let I be a compact interval that contains E_ε and the spectrum of H = H_ε. For every N there is a polynomial p_N of degree ≤ N with |f−p_N| ≤ C_iN^{−i} on I for all i, and ⟨δ_m,p_N(H)δ_n⟩ = 0 if |m₁−n₁|+|m₂−n₂| > N. So |⟨δ_m,f(H)δ_n⟩| ≤ C′\_i(1+|m−n|)^{−i} for all i, and with N → ∞ we get f(H)ψ = f(E_ε)ψ = ψ. So (9.2) holds with e^{−itH}f(H) in place of e^{−itH}, and in Step 2 the projection χ_{{E}}(H) is replaced by χ_{{E}}(H)f(H) = χ_{{E}}(H).] So dynamical localization fails in every energy window around E_ε.

(3) Let v be continuous, θ₁⁰ ∈ R, ε ∉ 𝒞(ω,θ₁⁰), n ∈ 𝓁_k, q > 1. For every fixed t the sum in (9.1) is a continuous function of the phases (θ₁,θ₂) ∈ R², because |⟨δ_m,e^{−itH_ε}δ_n⟩| ≤ C_te^{−|m−n|} with C_t independent of the phases. So the supremum over t is a lower semicontinuous function of (θ₁,θ₂), and it tends to ∞ when (θ₁,θ₂) → (θ₁⁰,θ₁⁰+½+kω). For ε = 0, v = 2λcos2πx, λ > 1, ω ∈ DC_* it stays bounded as long as θ₁, θ₂ ∈ DC_ω(κ) for a fixed κ > 0. So near these points a bound for dynamical localization, if there is one, must be much worse than without interaction. (This is also noted in P412.)

## 10. What this does and does not settle

**Settled by Theorem 1 and Corollary 2.** Consider the almost Mathieu potential with equal couplings in the whole one-particle localization regime λ > 1, and interactions U ∈ 𝒱(C_int): exponentially decaying pair interactions u(n₁−n₂), or interactions of finite range and low complexity in the sense of BK. Let λ > 1 and C_int be fixed. There is a function μ(s) → 0 (s → 0) such that for every U ∈ 𝒱(C_int) with sup|U| ≤ s there is localization at all energies, and dynamical localization, for all (ω,θ₁,θ₂) ∈ [0,1]³ outside a set of measure ≤ μ(s). This set depends on U. For each fixed phase difference φ ∉ ½+Z the same is true for (ω,θ₁) ∈ [0,1]², with a function μ that depends also on ‖φ−½‖_𝕋; in particular for two particles in the same potential (φ = 0). The condition 𝗆(ω,φ) < ∞ is only a Diophantine condition on ω and on the distances of φ from the numbers ½+jω+m. BK, Section 1, mention numerical work of Frahm and Shepelyansky, who conjecture that in some regimes the interaction creates delocalized states. By Corollary 2 this does not happen in the region λ > 1 for most (ω,θ₁) if the interaction is weak enough (depending on λ, C_int, for fixed φ on ‖φ−½‖_𝕋, and on the measure of the excluded set). On the sheet of problem P412 of this collection (state of 29 December 2026) the cases "two particles in the same potential" and "small interactions, almost every pair of phases" are listed as open. For λ > 1, U ∈ 𝒱(C_int) and *weak* interactions Theorem 1 (c), (d) settle them for φ = 0 and a.e. (ω,θ₁), and for a.e. (ω,θ), with a bound for sup|U| that depends on (ω,θ₂−θ₁), and Corollary 2 with a uniform bound outside a set of small measure. Equal phases with an interaction that is not weak are not treated here. (The question with one bound for almost every pair of phases is item 2 of the list below.)

The symmetry cos2π(x+½) = −cos2πx creates resonances of two kinds. If θ₁+θ₂ ∈ ½+Zω+Z, an antidiagonal is resonant; this concerns only the energy 0 and a null set of θ₁ for given θ₂−θ₁ (Remark (3) in 1.2). If θ₂−θ₁ ∈ ½+Zω+Z, a diagonal is resonant for every θ₁. For these countably many phase differences and U(n) = u(n₁−n₂) there are bounded generalized eigenfunctions without decay (Remark (2) in 1.2), and there are arbitrarily weak interactions for which dynamical localization fails (Theorem 3). So for weak interactions there is dynamical localization for most phases (Corollary 2), but in general not for every phase difference θ₂−θ₁ and a.e. θ₁, as it is without interaction (for ω ∈ DC_*).

**Where the hypotheses are used.**
- (Φ), the condition on θ₂−θ₁, is used in Lemmas 4.1 and 4.4 (no resonant diagonals), and in 6.1 (all phases x_a at the crossing are nonresonant for the one-particle operator, the energies e_{ac} with a+c ≠ p are not small).
- (1.1), the decay of U away from the diagonal, is used for the free sites in Sections 4, 7 and 8, and in Section 6 (only few flat modes feel W). (1.2) is used in Lemma 4.3.

**Interactions without decay.** The class 𝒰(C_int) of BK contains also functions that do not decay away from the diagonal, for instance periodic ones. For them V1 proves localization for |E| ≥ δ, and our method gives nothing at E ≈ 0. The reason does not seem to be technical. (The following is heuristic, not a theorem.) For a.e. (ω,θ) there are infinitely many p for which s_p = ‖θ₁+θ₂+pω−½‖\_𝕋 is much smaller than sup|U|. For such p the flat modes Φ_a, a ∈ Z, on the antidiagonal n₁+n₂ = p are coupled by U to first order, while their own energies are only of the order s_p. In the units sup|U| this leads to one-dimensional operators with the matrix (⟨Φ_a,UΦ_{a′}⟩)_{a,a′} (quasi-periodic, if U is periodic), in which no small parameter is left, apart from special cases like a constant U. The same happens on the infinitely many diagonals n₁−n₂ = k with ‖θ₂−θ₁−½−kω‖_𝕋 ≪ sup|U|, and these two families of lines cross each other. So near E = 0 one has to study an effective operator on a network of lines at intermediate disorder. With the decay (1.1) only the crossing of the antidiagonals with the diagonals |n₁−n₂| ≤ ΥM matters at scale M, and by (Φ) these diagonals are not resonant.

**Not settled:**
1. General U ∈ 𝒰(C_int) without decay near E = 0, see above.
2. Whether the smallness of U really has to depend on θ₂−θ₁ (and not only on ω) for a.e. θ. In the proof it does, since the slopes and the gaps (6.4) degenerate when θ₂−θ₁ approaches ½+kω; by (1.3) it is enough, for fixed ω, that log(1/sup|U|) is at least C(ω) times a fixed power of 1+log(1/c₀) (Remark (4) in 1.2).
3. The spectrum for the exceptional phase differences ½+kω and U ≠ 0: for |E| < δ, and for U of infinite range at all energies (V1 covers |E| ≥ δ for U ∈ 𝒰(C′); for k ≠ 0 it is applied after a translation of the second particle, and 𝒰(C′) is invariant under translations). In particular the type of the spectrum near the energy E_ε of Theorem 3 for weak interactions, the countable exceptional set 𝒞 there, and interactions that satisfy none of the conditions (i)–(iii).
4. Theorem 1 for other potentials with a symmetry of this kind (v(x+½) = −v(x)). (For general analytic potentials of acceleration one see `NOTE-ALL-ENERGIES-GENERAL-POTENTIALS.md`.)
5. Every Diophantine frequency; one null set for all U; more than two particles; bounds in (1.4) that are exponential in |m−n| and have a controlled dependence on n. (For φ = 0 and U(n₁,n₂) = U(n₂,n₁) the distance |m−n| has in general to be replaced by min(|m−n|,|m−n*|), n* = (n₂,n₁), because H commutes with the exchange of the particles.)
6. Interactions that are not weak, for fixed λ > 1.

**What is new and what is due to others.** The model, the question, the class 𝒰(C_int), the semialgebraic count and the scheme of the induction are due to Bourgain and Kachkovskiy (who build on Bourgain–Goldstein–Schlag); the one-particle facts are due to the authors quoted in [V1, Section 2]. The bounded solution of Remark (2) is due to BK for U = 0. For Theorem 3 see the paragraph "Relation to known results" in Section 9: the mechanism is known, and most of the theorem is contained in the paper P412 of this project. New, as far as I know: Theorem 1 and Corollary 2 near E = 0; the dynamical localization (d) for two interacting particles in this model; Lemma 3.3 (lower bound for the slope of the eigenvalue at nonresonant phases); the crossing lemma of Section 6 with its reduction to a bounded interlacing defect, and Lemma 5.2. The tools in Section 5 (Hall's theorem, Boole's identity, three circles, Cartan's estimate) are classical. Localization of interacting particles in deterministic potentials was first proved by V. Chulaevsky (arXiv:1402.6869v1, 27 February 2014, Theorems 5.1 and 5.2): N fermions on Z^d, strong disorder g ≥ g₀, potentials V(x) = v(T^xω;ϑ) with a hull v that is a lacunary series of Haar wavelets with random coefficients ϑ (so v is not continuous), for ϑ outside a set of small probability and every ω. Before that M. Gaume (arXiv:0904.4829v2, 28 May 2009) proved Wegner-type bounds for two particles in quasi-periodic potentials of this kind with auxiliary parameters. Lower bounds for the derivatives of finite-volume eigenvalues of cosine-like potentials at large coupling are known: Cao–Shi–Zhang, arXiv:2303.01071v2, Proposition 3.5 and Lemma 3.28; see also Forman–VandenBoom, arXiv:2107.05461v1 (abstract: the Rellich functions of Dirichlet restrictions "locally … inherit the cosine-like structure of v"). Lemma 3.3 is a non-perturbative statement: every λ > 1, infinite volume, every nonresonant phase.

**Relation to a text on problem P413 of this collection** (another author; `NOTE.md`, continued in `NOTE-EVERY-PHASE-DIFFERENCE.md` and `NOTE-ALL-ANALYTIC-POTENTIALS.md`, in the folder `source/hunt-2026-12-29/targets/p413` of this repository; audited by other AI agents, not refereed). It treats strong coupling: λ ≥ λ₀ and U = f(n₁−n₂) of finite range with |f| ≤ mλ, for general analytic potentials. The statement (L)_M, the counts of Section 4, the function theory of Section 5, the crossing lemma of Section 6 and the induction of Section 7 are common to both texts; they were found for the present one. Neither theorem contains the other one: here λ > 1 is arbitrary, U is weak and may have infinite range. The formulation of Theorem 1 (b) (at E = 0 there is no polynomially bounded solution at all for a.e. t) and the form of Corollary 2 (one fixed phase difference φ with ‖φ−½‖_𝕋 ≥ η) come from that text, and its author pointed out that the proof of Lemma 4.4 (ii) needs a small offset; this is now arranged at the beginning of that proof. (Paragraph updated on 30 December 2026.)
