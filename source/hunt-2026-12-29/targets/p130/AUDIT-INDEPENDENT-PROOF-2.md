*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version of `INDEPENDENT-PROOF.md`, Section 4 and Appendix A; the other sections were given to another auditor. Its corrections T1 to T5 are carried out in `INDEPENDENT-PROOF.md` (T2 with ⟨j⟩ in place of |j|, as in the first report), S1 and S2 on the sheet of P130 in shorter words, together with the same corrections of the first report. The programs are in `checks/independent-proof-audit-2`. sha256 of the original report: 94e7065c44b3769233eb5ca669a7b8eb960fa26629b33f1203c3eac054c69870.*

# Outside audit of the second proof of P130 (lattice systems), part 2: Section 4 (Proposition 4.2) and Appendix A

Audit by an AI agent, 31 December 2026. The auditor had no part in the text and saw no other report on it.

**Object.** `INDEPENDENT-PROOF.md`, 89358 bytes, sha256 95de5f810a007f6e227995cb2fcb774319215baf3ef395ee9839288a4878f89f (the public copy at commit 527d7431 has the same hash), and the sheet of P130 (`problem.tex`), sha256 964c590ec57b563bf6c40dd4d2f4962be4f1c335698a5031e44bb9375bdbf38a.

**My part.** Section 4 and Appendix A, line by line, with what they use from Sections 1 to 3. I also read Sections 0 to 3, 5, 6 completely, for the interface; they belong to another auditor.

**First proof.** I opened `RESULT.md` only after I had formed my opinion on Section 4 and Appendix A, and only to compare the statements. (A text search there also showed me the short proof of its Corollary 1; supplement (b) in Section 8 below is the same argument.)

## 1. Verdict

| item | verdict |
|---|---|
| Definition 4.1; trees of Section 2 give hierarchies | VALID |
| 4.1: (4.2), k-trees, (4.3) | VALID |
| 4.2: blocks, near and far, (4.4) | VALID |
| Lemma 4.3, (4.5), (4.6) | VALID |
| 4.4: serious sets, (4.7), (4.8), nested or disjoint | VALID |
| 4.5: crowded sets, (4.9) | VALID |
| Lemma 4.4, (4.10) to (4.14) | VALID |
| 4.7: Proposition 4.2 | VALID |
| Proposition A.1 | VALID |
| Corollary A.2 | VALID |
| **Section 4 and Appendix A as a whole** | **VALID** |

I found no error and no gap in my part. In the other sections, which I read once completely and tested at some points, I found none either; my verdict does not cover them.

The one point that needs action is not in the proofs. It is the comparison with the sheet: Theorem 1 of the text is slightly weaker than Theorem 1 of the sheet for r = 1 (Section 2 below). Two short supplements close the difference. They are given in Section 8 as exact text, with proofs, and I checked them. As a second proof of *the sheet's* Theorem 1 (r = 1) the text is therefore: VALID WITH MINOR FIXES.

## 2. What has a second proof, and what does not

Theorem 1 of the text: d ≥ 1, finite range R, degrees between 4 and D, M > d, no gauge invariance, v<sub>j</sub> independent and uniform on [0,1]. For ε ≤ ε<sub>0</sub>(d,R,D,M), uniformly in the couplings, there is with probability ≥ 1−Cε<sup>κ</sup>, κ = min{1/20, (M−d)/10}, a continuous injective K: 𝕋<sup>J</sup> → ℂ<sup>J</sup> with linear flow, rationally independent ω, |ω<sub>j</sub>−v<sub>j</sub>| ≤ Cε⟨j⟩<sup>−M</sup> and |z<sub>j</sub>|² = ⟨j⟩<sup>−M</sup>(1+O(ε<sup>1/2</sup>)) uniformly in j. The text allows every norm on ℤ<sup>d</sup> with |j| ≥ 1 for j ≠ 0, so the maximum norm of `RESULT.md` is included.

| part of the first proof / of the sheet | second proof? |
|---|---|
| Sheet, Theorem 1, first statement, r = 1, M ≥ d+1/10 | yes, completely (frequencies and amplitudes even with better errors) |
| the same for d < M < d+1/10 | yes, but with probability 1−Cε<sup>(M−d)/10</sup> in place of 1−Cε<sup>1/100</sup>. Repaired by supplement (a): exponent 1/20 for every M > d |
| Sheet, Theorem 1, last statement (fixed system, ε = 1, almost every v, all small A) | not in the text. It follows in a few lines, supplement (b) |
| `RESULT.md`, Theorem 1 (iii), (v): exponentially weighted Fourier coefficients, analyticity in a strip of t | not stated in the text. For power laws it follows from (5.1), (5.2), supplement (c) |
| `RESULT.md`, Theorem 1 for general sequences I<sub>j</sub> with (1.2) | no. Only power laws, and profiles a<sub>j</sub>² ≤ ⟨j⟩<sup>−M</sup> with bounded ratios (remark in 7.1) |
| r ≠ 1 | no |
| Theorem 2 and the other results of Part 1 of the sheet | no; the sheet does not claim it |

