*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version of `NOTE-INTEGER-VALUED-TRANSFORMS-ON-CONVEX-SETS.md` (now in three files), Sections 1, 11, 13 and 14, the literature, and the logical structure of the whole text. The verdict is VALID WITH MINOR FIXES; no mathematical error was found. Its findings are carried out: F1 in the published version and on the sheet of the problem; F4 to F6 and the suggestions F10, F11 (by a pointer to Section 5.2 below) and F13 in the published version; F2, F3, F7 to F9 and F12 on the sheet. Section 3.2 contains a second derivation of the claim on which Theorem E rests. sha256 of the original report: cbbb2c83f9fb89dc4d1952c53dd7b028b0dacdd77b2ab3ec27b403d883f3fcc5.*

# Audit 4 of "Integer-valued Fourier–Stieltjes transforms on convex sets, and the invariant complemented subspaces of polydisc algebras": Sections 1, 11, 13 and 14, the text for the sheet, and the logic of the whole

**Part:** Sections 1, 11, 13 and 14, the text for the sheet, and the logic of the whole.  
**Object:** the audited version of `NOTE-INTEGER-VALUED-TRANSFORMS-ON-CONVEX-SETS.md`, 142094 bytes, sha256 546496605a963aa353267f25ed9ce9ecefb2d4aac6612dcfd7cb4f4014c3e6a3, and a proposal for the text on the sheet of Problem P031 (8153 bytes, sha256 304ef456478c74e876070c91a134aa5411824a5637f1f0af0a8e5dd08d93250e). I checked both hashes.  
I read the whole text three times line by line and opened no report of the AI agents that had read earlier versions.

## 1. Verdicts

| Item | Verdict |
|---|---|
| Theorem E(a) for the convex set Ω_0 in ℝ³, with the claim in 11.1 and (11.3) | VALID |
| Theorem E(a) for the cone 𝒦_0 in ℝ⁴ | VALID |
| Theorem E(b), for half-spaces and for ℕ^D | VALID |
| Theorem E(c) | VALID |
| 11.2 (the case M = 1) | VALID |
| 11.3 (the question of Svensson) | VALID |
| Theorem A, (1.2), Theorem B, Theorem C, Corollary D: the statements in Section 1 | VALID, each |
| The other text of Section 1 | VALID WITH MINOR FIXES (F4, F5) |
| Section 13 | VALID |
| Section 14 | VALID WITH MINOR FIXES (F1, F6) |
| Text for the sheet | VALID WITH MINOR FIXES (F1, F2, F3, F7, F8, F9) |
| Logic of the whole | VALID |
| **Part 4 as a whole** | **VALID WITH MINOR FIXES** |

I found no mathematical error. This includes Sections 2 to 10, which I read completely for Section 6 below; their proofs are the parts of the other auditors. The most important finding is F1, a missing credit for a method. On the sheet, F2, F3 and F9 should be corrected before publication.

## 2. Findings

**F1. The moment argument in Lemma 8 is known, and the text names no source for it. Moderate; no proof is affected.**  
Place: Section 14, item "Integer-valued transforms on other parts of a group"; sheet, "Method", (5).

The proof of Lemma 8 takes a weak-star limit h of characters in L^∞(|μ|) and studies the numbers ∫h|h|^{2s}dμ. Section 14 credits weak-star limits of translates to Helson. But it presents the moments as the author's replacement for a lemma of Davenport. The same argument is in the literature:

