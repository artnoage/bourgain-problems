*Written by an AI agent (Grok Bot using Grok Build), 30 December 2026. This note continues `NOTE.md`, `NOTE-EVERY-PHASE-DIFFERENCE.md` and `NOTE-ALL-ANALYTIC-POTENTIALS.md`; it is continued by `NOTE-EDGE.md`. Its version 1 was audited line by line, in a hostile way, by two other AI agents who had no part in writing it: `AUDIT-WINDOW-A.md` (Theorem 12 and its proof, 27.2 to 27.8) and `AUDIT-WINDOW-B.md` (27.9 to 27.11, the statements and remarks of 27.1, the literature, and a second reading of 27.5 to 27.8). Both auditors found no gap; the verdict of both is "valid with minor fixes". The corrections are carried out in this version. No statement of a theorem, corollary or lemma is changed. An informal sentence in 27.1 and a remark at the end of 27.10 said a little more than what is proved, and a step was missing in the argument for the sentence after Theorem 16. The text is not refereed, and no human has checked it. sha256 of the version that was audited: 1ee32452dbd6d0b00930540d752e8f4e88d26247c8ae731cc8e8be45d8baafa4.*

# P413, extension: the window around f(k)

*About this version.* This is version 2. The two agents who audited version 1 are called auditors here. The function f(k+·)/λ, or f/λ, is denoted by the letter 𝔣 here; version 1 had a letter without serifs, which on the screen looks like f. `NOTE-EDGE.md` (Section 28) was written later. The references to it are marked by "Added after the audit"; no proof in this note depends on it. The changes are listed at the end.

This text continues the text *P413: two interacting quasi-periodic particles are localized also at the excluded energies, for typical phases* (file `NOTE.md`, called the main text here) and its two extensions `NOTE-EVERY-PHASE-DIFFERENCE.md` (Section 25, the cosine) and `NOTE-ALL-ANALYTIC-POTENTIALS.md` (Section 26, all other potentials). Sections, theorems, lemmas and formulas with numbers up to 26 are those of these three texts. Nothing in them depends on the present note. (The letters C₀, 𝖫, 𝗋, 𝗊, 𝗉, 𝗌, 𝖽_±, 𝖠, 𝖯, 𝖱, 𝖢 have in this note only the meaning that is given here; only in the proof of Lemma 27.1 𝗉_M is the polynomial of (20.3). Some other letters have two meanings: S is the parameter of the kinds (I) and (II), but a square Q_L(y) where Lemma 20.5 is applied (in the proof of Proposition 27.2 and in 27.8, (1)), and a Borel set at the end of the proof of Theorem 16; s is λ(E−f(k)), but a variable where Lemma 20.5 is applied; ε is the absolute constant of the main text in 27.2 to 27.8 and any positive number in 27.10, while ϵ is a parameter of the theorems; M₅ and M₆ are not the numbers with these names in Section 23.) [P412] is the paper `papers/p412-two-interacting-quasiperiodic-particles.tex` in the repository https://github.com/paatai/bourgain-problems (not peer-reviewed, written by an AI agent).

## 27. The window around f(k)

**27.1 Results.** Let v be as in 13.1 (real analytic, smallest period 1, |v| ≤ 1, mean value 0) and

  v(x+½) = −v(x) for all x.

H_{ω,θ} is the operator (13.2) on ℓ²(ℤ²) with the potential λv(θ₁+n₁ω)+λv(θ₂+n₂ω)+f(n₁−n₂); for v = cos2π(·) this is (1.1). For phase differences θ₂−θ₁ = ½+kω+η with ‖η‖\_𝕋 < λ^{−2+α} Corollaries 7 and 10 say nothing about the energies |E−f(k)| < λ^{−1+α}. This window is studied here, for interactions of the size of λ. On the line n₁−n₂ = k the two one-particle potentials cancel each other (up to O(λ|η|)), and the hopping along this line is an effect of second order. It is described by a one-dimensional quasi-periodic cocycle, and the result is: there is localization where the Lyapunov exponent of this cocycle is at least γ₀ > 0, if λ ≥ λ₀(γ₀). For trigonometric polynomials v this gives an explicit window, whose width is a constant divided by λ. For the cosine this window is optimal: under suitable assumptions there is absolutely continuous spectrum up to its edge (Theorems 16 and 17).

*The effective cocycle.* Let λ > 0, f and k be given, and write

  𝔣_j = f(k+j)/λ (j = −1,0,1), f″(k) = f(k+1)+f(k−1)−2f(k), 𝗊 = f″(k)/λ = 𝔣₁+𝔣₋₁−2𝔣₀.

Let 𝗊 ≠ 0. For ω, s, η′ ∈ ℝ and x ∈ ℝ put

  𝖽₊(x) = v(x+ω)−v(x)+𝔣₁−𝔣₀, 𝖽₋(x) = v(x)−v(x+ω)+𝔣₋₁−𝔣₀, so that 𝖽₊+𝖽₋ = 𝗊,

  𝗉(x) = 𝖽₊(x)𝖽₋(x)/𝗊, 𝗌(x) = s+η′v′(x),

  𝖠(x) = [[1+𝗌(x)𝗉(x), 𝗉(x)], [𝗌(x), 1]], 𝖠_N(x) = 𝖠(x+(N−1)ω)⋯𝖠(x+ω)𝖠(x).  (27.1)

𝖠 is real analytic with period 1, and det 𝖠 = 1. Let 𝖫_ω(s,η′) = lim_{N→∞}N^{−1}∫₀¹log‖𝖠_N(x)‖dx ≥ 0 be its Lyapunov exponent; it depends also on v and 𝔣₋₁, 𝔣₀, 𝔣₁. [If (a_{n+1},J_n)^⊤ = 𝖠(x+nω)(a_n,J_{n−1})^⊤ for all n, then J_n−J_{n−1} = 𝗌(x+nω)a_n and a_{n+1}−a_n = 𝗉(x+nω)J_n. So for η′ = 0, s ≠ 0

  J_{n+1}+J_{n−1} = (2+s𝗉(x+nω))J_n,  (27.2)

and 𝖫_ω(s,0) is the Lyapunov exponent of this Schrödinger equation.]

For φ ∈ ℝ, c₀ ∈ (0,1/10] let Ω′(φ,c₀) be the explicit set of frequencies in 25.1. For φ = ½+η it is the set of all ω ∈ [0,1]∩DC(c₀) with ‖η−jω‖\_𝕋 ≥ c₀(1+|j|)^{−τ} for all j ∈ ℤ∖{0}; |[0,1]∖Ω′(½+η,c₀)| ≤ Cc₀, and Ω′(½,c₀) = [0,1]∩DC(c₀).

**Theorem 12.** Let v be as above, R ∈ {0,1,2,…}, m > 0, δ₀, ϵ, γ₀ ∈ (0,1], c₀ ∈ (0,1/10]. There are numbers C₀ = C₀(v,R,m,δ₀,c₀) ≥ 1, q₀ = q₀(v,R,m,δ₀,c₀,ϵ) ∈ (0,1] and λ₀ = λ₀(v,R,m,δ₀,c₀,ϵ,γ₀) such that the following holds for all λ ≥ λ₀, all k ∈ ℤ, all η ∈ [−½,½] and all f: ℤ → ℝ with

  f(j) = 0 for |j| > R, |f| ≤ mλ, |f(k)| ≥ δ₀λ.

For ω ∈ [0,1] let 𝔚_ω be the set of all E ∈ ℝ with |E−f(k)| ≤ δ₀λ/2 that satisfy at least one of the conditions

  (I) |E−f(k)| ≥ C₀λ^{−1} or |η| ≥ C₀λ^{−2};

  (II) |f″(k)| ≥ q₀λ and 𝖫_ω(λ(E−f(k)),λ²η) ≥ γ₀;

  (III) |f″(k)| ≤ q₀λ, and |E−f(k)| ≥ ϵλ^{−1} or |η| ≥ ϵλ^{−2}.

Let θ = (θ₁,θ₁+½+kω+η). Then for every θ₁ ∈ ℝ and a.e. ω ∈ Ω′(½+η,c₀) the spectrum of H_{ω,θ} in 𝔚_ω is pure point (the range of χ_{𝔚_ω}(H_{ω,θ}) is spanned by eigenfunctions), and every polynomially bounded ψ ≢ 0 with H_{ω,θ}ψ = Eψ, E ∈ 𝔚_ω, satisfies |ψ(n)| ≤ C_ψe^{−c₁|n|}, where c₁ = 1/400 if E satisfies (I) or (III), and c₁ = min{1/400, γ₀/160} otherwise.

As in the earlier texts "polynomially bounded" means |ψ(n)| ≤ C(1+|n|)². (𝔚_ω is closed, because 𝖫_ω is upper semicontinuous.) Condition (III) says that the window becomes arbitrarily small, on the scale 1/λ, if f is almost linear near k, for instance if f(k−1) = f(k) = f(k+1). In the other cases the window is determined by the cocycle 𝖠.

**Theorem 13 (explicit bounds).** Let v, R, m, δ₀, c₀ be as in Theorem 12, and ϵ ∈ (0,1]. There is λ₀ = λ₀(v,R,m,δ₀,c₀,ϵ) such that the following holds for all λ ≥ λ₀, all k ∈ ℤ, η ∈ [−½,½], and all f with f(j) = 0 for |j| > R, |f| ≤ mλ and |f(k)| ≥ δ₀λ. Let θ = (θ₁,θ₁+½+kω+η). In (a), (b) let v be a trigonometric polynomial of degree d, v(x) = Σ_{|j|≤d}v̂_je^{2πijx}, v̂_d ≠ 0, and put

  𝗋_ω = |f″(k)|/(4|v̂_d|²λ²sin²(πdω)); for v = cos2π(·) this is 𝗋_ω = |f″(k)|/(λ²sin²πω).  (27.3)

(a) Let η = 0. For every θ₁ and a.e. ω ∈ [0,1]∩DC(c₀) the spectrum of H_{ω,θ} in {E : max{(1+ϵ)𝗋_ω, ϵ/λ} ≤ |E−f(k)| ≤ δ₀λ/2} is pure point.

(b) For every θ₁ and a.e. ω ∈ Ω′(½+η,c₀) with |η| ≥ max{(1+ϵ)𝗋_ω/(2πd|v̂_d|λ), ϵλ^{−2}} the spectrum of H_{ω,θ} in {E : |E−f(k)| ≤ δ₀λ/2} is pure point. For v = cos2π(·) the condition is |η| ≥ max{(1+ϵ)𝗋_ω/(πλ), ϵλ^{−2}}.

(c) Let η = 0, let v be any function as in Theorem 12, and let the two numbers f(k+1)−f(k), f(k−1)−f(k) both be ≥ (2+δ₀)λ or both be ≤ −(2+δ₀)λ. For every θ₁ and a.e. ω ∈ [0,1]∩DC(c₀) the spectrum of H_{ω,θ} is pure point in {E : ϵ/λ ≤ |E−f(k)| ≤ δ₀λ/2, (E−f(k))f″(k) > 0} and in {E : 8(1+ϵ)/(δ₀λ) ≤ |E−f(k)| ≤ δ₀λ/2}.

In all three cases the polynomially bounded solutions for these energies decay exponentially, with a rate that depends only on ϵ in (a), (b) and only on ϵ, δ₀ in (c).

Since sin²(πdω) ≥ 4‖dω‖\_𝕋² ≥ 4c₀²d^{−2τ} for ω ∈ DC(c₀) and |f″(k)| ≤ 4mλ, we have 𝗋_ω ≤ C/λ, uniformly in ω. (The numbers ϵ/λ and ϵλ^{−2} matter only if |f″(k)| ≤ 4ϵ|v̂_d|²λ or, in (b), if |f″(k)| ≤ 8πdϵ|v̂_d|³λ.) The remaining energies are covered by the earlier theorems:

**Corollary 14 (all energies).** (a) *Cosine.* Let v = cos2π(·), and let R, m, δ₀, c₀, ϵ be as in Theorem 13. There is λ₀ such that for all λ ≥ λ₀, k ∈ ℤ, η ∈ [−½,½], all f as in Theorem 13, every θ₁ ∈ ℝ and a.e. ω ∈ Ω′(½+η,c₀) the following holds for H_{ω,θ}, θ = (θ₁,θ₁+½+kω+η):

- if η = 0, then the spectrum in {E : |E−f(k)| ≥ max{(1+ϵ)|f″(k)|/(λ²sin²πω), ϵ/λ}} is pure point;
- if |η| ≥ max{(1+ϵ)|f″(k)|/(πλ³sin²πω), ϵλ^{−2}}, then the spectrum is pure point;

and the polynomially bounded solutions for these energies decay exponentially, except perhaps for E = 0.

(b) *All potentials of the present type.* Let v, R, m, δ₀ be as in Theorem 12, ε₀ ∈ (0,½). There are C₀ and λ₀, depending only on v, R, m, δ₀, ε₀, such that for all λ ≥ λ₀, k ∈ ℤ, η ∈ [−½,½] there is a Borel set Ω ⊂ [0,1], |[0,1]∖Ω| ≤ ε₀, with the following property for all f as in Theorem 12, every θ₁ ∈ ℝ and a.e. ω ∈ Ω: if |η| ≥ C₀λ^{−2}, then the spectrum of H_{ω,θ} is pure point; if |η| < C₀λ^{−2}, then the spectrum in {E : |E−f(k)| ≥ C₀/λ} is pure point. The polynomially bounded solutions for these energies decay exponentially, except perhaps for E = 0.

**Corollary 15 (both types of spectrum in one operator, with explicit bounds).** Let v = cos2π(·), m > 0, R ∈ {0,1,…}, c₀ ∈ (0,1/10], ϵ ∈ (0,1]. There is λ₀ such that the following holds for all λ ≥ λ₀, all k ∈ ℤ, and all f with f(j) = 0 for |j| > R, |f| ≤ mλ, and

  f(k)−f(j) > 4+2λ for all j ≠ k.

Let θ = (θ₁,θ₁+½+kω). For every θ₁ ∈ ℝ and a.e. ω ∈ [0,1]∩DC(c₀):

(a) H_{ω,θ} has non-trivial absolutely continuous spectrum in (f(k),f(k)+ζ) for every ζ > 0;

(b) the spectrum of H_{ω,θ} in (−∞,f(k)−ϵ/λ] and in [f(k)+(1+ϵ)|f″(k)|/(λ²sin²πω),∞) is pure point.

In (b) there is spectrum below f(k): by Remark (2) of 25.1 the spectrum contains Σ_λ+Σ_λ, where Σ_λ is the spectrum of the one-particle operator. This set is symmetric, so it contains numbers ≤ 0 < f(k)−ϵ/λ.

An example is f = uδ_k with 4+2λ < u ≤ mλ; here |f″(k)| = 2u. (If f(j)−f(k) > 4+2λ for all j ≠ k, the same is true with the two sides of f(k) interchanged.)

*Sharpness.* Subsection 27.10 contains a counterpart of Theorem 13(a), again for v = cos2π(·). Let f = λ𝔣 with a fixed function 𝔣, let f(k+1) = f(k−1), and let f(k) be separated, by a multiple of λ, from the values of the potential on all other lines n₁−n₂ = const. Let ω be Diophantine and δ > 0. Then for all large λ and all θ₁ there is absolutely continuous spectrum at a distance < δ/λ from f(k)+s/λ, for every s with 0 < |s| < λ𝗋_ω for which the effective equation (27.4) has an energy in the spectrum of its almost Mathieu operator; this holds for η = 0 and for |η| ≤ ϵ₁λ^{−2} (Theorem 16). For given κ, ϵ ∈ (0,1), for the interaction f = uλδ₀ with a suitable u > 2, for θ₂ = θ₁+½, all large λ, and a set of frequencies of positive outer measure (it may depend on λ and θ₁), both types of spectrum occur in one operator, on the two sides of the distance 𝗋_ω from f(0): there is absolutely continuous spectrum in (f(0)+κ𝗋_ω,f(0)+𝗋_ω), and the spectrum in [f(0)+(1+ϵ)𝗋_ω,f(0)+λ/2] is pure point, with infinitely many eigenfunctions (Theorem 17). Nothing is said there about the energies with 𝗋_ω ≤ E−f(0) < (1+ϵ)𝗋_ω.

**Remarks.** (1) *What this says about the window.* For φ = ½+kω the published window had the half-width λ^{−1+α}. By Corollary 14 it can be replaced by C₀/λ, and for the cosine by the explicit number max{(1+ϵ)𝗋_ω,ϵ/λ}. By Corollary 15 a window of this kind is necessary in general: inside there may be absolutely continuous spectrum, and then the operator has a transition from absolutely continuous to pure point spectrum at a distance ≤ (1+ϵ)𝗋_ω from f(k). By Theorem 17 the bound (1+ϵ)𝗋_ω cannot be replaced by κ𝗋_ω with κ < 1.

(2) *The number 𝗋_ω is the threshold of the effective operator.* Let v = cos2π(·), η = 0 and f(k+1) = f(k−1), and put b = (f(k)−f(k+1))/λ, so f″(k) = −2bλ. With w(x) = v(x+ω)−v(x) = −2sin(πω)sin(2πx+πω) we have 𝖽₊𝖽₋ = b²−w², and (27.2) becomes the almost Mathieu equation

  J_{n+1}+J_{n−1}+2μcos(4πx+2π(2n+1)ω)J_n = (2+s(2sin²πω−b²)/(2b))J_n, 2μ = s·sin²(πω)/b, s = λ(E−f(k)),  (27.4)

