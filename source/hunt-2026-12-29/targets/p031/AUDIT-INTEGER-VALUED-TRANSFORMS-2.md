*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version of `NOTE-INTEGER-VALUED-TRANSFORMS-ON-CONVEX-SETS.md` (now in three files), Sections 7 and 8. The verdict is VALID; no error and no gap was found. Its findings, a missing half sentence (F1) and four optional remarks (F2 to F5), are carried out in the published version. Section 6 contains a second proof of Lemma G(b) and a second proof of the moment step in Lemma 8. The numbers of lines refer to the audited version. In the published files they are larger by 24 in the first part (up to line 471, Sections 1 to 8), smaller by 467 in the second part (lines 472 to 680) and smaller by 676 in the third part (from line 681 on). sha256 of the original report: 503ff93744e02ff81a9650469c481cdb942ff05f19c510cffb49580b013941e5.*

# Audit 2 of "Integer-valued Fourier–Stieltjes transforms on convex sets, and the invariant complemented subspaces of polydisc algebras": Sections 7 and 8

31 December 2026 (UTC). Auditor: an AI agent (Grok Bot using Grok Build). I took no part in writing the text and did not read drafts. No human has checked this report.

Object: the audited version of `NOTE-INTEGER-VALUED-TRANSFORMS-ON-CONVEX-SETS.md`, sha256 546496605a963aa353267f25ed9ce9ecefb2d4aac6612dcfd7cb4f4014c3e6a3, and a proposal for the text on the sheet of Problem P031 (8153 bytes, sha256 304ef456478c74e876070c91a134aa5411824a5637f1f0af0a8e5dd08d93250e). I checked both hashes. Line numbers are those of the audited version.

## 1. Verdicts

| Statement | Verdict |
|---|---|
| Lemma G (a), finitely many half-spaces (lines 318, 322–338) | VALID |
| Lemma G (b), convex cones in \*ℝ³ (lines 319, 342–421), with (7.4), (7.5), (7.6), (A), (B) and the exclusion of (o) | VALID |
| Lemma G (c), case (ii) (lines 320, 322–340) | VALID |
| Lemma 8 (lines 425–455), with (7.7), (7.8), (7.9) | VALID |
| (8.1) and Theorem A' (lines 457–467) | VALID |
| Theorem A (i) and (ii), as a consequence of Sections 2–8 | VALID |
| **Sections 7 and 8 as a whole** | **VALID** |

The verdict for Theorem A uses Sections 2–6. They are not my part. I read them line by line, because Sections 7 and 8 depend on them, and found no error. I read Sections 2–8 completely three times; the last reading, after this report was written, gave nothing new. I found no gap in Sections 7 and 8, so nothing had to be repaired. I give a complete second proof of Lemma G (b) and a second proof of the moment step in Lemma 8 (Section 6).

## 2. Findings

None of them is an error. F1 should be carried out, F2–F5 are optional.

**F1 (missing half sentence; this correction was known to the author, and it was sent to me during the work; I confirm it).** Line 411. Old: "The coefficients below are bounded by E = n+2." New: "The coefficients below are bounded by E = n+2, and |F_0| = 4. So N_0 > 8(n+2)+2 > T, and (g) and (s) are true with T instead of N_0." The new sentence is correct: in all four subcases F_0 consists of i, j and the two other indices; |1−t| ≤ T+1 = n+2 and |t| ≤ T for t = ±T; line 378 assumes N_0 > 2|F_0|E+2 = 8n+18 > n+1 = T; and δ, δ' ≥ 0, so δ' ≥ N_0δ implies δ' ≥ Tδ, and the same for (s). The old text was not wrong.

**F2 (optional, line 350).** The statement about the convex polygon is used over the field \*ℝ. This is allowed, since F is finite and the statement is first-order for fixed |F|, but the text does not say so. One can add "(by (U1) this follows from the case of ℝ)", or replace the paragraph by the short argument in 6.1, which needs only Cramer's rule.

**F3 (optional, line 427).** The reason why {γ ∈ C : π(γ) ∈ W_I} is an internal coset of dimension ≤ |I|−1 is not given. It is: for i ∈ I this set is λ_i+{h ∈ H : π(h) ∈ W_I−π(λ_i)} ⊂ C, and W_I−π(λ_i) is a linear space of dimension ≤ |I|−1.