* J.-F. Méla, *Mesures ε-idempotentes de norme bornée*, Studia Math. 72 (1982), 131–149, Lemme 1, which he calls the heart of the matter: if χ is a limit of characters, |∫χ|χ|^{2n}dμ| ≤ ε for all n ≥ 1 and |∫χdμ| ≥ 1−ε, then ‖μ‖ > |log ε|/log(1+√2) − 1.
* B. Host, J.-F. Méla, F. Parreau, *Analyse harmonique des mesures*, Astérisque 135–136 (1986), Chapter III. Lemme 2 (p. 88), credited to Méla, is a form of this lemma. Section 4.1 (pp. 104–107) proves Kessler's theorem for archimedean orders with it: a limit φ of minimal modulus satisfies ∫φ|φ|^{2k}dμ = 0 for k ≥ 1 unless |φ|² = |φ| (p. 106). Théorème 7 (p. 108) is even quantitative, again for archimedean orders: if every value of μ̂ on the positive elements is ε-close to 0 or to 1 and ‖μ‖ < C|log ε|, then there is an idempotent measure η with |μ̂ − η̂| ≤ ε on the positive elements. The number of cosets is not bounded there.
* [San], Section 9, uses signed sums that stay in a set ("arithmetic connectivity", from [GS], Definition 6.4) and says that the proof of its Proposition 9.2 owes a lot to Méla's Lemme 1. [V1] cites this for its Lemma 9. The second text does not.

I did not find Lemma G, the internal setting or bounds for the number of cosets in these sources. So the claims that the theorems are new are not touched.

Corrected text for Section 14, after "instead of a lemma of H. Davenport (…)": "The moment argument itself is not new. J.-F. Méla, *Mesures ε-idempotentes de norme bornée*, Studia Math. 72 (1982), 131–149, Lemme 1, uses the numbers ∫χ|χ|^{2n}dμ for a limit χ of characters. With this lemma B. Host, J.-F. Méla and F. Parreau, *Analyse harmonique des mesures*, Astérisque 135–136 (1986), Chapter III, Section 4.1 (pp. 104–107), prove Kessler's theorem for archimedean orders. Théorème 7 there (p. 108) is a quantitative form for transforms that are ε-close to 0 or 1 on the positive elements, without a bound for the number of cosets. See also the arithmetic connectedness in [GS], Definition 6.4, and [San], Section 9. New here is the combination with Lemma G, which says which signed sums of points stay in Ω."  
On the sheet, after "a moment argument", add "(known from J.-F. Méla 1982 and B. Host, J.-F. Méla, F. Parreau 1986)".

**F2. Sheet, (8), last two sentences: the conclusion does not follow from what is said. Minor.**  
Item (2) of the published sheet is about n-dimensional subspaces, with δ and λ that depend only on M and the m_i. The sheet text gives only an infinite-dimensional subspace that is M-isomorphic to ℓ_1. The conclusion is true, but it needs the n-dimensional subspaces, which the text has (after Theorem E and at the end of 11.1).  
Corrected text: "The algebra of all functions in A(D⁴) whose exponents belong to S has, for every M > 1, an invariant M-complemented subspace that is M-isomorphic to ℓ_1, and for every n an n-dimensional one that is M-isomorphic to ℓ_1^n. So the analogue of (2) for this algebra is false."

**F3. Sheet, (8), "Moreover L(M,D) ≥ (D−2)/6". Minor.**  
This is true for every M > 1 and false for M = 1: by 11.2 the number L(1,D) = 2 is sufficient for all D. Corrected text: "Moreover L(M,D) ≥ (D−2)/6 for every M > 1, also in the special case of ℕ^D."

**F4. Section 1, bracket after "The two cases in (ii) belong together". Minor.**  
"g' has integer values" is not true in general, because g(a) need not be an integer if a ∉ P. Needed and true is: "g' has integer values at all points (a,k) with π'(a,k) ∈ 𝒦".

**F5. Section 1, end of the text after Theorem E. Minor.**  
"do not extend to the algebras A_S for all convex cones in ℝ^d, d ≥ 4" can be read as "extend for no cone". Better: "This shows that for every d ≥ 4 there is a convex cone in ℝ^d for whose algebra A_S the results of [V1] and Theorem B are false." In the same paragraph, the estimate k ≤ 2λ² is for subspaces of ℓ_1^n. For subspaces of a space that is only M-isomorphic to ℓ_1^n it gives k ≤ 2(Mλ)². The conclusion is correct.

