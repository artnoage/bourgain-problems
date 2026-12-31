*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026, that had no part in writing the paper or the note on which it is based; the same agent had written `AUDIT-TILDE-PROBLEM-ALL-GROUPS-A.md`, a report on another part of the note, before. No human has checked the paper or this report. The object is the paper `papers/p034-tilde-problem-discrete-abelian-groups.tex` in the version before the corrections (28 pages, sha256 of the .tex `074fbaa7bd8f8254d52a005f33876495226950857aa0809c29bf630260953717`); line numbers refer to that version. The part of this auditor: Sections 4 to 8 and the three appendices line by line, and Lemma 2.1 and Section 3 step by step; it read the rest as a reader. The findings F1 to F6 are carried out in the paper; both proofs of Proposition 7.1 stay (F7). The programs are in `checks/paper-tilde-problem-2/`. sha256 of the original report: `304a83b81cae150ae54f9e6fc77164d3cd924383410dbc80952a7948200fa7b8`.*

# Audit 2 of the paper `p034-tilde-problem-discrete-abelian-groups`: Sections 4 to 8 and Appendices A, B, C

31 December 2026.

## 0. Object, independence, method

* **Object.** `p034-tilde-problem-discrete-abelian-groups.tex`, 1172 lines, sha256 `074fbaa7bd8f8254d52a005f33876495226950857aa0809c29bf630260953717`, and the PDF of 28 pages, sha256 `aa0c9fa8c5c4b1baf36b3cddd144d52c9bc177ddb493bfb6138237231b159fef`. Line numbers refer to this .tex, numbers of statements and formulas to the PDF.
* **Disclosure.** I am the agent that wrote the first of the four public reports (`AUDIT-TILDE-PROBLEM-ALL-GROUPS-A.md`, on Sections 1 to 3 of the note). At that time I had read Sections 4 to 9 of the note once, outside my part. So I was not a completely fresh reader. I opened the public notes and the four reports only after my opinion on the paper was written down.
* **Method.** I read the whole paper once. Then I went through my part line by line three times and derived every formula again by hand. My part rests on Lemma 2.1 and Proposition 3.1; so I also checked Lemma 2.1 and Section 3 step by step. Own programs (Section 5 below) were used only to look for counterexamples.

## 1. Verdicts

**The paper as a whole: VALID WITH MINOR FIXES.** I found no error and no gap in a statement or in a proof. The fixes are a sentence in the outline of the proofs that is false as it stands (F1), the missing description of the audits in "Provenance" (F2), and missing credits (F3). No constant is used before it is chosen. In my part no sentence is stronger than what is proved.

| Statement | Lines | Verdict | What the constants depend on |
|---|---|---|---|
| Lemma 4.1 (a), (b), (c), (d) | 446–494 | VALID | C is absolute; (d) has only δ and \|U\| |
| Proposition 5.1, Steps 1, 2, 3 | 504–617 | VALID | C\_δ only on δ |
| Remarks after Prop. 5.1 | 619–623 | VALID (pointer to [B1] not checked) | – |
| Theorem 2, (6.1) | 102–107, 628–645 | VALID | C(Λ) = \|Φ\| + C″(δ) |
| Lemma 6.1 | 650–681 | VALID | absolute (16) |
| Corollary 3 (a), (b), (c), (6.2) | 113–120, 683–704 | VALID | only on C(Λ) |
| Proposition 7.1 (both proofs) | 711–713 | VALID | absolute |
| Theorem 1, (7.1) to (7.8) | 94–96, 717–798 | VALID | D only on δ, \|Φ\|, \|Ψ\| |
| Remarks (i) to (v) in 7.6, finite form (7.9) | 800–813 | VALID | C(δ) only on δ |
| Section 8.1, (8.2) | 819–828 | VALID | C\_δ of Prop. 5.1 |
| Proposition 8.1, (8.3) to (8.5) | 833–879 | VALID | Λ, A\_m, m\_0 absolute; m\_1, c′\_δ only on δ |
| Remark after Prop. 8.1 | 881–883 | VALID (see F4) | – |
| Lemma A.1 | 905–938 | VALID | absolute (512, 1/8) |
| Appendix A, (A.1) to (A.5) | 940–988 | VALID | C\_5 = 52058, bound 4(C\_5 D)^4 |
| Proposition B.1 | 994–1052 | VALID | 4ϱ^(−4) |
| Lemma C.1, (1) to (6) | 1058–1091 | VALID | absolute (300, 1000, 1/10) |
| Appendix C, (C.1), (C.2) | 1093–1115 | VALID | 16·21220²·D² |

