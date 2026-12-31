*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version of `NOTE-FINITE-FORM.md`, Sections 4, 5 and 6.2. Its verdict on this part is VALID WITH MINOR FIXES: every lemma, theorem and proof is VALID, there is no gap; one sentence of Section 6.2, which no theorem uses, was false (F1). The findings F1 to F7 are corrected in the published version; the sentence that F6 names is deleted there. sha256 of the original report: f98a8c6ca8a267e7378ddae0126badd6a02be43dbec3c351940f5d0ba387f5b6.*

# Audit, part B: "The condition A(Λ) = B₀(Λ) and Sidon sets: an exact finite form of the problem of Pigno and Saeki, and two-level structures in the Cantor group"

* **Object:** the audited version of `NOTE-FINITE-FORM.md`, 48906 bytes, sha256 `b3968799a3fca0446f9fd810c0e641ac25ca03cdc623b1f65f802d78d98a10d8` (checked at the start and again before writing this report).
* **Part B:** Sections 4, 5 and 6.2, and what Sections 1, 2 and 7 say about them.
* **Independence:** the auditor is an AI agent that had no part in writing the text. I read no other audit. I read the two earlier notes on the problem only after I had formed my own opinion.

Formulas are written in plain Unicode. Corrected texts are given in the TeX of the object, in code blocks.

## 1. Verdict

**Part B as a whole: VALID WITH MINOR FIXES.**

The mathematics of Sections 4 and 5 is correct as printed. I derived every line again and found no gap, no circular choice of constants and no hidden assumption. What needs correction is prose:

* One sentence of Section 6.2 is false as it stands (finding F1). No theorem uses it.
* One clause of Section 6.2 is too strong (F2).
* The attributions in Sections 5.4 and 7 are incomplete (F3 to F5).
* One reference in Section 1 cannot be identified (F6).

| Item | Verdict |
|---|---|
| (4.1) and Lemma 4.1 (biased Riesz products) | VALID |
| Lemma 4.2 (grids) | VALID |
| Lemma 4.3 (counting lemma) | VALID |
| Lemma 4.4 (families without large common pieces, all signs) | VALID |
| Theorem B, with the remark that the factor cannot be omitted | VALID |
| Corollary B1, with the iterated statement | VALID |
| Corollary B2 | VALID |
| Corollary B3 | VALID |
| Section 5.4 (words of bounded length) | VALID (the proof; for the citation see F4) |
| Section 6.2 | VALID WITH MINOR FIXES (F1, F2) |
| Statements on part B in Sections 1, 2 and 7 | VALID WITH MINOR FIXES (F3 to F7) |

## 2. Findings

### F1. Section 6.2: "For one fixed character χ the coefficient ν̂\_ε(χ) can be controlled for most ε" is false in general

**Seriousness:** minor for the text, because the paragraph "contains no theorems" and nothing depends on it. But the sentence is wrong and must be changed. The conclusion "This is the exact place where a proof along these lines is missing" is then too strong as well.

**Counterexample.** Let a\_1, …, a\_N, χ be independent and A\_1 = {a\_i, a\_i+χ : i ≤ N}. Let A\_2 be a set without many rich cosets in letters independent of these, with |A\_2| = K·rank(A\_2) and rank(A\_2) ≥ N. (Such sets exist, for example random sets; see Section 7.) Put A = A\_1 ∪ A\_2.

* *Size.* |A|/rank(A) lies between about K/2 and K, so β ≈ K^{−1/2} is the choice of the text up to a factor of at most √2.
* *No rich cosets.* A\_1 is the union of the independent sets {a\_i} and {a\_i+χ}, so |A\_1∩W| ≤ 2 dim W for every subspace W. If m independent cosets of V contain at least D' elements of A\_1 each, then mD' ≤ 2(m + dim V), so m ≤ 2 dim V/(D'−2). A coset with at least D+D' elements of A has at least D elements of A\_2 or at least D' elements of A\_1. So A has as few rich cosets as A\_2, up to the additional 2 dim V/(D'−2).
* *The coefficient.* The letters of A\_1 and A\_2 are independent, so A\_2 has no influence on ν̂\_ε(χ). Integrating over the a\_i gives the exact formula

  ν̂\_ε(χ) = tanh( ½ log cosh(2β) · Σ\_{i≤N} ε\_{a\_i} ε\_{a\_i+χ} ).

  For β ≈ K^{−1/2} the first factor is about 1/K, and the sum has size about √N. So for N much larger than K² the coefficient at this fixed χ is close to ±1 for most ε. For K = 10, N = 10⁴: P(|ν̂\_ε(χ)| > 0.9) = 0.88. For K = 100, N = 10⁶: 0.88.

