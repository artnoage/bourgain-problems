*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is the first version of `NOTE-GENERAL-POTENTIALS.md`; the findings F1 to F6 are carried out there. The programs are in `checks/audit-a-general`. sha256 of the original report: ae20f73df040e6984f774a474e95fd5a24b1d16674867fcf414a84b142d72018.*

# Audit A of `NOTE-GENERAL-POTENTIALS.md`, Sections 1–13

Object: `RESULT-GENERAL-V.md`, version 1 (sha256 e6d0ea3472984c2437537ac4bf0633d175822740f92745cf08b9dfeef4c6f9fd), with [V1] = `RESULT-V1.md` (sha256 9e9cdf0ed423cca54ed65cf491a31edeadee7c93c20a589bbb9ac5d82544eeaf). Date: 30 December 2026.
My part: Sections 1–3, Part I (Sections 4–10, Theorem R, Theorem 1), Sections 11–13, and the interface to Sections 14–19.

## 1. Result

**The part as a whole: VALID.**
Every lemma, proposition and theorem proved in Sections 4–13 is **VALID**. I found no gap, no wrong constant, no circular choice of scales and no hidden assumption. No mathematical correction is necessary.

Theorems 2 and 3, Corollaries 4 and 5 and Proposition 6 are only *stated* in my part; the statements are well posed, their proofs belong to audit B. What my part contributes to them (Theorem R, Lemmas 13.1–13.6) is VALID.

What I recommend:
- **F1** (literature; should be added before the text is shown to experts): the one-particle formula (11.6) has close relatives in papers of 2024–2026 that are not cited. The two-particle results are not affected.
- **F2–F6**: five small points of wording.
- **S1, S2** (optional, with proofs, Section 9): the exceptional energy is really necessary for a class of pairs v₁, v₂, not only for the method; and for v_i = λv₀^{(i)}, λ large, the set 𝔼(ω) is empty unless v₂ is, up to an additive constant, a translated or reflected copy of −v₁. S2 sharpens the last statement of Corollary 5.

## 2. How I checked, and the limits

- Seven complete line-by-line derivations of Sections 1–13, the last four with every number recomputed; then an eighth one of Sections 4–13 and of Propositions 4.1, 5.1 of [V1] from the texts alone, without my notes, with the same result. Where the text says "as in [V1]" I opened [V1]; Propositions 4.1 and 5.1 of [V1] were re-derived, because Theorem 1 needs them.
- Every quoted result was compared with the named version of the source (Section 4).
- Numerical experiments (Section 8). They are evidence only and are used in no proof.
- Limits. All readings are by the same reader. Goldstein–Schlag, Ann. of Math. 154 (2001), was not available to me; the text says the same and quotes it only through Han–Zhang, Theorem 1.5. I followed Sections 14–18 once with a pencil, because the interface depends on them; I saw no error, but this does not replace audit B. The experiments use floating point arithmetic.

## 3. Verdicts

Standing dependence. Part I: C, c depend on v₁, v₂, h₀, C_int, γ₃, σ₀. Part II: C, c depend on v, ω, h_* and the radii r₀ < r₀⁺ < r₀⁺⁺. Below I list what is more special. Nothing depends on E, e, θ, U, W or on scales unless this is said.

### Sections 1–3

| Item | Verdict | Comment |
|---|---|---|
| Section 1, definitions | VALID | Periodicity in ω, θ; ‖H‖ < E_max because ‖Δ‖ = 4; the convention "null = outer measure 0" is used consistently. |
| Section 2, statements | well posed | Order of quantifiers is right: ε₀ first, then θ, U, W (and δ), then the null set of ω. The remark after Prop. 6 is right (outer measure is continuous along increasing sequences). |
| (Q5)–(Q8) | quoted correctly | See Section 4. |

### Part I

