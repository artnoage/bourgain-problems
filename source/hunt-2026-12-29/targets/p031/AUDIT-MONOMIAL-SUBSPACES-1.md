*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version of `NOTE-MONOMIAL-AND-TRANSLATION-INVARIANT-SUBSPACES.md`, Sections 1, 2, 3, 7 and 8, and the proposed text for the sheet of the problem. The verdict is VALID WITH MINOR FIXES; no error and no gap was found in any proof. Finding 1 is carried out in the introduction of the published version (and in Section 13 of the second text), and findings 2 to 6 on the sheet of the problem. Of finding 7 the first, second and fourth remark are carried out, and the Remarks (2) and (3) point to this report; the reference to W. Lusky is not added. Section 4 contains a second derivation of Lemma 4 without an ultraproduct. sha256 of the original report: 4947a15236cdf4d1ac6f1a73282955866306db4e5b5e189081a0e8c7667136b9.*

# Audit 1 of "Monomial subspaces of A(B_2), and translation invariant subspaces of C(G)": Sections 1, 2, 3, 7, 8 and the text for the sheet

Auditor: an AI agent (Grok Bot using Grok Build), 31 December 2026 (UTC). No human has checked this report.

Object: the audited version of `NOTE-MONOMIAL-AND-TRANSLATION-INVARIANT-SUBSPACES.md` (57733 bytes, sha256 5e94ee8a833a…), here called the text, and a proposal for the text on the sheet of Problem P031 (1718 bytes, sha256 b0dba21d6797…). I checked both hashes. [V1], [V2] are the first two texts on this problem ([V2] = the audited version of `NOTE-INTEGER-VALUED-TRANSFORMS-ON-CONVEX-SETS.md`, sha256 546496605a96…).

## 1. Verdict

**My part as a whole: VALID WITH MINOR FIXES.** I found no error and no gap in any proof. The fixes are one inexact sentence in the introduction and the wording of the sheet text.

| Statement | Verdict |
|---|---|
| (2.1)–(2.3), Lemma 1 | VALID |
| Lemma 2 | VALID |
| (10.2) of [V2], proved again in 3.2 | VALID |
| Lemma 3 (a), (b) | VALID |
| (3.1) | VALID, given Theorem A(i) of [V2] |
| (3.2)–(3.6), Lemma 4, end of the proof | VALID; second derivation in Section 4 |
| Theorem F(a) | VALID, given Theorem A(i) of [V2] |
| Theorem F, converse, with (4.1), Lemma 5, (4.2) | VALID |
| Remarks (1), (2), (3) | VALID |
| Corollary, with the addition for infinite dimension | VALID, given Theorem F(b) |
| Section 7 | VALID |
| Section 8 | VALID (additions suggested) |
| "Theorem G answers Problem 2.15" | VALID (the claim is justified), given Theorem G |
| Introduction ("What is new") | VALID WITH MINOR FIXES (Finding 1) |
| Proposed text for the sheet | VALID WITH MINOR FIXES (Findings 2–6) |

Theorem F(b), Theorem G and Sections 4.2, 5, 6 belong to the other auditor. I read them, twice for Sections 4.2 and 5, and found nothing wrong.

**What the verdict rests on.** Theorem A(i) of [V2] was taken as given. It is used once, in (3.1), and its hypotheses hold there: Δ = ℤ, π(j) = j, Ω = J_1(u) is an intersection of two closed half-lines (D = 2), g = μ̂ ∈ B(ℤ) has norm ≤ CM with CM ≥ 1, and g is integer-valued on J_1(u)∩ℤ. If that theorem falls, then F(a), F(b) and the Corollary fall with it. The converse and Theorem G do not depend on it.

## 2. Findings

None of them touches a proof.

**1. Introduction: "[V2] has no result on these spaces." Minor, should be corrected.** This is not exact. Remark 12.6 of [V2] with Ω = B_2, N = k, K = 1 covers every subspace of H_k that is M-complemented in A(B_2), invariant or not, and hence every E_Λ. It says that E_Λ contains a subspace F with dim F ≥ cn and d(F,ℓ_∞^{dim F}) ≤ 1/c, c = c(M) > 0. Theorem F(b) is much stronger, but the earlier fact should be named. Section 13 of [V2] ("I have no result") has the same small inaccuracy.  
*Corrected text:* "On these spaces [V2] contains only the remark 12.6: by a theorem of Bourgain (Studia Math. 72 (1982), 285–289, Theorem 1) E_Λ contains a subspace F with dim F ≥ c(M)n and d(F,ℓ_∞^{dim F}) ≤ 1/c(M)."