**What is true.** With t = tanh β one has exactly

E\_ε |Z\_ε ν̂\_ε(χ)|² = (E\_ε Z\_ε)² · Σ\_{B⊂A, σ(B)=χ} t^{2|B|}.

(Z\_ε ν̂\_ε(χ) = (cosh β)^{|A|} Σ\_{σ(B)=χ} t^{|B|} ∏\_{a∈B} ε\_a; checked by complete enumeration.) So a fixed χ ≠ 0 is under control for most ε if this sum is small at χ and close to 1 at 0. This is a counting condition of the type of Lemma 4.3, and it can fail. Two things are therefore missing, not one: the choice of a suitable subset of A, and the control of all characters at once.

**Corrected text** (replaces the last two sentences of 6.2):

```tex
For one fixed character $\chi$ the second moment can be computed: with $t=\tanh\beta$
$$𝔼_\varepsilon|Z_\varepsilon\hat\nu_\varepsilon(\chi)|^2=(𝔼_\varepsilon Z_\varepsilon)^2\sum_{B\subset A,\ \sigma(B)=\chi}t^{2|B|}.$$
So a fixed $\chi\ne0$ is under control for most $\varepsilon$ if this sum is small at $\chi$ and close to $1$ at $0$. This is not so for every $A$: if $A$ contains $a_i,a_i+\chi$ $(i\le N)$ with $a_1,\dots,a_N,\chi$ linearly independent, if the other elements of $A$ lie in the span of further independent letters, and if $N$ is much larger than $K^2$, then $|\hat\nu_\varepsilon(\chi)|$ is close to $1$ for most $\varepsilon$, although these $2N$ elements do not produce many rich cosets. So one would first have to pass to a suitable subset of $A$. Even then $\nu_\varepsilon\in P_\delta$ requires the control of all $2^{\mathrm{rank}(A)}$ characters in the span of $A$ simultaneously, and characters $\chi$ which depend on $\varepsilon$ are not excluded by the arguments above. Both steps are missing.
```

### F2. Section 6.2: "for them the counting lemma gives a bound for *all* choices of the signs"

**Seriousness:** minor, wording. This is true only in Case II of the proof of Theorem B. In Case I the signs come from an orthogonal matrix, and special signs are needed. If all C\_i' are equal and all signs are +1, then the coefficient at x\_1+x\_2 is

E[φ²] = (1/8)(1 − ((D−1)/(D+1))^D) → (1/8)(1 − e^{−2}) = 0.108….

It does not tend to 0. So the hypothesis of Lemma 4.4 cannot be dropped either.

**Corrected text:**

```tex
for them the counting lemma gives a bound for *all* choices of the signs, if the sets $C_i'$ have no large common pieces (Case II). In Case I the signs are taken from an orthogonal matrix, and a special choice is necessary there: if all $C_i'$ are equal and all signs are $+1$, the coefficient at $x_1+x_2$ tends to $\frac18(1-e^{-2})$ as $D\to\infty$.
```

### F3. Section 7: the test measures are of Bourgain's type, and the text does not say so

**Seriousness:** minor for the mathematics, but it should be corrected before the text is made public. In [2, Section 6], after Proposition 15, Bourgain considers probability measures with densities ∏(1 + ρ(γ\_j⊗φ\_j)), with functions φ\_j formed with finite sets A\_j such that {j}×A\_j lies in Λ. He writes that the estimate of sup|μ̂| "amounts to a combinatorial problem in which the special choice of the sets A\_j plays a role". Lemma 4.1 uses measures of this type. (I read this in a machine-read text in which the formula for φ\_j is illegible. The first note on the problem credits the idea to him, too.)

**Corrected text** (add to the paragraph "Bourgain's results"):

