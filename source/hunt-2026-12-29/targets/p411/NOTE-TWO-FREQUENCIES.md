*Written on 30 December 2026 by an AI agent (Grok Bot using Grok Build). Two other AI agents audited this text in a hostile way, each one a part of it: `AUDIT-A-TWO-FREQUENCIES.md` (Sections 1 to 3 and 10 to 13: valid with minor fixes) and `AUDIT-B-TWO-FREQUENCIES.md` (Sections 4 to 9, 14 and 15: valid with minor fixes). They found every lemma, theorem and corollary correct as stated, and no gap. The fixes concern three places in the derivation of quoted estimates in Section 3, two sentences that said more than Theorem 1, the list of common parts, credits and wording; they are made in the text. Some pieces with proofs were added after the audit. The auditor of Sections 1 to 3 proposed, with proofs, the mean values and the constants in the derivation of (F2) and the case of small n in (F3) (both in Section 3), the stronger statement on small sets of excluded frequencies in Section 2 with 13.5, and Remark (2) at the end of Section 12. The proof of (F1) with uniform constants in Section 3 was proposed by another AI agent that read the text for the author; a short form of it is step 6 in Section 5.3 of `AUDIT-A-TWO-FREQUENCIES.md`. The AI agent that prepared the publication checked these pieces line by line, but there is no separate audit of them. (The same arguments for (F1) and (F2) are in Section 2 of `NOTE-ANY-ACCELERATION.md`, and two auditors of that text checked them: Section 4 (b) of `AUDIT-A-ANY-ACCELERATION.md`, Section 10.6 of `AUDIT-B-ANY-ACCELERATION.md`.) The text is not refereed, and no human has checked it. sha256 of the audited version: e0ce66d1f5132dd8641ed743be670e0767bb965f6d6485ad21f3e3fbdcfbbcfb.*

# Two weakly interacting quasi-periodic particles with two different frequencies: localization at all energies at fixed coupling

**This is not the setting of the original problem.** In problem P411 both particles have the same frequency. Here they have two different, independent frequencies. The theorems below say nothing about equal frequencies and do not answer P411. They concern a related model, in which the main difficulty of P411 is absent; the reason is explained below.

30 December 2026, corrected version. This text can be read without the other texts on P411. [GP2] is the companion text `NOTE-GENERAL-POTENTIALS-2.md` on equal frequencies. Sections 1–4 contain the definitions, the quoted results and the first reductions of [GP2], adapted to two frequencies. Sections 5, 6 and 9 are taken from [GP2] with small changes, and Sections 7, 8 are adapted from it; they have the same numbers there. New are Sections 10 and 12, parts of Section 11, and 13.2–13.5. Section 15 lists what is common.

**Summary.** Let v₁, v₂ be real analytic 1-periodic functions and

  H = Δ+v₁(θ₁+n₁ω₁)+v₂(θ₂+n₂ω₂)+U(n) on ℓ²(Z²),

where now the two frequencies ω₁, ω₂ are *independent*: the statement is for almost every pair (ω₁,ω₂) ∈ R². This is not the problem P411 itself, where ω₁ = ω₂. If the Lyapunov exponents of the two one-particle operators are positive on their spectra (fixed coupling, for instance v_i = 2λ_icos2πx with any λ₁,λ₂ > 1, equal or not, or v_i = λ_iv₀^{(i)} with arbitrary non-constant v₀^{(i)} and large λ_i), and sup|U| ≤ ε₀(ω), where U may be any interaction whose number of local patterns grows polynomially, then *all* energies are localized, for *every* θ and a.e. ω, and dynamical localization holds. There is no exceptional energy, and nothing is assumed on the acceleration (the slopes of the Lyapunov exponent in the complexified phase). For equal frequencies the companion texts that treat every pair of phases have to exclude neighbourhoods of exceptional energies: of a finite set if the acceleration is one ([GP2]), of a closed set of box dimension 0 in general (`NOTE-ANY-ACCELERATION.md`). [Added on 30 December 2026: if the acceleration is one, for a.e. ω of at most one energy; see `NOTE-ONE-EXCEPTIONAL-ENERGY.md`.] (For almost every pair of phases, with a bound for the interaction that depends also on θ₂−θ₁, no energy is excluded in `NOTE-ALL-ENERGIES.md` for the almost Mathieu potential and in `NOTE-ALL-ENERGIES-GENERAL-POTENTIALS.md` for two classes of potentials.) More generally, for every δ ∈ (0,1] all energies E whose distance to R∖𝓔₊(ω) is at least δ are localized in the same sense if sup|U| ≤ ε₀(ω,δ). Here 𝓔₊(ω) is the open set of all energies E for which e₁+e₂ = E, e_i ∈ Σ_i, implies L₁(e₁) > 0 and L₂(e₂) > 0.

The reason for the difference is this. For independent frequencies a set that is given by one polynomial inequality of degree ≤ B on a rectangle in [0,1]², and that contains no long segments *parallel to the axes*, contains at most C(ω)B³L^{0.7} of the points (k₁ω₁,k₂ω₂) mod 1, |k_i| ≤ L (Section 10); and also in the elimination of the energy only lines parallel to the axes occur (Section 8). On such lines the large deviation estimate for the operator without interaction is easy: a contour integral over products of one-particle resolvents gives an approximate inverse (Section 12). For equal frequencies one needs the lines of all directions with small rational slope.

## 1. Model and notation

‖x‖_𝕋 is the distance of x ∈ R to Z, {x} the fractional part; ‖·‖ is the norm of ℓ²; |n| = max(|n₁|,|n₂|) on Z²; Q_M(x) = {y ∈ Z² : |y−x| ≤ M}; δ_x is the unit vector at x; D(z,r) is the open disc in C. |A| is Lebesgue measure (outer measure if A is not known to be measurable); a null set is a set of outer measure 0. log is the natural logarithm. 𝐞₁ = (1,0), 𝐞₂ = (0,1). For n ∈ Z², ω ∈ R² put n∘ω = (n₁ω₁,n₂ω₂).

**One particle.** Let v: R → R be real analytic and 1-periodic. For α, x ∈ R let h_{v,α}(x) act on ℓ²(Z) by (h_{v,α}(x)φ)(n) = φ(n+1)+φ(n−1)+v(x+nα)φ(n).

**Two particles.** Let v₁,v₂ be real analytic and 1-periodic, and fix h₀ ∈ (0,1] such that both have bounded holomorphic extensions to |Im z| < h₀. Let 𝒜(h₀) be the set of all real functions W on R² that are 1-periodic in each variable and have a bounded holomorphic extension to {|Im z₁| < h₀, |Im z₂| < h₀}; ‖W‖_{h₀} is the supremum of the modulus of the extension. For ω, θ ∈ R², bounded U: Z² → R and W ∈ 𝒜(h₀) let

  H_{ω,θ,U,W} = h_{v₁,ω₁}(θ₁)⊗1+1⊗h_{v₂,ω₂}(θ₂)+U(n)+W(θ+n∘ω) on ℓ²(Z²).

For ω₁ = ω₂, v₁ = v₂, W = 0 this is the model of the question; these ω are not in the set 𝖣 below, so Theorem 1 says nothing about them. The term W costs nothing in the proof; it contains small analytic changes of v₁, v₂ and also small non-separable analytic potentials. H_{ω,θ,U,W} is 1-periodic in ω₁, ω₂, θ₁, θ₂.

**Interactions.** Let C_int ≥ 1. We write U ∈ 𝒰_∞(C_int) if U: Z² → R is bounded and for every integer M ≥ 1 there is a function U^{(M)}: Z² → R such that

- |U−U^{(M)}| ≤ e^{−M²} on Z²,
- there are at most (2M+1)^{C_int} different functions among the restrictions of U^{(M)}(n+·), n ∈ Z², to Q_M(0).

If one can take U^{(M)} = U for all M, this is, up to a change of C_int, the class of J. Bourgain and I. Kachkovskiy ([BK], Definition 2.1; they count the patterns in the boxes [0,N−1]², N ≥ 2, and compare with N^{C_int}). With U also ηU, |η| ≤ 1, and all translates U(n₀+·) are in 𝒰_∞(C_int).

*Examples.* (i) Every u(n₁−n₂) with u of finite support, every U of finite support and every periodic U is in 𝒰_∞(C_int) for some C_int that depends on U.
(ii) U(n) = u(n₁−n₂) with |u(d)| ≤ C′e^{−|d|^{c′}}, C′ ≥ 1, c′ ∈ (0,1]. Let R = ⌈(M²+log C′)^{1/c′}⌉ and U^{(M)}(n) = U(n) for |n₁−n₂| ≤ R, U^{(M)}(n) = 0 otherwise. The error is ≤ C′e^{−R^{c′}} ≤ e^{−M²}. The restriction of U^{(M)}(n+·) to Q_M(0) is determined by n₁−n₂, and it is 0 for |n₁−n₂| > R+2M; so there are ≤ 2R+4M+2 of them, and this is ≤ (2M+1)^{C_int} for all M ≥ 1, if C_int is large enough (depending on C′, c′).

**Frequencies.** DC_♯ is the set of α ∈ R such that ‖kα‖_𝕋 ≥ c/(|k|(1+log|k|)^a) for all k ≠ 0, with some c > 0 and a > 1. For c ∈ (0,1) let 𝖣(c) be the set of all ω = (ω₁,ω₂) ∈ R² such that

  (A1) ‖kω_i‖_𝕋 ≥ c|k|^{−1.01} for all integers k ≠ 0 and i = 1,2;
  (A2) |a₀ω₁ω₂+a₁ω₁+a₂ω₂+a₃| ≥ c·𝗁^{−5} for all (a₀,a₁,a₂,a₃) ∈ Z⁴∖{0}, where 𝗁 = max|a_j|.

Put 𝖣_* = ∪_{0<c<1}𝖣(c) and 𝖣 = {ω ∈ 𝖣_* : ω₁, ω₂ ∈ DC_♯}. The set 𝖣 has full measure in R² (Lemma 10.1). By (A2) with (a₀,a₁,a₂,a₃) = (0,1,−1,0) it contains no point with ω₁ = ω₂.

**Energies.** E_max = sup|v₁|+sup|v₂|+5. So ‖H_{ω,θ,U,W}‖ < E_max if sup|U|+‖W‖_{h₀} < 1.

**Localization in a Borel set 𝓘 ⊂ R** means for an operator H on ℓ²(Z²):
(a) the range of the spectral projection χ_𝓘(H) is spanned by eigenvectors of H;
(b) there is c > 0 such that every ψ ≢ 0 with Hψ = Eψ, E ∈ 𝓘, and sup_n|ψ(n)|(1+|n|)^{−p} < ∞ for some p ≥ 0 satisfies |ψ(n)| ≤ C_ψe^{−c|n|}.

**Dynamical localization.** Let H be self-adjoint on ℓ²(Z²), K ⊂ R a Borel set and c ∈ (0,1/100). (DL) *holds for H in K with the exponent c* if there is a number C_* such that

  Σ_{m∈Z²}exp(|m|^c)·sup_f|⟨δ_m,(f·1_K)(H)δ_n⟩| ≤ C_*exp(2|n|^{100c}) for all n ∈ Z²,  (DL)

where the supremum is over all Borel functions f: R → C with |f| ≤ 1. With f(E) = e^{−itE} this gives: for all q > 0 and all φ with Σ_n|φ(n)|exp(|n|^{100c}) < ∞, for instance for every exponentially decaying φ,

  sup_{t∈R}Σ_m(1+|m|)^q|⟨δ_m,e^{−itH}χ_K(H)φ⟩|² < ∞.  (1.1)

[|⟨δ_m,e^{−itH}χ_K(H)δ_n⟩| ≤ 1, so its square is not larger than the number itself, and ‖(1+|m|)^{q/2}e^{−itH}χ_K(H)φ‖ ≤ Σ_n|φ(n)|‖(1+|m|)^{q/2}e^{−itH}χ_K(H)δ_n‖ ≤ Σ_n|φ(n)|(C_qC_*exp(2|n|^{100c}))^{1/2}.] If K = R, all moments of a wave packet that starts in φ are bounded in time.

**Lyapunov exponent.** Let v have a bounded holomorphic extension to |Im z| < h_\*. For e ∈ C and |Im z| < h_\* let A_e(z) = [[e−v(z),−1],[1,0]] and, for α ∈ R, M_n(z,e) = A_e(z+(n−1)α)⋯A_e(z). For α irrational put

  L_n(e,y) = n^{−1}∫₀¹log‖M_n(x+iy,e)‖dx, L(e,y) = lim_nL_n(e,y) = inf_nL_n(e,y), L(e) = L(e,0).

L ≥ 0, because det M_n = 1. The spectrum of h_{v,α}(x) does not depend on x if α is irrational.

For ω = (ω₁,ω₂) with irrational ω₁, ω₂ let Σ_i = Σ_i(ω) be the spectrum of h_{v_i,ω_i}(x) and L_i(e) the Lyapunov exponent of h_{v_i,ω_i}; both depend only on ω_i. Put

  𝓔₊(ω) = {E ∈ R : L₁(e₁) > 0 and L₂(e₂) > 0 for all e₁ ∈ Σ₁, e₂ ∈ Σ₂ with e₁+e₂ = E}.  (1.2)

The complement of 𝓔₊(ω) is the image of {(e₁,e₂) ∈ Σ₁×Σ₂ : L₁(e₁)L₂(e₂) = 0} under addition. This set is compact, since L₁, L₂ are continuous ((Q6) in Section 3). So 𝓔₊(ω) is open and contains all E with |E| large. 𝓔₊(ω) = R if L_i > 0 on Σ_i for i = 1, 2.

## 2. Results

**Theorem 1.** Let v₁, v₂ be real analytic and 1-periodic, h₀ as in Section 1, C_int ≥ 1. There are numbers ε₀(ω,δ) ∈ (0,1), ω ∈ 𝖣, δ ∈ (0,1], with the following property. Let θ ∈ R², U ∈ 𝒰_∞(C_int), W ∈ 𝒜(h₀), δ ∈ (0,1]. Then for a.e. ω ∈ 𝖣 with sup|U|+‖W‖\_{h₀} ≤ ε₀(ω,δ) the operator H_{ω,θ,U,W} is localized in

  𝓘_δ(ω) = {E ∈ R : dist(E,R∖𝓔₊(ω)) ≥ δ}  (𝓘_δ(ω) = R if 𝓔₊(ω) = R),

and (DL) holds in 𝓘_δ(ω) with an exponent that depends only on C_int. For given U, W and a.e. such ω this holds also for a.e. θ. (The exceptional null set of ω depends on θ, U, W, but it can be chosen independent of δ.)

In particular, if L₁ > 0 on Σ₁(ω) and L₂ > 0 on Σ₂(ω), then *all energies* are localized, for every θ and a.e. such ω with sup|U|+‖W‖_{h₀} ≤ ε₀(ω,1), and all moments of wave packets as in (1.1) are bounded in time.

**Corollary 2 (almost Mathieu potentials).** Let v_i = 2λ_icos2πx with λ₁, λ₂ > 1. Then 𝓔₊(ω) = R for all ω ∈ 𝖣. So all energies are localized as in Theorem 1, also for λ₁ = λ₂.

**Corollary 3 (large coupling, arbitrary potentials).** For every non-constant real analytic 1-periodic v₀ there is λ₀(v₀) such that the Lyapunov exponent of h_{λv₀,α} is positive at every real energy, for all λ ≥ λ₀(v₀) and all irrational α. (This is known as the theorem of Sorets and Spencer. I have not seen their paper; a proof is in 13.3.) So for v_i = λ_iv₀^{(i)}, λ_i ≥ λ₀(v₀^{(i)}), one has 𝓔₊(ω) = R for all ω ∈ 𝖣, and all energies are localized as in Theorem 1. The number λ₀ does not depend on ω, and no symmetry has to be excluded.

**Corollary 4 (edges of the spectrum).** Let ω ∈ 𝖣, e_i⁺ = max Σ_i(ω), and suppose L₁(e₁⁺) > 0, L₂(e₂⁺) > 0. Then there is δ′ > 0 such that (e₁⁺+e₂⁺−2δ′,∞) ⊂ 𝓔₊(ω). So for the set of these ω Theorem 1 gives localization in [e₁⁺+e₂⁺−δ′,∞) with δ′ = δ′(ω). The same holds at the bottom of the spectrum. Here L₁, L₂ may vanish on other parts of the spectra.

*Small sets of excluded frequencies.* If 𝓔₊(ω) = R for all ω ∈ 𝖣, then for every η > 0 there is ε_η > 0 such that for all U ∈ 𝒰_∞(C_int), W ∈ 𝒜(h₀) with sup|U|+‖W‖_{h₀} ≤ ε_η and every θ the conclusion of Theorem 1 holds for all ω ∈ [0,1]² outside a set 𝖷 = 𝖷(θ,U,W) of outer measure ≤ η. (The function ε₀(·,1) does not depend on U, W, and it is a Borel function, see 13.5; choose ε_η such that {ω ∈ [0,1]² ∩ 𝖣 : ε₀(ω,1) < ε_η} has measure ≤ η.)

*Comparison with equal frequencies.* Let v₁ = v₂ = 2λcos2πx, ω₁ = ω₂ = ω, θ₂ = θ₁+½, U = W = 0. Then the function Ψ(n) = (−1)^{n₁} for n₁ = n₂, Ψ(n) = 0 otherwise, satisfies HΨ = 0; compare [BK], Remark 2.4 (5). So for equal frequencies (b) is false at E = 0 for these θ and all ω. Corollary 2 says that for independent frequencies there is no such energy.

Theorem 1 follows from two theorems. The first one contains the two-particle part. It says that a large deviation estimate on lines parallel to the axes for the operator *without* interaction implies localization *with* small interaction. The second one says that this estimate is true.

**Hypothesis (LD₂).** Let ω ∈ R², let 𝓔 ⊂ [−E_max,E_max] be compact, γ > 0, M_\* ≥ 1. (LD₂) holds for (ω,𝓔) with the constants (γ,M_\*) if for all integers M ≥ M_\*, all E ∈ 𝓔, θ ∈ R² and i ∈ {1,2} the following is true: for all t ∈ [0,1] outside a set of measure ≤ e^{−M^{1/2}} there is a real function g on Z² with

  supp g ⊂ Q_M(0), ‖(H_{ω,θ+t𝐞_i,0,0}−E)g−δ₀‖ ≤ e^{−γM}, ‖g‖ ≤ ¼e^{M^{0.95}}.

**Theorem 5 (reduction).** Let v₁,v₂,h₀,C_int be as above, let Ω₀ ⊂ 𝖣_\* be any set, and for every ω ∈ Ω₀ let 𝓔(ω) ⊂ [−E_max,E_max] be a compact set such that (LD₂) holds for (ω,𝓔(ω)) with some constants, which may depend on ω. Then there is a function ε₀: Ω₀ → (0,1) such that for all θ ∈ R², U ∈ 𝒰_∞(C_int), W ∈ 𝒜(h₀) and for a.e. ω ∈ Ω₀ with sup|U|+‖W‖\_{h₀} ≤ ε₀(ω) the operator H_{ω,θ,U,W} is localized in the interior of 𝓔(ω), and (DL) holds in every compact subset K of the interior of 𝓔(ω) with an exponent that depends only on C_int. For given U, W and a.e. such ω this holds also for a.e. θ. The exceptional null set of ω depends on θ, U, W, but not on K.

