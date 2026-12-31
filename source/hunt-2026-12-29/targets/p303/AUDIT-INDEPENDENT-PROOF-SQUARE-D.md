*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is `INDEPENDENT-PROOF-SQUARE.md`, Part 7; Section 6 of the report is about 8.4, 8.5, Proposition 8 and Part 9. The report lists six points of version 1, m1 to m6. An addendum is about version 2, the final version of the author, who has repaired m5, m6 and a part of m3 himself; it adds one point, m7. All other points are carried out in the published version. sha256 of the original report: `10739cb82b052a4f6130e3d0efbe32404dedc92bbabcc56d312bcf608f516bab`.*

# Audit by auditor D: Part 7 of the independent proof for the square lattice

**Object.** An earlier version of the text that ended with Part 7, 85737 bytes, sha256 `2bdb6920d9901f7b9987b0fddfad765ce2fcc97f4c5ac4cb2e43230302458ed0`.
First complete version of the text (version 1, Parts 0–9), 101948 bytes, sha256 `eba5b190c5b00cf1759875d0a9322ffe027b299258e53cfe536d91262f422f84`.
In the complete text Parts 8 and 9 are appended, Parts 0–7 are byte-identical. Everything below refers to the complete text.

**Taken as given:** Parts 0–6, in particular Proposition 6.3 and (6.13)–(6.19). **Not opened:** any other text on this question, the working notes of the author, the public repository, reports of other agents, the programs of the author. All corrected sentences and the second derivation are my own.

## 1. Verdicts

| statement | verdict |
|---|---|
| Lemma 7.1 | VALID |
| (7.1) | VALID |
| 7.3 with (7.2), (7.3) | VALID WITH MINOR FIXES (wording, m2) |
| Lemma 7.2 | VALID WITH MINOR FIXES (the statement is true; m1, m3) |
| 7.4 with (7.4); cases g=2,3,4 | VALID |
| 7.5 | VALID |
| 7.6 with (7.5), (7.6) | VALID |
| 7.7 with (7.7) | VALID |
| 7.8 | VALID |
| 7.9 (a), (b) | VALID |
| 7.10 (a)–(e) with (7.8) | VALID |
| **Proposition 7** | **VALID** |
| 7.11 with (7.9) | VALID WITH MINOR FIXES ((7.9) is correct; the last step needs m4) |
| **Part 7 as a whole** | **VALID WITH MINOR FIXES**, given Part 6 |
| 8.4 | VALID WITH MINOR FIXES (one missing sentence, m5) |
| 8.5: F_1,…,F_6 ≠ 0 ⟹ (C1),…,(C6), both orders | VALID WITH MINOR FIXES (m4, m6) |
| Proposition 8 | VALID, given 7.11 and 8.5 with m4 and the numbers of 8.5 |
| Part 9 (the Theorem) | VALID, given Propositions 2, 3, 5.4, 8 |

I found no gap. There are six small findings. Each has a short and complete repair, and no repair changes a proposition, a condition (C1)–(C6) or a number. The only one that is more than wording is m4.

## 2. Findings

**m4. 8.5 (used in the last paragraph of 7.11): F_4 in Case I is not a function to which (4.6) applies. Minor; the repair is complete.**
(4.6) needs functions that are real-analytic on the whole stratum 𝒯. F_4=𝔛_11(G_ff)\_22−𝔛_22(G_ff)\_11 contains Φ_3^{-1}, so it has poles where γ_\*=0. It also refers to the basis (\*,1,\*,0), (\*,0,\*,1) of U^⊥, which exists only where m_EN:=(u_1)\_E(u_2)\_N−(u_1)\_N(u_2)\_E≠0. This fails at some coins of every stratum in (A): for a=b=1, X_0=−1, v_0=1, η=−(1,1)/√2 and any K' one has u_1=(1,1,1,1), u_2=(−1,1,−1,1). The sentence "this does not matter for being ≠0" is right for F_5, which changes only by a positive factor when the basis changes, but it is wrong for F_4: at each of the six coins of (A), (B) there is a basis of U^⊥ in which this expression is 0 although (C4) holds. What is true: F_4≠0 in one basis implies (C4) at that coin.
*Corrected text:* "In Case I let F_4^\*=|γ_\*|²|m_EN|⁴F_4. This function is real-analytic on 𝒯, because |γ_\*|²Φ_3^{-1}=Φ_3 and because m̄_EN times the two basis vectors is real-analytic. If F_4^\*≠0, then γ_\*≠0, the basis exists and F_4≠0, so (C4) holds. At the coins below F_4^\*≠0, because F_1≠0, F_4≠0 and the basis exists. So (4.6) is applied to F_4^\*."
(A form without a special basis: |γ_\*|⁴[(tr 𝒳)²−4 det 𝒳], 𝒳=G_ff^{-1}(𝔎_1−𝔤^\*Φ_3^{-1}𝔤). It is 0 only if γ_\*=0 or 𝔎_1−𝔤^\*Φ_3^{-1}𝔤∈C·G_ff.)
F_1, F_2, F_3, F_5, F_6 and det 𝔅 change only by non-zero factors when the bases change, so their zero sets are locally zero sets of real-analytic functions, and they need no such repair.

