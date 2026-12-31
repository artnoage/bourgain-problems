*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is `INDEPENDENT-PROOF-TRIANGULAR-2.md`, the whole text. The report lists eleven points. F1 to F9 are carried out in the published version, with the words of the report; F10 and F11 ask for no change. sha256 of the original report: `0545bb82b4c72719d62e51469abaed28f5de11488aa62ac68f3faeb6a13cf39b`.*

# Audit of the independent proof that R(C) has three different eigenvalues for almost every coin

## 1. Verdict

**The whole text: VALID.** The proof is complete. I re-derived every lemma, proposition and theorem line by line, checked every polynomial identity with a computer algebra system, attacked the delicate statements numerically, and found no gap and no false step. Every step is proved in the text or is a named textbook theorem, so the text can serve as a confirmation on its own. Section 2 lists eleven points. They concern wording, one wrong last digit in a remark, and a few one-line details. No statement and no step of the proof has to be changed, so I do not use the label VALID WITH MINOR FIXES for the whole. The three points that correct a sentence (F1, F8, F9) lie outside the proof.

**Version.** The object is the final version of the author, 49037 bytes, sha256 `ae8c31344aecc638ef372d23c188c2ae5e92c61af3b5aa7b99df7c7df8d56e2f`. The author had not changed it by 21:44 UTC on 30 December 2026.

**Independence.** I opened no other text on this question: not the other texts on Problem P303, not the reports of other agents that worked for the author, not the earlier proof in the public repository. Nothing below was filled in from another text. Where I add a detail or an argument, I say that it is mine.

| Item | Verdict |
|---|---|
| Section 0: definitions, statement | VALID |
| (1.1), (1.2), (1.3) | VALID (one line could be added, F2) |
| 1.2 symmetries (a)–(d) | VALID |
| 1.3 zero sets of real-analytic functions | VALID |
| Lemma 2.1, Lemma 2.2 | VALID |
| Description of the critical zeros, (2.1), (2.2) | VALID |
| Lemma 2.3 | VALID |
| Lemma 3.1 | VALID |
| Lemma 3.2 | VALID (F3, F6: details could be added) |
| Lemma 3.3 | VALID (F7: a detail could be added) |
| Lemma 3.4 | VALID |
| (4.1), (4.2), Lemma 4.1, Lemma 4.2 | VALID |
| Proposition 4.3 (Steps 1–4) | VALID |
| Lemmas 5.1, 5.2, 5.3, 5.4 | VALID |
| Lemma 5.5 | VALID (F4: an explicit formula could be added) |
| 6.1, 6.2, 6.3 with (6.1), (E1)–(E3), (6.2) | VALID |
| 6.4 with (6.3), Lemma 6.1 | VALID |
| Proposition 6.2 and the program in the Appendix | VALID |
| Theorem (i), (ii), (iii) and its consequence (Section 7) | VALID |
| Sections 8 and 10 (statements about the result and the literature, not part of the proof) | VALID WITH MINOR FIXES (wording only: F8, F9) |

## 2. Findings

All of them are cosmetic.

**F1. Wrong last digit.** Place: "Idea" in Section 0 and the last sentence of 6.5. The largest eigenvalue of R(C♭) is 0.432751…, so the rounded value is 0.4328, not 0.4327. Both places are remarks that the proof does not use. Correction: replace 0.4327 by 0.4328 twice.

**F2. Boundary values of M.** Place: (1.3), "boundary values from |z|<1, wherever they exist". It is not said that they exist almost everywhere. Text to add: "det M(z)^{-1}=det(1−a(z)) is bounded and analytic in the disc and equals 1 at z=0, so its boundary values are different from 0 almost everywhere. Hence M_+ exists almost everywhere and M_+^{-1}=1−a_+." The Theorem does not depend on this line: it needs (1.3) only for coins in 𝒢 and for the coins C_\*. They have finitely many critical angles, and Lemma 3.1 gives M_+ outside a finite set.

**F3. Domain of an analytic continuation.** Place: Lemma 3.2, Step 3, "(principal branches; analytic continuation from a_1,a_2>0)". Text to add: "Both sides are holomorphic on the connected set of all (a_1,a_2) with arguments in (−1,π) and |arg a_1−arg a_2|<π, because there 0 is not on the segment [a_1,a_2]; they agree for a_1,a_2>0."

