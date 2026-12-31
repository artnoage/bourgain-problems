*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026, that had no part in writing the paper or the notes from which it is composed; the same agent had written `AUDIT-FINITE-FORM-B.md` and `AUDIT-BOUNDED-EXPONENT-B.md` before. No human has checked the paper or this report. The object is the paper `papers/p034-pigno-saeki-question-groups-of-bounded-exponent.tex` in the version before the corrections (44 pages, sha256 of the .tex `35d8a978ad52413eac7aef7c52569f99b89e0628bafa0b91e2fd7827adc2604a`); line numbers refer to that version. The part of this auditor: Sections 2, 3, 8 and 9 and Appendix A line by line; it read the other sections once. The findings F1 to F4 and F7 are carried out in the paper, F7 as one sentence in Remark 1 after Theorem 2, and the open place of F9 is filled. F5, F6 and F8 are optional and were not carried out; F6 would change a proof that has been audited. The programs are in `checks/paper-question-1/`. sha256 of the original report: `4b66c6a25628f6a7610d959c6e16ecebb60b1e952af5843a0dd83e80b881c4c4`.*

# Audit 1 of the paper "The question of Pigno and Saeki on Sidon sets for groups of bounded exponent": Sections 2, 3, 8 and 9

Finished 31 December 2026.

**Object.** `p034-pigno-saeki-question-groups-of-bounded-exponent.tex`, 192783 bytes, 1767 lines, sha256 `35d8a978ad52413eac7aef7c52569f99b89e0628bafa0b91e2fd7827adc2604a`; `.pdf`, 662022 bytes, 44 pages, sha256 `1d2d88d831f899490ff7302f5d0101aa4de282c931b4f6d2f3259c2f6e154c0f`. The .tex compiles with pdfTeX without undefined references or overfull boxes, and the text of the given PDF agrees word for word with my compilation. Lines are lines of the .tex; numbers of statements and formulas are those of the PDF.

**Part.** Sections 2, 3, 8, 9: line by line, derived twice, then read a third time. Appendix A too, since Lemma 8.1 rests on it. The other sections once.

**Independence.** I audited another part of the underlying notes before, and from that work I knew Section 2 of `NOTE-BOUNDED-EXPONENT.md` and two unpublished texts: another proof of the theorem, by the author of the supplement `NOTE-BOUNDED-EXPONENT-2.md`, and a report on it. I did not know the audit report on the case of few relations. My verdict on every statement of my part was in a file before I opened a public report. Then I read `AUDIT-BOUNDED-EXPONENT-A.md` (few relations) in full and searched `AUDIT-BOUNDED-EXPONENT-C.md` by key words only. I did not read the reports of the other auditors of this paper.

## 1. Verdict

**The paper as a whole: VALID WITH MINOR FIXES.** The fixes concern wording only: two sentences say more than is proved (F1, F2). I found no error and no gap in a numbered statement or its proof.

| Statement | Verdict | How it was checked |
|---|---|---|
| Lemmas 2.1, 2.2, 2.3; (2.1)–(2.8) | VALID | line by line, tests of (2.5)–(2.7) |
| Lemma 2.4 (Bourgain) with (2.9) | VALID | line by line, second proof (4.1) |
| Lemma 3.1 with (3.1)–(3.4) | VALID | line by line, tests, second derivation at regular points (4.2) |
| Lemma 3.2 with (3.5)–(3.7) | VALID | line by line, second proof, simulation |
| (3.8), Lemma 3.3, (3.9) | VALID | line by line, second proofs, tests |
| **Theorem 2** with (3.10)–(3.14) | VALID | line by line, second proof |
| Remark 1 after Theorem 2 | VALID | line by line, tests |
| Remark 2 after Theorem 2 | VALID WITH MINOR FIXES | F2 |
| Theorem 8 (Rider), Corollary A.1 | VALID | line by line |
| Lemma 8.1 with (8.1), (8.2) | VALID | line by line, tests |
| **Theorem 1**: deduction in Section 9 with (9.1)–(9.3) and (1.1) | VALID | line by line; rests on Theorems 3 and 4 (next row) |
| Theorems 3–7; Corollaries 1.1, 1.2, 11.1, 11.2, 11.4, 11.5; Lemmas 4.1–4.3, 5.1–5.3, 6.1–6.3, 10.2–10.4, 11.3; Propositions 7.1, 10.1, 10.5 | VALID | not my part: one line-by-line pass with all constants, no second proofs, no tests. Here the other reports carry the weight |
| Statement quoted from [BE2] in 12.3 | not checked | |

