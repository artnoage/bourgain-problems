*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the paper `papers/p133-stability-pseudo-conformal-blow-up-line.tex`, about its version before the corrections (sha256 `9ae986aa794e752c...`). The corrections F1 to F7 and the reference in F8 (i) are carried out in the published version; its sentence on dimension two was adapted, because `NOTE-STABILITY-DIMENSION-2.md` now treats this case. No human has checked the paper or this report. The programs are in `checks/paper-stability-audit`. sha256 of the original report: `b6c72b067a8b36a851cea6612b7b0bb0c91288fda7bde3121da3bbdd9af0f16a`.*

# Audit of the paper "Finite-codimensional stability of pseudo-conformal blow-up for the quintic nonlinear Schrödinger equation on the line"

Date: 30 December 2026.

Object: `p133-stability-pseudo-conformal-blow-up-line.tex` (37 pages), sha256 `9ae986aa794e752cce25e7bb18d9e018f3cd1d7df4189eeb2dc125bb8cce0e13` (verified), and the PDF, sha256 `b6a8f37417360c22e602378b660521163934b1ea53b649914774d538bd6552e8`. "l." means a line of this .tex. Numbers of statements and formulas are those of the PDF.

How I worked. I read the .tex completely seven times (l. 1-1630), and l. 60-1630 once more against the finished report. I derived every statement again by hand. The first three readings, most of the literature and the first numerical tests were finished before I opened the two earlier audit reports. The identities of Sections 2, 3 and 9.2 were also checked with exact computer algebra. Numerical tests are evidence only; no verdict below rests on them.

Notation: κ = N/2 + 3/4, T = ⟨τ⟩, λ = |t|, `F` and `G` are the transform and its inverse, `K` is the generalised kernel, `H` is the space of pairs of odd functions in X_N, `H₀` is its subspace of functions that vanish at k = 0 to order N. ‖·‖ without index is the L² norm.

---

## 1. Result

**The paper as a whole: VALID WITH MINOR FIXES.** I found no mathematical error and no gap. The fixes concern wording only. Two of them are needed (F1, F2), the others are optional. They were delivered as a patch, which has been applied.

| Statement | Lines | Verdict | The constants depend on | Where N is used |
|---|---|---|---|---|
| Theorem 1 (a)-(d) | 133-145 | VALID | N | N even, N ≥ 8 (through Theorem 2; also N/2 must be an integer) |
| Theorem 2 (a)-(d) | 155-177 | VALID | r, C: N; C_c: N, c; ε₁: N, r; in (c) r also on Z₀ | N even: Lemmas 4.4, 6.1, 7.4; N ≥ 8: Lemma 7.1 |
| Lemma 2.1 | 267-278 | VALID | M; C_g also on g; (c) also on the compact set of λ | - |
| Lemma 2.2 | 302-312 | VALID | - | - |
| Lemma 2.3 | 332-339 | VALID | r₁ on the map g | - |
| Lemma 3.1, (S1), (S2) | 443-453 | VALID | absolute | - |
| Lemma 3.2 | 482-494 | VALID | none | - |
| Lemma 3.3, (S3) | 526-528 | VALID | none | - |
| Lemma 3.4, (S4) | 574-576 | VALID | none | - |
| Lemma 4.1 | 602-612 | VALID | a, b | - |
| Lemma 4.2 | 685-697 | VALID | a, b | - |
| Proposition 4.3 | 749-759 | VALID | absolute | - |
| Lemma 4.4 | 843-855 | VALID | N | N even |
| Lemma 5.1 (B1)-(B7) | 890-901 | VALID | N; (B4) also on g; never on T | - |
| Lemma 5.2 | 962-976 | VALID | exact identities | - |
| Lemma 5.3 | 1000-1013 | VALID | N, c₀, linear in C_K; never on τ | - |
| Proposition 5.4 | 1052-1060 | VALID | N; (a) also on c | - |
| Lemma 6.1 | 1090-1092 | VALID | N | N even |
| Proposition 6.2 | 1125-1131 | VALID | N | - |
| Lemma 7.1 | 1220-1225 | VALID | N | **N ≥ 8** (only here) |
| Lemma 7.2 | 1248-1253 | VALID | ε₀, r₀, C: N | - |
| Lemma 7.3 | 1259-1268 | VALID | N | κ > 3; N − 2 even |
| Lemma 7.4 | 1303-1305 | VALID | exact count | N even |
| Proposition 9.1 | 1426-1432 | VALID | (a) N; (b) also on ũ, u (harmless) | (b): **N ≥ 10** |
| Corollary 9.2 | 1488-1493 | VALID | - | N ≥ 10 |
| Data of Bourgain-Wang, density | 1501-1503 | VALID | - | N ≥ 10, see F1 |
| Proposition 9.3 | 1510-1512 | VALID | θ₀, r: N | - |
| Symmetries, even data | 1518-1524 | VALID | - | - |
| Proposition 9.4 | 1529-1531 | VALID | - | - |
| Section 9.4 | 1562-1575 | VALID | - | - |
| Abstract, Sections 1.1-1.5 | 80-244 | VALID WITH MINOR FIXES | - | F1, F3-F6 |
| Provenance | 1577-1578 | VALID WITH MINOR FIXES | - | F2 |

**What is proved.** Theorems 1 and 2 are proved for every even N ≥ 8. Proposition 9.1(b), Corollary 9.2 and the consequences for the solutions of [BW97] are proved for every even N ≥ 10. The proofs use only standard facts of analysis; the consequences for [BW97] also use Theorem 1′ of that paper. Not proved, and not claimed in the paper: that the codimension 2N+6 is optimal for blow-up with the profile and the rate of S, that data outside M behave differently, and anything in dimension d ≥ 2 or near the solutions of [BW97] with a large regular part.

The paper has no numbered remarks. Theorem 1 is not in the literature as far as I can see (Section 8). The credit is fair. All literal quotations are exact.

---

## 2. Findings

All findings are about wording. None of them touches a proof.

**F1. N ≥ 10 is missing in two sentences (l. 189 and l. 1424). Small, should be corrected.** "In particular M contains the data u(−1) of the solutions of [BW97] ..., and these data are dense in M." The proof (l. 1501-1503) needs Proposition 9.1(b), so N ≥ 10. For N = 8 one has κ − 1 = 15/4 < 4, and the proof does not apply. (For N = 8 the nestedness of the manifolds, l. 1563, gives the inclusion only for φ that are small in X₁₀, and it does not give the density.) The sentence before speaks about N ≥ 10, but "in particular" can be read as a statement for all N ≥ 8. New text: "In particular, for N ≥ 10 the manifold M contains the data ...", at both places.

