*Independent proof of Theorem A of `NOTE.md`, written on 30 December 2026 by an AI agent (Grok Bot using Grok Build) that was given only the statement. It did not see the text `NOTE.md`, its audit, or the sheet of Problem P063. The method is different: the proof in `NOTE.md` works with box norms and shortens the frequency interval step by step, while this one uses the inverse theorem for the U³ norm of Green and Tao and an extremal argument over all scales. A second AI agent read this proof line by line and found no gap. It is not refereed, and no human has checked it. The program for the check mentioned in Section 10, item 4, is `checks/independent-check_rtrick.py`. sha256 of the original file: a27e146e8e14a25949bcb15e2e865a1e4e70b879997870925acf30306b41d2e0.*

# Decay of ∫ f(x+α(y)) g(x+y) w(y) dy when w lives on {α' = a}, a ≠ 0, 1

The proof below uses one published theorem as a black box, the inverse theorem for the Gowers U³[N]-norm (Green–Tao 2008; quoted as Theorem 5.6).

## 0. Results

e(t) = exp(2πit), T_w(f,g)(x) = ∫ f(x+α(y)) g(x+y) w(y) dy; ‖·‖ is the norm of L²(ℝ), f̂ the Fourier transform. The two properties are: **(D)** for every compact interval Q the supremum of ‖T_w(f,g)‖\_{L²(Q)} over ‖f‖, ‖g‖ ≤ 1 with f̂ = 0 on (−N,N) tends to 0 as N → ∞; **(K)** the set of all restrictions of T_w(f,g), ‖f‖, ‖g‖ ≤ 1, to [0,1] is relatively compact in L²[0,1].

