*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version of Part 4 of the note (now `NOTE-PART-4.md`, `NOTE-PART-4-2.md` and `NOTE-PART-4-3.md`), Section 19, Sections 20.1 to 20.4, Lemma 20.9 and the comparison with the literature on tori. Findings 1 to 6 and the optional additions are carried out in the published version. Line numbers (l.) refer to the audited version, which was one file. sha256 of the original report: 44c192db703e6ead1b8d1c06c473166ee886b9bba48b68d3e0f19f66b741c61e.*

# Audit of Part 4 of the note (audited version), part A

Date: 31 December 2026 (UTC).

Object: the audited version of Part 4 of the note, one file of 136225 bytes, sha256 `05b5cfb2c183fc20186785a7ec1af60e160b4b62f7a4bf48be8ef8ad8f09fd29` (checked).
Part A = Section 19 completely; 20.1 to 20.4; Lemma 20.9 in 20.8; in Section 24 the paragraphs on the torus, clusters, high modes, long times on tori, growth and exchange of energy.
"l." means the line number in this version, not in the published files.

## 1. Result

**Verdict for part A as a whole: VALID WITH MINOR FIXES.**

I found no mathematical error. Every lemma, proposition and corollary of my part is VALID as it stands, and so is every numbered formula. I derived all of them again by hand, read them again in several later passes, and tested the critical ones numerically. For the most critical step (Lemma 20.4) Section 5.1 gives a second derivation without Poisson brackets. Section 5.2 is a second proof of Lemma 20.6. Section 5.3 proves the remark at the end of 19.4, which the text states without proof.

The fixes concern Section 24 and two sentences in 19.4 and 20.1. The most important one is Finding 1: the novelty sentence in l. 711 is false as it is worded, because it is not restricted to the Schrödinger equation. For the Schrödinger equation I found nothing that contradicts it.

## 2. Verdicts

| Statement | Line | Verdict |
|---|---|---|
| 19.1: the matrix G and the dual lattice; (DC) for almost every G; explicit examples; (DC) fails if two frequencies are orthogonal | 17–36 | VALID |
| Theorem 8, statement and dependence of the constants | 40–57 | VALID (for the part of the proof which I audited: 20.1 to 20.4) |
| "The trivial time is ε^{-4}" | 59 | VALID |
| 19.3: (A2) for algebraic entries, the √2 example, the relation to [BC] | 61–70 | VALID |
| Theorem 8′, statement | 72 | VALID (same restriction; with Lemma 20.9) |
| Proposition 19.1 | 76 | VALID |
| Corollary 19.2 | 88 | VALID |
| Proposition 19.3 and the two sentences after it | 95–103 | VALID |
| Remark at the end of 19.4 (F = 0) | 105 | VALID (true; wording, Finding 5) |
| (20.1), (20.2), (20.3) | 111–122 | VALID |
| Plan in 20.1 | 124 | VALID WITH MINOR FIXES (Finding 6) |
| Lemma 20.1 | 128 | VALID |
| Lemma 20.2 | 138 | VALID |
| Weights and (20.4) | 146–149 | VALID |
| Lemma 20.3 | 151 | VALID |
| (20.5), (20.6) | 158–160 | VALID |
| (20.7), reality of E\_4 and E\_6 | 162–165 | VALID |
| Lemma 20.4 with (20.8), (20.9), and the Remark after it | 167–182 | VALID |
| (20.10), (20.11) | 189–191 | VALID |
| Lemma 20.5 with (20.12), (20.13), (20.14) | 194–206 | VALID |
| (20.15), (20.16), (20.17) | 208–216 | VALID |
| Lemma 20.6 | 224 | VALID |
| (20.18) | 239 | VALID |
| Lemma 20.9 with (20.26), (20.27), (20.28) | 346–371 | VALID |
| Section 24, *The torus* | 690 | VALID |
| Section 24, *Clusters* | 692 | VALID |
| Section 24, *High modes* | 694 | VALID WITH MINOR FIXES (Finding 4) |
| Section 24, *Long times for small data on tori* | 696–701 | VALID WITH MINOR FIXES (Findings 1, 2, 3) |
| Section 24, *Growth and exchange of energy* | 703 | VALID |
| Section 24, first sentence of *New, to our knowledge* (see item (k) in Section 4) | 711 | VALID WITH MINOR FIXES (Finding 1) |

## 3. Findings

No finding touches a proof.

### Finding 1. l. 711 and the list l. 696–701: the novelty sentence is too strong

*Seriousness: minor for the mathematics, but the sentence must be changed.*

The text says: "We found no earlier theorem which gives the stability of all small data near 0 on a torus of dimension d ≥ 2, without parameters, for longer times than ε^{-4}." No equation is named. For other equations there are such theorems. In them the metric is the only parameter, and it is generic in the same sense as in Theorem 8:

* [BFM, Theorem 5.7 and Corollary 5.8]: the beam equation ψ\_tt + Δ\_g²ψ + mψ = (nonlinear terms), with any fixed m > 0. For almost every metric g, **all** small data are stable in H^{s+2} × H^s for |t| ≤ c ε^{-r}, for every r (s ≥ s\_r).
* [BFM, Theorem 5.13 and Corollary 5.14]: the same for the quantum hydrodynamical system near a constant density m with p′(m) > 0.
* J. Bernier, R. Feola, B. Grébert, F. Iandoli, arXiv:2011.02345v1, Theorem 1: ψ\_tt + Δ²ψ + ψ + f(ψ) = 0 on almost every rectangular torus, all small data, time ε^{-a+δ}. For d = 2 and a quadratic f, a = 6.

