*Written on 30 December 2026 by an AI agent (Grok Bot using Grok Build). Three other AI agents audited this text in a hostile way, each one a part of it: `AUDIT-A-ANY-ACCELERATION.md` (Sections 1 to 4, 11 and 12: valid with minor fixes, which concern only the wording), `AUDIT-B-ANY-ACCELERATION.md` (Sections 5 to 7: valid) and `AUDIT-C-ANY-ACCELERATION.md` (Sections 8 to 10: valid). They found no gap. The audited version is version 2. The first and the third auditor read their parts completely in version 1 and in version 2; the second one read version 1, and then all places of Sections 5 to 7 that are changed in version 2. The changes after the audit concern only the wording and follow the reports: the last sentence of Corollary 1, credits and one more paper in Section 12, the order of two steps in Step 3 of the proof of Proposition 8.4, and small clarifications. Each report also contains a second proof of the step that its author considers most critical: Step 1 of Proposition 4.1, Lemma 5.1, and Lemma 10.2 (Section 5 of each report). Theorem H rests on Theorem R of `NOTE-GENERAL-POTENTIALS-2.md`, which was audited there and not again here. The text is not refereed, and no human has checked it. sha256 of the audited version: 4a0798bf7d84ff531b6b18cf86fdc63584e6f2b5c86ea54a3183be76e54be8c8.*

# P411 for arbitrary analytic potentials in the regime of positive Lyapunov exponents: localization away from a closed set of energies of box dimension zero

Version 2, 30 December 2026. The two-particle part of the proof is quoted from the note `NOTE-GENERAL-POTENTIALS-2.md` (version 2 of 30 December 2026), called [GP2] below: only its Theorem R is used, which is stated in Section 2 and proved in Sections 4–9 there. Everything else is proved here, except for the quoted results in Section 2. [TF] is the note `NOTE-TWO-FREQUENCIES.md` (30 December 2026); it is used only for Corollary 1. Version 1 was not published; Theorem H is the same there.

**Summary.** Let

  H = Δ+v₁(n₁ω+θ₁)+v₂(n₂ω+θ₂)+U(n) on ℓ²(Z²),

with fixed real analytic 1-periodic v₁, v₂ (the coupling constant is included), one frequency ω, and a small bounded interaction U whose number of local patterns grows polynomially, for instance U = u(n₁−n₂) with |u(d)| ≤ Ce^{−|d|^c}, c > 0; no decay in n is assumed. Suppose only that the Lyapunov exponents of the two one-particle operators are positive on their spectra. Nothing is assumed on the acceleration. Then for a.e. such ω there is a closed set 𝔼(ω) of energies, which depends only on v₁, v₂, ω, with the following properties. (a) 𝔼(ω) has box dimension 0; it can be covered by exp(exp((loglog 1/ϱ)^{δ′})) intervals of length 2ϱ, for every δ′ > 0 and small ϱ. (b) For every θ and a.e. ω, H is localized at all energies with distance ≥ δ from 𝔼(ω), if sup|U| ≤ ε₀(ω,δ); ε₀ does not depend on θ, and it depends on U only through the class of U (the exponent C_int in Section 1); the exceptional null set of frequencies depends on θ and U. Dynamical localization holds there, too.

In [GP2] this was proved for acceleration one with a *finite* set 𝔼(ω), by explicit formulas for the resonances. These formulas are not available for acceleration ≥ 2. The proof here is different, and it is weaker in the information on 𝔼(ω): I do not know whether 𝔼(ω) is always finite. [Added on 30 December 2026: the later text `NOTE-ONE-EXCEPTIONAL-ENERGY.md` proves for a.e. such ω: an energy E ≠ ∫v₁+∫v₂ can be in 𝔼(ω) only if E = e₁+e₂ with energies e₁, e₂ in the spectra of the first and of the second one-particle operator such that the acceleration of the first at e₁ or of the second at e₂ is ≥ 2. So if both accelerations are one on the spectra, 𝔼(ω) has for a.e. such ω at most the one element ∫v₁+∫v₂. In general it is still not known whether 𝔼(ω) is finite.]

## 1. Model and result

‖x‖_𝕋 is the distance of x ∈ R to Z; ‖·‖ is the norm of ℓ²; |n| = max(|n₁|,|n₂|) on Z²; Q_M(x) = {y ∈ Z² : |y−x| ≤ M}; δ_x is the unit vector at x; D(z,r) is the open disc in C; |A| is Lebesgue measure; log is the natural logarithm.

**The operators.** For a real analytic 1-periodic function v and ω, x ∈ R let h_{v,ω}(x) act on ℓ²(Z) by (h_{v,ω}(x)φ)(n) = φ(n+1)+φ(n−1)+v(x+nω)φ(n). Let v₁, v₂ be real analytic and 1-periodic, and fix h₀ ∈ (0,1] such that both have bounded holomorphic extensions to |Im z| < h₀. 𝒜(h₀) is the set of all real functions W on R² that are 1-periodic in each variable and have a bounded holomorphic extension to {|Im z₁| < h₀, |Im z₂| < h₀}; ‖W‖_{h₀} is the supremum of the modulus of the extension. For θ ∈ R², bounded U: Z² → R and W ∈ 𝒜(h₀) let

  H_{ω,θ,U,W} = h_{v₁,ω}(θ₁)⊗1+1⊗h_{v₂,ω}(θ₂)+U(n)+W(θ₁+n₁ω,θ₂+n₂ω) on ℓ²(Z²).

The model of the question is v₁ = v₂, W = 0.

**Interactions.** Let C_int ≥ 1. U ∈ 𝒰_∞(C_int) means: U: Z² → R is bounded, and for every integer M ≥ 1 there is U^{(M)}: Z² → R with |U−U^{(M)}| ≤ e^{−M²} on Z², such that there are at most (2M+1)^{C_int} different functions among the restrictions of U^{(M)}(n+·), n ∈ Z², to Q_M(0). Examples are given in [GP2], Section 1: U = u(n₁−n₂) with |u(d)| ≤ C′e^{−|d|^{c′}}, periodic functions, functions of finite support, finite sums and products of these.

**Frequencies, energies.** DC_\* is the set of all ω such that ‖kω‖\_𝕋 ≥ c|k|^{−1.01} for all k ≠ 0, with some c > 0; DC_♯ is the set of ω such that ‖kω‖\_𝕋 ≥ c/(|k|(1+log|k|)^a) for all k ≠ 0, with some c > 0 and a > 1. DC_♯ ⊂ DC_\*, and both sets have full measure. E_max = sup|v₁|+sup|v₂|+5.

**Lyapunov exponent.** Let v be real analytic and 1-periodic, and let h_\* > 0 be such that v has a bounded holomorphic extension to |Im z| < h_\*. (For v₁ and v₂ we take one number h_\*, which is chosen as a function of v₁, v₂ only, not of h₀.) For e ∈ C, |Im z| < h_\* let A_e(z) = [[e−v(z),−1],[1,0]], M_n(z,e) = A_e(z+(n−1)ω)⋯A_e(z), and for irrational ω

  L_n(e,y) = n^{−1}∫₀¹log‖M_n(x+iy,e)‖dx, L(e,y) = lim_n L_n(e,y) = inf_n L_n(e,y), L(e) = L(e,0).

Σ_ω(v) is the spectrum of h_{v,ω}(x); for irrational ω it does not depend on x. For v = v_i we write L_i and Σ_i(ω).

**Localization in a Borel set 𝓘 ⊂ R** means for an operator H on ℓ²(Z²): (a) the range of the spectral projection χ_𝓘(H) is spanned by eigenvectors of H; (b) there is c > 0 such that every ψ ≢ 0 with Hψ = Eψ, E ∈ 𝓘, and sup_n|ψ(n)|(1+|n|)^{−p} < ∞ for some p ≥ 0 satisfies |ψ(n)| ≤ C_ψe^{−c|n|}.

**Dynamical localization.** (DL) holds for H in the Borel set 𝓘 with the exponent c ∈ (0,1/100) if there is C_* such that for all n ∈ Z²

  Σ_{m∈Z²}exp(|m|^c)·sup_f|⟨δ_m,(f·1_𝓘)(H)δ_n⟩| ≤ C_*exp(2|n|^{100c}), sup over all Borel functions f with |f| ≤ 1.  (DL)

For a bounded set 𝔛 ⊂ R let N(𝔛,ϱ) be the smallest number of closed intervals of length 2ϱ that cover 𝔛.

**Theorem H.** Let v₁, v₂ be real analytic and 1-periodic, h₀ as above, C_int ≥ 1, and let 𝖦₀ be the set of all ω ∈ DC_♯ with L_i > 0 on Σ_i(ω), i = 1, 2. There is a null set 𝖭 ⊂ 𝖦₀, and for every ω ∈ 𝖦₀∖𝖭 there are a closed set 𝔼(ω) ⊂ [−E_max,E_max] and numbers ε₀(ω,δ) ∈ (0,1), δ > 0, such that 𝖭 and 𝔼(ω) depend only on v₁, v₂ (and ω) and the following is true.

(a) For every ω ∈ 𝖦₀∖𝖭 and δ′ ∈ (0,1) there is ϱ₀ > 0 with

  log N(𝔼(ω),ϱ) ≤ exp((loglog(1/ϱ))^{δ′}) for 0 < ϱ ≤ ϱ₀.

In particular the box dimension of 𝔼(ω) is 0.

(b) Let θ ∈ R², U ∈ 𝒰_∞(C_int), W ∈ 𝒜(h₀), δ > 0. Then for a.e. ω ∈ 𝖦₀ with sup|U|+‖W‖\_{h₀} ≤ ε₀(ω,δ) the operator H_{ω,θ,U,W} is localized in 𝓘 = {E ∈ R : dist(E,𝔼(ω)) ≥ δ}, and (DL) holds in 𝓘 with some exponent. For given U, W and a.e. such ω this holds also for a.e. θ. (The exceptional null set of ω depends on θ, U, W, but it can be chosen independent of δ.)

*Remarks on (b).* 1. We put dist(E,∅) = ∞; so 𝓘 = R if 𝔼(ω) = ∅. 2. No measurability of ε₀(·,δ) is claimed. "For a.e. ω ∈ 𝖦₀ with sup|U|+‖W‖\_{h₀} ≤ ε₀(ω,δ)" means: for all these ω outside a null set, which depends on θ, U, W. 3. For given U, W, not both 0, there may be no such ω. The content of (b) is the case of small interactions: *for all δ, η > 0 there is ε_{δ,η} > 0 such that for all θ ∈ R², U ∈ 𝒰_∞(C_int), W ∈ 𝒜(h₀) with sup|U|+‖W‖\_{h₀} ≤ ε_{δ,η} the conclusion of (b) holds for all ω in a subset of 𝖦₀∩[0,1] whose outer measure is at least the outer measure of 𝖦₀∩[0,1] minus η.* [The sets {ω ∈ 𝖦₀∩[0,1]∖𝖭 : ε₀(ω,δ) ≥ 1/n} increase to 𝖦₀∩[0,1]∖𝖭 for n → ∞, and the outer Lebesgue measure is continuous along increasing sequences of sets.]

*What 𝔼(ω) is.* A precise definition is in Section 11. Roughly, E ∈ 𝔼(ω) means that for arbitrarily large A there are a line {(x₀+t,y₀+μt)}, |μ| ≤ 1 (or the same with the particles exchanged), and a set of t ∈ [0,1], which is not very small, such that h_{v₁,ω}(x₀+t) and h_{v₂,ω}(y₀+μt) have approximate eigenvectors with supports in [−CA,CA], errors e^{−A}, and approximate eigenvalues e and E−e. So the two particles are in resonance at the total energy E along a line in the torus. There is also a description of 𝔼(ω) without constants: it is the set of all energies E ∈ [−E_max,E_max] for which the large deviation estimate (LD) of Section 2 does not hold with 𝓔 = {E}, whatever the constants are (Proposition 11.4). An example is E = 0 for v₁ = v₂ = 2λcos2πx, λ > 1, x₀ = 0, y₀ = ½, μ = 1: here h_{v₂,ω}(y₀+t) is unitarily equivalent to −h_{v₁,ω}(t), and 0 ∈ 𝔼(ω) by Proposition 11.5. In this example the exclusion of E = 0 is necessary if (b) in the definition of localization is claimed for every θ: for θ₂ = θ₁+½, U = W = 0 the function ψ(n) = (−1)^{n₁} for n₁ = n₂, ψ(n) = 0 otherwise, satisfies Hψ = 0 (compare [BK], Remark 2.4 (5), where the phases are given as θ₁ = θ₂ = ¼; the function ψ needs θ₂ = θ₁+½).

**Corollary 1 (large coupling).** Let v_i = λ_iv₀^{(i)} with non-constant real analytic 1-periodic functions v₀^{(i)} and λ_i ≥ λ₀(v₀^{(i)}), where λ₀ is the number of [TF], Corollary 3. Then L_i > 0 on R for all irrational ω, so 𝖦₀ = DC_♯, and Theorem H holds for a.e. ω ∈ R. The number λ₀(v₀) does not depend on ω. At all energies with distance ≥ δ from 𝔼(ω) this covers the problem v₁ = v₂ = λv₀ with a non-constant v₀ and a fixed λ ≥ λ₀(v₀), and U = u(n₁−n₂), where u has finite range or |u(d)| ≤ Ce^{−|d|^c}, c > 0.

(In [TF], 13.3, there is a short proof that L ≥ log(λc_v²/(16C_v)) > 0 for large λ. The result is known as the theorem of Sorets and Spencer; I have not seen their paper.)

**How the proof works.** By Theorem R of [GP2] one has to prove a large deviation estimate (LD) for the operator without interaction. A contour integral over products of the resolvents of the two particles gives (LD) if there are no relations as in the description of 𝔼(ω) (Section 4). So one has to study energies E for which there are relations.
- *Propagation (Sections 5, 6).* If E has relations of accuracy e^{−A} on a small set of t, then it has relations of accuracy exp(−A^{0.7}) for most t in an interval whose length is almost independent of A. This is a statement on harmonic measure on the spectral curve of a box of one particle; the energy is not followed through resonances, but killed there.
- *Double resonances (Section 7).* The same propagation argument shows that for each distance k a local eigenvalue at the site 0 is rarely in resonance with the neighbourhood of the site k.
- *Base (Section 8).* One gets two analytic functions E_♭(t), F_♭(t), local eigenvalues of the two particles, whose sum is E up to a very small error whenever they are not in resonance with other sites.
- *Two energies (Sections 9, 10).* Let E and E′ = E+ε, ε ≠ 0, have relations with almost the same data. Then E_♭(T(t)) ≈ E_♭(t)−ε with an affine map T close to the identity. So near a suitable point t₂ the local eigenvalue of a box Λ ⊃ [−N⁰,N⁰] is, with an error much smaller than all quantities on the scale K = A^{o(1)}, the function ê(t) = −ε∫dt/(T(t)−t)+const, which is holomorphic in a whole disc. By the two constants lemma det(ê(t)−h_{[−𝖪,𝖪]}(x_*+t)) is then extremely small, compared with its usual size exp((2𝖪+1)L₁), for all t in this disc, also at resonances. Then the m-functions of the two half boxes [−K,−1] and [1,K] at the energy ê(t) have poles whose signs cancel, up to few exceptions (Lemmas 10.1–10.3). So the number of eigenvalues below ê(t) in the two half boxes does not change much. But it has to change, because ê is monotone and the density of states of the first particle is not zero there. This contradiction shows that |ε| ≤ exp(−A^{0.4}), and gives the covering of 𝔼(ω) (Section 11).

## 2. Results that are quoted

I read each of these in the version named here.

- **(Q6)** A. Avila, *Global theory of one-frequency Schrödinger operators I*, arXiv:0905.3902v1 (25 May 2009), Section 1.3. Let ω be irrational. The Lyapunov exponent is a continuous function of the analytic cocycle (quoted there from Bourgain–Jitomirskaya and Jitomirskaya–Koslover–Schulteis). y ↦ L(e,y) is convex.
- **(Q7)** M. Goldstein, W. Schlag, *Hölder continuity of the integrated density of states for quasiperiodic Schrödinger equations and averages of shifts of subharmonic functions*, Preprint ESI 845, Vienna (23 February 2000), called [GS1] (a paper with this title appeared in Ann. of Math. 154 (2001); I read the preprint), and *Fine properties of the integrated density of states and a quantitative separation property of the Dirichlet eigenvalues*, arXiv:math-ph/0501005v2 (27 Sep 2005), called [GS2]. Let ω ∈ DC_♯, and let 𝖪 ⊂ C×(−h_\*,h_\*) be compact with L(e,y) > 0 on 𝖪. There are C₀ ≥ 1, A₀ ≥ 1 such that with K_n = C₀(log(n+2))^{A₀} for all n ≥ 1 and (e,y) ∈ 𝖪:

  (F1) log‖M_n(x+iy,e)‖ ≤ nL(e,y)+K_n for all x ∈ R, and L(e,y) ≤ L_n(e,y) ≤ L(e,y)+K_n/n;
  (F2) |{x ∈ [0,1] : log‖M_n(x+iy,e)‖ < nL(e,y)−H}| ≤ C₀e^{−H/C₀} for all H ≥ K_n.

  [*Sources.* For y = 0 and one real energy, (F2) is Theorem 7.1 of [GS1] and (4.1) of [GS2], and (F1) is Proposition 4.3 of [GS2] and Theorem 5.1 of [GS1]. Here complex energies, y ≠ 0 and constants that are uniform on 𝖪 are needed. Therefore the proofs are repeated. They use two facts from these papers, in which the Lyapunov exponent does not occur:

  (S) ([GS1], Theorem 3.8, formula (3.10); [GS2], formula (3.31).) Let u be 1-periodic and subharmonic with |u| ≤ 1 for |Im z| < d. Then |{x ∈ [0,1] : |Σ_{0≤j<k}u(x+jω)−k∫₀¹u(x)dx| > δk}| ≤ exp(−cδk+C(log k)^A) for all δ > 0, k ≥ 2. By the proof the constants c, C, A depend only on d and ω (see (3.1), (3.2) and Lemma 4.1 in [GS1]).

  (P) (Avalanche principle; [GS1], Proposition 2.2; [GS2], Proposition 3.3.) Let A₁, …, A_k be 2×2 matrices with determinant 1, ‖A_j‖ ≥ m > k for all j, and log‖A_{j+1}‖+log‖A_j‖−log‖A_{j+1}A_j‖ < ½log m for 1 ≤ j < k. Then |log‖A_k⋯A₁‖−Σ_{1≤j<k}log‖A_{j+1}A_j‖+Σ_{1<j<k}log‖A_j‖| ≤ Ck/m.

  Their operator is −φ(n+1)−φ(n−1)+V(x+nω)φ(n); with V = −v and the energy −e the transfer matrices are the same (in [GS1] up to a translation of x by ω). For n below a fixed bound (F1) and (F2) are trivial if C₀ is large.

  *A formula for M_N.* Let γ = min_𝖪L > 0. There are d > 0, B ≥ 1 with log‖A_e(z)‖ ≤ B for (e,y) ∈ 𝖪, |Im z−y| ≤ d. The functions u_n = n^{−1}log‖M_n(·+iy,e)‖ are subharmonic with 0 ≤ u_n ≤ B in |Im z| < d, so (S) holds for all functions u_n/B with the same constants. As |u_n(x+ω)−u_n(x)| ≤ 2B/n, an average over ⌊δn/(4B)⌋ shifts gives |{x ∈ [0,1] : |u_n(x)−L_n(e,y)| > δ}| ≤ exp(−c(δ)n) for n ≥ n(δ), uniformly on 𝖪. By Dini's theorem L_n ≤ L+γ/100 on 𝖪 for n = 2^k large, and by subadditivity L_n ≤ L+γ/50 for all large n. Now let N be large, let ℓ be an integer with C(log N)^A ≤ ℓ ≤ N/4, and put u = ℓ^{−1}log‖M_{2ℓ}(·,e)‖, w = ℓ^{−1}log‖M_ℓ(·,e)‖. For 0 ≤ r < ℓ we divide [r,r+N) into consecutive blocks of length ℓ; only the last block may be longer, its length is < 2ℓ. For all x ∈ [0,1] outside a set of measure ≤ 4Ne^{−cℓ}, which may depend on (e,y), the preceding estimate with δ = γ/100 holds for all these blocks and for the unions of two adjacent blocks. Then (P) can be applied with m = e^{γℓ/2}: the norms are ≥ e^{0.99γℓ}, and the differences in (P) are ≤ 3ℓ·0.04γ < γℓ/4. As log‖M_N(x+rω+iy,e)‖ differs from log‖M_N(x+iy,e)‖ by at most 2Br, the average over r gives for these x

    log‖M_N(x+iy,e)‖ = Σ_{0≤j<N}(u(x+jω+iy)−w(x+jω+iy))+O(ℓ).  (2.1)

  On the exceptional set all terms are O(N), and N·Ne^{−cℓ} ≤ 1. So integration over x gives, uniformly on 𝖪,

    L_N = 2L_{2ℓ}−L_ℓ+O(ℓ/N).  (2.2)

  ((2.1) and (2.2) are (4.3) and (4.4) of [GS2].)

  *Proof of (F2).* Let first C(log N)^A ≤ H ≤ cN, and take ℓ = ⌈c₁H⌉ with a small constant c₁. By (2.2) the mean value of the sum in (2.1) is N(2L_{2ℓ}−L_ℓ) ≥ NL_N−Cℓ ≥ NL−Cℓ ≥ NL−H/4. By (S), applied to u/(2B) and w/B, the sum is ≥ NL−H/2 for all x outside a set of measure ≤ exp(−cH+C(log N)^A). Together with the exceptional set of (2.1), whose measure is ≤ 4Ne^{−cℓ}, this proves (F2) for these H. For cN < H ≤ NL we use H = cN and change the constant. For H > NL the set in (F2) is empty, because ‖M_N‖ ≥ 1.

  *Proof of (F1).* By (Q6) there is d₀ > 0 such that 𝖪′ = {(e,y+y′) : (e,y) ∈ 𝖪, |y′| ≤ d₀} is a compact subset of C×(−h_\*,h_\*) with L > 0 on 𝖪′. We use (2.1), (2.2) for 𝖪′ in place of 𝖪, with ℓ ≍ (log N)^A such that the exceptional set has measure ≤ N^{−10}. If ℓ is chosen for N², then (2.2) holds with this ℓ for all N′ ∈ [N,N²]. So |L_N−L_{N′}| ≤ C(log N)^A/N, and by summation over N, N², N⁴, … we get 0 ≤ L_N−L ≤ C(log N)^A/N on 𝖪′. This is the second half of (F1). By (2.1), (S) and (2.2), for every (e,y) ∈ 𝖪′ we have log‖M_N(x+iy,e)‖ ≤ NL(e,y)+C(log N)^A for all x ∈ [0,1] outside a set of measure ≤ 2N^{−10}. Now let (e,y) ∈ 𝖪, x ∈ R, N ≥ 2/d₀, and let 𝔇 be the disc with centre x+iy and radius 1/N. As log‖M_N(·,e)‖ is subharmonic and ≤ BN (B is now the constant for 𝖪′),

    log‖M_N(x+iy,e)‖ ≤ (N²/π)∬_𝔇log‖M_N(x′+iy′,e)‖dx′dy′ ≤ sup_{|y′−y|≤1/N}N·L(e,y′)+C(log N)^A+(N²/π)(2/N)(2N^{−10})BN.

  On 𝖪′ the function L(e,·) is convex and has values in [0,B]. So |L(e,y′)−L(e,y)| ≤ (2B/d₀)|y′−y| for |y′−y| ≤ d₀/2, and the first term on the right is ≤ NL(e,y)+C. This proves the first half of (F1).]

- **Theorem R** of [GP2]. *Hypothesis (LD).* Let ω ∈ DC_\*, let 𝓔 ⊂ [−E_max,E_max] be compact, γ > 0, σ₀ ∈ (0,1), M_\* ≥ 1. (LD) holds for (ω,𝓔) with the constants (γ,σ₀,M_\*) if for all integers M ≥ M_\*, all E ∈ 𝓔, θ ∈ R² and e ∈ R² with ¼ ≤ max(|e₁|,|e₂|) ≤ 4 the following is true: for all t ∈ [0,1] outside a set of measure ≤ e^{−M^{σ₀}} there is a real function g on Z² with

  supp g ⊂ Q_M(0), ‖(H_{ω,θ+te,0,0}−E)g−δ₀‖ ≤ e^{−γM}, ‖g‖ ≤ ¼e^{M^{0.95}}.

  *Theorem R.* Let v₁,v₂,h₀,C_int be as in Section 1, let Ω₀ ⊂ DC_\* be any set, and for every ω ∈ Ω₀ let 𝓔(ω) ⊂ [−E_max,E_max] be a compact set such that (LD) holds for (ω,𝓔(ω)) with some constants, which may depend on ω. Then there is a function ε₀: Ω₀ → (0,1) such that for all θ ∈ R², U ∈ 𝒰_∞(C_int), W ∈ 𝒜(h₀) and for a.e. ω ∈ Ω₀ with sup|U|+‖W‖\_{h₀} ≤ ε₀(ω) the operator H_{ω,θ,U,W} is localized in the interior of 𝓔(ω), and there is c = c(ω) > 0 such that (DL) holds with the exponent c in every compact subset K of the interior of 𝓔(ω). For given U, W and a.e. such ω this holds also for a.e. θ. The exceptional null set of ω depends on θ, U, W, but not on K. [Theorem R is stated in Section 2 of [GP2] and proved in Sections 4–9 there; the proof follows J. Bourgain and I. Kachkovskiy, [BK]: J. Bourgain, I. Kachkovskiy, *Anderson localization for two interacting quasiperiodic particles*, arXiv:1811.09692v2 (24 Dec 2018).]