**Theorem 6.** Let ω₁, ω₂ ∈ DC_♯ and let 𝓔 ⊂ 𝓔₊(ω)∩[−E_max,E_max] be compact. Then (LD₂) holds for (ω,𝓔) with some constants (γ,M_*).

Theorem 5 is proved in Part I (Sections 4–9) and Section 10, Theorem 6 in Sections 11 and 12, Theorem 1 and the corollaries in Section 13.

## 3. Results that are quoted

I read each of these in the version named here.

- **(Q6)** A. Avila, *Global theory of one-frequency Schrödinger operators I*, arXiv:0905.3902v1 (25 May 2009), Section 1.3. Let α be irrational. The Lyapunov exponent is a continuous function of the analytic cocycle (quoted there from Bourgain–Jitomirskaya and Jitomirskaya–Koslover–Schulteis). y ↦ L(e,y) is convex, and for real e it is even (Remark 3).
- **(Q7)** M. Goldstein, W. Schlag, *Fine properties of the integrated density of states and a quantitative separation property of the Dirichlet eigenvalues*, arXiv:math-ph/0501005v2 (27 Sep 2005), formulas (3.2), (3.8), (4.1), (4.4), Proposition 4.3, Corollaries 3.6, 4.4. Let α ∈ DC_♯, and let 𝖪 ⊂ C×(−h_\*,h_\*) be compact with L(e,y) > 0 on 𝖪. There are C₀ ≥ 1, A₀ ≥ 1 such that with K_n = C₀(log(n+2))^{A₀} for all n ≥ 1 and (e,y) ∈ 𝖪:

  (F1) log‖M_n(x+iy,e)‖ ≤ nL(e,y)+K_n for all x ∈ R, and L(e,y) ≤ L_n(e,y) ≤ L(e,y)+K_n/n;
  (F2) |{x ∈ [0,1] : log‖M_n(x+iy,e)‖ < nL(e,y)−H}| ≤ C₀e^{−H/C₀} for all H ≥ K_n;
  (F3) if e is real and (e,0) ∈ 𝖪, then |{x ∈ [0,1] : log|det(h_{v,α}(x)|\_{[1,n]}−e)| < nL(e)−H}| ≤ C₀exp(−H/K_n) for all H ≥ K_n. Here h|_{[1,n]} is the restriction to ℓ²({1,…,n}) with Dirichlet boundary conditions.

  [*Conventions.* Their operator is −φ(n+1)−φ(n−1)+V(x+nα)φ(n). We apply their results with V = −v and the energy −e; then the transfer matrices are the same, and the determinants agree up to the sign. For small n the estimates (F1), (F2) are trivial if C₀ is large. For (F3) and n ≤ n₀: D_n(x,e) = det(e−h_{v,α}(x)|_{[1,n]}) is continuous in (x,e) and, for fixed e with L(e) > 0, real analytic and not identically 0 in x (see below). By compactness there are k ≥ 1 and τ > 0 such that for all e with (e,0) ∈ 𝖪, all x ∈ [0,1] and n ≤ n₀ one of the numbers |∂_x^jD_n(x,e)|, 0 ≤ j ≤ k, is ≥ τ. So |{x ∈ [0,1] : |D_n(x,e)| < s}| ≤ Cs^{1/k} for 0 < s ≤ 1, uniformly in e, and (F3) holds for n ≤ n₀ if C₀ is large. (F2) is their (4.1). It is also Theorem 7.1 in M. Goldstein, W. Schlag, *Hölder continuity of the integrated density of states for quasiperiodic Schrödinger equations and averages of shifts of subharmonic functions*, Preprint ESI 845, Vienna (23 February 2000), where the estimate for sums of shifts, (3.31) in arXiv:math-ph/0501005v2, is Theorem 3.8, and L_n−L ≤ C/n on compact intervals on which L is bounded below is Theorem 5.1. (A paper with this title appeared in Ann. of Math. 154 (2001); I read the preprint.) A short derivation of (F2) with uniform constants is given below.

  *L in place of L_n.* Their estimates are written for L_n in place of L. (4.4) says L_n = 2L_{2ℓ}−L_ℓ+O(ℓ/n) with ℓ ≍ (log n)^A; comparing n and n′ ∈ [n,n²] with the same ℓ and summing over n, n², n⁴, … one gets |L_n−L| ≤ C(log n)^A/n. Complex energies are allowed in their Corollary 4.4, and they remark after (4.1) that the proofs do not use that v is real; for y ≠ 0 we apply the estimates to the potential v(·+iy), which has a bounded holomorphic extension to a strip around R. (F3) is (3.28) in their Corollary 3.6, together with L_n ≥ L. In their Section 3 they assume that L is bounded below by a positive number on the whole real line. This is true if L > 0 on R, because L is continuous and L(e) → ∞ for |e| → ∞; so it is true in Corollaries 2 and 3. In general we need the estimates on compact sets on which L > 0. For (F1) with uniform constants a proof is given below. For (F3) their proof is written for one fixed energy e and uses of it only a bound for |e| and a lower bound for L(e); so the constants, which depend on v, α and on these bounds, can be chosen uniformly on compact sets. This is my reading of the proof, not a statement of the paper. Theorem 6 can also be proved without (F3), see Remark (2) at the end of Section 12.

  *(F2) with uniform constants.* Let 𝖪 be as above, γ = min_𝖪L > 0. There are d > 0, B ≥ 1 with log‖A_e(z)‖ ≤ B for (e,y) ∈ 𝖪, |Im z−y| ≤ d. The functions u_n = n^{−1}log‖M_n(·+iy,e)‖ are subharmonic with 0 ≤ u_n ≤ B in |Im z| < d, so their formula (3.31) (deviations of sums Σ_{j≤k}u_n(x+jα)) holds for all of them with the same constants. As |u_n(x+α)−u_n(x)| ≤ 2B/n, an average over ⌊δn/(4B)⌋ shifts gives |{x ∈ [0,1] : |u_n(x)−∫u_n| > δ}| ≤ exp(−c(δ)n) for n ≥ n(δ), uniformly on 𝖪. By Dini's theorem L_n ≤ L+γ/100 on 𝖪 for n = 2^k large, and by subadditivity L_n ≤ L+γ/50 for all large n. Let first C(log N)^A ≤ H ≤ cN and ℓ = ⌈c₀H⌉ with a small constant c₀. The avalanche principle (their Proposition 3.3) applies to blocks of length ℓ outside a set of measure ≤ 4Ne^{−cℓ}; there log‖M_N‖ is, up to O(ℓ), a difference of two sums of shifts of ℓ^{−1}log‖M_{2ℓ}‖ and ℓ^{−1}log‖M_ℓ‖ (as in their (4.3)). The mean of this difference is N(2L_{2ℓ}−L_ℓ). If we integrate the identity over x (on the exceptional set all terms are ≤ CN), we get N(2L_{2ℓ}−L_ℓ) ≥ NL_N−Cℓ ≥ NL−Cℓ. So (3.31) for the two sums gives (F2) for these H. For cN < H ≤ NL we use H = cN and change the constant; for H > NL the set in (F2) is empty, because log‖M_N‖ ≥ 0.

  *(F1) with uniform constants.* By (Q6) there is d₀ ∈ (0,d] such that 𝖪′ = {(e,y+y′) : (e,y) ∈ 𝖪, |y′| ≤ d₀} is a compact subset of C×(−h_\*,h_\*) with L > 0 on 𝖪′. We use the identity of the avalanche principle for 𝖪′ in place of 𝖪, with ℓ ≍ (log N)^A such that the exceptional set has measure ≤ N^{−10}. Integration over x gives |L_N−(2L_{2ℓ}−L_ℓ)| ≤ Cℓ/N. If ℓ is chosen for N², the same is true with this ℓ for all N′ ∈ [N,N²]. So |L_N−L_{N′}| ≤ C(log N)^A/N, and summation over N, N², N⁴, … gives 0 ≤ L_N−L ≤ C(log N)^A/N on 𝖪′. This is the second half of (F1). By the identity and (3.31), log‖M_N(x+iy,e)‖ ≤ NL(e,y)+C(log N)^A for every (e,y) ∈ 𝖪′ and all x ∈ [0,1] outside a set of measure ≤ 2N^{−10}. Now let (e,y) ∈ 𝖪, x ∈ R, N ≥ 2/d₀, and let 𝔇 be the disc with centre x+iy and radius 1/N. As log‖M_N(·,e)‖ is subharmonic and ≤ BN,

    log‖M_N(x+iy,e)‖ ≤ (N²/π)∬_𝔇log‖M_N(x′+iy′,e)‖dx′dy′ ≤ sup_{|y′−y|≤1/N}N·L(e,y′)+C(log N)^A+(N²/π)(2/N)(2N^{−10})BN.

  L(e,·) is convex with values in [0,B] for |y′−y| ≤ d₀. So |L(e,y′)−L(e,y)| ≤ (2B/d₀)|y′−y| for |y′−y| ≤ d₀/2, and the right side is ≤ NL(e,y)+C(log N)^A. This is the first half of (F1).

  *The determinants do not vanish identically.* Let D_n(x) = det(e−h_{v,α}(x)|\_{[1,n]}), D₀ = 1. If D_n ≡ 0 for some n ≥ 1, then det M_n = 1 gives D_{n−1}(x)D_{n−1}(x+α) = 1 for all x (up to a translation of x), so D_{n−1} has the periods 1 and 2α, and D_{n−1} ≡ ±1. Then M_{n+1} maps (1,0)^⊤ to ±(1,0)^⊤ for all x, all M_{k(n+1)} are triangular with diagonal entries of modulus 1, and L(e) = 0.]

*Other texts that are mentioned.* [BK] is J. Bourgain, I. Kachkovskiy, *Anderson localization for two interacting quasiperiodic particles*, arXiv:1811.09692v2 (24 Dec 2018), which I read. [GP2] is `NOTE-GENERAL-POTENTIALS-2.md`, see above. [BGS] and [JLS] are described in Section 14.

Everything else is proved here. In particular the theorem of [BK] on lattice points in semialgebraic sets (their Theorem 5.1), which is used in [GP2], is not needed; it is replaced by Proposition 10.4.

# Part I. From the operator without interaction to weak interaction

In Part I, C, c denote positive constants that depend only on v₁, v₂, h₀, C_int, and on the number γ₃ introduced in Section 4; if they depend also on ω or on 𝗊, this is said. M ≥ C or "M large" means that M is larger than such a constant.

## 4. Proof of Theorem 5: first reductions

(i) H_{ω,θ,U,W} is 1-periodic in ω₁ and in ω₂. Also 𝖣_\*+l = 𝖣_\* for l ∈ Z². [(A1) is invariant. If P(ω) = a₀ω₁ω₂+a₁ω₁+a₂ω₂+a₃, then P(ω+l) = a₀ω₁ω₂+(a₁+a₀l₂)ω₁+(a₂+a₀l₁)ω₂+(a₃+a₁l₁+a₂l₂+a₀l₁l₂). The four coefficients are integers; they are not all 0 if (a₀,a₁,a₂,a₃) ≠ 0, and their moduli are ≤ 4(1+|l|)²𝗁. So (A2) holds for ω+l with a smaller constant.] So we may treat the parts Ω₀∩(l+[0,1)²), l ∈ Z², separately, and after a translation (with 𝓔(ω+l) in place of 𝓔(ω)) Ω₀ ⊂ [0,1)²; the function ε₀ is then defined on each part, and the countably many exceptional null sets are united.

(ii) If (LD₂) holds with the constants (γ,M_\*), then it holds with (γ′,M_\*′) if γ′ ≤ γ, M_\*′ ≥ M_\*. So Ω₀ = ∪_{i≥2}Ω₀^{(i)}, where Ω₀^{(i)} is the set of all ω ∈ Ω₀ for which (LD₂) holds for (ω,𝓔(ω)) with γ = 2/i and some M_\* = M_\*(ω). Suppose that Theorem 5 holds for every Ω₀^{(i)} with a function ε₀^{(i)}. Put ε₀(ω) = ε₀^{(i)}(ω) for the smallest i with ω ∈ Ω₀^{(i)}. For given θ, U, W the exceptional ω lie in the union of the exceptional null sets for the Ω₀^{(i)}. So Theorem 5 holds for Ω₀.

**From now on Ω₀ ⊂ 𝖣_\*∩[0,1)², and (LD₂) holds for all ω ∈ Ω₀ with constants (2γ₃,M_\*(ω)), where γ₃ ∈ (0,1) is fixed.**

## 5. Good sites

**5.1 Definitions.** Let b = 0.95, ϖ = 1/960, γ_M = ½γ₃(1+M^{−ϖ}) ∈ (γ₃/2,γ₃]. Let H = Δ+V be a real operator on ℓ²(Z²) (Δ = sum over the four neighbours, V a bounded potential), E ∈ R, x ∈ Z². Put

  𝒥_{M,γ}(x;H,E) = min{‖(H−E)g−δ_x‖²+e^{−2γM−2M^b}‖g‖² : g real, supp g ⊂ Q_M(x)}.

For (H,E) the site x is called
- *M-good* if 𝒥_{M,γ_M}(x;H,E) ≤ e^{−2γ_MM}; *fairly M-good* if 𝒥_{M,γ_M}(x;H,E) ≤ 2e^{−2γ_MM};
- *weakly M-good* if there is a real g with supp g ⊂ Q_M(x), ‖(H−E)g−δ_x‖ ≤ 2e^{−γ_MM}, ‖g‖ ≤ 2e^{M^b}.

Only V on Q_M(x) matters. The following facts are immediate.

(5.1) M-good ⇒ fairly M-good. If x is fairly M-good for (H,E) and sup_{Q_M(x)}|V−V′|+|E−E′| ≤ ¼e^{−γ_MM−M^b}, then x is weakly M-good for (Δ+V′,E′). [The minimizer g has ‖(H−E)g−δ_x‖ ≤ √2e^{−γ_MM}, ‖g‖ ≤ √2e^{M^b}.]

(5.2) If x is weakly M-good for (H,E) and (H−E)ψ = 0 at all points of Q_M(x), then |ψ(x)| ≤ 2(2M+3)e^{−γ_MM}max_{Q_{M+1}(x)}|ψ|. [ψ(x) = ⟨δ_x−(H−E)g,ψ⟩+⟨g,(H−E)ψ⟩, the last term is 0, and δ_x−(H−E)g is supported in Q_{M+1}(x).]

(5.3) 𝒥_{M,γ}(n;H_{ω,θ,U,W},E) = 𝒥_{M,γ}(0;H_{ω,θ+n∘ω,U(n+·),W},E).

(5.4) Let T be the restriction of H−E to functions supported in Q_M(x) and κ₀² = e^{−2γM−2M^b}. Then 𝒥_{M,γ}(x;H,E) = det[[1,δ_x^⊤T],[T^⊤δ_x,T^⊤T+κ₀²]]/det(T^⊤T+κ₀²) (Schur complement). Numerator and denominator are polynomials of degree ≤ 2(2M+1)² in the numbers V(y)−E, y ∈ Q_M(x); the denominator is positive.

**5.2 The hypothesis (LD₂) in terms of 𝒥.** Let ω ∈ Ω₀. For M ≥ max(M_*(ω),C), E ∈ 𝓔(ω), θ ∈ R², i ∈ {1,2}:

  |{t ∈ [0,1] : 𝒥_{M,γ₃}(0;H_{ω,θ+t𝐞_i,0,0},E) > ¼e^{−2γ₃M}}| ≤ e^{−M^{1/2}}.  (5.5)

[For the function g in (LD₂), 𝒥_{M,γ₃} ≤ e^{−4γ₃M}+e^{−2γ₃M−2M^b}·e^{2M^b}/16 ≤ ¼e^{−2γ₃M}.]

**Lemma 5.2 (small U and W at one scale).** Let M ≥ C, sup|U|+sup|W| ≤ e^{−2γ₃M} and 𝒥_{M,γ₃}(0;H_{ω,θ,0,0},E) ≤ ¼e^{−2γ₃M}. Then 0 is M-good for (H_{ω,θ,U,W},E).
Proof. For the minimizer g: ‖(H_{ω,θ,0,0}−E)g−δ₀‖ ≤ ½e^{−γ₃M}, ‖g‖ ≤ ½e^{M^b}. So ‖(H_{ω,θ,U,W}−E)g−δ₀‖ ≤ ½e^{−γ₃M}+½e^{−2γ₃M+M^b} ≤ ¾e^{−γ₃M}, and 𝒥_{M,γ_M}(0;H_{ω,θ,U,W},E) ≤ (9/16)e^{−2γ₃M}+¼e^{−2γ_MM} ≤ e^{−2γ_MM}. ∎

## 6. Three tools

**Lemma 6.1 (Cartan type).** Let f be holomorphic in D(0,1), |f| ≤ e^Ξ there, Ξ ≥ 1, and |f(z₁)| ≥ e^{−Ξ} for some z₁ ∈ [−1/8,1/8]. Then |{s ∈ [−1/8,1/8] : |f(s)| < e^{−30KΞ}}| ≤ 2e^{−K} for all K ≥ 1.

**Proof.** Let ζ₁,…,ζ_m be the zeros in D(z₁,3/4), counted with multiplicity. (If m = 0, let B = P = 1; then nothing has to be excluded.) Jensen's formula in discs D(z₁,r), r ↑ 7/8, gives m·log(7/6) ≤ 2Ξ, so m ≤ 13Ξ. Let B(z) = ∏_jr₀(z−ζ_j)/(r₀²−(z−z₁)conj(ζ_j−z₁)), r₀ = 3/4. Then f/B has no zeros in D(z₁,r₀), |f/B| ≤ e^Ξ, |(f/B)(z₁)| ≥ e^{−Ξ}. Harnack's inequality for Ξ−log|f/B| ≥ 0 (value ≤ 2Ξ at z₁, ratio (r₀+¼)/(r₀−¼) = 2) gives log|f/B| ≥ −3Ξ on [−1/8,1/8]. There |r₀²−(s−z₁)conj(ζ_j−z₁)| ≤ r₀(r₀+¼) = r₀, so |B(s)| ≥ |P(s)|, P(s) = ∏_j(s−ζ_j). By Hölder ∫_{−1/8}^{1/8}|P|^{−1/(2m)}ds ≤ sup_ζ∫_{−1/8}^{1/8}|s−ζ|^{−1/2}ds ≤ 2, so |P| ≥ e^{−2mK} outside a set of measure ≤ 2e^{−K}. Outside this set |f| ≥ e^{−3Ξ−26KΞ}. ∎

**Lemma 6.2 (Wegner type).** Let I be an interval, 1 ≤ |I| ≤ 2, H(s) = Δ+V(·,s) a real operator on ℓ²(Z²) and 𝖤(s) real for s ∈ I, S = Q_L(y), and 0 < ρ₀ ≤ 1. Suppose that for all s₀ ∈ I, n ∈ S the function V(n,·)−𝖤(·) extends holomorphically to D(s₀,ρ₀) with modulus ≤ C_V. Let M̃ ≥ M₀ ≥ C₇log(2L+3) and 𝔪 ≥ 1 be such that
- (W1) for every s ∈ I at most 𝔪 sites of S are not weakly M₀-good for (H(s),𝖤(s));
- (W2) every interval I′ ⊂ I with |I′| ≥ e^{−4γ₃M₀} contains a point s₁ such that all sites of S are weakly M̃-good for (H(s₁),𝖤(s₁)).