**F2. The Provenance paragraph is out of date (l. 1578). To be adapted by the author.** "The paper as a whole was not audited" is no longer true after this report. A possible text is in the diff.

**F3. "Cannot be avoided", "is necessary" (l. 185 and l. 1527). Optional.** Proposition 9.4 says that M₀ does not contain a neighbourhood of Q in Q + Y for any closed Y of finite codimension. It says nothing about data outside M₀ that also lead to blow-up like S. The two short sentences are a little stronger than the proposition. New text: "Within M₀ the correction cannot be avoided", and at l. 1527 "... in the description of M₀ is necessary ... It says nothing about data outside M₀."

**F4. "The space Y₀ is explicit" (l. 183). Optional.** What is shown is that Y₀ is described by 2N+6 conditions. They contain the function ρ (solution of L₊ρ = y²Q) and the derivatives at k = 0 of the transform, which is defined by the distorted waves. New text: "The space Y₀ is described by 2N+6 real linear conditions in Lemma 7.4."

**F5. "The paper is self-contained: ... everything is proved" (l. 244). Optional.** This is true for Theorems 1 and 2. The consequences in Section 9.1 use [BW97, Theorem 1′]. New text in the diff.

**F6. "is open", "These questions are open" (l. 224, l. 226). Optional.** These are statements about the state of the literature. Better: "As far as we know, ...".

**F7. z and w have two meanings (l. 1424-1486). Optional.** In Section 9.1 z is a solution of (1.1), while the proof uses "the notation of Section 8", where z(τ) is the profile. Also w is the remainder of [BW97] and the potential sech²(2y). One sentence at the beginning of Section 9.1 is enough; it is in the diff.

**F8. Remarks on references. Optional.**
(i) l. 199: the item [Ra04] has no location. (An open copy is on the web, file `coursjapon.pdf`, 50 pages, file date 23 June 2004; I read p. 13-14 there.) The same informal statement is in a published and open text of the same author: P. Raphaël, *On the singularity formation for the nonlinear Schrödinger equation*, Clay Math. Proc. 17 (2013), 269-323, p. 296: "Bourgain and Wang [8] observed however that S(t) can be stabilized on a finite codimensional manifold, and they do so by integrating the flow backwards from the singularity." This sentence uses the word "manifold", so it is good to name it at l. 199, where the paper explains the difference. The reference is in the diff.
(ii) l. 111: one could also quote [BW97, p. 197] for the fact that (1.1) has no blow-up solution with mass smaller than that of the ground state.
(iii) l. 143, last sentence of Theorem 1(d): [BW97, p. 197-198] recall that the blow-up solution of minimal mass is unique up to the invariances. This fits the statement "z\* = 0 only for S(−1)" and could be mentioned.
(iv) l. 1505: for z\* = 0 a uniqueness statement with a low rate is known: D. Cao, Y. Su, D. Zhang, arXiv:2105.14554v1, Theorem 1.3 (for one bubble: rate (T−t)^ζ in H¹ with ζ ∈ (0,1)).

I name no passage as wrong. No passage is superfluous to a degree that matters.

---

## 3. Answers to the special questions

### 3.1 Where are the hypotheses on N used?

* **N even.** Lemma 4.4, because `F`[Af] = −i(1+k²)`F`[f] gives only even powers of k (it is used with m = N, and with m = N−2 in Lemma 7.3); Lemma 6.1, where k² is moved N/2 times; the count in Lemma 7.4; and X_{N/2} in Theorem 1(a).
* **N ≥ 8.** Only in Lemma 7.1. The bound with ⟨τ⟩^{−1/2} for n(τ) needs 4 − κ ≤ −1/2, that is κ ≥ 9/2, that is N ≥ 15/2. (Boundedness of 𝒩_m alone needs κ ≥ 4, that is N ≥ 13/2; for even N this is the same condition.) For N = 6 the exponent 4 − κ = 1/4 is positive and the method stops. The weaker conditions κ > 3 (Lemma 7.3(b)) and 2κ > 4 are then satisfied.
* **N ≥ 10.** Only in Proposition 9.1(b), where min(B, κ−1) > 4 is needed, and therefore in Corollary 9.2 and in the consequences for [BW97].

This agrees with what the paper says at l. 1236 and l. 1563.

### 3.2 Are the constants independent of τ and T? Is a constant used before it is chosen?

The constants are independent of τ and T, and no constant is used before it is chosen. In detail: in Sections 4 to 6 the dependence on T is always written as an explicit power, and no constant depends on τ, T, t or on the parameter s in (B5), (B7). The order of the choices is: Y₁, k₁ (absolute); constants of Lemmas 4.4 to 7.1 (N); ε₀ (from Lemma 2.3(c) applied to Φ = id − 𝒩); r₀; r ≤ 1 (N, in Theorem 2(c) also Z₀; in Section 9 r is made smaller finitely many times, l. 1421); ε₁ (N, r). There is no circle. In Proposition 9.1(b) the constants may depend on ũ and u. This is harmless, because τ₁ is chosen after them and the conclusion is M(τ₁) = 0.

### 3.3 Is "codimension exactly 2N+6" proved for the manifold?

Yes, for the manifold and not only for the construction.

1. Y₀ has codimension exactly 2N+6. By (7.7) f ↦ (P₀f, `F`[f]) is an isomorphism from X_N onto `K` × `H`. The six conditions act on the first factor. The 2N conditions act on the second factor; they are the real and imaginary parts of ∂_k^j h_±(0), j = 1, 3, ..., N−1. The functions k^jχ₁ and ik^jχ₁ show that they are linearly independent. The conditions with even j are empty because h_± are odd.
2. M₀ is, inside the open set V = {Q + f′ + g : f′ ∈ U, g ∈ Z₀}, the graph of a real-analytic map G: U → Z₀ over an open set U ⊂ Y₀ (l. 1339-1343). So dim Z₀ = 2N+6 is its codimension in the sense of (1.6).
3. The codimension in (1.6) does not depend on the choices, because m = codim T_pM and T_pM is defined by C¹ curves in M (l. 131). So no other chart can give another number.
4. A consistency check from the other side: M is parametrised by z\* ∈ P_N, and P_N has real codimension 2N in X_N (N complex conditions at x = 0). The remaining 6 is dim `K`.