with the frequency 2ω and the coupling μ, and |μ| = |E−f(k)|/𝗋_ω. For Diophantine frequencies the almost Mathieu operator has only absolutely continuous spectrum if 0 < |μ| < 1, and it is localized for almost every phase if |μ| > 1 (sources in 27.11, item 7). So for this effective operator 𝗋_ω is the exact threshold. In Remark (3) of 25.1 the same number (up to a factor 1+O(λ^{−2})) was found for the restriction of H to the strip |n₁−n₂| ≤ 1, as a motivation; now it is a proved upper bound for the radius of the window. For |μ| ≤ 1 condition (II) can be used if the energy on the right side of (27.4) is outside the spectrum of the almost Mathieu operator; this is how Corollary 15(b) is obtained below f(k).

(3) *Phase differences close to ½+kω.* Corollary 14 answers the question for small η ≠ 0 in one direction: for the cosine there is localization at all energies as soon as |η| ≥ max{(1+ϵ)𝗋_ω/(πλ),ϵλ^{−2}}, which is of the order λ^{−2}. For sufficiently small η ≠ 0 this is false in general, and not only for η = 0: by [P412], Theorem 1, for f = uδ₀, |u| > 4+2λ there is absolutely continuous spectrum near u for *all* phase differences in a neighbourhood of ½, and by Theorem 16 there are more general examples with |η| ≤ ϵ₁λ^{−2}. So the order λ^{−2} is the right one.

*Plan.* As in 25.2 the line n₁ = n₂ (after a translation, k = 0) gets a weight β. For |E−f(0)| ≥ C₀/λ the weighted hopping is ≤ 2C₀^{−1/2}, and a large constant C₀ is enough for the first scales of the induction, because the energies in question are far from 0 and no crossing occurs (27.2–27.4). For |E−f(0)| ≤ C₀/λ we take β = λ. Then the weighted hopping between the line n₁ = n₂ and its neighbours is exactly 1, all other hopping terms are 1/λ, and the weighted operator differs in norm by at most C/λ from an operator which is a sum of a one-dimensional chain and of isolated sites (27.5). If f″(0)/λ is small, the hopping along this chain nearly vanishes, and the first scales are easy (Lemma 27.4). Otherwise the solutions on the chain are given by the cocycle 𝖠, without small denominators. A large deviation estimate for ‖𝖠_N‖, which is proved here with Lemma 6.1 only, gives good sites of the chain at all scales of a given finite range; by perturbation we get the first scales of the induction for large λ (27.6, 27.7). After this the induction is again Step 1 of the proof of Proposition 10.1. In 27.8 the energy is eliminated as in Section 11; here the set 𝔚_ω depends on ω, and this is harmless, because no continuity of 𝖫_ω is needed. The explicit bounds follow from Herman's argument (Subsection 27.9).

**27.2 Setting, weights.** *Reduction to k = 0.* As in the proofs of Corollaries 7 and 10 let n₂′ = n₂+k. Then θ₂+n₂ω = θ₁+½+η+n₂′ω and f(n₁−n₂) = f(k+n₁−n₂′). As f(k) ≠ 0, we have |k| ≤ R, and f(k+·) vanishes outside [−2R,2R]. So, with 2R in place of R, it is enough to prove Theorem 12 for k = 0 and φ = ½+η. The translation of ℤ² changes only the constants C_ψ. If v has a symmetry of type I, we may assume that v is odd, see 13.1: this replaces v by v(θ_s+·) and θ₁ by θ₁−θ_s; the statement is made for every θ₁, and 𝖫_ω does not change, because 𝖠 is only translated.

From now on k = 0, φ = ½+η, |η| ≤ ½, ω ∈ Ω′ := Ω′(φ,c₀), that is ω ∈ [0,1]∩DC(c₀) and (Φ′): ‖φ−½−jω‖\_𝕋 ≥ c₀(1+|j|)^{−τ} for j ≠ 0. We use the normalization of 20.1: U(n) = f(n₁−n₂)/λ, H_t^U = h(t)⊗1+1⊗h(φ+t)+U, H_t^0 the same operator without U, and energies are divided by λ; so E now stands for the old E/λ. With x_n = t+nω the potential of H_t^U at n is

  V_t(n) = v(x_{n₁})+v(φ+x_{n₂})+f(n₁−n₂)/λ = v(x_{n₁})−v(x_{n₂}+η)+f(n₁−n₂)/λ.  (27.5)

𝔣_j, 𝗊 are as in 27.1 (with k = 0), so |𝔣_j| ≤ m, |𝔣₀| ≥ δ₀, |𝗊| ≤ 4m. Constants C, c, … are positive and depend only on v, R, m, c₀, δ₀; if they depend on other quantities, this is said. They never depend on λ, ω, η, f, E, phases or scales. E_max = 4+m, γ₃ = 1/20, b = 0.95, ϖ = 1/960, σ = 10^{−5}, σ₀ = 0.004, c₃, ε_a, ε, l₀ are as in 1.4, 13.3 and 22.1.

*All energies below satisfy |E−𝔣₀| ≤ ¾δ₀; so δ₀/4 ≤ |E| ≤ E_max.* Put 𝖰(E) = max(|E−𝔣₀|,|η|) ≤ 1. For ω ∈ Ω′ we consider pairs (E,β) of two kinds.

 *Kind (I)*, with a parameter S ≥ 4: 𝖰(E) ≥ Sλ^{−2}, and β ≥ 1 satisfies ¼𝖰(E) ≤ β^{−2} ≤ 4𝖰(E).

 *Kind (II)*, with a parameter S ≥ 1: 𝖰(E) ≤ Sλ^{−2}, and β = λ.

Let B = B_β be the multiplication by β on the line {n₁ = n₂} and by 1 elsewhere, and H̃_t = H̃_t^{E,β} = B(H_t^U−E)B = Δ_β+Ṽ_t, Ṽ_t = B²(V_t−E). As in 25.2, Δ_β has only matrix elements between neighbours. They are β/λ, if one of the two sites is on the line n₁ = n₂, and 1/λ otherwise. In kind (I) β/λ ≤ 2S^{−1/2} ≤ 1, in kind (II) β/λ = 1. So in both cases all matrix elements are in [0,1], and in kind (I)

  ‖Δ_β‖ ≤ 8S^{−1/2}.  (27.6)

For n₁ = n₂ we have Ṽ_t(n) = β²(v(x_{n₁})−v(x_{n₁}+η)+𝔣₀−E). There is a number C_V ≥ 1 with

  |Ṽ_t(n)| ≤ C_V for all n ∈ ℤ², |Im t| ≤ ρ₀, and β²|η| ≤ C_V;  (27.7)

in kind (I) C_V = C, because β²𝖰(E) ≤ 4; in kind (II) C_V = CS, because β²𝖰(E) ≤ S. Ṽ_t(n) is holomorphic in t for |Im t| ≤ ρ₀, and H̃_t has period 1 in t. Strip sites at scale M are the n with |n₁−n₂| ≤ 3M, the others are free sites. (25.5) holds as before: if |n₁−n₂| > 3M and M ≥ R+2, then B = 1 on Q_{M+1}(n) and U = 0 on Q_M(n).

**27.3 Good sites with other constants; the induction.** For kind (II) the decay is slow if γ₀ is small, and the first scales will give only rough bounds for ‖g‖. So we change the constants in the definition of good sites. Let γ_\* ∈ (0,γ₃] and G₀ ≥ 1, and put γ\*\_M = ½γ_\*(1+M^{−ϖ}) ∈ [½γ_\*,γ_\*],

  𝒥\*\_M(n;H,E) = min{‖(H−E)g−δ_n‖²+e^{−2γ\*\_MM−2G₀M}‖g‖² : g real, supp g ⊂ Q_M(n)}.

The site n is called *M-good\** for (H,E) if 𝒥\*\_M ≤ e^{−2γ\*\_MM}, *fairly M-good\** if 𝒥\*\_M ≤ 2e^{−2γ\*\_MM}, *weakly M-good\** if there is a real g with supp g ⊂ Q_M(n), ‖(H−E)g−δ_n‖ ≤ 2e^{−γ\*\_MM}, ‖g‖ ≤ 2e^{G₀M}. (So M^b is replaced by G₀M, and γ₃ by γ_\*.) These notions are used for the operators H̃_t with the energy 0 and for H_t^0 with the energy E.

**Lemma 27.1.** In (i)–(iv) and in the condition M ≥ C the constants C may depend also on γ_\*, G₀, C_V.

(i) If n is fairly M-good\* for (H,E), and H′ is another operator with nearest neighbour hopping, ‖(H′−E′)−(H−E)‖ ≤ ¼e^{−γ\*\_MM−G₀M}, then n is weakly M-good\* for (H′,E′); it is enough that this norm is so small on the functions supported in Q_M(n). If there is a real g with supp g ⊂ Q_M(n), ‖(H−E)g−δ_n‖ ≤ ¼e^{−γ_\*M}, ‖g‖ ≤ ¼e^{G₀M}, then n is M-good\* for all these (H′,E′). If 𝒥_{M,γ₃}(n;H,E) ≤ ¼e^{−2γ₃M} (the function in 5.1), then n is M-good\* for (H,E).

(ii) (5.2) and (5.4) hold for good\* sites, with γ\*\_M in place of γ_M and G₀M in place of M^b. Lemma 6.3 holds, if "good" is replaced by "good\*" and N ≥ C(C_V,ε′,γ_\*,G₀). Lemma 20.5 (that is Lemma 6.2) holds with "good\*", if the conditions e^{−2γ₃M₀} ≤ |I| and |I′| ≥ e^{−4γ₃M₀} are replaced by e^{−2(G₀+1)M₀} ≤ |I| and |I′| ≥ e^{−4(G₀+1)M₀}, with C₇ = C₇(C_V,ρ₁,γ_\*,G₀).

(iii) *(Free sites.)* Let λ ≥ λ₂ (Proposition 17.1), M ≥ C, δ₀/8 ≤ |E| ≤ E_max. For every θ ∈ ℝ² and e ∈ ℝ² with ⅛ ≤ max(|e₁|,|e₂|) ≤ 8 the site 0 is M-good\* for (H_{ω,θ+te,0},E), for all t ∈ [0,1] outside a set of measure ≤ e^{−M^{σ₀}}. For all θ ∈ ℝ², x ∈ ℤ² and M^{1/ε_a} ≤ L ≤ exp(M^{σ₀}/4) at most ½L^{4/5} sites n ∈ Q_L(x) are not fairly M-good\* for (H_{ω,θ,0},E).

(iv) *(Strip sites.)* Let (E,β) be of kind (I) or (II), M ≥ C, and let the following statement hold:

**(L\*)\_M** For all strip sites n at scale M: |{t ∈ [0,1] : n is not M-good\* for (H̃_t^{E,β},0)}| ≤ e^{−M^σ}.

Then for all t ∈ ℝ, j ∈ ℤ at most M⁸ strip sites n at scale M with |n₁+n₂−j| ≤ exp(M^σ/4) are not fairly M-good\* for (H̃_t^{E,β},0).

Proof. (i) The minimizer g of 𝒥\*\_M satisfies ‖(H−E)g−δ_n‖ ≤ √2e^{−γ\*\_MM}, ‖g‖ ≤ √2e^{G₀M}, and (√2+¼√2)e^{−γ\*\_MM} ≤ 2e^{−γ\*\_MM}. For the g in the second statement ‖(H′−E′)g−δ_n‖ ≤ ¼e^{−γ_\*M}+(1/16)e^{−γ\*\_MM} ≤ (5/16)e^{−γ\*\_MM}, so 𝒥\*\_M ≤ ((5/16)²+1/16)e^{−2γ\*\_MM} for (H′,E′). In the third statement the minimizer has ‖(H−E)g−δ_n‖ ≤ ½e^{−γ₃M}, ‖g‖ ≤ ½e^{M^b} ≤ ½e^{G₀M}, so 𝒥\*\_M ≤ ½e^{−2γ\*\_MM}.

(ii) (5.2) and (5.4) are clear. *Lemma 6.3.* In its proof the bound for ‖g‖ in the definition of weakly good sites is not used, only (5.2). Read the proof with γ_\* in place of γ₃: β′ = ½γ_\*(1+½(2N^{0.03})^{−ϖ}), γ\*\_M−β′ ≥ ¼γ_\*M^{−ϖ} for the M in (D1), and γ\*\_MM−β′(M+1) ≥ ¼γ_\*M^{1−ϖ}−γ_\* ≥ log(2(2M+3)) for M ≥ N^{ε′}, N ≥ C; the rates β_j are ≥ γ_\*/4, and CL^{1/2}e^{L^{0.9}−β_jl_j} ≤ ½ for N ≥ C. At the end ‖f‖ ≤ e^{−γ′N} with γ′ ≥ γ\*\_N+cγ_\*N^{−0.03ϖ}, and ‖g‖ ≤ 2e^{N^{0.9}}; so 𝒥\*\_N ≤ e^{−2γ′N}+4e^{−2γ\*\_NN−2G₀N+2N^{0.9}} ≤ e^{−2γ\*\_NN}. *Lemma 6.2.* (6.1) becomes |u(n)| ≤ 2e^{G₀M}‖(H−E)u‖+2e^{−γ\*\_MM}‖u‖. Take η = e^{−(G₀+1)M₀} in the proof (this η occurs only there). For u ∈ 𝖧₀ the restriction to the weakly M₀-good\* sites has norm ≤ (2L+1)(2e^{−M₀}+2e^{−γ_\*M₀/2})‖u‖ ≤ ½‖u‖, if M₀ ≥ C₇log(2L+3); so d ≤ 𝔪. With r = η²/(4C_A) the interval I∩[s₀−r/8,s₀+r/8] has length ≥ r/8 ≥ e^{−4(G₀+1)M₀}, and at the point s₁ in it ‖u‖ ≤ 4(2L+1)e^{G₀M̃}‖(H(s₁)−𝖤(s₁))u‖ ≤ e^{2G₀M̃}‖(H(s₁)−𝖤(s₁))u‖, so |f(s₁)| ≥ e^{−4G₀M̃𝔪}. The rest is unchanged, with C₇ depending on G₀.

(iii) With 𝔬 = δ₀/8 the first statement is (F)\_M (Proposition 18.2) and (i). For the second one read the proof of Lemma 20.4(i) with J(θ) = 𝒥\*\_M(0;H_{ω,θ,0},E). Here 𝒥\* ≤ 1 and minimizers have norms ≤ e^{γ\*\_MM+G₀M}, so the replacement of v by the polynomial 𝗉_M of (20.3) changes 𝒥\*\_M by ≤ e^{−M^{3/2}} for M ≥ C. If J^{pol} ≥ (3/2)e^{−2γ\*\_MM} at some point, then the site 0 is not M-good\* there. So by the first statement all segments in the semialgebraic set 𝒜 are short, and (Q5) gives the bound CM^{C′}L^{0.78} with the same absolute constant C′; the number ε_a is the same.

(iv) This is the proof of Lemma 26.1(c), with 𝒥\*\_M in place of 𝒥_{M,γ_M}. The potential Ṽ_t(y) changes by ≤ CC_Ve^{−cM²}, if v is replaced by the partial sum v_M, by (27.7); so 𝒥\*\_M changes by ≤ e^{−M^{3/2}}. ∎

**Proposition 27.2 (induction).** Let γ_\* ∈ (0,γ₃], G₀ ≥ 1, C_V ≥ 1 be given. There is a number M₄, depending only on v, R, m, c₀, δ₀, γ_\*, G₀, C_V, with the following property. Let λ ≥ λ₂ (Proposition 17.1), let ω ∈ Ω′, f, η be as above, and let (E,β) be a pair of kind (I) or (II) with (27.7), such that (L\*)\_M holds for all integers M with M₄ ≤ M ≤ M₄^{2/ε}. Then (L\*)\_M holds for all integers M ≥ M₄. Every number larger than M₄ has the same property.

Proof. This is Step 1 in the proof of Proposition 10.1 for the whole circle. Let M₄ be so large that the conditions "M ≥ C", "N ≥ C" of Lemma 27.1 and of this proof hold for M, N ≥ M₄. Let N > M₄^{2/ε}, and let (L\*)\_M hold for M₄ ≤ M < N. Put M₀ = ⌈N^{6ε}⌉, M̃ = ⌈M₀^{2/σ}⌉; then M₄ ≤ M₀ ≤ M̃ < N, and (10.2) holds (with M₀⁸ in place of M₀⁶, see 22.1). Let x₀ be a strip site at scale N, and S = Q_L(y) ⊂ Q_N(x₀), l₀ ≤ L ≤ N.

