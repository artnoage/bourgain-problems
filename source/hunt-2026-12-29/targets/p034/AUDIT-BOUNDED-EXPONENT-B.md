*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the texts. No human has checked it. The object is the audited version of `NOTE-BOUNDED-EXPONENT.md` (the note) and of `NOTE-BOUNDED-EXPONENT-2.md` (the supplement): Section 3 of the note and Sections 2 and 3 of the supplement. Its verdict on this part is VALID: no gap and no hidden assumption. The remarks R1 to R3 concern wording; they are carried out in the published versions. Section 4 contains a second proof of Lemma 3.3 of the note. The addendum is on version 2 of the supplement, which the published supplement follows: all changes in statements and proofs are right, and the proof is valid in version 2. Its remarks W1 and W3 and the remark on the order of two definitions are carried out in the published texts; the sentence to which W2 refers is left out there. sha256 of the original report: eafa07677f18cd0d79a08fe1d13905fdbff9c0bfca95ecb76e18d354512bc5d3.*

# Audit B of `NOTE-BOUNDED-EXPONENT.md` and its supplement (many relations): Section 3 of [M], Sections 2 and 3 of [S]

* **Object:** the audited versions of [M] = `NOTE-BOUNDED-EXPONENT.md` (45859 bytes, sha256 `fbd64c766b391fed31c0d4226f71329fcd08ddb77e912b11b1c71a6fca648f2f`) and [S] = `NOTE-BOUNDED-EXPONENT-2.md` (21950 bytes, sha256 `26d9d6d7a7c7038d6f1cedf123635edcf373493f9b176f141b7bb519733e6442`). Both hashes were checked at the start and again before this report was written.
* **Part B:** Section 3 of [M] (proof of Theorem 3), Sections 2 and 3 of [S] (Lemmas 2, 3 and 4).
* **Independence:** the auditor is an AI agent that had no part in writing the texts. I read no other audit and no report of other agents. I opened the author's test programs only after my own derivation and my main tests.

Formulas are in plain Unicode. ā is the image of a in the layer, span is taken there. Corrected texts are in the TeX of the object.

## 1. Verdict

**The part as a whole: VALID.**

I derived every line again and found no gap, no constant that is used before it is chosen, and no hidden assumption. The constants c and C of Theorem 3 depend only on N and ρ. There are three small remarks on wording (Section 2). They change no statement and no step of a proof.

| Item | Verdict |
|---|---|
| [M] 3.1: chain of subgroups, (i) to (iv), (3.1), (3.2) | VALID |
| [M] Lemma 3.1 | VALID |
| [M] Lemma 3.2 | VALID |
| [M] choice of the layer, (3.4) to (3.6) | VALID |
| [M] Lemma 3.3 | VALID |
| [M] 3.4: letters, choice of u, S, Y, k\_l; end of the proof | VALID |
| **[M] Theorem 3** | **VALID** |
| [S] Lemma 2 (selection of one prime layer) | VALID |
| [S] Lemma 3 | VALID |
| [S] Lemma 4, with (3.2), (3.3), (3.4) | VALID |

## 2. Findings

None of them concerns the correctness.

**R1. [M], Section 3, first paragraph (wording).** The text notes "s < 1 and K ≥ 1". This is enough for s²d/(2K) ≤ ρd/2. But three later places need more: the probability 2s/K ≤ 1 in the definition of S^a, the hypothesis t ∈ [0,½]^A of Lemma 3.1 at the points t^{j,θ}, and [2s,4s] ⊂ [0,K] in 3.3 and 3.4. All three are true, because s ≤ 1/(64 log 2) < 1/44. Suggested text:

```tex
Note that $4s<1$ and $K\ge1$.
```

**R2. [S], Lemma 4 (wording).** K₁ is claimed to exist but is never named. The proof assumes K ≥ 2s and HK ≥ 2. Both hold as soon as K ≥ 1. Suggested text for the first two sentences of the proof:

```tex
Let $H=16\,\rho^{-1}\log p$ and $K_1=1$. Since $2s\le1/(4\log2)<1$ and $H\ge16\log2>2$, the assumption $K\ge K_1$ gives $K\ge2s$ and $HK\ge2$.
```

**R3. [S], references (editorial).** The audited version of [S] cites three texts under names that a reader of the folder cannot open. If [S] is published, [D] should become [M], and the other two references should be removed or replaced.