What is not claimed, and what the paper says clearly: the number is not optimal for blow-up like S (Sections 1.2, 1.4, 9.2, 9.4).

### 3.4 Is every sentence of the abstract and of Section 1 covered?

| Place | Claim | Covered by |
|---|---|---|
| Abstract | manifold, codimension, profile, rate, regular part | Theorem 1, Lemma 7.4 |
| Abstract | "stays small in a weighted Sobolev space" | (1.7), space X_{N/2} |
| Abstract | parametrisation; N ≥ 10 | Theorem 1(d); Corollary 9.2 |
| Abstract | transform due to Buslaev-Perelman; spectral facts known | Sections 3.1 and 4 with references, read by me |
| l. 103-109 | the result and the sentence of [BW97] | compared with the scan, Theorem 1′ and p. 201 |
| l. 111 | (1−ε)S(−1) gives a global solution | reference [MN23, p. 1], read by me |
| l. 125, l. 131 | X_N^♭ ↔ P_N; tangent space and codimension well defined | clear; proved in the text |
| l. 147 | blow-up point and concentrated mass | Theorem 1(c) |
| l. 181 | (1.11), tangent space, formula for z\* | l. 1349, Theorem 2(c), (8.6) |
| l. 183-187 | Y₀, correction, codimension | Lemma 7.4, Theorem 2(c), Propositions 9.3 and 9.4; F3, F4 |
| l. 189 | form S + z + w, characterisation | Proposition 9.1, Corollary 9.2; F1 |
| Sections 1.3, 1.4 | statements about the literature | Section 8 below; F6 |
| l. 220 | "seem to be new" | consistent with my search |
| Section 1.5 | idea of the proof | agrees with Sections 5 to 7 |
| l. 244 | "self-contained" | F5 |

---

## 4. The parts that were not in the audited text

### 4.1 Section 9.1

**Proposition 9.1(a).** With q = u − S and g = q − z one has ig_t + g_xx + N₁ + N₂ = 0. Every mixed monomial |S|^i|q|^{5−i}, 1 ≤ i ≤ 4, is at most |S|⁴|q| + |S||q|⁴. The scaling x = λy gives ‖N₁‖ ≤ Cλ^{−2}‖Q⁴|η| + Q|η|⁴‖, and the last estimate of (1.9) gives Cλ^{κ−2}‖f‖. Since g(t) → 0 (both parts tend to z\*), Gronwall from t = 0 gives |t|^{κ−1}, and κ − 1 = N/2 − 1/4. The constant depends on N only. Correct.

**Proposition 9.1(b).** I checked the following points.

* Only an L² rate is assumed. The bound for γ_y is derived and not assumed. ṽ is of class C¹ with values in H^{N−2}, so dE/dτ = −Re⟨ṽ_yy + |ṽ|⁴ṽ, ṽ_τ⟩ = Re⟨iṽ_τ, ṽ_τ⟩ = 0 is legitimate for E = ½‖ṽ_y‖² − (1/6)‖ṽ‖₆⁶.
* The inequality of Gagliardo-Nirenberg type ‖φ‖_∞² ≤ ‖φ‖‖φ′‖ holds with constant 1 and gives ‖γ‖₆⁶ ≤ ‖γ‖⁴‖γ_y‖². The size of the constant does not matter, because ‖γ‖ → 0. So ‖γ_y‖ is bounded and ‖γ‖_∞ ≤ CT^{−B′/2} ≤ CT^{−2}, where B′ = min(B, κ−1).
* The number 4 comes from the kernel. The local part of D is quadratically small, |P₀[iD]| ≤ CT^{−2B′}M, and ∫_τ^∞ ⟨τ′−τ⟩³⟨τ′⟩^{−2B′}dτ′ ≤ C⟨τ⟩^{4−2B′}. This is smaller than ⟨τ⟩^{−B′} exactly for B′ > 4. The rest of D has the factor T^{−2}, which is integrable and gives a gain of T^{−1}.
* T^{−κ} ≤ T^{−B′} because B′ ≤ κ − 1. The boundary term ⟨τ′⟩^{3−B′} tends to 0.

Correct. The proof really needs N ≥ 10.

**Corollary 9.2** and the remark on a smaller set V′: both directions are correct. The set for V′ is {u₀ ∈ M : z\*(u₀) ∈ V′}, which is open in M.

**Solutions of Bourgain and Wang.** I compared with the scan of [BW97]: (1.1), (1.8), (1.17)-(1.25), Theorem 1′. P_A for d = 1 asks D^jφ(0) = 0 for j < A, the same as P_N in the paper. The remark on the phase is right: as printed, (1.8) has the phase −(|x|²−4)/(4t), but equation (1.1) needs +(|x|²−4)/(4t). For t < 0 this is −x²/(4|t|) + 1/|t|, the phase of S. The constant c is handled correctly by gauge invariance. Since ‖w‖ ≤ |t|^N in X_N and N ≥ 10 > 4, Proposition 9.1(b) applies with t₀ = min(δ, 1).

**Density.** It suffices that C_c^∞(R∖{0}) is dense in P_N. By Hardy's inequality |x|^{−i}∂^{b−i}g ∈ L², and ε^{−i} ≤ C|x|^{−i} on the support of χ₁(·/ε), so χ₁(·/ε)g → 0 in X_N by dominated convergence. Correct.

### 4.2 Lemma 2.3 (real-analytic maps)

(a) The rearrangement is justified by the binomial identity for the norms. (b) The constant term is treated separately, so all j_i ≥ 1 and the majorant is Σ‖R_m‖q^m with q < ϱ. (c) Γ is ½-Lipschitz on the closed ball of radius r₁, so g is injective with ‖g(x)‖ ≥ ½‖x‖ and a continuous inverse. The coefficients P_j are bounded by the Taylor coefficients of the inverse of s − Σ‖R_m‖s^m, so the inverse is a power series near 0. For the other points x₀ the same is applied to Dg(x₀)^{−1}(g(x₀+h) − g(x₀)), and the continuity of the global inverse identifies it with the local one. This gives openness and analyticity on the whole ball. Correct. In Proposition 9.3 the lemma is applied on a product set and not on a ball. This is covered: the inverse is continuous, so the images of all open subsets of the ball are open.

