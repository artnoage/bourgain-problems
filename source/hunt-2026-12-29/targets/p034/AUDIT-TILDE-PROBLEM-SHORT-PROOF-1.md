*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026, that had no part in finding the proof. No human has checked it. The object is the first version of `NOTE-TILDE-PROBLEM-SHORT-PROOF.md` (sha256 55e2433a655fddea69dd99037f101f5dbef30eeb89bd62c0e7c6300a66bc0e74), not the published one; the quotations and the numbers of the remarks refer to it. The verdict is VALID WITH MINOR FIXES: no gap, and no proof has to be changed; the list of the parts that this proof and the first one have in common was incomplete (M1). All corrections, the optional ones too, were carried out, some of them in other words; Remark 5 of the published text goes back to M2. The published version has other changes that this report does not cover; for them see `AUDIT-TILDE-PROBLEM-SHORT-PROOF-3.md`. The scripts of the numerical tests are not published. sha256 of the original report: cf8fe957272b0845bac51c187e1059bf9b722038370189b9c9bed69e746d8c15.*

# Report 1 on the first version of `NOTE-TILDE-PROBLEM-SHORT-PROOF.md`

Text checked: the first version, sha256 `55e2433a655f...`, 34595 bytes. 31 December 2026, 08:20 to 08:29 UTC. Every OLD text below occurs exactly once in this version.

## Verdict: VALID WITH MINOR FIXES

I went through every step of Sections 2 to 6 and of Remarks 2 and 3 and found no gap and no circle. **No proof has to be changed.** The one correction that matters (M1) concerns Remark 1: its list of the parts that both proofs share is incomplete, so the text claims more independence from the first proof than there is. All the rest is optional or wording.

## A. Corrections, mathematical content

**M1. Section 7, Remark 1.** The list of common parts is incomplete.

OLD: `The following parts are common to both proofs: Lemma 1; the duality and the comparison of volumes (Steps 1 and 4 in the proof of Lemma 2); the idea of the recursion in Proposition 4; and, if one uses Section 6 instead of Theorem P, the chain of points and Rider's theorem.`

NEW: `The following parts are common to both proofs: Lemma 1; the duality, the finite set $\mathcal G$ with its count (3.4) and the random choice of its element $g'$, and the comparison of volumes (Step 1, the first part of Step 3, and Step 4 in the proof of Lemma 2); the recursion in Proposition 4; and, if one uses Section 6 instead of Theorem P, the choice of the levels, the small neighbourhoods, the chain of points and Rider's theorem.`

REASON: [T], Section 5, Step 2 has the same β, the same sets 𝒵 and 𝒢, the same estimate ((5.2) there is (3.4) here) and the same random element Z. [T], Section 7, Step 2 is the same recursion, not only the same idea. [T], Section 8 has the same levels and neighbourhoods. The next sentences ("An error there would affect both proofs. The rest is different.") are false for these parts as the list stands.

**M2 (optional addition). Section 5, Theorem P.** The quotation could not be compared with the source (see D). This does no harm, because the statement *as quoted* follows from Section 6. I suggest adding after the proof in Section 6:

NEW: `*Remark.* Theorem P in the form of Section 5 follows in the same way. Let $\alpha,\varrho$ be as there. Choose $\tau\in(0,\frac12]$ such that every finite set *A* has at most $2^{\alpha|A|/4}$ subsets with at most $\tau|A|$ elements, and $\eta\in(0,\frac12]$ with $\eta^2\le2\tau(1-\varrho)$. If $\rho_A(x,0)\le\eta$, then $\mathrm{Re}\,\gamma(x)\le\varrho$ for at most $\tau|A|$ elements of *A*. So $|\{x:\rho_A(x,0)\le\eta\}|\le2^{\alpha|A|/4}\cdot2^{-\alpha|A|/2}=2^{-\alpha|A|/4}$, and this can replace Corollary 5 (b), with the radius $\eta$ in place of $\frac12$ in Lemma 6.`

REASON: then the Theorem does not depend on the wording of an announcement that was read only in the index of a search engine.

## B. Corrections, wording

**W1. Summary.**

OLD: `and show that $|\hat V|\ge\frac12$ holds for at most $D\,t$ elements of Λ, up to finitely many fixed exceptions.`