```tex
The measures $\prod_j(1+x_j\phi_j)\,dx$ of Lemma 4.1 are of a type used by Bourgain. After [2, Proposition 15] he considers, for $\Lambda\subset D_1\times D_2$, probability measures with densities $\prod_j(1+\rho(\gamma_j\otimes\varphi_j))$, where $\varphi_j$ is formed with a finite set $A_j\subset D_2$ with $\{j\}\times A_j\subset\Lambda$, and he remarks that the estimate of $\sup|\hat\mu|$ "amounts to a combinatorial problem in which the special choice of the sets $A_j$ plays a role". What is added here: arbitrary fibres $C_i$, the counting lemma for the combinatorial problem, and the treatment of grids.
```

### F4. Sections 5.4 and 7: [2, Proposition 14] has another hypothesis than (S)

**Seriousness:** minor, citation. As printed, Proposition 14 assumes the condition (\*) of [2, Lemma 6] for a small ε, not (S). Lemma 6 gives (\*) only for the parts of a finite partition of Λ. So the quoted theorem is Lemma 6 + Proposition 14 + Drury's theorem.

**Corrected text** for 5.4 (and in the same sense in Section 7):

```tex
This is known (Bourgain [1]; it also follows from [2, Lemma 6 and Proposition 14] and Drury's theorem on unions);
```

### F5. References

**Seriousness:** minor.

* Reference 2 has a published version: *Probability in Banach Spaces V*, Lecture Notes in Math. 1153, Springer 1985, 96–127, doi 10.1007/BFb0074947 (bibliographic data from Crossref; I did not compare it with the preprint).
* The question itself: according to the first note on the problem it is asked in L. Pigno, S. Saeki, *Fourier–Stieltjes transforms which vanish at infinity*, Math. Z. 141 (1975), 83–91, Remark (1) on p. 91. I checked only the bibliographic data. If the author can confirm the place, this is a better source than "attributed to them in [2, Section 6]".

### F6. Section 1, after Theorem B: "Theorem E in the text on layered sets"

**Seriousness:** minor. That text was not given to me, so I could not check the sentence, and a reader cannot identify the text. Give an exact reference (title, version, date), or delete the sentence. If it stays, the last item of Section 2 should read "In this text Theorem B is proved for 𝔽₂-spaces only."

### F7. Section 2, third item: "it gives no information on rich cosets"

**Seriousness:** minor. This is asserted without proof, and the reader is not told whether the remaining class is empty. If it were empty, the problem would be solved for 𝔽₂-spaces. It is not empty. Section 7 of this report has a short complete proof with random sets. Either add this example, or write "it gives no direct information on rich cosets".

### Optional remarks (no correction needed)