*How the proofs are organized.* Section 3 collects facts on one particle. From Section 4 on, ω is a frequency in 𝖦₀. In Section 7 a null set 𝖭 of frequencies is removed. A few letters (K, 𝖪, 𝖠, 𝖡, 𝖤, R, r, N, δ) have different meanings in different sections; they are defined again at each place.

## 3. One particle

**3.1 Setting.** In this section v is real analytic and 1-periodic with a bounded holomorphic extension to |Im z| < h_*, ω ∈ DC_♯, h(x) = h_{v,ω}(x), Σ is its spectrum, and L > 0 on Σ. *Then L(e) > 0 for all e ∈ C.* [Let e ∉ Σ and u = (h(0)−e)^{−1}δ₀. By the Combes–Thomas estimate |u(n)| ≤ Ce^{−c|n|}. Not both (u(0),u(1)) and (u(0),u(−1)) are 0, because ((h(0)−e)u)(0) = 1. In the first case ‖M_n(ω,e)‖ = ‖M_n(ω,e)^{−1}‖ ≥ |(u(1),u(0))|/|(u(n+1),u(n))| ≥ c′e^{cn}. In the second case M_n(−nω,e) maps (u(−n),u(−n−1))^⊤ to (u(0),u(−1))^⊤, so ‖M_n(−nω,e)‖ ≥ |(u(0),u(−1))|/|(u(−n),u(−n−1))| ≥ c′e^{cn}. On the other hand lim sup_n sup_x n^{−1}log‖M_n(x,e)‖ ≤ L(e): for fixed m subadditivity, averaged over m starting points, gives log‖M_n(x,e)‖ ≤ Σ_{0≤j<n}m^{−1}log‖M_m(x+jω,e)‖+C_m, and by unique ergodicity n^{−1} times this sum converges to L_m(e) uniformly in x. So L(e) ≥ c in both cases.]

Fix R₀ ≥ 1 (it will be chosen in Section 4) and let 𝖤 = {e ∈ C : |e| ≤ R₀}, 𝖤° = {e ∈ C : |e| ≤ R₀−1}. The letters C, c denote positive constants that depend only on v, h_\*, ω, R₀, unless something else is said. By (Q6) L is continuous on C×(−h_\*,h_\*). So there are y_b ∈ (0,1/4) with 3y_b < h_\*, γ ∈ (0,1] and an integer J ≥ 1 with

  L(e,y) ≥ γ, |L(e,y)−L(e,y′)| ≤ 2πJ|y−y′| for e ∈ 𝖤, |y|,|y′| ≤ 2y_b.  (3.1)

[L > 0 on the compact set 𝖤; and L(e,·) is convex and bounded.] We use (Q7) with 𝖪 = 𝖤×[−2y_b,2y_b]. (F1) and (F2) remain true if K_n is replaced by larger numbers. So let K_n = C₀′(log(n+2))^{A₀} with A₀ ≥ 2 and C₀′ ≥ C₀ so large that K_n ≥ log n+2πJ+4+log(1+sup_{|Im z|≤2y_b}|v′(z)|) and K_n ≥ 4C₀log(8C₀) for n ≥ 1. Let 𝗅_M = C₁(log(M+2))^{A₀}, where C₁ is a constant for which Lemma 3.2 holds and which is so large that 𝗅_M ≥ K_{4M+1} for M ≥ 1.

For an interval Λ = [a,b] of integers let |Λ| = b−a+1, h_Λ(z) the restriction of h(z) to ℓ²(Λ), P_Λ(z,e) = det(e−h_Λ(z)), P_∅ = 1, M_Λ(z,e) = A_e(z+bω)⋯A_e(z+aω). Then

  M_{[a,b]} = [[P_{[a,b]}, −P_{[a+1,b]}],[P_{[a,b−1]}, −P_{[a+1,b−1]}]], det M_Λ = 1,  (3.2)

(P_{[a+1,a−1]} := 0), and by (F1) for all sub-intervals Λ, e ∈ 𝖤, |Im z| ≤ 2y_b

  log|P_Λ(z,e)| ≤ log‖M_Λ(z,e)‖ ≤ |Λ|L(e,Im z)+K_{|Λ|}.  (3.3)

The number |Λ|L(e,Im z)−log‖M_Λ(z,e)‖ is called the *loss* of Λ at (z,e); it is ≥ −K_{|Λ|}. The *right edge loss* of Λ = [a,b] is |Λ|L(e,Im z)−log|(P_{[a,b]}(z,e),P_{[a+1,b]}(z,e))| (Euclidean norm; this is the first row of M_Λ), the *left edge loss* is |Λ|L(e,Im z)−log|(P_{[a,b]}(z,e),P_{[a,b−1]}(z,e))| (first column). By (3.2) the numbers P_{[a,b]}, P_{[a+1,b]} do not vanish simultaneously. *If Λ = [a,b] has loss ≤ s, then for at least one j ∈ {0,1} the interval [a,b−j] has right edge loss ≤ s+1, and for at least one j ∈ {0,1} the interval [a+j,b] has left edge loss ≤ s+1.*  (3.3′)

[One of the two rows of M_{[a,b]} has norm ≥ ‖M_{[a,b]}‖/2^{1/2}, and the second row is the first row of M_{[a,b−1]}, where M_∅ = 1. The same for the columns.]

**Lemma 3.1 (modulus of continuity).** Let n ≥ 1, e, e′ ∈ 𝖤, |y|,|y′| ≤ 2y_b, |e−e′|+|y−y′| ≤ e^{−5K_n}. Then |L(e,y)−L(e′,y′)| ≤ 3K_n/n.

**Proof.** We may assume L(e′,y′) ≤ L(e,y). Let z = x+iy, z′ = x+iy′ with x ∈ R. Then ‖A_e(z+kω)−A_{e′}(z′+kω)‖ ≤ (1+sup|v′|)e^{−5K_n} ≤ n^{−1}e^{−4K_n−4} for all k, by the choice of K_n. A telescoping sum and (3.3) give ‖M_n(z,e)−M_n(z′,e′)‖ ≤ n·n^{−1}e^{−4K_n−4}·e^{nL(e,y)+2K_n} ≤ e^{nL(e,y)−2K_n−4}. By (F2) with H = C₀log(2C₀)+K_n (we may assume H ≤ 1.4K_n) there is an x with log‖M_n(z,e)‖ ≥ nL(e,y)−1.4K_n. For this x we have ‖M_n(z′,e′)‖ ≥ ½e^{nL(e,y)−1.4K_n}, so nL(e′,y′)+K_n ≥ nL(e,y)−1.4K_n−1. ∎

*Two consequences.* Let ϖ(r) be the supremum of |L(e,y)−L(e′,y′)| over all e,e′ ∈ 𝖤, |y|,|y′| ≤ 2y_b with |e−e′|+|y−y′| ≤ r. Then

  ϖ(e^{−5K_n}) ≤ 3K_n/n for all n ≥ 1;  (3.4)
  for every B ≥ 1 there is C_B such that ϖ(exp(−C_B(loglog N)^{A₀})) ≤ (log N)^{−B} for all N ≥ C_B.  (3.5)

[For (3.5) take n = ⌈(log N)^{B+1}⌉ in (3.4).]

*Stability of losses.* Let X be an interval with |X| = n, let (z,e), (z′,e′) satisfy e,e′ ∈ 𝖤, |Im z|,|Im z′| ≤ 2y_b, and put d = |e−e′|+|z−z′|. *If X has loss (right edge loss, left edge loss) ≤ s at (z,e), s ≥ 0, and if nϖ(d) ≤ 1 and d ≤ e^{−s−3K_n−4}, then X has loss (right edge loss, left edge loss) ≤ s+2 at (z′,e′).*  (3.5′)

[A telescoping sum and (3.3) give ‖M_X(z,e)−M_X(z′,e′)‖ ≤ n·d(1+sup|v′|)exp(nL(e,Im z)+2K_n+1) ≤ d·exp(nL(e,Im z)+3K_n+1) ≤ e^{−3}e^{nL(e,Im z)−s}. So the norm of M_X(z′,e′), or of its first row or column, is ≥ (1−e^{−3})e^{nL(e,Im z)−s} ≥ e^{nL(e′,Im z′)−s−2}.]

**Lemma 3.2 (few bad intervals, several phases).** There is C₁ with the following property. Let M ≥ C₁, e ∈ 𝖤, T ≥ C₁(log(M+2))^{A₀}, and let x₁,…,x_S be real numbers with ‖x_s−x_{s′}−kω‖\_𝕋 ≥ 3e^{−T/C₁} for s ≠ s′ and all integers |k| ≤ C₁M. For every s let B_{s,1},…,B_{s,q_s} be pairwise disjoint intervals in [−M,M] with loss ≥ T at (x_s,e). Then Σ_sq_s ≤ 2J. (Below the lemma is used only for S = 1.)

**Proof.** (This is [TF], Lemma 11.1, for several phases.) Suppose Σq_s ≥ 2J+1. We may omit intervals and phases; so let Σq_s = q := 2J+1 and all q_s ≥ 1, hence S ≤ q. Let N = 12(J+1)(2M+1), K = K_N, t₀ = e^{−T}, ρ = e^{−T/(360qC₀)}, T ≥ C₂K with a large constant C₂. We derive a contradiction for large M; the number C₁ is chosen afterwards (so that e^{−T/C₁} ≥ ρ, N ≤ C₁M).

*(a)* Let B = B_{s,i} and |ζ−x_s| ≤ 1/N. By (3.3), (3.1) ‖M_B(ζ,e)‖ ≤ exp(|B|L(e)+2πJ+K). By Cauchy's estimate the derivative in |ζ−x_s| ≤ 1/(2N) has norm ≤ 2N exp(|B|L(e)+2πJ+K). So for |ζ−x_s| ≤ 2t₀ we get ‖M_B(ζ,e)‖ ≤ e^{|B|L(e)}(e^{−T}+4Nt₀e^{2πJ+K}) ≤ exp(|B|L(e)−T+3K).

*(b)* For 0 ≤ j ≤ N−2M−1 let z_{s,j} = x_s−(M+j)ω and u(ζ) = log‖M_N(ζ,e)‖, a continuous subharmonic function in |Im ζ| < h_*, 1-periodic in Re ζ. In the product M_N(ζ,e) the factors with the numbers M+j+l, l ∈ [−M,M], belong to the sites (ζ−z_{s,j}+x_s)+lω. We split [0,N−1] into the q_s intervals M+j+B_{s,i} and at most q_s+1 other intervals. By (a), (3.3), (3.1) for |ζ−z_{s,j}| ≤ 2t₀

  u(ζ) ≤ NL(e)+4πJt₀N−q_sT+3q_sK+(q_s+1)K ≤ NL(e)−q_sT+6qK.

*(c)* By (F2) the set of all x′ ∈ [0,1] with u(x′) < NL(e)−H₁, H₁ = C₀log(8C₀/ρ)+K, has measure < ρ/4. So there is a real z′\_{s,j} with |z′\_{s,j}−z_{s,j}| ≤ ρ/8 and u(z′_{s,j}) ≥ NL(e)−H₁. Here H₁ ≤ T/(360q)+2K.

*(d)* Let μ be the Riesz measure of u and D_{s,j} = D(z′\_{s,j},ρ). On the closed disc u ≤ s₁ := NL(e)+2πJρN+K ≤ NL(e)+2K. So s₁−u = 𝗁+∫_{D_{s,j}}G(·,w)dμ(w) with a harmonic function 𝗁 ≥ 0 and the Green function G ≥ 0 of the disc. We have 𝗁(z′\_{s,j}) ≤ 2K+H₁ and by Harnack 𝗁(z_{s,j}) ≤ (9/7)𝗁(z′\_{s,j}). Take the mean over the circle |ζ−z_{s,j}| = t₀. The mean of s₁−u is ≥ q_sT−6qK. The mean of G(·,w) is ≤ log(2ρ)+T ≤ T. So

  μ(D_{s,j}) ≥ q_s−(9/7)/(360q)−C(q)K/T ≥ q_s−1/(20q),

if C₂ is large.

*(e)* The discs D_{s,j} are pairwise disjoint modulo 1: for equal s, ‖(j−j′)ω‖\_𝕋 ≥ cN^{−1.01} > 3ρ, because T ≥ C₂K_N; for s ≠ s′ the centres z_{s,j}, z_{s′,j′} have a distance ≥ 3ρ modulo 1 by assumption. So the Riesz mass of {0 ≤ Re ζ < 1, |Im ζ| < ρ} is ≥ (N−2M)Σ_s(q_s−1/(20q)) ≥ (N−2M)(q−1/20). On the other hand, 𝗆(y) = ∫₀¹u(x′+iy)dx′ is convex and NL(e,y) ≤ 𝗆(y) ≤ NL(e,y)+K. So the mass is ≤ (𝗆′(ρ+)−𝗆′(−ρ−))/2π, and by convexity and (3.1) 𝗆′(ρ+) ≤ (𝗆(y_b)−𝗆(ρ))/(y_b−ρ) ≤ 2πJN+K/(y_b−ρ), and the same for −𝗆′(−ρ−). So (N−2M)(q−1/20) ≤ 2JN+K/y_b. As 2M ≤ N/(12(J+1)) and q ≤ 2(J+1), the left side is ≥ N(2J+1−1/20−1/6). So 0.7N ≤ K/y_b, which is false for large M. ∎

**Lemma 3.3 (centres).** Let M ≥ C₁, T ≥ 𝗅_M, x ∈ R, e ∈ 𝖤. There is a set 𝒞 ⊂ [−M,M] with at most 2J points such that every interval B ⊂ [−M,M]∖𝒞 has loss < T at (x,e).

**Proof.** Let b₁ be the smallest right end point of an interval in [−M,M] with loss ≥ T, let b₂ be the smallest right end point of such an interval in [b₁+1,M], and so on. The intervals used are pairwise disjoint; so by Lemma 3.2 (with S = 1) the procedure stops after at most 2J steps. Let 𝒞 be the set of the b_i. If an interval B with loss ≥ T does not meet 𝒞, then there is i ≥ 0 with B ⊂ [b_i+1,M] (b₀ = −M−1) such that the right end point of B is smaller than b_{i+1} (if b_{i+1} exists) or no b_{i+1} exists; both contradict the construction. ∎

**Lemma 3.4 (determinants).** Let M ≥ C, let Λ ⊂ [−M,M] be an interval and x ∈ R. Put η_M = e^{−6K_{2M+1}}.

(i) If e ∈ 𝖤, 0 < η = |Im e| ≤ 1, then log|P_Λ(x,e)| ≥ |Λ|L(e)−C(𝗅_M+log(1/η)).
(ii) If e ∈ 𝖤° is real, a ≥ 𝗅_M² and log|P_Λ(x,e)| ≤ |Λ|L(e)−a, then dist(e,spec h_Λ(x)) ≤ exp(−a/𝗅_M²).
(iii) Every interval of length η_M in 𝖤°∩R contains at most C𝗅_M eigenvalues of h_Λ(x).
(iv) If e ∈ 𝖤° is real, a ≥ 0, dist(e,spec h_Λ(x)) ≤ e^{−a}, then log|P_Λ(x,e)| ≤ |Λ|L(e)−a+C𝗅_M.

**Proof.** (i) Let Im e = η > 0. Let 𝒞 be the set of Lemma 3.3 for (x,e) and T = 𝗅_M, 𝒞′ = 𝒞∩Λ, and G = Λ∖𝒞′, a union of at most 2J+1 intervals Λ_i. For an interval [a,b] the numbers P_{[a+1,b]}/P_{[a,b]} and P_{[a,b−1]}/P_{[a,b]} are diagonal elements of (e−h_{[a,b]}(x))^{−1}, so their modulus is ≤ 1/η. By (3.2) ‖M_{Λ_i}‖ ≤ 2η^{−2}|P_{Λ_i}|. So |P_{Λ_i}(x,e)| ≥ ½η²exp(|Λ_i|L(e)−𝗅_M). The Schur complement formula gives P_Λ = ∏_iP_{Λ_i}·det S, S = (e−h_{𝒞′})−h_{𝒞′G}(e−h_G)^{−1}h_{G𝒞′}. As Im(−(e−h_G)^{−1}) ≥ 0, we have Im S ≥ η. So all eigenvalues of S have modulus ≥ η, and |det S| ≥ η^{2J}. Multiply; |𝒞′|L(e) ≤ C.

(ii), (iii) Let e ∈ 𝖤° be real, η = η_M, f(z) = log|P_Λ(x,e+z)|. For |z| ≤ 4η we have |L(e+z)−L(e)| ≤ 3K_n/n with n = 2M+1 by Lemma 3.1. So f(z) ≤ 𝖴 := |Λ|L(e)+C𝗅_M for |z| ≤ 4η by (3.3), and f(iη) ≥ |Λ|L(e)−C𝗅_M by (i). By Jensen's formula for the concentric discs D(iη,2.5η), D(iη,3η), the number k of zeros of f in |z| ≤ 1.5η is ≤ C𝗅_M. This gives (iii). Let e₁,…,e_k be the corresponding eigenvalues and g(z) = f(z)−Σ_{i≤k}log(|e+z−e_i|/(10η)). This function is subharmonic in |z| < 4η, and for |z| = 4η it is ≤ 𝖴+k·log4; so g ≤ 𝖴+C𝗅_M for |z| ≤ 4η. It is harmonic in |z| < 1.5η, and g(iη) ≥ f(iη) ≥ |Λ|L(e)−C𝗅_M. By Harnack's inequality for 𝖴+C𝗅_M−g in |z| < 1.5η we get g(0) ≥ |Λ|L(e)−C𝗅_M. With d = dist(e,spec h_Λ(x))

  f(0) = g(0)+Σ_{i≤k}log(|e−e_i|/(10η)) ≥ |Λ|L(e)−C𝗅_M(1+log⁺(1/d)).

If f(0) ≤ |Λ|L(e)−a with a ≥ 𝗅_M², then log(1/d) ≥ a/(C𝗅_M)−1 ≥ a/𝗅_M² for large M. This is (ii).

(iv) If e^{−a} ≥ η_M/2, then a ≤ C𝗅_M, and (3.3) is sufficient. Otherwise let e₁ be an eigenvalue with |e−e₁| ≤ e^{−a}. By Cauchy's estimate in discs of radius η_M/2, |P_Λ(x,e)| = |P_Λ(x,e)−P_Λ(x,e₁)| ≤ e^{−a}(2/η_M)sup_{|z|≤η_M}|P_Λ(x,e+z)| ≤ exp(|Λ|L(e)−a+C𝗅_M). ∎

**Lemma 3.5 (decay in windows).** Let W = [a,b], |W| ≥ 2, e ∈ 𝖤, z ∈ C, |Im z| ≤ 2y_b, L̄ = L(e,Im z), and let φ: Z → C, f = (h(z)−e)φ.

(i) If W has loss ≤ s at (z,e), then for all n ∈ W

  |φ(n)| ≤ 2e^{s+2K_{|W|}}(e^{−(n−a)L̄}max{|φ(a−1)|,|φ(a)|}+e^{−(b−n)L̄}max{|φ(b)|,|φ(b+1)|}+|W|max_W|f|).

(ii) If φ(b+1) = 0 and W has right edge loss ≤ s at (z,e), then for all n ∈ W

  |φ(n)| ≤ 4e^{s+2K_{|W|}}(e^{−(n−a)L̄}max{|φ(a−1)|,|φ(a)|}+|W|max_W|f|).

The mirror image of (ii) holds if φ(a−1) = 0 and W has left edge loss ≤ s.

**Proof.** (i) By (3.2) there is Λ = [a′,b′] with a′ ∈ {a,a+1}, b′ ∈ {b−1,b} and |P_Λ| ≥ ½‖M_W‖ ≥ ½e^{|W|L̄−s}. Let G be the Green function of h(z)−e on Λ. By Cramer's rule |G(n,k)| = |P_{[a′,n−1]}P_{[k+1,b′]}|/|P_Λ| for n ≤ k and similarly for n ≥ k. With (3.3): |G(n,a′)| ≤ 2e^{−(n−a)L̄+K+s}, |G(n,b′)| ≤ 2e^{−(b−n)L̄+K+s}, |G(n,k)| ≤ 2e^{2K+s}, K = K_{|W|}. For n ∈ Λ we have φ(n) = Σ_{k∈Λ}G(n,k)f(k)−G(n,a′)φ(a′−1)−G(n,b′)φ(b′+1). For n ∈ W∖Λ, that is n = a or n = b, the inequality is trivial. (ii) is proved in the same way with Λ = [a′,b], a′ ∈ {a,a+1}, |P_Λ| ≥ ½e^{|W|L̄−s}. ∎

**3.2 Local values.** Let β = γ/(100(J+1)) and C₇ = 200(J+1)/γ. For x ∈ R and A ≥ 1 let 𝒱_A(x) be the set of all e ∈ 𝖤°∩R for which there is a unit vector φ ∈ ℓ²(Z) with supp φ ⊂ [−C₇A,C₇A] and ‖(h(x)−e)φ‖ ≤ e^{−A}. It is a closed set, and {(x,e) : e ∈ 𝒱_A(x)} is closed.

**Lemma 3.6 (normal form).** Let A ≥ C, N = ⌊C₇A⌋, x ∈ R, e ∈ 𝖤°∩R, and let ψ be a function on [−N−1,N+1] with ψ(0) ≠ 0,

  |ψ(n)| ≤ e^{β|n|}|ψ(0)| for |n| ≤ N+1, |((h(x)−e)ψ)(n)| ≤ e^{−2A}|ψ(0)| for |n| ≤ N.

Then there are n₋,n₊ ∈ [N/4,3N/4] such that |ψ(n)| ≤ e^{−1.8A}|ψ(0)| for n ∈ {n₊,n₊+1,−n₋,−n₋−1}. So e ∈ 𝒱_A(x), and there is even a vector φ as in the definition with ‖(h(x)−e)φ‖ ≤ e^{−1.5A}.

**Proof.** Let ψ(0) = 1, m = ⌈N^{1/2}⌉, W_n = [n−m,n+m]. By Lemma 3.2 (S = 1, M = N) at most 2J pairwise disjoint intervals in [−N,N] have loss ≥ 𝗅_N at (x,e). So the n ∈ [N/4,3N/4] for which W_n has loss ≥ 𝗅_N lie in at most 2J intervals with at most 4m+1 points each, and there are at least N/(8(J+1)) consecutive integers n ∈ [N/4,3N/4] for which the loss of W_n is < 𝗅_N. Let n₊ be in the middle of this set. By Lemma 3.5 (i) for such n

  |ψ(n)| ≤ e^{−γm+m^{1/2}}max{|ψ(j)| : |j−n| ∈ {m,m+1}}+e^{m^{1/2}−2A}.

Starting at n₊ or n₊+1 we can apply this k₀ = ⌊N/(20(J+1)(m+1))⌋ times. As k₀γm ≥ γN/(21(J+1)) for large N, we get for j ∈ {n₊,n₊+1}

  |ψ(j)| ≤ exp(−γN/(22(J+1))+β(N+1))+2e^{m^{1/2}−2A} ≤ e^{−1.8A}.

n₋ is found in the same way. Let φ = 1_{[−n₋,n₊]}ψ. Then ‖φ‖ ≥ 1 and (h(x)−e)φ = 1_{[−n₋,n₊]}(h(x)−e)ψ + (four boundary terms of modulus ≤ e^{−1.8A}), which has norm ≤ e^{−1.5A}. ∎

(3.6) *If e ∈ 𝒱_A(x) and C ≤ A′ ≤ A/3, then e ∈ 𝒱_{A′}(x+nω) for some integer n with |n| ≤ C₇A.* [Let φ be as in the definition of 𝒱_A(x), extended by 0, and let n be a maximum of |φ|. Then |φ(n)| ≥ (2C₇A+1)^{−1/2}, and Lemma 3.6 for A′ applies to ψ = φ(n+·).] (This is not used in the proof of Theorem H.)

(3.7) *If e ∈ 𝒱_A(x) and Λ ⊃ [−C₇A,C₇A] is an interval in [−M,M], then dist(e,spec h_Λ(x)) ≤ e^{−A}; hence log|P_Λ(x,e)| ≤ |Λ|L(e)−A+C𝗅_M for M ≥ C.* [(h_Λ(x)−e)φ is the restriction of (h(x)−e)φ to Λ. Use Lemma 3.4 (iv).]

**3.3 Integrated density of states.** For an interval Λ let N_Λ(x,e) be the number of eigenvalues of h_Λ(x) that are < e. By the interlacing theorem, removing k sites from Λ changes this number by at most k. So a(n) = ∫₀¹N_{[1,n]}(x,e)dx satisfies |a(n+n′)−a(n)−a(n′)| ≤ 2, the limit 𝒩(e) = lim a(n)/n exists, and |a(n)−n𝒩(e)| ≤ 2.