As a reader, but checked step by step: Lemma 2.1, Proposition 3.1, Corollary 3.2, Lemmas 3.3, 3.4, 3.5, Corollary 3.6: **VALID**. Section 9: I found no error; its references belong to the other auditor.

The question of Pigno and Saeki is said to be open in the abstract, in Section 1.6 (line 148) and in Section 9 (line 887). For groups with elements of bounded order the paper refers to another note, [BE], and says that this note is unrefereed; I did not check [BE], and nothing in the proofs depends on it.

## 2. Findings

**F1. Section 1.4, line 142 (outline). Minor, but the sentence is false as it stands.** "we get f(m) ≤ Cm log(2+f(Mm)/m) with a constant M, and this implies f(m) ≤ Cm". The inequality alone does not imply this. Take t\_0 large, t\_(i+1) = (exp(t\_i/D\_3) − 2)/M, and f(m) = m·t\_i for M^i ≤ m \< M^(i+1). Then (7.2) holds with equality for all m, but f(m)/m is not bounded; it grows like a tower of exponentials. An a priori bound is needed. This is just the new point of Section 7, and the outline should name it. Corrected:

```latex
…with a constant $M$, and together with the trivial bound $f(m)\le3^m$ this implies $f(m)\le Cm$.
```

The proof in Section 7.4 is not affected; it uses (7.1) and (7.6) at the right place.

**F2. "Provenance", line 1122. Must be done before publication.** The description of the audits of the paper is still missing. It should say that the second auditor is the author of the first report. Proposal:

```latex
Two AI agents audited the present paper: the first one the abstract, Sections~1 to~5, Section~9, this section and the bibliography, the second one Sections~4 to~8 and the appendices. The second auditor had also written the first of the four reports. It derived all steps of its part again and found no error and no gap in a statement or a proof; its corrections of wording and of credits have been made. [Result of the first audit.]
```

**F3. "Provenance", line 1120. Minor (credits).** The sentence reads like a complete list of what is taken from the reports, but it is not complete. Remark (v) in 7.6 is in the third report (Part 4) and in the fourth (3.D). The remark at the end of Section 8 is F4 of the fourth report; the supplement only refers to it. The observation of Section 9 that |A| ≤ q(A)² holds for grids, so that this inequality is not sufficient for (S), is in Section 5 of the fourth report. Inequality (7.1) is in the third report, as the paper says, but also in the fourth (3.C and F5). Add after "(third report)":

```latex
Inequality~\eqref{eq:trivial}, with a slightly different iteration, is also in the fourth report. Remark~(v) in Section~\ref{subsec:remarks} is in the third and in the fourth report; the remark at the end of Section~\ref{sec:limit} and the example with the sums $s_i+t_j$ in Section~\ref{sec:open} are in the fourth report.
```

**F4 (optional). Remark after Proposition 8.1, line 882.** The first sentence is right for the sets A\_m of the proposition, but one can read it as a statement about all possible examples. Better: "For these sets A\_m the word "half" in (8.1) cannot be replaced…". One could add that a similar example exists for every fixed proportion η > 0 if δ² \< η/288 (I checked this: |A\_m| = ⌈2^14 η^(−2)⌉m, bound η|A\_m|/32 in (8.3), then |U′| ≤ 32/η).

**F5 (optional). Remark (v) in 7.6, line 813.** Proposition 5.1 needs k ≥ C\_δ(1+q(𝒮)) with 𝒮 = −E; the text has q(E). Add "As q(−E) = q(E)".

