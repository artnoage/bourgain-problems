*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version of `SECOND-PROOF.md`, Sections 7 to 14; the other sections were given to another auditor. F1 to F4 and F6 are carried out in `SECOND-PROOF.md`; the heading (F3) also names the remark of F1. F5 is carried out on the sheet of P183, with a word on this remark. The programs are in `checks/second-proof-audit-2`. sha256 of the original report: d4e163c16f7cdb09b529c3addbefd8a96ae6ad783db30a4571f1dc6af387edb8.*

# Audit of Sections 7 to 14 of the second proof for problem P183

Outside audit, 31 December 2026. The auditor is an AI agent; no human has checked this report.

**Object.** `SECOND-PROOF.md`, 77974 bytes, sha256 c39fb6ac7a25fbb9189514b3e19996e0f80b7978a7b0f7c83b629edbb3a3e593 (checked; the copy in the public
repository, folder `source/hunt-2026-12-29/targets/p183`, is the same file), and the sheet of P183 (`problem.tex`), 10114 bytes, sha256 7c38a2cbcfb0c52d07937334febd5ffb0fded60ac8a59317c2ef79a21c16fc6f.

## 1. Result

**My part as a whole (Sections 7 to 14): VALID WITH MINOR FIXES.** I found no error, no gap and no hidden assumption in the proofs of Sections 7 to 12.
All fixes concern wording: the heading, one line of Section 13, one ambiguous fraction in Section 9.1. One remark should be added so that the text also covers the
exponents 2400 and 4800 printed on the sheet (finding F1; the repair is four lines long and complete). Nothing in my part speaks against the label "verified".

| Statement | Verdict |
|---|---|
| Proposition 7.1 (oscillatory average, and the lower tail of the norm) | VALID |
| Proposition 8.1 (a small random displacement removes a frequency band) | VALID |
| Section 9.1 (cells, properties c1 to c4, inequality (9.1)) | VALID WITH MINOR FIXES (F4, notation only) |
| Section 9.2 (schedule, inequality (9.2)) | VALID |
| Proposition 9.1 (one frequency band) | VALID |
| Proposition 10.1 | VALID |
| Corollary 10.2 | VALID |
| Claim (11.1), Theorem 1, and (11.2) | VALID |
| Proposition 12.1 | VALID |
| Theorem 2 (a) and (b) | VALID |
| Section 13 (what is settled) | VALID WITH MINOR FIXES (F2) |
| Section 14 (sources) | VALID |

The verdicts for Theorems 1 and 2 use Sections 1 to 6. These belong to another auditor. I read them line by line as well, re-derived every lemma, and found no error (Section 6 below).

The delicate points, in short:
- *Stopping times in Section 9.* The strong Markov property is used correctly. The word V of a trial is independent of the past, and the randomness that smooths (the matrix B\*) is independent of both. Second derivation in 4.1.
- *Sum over the frequency bands.* It converges, with exponent P₀ ≥ 3. The scales between 1 and the window need no sum over bands, because there ν is compared with one bounded function.
- *From L¹ closeness to L^p.* Correct, with constants that do not depend on the smallest scale. Second derivation in 4.3.
- *From ν\_E to the density of states.* The formula holds for all real E and E′. Densities are needed only for energies in [−2−2λ, 2+2λ], and N is constant outside [−2−λ, 2+λ]. So N is C¹ on the whole line, also at the edges.
- *λ → 0.* Only bounds by powers of 1/λ are claimed.

## 2. What is proved, compared with the answer on the sheet

| Answer on the sheet | Second proof | Comment |
|---|---|---|
| absolute λ₀, all real λ with 0 \< abs(λ) ≤ λ₀, no arithmetic condition | the same (Theorem 2) | the two proofs have different, uncomputed λ₀ |
| 1. only one stationary measure for abs(E) ≤ 2 + abs(λ) | Lemma 2.2(a), for all real E and 0 \< abs(λ) ≤ 1/2 | more than on the sheet |
| 1. density with L² norm ≤ abs(λ)^(−2400), L⁴ norm ≤ abs(λ)^(−4800) | Theorem 1, for abs(E) ≤ 2 + 2 abs(λ), with abs(λ)^(−C(p)) | the constants of the text give only 3616 and 5424; with the remark in F1 they give 1206 and 1808 |
| 2. Lipschitz on the whole line with constant abs(λ)^(−4800) | Theorem 2(a), constant abs(λ)^(−C) | the text gives 7232; with F1: 2412 |
| 3. N is C¹ on the whole line, N′ = 0 for abs(E) ≥ 2 + abs(λ), formula for N′ | Theorem 2(b) | the same formula: g\_E(x) = F\_E(−x), and the substitution t = −x turns one into the other |
| every finite p, if abs(λ) is small in terms of p | Theorem 1 | the same order of quantifiers |

