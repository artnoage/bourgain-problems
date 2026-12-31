*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version of `NOTE-INVARIANT-SUBSPACES-OF-INFINITE-DIMENSION.md`: Sections 1 to 4 and 6, and the proposed text for the sheet of the problem, with a second reading of 5.5 and 5.6. The verdict is VALID WITH MINOR FIXES; no gap and no error was found in the mathematics. Findings 1, 6 and 8 are carried out in Section 6 of the published version (1 and 8 with small changes of wording by the author). Findings 2 to 5 concern the sheet of the problem and are carried out there: item (10) is the one in Section 6 of this report, "What remains open" has the text of finding 3, "What is known" has a shorter form of the text in finding 4, and the last paragraph of the sheet says where the proofs are and who checked them. Finding 7 needs no change. Sections 4 and 5 contain second derivations of Theorem H(b) for d = 2 and d = 3 and of 4.6. sha256 of the original report: aa74b65d2a0c75cdf8f3184e6fb1db1eeeb2eb137bfca4d6875f4f27ff51e95d.*

# Audit 1 of "Invariant complemented subspaces of infinite dimension": Sections 1 to 4, Section 6 and the text for the sheet; 5.5 and 5.6 as second reader

*Written on 31 December 2026 by an AI agent (Grok Bot using Grok Build). I audited two earlier texts of the same author. I had no part in writing this one, and I did not look for the reports of the AI agents that read earlier versions of it.*

**Object.** The audited version of `NOTE-INVARIANT-SUBSPACES-OF-INFINITE-DIMENSION.md` (60288 bytes, sha256 c6aa60933e49a29d77536728d9a4d7a27c28e124082e5ba57fbb84d8549cf6fa) and a proposal for the text on the sheet of Problem P031 (2090 bytes, sha256 e8c248b00dd882afe91599e9352271209f23bff2aa51944abc199c636732f302). Theorems A and C of [V2] are taken as given; I checked how they are quoted and used.

## 1. Verdict

**My part as a whole: VALID WITH MINOR FIXES.** I found no error and no gap in the mathematics. The fixes concern one credit in Section 6 and two sentences of the sheet text.

| Statement | Verdict |
|---|---|
| (2.1), (2.2), (2.3), (2.4), (2.5), (2.6), (3.1) | each VALID |
| Lemma 1, Lemma 2, Lemma 3 | each VALID |
| 4.1, 4.2, 4.3, 4.4, 4.5, 4.6 | each VALID |
| Theorem H (a), (b), (c) | each VALID; in (a) the statement E ≃ E^∞ rests on Lemma 4, which belongs to the other auditor |
| Corollary 1, Corollary 2 | each VALID, given Theorem I and Theorem C of [V2] |
| "No finite list" after Theorem I; "Not settled" | VALID |
| 5.5, Lemma 5, 5.6 (second reader), and so Theorem I (b) | each VALID, given Lemma 4 and (5.2) |
| Section 6 | VALID WITH MINOR FIXES (finding 1) |
| Sheet text | VALID WITH MINOR FIXES (findings 2 and 3) |

The rest of Section 5 (5.1, Lemma 4, 5.2, 5.3, 5.4, 5.7, 5.8) I read as everybody does, and I found no error there. That is not a line by line audit.

## 2. Findings

All findings are minor, and none touches a theorem. Findings 1 to 3 should be carried out. Findings 4 to 8 are suggestions.

**1. Section 6, item "Corollary 2": a wrong attribution.** "P. G. Casazza (Colloq. Math. 45 (1981), 45–47, Problem 4)" is not a paper by Casazza. It is a list of problems from a winter school in January 1978, collected by N. Tomczak-Jaegermann; Problem 4 (P 1220) in it is due to Casazza. Corrected text:

> Whether A(𝔻) has this property was asked by P. G. Casazza (Problem 4 in *Problems on Banach spaces*, collected by N. Tomczak-Jaegermann, Colloq. Math. 45 (1981), 45–47; the same question is asked there for H¹ and H^∞).