| Item | Verdict | Constants depend on | What I recomputed |
|---|---|---|---|
| Sec. 4 (i), (ii) | VALID | countable union over i; γ₃ = σ₀ = 1/i | ε₀ from the smallest i; the null set is a countable union |
| (5.1)–(5.5) | VALID | (5.1), (5.2), (5.4) absolute; (5.5): M ≥ max(M_*(ω), C(γ₃)) | √2+√2/4 = 1.77 ≤ 2; (2M+3)² sites; degree 2(2M+1)²; e^{−4γ₃M}+e^{−2γ₃M}/16 ≤ ¼e^{−2γ₃M} |
| Lemma 5.2 | VALID | M ≥ C(γ₃) | 9/16+1/4 ≤ 1 |
| Lemma 6.1 | VALID | absolute | m ≤ 12.97Ξ; Harnack ratio 2; integral 1.414 ≤ 2; 26KΞ+3Ξ ≤ 30KΞ |
| Lemma 6.2 | VALID | C₇(C_V, ρ₀, γ₃) | d ≤ 𝔪 by injectivity of the restriction; ‖A₁₁^{−1}‖ ≤ 4/(3η²); r/8 ≥ e^{−4γ₃M₀}; measure ≤ 18e^{−K} |
| Lemma 6.3 | VALID | N ≥ C(C_V, ε₁, γ₃) | 0.8+0.05+0.0962−1 < 0; 0.9·21/20 = 0.945 < 1; c₃/20 = 0.0048 > ϖ; at most 36pl_j bad radii |
| Lemma 6.4 | VALID | as 6.3 | (γ′−γ_N)N ≥ cN^{1−ε₁ϖ}, since ε₁ϖ < ϖ₁ |
| Lemma 7.1 | VALID | ε_a(C_int); M ≥ C(ω) only through the constant c in DC(c) | 2πe/50 = 0.34 < ½; total degree 100M², semialgebraic degree CM⁴; four translates; L^{0.78} |
| Prop. 7.2; 𝗆(ω), ε₀(ω) | VALID | ε₁(C_int, σ₀); M₂(ω) through M_*(ω) and c(ω) only | (7.3); 0.04+0.8+0.04 < 0.9; at most 9N³ squares; σ ≤ c₃/30 < c₃/25 |
| Prop. 8.1 (i) | VALID | N ≥ C, independent of 𝗊 | 4N³(2N+1)⁴ zeros of the discriminant; 18/𝖶; CN^{−92} |
| Prop. 8.1 (ii) | VALID | N ≥ C(𝗊) | σC₄ ≥ 3; M̃ ≤ C(log 𝖶)^{1/2}; 5ρ₀ = 5h₀/8 < h₀ |
| Borel–Cantelli, Fubini | VALID | F depends on U, W | every section F(θ) is null |
| 9.1 | VALID | rate γ₃/20 uniform; C′_ψ depends on ψ, ω, θ, E | more than N^{1−ε₁}/50 annuli; 1/8 > 1/10 |
| 9.2 | VALID | – | spectral measure and generalized eigenfunctions |
| 9.3 = **Theorem R** | **VALID** | see (a) in Section 5 | |
| Sec. 10 = **Theorem 1** | **VALID** | | [V1], Props. 4.1, 5.1 re-derived; final contradiction M^b/5 ≤ C(2M^{σ₀})^{36} with σ₀ = b/72 |

### Part II, Sections 11–13

| Item | Verdict | Constants depend on | What I recomputed |
|---|---|---|---|
| 11.1, Lemma 11.1 | VALID | – | continuity principle for the Thouless formula; slope 0 on the connected set C∖Σ |
| Lemma 11.2, choice of radii | VALID | v, ω (compactness) | slope 2π at 0+ on Σ and convexity |
| Lemma 11.3, (11.2), (11.3) | VALID | – | |
| Lemma 11.4 | VALID | α, C: v, ω, radii | Poisson integral; dyadic bound for w |
| (11.5), (11.6) | VALID | – | all signs; almost Mathieu check: ℓ = log λ, a constant |
| Lemma 11.5 | VALID | c₂(v, ω, radii) | |
| 11.5 (losses), (11.7) | VALID | γ, C₀, A₀ of (Q7) on 𝖪 | |
| Lemma 12.1 | VALID | C₉ depends on C₀ and on the Diophantine constant (A₀ ≥ 1 is used); not on e, q, B, N, H, M₁, η, y* | (12.2); 3C₀θ′ = 1/24; the final inequality is false: 0.840 > 0.027, 1.681 > 1.027, 2.521 > 2.027 for q = 1, 2, 3 |
| Lemma 13.1 | VALID | C₁₀(C₉, C₀, A₀) | 3log(1/t)−10K |
| Lemma 13.2 | VALID | m ≥ C(γ, C₀, A₀) | |
| Lemma 13.3 | VALID | M ≥ C(γ, C₀, A₀) | |
| Lemma 13.4 (a), (b), (c) | VALID | C₁₃(C₀); "m large" also on κ | Blaschke factor ≤ 2.91t/r′; r₁ exists because r′/10 < r′/8 |
| Lemma 13.5 | VALID | C₁₅ = 8/c₂, C₁₆ = C₁₃+1; "m large" also on κ | 8η_m/Im e; the path stays in D(e₀, r″): 0.559+0.125 < 1; η_m^{α/3} ≤ ε_m |
| Lemma 13.6 | VALID | M ≥ C(κ) | n₀^{(1)}+n₀^{(2)} ≤ 2 |

## 4. Quoted results