**2. Sheet (a), converse. Minor.** "O(sz)-complemented" is false in the form in which it stands if s = 0, and s = 0 is allowed there. For Λ = {0} we have s = 0, z = 1, and E_Λ is not 0-complemented. The text has the correct condition s, z ≥ 1. The phrase "Conversely, then" is also unclear.

**3. Sheet (a), range of x. Minor.** "every interval |j−x| ≤ …" needs "0 ≤ x ≤ k".

**4. Sheet (b), attribution and precision. Minor.** (i) Theorem G needs two known theorems. The sheet names only Green–Sanders; the cancellation theorem (Johnson–Schechtman 1991, Corollary 5, or Lemma 12 of [V2]) is missing. The text, Section 6, names both. (ii) "For complex and for real scalars" should be said, because the second case needs its own proof. (iii) The number 2.15 comes from the author's preprint and was not compared with the printed chapter. The text says this; the sheet does not.

**5. Sheet, contradictions on the same page. Minor, but a reader would see them at once.** On the page "invariant" means invariant under the full unitary group, and E_Λ with ∅ ≠ Λ ≠ {0,…,k} is not invariant. After item (9) is added, three older sentences are no longer right:
- first text, label paragraph: "We prove nothing about complemented subspaces that are not invariant.";
- first text, "What remains open": "subspaces that are only spanned by monomials are not covered.";
- proposed text for the sheet on the second text, "What remains open": "Nothing is proved about complemented subspaces that are not invariant".

*Corrected texts:* "Statements (1)–(4) say nothing about complemented subspaces that are not invariant."; "subspaces that are only spanned by monomials are not covered by (1)–(8); for monomials of one degree on B_2 see (9)."; "Except for (9)(a), nothing is proved about complemented subspaces that are not invariant".

**6. Sheet, references. Minor.** The proposed text names the file of the third text without a path, and the paragraph that names the folder does not name this file. "[AUDIT: status]" is a placeholder. Item (9) also needs the second text: (a) uses item (5), and "coset", 1_C, "λ-isomorphic" and the reference for Green–Sanders are only there. So (9) must not be published before the second text. The macros \Z and \T exist on the page, and Bourgain's paper of 1989 is cited there in full.

*Corrected item (9), which carries out Findings 2, 3, 4 and 6:*

```latex
\item[(9)] \emph{Monomials; translation invariant spaces} (\texttt{NOTE-MONOMIAL-AND-TRANSLATION-INVARIANT-SUBSPACES.md} in the same folder; [AUDIT: status]; (a) uses (5)). (a)~Let \(E_\Lambda\) be the span of the monomials \(z_1^jz_2^{k-j}\), \(j\in\Lambda\subset\{0,\dots,k\}\), \(k\ge1\). If \(E_\Lambda\) is \(M\)-complemented in \(A(B_2)\), then it is \(\lambda(M)\)-isomorphic to \(\ell_\infty^{|\Lambda|}\) (for \(\Lambda=\{0,\dots,k\}\): J.~Bourgain, Israel J. Math. 68 (1989)), and \(1_\Lambda\) is a signed sum of at most \(s=s(M)\) functions \(1_C\), \(C\) a coset in \(\Z\), up to at most \(z=z(M)\) exceptions in every interval \(|j-x|\le2\sqrt{x(k-x)/k}\), \(0\le x\le k\). Conversely, if \(1_\Lambda\) has this form for some \(s,z\ge1\), then \(E_\Lambda\) is \(Csz\)-complemented, with an absolute constant \(C\). (b)~Every \(n\)-dimensional translation invariant \(M\)-complemented subspace of \(C(G)\), \(G\) a compact abelian group, is \(\lambda(M)\)-isomorphic to \(\ell_\infty^n\), for complex and for real scalars. This is a short consequence of the Green--Sanders theorem and of a cancellation theorem (W.~B.~Johnson, G.~Schechtman, Trans. Amer. Math. Soc. 324 (1991), 319--329, Corollary~5). It gives a positive answer to a problem of M.~Zippin (\emph{Extension of bounded linear operators}, Handbook of the Geometry of Banach Spaces, vol.~2, 2003, 1703--1741; Problem~2.15 in the author's preprint).
```