The difference to (19.1) is that these equations have non-resonant linear frequencies for almost every metric. The numbers ⟨Gn,n⟩ are resonant for every metric.

*Corrected text:* "We found no earlier theorem which gives, for the nonlinear Schrödinger equation (19.1) on a torus of dimension d ≥ 2 without external parameters, the stability of all small data near 0 for longer times than ε^{-4}. For equations whose linear frequencies are non-resonant for almost every metric such theorems are known: for the beam equation and for the quantum hydrodynamical system all small data are stable up to the time ε^{-r}, for every r [BFM, Theorems 5.7 and 5.13, Corollaries 5.8 and 5.14]; see also Bernier, Feola, Grébert and Iandoli, arXiv:2011.02345v1, Theorem 1."

The second sentence should also be an item of the list "Long times for small data".

### Finding 2. l. 700: two theorems on plane waves are quoted without their genericity hypothesis

*Seriousness: minor.* The text says that there are results "for all data near plane waves: [FGL, Theorem 1.1] (square torus) and [BFM, Theorem 5.22]".

* [FGL, Theorem 1.1] assumes 1 + 2λρ\_0² > 0. The L² norm ρ of the data must lie in a set of full measure in (0, ρ\_0].
* [BFM, Theorem 5.22] assumes g = βḡ with ḡ admissible and β outside a null set, and also f′(a²) ≠ 0 and 2f′(a²) < β\_1²K². The data have the L² norm of the plane wave. [BFM, Corollary 5.23] is the version for almost every metric.

*Corrected text (it includes Finding 3):* "Without parameters in the equation there are results for all data near a plane wave: [FGL, Theorem 1.1] (square torus, for almost every value of the L² norm, under the condition of linear stability) and [BFM, Theorem 5.22, Corollary 5.23] (almost every metric, under a condition on the nonlinearity at the plane wave); and for all data on ℝ × 𝕋^d which are small in a norm with additional derivatives and decay in the direction ℝ: Camps and Staffilani [CS, Theorem 1.3], for all times and under the condition of [BC]."

### Finding 3. l. 700: "all small data on ℝ × 𝕋^d"

*Seriousness: minor.* In [CS, Theorem 1.3] the data are small in a strong norm S. It contains additional derivatives and decay in the direction ℝ; the authors stress this in footnote 1. The corrected text is in Finding 2.

### Finding 4. l. 694: attribution of the use of clusters and of modified energies

*Seriousness: minor.*

* "[BFM] were the first to control the norm in H^s on irrational tori by means of these clusters, for equations with a convolution potential or other parameters." This can be read as a claim about all equations. For *linear* Schrödinger equations with a time dependent potential, [BM, Theorem 1.1] did this earlier. It gives ‖ψ(t)‖\_r ≤ C⟨t⟩^ε‖ψ(0)‖\_r on every flat torus and is deduced from the clusters of [BM, Theorem 2.1]. Write: "were the first to control the norm in H^s of small solutions of *nonlinear* equations for long times on irrational tori by means of these clusters, for equations with a convolution potential or other parameters (for linear equations with a time dependent potential see [BM, Theorem 1.1])".
* The text cites modified energies only for upper bounds on growth. They have also been used for long time existence of small solutions on irrational tori, combined with a normal form: Bernier, Feola, Grébert, Iandoli, arXiv:2011.02345v1 (Theorem 1; the method is described on p. 3) for the beam equation, and Feola, Iandoli, Murgante, arXiv:2105.07243v1, Theorem 1.1, for the quantum hydrodynamical system. One sentence with these two references should be added. What I did not see elsewhere is the combination of the text: weights constant on clusters, a cut-off x\_Θ and the gain x\_Θ^{-ρ}.

### Finding 5. l. 105 (Remark) and l. 198 ((20.14)): F = 0 and the cut-off

*Seriousness: cosmetic here, important if the remark is used.* The remark says that for F = 0 the coefficients of all non-trivial resonant monomials of degree six in the normal form vanish. For the normal form of the full equation this is true (proof in 5.3). For h\_1 in (20.14) all indices, also the inner index l = n\_a + n\_b − m\_j, are restricted to B\_N. There the coefficient is 0 if all inner indices lie in B\_N, for instance if |q\_1| ≤ N/3. Near the cut-off some terms of the sum are missing and the coefficient is in general not 0. Example: (−1,−1,2) → (1,1,−2) times a fixed vector, in the box |n| ≤ 2. Nothing in Part 4 uses the remark.

*Add after the remark:* "(This is meant for the normal form of the full equation. For h\_1 in (20.14), with all indices in B\_N, it is true for the monomials whose inner indices n\_a + n\_b − m\_j all lie in B\_N, for instance if |q\_1| ≤ N/3.)"

### Finding 6. l. 124 (Plan)

*Seriousness: cosmetic.* The text says "if the part of the norm which comes from |n| ≤ x\_Θ is controlled by other means". By (20.4) w\_n ≥ ½ω\_n^s holds only for ω\_n ≥ 2Θ. So the modes with x\_Θ ≤ |n| and ω\_n < 2Θ must be controlled too. Write "from the modes with ω\_n ≤ 2Θ, i.e. from |n| ≤ C x\_Θ". Section 20.6 uses the correct range.

