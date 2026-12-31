*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026, that had no part in writing the text, and that had audited other texts of the same author before. No human has checked it. The object is the first version of `NOTE-SHORT-SUMS-FOR-ALL-LENGTHS.md` (Sections 5 to 7). It found no gap. Its findings F1 (the choice c_N ≤ ½ in the constants of Section 5) and F2 (the wording of Corollary 2) and the optional corrections F3 to F5 are carried out in the published version. The second derivation in Section 6 of the report does not replace the argument of the note; a remark at the end of Section 5 of the note refers to it. The numbers of lines are those of the audited version; in the published version they are larger by 2 after line 90, by 4 after line 150 and by 6 after line 262. The letters 𝐄, 𝐌, 𝐝, 𝐡, 𝐦 and 𝐧 are printed in bold; in the original report and in the audited version they are sans-serif letters. The programs are in `checks/short-sums-all-lengths-3`. sha256 of the original report: e2b1563e3d10ccff6b3e01123eb43327fc69be5da91571878ef266baa89bd72a.*

# Audit of `NOTE-SHORT-SUMS-FOR-ALL-LENGTHS.md`, Sections 5 to 7 and all quotations (auditor 3 of 3)

**Object.** `NOTE-SHORT-SUMS-FOR-ALL-LENGTHS.md`, first version, sha256 910b4b08…, 292 lines (below: the text; line numbers are those of this file). My part: Sections 5, 6, 7 line by line, all quotations from SSA and ALLDIM, one reading of the whole. Read completely: the text, SSA (sha256 9bf32b1c…), ALLDIM (a0f7cbf5…, version 2), OBS (f33d22f3…).

**What the verdict rests on.** Taken as given: the statements of SSA and ALLDIM; the theorem of He and de Saxcé in the form (Q1) of ALLDIM (not compared with the original here); for Sections 5 and 6 the statement of Theorem 3 of the text, whose proof is the part of other auditors (I read it once, see 8). The *arguments* of SSA, Sections 3 and 5, which the text uses again for other data, I derived again for these data. So the verdict does not rest on the words "as in SSA".

**Disclosure.** I audited other texts of the same author before. SSA was itself still in audit when this was written. The tests in 9 are partly in floating point; they are no proof.

## 1. Result

**There is no gap in my part. Theorem 9, Theorem 1 and Corollary 2 are proved, for every κ∈(0,1] and uniformly in X ≥ T^κ, if Theorem 3 is.** (And if the quoted statements of SSA and ALLDIM are right, see above.) There are five small findings; F1 and F2 should be corrected, F3 to F5 are optional.

| Statement | Verdict |
|---|---|
| Theorem 9 (Section 5) | VALID WITH MINOR FIXES (F1, one clause in the constants) |
| – measure, cubes, (5.1), tuples, jets (5.2), first cube, chain, (5.3) | VALID |
| – the end | VALID WITH MINOR FIXES (F1) |
| (6.1) and (6.2) | VALID |
| Theorem 1, smooth χ | VALID (F5 is optional) |
| Theorem 1, intervals and v^s | VALID |
| Corollary 2 | VALID WITH MINOR FIXES (F2, wording of the statement) |
| Section 7, introduction, remarks after the statements | VALID WITH MINOR FIXES (F3, F4) |
| All quotations from SSA, ALLDIM and OBS | right at the cited places |
| **My part as a whole** | **VALID WITH MINOR FIXES** |
| Sections 1 to 4 (one reading, not my part) | no error found |

## 2. Findings

**F1. Section 5, "Constants" (line 224) and "The end" (line 262): ς ≤ 1/32 is used, but does not follow from what is stated.** Theorem 3 says only c_N∈(0,1), so ς=c_Nκ₁/16<1/16. This matters for the argument as it is written: for ς near 1/16 SSA, 3.7, gives |u−u⁰|² ≤ CT^{ς−1/4}, so the height q(w_l) only up to CT^{-3/64}, and 3/64<1/20. The inequality is true, since c_N=1/(40(k+1)) in Section 4, so ς ≤ 1/1280. *Serious: small, one clause.* Corrected text in line 224:

> c₀=c_Nκ₁/4, ς=c₀/4 (it is called η in SSA; c_N may be replaced by a smaller number, so let c_N ≤ ½; then ς ≤ 1/32);

(The derivation in 6 below needs only ς<1/16.)

**F2. Corollary 2 (lines 21 to 25): the last sentence contradicts the formula before it, and two data are missing.** "where C depends on G^{(D)},A₁,A₂,κ,δ_\*, but ε does not" says that ε does not depend on κ; but ε=ε(p,η,κ). T ≥ 1 and the point o are not introduced, and C depends also on o and η. *Serious: small, wording only.* Corrected text:

> …, δ_\* ≥ δ₁, 0<A₁<A₂, o∈H^{p+1}. Then for all T ≥ 1, with d_g=d(o,go), … where C depends on G^{(D)},o,A₁,A₂,η,κ,δ_\*, and ε only on p,η,κ.

(SSA, Corollary 5, has the same defect with θ₀.)

**F3. After Theorem 3 (line 33): the algebra for d=2.** The theorem of He and de Saxcé is applied to E_0⊕R^J, and for d=2 E_0 is not M_2(R) but the subalgebra isomorphic to **C** (Section 2.1). *Trivial.* Corrected text: "applied to the algebra M_d(R)⊕R^J (for d=2: **C**⊕R^J)".

**F4. After Theorem 1 (line 19): "The number of terms is comparable with X^δ."** Only the upper bound is shown and used. *Trivial.* Corrected text: "The sum has ≤ CX^δ terms."

**F5. Section 6 (line 268): the pairs (i,g) with v_ig=1** are not mentioned; λ_γ is not defined for γ=1. They do not contribute for large T, since χ(D_1/X)=0. SSA, 5.3, says this. *Trivial, optional.* A sentence after "for a suitable K.": "(Pairs with v_ig=1 do not contribute for large T, since then χ(D_1/X)=0.)"

## 3. Section 5 line by line

**Constants.** The order is: κ′, Q₀ (from κ₁,d); 𝐧 (from κ₁,d,γ); m_hi, m_lo, J, σ; ε_N, c_N (from d,α₀,J); c₀, ς; n₀, m_i, n₁; ε. Each number depends only on the ones before it, so only on d,α₀,κ₁,γ. There is no circle. The point that matters: Q₀ does not depend on 𝐧 or J, so 𝐧κ′γ ≥ Q₀+3 can be satisfied before J and c_N are known. ε does not depend on C₀, o′ or ϕ, because ε_N,c_N do not; C does. 𝐧 ≥ 12/κ₁ gives m_lo ≤ κ₁/48<m_hi and σ ≤ κ₁/192.

**Measure and cubes (SSA, Lemma 5).** 𝐦 has mass ≤ 1, since #𝒬 ≤ Cs^{-δ}. The left side of the theorem is |S|/c₉. Every Z_g has distance ≤ Cs ≤ h_i from Λ (h_i ≥ ½T^{-κ₁/2}), so #𝒫_i ≤ Ch_i^{-δ}. Derived again for 𝐦: for w with |∫ξ_wd𝐦| ≥ ½T^{-ε} (ν-mass ≥ ½T^{-ε}) take away the maximal cubes with |A(Q;w)|<T^{-2ε}; they are disjoint and contribute ≤ T^{-2ε}; so the other g have mass ≥ ¼T^{-ε}. The g in a cube with 𝐦(Q)<T^{-4ε}h_i^δ have together mass ≤ Cn₁T^{-4ε}. Fubini gives g_\* and 𝖶\* as stated. Only the three facts named in the text are used. Q_i ⊂ B(y_\*,𝐡_i) with the factor √d+1, since |y_\*−Z_{g_\*}| ≤ Cs ≤ h_i. (5.1) follows from the existence of a g∈𝒬 with Z_g∈Q_i, a_g≠0.

