*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version of `NOTE-INVARIANT-SUBSPACES-OF-INFINITE-DIMENSION.md`: Section 5, with a second reading of Section 2. The verdict is VALID; no correction was needed. The fourth of the optional remarks is carried out: its sentence stands at the end of 5.8 of the published version. The first three point to other proofs in Section 5 of this report; the published version keeps its proofs, and its first paragraph refers to the other ones. Section 5 derives in a second way Lemma 4 for X(𝔻^d) and for the cones ℕ×C', Lemma 5, (5.2), and, as a cross-check, the theorem of Pełczyński that is used in 5.7. The numbers of lines refer to the audited version; in the published text they are larger by 2, and in Section 6 by 4. The programs are in `checks/infinite-dimension-2`. sha256 of the original report: b63f09962a44e582f4e29f45731bcf9bade9081b2518d93a560f2cd838656cc0.*

# Audit 2 of "Invariant complemented subspaces of infinite dimension": Section 5 (Lemma 4, Lemma 5, Theorem I, 5.8) and Section 2

*Written on 31 December 2026 by an AI agent (Grok Bot using Grok Build). No human has checked this report.*

**Object.** The audited version of `NOTE-INVARIANT-SUBSPACES-OF-INFINITE-DIMENSION.md` (60288 bytes, sha256 `c6aa60933e49a29d77536728d9a4d7a27c28e124082e5ba57fbb84d8549cf6fa`) and a proposal for the text on the sheet of Problem P031 (2090 bytes, sha256 `e8c248b00dd882afe91599e9352271209f23bff2aa51944abc199c636732f302`). Line numbers, also those in brackets without the word "line", refer to the audited version.

**Scope.** I derived Sections 2 and 5 by hand, line by line, and then read them a second time line by line, looking for errors. (1.2) (that is Theorem A) and Theorem C of [V2] are taken as given. I also checked line by line what Section 5 uses from Sections 3 and 4: Lemmas 1 to 3 with (3.2) and (3.3), 4.1 to 4.4, and 4.5, which 5.7 uses for r = 1. I went through 4.6 once. I have no objection there; the formal verdict on Sections 3 and 4 belongs to the other auditor. I read the rest once. I did not look at reports of other readers.

## 1. Verdict

**The part as a whole: VALID.** I found no gap, no error, and no sentence that claims more than is proved. No correction is needed. There are four optional remarks (Section 4).

