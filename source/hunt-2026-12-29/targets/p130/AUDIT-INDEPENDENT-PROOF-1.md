*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version of `INDEPENDENT-PROOF.md`, Sections 0 to 3 and 5 to 7; the other sections were given to another auditor. Its corrections P3, P4 and P6 are carried out in `INDEPENDENT-PROOF.md`. In place of P1, P2, P5 and P7 the text has the equivalent supplements and heading of the second report (T1 to T3 there). On the sheet of P130 S1 is carried out, S2 together with S2 of the second report in one short sentence, and in place of S3 the sheet has one sentence on both audits. The programs are in `checks/independent-proof-audit-1`. sha256 of the original report: 8dca96d23024a4863014636d529f477ddc16ecdef6f3c33d1be5992a5baf0bca.*

# Outside audit of the second proof for P130, Part 1 (Sections 0-3, 5, 6, 7)

Date: 31 December 2026. AI agent; no human has checked this report.

Object: `INDEPENDENT-PROOF.md`, 89358 bytes, sha256 `95de5f810a007f6e227995cb2fcb774319215baf3ef395ee9839288a4878f89f` (checked; the file in the public repository at commit 527d7431 has the same hash).

Also read: the sheet of P130 (`problem.tex`); at the end, and only for the comparison of the statements, Sections 0 and 1 of `RESULT.md` (a text search also showed me a few single lines of its later sections, among them the proof of its Corollary 1). I did not read any other report on this text, and I formed my opinion before I looked at the author's programs.

## 1. Result

**Theorem 1 of the text is proved.** I re-derived every line of Sections 0-3, 5, 6 by hand and found no error, no gap, no circular choice of constants and no hidden assumption. Section 4 (Proposition 4.2) and Appendix A belong to the other auditor; I read both completely, because Theorem 1 depends on Section 4. I found no error there, and the interface is right.

**Verdict for my part as a whole: VALID** (for the proof of Theorem 1, given Proposition 4.2). The remarks in Section 7 are VALID WITH MINOR FIXES. No correction is needed for the proof.

**What has to be corrected is the sentence on the sheet, not the proof.** Three points, all small, and all three can be repaired completely (Section 3 below):

* F1. The sheet states Theorem 1 with probability at least 1 - C eps^{1/100} for *every* M > d/r. The second proof as written gives 1 - C eps^kappa with kappa = min{1/20, (M-d)/10}. For d \< M \< d + 1/10 this is weaker than the sheet. Repair: use two exponents, b\_x = eps^{-1/20} \<x>^{d+kappa}. Then the same proof gives 1 - C eps^{1/20} for every M > d. I checked every place where kappa occurs.
* F2. The last sentence of Theorem 1 on the sheet ("For a fixed system (eps = 1) and almost every v ... for all small A > 0", Corollary 1 of the first proof) is not stated in the second proof. It follows from Theorem 1 of the text by scaling and Borel-Cantelli in a few lines, which I give.
* F3. The sheet says that the product of all small divisors along a tree costs "only a small power of w\_x/eps per node". That is not what is proved, and read literally it is false: the cost is the factor w\_x^d *and* a small power of w\_x/eps per node. This factor is the reason for the condition M > d.

## 2. Verdicts