*The sheet's sentences about the second proof.* The label "This holds for Theorem 1 with r = 1" is right once supplements (a) and (b) stand next to the text; without them it claims slightly too much. The sentence "the product of all small divisors along a tree costs only a small power of w<sub>x</sub>/ε per node" leaves out the main cost: by (4.1) the product of the 1/|⟨k<sub>α</sub>,ω⟩| is at most ∏<sub>α</sub> b<sub>\*</sub>(α) times a small power of w<sub>x</sub>/ε per node, and b<sub>\*</sub>(α) is of the order w<sub>x</sub><sup>d</sup>. This factor is the reason for the condition M > d. A corrected sentence is in Section 8.

*Unpublished input.* None. No result of this collection is used, and no theorem from the literature is quoted inside the proof; only textbook facts are used (integer minors, plane trees, connected sets of lattice sites, the multinomial theorem, the binomial distribution, change of variables, inverse function theorem, Fatou). 7.4 cites papers for the history only. I checked two of these attributions in the open texts: Problem 1 of arXiv:1212.4559 and Theorem 1.2 of arXiv:2610.22072 (M > 4) are as described.

## 3. Section 4, line by line

I recomputed every inequality; "ν<sub>\*</sub> large" always means larger than a number that depends only on (d,R,D,κ).

**Trees and hierarchies.** Let T be admissible (rooted or not) and ι fixed. By (T3) the sets of one scale are disjoint. A ν-constituent that does not contain the root stays a component of {s < ν} when the root is deleted, and α, which avoids the root, is a union of such constituents. The edges inside α do not change, so (T2) and (T4) survive.

**(4.2).** m independent integer vectors have a nonzero m×m minor, an integer, hence of modulus ≥ 1; with the other coordinates fixed the map has Jacobian of modulus ≥ 1. Signs and zero coefficients play no role, only the rank does.

**(4.3).** C<sub>3</sub> = 4·#B(0,2R)·#𝒦<sub>0</sub> is enough. The union bound runs over x (a node with minimal ⟨x⟩, so that b<sub>\*</sub>(α) = b<sub>x</sub>), over n and over the ≤ C<sub>3</sub><sup>n</sup> trees through x; the sum is ≤ 2∑<sub>x</sub> b<sub>x</sub><sup>−1</sup>∑<sub>n</sub> e<sup>−n</sup> ≤ C<sub>κ</sub>ε<sup>κ</sup>.

**(4.4).** "i-far" is monotone in i, so the sum telescopes to at most N<sub>i₀+1</sub> ≤ 2N<sub>i₀</sub> < 16d log<sub>2</sub>⟨x(v)⟩.

**Lemma 4.3.** The vector k<sub>α</sub> splits into its restriction to at most C2<sup>ν/8</sup> near sites, at most exp(¼2<sup>ν/4</sup>) possibilities, and k<sub>α</sub><sup>f</sup>.

Only nodes with ⟨x(v)⟩ > 2ρ<sub>i</sub> feed k<sub>α</sub><sup>f</sup>. If α has a near node, every component Y<sub>l</sub> that matters starts next to the near region and reaches ⟨x⟩ > 2ρ<sub>i</sub>, so it has ≥ ρ<sub>i</sub>/4R nodes. There are at most 4Rm/ρ<sub>i</sub> of them, and their starting points cost only e<sup>ϖ<sub>i</sub>m</sup> with ϖ<sub>i</sub> → 0.

The first times t(j<sub>q</sub>), the jumps between consecutive sites (arithmetic-geometric mean) and the values cost exp(C<sub>5</sub>w log(C<sub>6</sub>m/w)).

If all nodes are far, the starting point x is paid by b<sub>\*</sub>(α)<sup>−1</sup> = b<sub>x</sub><sup>−1</sup>, which is summable.

With t<sub>0</sub> the right side of (4.5), the bound C<sub>κ</sub>exp(−¾2<sup>ν/4</sup>) for each (ν,m,w) is correct, and so is the sum over ≤ C4<sup>ν</sup> pairs (m,w) and over ν ≥ ν<sub>\*</sub>. C<sub>5</sub>, C<sub>6</sub> do not depend on ϱ, although the blocks do: only N<sub>i</sub> ≤ ν is used.

**(4.6) to (4.8).** (4.6) uses max τ log(C<sub>6</sub>/τ) = C<sub>6</sub>/e. In (4.7) the two ways of not being serious are treated correctly; |α| ≥ 2<sup>ν</sup> and c<sub>0</sub> ≤ 1/32 are enough. For serious α, (4.5) and the second condition give ϑm < C<sub>5</sub>w log(C<sub>6</sub>m/w). Since w/m ≤ K<sub>R</sub> ≤ C<sub>6</sub>/e lies where τ log(C<sub>6</sub>/τ) increases, w ≥ c<sub>1</sub>m with c<sub>1</sub> = c<sub>1</sub>(ϑ;d,R,D).