**Tuples (SSA, Lemma 6).** First claim: with independent g_i∈Q_i, T^{-2n₁ε} ≤ 𝐄|∫θ(w)e^{iTΣ_iL(g_i,w)}dλ₀|; the power 2𝐧 and Hölder give T^{-4𝐧n₁ε} ≤ ∫∏\_iΦ_idλ₀^{2𝐧}, so λ₀^{2𝐧}(𝒢) ≥ c. The coefficients a_g disappear at this point. Second claim: it is only here that the sum over the arbitrary set 𝒬 is replaced by a smooth sum over Γ, and it is done for the non-negative function |F|²; the weight χ_i(Z_g)ϕ(η_g/s) is ≥ 0 on Γ and 1 on the g∈𝒬 with Z_g∈Q_i. Right. (g=1 does not contribute for large T.)

**Jets.** The argument of the logarithm in (5.2) is ≤ ½ in absolute value for complex |v|,|ζ| ≤ 2/C₆, so Cauchy's estimates along z↦(zv,zζ) give the error (C₆(|v|+ζ))^{J+1}. In the application |v| ≤ 2𝐡_i, ζ=η_g² ≤ Cs², and 𝐡_i,s² ≤ CT^{-m_lo}; so the error is ≤ CT^{1−(8𝐧+1)/(4𝐧)} ≤ CT^{-1}. *The monomials with j ≥ 1 are counted with total degree |β|+j ≤ J,* so the same J is enough.

**Use of Theorem 3.** P has degree ≤ J in (v,t), its largest coefficient without the constant one is exactly N_i(D,D′). 𝐡_i/s ≥ C^{-1}T^{κ₁/2}, so (𝐡_i/s)^{c_N} ≥ C^{-1}T^{2c₀} ≥ T^{c₀} ≥ N_i. 0<s<𝐡_i ≤ r_Γ, the conditions on χ_i, y_\*∈Λ, and orientation for d=2 are satisfied. The constant depends on Γ,o′,ϕ,J,α₀, not on i,D,D′,T.

**First cube: which (β,j) need more than one interval?** The interval length is T^{c₀−1}𝐡_0^{-|β|}s^{-2j} ≥ C^{-J}T^{c₀−1+κ₁(|β|+j)/2}, because 𝐡_0 and s² are both ≤ CT^{-κ₁/2} (s² is even ≤ CT^{-2κ₁}). For |β|+j ≥ 2/κ₁ this is ≥ C^{-J}T^{c₀}, for large T more than the range. The others are integer points (β,j)∈[0,2/κ₁)^{d+1}, at most (1+2/κ₁)^{d+1}=Q₀ of them, with ≤ CT intervals each. Right. Separation: the removed tuples have measure ≤ 𝐧²·16C₀T^{2ε−σγ} ≤ c/2.

**Chain.** 𝐡_{i+1}/𝐡_i=h_{i+1}/h_i ≥ 1, |β| ≤ J, and s^{2j} is the same for all i. So N_{i+1} ≤ (𝐡_{i+1}/𝐡_i)^JN_i, and N_{i+1} ≤ (2T^{(m_hi−m_lo)/n₀})^J·2T^ς ≤ 2^{J+1}T^{c₀/2+c₀/4} ≤ T^{c₀}. The hypothesis R ≤ (h/s)^{c_N} of Theorem 3 is needed for *all* coefficients, also the vertical ones; it is: N_i contains them. Where N_i ≥ T^ς, Ψ_i is <½c_\* for large T, by the first condition on ε. "Nothing changes" is right.