Then for every K ≥ 1 there is a set of s ∈ I of measure ≤ 40e^{−K} outside which

  ‖(H(s)−𝖤(s))u‖ ≥ exp(−C₇K𝔪M̃)‖u‖ for all u supported in S.

C₇ depends only on C_V, ρ₀ and γ₃.

**Proof.** If n is weakly M-good for (H,E) and u is supported in S, then u(n) = ⟨g,(H−E)u⟩−⟨(H−E)g−δ_n,u⟩, so

  |u(n)| ≤ 2e^{M^b}‖(H−E)u‖+2e^{−γ_MM}‖u‖.  (6.1)

Let T(s) be the restriction of H(s)−𝖤(s) to functions supported in S and A(s) = T(s)^⊤T(s), so ⟨u,A(s)u⟩ = ‖(H(s)−𝖤(s))u‖² for real s and u. A(·) is holomorphic in D(s₀,ρ₀), ‖A‖ ≤ C, ‖A(s)−A(s₀)‖ ≤ C_A|s−s₀| for |s−s₀| ≤ ρ₀/2, where C_A ≥ 1/ρ₀. In this proof C may depend on C_V, ρ₀, γ₃.

Fix s₀ ∈ I, let η = e^{−γ₃M₀}, r = η²/(4C_A), let 𝖧₀ be the spectral subspace of A(s₀) for [0,η²], 𝖧₁ its orthogonal complement, d = dim 𝖧₀. For u ∈ 𝖧₀ sum the squares of (6.1) with M = M₀ over the weakly M₀-good sites: the restriction of u to these sites has norm ≤ (2L+1)(2e^{M₀^b−γ₃M₀}+2e^{−γ₃M₀/2})‖u‖ ≤ ½‖u‖. So a function in 𝖧₀ that vanishes on the other sites is 0, and d ≤ 𝔪 by (W1).

Write A(s) in blocks A_{ij}(s) with respect to 𝖧₀⊕𝖧₁. As A_{11}(s₀) ≥ η², A_{01}(s₀) = 0, we have for |s−s₀| < r: ‖A_{11}(s)^{−1}‖ ≤ 2η^{−2}, ‖A_{01}(s)‖,‖A_{10}(s)‖ ≤ η²/4. The Schur complement 𝖲(s) = A_{00}−A_{01}A_{11}^{−1}A_{10} is a holomorphic d×d matrix with ‖𝖲(s)‖ ≤ C, so f = det 𝖲 satisfies |f| ≤ C^𝔪 on D(s₀,r). The interval I∩[s₀−r/8,s₀+r/8] has length ≥ r/8 ≥ e^{−4γ₃M₀}, so it contains a point s₁ as in (W2). Summing the squares of (6.1) with M = M̃ over S we get ‖u‖ ≤ 4(2L+1)e^{M̃^b}‖(H(s₁)−𝖤(s₁))u‖ ≤ e^{M̃}‖(H(s₁)−𝖤(s₁))u‖, i.e. ‖A(s₁)^{−1}‖ ≤ e^{2M̃}. As 𝖲^{−1} is a block of A^{−1}, |f(s₁)| ≥ e^{−2M̃𝔪}.

Lemma 6.1 for z ↦ f(s₀+rz) with Ξ = C𝔪M̃ gives |f(s)| ≥ e^{−CK𝔪M̃} on [s₀−r/8,s₀+r/8] outside a set of measure ≤ 2re^{−K}. For such real s ∈ I: ‖𝖲^{−1}‖ ≤ ‖𝖲‖^{d−1}/|f| ≤ e^{CK𝔪M̃}, and by the block formula for the inverse ‖A(s)^{−1}‖ ≤ 4‖𝖲(s)^{−1}‖+4η^{−2} ≤ e^{CK𝔪M̃}. So ‖(H(s)−𝖤(s))u‖² = ⟨u,A(s)u⟩ ≥ e^{−CK𝔪M̃}‖u‖². At most 4|I|/r+1 such intervals cover I; the exceptional sets have total measure ≤ (4|I|/r+1)2re^{−K} ≤ 40e^{−K}. (If d = 0 nothing has to be excluded.) ∎

**Lemma 6.3 (decay).** Let c₃ = (20/21)^{48} (= 0.0961…), l_j = ⌈N^{c₃(21/20)^j}⌉ for 0 ≤ j ≤ 48, so l₄₈ = N. Let 0 < ε₁ < c₃/2, M₀ = ⌈N^{ε₁}⌉, H = Δ+V, |V−E| ≤ C_V, N ≥ C(C_V,ε₁,γ₃), and suppose
- (D1) at most N^{4/5} sites of Q_N(x₀) are not weakly M₀-good for (H,E);
- (D2) for every square S = Q_L(y) ⊂ Q_N(x₀) with l₀ ≤ L ≤ N: ‖(H−E)u‖ ≥ e^{−L^{0.9}}‖u‖ for all u supported in S.

Then every real f on Q_{N+1}(x₀) with (H−E)f = 0 on Q_N(x₀) satisfies |f(x₀)| ≤ e^{−γ′N}max_{Q_{N+1}(x₀)}|f|, where γ′ = γ_{M₀}(1−C(C_V,ε₁,γ₃)N^{−ϖ₁}), ϖ₁ = min(ε₁/2,ϖ), ϖ = 1/960.

**Proof.** For rates β₀ ≥ β₁ ≥ … ≥ β₄₈ ≥ γ₃/4 defined below, a point y with Q_{l_j}(y) ⊂ Q_N(x₀) is called *j-regular* if |f(y)| ≤ e^{−β_jl_j}max_{Q_{l_j+1}(y)}|f| for all real f with (H−E)f = 0 on Q_{l_j}(y). Let 𝔟_j be the largest number of non-j-regular points y, Q_{l_j}(y) ⊂ Q_N(x₀), with mutual distances > 10l_j.

*j = 0.* If all sites of Q_{l₀}(y) are weakly M₀-good, iterate (5.2) k = ⌊(l₀+1)/(M₀+1)⌋ times: |f(y)| ≤ (2(2M₀+3)e^{−γ_{M₀}M₀})^k·max_{Q_{l₀+1}(y)}|f|. So y is 0-regular with β₀ = γ_{M₀}(1−CN^{−ε₁/2}) (note M₀/l₀ ≤ 2N^{−ε₁}). Hence 𝔟₀ ≤ N^{4/5} by (D1).

*Step from j to j+1.* Let Q_{l_{j+1}}(y) ⊂ Q_N(x₀) and let z₁,…,z_p be a maximal set of points with mutual distances > 10l_j among the non-j-regular points z with Q_{l_j}(z) ⊂ Q_{l_{j+1}}(y).

*Claim: if p ≤ N^{−ϖ}l_{j+1}/l_j, then y is (j+1)-regular with β_{j+1} = β_j(1−l_j^{−1}−l_jl_{j+1}^{−1}−37N^{−ϖ}).*

(o) Start with the squares Q_{10l_j}(z_i). As long as two squares of the collection have distance ≤ 10l_j, replace them by one square that contains both; its radius can be taken ≤ the sum of the two radii +5l_j+1. We end with squares S_i = Q_{r_i}(ζ_i), at most p in number, with mutual distances > 10l_j, r_i ≥ 10l_j, Σr_i ≤ 16pl_j. By maximality they contain all non-j-regular z with Q_{l_j}(z) ⊂ Q_{l_{j+1}}(y). Put S_i⁺ = Q_{r_i+4l_j}(ζ_i). Let f be a solution on Q_{l_{j+1}}(y) and m(r) = max_{Q_r(y)}|f|.

(i) *If S_i⁺ ⊂ Q_{l_{j+1}}(y), then max_{S_i}|f| ≤ ½max_{S_i⁺}|f|.* Let L = r_i+2l_j and u = f·1_{Q_L(ζ_i)}. Then (H−E)u is supported on the ≤ CL points n with |n−ζ_i| ∈ {L,L+1}, and there it is at most 2max|f(n′)| over the n′ with |n′−ζ_i| ∈ {L,L+1}. By (D2) max_{S_i}|f| ≤ ‖u‖ ≤ CL^{1/2}e^{L^{0.9}}max_{n′}|f(n′)|. These n′ are in no S_{i′}, and Q_{l_j+1}(n′) ⊂ S_i⁺; so they are j-regular and |f(n′)| ≤ e^{−β_jl_j}max_{S_i⁺}|f|. Since L ≤ l_{j+1} ≤ 2l_j^{21/20}, L^{0.9} ≤ 2l_j^{0.945}, and CL^{1/2}e^{L^{0.9}−β_jl_j} ≤ ½ for N large.

(ii) Call r ∈ {0,…,l_{j+1}−l_j} *good* if for every i either S_i∩Q_r(y) = ∅ or S_i⁺ ⊂ Q_r(y). *For good r, m(r) ≤ e^{−β_jl_j}m(r+l_j+1).* Let m(r) > 0 be attained at z ∈ Q_r(y). If z ∈ S_i, then S_i⁺ ⊂ Q_r(y) and (i) gives m(r) ≤ ½m(r), which is impossible. So z is in no S_i, hence j-regular.

(iii) If r is not good because of S_i, then |ζ_i−y|−r_i ≤ r < |ζ_i−y|+r_i+4l_j. So at most Σ(2r_i+4l_j) ≤ 36pl_j ≤ 37pl_j values r are not good.

(iv) Let r₁ be the smallest good r, r_{i+1} the smallest good r ≥ r_i+l_j+1, up to the last such value r_k ≤ l_{j+1}−l_j. The intervals [r_i,r_i+l_j] and the values that are not good cover {0,…,l_{j+1}−l_j}; so k(l_j+1) ≥ l_{j+1}−l_j−37pl_j. By (ii) |f(y)| = m(0) ≤ e^{−kβ_jl_j}m(l_{j+1}+1), and kl_j ≥ l_{j+1}(1−l_j^{−1}−l_jl_{j+1}^{−1}−37N^{−ϖ}). This proves the claim.

*End.* Let y₁,…,y_P be non-(j+1)-regular points with mutual distances > 10l_{j+1}. By the claim each Q_{l_{j+1}}(y_i) contains more than N^{−ϖ}l_{j+1}/l_j non-j-regular points with mutual distances > 10l_j, and points in different squares have distance > 8l_{j+1} ≥ 10l_j. So 𝔟_{j+1} ≤ 𝔟_jN^ϖl_j/l_{j+1}, and

  𝔟₄₈ ≤ N^{4/5+48ϖ}l₀/N ≤ 2N^{0.8+0.05+0.0962−1} < 1.

So x₀ is 48-regular. Since l_j/l_{j+1} ≤ 2N^{−c₃/20} ≤ 2N^{−ϖ} and l_j^{−1} ≤ N^{−c₃}, β₄₈ ≥ β₀(1−CN^{−ϖ}) ≥ γ_{M₀}(1−CN^{−ϖ₁}). ∎

**Lemma 6.4 (from decay to goodness).** Under the assumptions of Lemma 6.3 (with N ≥ C(C_V,ε₁,γ₃)) the site x₀ is N-good for (H,E).

**Proof.** Let g minimize ‖(H−E)g−δ_{x₀}‖ over real g with support in Q_N(x₀), and f = δ_{x₀}−(H−E)g. Then f is supported in Q_{N+1}(x₀) and orthogonal to (H−E)g′ for all g′ supported in Q_N(x₀); so (H−E)f = 0 on Q_N(x₀), and ‖f‖² = ⟨f,δ_{x₀}⟩ = f(x₀). By Lemma 6.3 ‖f‖² ≤ e^{−γ′N}‖f‖, so ‖f‖ ≤ e^{−γ′N}. By (D2) with S = Q_N(x₀), ‖g‖ ≤ e^{N^{0.9}}‖(H−E)g‖ ≤ 2e^{N^{0.9}}. Hence 𝒥_{N,γ_N}(x₀;H,E) ≤ e^{−2γ′N}+4e^{−2γ_NN−2N^b+2N^{0.9}} ≤ e^{−2γ_NN}, because γ_{M₀}−γ_N = ½γ₃(M₀^{−ϖ}−N^{−ϖ}) ≥ cN^{−ε₁ϖ} and ε₁ϖ < ϖ₁, so (γ′−γ_N)N ≥ cN^{1/2} for N large. ∎

## 7. Induction on scales with interaction

Let ω ∈ Ω₀, U ∈ 𝒰_∞(C_int), W ∈ 𝒜(h₀), sup|U|+‖W‖_{h₀} ≤ 1, σ = c₃/30 with c₃ from Lemma 6.3. For M ≥ 1 consider the two statements

**(7.1)\_M** For all E ∈ 𝓔(ω), θ ∈ R², n ∈ Z² and i ∈ {1,2}:
  |{t ∈ [0,1] : n is not M-good for (H_{ω,θ+t𝐞_i,U,W},E)}| ≤ e^{−M^σ}.

**(7.2)\_M** For all E ∈ 𝓔(ω), θ ∈ R², x ∈ Z² and all integers L with M^{1/ε_a} ≤ L ≤ exp(M^σ/20):
  #{n ∈ Q_L(x) : n is not fairly M-good for (H_{ω,θ,U,W},E)} ≤ L^{4/5}.

**Lemma 7.1 (count at every phase).** There is ε_a ∈ (0,1/4], depending only on C_int, such that for M ≥ C(ω): (7.1)_M ⇒ (7.2)_M.

**Proof.** Let U^{(M)} be as in the definition of 𝒰_∞(C_int), and for n ∈ Z² let P_n be the restriction of U^{(M)}(n+·) to Q_M(0). At most (2M+1)^{C_int} different functions P_n occur, and |P_n| ≤ 2. For such a function P let J_P(θ) = 𝒥_{M,γ_M}(0;H_{ω,θ,P,W},E). By (5.3) 𝒥_{M,γ_M}(n;H_{ω,θ,U,W},E) = 𝒥_{M,γ_M}(0;H_{ω,θ+n∘ω,U(n+·),W},E), and on Q_M(0) the function U(n+·) differs from P_n by at most e^{−M²}. We have 𝒥 ≤ 1 (take g = 0), so all minimizers in the definition of 𝒥_{M,γ_M} satisfy ‖g‖ ≤ e^{γ_MM+M^b} and ‖(H−E)g−δ₀‖ ≤ 1. If one operator is replaced by the other one, ‖(H−E)g−δ₀‖ changes by at most e^{−M²}‖g‖. So for M large

  |𝒥_{M,γ_M}(n;H_{ω,θ,U,W},E)−J_{P_n}(θ+n∘ω)| ≤ ⅛e^{−2γ_MM} for all n ∈ Z², θ ∈ R², E ∈ 𝓔(ω).  (7.3)

Fix one of the functions P.

*Polynomials.* The potential at the site n ∈ Q_M(0) is v₁(θ₁+n₁ω₁)+v₂(θ₂+n₂ω₂)+W(θ+n∘ω)+P(n). Replace v₁, v₂, W by their Fourier partial sums with frequencies |k_i| ≤ M². The Fourier coefficients of a function in 𝒜(h₀) are O(e^{−πh₀(|k₁|+|k₂|)}), so the error is ≤ Ce^{−cM²}. In e^{2πik(θ_i+n_iω_i)} = e^{2πikn_iω_i}e^{2πikθ_i}, |k| ≤ M², replace e^{2πikθ_i} by its Taylor polynomial at 0 of degree d = 50M²; for θ_i ∈ [0,1] the error is ≤ (2πM²)^{d+1}/(d+1)! ≤ (2πeM²/(d+1))^{d+1} ≤ 2^{−d}. As the sums of the moduli of the Fourier coefficients are ≤ C, the potential is changed by ≤ Ce^{−cM²} on [0,1]², and it becomes a polynomial in θ of degree ≤ 100M². (Its real part has the same properties; so we may take it real.) Let J_P^{pol} be the corresponding function. By the bound for the minimizers |J_P^{pol}−J_P| ≤ e^{−cM²/2} ≤ ¼e^{−2γ_MM} on [0,1]² for M large. By (5.4) J_P^{pol} is a quotient of two polynomials in θ of degree ≤ CM⁴ with positive denominator. So the set 𝒜_P = {θ ∈ [0,1]² : J_P^{pol}(θ) ≥ (3/2)e^{−2γ_MM}} is described by θ ∈ [0,1]² and *one* polynomial inequality of degree ≤ CM⁴, and

  {θ ∈ [0,1]² : J_P(θ) > (15/8)e^{−2γ_MM}} ⊂ 𝒜_P ⊂ {J_P ≥ (5/4)e^{−2γ_MM}}.

So by (7.3): if n is not fairly M-good for (H_{ω,θ,U,W},E) and P_n = P, then J_P(θ+n∘ω) > (15/8)e^{−2γ_MM} and θ+n∘ω mod 1 is in 𝒜_P. Conversely, if θ′ ∈ 𝒜_P and P_n = P, then 𝒥_{M,γ_M}(n;H_{ω,θ′−n∘ω,U,W},E) ≥ (9/8)e^{−2γ_MM}, and n is not M-good for (H_{ω,θ′−n∘ω,U,W},E).

*Segments parallel to the axes.* Let 𝒜_P contain a segment {θ′+t𝐞_i : 0 ≤ t ≤ ℓ}, i ∈ {1,2}. By the last remark and (7.1)_M (for a site n with P_n = P and the phase θ′−n∘ω) ℓ ≤ e^{−M^σ} ≤ L^{−20}, as L ≤ exp(M^σ/20).

*Count.* For n = x+k, |k| ≤ L, we have {θ_i+n_iω_i} = {k_iω_i}+a_i−j_i with a_i = {θ_i+x_iω_i} and j_i ∈ {0,1}. Apply Proposition 10.4, with η = L^{−20}, [ω ∈ 𝖣(c)∩[0,1)² for some c = c(ω), and L^{−20} ≤ c₁(c)L^{−12} because L ≥ M⁴ and M ≥ C(ω)] to the four sets (𝒜_P−a+j)∩[0,1]², j ∈ {0,1}². Each of them consists of the points ϑ of a rectangle in [0,1]² that satisfy one polynomial inequality of degree ≤ CM⁴, and it contains no segment parallel to an axis that is longer than η. So the number of n ∈ Q_L(x) with P_n = P and ({θ₁+n₁ω₁},{θ₂+n₂ω₂}) ∈ 𝒜_P is ≤ C(ω)M^{C″}L^{0.7}, where C″ is absolute. Summing over P we get ≤ C(ω)(2M+1)^{C_int}M^{C″}L^{0.7} ≤ L^{4/5} if L ≥ M^{1/ε_a} with ε_a small enough (depending only on C_int) and M ≥ C(ω). ∎

Now put ε₁ = min(c₃ε_a/2, σ²/12). It depends only on C_int.

**Proposition 7.2.** For every ω ∈ Ω₀ there is an integer M₂(ω), independent of U and W, such that: if sup|U|+‖W‖_{h₀} ≤ exp(−2γ₃(M₂(ω)^{1/ε₁}+1)), then (7.1)_M and (7.2)_M hold for all M ≥ M₂(ω).

**Proof.** By Lemma 7.1 it is enough to prove (7.1)\_M. Let M₂ = M₂(ω) ≥ M_\*(ω) be so large that all conditions "M large", "N large" below, which may depend on ω, hold for M, N ≥ M₂.