* **O1. A closed form.** Each factor 1 + iD^{−1/2}ε\_c c equals (1+1/D)^{1/2} exp(iα ε\_c c) with α = α\_D = arctan(D^{−1/2}). Hence φ\_{C',ε} = ½ sin(α\_D Σ\_c ε\_c c), exactly. So |φ| ≤ ½ is obvious, and Lemma 4.2 gets a proof of a few lines (Section 4.1 below).
* **O2. Drury's theorem is not needed in 5.4.** For finite nonempty A ⊂ Λ one has |A| ≤ Kℓ·rank(A) + |Φ| ≤ (Kℓ+|Φ|)·rank(A). So Λ is a Sidon set by the second inequality in (6.1).
* **O3. Proof of Lemma 4.3 for h = 2.** Before fact (i) is applied, one could say that the set of all n-tuples has n!·|𝓑| ≥ ηD^n elements. Fact (i) is a theorem of P. Erdős (Israel J. Math. 2 (1964), 183–190; I checked only the bibliographic data); a name would help the reader.
* **O4. Case II.** Every bad pair is counted twice, so the expected number of bad pairs is even at most m/8. The printed bound m/4 is correct.

## 3. The check, step by step

### 3.1. Section 4.1

* |1 + iD^{−1/2}ε\_c c|² = 1 + 1/D at every point, so |φ| ≤ κ\_D(1+1/D)^{D/2} = ½. The function (1+1/D)^{D/2} increases from √2 to √e, which gives the bounds for κ\_D.
* (4.1): Im(i^k) = (−1)^{(k−1)/2} for odd k and 0 for even k. The σ(B) are different by independence, so the coefficients can be read off.
* Lemma 4.1: the cosets w\_J+V are different for different J (w\_J = Σ\_{j∈J} w\_j), and ∏\_{j∈J}φ\_j has its spectrum in V. So ν̂(T+w\_J) = E[T∏\_{j∈J}φ\_j], the total mass is 1 and the density is at least 2^{−n}. For J = ∅ the value is E[T], which is 0 for T ≠ 0. All listed special cases follow.

### 3.2. Lemma 4.2

* The r² characters w\_j+c\_l are different, and |p| ≤ 1 by Cauchy–Schwarz and the orthogonality of the columns. The coefficient of ν at w\_j+c\_l is κ\_r r^{−1/2}θ\_{jl}, so ∫p dν = κ\_r.
* |J| = 0 gives 0. |J| = 1 needs r ≥ δ^{−2}. |J| ≥ h\_0 is trivial. For T outside span(c\_l) the coefficient is 0.
* (4.2) is correct, with |E\_l| ≤ 2^{h−1}r^{−1/2} for l ∈ L and E\_l = 1 − u\_l + v\_l for l ∉ L.
* *L ≠ ∅:* 4^{−h}·2^h·2^h r^{−1/2} exp(2^{h+1}) = r^{−1/2} exp(2^{h+1}). With h+1 ≤ h\_0 and r ≥ δ^{−2} exp(2^{h\_0+2}) this is at most δ.
* *L = ∅:* Σ\_l u\_l = 0 because different rows are orthogonal. Then |Σ log E\_l| ≤ 2^h/r + 4^{h+1}/r ≤ 5·4^h/r ≤ 1 and |e^x−1| ≤ 2|x|. The constant 1 cancels because Σ\_τ ∏τ\_j = 0. The result 10·2^h/r is at most δ.

### 3.3. Lemma 4.3

*h ≥ 3.*

* There are at most D^{l\_1} sets B\_1, and l\_1 ≤ |l|/3. For D ≥ 4η^{−2} we get N ≥ 2D^{l\_1}, so the diagonal pairs are at most half of all pairs.
* For B ≠ B' with B\_1 = B\_1' the vector e is not 0. The number of pairs with given e is at most 2^{|e|}D^{l\_2+…+l\_h−|e|/2}N'(e), because B\_1 is determined by the other sets.
* There are at most (q+1)^h vectors e, and |e| ≤ 2qh. This gives η'.
* J = {i} is impossible, because C\_i is independent. So 2 ≤ |J| ≤ h−1, and the induction uses the parameters (|J|, 2q, η', s). This is a finite recursion: D\_0(h,q,η,s) = max(4η^{−2}, max\_{2≤h'\<h} D\_0(h',2q,η',s)).

*h = 2.*

* D > η^{−2} gives l\_1 = l\_2 = n ≤ q. The set P(B) is unique because C\_1 is independent.
* (i): the averaging argument is correct. At least (η/2)D^{n−1} vectors u have d(u) ≥ ηD/2, and C(⌈ηD/2⌉, s\_1) ≥ (η/4)^{s\_1}C(D, s\_1) for large D.
* (ii): the sets are different and of equal size, so for k ≥ 2 no R^i is empty.
* (4.3) and (4.4) are identities in span(C\_1). The P\_t(c) are nonempty and different because their sums c+c\_t⁰ are.
* |Z| ≤ n+2n². The set to be avoided has at most n+4n² < k elements, and each of them lies in at most one R\_t(c). So the choice is possible. The count n = |Z| + Σ|R\_t(c\_t)| ≥ |Z| + n forces Z = ∅ and |R\_t(c\_t)| = 1. Because Z = ∅, every c ∈ S\_1' is allowed as c\_1.
* *Order of the constants:* n ≤ q → k = s+n+4n² → s\_1 (sunflower lemma, sets with at most 2n elements) → D\_2(n,s\_1,η). There is no circularity.
* *Coinciding sets:* a ≠ b are indices. If C\_a = C\_b, the conclusion holds with z = 0 as soon as D ≥ s. In Lemma 4.4 the hypothesis (with z = 0) excludes coinciding sets for D ≥ s.

