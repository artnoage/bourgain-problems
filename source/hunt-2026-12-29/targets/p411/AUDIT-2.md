*Written by an independent AI agent (Grok Bot using Grok Build) about the text in `RESULT.md` of this folder (sha256 of the original file below; the published file has an additional heading with the corrections, so its line numbers are shifted). A first agent examined Sections 1 to 5, see `AUDIT-1.md`. The programs are in `checks/audit-2`. No human has checked the proof or this report.*

# Audit 2 of P411: Sections 5.1 and 6–9, the appendix, and the quoted result (Q5)

**Object.** `RESULT.md`, version 1, sha256 9e9cdf0ed423cca54ed65cf491a31edeadee7c93c20a589bbb9ac5d82544eeaf (checked). Line numbers and notation are those of this file. BK = J. Bourgain, I. Kachkovskiy, arXiv:1811.09692v2 (24 December 2018, the last version on arXiv).

This audit was made by an AI agent on 30 December 2026. No human has checked it.

## 0. Verdict

**VALID** for the statements of my part: Section 5.1, Lemmas 6.1–6.4, Lemma 7.1, Propositions 7.2 and 8.1, Section 9 (Theorem 1 and Corollary 2), and the appendix.

- Given Proposition 5.1 and Lemma 5.2, the text proves Theorem 1 and Corollary 2 as they are stated. I found no gap, and no step of the proof has to be changed.
- Section 2 has eight remarks on the text. Only the first has mathematical content: one sentence of Section 11 says slightly more than Corollary 2. The repair is given there and is complete. The other seven are editorial.
- BK's own proof of (Q5) is only a sketch at one step. The appendix completes it. In addition, Section 5 below proves the count that Lemma 7.1 needs from scratch. With it, Lemma 7.1 no longer depends on (Q5).
- The most critical step is the elimination of the energy (Proposition 8.1) together with Lemma 6.2. Section 6 gives a second derivation.

Sections 1–5 belong to the other referee. I read them for the interfaces and also re-derived Proposition 4.1, Proposition 5.1 and Lemma 5.2. I found no error there, but this is not part of the verdict.

## 1. What was done

I went through my part line by line five times and derived every inequality again from the definitions. I opened BK in the TeX source of v2 and compared Definition 2.1, Theorem 2.3, Remark 2.4, Propositions 4.1 and 4.2, Lemma 4.4, Theorem 5.1 with its proof, Remark 5.2 and Proposition 10.1. For the interfaces I also compared (Q1)–(Q4) with arXiv:math/0503363v1, 0805.1761v1, 1712.04700v1 and 1901.04258v2: statements, normalisation 2λcos, and dates agree. Then I tried to break the theorem (Section 7), ran numerical tests (Section 8) and searched the literature (Section 10).

## 2. Findings

None of these affects Theorem 1 or Corollary 2 as stated.

**1. Outer measure (line 41 and line 435 against line 450). Small; repair complete.** Corollary 2 gives a set of ω of *outer* measure ≥ 1−η. Section 11 concludes "for all ω outside a set whose measure tends to 0". For a non-measurable set this would not follow. But Ω_𝗊 is closed. Text to add after line 366:

> For every 𝗊 the set Ω_𝗊 = {ω ∈ DC_*∩[0,1] : 𝗆(ω) ≤ 𝗊} is closed; so 𝗆 is a Borel function. Indeed, the property in the definition of 𝗆 passes from 𝗊 to 𝗊+1, so Ω_𝗊 is the set of all ω ∈ [0,1] with this property for 𝗊. DC(1/𝗊) is closed. For fixed δ, U, M, E, θ, n, e the function (ω,t) ↦ 𝒥_{M,γ_M}(n;H_{ω,θ+te,U},E) is continuous by (5.4). The measure in (7.1)_M and the number in (7.2)_M are those of sets of the form {𝒥 > const}. So they are lower semicontinuous functions of ω, and each single inequality in (7.1)_M and (7.2)_M holds on a closed set of ω. Ω_𝗊 is an intersection of such sets.

Then "outer measure" can be replaced by "Lebesgue measure" in Corollary 2, Proposition 8.1 and 9.4, and the sentence in Section 11 is correct.

**2. Remark (1), line 43. Editorial.** The null set of ω in Theorem 1 depends on θ, U *and δ*. (With the union over rational δ one gets one null set for all δ, if |E| ≥ δ is replaced by |E| > δ.)

**3. (Q5), line 63. Editorial.** BK (sa1) define deg 𝒜 as the smallest value of s·d (s inequalities of degree ≤ d) and read (deg 𝒜)^C as (2+deg 𝒜)^C. The object uses the sum of the degrees. Only the constant C′ changes.

**4. Proposition 8.1, Step 2, line 398. Editorial.** (7.1)\_{M₀} is listed but never used; only (7.2)\_{M₀} and (7.1)_{M̃} are needed.