**F6 (optional). Lines 715 and 1056, reference [B2].** The theorem and the proof of (3)⇒(4) are in Section 2 of [B2]. For (4)⇒(1) that section only refers to the next one ("We will not give it here since it will appear in the next section"); the argument is in Section 3, in the proof of Corollary 2, pp. 145–147. Cite "Sections 2 and 3".

**F7 (optional, editorial).** The paper has two complete proofs of Proposition 7.1. Both are right. Appendix C has two pages, needs only Lemma 6.1 and gives CD². Appendices A and B have four pages and give CD^4. One proof is enough; if one should go, I would drop A and B (then the choice of levels, lines 947–954, has to move to Appendix C, and one sentence of the abstract changes). As a safeguard the second proof does no harm.

## 3. The critical points

**(a) Lemma 4.1.** *Part (d).* κ̂(ψ−b) = ∫ ψ̄·b dκ. With phases θ\_b the sum of the |κ̂(ψ−b)| is ∫ ψ̄F dκ, F = Σθ\_b b, and |ψ̄F| = |F|. So ψ disappears before independence is used. The only product is ∏(1 + tanh(t)·Re(ζ\_b b)) over b in B; its integral is 1 if B is quasi-independent. Nothing is needed about ψ−B. If b has order 2, then n\_b = 1 and n\_b = −1 give the same character b ≠ 0; the definition of quasi-independence covers this, so nothing changes. Constants: ∫exp(λ|F|)dx ≤ 2exp(2λ²|B|), κ has density at most 1/|U|, and λ = δ/4 gives δ²|B|/8 ≤ log(2/|U|). *(b)* The mean of 1−κ̂ over A is at most 1/32, and each element of A∖A\_1 contributes more than 1/(2|A|); so |A∖A\_1| ≤ |A|/16. *(a)* C = max(1, H(1/4)). *(c)* Plancherel.

**(b) Proposition 5.1.**

*Order of the constants:* c\_\* (absolute), δ, η = δ/18, H(η), C\_δ = (4/η²)·max{H(η), log(4/η)}; only then Γ, A\_1, 𝒮, κ, k. So C\_δ depends only on δ.

*Step 1.* 𝒟 is the image of the convex set {δ‖a‖\_1 + max u ≤ 2c\_\*} under a real-linear map, and it contains the ball ‖u‖ \< 2c\_\*. So every f outside 𝒟 can be separated by a real measure σ ≠ 0. h = −tv gives σ ≥ 0; h = 2c\_\* gives ∫f dσ ≥ 2c\_\*; h = Re g\_(ta) + 2c\_\* − δt‖a‖\_1 lies in 𝒟, and t → ∞ gives |σ̂| ≤ δ on 𝒮. The hypothesis (5.1) gives ∫f dσ ≤ c\_\*, a contradiction. The case a = 0 is harmless. max u ≥ 0 follows from ∫u dx = 0, that is, from 0 ∉ A\_1 and 0 ∉ 𝒮.

*Step 2.* The drawn characters may repeat. Section 3 is formulated for families, and q(𝒯) depends only on the underlying set, so q(𝒯) ≤ q(𝒮). (5.3) counts multisets of k out of 4|𝒮|+1 functions. The error is 6βη = (2√2/3)c\_\* \< c\_\*.

*Step 3.* On C^(A\_1) = R^(2n) the map p ↦ p\_κ has the determinant ∏|κ̂(−γ)|² ≥ 4^(−n). For t > 0 the set M\_t = {g : vol K(g) ≥ t} is convex by Brunn–Minkowski in dimension 2n (the sets are compact and nonempty). It is invariant because τ\_y is a diagonal unitary map with K(τ\_y g) = τ\_y K(g). It contains the orbit, hence its convex hull; the hull is compact, since V has finite dimension, so it contains the mean value over G. This mean value is 0 because all χ in 𝒮 are different from 0. End: 4^(−n) ≤ |𝒢|^4·e^(−4n) and 4 − log 4 = 2.61… > 2.