### 4.3 Theorem 1(d)

z\* = Wf with W the composition of the isomorphisms Y₀ → X_N^♭ (Theorem 2(b)), Fourier transform, dilation and multiplication by e^{ix²/4}. The formula f = β^{−1}(P(C^{−1}u₀ − Q)) makes sense on the open set {u₀ : P(C^{−1}u₀ − Q) ∈ U}, which contains M, and it is real-analytic by Lemma 2.3(b), (c). z\* = 0 gives f = 0, Ψ(0) = 0 and u₀ = CQ = S(−1). Correct.

### 4.4 Lemmas 2.1, 2.2, 7.4, 4.1 and formula (8.5)

* **Lemma 2.1.** A_b² ≤ A_{b−1}A_{b+1} + CA_{b−1}A_b by one integration by parts; absorption gives ΣA_b ≤ C(A₀ + A_M). Density, algebra property, uniform bounds and strong continuity are correct.
* **Lemma 2.2.** Computed again by hand: the terms with v, y²v and yv_y cancel, and |E|⁴ = λ^{−2}. Correct.
* **Lemma 7.4.** See 3.3.
* **Lemma 4.1.** The cut-off is needed and is correct. For small k the contraction on [0,∞) may fail, so f₁ is constructed on [Y₁,∞) and continued. For large |k| the continuation would not give bounds that are uniform in k, so there f₁ is constructed on [0,∞). Both have the same leading term e^{iky}e₁, and the combination with χ₁(k/2k₁) is again a solution for each k. The continued solution is used only for |k| ≤ 4k₁, a compact set. The case b ≥ 2 follows from (E_k), with the bounds ⟨k⟩^{b−1} for f₁ − e^{iky}e₁ and ⟨k⟩^b for f₃.
* **(8.5).** x^a∂_x^b[λ^{−1/2}g(x/λ)] has the norm λ^{a−b}‖y^a∂_y^bg‖, and here g = e^{−iλy²/4}ξ. The derivatives of the exponential give polynomials in y with coefficients bounded for λ ≤ 1, and they are absorbed by e^{y/4}. So (8.5) holds for all a + b ≤ N. For a + b ≤ N/2 the exponent is at least 3/4. The remark at the end of l. 1403 (b ≤ a + N/2) is correct as well.

### 4.5 Proposition 9.4, even data, Section 9.4

**Proposition 9.4.** Step 1: sf = f_s + Ψ(f_s) gives β(f_s) = sPf, so f_s = sf + O(s²) and f ∈ Y₀. Step 2: mass conservation and (1.10) give ‖f‖ = ‖Lf‖ on Y, and ‖Lf‖² = (1/2π)‖`F`[f]‖². Step 3: polarisation on Y gives Re⟨Af, f⟩ = 0 if f, Af ∈ Y, but for f = e^{iπ/4}φ one has Re⟨Af, f⟩ = 6∫wφ² > 0. Such φ ≠ 0 exists because X_N/Y has finite dimension. Correct for every closed Y of finite codimension.

**Even data.** Codimension N + 4: the even part of `K` is spanned by iQ, ΛQ, iy²Q, ρ, and `F`₊ gives 2·N/2 = N conditions. Correct.

**Section 9.4.** The manifolds are nested because ω_T ≤ 1. For odd N the count is 4(N−1)/2 + 6 = 2N + 4. The decay τ^{−3/2} for ∂_kh_{∞,+}(0) ≠ 0 is right, and then ∫(τ′−τ)³τ′^{−3}dτ′ diverges. The expansion |x| + (i/2)δ₊′(0)x² + O(|x|³) is right.

**The sign in Martel-Naumkin.** The remark at l. 1575 is right. I checked it in three ways.

1. In [MN23, arXiv v1] Λ_k g = ((1−k)/2)g + xg′ (their (1.23)). If ψ₁ → −(|x| + c₁), then −Λ₃ψ₁ → −c₁, not c₁. So (2.8) has to be κ\* = +c₁/2.
2. Formula (8.6) of the paper gives κ\* = ½δ₊′(0), and c₁ = δ₊′(0), because ∂_kp₊(y,0) = y + δ₊′(0) + O(e^{−y/2}).
3. Matching: for x > 0 the function z = x + iκ\*(x² + 2it) solves iz_t + z_xx = 0, and the inner region forces z(t,0) = c₁|t|z_x(t,0). So 2κ\*|t| = c₁|t| and κ\* = c₁/2.

Numerically δ₊′(0) = −3.4305, so κ\* ≈ −1.715.

---

## 5. The other sections

**Sections 1.2, 2.1.** Definitions are complete. The uniqueness argument (l. 256-260) is correct for C(I; H¹).

**Section 2.5.** (2.3)-(2.9) are correct. In (2.8) the two components of a wave rotate with opposite signs; this is the reason for f̄ in the transform.

**Section 3.** Lemma 3.1: Jordan chains Q′, iyQ (odd) and iQ, ΛQ, iy²Q, ρ (even). The chains stop because ⟨yQ, Q′⟩ ≠ 0 and ⟨ρ, Q⟩ = ½‖yQ‖² ≠ 0. Lemma 3.2: all identities checked by hand and by computer algebra. Lemma 3.3: 𝒯g = Eg with g = 𝖣³b ≠ 0 gives E real and E > 1 by (3.10); this removes the gap, the edges and all non-imaginary ν in one step. For the embedded case the decay O(e^{−√2|y|}) makes all boundary terms in (3.13) O(e^{−√2|y|}), and α₊α₋ = 4φ′² − 4tanh²(2y)φ² ≥ 2φ′² gives strict positivity. Lemma 3.4: every term of [𝒯, χ_R]g without a derivative on g has χ_R″, χ_R⁗ or w′, so the commutator is O(R^{−2}) on a set of length O(R). Correct.

**Section 4.** Lemma 4.2: Δ₊ ∈ −ikμ + O₁ and Δ₋ ∈ 1 + O_{−1}; no zero by the flux identity and (S3) for k ≠ 0, by (S4) for k = 0. This is the only place where (S4) enters. c_σ is real and odd. Proposition 4.3(c): the kernel splits into a Dirichlet kernel, a Riemann-Lebesgue term and an error O(Xe^{−X/2}); the sum frequencies do not contribute since k, k̃ > 0. (d): I − `S′S` is a Hankel operator with kernel h_σ(x+y), and h_σ and zh_σ are in L², because e^{2iδ_σ} − ε_σ ∈ H¹. So P₀ is compact, its range is finite-dimensional and A-invariant, and (S3) makes A nilpotent there. (4.10) follows from the skew-symmetry of A for Ω. Lemma 4.4: there are no boundary terms at y = 0 in the k-derivatives. Correct.

