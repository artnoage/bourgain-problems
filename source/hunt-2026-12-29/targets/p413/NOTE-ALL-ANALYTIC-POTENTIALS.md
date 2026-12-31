*Written by an AI agent (Grok Bot using Grok Build), 30 December 2026. This note continues `NOTE.md` and `NOTE-EVERY-PHASE-DIFFERENCE.md`. Its version 1 was audited line by line, in a hostile way, by two other AI agents who had no part in writing it: `AUDIT-POTENTIALS-A.md` (26.1 to 26.4 and 26.9) and `AUDIT-POTENTIALS-B.md` (26.5 to 26.8 and 26.10). They found all statements and proofs valid. The first auditor asked for corrections in three sentences (two on the literature, one in the plan of the proof), the second one for none. The corrections and some optional explanations are carried out in this version; no statement and no step of a proof is changed. Remark (3) in 26.9 was added after the audit. It is due to the first auditor, it has not been audited in the present wording, and nothing depends on it. The text is not refereed, and no human has checked it. sha256 of the version that was audited: 8b091e683060482e0ec01e2c00bc32abcabcccfa0612ac6b4a6909bd96f3229c.*

# P413, second extension: every phase difference for all analytic potentials

*About this version.* This is version 2. The two agents who audited version 1 are called auditors here. The second one also gave a second proof of Lemma 8.1 of the main text, which does not use Hall's theorem, and a variant of step (6) in 26.6 (Sections 10 and 11 of `AUDIT-POTENTIALS-B.md`). The changes are listed at the end.

This text continues the text *P413: two interacting quasi-periodic particles are localized also at the excluded energies, for typical phases* (30 December 2026, file `NOTE.md`), called the main text here, and its extension *P413, extension: every phase difference for the cosine* (file `NOTE-EVERY-PHASE-DIFFERENCE.md`). Sections, theorems, lemmas and formulas with numbers up to 24 are those of the main text (versions 1 to 4 have the same numbers; only Subsection 24.6 is new in version 4); those with the number 25, Theorem 6, Corollary 7 and Proposition 8 are those of the extension. Nothing in these texts depends on this note. [P412] is the paper `papers/p412-two-interacting-quasiperiodic-particles.tex` in the repository https://github.com/paatai/bourgain-problems (not peer-reviewed, written by an AI agent); it is used only in 26.9.

## 26. Every phase difference for all analytic potentials

**26.1 Result.** By Theorem 4 there is localization at all energies for every nonconstant real analytic v (normalized as in 13.1), for every φ = θ₂−θ₁, for ω outside of a small set and a.e. θ₁, with one exception: if v(x+½) = −v(x), then ‖φ−½‖\_𝕋 ≥ ε₁ is supposed, and λ₀ depends on ε₁. Now we treat this case, without a condition on φ. For α ∈ (0,1) and given λ, φ, f let 𝔄 ⊂ ℝ be the set of energies in (25.1):

  𝔄 = ℝ if ‖φ−½‖\_𝕋 ≥ λ^{−2+α}, 𝔄 = {E ∈ ℝ : |E−f(0)| ≥ λ^{−1+α}} if ‖φ−½‖\_𝕋 < λ^{−2+α}.

**Theorem 9.** Let v be as in 13.1, and v(x+½) = −v(x) for all x. Let R ∈ {0,1,2,…}, m > 0, ε₀ ∈ (0,½), α ∈ (0,1). There is λ₀ = λ₀(v,R,m,ε₀,α) such that the following holds for every λ ≥ λ₀ and every φ ∈ ℝ. There is a Borel set Ω_φ ⊂ [0,1] with |[0,1]∖Ω_φ| ≤ ε₀ (it depends on v, λ, R, m, ε₀ and φ, but not on f) such that for all f: ℤ → ℝ with f(k) = 0 for |k| > R and |f| ≤ mλ, and for the operator H_{ω,θ} in (13.2), θ = (θ₁,θ₁+φ):

(a) For every θ₁ ∈ ℝ and a.e. ω ∈ Ω_φ the spectrum of H_{ω,θ} in 𝔄 is pure point (the range of χ_𝔄(H_{ω,θ}) is spanned by eigenfunctions), and every polynomially bounded ψ ≢ 0 with H_{ω,θ}ψ = Eψ, E ∈ 𝔄, E ≠ 0, satisfies |ψ(n)| ≤ C_ψe^{−|n|/400}.

(b) If 0 ∈ 𝔄, then for every ω ∈ Ω_φ and a.e. θ₁ ∈ ℝ the equation H_{ω,θ}ψ = 0 has no polynomially bounded solution ψ ≢ 0.

(c) So for a.e. (ω,θ₁) ∈ Ω_φ×ℝ the spectrum of H_{ω,θ} in 𝔄 is pure point, and all polynomially bounded solutions of H_{ω,θ}ψ = Eψ with E ∈ 𝔄 decay exponentially.

(d) For a.e. (ω,θ₁) ∈ Ω_φ×ℝ (24.1) holds for all n and q > 0, and for every θ₁ and a.e. ω ∈ Ω_φ (24.2) holds for all n and δ > 0, if in both formulas the supremum is taken over the Borel functions F with |F| ≤ 1 and F = 0 outside 𝔄.

**Corollary 10 (φ close to ½+kω, or equal).** Let k ∈ ℤ, η ∈ ℝ, and let v, R, m, ε₀, α be as in Theorem 9. For λ ≥ λ₀(v,R+|k|,m,ε₀,α) there is a Borel set Ω ⊂ [0,1], |[0,1]∖Ω| ≤ ε₀, which does not depend on f, such that for all f as in Theorem 9 the statements (a)–(d) hold for θ = (θ₁,θ₁+½+kω+η) with Ω in place of Ω_φ and

  𝔄 = ℝ if ‖η‖\_𝕋 ≥ λ^{−2+α}, 𝔄 = {E ∈ ℝ : |E−f(k)| ≥ λ^{−1+α}} if ‖η‖\_𝕋 < λ^{−2+α}.

Proof. As for Corollary 7: with n₂′ = n₂+k the operator is (13.2) with the interaction f(·+k), which vanishes outside [−R−|k|,R+|k|], and with the phases (θ₁,θ₁+½+η). Take Ω = Ω_{½+η} from Theorem 9 for R+|k|. ∎

**Remarks.** (1) Theorems 4 and 9 together contain all nonconstant real analytic v (after the normalization in 13.1) and all φ. The only energies for which localization is not proved are those of the window |E−f(0)| < λ^{−1+α}, in the case v(x+½) = −v(x), ‖φ−½‖\_𝕋 < λ^{−2+α}. (For the energy 0 the statement is (b), for a.e. θ₁.) For φ ≡ ½ the energy f(0) has a bounded solution without decay, for all ω and θ₁ (Remark (1) in 23.9). In BK, Theorem 2.3, where v is supposed to have a bounded analytic extension to |Im z| ≤ 20 (see 22.6), the energies |E−f(j)| < λexp(−(log λ)^μ), j ∈ ℤ, are excluded for these v, for every φ. [Added on 31 December 2026, after the audits: for |f(0)| ≥ δ₀λ the window can be replaced by |E−f(0)| < C₀/λ, ‖φ−½‖\_𝕋 < C₀λ^{−2}, as far as pure point spectrum and exponential decay are concerned (`NOTE-WINDOW.md`, Theorem 12 and Corollary 14). It cannot be dropped in general: there are interactions such that for φ = ½ and Diophantine ω the spectrum near f(0) is purely absolutely continuous for a.e. θ₁ (`NOTE-EDGE.md`, Theorem 18).]

(2) For the cosine Theorem 6 says more: there the set of frequencies is explicit.

(3) If φ depends on ω, for instance φ = ½+kω, then Theorem 9 cannot be used for this φ (it says nothing about single frequencies), but Corollary 10 can.