## 2. Findings

I recommend F1 and F2; F3 and F4 are optional. For F1 to F4 and F6 I also proposed exact texts; the paper with these changes compiles (44 pages).

**F1. Line 267 (Section 2.6). Minor, should be changed.** "The only way in which property (S) is used in this paper is the following lemma." This is true for the proof of Theorem 1, as Section 12.2 says correctly, but not for the paper: Theorem 7 (i) transfers (S) itself by Theorem 6 (a) (line 1514), and Corollary 11.2 uses that (S) passes to subsets (line 1546). New text:

`In the proof of Theorem \ref{thm:main} property (S) is used only through the following lemma.`

**F2. Line 548 (Remark 2 at the end of Section 3). Minor, should be changed.** The last sentence states (3.14) for families with repetitions and every ℓ > 0 without repeating the hypothesis of Theorem 2. Read literally it is false: E V(M(1)) ≤ E|M(1)|₁ = κ(π|A|ℓ/2)^{1/2}, which is less than κ²ℓ/4 as soon as ℓ > 8π|A|/κ². The hypothesis is clearly meant, and in 12.3 it is stated, so nothing depends on this. New text:

`So \eqref{eq:Vlower} also holds for finite families $A$ with repetitions and for every number $\ell>0$, if $K=\abs A/\ell$, if $\varphi_A$ and $\cF_A$ are formed with this $K$, and if $\cF_A(3\kappa^2)\le\kappa^2e^{-\lambda_\delta}\ell$.`

**F3. Line 166 (Section 1.5). Optional.** "But only few of them are independent of each other" is proved only in the average over the time. From (3.6), (3.9), (3.12) and the bound for w one gets E log|U\_{M(t)}| ≤ (λ\_δ−1)κ²e^{−λ\_δ(1−t)}ℓ. The integral over [0,1] is at most κ²ℓ, but at t = 1 the bound is (λ\_δ−1)κ²ℓ, which is not small. New text: `But in the average over the time only few of them are independent of each other:`

**F4. Line 452 (Section 3.4). Optional.** "if the fourth moment of the coefficients of μ is small": Σ|μ̂(χ)|⁴ ≥ |μ̂(0)|⁴ = 1 always. New text: `if $\log\sum_\chi\abs{\hat\mu(\chi)}^4$ is small.`

**F5. Line 492. Optional.** The reasons given for Ψ ≥ 0 are right but superfluous, since ω ≤ Ψ has just been shown and ω ≥ 0.

**F6. Lines 509–514, (3.11). Optional simplification.** Cauchy–Schwarz followed by Hölder can be replaced by one application of Hölder's inequality with three factors, because

2φ(z)+2φ(y)+φ(z+y)+φ(z−y) = [φ(z)+φ(y)] + [φ(z)+φ(z+y)] + [φ(y)+φ(z−y)],

and (z,y) ↦ (z,z+y), (z,y) ↦ (y,z−y) are automorphisms of G×G. This gives the same bound e^{2𝓕(3κ²t)} at once.

**F7. Theorem 2. Optional remark.** For every nonempty A one has N\_δ(A) ≥ min(δ,½): take one a ∈ A and ν = (1+δa)dx if 2a = 0, ν = (1+2 min(δ,½) Re a)dx otherwise. So the theorem has content only for δ \< κ/16. Then λ\_δ > 1+4·16⁴·log 2 > 181705, and by Remark 1 K is astronomically large. This may be worth a sentence in Remark 1.

**F8. Notation. Optional.** h is a time step in Lemma 3.2 and h\_M, h\_ξ are functions; E\_M is a conditional expectation and E\_ξ an expectation; Δ is a subgroup in Section 2 and Δ\_M the deficit in Section 3; f has three meanings in Section 3. Nothing is ambiguous in its place.

**F9. Line 1710.** The open place for the audits of this paper must be filled in.