**The end: does one get information on j=0 although vertical coefficients may be larger?** Yes. Theorem 3 bounds Ψ_i by a power of the *maximum* R of all coefficients. If a vertical coefficient were large, Ψ_i would be small, and this is excluded on a large set of pairs. So on 𝒢_{n₁}×𝒢_{n₁} the maximum N_{n₀} is ≤ 2T^ς; this bounds every coefficient, in particular those with j=0. It is not necessary that the horizontal ones are the largest. (5.3) follows with 𝐡_{n₀}^{-1} ≤ CT^{m_lo}, m_lo·2𝐧=½. c_{β,0}=2c_β is right (log|·|² against log|·|).

**The contradiction.** (c_\*/C)^{n₁}C^{-1}T^{-Q₀}c ≤ (CT^{2ε−κ′γ})^𝐧 gives 𝐧κ′γ ≤ Q₀+(8𝐧n₁²+4n₁+4𝐧n₁+2𝐧)ε+C/log T ≤ Q₀+1+C/log T. The bound for λ₀ is used at the radius T^{-κ′} ≥ T^{-κ₁}. Right.

## 4. Section 6 line by line

**Reduction.** Γ=Γ⁺∪Γ⁺γ₁, D_{γγ₁}=cosh d(o,γ(γ₁o′)). Γ⁺ has the same limit set, the same exponent and (uniqueness) the same μ, so the same α, and ∞ has a trivial stabiliser. For d ≥ 3 no reduction is needed. Right.

**The scales.** s=T^{-κ/2}, t=X^{-1}T^{κ/2} ≤ T^{-κ/2}, st=X^{-1}. If D_γ/X∈supp χ, T large, then γ≠1 and η_γ,λ_γ are comparable with st, because Z_γ is bounded. |γo′−x_i| ≤ 4t+Cst ≤ 5t, so |go′−q_{v_i}| ≥ c₂, and by (1.1) η_g is comparable with η_γ/t, so with s; g≠1. Conversely, if |Z_g−q_{v_i}| ≥ c₂/2, then |Z(v_igo′)−v_iZ_g| ≤ Cts² and |∇ψ_i| ≤ C/t; otherwise ψ_i(Z_γ) and Θ_i(Z_g) are both 0, since η_γ ≤ t. So the error is Cs² for each of the ≤ C(st)^{-δ} pairs. The statement that SSA, 5.3, uses κ>½ only after the formula for the sum is right.

**(6.1)** is the formula for cosh d in the half-space, with |Z_g−w_i| the distance in R^{d+1}. Exact. So no term of the size Ts² is thrown away, and this is why κ ≤ ½ is allowed: the only errors are s²=T^{-κ} (from the cut-off functions, not from the phase) and T^{-2} (from |θ|>T/4, by |χ̂(θ)| ≤ C(1+|θ|)^{-3}).

**(6.2).** e^{iT_1U}=(2Xη(w_i))^{-iT_1}·η_g^{-iT_1}·exp(iT_1log(|Z_g−w_i|²+η_g²)); the first two factors go into b_i and a_g. T_1∈[¾T,5T/4], so s is comparable with T_1^{-κ₁}. The Fourier series (5.2) of SSA separates i and g; the coefficients decay like (1+|m|)^{-d−1}, which is summable over Z^d. ν: w_i lies in B(q_{v_i},Ct) and t ≤ CT_1^{-κ₁} ≤ Cρ, so ν(B(w,ρ)) ≤ Ct^δ(Cρ/t)^δ ≤ Cρ^δ ≤ Cρ^{α₀}. |w_i−Z_g| ≥ c₂/4 for q_{v_i}∈𝖪_b, Z_g∈𝖪_a, dist(𝖪_a,𝖪_b) ≥ c₂/2; if the distance is smaller, |Z_g−q_{v_i}|<c₂ and Θ_i(Z_g)=0. That several i may have the same w_i is taken care of by the multiplicity in ν and the mean value in β. The hypotheses of Theorem 9 hold with a C₀ that depends only on Γ,o,o′,χ,K. Right.

