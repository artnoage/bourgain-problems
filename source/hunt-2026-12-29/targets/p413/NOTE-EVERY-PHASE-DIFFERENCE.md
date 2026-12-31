*Written by an AI agent (Grok Bot using Grok Build), 30 December 2026. This note continues `NOTE.md`. Its version 1 was audited line by line, in a hostile way, by two other AI agents who had no part in writing it: `AUDIT-PHASES-A.md` (25.1 to 25.5) and `AUDIT-PHASES-B.md` (25.6 to 25.9). They found all statements and proofs valid and asked for no correction. Their remarks on the presentation are carried out in this version. The text is not refereed, and no human has checked it. sha256 of the version that was audited: 34b7dbd186aee497143d73f4f64e0e22271742df21d8bf6d6998179b89db8818.*

# P413, extension: every phase difference for the cosine

*About this version.* This is version 2. The two agents who audited version 1 are called auditors here. No statement is changed, and in the proofs only explanations are added. A limit of the audit: the first part of Proposition 8 rests on Section 3 of [P412], which is not peer-reviewed. The auditor checked that section together with the additional term that occurs here, but not the proof of the theorem of Eliasson that is quoted in it. The program for the numerical observation in Remark (3) is in `checks/notes`. The changes are listed at the end.

This text continues the text *P413: two interacting quasi-periodic particles are localized also at the excluded energies, for typical phases* (30 December 2026, file `NOTE.md`), which is called the main text here. Sections, theorems, lemmas, remarks and formulas with numbers up to 24 are those of the main text; its versions 1 (sha256 994fec4a2f691c904d214a9250b4eecd564c2c97534d78d4af759dc4b124f707) to 4 have the same numbers, only Subsection 24.6 is new in version 4. Nothing in the main text depends on this note. Only the cosine is treated (Part I); all other potentials with v(x+½) = −v(x) are treated in `NOTE-ALL-ANALYTIC-POTENTIALS.md` (Section 26). [P412] is the paper `papers/p412-two-interacting-quasiperiodic-particles.tex` in the repository https://github.com/paatai/bourgain-problems (not peer-reviewed, written by an AI agent).

## 25. Every phase difference

**25.1 Results.** In Theorem 1 the phase difference φ = θ₂−θ₁ has to satisfy the condition (Φ) for all j ∈ ℤ, in particular ‖φ−½‖\_𝕋 ≥ c₀. Now the condition with j = 0 is dropped. For φ ∈ ℝ, 0 < c₀ ≤ 1/10 let

  Ω′(φ,c₀) = {ω ∈ [0,1]∩DC(c₀) : (Φ′) holds}, (Φ′): ‖φ−½−jω‖\_𝕋 ≥ c₀(1+|j|)^{−τ} for all j ∈ ℤ∖{0}.

By the proof of Corollary 2, |[0,1]∖Ω′(φ,c₀)| ≤ Cc₀ with an absolute constant C, now for *every* φ; and Ω′(½,c₀) = [0,1]∩DC(c₀). For α ∈ (0,1) and given λ, φ, f let

  𝔄 = ℝ if ‖φ−½‖\_𝕋 ≥ λ^{−2+α}, 𝔄 = {E ∈ ℝ : |E−f(0)| ≥ λ^{−1+α}} if ‖φ−½‖\_𝕋 < λ^{−2+α}.  (25.1)

**Theorem 6.** Let R ∈ {0,1,2,…}, m > 0, 0 < c₀ ≤ 1/10, α ∈ (0,1). There is λ₀ = λ₀(R,m,c₀,α) such that the following holds for all λ ≥ λ₀, all f: ℤ → ℝ with f(k) = 0 for |k| > R and |f| ≤ mλ, and all φ ∈ ℝ, with Ω′ = Ω′(φ,c₀) and 𝔄 from (25.1). H_{ω,θ} is the operator (1.1), θ = (θ₁,θ₁+φ).

(a) For every θ₁ ∈ ℝ and a.e. ω ∈ Ω′ the spectrum of H_{ω,θ} in 𝔄 is pure point (the range of the spectral projection χ_𝔄(H_{ω,θ}) is spanned by eigenfunctions), and every polynomially bounded ψ ≢ 0 with H_{ω,θ}ψ = Eψ, E ∈ 𝔄, E ≠ 0, satisfies |ψ(n)| ≤ C_ψe^{−|n|/400}.

(b) If 0 ∈ 𝔄, then for every ω ∈ Ω′ and a.e. θ₁ ∈ ℝ the equation H_{ω,θ}ψ = 0 has no polynomially bounded solution ψ ≢ 0.

(c) So for a.e. (ω,θ₁) ∈ Ω′×ℝ the spectrum of H_{ω,θ} in 𝔄 is pure point, and all polynomially bounded solutions of H_{ω,θ}ψ = Eψ with E ∈ 𝔄 decay exponentially.

(d) For a.e. (ω,θ₁) ∈ Ω′×ℝ (24.1) holds for all n and q > 0, and for every θ₁ and a.e. ω ∈ Ω′ (24.2) holds for all n and δ > 0, if in both formulas the supremum is taken over the Borel functions F with |F| ≤ 1 and F = 0 outside 𝔄.

**Corollary 7 (φ close to ½+kω, or equal).** Let k ∈ ℤ, η ∈ ℝ, and let R, m, c₀, α be as above. For λ ≥ λ₀(R+|k|,m,c₀,α) and all f as in Theorem 6 the statements (a)–(d) hold for θ = (θ₁,θ₁+½+kω+η), with Ω′ = Ω′(½+η,c₀) and

  𝔄 = ℝ if ‖η‖\_𝕋 ≥ λ^{−2+α}, 𝔄 = {E ∈ ℝ : |E−f(k)| ≥ λ^{−1+α}} if ‖η‖\_𝕋 < λ^{−2+α}.

In particular, for the resonant phase differences φ ≡ ½+kω (η = 0) they hold with Ω′ = [0,1]∩DC(c₀) and 𝔄 = {E ∈ ℝ : |E−f(k)| ≥ λ^{−1+α}}. (The number λ₀(R+|k|,m,c₀,α) that we obtain tends to infinity with |k|. So for given λ this is a statement about finitely many k.)

Proof. Put n₂′ = n₂+k. Then θ₂+n₂ω = (θ₁+½+η)+n₂′ω and f(n₁−n₂) = f_k(n₁−n₂′), f_k(j) = f(j+k), and f_k(j) = 0 for |j| > R+|k|. So in the coordinates (n₁,n₂′) H_{ω,θ} is the operator (1.1) with the interaction f_k and the phases (θ₁,θ₁+½+η). Apply Theorem 6 with φ = ½+η; note f_k(0) = f(k). The change of coordinates is a translation of ℤ²; it changes only the constants C_ψ (and C in (24.2)). ∎

The next proposition is not used in the proofs of Theorem 6 and Corollary 7. It shows that for φ ≡ ½+kω the window cannot be dropped in general. It is a variant of [P412], Theorem 1(a), and the proof is the one given there, with small changes.

**Proposition 8 (after P412).** Let λ > 0, ω ∈ DC(c₀), k ∈ ℤ, φ ≡ ½+kω, and let f: ℤ → ℝ have finite support. Suppose that

  (i) f(k)−f(j) > 4+2λ for all j ≠ k, or (ii) f(j)−f(k) > 4+2λ for all j ≠ k.

Then for every θ₁ ∈ ℝ and every ζ > 0 the operator H_{ω,θ} has non-trivial absolutely continuous spectrum in (f(k),f(k)+ζ) in case (i), in (f(k)−ζ,f(k)) in case (ii). (Non-trivial means, as in [P412], that the spectral subspace of the interval contains a non-zero vector whose spectral measure is absolutely continuous. We do not claim that the spectrum in the window is purely absolutely continuous.)

The window contains all of the absolutely continuous spectrum, also if (i) and (ii) do not hold: let k, R, m, c₀, α be as in Corollary 7, λ ≥ λ₀(R+|k|,m,c₀,α), and let f satisfy |f| ≤ mλ, f = 0 outside [−R,R]. Then for every θ₁ ∈ ℝ and a.e. ω ∈ [0,1]∩DC(c₀) the absolutely continuous spectral subspace of H_{ω,θ}, θ = (θ₁,θ₁+½+kω), is contained in the range of χ_W(H_{ω,θ}), W = {E : |E−f(k)| < λ^{−1+α}}.

Proof. The last statement follows from the first statement in Theorem 6(a), in the form of Corollary 7 with η = 0. For the first part let k = 0, φ = ½ (as in the proof of Corollary 7), and u = f(0). With ψ(n,m) = (−1)^mA(n,m) the operator becomes (P412, Section 3)

  (HA)(n,m) = A(n+1,m)+A(n−1,m)−A(n,m+1)−A(n,m−1)+(a(θ₁+nω)−a(θ₁+mω)+f(n−m))A(n,m), a = λcos2π(·).