## 3. Record of the check, in six groups (a) to (f)

### (a) Section 2

*Lemma 2.1.* The adjoint is a ↦ Σa\_γγ̄, bounded below by Sid(Λ)^{−1}; so T is onto c₀(Λ). Right.

*N\_δ.* It is a supremum over probability measures, in Section 1.2 and in (2.3) alike. *Independence of the ambient group* (Lemma 2.2 (ii)): the image of ν in G/Δ^⊥ has the coefficients ν̂|\_Δ; conversely the lift of ν₁ with the Haar measure of Δ^⊥ has the coefficients ν̂₁ on Δ and 0 elsewhere, so it lies in P\_δ(G). Both directions are needed and both are proved. In (i), N\_δ(F) ≤ δ|F| holds since −γ ≠ 0 for γ ∈ F.

*Lemma 2.3.* R ≥ 0 and ∫R dm\_Δ = 1. Right.

*(2.5)–(2.8).* (2.6): the exponent −λs/√2+nλ²/4 with λ = √2 s/n is −s²/(2n); four directions give the factor 4. (2.7): the derivative of s−s²+s⁴/4 is (s−1)(s²+s−1), the value at 1 is ¼. (2.8) is D(ν‖μ′) ≥ 0. Right.

*Lemma 2.4.*
- Quantifiers: for given c there are (δ,Φ), which depend on Λ and c only. The negation gives a bad finite F for every (δ,Φ); it is applied with Φ∪({0}∩Λ), so 0 ∉ F. The case c ≥ 1 is trivial.
- Kernel: H\_n and H\_n+γ lie in H\_{n+1}, so k̂\_n(±γ) ≥ 2−|H\_{n+1}|/|H\_n|. Since |H\_n| ≤ n^{|F|}, the quotient is arbitrarily close to 1 for suitable n. The strict inequality ∫p dν > c survives.
- Induction: first U\_{j−1} and m\_j, then δ\_j and Φ\_j, then F\_j, p\_j, u\_j, then t\_j. No circle. Constants: Û\_{j−1}(0) ≥ 1−c/4 ≥ ¾, so ‖U\_{j−1}‖\_A ≥ ¾ and δ\_j ≤ c/6 \< 1; |Û\_j−Û\_{j−1}| ≤ δ\_j‖U\_{j−1}‖\_A is (2.9). For i > j we have m\_i ≥ ‖p\_j‖\_A, so the tail costs at most ¼c, and Re∫P\_j dμ ≥ ¾c−¼c = ½c.
- μ is a positive measure with μ̂ ∈ c₀(Γ), as a uniform limit of functions with finite support.
- −Λ: the pairing ∫P\_j dμ contains μ̂(−γ), γ ∈ F\_j ⊂ Λ. Therefore (S) is applied to the image μ′ of μ under x ↦ −x. Nothing about −Λ is needed.
- The F\_j are pairwise disjoint, so q̂ = 0 on F\_j for large j, and |∫P\_j dμ| ≤ ¼c. Contradiction. The proof gives no bound for δ and Φ.

### (b) 3.1 and Lemma 3.1

P\_δ(G) is compact and convex and contains dx, and D(·‖dx) is continuous and strictly convex; so ν\_M exists and is unique. (3.2)–(3.4) and (a), (b), (c) are right.

*Is ν\_ξ = (1+f)ν a probability measure with coefficients ≤ δ?* Yes. f is real, |f| ≤ 2|ξ|₁ ≤ ½ and ∫f dν = 0. At active characters the coefficients do not change, since ∫fχ̄ dν = 0. At the others |ν̂\_ξ(χ)| ≤ |ν̂(χ)|+2|ξ|₁ ≤ |ν̂(χ)|+(δ−|ν̂(χ)|) = δ by the choice of r\_M.

*J = 0.* Optimality of ν gives J(ξ) ≤ 2|ξ|₁²+8|ξ|₁³ for |ξ|₁ ≤ r\_M. J is linear over ℝ, so with ±τξ and τ → 0 it vanishes. The cubic constant: Σ\_{n≥3}2^{3−n}/(n(n−1)) = 0.2274… \< 1, and |f|³ ≤ 8|ξ|₁³. The gain is ∫h\_ξf dν = ‖f‖², the loss at most ½‖f‖²+8|ξ|₁³. Right.