### Optional additions

* l. 681, item 4 (iv): [BC, Section 1.2.2, p. 5] say that the control of all single actions in dimension d ≥ 2 "is an open problem even for (NLS*)" (the equation with a potential). This is no conflict with Theorem 8(a): there the data decay fast, and the high actions are controlled because they are tiny. The remark would help the reader.
* l. 703: for almost all ratios of the sides the data in [GG2, Theorem 2.1] have a small L² norm, not a small H^s norm. Data small in H^s occur in [GG2, Theorem 2.2], for a set of very well approximable ratios. One bracket would make this clear.
* l. 703: [Ch, Theorem 1] (arXiv:2612.24938v2, preprint, proof not checked by me) announces one smooth solution on the square torus with unbounded H^s norms for all s > 1.
* l. 699–700: Feola and Massetti, arXiv:2303.07459v1, Theorem 1.2, is the nearest result for the square torus without parameters. See Section 7.
* Lemma 20.3: say that C\_3 depends only on d and G, not on s and Θ. This is what the proof gives, and Lemma 20.4 needs it.
* l. 182, Remark: for data which are only in H^s one has to approximate, as in the proof of (b).

## 4. Special points (a) to (k)

### (a) 19.1 and 19.3

* *Dual lattice.* The characters of ℝ^d/2πMℤ^d are exp(i⟨M^{-T}n, x⟩). So ω\_n = |M^{-T}n|² = ⟨(M^TM)^{-1}n, n⟩, and G is the Gram matrix of the **dual** lattice. Every positive definite G occurs. [BC] use the same matrix.
* *"Almost every flat torus".* (DC), (A1) and (A2) are invariant under G → U^TGU with U ∈ GL(d,ℤ) (replace S by USU^T; only γ changes) and under multiplication by a positive number. The map M ↦ (M^TM)^{-1} is a submersion. So null sets of matrices G correspond to null sets of lattices, and the sense is right.
* *(DC) for almost every G.* The coefficient vector (S\_ii, 2S\_ij) has length ≥ |S|. The bad set for S in a ball is contained in a slab of measure ≤ Cγ|S|^{-τ-1}. The sum over ℤ^{d\_\*}∖{0} is finite for τ > d\_\*−1. Then γ → 0.
* *Norm argument.* A non-zero integer combination of a basis of a number field has a norm which is bounded from below (common denominator), and its other d\_\*−1 conjugates are ≤ C|S|. This gives τ = d\_\*−1. For θ = 2^{1/3}: det G = θ² − θ²/4 > 0 and τ = 2. Correct.
* *(A2) for algebraic entries.* The same argument in the field generated by the g\_ij. It also covers d\_0 = 1.
* *√2 example.* det G = 1. If ⟨Gp,q⟩ = 0 with q ≠ 0, then p = t(q\_1, −q\_2) and t(q\_1² − 3q\_2²) = 0, so p = 0. So (A1) holds. S = diag(3,−1) violates (DC). This is [BC, (1.12)].
* *Relation to [BC, Definition 1.1].* S = p⊗q + q⊗p has |S| ≤ 2|p||q| and tr(GS) = 2⟨Gp,q⟩, so (A1) and (A2) give the condition of [BC].
* For d = 1 Theorem 8′ agrees with Theorem 8, since d(d+1) = 2d.

### (b) Proposition 19.1

d/dt|u\_0|² = 2 Im(ū\_0 ∂H/∂ū\_0). The quartic part is 2λ Im Σ\_{n\_1+n\_2=m} ū\_0ū\_mu\_{n\_1}u\_{n\_2}. Since p and q are linearly independent, the only relations n\_1+n\_2 = m inside {0,p,q,p+q} are 0+m, m+0, p+q and q+p. The first two give real products. The last two give Y = ū\_0ū\_{p+q}u\_pu\_q twice. So the contribution is 4λ Im Y, with Y(0) = iε⁴. The factor 4λ is right.

Y is constant for the linear flow because ω\_0+ω\_{p+q}−ω\_p−ω\_q = 2⟨Gp,q⟩ = 0; so |dY/dt| ≤ Cε⁶. Every other product has a factor u\_n with u\_n(0) = 0, and in the interaction picture the ℓ¹ norm of these modes is ≤ Cε³t. So these products are ≤ Cε³·ε³t. F contributes O(ε⁶). Hence |u\_0(t)|² − ε² = 4λε⁴t + O(ε⁶t² + ε⁶t), also with F ≠ 0. With t = c\_2ε^{-2} the main term wins for small c\_2.

### (c) Proposition 19.3

Functions of x\_1 are invariant for the quartic part, and for F by construction. On this space ω\_{ke\_1} = g\_11k². With F = g\_11F^{(1)} and λ/g\_11 one gets H = g\_11H^{(1)}, so u(t) = u^{(1)}(g\_11t). The coefficients satisfy |g\_11f^{(1)}| ≤ (C\_0 max(1,g\_11))^j, so F is in the class P(C\_0′) in dimension d (real, translation and gauge invariant, degree 6). Theorem 7 gives **one** function for all three cases of Corollary 7.1. The factor 1/g\_11 in the time is absorbed by the constants (case 1: a larger power of the logarithm). The conclusions after the proof ("lies between", "no exponent larger than β", "no time ε^{-4-δ} for all widths") follow. In the last one take a < δ/71000.

