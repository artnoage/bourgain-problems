*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is `INDEPENDENT-PROOF-SQUARE.md`, Part 6 and its use in Part 7 and in Section 8.4. The report lists seven points of version 1, F1 to F7, and four remarks, R1 to R4. An addendum is about version 2, the final version of the author, who has repaired F2, F3, F7, R2 and parts of F1 and R1 himself; it adds one point, F8. All other points and remarks, F8, the additions that the addendum advises in A.2 and A.5, and the note on Remark 1.5 in Section I.3 are carried out in the published version. sha256 of the original report: `4664bca98682ce5eaeda8d434c20371832f4925baace3cad4059a78282989c9e`.*

# Audit by auditor C: Part 6 ("Pair walls: the monodromy of R and its expansions") and its use in Part 7 and Section 8.4

**Object A** (audited line by line): an earlier version of the text that ended with Part 6, 68456 bytes, sha256 `c8eab6169ec3adc23c9f21f6ed81585721f1157b888a2c167df4e4a12904ae1b`.
**Object B**: the first complete version of the text (version 1, Parts 0–9), 101948 bytes, sha256 `eba5b190c5b00cf1759875d0a9322ffe027b299258e53cfe536d91262f422f84`.
Both checksums were recomputed by me and are right.

## Result

* **Part 6: VALID WITH MINOR FIXES.** No gap. Six findings (F1–F6); each is repaired completely in a few sentences, and no formula (6.1)–(6.19) changes.
* **Diff:** Part 6 of object B is identical with Part 6 of object A (69 lines); Parts 0–5 are identical too.
* **Part 7 uses Part 6 exactly as it is proved: VALID**, in all regimes of L that occur (list in II.3).
* **Section 8.4, table for Φ₃, Φ₄, Φ₅: VALID.** It solves the difference equation of 6.4 (a); recomputed exactly.
* **Section 8.4, local data in Case II: VALID WITH MINOR FIXES** (F7: the forms are computed in the constant frame F(0), while (6.18) is written in the moving frame F(t); β_j, 𝔎_k, 𝔅 and all numbers in 8.5 are the same in both frames; one sentence has to be added).

**Independence.** Parts 0–5 were read and their statements taken as given. No other text on this question was opened: not the public repository, not the working notes of the author, no report of another agent. The verdicts and derivations of Part I were finished before Parts 7 and 8 were opened (the tests I.6, items 2 and 3, and the cosmetic note on Remark 1.5 in I.3 were added later). The author's programs, which belong to object B, were read, and run in a private copy, only for Part II and only after my own computation of the same quantities. Nothing was filled in from another text; arguments that are mine are marked "(mine)". Numerical evidence is kept apart from the proofs (I.5, I.6, II.4 to II.6).

**Not audited by me:** the statements of Parts 0–5 (taken as given); in Part 7 the algebra of 7.4–7.10, except where it uses Part 6; 8.2, the proof of (8.4), the ball arithmetic of the certificates; Part 9.

---

# PART I. Part 6

## I.1 Verdicts

| Statement | Verdict |
|---|---|
| 6.1: (6.1), V(t), F(t), (6.2), Re D₀ ≥ ½, (6.3), α₁=α₂=0 in Case II | VALID |
| (6.4), (6.5) and **Lemma 6.1** (continuation, loop formula) | VALID (F4 cosmetic) |
| (6.6), (6.7) | VALID |
| **Lemma 6.2** | VALID |
| (6.8), (6.9)–(6.12), asymptotic series of δ_i | VALID WITH MINOR FIXES (F1; F6 cosmetic) |
| 6.4 (a): (6.13), (6.14), Φ₃ | VALID (F5, F6 cosmetic) |
| 6.4 (b): (6.15) | VALID |
| 6.4 (c): (6.16) and its error term | VALID (F3, one line of reason is missing) |
| 6.4 (d): (6.17), δ₃^ff=O(\|L\|⁻³), (6.18), (6.19) and its error terms | VALID (F3) |
| 6.4 (e): traces, signature (1,1) | VALID |
| **Proposition 6.3** | VALID WITH MINOR FIXES (F2) |
| **Part 6 as a whole** | **VALID WITH MINOR FIXES** |

Inputs from Parts 0–5 which Part 6 really uses: (0.1), (0.3); the proof of Theorem 1 (the part of the period away from the event is analytic in t); (1.4), (1.5), Remark 1.5; Lemma 2.3 (the difference of the two energies is a parameter on a transversal curve); Lemma 4.2 (both points are saddles or both are extrema: this is what makes d̄₁d₂ real in 6.4 (e)); (4.5) and q=0 in (C0).

## I.2 Findings

**F1. Section 6.3, line before (6.11), "for (t,2L)∈𝔇". Harmless.** (t,2L)∈𝔇 only gives Re L<−1/(2ε), where the bounds of Lemma 6.2 are not claimed. *Corrected text:* "for (t,L)∈𝔇 with ε/2 instead of ε" (this is the domain used in Proposition 6.3). Remark: in Case I the Cauchy radius ε/(2|L|) is also the largest admissible |t|; the remainder estimate is then the maximum principle for t⁻³(Δ−tδ₁−t²δ₂), so nothing is lost.

**F2. Proposition 6.3, "for L∈𝔏 …, uniformly", and its proof, "with a slit at distance ≥c|t| from t". Harmless.** 𝔏 is given by Im L>−1 and the slits by φ₀∈(−1,1). If Im L→−1, no slit with φ₀∈(−1,Im L) has distance ≥c|t| from t with a fixed c; so the error constant is not uniform up to the edge Im L=−1. *Corrected text (complete repair):* state the proposition for Im L≥−½; this domain is still connected and contains real L and all regimes of Part 7. Or: let t rotate in Lemma 6.1 from arg t=−2 to 2π+2 (nothing changes, since t meets the left path only at arg t=±π), so that 𝓡 is defined for Im L>−2, and take φ₀∈(−2,1). *To be added:* the polynomial does not depend on φ₀, because two polynomials of degree J in t which differ by O(|t|^{J+1}|log|t||^c) on a common sector are equal.

**F3. Section 6.4 (c), "By the proof of Lemma 6.2, 𝔤_f=F𝒟D₀+O(|t|+1/|L|), with ∂_{ℓ₁}𝔤_f=…, errors O(|t|(|t|+1/|L|))", and "As in (c)" in (d). Exposition.** Cauchy's estimate applied to the error O(|t|+1/|L|) alone gives only O(|L|⁻¹(|t|+1/|L|)) for the derivatives, which is not enough when |t||L| is small. The claim is true because by (6.8) the error carries the factor |t||L|. *Text to be added (mine):* "Let b₀=ℓ₁sc₁(0,0)+ℓ₂(s−t)c₂(0,0) and 𝒟=(D₀+ℓ₁sα₁+ℓ₂(s−t)α₂)⁻¹=(D₀+F^\*b₀)⁻¹. On the polydisc 𝒩=F𝒟F^\*+O(|t|+1/|L|) and the bracket in (6.8) is b₀+O(|t|+|t|²|L|)=O(|t||L|); since F𝒟F^\*b₀=F−F𝒟D₀, (6.8) gives 𝔤_f−F(t)=F𝒟D₀−F+O((|t|+1/|L|)|t||L|), and Cauchy's estimate with radius c|L| gives the errors O(|t|(|t|+1/|L|)) for the derivatives." In Case II the same is needed for the F-part of 𝔤_f; it is carried out in I.3 (d) and gives exactly the error terms of the text.

**F4. Lemma 6.1, statement. Cosmetic.** The equation 𝓡(L+2πi)−𝓡(L)=Δ(e^L,L) holds for L, L+2πi∈𝔏. (If L+2πi∈𝔏 and Im L>−1, then L∈𝔏, because |L+2πi|≥|L| for Im L≥−π.)