So every item of the answer has this second proof; the explicit exponents have it only after the remark in F1 is added.

**Order of quantifiers.** Theorem 1 says: for every finite p there is λ(p) > 0. It does not say that for one fixed λ the density is in L^p for all finite p. Sentences such as "a density in L^p for every
finite p" need the words "if abs(λ) is small in terms of p". The sheet has these words; the heading and Section 13 of the text do not (F2, F3).

**The sentence of the sheet about the second proof.** That there is "a second and shorter proof" is right for items 1 to 3 (see F1 for the exponents). Two details should be more exact (F5).
- "Who was given only the statement": by its own heading and Section 14 the author also had the open literature and this repository as it was before the paper was added, and it used from it the note `lit-checks/P262.md`.
- "By a different route": the overall plan is the same as in the overview of the paper (its Section 1.6): a bound for ν on arcs that are not too short, a band estimate that needs ν only at scales ≥ e^(−N/2), an induction over the bands, and the increments of N by the
  inertia of a Schur complement. The main steps are done differently: flattening in L² of the group instead of a spectral gap on the circle, trials of separate words with a schedule instead of the surplus argument of Paik and Shmalo, twisted averages controlled by the
  regularity of ν alone, and closeness in L¹ to a bounded function instead of a reverse Hölder inequality for a fixed L² bound. The paper says that it is self-contained, and the second proof is self-contained up to [JPT]. So an error in one text does not automatically pass to the other.

## 3. Line-by-line check

In the parts on Sections 7 and 8 exponents are in units of D, so −2 stands for e^(−2D). As in the text, "≲" allows a factor N^C with an absolute C. I recomputed all exponents of Sections 6 to 11 in exact arithmetic (`exponents.py`).

### Section 7
- B\* = W at a stopping time: stop at T\_b, start afresh with the letters after it, 22 times. The strong Markov property gives independent factors. u(B\*) ≤ 22(b+2).
- Lower tail: if the sum of the 22 terms is below −D/10, one term is below −D/220, so abs(sin(z\_i − x\_{B\_i})) \< e^(−D/440). z\_i depends only on B\_{i+1}, …, B\_22, so Lemma 5.2(b) applies conditionally. (10/11)/440 = 1/484 > 1/500.
- (7.1): the set where abs(q\_w) ≤ s lies in two arcs of length C√s, because a\_0² + a\_1² = 1/2 excludes that both coefficients are small. Exponent (10/11)/20 = 1/22.
- (7.2): the order of the operators is right: the operator applied last to the function is the average over B\_22, which acts first on y.
- The three ranges of η contribute exponents 1/2 − 1.4 = −0.9, then 96 − 98 = −2 (j = 8), then −1/2. In the middle range 12 − 26/2 \< 0 makes the Hölder part of the norm harmless, 70·14 = 980 \< 1000 is the hypothesis of Proposition 6.1,
  and 11 uses of the gain 2/11 give the integrable power −2 of η.

### Section 8
- Scales: N − u(PV₀) − 22b lies in [24.5, 25.5], and abs(v\_B) ≤ C e^(22b−s) = C e^(−20D).
- (8.2): the lower bound for abs(Θŷ′)² loses e^(−D/5) twice and e^(−D/10) once, so e^N Θ′ lies between e^(24.5D−44) and C e^(26D). The derivative of 1/Θ′ is at most 2‖Θ‖ abs(Θŷ′), which gives the factor e^(D/5).
- Linearisation: errors O(abs(v\_B)²) and O(abs(v\_B) abs(J)) are both e^(−40D), against a Lipschitz constant e^(27D).
- (8.5) is Lemma 5.1(b) at radius 2e^(−28D). The law of y enters at a small scale only here, and e^(−28D) is far above e^(−M).
- Low frequencies: 23 − 34 = −11 and 20 − 24 − 10 = −14, then +10 from the number of arcs: −1. High frequencies: −20 + 28 − 11 = −3. Middle: the prefactor is −10 + 10 = 0, and Q lies in [c e^(2D), C e^(9D)], inside [e^D, e^(12D)].
- The restriction to good pairs is dropped only after the integrand is non-negative, and ν\_J does not depend on B\*. So the expectation over B\* reaches the square of the Fourier transform of ω. This is correct.