**Lemma 3.7.** (i) |N_Λ(x,e)−|Λ|𝒩(e)| ≤ C|Λ|^{0.6} for all intervals Λ, x ∈ R, e ∈ 𝖤°∩R.
(ii) 0 ≤ 𝒩(e′)−𝒩(e) ≤ C𝗅_M/M if M ≥ C, e < e′ ≤ e+e^{−6K_{2M+1}}, e,e′ ∈ 𝖤°∩R. In particular 𝒩 is continuous.
(iii) Let F ⊂ Z be finite, let S be a finite union of disjoint compact intervals [a_i,b_i] ⊂ 𝖤°∩R, and ν(S) = Σ_i(𝒩(b_i)−𝒩(a_i)). Let 𝖷 ⊂ R be a measurable set such that for every x ∈ 𝖷 there are a unit vector φ with supp φ ⊂ F, a number e ∈ R and ϵ > 0 with ‖(h(x)−e)φ‖ ≤ ϵ, [e−2ϵ,e+2ϵ] ⊂ S. If 𝖷 is contained in an interval of length ≤ 1, then |𝖷| ≤ 2|F|ν(S).

**Proof.** (i) Let n = |Λ| be large; for bounded n there is nothing to prove. As det M_Λ = 1, we have ‖M_Λ(0,e)‖ ≥ 1; so by (3.2) there is an interval Λ′ ⊂ Λ with |Λ∖Λ′| ≤ 2 and |P_{Λ′}(0,e)| ≥ ½. The function P_{Λ′}(·,e) is holomorphic in |Im z| < 3y_b, and log|P_{Λ′}(z,e)| ≤ Cn in the rectangle {|Re z| < 2, |Im z| < 2y_b}. Let G be the Green function of this rectangle with the pole 0. By Jensen's formula Σ_jG(z_j) ≤ Cn+log 2, where the sum is over the zeros z_j of P_{Λ′}(·,e) in the rectangle. As G is bounded below by a positive constant on [0,1], P_{Λ′}(·,e) has at most Cn zeros in [0,1]. N_{Λ′}(·,e) is constant between these zeros. At a zero exactly one eigenvalue is equal to e, because the eigenvalues of h_{Λ′}(x) are simple and depend continuously on x; so the value of N_{Λ′}(·,e) at a zero differs by at most 1 from the values on both sides. Hence the total variation of N_{Λ′}(·,e) on [0,1] is at most twice the number of zeros, and so ≤ Cn. As ω ∈ DC_*, there is a denominator q of a convergent of ω with n^{0.45}/C ≤ q ≤ n^{1/2} (n large). Let n′ = |Λ′|. By the Denjoy–Koksma inequality |q^{−1}Σ_{0≤j<q}N_{Λ′}(x+jω,e)−a(n′)| ≤ Cn/q. Since N_{Λ′}(x+jω,e) = N_{Λ′+j}(x,e) differs from N_{Λ′}(x,e) by at most j, and |a(n′)−n′𝒩(e)| ≤ 2, (i) follows for Λ′. As |N_Λ−N_{Λ′}| ≤ 2, it follows for Λ.

(ii) By Lemma 3.4 (iii) N_{[−M,M]}(x,e′)−N_{[−M,M]}(x,e) ≤ C𝗅_M for all x; integrate.

(iii) Let F ⊂ [−R,R] and let N be large. For x ∈ [0,1] let 𝒢(x) be the set of all n ∈ [R+2,N−R−1] with x+nω ∈ 𝖷+Z. Then ∫₀¹#𝒢(x)dx = (N−2R−2)|𝖷|. For n ∈ 𝒢(x) let φ_n be the translate by n of the vector φ that belongs to the point of 𝖷 congruent to x+nω. It is supported in n+F ⊂ [2,N−1], so ‖(h_{[1,N]}(x)−e)φ_n‖ ≤ ϵ and ‖χ_S(h_{[1,N]}(x))φ_n‖² ≥ 1−¼. So the trace of 1_{n+F}χ_S(h_{[1,N]}(x)) is ≥ ¾. Every site belongs to at most |F| of the sets n+F. So |F|·tr χ_S(h_{[1,N]}(x)) ≥ ¾#𝒢(x). We integrate over x, divide by N and let N → ∞; by (ii) single points do not matter. ∎

**3.4 Gluing.** Fix an integer C₁₁ ≥ 100·49^{2J+2}·γ^{−1}. For A ≥ 1 and k ∈ Z let W_k^A = {n ∈ Z : |n−k| ≤ C₁₁A}.

**Lemma 3.8.** Let x ∈ R, e ∈ 𝖤, M ≥ C.
(i) If X ⊂ Y ⊂ [−M,M] are intervals and Y has loss ≤ s at (x,e), then X has loss ≤ s+2K_{2M+1}. If Y has right (left) edge loss ≤ s and X has the same right (left) end point, then X has right (left) edge loss ≤ s+2K_{2M+1}.
(ii) Let X = [a,b′], Y = [a′,b] ⊂ [−M,M], a ≤ a′ ≤ b′ ≤ b, have loss ≤ s at (x,e), where s ≥ K = K_{2M+1}, and let γ(b′−a′+1) ≥ 6s+3. Then [a,b] has loss ≤ 7s at (x,e).
(iii) There is C₁₂ with the following property. Let 𝗅_{2M} ≤ A ≤ M/(2C₁₁), let X ⊂ [−M,M] be an interval, and suppose that for all k ∈ X the window W_k^A has loss ≤ 2A at (x,e). Then X has loss ≤ C₁₂A at (x,e).
(iv) Part (ii) is also true if “loss” is replaced by “right edge loss” for Y and for [a,b], or by “left edge loss” for X and for [a,b]. If, in the situation of (ii), X has left edge loss ≤ s and Y has right edge loss ≤ s instead of the losses, then log|P_{[a,b]}(x,e)| ≥ |[a,b]|L(e)−7s.

**Proof.** Write L = L(e). (i) ‖M_Y‖ ≤ ‖M_{Y_r}‖‖M_X‖‖M_{Y_l}‖ with the two parts Y_l, Y_r of Y∖X; use (3.3). If Y_r = ∅, the first row of M_Y is the first row of M_X multiplied by M_{Y_l}.
(ii) If a = a′ or b = b′ this is trivial. Let Z = [a′,b′], l = [a,a′−1], r = [b′+1,b], σ = ‖M_Z‖. Then σ ≥ ‖M_X‖/‖M_l‖ ≥ e^{|Z|L−s−K}. Let u,w be unit vectors with M_Zg = σ⟨w,g⟩u+σ^{−1}⟨w^⊥,g⟩u^⊥ (singular value decomposition, det M_Z = 1). Let f be a unit vector with |M_Xf| = ‖M_X‖ and g = M_lf; so |g| ≤ e^{|l|L+K} and σ|⟨w,g⟩| ≥ e^{|X|L−s}−σ^{−1}|g| ≥ ½e^{|X|L−s}, because 2|Z|L ≥ 2s+2K+1. In the same way e^{|Y|L−s} ≤ ‖M_rM_Z‖ ≤ σ|M_ru|+σ^{−1}‖M_r‖ gives σ|M_ru| ≥ ½e^{|Y|L−s}. Hence, since σ ≤ e^{|Z|L+K},

  |M_{[a,b]}f| ≥ σ|⟨w,g⟩||M_ru|−σ^{−1}|g|‖M_r‖ ≥ ¼e^{|X|L+|Y|L−2s−|Z|L−K}−e^{−|Z|L+s+3K+|l|L+|r|L} ≥ ⅛e^{|[a,b]|L−2s−K},

because 2|Z|L ≥ 3s+4K+log 8 follows from the assumption on |Z| (for s ≥ K ≥ 4 we have 3s+4K+3 ≤ 12s+6). So the loss is ≤ 2s+K+log 8 ≤ 7s.
(iii) Let X = [a,b], w = C₁₁A, and let c₁ < … < c_r, r ≤ 2J, be the points of X in the set 𝒞 of Lemma 3.3 for [−2M,2M], T = 𝗅_{2M}. If r = 0, X has loss < 𝗅_{2M} ≤ A. Let r ≥ 1. We construct intervals X₁, X₂, …, X_r with X_i ⊃ [a,c_i+w] and loss ≤ s_i, s₁ ≤ 14A, s_{i+1} ≤ 49s_i. If c₁−a ≤ w, let X₁ = W_{c₁}^A. If c₁−a > w, then [a,c₁−1] has loss < A, and it has an overlap with W_{c₁}^A of w points; by (ii) X₁ = [a,c₁+w] has loss ≤ 14A. Let X_i be constructed. If c_{i+1} ≤ c_i+w/2, then either X_i∪W_{c_{i+1}}^A = W_{c_{i+1}}^A =: X_{i+1}, or we apply (ii) to X_i and W_{c_{i+1}}^A, whose overlap has at least w points. If c_{i+1} > c_i+w/2, the interval [c_i+1,c_{i+1}−1] has loss < 𝗅_{2M} and has an overlap ≥ w/2−1 with X_i and with W_{c_{i+1}}^A; apply (ii) twice (if one of two intervals contains the other, there is nothing to do). In the end, X_r ∪ [c_r+1,b] ⊃ X is treated in the same way. The assumption γ|Z| ≥ 6s+3 is satisfied in all steps by the choice of C₁₁, as all s are ≤ 14·49^{2J}·7A. By (i) X has loss ≤ C₁₂A.
(iv) The first row of M_Y is the first row of M_r multiplied by M_Z. So for right edge losses replace M_r by its first row (by (1,0) if r is empty) in the proof of (ii); for left edge losses take the fixed vector f = (1,0)^⊤. For the last statement do both; the first component of M_{[a,b]}(1,0)^⊤ is P_{[a,b]}. ∎

**Lemma 3.9 (good ends).** Let x ∈ R, e ∈ 𝖤, M ≥ C, s ≥ 𝗅_M, m = ⌈4s/γ⌉+4, and let a ≤ b be integers with [a,b+m] ⊂ [−M,M] such that all intervals [a,b′], b ≤ b′ ≤ b+m, have loss ≤ s at (x,e). Then there is b′ ∈ [b,b+m−1] such that both intervals [a,b′] and [a,b′+1] have right edge loss ≤ 3s at (x,e). The mirror image is true for left ends.

**Proof.** Let r_n = (P_{[a,n]},−P_{[a+1,n]})(x,e) be the first row of M_{[a,n]}. By (3.2) the second row is r_{n−1}, and r_{n+1} = (e−v(x+(n+1)ω))r_n−r_{n−1}. Let L = L(e), l(n) = n−a+1. For n ∈ [b,b+m] we have |r_n|²+|r_{n−1}|² ≥ e^{2(l(n)L−s)}. Call n *bad* if |r_n| < e^{l(n)L−3s}. Two consecutive numbers n−1,n ∈ [b,b+m] cannot both be bad. Suppose that the lemma is false. Then two consecutive numbers in [b,b+m] cannot both be good, so good and bad numbers alternate. Let n₀ ∈ {b,b+1} be good. If n is bad and n±1 are good, then |r_{n−1}| ≥ ½e^{l(n)L−s}, so |r_{n+1}| ≤ C|r_n|+|r_{n−1}| ≤ (1+2Ce^{−2s})|r_{n−1}| ≤ (1+1/m)|r_{n−1}|. Hence |r_n| ≤ e|r_{n₀}| ≤ exp(l(n₀)L+K_{2M+1}+1) for all good n ∈ [n₀,b+m]. Let n be the largest good number ≤ b+m−1; so n ≥ b+m−2, n+1 is bad, and |r_n| ≥ ½e^{l(n+1)L−s}. So (n+1−n₀)γ ≤ K_{2M+1}+s+2 ≤ 3s. But n+1−n₀ ≥ m−2 ≥ 4s/γ+2. This is a contradiction. ∎

## 4. Relations, and the estimate (LD)

**4.1 Notation for two particles.** From now on ω ∈ 𝖦₀, that is, ω ∈ DC_♯ and L_i > 0 on Σ_i(ω), i = 1, 2, and R₀ = 2E_max+10. Section 3 is applied to v₁ and v₂. Let γ, J, y_b, C₀, A₀, C₁, C₇, β be constants that are valid for both. They, and all other constants below, are fixed once for all as functions of v₁, v₂, ω (from Section 8 on some of them depend also on the number δ₁ of 8.1). The numbers K_n are the same for both particles, and from now on ϖ denotes the maximum of the two functions ϖ of 3.1; (3.4) and (3.5) hold for it. The letters C, c denote positive constants that depend only on v₁, v₂, h_*, ω; "A large" means A ≥ C. We write h_i = h_{v_i,ω}, L_i, M^i_Λ, P^i_Λ, 𝒱^i_A for the objects of Section 3 that belong to v_i.

**Definition.** Let E ∈ [−E_max,E_max], A ≥ 1. A pair (x,y) ∈ R² is *A-related at E* if there is a number e with e ∈ 𝒱¹_A(x) and E−e ∈ 𝒱²_A(y). Let Rel_A(E) be the set of these (x,y). By compactness {(x,y,E) : (x,y) ∈ Rel_A(E)} is closed. If (x,y) ∈ Rel_A(E), then |e|, |E−e| ≤ R₀−2 for A ≥ 1; so the restriction to 𝖤° in 3.2 plays no role. For x₀,y₀ ∈ R, |μ| ≤ 1 let

  𝖳_A(x₀,y₀,μ,E) = {t ∈ [0,1] : (x₀+t,y₀+μt) ∈ Rel_A(E)}.

*E has an A-relation* (with the slope μ, for (v₁,v₂)) if |𝖳_A(x₀,y₀,μ,E)| ≥ e^{−A^{1/4}} for some x₀,y₀ ∈ R. As |μ| ≤ 1, the order of the particles is important. *E has an A-relation for (v₂,v₁)* if this is true after v₁ and v₂ are exchanged in all definitions. Everything in Sections 5–10 is formulated for the order (v₁,v₂) and is also true for the order (v₂,v₁).

**Proposition 4.1.** There are c₆ > 0 and M₀ (depending on v₁,v₂,ω) with the following property. Let M ≥ M₀, A = M^{0.85}, E ∈ [−E_max,E_max], and suppose that E has no A-relation with any slope μ ∈ [−1,1], neither for (v₁,v₂) nor for (v₂,v₁). Then for all θ ∈ R² and e = (e₁,e₂) with ¼ ≤ max|e_i| ≤ 4 and for all t ∈ [0,1] outside a set of measure ≤ e^{−M^{1/5}} there is a real function g with supp g ⊂ Q_M(0), ‖(H_{ω,θ+te,0,0}−E)g−δ₀‖ ≤ e^{−c₆M}, ‖g‖ ≤ ¼e^{M^{0.95}}.

**Proof.** *Step 1 (one t).* Let (x,y) ∈ R² be a point such that (x+n₁ω,y+n₂ω) ∉ Rel_A(E) for all integers |n₁|,|n₂| ≤ M. We construct g for the operator H₀ = h₁(x)⊗1+1⊗h₂(y).

Let 𝖠 and 𝖡 be the restrictions of h₁(x) and h₂(y) to ℓ²([−M,M]), ψ_e the real unit eigenvectors of 𝖠, ψ′_b those of 𝖡 (all eigenvalues are simple). Let c₇ = β/2, and let 𝒮_A be the set of the eigenvalues e of 𝖠 with |ψ_e(0)| ≥ e^{−c₇M}, 𝒮_B the set of the eigenvalues b of 𝖡 with |ψ′_b(0)| ≥ e^{−c₇M}. *Claim: |e+b−E| > e^{−4A} for all e ∈ 𝒮_A, b ∈ 𝒮_B.* Suppose |e+b−E| ≤ e^{−4A}. Let n₁ be a maximum of |ψ_e(n)|e^{−β|n|} on [−M,M]. Then |ψ_e(n₁+k)| ≤ e^{β|k|}|ψ_e(n₁)|, and e^{−β|n₁|} ≥ |ψ_e(n₁)|e^{−β|n₁|} ≥ e^{−c₇M} gives |n₁| ≤ M/2. By Lemma 3.6, applied to ψ_e(n₁+·) and the phase x+n₁ω, e ∈ 𝒱¹_A(x+n₁ω), as C₇A+1 ≤ M/2. In the same way we find n₂, |n₂| ≤ M/2, for ψ′_b. Here (h₂(y)−(E−e))ψ′_b = (b+e−E)ψ′_b in [−M+1,M−1], which for |n−n₂| ≤ C₇A is of modulus ≤ e^{−4A+βC₇A}|ψ′_b(n₂)| = e^{−2A}|ψ′_b(n₂)|, since βC₇ = 2. So Lemma 3.6 gives E−e ∈ 𝒱²_A(y+n₂ω). Hence (x+n₁ω,y+n₂ω) ∈ Rel_A(E), a contradiction.

For e ∈ 𝒮_A let ρ_e = min(1,dist(e,E−𝒮_B)) (= 1 if 𝒮_B = ∅); so ρ_e ≥ e^{−4A}. There are at most 2(2M+1)² pairs consisting of an e ∈ 𝒮_A and an eigenvalue e′ of 𝖠 or of E−𝖡; so there is λ ∈ [1/3,1/2] such that ||e′−e|−λρ_e| ≥ ρ_e/(CM²) for all these pairs. Let 𝒟 = ∪_{e∈𝒮_A}D(e,λρ_e) and Γ = ∂𝒟, positively oriented. All centres are real; so 𝒟 = {x+iy : y² < G(x)} with G(x) = max_e((λρ_e)²−(x−e)²), every component of 𝒟 is bounded by a closed curve of finitely many circular arcs, and the closures of different components meet at most in real points. So the length of Γ is ≤ CM, and the residue theorem holds for 𝒟 and functions that are holomorphic near the closure of 𝒟 except for finitely many poles in 𝒟. The points of E−𝒮_B are not in the closure of 𝒟. For z ∈ Γ we have |z−e| = λρ_e for some e ∈ 𝒮_A; so the distance of z from all eigenvalues of 𝖠 and of E−𝖡 is ≥ e^{−4A}/(CM²) ≥ e^{−5A}. Hence for z ∈ Γ

  u_z = (𝖠−z)^{−1}δ₀, w_z = (𝖡−(E−z))^{−1}δ₀ satisfy ‖u_z‖,‖w_z‖ ≤ e^{5A}, also ‖(𝖠−z)^{−1}‖,‖(𝖡−(E−z))^{−1}‖ ≤ e^{5A}.  (4.1)

All z ∈ Γ and E−z are in 𝖤°. By Lemma 3.2 there are, as in the proof of Lemma 3.6, for every z ∈ Γ at least M/(8(J+1)) consecutive integers n ∈ [M/4,3M/4] for which the window [n−m,n+m], m = ⌈M^{1/2}⌉, has loss < 𝗅_M at (x,z). There (h₁(x)−z)u_z = 0, and Lemma 3.5 (i), applied ⌊M/(20(J+1)(m+1))⌋ times, gives an n₊ ∈ [M/4,3M/4] with |u_z(j)| ≤ e^{−2cM}‖u_z‖ ≤ e^{−cM} for j ∈ {n₊,n₊+1}. In the same way we find n₋ ∈ [M/4,3M/4] with |u_z(j)| ≤ e^{−cM} for j ∈ {−n₋,−n₋−1}. Let n₊, n₋ be the smallest integers with these properties, and χ_z = 1_{[−n₋,n₊]}; this is a Borel function of z ∈ Γ with finitely many values. Then (h₁(x)−z)χ_zu_z = δ₀+f_z with ‖f_z‖ ≤ 4e^{−cM}. As χ_zu_z is supported in [−M+1,M−1], also (𝖠−z)χ_zu_z = δ₀+f_z, so by (4.1) ‖χ_zu_z−u_z‖ ≤ e^{5A}·4e^{−cM} ≤ e^{−cM/2}. In the same way there are functions χ̃_z = 1_{[−ñ₋,ñ₊]} with (h₂(y)−(E−z))χ̃_zw_z = δ₀+f̃_z, ‖f̃_z‖ ≤ 4e^{−cM}, ‖χ̃_zw_z−w_z‖ ≤ e^{−cM/2}. Let

  g₀ = −(1/2πi)∮_Γ(χ_zu_z)⊗(χ̃_zw_z)dz, g = Re g₀.

supp g ⊂ Q_M(0) and ‖g‖ ≤ CMe^{10A} ≤ ¼e^{M^{0.95}}. As H₀−E = (h₁(x)−z)⊗1+1⊗(h₂(y)−(E−z)),

  (H₀−E)g₀ = −(1/2πi)∮_Γ(δ₀⊗w_z+u_z⊗δ₀)dz+O(e^{−cM/3}).

Now ∮_Γu_zdz = −2πiΣ_{e∈𝒟}ψ_e(0)ψ_e (sum over the eigenvalues of 𝖠 in 𝒟) = −2πiδ₀+2πiΣ_{e∉𝒟}ψ_e(0)ψ_e, and the last sum has norm ≤ CMe^{−c₇M}, because an eigenvalue e ∉ 𝒟 is not in 𝒮_A. And ∮_Γw_zdz = 2πiΣψ′_b(0)ψ′_b, where the sum is over the eigenvalues b of 𝖡 with E−b ∈ 𝒟; these are not in 𝒮_B, so the norm is ≤ CMe^{−c₇M}. Hence ‖(H₀−E)g₀−δ₀⊗δ₀‖ ≤ e^{−c₆M}. H₀ and E are real, so the same is true for g.

*Step 2 (the measure).* Let θ, e be as in the proposition, and let 𝖡𝖺𝖽 be the set of t ∈ [0,1] for which there are |n₁|,|n₂| ≤ M with (θ₁+te₁+n₁ω,θ₂+te₂+n₂ω) ∈ Rel_A(E). By Step 1 the function g exists for t ∈ [0,1]∖𝖡𝖺𝖽. Suppose |𝖡𝖺𝖽| > e^{−M^{1/5}}. Then for one pair (n₁,n₂) the measure is > e^{−M^{1/5}}/(2M+1)². Let |e₁| ≥ |e₂| (otherwise exchange the particles). With s = te₁ the points lie on the line (x₀′+s,y₀′+μs), μ = e₂/e₁, and s runs through an interval of length |e₁| ∈ [¼,4], which is covered by at most 4 intervals of length 1. So for suitable x₀, y₀ we get |𝖳_A(x₀,y₀,μ,E)| ≥ ¼·¼·e^{−M^{1/5}}/(2M+1)² ≥ e^{−A^{1/4}}, because A^{1/4} = M^{0.2125}. So E has an A-relation, a contradiction. ∎

*Consequence.* Suppose that 𝓔 ⊂ [−E_max,E_max] is compact and that there is A_* such that no E ∈ 𝓔 has an A-relation with A ≥ A_* (for (v₁,v₂) or (v₂,v₁), any slope in [−1,1]). Then (LD) holds for (ω,𝓔) with γ = c₆, σ₀ = 1/5 and some M_*.  (4.2)

The rest of the proof studies relations.

## 5. The transfer lemma

This section is potential theory on a branched cover of a disc. In the application the points of the cover are pairs (t,e), where e is an eigenvalue of a box for particle 1 at the phase x₀+t.

**Setting.** Let D′ ⊂ C be a disc with real centre t₀, let 𝒮 be a Riemann surface (not necessarily connected) and π: 𝒮 → D′ a proper holomorphic map of finite degree, non-constant on every component. Let ρ > 0 be smaller than the radius of D′, such that D = D(t₀,ρ) has no critical value of π on its boundary. Let 𝒰 ⊂ 𝒮 be open, and let 𝗉, 𝔩: 𝒰 → [0,∞] be superharmonic or ≡ ∞ on the components of 𝒰; let 𝗉 be continuous as a map into [0,∞], and C^∞ on {𝗉 < ∞}. Let c₀ > 0. A component of the open set {q ∈ 𝒰 : π(q) ∈ D, 𝗉(q) < 2c₀} is called *confined* if it is relatively compact in 𝒰. Let 𝖳 ⊂ [t₀−ρ/2,t₀+ρ/2] be compact, |𝖳| = pρ > 0, and let s ↦ q_s, 𝖳 → 𝒰, be continuous with π(q_s) = s. Let a > 0 and 𝔩(q_s) ≥ a for all s ∈ 𝖳. Put Λ_p = log(4e/p).

**Lemma 5.1.** (i) *(one point)* Let 𝒪′ be a confined component such that for all s ∈ 𝖳 there is at most one point of 𝒪′ over s, and if there is one, then it is q_s. Let q₁ ∈ 𝒪′, π(q₁) = t₁ ∈ [t₀−ρ/2,t₀+ρ/2] and 𝗉(q₁) ≤ c₀/(10Λ_p). Then 𝔩(q₁) ≥ a/(10Λ_p).

(ii) *(most points)* Suppose that all q_s, s ∈ 𝖳, lie in confined components, let 𝒪″ be the union of these components, and suppose 𝗉(q_s) ≤ ε for all s ∈ 𝖳 and that for every real t₁ ∈ D there are at most n_κ points of 𝒪″ over t₁. Then for all t₁ ∈ [t₀−ρ/2,t₀+ρ/2] outside a set of measure ≤ 24ερ/c₀ there is a q₁ ∈ 𝒪″ with π(q₁) = t₁ and 𝔩(q₁) ≥ a/(10n_κΛ_p).