**Crowded sets, (4.9).** For fixed A and ν: λ(α) ≤ 2C<sub>7</sub>m ≤ (2C<sub>7</sub>/c<sub>1</sub>)w, w is at most twice the number of shared sites, and every N<sub>i</sub>-constituent of A lies in at most one α of the scale ν. This gives the factor 8C<sub>7</sub>/c<sub>1</sub> and ∑(n<sub>A</sub>(j)−1)<sup>+</sup>.

The sum over the disjoint A inside one N<sub>i+1</sub>-constituent Ξ is ≤ n<sub>Ξ</sub>(j)−1, also when no A or only one A meets j. Hence ∑<sub>A</sub>(n<sub>A</sub>(j)−1)<sup>+</sup> ≤ n<sub>i</sub>(j)−n<sub>i+1</sub>(j). The factor ℓ<sub>i</sub> for the scales of the block is ≤ 16dϱ log<sub>2</sub>⟨j⟩ because j is i-far. The telescoping sum is ≤ n<sub>0</sub>(j) ≤ #{v: |x(v)−j| ≤ R}. The choice of ϱ gives κ/8.

**Lemma 4.4.**

(a) For fixed σ the admissible ν lie in an interval of length ≤ 2c<sub>0</sub>(σ+1)+2, so there are ≤ 5c<sub>0</sub>N<sub>i</sub> of them. Pigeonhole over ν and over σ modulo h gives (4.11). A set α causes the deletion of at most one set per σ′ ≤ σ−h, of total weight ≤ 8C<sub>7</sub>2<sup>σ−h</sup> ≤ ϑ2<sup>σ</sup> ≤ ½λ(α). The set that causes a deletion is never deleted later. So ∑<sub>ℐ</sub>λ ≥ ⅔∑<sub>𝒜′</sub>λ, and the choice of c<sub>0</sub> gives (16/15)(C<sub>8</sub>+3)n.

(b) The matrix k<sub>α</sub>(j<sub>α′</sub>) is triangular with nonzero diagonal; for σ = σ′ one uses that j<sub>α′</sub> lies in S(ξ) for only one constituent ξ ⊂ A.

(c) (4.13) and (4.14) are correct. This is where the first condition in "serious" is needed for A itself: |A| ≤ 2<sup>1+2c₀N<sub>i</sub></sup>n, so by (T4) A has at most e<sub>i</sub> = o(n) edges of step ≥ N<sub>i</sub>. The far part of A, these edges and the lists of pieces determine all k<sub>α</sub><sup>f</sup>. Items 1 to 5 are bounded as stated: item 1 by exp((log C<sub>3</sub>+2 log 2+2)n) and items 2 to 5 together by e<sup>6n</sup>. So C<sub>8</sub> depends only on (d,R,D), and there is no circular choice.

(d) The union is taken over a deterministic list of possible families (and over x if all nodes of A are far), for every n and i. The final sum is right.

**4.7.** The four contributions are ≤ (κ/2)log(1/ε)#V; #V+0.096κ∑log<sub>2</sub>⟨x(v)⟩; (κ/8)∑(1+log<sub>2</sub>⟨x(v)⟩); 0.08κ∑log<sub>2</sub>⟨x(v)⟩. With log<sub>2</sub>s ≤ (3/2)log s the coefficient of κ∑log⟨x(v)⟩ is ≤ 0.4515 < ½. The remaining constant 2 per node is absorbed for κ log(1/ε) ≥ 4.

**Order of the constants.** C<sub>3</sub>, C<sub>4</sub>, C<sub>5</sub>, C<sub>6</sub>, C<sub>7</sub> (d,R,D); ϑ, ϑ<sub>1</sub>; c<sub>1</sub>; ϱ; h; C<sub>8</sub> (d,R,D); c<sub>0</sub>; ν<sub>0</sub>; ε<sub>1</sub>. I evaluated crude explicit values (R = 1, D = 4, d ≤ 3, κ = 1, 1/20, 1/1000): all conditions "ν<sub>\*</sub> large" are compatible, with ν<sub>0</sub> between 10<sup>18</sup> and 10<sup>35</sup>. The theorem is qualitative, as 7.2 says.

## 4. Delicate points

1. *Repeated small divisors, self-energy clusters.* No cancellation is used or needed. Clusters with k<sub>α</sub> = 0 carry no divisor by (T2): the averages y<sub>j</sub> and u<sub>l</sub>y<sub>j</sub> are moved into the shift ω ↦ ω+U by E<sub>1</sub>, E<sub>2</sub>, the others stay in G. The same divisor can occur in one tree in three ways:
   * for (ν,0,α) and (ν,1,α′). The two values of ι are treated as two hierarchies; this is the exponent 2κ in 5.2.
   * for nested sets of different scales. This is paid scale by scale through (4.3) for ν < ν<sub>\*</sub>, and through the deletion step in 4.6(a) for large scales.
   * for disjoint sets of the same scale. For these the second divisor costs no additional probability. This is the dangerous case, and it is exactly what "crowded" and the telescoping sum in 4.5 take care of; (4.10) is a bound for each A separately and needs no independence between different A.