## 3. The check, point by point

### (a) 3.1, the chain

* *The maximum exists.* W is finite, and p\_jW\_{j−1} itself is admissible.
* *(ii).* A subgroup U with W\_j ⊂ U ⊂ W\_{j−1} is admissible. The difference of the two values gives |A∩U| − |A∩W\_j| ≤ 4ΩK log|U/W\_j|.
* *(iii).* Compare with p\_jW\_{j−1}, whose value is ≥ 0, and use (1.1) for W\_j.
* *(iv).* Multiplication by the next prime maps W\_{j+i} onto the subgroup that is the lower bound for W\_{j+i+1}, and q\_iW\_j onto q\_{i+1}W\_j. So the old quotient does not grow, and each step adds at most log|W\_j|/(4Ω). The sequence of primes has period Ω, so any Ω consecutive primes have the product N, with the right multiplicities, and NW\_j = {0}.
* *Number of steps.* log|W\_{kΩ}| ≤ 4^{−k}d, so J is finite. J depends on d, but the proof uses only Σh\_j ≤ (4/3)Ωd.
* *Density in every layer.* (3.5) follows from (ii) and log p\_j ≤ log N. It counts the elements b and not their images, so elements with the same image are included. Layers with W\_j = W\_{j−1} are empty and do no harm.

### (b) Lemma 3.1

* R(t) = Σ\_S π(S)w(S), where w(S) = Σ 2^{−|n|} over all n ∈ {−1,0,1}^S with Σn\_b b = 0. So w(S) ≥ 1 and all coefficients are nonnegative, for elements of every order. If 2b = 0, both signs count, with weight ½ each, and this is correct because Re b = b. Nothing changes if a and −a are both in A.
* w(S∪{a}) − w(S) lies in [0, w(S)]. It is 0 if a ∉ ⟨S⟩, because then also −a ∉ ⟨S⟩.
* The conditional probability of b ∈ S is at most 2t\_b/(1+t\_b) ≤ 2t\_b ≤ 1 for every value of S∖{b}, hence also after averaging. So the decision "one element after the other" gives the domination. The event a ∈ ⟨S⟩ is increasing.

### (c) Lemma 3.2 and the choice of the layer

* t^{j,0} = t^{j+1,1}, since both are s/K on A∩W\_j and 0 elsewhere. t^{J,0} = 0, because 0 ∉ A. So the telescoping is exact.
* Elements of W\_j vanish modulo W\_j. So a ∈ ⟨S⟩ implies ā ∈ span(S∩A\_j), and the inner layers have no influence on E\_j.
* ρKd/(2s) = 32Ω log N·ρKd, while ρKΣh\_j ≤ (4/3)Ω·ρKd, and 32 log 2 = 22.2 > 4/3. So some layer has E\_j > ρKh\_j. It is not empty, hence D ≥ log 2.

### (d) Lemma 3.3

* {u : ā ∉ V\_u(a)} is an initial interval of [0,K]. On it g\_u(a) does not decrease, by the exchange property. V\_u(a) is continuous from the right. So I is empty or an interval with a smallest element σ.
* For a fixed set R₀ the event {I ≠ ∅, R = R₀} is an event for the times in R₀ alone, intersected with {T\_b > σ₀ for all other b}. So under this condition the other times are independent and uniform on (σ₀,K]. This is the delicate point, and it is correct.
* The element a itself is counted: |E′|+1 = g\_σ(a). This fits the mean (K−σ)/(k+1) of the minimum of k uniform points. The case E′ = ∅ is included.
* Section 4 below has a second derivation without any conditioning.

### (e) Section 3.4