**Uniform in X?** Yes. t may be smaller than every power of T. No constant depends on t: (1.2), (1.3), (1.7), (5.1), (5.2) of SSA are uniform in t ≤ r_Γ, and Theorem 9 asks for the regularity of ν only at the scales ρ ≥ T_1^{-κ₁} ≥ ct.

**Intervals.** SSA, 5.4, needs the bound for smooth χ (i) for a fixed χ_1 at the heights |θ| with 1 ≤ |θ| ≤ 1/ρ=T^{1/2}, for the same X: allowed, since X ≥ T^κ ≥ |θ|^κ; for |θ| ≤ 1 the trivial bound is enough. This gives ≤ CX^δρ^{ε} elements γ with V_γ near an end point. (ii) At the heights T+θ, |θ| ≤ T/4, for the smoothed interval; its transform is ≤ C_n(1+|θ|)^{-1}(1+ρ|θ|)^{-n}, so a factor log T is lost, and the part |θ|>T/4 is ≤ C_nT^{-n/2}. The replacement of ψ_i(Z_γ) by Θ_i(Z_g) is made before the θ-integral, so its error is ≤ CX^δT^{-κ}, without a logarithm. All this holds with V_γ=D_γ/X. "Word for word" is right.

**Corollary 2.** G^{(D)} has the same limit set, exponent and μ as G. As the limit set is not S^p, there is a point of the domain of discontinuity with trivial stabiliser, and it can be moved to ∞; this is where that hypothesis is used. α ≥ δ₁−(p−1) ≥ η; α does not depend on the normalisation (ALLDIM, 9.1). With X=T^κ and V=D/X the sum is X^{-δ_\*} times a sum over V∈[A₁,A₂] with the weight V^{-δ_\*}, so it is ≤ CX^{δ₁−δ_\*}T^{-ε} ≤ CT^{-ε}; here δ_\* ≥ δ₁ is used. The sign of T is changed by complex conjugation. ε=ε(d=p,α₀=η,κ). Right.

## 5. Section 7, introduction, comparison with SSA

- "Theorem 1 holds for every κ∈(0,1]": proved. SSA, Section 6, 2(iii), leaves exactly κ ≤ ½ open.
- "For κ>½, o=o′ this is SSA, Corollary 4": right. SSA, Corollary 5, is the case κ=½+θ₀, 0<θ₀<½, of Corollary 2: right (SSA has also the version with α(G) ≥ α₀; it holds here too).
- Section 7.1: Ts²=T^{1−κ}, so "may be a positive power of T" is right. The description of Case 1 and Case 2 is right.
- Section 7.2: what is not proved is named. In particular (ii) says that for δ₁ ≤ p−1 no uniform saving is proved; the title "(OBS, 4.5, for all lengths)" of Corollary 2 must be read with this.
- Except for F2 to F4 no sentence says more than is proved.

## 6. Second derivation of the most critical step

The step is "The end": from (5.3), a statement on the jets of a sum of logarithms at one point y_\*, to the points w_l. The following proof does not use SSA, 3.7 (no Newton identities, no choice of d directions).

Fix w_{𝐧+1},…,w_{2𝐧} (Fubini) and (w_1⁰,…,w_𝐧⁰)∈𝒢″; let (w_1,…,w_𝐧)∈𝒢″. Write w_l−y_\*=(p_l,q_l), N_l=|p_l|²+q_l²∈[c,C], and let ⟨·,·⟩ be bilinear on C^d. Then

 A(v):=∏\_{l ≤ 𝐧}|y_\*+v−w_l|²/N_l=∏\_{l ≤ 𝐧}(⟨v−p_l,v−p_l⟩+q_l²)/N_l

is a polynomial of degree 2𝐧 with A(0)=1, and near 0 log A(v)=Σ_{|β| ≥ 1}(Σ_lc_{β,0}(w_l))v^β. So A is the part of degree ≤ 2𝐧 of exp(Σ_{1 ≤ |β| ≤ 2𝐧}(Σ_lc_{β,0}(w_l))v^β). (This shows why exactly the orders |β| ≤ 2𝐧 with j=0, and so m_lo=1/(4𝐧), are needed.) By (5.3) the coefficients of A and of the polynomial A⁰ of the w_l⁰ differ by ≤ CT^{ς−1/2}, so |A(v)−A⁰(v)| ≤ CT^{ς−1/2} for bounded v∈C^d.