- **(Q5)** Bourgain–Kachkovskiy, arXiv:1811.09692v2, Theorem 5.1 and Remark 5.2: hypotheses, degree convention (number of polynomials times maximal degree), constant C(1+c^{−10}) and exponent 3/4+3δ₀ are as quoted. I re-read their proof and re-derived the parallelogram step with the comment in the Appendix of [V1].
- **(Q6)** Avila, arXiv:0905.3902v1, Section 1.3: Theorems 5, 6, Remark 3, openness of UH, pluriharmonicity: as quoted.
- **(Q7)** Goldstein–Schlag, arXiv:math-ph/0501005v2: (3.2), (3.8), (4.1), Prop. 4.3, (4.4), Cor. 4.4: as quoted. The derivation of (F1), (F2) in the bracket is right, and the constants are uniform on 𝖪.
- **(Q8)** Han–Zhang, arXiv:1803.02035v2, Theorem 1.5 and p. 2: as quoted.
- [GJY], arXiv:2308.09321v1, Definitions 1.1, 1.2, Examples 1.2, 1.3, Corollary 4.1: as used.
- Theorem 1 also needs (Q1)–(Q4) of [V1]. I compared them: Avila–Jitomirskaya arXiv:math/0503363v1, (2.10)–(2.14), Theorem 2.1, and arXiv:0805.1761v1, Theorem 1.2; Leguil–You–Zhao–Zhou arXiv:1712.04700v1, Theorem 1.1; Ge–You–Zhou arXiv:1901.04258v2, Definition 1.1, Prop. 6.2, proof of Theorem 7.1. All fit.

## 5. The seven points of the instructions

**(a) Theorem R.** (LD) enters at one place only: (5.5), used in Prop. 7.2 for M₂(ω) ≤ M ≤ M₂(ω)^{1/ε₁}+1. There it is needed for all phases (the site n is moved to 0, so the phase is θ+nω), for all e with ¼ ≤ max|e_i| ≤ 4, for all E ∈ 𝓔(ω), and with the exceptional measure e^{−M^{σ₀}}: exactly the hypothesis. The set in (5.5) is measurable and contained in the exceptional set of (LD), so (LD) may be read with outer measure. The large range of e is needed because in Section 8 the direction is e = x/𝖶 with 𝖶/4 ≤ |x| ≤ 4𝖶.
ε₀(ω) = e^{−𝗆(ω)}, and 𝗆(ω) is bounded in terms of M_*(ω), the Diophantine constant of ω and v_i, h₀, C_int, γ₃, σ₀. It does not depend on U, W, θ, because (7.1), (7.2) are required for *all* U ∈ 𝒰(C_int), W ∈ 𝒜(h₀) below the threshold.
W in both variables is harmless: it enters through holomorphy (Lemma 6.2), a sup bound (Lemma 5.2), and Fourier truncation (degree 100M² in Lemma 7.1; exponents up to 2N³ in Section 8). No separation of variables is used after (LD).

**(b) Section 7.** The scales M₂ ≤ M ≤ M₂^{1/ε₁}+1 are done with U = W = 0 and Lemma 5.2; every N > M₂^{1/ε₁} uses only M₀ = ⌈N^{ε₁}⌉ and M̃, and M₂ ≤ M₀ ≤ M̃ < N. So the induction is well founded, and U enters only through the number (2M+1)^{C_int} of patterns, which is absorbed by L^{0.02} with ε_a = ε_a(C_int). The exponents: γ_M decreases to γ₃/2, and the loss CN^{−ϖ₁} in one step is smaller than the gain cN^{−ε₁ϖ}. The exceptional set e^{−N^σ} reproduces itself.

**(c) Section 8.** The energy is eliminated along ω = ω₀+s/𝖶. A trap would be that E_j^{N′}(ω) leaves 𝓔(ω) when ω moves, or that (7.1) is needed at ω ≠ ω₀. It is avoided: the operator is frozen at ω₀ and the energy at E_j^{N′}(ω₀,θ) ∈ 𝓔(ω₀), with error 𝖶^{−1/2}. So no regularity of ω ↦ 𝓔(ω) and no measurability of Ω₀ or 𝗆 is needed. Eigenvalue crossings are excluded by 𝒵_N, uniformly in θ; the count of zeros of the discriminant is right. (Q5) is used at every θ, because (7.1)_M holds at every θ.
The null set of ω depends on θ, U and W (and on δ in Theorem 2). What is proved is "for every θ, for a.e. ω" and, by Fubini, "for a.e. ω, for a.e. θ". It is *not* "for a.e. ω, for all θ"; the text never claims this.

**(d) Section 9.** The annulus is found by counting fairly good sites, so no decay of ψ is assumed. Part (b) of the definition holds with one rate γ₃/20 for all E ∈ int 𝓔(ω) and all ψ. Part (a) follows from (b) and 9.2. The interior of 𝓔(ω) is needed because the box eigenvalue is only close to E.