### Section 9
- (c1) to (c4) are correct; (c4) uses Proposition 3.3 at depth 2Γn³, and R\_n ≤ e^(Γn³) because log(1/λ) ≤ C log N. The cells of different depths are not nested; the proof does not use nesting (the increments may be negative, only their sum is used).
- (9.1): the exceptional sets have mass e^(−0.2c₀n) and I\_n e^(−q\_n).
- A rich cell satisfies the first two hypotheses of Proposition 8.1. For the second one: if abs(v − v₀) ≤ C₆^(−1)e^(−s−D), then V₀e^v is within e^(−s−D) of g = V₀e^(v₀), and (c2) holds for every g in G, not only for g in S\_n.
- (9.2): for one value of ℓ the pairs compete for the same distance; the sum of n/s\_i(n) over them is at most C because the n are powers of 2 and n ≤ C e^ℓ. So the loss is an absolute factor.
- (9.3): the bound for u(V) holds for every word, so the number of trials is a deterministic lower bound. Here n ≥ λ^(−c₂/6) absorbs log(1/λ).
- *Stopping times.* In phase k let t be above the window for the last time. The next letter lowers t by at most 2, and from then on only trials are made. So at least m\_k trials take place if there is no success. The start of a trial is a stopping time, the word V is made of the next letters and
  is independent of the past, and the acceptance set depends only on (n\_k, i\_k). So (9.4) and (9.5) are correct. The matrix B\* in Section 8 is an auxiliary independent matrix: only the law of P V x enters.
- The hypotheses of Proposition 8.1 with M = N/2: D ≥ N^(1/10), 1000D ≤ N/440, 30000D ≤ 2s ≤ N/10, abs(N − u(PV₀) − s − 5D) ≤ 0.101D.

### Section 10
- Coverings: a centre x with ρ(x) ≤ 2ρ\_j whose ball of radius 2ρ(x) meets the ball B(x\_j, 2ρ\_j) lies in B(x\_j, 6ρ\_j). For M fixed the radii are at least e^(−M), so the families are finite.
- (10.4): ψ(z\_∞) ≠ 0 forces z\_∞ into the interior of 2I, hence a\_k → 1 and T \< ∞. The bound P(T\<∞) ≤ 8ν(2I) uses a\_T ≥ 1/8. T may be infinite; (2.4) allows this.
- (10.5) and (10.6): constants π²/2 \< 5 and 9π⁴/4 = 219.2 \< 220.
- Case 2: the pulled-back function has Lipschitz constant at most e^M · 440ρ\_IΛ₀³/ε ≤ e^(M₁).
- Final inequality: 8·4·10·C₇ = 320C₇, at most s/(2Λ₀²) by the choice of C₈; then 6·16·20 = 1920.
- The induction in Corollary 10.2 is correct, and the constants do not depend on M.

### Section 11
- *Order of constants:* c₂ and C₀, then Λ₀, s and Λ (absolute exponents), then p, then C₉ and ε, then P₀, then λ. No constant is used before it is chosen. The constant Λ in (H\_M) does not depend on p or P₀; this is essential and true.
- *All bands and the large scales.* No band with k ≤ N₀ is summed. The scales between 1 and e^(−N₀) are covered by the bounded function f₀ = ν\*K\_{N₀} (Proposition 4.1). The bands k > N₀ sum to at most N₀^(1−P₀) ≤ ε/2.
- *No circularity.* Band N₁+1 needs (H\_M) only for M = (N₁+1)/2, and this follows from the bands up to N₁, because A ≤ N₀/8.
- End of the proof: a singular part would give infinite upper density on a set of positive ν measure. The integral for the L^{p′} norm converges for p′ \< p+1.