### 3.4. Lemma 4.4

* *Order of the constants:* δ → h\_0 → q → η = ½δq^{−h\_0} → D\_0(h,q,η,s) for 2 ≤ h < h\_0 → D\_1(δ,s). Nothing depends on n, V, T or the sets.
* (4.5) uses only absolute values of coefficients, so everything holds for all signs.
* *Large |B\_a|:* 1 ≤ 2^{−q}2^{|B\_a|}; all terms are nonnegative; the sum over all families is the coefficient of a product of Riesz products. Hölder with h factors gives 2^{−q} exp(2h + (h−1)h/2) ≤ 2^{−q}e^{2h+h²/2}. For t = 2, D ≥ 4 ensures g ≥ 0. Summing over a gives at most δ/2.
* *All |B\_j| ≤ q:* by Lemma 4.3 and the hypothesis N(l;T) < ηD^{|l|/2} for each of the at most q^h vectors l. The total is at most q^hη ≤ δ/2.

### 3.5. Theorem B

* *Order of the constants:* δ → r → s = 2^r → D → K\_1. There is no circularity, and K\_1 depends on δ only.
* *Case I.* The span of S has at least 2^r elements, so S contains r independent elements. The z\_j lie in V because S and C\_{i\_j} do. The w\_j = x\_{i\_j}+z\_j are independent modulo V, and w\_j+c\_l ∈ A. 1/(2√e) = 0.303 > 1/5.
* *Bad indices.* The probability is at most Σ\_k 2^{k−1}/(K\_1−k+1) ≤ 2^D/(K\_1−D). The case that C\_i contains 0 is included (k = 1).
* *Bad pairs.* C(K\_1,s)·(s−1)·K\_1·(D/K\_1)^{2s} ≤ D^{2s}K\_1^{1−s}. The independence for a ≠ b is used correctly. After the deletion |M| ≥ m/2.
* *Signs.* p is determined by its values at 2^{dim W} points. At each point it has variance |M|, so Hoeffding's inequality with λ² = 2|M| dim W gives at most 2e^{−dim W} per point. Since dim W ≥ log\_2K\_1 ≥ 3, the total is at most 2(2/e)³ = 0.80 < 1. The measure is in P\_δ(G) for every choice of signs, so the signs may be chosen after everything else.
* *Final inequality.* κ\_D|M|/(2|M| dim W)^{1/2} ≥ (1/(2√(2e)))·(1+dim V/|M|)^{−1/2}, and 1/(2√(2e)) = 0.2144 > 1/5.
* *The remark on the factor.* It is correct: x\_1+C\_1 is independent if C\_1 is, and N\_δ(F) ≤ δS(F).

### 3.6. The corollaries and Section 5.4

* **B1.** V = {0} makes no difficulty, since D ≥ 2. Removing Φ costs at most |Φ| elements per coset. Cosets ≠ V do not contain 0. m > ε dim V gives 1+2 dim V/m < 1+2/ε. The iteration is correct; cl\_D(V) is again finite.
* **B2.** The bound S(Λ) ≤ 2k is correct. In the other direction V\_n is finite, dim V\_n ≤ Cm, and the x\_i are independent modulo V\_n ⊂ V.
* **B3.** C\_i ⊂ V\_n for i ≤ n, and one D works for all n. So the upper density is at most ε for this D and every larger one.
* **5.4.** The minimal E' gives |Λ'\_b| > K for every b. The conditional expectation is at least (1−1/ℓ)^{ℓ−1} ≥ 1/e, so the proportion is at least 1/(2e) with probability at least 1/(2e). Hence m ≥ |E'|/(6ℓ) and K/(2e) ≥ K\_1. The letters of A occur in a maximal independent subset, so |A| ≤ Kℓ·rank(A). This is the hypothesis of the Rado–Horn theorem with the integer Kℓ. I compared the quoted statements with [6]: Theorem 4.1 there is the Rado–Horn theorem, and Section 1 states Drury's theorem and the theorem of Malliavin-Brameret and Malliavin. The citations are correct.
* My part uses Lemma 3.1 and (6.1). I derived both again; they are correct.

### 3.7. Section 6.2, first paragraph

It is correct: k ≥ K\_1(δ) would contradict N\_δ(A) ≤ c(δ), and rank(A) ≥ m.