2. *Number of sites.* No bound depends on it. All sums over sites converge through ∑<sub>x</sub> b<sub>x</sub><sup>−1</sup> < ∞ on the whole lattice.
3. *Coefficients of both signs, or zero.* See (4.2).
4. *The sum over all k.* It is replaced by sums over (x, n, tree) or by the number of vectors k<sub>α</sub> that can occur. No Diophantine condition for all k is used in the estimates. (G1) serves only for rational independence and continuity.
5. *M.* Section 4 does not contain M; Proposition 4.2 holds for every κ ∈ (0,1]. M > d enters through εa<sub>x</sub>²b<sub>x</sub> in (5.1), one factor b<sub>x</sub> per node. In Appendix A the loss per node is a fixed power C<sub>9</sub> of ⟨x⟩, therefore M must be large.
6. *The delicate steps named in 7.3.* Step 1, property (T4): Section 7 below. Step 2, selection and count: Sections 3 and 5. Step 3, the telescoping sum: Section 3, (4.9). Step 4, M close to d: I recomputed the count of marks (type I and II, at most |T|−1 marks in U<sub>j</sub>) and the use of (G3) for small trees in Lemma 6.2(b); the sum over j needs exactly 2M−d−κ > d. All four are in order.

## 5. Second derivation of the most critical step (Lemma 4.4)

I regard the selection and the count for the free sets as the most critical step. Here is a different derivation; it uses neither the classes 𝒜<sub>σ</sub>, nor item 5, nor the condition ϱ+c<sub>0</sub> ≤ 1/(16d) in item 3. Let c<sub>0</sub> = min{1/(32d), ϑ<sub>1</sub>²ϱ/(72C<sub>7</sub>(C<sub>8</sub>+3))}. Suppose that (4.5) holds and (4.10) fails for A; n = m(A).

*Rich scales.* For ν in block i let 𝒜(ν) be the set of the free α ∈ 𝒟<sub>ν</sub> ∩ 𝒮<sub>i</sub> with α ⊂ A, and L<sub>ν</sub> = ∑<sub>𝒜(ν)</sub>λ. By (4.8) and disjointness L<sub>ν</sub> ≤ 2C<sub>7</sub>n. Since ∑L<sub>ν</sub> > ϑ<sub>1</sub>ℓ<sub>i</sub>n, more than ϑ<sub>1</sub>ℓ<sub>i</sub>/(4C<sub>7</sub>) scales have L<sub>ν</sub> ≥ ½ϑ<sub>1</sub>n. Put H = h+⌈2c<sub>0</sub>N<sub>i</sub>⌉ and keep the best residue class 𝒩′ of these scales modulo H.

*Selection.* Go through 𝒩′ in decreasing order. For each α ∈ 𝒜(ν) not yet deleted choose a site j<sub>α</sub> ∈ supp k<sub>α</sub><sup>f</sup> that is not shared in A, and delete in every lower scale of 𝒩′ the at most one set α′ with j<sub>α</sub> ∈ S(α′). The deleted weight is at most ∑<sub>ν′≤ν−H</sub>2C<sub>7</sub>2<sup>ν′+1</sup> ≤ 8C<sub>7</sub>2<sup>ν−H</sup> ≤ ϑ2<sup>ν−2c₀N<sub>i</sub></sup> ≤ ϑ2<sup>(1−c₀)ν</sup> ≤ ϑm(α) < ½λ(α). For ν<sub>\*</sub> large H ≤ 3c<sub>0</sub>N<sub>i</sub>. So the remaining family ℐ has

∑<sub>ℐ</sub>λ ≥ ⅔ · ϑ<sub>1</sub>ϱN<sub>i</sub>/(4C<sub>7</sub>H) · ½ϑ<sub>1</sub>n ≥ ϑ<sub>1</sub>²ϱn/(36C<sub>7</sub>c<sub>0</sub>) ≥ 2(C<sub>8</sub>+3)n.

The vectors k<sub>α</sub>, α ∈ ℐ, are linearly independent by the triangular matrix, now ordered by ν.

*Count.* #ℐ ≤ ∑<sub>ν≥N<sub>i</sub></sub> n2<sup>−(1−c₀)ν</sup> ≤ 4n2<sup>−(1−c₀)N<sub>i</sub></sup>. The far part of A, the long edges and the near parts of the k<sub>α</sub> are counted as in items 1, 2, 4. For item 3: in one scale the sets are disjoint, so each of the at most c+e<sub>i</sub> pieces lies in at most one of them. The incidences are therefore described by the number of sets in each of the ℓ<sub>i</sub> scales and by ℓ<sub>i</sub> functions on the set of pieces with at most n+1 values. These are at most (n+1)<sup>(c+e<sub>i</sub>+1)ℓ<sub>i</sub></sup> ≤ e<sup>n</sup> possibilities, because (c+e<sub>i</sub>)ℓ<sub>i</sub> log(n+1) ≤ (4R/ρ<sub>i</sub>+16·2<sup>−(1−2c₀)N<sub>i</sub></sup>)n·6ϱN<sub>i</sub>² ≤ n/2 if A has a near node, similarly with c = 1 otherwise, and ℓ<sub>i</sub> log(n+1) ≤ n/2. So there are at most e<sup>C₈n</sup> families (k<sub>α</sub>)<sub>α∈ℐ</sub>, for each x if all nodes of A are far.

