*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version of `NOTE-TILDE-PROBLEM.md`, the complete text. Its verdict is VALID WITH MINOR FIXES: no error and no gap in any statement or proof; the findings concern credit, history and one misleading hint in Section 7. The findings F1 to F11 are corrected in the published version. sha256 of the original report: 6ec43c3fc295d60f0348e6b198f33d704ae30e88062d090e7e342d02c3f1ff98.*

# Audit C of `NOTE-TILDE-PROBLEM.md` (complete note)

**Object.** The audited version, 35872 bytes, sha256 bfb2d199b7c8d0cd9028d49e9c59ebc52d0b54658ba0d4284d8aadadab821f98 (checked).

The auditor is an AI agent. I had not seen the first note [N] before. I read it only after my first complete pass, to check what is quoted from it. I did not read its two audit reports or any other report on this text.

## 1. Verdict

**Whole note: VALID WITH MINOR FIXES.**

I read the note five times line by line and recomputed all constants. I found no error and no gap in any statement or proof. The fixes concern credit, history and one misleading hint about the open problem in Section 7. I found no published solution of the tilde problem for any infinite discrete abelian group; the limits of this search are in Sections 6 and 7.

| Part of the note | Verdict | See |
|---|---|---|
| Section 1: definitions, remark on Ã, Sidon ⟹ (T) ⟹ (S), comparison after Theorem 2 | VALID | F10 |
| Lemma 1, case (S) | VALID | |
| Lemma 1, case (T) | VALID | |
| Proposition 2 | VALID | |
| Theorem 2 | VALID | F6 |
| Lemma 3 | VALID | F1 (credit) |
| Adding finitely many elements | VALID | |
| Theorem 1 | VALID | |
| Theorem 3 | VALID | |
| Theorem R | VALID | |
| History, credit, open questions (parts of Sections 1, 7, 9) | VALID WITH MINOR FIXES | F1–F5, F7–F9, F11 |

The note contains no corollaries.

## 2. Findings

No finding touches a theorem or a proof. F1, F3 and F4 should be corrected before publication. F2, F7 and F8 are minor. The others are optional.

**F1. Credit for Lemma 3. Should be corrected.**
Place: Section 5, sentence after Lemma 3 ("This is a special case of a theorem of Pisier"); Section 9, last sub-item on Bourgain's preprint.
Problem: for vector spaces over F\_p the criterion is older than Pisier's theorem. Without the explicit constant, Lemma 3 is a corollary in G. Benke, *Arithmetic structure and lacunary Fourier series*, Proc. AMS 34 (1972), 128–132: if all elements of Γ have the same prime order, linear growth is equivalent to the Sidon property. The proof there starts from Horn's theorem on unions of independent sets. Benke refers for comparison to M.-P. Malliavin-Brameret and P. Malliavin, *Caractérisation arithmétique d'une classe d'ensembles de Helson*, C. R. Acad. Sci. Paris 264 (1967), 192–193.
Evidence that I read: the corollary of Benke in an excerpt (search index). Pisier, Bull. AMS 8 (1983), p. 89 ("In the particular case G = Z(p)^N, with p a prime number, a positive answer (as well as a complete arithmetic characterization) was given in [3]"). Bourgain, Bull. SMF 111 (1983), p. 422, Prop. 1.2, Bourgain's preprint, Proposition 2, Graham–McGehee, Chapter 13, and Lewko, arXiv:2606.06669v1, Section 1, quote the result that every Sidon set in such a group is a finite union of independent sets. I could not open the C. R. note itself.
Corrected text: "For vector spaces over F\_p this criterion, without an explicit constant, is a corollary in Benke (1972), and according to Pisier (1983) a complete arithmetic characterization of Sidon sets in this case was given already by M.-P. Malliavin-Brameret and P. Malliavin (1967). Pisier's theorem (see Section 9) extends the criterion to all discrete abelian groups. Here is a short proof with the help of Rider's theorem (Theorem R in Section 8)." Add both references in Section 9.