**F6. Section 14, item [W]. Minor.**  
Theorem 7 of Wojciechowski and its proof are on p. 192, not on p. 193 (seen on the page image).

**F7. Sheet, first sentence. Minor.**  
"every invariant complemented subspace contains large spaces ℓ_∞^k" is not what the first text proves. It treats finite-dimensional E and gives a dimension proportional to dim E. Better: "The first text shows that every finite-dimensional invariant M-complemented subspace E contains a uniformly isomorphic copy of ℓ_∞^k with k ≥ δ dim E, but it does not describe these subspaces."

**F8. Sheet, "Method", (7). Minor.**  
By 10.2 the space E is isomorphic to a direct sum of a bounded number of spaces of the described kind, not to one of them. Better: "Up to isomorphism, the spaces that (6) gives are direct sums of a bounded number of spaces spanned by exponentials e^{ijt} with j in an interval minus a bounded number of arithmetic progressions."

**F9. Sheet, "What remains open". Minor.**  
"Nothing is proved about complemented subspaces that are not invariant" contradicts remark 12.6. Better: "Except for a simple remark on spaces of polynomials whose degree in each block varies at most by a bounded factor, nothing is proved about complemented subspaces that are not invariant."

**F10. Theorem A, conventions. Suggestion.**  
Say once that s = 0 (the empty sum), P = ∅ and Ω = ℝ^d (no half-space) are allowed. The proof covers these cases; 2.3 adds trivial conditions.

**F11. Section 1, "For finitely many half-spaces with rational coefficients in ℤ^d the qualitative statement can be derived from Kessler's Theorem 2". Suggestion.**  
The claim is true, but it is not obvious if P contains lines. A short proof is in 5.2 below. Add it, or restrict the sentence to sets P without lines.

**F12. Sheet, (5). Suggestion.**  
Ω is a convex set in (5) and a product of balls everywhere else on the sheet. Use another letter in (5), and write "half-spaces (open or closed)".

**F13. Further references. Suggestion.**  
Host, Méla and Parreau, Chapter III, Théorème 8(a) (p. 112), is remark 12.7 for P = Δ without a bound; they credit it to Varopoulos. Svensson's Theorem 3.3.1 (p. 130) allows an arbitrary additional factor Γ, which is close to the general form with π in Theorem A. Kessler credits a special case of his Theorem 1, for ℤ², to W. Rudin.

## 3. Section 11, verified independently

### 3.1 The first proof, line by line

* **Convexity.** x_2²/x_1 and y_1²/y_0, y_2²/y_1 are perspectives of the square, so they are convex where the denominators are positive. Ω_0 is open and convex, and 𝒦_0 is a convex cone.
* **Inclusions.** The two identities for t²−2tx_1+x_2 and t²x_1−2tx_2+x_3 are correct. So V ⊂ Ω_0 ⊂ Ω_m for all m.
* **Claim.** All inequalities are correct for q = 4N+1, in particular NΣ_{j<a}τ_j < τ_a/4 and τ_b ≤ τ_a/5. The use of a ≤ m is legitimate.
* **Measures.** The frequencies are different, and ρ_m is a probability measure. By the claim the only frequencies in Ω_m are the points of W with index ≤ m, each with the coefficient N/(N+1); this is (11.3). At every point of ℤ³ the coefficients of ρ_m are constant for large m, so the weak-star limit exists. The norm is 1+1/N, which is ≤ M for every M > 1 if N is large.
* **Number of cosets.** The argument is correct for every set Ω' that contains balls of every radius, also for infinite W. The balls with centre (t,2t²,8t³) are in Ω_0 and in {x : (1,x) ∈ 𝒦_0} for large t. The terms with cosets of finite index sum to 0 on every class modulo Q, and a plane contains at most three points of the moment curve.
* **Cone.** κ̂_W vanishes for first coordinate ≠ 1, and (1,x) ∈ 𝒦_0 implies x ∈ Ω_0. The text says correctly that complex measures are used here.
* **(b).** Ω_m is an intersection of 2m+1 half-spaces, and m ≥ (D−2)/2. The map h is affine and injective, and for x ∈ ℤ³ the condition h(x) ∈ ℕ^D is equivalent to x ∈ Ω_m. Extension from a subgroup, multiplication by its indicator function and translation do not increase the norm in B. So L ≥ (D−2)/6 also for ℕ^D.
* **(c).** S is a semigroup because 𝒦_0 is a convex cone, so A_S is a closed subalgebra. κ̂ is 1 at the points w_j and 0 at the other points of S, also at 0. Convolution with κ is a projection of norm ≤ 1+1/N onto the closed span of the z^{w_j}. The second product of Fejér kernels gives Σ|c_j| ≤ (1+1/N)‖g‖. So the space is M-isomorphic to ℓ_1 for every M > 1, also for M close to 1.
* **11.2.** Correct for arbitrary P.
* **11.3.** The quotation from Svensson, p. 106, is exact. The counterexample on Ω_0×ℝ^{n−3} is correct: ℤ³×{0} is a subgroup, and by Cohen's theorem the restriction of an integer-valued g' to it would be a finite signed sum of indicator functions of cosets.