*Finiteness of G* is used for the existence of ν\_M and the continuity of D, for r\_M > 0 (a minimum over finitely many characters), for Σ|μ̂\_M|⁴ ≤ |Γ|, and for |G| = e^ℓ in the estimate of the norm. r\_M depends on M without a uniform bound. This does no harm, because in Lemma 3.2 M is fixed while h → 0.

### (c) 3.2 to 3.4

*Brownian motion.* (3.5) is right, since Σ\_a Re a(x−x′) = Kφ(x−x′). (3.6): E log Z ≤ log E Z = ½κ²tℓ, and Δ\_M ≥ 0. Hence η ≥ 0; u and η are continuous since V is Lipschitz.

*Lemma 3.2.* The bracket in q\_h is nonnegative for all ξ by (3.2), so the event {|ξ|₁ > r\_M} may be dropped in (3.7). The main term is E\_ξ‖h\_ξ−E\_M h\_ξ‖² = (κ²h/K)Σ\_a(1−‖E\_M(a)‖²) = κ²hℓ(1−ω(M)); the dropped event costs O(h²), the cubic term O(h^{3/2}). q\_h is continuous because V is Lipschitz, and nonnegative. Fatou's lemma is applied along a sequence that realises the lower limit, and Ψ is integrable. So D⁺η ≤ (κ²/2)EΨ. Right. The detour over Ψ is correct; ω is in fact a Borel function, see 4.2.

*Two replicas.* Both marginals of ν⁽²⁾ are ν, so D(ν⁽²⁾‖μ⊗μ) = 2D(ν‖μ)+H, where H ≤ log|U\_M| is the entropy of the numbers ν(E). With f = 2κ²φ(x−x′) in (2.8) this is (3.8). Right.

*Lemma 3.3 and (3.9).* With ϑ = δ²/2: ϑδ²n ≤ 2D+ϑ²n+½log Σ|μ̂|⁴ and ϑδ²−ϑ² = δ⁴/4. The square root of cosh^n(2ϑ) ≤ e^{2ϑ²n} gives the term ϑ²n. Right. *log N per independent active character:* a maximal quasi-independent Q ⊂ Act(M) has χ or −χ in its {−1,0,1}-span for every active χ, so it generates U\_M, and |U\_M| ≤ N^{|Q|}. *Fourth moments* enter only through Cauchy–Schwarz and Parseval, ∫m² = Σ|μ̂|⁴.

### (d) 3.5

- (3.10): the variance is 2κ²tℓ+2κ²tφ(x−x′), and −2E log Z ≤ −κ²tℓ+2ηℓ. This gives 𝓕(2κ²+κ²t)+2ηℓ ≤ 𝓕(3κ²)+2ηℓ. Right.
- (3.11), (3.12): the six differences of the four points are z, z, y, y, z+y, z−y up to sign. Half of the variance is 2κ²tℓ+κ²t(2φ(z)+2φ(y)+φ(z+y)+φ(z−y)), and −4E log Z ≤ −2κ²tℓ+4ηℓ. This gives 2𝓕(3κ²t)+4ηℓ. Right.
- Sum: 2κ²ℓEΨ ≤ 4ηℓ+𝓕+4δ^{−4}log N·(4ηℓ+𝓕) = λ\_δ(4ηℓ+𝓕), with 𝓕 = 𝓕(3κ²). Hence (3.13).
- Differential inequality: the upper right derivative of w = e^{−λ\_δt}(4η+τ₀) is at most 0 on [0,1), and w is continuous on [0,1]. The argument given for monotonicity is complete. So 4η(1) ≤ τ₀(e^{λ\_δ}−1) ≤ κ², which is (3.14).
- Norm: for k = 2e^ℓ variables of variance κ²ℓ the mean of the maximum is at most κℓ^{1/2}(2 log k)^{1/2} ≤ 2κℓ, since log 2 ≤ ℓ. Real and imaginary part together give 4κℓ. So N\_δ(A) ≥ (¼κ²ℓ)/(4κℓ) = κ/16.