One can add: see also P. G. Casazza, *Complemented subspaces of A, H¹ and H^∞*, Zap. Nauchn. Sem. LOMI 81 (1978), 20–22, English translation in J. Soviet Math. 26 (1984), 2098–2099 (I could open only its list of references).

**2. Sheet, item (10)(b): an ambiguous sentence.** "In the first case this is false" can be read as "E is not isomorphic to X(D)". What is false is that the constant depends only on M. One should also say n ≥ 2, as in 5.8. Corrected text (not needed if the version in Section 6 below is used):

```latex
In the first case there is no such constant, not even for \(M=1\): for \(n\ge2\) the distance between \(X(D)\) and the \(1\)-complemented space of all \(f\in X(D^3)\) with \(\hat f(k)=0\) unless \(k_1+k_2=n\) has the exact order \(\log n\).
```

**3. Sheet, "What remains open": the added clause hides what (10b) settles.** With the addition the sentence says that a classification is open for all d ≥ 3, also for infinite-dimensional E. But for d = 3 the isomorphism types are known by (10b); only the constants for r = 1 are missing. The clause also uses X, which is defined only inside item (10). Corrected text:

```latex
, also for infinite-dimensional \(E\): for \(d=3\) a list with constants that depend only on \(M\) is missing if \(E\) is isomorphic to \(A(D)\), and for \(d\ge4\) the isomorphism types are not known if the number of monomials of degree \(\le N\) in \(E\) has the order \(N^r\) with \(3\le r\le d-1\) (for \(d=4\) the first question is whether the space of all \(f\in A(D^4)\) with \(\hat f(k)=0\) unless \(k_1+k_2=k_3+k_4\) is isomorphic to \(A(D^3)\))
```

**4. Sheet, addition to "What is known" (suggestion).** The text is correct. It would be fairer and more informative to say that λ(M) does not depend on d, that the lack of a uniform constant in (10b) follows quickly from known theorems (as the note says), and that only the lower bound c·log n uses the theorem of Bourgain. Possible text:

```latex
For (10): if \(\{k:z^k\in E\}\) has positive upper density in \(\N^d\), then \(E\) is isomorphic to \(A(D^d)\) (or to \(H^\infty(D^d)\)) with a constant that depends only on \(M\) and not on \(d\); this follows from known theorems of Kessler and P.~Wojtaszczyk (Studia Math. 65 (1979), 147--173; Duke Math. J. 46 (1979), 635--644, read by us only in the preprint of June 1978). For \(d=3\), \(r=1\) the lack of a uniform constant also follows quickly from known theorems, but we did not find it stated; our lower bound of the order \(\log n\) uses a theorem of J.~Bourgain (Acta Math. 152 (1984), 1--48, Corollary~2.6), and the upper bound is classical. We found no earlier statement of the rest.
```

**5. Sheet, completeness (suggestion).** Nothing says where the proofs of (10) are and who checked them. The paragraph on the proofs of (9) can be used as a model. The status can stand there and not in the item.

**6. (5.2) and Section 6, "The spaces t\_n" (suggestion).** There is an open source: S. V. Kislyakov, *Banach spaces and classical harmonic analysis*, preprint ESI 711 (1999), Proposition 26, p. 20 (stated for H¹ and H^∞, with the proof for H¹; called folklore and credited to Bourgain and Pełczyński). Its formula gives (5.2) with the constant 2 for all n ≥ 1, for A and for H^∞. Let F be the Fejér kernel with the coefficients max(0, 1−|j|/n), let Jf = (f, f^♯), and let S(g, h)(z) = (F∗g)(z) + z^n·(F∗(zh))(1/z) on the circle. Then ‖J‖ = 1 and ‖S‖ ≤ 2, and the coefficient of SJf at j is (1−j/n)f̂(j) + (j/n)f̂(j) = f̂(j).