NEW: `and show that for $t\ge1$ the inequality $|\hat V|\ge\frac12$ holds for at most $D\,t$ elements of Λ, up to finitely many fixed exceptions.`

REASON: Proposition 4 is stated for t ≥ 1.

**W2. Section 1, Plan.**

OLD: `for all probability measures ν whose Fourier coefficients are small on finitely many translates of $-\Lambda\cup\{0\}$.`

NEW: `for all probability measures ν whose Fourier coefficients are small on finitely many translates of $-\Lambda\cup\{0\}$, except at the trivial character.`

REASON: ν̂(0) = 1, and 0 can belong to these translates.

**W3. Section 7, Remark 1, last sentence.**

OLD: `So Sections 3, 4 and 8 of [T] are not needed for the Theorem.`

NEW: `From [T] the proof of the Theorem uses only the kernels of Section 1 and, if Section 6 replaces Theorem P, Theorem R of Section 9.`

REASON: the old sentence is true but suggests that Sections 5 to 7 of [T] are needed. The new one says exactly what a reader has to look up.

**W4. Section 7, Remark 3, last sentence.**

OLD: `This is Remark 4 in Section 7 of [T], with a smaller constant $c_1$.`

NEW: `This is Remark 4 in Section 7 of [T], with the smaller constant $c_1$ in place of $c_*=e^{-2}/(3\sqrt2)$; so the hypothesis is stronger here and the statement is formally weaker.`

REASON: "smaller constant" can be read as an improvement.

**W5. Section 6, proof of Lemma 6 (optional).**

OLD: `Let $x_1,\dots,x_K$ be a maximal system of points of *W* with $\rho_B(x_i,x_j)>\frac12$ for $i\ne j$.`

NEW: `Let $x_1,\dots,x_K$ be a maximal system of points of *W* with $\rho_B(x_i,x_j)>\frac12$ for $i\ne j$; it is finite, because *G* is compact and $\rho_B$ is continuous.`

**W6. Head of the text.** There is no line on status or authorship. The other notes of the collection say that the text was written by an AI agent and that no human has checked it. Add such a line.

## C. What was checked

1. **Lemma 1.** Correct. The negation has the right quantifiers. δ\_{J+1} \< 1 because ‖Ĝ\_J‖₁ ≥ 7/8 and c \< 1. Every χ−ψ with ψ ≠ χ lies in (R+Ψ\_{J+1})∖{0}. (2.1) is used only on R: at 0 for the integrals and at −F\_j ⊂ R for the p\_j. m\_J contains ‖p̂\_j‖₁ for all j ≤ J, so the errors sum to at most c/8. The reflected measure has the transform μ̂(−γ) on Λ, and −Λ ⊂ R; so only (T) is used. If 0 ∈ Λ, nothing changes.
2. **Lemma 2.** Correct.
   * *Step 1:* the conditions define weak\* closed sets, so finitely many characters suffice. S\_0 = ∅ is allowed. Sion applies (Δ compact and convex; L affine and continuous in ν, convex and continuous in a). The maximum over G is ≥ 0, because 0 ∉ A and 0 ∉ S.
   * *Step 3:* the Hoeffding exponent is kc\_1²/(2β²) = kδ²/16. The exceptional set costs 2βe^{t−kδ²/16} ≤ 2βδ/6 = (2√2/3)c\_1 \< c\_1. So 5c\_1 = (2+1+1+1)c\_1 is right and the condition on k is enough. That E and g' depend on p does not matter: (3.5) holds on all of G, and 𝒢 does not depend on p.
   * *Step 4:* TB is covered by |𝒢|⁴ sets. The factor is ∏|V̂(γ)|² ≥ 4^{−n} in real dimension 2n. K\_0 ⊂ ½e^{−2}B gives 4^{−n}e^{−4n}, hence n ≤ log|𝒢|. In (3.7) the functions g\_j∗V have their spectrum in −S' ∌ 0 and coefficient sum ≤ β, so the averaging over translates is correct.
   * *Consistency:* for S' = ∅ the proof gives n = 0. This is right, since then ν = V dx is admissible in (3.1).