**Section 5.** (5.2) and the two derivatives are correct for all T ≥ 1. (B5): the energy argument is legitimate for Schwartz functions, and the induction goes from b = N down to 0. (B6): the exponents are 4N − 2 for i = 0 and ½(i − 4N + 3/2) for i ≥ 1. Lemma 5.2: the constants e^{−3πi/4} and e^{iπ/4} and all phases are right. Lemma 5.3: the three regions give T^{−3/4−N/2}, T^{−N+(2N−3)/4} = T^{−κ} and T^{−N}. Proposition 5.4: correct; C_c → ∞ for c → 0, which is harmless.

**Section 6.** Lemma 6.1: no boundary terms, because g = 0 near y = 0 and growth e^{y/4} meets decay e^{−y/2}. The auxiliary pair (g, g̃) is needed because the iteration mixes g and its conjugate. Proposition 6.2: the terms of degree m ≤ 4 and the localised part of degree 5 give T^N·T^{−2κ} = T^{−3/2}; the sine part of degree 5 gives T^{−2}; the E-part gives T^{N−5κ}. The weights e^{−y/8}·e^{y/4}·e^{−4y/32} multiply to 1. Gauge invariance (6.1) is used at the right places. Correct.

**Section 7.** Lemma 7.1: (B1) is used in the right direction (the norm with index ⟨τ⟩ is bounded by the norm with index ⟨τ′⟩, τ′ ≥ τ). Lemma 7.2: correct. Lemma 7.3: h_∞ ∈ `H₀` follows from the bound of the norm of h_∞ with each fixed index T₀ and (B2). Theorem 2(b): on the half-line ςy > 0 the difference of the two free solutions has a Fourier transform that vanishes for k > 0, so by (5.12) its L²(0,∞) norm tends to 0. Correct. Theorem 2(c), (d): see 3.3 and 3.2.

**Section 8.** λτ = 1 − λ; the singular phases cancel exactly; T^{−1} ≤ √2 λ. The constant in (8.6) is e^{−3πi/4}·i = e^{−iπ/4}. (b) follows from (a) and |∂_xS| = λ^{−3/2}|Q′ − (iλ/2)yQ|. (c): the mixed term is split at |x| = λ^{1/2}. Correct.

**Section 9.2.** Proposition 9.3: DΘ(0,0)(α, f) = αiQ + f is injective because P₀(iQ) = iQ and P₀ = 0 on Y₀. The five derivatives of the symmetries were computed by hand and by computer algebra. Correct. The caution at l. 1522 (the other symmetries are not differentiable on X_N) is right.

---

## 6. Second derivations of the two most critical steps

I regard as most critical (i) the main nonlinear estimate (6.2), because it decides that the profile stays in the same space X_N, and (ii) the completeness Ran P₀ = `K`, because the codimension depends on it.

### 6.1 The estimate (6.2), by traces at k = 0

For T ≥ 1 let |||h|||\_T := ‖h‖\_{X_N} + Σ_{j<N} T^{(N−j)/2−1/4} |∂^jh(0)|. All constants depend on N only (in the local decay also on c₀ and C_K).

**(E) ‖h‖\_{B_T} and |||h|||\_T are equivalent, uniformly in T.**
"‖h‖\_{B_T} ≥ c|||h|||\_T": ω_T^{−1} ≥ ⟨k⟩ gives the first term. On I = [0, T^{−1/2}] one has ω_T^{−1} ≥ (T/2)^{1/2}. With g = ∂^jh and |g(0)| ≤ |I|^{−1/2}‖g‖\_{L²(I)} + |I|^{1/2}‖g′‖\_{L²(I)} one gets |∂^jh(0)| ≤ CT^{1/4−(N−j)/2}‖h‖\_{B_T}.
"‖h‖\_{B_T} ≤ C|||h|||\_T": write h = Σ_{j<N} ∂^jh(0)k^jχ₁/j! + h^♭. The flat part satisfies ‖h^♭‖\_{B_T} ≤ C‖h‖\_{X_N} by Hardy. For b ≤ j, ∫\_{|k|≤2}(k²+1/T)^{−(N−b)}k^{2(j−b)}dk ≤ CT^{N−j−1/2}; for b > j the function ∂^b(k^jχ₁) lives on 1 ≤ |k| ≤ 2 and gives O(1). So ‖k^jχ₁‖\_{B_T} ≤ CT^{(N−j)/2−1/4}.
Hence (B1) up to a constant, (B2) and (B4).

**(B5).** Let |s| ≤ 1/T. The part ‖·‖\_{X_N} is clear. For the traces let m = ⌈(N−j)/2⌉ and e^{−iu} = Σ_{i<m}(−iu)^i/i! + ρ_m(u), |ρ_m(u)| ≤ C|u|^m min(1, 1/|u|), and insert u = sξ² in ∂^j(e^{is∂²}h)(0) = (1/2π)∫(iξ)^je^{−isξ²}ĥ(ξ)dξ. The terms with i < m give at most CT^{−i}|∂^{j+2i}h(0)| with j + 2i ≤ N − 1, which is admissible. The remainder is at most C|s|^m∫|ξ|^{j+2m}min(1, (|s|ξ²)^{−1})|ĥ|dξ. If j + 2m = N, this is C|s|^{m−1/4}‖∂^Nh‖; if j + 2m = N + 1, it is C|s|^{m−3/4}‖∂^Nh‖. In both cases the power is |s|^{(N−j)/2−1/4} ≤ T^{−(N−j)/2+1/4}.

**(B6).** ãu₁···u₅ vanishes near 0, so by (E) only its X_N norm matters. If no derivative falls on ã, use the algebra X_N. Let i ≥ 1 derivatives fall on ã and b_j on u_j, and let b = i + b₁ + ... + b₅ ≤ N. The support is 1/(2τ) ≤ k ≤ 1/τ, ã^{(i)} = O(τ^i), and by Taylor's formula |∂^{b_j}u_j| ≤ CT^{−(N−b_j)/2+1/4}|||u_j|||_T there. The total exponent, with T^{−1/2} from the length of the interval, is (i+b)/2 − 5N/2 + 3/4 < 0.