Fix l. There is a unit vector ω∈R^d with |⟨ω,p_l−p_m⁰⟩| ≥ c|p_l−p_m⁰| for all m ≤ 𝐧, c=c(d,𝐧). Let v=p_l+iq_lω. The l-th factor of A is q_l²−q_l²=0. So |A⁰(v)| ≤ CT^{ς−1/2}. With a=p_l−p_m⁰, q=q_l, q⁰=q_m⁰ the m-th factor of A⁰ is F_m/N_m⁰, F_m=|a|²−q²+(q⁰)²+2iq⟨a,ω⟩. If ω were parallel to a, then

 |F_m|²=(|a|²+(q−q⁰)²)(|a|²+(q+q⁰)²) ≥ |w_l−w_m⁰|⁴,

because q,q⁰ ≥ 0; for our ω the imaginary part is at least c times as large, so |F_m| ≥ c|w_l−w_m⁰|². Hence ∏\_{m ≤ 𝐧}|w_l−w_m⁰|² ≤ CT^{ς−1/2}. The w_m⁰ have mutual distances ≥ T^{-σ}; so for all m except the nearest one, m_\*, |w_l−w_m⁰| ≥ ½T^{-σ}, and

 |w_l−w_{m_\*}⁰|² ≤ CT^{ς−1/2+2σ(𝐧−1)} ≤ CT^{ς−3/8} ≤ CT^{-5/16} for ς<1/16.

So each w_l lies in one of 𝐧 fixed balls of radius CT^{-5/32} ≤ T^{-1/20} ≤ T^{-κ′}, and λ₀^𝐧(𝒢″) ≤ (CT^{2ε−κ′γ})^𝐧, as in the text. ∎

The author may use this in place of SSA, 3.7; then F1 is not needed.

## 7. Quotations

All were compared at the cited place, with their hypotheses.

| Text | Cited | Result |
|---|---|---|
| Section 0: notation, range of α | SSA, Section 0; ALLDIM, (0.1) | right |
| (1.1) | ALLDIM, (2.1); extension to H^{d+1}: SSA, (1.1) | right |
| (1.2) | SSA, (5.4), (1.2); o′ in the place of o is allowed, since o is arbitrary there | right |
| letters, (1.3) | SSA, (1.6), (1.7) | right |
| (1.5) | ALLDIM, Lemma 4(iii), Section 3 | right; its proof uses only λ_b comparable with τ, and d ≥ 2 is enough there |
| (2.5), Lemma 4 (n=0), Proposition 5 | ALLDIM, (2.5), Lemmas 5 and 6, Proposition 7 | right, with the change for d=2 given in the text |
| Proposition 6 | ALLDIM, (Q1), Proposition 8 | right; E_0⊕R^J is semisimple, (i) to (iii) are verified for D₀=d summands |
| Lemma 7(c) | ALLDIM, Lemma 2(iii) | right; z,z′∈Λ is not used in the proof |
| (4.2) | SSA, (0.1), Lemma 3 with n=J | right |
| Section 5 | SSA, 3.2 to 3.7, Lemmas 5 to 7, (3.2), (3.3) | right, see 3 (and F1) |
| Section 6 | SSA, 5.1, (5.1), (5.2), 5.3, (5.4), (5.5), Lemma 8, 5.4, 5.5 | right, see 4 |
| Corollary 2, Section 7 | OBS, 4.5; SSA, Corollary 5 and Section 6 | right |

## 8. Sections 1 to 4, one reading

