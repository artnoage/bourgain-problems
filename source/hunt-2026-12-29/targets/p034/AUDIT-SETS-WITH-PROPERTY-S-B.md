*Report of an AI agent (Grok Bot using Grok Build), 30 and 31 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version of `NOTE-SETS-WITH-PROPERTY-S.md`, Sections 1, 2 and 5 to 9 and once more Section 4.3 and the deduction of Theorem A. The findings F1 to F10 are corrected in the published version. The texts that Section 5 proposes are used there, in part in other words; the heading of Lemma 1 has the more careful wording that the first report recommends. The quotations from the text in this report are from the audited version. sha256 of the original report: e07fac20b60b4e3dfb2bb1f767ef7e66a019b1c45d583f8caa7c964b6c505c7c.*

# Audit B of `NOTE-SETS-WITH-PROPERTY-S.md`: Sections 1, 2 and 5 to 9, and once more Section 4.3

Object: the audited version of the note, 44836 bytes, sha256 3a8c78e98a78f30a7fa981a98008afbfea730db0edca312fdacb5fa2470c70a9 (checked).
Also read, as asked: the author's own list of corrections. It is not published; it is carried out in the published version, with the changes that this report proposes. Its Part I is about Bourgain's paper of 1984 (see Section 2 of the note), its Part II has the items 1 to 14.
Not opened: all other material of the author.
My part: Sections 1, 2, 5, 6, 7, 8, 9; second reading of Lemma 5 (Section 4.3) and of the derivation of Theorem A. I also went through
Sections 0, 3, 4.1, 4.2, 4.4, because the second reading depends on them.
Written 30/31 December 2026. Notation as in the note. [Bo84] = J. Bourgain, Bull. Soc. Math. Belg. Ser. B 36 (1984) 171-191.

## 1. Result in brief

1. **I found no error that affects a theorem.** All theorems, lemmas, corollaries of my part are correct as proved. The mistakes are in the prose:
   an overclaim (repeated letters), a false parenthesis in a remark for r >= 3, a remark that needs one more sentence, and the attribution.
2. **Attribution changes the weight of the text.** Theorem B, 2 => 1, is Bourgain's theorem of 1984. I read the review myself; the author's list reports it correctly.
   Two further points are not in the author's list:
   * 1 <=> 3 of Theorem B, for letters in n disjoint sets, is due to Varopoulos (Acta Math. 119 (1967), Theorem 6.4.1; for discrete sets J. Funct. Anal. 3 (1969), Theorem 4.2), with the same peeling proof.
   * Theorem A with its uniform constant is a **formal consequence of Bourgain's theorem in every compact abelian group**, not only in F\_2^infinity: half a page for quasi-independent B
     (Proposition X0 in Section 4 below), and with Lemma 6 of the text also for families of bounded relation weight (Proposition X). Proofs are given below.
3. What remains new, as far as I can see: the elementary self-contained proof; the explicit uniform formulation (Theorem A, bounded relation weight);
   Corollary C as a statement on (S); Proposition D. Among the new statements only Proposition D is not a consequence of Bourgain's theorem.
4. The title and the sentence "So the problem has a positive answer ..." announce a known theorem as new and should be changed. Texts are proposed in Section 5.

## 2. Verdicts

| item | verdict |
|---|---|
| (0.1), (0.2) | VALID |
| Theorem A: second sentence; derivation from Proposition 2 and Lemma 1 | VALID |
| Lemma 5 (second reading) | VALID |
| Lemma 1, Lemma 3, Lemma 4, Lemma 6, Proposition 2 (read because Theorem A depends on them) | VALID |
| Corollary C | VALID |
| Theorem R (Rider) | VALID |
| Theorem B | VALID |
| Corollary B' | VALID |
| Proposition D | VALID |
| Section 1, paragraph "So the problem has a positive answer ..." with the examples | VALID WITH MINOR FIXES |
| Section 8, remark on distinct letters | VALID WITH MINOR FIXES |
| Section 8, remark on blocks | VALID WITH MINOR FIXES |
| Sections 2 and 9 (literature statements: true but incomplete, new wording needed) | VALID WITH MINOR FIXES |
| **Part B as a whole** | **VALID WITH MINOR FIXES** |

No gap was found, so there is nothing to repair in the proofs.

## 3. The four additional questions

### 3.1 The review Zbl 0565.43006 (S. Hartman)

Read by me through the zbMATH Open API (`an:0565.43006`, twice, 30 December 2026). It says (formulas transcribed):
"If E has property (S) and D is a dissociated set in Gamma then E cap D^k is a Sidon set for every k in N." "The major part of the paper is devoted to the proof of
Theorem 2 whose immediate consequence, on account of the prior Proposition 1, is that (S) implies sidonicity for E subset ... = D\_1 x ... x D\_k where D\_j are disjoint subsets
of Gamma such that union D\_j is a Kronecker set". "Before the proof a remark is added that some of the assumptions made below (such as independence of sets) can be weakened."
The proof is first given for k = 2, it "consists in estimating some pseudo-measures and random functions wherein a majoration of Dudley plays an important role"; "some
combinatorial arguments are needed in connection with Varopoulos' characterization of Sidon sets in products, which is used as an essential tool. For k > 2 estimations are more
complicated." Last section: if G is of bounded order and E has (S), then d(F) >= exp exp c(log|F|)^{1/2} for large finite F in E; the author claims that it works also for the circle.