**(e) Section 11.** Acceleration one is assumed only on Σ. In a complex neighbourhood it gives slope 2π *not near y = 0* but on a fixed interval [y_a, y_b]; that is what convexity, continuity and compactness give, and it is all that is used. ℓ is harmonic across R, also at gap edges, because A_e(·+iy) is UH for y in (y_a, y_b). w is only α-Hölder at gap edges (square-root behaviour), and only this is used. I checked the signs in (11.6) by hand and numerically, including the sign of a.

**(f) Section 12.** The count is made for the Riesz mass of log‖M_N‖, not for zeros of determinants. This matters: determinants have a bounded number of zeros at wrong heights, coming from the ends of the block (seen in Experiment B); norms do not. All constants are uniform in e, in the block and in the position of the points; repeated points are allowed.

**(g) Section 13.** (13.5) holds for *every* real e with |e−e₀| ≤ r_* around any real e₀ with dist(e₀,Σ) ≤ r₀ at which W₀ is bad: on the spectrum, at gap edges and in gaps. There are no exceptional energies in Lemma 13.5. If two zeros are close to each other on the real axis, no label is given to a single zero; the comparison of P and P̂ avoids this. In a gap (13.5) also gives l(e) ≤ 2πε_m, so bad windows occur only very close to the spectrum.
Exceptional sets that are used later: the phases Exc with two far bad windows (|Exc| ≤ ε_m^{1/2}, Lemma 14.3), the finite set 𝔼(ω) of (16.1), and the set of t in Prop. 17.1. All of them come after Section 13.

## 6. Interface and order of choices

Part II delivers (LD) in Prop. 17.1, for ω ∈ 𝔄(v₁)∩𝔄(v₂)∩DC_♯ ⊂ DC_\*, with γ_LD = c₆/2, σ₀ = c_A/(8B₀), M_\* = M_\*(ω,δ), for the compact set 𝓔(ω) = {|E| ≤ E_max, dist(E,𝔼(ω)) ≥ δ/2}, uniformly in E, θ and e. This is what Theorem R needs. Energies |E| ≥ E_max are treated at the end of Section 10.

Order of choices: (1) v_i, ω; radii, y_a, y_b; (2) γ, C₀, A₀, c_A, α, c₂, C₉, C₁₀; (3) δ, then C_F, B₀; (4) κ = c_A/(4B₀) ≤ c_A/4, then C₁₃, C₁₆, "m large"; (5) M_*(ω,δ); (6) the class i of Section 4, then σ, ε_a, ε₁, M₂(ω), 𝗆(ω), ε₀(ω,δ); (7) U, W, θ; (8) N large and the null set of ω. No later choice influences an earlier one.

Sections 14 and 17 use Lemmas 13.1, 13.2, 13.3, 13.5, 13.6 exactly as they are proved.

## 7. Second derivation of the critical step

The critical step is that the phases of bad windows are Re ϑ_ς(e)+const with the explicit ϑ_ς of (11.5). For rational frequency this is an *exact* identity with a short proof that uses neither the mass lemma nor cluster functions.

Let ω = p/q in lowest terms, T_E(z) = tr M_q(z,E), y > 0. Let 𝒪 ⊂ C be open, connected, symmetric to R, with 𝒪⁺ connected, and suppose that for E ∈ 𝒪 the function T_E has no zero on Im z = y and T_E(x+iy)e^{2πiq(x+iy)} has winding number 0 along [0,1/q] (this is "slope 2π at height y"). By T_Ē(z̄) = conj T_E(z) the same holds on Im z = −y with e^{−2πiqz}.

*Facts.* T_E(z+1/q) = T_E(z), since M_q(z+ω) is conjugate to M_q(z). For real θ, T_E(θ) = ∏_j(E−μ_j(θ)), where μ_1(θ) < … < μ_q(θ) are the eigenvalues of the q-periodic operator with Bloch factor i; they are real, simple and analytic. Let 𝒩_q(E) = ∫₀¹q^{−1}#{j : μ_j(θ) ≤ E}dθ, ν_q = d𝒩_q. For E ∈ 𝒪⁺ put

  w_q(E) = ∫₀^{1/q}log T_E(x)dx = ∫log(E−s)dν_q(s), 𝓦_q(E) = ∫₀^{1/q}log(T_E(x+iy)e^{2πiq(x+iy)})dx, 𝓦_q^♯(E) = conj 𝓦_q(Ē).

These are the objects of 11.4: Re w_q = L_q, w_q(E+i0) = L_q(E)+iπ(1−𝒩_q(E)), Re 𝓦_q = ℓ_q.