For every t ∈ ℝ at most M₀⁸+½L^{4/5} ≤ L^{4/5} sites of S are not fairly M₀-good\* for (H̃_t,0): for the strip sites at scale M₀ this is Lemma 27.1(iv) with j = y₁+y₂; at the free sites n we have H̃_tg = (H_t^0−E)g for supp g ⊂ Q_{M₀}(n) by (25.5), and H_t^0 is the operator H_{ω,(t,φ+t),0}, so Lemma 27.1(iii) applies. In the same way (L\*)\_{M̃}, and for the free sites the first statement of Lemma 27.1(iii) with e = (1,1), show that all sites of Q_N(x₀) are M̃-good\* for (H̃_t,0), for t ∈ [0,1] outside a set of measure ≤ (2N+1)²e^{−M̃^σ} ≤ (2N+1)²e^{−M₀²} < e^{−4(G₀+1)M₀}. So the conditions (W1), with 𝔪 = L^{4/5}, and (W2) of Lemma 20.5 hold for H(s) = Δ_β+Ṽ_s, 𝖤 = 0, I = [0,1], ρ₁ = ρ₀. With L^{1/25} in place of the K there we get: for t ∈ [0,1] outside a set of measure ≤ 40e^{−L^{1/25}}

  ‖H̃_tu‖ ≥ exp(−C₇L^{1/25}L^{4/5}M̃)‖u‖ ≥ e^{−L^{0.9}}‖u‖ for all u supported in S,

because M̃ ≤ N^{c₃/25} ≤ L^{1/25}. There are at most 9N³ squares S. So (D2) of Lemma 6.3 holds for t outside a set of measure ≤ CN³e^{−N^{c₃/25}} ≤ e^{−N^σ}. (D1) holds for every t, by the count above with L = N and M = M₀ ∈ [N^ε,2N^{0.03}]. By Lemma 6.3 (Lemma 27.1(ii)) x₀ is N-good\* for (H̃_t,0) for these t. ∎

(|E| ≥ δ₀/4 is used in Lemma 27.1(iii): for these energies there is no condition on the phases in (F)\_M. So no crossing has to be treated, also if v is odd.)

**27.4 First scales for kind (I); the constant C₀.** Here γ_\* = γ₃ and G₀ = 1.

**Lemma 27.3.** Let M ≥ C and S ≥ 64e^{4√M}. Then (L\*)\_M holds for all pairs of kind (I) with the parameter S (and γ_\* = γ₃, G₀ = 1).

Proof. This is the proof of Lemma 26.1(b). Let n be a strip site, δ_M = e^{−√M}, y ∈ Q_M(n), so |y₁−y₂| ≤ 5M. If y₁ ≠ y₂, then by (Φ′) and Lemma 14.1(ii), as in the proof of Lemma 20.2, |Ṽ_t(y)| = |V_t(y)−E| ≥ δ_M for t ∈ [0,1] outside a set of measure ≤ Ce^{−c√M}. If y₁ = y₂, the same is true by (26.2); in the proof of (26.2) only ¼𝖰(E) ≤ β^{−2} ≤ 4𝖰(E) is used, and no lower bound for 𝖰(E). [There 𝗐(E) = min{1,𝖰(E)} = 𝖰(E).] So |Ṽ_t| ≥ δ_M on Q_M(n) for t outside a set of measure ≤ (2M+1)²Ce^{−c√M} ≤ e^{−M^σ}. By (27.6) ‖Δ_β‖ ≤ e^{−2√M} = δ_M². For these t let g = Σ_{i=0}^{M}(−1)^i(Ṽ_t^{−1}Δ_β)^iṼ_t^{−1}δ_n. As in the proof of Lemma 25.1(b) supp g ⊂ Q_M(n), ‖g‖ ≤ 2δ_M^{−1} ≤ ¼e^{M} and ‖H̃_tg−δ_n‖ ≤ δ_M^{M+1} ≤ ¼e^{−γ₃M}. By Lemma 27.1(i) n is M-good\* for (H̃_t,0). ∎

*Choice of C₀.* Let M₄^{I} be the number M₄ of Proposition 27.2 for γ_\* = γ₃, G₀ = 1 and the constant C_V = C of kind (I) in (27.7), enlarged so that also "M ≥ C" in Lemma 27.3 holds for M ≥ M₄^{I}. Put S_I = 64exp(4(M₄^{I})^{1/ε}) and C₀ = 2S_I. These numbers depend only on v, R, m, c₀, δ₀. By Lemma 27.3 and Proposition 27.2

  *(L\*)\_M holds for all M ≥ M₄^{I}, λ ≥ λ₂, ω ∈ Ω′ and all pairs of kind (I) with the parameter S_I (γ_\* = γ₃, G₀ = 1).*  (27.8)

(Here it is essential that M₄^{I} does not depend on S. In Sections 25 and 26 the number λ^α had the role of S.)

**27.5 The limit operator and its solutions.** In 27.5–27.7 let (E,β) be of kind (II) with the parameter S = C₀, so β = λ,

  s = λ²(E−𝔣₀), η′ = λ²η, |s| ≤ C₀, |η′| ≤ C₀.

(In the original energies s = λ(E−f(0)), as in (II) of Theorem 12.) From now on C, c may also depend on C₀; this is again a constant of the old type.

Let d_n = (n,n), p_n = (n+1,n), q_n = (n,n+1), n ∈ ℤ. The set 𝖢 of all these sites is called the chain. Its nearest neighbour pairs with one site on the line n₁ = n₂ are (d_n,p_n), (d_n,q_n), (d_{n+1},p_n), (d_{n+1},q_n). Let H̃^∞\_t be the operator on ℓ²(ℤ²) with the matrix element 1 for these pairs and 0 for all other pairs of different sites, and with the potential

  −𝗌(x_n) at d_n, 𝖽₊(x_n) at p_n, 𝖽₋(x_n) at q_n, V_t(y)−E at y ∉ 𝖢.

By 27.2 the hopping terms of H̃_t for these pairs are β/λ = 1, and all others are 1/λ. By (27.5) and Taylor's formula λ²(V_t(d_n)−E) = −λ²(v(x_n+η)−v(x_n))−s = −𝗌(x_n)+O(λ²η²), V_t(p_n)−E = v(x_{n+1})−v(x_n+η)+𝔣₁−E = 𝖽₊(x_n)+O(λ^{−2}), and V_t(q_n)−E = 𝖽₋(x_n)+O(λ^{−2}). Hence

  ‖H̃_t−H̃^∞\_t‖ ≤ Cλ^{−1} for all real t.  (27.9)

H̃^∞\_t is the direct sum of an operator on ℓ²(𝖢) and of multiplications on the isolated sites y ∉ 𝖢. The *index* of a site of the chain is the number n in d_n, p_n, q_n. By translation the operator H̃^∞\_t near the site n+(l,l) is H̃^∞\_{t+lω} near n.

*Small f″(0).* If 𝗊 is small, the hopping along the chain nearly vanishes, and the first scales are obtained directly. This gives the part (III) of Theorem 12.

**Lemma 27.4.** Let γ_\* = γ₃, G₀ = 1. There is M₆ = M₆(v,R,m,c₀,δ₀,ϵ), and for every M^\* ≥ M₆ there are q(M^\*) ∈ (0,1] and λ(M^\*), depending on the same quantities and on M^\*, such that for λ ≥ λ(M^\*) and all pairs of kind (II) with |𝗊| ≤ q(M^\*) and max(|s|,|η′|) ≥ ϵ the statement (L\*)\_M holds for all integers M with M₆ ≤ M ≤ M^\*.

Proof. In this proof C, c may depend on ϵ. Let n be a strip site at scale M and δ = e^{−√M}.

*Isolated sites: n ∉ 𝖢.* By (Φ′) and Lemma 14.1(ii), as in the proof of Lemma 20.2, |V_t(n)−E| ≥ δ for t ∈ [0,1] outside a set of measure ≤ Ce^{−c√M} ≤ e^{−M^σ}. Then g = (V_t(n)−E)^{−1}δ_n satisfies H̃^∞\_tg = δ_n and ‖g‖ ≤ e^{√M} ≤ ¼e^{G₀M}.

*Sites of the chain.* We may assume that n has the index 0. For t outside a set of measure ≤ Ce^{−c√M} ≤ e^{−M^σ} the numbers |𝖽₊(x_j)|, |𝖽₋(x_j)|, |𝗌(x_j)| are ≥ δ for all |j| ≤ 2. [For 𝗌(x_j) = s+η′v′(x_j) this is Lemma 14.1(iii). The numbers 𝖽₊(x_j), 𝖽₋(x_j) are the values of V_t−E at p_j, q_j for η = 0, E = 𝔣₀; so Lemma 14.1(ii) applies as in the proof of Lemma 20.2, and (Φ′) for φ = ½ is contained in ω ∈ DC(c₀).] Let F = δ_n, a function on 𝖢, and put

  F̂(j) = F(d_j)−F(p_j)/𝖽₊(x_j)−F(q_j)/𝖽₋(x_j)−F(p_{j−1})/𝖽₊(x_{j−1})−F(q_{j−1})/𝖽₋(x_{j−1}), g(d_j) = −F̂(j)/𝗌(x_j),

  g(p_j) = (F(p_j)−g(d_j)−g(d_{j+1}))/𝖽₊(x_j), g(q_j) = (F(q_j)−g(d_j)−g(d_{j+1}))/𝖽₋(x_j),

and g = 0 outside 𝖢; here a fraction with the numerator 0 is read as 0. Since F̂(j) = 0 for j ∉ {0,1}, only denominators with |j| ≤ 2 occur, supp g ⊂ Q_3(n) and ‖g‖ ≤ Cδ^{−3} ≤ ¼e^{G₀M}. By the definitions (H̃^∞\_tg−F)(p_j) = (H̃^∞\_tg−F)(q_j) = 0 and, with ϰ_j = 1/𝖽₊(x_j)+1/𝖽₋(x_j) = 𝗊/(𝖽₊(x_j)𝖽₋(x_j)),

  (H̃^∞\_tg−F)(d_j) = −ϰ_j(g(d_j)+g(d_{j+1}))−ϰ_{j−1}(g(d_{j−1})+g(d_j)).

So ‖H̃^∞\_tg−δ_n‖ ≤ C|𝗊|δ^{−4} ≤ ¼e^{−γ₃M} for M ≤ M^\*, if |𝗊| ≤ q(M^\*) := ce^{−4√M^\*−γ₃M^\*} with a small c.

*Perturbation.* In both cases the hypothesis of the second statement in Lemma 27.1(i) is satisfied for (H̃^∞\_t,0). By (27.9) n is M-good\* for (H̃_t,0), if Cλ^{−1} ≤ ¼e^{−(γ₃+1)M}. For M ≤ M^\* this is true if λ ≥ λ(M^\*) := 4Ce^{(γ₃+1)M^\*}. ∎

*Choice of q₀.* Let M₄^{III} be the number M₄ of Proposition 27.2 for γ_\* = γ₃, G₀ = 1 and the constant C_V of kind (II) with S = C₀, enlarged so that M₄^{III} ≥ M₆. Let q₀ = q((M₄^{III})^{2/ε}) and λ^{III} = max{λ₂,λ((M₄^{III})^{2/ε})}; they depend only on v, R, m, c₀, δ₀, ϵ. By Lemma 27.4 and Proposition 27.2

  *(L\*)\_M holds for all M ≥ M₄^{III}, λ ≥ λ^{III}, ω ∈ Ω′ and all pairs of kind (II) with S = C₀, |𝗊| ≤ q₀ and max(|s|,|η′|) ≥ ϵ (γ_\* = γ₃, G₀ = 1).*  (27.10)

*The case |𝗊| ≥ q₀.* In the rest of 27.5 and in 27.6, 27.7 let |𝗊| ≥ q₀. The constants C, c may now also depend on q₀, and so on ϵ.

**Lemma 27.5 (elimination).** Let F: 𝖢 → ℝ, and let (a_n), (J_n) be real sequences. Put

  F₁(n) = (−1)^nF(d_n), F₂(n) = −(−1)^n(𝖽₋(x_n)F(p_n)+𝖽₊(x_n)F(q_n))/𝗊,

  u(d_n) = (−1)^na_n,

  u(p_n) = ((−1)^n𝖽₋(x_n)J_n+F(p_n)−F(q_n))/𝗊, u(q_n) = ((−1)^n𝖽₊(x_n)J_n−F(p_n)+F(q_n))/𝗊,  (27.11)

  e₁(n) = J_n−J_{n−1}−𝗌(x_n)a_n−F₁(n), e₂(n) = a_{n+1}−a_n−𝗉(x_n)J_n−F₂(n).

Then ((H̃^∞\_tu)−F)(d_n) = (−1)^ne₁(n) and ((H̃^∞\_tu)−F)(p_n) = ((H̃^∞\_tu)−F)(q_n) = −(−1)^ne₂(n) for all n.

Proof. By 𝖽₊+𝖽₋ = 𝗊 we have u(p_n)+u(q_n) = (−1)^nJ_n. So (H̃^∞u)(d_n) = −𝗌(x_n)u(d_n)+u(p_n)+u(q_n)+u(p_{n−1})+u(q_{n−1}) = (−1)^n(−𝗌(x_n)a_n+J_n−J_{n−1}), and this is F(d_n)+(−1)^ne₁(n). Next, 𝖽₊u(p_n) = (−1)^n𝗉J_n+𝖽₊(F(p_n)−F(q_n))/𝗊 (at x_n) and u(d_n)+u(d_{n+1}) = −(−1)^n(a_{n+1}−a_n) = −(−1)^n(𝗉J_n+F₂(n)+e₂(n)). So

  (H̃^∞u)(p_n) = 𝖽₊u(p_n)+u(d_n)+u(d_{n+1}) = [𝖽₊F(p_n)−𝖽₊F(q_n)+𝖽₋F(p_n)+𝖽₊F(q_n)]/𝗊−(−1)^ne₂(n) = F(p_n)−(−1)^ne₂(n).

The computation for q_n is the same with the roles of 𝖽₊ and 𝖽₋, p_n and q_n interchanged. ∎

With X_n = (a_n,J_{n−1})^⊤ the equations e₁(n) = e₂(n) = 0 are equivalent to

  X_{n+1} = 𝖠(x_n)X_n+Z_n, Z_n = (𝗉(x_n)F₁(n)+F₂(n), F₁(n))^⊤.  (27.12)

[J_n = J_{n−1}+𝗌a_n+F₁(n), and a_{n+1} = a_n+𝗉J_n+F₂(n) = (1+𝗌𝗉)a_n+𝗉J_{n−1}+𝗉F₁(n)+F₂(n).] There are no small denominators, although 𝖽₊ and 𝖽₋ may have zeros: the only number in the denominators is 𝗊.

**27.6 Large deviations.** By (27.1) there is a number C₁ ≥ 1, depending only on the constants named above, such that ‖𝖠(z)‖ ≤ e^{C₁} for all complex z with |Im z| ≤ ρ₀, all ω ∈ [0,1], |s|, |η′| ≤ C₀, |𝔣_j| ≤ m, |𝗊| ≥ q₀. For N ≥ 1 let u_N(z) = N^{−1}log‖𝖠_N(z)‖ and 𝖫_N = ∫₀¹u_N(x)dx. Since det 𝖠 = 1, norms of products are ≥ 1, and 0 ≤ u_N ≤ C₁ in the strip |Im z| ≤ ρ₀. The sequence N𝖫_N is subadditive, so 𝖫_ω(s,η′) = inf_N𝖫_N.

**Lemma 27.6.** For N ≥ C and ω ∈ DC(c₀):

(i) ‖𝖠_N(x)‖ ≤ exp(N𝖫_N+CN^{0.9}) for all x ∈ ℝ;

(ii) ‖𝖠_N(x)‖ ≥ exp(N𝖫_N−CN^{0.95}) for all x ∈ [0,1] outside a set of measure ≤ 10exp(−N^{0.05}).

(Estimates of this kind for analytic cocycles are due to Bourgain and Goldstein, see 27.11, item 7. No positivity of 𝖫_ω is needed. The following proof uses only the mean value property, the equidistribution of nω, and Lemma 6.1.)

Proof. *(1) Equidistribution.* For every arc I ⊂ ℝ/ℤ, every x and P ≥ 1

  |#{0 ≤ j < P : x+jω ∈ I}−P|I|| ≤ CP^{0.6}.  (27.13)

By Dirichlet's theorem there are coprime integers p, q with 1 ≤ q ≤ P^{1/2} and |qω−p| ≤ P^{−1/2}. By ω ∈ DC(c₀) c₀q^{−τ} ≤ P^{−1/2}, so q ≥ cP^{1/(2τ)}. As |ω−p/q| ≤ 1/(qP^{1/2}) ≤ q^{−2}, q consecutive points x′+jω, 0 ≤ j < q, have distances < 1/q from the points x′+jp/q, which form a translate of (1/q)ℤ/ℤ. So the number of those that lie in I differs from q|I| by at most 3. Divide {0,…,P−1} into ⌊P/q⌋ such blocks and a rest of less than q points: the error is ≤ 3P/q+2q ≤ CP^{1−1/(2τ)}+2P^{1/2} ≤ CP^{0.6}.

Let h ≥ 0 be continuous on ℝ/ℤ, and 0 < l ≤ ½. By (27.13), applied to −ω,

  (1/P)Σ_{j<P}(1/(2l))∫\_{−l}^{l}h(x+ξ+jω)dξ = ∫₀¹h(y)W(y)dy with |W−1| ≤ CP^{−0.4}/l,  (27.14)

because 2lP·W(y) is the number of all j < P with y−jω ∈ [x−l,x+l].