*Why is κ/16 independent of δ?* The numerator is at least ¼κ²ℓ for every δ, because the hypothesis keeps the deficit below ¼κ²ℓ; the denominator does not contain δ. The only place where δ enters is the factor e^{−λ\_δ} in the hypothesis. So for a smaller δ the set must have fewer relations, but the conclusion does not become weaker. (κ ≤ 1 is used only in Remark 1.)

### (e) Sections 8 and 9

*Lemma 8.1.* E∩A\_s generates ⟨A\_s⟩, so |E∩A\_s| ≥ log|⟨A\_s⟩|/log N ≥ |A\_s|/(D log N); integration over s gives (8.2). E is quasi-independent (look at the last element of a relation). The Riesz product gives ½Σ\_E|c\_a|, and the mean over the other variables carries this over to A.

*Is Rider's theorem used in the right form?* Yes. (8.1) is required for all (c\_a) ∈ ℂ^A and is proved for all; 0 ∉ A; α = 1/(2D log N) is in (0,1), since 2 log 2 > 1. So Sid(A) ≤ 4α^{−4} = 64(D log N)⁴. Theorem 8 with the constant 4α^{−4} is proved in Appendix A: |ℓ\_b(a)−θα²b\_a| ≤ θ², and θ = α²/2 gives ¼α⁴. Right.

*Section 9, order of the constants:*

N → s₀ = 1/(64Ω(N)log N), κ = (s₀/3)^{1/2} → (δ,Φ) for Λ and κ/17 → λ\_δ, ρ = κ²e^{−λ\_δ} → c, C from (N,ρ) → k\_\* = k(Λ,C+1) → K₀ = max(1/ρ, k\_\*/c) → A.

**No constant is used before it is chosen.** C may depend on δ; this is allowed, because k(Λ,L) exists for every L.

*Step 1.* 3κ² = s₀, and ρ is exactly the constant in the hypothesis of Theorem 2. κ/16 > κ/17 gives (9.2).

*Is (1.1) fulfilled by the chosen A?* Yes. A has the maximal ratio among all nonempty subsets of A₀, not only among large ones. For a subgroup U of ⟨A⟩ with A∩U ≠ ∅ the set A∩U is such a subset and ⟨A∩U⟩ ⊂ U, so |A∩U| ≤ K log|⟨A∩U⟩| ≤ K log|U|. If A∩U = ∅ this is trivial.

*Contradiction.* cK > cK₀ ≥ k\_\* and Corollary 1.2 with L = C+1 give m ≤ (C/(C+1))m \< m, since m ≥ 1 by Theorem 3.

*Finitely many elements, 0, infinite Λ.* Φ is finite and contains 0 if 0 ∈ Λ; so 0 ∉ Λ′, as (9.3), Theorems 2, 3 and Lemma 8.1 need. An infinite Λ enters only through its finite subsets. At the end Sid(Λ) ≤ n+(1+n)Sid(Λ′) with n = |Φ|; n = 0 is allowed.

### (f) Attempts to break the theorems

*Theorem 2.*
- **Basis of 𝔽₂ⁿ:** K = 1/log 2, 𝓕(s) = n log cosh(s log 2), and N\_δ(A) = δ exactly. The hypothesis allows only κ² ≲ 2e^{−λ\_δ}/(9 log 2). Then κ/16 is far below δ. No contradiction.
- **V∖{0}, V = 𝔽₂ⁿ:** 𝓕(s) = log(2^{−n}e^{sℓ}+(1−2^{−n})e^{−s/K}) ≤ 2^{−n(1−s)}. So for fixed δ and κ with 3κ² \< 1 the hypothesis holds if n is large, and the theorem claims N\_δ ≥ κ/16. In fact N\_δ → 1 for n → ∞: take S = ±1 at random on G, ν = (1+S)dx normalised, p = S minus its mean.
- **Random sets with |A| = Kℓ:** heuristically 𝓕(s) ≈ s²ℓ/(2K). So the hypothesis means about K ≥ (9/2)κ²e^{λ\_δ}. This agrees with Remark 1 up to the factor 2/log 2.