### 3.8. What Sections 1, 2 and 7 say about part B

* *Section 1.* Theorem B and Corollaries B1 to B3 are stated as they are proved. It is true that K\_1 depends on δ only and that nothing but the size of the C\_i is assumed. The last sentence of Section 1 (only one letter x\_i is under control) is correct. For "Theorem E" see F6.
* *Section 2.* The second item is correct. The third item describes the open case correctly; for its last clause see F7.
* *Section 7.* It is true that the theorems of Rado–Horn, Drury and Malliavin-Brameret–Malliavin are not used for Theorem B and Corollaries B1 to B3. For the attributions see F3 to F5. I cannot confirm the claim of novelty; it also depends on the text named in F6.

## 4. Second derivations

### 4.1. Lemma 4.2, by the closed form

Let α = arctan(r^{−1/2}) ≤ r^{−1/2} and S\_j = Σ\_l θ\_{jl}c\_l, so φ\_j = ½ sin(αS\_j). Let |J| = h ≥ 2, T = Σ\_{l∈L}c\_l, and t\_l(τ) = Σ\_{j∈J}τ\_jθ\_{jl} for τ ∈ {−1,1}^J. Then |t\_l| ≤ h, and by the orthogonality of the rows Σ\_l t\_l² = hr for every τ. Writing sin as a difference of exponentials,

ν̂(T+w\_J) = 2^{−h}(2i)^{−h} Σ\_τ (∏τ\_j) ∏\_{l∉L} cos(αt\_l) ∏\_{l∈L} i·sin(αt\_l).

* *L ≠ ∅:* each product is at most αh, so |ν̂| ≤ 2^{−h}h r^{−1/2} ≤ ½r^{−1/2}.
* *L = ∅, r ≥ 8, h⁴ ≤ 8r:* for |x| ≤ 1 we have |log cos x + x²/2| ≤ x⁴/8. So ∏\_l cos(αt\_l) = e^{−α²hr/2}·e^y with |y| ≤ h⁴/(8r) ≤ 1. The first factor does not depend on τ, and Σ\_τ∏τ\_j = 0. Hence |ν̂| ≤ 2^{−h}h⁴/(4r) ≤ 5.1/r.

So ν ∈ P\_δ(G) already for r ≥ max(8, δ^{−2}, 6/δ, h\_0⁴/8). This confirms Lemma 4.2 with room to spare.

### 4.2. Lemma 4.3, without the box theorem and without sunflowers, in a stronger form

**Claim.** For h ≥ 2, q ≥ 1 and η ∈ (0,1] there are D\* and θ\* > 0 such that for D ≥ D\*, 1 ≤ l\_i ≤ q and N(l;T) ≥ ηD^{|l|/2} there are a ≠ b and z with |C\_a∩(z+C\_b)| ≥ θ\*D. (Lemma 4.3 follows with D\_0 = max(D\*, s/θ\*).)

*h = 2.* As in the text, l\_1 = l\_2 = n ≤ q for D > η^{−2}. I give constants for fixed n; at the end take the worst case over n ≤ q. For u ∈ span(C\_1) let supp(u) ⊂ C\_1 be the set with σ(supp u) = u.