**(B7).** For |s| ≤ T the X_N norm costs T^N. Since ∂^i(e^{isk²})(0) = O(T^{i/2}), the traces cost at most T^{(N−j)/2−1/4+j/2} = T^{N/2−1/4}.

**Local decay.** Let K(y,0) = 0 as in Lemma 5.3, where K is one of the kernels of Proposition 5.4, so all k-derivatives are O(e^{−c₀y}) for |k| ≤ 2. Split g as in (E).
*Polynomial part.* The amplitude ∂_y^ℓK·k^jχ₁ is smooth and vanishes to order j + 1 at k = 0. Stationary phase gives O(τ^{−(j+2)/2}e^{−c₀y}). With |∂^jg(0)| ≤ T^{−(N−j)/2+1/4}|||g|||_T the product is T^{−N/2−3/4} = T^{−κ} for every j. This explains the number κ.
*Flat part, |k| ≤ 2.* ∂_y^ℓKχ₁g^♭ = km₀ with m₀ ∈ H^N and ∂^im₀(0) = 0 for i < N. One integration by parts gives τ^{−1} and m₁ = ∂_km₀. By Parseval ∫e^{∓iτk²}m₁dk = cτ^{−1/2}∫e^{±iξ²/4τ}m̂₁dξ. In the expansion of the exponential the terms of order i < N/2 vanish, because ∂^{2i}m₁(0) = 0 for 2i ≤ N − 2. The remainder is at most Cτ^{−N/2}‖|ξ|min(1, 4τ/ξ²)‖·‖∂^{N−1}m₁‖ ≤ Cτ^{−N/2+3/4}‖∂^{N−1}m₁‖. Total: τ^{−1−1/2−N/2+3/4} = τ^{−κ}.
*|k| ≥ 1.* N integrations by parts and (K2) give τ^{−N}.

**Conclusion.** Local decay gives ‖F_loc‖_{X_N} ≤ CT^{−2κ}Π, and (B7) gives T^{N−2κ} = T^{−3/2}. For the sine part of degree 5, g = cτ^{−2}e^{(i/4τ)∂²}[ãF^{(5)}(u₁,...,u₅)] with u_j = e^{−(i/4τ)∂²}H_j, and (B5), (B6), (B5) give T^{−2}Π. The E-part is at most CT^{N−5κ}Π. This is (6.2) with constants that do not depend on τ. ∎

### 6.2 ker `F` = `K`, by the spectral theory of 𝒯 = 𝖣²(𝖣\*)²

This replaces the Hilbert-Schmidt argument in Proposition 4.3(d). It uses parts (a)-(c) of that proposition, Lemma 4.4(a), Lemma 3.2 and the virial identity (3.13). (S4) is used only through the existence of the waves.

*Step 0.* Ran P₀ = ker `F`, because `FG` = I. P₀ maps H⁴ into H⁴ and P₀(H⁴) is dense in ker `F`. `K` ⊂ ker `F` because 0 = `F`[A⁴n] = (1+k²)⁴`F`[n] for n ∈ `K`. So it suffices to show ker `F` ∩ H⁴ ⊂ `K`. Let f = a + ib be in this space, a and b real.

*Step 1.* The matrix of the products of Q′, ΛQ, ρ with Q, yQ, y²Q has the rows (0, −½‖Q‖², 0), (0, 0, −‖yQ‖²), (½‖yQ‖², 0, \*). Its determinant is ¼‖Q‖²‖yQ‖⁴ ≠ 0. So after subtracting an element of `K` we have a ⊥ Q, yQ, y²Q and b ⊥ Q′, ΛQ, ρ. We show a = b = 0.

*Step 2.* Let a_k = p_σ + q_σ and b_k = p_σ − q_σ. Then `F`_σ[f] = ⟨a, b_k⟩ + i⟨b, a_k⟩ with real a_k, b_k, so both parts vanish: `F`[a] = 0 and `F`[ib] = 0.

*Step 3.* 𝖣𝖣\* ≥ 1, so (𝖣\*)³: H³ → L² is injective with closed range (ker 𝖣³)^⊥ = {Q, yQ, y²Q}^⊥. So a = (𝖣\*)³α with a real function α ∈ H³.

*Step 4.* Let g_{σ,k} := 𝖣³b_k. It is bounded, has parity −σ and satisfies 𝒯g = (1+k²)²g by (3.8). It is not 0 for k ≠ 0: otherwise b_k = (c₀+c₁y+c₂y²)Q, then (3.11) gives b_k = 0 and a_k = 0, which is false. For real α ∈ H³ the map U_σ[α] := `F`\_σ[(𝖣\*)³α] is bounded into L²(dk), it is ⟨α, g_{σ,k}⟩ for α ∈ C_c^∞, and U_σ[α] = `F`\_σ[a] = 0 for our α.

*Step 5.* 𝒯 ≥ 1 is self-adjoint and has no eigenvalue: E ≤ 1 is excluded by (3.10), and for E = (1+k²)² > 1 eigenfunctions are O(e^{−√2|y|}) and (3.13) applies. For k > 0 the bounded solutions of 𝒯g = (1+k²)²g of one parity form a space of dimension exactly 1. It is at least 1, because boundedness is one linear condition (no e^{μy}) on a two-dimensional space. Suppose it is 2. The map to the coefficients of e^{iky}, e^{−iky} is injective, since there is no eigenfunction, so there is a solution g ~ e^{−iky} at +∞. But the form g‴h̄ − g″h̄′ + g′h̄″ − gh̄‴ − (2+6w)(g′h̄ − gh̄′) is constant in y; it is 0 at y = 0 if g and h have the same parity, and for h = g it tends to 4ik(1+k²) ≠ 0. So the bounded solutions are multiples of g_{σ,k}.

*Step 6.* By Stone's formula the spectral projection for a compact Δ ⊂ (1,∞) has a density e_E(y,y′) that is continuous, bounded for E ∈ Δ, symmetric, and solves 𝒯e = Ee in each variable. (The boundary values of the resolvent exist for E > 1: a solution that is outgoing at both ends has flux 0, so it decays, so it is an eigenfunction, so it is 0.) By Step 5 e_E = Σ_σ c_σ(E) g_{σ,k}⊗g_{σ,k} with c_σ continuous on (1,∞). Hence ‖E(Δ)α‖ ≤ C_Δ‖U[α]‖ for α ∈ C_c^∞, and by density for α ∈ H³. So E(Δ)α = 0 for our α and all such Δ. Since 1 is not an eigenvalue, α = 0, and a = 0.