*Theorem 1.*
- **Infinite subgroups** contain V∖Φ with finite V and |V| → ∞, and N\_δ(V∖Φ) → 1 by the same random test. So (S) fails by Lemma 2.4, as it must, since they are not Sidon sets.
- **Cosets:** the same, after multiplication by a character.
- **A Sidon set and a point:** a Sidon set again, and it has (S) by Lemma 2.1.
- **Finite sets, the empty set, {0}, N = 1:** covered.

I found no counterexample to a statement or to an intermediate inequality.

## 4. Second derivations of the two most critical steps

### 4.1 Lemma 2.4 with Baire's theorem instead of an infinite product

Let Λ have (S), 0 \< c \< 1, and suppose that the lemma fails for c. Then there are pairwise disjoint finite sets F\_j ⊂ Λ∖{0} with N\_{1/(j+1)}(F\_j) > c (j ≥ 1).

Let X be the set of all probability measures μ on G with μ̂ ∈ c₀(Γ), with the metric d(μ,μ′) = sup\_χ|μ̂(χ)−μ̂′(χ)|. X is complete: the transforms of a Cauchy sequence converge uniformly to a function in c₀(Γ), the measures converge weak\*, and the limit is a probability measure with this transform. Let X\_i be the set of all μ ∈ X with |∫p dμ| ≤ c/3 for all j ≥ i and all p ∈ C\_{F\_j} with ‖p‖\_∞ ≤ 1. X\_i is closed.

*(S) gives X = ∪X\_i.* For μ ∈ X there is f ∈ L¹(G) with f̂(γ) = μ̂(−γ) on Λ. Let q be a trigonometric polynomial with ‖f−q‖₁ ≤ c/3. For all large j we have q̂ = 0 on F\_j, so |∫p dμ| = |∫p(−x)(f−q)(x)dx| ≤ c/3 for p ∈ C\_{F\_j}, ‖p‖\_∞ ≤ 1.

*Baire.* Some X\_i contains all μ ∈ X with d(μ,μ₀) \< r, for some μ₀ ∈ X and r ∈ (0,1). The set {|μ̂₀| ≥ r/4} is finite. With a kernel k as in Step 1 of the paper, 0 ≤ k̂ ≤ 1 and k̂ ≥ 1−r/4 on this set, U = k∗μ₀ is a trigonometric polynomial with U ≥ 0, Û(0) = 1 and d(U dx,μ₀) ≤ r/4.

*Contradiction.* Choose j ≥ i such that δ = 1/(j+1) satisfies δ‖U‖\_A ≤ r/8. By Step 1 of the paper there are p ∈ C\_{F\_j}, ‖p‖\_∞ ≤ 1, and a trigonometric polynomial u ≥ 0 with û(0) = 1, |û| ≤ δ elsewhere and Re∫pu dx > c. For t ∈ G let p\_t, u\_t be the translates and W\_t = U·u\_t ≥ 0. Then |Ŵ\_t−Û| ≤ δ‖U‖\_A ≤ r/8. So the mass w\_t of W\_t is in [1−r/8, 1+r/8], and μ\_t = W\_t dx/w\_t satisfies d(μ\_t,μ₀) ≤ r/8+r/8+r/4 = r/2 \< r. Hence |∫p\_t u\_t U dx| ≤ w\_t·c/3 ≤ 3c/8 for every t. The mean over t of these integrals is Û(0)∫pu dx = ∫pu dx. So |∫pu dx| ≤ 3c/8 \< c, a contradiction. ∎

### 4.2 Theorem 2: heat equation instead of Lemma 3.2, and other proofs of (3.8), (3.9), (3.12)

*B1. The growth of the deficit.* V is convex on ℂ^A = ℝ^{2|A|}, as a maximum of affine functions of M. By Alexandrov's theorem it has a second-order expansion at almost every M. There the linear part is ∫h\_ξ dν\_M by (3.2), and Lemma 3.1 with τξ, τ → 0, gives for the quadratic form Q\_M: Q\_M(ξ,ξ) ≥ ‖h\_ξ−E\_M(h\_ξ)‖²\_{L²(ν\_M)}. The sum over ξ = e\_a, ie\_a (that is, h\_ξ = Re a, −Im a) gives tr Q\_M ≥ Σ\_a‖a−E\_M(a)‖² = |A|(1−ω(M)).