*Small scales M₂ ≤ M ≤ M₂^{1/ε₁}+1.* By (5.3) the site n at the phase θ+t𝐞_i corresponds to the site 0 at the phase (θ+n∘ω)+t𝐞_i with the interaction U(n+·). By (5.5), 𝒥_{M,γ₃}(0;H_{ω,θ+n∘ω+t𝐞_i,0,0},E) ≤ ¼e^{−2γ₃M} for t ∈ [0,1] outside a set of measure ≤ e^{−M^{1/2}} ≤ e^{−M^σ}. As sup|U|+sup|W| ≤ e^{−2γ₃M}, Lemma 5.2 shows that n is M-good for these t.

*Induction.* Let N > M₂^{1/ε₁} be an integer and let (7.1)_M hold for M₂ ≤ M < N. Put

  M₀ = ⌈N^{ε₁}⌉ ≥ M₂, M̃ = ⌈M₀^{2/σ}⌉, l₀ = ⌈N^{c₃}⌉.

By the choice of ε₁, for N large: M₀^{1/ε_a} ≤ l₀, M₀ ≤ M̃ ≤ N^{c₃/25}, N ≤ exp(M₀^σ/20).  (7.4)

[ε₁/ε_a ≤ c₃/2; 2ε₁/σ ≤ σ/6 = c₃/180.] Since σ < 1, the last inequality in (7.4) gives M₀ ≥ C₇log(2N+3) for N large, as Lemma 6.2 requires; and ε₁ ≤ c₃ε_a/2 < c₃/2, as Lemma 6.3 requires. Fix E, θ, i and a site x₀ (the n of (7.1)\_N). Let H(s) = H_{ω,θ+s𝐞_i,U,W}, 𝖤(s) = E, s ∈ I = [0,1], and ρ₀ = h₀/8. Let S = Q_L(y) ⊂ Q_N(x₀), l₀ ≤ L ≤ N. We check the assumptions of Lemma 6.2. For s ∈ D(s₀,ρ₀), s₀ ∈ I, we have |Im s| < h₀, so the potential is holomorphic in s and bounded by C on D(s₀,ρ₀). (W1) holds with 𝔪 = L^{4/5} by (7.2)\_{M₀} and (5.1) with V′ = V. (W2): by (7.1)_{M̃} the set of s ∈ I for which some site n ∈ Q_N(x₀) is not M̃-good for (H(s),E) has measure ≤ (2N+1)²e^{−M̃^σ} ≤ (2N+1)²e^{−M₀²} < e^{−4γ₃M₀}. So Lemma 6.2 with K = L^{1/25} gives: outside a set of measure ≤ 40e^{−L^{1/25}}

  ‖(H(s)−E)u‖ ≥ exp(−C₇L^{1/25}L^{4/5}M̃)‖u‖ ≥ e^{−L^{0.9}}‖u‖ for all u supported in S,

because M̃ ≤ N^{c₃/25} ≤ L^{1/25} and 0.04+0.8+0.04 < 0.9. There are ≤ 9N³ squares S. So outside a set of s of measure ≤ 360N³e^{−N^{c₃/25}} ≤ e^{−N^σ} condition (D2) of Lemma 6.3 holds. Condition (D1) of this lemma holds for every s by (7.2)_{M₀} with L = N and (5.1). By Lemma 6.4 the site x₀ is N-good for (H(s),E) for these s. This is (7.1)_N. ∎

**Definition of 𝗆(ω) and ε₀(ω).** For ω ∈ Ω₀ let 𝗆(ω) be the smallest integer 𝗊 ≥ 1 with the property: for all U ∈ 𝒰_∞(C_int), W ∈ 𝒜(h₀) with sup|U|+‖W‖_{h₀} ≤ e^{−𝗊} and all M ≥ 𝗊 the statements (7.1)_M and (7.2)_M hold. By Proposition 7.2, 𝗆(ω) < ∞. If 𝗊 has the property, so has every larger integer. Put ε₀(ω) = e^{−𝗆(ω)}.

## 8. Elimination of the energy

Fix an integer 𝗊 ≥ 1 and U ∈ 𝒰_∞(C_int), W ∈ 𝒜(h₀) with sup|U|+‖W‖_{h₀} ≤ e^{−𝗊}. Let Ω_𝗊 = {ω ∈ Ω₀ : 𝗆(ω) ≤ 𝗊} ⊂ [0,1)². In this section and the next one "N large" and the constants C, c may depend on 𝗊, but not on ω ∈ Ω_𝗊 and not on θ ∈ [0,1]². (In Section 9 the number N₀ depends also on ω, θ, U, W, on K and on p.) The sets F_N and F below depend on U and W (and on the fixed numbers C_int and γ₃), but not on 𝗊 and not on 𝓔(·); 𝗊 enters only in part (ii) of Proposition 8.1, through Ω_𝗊 and the lower bound for N. For an integer N put

  𝖶 = N^{100}, C₄ = σ/(4ε₁), M = ⌈(log 𝖶)^{C₄}⌉, M₀ = ⌈M^{ε₁}⌉, M̃ = ⌈M₀^{2/σ}⌉.

By the choice of ε₁, σC₄ ≥ 3, so M^σ ≥ (log 𝖶)³. Further M̃ ≤ C(log 𝖶)^{1/2} ≤ M; hence for N large

  𝖶^{−1/2} ≤ ¼exp(−γ_{M′}M′−M′^b) for M′ ∈ {M₀,M̃}.  (8.1)

**Truncated boxes.** Let ṽ_i, W̃ be the Fourier partial sums of v_i, W with frequencies |k_i| ≤ N². They are real, and |v_i−ṽ_i|+|W−W̃| ≤ Ce^{−cN²} on R, R². For N′ ∈ [N/2,N] let H̃^{(N′)}\_{ω,θ} be the restriction (Dirichlet) of the operator with ṽ_i, W̃ in place of v_i, W, and with the given U, to ℓ²(Q_{N′}(0)). Let E_j^{N′}(ω,θ), 1 ≤ j ≤ (2N′+1)², be its eigenvalues in nondecreasing order, with multiplicity. They are continuous functions of (ω,θ) ∈ R²×R², and |E_j^{N′}| ≤ C.

**The frequency that is varied.** For x ∈ Z² let i(x) = 1 if |x₁| = |x|, and i(x) = 2 otherwise; so |x_{i(x)}| = |x|. For ω ∈ R², i ∈ {1,2} and s ∈ R let ω[i,s] be the point ω with the i-th coordinate replaced by s.

**Sets.** For N′ ∈ [N/2,N], 1 ≤ j ≤ (2N′+1)², x ∈ Z² with 𝖶/4 ≤ |x| ≤ 4𝖶, i = i(x), and I_l = [l/𝖶,(l+1)/𝖶), 0 ≤ l < 𝖶, let

  𝐁[N′,j,x] = {(ω,θ) ∈ [0,1)²×[0,1]² : x is not M-good for (H_{ω,θ,U,W},E_j^{N′}(ω,θ))},
  𝐁^♭[N′,j,x] = {(ω,θ) ∈ 𝐁[N′,j,x] : |{s ∈ I_l : (ω[i,s],θ) ∈ 𝐁[N′,j,x]}| ≤ 𝖶^{−1}e^{−(log 𝖶)³} for the interval I_l ∋ ω_i},
  𝒵_N = {(ω⁰,θ) ∈ [0,1)²×[0,1]² : for some N′ ∈ [N/2,N] and i ∈ {1,2} the number of different eigenvalues of H̃^{(N′)}_{ω⁰+ζ𝐞_i,θ} is not constant for ζ ∈ C, |ζ| ≤ 8/𝖶},

and F_N = 𝒵_N∪∪_{N′,j,x}𝐁^♭[N′,j,x]. For a set F ⊂ [0,1)²×[0,1]² let F(θ) = {ω : (ω,θ) ∈ F}; its measure |F(θ)| is two-dimensional.

**Proposition 8.1.** Let N be large.
(i) F_N is a Borel set, and |F_N(θ)| ≤ N^{−2} for every θ ∈ [0,1]².
(ii) Let ω⁰ ∈ Ω_𝗊, (ω⁰,θ) ∉ F_N, and E_j^{N′}(ω⁰,θ) ∈ 𝓔(ω⁰) for some N′ ∈ [N/2,N] and some j. Then every x with 𝖶/4 ≤ |x| ≤ 4𝖶 is M-good for (H_{ω⁰,θ,U,W},E_j^{N′}(ω⁰,θ)).

**Proof of (i).** The sets 𝐁[N′,j,x] are relatively open, because 𝒥 is a continuous function by (5.4). So 𝐁^♭[N′,j,x] is Borel. Fix θ and the coordinate of ω different from ω_i, i = i(x). The set of all ω_i ∈ \[0,1) with (ω,θ) ∈ 𝐁^♭[N′,j,x] has measure ≤ 𝖶·𝖶^{−1}e^{−(log 𝖶)³}. By Fubini |𝐁^♭\[N′,j,x](θ)| ≤ e^{−(log 𝖶)³}. There are ≤ CN·N²·𝖶² triples (N′,j,x), so the union of the sets 𝐁^♭\[N′,j,x](θ) has measure ≤ e^{−(log 𝖶)²}.

*𝒵_N has small sections.* Fix θ, N′, i and the coordinate of ω different from ω_i. The entries of H̃^{(N′)}\_{ω,θ} are Laurent polynomials in z = e^{2πiω_i} with exponents in [−N³,N³]. So the polynomial det(E−H̃^{(N′)}_{ω,θ}) in E has coefficients in C[z,z^{−1}]. Let P be the product of its different monic irreducible factors in C[z,z^{−1}][E], d₀ ≤ (2N+1)² its degree in E, and disc(z) the discriminant of P with respect to E; it is a Laurent polynomial in z and ≢ 0, because different monic irreducible factors are coprime and separable over C(z). The number of different eigenvalues is d₀ if disc(z) ≠ 0 and < d₀ if disc(z) = 0. All eigenvalues have modulus ≤ C_N|z|^{N³} for |z| ≥ 1 and ≤ C_N|z|^{−N³} for |z| ≤ 1. So |disc(z)| ≤ C_N max(|z|,|z|^{−1})^{N³(2N+1)⁴}, and disc has at most 2N³(2N+1)⁴ ≤ CN⁷ zeros in C∖{0}. If (ω⁰,θ) ∈ 𝒵_N because of N′ and i, then D(ω⁰_i,9/𝖶) contains a point ζ with disc(e^{2πiζ}) = 0. So for fixed θ, i and fixed other coordinate the set of all these ω⁰_i lies in a union of ≤ CN⁸ intervals of length ≤ 18/𝖶. By Fubini |𝒵_N(θ)| ≤ CN^{−92}.

*𝒵_N is Borel.* For fixed i and N′ the number 𝗇(ω,θ) of different eigenvalues of H̃^{(N′)}_{ω,θ} is a lower semicontinuous function of (ω,θ), ω ∈ C². The number is not constant on the disc |ζ| ≤ 8/𝖶 iff for some k there are ζ, ζ′ in the disc with 𝗇(ω⁰+ζ𝐞_i,θ) ≥ k+1 and 𝗇(ω⁰+ζ′𝐞_i,θ) ≤ k. The sets of (ω⁰,θ) for which such ζ, resp. ζ′, exists are projections of σ-compact sets, hence σ-compact. ∎

**Proof of (ii).** Let i = i(x) and τ = x_i/𝖶, so ¼ ≤ |τ| ≤ 4. By the definition of 𝒵_N the number of different eigenvalues of H̃^{(N′)}_{ω⁰+ζ𝐞_i,θ} is constant for |ζ| ≤ 8/𝖶. It is d₀ outside the finitely many zeros of disc(e^{2πi(ω⁰_i+ζ)}); so it is d₀ everywhere, the discriminant has no zero there, and the eigenvalues for ζ ∈ D(0,8/𝖶) are d₀ holomorphic functions of ζ with pairwise different values at each ζ and constant multiplicities. They are bounded by C (|Im n_iζ| ≤ 8N/𝖶), and real for real ζ; so for real ζ their order does not change, and E_j^{N′}(ω⁰+ζ𝐞_i,θ) = 𝖤̂(ζ) for real ζ ∈ D(0,8/𝖶), where 𝖤̂ is one of them. By Weyl's inequality |𝖤̂(ζ)−𝖤̂(ζ′)| ≤ CN|ζ−ζ′| for real ζ, ζ′. We claim: for N large

  |{s ∈ [−1,1] : x is not M-good for (H_{ω⁰+(s/𝖶)𝐞_i,θ,U,W},𝖤̂(s/𝖶))}| ≤ e^{−M^σ} ≤ e^{−(log 𝖶)³}.  (8.2)

*(8.2) implies (ii).* Every s′ ∈ I_l, where I_l ∋ ω⁰_i, is ω⁰_i+s/𝖶 with |s| ≤ 1. So |{s′ ∈ I_l : (ω⁰[i,s′],θ) ∈ 𝐁[N′,j,x]}| ≤ 𝖶^{−1}e^{−(log 𝖶)³}. As (ω⁰,θ) ∉ 𝐁^♭[N′,j,x], it follows that (ω⁰,θ) ∉ 𝐁[N′,j,x], which is (ii).

*Proof of (8.2).* Put H(s) = H_{ω⁰+(s/𝖶)𝐞_i,θ,U,W}, 𝖤(s) = 𝖤̂(s/𝖶). For n ∈ Q_{2M}(x) the i-th phase is

  θ_i+n_i(ω⁰_i+s/𝖶) = (θ_i+sτ)+n_iω⁰_i+(n_i−x_i)s/𝖶,

and the other phase does not depend on s. So on Q_{2M}(x) the potential of H(s) differs from that of the frozen operator H^{fr}(s) = H_{ω⁰,θ+sτ𝐞_i,U,W} by at most CM/𝖶, and |𝖤(s)−𝖤(0)| ≤ CN/𝖶. The sum is ≤ 𝖶^{−1/2}. By (5.1) and (8.1), and since M̃ ≤ M: *if n ∈ Q_M(x) is fairly M′-good for (H^{fr}(s),𝖤(0)), M′ ∈ {M₀,M̃}, then n is weakly M′-good for (H(s),𝖤(s)).*

Since ω⁰ ∈ Ω_𝗊 and 𝖤(0) = E_j^{N′}(ω⁰,θ) ∈ 𝓔(ω⁰), the statements (7.1)\_{M₀}, (7.2)\_{M₀}, (7.1)_{M̃} hold for ω⁰ and the energy 𝖤(0) if N is large (M₀ ≥ 𝗊). They concern exactly the operators H^{fr}(s), at every phase and on lines with direction 𝐞_i. We repeat the induction step of Proposition 7.2 with M in place of N, x in place of x₀, I = [−1,1], and with (H(s),𝖤(s)). The relations (7.4) hold with M in place of N. Let l₀ = ⌈M^{c₃}⌉, S = Q_L(y) ⊂ Q_M(x), l₀ ≤ L ≤ M.
- Holomorphy: for s ∈ D(s₀,ρ₀), s₀ ∈ I, n ∈ Q_{2M}(x) we have |Im(n_is/𝖶)| ≤ 5ρ₀ < h₀ and |s| ≤ 2 < 8, so V(n,·) and 𝖤(·) are holomorphic and bounded by C.
- (W1) with 𝔪 = L^{4/5}, and (D1) of Lemma 6.3: by (7.2)_{M₀} for H^{fr}(s) and the statement in italics.
- (W2): the numbers sτ, s ∈ I, lie in [−4,4]. By (7.1)_{M̃} on eight lines θ+(k+t)𝐞_i, 0 ≤ t ≤ 1, −4 ≤ k < 4, the set of s ∈ I for which some n ∈ Q_M(x) is not M̃-good for (H^{fr}(s),𝖤(0)) has measure ≤ 4·8·(2M+1)²e^{−M̃^σ} < e^{−4γ₃M₀}.

So, as in the proof of Proposition 7.2, (D2) of Lemma 6.3 holds for (H(s),𝖤(s)) on Q_M(x) for s outside a set of measure ≤ CM³e^{−M^{c₃/25}} ≤ e^{−M^σ}, and then x is M-good for (H(s),𝖤(s)) by Lemma 6.4. This is (8.2). ∎

Let F = limsup_NF_N, the set of all (ω,θ) that belong to infinitely many F_N. F is a Borel set. By (i) and Borel–Cantelli |F(θ)| = 0 for **every** θ ∈ [0,1]². By Fubini, for a.e. ω we have (ω,θ) ∉ F for a.e. θ.

## 9. Localization

**9.1 A uniform dichotomy.** The proof of exponential decay is written with constants that do not depend on the solution. This is needed for (DL).

**Lemma 9.1.** Let ω ∈ Ω_𝗊, θ ∈ [0,1]², (ω,θ) ∉ F, H = H_{ω,θ,U,W}, let K be a compact subset of the interior of 𝓔(ω), and p ≥ 0. There is N₀ such that for all integers N ≥ N₀, all E ∈ K, all solutions ψ of Hψ = Eψ with |ψ(n)| ≤ (1+|n|)^p for all n, and all y ∈ Z² with |y| ≤ N/2: either |ψ(y)| ≤ exp(−γ₃N^{ε₁}/4), or

  |ψ(x)| ≤ e^{−γ₃|x|/20} for all x with |x| ≥ N^{100}/2.

**Proof.** Let δ_K > 0 be smaller than the distance of K to the complement of the interior of 𝓔(ω), and let N₀ be so large that (ω,θ) ∉ F_i for all i ≥ N₀ and that the conditions "i large" below hold for i ≥ N₀; they depend on 𝗊, ω, θ, U, W, δ_K, p, but not on E, ψ, y. Let N ≥ N₀, |y| ≤ N/2, |ψ(y)| > exp(−γ₃N^{ε₁}/4), and let i ≥ N be an integer. We show that

  |ψ(x)| ≤ e^{−γ₃|x|/20} for i^{100}/2 ≤ |x| ≤ 2i^{100}.  (9.1)

As (i+1)^{100} ≤ 4i^{100}, this proves the lemma.

Let M₄ = ⌈i^{ε₁}⌉. By (7.2)_{M₄} with x = 0, L = i (allowed for i large by (7.4) with N = i; note E ∈ 𝓔(ω) and M₄ ≥ 𝗊) at most i^{4/5} sites of Q_i(0) are not fairly M₄-good for (H,E). There are more than i^{1−ε₁}/50 > i^{4/5} disjoint annuli {n : ||n|−N′| ≤ 5M₄} with i/2+5M₄ ≤ N′ ≤ i−5M₄; so one of them consists of fairly M₄-good sites. For |n| ∈ {N′,N′+1} we can apply (5.2) four times without leaving this annulus:

  |ψ(n)| ≤ (2(2M₄+3)e^{−γ_{M₄}M₄})⁴(2+2i)^p ≤ e^{−1.5γ₃M₄}.