**m1. Proof of Lemma 7.2, Case I: one term is not mentioned. Harmless.**
On 𝓖×𝓖_b and 𝓖×𝓖_a the form contains also t²𝓚(tL)(f,f'), where f, f' are the C²_f-components of the two arguments (vectors in 𝓖_a, 𝓖_b have f-components if G_xf≠0). For tL=λ this is not of the form t²(c+O(|L|^{-1})). It is bounded by C|t|², and the eliminations multiply it by O(|t|), or by O(|t|+|L|^{-3}) if the other argument lies in 𝓖_x. So it contributes O(|t|³) to the ff-block and O(|t|³+|t|²|L|^{-3}) to the xf- and fx-blocks. Both are in the claimed errors.
*Corrected text*, after "O(|L|^{-1}) instead of O(|L|^{-2}) in Case I": "; in Case I the blocks 𝓖×𝓖_b and 𝓖×𝓖_a contain moreover t²𝓚(tL)(f,f'), which is only bounded by C|t|²; after the eliminations it contributes O(|t|³) to the ff-block and O(|t|³+|t|²|L|^{-3}) to the xf- and fx-blocks".

**m2. 7.3, choice of r_1: wording.** "By the same argument, applied to t^{-1} times this block": the Schur complement depends on r non-linearly, so it is not a pair (X,Y) for which "derogatory" is defined.
*Corrected text:* "Let B(L) be the matrix of 𝖦^{-1}𝖱 on the spectral subspace belonging to the disc around r_0, in a frame holomorphic in L. By the Schur complement above, t^{-1}(B(L)−r_0) tends for |t|→0 to the matrix of (ρ_1−r_0G_1)|\_{𝓖_0} relative to G. The same argument, applied to t^{-1}(B(L)−r_0), gives one eigenvalue r_1∈R …".

**m3. Lemma 7.2 and 7.6: a constant is used but not stated.** 7.6 puts "the constant term −δ_2t³(G'−G)/t" into Y_3, but the Lemma says only G'=G+O(|t|). The coefficient of t is indeed constant.
*Corrected text:* "G'=G+tG_1+O(|t|²) in the ff-block and G'=G+tG_1+O(|t||L|^{-3}+|t|²) in the xf- and fx-blocks; in the xx-block there is one more term O(|L|^{-6}), and its product with δ is contained in O(|t||L|^{-6})+t²O(|L|^{-3})".

**m5. 8.4, local data in Case II: one sentence is missing. Harmless.** The formulas for F^#a_jF and F^#a_j use the constant frames F=F(0), V=V(0), while (6.18) uses F(t), V(t). The single quantities differ (with constant frames α_j^{(2)} contains t²d_jF^\*u_j'u_j'^\*F instead of the terms with F'(0), and s c_1^{(1)}, (s−t)c_2^{(2)} get the additional terms t d_ju_j'^\*F). But Γ, β_1, β_2, 𝓚 and 𝔅 are the same. I checked this by hand and on random data (difference 1e-82), and my own computation of 𝔎_1 at [C±] agrees with F_3 and F_6 of the table, so the program treats the frames consistently.
*Corrected text:* add "(computed with F=F(0), V=V(0). Γ in (6.18) is the leading part of (F^#(ℓ_1a_1+ℓ_2a_2)^{-1}F)^{-1}, so it does not change if F(t), V(t) are replaced by F(0), V(0) in all its terms; c_2^{(1)}, c_1^{(2)} do not change either)".

**m6. 8.5: the normalisation of the critical vectors is not stated. Reproducibility only.** F_1, F_2 and (where it is not divided by t_0²) F_6 change by non-zero factors with the scaling of u_1, u_2. I found by comparison: for (A), (B) the printed F_1 belongs to u_1=(1,1,1,1), u_2=4√2(K_T+i)𝐟·(first column of adj 𝒦(r_0)). For [C±], with u_1=(1,1,1,1) and (1−C)u_2=2i𝐛 as in 8.4, F_4 is as in the table, but the table lists 2F_1 and F_6/16, which belongs to u_1/2. *Corrected text:* name the vectors used for each column.

## 3. Line-by-line check, in eight groups of questions, (a)–(h)

**(a) Lemma 7.1 and (7.1).** With X(e,e')=e^\*Xe': the pair (f_\*,v−c''f_1) gives −c''κ=δ_1G(f_\*,v); the pair (v−c'f_1,f_\*) gives −c̄'κ̄=δ_1G(v,f_\*), and by conjugation (δ_1 is real) −c'κ=δ_1G(f_\*,v). Both as in the text.
If κ=0, then 𝔎_1f_\*=δ_1G_fff_\*, δ_1≠0 because 𝔎_1 is non-degenerate, so ξ'^\*G_xff_\*=0, and (C6) with f=f_\*, τ=δ_1 contradicts Φ_3(ξ',ξ')=0. If κ≠0, then K_L=K_R=K; δ_1≠0 would exclude v∈K and make 𝔎_1 definite, against (C3); so δ_1=0 and c=0.
(7.1): in bases adapted to the kernels Z_0=diag(A,0), and rank ≤m means X_22=X_21(A+X_11)^{-1}X_12. The constant depends only on Z_0, which is all that is used.

**(b) 7.3.** r is integral over C[X,Y,1/det Y], so the projection is finite and the derogatory set is closed and algebraic. (7.2) for complex L is the identity theorem on the connected domain 𝔏. The spectral subspace for a disc around r_0 has constant dimension for Re L<−X_0; "derogatory" for the block means polynomial equations for functions holomorphic in L. For fixed Re L the domain is an interval in Im L with an end point continuous in Re L, so it is connected, and it is not a finite union of proper analytic subsets. This gives one r_0, and with m2 one r_1. Both are real, since ρ_0, ρ_1, G, G_1 are Hermitian. On 𝓖_b the form tends to an invertible one, on 𝓖_a it is t(c_a+o(1)) with c_a invertible; so rank(𝖱−r𝖦)=(4−g)+rank 𝖲, which is (7.3).

**(c) Lemma 7.2.** I expanded all blocks again. On 𝓖×𝓖 the form is tP_1−δG+O(|t|²+|tδ|); on 𝓖×𝓖_b and 𝓖×𝓖_a there is no term δG (G-orthogonality), and on 𝓖×𝓖_a the order t vanishes. This gives the first statement, and det 𝖲=0 gives |δ|≤C(|t||L|^{-3}+|t|²).
If C²_f⊂𝓖, eliminating 𝓖_b changes the ff-block by t²c+t³(c+O(|L|^{-2})) in Case II (P_1 does not act on f, P_2^{xf}=O(|L|^{-2})), and the xf- and xx-blocks by t²(c+O(|L|^{-3}))+t³(c+o(1)). Eliminating 𝓖_a adds t³(c+O(|L|^{-2})) (Case II) or O(|t|³) (Case I) in ff, O(|t|²|L|^{-3})+t³(c+o(1)) in xf, O(|t||L|^{-6}+|t|²|L|^{-3})+t³(c+o(1)) in xx. All bounds of the text are right (with m1). The δ-terms are as in m3. Y_2 is Hermitian outside the xx-block, because ρ_2 is and the correction −(…)\_{·b}(…)\_{bb}^{-1}(…)\_{b·} is Hermitian. Y_3 is not claimed to be Hermitian, and this is never used.

**(d) 7.4.** The error |t|²|L|³/|t| is o(|L|^{-3}) for θ<1/6, so θ=1/40 is allowed.
g=2: successive limits give Φ_k(x,x')=φ_kG(e,e'), k=3,4,5. φ_3≠0 makes e↦x injective and Φ_3 definite, against (C1). If φ_3=0, then x(𝓖) is isotropic, so 𝓖 contains some (0,f)≠0, φ_4=φ_5=0, and (C2) gives x(𝓖)=0.
g=3: the limit has rank ≤1, so Φ_3|\_𝓖 has a double eigenvalue relative to G; signature (1,1,0) has three different ones; so dim x(𝓖)=1 and 𝓖=Cv_ξ⊕C²_f. g=4: 𝓖=C⁴. The list is complete, and C²_f⊂𝓖 always holds afterwards.

**(e) 7.5–7.8.** All limits and divisions are correct. In 7.6 δL^k/t is bounded (otherwise −G would have small rank), and its limits are multiple eigenvalues of Φ_\*⊕0, so 0. The o(1) in (7.7) is O(|t||L|^c), hence o(|L|^{-2}) as stated. In 7.8 δ/t² is bounded uniformly in λ, and c_2 may be non-real without harm. All combinations are covered:

| | b_0 invertible | b_0 of rank 1 | b_0=0 |
|---|---|---|---|
| g=2, both Cases | – | – | 7.5: (C3) (there is no b_0) |
| g=3, Case I, k=3,4,5 | – | excluded in 7.6 | 7.8: (C3) |
| g=3, Case II, k=3,5 | – | excluded in 7.6 | 7.7: (C4) |
| g=3, Case II, k=4 | – | excluded in 7.6 | 7.9(a) for c_2≠0: (C3); 7.9(b) for c_2=0: (C3)–(C6) |
| g=4, Case I | excluded in 7.6 | 7.10(a)–(d): (C3), (C5), (C6) | 7.7: (C4) |
| g=4, Case II | excluded in 7.6 | 7.10(a)–(c),(e): (C3), (C5), (C6) | 7.7: (C4) |

(C1) and (C2) are used in 7.4; (C1) also for Φ_3^{-1}, (C2) also for the existence of k.

**(f) 7.9.** For 1/(tL²)=σ: tP_1(ξ,ξ)=t³(φσ²+o(1)), t²P_2(ξ,ξ)=t³(π_2σ+o(1)), t²O(|L|^{-3})=O(|t|^{7/2}), |t||L|^{-6}=O(|t|⁴), t³𝓚(t²L)=o(t³). So 𝖲^(σ) is right, and δ̃/t³ is bounded for fixed σ. The ff-minor allows at most two values of δ^σ, one is taken infinitely often, and the condition is polynomial in σ. The solution of the identity in the text is the only one (also checked with Gröbner bases). The conjugations in z_ξf=φ^{-1}c̄'𝔟, z_fξ=φ^{-1}c''𝔟^\* and the kernels K_L, K_R are right. The end is φ^{-1}𝓚(f_\*,f_\*)+det 𝓚=0, so (C5) fails with κ'=−φ.

**(g) 7.10.** (a) For |L|=|t|^{-θ} exactly two roots are o(|t||L|^{-3}). These points are not a discrete set, so gcd(p,p') over the meromorphic functions has degree 1; its root r_d is meromorphic and bounded, so holomorphic; (7.2) with r=r_d holds off a discrete set and then everywhere, since it is a closed condition.
(b) L_n(log μ) lies in 𝔏 (|tL|=|μ|^{-1}|L|^{-2}→0), and |δ̂|≤C(1+|μ|) by Lemma 7.2, so Montel applies. For large |μ| the (f_\*,f_\*)-entry gives δ̂_∞=0, and a function holomorphic in log μ∈C that vanishes for large Re log μ is 0. Uniformity on K^{-1}≤|tL³|≤K: every such L with small |t| is an L_n(log μ) with log μ in a fixed compact set. The determinant in (7.8) is −ξ_0^\*adj(μΦ_3+ȳ)ξ_0, a non-zero multiple of ȳ(ξ',ξ') for every μ.
(c) The order of the choices is d, K, λ_0, X_1; nothing is used before it is chosen. For fixed Re L the domain 𝔏_K is an interval in Im L whose lower end lies on |tL³|=K, where δ̂ is small. (d), (e) are correct. q may be non-real, and (C5) allows complex κ'.

**(h) 7.11.** For the exchanged order put s'=s−t, t'=−t. M_0 is unchanged, V→VP (P the permutation), α_1↔α_2, c_1↔c_2, d_1↔d_2. So γ_\*→−γ̄_\*, Φ_3→−PΦ_3P, 𝔤→P𝔤, 𝔟_2→P𝔟_2; ξ→1−ξ in (6.16) gives 𝓚(−λ); β_1(ξ)→β_2(1−ξ) in (6.19) gives −𝓚(λ). (7.9) is correct. Hence (C1), (C3)–(C6) do not depend on the order, and (C2) must be checked for both, as the text says.
Complex conjugation exchanges the order and conjugates all data. Changes of V and F act by invertible block-diagonal congruences, and the conditions are invariant. In Case II 𝓚 depends on second order data of the curve, 𝔅 does not; Proposition 7 holds for every transversal analytic curve, so one analytic choice on 𝒯, as in 8.4, is enough. (C1)–(C6) follow from finitely many conditions "real-analytic function ≠0" once F_4 is replaced by F_4^\* in Case I (m4).

**General points.** All regimes used lie in 𝔏 with Im L→+∞. I found no constant used before its choice, no unstated genericity or smallness assumption, and no sentence stronger than its proof except those in m1, m2 and m4.

## 4. Second derivation of the critical steps, with explicit matrices

**4.1 7.9(b).** Use the basis v=v_ξ, f_1, f_\* with 𝔟f_1=1, 𝔟f_\*=0. After subtracting δ_3G the limit matrix is
N(σ)=[[φσ²+π_2σ+z_vv, σ+z_v1, z_v\*],[σ+z_1v, z_11, z_1\*],[z_\*v, z_\*1, z_\*\*]], of rank ≤1 for all σ. Its 2×2 minors vanish identically in σ:
- rows (v,1), columns (v,1): φz_11=1, z_v1+z_1v=π_2/φ, z_vv=φz_v1z_1v;
- rows (v,1), columns (1,\*): (σ+z_v1)z_1\*=z_v\*z_11, so z_1\*=z_v\*=0; in the same way z_\*1=z_\*v=0;
- rows (1,\*), columns (1,\*): z_\*\*=0.

Put c̄'=φz_v1, c''=φz_1v. For t²L=λ the matrix N(0)+0⊕𝓚(λ)−δ̂G has rank ≤1. With the pivot p=φ^{-1}+𝓚_11−δ̂G_11≠0 the four entries of the Schur complement vanish. The entry (\*,\*) gives δ̂=δ_1λ+O(λ²), δ_1=k_\*\*/G_\*\*, where k=𝔎_1. With κ=k_\*1−δ_1G_\*1 the other entries give at first order
(\*,v): c''κ=−δ_1G_\*v; (v,\*): c̄'κ̄=−δ_1G_v\*; (v,v): c̄'c''(k_11−δ_1G_11)=δ_1(G_vv−c̄'G_1v−c''G_v1).
- κ=0: δ_1=0 would give k_\*\*=k_\*1=0 and det 𝔎_1=0. So δ_1≠0, G_\*v=0 and f_\* is an eigenvector; (C6) excludes this.
- κ≠0: c'=c''=c. With w=v−cf_1 the equations say that the Gram matrix of 𝔎_1 for (−cf_1,f_\*) is δ_1 times the Gram matrix of G for (w,f_\*). The determinants give |c|²det 𝔎_1=δ_1²·(positive). As det 𝔎_1<0, δ_1=0; so k_\*\*=0, and cκ=0 gives c=0.

Now N(0)=diag(0,φ^{-1},0). The exact entry (v,v) is −δ̂(G_vv+δ̂|G_v1|²/p)=0, so δ̂=0 for small λ. The exact entry (\*,\*) is 𝓚_\*\*(φ^{-1}+𝓚_11)−𝓚_\*1𝓚_1\*=0, that is 𝓚_\*\*=−φ det 𝓚, against (C5).

**4.2 7.10.** Use the basis v=(ξ',0), e_0=(ξ_0/|ξ_0|²,0), f_1, f_\*. Then Φ_3=[[0,1],[1,h]] on (v,e_0), b_0(v,·)=0, b_0(e_0,f_1)=1, b_0(e_0,f_\*)=0.
*(7.8) without Montel.* Let A be the algebraic set of all (μ,d)∈C² with rank(Z_0+μ(Φ_3⊕0)−dG)≤2. The numbers d over a given μ are roots of a polynomial of degree 4 with leading coefficient det G, so every one-dimensional component of A lies over the whole μ-line. Let |μ|→∞ on A. Then d/μ is bounded, and its limits are multiple eigenvalues of Φ_3⊕0 relative to G, hence 0. So d=o(|μ|), and the (f_\*,f_\*)-entry of the Schur complement of the (v,e_0)-block is −d(G_\*\*+o(1))=0, so d=0. Hence A has no one-dimensional component except possibly the line d=0. At every fixed μ≠0 the bounded sequence δ̂(L_n(log μ)) has limit points, and they lie in A; for large |μ| they are therefore 0. So A contains the line d=0, and it consists of this line and finitely many points (μ_j,d_j), d_j≠0. Away from the μ_j we get δ̂(L_n(log μ))→0, uniformly on compact sets of μ≠0; near μ_j the maximum principle for δ̂(L_n(log μ)) on a small disc in log μ gives the same.
With d=0 the row and the column of f_\* vanish, and the determinant on (v,e_0,f_1) is det[[ȳ_vv, ȳ_v0+μ, 0],[ȳ_0v+μ, ȳ_00+μh, 1],[0,1,0]]=−ȳ_vv for every μ. So ȳ_vv=0 and Z_0=[[0,c̄',0,0],[c'',q,1,0],[0,1,0,0],[0,0,0,0]].
*Case I, tL=λ.* The pivot block on (e_0,f_1) is [[q,1],[1,𝓚_11]]−δ̂G, with determinant →−1. The first order of the Schur complement on (v,f_\*) is the same system as in 4.1, so c'=c''=0, δ_1=0, k_\*\*=0. Then the row and the column of v contain only −δ̂G, so −δ̂(G_vv+O(|δ̂|))=0 and δ̂=0. The entry (f_\*,f_\*) is 𝓚_\*\*−q𝓚_\*1𝓚_1\*/(q𝓚_11−1)=0, that is 𝓚_\*\*=q det 𝓚, against (C5).
*Case II, t²L=λ.* The matrix is Z_0−δ̂G+t(Y_3+0⊕𝓚(λ)+o(1)) with δ̂=O(|t|), δ̂/t→δ_λ, and Y_3+0⊕𝓚(λ)−δ_λG=0 on K_L×K_R, also for λ→0. The difference is 0⊕𝓚(λ)−(δ_λ−δ_0)G=0 on K_L×K_R. Its first order is again the system of 4.1, so c'=c''=0. The entry (v,v) gives δ_λ=δ_0, and the entry (f_\*,f_\*) gives 𝓚_\*\*=0 for all small λ, against (C5) with κ'=0.

## 5. Tests (evidence, not proof; the programs are in `checks/independent-proof-square-audit-d/`, the file `README.md` there gives the commands)

1. `sym_checks.py` (exact): uniqueness of the solution of the σ-identity, the determinants and kernels in 7.9 and 7.10, (7.1) to first order, the identity for F_6 in 8.5.
2. `test_lemma71.py`: 1000 random starts for the equations of Lemma 7.1. With (C6) only the trivial solution was found; with (C6) violated on purpose 242 non-trivial solutions. So (C6) is needed.
3. `test_trunc.py`: data in the form of Proposition 6.3 that are derogatory for **all** L although only one condition fails: (C4) in Case I (𝓚(λ)=λ𝔤^\*Φ_3^{-1}𝔤, ρ_i=0), and (C5) in Case II with g=3, k=4, c_2=0. A third example has (C5) and (C2) violated (Case I, g=4, b_0≠0). So the conclusion can fail without these conditions.
4. `test_regimes.py`, `test_lemma72.py`: random Hermitian data with (C1)–(C6), with ρ_i chosen so that all earlier obstructions vanish. In every sub-case of the table in 3(e) the distance to the derogatory set has the order predicted by the proof, with a non-zero constant, in the decisive regime. Examples: Case I, g=4, b_0=0 gives 0.908·|t|³|L|, and with (C4) violated the constant goes to 0; Case II, g=3, k=4, c_2=0, c'=c''=0 gives 0.17 to 0.37 times |𝔎_1(f_\*,f_\*)|/|f_\*|² times |t|³|λ| in eight random examples (`test_k4.py`). In 7.10 the distance tends to 0 for tL³~1, as (7.8) predicts, and the contradiction appears only at tL=λ or t²L=λ. Lemma 7.2 was compared with the exact Schur complement block by block.
5. `synth.py`, `synth_loop.py` (inputs from Part 6): for a synthetic model M=M_reg+a_1log s+a_2log(s−t) I integrated N^\*N directly with 230 digits at t=e^L, L=−21,…,−145. The fits reproduce, with all signs, Φ_3, Φ_4, Φ_5 (saddles and extrema in Case I, and Case II), 𝔤 and 𝔎_1 (Case I, saddles and extrema) and 𝔟_2 (Case II). Relative deviations: Φ_3 ≤1e-5, Φ_4 ≤3e-4, Φ_5 ≤3e-3, 𝔟_2 5e-6, 𝔤 2e-6 (saddles) and 7e-3 (extrema), 𝔎_1 5e-3 (saddles) and 2.5e-2 (extrema). (𝔎_1, and 𝔤 for extrema, are taken from the runs `int_*_ff.txt` with the finer rule and L=−21,…,−56; in the other runs these two fits are spoiled by the quadrature error.) The loop formula (6.5) with the exact shifts agrees with (6.16) and (6.19) to 9 digits. The relative sign of 𝔎_1 and 𝔤^\*Φ_3^{-1}𝔤, on which (C4) depends, is therefore right.

## 6. Complete text: 8.4, 8.5, Proposition 8, Part 9

**8.4.** I recomputed the table for Φ_k exactly from (6.4), (6.5), (6.14): 123 monomials, no mismatch. The equivalence A'=(V^\*M_0^{-1}V)^{-1}, W=M_0^{-1}VA' with 6.4, the curve (ω_1=0, ω_2=t+O(t²)), δ_\*, the vector q, dκ_2, the prefactor, d_1, d_2 and the signs σ_1, σ_2 were re-derived by hand and are correct (with m5).

**8.5, implications.** The eight coins lie in the classes named in the table. Each F_i gives the condition exactly as Part 7 uses it:
- F_1≠0 ⟹ (C1). F_3≠0 ⟹ (C3).
- F_2≠0 ⟹ the real 3×4 system has rank 3, and its kernel vector violates v_1v_2=v_3²+v_4²; so there is no common isotropic ξ: (C2). It is given for both orders.
- F_4≠0 ⟹ (C4) at that coin, in both Cases; for (4.6) see m4.
- F_5≠0 ⟹ rank 4, so the kernel over C is spanned by one real vector n. A pair (f_\*,κ'), also with complex κ', would give a multiple of n and F_5=0: (C5).
- F_6≠0 and (C3) ⟹ both eigenvectors f have ζ=G_xff≠0, and Φ_3(ξ,ξ)≠0 for ξ⊥ζ: (C6).

(C1), (C3)–(C6) do not depend on the order by (7.9). So 8.5 checks exactly (C1)–(C6), for both orders, at one coin of each class, if the numbers are right.

**8.5, numbers (not part of this audit; auditor E has the certified check).** `fcoins.py` recomputes the table without (8.3), (8.4), the vectors y_α, the formula for q and the author's programs: M_0 from ∫(1−e^{is}D(k)C)^{-1}dk near s=0, a_j(s,t) as periods of the resolvent (Remark 1.5), then only the definitions of Part 6. High precision, but not certified. Result for all eight coins: F_3, F_4, F_6 agree with every printed digit (F_6 at [C±] after the factor of m6); F_1 agrees with every printed digit for one rule for the critical vectors (m6, `f1_scaling.py`); the signs of F_2 (both orders) and F_5 agree (the row scalings of the table are not stated). Scale-free values: if v is the vector of the first four minors divided by its length, then v_1v_2−v_3²−v_4² lies in [−1,½]; at the eight coins its modulus is ≥0.08 for F_2 (both orders) and for F_5 (in the basis of the table).
`R_eightcoins.py`: R(C_0) at the eight coins from the renewal equation (480 steps) has four different eigenvalues each time, smallest gap 0.016. This agrees with Proposition 8.

**Proposition 8** uses Proposition 7 exactly as proved. The strata of Lemma 4.2 consist of labelled pairs (C,x_1), the symmetries permute the components of each class transitively, both orders are covered, so the side of the wall on which W_i lies does not matter; (4.6) and 7.11 then apply (with m4).
**Part 9** uses Propositions 2, 3, 5.4 and 8 as stated, and Proposition 7 only through Proposition 8. The final step (the discriminant is real-analytic and not identically 0 on each of the finitely many components, so its zero set has measure 0) is correct.

## 7. Not covered

Parts 0–6 (I give only numerical evidence for the formulas of Part 6 that Part 7 uses), Proposition 5.4 with the fold coin, 8.1–8.3, and a certified check of the numbers and programs of 8.5.

## Addendum: version 2

**Object.** Version 2, the final version of the author, 111049 bytes, sha256 `74bdc5e18eeaeb7287300a165a017d93a8dfe1bf637da91ba3bd836ff7fee6a5`.
I compared it with version 1 line by line; the changed places are the 22 places of the list that I was given. Changes in the parts that I audit: Part 7 in two places (the formula for G' in Lemma 7.2, the sentence after (7.5)); 8.4, end of the local data in Case II; 8.5, the paragraph on the normalisation; 9.2–9.4 (outside the proof). Unchanged: the rest of Part 7, the definitions of F_1,…,F_6, the table, Proposition 8, the proof of the Theorem. Part 6, with the new forms of Proposition 6.3 and (6.20), is taken as given. Sections 1–7 above refer to version 1 and were not changed. Not opened: the programs, reports of others, the working notes of the author.

### A. Verdicts for version 2

| statement | verdict |
|---|---|
| **Proposition 7** | **VALID** |
| 7.3 with (7.2), (7.3) | VALID WITH MINOR FIXES (wording: m2, m7) |
| Lemma 7.2 | VALID WITH MINOR FIXES (the statement is true; m1 in the proof, rest of m3) |
| 7.11 with (7.9) | VALID WITH MINOR FIXES (m4) |
| all other statements of Part 7 | VALID (7.7, Case II, k=3 needs the rest of m3) |
| **Part 7 as a whole** | **VALID WITH MINOR FIXES**, given Part 6 |
| 8.4 | VALID |
| 8.5: F_1,…,F_6 ≠ 0 ⟹ (C1),…,(C6), both orders | VALID WITH MINOR FIXES (m4) |
| Proposition 8 | VALID, given 7.11 and 8.5 with m4 and the numbers of 8.5 |
| Part 9 (the Theorem) | VALID, given Propositions 2, 3, 5.4, 8 |

There is no gap. The only open finding that is more than wording is m4, and version 2 does not touch it.

### B. Status of the findings

| finding | repaired in version 2? | what remains |
|---|---|---|
| m4 (F_4 in Case I) | **not at all** | corrected text below |
| m1 (proof of Lemma 7.2, Case I) | not at all; harmless | corrected text of Section 2 |
| m2 (choice of r_1 in 7.3) | not at all; wording | corrected text of Section 2 |
| m3 (coefficient of t in G') | partly: the constant is now stated | the remainder in the ff-block, see C |
| m5 (constant frame in 8.4) | completely | – |
| m6 (normalisation in 8.5) | completely | – |
| m7 (new: domain in 7.3) | – | one sentence, see D |

**m4.** 7.11 still applies (4.6) to F_4. In Case I F_4 has poles where γ_\*=0, and its basis (\*,1,\*,0), (\*,0,\*,1) of U^⊥ does not exist at some coins of every stratum in (A) (example in Section 2). The normalisation paragraph now begins with "it does not matter for being ≠0" and contains the choice of this basis; for F_4 in Case I this is wrong, because in another basis F_4 can be 0 although (C4) holds.
*Corrected text for 8.5, after the definition of F_4:* "In Case I let m=(u_1)\_E(u_2)\_N−(u_1)\_N(u_2)\_E and F_4^\*=|γ_\*|²|m|⁴F_4. F_4^\* is real-analytic on each stratum, because |γ_\*|²Φ_3^{-1}=Φ_3 and because m̄ times the two basis vectors is real-analytic. If F_4^\*≠0, then γ_\*≠0, the basis exists and F_4≠0, so (C4) holds. Another choice of u_1, u_2 multiplies F_4^\* by a positive factor, so its zero set is well defined. (4.6) is applied to F_4^\*. At the six coins F_4^\*≠0, since F_1≠0, F_4≠0 and m=½γ(−23/9+5i) in (A), m=½γ(4−27i)/5 in (B)." In the normalisation paragraph: "(it does not matter for being ≠0, except for the basis of U^⊥ in F_4, Case I)".

**m5.** The new paragraph is a complete proof. F(t)^#𝒩F(t)−F^#𝒩F=O(|t|²) in the regime |L|~|t|^{-2}, and Γ is homogeneous, so Γ is the same for both choices; the matrix V does not enter F(t)^#𝒩F(t) at all. u_1^\*VX=0 holds because u_1 is constant along the curve, and then c_2^{(1)}, c_1^{(2)} do not change. (F'(0)=VX without a term FS needs a suitable choice of F(t); another choice changes S_F only by O(|t|).)

**m6.** The vectors and row scalings are now stated. With them my own computation reproduces the whole table (E.2).

### C. The two changes in Part 7

*G'=G+tG_1+o(|t|) (Lemma 7.2): correct in every block.* The term −δ𝖦 gives −δ(G+tG_1+O(|t|²)). The eliminations of 𝓖_b and 𝓖_a add no term cδt with a constant c≠0; they add O(|t|²|δ|) in the ff-block, O((|t||L|^{-3}+|t|²)|δ|) in the xf- and fx-blocks and O((|L|^{-6}+|t||L|^{-3}+|t|²)|δ|) in the xx-block. For slowly growing |L| the term |L|^{-6}|δ| is not o(|t||δ|), but by |δ|≤C(|t||L|^{-3}+|t|²) it lies in the errors O(|t||L|^{-6})+t²O(|L|^{-3}) of 𝖲_xx. So the statement is true as it stands. It is what makes the matrices Y_3' in 7.5 and Y_3 after (7.5) constant.

*−δ_2t²(G'−G)=−δ_2t³(G_1+o(1)) (after (7.5)): correct,* with the right sign and order; the constant that goes into Y_3 is −δ_2G_1. The remainder o(1) is sufficient in 7.5 (Case II), 7.7 for k=5, 7.9 and 7.10(e). At one place it is too weak as stated: 7.7, Case II, k=3 compares the order L^{-1} in (7.7), so there the remainder in the ff-block must be o(|L|^{-1}). (The remark "The o(1) in (7.7) is o(|L|^{-2})" speaks of the o(1) beside G_ff.) The proof gives more than is needed, O(|t|).
*Corrected text for Lemma 7.2:* "G'=G+tG_1+O(|t|²) in the ff-block and G'=G+tG_1+o(|t|) in the other blocks"; after (7.5): "o(1), in the ff-block O(|t|)".

### D. Proposition 6.3 with Im L>−½ and ε/2, and (6.20)

*Domain.* Part 7 still writes 𝔏, which is defined with Im L>−1 and ε. This is harmless (m7): (7.2) is an identity on the whole of 𝔏, it is derived from real L, and everything after it may be done on the smaller domain. For fixed Re L that domain is an interval in Im L with an end point continuous in Re L, so it is connected; this is all that is needed for r_0, r_1 and r_d. All regimes have Im L→+∞. The sets {K^{-1}≤|tL³|≤K} and 𝔏_K remain intervals in Im L for fixed Re L→−∞, because on them |L|≫|Re L|, and Im L>−½ then forces Im L>0. The restriction |λ|<ε/2 is covered by "λ small".
*Sentence to add after (7.2):* "From now on 𝔏 denotes the smaller domain of Proposition 6.3 (ε/2 instead of ε, Im L>−½)."

*(6.20)* enters Part 7 only through Proposition 6.3, ff-block, Case II, with the error O(|t|⁴|log|t||^c), uniformly for |t²L|<ε/2. I went through its new proof in both zones |t|≤1/(2|L|) and |t|≥1/(2|L|) and found no error. In every regime the error is small against the order that is used:

| regime (Case II) | used in | zone | order compared in the ff-block | t³𝓚(t²L) |
|---|---|---|---|---|
| \|L\|=\|t\|^{-θ} | 7.4, 7.6, 7.7, 7.10(a) | \|tL\|→0 | down to \|t\|³\|L\|^{-1} | O(\|t\|⁵\|L\|), negligible |
| 1/(tL²)=σ | 7.9(b) | \|tL\|→0 | \|t\|³ | o(\|t\|³) |
| \|tL³\| between K^{-1} and K | 7.10(b) | \|tL\|→0 | \|t\|² | negligible |
| 𝔏_K | 7.10(c) | both | \|t\|² | O(\|t\|³) |
| t²L=λ | 7.5, 7.9(a), 7.9(b), 7.10(e) | \|tL\|→∞ | \|t\|³, λ fixed | full 𝓚(λ) |

In Case I the error O(|t|³|log|t||^c) is small against t³L (7.7) and against t²λ (7.5, 7.8, 7.10(d)). So Part 7 uses the new forms correctly in all regimes.

### E. Tests for version 2 (evidence, not proof; the programs are in `checks/independent-proof-square-audit-d/`)

1. `test_gprime.py`: the coefficient of δ in the exact Schur complement, for random data in both Cases, g=2 and g=3, with 𝓖_a, 𝓖_b or both present, in the regimes |L|=|t|^{-1/8}, tL²=1, tL=0.05, t²L=0.05. The remainder after G+tG_1, divided by the bound of C, stays bounded in every block and tends to a constant in the ff-block.
2. `fcoins_v2.py`: my computation of the table of 8.5 (Section 6) with exactly the vectors and row scalings that version 2 states. All 66 printed non-zero numbers (real and imaginary parts) agree within one unit of the last printed digit, and 65 of them are the correct roundings. The exception is F_2 (12) at [B<]: the value is −0.00413794948…, the table has −0.0041380 instead of −0.0041379. This has no influence. The computation has high precision but is not certified; the certified check is the task of auditor E.
3. `v2_checks.py`: the exact values of m at the six coins of (A), (B); sample points of the regimes |L|=|t|^{-1/40}, tL²=1, tL³=1, t²L=0.02 with Im L>0 in the smaller domain, with the size of the error of Proposition 6.3 against the order that is used.

**Not covered in version 2:** the changes in Parts 0–6 (apart from the reading of (6.20) named in D) and in 8.2, the programs, and the tests reported in 9.4.