**F4. The function ε(k).** Place: Lemma 5.5, "As 𝒟° is open, there is a continuous function ε". This is true, but no reason is given. Explicit choice: let d(k)>0 be the distance in V×V from W(k) to the complement of 𝒟°, and put ε(k)=½·min{1, 1−k, d(k)/|W(k)|}.

**F5. List of the walls.** Place: "Idea", "the walls are six hyperplanes through 0 and one star-shaped surface around 0". The boundary of the set 𝒟° (condition (G1)) is also a wall. Correction: add "and the boundary of the star-shaped set 𝒟° of the moduli of all coins with (G1)". The proof itself treats this wall correctly (Lemma 5.2).

**F6. Order of the choices.** Place: Lemma 3.2, the claim and the first sentence of Step 3. Text to add: "First r_1 is fixed, then s_0, then τ_0 and the neighbourhood of C_0", and "the Jacobian determinant of β↦Ψ_{s_0}(β;τ,C) is also holomorphic in (τ,C)". No constant is used before it can be chosen; see 3(c).

**F7. Gluing of the local functions.** Place: Lemma 3.3, J_i, "agree on overlaps, since they agree for Im θ>0, C∈U(3)". Text to add: "The neighbourhoods are taken as products of a disc around a real point and a ball ‖H‖<r. Then each nonempty overlap is convex and contains points with Im θ>0 and Hermitian H."

**F8. Section 8(e).** "Nothing is claimed on R at the coins outside 𝒢, except continuity …". But C♭ lies outside 𝒢, and Proposition 6.2 makes a claim on R(C♭). Text to add: "and except the coins E_1ΠC♭Π^{-1}E_2, for which R has three different eigenvalues by Proposition 6.2".

**F9. Section 10, last item.** The list of facts used without proof is not complete. It should also name Lebesgue's density theorem (used in 1.3) and dominated convergence (used in Lemma 3.4).

**F10. Letters with several meanings.** N (adjugate; the matrices N_±), K (integrand; Taylor kernel; a function in 6.3), H (logarithm of the coin; even part of h; n^Thn), h, k, q and r_1 (radius; root of a polynomial in Step 3 of 4.3). I found no place where this causes an error.

**F11. Remark, no change needed.** In Lemma 6.1 the bound |Γ|=O(|1+w|^{−1/3}) is correct but not sharp. The leading terms of −ωF and −(1/3)∫_ω^1F dω cancel, and Γ is bounded, with Γ(1)=1/2 and Re Γ(−1)=−1. This agrees with the total variation 3/2.

## 3. Seven groups of questions, (a) to (g)

**(a) Section 1.** The order of the factors in PUⁿP=Σ(PU^{n−j}P)a_j is right, because the first return acts first; so M−1=Ma and a=1−M^{-1}. The identity X+X\*−1=(1−|z|²)XX\* follows from (1−zV)(1−z̄V*)=1−zV−z̄V*+|z|². In 1.2(a) any cube root λ is allowed, because a rotation of z does not change the integral (1.3). In 1.3 the cone {|F_m(ξ)|≥η|ξ|^m} contains an open set of directions for small η, so its share of a ball does not depend on the radius, and the contradiction with density one is correct.

**(b) Section 2.** The zero set, "critical" and "nondegenerate" are well defined modulo 2π, because θ→θ+2π and the other branch of φ only change the sign of p̃. If C_jj=0 then γ_j is arbitrary; this is harmless. Lemma 2.2 covers multiple eigenvalues: if 1 is an eigenvalue of multiplicity 2 or 3, all products ∏_{j≠i}(1−λ_j) vanish, so adj(1−V)=0 and all first derivatives of p vanish. (2.2) was recomputed by hand and by computer.

**(c) Section 3.**

*Lemma 3.1.* c_1 and c_2 are the real parts of the mean values of ∂_θp̃ and dp̃(𝒳) on the segment from (Re θ,β) to (θ,Ψ_s(β)). At the base point they are real and have the same strict sign at each point of the compact set Z. The sign may change from one component of Z to another; only the agreement at each point is used. The homotopy is one of closed tori, so Stokes' theorem has no other boundary terms, and a holomorphic form of top degree is closed. After s_0 is fixed, only p≠0 on a compact set is needed, so the right side is holomorphic for all complex (θ,C) near (θ_0,C_0).