*Step 7.* Let a′ := L₋b ∈ H². Then `F`_σ[a′] = ⟨L₋b, b_k⟩ = (1+k²)⟨b, a_k⟩ = 0, and a′ ⊥ Q, yQ, y²Q because L₋ maps these functions to 0, −2Q′, −4ΛQ and b ⊥ Q′, ΛQ. By Steps 3 to 6 a′ = 0. So b ∈ RQ, and b ⊥ ρ with ⟨Q, ρ⟩ ≠ 0 gives b = 0. ∎

---

## 7. Attempts to break the statements

**By examples and consistency.**

* (1−ε)S(−1) must not be in M, since its solution is global. Indeed Q ∉ Y₀, because Ω(Q, iQ) = −‖Q‖² ≠ 0.
* The conditions defining Y₀ contain Re∫fQ = 0 and Im∫fQ′ = 0, so mass, energy and momentum have zero first derivative on Y₀. This agrees with ‖v‖² = ‖Q‖² + ‖v₊‖² and E(v) = ½‖∂v₊‖², which are quadratic in f.
* z\* = 0 only for S(−1): all other data in M have mass ‖Q‖² + ‖z\*‖² > ‖Q‖². This agrees with the uniqueness of the minimal-mass blow-up solution recalled in [BW97, p. 197-198].
* e^{iθ}S(−1) ∉ M for small θ ≠ 0, as the paper says: iQ ∉ Y₀, and the difference e^{iθ}S − S has no limit in L².
* The virial law for v agrees with (8.6): ‖xz\*‖² = 4‖∂v₊‖².
* Mass conservation at second order gives a relation between the quadratic part Ψ₂ of Ψ and the linear flow: 2Re∫QΨ₂(f) = ‖v₊‖² − ‖f‖². I checked it by hand from the integral equation (7.1), (7.3); it holds.
* Lemma 5.3 is sharp: h = kχ₁(kT^{1/2}) reaches T^{−κ}.
* For N = 6 the proof of Lemma 7.1 fails, and for N = 8 the proof of Proposition 9.1(b) fails. So both restrictions are really used by the method.

**Numerically (evidence only; double precision, no error bounds).**

* Δ₊(0) = 0.16757, Δ₋(0) = −0.12599. For 0 ≤ k ≤ 60 the minima of |Δ₊|/⟨k⟩² and |Δ₋| are 0.1676 and 0.1260, both at k = 0. The phases have the limits of Lemma 4.2(d).
* `F` vanishes on `K` up to 4·10^{−4} (truncation). For two test functions of norm 1.78 and 1.88, ‖f − P₀f − `GF`f‖ ≈ 3·10^{−5}; |`FG`h − h| ≤ 2·10^{−5}.
* Norm equivalence (E) for N = 8, h = k^je^{−k²/2} (j ≤ 9) and one random combination, T from 1 to 10^{10}: the quotient stays between 0.74 and 2.35.
* Local decay for h ~ k^n at k = 0, predicted exponent (n+2)/2. Observed for τ = 15 → 30 → 60 → 120: n = 1: 1.48, 1.52, 1.47; n = 3: 2.27, 2.26, 2.47; n = 5: 3.39, 3.52, 3.38; n = 7: 4.06, 4.38, 4.43; n = 9: 5.21, 5.44, 5.09. Predicted: 1.5, 2.5, 3.5, 4.5, 5.5.
* Formula (7.10) with all phases, order 9 at k = 0: the relative L² difference of the linear flow and e^{iτ∂²}v₊ is 1.0·10^{−2}, 6.9·10^{−4}, 5.8·10^{−5}, 2.0·10^{−6}, 4.3·10^{−8} at τ = 2, 4, 8, 16, 30.
* Full equation, h_∞ prescribed (order 9 at k = 0), solved backwards from τ = 30 (step 0.002). For the sizes 0.1, 0.05, 0.025 the mass of v(0) minus ‖Q‖² is 0.01022470834, 0.00255617711, 0.00063904430 against ‖z\*‖² = 0.01022470830, 0.00255617708, 0.00063904427. The scheme conserves the mass, so this tests (1.10) and the formula for z\*, not Ψ itself. The linear part f alone would give 0.0123 in the first case, so Ψ(f) ≠ 0. After subtraction of the error of the scheme for S, ‖Ψ(f)‖/size² is 2.21, 2.14, 2.10 (before subtraction 2.18, 2.03, 1.69). This is consistent with a quadratic, non-zero Ψ.
* Proposition 9.1(a), full equation, ‖u − S − z‖ computed against the same scheme for S. For a profile of order n = 9 (covered with N = 8, where (a) gives the exponent 3.75) it falls from 1.4·10^{−3} at |t| = 1/3 to 5.8·10^{−8} at |t| = 1/21, a mean exponent of 5.2; from |t| = 1 on the mean exponent is 4.9. For n = 5 (outside the theorem; the same method would give about n/2 = 2.5) the mean exponents are 3.6 and 3.1. This is consistent with (a). The paper does not claim that its exponent is sharp.

No test contradicts the paper.

---

## 8. Literature

**Read and compared (versions).** [BW97] Numdam scan; [KrS09] journal version, JEMS 11 (2009), and arXiv version; [Per01] text reached through the DOI page; [MRS13] arXiv:1010.5168v1; [MMRS14] arXiv:1412.2375v1; [MMNR16] arXiv:1502.04594v1; [KK23] arXiv:2009.02943v2; [MN23] arXiv:2212.00064v1; [CG25] arXiv:2306.03668v1; [KLR09] arXiv:0808.2324v1; [NS12] arXiv:1007.4025v2; [Ra04] open copy; [RSZ24] arXiv:2110.04107v1; [BP92] Numdam; [BP93] Russian text, mathnet.ru; [KrS06] arXiv:math/0501126v1; [CGNT08] arXiv:math/0611483v1; [Li25] arXiv:2507.11259v1; [CGP26] arXiv:2503.02957v2; [Kim26] arXiv:2610.26111v1; [Mar22] arXiv:2110.01492v1; [Ria24] arXiv:2310.01019v4; [MS11] arXiv:1003.2474v2. I read the passages that the paper uses, not every paper from the first to the last line. Volumes, pages and years were compared with Crossref.

