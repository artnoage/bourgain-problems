*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is version 3 of `ADDENDUM-NLS-RANDOM-POTENTIAL.md`. The findings F1 to F6 are corrected in the published version. sha256 of the original report: a22eb43e98bc923380096dbbea96038e97a6a47e8c6a64fc632d8486da41e633.*

# Audit of `ADDENDUM-NLS-RANDOM-POTENTIAL.md` (random potentials of arbitrary size in the nonlinear Schrödinger equation)

30 December 2026.

**Object.** Version 3 of the addendum, 47,599 bytes, sha256 3122c6a4a58a609483a22c6d3ea6fa6919913c7cc89907b431b4e008314e729c (checked).
**Background.** [B] = `NOTE-NLS-RANDOM-POTENTIAL.md` in the audited version, 111,697 bytes, sha256 3a2e1dc6...7845 (checked, read completely three times). [C] = `NOTE-WAVE-RANDOM-POTENTIAL.md` in version 11, 211,877 bytes, sha256 633eb8f6...f640 (checked; read: Sections 1.4, 6.1, 7 and Appendix A, for Remark 5).
Line numbers below refer to these files.

**Method.** Two complete passes by hand, in which every formula was recomputed, a third reading of the addendum and of [B], and numerical experiments which tried to break the statements (not proof).

---

## 1. Verdicts

**Part as a whole: VALID WITH MINOR FIXES.** The fixes are changes of wording of one line each (Section 2). No numbered statement and no step of a proof has to be changed. The one fix with mathematical content is F1: a sentence of the introduction claims more than Theorem A, and in the additional cases the hypothesis (ND) can really fail.

| Item | Verdict |
|---|---|
| Lemma 1 (identity (2), linear independence, (F), (S)) | VALID |
| Lemma 2 (replacement of Lemma 2.1; Lemma 2.2) | VALID |
| Lemma 3 (potential as a source of parameters) | VALID (F2: one missing convention) |
| Section 4: new Lemma 3.2 and Proposition 3.3 | VALID |
| Section 4: Theorem 2 of [B] with (H1′), including Lemma 4.4(a),(b) and (d) | VALID |
| Section 4: changes in Sections 5, 6, 7 of [B] | VALID (F5: two clarifications) |
| **Theorem A**, with Theorem 1 and Corollaries 1 and 2 of [B] for the potentials (1) | VALID |
| Lemma 4 (harmonic potential) | VALID |
| Lemma 5 (regularised determinant) | VALID (F3: one missing word) |
| **Proposition 4** | VALID |
| **Theorem B (a)** | VALID |
| **Theorem B (b)** (Corollary 1 and Corollary 2(b) of [B] for almost every v) | VALID (F4: notation) |
| Remarks 1, 2, 3, 4 | VALID |
| Remark 5 (wave equation) | VALID, given Theorem 1, Appendix A and the corollaries of [C], whose own proofs are not part of this audit |
| Remark 6 (sources) | VALID (Theorem 1.2.3(ii) of the dissertation compared) |

There is no GAP and nothing INVALID. The list of changes in Section 4 of the addendum is right, and it is complete up to the two trivial clarifications in F5.

---

## 2. Findings

**F1 (introduction, line 5: "or if V_1 is symmetric"). Minor; wording, but with mathematical content.**
The introduction says: "If all the coefficients of cos kx, k≥1, are random, or if V_1 is symmetric, we get the same estimate of the probability as in [B] (Theorem A)." Theorem A proves this for symmetric V_1 only if in addition κ_i'=0 for all i (case (S)). If V_1 is symmetric and some, but not all, κ_i' are positive, neither (F) nor (S) applies, and **(ND) can fail, even for V_1=0**.