In the optional sentence, "we found no earlier result on proper subsets Λ" should be "we found no earlier description of the complemented spaces $`E_\Lambda`$ for proper subsets $`\Lambda`$". An exact formula for the norm (Defant et al.) and the remark in Finding 1 are earlier results on such Λ. In the same sentence "the intervals occur already in Bourgain's paper" needs "up to a constant factor in the length".

**7. The text, optional improvements. Editorial.**
- "are described completely" (introduction): add "up to constants that do not depend on k". For one fixed k every E_Λ is complemented.
- Section 6, before Theorem G: say what is known for all P_λ-spaces, namely the case of λ near 1 (M. Zippin, Israel J. Math. 39 (1981), 359–364, with a correction in 48 (1984), 255–256; I know this from later papers, not from the paper itself) and ℓ_∞-subspaces of proportional dimension (Bourgain 1982, see Finding 1).
- Section 8, next to [GW]: one could add W. Lusky, Studia Math. 175 (2006), 19–45, Theorem 1.1(a). With the weight exp(−r²) it says that the space of all entire functions f with sup|f(z)|exp(−|z|²) < ∞ is isomorphic to ℓ_∞. This is the analogue of the case Λ = {0,…,k}.
- Section 8, [Bo89]: he also says in the introduction that the description by a weighted norm was pointed out in [RW] and used in his paper Proc. Amer. Math. Soc. 93 (1985), 277–283; that his space is a member of a larger class of P_λ-spaces, all of which turn out to be ℓ_∞-spaces (other windows, not subsets Λ); and that the spaces H_k had been natural candidates for a counterexample to the P_λ problem. This fits the text well.
- Remark (2): Helson's theorem can be avoided. If 1_squares were a signed sum of ≤ s indicator functions of cosets on {0,…,k} for infinitely many k, then for a subsequence the cosets converge pointwise to cosets, points or empty sets. So 1_squares would be eventually periodic on ℕ. The squares have density 0, so they would be a finite set.
- Remark (3): with Section 4 below, z in F(a) is explicit in terms of s = L(CM,2). Only L(CM,2) and what depends on it stay without a value.

**General points.** No constant is used before it is chosen. No constant depends on something that it must not depend on. I found no unstated smallness or genericity assumption. The quoted theorems are used with their hypotheses. Sentences that are stronger than what is proved: only those in Findings 1, 2 and 3.

## 3. The proofs, line by line

**3.1 Section 2.1 and Lemma 1.** (2.2): z_1 = √(u/k)e^{iα}, z_2 = √((k−u)/k)e^{iβ} give f(z) = e^{ikβ}f_u(α−β). The points with u ∈ {0,k} are limits. |b_jG(j,u)| ≤ ‖f_u‖\_∞ with u = j, or u → 0, u → k, gives |b_j| ≤ ‖f‖. (2.3): ω = √k sin(2τ/√k) on [0,(π/2)√k].

(b), (c), own computation. log G(x,u) = (x/2)(log u−log x)+((k−x)/2)(log(k−u)−log(k−x)). So log G(x,v)−log G(x,u) = A+Bx with A = (k/2)log((k−v)/(k−u)), B = ½log(v(k−u)/(u(k−v))), and this holds also for x = 0 and x = k. For h = −log G(·,u) the derivatives of x log x and (k−x)log(k−x) contribute +1 and −1, which cancel, so h' = ½log(x/u)−½log((k−x)/(k−u)), h(u) = h'(u) = 0, and h'' = ½(1/x+1/(k−x)) = k/(2x(k−x)) = 2/ω(x)².

(a) Upper bound: the weighted mean inequality gives G^{1/k} ≤ √(pq)+√((1−p)(1−q)) = cos((τ(x)−τ(u))/√k), and log cos s ≤ −s²/2 on [−π/2,π/2]. For p = 0 and p = 1 there is equality in the first step. Lower bound: (k/2)(p−q)(p/q−(1−p)/(1−q)) = (k/2)(p−q)²/(q(1−q)) = 2(x−u)²/ω(u)², since ω(u)² = 4kq(1−q). Both are correct.