Let u = ψ·1_{Q_{N′}(0)}, and let H^{(N′)} be the Dirichlet restriction of H to Q_{N′}(0). Then ‖(H^{(N′)}−E)u‖ ≤ Ci^{1/2}e^{−1.5γ₃M₄}, and ‖u‖ ≥ |ψ(y)| ≥ e^{−γ₃M₄/4}, because |y| ≤ N/2 ≤ N′ and N ≤ i. So H^{(N′)} has an eigenvalue at distance ≤ ½e^{−γ₃M₄} from E. As ‖H^{(N′)}−H̃^{(N′)}_{ω,θ}‖ ≤ Ce^{−ci²}, there is j with |E_j^{N′}(ω,θ)−E| ≤ e^{−γ₃M₄} < δ_K, and E_j^{N′}(ω,θ) ∈ 𝓔(ω). As (ω,θ) ∉ F_i, Proposition 8.1 (ii), with i in place of N, shows: all x with i^{100}/4 ≤ |x| ≤ 4i^{100} are M-good for (H,E_j^{N′}(ω,θ)), where M = ⌈(log i^{100})^{C₄}⌉. Since M is at most a power of log i, we have e^{−γ₃M₄} ≤ ¼e^{−γ_MM−M^b}, and by (5.1) these x are weakly M-good for (H,E). For i^{100}/2 ≤ |x| ≤ 2i^{100} apply (5.2) k = ⌊i^{100}/(4(M+1))⌋ times:

  |ψ(x)| ≤ (2(2M+3)e^{−γ_MM})^k(1+4i^{100})^p ≤ e^{−γ₃i^{100}/10} ≤ e^{−γ₃|x|/20}. ∎

**Corollary to Lemma 9.1 (decay).** *Let ω, θ, H be as in Lemma 9.1, let E be in the interior of 𝓔(ω), ψ ≢ 0, Hψ = Eψ, and sup_n|ψ(n)|(1+|n|)^{−p} < ∞ for some p. Then |ψ(x)| ≤ C_ψe^{−γ₃|x|/20}.*
[Multiply ψ by a constant so that |ψ(n)| ≤ (1+|n|)^p, take K = {E} and a point y with ψ(y) ≠ 0. For large N the first alternative of the lemma is false.]

**9.2 Generalized eigenfunctions (Berezanskii, Schnol).** Let H be a bounded self-adjoint operator on ℓ²(Z²) with real finite-range matrix, a_n = (1+|n|)^{−3/2}, so Σa_n² < ∞. For Borel sets B put 𝖬_{nm}(B) = a_na_m⟨δ_n,χ_B(H)δ_m⟩ and ν_H(B) = Σ_n𝖬_{nn}(B). Then ν_H is a finite measure, ν_H(B) = 0 iff χ_B(H) = 0, and |𝖬_{nm}(B)| ≤ ν_H(B). So d𝖬_{nm} = ρ_{nm}dν_H with |ρ_{nm}| ≤ 1, Σ_nρ_{nn} = 1 ν_H-a.e. From Hχ_B(H) = ∫_BE dχ_E(H) we get, for ν_H-a.e. E and all m, that ψ(n) = ρ_{nm}(E)/a_n satisfies Hψ = Eψ; |ψ(n)| ≤ (1+|n|)^{3/2}, and ψ ≢ 0 for some m. So for ν_H-a.e. E there is a solution ψ ≢ 0 of Hψ = Eψ with |ψ(n)| ≤ (1+|n|)².

**9.3 End of the proof of Theorem 5: localization.** Let U, W be given, and let F be the set of Section 8; it does not depend on 𝗊. Let ω ∈ Ω₀ with sup|U|+‖W‖_{h₀} ≤ ε₀(ω) = e^{−𝗆(ω)}, and 𝗊 = 𝗆(ω). Then ω ∈ Ω_𝗊. If (ω,θ) ∉ F, then the corollary to Lemma 9.1 gives (b) for 𝓘 = int 𝓔(ω). By 9.2, for ν_H-a.e. E ∈ 𝓘 there is a ψ as in this corollary; it is in ℓ², so E is an eigenvalue. As H has at most countably many eigenvalues, ν_H restricted to 𝓘 is carried by a countable set of eigenvalues, i.e. χ_𝓘(H) is the sum of the corresponding eigenprojections. This is (a).

For fixed θ (we may take θ ∈ [0,1]²) the set F(θ) is a null set. So for every θ and a.e. ω as above (ω,θ) ∉ F. By Fubini, for a.e. ω we have (ω,θ) ∉ F for a.e. θ. So the two statements of Theorem 5 about localization follow, and it remains to prove: if ω and θ are as above and (ω,θ) ∉ F, then (DL) holds in every compact K ⊂ int 𝓔(ω) with every exponent c ∈ (0,ε₁/200].

[The number ε₁ depends only on C_int, see Section 7; it is very small: ε₁ ≤ (c₃/30)²/12 < 10^{−6}.]

**9.4 End of the proof of Theorem 5: dynamical localization.** Let ω, θ, 𝗊 = 𝗆(ω) be as in 9.3, (ω,θ) ∉ F, let K be a compact subset of the interior of 𝓔(ω), and 0 < c ≤ ε₁/200. By (a) there is an orthonormal basis (ψ_j) of the range of χ_K(H) that consists of real eigenvectors of H, Hψ_j = E_jψ_j, E_j ∈ K. As |ψ_j(n)| ≤ 1, Lemma 9.1 with p = 0 applies to all ψ_j, with the same N₀. Fix n ∈ Z². For N ≥ max(N₀,2|n|) put

  𝖩_N = {j : |ψ_j(n)| > exp(−γ₃N^{ε₁}/4)}.

For j ∈ 𝖩_N we have |ψ_j(x)| ≤ e^{−γ₃|x|/20} for |x| ≥ N^{100}/2 (Lemma 9.1 with y = n). So for N large (independently of n and j) Σ_{|x|<N^{100}/2}|ψ_j(x)|² ≥ ½. As Σ_j|ψ_j(x)|² ≤ 1 for every x, summation over j ∈ 𝖩_N gives #𝖩_N ≤ 2(N^{100}+1)².

Let N₁ = max(N₀,2|n|), where N₀ is now so large that the conditions "N large" in 9.4 hold for N ≥ N₀; they do not depend on n. Let m ∈ Z² with |m| ≥ N₁^{100}/2, and let N be the largest integer with N^{100}/2 ≤ |m|, so N ≥ N₁ and |m| ≤ 2N^{100}. The sets 𝖩_i increase with i, and every j with ψ_j(n) ≠ 0 belongs to 𝖩_i for large i. So for every Borel function f with |f| ≤ 1

  |⟨δ_m,(f·1_K)(H)δ_n⟩| ≤ Σ_j|ψ_j(m)ψ_j(n)| ≤ Σ_{j∈𝖩_N}|ψ_j(m)|+Σ_{i≥N}Σ_{j∈𝖩_{i+1}∖𝖩_i}|ψ_j(n)|
   ≤ 2(N^{100}+1)²e^{−γ₃|m|/20}+Σ_{i≥N}2((i+1)^{100}+1)²exp(−γ₃i^{ε₁}/4) ≤ exp(−γ₃N^{ε₁}/8).

As N ≥ (|m|/2)^{1/100}, the right side is ≤ exp(−(γ₃/8)(|m|/2)^{ε₁/100}), and ε₁/100 ≥ 2c. So the part of the sum in (DL) over |m| ≥ N₁^{100}/2 is bounded by a constant that does not depend on n. For the other m the supremum in (DL) is ≤ 1, because ‖(f·1_K)(H)‖ ≤ 1, and Σ_{|m|<N₁^{100}/2}exp(|m|^c) ≤ (N₁^{100}+1)²exp(N₁^{100c}), where N₁^{100c} ≤ N₀^{100c}+(2|n|)^{100c} and 2^{100c} < 1.1. So the whole sum is ≤ C_*exp(2|n|^{100c}). ∎

*Remark.* C_* depends on ω and θ in an uncontrolled way (through N₀). The exponent c is very small, and the proof does not give a bound that is exponential in |m−n|.

# Part II. Two independent frequencies

## 10. The set 𝖣 and lattice points in semialgebraic sets

In this section C denotes absolute constants, and C(c) constants that depend only on the number c in (A1), (A2).

**Lemma 10.1.** 𝖣 has full measure in R².

**Proof.** DC_♯ has full measure in R, by the Borel–Cantelli lemma, because Σ_k1/(k(1+log k)^a) < ∞ for a > 1. If ω₁, ω₂ ∈ DC_♯, then (A1) holds with some c. It remains to consider (A2). By 4 (i) we may assume ω ∈ [0,1)². Let P(ω) = a₀ω₁ω₂+a₁ω₁+a₂ω₂+a₃ with (a₀,a₁,a₂,a₃) ∈ Z⁴∖{0}, and 0 < ε ≤ 1/4. We show

  |{ω ∈ [0,1]² : |P(ω)| < ε}| ≤ 4ε(1+log(1/ε)).  (10.1)

If a₀ = a₁ = a₂ = 0, then |P| = |a₃| ≥ 1 and the set is empty. If a₀ = 0 and, for instance, a₁ ≠ 0, then for every ω₂ the set of all ω₁ has measure ≤ 2ε. If a₀ ≠ 0, then for given ω₂ the set of all ω₁ ∈ [0,1] has measure ≤ min(1,2ε/|a₀ω₂+a₁|). The number a₀ω₂+a₁ runs through an interval of length |a₀| ≥ 1; so the integral over ω₂ is at most

  (2/|a₀|)∫₀^{|a₀|/2}min(1,2ε/s)ds = (4ε/|a₀|)(1+log(|a₀|/4ε)) ≤ 4ε(1+log(1/ε)),

because (1+log|a₀|)/|a₀| ≤ 1. This proves (10.1). There are ≤ 8(2𝗁+1)³ ≤ 216𝗁³ vectors (a₀,a₁,a₂,a₃) with maximum norm 𝗁. Since Σ_{𝗁≥2}𝗁³·𝗁^{−5}(1+5log 𝗁) < ∞, for a.e. ω the inequality |P(ω)| < 𝗁^{−5} holds only for finitely many (a₀,a₁,a₂,a₃). For a.e. ω none of these countably many polynomials vanishes at ω. So (A2) holds for a.e. ω with some c > 0. ∎

**Integer vectors.** For 𝗐 = (m₁,l₁,m₂,l₂) ∈ Z⁴ let v(𝗐) = (m₁ω₁−l₁,m₂ω₂−l₂) ∈ R², with coordinates v₁(𝗐), v₂(𝗐). For x, y ∈ R² let x∧y = x₁y₂−x₂y₁.

**Lemma 10.2.** Let ω ∈ 𝖣(c), let L ≥ 1 be an integer and let 𝗐, 𝗐′ ∈ Z⁴ have coordinates of modulus ≤ 2L, m₁ ≠ 0, m₁′ ≠ 0. If |v(𝗐)∧v(𝗐′)| < c(8L²)^{−5}, then either m₂ = l₂ = m₂′ = l₂′ = 0, or 𝗐′ = τ𝗐 with a rational number τ.

**Proof.** We have

  v(𝗐)∧v(𝗐′) = (m₁m₂′−m₂m₁′)ω₁ω₂−(m₁l₂′−l₂m₁′)ω₁−(l₁m₂′−m₂l₁′)ω₂+(l₁l₂′−l₂l₁′).

The coefficients are integers of modulus ≤ 8L². So by (A2) all of them are 0:

  m₁m₂′ = m₁′m₂, m₁l₂′ = m₁′l₂, l₁m₂′ = l₁′m₂, l₁l₂′ = l₁′l₂.

Let τ = m₁′/m₁. The first two equations say (m₂′,l₂′) = τ(m₂,l₂). If (m₂,l₂) = (0,0), we have the first case. Otherwise the last two equations, l₁τm₂ = l₁′m₂ and l₁τl₂ = l₁′l₂, give l₁′ = τl₁. ∎

**Lemma 10.3 (pieces).** Let R = I₀×J₀ ⊂ [0,1]² be a closed rectangle with interior points, Q a real polynomial in two variables of degree ≤ B, B ≥ 1, and 𝒜 = {(t,s) ∈ R : Q(t,s) ≥ 0}. Suppose that all vertical segments contained in 𝒜 have length ≤ η. Then there are a set 𝒯 ⊂ I₀ of at most CB² points and at most CB³ sets

  S = {(t,s) : t ∈ I, Θ₋(t) ≤ s ≤ Θ₊(t)} ⊂ 𝒜,  (10.2)

such that 𝒜 is contained in the union of 𝒯×J₀ and of the sets S. Here I is an open interval, Θ₋ ≤ Θ₊ ≤ Θ₋+η, and each of the functions Θ₋, Θ₊ is affine on I, or strictly convex on I, or strictly concave on I.

**Proof.** Let J₀ = [s₋,s₊]. If Q ≡ 0, then 𝒜 = R; take for 𝒯 the end points of I₀, and Θ_± = s_±. Let Q ≢ 0. Let 𝖱 be the product of the different irreducible factors over C of the polynomial Q(t,s)(s−s₋)(s−s₊) that are not polynomials in t alone. Complex conjugation permutes these factors (up to constants), so we may choose 𝖱 real. deg 𝖱 ≤ B+2. The irreducible factors have positive degree in s, and they are pairwise coprime and separable as polynomials in s over C(t). So the discriminant of 𝖱 with respect to s is a polynomial in t of degree ≤ CB² that is ≢ 0. Let 𝒯₁ be the set of all t ∈ I₀ that are end points of I₀, or zeros of this discriminant, or zeros of the leading coefficient of 𝖱 (as a polynomial in s), or zeros of a factor of Q that depends only on t. It has at most CB² points.

Let I be a component of I₀∖𝒯₁. For t ∈ I the zeros of 𝖱(t,·) are simple and their number is constant. Since non-real zeros occur in conjugate pairs, the number of real zeros is constant, too, and the real zeros are real analytic functions s₁(t) < … < s_k(t) on I. The constants s₋, s₊ are among them. Different irreducible factors have no common zeros over I; so each s_j is, on the whole of I, a zero of exactly one factor. For t ∈ I every zero of Q(t,·) is one of the zeros of 𝖱(t,·). So Q has constant sign on each of the sets {t ∈ I, s_j(t) < s < s_{j+1}(t)}, and on each curve s = s_j(t), t ∈ I, either Q ≡ 0 or Q ≠ 0 everywhere. Therefore 𝒜∩(I×J₀) is a union of at most 2B+6 sets of the form (10.2), where Θ₋ = s_j, Θ₊ = s_{j+1}, or Θ₋ = Θ₊ = s_j.

Let s_j be a zero of the irreducible factor 𝖱₁ over I. If we differentiate 𝖱₁(t,s_j(t)) = 0 twice, we get s_j″ = −𝖭/(∂_s𝖱₁)³ with

  𝖭 = ∂_t²𝖱₁(∂_s𝖱₁)²−2∂_t∂_s𝖱₁∂_t𝖱₁∂_s𝖱₁+∂_s²𝖱₁(∂_t𝖱₁)²,

everything at the point (t,s_j(t)), where ∂_s𝖱₁ ≠ 0. If 𝖱₁ divides 𝖭, then s_j″ ≡ 0 and s_j is affine. Otherwise 𝖱₁ and 𝖭 have at most deg 𝖱₁·3deg 𝖱₁ common zeros, by Bezout's theorem. Let 𝒯₂ be the set of the t-coordinates in I₀ of all these common zeros, for all 𝖱₁ of this kind. It has at most CB² points. Put 𝒯 = 𝒯₁∪𝒯₂. On every component of I₀∖𝒯 each of the functions s_j has s_j″ ≡ 0 or s_j″ ≠ 0 everywhere, so it is affine, strictly convex or strictly concave. There are at most CB²+1 components and at most 2B+6 sets S over each of them. Θ₊−Θ₋ ≤ η, because S ⊂ 𝒜. ∎

**Proposition 10.4 (count).** Let ω ∈ 𝖣(c)∩[0,1)². There are numbers c₁ = c₁(c) > 0 and C(c) with the following property. Let L ≥ 1 be an integer, let R ⊂ [0,1]² be a closed rectangle with sides parallel to the axes (it may be a segment or a point), Q a real polynomial of degree ≤ B, B ≥ 1, and 𝒜 = {ϑ ∈ R : Q(ϑ) ≥ 0}. Suppose that all horizontal and all vertical segments contained in 𝒜 have length ≤ η, where η ≤ c₁L^{−12}. Then

  #{k ∈ Z² : |k| ≤ L, ({k₁ω₁},{k₂ω₂}) ∈ 𝒜} ≤ C(c)B³L^{0.7}.

**Proof.** *Preparations.* Put p(k) = ({k₁ω₁},{k₂ω₂}) and 𝒫 = {p(k) : k ∈ Z², |k| ≤ L}. For |k|, |k′| ≤ L

  p(k)−p(k′) = v(𝗐), 𝗐 = (m₁,l₁,m₂,l₂), m_i = k_i−k_i′, l_i = ⌊k_iω_i⌋−⌊k_i′ω_i⌋.

Here |m_i| ≤ 2L, and |l_i| < |m_iω_i|+1; as 0 ≤ ω_i < 1, this gives |l_i| ≤ |m_i| ≤ 2L. If m_i = 0, then l_i = 0; if m_i ≠ 0, then |m_iω_i−l_i| ≥ ‖m_iω_i‖_𝕋 ≥ κ := c(2L)^{−1.01}, by (A1). In particular the map k ↦ p(k) is injective on |k| ≤ L, 𝗐 is determined by p(k)−p(k′) (ω₁, ω₂ are irrational), and two different points of 𝒫 on the same horizontal or vertical line have distance ≥ κ. If c₁ is small, then η < κ. So:

(i) *Every horizontal or vertical segment contained in 𝒜 contains at most one point of 𝒫.*

If R is a segment or a point, then 𝒜 is a union of at most B+1 segments parallel to an axis (or points), and 𝒜∩𝒫 has at most B+1 points. Let R have interior points; use Lemma 10.3. For each t ∈ 𝒯 the set {s : (t,s) ∈ 𝒜} is a union of at most B+1 closed intervals. So by (i) there are at most CB²(B+1) points of 𝒫 in 𝒜∩(𝒯×J₀). It remains to show that every set S in (10.2) contains at most C(c)L^{0.7} points of 𝒫.

*The points in S.* Let p_i = (t_i,s_i), 0 ≤ i ≤ r, be the points of 𝒫∩S, ordered such that t₀ < t₁ < … < t_r; the t_i are different by (i). For i < j let 𝗐(i,j) be the integer vector with v(𝗐(i,j)) = p_j−p_i. It has coordinates of modulus ≤ 2L, m₁ ≠ 0, and v₁(𝗐(i,j)) = t_j−t_i > 0.

(ii) *Every horizontal line contains at most three of the points p_i.* [Θ₋ is affine, convex or concave; so the set of all t ∈ I with Θ₋(t) > s⁰ is an interval or the complement of an interval in I, and the same is true for the set of all t with Θ₊(t) < s⁰. Hence {t ∈ I : (t,s⁰) ∈ S} is a union of at most three intervals. Use (i).]

(iii) *Straight runs. Let 0 ≤ i₀ < i₁ ≤ r, and let ℓ be an affine function with |s_i−ℓ(t_i)| ≤ η′ for i₀ ≤ i ≤ i₁, where 4η′ < c(8L²)^{−5}. Then either p_{i₀},…,p_{i₁} lie on one horizontal line, or there are a vector 𝗐⁰ ∈ Z⁴ with v₁(𝗐⁰) > 0 and integers 0 = τ_{i₀} < τ_{i₀+1} < … < τ_{i₁} such that 𝗐(i₀,i) = τ_i𝗐⁰ for i₀ < i ≤ i₁. In the second case i₁−i₀ ≤ C(c)L^{0.51}.*