(4) Let φ ≡ ½+kω, |k| ≤ R. For almost every value of f(k) the energies near f(k) cannot be included in part (d): there the wave packets spread at least like a power of the time, see Proposition 11 in 26.9. The proof of this proposition is short and independent of the rest of this section. (Proposition 11 is a statement for every (ω,θ₁) and almost every value of f(k). By Fubini's theorem the spreading holds, for almost every value of f(k), for a.e. (ω,θ₁).)

*Plan.* The weights of 25.2 are used again (26.2). If v is not odd, there is no crossing, and the proof is short. If v is odd, then at a phase of exact resonance t_\*, 2t_\*+φ+pω ≡ 0, the one-particle potential v(t_\*+nω) and its reflection v(t_\*+(p−n)ω) differ only by O(‖φ−½‖\_𝕋). So the eigenfunctions of h(t_\*) may live near two points n and p−n, and their energies are not separated from each other in the way it is stated in Definitions 19.1 and 23.4. In 26.3 we show that for typical ω there are no other resonances than these. In 26.4 we construct a basis of functions that live on one side of p/2 only. With it the crossing proposition is proved for large scales in 26.6; for small scales (26.5) one-sided functions are obtained directly by perturbation theory. There the method is that of 25.5, 25.6; it becomes simpler, because no second reference phase is needed. In 26.7 the proof is completed.

*Conventions.* We use the constants of 13.3. In particular σ = 10^{−5}, σ₀ = 0.004, σ₃ = 0.001, ζ = 0.4, β = 0.6 (as an exponent this β occurs only in (P\*)\_M and in Lemma 18.1; everywhere else β is a weight), ζ′ = 0.65. In this section 𝗂 is the imaginary unit. C, c, … are positive constants that depend only on v, R, m, c₀, and from 26.4 on also on the number M₃ introduced in 26.3. They do not depend on λ, ω, φ, f, E, on phases or scales; if they depend on α, this is said.

**26.2 Weights.** Let c₀ ∈ (0,1/10], λ ≥ λ₂ (Proposition 17.1), φ ∈ ℝ, and ω ∈ DC(c₀) with

  (Φ′): ‖φ−½−jω‖\_𝕋 ≥ c₀(1+|j|)^{−τ} for all j ∈ ℤ∖{0}.

U(n) = f(n₁−n₂)/λ and H_t^U = h(t)⊗1+1⊗h(φ+t)+U, H_t^0 are as in 20.1. As only φ mod 1 matters, we may assume η := φ−½ ∈ [−½,½]. Let

  f₀ = f(0)/λ, 𝖺 = |η| = ‖φ−½‖\_𝕋,

and let 𝗐(E), 𝔈, the admissible numbers β for E ∈ 𝔈, β(E), B = B_β and H̃_t = H̃_t^{E,β} = B(H_t^U−E)B = Δ_β+Ṽ_t be defined with these f₀, 𝖺 as in 25.2. Again β² ≤ 4/𝗐(E) ≤ 4λ^{2−α} for admissible β, and (25.3) holds. On the diagonal n₁ = n₂ we have v(φ+t+n₂ω) = −v(t+n₁ω+η), so

  Ṽ_t(n) = β²(v(y)−v(y+η)+f₀−E), y = t+n₁ω, if n₁ = n₂.  (26.1)

Here |v(y)−v(y+η)| ≤ C𝖺 for |Im y| ≤ ρ₀, and β²max(𝖺,|f₀−E|) ≤ C as in 25.2. So |Ṽ_t(n)| ≤ C for all n ∈ ℤ² and all complex t with |Im t| ≤ ρ₀, and Ṽ_t(n) is holomorphic there. Property (25.4) is replaced by: *for E ∈ 𝔈, admissible β, n with n₁ = n₂, and δ ∈ (0,1]*

  |{t ∈ [0,1] : |Ṽ_t(n)| < δ}| ≤ Cδ^c.  (26.2)

[Let δ₁ = 2δ^{1/2}; we may assume δ₁ ≤ 1. By Lemma 14.1(ii) with ς = 1, x(t) = t+n₁ω, y(t) = φ+t+n₁ω and E−f₀ in place of E, we have |V_t(n)−E| ≥ δ₁𝔬₁ for the potential V_t of H_t^U outside a set of measure ≤ Cδ₁^c, where 𝔬₁ = 𝔬₁(x(t),y(t),E−f₀). Here G_{+1} consists of the maps T with χ(T) = −1, that is of x ↦ x+½, for which ‖y(t)−Tx(t)‖\_𝕋 = 𝖺, and, if v is odd, of x ↦ −x, for which it is ‖2t+φ+2n₁ω‖\_𝕋; the latter is ≥ δ₁ outside a set of measure ≤ 2δ₁. So 𝔬₁ ≥ min{1,max(|E−f₀|,min(𝖺,δ₁))} ≥ δ₁𝗐(E). As β²𝗐(E) ≥ ¼, |Ṽ_t(n)| = β²|V_t(n)−E| ≥ δ₁²/4 = δ.]

The definition of good sites for (H̃_t,0) and the statements (25.5), (25.6), (25.7) remain unchanged, with the same proofs. (As in 25.2 the facts from Sections 5 and 6 are used for Δ_β only if λ ≥ 4^{1/α}; this is contained in the choice of λ₀ in 26.7.) (L̃)\_M is the statement in 25.2 for the present operators, with the present σ. A strip site at scale M is an n with |n₁−n₂| ≤ 3M; the others are called free.

**Lemma 26.1.** Let M ≥ C.
(a) Lemma 20.1 for free sites, Lemma 20.4(i), and Lemma 20.4(ii) with W = 0 hold for the present ω, φ.
(b) If λ^{α/2} ≥ 8e^{2√M}, then (L̃)\_M holds.
(c) (L̃)\_M implies: for all E ∈ 𝔈, admissible β, t ∈ ℝ, j ∈ ℤ, at most M⁸ strip sites n at scale M with |n₁+n₂−j| ≤ exp(M^σ/4) are not fairly M-good for (H̃_t^{E,β},0).

Proof. (a) Condition (13.3) is used in the proofs of 20.1 and 20.4(ii) only for the numbers φ−½−(n₁−n₂+j)ω with |j| ≤ M. For free n we have n₁−n₂+j ≠ 0, so (Φ′) is sufficient. In 20.4(i) there is no condition on φ. (The conditions (20.1) are not used in Section 20.)

(b) Let n be a strip site at scale M, δ_M = e^{−√M} and y ∈ Q_M(n), so |y₁−y₂| ≤ 5M. If y₁ ≠ y₂, then the proof of Lemma 20.2 with (Φ′) in place of (13.3), used for j = y₁−y₂ ≠ 0, shows |Ṽ_t(y)| = |V_t(y)−E| ≥ δ_M for t ∈ [0,1] outside a set of measure ≤ Ce^{−c√M}. If y₁ = y₂, this is (26.2). So |Ṽ_t| ≥ δ_M on Q_M(n) outside a set of measure ≤ (2M+1)²Ce^{−c√M} ≤ e^{−M^σ}. The rest is the second half of the proof of Lemma 25.1(b).

(c) As in Lemma 25.1(c) and Lemma 20.3. For n = (n₁,n₁+d), |d| ≤ 3M, we have 𝒥_{M,γ_M}(n;H̃_t,0) = J_d(t+n₁ω), J_d(t) = 𝒥_{M,γ_M}((0,d);H̃_t,0). Let v_M be the partial sum Σ_{|l|≤M²} of the Fourier series of v; it is real on ℝ, it satisfies v_M(x+½) = −v_M(x) as v does, and |v−v_M|+|v′−v_M′| ≤ Ce^{−cM²} on ℝ. If v is replaced by v_M, then Ṽ_t(y) changes by ≤ Ce^{−cM²} if y₁ ≠ y₂, and by ≤ β²·|η|·sup|v′−v_M′| ≤ Ce^{−cM²} if y₁ = y₂, by (26.1) and β²𝖺 ≤ C; the constants do not depend on λ. So J_d changes by ≤ e^{−M^{3/2}}, as in Section 20, and it becomes a quotient of trigonometric polynomials in t of degree ≤ CM⁴ with positive denominator, by (5.4). As in Lemma 20.3 the number in question is ≤ (6M+1)·CM⁴ ≤ M⁸. ∎

**26.3 Typical frequencies for odd v.** Let v be odd, so v(−x) = −v(x) and v(½−x) = v(x). Then G_{−1} = {x ↦ x, x ↦ ½−x}. We repeat 23.4–23.6 without the condition (23.1), and leave out the pairs of sites that can be in resonance for ‖φ−½‖\_𝕋 = 0.

For given φ let x₀ ∈ {−φ/2, −φ/2+½}, κ₀ ∈ {0,−½} be as in (23.2), x(ω) = x₀+κ₀ω, X_a(ω) = x₀+(a+κ₀)ω. For a ∈ ℤ let ā = −a−2κ₀; this is an integer, and a ↦ ā is the reflection of ℤ about −κ₀. For a, a′ ∈ ℤ let r̂(a) = |a+κ₀|. Then

  min(|a−a′|,|a−ā′|) = |r̂(a)−r̂(a′)|,  (26.3)

because |a−ā′| = |(a+κ₀)+(a′+κ₀)|, and for real numbers s, s′ the smaller one of |s−s′|, |s+s′| is ||s|−|s′||. As 2x₀ ≡ −φ, we have for a, a′, j ∈ ℤ

  X_{a′}(ω)−X_a(ω)−jω = (a′−a−j)ω, X_{a′}(ω)−(½−X_a(ω))−jω ≡ −φ−½+(a+a′+2κ₀−j)ω, |a+a′+2κ₀| = |a−ā′|.  (26.4)

(So for ‖φ−½‖\_𝕋 = 0 the sites a and ā are in exact resonance for every ω.)

**Lemma 26.2.** Let M ≥ C, λ ≥ λ₅ (Proposition 23.1), and let c₀, ω₀, 𝖨_M be as in 23.2, b, b′ ∈ ℤ, |b′| ≤ |b| =: B, M³ ≤ B ≤ exp(M^{σ₃}), and let J ⊂ 𝖨_M be an interval of length 1/B. For all φ ∈ ℝ and all ω ∈ J outside a set of measure ≤ B^{−1}exp(−½M^{σ₀}) the statements (i), (ii) of Lemma 23.2 hold, and (iii) holds if |r̂(b)−r̂(b′)| > M.

Proof. In the proof of Lemma 23.2 the condition (23.3) is used only in (iii), and only for those j, |j| ≤ 3M/4, for which b+b′+2κ₀−j = 0. If |r̂(b)−r̂(b′)| > M, then |b−b′| > M and |b+b′+2κ₀| > M by (26.3), (26.4); so there is no such j. The estimate |{ω ∈ J : ‖α+lω‖\_𝕋 < δ}| ≤ 6δ for integers 1 ≤ |l| ≤ 3B is uniform in α ∈ ℝ, and therefore everything is uniform in φ. ∎

**Proposition 26.3.** There are numbers M₆, λ₆, depending only on v, R, m, c₀, such that for all λ ≥ λ₆, φ ∈ ℝ, x₀, κ₀ as in (23.2), ω₀ ∈ DC(c₀)∩[0,1] and all integers M ≥ M₆ the following statement holds.

**(Γ′)\_M** For all ω ∈ 𝖨_M outside a set of measure ≤ e^{−M^{σ₀}}:
(Γ1′) for no integer a with |a| ≤ 2M³, r̂(a) ≥ 4M there are e ∈ ℝ and a two-dimensional 𝒱 ⊂ ℓ²([a−M,a+M]) with ‖(h_ω(x(ω))−e)u‖ ≤ e^{−M^ζ}‖u‖ for all u ∈ 𝒱;
(Γ2′) if |a|, |a′| ≤ 2M³, |r̂(a)−r̂(a′)| > M, and e, e′ are energies of M-modes of x(ω) at a and at a′, then |e−e′| ≥ e^{−2M^ζ}.

Proof. This is the proof of Proposition 23.3. We list the changes. Again λ₆ = max{λ₅,exp((4M₆²)^{0.9})}.

*Initial scales, M₆ ≤ M ≤ 4M₆².* In place of (23.6) we show: for all ω ∈ [−1,2] outside a set of measure ≤ e^{−M^{σ₀}}

  |v(X_b(ω))−v(X_{b′}(ω))| ≥ e^{−M^ζ/4} for all b, b′ ∈ ℤ with |b|, |b′| ≤ 3M³, b′ ∉ {b,b̄}.  (26.5)

The proof is the same: with δ = e^{−M^ζ/8} the offset 𝔬_{−1} for the pair b, b′ is the minimum of 1, ‖(b′−b)ω‖\_𝕋 and ‖−φ−½+(b+b′+2κ₀)ω‖\_𝕋, and now b′−b and b+b′+2κ₀ are nonzero integers; so 𝔬_{−1} ≥ δ for ω ∈ [−1,2] outside a set of measure ≤ Cδ. (If |b+κ₀| ≥ |b′+κ₀|, then |b+κ₀| ≥ ½, since otherwise b = b′ = κ₀ = 0.) Let ω ∈ 𝖨_M satisfy (26.5). In a window [a−M,a+M] with r̂(a) ≥ 4M there are no two sites b, b̄; so (Γ1′) follows as before. For M-modes at a, a′ with |r̂(a)−r̂(a′)| > M the sites b, b′ in the proof satisfy |b−a|, |b′−a′| ≤ M/4, hence |r̂(b)−r̂(b′)| > M/2 and b′ ∉ {b,b̄}; so (Γ2′) follows as before.

*Induction step.* The points of 𝒯_k at which the following is true for all b, b′ ∈ ℤ with |b|, |b′| ≤ 3M³ are called good points now:
(T1′) if r̂(b) ≥ 4M̃, there are no e ∈ ℝ and no two-dimensional 𝒱 ⊂ ℓ²([b−M̃,b+M̃]) with ‖(h_{ω_\*}(x(ω_\*))−e)u‖ ≤ e^{−M̃^ζ}‖u‖ for all u ∈ 𝒱;
(T2′) if |r̂(b)−r̂(b′)| > M̃, then |e−e′| ≥ e^{−2M̃^ζ} for all energies e, e′ of M̃-modes of x(ω_\*) at b and at b′.
Every 𝒯_k contains a good point. For the sites with modulus ≤ 2M̃³ this follows from (Γ′)\_{M̃}, for the others from Lemma 26.2 for M̃, with the same estimate of the measures.

(Γ1′): let |a| ≤ 2M³, r̂(a) ≥ 4M. Lemma 17.2 can be applied to the phase X_a(ω_\*) at a good point ω_\*: its sites a₁, |a₁| ≤ 3M, are the sites a+a₁ of x(ω_\*), with r̂(a+a₁) ≥ M ≥ 4M̃; and for |a₁|, |a₁′| ≤ 3M, |a₁−a₁′| > 3M̃/2 we have |r̂(a+a₁)−r̂(a+a₁′)| = |a₁−a₁′|, because a+a₁+κ₀ and a+a₁′+κ₀ have the same sign. So (T1), (T2) of Lemma 17.2 hold. The rest of the proof of (Γ1) does not change.

(Γ2′): let |a|, |a′| ≤ 2M³, |r̂(a)−r̂(a′)| > M. The energies e_i, e′\_j at a good point belong to M̃-modes of x(ω_\*) at sites b, b′ with |b−a|, |b′−a′| ≤ 0.3M; so |r̂(b)−r̂(b′)| > 0.4M > M̃, and (T2′) applies. The rest of the proof of (Γ2) does not change. ∎

Let M₃ ≥ M₆ be an integer with M₃ ≥ C, and let λ ≥ max{λ₂,λ₆}.

**Definition 26.4.** Ω^{res}\_φ(M₃) is the set of all ω ∈ [0,1]∩DC(c₀) such that for each of the four phases x = x₀+κ₀ω in (23.2), all integers M ≥ M₃ and all a, a′ ∈ ℤ with |a|, |a′| ≤ exp(M^{σ₃}):
- (t1′) if r̂(a) ≥ 4M: for every e ∈ ℝ every two-dimensional space 𝒱 ⊂ ℓ²([a−M,a+M]) contains u with ‖u‖ = 1, ‖(h(x)−e)u‖ ≥ e^{−M^ζ};
- (t2′) if |r̂(a)−r̂(a′)| > M and e, e′ are energies of M-modes of x at a and at a′, then |e−e′| ≥ e^{−2M^ζ};
- (t3°) if |a| ≥ M³: |⟨u,h′(x)u⟩| ≥ e^{−M^ζ} for all M-modes (e,u) of x at a;
- (t4) if a′ ∉ {a,ā}: |v(x+aω)−v(x+a′ω)| ≥ e^{−M^ζ/4}.

**Lemma 26.5.** Ω^{res}\_φ(M₃) is a Borel set, and |([0,1]∩DC(c₀))∖Ω^{res}\_φ(M₃)| ≤ 4Σ_{M≥M₃}e^{−M^{σ₃}} for all φ ∈ ℝ, if M₃ ≥ C.

Proof. For (t1′), (t2′), (t3°) this is the proof of Lemma 23.5, with Proposition 26.3 and Lemma 26.2 in place of Proposition 23.3 and Lemma 23.2. (t4) is a condition with continuous functions of ω. For given M and a, a′ the proof of (26.5) shows that it holds for ω ∈ [0,1] outside a set of measure ≤ C·exp(−cM^ζ); the sum over a, a′ is ≤ C·exp(3M^{σ₃}−cM^ζ), which is small compared with e^{−M^{σ₃}}. ∎

**26.4 One particle at the crossing.** In 26.4–26.6 let v be odd, let M₃ ≥ C with a constant C that depends only on v, R, m, c₀, let λ ≥ max{λ₂,λ₆}, let ω ∈ Ω^{res}\_φ(M₃) satisfy (Φ′), let p ∈ ℤ, and let t_\* ∈ ℝ satisfy 2t_\*+φ+pω ≡ 0 mod 1. Put p′ = ⌊p/2⌋, x_\* = t_\*+p′ω and

  r(n) = |n−p/2| for n ∈ ℤ.

As in 21.1, x_\* is mod 1 one of the four phases x₀+κ₀ω in (23.2), with κ₀ = p′−p/2, and h(x_\*) = 𝖲_{p′}h(t_\*)𝖲_{p′}^{−1}. So the site b = n−p′ for the phase x_\* is the site n for the phase t_\*; here r̂(b) = |b+κ₀| = r(n), and b̄ = −b−2κ₀ becomes p−n. Hence Definition 26.4 says, for all integers M ≥ M₃ and all n, n′ ∈ ℤ with |n−p′|, |n′−p′| ≤ exp(M^{σ₃}), in terms of modes of t_\*:
- (t1′) if r(n) ≥ 4M: for every e ∈ ℝ every two-dimensional 𝒱 ⊂ ℓ²([n−M,n+M]) contains u with ‖u‖ = 1, ‖(h(t_\*)−e)u‖ ≥ e^{−M^ζ};
- (t2′) if |r(n)−r(n′)| > M and e, e′ are energies of M-modes at n and at n′, then |e−e′| ≥ e^{−2M^ζ};
- (t3°) if |n−p′| ≥ M³: |⟨u,h′(t_\*)u⟩| ≥ e^{−M^ζ} for all M-modes (e,u) at n;
- (t4) if n′ ∉ {n,p−n}: |v(t_\*+nω)−v(t_\*+n′ω)| ≥ e^{−M^ζ/4}.

The numbers r(n)−r(n′) are integers, | |n−p/2|−|n′−p/2| | ≤ |n−n′|, and |n−p′| ≤ r(n)+½ ≤ |n−p′|+1. All functions on ℤ in this subsection are real.

**Lemma 26.6 (eigenfunctions).** ℓ²(ℤ) has an orthonormal basis of eigenfunctions ψ_l, l ∈ ℕ, of h(t_\*), h(t_\*)ψ_l = ℰ_lψ_l. Let b_l be a maximum point of |ψ_l|, and M_{(l)} the smallest integer M ≥ M₃ with 1+|b_l−p′| ≤ ⅛exp(M^{σ₃}). Then

  |ψ_l(n)| ≤ e^{−|r(n)−r(b_l)|} if |r(n)−r(b_l)| ≥ 2M_{(l)}, |ψ_l(n)| ≤ e^{2M_{(l)}−|r(n)−r(b_l)|} for all n.  (26.6)

If 0 ≤ r₁ ≤ r₂ and M_{(l)} ≤ M₊ for all l with r(b_l) ∈ [r₁,r₂], then there are at most 4(r₂−r₁+6M₊+1) such l.

Proof. This is the proof of Proposition 19.3, (o), (i), (ii), (v), with |r(n)−r(n₁)| in place of |n−n₁|. Step (o) holds for every phase.

(i) Let ψ ≢ 0, h(t_\*)ψ = Eψ, |ψ(n)| ≤ C_ψ(1+|n|)², |E| ≤ 2, ψ(n₁) ≠ 0. As there, for all large M there is an M-mode at n₁ with the energy E. By (t2′) there is none at n₀ if |r(n₀)−r(n₁)| > M and |n₀−p′| ≤ exp(M^{σ₃}); so these n₀ are ⌊M/8⌋-good for (h(t_\*),E). Let ϱ = |r(n)−r(n₁)|, 2M ≤ ϱ ≤ ¼exp(M^{σ₃}), and ℓ = ϱ−M−1. If |n₀−n| ≤ ℓ, then |r(n₀)−r(n₁)| ≥ ϱ−ℓ > M, and |n₀−p′| ≤ r(n₁)+2ϱ+1 ≤ exp(M^{σ₃}) for large M. So (15.3) with ⌊M/8⌋ in place of M gives

  |ψ(n)| ≤ e^{−(5/2)(ϱ−M−1−M/8)}max_{|n₀−n|≤ϱ}|ψ(n₀)| ≤ e^{−ϱ}max_{|n₀−n|≤ϱ}|ψ(n₀)|,  (26.7)

because (3/2)ϱ ≥ 3M ≥ (5/2)(9M/8+1). For M → ∞ these ranges of ϱ cover all large ϱ, so ψ ∈ ℓ²(ℤ), and as in 19.3(i) there is an orthonormal basis of eigenfunctions.

(ii) Let ψ = ψ_l, b = b_l, E = ℰ_l, M ≥ M_{(l)}. If b were ⌊M/8⌋-good, (15.2) would give |ψ(b)| < |ψ(b)|. So there is an M-mode at b with the energy E. Let ϱ = |r(n)−r(b)|, 2M ≤ ϱ ≤ ¼exp(M^{σ₃}), and |n₀−n| ≤ ϱ−M−1. Then |n₀−p′| ≤ r(b)+2ϱ+½ ≤ |b−p′|+1+½exp(M^{σ₃}) ≤ exp(M^{σ₃}). So (26.7) holds as in (i), and |ψ(n)| ≤ e^{−ϱ}|ψ(b)| ≤ e^{−ϱ}. The ranges of ϱ for M = M_{(l)}, M_{(l)}+1, … cover [2M_{(l)},∞), as M₃ ≥ C. This gives (26.6).

(v) For each d there are at most four n with |r(n)−r(b_l)| = d. So by (26.6) the sum of |ψ_l(n)|² over |r(n)−r(b_l)| > 3M₊ is ≤ ½ for the l in question, and ½ of their number is ≤ #{n : r₁−3M₊ ≤ r(n) ≤ r₂+3M₊} ≤ 2(r₂−r₁+6M₊+1). ∎

If ‖φ−½‖\_𝕋 is very small or 0, the function ψ_l may live near both points b_l and p−b_l, and then there is a second eigenfunction with nearly the same energy. We now pass to functions that live near one point.

**Lemma 26.7 (one-sided functions).** Let k ≥ C be an integer, M the smallest integer ≥ M₃ with 1+9k ≤ ⅛exp(M^{σ₃}), M_♯ = 128M, 𝗀 = e^{−M}, and let K₀ be an integer with 2M_♯⁴ ≤ K₀ ≤ k/10. There are an orthonormal basis χ_i, i ∈ ℕ, of ℓ²(ℤ) and points a_i ∈ ℤ with the following properties. Some indices i have a *partner* i\* ≠ i; then i is the partner of i\*, and a_{i\*} = p−a_i. Let r_i = r(a_i), E_i = ⟨χ_i,h(t_\*)χ_i⟩, g_i = ⟨χ_i,h′(t_\*)χ_i⟩ and

  𝓘_n = {i : r_i ≤ K₀}, 𝓘_f = {i : K₀ < r_i ≤ k}, 𝓘_∞ = {i : r_i > k}.

(m1) |χ_i(n)| ≤ 2e^{2M_♯−|r(n)−r_i|} for i ∈ 𝓘_n∪𝓘_f, and |χ_i(n)| ≤ 2e^{2M_♯−|n−a_i|/4} for i ∈ 𝓘_f, n ∈ ℤ. If r(n) ≤ k/2, then Σ_{i∈𝓘_∞}|χ_i(n)|² ≤ e^{−k/2}.
(m2) #{i : r_i ≤ r} ≤ 5r for K₀ ≤ r ≤ k.
(m3) h(t_\*)χ_i = E_iχ_i+κ_iχ_{i\*} with real numbers κ_i = κ_{i\*}, |κ_i| ≤ e^{2M_♯−r_i}. Here κ_i = 0 (and the term is omitted) if i has no partner; if i has a partner, then r_i ≥ K₀/4.
(m4) |E_i−E_j| ≥ 𝗀 for i ∈ 𝓘_f, j ∈ 𝓘_n∪𝓘_f, j ∉ {i,i\*}.
(m5) |g_i| ≥ 𝗀 for i ∈ 𝓘_f.

Proof. *(1) Preparations.* We have M ≤ C(log k)^{1000}, so e^{CM_♯} is small compared with e^{k/100}, and M_♯^{ζ′}, (64M_♯)^{ζ′} and the like are small compared with M, because ζ′ < 1. If r(b_l) ≤ 8k, then 1+|b_l−p′| ≤ 1+9k, so M_{(l)} ≤ M and

  |ψ_l(n)| ≤ e^{−|r(n)−r(b_l)|} if |r(n)−r(b_l)| ≥ 2M, |ψ_l(n)| ≤ e^{2M−|r(n)−r(b_l)|} for all n, if r(b_l) ≤ 8k.  (26.8)

For all l we have M_{(l)} ≤ C(log(3+r(b_l)))^{1000}.

*(2) Claim 1: if r(b_l), r(b_{l′}) ≤ 8k and |r(b_l)−r(b_{l′})| > M_♯, then |ℰ_l−ℰ_{l′}| ≥ 2𝗀.* First let r(b_l) ≤ 8k; we construct an M_♯-mode of t_\* at b_l with the energy ℰ_l. Among the 16M integers in [M_♯/8,M_♯/4−1] at most 6.4M+1 satisfy |2r(b_l)−ϱ| < M_♯/40; so there is an integer ϱ in this interval with |2r(b_l)−ϱ| ≥ M_♯/40 = 3.2M. Let χ = 1_{[b_l−ϱ,b_l+ϱ]}. The function [h(t_\*),χ]ψ_l lives at the four points n with |n−b_l| ∈ {ϱ,ϱ+1}. There |r(n)−r(b_l)| is |n−b_l| or |2r(b_l)−|n−b_l||, so it is ≥ 3.2M−1 ≥ 3M, and |ψ_l(n)| ≤ e^{−3M}. So ‖(h(t_\*)−ℰ_l)χψ_l‖ ≤ e^{−3M}. By (26.8) at least half of the sum Σ|ψ_l(n)|² = 1 comes from the at most 8M points n with |r(n)−r(b_l)| < 2M; so ‖χψ_l‖² ≥ |ψ_l(b_l)|² ≥ 1/(16M). Hence (ℰ_l,χψ_l/‖χψ_l‖) is an M_♯-mode at b_l, because 4M^{1/2}e^{−3M} ≤ exp(−M_♯^{ζ′}). Now let l, l′ be as in the claim. By (t2′) for the scale M_♯, |ℰ_l−ℰ_{l′}| ≥ exp(−2M_♯^ζ) ≥ 2𝗀.

*(3) Claim 2.* Let j be an index with K₀/2 < r(b_j) ≤ 3k, M′ = 4M_♯, and 𝖶_± = {n ∈ ℤ : ±(n−p/2) > 0, |r(n)−r(b_j)| ≤ M′}. Let 𝒱₀ be a space spanned by some of the functions ψ_l with r(b_l) ≤ 8k, |ℰ_l−ℰ_j| < 2𝗀. *Then there is no two-dimensional subspace of 𝒱₀ on which ‖1_{𝖶_+}u‖² ≥ 𝗀‖u‖²; the same is true for 𝖶_−. There are at most two indices l with r(b_l) ≤ 8k and |ℰ_l−ℰ_j| < 2𝗀* (one of them is j).

𝖶_+ is the interval [b⁺−M′,b⁺+M′], where b⁺ is the one of the points b_j, p−b_j that is > p/2, and r(b⁺) = r(b_j) > K₀/2 ≥ M_♯⁴ ≥ 4M′. By Claim 1 |r(b_l)−r(b_j)| ≤ M_♯ for the l in question, and by Lemma 26.6 there are at most 9M_♯ of them. If |r(n)−r(b_j)| ≥ M′, then |r(n)−r(b_l)| ≥ 3M_♯, and by (26.8) |ψ_l(n)| ≤ e^{M_♯−|r(n)−r(b_j)|}. So for u ∈ 𝒱₀, ‖u‖ = 1,

  |u(n)| ≤ (9M_♯)^{1/2}e^{M_♯−|r(n)−r(b_j)|} ≤ e^{−2M_♯} if |r(n)−r(b_j)| ≥ M′, and ‖1_{ℤ∖(𝖶_+∪𝖶_−)}u‖ ≤ e^{−2M_♯}.  (26.9)

Suppose that 𝒱₂ ⊂ 𝒱₀ is two-dimensional and ‖1_{𝖶_+}u‖² ≥ 𝗀‖u‖² on 𝒱₂. Then 1_{𝖶_+}𝒱₂ is a two-dimensional subspace of ℓ²([b⁺−M′,b⁺+M′]), and for u ∈ 𝒱₂, ‖u‖ = 1,

  ‖(h(t_\*)−ℰ_j)1_{𝖶_+}u‖ ≤ ‖(h(t_\*)−ℰ_j)u‖+‖[h(t_\*),1_{𝖶_+}]u‖ ≤ 2𝗀+2e^{−2M_♯} ≤ 3𝗀^{1/2}‖1_{𝖶_+}u‖.

As 3e^{−M/2} < exp(−M′^ζ), this contradicts (t1′) for the scale M′, the site b⁺ and e = ℰ_j. The proof for 𝖶_− is the same. If there were three indices l as in the last statement, let 𝒱₀ be the span of the three functions. The quadratic form ‖1_{𝖶_+}u‖² has at most one eigenvalue ≥ 𝗀 on 𝒱₀, so it is < 𝗀‖u‖² for u ≠ 0 in a two-dimensional subspace; the same is true for 𝖶_−. The two subspaces have a common unit vector u, and 1 = ‖u‖² ≤ 2𝗀+e^{−4M_♯} < 1, a contradiction.

*(4) Classes.* For j with K₀/2 < r(b_j) ≤ 3k let C(j) be the set of all l with r(b_l) ≤ 8k and |ℰ_l−ℰ_j| < 𝗀. By Claim 2 C(j) = {j} or C(j) = {j,l}, and

  |ℰ_l−ℰ_{l′}| ≥ 𝗀 for all l ∈ C(j), l′ ∉ C(j), r(b_{l′}) ≤ 8k.  (26.10)

[If C(j) = {j}, this is the definition. If C(j) = {j,l}, l ≠ j, then j and l are the only indices of Claim 2, so |ℰ_{l′}−ℰ_j| ≥ 2𝗀 and |ℰ_{l′}−ℰ_l| ≥ 𝗀.] It follows that two of the sets C(j), C(j′) are equal or disjoint. [Let l ∈ C(j)∩C(j′). As |ℰ_{j′}−ℰ_l| < 𝗀, (26.10) gives j′ ∈ C(j), and then in the same way C(j′) ⊂ C(j); and conversely.] We call these sets *classes*. For a class C let r_C = min{r(b_l) : l ∈ C}, 𝖦_C = span{ψ_l : l ∈ C}, and P_C the orthogonal projection onto 𝖦_C. By Claim 1 r_C ≤ r(b_l) ≤ r_C+M_♯ for l ∈ C, and K₀/2−M_♯ ≤ r_C ≤ 3k. By (26.8), for u ∈ 𝖦_C with ‖u‖ = 1,

  |u(n)| ≤ √2max_{l∈C}|ψ_l(n)| ≤ √2e^{2M+M_♯−|r(n)−r_C|} for all n.  (26.11)

Let J be the multiplication by 1_{n>p/2}. (If p is even, the site p/2 belongs to the left side. A symmetry between the two sides is not used.) *Claim 3: ‖(1−P_C)Ju‖ ≤ ϵ_C := e^{M_♯−r_C} for u ∈ 𝖦_C, ‖u‖ = 1.* The function [h(t_\*),J]ψ_l lives at the points p′ and p′+1, where r(n) ≤ 1. So for l ∈ C its norm is ≤ 2λ^{−1}e^{2M+1−r_C} ≤ e^{3M−r_C}. For l′ ∉ C we have (ℰ_{l′}−ℰ_l)⟨ψ_{l′},Jψ_l⟩ = ⟨ψ_{l′},[h(t_\*),J]ψ_l⟩. By (26.10) and Bessel's inequality the sum of |⟨ψ_{l′},Jψ_l⟩|² over the l′ ∉ C with r(b_{l′}) ≤ 8k is ≤ 𝗀^{−2}e^{6M−2r_C} = e^{8M−2r_C}. If r(b_{l′}) > 8k, let D = r(b_{l′})−r(b_l) ≥ r(b_{l′})−3k−M_♯; by (26.6) and (26.8)

  |⟨ψ_{l′},Jψ_l⟩| ≤ Σ_ne^{2M_{(l′)}+2M−|r(b_{l′})−r(n)|−|r(n)−r(b_l)|} ≤ C(1+D)e^{2M_{(l′)}+2M−D}.

By the last statement of Lemma 26.6 the sum of the squares over all these l′ is ≤ e^{−9k}, for k ≥ C. As r_C ≤ 3k, we get ‖(1−P_C)Ju‖ ≤ √2(e^{4M−r_C}+e^{−4k}) ≤ ϵ_C.

*(5) Rotation.* Let Ĵ = P_CJP_C on 𝖦_C. For u ∈ 𝖦_C we have ⟨u,(Ĵ−Ĵ²)u⟩ = ‖Ju‖²−‖P_CJu‖² = ‖(1−P_C)Ju‖² ≤ ϵ_C²‖u‖². So μ(1−μ) ≤ ϵ_C² for every eigenvalue μ of Ĵ, and μ ≤ 2ϵ_C² or μ ≥ 1−2ϵ_C². Let χ be a normalized eigenfunction of Ĵ for μ; μ = ‖Jχ‖². We call χ a *right* function if μ ≥ 1−2ϵ_C², that is ‖(1−J)χ‖² ≤ 2ϵ_C², and a *left* function if ‖Jχ‖² ≤ 2ϵ_C². If C has two elements, take an orthonormal basis of 𝖦_C of two such eigenfunctions. *One of them is a right function, and the other one a left function.* If both were right functions, then ‖(1−J)u‖² ≤ 2ϵ_C² for all u ∈ 𝖦_C, ‖u‖ = 1, and by (26.9) ‖1_{𝖶_+}u‖² ≥ 1−2ϵ_C²−e^{−4M_♯} ≥ 𝗀 (with 𝖶_± for a j with C = C(j)); this contradicts Claim 2. In the same way they are not both left functions.

*Centres and decay.* Let a^± be the points of ℤ with r(a^±) = r_C, a^+ > p/2 > a^−; a^− = p−a^+. A right function gets the centre a^+, a left function the centre a^−. *Every right or left function χ ∈ 𝖦_C, ‖χ‖ = 1, with its centre a satisfies*

  |χ(n)| ≤ 2e^{2M_♯−|n−a|/4} for all n.  (26.12)

Let χ be a right function. If n > p/2, then |n−a| = |r(n)−r_C|, and (26.12) follows from (26.11). If n ≤ p/2, then |n−a| = r(n)+r_C, and |χ(n)| is bounded by ‖(1−J)χ‖ ≤ √2e^{M_♯−r_C} and by (26.11), so by the geometric mean √2e^{M+M_♯−(r_C+|r(n)−r_C|)/2} of the two bounds. As r_C+|r(n)−r_C| ≥ max(r_C,r(n)) ≥ (r(n)+r_C)/2, (26.12) follows. For left functions the proof is the same.

*Energies.* 𝖦_C is invariant under h(t_\*). For χ ∈ 𝖦_C, ‖χ‖ = 1, the number ⟨χ,h(t_\*)χ⟩ lies in the smallest interval that contains the ℰ_l, l ∈ C. If C has two elements, and χ is the right and χ′ the left function, then h(t_\*)χ = Eχ+κχ′, h(t_\*)χ′ = E′χ′+κχ with

  κ = ⟨χ′,h(t_\*)χ⟩ = ⟨χ′,h(t_\*)(1−J)χ⟩+⟨Jχ′,h(t_\*)χ⟩+⟨χ′,[h(t_\*),J]χ⟩, |κ| ≤ 3√2ϵ_C+√2e^{3M−r_C} ≤ e^{2M_♯−r_C}.

*(6) The basis.* We take, for every class C, the one or two functions found in (5) (if C = {j}, the function ψ_j, which is a right or a left function), and all ψ_l that belong to no class, with the centre b_l. This is an orthonormal basis (χ_i). The two functions from a class with two elements are partners of each other. If ψ_l belongs to no class, then r(b_l) ≤ K₀/2 or r(b_l) > 3k. So all χ_i with i ∈ 𝓘_f come from classes. If χ_i comes from the class C, then r_i = r_C ≥ K₀/2−M_♯ ≥ K₀/4. So (m3) holds, and (m1) for i ∈ 𝓘_n∪𝓘_f follows from (26.8), (26.11), (26.12).

Let r(n) ≤ k/2. For a class C with r_C > k the sum of |χ_i(n)|² over the χ_i from C is Σ_{l∈C}|ψ_l(n)|² ≤ 2e^{4M−k}; by Lemma 26.6 there are at most 40k classes. For the functions ψ_l in no class with r(b_l) > 3k the sum of |ψ_l(n)|² ≤ e^{4M_{(l)}−2(r(b_l)−k/2)} is ≤ e^{−4k}. This proves the last statement of (m1). (m2): the χ_i with r_i ≤ r correspond to different l with r(b_l) ≤ r+M_♯, and by Lemma 26.6 there are at most 4(r+M_♯+6M+1) ≤ 5r of these, since r ≥ K₀ ≥ 2M_♯⁴.

(m4): let χ_i come from the class C, and let χ_j come from another class C′, or χ_j = ψ_{l′} and C′ := {l′}, r(b_{l′}) ≤ K₀/2. By (26.10) |ℰ_l−ℰ_{l′}| ≥ 𝗀 for l ∈ C, l′ ∈ C′. The smallest intervals that contain {ℰ_l : l ∈ C} and {ℰ_{l′} : l′ ∈ C′} have lengths < 𝗀. So they are disjoint, and their distance, being the distance of two end points, is ≥ 𝗀. They contain E_i and E_j.

(m5): let i ∈ 𝓘_f, M″ = 64M_♯ and χ° = χ_i·1_{[a_i−16M_♯,a_i+16M_♯]}. By (26.12) |χ_i(n)| ≤ 2e^{−2M_♯} for |n−a_i| ≥ 16M_♯, and ‖χ_i−χ°‖ ≤ e^{−M_♯}. By (m3) ‖(h(t_\*)−E_i)χ°‖ ≤ |κ_i|+4e^{−2M_♯} ≤ ½e^{−M_♯}, since r_i > K₀ ≥ 2M_♯⁴. So (E_i,u), u = χ°/‖χ°‖, is an M″-mode of t_\* at a_i, as e^{−M_♯} ≤ exp(−M″^{ζ′}). Moreover |a_i−p′| ≥ K₀−1 ≥ M″³. By (t3°) |⟨u,h′(t_\*)u⟩| ≥ exp(−M″^ζ), and ‖u−χ_i‖ ≤ 2e^{−M_♯}; so |g_i| ≥ exp(−M″^ζ)−Ce^{−M_♯} ≥ e^{−M}. ∎

**26.5 The crossing proposition; small scales.** Let ε, m₀, M₀, M̃, K = N^{3σ}, ρ = e^{−m₀}, η₀ = e^{−2m₀^b} be the numbers of 22.1 (that is of 9.0 and (10.1), with σ = 10^{−5}). (9.1) holds for N ≥ C, also with m₀⁸ in place of m₀⁶, and M̃ ≤ CN^{12ε/σ} ≤ CN^{0.12σ} gives

  M̃^{20} ≤ K, m₀⁸ ≤ K for N ≥ C.  (26.13)

**Proposition 26.8.** There are C, depending on v, R, m, c₀, M₃, and λ₃ = λ₃(v,R,m,c₀,M₃,α) such that the following holds in the situation of 26.4 for N ≥ C and λ ≥ λ₃. Let (L̃)\_{m₀} and (L̃)\_{M̃} hold, let E ∈ 𝔈, |E| ≤ ρ², and let β be admissible for E. Then for all real s with |s| ≤ ρ² outside a set of measure ≤ e^{−N^{2σ}}

  ‖H̃^{E,β}\_{t_\*+s/2}w‖ ≥ exp(−N^{0.03})‖w‖

for all w ∈ ℓ²(ℤ²) that are supported in {n : r(n₁) ≤ 10N, r(n₂) ≤ 10N}.

*Lemma 25.5 with another parametrization.* Let ρ_T ∈ (0,1]. Lemma 25.5 remains true, with constants c₉, C₉ that depend only on C_T and ρ_T, if its hypotheses are changed as follows: T(s) is holomorphic in a neighbourhood of {|s| ≤ ρ_T}; (T1) and (T2) are supposed for |s| ≤ ρ_T; in (T2) we have, with a G that is again diagonal in a real orthonormal basis, with real entries g_a,

  P_fT(s)P_f = sG−E+ℛ_f(s), g_\* ≤ |g_a| ≤ C_T, ‖ℛ_f(s)‖ ≤ q+C_T|s|².  (26.14)

[Proof. We take u = s, without a change of variable; let c₉ ≤ ρ_T/2, so that 3ρ_\*/2 ≤ ρ_T. As before ‖ℛ(s)‖ ≤ (C₁₃/η_\*)(q+|s|²) for |s| ≤ 3ρ_\*/2, where C₁₃ depends on C_T. In 9.4, 9.6, 9.7 the special form of u(s) is not used. In 9.7 |E|/(8π) is replaced by |E|/(4C_T). As u₁ = s₁ ∈ [ρ_\*/25,ρ_\*/20] ⊂ [ρ_\*/32,ρ_\*/16], 9.6 can be used.]

*Reflection.* For s ∈ ℂ, |s| ≤ ρ₀, let h₁(s) = h(t_\*+s/2), h₂(s) = h(φ+t_\*+s/2), (𝖱ψ)(n) = (−1)^nψ(p−n). The proof of (21.2) uses only the equation for t_\* and that v is odd; so

  h₂(s)𝖱 = −𝖱h₁(−s), in particular v(φ+t_\*+nω) = −v(t_\*+(p−n)ω).  (26.15)

For a real function χ ∈ ℓ²(ℤ), ‖χ‖ = 1, we have as in 21.2 (9.4)

  ⟨χ,(h₁(s)−h₁(−s))χ⟩ = s⟨χ,h′(t_\*)χ⟩+d_χ(s), |d_χ(s)| ≤ C|s|³ for |s| ≤ ρ₀.  (26.16)

**Proof of Proposition 26.8 for N ≤ (4log λ)^{2/ε}+1.** Here H̃ is compared with its potential. Let k = 20N, let M be the smallest integer ≥ M₃ with 1+9k ≤ ⅛exp(M^{σ₃}), and 𝗁 = exp(−M^ζ/4). So M ≤ M₃+C(log N)^{1000}. For N ≥ C every fixed power of k is ≤ 𝗁^{−1/100}, since log k ≤ M^{σ₃}, and every fixed power of 𝗁^{−1} is ≤ e^{K/100} and ≤ ρ^{−1/100}, since m₀ and K are powers of N. As log N ≤ C+C·log log λ, we have e^M ≤ λ^{α/100}, if λ₃ is large, depending on α and M₃; so every fixed power of 𝗁^{−1} is ≤ λ^{α/100}. Let

  I = {n ∈ ℤ : r(n) ≤ k}, S = I×I, T(s) = 1_SH̃_{t_\*+s/2}1_S on 𝖥 = ℓ²(S).

As in 25.5 ‖H̃_{t_\*+s/2}w‖ ≥ ‖T(s)^{−1}‖^{−1}‖w‖ for the functions w in the proposition. We verify the hypotheses of Lemma 25.5 in the form (26.14) with ρ_T = ρ₀ and

  ρ_\* = 𝗁^{10}, η_\* = 𝗁², g_\* = 𝗁⁵, Ξ₁ = K, K₀ = ⌈10⁴K⌉.

(T1) follows from (25.3) and from the bound |Ṽ_t| ≤ C for |Im t| ≤ ρ₀.

*The potential for s = 0.* If n ∈ I, then |n−p′| ≤ exp(M^{σ₃}); so (t4) gives

  |v(t_\*+nω)−v(t_\*+n′ω)| ≥ 𝗁 for n, n′ ∈ I, n′ ∉ {n,p−n}.  (26.17)

Let n ∈ S, |n₁−n₂| > R, n₁+n₂ ≠ p. Then B(n) = 1, U(n) = 0, and by (26.15) Ṽ_{t_\*}(n) = v(t_\*+n₁ω)−v(t_\*+(p−n₂)ω)−E with p−n₂ ∉ {n₁,p−n₁}. So |Ṽ_{t_\*}(n)| ≥ 𝗁−ρ² ≥ 𝗁/2. Let 𝓡₁ be the set of all n ∈ S with |n₁−n₂| ≤ R, n₁+n₂ ≠ p, |Ṽ_{t_\*}(n)| < 𝗁/2. We claim

  #𝓡₁ ≤ K, and |Ṽ_{t_\*}(n)| ≥ 𝗁/2 for all n ∈ S∖𝓡₁ with n₁+n₂ ≠ p.  (26.18)

Only the first statement is left. On the line n₂ = n₁+d, |d| ≤ R, we have Ṽ_t(n) = F_d(t+n₁ω) with a function F_d of period 1, which is holomorphic and bounded by C for |Im t| ≤ ρ₀. For d = 0 (26.2) gives |{t ∈ [0,1] : |F_d(t)| < 𝗁}| ≤ C𝗁^c. For d ≠ 0 we have F_d(t) = v(t)+v(φ+t+dω)+f(−d)/λ−E, and as in the proof of Lemma 26.1(b) (Lemma 14.1(ii) and (Φ′), with 𝗁^{1/2} in place of δ there) the same estimate holds. Let F_d^{pol} be the partial sum of degree 𝖽 = ⌈CM^ζ⌉ of the Fourier series of F_d; if the constant C here is large, |F_d−F_d^{pol}| ≤ 𝗁/4 on ℝ. The set {|F_d^{pol}| < ¾𝗁} contains {|F_d| < 𝗁/2}, is contained in {|F_d| < 𝗁}, and is a union of at most 4𝖽 open arcs of ℝ/ℤ, of length ≤ C𝗁^c. For different n₁, n₁′ ∈ I we have ‖(n₁−n₁′)ω‖\_𝕋 ≥ c₀(3k)^{−τ} > C𝗁^c. So each arc contains at most one point t_\*+n₁ω, n₁ ∈ I, and #𝓡₁ ≤ (2R+1)·4𝖽 ≤ K.

*(T2).* Let I₊ = {n ∈ I : n−p/2 > K₀/4}, I₋ = p−I₊. By (26.17) the values v(t_\*+nω), n ∈ I₊, have distances ≥ 𝗁 from each other; the same is true for I₋. The hopping in h₁(0) is 1/λ. By perturbation theory (with the weight λ^{0.6|n−a|}) the restriction of h₁(0) to ℓ²(I₊) has an orthonormal basis of real eigenfunctions χ_a, a ∈ I₊, with |χ_a(n)| ≤ λ^{−|n−a|/2} for n ≠ a, and the same is true for I₋. Let

  Φ_a = χ_a⊗𝖱χ_a, K₀/2 < r(a) ≤ k, 𝖥_f = span{Φ_a}, 𝖥_c = 𝖥⊖𝖥_f, g_a = ⟨χ_a,h′(t_\*)χ_a⟩.

Φ_a is supported in I₊×I₋ or in I₋×I₊. These two blocks have distance > 1, and on them and at the neighbouring sites |n₁−n₂| ≥ K₀/2−1 > R, so B = 1 and U = 0. By (26.15) 𝖱χ_a is an eigenfunction of the restriction of h₂(0) to the block, and the eigenvalue is the negative of that of χ_a. Hence by (26.15), (26.16)

  ⟨Φ_a,T(s)Φ_{a′}⟩ = δ_{aa′}(⟨χ_a,(h₁(s)−h₁(−s))χ_a⟩−E) = δ_{aa′}(sg_a−E+d_a(s)), |d_a(s)| ≤ C|s|³.

*Slopes:* ‖(h(t_\*)−v(t_\*+aω))δ_a‖ ≤ 2/λ ≤ exp(−M^{ζ′}), so (v(t_\*+aω),δ_a) is an M-mode of t_\* at a. As |a−p′| ≥ K₀/2−1 ≥ M³, (t3°) gives |v′(t_\*+aω)| ≥ exp(−M^ζ) = 𝗁⁴. So |g_a| ≥ 𝗁⁴−Cλ^{−1/2} ≥ 𝗁⁵ = g_\*. *Coupling:* T(0)Φ_a+EΦ_a vanishes on the block, and outside of the block it is at most λ^{−1} times values of Φ_a at points n of the block at which n₁ has distance ≥ K₀/4−1 from a or n₂ has this distance from p−a. So ‖(1−P_f)T(0)P_f‖ ≤ Ckλ^{−K₀/10} ≤ q, and with (T1) the bound for P_fT(s)P_c follows.

*(T3).* Let u be in the spectral subspace of P_cT(0)P_c for [−𝗁²,𝗁²], u = 0 on 𝓡₁, and u(a,p−a) = 0 for r(a) ≤ K₀/2. These are at most K+K₀+1 linear conditions; we show u = 0, so 𝗋 ≤ K+K₀+1 ≤ CK. We have ‖T(0)u‖ ≤ (𝗁²+q)‖u‖, and by (25.3) T(0) is Ṽ_{t_\*} plus an operator of norm ≤ 8λ^{−α/2} ≤ 𝗁². So ‖Ṽ_{t_\*}u‖ ≤ 3𝗁²‖u‖, and by (26.18) the restriction of u to {n₁+n₂ ≠ p} has norm ≤ 6𝗁‖u‖. For K₀/2 < r(a) ≤ k we have ⟨Φ_a,u⟩ = 0 and ‖Φ_a∓δ_{(a,p−a)}‖ ≤ Cλ^{−1/2} for one of the signs, so |u(a,p−a)| ≤ Cλ^{−1/2}‖u‖. Together ‖u‖ ≤ (6𝗁+Ckλ^{−1/2})‖u‖, and u = 0.

*(T4).* Let C′ ≥ 1 and n ∈ S. By (26.2), if n₁ = n₂, and otherwise by Lemma 14.1(ii) and (Φ′), as in the proof of Lemma 26.1(b), the set of all s ∈ [−1,1] with |Ṽ_{t_\*+s/2}(n)| < 𝗁^{C′} has measure ≤ C𝗁^{cC′}. [For n₁ ≠ n₂ use ‖φ−½−(n₁−n₂)ω‖\_𝕋 ≥ c₀(1+3k)^{−τ} ≥ 𝗁^{C′/2}.] If C′ is a large constant, then (3k)²C𝗁^{cC′} < ρ_\*/200. So there is s₁ ∈ [ρ_\*/25,ρ_\*/20] with |Ṽ_{t_\*+s₁/2}| ≥ 𝗁^{C′} on S. As 8λ^{−α/2} ≤ ½𝗁^{C′}, ‖T(s₁)^{−1}‖ ≤ 2𝗁^{−C′} ≤ e^K.

*(T5)* is clear for N ≥ C: η_\* = 𝗁², ρ_\*/(η_\*g_\*) = 𝗁³, |E| ≤ ρ² ≤ ρ_\*², e^{−K/8} is small compared with powers of 𝗁, and dim 𝖥_f+𝗋 ≤ 3k+CK ≤ e^{K/10}.

So ‖T(s)^{−1}‖ ≤ exp(CK⁴) ≤ exp(N^{0.03}) for real |s| ≤ ρ_\*/20 outside a set of measure ≤ e^{−K/6} ≤ e^{−N^{2σ}}, and ρ² ≤ ρ_\*/20. This proves the proposition in this case. ∎

**26.6 Proof of Proposition 26.8 for N > (4log λ)^{2/ε}.** Now λ⁴ ≤ exp(m₀^{1/2}). Let

  k = 200N, K₀ = ⌈10⁴K⌉, 𝖫 = 20M̃, b₀ = 20N, ξ(n) = (n₁+n₂−p)/2 for n ∈ ℤ²,

and let M, M_♯, 𝗀 = e^{−M} and χ_i, a_i, r_i, E_i, g_i, κ_i, 𝓘_n, 𝓘_f, 𝓘_∞ be as in Lemma 26.7 for these k, K₀. As M ≤ M₃+C(log N)^{1000} and M_♯ = 128M, we have 2M_♯⁴ ≤ K₀ ≤ k/10 for N ≥ C, and powers of k, λ², e^{M_♯}, 𝗀^{−1} are ≤ exp(Cm₀^{1/2}); so for N ≥ C they are negligible against e^{±m₀^b}, η₀, ρ, e^{±M̃}, e^{±K}. We work with H_t^U, not with H̃_t.

*(1) A basis.* Let Ψ_{ij} = χ_i⊗𝖱χ_j, i, j ∈ ℕ, Φ_i = Ψ_{ii} and H₀ = H⁰_{t_\*}. The functions Ψ_{ij} form a real orthonormal basis of ℓ²(ℤ²), |Ψ_{ij}(n)| = |χ_i(n₁)||χ_j(p−n₂)|, and by (26.15) for s = 0 and (m3)

  H₀Ψ_{ij} = (E_i−E_j)Ψ_{ij}+κ_iΨ_{i\*j}−κ_jΨ_{ij\*}.  (26.19)

(As in (m3), terms with κ_i = 0 are omitted.) If κ_i ≠ 0, then r_i ≥ K₀/4 and |κ_i| ≤ e^{2M_♯−r_i} ≤ e^{−2000K} ≤ q², q = e^{−100K}. So up to very small errors E_i−E_j is the energy of Ψ_{ij}. Three kinds of functions Ψ_{ij} with i, j ∈ 𝓘_n∪𝓘_f have a small energy difference E_i−E_j, or one that is not controlled: the *flat modes* Φ_i, which live near the antidiagonal n₁+n₂ = p; the *diagonal modes* Ψ_{ii\*}, which live near the points (a_i,a_i) of the diagonal; and the *core modes* Ψ_{ij}, i, j ∈ 𝓘_n. For all other pairs i, j ∈ 𝓘_n∪𝓘_f, that is if {i,j} ⊄ 𝓘_n and j ∉ {i,i\*}, we have |E_i−E_j| ≥ 𝗀 by (m4). We call them *generic* pairs.

*(2) The mode space.* Let 𝓘 be the set of all pairs (i,j) with i, j ∈ 𝓘_n∪𝓘_f, except the pairs (i,i\*) with r_i > b₀. Let 𝖥 = span{Ψ_{ij} : (i,j) ∈ 𝓘}, and P the projection onto 𝖥. *If r(y₁), r(y₂) ≤ k/2 and |ξ(y)| ≤ b₀, then for all f ∈ ℓ²(ℤ²)*

  |((1−P)f)(y)| ≤ e^{5M_♯}(e^{−k/4}+e^{−(b₀−|ξ(y)|)/2})‖f‖.  (26.20)

[As for (9.5), the square of the left side is at most ‖f‖² times the sum of |Ψ_{ij}(y)|² over (i,j) ∉ 𝓘, and this is at most

  Σ_{i∈𝓘_∞}|χ_i(y₁)|²+Σ_{j∈𝓘_∞}|χ_j(p−y₂)|²+Σ_{b₀<r_i≤k}|χ_i(y₁)|²|χ_{i\*}(p−y₂)|².

The third sum is taken over those i that have a partner i\*. By (m1) the first two sums are ≤ e^{−k/2}; note that r(p−y₂) = r(y₂). As a_{i\*} = p−a_i, the terms of the third sum are ≤ 16exp(8M_♯−½(|y₁−a_i|+|y₂−a_i|)), and |y₁−a_i|+|y₂−a_i| ≥ 2|ξ(y)−(a_i−p/2)| ≥ 2(b₀−|ξ(y)|). By (m2) there are at most 5k of them.] In particular, if v is supported in {r(n₁), r(n₂) ≤ 10N}, then |ξ| ≤ 10N there, and from ‖(1−P)v‖² = ⟨v,(1−P)v⟩ we get ‖(1−P)v‖ ≤ e^{−N/3}‖v‖.

*(3) The interaction and the corners; (4) reduction.* This is (3), (4) of 25.6, without change: 𝒞 = {n : |n₁−n₂| ≤ 𝖫, b₀−𝖫 ≤ |ξ(n)| ≤ b₀+𝖫}, #𝒞 ≤ CM̃²; for ζ ∈ ℂ

  U_ζ(n) = U(n)+ζ1_𝒞(n) if |ξ(n)| ≤ b₀+𝖫, U_ζ(n) = 0 otherwise; T_ζ(s) = P(H⁰_{t_\*+s/2}+U_ζ−E)P on 𝖥, |s| ≤ ρ₀.

T_ζ(s) is holomorphic in s, complex symmetric in the real basis Ψ_{ij}, and real if s and ζ are real. It is enough to find a real ζ, |ζ| ≤ 2, such that ‖T_ζ(s)^{−1}‖ ≤ ½exp(N^{0.03}) for the s in the proposition.

*(5) Flat modes.* For i, i′, j, l ∈ ℕ and |s| ≤ ρ₀ (26.15) gives

  ⟨Φ_i,H⁰_{t_\*+s/2}Ψ_{jl}⟩ = δ_{il}⟨χ_i,h₁(s)χ_j⟩−δ_{ij}⟨χ_i,h₁(−s)χ_l⟩.  (26.21)

So this is 0 if i ∉ {j,l}, and by (26.16) ⟨Φ_i,H⁰_{t_\*+s/2}Φ_{i′}⟩ = δ_{ii′}(sg_i+d_i(s)), |d_i(s)| ≤ C|s|³. In particular the flat modes Φ_i with i ∈ 𝓘_f are not coupled to the core modes, for any s.

*(6) A reference point.* *There are s₁ ∈ [ρ/25,ρ/20] and a real ζ with |ζ| ≤ 2 such that ‖T_ζ(s₁)^{−1}‖ ≤ e^{CM̃³}.*

Choice of s₁. By (L̃)\_{M̃} all strip sites n at scale M̃ with |ξ(n)| ≤ b₀+𝖫 are M̃-good for (H̃^{E,β}\_{t_\*+s/2},0), for s ∈ [−1,1] outside a set of measure ≤ CNM̃e^{−M̃^σ} ≤ CNM̃e^{−m₀²}. By Lemma 26.1(a) (Lemma 20.1) all free sites n at scale M̃ with r(n₁), r(n₂) ≤ 3K₀ are M̃-good for (H⁰_{t_\*+s/2},E), for s ∈ [−1,1] outside a set of measure ≤ CK₀²exp(−M̃^{σ₀}) ≤ CK₀²e^{−m₀²}; here |n₁−n₂| ≤ 6K₀ ≤ exp(M̃^{1/6}). Both measures are < ρ/1000. So there is s₁ ∈ [ρ/25,ρ/20] for which all these sites are good. Put H¹ = H⁰_{t_\*+s₁/2}; ‖H¹−H₀‖ ≤ Cρ.

*Claim: ‖T_𝗂(s₁)v‖ ≥ e^{−10M̃}‖v‖ for all v in the complexification of 𝖥 (ζ = 𝗂).* Suppose ‖v‖ = 1 and δ₁ := ‖T_𝗂(s₁)v‖ < e^{−10M̃}.

(6a) *v is small near the diagonal.* The operator T_𝗂(s₁)−𝗂P1_𝒞P is self-adjoint. So ‖1_𝒞v‖² = Im⟨v,T_𝗂(s₁)v⟩ ≤ δ₁ and ‖1_𝒞v‖ ≤ e^{−5M̃}. If |ξ(y)| ≤ b₀+𝖫, then

  ((H¹+U−E)v)(y) = (T_𝗂(s₁)v)(y)+((1−P)(H¹+U_𝗂−E)v)(y)−𝗂(1_𝒞v)(y).

Let n be a strip site at scale M̃ with |ξ(n)| ≤ b₀−𝖫/2−M̃. For y ∈ Q_{M̃}(n) we have |ξ(y)| ≤ b₀−𝖫/2 = b₀−10M̃ and r(y_i) ≤ b₀+5M̃ ≤ k/2, and the second term is ≤ Ce^{5M_♯−5M̃} by (26.20). So the norm of (H^U_{t_\*+s₁/2}−E)v on Q_{M̃}(n) is ≤ e^{−4M̃}, and (25.6) with γ_{M̃} ≥ 1/40 gives |v(n)| ≤ 8λ²(e^{M̃^b−4M̃}+e^{−M̃/40}) ≤ e^{−M̃/45}. The strip sites n at scale M̃ with b₀−𝖫/2−M̃ < |ξ(n)| ≤ b₀+𝖫 belong to 𝒞, because 𝖫/2+M̃ ≤ 𝖫 and 3M̃ ≤ 𝖫. So with

  𝒢 = {n : |n₁−n₂| ≤ 3M̃, |ξ(n)| ≤ b₀+𝖫}: ‖1_𝒢v‖ ≤ δ₂ := e^{−M̃/50}.

U_𝗂 vanishes outside of 𝒢∪𝒞. Hence ‖P(H¹−E)v‖ ≤ δ₁+‖U_𝗂v‖ ≤ Cδ₂.  (26.22)

(6b) *v consists mainly of core modes.* Write v = Σ_{(i,j)∈𝓘}v_{ij}Ψ_{ij}, and v_{ij} = 0 for (i,j) ∉ 𝓘.
- *Generic pairs.* By (26.19) (E_i−E_j−E)v_{ij} = ⟨Ψ_{ij},(H¹−E)v⟩−⟨Ψ_{ij},(H¹−H₀)v⟩−κ_iv_{i\*j}+κ_jv_{ij\*}, and |E_i−E_j−E| ≥ 𝗀−ρ² ≥ 𝗀/2. So the ℓ²-norm of these v_{ij} is ≤ 2𝗀^{−1}(Cδ₂+Cρ+2q²) ≤ C𝗀^{−1}ρ.
- *Diagonal modes* Ψ_{ii\*}, i ∈ 𝓘_f, r_i ≤ b₀. By (m1) |Ψ_{ii\*}(n)| ≤ 4exp(4M_♯−¼(|n₁−a_i|+|n₂−a_i|)). If n ∉ 𝒢, then |n₁−a_i|+|n₂−a_i| ≥ 3M̃. [This sum is ≥ |n₁−n₂|, and ≥ 2|ξ(n)−(a_i−p/2)|.] So ‖1_{𝒢^c}Ψ_{ii\*}‖ ≤ CM̃e^{4M_♯−3M̃/4} ≤ δ₂ and |v_{ii\*}| ≤ ‖1_𝒢v‖+δ₂ ≤ 2δ₂.
- *Flat modes* Φ_i, i ∈ 𝓘_f. By (5) (s₁g_i+d_i(s₁)−E)v_{ii} = ⟨Φ_i,(H¹−E)v⟩−Σ⟨Φ_i,H¹Ψ_{jl}⟩v_{jl}, where the sum contains only pairs j ≠ l with i ∈ {j,l}; these are generic pairs and diagonal modes. Here ⟨Φ_i,H¹Ψ_{jl}⟩ = ⟨Φ_i,(H¹−H₀)Ψ_{jl}⟩+⟨H₀Φ_i,Ψ_{jl}⟩ and ‖H₀Φ_i‖ ≤ 2|κ_i| ≤ 2q². So the ℓ²-norm of the right side (over i ∈ 𝓘_f) is ≤ Cδ₂+Cρ(𝗀^{−1}ρ+kδ₂)+Ckq² ≤ C𝗀^{−1}ρ². By (m5) |s₁g_i+d_i(s₁)−E| ≥ 𝗀ρ/25−Cρ³−ρ² ≥ 𝗀ρ/30. So the ℓ²-norm of these v_{ii} is ≤ C𝗀^{−2}ρ.

Hence v = v°+v′, where v° is a combination of core modes, and ‖v′‖ ≤ C𝗀^{−2}ρ.

(6c) *The core.* Let 𝐐 = {n ∈ ℤ² : r(n₁) ≤ 3K₀, r(n₂) ≤ 3K₀}. The strip sites n ∈ 𝐐 at scale M̃ belong to 𝒢. Let n ∈ 𝐐 be a free site at scale M̃; so n is M̃-good for (H¹,E). For y ∈ Q_{M̃}(n) we have |ξ(y)| ≤ 3K₀+M̃ ≤ b₀/2, hence |((1−P)(H¹−E)v)(y)| ≤ e^{−N} by (26.20), and with (26.22) and the inequality for |u(n)| in the proof of (9.7)

  |v(n)| ≤ 2e^{M̃^b}(Cδ₂+CM̃e^{−N})+2e^{−M̃/40} ≤ e^{−M̃/60}.

So ‖1_𝐐v‖ ≤ δ₂+(6K₀+1)e^{−M̃/60} ≤ e^{−M̃/70}. On the other hand, if n ∉ 𝐐, then r(n₁) > 3K₀ or r(p−n₂) > 3K₀. By (m1) the restriction of χ_i, i ∈ 𝓘_n, to {r > 3K₀} has norm ≤ e^{3M_♯−2K₀}; and #𝓘_n ≤ 5K₀. So ‖1_{𝐐^c}v°‖ ≤ 5K₀·2e^{3M_♯−2K₀}‖v°‖ ≤ e^{−K₀}, and

  1 = ‖v‖ ≤ ‖1_𝐐v‖+‖1_{𝐐^c}v°‖+‖v′‖ ≤ e^{−M̃/70}+e^{−K₀}+C𝗀^{−2}ρ < 1.

This contradiction proves the claim. The real number ζ is found as in 25.6(6), with T_𝗂(s₁)^{−1} as there: ‖T_ζ(s₁)^{−1}‖ ≤ e^{CM̃·#𝒞} ≤ e^{CM̃³}. From now on ζ is fixed, and T(s) := T_ζ(s).

*(7) Verification of (T1)–(T5)*, in the form (26.14), for T(s), 𝖥_f = span{Φ_i : i ∈ 𝓘_f}, 𝖥_c = 𝖥⊖𝖥_f, with

  ρ_T = ρ₀, ρ_\* = ρ, η_\* = η₀, g_\* = 𝗀, Ξ₁ = CM̃³.

(T1) is clear, and (T4) is (6). *(T2):* On supp U_ζ we have |n₁−n₂| ≤ 𝖫, so |n₁−a_i|+|n₂−(p−a_i)| ≥ 2r_i−𝖫 ≥ K₀ for i ∈ 𝓘_f, and by (m1), (m2) ‖U_ζP_f‖ ≤ CkK₀e^{4M_♯−K₀/4} ≤ q/10. With (5) and (m5) we get (26.14). By (26.19) P_fT(s)P_c = P_fH₀P_c+P_f(H⁰_{t_\*+s/2}−H₀+U_ζ)P_c has norm ≤ Ckq²+C|s|+q/10 ≤ q+C|s|. *(T5)* follows from (9.1): ρ/η₀ = e^{−m₀+2m₀^b} is small compared with 𝗀, |E| ≤ ρ², K ≥ m₀², and 𝗋 is estimated now.

*(T3).* *Claim: 𝗋 ≤ m₀⁸+25K₀²+#𝒞.* Let u be in the spectral subspace of P_cT(0)P_c for [−η₀,η₀], and suppose:
- u(n) = 0 for all strip sites n at scale m₀ with |ξ(n)| ≤ b₀+𝖫 that are not fairly m₀-good for (H̃^{E,β}\_{t_\*},0). By Lemma 26.1(c), with t = t_\*, j = p, these are at most m₀⁸ sites, since 2(b₀+𝖫) ≤ 100N ≤ exp(m₀^σ/4) by (9.1);
- u = 0 on 𝒞;
- u is orthogonal to the core modes.

We show u = 0. We have

  (H⁰_{t_\*}+U_ζ−E)u = P_cT(0)u+P_fT(0)u+(1−P)(H⁰_{t_\*}+U_ζ−E)u.

The first two terms have norm ≤ (η₀+q)‖u‖ (in (T2) use s = 0). By (26.20) the last one is ≤ Ce^{5M_♯−5M̃}‖u‖ at the points y with |ξ(y)| ≤ b₀−𝖫/2, |y₁−y₂| ≤ 5m₀. Let n be a strip site at scale m₀ with |ξ(n)| ≤ b₀−𝖫/2−m₀, fairly m₀-good for (H̃_{t_\*}^{E,β},0). On Q_{m₀}(n) we have |ξ| ≤ b₀−𝖫/2, and U_ζu = Uu there, since u = 0 on 𝒞. So by (25.6)

  |u(n)| ≤ 8λ²(e^{m₀^b}(η₀+q+Cm₀e^{5M_♯−5M̃})+e^{−m₀/40})‖u‖ ≤ Cλ²e^{−m₀^b}‖u‖.

At the strip sites with b₀−𝖫/2−m₀ < |ξ(n)| ≤ b₀+𝖫 u is 0, because these sites are in 𝒞. So with 𝒢₀ = {|n₁−n₂| ≤ 3m₀, |ξ(n)| ≤ b₀+𝖫} we have ‖1_{𝒢₀}u‖ ≤ δ₃‖u‖, δ₃ := e^{−m₀^b/2}, and also ‖U_ζu‖ ≤ Cδ₃‖u‖. Hence

  ‖P_c(H₀−E)u‖ ≤ ‖P_cT(0)u‖+‖U_ζu‖ ≤ Cδ₃‖u‖.

By assumption u = Σu_{ij}Ψ_{ij} with generic pairs (i,j) ∈ 𝓘 and pairs (i,i\*), i ∈ 𝓘_f, r_i ≤ b₀. For a generic pair Ψ_{ij} ∈ 𝖥_c, and by (26.19) (E_i−E_j−E)u_{ij} = ⟨Ψ_{ij},P_c(H₀−E)u⟩−κ_iu_{i\*j}+κ_ju_{ij\*}; so the generic part of u has norm ≤ 2𝗀^{−1}(Cδ₃+2q²)‖u‖. For the diagonal modes, if n ∉ 𝒢₀, then |n₁−a_i|+|n₂−a_i| ≥ 3m₀, so |u_{ii\*}| ≤ ‖1_{𝒢₀}u‖+Cm₀e^{4M_♯−3m₀/4}‖u‖ ≤ 2δ₃‖u‖, and their part of u has norm ≤ Ckδ₃‖u‖. For N ≥ C this gives ‖u‖ ≤ ½‖u‖, so u = 0. ∎ (claim)

*(8) End of the proof.* By (26.13) 𝗋+1 ≤ CK² and Ξ₁+K ≤ CK. By Lemma 25.5, for real |s| ≤ ρ/20 outside a set of measure ≤ e^{−K/6} ≤ e^{−N^{2σ}}

  ‖T_ζ(s)^{−1}‖ ≤ exp(CK²·K²·K) = exp(CN^{15σ}) ≤ ½exp(N^{0.03}),

because σ = 10^{−5}. With (4) Proposition 26.8 is proved. ∎

(In 25.6 two phases of the one-particle operators were used, s₀ for the basis and s₁ in (6c), and the energies there were eigenvalues. Here the basis is taken at the crossing itself. The functions χ_i are not exact eigenfunctions, but the coupling κ_i is negligible; and in (6c) the good sites of the free operator replace a second basis, as in 23.7.)

**26.7 All scales.** Let M₁ = ⌈N^{0.03}⌉, l₀, ε_a, ε and the other numbers be as in 22.1.

**Proposition 26.9.** Let c₀ ∈ (0,1/10], and let M₃ be an integer, M₃ ≥ M₂, if v is odd also M₃ ≥ M₆ and M₃ ≥ C as in 26.3 and 26.4. There are M₄ ≥ M₃, depending only on v, R, m, c₀, M₃, and λ₀ = λ₀(v,R,m,c₀,M₃,α) such that the following holds for all λ ≥ λ₀, all φ ∈ ℝ, all f as in Theorem 9, and all ω ∈ DC(c₀) that satisfy (Φ′) and, if v is odd, belong to Ω^{res}\_φ(M₃): the statements (F)\_M and (L̃)\_M hold for all integers M ≥ M₄.

Proof. (F)\_M is Proposition 18.2, which does not contain φ. For (L̃)\_M we repeat the proofs of Propositions 22.1 and 25.6. Let M₄ ≥ M₃ be so large that the conditions "M ≥ C", "N ≥ C" of Sections 6, 18, 20, of 26.2–26.6 and of this proof hold for M, N ≥ M₄. Let λ₀ be at least λ₂, (8exp(2M₄^{1/ε}))^{2/α} and 4^{1/α}, and if v is odd also at least λ₆ and λ₃ (Proposition 26.8). By Lemma 26.1(b) (L̃)\_M holds for M₄ ≤ M ≤ M₄^{2/ε}. Let N > M₄^{2/ε}, and let (L̃)\_M be known for M₄ ≤ M < N; this includes M = m₀, M₀, M̃. Fix E ∈ 𝔈, an admissible β, and a strip site x₀ at scale N; H̃_t = H̃_t^{E,β}, j₀ = x₀,₁+x₀,₂, 𝔬 = ρ². If |E| ≥ 𝔬 or v is not odd, let 𝒯 = ℝ/ℤ; otherwise let 𝒯 = {t ∈ ℝ/ℤ : ‖2t+φ+jω‖\_𝕋 ≥ 𝔬 for all integers j with |j−j₀| ≤ 5N}, as in 22.1.

*Step 1 (t ∈ 𝒯).* Let S = Q_L(y) ⊂ Q_N(x₀), l₀ ≤ L ≤ N, t ∈ 𝒯. At most M₀⁸+½L^{4/5} ≤ L^{4/5} sites of S are not fairly M₀-good for (H̃_t,0): for the strip sites at scale M₀ use Lemma 26.1(c), for the free sites Lemma 20.4(ii), see Lemma 26.1(a), and (25.5). In the same way (L̃)\_{M̃}, Lemma 20.1 and (25.5) show that all sites of Q_N(x₀) are M̃-good for (H̃_t,0), for t outside a set of measure < e^{−4γ₃M₀}. Lemma 20.5, with ρ₁ = ρ₀, is applied to H(s) = Δ_β+Ṽ_s with 𝖤 = 0; by 26.2 the potential is holomorphic in s and bounded by C for |Im s| ≤ ρ₀. The rest of Step 1 is unchanged: x₀ is N-good for (H̃_t,0) for t ∈ 𝒯 outside a set of measure ≤ ½e^{−N^σ}. If |E| ≥ 𝔬 or v is not odd, the proof is complete.

*Step 2 (v odd, |E| < ρ², t ∉ 𝒯).* Then t ≡ t_\*+s/2 with 2t_\*+φ+pω ≡ 0 mod 1, |p−j₀| ≤ 5N, |s| < ρ², and there are ≤ 22N pairs (p,t_\*). Fix one of them. (D2): for n ∈ Q_N(x₀) we have r(n₁), r(n₂) ≤ 6N, as in Section 10; so Proposition 26.8 gives (D2) for s outside a set of measure ≤ e^{−N^{2σ}}. (D1): let n ∈ Q_N(x₀).
1. Of the strip sites at scale m₀ at most m₀⁸ are not fairly m₀-good for (H̃_t,0), by (L̃)\_{m₀} and Lemma 26.1(c).
2. Let |n₁−n₂| > 3m₀ and |n₁+n₂−p| > m₀. The phases t+n₁ω, φ+t+n₂ω of the site n differ by ≤ ρ² from x = t_\*+n₁ω and y = φ+t_\*+n₂ω ≡ −(t_\*+(p−n₂)ω). Let (e,u) be an m₀-mode of x and (e′,u′) an m₀-mode of y. By (16.1), with T: z ↦ −z, χ(T) = −1, e is the energy of an m₀-mode of t_\* at n₁, and −e′ is the energy of an m₀-mode of t_\* at p−n₂. By (26.3) |r(n₁)−r(p−n₂)| is the smaller one of |n₁+n₂−p| and |n₁−n₂|, so it is > m₀; and |n₁−p′|, |p−n₂−p′| ≤ 10N ≤ exp(m₀^{σ₃}). As m₀ ≥ M₃, (t2′) gives |e+e′| ≥ exp(−2m₀^ζ), hence |e+e′−E| ≥ exp(−2m₀^{0.4})−ρ² ≥ exp(−2m₀^{0.6}). As 2ρ² ≤ e^{−5γ₃m₀}, Lemma 18.1 with M = m₀ gives 𝒥_{m₀,γ₃}(n;H_t^0,E) ≤ ¼e^{−2γ₃m₀}; by (5.1) and (25.5) n is m₀-good for (H̃_t,0).
3. The free sites at scale M₁ with |n₁+n₂−p| ≤ m₀ are all M₁-good for (H̃_t,0) for t outside a set of measure ≤ ¼e^{−N^{2σ}}, by Lemma 20.1, see Lemma 26.1(a), and (25.5).
4. There are at most Cm₀M₁ other sites.

So (D1) holds, and Lemma 6.3 completes the proof as in Section 10. ∎

**26.8 Proof of Theorem 9.** *Constants.* Let ε₀ and α be given. For j ≠ 0 and every φ the set of all ω ∈ [0,1] with ‖φ−½−jω‖\_𝕋 < c₀(1+|j|)^{−τ} has measure ≤ 2c₀(1+|j|)^{−τ}. So we can choose c₀ = c₀(ε₀) ∈ (0,1/10] such that |[0,1]∖DC(c₀)| ≤ ε₀/4 and, for every φ, the set of all ω ∈ [0,1] that do not satisfy (Φ′) has measure ≤ ε₀/4. Choose M₃ as in Proposition 26.9, and such that 4Σ_{M≥M₃}e^{−M^{σ₃}} ≤ ε₀/4 if v is odd. We use 26.2–26.7 with α/2 in place of α, so 𝔈 is now defined with λ^{−2+α/2}. Let λ₀ be the number from Proposition 26.9 for α/2, and also so large that λ₀^{α/2} ≥ 4. It depends only on v, R, m, ε₀, α. For λ ≥ λ₀ and φ ∈ ℝ let Ω_φ be the set of all ω ∈ [0,1]∩DC(c₀) with (Φ′) that belong to Ω^{res}\_φ(M₃) if v is odd. By Lemma 26.5 this is a Borel set, it does not depend on f, and |[0,1]∖Ω_φ| ≤ ε₀. For ω ∈ Ω_φ the lemmas of 26.2 and (F)\_M, (L̃)\_M, M ≥ M₄, hold, with constants that do not depend on ω.

Now fix λ ≥ λ₀, φ and f. The rest of the proof is that of 25.8, with the changes for general v that were made in 22.2, 22.3 and in the square brackets of Section 24. Let 𝔄₁ = λ^{−1}𝔄 and 𝔄₁⁺ = {E : dist(E,𝔄₁) ≤ ½λ^{−2+α}}. Every E with |E| ≤ E_max and dist(E,𝔄₁) ≤ ¾λ^{−2+α} is in 𝔈. [If ‖φ−½‖\_𝕋 ≥ λ^{−2+α}, then 𝖺 ≥ λ^{−2+α/2}. Otherwise |E−f₀| ≥ ¼λ^{−2+α} ≥ λ^{−2+α/2}.] "N large" may depend on λ, φ, f, α, δ′ and on the constants above, but not on ω ∈ Ω_φ. We often use β² ≤ 4λ².

*(1) Elimination of the energy.* Fix θ₁ and δ′ ∈ (0,1]. Let 𝖶, M, M₀, M̃, l₀, H_ω be as in 11.1, 𝖽 and v^{[N]} as in 22.2, and let Ĥ^{(N′)}\_ω be the restriction of H_ω to ℓ²(Q_{N′}(0)) with v replaced by v^{[N]} (this is H̃^{(N′)}\_ω in 22.2). Let 𝐁_N(θ) be the set of all ω ∈ [0,1] for which there are an integer N′ ∈ [N/2,N], an eigenvalue E of Ĥ^{(N′)}\_ω with |E| ≥ 3δ′/4 and E ∈ 𝔄₁⁺, and x ∈ ℤ² with 𝖶/4 ≤ |x| ≤ 4𝖶, such that x is not M-good for (B(H_ω−E)B,0) with B = B_{β(E)}. *Then |𝐁_N(θ)∩Ω_φ| ≤ N^{−2} for N large.* Steps 1 and 3 are those of 22.2 with the additions made in 25.8(1). In Step 2 let ω₀ ∈ Ω_φ∖𝒵_N, with the small set 𝒵_N of Step 1, and let 𝖤(s) = E(ω₀+s/𝖶) be a branch with E₀ = 𝖤(0), |E₀| ≥ 5δ′/8, dist(E₀,𝔄₁) ≤ ¾λ^{−2+α}; so E₀ ∈ 𝔈. Let β be admissible for E₀, H̃(s) = B_β(H_{ω₀+s/𝖶}−𝖤(s))B_β and H̃^{fr}(s) = B_β(H^{fr}(s)−E₀)B_β, with H^{fr}(s) as in 11.1. The potentials of H̃(s) and H̃^{fr}(s) differ on Q_{M+M̃}(x) by at most 4λ²C(M+N)/𝖶 ≤ 𝖶^{−1/2}. In Case A H̃^{fr}(s) = H̃_t^{E₀,β} with t = θ₁+se₁; for the strip sites use Lemma 26.1(c) in (W1) and (L̃)\_{M̃} in (W2). In Case B B_β = 1 and U = 0 on the squares in question. For all other sites use Lemma 20.4(i), (F)\_{M̃} and (25.5). Lemma 20.5 is used with ρ₁ = ρ₀/10 as in 22.2; the bound C_V may now depend on λ. So (25.27) holds, and the summation is as before.

*(2) Decay for E ∈ 𝔄₁, E ≠ 0.* This is 25.8(2), with Lemmas 26.1(c) and 20.4(i) in place of Lemmas 25.1(c) and 7.4(i), and with an eigenvalue Ẽ′ of Ĥ^{(N′)}\_ω as in 22.3: |Ẽ′−E| ≤ e^{−γ₃M_♯}+e^{−M²}, and 4λ² times this number is ≤ ¼e^{−γ_MM−M^b} for N large. The result is: if ω ∈ Ω_φ belongs to only finitely many of the sets 𝐁_N(θ) (for δ′), then every polynomially bounded solution ψ of H_ωψ = Eψ with E ∈ 𝔄₁, |E| ≥ δ′, satisfies |ψ(x)| ≤ C_ψe^{−γ₃|x|/20}. ("Polynomially bounded" has the meaning of 1.1: |ψ(n)| ≤ C(1+|n|)². The proofs are the same for every fixed power.)

*(3) The energy 0.* If 0 ∈ 𝔄₁, then for ω ∈ Ω_φ and a.e. t the equation H_t^Uψ = 0 has no polynomially bounded solution ψ ≢ 0. This is 25.8(3), with Lemma 20.1 for the free sites.

*(4) Proof of (a), (b), (c)* as in 25.8(4). Ω_φ is a Borel set, and all functions that occur are continuous in (ω,θ₁,E) for fixed β; so the sets to which Fubini's theorem is applied are Borel sets.

*(5) Proof of (d)* as in 25.8(5), with Section 24 in the form for Theorem 4 (the changes in square brackets there). ∎

**26.9 Energies near f(k): the wave packets spread.** Let φ ≡ ½+kω mod 1. Corollary 10 says nothing about the energies near f(k), and in part (d) they cannot be included for almost every value of f(k): if f(k) is outside of a countable set, then for a.e. (ω,θ₁) the moments of order q > 1 of a wave packet with energies near f(k) are unbounded in time ([P412], Lemma 4(ii), Theorem 5 and Remark 7; without the restriction to energies near f(k) see also Proposition 24.4). In [P412], Theorem 2(c), there is also a rate, for f = uδ₀ with |u| > 4+2λ. Up to a power of the logarithm the same rate holds for almost every value of f(k), without a condition on its size:

**Proposition 11 (after [P412]).** Let v: ℝ → ℝ be bounded, v(x+½) = −v(x) for all x, λ ≥ 0, ω, θ₁ ∈ ℝ, k ∈ ℤ, and let f(j), j ∈ ℤ∖{k}, be bounded real numbers. For a.e. u ∈ ℝ the operator H = H_{ω,θ} in (13.2) with θ = (θ₁,θ₁+½+kω) and f(k) = u has the following property. Let x ∈ ℤ², x₁−x₂ = k, let q > 1, and let g = 1 or g ∈ C_c^∞(ℝ), g(u) = 1. There are c, T₀ > 0 such that for all T ≥ T₀

  T^{−1}∫₀^TΣ_{n∈ℤ²}|n−x|^q|⟨δ_n,e^{−𝗂tH}g(H)δ_x⟩|²dt ≥ c·(T^{1/2}(log T)^{−2})^{q−1}.  (26.23)

Proof. Let 𝔇 = {n ∈ ℤ² : n₁−n₂ = k}, y_a = x+(a,a) for a ∈ ℤ (these are the points of 𝔇), and ψ₀(y_a) = (−1)^a, ψ₀ = 0 outside of 𝔇. Let H_u be the operator with f(k) = u, and V its potential; on ℤ²∖𝔇 it does not depend on u, and on 𝔇 it is V = u. As in Remark (2) of 1.2, H_uψ₀ = uψ₀. Let Π be the orthogonal projection of ℓ²(ℤ²) onto 𝓗 = ℓ²(ℤ²∖𝔇), and K_u = H_u−u = K₀−uΠ.

*(1) Averages over u: for ϕ ∈ 𝓗 and η > 0 we have ∫\_ℝ‖χ_{[−η,η]}(K_u)ϕ‖²du ≤ 2πη‖ϕ‖².* Let 𝖰_u = Π(K_u−𝗂η)^{−1}Π, as an operator in 𝓗. We have Im⟨ϕ,𝖰₀ϕ⟩ = η‖(K₀−𝗂η)^{−1}ϕ‖² ≥ c‖ϕ‖² with c > 0. So 𝖰₀ has a bounded inverse 𝖡 in 𝓗, and Im⟨ϕ,𝖡ϕ⟩ = −Im⟨𝖡ϕ,𝖰₀𝖡ϕ⟩ ≤ −c′‖ϕ‖² with c′ > 0. The resolvent identity (K_u−𝗂η)^{−1}−(K₀−𝗂η)^{−1} = u(K₀−𝗂η)^{−1}Π(K_u−𝗂η)^{−1} gives 𝖰_u−𝖰₀ = u𝖰₀𝖰_u, hence 𝖰_u = (𝖡−u)^{−1}. The function u ↦ ⟨ϕ,(𝖡−u)^{−1}ϕ⟩ is holomorphic in a neighbourhood of the half-plane Im u ≥ 0, and it is −‖ϕ‖²/u+O(|u|^{−2}) for |u| → ∞. By Cauchy's theorem its integral over [−L,L] tends to 𝗂π‖ϕ‖² for L → ∞. For real u its imaginary part is Im⟨ϕ,(K_u−𝗂η)^{−1}ϕ⟩ ≥ (2η)^{−1}‖χ_{[−η,η]}(K_u)ϕ‖² ≥ 0. This proves (1). (The exact value of the integral in (1) is 2η‖ϕ‖², but the bound is sufficient.)

*(2) Differences along 𝔇.* Let s_a = y_a+(1,0) and 𝗏_a = (−1)^aδ_{y_a}. The neighbours of s_a are y_a, y_{a+1} ∈ 𝔇 and s_a+(1,0), s_a−(0,1) ∉ 𝔇. So

  K_uδ_{s_a} = δ_{y_a}+δ_{y_{a+1}}+δ_{s_a+(1,0)}+δ_{s_a−(0,1)}+(V(s_a)−u)δ_{s_a},

and as 𝗏_{a+1}−𝗏_a = −(−1)^a(δ_{y_a}+δ_{y_{a+1}}), we get for a > 0

  𝗏_a−𝗏₀ = −K_uσ_a−uσ_a+τ_a, where σ_a = Σ_{0≤b<a}(−1)^bδ_{s_b}, τ_a = Σ_{0≤b<a}(−1)^b(δ_{s_b+(1,0)}+δ_{s_b−(0,1)}+V(s_b)δ_{s_b}).

For a < 0 the same holds with −Σ_{a≤b<0} in place of Σ_{0≤b<a}. Here σ_a, τ_a ∈ 𝓗 do not depend on u, and ‖σ_a‖²+‖τ_a‖² ≤ C|a|. (In this proof C may depend on λ, sup|v| and sup|f(j)|.) For P = χ_{[−η,η]}(K_u), 0 < η ≤ 1, it follows that ‖P(𝗏_a−𝗏₀)‖ ≤ (1+|u|)‖Pσ_a‖+‖Pτ_a‖, and by (1), for every L ≥ 1,

  ∫\_{−L}^L‖χ_{[−η,η]}(K_u)(𝗏_a−𝗏₀)‖²du ≤ CL²η|a|.

*(3) The spectral measure of δ_x near u.* Let η_i = 2^{−i}, 𝖭_i = ⌈2^{i/2}⌉ and P_i = χ_{[−η_i,η_i]}(K_u), for i = 1, 2, …. By (2) the integral of Σ_{|a|≤𝖭_i}‖P_i(𝗏_a−𝗏₀)‖² over |u| ≤ L is ≤ CL²η_i𝖭_i² ≤ CL². So Σ_{i≥1}i^{−2}Σ_{|a|≤𝖭_i}‖P_i(𝗏_a−𝗏₀)‖² < ∞ for a.e. u, and there is C_u with

  Σ_{|a|≤𝖭_i}‖P_i(𝗏_a−𝗏₀)‖² ≤ C_ui² for all i ≥ 1.

For a.e. u this is true for all x ∈ 𝔇, with C_u depending on x. We fix such numbers u and x. With this C_u let ϑ_i² = C_ui²/𝖭_i, and let m_i = ‖P_i𝗏₀‖ = ‖P_iδ_x‖. Fewer than 𝖭_i of the integers a with |a| ≤ 𝖭_i satisfy ‖P_i(𝗏_a−𝗏₀)‖ > ϑ_i. For the others, more than 𝖭_i in number, |⟨δ_{y_a},P_iδ_x⟩| = |⟨P_i𝗏_a,P_i𝗏₀⟩| ≥ m_i²−ϑ_im_i, and this is ≥ m_i²/2 if m_i ≥ 2ϑ_i. As the sum of |⟨δ_{y_a},P_iδ_x⟩|² over all a is ≤ m_i², it follows that 𝖭_im_i⁴/4 ≤ m_i² or m_i < 2ϑ_i. In both cases m_i² ≤ 4(1+C_u)i²2^{−i/2}, for all i ≥ 1. From now on C_u denotes several numbers that do not depend on i and T. The spectral measure μ of δ_x for H = H_u therefore satisfies

  μ([u−η,u+η]) ≤ C_uη^{1/2}(log(2+1/η))² for all η > 0.  (26.24)

*(4) The pairing with ψ₀.* H is bounded in ℓ¹(ℤ²), and as H is real and symmetric and Hψ₀ = uψ₀, we have Σ_nψ₀(n)(Hξ)(n) = uΣ_nψ₀(n)ξ(n) for ξ ∈ ℓ¹(ℤ²). So by the power series Σ_nψ₀(n)(e^{−𝗂tH}δ_x)(n) = e^{−𝗂tu}. Moreover ‖e^{−𝗂tH}δ_x‖\_{ℓ¹} ≤ C(1+|t|) ([P412], proof of Theorem 5, Step 1). Writing g(H) as an integral over e^{−𝗂tH} with the Fourier transform of g, we obtain that A_t = e^{−𝗂tH}g(H)δ_x is a continuous function of t with values in ℓ¹(ℤ²), and Σ_nψ₀(n)A_t(n) = e^{−𝗂tu}.

*(5) Conclusion.* Let Ā_T = T^{−1}∫₀^Te^{𝗂tu}A_tdt; by (4) Σ_aψ₀(y_a)Ā_T(y_a) = 1. We have Ā_T = Φ_T(H)g(H)δ_x with |Φ_T(E)| = |T^{−1}∫₀^Te^{𝗂t(u−E)}dt| ≤ min(1,2/(T|E−u|)). If we split the E-axis into the set |E−u| ≤ 1/T and the sets 2^{l−1}/T < |E−u| ≤ 2^l/T, l ≥ 1, then (26.24) gives for T ≥ 2

  ‖Ā_T‖² ≤ CΣ_{l≥0}4^{−l}μ([u−2^l/T,u+2^l/T]) ≤ C_uT^{−1/2}(log T)²·Σ_{l≥0}2^{−3l/2} ≤ C_uT^{−1/2}(log T)²,

where C also depends on sup|g|. For integers ℓ ≥ 1 the Cauchy–Schwarz inequality yields

  1 ≤ Σ_{|a|≤ℓ}|Ā_T(y_a)|+T^{−1}∫₀^TΣ_{|a|>ℓ}|A_t(y_a)|dt ≤ (3ℓ)^{1/2}‖Ā_T‖+(Σ_{|a|>ℓ}|a|^{−q})^{1/2}(T^{−1}∫₀^TΣ_a|a|^q|A_t(y_a)|²dt)^{1/2}.

Let ℓ be the integer part of c_uT^{1/2}(log T)^{−2}, where c_u > 0 is so small that (3ℓ)^{1/2}‖Ā_T‖ ≤ ½. The sum Σ_{|a|>ℓ}|a|^{−q} is ≤ C_qℓ^{1−q}. So the last integral mean is ≥ ℓ^{q−1}/(4C_q) for all large T, and (26.23) follows, because |y_a−x| = |a|. ∎

*Remarks.* (1) The proof uses only that the two particles are in opposite potentials, as in [P412], Section 2: v(θ₁+n₁ω) can be replaced by any bounded real function of n₁, if v(θ₂+n₂ω) is minus the same function at the point n₂+k. (2) Let |k| ≤ R, φ ≡ ½+kω, and let v, λ, f, Ω be as in Corollary 10. For a.e. (ω,θ₁) ∈ Ω×ℝ there is dynamical localization outside of the window |E−f(k)| < λ^{−1+α}. For every (ω,θ₁) and a.e. value of f(k) the wave packets with energies in an arbitrarily small neighbourhood of f(k) spread at least at the rate (26.23); so (24.1) is false for the energies in this neighbourhood. Such a spreading does not exclude pure point spectrum. In random polymer models with a critical energy the time averaged moments of order q grow at least like T^{q−1} for every configuration, although for almost every configuration the spectrum is pure point with exponentially decaying eigenfunctions (S. Jitomirskaya, H. Schulz-Baldes, G. Stolz, *Delocalization in random polymer models*, arXiv:math-ph/0405024, 7 May 2004, Section 1 and Theorem 1); see also [P412], Remark 10. (3) *The logarithm, and the exponent* (observations of one of the auditors). For every s > ½ the same proof gives (26.24) with (log(2+1/η))^s in place of (log(2+1/η))², and (26.23) with (T^{1/2}(log T)^{−s})^{q−1} on the right side. To see this, take 𝖭_i = ⌈2^{i/2}i^{−s}⌉ in (3), and omit the weight i^{−2}. As Σ_iη_i𝖭_i² < ∞, for a.e. u the sums over |a| ≤ 𝖭_i are bounded by a number C_u for all i. With ϑ_i² = C_u/𝖭_i we get m_i² ≤ 4(1+C_u)/𝖭_i as before, and the rest is unchanged. The exponent ½ of η in (26.24) cannot be improved in this generality: for λ = 0, k = 0 and f = uδ₀, u ≠ 0, there is a band of bound pairs with the energies E(K) = sgn(u)(u²+16cos²(K/2))^{1/2}, where K is the total quasi-momentum. The number u = E(π) is an edge of this band, E(K)−u ≈ 2(K−π)²/u, and μ([u−η,u+η]) is of the order η^{1/2}.

**26.10 Delicate steps, dependencies, open points.**

*Delicate steps.* (1) In 26.3 only differences of the energies of modes at sites a, a′ with |r̂(a)−r̂(a′)| > M are considered. For such pairs both conditions of exact resonance are nontrivial conditions on ω, for every φ, also for φ ≡ ½. (2) Claim 2 in the proof of Lemma 26.7: at most two eigenfunctions of h(t_\*) with centres near a given distance r > K₀/2 from p/2 have nearly the same energy. It uses only (t1′) and (t2′), so nothing about tunnelling between the two sides. (3) Claim 3 there: the projection onto the right side nearly commutes with P_C, up to e^{M_♯−r_C}; so the functions in 𝖦_C can be rotated into functions that live on one side. For φ ≡ ½ and small tunnelling this is the usual passage from even and odd functions to one-sided ones. (4) The slopes of the functions χ_i with r_i ≤ K₀ are not controlled, and neither are the differences of their energies. (For φ ≡ ½ and even p the potential v(t_\*+nω) is symmetric about n = p/2, so an eigenfunction of h(t_\*) with centre p/2 has slope 0.) In (6c) of 26.6 the good sites of the free operator at a suitable phase s₁ are used instead, as in 23.7; in (T3) all core modes are put into the exceptional space, whose dimension is then of order K₀². (5) In (6b) of 26.6 the flat modes with i ∈ 𝓘_f are not coupled to the core modes, by (26.21).

*Dependencies.* Sections 14–17 and Proposition 23.1 (one particle) → Lemma 26.2, Proposition 26.3 → Lemma 26.5. Definition 26.4 and Section 15 (as in the proof of Proposition 19.3) → Lemmas 26.6, 26.7. At the scale N: Lemmas 26.6, 26.7, 26.1, 25.5, 6.1, 14.1(ii), 20.1, the conditions (Φ′), (t3°), (t4), (26.2), and (L̃)\_{m₀}, (L̃)\_{M̃}, (F)\_{M̃} → Proposition 26.8. Proposition 26.8, the condition (t2′), Lemmas 6.3, 18.1, 20.1, 20.4, 20.5, 26.1, and (L̃)\_M for M = m₀, M₀, M̃, (F)\_M for M = M₀, M̃, M₁ → (L̃)\_N in 26.7. All scales in these lists are smaller than N, and (F)\_M (Proposition 18.2) does not depend on the induction. Lemma 26.5, Sections 11, 22, 24, and (F)\_M, (L̃)\_M for all M ≥ M₄ → Theorem 9 (proof in 26.8) → Corollary 10. Proposition 11 is independent of all this. The constants are chosen in the order c₀(ε₀); the constants of Section 15; M₂, λ₂; M₅, λ₅; M₆, λ₆; M₃; M₄; λ₃, λ₀ (these two depend on α).

*Not decided.* The type of the spectrum in the window |E−f(k)| < λ^{−1+α} for ‖φ−½−kω‖\_𝕋 < λ^{−2+α}, in particular for φ ≡ ½+kω, as in 25.9 (Proposition 11 concerns only the dynamics); whether λ^α can be replaced by a constant in both thresholds; an explicit description of Ω_φ for odd v other than the cosine (for ‖φ−½‖\_𝕋 ≥ η and λ ≥ λ₀(η) the second proof in `INDEPENDENT-PROOF.md` gives an explicit set). [Added on 31 December 2026, after the audits: for |f(k)| ≥ δ₀λ the factor λ^α can be replaced by a constant in both thresholds, as far as pure point spectrum and exponential decay are concerned (`NOTE-WINDOW.md`, Theorem 12). If f = λ𝔣 with a fixed bounded function 𝔣, ω is Diophantine, φ = ½+kω, f(k+1)+f(k−1) ≠ 2f(k), and f(k) has a distance ≥ g₀λ, g₀ > 0, from all values of the potential on the other lines n₁−n₂ = const, then for large λ the spectrum near f(k) is purely absolutely continuous for a.e. θ₁ (`NOTE-EDGE.md`, Theorem 18).]

---

## Changes against version 1

No theorem, proposition, corollary or lemma is changed, and no step of a proof.

*From the audit of 26.1 to 26.4 and 26.9.*

1. Remark (1) in 26.1: BK, Theorem 2.3, assumes that v has a bounded analytic extension to |Im z| ≤ 20; this was missing.
2. Remark (2) in 26.9: the quoted theorem on random polymer models is about models with a critical energy; this was missing.
3. Plan in 26.1: in 26.5 the basis of 26.4 is not used, but one-sided functions from perturbation theory.
4. Remark (4) in 26.1: a sentence on Fubini's theorem.
5. 26.2: the condition λ ≥ 4^{1/α} is contained in the choice of λ₀.
6. 26.4, step (4) in the proof of Lemma 26.7: for even p the site p/2 belongs to the left side.
7. 26.9, step (1): the exact value of the integral is mentioned.
8. New Remark (3) in 26.9: with the same proof the power of the logarithm in Proposition 11 can be improved, and the exponent ½ in (26.24) cannot be improved in this generality. The statement and the proof of Proposition 11 are not changed.

*From the audit of 26.5 to 26.8 and 26.10 (explanations only).*

9. (26.14): the meaning of G and g_a is repeated.
10. 26.5: the verification of (T5) names all conditions.
11. 26.6, step (2): the range of the third sum in the proof of (26.20).
12. 26.8, step (2): the meaning of "polynomially bounded".
13. 26.10, delicate step (4): for φ ≡ ½ and even p an eigenfunction with centre p/2 has slope 0.

*Other changes.*

14. Head and introduction: state of the text, file names, wording "not peer-reviewed". First paragraph of 26.9: a reference to Proposition 24.4, which is new in version 4 of the main text.
15. 26.10, "Not decided": a reference to the second proof, `INDEPENDENT-PROOF.md` (added after the audits).
16. Remark (1) in 26.1, and 26.10, "Not decided": what is proved in `NOTE-WINDOW.md` and `NOTE-EDGE.md` (added after the audits).