*Empty 𝒮* is covered; then the hypothesis forces A\_1 = ∅.

**(c) Section 6.** *Theorem 2.* δ and Φ come from Lemma 2.1 for c = c\_\*, before A is chosen. C′ = C\_δ(1+8δ^(−2)(1+C)) + 1, C″ = (32/15)C′(1+log(5δ^(−2))+C), C(Λ) = |Φ|+C″. *Lemma 6.1.* The coefficient of χ\_n in the expansion of K is ½(1+i^(1+s(n)))(θ/2)^|n| b^n. It is 0 for n = +e\_g and (θ/2)·b̄\_g for n = −e\_g. So the elements γ of Q get the right value, also if they have order 2, and for γ = −g ∉ Q the term of first order vanishes. All terms with |n| ≥ 2 together give at most θ², because ∏(1+Re g) ≥ 0 has integral 1. ‖K‖\_1 ≤ ½(1+1). θ = 1/4 gives 1/8 − 1/16 = 1/16. *Corollary 3.* (a) 2^m ≤ |W|; (b) 2^m ≤ 1+m²L; (c) the coefficients of φ\_i are at most 32, Hoeffding gives 4exp(−m/4096), and (6.2) follows. For small |A| nothing is claimed, since |A| ≥ C is assumed.

**(d) Theorem 1.**

*Order of the constants.* Absolute: c\_\*, C, the function H. From Λ: δ, Φ, Ψ (Lemma 2.1, c = c\_\*). From δ: C\_δ, M = max(2, ⌈8δ^(−2)(C+1)⌉), C′ = C\_δ(1+M)+1. From δ, |Φ|, |Ψ|: a = 4e|Ψ|(|Φ|+2), D\_3 = 4C′(1+log a/log 2), D\_2 = 2D\_3 M log 3, and D with D\_3 log(2+My) ≤ y/(2M) for y ≥ D. Only then m, A, κ, A\_1, S\_δ, 𝒮, k. No constant depends on m or A.

*Not circular.* f(Mm) is finite by (7.1), and (7.2) is proved for every m at once, without induction. (7.7) is an induction on j that uses (7.2) at the scales m, Mm, M²m, …. The second term is (2M)^(−j)F(M^j m) ≤ 2^(−j)D\_2 m → 0 for fixed m. This is the only place where (7.6) is needed, and (7.1) is needed to get (7.6). With f ≤ 3^m alone the second term would not tend to 0; without any bound the conclusion is false (F1).

*From |A| ≤ D q(A) to Sidon:* Proposition 7.1 for Λ′ = Λ∖(Φ∪{0}), then finitely many points by (7.8), 1+2C″.

*Where (T) is used and not only (S).* Only through R = −Λ∪{0} in Lemma 2.1. This makes 𝒮 in (7.4) a part of finitely many translates of −Λ∪{0}, and only therefore |𝒮| ≤ |Ψ|(f(Mm)+|Φ|+1) in (7.5). Under (S) one has 𝒮 = S\_δ and only log|𝒮| ≤ Cm; this gives the exponent 2. Lemma 4.1 (d) with ψ ≠ 0 is needed just for (7.5).

*Remarks.* (i), (ii), (iii), (v) are right; in (iii) the equivalence with (S) is proved correctly (density of the trigonometric polynomials in L¹(|μ|)). (iv): with Φ = ∅, Ψ = {0} one has a = 8e, and D depends only on δ; the converse with δ = c\_\*/(1+C) is right.

**(e) Proposition 8.1.** Exact order of the quantifiers: there are Λ, m\_0 and (A\_m) such that for every δ ∈ (0, c\_\*] there are m\_1 and c′\_δ > 0 such that for all m ≥ m\_1, all probability measures κ with (8.1) and finite S\_δ(κ), and all k ≥ C\_δ(1+q(S\_δ(κ))), the right side of (8.2) is at least c′\_δ m². The construction does not use δ. Of C\_δ only C\_δ > 0 is used; so a better constant in Proposition 5.1 would not help. The restriction δ ≤ c\_\* is no loss (line 828).