**Proof.** *Preparations.* By Sard's theorem and Fubini's theorem there is c₀′ ∈ (c₀,2c₀) such that c₀′ is a regular value of 𝗉 on {𝗉 < ∞}, and for almost every real t ∈ D no point over t satisfies 𝗉 = c₀′. [The critical values of π in D′ and the points of 𝒮 over them are countable; over the other real t there are finitely many points; so for a.e. c₀′ the second property holds.] Let 𝒪 be the union of finitely many of the components of {q ∈ 𝒰 : π(q) ∈ D, 𝗉(q) < c₀′}, each of them contained in a confined component. In case (i) let 𝒪 be the component that contains q₁ (𝗉(q₁) < c₀, as Λ_p > 2); in case (ii) the union of all those components that contain a point q_s. These are finitely many, because {q_s : s ∈ 𝖳} is compact and the components are open and disjoint. The closure of 𝒪 is a compact subset of 𝒰. If q ∈ ∂𝒪, then π(q) ∈ ∂D or 𝗉(q) = c₀′. [Otherwise q would be an inner point of the open set above and would belong to one of its components.] In both cases there is a smooth arc through q which does not meet 𝒪: a part of π^{−1}(∂D) or of {𝗉 = c₀′}. So all boundary points of 𝒪 are regular for the Dirichlet problem. The same is true for 𝒮_D = π^{−1}(D). Let G_𝒪 and G_𝒮 be the Green functions of 𝒪 and 𝒮_D with the singularity −log|local coordinate|; they are symmetric, G_𝒪(·,q₀) is continuous on the closure of 𝒪 without q₀, it vanishes on ∂𝒪, and we put G_𝒪(q,q₀) = 0 if q and q₀ are in different components. Let G_D(t,s) = log(|ρ²−(t−t₀)conj(s−t₀)|/(ρ|t−s|)) be the Green function of D. Then

  G_D(t,s) ≤ log(2ρ/|t−s|) on D×D, G_D(t,s) ≥ log(5/4) > 0.22 for t,s ∈ [t₀−ρ/2,t₀+ρ/2].  (5.1)

For ζ ∈ 𝒮_D and t ∈ D

  Σ_{q∈π^{−1}(t)}G_𝒮(q,ζ) = G_D(t,π(ζ)) (points counted with multiplicity).  (5.2)

[The left side is a continuous function of t ∈ D∖{π(ζ)}, harmonic outside the critical values, hence harmonic; it vanishes on ∂D. If ζ has the ramification index m and w is a coordinate at ζ with t−π(ζ) = w^m, then the m points near ζ over t contribute −m·m^{−1}log|t−π(ζ)|+O(1). So the difference of the two sides is harmonic in D with boundary values 0.]

Let 𝖹 = {ζ ∈ ∂𝒪 : 𝗉(ζ) = c₀′, π(ζ) ∈ D}, and let ω_q be the harmonic measure of 𝒪 at q ∈ 𝒪. Then

  ω_q(𝖹) ≤ 𝗉(q)/c₀′ ≤ 𝗉(q)/c₀,  (5.3)

by the minimum principle for 𝗉−c₀′ω_·(𝖪), 𝖪 ⊂ 𝖹 compact. G_𝒮(ζ,q₀) = 0 for π(ζ) ∈ ∂D; so for q ∈ 𝒪, q₀ ∈ 𝒪

  G_𝒪(q,q₀) = G_𝒮(q,q₀)−∫_𝖹G_𝒮(ζ,q₀)dω_q(ζ),  (5.4)

and for q ∈ 𝒪, q₀ ∈ 𝒮_D outside the closure of 𝒪 the right side of (5.4) is 0, because then G_𝒮(·,q₀) is harmonic on 𝒪 and continuous on its closure. Now let s ∈ D be real and such that no point over s satisfies 𝗉 = c₀′. Then no point over s is in ∂𝒪. We sum (5.4) over all q₀ ∈ π^{−1}(s) and use (5.2):

  Σ_{q₀∈𝒪,π(q₀)=s}G_𝒪(q,q₀) = G_D(π(q),s)−∫_𝖹G_D(π(ζ),s)dω_q(ζ) for q ∈ 𝒪 and a.e. real s ∈ D.  (5.5)

*The potential.* Let 𝖳₁ = {s ∈ 𝖳 : q_s ∈ 𝒪}. This set is relatively open in 𝖳. In case (ii) we may assume ε < c₀, because otherwise there is nothing to prove; then 𝖳₁ = 𝖳. Let 𝖳₂ ⊂ 𝖳₁ be compact (𝖳₂ = 𝖳 in case (ii)), and

  Φ(q) = |𝖳|^{−1}∫_{𝖳₂}G_𝒪(q,q_s)ds, q in the closure of 𝒪.

By (5.4), (5.2) and (5.1) 0 ≤ G_𝒪(q,q_s) ≤ G_D(π(q),s) ≤ log(2ρ/|π(q)−s|). So Φ ≤ sup_z|𝖳|^{−1}∫_𝖳log(2ρ/|z−s|)ds ≤ log(2ρ)+1−log(|𝖳|/2) = Λ_p. The functions s ↦ log(2ρ/|z−s|) are uniformly integrable; so by Vitali's theorem Φ is continuous on the closure of 𝒪, and Φ = 0 on ∂𝒪. Φ is harmonic in 𝒪∖𝖸, 𝖸 = {q_s : s ∈ 𝖳₂}. *Claim:*

  𝔩 ≥ (a/Λ_p)Φ on 𝒪.  (5.6)

[On components with 𝔩 ≡ ∞ this is trivial. On 𝖸 it is true because 𝔩 ≥ a and Φ ≤ Λ_p. The function 𝔩−(a/Λ_p)Φ is superharmonic on 𝒪∖𝖸; its lower limits at ∂𝒪 are ≥ 0, since 𝔩 ≥ 0, Φ = 0 there; its lower limits at points of 𝖸 are ≥ 0, since 𝔩 is lower semicontinuous and Φ is continuous. So it is ≥ 0 by the minimum principle.]

*Proof of (i).* Let q₁ be as in (i), so q₁ ∈ 𝒪. By assumption the sum in (5.5) for q = q₁ and s ∈ 𝖳 consists of the term with q₀ = q_s if s ∈ 𝖳₁, and is 0 otherwise. We integrate (5.5) over 𝖳, and use (5.1), (5.3) and the bound ∫_𝖳G_D(z,s)ds ≤ |𝖳|Λ_p:

  |𝖳|^{−1}∫_{𝖳₁}G_𝒪(q₁,q_s)ds ≥ 0.22−(𝗉(q₁)/c₀)Λ_p ≥ 0.12.

If 𝖳₂ is large enough, then Φ(q₁) ≥ 1/10, and (i) follows from (5.6).

*Proof of (ii).* Here 𝖳₁ = 𝖳₂ = 𝖳. We use (5.5) with q = q_s and with t₁ in the place of s, and the symmetry of G_𝒪: for a.e. t₁ ∈ [t₀−ρ/2,t₀+ρ/2]

  Σ_{q₁∈𝒪,π(q₁)=t₁}Φ(q₁) = |𝖳|^{−1}∫_𝖳G_D(s,t₁)ds−R(t₁) ≥ 0.22−R(t₁), R(t₁) = |𝖳|^{−1}∫_𝖳∫_𝖹G_D(π(ζ),t₁)dω_{q_s}(ζ)ds.

By (5.1) ∫_{|t₁−t₀|≤ρ/2}G_D(z,t₁)dt₁ ≤ ρ(log(2ρ)+1−log(ρ/2)) < 2.4ρ for all z ∈ D. So by (5.3) ∫R(t₁)dt₁ ≤ 2.4ρε/c₀, and R(t₁) ≤ 0.1 outside a set of measure ≤ 24ερ/c₀. For these t₁ the sum is ≥ 0.12 and has at most n_κ terms; so one of them is ≥ 1/(10n_κ), and (5.6) gives the assertion. ∎

## 6. Propagation of relations

A relation on a set of t of measure e^{−2A^{1/4}} implies relations with a slightly smaller accuracy at *most* points of an interval of length A^{−o(1)}. Let ℓ(A) = exp(−C₉(loglog A)^{A₀}), where C₉ is a large constant, and κ_A = ⌈(log A)^{A₀+5}⌉.

**Proposition 6.1.** Let A ≥ C, E ∈ [−E_max,E_max], x₀,y₀ ∈ R, |μ| ≤ 1, and suppose |𝖳_A(x₀,y₀,μ,E)| ≥ e^{−2A^{1/4}}. Then there are a closed interval I with |I| = ℓ(A) and sets 𝖥₁, 𝖥₂ ⊂ [−A²,A²]∩Z with at most (log A)^{A₀+6} elements, such that for all t ∈ I outside a set of measure ≤ |I|(log A)^{−3} there are n₁ ∈ 𝖥₁, n₂ ∈ 𝖥₂ and e_t ∈ R with

  e_t ∈ 𝒱¹_{A′}(x₀+n₁ω+t), E−e_t ∈ 𝒱²_{A′}(y₀+n₂ω+μt) for all A′ ∈ [C,A^{0.7}].  (6.1)

Moreover, for these t there is a unit vector φ_t with supp φ_t ⊂ 𝖥₁ and ‖(h₁(x₀+t)−e_t)φ_t‖ ≤ e^{−γκ_A}, and the numbers E−e_t can be chosen in a union of at most (log A)^{A₀+6} intervals of length (log A)^{2A₀+12}(|μ||I|+e^{−γκ_A}), which does not depend on t.

**Proposition 6.5 (propagation of bad windows).** Let v be one of the potentials, h = h_{v,ω}, A ≥ C, k ∈ Z, and suppose that the set of all t ∈ [0,1] for which there is an e ∈ 𝒱_A(t) such that W_k^A has loss ≥ A at (t,e) has measure ≥ e^{−2A^{1/4}}. Then there is a closed interval I with |I| = ℓ(A), such that for all t ∈ I outside a set of measure ≤ |I|(log A)^{−3} there are integers n₁, k′ with |n₁| ≤ A², |k′−k| ≤ A² and an e ∈ 𝒱_{A^{0.7}}(t+n₁ω) such that W_{k′}^{A^{0.7}} has loss ≥ A^{0.7} at (t,e).

**6.1 Window systems.** Let κ ≥ 1 be an integer, a⁰ < b⁰ integers, 𝒞 ⊂ [a⁰,b⁰] a set with 1 ≤ #𝒞 ≤ 2J+1 and distance ≥ 32κ from a⁰ and b⁰. A *window system* 𝒲 for (a⁰,b⁰,𝒞,κ) consists of the following intervals.

(a) For neighbouring points c < c′ of 𝒞 with c′−c ≥ 32κ: the windows [c+2^iκ,c+2^{i+3}κ] and [c′−2^{i+3}κ,c′−2^iκ] for all i ≥ 0 with 2^{i+3}κ ≤ (c′−c)/2, and [c+k,c′−k], k = ⌈(c′−c)/16⌉.
(b) For c = max 𝒞 the windows [c+2^iκ,c+2^{i+3}κ] with i ≥ 0, 2^{i+3}κ ≤ (b⁰−c)/2, and their mirror images for min 𝒞 and a⁰.
(c) The two *end windows* W^r = [c+⌈(b⁰−c)/16⌉,b⁰−j_r], c = max 𝒞, and W^l = [a⁰+j_l,c−⌈(c−a⁰)/16⌉], c = min 𝒞, with fixed numbers j_r,j_l ∈ {0,1}.

Λ = [a⁰+j_l,b⁰−j_r] is called the *box* of the system. No window contains a point of 𝒞, |W| ≥ κ for all W ∈ 𝒲, and #𝒲 ≤ C log(b⁰−a⁰). Moreover

  *every n ∈ Λ with d = dist(n,𝒞) ≥ 16κ is contained in a W ∈ 𝒲 with |W| ≤ 8d, and the distance of n from the end points of W is ≥ d/4; for end windows this is true for the end point that is not an end point of Λ.*  (6.2)

[Let n lie between neighbouring points c < c′ of 𝒞, n−c = d ≤ (c′−c)/2; so c′−c ≥ 32κ. Let 2^{i+1}κ ≤ d < 2^{i+2}κ. If 2^{i+3}κ ≤ (c′−c)/2, take [c+2^iκ,c+2^{i+3}κ]. Otherwise c′−c < 8d; take [c+k,c′−k]: the distances are ≥ d−k and ≥ (c′−c)/2−k, k ≤ d/2+1. If n > c = max 𝒞, take the same window if 2^{i+3}κ ≤ (b⁰−c)/2, and otherwise W^r. The other cases are mirror images.]

**6.2 Frames.** A *frame* consists of E, x₀, y₀, μ as above; a real point t₀; numbers 0 < ρ ≤ r_\* ≤ 1, ρ ≤ y_b; e_\* ∈ R with |e_\*|, |E−e_\*| ≤ R₀−3; an integer κ and s₀ ≥ κ; and for i = 1, 2 a window system 𝒲_i for (a_i⁰,b_i⁰,𝒞_i,κ) with the box Λ_i, where [a_i⁰,b_i⁰] ⊂ [−M,M]. We put K = K_{2M+1}, 𝗅 = 𝗅_M and assume κ ≥ C₁₀(K+log M) with a large constant C₁₀. Let

  c₀ = γ/200, n_κ = (2J+1)(32κ+1), η = ϖ(r_\*+2ρ), ρ_κ = n_κ²(C_vρ+2e^{−2γκ}), and suppose ρ_κ < r_\*/4,  (6.3)

where C_v = sup{|v_i′(z)| : |Im z| ≤ 2y_b, i = 1, 2}+1. Let D′ = D(t₀,2ρ), D = D(t₀,ρ). The set {(t,e) : t ∈ D′, P¹_{Λ₁}(x₀+t,e) = 0} is an analytic curve in D′×C. Let 𝒮 be its normalization, π(t,e) = t, 𝖾(t,e) = e; these are holomorphic functions on 𝒮. For real t the matrix h_{1,Λ₁}(x₀+t) has |Λ₁| different real eigenvalues; so 𝒮 is a Riemann surface, π is a proper covering of degree |Λ₁| which is not branched over real points, and the points of 𝒮 over a real t are the eigenvalues. The map π has only finitely many critical values in the closed disc of radius 1.5ρ about t₀; so there is ρ̃ ∈ [ρ,1.01ρ] such that ∂D(t₀,ρ̃) contains none of them. We keep D′, η and ρ_κ, replace D by D(t₀,ρ̃), and apply Section 5 with ρ̃ in place of ρ. The interval [t₀−ρ/2,t₀+ρ/2] is contained in [t₀−ρ̃/2,t₀+ρ̃/2], and all estimates below have room for the factor 1.01. Let

  𝒰 = {q ∈ 𝒮 : |𝖾(q)−e_\*| < r_\*}.

For q ∈ 𝒰 over t with e = 𝖾(q) and a window W ∈ 𝒲₁, which is not an end window, let

  𝗉¹_W(q) = [|W|(L₁(e_*)+η)+K_{|W|}+1−log‖M¹_W(x₀+t,e)‖₂]/min(|W|,s₀),

‖·‖₂ the Hilbert–Schmidt norm; for the end window W^r (W^l) replace ‖M¹_W‖₂ by the Euclidean norm of the first row (first column) of M¹_W. For W ∈ 𝒲₂ let 𝗉²_W be the same with L₂(E−e_*), M²_W(y₀+μt,E−e). Let 𝗉 be the sum of all 𝗉¹_W, W ∈ 𝒲₁, and 𝗉²_W, W ∈ 𝒲₂, and

  𝔩(q) = |Λ₂|(L₂(E−e_*)+η)+K_{|Λ₂|}−log|P²_{Λ₂}(y₀+μt,E−e)|.

For q ∈ 𝒰 we have |e−e_\*| < r_\*, |Im t| < 2ρ; so |L₁(e,Im t)−L₁(e_\*)| ≤ η, and the same for L₂(E−e,Im(μt)). Hence by (3.3) all these functions are ≥ 0. log‖M‖₂ = ½log Σ|entries|² is subharmonic and C^∞, since det M = 1; the same is true for the norms of the rows and columns, which do not vanish. So 𝗉 and 𝔩 have the properties required in Section 5.

**Lemma 6.2 (localization and confinement).** Let q ∈ 𝒰, 𝗉(q) < 2c₀, t = π(q), e = 𝖾(q).

(i) Let φ: Λ₁ → C, f = (h_{1,Λ₁}(x₀+t)−e)φ. For n ∈ Λ₁ with d = dist(n,𝒞₁) ≥ 16κ

  |φ(n)| ≤ e^{−γd/8}max|φ|+e^{2c₀s₀+κ}max|f|.

The same is true for φ: Λ₂ → C, f = (h_{2,Λ₂}(y₀+μt)−(E−e))φ and 𝒞₂.
(ii) Every component of {q′ ∈ 𝒰 : π(q′) ∈ D, 𝗉(q′) < 2c₀} that contains a point q₀ with |𝖾(q₀)−e_\*| ≤ r_\*/2 is confined, and |𝖾−𝖾(q₀)| ≤ ρ_κ on it.
(iii) Over every real t ∈ D there are at most 2n_κ points q′ ∈ 𝒰 with 𝗉(q′) < 2c₀.

**Proof.** (i) Let W be the window of (6.2) for n. Its loss (its edge loss, if it is an end window) at (x₀+t,e) is ≤ |W|(L₁(e_*)+η)−log‖M¹_W‖₂+1 ≤ min(|W|,s₀)𝗉¹_W(q) ≤ 2c₀min(8d,s₀). By Lemma 3.5 (i) (and (ii) for end windows, as φ = 0 outside Λ₁) |φ(n)| ≤ 4e^{2c₀min(8d,s₀)+2K}(2e^{−γd/4}max|φ|+|W|max|f|). As 16c₀d = 0.08γd and 2K+3 ≤ 0.04γd, the first term is ≤ e^{−γd/8}max|φ|; and 4e^{2K}|W| ≤ e^κ.

(ii) Let q′ be a point with 𝗉(q′) < 2c₀, t′ = π(q′) ∈ D, e′ = 𝖾(q′), and let φ be an eigenvector, h_{1,Λ₁}(x₀+t′)φ = e′φ, max|φ| = 1. Let Λ^κ = {n ∈ Λ₁ : dist(n,𝒞₁) ≤ 16κ}; it has at most n_κ points. By (i) |φ(n)| ≤ e^{−2γκ} for n ∉ Λ^κ. So the restriction φ^κ of φ to Λ^κ satisfies |((h_{1,Λ^κ}(x₀+t₀)−e′)φ^κ)(n)| ≤ C_vρ+2e^{−2γκ}, and ‖φ^κ‖ ≥ 1. Hence e′ has distance ≤ n_κ^{1/2}(C_vρ+2e^{−2γκ}) from the spectrum of the self-adjoint matrix h_{1,Λ^κ}(x₀+t₀), which does not depend on q′ and has at most n_κ points. So on a connected set of such q′ the function 𝖾 varies by at most 2n_κ^{3/2}(C_vρ+2e^{−2γκ}) ≤ ρ_κ. If the component contains q₀, then |𝖾−e_\*| ≤ r_\*/2+ρ_κ < r_\* on it. So its closure in 𝒮 is a compact subset of 𝒰.

(iii) For real t orthonormal eigenvectors φ_j that belong to such points satisfy Σ_{n∉Λ^κ}|φ_j(n)|² ≤ (2M+1)e^{−4γκ} ≤ ½ by (i). So Σ_{n∈Λ^κ}|φ_j(n)|² ≥ ½, and the sum over j is ≤ #Λ^κ ≤ n_κ. ∎

**Lemma 6.3 (from 𝔩 to a relation).** Let q₁ ∈ 𝒰 with 𝗉(q₁) < 2c₀, π(q₁) = t₁ ∈ D real, e = 𝖾(q₁), and 𝔩(q₁) ≥ a₁. Suppose a₁ ≥ 8(|Λ₂|η+K), a₁ ≥ 100𝗅²κ, s₀ ≤ a₁/(10c₀𝗅²). Let A″ = a₁/(4𝗅²), and suppose that 𝒞_i has a distance ≥ 16κ+C₇A″+3 from the end points of Λ_i. Then there are integers n₁,n₂ with dist(n_i,𝒞_i) < 16κ and

  e ∈ 𝒱¹_{A′}(x₀+n₁ω+t₁), E−e ∈ 𝒱²_{A′}(y₀+n₂ω+μt₁) for all A′ ∈ [C,A″].

There is a unit vector φ supported in {n : dist(n,𝒞₁) ≤ 16κ} with ‖(h₁(x₀+t₁)−e)φ‖ ≤ e^{−γκ}. And E−e has distance ≤ n_κ(C_v|μ||t₁−t₀|+e^{−γκ}) from the spectrum of h_{2,Λ₂^κ}(y₀+μt₀), where Λ₂^κ = {n ∈ Λ₂ : dist(n,𝒞₂) ≤ 16κ}.

**Proof.** log|P²_{Λ₂}(y₀+μt₁,E−e)| ≤ |Λ₂|L₂(E−e)+2|Λ₂|η+K−a₁ ≤ |Λ₂|L₂(E−e)−a₁/2. By Lemma 3.4 (ii) there is an eigenvalue b of h_{2,Λ₂}(y₀+μt₁) with |b−(E−e)| ≤ exp(−a₁/(2𝗅²)) = e^{−2A″}. Let χ be an eigenvector, max|χ| = 1. By Lemma 6.2 (i) with f = (b−(E−e))χ, |χ(n)| ≤ e^{−2γκ}+exp(2c₀s₀+κ−a₁/(2𝗅²)) ≤ 2e^{−2γκ} for dist(n,𝒞₂) ≥ 16κ; indeed 2c₀s₀ ≤ a₁/(5𝗅²) and κ ≤ a₁/(100𝗅²), so the second term is ≤ e^{−a₁/(4𝗅²)} ≤ e^{−2κ}, and γ ≤ 1. So |χ| takes its maximum at a point n₂ with dist(n₂,𝒞₂) < 16κ. Lemma 3.6 applies to χ(n₂+·) for every accuracy A′ ∈ [C,A″], because |f| ≤ e^{−2A′} and [n₂−C₇A′−2,n₂+C₇A′+2] ⊂ Λ₂. In the same way one treats an eigenvector φ⁰ of h_{1,Λ₁}(x₀+t₁) with the eigenvalue e, max|φ⁰| = 1. Its restriction to {n : dist(n,𝒞₁) ≤ 16κ} satisfies the eigenvalue equation up to an error with at most 8(J+1) non-zero values, which are ≤ 2e^{−2γκ}; normalize it to get φ. The restriction of χ to Λ₂^κ satisfies the equation for h_{2,Λ₂^κ}(y₀+μt₀) and the energy E−e up to an error with values ≤ C_v|μ||t₁−t₀|+4e^{−2γκ}+e^{−2A″}; this gives the last statement, as in the proof of Lemma 6.2 (ii). ∎

**Lemma 6.4 (initial data).** Let A be large, M = ⌈2C₇A⌉+2, let κ be an integer with C₁₀(K+log M) ≤ κ ≤ c₉A, where c₉ = C₇/(40(2J+3)), and let 0 < ρ ≤ r_\* ≤ 1 and s₀ ≥ κ be given such that (6.3) holds and r_\* ≥ e^{−A/2}. Let 𝖳 ⊂ [t₀−ρ/2,t₀+ρ/2] be compact, |𝖳| > 0, and (x₀+s,y₀+μs) ∈ Rel_A(E) for all s ∈ 𝖳. Then there are e_\*, a_i⁰, b_i⁰, 𝒞_i, 𝒲_i (i = 1, 2) that form with these data a frame, a compact set 𝖳₁ ⊂ 𝖳 with |𝖳₁| ≥ r_\*A^{−C}|𝖳|, and a continuous map s ↦ q_s ∈ 𝒰, s ∈ 𝖳₁, with π(q_s) = s, |𝖾(q_s)−e_\*| ≤ r_\*/3,

  𝔩(q_s) ≥ A/2, 𝗉(q_s) ≤ ε := C log A·[(𝗅+K)/κ+(𝗅+K)/s₀+η+ηA/s₀].

The distance of 𝒞_i from the end points of Λ_i is ≥ c₈A with c₈ = C₇/(2J+3). As κ ≤ c₉A = c₈A/40, this distance is ≥ 32κ+2 for large A, as required in 6.1.

**Proof.** For s ∈ 𝖳 let e_s be the smallest number in 𝒱¹_A(x₀+s)∩(E−𝒱²_A(y₀+μs)); this is a Borel function of s, because the set of all (s,e) in question is compact. Let 𝒞₁(s) ⊂ [−M,M] be the set of Lemma 3.3 for (x₀+s,e_s) and T = 𝗅, together with the point 0, and 𝒞₂(s) the same for (y₀+μs,E−e_s) and particle 2. The interval [C₇A,2C₇A] contains a sub-interval of length ≥ C₇A/(2J+2)−1 without points of 𝒞_i(s); let b_i⁰(s) be the integer part of its right end point (take the first such interval of a fixed partition), and define a_i⁰(s) < 0 in the same way; points of 𝒞_i(s) outside [a_i⁰(s),b_i⁰(s)] are omitted. With κ and these numbers the window systems are defined up to the numbers j_r,j_l. The interval W⁰ = [c+⌈(b⁰−c)/16⌉,b⁰], c = max 𝒞_i(s), contains no point of 𝒞_i(s), so its loss is < 𝗅, and by (3.3′) we can choose j_r such that W^r has right edge loss ≤ 𝗅+1 at the point in question; similarly j_l on the left. There are at most A^C possibilities for all these data. So there is a set 𝖳′ ⊂ 𝖳, |𝖳′| ≥ r_\*A^{−C}|𝖳|, on which they are constant and |e_s−e_\*| ≤ r_\*/4 for a fixed e_\*. By Lusin's theorem there is a compact 𝖳₁ ⊂ 𝖳′ with |𝖳₁| ≥ ½|𝖳′| on which e_s is continuous. As Λ₁ ⊃ [−C₇A,C₇A], by (3.7) there is an eigenvalue of h_{1,Λ₁}(x₀+s) with distance ≤ e^{−A} from e_s; let q_s be the smallest eigenvalue with this property. The smallest eigenvalue in [e_s−e^{−A},e_s+e^{−A}] is a Borel function of s; so after a further application of Lusin's theorem q_s is continuous on 𝖳₁.