*Example.* Let n be odd with r factorisations n=ab, 1≤a<b (a, b are odd). Let V_1=0, κ_1'≥nπ²/16, and let the number m of the i with κ_i'>0 be smaller than r. The simplest case is n=15=1·15=3·5 with only κ_1'>0, κ_1'≥15π²/16. The point v=0, v_1'=-nπ²/16 belongs to 𝒱, and there V_v=(nπ²/8)cos x.
- By Remark 2 every factorisation gives an element of the kernel of 1+E(V) on ℓ^∞.
- The corresponding functions Φ(x,x) are combinations of sin(½aπ cos x) and sin(½bπ cos x) with coefficients ±1, with different a, b for different factorisations. So they are linearly independent, and the kernel has dimension ≥r.
- 1+E(V)^T has index 0 on ℓ¹ and its adjoint is 1+E(V), so its kernel in ℓ¹ also has dimension ≥r.
- The m<r further conditions ∫cos((2i-1)x)h dx=0 (κ_i'>0) leave some c≠0 in this kernel. This c violates (ND).

Numerically: for n=15, 45, 105 (r=2, 3, 4) the singular values of c↦((1+E^T)c,(B'^Tc)_{i≤m}) show exactly r-m zeros (about 1e-11 or smaller, the next one ≥0.018), for all m≤r.

Theorem A itself is stated correctly, and Theorem B covers these cases.
*Corrected text:* "If all the coefficients of cos kx, k≥1, are random, or if only the even ones are random and V_1 is symmetric, we get the same estimate of the probability as in [B] (Theorem A). In general, for instance if only the even coefficients are random and V_1 is not symmetric, we get the results for almost every potential, but no rate for the probability (Theorem B in Section 5)."
Optional: add the example to Remark 2. It shows that finitely many random odd coefficients do not suffice for (ND), not even for V_1=0.

**F2 (Lemma 3, proof, "Choice of e, e'", line 96). Minor.** ε_j is given only for j≤N, but ε''\_j and e_i=ε_i are used for all indices >J_\*.
*Corrected text:* "Put ε_j=0 for j>N. Let ε''\_j=ε_j for j>J_\* …". Then e_i=0 for i>N, and e,e'∈ℝ^N because N≥J_\*.

**F3 (Lemma 5, line 194). Minor.** In the third assertion "For every V_0∈L^∞(0,π)" should read "For every *real valued* V_0∈L^∞(0,π)". The proof uses real simple eigenvalues at s⁰, and E(V) is defined for real V only. The lemma is applied only to real V_0.

**F4 (Theorem B(b), proof, line 224). Minor.** The set 𝒢(A_i) depends on η and belongs to a changed nonlinearity.
*Corrected text:* "almost every v∈𝒲_η belongs, for all sufficiently large i, to the set 𝒢 of part (a) for this η, for μ=A_i=i^{-200} and for g̃(s)=Σ_pA_i^{p-2}g_ps^p in place of g (Section 7 of [B]; the coefficients of g̃ are bounded by 1, so C_η is the same for all i)."

**F5 (Section 4, "Sections 6 and 7", line 136). Minor.** Two trivial points are not mentioned.
*Add:* "(6.1) follows from |U_aj|≤ū_aj in the proof of Lemma 2, which holds for V as well. In Sections 6.1, 6.4 and 7 of [B] (v_1,…,v_N) stands for all the parameters v_i, v_i', i≤N."

**F6 (optional, cosmetic).**
- Line 132: V_v, V_{v*} are V_v^{(N)}, V_{v*}^{(N)}.
- Lemma 4(b), distance h/(G√ν), line 178: if S(y_t)=ν and S(y_h)=ν-h, then y_t-y_h=h/(G²(y_t+y_h))≤h/(G²y_t)=h/(G√ν).
- Lemma 4(a), line 174: ν≤2ν_j is what gives ψ'²+k²ψ²≥½ℰ(L).

---

## 3. Points that needed special care

### (a) Lemma 1
- f²(gχ)'-2ff'gχ = fχ[f,g]+fg[f,χ]: recomputed. The boundary term f²gχ vanishes because f=0 at both ends.
- j=m: ∫f²=1. j≠m: [f,g]'=(ν_j-ν_m)fg and [f,χ]'=(ν_j-ν_m)fχ, so the integrand is a total derivative, and [f,g]=0 at 0 and π. So (2) holds. (Consistency: χ→χ+tψ_m changes the left side by t∫ψ_j²(ψ_m²)'dx, which is 0.)
- Constant h: c_m/2=h[ψ_mχ]_0^π=0. Interchanging sum and integral is allowed, since sup_j‖ψ_j‖_∞≤√(2/π) sup_jΣ_a|U_aj|<∞.
- (F): {cos kx}\_{k≥0} is complete in L²(0,π). (S): ψ_j² is symmetric, {cos 2ix}_{i≥0} is complete in the symmetric functions. Both are used correctly; no condition on V beyond boundedness is hidden.

### (b) Lemma 2
- (4): for |j²-b²|≥4b_* one gets ≥½|j²-b²|. Finitely many pairs remain; there the gap is positive and continuous on the compact 𝒦_0.
- |U_aj|≤ū_aj also for the exceptional pairs (|a²-j²|<2b_* gives ū_aj≥1).
- (3): the supremum over v may be taken inside the sum over i, because ∂W_ab does not depend on v and |U_aj|≤ū_aj uniformly; |U_jj²-1|≤Σ_{a≠j}ū_aj². The factor 2 is right also with the odd parameters, since a+b and a-b have the same parity.
- Σ_{a≠j}|a²-j²|^{-1}=(1/j)H_{2j}-3/(4j²): checked, so the bound C log(j+1)/j holds.
- (b): 1/(xy)≤(1/x+1/y)/(x+y), x+y≥|a²-j²|, and Σ_cū_cb≤C uniformly in b.
- Sign: ψ_j'(0)≠0, and the projections are analytic with values in L(L²,H²), H²⊂C¹. So the normalisation ψ_j'(0)>0 is compatible with C¹-dependence. U_jj>0 may fail for large V and is not needed.
- Lemma 2.2 uses only Lemma 2.1(b): confirmed.

### (c) Lemma 3
- Row sums on all of 𝒦_0 by N→∞, then X→∞. Tails C(j)/X by two partial integrations (h'=2ψ_jψ_j'=0 at the ends). Hence 𝗍(X)→0 and norm continuity of E, B' on 𝒦_0.
- (5): E^T is a norm limit of finite rank operators. (ND) is used only for the limit potential V∈𝒦_0. The constant C_1 does not depend on N.
- Hahn–Banach: the functional has norm ≤C_1‖r‖_∞ on the range, the dual of ℓ¹⊕ℓ¹ is ℓ^∞⊕ℓ^∞ with the maximum norm, and (6) follows with c=𝐞_j.
- For j≤J_\*: z_j-ε_j = -Σ_{i>J_\*}(E_jiê_i+B'\_jiê'\_i), at most C_0𝗍(J_\*). For j>J_\*: z_j-ε_j = Σ_i(E_jie_i+B'\_jie'\_i), at most C_0·C log(J_\*+1)/J_\*. Both recomputed.
- δ_0 from uniform continuity on the compact 𝒦_0. C_0'=1+C_1(1+sup‖E‖) is fixed before J_* and δ_0. The later enlargement of C_0 is harmless.
- *Second derivation of solvability.* T:ℓ¹→ℓ¹⊕ℓ¹, Tc=(c+E^Tc,B'^Tc) is bounded below by (5), hence injective with closed range. So its adjoint T*(ê,ê')=(1+E)ê+B'ê' is onto ℓ^∞, with a right inverse bound C_1. This is (6).

### (d) Section 4: my own list of the affected places in [B]
Compiled from the text of [B] itself (complete reading, and a search for all occurrences of τ_*, (H1), (3.5), Lemma 2.1, v_j, ζ_j, ∂_{v_i}, κ_i, V_1, signs, absolute constants), then compared with the addendum, which I had read before. "✓" = treated correctly in the addendum.

| Place in [B] (line) | What is used there | New justification | Addendum |
|---|---|---|---|
| 1.1 (27), dependence of constants in Thm 1 (43), Ξ in (vi) (63) | smallness τ_*; constants independent of V_1 | constants depend on the data; Ξ depends on them, not on (I_j) | ✓ |
| 2.1 (99), Lemma 2.1 (101–125) | ‖V^{(N)}‖≤τ_*, gaps ≥½\|j²-b²\|, U_jj>0 | Lemma 2, sign ψ_j'(0)>0 | ✓ |
| Lemma 2.2 (135–142) | Lemma 2.1(b) only | constant depends on 𝒦_0 | ✓ |
| 3.1 (159) | box in ℝ^N, sum in ‖·‖_* over i≤N | sum over all parameters | ✓ |
| (3.5), Lemma 3.2 (199–211) | ⅛ and 5/4 | \|D_λ\|≥(5/4)n_1-C_0n_1^{1/4}≥n_1 and ‖1/D_λ‖_*≤n_1^{-1}+C_0n_1^{1/4}n_1^{-2}≤2/n_1 | ✓ |
| Prop. 3.3 (217–287) | N_0=N_0(M), C_1, ε_1 (factors N_0^{1/4}, N_0^{p_0}) | N_0, C_1, ε_1 depend on M, R, C_0 | ✓ |
| 4.1 (297–299), 4.3 (389–397) | number of parameters = number of modes | Λ∪Λ'; weights only on l∈ℤ^Λ | ✓ |
| (4.10), m_* (385–387, 427) | absolute constants | m_*(C_0) | ✓ |
| (4.13) (405) | factor 8 | any factor C'≥1: if g_{n+1}(l)>1, then g_{n+1}(l)=2^{m_n-m_{n+1}}g_n(l) and 2^{-m_{n+1}}≤χ_{n+1} | ✓ |
| Lemma 4.4 (409–419) | Σ_i sup\|∂_i(ω_j-v_j)\|≤½ | (H1′), (7); see (e) | ✓ |
| Theorem 2: form of ω^{(0)}, (H1), (d) (427–449) | form e_j+v_j+ζ_j | (H1′); 2^{-0.9m_n} | ✓ |
| after (4.15) (471), (4.17) (481) | (H1), Lemma 4.4(a) | Σ_k2^{-3m_k}≤1/(8C_0); \|(l·ω)^{-1}\| bound 3χ^{-1} kept | ✓ |
| (4.21), (4.22), next line (503–517) | 8 | C'=24C_0², √2(C'+2)≤2^{0.0025m_0} | ✓ |
| 4.7 "Divisors" (553) | Lemma 4.4(b) with g_n(l)=1 | 24C_0²2^{-m_n}≤2^{-0.9m_n} | ✓ |
| Section 5: meaning of C (559), (3.5) and Lemma 2.2 (567), (5.3), (H1) (575–577) | Lemma 2.1(a) | Lemmas 2 and 3 | ✓ |
| boxes (579), (5.4) (581), Lemma 5.1, C_2 (585) | κ_i≥c_0i^{-K} | unchanged for i∈Λ; κ_i' does not enter the weights | ✓ |
| choice of m_0 (615), of n_i (625) | m_0≥m_*, 8·2^{-m} | also κ_i,κ_i'>2^{-m_0} for i≤J_*, and the condition with δ_0; 2^{-0.9m} | ✓ |
| Prop. 5.2(c) (667, 671) | λ_i≤Ci², λ_j≥½j² | second one for j²≥2b_*, the others by (b) | ✓ |
| 6.1: law of v (693), sign (697), (6.1) (699) | ⟨φ_j,ψ_j⟩>0 | ψ_j'(0)>0; the law and (6.1) see F5 | ✓ / F5 |
| after (6.3) (711), Corollary 1 (759) | Σλ_j²\|q_j\|² controls H² | 1+λ_j², graph norm | ✓ |
| Section 7: measurability in (v,a) (761), Ξ independent of a | constants uniform in (I_j) | the same | ✓ / F5 |
| Section 8, items 4, 7 (787, 793) | – | Remark 4 | ✓ |

*Checked and not affected:* Lemma 3.1, (3.1)–(3.4), (3.8)–(3.13), Lemmas 4.1–4.3, (4.12), (4.14), (4.16), (4.18)–(4.20), convergence, dynamics and exactness in 4.7, Steps 1–4 of Lemma 5.1, Prop. 5.2(a) (apart from the choice of n_i), (b), (d), (e), Sections 6.2 and 6.3 (Gronwall needs only V real and bounded), Lemma 6.1 (needs only ψ_j^{(N)}→ψ_j and |D_λ|≥n_1), the scaling and Corollary 2 in Section 7. The positivity of the eigenvalues is used nowhere.

*Uniformity.* 2C_0|l|, 12C_0², 24C_0² do not depend on N, on the mode, on the step n or on m_0. The κ_i' with i>J_* never enter: e_i'=0 there, the weights contain only i∈Λ, and b_{n,i}≤2^{-m_n} is all that Lemma 4.4(a) needs. Extremely small κ_i' with i≤J_* only make m_0 larger, i.e. μ_0 smaller.

*Order of the constants, no circle.*
data → 𝒦_0, b_\*, constant in (4), C in (3) → 𝗍(·), C_1 in (5) → 1+C_1(1+sup‖E‖) → J_\*, δ_0 → final C_0 (also ≥b_\*, ≥2J_\*, ≥ the bound of the derivatives) → N_0, C_1, ε_1 of Proposition 3.3 of [B] (another C_1) → constant of Lemma 2.2, C_2 of Lemma 5.1 → m_\*(C_0) and the conditions with κ_i,κ_i' (i≤J_\*) and δ_0 → μ_0 → μ → m_0=m_0(μ) from C_2|μ|^s≤2^{-m_0/2} → boxes, N≥J_\*.
C_2 does not depend on m_0: (5.4) has the constant max(2,1/c_0), and ‖·‖\_0≤‖·‖_\*.
For Theorem B: first η → k → 𝒲_η → C_1(η), then the same chain, and N≥N_η.

### (e) The measure estimate in the new Lemma 4.4(b)
*Line by line.*
- d/dt l·ω(w+te) = Σ_jl_j(ε_j+error), |error|≤⅛ by (H1′) and ≤C_0/(8C_0)=⅛ by (7). So it is ≥¾|l|≥½|l|, for every point of the segment in B_n.
- The set {|l·ω|≤χ} on a line lies in an interval of length 4χ/|l|.
- dv=|e·ν|dS dt also for non-unit e. One entrance face for each i with e_i≠0, |e·ν|=|e_i|≤C_0, area vol(B_n)/(2b_{n,i}).
- By (4.11) 1/(2b_{n,i})≤2^{m_n}g_{n,i}. For i∈Λ_* we have τ_i≥½2^{-m_0}, hence g_{n,i}≤2.
- Outside Λ_* only i∈supp l occur, with g_{n,i}≤g_n(l). With #supp l≤|l|, |l|≥1, g_n(l)≥1, C_0≥1 the bound 12C_0²2^{m_n}g_n(l)χ follows.

*Second derivation (most critical step).* Let f=l·ω on B=B_n and H(s)=max(-χ,min(χ,s)). H∘f is Lipschitz and ∂_e(H∘f)=1_{|f|<χ}∂_ef≥½|l|1_{|f|<χ} almost everywhere. By the divergence theorem, since |H|≤χ and each of the two faces orthogonal to the i-th axis has the area vol(B)/(2b_{n,i}),

½|l|·vol{|f|<χ} ≤ ∫_B∂_e(H∘f)dv = ∫_{∂B}(H∘f)(e·ν)dS ≤ χΣ_i|e_i|·2vol(B)/(2b_{n,i}).

So ℙ(|f|<χ)≤(2χ/|l|)Σ_i|e_i|/b_{n,i}. This is exactly the bound of the addendum before (4.11) is inserted; {|f|=χ} is included by replacing χ by χ' and letting χ'↓χ. No parametrisation by lines is needed.

(a) of the lemma: 2C_0K2^{-m}=2C_02^{-0.0095m}χ≤¼χ and 2χ^{-1}+8C_02^{-0.0095m}χ^{-1}≤3χ^{-1} under 8C_02^{-0.0095m_0}≤1. Correct.

### (f) Lemma 4
- *q'≥G.* q'=q²-S+ν_1, q''=2qq'-2G²y, q'''=2q'²+2qq''-2G². At the minimum q'(y_0)²≥G², and the sign is positive. Correct, also for y_0=0. The argument for ψ_1'<0 on (0,L) is correct.
- *Gaps.* q²-q'=S-ν_1, so A=∂+q gives A\*A=-∂²+S-ν_1 and AA\*=-∂²+q²+q'. g_k=Aψ_k vanishes of second order at ±L, so it is in H_0^1 and the singular term ~2/(L-|y|)² is harmless. The quadratic form estimate gives ν_j≤ν_{j+1}-2G. *Second view:* g_k satisfies (-∂²+S+2q')g_k=ν_kg_k and 2q'≥2G.
- *Prüfer angle.* ∂_νθ=k∫ψ²/(ψ'²+k²ψ²)(L); |ℰ'|≤(2/(15L))ℰ on an interval of length 2L (factor e^{4/15}); gap ≥c_*ν_j^{1/2}. The case ν_{j-1}<½ν_j is trivial. Σd_j^{-2}≤C/G correct.
- *(b).* 𝗉=±𝗎𝗌. In S≤ν: |𝗉'|≤2(ν/(ν-S))^{1/2}. h≤ν because ν≥G. In the strip of width h/(G√ν): 2((ν/h)^{1/2}+h/G)=4(ν/G)^{1/3}. In S≥ν: |𝗉'|≤4+|𝗉'(y_t)|. All recomputed. If y_t>L there is no third region.
- *(c).* d_j≥2G≥8a, ‖R‖≤8/(7d_j), ε≤1/7, so γ>0. The term ψ_jf_1 is odd and w_m is even, so the first order vanishes. The rest has L¹-norm ≤ε²+2ε²+ε²=4ε²=5.23a²/d_j²≤6a²/d_j².
- *(d).* w_m is even with mean 0, so it is orthogonal to h; sup|c_m|≤Ca²G^{-2/3}sup|c_j|. The constants are absolute, G_0 depends only on a.

### (g) Lemma 5
- By (9) E^T:ℓ²→ℓ¹, so injectivity on ℓ¹ and on ℓ² are the same, and by the Fredholm alternative this is det_2(1+E)≠0.
- Continuity: V_n→V in L² with bounded maximum norms gives norm resolvent convergence, since ‖(V_n-V)u‖\_{L²}≤‖V_n-V‖_{L²}‖u‖_∞. Rows converge by Bessel, tails by (9).
- Complex s: uniform d on the compact Q; the size of the neighbourhood depends only on d and n. The projection is symmetric for the bilinear form, so its kernel is ψ_j(x)ψ_j(x') with ∫ψ_j²=1, and ‖ψ_j‖²=‖P_j‖≤5/4. (9) for complex s needs exactly the four facts named there.
- *Second derivation of the analyticity of the entries.* E_ji(V_s)+δ_ij=-2Tr(cos(2i·)P_j(s)), and P_j(s) is analytic in operator norm with values of rank one, hence analytic in trace norm.
- Bounded and coordinatewise analytic with values in a Hilbert space implies analytic: correct.

### (h) Proposition 4 and Theorem B
- 𝒵 is closed, hence measurable, so Fubini in v' is allowed.
- If F(V_v)=0 on 𝒱, then F(V_1+σ)=0 for *all* real finite sums σ by analyticity on ℝ^n (this is where "analytic on all of ℝ^n" and κ_i>0 are needed). The Fejér means of the symmetric function S* contain only cos 2ix and are bounded by ‖S*‖_∞; the constant does not matter. Continuity gives F(A+G²(x-π/2)²)=0 for all G, against Lemma 4.
- Zero set of a real analytic function that is not identically zero is null; the point v° provides this for *every* (v_i)_{i>n}. Correct.
- Theorem B(a): 𝒲_η is compact, and (ND) is needed only at the limit in (5), which stays in the compact set {V_v:v∈𝒲_η}. An admissible box satisfies ‖V_v^{(N)}-V_{v*}‖_∞≤δ_0; N large does not depend on μ. The admissible boxes cover the projection of 𝒲_η, and the exceptional sets are estimated relative to each box. So ℙ(𝒲_η∖𝒢_N)≤C_η(|μ|^{0.014}+|μ|), and (10) follows by Fatou.
- (b): Σ_iC_ηA_i^{1/100}=C_ηΣi^{-2}<∞. The product space version for Corollary 2(b) is correct. The union over η=½,⅓,… has probability 1.
- The remark on Ξ and η is correct.

### (i) Remarks 2, 3, 5
- *Remark 2.* Φ_{ξζ}=t(cos x-cos y)Φ with t=½αβ; Φ=0 for y=0 and x=π; only the diagonal contributes in Green's formula; f is admissible (smooth, even about π/2, mean 0, w_i=O(i^{-2})). Index argument and the failure of Lemma 3 at v=0 are correct. See F1 for a consequence.
- *Remark 3.* {φ²: φ in a ball of H_0^1} is relatively compact in L¹, so λ_j and ψ_j∈C¹ are weak-* continuous on the ball. The contradiction argument for δ_0 is correct. The dependence on (κ_i),(κ_i') through m_0 is stated.
- *Remark 5.* (ND) of [C] (Σj|c_j|<∞) is weaker, so it holds off 𝒵. In the proof of (A.4) of [C] (ND) is again used only at the limit. The box estimate with min(2κ_i,4i2^{-m_0}) is right for the parameters v_i/(2i). It agrees with Remark 3 at the end of A.4 of [C]. The mutual references are not circular: Prop. 4 is proved here without [C].

### (j) Attempts to break the statements (numerics; not proof)
- (2), 34 digits: V=30cos x-25cos 3x+17sin 2x; V=60cos 4x+0.01x (λ_2-λ_1=0.016); V=-80exp(-8(x-1)²)+20x (λ_1=-38). Error <6e-11.
- (3), (9): max_{j≤300} j/log(j+1)·(row sum) between 15 and 29 for four rough or large V, decreasing for large j.
- Lemma 3 with J_\*=60, 120, N=300: max_j|z_j-ε_j| about 0.03–0.12, decreasing in J_\*. For the nearly degenerate double well 300cos 4x (λ_2-λ_1=1.7e-8) the error is still 0.6–1.5, so a larger J_\* is needed there. C_1 is up to 1e9 but finite. So the constants can be enormous, as the addendum admits.
- (H1′) near V: a vector e chosen at V works for ‖V'-V‖_∞≤0.5 with error ≤0.015 (in the tested example).
- Remark 2: |∫fψ_j²|<2e-14 for j≤60; smallest singular value of 1+E about 1e-16; in the range t<40 zeros of det_2(1+E(t cos x)) were found exactly at the values t=abπ²/8. With all coefficients ((F)) the smallest singular value is about 1.
- Lemma 4: min gap/(2G)=1.0000 for G≥10, so the bound 2G seems to be sharp; GΣd_j^{-2}≤0.49; sup_m‖w_m‖_∞≈2.02 for all G (the bound CG^{1/3} is true but not sharp); (8): ratio ≤0.15; sup_mΣ_j|∫(ψ_j(V)²-ψ_j²)w_m| tends to 0 (≤0.08 at G=120 for three A of size up to 30).
- New Lemma 4.4(b): Monte Carlo with random boxes, 174 cases: probability/bound ≤0.09.
- F1: see above.

Nothing contradicts a numbered statement.

---

## 4. Quoted theorems
Min–max principle, analytic perturbation of simple eigenvalues, Hahn–Banach, duality ℓ¹–ℓ^∞, Riesz–Schauder theory (index 0), det_2 on Hilbert–Schmidt operators, Fejér's theorem, null sets of zeros of real analytic functions, Fubini, Fatou, Borel–Cantelli, weak-* compactness of balls of L^∞ (metrisable, since L¹ is separable). The hypotheses are satisfied in every application. Remark 6: Theorem 1.2.3(ii) of the dissertation reads ⟨a_{l,n},(g²_{l,m})'⟩=½δ_{nm} with a_{l,n} the product of the two solutions; this is (2) after one partial integration (the sign depends on the Wronskian convention). The case l=0 is attributed there to the book of Pöschel and Trubowitz, as the addendum says.

## 5. Limits of this audit
- [B] was taken as audited. I re-read all of it for hidden uses of smallness and found no error, but this is not a new full audit of [B].
- The proofs of Theorems 1 and 3 and of the corollaries of [C] were not audited; Remark 5 is correct given them.
- The dissertation was read only in the text version of its web page (the PDF answered 403). The book of Pöschel and Trubowitz was not accessible.
- The numerical experiments are evidence only.
- No statement is stronger than what is proved, except the sentence in F1. No constant is used before it is chosen. No unstated genericity assumption was found.

The programs of the numerical checks are in `checks/nls-addendum-audit`.