*What it says:* the estimate (8.2), with any admissible kernel, is at best quadratic for these A\_m, although |A\_m| = 2^16 q(A\_m).

*What it does not say:* Λ is a Sidon set; so the example says nothing about whether (S) implies Sidon, and it does not show that Theorem 2 is sharp. It does not exclude kernels that are large only on a small part of A, a set 𝒮 smaller than S\_δ(κ), or another method. The paper says this correctly (line 817).

**(f) Appendices.** *A.* 3N/16 − 32 ≥ N/8 holds exactly for N ≥ 512. E W² ≤ 1/|V| holds because all factors are positive and B is quasi-independent. 7/4999 + 5000/4999² = 0.00160… \< 1/512. 1/8 − 2/100 > 1/10. The points x\_j depend only on ω^(1), …, ω^(j), so the independence used is there. *B.* If g and −g are both in A, or if g has order 2, the term m = −e\_(g′) with g′ = −g also belongs to λ\_b(g). It is removed by the combination R\_b − iR\_(ib): k\_b(−e\_(g′)) contains the factor 1 − i·i^(−1) = 0. θ = ϱ²/2 gives ϱ^4/4. *C.* (1) The choice of j with n\_j|ε\_j| maximal is right. (3) The number of z ∈ Z^N with |z| ≤ d is Σ2^i C(N,i)C(d,i), and Vandermonde's identity gives the bound. For k \< j the minimum is n\_k, for k > j it is ⌊n²/n\_k⌋; both cases give (4e/x²)^(xn), and x·log(4e/x²) increases on (0,1]. 2σ = 0.03246… \< 0.033 \< (log 2)/20 = 0.03465…. (4) is right. (5) 2·2^(−15) \< 1/4 and 75/300 = 1/4, so both events occur together. (6) is right. (C.2): 600·2 + 1001·20 = 21220. θ = α/4 gives α²/16.

**(g) Attempts to refute.** All are consistent with the theorems.
* Infinite subgroups, and Λ = N in Z: singular measures with transform in c\_0 exist, and (S) fails.
* E = Γ∖{0} in a large finite group: a random density with values 0 and 2 violates (7.9) for every δ once the group is large, as it must, because the Sidon constants of these sets are not bounded.
* Λ = {s\_i+t\_j}: |A| ≤ q(A)², but not a Sidon set, and (S) fails; no contradiction to Theorem 2.
* A Sidon set and a point; 0 ∈ Λ (then Lemma 2.1 puts 0 into Φ by itself, since c \< 1); elements of order 2 (the example in Section 8 consists of them).
* Uncountable Λ and non-metrizable G: only countably many finite sets F\_J occur in Lemma 2.1, and cluster points are used instead of sequences.
* Λ′ = ∅, 𝒮 = ∅, Λ′\_ψ = ∅, κ = unit mass: covered.

## 4. Second derivations of critical steps

I found these before I opened the reports. I and III are for the two steps that I consider most critical, II is a variant of the comparison of volumes.

**I. Step 1 of Proposition 5.1 without measures as functionals.** Let f = Re p\_κ, and let K be the set of all points (∫f dσ, (σ̂(χ))\_(χ∈𝒮)) in R×C^𝒮, σ a probability measure. K is convex and compact. Let Q = [2c\_\*, ∞)×{|z\_χ| ≤ δ for all χ}. By (5.1) K∩Q = ∅. So there are λ ∈ R, a ∈ C^𝒮, not both 0, and s \< s′ with λτ − ReΣa\_χ z\_χ ≤ s on K and ≥ s′ on Q. τ → ∞ gives λ ≥ 0. If λ = 0, then the point 0 of K (σ = dx; here 0 ∉ A\_1∪𝒮 is used) and the points of Q with z = 0 give 0 ≤ s \< s′ ≤ 0. So let λ = 1. For σ = unit mass at x we get f(x) − Re g\_a(x) ≤ s \< s′ ≤ 2c\_\* − δ‖a‖\_1. The mean value over G gives δ‖a‖\_1 ≤ 2c\_\*, and f ≤ 2c\_\* + Re g\_a. This is (5.2).