For a window W ∈ 𝒲₁ and e, e′ with |e−e_s|,|e′−e_s| ≤ e^{−A} a telescoping sum gives ‖M¹_W(x₀+s,e)−M¹_W(x₀+s,e′)‖ ≤ e^{|W|L₁(e_s)+4K−A}, because |W|ϖ(e^{−A}) ≤ 1. This is much smaller than e^{|W|L₁(e_s)−𝗅}. So the loss of W (for end windows: the edge loss) at (x₀+s,𝖾(q_s)) is ≤ 𝗅+3, and 𝗉¹_W(q_s) ≤ (2η|W|+2K+𝗅+5)/min(|W|,s₀). The same is true for particle 2. As |W| ≥ κ, |W| ≤ CA and #𝒲_i ≤ C log A, the estimate for 𝗉(q_s) follows. By (3.7) for particle 2, dist(E−𝖾(q_s),spec h_{2,Λ₂}(y₀+μs)) ≤ 2e^{−A}. So by Lemma 3.4 (iv) log|P²_{Λ₂}(y₀+μs,E−𝖾(q_s))| ≤ |Λ₂|L₂(E−𝖾(q_s))−A+C𝗅, and 𝔩(q_s) ≥ A−C𝗅 ≥ A/2. ∎

**Proof of Proposition 6.1.** κ = κ_A in both steps. Note K,𝗅 ≤ C(log A)^{A₀}, n_κ ≤ C(log A)^{A₀+5}.

*Step 1.* Let n = ⌈A²⌉, r_\* = e^{−6K_n}, ρ = r_\*², s₀ = A^{0.71}. By (3.4) η ≤ 3K_n/n ≤ A^{−1.9}, and as κ is much larger than K_n, ρ_κ ≤ r_\*^{3/2}. There is t₀ such that 𝖳 = 𝖳_A(x₀,y₀,μ,E)∩[t₀−ρ/2,t₀+ρ/2] has measure ≥ ⅓ρe^{−2A^{1/4}}. We apply Lemma 6.4. All components in question are confined by Lemma 6.2 (ii), and 𝖳₁ has the measure pρ with Λ_p ≤ 2A^{1/4}+C(log A)^{A₀} ≤ 3A^{1/4}. Here ε ≤ (log A)^{−3.5}. By Lemma 5.1 (ii) with 2n_κ in place of n_κ and a = A/2, for all t₁ ∈ I₁ = [t₀−ρ/2,t₀+ρ/2] outside a set of measure ≤ |I₁|(log A)^{−3} there is q₁ over t₁ in one of these components with 𝔩(q₁) ≥ a₁ = A/(40n_κΛ_p) ≥ A^{0.74}. The assumptions of Lemma 6.3 are satisfied, and A″ ≥ A₂ := A^{0.72}. So for these t₁ there are n₁, n₂ with |n_i| ≤ M and (x₀+n₁ω+t₁,y₀+n₂ω+μt₁) ∈ Rel_{A₂}(E).

*Step 2.* For one pair (n₁,n₂) this holds for all t₁ in a compact set 𝖳′ ⊂ I₁ with |𝖳′| ≥ A^{−3}|I₁|. We replace x₀, y₀ by x₀+n₁ω, y₀+n₂ω and A by A₂, but keep κ = κ_A. Let B = 4A₀+20, r_\* = exp(−½C₉(loglog A)^{A₀}), ρ = r_\*² = ℓ(A), s₀ = A₂(log A)^{−4A₀−7}. If C₉ is large, then η ≤ (log A)^{−B} by (3.5), r_\* ≤ (log A)^{−10A₀−50}, so ρ_κ ≤ C(log A)^{2A₀+10}r_\*²+e^{−γκ} < r_\*/4. Let t₀ be the centre of I₁; then 𝖳′ ⊂ [t₀−ρ/2,t₀+ρ/2]. By Lemma 6.4 (with A₂ in place of A; κ_A is in the range allowed there) we get 𝖳₁ with |𝖳₁| = pρ, p ≥ A^{−C}r_\*|I₁|/ρ, Λ_p ≤ C(log A)^{A₀}, and ε ≤ C log A[(log A)^{−5}+(log A)^{−B+4A₀+7}+…] ≤ (log A)^{−3.5}. Now a₁ = A₂/(40n_κΛ_p) ≥ A₂(log A)^{−2A₀−6}, which is larger than 8(|Λ₂|η+K), and s₀ ≤ a₁/(10c₀𝗅²), A^{0.7} ≤ a₁/(4𝗅²). So by Lemmas 5.1 (ii) and 6.3 for all t₁ ∈ I = [t₀−ρ/2,t₀+ρ/2] outside a set of measure ≤ |I|(log A)^{−3} there are m_i with dist(m_i,𝒞_i) < 16κ and (6.1) with n_i+m_i in place of n_i. Let 𝖥_i be the set of the n_i+m with dist(m,𝒞_i) ≤ 16κ; it has at most n_κ ≤ (log A)^{A₀+6} elements. The statements about φ_t and E−e_t follow from Lemma 6.3 (φ_t is a translate of the φ there); the spectrum of h_{2,Λ₂^κ} has at most n_κ points. ∎

**Proof of Proposition 6.5.** This is the same proof with a simpler second part. In a frame we now take only the windows 𝒲₁ of the base state (x₀+t is replaced by the phase t, or t+n₁ω), 𝗉 = Σ_{W∈𝒲₁}𝗉¹_W, and

  𝔩(q) = |W|(L(e_*)+η)+K_{|W|}+1−log‖M_W(t,𝖾(q))‖₂

with one interval W, instead of the function 𝔩 in 6.2. It is ≥ 0 on 𝒰 and superharmonic. Lemma 6.2 remains true (without particle 2), and so does Lemma 6.4, with W = W_k^A. Here e_s is the smallest e ∈ 𝒱_A(s) for which W_k^A has loss ≥ A at (s,e); the set of these (s,e) is closed, so e_s is a Borel function of s. (In Step 2 below 𝒱_A(s) and W_k^A are replaced by 𝒱_{A₂}(s+n₁ω) and W_{k′}^{A₂}, and A by A₂.) 𝒞₂ is not needed, and 𝔩(q_s) ≥ A/2, because ‖M_W(s,𝖾(q_s))‖ ≤ ‖M_W(s,e_s)‖+e^{|W|L(e_s)+4K_{|W|}−A} ≤ e^{|W|L(e_s)−A+4K_{|W|}+1}. (Here |W| ≤ 2C₁₁A+1, so K_{|W|} ≤ C(log A)^{A₀}; W can be longer than 2M+1.) Instead of Lemma 6.3 we use: if 𝔩(q₁) ≥ a₁ ≥ 8(|W|η+K_{|W|}+1), then W has loss ≥ a₁/2 at (t₁,𝖾(q₁)), and by the part of Lemma 6.3 on particle 1, 𝖾(q₁) ∈ 𝒱_{A′}(t₁+n₁ω) for all A′ ∈ [C,a₁/(4𝗅²)], dist(n₁,𝒞₁) < 16κ.

*Step 1.* With the parameters of Step 1 above and W = W_k^A we have |W|η ≤ CA^{−0.9}, and for all t₁ ∈ I₁ outside a set of measure ≤ |I₁|(log A)^{−3} we get 𝔩(q₁) ≥ A^{0.74}. So W_k^A has loss ≥ ½A^{0.74} at (t₁,𝖾(q₁)). By Lemma 3.8 (iii), applied at the phase t₁+kω with M = CA, there is k′ with |k′−k| ≤ C₁₁A such that W_{k′}^{A₂} has loss ≥ A₂ = A^{0.72}.
*Step 2.* One pair (n₁,k′) belongs to all t₁ in a compact set 𝖳′ ⊂ I₁ with |𝖳′| ≥ A^{−3}|I₁|. We use the parameters of Step 2 above, the base site n₁, and W = W_{k′}^{A₂}. As |W| ≤ CA₂, |W|η ≤ CA₂(log A)^{−B}. So for all t₁ ∈ I outside a set of measure ≤ |I|(log A)^{−3} we get 𝔩(q₁) ≥ a₁ ≥ A₂(log A)^{−2A₀−6}, and by Lemma 3.8 (iii) a window W_{k″}^{A^{0.7}}, |k″−k| ≤ A², with loss ≥ A^{0.7}. ∎

*Remarks.* 1. The two steps are necessary because of the variation of L: in the first step the box has length ≍ A, and 𝔩 is known only up to an error of the order A·η; so the energy must vary only by exp(−(log A)^C) as long as the gain is A^{3/4} only.
2. *Relations at lower accuracies.* If E has an A-relation with slope μ, A ≥ C, then it has for every A′ with (log A)^5 ≤ A′ ≤ A^{0.7}, A′ ≥ C, an A′-relation with the same slope, and |𝖳_{A′}(x₀′,y₀′,μ,E)| ≥ ℓ(A)(log A)^{−2A₀−14} for some x₀′,y₀′.  (6.4)
[By (6.1) for at least half of the t ∈ I there are n_i ∈ 𝖥_i with (x₀+n₁ω+t,y₀+n₂ω+μt) ∈ Rel_{A′}(E). One pair (n₁,n₂) has a set of measure ≥ ½ℓ(A)(log A)^{−2A₀−12} in I. Shift I into [0,1]. The measure is larger than e^{−A′^{1/4}}.]

## 7. Double resonances of one particle

Let v ∈ {v₁,v₂}, h = h_{v,ω}. For A ≥ 1 and an integer k ≠ 0 let 𝖡𝖶_A(k) be the set of all x ∈ R such that for some e ∈ 𝒱_A(x) the window W_k^A = [k−C₁₁A,k+C₁₁A] has loss ≥ A at (x,e). It is closed and 1-periodic. For points x outside this set the site 0 cannot have a local value for which the neighbourhood of the site k is resonant.

**The set 𝖦 of frequencies.** Let 𝖦 = 𝖦(v₁,v₂) be the set of all ω ∈ DC_♯ with the following properties. (G1) L_i > 0 on Σ_i(ω) for i = 1, 2 (that is, ω ∈ 𝖦₀). (G2) For every integer j ≥ 1 there is k₀(ω,j) such that for v = v₁, v₂ and all integers k, m with |k| ≥ k₀(ω,j), 100log|k| ≤ m ≤ |k| the set 𝖳𝗋_{j,m,k}(ω) defined below satisfies |𝖳𝗋_{j,m,k}(ω)| ≤ e^{−m/4}.

*Definition of 𝖳𝗋.* As v is analytic, there is C_v′ such that for every m ≥ 1 there is a real trigonometric polynomial ṽ_m of degree ≤ C_v′m with sup_R|v−ṽ_m| ≤ e^{−2m}, sup_R|ṽ_m′| ≤ C_v′. We fix C_v′ and the ṽ_m as functions of v (for instance, partial sums of the Fourier series of v). Then 𝖦 depends only on v₁, v₂. Let N_j = jm², and for 1 ≤ r ≤ N_j let h̃^{(r)}(x,ω) be the restriction of h_{ṽ_m,ω}(x) to ℓ²([−r,r]). Its eigenvalues ẽ^{(r)}\_1 < … < ẽ^{(r)}\_{2r+1} are simple, so they are real analytic functions of (x,ω) ∈ R². Let δ = (2C_v′N_j+1)/|k|. 𝖳𝗋_{j,m,k}(ω) is the set of all x ∈ [0,1] such that for some r,r′ ≤ N_j and some i, i′

  |ẽ^{(r)}\_i(x,ω)−ẽ^{(r′)}\_{i′}(x+kω,ω)| ≤ 6e^{−m} and |(∂_xẽ^{(r′)}_{i′})(x+kω,ω)| ≥ δ.  (7.1)

**Lemma 7.1.** Almost every ω ∈ R with (G1) belongs to 𝖦.

**Proof.** DC_♯ has full measure. For (G2) fix j, v, and let first x ∈ [0,1], r, r′, i, i′ be fixed. Let g(ω) = ẽ^{(r)}\_i(x,ω)−ẽ^{(r′)}_{i′}(x+kω,ω). By the Feynman–Hellmann formula |∂_ωẽ^{(r)}_i| ≤ C_v′N_j. If (7.1) holds, then |g(ω)| ≤ ϵ := 6e^{−m} and |g′(ω)| ≥ |k|δ−2C_v′N_j = 1. So the measure of the set of these ω ∈ [0,1] is at most

  ∫_{|g|≤ϵ}|g′|dω = ∫_{−ϵ}^{ϵ}#{ω ∈ [0,1] : g(ω) = c}dc.

If g(ω) = c, then ω is a zero of R_c(ω) = ∏_{i,i′}(ẽ^{(r)}\_i(x,ω)−ẽ^{(r′)}\_{i′}(x+kω,ω)−c). This is a resultant of two characteristic polynomials; so it is a polynomial of degree ≤ CN_j² in the numbers ṽ_m(x+lω), ṽ_m(x+(k+l)ω), |l| ≤ N_j, hence a trigonometric polynomial in ω of degree ≤ CN_j²·m·(N_j+|k|). For fixed ω it is a non-zero polynomial in c; so for all but finitely many c it does not vanish identically in ω and has at most C_jm^7|k| zeros in [0,1]. So the measure is ≤ C_jm^7|k|e^{−m}. We sum over r,r′,i,i′ and integrate over x: ∫₀¹|𝖳𝗋_{j,m,k}(ω)|dω ≤ C_jm^{15}|k|e^{−m}. So the measure of the set of ω ∈ [0,1] with |𝖳𝗋_{j,m,k}(ω)| > e^{−m/4} is ≤ C_jm^{15}|k|e^{−3m/4}. The sum over m ≥ 100log|k| and |k| ≥ 2 is finite. The Borel–Cantelli lemma gives (G2) for a.e. ω ∈ [0,1], and everything is periodic in ω. ∎

From now on ω ∈ 𝖦 is fixed, and constants may depend on ω, also through (G2).

**Lemma 7.2 (weak estimate).** For all integers k with |k| ≥ C and all real A with (log|k|)^{1.2} ≤ A ≤ |k|^{1/40}

  |𝖡𝖶_A(k)∩[0,1]| ≤ e^{−A^{0.9}/5}+CA^{20}exp(−c(log|k|)^{1/A₀}).

**Proof.** Let m = ⌊A^{0.9}⌋; so 100log|k| ≤ m. Let j be a fixed integer with N_j = jm² ≥ C₁₁A+C₇A+2 for all A ≥ C. Let x ∈ 𝖡𝖶_A(k)∩[0,1], e ∈ 𝒱_A(x), W = W_k^A, 𝗅 = 𝗅_{⌈C₁₁A⌉}. As |P_W(x,e)| ≤ ‖M_W(x,e)‖ ≤ e^{|W|L(e)−A}, Lemma 3.4 (ii) (at the phase x+kω) gives an eigenvalue of h_W(x) in the distance ≤ e^{−A/𝗅²} ≤ e^{−2m} from e. And e has distance ≤ e^{−A} from an eigenvalue of h_{[−r,r]}(x), r = ⌊C₇A⌋. So there are i, i′ and r′ = ⌊C₁₁A⌋ such that |e−ẽ^{(r)}\_i(x,ω)| ≤ 2e^{−m}, |e−ẽ^{(r′)}\_{i′}(x+kω,ω)| ≤ 2e^{−m}. If |(∂_xẽ^{(r′)}\_{i′})(x+kω,ω)| ≥ δ, then x ∈ 𝖳𝗋_{j,m,k}(ω). By (G2) the measure of these x is ≤ e^{−m/4}.

For the other x the number e has distance ≤ 2e^{−m} from the set 𝖢𝖵 = {ẽ^{(r′)}\_{i′}(y,ω) : 1 ≤ i′ ≤ 2r′+1, y ∈ [0,1], |∂_yẽ^{(r′)}\_{i′}(y,ω)| < δ}. *𝖢𝖵 is contained in the union of at most Cm^{12} intervals of length ≤ 2δ.* [Let P(y,e) = det(e−h̃^{(r′)}(y,ω)), so ∂_yẽ_i = −P_y/P_e at e = ẽ_i(y). For δ′ ∈ (δ,2δ) the functions Q_±(y) = ∏_i(P_y±δ′P_e)(y,ẽ_i(y)) are symmetric in the eigenvalues; so they are trigonometric polynomials in y of degree ≤ C(r′)²m. As P_e(y,ẽ_i(y)) ≠ 0, for fixed y they are non-zero polynomials in δ′. So for some δ′ they do not vanish identically, and have at most Cm⁵ zeros in [0,1]. Hence for every i′ the set {y ∈ [0,1] : |∂_yẽ_{i′}| < δ′} is a union of at most Cm⁵ intervals, and ẽ_{i′} maps each of them onto an interval of length ≤ 2δ.] So there is a union S of at most Cm^{12} intervals of length ≤ 2δ+8e^{−m} ≤ |k|^{−1/2} that contains the (4e^{−m})-neighbourhood of 𝖢𝖵, and [e−2e^{−A},e+2e^{−A}] ⊂ S. By Lemma 3.7 (ii), with M = exp(c(log|k|)^{1/A₀}), every interval of length |k|^{−1/2} has ν-measure ≤ C𝗅_M/M. Intervals of S that meet are united; ν(S) is at most the sum of the ν-measures of the original intervals. So ν(S) ≤ Cm^{12}exp(−c(log|k|)^{1/A₀}), and by Lemma 3.7 (iii) with F = [−C₇A,C₇A]∩Z the measure of the set of these x is ≤ CA^{20}exp(−c(log|k|)^{1/A₀}). ∎

**Proposition 7.3 (double resonances).** There are C, c > 0 such that for v = v₁, v₂, all integers k with |k| ≥ C and all real A with (log|k|)² ≤ A ≤ exp(c(log|k|)^{1/A₀})

  |𝖡𝖶_A(k)∩[0,1]| ≤ e^{−A^{1/4}}.

**Proof.** Suppose that this is false for k, A; for large |k| also A is large. Proposition 6.5 gives an interval I, |I| = ℓ(A), such that for more than half of the t ∈ I there are integers |n₁| ≤ A², |k′−k| ≤ A² with t+n₁ω ∈ 𝖡𝖶_{A′}(k′−n₁), A′ = A^{0.7}. So

  ½ℓ(A) ≤ Σ_{|n₁|≤A²,|k′−k|≤A²}|𝖡𝖶_{A′}(k′−n₁)∩[0,1]|.

If c is small, then A² ≤ |k|^{1/100}; so |k|/2 ≤ |k′−n₁| ≤ 2|k| and (log(2|k|))^{1.2} ≤ A′ ≤ (|k|/2)^{1/40}. By Lemma 7.2 the right side is ≤ CA⁴(e^{−A′^{0.9}/5}+A^{20}exp(−c′(log|k|)^{1/A₀})) with c′ > 0 independent of c. If c ≤ c′/50, this is ≤ CA⁴e^{−A^{0.63}/5}+C exp(−(c′/2)(log|k|)^{1/A₀}). But ℓ(A) = exp(−C₉(loglog A)^{A₀}), and loglog A ≤ loglog|k|. So for large |k| we have a contradiction. ∎

## 8. The base

In this section a relation is localized in space, energy and time. The result is a pair of analytic functions E_♭(t), F_♭(t), local eigenvalues of the two particles near one site each, on an interval whose length is much larger than any power of A^{−1}, such that E_♭+F_♭ ≈ E, and such that the relation is very accurate at every point t where E_♭(t) and F_♭(t) are not in resonance with other sites.

**8.1 Parameters.** We fix δ₁ ∈ (0,1/(100A₀)] and B_♭ = 60A₀+1000. For A ≥ C(δ₁) let

  𝗓 = (loglog A)^{C₁₃}, k_A = ⌈(log A)^{δ₁}⌉, g = exp(−k_A²), ρ_♭ = g², s = (log A)^{2A₀+30}, κ = ⌈(log A)^{B_♭}⌉, N⁰ = ⌈2C₇A^{1/2}⌉,

where C₁₃ = A₀²+2 (see Lemma 8.1). The order is important: every power of loglog A is ≤ 𝗓^C, every power of 𝗓 is ≤ k_A^{1/10}, every power of k_A that will be used is ≤ log A, and s ≤ κ^{1/30}. We have ℓ(A) ≥ e^{−𝗓}, and by (3.5), as log(1/g) = k_A² is larger than any power of loglog A,

  ϖ(Cg) ≤ (log A)^{−B} for every B ≥ 1, if A ≥ C(δ₁,B).  (8.0)

In Sections 8–10 “A is large” means A ≥ C(δ₁).

**Lemma 8.1 (the slope is not small).** In the situation of Proposition 6.1, |μ| ≥ e^{−𝗓} for large A.

**Proof.** For the good t ∈ I in Proposition 6.1 (a set of measure ≥ ℓ(A)/2) we have ‖(h₁(x₀+t)−e_t)φ_t‖ ≤ e^{−γκ_A}, supp φ_t ⊂ 𝖥₁, and e_t is in a union of at most (log A)^{A₀+6} fixed intervals of length r = (log A)^{2A₀+12}(|μ|ℓ(A)+e^{−γκ_A}). Let S be the union of the 2e^{−γκ_A}-neighbourhoods of these intervals. Intervals of S that meet are united; ν(S) is at most the sum of the ν-measures of the original intervals. By Lemma 3.7 (iii) ℓ(A)/2 ≤ 2#𝖥₁ν(S). So one of the original intervals, S′, of length ≤ r+4e^{−γκ_A}, satisfies ν(S′) ≥ ℓ(A)(log A)^{−2A₀−14} ≥ exp(−C(loglog A)^{A₀}). By Lemma 3.7 (ii) with M = exp(C′(loglog A)^{A₀}) its length is ≥ exp(−6K_{2M+1}) ≥ exp(−C″(loglog A)^{A₀²}). As e^{−γκ_A} is much smaller, this gives |μ| ≥ e^{−𝗓}, because C₁₃ > A₀²+1. ∎

**8.2 Two facts on subharmonic functions.**

**Lemma 8.2 (two constants).** Let D = D(t₁,R), t₁ real, let 𝖳 ⊂ [t₁−R/2,t₁+R/2] be measurable, |𝖳| = pR > 0, and let u be subharmonic in D, u ≤ a in D and u ≤ a−b on 𝖳, b ≥ 0. Then u(t) ≤ a−b/(5log(4e/p)) for all complex t with |t−t₁| ≤ R/2.

**Proof.** We may assume that 𝖳 is compact. Let Φ(z) = |𝖳|^{−1}∫_𝖳G_D(z,s)ds with the Green function G_D of D. Φ is continuous on the closure of D, harmonic in D∖𝖳, 0 on ∂D, and as in Section 5 Φ ≤ Λ_p := log(4e/p). For |z−t₁|,|s−t₁| ≤ R/2 the pseudo-hyperbolic distance of z and s is ≤ 4/5, so G_D(z,s) ≥ log(5/4) > 1/5. The function u+(b/Λ_p)Φ is subharmonic in D∖𝖳, and its upper limits at ∂D and at the points of 𝖳 are ≤ a. So it is ≤ a. ∎

**Lemma 8.3 (minimum modulus).** Let c₁ ∈ C, R > 0, h ≥ 1, let f be holomorphic in D(c₁,16R), log|f| ≤ a there, and log|f(t₀)| ≥ a−h for some t₀ with |t₀−c₁| ≤ R.
(i) f has at most Ch zeros in D(c₁,8R).
(ii) If f₁,…,f_m are such functions (with the same c₁ and R, and with a_i, h_i), then there is R′ ∈ [R,3R/2] such that log|f_i(t)| ≥ a_i−C(m)h_i for |t−c₁| = R′ and all i.
(iii) Let c₁ be real. For H ≥ C the set of all real t with |t−c₁| ≤ R and log|f(t)| < a−Hh has measure ≤ CRe^{−cH}.
Here C, c are absolute constants, and C(m) depends only on m.

**Proof.** Let z₁,…,z_n be the zeros of f in D(c₁,8R). They lie in D(t₀,9R), so by Jensen's formula in D(t₀,14R) n·log(14/9) ≤ h. Let G(t) = log|f(t)|−Σ_jlog(|t−z_j|/(16R)). This function is subharmonic in D(c₁,16R), harmonic in D(c₁,8R), ≤ a+n on |t−c₁| = 14R, so ≤ a+n in D(c₁,14R), and G(t₀) ≥ a−h. By Harnack's inequality for a+n−G in D(c₁,8R) we have G ≥ a−Ch for |t−c₁| ≤ 2R, that is

  log|f(t)| ≥ a−Ch−Σ_jlog(16R/|t−z_j|) for |t−c₁| ≤ 2R.

(ii) For |t−c₁| = R′ we have |t−z_j| ≥ |R′−|z_j−c₁||. The mean over R′ ∈ [R,3R/2] of Σ_jlog(16R/|R′−|z_j−c₁||) is ≤ Cn ≤ Ch. Use Chebyshev's inequality for all i. (iii) Let n ≥ 1. By Hölder's inequality ∫_{|t−c₁|≤R}∏_j(16R/|t−z_j|)^{1/(2n)}dt ≤ sup_z∫_{|t−c₁|≤R}(16R/|t−z|)^{1/2}dt ≤ CR. So the set where Σ_jlog(16R/|t−z_j|) > H′ has measure ≤ CRe^{−H′/(2n)}. Take H′ = (H−C)h. ∎