**F4 (optional, line 455).** The points z_k^{(ν)} exist only for k ≤ n_ν. For fixed k ∈ ℕ this holds for 𝔭-almost all ν, because n is infinite; so z_k is well defined.

**F5 (optional, line 314).** "two other indices" means two different ones (this is clear from a < b < c).

I looked at this correction of the author only after I had written down my own opinion. I looked at no report of another agent.

## 3. Section 7.1 (Lemma G), line by line

**Which hypotheses are used.** Points of Ω, coefficients with sum 1, convexity, and in case (i) the normal form (2.1) with c_i ∈ \*ℝ. No boundedness, closedness, interior points or compactness of Ω are used. In (b) every point that is shown to be in 𝒦 is a linear combination, with coefficients ≥ 0 that are not all 0, of finitely many of the vectors x_i themselves. So it lies in every convex cone that contains the x_i.

**Lines 322–330.** The line 𝓛 and the set Ω∩𝓛 are internal. By transfer an internal convex subset of a line is given by at most two conditions ℓ ≥ 0 or ℓ > 0. All points in (G1) and (G2) are on 𝓛, since the sums of the coefficients are 1. One of (7.1)–(7.3) can always be reached:
- a_j = 0 for infinitely many j gives (7.1);
- infinitely many archimedean classes give (7.2) or (7.3) with all quotients unbounded;
- in one class the standard parts σ_j of a_j/a_1 are in (0,∞). If the limit is in (0,∞), then N|σ_j−σ_{j'}| < σ_{j''} is a strict inequality of standard parts, so (7.1) holds. If σ_{j+1} > (j+1)σ_j for all j, the sequence increases and σ_{j'} ≥ σ_{j+1} > (j+1)σ_j > Nσ_j for N < j < j', which gives (7.2) with j_N = N+1. The case of the limit 0 is the same.

The compactness of [0,∞] is used only for these real numbers. There are only finitely many functions ℓ_i, so one can pass to subsequences one after the other.

**Line 332, (G1).** For a monotone sequence the alternating sum is at least its first or its last term. So ℓ_i(x) ≥ ℓ_i(x_j) for some j, and strict conditions stay strict. j(s) = 1 is possible.

**Lines 334–338, (G2).** With N = 4n the sum is at least a_l(1−(n+1)/(4n)) ≥ a_l/2 in the cases (7.1), (7.2), and at least a_k/2 in case (7.3). If the condition is strict, all a_j are > 0 and the sum is > 0.

**Line 340.** The set {sι(x) : s > 0, x ∈ Ω∩𝓛} is a convex cone. ι(x) is in it if and only if x ∈ Ω (compare the first coordinates). Three points not on one line give independent vectors. The sum of the coefficients is 1, so ι and the translation by v can be applied to the combinations.