I followed all computations once and found no error. In particular: the four cases in (1.4); for d=2 the plane 𝐌 of symmetric matrices with trace 0 and O_γ𝐌=E_0; (2.2) and the induction in Lemma 4 (exponents 2^{n−J−1}); det_E in Proposition 6(ii); (3.1) and the orders of the errors in Lemma 7 (also tested, see 9); (4.1); Case 1 (y ≤ 21/20, e ≤ 5, r′=R^{-5}, errors O(M^{-2})); Case 2 (y∈[1/5,2/5], 2/(25k) ≤ e ≤ 1/(4k), Rr′²=R^{-1/3}, |𝐝|στ ≤ CM^{-2}, and |c_j(g)−c_j(g′)| ≤ CR^{c₇} ≤ M). This is not an audit of these sections.

## 9. Attempts to break the statements, and tests

*Structure.* The sum in Theorem 9 is large if the phase splits, for many g, into a function of g plus a function of w. For η(w)>0 we have |Z_g−w|²+η_g²=2η(w)η_gcosh d(w,go′), and cosh d is a bilinear form on the hyperboloid. So the phase splits if the points go′ lie on a totally geodesic hyperplane and the points w on an orbit of the rotations that fix it (this is the example of SSA, Section 4). But for a fixed hyperplane only ≤ Cs^{α₁−δ} of the g∈𝒬 have Z_g within Cs of its boundary sphere, for every α₁<α(Γ). So such a configuration contributes only O(T^{-κ₁α₁}) to the normalised sum: no counterexample.

*Tests* (programs and their output `LOG.txt`). Exact arithmetic: (1.1), (6.1) and D_{vg}=cosh d(v^{-1}o,go′) for random rational maps in dimensions 2, 3, 4 (180 cases); the truncation identity in 6 (15 cases); the zeros and factors in 6 (300 cases). No failure. With 50 digits: (3.1) and Lemma 7(c) for random letters, d=2,3 with k=1,2 and d=4 with k=1, τ=10^{-2},10^{-3},10^{-4}: the quotients of the errors by the stated orders stay bounded.

*Theorem 1, my own Schottky groups in PSL₂(**C**)* (d=2, smooth χ on [1,2], grid of step ½ in T). "Random" is the size (log #T)^{1/2}(Σχ²)^{1/2}/Σχ of a model with independent phases.

| Group | X, number of terms | range of T | largest normalised sum | random |
|---|---|---|---|---|
| 3 generators, δ about 0.8, o≠o′ | 3000, 306 | [X,X²] | 0.254 | 0.276 |
| 8 generators, δ about 1.2, o≠o′ | 300, 404 | [X²,X³] | 0.228 | 0.239 |
| the same | 1000, 1810 | [X,X²] | 0.093 | 0.105 |
| the same | 3000, 7275 | [X,X²] | 0.052 | 0.056 |
| thin subgroup of SL₂(Z[i]), o=o′=j | 10000, 2426 | [X,X²] | 0.138 | 0.145 |

In the last group 2D_γ is an integer; I took it as a likely place for a resonance. There is none. (D_γ=D_{γ^{-1}} there, so the random size is multiplied by √2.) *Theorem 3* with the vertical phase R(η_g/s)² in one ball, h/s=3000, 5873 and 7502 terms: the largest normalised sum is about 0.86 for R∈[1,3], 0.46 for [3,10], 0.15 for [10,30], 0.034 for [30,100], and 0.04 for [100,300]; the size of a single random sum is 0.017. All this agrees with the theorems. It is no proof.

## 10. Remarks (no corrections)

1. For κ>1 the sums of Corollary 2 are covered, too: use Theorem 1 with κ=1.
2. The error s²=T^{-κ} in Section 6 can be avoided: ψ_i(Z(v_iP)) is a smooth function of Z(P) and η(P)² with bounded derivatives away from the pole q_{v_i} (a cut-off there changes nothing), so a Fourier series in both variables separates i and g without an error. Not needed.
3. κ=½ in Corollary 2 is the case θ₀=0 of OBS for p ≥ 2.