* *Letters.* The l̄ (l ∈ L) are independent modulo span B, and V\_u(l) = span B + (the other letters). So the number of words that contain l is g\_u(l).
* *Choice of u.* The integral of E|L^H| over [2s,4s] is at most (4s/K)|E|/H ≤ 4sD/H, and the interval has length 2s. So some u has E|L^H| ≤ 2D/H.
* *Choice of S, for this u.* n₂ counts all words without a letter from L′, also those without letters. They lie in span(B∪L^H), so n₂ ≤ 4ΩK log N·(|B|+|L^H|). With E|B| = (u/K)ψ(u) this gives E n₂ ≤ ψ/4 + ρKD/4 ≤ ψ/2, and E n₁ ≥ ψ. All three numbers belong to the same S.
* *Long words.* The sum of |L\_b∩L′| is at most HK dim Q ≤ 2HKD. So at most ρKD/4 words have more than r letters from L′.
* *Exactly one letter.* For 1 ≤ i ≤ r the probability is (i/r)(1−1/r)^{i−1} ≥ 1/(er).
* *Pigeonhole.* The loss is 1/(p−1), and N/(p−1) ≥ 1. So Σ|A\_l³| ≥ 4cKD.
* *Conclusion.* The small l contribute at most 2cKD, and every |A\_l³| is at most HK. So m ≥ 2cD/H = D/C. Since V ⊂ W\_{j−1}, log|V| ≤ D ≤ Cm. Since D > 0, m ≥ 1.
* *The x\_l.* If Σn\_l x\_l ∈ V, then p divides every n\_l k\_l, so n\_l = 0. In particular the x\_l are distinct, even modulo V.
* *Order of the choices.* H, r, c, C depend on N and ρ. Then come the layer j, then u, then S, then Y, then the k\_l. Nothing is circular.

### (g) [S], Sections 2 and 3

* *Lemma 2.* p\_iW^{(i−1)} ⊂ W\_i + T\_{i−1} = V\_i. The maximality of V⁺ gives (b), and the comparison with V\_i gives log|V⁺/V\_i| ≤ d/M\_N. In the first alternative |A∩(W′∖V)| ≥ 2^{−i}Kd > 0, so V ≠ W′. In the second alternative l ≤ d/(M\_N log 2), and the l elements y\_i have orders dividing N, so log|T\_i| grows by at most l log N ≤ (log₂N/M\_N)d. Moreover W\_i + T\_i = V⁺. After e steps |A∩T\_e| ≥ 2^{−e}Kd, but (2.1) gives at most 2^{−e−1}Kd. This is a contradiction, since Kd > 0.
* *Lemma 3.* The same comparison as in [M], for one layer and equal parameters. It uses S in place of S∖{a}, which is weaker and sufficient.
* *Lemma 4, (3.3).* At most one b absorbs a, namely the b at whose time a enters R\_u. τ\_b is independent of the other times, so conditioning on it is allowed. If a ∉ R\_u, every b ≠ a that is counted in D\_a(u) lies outside S\_u and satisfies the absorption condition. Elements with the same image are included. HK ≥ 2 gives the factor 2.
* *Lemma 4, constants.* 2s log p ≤ ¼ and 4 log p/H = ρ/4 give (iii). k ≥ 8sH/ρ gives (iv). In (v), E c₁K|S| ≤ ρ₁|A|, so one realisation of S and X₀ serves both terms. c = min(ρ₁η/H, c₁/(p−1)) depends only on p, η, ρ, s.
* In Section 4 of [S] the lemmas are applied with their hypotheses satisfied: s\_\* = 1/(8 log N) ≤ 1/(8 log p), and (4.2) gives (b) and (c) with K′ = M\_N K.

## 4. Second derivation of Lemma 3.3 (and of (3.3) in [S])

I regard this as the most critical step, because the proof conditions on a random set and on random times. The following proof avoids this.

**Claim.** ∫₀^K E[ g\_u(a)·1{ā ∉ V\_u(a)} ] du ≤ K. Hence the expected length of I is at most K/(HK) = 1/H.

*Proof.* Let n = |E|. For a set R of k elements of E∖{a},

∫₀^K P({b ≠ a : T\_b ≤ u} = R) du = K·∫₀¹ v^k(1−v)^{n−1−k} dv = K·k!(n−1−k)!/n!.

This is K times the probability that R is the set of predecessors of a in a random ordering of E. Call an ordering π good if ā ∉ span R, where R = R(π) is the set of predecessors of a. Let Cl(π) be the set of all b ∈ E with b̄ ∈ (span R + F\_pā)∖span R. It contains a, and |Cl(π)| is the value of g. So the left side of the claim is (K/n!)·Σ|Cl(π)|, summed over the good π.