### Section 12
- (12.1) is the inertia formula. The difference of the two indicator functions is the indicator of 0 ≤ Z \< δ with Z = λv\_k − E − m⁻ − m⁺. The recursion for m\_j and its conjugation with the action on lines are correct.
- The left block carries the energy E′ and the right block E. So the formula contains g\_{E′}\*g\_E, and continuity of E ↦ g\_E in L² is needed for the derivative. It is proved: weak continuity from uniqueness, L¹ continuity from the first part of (11.2), which is uniform in E, and L² continuity by interpolation with L³.
- *Which energies.* Proposition 12.1 holds for all real E. The densities are used only for abs(E) ≤ 2+2λ. This interval contains a neighbourhood of [−2−λ, 2+λ], and N is constant outside [−2−λ, 2+λ]. So the Lipschitz bound and the C¹ statement hold on the whole line, and N′(±(2+λ)) = 0.
- The text defines N by eigenvalue counts, the paper by the spectral measure at one site. The two agree: moments of a fixed order differ by O(1/L), and N is continuous. No fix is needed.
- *Behaviour as λ → 0.* The text claims only bounds by powers of 1/λ. It does not claim that the Lipschitz constant stays bounded.

## 4. Second derivations of the critical steps

I regard Section 9.3, Proposition 8.1 and Proposition 10.1 as the critical steps. The following arguments are mine and do not follow the text.

### 4.1. The failure probability (9.4) by a supermartingale
Let the window of phase k be [a\_k, b\_k], let ε\_k bound the change of t in a trial, let p\_k \< 1 be the success probability and m\_k = floor((b\_k − a\_k − 2)/ε\_k). We know a\_k − ε\_k > b\_{k+1} and N > b\_1.
Put r\_k(t) = 0 for t \< a\_k and r\_k(t) = min(m\_k, 1 + floor((t − a\_k)/ε\_k)) for t ≥ a\_k. Then r\_k(t) = m\_k for t ≥ b\_k − 2, and r\_k(t − x) ≥ r\_k(t) − 1 for 0 ≤ x ≤ ε\_k. Let

```text
Φ_k(t) = (1 − p_k)^{r_k(t)} · ∏_{j>k} (1 − p_j)^{m_j},
```

and let Z = Φ\_k(t) while the procedure is in phase k at the value t, Z = 0 after success, Z = 1 after failure.
A single letter read at t > b\_k leaves t > b\_k − 2, so Z does not change. A trial at t in the window succeeds with probability p\_k, independently of the past. Without success r\_k drops by at most 1, so the new value is at most Z/(1 − p\_k). Hence the conditional
expectation after the trial is at most Z. If t falls below a\_k, then t > b\_{k+1} and Φ\_k(t) = Φ\_{k+1}(t) (or 1, if k = m), so the change of phase does not change Z. Since 0 ≤ Z ≤ 1 and the procedure ends almost surely, P(failure) ≤ Φ\_1(N) = ∏(1 − p\_k)^{m\_k} ≤ exp(−Σ p\_k m\_k). This is (9.4).

### 4.2. Proposition 8.1 in Hilbert space form
Fix a good pair (B\*, J). Put F = χ\_J · (φ∘Θ), let σ be the law of τ\_v, and let Π be the projection of L²(R) onto e^(23D) ≤ abs(ξ) ≤ e^(29D).
- Low part of F: F = H′ − R with ‖H‖₂ ≤ C e^(−34D) and ‖R‖₂ ≤ C e^(−14D). So its norm is at most C e^(−11D).
- High part of F: at most e^(−29D)‖F′‖₂ ≤ C e^(−29D+27D−10D) = C e^(−12D). (The text uses the decay of the Fourier transform of ν\_J instead.)
- The integral I\_J is the pairing of F with ν\_J\*σ, and convolution with σ does not increase the L² norm. So abs(I\_J) ≤ ‖F‖₂‖Π(ν\_J\*σ)‖₂ + C e^(−11D)‖ν\_J‖₂, where ‖F‖₂ ≤ C e^(−10D).
- Sum over the at most C e^(20D) arcs and average over B\*. By Cauchy–Schwarz and Σ\_J ‖ν\_J‖₂² ≤ CΛ the result is ≲ (sup E abs(σ̂(ξ))²)^{1/2} + e^(−D), with the supremum over J and the middle frequencies.
- E abs(σ̂(ξ))² is the average of E exp(−iξ q\_{v−v′}(B\*ŷ\_J)) over pairs (v, v′). Close pairs have mass at most C₆e^(−q). For the others Proposition 7.1 applies with Q between c e^(2D) and C e^(9D).