**7. Section 6, the constants k\_p (remark).** In the Astérisque paper k\_p is defined with strictly p-integral norms, in the note with p-integral norms. For 1 \< p \< ∞ both give the same number, because the p-summing operators factor through reflexive subspaces of L^p(μ). No change is needed.

**8. Section 6, "The set Λ" (suggestion).** Two older sources could be named. The averaging of a projection over a compact group, as in 4.1, is Theorem 1 of W. Rudin, *Projections on invariant subspaces*, Proc. Amer. Math. Soc. 13 (1962), 429–432. It is stated there for norm continuous actions, so it covers X = A; for X = H^∞ the note needs its own argument and gives it. For d = 1 the theorem on Λ is due to H. Helson, as [V2] says.

## 3. The points that were checked in detail

**(a) (2.1), (2.2), (3.1).** The annihilator of ker λ\* is λ(ℤ^s). So a function with spectrum in λ(ℤ^s) is invariant under ker λ\* and is a function of λ\*t, also if T is not onto. For L^∞ this works because λ\* maps the Haar measure to the Haar measure: f∘λ\* is defined for classes of functions, and the mean over ker λ\* gives the factorization. The measure for a coset x+G is a character times the Haar measure of the annihilator of G. Its norm is 1 for every G, also if the index is infinite. On X(ℕ^d) it gives a projection onto X(ℕ^d∩(x+G)), and its norm is 1 if this set is not empty. (3.1) is the duality between the subgroups of ℤ^n and the closed subgroups of 𝕋^n.

**(b) (2.4) to (2.6).** For l = 0 all p and b are allowed. For s = 1 the set L is finite, u\_i = ±1, and the count is l \< p. A coset of rank 0 is a point, and then B = C in (2.5). In (2.6) the condition 0 ≤ b\_i ≤ N−1 gives ℕ^d∩(b+Nℤ^d) = b+Nℕ^d. The last statement is right: if finitely many cosets of rank \< d covered b+Nℕ^d, then their inverse images under y → b+Ny would cover ℕ^d; but by (2.4) some class b'+pℤ^d misses them, and every such class meets ℕ^d.

**(c) Lemma 1.** The induction is on the smallest r such that R (not only Λ) lies in finitely many cosets of rank ≤ r. In both cases the hypothesis is used for R∩V, where V is a finite union of cosets of rank \< s ≤ r, so the number becomes smaller.

* First case: y ≥ y\_j gives y−y\_j ∈ Q ⊂ G', so Λ ⊂ V. Example: for D = {k\_1+k\_2 = 7} in ℤ³ we have Q = {(0,0,j)}, and ℕ³∩D consists of 8 half-lines.
* Second case: λ\_i ≠ 0 cannot vanish at s linearly independent vectors, so λ\_i(c) > 0. A coordinate with λ\_i = 0 has the constant value a\_i ≥ 0 on D and gives no condition; example: D = {k\_2 = 5}. The set Λ∖V = T(C\_λ∖L) is never empty, by (2.4). The set Λ∩V can be empty, and then it is omitted.
* The last statement is right: b+pjc is in C\_λ for large j.

**(d) Lemmas 2 and 3.** (b): the class b+Nℤ^s contains b+jNc, and this point is in C\_λ for large j; so every class meets the cone. (c): N = 2 gives mY\_λ ≃ (m+q)Y\_λ with q = 2^s−1 for all m ≥ 1, and N = q gives Y\_λ ≃ q^sY\_λ ≃ qY\_λ; for s = 1 we have q = 1, and N = 2 alone is enough. (d) is right. (S\_{s−1}) is used only in (a), for sets in finitely many cosets of rank \< s. Lemma 3 proves (S\_r) with Lemma 2 for s ≤ r, so from (S\_0), …, (S\_{r−1}). There is no circle. In (3.3) the single points are absorbed, because there is at least one infinite summand.