| item | verdict |
|---|---|
| Section 0: statement of Theorem 1, constants, conventions, (0.2) | VALID |
| 1.1-1.5: coordinates, bracket (1.2), algebra, (1.3), (1.4), (1.5) | VALID |
| Definition 2.1, weights, families, joining | VALID |
| Lemma 2.2 | VALID |
| 2.5 (families for {f,F}, D\_E f, {Q,F}; the factors 1/M\_T(j)) | VALID |
| Lemma 2.3 (three inequalities) | VALID |
| 2.6 (rooted version) | VALID |
| (3.1), definition of the step (3.2)-(3.4) | VALID |
| Lemma 3.1 (cancellation of the resonant terms) | VALID |
| Lemma 3.2 ((T1)-(T4) are inherited; table of joinings and marks) | VALID |
| Lemma 3.3 (estimate of one step) | VALID |
| Lemma 3.4 (number of marks) | VALID (equality holds) |
| 3.5 (iteration), (3.5), (3.6) | VALID |
| Proposition 3.5 (items 1, 2, 3) | VALID |
| Lemma 5.1, compactness of the finite volume good sets | VALID |
| (5.1), (5.2) | VALID |
| Proposition 5.2 (items 1, 2) | VALID |
| Lemma 6.1 (injectivity of omega -> omega + U) | VALID |
| Lemma 6.2 (sum of all derivatives, determinant) | VALID |
| 6.3 (measure of the image) | VALID |
| 6.4 (limit N -> infinity, end of the proof of Theorem 1) | VALID |
| **Theorem 1** (given Proposition 4.2) | VALID |
| 7.1 (what is settled) | VALID; two additions recommended (P1, P2) |
| 7.2, 7.3 | VALID |
| 7.4 (credits) | VALID WITH MINOR FIXES (P4) |
| 7.5 (computer checks) | VALID WITH MINOR FIXES (P3) |
| *not my part, read only:* Section 4, Proposition 4.2; Appendix A | no error found |
| **My part as a whole** | **VALID** |

## 3. Findings and corrections

Each old text below occurs exactly once in the file named (tested by a program). P1, P2 and P5 are additions by the auditor and not part of the blind second proof. If the collection wants to describe the blind proof alone, use the second variant of S2.

**F1 (sheet against text; minor; repair complete).** kappa enters in two different roles: as the power of eps in the probability and as the power of \<x> which is lost. Only the second one has to be small when M is close to d. Put kappa\_0 = 1/20, keep kappa = min{1/20,(M-d)/10}, and take b\_x = eps^{-kappa\_0} \<x>^{d+kappa}. Then:

* (1.3) is unchanged, because b\_x/b\_x' does not contain eps. Sections 2 and 3 use b only through (1.3).
* Section 4: 4.1(c) holds with probability 1 - C\_kappa eps^{kappa\_0}. In Lemma 4.3 and in 4.6(d), Case II, the factor becomes eps^{kappa\_0} \<x>^{-d-kappa}, which is still summable. vartheta, vartheta\_1, c\_1, varrho, h, c\_0 do not change. With nu\_\* = floor(kappa\_0 log(1/eps)/(2 C\_4)) the first item of 4.7 is at most (kappa\_0/2) log(1/eps) #V. So the right side of (4.1) is sum\_v (kappa\_0 log(1/eps) + kappa log\<x(v)>), and p\_1 = O(eps^{kappa\_0}).
* Lemma 5.1: the two parts of (G3) fail with probability at most C eps^{kappa\_0} and C eps^{1-kappa\_0}.
* (5.1): the factors become eps^{1-3 kappa\_0} \<x>^{-(M-d-3 kappa)} and eps^{1-5 kappa\_0} \<x>^{-q}, with 1 - 5 kappa\_0 = 3/4, so (5.2) is unchanged. In Proposition 5.2.1 the power is eps^{2-5 kappa\_0} \<= eps. In Lemma 6.1 it is eps^{-4 kappa\_0} \<x>^{4 kappa}. In Lemma 6.2(b), eps a\_j^2 Y \<= eps^{1-kappa\_0} \<j>^{-(M-d-kappa)} \<= 1.
* p\_3 = O(eps^{1/4}) as before. Hence p(eps) = O(eps^{1/20}) for every M > d, with a constant that depends on M.

*P1 and P2 together, file `INDEPENDENT-PROOF.md`.*