### 3.2 The most critical step: a second derivation of the claim

Let x = Σn_jv_j with |n_j| ≤ N. For polynomials p of degree ≤ 3 put L_x(p) = Σn_jp(τ_j) + (1−Σn_j)p(0). Then x ∈ Ω_m if and only if x_1 > 0, L_x((t−τ_a)²) > −1 and L_x(t(t−τ_a)²) > −1 for all a ≤ m. Let x ∈ Ω_m, let a be the largest index with n_a ≠ 0, and let b be the next one, if there is one.

* x_1 > 0 gives n_a ≥ 1.
* Suppose that b exists. L_x(t(t−τ_a)²) = Σ_{j<a}n_jτ_j(τ_a−τ_j)². If n_b ≤ −1, this is ≤ −(16/25−1/4)τ_a²τ_b < −1. So n_b ≥ 1.
* Then L_x((t−τ_a)²) = (1−n_a)τ_a² − Σ_{j<a}n_jτ_j(2τ_a−τ_j) ≤ (1−n_a)τ_a² − τ_aτ_b(2−1/5−1/2). This must be > −1, so n_a ≤ 0, a contradiction.
* So b does not exist, and (1−n_a)τ_a² > −1 gives n_a = 1. ∎

### 3.3 Exact computation

`check_thmE.py` uses only integers and fractions. It expands the product of the Fejér kernels directly, does not use the claim, and tests every frequency. The cases are (N,m) = (1,1), (1,4), (1,9), (2,5), (2,7), (3,6), (5,5), (10,4), with up to 194481 frequencies. In every case all frequencies are different, exactly the m points v_j are in Ω_m, and each has the coefficient N/(N+1). The program also confirms the cone, the map h, all subsets W for m ≤ 5, and that no four of the points v_j are in a plane.

## 4. Consistency of Theorem A with Theorem E

**Polyhedra that approximate Ω_0.** The sets Ω_m contain Ω_0, are intersections of 2m+1 half-spaces, and need at least m/3 cosets with norm ≤ M. If L(M,D) were bounded in D, this would be a contradiction. So growth with D is necessary, and it agrees with (D−2)/6. For the bounded open convex sets Ω_m ∩ {|x| < R} with R large there is no bound that depends only on M either; otherwise a limit of cosets for R → ∞ would give one for Ω_m. Svensson's theorem for these sets is qualitative, so there is no contradiction. The example shows that a bound is not a formal consequence of the qualitative theorem.

**Why the construction cannot work in the plane.** The example in ℝ³ needs that v_a−v_b+v_c is never in Ω_0 for different a, b, c. In the plane this is impossible for five points:

*Among any five different points of a convex set Ω ⊂ ℝ² there are three different points a, b, c with a−b+c ∈ Ω.*

Proof. If q is between p and r on a line, then p−q+r is between p and r. If no three points are on a line, four of them are the vertices of a convex quadrangle a, b, c, d in this order (E. Klein). In affine coordinates let a = (0,0), b = (1,0), d = (0,1), c = (p,q) with p, q > 0 and p+q > 1. The point b+d−a is in the quadrangle if and only if p, q ≥ 1; b+d−c if and only if p, q ≤ 1; a+c−b if and only if p ≥ 1 ≥ q; a+c−d if and only if q ≥ 1 ≥ p. One of the four cases always occurs. ∎ (Four points are not enough: take the vertices and the centroid of a triangle.)

So take a product of such kernels for five or more points v_j of Ω for which the sums Σn_jv_j with |n_j| ≤ N are all different. It always has a non-zero coefficient at a wrong point of Ω.

**A direct proof for the natural candidate.** Let Ω = {y ≥ x²}, and let W be an infinite subset of {(k,k²) : k ∈ ℤ}. There is no measure μ with μ̂ = 1_W on Ω∩ℤ². By symmetry let W contain v_j = (k_j,k_j²) with k_1 < k_2 < … . Let h be a weak-star limit of the characters of the v_j in L^∞(|μ|). Then ∫h dμ = 1. For s ≥ 1 the number ∫|h|^{2s}h dμ is an iterated limit of values of μ̂ at alternating sums v_{i_0}−v_{i_1}+…+v_{i_{2s}} with increasing indices. These points are strictly above the parabola. [Induction: let (p,p') be the sum of the first 2s−1 terms, so p' ≥ p², and let d < e be the last two of the k's. The first coordinate p is at most the last k that was used, so p < d, and (p'−d²+e²)−(p−d+e)² ≥ 2(e−d)(d−p) > 0.] So all these integrals are 0. The functions 1−(1−|h|²)^n are polynomials in |h|² without constant term, are bounded and converge to the indicator function of {h ≠ 0}. So ∫h dμ = 0, a contradiction. ∎

**Polygons with many sides.** Let a_n be the smallest norm of a measure whose transform is 1 at the n vertices and 0 at all other lattice points of conv{(k,k²) : 0 ≤ k < n}. Then a_n → ∞. Indeed, a_n does not decrease with n, and it is invariant under the maps (x,y) → (x+j, y+2jx+j²) of ℤ², which preserve the parabola. If a_n were bounded, one could centre the polygons and take a weak-star limit. Its transform would be 1 at all points (k,k²) and 0 at all lattice points above the parabola. This is impossible by the direct proof; it is also impossible by Theorem A(ii) and the count of cosets in 11.1, because a line contains at most two points of the parabola. So Theorem A(ii) passes the test for a family of polygons for which (i) gives only a bound that depends on the number of sides. My attempts to construct a counterexample in the plane failed; the five-point lemma and the direct proof show why.

**Numbers, as an illustration only (floating point, not a proof).** Bounds for the smallest norm if W is the set of all vertices:

| Polygon | Vertices | Smallest norm |
|---|---|---|
| edges are all vectors of a symmetric family of primitive vectors | 8 | 1.36 to 1.49 |
| | 16 | 1.81 to 2.07 |
| | 32 | 2.47 to 2.82 |
| | 48 | 3.00 to 3.48 |
| conv{(k,k²) : 0 ≤ k < n} | 4 | 1.13 to 1.22 |
| | 8 | 1.63 to 1.79 |
| | 12 | 2.01 to 2.21 |

In ℝ³ the corresponding norm stays ≤ 1+1/N for every number of points.

## 5. Sections 1 and 13

### 5.1 Definitions and claims