For good π and b ∈ Cl(π) let π^b be the ordering in which a and b are interchanged. Elements of Cl(π) are not in R, so b = a or b comes after a. In π^b the first k places are occupied by R, and the next one by b. By the exchange property ā ∈ span(R∪{b}), while ā ∉ span R. So b is the element of π^b at whose place ā enters the span. Thus b, and then π, is determined by π^b. The map (π,b) ↦ π^b is injective, and Σ|Cl(π)| ≤ n!. ∎

The same proof gives (3.3) of [S] with 1/H in place of 2/H. The bound is sharp: if all b̄ are parallel, the integral is exactly K. The proof uses only the exchange property, and this fails in Z₄ (2 ∈ ⟨1⟩, 1 ∉ ⟨2⟩), as Section 7 of [M] says.

## 5. Theorem 3 on examples (point f)

The constants are H = 32Ω(N) log N/ρ, r = ⌈8H/ρ⌉, c = ρ/(16erN), C = H/(2c). So they depend on N and ρ only. Since X\_A ≤ d, the hypothesis F\_A(s₀) ≥ ρd forces ρ ≤ s₀ < 1/44. For K ≤ 1/c the conclusion is trivial (V = {0}, m = 1), and for N = 2 and such ρ always c < 10⁻⁹. So small examples can test only the intermediate inequalities.

* **Two levels**, A = {x\_i+v : i ≤ m, v ∈ V}, |V| = 2^q. Exactly, F\_A(s) = log(1 − 2^{−q} + 2^{−q} cosh(s(1+q/m) log 2)^m). For m = 10⁶, q = 60: ρ = 1.2·10⁻⁴, K = 1.7·10¹⁸, cK = 169. The hypotheses hold, the conclusion is not trivial, and it is true with an 8-dimensional subspace of V.
* **Random subset of F₂ⁿ.** E exp F\_A(s) ≤ 2^{−n}e^{sd} + e^{s²d/(2K)}. So F\_A(s₀) is far below ρd and the hypothesis fails, as it must. In a simulation (n = 150, K = 40, s = 1/(16 log 2)) there are no relations up to u = 1, while the window [2s,4s] is [0.18, 0.36].
* **Nonzero elements of a subgroup of order Q.** F\_A(s) ≤ Q^{s−1}. For fixed ρ the hypothesis fails for large Q.
* **Z₄ⁿ, all elements of order 2.** W has exponent 2 and 2W = {0}. By (1.1) W₁ = {0}, so there is one layer, as for F₂ⁿ.
* **Z₄ⁿ, no element of order 2.** In Z₄⁸ let A be a full coset x₁+2Γ and 224 scattered elements (K = 43.3). With the literal constant 4Ω the unique maximiser among all 417199 candidates is W₁ = ⟨x₁⟩+2Γ, which is larger than 2Γ. The images in the second layer have multiplicity 2. The statements (ii) to (iv) hold, and Lemma 3.2 holds for all ten values of s tested between s₀ and K/2 (E\_j by Monte Carlo). I checked (1.1) here only for the subgroups that contain 2Γ.

## 6. Tests

The programs are mine; `b1` to `b6` were written before I opened the author's. They found no contradiction. They are not part of the proof.

| What | Extent |
|---|---|
| 3.1 and [S] Lemma 2, literal constants, all subgroups of 24 groups of order up to 36 | 2715 sets with (1.1), N = exponent and N = twice the exponent, random order of the primes |
| The same with free constants, so that W\_j ≠ p\_jW\_{j−1} often occurs | 287100 steps, 161571 of this kind |
| (3.3), Lemma 3.1, domination: exact | 1517 cases; 32718 increasing events |
| Lemma 3.2 for arbitrary chains; [S] Lemma 3 | 768 and 960 cases |
| Lemma 3.3 for all thresholds; [S] (3.3): exact | 2164 and 520 cases; the bound of Lemma 3.3 is attained |
| 3.4: all S, all thresholds HK, all Y, for small families over F₂, F₃, F₅ with repeated images: exact | 91 families, 315359 sets Y |
| Constants of [M] 3.2, 3.4 and of [S] Lemmas 2, 4, 50 digits | all N < 400, 2786 pairs (N,ρ) |