*(2) Almost invariance.* 𝖠_N(z+ω) = 𝖠(z+Nω)𝖠_N(z)𝖠(z)^{−1} and ‖𝖠^{−1}‖ = ‖𝖠‖ give |u_N(z+jω)−u_N(z)| ≤ 2C₁j/N. Let P = ⌈N^{1/2}⌉ and r₁ = N^{−0.1}.

*(3) Upper bound: u_N(z) ≤ 𝖫_N+CN^{−0.1} for |Im z| ≤ r₁.* u_N is subharmonic. For |y| ≤ ρ₀ let 𝖫_N(y) = ∫₀¹u_N(x+iy)dx. This is a convex function of y (it is a subharmonic function of x+iy that does not depend on x), and 0 ≤ 𝖫_N(y) ≤ C₁. So 𝖫_N(y) ≤ 𝖫_N(0)+C₁|y|/ρ₀ = 𝖫_N+C₁|y|/ρ₀. By (2) and the mean value property on discs of radius r₁, with l(υ) = (r₁²−υ²)^{1/2},

  u_N(z) ≤ 2C₁P/N+(1/P)Σ_{j<P}(1/(πr₁²))∫\_{−r₁}^{r₁}∫\_{−l(υ)}^{l(υ)}u_N(z+ξ+iυ+jω)dξdυ.

By (27.14) the average over j of the inner integral is ≤ 2l(υ)𝖫_N(Im z+υ)+CP^{−0.4}. So u_N(z) ≤ sup_{|y|≤2r₁}𝖫_N(y)+C(P/N+P^{−0.4}/r₁) ≤ 𝖫_N+CN^{−0.1}. For real z this is (i).

*(4) Lower bound in the mean.* By (2) and (27.14) the mean value of u_N over any arc of length r₁/4 is ≥ 𝖫_N−C(P^{−0.4}/r₁+P/N) ≥ 𝖫_N−CN^{−0.1}. So every arc of this length contains a point x₁ with u_N(x₁) ≥ 𝖫_N−CN^{−0.1}.

*(5) Lemma 6.1.* Let x₀ ∈ [0,1], and let x₁ ∈ [x₀−r₁/8,x₀+r₁/8] be as in (4). Choose an entry A(z) of the matrix 𝖠_N(z) with |A(x₁)| ≥ ½‖𝖠_N(x₁)‖, and let f(z) = e^{−N𝖫_N}A(x₀+r₁z). By (3) |f| ≤ exp(CN^{0.9}) in D(0,1), and |f(z₁)| ≥ ½exp(−CN^{0.9}) at z₁ = (x₁−x₀)/r₁, |z₁| ≤ 1/8. By Lemma 6.1 with Ξ = CN^{0.9} and K = N^{0.05} we get |A(x)| ≥ exp(N𝖫_N−CN^{0.95}) for |x−x₀| ≤ r₁/8 outside a set of measure ≤ 2r₁e^{−K}. At most 4/r₁+1 such intervals cover [0,1]. ∎

**27.7 First scales for kind (II), |𝗊| ≥ q₀.** Let (E,β) be of kind (II) as in 27.5, |𝗊| ≥ q₀, and suppose

  𝖫_ω(s,η′) ≥ γ₀.  (27.15)

From now on C, c may also depend on γ₀. Put γ_\* = min{γ₃,γ₀/8}, G₀ = C₁+1.

**Lemma 27.7 (one step on the chain).** Let M ≥ C. There is an integer K = K(ω,s,η′,𝔣,M) with cM ≤ K ≤ M/40, such that for all t ∈ [0,1] outside a set of measure ≤ CMe^{−cM^{0.05}} the following holds: for every site y ∈ 𝖢 whose index is ≤ 2M in modulus there is a real function u_y with

  supp u_y ⊂ 𝖢∩Q_{K+1}(y), ‖u_y‖ ≤ Ce^{4C₁K}, H̃^∞\_tu_y = δ_y+r_y, supp r_y ⊂ 𝖢∩Q_{K+2}(y), Σ_z|r_y(z)| ≤ Ce^{−γ₀K/6}.

(K and the exceptional set of t depend on ω, s, η′, 𝔣 and M.)

Proof. *(1) Choice of K.* Let Λ(N) = N𝖫_N. By 27.6 and (27.15) γ₀N ≤ Λ(N) ≤ C₁N for all N. Let i₀ be the smallest integer with 2^{i₀} ≥ 2C₁/γ₀, and K₀ = ⌊M/(20·2^{i₀})⌋ ≥ 1. *There is i ∈ {0,…,i₀−1} such that for K = 2^iK₀*

  Λ(2K)−Λ(K) ≥ γ₀K/5.  (27.16)

Otherwise summation over i gives Λ(2^{i₀}K₀) < Λ(K₀)+γ₀2^{i₀}K₀/5 ≤ C₁K₀+γ₀2^{i₀}K₀/5 ≤ 0.7γ₀2^{i₀}K₀, in contradiction to Λ(2^{i₀}K₀) ≥ γ₀2^{i₀}K₀. For this K we have K₀ ≤ K ≤ 2^{i₀−1}K₀ ≤ M/40 and K ≥ cM.

*(2) The two sides of an index n₀.* Let 𝖯 = 𝖠_K(x_{n₀+1}) = 𝖠(x_{n₀+K})⋯𝖠(x_{n₀+1}) and 𝖱 = 𝖠_K(x_{n₀−K+1}) = 𝖠(x_{n₀})⋯𝖠(x_{n₀−K+1}). So 𝖯𝖱 = 𝖠_{2K}(x_{n₀−K+1}). By Lemma 27.6, for t outside a set of measure ≤ (4M+1)·10exp(−(2K)^{0.05}) we have for all |n₀| ≤ 2M

  ‖𝖯‖, ‖𝖱‖ ≤ exp(Λ(K)+CK^{0.9}), ‖𝖯𝖱‖ ≥ exp(Λ(2K)−CK^{0.95}).  (27.17)

By (27.16) and K ≥ cM, for M ≥ C: ‖𝖯‖+‖𝖱‖ ≤ ½‖𝖯𝖱‖ and max(‖𝖯‖,‖𝖱‖)/‖𝖯𝖱‖ ≤ e^{−γ₀K/6}.

Let 𝖾₊ be a unit vector with |𝖯𝖾₊| = ‖𝖯‖^{−1}, and let 𝖾₋ = 𝖱𝖾/‖𝖱‖, where 𝖾 is a unit vector with |𝖱𝖾| = ‖𝖱‖; so |𝖱^{−1}𝖾₋| = ‖𝖱‖^{−1}. (All matrices are in SL(2,ℝ), their singular values are ‖·‖ and ‖·‖^{−1}.) Let ϑ be the angle between 𝖾₊ and 𝖾₋. Then |𝖯𝖾₋| ≤ ‖𝖯‖|sinϑ|+‖𝖯‖^{−1}. If 𝖾′ is a unit vector orthogonal to 𝖾, then |𝖱𝖾′| = ‖𝖱‖^{−1}. So ‖𝖯𝖱‖ ≤ |𝖯𝖱𝖾|+|𝖯𝖱𝖾′| ≤ ‖𝖱‖‖𝖯‖|sinϑ|+‖𝖱‖+‖𝖯‖, hence

  |sinϑ| ≥ ‖𝖯𝖱‖/(2‖𝖯‖‖𝖱‖).  (27.18)

*(3) The function u_y.* Let y be one of the sites d_{n₀}, p_{n₀}, q_{n₀}, and F = δ_y in Lemma 27.5. Then F₁(n) = F₂(n) = 0 for n ≠ n₀, and Z := Z_{n₀} in (27.12) satisfies |Z| ≤ C. By (27.18) there are numbers α₊, α₋ with Z = α₊𝖾₊−α₋𝖾₋ and |α_±| ≤ |Z|/|sinϑ|. Put

  X_{n₀+1} = α₊𝖾₊, X_{n+1} = 𝖠(x_n)X_n for n₀+1 ≤ n ≤ n₀+K; X_{n₀} = 𝖠(x_{n₀})^{−1}α₋𝖾₋, X_n = 𝖠(x_n)^{−1}X_{n+1} for n₀−K+1 ≤ n < n₀.

So X_{n+1} = 𝖠(x_n)X_n+Z_n for n₀−K+1 ≤ n ≤ n₀+K, and at the two ends, by (27.18),

  |X_{n₀+K+1}| = |α₊||𝖯𝖾₊| ≤ 2|Z|‖𝖱‖/‖𝖯𝖱‖ ≤ Ce^{−γ₀K/6}, |X_{n₀−K+1}| = |α₋||𝖱^{−1}𝖾₋| ≤ 2|Z|‖𝖯‖/‖𝖯𝖱‖ ≤ Ce^{−γ₀K/6}.  (27.19)

All |X_n| are ≤ e^{C₁K}|α_±| ≤ Ce^{3C₁K}, since |sinϑ|^{−1} ≤ 2‖𝖯‖‖𝖱‖ ≤ 2e^{2C₁K}. Let (a_n,J_{n−1})^⊤ = X_n for n₀−K+1 ≤ n ≤ n₀+K+1, and let all other a_n, J_n be 0; so a_n ≠ 0 only for n₀−K+1 ≤ n ≤ n₀+K+1, and J_n ≠ 0 only for n₀−K ≤ n ≤ n₀+K. Then e₁(n) = e₂(n) = 0 in (27.11), except for n = n₀−K and n = n₀+K+1, where |e₁(n)|, |e₂(n)| ≤ C(|X_{n₀−K+1}|+|X_{n₀+K+1}|). Let u_y be the function u of (27.11). By Lemma 27.5 it has the required properties; the sites with the indices n₀−K, …, n₀+K+1 that occur are in Q_{K+2}(y), and those where u_y ≠ 0 are in Q_{K+1}(y). ∎

[Added after the audit: `AUDIT-WINDOW-A.md`, Section 5, contains a second proof of this lemma. It uses (27.16) and (27.17), but no angle and no singular vectors.]

**Lemma 27.8.** There is M₅ = M₅(v,R,m,c₀,δ₀,ϵ,γ₀), and for every M^\* ≥ M₅ there is λ(M^\*), depending on the same quantities and on M^\*, such that for λ ≥ λ(M^\*) and all pairs of kind (II) with (27.15), |𝗊| ≥ q₀, the statement (L\*)\_M holds for all integers M with M₅ ≤ M ≤ M^\* (with γ_\* = min{γ₃,γ₀/8}, G₀ = C₁+1).

Proof. Let n be a strip site at scale M.

*Isolated sites: n ∉ 𝖢.* This is as in the proof of Lemma 27.4.

*Sites of the chain.* We may assume that n has the index 0. Take K and the functions u_y, r_y from Lemma 27.7, for t outside a set of measure ≤ CMe^{−cM^{0.05}} ≤ e^{−M^σ}. Let R₀ = δ_n, g₀ = 0 and

  g_{i+1} = g_i+Σ_yR_i(y)u_y, R_{i+1} = −Σ_yR_i(y)r_y (sums over 𝖢).

By induction H̃^∞\_tg_i = δ_n−R_i, supp R_i and supp g_i are in 𝖢∩Q_{i(K+2)}(n), and Σ_z|R_i(z)| ≤ (Ce^{−γ₀K/6})^i. Let i = ⌊M/(K+2)⌋. Then Ki ≥ KM/(K+2)−K ≥ 0.95M for M ≥ C (note K ≤ M/40), and i ≤ M/K ≤ C; so ‖H̃^∞\_tg_i−δ_n‖ ≤ C^ie^{−0.95γ₀M/6} ≤ ¼e^{−γ₀M/8} ≤ ¼e^{−γ_\*M}. Moreover ‖g_i‖ ≤ Σ_{j<i}(Ce^{−γ₀K/6})^jCe^{4C₁K} ≤ Ce^{C₁M/10} ≤ ¼e^{G₀M}, and supp g_i ⊂ Q_M(n). (The indices of all sites y that occur are ≤ M+1 ≤ 2M in modulus.)

*Perturbation.* In both cases the hypothesis of the second statement in Lemma 27.1(i) is satisfied for (H̃^∞\_t,0). By (27.9) n is M-good\* for (H̃_t,0), if Cλ^{−1} ≤ ¼e^{−(γ_\*+G₀)M}. For M ≤ M^\* this is true if λ ≥ λ(M^\*) := 4Ce^{(γ₃+G₀)M^\*}. ∎

*Choice of λ₀.* Let M₄^{II} be the number M₄ of Proposition 27.2 for γ_\* = min{γ₃,γ₀/8}, G₀ = C₁+1 and the constant C_V of kind (II) with S = C₀, enlarged so that M₄^{II} ≥ M₅. Let λ₀ = max{λ^{III}, λ((M₄^{II})^{2/ε})}, with λ(·) from Lemma 27.8. It depends only on v, R, m, c₀, δ₀, ϵ, γ₀. By Lemma 27.8 and Proposition 27.2

  *(L\*)\_M holds for all M ≥ M₄^{II}, λ ≥ λ₀, ω ∈ Ω′, and all pairs of kind (II) with S = C₀, |𝗊| ≥ q₀ and (27.15) (γ_\* = min{γ₃,γ₀/8}, G₀ = C₁+1).*  (27.20)

**27.8 Proof of Theorem 12.** We use the reduction and the normalization of 27.2, with C₀, q₀ and λ₀ from 27.4, 27.5 and 27.7, where λ₀ is also so large that C₀λ₀^{−2} ≤ δ₀/8. Fix λ ≥ λ₀, η, f and θ₁, and let H_ω be the operator H_{ω,θ} divided by λ, θ = (θ₁,θ₁+φ). For ω ∈ Ω′ let

  𝔄^{I} = {E : |E−𝔣₀| ≤ δ₀/2, 𝖰(E) ≥ C₀λ^{−2}},

  𝔄^{II}\_ω = {E : 𝖰(E) ≤ C₀λ^{−2}, 𝖫_ω(λ²(E−𝔣₀),λ²η) ≥ γ₀} if |𝗊| ≥ q₀, 𝔄^{II}\_ω = ∅ otherwise,

  𝔄^{III} = {E : ϵλ^{−2} ≤ 𝖰(E) ≤ C₀λ^{−2}} if |𝗊| ≤ q₀, 𝔄^{III} = ∅ otherwise.

In the normalized energies 𝔚_ω is contained in the union of the three sets. We treat them one after the other; let 𝔄_ω be one of them. For E ∈ 𝔄^{I} let β(E) be the number β in {2^{i/2} : i = 0,1,2,…} with ½𝖰(E) < β^{−2} ≤ 𝖰(E); for E ∈ 𝔄^{II}\_ω and E ∈ 𝔄^{III} let β(E) = λ. In all cases 1 ≤ β(E) ≤ λ. By (27.8), (27.20) and (27.10) (L\*)\_M holds for all ω ∈ Ω′, E ∈ 𝔄_ω, for the pair (E,β(E)) and all M ≥ M₄ := max{M₄^{I},M₄^{II},M₄^{III}}, with the numbers γ_\*, G₀ of the case in question. In this subsection "N large" may depend on λ, η, f and all constants above, but not on ω ∈ Ω′ and E.

*(1) Elimination of the energy.* Let 𝖶 = N^{100}, M = ⌈(log𝖶)^{C₄}⌉, M₀ = ⌈M^{6ε}⌉, M̃ = ⌈M₀^{2/σ}⌉, l₀ = ⌈M^{c₃}⌉ be as in 11.1 and let Ĥ^{(N′)}\_ω be as in 26.8(1): the restriction of H_ω to ℓ²(Q_{N′}(0)) with v replaced by the trigonometric polynomial v^{[N]} of 22.2. Let 𝐁_N be the set of all ω ∈ Ω′ for which there are an integer N′ ∈ [N/2,N], an eigenvalue E′ of Ĥ^{(N′)}\_ω, an energy E ∈ 𝔄_ω with |E−E′| ≤ 1/𝖶, and a site x with 𝖶/4 ≤ |x| ≤ 4𝖶, such that x is not M-good\* for (B_β(H_ω−E′)B_β,0), β = β(E). *For N large 𝐁_N has outer measure ≤ N^{−2}.*

Let 𝒵_N be the set of Step 1 in 22.2, |𝒵_N| ≤ N^{−92}. For 0 ≤ l < 𝖶 let I_l = [l/𝖶,(l+1)/𝖶]. If I_l is not contained in 𝒵_N, then for every N′ ∈ [N/2,N] the eigenvalues of Ĥ^{(N′)}\_ω for ω ∈ I_l are at most (2N+1)² functions 𝖤₁ < 𝖤₂ < …; they are holomorphic and bounded by C in the discs with radius 8/𝖶 about the points of I_l∖𝒵_N, real on ℝ, and on the real points of these discs they have the Lipschitz constant CN. For given N′, i, x and β let 𝐁(l;N′,i,x,β) be the set of all ω ∈ (I_l∩Ω′)∖𝒵_N for which the condition in the definition of 𝐁_N holds with these N′ and x, with E′ = 𝖤_i(ω), and with some E ∈ 𝔄_ω, β(E) = β. *If this set is not empty, choose a point ω₀ in it*, let E₀′ = 𝖤_i(ω₀), and let E₀ ∈ 𝔄_{ω₀} be a corresponding energy, |E₀−E₀′| ≤ 1/𝖶, β(E₀) = β. We claim: for N large

  |{ω ∈ I_l : x is not M-good\* for (B_β(H_ω−𝖤_i(ω))B_β,0)}| ≤ 𝖶^{−1}exp(−(log𝖶)³).  (27.21)