This gives the bound of Proposition 8.1 again.

### 4.3. The mechanism of Proposition 10.1 for a density
Suppose for a moment that ν = f dx and ‖f − f₀‖₁ ≤ ε. Let I, T, g = W\_T and S = g^(−1) be as in Section 10, and let A ⊂ I be any Borel set. Then ν(S(A)) ≤ ε + C₇Λ₀·abs(S(A)) ≤ ε + (5C₇Λ₀²/ρ\_I)·abs(A) by (10.5). Averaging over {T \< ∞} gives
ν(A) ≤ 8ν(2I)(ε + 5C₇Λ₀²·abs(A)/ρ\_I). For A = I ∩ {f > st′} we have abs(A) ≤ ν(A)/(st′), and ν(2I) \< 4t′ρ\_I. So ν(A) ≤ 8εν(2I) + (160C₇Λ₀²/s)·ν(A), hence ν(A) ≤ 16εν(2I) if s ≥ 320C₇Λ₀².
These are the constants of the text up to the factor 2 that comes from the size of the supports of the test functions. The text needs the version with Lipschitz test functions, because absolute continuity is not known at that stage. The only new point there is the Lipschitz constant of ψ∘g, that is (10.6) and Case 2, and it is correct.

### 4.4. The formula for N′
The diagonal Green function at site 0 is 1/(Z − i0) with Z = λv₀ − E − m⁻ − m⁺, where m⁻ and m⁺ are independent with law g\_E. If Z has a continuous density h, then N′(E) = (1/π) E Im G = h(0) = ½ Σ\_v (g\_E\*g\_E)(λv − E). This agrees with Theorem 2(b).
Check at λ = 0: g\_E is the Cauchy density with centre −cos κ and width sin κ, where E = 2cos κ. So (g\_E\*g\_E)(−E) = 1/(2π sin κ) = 1/(π√(4−E²)), the density of states of the free operator.

## 5. The five delicate steps named by the author

1. Section 9 (information measured for the word V alone, acceptance set independent of the past, deterministic number of trials, choice of the pairs): correct, with the second derivation 4.1.
2. Section 8 (ν enters only at scales ≥ e^(−N/2)): correct. The smallest scale that is used is about e^(−1000D), and 1000D ≤ N/440.
3. Section 10 (two cases, distortion (10.6)): correct.
4. Section 11 (order of the constants): correct.
5. Proposition 3.3 (depth n³): correct. The quoted theorem is used with 2 variables, 4 inequalities and degree 2n.

## 6. Interface with Sections 1 to 6

| Used in my part | Where it is used | Stated and proved in this form? |
|---|---|---|
| Lemma 1.1, for all words and abs(E) ≤ 2+2λ | 9.1, 9.3 | yes |
| (1.1) to (1.4) | 7, 8, 10 | yes |
| (2.4) with T possibly infinite; Lemma 2.2(b) | 7, 9, 10, 12 | yes; for all real E and 0 \< λ ≤ 1/2, as Proposition 12.1 needs |
| Proposition 3.3 (abs(E) ≤ 3, n ≥ 2log(2/λ)) | (c4) | yes; n ≥ N^(1/6) ≥ λ^(−c₂/6) |
| Proposition 4.1 (all x, all abs(E) ≤ 2+2λ) | 10, 11 | yes |
| Lemma 5.1(a), (b) | 8 | yes |
| Lemma 5.2(a) for T\*, level b; Lemma 5.2(b) for T\_b | 7, 8 | yes; C₅ log N ≤ b ≤ min(M, N) holds for b = 1000D |
| Proposition 6.1 (2 ≤ abs(η), 70 log abs(η) ≤ b) | 7 | yes |

I also re-derived the proofs of these statements: the quadratic form in Lemma 1.1; the disjoint translates in Lemmas 2.1 and 3.1; the ℓ² decay; the common zero in Proposition 3.3; the commutator scheme of Lemma 4.2 (Steps A to D); the flattening
argument and the constant C₀ = 2410 in Section 4.2; Section 5; and in Section 6 the Hölder bound, the L² bound by van der Corput and the return to the supremum. I found no error. The binding verdict on them is that of the other auditor.

## 7. Quoted theorems and use of unpublished material