**8.3 The base.**

**Proposition 8.4 (base).** Let A be large and let E, x₀, y₀, μ be as in Proposition 6.1. There are x_\*,y_\* ∈ [0,1) and e_♭ ∈ R such that with f_♭ = E−e_♭ the following is true.

(a) At (x_\*,e_♭) for particle 1 and at (y_\*,f_♭) for particle 2: every interval X contained in [16k_A,½κ²] or in [−½κ²,−16k_A] has loss ≤ k_A^{1/2}, and for all integers k with κ/4 ≤ |k| ≤ A/2 the window W_k^s has loss ≤ (log A)^{A₀+10}.

(b) There are integers q₁,…,q₄ ∈ [15κ,17κ] such that for all complex t with |t| ≤ 2ρ_♭ the matrix h₁(x_\*+t) restricted to Λ¹_♭ = [−q₁,q₂] has exactly one eigenvalue E_♭(t) in {|e−e_♭| < g/2}, and h₂(y_\*+μt) restricted to Λ²_♭ = [−q₃,q₄] has exactly one eigenvalue F_♭(t) in {|e−f_♭| < g/2}; both are algebraically simple. E_♭ and F_♭ are holomorphic, real for real t, and |E_♭(t)−e_♭|, |F_♭(t)−f_♭| ≤ C|t|+e^{−κ/C₇}. For real t these matrices have no other eigenvalues in {|e−e_♭| < g/2}, {|e−f_♭| < g/2}.

(c) For real t, |t| ≤ 2ρ_♭, let φ_t be a real unit eigenvector for the eigenvalue E_♭(t) of h_{1,Λ¹_♭}(x_*+t). Then |φ_t(0)| ≥ (20k_A)^{−1/2}, and |φ_t(n)| ≤ e^{−γ|n|/5} for n ∈ Λ¹_♭, |n| ≥ 32k_A. The same is true for particle 2.

(d) |E_♭(t)+F_♭(t)−E| ≤ exp(−κ^{0.9}) for |t| ≤ ρ_♭.

*Good points, admissible boxes.* A real t with |t| ≤ ρ_♭ is called *good* if for all integers k with κ/2 ≤ |k| ≤ 4N⁰ the window W_k^s has loss ≤ 2s at (x_\*+t,E_♭(t)) for particle 1 and at (y_\*+μt,F_♭(t)) for particle 2. By Lemma 3.8 (iii) then all intervals contained in ±[κ/2,4N⁰] have loss ≤ C₁₂s at these points. For a good t a box Λ = [−N,N′], 20κ ≤ N,N′ ≤ 4N⁰, is called *admissible at t* (for particle 1) if [⌈κ/2⌉,N′] has right edge loss ≤ 2C₁₂s and [−N,−⌈κ/2⌉] has left edge loss ≤ 2C₁₂s at (x_\*+t,E_♭(t)); in the same way for particle 2. By (3.3′), for a good t and arbitrary N,N′ ∈ [20κ+1,4N⁰] at least one of the boxes [−N+j,N′−j′], j,j′ ∈ {0,1}, is admissible.

(e) For every good t with |t| ≤ ρ_♭/2 there are boxes Λ₁, Λ₂ with [−N⁰,N⁰] ⊂ Λ_i ⊂ [−2N⁰,2N⁰], admissible at t for particle 1 and particle 2, an eigenvalue e of h_{1,Λ₁}(x_\*+t) and an eigenvalue b of h_{2,Λ₂}(y_\*+μt) such that

  |e−E_♭(t)| ≤ exp(−κ^{0.8}), |b−F_♭(t)| ≤ exp(−κ^{0.8}), |e+b−E| ≤ exp(−A^{0.45}).  (8.1)

**Proof.** *Step 1 (typical points).* For N ≥ 1 let s_N = (𝗓+log N)^{A₀+9}. Consider the t ∈ I for which (6.1) holds. For n₁ ∈ 𝖥₁, N = 2^ik_A ≤ A (i ≥ 0) and k with N ≤ |k| ≤ 16N we exclude the t with x₀+n₁ω+t ∈ 𝖡𝖶¹_{s_N}(k), and for n₂ ∈ 𝖥₂ those with y₀+n₂ω+μt ∈ 𝖡𝖶²_{s_N}(k). Proposition 7.3 can be used: (log|k|)² ≤ s_N; and s_N ≤ exp(c(log|k|)^{1/A₀}), because log s_N ≤ C(log𝗓+loglog N), log|k| ≥ log N ≥ δ₁loglog A, and log𝗓 = C₁₃logloglog A. As s_N^{1/4} ≥ (𝗓+log N)^{11/4}, the measure of the excluded set is ≤ (log A)^{A₀+6}Σ_NCN(1+|μ|^{−1})e^{−s_N^{1/4}} ≤ e^{−𝗓²}. So the set 𝖳_typ of all t ∈ I with (6.1) that are not excluded has measure ≥ |I|/2. Let t ∈ 𝖳_typ, let n₁, n₂, e_t be as in (6.1), and consider the point (x₀+n₁ω+t,e_t) for particle 1 (the argument is the same for (y₀+n₂ω+μt,E−e_t) and particle 2). As e_t ∈ 𝒱¹_{s_N}(x₀+n₁ω+t), the windows W_k^{s_N}, N ≤ |k| ≤ 16N, have loss < s_N. So by Lemma 3.8 (iii) every interval contained in ±[N,16N], N = 2^ik_A ≤ A, has loss ≤ C₁₂s_N; hence every interval contained in ±[N′,8N′], k_A ≤ N′ ≤ A, has loss ≤ C₁₂s_{N′}. For κ/8 ≤ |k| ≤ A the window W_k^s is contained in ±[|k|/2,2|k|], so its loss is ≤ C₁₂s_A ≤ (log A)^{A₀+10}. Let A′ = C₁₂(2𝗓)^{A₀+9}. For 2k_A ≤ |k| ≤ κ² the window W_k^{A′} is also contained in ±[|k|/2,2|k|], and its loss is ≤ C₁₂s_{κ²} ≤ A′. So by Lemma 3.8 (iii) every interval contained in ±[2k_A,κ²] has loss ≤ C₁₂A′ ≤ k_A^{1/2}−3.

*Step 2 (choice of the base).* We divide I into intervals of length between ρ_♭/8 and ρ_♭/4 and [−R₀,R₀] into intervals of length ≤ g/100. So there are one of these intervals J, a pair (n₁,n₂) ∈ 𝖥₁×𝖥₂ and an energy interval such that the set 𝖳′ of all t ∈ 𝖳_typ∩J with this pair and with e_t in this energy interval has measure ≥ g²ρ_♭. (𝖳_typ is a Borel set, and e_t can be chosen as a Borel function: for a fixed pair take the smallest e with (6.1).) Let t_♭ ∈ 𝖳′, x_\* = x₀+n₁ω+t_♭, y_\* = y₀+n₂ω+μt_♭, e_♭ = e_{t_♭}, 𝖳_♭ = 𝖳′−t_♭ ⊂ [−ρ_♭/4,ρ_♭/4]. From now on we write t for t−t_♭ and e_t for e_{t+t_♭}. At the end of Step 3 the origins of the two lattices will be shifted by less than 4k_A sites, and x_\*, y_\* will be reduced modulo 1.

*Step 3 (isolation).* By (3.3′) there is q₂ ∈ {16κ,16κ+1} such that [2k_A,q₂] has right edge loss ≤ k_A^{1/2}−2 at (x_\*,e_♭); choose q₁ in the same way on the left. Let t, e be complex numbers with |t| ≤ 2ρ_♭, |e−e_♭| ≤ g. By (3.5′) and (8.0) all intervals contained in ±[2k_A,κ²] have loss ≤ k_A^{1/2} at (x_\*+t,e), and the two edge losses are ≤ k_A^{1/2}, because k_A^{1/2} and K_{κ²} are much smaller than k_A² = log(1/g). By Lemma 3.8 (i), applied at the real point (x_\*,e_♭), the intervals [⌈n/2⌉,q₂], 4k_A ≤ n ≤ q₂, have right edge loss ≤ k_A^{1/2}−2+2K_{2κ²+1} there, and by (3.5′) right edge loss ≤ k_A^{1/2}+2K_{2κ²+1} at (x_\*+t,e). Let φ: Λ¹_♭ → C, f = (h_{1,Λ¹_♭}(x_\*+t)−e)φ. For n ∈ Λ¹_♭ with n ≥ 4k_A we use Lemma 3.5 (ii) for [⌈n/2⌉,q₂], and similarly for n ≤ −4k_A. This gives

  |φ(n)| ≤ ½e^{−γ|n|/4}max|φ|+e^{k_A}max|f| for n ∈ Λ¹_♭, |n| ≥ 4k_A.  (8.2)

By (6.1) e_♭ ∈ 𝒱¹_{A′}(x_\*) for A′ = 8κ/C₇, so h_{1,Λ¹_♭}(x_\*) has an eigenvalue e⁰ with |e⁰−e_♭| ≤ e^{−8κ/C₇}. *There is no other eigenvalue e′ of this matrix with |e′−e_♭| ≤ g.* Suppose there is one. Let φ, φ′ be orthogonal real unit eigenvectors for e⁰, e′. (8.2) with f = 0 holds for both. So |φ| has its maximum at a point n_\* with |n_\*| < 4k_A, and |φ(n_\*)| ≥ (10k_A)^{−1/2}. Let 𝗐(n) = φ(n+1)φ′(n)−φ(n)φ′(n+1). Then 𝗐(n)−𝗐(n−1) = (e⁰−e′)φ(n)φ′(n), which is ≤ 2g in modulus. Let R₁ = C₁₄k_A with a large constant C₁₄. As |𝗐(R₁)| ≤ 2e^{−γR₁/4}, we get |𝗐(n)| ≤ 2e^{−γR₁/4}+4R₁g ≤ 3e^{−γR₁/4} for |n| ≤ R₁. Let χ = φ′−αφ, α = φ′(n_\*)/φ(n_\*). Then χ(n_\*) = 0, |χ(n_\*+1)| = |𝗐(n_\*)/φ(n_\*)|, and (h₁(x_\*)−e⁰)χ = (e′−e⁰)φ′ on [−8k_A,8k_A]. So |χ(n)| ≤ e^{Ck_A}(|𝗐(n_\*)|+g) ≤ e^{−k_A} for |n| ≤ 4k_A, if C₁₄ is large. Outside [−4k_A,4k_A] we have |φ(n)|,|φ′(n)| ≤ e^{−γ|n|/4}. So 0 = ⟨φ′,φ⟩ = α‖φ1_{|n|≤4k_A}‖²+O(e^{−ck_A}), hence |α| ≤ e^{−ck_A}, and ‖φ′‖ ≤ Ce^{−ck_A}. This is a contradiction.

For |t| ≤ 2ρ_♭ the matrix h_{1,Λ¹_♭}(x_\*+t) differs from the self-adjoint matrix h_{1,Λ¹_♭}(x_\*) by a diagonal matrix of norm ≤ C_v|t| ≤ 2C_vg². The second matrix has exactly one eigenvalue in |e−e_♭| ≤ g. So by perturbation theory (constancy of the rank of the Riesz projection for the circle |e−e_♭| = g/2) the first matrix has exactly one eigenvalue E_♭(t) in |e−e_♭| < g/2; it is simple, holomorphic in t, and |E_♭(t)−e⁰| ≤ C_v|t|. This is (b) for particle 1; for particle 2 the proof is the same, as |μt| ≤ |t|. For real t the unit eigenvector is φ_t = ±φ+O(g), because the eigenvalue is isolated by g/2 and the perturbation is ≤ Cg². So |φ_t(n_\*)| ≥ (20k_A)^{−1/2}. Now we shift the origin of the lattice of particle 1 to n_\*, that is, we replace x_\* by x_\*+n_\*ω and all intervals X by X−n_\*. As |n_\*| < 4k_A, (c) follows from (8.2); (a) follows from Step 1; and q₁, q₂ are changed by less than 4k_A. We do the same for particle 2.

*Step 4 (proof of (d)).* Let t ∈ 𝖳_♭. By (6.1) with A′ = 8κ/C₇ and |e_t−e_♭| ≤ g/100 there is an eigenvalue of h_{1,Λ¹_♭}(x_*+t) in the distance ≤ e^{−8κ/C₇} from e_t, and by (b) it is E_♭(t). In the same way |E−e_t−F_♭(t)| ≤ e^{−8κ/C₇}. So the holomorphic function 𝗎 = E_♭+F_♭−E, which is bounded by 1 for |t| < 2ρ_♭, satisfies |𝗎| ≤ 2e^{−8κ/C₇} on 𝖳_♭. By Lemma 8.2 in D(0,2ρ_♭), with |𝖳_♭| ≥ g²ρ_♭, log|𝗎(t)| ≤ −cκ/log(1/g) for |t| ≤ ρ_♭. This gives (d).

*Step 5 (proof of (e)).* (In this step q, q_t^𝗃 and q₁ are points of the surface 𝒮, as in Sections 5 and 6; they have nothing to do with the integers q₁,…,q₄ in (b).) Let t ∈ 𝖳_♭. By Step 1 the windows W_k^s, κ/4 ≤ |k| ≤ A/2, have loss ≤ s at (x_\*+t,e_t) for particle 1 and at (y_\*+μt,E−e_t) for particle 2. So by Lemma 3.8 (iii) all intervals contained in ±[κ/2,A/4] have loss ≤ C₁₂s at these points. By Lemma 3.9 there is N₂ ∈ [N⁰+1,N⁰+Cs] such that [⌈κ/2⌉,N₂−j] has right edge loss ≤ 3C₁₂s for j = 0 and for j = 1; similarly we find N₁ for the left ends, and N₃, N₄ for particle 2. There are at most Cs⁴ possibilities for (N₁,…,N₄). So they are the same for all t in a set 𝖳₀ ⊂ 𝖳_♭ with |𝖳₀| ≥ cs^{−4}|𝖳_♭|. Fix them. For 𝗃 ∈ {0,1}⁴ let

  Λ₁^𝗃 = [−N₁+j₁,N₂−j₂], Λ₂^𝗃 = [−N₃+j₃,N₄−j₄],

and consider the frame (Section 6.2) with E, x_\*, y_\*, μ, t₀ = 0, ρ = ρ_♭, r_\* = g/4, e_\* = e_♭, ⌈κ/2⌉ in place of κ, s₀ = A^{1/2}(log A)^{−10B_♭}, 𝒞₁ = 𝒞₂ = {0} and the boxes Λ_i^𝗃. (6.3) is satisfied, since ρ_κ ≤ Cκ²(g²+e^{−γκ}) < g/16. All windows of the frame are contained in ±[κ/2,2N⁰]. Let t ∈ 𝖳₀. By (6.1) for A′ = A^{1/2}, and since the origin was shifted by less than 4k_A, there is an eigenvalue 𝖾(q_t^𝗃) of h_{1,Λ₁^𝗃}(x_\*+t) with |𝖾(q_t^𝗃)−e_t| ≤ exp(−A^{1/2}). As in the proof of Lemma 6.4 we find a compact set 𝖳₁ ⊂ 𝖳₀, |𝖳₁| ≥ ½|𝖳₀|, on which q_t^𝗃 is continuous for all 𝗃, and we get 𝔩(q_t^𝗃) ≥ A^{1/2}/2 and

  𝗉(q_t^𝗃) ≤ C log A·[(s+K)(κ^{−1}+s₀^{−1})+η(1+N⁰/s₀)] ≤ (log A)^{−2};  (8.3)

here η = ϖ(g/4+2ρ_♭) is smaller than any power of 1/log A by (8.0), and K = K_{8N⁰}. *For real t ∈ (−ρ_♭,ρ_♭) there is at most one q ∈ 𝒰 over t with 𝗉(q) < 2c₀.* [For two such points let φ, φ′ be orthonormal eigenvectors of h_{1,Λ₁^𝗃}(x_\*+t) for the energies 𝖾(q), 𝖾(q′). By Lemma 6.2 (i) they are ≤ e^{−γ|n|/8} for |n| ≥ 8κ+8. So their restrictions to Λ¹_♭ satisfy the eigenvalue equation of h_{1,Λ¹_♭}(x_\*+t) up to errors ≤ 2e^{−γκ}, with energies in |e−e_♭| < g/4. By (b) all eigenvalues of this matrix other than E_♭(t) have a distance ≥ g/4 from these energies. So both restrictions differ from multiples of φ_t by at most Ce^{−γκ}/g, and |⟨φ,φ′⟩| ≥ ½, a contradiction.]

Now let t be good, |t| ≤ ρ_♭/2. By (3.3′) there is a 𝗃 such that Λ₁^𝗃 is admissible at t for particle 1 and Λ₂^𝗃 for particle 2. We take the frame with this 𝗃. By (c) the vector φ_t, extended by 0, satisfies ‖(h_{1,Λ₁^𝗃}(x_\*+t)−E_♭(t))φ_t‖ ≤ 2e^{−3γκ}. So there is a point q₁ ∈ 𝒮 over t with |𝖾(q₁)−E_♭(t)| ≤ 2e^{−3γκ}; it is in 𝒰, even |𝖾(q₁)−e_♭| ≤ r_\*/2. Let e = 𝖾(q₁). By (d) |(E−e)−F_♭(t)| ≤ 2exp(−κ^{0.9}). So by (3.5′) all intervals contained in ±[κ/2,2N⁰] have loss ≤ C₁₂s+2 at (x_\*+t,e) and at (y_\*+μt,E−e), and the end windows of the frame have edge losses ≤ 2C₁₂s+2K+2. [(3.5′) can be applied to intervals of length ≤ A: s, K ≤ κ^{1/2}, and by (3.4) ϖ(3exp(−κ^{0.9})) ≤ exp(−cκ^{0.9/A₀}) ≤ A^{−1}.] As in (8.3) we get 𝗉(q₁) ≤ (log A)^{−2}. On the other hand |𝖳₁| ≥ (log A)^{−C}g²ρ_♭, so Λ_p ≤ 3k_A² ≤ (log A)^{1/10} for the set 𝖳₁. The component of q₁ is confined by Lemma 6.2 (ii). So Lemma 5.1 (i) gives 𝔩(q₁) ≥ A^{1/2}/(20Λ_p) ≥ A^{1/2}/log A. As in the proof of Lemma 6.3 it follows that h_{2,Λ₂^𝗃}(y_\*+μt) has an eigenvalue b with |b−(E−e)| ≤ exp(−A^{1/2}/(4𝗅²log A)) ≤ exp(−A^{0.45}), 𝗅 = 𝗅_{4N⁰}. ∎

**8.4 Local eigenvalues at good points.** Let r₁ = e^{−s²}.

**Lemma 8.5.** Let A be large, let t₀ be good, |t₀| ≤ ρ_♭/2, and let Λ = [−N,N′] be an admissible box at t₀ for particle 1.
(i) For all complex t with |t−t₀| ≤ r₁ the matrix h_{1,Λ}(x_\*+t) has exactly one eigenvalue e_Λ(t) in the disc |e−E_♭(t₀)| < r₁^{1/2}. It is simple, holomorphic in t, real for real t, and for real t we have |e_Λ(t)−E_♭(t)| ≤ e^{−2γκ}, |e_Λ′(t)| ≤ C, and a real unit eigenvector φ satisfies |φ(n)| ≤ e^{−γ|n|/8} for |n| ≥ 2κ.
(ii) Let Λ̃ be an interval with [−N″,N″] ⊂ Λ∩Λ̃, N″ ≥ 2κ. Then for real t with |t−t₀| ≤ r₁ the matrix h_{1,Λ̃}(x_\*+t) has an eigenvalue in the distance ≤ 2e^{−γN″/8} from e_Λ(t). If Λ̃ is an admissible box at a good point t₀′, |t₀′| ≤ ρ_♭/2, |t₀′−t₀| ≤ r₁/2, then |e_Λ(t)−e_Λ̃(t)| ≤ 2e^{−γN″/8} for all real t with |t−t₀|,|t−t₀′| ≤ r₁.
The same is true for particle 2 with y_\*+μt, F_♭(t) in place of x_\*+t, E_♭(t); the local eigenvalues are denoted by f_Λ(t).

**Proof.** Let t be real, |t−t₀| ≤ r₁, let e be an eigenvalue of h_{1,Λ}(x_\*+t) with |e−E_♭(t₀)| ≤ 2r₁^{1/2}, and let φ be a real unit eigenvector. By (3.5′) all intervals contained in ±[κ/2,4N⁰] have loss ≤ C₁₂s+2 at (x_\*+t,e), and the end intervals [⌈κ/2⌉,N′], [−N,−⌈κ/2⌉] have edge losses ≤ 2C₁₂s+2. For n ∈ Λ, n ≥ 2κ, we use Lemma 3.5 (ii) for [⌈n/2⌉,N′] and get |φ(n)| ≤ 4e^{3C₁₂s+4K_{8N⁰+1}}e^{−γ(n/2−1)} ≤ e^{−γn/4}; similarly for n ≤ −2κ. So the restriction of φ to Λ¹_♭ satisfies the eigenvalue equation of h_{1,Λ¹_♭}(x_\*+t) up to an error ≤ 2e^{−3γκ}. By Proposition 8.4 (b) it follows that |e−E_♭(t)| ≤ 4e^{−3γκ}, and that this restriction differs from a multiple of φ_t by at most Ce^{−3γκ}/g. So there is at most one such e, because eigenvectors for different eigenvalues are orthogonal. On the other hand, φ_t, extended by 0, shows that there is an eigenvalue in the distance ≤ 2e^{−3γκ} from E_♭(t). So for t = t₀ the matrix has exactly one eigenvalue in |e−E_♭(t₀)| ≤ 2r₁^{1/2}, and it is in the disc of radius e^{−2γκ}. As ‖h_{1,Λ}(x_\*+t)−h_{1,Λ}(x_\*+t₀)‖ ≤ C_vr₁ for complex t, perturbation theory gives the first part of (i). By the Feynman–Hellmann formula |e_Λ′| ≤ C for real t. (ii) Extend the restriction of φ to Λ∩Λ̃ by 0; as a vector on Λ̃ it satisfies the eigenvalue equation up to an error ≤ (3/2)e^{−γN″/8}. The eigenvalue found in this way has distance ≤ 2e^{−γN″/8}+|e_Λ(t)−E_♭(t₀′)| < r₁^{1/2} from E_♭(t₀′); so in the second case it is e_Λ̃(t) by the uniqueness in (i). ∎

## 9. Two energies in one cell

**9.1 Parameters and good points.** In addition to 8.1 let

  r = exp(−(log(1/ρ_♭))^{2A₀}), K = ⌈r^{−10}⌉, 𝖪 = K⌈s³⌉, ϵ₁ = e^{−𝖪}.  (9.1)

(K without index is now this number; the numbers K_n of Section 3 always have an index.) As log(1/ρ_♭) = 2k_A², we have log K ≤ C(log A)^{4A₀δ₁} ≤ (log A)^{1/20}; so for large A

  (log A)^B ≤ ρ_♭^{−1} ≤ r^{−1/B}, K ≤ 𝖪 ≤ A^{0.1} for every fixed B, and ϖ(Cr) ≤ ρ_♭³.  (9.2)

[For the last inequality take n = exp(c(log(1/r))^{1/A₀}) = exp(c(log(1/ρ_♭))²) in (3.4).] A real t is called *very good* if all real t′ with |t′−t| ≤ r₁ = e^{−s²} are good.

**Lemma 9.1.** In the situation of Proposition 8.4 the set of all t ∈ [−ρ_♭/8,ρ_♭/8] that are not very good has measure ≤ exp(−(log A)^{A₀+15}).

**Proof.** Let κ/2 ≤ |k| ≤ 4N⁰, W = W_k^s, n = |W| ≤ Cs. By Proposition 8.4 (a), (b) and (3.5′) W has loss ≤ (log A)^{A₀+10}+2 at (x_\*,E_♭(0)). So there is an entry f(t) of M¹_W(x_\*+t,E_♭(t)) with log|f(0)| ≥ nL₁(E_♭(0))−(log A)^{A₀+10}−3. By (3.3) and (8.0) log|f(t)| ≤ a := nL₁(E_♭(0))+K_n+1 for |t| < 2ρ_♭. We use Lemma 8.3 (iii) with c₁ = 0, R = ρ_♭/8, h = (log A)^{A₀+11}. The set of real t ∈ [−R,R] with log|f(t)| < a−s/2 has measure ≤ exp(−cs/h) ≤ exp(−(log A)^{A₀+17}). For the other t the window W has loss ≤ s/2+2 at (x_\*+t,E_♭(t)), and by (3.5′) loss ≤ 2s at (x_\*+t′,E_♭(t′)) for |t′−t| ≤ r₁. For particle 2 the proof is the same. There are at most 2A windows. ∎

**9.2 Cells.** Suppose that E, E′ ∈ [−E_max,E_max] both satisfy the assumption of Proposition 6.1 (with the same A and the same order of the particles). For E we choose the data x_\*, y_\*, μ, e_♭, q₁,…,q₄ of Proposition 8.4, and for E′ in the same way x_\*′, y_\*′, μ′, e_♭′, q₁′,…,q₄′. We say that E and E′ are *in the same cell* if q_i = q_i′ for all i and

  |x_\*−x_\*′|, |y_\*−y_\*′|, |μ−μ′|, |e_♭−e_♭′|, |E−E′| ≤ ϵ₁.