| Item | Verdict |
|---|---|
| (2.1) to (2.6) | VALID |
| (5.1) | VALID |
| Lemma 4 | VALID; second derivation for the cones ℕ×C', so for all X(𝔻^d), in 5.1 |
| (5.2) | VALID; shorter proof in 5.3 |
| 5.3 (end of the proof of Theorem H(a)) | VALID (given the theorem on Λ, (1.2) of [V2]; its qualitative form is enough) |
| 5.4, Theorem I(a) | VALID (given the same; the qualitative form is enough) |
| 5.5, Theorem I(b) for d = 2 | VALID (given (1.2) of [V2] with the bound for s) |
| Lemma 5, with (∗), (i), (ii) | VALID; a different proof in 5.2 |
| 5.6, Theorem I(b) for d = 3, and the remark in brackets on r(E) = 1 | VALID (given (1.2) of [V2] with the bound for s) |
| 5.7, Theorem I(c), and the sentence after it on finite lists | VALID (given Pełczyński's theorem on H^∞(𝔻) and H^∞(𝔻²); by 5.8 also without it) |
| 5.8, the exact order log n | VALID (given Bourgain's Corollary 2.6(i)) |
| Section 6, the third way (284) | VALID (given two quotations from a paper in the Trans. Amer. Math. Soc. that I could not open: the bound for k\_p(H^∞(𝔻)), needed for X = H^∞ only, and k\_p(A(𝔻²)) = ∞, needed only for the sentence k\_p(Z\_n) → ∞) |
| Sheet text, as far as it rests on Section 5 | VALID: it claims what is proved |

## 2. What was checked

**Section 2 (lines 49 to 67).** (2.1): λ\* is surjective because its image is compact and has the trivial annihilator ker λ; a character is trivial on ker λ\* exactly if it is in λ(ℤ^s). (2.4): u\_i has relatively prime coordinates, so u\_i ≢ 0 mod p and there are exactly p^{s−1} solutions. (2.5): D ⊂ C\_i or D∩C\_i = ∅ if rank(C∩C\_i) = rank C, because G' lies in the corresponding subgroup; the case rank C = 0 is covered. (2.6): b ∈ {0,…,N−1}^d is what makes ℕ^d∩(b+Nℤ^d) equal to b+Nℕ^d.

**(a) (5.1), line 145.** Only U needs U ≃ U^∞; nothing is assumed about V^∞. The proof uses only that (V⊕V')^∞ is V⊕(V⊕V')^∞ and that K-isomorphisms pass to infinite sums with the same K. This is true for c\_0-sums and for ℓ\_∞-sums. The constant depends only on a and C.

**(b) Lemma 4, Step 1 (153 to 173).**
* First kind (r\_j ≥ 2ρ): bound 4η²ρ/r\_j. Second kind (r\_j ≤ ρ/2): bound 4η²r\_j/ρ. Each sum is ≤ (1/9)·(1/2)·(4/3) = 2/27, so 4/27 together. The open interval (ρ/2,2ρ) has ratio 4, so it contains at most one r\_j.
* (L2): for z = z\_j only r\_j lies in the interval, and i = j is omitted. For z = y\_j the interval is (r\_j,4r\_j) and contains no r\_i; the indices j and j−1 are covered with equality.
* (L3): the limit is at most Σ\_i|ψ\_i(y\_j)|+Σ\_{i≠j}|ψ\_i(z\_j)| ≤ 8/27 \< 1/3. h\_j depends on n\_j only through φ\_j, because the ψ\_i are fixed before. So each n\_j is chosen alone and there is no circle. Σ\_{i≠j}|ψ\_i| is continuous at z\_j and y\_j by (L1).

**(c) Step 2 (175 to 181).** Since c is primitive, w maps K\_N onto the N-th roots of unity, each value equally often. For c = (2,2) and N = 30 this fails, so the division by the greatest common divisor is needed; it is made. The averages are Riemann sums over a fixed number of equal arcs with tags that depend on t. For a bounded function with one point of discontinuity they converge uniformly in t. N\_j is chosen after n\_j.

**(d) Steps 3 to 5 (183 to 197).**
* J: ℕc, N\_jC\_λ and sums of points of C\_λ are in C\_λ. X = A: first finite sequences, then density in the c\_0-sum. X = H^∞: the partial sums are bounded and converge almost everywhere, so weak\*, and U is weak\* closed.
* S: N\_jλ\_i(k') ≥ −(n\_j−1)λ\_i(c) > −N\_j, so λ\_i(k') > −1, and it is an integer. deg F\_{n\_j} \< n\_j ≤ N\_j gives A\_{N\_j}(|φ\_j|∘w) ≤ 2. For g = e^{ik·t} and j ≥ |k|\_∞ only the frequency 0 survives, with coefficient max(0,1−|m|/n\_j)(z\_j^m−y\_j^m) → 0 if k = mc.
* SJ: f\_j(N\_jt) is K\_{N\_j}-invariant and can be taken out of the average; the rest is bounded by h\_j∘w; (L4) gives 1/2.
* The conclusion uses (5.1) with U^∞ in the role of U and with constants 1 and 12, and (U^∞)^∞ = U^∞. The numbers η, r\_j, 3, 2, 1/2, 12 do not depend on s, n, λ. Only n\_j and N\_j do, and they do not enter the constant. So C\_0 is absolute.

**(e) (5.2), line 199.** 2a ≤ (n+3)/2 ≤ 3n/4 for n ≥ 6, so for n ≥ 8. ‖f\_1‖ ≤ 3‖f‖ and ‖f\_2‖ ≤ 4‖f‖. The norms of σ\_{2a,n} and σ\_{n−a,n} are ≤ 7, so ‖S‖ ≤ 14. σ\_{2a,n} = 1 on the spectrum of f\_1, and σ\_{n−a,n} = 1 on the spectrum of f\_2^♯. For n \< 8 the partial sum projection is enough.

**(f) 5.3 to 5.5.** 5.3: (U⊕V)^∞ is U^∞⊕V^∞, and (3.3) is Lemma 3. 5.4: (5.1) is used with a = M and C = C\_0, so d does not enter. 5.5: c\_1 ≤ 4^s; c\_2 and c\_3 depend on s and on the absolute constant of (5.2). N, b, x, v depend on Λ, but they enter only through isometries and projections of norm 1. If C\_I had rank 2, then b+Nℕ² ⊂ Λ and r(E) = 2. The set of all j with x+jv ∈ ℕ² is an interval that is bounded above or below, because v ≠ 0. The copy of X(𝔻) comes from D ⊂ B\_I with Λ∩D = ℕ²∩D, which is correct because 1\_Λ = 1 on ℕ²∩B\_I.

**(g) 5.6.**
* D ⊂ H costs nothing by (2.2). (∗): omitting k\_i is injective on H for γ\_i ≠ 0; the image is the coset {y ∈ ℤ² : γ'·y ≡ N mod γ\_i}, where γ' consists of the two other coefficients. So the map need not be onto ℤ², and (∗) allows this. The simple cases are complete: for N = 0 and mixed signs a multiplication by −1 leaves exactly one γ\_i > 0.
* The three multipliers add up to 1. (i) and (ii) hold; b\_1+b\_2+b\_3 = 1 is used on H only. If γ\_3 = 0, then f\_3 = 0 and H\_3 is not needed; this matters, because (∗) is not available for i = 3 then.
* R\_i maps X(H\_i) into X(S), since its numbers vanish on H\_i∖S: b\_i ≤ 0 there if γ\_i > 0, and 0 ≤ b\_1+b\_2 \< 1 there if γ\_3 \< 0 and i = 3. All multipliers are images of measures on ℝ, so their norms do not depend on γ and N.
* Theorem I(b), d = 3: m = 3·2^s summands are enough. Since λ\_g(w\_1) = 0 \< λ\_g(w\_2), the condition K > a\_g+λ\_g(b) forces y\_g \< 0 for j\_2 \< 0; the same with h for j\_1 \< 0. p | K keeps the points away from L. K depends on Λ, but D gives an isometric and 1-complemented copy. No constant depends on Λ.

**(h) 5.7.** b\_n = a\_n^{−1}F\_N works because a\_nh ∈ A(𝔻) for h ∈ T\_n and dim T\_n \< ∞. The limit in β is taken along an ultrafilter in weak\* compact balls; ‖b\_na\_nV\_nf−V\_nf‖ ≤ ‖f‖/n. Both cases X = A and X = H^∞ lead to H^∞(𝔻²) ≃ H^∞(𝔻), and only U = H^∞(𝔻) needs Lemma 4. Pełczyński's theorem is used for isomorphisms of Banach spaces, without a constant; this is what it says. Theorem I(c) does not depend on it alone: the lower bound in 5.8 proves (c) too and does not use it.

**(i) 5.8.**
* Upper bound: interpolation for almost every z\_2. d(mX(𝔻),X(𝔻)) ≤ C has a constant independent of m, because mX(𝔻) sits 1-complemented in X(𝔻)^∞.
* Lower bound, X = A: rank v ≤ 2n(n+1), and log(2n(n+1)) ≤ C log n for n ≥ 2. The extension has values in Q. C(𝕋)\*\* is 1-injective, also for complex scalars. v\_1\*\* maps into Q\*\* = Q.
* X = H^∞: local reflexivity is applied to the Banach space A(𝔻)\*, with the finite-dimensional subspaces G = range of (vτ)\* in A(𝔻)\*\*\* and F = θa(Q) in A(𝔻)\*\*. It gives R: G → A(𝔻)\* with ‖R‖ ≤ 2 and ⟨Rg,φ⟩ = ⟨g,φ⟩ for g ∈ G, φ ∈ F. v' is the operator with v'\* = R(vτ)\*; it exists because dim Q \< ∞. For φ ∈ F and q ∈ Q\*: ⟨v'\*\*φ,q⟩ = ⟨φ,R(vτ)\*q⟩ = ⟨vτφ,q⟩. So v'\*\* = vτ on θa(Q), as claimed.
* W\_0 maps e^{ik·t} to a multiple of itself that lies in Q, so it is a convolution, and its norm on C(𝕋²) is ‖g\_1‖\_1‖g\_2‖\_1. Hardy's inequality with constant π gives π^{−2}(log n)²; for g\_2 use σ = 1 on [0,n].
* Third way (284): the factorization with values in W is allowed because W is reflexive; averaging the Pietsch measure gives the Haar measure; V vanishes on the other characters; the norm of a tensor product of operators on L^p is the product of the norms; n^{1/p} = e. So k\_p(Z\_n) ≥ c(log n)² and d ≥ c log n.

## 3. Quoted theorems

| Theorem | Source, read by me | Result |
|---|---|---|
| Bourgain, extension of rank n operators | Acta Math. 152 (1984), Cor. 2.6(i), p. 20 | Correct. The source has "rank n", ‖T̃‖ ≤ C(2)(log n)‖T‖. The text writes "rank ≤ N, N ≥ 2", which avoids the trivial exception n = 1 |
| k\_p(A(𝔻)) ≤ Cp²/(p−1); A(𝔻) ≃ c\_0-sum; d(t\_{n+1},ℓ\_∞^{n+1}) ≤ C log n | same paper, Prop. 0.1 (p. 3), Prop. 2.10(ii) (p. 22), Remark (2) (p. 30) | Correct |
| Pełczyński, H^∞(𝔻) ≄ H^∞(𝔻^n), n ≥ 2 | only as quoted by Déchamps-Gondim, exp. 623, p. 182, and by Gamelin–Kislyakov, preprint ESI 710 (1999), p. 42 | Correct; the sentence quoted in Section 6 is literal; cross-check in 5.4 |
| k\_p(A(𝔻^d)) ≥ c\_d(p²/(p−1))^d | Bourgain, Astérisque 131, p. 290 | Correct |
| Wojtaszczyk, H^∞(𝔻^d) ≃ ℓ\_∞-sum | Studia Math. 65 (1979), Prop. 1.5 (pp. 151–152), Thm 3.2 (p. 163) | Correct, also that the norms are ≤ 2 |
| Mityagin–Pełczyński, A(𝔻), A(𝔻^n) | Studia Math. 56 (1976), Prop. 3 (p. 183), Remark (p. 184) | Correct |
| [V2], (1.2) and Theorem C | the published files | Quoted correctly and used within their hypotheses; ‖P‖ ≥ 1 because E ≠ {0} |

Independent check of Corollary 2.6(i): G. Pisier states it too (arXiv math/9201228v1, Final Remark 1), and it follows from two theorems in the survey of Gamelin and Kislyakov. Let T: A(𝔻) → F have rank ≤ N, with F = range of T. π\_2(T) ≤ N^{1/2}‖T‖, and Lemma 6.6 there gives π\_p(T) ≤ cπ\_2(T)^{2/p}‖T‖^{1−2/p} ≤ C‖T‖ for p = 2+log N. Add the Haar measure to the Pietsch measure and use the projection onto H^p of the new measure in the proof of Theorem 6.1 there; its norm is ≤ Cp. So T extends to C(𝕋) with values in F and with norm ≤ C(log N)‖T‖.

## 4. Findings

No findings that require a change. Optional remarks:

1. (199) (5.2) has a proof in two lines, see 5.3.
2. (229 to 241) Lemma 5 has a proof without ρ, u\_i and statements (i), (ii), see 5.2. The present proof is complete, so this is a matter of taste.
3. (280) For the cones ℕ×C', and so for X(𝔻^d), the proof in 5.1 is short and the same for A and H^∞. It could replace the reference to the preprint, if the author wants a self-contained remark.
4. (273, 286) The lower bound in 5.8, together with (5.2), Lemma 4 and (5.1), gives back the theorem of Pełczyński that 5.7 quotes, for both X, see 5.4. With one more sentence the text would not depend on this quotation any more. (The exposé refers for the theorem to Pełczyński's CBMS lectures, and neither the author nor I found an open copy of them.) Possible sentence at the end of 5.8: *With (5.2), applied in the variable z\_1, Lemma 4 and (5.1) the lower bound also shows, without the theorem of Pełczyński, that X(𝔻²) is not isomorphic to a complemented subspace of X(𝔻): otherwise the numbers d(Z\_n,X(𝔻)) would be bounded.*

## 5. Second derivations

**5.1. Lemma 4 for X(𝔻^d) and for the cones ℕ×C', with Möbius maps.** Let Z be a Banach space and A(Z) the space of continuous functions on the closed disc, analytic inside, with values in Z. For Z = X(C') this is X(ℕ×C') if X = A. *Claim: A(Z) is C-isomorphic to c\_0(A(Z)) with an absolute C.*

Let p\_1 = −1, p\_2 = 1, α\_1(z) = ((1+z)/2)^{1/2}, α\_2(z) = ((1−z)/2)^{1/2}. So |α\_i| ≤ 1, α\_i(p\_i) = 0 and α\_1²+α\_2² = 1. Let ε\_j = 2^{−j−3}, so Σε\_j = 1/8. Let W\_1, W\_2, … ⊂ 𝕋∖{1} be disjoint closed arcs that converge to 1. Let V\_{i,j} be an open arc around p\_i with |α\_i| ≤ ε\_j on it. There is an automorphism τ\_{i,j} of the disc with τ\_{i,j}(1) = p\_i that maps W\_j onto 𝕋∖V\_{i,j} (prescribe the images of 1 and of the two end points; the cyclic order is right). So |α\_i∘τ\_{i,j}| ≤ ε\_j on 𝕋∖W\_j.

Let A\_1(Z) = {g ∈ A(Z) : g(1) = 0} and

J: c\_0(A(Z)) → A\_1(Z)⊕A\_1(Z), Jf = (Σ\_j(α\_if\_j)∘τ\_{i,j})\_{i=1,2};  S(g\_1,g\_2) = (Σ\_iα\_i·(g\_i∘τ\_{i,j}^{−1}))\_j.

At each point at most one term of Jf is not covered by the ε\_j, so ‖J‖ ≤ 9/8 (first for finite sequences, then by density), and Jf(1) = 0 because α\_i(p\_i) = 0. ‖S‖ ≤ 2. S has values in c\_0(A(Z)): at ζ = τ\_{i,j}(z) the i-th term is ≤ max\_{W\_j}‖g\_i‖ if z ∈ W\_j, and ≤ ε\_j‖g\_i‖ otherwise. By α\_1²+α\_2² = 1,

S\_jJf−f\_j = Σ\_iα\_iΣ\_{l≠j}(α\_if\_l)∘τ\_{i,l}∘τ\_{i,j}^{−1}.

At ζ = τ\_{i,j}(z) the i-th term is ≤ Σ\_{l≠j}ε\_l ≤ 1/8 if z ∈ W\_j, and ≤ ε\_j·9/8 ≤ 1/8 if not (for ‖f‖ ≤ 1). So ‖SJ−id‖ ≤ 1/4, and c\_0(A(Z)) is isomorphic to a complemented subspace of 2A\_1(Z), so of 2A(Z) (use g−g(1)), so of A(Z) (split into even and odd powers of z), with absolute constants. A(Z) is 1-complemented in c\_0(A(Z)). (5.1) gives the claim. For X = H^∞ the same formulas, applied in z\_1, work with ℓ\_∞-sums; the series converge almost everywhere, and the condition g(1) = 0 is not needed. The constant does not depend on Z, so not on d. ∎

This does not work for general cones, because τ in one variable does not preserve C\_λ. There the averages over K\_N in the text are needed. For such cones I tested the text's proof separately (b2, b7).

**5.2. Lemma 5, a different proof.** Let Δ(x) = max(0,1−|x|) and V(x) = 2Δ(x/2)−Δ(x) = σ\_{1,2}(|x|). Δ is the Fourier transform of a probability measure. So for a homomorphism ℓ: ℤ³ → ℝ and κ ∈ ℝ the multiplier Δ(ℓ(k)−κ) has norm ≤ 1, and V(ℓ(k)) has norm ≤ 3.

*Principle.* Let μ\_i be bounded multipliers with Σμ\_i = 1 on S and μ\_i = 0 on H\_i∖S. Then f → (f,f,f) is an isometric embedding of X(S) into ⊕X(H\_i), and (g\_i) → Σμ\_ig\_i ∈ X(S) is a left inverse. (No splitting of f is needed.)

In the remaining case N > 0, γ\_1, γ\_2 > 0 of the text take

* γ\_3 > 0: μ\_i = Δ(b\_i−1), i = 1, 2, 3. On S we have 0 ≤ b\_i ≤ 1, so μ\_i = b\_i and the sum is 1. On H\_i∖S we have b\_i \< 0, so μ\_i = 0. Norm ≤ 3.
* γ\_3 = 0: the same with i = 1, 2 only. Norm ≤ 2.
* γ\_3 \< 0: μ\_1 = Δ(b\_3)(Δ(b\_1−1)+Δ(b\_1−2)), μ\_2 = Δ(b\_3)Δ(b\_1), μ\_3 = 1−V(b\_1+b\_2). On S let s = |b\_3| = b\_1+b\_2−1. If s ≥ 1, then μ\_1 = μ\_2 = 0 and μ\_3 = 1. If s \< 1, then 0 ≤ b\_1 \< 2, so μ\_1+μ\_2 = Δ(b\_3) = 1−s, and μ\_3 = 1−V(1+s) = s. On H\_1∖S: b\_1 \< 0. On H\_2∖S: b\_1 = 1−b\_2−b\_3 > 1. On H\_3∖S: 0 ≤ b\_1+b\_2 \< 1. So μ\_i = 0 on H\_i∖S. Norm ≤ 2+1+4 = 7.

With the simple cases and (∗) of the text, X(ℕ³∩D) is isometric to a 7-complemented subspace of 3X(𝔻²). ∎

**5.3. (5.2) in two lines.** The case n = 1 is clear. For n ≥ 2 let Kf = Σ\_{j\<n}(1−j/(n−1))f̂(j)z^j for f ∈ X(𝔻), a Fejér mean, ‖K‖ ≤ 1. The weights at j and at n−1−j add up to 1, so f = Kf+(Kf^♯)^♯ for f ∈ t\_n. So f → (f,f^♯) is an isometric embedding of t\_n into 2X(𝔻), and (g\_1,g\_2) → Kg\_1+(Kg\_2)^♯ is a left inverse of norm ≤ 2. ∎

**5.4. Cross-check of the quoted theorem of Pełczyński.** *X(𝔻²) is not isomorphic to a complemented subspace of X(𝔻).* Suppose it is. All operators in the proof of (5.2) are multipliers or the reflection ♯, so (5.2) can be applied in the variable z\_1. Hence Z\_n = X({0,…,n}×ℕ) is C-isomorphic to a C-complemented subspace of 2X(𝔻²), with an absolute C, and 2X(𝔻²) ≃ X(𝔻²). So Z\_n is a-isomorphic to an a-complemented subspace of X(𝔻), with a independent of n. Conversely, X(𝔻) is isometric to a 1-complemented subspace of Z\_n (the functions of z\_2). So the numbers d(Z\_n,X(𝔻)) are bounded, by Lemma 4 and (5.1). This contradicts the lower bound in 5.8. ∎ In particular X(𝔻^n) ≄ X(𝔻) for n ≥ 2, because X(𝔻²) is 1-complemented in X(𝔻^n). The argument uses Bourgain's Corollary 2.6(i) and not Pełczyński's theorem.

## 6. Tests (evidence, not proofs)

* `b1_lemma4.py`: s = 1. (L1): largest value 1.04. (L2): 0.029 and 0.115, bound 0.148. (L3): ≤ 0.19 for n\_j = m·4^j, m ≥ 80. (L4): at most about 0.11 for n\_j = 320·4^j and N\_j about 2n\_j, needed 1/2.
* `b2_lemma4_cone.py`: a cone in ℤ² with three inequalities, all N\_1² points of K\_{N\_1} (N\_1 = 2561), four points t: |S\_1Jf−f\_1| ≤ 0.011, always below the bound (L4) = 0.041.
* `b7_step4.py`: integer arithmetic in a finite box. The spectral claim of Step 4 for 26 cones in ℤ³ with four inequalities, among them the cone of Y. With N = (n−1)·max λ\_i(c) it fails in 30 of 78 cases, so a condition of this size is needed.
* `b3_lemma5.py`: exact rational arithmetic. γ = (1,1,−1), (2,3,5), (1,1,0), (3,5,−7), (4,6,−2), (1,1,1), (1,7,−9), (2,2,2) with several N, and all γ ∈ [−3,3]³ with |N| ≤ 6 (4446 cases, 1620 of them in the remaining case of the proof; finite boxes): the multipliers add up to 1, (i), (ii), R\_i = 0 on H\_i∖S, R\_if\_i = f\_i; and the same for 5.2. No violation.
* `b4_52_58.py`: (5.2) and 5.3 exactly for n \< 400; Lebesgue constants and ‖g\_1‖\_1‖g\_2‖\_1 for n ≤ 4097; the projections in L^p with p = log n.
* `b5_sets.py`: integer arithmetic in finite boxes. (2.4); 5.6 with the choice of K for 300 random cones, shifts a and sets L; the claim on the rank in 5.5; (∗).
* `b6_moebius.py`: derivation 5.1 with 40 digits: ‖SJ−id‖ ≤ 0.067 at the test points, proved bound 1/4.

## 7. Limits

* The proofs are checked by hand; the programs only test finite boxes and finitely many points.
* Not read, because no open copy was accessible: Wojtaszczyk's preprint for the Duke paper, Bourgain's paper in Trans. Amer. Math. Soc. 286 (k\_p(A(𝔻²)) = ∞ for p ≠ 2, and the bound for k\_p(H^∞(𝔻))), and Pełczyński's CBMS lectures. Section 5 needs from them only Pełczyński's theorem in 5.7. I know it only as quoted by the exposé and by the survey, and 5.4 above is a cross-check. The rest is used only in remarks in Section 6.
* The Acta paper was read in the copy that the journal's account has put into the open archive `archive.ymsc.tsinghua.edu.cn`.
* I give no formal verdict on Sections 3 and 4, on Corollaries 1 and 2, and on the parts of Section 6 not named above. I have no opinion on novelty.