[Let a be the slope of ℓ. For i₀ < i ≤ i₁ we have p_i−p_{i₀} = (ξ_i,aξ_i+ε_i) with 0 < ξ_i ≤ 1, |ε_i| ≤ 2η′. So |(p_i−p_{i₀})∧(p_j−p_{i₀})| = |ξ_iε_j−ξ_jε_i| ≤ 4η′, and Lemma 10.2 applies to 𝗐(i₀,i), 𝗐(i₀,j). If 𝗐(i₀,i₀+1) has m₂ = l₂ = 0, then the same is true for all 𝗐(i₀,j), and all p_j are on one horizontal line. Otherwise all 𝗐(i₀,j) are rational multiples of 𝗐(i₀,i₀+1). Let 𝗐⁰ be the vector 𝗐(i₀,i₀+1) divided by the greatest common divisor of its coordinates. An integer vector that is a rational multiple of 𝗐⁰ is an integer multiple. As v₁(𝗐(i₀,i)) = t_i−t_{i₀} is positive and increasing in i, so is τ_i. For the last statement let m₁⁰ ≠ 0 be the first coordinate of 𝗐⁰. Then τ_{i₁}|m₁⁰| ≤ 2L and τ_{i₁}v₁(𝗐⁰) ≤ 1, v₁(𝗐⁰) ≥ c|m₁⁰|^{−1.01}. So i₁−i₀ ≤ τ_{i₁} ≤ min(2L/|m₁⁰|,|m₁⁰|^{1.01}/c) ≤ C(c)L^{1.01/2.01}.]

*Case 1: Θ₋ and Θ₊ are not both strictly convex and not both strictly concave.* Let r ≥ 1. There is an affine function ℓ with |s−ℓ(t)| ≤ η for all (t,s) ∈ S with t₀ ≤ t ≤ t_r. [If Θ₋ or Θ₊ is affine, take ℓ = Θ₋ or ℓ = Θ₊. Otherwise let ℓ be the affine function that is equal to Θ₋ at t₀ and at t_r, and ℓ⁺ the one that is equal to Θ₊ there; so ℓ ≤ ℓ⁺ ≤ ℓ+η on [t₀,t_r]. If Θ₋ is convex and Θ₊ is concave, then Θ₋ ≤ ℓ ≤ ℓ⁺ ≤ Θ₊ ≤ Θ₋+η on [t₀,t_r]. If Θ₋ is concave and Θ₊ is convex, then ℓ ≤ Θ₋ ≤ Θ₊ ≤ ℓ⁺ ≤ ℓ+η.] By (iii) with η′ = η and by (ii), r+1 ≤ C(c)L^{0.51}.

*Case 2: Θ₋ and Θ₊ are both strictly convex or both strictly concave.* If they are strictly concave, we change the sign of the second coordinate of all points and vectors; this changes only the signs of the numbers x∧y. So let f = Θ₋ in the first case and f = −Θ₋ in the second case; f is strictly convex, and, with the new sign, |s_i−f(t_i)| ≤ η for all i, where either s_i−f(t_i) ≥ 0 for all i or ≤ 0 for all i. Put 𝗐_i = 𝗐(i−1,i), 1 ≤ i ≤ r.

(iv) *Let 1 ≤ i < j ≤ r and 𝗐_i = 𝗐_j. Then the assumption of (iii) holds for the points p_{i−1},…,p_j with η′ = 3η/κ.* [Let β₁ and β₂ be the slopes of the chords of f over [t_{i−1},t_i] and [t_{j−1},t_j]. Both intervals have the length t_i−t_{i−1} = t_j−t_{j−1} =: a ≥ κ, and s_i−s_{i−1} = s_j−s_{j−1}. As the numbers s_k−f(t_k) lie in one interval of length η, |β₂−β₁| ≤ 2η/a ≤ 2η/κ. By convexity β₁ ≤ β₂. Let ℓ(t) = f(t_i)+β₁(t−t_i). If t_i < t ≤ t_j, then the slope of the chord of f over [t_i,t] is ≥ β₁ and at most the slope over [t_i,t_j], which is ≤ β₂. If t_{i−1} ≤ t < t_i, then the slope of the chord over [t,t_i] is ≥ β₁ and at most the slope over [t_i,t_j], so ≤ β₂. Hence |f−ℓ| ≤ β₂−β₁ on [t_{i−1},t_j], and |s_k−ℓ(t_k)| ≤ η+2η/κ ≤ 3η/κ for i−1 ≤ k ≤ j. The condition 12η/κ < c(8L²)^{−5} holds if c₁ is small, because κ = c(2L)^{−1.01} and η ≤ c₁L^{−12}.]

(v) *Multiplicities.* For 𝗐 ∈ Z⁴ let ν(𝗐) = #{i : 𝗐_i = 𝗐}. Let ν(𝗐) ≥ 2, and let i and j be the first and the last index with 𝗐_i = 𝗐_j = 𝗐. By (iv) and (iii) there are two possibilities. Either p_{i−1},…,p_j lie on one horizontal line; then j−i+2 ≤ 3 by (ii), so ν(𝗐) = 2. Or 𝗐_{i},…,𝗐_j are positive integer multiples of one vector 𝗐⁰ [𝗐_k = (τ_k−τ_{k−1})𝗐⁰]. In the second case 𝗐(i−1,j) = 𝗐_i+…+𝗐_j is a multiple T𝗐 of 𝗐 with a rational number T ≥ ν(𝗐). Its coordinates have modulus ≤ 2L, and v₁(𝗐(i−1,j)) ≤ 1. So

  ν(𝗐)|m₁(𝗐)| ≤ 2L, ν(𝗐)|m₂(𝗐)| ≤ 2L, ν(𝗐)v₁(𝗐) ≤ 1,  (10.3)

and as in (iii) ν(𝗐) ≤ C(c)L^{0.51}.

(vi) *Lengths.* Let |x|\_∞ = max(|x₁|,|x₂|) for x ∈ R². Then Σ_{i=1}^r|v(𝗐_i)|\_∞ ≤ 4. [Σ_i(t_i−t_{i−1}) ≤ 1. The function f is convex and its values are in an interval of length 1, so its total variation is ≤ 2, and Σ_i|s_i−s_{i−1}| ≤ 2+rη ≤ 3, because r ≤ (2L+1)² and η ≤ c₁L^{−12}.]

(vii) *Classes.* Call 𝗐 horizontal if m₂ = l₂ = 0. By (v) ν(𝗐) ≤ 2 for horizontal 𝗐. For integers a, b ≥ 0 let 𝖢_{a,b} be the set of all 𝗐 with ν(𝗐) ≥ 1, 2^{−b−1} < |v(𝗐)|\_∞ ≤ 2^{−b}, and with 2^a ≤ ν(𝗐) < 2^{a+1} if 𝗐 is not horizontal, a = 0 if 𝗐 is horizontal. Every 𝗐_i is in exactly one of these sets, and the number of all i with 𝗐_i ∈ 𝖢_{a,b} is ≤ 2^{a+1}#𝖢_{a,b}. By (vi)

  2^a·#𝖢_{a,b} ≤ 8·2^b.  (10.4)

By (10.3) (and trivially for a = 0) every 𝗐 ∈ 𝖢_{a,b} satisfies |m₁|, |m₂| ≤ 2^{1−a}L and |m_iω_i−l_i| ≤ 2^{−b}. If (m,l) ≠ (m′,l′) and |m|, |m′| ≤ 2^{1−a}L, then |(mω_i−l)−(m′ω_i−l′)| ≥ c(2^{2−a}L)^{−1.01} or ≥ 1; note that 2^{1−a}L ≥ |m₁| ≥ 1 if 𝖢_{a,b} is not empty. So the number of possible pairs (m_i,l_i) is ≤ 1+2·2^{−b}(1+(2^{2−a}L)^{1.01}/c) ≤ C(c)(1+X), X = 2^{−a−b}L^{1.01}, and

  #𝖢_{a,b} ≤ C(c)(1+X)².  (10.5)

If X ≤ 1 and 𝖢_{a,b} ≠ ∅, then 2^{a+1}#𝖢_{a,b} ≤ C(c)2^a ≤ C(c)L^{0.51} by (v). If X > 1, then by (10.4) and (10.5) the number 2^{a+1}#𝖢_{a,b} is at most C(c) times the minimum of 2^b and 2^aX² = 2^{−a−2b}L^{2.02} ≤ 2^{−2b}L^{2.02}. Since min(x,y) ≤ x^{2/3}y^{1/3}, it is ≤ C(c)L^{2.02/3} ≤ C(c)L^{0.674}. If 𝖢_{a,b} ≠ ∅, then 2^a ≤ (2L+1)² and 2^{−b} ≥ |v₁(𝗐)| ≥ κ; so there are at most C(c)(1+log L)² non-empty classes. Altogether r ≤ C(c)(1+log L)²L^{0.674} ≤ C(c)L^{0.7}. ∎

*Remarks.* (1) The proposition says nothing on sloped segments, and no hypothesis on them is needed: a sloped line contains at most C(c)L^{0.51} of the points. For ω₁ = ω₂ this is false; the diagonal contains 2L+1 of the points (k₁ω,k₂ω), |k_i| ≤ L, and the closed lines on the torus with rational slope a/b contain about L/max(|a|,|b|) of them. This is the reason why [BK] and [GP2] need all directions.
(2) A lemma of this kind for independent frequencies is Lemma 3.3 of [BGS]; see the comparison in Section 14.

# Part III. The operator without interaction

## 11. One particle

In this section v is real analytic and 1-periodic with a bounded holomorphic extension to |Im z| < h_\*, α ∈ DC_♯, h(x) = h_{v,α}(x), Σ is its spectrum, and 𝖤 ⊂ C is a compact set with L(e) > 0 for all e ∈ 𝖤. The letters C, c denote positive constants that depend on v, h_\*, α, 𝖤, but not on x ∈ R, e ∈ 𝖤 and not on scales. "M large" means M ≥ C.

By (Q6) the function L(e,y) is continuous on C×(−h_\*,h_\*) (the cocycle A_e(·+iy) depends continuously on (e,y)). So there are y_b ∈ (0,1/4), γ ∈ (0,1] and an integer J ≥ 1 with 3y_b < h_\* and

  L(e,y) ≥ γ, |L(e,y)−L(e,y′)| ≤ 2πJ|y−y′| for e ∈ 𝖤 and |y|, |y′| ≤ 2y_b.  (11.1)

[The first inequality holds by compactness. L(e,·) is convex and ≥ 0; so on [−2y_b,2y_b] it has a Lipschitz constant ≤ y_b^{−1}max(L(e,3y_b),L(e,−3y_b)).] Let C₀, A₀ and K_n be as in (Q7) for 𝖪 = 𝖤×[−2y_b,2y_b]. We may increase C₀; so let K_n ≥ log n+2πJ+4 for all n ≥ 1.

For an interval B = [a,b] of integers let |B| = b−a+1 be the number of its points and M_B(z,e) = A_e(z+bα)⋯A_e(z+aα) = M_{|B|}(z+aα,e). By (F1)

  log‖M_B(z,e)‖ ≤ |B|L(e,Im z)+K_{|B|} for e ∈ 𝖤, |Im z| ≤ 2y_b.  (11.2)

**Lemma 11.1 (few bad intervals).** There is C₁ such that for all M ≥ C₁, x ∈ R, e ∈ 𝖤 the following is true: among any 2J+1 pairwise disjoint intervals B ⊂ [−M,M] there is one with log‖M_B(x,e)‖ > |B|L(e)−𝗅_M, where 𝗅_M = C₁(log M)^{A₀}.

**Proof.** Let q = 2J+1 ≥ 3, N = 12(J+1)(2M+1), K = K_N, T = C₂K, t₀ = e^{−T}, ρ = e^{−T/(36C₀)}, with a constant C₂ ≥ 100q, C₂ ≥ 72. Suppose that B₁,…,B_q ⊂ [−M,M] are pairwise disjoint and log‖M_{B_i}(x,e)‖ ≤ |B_i|L(e)−T for all i. We derive a contradiction for large M. As T ≤ C₁(log M)^{A₀}, this proves the lemma.

*(a) Near x.* Let |ζ−x| ≤ 1/N. By (11.2), (11.1) and |B_i| ≤ N, ‖M_{B_i}(ζ,e)‖ ≤ exp(|B_i|L(e)+2πJ+K). So by Cauchy's estimate the derivative of M_{B_i}(·,e) in |ζ−x| ≤ 1/(2N) has norm ≤ 2N·exp(|B_i|L(e)+2πJ+K). Hence for |ζ−x| ≤ 2t₀

  ‖M_{B_i}(ζ,e)‖ ≤ e^{|B_i|L(e)}(e^{−T}+4Nt₀e^{2πJ+K}) ≤ exp(|B_i|L(e)−T+2K),

because 1+4Ne^{2πJ+K} ≤ e^{2K}.

*(b) Long blocks.* For integers j with 0 ≤ j ≤ N−2M−1 let z_j = x−(M+j)α. Let u(ζ) = log‖M_N(ζ,e)‖. This is a continuous subharmonic function in |Im ζ| < h_*, 1-periodic in Re ζ. The matrix M_N(ζ,e) is the product over the sites ζ+kα, 0 ≤ k < N, and k = M+j+l with l ∈ [−M,M] gives the site (ζ−z_j+x)+lα. Let |ζ−z_j| ≤ 2t₀. We split [0,N−1] into the intervals M+j+B_i, 1 ≤ i ≤ q, and at most q+1 other intervals; we use (a) for the former and (11.2) for the latter. With |L(e,Im ζ)−L(e)| ≤ 4πJt₀ we get

  u(ζ) ≤ NL(e)+4πJt₀N−qT+2qK+(q+1)K ≤ NL(e)−qT+4qK for |ζ−z_j| ≤ 2t₀.  (11.3)

*(c) A large value near z_j.* Let H₁ = C₀log(8C₀/ρ)+K. By (F2) (with y = 0) the set of all x′ ∈ [0,1] with u(x′) < NL(e)−H₁ has measure ≤ C₀e^{−H₁/C₀} < ρ/4. So there is a real number z_j′ with |z_j′−z_j| ≤ ρ/8 and u(z_j′) ≥ NL(e)−H₁. As C₀log(1/ρ) = T/36, we have H₁ ≤ T/36+2K for large M.

*(d) Riesz mass.* Let μ be the Riesz measure of u, Δu = 2πμ, and D_j = D(z_j′,ρ), where ρ < y_b. On the closed disc u ≤ s := NL(e)+2πJρN+K ≤ NL(e)+2K for large M, since ρN ≤ 1/N (see (e)). So

  s−u = 𝗁+∫_{D_j}G(·,w)dμ(w) in D_j,

where 𝗁 ≥ 0 is harmonic and G ≥ 0 is the Green function of the disc, G(ζ,w) = log|ρ²−(ζ−z_j′)conj(w−z_j′)|−log ρ−log|ζ−w|. We have 𝗁(z_j′) ≤ s−u(z_j′) ≤ 2K+H₁ ≤ T/36+4K, and by Harnack's inequality 𝗁(z_j) ≤ (9/7)𝗁(z_j′), because |z_j−z_j′| ≤ ρ/8. We take the mean over the circle |ζ−z_j| = t₀. The mean of 𝗁 is 𝗁(z_j). The mean of s−u is ≥ qT−4qK by (11.3). For w ∈ D_j the mean of G(·,w) is ≤ T: the first two terms are ≤ log(2ρ²)−log ρ = log(2ρ) ≤ 0, and the mean of log|ζ−w| is max(log t₀,log|w−z_j|) ≥ −T. So

  qT−4qK ≤ (9/7)(T/36+4K)+Tμ(D_j), hence μ(D_j) ≥ q−1/28−(4q+6)K/T ≥ q−1/10,

since (4q+6)/C₂ ≤ 0.06.

*(e) Counting.* K ≥ C₀log N and C₂ ≥ 72 give ρ ≤ N^{−2}. For j ≠ j′, ‖z_j−z_{j′}‖_𝕋 = ‖(j−j′)α‖_𝕋 ≥ cN^{−1.01} > 3ρ for large M. So the N−2M discs D_j are pairwise disjoint modulo 1. They lie in the strip |Im ζ| < ρ. The function 𝗆(y) = ∫₀¹u(x′+iy)dx′ = NL_N(e,y) is convex, and NL(e,y) ≤ 𝗆(y) ≤ NL(e,y)+K for |y| ≤ 2y_b by (F1). The Riesz mass of {0 ≤ Re ζ < 1, |Im ζ| < ρ} is at most (𝗆′(ρ+)−𝗆′(−ρ−))/2π. By convexity and (11.1)

  𝗆′(ρ+) ≤ (𝗆(y_b)−𝗆(ρ))/(y_b−ρ) ≤ 2πJN+K/(y_b−ρ),

and −𝗆′(−ρ−) has the same bound. So this mass is ≤ 2JN+K/y_b for large M, and

  (N−2M)(q−1/10) ≤ 2JN+K/y_b.

As 2M ≤ N/(12(J+1)) and q ≤ 2(J+1), the left side is ≥ N(q−1/10−1/6) ≥ N(2J+0.7). So 0.7N ≤ K/y_b, which is false for large M. ∎

**Good windows.** From now on m = ⌈M^{1/2}⌉. For n ∈ Z, |n| ≤ M−m, let W_n = [n−m,n+m]; it has 2m+1 points. W_n is called *good at (x,e)* if log‖M_{W_n}(x,e)‖ > (2m+1)L(e)−𝗅_M.

(11.4) *Let M be large, x ∈ R, e ∈ 𝖤. In [M/4,3M/4] and in [−3M/4,−M/4] there are at least M/(8(J+1)) consecutive integers n for which W_n is good at (x,e).* [A maximal family of pairwise disjoint windows W_n, n ∈ [M/4,3M/4], that are not good has at most 2J members, by Lemma 11.1. So the n for which W_n is not good lie in at most 2J intervals with 4m+1 points each. The rest of [M/4,3M/4] consists of at most 2J+1 intervals, so one of them contains at least (M/2−1−2J(4m+1))/(2J+1) integers.]

**Lemma 11.2 (decay).** Let M be large, x ∈ R, e ∈ 𝖤, |n| ≤ M−m, and let W_n be good at (x,e). Let φ: Z → C and f = (h(x)−e)φ. Then

  |φ(n)| ≤ e^{−γm+m^{1/2}}max{|φ(j)| : |j−n| ∈ {m,m+1}}+e^{m^{1/2}}max_{W_n}|f|.  (11.5)

**Proof.** For an interval Λ of integers let P_Λ be the determinant of e−h(x) restricted to Λ (P_∅ = 1). The entries of M_{[a,b]}(x,e) are P_{[a,b]}, −P_{[a+1,b]}, P_{[a,b−1]}, −P_{[a+1,b−1]}. So |P_Λ| ≤ ‖M_Λ(x,e)‖ ≤ e^{|Λ|L(e)+K_{2m+1}} for Λ ⊂ W_n, and as W_n is good, there is Λ = [a,b] with a ∈ {n−m,n−m+1}, b ∈ {n+m−1,n+m} and |P_Λ| ≥ ½e^{(2m+1)L(e)−𝗅_M}. Let G be the Green function of h(x)−e on Λ. By Cramer's rule |G(n,k)| = |P_{[a,n−1]}P_{[k+1,b]}|/|P_Λ| for k ≥ n, and similarly for k ≤ n. So |G(n,a)| and |G(n,b)| are ≤ 2exp(−mL(e)+2K_{2m+1}+𝗅_M), and Σ_{k∈Λ}|G(n,k)| ≤ 2(2m+1)exp(2K_{2m+1}+𝗅_M). Now φ(n) = Σ_{k∈Λ}G(n,k)f(k)−G(n,a)φ(a−1)−G(n,b)φ(b+1). Since 𝗅_M and K_{2m+1} are bounded by a power of log M, (11.5) follows for large M. ∎