**Step 1.** S_{kl} = [x_k,x_l,x] and S_∞ = [x_{o'},x_o,x] are correct (cyclic permutations). (7.4) is correct also for a cone that is not closed or does not contain 0.

**Step 2.** The chain argument works at each of the three places (i_0 < … < i_m with the two other indices fixed), and u, v are real numbers, so u^m ≤ N_0 and v^m ≥ 1/N_0 for all m give u ≤ 1 ≤ v. The two identities follow from the three-term relation with the stated signs. In both equations all terms are positive. Two types ∼ would give 2(1−1/N_0)² ≥ 1.62 > 1. The list of seven types is complete.

**Step 3.** The order of the choices is correct: first the truth value of the assertion is made the same for all choices of the indices (Ramsey), then N_0 is chosen depending on s or n, then the types are arranged, and one good choice of the indices is enough. The diagonal sequence is good. The substitution t → 1−t is correct and is the reason for |t| ≤ n+1. The reversal changes (α,β,γ) into (1/γ,1/β,1/α), reverses the pattern and changes p into 2−p; since the assertion concerns finitely many vectors, a long finite homogeneous set is enough. It must have at least N_0²+4 elements, so that (o) can be excluded.

**Step 4.** For neighbours k, l at least one of q < k, l < q' is true, because F_0 has an element between q and q'. So S_{kl} > 0. S_∞ > 0 for each of the three types of β; for ∼ one uses Σe_i = 1.

**Step 5.** (7.6) is an identity followed by αβγ ≥ N_0. All S_{kl} and S_∞ are as stated. The pattern (−1,1,…,−1,1,1) has s+1 signs + and s signs −.

**Step 6.** (A), (B): all neighbours are treated, also (q'',o) in (A) and (q'',q'), (q',o) in (B). In (B) the sum of the e_i with i < q'' is −e_{q''} ≥ 1. The exclusion of (o) is correct, also if ρ = 0. (G1) and the four subcases of (G2) are correct for t = T and t = −T. The values of e_{q''} are 1, t, −1, −t with t = ±T, so (A) or (B) can be applied each time. By convexity of 𝒦 the two values t = ±T are enough.

Exact computations with 15 model sequences (all seven types, all subcases, mirrored ones) show in addition: if 𝒦 is the cone generated by the vectors of the model, then the pattern and the position p of the text are the only ones that work. So no case of the text is superfluous.

## 4. Section 7.2 (Lemma 8), line by line

**Choice of the points (line 427).** See F3. S is not contained in finitely many internal cosets of dimension < r contained in C, so λ_{k+1} exists; for k = 0 this says S ≠ ∅. For r = 3 and Ω = v+𝒦 also the affine spans of v and at most two earlier points are avoided; they have dimension ≤ 2 < r.

**Use of Lemma G (line 429).** Case (i): every sequence of points. Case (ii): r = 1 is the line; for r = 2 all x_j are in one plane and no three of them are on one line, by the independence; r = 3 is possible only for d = 3, and then Ω = v+𝒦 and any three of the x_j−v are independent. So the hypotheses are satisfied in each case. Subsequences keep the independence and f(λ_j) = c.

**(7.7).** The outermost limit is the one over j_0. In step i the other factors and dμ/d|μ| form a function in L¹(|μ|). For fixed j_{i−1} the set {j > j_{i−1}} is in 𝔮. So only indices j(s) ≤ j_0 < j_1 < … < j_{2s} matter. By (G1) the sums are in P, and the integrals are values of f there. (7.7) holds for every pattern. Therefore the pattern may depend on s, and in (7.8) the pattern of (G2) may differ from the one of (G1) for s = 1.

**The moments (line 441).** c_s is an iterated limit of bounded integers along an ultrafilter, hence an integer; c_0 = c. The formula ∫t^sdκ = c_s holds also for s = 0. A convergent sequence of integers is constant from some s_0 on. By Weierstrass t^{s_0}dκ' = 0, so κ' lives on {0}. κ({0}) = ∫\_{h=0}h dμ = 0. So all c_s are equal and c_1 = c. A second proof is in 6.4.

**(7.8).** For p = 0, 1, 2 the index j_p is the first one of a block of n indices, and the other two are outside this block, because j_1 ≥ j_0+n and j_2 ≥ j_1+n. So (G2) with t = 0 applies. An iterated limit of integers from a finite set that equals c means that the value is c for 𝔮-almost all j_0, then j_1, then j_2.

**(7.9).** The order of the choices is correct for each p; only finite intersections of sets in 𝔮 are used. z_m−z_{m'} = ε_p(λ_{j_m}−λ_{j_{m'}}), so the points z_m are again independent. They belong to S, hence to C∩P.

**Conclusion (line 455).** For a fixed n ∈ ℕ the properties are first-order. X is internal and contains all n ≥ 1, so it contains an infinite n. For all k ∈ ℕ the points y+q(z_k−y), q ∈ ℤ, are in P, so z_k−y ∈ Γ_y∩H = H_y. ρ(f,y) = 0 means that f_y is a finite sum over cosets of subgroups of dimension < r. One of these cosets contains r+1 independent points z_k−y, which is impossible.

## 5. Section 8, the use of Sections 2–6, and six groups of questions, (a) to (f)

**Use of Sections 2–6.** I re-derived (N), Lemma 1, 2.3, 2.4, (3.1)–(3.5), Lemma 2 with (S), Lemma 3, Lemma 4, (5.1), Lemma 5, Lemma 6 and Lemma 7 with (6.4), and found no error. Sections 7 and 8 use the following, and each time the hypotheses are satisfied.
- (2.2) and 2.4 for (7.7) and for "Theorem A' implies Theorem A"; (U1), (U2) for the conclusion of Lemma 8.
- (C), Lemma 1(a) and the definition of ρ: if ρ(f,y) = 0, then f_y is a finite sum over cosets of subgroups of H_y of dimension < r.
- (3.5) and Lemma 3 for r = 0: the function f(x+p)1_H(p) is internal, has finitely many values, vanishes outside H, and its restriction to Γ_x is in B(Γ_x).
- Lemma 7 for r ≥ 1: f is internal, integer-valued, in 𝓑, and 0 outside C∩P.