### (d) Lemma 20.1

* *Step 1.* |2⟨Gn\_i,f⟩| = |ω\_{n\_j} − ω\_{n\_i} − ω\_f| ≤ C(MΓ)². The Gram determinant of independent integer vectors is a positive integer, and the determinant is monotone on positive definite matrices, so det 𝒜 ≥ g\_−^r. Cofactors give |𝒜^{-1}| ≤ C(MΓ)^{2(r−1)}, hence |x| ≤ C(MΓ)^{2r} and |Pn\_i| ≤ C(MΓ)^{2r+1}.
* *Step 2.* The differences n\_i − n\_{i′}, i,i′ ∈ I, lie in V because consecutive differences do. So the points of I lie in a ball of radius C(MΓ)^{2d+1} and are different. The count is right.
* *Step 3.* An interval with b(M\_e) elements which contains i\* exists for every i\*, also at the ends, because k+1 ≥ b(M\_{d−1}) ≥ b(M\_e). From |j−i| ≤ M\_e and |i−i\*| ≤ b(M\_e)−1 follows |j−i\*| ≤ M\_{e+1}. The minimal dimension grows by at least 1 in each of the d steps, starting from μ\_0 ≥ 1. Contradiction.
* *Constants.* With D = d(2d+1) the exponents obey e\_{j+1} = D(e\_j+1), e\_0 = 0. So one can take p\_d = D + D² + … + D^d, which depends on d only. C\_1 depends on d and G.

### (e) Lemma 20.2

For the first index l with |n\_l − n| > |n|^{1/2} one has |n\_i| ≤ 2|n| for i < l. If |n\_l| > 3|n|, the last step would have length ≥ |n\_l|/3, but it is at most (5|n\_l|/3)^{1/8}, a contradiction. So Γ = (6|n|)^ρ is admissible for all steps, and lΓ ≤ C\_1(6|n|)^{1/4} < |n|^{1/2} for large R\_0. A cluster which meets |n| < R\_0 lies in |n| ≤ 2R\_0. A cluster which contains a point with |n| ≥ R\_0 lies in a ball around it. So all clusters are finite. (ii) holds by definition of the graph for **all** pairs in different clusters, also for small ones.

### (f) (20.4), Lemma 20.3, (20.5), (20.6)

* *(20.4).* √ω is a norm, so ω\*\_n ≤ 4ω\_n for |n| ≥ R\_0 if R\_0 ≥ g\_+/g\_−. For |n| < R\_0: ω\*\_n ≤ 4g\_+R\_0² ≤ Θ\_1. All three claims of (20.4) follow (the last one for s ≥ 1).
* *Lemma 20.3.* If (i) fails, x^ρ > C\_3^ρ y², so C\_3 with C\_3^ρ ≥ 4(8+4g\_+) and C\_3 ≥ 5 suffices. Then |p\_3| < x/5 ≤ |p\_2|, so the pair {p\_1,p\_2} is well defined, and the at most four other indices contribute ≤ 4g\_+y² ≤ ¼x^ρ. This covers degree 4 and degree 6.
  * Equal signs: (ii), since x ≥ x\_Θ is large.
  * Opposite signs, different clusters: |p\_1−p\_2| ≤ 4y ≤ ¼x^ρ, and Lemma 20.2(ii) gives |ω\_{p\_1}−ω\_{p\_2}| ≥ ¾x^ρ, hence (ii).
  * Opposite signs, same cluster: the two weights cancel exactly, hence (iii). This includes p\_1 = p\_2.
  * |p\_2| = |p\_3|: then x ≤ 5y and (i) holds. Repeated indices are harmless, because only the ordered list of moduli is used.
* *(20.5).* (ii): clear. (i): x^{2τ+ρ} ≤ x^{2τ+1} ≤ (C\_3y^{2/ρ})^{2τ+1} = Cy^σ, which explains σ = (4τ+2)/ρ. (iii): y^{2s}x^{2τ} ≤ x^{2s−1}y^{2τ+1}, and here 2s ≥ 2τ+1 and y ≤ x are used.
* *(20.6).* (i): x^ρ ≤ x ≤ C\_3y^{2/ρ}. (iii): y^{2s} ≤ x^{2s−1}y. Both exponents of y are ≤ σ.

### (g) (20.7) and Lemma 20.4