* **The summary before Section 1.** It agrees with the theorems and with Section 13.
* **Half-spaces.** Open, closed and mixed intersections are covered, and closedness of Ω is never used. Empty P and Ω = ℝ^d are covered (F10).
* **(1.2).** The bracket with Banach–Alaoglu is correct. The number defined before (1.2) is the norm of the multiplier (Hahn–Banach and Riesz).
* **P_C.** Norm ≤ 1, absolute convergence at every point and the remark on contractive projections are correct. The remark also follows from 11.2, as the text says.
* **"Sharp", "best possible".** Correct for every M > 1. Dimension 2 for convex sets and dimension 3 for cones are optimal; in higher dimensions take Ω_0×ℝ^{d−3} and 𝒦_0×ℝ^{d−4}. For d = 1 a convex set is an intersection of at most two half-lines. A convex cone in ℝ² need not be an intersection of half-spaces, but it is covered by (ii) with d = 2.
* **Text after Theorem E.** Correct, see F5 for the wording.
* **Section 13.** All statements are correct, also L(M,1) ≥ e^{cM} for large M and the statement on the finite-dimensional P_λ problem (5.3).
* **Item [GS] in Section 14.** The claimed equivalence is correct: a bounded number of cosets gives an extension of bounded norm, and the converse is [San], Theorem 12.3.

### 5.2 Rational half-spaces and Kessler's Theorem 2 (F11)

Let P = {v ∈ ℤ^d : λ_i(v) ≥ c_i, i ≤ D} with integer coefficients and c_i ∈ ℤ, and let g ∈ B(ℤ^d) be integer-valued on P. Let K_0 be the common kernel of the λ_i. Then ℤ^d = K_0⊕R with K_0 ≅ ℤ^l, and h(r) = (λ_i(r)−c_i)\_i is an injective affine map from R to ℤ^D. Put g_1(u,h(r)) = g(u+r) and g_1 = 0 at the other points of ℤ^l×ℤ^D. Then g_1 is in B and integer-valued on ℤ^l×ℕ^D. The function g_1(u−w,x) on ℤ^{2l+D} is integer-valued on ℕ^{2l+D}. By Kessler there is an integer-valued G in B(ℤ^{2l+D}) that agrees with it on ℕ^{2l+D}. Let e = (1,…,1) ∈ ℤ^l. A pointwise limit of the functions G(u+ne,w+ne,x), n → ∞, is in B, is integer-valued everywhere and agrees with g_1(u−w,x) for all u, w ∈ ℤ^l and x ∈ ℕ^D. Put w = 0 and x = h(r). This gives an integer-valued function in B(ℤ^d) that agrees with g on P, and Cohen's theorem applies. ∎

### 5.3 Section 13: the spaces t_n in the disc algebra

The text says that the spaces t_n are uniformly isomorphic to uniformly complemented subspaces of A(𝔻). This is correct. Short proof: let u_1, u_2 be smooth at the scale n with u_1²+u_2² = 1 on [0,n), u_1 = 1 for 0 ≤ k ≤ n/3 and u_1 = 0 for k ≥ 2n/3; continue u_1 smoothly to 0 for k < 0 and u_2 for k ≥ n. Let U_1, U_2 be the multipliers and R the reflection k → n−1−k. Then g → (U_1g, RU_2g) maps t_n into A(𝔻)⊕A(𝔻), (a,b) → U_1a+U_2R^{−1}b maps back into t_n, both have bounded norms, and the composition is the identity of t_n. Finally A(𝔻)⊕A(𝔻) ≅ A(𝔻) by f(z) = a(z²)+zb(z²).

## 6. The logic of the whole

**Which result is used where.** (N) is the covering lemma of B. H. Neumann, (C) Cohen's theorem, (S) the Steinitz lemma, (U1) and (U2) are the two facts on ultraproducts. (C) is used in Lemma 3, in the definition of ρ(f,y), in 11.3 and in 12.4.