*Lemma 3.2.*

- **Map of the torus, smoothness.** Ψ_s(β)−β=(1−χ)is𝒳+χ·(B(T_st(β);τ,C)−β) is a small function on 𝕋² with values in C², so Ψ_s is a map of the torus. On the support of χ one has |T_st|≤√(1+s²)·|t|<r_1 for small s, so B is defined there. Where χ changes, Ψ_s is a combination of two smooth functions with smooth weights, so it is smooth. On the support of χ also χ_1=1 and 𝒳=𝒳_loc, so both definitions agree to first order in s.
- **Homotopy (A).** This has to be proved also for |t|≤r_1/3, and the text does it. On Z_1 one has c_1=c and c_1+c_2=(1−χ)c+χv*. Both have the strict sign of c, and Z_1 is compact.
- **Homotopy (B).** The two terms Im τ·(c_1+c_2) and s·c_3 have the same sign. So no relation between s_0 and τ_0 is needed, and there is no circular choice.
- **The path (1−k)β+kΨ_0(β;Re τ,C).** It moves only points of the support of χ, by small real vectors. For real β and Im θ>0 the matrix e^{iθ}D(β)C has norm less than 1, so p≠0 for every k.
- **Step 3.** The even part of a power series in ϱ is a power series in x=ϱ², so H(x,e;τ,C) is holomorphic for |x|<r_1²/(1+s_0²). This disc contains [0,r²] and x*=−τ/Q(e). On the whole path Re(−i(τ+xQ))=Im τ+2s_0x>0, so the principal logarithm is the right one. At x=r² it stays holomorphic for small complex τ.
- **Rank of ℬ(0,C) for complex C.** p(ϑ(C),β^c(ϑ(C),C),C)=0 is an identity between holomorphic functions of H. So N is the adjugate of a singular 3×3 matrix also for nonunitary C, and its rank is at most 1.
- **b≠0.** At the critical zero g≠κ, so ∂_θp̃≠0 and 1 is a simple eigenvalue (Lemma 2.2). I made the formula explicit: ℬ(0,C_0)=−(f/(2π√|e_2(s)|))·adj(1−V)/ϖ, with f=sgn(Hess p̃) if e_2(s)>0 and f=−i·sgn(∂_θp̃) if e_2(s)<0. It does not depend on s_0, as it must be. It gives |b|=3|g−κ|/(4π√|e_2(s)|), which is finite and nonzero exactly at nondegenerate critical zeros, and it agrees with the numerical values.

*Lemma 3.3.* Inequality (1.2) is used only at the unitary coin C_0. It shows that b·det(𝒜_0|\_{u^⊥}) is not zero. This number is the limit of the denominator for (τ,C)→(0,C_0), where C may be complex, so the bound for the inverse holds in a complex neighbourhood. The rank bound for complex C is needed exactly here, to remove the terms with ℓ² and ℓ³. For fixed real τ≠0 the function G(H^\*)^\*G(H) is holomorphic and extends K. The moving end points ϑ_i(C)±τ_0 are real for unitary C and holomorphic in H, and the affine substitution removes them.

*Lemma 3.4.* For a fixed θ that is not critical for C_♯, Lemma 3.1 gives M_+(θ,C_n) for all large n and its convergence. The bound ‖K‖≤4 gives dominated convergence.

**(d) Section 4.** Lemma 4.2 is correct in all cases, including v_a=v_b, and μ is continuous because it is locally bounded with closed graph. In Proposition 4.3, (G3) is used in Steps 2 and 4, (G4) in Step 3, (G2) and the nonzero diagonal in Step 4. Identity (4.3) and the algebra of Steps 3 and 4 hold (computer algebra).

