*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version of `SECOND-PROOF.md`, Sections 6 to 12; the other sections were given to another auditor. T2 is carried out in `SECOND-PROOF.md`, S3 on the sheet of P382 and S4 in `project_status.yaml`; T1, T3, S1 and S2 are carried out in the words of the first report (`AUDIT-SECOND-PROOF-1.md`, F2, F1 and F4). The programs are in `checks/second-proof-audit-2`. sha256 of the original report: a8a731e58146ad70fa3feaa6116dbf425c191e6314291699dd7a127ea8bff461.*

# Audit of the second proof of P382, Sections 6 to 12

Auditor: outside AI agent. Date: 31 December 2026. No human has checked this report.

**Object.** `SECOND-PROOF.md`, 102322 bytes, sha256 f5ab5ad119a08d308a5f4f0fb98deca3703d20502f90db751f4a40ed4f6ff421 (checked; the copy in the public repository, `source/hunt-2026-12-29/targets/p382/SECOND-PROOF.md`, is identical), and the sheet of P382 (`problem.tex`). "The text" below is the first file.

**Verdict for my part (Sections 6 to 12): VALID.** I found no error, no gap and no hidden assumption. I re-derived every lemma, proposition and corollary line by line; for the step that I regard as most critical (the L² contraction in Lemma 6.3) and for the constant in the main term I give second derivations (Section 4). The interface to Sections 0 to 5 is clean: what is used later is stated and proved there in the form in which it is used. I also read Sections 0 to 5 completely and found no error there, but they belong to the other auditor and I give no verdict on them.

There are three optional corrections of wording for the text, three for the sheet and one for the status file (Section 6). None of them repairs an error in the proof.

---

## 1. Answers to the additional questions

**(1) Comparison with the sheet.**

| claim in the answer on the sheet | second proof |
|---|---|
| asymptotic formula (Haar form) for every q ≥ 1 with (q,q\_0)=1, square-free or not, all ψ\_1, ψ\_2 ∈ C¹\_c, all t ≥ 0; η, q\_0 depend only on Γ; the implied constant depends only on Γ and on the compact set; odd functions included | proved completely (Theorem in 0.1), with C = 3; more precisely with the factor \|G\_q\| = [Γ:Γ(q)] ≤ q³. The text has real functions, as in Oh–Winter; complex functions follow by bilinearity. |
| exponential mixing for the BMS measure (Oh–Winter, Theorem 1.5) for all these q | proved (Proposition 12.1), also with \|G\_q\|, but with a constant C\_Q that depends on the compact set Q. In Theorem 1.5 the constant depends only on Γ. One sentence closes this difference (correction T1). |
| Oh–Winter, Theorem 2.15 (operators of a Markov section, L²(ν) norm) | **not covered.** The text proves an analogous and in form stronger bound (sup norm, no factor q^C, factor (1+\|b\|)^{1/2}) for the transfer operators of its own Schottky coding (Corollary 6.4). |

The sentence of the sheet "Another one, who was given only the statement, found a second complete proof with C = 3" is right for the asymptotic formula, that is, for the question. It follows the description of a paper that also contains Theorem 2.15, so the scope should be named (corrections S1, S2). The Theorem of the text is the same statement as Theorem 1 of the first paper (there C is not specified); Proposition 12.1 is Theorem 2 of the paper up to the dependence of the constant on Q; Theorem 3 of the paper has no second proof. The paper itself says this correctly ("A second proof of Theorem 1"). So the label "verified" is supported by this second proof for the question of the sheet (the asymptotic formula); for Theorem 2.15 there is only the first proof.

**(2) Unpublished inputs.** None. The inputs are (Q1) to (Q6), all published or textbook facts. The preprint arXiv:1507.07993v1 is only discussed in Section 13. No result of this collection is used, and none is mentioned as an input.

**(3) Delicate steps named at the end of the text.** Section 11 lists the order of the constants, odd functions, the absence of a passage from the BMS form to the Haar form, the split of the frequencies, and the representation theory. I started with these points; all of them are correct as stated.

**(4) Interface.** See Section 2.

**(5) Corrections.** See Section 6.