*Simulation of the whole percolation step* on seven planted examples with 6750 to 28800 elements in dimension 253 to 1211: two-level sets, grids {x\_i + c·y\_j} over F₂, F₃, F₅, triple sums, and a grid in which every image occurs four times. I used the formulas of the text for s, H and r, with 4Ω log N replaced by the density constant λ of the example. For the restriction I took the smallest r for which at most ρKD/4 words are too long, because the r of the formula is too large for sets of this size. Words with more than ten letters occur. With a smaller H up to 8 heavy letters occur on average. The structural statements were confirmed by separate linear algebra on samples of the letters and cosets. The number m was between 4 and 261; for sets of this size the proof guarantees only m ≥ 1.

I also ran the author's four programs for Section 3 with new seeds. No assertion failed.

## 7. Limits of this audit

* I read the rest of [M] and [S] once, and in one pass I also derived Section 2, Lemma 4.1 and Section 5 of [M] and Sections 1 and 4 of [S]. I noticed no error. This is not an audit of these parts.
* I did not check the proofs of Facts 1, 2 and 3. I only compared Fact 2 with Corollary E1 in an earlier version of `NOTE-LAYERED-SETS.md`. The statements agree, and the conclusion of Theorem 3 has exactly the form that Fact 2 needs.
* I used no outside literature and cite none.

The programs are in the folder `checks/bounded-exponent-b/`.

## Addendum: version 2 of the supplement

**Object.** Version 2 of [S] (22818 bytes, sha256 `df917b2bfaca99e7ca3a40c8673b7bc5a693b02d789d374a695f5ed33dadf324`), compared with version 1 of the supplement, the audited one (sha256 `26d9d6d7…`). [S] quotes the note, in an earlier version, under the name [D]. The texts differ in 13 places. I checked every one. Most of them are in Sections 1 and 4, which were not in my part, so I derived Section 1 (after Fact 0) and Section 4 again line by line.

**Verdict: all changes in statements and proofs are right, and the proof is VALID in version 2.** Two sentences outside the proofs need a small correction (W1, W2). Of my report only R3, on names that a reader cannot find, is still open.

### The five points in question

**(1.2) and the Lipschitz remark: right.** The first inequality is (0.1) for ν\_(M) ∈ P\_δ(Ŵ), the second is D ≥ 0. Both hold for every fixed M. In the norm Σ|M\_a| the left term has Lipschitz constant N\_δ(A) ≤ 1. The right term has constant 1, because 𝒱 is a maximum of functions with constant 1 and M ↦ M^ζ is an isometry. So both terms are continuous and integrable, and the middle term is never integrated. Every M^ζ has the distribution of M, so the right term has the mean E𝒱(M) ≥ ¼κ²d\_Z. Together with E‖p\_M‖\_∞ ≤ (7/2)κ√(d\_Z log|W|) this gives the constant 1/14.

**Lemma 4 with K ≥ 1: right.** The proof used K₁ only for K ≥ 2s and HK ≥ 2. Now 2s ≤ 1/(4 log 2) < 0.37 and H ≥ 16 log 2 > 11, and c does not depend on K. Since s < 1 ≤ K, hypothesis (d) makes sense. A second argument confirms that small K do no harm:

* For K ≤ 1/c the conclusion is trivial. Take V′ = V and for {x\_j} a maximal subset of A that is independent modulo V. By (b) and (c), m log p ≥ |A|/K ≥ η log|W|, and c ≤ η/log p, so m ≥ c log|W|. Every coset x\_j + V contains x\_j, and 1 ≥ cK.
* For K > 1/c we have K > H > 11 anyway.

**The explicit C: right and not circular.** N determines e, M\_N, η, κ, c\_\*, s\_\*. Then Λ and c\_\* give δ and Φ. Then come ε₁, ρ\_\*, c, L, K(Λ,L), C, and only after that A₀, K, K′. From K > C we get K′ = M\_N K > M\_N C = max(M\_N, s\_\*²/ε₁, K(Λ,L)/c), and M\_N ≥ 4. This gives everything that is used:

* K′ ≥ 1 ≥ 2s\_\*, so s′ ≤ s\_\*/2 ≤ K′/2 (Lemma 3), and Lemma 4 applies;
* s′²/(2K′) ≤ ε₁/2;
* cK′ ≥ K(Λ,L) (Fact 2);
* C ≥ 1 (Lemma 4.1).