All sign cases of Step 4 were checked with Gröbner bases, without the substitution m_j of the text. For D≠0 the system has no solution, even over C and without the third equation of (4.4). For D=0 there are 2×8 sign patterns: the 14 patterns with some s_j'=−s_j≠0 are impossible under (G2). In the pattern s'=s, κ'=−κ one gets κ=0, where the two zeros coincide, or e_2(s)=κ², and then y_0=y_1 or y_0=y_2. So every coin with a degenerate critical zero, or with two critical zeros at one angle, violates (G2), (G3) or (G4) or has a zero on the diagonal.

Numerical attack: for 64000 Haar random coins I computed all critical zeros. Modulo the shift θ→θ+2π/3 there are always 6 for Φ<1 and 4 for Φ>1, all nondegenerate and at different angles. A missing wall would show up as near-degeneracies far from the listed walls, and there are none: if |Φ−1|, all |x_i−x_j| and all |y_i−y_j| are at least 0.06, then |e_2(s)|≥0.065, |g−κ|≥0.055, and the critical angles have distance at least 0.0095. In all coins the distance is at least 0.53·min(|Φ−1|^{3/2}, (x_i−x_j)², (y_i−y_j)²). A direct Newton search in (θ,β) for 40 coins found the same zeros.

**(e) Section 5.**

- *5.1.* The construction of N_± is correct, and both are continuous because no entry vanishes on 𝒟°. (c) was confirmed by computer algebra.
- *5.2.* In (0,t_1) all L_j are positive, so two triangle equalities cannot hold together. At every zero of f the derivative of the vanishing factor has a strict sign. No uniformity is used, so close triangle equalities or small entries do no harm. At t_1 an entry vanishes and f≤0.
- *5.3.* f=4(gh+ek)² was confirmed. The remark after the lemma is also true and gives a second proof, see Section 5 below.
- *5.4.* The use of Sard's theorem is correct: the image of Λ contains the open set 𝒟°, so the rank is 4 somewhere.
- *5.5.* The path stays in the sector, in 𝒟°, and on its side of Φ=1; the lift starts at C_0; the phases of the limit coin are computed correctly.

Numerically I followed the path for 432 random coins from all 144 components of 𝒢 (36 sectors, two sides of Φ=1, two orientations). (G1)–(G4) hold along every path, and the limit is C♭ up to phases and a simultaneous permutation, with error 5·10⁻¹⁶.

**(f) Section 6.**

- *6.1.* Correct. Both cases occur, so the critical angles of C♭ are exactly those with e^{3iθ}=±1.
- *6.2 and 6.3.* All entries of M, the formula for W², ∂_ωW, (E1)–(E3), the residue −1/9, the differential equations and the hypergeometric equation were confirmed by computer algebra. The text shows through W that Y is single valued and without zeros in the annulus |w|<|ζ|<1. I also located the branch points numerically for 20000 values of w: h=ω and exactly one zero of 4h³−3h−ω have |ζ|≤|w|, the two others have |ζ|≥1, in agreement with the text.
- *6.4.* The recursions agree with the closed form up to w^14, and the exact simulation of the walk agrees with them for all 90 steps. In Lemma 6.1 the phase of (1−st)^{−1/3} on the upper side of the cut, the substitution, the monotonicity and the total variation 3/2 are correct.
- *6.5.* Every sign in the variational bound is correct. ϱ≥0 is used once, for the vector u−ψ. M∈H² is enough because u is bounded and ψ is a polynomial: V=(M−1)ψ lies in H², so ∫⟨V,u⟩ converges absolutely and Parseval's formula applies, and ∫⟨ψ,ϱψ⟩ is finite.
- *Appendix.* The program is a faithful transcription. All roundings go upwards: `up` is an upper bound of the square root, S3>√3/π, C3>3/π, and the final bound increases in ε and κ_0. The extracted program gives the printed output, and the rounded numbers quoted in the proof of Proposition 6.2 are right (for ξ=v exactly computed: κ_0=0.012998, ε=0.099898, upper bound 0.283526; for ξ=ν: 0.008917, 0.089309, 0.196003).
- *Own program.* It gives R_νν∈[0.147919, 0.196002], R_vv∈[0.220283, 0.283525], R_nn≥0.331379, in agreement with Proposition 6.2.
- *Return amplitudes.* An exact rational simulation of the walk with coin C♭ gives a_1,…,a_90 equal to the coefficients of 1−M^{-1} from (6.2) and (6.3), exactly. For example a_3=(1/27)[[8,−4,10],[−4,8,10],[−2,−2,8]].