**F2. "The group ℤ, for which the problem was stated originally" (Section 7). Minor.**
The sources do not support "originally". Blei (Trans. AMS 193, 1974, introduction) asks for every discrete abelian group Γ: "A natural question, the answer to which is still not known, is the following: Can we have a non-Sidon set E ⊂ Γ, and A(E) = Ã(E)?" (symbols restored from garbled text). Graham and McGehee (1979, Chapter 13) list the problem for subsets of ℤ.
Corrected text: "This includes the group ℤ, for which Graham and McGehee list the problem; Blei (1974) states it for all discrete abelian groups."

**F3. The hint with the measures κ (Section 7, last sentence). Should be corrected.**
Text: "By Proposition 2 this loss can be avoided if there is a probability measure κ with |κ̂| ≥ ½ on a large part of Λ∩W and with only O(m) coefficients larger than δ".
(i) The hint is circular. Since δ < ½, the large part I lies in {|κ̂| > δ}. So |I| = O(m) by counting, and Proposition 2 is not needed.
(ii) Such κ do not exist even where linear growth is trivial. Choose unimodular ε\_γ with ε\_γ∫γ dκ = |κ̂(−γ)|. Then

|I|²/4 ≤ ∫|Σ\_{γ∈I} ε\_γ γ|² dκ ≤ |I| + T + δ|I|²,

where T is the number of ordered pairs γ ≠ γ′ in I with |κ̂(γ′−γ)| > δ. So T ≥ (¼−δ)|I|² − |I|. For infinite Λ, Lemma 1 with c = c\_0 forces δ ≤ c\_0 < ¼ (test ν = (1−δ)dx + δε\_0 and p = γ). If Λ is linearly independent over F\_2, the sums γ+γ′ of different unordered pairs are different. So κ has at least T/2 coefficients larger than δ, and this is of order m² if |I| ≥ ηm.
Corrected text: "By Proposition 2 the loss can be reduced if there is a probability measure κ with |κ̂| ≥ ½ on a fixed proportion of Λ∩W for which the set S of all χ ∈ W∖{0} with |κ̂(χ)| > δ is small: then |Λ∩W| ≤ C(1 + m log(e(1+|S|/m))) for m = dim W ≥ 1, with C independent of W. One cannot ask for |S| = O(m); this fails already for linearly independent Λ. I do not know measures with small S for general Λ."