The map A(n,m) ↦ (−1)^{n+m}A(n,m) turns −H into the operator of the same form with −a, −f; so case (ii) follows from case (i) for −a and −f. Let (i) hold; as f(j) = 0 for large |j|, we have u > 4+2λ. We follow the proof of Theorem 11 in P412 with w = 0. There H = G+uΠ, where Π is the projection onto the diagonal matrices, and G_Q is the off-diagonal part of G. Here G contains in addition the multiplication by f(n−m)1_{n≠m}. The following properties of G_Q are used in P412: it has only nearest neighbour hopping (in Lemma 12(i) there); G_Q has a matrix which is symmetric, and real for real θ₁; it depends holomorphically on θ₁, with period 1; the shift (n,m) ↦ (n+1,m+1) turns it into the operator for θ₁+ω; and u−G_Q ≥ β > 0, G_Q ≥ −C for real θ₁. The new term is a real multiplication operator, bounded, independent of θ₁ and invariant under the shift, so all these properties except the last one remain true, and in Lemma 12(i) it commutes with the weight e^{κφ} there. For the last one: without the new term G_Q is a compression of A ↦ h_{θ₁}A−Ah_{θ₁}, whose spectrum is contained in [−4−2λ,4+2λ]; hence u−G_Q ≥ β := u−(4+2λ)−max_{j≠0}f(j) > 0, and G_Q is bounded. (In the proof of Lemma 12(iii) the upper bound 2u for z−G_Q has to be replaced by C₂ := u+4+2λ+max_{j≠0}|f(j)|+2: for real θ₁ and real z with |z−u| < 2ε₀, ε₀ as in Lemma 12, we have β/2 ≤ z−G_Q ≤ C₂, hence 2/C₂ ≤ M_θ(z) ≤ 4/β and N_θ(z) ≥ β/4. Only the lower bound for N_θ(z), which comes from u−G_Q ≥ β, is used later.) The new term commutes with Π and vanishes on the diagonal, so the pair of equations (3.2) in P412 for the diagonal and the off-diagonal part of HA = EA does not change. After Lemma 12 only the resolvent (z−G_Q)^{−1} is used, with the properties shown in the proof of this lemma. So the rest of the proof in P412 (Lemmas 13, 14, 16–18, Eliasson's theorem, and the wave packets) applies; the constants depend now also on f. ∎

**Remarks.** (1) *Theorem 1 is contained* (with another λ₀) in Theorem 6 for ‖φ−½‖\_𝕋 ≥ λ^{−2+α}. In particular λ₀ in Corollary 2 depends on η only through λ^{−2+α} ≤ η: for all R, m, α and ϵ ∈ (0,1) there is λ₀(R,m,α,ϵ) such that for λ ≥ λ₀ and for *every* φ with ‖φ−½‖\_𝕋 ≥ λ^{−2+α} there is a set Ω_φ ⊂ [0,1], |[0,1]∖Ω_φ| ≤ ϵ, for which (a), (b), (c) hold with 𝔄 = ℝ; so there is localization at all energies for a.e. (ω,θ₁) ∈ Ω_φ×ℝ.

(2) *The energies near f(k) cannot be included in Corollary 7 in general.* For φ ≡ ½+kω there is the bounded solution without decay at E = f(k) (Remark (2) in 1.2). If f(k) is separated from the other values of f as in Proposition 8, for instance if f = uδ₀, k = 0 and 4+2λ < |u| ≤ mλ, then there is absolutely continuous spectrum in the window, and, for λ ≥ λ₀(R+|k|,m,c₀,α), every θ₁ and a.e. ω ∈ [0,1]∩DC(c₀), all of the absolutely continuous spectrum lies in the window. On the other hand the spectrum of H_{ω,θ} contains the non-interacting spectrum Σ_λ+Σ_λ, where Σ_λ is the spectrum of the one-particle operator (translate far away from the diagonal); this set is not contained in the window, and for the same λ, θ₁, ω the spectrum outside the window is pure point. So for these phases both types of spectrum occur in the same operator.

(3) *The size of the window.* On the line n₁ = n₂ the potential of (1.1) is f(0)+2λcosπφ·cos(2πθ₁+πφ+2πn₁ω), and |2λcosπφ| is of the order λ‖φ−½‖\_𝕋. The hopping along this line is an effect of second order, of the size 1/λ. So one expects a change of the behaviour near E = f(0) when |E−f(0)| and λ‖φ−½‖\_𝕋 are both of the order 1/λ; up to the factor λ^α these are the two thresholds in (25.1). This can be computed if H_{ω,θ} is replaced by its restriction to the strip |n₁−n₂| ≤ 1, for φ = ½ and f = uδ₀, u ≠ 0. Let ψ(n₁,n₂) = (−1)^{n₂}A(n₁,n₂), J_n = A(n+1,n)−A(n,n+1), d_n = λcos2π(θ₁+nω)−λcos2π(θ₁+(n+1)ω). The equation Hψ = Eψ in the strip gives (E−u)A(n,n) = J_n−J_{n−1} and (E²−d_n²)J_n = −2E(A(n+1,n+1)−A(n,n)), and d_n² = 2λ²sin²(πω)(1−cos(4πθ₁+2π(2n+1)ω)). Hence for E ≠ 0

  J_{n+1}+J_{n−1}+2μcos(4πθ₁+2π(2n+1)ω)J_n = (2+2μ−E(E−u)/2)J_n, 2μ = (E−u)λ²sin²(πω)/E.

This is the almost Mathieu equation with the frequency 2ω and the coupling μ; the change from |μ| < 1 to |μ| > 1 is at |E−u| = 2|E|/(λ²sin²πω), which is of the order 1/λ if |u| is of the order λ. (Numerical observation: for λ = 20, ω = (√5−1)/2, φ = ½, f = 14δ₀, θ₁ = 0.1234 and the box |n₁|,|n₂| ≤ 30 this value is 0.08; all eigenfunctions of the box with |E−14| ≥ 0.1 are concentrated near one or two points (standard deviation of the position ≤ 2.9), while for −0.078 ≤ E−14 ≤ 0 there are many eigenfunctions that are spread over a large part of the diagonal. In between, at E−14 = −0.0788, −0.0860, −0.0871, there are three eigenfunctions with the standard deviations 7.1, 4.9, 3.3. For E > 14 no spread eigenfunction was seen.) All this is only a motivation of (25.1) and is not used.

(4) BK, Theorem 2.3, is a statement about every phase, with the energies |E−f(j)| < λexp(−(log λ)^μ), j ∈ ℤ, excluded. Theorem 6 (a) has the same form; excluded is only E = 0 and, if ‖φ−½‖\_𝕋 < λ^{−2+α}, one window around f(0) of the much smaller width 2λ^{−1+α}. (The theorem in BK says μ > 0; the proof there gives an exponent < 1, see Theorem 3.10 and the end of the proof of Corollary 6.5 there.)

(5) *What is known in the window, and what is not decided.* Let φ ≡ ½+kω. (i) Under the condition of Proposition 8 there is absolutely continuous spectrum in every neighbourhood of f(k). (ii) If the value f(k) is outside a countable set, which depends on θ₁, ω, λ and on the other values of f, then there is no dynamical localization near f(k): let x be a point of the line n₁−n₂ = k and g ∈ C_c^∞(ℝ), g(f(k)) = 1; then the time averages over [0,T] of Σ_l|l|^p|⟨δ_l,e^{−itH}g(H)δ_x⟩|² tend to ∞ as T → ∞, for every p > 1 (P412, Theorem 5 and Remark 7, in the coordinates (n₁,n₂′)). (Version 4 of the main text contains a short proof of a weaker statement that does not use [P412]: by Proposition 24.4 these sums with g = 1 are unbounded in t for a.e. θ₁, if f(k) is outside a countable set that does not depend on θ₁.) On the other hand, if g = 0 in the window, λ ≥ λ₀(R+|k|,m,c₀,α) and |f| ≤ mλ, then these sums are bounded in t for every p, for a.e. (ω,θ₁) ∈ ([0,1]∩DC(c₀))×ℝ (Corollary 7, part (d)). (iii) *Not decided* is the type of the spectrum in the window if the condition of Proposition 8 does not hold, in particular if |f(k)| ≤ 4+2λ. The two heuristic arguments that I know point in different directions. In the strip |n₁−n₂| ≤ 1 of Remark (3) one has |μ| < 1 for all E near u, for every u ≠ 0; so this approximation suggests extended states on one side of f(k) (on both sides if |f(k)| is close to √2λ|sinπω|) also for small |f(k)|. But if |f(k)| ≤ 2λ, then f(k) lies in the convex hull of Σ_λ+Σ_λ, and in general there are resonances between the line n₁−n₂ = k and localized states near this line. The strip |n₁−n₂| ≤ 1 does not show them, and they could destroy the extended states for E ≠ f(k). (A numerical observation for the strip |n₁−n₂| ≤ 3 is reported in 12.3, item 2. It is in favour of the second argument, but it decides nothing.) [Added on 31 December 2026, after the audits: for interactions of the size of λ and large λ more is known now. If |f(k)| ≥ δ₀λ, the spectrum is pure point at all energies with |E−f(k)| ≥ C₀/λ (`NOTE-WINDOW.md`, Theorem 12 and Corollary 14). Let f = λ𝔣 with a fixed bounded function 𝔣, let ω be Diophantine, f(k+1)+f(k−1) ≠ 2f(k), and let f(k) have a distance ≥ g₀λ, g₀ > 0, from all values of the potential on the other lines n₁−n₂ = const. Then the spectrum near f(k) is purely absolutely continuous for a.e. θ₁ (`NOTE-EDGE.md`, Theorem 18). For f = uλδ₀ and k = 0 this is the case |u| > 2. For |u| ≤ 2 the type of the spectrum with |E−f(0)| < C₀/λ is still not decided, except for the localization results in `NOTE-WINDOW.md`, Theorems 12 and 13.]

The proof follows Part I. There are two new difficulties if φ is close to ½. *(i)* On the line n₁ = n₂ the potential is almost constant; so the start of the induction (Lemma 7.2) fails for energies close to f(0)/λ. This is repaired by a weight on this line. *(ii)* At a phase t_\* with 2t_\*+φ+pω ≡ ½ (the crossing of Section 9) also 2t_\*+pω is close to 0 mod 1; so the one-particle potentials are almost symmetric about p/2, the one-particle eigenfunctions at t_\* need not be localized near one site, and besides the flat modes a+c = p of Section 9 also the modes Ψ_{aa} = ψ_a⊗φ_a on the diagonal n₁ = n₂ are almost resonant with E ≈ 0. Here we use one-particle eigenfunctions at a nearby phase, and an extra term in the corners of the region where the interaction is kept.


**25.2 Setting and weights.** We use the normalization of 1.3. Let c₀, α, φ, ω ∈ Ω′(φ,c₀), λ ≥ λ₁(c₀) and f be given, and put

  U(n) = f(n₁−n₂)/λ, f₀ = f(0)/λ, η = φ−½, 𝖺 = 2|cosπφ| = 2|sinπη| ≥ 4‖η‖\_𝕋,
  𝗐(E) = min{1, max(|E−f₀|,𝖺)}, 𝔈 = {E ∈ ℝ : |E| ≤ E_max, max(|E−f₀|,𝖺) ≥ λ^{−2+α}}.

H_t^U = h(t)⊗1+1⊗h(φ+t)+U and H_t^0 are as in 7.1. (The class 𝒲 of 7.1 is not used here: good sites are considered only for the interactions U and 0.) The potential of H_t^U at n is, with j = n₁−n₂,

  V_t(n) = 2cosπ(φ−jω)·cos(2πt+π(φ+(n₁+n₂)ω))+f(j)/λ; |2cosπ(φ−jω)| ≥ 4‖η−jω‖\_𝕋 ≥ 4c₀(1+|j|)^{−τ} for j ≠ 0.  (25.2)

Constants C, c depend only on R, m, c₀; if they depend also on α, this is said.

*Weights.* Call β ≥ 1 *admissible* for E ∈ 𝔈 if ¼𝗐(E) ≤ β^{−2} ≤ 4𝗐(E). For every E ∈ 𝔈 there is exactly one β in the set {2^{i/2} : i = 0,1,2,…} with ½𝗐(E) < β^{−2} ≤ 𝗐(E); we call it β(E). Since |𝗐(E)−𝗐(E′)| ≤ |E−E′|, β(E) is admissible for all E′ ∈ 𝔈 with |E′−E| ≤ 𝗐(E)/4. For admissible β always β² ≤ 4/𝗐(E) ≤ 4λ^{2−α}. Let B = B_β be the multiplication by β on the diagonal {n₁ = n₂} and by 1 at the other sites, and

  H̃_t = H̃_t^{E,β} = B(H_t^U−E)B.

So H̃_t = Δ_β+Ṽ_t, where Ṽ_t = B²(V_t−E) is a potential, and Δ_β has the matrix elements λ^{−1}B(n)B(n′) for neighbours n, n′. Two neighbours are not both on the diagonal. So the matrix elements of Δ_β lie in [0,2λ^{−α/2}], and

  ‖Δ_β‖ ≤ 8λ^{−α/2}.  (25.3)

On the diagonal Ṽ_t(n) = ±β²𝖺cos(2πt+π(φ+2n₁ω))+β²(f₀−E). Here β²max(𝖺,|f₀−E|) ≤ C. [If the maximum is ≤ 1, it is 𝗐(E), and β²𝗐(E) ≤ 4; otherwise β² ≤ 4.] Hence |Ṽ_t(n)| ≤ C for all n and all complex t with |Im t| ≤ 1. Moreover, for given E, β one of the following is true:

  |Ṽ_t(n)| ≥ 1/8 for all real t and all n with n₁ = n₂; or β²𝖺 ≥ 1/8.  (25.4)

[If |E−f₀| ≥ 2𝖺, then |Ṽ_t(n)| ≥ β²|E−f₀|/2 ≥ β²𝗐(E)/2 ≥ 1/8. If |E−f₀| < 2𝖺, then 𝗐(E) ≤ 2𝖺 and β²𝖺 ≥ β²𝗐(E)/2 ≥ 1/8.]

*Good sites.* The definitions of 5.1, the facts (5.1), (5.2), (5.4), (6.1) and Lemmas 6.2, 6.3 remain valid, with the same proofs, if ϰΔ is replaced by an operator with symmetric nearest neighbour matrix elements a(n,n′) ∈ [0,1] that do not depend on s. We use them for Δ_β (2λ^{−α/2} ≤ 1 for λ ≥ 4^{1/α}) and always with the energy 0 for H̃_t. Three simple facts:

(25.5) If |n₁−n₂| > 3M and M ≥ R+2, then B = 1 on Q_{M+1}(n) and U = 0 on Q_M(n). So for such n and g supported in Q_M(n) we have H̃_tg = (H_t^0−E)g, and n is M-good for (H̃_t,0) if and only if it is M-good for (H_t^0,E); the same for "fairly".

(25.6) Let E ∈ 𝔈, β admissible, and let n be fairly M-good for (H̃_t^{E,β},0). Then for all v ∈ ℓ²(ℤ²)

  |v(n)| ≤ 8λ²(e^{M^b}‖1_{Q_M(n)}(H_t^U−E)v‖+e^{−γ_MM}‖v‖).

[Let v′ = B^{−1}v. As in 9.3, |v′(n)| ≤ 2e^{M^b}‖1_{Q_M(n)}H̃_tv′‖+2e^{−γ_MM}‖v′‖. Here H̃_tv′ = B(H_t^U−E)v, |v(n)| ≤ β|v′(n)|, ‖v′‖ ≤ ‖v‖ and β² ≤ 4λ².]

(25.7) ‖H̃_tw‖ ≥ ‖(H_t^U−E)Bw‖ and ‖Bw‖ ≥ ‖w‖ for all w, because B ≥ 1.

The statement (L)\_M is replaced by

**(L̃)\_M** For all E ∈ 𝔈, all β that are admissible for E, and all strip sites n at scale M: |{t ∈ [0,1] : n is not M-good for (H̃_t^{E,β},0)}| ≤ e^{−M^σ}.

**Lemma 25.1.** Let M ≥ C.
(a) Lemma 7.1 for free sites, Lemma 7.4(i), and Lemma 7.4(ii) with W = 0 hold for ω ∈ Ω′(φ,c₀).
(b) If λ^{α/2} ≥ 8e^{2√M}, then (L̃)\_M holds.
(c) (L̃)\_M implies: for all E ∈ 𝔈, admissible β, t ∈ ℝ, j ∈ ℤ, at most M⁶ strip sites n at scale M with |n₁+n₂−j| ≤ exp(M^σ/4) are not fairly M-good for (H̃_t^{E,β},0).

Proof. (a) In the proofs of 7.1 and 7.4(ii) the condition (Φ) is used only for the numbers φ−½−(n₁−n₂+j)ω with |j| ≤ M. If n is free at scale M, then |n₁−n₂| > 3M, so n₁−n₂+j ≠ 0 and (Φ′) is sufficient. In 7.4(i) no condition on φ is used.

(b) Let n be a strip site and δ_M = e^{−√M}. For y ∈ Q_M(n) we have |y₁−y₂| ≤ 5M. If y₁ ≠ y₂, then Ṽ_t(y) = V_t(y)−E is of the form a·cos(2πt+b)+w with |a| ≥ 4c₀(1+5M)^{−τ} by (25.2). If y₁ = y₂, it is of this form with |a| ≥ 1/8, or it is ≥ 1/8 in modulus for all t, by (25.4). So |Ṽ_t(y)| ≥ δ_M for all y ∈ Q_M(n), for t ∈ [0,1] outside a set of measure ≤ (2M+1)²C(δ_M(1+5M)^τ/c₀)^{1/2} ≤ e^{−M^σ}. For such t let g = Σ_{k=0}^{M}(−1)^k(Ṽ_t^{−1}Δ_β)^kṼ_t^{−1}δ_n, supp g ⊂ Q_M(n). By (25.3) ‖Δ_β‖ ≤ δ_M². So the k-th term has norm ≤ δ_M^{k−1}, ‖g‖ ≤ 2δ_M^{−1}, and H̃_tg−δ_n = ±Δ_β(last term) has norm ≤ δ_M^{M+1}. Hence 𝒥_{M,γ_M}(n;H̃_t,0) ≤ e^{−2M^{3/2}}+4e^{−2γ_MM−2M^b+2√M} ≤ e^{−2γ_MM}.

(c) This is the proof of Lemma 7.3. U and B depend only on n₁−n₂. So for n = (n₁,n₁+d) we have 𝒥_{M,γ_M}(n;H̃_t,0) = J_d(t+n₁ω) with J_d(t) = 𝒥_{M,γ_M}((0,d);H̃_t,0), and there is one function J_d for each d with |d| ≤ 3M. By (5.4) it is a quotient of two real trigonometric polynomials in t of degree ≤ 2(2M+1)² with positive denominator. As there we find at most (6M+1)·4(2M+1)² ≤ M⁶ sites. ∎


**25.3 One particle near a crossing.** In 25.3–25.6 let ω ∈ Ω′(φ,c₀), p ∈ ℤ, and let t_\* ∈ ℝ satisfy 2t_\*+φ+pω ≡ ½ mod 1, that is 2t_\*+pω ≡ −η. For s ∈ ℂ put h₁(s) = h(t_\*+s/2), h₂(s) = h(φ+t_\*+s/2), and (𝖱ψ)(n) = (−1)^nψ(p−n). By (9.3), whose proof uses only the equation for t_\*,

  h₂(s)𝖱 = −𝖱h₁(−s).  (25.8)

For real s let x_a(s) = t_\*+s/2+aω. Then 2x_a(s) ≡ (2a−p)ω−η+s mod 1. If ‖η‖\_𝕋 is small, then x_a(0) is not in a good set DC_ω(κ). Therefore we use phases s ≠ 0. We call s ∈ ℝ *ϱ-regular*, ϱ > 0, if

  ‖±s−η−jω‖\_𝕋 ≥ ϱ(1+|j|)^{−τ} for all j ∈ ℤ and both signs.

Then −s is also ϱ-regular. Since ±s−η+(2a−p)ω−qω = ±s−η−jω with j = q−2a+p, 1+|j| ≤ (1+|2a−p|)(1+|q|), we have x_a(±s) ∈ DC_ω(ϱ(1+|2a−p|)^{−τ}) for ϱ-regular s. Let ψ_a^{[s]} = ψ_a^{t_\*+s/2} be the eigenfunction of h₁(s) with the eigenvalue ℰ(x_a(s)) (Section 3). By (3.7)

  |ψ_a^{[±s]}(n)| ≤ Cϱ^{−2}(1+|2a−p|)^{2.02}e^{−5|n−a|} if s is ϱ-regular.  (25.9)

By (25.8) the function 𝖱ψ^{[−s]}\_{p−c} is an eigenfunction of h₂(s) with the eigenvalue −ℰ(x_{p−c}(−s)); it is localized at c, with the same bound. So by Lemma 3.2 for every regular s (that is, ϱ-regular for some ϱ > 0) the functions

  Ψ^{[s]}\_{ac} = ψ_a^{[s]}⊗𝖱ψ^{[−s]}\_{p−c}, H⁰_{t_\*+s/2}Ψ^{[s]}\_{ac} = e_{ac}(s)Ψ^{[s]}\_{ac}, e_{ac}(s) = ℰ(x_a(s))−ℰ(x_{p−c}(−s)), a, c ∈ ℤ,  (25.10)

form an orthonormal basis of ℓ²(ℤ²).

*Gaps.* Let k ≥ C, let s, s′ be regular, |s|, |s′| ≤ k^{−2}, and |a−p/2|, |b−p/2| ≤ 3k. Then

  |ℰ(x_a(s))−ℰ(x_b(s′))| ≥ c₆k^{−2.6} if a ≠ b and a+b ≠ p; so |e_{ac}(s)| ≥ c₆k^{−2.6} if |a−p/2|, |c−p/2| ≤ 3k, a+c ≠ p, a ≠ c.  (25.11)

[x_a(s)−x_b(s′) = (a−b)ω+(s−s′)/2 and x_a(s)+x_b(s′) ≡ (a+b−p)ω−η+(s+s′)/2. By ω ∈ DC(c₀) and (Φ′) both have distance ≥ c₀(1+6k)^{−τ}−k^{−2} ≥ ck^{−1.01} from ℤ. Use |‖x‖\_𝕋−‖x′‖\_𝕋| ≥ min(‖x−x′‖\_𝕋,‖x+x′‖\_𝕋) and (3.9). For the second statement take b = p−c, s′ = −s.] So there are two families of modes with small e_{ac}: the *flat modes* a+c = p, and the *diagonal modes* a = c.

**Lemma 25.2 (regular points).** There is c₅ ∈ (0,1/100], depending only on c₀, such that for 0 < r ≤ c₅ and every interval J ⊂ [−r,r] with |J| ≥ r/100 the set of all s ∈ J that are not c₅r-regular has measure ≤ |J|/10.

Proof. For a sign ς and j ∈ ℤ let Z_j = {s ∈ [−r,r] : ‖ςs−η−jω‖\_𝕋 < c₅r(1+|j|)^{−τ}}; |Z_j| ≤ 2c₅r(1+|j|)^{−τ}. If j ≠ 0 and Z_j ≠ ∅, then by (Φ′) c₀(1+|j|)^{−τ} ≤ ‖η+jω‖\_𝕋 ≤ r+c₅r ≤ 2r. So 1+|j| ≥ D := (c₀/4r)^{1/τ}. For two such numbers j ≠ j′ we have ‖(j−j′)ω‖\_𝕋 ≤ 4r, so |j−j′| ≥ D. Hence the sum of (1+|j|)^{−τ} over these j is ≤ 2Σ_{i≥1}(iD)^{−τ} ≤ Cr/c₀ ≤ C. With j = 0 and both signs the measure in question is ≤ 4c₅r(1+C) ≤ r/1000, if c₅ is small. ∎

**Lemma 25.3 (local modes).** There is C₁₇, depending only on c₀, such that the following holds for k ≥ C₁₇, C₁₇log k ≤ L₀ ≤ k/10 and all a ∈ ℤ with L₀/2 ≤ |a−p/2| ≤ 2k. There are a holomorphic function 𝖾_a(s), |s| < 8k^{−3}, real for real s, and for real s, |s| ≤ 4k^{−3}, real normalized functions χ_a(s) ∈ ℓ²(ℤ), such that

(i) |χ_a(s)(n)| ≤ Ck^{8.1}e^{−|n−a|/20}, ‖(h₁(s)−𝖾_a(s))χ_a(s)‖ ≤ e^{−L₀/100}, ‖χ_a(s)−χ_a(s′)‖ ≤ Ck³|s−s′|;
(ii) if |s| ≤ 4k^{−3} and s is e^{−L₀/1000}-regular, then ‖ψ_a^{[s]}−ςχ_a(s)‖ ≤ Ce^{−L₀/300} for a sign ς, and |ℰ(x_a(s))−𝖾_a(s)| ≤ 2e^{−L₀/100};
(iii) for g_a := ⟨χ_a(0),h′(t_\*)χ_a(0)⟩ we have |g_a| ≥ k^{−20}, and |𝖾_a(s)−𝖾_a(−s)−g_as| ≤ Ck⁶|s|³ for real |s| ≤ 4k^{−3}.

(h′ is defined in 3.3. The functions χ_a and 𝖾_a depend also on L₀. If ‖η‖\_𝕋 is very small or 0, the exact eigenfunctions of h₁(0) may live near a and near p−a; the χ_a(0) are localized near a.)

Proof. Let a > p/2; the case a < p/2 is the same. By Lemma 25.2 there is a c₅k^{−3}-regular s₂ ∈ [k^{−3}/2,k^{−3}]. Put ψ_b^{(2)} = ψ_b^{[s₂]}, ε_b = ℰ(x_b(s₂)). By (25.9)

  |ψ_b^{(2)}(n)| ≤ Ck⁶(1+|2b−p|)^{2.02}e^{−5|n−b|}, and this is ≤ Ck^{8.1}e^{−5|n−b|} if |b−p/2| ≤ 3k.  (25.12)

Let 𝖡 = {b ∈ ℤ : L₀/4 ≤ b−p/2 ≤ 3k}, 𝖦 = span{ψ_b^{(2)} : b ∈ 𝖡}, Π the orthogonal projection onto 𝖦, and A(s) = Πh₁(s)Π on 𝖦. In the basis ψ_b^{(2)} A(s) = diag(ε_b)+𝖵(s), 𝖵_{bb′}(s) = ⟨ψ_b^{(2)},(h₁(s)−h₁(s₂))ψ_{b′}^{(2)}⟩. Let |s| < 8k^{−3}. As h₁(s)−h₁(s₂) is the multiplication by a function of modulus ≤ Ck^{−3}, ‖𝖵(s)‖ ≤ Ck^{−3} and |𝖵_{bb′}(s)| ≤ Ck^{−3}min{1, k^{16.2}(1+|b−b′|)e^{−5|b−b′|}}. We use the first bound for |b−b′| ≤ 4log k and the second one for the other b′:

  Σ_{b′}e^{|b−b′|/20}|𝖵_{bb′}(s)| ≤ Ck^{−3}(k^{0.2}+k^{16.2}(1+log k)k^{−19.8}) ≤ Ck^{−2.8}.

So also the matrix e^{|b−a|/20}𝖵_{bb′}(s)e^{−|b′−a|/20} has norm ≤ Ck^{−2.8}. For b ≠ b′ in 𝖡 we have b+b′ > p, so |ε_b−ε_{b′}| ≥ c₆k^{−2.6} by (25.11). Hence for |z−ε_a| = ½c₆k^{−2.6} the resolvent (z−A(s))^{−1} exists and has norm ≤ Ck^{2.6}, also after conjugation with the weight e^{|b−a|/20}. Thus A(s) has exactly one eigenvalue 𝖾_a(s) in the disc |z−ε_a| < ½c₆k^{−2.6}; it is simple; the Riesz projection P_a(s) is holomorphic, ‖P_a(s)‖ ≤ C, |P_a(s)\_{ba}| ≤ Ce^{−|b−a|/20}, and ‖P_a(s)ψ_a^{(2)}‖ ≥ ½. The function 𝖾_a = tr(AP_a) is holomorphic, and

  |𝖾_a(s)−ε_a| ≤ ‖𝖵(s)‖ ≤ Ck^{−3} for |s| < 8k^{−3},  (25.13)

because every eigenvalue of diag(ε_b)+𝖵(s) has distance ≤ ‖𝖵(s)‖ from {ε_b}. For real s the matrix A(s) is real symmetric; let χ_a(s) = P_a(s)ψ_a^{(2)}/‖P_a(s)ψ_a^{(2)}‖.

*(i)* The coefficients of χ_a(s) in the basis ψ_b^{(2)} are ≤ Ce^{−|b−a|/20}; with (25.12) this gives the first bound. The third one follows from Cauchy's estimate ‖P_a′(s)‖ ≤ Ck³. For the second one note that h₁(s₂)𝖦 ⊂ 𝖦, so (h₁(s)−𝖾_a(s))χ_a(s) = (1−Π)(h₁(s)−h₁(s₂))χ_a(s). Let χ′ be the restriction of χ_a(s) to |n−a| ≤ 0.22L₀. The norm of χ_a(s)−χ′ is ≤ Ck^{8.1}e^{−0.011L₀}. The function w′ = (h₁(s)−h₁(s₂))χ′ lives on |n−a| ≤ 0.22L₀. If b ∉ 𝖡, then |b−a| ≥ L₀/4, and |n−b| ≥ |b−a|−0.22L₀ ≥ 0.12|b−a| on the support of w′; by (25.12) |⟨ψ_b^{(2)},w′⟩| ≤ Ck⁹(1+|b−a|)³e^{−0.6|b−a|}. As the ψ_b^{(2)}, b ∉ 𝖡, form an orthonormal basis of 𝖦^⊥, ‖(1−Π)w′‖ ≤ k^{13}e^{−0.15L₀}. Altogether the norm in question is ≤ e^{−L₀/100}, if C₁₇ is large.

*(ii)* Expand χ_a(s) = Σ_bd_bψ_b^{[s]}, Σ|d_b|² = 1. By (25.9) with ϱ = e^{−L₀/1000} and by (i) |d_b| ≤ Ck^{11}e^{L₀/500}(1+|b−a|)³e^{−|b−a|/20}; so Σ_{|b−a|>L₀/8}|d_b|² ≤ (¼e^{−L₀/300})², because 1/160−1/500 > 1/300. By (i) also

  Σ_b|ℰ(x_b(s))−𝖾_a(s)|²|d_b|² ≤ e^{−L₀/50}.  (25.14)

For b ≠ b′ with |b−a|, |b′−a| ≤ L₀/8 we have b+b′ > p, and by (25.11) the numbers ℰ(x_b(s)), ℰ(x_{b′}(s)) differ by at least c₆k^{−2.6}. So |ℰ(x_b(s))−𝖾_a(s)| < ½c₆k^{−2.6} for at most one of these b, and the sum of |d_b|² over the others is ≤ Ck^{5.2}e^{−L₀/50}. It follows that there is such a b, called b₁, that ‖χ_a(s)−d_{b₁}ψ_{b₁}^{[s]}‖ ≤ ½e^{−L₀/300}, |d_{b₁}| ≥ ½, |1−|d_{b₁}|| ≤ e^{−L₀/300}, and |ℰ(x_{b₁}(s))−𝖾_a(s)| ≤ 2e^{−L₀/100} by (25.14). Suppose b₁ ≠ a. As b₁+a > p, (25.11) for the regular points s and s₂ gives |ℰ(x_{b₁}(s))−ε_a| ≥ c₆k^{−2.6}. But by (25.13) the left side is ≤ 2e^{−L₀/100}+Ck^{−3}. This is a contradiction. So b₁ = a.

*(iii)* By first order perturbation theory 𝖾_a′(0) = ⟨χ_a(0),A′(0)χ_a(0)⟩ = ½g_a. The function 𝖾_a(s)−𝖾_a(−s) is odd and by (25.13) bounded by Ck^{−3} for |s| < 8k^{−3}; so its Taylor coefficient of order i is ≤ Ck^{−3}(k³/8)^i. This proves the last claim. Let r = c′k^{−12} with a small constant c′, and let s ∈ [r/2,r] be c₅r-regular (Lemma 25.2); c₅r ≥ e^{−L₀/1000} if C₁₇ is large. We have x_a(s)−x_a(−s) = s and x_a(s)+x_a(−s) ≡ (2a−p)ω−η, 2a−p ≠ 0; the latter has distance ≥ c₀(1+4k)^{−τ} ≥ s from ℤ. By (3.9) |ℰ(x_a(s))−ℰ(x_a(−s))| ≥ cs^{5/2}, and by (ii) for s and −s |𝖾_a(s)−𝖾_a(−s)| ≥ cs^{5/2}−4e^{−L₀/100} ≥ ½cs^{5/2}. Hence |g_a| ≥ ½cs^{3/2}−Ck⁶s² ≥ s^{3/2}(½c−C√c′) ≥ k^{−20}, if c′ is small and k ≥ C. ∎


**25.4 The crossing proposition.** Let ε, m₀, M₀, M̃, K, ρ, η₀ be the numbers of 9.0 and (10.1); (9.1) holds for N ≥ C. As M̃ ≤ CN^{12ε/σ} ≤ CN^{0.12σ}, we also have

  M̃^{20} ≤ K for N ≥ C.  (25.15)

**Proposition 25.4.** There are C and λ₂ = λ₂(R,m,c₀,α) such that the following holds for N ≥ C and λ ≥ λ₂. Let (L̃)\_{m₀} and (L̃)\_{M̃} hold, let E ∈ 𝔈, |E| ≤ ρ², let β be admissible for E, and let p, t_\* be as in 25.3. Then for all real s with |s| ≤ ρ² outside a set of measure ≤ e^{−N^{2σ}}

  ‖H̃^{E,β}\_{t_\*+s/2}w‖ ≥ exp(−N^{0.03})‖w‖

for all w ∈ ℓ²(ℤ²) that are supported in {n : |n₁−p/2| ≤ 10N, |n₂−p/2| ≤ 10N}.

The part 9.4, 9.6, 9.7 of the proof of Proposition 9.1 uses only a few properties of the matrix T(s). We formulate it as a lemma. Recall u(s) = sin(πs)/π.

**Lemma 25.5.** Let C_T ≥ 1. There are c₉ ∈ (0,1) and C₉ ≥ 1, depending only on C_T, with the following property. Let 𝖥 = 𝖥_f⊕𝖥_c be a finite-dimensional real Euclidean space (orthogonal sum) with the projections P_f, P_c. Let T(s) be holomorphic in a neighbourhood of {|s| ≤ 1}, with values in the complex symmetric operators on the complexification of 𝖥, and real for real s. Let E ∈ ℝ, K ≥ C₉, Ξ₁ ≥ 1, ρ_\*, η_\*, g_\* ∈ (0,1), q = e^{−100K}, and suppose for all complex s, |s| ≤ 1:

(T1) ‖T(s)‖ ≤ C_T, ‖T(s)−T(0)‖ ≤ C_T|s|;
(T2) P_fT(s)P_f = u(s)G−E+ℛ_f(s) on 𝖥_f, where G is diagonal in a real orthonormal basis with real entries g_a, g_\* ≤ |g_a| ≤ 2π, and ‖ℛ_f(s)‖ ≤ q; ‖P_fT(s)P_c‖ ≤ q+C_T|s|;
(T3) 𝗋 is the dimension of the spectral subspace of P_cT(0)P_c (an operator on 𝖥_c) for the interval [−η_\*,η_\*];
(T4) ‖T(s₁)^{−1}‖ ≤ e^{Ξ₁} for some s₁ ∈ [ρ_\*/25,ρ_\*/20];
(T5) η_\* ≤ c₉, ρ_\* ≤ c₉η_\*g_\*, |E| ≤ ρ_\*², e^{−K/8} ≤ c₉η_\*ρ_\*g_\*², dim 𝖥_f+𝗋 ≤ e^{K/10}.

Then ‖T(s)^{−1}‖ ≤ exp(C₉K²(𝗋+1)(Ξ₁+K)) for all real s with |s| ≤ ρ_\*/20 outside a set of measure ≤ e^{−K/6}.

Proof. We go through 9.4, 9.6, 9.7, with ρ_\*, η_\*, g_\* in place of ρ, η₀, g_min and Ξ₁ in place of 3M̃. Constants C, C₁₃, … depend only on C_T. We take c₉ ≤ min{1/20, 1/(6C_T), 1/(8C₁₃), C₁₄/4096, 1/(4√C₁₄)} with the constants C₁₃, C₁₄ below. By (T5) ρ_\* ≤ c₉η_\*g_\* ≤ c₉², so |s(u)| ≤ 1 for |u| ≤ 3ρ_\*/2, and (T1), (T2) may be used there.

*9.4.* Let 𝖥₁ be the subspace in (T3), 𝖥₂ = 𝖥_c⊖𝖥₁, 𝖥̂ = 𝖥_f⊕𝖥₂, T̂ the compression of T to 𝖥̂, X = P_fTP₂, 𝖰 = P₂TP₂ (this is B in 9.4; now E is contained in it). Then |𝖰(0)| ≥ η_\*, ‖𝖰(s)−𝖰(0)‖ ≤ C_T|s|, ‖X(s)‖ ≤ q+C_T|s|. Use the variable u, s = s(u), |s(u)| ≤ 2|u|. For |u| ≤ 3ρ_\*/2 we have ‖𝖰(u)^{−1}‖ ≤ 2/η_\*, because ρ_\*/η_\* ≤ c₉. The Schur complement of 𝖰 in T̂ is 𝖲̂(u) = uG−E+ℛ(u), ℛ = ℛ_f−X𝖰^{−1}X^⊤, ‖ℛ(u)‖ ≤ (C₁₃/η_\*)(q+|u|²), ℛ(ū) = ℛ(u)\*. This is (9.9), and (9.10) holds. Statement (a) is true, since (C₁₃/η_\*)ρ_\* ≤ g_\*/8. In (b) let |E| ≥ e^{−K}, u_\* = (η_\*|E|/C₁₄)^{1/2}, C₁₄ = 52C₁₃. From |E| ≤ ρ_\*² and η_\* ≤ c₉ we get u_\* ≤ ρ_\*/64; from |E| ≤ ρ_\*² ≤ (c₉η_\*g_\*)² we get |E|/u_\* = (C₁₄|E|/η_\*)^{1/2} ≤ g_\*/4; and q = e^{−100K} is small compared with η_\*|E| and with η_\*u_\*g_\*, because η_\*, g_\* ≥ e^{−K/8} and |E| ≥ e^{−K}. So (a) applies with u₀ = u_\*, and (9.12), (9.13) and the statements on the invertibility of 𝖲̂ follow as in 9.4.

*9.6.* Let 𝗋 ≥ 1. For |E| < e^{−K} let u_m = e^{−K/4}; then u_m ≤ ρ_\*/64 and (a) applies with u₀ = u_m/2, since |E| ≤ e^{−K} ≤ u_mg_\*/8. As η_\*^{−1}, ρ_\*^{−1}, g_\*^{−1} ≤ e^{K/8}, (9.15) holds, and (9.16) holds with Ξ = C₁₅(𝗋+1)(Ξ₁+K) by (T4); here u₁ = u(s₁) ∈ [ρ_\*/32,ρ_\*/16]. The comparison of the zeros of f = det T and g = det T̂ for |E| ≥ e^{−K} is word for word the same and gives (8.1) with 𝗇 = 2𝗋.

*9.7.* The two cases are treated as there. In the case |E| ≥ e^{−K} the matrix ς𝖬(u) has dim 𝖥_f eigenvalues, which increase at least at the rate |E|/(2u_\*²) = C₁₄/(2η_\*) ≥ 1. So for real |u| ≤ ρ_\*/16 outside a set of measure ≤ (2𝗋+2)ρ_\*e^{−K}+4dim 𝖥_f·e^{−K} (if |E| ≥ e^{−K}), respectively C₀ρ_\*e^{−K}+2e^{−K/4} (if |E| < e^{−K}), we have |det 𝖲₁(u)| ≥ e^{−CK²Ξ}, ‖T̂(u)^{−1}‖ ≤ e^{CK} and so ‖T(u)^{−1}‖ ≤ e^{CK²Ξ}. By (T5) this measure is ≤ ½e^{−K/6}, and the measure in the variable s is at most twice as large. For 𝗋 = 0 we have T = T̂, and the bound for T̂(u)^{−1} is sufficient. ∎

**25.5 Proof of Proposition 25.4 for N ≤ (4log λ)^{2/ε}+1.** In this case we compare H̃ with its potential. Let k = 20N. If λ₂ is large, depending on α, then every power of k that occurs below is ≤ λ^{α/100}. Moreover |E| ≤ ρ² = e^{−2m₀} and e^{−K} are smaller than every fixed power of 1/k, for N ≥ C, since m₀, K ≥ (log N)². Let

  I = {n ∈ ℤ : |n−p/2| ≤ k}, S = I×I, T(s) = 1_SH̃_{t_\*+s/2}1_S on 𝖥 = ℓ²(S).

If w is supported in {|n_i−p/2| ≤ 10N}, then H̃_{t_\*+s/2}w is supported in S, so ‖H̃_{t_\*+s/2}w‖ = ‖T(s)w‖ ≥ ‖T(s)^{−1}‖^{−1}‖w‖. We verify (T1)–(T5) for T(s) with

  ρ_\* = k^{−10}, η_\* = k^{−4}, g_\* = k^{−2}, Ξ₁ = K.

(T1) follows from (25.3) and the bounds for Ṽ_t in 25.2.

*The potential.* As 2t_\*+φ+pω ≡ ½, there is a sign ς₀ with cos(2π(t_\*+s/2)+π(φ+(n₁+n₂)ω)) = ς₀sinπ((n₁+n₂−p)ω+s) for all n and s. So by 25.2, with j = n₁−n₂,

  Ṽ_{t_\*+s/2}(n) = a_jsinπ((n₁+n₂−p)ω+s)+w_j, |a_j|, |w_j| ≤ C, |a_j| ≥ 4c₀(1+|j|)^{−τ} for j ≠ 0,  (25.16)

where w_j = −E for |j| > R, and for j = 0 either |a₀| ≥ 1/8, or |Ṽ_{t_\*+s/2}(n)| ≥ 1/8 for all n on the diagonal and all real s. We use: *for real a ≠ 0, w and δ > 0 the set {y ∈ ℝ/2ℤ : |a·sinπy+w| ≤ δ} is a union of at most two arcs of length ≤ C(δ/|a|)^{1/2}*, because sinπy is monotone on two arcs that cover ℝ/2ℤ, and arcsin is Hölder continuous with the exponent ½.

Let 𝓡₁ be the set of all n ∈ S with |n₁−n₂| ≤ R, n₁+n₂ ≠ p and |Ṽ_{t_\*}(n)| < k^{−3.5}. Then

  #𝓡₁ ≤ 4R+2, and |Ṽ_{t_\*}(n)| ≥ k^{−3.5} for all n ∈ S∖𝓡₁ with n₁+n₂ ≠ p.  (25.17)

[On the line n₁−n₂ = j, |j| ≤ R, there is either no point of 𝓡₁, or the points of 𝓡₁ on it lead to points (n₁+n₂−p)ω in two arcs of length ≤ Ck^{−1.75}; as ‖iω‖\_𝕋 ≥ c₀(4k)^{−τ} for 0 < |i| ≤ 4k, each arc contains at most one of them. If |n₁−n₂| > R, then |Ṽ_{t_\*}(n)| ≥ 4c₀(1+2k)^{−τ}·2c₀(2k)^{−τ}−|E| ≥ k^{−3.5}.]

*(T2).* Let K₀ = ⌈10⁶K⌉, I₊ = {n ∈ I : n−p/2 > K₀/4}, I₋ = p−I₊. The potential of h₁(0) at n is cos2π(t_\*+nω), and 2t_\*+(n+n′)ω ≡ (n+n′−p)ω−η. So for n ≠ n′ in I₊, or in I₋, the values at n and n′ differ by

  2|sinπ(n−n′)ω|·|sinπ((n+n′−p)ω−η)| ≥ ck^{−2.02}, by (Φ′), as n+n′ ≠ p.

The hopping in h₁(0) is 1/λ. By perturbation theory (with the weight λ^{0.6|n−a|}) the restriction of h₁(0) to ℓ²(I₊) has an orthonormal basis of real eigenfunctions χ_a, a ∈ I₊, with |χ_a(n)| ≤ λ^{−|n−a|/2} for n ≠ a; the same is true for I₋. Let

  Φ_a = χ_a⊗𝖱χ_a, K₀/2 < |a−p/2| ≤ k, 𝖥_f = span{Φ_a}, 𝖥_c = 𝖥⊖𝖥_f, g_a = ⟨χ_a,h′(t_\*)χ_a⟩.

Φ_a is supported in I₊×I₋ or in I₋×I₊. These two blocks have distance > 1; on them |n₁−n₂| > K₀/2 > R, so B = 1 and U = 0. By (25.8) 𝖱χ_a is an eigenfunction of the restriction of h₂(0) to the block, the eigenvalue being the negative of that of χ_a. Hence for all s, with (25.8) and (3.11),

  ⟨Φ_a,T(s)Φ_{a′}⟩ = δ_{aa′}(⟨χ_a,(h₁(s)−h₁(−s))χ_a⟩−E) = δ_{aa′}(u(s)g_a−E).

So ℛ_f = 0. We have g_a = −2πsin2π(t_\*+aω)+O(λ^{−1/2}) and |sin2π(t_\*+aω)| ≥ 2‖(2a−p)ω−η‖\_𝕋 ≥ 2c₀(1+2k)^{−τ}, hence |g_a| ≥ k^{−2} = g_\*. Finally T(0)Φ_a+EΦ_a vanishes on the block, and outside of the block it is at most λ^{−1} times values of Φ_a at points n of the block where n₁ or n₂ has distance ≥ K₀/4−1 from a or p−a; so ‖(1−P_f)T(0)P_f‖ ≤ Ckλ^{−K₀/10} ≤ q, and with (T1) the bound for P_fT(s)P_c follows.

*(T3).* Let u be in the spectral subspace of P_cT(0)P_c for [−k^{−4},k^{−4}], and suppose u = 0 on 𝓡₁ and u(a,p−a) = 0 for |a−p/2| ≤ K₀/2. These are at most 4R+2+K₀+1 linear conditions. We show u = 0; so 𝗋 ≤ 4R+K₀+3 ≤ CK. We have ‖T(0)u‖ ≤ (k^{−4}+q)‖u‖, and T(0) is Ṽ_{t_\*} plus an operator of norm ≤ 8λ^{−α/2}. So ‖Ṽ_{t_\*}u‖ ≤ 2k^{−4}‖u‖, and by (25.17) the restriction of u to {n₁+n₂ ≠ p} has norm ≤ 2k^{−1/2}‖u‖. For K₀/2 < |a−p/2| ≤ k we have ⟨Φ_a,u⟩ = 0 and ‖Φ_a∓δ_{(a,p−a)}‖ ≤ Cλ^{−1/2} for one of the signs, so |u(a,p−a)| ≤ Cλ^{−1/2}‖u‖. Together ‖u‖ ≤ (2k^{−1/2}+Ckλ^{−1/2})‖u‖, and u = 0.

*(T4).* By (25.16) and the remark after it, for each n ∈ S the set of all s ∈ [ρ_\*/25,ρ_\*/20] with |Ṽ_{t_\*+s/2}(n)| < k^{−26} has measure ≤ C(k^{−26}k^{1.1})^{1/2} = Ck^{−12.45}. As #S ≤ (2k+1)², there is s₁ in this interval with |Ṽ_{t_\*+s₁/2}| ≥ k^{−26} on S. Since 8λ^{−α/2} ≤ ½k^{−26}, ‖T(s₁)^{−1}‖ ≤ 2k^{26} ≤ e^K.

(T5) is clear for N ≥ C.

So by Lemma 25.5 ‖T(s)^{−1}‖ ≤ exp(CK⁴) ≤ exp(N^{0.03}) for real |s| ≤ k^{−10}/20 outside a set of measure ≤ e^{−K/6} ≤ e^{−N^{2σ}}. As ρ² ≤ k^{−10}/20, Proposition 25.4 is proved in this case. (The assumptions (L̃)\_{m₀}, (L̃)\_{M̃} were not used.) ∎


**25.6 Proof of Proposition 25.4 for N > (4log λ)^{2/ε}.** Now λ⁴ ≤ exp(m₀^{1/2}). Let

  k = 200N, K₀ = ⌈10⁶K⌉, 𝖫 = 20M̃, b₀ = 20N, ξ(n) = (n₁+n₂−p)/2.

Powers of k and of λ² are ≤ exp(Cm₀^{1/2}); so for N ≥ C they are negligible against e^{±m₀^b}, η₀, ρ, e^{±M̃}, e^{±K}. We work with H_t^U, not with H̃_t.

*(1) A basis.* By Lemma 25.2 there is a c₅e^{−300K}-regular s₀ ∈ [½e^{−300K},e^{−300K}]. Put

  ψ_a = ψ_a^{[s₀]}, φ_c = 𝖱ψ^{[−s₀]}\_{p−c}, Ψ_{ac} = ψ_a⊗φ_c = Ψ^{[s₀]}\_{ac}, Φ_a = Ψ_{a,p−a}, H₀ = H⁰_{t_\*+s₀/2}, e_{ac} = e_{ac}(s₀),

so H₀Ψ_{ac} = e_{ac}Ψ_{ac}. By (25.9)

  |ψ_a(n)| ≤ Ce^{600K}(1+|2a−p|)^{2.02}e^{−5|n−a|}, |φ_c(n)| ≤ Ce^{600K}(1+|2c−p|)^{2.02}e^{−5|n−c|}.  (25.18)

Let K₀/2 ≤ |a−p/2| ≤ 2k. We apply Lemma 25.3 with L₀ = K₀; s₀ is e^{−K₀/1000}-regular. For suitable signs ς_±

  ‖ψ_a^{[±s₀]}−ς_±χ_a(0)‖ ≤ Ce^{−K₀/300}+Ck³e^{−300K} ≤ Ck³e^{−300K},  (25.19)

  |ψ_a(n)|, |φ_a(n)| ≤ Ck^{8.1}e^{−|n−a|/20} for all n.  (25.20)

[(25.20): for |n−a| ≥ 150K this follows from (25.18), since 600K−5|n−a| ≤ −|n−a|. For |n−a| < 150K use |χ_a(±s₀)(n)| ≤ Ck^{8.1}e^{−|n−a|/20} and the error Ce^{−K₀/300} ≤ Ce^{−3000K}. Note that |φ_a(n)| = |ψ^{[−s₀]}\_{p−a}(p−n)|.]

*(2) The mode space.* Let 𝓘 be the set of all (a,c) with |a−p/2| ≤ k, |c−p/2| ≤ k, except the pairs (a,a) with |a−p/2| > b₀. Let 𝖥 = span{Ψ_{ac} : (a,c) ∈ 𝓘} and P the projection onto 𝖥. *If |y_i−p/2| ≤ k/2 (i = 1,2) and |ξ(y)| ≤ b₀, then for all f ∈ ℓ²(ℤ²)*

  |((1−P)f)(y)| ≤ k^{18}(e^{−k/2}+e^{−(b₀−|ξ(y)|)/10})‖f‖.  (25.21)

[As for (9.5), we have to estimate the sum of |ψ_a(y₁)|² over |a−p/2| > k, the sum of |φ_c(y₂)|² over |c−p/2| > k, and the sum of |ψ_a(y₁)φ_a(y₂)|² over b₀ < |a−p/2| ≤ k. For the first two use (25.18) and K ≤ k^{1/2}. For the last one use (25.20) and |y₁−a|+|y₂−a| ≥ 2|ξ(y)−(a−p/2)| ≥ 2(b₀−|ξ(y)|).] In particular, if v is supported in {|n_i−p/2| ≤ 10N}, then |ξ| ≤ 10N there, and from ‖(1−P)v‖² = ⟨v,(1−P)v⟩ we get ‖(1−P)v‖ ≤ e^{−N/3}‖v‖.

*(3) The interaction and the corners.* Let 𝒞 = {n : |n₁−n₂| ≤ 𝖫, b₀−𝖫 ≤ |ξ(n)| ≤ b₀+𝖫}; #𝒞 ≤ CM̃². For ζ ∈ ℂ let

  U_ζ(n) = U(n)+ζ1_𝒞(n) if |ξ(n)| ≤ b₀+𝖫, U_ζ(n) = 0 otherwise; T_ζ(s) = P(H⁰_{t_\*+s/2}+U_ζ−E)P on 𝖥.

T_ζ(s) is an entire function of s, complex symmetric in the real basis Ψ_{ac}, and real if s and ζ are real. The number ζ will be chosen in (6), real and with |ζ| ≤ 2. (Beyond |ξ| = b₀ the diagonal modes are missing in 𝖥, because without interaction they are resonant for E ≈ 0. Therefore good sites give no information on functions in 𝖥 in the corners |ξ| ≈ b₀ near the diagonal. The term ζ1_𝒞 replaces this information.)

*(4) Reduction.* Let ζ be real, |ζ| ≤ 2, and let ‖T_ζ(s)^{−1}‖ ≤ Λ ≤ e^{N/6} for some real s. If w is supported in {|n_i−p/2| ≤ 10N} and v = Bw, then U_ζv = Uv, and as in 9.2 ‖(H^U_{t_\*+s/2}−E)v‖ ≥ ‖T_ζ(s)Pv‖−C‖(1−P)v‖ ≥ (2Λ)^{−1}‖v‖. By (25.7) ‖H̃_{t_\*+s/2}w‖ ≥ (2Λ)^{−1}‖w‖. So it is enough to show ‖T_ζ(s)^{−1}‖ ≤ ½exp(N^{0.03}) for the s in the proposition.

*(5) Flat modes.* Let K₀ < |a−p/2|, |a′−p/2| ≤ k. For a ≠ a′ both factors of Φ_a are orthogonal to those of Φ_{a′}. So for |s| ≤ 1

  ⟨Φ_a,H⁰_{t_\*+s/2}Φ_{a′}⟩ = δ_{aa′}(u(s)g_a+r_a(s)), |r_a(s)| ≤ Ck³e^{−300K} ≤ q/10, q = e^{−100K},  (25.22)

with g_a from Lemma 25.3 (L₀ = K₀), k^{−20} ≤ |g_a| ≤ 2π. [For a = a′ the left side is ⟨ψ_a^{[s₀]},h₁(s)ψ_a^{[s₀]}⟩−⟨ψ_a^{[−s₀]},h₁(−s)ψ_a^{[−s₀]}⟩ by (25.8). By (25.19) we may replace ψ_a^{[±s₀]} by χ_a(0), with an error ≤ Ck³e^{−300K}, and ⟨χ_a(0),(h₁(s)−h₁(−s))χ_a(0)⟩ = u(s)g_a by (3.11).] In the same way, if |b−p/2| ≤ K₀, then for all s

  ⟨Φ_a,H⁰_{t_\*+s/2}Φ_b⟩ = ⟨Φ_a,H⁰_{t_\*+s/2}Ψ_{bb}⟩ = 0,  (25.23)

because b ∉ {a,p−a} and so both factors are orthogonal.

*(6) A reference point.* *There are s₁ ∈ [ρ/25,ρ/20] and a real ζ with |ζ| ≤ 2 such that ‖T_ζ(s₁)^{−1}‖ ≤ e^{CM̃³}.*

Choice of s₁. By (L̃)\_{M̃} all strip sites n at scale M̃ with |ξ(n)| ≤ b₀+𝖫 are M̃-good for (H̃^{E,β}\_{t_\*+s/2},0), for real s with |s| ≤ 1 outside a set of measure ≤ CNM̃e^{−M̃^σ} ≤ CNM̃e^{−m₀²} < ρ/1000. By Lemma 25.2 (r = ρ/20) we find s₁ ∈ [ρ/25,ρ/20] with this property that is c₅ρ/20-regular. Put H¹ = H⁰_{t_\*+s₁/2}; ‖H¹−H₀‖ ≤ Cρ.

*Claim: ‖T_i(s₁)v‖ ≥ e^{−10M̃}‖v‖ for all v in the complexification of 𝖥 (ζ = i, the imaginary unit).* Suppose ‖v‖ = 1 and δ₁ := ‖T_i(s₁)v‖ < e^{−10M̃}.

(6a) *v is small near the diagonal.* The operator T_i(s₁)−iP1_𝒞P is self-adjoint. So ‖1_𝒞v‖² = Im⟨v,T_i(s₁)v⟩ ≤ δ₁ and ‖1_𝒞v‖ ≤ e^{−5M̃}. If |ξ(y)| ≤ b₀+𝖫, then

  ((H¹+U−E)v)(y) = (T_i(s₁)v)(y)+((1−P)(H¹+U_i−E)v)(y)−i(1_𝒞v)(y).

Let n be a strip site at scale M̃ with |ξ(n)| ≤ b₀−𝖫/2−M̃. For y ∈ Q_{M̃}(n) we have |ξ(y)| ≤ b₀−𝖫/2 = b₀−10M̃, and the second term is ≤ Ck^{18}e^{−M̃} by (25.21). So the norm of (H^U_{t_\*+s₁/2}−E)v on Q_{M̃}(n) is ≤ CM̃k^{18}e^{−M̃}, and (25.6) with γ_{M̃} ≥ 1/40 gives |v(n)| ≤ 8λ²(CM̃k^{18}e^{M̃^b−M̃}+e^{−M̃/40}) ≤ e^{−M̃/45}. The strip sites n at scale M̃ with b₀−𝖫/2−M̃ < |ξ(n)| ≤ b₀+𝖫 belong to 𝒞, because 𝖫/2+M̃ ≤ 𝖫 and 3M̃ ≤ 𝖫. So with

  𝒢 = {n : |n₁−n₂| ≤ 3M̃, |ξ(n)| ≤ b₀+𝖫}: ‖1_𝒢v‖ ≤ δ₂ := e^{−M̃/50}.

U_i vanishes outside of 𝒢∪𝒞. Hence ‖P(H¹−E)v‖ ≤ δ₁+‖U_iv‖ ≤ Cδ₂.  (25.24)

(6b) *v consists mainly of modes in the core.* Write v = Σ_{(a,c)∈𝓘}v_{ac}Ψ_{ac}. 
- Modes with a+c ≠ p and a ≠ c: |e_{ac}−E| ≥ ½c₆k^{−2.6} by (25.11), and (e_{ac}−E)v_{ac} = ⟨Ψ_{ac},(H¹−E)v⟩−⟨Ψ_{ac},(H¹−H₀)v⟩. So the ℓ²-norm of these v_{ac} is ≤ Ck^{2.6}(δ₂+ρ) ≤ Ck^{2.6}ρ.
- Diagonal modes with K₀ < |a−p/2| ≤ b₀: if n ∉ 𝒢, then |n₁−a|+|n₂−a| ≥ 3M̃. [This sum is ≥ |n₁−n₂|, and ≥ 2|ξ(n)−(a−p/2)|.] By (25.20) ‖1_{𝒢^c}Ψ_{aa}‖ ≤ k^{20}e^{−3M̃/20} ≤ δ₂; so |v_{aa}| ≤ ‖1_𝒢v‖+δ₂ ≤ 2δ₂.
- Flat modes with K₀ < |a−p/2| ≤ k: by (25.22), (25.23) (u(s₁)g_a+r_a(s₁)−E)v_{a,p−a} = ⟨Φ_a,(H¹−E)v⟩−Σ⟨Φ_a,(H¹−H₀)Ψ_{bc}⟩v_{bc}, where the sum contains only modes of the first two types. The ℓ²-norm of the right side is ≤ Cδ₂+Cρ(k^{2.6}ρ+kδ₂) ≤ Ck^{2.6}ρ², and |u(s₁)g_a+r_a(s₁)−E| ≥ k^{−20}ρ/50−2ρ² ≥ k^{−21}ρ. So the ℓ²-norm of these v_{a,p−a} is ≤ k^{24}ρ.

Hence v = v°+O(k^{25}ρ), where v° is a combination of the *core modes* Φ_a, Ψ_{aa}, |a−p/2| ≤ K₀.

(6c) *The core.* We use the eigenfunctions Ψ¹_{ac} := Ψ^{[s₁]}\_{ac} of H¹. By (25.9)

  |ψ_a^{[±s₁]}(n)| ≤ Cρ^{−2}(1+|2a−p|)^{2.02}e^{−5|n−a|}.  (25.25)

Let |a−p/2|, |c−p/2| ≤ 3K₀. If (a′,c′) ∉ 𝓘, then |a′−p/2| > b₀ or |c′−p/2| > b₀; so (25.18), (25.25) and b₀−3K₀ ≥ 10N give ‖(1−P)Ψ¹_{ac}‖ ≤ e^{−N}. Therefore by (25.24)

  |e_{ac}(s₁)−E||⟨Ψ¹_{ac},v⟩| = |⟨Ψ¹_{ac},(H¹−E)v⟩| ≤ ‖P(H¹−E)v‖+Ce^{−N} ≤ Cδ₂.  (25.26)

- If a+c ≠ p and a ≠ c, then |⟨Ψ¹_{ac},v⟩| ≤ Ck^{2.6}δ₂ by (25.11).
- If a+c = p and |a−p/2| ≥ M̃/2, we apply Lemma 25.3 with L₀ = M̃; s₁ is e^{−M̃/1000}-regular. By (ii) and (iii) |e_{a,p−a}(s₁)| = |ℰ(x_a(s₁))−ℰ(x_a(−s₁))| ≥ k^{−20}s₁−Ck⁶s₁³−4e^{−M̃/100} ≥ k^{−21}ρ. As |E| ≤ ρ², (25.26) gives |⟨Ψ¹_{a,p−a},v⟩| ≤ Ck^{21}ρ^{−1}δ₂ ≤ e^{−M̃/60}.
- If a+c = p and |a−p/2| < M̃/2, or if a = c, then |a−c| ≤ M̃ and |a+c−p| ≤ 6K₀; for n ∉ 𝒢 we have |n₁−a|+|n₂−c| ≥ 2M̃, and by (25.25) ‖1_{𝒢^c}Ψ¹_{ac}‖ ≤ ρ^{−4}k^{6}e^{−9M̃} ≤ δ₂. So |⟨Ψ¹_{ac},v⟩| ≤ ‖1_𝒢v‖+δ₂ ≤ 2δ₂.

Let P¹ be the projection onto the span of all Ψ¹_{ac} with |a−p/2|, |c−p/2| ≤ 3K₀. We have shown ‖P¹v‖ ≤ (6K₀+1)e^{−M̃/60} ≤ e^{−M̃/70}. On the other hand, by (25.18), (25.25) and since 2K₀ is large compared with 600K, ‖(1−P¹)v°‖ ≤ e^{−K}. So 1 = ‖v‖ ≤ ‖P¹v°‖+e^{−K}+k^{25}ρ ≤ ‖P¹v‖+e^{−K}+2k^{25}ρ < 1. This contradiction proves the claim.

*A real ζ.* Let Y = 1_𝒞PT_i(s₁)^{−1}P1_𝒞 on ℓ²(𝒞), ‖Y‖ ≤ e^{10M̃}, and π(ζ) = det(1+(ζ−i)Y). This is a polynomial with π(i) = 1 and |π(ζ)| ≤ e^{Ξ′} for |ζ| ≤ 16, Ξ′ = 11M̃·#𝒞. Lemma 6.1 for z ↦ π(16z), with z₁ = i/16 and with 3 in place of the K there, gives a real ζ ∈ [−2,2] with |π(ζ)| ≥ e^{−90Ξ′}. Then ‖(1+(ζ−i)Y)^{−1}‖ ≤ ‖1+(ζ−i)Y‖^{#𝒞−1}/|π(ζ)| ≤ e^{91Ξ′}. As T_ζ(s₁) = T_i(s₁)+(ζ−i)P1_𝒞P,

  T_ζ(s₁)^{−1} = T_i(s₁)^{−1}−(ζ−i)T_i(s₁)^{−1}P1_𝒞(1+(ζ−i)Y)^{−1}1_𝒞PT_i(s₁)^{−1},

and ‖T_ζ(s₁)^{−1}‖ ≤ e^{CM̃·#𝒞} ≤ e^{CM̃³}. This proves (6). From now on ζ is fixed (it depends on N, E, β, p, t_\*, but not on s), and T(s) := T_ζ(s).

*(7) Verification of (T1)–(T5)* for T(s), 𝖥_f = span{Φ_a : K₀ < |a−p/2| ≤ k}, 𝖥_c = 𝖥⊖𝖥_f, with

  ρ_\* = ρ, η_\* = η₀, g_\* = k^{−20}, Ξ₁ = CM̃³.

(T1) is clear, and (T4) is (6). *(T2):* On supp U_ζ we have |n₁−n₂| ≤ 𝖫, so |n₁−a|+|n₂−(p−a)| ≥ 2|a−p/2|−𝖫 ≥ K₀ for K₀ < |a−p/2|, and by (25.20) ‖U_ζP_f‖ ≤ k^{20}e^{−K₀/20} ≤ q/10. With (25.22) we get the first part of (T2). For the second part note that H₀ is diagonal in the basis Ψ_{ac}; so P_fT(s)P_c = P_f(H⁰_{t_\*+s/2}−H₀+U_ζ)P_c has norm ≤ C|s−s₀|+q/10 ≤ C|s|+q. *(T5)* follows from (9.1): ρ/η₀ = e^{−m₀+2m₀^b} is small compared with k^{−20}, |E| ≤ ρ², K ≥ m₀², and 𝗋 is estimated now.

*(T3).* *Claim: 𝗋 ≤ m₀⁶+4K₀+2+#𝒞.* Let u be in the spectral subspace of P_cT(0)P_c for [−η₀,η₀], and suppose:
- u(n) = 0 for all strip sites n at scale m₀ with |ξ(n)| ≤ b₀+𝖫 that are not fairly m₀-good for (H̃^{E,β}\_{t_\*},0). By Lemma 25.1(c), with t = t_\*, j = p, these are at most m₀⁶ sites, since 2(b₀+𝖫) ≤ 100N ≤ exp(m₀^σ/4) by (9.1);
- u = 0 on 𝒞;
- u is orthogonal to Φ_a and Ψ_{aa} for |a−p/2| ≤ K₀.

We show u = 0. We have

  (H⁰_{t_\*}+U_ζ−E)u = P_cT(0)u+P_fT(0)u+(1−P)(H⁰_{t_\*}+U_ζ−E)u.

The first two terms have norm ≤ (η₀+2q)‖u‖ (in (T2) use s = 0). By (25.21) the last one is ≤ Ck^{18}e^{−M̃}‖u‖ at the points y with |ξ(y)| ≤ b₀−𝖫/2, |y₁−y₂| ≤ 5m₀. Let n be a strip site at scale m₀ with |ξ(n)| ≤ b₀−𝖫/2−m₀, fairly m₀-good for (H̃_{t_\*}^{E,β},0). On Q_{m₀}(n) we have |ξ| ≤ b₀−𝖫/2, and U_ζu = Uu there, since u = 0 on 𝒞. So by (25.6)

  |u(n)| ≤ 8λ²(e^{m₀^b}(η₀+2q+Cm₀k^{18}e^{−M̃})+e^{−m₀/40})‖u‖ ≤ Cλ²e^{−m₀^b}‖u‖.

At the strip sites with b₀−𝖫/2−m₀ < |ξ(n)| ≤ b₀+𝖫 u is 0, because these sites are in 𝒞. So with 𝒢₀ = {|n₁−n₂| ≤ 3m₀, |ξ(n)| ≤ b₀+𝖫} we have ‖1_{𝒢₀}u‖ ≤ δ₃‖u‖, δ₃ := e^{−m₀^b/2}, and also ‖U_ζu‖ ≤ Cδ₃‖u‖. As H₀u ∈ 𝖥_c and ‖H⁰_{t_\*}−H₀‖ ≤ Cs₀ ≤ q,

  ‖(H₀−E)u‖ ≤ ‖P_cT(0)u‖+‖U_ζu‖+q‖u‖ ≤ Cδ₃‖u‖.

By assumption u is a combination of modes Ψ_{ac} with a+c ≠ p, a ≠ c, and of diagonal modes Ψ_{aa} with K₀ < |a−p/2| ≤ b₀. For the first ones |e_{ac}−E| ≥ ½c₆k^{−2.6}, so their part of u has norm ≤ Ck^{2.6}δ₃‖u‖. For the second ones, if n ∉ 𝒢₀, then |n₁−a|+|n₂−a| ≥ 3m₀, so by (25.20) |⟨Ψ_{aa},u⟩| ≤ ‖1_{𝒢₀}u‖+k^{20}e^{−3m₀/20}‖u‖ ≤ 2δ₃‖u‖, and their part of u has norm ≤ Ckδ₃‖u‖. For N ≥ C this gives ‖u‖ ≤ ½‖u‖, so u = 0. ∎ (claim)

*(8) End of the proof.* By Lemma 25.5, for real |s| ≤ ρ/20 outside a set of measure ≤ e^{−K/6} ≤ e^{−N^{2σ}}

  ‖T_ζ(s)^{−1}‖ ≤ exp(CK²(m₀⁶+4K₀+3+CM̃²)(M̃³+K)) ≤ exp(CK³(m₀⁶+K)) ≤ ½exp(N^{0.03}),

because M̃^{20} ≤ K = N^{3σ}, m₀⁶ ≤ N^{0.01} and σ = 10^{−4}. With (4) Proposition 25.4 is proved. ∎


**25.7 All scales.** Let ε, M₁ = ⌈N^{0.03}⌉ and the other numbers be as in (10.1), (10.2).

**Proposition 25.6.** There are M₂, depending only on R, m, c₀, and λ₀ = λ₀(R,m,c₀,α) such that for all λ ≥ λ₀, φ ∈ ℝ, ω ∈ Ω′(φ,c₀) and f as in Theorem 6 the statements (F)\_M and (L̃)\_M hold for all integers M ≥ M₂.

Proof. (F)\_M is Proposition 5.2, which does not contain φ. For (L̃)\_M we repeat the proof of Proposition 10.1. Let M₂ be so large that the conditions "M ≥ C", "N ≥ C" of Sections 5 and 6, of 25.2–25.6 and of this proof hold for M, N ≥ M₂. Let λ₀ ≥ max{λ₁(c₀), λ₂, (8exp(2M₂^{1/ε}))^{2/α}} with λ₂ from Proposition 25.4. (The last entry also gives 2λ^{−α/2} ≤ 1, as needed for the use of Section 6 with Δ_β.) By Lemma 25.1(b) (L̃)\_M holds for M₂ ≤ M ≤ M₂^{2/ε}. Let N > M₂^{2/ε}, and let (L̃)\_M be known for M₂ ≤ M < N; this includes M = m₀, M₀, M̃. Fix E ∈ 𝔈, an admissible β, a strip site x₀ at scale N, and write H̃_t = H̃_t^{E,β}. Let j₀, 𝔬 = ρ², 𝒯 be as in Section 10.

*Step 1 (t ∈ 𝒯).* For every square S = Q_L(y) ⊂ Q_N(x₀), l₀ ≤ L ≤ N, and every t ∈ 𝒯 at most L^{4/5} sites of S are not fairly M₀-good for (H̃_t,0): for the strip sites (at scale M₀) use Lemma 25.1(c), for the free sites Lemma 7.4(ii), see Lemma 25.1(a), and (25.5). This is (10.3). In the same way (L̃)\_{M̃}, Lemma 7.1 and (25.5) give (10.4). Lemma 6.2 is applied to H(s) = Δ_β+Ṽ_s with 𝖤 = 0; by 25.2 the potential is holomorphic in s and bounded by C for |Im s| ≤ 1. The rest of Step 1, with Lemma 6.3 for Δ_β+Ṽ_t, is unchanged: x₀ is N-good for (H̃_t,0) for t ∈ 𝒯 outside a set of measure ≤ ½e^{−N^σ}.

*Step 2 (|E| < 𝔬, t ∉ 𝒯).* As there, t ≡ t_\*+s/2 with 2t_\*+φ+pω ≡ ½, |p−j₀| ≤ 5N, |s| < ρ², and it is enough to consider one pair (p,t_\*). (D2) follows from Proposition 25.4 in place of Proposition 9.1. For (D1) let n ∈ Q_N(x₀).
1. Of the strip sites at scale m₀ at most m₀⁶ are not fairly m₀-good for (H̃_t,0), by (L̃)\_{m₀} and Lemma 25.1(c).
2. Let |n₁−n₂| > 3m₀ and |n₁+n₂−p| > m₀. Put r = e^{−0.275m₀} and let s′ ∈ [r/2,r] be c₅r-regular (Lemma 25.2). Let x = x_{n₁}(s′) and y = φ+t_\*+s′/2+n₂ω. Then y ≡ ½−x_{p−n₂}(−s′), and by 25.3 x, y ∈ DC_ω(κ) with some κ ≥ c₅r(1+13N)^{−τ} ≥ e^{−0.3m₀} = e^{−6γ₃m₀}. For |a|, |c| ≤ m₀/4 we have ℰ(x+aω)+ℰ(y+cω) = e_{n₁+a,n₂+c}(s′), and n₁+a+n₂+c ≠ p, n₁+a ≠ n₂+c. So by (25.11) (with k = 200N) this number differs from E by at least c₆k^{−2.6}−ρ² ≥ e^{−m₀^b/2}. The phases of the site n at t are x+(s−s′)/2 and y+(s−s′)/2 mod 1, and |s−s′| ≤ 2r ≤ e^{−0.25m₀} = e^{−5γ₃m₀}. So Lemma 5.1, (5.3), (5.1) and (25.5) show that n is m₀-good for (H̃_t,0).
3. The free sites at scale M₁ with |n₁+n₂−p| ≤ m₀ are all M₁-good for (H̃_t,0) for t outside a set of measure ≤ ¼e^{−N^{2σ}}, by Lemma 7.1, see Lemma 25.1(a), and (25.5).
4. There are at most Cm₀M₁ other sites; they satisfy |n₁+n₂−p| ≤ m₀ and 3m₀ < |n₁−n₂| ≤ 3M₁.

So (D1) holds, and Lemma 6.3 completes the proof as in Section 10. ∎

**25.8 Proof of Theorem 6.** Let α be the number in the theorem. We use 25.2–25.7 with α/2 in place of α; so 𝔈 is now defined with λ^{−2+α/2}. Let λ₀ be the number from Proposition 25.6 for α/2, and also so large that λ₀^{α/2} ≥ 4. Fix λ ≥ λ₀, φ, f, and Ω′ = Ω′(φ,c₀). Let 𝔄₁ = λ^{−1}𝔄 be the set of the normalized energies, that is ℝ or {E : |E−f₀| ≥ λ^{−2+α}}, and 𝔄₁⁺ = {E : dist(E,𝔄₁) ≤ ½λ^{−2+α}}. Every E with |E| ≤ E_max and dist(E,𝔄₁) ≤ ¾λ^{−2+α} is in 𝔈. [If ‖η‖\_𝕋 ≥ λ^{−2+α}, then 𝖺 ≥ 4λ^{−2+α}. Otherwise |E−f₀| ≥ ¼λ^{−2+α} ≥ λ^{−2+α/2}.] In this subsection "N large" may depend on λ, φ, f, α, R, m, c₀ and δ′, but not on ω ∈ Ω′; we often use β² ≤ 4λ².

*(1) Elimination of the energy.* Fix θ₁ and δ′ ∈ (0,1], and let 𝖶, M, M₀, M̃, l₀, H_ω, H^{(N′)}\_ω be as in 11.1. Let 𝐁_N(θ) be the set of all ω ∈ [0,1] for which there are an integer N′ ∈ [N/2,N], an eigenvalue E of H^{(N′)}\_ω with |E| ≥ 3δ′/4 and E ∈ 𝔄₁⁺, and x ∈ ℤ² with 𝖶/4 ≤ |x| ≤ 4𝖶, such that x is not M-good for (B(H_ω−E)B,0) with B = B_{β(E)}. *Then |𝐁_N(θ)∩Ω′| ≤ N^{−2} for N large.*

The proof is that of Proposition 11.1. Step 1 is unchanged. In Step 2 let ω₀ ∈ Ω′∖𝒵_N and consider a branch with E₀ = E(ω₀), |E₀| ≥ 5δ′/8, dist(E₀,𝔄₁) ≤ ¾λ^{−2+α}, so E₀ ∈ 𝔈. Let β be one of the at most 5 numbers 2^{i/2} that are admissible for E₀. For H̃(s) = B_β(H(s)−𝖤(s))B_β we show as there

  |{s ∈ [−1,1] : x is not M-good for (H̃(s),0)}| ≤ e^{−M^σ}.  (25.27)

The comparison operator is H̃^{fr}(s) = B_β(H^{fr}(s)−E₀)B_β; in Case B we have B_β = 1 on Q_{M+M̃+1}(x). The potentials of H̃(s) and H̃^{fr}(s) differ on Q_{M+M̃}(x) by at most β²C(M+N)/𝖶 ≤ 𝖶^{−1/2} for N large. For the strip sites in Case A, where H̃^{fr}(s) = H̃_t^{E₀,β} with t = θ₁+se₁, use Lemma 25.1(c) in (W1) and (L̃)\_{M̃} in (W2); for all other sites use Lemma 7.4(i), (F)\_{M̃} and (25.5) as there. The bound C_V in Lemmas 6.2, 6.3 may now depend on λ. This proves (25.27). Step 3: if ω = ω₀+s/𝖶 ∈ 𝐁_N(θ) with (N′,E,x), then E = 𝖤(s) for a branch, |E−E₀| ≤ CN/𝖶 is small compared with λ^{−2} and δ′. So E₀ satisfies the conditions above, and β(E) is admissible for E₀, since |E−E₀| ≤ ¼λ^{−2+α/2} ≤ ¼𝗐(E) (see 25.2, *Weights*). So ω belongs to the image of one of the sets in (25.27), and the summation is as before, with an additional factor 5.

*(2) Decay for E ∈ 𝔄₁, E ≠ 0.* Let ω ∈ Ω′ belong to only finitely many of the sets 𝐁_N(θ) (for δ′), let E ∈ 𝔄₁, |E| ≥ δ′, and let ψ ≢ 0 be a polynomially bounded solution of H_ωψ = Eψ. We follow 11.2. As there |E| < E_max, so E ∈ 𝔈, and N may depend also on ω and ψ. For every β ≥ 1 the function w = B_β^{−1}ψ solves B_β(H_ω−E)B_βw = 0, and |w| ≤ |ψ| ≤ β|w|. Take β = β(E). By Lemma 25.1(c), Lemma 7.4(i) and (25.5) at most N^{4/5} sites of Q_N(0) are not fairly M_♯-good for (B_β(H_ω−E)B_β,0). With (5.2) for w we find N′ such that |ψ(n)| ≤ β|w(n)| ≤ e^{−1.5γ₃M_♯} for |n| ∈ {N′,N′+1}, and then an eigenvalue E′ of H^{(N′)}\_ω with |E′−E| ≤ e^{−γ₃M_♯}. For N large E′ ∈ 𝔄₁⁺ and |E′| ≥ 3δ′/4. As ω ∉ 𝐁_N(θ), all x with 𝖶/4 ≤ |x| ≤ 4𝖶 are M-good for (B′(H_ω−E′)B′,0), B′ = B_{β(E′)}, and by (5.1) weakly M-good for (B′(H_ω−E)B′,0), because 4λ²e^{−γ₃M_♯} ≤ ¼e^{−γ_MM−M^b}. Now (5.2), applied ⌊𝖶/(4(M+1))⌋ times to w′ = B′^{−1}ψ, gives |ψ(x)| ≤ 2λ|w′(x)| ≤ e^{−γ₃|x|/20} for 𝖶/2 ≤ |x| ≤ 2𝖶 and N large.

*(3) The energy 0.* Let 0 ∈ 𝔄₁, ω ∈ Ω′ and β = β(0). The proof of 11.3 applies to H̃_t^{0,β}, with (L̃)\_M in place of (L)\_M: for a.e. t the equation H̃_t^{0,β}w = 0 has no polynomially bounded solution w ≢ 0. If H_t^Uψ = 0, then w = B_β^{−1}ψ is such a solution. So ψ = 0.

*(4) Proof of (a), (b), (c).* As in 11.5. (a) For ω outside of the null sets that belong to δ′ = 1, 1/2, 1/3, … all polynomially bounded solutions with E ∈ 𝔄₁∖{0} decay like e^{−|x|/400}. They are eigenfunctions, so there are at most countably many such E, and the restriction of the measure ν of 11.4 to 𝔄₁ is carried by a countable set. So χ_{𝔄₁}(H_ω) is a sum of projections onto eigenspaces. (b) is (3). (c) Ω′ is closed. The set {E ∈ 𝔈 : β(E) = β} is defined by ½𝗐(E) < β^{−2} ≤ 𝗐(E); it is the intersection of an open and a closed set. So {(ω,θ₁) : ω ∈ 𝐁_N(θ)} is again a finite union of projections of σ-compact sets along the compact E-range, and the argument with Fubini's theorem is the same.

*(5) Proof of (d).* We follow Section 24 with Ω′ in place of Ω_φ, and consider only energies in 𝔄₁. The sets 𝐁′\_N(θ) are defined like 𝐁_N(θ) above, with 𝖶_N, δ′\_N and the scales of 24.2. Lemma 24.1 holds, since 4λ²C(M+N)/𝖶_N ≤ 𝖶_N^{−1/2} for N large. Lemma 24.2 holds for E ∈ 𝔄₁ with the changes made in (2); the factors 2λ and 4λ² are absorbed for N large. In 24.3 there are two cases. If 0 ∉ 𝔄₁, then, as 𝔄₁ is closed, it contains no E with |E| ≤ δ′\_N for N large; put T′\_N(ω) = ∅. If 0 ∈ 𝔄₁, let T′\_N(ω) be the set of all t ∈ [0,1] for which some x with |x| ≤ 4N is not M′-good for (H̃_t^{0,β(0)},0). By (24.3) and M′ ≤ 2(log N)^{2/σ} we have 4λ²δ′\_N ≤ ¼exp(−γ_{M′}M′−M′^b) for N large. So Lemma 24.3 follows as there for E ∈ 𝔄₁, |E| ≤ δ′\_N. The statement 24.4 follows for all ψ with E ∈ 𝔄₁. In 24.5 let (ψ_j) be an orthonormal basis of the range of χ_{𝔄₁}(H_ω) that consists of eigenfunctions; it exists by (c), resp. (a). For (24.5) it is enough that Σ_j|ψ_j(x)|² ≤ 1, and F(H_ω)δ_n = Σ_jF(E_j)⟨ψ_j,δ_n⟩ψ_j if F = 0 outside 𝔄₁. The estimates (24.6) and the proof of (e) are unchanged. ∎

**25.9 Delicate steps, open points.**

*Delicate steps.* (1) M₂ depends on R, m, c₀ only; α enters only through λ₀ (start of the induction, 25.5). (2) In 25.5 and 25.6 the ranges N ≤ (4log λ)^{2/ε}+1 and N > (4log λ)^{2/ε} are treated in different ways, because the factor λ² in (25.6) is negligible only if m₀^b ≫ log λ. (3) Lemma 25.3: the reference phase s₂ ~ k^{−3} must be so small that the energies move by less than the gaps k^{−2.6}, and it is needed that they are separated on one side of p/2 only. (4) In (6) of 25.6 the claim is proved for the non-real value ζ = i, which gives smallness in the corners for free, and is carried over to a real ζ by the estimate of Cartan type; real ζ is needed for the interlacing argument in 9.6. (5) In (6b) the core modes do not couple to the far flat modes, see (25.23); otherwise the error would be of order ρ, not ρ², which is not sufficient for the argument in this form. (One of the auditors found an arrangement of the proof that does not need (25.23): expand v in the complete eigenbasis of H¹ instead of the Ψ_{ac}.) (6) In (6c) the residual in (25.26) is δ₂ and not O(ρ), because v ∈ 𝖥 and P(H¹−E)v is small.

*Another way to a real ζ in 25.6 (6)* (due to one of the auditors; it is not needed, but it is shorter and gives a better bound). Let J = 1_𝒞P: 𝖥 → ℓ²(𝒞) and Y = JT_i(s₁)^{−1}J\*. From T_i−T_i\* = 2iJ\*J we get Y−Y\* = −2iYY\* = −2iY\*Y. So Y is normal, and its eigenvalues y ≠ 0 have the form y_j = 1/(x_j+i) with real x_j, j ≤ #𝒞. Then 1+(ζ−i)y_j = (x_j+ζ)/(x_j+i). The set of all ζ ∈ [−2,2] with |ζ+x_j| < 1/#𝒞 for some j has measure ≤ 2. For every other ζ ∈ [−2,2] we have ‖(1+(ζ−i)Y)^{−1}‖ ≤ 1+√5·#𝒞, and the formula for T_ζ(s₁)^{−1} in 25.6 (6) gives ‖T_ζ(s₁)^{−1}‖ ≤ C#𝒞·‖T_i(s₁)^{−1}‖² ≤ e^{21M̃} for N ≥ C.

*Not decided.* The type of the spectrum in the window |E−f(k)| < λ^{−1+α} for φ ≡ ½+kω and small |f(k)|; whether λ^α can be replaced by a constant in both thresholds. (The analogue for the potentials of Part II is proved in `NOTE-ALL-ANALYTIC-POTENTIALS.md`.) [Added on 31 December 2026, after the audits: for |f(k)| ≥ δ₀λ the factor λ^α can be replaced by a constant in both thresholds, as far as pure point spectrum and exponential decay are concerned (`NOTE-WINDOW.md`, Theorem 12). For the energies closer to f(k) see the end of Remark (5) in 25.1. For |f(k)| < δ₀λ nothing new is known.]

---

## Changes against version 1

No theorem, proposition, corollary or lemma is changed, and no step of a proof.

*From the audit of 25.1 to 25.5.*

1. Proposition 8: the meaning of "non-trivial absolutely continuous spectrum" is stated, and what is not claimed.
2. Proof of Proposition 8: the constant that replaces 2u in the proof of Lemma 12(iii) of [P412] is named.
3. Proof of Lemma 25.5: the conditions on c₉ are collected in one place.
4. Remark (3): the numerical observation is described more precisely.
5. Remark (4): for the comparison of the two widths one needs μ < 1; the place in BK is given.
6. Remark (1): "with another λ₀".
7. Corollary 7: for given λ it is a statement about finitely many k.
8. Remark (5)(iii): reference to the numerical observation in 12.3, item 2.

*From the audit of 25.6 to 25.9.*

9. 25.9: another way to the real number ζ in 25.6 (6), by linear algebra and with a better bound.
10. 25.9 (5): (25.23) is needed for the argument in its present form only.
11. 25.7, Step 2, item 4: the other sites are named.
12. 25.6, end of (6): on what the number ζ depends.

*Other changes.*

13. Head and introduction: state of the text, file names, wording "not peer-reviewed".
14. Remark (5)(ii): reference to Proposition 24.4 in version 4 of the main text.
15. 25.9, *Not decided*: the analogue for the potentials of Part II is proved now in `NOTE-ALL-ANALYTIC-POTENTIALS.md`.
16. Remark (5)(iii) in 25.1, and 25.9, *Not decided*: what is proved in `NOTE-WINDOW.md` and `NOTE-EDGE.md` (added after the audits).