*Claim.* For E ∈ 𝒪⁺ there is, in each cell of length 1/q, exactly one zero z₊(E) of T_E with 0 < Im z < y and one zero z₋(E) with −y < Im z < 0, and with real constants c_±

  z₊(E) = (i/2π)(w_q(E)−𝓦_q(E))+c₊, z₋(E) = −(i/2π)(w_q(E)−𝓦_q^♯(E))+c₋.  (*)

*Proof.* On R all factors E−μ_j(x) lie in the upper half-plane; so T_E has no real zero and winding number 0 along R. The argument principle gives the number of zeros. By the residue theorem and periodicity

  z₊′(E) = −Res_{z=z₊}∂_E log T_E(z) = −(1/2πi)(∫_cell on R − ∫_cell on R+iy)∂_E log T_E dx = (i/2π)(w_q′(E)−𝓦_q′(E)),

and in the same way z₋′ = −(i/2π)(w_q′−𝓦_q^♯′). By Jensen's formula Im z₊ = (L_q−ℓ_q)/2π, so c₊ is real; similarly c₋. ∎

So z_ς = ϑ_ς+c_ς, i.e. Lemma 13.5 in the upper half-plane with error 0. The boundary values on R are (11.6): z_ς(E) = ς(𝒩_q(E)−1)/2+a_q(E)+iςl_q(E)/2π+c_ς.

*Independent check on R.* If T_E has two different real zeros in a cell, then θ ↦ #{j : μ_j(θ) ≤ E} jumps only there, by exactly ±1, because the μ_j are simple. So the distance of the two zeros is 𝒩_q(E) mod 1/q; one zero moves to the right and the other to the left when E grows. In a gap the zeros are conjugate, 𝒩_q is constant, and Jensen's formula gives |Im z| = l_q/2π. The zeros repeat with period 1/q, i.e. along the orbit; so the mass per unit of N at one height is the number of types. This is the content of the mass lemma in the periodic case.

*Irrational ω (sketch).* The same contour integral for P_N(z,e) = det(e−h_{[0,N−1]}(z)), Im e > 0, gives N^{−1}Σ_{0<Im z_j<y}z_j′(e) → ϑ₊′(e). By the mass count all but o(N) of these zeros are exponentially close to translates ζ₊(e)−jω of one cluster zero. So ζ₊′ = ϑ₊′. This is a second route to the real part in 13.5, by residues instead of Cauchy–Riemann.

*Numerical confirmation.* (*) at 160 complex energies for 8/13, 13/21, 21/34 and non-even v: error ≤ 3.1·10^{−15} (Experiment J). Real energies, 72 values: error ≤ 6·10^{−16} (Experiment E).

## 8. Attempts to break the statements

**Exact solutions.** See S1 in Section 9: if v₂ is, up to a constant, a translated or reflected copy of −v₁, there is an explicit bounded solution that does not decay. For λ₁ = λ₂, θ₂ = θ₁+1/2, U = u·1(n₁ = n₂) it has the energy E = u ([V1], Remark (2)). I tried to turn it against Theorem 1 with |u| ≥ δ/2 and |u| ≤ ε₀(ω,δ). This fails: for |u| ≥ δ/2 the solution contradicts (7.1)_M at the energy u (direction e = (1,1), every t; by (5.2) the site 0 is never M-good), so the definition of 𝗆(ω) forces ε₀(ω,δ) < δ/2. Consistent.

**Degenerate cases.** U that does not decay off the diagonal; W in both variables; v₁ = v₂ even; v(x+1/2) = −v(x); odd v; energies in gaps, at gap edges, in gaps of the sum of the spectra; both zeros of the cluster function close together (n₀ = 2); d = 0 in Lemma 6.2; cluster functions that vanish identically (excluded by 13.4, Step 3). None gives a contradiction.

**Numerical experiments** (floating point, golden mean unless said otherwise):