- [JPT], Theorem 1: I compared the quotation with arXiv:1112.0544v1, p. 2 and Section 2. It is correct: at least 2 variables, d even, lower bound (2^(4−k/2) H̃ d^k)^(−k 2^k d^k), H̃ = max(H, 2k+2m). The hypotheses hold in Proposition 3.3: the square is compact and connected, d = 2n is even, and
  H̃ = 16·36^n is at least 4^(n+1) and at least 12. Bibliographic data confirmed (SIAM J. Optim. 23 (2013), 241–255). I did not check the proof of this published theorem.
- It is the only theorem that is quoted and used. The remaining tools are textbook facts.
- *Unpublished material.* No result of an unpublished text is used. Ideas are credited to [H], [KK1], [KK2] (unrefereed); the section titles and numbers named in Section 13 exist in the versions cited.
- *Results of this collection.* The text takes Lemmas 1.1, 3.1 and 3.2 from the note `source/hunt-2026-12-29/lit-checks/P262.md` of this repository, names it as [P], and proves them again. The sheets P263 and P311 are mentioned but not used.

## 8. Attempts to break the statements

Numerical evidence is not proof. No attempt produced a contradiction. The programs are in the folder `checks/second-proof-audit-2`.

- *Proposition 12.1* against direct eigenvalue counts (8·10⁸ sites) for λ = 0.5 and 0.25 and 7 pairs of energies each, up to and across the band edges: all differences are below 2·10⁻⁵, the size of the statistical error.
- *(8.2)* for 1200 borderline configurations with D between 100 and 400: log(e^N Θ′)/D stayed in [24.06, 26.0] (allowed: [24, 27]). For 60 more configurations with 5200 digits the exponent in the derivative bound was at most 0.107 (allowed: 0.2).
- *(10.5), (10.6)* for 4000 random matrices and arcs, and at real stopping times for λ = 0.5 and E = 0.3, 1.9, 2.3: at most 27% and 5% of the allowed values. (10.4) was confirmed within the sampling error.
- *(9.4)* against an adversary who controls every change of t inside the allowed bounds (value iteration): never above the product bound. *(9.2)* as a linear program over all possible p\_{n,i}: the minimum grows linearly with the number of n.
- *Proposition 6.1*, the input of Section 7: for three pairs (λ, E) and b = 388 the average over two stopped products, with the worst test function that is constant on 120 arcs, falls to the sampling noise (about 0.012) for η ≥ 32.
- *Lemma 4.2*, Steps A to D, carried out as written with scaled constants and 1200 digits: types, signs, ranges and the halving are right. *Lemma 1.1*: all words up to length 16 and a search up to length 4000, no violation.
- *Consistency with known results.* N is not Hölder continuous of order above 2log 2/arccosh(1+λ), which tends to infinity as λ → 0. This does not contradict the theorems.

## 9. Findings and exact corrections

Every "old" text below occurs exactly once in the file named. None of the findings affects a proof.

**F1 (minor; the text is weaker than its heading; complete repair).** The heading says that the text proves the theorems of the paper. These contain the exponents 2400 and 4800, and so does the sheet. Section 11 gives only the L² norm ≤ C λ^(−C₂/2), the L⁴ norm ≤ C λ^(−3C₂/4) and the Lipschitz constant ≤ C λ^(−C₂)
with C₂ = 7231. The missing step is short: f is close to f₀ in L¹, and f₀ is bounded by C₇Λ₀. Add this remark at the end of Section 11 of `SECOND-PROOF.md`.

Old:

```text
## 12. The integrated density of states; proof of Theorem 2
```

New:

````text
**Remark (exponents).** Take p = 10 and write f = f<sub>λ,E</sub>, so $`f_0=f*K_{N_0}`$. By (11.2) with m = N<sub>0</sub> and the bound for $`\sum_{k>N_0}k^{-P_0}`$ in the proof of the Claim, $`\|f-f_0\|_1\le\varepsilon`$. Here $`\varepsilon\le\Lambda_0^{-40}`$, because $`2000\,\varepsilon\le(3s)^{-20}`$ and $`3s\ge\Lambda_0^2`$.
The bound for $`\int f^{p'}dx`$ in the proof of Theorem 1, with p′ = 3 and p′ = 5, gives $`\|f\|_3\le C\Lambda^{2/3}`$ and $`\|f\|_5\le C\Lambda^{4/5}`$, and f<sub>0</sub> satisfies the same bounds. As $`\Lambda=\Lambda_0^3/\lambda`$ and C<sub>0</sub> = 2410, for small λ
```math
\|f-f\_0\|\_2\le\|f-f\_0\|\_1^{1/4}\|f-f\_0\|\_3^{3/4}\le C\Lambda\_0^{-10}\Lambda^{1/2}\le1,\qquad\|f-f\_0\|\_4\le\|f-f\_0\|\_1^{1/16}\|f-f\_0\|\_5^{15/16}\le C\Lambda\_0^{-5/2}\Lambda^{3/4}\le1 .
```
Since $`0\le f_0\le C_7\Lambda_0`$ and $`\int f_0=1`$, we get $`\|f\|_2\le(C_7\Lambda_0)^{1/2}+1\le\lambda^{-1206}`$ and $`\|f\|_4\le(C_7\Lambda_0)^{3/4}+1\le\lambda^{-1808}`$ for all small λ and all |E| ≤ 2+2λ. So $`C'(\lambda)\le\lambda^{-2412}`$ in Theorem 2(a).

## 12. The integrated density of states; proof of Theorem 2
````

If this remark is not added, the sheet should say that the second proof has larger exponents (alternative text in F5).

**F2 (minor; a sentence stronger than what is proved).** Section 13, "Settled": the L^p bound is stated for all 0 \< abs(λ) ≤ λ₀ and "all energies". It is proved for abs(λ) ≤ λ(p) and abs(E) ≤ 2+2abs(λ).

Old:

```text
$`\|f_{\lambda,E}\|_{L^p}\le C_p|\lambda|^{-C_2}`$, 
```

New:

```text
$`\|f_{\lambda,E}\|_{L^p}\le C_p|\lambda|^{-C_2}`$ (for finite p, $`|\lambda|\le\lambda(p)`$ and $`|E|\le2+2|\lambda|`$), 
```

**F3 (minor; the same point in the heading, and the word "different", see Section 2).** The paper has every finite p as well, under the same condition.

Old:

```text
by a different and shorter route, and it gives a density in L^p for every finite p.
```

New:

```text
by a shorter route (the overall plan is the same, the main steps are different), and for every finite p it gives a density in L^p if |λ| is small in terms of p.
```

**F4 (notation).** Section 9.1: the fraction N/50Γ must be read as N/(50Γ). With the other reading s\_{I\_n} ≤ N/20 would fail.

Old:

```text
2^j\le(N/50\Gamma)^{1/3}\}
```

New:

```text
2^j\le(N/(50\Gamma))^{1/3}\}
```

**F5 (sheet, accuracy).** File `problem.tex` of P183.

Old:

```text
Another AI agent, who was given only the statement, found a second and shorter proof by a different route (\texttt{SECOND-PROOF.md}).
```

New, if the remark of F1 is added:

```text
Another AI agent, who had only the statement, the open literature and this collection as it was before the paper, found a second and shorter proof (\texttt{SECOND-PROOF.md}). It has the same overall plan, but different arguments for the main steps.
```

New, if the remark of F1 is not added:

```text
Another AI agent, who had only the statement, the open literature and this collection as it was before the paper, found a second and shorter proof (\texttt{SECOND-PROOF.md}). It has the same overall plan, but different arguments for the main steps, and larger absolute constants in place of the exponents \(2400\) and \(4800\).
```

**F6 (optional; one more half-sentence for the reader).** Section 9.3, the lower bound for the number of trials. The statement is correct, but the reason is not written: t can rise above ℐ\_k again after a trial, and then single letters are read again.

Old:

```text
by trials alone. So without success at least
```

New:

```text
by trials alone (after the last moment at which t is above ℐ<sub>k</sub>, one letter lowers t by at most 2, and then only trials follow). So without success at least
```

## 10. Limits of this audit

- Sections 7 to 14 were checked line by line. Sections 1 to 6 were read and re-derived once, for the interface.
- The proof of the published theorem [JPT] was not checked, only its statement and its use.
- From the paper on P183 I read the abstract, Section 1 and single lines found by a text search, after I had formed my opinion, and only to compare statements, sources and plan. I did not open any other report on the second proof.
- λ₀ is not computed in the text, and I did not try to compute it.
