*Report of an independent AI agent (Grok Bot using Grok Build) on the version of the paper with the hash given below. All five findings are carried out in the present version of `papers/p317-pleijel-constant-general-domains.tex`. No human has checked the paper.*

# Audit of "The constant 2/π in Pleijel's nodal domain theorem on general plane domains"

**Object.** `p317-pleijel-constant-general-domains.tex` (1517 lines) and `.pdf` (36 pages), dated 30 December 2026, with the two programs `check_identity.py` and `check_sign.py`.

**Auditor.** An AI agent that took no part in writing the paper, the older texts or the older audits. No human took part in this audit.

**Date.** 30 December 2026.

| File | sha256 |
|---|---|
| .tex | `3ffa58971981119b24632e0fa59e83907f2374f9284080293d9717d89857fa4a` (as expected) |
| .pdf | `75aba9c739ced896b02bcc6670440fdfde617cf4756f74b824fdc361725c5c4f` |
| check_identity.py | `07e54202418987fb0a17e3b63b4297e653cc7152e73c531350927e2862231a1b` |
| check_sign.py | `5a7d3eff611fc6ab02c7d3c775e7c6255bb3a8ffc2e80b90d070ef000f8ca8f4` |

"Line n" is line n of the .tex. Numbers such as (4.8) are those of the PDF.


## 1. Verdicts