**Quoted theorems, as far as my part depends on them.** Bourgain–Varjú, arXiv:1006.3365v1, Theorem 1: quoted correctly (I compared the TeX source; expansion is defined there by |∂X|/|X| with edge boundary, and x, y are joined iff y ∈ Sx). Hoory–Linial–Wigderson, Theorem 2.4 (h(G) ≤ (2d(d−λ\_2))^{1/2}, read in the version on an author's page): it gives (Q2). Oh–Winter, arXiv:1410.4401v3: the statement of Theorem 1.1, the convention ⟨a\_tψ\_1,ψ\_2⟩ = ∫ψ\_1(ga\_t)ψ\_2(g)dg, the density (γ\_\*μ\_x = μ\_{γx}, dμ\_x/dμ\_y(ξ) = e^{δβ\_ξ(y,x)}), the coordinate s = β\_{u⁻}(o,u) and the four measures agree with 0.5; in particular m^BR has Lebesgue measure in u⁺ and the Patterson–Sullivan measure in u⁻. (Q4) (Kato) is applied to the family s ↦ L̂\_s, which is holomorphic in operator norm on C¹(I), and to the simple isolated eigenvalue 1 at s = δ; the hypotheses hold.

---

## 2. Interface: what Sections 6 to 12 use from Sections 0 to 5

* (0.2)–(0.8). Recomputed. The Jacobian of (c,d) ↦ (y,s) at fixed x is −2/(cd)², so dy ds = 2(cd)^{-2}dc dd. With Pois(gi,g⁺) = c², Pois(gi,g⁻) = d² the four formulas (0.5) and the three formulas (0.8) follow, with the constants 2/π², 2/π, 2/π.
* Lemma 1.1(a)–(c): Schottky intervals and Λ ⊂ ⋃ int I\_j. (Independently of the proof in Section 1 this structure exists by Button's theorem.)
* Lemma 2.1(a)–(d) (also for points in different intervals of the admissible set), Lemma 2.2 (partition, two-sided bound for ∑|c\_w|^{-2δ}, counting bound), Lemma 2.3(a) for radii ≤ 1 (used in Lemma 6.3) and Lemma 2.3(b) (used in Lemma 6.2 and, as "no isolated points", in Lemma 7.1).
* Lemma 3.1 (h\_0), Lemma 3.2 for 0 \< σ ≤ 2 (this range holds in Sections 6 and 7, because |σ−δ| ≤ a\_0 \< δ resp. |σ−δ| \< a′ \< δ, and a\_0, a′ ≤ 1), Lemma 3.3 for functions that are only Lipschitz (needed for |f| and |Ξ|²).
* Proposition 5.1 with b\_0 from Section 6. The choice of b\_0 does not use Section 5, so there is no circle.
* π\_q(Γ) = G\_q for (q,q\_0) = 1, from (4.3) and (Q1); the decomposition (4.1); λ(−e) = (−1)^ϑ on V\_ϑ.

All these statements are proved in the form in which they are used.

---

## 3. Line-by-line check

### Section 6. Large frequencies

**6.1, constants.** Order: E, ε\_1, ω, ε\_2, ς\_0; then N, ϰ, ς; then b\_0; after that η\_1, a\_0, ϱ. Each constant uses only earlier ones and Γ. The words α\_{j,k} = g\_{l\_k}^N are fixed after N, but the bounds m\_1, M\_1 in (6.2) do not depend on N. (6.2) is correct: ζ\_1, ζ\_2 and x lie in three different intervals, so |ζ\_1−ζ\_2| and |x−ζ\_k| lie in [d\_0,R\_0], and x−ζ\_k has constant sign on I\_j. This is non-integrability in explicit form; no genericity is assumed.

**Lemma 6.2. VALID.** (6.3) follows from |α\_k′| ≤ C\_2θ^N and the cone condition with constant E|b|. Case 1: (0.75+0.01)e^{0.01} = 0.768 ≤ 0.9. Case 2: 0.75e^{−0.02}−0.02e^{0.02} = 0.7147 ≥ 0.71, and 2e^{0.04}/0.71 = 2.93 ≤ 3, which gives (6.4). (6.5) is the identity 2−2Re⟨u,v⟩ = |u−v|² for unit vectors, valid in every Hilbert space. If Δ(z\_0), Δ(z\_1) \< 2ω, then |e^{ibφ(z\_0)}−e^{ibφ(z\_1)}| \< 4ω+6ϰε\_1 ≤ 4ω+2.4ω \< 8ω; but the phase difference lies between m\_1c\_Aε\_1 = 16ω and M\_1ε\_1 ≤ 1, so the left side is ≥ 8ω. The transfer to the window (M\_1ε\_2+6ϰε\_2 ≤ ω), the comparison of |A\_1|, |A\_2| (change of the quotient ≤ e^{0.24} \< 2; the logarithmic derivative of |H∘α\_k| is ≤ ϰ|b|/0.71) and the final inequality 6ς\_0XY ≤ ω²XY are correct. The points z lie in Λ, as Lemma 2.3(a) needs later. The unitary factor U\_{α\_k} is constant on I\_j, so nothing depends on ρ, dim V or ϑ.

**Lemma 6.3 (modified majorant). VALID.**
* Separation: |z^m−z^{m′}| > 5ε\_1/|b|−2ε\_1/|b|, so the W^m are disjoint; the sets α^mW^m are disjoint because the words wg\_j are different reduced words of length N+1. So for x ∈ W^m only the summand w = α^m is damped, and β = 1 at α\_{j,k′}x. This is what makes Lemma 6.2 applicable.
* |β′| ≤ ς·(4|b|/ε\_2)·e^{C\_1N} ≤ |b| by the choice of ς. A function χ\_m with |χ\_m′| ≤ 4|b|/ε\_2 exists, since the transition length is ε\_2/(2|b|).
* Cone condition: C\_3(1+|b|) ≤ E|b|/4, C\_2θ^N ≤ 1/4 and 2(1−ς) ≥ 1.8 give the bound for (L̂\_s^NH)′; C\_3+E|b|/2 ≤ E|b| gives the one for (L^N(βh))′. Lemma 3.2(b) turns σ into δ at the price e^{C\_1|σ−δ|N}.
* (ii): Cauchy–Schwarz (L^N(βh))² ≤ L^N(β²)L^N(h²); on ½W^m, L^N(β²) ≤ 1−ςc\_N because Ĵ\_{α^m,δ} ≥ e^{−C\_1N}/H\_+. The doubling step is correct: Λ is covered by the B^m, g = L^N(h²) has logarithmic derivative ≤ E|b|, the centres z^m lie in Λ, both radii are ≤ 1, and dν = h\_0dμ/μ(h\_0). The windows for the covering are centred at points of Λ and not at arbitrary points; this is where Lemma 2.3(a) can be applied.

η\_1 = ςc\_Nc\_W depends only on Γ.

**Proposition 6.1. VALID.** The start (H, ‖H‖\_{C¹}) lies in the cone since E|b| ≥ 1. The iteration gives the decay in L²(ν) with e^{2C\_1a\_0N}(1−η\_1) ≤ 1−η\_1/2. For the sup norm: Lip(|Ξ|²) ≤ 2‖Ξ‖\_∞‖Ξ′‖\_∞ ≤ C|b|e^{2C\_1a\_0n\_2}‖H‖²\_{C¹}; Lemma 3.3 is applied to the scalar function |Ξ|²; a\_0 is decreased after ϱ\_1 has been fixed, which is allowed. The factor |b|^{1/2} is right. The constants do not depend on ρ.

**Corollary 6.4. VALID.** (T): Proposition 5.1 for |b| ≤ b\_0, Proposition 6.1 for |b| ≥ b\_0. (U): only |b| ≥ b\_0 is claimed.

### Section 7. The untwisted operator near s = δ, the BMS mass

**(7.1), κ\_\* > 0. VALID.** τ\_0 is singular at g\_i∞ ∈ I\_i, but it is only used on Λ, and the text says so.

**Lemma 7.1. VALID.** |f| ≤ L^n|f| → ν(|f|) needs Lemma 3.3 for Lipschitz functions only. Equality in the convex combination gives J\_w(x)^{ib}f(wx) = ζ^nf(x) for all w. Division for w = g\_{l\_k}^n and n → ∞ gives the two formulas with the repelling fixed points ξ\_1 ≠ ξ\_2 (g^{−n}∞ → ξ, because ∞ is not the attracting fixed point). Θ′ = (ξ\_2−ξ\_1)/((x−ξ\_1)(x−ξ\_2)) ≠ 0 on I\_j. A sequence x′ → x in Λ gives b = 0.

**Proposition 7.2. VALID.** The norm bound for L̂\_s^n−K\_{n,s} follows from Lemma 3.2 (wx and wx\_j lie in one interval). The reduction to a finite determinant 𝖣(s) is correct in both directions (𝖣(s) = 0 gives a non-zero kernel vector, since 𝖾\_l(f) = y\_l). 𝖣 ≢ 0 because L̂\_s^m → 0 for σ > δ. A pole on Re s = δ, b ≠ 0, would give an eigenvector of L̂\_s with an eigenvalue of modulus 1, against Lemma 7.1. Near δ: L = 1⊗ν+𝒬, ℓ′(δ) = −ν(Lτ\_0) = −ν(τ\_0), residue f ↦ ν(f)/ν(τ\_0), and after conjugation h\_0μ(A)/κ\_\*. a\_1 depends on b\_0, which is admissible.

**Lemma 7.3. VALID** (no factor 2). s(γg) = s(g)−½log J\_γ(x)+½log J\_γ(y) is correct. 𝒯 is a bijection of ℰ that preserves m\_2. The argument that every Γ̄-orbit meets ℰ×ℝ in one 𝒯̃-orbit is complete (both cases x ∈ I\_{ı̄\_n}, y ∈ I\_{ı̄\_n} are treated, and a third case is excluded). The cocycle identity −½log J(x)+½log J(y) = −τ\_0(x)+𝗎∘𝒯−𝗎 is correct. Since −e ∈ Γ, a fundamental domain of Γ on G is one sheet over a fundamental domain of Γ̄ on PSL\_2(ℝ), and (0.6) gives the mass without a factor 2. Independent confirmations: Section 4.2 and test 2 in Section 5.

### Section 8. Dirichlet series

**Proposition 8.1. VALID.**
* Telescoping: v⁻¹∞ and v\_−⁻¹∞ lie in one interval at distance ≤ C\_0d\_0^{-1}θ^{m−1}, so B ∈ C¹(I) is enough for (8.1). With w = w′v: c\_w = c\_v(c\_{w′}x+d\_{w′}), x = v∞, and hence |c\_w|^{-2s} = |c\_v|^{-2s}J\_{w′}(x)^s and sgn(c\_w) = sgn(c\_v)ε\_{w′}(x). So (8.2) holds with the operator (3.1), including the sign cocycle and ρ(w)⁻¹ = ρ(v)⁻¹ρ(w′)⁻¹.
* (8.3) follows for σ ≥ δ and σ \< δ from Lemma 2.1(b),(c) and Lemma 2.2.
* (T): |Z\_n(s)| ≤ C(1+|b|)^{1/2}nϱ\_2^n‖A‖‖B‖ with θe^{C\_1a} \< 1. This is locally uniform convergence of holomorphic functions, so the sum is holomorphic, and the bound holds in the whole strip and for all b.
* (U): the two descriptions of ℛ\_sA (series for |b| ≥ b\_0, resolvent for |b| ≤ b\_0) agree for σ > δ on overlapping rectangles, hence everywhere. The bound near |b| ≤ b\_0, |s−δ| ≥ a\_2 is by compactness; the constant depends only on Γ.
* Residue: |c\_v|^{-2δ}h\_0(v∞) = μ(Λ\_{v⁻¹}) is correct, and the sum telescopes to ∫\_ΛB̄dμ. So the residue is κ\_\*^{-1}μ(A)μ(B)‾.
* Dependence on s: A\_s holomorphic and ⟨v,B\_s⟩ holomorphic make every term holomorphic; the estimates are pointwise in s.

### Section 9. Unfolding

**Lemma 9.1. VALID.** (a), (b) use only (0.6), left Γ-invariance, Γ = ⊔γ\_𝗀Γ(q) (that is, π\_q(Γ) = G\_q) and (λ(h)v)(g) = v(h⁻¹g). For t ≥ t\_Q, (c) is the only place where |G\_q| enters the estimates.

**9.2. VALID.** The splitting into ℂ1, V\_0, V\_1 is orthogonal and invariant. A general function has components in all three; no parity is assumed. The sum over ±w gives Φ\_1^♯ with the sign (−1)^ϑ.

**Lemma 9.2. VALID.** c\_w = c(k)d(g)e^{−t/2}−d(k)c(g)e^{t/2} is correct. Since |c\_w| ≍\_Q e^{t/2}, both |c(g)| and |d(k)| are bounded below for t ≥ t\_Q.

**Proposition 9.3. VALID.** I recomputed (9.6): the second row of wg is ((c\_wx+d\_w)c, (c\_wx+d\_w)d−c\_w/c), and w∞−w(b/d) = d/(c\_w(c\_wb+d\_wd)). The change of variable x → u is affine for fixed (c,d). The replacement error is O\_Q(e^{−t}) also where |d(k)| \< c\_Q/2; the text treats this case. The error term is (number of words) × (weight) × e^{−t} = (1+t)e^{δt}·e^{−t}·e^{−t}. "Signs": for c > 0 the argument of P is −ς\_wX/c, for c = −c′ \< 0 it is ς\_wX/c′; with P(ξ,−D) = (−1)^ϑP(ξ,D) this gives ς\_w^ϑ and R^♯ = (−1)^ϑR(η,c)+R(η,−c). Correct (also tested numerically, test 4 in Section 5).

### Section 10. End of the proof

**10.1. VALID.** Only D is mollified; ∂\_ξP\_ε is continuous, so A\_s ∈ C¹(I;V) with (10.3), and B\_s ∈ C¹(I;V) without mollification. So C¹ functions are enough. Mellin: the transform of D^{-1}P\_ε at z = 2s is A\_s, dz = 2ds gives 1/(πi). (10.4), (10.5) are correct.

**10.2. VALID.** The integrand is O((1+|b|)^{-2+1/2}), which is integrable, and the horizontal pieces vanish. The order is right: for fixed t and ε the contour is shifted for the mollified sum S\_t; the error of P → P\_ε has been estimated before the shift, in the finite sum (10.2), and ε is chosen as a function of t at the end. No limit ε → 0 is interchanged with an integral. The pole contributes 2·Res.

**10.3, main term. VALID.** (4/(π²κ\_\*))·(π/2)² = 1/κ\_\*. By (0.8), ∫\_Λ∫\_0^∞P D^{2δ−2}dD dμ = (π/2)m̃^BR(Φ̄\_1), where the integral over D > 0 of Φ̄\_1^♯ is the integral of Φ̄\_1 over both signs of D; similarly for BR\_\* with |c|^{2δ−2}. The unit vector |G\_q|^{−1/2}1 gives m̃^BR(Φ̄\_1) = |G\_q|^{−1/2}m\_q^BR(ψ\_1), and |G\_q|κ\_\* = m\_q^BMS(Γ(q)\G). So the main term is the one of Oh–Winter, also in the normalisation. Scaling the density or all measures does not change the statement.

**10.4 and the Theorem. VALID.** The three errors (1+t)e^{−t}, (1+t)ε, ε^{−2}e^{−a\_2t} are balanced by ε = ε\_Qe^{−a\_2t/3}; η = a\_2/4 depends only on Γ. For 0 ≤ t ≤ t\_Q the trivial bound has the factor |G\_q| too (|G\_q|²/|G\_q| for the main term). So the estimate holds for all t ≥ 0; t need not be large compared with log q. The power of q is 3 and comes only from ‖Φ\_1‖‖Φ\_2‖ ≤ C\_Q|G\_q|‖ψ\_1‖‖ψ\_2‖. According to Oh–Winter (Remark 1.2(2)), q³ would be optimal.

### Section 11. Requested points

**VALID.** All statements agree with the proofs. The list of places where q enters is complete.

### Section 12. BMS form

**Proposition 12.1. VALID.** ds = 2dc/|c| = 2dd/|d| at fixed end points; dμ(x) = |c\_w|^{-2δ}|x′−ξ|^{-2δ}dμ(x′) for x′ = wx; d(k) = D(y−η)/(y−x). The comparison of (12.1) with (12.2) is done separately on the supports of both integrands, as it must be, and all denominators are bounded below there. P^B, R^B are C¹ with compact support: the integrands vanish for |x′−ξ| \< c\_Q′ resp. |η−y| \< c\_Q′, so one may differentiate under the integral. With z = 2(s−δ) the exponents D^{2(s−δ)−1}, c^{2(s̄−δ)−1} and the factor 2/(πi) are right. The residue gives 4·½·½ = 1. t\_Q is increased a finite number of times; η does not change. As stated the constant depends on Q; see correction T1.

---

## 4. Second derivations

### 4.1 The L² contraction without the modified majorant (replaces Lemma 6.3)

This is the critical step: here the gain of a single pair of branches on small windows must become a contraction, with constants independent of ρ, and the new majorant must lie in the cone again. I derive it in another way, without cut-off functions, without β and without the constant ς.

Constants as in 6.1. Put τ = e^{C\_1|σ−δ|N}. Let 𝒞\* be the set of pairs (H,h), H ∈ C¹(I;V), h: I → (0,∞), with |H| ≤ h, |H′| ≤ E|b|h and h(x′) ≤ e^{E|b||x−x′|}h(x) for x, x′ in one interval I\_j (h need not be differentiable). For such pairs (6.3) holds, and the proof of Lemma 6.2 uses only (6.3) and |(H∘α\_k)′| ≤ ϰ|b|h∘α\_k. So Lemma 6.2 holds for 𝒞\*, and the windows W^m are defined as before.

*Claim.* For (H,h) ∈ 𝒞\* there is h\* with (L̂\_s^NH, τh\*) ∈ 𝒞\* and ∫h\*²dν ≤ (1−c\_\*c\_W)∫h²dν, where c\_\* = min(ς\_0c\_N, 1−e^{−(11/16)Eε\_2}).

*Proof.* Let G = (L^N(h²))^{1/2} and, for x ∈ I\_j,

u = max( |L̂\_s^NH|/τ, |(L̂\_s^NH)′|/(τE|b|), G/2 ),  h\*(x) = max\_{y∈I\_j} e^{−E|b||x−y|}u(y).

(a) u ≤ h\*, h\* > 0, and h\*(x′) ≤ e^{E|b||x−x′|}h\*(x) by the triangle inequality. So (L̂\_s^NH, τh\*) ∈ 𝒞\*.

(b) u ≤ G on I: |L̂\_s^NH| ≤ τL^Nh ≤ τG, and |(L̂\_s^NH)′| ≤ (C\_3(1+|b|)+E|b|/4)τL^Nh ≤ ½E|b|τG.

(c) u ≤ (1−ς\_0c\_N)^{1/2}G on W^m: by Lemma 6.2, |L̂\_s^NH| ≤ τ∑\_wβ\_wĴ\_{w,δ}h∘w there, with β\_w = 1−ς\_0 for w = α^m and β\_w = 1 otherwise. By Cauchy–Schwarz this is ≤ τ(1−(1−(1−ς\_0)²)Ĵ\_{α^m,δ})^{1/2}G ≤ τ(1−ς\_0c\_N)^{1/2}G. The other two entries of u are ≤ G/2, which is smaller.

(d) G(y) ≤ e^{(5/16)E|b||x−y|}G(x) for x, y ∈ I\_j: Ĵ\_{w,δ} changes at most by the factor e^{C\_3|x−y|}, C\_3 ≤ E|b|/8, and h(wy)² ≤ e^{½E|b||x−y|}h(wx)² since C\_2θ^N ≤ ¼.

(e) By (d), h\*(x) ≤ G(x)·max\_y e^{−(11/16)E|b||x−y|}u(y)/G(y). So h\* ≤ G by (b). If x ∈ ½W^m, then y ∈ W^m contributes at most (1−ς\_0c\_N)^{1/2} by (c), and y ∉ W^m has |x−y| ≥ ε\_2/(2|b|) and contributes at most e^{−(11/32)Eε\_2}. So h\*² ≤ (1−c\_\*)G² on ½W^m.

(f) ∫G²dν = ∫h²dν, the W^m are disjoint, and the doubling argument of the text applies to g = G² (it needs only (d)): ∫G²dν ≤ c\_W^{−1}∑\_m∫\_{½W^m}G²dν. So ∫h\*²dν ≤ (1−c\_\*c\_W)∫h²dν. □

With this claim in place of Lemma 6.3 the rest of 6.4 is unchanged. So Proposition 6.1 does not depend on the particular choice of the majorant.

### 4.2 The BMS mass and the main term

*Mass.* By Proposition 8.1 (with A, B close to indicator functions) ∑\_{|c\_w|≤T}A(w∞)B(w^{−1}∞) \~ μ(A)μ(B)T^{2δ}/(δκ\_\*). For w ∈ F, ‖w‖² = a²+b²+c²+d² = c\_w²(1+(w∞)²)(1+(w^{−1}∞)²)+O(1), and 2cosh d(i,wi) = ‖w‖². So #{w ∈ F : d(i,wi) ≤ R} \~ e^{δR}(∫(1+x²)^{−δ}dμ)²/(δκ\_\*) = |μ\_i|²e^{δR}/(δκ\_\*). Roblin's orbital counting theorem has |μ\_i|²e^{δR}/(δ|m^{BMS}|) here, with the BMS measure of Γ̄\PSL\_2(ℝ) in the same normalisation. So |m^{BMS}(Γ\G)| = κ\_\*, in agreement with Lemma 7.3. (I quote Roblin from memory and only as a cross-check.)

*Main term.* The same counting statement says that the points (w∞, w^{−1}∞, |c\_w|) have the asymptotic density κ\_\*^{−1}dμ(ξ)dμ(η)2r^{2δ−1}dr. Insert this in (9.8), for even functions, with r = e^{t/2}|c||D| at fixed c. Then 2r^{2δ−1}dr/(re^{t/2}|c|) = 2e^{(δ−1)t}|c|^{2δ−2}|D|^{2δ−2}d|D|, and the sum becomes

(4/(π²κ\_\*))e^{(δ−1)t} ∫∫∫Φ\_1(ξ,u,D)|D|^{2δ−2}du dD dμ(ξ) · ∫∫∫Φ\_2(η,c,d)|c|^{2δ−2}dd dc dμ(η) = (4/(π²κ\_\*))(π/2)² e^{(δ−1)t} m̃^BR(Φ\_1)m̃^BR\_\*(Φ\_2),

which is (10.7). The same computation for (12.1) gives (4/κ\_\*)·½m̃^BMS(Φ\_1)·½m̃^BMS(Φ\_2), as in Section 12.

---

## 5. Attempts to break the statements numerically

Own code (Python, floating point; evidence, not proof; the scripts are in the folder `checks/second-proof-audit-2`). Test group of the text, Γ = ⟨±e, (2,3;1,2), (6,35;1,6)⟩.

1. δ = 0.32060444439, κ\_\* = 0.83690587 for μ(Λ) = 1; both agree with Section 15.
2. Lemma 7.3 with a geometric fundamental domain (length of each geodesic inside the domain bounded by the four isometric circles, integrated against m\_2): 0.8369058707931453, against κ\_\* = 0.8369058707931463.
3. (8.2) with s = 0.31+2.7i, ϑ = 1 and a random 3-dimensional unitary representation: both sides agree to 2·10^{−15}. Residue: Z\_n(δ) → μ(A)μ(B)‾/μ(h\_0) for complex test functions (n ≤ 9).
4. Proposition 9.3 with signs: for five words with c\_w > 0 and c\_w \< 0, ϑ = 0 and 1, and functions without symmetry, the three-dimensional integral F\_t(w) and the one-dimensional leading term agree with relative error O(e^{−t}).
5. Haar form for q = 1 with functions that are neither even nor odd. The quotient converges slowly and oscillates (between 0.48 and 1.68 for 6 ≤ t ≤ 12; 0.74 and 1.25 at t = 22, 24). The reason is a resonance at s−δ = −0.0215±2.317i, not an error: a fit with a free constant term and the computed resonances on t ∈ [18,35] (all words with |c\_w| ≤ 10⁸) gives the constant 0.999, with residuals ≤ 0.005. The theorem claims no more than some η > 0; numerically, η cannot exceed about 0.0215 for this group.
6. Spectral radius of L\_{δ+ib} on grids (1 ≤ b ≤ 48, step 0.5; 1 ≤ b ≤ 12, step 0.02): at most 0.943 (ϑ = 0, near b = 2.5) and 0.70 (ϑ = 1). Proposition 6.1 claims a uniform bound for *every* unitary representation of F, so I tried to cancel the oscillation with ρ: the maximum of the spectral radius over all characters of F, for b = 1, 2, 4, 8, 16, 32, 48, is between 0.74 and 0.89 and does not approach 1 for large b; a search over representations in U(2) for b = 4, 8, 16, 32 gives at most 0.83.
7. q = 25 (not square-free), 5, 11, 35: growth rates of the operators twisted by the functions with sum 0 on the primitive vectors mod q, ϑ = 0, 1, five values of b ≤ 3.7: between 0.60 and 0.87; q = 25 is not worse than 5. The distribution of sgn(c\_w)w over G\_25: the relative deviation of the even and of the odd part falls like a power of T.
8. Count of the words with |c\_w| ≤ T for T = 10⁵, …, 10⁸: 5902, 26734, 113480, 502594, quotients 0.985, 1.020, 0.989, 1.0004, as in Section 15. The remark that for q = 7 two of the sets S\_{𝒱\_{a,j}} generate only a subgroup of order 12 is correct. I reran copies of the scripts in `checks`; the values that I obtained agree with those in the text (all scripts except `ps.py` and `count.py`, for which I used my own code).

None of these tests contradicts a statement of the text.

---

## 6. Corrections (all optional for the proof)

In each pair the old text occurs exactly once in the file.

**T1 (text, Section 12). Constant in the BMS form.** Not an error. Oh–Winter's Theorem 1.5 has a constant that depends only on Γ; the addition gives this.

Old:
```
Conclude as in 10.3, 10.4. □
```
New:
```
Conclude as in 10.3, 10.4. □

*The constant.* C<sub>Q</sub> can be replaced by a constant that depends only on Γ, and the supports need not be compact. The support of m<sup>BMS</sup>, the set of all Γg with g<sup>±</sup> ∈ Λ, is compact and invariant under a<sub>t</sub>. Fix a function ζ<sub>0</sub> ∈ C<sub>c</sub><sup>∞</sup>(Γ\\G) that is 1 on it. If ψ<sub>1</sub>, ψ<sub>2</sub> are replaced by ζ<sub>0</sub>ψ<sub>1</sub>, ζ<sub>0</sub>ψ<sub>2</sub>, the integrals do not change and the C<sup>1</sup> norms grow at most by a factor that depends on ζ<sub>0</sub>; so the proposition with Q = supp ζ<sub>0</sub> applies.
```

**T2 (text, 0.4). Convention for C\_Q.** C\_Q changes from line to line (Lemma 9.2, supports of Ψ\_i, P\_ε), while c\_Q is fixed (it defines χ\_\* and ε\_Q). The text does not say so.

Old:
```
Constants that depend also on the compact set Q are written C<sub>Q</sub>, c<sub>Q</sub>.
```
New:
```
Constants that depend also on the compact set Q are written C<sub>Q</sub>, c<sub>Q</sub>; C<sub>Q</sub> may change from line to line, c<sub>Q</sub> is fixed in Lemma 9.2, and t<sub>Q</sub> is increased in Section 12.
```

**T3 (text, 0.1; not my part). Reason for δ \< 1.** It is used in Lemma 1.1 and stated without a reason.

Old:
```
Λ is its limit set and δ ∈ (0,1) its critical exponent.
```
New:
```
Λ is its limit set and δ ∈ (0,1) its critical exponent (δ < 1 because Γ has no parabolic elements, hence has infinite index in SL<sub>2</sub>(ℤ) and is not a lattice).
```

**S1 (sheet). Scope of the second proof.**

Old:
```
found a second complete proof with \(C=3\)
```
New:
```
found a second complete proof of the asymptotic formula, with \(C=3\), and of exponential mixing for the Bowen--Margulis--Sullivan measure
```

**S2 (sheet). What the second proof does not cover.**

Old:
```
\texttt{SECOND-PROOF.md}).
```
New:
```
\texttt{SECOND-PROOF.md}); it does not treat Theorem~2.15 of Oh and Winter, but proves a bound of the same type for the transfer operators of a Schottky coding.
```

**S3 (sheet). A count that can be misread.** Oh–Winter state Theorems 1.3 and 1.4 (resonances, Selberg zeta function) for square-free q too; so 1.5 and 2.15 are not "the other two" theorems with this condition.

Old:
```
The other two theorems of Oh and Winter that need square-free moduli also hold for all these \(q\):
```
New:
```
Two other theorems that Oh and Winter state for square-free moduli also hold for all these \(q\):
```

**S4 (`project_status.yaml`, entry P382; not one of the two files of the object).** The entry names Theorems 1.1, 1.5 and 2.15 and then the second proof without its scope.

Old:
```
(the reconstruction is a second proof with exponent C = 3)
```
New:
```
(the reconstruction is a second proof of the asymptotic formula, with exponent C = 3, and of the form for the Bowen-Margulis-Sullivan measure, not of Theorem 2.15)
```

---

## 7. Verdicts

| item | verdict |
|---|---|
| Section 6.1 (constants), (6.2) | VALID |
| Lemma 6.2 | VALID |
| Lemma 6.3 | VALID |
| Proposition 6.1 | VALID |
| Corollary 6.4 | VALID |
| Lemma 7.1 | VALID |
| Proposition 7.2 | VALID |
| Lemma 7.3 | VALID |
| Proposition 8.1 (T), (U), dependence on s | VALID |
| Lemma 9.1, splitting 9.2 | VALID |
| Lemma 9.2 | VALID |
| Proposition 9.3 | VALID |
| Section 10 (mollification, contour, main term, conclusion), Theorem with C = 3, all t ≥ 0 | VALID |
| Section 11 | VALID |
| Proposition 12.1 | VALID (constant depends on Q, as stated; T1 removes this) |
| **Sections 6 to 12 as a whole** | **VALID** |

**Limits of this audit.** The Theorem depends on (Q1) to (Q6) as quoted and on Sections 1 to 5, which I read and found correct but which the other auditor has to judge. The quoted theorems themselves were not checked. The numerical tests are not part of the argument.