Old text:
```
Hence the weaker versions which were also asked for are contained in Theorem 1.
```
New text:
```
Hence the weaker versions which were also asked for are contained in Theorem 1.
* *The power of ε in p(ε)* (added after an outside audit). For M < d+½ the exponent κ is smaller than 1/20. This can be avoided, because κ has two roles which can be separated. Let κ be as in Section 5, κ<sub>0</sub> := 1/20 and b<sub>x</sub> := ε<sup>−κ₀</sup>⟨x⟩<sup>d+κ</sup>; this b satisfies (1.3). In Section 4 replace ε<sup>κ</sup> by ε<sup>κ₀</sup> everywhere, keep the powers of ⟨x⟩ and the parameters ϑ, ϑ<sub>1</sub>, put ν<sub>\*</sub> := ⌊κ<sub>0</sub> log(1/ε)/(2C<sub>4</sub>)⌋ and replace the right side of (4.1) by Σ<sub>v</sub>(κ<sub>0</sub> log(1/ε) + κ log⟨x(v)⟩). The proof is the same and gives p<sub>1</sub>(ε) = O(ε<sup>κ₀</sup>). In Sections 5 and 6 every power of ε<sup>κ</sup> becomes the same power of ε<sup>κ₀</sup>, and the powers of ⟨x⟩ do not change; all inequalities remain true, since 1−5κ<sub>0</sub> = ¾. So Theorem 1 holds with p(ε) = Cε<sup>1/20</sup> for every M > d, where C depends on M.
* *A fixed system and small actions* (added after an outside audit). Let the coupling constant be 1. For 0 < A ≤ 1 the substitution z = A<sup>1/2</sup>ζ turns the system into (0.1) for ζ with ε = A and with A<sup>−2</sup>P<sub>x</sub>(A<sup>1/2</sup>ζ) in place of P<sub>x</sub>; a coefficient of degree n is multiplied by A<sup>n/2−2</sup> ≤ 1, so Theorem 1 applies and gives a set 𝒱(A) with ℙ(v ∉ 𝒱(A)) ≤ CA<sup>κ</sup>. Let m = ⌈2/κ⌉ and A<sub>n</sub> = n<sup>−m</sup>. Since Σ<sub>n</sub>A<sub>n</sub><sup>κ</sup> < ∞, almost every v lies in 𝒱(A<sub>n</sub>) for all n ≥ n<sub>0</sub>(v). If A<sub>n+1</sub> < A ≤ A<sub>n</sub> and n ≥ n<sub>0</sub>(v), then 1 ≤ A<sub>n</sub>/A ≤ (1+1/n)<sup>m</sup> ≤ 1+CA<sup>1/m</sup>. So for almost every v and for all small A > 0 the fixed system has an invariant torus of full dimension with |z<sub>j</sub>|² = A⟨j⟩<sup>−M</sup>(1+O(A<sup>1/m</sup>)) uniformly in j.
```

**F2 (sheet against text; minor; repair complete).** See the second bullet of the new text above. (The argument is standard; the first proof derives its Corollary 1 in the same way.) Check of the scaling: dP/d zbar\_j (A^{1/2} zeta) = A^{3/2} d P\~/d zetabar\_j with P\~ = A^{-2} P(A^{1/2} .), so i zeta'\_j = v\_j zeta\_j + A dP\~/d zetabar\_j. The constants of Theorem 1 do not depend on the family (P\_x), which is needed here because P\~ depends on A.

**F3 (sheet; wording; minor).** From (5.1) and the weights: the product of 1/|\<k\_alpha,omega>| over all marks of a tree is at most C^{|T|} prod\_v eps^{-3 kappa} \<x(v)>^{d+3 kappa} (derivation D3 below). A factor \<x>^d per node cannot be avoided: among the about N^d divisors omega\_x - omega\_{x+e\_1} with |x| of order N the smallest one is typically of order N^{-d}, and a tree with one node has this divisor.

*S1, the sheet of P130.* Old text:
```
costs only a small power of \(w_x/\varepsilon\) per node
```
New text:
```
costs only the factor \(w_x^d\) and a small power of \(w_x/\varepsilon\) per node
```
*S2, the sheet of P130.* Old text:
```
An AI agent that was given only the statement of Theorem~1 for \(r=1\) found a different proof.
```
New text, if P1/P2 is inserted into the text:
```
An AI agent that was given only the statement of Theorem~1 for \(r=1\) found a different proof, with \(1-C\varepsilon^{1/20}\) in place of \(1-C\varepsilon^{1/100}\).
```
New text, if P1/P2 is not inserted:
```
An AI agent that was given only the first statement of Theorem~1 (tori for small \(\varepsilon\)) for \(r=1\) found a different proof, with the probability \(1-C\varepsilon^{\kappa}\), \(\kappa=\min\{\frac1{20},\frac{M-d}{10}\}\).
```