**(e) 4.1.** Q is defined on A(𝔻^d) only. There t → R\_tf is norm continuous, so t → PR\_tf is norm continuous for every bounded P, and weak-star continuity of P is not needed. The weak-star integral is in E because E is weak-star closed. E = X(Λ) follows from the same kind of integral and from the Fejér means. "Complemented" is used only with a bounded projection of the space X(𝔻^d). Theorem A of [V2] is applied with D = d half-spaces and with the norm ‖P‖ ≥ 1, within its hypotheses.

**(f) 4.3 to 4.6.** A line ℝv in the cone would give λ(v) = 0 with v ≠ 0, but λ has rank s. For s = 2 and n > 2 the two edges lie on lines λ\_i = 0 with λ\_i ≠ 0, so they are rational. Both bounds in 4.4 and the absorption in 4.5 are right. In 4.6 the relation is unique up to a factor because λ has rank 3. Two positive and two negative γ\_i means that no γ\_i is 0. Both κ(ℤ³) and G have rank 3, so NG ⊂ κ(ℤ³) for some N, and κ(ℤ³) is a finite union of cosets of NG. Lemma 2(b) is applied to ι and not to κ, as it must be. In the second case γ\_i = 0 and λ\_i = 0 can occur, and both are covered. The example in "Not settled" is right: for Λ = {k\_1+k\_2 = k\_3+k\_4 or k\_4 = 0} we get X(𝔻³)⊕X((ℕ⁴∩G)∖{k\_4 = 0}), and the second summand is ≃ Y by Lemma 2(d).

**(g) Corollaries 1 and 2.** Theorem C of [V2] is stated for A(𝔻²) and for H^∞(𝔻²) with λ = λ(M), and it is used in this form. The t\_n differ by their dimensions. X(𝔻) and X(𝔻²) are not isomorphic by the theorem of Henkin (X = A) and by the theorem of Pełczyński (X = H^∞). In Corollary 2 every k ∈ ℕ^d is in exactly one of the two sets. So one set has at least N^d/2 points in [0,N]^d for infinitely many N, and by 4.4 its space has r = d. The projections have norm ≤ ‖P‖+1, and by Theorem I(a) the constant does not depend on d. The cases E = {0} and F = {0} are covered.

**(h) "No finite list" and "Not settled".** The bracket is right: if infinitely many E\_n were λ-isomorphic to one space Z, then d(E\_n, X(𝔻)) ≤ λ·d(Z, X(𝔻)) for these n, in contradiction to (c). All sentences of "Not settled" are right. Y is itself such an E, and if Y ≃ X(𝔻³), then Y⊕X(𝔻³) ≃ X(𝔻³); this gives the equivalence for d = 4.

**5.5 and 5.6.** The numbers N, b, p and K depend on E. They do not enter the constants, because the subspaces that they define are isometric to X(𝔻^{d−1}) and 1-complemented. The same is true in 5.4. All other constants depend only on s ≤ L(M,d). In Lemma 5 I checked the normalization of the signs, the partition of unity, the inclusions R\_iX(H\_i) ⊂ X(S) and the equations R\_if\_i = f\_i for γ\_3 > 0, γ\_3 = 0 and γ\_3 \< 0.

**General points.** No constant is used before it is chosen. I found no hidden smallness or genericity assumption, and no sentence in Sections 1 to 4 that is stronger than its proof.

**(i)** The literature is in Section 8. **(j)** The text for the sheet is in findings 2 to 5 and in Section 6.

## 4. Second derivation of Theorem H (b) for d = 2 and d = 3

This derivation uses 4.1 and (2.1) to (2.5), but no "fat" homomorphisms and none of the Lemmas 1 to 3.

**Facts.** X(𝔻^s) ≃ kX(𝔻^s) for k ≥ 1 (residue classes of k\_1 modulo k), and X(𝔻) ≃ ℂ⊕X(𝔻). So by (2.3) X(𝔻^r) absorbs ℂ and all X(𝔻^s) with s ≤ r. Hence a finite sum

(★) q\_1X(𝔻)⊕q\_2X(𝔻²)⊕q\_3X(𝔻³)⊕ℂ^ν