**(8.1).** The induction hypothesis is (8.1) for *all* internal cosets of dimension < r and *all* internal integer-valued f ∈ 𝓑. This is what is used, for D'\_I and f'. For r = 0 and C∩P ≠ ∅ one has C ⊂ P and H ⊂ Γ_x, and Lemma 3 can be applied at x. For r ≥ 1: f' = f−Σm_j1_{D_j} vanishes on P∖C, because D_j ⊂ C, and it is internal, integer-valued and in 𝓑; Lemma 7 gives exactly the hypothesis ρ(f',y) = 0 of Lemma 8; the inclusion–exclusion formula is correct.

**(a) Ω unbounded, not closed, with empty interior; sequences to infinity, to the boundary, to an extreme ray.** All this is irrelevant for the proof; see the beginning of Section 3. *Where the proof stops in dimension 3.* I followed 11.1 (Δ_n = ℤ³, Ω_n = Ω_0, f = 1 on \*V and 0 elsewhere on P, r = 3, C = Γ).
- Sections 3–6 use only convexity and remain true. The functions τ_a²−2τ_ax_1+x_2 and τ_a²x_1−2τ_ax_2+x_3 are > −1 on Ω_0 and 0 at v_a, and their linear parts have values in \*ℤ on Γ = \*ℤ³. So the linear parts vanish on Γ_{v_a}, that is, Γ_{v_a} ⊂ {p_1(1,2τ_a,3τ_a²)}. Hence dim Γ_{v_a} ≤ 1, and v_a+Γ_{v_a} contains no other point of \*V. So every f_y is 0 or the indicator function of one point, ρ(f,y) = 0 for all y ∈ P, and Lemma 7 changes nothing: f' = f.
- So for Ω_0 already the statement of Lemma 8 is false, because every plane contains at most three points v_j. In its proof one can take λ_j = v_j. The proof stops at the sentence **"By Lemma G we may assume that the sequence of the points x_j = π(λ_j) ∈ Ω is good"** (line 429); for r = 3 the bracket after it needs Ω = v+𝒦. No subsequence of (v_j) is good: by the claim in 11.1 no sum ±v_a±v_b±v_c with different indices and two signs + is in Ω_0, so (G1) fails for s = 1 and all three patterns.
- What becomes false after that can be seen already in the subgroup ℤ³, with the measure μ of 11.1 (W = V): the weak\* limit of the characters is the constant h = N/(N+1). So c_0 = 1 and c_1 = (N/(N+1))², and "They are integers" (line 439) fails, because the integrals belong to points outside P.
- *Geometric reason.* Four vectors x_1,…,x_4 ∈ ℝ³ with positive determinants satisfy c_1x_1−c_2x_2+c_3x_3−c_4x_4 = 0 with c_i > 0: two signs against two. If c_i is the largest coefficient, then −x_i plus the two vectors with the other sign is a nonnegative combination of the four vectors. This gives (G1) for s = 1 (see 6.5). In ℝ⁴ the relation between five vectors has three signs against two. For any five of the vectors (1,v_j) the largest coefficient is one of the two, three vectors stand on the other side, and this argument gives no combination with coefficient sum 1. [For five indices j the coefficient of (1,v_j) is proportional to 1/Π_{k≠j}|τ_j−τ_k|. So the second one is larger than the first one, the fourth one is larger than the fifth one, and since τ_{j+1} ≥ 5τ_j, the third one is at most (1/5)(5/4)² times the second one.]

**(b)** See Section 4. The sequences (λ_j) and the limit h are external, but only finitely many λ_j are used at a time. The only place where infinitely many points of one local group are needed is the conclusion, and there the set X is internal.