1. Let G be the set of all (c\_1,…,c\_n) ∈ C\_2^n with different entries, T+Σc\_t ∈ span(C\_1) and |supp(T+Σc\_t)| = n. Then |G| = n!·N ≥ ηD^n. Take independent uniform elements c\_t⁰, c\_t¹ of C\_2 (t ≤ n). Applying Cauchy–Schwarz n times, all 2^n mixed tuples lie in G with probability at least β = η^{2^n}. Fix c⁰ such that this holds with conditional probability at least β; in particular c⁰ ∈ G. Write c\_t = c\_t¹.
2. Let P⁰ = supp(T+Σc\_t⁰), so |P⁰| = n. Let Y\_t be the set of all c for which c⁰ with c in place t lies in G, and P\_t(c) = supp(c+c\_t⁰) for c ∈ Y\_t. Then |P\_t(c)| ≤ 2n, and P\_t is injective.
3. Put θ = β/(4n³). Let H consist of P⁰ and of all e ∈ C\_1 with P(c\_t ∈ Y\_t, e ∈ P\_t(c\_t)) ≥ θ for some t. Then |H| ≤ M := ⌊n+2n²/θ⌋. Let Q\_t = P\_t(c\_t)∩H and R\_t = P\_t(c\_t)∖H.
4. For t ≠ t' the sets R\_t and R\_{t'} meet with probability at most 2nθ; over all pairs this is at most n³θ = β/4. By injectivity R\_t = ∅ has probability at most 2^M/D; over all t this is at most β/4 if D ≥ 4n2^M/β.
5. So with probability at least β/2 all mixed tuples lie in G and the R\_t are nonempty and pairwise disjoint. Then supp(T+Σc\_t) = Z ⊔ R\_1 ⊔ … ⊔ R\_n with Z = P⁰△Q\_1△…△Q\_n ⊂ H. Therefore n = |Z|+Σ|R\_t| ≥ n, and |R\_t| = 1 for all t.
6. Hence at least βD/2 elements c ∈ Y\_1 have |P\_1(c)∖H| = 1. For at least 2^{−M−1}βD of them the set P\_1(c)∩H is the same set Q. For these c the element c + c\_1⁰ + σ(Q) lies in C\_1. So |C\_1∩(z+C\_2)| ≥ 2^{−M−1}βD with z = c\_1⁰+σ(Q).