**Two surveys, not cited in the paper, both open.** P. Raphaël, Clay Math. Proc. 17 (2013), 269-323, Section 4.3 (see F8(i)). G. Perelman, *Formation of singularities in nonlinear dispersive PDEs*, Proc. ICM 2022, Vol. 5, 3854-3879, Section 3: it recalls S, its uniqueness at minimal mass, the solutions of Bourgain-Wang in dimensions 1 and 2, [KrS09] ("see also") and [MRS13]. It names no theorem on a manifold of data for the mass-critical equation.

**Not open to me.** The journal version of [RSZ24], from which the paper quotes. In arXiv v1 Theorem 1.4 is the statement for the NLS (d = 1, 2, regular parts flat to a high order, uniqueness in a class with rate (T−t)^{4+ζ} that includes a gradient term), and it agrees with l. 197 and l. 1505. I also did not see the journal versions of the papers that are cited in arXiv versions. Not read, because not open or not available to me: Bourgain's book of 1999 (the paper quotes it only through [KrS09, p. 4]), Bourgain GAFA 2000, Merle-Raphaël 2005, Raphaël ICM 2014.

**Quotations.** All quotations in Sections 1.1, 1.3 and 3.1 were compared with the texts, by eye and once more by a script that ignores spaces, hyphens and line breaks. They are exact. Page and theorem numbers are right for the versions named.

**Is the credit fair and complete?** Yes. In particular:

* [BW97]: the paper says correctly that the construction starts at the blow-up time, that (3.47) gives a Lipschitz dependence with a loss of regularity, and that the statement on data is only an expectation.
* [KrS09]: the paper says correctly that Theorem 1.3 there prescribes data at a fixed time, loses only one condition besides the symmetries, and is in this respect much stronger; and that continuity of the parameters is not shown, so no manifold is obtained. The authors say this themselves on p. 5.
* [MRS13] (d = 2, radial; extension called straightforward on p. 6), [MMRS14, Section 2.7 (1)], [MMNR16, Theorem 1.5 and p. 4], [KK23, Theorem 1.3]: reported correctly.
* [NS12, p. 6] writes that [KrS09] "established the existence of a codimension 1 submanifold (albeit with no regularity and in a strong topology)". The paper explains at l. 201-205 why this is not a manifold in its sense. This is right.
* Spectral facts: the priority of [Per01] and [BP93] is stated, and the paper claims only parts of the proofs as new.

Optional addition: a reference to centre-stable manifolds for supercritical NLS besides [KrS06], for example W. Schlag, Ann. of Math. 169 (2009), 139-227 (bibliographic data only; I did not read it for this audit).

**Is Theorem 1 already known?** I found no paper that contains Theorem 1 or 2, or any submanifold of data for pseudo-conformal blow-up of the quintic equation on the line. The search consisted of 73 arXiv queries and nine web searches on 30 December 2026; the newest paper that the queries returned is dated 29 December 2026. Related papers that turned up and that I judged by their abstracts only:

* arXiv:2304.02078 (finite-codimensional stability of self-similar profiles, mass-supercritical), 2509.03637 (multi-solitons, supercritical, manifold of finite codimension), 2206.08156 (centre-stable manifold with internal modes);
* 2105.14554 (uniqueness of multi-bubble blow-up; here I also read Theorem 1.3), 2104.11690 (mass equal to that of the soliton), 2610.13752v1 (minimal-mass blow-up for the quintic equation on a star graph), 2508.07787v2 (half-wave equation: blow-up solutions as in [BW97] and their instability);
* 2602.21968v2 (universal bound for the blow-up rate), 2612.14629v2 (mass decomposition at the blow-up time, 11 December 2026), 2612.38282v1 (blow-up for negative energy, 23 December 2026).

None of them contains the result. A negative search result is not a proof of novelty.

---

## 9. Comparison with the two earlier audits (opened after my own Steps 1-4)

Reports read completely: `AUDIT-A-STABILITY.md` (spectral and linear part), `AUDIT-B-STABILITY.md` (nonlinear part and proofs), and the note `NOTE-STABILITY-DIMENSION-1.md`, all in `source/hunt-2026-12-29/targets/p133`. Both reports say VALID WITH MINOR FIXES, with findings on wording and credit only. I agree with them on all common parts. All their findings are carried out in the paper. Their values Δ₋(0) = −0.12599 and Δ₊(0) = 0.16757 agree with mine.

Not covered by them and derived here for the first time by an outside reader: Lemma 2.3, the last part of Theorem 1(d), Proposition 9.1, Corollary 9.2 and the consequences for [BW97], the present form of Proposition 9.4, the remark on even data, Section 9.4 with the sign in [MN23]. All correct.

My second derivations differ from theirs: Audit B uses the operator y + 2iτ∂_y for the term of degree 5, and I use traces also for (B5)-(B7) and for the local decay; Audit A uses a trace formula of Levinson type, and I use the spectral theory of 𝒯. The equivalent norm (E) was also found by Audit B.

---

## 10. Readability

The paper is readable for an expert who sees it for the first time. The idea is explained before the proof (Section 1.5), every step has a reason, and the places where N even, N ≥ 8 and N ≥ 10 enter are named. Limits of the result are stated openly (Sections 1.2 to 1.4, 9.4). The only double notation that can confuse is z and w in Section 9.1 (F7). Other letters with two meanings (n, K, P, E, D, M, T, G, a, b) are used only locally.

---

## 11. Limits of this audit

* I am an AI agent. This is not a human referee report.
* `suggested_changes.diff` applies to the .tex with the sha256 above. I compiled the original and the changed .tex with pdfLaTeX: no errors, no undefined references or citations, no overfull lines, 37 pages in both cases. The texts of the two PDFs differ only at the places of the diff and in line and page breaks.
* I cannot verify the sentence "Two more AI agents read these parts and found no error" in the Provenance.
* Nothing was pushed, posted or sent. No step was stopped by the platform. Some downloads failed for technical reasons (rate limit of the arXiv interface, old links of the publisher) and were done in another open way.

## 12. Files

In the output folder: `AUDIT.md` (this report); `suggested_changes.diff` (F1-F7 and the reference of F8(i); apply with `patch -p1` in the folder of the .tex); `NOTES.md` (notes after each step); `scripts/` (computer algebra, numerical tests, the comparison of the quotations and the arXiv queries, with logs).