**F4. Credit for the linear bound for fixed r (Section 1 after Theorem 3; Section 9). Should be corrected.**
Problem: the bound |Λ∩[B]\_r| ≤ K\_r(Λ)|B| is credited only to [N]. In substance it is a consequence of a theorem of Bourgain (1984): if Λ has (S) and D is dissociate, then Λ∩D^r is a Sidon set for every r (preprint IHES/M/85/11, Section 6, Proposition 14; Hartman's review Zbl 0565.43006). [N] says itself that its Theorem A is a uniform form of this theorem and can be deduced from it. The present note never mentions Proposition 14.
Corrected text in Section 1: "For each fixed r there is the better bound |Λ∩[B]\_r| ≤ K\_r(Λ)|B|. It goes back to Bourgain's theorem of 1984 that Λ∩D^r is a Sidon set if Λ has (S) and D is dissociate; [N], Theorem A, gives a uniform form for all discrete abelian groups. But there the dependence of K\_r(Λ) on r is not controlled." Add in Section 9 a sub-item "Proposition 14" to the list for the preprint.

**F5. Blei's theorem says more than is quoted (Section 9). Recommended.**
His abstract has two parts. (i) E is a Sidon set if every F ⊂ E of the class described in the note is a Sidon set. (ii) is the part quoted. Together they give: if all subsets of E have (T), then E is a Sidon set, in every discrete abelian group. (In the introduction (i) is stated for metrizable G; the general case follows because a non-Sidon set contains a countable non-Sidon set.)
Added text: "By part (i) of the abstract the hereditary form of the tilde problem (all subsets of Λ have (T)) is also due to Blei. In Theorem 1 only Λ itself is assumed to have (T)."

**F6. "In every discrete abelian group" (Summary, Theorem 2). Optional.**
True, but for torsion-free Γ, in particular for ℤ, the only finite subgroup is {0} and Theorem 2 is empty. One sentence after Theorem 2 should say so.

**F7. Missing references (Section 9). Minor.**
L. Pigno, S. Saeki, *Fourier–Stieltjes transforms which vanish at infinity*, Math. Z. 141 (1975), 83–91, is the source of the question; it is given in [N], but not here. Property (S) is property (α) on p. 90, and Remark (1) on p. 91 reads: "We do not know whether or not property (α) characterizes Sidon sets if G is compact." Bourgain's preprint, Section 6, refers for this question also to López–Ross, *Sidon Sets* (1975), p. 165, and to Graham–McGehee, p. 409. D. Rider, Duke Math. J. 42 (1975), 759–764, and S. W. Drury, C. R. Acad. Sci. Paris 271 (1970), 162–163, are named in Section 8 without a reference. The published version of Bourgain's preprint is Lecture Notes in Math. 1153 (1985), 96–127. For the last three texts I checked the bibliographic data only.

**F8. Ramsey (Section 9). Minor.**
The quoted passage is also in the published, open paper: Colloq. Math. 70 (1996), 103–132, there on p. 108. Cite this version.

**F9. Hartman's review (Section 9). Optional.**
The review states the estimate for finite F "of sufficiently large cardinality", and adds that the author claims that the proof works also for G = 𝕋.

**F10. Cosmetic points. Optional.**
(i) Remark on Ã: the infimum in the quotient norm need not be attained; write "choose f\_n with ‖f\_n‖₁ ≤ M+1". (ii) One letter has two meanings: c\_0 (number, space), κ (measure in Proposition 2, number in Theorem R), p (prime, polynomial), S (set, property), C\_p (constant) beside C\_F, C\_A (spaces). (iii) "For p = 2 and countable Γ": countably infinite.

**F11. "So Theorem 2 does not contain Proposition 16" (Section 9). Optional.**
This is right in general, but not for Γ of bounded exponent N. Let I be a maximal quasi-independent subset of Λ\_0∖{0} (no nontrivial relation with coefficients −1, 0, 1; Bourgain calls such sets dissociated) and W = ⟨I⟩. Then Λ\_0 ⊂ W and |W| ≤ N^{|I|}, while log d(Λ\_0) ≥ c|I| with an absolute constant c > 0. The inclusion and the last bound are also used in Bourgain's proof of Proposition 16. So Theorem 2 gives log d(Λ\_0) ≥ c′|Λ\_0|^{1/2} for large Λ\_0, with c′ depending on Λ and N. This is stronger than Proposition 16.
Corrected text: "In groups with elements of large order d(Λ\_0) can be much smaller than |W|, so Theorem 2 does not contain Proposition 16 in general. For Γ of bounded exponent it does."

## 3. Line-by-line check

**(a) Definitions.**
- ∫p dν = Σ p̂(γ)ν̂(−γ) agrees with ν̂(γ) = ∫γ̄ dν.
- (T) is the property of the tilde problem. Graham–McGehee ask whether "A(E) = C\_0(E) whenever A(E) = Ã(E)".
- The remark on Ã is right in both directions, also for non-metrizable G. The set {φ≠0} is countable, so a sequence k\_n is enough. Off the finite set {|φ| ≥ ε} we have |φ\_n−φ| ≤ 2ε. In the converse direction one cluster point is enough. Nets give nothing new, since uniform convergence on Λ is metrizable.
- Sidon ⟹ A(Λ) = c\_0(Λ): the adjoint is bounded below, so the map is onto (closed range theorem).
- Comparison after Theorem 2: with A = Λ∩W and n = |A|, n/S(Λ) ≤ E‖Σ ε\_γγ‖\_∞ ≤ C√(n log 2|W|). This gives the claim.
- "Sidon set" has one meaning, and 0 ∈ Λ is allowed. Lemma 3 and Theorem R exclude 0; Theorem 1 removes Φ∪{0} and adds it again. The note never uses that (T) passes to subsets.

**(b) Lemma 1.**
- Negation: c < 1, and for each (δ,Φ,Ψ) there are F, p, ν with |ν̂| ≤ δ on (R+Ψ)∖{0}. This is exactly the condition used. Smoothing with k keeps it, since |k̂| ≤ 1.
- Order: δ\_{J+1}, Φ\_{J+1}, Ψ\_{J+1} depend only on G\_J and on F\_i, p\_i with i ≤ J. We have δ\_{J+1} ≤ c/14 < 1 and Ψ\_{J+1} ≠ ∅.
- Translate: (pg)\_t = p\_t g\_t, so one t serves both factors. The mean over t is ∫G\_J·∫pg.
- Convolution: for χ ∈ R and ψ ∈ spec G\_J, χ−ψ ∈ R+Ψ\_{J+1}. The term ψ = χ is Ĝ\_J(χ)ĝ\_t(0) = Ĝ\_J(χ), also if χ ∉ spec G\_J.
- (2.1): the sum of c2^{−i−4} over i ≥ 0 is c/8, so ∫G\_J ∈ [7/8, 9/8].
- Convergence holds on R only, and only R is used: at 0 for the mass and on −Λ for the pairing with p\_j and for membership in c\_0. So in case (T) nothing is needed outside R.
- The whole sequence converges on R. So every weak* cluster point has these coefficients, and G need not be metrizable.
- |∫p\_j dμ| ≥ 7c/8 − c/16. The bound c/4 in the note is safe, and it contradicts < c/8. The signs are right: ∫γ dμ = μ̂(−γ) with −γ ∈ −Λ ⊂ R.

**(c) Proposition 2.**
- Step 1: Δ is compact and convex, ℂ^S is convex, L is affine in σ and convex and continuous in a. So Sion's theorem applies. The infimum over a is −∞ exactly if |σ̂(χ)| > δ for some χ ∈ S. Since 0 ∉ A and 0 ∉ S, the mean values vanish; so λ ≥ 0, and this gives Σ|a\_χ| ≤ 2c\_0/δ.
- Step 2: β = 2√2c\_0/δ. The number of multisets is binom(4|S|+k, k). Hoeffding's exponent is 2(c\_0²/2)/(k(2β/k)²) = kc\_0²/(4β²) = kδ²/32. The union over N points, two parts and two signs gives 4N·exp(−kδ²/32) < 1 for k > 32δ^{−2}log(4N).
- Step 3: T is diagonal with real determinant Π|κ̂(−γ)|² ≥ 4^{−n}. T𝓑 ⊂ ∪K uses T(i^j p) = i^j Tp. K\_0 ⊂ e^{−2}𝓑 since 3√2c\_0 = e^{−2}, and the real dimension 2n gives e^{−4n}. (3.5): the average of the translates lies in K\_0 because the g\_j have mean value 0; Brunn–Minkowski for N sets follows by induction; K = ∅ is trivial.
- Final inequality: 4 − log 4 = 2.61… > 2.
- c\_0 is absolute. There is no hidden dependence on δ, W or Λ, and S = ∅ is allowed.

**(d) Theorems 2 and 1.**
- A measure on H, considered on G, has coefficient 0 at every χ ∉ W. So (3.1) follows from Lemma 1.
- Theorem 2: |S| ≤ |W| and 1 ≤ k ≤ C\_δ(1+log|W|) give the claim, also for W = {0}.
- Theorem 1, minimal W: m ≥ 2 because D ≥ p−1 and 0 ∉ Λ′.
- (a): the probability (p^{m−1}−1)/(p^M−1) is right for M = m (ψ ∈ W) and M = m+1 (ψ ∉ W). The quotient is p² + (p²−1)/(p^{m−1}−1) ≤ p²+p+1.
- (b): for fixed ψ the "+1" covers both 0 ∈ R and a possible 0 ∈ Λ, since both give the same χ = ψ. The elements of Φ are counted.
- (c): m ≤ k ≤ C\_pδ^{−2}m. The final inequality fails for all D ≥ D\_0, where D\_0 depends only on p, δ, |Φ|, |Ψ|. These are fixed before A\_0 and W. So |A| ≤ D\_0 dim span A holds for all finite nonempty A ⊂ Λ′. The size of Γ plays no role.

**(e) Lemma 3 and Theorem R.**
- Greedy basis: A\_s is an initial segment, so E∩A\_s is a basis of its span. Integration over s gives the factor 1/D.
- Since E is independent, x ↦ (g(x))\_{g∈E} is onto U\_p^E. So one x serves all g ∈ E.
- The mean of m(ωz) is |z|sin(π/p)/(π/p) ≥ (2/π)|z|, with equality for p = 2.
- (8.1) is needed for all c ∈ ℂ^A, and this is what is proved. κ = 2/(πD) ≤ 1.
- Theorem R: L\_0 and the average L are bounded by the norm |||·|||. (8.2) is right. k\_b(e\_g) = τb\_g, k\_b(−e\_g) = 0, |k\_b(m)| ≤ τ^{|m|}.
- If g′ = −g ∈ A, and for F\_2 (where −g = g), the exponent m = −e\_{g′} is admissible and φ\_g(m) need not vanish. The factor k\_b(m) = 0 removes this term. This is treated correctly.
- τ = κ²/2 ≤ ½ gives τκ²−τ² = κ⁴/4.

**(f) Theorem 3.**
- κ̂(χ) = ρ^{|Q|}, and ρ^r ≥ 1 − r/(2r) = ½ by Bernoulli's inequality.
- χ ∈ S gives |Q| < 2r log(1/δ) = l.
- The number of subsets with at most l elements is at most (M+1)^{⌊l⌋} ≤ (M+1)^l, also for non-integral l.
- |ν̂| ≤ δ on W∖{0}. The last estimate uses r ≥ 1 and log(M+1) ≤ log(2M). The assumption δ ≤ ½ is harmless; δ < 1 is enough.

## 4. Second derivations

**4.1 Lemma 3 without Theorem R, with constant 8D².**
Let A ⊂ Γ∖{0} be finite, pΓ = 0 and |A′| ≤ D dim span A′ for all nonempty A′ ⊂ A.
1. Greedy basis: for every w ≥ 0 on A there is an independent E ⊂ A with Σ\_E w ≥ D^{−1}Σ\_A w.
2. By von Neumann's minimax theorem for the finite game with payoff 1[g∈E] there is one probability π on the independent subsets of A with π(g∈E) ≥ 1/D for all g ∈ A.
3. For b ∈ 𝕋^A, 0 < τ ≤ ½ and independent E let R\_b = Π\_{g∈E}(1+2τRe(b\_g ḡ)) ≥ 0 and K\_E = ½(R\_b − iR\_{ib}). Then ∫R\_b = 1 and ‖K\_E‖₁ ≤ 1. For g ∈ E, ∫gK\_E dx = τb\_g; for p = 2 this is τ(Re b\_g − iRe(ib\_g)) = τb\_g. For p ≥ 3 and χ = −g with g ∈ E the integral is 0. For all other χ ≠ 0 its modulus is at most 2τ².
4. Let μ = ∫K\_E dπ(E), and choose b\_g with b\_gc\_g = |c\_g|. Then ‖Σc\_g g‖\_∞ ≥ Re∫Σc\_g g dμ ≥ (τ/D − 2τ²)Σ|c\_g|, and τ = 1/(4D) gives Σ|c\_g| ≤ 8D²‖Σc\_g g‖\_∞.

So Theorem 1 does not depend on Theorem R. The averaging over independent sets is Bourgain's idea (preprint, Theorem 4, (4)⟹(1), and Corollary 5).

**4.2 Lemma 3, third route.** By the Rado–Horn theorem A is a union of ⌈D⌉ independent sets. Each is a Sidon set, and finite unions of Sidon sets are Sidon sets (Drury).

**4.3 Theorem R in general, with random measures.**
We may take Γ = ⟨A⟩, so G is metrizable. By (8.1) and duality there are measures μ\_ω on G (ω ∈ Ω = 𝕋^A) with ‖μ\_ω‖ ≤ 1 and ∫ω̄\_g(∫g dμ\_ω)dω = κ. Replace μ\_ω by ∫\_G ε\_t ∗ μ\_{(ḡ(t)ω\_g)\_g} dt. Then μ\_{(g(s)ω\_g)\_g} = ε\_s ∗ μ\_ω. For u\_χ(ω) = ∫χ dμ\_ω this gives û\_χ(m) = 0 unless Σm\_g g = χ. Moreover û\_g(e\_g) = κ, and Σ\_m|û\_χ(m)|² = ‖u\_χ‖₂² ≤ 1 by Parseval. Put ν\_b = ∬K\_b(conj(ωω′)) μ\_ω∗μ\_ω′ dω dω′. Then ‖ν\_b‖ ≤ ‖K\_b‖₁ ≤ 1 and ∫g dν\_b = Σ\_m k\_b(m)û\_g(m)² = τκ²b\_g + O(τ²) with constant 1. This confirms (8.2) and the factor 4κ^{−4}.

**4.4 Theorem R over F\_p.** (8.1) with c = 1\_{A′} and the union bound over the |span A′| points of the quotient group give κ|A′| ≤ C√(|A′| log(4|span A′|)). So |A′| ≤ C\_pκ^{−2} dim span A′, and 4.1 applies.

**4.5 Volume step (3.5) with Prékopa's theorem.** The set of all (q,u) with Re(i^j q) ≤ 3c\_0+u\_j on H is convex. So its section volume V(u) is log-concave in u = (u\_0,…,u\_3). It is invariant under translations by H. If the u\_j have mean value 0, then V(u) = Π\_y V(τ\_y u)^{1/N} ≤ V(0). This is (3.5).

## 5. Attempts to refute the results

I tested directly whether the conclusion of Lemma 1 can hold for non-Sidon sets. In all cases below the test measures have small coefficients at all χ ≠ 0, so (S) and (T) both fail. They then fail for every larger set too, because the conclusion of Lemma 1 passes to subsets.

- **Subspaces U of growing dimension.** Take ν = Π(1+η Re b) over a basis. All nontrivial coefficients are at most η, but ν and Haar measure become mutually singular. With f = sgn(density−1) and p = (f−mean f)/(1+|mean f|) we get ∫p dν → 1. A finite Φ is avoided by passing to a subspace.
- **Sums E+F with E, F infinite and E∪F independent over F\_2, and thin parts of them with |Λ∩W| of order m log m.** Let D be odd, and let N(j) ⊂ {1,…,n}, 1 ≤ j ≤ n, have D elements each and pairwise at most one common element (such sets exist for n ≥ CD²). Take x\_1,…,x\_n ∈ E and y\_1,…,y\_n ∈ F, as functions with values ±1, and A = {x\_iy\_j : i ∈ N(j)}. So |A| = Dn, and all x\_i, y\_j span a space W of dimension m = 2n. A union bound over 4^n points gives signs ε\_ij such that p = (2n√D)^{−1}Σε\_ij x\_iy\_j has ‖p‖\_∞ ≤ 1. Put ℓ\_j = Σ\_{i∈N(j)}ε\_ij x\_i. Let x be uniform, and let the y\_j be independent given x, with mean η·sgn ℓ\_j(x), 0 < η < 1. By Khintchine's inequality ∫p dν = η(2n√D)^{−1}Σ\_jE|ℓ\_j| ≥ η/(2√2). The coefficient of ν at Π\_{i∈I}x\_i·Π\_{j∈B}y\_j is 0 if B = ∅ ≠ I. If |B| = b ≥ 1, its modulus is at most η^b·min(1, Cb/√D): choose j ∈ B and fix all x\_i except those with i ∈ N(j) and i ∉ N(j′) for the other j′ ∈ B; what is left is the sign of a sum of at least D−b+1 independent signs, shifted by at most b−1. So all nontrivial coefficients are O\_η(D^{−1/2}). With D → ∞, for instance D ≈ log n, the conclusion of Lemma 1 fails.
- **Random sets A in F\_2^m with |A| = Dm, D → ∞** (for example D = log m). Let p = Σε\_g g with random signs and dσ = e^{βp}/Z with β = c√(m/n), n = |A|. A moment computation (sketched, not written out in full) gives ∫p dσ ≥ c′‖p‖\_∞ with high probability. The coefficients are O(D^{−1/2}) on A, and O(D^{−1}) plus an exponentially small term at the other χ ≠ 0. So random sets with |Λ∩W| of order m log m give no counterexample.
- **Unions with translates, A∪(χ+A) with A as above.** They contain A, so nothing new is needed.

**Known facts.** In the discrete groups I know no non-Sidon set with (T) or (S), and I found none in the sources. Theorem 1 agrees with Blei's theorem and with Bourgain's Proposition 14 where they apply. Non-Helson compact sets E with A(E) = Ã(E) exist in non-discrete groups (intervals), but they are not covered by the note.

**Does the argument prove too much?** I see no sign of it.
- Positivity of the test measures is essential. In the proof of Lemma 1 it is what bounds the mass of G\_J by the single coefficient at 0. For complex measures the lemma would be far too strong: if |∫p dν| ≤ c‖p‖\_∞ held with some c < 1 for all p ∈ C\_Λ and all complex ν with ‖ν‖ ≤ 1 and |ν̂| ≤ δ on −Λ, then Λ would be a Sidon set with constant 1/δ, directly by the Hahn–Banach theorem.
- Outside the verdict, as a sketch only: the proof of Theorem 1 seems to work for all Γ of bounded exponent N. In (a) replace random subspaces by annihilators in V = W+ℤψ of ⌊log₂N⌋+1 random elements of the dual group of V. In the last step replace Lemma 3 by Pisier's theorem. For elements of unbounded order, and for ℤ, the argument gives nothing. This is no conflict with a known fact.

**Numerics** (sanity checks, no proof; the programs `numerics.py`, `numerics2.py`, `numerics3.py` are in the folder `checks/tilde-problem-c/`).
- (3.5): the largest ratio vol K(g)/vol K\_0 over random mean-zero g was 0.999985 (ℤ\_3), 0.998 (ℤ\_4), 0.996 (ℤ\_5, two sets A), 0.945 (ℤ\_6). It must be at most 1.
- The subspace probabilities in (a) are exact for p = 2, 3, 5, 7, m = 2,…,7, M = m, m+1.
- The mean of m(ωz) agrees with sin(π/p)/(π/p) for p = 2, 3, 5, 7.
- The Riesz product identities of 4.1 hold to 10^{−15} for p = 2, 3, 5.
- Five small sets in F\_2^2 to F\_2^4: the exact Sidon constants for real coefficients are between 1 and 2.5, below 8D² and 4(πD/2)⁴.
- Finite form of (T) in F\_2^8, linear programming with |σ̂| ≤ 0.05 on S = A: the largest ∫p dσ found is 0.050 for independent A and grows to 0.275 for |A|/m = 32.
- Random A in F\_2^22, D = 2, 8, 32, 128: ∫p dσ/‖p‖\_∞ is between 0.33 and 0.38. The largest coefficient on A falls from 0.28 to 0.044, off A from 0.098 to 0.017 (β = 0.4√(m/n)). In a first, smaller test (F\_2^14, β = 0.7√(m/n)) the coefficients off A did not fall yet; they stayed between 0.31 and 0.45.
- Thin parts of E+F, exact, η = ½: for n = 7, D = 3 the integral is 0.35 and the largest nontrivial coefficient is 0.25; for n = 21, D = 5 they are 0.30 and 0.19.
- Proposition 2 itself cannot be tested in small cases: for κ = ε\_0 and A ≠ ∅, (3.1) forces δ ≤ c\_0 ≈ 0.032, so k > 31000·log(4N), and this is larger than |A|.

## 6. Literature

**Result.** I found no published solution of the tilde problem for vector spaces over F\_p or for any other infinite discrete abelian group, up to 31 December 2026. The question of Pigno and Saeki also appears as open in all sources that mention it. The statements of the note on what is open are correct, up to F2 and F3. The statements on credit need F1, F4 and preferably F5.

**Opened and read, at the places named in this report**
- J. Bourgain, *Propriétés de décomposition pour les ensembles de Sidon*, Bull. SMF 111 (1983), 421–428 (Numdam PDF).
- J. Bourgain, preprint IHES/M/85/11 (February 1985), the complete text in a search index, with garbled formulas.
- J. Bourgain, *Geometry of Banach spaces and harmonic analysis*, Proc. ICM Berkeley 1986, 871–878 (open proceedings of the International Mathematical Union): Section 4. It treats the dichotomy conjecture and the cotype dichotomy for Sidon sets and does not mention the tilde problem or B\_0.
- G. Pisier, *Arithmetic characterizations of Sidon sets*, Bull. AMS 8 (1983), 87–89 (text in a search index).
- C. C. Graham, O. C. McGehee, *Essays in commutative harmonic analysis* (1979), Chapter 13 (text in a search index).
- R. C. Blei, Trans. AMS 193 (1974), 55–65: abstract (Crossref) and an excerpt of the introduction (search index).
- S. Hartman, review Zbl 0565.43006 (zbMATH Open API).
- L. T. Ramsey, *Comparisons of Sidon and I\_0 sets*: manuscript of 1995 and published version, Colloq. Math. 70 (1996), 103–132, the passage on p. 108.
- M. Lewko, arXiv:2606.06669v1 (4 June 2026): abstract, Section 1, references. It proves that Sidon sets are finite unions of quasi-independent sets in groups of bounded torsion. The tilde problem is not treated.
- A. Uyar, *The Sidon–analyticity dichotomy on the integers*, 28 December 2026 (Zenodo 10.5281/zenodo.25705883, LaTeX source): introduction and Sections 1–3, all statements, and a word search of the whole source. It is not refereed. It claims the dichotomy for subsets of ℤ, does not mention the tilde problem or B\_0, and I see no way to deduce (T) ⟹ Sidon from it.
- Y. Katznelson, O. C. McGehee, Indiana Univ. Math. J. 21 (1971): introduction (search index). It treats compact sets in ℝ.
- L. Pigno, S. Saeki, Math. Z. 141 (1975), 83–91: pp. 83, 90, 91 (open scan of the Göttingen digital library).

**Seen only as abstract, review, excerpt or by word search:**
- L. Pigno, S. Saeki, *Measures whose transforms vanish at infinity*, Bull. AMS 79 (1973), 800–801 (excerpt); G. Benke, Proc. AMS 34 (1972), 128–132 (excerpt with the corollary named in F1).
- Y. Katznelson, T. W. Körner, *An algebra dense in its tilde algebra*, Israel J. Math. 17 (1974), 248–260, and R. Kaufman, *A note on tilde algebras*, Israel J. Math. 67 (1989), 117–122 (compact sets in the circle, not discrete groups); S. Saeki, J. Math. Soc. Japan 25 (1973), 506–522 (tensor algebras).
- J. Bourgain, *A density condition for analyticity of the restriction algebra*, Lecture Notes in Math. 1267 (1987), 151–156 (review).
- S. V. Kislyakov, *Banach spaces and classical harmonic analysis*, ESI preprint 711 (1999).
- J.-P. Kahane, arXiv:0709.4386; J.-P. Kahane, Y. Katznelson, arXiv:0705.4261; B. Green, *100 open problems* (Problem 96, on the dichotomy, read).
- A. T.-M. Lau, A. Ülger, *Small-2 sets are Riesz sets*, arXiv:2606.30570v2 (August 2026): abstract and word search. Sidon sets do not occur in it.
- C. C. Graham, K. E. Hare, *Interpolation and Sidon Sets for Compact Groups* (2013): review only. D. Li, H. Queffélec, *Introduction to Banach Spaces*: public front matter and introduction only.
- M. Lupini, *Bohr separation and interpolation for Fourier Sidon sets*, 24 December 2026 (Zenodo 10.5281/zenodo.25598614): on closures and partitions of Sidon sets of integers. The tilde problem and B\_0 do not occur in it.

I saw no solution of the tilde problem in any of these.

**Not available to me:** the C. R. note of the Malliavins (1967; the scan at the Bibliothèque nationale could not be opened, and zbMATH has no review text); Bourgain, Bull. Soc. Math. Belg. (1984); Graham–McGehee, Chapter 12 (Ramsey cites p. 364 and questions (1) and (1′) on p. 369 for sets with A = Ã); the list of open problems in Graham–Hare (2013); MathSciNet.

**Searches:** arXiv, OpenAlex, zbMATH Open, general web search. Some machine-written summaries in search results claim that A(Λ) = Ã(Λ) ⟹ Sidon is proved in Bourgain's preprint, or for all sets by Blei. The texts contradict this: the preprint calls the question a problem and proves only partial results, and Blei's abstract restricts the statement to the class described in the note.

## 7. Limits of this audit

- The literature search used open sources only. Before the word "new" is used, someone with access should look at the open-problem list of Graham–Hare (2013) and at the papers citing Blei (1974) and Bourgain (1984).
- I did not check the proofs of the first note [N], only the statements quoted from it. The present note is self-contained up to standard theorems (Sion, Hoeffding, Brunn–Minkowski, Hahn–Banach).
- The computation for random sets and the remark on bounded exponent in Section 5 are sketches.
- Some web pages could not be opened (zbmath.org, Zenodo search, ams.org, gallica.bnf.fr); I used other open sources.