**Theorem 1 (the Claim).** Let α be real and C^∞, τ ∈ C_c^∞(ℝ), U = {τ ≠ 0}, a ∈ ℝ∖{0,1}, E = {y ∈ U : α'(y) = a}, |E| > 0, w = τ1_E, and assume

(∗)  lim_{|m|→∞} sup_{λ∈ℝ} | ∫\_E τ(y) e(λ(α(y)−y) + my) dy | = 0  (m real).

Then sup ‖T_w(f,g)‖\_{L²(ℝ)} over ‖f‖, ‖g‖ ≤ 1 with f̂ = 0 on (−N,N) tends to 0 as N → ∞, and the same holds with ĝ = 0 on (−N,N) instead. Hence T_w has (D) and (K).

**Theorem 2 (the form that is proved).** Let α ∈ C³(ℝ) be real, a ∈ ℝ∖{0,1}, and let E be a bounded measurable subset of {α' = a} with |E| > 0 and

(RM)  ∫\_E e(ξα(y) + θy) dy → 0 as |ξ| + |θ| → ∞.

Then the conclusions of Theorem 1 hold for every w ∈ L²(E).

Theorem 1 follows from Theorem 2 and Lemma 1.1 below ((∗) implies (RM)). The statements are qualitative; no rate is obtained.

**Plan.** By duality we have to bound a form Λ(f₁,f₂,f₃;W) with an arbitrary weight W on E. A soft decoupling (Section 4) reduces Theorem 2 to Theorem 4.1: Λ vanishes asymptotically if the frequencies are O(R), R → ∞, and the Fourier transform of W dy on the curve (α(y),y) is small for |ξ| = O(R). Theorem 4.1 is proved by an extremal argument *without loss* (Section 7). It needs a "1%-theorem" (Section 5: a function whose frequencies are nowhere concentrated at scale R^{1/2} contributes nothing; here (RM) and the U³ inverse theorem are used) and the stability of the equality case of a convolution inequality on a torsion-free group (Section 6).

## 1. Preliminaries

**Notation.** C denotes constants that depend only on α, a, E. F̂(ζ) = ∫ F(y) e(−ζy) dy. Put β(y) = α(y) − ay, so β' = 0 on E. If y ∈ E is not an isolated point of E, then also β''(y) = 0. E has only countably many isolated points; we delete them (this changes nothing). Taylor's formula at a point of E gives

(1.1)  |β(y) − β(y')| ≤ C|y−y'|³ for y, y' ∈ E.

Put θ₁ = α, θ₂(y) = y, θ₃ = 0. So θ_i(y) = a_i y + b_i β(y) with (a₁,a₂,a₃) = (a,1,0), (b₁,b₂,b₃) = (1,0,0), and **a₁, a₂, a₃ are distinct**. For i ≠ j, q ∈ ℝ and F ∈ L¹(ℝ)

(1.2)  ∫\_E |F(q + θ_i(y) − θ_j(y))| dy ≤ C‖F‖\_{L¹}.

*Proof.* β' is uniformly continuous on bounded sets and vanishes on E, so there is r₀ > 0 with |(θ_i−θ_j)'| ≥ |a_i−a_j|/2 at all points of distance ≤ r₀ from E. Cover E by finitely many intervals of length r₀ that meet E; on each of them θ_i−θ_j is monotone, and we can change variables. ∎

**The form.** For f₁,f₂,f₃ ∈ L²(ℝ) and W ∈ L²(E) (extended by 0) let

(1.3)  Λ(f₁,f₂,f₃;W) = ∬ W(y) f₁(x+θ₁(y)) f₂(x+θ₂(y)) f₃(x+θ₃(y)) dx dy.

Then ‖T_w(f,g)‖ = sup{|Λ(f,g,h;w)| : ‖h‖ ≤ 1}. The Cauchy–Schwarz inequality, applied to |W f₁| and |f₂ f₃|, shows absolute convergence and

(1.4)  |Λ(f₁,f₂,f₃;W)| ≤ ‖W‖ ‖f₁‖ ‖f₂‖ ‖f₃‖.

If W is bounded, then for {i,j,k} = {1,2,3}

(1.5)  |Λ(f₁,f₂,f₃;W)| ≤ C‖W‖\_∞ ‖f_i‖\_{L¹} ‖f_j‖ ‖f_k‖.

(Put q = x+θ_i(y); the form is ∫ f_i(q) ∫ W(y) f_j(q+θ_j−θ_i) f_k(q+θ_k−θ_i) dy dq; use Cauchy–Schwarz in y and (1.2).) Let

M_W(ξ₁,ξ₂) = ∫ W(y) e(ξ₁α(y) + ξ₂y) dy = [e(ξ₁β)W]^(−(aξ₁+ξ₂)),

where [F]^ = F̂. By Plancherel ∫ |M_W(ξ₁,ξ₂)|² dξ₂ = ‖W‖² for every ξ₁, and

(1.6)  Λ(f₁,f₂,f₃;W) = ∬ f̂₁(ξ₁) f̂₂(ξ₂) f̂₃(−ξ₁−ξ₂) M_W(ξ₁,ξ₂) dξ₁ dξ₂.

(For Schwartz functions this is Fourier inversion; the general case follows by continuity, because both sides are bounded by the right side of (1.4).) If the integral in (1.6) is restricted to a measurable set Ω ⊂ ℝ², then Cauchy–Schwarz with the factors 1_Ω f̂₁ M_W and f̂₂ f̂₃ shows that its modulus is at most

(1.7)  sup_{ξ₁} ( ∫ 1_Ω(ξ₁,ξ₂) |M_W(ξ₁,ξ₂)|² dξ₂ )^{1/2} ‖f₁‖ ‖f₂‖ ‖f₃‖.

*Modulations.* If ξ₁+ξ₂+ξ₃ = 0, then

(1.8)  Λ(e(ξ₁·)f₁, e(ξ₂·)f₂, e(ξ₃·)f₃; W) = Λ(f₁,f₂,f₃; W e(ξ₁α+ξ₂y)),  and M_{W e(ξ₁α+ξ₂y)}(η₁,η₂) = M_W(η₁+ξ₁, η₂+ξ₂).

**Lemma 1.1.** Let E and w = τ1_E be as in Theorem 1. Then (∗) implies (RM).

*Proof.* Let φ = α − y, so φ' = a−1 ≠ 0 on E. (i) *M_w(ξ,θ) → 0 as |ξ|+|θ| → ∞.* We have M_w(ξ,θ) = ∫ w e(λφ+my) dy with λ = ξ, m = ξ+θ. By (∗) this is small for |m| ≥ m₀, uniformly in λ. By (1.2) the map which sends F ∈ L¹(E) to the density of the image of F dy under φ is a well defined contraction L¹(E) → L¹(ℝ). Hence the images of w(y)e(my)dy, |m| ≤ m₀, have densities which form a compact set in L¹(ℝ), and by the Riemann–Lebesgue lemma M_w → 0 as |λ| → ∞, uniformly in |m| ≤ m₀.
(ii) Let 𝒩 be the set of all F ∈ L¹(E) with ∫ F e(ξα+θy) dy → 0 as |ξ|+|θ| → ∞. It is a closed subspace of L¹(E), it is invariant under multiplication by e(ξ₀α+θ₀y), and w ∈ 𝒩 by (i). By the Stone–Weierstrass theorem on the compact set {(α(y),y) : y ∈ closure of E}, 𝒩 contains wq for every q continuous on the closure of E, hence for every bounded measurable q (approximate q in L¹(|w|dy)). With q = 1_{|w|>1/j}/w we get 1_{E∩{|w|>1/j}} ∈ 𝒩, and j → ∞ gives 1_E ∈ 𝒩, since w ≠ 0 on E. ∎

The argument in (ii) also shows: *if (RM) holds, then ∫\_E F e(ξα+θy) dy → 0 as |ξ|+|θ| → ∞ for every F ∈ L¹(E).* From now on α, a, E are as in Theorem 2, with (1.1).

## 2. Asymptotic functions

We argue by contradiction, with sequences. To avoid passing to subsequences again and again we fix a non-principal ultrafilter 𝔭 on {1,2,…}. "For most n" means: for all n in some set of 𝔭; lim_𝔭 is the limit along 𝔭, which exists in [−∞,∞] for every real sequence. Nothing else about ultrafilters is used.

**2.1. The space ℋ.** Let ℋ be the space of bounded sequences f = (f_n) in L²(ℝ), modulo sequences with lim_𝔭 ‖f_n‖ = 0, with ⟨f,g⟩ = lim_𝔭 ⟨f_n,g_n⟩. It is a Hilbert space. (Completeness: if Σ_k ‖f^{(k)}‖ < ∞, choose representatives with ‖f_n^{(k)}‖ ≤ 2‖f^{(k)}‖ + 2^{−k} for all n; then (Σ_k f_n^{(k)})\_n represents the sum.) By (1.4)

Λ(f₁,f₂,f₃;W) := lim_𝔭 Λ(f_{1,n},f_{2,n},f_{3,n};W_n)

is well defined for f_i ∈ ℋ and W ∈ ℋ_E := {classes of bounded sequences in L²(E)}; it is 4-linear and bounded by the product of the norms. ℋ_E is a closed subspace of ℋ.

**2.2. Scales.** A *scale* is a sequence R = (R_n) with R_n ≥ 1. It is *infinite* if lim_𝔭 R_n = ∞, otherwise *bounded*. A *centre* is any real sequence ξ = (ξ_n). ξ = O(R) means lim_𝔭 |ξ_n|/R_n < ∞. Let

ℋ_{R,ξ} = { f ∈ ℋ : lim_{C→∞} lim_𝔭 ‖1_{|ζ−ξ_n|>CR_n} f̂_n‖ = 0 },  ℋ_R := ℋ_{R,0}.

This is a closed subspace, which depends only on the class of ξ modulo O(R). For f ∈ ℋ and every C the function with Fourier transform 1_{|ζ−ξ_n|≤CR_n} f̂_n belongs to ℋ_{R,ξ}. Hence

(2.1)  f ⊥ ℋ_{R,ξ} if and only if lim_𝔭 ‖1_{|ζ−ξ_n|≤CR_n} f̂_n‖ = 0 for every C;

(2.2)  if ξ−ξ' is not O(R), then ℋ_{R,ξ} ⊥ ℋ_{R,ξ'}.

Let P_{R,ξ} be the orthogonal projection of ℋ onto ℋ_{R,ξ}, and P_R = P_{R,0}. Fix a Schwartz function σ with 0 ≤ σ̂ ≤ 1, σ̂ = 1 on [−1,1], supp σ̂ ⊂ [−2,2], and put k_{C,n}(y) = CR_n σ(CR_n y) e(ξ_n y). Then

(2.3)  P_{R,ξ} f = lim_{C→∞} (f_n ∗ k_{C,n})\_n in ℋ.

Indeed, ‖f_n − f_n∗k_{C,n}‖ ≤ ‖1_{|ζ−ξ_n|>CR_n} f̂_n‖ settles the case f ∈ ℋ_{R,ξ}; and if f ⊥ ℋ_{R,ξ}, then ‖f_n∗k_{C,n}‖ ≤ ‖1_{|ζ−ξ_n|≤2CR_n} f̂_n‖ → 0 along 𝔭 by (2.1).

Multiplication by a fixed χ ∈ C_c^∞(ℝ) maps ℋ_{R,ξ} into itself, because (χf)^ = χ̂∗f̂, χ̂ is integrable and R_n ≥ 1. Passing to adjoints we see that it also maps the orthogonal complement of ℋ_{R,ξ} into itself.

**2.3. Modulus of continuity.** For F ∈ L²(ℝ), s > 0, A > 0

(2.4)  ‖1_{|ζ|≥1/s} F̂‖ ≤ sup_{|t|≤s} ‖F(·+t)−F‖,  ‖F(·+t)−F‖ ≤ 2πA|t| ‖F‖ + 2‖1_{|ζ|>A} F̂‖.

The second estimate is clear. For the first one note that ‖F(·+t)−F‖² = ∫ |F̂(ζ)|² |e(ζt)−1|² dζ, and that the mean value of |e(ζt)−1|² over |t| ≤ s is 2 − 2 sin(2πζs)/(2πζs) ≥ 1 if |ζ|s ≥ 1. Consequently

(2.5)  f ∈ ℋ_R if and only if lim_{κ→0} lim_𝔭 sup_{|t|≤κ/R_n} ‖f_n(·+t)−f_n‖ = 0.

**2.4. Admissible weights.** Let 𝒲 be the closure in ℋ of the set of classes of sequences (W_n) in L²(E) with sup_n ‖W_n‖\_∞ < ∞. 𝒲 is a closed subspace of ℋ_E; it is invariant under multiplication by sequences (m_n) with sup_n ‖m_n‖\_∞ < ∞; every w ∈ L²(E), viewed as a constant sequence, is in 𝒲. (The restriction to 𝒲 is essential. For general W ∈ ℋ_E Theorem 4.1 is false: f₁,f₂,f₃,W can concentrate together at a point.) We say that W ∈ 𝒲 *satisfies V(R)*, R a scale, if

lim_𝔭 sup{ |M_{W_n}(ξ₁,ξ₂)| : |ξ₁| ≤ CR_n, ξ₂ ∈ ℝ } = 0 for every C.

This makes sense for classes, because |M_W| ≤ |E|^{1/2}‖W‖. By (1.8)

(2.6)  if W satisfies V(R), ξ₁ = O(R) and ξ₂ is any centre, then W e(ξ₁α+ξ₂y) satisfies V(R).

## 3. Three lemmas on scales

**Lemma 3.1.** Let R be a scale (bounded or infinite), W ∈ ℋ_E, and ξ, ζ centres.
(a) If W ∈ ℋ_{R,ζ} and lim_𝔭 |ξ_n|/R_n² < ∞, then e(ξβ)W ∈ ℋ_{R,ζ}.
(b) If W ∈ ℋ_R and lim_𝔭 |ξ_n|/R_n = ∞, then lim_𝔭 ‖1_{|z|≥c|ξ_n|} [e(ξ_nβ)W_n]^(z)‖ = 0 for every c > 0.

*Proof.* Let F_n = e(ξ_nβ)W_n (zero off E). For all y, t we have

(3.1)  |F_n(y+t) − F_n(y)| ≤ |W_n(y+t) − W_n(y)| + C|ξ_n||t|³|W_n(y)|:

if y and y+t are in E this is (1.1); if at most one of them is in E it is trivial. (a) We may assume ζ = 0 (multiply W by e(−ζ_n y)). For |t| ≤ κ/R_n the last term in (3.1) has norm ≤ C'κ³R_n^{−1}‖W_n‖. So (2.5) for W implies (2.5) for F. (b) Use (2.4) with s = 1/(c|ξ_n|). For |t| ≤ s the last term in (3.1) has norm ≤ Cc^{−3}|ξ_n|^{−2}‖W_n‖ → 0, since |ξ_n| → ∞; and sup_{|t|≤s} ‖W_n(·+t)−W_n‖ → 0 by (2.5), since sR_n → 0. ∎

**Lemma 3.2.** Let R be a scale, ζ a centre and W ∈ 𝒲.
(a) P_{R,ζ}W ∈ 𝒲.
(b) If lim_𝔭 |ξ_n|/R_n² < ∞, then P_{R,ζ}(e(ξβ)W) = e(ξβ)P_{R,ζ}W.
(c) If W satisfies V(R₁) and R = O(R₁), then P_{R,ζ}W satisfies V(R).
(d) If R is bounded and W satisfies V(R), then P_R W = 0.

*Proof.* Let σ_r(y) = r^{−1}|σ(y/r)|. As r → 0, 1_E∗σ_r → ‖σ‖\_{L¹}1_E in L¹ and in L². Hence o_E(r) := sup_{r'≤r} ( ‖1_{ℝ∖E}(1_E∗σ_{r'})‖\_{L¹} + ‖1_{ℝ∖E}(1_E∗σ_{r'})‖ ) → 0 as r → 0.

(a) First let ‖W_n‖\_∞ ≤ A for all n, and let k = k_{C,n} be as in (2.3) with centre ζ. Then |W_n∗k| ≤ A·1_E∗σ_r with r = 1/(CR_n) ≤ 1/C. So W_n∗k is bounded by A‖σ‖\_{L¹}, and replacing W_n∗k by 1_E(W_n∗k) costs at most A·o_E(1/C) in L², for all n. Hence P_{R,ζ}W = lim_{C→∞} (1_E(W_n∗k_{C,n}))\_n ∈ 𝒲. The general case follows by continuity.

(b) Let 𝑀 be multiplication by e(ξβ), a unitary map of ℋ_E that maps 𝒲 onto 𝒲, and let ℋ' = ℋ_E ∩ ℋ_{R,ζ}. By Lemma 3.1(a) for ξ and −ξ, 𝑀ℋ' = ℋ'; hence 𝑀 also maps the orthogonal complement of ℋ' in ℋ_E onto itself. By (a) P_{R,ζ}W ∈ ℋ'. So V := 𝑀(W−P_{R,ζ}W) is in 𝒲 and orthogonal to ℋ'. By (a) again P_{R,ζ}V ∈ ℋ', so ‖P_{R,ζ}V‖² = ⟨P_{R,ζ}V,V⟩ = 0. Therefore P_{R,ζ}𝑀W = P_{R,ζ}𝑀P_{R,ζ}W = 𝑀P_{R,ζ}W.

(c) Let ε > 0 and choose W^b ∈ 𝒲 with ‖W^b_n‖\_∞ ≤ A and ‖W−W^b‖ ≤ ε. Let |ξ₁| ≤ C₁R_n, Z = aξ₁+ξ₂, k = k_{C,n}, r = 1/(CR_n). Then

M_{1_E(W^b_n∗k)}(ξ₁,ξ₂) = ∫\_E ∫ W^b_n(y') k(y−y') e(ξ₁β(y) + Zy) dy' dy.

Replace β(y) by β(y') (both points are in E); by (1.1) the error is at most C·C₁R_n A ∬ 1_E(y')σ_r(y−y')|y−y'|³ dy'dy ≤ C'C₁A R_n r³ ≤ C'C₁A C^{−3}. Then replace ∫\_E dy by ∫\_ℝ dy; the error is at most A·o_E(1/C). What remains is k̂(−Z)M_{W^b_n}(ξ₁,ξ₂), and |k̂| ≤ 1. Let n → 𝔭 and then C → ∞. By (2.3) and (a)

lim_𝔭 sup |M_{(P_{R,ζ}W^b)\_n}| ≤ lim_𝔭 sup |M_{W^b_n}| ≤ |E|^{1/2}ε,

with suprema over |ξ₁| ≤ C₁R_n, ξ₂ ∈ ℝ; the last step uses V(R₁) for W and R = O(R₁). As ‖P_{R,ζ}(W−W^b)‖ ≤ ε, the same limit for P_{R,ζ}W is at most 2|E|^{1/2}ε. Let ε → 0.

(d) By (c) V := P_R W satisfies V(R). With ξ₁ = 0 this says that V̂_n → 0 uniformly, along 𝔭. As V ∈ ℋ_R and R is bounded, ‖V_n‖² ≤ ∫\_{|z|≤C}|V̂_n|² + (a term which is small if C is large), so V = 0. ∎

**Lemma 3.3 (only three or more bad factors).** Let R be a scale, f₁,f₂,f₃ ∈ ℋ, W ∈ 𝒲. Write f_i = f_i' + f_i'' with f_i' = P_R f_i, and W = W' + W'' with W' = P_R W, and expand Λ(f₁,f₂,f₃;W) into 16 terms. Every term that contains exactly one or exactly two of the four factors f₁'', f₂'', f₃'', W'' is 0.

*Proof.* We use (1.6) and (1.7), with ξ₃ = −ξ₁−ξ₂. With arbitrarily small errors we may assume that the Fourier transform of f'\_{i,n} is supported in |ζ| ≤ CR_n with C large and fixed, and that of f''\_{i,n} in |ζ| ≥ T_nR_n with lim_𝔭 T_n = ∞. (For the latter: by (2.1), for each integer T the set of n with ‖1_{|ζ|≤TR_n}f̂''\_{i,n}‖ ≤ 1/T is in 𝔭; let T_n be the largest T ≤ n such that n is in this set, and T_n = 1 if there is none.)

(i) *Exactly one of f₁'',f₂'',f₃'' occurs (with W' or W'').* Two of the numbers ξ₁,ξ₂,ξ₃ are bounded by CR_n, so the third one is bounded by 2CR_n < T_nR_n for most n. The term is 0.

(ii) *f₁',f₂',f₃',W''.* On the domain of integration |aξ₁+ξ₂| ≤ C'R_n. By (1.7) the term is at most the supremum over |ξ₁| ≤ CR_n of ‖1_{|z|≤C'R_n}[e(ξ₁β)W''\_n]^(z)‖. Choose ξ_{1,n} which attains the supremum up to 1/n. Since |ξ_{1,n}| ≤ CR_n ≤ CR_n², Lemma 3.2(b) gives P_R(e(ξ₁β)W'') = e(ξ₁β)P_R W'' = 0, so the limit is 0 by (2.1).

(iii) *Exactly two of f₁'',f₂'',f₃'', and W'.* If f₁',f₂'',f₃'' occur, then |ξ₁| ≤ CR_n and |aξ₁+ξ₂| ≥ T_nR_n/2 for most n. By (1.7) the term is at most sup_{|ξ₁|≤CR_n} ‖1_{|z|≥T_nR_n/2}[e(ξ₁β)W'\_n]^(z)‖, which tends to 0 by Lemma 3.1(a), applied to a sequence of almost optimal ξ_{1,n}. If f₁'',f₂'',f₃' occur, then |ξ₁+ξ₂| ≤ CR_n and |ξ₁| ≥ T_nR_n, so |aξ₁+ξ₂| = |(a−1)ξ₁+(ξ₁+ξ₂)| ≥ |a−1||ξ₁|/2 for most n. If f₁'',f₂',f₃'' occur, then |ξ₂| ≤ CR_n and |ξ₁| ≥ T_nR_n, so |aξ₁+ξ₂| ≥ |a||ξ₁|/2 for most n. Since a ≠ 0,1, in both cases the term is at most sup_{|ξ₁|≥T_nR_n} ‖1_{|z|≥c|ξ₁|}[e(ξ₁β)W'\_n]^(z)‖ with c = min(|a|,|a−1|)/2 > 0. This tends to 0 by Lemma 3.1(b), applied to a sequence of almost optimal ξ_{1,n}. ∎

## 4. The main theorem, and how Theorem 2 follows from it

**Theorem 4.1.** Let R be an infinite scale, f₁,f₂,f₃ ∈ ℋ_R, and let W ∈ 𝒲 satisfy V(R). Then Λ(f₁,f₂,f₃;W) = 0.

**Proof of Theorem 2 from Theorem 4.1.** Let w ∈ L²(E) and suppose that one of the two suprema does not tend to 0. Then there are c > 0, N_n → ∞ and unit vectors f_{1,n},f_{2,n},f_{3,n} with |Λ(f_{1,n},f_{2,n},f_{3,n};w)| ≥ c for all n, such that f̂_{i,n} = 0 on (−N_n,N_n) for i = 1 (and all n) or for i = 2 (and all n).

*Step 1.* Use Lemma 3.3 with the bounded scale R = 1. As w is a fixed function, w ∈ ℋ_1, so w'' = 0. By (2.1) f_i ⊥ ℋ_1 for i = 1 or for i = 2, so f_i = f_i''. In the expansion of Λ(f₁,f₂,f₃;w) every non-zero term contains f_i'' and not w''; by Lemma 3.3 only Λ(f₁'',f₂'',f₃'';w) can be different from 0. So |Λ(f₁'',f₂'',f₃'';w)| ≥ c. We drop the primes. By (2.1), changing f₁ by a sequence that tends to 0 along 𝔭, we may assume that f̂_{1,n} is supported in |ζ| ≥ T_n, lim_𝔭 T_n = ∞.

*Step 2 (soft decoupling).* By (2.4) with s = |ξ₁|^{−1/2} and by (3.1)

(4.1)  ε(T) := sup_{|ξ₁|≥T} ‖1_{|z|>|ξ₁|^{1/2}} [e(ξ₁β)w]^(z)‖ ≤ sup_{|t|≤T^{−1/2}} ‖w(·+t)−w‖ + CT^{−1/2}‖w‖ → 0 as T → ∞.

For integers k ≥ 1 let J_k = [k²,(k+1)²) and J_{−k} = −J_k. These intervals are disjoint and cover {|ζ| ≥ 1}. Put ξ_{±k} = ±k². For ξ₁ ∈ J_k we have |ξ₁−ξ_k| ≤ 3|k| and |ξ₁|^{1/2} ≤ 2|k|. Let J_k' and J_k'' be the intervals with centres −aξ_k and (a−1)ξ_k and length A|k|, where A depends only on a and is so large that

ξ₁ ∈ J_k and |aξ₁+ξ₂| ≤ |ξ₁|^{1/2} imply ξ₂ ∈ J_k' and ξ₃ = −ξ₁−ξ₂ ∈ J_k''

(note that ξ₃ = (a−1)ξ₁ − (aξ₁+ξ₂)). Since a ≠ 0,1 and |ξ_k−ξ_l| = |k−l||k+l| for k, l of the same sign, the intervals J_k' have bounded overlap, and so have the J_k''. For an interval J let F_J be the function with Fourier transform 1_J F̂. By (1.6) the difference

Λ(f₁,f₂,f₃;w) − Σ_k Λ(f_{1,J_k}, f_{2,J_k'}, f_{3,J_k''}; w)

is an integral (1.6) restricted to a set on which |ξ₁| ≥ T_n and |aξ₁+ξ₂| > |ξ₁|^{1/2}. By (1.7) it is at most ε(T_n) → 0. So for most n

c/2 ≤ Σ_k |Λ(f_{1,J_k}, f_{2,J_k'}, f_{3,J_k''}; w)|, while Σ_k ‖f_{1,J_k}‖ ‖f_{2,J_k'}‖ ‖f_{3,J_k''}‖ ≤ C.

Hence there is k = k_n with |k_n| ≥ T_n^{1/2}/2 such that the normalised functions g₁,g₂,g₃ of f_{1,J_k}, f_{2,J_k'}, f_{3,J_k''} satisfy |Λ(g₁,g₂,g₃;w)| ≥ c' := c/(2C).

*Step 3.* Write g₁ = e(ξ_k·)h₁, g₂ = e(−aξ_k·)h₂, g₃ = e((a−1)ξ_k·)h₃. The three centres add up to 0, so by (1.8) Λ(g₁,g₂,g₃;w) = Λ(h₁,h₂,h₃;W_n) with W_n = w e(ξ_kα−aξ_ky) = w e(ξ_kβ). The Fourier transforms of h₁,h₂,h₃ are supported in |ζ| ≤ A'|k_n|. So for the infinite scale R_n = |k_n| we have h_i ∈ ℋ_R, and (W_n) ∈ 𝒲. It satisfies V(R): M_{W_n}(ξ₁,ξ₂) = M_w(ξ₁+ξ_k, ξ₂−aξ_k), here |ξ₁+ξ_k| ≥ k_n²/2 if |ξ₁| ≤ C|k_n| and |k_n| ≥ 2C, and M_w(η₁,η₂) → 0 as |η₁| → ∞, uniformly in η₂, by (RM) and the remark after Lemma 1.1. By Theorem 4.1 lim_𝔭 Λ(h₁,h₂,h₃;W_n) = 0, a contradiction. ∎

**(D) and (K).** (D) is contained in the first conclusion of Theorem 2. For (K) let ε > 0 and choose N such that both suprema are ≤ ε. For ‖f‖,‖g‖ ≤ 1 write f = f₋+f₊, g = g₋+g₊, where the Fourier transforms of f₋,g₋ are the restrictions of f̂,ĝ to (−N,N). Then T_w(f,g) = T_w(f₋,g₋) + T_w(f₊,g) + T_w(f₋,g₊), and the last two terms have norm ≤ ε. The functions T_w(f₋,g₋) have norm ≤ ‖w‖ and Fourier transform supported in [−2N,2N]; they form a bounded set in the Sobolev space H¹(ℝ), so their restrictions to [0,1] form a relatively compact set in L²[0,1]. Hence the set in (K) is totally bounded. ∎

It remains to prove Theorem 4.1.

## 5. Functions without concentration at scale R^{1/2} contribute nothing

**Theorem 5.1.** Let R be an infinite scale and R'\_n = R_n^{1/2}. Let f₁,f₂,f₃ ∈ ℋ_R and W ∈ 𝒲. Suppose that for some i ∈ {1,2,3} the function f_i is orthogonal to ℋ_{R',ξ} for every centre ξ. Then Λ(f₁,f₂,f₃;W) = 0.

(There is no assumption on M_W here; the proof uses (RM).) We fix i, write {i,j,k} = {1,2,3}, and assume that |Λ(f₁,f₂,f₃;W)| > 0. By (1.4) and the definition of 𝒲 we may assume |W_n| ≤ 1. In this section constants C may depend on the sequences, but not on n, and statements on the index n are meant for most n.

**5.1. Localisation.** *We may assume that f₁,f₂,f₃ are supported in a fixed compact interval.* Let B₀ ≥ 1 be a bound for |θ_m(y)|, y ∈ E, m = 1,2,3. Take χ₀ ∈ C_c^∞(−1,1) with Σ_{l∈ℤ} χ₀(x−l) = 1, and χ₁ ∈ C_c^∞(ℝ), 0 ≤ χ₁ ≤ 1, with χ₁ = 1 on [−1−B₀,1+B₀]. As θ₃ = 0, Λ(f₁,f₂,f₃;W) = Σ_l Λ(f₁^l,f₂^l,f₃^l;W) with f_m^l = χ₁(·−l)f_m for m = 1,2 and f₃^l = χ₀(·−l)f₃. We have Σ_l ‖f_m^l‖² ≤ C. For η > 0 the terms with ‖f₁^l‖ ≤ η contribute at most Cη Σ_l ‖f₂^l‖‖f₃^l‖ ≤ C'η. If η is small enough, the at most C/η² other terms contribute at least half of |Λ|, so there is l = l_n with |Λ(f₁^l,f₂^l,f₃^l;W)| ≥ c > 0. Translate all three functions by l_n; this does not change Λ. We get functions with fixed compact support. By 2.2 they are again in ℋ_R, and the i-th one is again orthogonal to all ℋ_{R',ξ}.

**5.2. Tame functions.** We call a sequence φ = (φ_n) of functions on ℝ *tame* if sup_n ‖φ_n‖\_∞ < ∞ and (1_Iφ_n)\_n ∈ ℋ_R for every compact interval I. By (2.5), for bounded sequences the second condition is equivalent to

(5.1)  lim_{κ→0} lim_𝔭 sup_{|t|≤κ/R_n} ‖1_I(φ_n(·+t)−φ_n)‖ = 0 for every compact interval I

(the two conditions differ only by the contribution of the |t|-neighbourhoods of the end points of I).

**Lemma 5.2 (truncation).** Let f ∈ ℋ_R have support in a fixed compact interval, and let ε > 0. There is a tame f^ε with support in a fixed compact interval such that replacing f by f^ε in any one slot changes Λ(·,·,·;W) by at most ε‖g‖‖h‖, for all g,h ∈ ℋ in the other two slots.

*Proof.* Let B ≥ 0 be a smooth function supported in [−1,1] with integral 1, B_r(x) = r^{−1}B(x/r), and f^ε_n = (f_n1_{|f_n|≤A})∗B_{κ/R_n}. It is bounded by A, and tame because ‖B_r(·+t)−B_r‖\_{L¹} ≤ C|t|/r. Moreover f_n−f^ε_n = (f_n−f_n∗B_{κ/R_n}) + (f_n1_{|f_n|>A})∗B_{κ/R_n}. The first term is small in L² if κ is small, by (2.5), and we use (1.4). The second one has L¹-norm ≤ ‖f_n‖²/A, and we use (1.5) with A large. ∎

**Lemma 5.3 (dual functions).** For the slot j let D_j = D_j[f_i,f_k] be the function

D_j(q) = ∫ W(y) f_i(q+θ_i(y)−θ_j(y)) f_k(q+θ_k(y)−θ_j(y)) dy, so that Λ(f₁,f₂,f₃;W) = ∫ f_j D_j dq.

If f_i ∈ ℋ_R is supported in a fixed compact interval (**but is only in L²**) and f_k is tame, then D_j is tame and supported in a fixed compact interval.

*Proof.* By (1.2) |D_j(q)| ≤ ‖f_k‖\_∞ ∫\_E |f_i(q+θ_i(y)−θ_j(y))| dy ≤ C‖f_i‖\_{L¹} ≤ C'. The support property is clear. The difference D_j(q+t)−D_j(q) is the sum of two expressions of the same form with (f_i,f_k) replaced by (f_i(·+t)−f_i, f_k(·+t)) and by (f_i, f_k(·+t)−f_k). By duality and (1.4) their L²-norms are at most C‖f_i(·+t)−f_i‖‖1_If_k(·+t)‖ and C‖f_i‖‖1_I(f_k(·+t)−f_k)‖ with a fixed compact interval I. So (5.1) for D_j follows from (2.5) for f_i and (5.1) for f_k. ∎

**5.3. A local box norm.** For a function φ put Δ_sφ(x) = φ(x+s)·conj φ(x), and for δ > 0

𝔅_δ(φ) = (1/δ) ∫\_{−δ}^{δ} ‖(Δ_sφ)^‖\_{L⁴}⁴ ds.

**Lemma 5.4.** Let {i',j',k'} = {1,2,3}, let ψ, φ, χ be tame, ψ and φ with support in a fixed compact interval; put ψ in slot i', φ in slot j', χ in slot k'. If |Λ| > 0 for this triple, then lim_𝔭 𝔅_{δ_n}(φ_n) > 0 with δ_n = |a_{j'}−a_{k'}|/R'\_n.

*Proof.* We drop the primes at i,j,k and write a_{jk} = a_j−a_k, b_{jk} = b_j−b_k, d = d_n = 1/R'\_n. Divide ℝ into intervals I of length d. If I meets E choose y_I ∈ E∩I and put β_I = β(y_I). By (1.1) |β(y)−β_I| ≤ Cd³ on E∩I, and R_nd_n³ = R_n^{−1/2} → 0. With q = x+θ_k(y)

Λ = ∫ χ(q) ∫ W(y) ψ(q+(θ_i−θ_k)(y)) φ(q+(θ_j−θ_k)(y)) dy dq.

For y ∈ E∩I replace θ_i−θ_k by a_{ik}y+b_{ik}β_I and θ_j−θ_k by a_{jk}y+b_{jk}β_I. By (5.1) the error tends to 0, because for each y the arguments change by a shift of size O(d_n³) = o(1/R_n), and all functions are bounded and the domain of integration is bounded. So with Φ_I(q) = ∫\_I W(y) ψ(q+a_{ik}y+b_{ik}β_I) φ(q+a_{jk}y+b_{jk}β_I) dy

|Λ|² ≤ C ( Σ_I ∫ |Φ_I(q)| dq )² + o(1) ≤ (C/d) Σ_I ∫ |Φ_I(q)|² dq + o(1),

since at most C/d intervals I meet E. Expand the square and write the two y-variables as y+s and y, |s| ≤ d. By Plancherel (a_{ik}−a_{jk} = a_{ij}, b_{ik}−b_{jk} = b_{ij})

Σ_I ∫ |Φ_I|² dq = ∫\_{−d}^{d} ∫ (Δ_{a_{ik}s}ψ)^(ξ) (Δ_{a_{jk}s}φ)^(−ξ) K_s(ξ) dξ ds,

K_s(ξ) = Σ_I ∫\_{I∩(I−s)} W(y+s)·conj W(y)·e(ξ(a_{ij}y+b_{ij}β_I)) dy.

K_s(ξ) is the Fourier transform at −ξ of ν_s, the sum over I of the images of the measures W(y+s)·conj W(y)·1_{I∩(I−s)}(y)dy on E∩I under the maps y ↦ a_{ij}y+b_{ij}β_I. These maps have slope a_{ij} ≠ 0. If a point v is the image of y ∈ E∩I and also of y₁ ∈ E∩I₁, then (θ_i−θ_j)(y)−(θ_i−θ_j)(y₁) = O(d³); if y,y₁ are in the same interval of the finite covering used in the proof of (1.2), this implies |y−y₁| ≤ Cd³ < d, so I₁ = I or I₁ is a neighbour of I. Hence ν_s has a density bounded by C, and its total mass is ≤ |E|; so ‖K_s‖ ≤ C by Plancherel. Also ‖F̂‖\_{L⁴}⁴ ≤ ‖F‖\_{L¹}²‖F‖² ≤ C for F = Δ_{a_{ik}s}ψ. By Hölder's inequality (twice)

|Λ|² ≤ (C/d) ∫\_{−d}^{d} ‖(Δ_{a_{jk}s}φ)^‖\_{L⁴} ds + o(1) ≤ C' ( (1/d) ∫\_{−d}^{d} ‖(Δ_{a_{jk}s}φ)^‖\_{L⁴}⁴ ds )^{1/4} + o(1),

and the substitution s → s/a_{jk} gives the claim. ∎

**5.4. From the local box norm to the U³-norm on ℤ.** For a finitely supported function F on an abelian group A put

𝒮_A(F) = Σ_{x,h₁,h₂,h₃∈A} Π_{ω∈{0,1}³} 𝒞^{|ω|}F(x+ω·h) ≥ 0,  𝒞 = complex conjugation;

for finite A, ‖F‖\_{U³(A)} = (|A|^{−4}𝒮_A(F))^{1/8} is the Gowers norm. Let m mod K denote the representative in {0,…,K−1}.

**Lemma 5.5.** Let φ be tame with support in a fixed compact interval, |φ_n| ≤ 1, δ_n = c₀/R'\_n with a constant c₀ > 0, and lim_𝔭 𝔅_{δ_n}(φ_n) > 0. Then there are constants κ ∈ (0,1] and c₁ > 0 such that for most n the following holds with ρ = κ/R_n, K = ⌈40δ_n/ρ⌉ and φ̃(m) = ρ^{−1}∫\_{mρ}^{(m+1)ρ} φ_n (m ∈ ℤ). There are a function r: ℤ → {|z| = 1} and an interval S of {0,…,K−1} with at most K/8 elements such that the function

Ψ(m) = φ̃(m) · conj r(⌊m/K⌋) · 1_S(m mod K) (m ∈ ℤ) satisfies 𝒮_ℤ(Ψ) ≥ c₁ρ^{−4}.

*Proof.* We omit n. *(a) Discretisation.* By Plancherel ‖F̂‖\_{L⁴}⁴ = ∫ |∫ F(x)·conj F(x+u) dx|² du, hence

(5.2)  𝔅_δ(φ) = (1/δ) ∫\_{|s|≤δ} ∭ Π_ω 𝒞^{|ω|}φ(x+ω·(s,u,v)) dx du dv ds

(first with 𝒞^{|ω|+1}, but the left side is real). Let φ_ρ(x) = φ̃(⌊x/ρ⌋). As ‖φ−φ_ρ‖ ≤ 2 sup_{|t|≤ρ}‖φ(·+t)−φ‖, this is as small as we like if κ is small, by (2.5). Replacing in (5.2) the 8 factors φ one after the other by φ_ρ changes the right side by at most C‖φ−φ_ρ‖\_{L¹}. So we can fix κ such that 𝔅_δ(φ_ρ) ≥ c > 0 for most n. In (5.2) for φ_ρ write x = ρ(m₀+t₀), s = ρ(m+t₁), u = ρ(h₂+t₂), v = ρ(h₃+t₃) with integers m₀,m,h₂,h₃ and t = (t₀,…,t₃) ∈ [0,1)⁴. Then ⌊(x+ω·(s,u,v))/ρ⌋ = m₀+ω·(m,h₂,h₃)+e_ω with e_ω = ⌊t₀+ω·(t₁,t₂,t₃)⌋ ∈ {0,1,2,3}, e_{000} = 0. The integral is ρ⁴ times the integral over t of a sum over integers. So there is t with

|Σ_{m∈ℳ} Σ_{m₀,h₂,h₃} Π_ω φ_ω(m₀+ω·(m,h₂,h₃))| ≥ cδρ^{−4},  φ_ω(m) := 𝒞^{|ω|}φ̃(m+e_ω),  ℳ := {m ∈ ℤ : |m+t₁| ≤ δ/ρ}.

Note that φ_{000} = φ̃. As δ/ρ = c₀R_n^{1/2}/κ → ∞, K is large, and ℳ is an interval contained in [−K/30,K/30].

*(b) Blocks.* Write m₀ = jK+i with 0 ≤ i < K, and i' = i+m. There are at most 2K possible values of i'. So there is a fixed i' such that the part of the sum with i+m = i' has modulus ≥ cδρ^{−4}/(2K) ≥ c'ρ^{−3}. Let S = {0 ≤ i < K : i'−i ∈ ℳ}; this is an interval with at most K/8 elements. Write h₂ = p₁K+p₂, h₃ = q₁K+q₂ with 0 ≤ p₂,q₂ < K. The arguments of the 8 functions are

- 000: jK+i; 100: jK+i'; 010: (j+p₁)K+i+p₂; 110: (j+p₁)K+i'+p₂;
- 001: (j+q₁)K+i+q₂; 101: (j+q₁)K+i'+q₂; 011: (j+p₁+q₁)K+i+p₂+q₂; 111: (j+p₁+q₁)K+i'+p₂+q₂.

Now i' is a constant. Substitute, with V_l = (y_l,z_l) ∈ ℤ² for l = 1,2,3,

(j,i) = V₁+V₂+V₃, p₁ = −y₁−y₂, q₁ = −y₂−y₃, p₂ = −z₂+z₃, q₂ = −z₁−z₃.

The integer matrices of (y_l) ↦ (j,p₁,q₁) and (z_l) ↦ (i,p₂,q₂) have determinants 1 and −1, so this is a bijection of ℤ⁶. We get j+p₁ = y₃, j+q₁ = y₁, j+p₁+q₁ = −y₂, i+p₂ = z₁+2z₃, i+q₂ = z₂, i+p₂+q₂ = z₃, p₂+q₂ = −z₁−z₂. Hence the sum equals Σ_{V₁,V₂,V₃∈ℤ²} F₁(V₁+V₂+V₃) G₁(V₂,V₃) G₂(V₁,V₃) G₃(V₁,V₂) with

- F₁(j,i) = φ̃(jK+i) 1_S(i) φ_{100}(jK+i'),
- G₁(V₂,V₃) = φ_{011}(−y₂K+z₃) φ_{110}(y₃K+i'−z₂+z₃) 1[0 ≤ −z₂+z₃ < K],
- G₂(V₁,V₃) = φ_{010}(y₃K+z₁+2z₃) φ_{101}(y₁K+i'−z₁−z₃) 1[0 ≤ −z₁−z₃ < K],
- G₃(V₁,V₂) = φ_{001}(y₁K+z₂) φ_{111}(−y₂K+i'−z₁−z₂).

All these functions are bounded by 1. If the summand is not 0, then 0 ≤ i,p₂,q₂ < K gives |z_l| ≤ 5K, and since φ̃ is supported in [−C/ρ,C/ρ] we get |y_l| ≤ Q with Q = C'/(ρK) (which tends to ∞, since ρK = 40δ+O(ρ) → 0). So we may multiply G₁,G₂,G₃ by the indicator functions of |y_l| ≤ Q, |z_l| ≤ 5K and consider all V_l as elements of the finite group 𝒵 = (ℤ/M₁)×(ℤ/M₂) with M₁ = 100⌈Q⌉, M₂ = 200K: there is no wrap-around. As |𝒵| ≤ C/ρ,

|𝔼_{V₁,V₂,V₃∈𝒵} F₁(V₁+V₂+V₃) G₁(V₂,V₃) G₂(V₁,V₃) G₃(V₁,V₂)| ≥ c'ρ^{−3}|𝒵|^{−3} ≥ c'' > 0.

Three applications of the Cauchy–Schwarz inequality (Gowers) show that the left side is at most ‖F₁‖\_{U³(𝒵)}: first in (V₂,V₃), which removes G₁ and doubles V₁; then in (V₁,V₁',V₃), which removes G₂ and doubles V₂; then in (V₁,V₁',V₂,V₂'), which removes G₃ and doubles V₃.

*(c) A unimodular factor.* The function r₀(j) = conj φ_{100}(jK+i') is bounded by 1, so r₀ = (r₊+r₋)/2 with unimodular r_±. By the triangle inequality for the U³-norm one of the functions φ̃(jK+i)·conj r_±(j)·1_S(i) has U³(𝒵)-norm ≥ c''. Call this r_± simply r.

*(d) Back to ℤ.* Let F₂(j,i) = φ̃(jK+i)·conj r(j)·1_S(i) for j ∈ ℤ, 0 ≤ i < K, and F₂ = 0 elsewhere on ℤ². Then Ψ(jK+i) = F₂(j,i) for 0 ≤ i < K. There is no wrap-around in 𝒵, so 𝒮_{ℤ²}(F₂) = 𝒮_𝒵(F₂) ≥ cρ^{−4}. The map (j,i) ↦ jK+i is a bijection from ℤ×S onto {m : m mod K ∈ S}, and four points of ℤ×S satisfy z₁−z₂ = z₃−z₄ if and only if their images do: if (j₁−j₂−j₃+j₄)K+(i₁−i₂−i₃+i₄) = 0 with i_l ∈ S, then |i₁−i₂−i₃+i₄| ≤ K/4 < K, so both terms vanish. The families (x+ω·h)\_ω are characterised by such relations. Hence 𝒮_ℤ(Ψ) = 𝒮_{ℤ²}(F₂) ≥ c₁ρ^{−4}. ∎

**5.5. The inverse theorem, and pure functions.** For N ≥ 1 and Ψ: [N] = {1,…,N} → ℂ (extended by 0) one puts ‖Ψ‖\_{U³[N]} = ‖Ψ‖\_{U³(ℤ/Ñ)} / ‖1_{[N]}‖\_{U³(ℤ/Ñ)} for any Ñ ≥ 8N (this does not depend on Ñ).

**Theorem 5.6 (inverse theorem for the U³[N]-norm, "GI(2)").** *Let 0 < η ≤ 1. There are a finite collection ℳ_η of nilmanifolds 𝐆/Γ (𝐆 a connected, simply connected nilpotent Lie group of step at most 2, Γ a discrete cocompact subgroup), each with a smooth Riemannian metric, and constants C(η), c(η) > 0 such that: whenever N ≥ 1 and Ψ: [N] → ℂ is bounded in magnitude by 1 with ‖Ψ‖\_{U³[N]} ≥ η, there are 𝐆/Γ ∈ ℳ_η, ν ∈ 𝐆, x₀ ∈ 𝐆/Γ and Φ: 𝐆/Γ → ℂ, bounded in magnitude by 1 and with Lipschitz constant at most C(η), such that |N^{−1}Σ_{m=1}^N Ψ(m)Φ(ν^m x₀)| ≥ c(η).*

*Source.* This is the case s = 2 of Conjecture 1.2 ("GI(s)") in B. Green, T. Tao, T. Ziegler, *An inverse theorem for the Gowers U^{s+1}[N]-norm*, arXiv:1009.3998v5 (23 April 2026), p. 3; item (iii) on the same page says that GI(2) was established in B. Green, T. Tao, *An inverse theorem for the Gowers U³(G) norm*, arXiv:math/0503014v4 (7 December 2023); there it is Theorem 12.8, formulated for ℤ/Nℤ with N prime. Both papers are published (Ann. of Math. 176 (2012); Proc. Edinburgh Math. Soc. 51 (2008)); I read these statements in the arXiv versions, and I did not check their proofs.

*Definition.* A tame sequence G with |G_n| ≤ 1 is *pure* if there is c₀ > 0 such that for every compact interval I and every ε > 0 there is M with: for most n and all |s| ≤ c₀/R'\_n there is Q(x) = Σ_{l≤M} c_l e(ξ_l x), |c_l| ≤ M, ξ_l ∈ ℝ, with ‖1_I(Δ_sG_n−Q)‖ ≤ ε.

**Lemma 5.7.** Let φ be tame with support in a fixed compact interval, and lim_𝔭 𝔅_{δ_n}(φ_n) > 0 for some δ_n = c₀/R'\_n. Then there is a pure G with lim_𝔭 |∫ φ_nG_n dx| > 0.

*Proof.* We may assume |φ_n| ≤ 1. Take κ, ρ, K, r, S, Ψ from Lemma 5.5. Ψ is supported in an interval of length C'/ρ; translate it to [N], N = ⌈C'/ρ⌉+1. Then ‖Ψ‖\_{U³[N]}⁸ ≥ (8N)^{−4}𝒮_ℤ(Ψ) ≥ c, and Theorem 5.6 gives 𝐆/Γ from a finite list, ν, x₀ and Φ (depending on n) with |Σ_{m∈ℤ} Ψ(m)Φ(ν^m x₀)| ≥ c/ρ (the translation is absorbed by x₀).

*(a) Vertical characters.* Let 𝐆₂ = [𝐆,𝐆], a central subgroup isomorphic to some ℝ^d. Γ₂ = Γ∩𝐆₂ is discrete and contains [Γ,Γ]. As 𝐆/Γ is compact, the image of Γ spans the vector space 𝐆/𝐆₂; the commutator induces a bilinear map 𝐆/𝐆₂ × 𝐆/𝐆₂ → 𝐆₂ whose image spans 𝐆₂. Hence [Γ,Γ] spans 𝐆₂, and 𝕋 = 𝐆₂/Γ₂ is a compact torus. It acts on 𝐆/Γ. The orbit 𝐆₂Γ/Γ is compact, so 𝐆₂Γ is closed, and Y = 𝐆/(𝐆₂Γ) is a compact connected abelian Lie group, i.e. a torus. For a character χ of 𝕋 let Φ_χ(x) = ∫\_𝕋 Φ(zx)·conj χ(z) dz; then Φ_χ(zx) = χ(z)Φ_χ(x) and |Φ_χ| ≤ 1. By Fejér's theorem Φ is a uniform limit of finite linear combinations, with coefficients ≤ 1, of the Φ_χ. The set of admissible Φ (bounded by 1, Lipschitz constant ≤ C(η)) is compact in C(𝐆/Γ), so this approximation is uniform on it. So there is a finite set of characters, independent of n, such that |Σ_m Ψ(m)Φ_χ(ν^m x₀)| ≥ c'/ρ for one of them. The functions Φ_χ which occur here again belong to a fixed compact subset of C(𝐆/Γ). We write Φ for this Φ_χ.

*(b) Derivatives of Φ(ν^m x₀).* There is a compact set 𝐊 ⊂ 𝐆, independent of x₀, with 𝐊x₀ = 𝐆/Γ. For h ∈ ℤ choose u_h ∈ 𝐊 with ν^h x₀ = u_h x₀. Commutators are central, so ν^m u_h = [ν^m,u_h] u_h ν^m = [ν,u_h]^m u_h ν^m, where [x,y] = xyx^{−1}y^{−1}. Hence

(5.3)  Φ(ν^{m+h}x₀)·conj Φ(ν^m x₀) = χ([ν,u_h])^m Φ_h(ν^m x₀),  Φ_h(x) := Φ(u_h x)·conj Φ(x).

Φ_h is invariant under 𝐆₂, so it is a continuous function on the torus Y. All functions Φ_h (h ∈ ℤ, all n) belong to a compact subset of C(Y), the image of a compact set under the continuous map (Φ,u) ↦ Φ(u·)·conj Φ. So for every ε they are, uniformly, within ε of trigonometric polynomials on Y with a bounded number of terms and bounded coefficients. A character of Y, evaluated at ν^m x₀, is a constant times e(mξ) for some ξ. Therefore: for every ε > 0 there is M₁ such that for all n and h the function (5.3) of m ∈ ℤ is within ε, uniformly in m, of a sum of at most M₁ terms c·e(ζm) with |c| ≤ M₁, 0 ≤ ζ < 1.

*(c) The function G.* Let G(x) = conj r(⌊m/K⌋)·1_S(m mod K)·Φ(ν^m x₀) with m = ⌊x/ρ⌋. Then |G| ≤ 1 and ∫ φG dx = ρ Σ_m Ψ(m)Φ(ν^m x₀) has modulus ≥ c'. As G is constant on the intervals [mρ,(m+1)ρ) and ρ = κ/R_n with a constant κ, we have ‖1_I(G(·+t)−G)‖² ≤ C_I|t|/ρ for |t| ≤ ρ, and G is tame by (5.1).

*(d) G is pure.* Let |s| ≤ δ_n, s = ρ(h+t₁), h ∈ ℤ, 0 ≤ t₁ < 1; so |h|+1 ≤ K/20. For x = ρ(m+t), 0 ≤ t < 1, we have ⌊(x+s)/ρ⌋ = m+h', where h' = h if t < 1−t₁ and h' = h+1 otherwise. So Δ_sG(x) = G(x+s)·conj G(x) is, on each of these two sets of x, equal to

conj r(⌊(m+h')/K⌋) · r(⌊m/K⌋) · 1_S((m+h') mod K) · 1_S(m mod K) · Φ(ν^{m+h'}x₀) · conj Φ(ν^m x₀).

If this is not 0, write m = jK+i, m+h' = j'K+i' with i,i' ∈ S; then |(j'−j)K| = |h'+i−i'| < K. So j = j', **the factors r cancel**, and i+h' = i' ∈ S. Hence

(5.4)  Δ_sG(x) = Σ_{h'∈{h,h+1}} 1_{A_{h'}}({x/ρ}) · 1_{S_{h'}}(m mod K) · Φ(ν^{m+h'}x₀) · conj Φ(ν^m x₀), m = ⌊x/ρ⌋,

with the disjoint intervals A_h = [0,1−t₁), A_{h+1} = [1−t₁,1) and with intervals S_{h'} of {0,…,K−1}. Let I and ε be given; C_I denotes constants depending on I. By (b) we may replace the last two factors by a sum of at most M₁ terms c·e(ζm), with an error ≤ ε in the supremum norm. The indicator function of an interval of ℤ/Kℤ has Fourier coefficients of modulus at most 1/(2|l|) at e(lm/K), 0 < |l| ≤ K/2; so in the normalised ℓ²-norm on a period it is within M₂^{−1/2} of a sum of at most 2M₂+1 terms c·e(lm/K), |c| ≤ 1. Thus we have to approximate a bounded number of functions c·e(ζm)·1_{A_{h'}}({x/ρ}), where again we may take 0 ≤ ζ < 1, because m is an integer. With t = {x/ρ} we have e(ζm) = e(ζx/ρ)e(−ζt), and the 1-periodic function equal to e(−ζt)1_{A_{h'}}(t) on [0,1) has variation ≤ C; so it is within CM₃^{−1/2} in L²(0,1) of a trigonometric polynomial with 2M₃+1 terms and coefficients ≤ 1. Since ρK → 0, the L²(I)-norm of a function of x with period ρ, or of a function of m = ⌊x/ρ⌋ with period K, is at most C_I times its normalised L²-norm on a period. We choose M₁, then M₂, then M₃, and obtain a sum of a bounded number of terms c·e(ξx) with bounded c, which approximates Δ_sG in L²(I) with an error ≤ C_Iε, uniformly in |s| ≤ δ_n and n. ∎

**5.6. Replacing f_j and f_k by pure functions.** We return to the situation after 5.1: f_i ∈ ℋ_R is orthogonal to all ℋ_{R',ξ}, all supports are in a fixed compact interval, and |Λ(f₁,f₂,f₃;W)| > 0. We write Λ(f_i,g_j,g_k) for the form with weight W; the index indicates the slot. We never change f_i in the final formula; it need not be bounded. Tame and pure functions need not have compact support; but f_i has, so only their values on a fixed compact interval I matter, and we may think of 1_Ig_j, 1_Ig_k ∈ ℋ.

By Lemma 5.2 we may assume that f_j and f_k are tame. Let D_j = D_j[f_i,f_k]; it is tame with compact support (Lemma 5.3). Since ∫ f_jD_j has a non-zero limit, D_j ≠ 0 in ℋ, and Λ(f_i, conj D_j, f_k) = ‖D_j‖² > 0. By Lemma 5.2 there is a tame f_i^ε with compact support and Λ(f_i^ε, conj D_j, f_k) ≠ 0. Lemma 5.4 (with ψ = f_i^ε, φ = conj D_j in slot j, χ = f_k) and Lemma 5.7 give a pure G_j with lim_𝔭 ∫ conj D_j · conj G_j ≠ 0 (the conjugate of a pure sequence is pure). So Λ(f_i,G_j,f_k) = lim_𝔭 ∫ G_jD_j ≠ 0, **with the original f_i**.

Repeat this for the slot k. D_k = D_k[f_i,G_j] is tame with compact support, since G_j is tame, and lim_𝔭 ∫ f_kD_k = Λ(f_i,G_j,f_k) ≠ 0. So Λ(f_i,G_j,conj D_k) = ‖D_k‖² > 0; by Lemma 5.2 Λ(f_i^ε,G_j,conj D_k) ≠ 0 for a tame f_i^ε; by Lemmas 5.4 and 5.7 (with ψ = f_i^ε, φ = conj D_k in slot k, χ = G_j) there is a pure G_k with

(5.5)  |Λ(f_i,G_j,G_k;W)| > 0.

**5.7. End of the proof of Theorem 5.1.** Let c₀ be the smaller one of the constants in the definition of "pure" for G_j and G_k, and δ = δ_n = c₀/R'\_n. For y ∈ E let L_y(x) = f_i(x+θ_i(y)) G_j(x+θ_j(y)) G_k(x+θ_k(y)); it is supported in a fixed compact interval. Translation in x and Cauchy–Schwarz give (|W| ≤ 1)

|Λ(f_i,G_j,G_k;W)|² = |∫\_E W(y) ∫ (1/δ)∫\_0^δ L_y(x+s) ds dx dy|² ≤ C ∫\_E ∫ |(1/δ)∫\_0^δ L_y(x+s) ds|² dx dy ≤ (C/δ) ∫\_{−δ}^{δ} |Λ(Δ_uf_i, Δ_uG_j, Δ_uG_k; 1_E)| du,

because ∫ L_y(x+s)·conj L_y(x+s') dx depends only on u = s−s' and equals ∫ Δ_uf_i(x+θ_i) Δ_uG_j(x+θ_j) Δ_uG_k(x+θ_k) dx. *The weight W has disappeared.* Note that ‖Δ_uf_i‖\_{L¹} ≤ ‖f_i‖² ≤ C. By (1.2), for F ∈ L¹ with support in a fixed interval,

(5.6)  |Λ(F,A,B;1_E)| ≤ ∫ |F(z)| ∫\_E |A(z+θ_j−θ_i)||B(z+θ_k−θ_i)| dy dz ≤ C‖F‖\_{L¹}‖1_IA‖\_{L¹}‖1_IB‖\_∞

with a fixed compact interval I, and the same with A,B interchanged. In particular the last integrand above is bounded by C. So there are c₁ > 0 and measurable sets 𝒰_n ⊂ [−δ,δ] with |𝒰_n| ≥ c₁δ and |Λ(Δ_uf_i,Δ_uG_j,Δ_uG_k;1_E)| ≥ 2c₁ for u ∈ 𝒰_n (most n). Let ε > 0. For |u| ≤ δ let Q_j, Q_k be trigonometric polynomials for Δ_uG_j, Δ_uG_k as in the definition of "pure"; first Q_j with error ε and at most M terms with coefficients ≤ M, then Q_k with error ε/M². By (5.6), replacing Δ_uG_j by Q_j and then Δ_uG_k by Q_k changes Λ(Δ_uf_i,Δ_uG_j,Δ_uG_k;1_E) by at most Cε. We fix ε so small that |Λ(Δ_uf_i,Q_j,Q_k;1_E)| ≥ c₁ for u ∈ 𝒰_n. Since the number of terms of Q_j,Q_k and their coefficients are bounded, for every u ∈ 𝒰_n there are real numbers η_j,η_k with |Λ(Δ_uf_i,e(η_j·),e(η_k·);1_E)| ≥ c₂ > 0. Put η_i = −η_j−η_k. With z = x+θ_i(y) we get the exact formula

(5.7)  Λ(F,e(η_j·),e(η_k·);1_E) = ∫ F(z)e(−η_iz) dz · ∫\_E e(η₁θ₁+η₂θ₂+η₃θ₃) dy = F̂(η_i) ∫\_E e(η₁α(y)+η₂y) dy.

**Here (RM) is used:** the last integral is ≤ C and tends to 0 as |η₁|+|η₂| → ∞. So for u ∈ 𝒰_n there is η = η(u) (= η_i) with

|(Δ_uf_i)^(η)| ≥ c₃ > 0 and |η| ≤ C₃, with constants c₃, C₃ which do not depend on n.

The function (Δ_uf_i)^ has a bounded derivative, since the supports and the L¹-norms of the Δ_uf_i are bounded. So, with c₃/2 in place of c₃, we may take η from a fixed finite set, and by the pigeonhole principle there is η_n, |η_n| ≤ C₃, which works for all u in a subset of 𝒰_n of measure ≥ c₄δ. Put f = f_{i,n} and m(ξ) = f̂(ξ)·conj f̂(ξ−η_n); then ‖m‖\_{L¹} ≤ ‖f‖² ≤ C, and (Δ_uf)^(η_n) = ∫ f(z+u)·conj f(z)·e(−η_nz) dz = ∫ m(ξ)e(uξ) dξ. With the Gaussian v(t) = exp(π−πt²) ≥ 1_{[−1,1]}(t), v̂(ζ) = e^π exp(−πζ²),

c₅ ≤ (1/δ) ∫ v(u/δ) |∫ m(ξ)e(uξ) dξ|² du = ∬ m(ξ)·conj m(ξ')·v̂(δ(ξ'−ξ)) dξ dξ' ≤ C sup_{ξ'} ∫ |m(ξ)| v̂(δ(ξ−ξ')) dξ.

So there are ξ'\_n and a constant C₄ with ∫\_{|ξ−ξ'\_n|≤C₄/δ} |m| ≥ c₆ > 0, and by Cauchy–Schwarz ‖1_{|ξ−ξ'\_n|≤C₄/δ_n} f̂_{i,n}‖ ≥ c₇ > 0 for most n. As 1/δ_n = R'\_n/c₀, (2.1) shows that f_i is not orthogonal to ℋ_{R',ξ'}. This contradiction proves Theorem 5.1. ∎

## 6. A convolution inequality and its near-equality case

**Lemma 6.1.** Let a ∈ ℝ∖{0,1}. There is a function γ(η) ≥ 0 with γ(η) → 0 as η → 0 such that the following holds. Let 𝔾 be a real vector space, and let A,B,C,D be non-negative functions on 𝔾 with ℓ²(𝔾)-norms at most 1. Then S := Σ_{i,j∈𝔾} A(i)B(j)C(i+j)D(ai+j) ≤ 1. If S ≥ 1−η, then there are i₀,j₀ ∈ 𝔾 such that A(i₀)², B(j₀)², C(i₀+j₀)², D(ai₀+j₀)² are all ≥ 1−γ(η).

*Proof.* The maps (i,j) ↦ (i,ai+j) and (i,j) ↦ (j,i+j) are bijections of 𝔾². So S ≤ 1 follows from Cauchy–Schwarz with the factors A(i)D(ai+j) and B(j)C(i+j). Let S ≥ 1−η with η > 0 small. All four norms are at least 1−η. Dividing the functions by their norms we may assume that the norms are 1 (S does not decrease, and in the conclusion we lose only a factor (1−η)²). The supports are countable; we replace 𝔾 by their ℚ(a)-linear span. So 𝔾 is now a countable torsion-free abelian group on which multiplication by every t ≠ 0 in ℚ(a) is an automorphism, in particular by a, by 1−a and by b := a(1−a). Let 𝔾^ be its dual group, written additively: the compact group of all homomorphisms χ: 𝔾 → {|z| = 1}, with Haar probability measure |·|. For t ≠ 0 in ℚ(a) let (tχ)(i) = χ(ti); this is an automorphism of 𝔾^, so it preserves |·|.

*𝔾^ is connected.* Otherwise 𝔾^ is the union of two disjoint non-empty open and closed sets U,U'. By the Stone–Weierstrass theorem there is P(χ) = Σ_{i∈F} c_iχ(i), F finite, with |P−1_U| < 1/4. P depends only on the restriction of χ to the group 𝔾₀ generated by F. 𝔾₀ is isomorphic to some ℤ^d, because 𝔾 is torsion-free, and every character of 𝔾₀ extends to 𝔾. So P defines a continuous function on the connected torus 𝔾₀^ with values in the union of the two disjoint discs of radius 1/4 around 0 and 1, and with values in both: a contradiction.

*Step 1.* Let X,L be independent random elements of 𝔾 with P(X=i) = A(i)², P(L=l) = D(l)²; let J = L−aX and K = J+X = L+(1−a)X. Then P(J=j,K=k) = p(j,k) := A(i)²D(ai+j)² with i = k−j. Let q(j,k) = B(j)²C(k)², another probability distribution on 𝔾². By assumption Σ(pq)^{1/2} = S ≥ 1−η, hence ‖p−q‖\_{ℓ¹} ≤ ‖p^{1/2}−q^{1/2}‖\_{ℓ²}‖p^{1/2}+q^{1/2}‖\_{ℓ²} ≤ 2(2η)^{1/2} =: e₁. Put φ_X(χ) = 𝔼χ(X), φ_L(χ) = 𝔼χ(L). For χ₁,χ₂ ∈ 𝔾^ we have 𝔼χ₁(J)χ₂(K) = φ_L(χ₁+χ₂)φ_X(−aχ₁+(1−a)χ₂). Under q the expectation of χ₁(j)χ₂(k) is the product of the expectations of χ₁(j) and of χ₂(k). Therefore, using the formula also for (χ₁,0) and (0,χ₂),

(6.1)  |φ_L(χ₁+χ₂)φ_X(−aχ₁+(1−a)χ₂) − φ_L(χ₁)φ_X(−aχ₁)φ_L(χ₂)φ_X((1−a)χ₂)| ≤ 3e₁.

Let u = |φ_X|, v = |φ_L|. These are continuous even functions with values in [0,1], and u(0) = v(0) = 1. Take χ₁ = χ, χ₂ = −χ in (6.1): u(χ) ≤ v(χ)²+3e₁. Take χ₁ = (1−a)χ, χ₂ = aχ; then −aχ₁+(1−a)χ₂ = 0 and χ₁+χ₂ = χ, so v(χ) ≤ u(bχ)²+3e₁. Together, if e₁ ≤ 1,

(6.2)  u(χ) ≤ u(bχ)⁴+18e₁,  v(χ)² ≥ u(χ)−3e₁ (χ ∈ 𝔾^).

*Step 2.* Let 0 < e₁ ≤ 1/1000. The function x−x⁴ is concave on [0,1], and at x = 1/2 and at x = 1−7e₁ it is larger than 18e₁. So g(x) = (x−18e₁)^{1/4} satisfies g(x) > x on [1/2,1−7e₁]; g is increasing, and g(x)−x has a positive minimum on this interval. By (6.2) u(bχ) ≥ g(u(χ)) if u(χ) ≥ 1/2. So the values u(b^mχ), m = 0,1,2,…, increase by at least a fixed amount as long as they are in [1/2,1−7e₁], and once such a value is ≥ 1−7e₁, the next one is ≥ g(1−7e₁) ≥ 1−7e₁. Hence there is m₀ such that u(χ) ≥ 1/2 implies u(b^{m₀}χ) ≥ 1−7e₁. With U_s = {χ : u(χ) ≥ s} this says that b^{m₀}U_{1/2} ⊂ U_{1−7e₁}. Since multiplication by b preserves the Haar measure, |U_{1/2}| ≤ |U_{1−7e₁}| ≤ |U_{1/2}|. So the open set {1/2 < u < 1−7e₁} has measure 0, i.e. it is empty. As 𝔾^ is connected, u is continuous and u(0) = 1, we conclude u ≥ 1−7e₁ on 𝔾^. By (6.2) v² ≥ 1−10e₁ on 𝔾^.

*Step 3.* By Parseval Σ_i A(i)⁴ = ∫u² ≥ 1−14e₁, and Σ_i A(i)⁴ ≤ max_i A(i)². So there is i₀ with A(i₀)² ≥ 1−14e₁; in the same way there is l₀ with D(l₀)² ≥ 1−10e₁. Let j₀ = l₀−ai₀, k₀ = i₀+j₀. Then q(j₀,k₀) ≥ p(j₀,k₀)−e₁ = A(i₀)²D(l₀)²−e₁ ≥ 1−25e₁, and B(j₀)², C(k₀)² ≥ q(j₀,k₀). As e₁ = 2(2η)^{1/2}, the Lemma follows. ∎

## 7. Proof of Theorem 4.1: an extremal argument without loss

Let Λ⋆ be the supremum of |Λ(f₁,f₂,f₃;W)| over all infinite scales R, all f₁,f₂,f₃ ∈ ℋ_R and all W ∈ 𝒲 which satisfy V(R), all of norm ≤ 1. So Λ⋆ ≤ 1, and

(7.1)  |Λ(f₁,f₂,f₃;W)| ≤ Λ⋆‖f₁‖‖f₂‖‖f₃‖‖W‖ for all such f₁,f₂,f₃,W and every infinite R.

Theorem 4.1 says Λ⋆ = 0. **Suppose Λ⋆ > 0.** Let t₁ = Λ⋆/40. Let ε > 0 be small in terms of Λ⋆ only; at least ε ≤ Λ⋆³/1600. Fix an infinite scale R, f₁,f₂,f₃ ∈ ℋ_R and W ∈ 𝒲 with V(R), norms ≤ 1 and |Λ(f₁,f₂,f₃;W)| ≥ Λ⋆−ε. By Lemma 3.3 for R (where f_m'' = 0) W can be replaced by P_RW, which again satisfies V(R) by Lemma 3.2. So we may assume W ∈ ℋ_R.

**Step 1 (gap).** *Let R' = O(R) be a scale, let ξ₁,ξ₂,ξ₃ be centres with ξ₁+ξ₂+ξ₃ = 0 and ξ_m = O(R), and put g_m = e(−ξ_m·)f_m, V = W e(ξ₁α+ξ₂y). Let t be the maximum of the four numbers ‖g_m−P_{R'}g_m‖ (m = 1,2,3), ‖V−P_{R'}V‖. If t ≤ t₁, then R' is infinite, t ≤ 2(ε/Λ⋆)^{1/2}, and |Λ(P_{R'}g₁,P_{R'}g₂,P_{R'}g₃;P_{R'}V)| ≥ Λ⋆−2ε.*

*Proof.* Λ(g₁,g₂,g₃;V) = Λ(f₁,f₂,f₃;W) by (1.8). V satisfies V(R) by (2.6), hence V(R'), and P_{R'}V satisfies V(R') by Lemma 3.2(c). By Lemma 3.3 for the scale R', Λ(g₁,g₂,g₃;V) is the sum of the main term Λ(P_{R'}g₁,P_{R'}g₂,P_{R'}g₃;P_{R'}V) and of 5 terms with at least three factors of norm ≤ t, each of modulus ≤ t³. If R' is bounded, the main term is 0 by Lemma 3.2(d), and Λ⋆/2 ≤ 5t₁³ < Λ⋆/2, a contradiction. So R' is infinite, and (7.1) can be applied to the main term. One of the four projected functions has norm at most (1−t²)^{1/2} ≤ 1−t²/2, so Λ⋆−ε ≤ Λ⋆(1−t²/2)+5t³. As t ≤ t₁, 5t³ ≤ Λ⋆t²/8; hence t² ≤ 8ε/(3Λ⋆), and 5t³ ≤ 40(ε/Λ⋆)^{3/2} ≤ ε. ∎

**Step 2 (the minimal scale).** For each n let ρ_n be the infimum of all ρ ≥ 1 for which there are real numbers ξ₁,ξ₂,ξ₃ with sum 0 and

(7.2)  ‖1_{|ζ|>ρ}(e(−ξ_m·)f_{m,n})^‖ ≤ t₁ (m = 1,2,3), ‖1_{|ζ|>ρ}(e(ξ₁α+ξ₂y)W_n)^‖ ≤ t₁.

(For each n such ρ exist, because f_{m,n} and W_n are in L².) Since f_m and W are in ℋ_R, (7.2) holds for most n with ξ_m = 0 and ρ = CR_n, C large. So (ρ_n) = O(R). Let R⁰_n = 2ρ_n, and choose ξ_{m,n} such that (7.2) holds with ρ = R⁰_n. Then ξ_m = O(R): by (1.4) ‖f_m‖ ≥ |Λ(f₁,f₂,f₃;W)| ≥ Λ⋆/2; all of f̂_{m,n} except for a part of norm ≤ t₁ lives in |ζ| ≤ CR_n (C large), and all but a part of norm ≤ t₁ lives in |ζ−ξ_{m,n}| ≤ R⁰_n; as 2t₁² < ‖f_m‖², the two intervals intersect for most n. We apply Step 1 with R' = R⁰ and these centres. By (7.2) the number t is ≤ t₁. So **R⁰ is infinite**, and with g_m = e(−ξ_m·)f_m, V = W e(ξ₁α+ξ₂y), h_m = P_{R⁰}g_m, V₀ = P_{R⁰}V we have

(7.3)  |Λ(h₁,h₂,h₃;V₀)| ≥ Λ⋆−2ε,  ‖g_m−h_m‖, ‖V−V₀‖ ≤ 2(ε/Λ⋆)^{1/2}.

**Step 3 (decoupling at the scale (R⁰)^{1/2}).** Let R'\_n = (R⁰_n)^{1/2}. Let 𝔾 be the real vector space of all centres modulo O(R'). For i ∈ 𝔾 let ℋ_i = ℋ_{R',ξ} for any representative ξ of i, and P_i the projection onto ℋ_i. The ℋ_i are pairwise orthogonal by (2.2). So

A(i) = ‖P_ih₁‖, B(i) = ‖P_ih₂‖, C(i) = ‖P_{−i}h₃‖, D(i) = ‖P_{−i}V₀‖ (i ∈ 𝔾)

have ℓ²(𝔾)-norms at most 1. *We claim that*

(7.4)  Λ⋆−2ε ≤ |Λ(h₁,h₂,h₃;V₀)| ≤ Λ⋆ Σ_{i,j∈𝔾} A(i)B(j)C(i+j)D(ai+j).

*Proof.* We have h_m = Σ_i P_ih_m + h_m^⊥ (at most countably many non-zero terms, convergence in ℋ), where h_m^⊥ is orthogonal to all ℋ_i. If P_ih_m ≠ 0, then the representatives of i are O(R⁰) (otherwise ℋ_i is orthogonal to ℋ_{R⁰}, because R' = O(R⁰)), and then ℋ_i ⊂ ℋ_{R⁰}. So h_m^⊥ ∈ ℋ_{R⁰}, and by **Theorem 5.1** (for the scale R⁰) every value Λ(·,·,·;V₀) with entries in ℋ_{R⁰}, one of which is h_m^⊥, is 0. By continuity Λ(h₁,h₂,h₃;V₀) is the limit of the finite partial sums of Σ_{i,j,k} Λ(P_ih₁,P_jh₂,P_kh₃;V₀), taken over i,j,k in finite subsets of 𝔾. Consider a term which is not 0, and let ξ,η be representatives of i,j; they are O(R⁰). By (1.8)

Λ(P_ih₁,P_jh₂,P_kh₃;V₀) = Λ(e(−ξ·)P_ih₁, e(−η·)P_jh₂, e((ξ+η)·)P_kh₃; V₁), V₁ = V₀e(ξα+ηy).

The first two functions are in ℋ_{R'}. The third one is in ℋ_{R',μ} with a representative μ of i+j+k. If k ≠ −(i+j), it is orthogonal to ℋ_{R'}, and the term is 0 by Lemma 3.3 for the scale R'. So k = −(i+j), all three functions are in ℋ_{R'}, and by Lemma 3.3 V₁ can be replaced by P_{R'}V₁. V₀ satisfies V(R⁰) (Lemma 3.2(c)), so V₁ does by (2.6), and P_{R'}V₁ satisfies V(R'). As R' is infinite, (7.1) shows that the modulus of the term is at most Λ⋆A(i)B(j)C(i+j)‖P_{R'}V₁‖. Finally V₁ = e((aξ+η)y)e(ξβ)V₀ and |ξ_n| ≤ CR⁰_n = C(R'\_n)², so by Lemma 3.2(b)

(7.5)  ‖P_{R'}V₁‖ = ‖P_{R',−(aξ+η)}(e(ξβ)V₀)‖ = ‖P_{R',−(aξ+η)}V₀‖ = D(ai+j).

This proves (7.4). ∎

**Step 4 (contradiction).** By (7.4) and Lemma 6.1 with η = 2ε/Λ⋆ there are i₀,j₀ ∈ 𝔾 such that A(i₀)², B(j₀)², C(i₀+j₀)², D(ai₀+j₀)² ≥ 1−γ(η). Let ξ⁰,η⁰ be representatives of i₀,j₀ and Ξ₁ = ξ₁+ξ⁰, Ξ₂ = ξ₂+η⁰, Ξ₃ = −Ξ₁−Ξ₂. The distance of e(−Ξ₁·)f₁ = e(−ξ⁰·)g₁ from ℋ_{R'} is at most ‖g₁−h₁‖+‖h₁−P_{i₀}h₁‖ ≤ 2(ε/Λ⋆)^{1/2}+γ(η)^{1/2}. The same bound holds for e(−Ξ₂·)f₂ = e(−η⁰·)g₂, for e(−Ξ₃·)f₃ = e((ξ⁰+η⁰)·)g₃, and, by (7.5), for e(Ξ₁α+Ξ₂y)W = e(ξ⁰α+η⁰y)V. If ε was chosen small enough in terms of Λ⋆, this bound is < t₁. Then, by the definition of ℋ_{R'}, there is a constant C ≥ 1 such that (7.2) holds for most n with the numbers Ξ_{m,n} and ρ = CR'\_n. By the definition of ρ_n we get ρ_n ≤ CR'\_n = C(2ρ_n)^{1/2}, i.e. ρ_n ≤ 2C² for most n. But R⁰ = (2ρ_n) is infinite. This contradiction shows Λ⋆ = 0. This proves Theorem 4.1, and hence Theorems 2 and 1. ∎

## 8. What this does and does not settle

*Settled.* The Claim, in the slightly more general form of Theorem 2 (α only C³; any bounded measurable E ⊂ {α' = a} with |E| > 0 and (RM); any w ∈ L²(E)). The condition is also necessary, and it can be satisfied:

**Remark 8.1 (necessity).** Let w ∈ L²(E), w ≠ 0 a.e. on E. Then (RM), the conclusion of Theorem 1, (D) and (K) are equivalent for T_w; for w = τ1_E as in Theorem 1 they are equivalent to (∗). (That (∗) is necessary for (K) was already noted in the statement given to the author.)

*Proof.* (RM) implies the other three by Theorem 2 and Section 4. Let χ ∈ C_c^∞(ℝ) be 1 on a neighbourhood of {x+α(y), x+y : x ∈ [0,1], y ∈ E}. For f = e(ξ₁·)χ, g = e(ξ₂·)χ we have T_w(f,g)(x) = e((ξ₁+ξ₂)x)M_w(ξ₁,ξ₂) on [0,1]. Suppose |M_w(ξ_{1,n},ξ_{2,n})| ≥ c > 0 for a sequence with |ξ_{1,n}|+|ξ_{2,n}| → ∞. By the Riemann–Lebesgue lemma (for w e(ξ₁α), ξ₁ in a compact set) |ξ_{1,n}| → ∞. The part of f̂_n in |ζ| < |ξ_{1,n}|/2 has norm → 0, so (D) fails for Q = [0,1]. If ξ_{1,n}+ξ_{2,n} were bounded on a subsequence, then M_w(ξ_{1,n},ξ_{2,n}) → 0 there, as in part (i) of the proof of Lemma 1.1; so |ξ_{1,n}+ξ_{2,n}| → ∞, and T_w(f_n,g_n) tends to 0 weakly but not strongly in L²[0,1]; so (K) fails. Hence each of (D), (K) implies M_w → 0 at infinity, which implies (RM) by part (ii) of that proof. For w = τ1_E, M_w → 0 at infinity is equivalent to (∗), because ∫\_E τ e(λ(α−y)+my) dy = M_w(λ,m−λ) and by part (i) of that proof. ∎

**Remark 8.2 (the hypothesis is not void).** For every a ∈ ℝ∖{0,1} there are α ∈ C^∞(ℝ) and τ ∈ C_c^∞(ℝ) with |E| > 0 and (∗).

*Proof.* (1) *Random phases.* Let 0 < δ < 1, T ≥ 1, let ω(0),…,ω(m−1) be independent and uniform on [0,1], and S(t,θ) = m^{−1}Σ_{j<m} e(tω(j)+θj). If |t| ≥ 2/δ, then |𝔼S(t,θ)| ≤ 1/(π|t|) ≤ δ/4, and by Hoeffding's inequality |S−𝔼S| ≤ δ/2 with probability ≥ 1−4exp(−δ²m/16). S has period 1 in θ and Lipschitz constants 2π in t and 2πm in θ. A union bound over a net of ≤ CTmδ^{−2} points shows: if 4CTmδ^{−2} < exp(δ²m/16), then there is a choice of ω with |S(t,θ)| ≤ δ for 2/δ ≤ |t| ≤ T and all θ.
(2) *The set.* For k ≥ 1 let m_k = 4^k, ℓ₀ = 1, s_k = ℓ_{k−1}/m_k, g_k = 2^{−k−1}s_k, ℓ_k = s_k−g_k, d_k = g_k^k, δ_k = 1/(k+1). Let E_k be the union of the disjoint intervals Σ_{i≤k} s_ij_i+[0,ℓ_k], 0 ≤ j_i < m_i; their mutual distances are ≥ g_k. Then E = ∩E_k is compact and |E| = Π(1−2^{−k−1}) > 0. Every y ∈ E is y = Σ_k s_kj_k(y) with unique digits j_k(y), and for the normalised Lebesgue measure on E the digits are independent and uniform on {0,…,m_k−1}. Let ω_k: {0,…,m_k−1} → [0,1], and let β_k ∈ C^∞(ℝ) be equal to d_kω_k(j_k) near the intervals of E_k, with |β_k^{(r)}| ≤ C_rd_kg_k^{−r}. As Σ_k d_kg_k^{−r} = Σ_k g_k^{k−r} < ∞ for every r, β = Σ_kβ_k ∈ C^∞(ℝ), and β' = 0 on E. By independence

∫\_E e(ξβ(y)+θy) dy = |E| Π_k S_k(ξd_k,θs_k), S_k(t,θ) = m_k^{−1}Σ_{j<m_k} e(tω_k(j)+θj),

and all factors are ≤ 1 in modulus. Put T_k = 2d_k/(δ_{k+1}d_{k+1}). As log(1/d_{k+1}) ≤ C(k+1)³ and δ_k²m_k ≥ 4^k/(k+1)², (1) can be applied for k ≥ k₀ and gives ω_k with |S_k(t,θ)| ≤ δ_k for 2/δ_k ≤ |t| ≤ T_k and all θ. So the integral is at most δ_k if 2/(δ_kd_k) ≤ |ξ| ≤ 2/(δ_{k+1}d_{k+1}). Hence it tends to 0 as |ξ| → ∞, uniformly in θ.
(3) *α and τ.* Let φ(t) = e^{−1/t} for t > 0, φ(t) = 0 for t ≤ 0, and h(y) = φ(min E−y)+φ(y−max E)+Σφ(y−p)φ(q−y), the sum over the bounded components (p,q) of ℝ∖E. Then h ∈ C^∞(ℝ) (near E the derivatives of the summands are O(dist(y,E)^{10})), h = 0 on E, and h' ≠ 0 a.e. on ℝ∖E. By Fubini there is c ∈ ℝ with β'+ch' ≠ 0 a.e. on ℝ∖E. Let α = ay+β+ch and τ ∈ C_c^∞(ℝ), τ = 1 on E. Then {τ ≠ 0, α' = a} is E up to a null set, and ∫\_E τe(λ(α−y)+my) dy = ∫\_E e(λβ+(m−(1−a)λ)y) dy. By (2) this is ≤ ε for |λ| ≥ λ₀(ε) and all m, and for |λ| ≤ λ₀(ε) it tends to 0 uniformly as |m| → ∞, by the Riemann–Lebesgue lemma. ∎

*Not settled.* (i) Nothing is said about the rest of T_τ: the sets where α' = 0 or α' = 1, and the set where α' is not one of the countably many constants a with |{α' = a}| > 0. So the question about T_τ itself is not answered here. (ii) There is no rate of decay: the proof is by contradiction, and it uses the inverse theorem for the U³-norm. (iii) No characterisation of the α with (∗) is given. It fails, for instance, if α(y)−ay is constant on a subset of E of positive measure, since (RM) implies ∫\_{E'} e(ξβ) dy → 0 for every measurable E' ⊂ E.

## 9. What is due to others, what is new

- The question goes back to J. Bourgain; I know it only through a quotation. The Claim was given to me as a statement without proof.
- The inverse theorem for the U³-norm (Theorem 5.6) is due to Green–Tao, and to Green–Tao–Ziegler in the form quoted. The Gowers–Cauchy–Schwarz inequality, vertical characters, and the replacement of functions by dual functions and then by structured functions are standard tools of that theory. Decoupling into frequency intervals, near-extremisers and minimal scales are standard ideas (concentration-compactness). The use of characteristic functions in Section 6 is in the spirit of the classical theorems on independent linear forms in independent random variables.
- As far as I know the following are new: Theorems 1 and 2; Theorem 4.1 and its lossless extremal argument (only terms with three or more "bad" factors survive); Theorem 5.1, in particular the reduction of the local box norm to the U³-norm on ℤ by a unimodular factor r that is constant on blocks, and the way in which two pure functions and one Cauchy–Schwarz inequality in x remove the arbitrary weight W and bring in (RM); Lemma 6.1; Remarks 8.1 and 8.2. I did not make a systematic search of the literature.

## 10. Steps that deserve special attention

1. The class 𝒲 (2.4). Theorem 4.1 is false without it. It has to be, and is, preserved by all operations: multiplication by unimodular functions and the projections (Lemma 3.2(a)).
2. Lemma 3.3: the uniformity in ξ₁ (sequences of almost optimal ξ_{1,n}), and the use of a ≠ 0,1.
3. Theorem 5.1: the function f_i that is orthogonal to all ℋ_{R',ξ} is never truncated or changed in (5.5). This is possible because dual functions are bounded even if f_i is only in L² (Lemma 5.3), and because ‖Δ_uf_i‖\_{L¹} is bounded in 5.7.
4. Lemma 5.5(b): the substitution in ℤ⁶ (I also checked it by an exact computer count for one example with random integer-valued functions; this is only a check of the algebra). Lemma 5.7(d): the unknown factor r cancels in Δ_sG for |s| ≤ c₀/R'\_n.
5. Section 7: Λ⋆ is a supremum over *all* infinite scales. This is why there is no loss when Steps 1 and 3 pass to smaller scales; Lemma 6.1 is needed only for near-extremisers.
6. (∗) is used for real m, as in the statement of the Claim.