For t > 0, M(t) has a Gaussian density g\_t with ∂\_t g\_t = (κ²/2K)Δg\_t. The distribution ΔV of the convex function V is a positive measure with the absolutely continuous part tr Q\_M dM. So

u′(t) = (κ²/2K)∫VΔg\_t dM = (κ²/2K)∫g\_t d(ΔV) ≥ (κ²/2K)|A|·E(1−ω(M(t))) = ½κ²ℓ(1−Eω(M(t))).

(V is Lipschitz, so ΔV has polynomial growth and the integration by parts is allowed. ω is a Borel function: ν\_M depends continuously on M, there are finitely many possible active sets, and on each of the corresponding Borel sets ω is given by one formula.) So η is differentiable for t > 0 and η′(t) ≤ ½κ²Eω(M(t)): Lemma 3.2 without Ψ, Fatou and Dini derivatives. The ordinary lemma of Gronwall is enough at the end.

*Simplification found afterwards in* `AUDIT-BOUNDED-EXPONENT-A.md`: V(M+ξ) ≤ V(M)+∫h\_ξ dν\_M+½|ξ|₁². So V has a Lipschitz gradient, and Alexandrov's theorem is not needed.

*B2. Instead of (3.8), with a worse constant.* For a coset E of U\_M^⊥ with ν(E) > 0 let ν\_E be the normalised restriction of ν = ν\_M. Then Σ\_Eν(E)D(ν\_E‖μ) = D(ν‖μ)+H with H ≤ log|U\_M|. Apply (2.8) to ν\_E⊗ν\_E and μ⊗μ with f = 2κ²φ(x−x′), and take the mean over E with the weights ν(E). As Σ\_Eν(E)∬φ(x−x′)dν\_E dν\_E = ℓω(M),

2κ²ℓω(M) ≤ 2Δ\_M+2 log|U\_M|+log∬e^{2κ²φ(x−x′)}dμ\_M dμ\_M.

This is (3.8) with 2 log|U\_M|. It proves Theorem 2 with λ′\_δ = 1+8δ^{−4}log N in place of λ\_δ, which is enough for Section 9. It also confirms the paper's formula: the measures ν\_E⊗ν\_E live on disjoint sets, so D(ν⁽²⁾‖μ⊗μ) = Σν(E)·2D(ν\_E‖μ)−H = 2D(ν‖μ)+H.

*B3. Instead of Lemma 3.3, with the same constant.* Let r be the distribution of x−x′ under ν⊗ν and m dz that under μ⊗μ; r̂ = |ν̂|², m̂ = |μ̂|². Relative entropy does not increase under maps, so D(r‖m dz) ≤ 2D(ν‖μ). By (2.8) with f = log m, ∫log m dr ≤ D(r‖m dz)+log∫m²dz. Hence D(r‖dz) = D(r‖m dz)+∫log m dr ≤ 4D(ν‖μ)+log Σ|μ̂|⁴. Now (2.8) for r and dz with f = δ²Σ\_iRe χ\_i gives δ⁴n ≤ D(r‖dz)+½δ⁴n, that is, n ≤ 4δ^{−4}(2D(ν‖μ)+½log Σ|μ̂|⁴). (The idea of working with the distribution of x−x′ is close to Section 3 of the unpublished proof that is named at the beginning, which I knew.)

*B4. Instead of (3.11):* F6.

*End.* With B1 to B4, (3.10) and (3.6): η′ ≤ (λ/4)(4η+τ₀) on (0,1], λ = λ\_δ or λ′\_δ, η(0) = 0. So 4η(1) ≤ τ₀(e^λ−1), as in the paper. ∎

*Why Lemma 3.1 has this form.* Let the active set be constant near M, let the multipliers be positive, and let ν\_M depend smoothly on M. Then log(dν\_M/dx) = h\_M−c−Σr\_χR\_χ with R\_χ = Re(e^{−iθ\_χ}χ) and T\_χ = Im(e^{−iθ\_χ}χ), where one χ is taken from each pair ±χ of active characters. Differentiation of the constraints ∫R\_χ dν = δ, ∫T\_χ dν = 0 gives exactly D²V(M)[ξ,ξ] = ‖f‖²+δΣr\_χθ̇\_χ² with f = h\_ξ−ċ−Σ(ṙ\_χR\_χ+r\_χθ̇\_χT\_χ). This is at least the squared distance of h\_ξ from the span of 1, Re χ, Im χ (χ active), and so at least ‖h\_ξ−E\_M(h\_ξ)‖². The factor ½ in Lemma 3.1 cannot be improved (take M = 0).