The last term in C is in fact always the largest, because ρ\_\*s\_\* = ε₁, c < ρ\_\*²η and K(Λ,L) ≥ 1. Also c < 1. So L = 2/c and C = K(Λ,2/c)/(cM\_N); the text need not say this. L should be defined before K(Λ,L) is mentioned.

**"Of [D] it uses only Sections 2.1 to 2.5, Facts 1 and 2 and Lemma 4.1": right as a list of what is used directly, but incomplete.** The proof of Lemma 4.1 in [D] uses Fact 3 (Rider's theorem). So the second proof depends on Fact 3 too, and the text never mentions it. Also, (0.1) uses a statement from Section 0 of [D]. See W1. It is true that Theorem 3 of [D] is not used, and that the result is a second proof of Theorem 1.

**The remark on Proposition 3.1 of another text, which is not public: right.** Its hypothesis is stronger, since 4δ^{−4} log N ≥ 4 log 2 > 1 gives N^{−8/δ⁴} < e^{−L\_δ}. Its proof also gives e^{−L\_δ}: by (3.4) and (3.9) there, D⁺y ≤ L\_δ(y + F(3κ²)/(4d)), so y(1) ≤ F(3κ²)(e^{L\_δ} − 1)/(4d) ≤ κ²/4. One only has to keep L\_δ in Step 5 instead of the larger α.

Version 1 was inexact in the last two points ("the step Theorem 2 and Theorem 3 of [D] imply Theorem 1"; "proved in this form"). My report did not mention this. No proof was affected.

### The other changes: right

* *After Fact 0, "d enters only through K = |I|/d".* Sections 2.1 to 2.5 of [D] use d only through X(0) = d and |A| = Kd, up to the bound for E V(M(1)). That e^d is the order of G is needed only afterwards, for the norm.
* *Lemma 2.* The set is not empty, so V⁺ ≠ W^{(i−1)}, which the lemma needs. The cases l = 0 and V⁺ = W^{(i−1)} are covered. In the second one the first alternative fails, because A ∩ W^{(i−1)} ≠ ∅.
* *Lemma 4 (ii).* If a ∉ R\_u, then a is counted in D\_a(u); otherwise D\_a(u) = 0.
* *(4.2).* A′∩Y = A∩(Y∖V) for V ⊂ Y ⊂ W′, and 2^{−e}K = ηK′.
* *End of the proof of Proposition 1, and "By the choice of C".* These only follow from the changes above.

### What is still open

From my report:

* **R1** concerns [M], not this text.
* **R2** is carried out; K₁ no longer occurs.
* **R3** is open (editorial). The text still cites [D] and three more texts under names that a reader cannot find. For publication, [D] can be replaced by [M] without changing a number. I compared the two: the parts that are used have the same numbers in both and, apart from added explanations in [M], the same content. The other three references should be removed.

New, all on wording:

**W1 (Purpose, last sentence; recommended).**

```tex
Of [D] it uses only the conventions of Section 0, Sections 2.1 to 2.5 (Fact 0 below), Facts 1 and 2, and Lemma 4.1, whose proof uses Fact 3 (Rider's theorem); Theorem 3 of [D] is not used.
```

**W2 (header).** One sentence of the header, on an earlier check of the text by another agent, is not exact in a small point.

**W3 (after Fact 0; optional).** The old sentence says that the proof uses that d is the logarithm of the order of G; the new one says that this is not needed. Suggested text for both:

```tex
uses only that the $a\in A$ are nontrivial characters of a finite group $G$ whose dual group has exponent dividing $N$, and that $K=|A|/d$. It is not used that they are distinct, that they generate the dual group, or that $d$ is the logarithm of the order of $G$.
```

### Tests and limits

Three new programs, `b11_v2_constants.py`, `b12_v2_eq12.py` and `b13_v2_gronwall.py`, found no failure:

* the constants of Section 4 and of Lemma 4 for all N ≤ 400, with K′ just above M\_N C (7980 cases, 60 digits);
* (1.2), ν\_(M) ∈ P\_δ(Ŵ) and both Lipschitz bounds for 15 pairs V ⊂ W with V ≠ {0} (720 cases; a coefficient reaches the bound δ in 157 of them);
* the bound for y(1) in the remark on Proposition 3.1 (216 cases).

Facts 1 to 3 are still only quoted. I opened the report on the earlier check only after my own check, to verify the header.