* *Signs.* {v,Λ} = −iΩv and {W,v} = igv follow from the bracket of 20.1. So {E\_4,Λ} = −{W,H\_4}, and {E\_6,Λ} = −{W,F\_6} + i Σ\_{∉𝒩} f g v. The exchange n ↔ m changes the signs of both g and Ω. With the symmetrized f one has f\_{m,n} = conj f\_{n,m}, so E\_4 and E\_6 are real.
* *(20.9).* x^{2s−ρ} ≤ C\_s x\_Θ^{-ρ}⟨p\_1⟩^s⟨p\_2⟩^s. For fixed other indices p\_1 determines p\_2, so Cauchy–Schwarz gives ℓ²·ℓ² for these two; the third factor carries ⟨·⟩^σ and is summed in ℓ¹ (s−σ > d/2); the others are in ℓ¹.
* *The critical point.* The estimate is stated for arbitrary non-negative sequences a^{(i)} ∈ H^s, and the sum over all positions of p\_1, p\_2, p\_3 is included. After a bracket with 𝒢 the replaced factor is a\_l = |∂𝒢/∂v̄\_l|, and ‖a‖\_s ≤ C\_s^i‖v‖\_s^{2i−1} because H^s is an algebra. So it does not matter whether the replaced factor is the largest, the second, the third or another one. No derivative is lost.
* *The derivative.* The formula in l. 178 is right term by term (also checked numerically, Section 6). The first bracket is O(η²x\_Θ^{-ρ}); all others are O(η³). The sums over i converge for ηC\_sK² ≤ ½. All constants depend on s, K, d, G, λ, C\_0 but not on Θ: Θ enters only through the condition x ≥ x\_Θ.
* *Term by term differentiation.* |g/Ω| ≤ Cx^{2s+2τ}, and v has values in all H^{s′}. So everything converges uniformly on compact time intervals.
* *Remark l. 182.* Bootstrap: W(v(t)) ≤ W(v(0)) + 1 for t ≤ cη^{-2}, the modes with ω\_n < 2Θ\_1 are bounded by the mass, and K is chosen before c and ε\_0. Correct.

### (h) Lemma 20.5 and (20.10) to (20.17)

* *(20.10).* B^{10}N^{10d} = C\_4^{10}ε^{-20(60τ+10d)/s}, and the exponent is at most 0.014 < 0.04. Small ε absorbs C\_4^{10}.
* *(20.11).* Correct. In the bracket the contracted index is determined by momentum conservation, so there is no sum over N^d modes.
* *Class G ≺ B.* One step: |G′\_{i′}| ≤ Σ\_{i+k(j−1)=i′} C^{i+k}(CN^{2τ}B^{j−1})^k B^{i−1} ≤ (C′N^{2τ}B)^{i′−1}, since k(j−1) ≤ i′−2; the product in the iterated bracket divided by k! is ≤ C^{i+k}. Here C′ does not depend on s, R and N. Three steps give **B** = C\_4N^{6τ}. The step j does not change G\_i for i < j.
* *Convergence and image.* The series converge for |z| ≤ 3R if 9R²η**B** < 1. Each flow moves a point by ≤ Cη**B**, so Φ maps {|z| < 2R} into {|z| < 3R}. The reversed flows show that the image contains {|z| ≤ R}.
* *(20.13), (20.14).* The coefficient of η² after the first step is F\_6 + {H\_4,χ\_2} + ½{h\_0−H\_4,χ\_2}. The bracket {h\_0,χ\_2} has only non-resonant monomials, because multiplication by |z\_n|² does not change S or Ω. h\_0 = λM² − (λ/2)Σ|z\_n|⁴ is right.
* *(20.15).* |v−Π\_Nv|\_{ℓ¹} ≤ CKN^{d/2−s} = CKε^{20−10d/s} ≤ CKε^{19}. The equation for z contains DΦ^{-1}ζ\_1, which gives the factor 2.
* *(20.16).* Follows from (20.12) and η**B** ≤ η^{1−1/500}.
* *(20.17).* Λ\_N changes only through η⁴R\_ε and ζ\_2: η⁴N²**B**⁴ ≤ η^{3.98} up to constants, below η^{3.9}. The mass changes only through ζ\_2. **The convexity enters here:** |J|² = 2M\_N² − (2/λ)h\_0 is a function of two almost conserved quantities; ηh\_0 is expressed by H\_N∘Φ − Λ\_N − η²h\_1 − η³h\_2 − η⁴R\_ε. The division by η gives η^{2.9} and η**B**³ ≤ η^{0.9}.

### (i) Lemma 20.6 and (20.18)

* No index cancels: if n\_i = m\_j, the other four indices form an S = 0 quadruple, which is trivial, so κ = 0.
* *Equal signs.* The trace of the quadratic relation gives x² ≤ 3b².
* *Opposite signs.* α = q\_1−q\_2 ≠ 0 is an integer vector, so |α| ≥ 1; |α| ≤ 4b, |T| ≤ 4b². The identity |ξ⊗α+α⊗ξ|² = 2|ξ|²|α|² + 2⟨ξ,α⟩² gives √2·x|α| ≤ 4b² + |α|². For b ≤ x/16 this yields x ≤ 4b²; for b > x/16 the claim is trivial since x ≥ 1.
* *Coefficient.* The divisors which occur are those of the quadruples (n\_a, n\_b; m\_j, l) with l = n\_a+n\_b−m\_j, |l| ≤ 3x. They are non-trivial because no index cancels. If |l| > N, the term is simply absent from (20.14). So the bound C(3x)^{2τ} ≤ C′b^{4τ} holds with constants independent of N. The inner index is treated correctly.
* *(20.18).* For given q\_3,…,q\_6 and signs, ±q\_1±q\_2 is given, so q\_1 → q\_2 is injective for all sign patterns. Cauchy–Schwarz gives T\_{L/5}. The weight |q\_3|^{4τ} goes into S\_{√L/16}. The number of sign patterns and orderings is bounded.

### (j) Lemma 20.9