*Probability without rounding λ.* Let k<sub>α</sub> be linearly independent, b<sub>α</sub> ≥ 1 and λ<sub>α</sub> = log<sup>+</sup>(1/(b<sub>α</sub>|⟨k<sub>α</sub>,ω⟩|)). By (4.2), ℙ(λ<sub>α</sub> ≥ t<sub>α</sub> for α ∈ S) ≤ ∏<sub>S</sub> 2b<sub>α</sub><sup>−1</sup>e<sup>−t<sub>α</sub></sup> for all t<sub>α</sub> > 0. With e<sup>λ/2</sup> = 1+½∫<sub>0</sub><sup>∞</sup>e<sup>t/2</sup>1<sub>{λ≥t}</sub>dt this gives 𝔼∏<sub>ℐ</sub>e<sup>λ<sub>α</sub>/2</sup> ≤ ∏<sub>ℐ</sub>(1+2b<sub>α</sub><sup>−1</sup>) ≤ 3<sup>#ℐ</sup>, hence ℙ(∑<sub>ℐ</sub>λ<sub>α</sub> ≥ 2(C<sub>8</sub>+3)n) ≤ 3<sup>#ℐ</sup>e<sup>−(C₈+3)n</sup> ≤ e<sup>−(C₈+2)n</sup>. If all nodes of A are far, λ(α<sub>1</sub>) > 0 replaces the factor 1+2b<sub>α₁</sub><sup>−1</sup> by 4b<sub>α₁</sub><sup>−1</sup> = 4b<sub>x</sub><sup>−1</sup>, which is summable over x. The sum over the families, x, n ≥ 2<sup>N<sub>i</sub>/2</sup> and i is at most C<sub>κ</sub>exp(−2<sup>ν<sub>\*</sub>/2</sup>). ∎

## 6. Appendix A, line by line

**Step 1, (A.2).** The connected sets X with p points through x<sub>0</sub> are at most C<sup>p</sup>. The weight e<sup>−t(X,k)</sup> = e<sup>−C′p</sup>∏<sub>S</sub>(1+|k<sub>j</sub>|)<sup>−2</sup> is summable over k ∈ ℤ<sup>S</sup> with sum ≤ C<sup>K<sub>R</sub>p</sup>, and b<sub>x₀</sub><sup>−1</sup> is summable over x<sub>0</sub>. Then |(k<sub>α</sub>)<sub>j</sub>| ≤ DK<sub>R</sub>max μ<sub>α</sub> near j gives (A.2). The constant does not depend on κ.

**Step 2.** (i) is Vandermonde's identity. In (ii) the quotient is exactly exp(Ψ(μ)−Ψ(μ<sub>1</sub>)−Ψ(μ<sub>2</sub>)), because the powers of p and 1−p cancel. The numerator is ≥ 1/(n+1), since n<sub>1</sub> = np is the mode. A binomial probability with p ∈ [¼,¾] is ≤ ¾ and ≤ Cm<sup>−1/2</sup>, so each site contributes at least c(1+log μ(x)). Numerically the best constant for this step is c = log(4/3), attained at m = 1. (iii) is the multinomial theorem.

**Step 3.** For ν even the maximal elements of 𝒟<sup>ev</sup> properly inside α belong to scales ≤ ν−2, so they have less than half of the nodes of α; the grouping into two parts between ¼ and ¾ is possible. By (i) and (ii), λ(α) ≤ C(Ψ(μ<sub>α</sub>)−∑Ψ(μ<sub>α<sub>i</sub></sub>)+log(|α|+1)). Every non-maximal set is a maximal proper subset of exactly one set, so the sum telescopes to ≤ CΨ(μ<sub>V</sub>)+C#V. (A.1) follows with C<sub>9</sub> = C<sub>9</sub>(d,R,D).

**Corollary A.2.** With q = M−d−κ−4C<sub>9</sub> ≥ d+2−κ ≥ d+1 all changes are as stated. (6.1) needs (A.1) for ω and for ω′ and for ι = 0, 1, that is 4C<sub>9</sub>. In 5.2.1 the exponent 2M−d−κ−4C<sub>9</sub> is right and is ≥ M. In Lemma 6.2(a) qn ≥ d+1 holds for every n ≥ 2, so (b), (G3) and n<sub>1</sub> are not needed. M<sub>0</sub> = 2d+2+4C<sub>9</sub> depends only on (d,R,D).