**(c)** In the proof of Theorem A there is no Riesz product (only in Section 11). The bounds that are used are |f| ≤ ‖f‖\_𝓑 on P and |μ|(G) < ∞. Values of μ̂ outside P are never used: (2.2) and (3.5) concern P, Lemma 5 uses only points of z+Γ_z ⊂ P, and in (7.7) the tuples for which the sum might be outside P do not influence the iterated limit.

**(d)** f = Σm_j1_{C_j} with finitely many internal cosets gives g_n = Σm_j1_{C_{j,n}} on P_n for 𝔭-almost all n. This is (1.1) with s = Σ|m_j|, counted with multiplicity (the cosets in (1.1) need not be different), and it contradicts the choice of g_n for n > Σ|m_j|.

**(e)** The text proves and uses only one direction: convex sets in ℝ^d follow from convex cones in ℝ^{d+1} (line 46; correct, with g' = g⊗1_{\{1\}}, ‖g'‖ ≤ ‖g‖). Line 340 is the same idea for the points. The converse is not claimed. Δ_n, π_n, Ω_n and g_n are arbitrary in the proof by contradiction. So L and L' do not depend on them, and in (i) not on d, because 2.3 replaces d by D.

**(f)** See Section 7.

**Constants.** N_0 is chosen after s or n and depends on nothing else; j(s) and j'(n) come after the sequence; s_0 depends on the sequence and is not used later; in (7.9) j'(n) is fixed before the indices. I found no circular choice and no unstated genericity or smallness assumption. The theorems that are used (Ramsey, Banach–Alaoglu for L^∞ = (L¹)\*, Weierstrass, dominated convergence, Łoś, overspill) are applied with their hypotheses satisfied.

**The proposed text for the sheet.** Item (5) and the paragraph "Method" say no more than Sections 2–8 prove. (For cones the text also covers translates.) In "Method" the lemma on signed sums is mentioned without the condition of Lemma G (c) on the position of the points. This is correct: by Ramsey's theorem, applied to the triples, every sequence in such a set has a subsequence that satisfies one of the three conditions in (c).

## 6. Second derivations

Notation of Section 7.1: D(i,j,k) > 0 for i < j < k; *cone* means the set of the linear combinations of the x_i with coefficients ≥ 0 that are not all 0; it is contained in 𝒦.

### 6.1 A proof of (7.4) by Cramer's rule

Let F = {o = k_0 < k_1 < … < k_m = o'}, m ≥ 2, and let all S_{kl} and S_∞ be ≥ 0 and not all 0. So x ≠ 0. Let σ_h = [x_o,x_{k_h},x] for h = 1,…,m. Then σ_1 = S_{ok_1} ≥ 0 and σ_m = −S_∞ ≤ 0. Let h ≤ m−1 be the largest index with σ_h ≥ 0. Then σ_{h+1} ≤ 0. For k = k_h and l = k_{h+1} Cramer's rule gives

D(o,k,l)x = S_{kl}x_o − σ_{h+1}x_k + σ_hx_l.

The three coefficients are ≥ 0, and they are not all 0. So x is in the cone. ∎

### 6.2 A proof of (G1) that uses only monotonicity (no N_0, no types)

By Ramsey's theorem we may assume that D is monotone in each variable. Let (P1), (P2), (P3) mean that D(i,j,k) is non-decreasing in its first, second, third index, and (M1), (M2), (M3) that it is non-increasing. The two equations of Step 2 give α(j,k,l,m) < β(i,j,k,m) and β(i,k,l,m) < γ(i,j,k,l). So (P1) ⇒ (P2) ⇒ (P3) and (M3) ⇒ (M2) ⇒ (M1). Therefore one of the following is true: (M1) and (P3); or (P1), (P2), (P3); or (M1), (M2), (M3). The third case is the mirror image of the second one (reversal as in Step 3). Let j_0 < … < j_{2s}, s ≥ 1, F_0 = {j_0,…,j_{2s}}.

*Case (M1), (P3).* Take e_{j_h} = (−1)^h, o < j_0, o' > j_{2s} and F = F_0∪{o,o'}. Let k, l be neighbours in F. The first sum in S_{kl} is an alternating sum that begins with + and whose terms do not increase in absolute value, by (M1). So it is ≥ 0. The second sum ends with +, and its terms do not decrease in absolute value, by (P3). So it is ≥ 0. S_∞ = Σ(−1)^hD(o,j_h,o') is at least its first term if (P2) holds, and at least its last term if (M2) holds; so S_∞ > 0. By (7.4) x is in the cone.

*Case (P1), (P2), (P3).* Take the pattern (−1,1,−1,1,…,−1,1,1). Let q' = j_{2s}, choose o between j_{2s−1} and q', and let F = F_0∪{o}.
- Let k, l be neighbours with l < q'. The first sum in S_{kl} has the signs −,+,−,… and terms that do not decrease in absolute value. So it is ≥ 0, or it is ≥ −D(j_r,k,l), where j_r is the largest element of F_0 below k. The second sum is D(k,l,q') plus an alternating sum that ends with + (or is empty), so it is ≥ D(k,l,q'). By (P3), (P2), (P1): D(j_r,k,l) ≤ D(j_r,k,q') ≤ D(j_r,l,q') ≤ D(k,l,q'). So S_{kl} ≥ 0.
- S_{oq'} = Σ_{h<s}(D(j_{2h+1},o,q')−D(j_{2h},o,q')) ≥ 0 by (P1).
- S_∞ = D(j_0,j_1,q')+Σ_{1≤h<s}(D(j_0,j_{2h+1},q')−D(j_0,j_{2h},q')) ≥ D(j_0,j_1,q') > 0 by (P2).

By (7.4) x is in the cone. ∎

### 6.3 A proof of (G2) by Cramer's rule

Let n ≥ 2, T = n+1, and use the types ↑, ↓, ∼ of Step 2 and (g), (s) of Step 6 with a number N ≥ 100(n+2) in the place of N_0. Let i = j_m < j = j_{m'} and w = z_m+t(z_{m'}−z_m). By convexity t = ±T is enough. As in the text it is enough to treat (↓,∗,↑), (↑,↑,↑) and (∼,↑,↑), and in the last case the four subcases (+), (−) with (g), (s). I write w, or the only vector that has a negative coefficient in w, in a basis of three vectors of the sequence.