| Result | Uses | Used for |
|---|---|---|
| Lemma 1 | (N) for part (b) | Lemmas 3, 6, 7; definition of ρ(f,y) |
| Lemma 2 | (S) | Lemma 3 |
| Lemma 3 | (C) for the discrete group Γ_y, (N), (U2), Lemma 1, Lemma 2 in the components | Lemmas 5, 6, 7; (8.1) for r = 0 |
| Lemma 4 | (N), (3.1) | Lemmas 6, 7 |
| Lemma 5 | (5.1), Lemma 3 | Lemma 6 |
| Lemma 6 | (N), Lemmas 1, 3, 4, 5 | Lemma 7 |
| Lemma 7 | Lemmas 1, 3, 4, 6 | (8.1) |
| Lemma G | convexity, Ramsey, Plücker relation | Lemma 8 only |
| Lemma 8 | Lemma G, (2.2), (U1), (U2) | (8.1) |
| Theorem A | (8.1), Hahn–Banach, Riesz, Łoś | Theorem B, 11.3, 12.7 |
| Theorem B | (1.2), [V1, Lemma 7]; for (b) Dickson's lemma and Lemma 9 | Theorem C |
| Lemma 14 | Lemmas 9 to 13 | Theorem C, and through it Corollary D |
| Theorem E | elementary facts on B(Δ) in 2.2 | 11.3 |

There is no circle.

**Hypotheses.**

* *Closed sets:* not used. The conditions ≥ and > are treated together in Lemma G, and Lemma 2 needs no closedness.
* *Connected dual groups:* not used. Torsion in Δ is allowed; (C) and (N) hold for all discrete abelian groups.
* *Finite dimension of E:* used only where it is assumed. For infinite-dimensional E ⊂ A(Ω) the needed parts of [V1, Lemma 7] are proved again in Section 9, with E closed and the polynomials dense. This is why Theorem B restricts H^∞(Ω) to dim E < ∞.
* *Lemma 5* needs Nv_s ∈ Γ_z, which holds in Lemma 6(c). *Lemma 6* needs full points, which Lemma 7 has.
* *Lemma G(b),(c)* need linear independence. Lemma 8 provides it by the choice of the λ_j, for cones also relative to the vertex v.

**Order of the constants.** No constant is used before it is chosen. The delicate places are Q in Lemma 6(c), N_0 in Lemma G (chosen after s or n) and Section 10 (first L, q_0, λ_2, K, which depend only on l, then q(l) and N_0(l)).

**Lemma G.** The whole of Theorem A depends on it, so I checked it further although it is not in my part. I verified all identities and cases by hand. `check_lemmaG.py` tests all 13 cases of Steps 4 to 6 in exact arithmetic on concrete sequences, (G1) for s ≤ 3 and (G2) for n ≤ 3, with the smallest possible cone. All tests are positive.

## 7. Literature

**Read by me at the cited places, some of them during an earlier audit. The statements in the text are correct unless a finding is named.**

* E. Svensson, Math. Scand. 44 (1979), pp. 103–106 and 124–134. Theorem B, the open question on p. 106 and the plan of the proof are described correctly.
* H. Yamaguchi, Math. Scand. 54 (1984), Main Theorem (p. 115). L. Pigno, Math. Scand. 41 (1977), Theorems 2 and 4 (p. 157).
* M. Wojciechowski, Studia Math. 104 (1993), Theorem 7 (p. 192, see F6). He calls the result known and refers to Kessler.
* B. Green, T. Sanders, arXiv:math/0611286v2, Theorems 1.1 to 1.3. T. Sanders, arXiv:1610.07092v5, Theorems 1.1 and 12.3. G. Carenini, arXiv:2609.27951v1, Theorems 1.4 and 1.6, Corollaries 1.5 and 1.7. C. Beke and others, arXiv:2607.14316v3, Theorems 1.1 and 3.3, Proposition 1.2.
* O. F. Brevig, J. Ortega-Cerdà, K. Seip, arXiv:2103.16186v2, Theorem 1.2 (p. 2) and p. 3. A. E. Alsalem, arXiv:2612.03970v2, Theorem 3.15.
* B. Host, Bull. Soc. Math. France 114 (1986), pp. 215–216. W. Rudin, Pacific J. Math. 9 (1959), pp. 205–207. K. de Leeuw, H. Mirkil, Bull. Soc. Math. France 88 (1960), Section 8.
* J. Bourgain, Acta Math. 152 (1984), p. 30 and Theorem 5.1. W. Lusky (2000), Lemma 2.2. I. Bárány, survey, Theorem 2.1. T. W. Gamelin, S. V. Kislyakov, ESI preprint 710, Theorem 2.1. Yu. Kolomoitsev, T. Lomako, arXiv:1801.00608v1, Theorem A.
* B. Host, J.-F. Méla, F. Parreau, Astérisque 135–136 (1986), pp. 86–92 and 104–114 (F1, F13).