**F5. Section 6.4 (a), "Φ₄,Φ₅ are explicit bilinear expressions in G_W, A', 1/d_j". Cosmetic.** They are linear in G_W, but Φ₅ contains terms of second degree in (A',A'^\*). *Corrected text:* "explicit polynomial expressions".

**F6. Notation. Cosmetic.** In 6.4 (a) D̄(m)=diag(d̄₁m₁,d̄₂m₂) is not introduced. In the line before (6.8), "(M_reg+ℓ₁a₁+ℓ₂a₂)F=M_reg(0,t)F+…" and in M', F stands for F(t) (by 6.1 F alone is F(0)); (6.8) itself is written correctly.

(F7 belongs to Section 8.4, see II.5.)

## I.3 Line by line

**6.1.** (6.1) is (1.4) at C=C(t) after the phase e^{−iω₁(t)}, which does not change R and does not leave the component of W. t=ω₂−ω₁ is an admissible parameter by Lemma 2.3. (1.4) holds for minimum, maximum and saddle, and (6.1) is symmetric in the two points, so both orders are covered; a component on the side t<0 is moved to t>0 by exchanging the labels. F(t) exists: F̂(F̂^#F̂)^{−1/2} with F̂=(1−V(V^#V)⁻¹V^#)F(0) (mine; the text says only "an analytic matrix").
(6.2): a₁(0,t)F(t)=d₁u₁u₁^#F(t)=0, a₂(t,t)F(t)=0, so the factors s and s−t split off. Re D₀≥½: at t=0 F^\*MF=F^\*M_reg F+O(s log s).
(6.3): on the vanishing cycle P_j=uu^#/(u^#u) and F^\*u=Σκ_αy_α+O(κ²). With s'=s−ω_j and E=ω_j+½κᵀHκ+… the mean of κκᵀ over the cycle is s'H⁻¹+O(s'²) for a minimum ((s'/2)(H/2)⁻¹), for a maximum (two signs cancel) and for a saddle (the mean of yyᵀ is (s'/2)diag(1,−1)). So (6.3) holds with d_j of (1.5) in all cases. (Cosmetic, in Remark 1.5, which is used here: the Jacobian is missing; it should read ϖ=½(∂k/∂y)dθ, resp. (i/2)(∂k/∂y)dθ. The factor is constant to leading order and is contained in d_j, so (6.3) is not affected.)
Case II: by (4.5) the eigenvectors on κ₁=0 lie in span(u₁,u₂), so y₂=0 at both points; E=0 on this line gives H₂₂=0, (H⁻¹)₁₁=0; hence α_j=d_j(H⁻¹)₁₁y₁y₁^\*=0. Correct.

**Lemma 6.1.** Picture: t turns once counterclockwise, the disc |s|≤2|t| rotates rigidly, the annulus 2|t|≤|s|≤3|t| is twisted, the rest is fixed. A path coming from outside turns once counterclockwise around {0,t} before it enters the disc.

```
right path (from δ₁):  above t, above 0, around 0, below 0, below t, end at t
     on (0,t):  run t→0 on the upper side:  ℓ₂,m₂ = log(t−s)+iπ            branch S b
                run 0→t on the lower side:  in addition ℓ₁,m₁ → +2πi       branch S A a b
left path (from −δ₁):  below 0, below t, around t, above t, above 0, end at 0
     on (0,t):  run 0→t on the lower side:  ℓ₁: arg π→2π, m₁: arg −π→0      branch S A
                run t→0 on the upper side:  in addition ℓ₂,m₂ → +2πi       branch S A B b
middle path:  rigid rotation, all four logarithms +2πi                      branch S A B a b (before: S)
```

The changes are: middle SABab−S; right (read from t to δ₁) Sb−SAab; left (read from −δ₁ to 0) SA−SABb. The sum is (6.4), and (6.4) factorizes as stated. Small arcs vanish because N and N^# are bounded. For arg t=π the point t crosses the left path from above to below, as the text says. On the parts |s|≥2|t| one has log(s−t)=log s+log(1−t/s), so everything there is single valued and analytic in t; the part of the period with |s|≥δ₁ is analytic by the proof of Theorem 1. 𝒩 is holomorphic on the paths by the block estimates of Lemma 6.2 with |t||L| replaced by |s|log(1/|s|) (order of the constants: first δ, then δ₁, then ε). The continuation to large Im L uses only Δ, that is, the segment (0,t) with ℓ=m=(L+log ξ, L+log(1−ξ)); there |ℓ_j|≥|L| (Re L<0, log ξ<0) and Lemma 6.2 applies. So 𝓡 exists on all of 𝔏. Correct. A second derivation, without any picture, is in I.4.

**(6.6), (6.7).** Every term of the second form of (6.4) contains one difference in ℓ (acting on 𝔥) and one in m (acting on 𝔤^#); constants are killed; all shifts are ≤3π and stay in the polydisc. Leading term −4π²(∂_{m₁}∂_{ℓ₂}−∂_{m₂}∂_{ℓ₁}). With f^#(ℓ,m)=f(m̄,ℓ̄)^\* one has (Af)^#=a⁻¹f^#, (af)^#=A⁻¹f^#, (Sf)^#=Sf^#, 𝔽^#=𝔽, and 𝒫^#ABab=−𝒫; this gives Δ^#(t,L)=−Δ(t,L−2πi). Correct.

**Lemma 6.2.** Bases (Ṽ,F) for the domain and the dual basis for the range. M_UU=diag(d_jℓ_j)+O(1+|t||L|), M_UF,M_FU=O(1+|t||L|), M_FF=D₀+O(|t|)+O(|t||L|), in Case II D₀+O(|t|)+O(|t|²|L|). The Schur complement on F is D₀+O(ε)+O((1+|t||L|)²/|L|), and (1+|t||L|)²/|L|≤2/|L|+2|t|²|L|≤4ε in both cases. So 𝒩_FF=O(1), 𝒩_UF,𝒩_FU=O(1/|L|+|t|), 𝒩_UU=O(1/|L|), 𝒩V=O(ϖ). In (6.8): the U-part of 𝒩b is |L|⁻¹|t||L|+ϖ(|t|+|t|²|L|), the F-part ϖ|t||L|+|t|(1+|t||L|) in Case II; all are ≤C|t||L|ϖ in Case II and ≤C|t||L| in Case I. All bounds are uniform in ξ, also near ξ=0,1. Correct.

**(6.9)–(6.12).** (6.9), (6.10) follow by multiplication. For fixed L they also show which Taylor coefficients vanish. Case I: circle |t'|=ε/(2|L|). Case II, |t|≤1/(2|L|): circle |t'|=1/|L| (inside 𝔇, as |t'|²|L|=1/|L|), ϖ=2/|L|; |t|≥1/(2|L|): ϖ≤3|t|, so |Δ_xx|≤C|t|³|L|⁻²≤2C|t|⁴/|L|, |Δ_xf|≤C|t|⁴/|L|, and |t|^i|δ_i|≤C|t|⁴/|L| for i=1,2,3, because |t||L|≥½. Correct in both regions.
*Series of δ_i.* The coefficient of t^k is a polynomial in ℓ,ξ over det(A'+D(ℓ))^{k+1} (and the same in m). With ℓ_j=L+λ_j: for 1+|λ|≤c|L| Taylor's formula in 1/L leaves a remainder ≤C(1+|λ|)^q|L|^{−n−1}; for 1+|λ|>c|L| the trivial bound is of the same form. Both are integrable in ξ, uniformly in Re L<−1/ε for all Im L, since |ℓ_j|≥|L|. Correct (the text gives the idea in one line).

**6.4 (a).** F^\*M₀W=0, V^\*W=1, M₀W=VA', hence (6.13). In the (1,2)-entry the leading monomial is (G_W)₁₂/(d̄₁d₂m₁ℓ₂); −4π²∂_{m₁}∂_{ℓ₂} gives −4π²(G_W)₁₂/(d̄₁d₂L⁴), so δ₁^{12}=−2π(G_W)₁₂/(d̄₁d₂L⁴)+…; Φ₃L⁻³ has the difference −6πiΦ₃L⁻⁴; so γ_\*=(G_W)₁₂/(3i d̄₁d₂). The (2,1)-entry has the opposite sign of 𝒫 and gives γ̄_\*. A function of one pair (ℓ_j,m_j) alone is killed exactly by (6.4). The sums over j converge, |L+2πij|≥c(|L|+j) for Im L>−1. Correct.

**(b)** The t-linear part of 𝔤_f whose ℓ-derivative is of order |L|⁰ is −FD₀⁻¹[ℓ₁ξα₁+ℓ₂(ξ−1)α₂]. Row 1: ∂_{m₁}(W₁^\*/(d̄₁m₁))=−W₁^\*/(d̄₁L²), ∂_{ℓ₂}𝔤_f=−(ξ−1)FD₀⁻¹α₂; the product, (ξ−1)W₁^\*FD₀⁻¹α₂/(d̄₁L²), times −4π², with ∫(ξ−1)dξ=−½, gives 2π²; times 1/2π: δ₂^{xf}=πL⁻²W₁^\*FD₀⁻¹α₂/d̄₁=−2πi𝔤₁L⁻². Row 2 is the same with α₁, ∫ξ=½ and the other sign of 𝒫. The t-linear part of 𝔤_x^# does not contribute, since it is multiplied by F(0), which does not depend on ℓ. Correct.

**(c)** (t/2π)(−4π²)(−t²ξ(1−ξ))(X₁^#X₂−X₂^#X₁) with X_j=𝒟α_j𝒟D₀ is 2πt³ξ(1−ξ)·2i Im⟨X₁f,X₂f⟩ for real λ; this is (6.16). 𝔎₁=⅓Im⟨D₀⁻¹α₁f,D₀⁻¹α₂f⟩ since ∫ξ(1−ξ)=1/6. The terms of 𝒫 with three derivatives give |t||L|⁻³(|t||L|)²=|t|³/|L|. Correct with F3.

**(d)** *(6.17).* c_j(0,0)f∈U, so 𝒩(0,0;ℓ)c_j(0,0)f=Σ_iW_ic_j^{(i)}f/(d_iℓ_i)+O(|L|⁻²); this is q. q is homogeneous of degree 0, so ∂_{ℓ₁}q=−∂_{ℓ₂}q at ℓ₁=ℓ₂, and ∂_{ℓ₂}q is as stated. Integration over ξ gives (1/2L)W diag(1/d₁,1/d₂)𝔅, δ₂^{xf}=πL⁻³diag(1/d̄)G_W diag(1/d)𝔅, and 𝔟₂L⁻² has the difference −4πi𝔟₂L⁻³: 𝔟₂=(i/4)(…). All other contributions are O(|L|⁻⁴). Correct.
*δ₃^ff.* q^# is homogeneous of degree 0 too, so ∂_{m₁}q^#∂_{ℓ₂}q−∂_{m₂}q^#∂_{ℓ₁}q=∂_{m₁}q^#∂_{ℓ₂}q−(−∂_{m₁}q^#)(−∂_{ℓ₂}q)=0; the next terms are O(|L|⁻³). Correct.
*(6.18), (6.19).* Exact elimination of U (mine): let p=F^#M_reg(0,t)F, r=Ṽ^#M_reg(0,t)F, b_U,b_F the parts of the bracket in (6.8), Θ=b_F−M_FUM_UU⁻¹b_U, S_F=p−M_FUM_UU⁻¹r+Θ. Then F^#𝔤_f=1−S_F⁻¹Θ. On the whole polydisc Θ=Γ(ℓ)+O(|t|) and S_F=D₀+Γ(ℓ)+O(|t|+1/|L|): M_FU has the columns ℓ₁sc̃₁^{(i)}+ℓ₂(s−t)c̃₂^{(i)}, M_UF the rows ℓ₁sc₁^{(i)}+ℓ₂(s−t)c₂^{(i)}, M_UU⁻¹=diag(1/(d_iℓ_i))+…; so sign, factor and degree of (6.18) are right. Differentiation (radius c|L|): F^#∂_{ℓ_j}𝔤_f=−t²𝒟β_j𝒟D₀+O(|t|/|L|+|t|³); the U-part of 𝔤_f−F(t) is O(|t|), its derivative O(|t|/|L|). Hence Δ_ff=(t/2π)(−4π²)t⁴∫(X₁^#X₂−X₂^#X₁)dξ+O(|t|⁴/|L|+|t|⁶+|t|³/|L|²), X_j=𝒟β_j𝒟D₀, which is (6.19), 𝓚'=−2∫Im⟨X₁f,X₂f⟩dξ, with the error of the text. Euler: Γ(L,L)=Lt²(β₁+β₂). Subtraction of t³δ₃: for |t|≤1/(2|L|) Cauchy on |t'|=1/|L|; for |t|≥1/(2|L|) |t|³|L|⁻²≤2|t|⁴/|L|. Correct.

**(e)** 𝖧=(D₀D₀^\*)⁻¹=D₀^{−*}D₀⁻¹. Case I: α_j=d_jh_j with h_j Hermitian by (6.3), and d̄₁d₂ is real by Lemma 4.2 (two saddles: d_j<0; two extrema: both d_j imaginary, also for a minimum and a maximum). So tr(𝖧α₁^\*𝖧α₂)−tr(𝖧α₂^\*𝖧α₁)=d̄₁d₂[tr(𝖧h₁𝖧h₂)−tr(𝖧h₂𝖧h₁)]=0. Case II: a_j(s,t) is Hermitian for real s,t, d_j is real, so c̃=c^\*, Γ and β_j are Hermitian, and the trace vanishes for the same reason. A Hermitian 2×2 matrix 𝔎₁≠0 with tr(𝖧𝔎₁)=0, 𝖧>0, has signature (1,1). Correct.

**Proposition 6.3.** The sums P_i converge absolutely. The jump is E=Δ−[𝒢(L+2πi)−𝒢(L)]=O(|t|³/|L|+|t|⁴), resp. O(|t|⁴/|L|+|t|⁶), by (6.11), (6.12), (c), (d). In the slit disc h is bounded, and h minus the Cauchy integral of E has no jump and a removable singularity at 0. ∫₀|E||t'|^{−J−1}|dt'|<∞, and |t|^{J+1}∫|E||t'|^{−J−1}|t'−t|⁻¹|dt'|=O(|t|^{J+1}log(1/|t|)). For Im L>2π: Σ_{j<n}|L_j|⁻¹=O(log(1/|t|)), n|t|⁴≤Cε|t|³ (Case I), n|t|⁶≤Cε|t|⁴ (Case II). So c=1 is enough. Correct with F2.
*Reality:* P_i−P_i^#=−Σ_{j∈Z}δ_i(L+2πij) is a power series in t without constant term; so the 1/L-coefficients are Hermitian, ρ₀,ρ₁ are Hermitian, and ρ₂−ρ₂^\* comes only from the t-coefficient of P₁−P₁^#, an xx-block. Correct. (Remark: in Case II ρ₃^{ff} is Hermitian for the same reason; the text does not need this.)

## I.4 Second derivation of the critical step (mine)

By the path argument, without following any branch, the change of I(t)=∫N^#N ds after one turn is ∫₀^t(Σ_σn_σσ)𝔽 ds, where σ runs over finitely many monomials SAⁱBʲaᵏbˡ and the integers n_σ do not depend on 𝔽. So it is enough to know the change for 𝔽=exp(αℓ₁+α'ℓ₂+βm₁+β'm₂) with small exponents, on which the σ act by linearly independent characters. Put x=α+β, y=α'+β', S=e^{iπ(α'−β')}, E=e^{iπ(α−β+α'−β')}. Then
I(t)=∫_t^{δ₁}s^x(s−t)^y ds+S∫₀^t s^x(t−s)^y ds+E∫₀^{δ₁}s^x(t+s)^y ds=(analytic in t)+C t^{x+y+1},
C=B(−x−y−1,y+1)+S·B(x+1,y+1)+E·B(x+1,−x−y−1)=π⁻¹Γ(x+1)Γ(y+1)Γ(−x−y−1)[−sin πx+S sin π(x+y)−E sin πy],
and B(x+1,y+1)=π⁻¹Γ(x+1)Γ(y+1)Γ(−x−y−1) sin π(x+y). The change is (e^{2πi(x+y)}−1)C t^{x+y+1}, and the elementary identity
2i e^{iπ(x+y)}[−sin πx−E sin πy]=S(b−Aab+A−ABb) (A=e^{2πiα}, B=e^{2πiα'}, a=e^{2πiβ}, b=e^{2πiβ'})
gives (e^{2πi(x+y)}−1)C=S(ABab−1+b−Aab+A−ABb)·B(x+1,y+1). This is (6.4), (6.5). (Also checked by computer algebra, `beta_identity.py`.)

## I.5 Numerical tests on models (evidence, not proof)

1. *Loop formula* (`testA_loop.py`, `testA2.py`, 30 digits): models M=M_reg+ℓ₁a₁+ℓ₂a₂ with polynomial coefficients, sizes 2 and 3, d_j complex, real, imaginary. The integral over [−0.05,0.05] was continued along |t|=0.004 with an explicit isotopy of the paths. Change minus 2πΔ: 6e−35, 1e−28, 2e−29 (sizes 1e−7 to 1e−5); second turn 6e−34; (6.7) to all digits; the continued function is holomorphic in L (1e−21).
2. *Coefficients* (`model4.py`, `testB1.py`, `testB2.py`): 4×4 models with the structure of 6.1 and t-dependent V, F, d_j; exact Taylor recursion in t; |L|=1e2 to 1e5 in several complex directions. The relative errors of Φ₃, 𝔤₁, 𝔤₂, 𝔎₁,…,𝔎₅ (Case I: saddle, minimum, maximum) and of 𝔟₂, 𝔎₁, 𝔎₂ (Case II) decay like 1/|L|; δ₁ has only an xx-block, δ₂^{ff}=0, δ₃^{ff}=O(L⁻³) in Case II, traces 0, signature (1,1).
3. *Proposition 6.3* (`testC*.py`, `prop63.py`): exact 4×4 models, real t from 4e−3 to 1.6e−5: divided differences of order 3 (Case I) and 4 (Case II) of 𝖱−𝒢 stay bounded in all blocks, those of 𝖱 grow up to 5e6. For L+2πin with |tL|, resp. |t²L|, up to 0.3 (n up to 2984) h changes by at most 0.5|t|³, resp. 1.9|t|⁴, with logarithmic growth in n, as in the proof.

## I.6 Numerical tests on real coins (evidence, not proof)

Coins built by my own code (`coin.py`) from Lemma 4.2; M(s;C) from the k-integral, 60 digits.

1. *At the wall.* Six coins, a=0.8, b=1.1, one in each of [SS−], [SS+], [EE+], [EE−], (B), (C0) (`coin_test1.py`, `coin_test2*.py`). Critical points, types and energies as predicted (1e−61); |α₁|,|α₂|≤6e−62 for (C0). A fit M(s;C₀)=ΣR_ks^k+log s·ΣS_ks^k in the upper half disc gives S₀=Σd_ju_ju_j^\* (errors 7e−13 to 4e−9), S₀F=0, and F^\*S₁F=α₁+α₂ with (6.3) (errors 2e−9 to 4e−6, sizes 0.3 to 1.2; for (C0) the value is 0). Re D₀≥½ holds; for the pairs of extrema with equality, because there the level set consists of the two points only; D₀ is invertible in all cases.
2. *(6.1) at t≠0* (`coin_test3.py`; [SS+], [EE+], [B>], [C+] of 8.5, perturbed). M−a₁log(s−ω₁)−a₂log(s−ω₂), with a_j from the period integrals of Remark 1.5, is a polynomial of degree 8 in s up to 3e−13, 2e−19, 7e−21, 4e−21 on 36 points with |s|≤0.008, Im s>0. Controls (without a₂; a₂ times 1.0001; ω₂ times 1.001) fail by 1e−4…2e−3, 1e−8…2e−7, 1e−6…4e−6.
3. *Proposition 6.3 on real pair walls* (`real63.py`, `real63_ext.py`). Six coins of 8.5; R(C(t)) for t=0.004·2^{−k} from the data of item 2 (Hermitian defect ≤4e−29), frame T(t), 𝒢 from P_i=−Σδ_i(L+2πij) and (6.16), (6.18), (6.19). I took divided differences of order 3 (Case I) and 4 (Case II). The table shows how much they change when t is halved, for the last three halvings. A term ct³L (ct⁴L in Case II) gives the constant change |c|log 2. If Proposition 6.3 is right, the change must tend to 0 after subtraction of 𝒢.

| Coin, smallest t | 𝖱: xx | 𝖱: xf | 𝖱: ff | 𝖱−𝒢: xx | 𝖱−𝒢: xf | 𝖱−𝒢: ff |
|---|---|---|---|---|---|---|
| [SS+], 1.6e−5 | 45, 102, 230 | 1.9, 2.5, 4.3 | 0.152, 0.079, 0.058 | 1.9, 0.93, 0.47 | 1.0, 0.51, 0.25 | 0.137, 0.054, 0.024 |
| [SS−], 8e−6 | 768, 2.4e3, 7.5e3 | 1.9, 3.4, 6.4 | 0.023, 0.0157, 0.0139 | 0.66, 0.33, 0.16 | 0.29, 0.14, 0.07 | 0.015, 0.0053, 0.0025 |
| [EE−], 4e−6 | 3.2e3, 1.1e4, 4.0e4 | 27, 47, 85 | 0.071, 0.068, 0.067 | 0.87, 0.43, 0.22 | 0.48, 0.22, 0.10 | 0.047, 0.038, 0.032 |
| [B>], 8e−6 | 2.5e3, 7.8e3, 2.4e4 | 7.8, 13, 23 | 0.034, 0.0258, 0.0251 | 1.5, 0.76, 0.38 | 0.55, 0.28, 0.14 | 0.032, 0.016, 0.010 |
| [C+], 8e−6 | 2.2e6, 1.5e7, 1.0e8 | 2.1e3, 7.3e3, 2.5e4 | 1.5, 2.0, 3.4 | 53, 15, 5.1 | 27, 11, 5.2 | 1.1, 0.54, 0.27 |
| [C−], 1.6e−5 | 4.0e5, 2.7e6, 1.8e7 | 710, 2.3e3, 8.0e3 | 3.1, 1.8, 1.9 | 212, 47, 11 | 174, 60, 27 | 2.9, 1.35, 0.66 |

   So 𝖱 is not smooth to the order in question, and 𝖱−𝒢 is, up to the permitted logarithms, in all blocks, for saddles, extrema and Case II. In Case I the ff-change of 𝖱 must tend to |𝔎₁|log 2; predicted for [SS+], [SS−], [EE−], [B>]: 0.0521, 0.0139, 0.0607, 0.0254; last values found: 0.058, 0.0139, 0.067, 0.0251.
   [EE−] looked suspicious at first, because the ff-change of 𝖱−𝒢 decays slowly. The reason is an error term which the proposition allows: δ₃^{ff}=2πi𝔎₁+c/L+… gives t³(c/2πi)log L, and |c/2πi|=0.53 for this coin (0.05 to 0.06 for the other three). The predicted change is 0.53·log2/|L|=0.031, found 0.032. After subtraction of this next term the changes are 0.019, 0.013, 0.0056. So a growing factor in the error O(|t|³|log|t||^c) is really needed. The same data give δ₃^{ff}/2πi→𝔎₁ (difference 1e−5 to 1e−4 at L=−5000).
   In Case II the term t³𝓚(t²L)=𝔎₁t⁵L+… is invisible at order 4; for real coins it is tested only through II.6.

---

# PART II. The complete text: diff, use of Part 6 in Part 7 and in Section 8.4

## II.1 Diff

Part 6 (69 lines) is identical in A and B. A is a byte prefix of B, so Parts 0–5 are identical too. There are no changed passages to be checked; Part I holds for object B.

## II.2 Verdicts

| Place in object B | Verdict |
|---|---|
| Use of Lemma 6.1, (6.13)–(6.19), Proposition 6.3 in 7.1–7.11 | VALID |
| 8.3: "M₀=lim(M(s)−(a₁+a₂)(0,0)log s)" is the M₀ of (6.1) | VALID (same M₀, same branch of the logarithm; the proof of (8.4) was not audited by me) |
| 8.4: table for Φ₃,Φ₄,Φ₅; A'=(V^\*M₀⁻¹V)⁻¹, W=M₀⁻¹VA', G_W=W^\*W | VALID |
| 8.4: curve C(t) and local data in Case II as input for (6.17)–(6.19) | VALID WITH MINOR FIXES (F7) |
| 8.5: F₁–F₆ as functions of the data of Part 6, and F₁,…,F₆≠0 ⇒ (C1)–(C6) | VALID (one last digit in the table, R3) |

## II.3 Where Part 7 uses Part 6

What Part 6 provides in the blocks: P₁ xx only, Φ₃L⁻³+Φ₄L⁻⁴+Φ₅L⁻⁵+O(|L|⁻⁶); P₂^{xx}=O(|L|⁻²); P₂^{xf}=𝔤/L+O(|L|⁻²) (Case I), 𝔟₂L⁻²+O(|L|⁻³) (Case II); no P₂^{ff}; in Case II P₃^{xx},P₃^{xf}=O(|L|⁻¹), P₃^{ff}=O(|L|⁻²); fx-coefficients adjoint to xf; ρ₀,ρ₁ Hermitian, ρ₂ up to its xx-block; err=O(|t|³log^c) (Case I), O(|t|⁴log^c) (Case II).

**7.1.** (C1): Φ₃ is Hermitian with trace 0 and determinant −|γ_\*|², so signature (1,1) iff γ_\*≠0. (C3): signature (1,1) from 6.4 (e). Correct.

**7.3, reduction.** (7.2) goes from real L to all of 𝔏 because 𝔏 is connected (Lemma 6.1). 𝖱→ρ₀, 𝖦→G uniformly for |t|→0 (Proposition 6.3; with F2: replace Im L>−1 by Im L>−½, nothing changes). ρ₀,ρ₁ are Hermitian by Proposition 6.3, G₁ because 𝖦^#=𝖦; so r₀,r₁ are real. On 𝓖₀ the error O(|t|²+|t||r−r₀|) contains ρ₂, P₂ and 𝓚. *Regimes:* t^aL^b=const means aL+b log L=const+2πin; the solutions have Im L→+∞, Re L→−∞ and lie in 𝔏 (with ε/2) if |λ|<ε/2. Correct.

**Lemma 7.2.** Elimination re-derived by me. 𝓖_b: on 𝓖₀×𝓖_b E=t(c+P₁)+t²(c+P₂)+…; the change is t²(c+O(|L|⁻³))+t³(c+o(1))+O(|t|²|δ|); for an argument in C²_f P₁ does not enter and P₂=O(|L|⁻²) in Case II, so the ff-change is t²c+t³(c+O(|L|⁻²)). 𝓖_a: the 𝓖×𝓖_a-block is tP₁+t²(c+O(|L|⁻²))+O(|t|³+|tδ|), without tP₁ for an argument in C²_f (and with O(|L|⁻¹) in Case I, because of 𝔤/L); division by t(c_a+…) gives xx: O(|t||L|⁻⁶+|t|²|L|⁻³)+t³(c+o(1)); xf: O(|t|²|L|⁻³)+t³(c+o(1)); ff: t³(c+O(|L|⁻²)) in Case II, O(|t|³) in Case I. These are the terms of the lemma. The statement 𝖲_ff=…+t³(Y₃+O(|L|⁻²)+𝓚(t²L)) really needs P₃^{ff}=O(|L|⁻²), i.e. the cancellation δ₃^{ff}=O(|L|⁻³) in 6.4 (d); this is proved there. Y₂ is Hermitian except for its xx-block by the reality statement of Proposition 6.3. G'=G+tG₁+O(|t|²), which is what is needed when "−δ₂t³(G'−G)/t is included in Y₃". |δ|≤C(|t||L|⁻³+|t|²). Correct.

| Place | Regime | Main terms | Terms that must be smaller, from Part 6 |
|---|---|---|---|
| 7.4 | \|L\|=\|t\|^{−1/40} | tL⁻³(Φ₃+Φ₄L⁻¹+Φ₅L⁻²) | t·O(\|L\|⁻⁶) from (6.14); \|t\|²≪\|t\|\|L\|⁻⁶ ✓ |
| 7.6 | same | tL^{−k}Φ_\*, k≤5; t²b₀; order t³L^k | O(\|L\|⁻⁶) suffices for k≤5; t²𝓚(tL)=O(\|t\|³\|L\|) with k≥3 ✓ |
| 7.7, Case I | same, order t³L | t³L𝔎₁, t²𝔤L⁻¹, tΦ₃L⁻³ | err=O(\|t\|³log^c)≪\|t\|³\|L\|; 𝓚(tL)−tL𝔎₁=O(\|tL\|²); P₂^{xf}−𝔤/L=O(\|L\|⁻²) ✓ |
| 7.7, Case II | same, orders t³L^{k−4}, k=3,5 | t²𝔟L⁻², tΦ_\*L^{−k} | P₃^{ff}=O(\|L\|⁻²), smaller than L⁻¹; t³𝓚(t²L)=O(\|t\|⁵\|L\|); err=O(\|t\|⁴log^c) in ff ✓ |
| 7.5 (I), 7.8, 7.10 (d) | tL=λ, order t² | t²𝓚(λ), t²Y₂ | tP₁=O(\|t\|⁴); t²P₂=O(\|t\|³); err=O(\|t\|³log^c) ✓ |
| 7.5 (II), 7.9 (a), end of 7.9 (b), 7.10 (e) | t²L=λ, order t³ | t³𝓚(λ), t²Y₂, t³Y₃ | tP₁=O(\|t\|⁷); t²P₂=O(\|t\|⁶); t³P₃=O(\|t\|⁵); err=O(\|t\|⁴log^c) ✓ |
| 7.9 (b) | tL²=1/σ, order t³ | tP₁(ξ,ξ)=φσ²t³, t²P₂(ξ,ξ)=π₂σt³, t²P₂^{ξf}=𝔟σt³ | corrections O(\|t\|^{7/2}); \|t\|\|L\|⁻⁶=O(\|t\|⁴); t²\|L\|⁻³=O(\|t\|^{7/2}); 𝓚(t²L)→0 ✓ |
| 7.10 (b) | tL³=1/μ, order t² | tP₁=t²μ(Φ₃+O(\|L\|⁻¹)), t²Z₀ | P₂=O(\|L\|⁻¹)→0; 𝓚→0; \|t\|⁻¹\|L\|⁻⁶=O(\|t\|)→0; err/t²→0 ✓ |
| 7.10 (c) | \|tL³\|≥K, \|tL\|≤λ₀ resp. \|t²L\|≤λ₀ | t²Z₀ | t⁻¹P₁=O(1/K); 𝓚(tL)=O(λ₀), resp. t𝓚(t²L)=O(\|t\|); \|t\|⁻¹\|L\|⁻⁶≤1/(K\|L\|³) ✓ |

In 7.7 and 7.9 the coefficient of 𝖲_fx is taken as 𝔤^\*, resp. 𝔟^\*: this is "coefficients Hermitian" in Proposition 6.3. The sign and the factor of 𝔤^\*Φ₃⁻¹𝔤 against 𝔎₁ in (C4) are those of (6.14)–(6.16): t⁴L⁻²·t⁻¹L³=t³L. In (7.7) t⁴L⁻⁴·t⁻¹L^k=t³L^{k−4}. Correct.

**7.11.** (7.9) re-derived from the formulas of 6.4. M₀, D₀, d_j, u_j, W, A', c_j(0,0) are data of C₀, so an exchange of the labels only permutes them. (G_W)₂₁/(3i d̄₂d₁)=−γ̄_\*, so Φ₃→−Φ₃ after the permutation; (6.15) and (6.17) are symmetric in the labels, so 𝔤→𝔤, 𝔟₂→𝔟₂. Case I: ξ→1−ξ in (6.16) turns 𝒟(λ,ξ) into 𝒟(−λ,ξ) and exchanges the two arguments of Im⟨·,·⟩, so 𝓚(λ)→𝓚(−λ). Case II: with s'=s−t, t'=−t, ξ'=1−ξ the form Γ is the same, β₁(ξ)→β₂(1−ξ), β₂(ξ)→β₁(1−ξ), so 𝓚→−𝓚. (C2) is not invariant, since Φ₄,Φ₅ are not simply reflected; the text says so and checks both orders.

**Verdict: Part 7 uses Part 6 exactly as it is proved.**

## II.4 The table for Φ₃,Φ₄,Φ₅ (8.4)

* *Exact recomputation* (`my_phi_table.py`, computer algebra, written before I read `p1table.py`): I expanded (1/2π)∫₀¹𝒫(m₁^{−p₁}m₂^{−p₂}ℓ₁^{−q₁}ℓ₂^{−q₂})dξ at ℓ=m=(L+log ξ,L+log(1−ξ)) to order L⁻⁶ and solved P(L+2πi)−P(L)=δ(L) term by term, for all monomials of total degree 2 to 4 with at least one factor in m and one in ℓ. 123 entries (three orders): no mismatch, including the zeros for the monomials not listed and the rule that exchanging (q,p) gives the conjugate number.
* *By hand:* for example (0,1,1,0) at order 3: 4π²L⁻⁴/2π=2πL⁻⁴, divided by −6πi: i/3 ✓; (0,1,1,1) at order 4: 2πL⁻⁵/(−8πi)=i/4 ✓; (0,1,2,0): i/2 ✓.
* *Numerically* (`phi_numeric.py`): L⁶(P₁(L)−Φ₃L⁻³−Φ₄L⁻⁴−Φ₅L⁻⁵), with P₁ summed directly from its definition, stays bounded for |L| up to 2000 (saddle, extremum, Case II).
* A'=(V^\*M₀⁻¹V)⁻¹, W=M₀⁻¹VA' is equivalent to 6.4: M₀W=VA' and V^\*W=1 give V^\*M₀⁻¹V·A'=1. This form needs M₀ invertible, i.e. det A'≠0 (true for the eight coins); 6.4 itself does not need it.

## II.5 Local data of Case II (8.4), and Finding F7

Checked by hand: ω₁(t)=0, ω₂(t)=t+O(t²) for K(t)=K−(t|u₂|²/8)𝐛𝐛^\*; the formula for q; d_j and σ_j. (The change of parameter t→t+O(t²) does not touch d_j, c_j(0,0), α_j^{(2)}.)

**F7. Section 8.4, last paragraph, "These are the quantities α_j^{(2)}, c̃_j^{(i)} in (6.18)". Minor; belongs to Part 8.** q is the variation of the eigenvector modulo the *constant* space U, so the residue formulas give the first and second order parts of F^#a_j and F^#a_jF in the constant frame F=F(0). In (6.18) the frame is F(t) with F(t)^#V(t)=0. The two differ: u₁ is constant on the curve and Ḟ^\*u₂=−F^\*u̇₂, so at first order F^#a₂=F(t)^#a₂+t d₂(F^\*u̇₂)u₂^\* (|F^\*u̇₂|=0.913 for [C+], 0.916 for [C−]); F^#a₁ is unchanged at first order; the ff-parts of second order differ as well. In particular the coefficient of u₂^\* in F^#a₂ obtained from 8.4 is not divisible by s−t, so it is not "(s−t)c̃₂^{(2)}".
*Why nothing changes (mine).* (i) Only the u₂-coefficient of a₂F is changed at first order; 𝔅 consists of the u₁-coefficient of a₂F and of the u₂-coefficient of a₁F, so 𝔅 is the same. (ii) D₀+Γ is the limit of (𝒩_FF)⁻¹ for |L|~|t|⁻². In this regime 𝒩_UF,𝒩_FU=O(|t|), 𝒩_UU=O(|t|²), so F(t)^#𝒩F(t)=F^\*𝒩F+O(|t|²): the limit is the same in both frames. Γ is therefore the same, provided it is formed from the *full* linear forms in (s,t). Hence β_j, 𝓚, 𝔎_k are the same.
*Corrected text:* "These are the second and first order parts of F^#a_jF and F^#a_j in the constant frame F=F(0). In (6.18) replace s c̃₁^{(i)}, (s−t)c̃₂^{(i)} by these linear forms in (s,t) (for j=2, i=2 the form is not divisible by s−t). Since D₀+Γ is the limit of (𝒩_FF)⁻¹ and 𝒩_UF=O(|t|), Γ is the same as for F(t); so are the entries of 𝔅."
The author's program `cert_c0cond.py` does exactly this, so the numbers are right. Numerical check (`local_c0.py`, `local_c0b.py`; a_j(s,t) of [C±] from period integrals at t=1e−14, 60 digits): 8.4 = constant frame to 1e−15; difference to the moving frame as predicted; Γ and the entries of 𝔅 equal in both frames to 1e−15.

## II.6 End-to-end check of (6.13)–(6.19) with the table of 8.5

`table85.py`: own construction of the eight coins, own M₀ (fit of M(s;C₀), not (8.4)), own local data; for [C±] the true a_j(s,t) in the moving frame F(t) of (6.18), not the residue formulas of 8.4. All 8×7=56 numbers F₁, F₂(12), F₂(21), F₃, F₄, F₅, F₆ agree with the table; 55 are the correct roundings of my values, one is off by one unit in the last digit (R3). So Φ₃,Φ₄,Φ₅, 𝔤, 𝔅, 𝔎₁,…,𝔎₄, G as defined in Part 6 are what the certificates evaluate. tr(𝖧𝔎₁)/|𝔎₁| is 4e−33 or smaller in all eight cases.
The implications F₁,…,F₆≠0 ⇒ (C1)–(C6) are right: F₁ and F₃ directly; kernel vector arguments for F₂ and F₅; 𝔛₁₁(G_ff)₂₂≠𝔛₂₂(G_ff)₁₁, resp. det 𝔅≠0, for F₄; F₆=−(τ₊−τ₋)²𝔓(f₊,f₊)𝔓(f₋,f₋), and 𝔓(f,f) is a non-zero multiple of Φ₃(ξ,ξ) for ξ⊥G_xff.

## II.7 Remarks for the auditors of Parts 7 and 8 (not findings on Part 6)

* **R1 (7.3, wording).** (i) "By the same argument, applied to t⁻¹ times this block": the holomorphic object is the block of 𝖦⁻¹𝖱−r₀ on the Riesz subspace belonging to r₀, divided by t; it is not the r-dependent Schur complement in the sentence before. With this reading the argument is right. (ii) Lemma 7.2 states G'=G+O(|t|); used in Case II (7.5, 7.6) is G'=G+tG₁+O(|t|²) with a constant G₁. This is true: the eliminations change the coefficient of δ only by O(|t|²).
* **R2 (8.5).** The normalisation behind the printed values of F₁, F₂ and of F₆ in Case (C0) is not stated (u₁=½(1,1,1,1); the scale of u₂). It does not matter for ≠0, but a reader who recomputes the table needs it.
* **R3 (8.5, table).** [B<], F₂(12): the value is −0.00413795 (mine −0.004137949; the author's own ball: −0.0041379495±2·10⁻¹¹), so the five-digit value is −0.0041379, not −0.0041380 (rounded twice). "All digits are certified" is wrong for this digit only.
* **R4 (programs).** `cert_cond.py`, run alone, prints FAIL for all six coins of (A), (B), because its flag also asks for a quantity gC≠0 (which is exactly 0 for the (A) coins) and for a 5×5 determinant P8≠0 (undecided for four coins). Neither is used in the text. The conditions of the text, with F₅ = the 4×5 minors condition, are certified by `cert_d4.py`, `cert_q1b.py` and `cert_c0cond.py`; these print ALL OK/OK for all eight coins in my run. One sentence in 8.1 should say which program certifies what.

## II.8 Files

The programs and their outputs are in `checks/independent-proof-square-audit-c/`; the file `README.md` there gives the commands.

---

## Addendum: version 2

**Object C:** version 2, the final version of the author, 111049 bytes, sha256 `74bdc5e18eeaeb7287300a165a017d93a8dfe1bf637da91ba3bd836ff7fee6a5` (recomputed by me, right). My own diff against object B gives the same changed lines as the list that I was given (22 places): five in Part 6 (the line before (6.11); 6.4 (c); 6.4 (d); statement and proof of Proposition 6.3), two in Part 7 (Lemma 7.2, 7.6), one each in 8.2, 8.4 and 8.5, the rest in the header and in Parts 1–5 and 9. What Part 6 uses from Parts 0–4 ((0.1), (0.3), Theorem 1, (1.4), (1.5), Remark 1.5, Lemma 2.3, Proposition 2, Lemma 4.2, (4.5)) is word for word the same. I did not audit the changes in Parts 1–5, 8.2 and 9. The report above is unchanged and refers to objects A and B.

### A.1 Verdict for version 2

* **Part 6: VALID WITH MINOR FIXES.** No gap. The fix that is left is F1, one expression for a domain; F4, F5, F6 are cosmetic. In detail: (6.9)–(6.12) VALID WITH MINOR FIXES (F1); everything else, in particular 6.4 (c), (d) with (6.16)–(6.20) and Proposition 6.3, VALID.
* **8.4, table for Φ₃, Φ₄, Φ₅ and local data in Case II: VALID.**
* **Use of Part 6 in Part 7: VALID WITH MINOR FIXES.** One sentence on the domain is missing in 7.3 (F8, new; a consequence of the repair of F2; harmless).

With the texts given below for F1 and F8 both verdicts "WITH MINOR FIXES" become VALID.

### A.2 The findings F1–F7 in version 2

| Finding | Repaired? | Remark |
|---|---|---|
| F1 | **partly** | The Cauchy circle is now \|t\|=3ε/(4\|L\|), larger than the domain \|t\|≤ε/(2\|L\|); this settles my remark on the radius. But "for (t,2L)∈𝔇" still stands. It gives only Re L<−1/(2ε), while Lemma 6.2 is stated for Re L<−1/ε. *Write:* "for (t,L)∈𝔇 with ε/2 instead of ε", as in Proposition 6.3. Harmless: Proposition 6.3 uses only the smaller domain. |
| F2 | **completely** | Statement for Im L>−½; independence of φ₀ is stated with the right reason. See A.6 for a correction of my own wording and for F8. |
| F3 | **completely** | See A.3, A.4. |
| F4 | **not at all** | Cosmetic. |
| F5 | **not at all** | Cosmetic ("bilinear" should be "polynomial"). |
| F6 | **not at all** | Cosmetic. The new text of (d) adds a place: from "Write the blocks" to "V^#𝔤_f=…" V, F must be V(t), F(t) (with V(0), F(0) the formula for n₂ would be wrong). This is clear from 𝔤_f=𝒩M_reg(0,t)F(t), but should be said. |
| F7 | **completely** | The argument is complete and right. Two small additions are advisable, see A.5. |

### A.3 The new text of 6.4 (c), line by line

b is the bracket in (6.8), X_j=𝒟α_j𝒟D₀.

1. *F-part of b.* c_j(s,t)=c_j(0,0)+O(|t|) and |sℓ₁|+|(t−s)ℓ₂|≤C|t||L| give sℓ₁α₁+(s−t)ℓ₂α₂+O(|t|²|L|+|t|), and |t|²|L|≤ε|t| in Case I. Correct.
2. *Blocks of 𝒩.* FF-block 𝒟'^{-1}+O(|t|), UF- and FU-block O(1), inverse of the UU-block O(1/|L|). So the Schur complement is 𝒟'^{-1}+O(|t|+1/|L|), and 𝒟' is bounded since |t||L|≤ε. Correct.
3. *𝔤_f.* F-part of 𝒩b: (𝒟'+O(|t|+1/|L|))(𝒟'^{-1}−D₀+O(|t|))+O(1/|L|)·O(|t||L|); the mixed errors are (|t|+1/|L|)|t||L|≤(1+ε)|t|. U-part: O(1/|L|)·O(|t||L|). So the error is O(|t|), no longer O(|t|+1/|L|). This was the missing point (F3). Correct.
4. *Derivatives.* Cauchy's estimate with radius c|L| gives O(|t|/|L|); signs and factors of the two main terms are right.
5. *𝒟'(ℓ)=𝒟+O(|t|).* s(ℓ₁−L)=tξ(log ξ+O(1)), and ξ|log ξ| is bounded; the same for 1−ξ. Correct.
6. *Δ_ff.* Main term: (t/2π)(−4π²)(−t²ξ(1−ξ))·2i Im⟨X₁f,X₂f⟩=2πi t³·2ξ(1−ξ)Im⟨X₁f,X₂f⟩, which is (6.16). Errors: |t|·|t|·|t|/|L|; |t|·|t|²·|t|; |t||L|⁻³(|t||L|)² from the higher derivatives. Together O(|t|³|L|⁻¹+|t|⁴). Correct.

### A.4 The new text of 6.4 (d) with (6.19), (6.20), line by line

Now X_j=𝒟β_j𝒟D₀.

1. *Homogeneity.* Γ has degree 1 in ℓ, so Γ(L,L)=L(∂₁Γ+∂₂Γ)(1,1)=λ(β₁+β₂), and ∂_{ℓ_j}Γ has degree 0. Correct.
2. *|t|≤1/(2|L|).* On |t'|=1/|L| one has ϖ=2/|L| and |Δ_ff|≤C|L|⁻⁵ by (6.10); the coefficients of order 0, 1, 2 vanish; the remainder after t³δ₃ is ≤C(|t||L|)⁴|L|⁻⁵=C|t|⁴|L|⁻¹. 𝓚' is bounded, |t|⁵≤|t|⁴/|L|. Correct.
3. *|t|≥1/(2|L|).* t³δ₃=O(|t|³|L|⁻³)=O(|t|⁴|L|⁻²), by δ₃^{ff}=O(|L|⁻³), which is proved before. Correct.
4. *Blocks (in the frame V(t), F(t)).* m: correct. n_i: the error is ℓ₁s·O(|t|)=O(|t|²|L|)=O(ε), so O(1) is right. M_FF: F(t)^#a_jF(t) has second order, the third order contributes O(|t|³|L|)≤Cε|t|. Correct.
5. *Schur complement.* With n⁰, ñ⁰ the displayed first terms, ñm⁻¹n−ñ⁰diag(1/(d_iℓ_i))n⁰=O(|t|+1/|L|)+O(|t|(1+|t||L|)²/|L|), and (1+|t||L|)²/|L|≤2/|L|+2|t|²|L| is bounded. So S_F=D₀+Γ(ℓ)+O(|t|+1/|L|) with the Γ of (6.18), sign included; D₀+Γ is invertible since Γ=O(|t|²|L|)=O(ε). Correct.
6. *Elimination.* mx+ny=r_U, ñx+M_FFy=r_F for x=V^#𝔤_f, y=F^#𝔤_f give the two formulas; ñm⁻¹r_U=O(|t|+1/|L|). Correct. This is the computation of I.3 (d) in another order, with the same result.
7. *Derivatives.* The error O(|t|) on the polydiscs becomes O(|t|/|L|); Γ=O(|t|²|L|) gives ∂_{ℓ_j}Γ=O(|t|²). Correct.
8. *ℓ→(L,L).* ∂Γ=O(|t|²), ∂²Γ=O(|t|²/|L|); for |log ξ|≥c|L| the trivial bounds have the same form. Correct.
9. *Main term.* (t/2π)(−4π²)t⁴·2i Im⟨X₁f,X₂f⟩=2πi t⁵·(−2Im⟨X₁f,X₂f⟩), which is (6.19). Errors: |t|·|t|²·|t|/|L|, |t|(|t|/|L|)², |t|⁷ as in the text, and |t|⁵/|L| (from ∂_{ℓ_j}Γ in item 8), which is not listed but is smaller than the first one. Higher derivatives: |𝔤_f−F(t)|≤C|t||L|ϖ≤3C|t|²|L|, so |t||L|⁻³(|t|²|L|)². As |t|³|L|⁻²≤2|t|⁴|L|⁻¹, the sum is O(|t|⁴|L|⁻¹+|t|⁶). So **(6.20) is proved**, for all (t,L)∈𝔇.
10. *Use in Proposition 6.3.* t³𝓚(t²L+2πi t²)−t³𝓚(t²L)=2πi t⁵𝓚'(t²L)+O(|t|⁷), so (6.20) gives the jump E in the ff-block. Correct.

### A.5 The paragraph "This replacement does not change Γ and 𝔅" in 8.4

1. *F(t)=F+tVX+O(t²).* F(t)^#F(t)=1 only gives F^\*Ḟ(0)=Y with Y^\*=−Y. Y=0 is a choice of F(t); it is possible (I.3, 6.1). Another choice F(t)O(t), O^#O=1, O(0)=1, does not change (6.18), because F(t)^#a_jF(t) begins with second order. So the text is right for this choice, and the result does not depend on it. *Advisable:* "we choose F(t) with F^\*Ḟ(0)=0". (For Y≠0 the difference in item 2 is only O(|t|), which would still be enough.)
2. *S_F=(F(t)^#𝒩F(t))⁻¹* holds in the decomposition U(t)⊕F(t). In the regime |L|~|t|⁻² 𝒩_FU, 𝒩_UF=O(|t|) and 𝒩_UU=O(|t|²), so the difference to F^#𝒩F is O(|t|²). Correct.
3. *Equality of Γ.* The block computation of (d), done for fixed ξ in the fixed frame, gives (F^#𝒩F)⁻¹=D₀+Γ_fixed+O(|t|). With ℓ=Lx, s=tξ and t²L fixed, homogeneity gives Γ=Γ_fixed for all ξ and all x near (1,1); so the derivatives β_j, and with them 𝓚 and all 𝔎_k, are the same. Correct.
4. *𝔅.* u₁(t)=u₁ gives u₁^\*VX=0. So a₁F is unchanged at first order, and a₂F changes by t d₂u₂(u₂^\*VX), i.e. only in the coefficient of u₂; 𝔅 contains the u₂-coefficient of a₁F and the u₁-coefficient of a₂F. Correct.
5. *Advisable half-sentence:* "in (6.18) the products s c̃₁^{(i)}, (s−t)c̃₂^{(i)} are then to be read as the full linear forms in (s,t) given by the residues; for j=i=2 this form is not divisible by s−t." Item 4 shows this, but the text does not say it. `cert_c0cond.py` uses the full forms, so the numbers are right.

### A.6 Proposition 6.3; correction of my F2; finding F8

*Correction of my F2.* I wrote that the error constant is not uniform up to the edge Im L=−1. This is true of the constant which the slit argument gives, not of the statement. For −1<Im L≤−½ one more step of the difference equation, h(L)=h(L+2πi)−E(L), gives the same error (mine; the bounds (6.11), (6.12), (6.20) and that of 6.4 (c) need no condition on Im L). So the statement of version 1 was true, and only its proof was incomplete at the edge. In version 2 statement and proof are right.

**F8 (new; Part 7; harmless).** 7.3 still says "|t|→0 means: L∈𝔏", with Im L>−1 and ε, and uses Proposition 6.3 on this domain (also in 7.10 (a), (c)); the proposition is now stated for Im L>−½ and ε/2. *Text to add in 7.3:* "From here on 𝔏 denotes the domain of Proposition 6.3 (Im L>−½, ε/2 instead of ε); it is connected and contains all real L<−X₀." Nothing else changes. (The step in the preceding paragraph would do as well.)

### A.7 The remarks R1–R4 and the note on Remark 1.5

* **R1 partly.** (i) The wording "applied to t⁻¹ times this block" in 7.3 is unchanged. (ii) Lemma 7.2 now has G'=G+tG₁+o(|t|), and 7.6 is adapted; both are right. For auditor D: in 7.7, Case II, k=3, terms of relative order |L|⁻¹ are compared, so the o(1) which 7.6 puts into Y₃ must be o(|L|⁻¹). It is, because in the ff-block G'=G+tG₁+O(|t|²), so this o(1) is O(|t|). Lemma 7.2 should say so.
* **R2 completely.** The stated vectors u₂ agree with those of my own program for all eight coins (relative differences below 10⁻⁵⁹), and the other stated scalings are those with which it reproduced the table (II.6).
* **R3 not at all.** [B<], F₂(12) is still printed as −0.0041380; it should be −0.0041379.
* **R4 not at all.** 8.1 still does not say which program certifies which condition; `cert_cond.py` is unchanged.
* The cosmetic note on Remark 1.5 (Jacobian in ϖ=½dθ; I.3, 6.1) is not taken up.

### A.8 Numerical tests for version 2 (evidence, not proof)

`v2_620.py`: exact 4×4 models, two of Case I (saddles, extrema) and two of Case II, arg L=2.5, t down to 10⁻⁵ (Case I) and 10⁻³ (Case II).

| Quantity, divided by the claimed bound | Case I: \|tL\|=0.1 and \|L\|=t^{−1/2} | Case II: \|t²L\|=0.1, \|L\|=t^{−3/2}, \|tL\|=2 and ½, \|L\|=t^{−1/2} |
|---|---|---|
| 𝔤_f minus main term, on the polydiscs, bound \|t\| | ≤1.9 | ≤7.3 |
| ∂_{ℓ_j}𝔤_f minus main term, bound \|t\|/\|L\| | ≤0.92 | ≤5.8 |
| Δ_ff minus main term, bound of 6.4 (c), resp. (6.20) | ≤0.64 | ≤4.1 |
| Δ_ff alone, same bound | grows up to 1.9·10³ | grows up to 170 |

*Change of frame* (Case II, V(t), F(t) moving, u₁ fixed): Γ from the fixed frame with the full linear forms agrees with (6.18) to 3·10⁻¹⁵, the entries of 𝔅 to 3·10⁻¹⁶, also for F^\*Ḟ(0)≠0. The form for j=i=2 does not vanish at s=t (values 1.0 to 1.8). For the real coins [C+], [C−] this was already checked in II.5. `v2_norm.py`: the vectors u₂ of R2.

No other text on the question was opened for this addendum.