**3.2 Lemma 2 and (10.2).** 8a ≤ ω ≤ 2√u gives √u ≥ 4a and 2aω ≤ 4a√u ≤ u; similarly for k−u. On J_a(u): x ≥ u/2, k−x ≥ (k−u)/2, so ω(x) ≥ ω/2, 0 ≤ h'' ≤ 8/ω², |h'| ≤ 8a/ω, h ≤ 4a². On J_{2a}(u): |τ(x)−τ(u)| ≤ 4a and w ≤ e^{8a²}exp(−(τ(x)−τ(v))²/2). With (τ(u)−τ(v))² ≤ 2(τ(x)−τ(v))²+32a² this is ≤ e^{16a²}E. The point x' = x±aω is in J_{2a}(u) because x ∈ J_a(u), and w(x') = w(x)e^{|B|aω}. The rest is se^{−s} ≤ 1, s²e^{−s} ≤ 1 and the product rule. The functions are of class C² on ℝ because φ, φ', φ'' vanish at the ends of J_a(u), which are interior points of [0,k].

(10.2), own proof. The support of b contains at most C_1A+1 ≤ 2C_1A integers, so |B(t)| ≤ 2C_1²A. In (1−e^{it})²B(t) = Σ_j(b(j)−2b(j−1)+b(j−2))e^{ijt} every coefficient is ≤ sup|b''| ≤ C_1A^{−2}, and at most C_1A+3 ≤ 4C_1A of them are not 0. With |1−e^{it}| ≥ 2|t|/π we get |t|²|B(t)| ≤ π²C_1²A^{−1}. So (1+A²|t|²)|B(t)| ≤ (2+π²)C_1²A, and (2π)^{−1}∫|B| ≤ (2+π²)C_1²/2.

**3.3 Lemma 3.** (b): the coefficient φ(j)b_j is ψ_1(j) times the coefficient G(j,u)b_j of f_u; (10.2) applies with A = ω(u) ≥ 8a. (a): with a = 2 the condition is ω(u) ≥ 16. χ and c are fixed once and for all, so C is absolute. The functional p → c^{−2}Σ1_Λ(j)φ(j)²c_j is the value at t = 0 of a function with supremum ≤ CM. If ν represents it, then ∫e^{ijt}dν = c^{−2}1_Λ(j)φ(j)², and the reflection t → −t gives μ̂(j) for all j ∈ ℤ. On J_1(u) we have φ = c, so the factor c^{−2} is right.

**3.4 Section 3.**
- *Dependence of s.* C in Lemma 3(a) is absolute, and L(·,2) depends on nothing else by Theorem A. So s = L(CM,2) depends only on M. The proof as written gives one common number for s and z. If one keeps s = L fixed and takes z = n in the contradiction, the same proof gives s = L.
- *(3.2)–(3.5).* Transfer of (3.1) is correct, with t ≤ L cosets in every window. The residue class has modulus t = q/gcd(q,Q), and its share of N consecutive integers differs from 1/t by less than 1/N. (3.4) holds because a finite signed sum of numbers 0 and 1/t is rational. (3.5): the first point r where the sign changes exists, because the set of these points is internal. |A(r,Q,N)−ξ| ≤ 1/N there, so st A(r,Q,N) = ξ is irrational, against (3.4).
- *Finite windows.* If ω(u) is finite, J_1(u) has finitely many integers. The case that k is finite is excluded correctly.
- *(3.6) and e' = e_𝔥.* gcd(q,tq_0) divides t·gcd(q,q_0). A modulus q | Q belongs to 𝔥 if Q/q is finite. If Q/q is infinite, all moduli in its class are smaller than q_0, so e_{𝔥'} = 0 by the choice of q_0, and the whole class occurs in e' by (3.6). Correct. "Dense" refers to ω(u) also for the cosets of the middle window, and this is what is needed.
- *Two densities.* r_1 < u+Q, so the block ends before u+NQ ≤ u+ω(u). Cosets with q | Q contribute exactly 1_C(r), all others ≈ 0. The difference is the integer m ≠ 0.
- *The way from r_1 to r_2.* All points r\* are between u and k/2 or in [u,u+Q]∪[k/2,k/2+Q], for u ≤ k/2 and for u > k/2. In all cases ω(r\*) ≥ ω(u)/2, which is infinite, and NQ ≤ ω(r\*). So every block is in a window J_1(r\*) to which (3.2) applies.
- *End of the proof.* The counting function is internal with values in {0,…,k+1}, so its maximum is attained, and it is finite by Lemma 4. z depends only on M.