3. **Lemma 3.** Correct. Var f(x) = |𝒜| for every x and for characters of every order. For t = 0 we have V = 1, 𝒜 = {0} and one ball. 0 ∈ 𝒜 only adds a zero term. A maximal system exists because N is bounded.
4. **Proposition 4.** Correct. F(t) is a maximum of bounded integers, so it is attained. The count of S' is right: λ ∈ Λ'∪Φ∪{0} covers R+Ψ. The constants fit: (ηρ)^{−2} = 256δ^{−2}, 2π/26 \< ¼, 26 \< e^{4t}. The passage from the level δ/2 to the level ½ is a covering argument plus Chebyshev's inequality for the nonnegative numbers 1−Re∫λV'. The recursion is not circular: F is finite by (1.1), (4.2) is proved before Step 2, and C\_2, C\_3 = a depend only on δ. D is chosen from C\_2, a, |Φ|, |Ψ| only; C\_4 does not enter.
5. **Corollary 5 and Section 5.** Correct. The condition of Theorem P holds for all finite A, with ϱ = ½ and 2^{−α} = (2/3)^{1/D}: for |A| > D since e^{−1} \< 2/3, for 1 ≤ |A| ≤ D by ∫Re γ = 0, and trivially for A = ∅.
6. **Section 6.** Correct. Lemma 6: log K ≥ 3N/(8D), the distances are ≥ b√N/4, H is convex and even in each variable and therefore monotone, and H is homogeneous. The levels satisfy n\_j ≥ 2D, so Lemma 6 applies to each Q\_j. log a\_ij ≤ log(8/ε)+(j−i) and 2π/7 \< 1. In the chain x\_{j−1} is independent of ω^{(j)}. The losses are 2ε = θ/5, and C\_5 = 8D+5(1+r)/(4θ) is right. Theorem R is applied with ϱ = 1/C\_5 ≤ 1 and 0 ∉ A. I also checked its proof in [T], Section 9 completely; it is correct, with the constant 4ϱ^{−4}.
7. **Remarks 2 and 3.** Correct; Remark 2 does not claim too much. (7.1): the mean over A' is ≤ 2·⅛ = ¼, at least half of A' remains, and k log(…) ≤ C(1+t)². The comparison with Theorem 2 of [T] is right (Corollary 6 there with η = ½, and q(A) ≥ 1). The last sentence is right: with the exponent 1, Corollary 5 (b) holds with D = 3C/2, and Section 6 uses nothing else. Remark 3: with Φ = ∅ and Ψ = {0} the set S is −E, and D depends only on δ.
8. **Does it prove too much?** No.
   * *(S):* S' is then the set of all χ ≠ 0 with |V̂(χ)| > δ/2. It can have about e^t elements (V = 1\_H/|H| for a subgroup H of finite index), and only t² comes out. The proof stops exactly at Step 2 of Proposition 4.
   * *Arithmetic progressions E = {1,…,N}:* the hypothesis of Remark 3 fails for N ≥ N(δ), as it must. A singular probability measure with all nontrivial coefficients ≤ δ has distance 1 from the annihilator of the analytic polynomials without constant term (F. and M. Riesz).
   * *E = Γ∖{0}, Γ = (ℤ/2)^m:* the normalised indicator function of a random half of G violates the hypothesis for large m.
   * *Random E with Km elements in (ℤ/2)^m:* Gibbs densities with coefficients of order K^{−1/2} violate it for K ≥ C(δ) (heuristic check only).
   * *Independent characters:* the Riesz product shows that the order t in Proposition 4 cannot be improved.

*Numerical tests* (my own scripts, small cyclic groups; not a proof): the upper bound in Lemma 3 (60 random densities), the ¾-count in Step 2 of Proposition 4 (300 cases), (3.7) in real dimensions 2 and 4 (190 cases, including g\_j∗V with frequencies in A), the monotonicity of H, and the arc constants. No contradiction.

## D. Not checked

* The text of Pisier's announcement [P]. The AMS server refused the download (403), and Project Euclid returned only a stub page. So I cannot confirm the label "(v) ⇒ (i)" or the wording; that the statement as quoted is true follows from M2.
* From [T] I read only the places quoted in the note. I did not check the proof of its Proposition 5 and Corollary 6; they are used only for a comparison in Remark 2.
* Sion, Hoeffding, Brunn–Minkowski and Sudakov were taken as known.
* History, priority and novelty of the result and of the method.
* I did not read any other report.