## 5. Tests (evidence, not proof)

| Script | What | Cases | Result |
|---|---|---|---|
| c2 | Lemma 3.1 with exact maximisers (duality gap \< 1e−14) in 12 groups | 1728 | [V(M+ξ)−V(M)−∫h\_ξ−½‖h\_ξ−E\_Mh\_ξ‖²]/\|ξ\|₁³ ≥ −0.023 (allowed: −8); J = 0 up to 1e−15 |
| c3 | (3.8), (3.9), the formula for ω | 480 | no violation |
| c3 | Lemma 3.3, optimised over ν and μ | 10 systems | left/right ≤ 0.8164 |
| c3 | (3.11); Remark 1 | 3600; 2700 | no violation |
| c6 | simulation of M(t), 250 samples each | 10 | η(t) ≤ ½κ²∫₀ᵗEω in all rows; (3.10), (3.12) hold with a wide margin; EΔ ≤ ηℓ up to the statistical error (two rows: 0.0028 against 0.0022, 0.0150 against 0.0142) |
| c7 | lower bounds for N\_δ in 𝔽₂ⁿ, 3 ≤ n ≤ 6: bases, random sets, V∖{0}, cosets, coset and point | 80 | no contradiction, **but no real test of Theorem 2** (F7): where its hypothesis holds, κ/16 is far below the trivial bound δ |
| c8 | Lemma 8.1: E, (8.2), Riesz product | 660 | no violation, equality in (8.2) occurs |
| c8 | (1.1) for sets of maximal ratio, all subgroups | 1849 pairs | no violation |
| c8 | (2.5)–(2.7), kernel k\_n, (1+f)log(1+f) | grids | no violation beyond rounding |
| c9 | formula for D²V in 4.2 against finite differences, 9 groups | 594 | relative difference ≤ 4.5e−6, tr D²V ≥ \|A\|(1−ω) in all cases; points close to a change of the active set were skipped |
| c10 | the intermediate inequalities of B1 to B4 | 240 | no violation beyond rounding |

## 6. On what the constants depend

| Statement | Constant | Depends on |
|---|---|---|
| Lemma 2.4 | δ, Φ | Λ and c only; existence by contradiction, no bound |
| Lemma 3.1 | r\_M; 8 | r\_M on M, A, δ (used only for fixed M); 8 absolute |
| Lemma 3.3 | δ⁴/4 | δ |
| Theorem 2 | κ/16; λ\_δ in the hypothesis | κ; δ and N |
| Lemma 8.1 | 64(D log N)⁴ | D, N |
| Theorem 1 | n+64(1+n)(K₀ log N)⁴, n = \|Φ\| | N and Λ, the latter through (δ,Φ) and k(Λ,C+1); not effective |

The paper claims nothing stronger at any of these places.

## 7. Readability

Good for an expert who sees the paper for the first time. The proof of Theorem 2 is self-contained, the outline in 1.5 and the plan at the beginning of Section 3 prepare the reader well, and all constants are given where they are needed. Section 9 can be read alone after the statements of Theorems 2, 3, 4, Corollary 1.2 and Lemmas 2.4, 8.1. In my part I met no undefined symbol, and no missing hypothesis except in F2.

## 8. Limits

- Theorem 1 rests on Theorems 3 and 4, which I checked in one pass only.
- Not checked: the cited theorems of other papers (among them [TN], [N], [BE2], Pisier, Lewko), the history and the bibliography. The one exception is [B85]: its Lemma 6, Theorem 4 and Corollary 6 agree with the quotations in 2.6, 8 and Appendix A. I read them in the preprint IHES/M/85/11, in an indexed text with partly garbled formulas.
- Correction of my own working notes: for about a minute they said that Sections 4–7, 10 and 11 had been derived. That was not true then. The entry was withdrawn, and the derivations were done afterwards.

The programs and their outputs are in `checks/paper-question-1/`; the file `README.md` there says which program belongs to which part of this report.