| Exp. | Test | Outcome |
|---|---|---|
| A | v = 4(cos2πx+0.15cos(4πx+0.9)), 610/987, 5922 eigenpairs: centre of the eigenvector against (11.6) | median error 6·10^{−6}, maximum 1.8·10^{−5} (resolution of 𝒩: 4·10^{−5}); with a = 0 or −a instead of a: maximum 2.7·10^{−2} |
| B | all zeros of det(e−h_N(z)), N = 34, 89, 233 | 2N zeros, N (±2) near each height y_±(e); a bounded number (block ends) is off by up to 0.044, so norms are needed in 12.1 |
| B2, B4 | zero of the cluster function minus ϑ_ς(e) for complex e | real constant up to 10^{−9}…3·10^{−7}; wrong type: 10^{−2}; two cases n₀ = 2: one zero of each type |
| C | (11.6) for four potentials in the class, two outside | in the class ≤ 1.8·10^{−5}; outside (L = 0, or acceleration 2, at some energies) about 40–47 % of the pairs are off by up to 1.7·10^{−2}: the hypothesis is really used |
| D | two particles, box 53×53, ε = 0.1, five types of U, one W(x₁,x₂) | decay as for U = 0; a few resonant two-peak states; no delocalization seen |
| F | losses inside gaps | largest loss about n₀log(2π/l(e))+O(1), at Re ϑ_±(e)+jω |
| G | explicit non-even model (2λcos+2μsin)/(1−b cos), 4880 eigenvectors | a′ agrees with the closed formula to 7–8 digits; centres within 5.1·10^{−5}; without a: 8·10^{−3} |
| H, L | flat pairs of energy curves | flat only at energies that Theorem 3(b) allows; the pairs of S1 flat; an asymmetric v₀ with third moment 0 not flat, as in S2 |
| I | search for three disjoint bad windows (m = 16, 30; gaps, edges, spectrum) | third loss ≤ 2.6 resp. 6.2, i.e. of size log M′; none found |
| I2 | forced double resonances 𝒩(e) = kω, 35 ≤ k ≤ 150 | two bad windows at distance about k, losses up to 25; third loss ≤ 2.6; as in 13.1 and 13.6 |
| E, J, K | exact identities of Sections 7 and 9 | rounding error only |

## 9. Findings and suggested changes

### Findings

**F1 (literature; no effect on validity; recommended).** *Places:* the remark after (11.6); 19.3. On the spectrum, Re ϑ_±(E) = ±(𝒩(E)−1)/2+a(E) is, up to a constant, the *rotation pair* of L. Ge and S. Jitomirskaya, which they obtain from the dual cocycle. Suggested text:

> "On the spectrum the functions Re ϑ_±(E) = ±(𝒩(E)−1)/2+a(E) are, up to constants, the rotation pair of L. Ge, S. Jitomirskaya, arXiv:2407.08866 (v3 of 29 Nov 2026: Definition 1.2, Theorem 1.11, Theorem 7.1, (7.14), Corollary 7.1; the relation ρ₂−ρ₁ = 𝒩+const is already in v1 of 11 Jul 2024, Theorem 7.1(2)). By the Cauchy–Riemann equations their ∫φ is a+const. D. Fan, X. Li, Q. Zhou, arXiv:2612.44182v1 (28 Dec 2026), Theorem 1.7, describe with it, for α ∈ DC₁ and every E whose resonance exponent is smaller than L(E), all phases for which E is an eigenvalue. The link between the zeros or the Riesz mass of log‖M_n‖ and the acceleration is in R. Han, W. Schlag, arXiv:2212.05988v2, Theorems 1.2, 4.1, 5.1, and in X. Wang, Z. Wang, J. You, Q. Zhou, arXiv:2304.02486v1, Corollary 1.2. New here is the finite-scale form: Lemma 13.5 for all real e near e₀, also in gaps, with error exp(−m^{c_A/2}), without duality and without a non-resonance condition; the mass lemma for norms of blocks with at most two bad intervals; and all statements about two particles."

For Lemma 15.2 (audit B): Theorem 1.4 of Fan–Li–Zhou gives the exact decay rate L(E) of gaps that accumulate at a supercritical type I energy. Lemma 15.2 is weaker in rate but needs only L > 0.

**F2 (wording, trivial).** *Place:* Section 8, first paragraph, and 9.3. *What:* the text says that constants may depend on 𝗊; the reader must think that F_N and F depend on 𝗊. They do not: M, M₀, M̃, F_N and part (i) of Prop. 8.1 are independent of 𝗊. Harmless. *Suggested text:*

> "The sets F_N and F depend on U and W, but not on 𝗊; 𝗊 enters only in part (ii) of Proposition 8.1, through Ω_𝗊 and the lower bound for N. So all the F^{(𝗊)} in 9.3 are the same set."

**F3 (wording, trivial).** *Place:* first line of Lemma 13.5. *What:* "m large" depends also on κ, as is said in 13.4 and 13.6. *Suggested text:* "For m large (depending also on κ) the following is true …".

**F4 (wording, trivial).** *Place:* (Q5). *What:* the degree is "number of polynomials times maximal degree", as in the source; [V1] says "sum of the degrees". The number of polynomials times the maximal degree is at most the square of the sum of the degrees, so only the absolute constant C′ changes. *Suggested text:* one half-sentence, "([V1] uses the sum of the degrees; this changes only C′)".

**F5 (completeness, trivial).** *Place:* Section 10. *What:* measurability of the new T_bad, and the dependence of Theorem 1 on the quoted results of [V1], are not mentioned. *Suggested text:*