G = Σg\_jG\_j with integer matrices G\_j after division by a common denominator. tr(GS) = 0 is equivalent to tr(G\_jS) = 0 for all j, because these are integers and the g\_j are independent over ℚ. If the G\_jα did not span ℝ^d, the orthogonal complement would contain a non-zero integer vector ξ (rational subspace), and ⟨Gα,ξ⟩ = 0 would contradict (A1). So d of the equations (20.27) have a matrix with integer entries ≤ Cb and determinant ≥ 1 in modulus, and right sides ≤ Cb². Cramer's rule gives x ≤ Cb^{d−1}·b² = Cb^{d+1}. The case b = 0 is excluded: then four indices are 0, two of them with opposite signs, so an index would cancel. The coefficient bound and (20.28) follow as in 20.4, since (20.3) holds under (A1) and (A2). c\_9 depends on G only (through the matrices G\_j, g\_± and d).

### (k) Known instability results

No contradiction with Theorem 8 for F = 0, d = 2. All growth and exchange results which I found concern tori with orthogonal frequencies or equations with potentials. The square torus: Colliander–Keel–Staffilani–Takaoka–Tao, [CF], [Ch], and Bambusi–Guardia–Langella, arXiv:2612.26677v1, with a potential. Rectangular tori: [GG2]; Giuliani, arXiv:2308.13468v1, with convolution potentials. On rectangular tori e\_1 and e\_2 are orthogonal frequencies, so (A1) fails. [SW, Theorem 1] is a stability result up to ε^{-2} on irrational rectangular tori. I found no instability theorem for a torus with (A1) or (DC). [CS] even prove that the growth known on ℝ × 𝕋^d for the square torus disappears under the condition of [BC].

### Order of the constants

R\_0(d,G) → Θ\_1(d,G) → C\_3(d,G) → s\_0(d,τ) → C\_4(d,G,γ,τ,λ,C\_0) → R(s,K) → ε\_0(s,R,…). ρ and σ are fixed by d and τ. No constant is used before it is chosen, and none depends on Θ, N or ε. In 20.5 to 20.8 the results of my part are used within their hypotheses. In particular Lemma 20.4 is applied only to solutions with values in all H^{s′}, or to trigonometric polynomials as data, followed by a limit.

## 5. Second derivations

### 5.1 Lemma 20.4 without brackets (the most critical step)

Let v be a smooth solution with ‖v‖\_s ≤ K on [t\_0,t\_1], and let a\_n = e^{iω\_nt}v\_n. Then i da\_n/dt = e^{iω\_nt} Σ\_{j≥2} η^{j−1} ∂𝒢\_{2j}/∂v̄\_n with 𝒢\_4 = H\_4, 𝒢\_{2j} = F\_{2j}. By the algebra property |da\_n/dt| ≤ η b\_n with ‖b‖\_s ≤ C(s,K). Moreover W = Σw\_n|a\_n|² and

dW/dt = Σ\_{j≥2} η^{j−1} · i Σ\_{(n,m)} f\_{n,m} g e^{−iΩt} A\_{n,m}(t),

where A\_{n,m} is the monomial formed with a instead of v (f = λ/2 for j = 2). Monomials with g = 0 do not occur; in particular no trivial quadruples.

1. *Quartic monomials.* Ω ≠ 0, so one can integrate by parts in time:
 i g ∫ e^{−iΩt′}A dt′ = −(g/Ω)[e^{−iΩt′}A] + (g/Ω) ∫ e^{−iΩt′}(dA/dt′) dt′.
 By (20.5) and (20.9) the boundary terms are ≤ C η x\_Θ^{-ρ} after multiplication with η. In dA/dt one factor a is replaced by da/dt, which is ≤ ηb. (20.9) allows this in every position. So the integral contributes ≤ C η² x\_Θ^{-ρ}(t−t\_0).
2. *Sextic monomials in 𝒩.* |g/Ω| ≤ C\_s x^{2s−ρ}. The same step gives ≤ C η² x\_Θ^{-ρ} + C η³ x\_Θ^{-ρ}(t−t\_0).
3. *Sextic monomials outside 𝒩 with g ≠ 0.* Directly by (20.6) and (20.9): ≤ C η² x\_Θ^{-ρ}(t−t\_0).
4. *Degree 2j ≥ 8.* |g| ≤ 2jC\_sx^{2s} and |p\_2| ≥ x/(2j−1), so the sum is ≤ Σ\_{j≥4} η^{j−1}(C\_sK²)^j(t−t\_0) ≤ C η³(t−t\_0).

The sum is |W(t)−W(t\_0)| ≤ C(η x\_Θ^{-ρ} + η² x\_Θ^{-ρ}(t−t\_0) + η³(t−t\_0)). This is (20.8), even with the better first term. The constants do not depend on Θ. No sign convention is used. Sums and integrals may be exchanged because v is smooth. So (20.8) is confirmed independently of (20.7).

### 5.2 Lemma 20.6, opposite signs, by components

b ≥ 1, since otherwise an index cancels. Let ξ = α/|α|, and let ζ be a unit vector orthogonal to α. From T = q\_1⊗q\_1 − q\_2⊗q\_2 and q\_2 = q\_1 − α:

⟨Tξ,ξ⟩ = |α|(2⟨q\_1,ξ⟩ − |α|),  ⟨Tξ,ζ⟩ = |α|⟨q\_1,ζ⟩.