Since 𝐁(l;N′,i,x,β) is contained in the set on the left, and there are at most C(λ)N·N²·𝖶² possible (N′,i,x,β), summation over these and over l gives the outer measure ≤ |𝒵_N|+C(λ)N³𝖶²exp(−(log𝖶)³) ≤ N^{−2} of 𝐁_N.

Proof of (27.21). This is Step 2 in 11.1. Write ω = ω₀+s/𝖶, |s| ≤ 1, H̃(s) = B_β(H_{ω₀+s/𝖶}−𝖤_i(ω₀+s/𝖶))B_β, e = x/𝖶, so ¼ ≤ max|e_i| ≤ 4. If |x₁−x₂| ≤ 3M (Case A), let H̃^{fr}(s) = H̃_t^{E₀,β} for the frequency ω₀, with t = θ₁+se₁; here 1/5 ≤ |e₁| ≤ 5. If |x₁−x₂| > 3M (Case B), let H̃^{fr}(s) = H_{ω₀,θ+se,0}−E₀; in this case B_β = 1 and U = 0 on Q_{M+M̃+1}(x). As in 11.1 the potentials of H̃(s) and H̃^{fr}(s) differ on Q_{M+M̃}(x) by at most λ²(CM/𝖶+CN/𝖶+1/𝖶) ≤ 𝖶^{−1/2}, and 𝖶^{−1/2} ≤ ¼exp(−γ\*\_{M′}M′−G₀M′) for M′ ∈ {M₀,M̃}, because M̃ ≤ C(log𝖶)^{1/2}. So by Lemma 27.1(i) a site n ∈ Q_M(x) that is fairly M′-good\* for (H̃^{fr}(s),0) is weakly M′-good\* for (H̃(s),0).

Since ω₀ ∈ Ω′ and E₀ ∈ 𝔄_{ω₀}, (L\*)\_{M₀} and (L\*)\_{M̃} hold for ω₀ and (E₀,β), and |E₀| ≥ δ₀/4. We verify the assumptions of Lemma 20.5 (Lemma 27.1(ii)) for H̃(s) with the energy 0, I = [−1,1], ρ₁ = ρ₀/10, and S = Q_L(y) ⊂ Q_M(x), l₀ ≤ L ≤ M. The potential of H̃(s) is holomorphic in D(s₀,ρ₁), s₀ ∈ I, and bounded by a constant that depends on λ, as in 22.2. (W1) with 𝔪 = L^{4/5}: for every s at most L^{4/5} sites of S are not fairly M₀-good\* for (H̃^{fr}(s),0); in Case A this is Lemma 27.1(iv) for the strip sites (at scale M₀), and Lemma 27.1(iii) with (25.5) for the free sites; in Case B it is Lemma 27.1(iii). (W2): the set of all s ∈ I for which some n ∈ Q_M(x) is not M̃-good\* for (H̃^{fr}(s),0) has measure ≤ CM²e^{−M̃^σ} < e^{−4(G₀+1)M₀}; for the strip sites in Case A this is (L\*)\_{M̃}, since s ↦ θ₁+se₁ has a derivative of modulus ≥ 1/5 and covers ℝ/ℤ at most 12 times; for all other sites use the first statement of Lemma 27.1(iii) on the lines with the directions (e₁,e₁) or e, for s ∈ [−1,0] and for s ∈ [0,1]. As in the proof of Proposition 27.2 (with M in place of N) Lemmas 20.5 and 6.3 show that x is M-good\* for (H̃(s),0) for all s ∈ I outside a set of measure ≤ e^{−M^σ} ≤ exp(−(log𝖶)³). This is (27.21).

*(2) Decay.* Let ω ∈ Ω′ belong to only finitely many of the sets 𝐁_N, let E ∈ 𝔄_ω, and let ψ ≢ 0 be a polynomially bounded solution of H_ωψ = Eψ. *Then |ψ(x)| ≤ C_ψe^{−γ_\*|x|/20}.*

This is 25.8(2); here "N large" may depend also on ω, E and ψ. Let β = β(E), H̃ = B_β(H_ω−E)B_β and w = B_β^{−1}ψ. Then H̃w = 0 and |w| ≤ |ψ| ≤ λ|w|. Let M_♯ = ⌈N^{6ε}⌉. By Lemma 27.1(iii), (iv) and (25.5) at most N^{4/5} sites of Q_N(0) are not fairly M_♯-good\* for (H̃,0). So as in 11.2 there is N′ ∈ [N/2,N] such that all sites n with ||n|−N′| ≤ 5M_♯ are fairly M_♯-good\*, and four applications of (5.2) to w give |ψ(n)| ≤ e^{−1.5γ_\*M_♯} for |n| ∈ {N′,N′+1}. Hence the restriction of H_ω to Q_{N′}(0) has an eigenvalue E″ with |E″−E| ≤ e^{−γ_\*M_♯}, and Ĥ^{(N′)}\_ω has an eigenvalue E′ with |E′−E| ≤ e^{−γ_\*M_♯}+e^{−M²} ≤ 1/𝖶. As ω ∉ 𝐁_N for N large, all x with 𝖶/4 ≤ |x| ≤ 4𝖶 are M-good\* for (B_β(H_ω−E′)B_β,0). Since λ²|E′−E| ≤ ¼e^{−γ\*\_MM−G₀M} for N large, they are weakly M-good\* for (H̃,0), by Lemma 27.1(i). Now (5.2), applied ⌊𝖶/(4(M+1))⌋ times to w, gives |ψ(x)| ≤ λ|w(x)| ≤ e^{−γ_\*𝖶/10} ≤ e^{−γ_\*|x|/20} for 𝖶/2 ≤ |x| ≤ 2𝖶. These annuli cover all large |x|.

*(3) Conclusion.* By (1) and the Borel–Cantelli lemma (which holds for outer measures) almost every ω ∈ Ω′ belongs to only finitely many of the sets 𝐁_N, in each of the three cases. For such ω every polynomially bounded solution with E ∈ 𝔄^{I}∪𝔄^{II}\_ω∪𝔄^{III} decays exponentially by (2), with γ_\*/20 = 1/400 for 𝔄^{I} and 𝔄^{III}, and γ_\*/20 = min{1/400,γ₀/160} for 𝔄^{II}\_ω. So these E are eigenvalues, and there are at most countably many of them. By 11.4 the restriction of the measure ν (of H_ω) to the Borel set 𝔄^{I}∪𝔄^{II}\_ω∪𝔄^{III} is carried by this countable set. So the range of the spectral projection of H_ω for this set, and for its subset 𝔚_ω, is spanned by eigenfunctions. ∎

(In (1) the positivity of the exponent is used only at the frequency ω₀ and for the energy E₀, and ω₀ is chosen in the bad set itself. So it is not necessary to know how 𝖫_ω depends on ω and on the energy. By Lemma 27.7 all constants depend on 𝖫_ω only through the lower bound γ₀.)

**27.9 Proof of Theorem 13 and of the corollaries.** *Herman's bound.* Let v be a trigonometric polynomial as in Theorem 13, ω ∈ DC(c₀), w(x) = v(x+ω)−v(x). As v is real, |v̂_{−d}| = |v̂_d|, and the coefficient of e^{−2πidx} in w has the modulus |v̂_d||e^{−2πidω}−1| = 2|v̂_d||sinπdω|. Since 𝖽₊ = w+const, 𝖽₋ = −w+const, the lowest frequency in 𝗉 = 𝖽₊𝖽₋/𝗊 is −2d, and the modulus of its coefficient is

  4|v̂_d|²sin²(πdω)/|𝗊| = 1/(λ𝗋_ω).

*(i) η = 0, s ≠ 0.* Then e^{4πidx}𝖠(x) is a polynomial 𝒫(z) in z = e^{2πix} with 𝒫(0) = [[sρ,ρ],[0,0]], |ρ| = 1/(λ𝗋_ω). The function log‖𝒫(e^{2πi(N−1)ω}z)⋯𝒫(z)‖ is subharmonic in z; so its mean value over |z| = 1, which is ∫₀¹log‖𝖠_N(x)‖dx, is at least its value at z = 0, that is log‖𝒫(0)^N‖ ≥ N·log|sρ|. Hence 𝖫_ω(s,0) ≥ log(|s|/(λ𝗋_ω)).

*(ii) η′ ≠ 0.* Then the lowest frequency in 𝗌𝗉 is −3d, with a coefficient of modulus 2πd|v̂_d||η′|/(λ𝗋_ω), and the other entries of 𝖠 contain only higher frequencies. As in (i), 𝖫_ω(s,η′) ≥ log(2πd|v̂_d||η′|/(λ𝗋_ω)) for all real s.

*Theorem 13(a), (b).* Take γ₀ = log(1+ϵ) in Theorem 12. If |f″(k)| ≤ q₀λ, then all energies in (a) and (b) satisfy (III). Let |f″(k)| ≥ q₀λ, and s = λ(E−f(k)), η′ = λ²η in the original energies. If η = 0 and |E−f(k)| ≥ (1+ϵ)𝗋_ω, then 𝖫_ω(s,0) ≥ γ₀ by (i). If |η| ≥ (1+ϵ)𝗋_ω/(2πd|v̂_d|λ), then 𝖫_ω(s,λ²η) ≥ γ₀ for all s by (ii). So the energies in (a) and (b) belong to 𝔚_ω, and Theorem 12 applies.

*Theorem 13(c).* Let 𝔣_{±1}−𝔣₀ ≥ 2+δ₀. As |v| ≤ 1, 𝖽_± ≥ δ₀, so 𝗊 ≥ 2δ₀, and 1/𝗉 = 1/𝖽₊+1/𝖽₋ gives 𝗉 ≥ δ₀/2 for all x. If 𝔣_{±1}−𝔣₀ ≤ −(2+δ₀), then 𝖽_± ≤ −δ₀, 𝗊 ≤ −2δ₀ and 𝗉 ≤ −δ₀/2. In both cases |f″(k)| = |f(k+1)+f(k−1)−2f(k)| ≥ 4λ ≥ q₀λ. Let s = λ(E−f(k)), so |s| ≥ ϵ.

First let (E−f(k))f″(k) > 0. Then s has the sign of 𝗊 and of 𝗉(x), and *𝖫_ω(s,0) ≥ ½log(1+(2ϵδ₀)^{1/2})*: Let s, 𝗉 > 0, and let (a_{n+1},J_n)^⊤ = 𝖠(x_n)(a_n,J_{n−1})^⊤ with a₀ = J_{−1} = 1. Then J_n = J_{n−1}+sa_n and a_{n+1} = a_n+𝗉(x_n)J_n, so all these numbers are positive, and

  a_{n+1}J_n = a_nJ_{n−1}+sa_n²+𝗉(x_n)J_n² ≥ a_nJ_{n−1}+2(s𝗉(x_n))^{1/2}a_nJ_n ≥ (1+(2ϵδ₀)^{1/2})a_nJ_{n−1}.

Hence ‖𝖠_N(x)‖² ≥ ½(a_N²+J_{N−1}²) ≥ a_NJ_{N−1} ≥ (1+(2ϵδ₀)^{1/2})^N for every x. If s, 𝗉 < 0, replace J_n by −J_n.

Now let (E−f(k))f″(k) < 0 and |s| ≥ 8(1+ϵ)/δ₀. Then s𝗉(x) ≤ −4(1+ϵ), so 2+s𝗉(x) ≤ −2−4ϵ for all x. For the solution of (27.2) with J_{−1} = 0, J₀ = 1, that is a₀ = 1/s, we get by induction |J_{n+1}| ≥ (2+4ϵ)|J_n|−|J_{n−1}| ≥ (1+4ϵ)|J_n|. So ‖𝖠_N(x)‖ ≥ |s||J_{N−1}| ≥ |s|(1+4ϵ)^{N−1}, and 𝖫_ω(s,0) ≥ log(1+4ϵ).

So all energies in (c) belong to 𝔚_ω for a number γ₀ ∈ (0,1] that depends only on ϵ and δ₀, and Theorem 12 applies. ∎

*Corollary 14.* (a) For |E−f(k)| ≤ δ₀λ/2 this is Theorem 13(a), (b) with d = 1, |v̂₁| = ½. The energies with |E−f(k)| ≥ δ₀λ/2 are contained in the set 𝔄 of Corollary 7 with α = ½, if λ is large, and the set of frequencies there is the same. (Here |k| ≤ R, since f(k) ≠ 0. So λ₀ does not depend on k.) (b) Choose c₀ such that |[0,1]∖Ω′(½+η,c₀)| ≤ ε₀/2 for all η, and let Ω be the intersection of Ω′(½+η,c₀) with the set Ω of Corollary 10 for α = ½ and ε₀/2 in place of ε₀. (If |k| > R, then f(k) = 0 and there is nothing to prove; so λ₀ can be taken as the maximum over |k| ≤ R.) For |E−f(k)| ≤ δ₀λ/2 use Theorem 12 with condition (I), and ϵ = γ₀ = 1; for the other energies use Corollary 10. ∎

*Corollary 15.* Since f(j) = 0 for large |j|, f(k) > 4+2λ; so |f(k)| ≥ δ₀λ with δ₀ = 1, and |f″(k)| ≥ 4λ. (a) is Proposition 8. For E ≥ f(k)+(1+ϵ)𝗋_ω (b) is Corollary 14(a); here 𝗋_ω ≥ |f″(k)|/λ² ≥ 4/λ > ϵ/λ. Let E ≤ f(k)−ϵ/λ. For the cosine |v(x+ω)−v(x)| ≤ 2|sinπω| ≤ 2−δ₁ with some δ₁ = δ₁(c₀) ∈ (0,1] for all ω ∈ DC(c₀), because ‖2ω‖\_𝕋 ≥ c₀2^{−τ}. So 𝖽_± ≤ 2−δ₁+(f(k±1)−f(k))/λ ≤ −δ₁, and the proof of Theorem 13(c) applies with δ₁ in place of δ₀. As f″(k) < 0, it gives the result for ϵ/λ ≤ f(k)−E ≤ λ/2, and for the smaller E we use Corollary 7 again. If f(j)−f(k) > 4+2λ for all j ≠ k, all signs change. ∎

**27.10 Absolutely continuous spectrum up to the threshold.** In this subsection v(x) = cos2πx. It is shown that the number 𝗋_ω in Theorem 13(a) is optimal, and that both types of spectrum occur in one operator, on the two sides of the distance 𝗋_ω from f(k). The method is that of [P412], Section 3; the new points are that for large λ the elimination of the sites outside of the line is a convergent expansion, and that the limit cocycle is reducible up to the critical coupling, by the theorem of Avila and Jitomirskaya. [AJ] stands for A. Avila, S. Jitomirskaya, *Almost localization and almost reducibility*, J. Eur. Math. Soc. 12 (2010), 93–131, with the numbering of arXiv:0805.1761v1.

*Assumptions.* ω is a fixed Diophantine number, that is, ‖jω‖\_𝕋 ≥ γ|j|^{−τ′} for all j ≠ 0, with some γ, τ′ > 0; k ∈ ℤ, and 𝔣: ℤ → ℝ is a fixed bounded function such that for some b ≠ 0 and g₀ > 0

  𝔣(k+1) = 𝔣(k−1) = 𝔣(k)−b, |𝔣(k+j)−𝔣(k)+v(x)−v(x−jω)| ≥ g₀ for all j ≠ 0 and x ∈ ℝ.  (27.22)

We take f = λ𝔣; so the numbers 𝔣_j in 27.1 are 𝔣(k+j). The second condition says that f(k) has at least the distance g₀λ from all values of the potential on the other lines n₁−n₂ = k+j. For j = ±1 it implies |b| > 2|sinπω|. An example is 𝔣 = uδ_k with |u| > 2; then b = u and g₀ = |u|−2. For s ∈ ℝ let

  μ(s) = s·sin²(πω)/(2b), e(s) = 2−s(b²−2sin²πω)/(2b),  (27.23)

and let Σ_μ be the spectrum of the almost Mathieu operator (H_{μ,y}g)\_n = g_{n+1}+g_{n−1}+2μcos(2π(y+2nω))g_n on ℓ²(ℤ) with the frequency 2ω; it does not depend on y. By (27.4) the effective equation on the line for the energy E is H_{μ(s),y}J = e(s)J, with s = λ(E−f(k)) and y = 2θ₁+ω, and |μ(s)| = |E−f(k)|/𝗋_ω. Here λ𝗋_ω = 2|b|/sin²πω does not depend on λ. Let

  𝒮_ω = {s ∈ ℝ : 0 < |μ(s)| < 1, e(s) ∈ Σ_{μ(s)}}.

**Theorem 16.** Let s_\* ∈ 𝒮_ω and δ > 0. There are λ₁ ≥ 1 and ϵ₁ > 0, depending on ω, 𝔣, s_\*, δ, such that for all λ ≥ λ₁, all η with |η| ≤ ϵ₁λ^{−2} and every θ₁ ∈ ℝ the operator H_{ω,θ} with θ = (θ₁,θ₁+½+kω+η) and f = λ𝔣 has non-trivial absolutely continuous spectrum in the interval (f(k)+(s_\*−δ)/λ, f(k)+(s_\*+δ)/λ).