that is not finite-dimensional is isomorphic to X(𝔻^r), where r is the largest j with q\_j ≥ 1. So it is enough to bring X(ℕ^d∩R), R ∈ 𝓡(ℤ^d), into the form (★). By (2.5) and (2.2) we may assume R = D∖(D\_1∪…∪D\_l) with rank D\_i \< rank D.

**Step 0.** *Let F ∈ 𝓡(ℤ^n) lie in finitely many cosets of rank ≤ 1. Then X(ℕ^n∩F) has the form (★) with q\_2 = q\_3 = 0.* By (2.5) F is a finite disjoint union of points and of sets {x+jv : j ∈ ℤ} minus finite sets, v ≠ 0. A line x+ℤv meets ℕ^n in a set of points whose numbers j form an interval that is bounded on at least one side. So ℕ^n∩F is a finite disjoint union of points and of sets {x'+jv' : j ∈ ℕ} minus finite sets, and X(ℕ∖A) ≃ X(𝔻) for every finite A.

**Step 1.** *(A\_d): if F ∈ 𝓡(ℤ^d) lies in finitely many cosets of rank \< d, and if X(ℕ^d∩F) has the form (★) with q\_j = 0 for j ≥ d, then X(ℕ^d∖F) ≃ X(𝔻^d).* By (2.4) there are p and b ∈ {0,…,p−1}^d with (b+pℤ^d)∩F = ∅. So b+pℕ^d ⊂ ℕ^d∖F, and X(ℕ^d∖F) ≃ X(𝔻^d)⊕Z for some Z. So this space absorbs X(ℕ^d∩F), and X(𝔻^d) ≃ X(ℕ^d∖F)⊕X(ℕ^d∩F) ≃ X(ℕ^d∖F). By Step 0 the hypothesis on X(ℕ^d∩F) is always true for d = 2.

**Step 2.** *Pieces of rank 2 in ℤ³.* Let D = a+λ(ℤ²) with an injective λ, and let P = {x ∈ ℤ² : a\_i+λ\_i(x) ≥ 0, i = 1,2,3}. The cone C = {x ∈ ℝ² : λ\_i(x) ≥ 0, i = 1,2,3} contains no line.