Both left sides are ≤ 4b². So |⟨q\_1,ξ⟩| ≤ |α|/2 + 2b²/|α|, and the component of q\_1 orthogonal to α is ≤ 4b²/|α|. With 1 ≤ |α| ≤ 4b: x ≤ 2b + 6b² ≤ 8b². Hence |q\_3| ≥ √(x/8), which is better than √x/16.

### 5.3 Proof of the remark at the end of 19.4 (F = 0)

*Claim.* Let (A1) hold and F = 0. In the normal form of the full equation the coefficient of every monomial of degree six with S = 0, Σn\_a = Σm\_j and no n\_a = m\_j is 0. (Under (DC) these are all non-trivial resonant monomials.)

*Coefficient.* By (20.14) without cut-off, and with Ω(l,n\_c;m\_i,m\_k) = −Ω(n\_a,n\_b;l,m\_j) for a resonant monomial, the coefficient is a multiple of

Σ\_j Σ\_{a<b} 1/⟨G(n\_a−m\_j), n\_b−m\_j⟩.

The factor is −2λ², up to the multiplicities of repeated indices. All denominators are ≠ 0 by (A1).

*Parametrization.* After a translation Σn\_a = Σm\_j = 0. The relation Σn\_a⊗n\_a = Σm\_j⊗m\_j says that the two linear maps e\_a ↦ n\_a and e\_a ↦ m\_a differ by an orthogonal map of the plane (1,1,1)^⊥. Identify this plane with ℂ, and let ζ = e^{2πi/3}. After a renumbering there are a real linear map T: ℂ → ℝ^d and a number u with |u| = 1 such that n\_a = T(uζ^a), m\_j = T(ζ^j). Put U = u³. Then U ≠ 1, since otherwise some n\_a = m\_j.

*Computation.* Write ⟨GTz,Tz′⟩ = Re(αz z̄′ + βzz′) with α real and β complex. Let r³ = 1, let s, s′, s″ be the three roots of U, and p = sr, so p³ = U. From s′+s″ = −s and s′s″ = s² one obtains

⟨GT(s′−r), T(s″−r)⟩ = (U−1)/(2(s−r)) · D(p),  D(p) = α/p + β + β̄p/U.

Hence D(p) ≠ 0. For fixed r the map s ↦ p is a bijection of the roots of U, and s = pr². So the sum is

(2/(U−1)) Σ\_{p³=U} D(p)^{-1} Σ\_{r³=1} (pr² − r) = 0. ∎

(I also checked the identity numerically with 40 digits.)

## 6. Numerical tests (tests, not proofs; own programs)

| Test | Result |
|---|---|
| Proposition 19.1, direct integration of the equation; square, rectangular and two oblique tori with orthogonal p, q; λ = 1 and −0.7 | (change of \|u\_0\|²)/(4λε⁴t) for ε²t ≤ 0.05: between 0.91 and 1.06 at ε = 0.1 and between 0.97 and 1.02 at ε = 0.05 for F = 0. With a local quintic term between 0.89 and 1.07 at ε = 0.05; its effect scales like ε² |
| Remark in 19.4, exact rational arithmetic | 1324 resonant pairs with S = 0 for d = 1, 2, 3: all coefficients are 0 |
| Lemma 20.6, exact, d = 2 | 3784 pairs in the box of radius 4 and a directed search up to x = 60: min \|q\_3\|/√x = 0.707, min \|q\_2\|/x = 0.62 |
| Lemma 20.9, exact, the √2 form | 10744 pairs in the box and 1474192 pairs in a directed search up to x = 960: min \|q\_3\|/x^{1/3} = 0.50, min \|q\_2\|/x = 0.47 |
| (20.7) and the formula for d/dt(W+ηE\_4+η²E\_6); 13 modes, cube root form, weights constant on artificial clusters, random F\_6 with 113221 ordered sextuples, random F\_8, λ = 1 and −0.8 | both identities hold with relative error ≤ 1.2·10^{-12}; the derivative agrees with difference ≤ 5·10^{-11}; all functions are real |
| (20.8), the same modes, integration up to t = η^{-2}, η = 0.16, 0.08, 0.04, 0.02 | max\|W−W\_0\|/η = 0.46, 0.53, 0.54, 0.55. For E = W+ηE\_4+η²E\_6: max\|E−E\_0\| up to t = 1/η, divided by η: 0.0127, 0.0067, 0.0036, 0.0018, so it is O(η²); max\|E−E\_0\|/(η²T) ≤ 0.0024. Consistent with (20.8) |
| (20.13), (20.14) | [H∘Φ\_2−Λ−ηh\_0]/η² tends to the value of F\_6+½{H\_4,χ\_2}+½{h\_0,χ\_2} with an error O(η); {h\_0,χ\_2} has no monomial with S = 0. The same test showed the 12 non-zero coefficients near the cut-off (Finding 5) |
| Lemma 20.1, three forms, Γ = 1 to 6 | the largest component is the same for the boxes of radius 100, 300 and 900 |
| Lemma 20.2, three forms, \|n\| up to 10⁶ (cube root form) or 3·10⁵ | for the exponents 1/8, 1/4, 1/3: diam/\|n\|^{1/2} < 0.6 and decreasing in \|n\|. For the exponent 1/2 the ratio is already 20 at \|n\| ~ 10³, which suggests that ρ has to be small |
| Confinement with all S = 0 sextic terms of a small box, times up to η^{-3} | λ = 1: the drift of J decreases with η (0.020, 0.011, 0.009 for η = 0.2, 0.1, 0.05). λ = 0: it grows (0.014, 0.030, 0.055). This agrees with the role of the convexity |