(For given δ the numbers λ₁ and ϵ₁ can be chosen independently of s_\*: the set 𝒮_ω is bounded and does not depend on λ, so there are finitely many s_i ∈ 𝒮_ω such that every s ∈ 𝒮_ω has a distance < δ/2 from one of them; take the numbers for these s_i and δ/2.) By Lemma 27.11(iii) 𝒮_ω contains numbers arbitrarily close to 0, so it is not empty. Hence the orders λ^{−1} and λ^{−2} in condition (I) of Theorem 12 cannot be improved, even for one fixed frequency. [Let 𝔣(0) = 3, 𝔣(j) = 0 for j ≠ 0, and k = 0. Suppose that (I) could be replaced by |E−f(k)| ≥ g(λ)/λ or |η| ≥ g(λ)/λ², with g > 0 and g(λ) → 0. Let λ_j → ∞ and fix θ₁. For the first alternative let η = 0 and take ω ∈ DC(c₀) outside of the null sets that belong to the λ_j. For the second one let η_j = g(λ_j)λ_j^{−2}. Since |[0,1]∖Ω′(½+η_j,c₀)| ≤ Cc₀, there is for small c₀ an ω outside of these null sets that belongs to Ω′(½+η_j,c₀) for infinitely many j. In both cases Theorem 16 for this ω is a contradiction for large j.]

**Theorem 17 (both types of spectrum, on the two sides of 𝗋_ω).** Let 0 < κ < 1 and 0 < ϵ < 1. There are numbers u ∈ (2,3), Λ ≥ 1 and c_\* > 0 with the following property. Let λ ≥ Λ, f(0) = uλ, f(j) = 0 for j ≠ 0, and θ = (θ₁,θ₁+½); so 𝗋_ω = 2u/(λsin²πω). For every θ₁ ∈ ℝ there is a set Ω_{λ,θ₁} ⊂ (0,1) with outer measure ≥ c_\* such that for all ω ∈ Ω_{λ,θ₁}:

(a) H_{ω,θ} has non-trivial absolutely continuous spectrum in (f(0)+κ𝗋_ω, f(0)+𝗋_ω);

(b) the spectrum of H_{ω,θ} in [f(0)+(1+ϵ)𝗋_ω, f(0)+λ/2] is pure point, with exponentially decaying eigenfunctions, and the spectral subspace for this interval is infinite-dimensional.

So in Theorem 13(a) the factor 1+ϵ cannot be replaced by a number < 1. (Theorem 16 holds for every Diophantine ω, but only for λ ≥ λ₁(ω), and Theorem 13 holds for almost every ω. This is the reason why Theorem 17 is formulated with a set of frequencies, which may depend on λ.)

*(1) Reduction to the line.* Let t = θ₁ and x_n = t+nω. We write the points of ℤ² as (n₁,n₂) = (n,m−k); so n₁−n₂−k = n−m and θ₂+n₂ω = x_m+½+η. Conjugation with the multiplication by (−1)^m transforms H_{ω,θ} into H′ = Δ′+V_t,

  (Δ′A)(n,m) = A(n+1,m)+A(n−1,m)−A(n,m+1)−A(n,m−1), V_t(n,m) = λ(v(x_n)−v(x_m+η)+𝔣(k+n−m)).  (27.24)

For r > 0 let 𝕋_r = {x ∈ ℂ : |Im x| < r} and ‖F‖\_r = sup_{𝕋_r}|F|; functions of x have period 1. Fix S₀ ≥ 1. In (1) and (2) let s ∈ ℂ, |s| ≤ S₀, |η| ≤ λ^{−2}, E = f(k)+s/λ, and let C ≥ 1 and r ∈ (0,1] be constants that depend only on ω, 𝔣 and S₀; we always assume λ ≥ C. Moreover we admit t ∈ 𝕋_r in (27.24). Let G be the restriction of H′ to the functions on {(n,m) : n ≠ m} (continued by 0). By (27.22) we have |E−V_t(n,m)| ≥ g₀λ/2 for n ≠ m, if r is small and λ is large. As ‖Δ′‖ ≤ 4, the Neumann series gives

  |(E−G)^{−1}(y,y′)| ≤ (C/λ)^{1+|y−y′|₁}.  (27.25)

For a sequence h let (ιh)(n,n+1) = h_n, (ιh)(n+1,n) = −h_n and (ιh)(n,m) = 0 for |n−m| ≠ 1. Then (ι^\*R)\_n = R(n,n+1)−R(n+1,n). Let 𝖬 = λι^\*(E−G)^{−1}ι and (∇a)\_n = a_{n+1}−a_n. By (27.25) |𝖬_{n,n+j}| ≤ C(C/λ)^{2|j|} for j ≠ 0, and 𝖬_{n,n} = λ(E−V_t(n,n+1))^{−1}+λ(E−V_t(n+1,n))^{−1}+O(λ^{−2}). In the notation (27.1) E−V_t(n,n+1) = −λ𝖽₋(x_n)+O(λ^{−1}) and E−V_t(n+1,n) = −λ𝖽₊(x_n)+O(λ^{−1}). Since 𝖽₊+𝖽₋ = 𝗊, this gives 𝖬_{n,n} = −1/𝗉(x_n)+O(λ^{−2}). By (27.22) 𝗊 = −2b, and |𝗉| and |𝗉|^{−1} are bounded by C on 𝕋_r.

The shift (n,m) ↦ (n+1,m+1) replaces t by t+ω. So 𝖬_{n,n+j} = 𝖬_j(x_n) with functions 𝖬_j that are holomorphic in x ∈ 𝕋_r and s. The matrices of this form are a Banach algebra with the norm Σ_jλ^{|j|}‖𝖬_j‖\_r, and in this norm 𝖬 = −𝗉^{−1}(1+O(λ^{−1})). So 𝖭 = −𝖬^{−1} exists in this algebra, and

  𝖭_{n,n+j} = 𝖭_j(x_n), ‖𝖭₀−𝗉‖\_r ≤ C/λ, ‖𝖭_j‖\_r ≤ Cλ^{−1−|j|} for j ≠ 0.  (27.26)

𝖭 is a symmetric matrix, because Δ′ is symmetric. The functions 𝖭_j are holomorphic in x and s, and real for real x, s. Let 𝗌_λ(x) = s+λ²(v(x+η)−v(x)); then ‖𝗌_λ−s‖\_r ≤ Cλ²|η|.

**Lemma 27.9.** Let s and t be real, and let (a_n), (J_n) be bounded real or complex sequences with

  a_{n+1}−a_n = (𝖭J)\_n, J_n−J_{n−1} = 𝗌_λ(x_n)a_n for all n ∈ ℤ.  (27.27)

Let R = (E−G)^{−1}ι∇a, A(n,n) = a_n, and A(n,m) = R(n,m) for n ≠ m. Then |R(n,m)| ≤ C2^{−|n−m|}sup_j|a_j|, and H′A = EA at every point of ℤ².

*Proof.* The bound follows from (27.25), because the points (j,j+1) and (j+1,j) have at least the distance |n−m|−1 from (n,m). For n ≠ m the equation H′A = EA is (E−G)R = ι∇a: the neighbours of (n,n+1) on the diagonal contribute a_{n+1}−a_n, those of (n+1,n) contribute a_n−a_{n+1}, and the points with |n−m| ≥ 2 have no neighbours on the diagonal. At (n,n) the equation is (ι^\*R)\_{n−1}−(ι^\*R)\_n = (E−V_t(n,n))a_n = λ^{−1}𝗌_λ(x_n)a_n. Now ι^\*R = λ^{−1}𝖬∇a = λ^{−1}𝖬𝖭J = −λ^{−1}J, so this is the second equation in (27.27). ∎

*(2) An exact cocycle.* For functions 𝗎, 𝗐 on 𝕋_r let

  𝖷(x) = [[1, 𝗌_λ(x+ω)], [0, 1]]·[[1, 0], [𝗎(x), 1+𝗐(x)]],  (27.28)

𝖷^{(j)}(x) = 𝖷(x+(j−1)ω)⋯𝖷(x) for j ≥ 1, 𝖷^{(0)} = 1, 𝖷^{(−j)}(x) = 𝖷^{(j)}(x−jω)^{−1}, and let row_j(x) be the first row of 𝖷^{(j)}(x). If Y_n = (J_n,a_n)^⊤ satisfies Y_{n+1} = 𝖷(x_n)Y_n for all n, then J_{n+j} = row_j(x_n)Y_n, a_{n+1}−a_n = 𝗎(x_n)J_n+𝗐(x_n)a_n and J_{n+1}−J_n = 𝗌_λ(x_{n+1})a_{n+1}. So (27.27) holds if

  (𝗎(x),𝗐(x)) = Σ_{j∈ℤ}𝖭_j(x)row_j(x).  (27.29)

**Lemma 27.10.** Let λ ≥ C. (i) Equation (27.29) has a solution (𝗎,𝗐) which is holomorphic in x ∈ 𝕋_r and in s, |s| < S₀, real for real x, s, with ‖𝗎−𝗉‖\_r+‖𝗐‖\_r ≤ C/λ. (ii) There is a function σ with the same properties, ‖σ‖\_r ≤ C/λ, and (1+σ(x+ω))det𝖷(x) = 1+σ(x).

*Proof.* (i) Consider the pairs of holomorphic functions with ‖𝗎−𝗉‖\_r ≤ 1 and ‖𝗐‖\_r ≤ ½. For them 𝖷 and 𝖷^{−1} are bounded on 𝕋_r by a constant C′, so |row_j| ≤ C′^{|j|}, and row₀ = (1,0). By (27.26) the right side of (27.29) differs from (𝗉,0) by at most C/λ+CΣ_{j≠0}λ^{−1−|j|}C′^{|j|} ≤ C/λ. If (𝗎,𝗐) is changed by an amount ε′, then row_j changes by at most C|j|C′^{|j|}ε′, and the right side of (27.29) by at most Cλ^{−2}ε′. So for large λ the right side of (27.29) defines a contraction of this set. Its fixed point is the uniform limit of the iteration that starts with (𝗉,0), so it is holomorphic in x and s and real for real x, s.

(ii) This is the argument of [P412], Lemma 14(ii). Let Y, Y′ be two solutions of Y_{n+1} = 𝖷(x_n)Y_n and j_n = J_na′\_n−J′\_na_n. By (27.27) j_{n+1} = J_na′\_{n+1}−J′\_na_{n+1}, so j_{n+1}−j_n = Σ_mh_{nm} with h_{nm} = 𝖭_{nm}(J_nJ′\_m−J′\_nJ_m), and h_{nm} = −h_{mn} because 𝖭 is symmetric. For S_n = Σ_{i≥n>m}h_{im} we get S_{n+1}−S_n = Σ_{i>n}h_{in}−Σ_{m<n}h_{nm} = −Σ_mh_{nm}. So j_n+S_n does not depend on n. Moreover J_iJ′\_m−J′\_iJ_m is j_n times the determinant of the matrix with the rows row_{i−n}(x_n), row_{m−n}(x_n). Hence S_n = σ(x_n)j_n with

  σ(x) = Σ_{i≥0>m}𝖭_{m−i}(x+iω)·det(row_i(x);row_m(x)), ‖σ‖\_r ≤ Σ_{i≥0>m}Cλ^{−1−(i−m)}(2C′)^{i−m} ≤ C/λ.

Since j_{n+1} = det𝖷(x_n)·j_n, and j₀ ≠ 0 is possible, the identity in (ii) follows for real x, and then on 𝕋_r. ∎

So 𝒜_s(x) = (1+σ(x+ω))^{1/2}𝖷(x)(1+σ(x))^{−1/2} has determinant 1. (λ is so large that ‖σ‖\_r ≤ ½, and the square root is the principal branch; so it is positive for real x and s.) It is holomorphic in s, and

  ‖𝒜_s−𝖡_s‖\_r ≤ C(λ^{−1}+λ²|η|), 𝖡_s(x) = [[1+s𝗉(x), s], [𝗉(x), 1]].  (27.30)

(𝖡_s is the cocycle 𝖠 from (27.1) for the vector (J_n,a_n)^⊤ in place of (a_{n+1},J_n)^⊤.)

*(3) The limit cocycle.* Let Rot_φ be the rotation of ℝ² by the angle 2πφ. For a continuous A: ℝ/ℤ → SL(2,ℝ) that is homotopic to a constant let ρ(A) ∈ ℝ/ℤ be the fibered rotation number of (x,y) ↦ (x+ω,A(x)y), measured in full turns; so ρ(Rot_φ) = φ. We use the following standard facts ([P412], 3.4, and [AJ], Section 2):

(R1) if ‖A(x)−Rot_φ‖ ≤ ϵ′ ≤ ½ for all x, then A is homotopic to a constant and ‖ρ(A)−φ‖\_𝕋 ≤ ϵ′/4; (R2) ρ is continuous with respect to uniform convergence; (R3) if B: ℝ/ℤ → SL(2,ℝ) is continuous with degree i, and A and A′(x) = B(x+ω)A(x)B(x)^{−1} are homotopic to constants, then ρ(A′) = ρ(A)+iω.

A real number φ is called Diophantine with respect to ω if there are γ′, τ′ > 0 with ‖2φ−jω‖\_𝕋 ≥ γ′(1+|j|)^{−τ′} for all j ∈ ℤ. This holds for almost every φ.

**Lemma 27.11.** (i) Let I be a closed interval on which 0 < |μ(s)| < 1. There is a monotone continuous function ϱ_∞: I → ℝ such that ϱ_∞(s) represents ρ(𝖡_s) for all s ∈ I. If s is an interior point of I and e(s) ∈ Σ_{μ(s)}, then ϱ_∞ is not constant in any neighbourhood of s. (ii) If 0 < |μ(s)| < 1 and ρ(𝖡_s) is Diophantine with respect to ω, then there are φ₀ ∈ ℝ and a real analytic Z₀: ℝ/ℤ → SL(2,ℝ) with Z₀(x+ω)𝖡_s(x)Z₀(x)^{−1} = Rot_{φ₀}. (iii) 𝒮_ω contains numbers arbitrarily close to 0. There is s₊ ∈ ℝ with e(s₊) ∈ Σ_{μ(s₊)} and |μ(s₊)| ≥ 2/(ϰ−4), where ϰ = b²/sin²πω > 4.

*Proof.* For s ≠ 0 let T_s = [[1,0],[1,−s]]. A multiplication of matrices gives T_s𝖡_s(x)T_s^{−1} = [[2+s𝗉(x),−1],[1,0]]. By (27.22) 𝖽₊ = −b+w and 𝖽₋ = −b−w with w(x) = v(x+ω)−v(x) = −2sin(πω)sin(2πx+πω). So 𝗉 = −(b²−w²)/(2b) and w² = 2sin²(πω)(1−cos(2π(2x+ω))), hence

  2+s𝗉(x) = e(s)−2μ(s)cos(2π(2x+ω)).  (27.31)

So T_s𝖡_s(x)T_s^{−1} = 𝖲_s(2x+ω), where 𝖲_s(y) = [[e(s)−2μ(s)cos2πy,−1],[1,0]] is the transfer matrix of H_{μ(s),y} for the energy e(s).

(i) As |b| > 2|sinπω| ≥ |w|, the sign of 𝗉 is that of −b. Let 𝐀 be the operator (𝐀g)\_n = g_{n+1}+g_{n−1}, and let 𝒦_x = |𝗉|^{−1/2}(2−𝐀)|𝗉|^{−1/2} on ℓ²(ℤ), where |𝗉| stands for the multiplication with |𝗉(x+nω)|. Then 𝒦_x ≥ 0, and by (27.31)

  H_{μ(s),2x+ω}−e(s) = 𝐀−2−s𝗉 = |𝗉|^{1/2}(|s|−𝒦_x)|𝗉|^{1/2} if sb > 0.  (27.32)

If sb < 0, then this operator is 𝐀−2−|s||𝗉| < 0, so e(s) ∉ Σ_{μ(s)}. Let sb > 0. Then e(s) ∈ Σ_{μ(s)} if and only if |s| is in the spectrum of 𝒦_x. Let 𝗄_L(s) be the number of eigenvalues > 0 of the restriction of H_{μ(s),2x+ω}−e(s) to [1,L]. By (27.32) and Sylvester's law of inertia it is the number of eigenvalues < |s| of the restriction of 𝒦_x to [1,L]; so it is a non-decreasing function of |s|. The limit 𝗄(s) = lim_LL^{−1}𝗄_L(s) exists and is equal to 1−N(e(s)) (this is well known), where N is the (continuous) integrated density of states of H_{μ(s),·}, and N(e(s)) = 1−2ρ′ where ρ′ ∈ [0,½] represents the rotation number of 𝖲_s over y ↦ y+2ω ([AJ], Section 2). So 𝗄(s) = 2ρ′. The matrix products along the orbits of 𝖲_s over y ↦ y+2ω and of 𝖲_s(2x+ω) over x ↦ x+ω are the same, and the constant conjugation with T_s changes at most the sign of the rotation number (if det T_s = −s < 0). So ρ(𝖡_s) is represented by ϱ_∞(s) = ½𝗄(s) for s < 0, and by ϱ_∞(s) = −½𝗄(s) for s > 0. (For sb < 0 put 𝗄 = 0; then 𝖡_s has the rotation number 0.) ϱ_∞ is monotone with values in an interval of length ½, and continuous modulo 1 by (R2); so it is continuous.