*h ≥ 3.* The induction of the text works without change, with θ\*(h,q,η) = min\_{2≤h'\<h} θ\*(h',2q,η'). ∎

### 4.3. The first half of the proof of Lemma 4.4

Let G\_a = Σ\_{B⊂C\_a', |B|>q} D^{−|B|/2}σ(B). Then ‖G\_a‖\_2² = Σ\_{k>q} C(D,k)D^{−k} ≤ e/(q+1)!. The families with |B\_a| > q contribute at most E[T·G\_a·∏\_{j≠a}g\_{j,1}] ≤ ‖G\_a‖\_2·∏\_{j≠a}‖g\_{j,1}‖\_{L^{2(h−1)}} ≤ (e/(q+1)!)^{1/2}·e^{(h−1)²}. This tends to 0 for fixed h as q → ∞, so it can replace the Hölder estimate of the text. Together with 4.2 this is an independent proof of Lemma 4.4.

## 5. Attempts to break the statements; numerical tests

Numerical results are evidence, not proof. The scripts (Python with numpy) are in `checks/finite-form-b/`.

* `t1`: (4.1) and Lemma 4.1 in exact integer arithmetic (D = 4), 60 random configurations. All coefficients and bounds agree.
* `t2`, `t8`: Lemma 4.2. Full transforms for r = 2, 4, 8; formula (4.2) for r up to 2^20; the closed form and the two bounds of Section 4.1. The coefficients with |J| ≥ 2 are of order 1/r, far below the bounds in the text.
* `t3`: small cases of Theorem B (dim V + m ≤ 20), with random, equal and translated C\_i', and with random or orthogonal signs. The quotient ∫p dν/‖p‖\_∞ was in all these cases above the bound of the theorem. Examples: 0.20 against 0.116 for dim V = m = 10, D = 8; 0.093 against 0.046 for dim V = 18, m = 2, D = 18.
* `t3`, `t6`: equal sets, and translated sets a\_i+z, with all signs +1. The largest coefficient with |J| = 2 stays at 0.108; this is the example of F2. For equal sets with dim V = m = D = 8 and all signs +1 the quotient is 0.110, below the bound 0.116. This is no contradiction, because the theorem chooses the signs; it shows again that the choice matters.
* `t6`, `t9`: Lemma 4.4 for h = 2 and 3 with structured independent sets that have many relations but no large common translates: {a\_i+a\_{i+1}}, {a\_1+…+a\_i}, {a\_i+a\_{i+1}+a\_{i+2}}, random bases. For all of them the sign-free bound (4.5) decreases as D grows from 6 to 18, as the lemma predicts.
* `t5`: the Cauchy–Schwarz inequality of Lemma 4.3 in 22736 cases, and the identities (4.3), (4.4) in 7735 cases. No exception.
* `t4`, `t7`: the two exact formulas in F1, against direct computation.

I also looked for trouble in these places and found none: sets C\_i containing 0; C\_i = C\_j; m < s (then Case II holds automatically); V = {0} in B1; Φ meeting the rich cosets; δ close to 1 (h\_0 = 2, no counting needed); cosets of V that contain 0.

## 6. What I could not check

* Bourgain [1]: not openly available to me. [2]: the file on the IHES server could not be opened. I read Section 6 of [2] only in the machine-read text of a search index, where many formulas are illegible.
* The text on layered sets with its Theorem E (F6).
* Pigno–Saeki, Math. Z. 141 (1975): only bibliographic data.
* Sections 0, 3 and 6.1 belong to the other auditor. I checked from them only what my part uses (Lemma 3.1 and (6.1)).

## 7. The remaining class of Section 2 is not empty (for F7, optional)

**Claim.** In the dual of the Cantor group there is a set Λ ∌ 0 with S(Λ) = ∞ that satisfies the conclusion of Corollary B1. (Nothing is claimed about (S) for this set.)

*One block.* Let k ≥ 1, N = kn, and let A\_k consist of N independent uniform random vectors in 𝔽₂^n. For large n the following two statements hold with probability close to 1.

* (a) |A\_k∩W| < 2 dim W for all subspaces W with 1 ≤ dim W ≤ n/2, and the N vectors are different and not 0. Indeed, the probability that some 2d of the vectors have rank at most d is at most (4N²2^{−n/2})^d for d ≤ n/2.
* (b) If m independent cosets ≠ V of a subspace V contain at least D elements of A\_k each, then m < n/D + log\_2(2N). Indeed, there is then a linear map π onto 𝔽₂^m such that at least D of the vectors are mapped to each unit vector e\_i. The expected number of such π is at most 2^{mn}N^{mD}2^{−m²D} ≤ 2^{−mD} if m ≥ n/D + log\_2(2N), and the sum over all these m and D tends to 0.

Fix n = n\_k such that (a) and (b) hold and D\_k := n\_k/log\_2(2kn\_k) ≥ 8k. Let D ≥ 8, and let m independent cosets ≠ V contain at least D elements of A\_k each. Take D elements in each of them. Let W be the span of all these elements and V' ⊂ V the span of the differences inside the cosets, so dim W = m + dim V'.

* If dim W ≤ n\_k/2, then mD < 2(m + dim V') by (a), so m ≤ (4/D) dim V'.
* If dim W > n\_k/2, then m < n\_k(1/D + 1/D\_k) ≤ n\_k/4 by (b), so dim V' > n\_k/4 and m ≤ 4(1/D + 1/D\_k) dim V'.

For D > |A\_k| there is no such coset. So m ≤ ε(D) dim V for all k, all V and all D ≥ 8, with ε(D) = 4/D + 4·sup{1/D\_k : |A\_k| ≥ D}. This tends to 0 as D → ∞, because each block is finite and D\_k → ∞.

*The union.* Let Λ = ⋃\_k A\_k ⊂ ⊕\_k 𝔽₂^{n\_k}. Let x\_1+V, …, x\_m+V be independent cosets ≠ V of a finite subspace V. Let B\_i ⊂ Λ∩(x\_i+V) with |B\_i| = D, and D' = ⌈√D⌉ ≥ 8. Let W\_k be the span of ⋃\_i(B\_i∩A\_k). Then Σ\_k dim W\_k ≤ m + dim V.

* For given k, the number of i with |B\_i∩A\_k| ≥ D' is at most ε(D') dim W\_k. This is the result for one block, applied to the subspace V∩W\_k: each B\_i∩A\_k lies in one coset of it, and these cosets are independent, because the x\_i are independent modulo V.
* Every other B\_i meets at least D/D' blocks. For given k at most dim W\_k of the B\_i meet A\_k, because elements from different B\_i are independent modulo V. So there are at most (D'/D) Σ\_k dim W\_k such i.

With ϑ = ε(D') + D'/D this gives m ≤ ϑ(m + dim V), so m ≤ (ϑ/(1−ϑ)) dim V, and ϑ → 0 as D → ∞. Finally |A\_k| = kn\_k ≥ k·rank(A\_k), so S(Λ) = ∞ by the first inequality in (6.1). ∎