**3.5 Converse.** (4.1): on an interval of length ≤ 1 with centre τ(u) we have ω ≤ ω(u)+1, so |x−u| ≤ (ω(u)+1)/2 ≤ ω(u) if ω(u) ≥ 1. Otherwise the x-interval has length < 2 and contains at most two integers. Lemma 5: the sum is at most 2z(1+e^{−1/2}+e^{−2}+…). With (4.2) and |1_Λ−d| ≤ s+1 we get ‖P_Λ‖ ≤ s+C(s+1)max(z,2) ≤ C'sz for s, z ≥ 1. The case t = 0 is included.

**3.6 Remarks and Corollary.** (1) f → f_k is a mean of rotations; correct in both directions. (2) j² ≤ x+2√x gives j < √x+1, and j² ≥ x−2√x ≥ (√x−2)² for x ≥ 4 gives j ≥ √x−2. That is a half-open interval of length 3, so at most three squares. For x < 4 only 0, 1, 4 are possible. Corollary: the mean over the torus exists in E, because a finite-dimensional space is closed for pointwise convergence. P is averaged on H_k only, so H^∞(B_2) makes no difficulty. P_0z^a is an eigenvector of the torus in E, hence a multiple of z^a. For infinite dimension in A(B_2) the map ϱ → P(f∘ϱ)∘ϱ^{−1} is norm continuous. Correct. The same averaging gives ‖P_Λ‖ ≤ M.

## 4. Second derivation of Lemma 4: two windows, no ultraproduct

This is the step that I find most critical. The derivation is complete. It proves Theorem F(a) from (3.1).

**Hypothesis (H).** L ≥ 1, Λ ⊂ {0,…,k}, and for every u ∈ (0,k) with ω(u) ≥ 16 the function 1_Λ is on J_1(u)∩ℤ a signed sum of at most L indicator functions of cosets.

**Claim.** There is z(L) with the following property. Let √k ≥ 32 and let d = Σ_{i≤t}ε_i1_{C_i}, t ≤ L, be equal to 1_Λ on J_1(k/2)∩ℤ. Then for every u ∈ [0,k] at most z(L) points j ∈ J_1(u)∩{0,…,k} have 1_Λ(j) ≠ d(j). (If √k < 32, every window has at most 65 integers and d = 0 will do.)

**Step A: a hole.** Let R_l be the set of the sums of at most l terms ±1/t, t ∈ {1,2,…}. *For l ≥ 0 and η > 0 there is δ_l(η) > 0 such that every closed interval I of length η contains a closed interval of length δ_l(η) without points of R_l.* For l = 0 take one of the outer thirds of I. Let l ≥ 1, η_1 = δ_{l−1}(η), let I_1 ⊂ I have length η_1 and no point of R_{l−1}, and let I_2 be its middle third. A point x ∈ I_2∩R_l has exactly l terms. If one term ±1/t_i is omitted, we get a point of R_{l−1}, which is not in I_1; so 1/t_i ≥ η_1/3. Hence I_2∩R_l has at most K = (6/η_1)^l points. They cut I_2 into at most K+1 intervals. The middle third of the longest one gives δ_l(η) = η_1/(9(K+1)).  
Let δ = δ_L(1/2) and let ξ be the centre of such an interval in [1/4,3/4]. So 1/4 < ξ < 3/4 and dist(ξ,R_L) ≥ δ/2.

**Step B: densities.** Let A(r,Q,N) = N^{−1}|{0 ≤ i < N : r+iQ ∈ Λ}|. The share of a coset of modulus q ≥ 1 differs by at most 1/N from 0 or from 1/t, t = q/gcd(q,Q); the share of a point is ≤ 1/N. So if the block is in a window J_1(w) with ω(w) ≥ 16, then dist(A(r,Q,N),R_L) ≤ L/N.

