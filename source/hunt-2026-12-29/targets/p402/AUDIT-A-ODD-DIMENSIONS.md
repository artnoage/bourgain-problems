*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is the first version of `NOTE-ODD-DIMENSIONS.md`; the findings F1 to F4 are carried out there. sha256 of the original report: 9369dba2147b2cc99325d6134235482449e6229a984d4728626fa2793cf20f17.*

# Audit A of `NOTE-ODD-DIMENSIONS.md`: Sections 2, 3, 6 and the quoted results (Q1)(a),(b), (Q3), (Q5)

30 December 2026.
Object: the first version of `NOTE-ODD-DIMENSIONS.md`, 74973 bytes, sha256 `eefa661450b6…5a8b4e` (checked).
I did not look for or read any other report on this text.

## 1. Verdict

**The part as a whole: VALID WITH MINOR FIXES.**
I re-derived every proof of my part and found no gap and no wrong estimate. One definition must be corrected (F1: for circles, "conformal" must read "Möbius"). No proof changes. The other findings concern wording.

| Item | Verdict |
|---|---|
| (Q1)(a),(b): coding, quoted from ALLDIM | VALID |
| (Q3): He–de Saxcé, Theorem 2.3, and its use in §3.2 | VALID |
| (Q5): He, Lemma 10, Theorem 13, Lemma 30, and their use | VALID |
| Lemma 2.1 | VALID |
| Lemma 2.2 | VALID |
| Proposition 2.3 and the remark after it | VALID |
| (A1), (A2), (A3), (A4) | VALID |
| §3.2 (first scale), (3.2) | VALID |
| Lemma 3.2 | VALID |
| Lemma 3.3 | VALID |
| Proposition 3.1 | VALID WITH MINOR FIXES (wording: F2, F3) |
| Lemma 6.1 | VALID |
| Lemma 6.2 | VALID |
| Lemma 6.3 | VALID |
| Lemma 6.4 | VALID |
| Theorem G | VALID WITH MINOR FIXES (F1) |

My part contains no corollaries; Corollaries 1–3 belong to the other referee.

## 2. Findings

**F1. Definition of β_S^\* (§0, "Notation"; used in Theorem G and Corollary 2(i)). Minor.**
The text puts β_S^\*(Λ)=β_p^\*(φΛ) with "φ:S→S^p conformal" and says that this is well defined by Lemma 6.1. For p ≥ 2 this is right, because conformal diffeomorphisms of round p-spheres are Möbius. For p=1 every diffeomorphism between circles is conformal, and Lemma 6.1 covers only Möbius maps. So for p=1 the sentence is stronger than what is proved.
*Corrected text:* "β_S^\*(Λ):=β_p^\*(φΛ), where φ:S→S^p is the restriction of a Möbius map of S^d that maps S onto S^p. Two such φ differ by a Möbius map of S^p, so by Lemma 6.1 the number is well defined."
The proof of Theorem G uses only such φ. Corollary 2(ii) replaces a circle by a 2-sphere, so it is not affected. In Remark 2 the identification of S with ∂H² comes from an isometry H_S→H², so it is Möbius.

**F2. End of the proof of Proposition 3.1. Wording.**
"If 4^j<16/c_n², then …" reads like a case distinction whose other case is missing. The inequality always holds, because 2^j<4/c_n was just shown.
*Corrected text:* "Since 2^j<4/c_n, we have 4^j<16/c_n², so t₍₀₎^{4^j} ≥ …".

**F3. Proposition 3.1, choice of 𝒢. Wording.**
§3.2 uses C₀^{-1} ≤ ‖g‖ ≤ C₀ for all g∈𝒢, but the statement says only "a Borel set with θ(𝒢) ≥ ϱ^{ε₄}".
*Corrected text:* "and let 𝒢 be a Borel subset of this set with θ(𝒢) ≥ ϱ^{ε₄}". (A larger 𝒢 may be cut down to this set: θ(𝒢) does not change, and ⟨𝒢^{-1}𝒢⟩_s becomes smaller.)