**(g) Sections 7, 8 and 10.** The argument by contradiction in (iii) is correct. It uses only the continuity of R at C_\*, not analyticity. U(3) is second countable, so 𝒢 has countably many components. Sections 8 and 10 are correct up to F8 and F9. I opened both cited preprints: the quotations, page numbers, version dates and numerical values are right. With the conventions of the text my own computation gives 0.8017, 0.2412, 0.2412 for the hexagonal Grover coin (the paper has 0.8017, 0.2411, 0.2411), so the walk of the text is the hexagonal walk of the paper.

## 4. Second derivation of Lemma 3.2 (mine)

This proof uses one global vector field and no cut-off functions. Notation as in Step 1 of the text: β^c, ϑ, v_1, v*. Let v*>0; otherwise replace φ by φ+2π. Let H_0 be the Hessian of p̃(θ_1,·,C_0) at β*, a real invertible symmetric matrix, and m_0>0 the smallest eigenvalue of H_0². Put c(β)=∂_θp̃(θ_1,β,C_0) and

- 𝒳=c·∇_βp̃(θ_1,·,C_0), a real vector field on the whole torus with 𝒳(β*+x)=v*H_0x+O(|x|²);
- b(σ,C)=β^c(ϑ(C)+σ,C)−β*, holomorphic, b(0,C_0)=0, real for real σ and unitary C;
- Ψ_s(β;σ,C)=β+b(σ,C)+is𝒳(β), a map from 𝕋² to the complex torus.

**Claim.** One can choose first ρ>0, then s_0∈(0,1], then τ_0 and a neighbourhood of C_0 such that the following holds. Let C∈U(3) be in this neighbourhood and τ=τ'+iτ'' with τ' real, τ''>0, |τ|<τ_0. Then p̃(ϑ(C)+τ,·,C) has no zero on