**Boxes.** Let Λ_M = [−M,M] and let h^M(x) be the restriction of h(x) to ℓ²(Λ_M) (Dirichlet boundary conditions). Functions on Λ_M are extended by 0 to Z.

*Combes–Thomas estimate.* Let d ∈ (0,1] and dist(z,Σ) ≥ d. Then

  |⟨δ_n,(h(x)−z)^{−1}δ_k⟩| ≤ (2/d)e^{−d|n−k|/8}.  (11.6)

[Let a = d/8, η(j) = min(|j−k|,|n−k|), and let 𝖳 be the multiplication by e^{aη(j)}. Then ‖𝖳h𝖳^{−1}−h‖ ≤ 2(e^a−1) ≤ 4a = d/2; so ‖(𝖳h𝖳^{−1}−z)^{−1}‖ ≤ 2/d, and the matrix element of (h−z)^{−1} is e^{−a(η(n)−η(k))} times that of 𝖳(h−z)^{−1}𝖳^{−1}.]

**Lemma 11.3 (states outside the spectrum).** Let 0 < r₀ ≤ 1, and let P be the spectral projection of h^M(x) for the set {e ∈ R : dist(e,Σ) ≤ r₀}. For M ≥ C(r₀) and all x ∈ R: ‖(1−P)1_{[−3M/4,3M/4]}‖ ≤ e^{−r₀M/40}. (Here 1−P is the complementary projection in ℓ²(Λ_M).)

**Proof.** Let ψ be a unit eigenvector of h^M(x) with eigenvalue e, dist(e,Σ) > r₀. Then (h(x)−e)ψ = ψ(M)δ_{M+1}+ψ(−M)δ_{−M−1}, so by (11.6) |ψ(n)| ≤ (4/r₀)e^{−r₀(M+1−|n|)/8}. The square of the Hilbert–Schmidt norm of (1−P)1_{[−3M/4,3M/4]} is the sum of |ψ(n)|² over |n| ≤ 3M/4 and an orthonormal basis of such ψ; it is ≤ (2M+1)²(16/r₀²)e^{−r₀M/16}. ∎

**Lemma 11.4 (the box sees the spectrum).** Let 0 < r₀ ≤ 1. For M ≥ C(r₀), all x ∈ R and all e₀ ∈ Σ the operator h^M(x) has an eigenvalue in [e₀−r₀/10,e₀+r₀/10].

**Proof.** Σ is compact. So it is enough to find for each e₀ ∈ Σ a number M(e₀) such that for all M ≥ M(e₀), x ∈ R there is an eigenvalue in [e₀−r₀/20,e₀+r₀/20]. There is a function φ ≠ 0 of finite support, in [−R,R] say, with ‖(h(0)−e₀)φ‖ ≤ (r₀/40)‖φ‖. As α is irrational, there is R′ such that for every x ∈ R some integer n with |n| ≤ R′ satisfies |v(x+(n+k)α)−v(kα)| ≤ r₀/40 for |k| ≤ R. Then ‖(h(x)−e₀)φ(·−n)‖ ≤ (r₀/20)‖φ‖, and for M > R+R′ the function φ(·−n) is supported in [−M+1,M−1], so h^M(x) acts on it like h(x). ∎

## 12. Proof of Theorem 6

Let ω₁, ω₂ ∈ DC_♯, and let 𝓔 ⊂ 𝓔₊(ω)∩[−E_max,E_max] be compact, 𝓔 ≠ ∅. The estimate has to be shown for the lines with the directions 𝐞₁ and 𝐞₂. The two cases are the same after an exchange of the particles; so let i = 2. Write h₁ = h_{v₁,ω₁}(θ₁), h₂(t) = h_{v₂,ω₂}(θ₂+t) and H₀ = h₁⊗1+1⊗h₂(t) = H_{ω,θ+t𝐞₂,0,0}. The letters C, c, "M large" and the numbers c₂, c₃, … > 0 below (they have nothing to do with the numbers c₁, c₃ of the earlier sections) do not depend on θ, t, E ∈ 𝓔 and M, but they may depend on everything else.

**12.1 The radius r₀.** For r ∈ (0,1/10] and k ∈ {1,2} let 𝖤_k(r) be the set of all z ∈ C for which there are e₁ ∈ Σ₁, e₂ ∈ Σ₂, E′ ∈ 𝓔 with |e₁+e₂−E′| ≤ 8r and |z−e_k| ≤ 10r. These sets are compact and increase with r. *There is r₀ ∈ (0,1/10] such that L₁ > 0 on 𝖤₁(r₀) and L₂ > 0 on 𝖤₂(r₀).* [Otherwise L_k has for one k a zero in 𝖤_k(r) for every r. By compactness and the continuity of L_k there are e₁ ∈ Σ₁, e₂ ∈ Σ₂ with e₁+e₂ ∈ 𝓔 and L_k(e_k) = 0. This contradicts 𝓔 ⊂ 𝓔₊(ω).] Fix such an r₀ and put 𝖤_k = 𝖤_k(r₀). We apply Section 11 to (v_k,ω_k,𝖤_k), k = 1, 2. Let γ, J, C₀, A₀, C₁ be constants that are valid for both operators; K_n and 𝗅_M are defined with them. (If 𝖤_k is empty, take any constants; then the set 𝒳 in 12.3 is empty for k = 2, and only Case 1 below occurs.)

**12.2 Boxes.** Let A be the restriction of h₁ to ℓ²([−M,M]), and B = B(t) the restriction of h₂(t). Let 𝒮_A be the set of all eigenvalues e of A with dist(e,Σ₁) ≤ r₀, and P_A the spectral projection of A for this set; let 𝒮_B and P_B be defined in the same way with B and Σ₂.

**12.3 The exceptional set.** Let 𝒳 be the set of all t ∈ [0,1] such that for some e ∈ 𝒮_A with E−e ∈ 𝖤₂

  |det(B(t)−(E−e))| < exp((2M+1)L₂(E−e)−M^{0.8}).

A does not depend on t. B(t) is a translate of the restriction of h_{v₂,ω₂}(θ₂+t−(M+1)ω₂) to {1,…,2M+1}. So by (F3), for each of the ≤ 2M+1 values e the measure of these t is ≤ C₀exp(−M^{0.8}/K_{2M+1}), and |𝒳| ≤ e^{−M^{1/2}} for large M.

*Let t ∈ [0,1]∖𝒳 and r = exp(−M^{0.85}). Then dist(e,E−𝒮_B) ≥ r for all e ∈ 𝒮_A.*  (12.1)