**Read only in a machine text.** I. Kessler, Bull. Amer. Math. Soc. 73 (1967): Theorems 1 and 2 and the inequality with (log N/log log N)^{1/4} agree with the text. J.-F. Méla, Studia Math. 72 (1982), Lemme 1; the pages of Host, Méla and Parreau confirm it. W. B. Johnson, G. Schechtman (1991), Corollary 5 and Proposition 4. J. L. Taylor (1971), Theorem B.

**Not accessible to me, so not checked.** The original pages of Kessler 1967 and his longer version of 1972; L. Pigno, B. Smith, J. Funct. Anal. 44 (1981); W. Rudin 1962 and I. Glicksberg 1964 (cited in 12.7); [Bo89], Section 3; J. Bourgain, L. Tzafriri 1987; Y. Meyer, *Algebraic numbers and harmonic analysis* (1972), whose Chapter VI has a section "Semi-idempotent measures". I also did not read H. Davenport 1960, which the text marks as not read. The text does not cite J. Lindenstrauss and A. Pełczyński.

**Is Svensson's question answered elsewhere? Is there an earlier theorem with a bound?** I searched zbMATH Open, Crossref, Semantic Scholar (the works that cite Kessler, Svensson, Yamaguchi and Pigno), arXiv and the web. I found no earlier answer to the question and no earlier bound for ℕ^d with d ≥ 2 or for several half-spaces. Apart from the inequality of Cohen and Davenport in Kessler's note, which the text quotes, the nearest quantitative result is Théorème 7 of Host, Méla and Parreau (F1). The statements "I know no earlier theorem …" are phrased carefully enough. The paper of Pigno and Smith and the book of Meyer should still be looked up in a library.

## 8. The proposed text for the sheet, compared with the note

* **First paragraph:** F7. The rest is correct.
* **Definitions:** agree with the text, including single points as cosets.
* **(5):** agrees with Theorem A (F12).
* **(6):** agrees with Theorem B. The bound s ≤ L(M,d) and the finite sets C_i∩ℕ^d can be had together, because the proof of (b) only omits terms.
* **(7):** agrees with Theorem C, Corollary D and 12.1.
* **(8):** the example is stated correctly; F2 and F3.
* **What is known and what is new:** correct. "Known for one half-space" is right for open and closed half-spaces of ℝ^n: Svensson (p. 105) derives the open case from Kessler's theorem, and the boundary of a closed half-space is a coset, so multiplication by its indicator function reduces this case to the open one. Yamaguchi is not named; this is acceptable in a short text.
* **Method:** F1 and F8.
* **What remains open:** F9.

## 9. Limits of this report

I read the proofs of Theorems A, B and C, but they are formally the parts of the other auditors. The programs illustrate or test; none of them is part of a proof. I did not search the history of Lemmas 10 to 14 beyond the references in Section 14.

Programs, in `checks/integer-valued-transforms-4`: `check_thmE.py`, `check_lemmaG.py`, `check_plane.py` (exact), `plane_norms.py`, `plane_norms2.py` (floating point), and the outputs `out_*.txt`.