| Statement | Verdict |
|---|---|
| Theorem 1 (Dirichlet, every bounded open set) | **VALID** |
| Theorem 2 (Neumann, interior cone condition) | **VALID** |
| Proposition 2.1 (Jin's inequality) | **VALID** |
| Proposition 7.2 (sharpness) | **VALID** |
| The paper as a whole | **VALID WITH MINOR FIXES** |

I went through the paper line by line several times, derived every lemma again and found no gap. No statement and no proof has to be changed. The paper as a whole gets "with minor fixes" for one reason only: a remark of Bourgain on the Neumann problem is not credited (Finding 1). Findings 2 to 5 are optional.


## 2. Findings

### Finding 1. Line 109: Bourgain's remark on the Neumann problem is missing
**Seriousness: minor, credit only. It should be fixed.**

The paper says that Bourgain and Steinerberger obtained a smaller constant "for the Dirichlet problem", and it mentions improvements for the Neumann problem only from later papers. But Bourgain writes in his introduction (arXiv:1308.4422v1, 20 August 2013, Section 1): "Note also that combining the approach of [11] with the techniques from the present paper, one gets a similar improvement in Pleijel's constant as stated in the proposition below, for piecewise analytic domains with Neumann boundary condition." His [11] is Polterovich's paper.

Corrected text, to be inserted after "is about $3\cdot10^{-9}$.":

```latex
Bourgain also remarks, without giving details, that together with the approach of \cite{Pol} his
techniques give a similar improvement for the Neumann problem on domains with piecewise analytic
boundary \cite[Section~1]{Bou}.
```

### Finding 2. Lines 111 and 1124: a further source for the conjecture and for rectangles
**Seriousness: optional.**

B. Helffer and T. Hoffmann-Ostenhof, *A review on large k minimal spectral k-partitions and Pleijel's theorem*, Contemp. Math. 640 (2015), 39–57, arXiv:1509.04501v1 (15 September 2015), state the conjecture explicitly under Polterovich's name (Conjecture 3.10) and compute the constant for rectangles with irrational b²/a² (Proposition 5.1). [Bob] names this source for the irrational rectangles. It could be cited in line 111 next to [Bou], [BNH], [HS], and in lines 111 and 1124 next to [BNH, Proposition 2.21].

One may also add that R. L. Frank and B. Helffer, arXiv:2606.04951v2 (12 July 2026), Introduction, write about Pleijel's constant: "A candidate for the best constant is suggested in [42]", where [42] is Polterovich's paper. So the question was still described as open in July 2026.

### Finding 3. Lines 1030–1038 (Lemma 6.5, Step 4): measurability in r
**Seriousness: optional, one sentence.**

(6.7) is integrated over ξ after an integration over r. This uses that q_r(ξ) is measurable in (r,ξ). It is true. Sentence to add after (6.7):

```latex
The function $(r,\xi)\mapsto q_r(\xi)$ is measurable, by the area formula for the map
$(r,\vartheta,a)\mapsto\big(r,\,p(X)-a\,\n_r(X)\big)$, $X=\mu\Phi(re^{i\vartheta})$.
```

### Finding 4. Line 150: the list of standard facts is not complete
**Seriousness: optional.**

Four standard facts are used and are not in the list "we use the following standard facts without a reference". Text to add:

```latex
the positivity and the simplicity of the first Dirichlet eigenvalue of a connected open set;
the bound $I_0(z)\ge c\,e^z(1+z)^{-1/2}$, $z\ge0$, for the modified Bessel function;
the facts that the interior of a connected surface with boundary is connected and that a path
connected subset of the plane is arcwise connected.
```

They are used in lines 591–593, in line 560 and in line 502 (the last two). The bound for I₀ has a proof of one line: I₀(z) ≥ (1/π)∫₀^δ e^{z(1−θ²/2)}dθ ≥ (e^{−1/2}/π) δ e^z with δ = min(1, z^{−1/2}).

### Finding 5. Line 1467 (Provenance)
**Seriousness: optional.**

The sentence "These changes were checked only by the agent that wrote the paper" was true when it was written. If this audit is to be mentioned, one can add: "Afterwards a further AI agent, which had taken no part in the writing, refereed the whole paper, checked the computer steps with programs of its own and found no gap." The statement in line 1469 that no human has checked the proofs must stay.

### Remark (no change needed)
In (3.3), line 300, the bound C_*μ could be replaced by o(μ²), uniformly in f; then (3.4) holds with an error o(μ²), which is enough for the theorems. So the "weaker bound Cμ" of Lemma 5.4 is more than sufficient.


## 3. How I worked

1. I read the whole text four times and did every calculation again, by hand or by computer. Sections 2 to 7 and Appendix A were read a fifth time while I wrote this report.
2. Appendix A was checked with programs of my own (Section 5 below).
3. The verdicts were written into my notes (`NOTES.md`, after Step 5) before I opened any older text or audit. The four verdicts on the statements did not change afterwards. For the paper as a whole I had noted "VALID, possibly minor wording points", among them what is now Finding 1. I now call this VALID WITH MINOR FIXES.
4. Then I read the older texts and the audits A, B, C and compared them with the paper.
5. The cited literature was read at the cited places, as far as it is openly available.


## 4. What was checked in Sections 1 to 7

### 4.1 The parts named in the instructions

**Proposition 3.1 (lines 295–328).** Correct.
- The boundary term is −∫∇χ_μ·V = σ₀∫(w+ℓ)Δχ_μ − ∫∇χ_μ·𝓔 with σ₀ = (4−π)/4. Only one integration by parts is used, and it is allowed because log Z ∈ W^{1,1}_loc.
- (3.1) enters with a constant C₀ that must not depend on χ. (3.2) and (3.3) are only needed with some constant.
- Order of the choices for Dirichlet (Proposition 5.5): ε, then ε₁, then Ω₀ and Φ, then s₁<…<s₅, then χ and χ̃, then the constants C, then μ₀. For Neumann (Proposition 6.6) Ξ is chosen first and then ε₁.
- C₁ is absolute. C₀ is absolute for Dirichlet, and depends only on β₀, ρ₀ for Neumann. So the choice of ε₁ is not circular.

**Lemma 4.5 (lines 481–511).** Correct in all six steps.
- *Step 1.* The arcs are cut at the positive level c_*, and neighbouring arcs lie in different sets O_k. So neighbours are never in the same piece, and the induction gives at least b/2+1 main pieces. There may be infinitely many other pieces; they are not used, because all counted extrema lie on the arcs.
- *Step 2.* The graph on the leaves has no cycle. The proof uses only that the values of v at the counted minima are different, which is part of (T2). A leaf whose supremum is attained on ∂D gives a counted maximum: the point is not an end point of an arc because v > c_* there, and the sign of ∂_n v follows from (T2). The other leaves are counted by λ.
- *Step 3.* The Jordan curve Γ lies in the open set {v > v(a)}, except for the point a. So it does not matter whether v(a) is a regular value of v.
- *Steps 4 to 6.* They use only that pieces are relatively open and closed, and that 𝓑(a) is a component of the complement of 𝓚(a). The set 𝓑(a) may be unbounded and may reach ∂G. This causes no problem.

**Lemma 4.6 (lines 516–563).** Correct, and all closing points are counted.
- In the first case 𝓑(a) contains a whole nodal domain that lies in U. It cannot be one of the nodal domains that meet ∂D, because 𝓑(a)∩D = ∅.
- In the second case (T4) shows that 𝓑(a)∩N₇ lies in the piece of a. The barrier has the value 2(1+|ξ|²)/(1+4|ξ|) ≥ (√17−1)/4 > 1/2 at distance 4. So 𝓑(a) has area at least c₁(1+|ξ|)^{−1/2} close to D.
- Different closing points have disjoint sets 𝓑(a). The constants come from (4.2) only.

**Lemma 5.3 (lines 615–667).** Correct.
- Any exhaustion of the nodal domains by connected open sets with smooth boundary is enough. Near the zero set of u only the uniform convergence (5.1) is used. On {v ≥ c_*/2} there is C² convergence.
- I checked (T1) to (T4) for the approximations. The index i₁ depends on ξ and on f, but the constants C and c₀ = πj₀² do not. So Fatou's lemma in ξ gives the claim.
- The estimate g₀ det H_i ≤ 2θ² holds because θ ≥ 1.
- A leaf cannot lose its maximum at the boundary of its nodal domain, because the sets {v_i ≥ c'} with c' > 0 are compact.

**Lemma 5.4 (lines 673–779).** Correct in all steps. Steps 3, 4 and 6 are derived a second time in Section 6.
- In Step 3 the sequence may consist of different domains and eigenfunctions. So "large a" depends only on A₀, R and ε, as the paper says.
- Step 7 uses f ∈ H¹₀(Ω₁) only through Lemma 5.1. No property of the boundary is needed.
- Step 8: log³a ≤ C|Ω₁|μ² ≤ C|Ω₁|log²a is impossible for large μ.
- With |∇g| ≤ e^μ, Step 0 gives ∫ℓ ≤ C(1+log μ)+2|K'|log(1+e^μ) ≤ Cμ. This is (3.3).

**Lemma A.1 and (A.35).** Correct; see Section 5.

**Proposition 7.2 (i), Dirichlet half (lines 1112–1119).** Correct. For a prime q ≡ 3 (mod 4) the equation m²+n² = 2q² has only the solution m = n = q. So 2q² is a simple eigenvalue, whatever basis is chosen. The index is πq²/2+O(q), and the quotient tends to 2/π. Also ν(f)/λ = 1/2 = |Ω|/(2π²).

### 4.2 The other statements

| Statement | Lines | Result |
|---|---|---|
| Examples in the introduction (square minus a compact subset of a line, Koch snowflake, slit square) | 100, 143 | correct |
| (2.4), (2.6), Lemma 2.2 | 200–222 | correct; the small circles contribute π(4−π)(n−2)χ ≥ 0 |
| Lemma 2.3 | 231–257 | correct; the only singular part of Δw is 4πΣ(n−1)δ |
| Lemma 2.4 | 264–289 | correct; the only singular part is 4πΣ(n−2)δ ≥ 0 |
| Lemmas 4.1, 4.2 | 347–368 | correct |
| Lemma 4.3 | 392–398 | correct |
| Lemma 4.4 | 408–449 | correct; all formulas computed again, winding number = 1−S |
| Lemma 5.1 | 573–579 | correct |
| Lemma 5.2 | 581–608 | correct; the reverse Fatou lemma is used in the fixed variable x = X/μ_i with the dominating constant μ₁²C₁ |
| Proposition 5.5, Theorem 1 | 785–809, 1098–1104 | correct |
| Lemma 6.1 | 835–857 | correct |
| Lemma 6.2 | 859–893 | correct; the constant 16k in the iteration is right |
| Lemma 6.3 | 898–912 | correct |
| Lemma 6.4 | 918–969 | correct; the chain has length at most C log μ, so the loss is a power of μ |
| Lemma 6.5 | 974–1059 | correct; fat leaves, thin leaves and the bootstrap |
| Proposition 6.6, Theorem 2 | 1065–1083, 1098–1104 | correct |
| Lemma 7.1 | 1090–1096 | correct |
| Proposition 7.2 (ii) | 1112–1122 | correct |

### 4.3 The general points

- **Infinitely many components; f = 0 on components.** Treated in lines 803–809. The finitely many large components are handled by Proposition 5.5, the rest by the Faber–Krahn inequality, which gives at most ελ/(πj₀²) nodal domains. Under the cone condition there are only finitely many components (line 822).
- **Bad boundary, infinitely many holes.** In the Dirichlet case no property of ∂Ω is used. The simply connected set Ω₀ only has to fill Ω₁ up to area ε₁, and the pieces outside D_s may have any topology.
- **Common zeros of u and ∇u.** They are isolated in G. Only finitely many lie in supp χ_μ or in D_s, and there they have the favourable sign. Infinitely many of them near ∂G do no harm, because near ∂G only 0 ≤ Θ ≤ C₁ is used.
- **Level sets that are not regular.** The levels v(a) in Section 4 are not assumed to be regular values.
- **Suprema that are not attained (Neumann).** For the nodal domains this happens at most C_Ξμ times (Lemma 6.3). For the leaves it is the case of the fat and the thin leaves (Lemma 6.5). Different thin leaves give different points X_r, because leaves are disjoint.
- **Sard's theorem.** It is applied to smooth functions on one-dimensional manifolds (choice of s), to a smooth map between surfaces (choice of ξ) and to a smooth proper function (exhaustion in Lemma 5.2). The exceptional sets of s and ξ may depend on f. This is harmless, because the inequalities are integrated for each f separately.
- **Area formula.** The maps are smooth where they are used, and the counting functions are measurable. In Lemma 4.4 the exchange of the integrals is justified (line 429). For the thin leaves the upper integral is used; see Finding 3 for the variable r. The weights are integrable: g₀ decays like |ξ|⁻⁴, and it is multiplied by at most 1+|ξ|.
- **Uniformity.** No constant depends on f. They depend on Ω₁, Φ, the radii s_i and the cut-off functions; in Lemma 5.4 on |Ω₁|, K', U', A₀; in Section 6 also on β₀, ρ₀ and on the fixed numbers k₀, J. So the bounds hold for all eigenfunctions of the same eigenvalue at once, as Theorems 1 and 2 claim.


## 5. Appendix A and Proposition 2.1

By hand: (A.1)–(A.10), Lemma A.1, the formulas for K and H, the calculation of div J, Lemma A.3 from its certificate, and parts (i), (ii), (iii) including (A.35).

With programs of my own, which do not use the code of the paper:

- `own_identity.py` (exact, sympy). It computes div J and div K from the definitions in a field with independent symbols for u and its derivatives, without the intermediate functions of the paper. (A.28), (A.19) and (A.20) hold identically. With one coefficient changed the identity fails, as it should.
- `own_eight.py` (exact, sympy). The eight identities (A.26), (A.27); the forms in ς = 1/r; Lemma A.1 with (A.6); (A.4); the nine values (A.7); j₀ = 4−2(tz)′; (A.10); (A.33). All hold.
- `own_sign.py` (ball arithmetic with Arb, through python-flint). This is a different certificate: z, α, η are enclosed by rigorous integration, [0,1] is divided into 200 intervals, and the polynomial inequality is homogenised in √y/(1+√y). It proves j > 0, M₁, M₂, V₀, V₁, V₂ > 0 and r𝒲ℳ > d(𝒱+√y|𝒯|)² for all 0 ≤ t ≤ 1, y > 0.

The two programs of the paper were run as well. They finish with "ALL CHECKS PASSED" and "CERTIFICATE COMPLETE" and give the numbers printed in lines 1392–1404. The statement in line 1462 is also true: with z′(0) = m′(0)−z(0) the program reproduces Jin's eleven numbers, and otherwise the difference is below 3·10⁻⁵ (`cmp_jin_numbers.py`).

For (A.35): b−k+Bω = O(1/r), h−σ = O(1/r), |QP̄|/W ≤ r, and a, k, Aω are bounded. So the second term of V−(σ/4)∇log Z is bounded, and the third is at most C|∇log Z|/r. This is (A.35).


## 6. Second derivation of the two most critical steps

I consider these the most critical: (A) the count of extrema and closing points in Lemmas 4.5 and 4.6, on which both theorems rest, and (B) the growth lemma 5.4, which replaces a unique continuation estimate up to the boundary.

### A. The count of extrema

Notation as in lines 452–479.

**(A1) There are N ≥ b/2+1 main pieces.** For b = 0 there is one main piece. Let b ≥ 2, and let D′ be the closed disc S²∖int D. In each main piece 𝒫 choose a finite tree that meets ∂D in exactly one inner point of each arc of 𝒫, and let these points be end points of the tree. The N trees are disjoint and meet ∂D in b points in all. Together with ∂D they form a connected plane graph, and by Euler's formula they cut the interior of D′ into 1+b−N regions. The b points cut ∂D into b gaps. A forest does not separate the sphere, so every region has at least one gap in its boundary. Suppose that a region has only one gap. Then the rest of its boundary is a walk in the forest from one end of the gap to the other. So both ends belong to the same tree, and two neighbouring arcs lie in the same piece. This contradicts (T1). So every region has at least two gaps, b ≥ 2(1+b−N), and N ≥ b/2+1.

**(A2) A main piece with r ≥ 1 counted minima that are not closing points has at least r+1 leaves.** I prove by induction on r: if a component C of a set {X ∈ 𝒫 : v > c}, or 𝒫 itself, contains r ≥ 1 of these minima, then it contains at least r+1 minimal members of the family {L(a), R(a)}. Let a be the lowest of the r minima. L(a) and R(a) are two different components of {X ∈ 𝒫 : v > v(a)}, and both lie in C. For every other minimum a′ ∈ C the connected set L(a′)∪{a′}∪R(a′) lies in one of these components. By induction, a component with r′ ≥ 1 of the other r−1 minima contains at least r′+1 minimal members. If L(a) or R(a) contains none of them, it is itself minimal. So C contains at least (r−1)+2 minimal members.

**(A3) The inequality (4.8).** A leaf whose supremum is attained on ∂D gives a counted maximum, and leaves are disjoint. So a main piece with Λ leaves has at least Λ−λ_𝒫 counted maxima and at most Λ−1+cl_𝒫 counted minima. We add over the N main pieces: m−M ≤ −N+cl+λ ≤ −b/2−1+cl+λ.

**(A4) Comparison with Morse theory.** This is a check in the smooth case and not part of the proof. Build 𝒫 from the superlevel sets {v ≥ c}, with c decreasing. A critical point of v on ∂D changes the topology only if ∂_n v < 0. A maximum then adds a point, and a minimum adds an arc. In the interior maxima add points and saddles add arcs. There are no interior minima, because Δv+2ξ·∇v < 0. With the first Betti number h this gives

  S = b/2−(M−m) = b/2−N+h+N_max−N_sad.

No discs are added, so a loop that has been created stays. Hence h is the number of closing points plus the number of saddles that close a loop, and h ≤ cl+N_sad. With (A1) we get S ≤ −1+cl+N_max. This agrees with (4.8), where λ ≤ N_max.

**(A5) Closing points of the second kind in Lemma 4.6.** Let 𝓑 = 𝓑(a) with 𝓑∩G ⊂ E_k, let φ be the function of line 539 and Y₀ = a+hn(a) with small h > 0. Suppose that |𝓑∩B(X,1)| < c(1+|ξ|)^{−1/2} for all X ∈ B(Y₀,3), with a small absolute constant c. The weighted mean value inequality of lines 556–560 then gives φ < 1/2 on B(Y₀,3). So (Δ+2ξ·∇)φ > (1+|ξ|²)/2 in 𝓑∩B(Y₀,3). Put ϖ = ϖ₀|X−Y₀|² with ϖ₀ = (1+|ξ|²)/(8(1+3|ξ|)). In this disc (Δ+2ξ·∇)ϖ ≤ 4ϖ₀(1+3|ξ|) = (1+|ξ|²)/2. So φ−ϖ has no interior maximum in 𝓑∩B(Y₀,3). It is ≤ 0 on ∂𝓑. For |X−Y₀| = 3 it is negative, because 9ϖ₀ ≥ (√10−1)/4 > 0.54. Hence φ(Y₀) ≤ 0, a contradiction. So 𝓑(a) has area at least c(1+|ξ|)^{−1/2} within distance 5 of D. The sets 𝓑(a) are disjoint, so by (4.2) there are at most Cμ(1+|ξ|)^{1/2} of these closing points.

### B. The growth lemma

Notation as in lines 680–778.

**(B1) The blow-up limit (Step 3).** The limit satisfies c²+|𝔽|² = e^{ζ₂} with a constant c and the entire function 𝔽 = 𝒟F_∞. On the half-plane {e^{ζ₂} > c²} the function log|𝔽|² is harmonic. But ∂₂²log(e^{ζ₂}−c²) = −c²e^{ζ₂}(e^{ζ₂}−c²)^{−2}. So c = 0. Then |𝔽e^{iζ/2}| = 1 and 𝔽 = γe^{−iζ/2} with |γ| = 1.

**(B2) The formula for f (Step 4).** Let 𝔣 = 𝒟f and κ = f−(2/a₁)Re(i𝔣).
- For a holomorphic function 𝒢 one has 𝒟Re𝒢 = 𝒢′. For the model function 𝔣 = γe^{−iζ/2}, in the scale 1/a₁, this gives (2/a₁)𝒟Re(i𝔣) = 𝔣. So the C¹ estimate of Step 3 gives |𝒟κ| ≤ o(1)|𝔣(z)| on B(z,1/a₁).
- Go from z down to z−he₂, h = 3a₁^{−1}log a₁, in steps of length at most 1/a₁. By Step 3, |𝔣(z−se₂)| ≤ 2e^{−a₁s/2}|𝔣(z)|. So κ changes in all by at most o(1)a₁^{−1}|𝔣(z)|.
- At the lower end |κ| ≤ |f|+(2/a₁)|𝔣| ≤ Ca₁^{−3/2}|𝔣(z)|.

Hence κ(z) = o(1)a₁^{−1}|𝔣(z)|. This is f = (2/a₁)|𝔣|(cos ϑ+o(1)) with ϑ = arg(i𝔣). The gradient of arg e^{−iζ/2} is (−1/2, 0), so ∇ϑ = a₁((−1/2, 0)+o(1)). This is (5.4).

**(B3) The number of components (Step 6).** The curves Γ₁,…,Γ_n start on the upper side of the segment Σ at s₁<…<s_n, and neighbours lie in different components of {f ≠ 0}∖Σ. Let N be the number of components that contain one of the curves. In each of them choose a finite tree whose end points on Σ are the points s_i of its curves. The N trees are disjoint. Together with Σ they form a connected plane graph with 1+n−N faces. Go once around Σ, along the upper side and back along the lower side. The points s_i cut this closed path into n intervals: the n−1 gaps between neighbours, and one interval that contains the whole lower side. As in (A1), every face has at least one interval, and a gap (s_i,s_{i+1}) is never the only interval of its face. So at most one face has a single interval, n ≥ 2(1+n−N)−1, and N ≥ (n+1)/2.

**(B4) The exponents (Steps 7 and 8).** Each of these components has λ₁ ≤ μ²+Cμ^{−2}a₁⁵ϱe^{−a₁ϱ} ≤ 2μ², because a₁ϱ ≥ 0.9 log³a. So its area is at least πj₀²/(2μ²). There are at least n/2 ≥ c log³a components. So log³a ≤ C|Ω₁|μ² ≤ C|Ω₁|log²a, and log a is bounded in terms of |Ω₁|. This contradicts a > e^μ if μ is large.


## 7. Numerical tests

These are tests with floating point numbers. They are not proofs, and no verdict rests on them.

| Program | Test | Result |
|---|---|---|
| `num_prop21.py` | Proposition 2.1 at 60 random points | 1+div V ≥ max(Ψ det H, 0) up to rounding; equality up to 4·10⁻²² for cos X₁+cos X₂; quotient in (iii) at most 0.73 |
| `num_flux.py` | Lemma 4.4: winding number = 1−S for 2400 random ξ on 6 curves; the integral formula for 𝓕(s) | winding number right in 2399 cases, the other one is a failure of the grid; integrals agree within the Monte Carlo error |
| `num_top.cpp` to `num_top5.cpp` | the inequality (4.8) for random u, exterior regions and ξ | last two runs: 8424 cases, no violation, equality in 2346 of them. On the basic grid 8 cases seemed to violate it. In each of them an interior maximum lay closer to ∂D than one grid step; on a grid three times finer all 8 satisfy it with equality. 18 further cases stayed unresolved and are not counted |
| `own_noncrossing.py` | the two counting facts on non-crossing partitions, all partitions of up to 11 points | hold, and both bounds are sharp |
| `num_euler.py` | the identity in (A4) for random eigenfunctions of the square with λ = 1105, D a disc | 276 cases (23 choices of u and D with up to 46 zeros on ∂D and up to 30 loops): the identity holds in all of them, and there were always at least b/2+1 main pieces. Earlier runs on a coarser grid showed differences; they came from critical points closer than one pixel to ∂D and from one loop that the grid did not resolve |


## 8. Literature and credit

### 8.1 Polterovich's question
Source: arXiv:0805.1553v1 (11 May 2008), Remark 2.5. He writes: "we suggest that for any regular bounded planar domain with either Dirichlet or Neumann boundary conditions" the limsup is at most 2/π, and "If true, this estimate […] is sharp and attained for the basis of separable eigenfunctions on a rectangle". At the beginning of his paper he assumes that the boundary is "sufficiently regular (say, piecewise smooth)" and, for the Neumann problem, that "the internal cone condition [...] is satisfied at the corners".

The reading in line 111 is fair. It quotes the text correctly and says "suggested", not "conjectured", for Polterovich himself. It is also true that [Bou, Section 1], [BNH, Remark 2.23] and [HS, Introduction] call it a conjecture. The paper answers the question positively
- for Dirichlet conditions on every bounded open set, so for every meaning of "regular";
- for Neumann conditions whenever the interior cone condition (1.2) holds, for instance for bounded Lipschitz domains. Polterovich assumes such a condition too, so his setting is covered.

Neumann conditions on domains with outward cusps stay open. The paper says this clearly in lines 100 and 143. The sharpness for rectangles is credited to Polterovich in line 1124.

### 8.2 Bourgain
Source: arXiv:1308.4422v1 (20 August 2013). He writes "It was in fact conjectured that the constant 2/π is optimal (cf. [11])". His improvement (8) of Pleijel's constant is about 3·10⁻⁹. Both statements are quoted correctly. The remark on Neumann conditions is missing (Finding 1).

### 8.3 The other sources, read at the cited places

| Source, version read | Cited place | Result |
|---|---|---|
| [Pol] 0805.1553v1 | Introduction, Theorem 1.2 | correct; the quotation from Pleijel is exact |
| [BNH] 1506.07249v1 | Proposition 2.21, Remarks 2.17, 2.23 | correct |
| [Bob] 1802.04357v1 | Proposition 1.2, Theorem 1.3, Remark 2.2 | correct; 0.4613… for the disc |
| [HS] 2303.08094v1 | Introduction, Theorem 1.1 | correct |
| [GHLS] 2411.11427v2 | Theorem 3.3 | correct |
| [Le] 1609.02331v2 | Section 1.1, Theorem 1.4 | correct |
| [DFV] 2307.13983v2 | Theorem 1.1, Corollary 1.3 and the text after it | correct |
| [BCM] 2305.16452v1 | Theorem 1.1 | correct |
| [Ju] 1712.09457v3 | Theorem 1.1 | correct |
| [St] 1306.3103v4 | Corollary in Section 2.4 | correct |
| [NPS] math/0402412v2 | (1.7) | correct |
| [HMN] math/9801090v3 | Proposition 2.8 | correct |
| [LM] 1908.01639v1 | Section 3.6 | correct |
| [Ze] author's version, 15 August 2017 | Theorem 5.24 | correct |
| [BG] published version | p. 736 | correct |
| [Pee] scan of the published version | Sections 2 and 3 | correct |
| [Jin] manuscript of 20 December 2026 | Theorem 1.1, Lemma 2.1, (2.2), (2.8), (2.9), Section 3, Appendix A, disclosure, GitHub reference | correct |
| [Do], [Dong], [Pl] | – | not openly available; the paper says that it quotes them second hand |

### 8.4 Is the credit fair?
- **Jin.** Yes. The abstract, Sections 1.2, 1.3 and 2.2, Appendix A and the Provenance say that the pointwise inequality, the count by tilted maxima and the certificate are his, that his Theorem 1.1 covers bounded connected domains with piecewise smooth Lipschitz boundary, and that his manuscript is AI-generated and unrefereed. The bound (A.35) is not stated in his manuscript, as the paper says.
- **Dong, Pleijel, Nazarov–Polterovich–Sodin, Hoffmann-Ostenhof–Michor–Nadirashvili.** Yes (lines 128, 105–107, 138, 140).
- **Bourgain.** Except for Finding 1, yes.
- I searched for another proof of the general bound 2/π and found none.

### 8.5 Is any sentence stronger than the theorem behind it?
No. I compared the abstract, the introduction, the text around Proposition 7.2 and the Provenance with the proofs. The limits (Neumann without a cone condition, Robin conditions, surfaces, higher dimensions, rate of convergence) are stated in lines 142–145.


## 9. The older texts and audits

Read after my verdicts were fixed: `NOTE-1-DIRICHLET.md`, `../../lit-checks/P317.md`, `NOTE-2-NEUMANN.md`, `AUDIT-2.md`, the reports of the audits A, B, C, and the two second readings that belong to audit C.

Every correction that they asked for is in the paper:

| Correction | Place in the paper |
|---|---|
| Audit A: reverse Fatou lemma in a fixed variable | 599–607 |
| Audit C, 1: f = 0 on a component | 803–809, 1081–1083 |
| 2: the chain of discs is joined to the inner cover | 956 |
| 3: formulas behind (A.35) | 1436–1455 |
| 4: no other singular part of the Laplacians | 252–256, 284–288 |
| 5: squares joined through common sides | 352 |
| 6: boundary values of a fat leaf only in the small disc | 1000–1004 |
| 7: range of s in the bootstrap inequality | 1052 |
| 8: the level of a leaf is its infimum | 479 |
| 9: reference [BCM] | 107, 1473 |
| 10: list of standard facts | 150 |

The Provenance section describes the earlier audits accurately. The statements that are new or were rearranged after them (Lemmas 4.5, 4.6, 5.3, 5.4, Proposition 3.1) are correct; see Section 4.1.


## 10. Limits of this audit

- It was made by an AI agent. It does not replace a human referee.
- The .tex was not compiled, because no TeX system was available. I compared the text of the PDF with the .tex and found no difference in content.
- [Do], [Dong] and [Pl] are not openly available, so I could not check them.
- The eight identities and the sign condition of Appendix A were checked by computer. The checks rely on sympy, on the interval arithmetic of the paper (exact rational numbers in Python) and on Arb. Two independent methods agree.
- Standard theorems (Faber–Krahn, area formula, Sard, Riemann mapping theorem and the other facts listed in line 150) were taken as known.


## 11. Files of this audit (in `paper-audit-checks/`)

- `AUDIT.md`: this report. `NOTES.md`: working notes, with the order of the steps.
- Exact or interval checks: `own_identity.py`, `own_eight.py`, `own_sign.py`, `own_noncrossing.py`, `cmp_jin_numbers.py`.
- Numerical tests: `num_prop21.py`, `num_flux.py`, `num_top.cpp`, `num_top2.cpp`, `num_top3.cpp`, `num_top4.cpp`, `num_top5.cpp` (results in `top5_317.log`, `top5_2026.log`), `num_euler.py` (results in `euler_final/`).