> "T_bad is relatively open in [0,1], because the set of t with an admissible g is closed by compactness; so it is measurable. The proof in [V1] uses (Q1)–(Q4) of [V1]; so Theorem 1 depends on these results too."

**F6 (presentation, trivial).** *Place:* Theorem 2. *What:* the order of the quantifiers is right, but the reader may overlook that the null set is not uniform. *Suggested text:* "(The exceptional null set of ω depends on θ, U, W and δ.)" [V1] says this in its Remark (1).

### Optional strengthenings (they concern Sections 18, 19; proofs are mine and should be read by audit B)

**S1 (to 19.1: the exceptional energy is necessary).** *Let s ∈ {+1,−1}, b, E₀ ∈ R and v₂(sx+b) = E₀−v₁(x) for all x. Then E₀ ∈ 𝔼(ω) for every ω ∈ 𝔄(v₁)∩DC_♯. Moreover, for θ₂ = sθ₁+b the function Ψ(n₁,n₂) = (−1)^{n₂} if n₂ = sn₁, Ψ = 0 otherwise, satisfies H_{ω,θ,0,0}Ψ = E₀Ψ on Z²; if s = 1, then H_{ω,θ,U,0}Ψ = (E₀+u(0))Ψ for every U = u(n₁−n₂); if s = −1, the same holds for every U = u(n₁+n₂).* So part (b) of localization fails at E₀ for this θ and every ω. Hence every theorem about all θ has to exclude E₀, whatever the method is.

*Proof.* At a point of the line n₂ = sn₁ the four neighbours are off the line and the potential is v₁(θ₁+n₁ω)+v₂(s(θ₁+n₁ω)+b) = E₀. A point next to the line has exactly two neighbours on it, with opposite signs. All other points are trivial. For the first claim let 𝖣 = diag(1,−1). Then A^{(2)}_{E₀−e}(sz+b) = −𝖣A^{(1)}_e(z)𝖣^{−1}, and for s = −1 one reverses the order of the factors with A_e^⊤ = 𝖣A_e𝖣. So L₂(E₀−e,y) = L₁(e,sy), and ν₂ is the image of ν₁ under x ↦ E₀−x. Hence conj(w₂(E₀−z̄)) = w₁(z)−iπ, ℓ̂₂(E₀−z) = ℓ̂₁(z), a₂(E₀−z) = s·a₁(z)+const, and (11.5) gives (16.1) with μ = s, ς̃ = −sς. ∎

For v₁ = v₂ = v (mean 0) the two cases are the Type II symmetry v(x+1/2) = −v(x) and the Type I symmetry v(θ_s+x) = −v(θ_s−x) of [BK], Section 2.2. 19.1 treats only the first one; sin2πx+c·sin4πx is an example of the second. The solution Ψ for Type II is in [BK], Remark 2.4(5), and with on-site interaction in [V1], Remark (2).

**S2 (sharper form of the last statement of Corollary 5).** *Let v_i = λv₀^{(i)} with v₀^{(i)} as in Corollary 5. If v₀^{(2)}(sx+b)+v₀^{(1)}(x) is not constant for any s = ±1, b ∈ R, then there is λ₁ such that 𝔼(ω) = ∅ for all λ ≥ λ₁ and all ω ∈ DC_♯. Otherwise 𝔼(ω) = {∫v₁+∫v₂} for λ ≥ λ₀.* (Couplings with a fixed ratio are contained: put the ratio into v₀^{(2)}.) For v₁ = v₂ this is the dichotomy asymmetric/symmetric of [BK], Theorems 2.2 and 2.3. It is stronger than the condition on the third moment: v₀ = cos2πx+0.1cos(4πx+φ)+0.1cos(6πx+π/2) with tan φ = −5 is asymmetric, but ∫v₀³ = 0.