**(↓,∗,↑)**, pattern (1,−1,1), p = 1, w = x_a−(1−t)x_i−tx_j+x_c. For t = ±T exactly one of the coefficients −(1−t), −t is negative, say that of x_h, h ∈ {i,j}, and its absolute value is ≤ n+2.
- β of type ↑: choose o' > c. Then x_h = Ax_a+Bx_c−Cx_{o'} with A = D(h,c,o')/D(a,c,o') = α(a,h,c,o') ≤ 1/N, B = D(a,h,o')/D(a,c,o') = 1/β(a,h,c,o') ≤ 1/N, C = D(a,h,c)/D(a,c,o') > 0. Insert this for x_h: the coefficients of x_a and x_c are ≥ 1−(n+2)/N > 0, and that of x_{o'} is > 0.
- β of type ↓: choose o < a. Then x_h = Ax_a+Bx_c−Cx_o with A = D(o,h,c)/D(o,a,c) = β(o,a,h,c) ≤ 1/N, B = D(o,a,h)/D(o,a,c) = 1/γ(o,a,h,c) ≤ 1/N, C = D(a,h,c)/D(o,a,c) > 0. Conclude as before.
- β of type ∼: choose o < a and o' > c, and expand w in the basis x_o, x_i, x_{o'}. The numerators of the coefficients are D(a,i,o')+tD(i,j,o')−D(i,c,o'); D(o,a,o')−(1−t)D(o,i,o')−tD(o,j,o')+D(o,c,o'); −D(o,a,i)−tD(o,i,j)+D(o,i,c). The first is > 0, because D(i,k,o')/D(a,i,o') = α(a,i,k,o')β(a,i,k,o') ≤ 1/(N−1) for k = j, c. The second is > 0, because the numbers D(o,·,o') differ by factors in [1−1/N, 1+1/(N−1)] and the sum of the coefficients is 1. The third is > 0, because D(o,i,j)/D(o,i,c) ≤ 1/N and D(o,a,i)/D(o,i,c) = 1/(β(o,a,i,c)γ(o,a,i,c)) ≤ 1/(N−1).

**(↑,↑,↑)**, pattern (−1,1,1), p = 0, w = −(1−t)x_i−tx_j+x_b+x_c. Again exactly one of x_i, x_j has a negative coefficient; call it x_h. Choose b < o < c. Then x_h = Ax_b+Bx_c−Cx_o with A = D(h,o,c)/D(b,o,c) ≤ 1/N, B = D(h,b,o)/D(b,o,c) ≤ 1/N³, C = D(h,b,c)/D(b,o,c) > 0. Conclude as before.