**Is Appendix A independent of 4.2 to 4.7?** Yes in substance. It uses Definition 4.1 without (T4), (4.2) from 4.1, and the remark "Nested or disjoint", which is printed in 4.4 but follows from (T2) alone. The text says this at the place where it is used. The words "short deterministic argument" in the introduction are not quite right, because Step 1 is a union bound.

## 7. Interface with the other sections

* *Used by Section 4:* (T1), (T2), (T4) and disjointness for each (ν,ι), for all trees of Proposition 3.5. They are proved in Lemma 3.2 and in the paragraph "Trees" of 3.5. I checked the count of joinings (at most 3 inside a block; at most 4p, or 3+4p ≤ 4(p+1), in a tree) and that the root lies in no block.
* *Used of Section 4:* (4.1) for the two hierarchies of a rooted tree in (5.1), and four times in Lemma 6.1 (ω, ω′; ι = 0, 1), which gives ε<sup>−4κ</sup>⟨x⟩<sup>4κ</sup> per node and q = M−d−5κ. Both uses have the form of the proposition: only nodes v ≠ o occur on the right side, and in finite volume only hierarchies in Λ<sub>N</sub><sup>∘</sup>.
* (4.1) is a closed condition where (G1) holds. So it passes to the limit in 6.4 and makes 𝒢<sub>N</sub> compact.
* The b of Section 4 satisfies (1.3), and β<sub>0</sub> does not depend on b. So Proposition 3.5 may be used with an ε-dependent b.

*Reading of the other sections (no verdict, they belong to the other auditor).* On the way I recomputed (1.2), (1.4), (1.5), Lemma 2.2, the two pairings in the proof of Lemma 2.3 and its rooted version, (3.1), Lemma 3.1, (3.4), Lemmas 3.2 to 3.4, (3.6), Proposition 3.5, Lemma 5.1, (5.1), (5.2), Proposition 5.2, Lemmas 6.1 and 6.2, 6.3 and 6.4. I found no error.

## 8. Findings and corrections

None of the findings touches the correctness of the text's Theorem 1.

| no. | place | finding | weight |
|---|---|---|---|
| F1 | Theorem 1; sheet | probability exponent (M−d)/10 < 1/100 for d < M < d+1/10, while the sheet states 1/100 for all M > d | minor; repaired completely by supplement (a) |
| F2 | sheet, Theorem 1, last statement | the statement for a fixed system and almost every v is not in the text | minor; repaired completely by supplement (b) |
| F3 | heading of the text | "Theorem 1 of `RESULT.md` … r = 1": general sequences of actions are not treated; (iii) and (v) are not stated | wording; supplement (c) |
| F4 | sheet, "The main step shows …" | the unavoidable factor w<sub>x</sub><sup>d</sup> per divisor is not mentioned | wording |
| F5 | Appendix A, introduction | "deterministic"; which parts of Section 4 are used | wording |
| F6 | 7.4 | the list of textbook facts omits the number of connected lattice sets (Appendix A) | wording |

Exact pairs. Each old text occurs exactly once in the file named (checked by a program). The corrected sheet compiles.

**T1 (Section 0, Theorem 1)**, file `INDEPENDENT-PROOF.md`

old:

~~~text
(One can take $`p(\varepsilon)=C\varepsilon^\kappa`$, $`\kappa=\min\{\frac1{20},\frac{M-d}{10}\}`$.)
~~~

new:

~~~text
(One can take $`p(\varepsilon)=C\varepsilon^\kappa`$, $`\kappa=\min\{\frac1{20},\frac{M-d}{10}\}`$; by 7.6(a) even $`p(\varepsilon)=C\varepsilon^{1/20}`$ for every M > d.)
~~~

**T2 (heading)**, file `INDEPENDENT-PROOF.md`

old:

~~~text
(Theorem 1 of `RESULT.md` for couplings of degree at least four, that is r = 1, with M > d)
~~~

new:

~~~text
(Theorem 1 of `RESULT.md` for couplings of degree at least four, that is r = 1, and for the actions |j|<sup>−M</sup>, M > d; the other sequences of actions of that theorem are not treated)
~~~

**T3 (new 7.6, before Appendix A)**, file `INDEPENDENT-PROOF.md`

old:

~~~text
## Appendix A. A short proof for large M (independent of 4.2-4.7)
~~~

new:

~~~text
**7.6 Supplements (added on 31 December 2026 after an outside audit).** They complete the comparison with the statement on the public sheet. Apart from the remark on p(ε) in Theorem 1 nothing above depends on them.