*Proof.* The second statement is S1 with Theorem 3(b). For the first one suppose that E_j ∈ 𝔼(ω_j) for some λ_j → ∞. Let κ = ∫v₀^{(1)}+∫v₀^{(2)}. By 18.1 (with r₀ = 5): E_j = λ_jκ, 𝒩₂(E_j−x) = 1−𝒩₁(x), and a₂(E_j−x)−μ_ja₁(x) is constant on an interval that contains Σ₁, with μ_j ∈ {±1}; pass to a subsequence with μ_j = μ. Put x = λ_js. Since ‖h_v−v‖ ≤ 2, 𝒩_i(λ_js) → |{v₀^{(i)} ≤ s}| uniformly. By 18.4 (i) and compactness v₀^{(i)}(z)−E′ is bounded away from 0 for h₂/2 ≤ |Im z| ≤ h₂ and all complex E′ in a fixed neighbourhood of the range of v₀^{(i)}. So, as in 18.4 (iii), for λ large A_{λE′}(·+iy) is UH for these E′ and y, the slope of L(λE′,·) on [h₂/2,h₂] is 2π, ℓ_i(λE′) = L_i(λE′,y)−2πy is defined and harmonic in E′ there, and ℓ_i(λE′)−log λ → ∫₀¹log|v₀^{(i)}(x+iy)−E′|dx−2πy uniformly in E′ and in ω. The derivatives of these harmonic functions converge too. So a_i(λ_js) converges, up to constants, to a function whose derivative is ½Σ1/v₀^{(i)}′(x_±(s)) by the residue theorem, where x_±(s) are the two zeros of v₀^{(i)}−s; this function is the midpoint of the arc {v₀^{(i)} ≤ s}, up to a constant. In the limit the arc {v₀^{(2)} ≤ κ−s} has the length of the arc {v₀^{(1)} ≥ s}, and its midpoint is μ times the midpoint of {v₀^{(1)} ≥ s} plus a constant b that does not depend on s. So {v₀^{(2)} ≤ κ−s} = μ{v₀^{(1)} ≥ s}+b for all s, i.e. v₀^{(2)}(μx+b) = κ−v₀^{(1)}(x), a contradiction. ∎

## 10. Earlier or simultaneous results

Searched on 30 December 2026: arXiv, zbMATH Open, Crossref, OpenAlex, Hexagon.

- **Two particles, analytic quasi-periodic potentials.** I found no earlier or simultaneous proof of localization for two weakly interacting particles at fixed supercritical coupling. The only rigorous result with analytic potentials that I found is J. Bourgain, I. Kachkovskiy, arXiv:1811.09692v2 (GAFA 29 (2019), 3–43): large coupling λ, with |U| up to a multiple of λ. On p. 1 they say of the present question (one particle localized at fixed λ, U small depending on λ) that it "remains largely open" in the quasi-periodic case. Announced, no text available: J. Bourgain, S. Jitomirskaya, I. Kachkovskiy (AMS abstract 1137-47-103, 2018; [11] in the paper just named): strong Hubbard interaction.
- **Several particles, special deterministic potentials (a different model).** V. Chulaevsky, arXiv:1402.6869v1 (27 Feb 2014), Theorem 5.1: N interacting fermions, strong disorder g ≥ g₀, sampling function a lacunary series of indicator functions with infinitely many free amplitudes ϑ; localization for most ϑ and all phases; quasi-periodic examples are included. The same author, J. Spectr. Theory 14 (2024), 891–931 (DOI 10.4171/jst/491), Theorem 2.1: two fermions, small kinetic energy; p. 893 says that the sampling functions "are not even continuous" and that the class is complementary to analytic ones. J. Spectr. Theory 16 (2026), 1109–1142 (DOI 10.4171/jst/600), Theorem 1: inverse problem, limit-periodic potentials, small kinetic energy. M. Gaume, arXiv:0904.4829v2: Wegner bounds for two particles, rough parametric potentials (abstract, introduction and set-up read). None of them treats a fixed analytic potential or a small interaction at fixed coupling. [V1] names the paper of 2024 as not read; the sentence can now be completed.
- **Interacting fermions at zero temperature (another question).** V. Mastropietro, arXiv:1411.0201v1, 1509.03246v1, 1604.08264v1, 2102.07822v1 (abstracts only): exponential decay of ground state correlations for weak interaction. Not a statement on the spectrum of a two-particle operator.
- **Physics.** S. Flach, M. Ivanchenko, R. Khomeriki, arXiv:1112.3847v1, report delocalized pairs only at a finite, non-perturbative interaction; no contradiction.
- **One particle.** See F1. Also related: L. Ge, S. Jitomirskaya, arXiv:2612.25132v1 (15 Dec 2026), localization in the whole regime L > 0 for Diophantine frequency (relevant for 19.2(b)); R. Han, arXiv:2405.07810v1, localization for even potentials where L > β and the acceleration is one. On Hexagon, only abstracts and introductions read: 2612.02384v1, 2612.05306v3, 2612.07105v2.
- Abstracts only, none about two particles: arXiv:2107.05461v1, 2204.11000v1, 2306.15122v2, 2306.16387v2, 2309.03423v1, 2601.02222v4, 2603.07180v2, 2606.29154v1, 2609.23467v2, 2611.31904v1.

As far as I can see, the claim of novelty in 19.3 is right for Theorem R, Lemmas 12.1, 13.5, 13.6 in their finite-scale form, Prop. 16.2 and all two-particle results, if F1 is added.

## 11. Files

In the output folder: `AUDIT.md` (this report), `NOTES.md` (working notes, 15 steps), `checks/audit-a-general` (scripts expA–expL).