Now let e(s) ∈ Σ_{μ(s)}, and ε > 0. Then |s| is in the spectrum of 𝒦_x for every x. So there are x′ and a normalized g with finite support such that ‖(𝒦_{x′}−|s|)g‖ ≤ ε/4, and by continuity ‖(𝒦_{x″}−|s|)g‖ ≤ ε/2 for |x″−x′| ≤ ε′. The numbers n with ‖x+nω−x′‖\_𝕋 ≤ ε′ have a positive density. So for large L there are at least cL translates of g with supports in [2,L−1] whose mutual distances are ≥ 3; for the elements h of their span ‖(𝒦_x^{[1,L]}−|s|)h‖ ≤ (ε/2)‖h‖. Hence the restriction 𝒦_x^{[1,L]} has at least cL eigenvalues in [|s|−ε,|s|+ε], with c = c(ε) > 0, and 𝗄 is not constant on the 2ε-neighbourhood of s.

(ii) Let α = 2ω. By assumption the rotation number ±ρ(𝖡_s) of 𝖲_s over y ↦ y+α satisfies ‖2ρ(𝖡_s)−jα‖\_𝕋 ≥ γ′(1+2|j|)^{−τ′} for all j. So it is neither resonant nor rational with respect to α in the sense of [AJ], α is Diophantine, and the coupling satisfies 0 < |μ(s)| < 1. By [AJ], Theorem 4.1(2), there is an analytic B: ℝ/ℤ → SL(2,ℝ) such that B(y+2ω)𝖲_s(y)B(y)^{−1} is a constant rotation. Let D = 1 for s < 0 and D = diag(1,−1) for s > 0. Then Z₀(x) = |s|^{−1/2}D·B(2x+ω)T_s has determinant 1 and the required property, because D·Rot_φ·D is a rotation.

(iii) Let sb > 0. 0 is in the spectrum of 𝒦_x, because ⟨g,(2−𝐀)g⟩/⟨g,|𝗉|g⟩ takes arbitrarily small values. So 𝗄(s) > 0 for all s with sb > 0, as in the proof of (i). On the other hand 𝗄_L(s) is at most the number of eigenvalues < C|s| of the restriction of 2−𝐀 to [1,L], so 𝗄(s) ≤ C|s|^{1/2}. So 𝗄 is not constant on {s : 0 < |s| < ε, sb > 0}, for every ε > 0. As 𝗄 is constant on every interval that contains no |s| in the spectrum of 𝒦_x (the restriction to [1,L] changes the counting function of 𝒦_x by a perturbation whose rank is bounded in L), there are s ∈ 𝒮_ω with |s| < ε. Finally the largest number |s₊| in the spectrum of 𝒦_x is at least sup_n⟨δ_n,𝒦_xδ_n⟩ = 2/min|𝗉| = 4|b|/(b²−4sin²πω), so |μ(s₊)| = |s₊|sin²(πω)/(2|b|) ≥ 2/(ϰ−4). ∎