**(∼,↑,↑).** The basis and the three numerators, in the order of the basis, are:

| Case | w | Basis, position of o | R_h | Numerators |
|---|---|---|---|---|
| (+)(g), t = ±T | −(1−t)x_i−tx_j+x_b+x_c | x_i, x_o, x_c; b < o < c | D(h,o,c) | (R_b−R_i)−t(R_j−R_i); D(i,b,c)−tD(i,j,c); D(i,o,c)+tD(i,j,o)−D(i,b,o) |
| (+)(s), t = T | −x_a+(1−T)x_i+Tx_j+x_c | x_a, x_o, x_c; j < o < c | D(h,o,c) | (R_i−R_a)+T(R_j−R_i); TD(a,j,c)−(T−1)D(a,i,c); D(a,o,c)+(T−1)D(a,i,o)−TD(a,j,o) |
| (+)(s), t = −T | −x_a+(1+T)x_i−Tx_j+x_c | x_j, x_c, x_o; o > c | D(h,c,o) | (R_i−R_a)−T(R_j−R_i); D(j,c,o)+D(a,j,o)−(1+T)D(i,j,o); (1+T)D(i,j,c)−D(a,j,c) |
| (−)(g), t = ±T | (1−t)x_i+tx_j−x_b+x_c | x_b, x_c, x_o; o > c | D(h,c,o) | (R_i−R_b)−t(R_i−R_j); D(b,c,o)−(1−t)D(i,b,o)−tD(j,b,o); (1−t)D(i,b,c)+tD(j,b,c) |
| (−)(s), t = T | x_a+(T−1)x_i−Tx_j+x_c | x_j, x_c, x_o; o > c | D(h,c,o) | (R_a−R_i)+T(R_i−R_j); D(j,c,o)−D(a,j,o)−(T−1)D(i,j,o); D(a,j,c)+(T−1)D(i,j,c) |
| (−)(s), t = −T | x_a−(1+T)x_i+Tx_j+x_c | x_a, x_o, x_c; j < o < c | D(h,o,c) | (R_a−R_i)−T(R_i−R_j); TD(a,j,c)−(1+T)D(a,i,c); D(a,o,c)+(1+T)D(a,i,o)−TD(a,j,o) |

The first numerator is ≥ 0 by the definition of the subcase. The second and the third are > 0, since one term dominates: D(x,k,c)/D(x,l,c) = 1/β ≤ 1/N for x < k < l < c; D(x,k,o)/D(x,o,c) = 1/(βγ) ≤ 1/N² for x < k < o < c; D(x,k,o)/D(k,c,o) = 1/(αβ) ≤ 1/(N−1) for x < k < c < o; and in the numerators in which only the first index varies the quotients are in [1−1/N, 1+1/(N−1)] and the sum of the coefficients is ≥ 1. So w is in the cone. ∎

Together with Step 3 of the text (Ramsey, diagonal sequence, reversal) and the exclusion of (o), 6.1–6.3 are a complete second proof of Lemma G (b).

### 6.4 The moment step in Lemma 8 without the limit s → ∞

Let c_s = ∫t^sdκ(t) ∈ ℤ for all s ≥ 0, ‖κ‖ ≤ ‖μ‖ and κ({0}) = 0. Choose k ≥ 1 with 4^{−k}‖μ‖ < 1, and let q(t) = (t(1−t))^k = Σ_i(−1)^i binom(k,i)t^{k+i}. For every s ≥ 0 the number ∫t^sq(t)dκ(t) = Σ_i(−1)^i binom(k,i)c_{s+k+i} is an integer, and its absolute value is ≤ 4^{−k}‖μ‖ < 1. So it is 0. By Weierstrass q dκ = 0. So κ is concentrated in {0,1}, and since κ({0}) = 0, it is κ({1})δ_1. Hence c_s = κ({1}) for all s ≥ 0. ∎

### 6.5 (G1) for s = 1 in three lines