(a) *The rate for M close to d.* For d < M < d+½ the exponent κ in p(ε) = Cε<sup>κ</sup> is smaller than 1/20. This can be avoided. Put $`\kappa_1=\frac1{20}\ge\kappa`$, replace b by $`b_x=\varepsilon^{-\kappa_1}\langle x\rangle^{d+\kappa}`$ in 1.4 and in Sections 4, 5, 6, and leave κ, ν<sub>\*</sub>, q and the inequality (4.1) unchanged. (1.3) holds as before. Of b Section 4 uses only that $`b_x\ge1`$ is an increasing function of ⟨x⟩, and the sum $`\sum_xb_x^{-1}`$, which is now at most $`C_\kappa\varepsilon^{\kappa_1}`$; so (4.3), and with it Proposition 4.2, holds with probability at least $`1-C_\kappa\varepsilon^{\kappa_1}`$. The first condition in (G3) becomes $`|\langle k,\omega\rangle|\ge\varepsilon^{\kappa_1}\langle j\rangle^{-d-\kappa}`$, and the proof of Lemma 5.1 gives $`p_2(\varepsilon)\le C\varepsilon^{\kappa_1}`$. The powers of ε with the exponents 1−κ (before (5.1) and in Lemma 6.2(b)), 1−3κ, 1−5κ (in 5.2) and 2−5κ (in Proposition 5.2) become those with 1−κ<sub>1</sub>, 1−κ<sub>1</sub>−2κ, 1−κ<sub>1</sub>−4κ and 2−κ<sub>1</sub>−4κ. As $`\kappa_1+4\kappa\le\frac14`$, all estimates remain true. So $`p(\varepsilon)=C\varepsilon^{1/20}`$ is possible in Theorem 1 for every M > d, with C = C(d,R,D,M).

(b) *A fixed system.* Let M > d and (P<sub>x</sub>) be as in Section 0, and put ε = 1 in (0.1). There are C and c > 0, depending only on (d,R,D,M), and for almost every $`v\in[0,1]^J`$ there is A<sub>0</sub>(v) > 0 such that for every A ∈ (0,A<sub>0</sub>(v)) the system has a torus with the properties 1 and 2 of Theorem 1, $`|\omega_j-v_j|\le CA\langle j\rangle^{-M}`$ and $`\bigl||z_j|^2-A\langle j\rangle^{-M}\bigr|\le CA^{1+c}\langle j\rangle^{-M}`$ on the torus, for all j. *Proof.* The substitution $`z=A^{1/2}\zeta`$ turns the system into (0.1) for ζ with ε = A and with the polynomials $`A^{-2}P_x(A^{1/2}\zeta)`$; a coefficient of degree q is multiplied by $`A^{q/2-2}\le1`$. For A ≤ ε<sub>0</sub> let 𝒱(A) be the set which Theorem 1 gives for this system; $`ℙ(𝒱(A))\ge1-CA^\kappa`$. Let Q = ⌈2/κ⌉ and $`A_i=i^{-Q}`$. Since $`\sum_iA_i^\kappa<\infty`$, almost every v lies in 𝒱(A<sub>i</sub>) for all i ≥ i<sub>0</sub>(v). For $`A_{i+1}<A\le A_i`$ take the torus which belongs to A<sub>i</sub>. On it $`|z_j|^2=A_i\langle j\rangle^{-M}(1+O(A_i^{1/2}))`$, and $`1\le A_i/A\le(1+1/i)^Q\le1+C/i\le1+CA^{1/Q}`$. □

(c) *Fourier coefficients, analyticity in t.* Let σ > 0. For $`T\in𝒯^z_j`$ we have $`|k_T+e_j|_1\le D|T|`$. So (5.1) and (5.2), with the additional factor $`e^{\sigma D|T|}`$, give for $`\varepsilon\le\varepsilon_0(d,R,D,M,\sigma)`$ that $`K_j(\theta)=a_je^{-i\theta_j}\bigl(1+\sum_l\chi_{j,l}e^{i\langle l,\theta\rangle}\bigr)`$ with $`\sum_l|\chi_{j,l}|e^{\sigma|l|_1}\le C\varepsilon^{1/2}`$ for all j. Since $`0\le\omega_j\le1`$, every component of $`t\mapsto K(\theta+t\omega)`$ is an almost periodic function which extends to a bounded holomorphic function in the strip |Im t| < σ.

## Appendix A. A short proof for large M (independent of 4.2-4.7)
~~~

**T4 (Appendix A, introduction)**, file `INDEPENDENT-PROOF.md`

old:

~~~text
This appendix proves Theorem 1 for $`M\ge M_0(d,R,D)`$ by a short deterministic argument instead of Proposition 4.2.
~~~

new:

~~~text
This appendix proves Theorem 1 for $`M\ge M_0(d,R,D)`$ by a short argument (one union bound and a deterministic estimate) instead of Proposition 4.2. Of Section 4 it uses only Definition 4.1, the notion of a k-tree, (4.2) and the remark "Nested or disjoint" in 4.4, which rests on (T2) alone.
~~~

**T5 (7.4)**, file `INDEPENDENT-PROOF.md`

old:

~~~text
(inverse function theorem, change of variables, Fatou's lemma, the number of plane trees)
~~~

new:

~~~text
(inverse function theorem, change of variables, Fatou's lemma, the number of plane trees and, in Appendix A, of connected sets of lattice sites)
~~~

**S1 (sheet of P130, second proof of Theorem 1)**

old:

~~~text
The main step shows that with probability close to one the product of all small divisors along a tree costs only a small power of \(w_x/\varepsilon\) per node, for all trees at once.
~~~

new:

~~~text
A single small divisor costs a factor of the order \(w_x^d\), which the decay \(w_x^{-M}\), \(M>d\), of one node pays for. The main step shows that with probability close to one, for all trees at once, the product of all small divisors along a tree costs beyond this only a small power of \(w_x/\varepsilon\) per node.
~~~

**S2 (sheet of P130, second proof of Theorem 1)**

old:

~~~text
An AI agent that was given only the statement of Theorem~1 for \(r=1\) found a different proof.
~~~

new:

~~~text
An AI agent that was given only the statement of Theorem~1 for \(r=1\) found a different proof. (The text proves the first statement of Theorem~1, for \(d<M<d+\frac1{10}\) with the exponent \(\frac{M-d}{10}\) in place of \(\frac1{100}\); the exponent \(\frac1{20}\) for every \(M>d\), and the last statement, on a fixed system, follow by the short supplements in its Section~7.6, which an outside auditor added.)
~~~


If 7.6 is not inserted, T1 is to be dropped, the bracket in S2 should end after "in place of `\(\frac1{100}\)`", and the label line of the sheet should say that the last statement of Theorem 1 (fixed system) has only the first proof.

*Proof check of supplement (a).* In Section 4 the function b enters only in 4.1(c), in the last display of the proof of Lemma 4.3, and in 4.6(d); there one needs b ≥ 1 and ∑<sub>x</sub>b<sub>x</sub><sup>−1</sup> < ∞. The number ν<sub>\*</sub> and the right side of (4.1) contain κ, not b. In Section 5: εa<sub>x</sub>²b<sub>x</sub>·ε<sup>−2κ</sup>⟨x⟩<sup>2κ</sup> = ε<sup>1−κ₁−2κ</sup>⟨x⟩<sup>−(M−d−3κ)</sup>, and with 4κ in place of 2κ the exponents are 1−κ₁−4κ ≥ ¾ and q. In 5.2.1: κ₁+2(1−κ₁−2κ) = 2−κ₁−4κ ≥ 1. In Lemma 6.2(b): εa<sub>j</sub>²Y ≤ ε<sup>1−κ₁</sup>⟨j⟩<sup>−(M−d−κ)</sup> ≤ 1. In Lemma 5.1 the expectation is ≤ Cε<sup>2−κ₁</sup> with the same convergent sum over j. (1.3) holds since d+κ ≤ M+1.

## 9. Computer tests (not part of any proof)

Own programs, with exact arithmetic where ranks or identities are tested; they are in the folder `checks/independent-proof-audit-2`.

* `test_sec4.py`, `test_sec4b.py`: 500 random hierarchies (up to 900 nodes, d = 1, 2, 3, six blocks each) with adversarial weights in the range allowed by (4.8), about 190000 crowded and 120000 free sets. Tested: nested or disjoint; the number of ν for given σ; the crowded inequality; ∑<sub>A</sub>(n<sub>A</sub>(j)−1)<sup>+</sup> ≤ n<sub>i</sub>(j)−n<sub>i+1</sub>(j); the kept weight ≥ ⅔; linear independence of the selected vectors (exact rank modulo 2<sup>61</sup>−1, families of up to 215 vectors), also for the selection in Section 5 above; k<sub>α</sub><sup>f</sup> is determined by the pieces. No violation.
* `test_appA.py`: Step 2 (i), (ii) and the telescoped inequality of Step 3 on random data. No violation.
* `test_constants.py`: explicit constants in the order of the text; all conditions are compatible.
* `tree_scheme.py`: own implementation of Sections 2 and 3 with explicit trees, steps and marks, modulo 2<sup>61</sup>−31. Couplings: A = z<sub>x</sub>²z̄<sub>x+1</sub>² + c.c.; B = A plus |z<sub>x</sub>|²|z<sub>x+1</sub>|²; C = B plus z<sub>x</sub>²z<sub>x−1</sub>² + c.c., which is not gauge invariant. A, B, C on four sites up to order 3; A and B also on three sites (then all nodes sit at one site, the most resonant case) up to order 4, that is through three KAM steps. In all these cases Lemma 3.1, (T1) to (T4) (also after deletion of the root), the number of marks (at most |T|−1 for U<sub>j</sub>, attained) and identity 1 of Proposition 3.5 hold.
* I also reran two of the programs named in 7.5, `check_scheme.py` and `check_trees.py` (146611 trees); both finish without a violation.
* `test_bigtrees.py`: 3852 large random trees generated by the rules (3.2), (3.4) (up to 1200 nodes, steps 0 to 7): (T2) to (T4) hold; the largest value of #{edges of step s in α}·2<sup>s</sup>/|α| was 1.14, the bound is 4.

## 10. Limits of this audit

I read Sections 0 to 3, 5, 6 only once and give no verdict on them; they belong to the other auditor. I did not check the first proof. The tests cover small orders and the combinatorial steps only; the probabilistic statements were checked by reading and by the second derivation, not by computation. No human has checked this report.