**5. Section 9.4, line 433. Editorial.** "The interval I_l ∋ ω" is not unique for ω = l/𝖶. Use half-open intervals here, or put these countably many ω into the null set.

**6. Section 11, item 2, line 454. Editorial.** Whole *diagonals* of bad sites also occur (θ₁−θ₂+jω ≈ 1/2), not only antidiagonals (θ₁+θ₂+jω ≈ 1/2).

**7. Section 12, line 464, and credit. Editorial.** I read the introduction and Theorem 2.1 of the paper of Chulaevsky that the author has not read: there is no overlap (Section 10). It would be fair to say that Lemma 6.3 is a least-squares version of BK Proposition 4.2 (which BK take from Bourgain, Goldstein and Schlag, Lemma 2.4), and that Lemma 6.2 is a version of BK Proposition 10.1 (Bourgain's Cartan lemma for matrices).

**8. Remark (2), line 43. Suggestion.** Add: "Condition (1.1) implies sup|U| ≤ e^{−𝔡(δ)} = δ/e if λ₁ = λ₂. So the energy u of this example always lies in the excluded set |E| < δ." This shows at once that the remark and the theorem agree. (BK Remark 2.4(5) has a misprint: for v(θ+1/2) = −v(θ) one needs θ₂ = θ₁+1/2, not θ₁ = θ₂ = 1/4. The object has the correct form.)

## 3. Statement by statement, with the answers to points (a)–(g)

### 3.1 Section 5.1: correct

- (5.1): the constant is √2(1+¼) = 1.77 ≤ 2.
- (5.2): δ_x−(H−E)g lives on Q_{M+1}(x), which has (2M+3)² points, so Cauchy–Schwarz gives 2(2M+3). Only values of ψ on Q_{M+1}(x) enter.
- (5.3): translation.
- (5.4): the minimum equals 1−δ_x^⊤T(T^⊤T+κ₀²)^{−1}T^⊤δ_x, which is the quotient of determinants. Both have degree ≤ 2(2M+1)², and the denominator is positive.

### 3.2 Lemma 6.1: correct

Jensen gives m ≤ 2Ξ/log(7/6) < 12.98Ξ. The Harnack ratio is (3/4+1/4)/(3/4−1/4) = 2, so log|f/B| ≥ −3Ξ on [−1/8,1/8]. The Hölder integral is at most 4·8^{−1/2} < 1.42 ≤ 2. The final exponent is (3+26K)Ξ ≤ 30KΞ. All discs lie in D(0,1). The case m = 0 is trivial.

### 3.3 Lemma 6.2, point (a): correct

- *Complex s.* A(s) = T(s)^⊤T(s) uses the transpose without conjugation, so it is holomorphic. For real s it is the form ‖(H(s)−𝖤(s))u‖².
- *Dimension.* By (6.1), restriction to the sites that are not weakly M₀-good is injective on 𝖧₀, so d ≤ 𝔪. Q_{M₀}(n) may stick out of S. This does no harm, because T maps into ℓ²(Z²), not into ℓ²(S).
- *Radius.* With r = η²/(4C_A) one gets ‖A₁₁(s)^{−1}‖ ≤ (4/3)η^{−2} and ‖A₀₁(s)‖, ‖A₁₀(s)‖ ≤ η²/4 for |s−s₀| < r. So ‖𝖲‖ ≤ C and |det 𝖲| ≤ C^𝔪.
- *The point s₁.* I∩[s₀−r/8,s₀+r/8] has length ≥ r/8 ≥ e^{−4γ₃M₀}, so (W2) applies. 𝖲(s₁)^{−1} is a block of A(s₁)^{−1}, so |det 𝖲(s₁)| ≥ e^{−2M̃𝔪}. Lemma 6.1 applies with Ξ = C𝔪M̃.
- *Union.* At most 4|I|/r+1 intervals are needed; the exceptional sets have total measure ≤ (8|I|+2r)e^{−K} ≤ 40e^{−K}. The constants depend only on C_V and γ₃.

### 3.4 Lemma 6.3, point (b): correct

- *Squares.* Merging two squares at distance ≤ 10l_j costs at most 5l_j+1 in the radius. So Σr_i ≤ 10pl_j+(p−1)(5l_j+1) ≤ 16pl_j, and at most Σ(2r_i+4l_j) ≤ 36pl_j radii are not good (the text says 37pl_j).
- *(i), use of (D2).* L = r_i+2l_j satisfies l₀ ≤ L ≤ l_{j+1}, and Q_L(ζ_i) ⊂ Q_N(x₀). The points n′ have distance 2l_j or 2l_j+1 from S_i, and different squares have distance > 10l_j. So the n′ lie in no S_{i′}, and Q_{l_j+1}(n′) ⊂ S_i⁺. Since 0.9·21/20 = 0.945 < 1, the factor e^{L^{0.9}} is beaten by e^{−β_jl_j}.
- *(ii)–(iv).* A maximum at a good radius cannot lie in some S_i, so it lies at a regular point. The chain of good radii covers all but l_j+37pl_j of the l_{j+1} values. The loss per step is l_j^{−1}+l_jl_{j+1}^{−1}+37N^{−ϖ}, each term ≤ CN^{−ϖ}, because c₃/20 = 0.0048 > ϖ = 0.00104. All β_j stay ≥ γ₃/4.
- *Count.* Non-regular points in different squares have distance > 8l_{j+1} ≥ 10l_j. After 48 steps 𝔟₄₈ ≤ 2N^{0.8+48/960+0.0962−1} = 2N^{−0.0538} < 1. Since c₃(21/20)^{48} = 1, l₄₈ = N exactly.
- Squares S_i that stick out of Q_{l_{j+1}}(y) are handled correctly by the definition of a good radius.

### 3.5 Lemma 6.4, point (c): correct, and the form fits

f = δ_{x₀}−(H−E)g is orthogonal to the range, so (H−E)f = 0 on Q_N(x₀) and ‖f‖² = f(x₀). Lemma 6.3 gives ‖f‖ ≤ e^{−γ′N}, and (D2) gives ‖g‖ ≤ 2e^{N^{0.9}} with 0.9 < b = 0.95. The gain γ_{M₀}−γ_N ≥ cN^{−ε₁ϖ} is larger than the loss CN^{−ϖ₁}, because ε₁ϖ < ϖ₁ = min(ε₁/2,ϖ).

The output is 𝒥_{N,γ_N} ≤ e^{−2γ_NN}, literally the strict form "N-good" in (7.1)_N. The next step uses only "fairly good" (in (7.2)) and "weakly good" (in Lemmas 6.2 and 6.3). The factor 2 between them is what Lemma 7.1 and the freezing in Section 8 use up.

### 3.6 Lemma 7.1, point (d): correct

- *The set.* The Taylor polynomials change the potential by ≤ Ce^{−M²} on [0,1]²; minimizers have norm ≤ e^{γ_MM+M^b}; so |J^{pol}−J| ≤ e^{−M²/2}. 𝒜_W is given by one closed inequality of degree ≤ CM⁴ and lies between {J > 2e^{−2γ_MM}} and {J > e^{−2γ_MM}}.
- *Segments.* A segment of length ℓ in 𝒜_W is θ+te, 0 ≤ t ≤ t₀, with max|e_i| = 1 and t₀ ≥ ℓ/√2. (7.1)_M gives t₀ ≤ e^{−M^σ}. For L ≤ exp(M^σ/4) this is smaller than c(2L)^{−1.01}.
- *Torus.* 𝒥 is 1-periodic in θ, and {θ_i+n_iω} = {k_iω}+{θ_i+x_iω}−j_i with j_i ∈ {0,1}. Four translates of 𝒜_W suffice.
- *Result.* The number of patterns times CM^CL^{0.78} is ≤ L^{4/5} for L ≥ M^{1/ε_a}, and ε_a depends only on C_int.
- *Is the proof in the source complete?* With the appendix, yes; see Section 4.

### 3.7 Proposition 7.2 and 𝗆(ω), point (e): correct

- *Small scales.* Proposition 5.1 is used exactly as stated: M ≥ M_*𝔡(δ)⁵, E ∈ 𝓔_{δ/2}, every phase, ¼ ≤ max|e_i| ≤ 4, rate γ₃. Its measure bound e^{−M^{σ₀}} is stronger than e^{−M^σ}, as σ = 0.0032 < σ₀ = 0.0132. Lemma 5.2 needs sup|U| ≤ e^{−2γ₃M} up to M = M₂^{1/ε₁}+1, which is the assumption.
- *Scales.* ε₁ ≤ c₃ε_a/2 gives M₀^{1/ε_a} ≤ l₀. ε₁ ≤ σ²/12 gives M̃ ≤ CN^{σ/6} ≤ N^{c₃/25}. Also N ≤ exp(M₀^σ/4), and M₂ ≤ M₀ ≤ M̃ < N, so the induction is not circular.
- *(W2) and (D2).* (2N+1)²e^{−M̃^σ} ≤ (2N+1)²e^{−M₀²} < e^{−4γ₃M₀}. With K = L^{1/25} the exponent is 0.04+0.8+0.04 = 0.88 < 0.9. The union over ≤ 9N³ squares has measure ≤ 360N³e^{−N^{c₃/25}} ≤ e^{−N^σ}, as σ = c₃/30.
- *Uniformity.* No condition "N large" involves δ, E, θ, e or U.
- *𝗆(ω) < ∞.* M₂^{1/ε₁} = C₈^{1/ε₁}𝔡(δ)^{C₆} and 𝔡 ≥ 1, so the choice 𝗊 ≥ 2γ₃(C₈^{1/ε₁}+1) is enough.

### 3.8 Proposition 8.1, point (f): correct

- *Branches and 𝒵_N.* The discriminant of the squarefree part is a Laurent polynomial in e^{2πiω}, not ≡ 0, with at most 2N(2N+1)⁴ zeros. So |𝒵_N| ≤ CN⁶·16N^{−100} = CN^{−94}. Off 𝒵_N the different eigenvalues are holomorphic on D(ω₀,8/𝖶), never cross, and have constant multiplicity. So Weyl's inequality gives the Lipschitz constant CN on the real axis.
- *Freezing.* The error on Q_{2M}(x) is ≤ C(M+N)/𝖶 ≤ 𝖶^{−1/2}. It is compared only with the scales M₀ and M̃ ≤ C(log 𝖶)^{1/2}, where the tolerance in (5.1) is much larger. It is never compared with scale M, where the tolerance is far below 1/𝖶.
- *Direction depends on x.* Every x has its own induction step on its own line θ+sx/𝖶. This is allowed because (7.1) is uniform in all directions with ¼ ≤ max|e_i| ≤ 4, exactly the range of |x|/𝖶.
- *Use of Ω_𝗊.* Only the frozen frequency ω₀ has to lie in Ω_𝗊. The other ω in I_l need not; they are the points ω₀+s/𝖶 in the induction step from ω₀.
- *Domain.* |Im(n_is/𝖶)| ≤ 5 and |s| ≤ 2 < 8, so potential and branch are bounded and holomorphic on D(s₀,1).
- *Energies.* 3δ/4 for E, 5δ/8 for E(ω₀), and 𝓔_{5δ/8} ⊂ 𝓔_{δ/2}, where (7.1) and (7.2) hold.
- *Sum.* N·N²·𝖶²·𝖶^{−1}e^{−(log 𝖶)³} ≤ 𝖶^{−1}e^{−(log 𝖶)²}. M^σ ≥ (log 𝖶)³ holds because σC₄ ≥ 3. The Borel–Cantelli lemma is valid for outer measure.

### 3.9 Section 9, point (g): correct

- *Annulus.* There are more than N^{1−ε₁}/50 > N^{4/5} disjoint annuli and at most N^{4/5} sites that are not fairly good. Four applications of (5.2) move by at most 3M₄+4 ≤ 5M₄ before the last one.
- *E′.* The truncation error is ≤ CN^{1/2}e^{−1.5γ₃M₄}, so |E′−E| ≤ e^{−γ₃M₄}, which is far below the tolerance at scale M ≤ C(log N)^{C₄}.
- *Decay.* k = ⌊𝖶/(4(M+1))⌋ steps stay inside 𝖶/4 ≤ |x| ≤ 4𝖶 and give e^{−γ₃𝖶/10} ≤ e^{−γ₃|x|/20}. The annuli for consecutive N overlap for N ≥ 72.
- *Berezanskii–Schnol.* The proof in 9.2 is complete.
- *Null sets.* The union is over countably many 𝗊.
- *Corollary 2.* 𝐁_N and 𝒵_N are σ-compact. The set 𝐁_N^♭ keeps only those points where the section of 𝐁_N(θ) in I_l is small, so all its sections are small, whether or not I_l meets Ω_𝗊. Hence Fubini applies. At a point (ω,θ) with ω ∈ Ω_𝗊 and (ω,θ) ∉ 𝒵_N, (8.3) shows that ω ∈ 𝐁_N(θ) would imply (ω,θ) ∈ 𝐁_N^♭. This is correct.

### 3.10 Order of the choices: correct

λ₁, λ₂ fix γ₃. C_int fixes ε_a, then ε₁ and C₆. Then ω fixes C₈ and 𝗆(ω). Then δ fixes M₂. In Section 8 the threshold for N depends on 𝗊, δ, λ₁, λ₂, C_int, but not on ω ∈ Ω_𝗊 or θ. Only in 9.1 does it also depend on ω and ψ, which is allowed there. Nothing depends on something that is chosen later.

## 4. (Q5): comparison with the source, and is BK's proof complete?

*Statement.* (Q5) is BK Theorem 5.1 with the constant of Remark 5.2. The only difference is the degree (finding 3). All hypotheses are satisfied in Lemma 7.1.

*BK's proof.* It has four reductions and a count.

- *Steps (1), (2), (3) and the final count are correct.* Two trivial points: in step (3) the balls that cover ∂𝒜 must be enlarged by η(𝒜), which is much smaller than N^{−3/4}. And the number of short difference vectors needs the Diophantine bound for |k| ≤ 4N, not only for |k| ≤ N. One gets it by splitting [−2N,2N] into blocks, and here ω ∈ DC(c) anyway.
- *Step (4)* (no four different lattice points with p₂−p₁ = p₄−p₃) is only a sketch in BK: "cannot change direction by more that π/8".
- *The appendix gives a complete proof of step (4).* I checked: no side is vertical, so the leftmost vertex a and the rightmost vertex d are unique and opposite. The path a–b–d is concave, so the chord q₁q₂ passes at or below b. The set 𝒪 above Θ₊ is convex and contains with a point all points above it. Hence b ∈ 𝒪, a contradiction. The argument needs no condition on slopes and covers degenerate parallelograms. The case "both functions concave" is reduced to this one by θ₂ → 1−θ₂, as BK say in step (2).

So (Q5) is proved by BK together with the appendix.

## 5. A self-contained proof of the count in Lemma 7.1

This replaces (Q5) by an elementary argument for sets given by one polynomial inequality.

**Proposition.** Let 0 < c ≤ 1, 0 ≤ δ₀ ≤ 1 and ‖kω‖\_𝕋 ≥ c|k|^{−1−δ₀} for all k ≠ 0. Let L ≥ 1 be an integer, x ∈ Z², θ ∈ R², and p(n) = ({θ₁+n₁ω},{θ₂+n₂ω}). Let Q be a real polynomial of degree ≤ D, D ≥ 1, and 𝒜 = {p ∈ [0,1]² : Q(p) ≥ 0}. If every segment in 𝒜 is shorter than η := min_{1≤|k|≤2L}‖kω‖_𝕋, then

  #{n ∈ Q_L(x) : p(n) ∈ 𝒜} ≤ C D³c^{−3}L^{3/4+3δ₀}, C absolute.

**Proof.** Call the points p(n), n ∈ Q_L(x), lattice points. For L ≤ 6 the claim is trivial; let L ≥ 7.

(0) *Separation.* If n₁ ≠ n₁′, the first coordinates of p(n) and p(n′) differ by at least η; the same holds for the second coordinates. By Dirichlet η ≤ 1/(2L+1).

(1) *Pieces.* Q(θ₁,·) is not ≡ 0 for any θ₁ ∈ [0,1]; otherwise 𝒜 would contain a vertical segment of length 1. So every vertical section of 𝒜 consists of at most D+1 segments, each shorter than η, and each contains at most one lattice point. Let q be the product of the different irreducible factors of Q (over R) that depend on θ₂. The other factors have no zeros in [0,1]; if q = 1, then 𝒜 = ∅. Call θ₁ exceptional if it is 0 or 1, or a zero of one of the following polynomials in θ₁, none of which is ≡ 0:

- the leading coefficient and the discriminant of q with respect to θ₂;
- q̃(·,0) and q̃(·,1), where q̃ is q without the factors θ₂ and θ₂−1;
- for each factor q_i of q of degree ≥ 2 that has a real branch over some interval: the resultant in θ₂ of q_i and F_i = ∂₂²q_i(∂₁q_i)²−2∂₁∂₂q_i∂₁q_i∂₂q_i+∂₁²q_i(∂₂q_i)².

The last one is not ≡ 0: a branch g of q_i satisfies g″ = −F_i/(∂₂q_i)³. If the resultant were ≡ 0, then q_i would divide F_i, all real branches of q_i would be affine, and q_i would have degree 1. The degrees of all these polynomials add up to ≤ CD². So there are ≤ CD² exceptional values, and over them ≤ CD³ lattice points. Over each interval J between neighbouring exceptional values, 𝒜 is a union of ≤ D+1 pieces {θ₁ ∈ J, Θ₋ ≤ θ₂ ≤ Θ₊}, where each of Θ₋, Θ₊ is affine, strictly convex or strictly concave. In total there are ≤ CD³ pieces.

(2) *Easy pieces.* If Θ₊ is concave and Θ₋ convex (affine functions count as both), the piece is convex. A segment between two lattice points of it would lie in 𝒜 and have length ≥ η. So it contains at most one lattice point. If Θ₊ is convex and Θ₋ concave, there is an affine function between them (sandwich theorem). Its graph lies in 𝒜, so |J| ≤ η. Two lattice points of the piece would have abscissae at distance ≥ η in the open interval J, so again there is at most one. The case that both are concave is reduced to the case that both are convex by θ₂ → 1−θ₂.

(3) *Both convex.* By the argument of the appendix the piece P contains no four different lattice points with p₂−p₁ = p₄−p₃. So for each v ≠ 0 at most two lattice points p ∈ P have a lattice point p+v ∈ P: two such points differ by ±v, and three points cannot pairwise differ by ±v.

(4) *Covering.* Let r = L^{−3/4}. The graph of Θ₋ has length ≤ 3. Take a maximal r/2-separated set on it; it has ≤ 6/r+1 points. A lattice point of P lies less than η ≤ r/2 above the graph, so the discs of radius r around these points cover all lattice points of P. Each point lies in at most 25 of the discs.

(5) *Count.* Since 2r < 1/2, a difference vector v of two lattice points with |v| ≤ 2r is determined by j = n−n′ ∈ Q_{2L}(0), with ‖j_iω‖_𝕋 ≤ 2r. There are ≤ Cc^{−1}L^{1/4+δ₀} such values of j_i, so ≤ Cc^{−2}L^{1/2+2δ₀} such v. By (3), at most 50 times as many discs contain two or more lattice points of P. Each disc contains at most 2r/η+1 ≤ Cc^{−1}L^{1/4+δ₀} of them, because P has at most one lattice point on each vertical line. All other discs contain at most one. Together this gives ≤ Cc^{−3}L^{3/4+3δ₀} lattice points in P. Sum over the ≤ CD³ pieces. ∎

*Use in Lemma 7.1.* With D ≤ CM⁴ and δ₀ = 0.01 the number of n ∈ Q_L(x) with pattern W that are not fairly M-good is ≤ CM^{12}L^{0.78}. So ε_a = 1/(50(13+C_int)) is a possible choice. The four translates are not needed.

## 6. Second derivation of the critical steps

**A. Lemma 6.2 with sites instead of the spectral subspace.** Fix s₀. Let 𝖡 be the set of sites of S that are not weakly M₀-good for (H(s₀),𝖤(s₀)), so |𝖡| ≤ 𝔪, and 𝖦 = S∖𝖡.

1. For w supported in 𝖦, sum the squares of (6.1) over 𝖦. This gives ‖T(s₀)w‖ ≥ η‖w‖ with η = e^{−γ₃M₀}. So the block A_{𝖦𝖦}(s₀) is ≥ η², and ‖A_{𝖦𝖦}(s)^{−1}‖ ≤ 2η^{−2} for |s−s₀| < r = η²/(4C_A).
2. The Schur complement 𝖲 on 𝖡 has size ≤ 𝔪 and norm ≤ Cη^{−2}, so |det 𝖲| ≤ e^{C𝔪M₀} on D(s₀,r).
3. At the point s₁ of (W2), |det 𝖲(s₁)| ≥ e^{−2M̃𝔪}. Lemma 6.1 gives |det 𝖲| ≥ e^{−CK𝔪M̃} outside a set of measure 2re^{−K}.
4. The block formula gives ‖A^{−1}‖ ≤ (1+2Cη^{−2})²‖𝖲^{−1}‖+2η^{−2} ≤ e^{CK𝔪M̃}.

This is the same conclusion, with no spectral subspace and no count of its dimension.

**B. (D2) from a published lemma.** BK Proposition 10.1 (quoted there from Bourgain's work) can be applied to A = T^⊤T on S = Q_L(y) with δ₁ = 2, δ₂ = 1, D₀ = L^{4/5}+1, B₁ = C, B₂ = 2e^{2γ₃M₀}, B₃ = e^{2M̃}, ϰ = e^{−2L^{0.9}}.

- Its condition (2) follows from (7.2)\_{M₀} and item A1, its condition (3) from (7.1)_{M̃} on the four unit intervals of [−2,2].
- It gives ‖(H(s)−𝖤(s))u‖ ≥ e^{−L^{0.9}}‖u‖ outside a set of measure ≤ exp(−cL^{0.1}/M̃) ≤ exp(−cL^{0.06}).
- Summed over 9N³ squares this is ≤ e^{−N^σ}, because 0.06c₃ = 0.0058 > σ = 0.0032.

The same works in Proposition 8.1, where the branch E(ω₀+s/𝖶) is holomorphic for |s| < 8. So (D2) follows from the literature without Lemmas 6.1 and 6.2.

**C. Why the freezing in Proposition 8.1 is legitimate.** Step 2 only uses the following. Let (V⁰(·,s),E⁰), s ∈ I, be a family with (F1) the count (7.2) at scale M₀ for every s, and (F2) the small exceptional set (7.1) at scale M̃. Let (V(·,s),𝖤(s)) be a second family, holomorphic and bounded near I, real on I, that differs from the first by at most ¼e^{−γ_{M̃}M̃−M̃^b} (and the same at M₀). Then (5.1) transfers (F1) and (F2) to the second family with "weakly good", and Lemmas 6.2–6.4 give "x is M-good" for the second family outside measure e^{−M^σ}. Nothing at scale M is ever transferred from the first family to the second. So it does not matter that e^{−γ_MM} is much smaller than 1/𝖶. This is why the argument works for every positive rate. BK assume a rate γ > 10 in their Sections 8 and 9.

**D. A model case without hopping.** Let H = V only, and let E(ω) = V(m;ω), |m| ≤ N, be a "branch". For n near x = 𝖶e put F(s) = V(n;ω₀+s/𝖶)−E(ω₀+s/𝖶). Up to C(M+N)/𝖶 in every C^J norm on [−1,1], F is

  F⁰(s) = 2λ₁cos2π(α₁+se₁)+2λ₂cos2π(α₂+se₂)−E(ω₀).

F⁰ ≡ 0 is possible only if λ₁ = λ₂, |e₁| = |e₂| and E(ω₀) = 0. If this case is excluded (λ₁ ≠ λ₂, or |E(ω₀)| ≥ δ/2), compactness gives J and c > 0 with max_{j≤J}|∂^jF⁰| ≥ c on [−1,1]. The same holds for F with c/2, so |{s : |F(s)| ≤ ε}| ≤ Cε^{1/J} for *every* ε > 0, also for ε much smaller than 1/𝖶. So in the model the freezing error is harmless for the same reason as in C, and the exclusion of E ≈ 0 for λ₁ = λ₂ appears exactly where the theorem has it.

## 7. Attempts to break the theorem

I found no counterexample to the theorem or to a lemma.

- **λ → 1.** Only the constants get worse (γ₃ = (log λ_min)/200 → 0). Every estimate holds for each fixed rate > 0.
- **E near 0, λ₁ = λ₂.** For θ₂ = θ₁+1/2 or θ₁+θ₂ = 1/2 and U = 0 there is a bounded solution at E = 0 that lives on a whole diagonal or antidiagonal. By (5.2) no site on it is weakly M-good for large M, so (7.1) and (7.2) are false at E = 0, and the exclusion is needed for this method. With U = u on the diagonal the solution of Remark (2) sits at E = u, and conclusion (b) fails at this energy. So a statement about every θ and all such U needs sup|U| < δ. (1.1) forces sup|U| ≤ δ/e.
- **λ₂ close to λ₁.** For θ₂ = θ₁+1/2 the potentials almost cancel on the diagonal, so one cannot expect a threshold for all energies that is uniform as λ₂ → λ₁. The theorem does not claim one: 𝗆 depends on λ₁ and λ₂.
- **Gaps and gap edges of Σ₁+Σ₂.** All statements of my part are uniform in E. In the proof of Proposition 5.1 a bad non-resonant t forces E to be within e^{−M^b/2} of a sum of two eigenvalues. So at energies in a gap, farther than this from Σ₁+Σ₂, only the small set of resonant t can be bad.
- **θ₂ = θ₁, θ = (0,0).** Symmetry only creates multiplicities 2 and 8 in the count.
- **Phases with singular continuous one-particle spectrum.** Such phases are resonant: ‖2θ₁+kω‖_𝕋 ≤ |k|^{−2} for infinitely many k. For fixed θ₁ this holds only for a null set of ω (Borel–Cantelli), so there is no conflict with "every θ, a.e. ω".
- **Large partial quotients.** They enter only through c in DC(c), polynomially in the count.
- **U without decay off the diagonal.** The proof uses only the number of patterns and sup|U|.
- **The project's own delocalization theorems (sheets P412, P413).** For λ₁ = λ₂, θ₂ = θ₁+1/2, a.e. θ₁ and U = u on the diagonal, with arbitrarily small u outside a countable set, the moments of order p > 1 are unbounded in every energy window around E = u. This does not contradict Theorem 1: the theorem is about spectral localization, and E = u always lies in the excluded set |E| < δ. The theorem there on absolutely continuous spectrum needs large u (|u| > 4+2λ in its normalisation).

## 8. Numerical checks (not proof)

Scripts and outputs are in `checks/audit-2`. The realistic rate 0.4·log λ_min is used where goodness is tested, because γ₃ is invisible at small scales. ω is the golden mean unless stated.

| test | result |
|---|---|
| exponents and constants of Sections 6–8, fractions and 40-digit arithmetic | all inequalities hold |
| appendix: 60 104 random parallelograms, exact rationals | no violation |
| Lemma 6.3, squares and good radii: 20 000 random configurations, integers | all assertions hold |
| Lemma 6.1: 3000 functions with random or clustered zeros | never violated |
| Lemma 6.2, d ≤ number of bad sites: 23 cases with d from 0 to 9 | holds in all cases |
| (7.1), fraction of bad t, λ = (2,2), \|E\| ≥ 0.5, u = 0 and 0.05 | at most 0.145, 0.055, 0.005 for M = 5, 10, 20 |
| the same, λ = (2,3), all E including 0 | at most 0.150, 0.085, 0.003 |
| the same, λ = (2,2), on the line θ₂ = θ₁+1/2, e = (1,1) | 1.000 for all M at E = 0, u = 0 and at E = u = 0.05: the energies that the theorem has to exclude |
| (7.2), U = 0: resonant sums in Q_L, L = 50 to 400, window ≤ 1/(10L²) | λ₁ = λ₂, opposite phases, E = 0: exactly 2L+1. In all cases with \|E\| ≥ 0.05: at most 8, for θ = (0,0) at most 24; with the window L^{−3} at most 6 and 16 |
| sites in Q₆₀ that are not M-good, M = 12, energy with the most resonant sums among \|E\| ≥ 0.5; u = 0 and u = 0.001 give the same numbers | λ = (4,4): 93 for opposite phases (against 1101 at E = 0, u = 0), 162 for θ₁ = θ₂, 336 for θ = (0,0); λ = (4,5): 125, 122, 228. This is more than 60^{4/5} ≈ 26: at M = 12 the window e^{−γM} ≈ 10⁻³ is too wide to test (7.2) itself. The row only shows the contrast to E = 0 |
| Proposition 8.1, λ = (2,2), 𝖶 = 10⁴, u = 0.02, three ω₀, four x, branches of Q₃(0); 784 sample points per case | bad fraction at most 0.053, 0.039, 0.015 for M = 5, 10, 16; the numbers of bad points on the true curve and on the frozen one differ by at most 4 |
| Proposition 4.1 (not my part): largest mass d𝒩₁(X) over μ and β for ε = 10⁻², 3·10⁻³, 10⁻³, with dist(E−s,Σ₂) ≤ 2·10⁻³ | λ = (2,2): 1, 1, 1 at E = 0 and 0.221, 0.150, 0.075 at E = 0.5; λ = (2,2.5), E = 0: 0.416, 0.234, 0.138 |
| eigenvectors in a box of radius 25, λ = 1.5 and 2 | for two phases without symmetry the median rate is about log λ_min, with and without u = 0.02; for θ = (0,0) it is smaller (0.07 to 0.21), as eigenvectors then have several symmetric centres and the box is small, so this case says nothing about the theorem |

An earlier version of the test for Lemma 6.2 had d = 0 in all 24 cases and said nothing about the dimension; it was replaced by the test in the table.

## 9. What part of the quoted question is answered

BK ask for the quasi-periodic analogue of "one particle localized at λ ⇒ two particles localized for small U, with smallness depending on λ".

**Answered** (given Sections 1–5):

- the almost Mathieu potential, for *every* λ > 1, that is, in the whole regime of one-particle localization (BK's theorems need λ large);
- every finite-range and every low-complexity U with sup|U| ≤ ε₀(ω,λ₁,λ₂,C_int,δ); for every θ and a.e. such ω, and also for a.e. such ω and a.e. θ;
- different couplings λ₁ ≠ λ₂: all energies;
- equal couplings, including two particles in the same potential (θ₁ = θ₂): all energies |E| ≥ δ;
- localization in the spectral sense: pure point spectrum and exponential decay with rate c = (log λ_min)/4000.

**Not answered:**

- energies near 0 for equal couplings, also for a.e. phase;
- general analytic v;
- every Diophantine ω; ε₀ explicit in ω. The ε₀ of the proof is astronomically small: Lemma 6.3 already needs N > 74^{960};
- dynamical localization, two frequencies, more than two particles.

So "PARTIAL-CLAIM" in Section 0 of the object is the right label, and Section 11 describes the open cases correctly (apart from findings 1 and 6).

## 10. Earlier or simultaneous results

I searched arXiv (API), zbMATH Open, Crossref, Semantic Scholar (26 papers that cite BK), Hexagon (all works in math.SP, math-ph and math.DS, by title and abstract) and the web on 30 December 2026. **I found no earlier or simultaneous theorem on localization of two interacting quasi-periodic particles at fixed supercritical coupling and small U.** Related work:

- V. Chulaevsky, J. Spectr. Theory 14 (2024) 891–931, doi 10.4171/JST/491 (introduction and Theorem 2.1 read): localization for interacting fermions, εΔ+U+V with ε < ε_*, for special discontinuous potentials with infinitely many parameters and for most values of these parameters. This is strong disorder; no overlap.
- V. Chulaevsky, arXiv:1402.6869v1 (27 February 2014; introduction read): the same regime, coupling g ≥ g₀. J. Spectr. Theory 16 (2026) 1109–1142, doi 10.4171/JST/600 (introduction read): inverse problem, small kinetic energy, limit-periodic potentials.
- W. Liu, arXiv:2007.00578v1 (1 July 2020), Theorems 2.4 and 3.24: Green's function estimates with low-complexity perturbations, for λ > λ₀, that is, large coupling.
- V. Mastropietro, arXiv:2102.07822v1 (abstract read): many fermions, a different question.
- For general v, recent one-particle preprints may help with the open case: hexagon:2612.02384v1 (Cao, Shi, Zhang, 15 December 2026, Theorem 1.1) and hexagon:2612.05306 (Shi, 21 December 2026, abstract and introduction read).

## 11. Limits of this audit

- The check was made by hand, not in a proof assistant.
- The proof in Section 5, the derivations in Section 6 and the repair in finding 1 are new text. Only I have checked them.
- Proposition 5.1 and Lemma 5.2 were taken as given for the verdict. (Q1)–(Q4) were compared as statements; I did not check their proofs.
- I did not open the paper of Bourgain, Goldstein and Schlag or Bourgain's book. They matter only for the credit in finding 7 and for item B of Section 6, not for the proof under review.
- The numerical tests use small scales and a realistic rate. They illustrate the mechanism, not the asymptotic statements.