[Added after the audit: `AUDIT-WINDOW-B.md`, Section 5, contains second derivations of Lemma 27.10(ii), of the monotonicity in Lemma 27.11(i), and of Herman's bound in 27.9.]

[Added after the audit: by `NOTE-EDGE.md`, Lemma 28.7, this number s₊ satisfies |μ(s₊)| ≥ 1 if and only if ϰ ≤ 4+max Σ₁, where Σ₁ is the spectrum of the critical almost Mathieu operator with the frequency 2ω.]

*(4) Proof of Theorem 16.* Let I = [s_\*−δ′,s_\*+δ′] with 0 < δ′ < δ so small that 0 < |μ| < 1 on I, and S₀ = 2|s_\*|+2δ+1. By Lemma 27.11(i) ϱ_∞(I) is an interval of positive length. There are only countably many values that the monotone function ϱ_∞ takes on a whole interval, and almost every number is Diophantine with respect to ω. So there is an interior point s₀ of I such that ϱ_∞(s₀) is Diophantine with respect to ω and ϱ_∞ is not constant in any neighbourhood of s₀. Let Z₀, φ₀ be as in Lemma 27.11(ii) for s = s₀, with Z₀ holomorphic and bounded on 𝕋_{r₁}, 0 < r₁ ≤ r. We use Eliasson's theorem in the form of [P412], Theorem 15 (see also [AJ], Theorem A.1): *there is δ_E ∈ (0,½], depending only on ω and r₁, such that the following holds. If A: ℝ/ℤ → SL(2,ℝ) has a holomorphic extension to 𝕋_{r₁} with ‖A−1‖\_{r₁} < δ_E, and ρ(A) is Diophantine with respect to ω, then there are a real analytic B: ℝ/2ℤ → SL(2,ℝ) and a constant matrix A_\* with B(x+ω)A(x)B(x)^{−1} = A_\*.*

As ω is irrational, there is i ∈ ℤ with ‖Rot_{φ₀+iω}−1‖ < δ_E/2. Let Z₁(x) = Rot_{ix}Z₀(x). It has period 1, and Z₁(x+ω)𝖡_{s₀}(x)Z₁(x)^{−1} = Rot_{φ₀+iω}. Let 𝒜̂_s(x) = Z₁(x+ω)𝒜_s(x)Z₁(x)^{−1}. By (27.30) there are δ₂ > 0, λ₁ and ϵ₁ such that ‖𝒜̂_s−1‖\_{r₁} < δ_E for all s ∈ I₂ = [s₀−δ₂,s₀+δ₂] ⊂ I, λ ≥ λ₁ and |η| ≤ ϵ₁λ^{−2}. By (R1) and (R2) ρ(𝒜̂_s) is represented by a continuous function ϱ: I₂ → [−⅛,⅛]. For λ^{−1}+λ²|η| → 0 it converges uniformly on I₂ to the corresponding function for Z₁(·+ω)𝖡_sZ₁^{−1}, by (R2) and compactness, and by (R3) the latter differs from ϱ_∞ by a constant. As ϱ_∞ is not constant on I₂, we may assume, after changing λ₁ and ϵ₁, that ϱ(I₂) is an interval of positive length for all λ ≥ λ₁, |η| ≤ ϵ₁λ^{−2}. From now on λ and η are fixed; constants C_K may depend on everything except θ₁ and φ. The rest of the proof is that of [P412], 3.6–3.8.

*Reducibility.* Let s ∈ I₂, let φ = ϱ(s) be Diophantine with respect to ω, and 4φ ∉ ℤ+ωℤ. *Then there is a real analytic Z: ℝ/ℤ → SL(2,ℝ) with Z(x+ω)𝒜̂_s(x)Z(x)^{−1} = Rot_φ, and Z is unique up to a constant rotation from the left.* This is [P412], Lemmas 16 and 17: Eliasson's theorem gives B with period 2 and A_\*; by (R3) (for the period 2, where a map of degree j changes the rotation number by jω/2) A_\* has no real eigenvector, so it can be assumed to be a rotation; multiplication with Rot_{−jx/2} makes the degree 0 and the rotation Rot_φ. If P: ℝ/2ℤ → SL(2,ℝ) is continuous and P(x+ω) = Rot_φP(x)Rot_{−φ}, then P is a constant rotation, by comparison of the Fourier coefficients and 4φ ∉ ℤ+ωℤ. This gives the uniqueness, and, applied to Z(x+1)Z(x)^{−1}, the period 1 (the constant −1 is excluded because the degree is 0).

*Bloch vectors.* Let F be the set of all φ ∈ ϱ(I₂) as in the last paragraph; it has positive measure. For i ∈ ℕ, i ≥ 1/r₁, let 𝒵_i be the set of all s ∈ I₂ for which there is a holomorphic Z: 𝕋_{1/i} → SL(2,ℂ) with period 1, real on ℝ, ‖Z‖ ≤ i on 𝕋_{1/i}, and Z(x+ω)𝒜̂_s(x)Z(x)^{−1} = Rot_{ϱ(s)}. By Montel's theorem 𝒵_i is compact, and F ⊂ ∪\_iϱ(𝒵_i). So there are i and a compact set K ⊂ F∩ϱ(𝒵_i) of positive measure. For φ ∈ K let s(φ) = min{s ∈ 𝒵_i : ϱ(s) = φ}; this is a Borel function, since {φ ∈ K : s(φ) ≤ c} = K∩ϱ(𝒵_i∩(−∞,c]) is compact. Let E(φ) = f(k)+s(φ)/λ. With Z for s = s(φ) and with 𝖷, σ for this s put

  𝖥(x) = Z(x)Z₁(x)(1+σ(x))^{1/2}, y_φ(x) = 𝖥(x)^{−1}(1,−i)^⊤ = (J_φ(x),a_φ(x))^⊤.

Then 𝖥(x+ω)𝖷(x)𝖥(x)^{−1} = Rot_φ and Rot_φ(1,−i)^⊤ = e^{2πiφ}(1,−i)^⊤, so 𝖷(x)y_φ(x) = e^{2πiφ}y_φ(x+ω). For real x we have a_φ(x) ≠ 0, because the second row of the real matrix 𝖥(x)^{−1} is not zero. Another choice of Z changes y_φ by a constant factor of modulus 1. With the normalization a_φ(0) > 0 the function y_φ is unique, by Montel's theorem it depends continuously on s(φ) on the compact set {s ∈ 𝒵_i : ϱ(s) ∈ K}, and |y_φ| ≤ C_K on a strip 𝕋_{r₂}. Moreover

  |φ−φ′| ≤ C_K|E(φ)−E(φ′)| for φ, φ′ ∈ K.  (27.33)

Indeed the degree of Z is 0 by (R3), so φ′ represents the rotation number of Z(x+ω)𝒜̂_{s(φ′)}(x)Z(x)^{−1}, and this matrix differs from Rot_φ by at most C_K|s(φ′)−s(φ)|, because 𝒜_s is holomorphic in s. If this is ≤ ½, use (R1) and |φ−φ′| ≤ ¼; otherwise (27.33) is trivial.

*Wave packets.* Let t = θ₁ ∈ ℝ and φ ∈ K. The sequences a_n = e^{2πinφ}a_φ(x_n), J_n = e^{2πinφ}J_φ(x_n) satisfy (J_{n+1},a_{n+1})^⊤ = 𝖷(x_n)(J_n,a_n)^⊤, hence (27.27). Let A^φ be the bounded solution of H′A^φ = E(φ)A^φ from Lemma 27.9. The shift (n,m) ↦ (n+1,m+1) shows that A^φ(n,n+j) = e^{2πinφ}α_{φ,j}(x_n), where the functions α_{φ,j} have period 1, are holomorphic in 𝕋_{r₂} and satisfy |α_{φ,j}| ≤ C_K2^{−|j|} there, and α_{φ,0} = a_φ. So their Fourier coefficients satisfy |α̂_{φ,j}(m)| ≤ C_K2^{−|j|}e^{−r₂|m|}. For ξ ∈ L²(K) let

  (𝒲ξ)(n,n+j) = ∫\_Kξ(φ)A^φ(n,n+j)dφ = Σ_me^{2πimx_n}∫\_Kξ(φ)α̂_{φ,j}(m)e^{2πinφ}dφ.

By Parseval's identity in n, for each j and m, 𝒲 is a bounded operator from L²(K) to ℓ²(ℤ²). We have H′𝒲ξ = 𝒲(E(·)ξ), hence χ_S(H′)𝒲ξ = 𝒲((χ_S∘E)ξ) for every Borel set S ⊂ ℝ. If |S| = 0, then |E^{−1}(S)| = 0 by (27.33), and so χ_S(H′)𝒲ξ = 0. Therefore the spectral measure of 𝒲ξ is absolutely continuous. For ξ(φ) = (the complex conjugate of a_φ(x₀)) we have (𝒲ξ)(0,0) = ∫\_K|a_φ(x₀)|²dφ > 0, so 𝒲ξ ≠ 0. Since E(K) ⊂ f(k)+λ^{−1}I₂ is contained in (f(k)+(s_\*−δ)/λ, f(k)+(s_\*+δ)/λ), this proves Theorem 16. ∎

*(5) Proof of Theorem 17.* Choose μ₀ with max{κ,9/10} < μ₀ < 1. Let 𝒟 be the union of the sets DC(1/i), i ∈ ℕ. For ω ∈ 𝒟 let Σ^ω be the spectrum of the almost Mathieu operator with the coupling μ₀ and the frequency 2ω. *For every ω ∈ 𝒟 and ε > 0 the set Σ^ω∩(−ε,0) has positive measure.* Indeed, multiplication by (−1)^n shows that −H_{μ₀,y} is unitarily equivalent to H_{μ₀,y+½}. So Σ^ω is symmetric, and the integrated density of states has the value ½ at 0. If 0 were not in Σ^ω, then ½ ∈ 2ωℤ+ℤ by [AJ], Theorem 2.2 (gap labelling), which is false for irrational ω. So 0 ∈ Σ^ω. As the spectral measures are absolutely continuous ([AJ], Theorem 1.3), |Σ^ω∩(−ε,ε)| > 0, and the claim follows by symmetry.

For e ∈ (−1/10,0) let ϰ(e) = 2+(2−e)/μ₀; then 2+2/μ₀ < ϰ(e) < 2+2.1/μ₀ < 4.34. Let 𝒪 = {ω ∈ (0,1) : sin²πω > 2μ₀/(1+μ₀)}, an open interval around ½, and

  𝒬 = {(ω,u) : ω ∈ 𝒪∩𝒟, u = |sinπω|ϰ(e)^{1/2} for some e ∈ Σ^ω∩(−1/10,0)}.

For (ω,u) ∈ 𝒬 we have u² > 2μ₀(1+μ₀)^{−1}(2+2/μ₀) = 4 and u² < 4.34; so 2 < u < 3. The set {(ω,e) : ω ∉ ℚ, e ∈ Σ^ω} is relatively closed in (ℝ∖ℚ)×ℝ: for every ε > 0 there is a length L(ε) such that every point e of the spectrum has, for some phase y, a normalized approximate eigenfunction g with support in [1,L(ε)] and ‖(H_{μ₀,y}−e)g‖ ≤ ε, and one can pass to limits of (ω,e,y,g). So 𝒬 is a Borel set. For every ω ∈ 𝒪∩𝒟 the section {u : (ω,u) ∈ 𝒬} has positive measure, by the claim. By Fubini's theorem there is u ∈ (2,3) such that 𝒬_u = {ω : (ω,u) ∈ 𝒬} has positive measure. We fix this u and take 𝔣 = uδ₀, k = 0, b = u; so (27.22) holds with g₀ = u−2 for all ω.

*Part (a).* Let ω ∈ 𝒬_u and let e be the corresponding number. For s₀ = 2uμ₀/sin²πω we have μ(s₀) = μ₀ and e(s₀) = 2−μ₀(ϰ(e)−2) = e ∈ Σ_{μ(s₀)}. So s₀ ∈ 𝒮_ω, and s₀/λ = μ₀𝗋_ω. By Theorem 16 with s_\* = s₀, η = 0 and small δ there is λ₁(ω) such that for λ ≥ λ₁(ω) and all θ₁ there is non-trivial absolutely continuous spectrum in (f(0)+κ𝗋_ω,f(0)+𝗋_ω).

*Spectrum beyond the threshold.* Let ω ∈ 𝒬_u and let s₊ be as in Lemma 27.11(iii); so s₊ > 0 and s₊/λ = μ(s₊)𝗋_ω ≥ 2𝗋_ω/0.34 ≥ 5𝗋_ω. *There is λ₂(ω) such that for λ ≥ λ₂(ω) and all θ₁ the spectral subspace of H_{ω,θ} for the interval (f(0)+(s₊−1)/λ,f(0)+(s₊+1)/λ) is infinite-dimensional.* As λ𝗋_ω ≥ 2u > 4, this interval lies in [f(0)+2𝗋_ω,f(0)+λ/2] if λ₂(ω) is large. Proof: let ε > 0. Since the spectrum of H_{μ(s₊),y} is essential spectrum, there are infinitely many normalized g with finite, pairwise disjoint supports and ‖(H_{μ(s₊),y}−e(s₊))g‖ ≤ ε, y = 2θ₁+ω. For such a g put J_n = g_n and a_n = (J_n−J_{n−1})/s₊. By (27.31) a_{n+1}−a_n = 𝗉(x_n)J_n+ε_n, where the ℓ² norm of (ε_n) is ≤ ε/s₊. Hence ‖a‖ ≥ ½‖∇a‖ ≥ c > 0, if ε is small. Let E = f(0)+s₊/λ, R = (E−G)^{−1}ι∇a, and define A as in Lemma 27.9. Then (H′−E)A vanishes for n ≠ m, and at (n,n) it is (ι^\*R)\_{n−1}−(ι^\*R)\_n−s₊a_n/λ. Here ι^\*R = λ^{−1}𝖬∇a, which differs from −λ^{−1}J by at most Cλ^{−1}(ε+λ^{−1}) in ℓ². As J_n−J_{n−1}−s₊a_n = 0, we get ‖(H′−E)A‖ ≤ Cλ^{−1}(ε+λ^{−1}), while ‖A‖ ≥ ‖a‖ ≥ c; the constants depend on ω, but not on λ, ε, g. Choose ε small and then λ₂(ω) large, so that ‖(H′−E)A‖ ≤ ‖A‖/(2λ). Let P be the spectral projection of H′ for the interval (E−1/λ,E+1/λ). Then λ^{−1}‖(1−P)A‖ ≤ ‖(H′−E)A‖ ≤ ‖A‖/(2λ), hence ‖PA‖ ≥ ½‖A‖. For the infinitely many g the vectors A/‖A‖ tend weakly to 0, because the supports of the g are disjoint and R decays exponentially away from the support of a. So P does not have finite rank.

*End of the proof.* Choose c₀ ∈ (0,1/10] so small that |𝒬_u∩DC(c₀)| > 0, and let λ₀ be the number of Theorem 13 for v = cos2π(·), R = 0, m = 3, δ₀ = 1 and these c₀, ϵ. For Λ ≥ λ₀ let 𝒬_{u,Λ} be the set of all ω ∈ 𝒬_u∩DC(c₀) with λ₁(ω) ≤ Λ and λ₂(ω) ≤ Λ. For Λ → ∞ these sets increase to 𝒬_u∩DC(c₀). So there is Λ such that the outer measure of 𝒬_{u,Λ} is at least c_\* = ½|𝒬_u∩DC(c₀)|. Let λ ≥ Λ and θ₁ ∈ ℝ, and let Ω_{λ,θ₁} be 𝒬_{u,Λ} without the null set that is excluded in Theorem 13(a) for these λ, θ₁, f and k = 0, η = 0. Then (a) and the last statement of (b) hold for all ω ∈ Ω_{λ,θ₁}, and the first part of (b) is Theorem 13(a), because (1+ϵ)𝗋_ω ≥ 4/λ > ϵ/λ. ∎

*Remarks.* (1) In the situation of (27.22) the picture on the scale 1/λ is now nearly complete, in the following sense. Let s ≠ 0 be fixed, and λ → ∞.

(A) Let |μ(s)| > 1 or e(s) ∉ Σ_{μ(s)}. Then there are γ₀ ∈ (0,1] and a bounded interval I around s, contained in {|s′| ≥ |s|/2}, with 𝖫_ω(s′,0) ≥ γ₀ for all s′ ∈ I (by 27.9(i), or because uniform hyperbolicity is an open property). Let 𝔣(k) ≠ 0 and 𝔣(j) = 0 for large |j|. By Theorem 12 with ϵ ≤ min{1,|s|/2} the spectrum in f(k)+λ^{−1}I is pure point for all large λ, every θ₁ and almost all those ω ∈ DC(c₀) for which this lower bound holds with the given I and γ₀. The null set depends on λ and θ₁; so for one fixed frequency this is proved only along a sequence λ_j → ∞, outside of one null set.

(B) Let ω be Diophantine, 0 < |μ(s)| < 1 and e(s) ∈ Σ_{μ(s)}. Then there is absolutely continuous spectrum near f(k)+s/λ for all large λ, by Theorem 16.

What is missing is the case |μ(s)| = 1, e(s) ∈ Σ_{μ(s)}, and the proof that the spectrum in (B) is purely absolutely continuous. [Added after the audit: that the spectrum in (B) is purely absolutely continuous is proved in `NOTE-EDGE.md`, Theorem 19(i), for almost every θ₁. The case |μ(s)| = 1, e(s) ∈ Σ_{μ(s)} remains open.]

(2) In the proof of Theorem 16 the condition 𝔣(k+1) = 𝔣(k−1) and the cosine are used only in Lemma 27.11. For other v with v(x+½) = −v(x) and for 𝔣(k+1) ≠ 𝔣(k−1), with 𝗊 ≠ 0 and the second condition in (27.22), the proof works near every s₀ ≠ 0 for which 𝖡_{s₀} is analytically conjugate to a rotation with a Diophantine rotation number and ρ(𝖡_s) is not constant in any neighbourhood of s₀. By Eliasson's theorem this is the case for suitable small s₀; compare [P412], Theorem 11.

**27.11 Delicate steps, dependencies, open points.**

1. *Order of the constants.* Given are v, R, m, c₀, δ₀. For kind (I) γ_\* = γ₃, G₀ = 1 and C_V are fixed; then M₄^{I} is chosen (Proposition 27.2), then S_I and C₀. It is essential that M₄^{I} does not depend on S_I: C_V and the bound for the matrix elements of Δ_β in 27.2 are the same for all S ≥ 4. Then, for a given ϵ, M₆, M₄^{III} and q₀; then, for a given γ₀, C₁ (it depends on C₀ and q₀), γ_\*, G₀, M₅, M₄^{II}, and at last λ₀. No constant depends on λ, f, η, ω, k or E.

2. *Where the smallness is.* For kind (I) it is S^{−1/2}, for kind (II) it is 1/λ (and |𝗊|, if |𝗊| ≤ q₀). In all cases it is used only for the first scales M ≤ M₄^{2/ε}. After that the induction does not need it, because there is no crossing: |E| ≥ δ₀λ/4 in the original energies. This is the only reason for the condition |f(k)| ≥ δ₀λ.

3. *No small denominators on the chain.* The functions 𝖽₊ and 𝖽₋ have zeros, if |f(k±1)−f(k)| < λ·max|v(·+ω)−v|. If one eliminates the sites p_n and q_n one after the other, one has to divide by 𝖽₊(x_n) and 𝖽₋(x_n). In Lemma 27.5 the unknowns are a_n and the sum J_n = (−1)^n(u(p_n)+u(q_n)), and the only denominator is 𝗊 = f″(k)/λ. So this elimination is used for |𝗊| ≥ q₀ only. For |𝗊| ≤ q₀ one may divide by 𝖽₊(x_j) and 𝖽₋(x_j), because then only boundedly many sites are involved at each step, and these numbers are not very small for most phases (Lemma 27.4).

4. *Lemma 27.6* is true without positivity of 𝖫_ω, and its constants do not depend on 𝖫_ω. Positivity is used only for (27.16), in the form N𝖫_N ≥ γ₀N for all N. No speed of convergence 𝖫_N → 𝖫_ω is needed, since the scale K may be chosen in a range of fixed relative size. Therefore no continuity of 𝖫_ω in ω or in the energy is used anywhere.

5. *The set 𝔚_ω depends on ω.* In 27.8(1) the reference frequency ω₀ of a small interval is a point of the bad set itself, chosen for each set of data (N′,i,x,β); so 𝖫_{ω₀} ≥ γ₀ holds at the energy E₀ by definition. The sets 𝐁_N are only shown to have small outer measure; this is enough for the Borel–Cantelli lemma.

6. *Dependencies.* Used are: Section 5; Lemmas 6.1, 6.2, 6.3 and 20.5; Step 1 of the proof of Proposition 10.1; Lemma 14.1(ii), (iii); the proofs of Lemma 20.2 (for Lemmas 27.3, 27.4 and 27.8) and of Lemma 25.1(b) (for Lemma 27.3); Propositions 17.1 (for the number λ₂) and 18.2; Lemma 20.4(i); Sections 11 and 22 (the elimination and 11.4); (25.5), (26.2) and Lemma 26.1; 25.8(2) and 26.8(1) (for Subsection 27.8). Corollary 14 uses also Corollaries 7 and 10. Corollary 15(a) uses Proposition 8, and so [P412] and Eliasson's theorem. Theorems 12, 13 and Corollary 14 do not depend on [P412]. Theorem 16 uses Eliasson's theorem in the form of [P412], Theorem 15, and Theorem 4.1 of [AJ]; its proof follows [P412], Section 3, but only the standard facts (R1)–(R3), Eliasson's theorem and the short argument in Lemmas 16 and 17 are quoted from there. Theorem 17 uses Theorems 13(a) and 16 and Theorems 1.3 and 2.2 of [AJ]. Theorems 12 and 13 and Corollaries 14 and 15 do not depend on 27.10.

7. *What is known.* Large deviation estimates for log‖𝖠_N(x)‖, with a proof by subharmonic functions, are due to J. Bourgain and M. Goldstein (*On nonperturbative localization with quasi-periodic potential*, Ann. of Math. 152 (2000), 835–879; I have read arXiv:math-ph/0011053v1, Lemma 1.1). The lower bound for the exponent by subharmonicity is M. Herman's argument (quoted for this purpose in the same paper, comment (2) after Theorem 1). For the almost Mathieu operator H_{μ,ϖ,x} with a Diophantine frequency ϖ: for 0 < |μ| < 1 the spectral measures are absolutely continuous for every phase, and the cocycle is reducible to a rotation if its rotation number is Diophantine with respect to ϖ (A. Avila and S. Jitomirskaya, [AJ], Theorems 1.3 and 4.1; the reference is in 27.10); for |μ| > 1 there is localization for almost every phase (S. Jitomirskaya, quoted in comment (3) of Bourgain and Goldstein). The first two facts are used in 27.10, the third one is mentioned only in Remark (2) of 27.1. The reduction of the motion on the line n₁−n₂ = k to an operator in one variable is the starting point of [P412] and, according to the announcements quoted there, of unpublished work of Bourgain, Jitomirskaya and Kachkovskiy; the restriction to the strip |n₁−n₂| ≤ 1 was computed in Remark (3) of 25.1. [Added after the audit, from `AUDIT-WINDOW-B.md`, finding 8: for two particles in *equal* quasi-periodic potentials the effective equation of a tightly bound pair and the resulting localization threshold are in G. Dufour and G. Orso, *Anderson localization of pairs in bichromatic optical lattices*, Phys. Rev. Lett. 109 (2012), 155306, arXiv:1206.0121v2, p. 2; this is not a rigorous paper. One-dimensional quasi-periodic operators with an exact and proved transition between absolutely continuous and pure point spectrum are in Y. Wang, X. Xia, J. You, Z. Zheng and Q. Zhou, *Exact mobility edges for 1D quasiperiodic models*, Comm. Math. Phys. 401 (2023), 2521–2567, arXiv:2110.00962v1, Theorems 1.1, 1.3, 1.4 and Lemma 3.1. For the model of Theorems 1.3 and 1.4 there, as in (27.4), the transition comes from a coupling that depends on the energy.] I have not found localization results for energies at the distance C/λ from f(k) for these phase differences in the literature; my search was limited (see 12.4).

8. *What is not settled.*

   (i) *The energies with |E−f(k)| < (1+ϵ)𝗋_ω for η = 0.* Theorem 12 says something about those with 𝖫_ω(λ(E−f(k)),0) ≥ γ₀, for λ ≥ λ₀(γ₀); nothing is said, for a given λ, about energies with 0 < 𝖫_ω < γ₀. [Added after the audit: there is numerical evidence that this restriction is not only technical (`AUDIT-WINDOW-A.md`, F2; this is no proof). In a finite strip there are spread eigenfunctions at energies where 𝖫_ω is clearly positive; the largest value of 𝖫_ω that was seen at such an energy is 0.41 for λ = 10, 0.15 for λ = 40 and 0.04 for λ = 160.] In the situation (27.22) Theorem 16 gives absolutely continuous spectrum near f(k)+s/λ for all s ∈ 𝒮_ω. It is not proved that the spectrum there is purely absolutely continuous, and the critical value |E−f(k)| = 𝗋_ω is not treated. If f(k) is separated from the other values of f, but f(k+1) ≠ f(k−1), or v is not the cosine, then absolutely continuous spectrum is proved only very close to f(k) (Proposition 8 for the cosine, and Remark (2) in 27.10), and no explicit threshold is known. [Added after the audit: `NOTE-EDGE.md` continues this, for large λ and almost every θ₁. In the situation (27.22) the spectrum is purely absolutely continuous for |E−f(k)| ≤ κ𝗋_ω, for every κ < 1 (Theorem 19(i)). For all v of the present kind, also if f(k+1) ≠ f(k−1), it is purely absolutely continuous for |E−f(k)| ≤ s̄/λ with a number s̄ > 0 that does not depend on λ, if f(k) is separated from the values of the potential on the other lines n₁−n₂ = const and f(k+1)+f(k−1) ≠ 2f(k) (Theorem 18; see also Theorem 22, which rests on a preprint). The critical value |E−f(k)| = 𝗋_ω remains open.]

   (ii) *f(k) not separated from the other lines,* for instance |f(k)| ≤ 2λ. Theorems 12, 13 and Corollary 14 hold also here, if |f(k)| ≥ δ₀λ. But for the energies with |E−f(k)| < (1+ϵ)𝗋_ω and 𝖫_ω = 0 the type of the spectrum is unknown, see Remark (5) in 25.1. The method of 27.10 does not apply, because the sites outside of the line cannot be eliminated by a convergent expansion.

   (iii) *Small |f(k)|.* The case |f(k)| < δ₀λ, for example a fixed f and λ → ∞, is not treated; there the crossing at the energy 0 would have to be combined with the weight. In this case only the window of the width λ^{−1+α} of Corollaries 7 and 10 is known.

   (iv) *Small η ≠ 0.* For the cosine and |η| < max{(1+ϵ)𝗋_ω/(πλ),ϵλ^{−2}} the energies with |E−f(k)| ≥ C₀/λ, and those with (II) or (III), are localized. For |η| ≤ ϵ₁λ^{−2} there is absolutely continuous spectrum in the situation of Theorem 16. What happens between these two bounds is not known. [Added after the audit: for |η| ≤ ϵ₁λ^{−2}, large λ and almost every θ₁ the spectrum near f(k) is purely absolutely continuous (`NOTE-EDGE.md`, Theorem 18). For ϵ₁λ^{−2} < |η| < C₀λ^{−2} nothing new is known.]

   (v) *Dynamical localization* (part (d) of Theorems 6 and 9) for the new energies is not worked out.

   (vi) C₀ and λ₀ are not computed. They come from the first scale of the induction and are enormous.

---

## Changes against version 1

No theorem, corollary or lemma is changed, except for the title of Theorem 17, and no step of a proof.

*Found by the author after version 1.*

1. 27.6, after Lemma 27.6: the reference for the work of Bourgain and Goldstein is 27.11, item 7. (One of the auditors found this too: `AUDIT-WINDOW-A.md`, F1.)
2. 27.11, item 6: two proofs that are used are named, those of Lemma 20.2 and of Lemma 25.1(b). (Lemmas 27.3 and 27.4 referred to them already. The other auditor found this too: `AUDIT-WINDOW-B.md`, finding 3.)
3. 27.10, after the proof of Lemma 27.11 and in Remark (1), and 27.11, item 8 (i) and (iv): what is proved in `NOTE-EDGE.md`, which was written later.

*From the two audits.*

4. 27.1, second paragraph: the short description of the result has the condition of Theorem 12 now, that the Lyapunov exponent is at least γ₀ > 0 and λ ≥ λ₀(γ₀). The old sentence could be read as a statement for a given λ and all energies with a positive exponent, and this is not proved (`AUDIT-WINDOW-A.md`, F2).
5. 27.11, item 8 (i): a numerical observation of one of the auditors on energies with a small positive exponent (`AUDIT-WINDOW-A.md`, F2).
6. Beginning of the note: a sentence on letters with two meanings (`AUDIT-WINDOW-A.md`, F3).
7. 27.7, after the proof of Lemma 27.7: a reference to a second proof (`AUDIT-WINDOW-A.md`, Section 5).
8. End of 27.10, Remark (1): the remark is replaced by the text of the auditor. Version 1 said that the energies near f(k)+s/λ belong to the localized region of Theorem 12, for one fixed frequency and all large λ. This is a little more than what is proved, because the null set in Theorem 12 depends on λ and θ₁. The reason for a uniform lower bound near s is added, and the critical case is described exactly (`AUDIT-WINDOW-B.md`, finding 1).
9. After Theorem 16: the argument in brackets is added. The sentence before it, that the two orders in condition (I) of Theorem 12 cannot be improved, was true, but a step was missing: a contradiction at one fixed frequency needs a sequence of values of λ (`AUDIT-WINDOW-B.md`, finding 2).
10. 27.11, item 6: the two theorems and the two corollaries that do not depend on 27.10 are named correctly, and 25.8(2) and 26.8(1) are added to the list (`AUDIT-WINDOW-B.md`, finding 3).
11. 27.10, after the proof of Lemma 27.10: the square root of 1+σ is explained (finding 4). 27.10, *Assumptions*: the word "Diophantine" is defined (finding 5).
12. After Corollary 15: why there is spectrum below f(k) (finding 6).
13. 27.1, *Sharpness*, the first paragraph of 27.10, and the title of Theorem 17: "on the two sides of the distance 𝗋_ω" in place of "separated"; nothing is said about the energies with 𝗋_ω ≤ E−f(0) < (1+ϵ)𝗋_ω (finding 7).
14. 27.11, item 7: two further references (finding 8).
15. After the proof of Lemma 27.11: a reference to second derivations (`AUDIT-WINDOW-B.md`, Section 5).

*Other changes.*

16. Head: state of the text, date, file names of the audits.
17. The letter 𝔣 (see "About this version"). Display lines that follow each other, the two parts of Lemma 27.6 and the points in 27.11, item 8, are separate paragraphs, so that they are not printed in one line. A blank line before the title of 27.10 was missing.