- (a) β+k·b(τ',C), 0≤k≤1;
- (b) Ψ_s(β;τ',C), 0≤s≤s_0;
- (c) Ψ_{s_0}(β;τ'+ikτ'',C), 0≤k≤1.

*Proof.* (a) is clear, because the points are real and Im θ>0.

*Points β=β\*+x with |x|<ρ.* Let p̂(τ,C;ζ)=p̃(ϑ(C)+τ, β^c(ϑ(C)+τ,C)+ζ, C)−τv_1(τ,C). This function is holomorphic, real for real arguments and unitary C, and vanishes to second order at ζ=0. In (b) and (c) the value of p̃ is τv_1(τ,C)+p̂(τ,C;ζ) with ζ=x+is𝒳(β*+x)+w, where w=b(σ,C)−b(τ,C)=O(τ'').

Put η=ρ+τ_0+|C−C_0|. The function τv_1(τ,C) is real for real τ and its derivative is close to v*, so Im(τv_1)≥½v*τ'' for small η. Integrate the derivative of p̂ along the segment from the real point (τ';Re ζ) to (τ;ζ). With ∂_τp̂=O(|ζ|²), ∂_ζp̂=H_0ζ+O(η|ζ|) and |ζ|=O(|x|+τ'') this gives

 Im p̂ ≥ s·v*|H_0x|² − K_1(sη|x|²+ητ''),

where K_1 does not depend on s∈[0,1], ρ, τ_0 or C. Hence for small η

 (\*) Im p̃ ≥ ¼v\*τ'' + ½s·v*m_0|x|² > 0.

This fixes ρ and gives first upper bounds for τ_0 and |C−C_0|.

*Points with |x|≥ρ.* Write Im p̃(ϑ(C)+τ'+iλ_1, β+b(τ'+iλ_2,C)+is𝒳(β), C)=λ_1c_1+λ_2c_2+sc_3 with continuous c_i. At the base point c_1=c and c_3=c|∇_βp̃|². All zeros β of p̃(θ_1,·,C_0) with |x|≥ρ are noncritical, so by Lemma 2.2 c_1 and c_3 are nonzero with the same sign there. Choose s_0 so small that this holds near these zeros for all parameters up to s_0, and that |p̃| is bounded below elsewhere. This gives (b), where λ_1=τ'' and λ_2=0. In (c) one has λ_1=τ'', λ_2=kτ'', s=s_0. Now choose τ_0, depending on s_0, so small that |τ''c_2|≤½s_0|c_3|. This gives (c). ∎

By Stokes' theorem M(e^{i(ϑ(C)+τ)};C)=(1/4π²)∫_{𝕋²}Ψ_{s_0}(·;τ,C)^\*((N/p)dβ_1∧dβ_2). At (τ,C)=(0,C_0) one has p≠0 on Ψ_{s_0}({|x|≥ρ}), so this part of the integral is holomorphic in (τ,C) near (0,C_0).

*The part |x|<ρ.* Here ζ=x+is_0𝒳(β*+x) does not depend on (τ,C). Let t(ζ;τ,C) be the Morse coordinate, p̂=v_1·q(t), t(0;τ,C)=0, with real linear part A at the base point, det A>0. Put ε=diag(ε_1,ε_2); then H_0=2v*A^TεA. Let G(x;τ,C)=t(ζ;τ,C). With y=Ax the surface at the base point is

 G(x;0,C_0)=(1+iP'ε)y+O(|y|²), P'=2s_0v*²AA^T positive definite.

Let T=1+is_0ε (the T_{s_0} of the text) and G_k=(1−k)G+kTy, 0≤k≤1. With P_k=(1−k)P'+ks_0 one finds at the base point

 Im q(G_k)=2(εy)^TP_k(εy)+O(s_0|y|³) ≥ c_0s_0|x|²

if ρ was chosen small enough; this bound for ρ and c_0>0 do not depend on s_0. For (τ,C) near (0,C_0), real or complex, G_k still vanishes at x=0. So q(G_k) changes only by O((|τ|+|C−C_0|)|x|²), and Im q(G_k)≥½c_0s_0|x|². Hence τ+q(G_k)≠0 for Im τ>0. By Stokes' theorem the integral over G_0 equals the integral over G_1 up to an integral over [0,1]×{|x|=ρ}. There |q|≥½c_0s_0ρ², so this term is holomorphic in (τ,C) near (0,C_0). What remains is

 (det T/4π²)∫_{A{|x|<ρ}} h(Ty;τ,C)/(τ+q(Ty)) dy

with the function h of the text. This is the integral of Step 3 of the text with an ellipse in place of the disc. In polar coordinates y=ϱe the upper limit r² becomes r(e)² with r(−e)=r(e), and nothing else changes. So (3.1) holds with the same ℬ. ∎

The inequality (\*) and the resulting formula for M were tested numerically at two extrema and two saddles. (\*) holds with a margin of at least 1.67, and the deformed integral agrees with M up to errors between 3·10⁻¹⁴ and 3·10⁻⁵.

## 5. Second derivations of Lemma 5.5 and Lemma 5.3 (mine)

**Lemma 5.5, for all components at once.** Let 𝒦 be a sector and Σ={X∈𝒦: Φ(X)=1}. Σ is path connected, because it is the image of the convex set 𝒦 under X↦X/Φ(X). By Lemma 5.3, Σ⊂𝒟°. By Lemma 5.2 and because 𝒟° is open, {t>0: tW∈𝒟°}=(0,r(W)) with r(W)>1 for each W∈Σ. Therefore

 𝒦∩𝒟°∩{Φ<1}={tW: W∈Σ, 0<t<1}, 𝒦∩𝒟°∩{Φ>1}={tW: W∈Σ, 1<t<r(W)}.

The first set is connected. The second one is connected too: r is lower semicontinuous because 𝒟° is open, so r−1 has a minimum m>0 on each path in Σ. To join t_1W_1 and t_2W_2, take a path in Σ from W_1 to W_2, go along the first ray to (1+m/2)W_1, then along the path multiplied by 1+m/2, then along the second ray to t_2W_2. Both sets have Σ in their closure. The point (x*,0) of the text lies in the closure of Σ, so it lies in the closure of both sets.

By Lemma 5.1(b) the coins over each of these sets are E_1N_+(B)E_2 and E_1N_−(B)E_2. They form two connected open sets, distinguished by the sign of Im(C_00C_11·conj(C_01C_10)). By compactness each contains in its closure a coin with the moduli of C♭, and the last paragraph of the proof in the text gives its phases. ∎

This proof does not need the function ε(k). It also shows that 𝒢 has exactly 36·2·2=144 components.

**Lemma 5.3.** Let C_ij=r_{j−i}+i·s_{−i−j} as in the remark after the lemma. The diagonal entries of CC* are e_1(r)²+e_1(s)²=1. For i≠i' the real part of the entry is e_2(r)+e_2(s)=0. Its imaginary part is Σ_j s_{−i−j}r_{j−i'}−Σ_j r_{j−i}s_{−i'−j}, and both sums are equal (substitute j→j+i−i' in the second one), so it is 0. So C is unitary with |C_ij|²=B_ij. Modulo the relations e_2(r)=e_2(s)=0 and e_1(r)²+e_1(s)²=1 one has Im(z_0·conj z_1)=gh+ek for z_j=C_0j·conj(C_1j) (computer algebra). By the formula of Heron f=4(gh+ek)², without Lemma 5.1(c). ∎

## 6. Computations

Scripts and outputs are in `checks/independent-proof-triangular-2-audit/`; the file `README.md` there gives the commands. They are cross-checks, not part of the proof, except the exact identities and the exact rational bounds.

| Script | What it does | Result |
|---|---|---|
| `cas1.py`, `cas2.py` | all identities of Sections 2, 4, 5 and 6 | all confirmed |
| `groeb.py` | Step 4 of 4.3, all sign cases, by Gröbner bases | confirmed |
| `lemma53_second.py` | second proof of Lemma 5.3 | confirmed |
| `walk_exact.py` | exact simulation of 90 steps with coin C♭ | PUⁿP and a_n equal (6.2), (6.3) exactly |
| `mybounds.py` | own exact bounds for Proposition 6.2 | confirmed |
| `gammacheck.py` | boundary values of F and Γ, total variation | confirmed |
| `crit.py`, `crit_final.py`, `crit_direct.py`, `seed6.py` | all critical zeros of 64000 random coins; direct search for 40 coins | no counterexample to 4.3 |
| `path55.py`, `star.py` | path of 5.5 in all 144 components; 2·10⁶ rays for 5.2; 20000 points for 5.3 | confirmed |
| `deform.py` | the glued deformation of Lemma 3.2 as written, 2 extrema and 2 saddles, C≠C_0, complex τ | p̃≠0 on all homotopies; integral equals M up to 2·10⁻⁹ … 4·10⁻⁵ |
| `deform2.py` | my deformation of Section 4 | confirmed |
| `logcoef.py` | coefficient of the logarithm against the explicit formula | confirmed, rank 1 |
| `complexC.py` | Lemma 3.3 for nonunitary coins, ‖C*C−1‖ up to 0.04 | ‖M_+‖ grows like the logarithm, ‖M_+^{-1}‖ stays below 2 |
| `endtoend.py`, `refine31.py` | four generic coins, all 20 critical angles: M_+ at real θ from deformed tori; fit of (3.1) with the same 𝒜, ℬ for τ>0 and τ<0; then R from (1.3) against R of the walk (420 steps) | (3.1) holds with residual below 10⁻⁴, in 18 of the 20 cases below 10⁻⁵ (four cases needed a finer grid); both values of R agree up to 4·10⁻⁵ … 2·10⁻⁴, the size of the truncation error |
| `comps.py`, `contin.py` | a coin with three different eigenvalues in each of the 144 components; R along the path of 5.5 | smallest gap found 0.0147, truncation error at most 0.002; eigenvalues converge to those of C♭ from both sides of Φ=1 |

In 57 of the 64000 coins, and in one more coin met later, my first search grid missed a close pair of critical zeros. These coins lie next to a wall. A finer grid found the missing pair in every case.

## 7. Limits of this audit

- The standard theorems quoted in Section 10 of the text and in F9 were used, not proved. Their hypotheses hold at each place where they are used.
- I read the cited papers only as arXiv preprints, like the author.
- I cannot check that the text was written without knowledge of other proofs, nor the sentence on the work of L. Eriksson.