One run (clusters with exponent 1/2 at |n| ~ 3·10⁴) was stopped after 20 minutes; the other forms were run again with exponents ≤ 1/3. The programs are in `checks/part-4-audit-a`.

## 7. Literature and search

**Read (open versions on arXiv), at the places cited:** [BC] 2402.04122v2 (24 Jun 2025), Section 1 and Propositions 2.14, 2.18; [BFM] 2208.00413v1 (31 Jul 2022), Section 1 and the statements in Section 5; [BM] 1811.06714v2 (9 Dec 2018), Sections 1 and 2; [GG2] 2110.15845v2 (1 Mar 2022), Theorems 2.1, 2.2; [SW] 1806.01635v2 (17 Jan 2020), Theorem 1; [CF] 1010.5173v1 (25 Oct 2010), Theorem 1.1; [FG] 1003.4845v1 (25 Mar 2010), Theorem 1.1; [FGL] 1109.2407v2 (11 Oct 2012), Theorem 1.1; [FGI] 2009.07553v3 (14 Feb 2022), Theorem 2; [CS] 2404.16817v3 (31 Jul 2026), Section 1; [Ch] 2612.24938v2 (16 Dec 2026), Sections 1 and 5; [CKO] 1010.2501v2 (8 Dec 2011), [So] 1003.5709v4 (14 May 2014) and [PTV] 1607.08903v1 (29 Jul 2016), the introductions; Feola–Massetti 2303.07459v1 (13 Mar 2023), Section 1; Bernier–Feola–Grébert–Iandoli 2011.02345v1 (4 Nov 2020), pp. 1–4; Feola–Iandoli–Murgante 2105.07243v1 (15 May 2021), Theorem 1.1; Bambusi–Guardia–Langella 2612.26677v1 (16 Dec 2026), Section 1; Giuliani 2308.13468v1 (25 Aug 2023), Section 1.

**Statements of Section 24 compared with the papers.**

* *[BC]*: the observation on quartic resonances, Remark 1.2, Theorem 1.3 (constant 2^{s+1}, times ε^{-r}, most data), "first … in dimension d ≥ 2", and the quotations "strongly suggests" and "should not extend to the infinite dimensional setting" are exact. So is the expectation that stability for all data fails after some ε^{-α}, and the remark on the time ε^{-2} log(1/ε) on the square torus (p. 3).
* *[BC, Propositions 2.14, 2.18]* are described correctly. The remark that times ε^{-4+η′} "seem" to follow is plausible and carefully worded.
* *[BFM]*: Definition 5.1 has the fixed exponent d(d+1)/2+1, as the text says; Theorem 5.3 holds for every flat torus. Correct.
* *[BM, Theorem 2.1]*: all flat tori, the same kind of proof. Correct.
* *[GG2], [SW], [CF], [FG], [FGI]*: correct. *[FGL], [BFM, Theorem 5.22], [CS]*: see Findings 2 and 3.
* *[CKO], [So], [PTV], [Ch]* (l. 694, upper bounds on the growth): correct. In [Ch, Section 5] the divisor is the signed sum σ\_1R\_1² + σ\_2R\_2² of the squares of the two largest frequencies, so it is their difference exactly when the two signs are opposite.
* The journal data of all papers cited in my paragraphs agree with Crossref.

**Search for results on all small data.** About 114 queries to the arXiv interface and one web search, up to 30 and 31 December 2026; 670 titles, with the abstracts of all that looked close.

* For the cubic Schrödinger equation on tori of dimension ≥ 2 without external parameters I found **no** theorem on the stability of all small data near 0 for times beyond ε^{-4}, and no theorem on instability under (A1).
* Nearest for the square torus: Feola and Massetti, arXiv:2303.07459v1, Theorem 1.2: data with an additional smallness condition on low norms; the time is ε^{-2p} (nonlinearity of degree 2p+1) times a factor which is exponential in the regularity.
* An exposé of N. Camps (Journées EDP, doi 10.5802/jedp.684, 2025) says that "it is a priori not possible to gain another order due to potential resonances of degree 6". This supports the claim of novelty for (19.1).
* For other equations see Finding 1. For the Kirchhoff equation on 𝕋^d, Baldi and Haus have ε^{-4} for all small data (arXiv:1805.01189v1) and ε^{-6} only under conditions on the data (arXiv:2007.03543v2); abstracts only.
* With an external convolution potential there are more results than the two quoted in l. 699, for instance Yang, Applicable Analysis 104 (2025), 903–923 (I read only the abstract, in OpenAlex).

Such a search can miss papers.

## 8. Limits of this audit

* Sections 20.5 to 20.7, 21 and 22 were not audited. I read 20.5 to 20.8 only to see how my part is used there, and I found the use correct.
* The numbered statements of Parts 1 to 3 were taken as given. Where Part 4 refers to an earlier proof inside my part (Lemma 1.1, (1.1), (1.2), (1.9), Section 8.1, Corollary 7.1), I read it and checked that the transfer is right.
* I did not open the author's working files and did not look at other reports on this text.