*S3, the sheet of P130 (only for my part; to be completed with the other auditor's result).* Old text:
```
for all trees at once. The coordinating AI agent read it line by line and found no gap.
```
New text:
```
for all trees at once. The coordinating AI agent read it line by line and found no gap; an outside AI agent audited Sections 0--3 and 5--7 and found no gap (31~December 2026).
```

**F4 (7.5(b); weaker than the truth; trivial).** The coefficient of zeta^n in U\_j is homogeneous in omega of degree *exactly* -(n-1), by Lemma 3.4 with equality, or by the scaling (omega, eps) -> (lambda omega, lambda eps). The output of the author's own `pole_order.py` shows this for n \<= 4 (I ran it with factors 1, 2, 3), and my program shows it for explicit trees.

*P3, file `INDEPENDENT-PROOF.md`.* Old text:
```
a sum of functions of ω which are homogeneous of degrees between −(n−1) and 0, in accordance with Proposition 3.5.3.
```
New text:
```
homogeneous in ω of degree exactly −(n−1), in accordance with Lemma 3.4 (where equality holds) and with the scaling (ω,ε) → (λω,λε).
```

**F5 (7.4; credit; minor).** The author says that he read the introduction of arXiv:2610.22072v4. Section 1.4.2 of that introduction already announces: prescribe the frequencies, construct a counterterm by a Newton iteration, solve for the frequencies in terms of the potential, a term of order k has a tree with k vertices. The details here are different (that paper estimates conditional probabilities for the dependent frequencies; here omega is uniform and the laws are compared by a determinant), but the source should be named.

*P4, file `INDEPENDENT-PROOF.md`.* Old text:
```
that paper mentions for lattices only a result with site dependent coupling strengths (arXiv:2508.13501).
```
New text:
```
that paper mentions for lattices only a result with site dependent coupling strengths (arXiv:2508.13501). Its introduction (1.4.2) also announces the strategy to prescribe the frequencies, to construct a counterterm by a Newton iteration and to recover the frequencies from the potential, with one tree vertex per order; so this general strategy is not new here.
```

**F6 (optional; not an error).** The text does not say that the solutions are almost periodic, and the first proof states more regularity (its items (iii) and (v)). Both follow at once from (5.2).

*P5, file `INDEPENDENT-PROOF.md`.* Old text:
```
* Nothing is claimed about the measure (in phase space) of the union of the tori, or about the stability of the tori.
```
New text:
```
* *Regularity.* Since |k<sub>T</sub>+e<sub>j</sub>|<sub>1</sub> ≤ D|T|, the bound (5.2) stays true with an additional factor e<sup>sDn</sup> for every fixed s > 0 and ε ≤ ε<sub>0</sub>(s). So K<sub>j</sub>(θ) = a<sub>j</sub>e<sup>−iθ<sub>j</sub></sup>(1+Σ<sub>k</sub>g<sub>j,k</sub>e<sup>i⟨k,θ⟩</sup>) with Σ<sub>k</sub>|g<sub>j,k</sub>|e<sup>s|k|₁</sup> ≤ Cε<sup>1/2</sup> for all j. In particular every function t ↦ K<sub>j</sub>(θ+tω) is almost periodic and extends to a bounded holomorphic function in the strip |Im t| < s.
* Nothing is claimed about the measure (in phase space) of the union of the tori, or about the stability of the tori.
```

**F7 (wording in the "Idea of the proof"; trivial; not used).** The union bound (4.3) alone gives a loss e^C per node in each of the about log\_2|T| scales, also at nodes near the origin. That only about log\<x> scales matter at a node x needs (4.6) (or Appendix A).

*P6, file `INDEPENDENT-PROOF.md`.* Old text:
```
(This alone would give the claim for $`M>M_0(d,R,D)`$.)
```
New text:
```
(Together with (4.6), by which only about log⟨x⟩ scales matter at a node x, this would give the claim for $`M>M_0(d,R,D)`$; see also Appendix A.)
```

**F8 (heading; precision; trivial).** Theorem 1 of `RESULT.md` treats general action sequences and states a rate for the probability. The case that is proved a second time should be named exactly.

*P7, file `INDEPENDENT-PROOF.md`.* Old text:
```
(Theorem 1 of `RESULT.md` for couplings of degree at least four, that is r = 1, with M > d)
```
New text:
```
(Theorem 1 of `RESULT.md` for couplings of degree at least four, that is r = 1, and for the actions ⟨j⟩<sup>−M</sup>, M > d)
```

## 4. Line by line

**Section 0.** The quantifiers are right: the family (P\_x) and eps are fixed first, then the set of v. The constants depend on (d,R,D,M) only. ||x|-|x'|| \<= |x-x'| gives (0.2). Any norm with |j| >= 1 for j != 0 can be used: only #B(0,rho) \<= C rho^d and the Lipschitz property of \<x> enter. So the maximum norm of the first proof is covered.

**Section 1.** (1.2) recomputed, sign right; Hamilton's equation is z'\_j = {z\_j,H}. sum (omega\_j+u\_j)|z\_j|^2 = N + Q + (function of u). (1.3) for b\_x = eps^{-kappa}\<x>^{d+kappa}: the quotient is at most (1+2R)^{d+1} \<= Gamma. (1.4): mean value theorem. (1.5): ||(1+y)^{1/2}||\_{1/2} = 2 - 2^{-1/2}; four of the factors a\_j give Gamma^2 a\_x^4, the others are \<= 1. Here degree >= 4 is used.

**Section 2.** Lemma 2.2: W(T)W(T')/W(T'') = max(a\_\*(T)^2,a\_\*(T')^2)/min(b^\*(T),b^\*(T')), and each of the needed inequalities uses only |x(v)-j| \<= R and |x(v)-x(v')| \<= 2R. 2.5: the k(v)\_j are distributed over the nodes exactly, the y\_j- and u\_j-derivatives in equal parts 1/M\_T(j); the sums over v, v' give back the function. Isomorphic trees cause no miscounting, because the sums run over named nodes of fixed representatives. Lemma 2.3: in both cases (T contains x, T' contains x) the outer sum carries the sum over j and the inner one the supremum over j; both products are at most p q times the norms. 2.6: the site l lies in Lambda because x(v') lies in Lambda°.

**Section 3.** (3.1): {N,F} = -omega.d\_theta F, and F\_{T^iota} = f\_T/(i\<k\_T,omega>), so {N,F} = -f. The mark costs 1/b\_\*(T), which is what the norm with the sharp sign records.

*Lemma 3.1.* Recomputed degree by degree. D\_E Q = E uses that E is linear in y. In degree 1, \<[D\_{E\_1}G]\_1> contains only u\_l (harmless) and derivatives of \<G>\_{uy}, which are O(zeta^{2^{nu+1}}). In the terms u\_l y\_j only -\<D\_{E\_2}G>\_{uy} remains, of the same order. (I2) is used for the function and not for the single trees, and this is what is proved.

*Lemma 3.2.* I recomputed the table. Every edge of step nu is one of at most three inner edges of a nu-block, or it joins one nu-block to the rest.

*Lemma 3.3.* The powers of delta are 2 for E\_1^\*, 4 for R\_1, 6 for E\_2 and {Q,F}, 8 at the end. p^p \<= e^p p!. The norm of G+P enters only through eta \<= 1. q stays bounded by 16/delta because F and E are measured at level 4.

*3.5.* beta\_0 is chosen after C\_1 and C\_Pi, which do not depend on it. No constant depends on eps, although b does.

*Proposition 3.5.* (3.6) is right: at y = u = 0 the theta-derivatives of Phi H^(0) vanish and the y\_l-derivative is omega\_l a\_l^2. Phi is a homomorphism, so (3.6) with f = z\_j is the equation of motion with v = omega + U. The numbers c\_T do not depend on Lambda, because the recursion for a tree uses only subtrees and the numbers M\_T(j), and all sites j that occur lie in Lambda. One point is easy to overlook and is treated correctly: for u\_j the text uses X f = -D\_E f. The family bracket {f,F} of a function f of u alone is zero only after summation over the trees; if one kept it, U\_j would contain superfluous trees with k\_T != 0.

**Section 5.** Lemma 5.1: E(X^{-2}; |X| >= delta) \<= 4/delta is right, and the sum over j converges because 2M - d - kappa > d. The finite volume sets are compact, because on the closed set (G1) every lambda(alpha) is continuous. (5.1): Proposition 4.2 is applied twice, for iota = 0 and 1. Proposition 5.2.1: 2(M-d-3kappa) + d + kappa = 2M - d - 5kappa >= M. *Infinite volume:* all series converge absolutely in the norm "sum of the moduli of the Fourier coefficients", the coefficients c\_T are the same for all volumes, and for fixed j the equation contains finitely many sites. So K solves the infinite system, for every theta. *Topology:* K is continuous and injective from a compact space to a Hausdorff space, hence a homeomorphism onto its image. All components of omega are rationally independent, so the torus is of full dimension.

**Section 6 (the most important point of this audit).** The answer to the main question is yes: the original random frequencies v lie in the good set with probability at least 1 - p(eps), uniformly in the volume.

*Lemma 6.1.* Only one factor b\_\*(alpha\_s) occurs twice, and the product of all exponentials is bounded by (G2) for omega and for omega'. The good set need not be convex, since the difference is estimated directly and not along a segment. The Lipschitz constant of U in the maximum norm is at most C\_2 eps.

*Lemma 6.2.* A small Lipschitz constant alone would not control a determinant in N dimensions; what is needed and proved is that the sum of *all* |dU\_j/d omega\_l| is small, uniformly in N. In (a) q n\_1 >= d+1. In (b) p \<= n-1 is essential (see D4).

*6.3.* The loss at the boundary of the cube is sum\_j C eps \<j>^{-M} \<= C eps. The change of variables is applied to an injective map with nonvanishing determinant on a compact set.

*6.4.* The limit argument is complete: every condition of the good set is closed and involves finitely many coordinates, and the tails of U are uniformly small. P(limsup V\_N) >= limsup P(V\_N) holds on a probability space.

**Section 7.** 7.1: the remark on more general profiles a\_j is right (I checked each use of a\_j). 7.2: right; the items 2-5 of 4.6(c) give e^{n+3n+n+n}. 7.3: the four delicate steps are right (items 1 and 4 in D1-D4 below; items 2 and 3 read in Section 4). The bibliographic data of 7.4 are right as far as I could check them (arXiv records and Crossref; Problem 1 of arXiv:1212.4559 and Theorem 1.2 of arXiv:2610.22072v4 read). The sentence of the Illinois J. Math. paper of 2006 I could not check, because the publisher's page blocks automatic access.

## 5. Second derivations of the critical steps

**D1. Number of marks (Lemma 3.4), by counting.** In a tree of G, P, R, E let e\_F and e\_E be the numbers of edges which come from brackets with an F and from D\_E, and let n\_Q be the number of times that {Q,F} was used. Every F that was created carries exactly one new mark, and it was used exactly once, in a bracket or in {Q,F}. So #marks = e\_F + n\_Q and |T| - 1 = e\_F + e\_E. The degree in u is q = n\_Q - e\_E, because {Q,F} adds one u and D\_E removes one. Hence #marks = |T| - 1 + q, with equality. For the rooted tree of u\_j the root is not counted, so |T| = e\_F + e\_E and q = 1 + n\_Q - e\_E, which gives again #marks = |T| - 1 + q. For U\_j (q = 0) this is |T| - 1; for K\_j it is |T|.

**D2. (T4), by charging.** Charge every edge of step nu' to a nu'-block: an inner edge to its block, a joining edge to the block that is attached. A block is charged at most 3 + 1 times, the nu'-blocks are disjoint and have at least 2^{nu'} nodes each. So there are at most 4|T| 2^{-nu'} edges of step nu' in T. If alpha is a mark of index nu > nu', it is a union of complete trees of level nu, so the same count holds inside alpha; for nu' = nu there are at most 3 edges, and |alpha| >= 2^nu.

**D3. Weights, without norms.** Claim: for a tree of G, P, R, E and a monomial of u-degree q,

b^\*(T) prod\_marks b\_\*(alpha) \<= Gamma^{2|T|+q} prod\_v b\_{x(v)} prod\_j b\_j^{q\_j}; for a tree of F the same holds with b^\*(T)/b\_\*(T) in place of b^\*(T). (One factor Gamma for each joining and for each use of {Q,F}; by D1 these are at most 2|T|+q.) Induction: a new mark multiplies by b\_\*(T). In {f,F} one needs b\_\*(T')/min(b^\*(T),b^\*(T')) \<= Gamma, in D\_E f one needs b\_j/min(b^\*(T),b^\*(T')) \<= Gamma, in {Q,F} one needs b\_\*(T) \<= Gamma b\_j; all three hold because the two trees meet within distance 2R at the site j. For U\_j this gives prod\_marks b\_\*(alpha) \<= Gamma^{2|T|} b\_j^{-1} prod\_{v != o} b\_{x(v)}. So the worst divisors cost b\_x, that is \<x>^{d+kappa}, once per node, and M > d is what is needed.

**D4. Lemma 6.2(b), by expectation and without the maximum Y.** Let |T| = n \< n\_1, p = #marks \<= n-1, delta\_j = eps^kappa \<j>^{-d-kappa}. If all |X\_i| >= delta\_j, then sum\_l |d\_l d'\_T| \<= C delta\_j^{-(p-1)} max\_i |X\_i|^{-2}, and E(max\_i |X\_i|^{-2}; |X\_i| >= delta\_j) \<= C/delta\_j. With |c\_T| \<= C \<j>^{-Mn} the expectation of the contribution of T is at most C eps^n \<j>^{-Mn} delta\_j^{-(n-1)} = C eps^{n-(n-1)kappa} \<j>^{-M-(n-1)(M-d-kappa)}. This is summable over j for every M > d, and n >= 2, so the sum of all these terms is at most eps except with probability C eps^{1-kappa}. With p = n marks the exponent would be -n(M-d-kappa), which is not summable for n = 2 and M close to d. So D1 is really needed here. The worst case bound for both factors (without expectation) would need 2M - 2d - 2kappa > d, that is M > 3d/2.

**D5. The shift U, by exactness.** For fixed values u = U the substitution given by Phi is a composition of time-one maps of Hamiltonian flows with single valued functions F. So it is exact symplectic, and the torus y = 0 is mapped to an invariant torus with action integrals exactly a\_j^2 and frequency omega. In formal perturbation theory such a torus is unique. Therefore U is characterised without the scheme: if v = omega + U, then the Birkhoff normal form h(I) of sum v\_j|z\_j|^2 + zeta P satisfies dh/dI\_j(a^2) = omega\_j to all orders. This determines U\_n recursively. I tested it exactly (next section).

**D6. Determinant.** If the sum s of all |L\_jl| is \< 1, then |tr L^m| \<= s^m, so |log det(1+L)| \<= -log(1-s) and det(1+L) >= 1-s. This is a second proof of what 6.3 needs.

## 6. Computer tests (my own programs, exact arithmetic modulo 10^18+9; not part of the proof)

* `scheme_fn.py`: the scheme (3.2), (3.3) for functions. Systems without gauge invariance: two sites, degree 4 (orders \<= 6); two sites, degrees 4, 5, 6 (orders \<= 5); three sites in a chain (orders \<= 4); steps nu = 0, 1, 2. Lemma 3.1 holds after every step. Identity 1 of Proposition 3.5 holds for z\_j and zbar\_j at all orders. **New test (D5):** with v = omega + U the Birkhoff normal form, computed by a different algorithm in polynomials of z and zbar, has the frequencies omega at I\_j = a\_j^2, at all these orders. If one coefficient of U is changed, the test fails, as it should.
* `scheme_tree.py`, `scheme_tree_U.py`: Sections 2 and 3 with explicit trees (positions, k(v), steps, marks, factors 1/M\_T(j)) on a chain with Lambda = {0,1,2,3}, R = 1. Three systems to order 3; for the shift U two of them also to order 4, with the steps nu = 0, 1, 2 (up to 71748 trees in F and 55185 trees in G+P). For every tree that occurs: (T1)-(T4), the level, and #marks = |T| - 1 + q (|T| + q for F). With the *same* numbers c\_T, identity 1 (orders \<= 3) and the Birkhoff test (orders \<= 4) hold for three different omega. U\_n is homogeneous of degree exactly 1-n. So the factors 1/M\_T(j), the combinatorial factors 1/p! and the independence of c\_T of omega are tested.
* `float_tree.py`: the bound of Proposition 3.5.2 for U\_j on the explicit trees (orders \<= 3, M = 1.1, d = 1). The sum over |T| = n, multiplied by b\_j, stays bounded and converges when the chain is moved to the sites 10, 10^3, 10^6, and it does not change for eps = 10^{-1}, 10^{-6}, 10^{-20}. This is the uniformity in the site and in eps that the proof needs.
* `float_ode.py`: the system (0.1) itself, two sites, coupling without gauge invariance, v = omega + U and K up to order 3, Runge-Kutta up to t = 40. The distance between z(t) and K(theta+t omega) is 9.5e-6, 6.0e-7, 3.8e-8 for eps = 0.02, 0.01, 0.005, that is O(eps^4) as it should be. This tests all signs and the final formula v = omega + U.
* The author's programs `check_scheme.py`, `check_trees.py`, `pole_order.py` run on a copy and give what 7.5 says.

## 7. Interface with Section 4

* Section 5 uses Proposition 4.2 exactly as stated: the same b\_x with the same kappa in (0,1], omega uniform, all hierarchies at once. It is applied to the two hierarchies (iota = 0, 1) of a tree without its root.
* These are hierarchies in the sense of Definition 4.1: (T1), (T2), (T4) are inherited, disjointness inside one 𝒟\_nu is (T3), and a nu-constituent without the root is still a component when the root is deleted.
* Besides that only (4.2) with m = 1 is used (Lemma 5.1).
* Section 4 uses from my part only (T1)-(T4). Its bound for the number of edges of step >= N\_i in a set A is (T4) for the mark A, which Lemma 3.2 gives.
* In my reading of Section 4 the order of the choices (c\_1, varrho, h, c\_0, then nu\_\*) is not circular; C\_8 does not depend on c\_0.

## 8. Comparison with the sheet and with the first proof

* **What has a second proof:** the first statement of Theorem 1 of the sheet for r = 1 (all terms of degree >= 4), in every dimension d, for every finite R and D, without gauge invariance, for *every* M > d, for the actions w\_j^{-M}; torus of full dimension, linear flow, rationally independent frequencies. Quantifiers: for each family (P\_x) and each small eps a set of v of probability at least 1 - p(eps); the constants do not depend on the family.
* **Better than the sheet:** omega\_j - v\_j = O(eps w\_j^{-M}) instead of O(eps); relative error O(eps^{1/2}) instead of O(eps^c).
* **Weaker than the sheet as written:** the probability for d \< M \< d + 1/10 (F1) and the missing statement for a fixed system (F2). After the insertion of P1/P2 both are covered.
* **Without a second proof:** r != 1 (for couplings of higher order the second proof gives only M > d and not M > d/r; cubic terms are excluded), general action sequences with sum I\_j^{vartheta r} \< infinity (7.1 covers profiles bounded by \<j>^{-M} with bounded ratios of neighbours), Theorem 2, and the further paragraphs of Part 1.
* The label "verified ... for Theorem 1 with r = 1" is justified, with F1 and F2 repaired. The sheet's sentence on the second proof is right except for F1-F3.

## 9. Other questions

* *Results which are not published, or results of this collection:* none are used. The proof uses only textbook facts (inverse function theorem, change of variables, Fatou's lemma, number of plane trees, inequality of the means). Preprints are named only in the credits.
* *Constants used before they are chosen:* none found. *Uniformity:* no constant depends on the site, the volume, the step, the family, omega or eps.
* *Not checked by me:* whether the author really saw only the statement; the sentence of the 2006 paper; Section 4 and Appendix A only by one complete reading.