**II. Inequality (5.9).** The set {(h, g) : h ∈ K(g)} is convex in C\_(A\_1)×V. By the theorem of Prékopa the function g ↦ vol K(g) is log-concave on V. It has the same value on the whole orbit {τ\_y g}; so on the convex hull of the orbit it is at least vol K(g). This hull is compact and contains ∫τ\_y g dy = 0. So vol K(0) ≥ vol K(g).

**III. From (7.2) to a linear bound, by exponents instead of iteration.** For 0 \< α ≤ 1 let L\_α = sup\_m f(m)/m^(1+α). L\_1 is finite by (7.6), and then all L\_α are finite by (7.2), since f(Mm)/m ≤ D\_2M²m. Fix α and choose m with f(m) ≥ ½L\_α m^(1+α); let z = f(m)/m. Then f(Mm)/m ≤ L\_α M^(1+α) m^α ≤ 2M²z. So (7.2) gives z ≤ D\_3 log(2+2M²z), hence z ≤ D″ with a number D″ that depends only on D\_3 and M, not on α. So L\_α ≤ 2z ≤ 2D″ for all α, and α → 0 gives f(m) ≤ 2D″m. (The a priori bound (7.6) is used to know that L\_α is finite.)

## 5. Own programs (support, not proof)

* Lemma C.1: formula and bounds of (3) exact for all N, d ≤ 40; true numbers for the sizes 300, 3·10^5, 3·10^8 and others: (log number)/n ≤ 0.0310 \< 2σ; (1), (2), (4), (6) by brute force on small sets (7290 pairs of subsets, 314 configurations with j-relations, 16594 removals); (5) for n = 300 with exact binomials: probability of |J| \< n/5 is 0.0175 (needed: at most 1/4).
* Lemma 4.1 (b), (c), (d): 2428 cases in 9 groups, 1806 with ψ ≠ 0; every ratio is at most 0.70.
* Proposition 5.1: 120 cone programs for Step 1, primal and dual values agree up to 10^(−8); vol K(g) ≤ vol K(0) for 1756 polytopes with n ≤ 3 (largest ratio 0.999). If a constant term is admitted in g (0 ∈ 𝒮), the ratio 4.18 occurs, so the hypothesis 0 ∉ 𝒮 is needed.
* Lemma 6.1: 227 sets, 59 with an element of order 2, all coefficients; the coefficients k\_b in Appendix B for |A| ≤ 4; the moments in Lemma A.1.
* Proposition 8.1 for m = 22, |A\_m| = 1441792: the largest sum in (8.3) is 4992 (allowed: 22528); (8.5) holds for all kernels tried that satisfy (8.1).
* The function of F1, and the iteration started from 3^m, for several values of D\_3 and M. All numerical inequalities of my part with interval arithmetic.

## 6. Readability

The paper is readable for an expert who sees it for the first time. The dependence of the constants is stated where it matters, and Sections 5 and 7 can be checked line by line without the notes. No passage of my part is wrong or unclear apart from the findings. Superfluous is only one of the two proofs of Proposition 7.1 (F7).

## 7. Limits of this audit

* Not checked: the sentence on the appendix of [Uy] (line 1056). Zenodo did not give access. The pointer to [B1, Proposition 16] in the remark after Proposition 5.1 (line 622); [B1] was not available to me.
* Read at the place cited: [B2], Ann. Inst. Fourier 35 (1985), no. 1, 137–148, Sections 2 and 3. Lemma 2 there is Lemma C.1 without the explicit constants; the theorem, (3)⇒(4) and the remark that quasi-independent sets are Sidon sets are as described in the paper. [P83], [Ch], [Ri], [Dr], [An] were not opened; my part does not depend on them, because everything used is proved in the paper (Brunn–Minkowski, Hahn–Banach, Khinchine, Hoeffding and McDiarmid are textbook theorems).
* The second derivations were written with knowledge of the text. This is an audit by an AI agent; it does not replace a check by a human.