**F4. Cosmetic.**
- Proposition 2.3 uses ALLDIM, Lemma 2(ii), which is quoted for "τ small (depending on Γ and k)", but τ₀(Γ,ε_b) contains no k. This is correct, because (ii) needs only |p̂_b−p_b| ≤ C₁²τ to be small, which depends on Γ alone. One clause should say so.
- (Q1)(b) uses W_{AB} without defining it; it is the weight in ALLDIM (2.3).
- Lemma 6.1: take the Lipschitz constant L ≥ 1, because the FUP is stated for C₁ ≥ 1.
- Lemma 6.3: say M∈N. In §§2 and 5 the letter M means τ^{-1/4}.
- Lemma 3.3(b): f(t₀)=ct₀ holds exactly, so |c|t₀² ≤ 4h; the bound 10h in the text is also true.
- Theorem G, Step 2: ρ ≥ 1/2 is not needed.

## 3. Answers to the special questions

| Question | Answer |
|---|---|
| (a) Lemma 2.2, rank argument | Correct. The dimension count dim N=d−p<n=dim 𝖪 is exactly 2p ≥ d. Without 2p ≥ d the lemma is false (linked spheres). |
| dim Σ₁+dim Σ₂ ≤ d−1 | Correct. The differences 𝐯(x)−𝐯(x₀), x∈Σ₁, span dim Σ₁+1 dimensions, 𝐯(Σ₂) spans dim Σ₂+2, and the two spaces are 𝔅-orthogonal in R^{d+2}. |
| Compactness and Łojasiewicz argument in §2 | This version has none in §2. Łojasiewicz is used only in (A4), and there correctly. |
| Which tuples may be degenerate? | All of them, including tuples with coinciding entries. They have V_x=0 or V_q=0, and Lemma 2.1(ii) counts them, because it is applied to the i-th point for given previous points. |
| Constants in Proposition 2.3 | C and τ₀ depend on Γ (τ₀ also on ε_b), but not on a, s, r. κ₁ depends only on d and η. The only hypothesis is δ ≥ ⌈d/2⌉−1+η; Zariski density is not used. |
| (b) Hypotheses of He–de Saxcé | All satisfied, see §4. |
| Smallest algebra; number of steps | n is the smallest dimension for which 𝒫(n) holds. There are at most d² candidates and no iteration. The scale is then improved j ≤ log₂(4/c_n) times. All numbers depend only on d,κ,ε₀. |
| Lemma 3.2 (Skof) | Correct, constant 3. |
| Proposition 3.1 for all rotational parts | True, also if all matrices are scalar, have the same rotational part, or have rotational parts in a finite group (see §6). |
| (c) Lower bound 0 in Lemma 6.2 | Correct (integration by parts n+1 times, then Schur's test). |
| Neighbourhood Λ(C₁h^ρ), loss h^{-ε₁} | Step 1 needs ρ ≥ 1/2 (r²/h bounded) and loses h^{-(1−ρ)(d−p)} ≤ h^{-ε₁/2}. Step 2 loses nothing, because its test functions have width h. |
| Λ of positive measure in S | Consistent: β_S^\*=0 and β_d^\*=(d−p)/2 (see §7). |
| Definition of the exponent | The same as [DZ, Definition 1.1], except that [DZ] has β>0 and Λ=Λ_Γ. (Q8) is used only with positive exponents. |

*General points.* No constant is used before it is chosen, and none depends on something it must not depend on. The only sentence stronger than what is proved is F1. The only smallness assumption that should be stated more precisely is the first item of F4.

## 4. Quoted results

**(Q3)** is an exact quotation of arXiv:1806.06375v3, Theorem 2.3. U is chosen before ε₀,κ. Condition (i) asks for *one* Jordan–Hölder sequence. Condition (ii) concerns the identity components of the stabilisers of subspaces that are not submodules. ⟨A,X⟩_s contains no inverses. Use in §3.2, with G_E=(E^×)^∘ and V=E:

| Hypothesis | Check |
|---|---|
| G connected Lie group, V normed G-module | G_E is the identity component of an open subset of E and acts by left multiplication; operator norm |
| U, s, ε and "δ small" uniform in E | by (A1) there are finitely many pairs (G_E,E) up to conjugation by O(d), which preserves ‖·‖ |
| A ⊂ U, X ⊂ B(0,1) | ‖y_g−I‖ ≤ r_U/4+C₂ϱ^{c_n} ≤ r_U; r_U<½ gives y_g∈G_E; ‖½I‖=½ |
| (i) | every simple quotient of E is isomorphic to a submodule of R^d, on which g acts as ‖g‖ times an isometry; so the covering number is ≥ c times that of the norms, hence ≥ cϱ^{2ε₄}ρ^{-κ}, and 2ε₄ ≤ ε(n)c_n/4 |
| (ii), for *every* W that is not a left ideal | (Stab W)^∘ ⊂ F={x∈E: xW ⊂ W}, a proper subalgebra with I∈F; minimality of n excludes proper \*-subalgebras at distance ½ϱ^{c_{n−1}}; (A4) extends this to all such F at distance c′ϱ^{ε(n)c_n/4}, which is much larger than ϱ^{ε(n)c_n} |
| (iii) | a proper left ideal contains no invertible element, so dist(½I,W) ≥ ½ |

**(Q5)** quotes arXiv:1611.09639v2, Lemma 10, Theorem 13 and Lemma 30(i)–(iii) exactly, including the hypothesis I∈𝒮 in (ii). Theorem 13 is used in (A4) on the analytic manifold E^m×Gr(l,E) with a compact set. Lemma 30 is used in §4, where I∈𝒮.

**(Q1)(a),(b)** agree with ALLDIM, Lemma 1 and (2.3)–(2.5). ALLDIM assumes d ≥ 3 in its §§2–5 but uses this only in its §4, so the statement "for all d ≥ 2" is right. I also re-derived the content. In the half space γ(o) has height ≍ λ_γ and lies over B(p_γ,λ_γ), so discreteness gives bounded overlap of the balls B(p_γ,C′r), and Ahlfors regularity gives the counting bound. Further w_γ(z)=ψ_γ(γz)(λ_γ|z−q_γ|^{-2})^δ, and Σ_bω_{a,a′}(b) ≤ C₁³r^δ gives |θ_{a,a′}| ≤ 1.

## 5. Section 2, line by line

**Lemma 2.1.** *Case 1:* |x−x₀|²=ℓ₀(l)+O(ϵ) puts E into B(x₀,Cϵ^{1/8}), and δ ≥ η because p ≥ 1. *Case 2:* 𝔅(Dh,𝐯(x₀))=0=𝔅(𝐯(x₀),𝐯(x₀)) puts Dh and 𝐯(x₀) within Cϵ^{3/4} of ker ℓ₀. The last coordinate removes one more dimension, so dim L₂ ≤ p−1. The bound (r/w)^{p−1}w^δ=r^δ(w/r)^{δ−p+1} with w/r=Cϵ^{1/4} gives ϵ^{η/4}. If dim L ≤ 1, Case 2 does not occur. (ii) follows from bounded overlap. C does not depend on L.

**Lemma 2.2.** Correct; C depends only on d and R. A second proof is in §8.2.

**Proposition 2.3.**
- Σ_{a′}Θ(a′) ≤ τ^{2δ}#𝒯 holds because θ({b}) ≤ τ^δ.
- First use of Hölder: −3(n+1)+2n=−(n+3). Second use: −n(n+3)+(n−1)(n+2)=−(2n+2). Both agree with the text.
- (2.3) follows for all i,j; for i=0 or j=0 it is trivial.
- V_x ≤ Cρ^{1/2} forces one factor ≤ Cρ^{1/(2n)}, and dim L_i ≤ i ≤ p+1, so Lemma 2.1(ii) applies and gives ρ^{η/(16n)}.
- So c₅=η/(16n²(n+1)). The exceptional sets are summed over dyadic ρ. (2ρ)^{c₅/4} ≤ ρ^{c₅/8} needs ρ ≤ 1/4, which is why τ₀ depends on ε_b.

## 6. Section 3, line by line

**(A1)–(A3).** Correct. The commutant K satisfies K^T=K, and xx^T is scalar for x∈K, so K acts by multiples of isometries.

**(A4).** Correct. The zeros of φ are the pairs (g,F) with F a subalgebra, I∈F and g_i∈F∩(CO(d)∪{0}). For conformal g′ we have g′^T=‖g′‖²g′^{-1}, a polynomial in g′. So the algebra generated by I and the g_i′ is a \*-algebra. This is the point where conformality is essential.

**§3.2.** The constants are chosen in a legitimate order: U and r_U; then for n=D,…,1 successively ε₀(n), then ε(n),s(n), then c_{n−1}; then ε₄. None of them depends on C₀. Passing to a smaller algebra costs the factor c_U in measure and never a power of ϱ.

**Lemma 3.2.** S ≤ (S+3h)/2, so S ≤ 3h.

**Lemma 3.3.** (a) Carathéodory in R^D, D+1 terms. (b) Hahn–Banach for the closed convex symmetric set 𝒦, also if 𝒦 spans a proper subspace. (c) 26t₀² ≤ t₀. The count s′=20(D+1)s³ suffices, and C₈ depends only on d.

**End of the proof.** C₈r_j=(C₈r₀)^{2^j}, 2^jc_n ≥ 2, and the exponent of t₍₀₎^{4^j} is ε₀·4^jc_n²/16<ε₀. Correct.

**Attempts to break Proposition 3.1.**
- *All g scalar, or all with the same rotational part:* 𝒢^{-1}𝒢 consists of scalars, n=1, E=RI, and the statement is Bourgain's theorem in R.
- *Rotational parts in a finite group:* the pigeonhole step makes all g₀^{-1}g close to I. If the group has elements close to I, the algebra which they generate at the scale ϱ^{c_n} is chosen.
- *Spirals g=t·Rot(c log t):* for c of size 1 the algebra is E=C (on R²). For c=ϱ^α the errors are E_t ≈ t log t; they satisfy the Leibniz rule exactly but are not additive, and Lemma 3.3 removes them.
- *Without (3.1) the statement fails:* if 𝒢 is a finite group of signed permutation matrices, ⟨𝒢^{-1}𝒢⟩_s is a fixed finite set.

## 7. Section 6, line by line

**Lemma 6.1.** The unitary conjugation gives exactly χ₁(z,z′)=|m′(z)|^{n/2}|m′(z′)|^{n/2}χ(m(z),m(z′)). Correct.

**Lemma 6.2.** |∇Φ|=|y−y′|/(|x−y||x−y′|) is correct (stereographic projection from x). The L² bound, the bound n/2−δ and the bound β_n^\* ≤ n/2 (test function on a ball of radius c₀h) are correct.

**Lemma 6.3.** The double sum converges if and only if 2M>3p−1.

**Lemma 6.4.** (a), (b), (c) are correct.

**Theorem G, Step 1.** The factor is h^{-(d−p)/2}r^{d−p}=Ch^{(d−p)/2−(1−ρ)(d−p)}. Raising ρ₀ to ρ is allowed, because N_p is monotone in the radius. ρ depends only on ε₁, not on C₁ or χ, as the definition requires.

**Theorem G, Step 2.** For |x″|,|y″|<h the phase error is O(h), so the error term is hN_p(χ^{(1)}). It is removed by k ≥ p/2+|β|+d iterations.

**Special cases.** One point: both sides are +∞. Finitely many (≥ 2) points: d/2=p/2+(d−p)/2. *Positive measure in S:* let x₀≠y₀ be density points of Λ with χ(x₀,y₀)≠0, and f_h(y)=h^{-p/4}φ((y−y₀)/√h)|x₀−y|^{-2i/h} with a bump φ of small support. Then |𝓑_χf_h| ≥ ch^{-p/4} on B(x₀,c√h), and restricting to Λ changes the norms only by o(1). So N_p ≥ c, β_S^\*=0 and β_d^\*=(d−p)/2. For limit sets this equals the general upper bound d/2−δ/2 stated in [DZ] after Definition 1.1.

**Interfaces.** The hypotheses of Proposition 3.1 hold where §4 uses it ((4.6), and g^{-1}g′=g̃(g̃′)^{-1}). Those of Proposition 2.3 hold in §5 (fixed a₀∈S_s, a_{j−1}∈S_τ, ε_b=ε₂=ε₅/2). I did not referee §§4, 5, 7–9 otherwise.

## 8. Second derivations

I consider (2.5) the most critical step. It produces the threshold δ>⌈d/2⌉−1, and the uniformity in Γ depends on it.

**8.1 Second proof of (2.5), without Lemma 2.2.** Notation of the text: #𝒯=κ̃τ^{-3δ}, n=p+1.
1. By (2.6) and (2.2), for (b,b′,a′)∈𝒯: |𝔅(𝐯(p_{a′}),u_{b′})| ≤ Cρ, where u_{b′}=R_{bb′}𝐯(q_{b′})−𝐯(q_b), and R_{bb′}∈[c,C] does not depend on a′.
2. Fix b with ≥ cκ̃τ^{-2δ} pairs (b′,a′). By Hölder there are ≥ cκ̃^{n+1}τ^{-(n+2)δ} tuples (b′;a′₀,…,a′_n) with (b,b′,a′_i)∈𝒯 for all i.
3. By Lemma 2.1(ii) at most Cρ^{η/(16n)}τ^{-(n+1)δ} tuples (a′₀,…,a′_n) have V_x ≤ ρ^{1/2}. So either κ̃^{n+1} ≤ Cρ^{η/(16n)}, and we are done, or there is a tuple (a′₀,…,a′_n) with V_x>ρ^{1/2} for which the set B′ of all b′ with (b,b′,a′_i)∈𝒯 for all i has ≥ cκ̃^{n+1}τ^{-δ} elements.
4. For this tuple and b′∈B′: the map Ψ(ω)=(𝔅(𝐯(p_{a′\_i}),ω))\_i has smallest singular value ≥ cρ^{1/2} and a kernel N of dimension d−p. Since |Ψ(u_{b′})| ≤ Cρ, the vector u_{b′} is within Cρ^{1/2} of N. So 𝐯(q_{b′}) is within Cρ^{1/2} of L=N+R𝐯(q_b), and dim L ≤ d−p+1 ≤ p+1, because 2p ≥ d.
5. By Lemma 2.1(ii), #B′ ≤ Cρ^{η/16}τ^{-δ}. Hence κ̃ ≤ Cρ^{η/(16n(n+1))} in all cases. ∎

This confirms (2.5), even with a slightly better exponent, and shows directly where 2p ≥ d is needed.

**8.2 Second proof of Lemma 2.2.** Let X,Q be the matrices with the rows 𝐯(x_i),𝐯(q_j), G the matrix of 𝔅, and m=XGQ^T=(|x_i−q_j|²). By (2.3), m is a matrix of rank one plus O(ρ), so σ₂(m) ≤ Cρ. Let V_x>0. The space of all c∈R^{n+1} with Q^Tc ⊥ ker(XG) has dimension ≥ (n+1)−(d−p)=2p+2−d ≥ 2, and there |mc| ≥ cV_x|Q^Tc| ≥ cV_xV_q|c|. By the Courant–Fischer theorem σ₂(m) ≥ cV_xV_q. ∎

**8.3 Second proof of Lemma 3.3(b), without duality.** Let F_x=E_x−(x/t₀)E_{t₀}. Then F_{t₀}=0 and F_x+F_y−F_{x+y}∈𝒦. If x ≤ t₀/2, then F_x∈½F_{2x}+½𝒦. If x>t₀/2, then F_x∈−F_{t₀−x}+𝒦 ⊂ −½F_{2(t₀−x)}+(3/2)𝒦. Iterating, F_x∈±2^{-k}F_{x_k}+3𝒦 for every k. As F is bounded and 𝒦 is closed, F_x∈3𝒦. Next, t₀E_{t₀}=D₂(t₀,t₀)+F_{t₀²}∈4𝒦. So for t ≤ t₀²: E_t=(t/t₀²)(t₀E_{t₀})+F_t∈7𝒦 ⊂ 13𝒦. ∎

**8.4 Theorem G at a single scale.** Let ½<ρ<1, r=C₁h^ρ, P_r={|x″| ≤ r, x′∈Λ_p(r)}, 𝛘=χ(x′,y′)ζ(x″)ζ(y″), and W_r=∫_{|y″| ≤ r}(1−|y″|²)^{(p−1)/2}dy″ ≍ r^{d−p}. On P_r×P_r the kernel of 𝓑_𝛘 is (2πh)^{-(d−p)/2}e^{iϑ} times the kernel of 𝓑^p_χ, and ‖(e^{iϑ}−1)χ‖\_{C^{2M}} ≤ Ch^{2ρ−1}. The operator f↦∫_{|y″| ≤ r}f has rank one and norm W_r. So by Lemma 6.3

 ‖1_{P_r}𝓑_𝛘1_{P_r}‖ = (2πh)^{-(d−p)/2}W_rN_p(h;χ,r)+O(h^{-(d−p)/2}W_rh^{2ρ−1}N_p(h;χ^{(1)},r)).

Since Λ(r/2) ⊂ P_r ⊂ Λ(3r), this gives Step 2 again (with error h^{2ρ−1} instead of h, hence with more iterations). For these product amplitudes it also shows that the factor in Step 1 is of the right size, up to the error term.

## 9. Numerical tests (evidence, not proof)

Scripts and outputs are in `checks/odd-dimensions-audit-a`.

| Test | Result |
|---|---|
| Lemma 2.2: solve ρ=0 by least squares from 40 random starts, volumes (rows normalised) ≥ 0.1 | 2p ≥ d, d=2,…,6: the solver always stops at ρ ≥ 2.5·10^{-3}. Control with 2p<d, d=3,…,6: it finds ρ<10^{-15}. With volumes ≥ 0.01 the values are 1.0·10^{-4} and 10^{-15} |
| Lemma 2.2: hill climbing on V_xV_q/ρ, d=2,…,7 | maximum at ρ≈0.6–1, no growth as ρ→0 |
| Proposition 2.3 for three groups generated by inversions: 27 balls in R³ (δ≈1.33>1), 8 balls in R² (δ≈0.91), a Fuchsian group in R² (δ≈0.66) | median of sup_tθ(\|ζ−t\| ≤ ρ): 0.038→0.013, 0.060→0.021, 0.061→0.026 from ρ=0.3 to ρ=0.1. Below ρ=τ^{1/4} (0.21, 0.1, 0.1), where nothing is claimed, the curve becomes flat at the mass of the largest atom |
| Lemma 3.2 as a linear program | supremum 1.95 on the finest grid (bound 3) |
| Lemma 3.3(b) as a linear program, t₀=1/26 | max \|E_t\|/h=2.92 at t=t₀² (bound 13) |
| Lemma 3.3 end to end in M₂(R), errors E_t random, linear, linear+noise, t log t | error/r² ≤ 5.2 for r=10^{-2},10^{-4},10^{-6} |
| Theorem G, Λ=S¹ ⊂ S², h=1/50,…,1/800 | N₂/((2πh)^{-1/2}·2r·N₁)=1.0000 for ρ=1 and 0.8, and 0.998–0.999 for ρ=0.6 |
| Theorem G, Cantor sets of dimension 0.63 and 0.5 in S¹ ⊂ S², sets P_r of §8.4 | the same quotient is between 0.997 and 1.0003 for ρ=1, 0.75, 0.6 and h=1/27, 1/81, 1/243 |
| Theorem G, the same sets and an arc, true neighbourhoods Λ(r), h=1/27,…,1/729 (arc: to 1/243) | N₂/(h^{-1/2}rN₁) is between 0.685 and 0.799 for ρ=1, 0.75 (the sets P_r would give 2/√(2π)=0.798), without trend, while N₁ itself falls from 0.83 to 0.40 for dimension 0.5, ρ=1. The local exponents of N₂ and N₁ differ by 1/2−(1−ρ) up to 0.04 |
| Positive measure: a nowhere dense set K ⊂ S¹ of positive length, h=1/50,…,1/800 | ‖1_K𝓑_χ1_K‖=1.26, 1.33, 1.38, 1.39, 1.40; no decay |
| Author's script `check3.py` | reproduces 0.7984, 0.7977, 0.7979 |

## 10. Not checked

The proofs of the quoted theorems (He–de Saxcé, He, Łojasiewicz, Dyatlov–Zahl, Sullivan); §§4, 5, 7–9 except the interfaces named in §7; novelty.

## 11. Sources opened

- W. He, N. de Saxcé, arXiv:1806.06375v3 (27 January 2021), TeX and PDF: conventions on norms and stabilisers, Theorem 2.3.
- W. He, arXiv:1611.09639v2 (17 October 2017), TeX and PDF: Lemma 10, Theorem 13, Lemma 30.
- S. Dyatlov, J. Zahl, arXiv:1504.06589v3 (11 May 2016), TeX and PDF: Definition 1.1, the remark after it, Theorem 3.
- `NOTE-EVERY-DIMENSION.md` (called ALLDIM) and `NOTE.md` (called P402).