For four indices, say 1, 2, 3, 4, we have D(2,3,4)x_1−D(1,3,4)x_2+D(1,2,4)x_3−D(1,2,3)x_4 = 0. Let the coefficient of x_i have the largest absolute value M_0, let x_k, x_l be the two vectors with the other sign and x_h the fourth one. If M_k, M_l, M_h are the absolute values of their coefficients, then −x_i+x_k+x_l = (1−M_k/M_0)x_k+(1−M_l/M_0)x_l+(M_h/M_0)x_h is in the cone. So among any four indices there are three for which some pattern works. By Ramsey's theorem one pattern works for all triples of a subsequence. This is an independent check of the patterns of the text: i = 1 gives (−1,1,1), i = 2, 3 give (1,−1,1), i = 4 gives (1,1,−1).

## 7. Computer tests

All tests except T7 and T8 are exact (integers or fractions). T7 and T8 are floating-point computations; they are numerical evidence only, and no verdict depends on them. The programs are in `checks/integer-valued-transforms-2`.

- **T1** (`lemmaG_tests.py`): the identities for S_{kl}, S_∞, the two equations of Step 2, (7.6) and the reversal rule, in 300 random configurations.
- **T2** (same file): (7.4) agrees with an independent test of membership in the cone in 4000 random cases, also for points on the boundary.
- **T3** (same file): the 15 model sequences of Section 3.
- **T4** (`text_steps_tests.py`): every inequality that is stated in Steps 4, 5 and 6, with the indices o, o' of the text, in 3420 random cases of all types: all of them hold.
- **T5** (`second_derivation_tests.py`, `monotone_G1.py`, `four_term_relation.py`): the arguments in 6.1, 6.2, 6.3 and 6.5; 2700 explicit representations for 6.3, more than 10⁷ choices of indices for 6.2: no failure.
- **T6** (`counterexample_path.py`, `five_term_signs.py`): for N = 1 and v_1,…,v_7, among all 2187 sums with coefficients −1, 0, 1 only the seven points v_j are in Ω_0. In the plane region y > x²−1 all alternating sums of length 3, 5, 7 of the points (5^j,25^j), j ≤ 7, are inside. The remark on five vectors at the end of 5(a) holds in 3960 cases.
- **T7** (`moment_mechanism.py`, `run_m7.py`), a finite form of Lemma 8. Let N_m be the smallest norm of a measure on 𝕋^m whose transform is 1 at e_1,…,e_m and 0 at all sums of length 3, 5, … with one fixed family of patterns. By the moment argument N_m must tend to infinity.

| m | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|
| alternating patterns, N_m ∈ | 1.155 | [1.297,1.303] | [1.426,1.435] | [1.537,1.557] | [1.627,1.679] |
| patterns (−1,1,…,−1,1,1), N_m ∈ | 1.155 | [1.269,1.278] | [1.357,1.376] | [1.440,1.480] | [1.495,1.581] |

  The values grow, as they must. For the plane region and the points x_j = (5^j,25^j) of T6 the first row is a lower bound for the norm of the indicator function of {x_1,…,x_m} on P. For Ω_0 and the points v_j of 11.1 the corresponding norm is ≤ 1+1/N for all m, with the N of 11.1.
- **T8** (`small_sets_triangle.py`), P = {a ∈ ℕ² : a_1+a_2 ≤ n}: all nonempty subsets Λ, up to the symmetries of the triangle. s(Λ) is the exact minimal number of signed cosets. The table shows the smallest norm of 1_Λ on P among the sets with the given s.

| n | orbits | s = 1 | s = 2 | s = 3 | s = 4 |
|---|---|---|---|---|---|
| 2 | 19 | 1 | 1.15–1.17 | – | – |
| 3 | 207 | 1 | 1.04–1.07 | 1.32–1.34 | – |
| 4 | 5727 | 1 | 1.14–1.16 | 1.27–1.29 | 1.38–1.44 |

  For each n the smallest norm increases with s, in agreement with Theorem A. Such small n cannot say more.

## 8. What I did not check

- Sections 1 and 9–14 I read once, not line by line. I noticed no error there. In 11.1 I checked the claim and the measures, because I needed them for question (a).
- I did not check the statements about the literature.
- The proof gives no explicit L(M,D), as the text says; I did not try to find one.

## 9. Conclusion

The proof of Lemma G, Lemma 8 and the end of the proof of Theorem A is complete and correct as written. The only change I recommend is the half sentence in F1.