* If C = {0}, then P is finite.
* If C is a half-line, then two of the λ\_i are c·μ and −c'·μ with c, c' > 0 and a linear form μ. [C has no interior points, so by Gordan's theorem there are c\_i ≥ 0, not all 0, with Σc\_iλ\_i = 0, where the sum is over the i with λ\_i ≠ 0. At a point u ≠ 0 of C all λ\_i(u) with c\_i > 0 must be 0, so these λ\_i are multiples of one form, and both signs occur.] So μ is bounded on P, and P lies in finitely many parallel lines. So ℕ³∩R = ℕ³∩(R∩V) with a finite union V of cosets of rank 1, and Step 0 applies to R∩V.
* Otherwise C is a sector with edges through w\_1, w\_2 ∈ ℤ². There are g ≠ h with λ\_g(w\_1) = 0 \< λ\_g(w\_2) and λ\_h(w\_2) = 0 \< λ\_h(w\_1). Let α, β ≥ 0 be the values of the third form at w\_1 and w\_2. In each of the finitely many classes x\_0+ℤw\_1+ℤw\_2 the set P is given by j\_1 ≥ m\_1, j\_2 ≥ m\_2 and A+αj\_1+βj\_2 ≥ 0. If α, β > 0, this is a quadrant minus a finite set. If exactly one of them is 0, it is a quadrant. If both are 0, the third condition is always true or never true. So after a translation each nonempty class is ℕ² minus a set as in Step 0, also after D\_1, …, D\_l are removed, and it gives X(𝔻²) by (A\_2).

So the pieces of rank ≤ 2 have the form (★) with q\_3 = 0, and the hypothesis in (A\_3) is always true.

**Step 3.** *Pieces of rank d.* D is a finite disjoint union of classes b+Nℤ^d with b ∈ {0,…,N−1}^d, and ℕ^d∩(b+Nℤ^d) = b+Nℕ^d. By (2.1) and (A\_d) each class minus D\_1∪…∪D\_l gives X(𝔻^d).

So X(Λ) has the form (★), and E ≃ X(𝔻^r). A summand X(𝔻^j) comes from a set with about N^j points in [0,N]^d. So r is the growth exponent. ∎

With n forms λ\_i in place of three, Steps 0 and 2 also give the case r ≤ 2 of Theorem H (b) for every d.

## 5. The step that I find most critical, with a second derivation: 4.6

This is the place where a further type could have been overlooked. Here is a proof with the edges of the cone instead of the relation between the λ\_i.

Let λ: ℤ³ → ℤ⁴ be injective and fat, and let C = {x ∈ ℝ³ : λ\_i(x) ≥ 0, i = 1,…,4}. C has interior points and contains no line, and it has at most four facets. So it is the cone over a triangle or over a convex quadrangle, and its edges are rational.

*Three edges.* Integer vectors w\_1, w\_2, w\_3 on the edges are linearly independent, and the argument of 4.3 (classes modulo ℤw\_1+ℤw\_2+ℤw\_3) gives X(C\_λ) ≃ X(𝔻³).

*Four edges.* Take integer vectors w\_1, …, w\_4 on the edges in cyclic order. The diagonals of the quadrangle cross. So there are positive numbers s\_i with s\_1w\_1+s\_3w\_3 = s\_2w\_2+s\_4w\_4. Any three of the w\_i are linearly independent, so the relation is unique up to a factor, and we can choose the s\_i as integers. Replace w\_i by s\_iw\_i, so that w\_1+w\_3 = w\_2+w\_4. The cone of Y has the edges v\_1 = (1,0,1,0), v\_2 = (1,0,0,1), v\_3 = (0,1,0,1), v\_4 = (0,1,1,0) in cyclic order, and v\_1+v\_3 = v\_2+v\_4. So the linear map with w\_i → v\_i for i = 1, 2, 3 also maps w\_4 to v\_4. It is rational and maps C onto the cone of Y. A positive multiple κ of it maps ℤ³ into G, and κ(C\_λ) = ℕ⁴∩κ(ℤ³). Since NG ⊂ κ(ℤ³) for some N ≥ 1, Lemma 2 (b) and (c) give X(C\_λ) ≃ mY ≃ Y. ∎

This also shows why there is only one new cone for d = 4: any two cones over quadrangles with rational edges are equivalent under a rational linear map. The program in Section 7 found four edges exactly for the sign pattern with two positive and two negative γ\_i.

## 6. The sheet text, and item (10) in six lines

Sentence by sentence: (10)(a) is Theorem I(b) for d = 2 with Corollary 1, correct. (10)(b) is Theorem H(b), Theorem I(a) and (b) and 5.8, correct except for finding 2. (10)(c) is Theorem H(a), correct; the statement on E⊕E follows from the one on the infinite sum. The addition to "What is known" is Theorem I(a) with 4.4 (positive upper density means r = d) and agrees with Section 6 of the note. For "What remains open" see finding 3.

With the preamble of the present sheet the author's item has eight lines and this one has six. Every phrase was compared with Theorems H and I, Corollary 1 and 5.8.

```latex
\item \emph{Infinite dimension} (fourth text). Let \(E\) be a closed invariant \(M\)-complemented subspace of \(A(D^d)\), \(\dim E=\infty\). If \(d\le3\), then \(E\) is isomorphic to \(A(D^r)\) for some \(r\le d\); the number of monomials of degree \(\le N\) in \(E\) has the order \(N^r\). The constant depends only on \(M\), except if \(d=3\), \(r=1\): the closed span of the \(z^k\) with \(k_1+k_2=n\) has \(M=1\) and a distance of order \(\log n\) from \(A(D)\). With (7) the list for \(D^2\) is \(t_1,t_2,\dots,A(D),A(D^2)\). For every \(d\), \(E\) is isomorphic to the \(c_0\)-sum of infinitely many copies of \(E\). The same holds for \(H^\infty\) (weak* closed \(E\), \(\ell_\infty\)-sums).
```

The case r = d with a constant that does not depend on d stays in "What is known", as in the author's proposal. The status is not in the item; see finding 5.

## 7. Computations (tests, not proofs)

All programs are in `checks/infinite-dimension-1`, with their outputs. `coset.py`, `check_lemma1.py` and `check_cones.py` use only integers and fractions.

* `check_lemma1.py` with `coset.py`: the proof of Lemma 1, run as an algorithm on 735 random sets of the coset ring in ℤ^n, n = 1, …, 4. In the boxes that were tested the resulting sets are disjoint and give exactly Λ, and every λ is fat. Both cases of the proof, empty rests and coordinates with λ\_i = 0 occurred often.
* `check_cones.py`: the set identity in Lemma 2(b) (400 cases); 4.3 for s = 2 (400 cases); the two cases of 4.6 for 3000 random fat injective λ: ℤ³ → ℤ⁴; Lemma 5 (150 cases for each sign of γ\_3); (5.2); the coset D in 5.6 (400 cases); the classes in Step 2 of Section 4 above (1145 classes).
* `check_L.py`: floating point values for (L1) and (L2) in Lemma 4, below the stated bounds, and an exact check of the formula in finding 6.

No test failed.

## 8. Literature

**Compared with the source, and correct as quoted.** P. Wojtaszczyk, Studia Math. 65 (1979), Theorem 3.2 (p. 163) and Proposition 1.5, and the preprint of June 1978, Theorems 2.9 and 2.12. J. Bourgain: Acta Math. 152 (1984), Proposition 0.1, Corollary 2.6(i), Proposition 2.10(ii) and p. 30, Remark (2); Astérisque 131, pp. 290 and 297; Trans. Amer. Math. Soc. 286 (1984), Section 6, Remark 3; Studia Math. 75 (1982), p. 96. M. Déchamps-Gondim, exp. 623, p. 182. B. S. Mityagin and A. Pełczyński, Studia Math. 56 (1976), Proposition 3 and the remark. T. W. Gamelin and S. V. Kislyakov (the sentence is quoted word for word). M. Wojciechowski, Studia Math. 104 (1993), Theorem 7. G. Cai and L. Sun, number 2612.06980v1.

**Compared only in part.** W. Rudin (1962): an extract with Theorems 1 and 2. J. Bourgain, Israel J. Math. 45 (1983) and 48 (1984): abstract or review. I. Kessler (1967): Theorem 2 in a machine-made text. P. Wojtaszczyk, LOMI 81: a machine-made text of the translation, which has Problem 2 and the sentence after Problem 3 as described.

**Not read, no open copy accessible to me.** G. M. Henkin (1967); the full papers in Israel J. Math.; Pełczyński's lectures CBMS 30; Wojtaszczyk's book; the printed Duke paper; S. V. Kislyakov, LOMI 113; the text of Casazza's LOMI note.

**Mathematics in Section 6.** I derived again: the statement that the constants in Theorem I(a) and Corollary 2 do not depend on d also with Wojtaszczyk's theorems; Lemma 4 for the cones ℕ×C' from the vector-valued theorems; k\_p(Z\_n) → ∞; and the long bracket with p = log n. All of this is correct.

**Later answers and earlier forms.** I searched the web, the list of math.FA on hexagonmath.org and the papers that cite the main sources. I found no later answer to the question whether H^∞(𝔻²) and H^∞(𝔻³) are isomorphic, none to the question whether A(𝔻) is primary, and no earlier form of Theorem H(b), Corollary 1 or Lemma 4 for the other cones. The claims of novelty are worded with enough care ("as far as two literature checks … could see").

## 9. Limits of this audit

The audit was done by an AI agent and not by a human. Lemma 4, (5.1), (5.2), 5.7 and 5.8 were read but not audited line by line. A search for earlier forms cannot prove that there are none, and several older sources are not openly available.