**Proposition 9.2.** There is C, which depends only on v₁, v₂, ω, δ₁, such that for A ≥ C the following holds. If E and E′ are in the same cell, then |E−E′| ≤ exp(−A^{0.4}).

The proof fills the rest of this section and Section 10. *We suppose that ε := E′−E satisfies |ε| > exp(−A^{0.4}), and derive a contradiction for large A.* All objects of Section 8 without a prime belong to E.

**9.3 The comparison.** Let η₀ = x_\*′−x_\* and T(t) = (μ′(t−η₀)+y_\*′−y_\*)/μ. By Lemma 8.1

  T(t) = t+α+βt with real α, β, |α|+|β| ≤ 4ϵ₁e^{𝗓} ≤ ϵ₁^{0.9}/2.  (9.3)

The matrices h₁(x_\*′+t−η₀) and h₁(x_\*+t) are equal, and y_\*′+μ′(t−η₀) = y_\*+μT(t). So by the uniqueness in Proposition 8.4 (b) the functions E_♭′, F_♭′ that belong to E′ satisfy E_♭′(t−η₀) = E_♭(t), F_♭′(t−η₀) = F_♭(T(t)) for |t| ≤ ρ_♭. Hence, if t and T(t) are good for E, then t−η₀ is good for E′, and a box is admissible for E′ at t−η₀ if and only if it is admissible for E at t (particle 1), at T(t) (particle 2).

Let t₀ ∈ [−ρ_♭/8,ρ_♭/8] be very good, let Λ ⊃ [−N⁰,N⁰] be an admissible box at t₀ for particle 1, and let t be real, |t−t₀| ≤ r₁/4. Then t and T(t) are good. We apply Proposition 8.4 (e) to E′ at the point t−η₀, and to E at the point T(t). By the uniqueness in Lemma 8.5 (i) and by Lemma 8.5 (ii) (different admissible boxes give the same local eigenvalues up to 2e^{−γN⁰/8}) we get, with some box Λ₂ that is admissible for particle 2 at T(t),

  e_Λ(t)+f_{Λ₂}(T(t)) = E′+O(exp(−A^{0.44})), e_Λ(T(t))+f_{Λ₂}(T(t)) = E+O(exp(−A^{0.44})).

So

  e_Λ(T(t))−e_Λ(t) = −ε+O(exp(−A^{0.44})) for all real t with |t−t₀| ≤ r₁/4.  (9.4)

By Lemma 8.5 (i) and Cauchy's estimate |e_Λ″| ≤ Cr₁^{−2} for |t−t₀| ≤ r₁/2, and |e_Λ′(t)| ≤ C. So −ε+O(exp(−A^{0.44})) = e_Λ′(t)(T(t)−t)+O(r₁^{−2}|T(t)−t|²). As |T(t)−t| ≤ ϵ₁^{0.9} and r₁^{−2} = e^{2s²} ≤ ϵ₁^{−0.05}, it follows that |T(t)−t| ≥ c|ε| ≥ exp(−A^{0.41}), and after division by T(t)−t = α+βt

  |e_Λ′(t)+ε/(α+βt)| ≤ ϵ₁^{0.8} for all real t with |t−t₀| ≤ r₁/4.  (9.5)

**9.4 The function ê.** If β ≠ 0 let t_z = −α/β. If β = 0, then α ≠ 0, because |T(t)−t| ≥ c|ε|. We choose t₁ ∈ {−ρ_♭/16,ρ_♭/16} with |t₁−t_z| ≥ ρ_♭/16 (if β = 0, t₁ = ρ_♭/16), and put D₁ = D(t₁,ρ_♭/32), S(t) = −ε∫_{t₁}^t(α+βτ)^{−1}dτ for t ∈ D₁. This is a holomorphic function, because α+βt has no zero in D₁; it is real for real t, S′ ≠ 0, and |S′(t)| ≤ 3|S′(t′)| for t,t′ ∈ D₁. By Lemma 9.1 there is a very good t₂ with |t₂−t₁| ≤ ρ_♭/256. By (9.5) |S′(t₂)| ≤ C; so |S′| ≤ C on D₁. Let Λ ⊃ [−N⁰,N⁰] be an admissible box at t₂ and

  ê(t) = S(t)−S(t₂)+e_Λ(t₂), t ∈ D₁.

So ê is holomorphic in D₁, |ê′| ≤ C; *it is real and strictly monotone on D₁∩R*; and by (9.5)

  |ê(t)−e_Λ(t)| ≤ ϵ₁^{0.8} for real t, |t−t₂| ≤ r₁/4.  (9.6)

The point of the construction is that ê is holomorphic in the whole disc D₁, while the local eigenvalue e_Λ is known only near good points. Let D₂ = D(t₁,ρ_♭/64), L₀ = L₁(ê(t₁)). By (8.0)

  |L₁(ê(t),Im t)−L₀| ≤ s^{−4} for t ∈ D₁.  (9.7)

**Lemma 9.3.** For large A the following is true.
(i) |ê(t)−E_♭(t)| ≤ exp(−κ^{0.9}) for all t ∈ D₂.
(ii) For all N,N′ ∈ {𝖪−1,𝖪} and t ∈ D₂: log|P¹_{[−N,N′]}(x_*+t,ê(t))| ≤ (N+N′+1)L₁(ê(t),Im t)−c₁₂Ks.
(iii) For all real a, b ∈ D₂ with b−a ≥ r: |𝒩₁(ê(b))−𝒩₁(ê(a))| ≥ (b−a)/(200κ), where 𝒩₁ is the integrated density of states of particle 1.

**Proof.** Let 𝖳 = [t₂−r₁/4,t₂+r₁/4]. We use Lemma 8.2 for D₁ and 𝖳; here log(4e/p) ≤ log(C/r₁) ≤ 2s².

(i) u = log|ê−E_♭| is ≤ C in D₁, and by (9.6) and Lemma 8.5 (i) u ≤ −γκ on 𝖳. So u ≤ C−cκ/s² ≤ −κ^{0.9} in D₂, since s³ ≤ κ^{0.1}.

(ii) Let X = [−N,N′], u(t) = log|P¹_X(x_\*+t,ê(t))|. By (3.3) and (9.7) u ≤ a := |X|(L₀+s^{−4})+K_{|X|} in D₁. For t ∈ 𝖳 the matrix h_{1,X}(x_\*+t) has an eigenvalue in the distance ≤ 2e^{−γ(𝖪−1)/8} from e_Λ(t), by Lemma 8.5 (ii). So dist(ê(t),spec h_{1,X}(x_\*+t)) ≤ e^{−γ𝖪/9}, and by Lemma 3.4 (iv) u(t) ≤ |X|L₁(ê(t))−γ𝖪/9+C𝗅_𝖪 ≤ a−γ𝖪/10. By Lemma 8.2 u ≤ a−γ𝖪/(100s²) in D₂. As 𝖪/s² ≥ Ks, while |X|s^{−4} ≤ 3K and K_{|X|} ≤ K, (ii) follows from (9.7).

(iii) For real t ∈ D₂ the vector φ_t of Proposition 8.4 (c), extended by 0, is a unit vector with support in F = [−17κ,17κ] and ‖(h₁(x_*+t)−ê(t))φ_t‖ ≤ ϵ := 2exp(−κ^{0.9}), by (i). Let S be the interval between ê(a) and ê(b), enlarged by 4ϵ at both ends. By Lemma 3.7 (iii) b−a ≤ 2(34κ+1)ν(S). By Lemma 3.7 (ii) with M = A the two added pieces have ν-measure ≤ A^{−1/2} each; indeed 4ϵ ≤ exp(−6K_{2A+1}), because κ^{0.9} is larger than C(log A)^{A₀}. As A^{−1/2} is much smaller than r/κ, (iii) follows. ∎

**Lemma 9.4 (half boxes).** Let t₃ ∈ D₂ be real and good, ê₃ = ê(t₃), and let κ² ≤ n ≤ 4N⁰.
(i) All intervals contained in ±[κ/2,4N⁰] have loss ≤ C₁₂s+2 at (x_\*+t₃,ê₃).
(ii) [1,n] has left edge loss ≤ 8C₁₂s at (x_\*+t₃,ê₃).
(iii) If [⌈κ/2⌉,n] has right edge loss ≤ 2C₁₂s at (x_\*+t₃,ê₃), then log|P¹_{[1,n]}(x_\*+t₃,ê₃)| ≥ nL₁(ê₃)−15C₁₂s.
The mirror images are also true.

**Proof.** (i) follows from the definition of good points, Lemma 9.3 (i) and (3.5′) (as in Step 5 of the proof of Proposition 8.4). (ii) Let L = L₁(ê₃), n₁ = 32k_A, n₂ = ⌈κ^{1/2}⌉. By Proposition 8.4 (a), (b), Lemma 9.3 (i) and (3.5′) all intervals contained in [16k_A,½κ²] have loss ≤ k_A^{1/2}+2 at (x_\*+t₃,ê₃). Let ψ(j) = P¹_{[1,j−1]}(x_\*+t₃,ê₃) for j ≥ 1, ψ(0) = 0; so ψ(1) = 1 and (h₁(x_\*+t₃)−ê₃)ψ = 0 at all sites j ≥ 1. Let φ = φ_{t₃} be the vector of Proposition 8.4 (c), 𝗐(j) = ψ(j+1)φ(j)−ψ(j)φ(j+1). Then 𝗐(0) = φ(0), 𝗐(j)−𝗐(j−1) = (ê₃−E_♭(t₃))ψ(j)φ(j), and |ψ(j)| ≤ e^{Cκ^{1/2}} for j ≤ n₂+1. By Lemma 9.3 (i) |𝗐(n₁)| ≥ ½|φ(0)|. Let Ψ_j = (ψ(j+1),ψ(j))^⊤, Φ_j = (φ(j+1),φ(j))^⊤, Z = [n₁+1,n₂], and M_Z = M¹_Z(x_\*+t₃,ê₃) = σ⟨w,·⟩u+σ^{−1}⟨w^⊥,·⟩u^⊥ with unit vectors, w ⊥ w^⊥, u ⊥ u^⊥. Then σ ≥ exp((n₂−n₁)L−k_A^{1/2}−2), Ψ_{n₂} = M_ZΨ_{n₁}, and |Φ_{n₂}−M_ZΦ_{n₁}| ≤ e^{Cκ^{1/2}}exp(−κ^{0.9}) ≤ 1. So σ|⟨w,Φ_{n₁}⟩| ≤ 3. Hence

  ½|φ(0)| ≤ |𝗐(n₁)| ≤ 2|⟨w,Ψ_{n₁}⟩|+3σ^{−1}|Ψ_{n₁}| ≤ 2|⟨w,Ψ_{n₁}⟩|+e^{Ck_A−cκ^{1/2}}.

So |⟨w,Ψ_{n₁}⟩| ≥ |φ(0)|/8, and |Ψ_{n₂}| ≥ σ|φ(0)|/8−σ^{−1}|Ψ_{n₁}| ≥ σ|φ(0)|/16 ≥ exp(n₂L−Ck_A). Ψ_{n₂} is the first column of M_{[1,n₂]}. So [1,n₂] has left edge loss ≤ Ck_A. Lemma 3.8 (iv) for [1,n₂] and [n₁,⌊½κ²⌋] shows that [1,⌊½κ²⌋] has left edge loss ≤ Ck_A, and Lemma 3.8 (iv) for this interval and [⌈κ/2⌉,n] gives (ii), and also (iii). ∎

## 10. End of the proof of Proposition 9.2: a count of eigenvalues

We keep the assumptions and the notation of Section 9. For an interval X let P_X = P¹_X, and for t ∈ D₂

  𝖯_X(t) = P_X(x_*+t,ê(t)), 𝖯_∅ = 1.

This is a holomorphic function in D₂, real for real t. The idea is the following. Let c₁ ∈ D₂ be real. While t runs through a real interval around c₁, the energy ê(t) crosses many eigenvalues of the half boxes [−K,−1] and [1,K]. The density of states forces the total number of eigenvalues below ê(t) to change by much. But because ê is holomorphic and P_{[−𝖪,𝖪]}(x_*+t,ê(t)) is extremely small, compared with its usual size exp((2𝖪+1)L₁), on a whole complex disc, the crossings on the left and on the right cancel up to few exceptions.

**10.1 The error terms and the centre c₁.** Let C₁₅ be so large that |ê(t)−ê(t′)|+|t−t′| ≤ C₁₅r for all t,t′ in a disc of radius 20r in D₂, and let

  𝖻 = C₁₆(𝖪ϖ(C₁₅r)+s), 𝗆 = ⌈C₁₇𝖻⌉, q = K−𝗆,

with constants C₁₆ and then C₁₇ that will be chosen below. By (9.2)

  s ≤ 𝖻 ≤ 𝗆 ≤ Kρ_♭².  (10.1)

*Choice of c₁.* For i,j ∈ {0,1} consider the eight functions 𝖯_X on D₂ with X = [q+2+i,K−j] or X = [−K+j,−q−2−i]. Call such a function *relevant* if there is a real t₀ with |t₀−t₁| ≤ R := ρ_♭/1024 and log|𝖯_X(t₀)| ≥ |X|L₀−𝗆. By (3.3) and (9.7) log|𝖯_X| ≤ |X|L₀+𝗆 in D₂ = D(t₁,16R). So by Lemma 8.3 (i) a relevant function has at most C𝗆 zeros in D(t₁,8R). There are more than cρ_♭/r real points c with |c−t₁| ≤ R/2 such that the discs D(c,2r) are pairwise disjoint and contained in D(t₁,8R). So one of them, c₁, has the property that

  the relevant functions together have at most C𝗆r/ρ_♭ zeros in D(c₁,2r).  (10.2)

By Lemma 9.1 there is a good t₃ ∈ R with |t₃−c₁| ≤ r, because log(1/r) ≤ (log A)^{1/20}, so r is much larger than exp(−(log A)^{A₀+15}).

*Choice of the end points.* We use Lemma 9.4 at t₃; let L₃ = L₁(ê(t₃)). All intervals contained in ±[κ/2,4N⁰] have loss ≤ C₁₂s+2 at (x_*+t₃,ê(t₃)). One of the four entries of M_{[q+2,K]} has at least half the norm of this matrix; by (3.2) there are i,j ∈ {0,1} such that with q_r = q+i, K_r = K−j

  log|𝖯_{[q_r+2,K_r]}(t₃)| ≥ |[q_r+2,K_r]|L₃−2C₁₂s.

So this function is relevant. Moreover [q_r+2,K_r] has right edge loss ≤ 2C₁₂s, and [1,K_r−1] has left edge loss ≤ 8C₁₂s by Lemma 9.4 (ii). The overlap of these two intervals is long, because 𝗆 ≥ C₁₇C₁₆s. By Lemma 3.8 (iv) log|𝖯_{[1,K_r]}(t₃)| ≥ K_rL₃−60C₁₂s. By (3.3′) there is 𝖪_r ∈ {𝖪−1,𝖪} such that [⌈κ/2⌉,𝖪_r] has right edge loss ≤ 2C₁₂s, so log|𝖯_{[1,𝖪_r]}(t₃)| ≥ 𝖪_rL₃−15C₁₂s by Lemma 9.4 (iii). In the same way we choose q_l, K_l, 𝖪_l on the left. Let 𝒳 be the set of the six intervals

  [1,K_r], [−K_l,−1], [q_r+2,K_r], [−K_l,−q_l−2], [1,𝖪_r], [−𝖪_l,−1].

*The circle.* Let L₄ = L₁(ê(c₁)). For |t−c₁| ≤ 16r we have |L₁(ê(t),Im t)−L₄| ≤ ϖ(C₁₅r). So, if C₁₆ is large, by (3.3)

  log|𝖯_X(t)| ≤ |X|L₄+𝖻 for all intervals X ⊂ [−𝖪,𝖪] and |t−c₁| ≤ 16r,  (10.3)

and log|𝖯_X(t₃)| ≥ |X|L₄−𝖻 for X ∈ 𝒳. By Lemma 8.3 (with R = r) there are an absolute constant C₁₈ and r′ ∈ [r,3r/2] such that for all X ∈ 𝒳

  log|𝖯_X(t)| ≥ |X|L₄−C₁₈𝖻 for |t−c₁| = r′, and 𝖯_X has at most C₁₈𝖻 zeros in D(c₁,8r).  (10.4)

Let D = D(c₁,r′).

**10.2 The sum of the two m-functions.** Let

  m_L = 𝖯_{[−K_l,−2]}/𝖯_{[−K_l,−1]}, m_R = 𝖯_{[2,K_r]}/𝖯_{[1,K_r]}.

**Lemma 10.1.** On ∂D we have m_L(t)+m_R(t) = ê(t)−v₁(x_*+t)+δ(t) with |δ(t)| ≤ exp(−2KL₄+C₁₉𝖻), where C₁₉ depends only on C₁₈.

**Proof.** We use two identities for determinants at a fixed point (z,e). First, by expansion at the site 0, for N,N′ ≥ 1

  P_{[−N,N′]} = (e−v₁(z))P_{[−N,−1]}P_{[1,N′]}−P_{[−N,−2]}P_{[1,N′]}−P_{[−N,−1]}P_{[2,N′]}.  (10.5)

Secondly, for 1 ≤ n < N

  P_{[−N,−2]}P_{[−n,−1]}−P_{[−N,−1]}P_{[−n,−2]} = P_{[−N,−n−2]},  (10.6)

with P_{[−N,−N−1]} = 1. [For j ≥ −n−2 let u_j = P_{[−N,j]}, w_j = P_{[−n,j]} for j ≥ −n−1, w_{−n−1} = 1, w_{−n−2} = 0. Both solve a_{j+1} = (e−v₁(z+(j+1)ω))a_j−a_{j−1} for j+1 ≥ −n. So u_{j−1}w_j−u_jw_{j−1} does not depend on j ≥ −n−1. For j = −1 it is the left side of (10.6), for j = −n−1 it is u_{−n−2}w_{−n−1} = P_{[−N,−n−2]}.] The mirror images are also true.

Let m_L^* and m_R^* be defined with 𝖪_l, 𝖪_r in place of K_l, K_r. By (10.5), Lemma 9.3 (ii), (10.3) and (10.4) for t ∈ ∂D

  |ê−v₁(x_\*+t)−m_L^\*−m_R^\*| = |𝖯_{[−𝖪_l,𝖪_r]}|/|𝖯_{[−𝖪_l,−1]}𝖯_{[1,𝖪_r]}| ≤ exp(−c₁₂Ks+C+(1+2C₁₈)𝖻) ≤ exp(−2KL₄),

because 𝖻 ≤ K and s is large; here we used (𝖪_l+𝖪_r+1)|L₁(ê(t),Im t)−L₄| ≤ 𝖻. By (10.6) with N = 𝖪_l, n = K_l

  |m_L^*−m_L| = |𝖯_{[−𝖪_l,−K_l−2]}|/|𝖯_{[−𝖪_l,−1]}𝖯_{[−K_l,−1]}| ≤ exp((𝖪_l−K_l−1)L₄−𝖪_lL₄−K_lL₄+(1+2C₁₈)𝖻) ≤ exp(−2KL₄+C+(1+2C₁₈)𝖻),

and the same is true for m_R^*−m_R. ∎

**10.3 An algebraic lemma.** Let 𝔻 be the open unit disc in the τ-plane. For an integer P ≥ 1 let V_P be the space of real polynomials g(τ) of degree < P, with the norm ‖g‖ = (Σ|coefficients|²)^{1/2}. (In Lemma 10.2, in its proof and where it is applied in 10.5, X is a holomorphic function, and not an interval as in the rest of this section.)

**Lemma 10.2.** Let Q, N, B, X, Y be holomorphic in |τ| < 3, real on the real axis, NB−QY = X, and let Q and N have no common zeros. Let a_Q, a_B, a_X be real numbers and h ≥ 1, such that for |τ| ≤ 2

  log|Q| ≤ a_Q+h, log|B| ≤ a_B+h, log|X| ≤ a_X+h,

and log|Q| ≥ a_Q−h, log|X| ≥ a_X−h for |τ| = 1. Let p and p₁ be the numbers of zeros of Q and X in 𝔻 (with multiplicity), and let max(p,1) ≤ P ≤ h, p₁ ≤ h. Then the symmetric bilinear form

  𝖡(g,g̃) = (1/2πi)∮_{|τ|=1}gg̃(N/Q)dτ

on V_P is real and has rank p, and at least p−p₁ of its eigenvalues (with respect to ‖·‖, with multiplicity) have modulus ≥ exp(−(a_Q+a_B−a_X)−C₂₀h), with an absolute constant C₂₀.

**Proof.** Let 𝒪 be the ring of functions that are holomorphic in a neighbourhood of the closed disc and real on the real axis. 𝖡(g,g̃) is a sum of residues; it is real by symmetry, and it depends only on the classes of g and g̃ in 𝒪/(Q). As Q has p zeros in 𝔻 and none on the circle, dim 𝒪/(Q) = p, and V_P → 𝒪/(Q) is surjective, because P ≥ p (division with remainder). The form on 𝒪/(Q) is non-degenerate, because N is a unit in this ring. So the rank is p.

We may assume p₁ < p. Let q_Q and x_X be the monic polynomials with the zeros of Q and X in 𝔻, Q = q_QU, X = x_XY_X. For |τ| = 2 we have |q_Q| ≥ 1, so by the maximum principle |U| ≤ e^{a_Q+h} for |τ| ≤ 2. Hence

  |q_Q| ≥ e^{−2h} on |τ| = 1.  (10.7)