[Let E−e ∈ 𝖤₂. By Cramer's rule and (F1), as in the proof of Lemma 11.2, all entries of (B−(E−e))^{−1} have modulus ≤ exp(M^{0.8}+2K_{2M+1}). So ‖(B−(E−e))^{−1}‖ ≤ (2M+1)exp(M^{0.8}+2K_{2M+1}) ≤ 1/r. Let E−e ∉ 𝖤₂, and suppose that |E−e−b| ≤ r₀ for some b ∈ 𝒮_B. There are e₂ ∈ Σ₂ with |b−e₂| ≤ r₀ and e₁ ∈ Σ₁ with |e−e₁| ≤ r₀. So |e₁+e₂−E| ≤ 3r₀ and |E−e−e₂| ≤ 2r₀, hence E−e ∈ 𝖤₂, a contradiction. So the distance is > r₀ ≥ r.]

From now on t ∈ [0,1]∖𝒳 is fixed.

**12.4 The contour.** For real e let r(e) = min(3r₀,½dist(e,E−𝒮_B)) (r(e) = 3r₀ if 𝒮_B = ∅). For e ∈ 𝒮_A we have r/2 ≤ r(e) ≤ 3r₀. The function r(·) is ½-Lipschitz. Let

  𝒟 = ∪_{e∈𝒮_A}D(e,r(e)), Γ = ∂𝒟, positively oriented.

All centres are real. So 𝒟 = {x+iy : y² < G(x)} with G(x) = max_{e∈𝒮_A}(r(e)²−(x−e)²), every component of 𝒟 lies over one interval of {G > 0} and is bounded by a closed curve of finitely many circular arcs, and the closures of different components meet at most in real points (where discs touch). So Γ consists of finitely many circular arcs, its length is ≤ (2M+1)·6πr₀ ≤ CM, and the residue theorem holds for 𝒟 and functions that are holomorphic in a neighbourhood of the closure of 𝒟 except for finitely many poles in 𝒟. Every z ∈ Γ satisfies |z−e| = r(e) for some e ∈ 𝒮_A; we fix such an e = e(z). We have

  dist(z,𝒮_A) ≥ r(e)/3, dist(E−z,𝒮_B) ≥ r(e).  (12.2)

[For e′ ∈ 𝒮_A we have |z−e′| ≥ r(e′), as z ∉ 𝒟, and r(e′) ≥ r(e)−½|e−e′| ≥ r(e)−½(r(e)+|z−e′|). So (3/2)|z−e′| ≥ ½r(e). The second inequality: dist(z,E−𝒮_B) ≥ dist(e,E−𝒮_B)−r(e) ≥ 2r(e)−r(e).] The second inequality is true for all z in the closure of 𝒟 (with some e ∈ 𝒮_A such that |z−e| ≤ r(e)), by the same proof. So E−𝒮_B does not meet the closure of 𝒟.

*Case 1: r(e) = 3r₀.* By (12.2) dist(z,𝒮_A) ≥ r₀ and dist(E−z,𝒮_B) ≥ 3r₀. By Lemma 11.4 every point of Σ₁ has distance ≤ r₀/10 from an eigenvalue of A, which is then in 𝒮_A; the same holds for Σ₂ and 𝒮_B. So

  dist(z,Σ₁) ≥ 0.9r₀, dist(E−z,Σ₂) ≥ 2.9r₀.

*Case 2: r(e) < 3r₀.* Then there is b ∈ 𝒮_B with |E−e−b| = 2r(e) < 6r₀. Let e₁ ∈ Σ₁, |e−e₁| ≤ r₀, and e₂ ∈ Σ₂, |b−e₂| ≤ r₀. Then |e₁+e₂−E| ≤ 8r₀, |z−e₁| ≤ r(e)+r₀ ≤ 4r₀ and |E−z−e₂| ≤ |E−e−b|+|e−z|+|b−e₂| ≤ 10r₀. So

  z ∈ 𝖤₁, E−z ∈ 𝖤₂.

**12.5 Cut-offs.** For z ∈ Γ let u_z = (A−z)^{−1}P_Aδ₀ and w_z = (B−(E−z))^{−1}P_Bδ₀, extended by 0 to Z. Here and below (A−z)^{−1}P_A = Σ_{e∈𝒮_A}(e−z)^{−1}⟨ψ_e,·⟩ψ_e, with the unit eigenvectors ψ_e of A, is the inverse of A−z on the range of P_A (A−z itself may be singular at a real point of Γ); in the same way (B−(E−z))^{−1}P_B = Σ_{b∈𝒮_B}(b−E+z)^{−1}⟨ψ_b,·⟩ψ_b. By (12.2) and r(e) ≥ r/2

  ‖(A−z)^{−1}P_A‖ ≤ 6/r, ‖(B−(E−z))^{−1}P_B‖ ≤ 2/r, so ‖u_z‖, ‖w_z‖ ≤ 6e^{M^{0.85}}.  (12.3)

By Lemma 11.3 ‖(1−P_A)1_{[−3M/4,3M/4]}‖ ≤ e^{−c₂M} with c₂ = r₀/40; the same holds for P_B.

*Claim. There is c₃ > 0 such that for large M and every z ∈ Γ there are integers n₋,n₊ ∈ [M/4,3M/4] with*

  |u_z(j)| ≤ e^{−c₃M} for j ∈ {n₊,n₊+1,−n₋,−n₋−1}.  (12.4)

*Case 1.* Let u^∞ = (h₁−z)^{−1}δ₀ and u′ = 1_{[−M,M]}u^∞. By (11.6) |u^∞(n)| ≤ (3/r₀)e^{−r₀|n|/10}. So (A−z)u′ = δ₀+f with ‖f‖ ≤ Ce^{−cM} (f is supported at ±M). Hence P_Au′ = u_z+(A−z)^{−1}P_Af, where ‖(A−z)^{−1}P_A‖ ≤ 1/r₀. Further ‖(1−P_A)u′‖ ≤ e^{−c₂M}‖u′‖+‖1_{|n|>3M/4}u′‖ ≤ Ce^{−cM}. So ‖u_z−u′‖ ≤ Ce^{−cM}, and (12.4) holds with n₊ = n₋ = ⌈M/2⌉.

*Case 2.* z ∈ 𝖤₁. By (11.4) for (v₁,ω₁,𝖤₁) there are at least M/(8(J+1)) consecutive integers n ∈ [M/4,3M/4] for which W_n is good at (θ₁,z). Let n₊ be an integer in the middle of this set. For |j| ≤ M we have ((h₁−z)u_z)(j) = (P_Aδ₀)(j), and for 1 ≤ |j| ≤ M this is −⟨δ_j,(1−P_A)δ₀⟩, of modulus ≤ e^{−c₂M}. The windows W_n with these n do not contain 0 and are contained in [−M,M]. We start at n₊ or n₊+1 and apply (11.5) at least k = ⌊M/(20(J+1)(m+1))⌋ times; the points where it is applied stay in the set of good n. This gives

  |u_z(j)| ≤ e^{−k(γm−m^{1/2})}‖u_z‖+2e^{m^{1/2}−c₂M} ≤ e^{−c₃M} for j ∈ {n₊,n₊+1},

by (12.3), since m = ⌈M^{1/2}⌉. For n₋ use [−3M/4,−M/4]. This proves the claim.

For each z ∈ Γ let n₊ = n₊(z), n₋ = n₋(z) be the smallest integers in [M/4,3M/4] with the property (12.4), and χ_z = 1_{[−n₋,n₊]}. As z ↦ u_z is continuous on Γ, the map z ↦ χ_z is a Borel function with finitely many values. *With some c₄ > 0*

  ‖(h₁−z)χ_zu_z−δ₀‖ ≤ e^{−c₄M}, ‖(1−χ_z)u_z‖ ≤ e^{−c₄M}.  (12.5)

[We have (h₁−z)χ_zu_z = χ_zP_Aδ₀+[h₁,χ_z]u_z, because (h₁−z)u_z = P_Aδ₀ on [−M,M]. Here χ_zP_Aδ₀ = δ₀−χ_z(1−P_A)δ₀, and [h₁,χ_z]u_z is supported at the four points n₊, n₊+1, −n₋, −n₋−1, where its modulus is ≤ e^{−c₃M} by (12.4). So the first norm is ≤ e^{−c₂M}+2e^{−c₃M}. Let u″ = (1−χ_z)u_z; it is supported in [−M,M]. The function χ_zu_z is supported in [−M+1,M−1], so (A−z)χ_zu_z = (h₁−z)χ_zu_z and (A−z)u″ = P_Aδ₀−(h₁−z)χ_zu_z, which has norm ≤ 2e^{−c₂M}+2e^{−c₃M}. By (12.3) ‖P_Au″‖ ≤ 6e^{M^{0.85}}(2e^{−c₂M}+2e^{−c₃M}). As P_Au_z = u_z, (1−P_A)u″ = −(1−P_A)χ_zu_z, and this has norm ≤ e^{−c₂M}‖u_z‖.]

In the same way we get, for every z ∈ Γ, a function χ̃_z = 1_{[−ñ₋,ñ₊]} with ñ_± ∈ [M/4,3M/4], Borel in z, such that with the same constant c₄

  ‖(h₂(t)−(E−z))χ̃_zw_z−δ₀‖ ≤ e^{−c₄M}, ‖(1−χ̃_z)w_z‖ ≤ e^{−c₄M}.  (12.6)

[In Case 1 use dist(E−z,Σ₂) ≥ 2.9r₀ and dist(E−z,𝒮_B) ≥ 3r₀, in Case 2 use E−z ∈ 𝖤₂ and (11.4) for (v₂,ω₂,𝖤₂) at the phase θ₂+t.]

**12.6 The approximate inverse.** Let

  g₀ = −(1/2πi)∮_Γ(χ_zu_z)⊗(χ̃_zw_z)dz, g = Re g₀.

Then supp g ⊂ [−3M/4,3M/4]² ⊂ Q_M(0). Since H₀−E = (h₁−z)⊗1+1⊗(h₂(t)−(E−z)), (12.5), (12.6) and (12.3) give

  (H₀−E)[(χ_zu_z)⊗(χ̃_zw_z)] = δ₀⊗w_z+u_z⊗δ₀+O(e^{−c₅M}) in ℓ²(Z²),

uniformly in z ∈ Γ. Now w_z = Σ_{b∈𝒮_B}⟨ψ_b,δ₀⟩ψ_b/(b−E+z) with unit eigenvectors ψ_b of B (the eigenvalues of B are simple). The poles E−b are not in the closure of 𝒟; so ∮_Γw_zdz = 0. And u_z = Σ_{e∈𝒮_A}⟨ψ_e,δ₀⟩ψ_e/(e−z), so ∮_Γu_zdz = −2πiP_Aδ₀. As ‖P_Aδ₀−δ₀‖ ≤ e^{−c₂M} and the length of Γ is ≤ CM,

  ‖(H₀−E)g₀−δ₀⊗δ₀‖ ≤ e^{−c₂M}+CMe^{−c₅M} ≤ e^{−c₆M}.

H₀−E is a real operator; so the same estimate holds for the real part g. Finally ‖g‖ ≤ CM·36e^{2M^{0.85}} ≤ ¼e^{M^{0.95}} for large M. So for all t ∈ [0,1]∖𝒳 the function g has the properties required in (LD₂), with the constant c₆ in place of γ, and |𝒳| ≤ e^{−M^{1/2}}. ∎

*Remarks.* (1) For ω₁ = ω₂ the same proof gives the estimate (LD) of [GP2] on the lines parallel to the axes. The other directions are the difficulty there.

(2) *Theorem 6 without (F3).* This remark is due to an auditor of this text; it is not used elsewhere. (F3) is used only in 12.3, and it can be avoided. Put B_s = B(t)+s₁|δ_{−M}⟩⟨δ_{−M}|+s₂|δ_M⟩⟨δ_M|, s ∈ [0,1]². With P_Λ as in the proof of Lemma 11.2, for h₂(t) and the energy e′,

  det(e′−B_s) = P_{[−M,M]}−s₁P_{[−M+1,M]}−s₂P_{[−M,M−1]}+s₁s₂P_{[−M+1,M−1]}.

The four P are, up to signs, the entries of M_{[−M,M]}(θ₂+t,e′). By (F2) with H = M^{0.7}, for t outside a set of measure ≤ (2M+1)C₀e^{−H/C₀} ≤ e^{−M^{1/2}}, the largest one is ≥ ½exp((2M+1)L₂(e′)−M^{0.7}) in modulus, for all e′ = E−e ∈ 𝖤₂ with e ∈ 𝒮_A. *A polynomial a−s₁b−s₂c+s₁s₂d whose largest coefficient has modulus 1 has modulus < δ on a set of measure ≤ 16δ^{1/2} in [0,1]².* [The coefficients are alternating sums of at most four values at the corners of [0,1]², so the modulus is ≥ ¼ at one corner (σ₁,σ₂). The polynomial is affine in each variable. So it is ≥ ½δ^{1/2} in modulus at (s₁,σ₂) for all s₁ outside a set of measure ≤ 4δ^{1/2}/(1−2δ^{1/2}), and for these s₁ it is < δ only for s₂ in a set of measure ≤ 4δ^{1/2}/(1−2δ^{1/2}). The sum is ≤ 16δ^{1/2} for δ ≤ 1/16; for larger δ there is nothing to prove.] With δ = e^{−M^{0.7}} the at most 2M+1 bad sets do not cover [0,1]². So for each such t there is an s with |det(E−e−B_s)| ≥ ½exp((2M+1)L₂(E−e)−2M^{0.7}) for all these e, which is more than 12.3 needs. Use B_s in place of B(t). In the proof of (12.1) the minors in Cramer's rule get at most one more term each, of the same size. In Lemma 11.3 the equation for an eigenvector has two more terms at ±M, of modulus ≤ 1. In Lemma 11.4 the test function is supported in [−M+1,M−1], where B_s acts like h₂(t). In 12.4 nothing changes. In 12.5 the equation for w_z holds on [−M+1,M−1], and the windows and cut-offs stay there; in Case 1 the error f for w_z gets two more terms, the multiples of δ_{−M} and δ_M by s₁ and s₂ times the values of the truncated function at −M and M; they are ≤ Ce^{−cM} by (11.6). (12.6) and 12.6 concern h₂(t) and functions supported in [−3M/4,3M/4]. So the proof goes through, and the final g belongs to H₀, not to B_s.

## 13. Proofs of Theorem 1 and of the corollaries

**13.1 Theorem 1.** Let δ ∈ {1,1/2,1/3,…}. For ω ∈ 𝖣 let

  𝓔_δ(ω) = {E ∈ [−E_max,E_max] : dist(E,R∖𝓔₊(ω)) ≥ δ/2}

(the whole interval if 𝓔₊(ω) = R). This is a compact subset of 𝓔₊(ω). By Theorem 6 (LD₂) holds for (ω,𝓔_δ(ω)). So Theorem 5 with Ω₀ = 𝖣 gives a function ε₀(·,δ): 𝖣 → (0,1); we may assume ε₀ ≤ ½. For other δ ∈ (0,1] put ε₀(ω,δ) = ε₀(ω,1/k) with the smallest integer k ≥ 1/δ. As 𝓘_δ(ω) ⊂ 𝓘_{1/k}(ω), it is enough to prove Theorem 1 for δ = 1/k, and the union over k of the exceptional null sets is a null set that does not depend on δ.

Let sup|U|+‖W‖\_{h₀} ≤ ε₀(ω,δ) ≤ ½ and H = H_{ω,θ,U,W}. Then ‖H‖ ≤ E_max−1+½. So for |E| > E_max−½ there is no spectrum, and there is no ψ as in (b), because a polynomially bounded solution ψ ≢ 0 of Hψ = Eψ implies E ∈ spec(H). Let K′ = 𝓘_δ(ω)∩[−E_max+½,E_max−½]. This is a compact subset of the interior of 𝓔_δ(ω). So for a.e. ω as in Theorem 1 (for fixed θ; or for a.e. θ) (b) holds in K′ and hence in 𝓘_δ(ω). As 1_{𝓘_δ(ω)}(H) = 1_{K′}(H), (a) and (DL) in K′ imply (a) and (DL) in 𝓘_δ(ω). The exponent in (DL) depends only on C_int by Theorem 5. ∎

**13.2 Corollary 2.** For v = 2λcos2πx, λ > 1, irrational α and all e ∈ C one has L(e) ≥ log λ (M. Herman). [Let 𝗐 = e^{2πiz}. Then 𝗐A_e(z) = [[e𝗐−λ𝗐²−λ,−𝗐],[𝗐,0]]. So 𝖥(𝗐) = ∏_{j=n−1}^{0}(𝗐e^{2πijα})A_e(z+jα) is a holomorphic function of 𝗐 ∈ C, and 𝖥(0) = [[−λ,0],[0,0]]^n. As log‖𝖥‖ is subharmonic and ‖𝖥‖ = ‖M_n(z,e)‖ for |𝗐| = 1, L_n(e) ≥ n^{−1}log‖𝖥(0)‖ = log λ.] So L_i > 0 on R and 𝓔₊(ω) = R. ∎

**13.3 Corollary 3.** Let v₀ be non-constant, holomorphic and bounded by C_v ≥ 1 in |Im z| < h_*, and let α be irrational. We show: *there are c_v ∈ (0,1) and λ₀, depending only on v₀, such that L(e) ≥ log(λc_v²/(16C_v)) > 0 for v = λv₀, λ ≥ λ₀ and all e ∈ R.*

*A good height.* For every E′ ∈ [−2C_v,2C_v] the function v₀−E′ has finitely many zeros in [0,1]×[h_\*/8,h_\*/4]. So there is y ∈ [h_\*/8,h_\*/4] with min_x|v₀(x+iy)−E′| > 0. The same y is good, with half of this minimum, for all energies in a neighbourhood of E′. By compactness there is c_v ∈ (0,1) such that for every E′ ∈ [−2C_v,2C_v] there is y₁ ∈ [h_\*/8,h_\*/4] with |v₀(x+iy₁)−E′| ≥ c_v for all x ∈ R.

*Energies |e| ≤ 2λC_v.* Let y₁ belong to E′ = e/λ, and λc_v ≥ 2. Then |e−λv₀(x+iy₁)| ≥ λc_v for all x. If |φ₁| ≥ |φ₂|, then |(e−λv₀)φ₁−φ₂| ≥ (λc_v−1)|φ₁| ≥ |φ₁|. So ‖M_n(x+iy₁,e)‖ ≥ (λc_v−1)^n and L(e,y₁) ≥ log(λc_v−1) ≥ log(λc_v/2). Let y₂ = h_*/2. As ‖A_e(z)‖ ≤ |e−λv₀(z)|+1, we have L(e,y₂) ≤ log(3λC_v+1) ≤ log(4λC_v). The function L(e,·) is convex and even, so it is non-decreasing on [0,y₂], and since y₁ ≤ y₂−y₁,

  L(e,y₁)−L(e,0) ≤ (y₁/(y₂−y₁))(L(e,y₂)−L(e,y₁)) ≤ L(e,y₂)−L(e,y₁).

Hence L(e,0) ≥ 2log(λc_v/2)−log(4λC_v) = log(λc_v²/(16C_v)).

*Energies |e| > 2λC_v.* Then |e−λv₀(x)| ≥ λC_v ≥ 2 for real x, and as before L(e) ≥ log(λC_v/2) ≥ log(λc_v²/(16C_v)).

So the statement holds with λ₀ = 17C_v/c_v² (which is ≥ 2/c_v). With λ₀(v₀) := λ₀ we get L_i > 0 on R for v_i = λ_iv₀^{(i)}, λ_i ≥ λ₀(v₀^{(i)}), and 𝓔₊(ω) = R. ∎

**13.4 Corollary 4.** By continuity there is δ′ > 0 such that L_i(e) > 0 for e ∈ Σ_i, e > e_i⁺−2δ′, i = 1, 2. Let E > e₁⁺+e₂⁺−2δ′ and e₁+e₂ = E with e_i ∈ Σ_i. As e₁ ≤ e₁⁺ and e₂ ≤ e₂⁺, we get e_i > e_i⁺−2δ′. So E ∈ 𝓔₊(ω). Every E ≥ e₁⁺+e₂⁺−δ′ has distance ≥ δ′ from the complement of 𝓔₊(ω), so it is in 𝓘_{δ′}(ω) (let δ′ ≤ 1). ∎

**13.5 Measurability of ε₀(·,1).** Suppose that 𝓔₊(ω) = R for all ω ∈ 𝖣. *Then ε₀(·,1) is a Borel function on 𝖣, if it is defined as in this text; so |{ω ∈ [0,1]²∩𝖣 : ε₀(ω,1) < ε}| → 0 for ε → 0.* This is used in Section 2. [For δ = 1 the set 𝓔_1(ω) = [−E_max,E_max] =: 𝓔 of 13.1 does not depend on ω, and Theorem 5 is applied with Ω₀ = 𝖣.

(1) 𝖣 is a Borel set, because 𝖣(c) is closed for every c, and so is, for every c > 0 and a > 1, the set of all α that satisfy the condition in the definition of DC_♯ with these c and a; it is enough to take c = 1/m and integers a.

(2) *The sets Ω₀^{(i)} of 4 (ii) are Borel sets.* For fixed M, i′ ∈ {1,2} and γ the set of all (ω,θ,E,t), E ∈ 𝓔, t ∈ [0,1], for which a function g as in (LD₂) (with the direction 𝐞_{i′}) exists is closed, because g varies in a compact subset of a space of finite dimension. So for fixed θ, E the measure of the set of all t for which there is no such g is a lower semicontinuous function of ω, and the condition that it is ≤ e^{−M^{1/2}} is closed in ω. Hence for fixed γ and M_\* the set of all ω ∈ 𝖣 for which (LD₂) holds for (ω,𝓔) with the constants (γ,M_\*) is relatively closed in 𝖣. Ω₀^{(i)} is the union of these sets over M_\* ∈ {1,2,…}, with γ = 2/i.

(3) *𝗆 is a Borel function on Ω₀^{(i)}.* For fixed U, W, E, θ, n, i′, M the number 𝒥_{M,γ_M}(n;H_{ω,θ+t𝐞_{i′},U,W},E) is continuous in (ω,t) by (5.4). So "n is not M-good" and "n is not fairly M-good" are open conditions, the measure in (7.1)_M and the number in (7.2)_M are lower semicontinuous functions of ω, and (7.1)_M and (7.2)_M are closed conditions on ω. Hence {ω ∈ Ω₀^{(i)} : 𝗆(ω) ≤ 𝗊} is relatively closed in Ω₀^{(i)} for every 𝗊.

The translations in 4 (i), the choice of the smallest i in 4 (ii) and the minimum with ½ in 13.1 preserve Borel functions.] ∎

## 14. What is new, relation to other work, limits

**What is proved.** For independent frequencies and small interaction *all* energies are localized as soon as the one-particle Lyapunov exponents are positive on the spectra: at fixed coupling, for every θ, for a.e. ω, for all real analytic v₁, v₂, equal or not, with any acceleration, and without exceptional energies (Theorem 1). If L₁ or L₂ vanishes on a part of the spectrum, the result holds in the sets 𝓘_δ(ω), δ > 0, with a bound ε₀(ω,δ) that depends on δ. The proof does not give one bound for the whole set 𝓔₊(ω). In this generality the condition on E is natural for the method: it says that E has no representation e₁+e₂ with e_i ∈ Σ_i and one of the exponents equal to 0.

**What is not proved.** The model of P411 has *one* frequency, ω₁ = ω₂. The set 𝖣 contains no such point, and Theorem 1 says nothing about it. For equal frequencies the statement "for every θ and a.e. ω all energies are localized" is false in general, because (b) fails in the example after Corollary 4. (The example does not contradict pure point spectrum; see [BK], Remark 2.4 (5).) For equal frequencies see [GP2] (acceleration one) and `NOTE-ANY-ACCELERATION.md`, and for almost every pair of phases `NOTE-ALL-ENERGIES.md` and `NOTE-ALL-ENERGIES-GENERAL-POTENTIALS.md`. As in all results of this type, the size ε₀(ω) of the admissible interaction and the exceptional null set of ω are not explicit, and the null set depends on θ, U, W.

**Relation to large coupling results.** [BGS] is J. Bourgain, M. Goldstein, W. Schlag, *Anderson localization for Schrödinger operators on Z² with quasi-periodic potential*, Acta Math. 188 (2002), 41–86 (I read the introduction and the statements named here). Theorem 6.2 there (p. 81): let V be real analytic on the torus and non-constant on every horizontal and every vertical line. For every θ, every ε > 0 and λ ≥ λ₀(ε,V) the operator Δ+λV(θ₁+n₁ω₁,θ₂+n₂ω₂) has pure point spectrum with exponentially decaying eigenfunctions for all ω outside a set of measure < ε. (For V = v₁(x₁)+v₂(x₂) the condition means that v₁ and v₂ are not constant.) J. Bourgain, *Anderson localization for quasi-periodic lattice Schrödinger operators on Z^d, d arbitrary*, Geom. Funct. Anal. 17 (2007), 682–706 (quoted from [JLS]; I have not read it) extended this to Z^d with d frequencies, and [JLS] to more general families of frequencies; [JLS] is S. Jitomirskaya, W. Liu, Y. Shi, *Anderson localization for multi-frequency quasi-periodic operators on Z^d*, arXiv:1908.03805v1 (10 Aug 2019), of which I read the introduction and Theorem 1.1. Lines parallel to the axes are sufficient already in [BGS]: in Proposition 4.6 (p. 72) at fixed energy, and in Proposition 5.1 (pp. 73–74) for the elimination of the energy. So for *large* coupling and U = 0 potentials v₁(x₁)+v₂(x₂) with independent frequencies are covered there, and [BK], Remark 2.4 (4), say that a background potential of low complexity could be included. The new point of Theorem 1 is the *fixed* coupling (λ₁, λ₂ > 1 in the almost Mathieu case), where the initial scale does not come from a large parameter but from Theorem 6. The price is that the non-separable part W and the interaction U have to be small, depending on ω. In Corollary 3 the coupling is large, but the threshold λ₀(v₀) does not depend on the measure of the set of excluded frequencies.

Proposition 10.4 is a version of Lemma 3.3 of [BGS] (p. 58). There 𝒜 is a semialgebraic set of degree ≤ B whose horizontal and vertical sections have measure < η, with log B ≪ log N ≪ log(1/η). The frequency ω is in a set Ω_N that does not depend on 𝒜 and whose complement in [0,1]² has measure < N^{−ε} for some small ε > 0 (Lemma 3.1, p. 55). The conclusion is that fewer than N^{1−δ₀} of the points (n₁ω₁,n₂ω₂) mod 1, |n₁|, |n₂| < N, are in 𝒜. In Proposition 10.4 the arithmetic condition (A1), (A2) does not depend on the scale, the exponent 0.7 is explicit, and so is the dependence on B. The idea is the same: many points near a curve of low degree give many small triangles with small area, and the arithmetic condition excludes them. So the idea of Section 10 is not new; the proof there was found before I could read [BGS], and it is complete here.

**A related induction theorem.** An induction theorem at fixed energy of the same kind as Proposition 7.2, for operators with an additional term of low complexity and with exceptional sets measured only in the coordinate directions, is Theorem 2.4 of W. Liu, *Quantitative inductive estimates for Green's functions of non-self-adjoint matrices*, arXiv:2007.00578v1 (1 July 2020). Its main hypotheses are the estimate at two initial scales and a sublinear count of bad sites.

**The question behind the theorem.** [BK], p. 1, recall a decoupling result for random operators: if one particle is localized for some λ, then the system of several particles is localized for a sufficiently small finite range interaction, where the smallness depends on λ; and they write that "a similar question in the quasiperiodic case remains largely open". Theorem 1 is a statement of this kind for two particles with independent frequencies. The question in [BK] is about one frequency; for one frequency Theorem 1 says nothing.

**A remark on the separable form.** In Part I the form v₁(x₁)+v₂(x₂) of the free potential is not used: Theorem 5 and its proof remain true if v₁(θ₁+n₁ω₁)+v₂(θ₂+n₂ω₂) is replaced everywhere (also in (LD₂), in the Fourier truncations and in the list of the quantities on which the constants depend) by V(θ+n∘ω) with a fixed V ∈ 𝒜(h₀), and E_max by sup|V|+5. So if (LD₂) holds for the operator with the potential V for (ω,𝓔(ω)), for all ω in a set Ω₀ ⊂ 𝖣_*, then for all θ, U, W and for a.e. ω ∈ Ω₀ with sup|U|+‖W‖_{h₀} ≤ ε₀(ω) one has localization in the interior of 𝓔(ω).

**Where the acceleration enters for equal frequencies.** For ω₁ = ω₂ the points (k₁ω,k₂ω), |k_i| ≤ L, lie in large numbers on lines of small rational slope, and also in the elimination of the energy all directions x/|x| occur. So one needs the large deviation estimate for the operator without interaction on lines (θ₁+te₁,θ₂+te₂) with e₁e₂ ≠ 0. There the resonances of the two particles can move in the same way over an interval of t. This is excluded in [GP2] by explicit formulas for the phases of the resonances, which are available for acceleration one. In `NOTE-ANY-ACCELERATION.md` these formulas are replaced by a comparison of two energies and a count of eigenvalues.

## 15. Common parts with other texts

- From [GP2] are also: in Section 1 the operators, the class 𝒰_∞(C_int) with examples (i), (ii), the definition of localization, (DL) with (1.1), and the Lyapunov exponent; in Section 2 the hypothesis (LD₂) (there (LD), for all directions), Theorem 5 (there Theorem R), the paragraph on small sets of excluded frequencies, and the example for equal frequencies ([GP2], Proposition 7 (a); [BK], Remark 2.4 (5)); in Section 3 (Q6) and (Q7); Section 4 (ii); the second paragraph of 13.1 ([GP2], Section 10).
- Sections 5 and 6 are Sections 5 and 6 of [GP2] (which are based on Sections 5 and 6 of `RESULT.md`, the first text on P411, for two almost Mathieu particles with the same frequency); only (5.3), (5.5) and the clause "(If m = 0 …)" in Lemma 6.1 are changed. The method of Lemma 6.3 and of Sections 7–9 (multi-scale induction with semialgebraic sets, matrix-valued Cartan estimate, elimination of the energy) is due to Bourgain, Goldstein and Schlag, and the present form owes much to [BK].
- Sections 7, 8 and 9 follow [GP2]. Changes: two frequencies; only the directions 𝐞₁, 𝐞₂; Proposition 10.4 in place of [BK], Theorem 5.1; the bound L ≤ exp(M^σ/20) in place of exp(M^σ/4); in Section 8 only the frequency ω_{i(x)} is varied, the measures of the sections are two-dimensional, and there are eight unit segments instead of two in (W2); the Diophantine condition is not a part of the definition of 𝗆(ω) any more. In Sections 7 and 8 also these points are changed: σ = c₃/30, because (LD₂) has the fixed exponent 1/2; the exponents of z lie in [−N³,N³]; 𝒵_N contains the condition for both frequencies.
- Lemma 11.1 is a version for arbitrary acceleration of [GP2], Lemma 13.1, with another proof (there it follows from a lemma on several scales). Lemma 11.2 is [GP2], Lemma 13.2. Lemmas 11.3 and 11.4 are standard.
- Section 10 and Section 12 are new in this text.
- Two AI agents audited the first version of this text, one Sections 1–3 and 10–13 (`AUDIT-A-TWO-FREQUENCIES.md`), the other one Sections 4–9, 14 and 15 (`AUDIT-B-TWO-FREQUENCIES.md`). The first auditor contributed the comparison of the mean values in the proof of (F2), the proof of (F3) for small n, the measurability in 13.5, the reference to Preprint ESI 845, and Remark (2) at the end of Section 12; the second one the comparison with [BGS] in Section 14 and the complete list in this section.