**Step C: walking.** Let N > (2L+2)/δ, r_1 ≡ r_2 mod Q, and let the block of every r ≡ r_1 mod Q between r_1 and r_2 be in some window J_1(w) with ω(w) ≥ 16. Then A(r_1,Q,N) and A(r_2,Q,N) are on the same side of ξ. Otherwise, since one step changes A by at most 1/N, some r on the way has |A(r,Q,N)−ξ| ≤ 1/N, and dist(ξ,R_L) ≤ (L+1)/N < δ/2.

**Step D: constants.** κ = 2L+1; S_0 = 16L, S_{i+1} = S_i^κ for 0 ≤ i < 4L², S_max = S_{4L²}; N = max(16L, ⌊(2L+2)/δ⌋+1); W = 2N·S_max^{2L+1}; z(L) = max(65, 2L(2W+1)). All of them depend only on L.

**Step E: a scale.** Let ω(u) ≥ 32; otherwise J_1(u) has at most 65 integers. Let 1_Λ = Σ_{i≤t'}ε'\_i1_{C'\_i} on J_1(u), t' ≤ L, and let 𝒬 be the set of the moduli ≥ 1 of all C_i and C'\_i, so |𝒬| ≤ 2L. There are fewer than 4L² numbers q/gcd(q,q'), q ≠ q' in 𝒬. So for some i < 4L² none of them is in (S_i,S_{i+1}]. Let S = S_i. Then for q, q' ∈ 𝒬

(E) q/gcd(q,q') ≤ S or q/gcd(q,q') > S^κ.

Write q ⊲ q' if q/gcd(q,q') ≤ S. This is transitive: with a = q/gcd(q,q') and b = q'/gcd(q',q'') the number q divides ab·gcd(q,q''), so q/gcd(q,q'') ≤ S² ≤ S^κ, and by (E) it is ≤ S. Let q ~ q' mean q ⊲ q' and q' ⊲ q; then q ≤ Sq'. Call a class of ~ dense if it contains a modulus ≤ ω(u)/W. The moduli of a dense class are ≤ Sω(u)/W. All other moduli are > ω(u)/W, and their cosets have at most 2W+1 points in J_1(u). For a class 𝔥 let e_𝔥 be the sum of ε'\_i1_{C'\_i} over the C'\_i with modulus in 𝔥, minus the sum of ε_i1_{C_i} over the C_i with modulus in 𝔥. *If e_𝔥 = 0 for all dense classes, then 1_Λ−d vanishes on J_1(u) outside at most 2L(2W+1) points, and this is the claim.*

**Step F: e_𝔥 = 0 for all dense 𝔥.** Suppose not. Let 𝔥 be minimal for ⊲ among the dense classes with e_𝔥 ≠ 0, let q_0 ∈ 𝔥, and let Q be the least common multiple of all q ∈ 𝒬 with q ⊲ q_0. Then Q = tq_0 with t ≤ S^{2L}, so:
- (F1) NQ ≤ N·S^{2L}·Sω(u)/W ≤ ω(u)/2.
- (F2) For q ∈ 𝒬: q | Q if q ⊲ q_0; otherwise q/gcd(q,Q) ≥ q/(t·gcd(q,q_0)) > S^{κ−2L} = S.
- (F3) Let e' be the sum of the terms of all e_𝔤 whose modulus divides Q. Then e' = e_𝔥. By (F2) these are the terms of the classes 𝔥' ⊲ 𝔥. Let 𝔥' ≠ 𝔥 be such a class and q ∈ 𝔥'. Then q_0 ⊲ q is false, so gcd(q,q_0) < q_0/S^κ and q ≤ S·gcd(q,q_0) < S^{1−κ}q_0 ≤ S^{2−κ}ω(u)/W ≤ ω(u)/W. So 𝔥' is dense, and e_{𝔥'} = 0 because 𝔥 is minimal.

So there is r ∈ ℤ with e'(r) = m ≠ 0. Let r_1, r_2 be the smallest elements of r+Qℤ with r_1 ≥ u, r_2 ≥ k/2. By (F1) their blocks are in J_1(u) and in J_1(k/2). By Step B and (F2)

|A(r_1,Q,N)−a'| ≤ L(1/S+1/N) ≤ 1/8, |A(r_2,Q,N)−a| ≤ 1/8,

where a', a ∈ ℤ are the sums of ε'\_i1_{C'\_i}(r) and of ε_i1_{C_i}(r) over the moduli that divide Q, and a'−a = m ≠ 0. Since 0 ≤ A ≤ 1, one of a, a' is 0 and the other is 1. So one density is ≤ 1/8 < ξ and the other is ≥ 7/8 > ξ. But a point r\* ≡ r mod Q between r_1 and r_2 is between u and k/2, where ω(r\*) ≥ ω(u), or it is in [u,u+Q] ⊂ J_1(u) or [k/2,k/2+Q] ⊂ J_1(k/2), where ω(r\*) ≥ ω(u)/2 by Lemma 2 with a = 1. So ω(r\*) ≥ 16 and NQ ≤ ω(r\*), and the block of r\* is in J_1(r\*). Step C says that both densities are on the same side of ξ. This is a contradiction. ∎

*Comparison.* The text chooses the class of the smallest modulus, and here a class is minimal for divisibility up to bounded factors. Both work for the same reason. The irrational ξ of the text is replaced by a hole of fixed size in R_L.

## 5. Attempts to break the statements by computation

Numerical evidence is not proof. The programs are in `checks/monomial-subspaces-1`.

- `check_sec2.py`: (2.1) against the monomials (error 10^{−48}); Lemma 1(a) on random and extreme points, with x = 0 and x = k: no violation; Lemma 1(b), (c), (2.3) symbolically; Lemma 2 with its explicit constants, also at the boundary ω(u) = 8a: no violation.
- `check_lemma3.py`: L¹ norms of the kernels of the two multipliers in Lemma 3, k up to 200000, windows from ω(u) = 16 to the middle: ≤ 1.45 for ψ_1 and ≤ 0.20 for ψ_2 (with c = 0.173). They do not grow.
- `check_lemma4.py`: the arithmetic of Section 4 in exact integers, 142680 random families of moduli with property (E): transitivity, {q : q | Q} = {q : q ⊲ q_0}, the bounds in (F2), (F3): no violation.
- `check_norms.py`: N(Λ) = norm of the orthogonal projection of C(∂B_2) onto E_Λ, computed from the kernel. We have ‖P_Λ‖ ≤ N(Λ) ≤ 2‖P_Λ‖. The supremum over the sphere is sampled at up to 55 points.

| Λ | k = 30 | 100 | 300 | 1000 | 3000 |
|---|---|---|---|---|---|
| {0,…,k}; exact 2(k+1)/(k+2) | 1.94 | 1.98 | 1.99 | 2.00 | 2.00 |
| squares | 1.94 | 1.99 | 2.00 | 2.00 | 2.00 |
| even, without 4 mod 6 | 2.25 | 2.62 | 2.66 | 2.66 | 2.67 |
| even up to j = 9, then odd | 2.26 | 2.42 | 2.46 | 2.48 | 2.48 |
| {j ≤ k/2} | 2.26 | 2.48 | 2.58 | 2.84 | 3.08 |
| even up to k/2, then odd | 2.31 | 2.91 | 3.19 | 3.48 | 3.74 |

The first four sets satisfy (1.1) with fixed s, z, and the norms stay bounded. The last two do not, and the norms grow like log k. This is what Theorem F predicts.

- `check_slow_grids.py`: the most dangerous candidates for F(a) are sets that look like one residue class in every window while the modulus changes slowly. For k = 4·10⁶ I took (1) a change of the modulus from q to q+1 at k/4 and (2) the points with τ = i/B, rounded to integers, with about B points on each side of the centre of a window. For B = 4, 16, 64, 256 the numbers N(Λ) are (1) 2.68, 3.82, 5.02, 5.91 and (2) 2.69, 4.11, 5.78, 7.99. They grow with B. By Theorem F(a) they cannot stay bounded for B → ∞.

## 6. Sections 7 and 8, novelty

**Section 7.** Every sentence is right.
- First item: the Corollary describes E∩H_k, also for infinite dimension.
- Second item: let α_m be the largest exponent and Σδ_i = 0. Then δ_m²/α_m ≤ (m−1)Σ_{i<m}δ_i²/α_i, so the windows are comparable with boxes in the first m−1 coordinates, with constants that depend on m. A box is an intersection of 2(m−1) half-spaces, as Theorem A(i) needs. The sentence that this theorem can be applied in the windows is given without proof. I see no obstacle (Lemmas 2 and 3 with m−1 variables), but I did not write it out. Nothing else depends on it.
- Third item: E_Λ is 2M-complemented in C(∂B_2), since the projection onto H_k has norm 2(k+1)/(k+2) < 2. P047 is the problem on the cotype of A(D²)\*, as the text says.
- Fourth and fifth item: correct. The proofs of Lemmas 9 and 12 of [V2] give explicit constants, so the constants of Theorem G can be computed from [GS].

**Problem 2.15.** I read it in the file exten.tex from the author's page (sha256 4b720cc0eede…). The problem and the sentence before it are quoted exactly. It asks for a function φ(λ) for all finite abelian groups G and all translation invariant projections P on ℓ_∞(G) with ‖P‖ = λ and rank k. For finite G we have ℓ_∞(G) = C(G), and the range of P is translation invariant and λ-complemented. So the constant of Theorem G with M = λ is such a φ, for both kinds of scalars. **"Answers Problem 2.15" is justified**, given Theorem G. I checked its proof, with Lemmas 9 and 12 of [V2] for real scalars, and found no error; the verdict on it belongs to the other auditor.

**Is an answer known?** I found none. I looked at the titles of the 52 works that OpenAlex lists as citing Zippin's chapter, and I searched for the problem and for finite-dimensional translation invariant P_λ-spaces. I searched the texts of four recent papers on projection constants (arXiv:2609.22050, 2610.06141, 2611.19902, 2612.13590). They treat values of projection constants or the P_λ problem near λ = 1, and not the distance of invariant spaces to ℓ_∞^n. Of arXiv:2611.01754 I saw only the abstract. Two papers on complemented ideals of L¹(G) that I searched (D. Alspach, A. Matheson, Trans. Amer. Math. Soc. 277 (1983), in extracts; A. Kepert, Studia Math. 111 (1994)) treat the existence of projections; I found nothing in them on the isomorphic type of finite-dimensional invariant spaces. [LS] still lists the P_λ problem as open. This does not prove that no answer exists.

**What others prove.**
- [Bo89] (preprint IHES/M/89/40, read completely): d(H_N,ℓ_∞^{N+1}) ≤ C; the proof is a decomposition method, and he says that "the isomorphism is not explicit". The norm is described in (2.4)–(2.6) with kernels whose spectrum is in [a,b], b−a ≤ min(a^{1/2},(N−b)^{1/2})+1. So the windows are his, up to a constant factor. There are no subsets Λ. The text reports this correctly.
- [RW], Proposition 1.1 and Section 2; [Kl], statement 1.2 (the supports are the finite Boolean combinations of lacunary sets, finite sets and arithmetic progressions, a conjecture of Pełczyński); [JS], Corollary 5 for 1 ≤ p ≤ ∞, the quoted words on complex scalars, and translation invariant subspaces only for 1 < p < ∞; [LP], Problem 7; [LS], Problem 23, p. 46; [GS], Theorem 1.2; Defant et al., Proposition 3.1.1; [GW] with a weak basis for p = ∞: all are reported correctly. The windows [3y,6y) are a correct reformulation of the theorem of Klemes.
- I found no earlier work on complemented spaces E_Λ with Λ ≠ {0,…,k}.

## 7. What was not checked

- Theorem A(i) of [V2]: taken as given.
- The printed chapter of Zippin and its problem numbers. Crossref confirms the title, the year 2003 and pp. 1703–1741.
- The copy of exten.tex of 2015 in the Internet Archive.
- W. Rudin (1962) was not read. Of the two later papers of Zippin and of [GW] I saw abstracts or introductions. The book chapter of Auscher, Weiss and Wickerhauser was not read.
- The site of the American Mathematical Society refused access (HTTP 403) for [JS], [RW] and Rudin (1962), and I did not retry. [JS], [RW], [Bo89], [LP] and [Kl] were read as text copies delivered by the search tool, [Bo89] completely and the others at the places used; of [Kl] I saw the introduction, statement 1.2 and the beginning of the proof. Formulas in such copies can be damaged. Zenodo refused access after some requests (429, then 403), and I stopped there.
- [GS], [LS] and Defant et al. were read in the arXiv versions.
- The corrected LaTeX item in Finding 6 was checked for balanced delimiters and for macros that are standard or defined on the page. It was not compiled, because no TeX was available.