(a) Let g ∈ V_P have degree < p−p₁, g ≠ 0, and u = gx_X. This is a real polynomial of degree < p. *‖u‖ ≥ 2^{−p}‖g‖.* [Let 𝖬(f) = exp(∫log|f(e^{2πiθ})|dθ) be the Mahler measure. It is multiplicative, 𝖬(x_X) = 1, because all zeros of x_X are in 𝔻, 𝖬(u) ≤ ‖u‖ by Jensen's inequality, and the coefficients of g are bounded by binomial coefficients times 𝖬(g), so ‖g‖ ≤ 2^p𝖬(g).]

(b) Let q_Q = Σ_{m=0}^pq_mτ^m, q_p = 1, q_m = 0 for m > p. The matrix 𝖧 = (𝗁_{i+j})\_{0≤i,j<p}, 𝗁_k = (1/2πi)∮τ^k/q_Q dτ, has the inverse (q_{i+j+1})\_{0≤i,j<p}. [Σ_jq_{j+k+1}τ^j = τ^{−k−1}(q_Q(τ)−Σ_{m≤k}q_mτ^m). So Σ_j𝗁_{i+j}q_{j+k+1} = (1/2πi)∮τ^{i−k−1}dτ−Σ_{m≤k}q_m(1/2πi)∮τ^{i+m−k−1}/q_Q dτ. The first integral gives 1 for i = k and 0 otherwise. In the second all poles are in 𝔻, and the integrand is O(|τ|^{−2}) for |τ| → ∞, since i+m−k−1 ≤ p−2; so it is 0.] As |q_m| ≤ 2^p, we have ‖𝖧^{−1}‖ ≤ p2^p. So there is g₂ ∈ V_p with (1/2πi)∮ug₂/q_Q dτ = ‖u‖² and ‖g₂‖ ≤ p2^p‖u‖.

(c) Let G = g₂BU/Y_X ∈ 𝒪, and let g̃ be the remainder of G after division by q_Q; so g̃ ∈ V_p ⊂ V_P, G−g̃ ∈ (Q). Modulo functions that are holomorphic in the closed disc, GN/Q = g₂(U/Y_X)(BN/Q) ≡ g₂(U/Y_X)(X/Q) = g₂x_X/q_Q. So 𝖡(g,g̃) = (1/2πi)∮gg₂x_X/q_Q dτ = ‖u‖². The remainder is

  g̃(τ) = (1/2πi)∮_{|ζ|=1}(G/q_Q)(ζ)·Σ_{i,j}q_{i+j+1}ζ^iτ^j dζ,

so ‖g̃‖ ≤ p2^p·max_{|ζ|=1}|G/q_Q|. On |ζ| = 1 we have |G/q_Q| = |g₂BQx_X|/(|X||q_Q|²) ≤ p^{1/2}‖g₂‖2^{p₁}exp(a_B+a_Q−a_X+7h). Together ‖g̃‖ ≤ ‖u‖exp(a_Q+a_B−a_X+Ch), and

  𝖡(g,g̃) = ‖u‖² ≥ ‖g‖‖g̃‖exp(−(a_Q+a_B−a_X)−C₂₀h).

So ‖𝖡g‖ ≥ exp(−(a_Q+a_B−a_X)−C₂₀h)‖g‖ for all g in a subspace of dimension p−p₁. By the min-max principle for 𝖡² this proves the last statement. ∎

**10.4 The signature.** For real t ∈ D₂ let n_L(t) be the number of eigenvalues of h_{1,[−K_l,−1]}(x_*+t) that are smaller than ê(t), and n_R(t) the same for [1,K_r]. Let τ = (t−c₁)/r′, so t ∈ D corresponds to τ ∈ 𝔻. For P ≥ 1 let 𝖡_L and 𝖡_R be the forms (1/2πi)∮gg̃m_L dτ and (1/2πi)∮gg̃m_R dτ on V_P. Let p_L, p_R be the numbers of zeros of 𝖯_{[−K_l,−1]} and 𝖯_{[1,K_r]} in D.

**Lemma 10.3.** If P ≥ p_L, then the signature of 𝖡_L (number of positive minus number of negative eigenvalues) is n_L(c₁+r′)−n_L(c₁−r′). The same is true for R.

**Proof.** Let X = [−K_l,−1] and let ψ_i be real unit eigenvectors of h_{1,X}(x_\*+t), t real, for the eigenvalues e₁(t) < e₂(t) < …. They are real analytic functions of t, 𝖯_X = ∏_i(ê−e_i), and by Cramer's rule m_L(t) = ⟨δ_{−1},(ê(t)−h_{1,X}(x_\*+t))^{−1}δ_{−1}⟩ = Σ_i|ψ_i(−1)|²/(ê(t)−e_i(t)). Let τ_ν be a real zero of 𝖯_X (as a function of τ) with multiplicity m. As the e_i are pairwise different, exactly one factor vanishes: ê−e_i = a(τ−τ_ν)^m(1+O(τ−τ_ν)), a ≠ 0 real. ψ_i(−1) ≠ 0, because an eigenvector that vanishes at an end of the interval is 0. So m_L = 𝖼(τ)(τ−τ_ν)^{−m} near τ_ν with a real analytic function 𝖼, 𝖼(τ_ν) = |ψ_i(−1)|²/a. The form 𝖡_L on V_P is the pull-back under the surjective map V_P → R[τ]/(q) of a form on R[τ]/(q), where q is the monic polynomial with the zeros of 𝖯_X in D. This algebra is the orthogonal sum of the local algebras at the real zeros and at the pairs of conjugate non-real zeros. At a real zero the form is g ↦ Res(g²𝖼(τ)(τ−τ_ν)^{−m}). After multiplication of g by the unit |𝖼|^{1/2} this is sgn(a)·Σ_{i+k=m−1}g_ig_k in the coefficients of g at τ_ν, a form with signature sgn(a) if m is odd and 0 if m is even. This is also the change of n_L at τ_ν. At a pair of non-real zeros τ_ν, conj(τ_ν) the form is g ↦ 2Re Res_{τ_ν}(g²m_L) on a complex vector space; multiplication by i changes its sign; so its signature is 0. n_L is constant between the real zeros, and there are no zeros on ∂D by (10.4). ∎

**10.5 The contradiction.** Let P = max(p_L,p_R,1). By (10.4) P ≤ C₁₈𝖻 (we may assume 𝖻 ≥ 1). We apply Lemma 10.2 on the left with

  Q = 𝖯_{[−K_l,−1]}, N = 𝖯_{[−K_l,−2]}, B = 𝖯_{[−q_l,−1]}, Y = 𝖯_{[−q_l,−2]}, X = 𝖯_{[−K_l,−q_l−2]},

a_Q = K_lL₄, a_B = q_lL₄, a_X = (K_l−q_l−1)L₄, h = C₁₈𝖻 (we assume C₁₈ ≥ 1). The identity NB−QY = X is (10.6), the estimates are (10.3) and (10.4), and by (3.2) Q and N have no common zeros. a_Q+a_B−a_X = (2q_l+1)L₄ ≤ 2qL₄+C. On the right we use the mirror image. Let p₁^L, p₁^R be the numbers of zeros of 𝖯_{[−K_l,−q_l−2]} and 𝖯_{[q_r+2,K_r]} in D. We get:

  𝖡_L has rank p_L, and at least p_L−p₁^L of its eigenvalues have modulus ≥ σ := exp(−2qL₄−C₂₁𝖻); the same is true for R.  (10.8)

By Lemma 10.1 𝖡_L+𝖡_R = 𝖤 with 𝖤(g,g̃) = (1/2πi)∮gg̃δ dτ, because ê(t)−v₁(x_*+t) is holomorphic. As |g| ≤ P^{1/2}‖g‖ on the unit circle, ‖𝖤‖ ≤ P exp(−2KL₄+C₁₉𝖻). The constants C₁₉ and C₂₁ do not depend on C₁₇. As K−q = 𝗆 ≥ C₁₇𝖻 and L₄ ≥ γ, we can choose C₁₇ so large that ‖𝖤‖ < σ.

Let i_±(·) be the numbers of positive and negative eigenvalues. On the span of the eigenvectors of 𝖡_L with eigenvalues ≥ σ the form 𝖡_R = 𝖤−𝖡_L is negative definite. By (10.8) this span has dimension ≥ i₊(𝖡_L)−p₁^L. So i₋(𝖡_R) ≥ i₊(𝖡_L)−p₁^L. In the same way i₊(𝖡_R) ≥ i₋(𝖡_L)−p₁^L, i₋(𝖡_L) ≥ i₊(𝖡_R)−p₁^R, i₊(𝖡_L) ≥ i₋(𝖡_R)−p₁^R. So the sum of the two signatures, (i₊(𝖡_L)−i₋(𝖡_R))+(i₊(𝖡_R)−i₋(𝖡_L)), has modulus ≤ p₁^L+p₁^R. Let n = n_L+n_R. By Lemma 10.3 and (10.2)

  |n(c₁+r′)−n(c₁−r′)| ≤ p₁^L+p₁^R ≤ C𝗆r/ρ_♭ ≤ CKrρ_♭.  (10.9)

On the other hand, by Lemma 3.7 (i) n(t) = (K_l+K_r)𝒩₁(ê(t))+O(K^{0.6}) for t = c₁±r′, and by Lemma 9.3 (iii)

  |n(c₁+r′)−n(c₁−r′)| ≥ (2K−2)·2r/(200κ)−CK^{0.6} ≥ Kr/(200κ),  (10.10)

because K^{0.4} ≥ r^{−4} is much larger than κ/r. As κρ_♭ is smaller than any fixed positive number for large A, (10.9) and (10.10) contradict each other. This proves Proposition 9.2. ∎

## 11. The exceptional set, and the proof of the theorem

Let ω ∈ 𝖦. For A ≥ 1 let 𝔼_A be the set of all E ∈ [−E_max,E_max] that have an A-relation, with any slope μ ∈ [−1,1], for (v₁,v₂) or for (v₂,v₁). Put

  𝔼(ω) = ∩_{A₁≥1} closure of ∪_{A≥A₁}𝔼_A.

This is a closed subset of [−E_max,E_max]. The constants in the definition of 𝔼_A (C₇, R₀) are fixed as functions of v₁, v₂, ω (see 4.1); so 𝔼(ω) depends only on v₁, v₂ and ω. By Proposition 11.4 below it does not even depend on the choice of these constants (within the limits given in 3.1, 3.2 and 4.1). For a bounded set 𝔛 ⊂ R let N(𝔛,ϱ) be the smallest number of closed intervals of length 2ϱ that cover 𝔛.

**Lemma 11.1.** There is C such that ∪_{A′≥A²}𝔼_{A′} ⊂ 𝔼_A for all A ≥ C. So 𝔼(ω) is contained in the closure of 𝔼_A for every A ≥ C. The sets 𝔼_A are closed; hence 𝔼(ω) = ∩_{A≥C}𝔼_A, that is, E ∈ 𝔼(ω) if and only if for every A ≥ C the energy E has an A-relation for (v₁,v₂) or for (v₂,v₁).

**Proof.** Let E be fixed and let 𝖠 be the set of all A ≥ C with E ∈ 𝔼_A. By (6.4) a ∈ 𝖠 implies [(log a)^5,a^{0.7}]∩[C,∞) ⊂ 𝖠. Let A ≥ C and suppose that A ∉ 𝖠, but a₀ ∈ 𝖠 for some a₀ ≥ A². For a ∈ 𝖠, a ≥ A², we have A ≤ a^{0.7}, hence (log a)^5 > A, that is a > exp(A^{1/5}). So the interval [(log a)^5,a^{0.7}] ⊂ 𝖠 has the upper end > exp(0.7A^{1/5}) ≥ A²; its points in [A²,∞) are > exp(A^{1/5}), so (log a)^5 > exp(A^{1/5}) ≥ A². Thus a₁ = (log a₀)^5 ∈ 𝖠, a₁ ≥ A² and a₁ ≤ a₀/2. We repeat this and get an infinite sequence in 𝖠∩[A²,∞) with a_{n+1} ≤ a_n/2, which is impossible.

*𝔼_A is closed.* Let E_j ∈ 𝔼_A, E_j → E. After passing to a subsequence all E_j have an A-relation for the same order of the particles, |𝖳_A(x_j,y_j,μ_j,E_j)| ≥ e^{−A^{1/4}} with x_j,y_j ∈ [0,1], and x_j → x, y_j → y, μ_j → μ. Let 𝖳* be the set of all limits of subsequences of points t_j ∈ 𝖳_A(x_j,y_j,μ_j,E_j). As {(x,y,E) : (x,y) ∈ Rel_A(E)} is closed, 𝖳* ⊂ 𝖳_A(x,y,μ,E). And 𝖳* is the intersection over m ≥ 1 of the closures of ∪_{j≥m}𝖳_A(x_j,y_j,μ_j,E_j), so |𝖳*| ≥ e^{−A^{1/4}}. Hence E ∈ 𝔼_A. ∎

**Proposition 11.2.** For every δ′ ∈ (0,1) there is ϱ₀ > 0 (depending on ω, v₁, v₂, δ′) such that

  log N(𝔼(ω),ϱ) ≤ exp((loglog(1/ϱ))^{δ′}) for 0 < ϱ ≤ ϱ₀.

In particular N(𝔼(ω),ϱ) ≤ ϱ^{−η} for every η > 0 and small ϱ: the box dimension (and so the Hausdorff dimension) of 𝔼(ω) is 0.

**Proof.** Let δ₁ = δ′/(100A₀) in 8.1, and let A be given by exp(−A^{0.4}) = ϱ. For every E ∈ 𝔼_A we choose an order of the particles, numbers x₀, y₀, μ with |𝖳_A(x₀,y₀,μ,E)| ≥ e^{−A^{1/4}}, and data x_\*, y_\*, μ, e_♭, q₁,…,q₄ as in Proposition 8.4. Divide [0,1)², [−1,1], [−R₀,R₀], [−E_max,E_max] into intervals of length ≤ ϵ₁ and take also into account the order and the numbers q_i. This gives a partition of 𝔼_A into at most Cκ⁴ϵ₁^{−5} ≤ e^{6𝖪} subsets, and two points of the same subset are in the same cell in the sense of 9.2. By Proposition 9.2 (applied to (v₁,v₂) or to (v₂,v₁)) every subset has diameter ≤ ϱ, if ϱ is small; here it is used that "A large" in Propositions 8.4 and 9.2 means A ≥ C with C depending only on v₁, v₂, ω, δ₁ (see 4.1 and 8.1). So N(𝔼_A,ϱ) ≤ e^{6𝖪}, and by Lemma 11.1 N(𝔼(ω),ϱ) ≤ e^{6𝖪}. By (9.1) log(6𝖪) ≤ C(log A)^{4A₀δ₁} = C(log A)^{δ′/25}, and log A = 2.5·loglog(1/ϱ). ∎

**Proposition 11.3.** Let ω ∈ 𝖦 and let 𝓔 ⊂ [−E_max,E_max] be a compact set with 𝓔∩𝔼(ω) = ∅. Then (LD) holds for (ω,𝓔) with γ = c₆, σ₀ = 1/5 and some M_*.

**Proof.** By compactness and the definition of 𝔼(ω) there is A_* such that 𝓔∩𝔼_A = ∅ for all A ≥ A_*. Use (4.2). ∎

The next two propositions are not used in the proof of Theorem H. They describe the set 𝔼(ω).

**Proposition 11.4 (𝔼(ω) without constants).** Let ω ∈ 𝖦 and let 𝓔 ⊂ [−E_max,E_max] be compact. Then (LD) holds for (ω,𝓔) with some constants γ_* > 0, σ₀ ∈ (0,1), M_* ≥ 1 if and only if 𝓔∩𝔼(ω) = ∅.

So 𝔼(ω) is the set of all E ∈ [−E_max,E_max] for which (LD) does not hold for (ω,{E}) with any constants; it does not depend on the constants in the definition of 𝔼_A. And the sets 𝓔(ω) to which Theorem R can be applied are exactly the compact subsets of [−E_max,E_max] that do not meet 𝔼(ω). So for ω ∈ 𝖦 every statement that Theorem R gives for the pair (v₁,v₂) is contained in part (b) of Theorem H, apart from the size of ε₀ and of the exponents of decay: there is an integer m(ω) with dist(𝓔(ω),𝔼(ω)) ≥ 1/m(ω), and (b) can be used with δ = 1/m(ω). To get more from Theorem R under the hypotheses of Theorem H one has to know more about 𝔼(ω), as in [GP2] for acceleration one.

**Proof.** If 𝓔∩𝔼(ω) = ∅, use Proposition 11.3. Now suppose that (LD) holds for (ω,𝓔) with (γ_\*,σ₀,M_\*), and that there is E ∈ 𝓔∩𝔼(ω). By Lemma 11.1 E ∈ 𝔼_A for all A ≥ C. So for one of the two orders of the particles E has an A-relation for arbitrarily large A. We consider the order (v₁,v₂); the other case is similar. Let A be such a number, A′ = A^{0.7}, M = ⌊A′⌋. By (6.4) there are x₀′, y₀′ and |μ| ≤ 1 such that 𝖳′ = 𝖳_{A′}(x₀′,y₀′,μ,E) has measure ≥ ℓ(A)(log A)^{−2A₀−14}. For t ∈ 𝖳′ there are e and unit vectors φ₁, φ₂ with supports in [−C₇A′,C₇A′] such that ‖(h₁(x₀′+t)−e)φ₁‖ ≤ e^{−A′}, ‖(h₂(y₀′+μt)−(E−e))φ₂‖ ≤ e^{−A′}. So ψ = φ₁⊗φ₂ is a unit vector with supp ψ ⊂ Q_{C₇A′}(0) and ‖(H_t−E)ψ‖ ≤ 2e^{−A′}, where H_t = H_{ω,(x₀′+t,y₀′+μt),0,0}. For every n ∈ Q_{C₇A′}(0) we use (LD) with this M and E, θ = (x₀′+n₁ω,y₀′+n₂ω) and the direction (1,μ); the operator with the phase θ+t(1,μ) is a translate of H_t. So for all t ∈ [0,1] outside a set of measure ≤ (2C₇A′+1)²e^{−M^{σ₀}} there are real functions g_n, n ∈ Q_{C₇A′}(0), with ‖(H_t−E)g_n−δ_n‖ ≤ e^{−γ_\*M} and ‖g_n‖ ≤ ¼e^{M^{0.95}}. For large A this measure is smaller than |𝖳′|, because ℓ(A) = exp(−C₉(loglog A)^{A₀}). So there is such a t in 𝖳′, and for all n ∈ Q_{C₇A′}(0)

  |ψ(n)| = |⟨(H_t−E)ψ,g_n⟩−⟨ψ,(H_t−E)g_n−δ_n⟩| ≤ ½e^{−A′+M^{0.95}}+e^{−γ_*M}.

Hence 1 = ‖ψ‖² ≤ (2C₇A′+1)²(½e^{−A′+M^{0.95}}+e^{−γ_*M})², which is false for large A. ∎

**Proposition 11.5 (symmetric pairs).** Let v₂(x) = E₀−v₁(σx+b) for all x ∈ R, with σ ∈ {1,−1} and b, E₀ ∈ R, and let ω ∈ 𝖦. Then E₀ ∈ 𝔼(ω).

Examples with E₀ = 0 are v₁ = v₂ = 2λcos2πx, λ > 1 (σ = 1, b = ½), and v₂(x) = −v₁(±x+b).

**Proof.** We have |E₀| ≤ sup|v₁|+sup|v₂| < E_max. For t ∈ R let H_t = H_{ω,(t,−σb+σt),0,0}, and let Ψ(n) = (−1)^{n₁} if n₂ = σn₁, Ψ(n) = 0 otherwise. Then H_tΨ = E₀Ψ for all t. [If n₂ = σn₁, the potential at n is v₁(t+n₁ω)+v₂(σ(t+n₁ω)−σb) = E₀, and the four neighbours of n are not in the support of Ψ. If n is not in the support but has a neighbour in it, then it has exactly two neighbours in it, and there Ψ has opposite signs.] Suppose that (LD) holds for (ω,{E₀}) with the constants (γ_\*,σ₀,M_\*). We use it for M ≥ M_\*, θ = (0,−σb) and the direction (1,σ). So there are t ∈ [0,1] and a function g with supp g ⊂ Q_M(0) and ‖(H_t−E₀)g−δ₀‖ ≤ e^{−γ_\*M}. As g has finite support,

  0 = ⟨g,(H_t−E₀)Ψ⟩ = ⟨(H_t−E₀)g,Ψ⟩ = 1+⟨(H_t−E₀)g−δ₀,Ψ⟩.

The function (H_t−E₀)g−δ₀ has its support in Q_{M+1}(0), where Ψ has 2M+3 values ±1. So the last term has modulus ≤ (2M+3)^{1/2}e^{−γ_*M}, which is smaller than 1 for large M. This is a contradiction. So (LD) does not hold for (ω,{E₀}), and E₀ ∈ 𝔼(ω) by Proposition 11.3. ∎

**Proof of Theorem H.** Let 𝖦₀ be the set of all ω ∈ DC_♯ with L_i > 0 on Σ_i(ω), i = 1, 2. By Lemma 7.1 a.e. ω ∈ 𝖦₀ is in 𝖦. Part (a) is Proposition 11.2. For (b) let first δ = 1/m with an integer m ≥ 1, let Ω₀ = 𝖦 ⊂ DC_\* and 𝓔(ω) = {E : |E| ≤ E_max, dist(E,𝔼(ω)) ≥ δ/2}. By Proposition 11.3 the hypothesis of Theorem R holds with constants γ(ω), σ₀ = 1/5, M_\*(ω). Let ε₀(ω,δ) be the minimum of ½ and of the number ε₀(ω) of Theorem R. If sup|U|+‖W‖\_{h₀} ≤ ε₀(ω,δ), then ‖H_{ω,θ,U,W}‖ ≤ E_max−½. K′ = {E : |E| ≤ E_max−½, dist(E,𝔼(ω)) ≥ δ} is a compact subset of the interior of 𝓔(ω). [If E ∈ K′, then all E′ with |E′−E| < δ/2, |E′| < E_max are in 𝓔(ω).] For |E| > E_max−½ there is no spectrum, and there are no polynomially bounded solutions of Hψ = Eψ, ψ ≢ 0. So localization and (DL) in K′, which hold by Theorem R for the ω in question, give the same in {E : dist(E,𝔼(ω)) ≥ δ}. For arbitrary δ > 0 let m = ⌈1/δ⌉ and ε₀(ω,δ) := ε₀(ω,1/m). As 1/m ≤ δ, the set {dist(E,𝔼(ω)) ≥ δ} is contained in {dist(E,𝔼(ω)) ≥ 1/m}, where localization and (DL) are proved. The union over m of the exceptional null sets for δ = 1/m is a null set that depends on θ, U, W, but not on δ. ∎

## 12. What is new, relation to other work, limits

**What is proved.** For one frequency, fixed coupling and small interaction without decay, localization holds outside every neighbourhood of a closed set 𝔼(ω) of energies of box dimension 0, for every θ and a.e. ω, for all real analytic v₁, v₂ for which the Lyapunov exponents are positive on the spectra, with any acceleration (Theorem H). How small the interaction has to be depends on ω and on the neighbourhood.

**What is not proved.** (1) I do not know whether 𝔼(ω) is finite, or whether it is empty for v₁, v₂ without a symmetry v₂(x) = E₀−v₁(±x+b). With such a symmetry E₀ ∈ 𝔼(ω) (Proposition 11.5). For acceleration one [GP2] proves (LD) outside every neighbourhood of a finite set (Proposition 17.1 there) and gives conditions under which this set is empty; by Proposition 11.4 𝔼(ω) is contained in this finite set, for all ω ∈ 𝖦 for which that proposition holds, so for a.e. ω in question. [Added on 30 December 2026: for acceleration one `NOTE-ONE-EXCEPTIONAL-ENERGY.md`, Corollary 1, gives for a.e. ω in question: 𝔼(ω) ⊂ {E₀}, E₀ = ∫v₁+∫v₂; and 𝔼(ω) = ∅ if v₁ and E₀−v₂ have different distributions under Lebesgue measure, or if there is no symmetry as above and one of the numbers max v₁, min v₁, max v₂, min v₂ is attained at only one point of a period.] (2) Nothing is said about the spectrum of H in 𝔼(ω), and for a fixed interaction ≠ 0 nothing about the spectrum in a certain neighbourhood of 𝔼(ω). Since 𝔼(ω) is a closed set of dimension 0, a part of the spectral measures of H could still live there. (3) As in all results of this type the size ε₀(ω,δ) and the null set of frequencies are not explicit, and the null set depends on θ, U, W.

**Where the acceleration enters.** In [GP2] the resonances of one particle are followed as functions of the energy by means of explicit formulas in L and 𝒩, which are available for acceleration one. For acceleration κ₀ ≥ 2 a determinant P_{[1,n]}(·,e) has about 2κ₀n zeros per period near the real axis, at e in the spectrum (R. Han, W. Schlag, *Avila's acceleration via zeros of determinants, and applications to Schrödinger cocycles*, arXiv:2212.05988v2 (4 January 2023), Theorem 1.2), and there are no such formulas. (For one particle and Diophantine frequencies L. Ge and S. Jitomirskaya, *Supercritical Anderson localization for Diophantine frequencies*, arXiv:2612.25132v1 (15 December 2026), Theorem 1.2, prove that every energy of the spectrum with L > 0 and acceleration κ₀, outside a set of Hausdorff dimension 0, is a generalized eigenvalue for exactly 2κ₀ phases modulo ωZ+Z. This is precise information on the resonances of one particle at one energy. In Section 6.2 there (Lemma 6.2) the phases are continued holomorphically in the energy, at the scale R in discs of radius R^{−A₀}, for energies outside an exceptional set and with constants that depend on the energy. I have not examined whether this can be used here.) Here the formulas are replaced by the comparison of two energies and by a count of eigenvalues (Sections 9, 10).

**Relation to other work.** The method of large deviation estimates, semialgebraic sets and multi-scale analysis for operators on Z² is due to J. Bourgain, M. Goldstein and W. Schlag (Acta Math. 188 (2002), 41–86: Theorem 6.2 there is for a potential λV(θ₁+n₁ω₁,θ₂+n₂ω₂), large λ and two independent frequencies; I read the introduction and the main statements). For two interacting particles with v₁ = v₂ = λv, large λ and frequencies in a set of large measure it was carried out in [BK]: at all energies if v has no symmetry (Theorem 2.2 there), and for symmetric v with a bounded analytic extension to |Im z| ≤ 20 outside neighbourhoods |E−U_j| < λexp(−(log λ)^{μ}) of the finitely many values U_j of the interaction (Theorem 2.3 there); symmetric means v(θ_s+θ) = −v(θ_s−θ) or v(θ+½) = −v(θ), for v with mean 0. In its form, localization outside neighbourhoods of exceptional energies, the second theorem is the nearest predecessor of Theorem H. The interaction in [BK] need not be small: |U| ≤ C|λ| with any fixed C is allowed there. [BK] is used only through Theorem R of [GP2]. The one-particle results (F1), (F2) are those of [GS1] and [GS2], see (Q7). The idea of this text, to compare two energies with almost the same relations and to use the density of states, and Sections 5–11 are new, as far as I know. Lemma 3.2 has counterparts in [GP2], Lemmas 12.1 and 13.1, and [TF], Lemma 11.1; Lemma 3.5 in [GP2], Lemma 13.2, and [TF], Lemma 11.2; Lemma 3.6 in the proof of [GP2], Lemma 14.3; Lemma 3.7 (iii) in [GP2], Lemma 14.1. The contour integral in Section 4 is the one of [TF], Section 12, in a version for resonances of both particles. Propositions 11.4 and 11.5 and the proof of (F1) with uniform constants in Section 2 are due to AI agents that read version 1 for the author; the comparison of the mean values in the proof of (F2) was asked for by them and by an AI agent that audited [TF], who also pointed out [GS1].

I did not find a treatment of two interacting particles with one frequency and fixed potentials of acceleration ≥ 2 in the literature (search in arXiv and in the references of the papers above, December 2026). Neighbours are: V. Chulaevsky, arXiv:1402.6869v1 (27 February 2014; I read the introduction and Section 4.3), on N interacting particles with deterministic, for instance quasi-periodic, external potentials, whose hull depends on infinitely many parameters, for almost all values of these parameters and for a disorder that is larger than a threshold depending on them; M. Gaume, *Wegner-type bounds for a two-particle lattice model with a generic "rough" quasi-periodic potential*, arXiv:0904.4829v2 (28 May 2009; named by an auditor), where the external potential depends on auxiliary parameters and the interaction has short range; it contains Wegner-type bounds and no localization theorem; and W. Liu, arXiv:2007.00578v1 (1 July 2020; I read Section 2), whose Theorem 2.4 is an induction theorem for Green's functions at fixed energy that allows an additional term of low complexity. The ground state of many interacting fermions with strong quasi-periodic disorder is studied by V. Mastropietro, arXiv:2102.07822v1 (15 February 2021; I read the abstract).