So (a), (b), (c) in Part I of the author's list are correct. One nuance: the statement for *all* dissociated D is what the abstract announces; the proof described is for disjoint D\_j
with Kronecker union, plus the remark on weaker assumptions. By Proposition X below this nuance does not matter: the case of free letters already implies everything.
The paper itself: no open copy found (Serie B is not openly digitised as far as I could find; it is no. 76 in Bourgain's list of publications). I have not read it.

### 3.2 The derivation of signed Theorem B and of Corollary B' in Part I

**Correct.** What the sketch leaves out is routine:
* A word n^g has to be fixed for each g in L (E is only quasi-independent, so g can have several words). Then L\_s is well defined, and it is a finite union of parts of L cap D\_s^k, k <= r,
  D\_s = {s\_b b}, which is quasi-independent. (S) passes to subsets.
* {s : S(L\_s) <= C} is closed, because for a finite F in L the condition F subset L\_s depends on finitely many coordinates.
* E|A cap L\_s| >= 2^{-r}|A|; the exceptional set of s costs at most 2^{-r-1}|A|. A non-Sidon set contains a countable non-Sidon subset, so countable E is enough.
* The last step (Pisier's criterion) can be replaced by Theorem R of the text: for (c\_g) on a finite A choose a good s with sum\_{A cap L\_s}|c\_g| >= 2^{-r-1} sum\_A|c\_g|; then (6.1) holds with
  kappa = 2^{-r-1}/C.
* Corollary B': translation invariance of (S) and Drury's theorem. Correct.
* Second bullet of Part I (Theorem A for the subsets B of one fixed quasi-independent E, constant depending on E): correct; Lambda cap [E]\_r is Sidon by the first bullet, then use 1 => 3.
Conditions: "dissociated" must mean quasi-independent (as in Definition 4 of the preprint), and words have distinct letters (otherwise (a) would contain the full problem for Z, see item 2).

### 3.3 What is still new, and what is only a new proof

| statement | status, as far as I can see |
|---|---|
| Theorem B, 2 => 1, words without signs | Bourgain 1984, for every k. **New proof only.** |
| Theorem B, 2 => 1, with signs; Corollary B' | Routine consequences of Bourgain's theorem (3.2) and of Drury's theorem. **New proof only.** |
| Theorem B, 1 <=> 3 | Varopoulos: 1967, Thm 6.4.1 (n factors, compact countable sets); 1969, Thm 4.2 (two discrete factors D\_1, D\_2, translated there into Sidon subsets of D\_1+D\_2 when D\_1 u D\_2 is an ε\_0-Kronecker or a K\_p set; this contains the products r\_i r\_j). Same peeling as in Section 7. General case (quasi-independent E, signs): the same argument with Riesz products and Rider's theorem. **New proof only**; the bound C\_r max(K,1)^4 is bookkeeping (peeling, and the 4th power from Rider's theorem). |
| Theorem R; finite unions | Rider 1975; Drury 1970. Known. |
| Theorem A, uniform constant | The statement is in no source that I could read. But for quasi-independent B it is a formal consequence of Bourgain's statement (a) in every compact abelian group (Proposition X0, half a page), and the uniformity is implicit in the preprint, where the hypothesis (*) of Proposition 14 does not mention D. **New as a formulation (uniform form of Bourgain's theorem), with a new proof; not a result of a new kind.** |
| Bounded relation weight | Not found. In the proof it costs one factor C (Lemma 6). It also follows from Bourgain's theorem for free letters (Proposition X). **New formulation.** |
| Corollary C | Not found as a statement on (S). The notion is classical ("X contains arbitrarily large squares"), and so is the fact that Sidon sets contain no arbitrarily large squares: Salinger-Varopoulos, Math. Scand. 25 (1969), proofs of Theorems 2 and 3; C. C. Graham, Colloq. Math. 36 (1976), p. 269 (for infinite A, A' also Host-Méla-Parreau, Ch. II, Prop. 11). The combination with Kővári-Sós-Turán is in Salinger, Studia Math. 36 (1970), Theorem 2.2 (tensor algebras). Corollary C follows from Theorem A with r = 2 and quasi-independent B, hence, with Proposition X0, from the case k = 2 of Bourgain's theorem. **New corollary, no new depth.** |
| Proposition D | Not found. Does not depend on Bourgain's theorem. Short and elementary. **New.** |
| The elementary proof (Proposition 2: sunflowers, random phases with a 4-point grid, moments, transference) | **New proof**, as far as the review and the preprint allow a judgement (there: Dudley's majoration, pseudomeasures). The strategy, test measures with density prod(1 + rho Re(gamma\_j x phi\_j)), is Bourgain's. It is the only complete proof that I could read. |

### 3.4 Items 1 to 14 of Part II

All fourteen are correct. Remarks:

| item | remark |
|---|---|
| 1 | Correct and needed. e+e in E+-E, or e in E\_1 cap E\_2, is not a word in distinct letters; w\_S with S empty is the trivial character, which is not in [E]\_r. |
| 2 | Correct. 3 => 1 fails with r = 2, K = 1 for {(0,2f\_i)}; (S) passes from L\_0 in Z to 2L\_0 (image of mu under x -> 2x, then f(x) = f\_0(2x)), so 2 => 1 would contain the full problem for Z. The Z/3 example is right. The new condition is sufficient: for random k(gamma) in {1..r} the set {k(gamma) gamma} (without 0) is quasi-independent, and a given word is caught with probability >= r^{-r}; then average as in 3.2. |
| 3 | Correct for 0 not in Lambda (say so): the partition consists of Lambda \ Phi and singletons. |
| 4 | Correct; add Varopoulos 1967 and 1969, and that the Walsh example is stated explicitly in Section 6 of the preprint. |
| 5 | Correct. In fact "weaker" is true in the strict sense, see 6.9. |
| 6 | Correct and needed. With rho = 1/q, (0.1) for admissible n has right side 1, and the constants change to (2q)^{-r}/2 in (7.1). |
| 7, 8, 9, 10 | Correct (one-line repairs). |
| 11, 12 | Correct. For (ii) of Section 5 one needs eta <= 1, which is no restriction. |
| 13 | Correct. Add the source: Pigno-Saeki, Math. Z. 141 (1975), definition (alpha) p. 90, Remark (1) p. 91; and that A(Lambda) = B(Lambda) cap c\_0(Lambda) is the hypothesis of the "tilde problem" (Graham-McGehee, Ch. 13; Bourgain's preprint, Section 6). The distinction is a real one: B\_0(E) and B(E) cap c\_0(E) are different for some E (Katznelson-McGehee 1975 for Z; every infinite compact abelian group: Host-Méla-Parreau, Ch. VI, 2.2). |
| 14 | Correct. (i) agrees with the (garbled) index text of Definition 4; (ii) Proposition 14 of the preprint assumes (*); (iii) correct. |

Missing in the author's list: Varopoulos for 1 <=> 3; Propositions X0 and X (the third bullet of Part I, on F\_2^infinity, holds in all groups and has a simpler proof); the title; original references for Rider and Drury;
Salinger-Varopoulos and Graham for the classical form of Corollary C.

## 4. Theorem A is a formal consequence of Bourgain's theorem, in every group

### 4.1 Simple form: quasi-independent B

**(Bo)** (statement (a) of [Bo84] according to the review; for every compact abelian group H with dual H^). *If L' subset H^ has (S) and D subset H^ is quasi-independent, then for every j the set of those elements of L' that are sums of j different
elements of D is Sidon.*

**Proposition X0.** (Bo) implies: for every compact abelian group G, every Lambda subset Gamma with (S) and every r there is K with |Lambda cap [B]\_r| <= K|B| for all nonempty finite quasi-independent B subset Gamma.

*Proof.* Suppose not. Let delta\_m, Phi\_m be as in Lemma 1 for c = 1/m, m = 1,2,... Removing a finite set from Lambda, fixing a length j <= r and the signs of the letters (for random signs a word of length j has the right signs with probability 2^{-j}),
and passing to a subsequence, we get for every m a finite quasi-independent B\_m and a set F\_m subset Lambda \ (Phi\_1 u ... u Phi\_m) of sums of j different elements of B\_m with |F\_m| >= m|B\_m|. Let H = G^N, so H^ is the direct sum of countably many copies
of Gamma; let i\_m : Gamma -> H^ be the m-th embedding, L' = union i\_m(F\_m), D = union i\_m(B\_m). D is quasi-independent, and every element of L' is a sum of j different elements of D.

*L' has (S).* Let mu be a measure on H with transform in c\_0. Such measures form a band (if mu is one and theta in L^1(|mu|), approximate theta by trigonometric polynomials), so let mu be a probability measure. Fix k. There is m\_0 >= k with |mu^| <= delta\_k on
i\_m(Gamma \ {0}) for all m >= m\_0; that is, the m-th marginal mu\_m satisfies |mu\_m^| <= delta\_k off 0. Let q(x) = sum\_{m>=m\_0} q\_m(x\_m) be a finite sum, q\_m in C\_{F\_m}. As F\_m subset Lambda \ Phi\_k, Lemma 1 gives |int q dmu| <= sum |int q\_m dmu\_m| <= (1/k) sum ||q\_m||.
Moreover sum ||q\_m|| <= pi ||q||: q\_m has mean 0, so h\_m(theta) = max Re(e^{i theta} q\_m) >= 0; also h\_m(theta) >= ||q\_m|| cos(theta + alpha\_m) for some alpha\_m; so the mean of h\_m over theta is at least ||q\_m||/pi; and sum\_m h\_m(theta) <= ||q|| for every theta, because
the variables x\_m are independent of each other. Hence |int q dmu| <= (pi/k)||q|| for all polynomials q with spectrum in L' minus a finite set. The same is true for the reflected measure; so by the Hahn-Banach theorem there is a measure nu with ||nu|| <= pi/k and nu^ = mu^ on L' minus
a finite set. Thus mu^|L' has distance <= pi/k from A(L') in B(L'), for every k. A(L') is isometrically embedded in B(L') (convolve with an approximate unit) and complete, hence closed, and mu^|L' is in A(L').

By (Bo) L' is Sidon, so |F\_m| <= const |B\_m| for all m (1 => 3 of Theorem B; direct proof in 6.9). This is a contradiction. QED

Remarks. (i) Corollary C uses Theorem A only for r = 2 and quasi-independent B, so it follows from (Bo). (ii) For Gamma = F\_2^(infinity) the group H is G again; so the third bullet of Part I is true and needs no gluing argument. (iii) In the same way Proposition 2 of the text, for quasi-independent V
and rho = 1, follows from Proposition 14 of the preprint as it is stated there (hypothesis (*) for one small epsilon instead of (S)). So the uniformity and the finite form are formal; the content is Bourgain's.

### 4.2 General form: bounded relation weight; only free letters are needed

**(K)** (the "immediate consequence" of Theorem 2 of [Bo84], according to the review; a basis of a free abelian group is a Kronecker set). *If D\_1,...,D\_j are disjoint, their union is a basis of the free abelian
group Z^(N) (the dual of T^N), and L' subset D\_1+...+D\_j has (S), then L' is Sidon.*

**Proposition X.** (K) implies Theorem A for every compact abelian group G and all r, rho, C.

*Proof.* Used from the text: Lemma 1, the first step of Section 4 (random classes and signs), Lemma 3 with (4.2), Lemma 6. Suppose Theorem A fails for Lambda, r, rho, C. Take delta\_m, Phi\_m as above. As above, now with the first step of Section 4, we get a fixed j <= r and for every m
a finite family V^m = V^m\_1 u ... u V^m\_j with W\_rho(V^m) <= C and a set H\_m of transversals such that e -> gamma\_e is injective on H\_m, gamma\_e in Lambda \ (Phi\_1 u ... u Phi\_m), and |H\_m| >= m|V^m|.
Let u\_{m,v} (m >= 1, v in V^m) be a basis of a free abelian group Gamma', D\_i = {u\_{m,v} : v in V^m\_i}, u\_e = sum\_{v in e} u\_{m,v}, L'\_m = {u\_e : e in H\_m}, L' = union L'\_m subset D\_1+...+D\_j.

(1) *L' is not Sidon.* By (4.2) on the 4^{|V^m|} points with coordinates +-1, +-i, and Lemma 3, there are unimodular eps\_e with ||sum\_{H\_m} eps\_e w^e|| <= C\_j (|V^m||H\_m|)^{1/2}. A Sidon constant S would give
|H\_m| <= S^2 C\_j^2 |V^m| for all m.

(2) *L' has (S).* Let mu be a probability measure on the dual of Gamma' with transform in c\_0. *Claim: for each eps > 0 there is a finite Phi' subset L' with |int q dmu| <= eps ||q|| for all q in C\_{L' \ Phi'}.* Choose k with (3/2)(2/rho)^j/k <= eps, put delta = delta\_k (< 1),
delta\_2 = delta/(2C). The groups Z^{V^m} meet only in 0; so there is m\_0 >= k with |mu^| <= delta\_2 on Z^{V^m} \ {0} for m >= m\_0. Let Phi' = union\_{m\<m\_0} L'\_m, q = sum\_{m>=m\_0} q\_m, q\_m = sum\_{H\_m} c\_e w^e.
For m >= m\_0 let sigma be the image of mu on T^{V^m}, N^t as in (4.11), p^t = sum c\_e t^e gamma\_e. By Lemma 6, exactly as at the end of Section 4.4, nu^t = N^t dg/int N^t is a probability measure with |nu^t^| <= delta off 0,
int N^t <= 3/2, ||p^t|| <= ||q\_m||. The spectrum of p^t is a finite subset of Lambda \ Phi\_k, so |int p^t N^t dg| <= (3/2)(1/k)||q\_m||. Averaging over t (Lemma 6): (rho/2)^j |int q\_m dmu| <= (3/(2k))||q\_m||, that is
|int q\_m dmu| <= eps||q\_m||. The q\_m depend on disjoint sets of variables and are homogeneous of degree j, so their phases can be aligned and sum ||q\_m|| = ||q||. Summation proves the claim. The end is the same as in 4.1.

(1) and (2) contradict (K). QED

With Section 7 (3 => 1) this gives Theorem B and Corollary B' for all quasi-independent sets, with signs, from (K) alone. Conversely Theorem B contains (K). So (K), Theorem A and Theorem B, 2 => 1, are the same theorem up to Lemmas 1 and 6 and the known implication 3 => 1.
Propositions X0 and X do not make the text superfluous: the proof in the text does not use Bourgain's theorem, and his proof is not openly available.

### 4.3 The open case in the F\_2^infinity sketch of Part I

It can also be closed directly. Colour the letters of B' (independent mod U) at random with j colours, V\_1,...,V\_j; at least j!/j^j of the words g+b\_1+...+b\_j in question are transversal. Replace b by b+g for
b in V\_1. Then g+b\_1+...+b\_j = (b\_1+g)+b\_2+...+b\_j is a word of exactly j new letters. If g is in U, the new letters are independent mod U, because they are congruent to the old ones. In general there is at most one relation mod U among the new
letters (sum\_T b = g mod U determines T), so it is enough to discard one letter. No extra letter g is needed and all cases are treated alike (test t6).

## 5. Findings and corrected texts

| no. | place | what is wrong | how serious |
|---|---|---|---|
| F1 | title; Section 1 after Cor. B'; Section 2, bullets 1 and 4; Section 9 | Theorem B, 2 => 1 is presented as settled here; it is Bourgain 1984 for every k. The example "Walsh functions w\_S, \|S\| <= r" is stated literally as settled in Section 6 of the preprint, which the author had read, and the audited version does not say so at the example. | moderate (attribution). Items 1 and 4 of the author's list repair it except for the title and bullet 1 of Section 2. |
| F2 | Theorem B, 1 <=> 3; Section 7 "Ordering"; Section 9 | Varopoulos 1967, Thm 6.4.1, and 1969, Thm 4.2, not cited (the preprint refers to him at Prop. 15). | moderate (attribution). Not in the author's list. |
| F3 | Section 1, 2: status of Theorem A and Corollary C | They are formal consequences of Bourgain's theorem in every group (Prop. X0, X), not only in F\_2^infinity. | moderate (weight). |
| F4 | Section 1, "$`\pm E\pm E`$, $`E_1+E_2`$"; "$`\|S\|\le r`$" | Overclaim: repeated letters, empty word. | minor; item 1 is right. |
| F5 | Section 8, remark (distinct letters) | "stronger notion of dissociate sets" is false for r >= 3 with the usual notion. | minor; item 2 is right. |
| F6 | Section 8, remark (blocks) | Condition 3 must use admissible words. | minor; item 6 is right. |
| F7 | Sections 6, 7, 9 | Rider and Drury are quoted only through Bourgain. | minor; references below. |
| F8 | Section 5 | "K = K\_2" clashes with K\_r(Lambda) of Theorem A; N not given. | cosmetic; item 11 is right. |
| F9 | Lemma 1, heading; Sections 0-4 | items 3, 7, 8, 9, 10. | cosmetic. |
| F10 | Section 1 | The problem is never stated, and the names that Section 2 uses for the two classes of sets are meaningless for a reader. | cosmetic; item 13 is right. |

**Corrected texts.**

*Title.* "An elementary proof of a theorem of Bourgain on sets with A(Λ) = B\_0(Λ), with a uniform version and a result on sumsets".

*Section 1, before Theorem A.* "Pigno and Saeki asked whether (S) characterises Sidon sets if G is compact (Math. Z. 141 (1975) 83-91, definition (α) on p. 90, Remark (1) on p. 91). Bourgain proved: if E has (S) and D is dissociate, then
E ∩ D^k is a Sidon set for every k (Bull. Soc. Math. Belg. Sér. B 36 (1984) 171-191). I know this paper only through the review Zbl 0565.43006 and through Section 6 of the preprint IHES/M/85/11, where sets of Walsh functions w\_S, |S| ≤ r, are
given as an example. So 2 ⟹ 1 of Theorem B is Bourgain's theorem, in substance also with signs and in the form of Corollary B'. For letters in n disjoint sets, 1 ⟺ 3 is N. Th. Varopoulos' characterisation
of V-Sidon sets (Acta Math. 119 (1967) 51-112, Theorem 6.4.1; for two discrete sets J. Funct. Anal. 3 (1969) 321-335, Theorem 4.2). What is added here: an elementary self-contained proof, a uniform version (Theorem A), a corollary on sumsets (Corollary C), and a remark on the limits of this class (Proposition D)."

*Section 1, definition of B\_0 (to item 13).* Add after "and not B(Λ) ∩ c\_0(Λ)": "(these spaces can be different: Y. Katznelson, O. C. McGehee, C. R. Acad. Sci. Paris 280 (1975) 31-32)".

*Section 1, after Corollary B'.* "So (S) implies Sidon, in every compact abelian group, for subsets of $`E_1+\dots+E_d`$, where ..." (continue with the text of item 1), and mark the Walsh example "(Bourgain 1984)".

*Section 2, bullet 1.* "It gives a self-contained proof of the positive answer for sums of d dissociate sets (d-uniform hypergraphs) in every compact abelian group, when these sets are pairwise disjoint and their union is quasi-independent; for words without signs
this is Bourgain's theorem of 1984. By Proposition D ..."

*Section 2, last bullet.* The text of Part I of the author's list, with its third bullet (F\_2^∞) replaced by: "Theorem A is a uniform form of Bourgain's theorem. For quasi-independent B it can be deduced from his theorem in every compact abelian group: if there were no uniform constant, put suitable finite parts of (Λ ∖ Φ\_m) ∩ [B\_m]\_r into the m-th coordinate
of the group G^ℕ; by Lemma 1 the union has (S), but it is not Sidon. For families of bounded relation weight one uses free letters and Lemma 6 in addition. The proof given here does not use his theorem. The uniform statement, the families of bounded relation weight,
Corollary C and Proposition D I did not find in the sources that I could read."

*Section 9, add.* D. Rider, Randomly continuous functions and Sidon sets, Duke Math. J. 42 (1975) 759-764; S. W. Drury, Sur les ensembles de Sidon, C. R. Acad. Sci. Paris 271 (1970) 162-163; Varopoulos and Pigno-Saeki as above;
D. L. Salinger, N. Th. Varopoulos, Convolutions of measures and sets of analyticity, Math. Scand. 25 (1969) 5-18 (proof of Theorem 2: a Helson set contains no arbitrarily large sets A+A'); C. C. Graham, Non-Sidon sets in the support of a Fourier-Stieltjes transform,
Colloq. Math. 36 (1976) 269-273 (the same for Sidon sets, "arbitrarily large squares").

## 6. Protocol of the line-by-line reading

### 6.1 Theorem A, second sentence; letter sets of the examples

(0.1) and (0.2) are identities for formal words n in {-1,0,1}^I, so elements of order 2 or 3, repeated members, gamma in B and gamma = 0 make no difference. gamma + ⟨n⟩ is the word (n,1) of the family (B,gamma), of length <= r+1; W\_1(B,gamma) <= 2 W\_1(B) = 2.
The bound is attained (gamma = 0; or B = (gamma), 2gamma = 0). K\_r(Lambda) = 2K(Lambda, r+1, 1, 2), because |B|+1 <= 2|B|. Exact test: 1920 cases (t1).
Examples: {r\_i} is independent; hypergraph edges are words with distinct letters, S nonempty. {q^a : a >= 0} is quasi-independent for q >= 2 (leading term q^s > sum\_{a\<s} q^a). E\_1+...+E\_d: quasi-independence of the *disjoint* union is needed.

### 6.2 How Theorem A follows

|(Lambda \ Phi) cap [B]\_r| >= (K-|Phi|)|B|; one length j; the probability that the classes are injective on the support and the signs agree is j!/(2j)^j; W\_rho(V) = W\_rho(B) because Re(-b) = Re b; different g give different supports because gamma\_e = g.
Order of constants: c(j,rho) (independent of delta and C) -> c\_* -> (delta, Phi) -> delta\_2 = delta/(2C) -> r\_0 -> eta\_0, P -> (delta\_1, d\_1) -> theta -> d -> D = D\_0(j,d) -> K. No circle. For j = 1 put c = D = 1 (item 8).

### 6.3 Lemma 5

(4.7): only |a\_x| <= 1 survives; c\_x is absorbed in b'; |psi| <= 1. Step 1: the weighted approximation is correct (Hahn-Banach, analytic L with all derivatives 0 at 0, Stone-Weierstrass for e^{-kt}, k >= 1); alpha r\_0 = 1/8, Cauchy-Schwarz and (4.6) give the bound.
Step 2: Hölder with at most r\_0 factors. Step 3: a component without contact to supp b has at least two slots; free components can be placed in at most C d' ways because petals of one P'\_x are disjoint; f <= m/2; for f = m/2 all petals coincide in pairs of opposite signs and b = 0;
alpha\_x != beta\_x forces a pair with x != x', and (4.3) gives the factor delta\_1. The dependence (delta\_1, d\_1) = function of (delta\_2, j) is right, and no property of eps other than (4.3) is used. Second derivation: Section 7.

### 6.4 Corollary C

(i) If M is quasi-independent, a not in M and M u {a} is not quasi-independent, then the coefficient of a in a relation is +-1, so a is in {⟨n⟩}: at most 3^{|M|} elements, 0 included. Hence |B'| = k is possible (even 2k), and |A| <= 3^{k+|B|} gives |B| >= k. The elements of A cap B' are covered.
B\_1 cap B' is empty, so the k^2 sums are distinct (a coincidence is a relation with coefficients in {-1,0,1}); they are in [B\_1 u B']\_2; k^2 <= 2kK contradicts k > 2K. (ii) The extended binomial is convex and nondecreasing; eta|A| >= 2q gives the estimate; N = max{2q/eta, q(2/eta)^q}, eta <= 1.
A and A' may intersect, and coincidences among the sums do no harm, since pairs are counted.

### 6.5 Theorem R

L\_0 exists by Hahn-Banach, since the functional on the span of the F\_g is well defined and bounded by |||.||| (rotation omega -> conj omega in (6.1)). |||F o tau\_t||| = |||F||| by invariance in omega and x; the average over t exists because t -> F o tau\_t is norm continuous.
(6.2): support property from invariance; Bessel because |||.||| of a function of omega times a character is its L^1(Omega)-norm. k\_b(m) = (1/2) tau^{|m|} b^m (1 - i i^{sum m}): 1 - i i = 2 at e\_g, and 1 - i(-i) = 0 at -e\_g. For g in A the words with |m| = 1 are e\_g and -e\_{g'} with g' = -g (possibly g' = g if 2g = 0): killed.
Two different e\_g cannot represent the same g. So |lambda\_b(g) - tau kappa^2 b\_g| <= tau^2. |lambda\_b(H)| <= ||H|| by Fubini for phi x phi. tau = kappa^2/2 <= 1/2 gives kappa^4/4. Finite-model test with elements of order 2 and pairs g, -g: t2.

### 6.6 Theorem B

1 => 2: R* is bounded below, so R is onto (closed range theorem). 2 => 3: Theorem A with W\_1 = 1. 3 => 1: *Ordering*: inside B\_k there are at most Kk words with at most rKk incidences, so some letter lies in at most rK of them; hence at most floor(rK) classes with distinct last letters.
n^g is any chosen word of g; uniqueness is not needed. *(7.1)*: the words of A\_l are linearly independent over Z (last letters), so sigma\_a is a probability measure and int w^{n^g} d sigma\_a = a\_g/2; int N^t = 1 by quasi-independence; integration over t leaves n = n^g only; |n^g|+1 <= r+1.
(conj(a\_g) t^{n^g})\_g is uniform for fixed t. *End*: kappa = 1/(2^{r+1} r K) <= 1, constant 4(2^{r+1} r)^4 max(K,1)^4, depending only on r and K. 0 is not in A, as Theorem R requires.
**Corollary B'**: (gamma mu)^(chi) = mu^(chi - gamma), and f^(chi+gamma) = mu^(chi) for chi in Lambda - gamma: correct. Unions by Drury or by Theorem R with kappa = 1/(kC); the element 0 is treated separately. The E\_i may overlap.

### 6.7 Proposition D and remarks

{-e\_i} and {h\_i+e\_i} are independent (all relations over Z are trivial), -e\_i + (h\_i+e\_i) = h\_i, (S) and the Sidon constant pass between Gamma\_0 and Gamma\_0 + Z^(J): correct. The equivalence is for the statement over *all* G (as the text says); for the Cantor group {1,-1}^J with J countable gives again the
Cantor group. No such reduction is claimed for Z, rightly. E\_1 u E\_2 is Sidon as a union of two quasi-independent sets.
Distinct letters: example correct, wording see F5. Blocks: prod\_k(1 + (1/q) sum\_{v in Q\_k} Re(v conj w\_v)) >= 0, its expansion contains exactly the admissible n with weight (2q)^{-|n|}; supports of admissible words are the transversals used; correct with item 6. Digits: |a\_K| q'^K > sum\_{k\<K}(q'-1)q'^k.

### 6.8 Quoted theorems

Closed range, Hahn-Banach, Riesz representation, Stone-Weierstrass, Erdős-Rado, Kővári-Sós-Turán: used with their hypotheses. Drury and Rider are proved in the text. The description of Bourgain's preprint in Sections 2 and 9 agrees with the index text that I read; the comparison of Proposition 16 with Corollary C is right
(for |A| = |A'| = N, log d(A+A') can be of order N, so Proposition 16 gives no bound for general A, A').

### 6.9 Does it prove too much?

* *Sidon sets satisfy the conclusion of Theorem A*, with a direct proof: let N = |Lambda cap [B]\_r|, f = sum of these characters, R = prod(1 + rho Re b). Then (rho/2)^r N <= int f R~ <= ||f||\_p ||R||\_{p'} <= C' sqrt(p N) * 2C with p = max(2,|B|), so N <= const(Lambda, C) (2/rho)^{2r}|B|.
* *E+E, E infinite quasi-independent*: |Lambda cap [B]\_2| = |B|(|B|-1)/2, so (S) fails. Following the proof: many partners, Case B, a full K\_{2k,k} with random unimodular matrix (eps\_xy), sup norm ~ k^{3/2}, sum of moduli 2k^2: this is the classical example for V versus V~. No conflict.
* E+E is Λ(p) for all p with constants of order p, so there is no conflict with Λ(p) results; Λ(p) information alone says nothing on (S). Product and "fractional product" sets have more than linear growth for some B; the theorem says that (S) fails, and nothing known contradicts this.
* *Large squares.* C. C. Graham (Colloq. Math. 36 (1976), Theorem 1): if mu^ is not in c\_0(Gamma), then for some eps > 0 the set {|mu^| > eps} contains arbitrarily large squares A+A'; known consequence: it is not Sidon. Corollary C says that it does not even have (S). No conflict.
* *The necessary condition is not sufficient for Sidon* (support for the third bullet of Section 2). Let Λ\_k be N = k ceil(log k) random points of F\_2^k and Λ = union Λ\_{k\_i} in the direct sum, k\_i growing fast. If a points of Λ\_k are words of length <= r in b < a/2 letters, they satisfy k(a-b) linear conditions;
  the union bound (N^{r+1} 2^{-k/2})^a shows that this does not happen for k >= k(r). Subsets of size <= k/(2 log\_2 N) are independent. Together: |Λ cap [B]\_r| <= 5|B| + c(r) for *all* finite B and all r. But |Λ\_k|/k -> infinity, so Λ is not Sidon. (Whether this Λ has (S) I do not know.)

## 7. Second derivation of the critical step (Lemma 5)

Let 1 <= |I| = m < r\_0, f = prod\_{x in I} psi(S\_x)^{(-a\_x)}, J = int y^{b'} f(y) dy; then |int w^n d sigma| = 2^{-m}|J|.

**(i) b' != 0.** Choose v with k = b'\_v != 0, zeta in T with zeta^k = -1, and let R multiply y\_v by zeta. Then 2J = int y^{b'}(f(y) - f(Ry)) dy. psi is the nearest-point projection onto the unit disc, so it is 1-Lipschitz; v lies in at most one petal of each P'\_x, so |S\_x(Ry) - S\_x(y)| <= 2/sqrt(d').
Hence **|J| <= m/sqrt(d')**, and |int w^n d sigma| <= 1/(2 sqrt(d')). No moments, no condition on the signs.

**(ii) b' = 0.** (S\_x)\_{x in I} = sum of the vectors X\_{(x,p)} = d'^{-1/2} eps\_{xp} p(y) e\_x in C^m: at most m d' vectors, |X| <= d'^{-1/2}, mean 0; X\_{(x,p)} is independent of the family of all X\_{(x',p')} with p' cap p empty, and at most m(j-1) pairs (x',p') have p' cap p nonempty.
Covariances: E S\_x conj(S\_x') = d'^{-1} sum\_{p in P'\_x cap P'\_x'} eps\_{xp} conj(eps\_{x'p}), which is 1 for x = x' and at most delta\_1 in modulus for x != x' by (4.3); E S\_x S\_x' = 0. Let Z be Gaussian with these covariances, and G\_0 = (G\_x) independent standard complex Gaussians.
For h in C^3 with bounded derivatives, interpolation sqrt(t) S + sqrt(1-t) Z and Taylor expansion at the sum without the neighbours (Stein's method for bounded-degree dependency graphs) give
|E h(S) - E h(Z)| <= C(m,j) ||D^3 h|| d'^{-1/2} and |E h(Z) - E h(G\_0)| <= C(m) ||D^2 h|| delta\_1.
Take h(s) = prod psi\_eps(s\_x)^{(-a\_x)}, psi\_eps = psi * (radial mollifier of radius eps): |psi\_eps - psi| <= eps, ||D^2 h|| <= C/eps, ||D^3 h|| <= C/eps^2. psi\_eps commutes with rotations, so E h(G\_0) = prod E psi\_eps(G\_x)^{(+-)} = 0.
With eps = (delta\_1 + d'^{-1/2})^{1/3}: **|J| <= C(m,j)(delta\_1 + d'^{-1/2})^{1/3}**.

Together with |J| <= 1 for m >= r\_0 this is Lemma 5. It shows where each hypothesis enters: disjointness of the petals of one x in (i) and in the dependency graph, (4.3) only for b' = 0. It also confirms (b): E min(|G|,|G|^2) = 0.7715..., the text uses the lower bound 1/2.

## 8. Second derivation of Theorem B, 2 => 3, for r = 2

**Walsh functions.** r\_1, r\_2, ... Rademacher functions, Λ = {r\_u r\_v : uv in H} for a graph H on N, and sup\_B e(B)/|B| = infinity. I show: there is c\_0 > 0 such that for all delta > 0 and all finite Phi there are F in Λ \ Phi and p in C\_F with int p d nu >= c\_0||p|| for a probability measure nu with |nu^| <= delta off 0.
By Lemma 1, (S) fails. (Removing Phi does not change the hypothesis.) The choice of X', N'(x) and the signs is the dichotomy of Lemma 4 in a simpler form; sunflowers, Lemma 3, polynomial approximation, moments and Lemma 6 are not used.

*Graph.* Take B with e(B) > D|B|, remove vertices of degree <= D successively, and take a maximal cut: X, Y nonempty, |Y| <= |X|, every x in X has at least d = ceil(D/2) neighbours in Y; fix d of them, N(x).

*Signs.* Claim: for given delta\_1, d\_1 and large d there are X' in X, d' >= d\_1, N'(x) in N(x) of size d', eps\_xy = +-1 with (i) |sum\_{y in N'(x) cap N'(x')} eps\_xy eps\_x'y| <= delta\_1 d' for x != x', (ii) p = sum eps\_xy r\_x r\_y satisfies ||p|| <= 4 sqrt(d')|X'|.
Let theta <= delta\_1, theta log(2/theta) <= delta\_1^2/16, M = exp(delta\_1^2 d/8); partners: |N(x) cap N(x')| >= theta d. *At most M partners for each x*: random signs; expected number of partner pairs violating (i) <= |X| e^{-3 delta\_1^2 d/8} <= |X|/16;
||p|| > 3 sqrt(d)|X| has probability <= 2*4^{|X|} e^{-4.5|X|} < 1/4 (only 2^{|X|+|Y|} points); delete one x of each bad pair, |X'| >= 3|X|/4 (||p|| = max sum\_x |T\_x| decreases). *More than M partners of some x\_0*: by pigeonhole a set Q in N(x\_0), |Q| = k = ceil(theta d/2), is contained in N(x) for at least M(theta/2)^k >= 2k
points x; take 2k of them, N'(x) = Q, d' = k, random signs.

*Test function.* Phi\_x = prod\_{y in N'(x)} (1 + i eps\_xy r\_y/sqrt(d')), |Phi\_x| = (1+1/d')^{d'/2} <= sqrt(e); psi\_x = e^{-1/2} Im Phi\_x in [-1,1]; f = prod\_{x in X'}(1 + (1/2) r\_x psi\_x) >= 0, int f = 1.
int r\_x r\_y f = (1/2) E[r\_y psi\_x] = (1/2) e^{-1/2} eps\_xy/sqrt(d'), so **int p f = (1/2) e^{-1/2} sqrt(d')|X'| >= c\_0||p||, c\_0 = e^{-1/2}/8.**

*Coefficients.* f^(w\_I w\_J) = 2^{-m} E[w\_J prod\_{I} psi\_x], I in X', J in Y, m = |I|; all others vanish; for m = 0 only J empty gives a nonzero value. m >= r\_0: at most 2^{-r\_0}. J nonempty, m >= 1: flipping r\_y, y in J, changes each psi\_x by at most 2/sqrt(d'), so the coefficient is at most 2^{-m} m/sqrt(d') <= 1/(2 sqrt(d')).
J empty, 1 <= m < r\_0: Im Phi = (Phi - conj Phi)/2i, and for signs s in {1,-1}^I independence of the r\_y gives
E prod Phi\_x^{(s\_x)} = prod\_y (1 - d'^{-1} sum\_{x\<x', y in N'(x) cap N'(x')} s\_x s\_x' eps\_xy eps\_x'y + O(2^m d'^{-2})) = 1 + O\_m(delta\_1 + 1/d') by (i); since sum\_s prod s\_x = 0, the coefficient is O\_m(delta\_1 + 1/d'). Choose r\_0, then delta\_1, d\_1. QED

**All quasi-independent E, r = 2.** With letters z\_x, y\_v on the torus take Phi^1\_x = prod\_v(1 + i Re(eps\_xv y\_v)/sqrt(d')), Phi^2\_x = prod\_v(1 + i Im(eps\_xv y\_v)/sqrt(d')), psi\_x = (2e)^{-1/2}(Im Phi^1\_x + i Im Phi^2\_x). Then |psi\_x| <= 1, E[conj(eps\_xv y\_v) psi\_x] = (2e)^{-1/2}/sqrt(d') exactly, and the three cases are the same (exact test t7).
Lemma 6 transfers the result to G. So for r = 2 Theorem A is confirmed in every group by a computation that avoids sunflowers, the polynomial approximation and the moments of Lemma 5.

## 9. Numerical tests (programs in `checks/audit-b`). Numerical evidence is not proof.

* t1\_exact.py: (0.1), (0.2), gamma + [B]\_r in [(B,gamma)]\_{r+1} in exact arithmetic, orders 2, 3, 4, ..., gamma = 0, gamma in +-B; Section 5 (i), (ii); ordering of Section 7. Passed.
* t2\_rider.py: Section 6 on finite groups (2),(2,2),(3),(4),(5),(6),(2,3),(7),(2,2,2) with elements of order 2 and pairs g, -g: (6.2), K\_b, ||lambda\_b|| <= 1, error <= tau^2. Passed.
* t3\_lemma5.py: Monte Carlo for Lemma 5, three types of petal systems, d' = 4, 16, 64: b' != 0 below m/sqrt(d'); b' = 0 decreases with the correlations. Consistent.
* t4\_walsh.py: the function f of Section 8 by complete enumeration, Hadamard signs d = 4, 8, 16 and overlapping neighbourhoods: int p f as stated, ratio 0.19 to 0.34, largest nontrivial coefficient decreasing. Consistent.
* t5\_sec7.py: Lemma 3; Lemma 6 and the identity before (7.1) on six small groups, also for families with relations. Passed.
* t6\_gluing.py: relabelling b -> b+g of Section 4.3 (3942 random cases); block transfer of Section 4.2 for families with relations. Passed.
* t7\_torus\_r2.py: torus version of Section 8, exact integration, d' = 2,...,6. Passed.
* t8\_product.py: the inequality sum ||q\_m|| <= pi ||q|| of Section 4.1 by enumeration (4000 random cases; the constant pi is attained in the limit). Passed.

## 10. Literature: what I read, and where

* S. Hartman, review Zbl 0565.43006: complete (3.1).
* J. Bourgain, preprint IHES/M/85/11 (Feb. 1985; Lecture Notes in Math. 1153, 96-127): text in a search index, formulas garbled (the file itself could not be opened). Section 6: definition of (S), "permits to settle the question in the tensor-product case, for instance if G = {1,-1}^N ... and Λ is contained in a set of
  Walshes {w\_S; |S| <= r} of bounded length r"; "Most of the content of this section appears in [4], containing partial solutions"; Lemma 6 with (*), Prop. 14, 15 ("see [32] or [11] again"), 16. Definition 4, Theorem 4, Lemma 2, Corollary 6.
* L. Pigno, S. Saeki, Math. Z. 141 (1975) 83-91 (open scan, GDZ Göttingen): p. 90: "We call Ê a Riesz set of type 0 if M\_0(G)^|Ê = M\_a(G)^|Ê (α)"; "every Sidon set in a discrete abelian group has property (α)"; p. 91, Corollary 4, and "Remarks. (1) We do not know whether or not property (α) characterizes Sidon sets if G is compact."
  No result on sums of sets. The notion is already in Bull. Amer. Math. Soc. 79 (1973) 800-801.
* N. Th. Varopoulos, Acta Math. 119 (1967) 51-112, Ch. 6 § 4 (pp. 88-90): E is an S\_λ subset of K\_1 x ... x K\_n if |E cap F\_1 x ... x F\_n| <= λm whenever |F\_j| = m. Theorem 6.4.1: for countable compact E: V-Sidon <=> S\_λ for some λ <=> locally l-free for some l. The lemma "S\_λ => locally nλ-free" is the peeling of Section 7. K\_1,...,K\_n are realised
  as disjoint sets with Kronecker union (p. 88).
* N. Th. Varopoulos, Tensor algebras over discrete spaces, J. Funct. Anal. 3 (1969) 321-335 (publisher's text in a search index, formulas garbled): E subset D\_1 x D\_2 (discrete) is an S\_λ-set if |E cap F\_1 x F\_2| <= λ|F\_1| whenever |F\_1| = |F\_2|. Theorem 4.2: E is V-Sidon <=> E is an
  S\_λ-set for some λ ("a trivial modification of the proof of Theorem 6.4.1"). Before it: if D\_1, D\_2 subset Γ are disjoint and D\_1 u D\_2 is an ε\_0-Kronecker set or a K\_p set, then E is V-Sidon <=> its image in D\_1+D\_2 is a Sidon set of Γ. The Rademacher functions are a K\_2 set.
* D. L. Salinger, N. Th. Varopoulos, Math. Scand. 25 (1969) 5-18 (open journal): proof of Theorem 2 (pp. 8-9): Helson sets contain no arbitrarily large X\_n + Y\_n; Theorem 3: compact sets with X\_n + Y\_n in E for all n are sets of analyticity; Proposition 3: extraction of nearly independent pairs.
* D. L. Salinger, Studia Math. 36 (1970) 259-267 (text in a search index): Theorem 2.2: if |E cap S\_n| >= n^{2-ε\_n} for n-squares S\_n, ε\_n -> 0, then E is a set of analyticity for the tensor algebra; Proposition 2.3 is Kővári-Sós-Turán. This is the pattern of Section 5 (ii).
* C. C. Graham, Colloq. Math. 36 (1976) 269-273 (text in a search index), p. 269: definition of "arbitrarily large squares" in Γ; a set of the form {|mu^| > eps} that contains arbitrarily large squares "is a set of analyticity, and so is not a Sidon set" (after Salinger-Varopoulos; the argument is general); Theorem 1, see 6.9.
* C. C. Graham, O. C. McGehee, Essays in Commutative Harmonic Analysis (1979), Ch. 13 (publisher's text in a search index): "Perhaps A(E) = C\_0(E) whenever A(E) = B\_0(E)"; the tilde problem; that B(E) cap c\_0(E) can be larger than B\_0(E) is attributed to Katznelson and McGehee.
  Ch. 12 (Tilde algebras): not accessible; it may contain an analogue of Corollary C for the stronger condition A(E) = B(E) cap c\_0(E).
* B. Host, J.-F. Méla, F. Parreau, Analyse harmonique des mesures, Astérisque 135-136 (1986) (Numdam text): Ch. II, Prop. 11: a Sidon set contains no product AB of two infinite sets. Ch. VI, 2.2: the example of Y. Katznelson and O. C. McGehee (C. R. Acad. Sci. Paris 280 (1975) 31-32;
  the note itself not read), with a proof for all infinite compact abelian groups. Nothing on the problem of Pigno and Saeki.
* L. T. Ramsey, Comparisons of Sidon and I\_0 sets (1995), p. 5: same definition of B\_0(E); it is unknown whether the sets with A(E) = B\_0(E) form an F\_σ class. So the problem was regarded as open in 1995.
* R. C. Blei, Trans. Amer. Math. Soc. 193 (1974) 55-65 (abstract only): a set E in his class P(Γ) is Sidon iff A~(E) = A(E). This is a partial result on the tilde problem, not on (S).
* C. C. Graham, K. E. Hare, Interpolation and Sidon Sets for Compact Groups (2013): only the open back matter; neither [Bo84] nor Pigno-Saeki 1975 is in the bibliography, and the index has no entry for the problem.
* Citations of Pigno-Saeki 1975 and of the LNM 1153 paper in OpenAlex: by title, nothing on this question after 1985. zbMATH: "Riesz set of type 0" occurs in one later record only (P. N. Dowling, M. A. Robdera, J. Math. Anal. Appl. 323 (2006) 1300-1310; vector measures; review read, nothing on the problem).

Not accessible: [Bo84] itself; López-Ross, Sidon Sets, p. 165; Graham-McGehee, Ch. 12; the text of Graham-Hare. "Not found" above means: not found in the sources listed here.

**Are Sections 2 and 9 fair to Bourgain?** Honest, but they understate him. The audited version calls the preprint "a sketch for r = 2" and does not say that the preprint itself declares the case of Walsh functions of bounded length settled; according to the review the 1984 paper contains the case of every k. With Part I of the author's list and the texts of Section 5 of this report the presentation is fair.

## 11. Remarks on the work

One of my own tests (t3) first counted a term twice and seemed to contradict the bound in Section 7(i); the program was wrong, not the text; it is corrected.
