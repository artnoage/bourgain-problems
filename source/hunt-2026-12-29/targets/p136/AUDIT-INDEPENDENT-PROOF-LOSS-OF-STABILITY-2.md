*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026, that had no part in writing the text. No human has checked it. The object is the original version of the text (now `INDEPENDENT-PROOF-LOSS-OF-STABILITY.md`), Theorem 2 (Section 6) and, as a second reader, Sections 2 to 4 and 9. All findings (E1 to E10) are carried out in the published version. sha256 of the original report: 72074b0055ac4ea9bbd0740d2e270aff2d21ee6b36bf88bd5c854522a9cd7c2b.*

# Audit 2 of the independent proof of the loss of stability (Theorem 2: Section 6; Sections 2 to 4 as second reader; Section 9)

31 December 2026. Auditor 2, an AI agent. Object: `INDEPENDENT-PROOF-LOSS-OF-STABILITY.md`, first version (26240 bytes, sha256 eebdecff…8fd15), `check.py` (1a7b6397…9414), `sim2.py` (185efd35…a777). I checked all three hashes.

What I did: read the whole text twice; re-derived Section 6 and Sections 2 to 4 line by line; gave a second derivation of the most critical estimate (d'); wrote eight small programs of my own (exact rationals, 50 to 160 digits, an own integrator for a block with 0 to 12 absorbers); reran the author's two programs. I did not look for any other report on this text, and I did not read the other text on this subject.

## 1. Verdicts

| Item | Verdict |
|---|---|
| Lemma 1 | VALID |
| Lemma 2 | VALID |
| (3.1) to (3.6) | VALID |
| Lemma 3 | VALID |
| Proposition 4 | VALID |
| Section 6, definitions; (3.1) to (3.6) with the new Λ; (6.1); b<sub>\*</sub> | VALID |
| Section 6, "Size" (constant 4) | VALID |
| Section 6, "The system" | VALID |
| (6.2), (6.3), bound of χ, \|b<sub>i,p</sub>\| ≤ b<sub>\*</sub> | VALID |
| Step 1' | VALID |
| Step 2', with the claim (d') | VALID |
| Step 3' and conclusion | VALID |
| **Theorem 2** | **VALID** |
| Section 9 (numerical statement, not part of the proof) | VALID WITH MINOR FIXES (one sentence, E8) |
| **My part as a whole** | **VALID** |

I write VALID if the proof is correct and complete as it stands; remarks on wording do not change this verdict.

I found no gap and no wrong formula, sign or constant in Sections 2 to 4 and 6. Section 6 of this report lists editorial remarks, with corrected text; they should be taken over before publication, but none of them touches a step of the proof. There is no step of my part that I could not verify.

## 2. Section 6 line by line

Standing facts: a<sub>1</sub> ≤ 1, a<sub>n</sub> n<sup>-2s</sup> ≤ n<sup>2s'-2s</sup> ≤ 1, r = R/4, Ω = |λ<sub>1</sub>|+a<sub>1</sub>R²+1, m ≥ e<sup>√L</sup>, k ≥ 12√L, d ≥ 60√L.

### (a) Definitions, (3.1) to (3.6) with Λ = m<sup>2s+4</sup>

τ = 8/(μΛ) = 8m<sup>-2s-15/4</sup>. log(1/P) = 2s log(4m)+log D+D log L = O(√L log L).

Places of Sections 3 to 5 which used Λ = ε<sup>-2</sup> (or τ ≤ ε), and what replaces them:

1. T'/τ ≤ ε<sup>-4</sup> in (3.1). Now 1/τ = e<sup>O(√L)</sup>, so T'/τ = ε<sup>-1</sup>e<sup>O(√L log L)</sup>.
2. 8ΛT'/μ ≤ ε<sup>-4</sup> in (3.3). Now it is ε<sup>-1</sup>e<sup>O(√L log L)</sup>; the other factor is exp(−m<sup>1/2</sup>/128) with m<sup>1/2</sup> ≥ e<sup>√L/2</sup>.
3. λ<sub>n</sub> ≥ Λ−r² ≥ 0 in (3.5). Now m<sup>2s+4</sup> ≥ r².
4. ετT', ετT'² small in Step 1. This is the only place that fails for polynomial Λ. It is replaced by ηT'² in Step 1'.
5. ε<sup>10</sup> ≤ Ωτ in (c), (d). Now τ = e<sup>-O(√L)</sup>.
6. Ω²τ²+ε<sup>10</sup> ≤ Dε<sup>1/2</sup> in (f). Now ≤ D/m.

(3.2) uses only T'/τ ≤ ε<sup>-4</sup>: (2μ)<sup>d</sup> ≤ ε<sup>7.5</sup>, (2μ)<sup>D-1</sup> ≤ ε<sup>14</sup>. (3.4) is Lemma 1 with 4/(μΛ) = τ/2. (3.6) does not use the value of Λ; P does not depend on the ν<sub>n</sub>, so T' is fixed before them. |K| ≤ 1 gives γ ≤ εPτ/2. T' ≤ ε<sup>-1</sup>exp(C√L log L) with C = C(s,R): 130+4s+log⁺R suffices.

(6.1): kω<sub>\*</sub>τ = 8k m<sup>2s+2+1/4-2s-4</sup> = 8km<sup>-7/4</sup>. εPT' = εPτ+4R√D/μ. (4m)<sup>2s</sup>b<sub>\*</sub> = 24·4<sup>2s</sup>Ωk<sup>1/2</sup>m<sup>-2</sup> ≤ 1/m. All right.

Indices: G = {2m,…,3m−1} and {3m,…,3m+k−1} are disjoint, contained in [2m,4m) because k ≤ m, and do not contain 1.

0 ≤ λ<sub>n</sub> ≤ n<sup>2s+4</sup>: for n ∈ G, Λ−r² ≤ λ<sub>n</sub> ≤ 2m<sup>2s+4</sup> ≤ (2m)<sup>2s+4</sup>; for absorbers, pω<sub>\*</sub> ≤ m<sup>2s+3</sup> ≤ n<sub>p</sub><sup>2s+4</sup>; for indices in no block λ<sub>n</sub> = 0 (see E1).

(H1), (H2) do not depend on λ<sub>n</sub>: |Ω(h)|<sub>E\*</sub> = sup n<sup>-2s'</sup>a<sub>n</sub>|h<sub>n</sub>| ≤ |h|<sub>E</sub> and ⟨Ah,h⟩ = Σa<sub>n</sub>h<sub>n</sub>² > 0. (H3) for the new F: every F<sub>j</sub> is a real polynomial in finitely many coordinates; dF(R<sup>ξ</sup><sub>r</sub>z)/dr = 2ReΣ(∂F/∂z̄<sub>n</sub>)iξ<sub>n</sub>z̄<sub>n</sub> = −Σξ<sub>n</sub>g<sub>n</sub> because ∂F/∂z̄<sub>n</sub> = iX<sub>n</sub>. I also checked the identity for an F<sub>𝒜</sub> with 3 absorbers to 50 digits, with the sign convention of the text (t7).

### (b) Size of F<sub>𝒜</sub> and X<sub>𝒜</sub>

|⟨c<sub>i</sub>,c<sub>i'</sub>⟩| ≤ r²(μ+2/m+1/m²) ≤ r²(μ+3/m) ≤ 2μr², |c<sub>i</sub>|² ≤ r²(1+3/m), M(2μ)<sup>d</sup> ≤ ε³. So Γ ≤ r<sup>D</sup>(3/2+ε³) ≤ 2r<sup>D</sup> and (3.8) holds. In the extension |ℓ<sub>i</sub>| ≤ ρ(1+kb<sub>\*</sub>) ≤ 2ρ. Then

- |F<sub>𝒜</sub>| ≤ P·2ρ·2(ρ/r)<sup>D</sup>,
- |X<sub>1</sub>| ≤ P(ρ/r)<sup>D</sup>,
- absorbers: ≤ (P/2)k<sup>1/2</sup>(4m)<sup>2s</sup>b<sub>\*</sub>·2(ρ/r)<sup>D</sup> ≤ P(ρ/r)<sup>D</sup>,
- clock (Hölder with 2, 2d/(d−1), 2d): ≤ (4m)<sup>2s</sup>Pd·4(ρ/r)<sup>D</sup> = 2(4m)<sup>2s</sup>PD(ρ/r)<sup>D</sup> = 2(ρ/(rL))<sup>D</sup>.

The sum is 1+1+2 = 4. The constant 4 is right.

### (c) The system

From X<sub>n</sub> = −i∂F/∂z̄<sub>n</sub>, ∂Im[e<sup>iθ</sup>y]/∂ȳ = (i/2)e<sup>-iθ</sup> and ∂/∂z̄<sub>n</sub> = n<sup>s</sup>∂/∂(conj of the scaled variable) I get exactly the printed k<sub>0</sub>, h<sub>p</sub>, k<sub>n</sub>. ω<sub>p</sub>(ϱ<sub>p</sub>) = pω<sub>\*</sub>+a<sub>n<sub>p</sub></sub>n<sub>p</sub><sup>-2s</sup>ϱ<sub>p</sub>² because |z<sub>n<sub>p</sub></sub>|² = n<sub>p</sub><sup>-2s</sup>ϱ<sub>p</sub>². The polar equations have the printed signs. Independent check: −i∂F<sub>𝒜</sub>/∂w<sub>n</sub> by differences in 80 digits against k<sub>0</sub>, h<sub>p</sub>, k<sub>n</sub>, at real points and in the extension: relative error 2·10<sup>-49</sup> (t1 D).

### (d) (6.2), (6.3), bound of χ

With X<sub>0</sub> = ω<sub>i,0</sub>², X<sub>p</sub> = ω<sub>i,p</sub>² and the Lagrange polynomial Q of g at X<sub>1</sub>,…,X<sub>k</sub>, Q(X<sub>0</sub>) = −Σχ<sub>p</sub>g(X<sub>p</sub>). For deg g ≤ k−1 this gives g(X<sub>0</sub>)+Σχ<sub>p</sub>g(X<sub>p</sub>) = 0. So (6.3) and the sign of χ are right. Only ω<sub>i,0</sub>² enters, so ω<sub>i,0</sub> \< 0 is allowed. If ω<sub>i,0</sub> = 0, then b<sub>i,p</sub> = 0 and f<sub>i</sub> = 0, and nothing breaks. The nodes are distinct since e \< 1.

|χ<sub>p</sub>|: ω<sub>i,0</sub>² ≤ ω<sub>\*</sub>² ≤ ω<sub>i,q</sub>², so 0 ≤ ω<sub>i,q</sub>²−ω<sub>i,0</sub>² ≤ ω<sub>\*</sub>²q²(1+e)²; |ω<sub>i,q</sub>²−ω<sub>i,p</sub>²| ≥ ω<sub>\*</sub>²|q²−p²|(1−e). The product Π<sub>q≠p</sub>q²/|q²−p²| equals 2(k!)²/((k−p)!(k+p)!) ≤ 2. The factor ((1+e)²/(1−e))<sup>k-1</sup> tends to 1 since ke → 0. So |χ<sub>p</sub>| ≤ 3, and |b<sub>i,p</sub>| ≤ 3RΩ·2/(βω<sub>\*</sub>) = 24Ωk<sup>1/2</sup>/ω<sub>\*</sub> = b<sub>\*</sub>. Continuity in x: b<sub>i,p</sub> is a rational function of ϱ<sub>i</sub>, ϱ<sub>i,q</sub> without poles on the boxes.

Exact tests (t1 A, B): (6.3) for k = 1,…,12 in 360 rational cases, including ω<sub>0</sub> = 0 and ω<sub>0</sub> \< 0; the bound of χ in 2400 cases. In addition ω<sub>0</sub><sup>2k</sup>+Σχ<sub>p</sub>ω<sub>p</sub><sup>2k</sup> = Π<sub>p</sub>(ω<sub>0</sub>²−ω<sub>p</sub>²) ≠ 0, so the order of vanishing of f<sub>i</sub> is exactly 2k+1 if ω<sub>i,0</sub> ≠ 0.

### (e) Step 1'

(εPT')² ≤ 25R²D/μ² gives ηT'² ≤ 25C<sub>2</sub>R²D²(4m)<sup>2s</sup>τ²μ<sup>-2</sup> = 1600·4<sup>2s</sup>C<sub>2</sub>R²D²m<sup>-2s-7</sup>. All box bounds follow: 4ηT' ≤ 4m<sup>-3</sup> ≤ 1/(8m), 2η(1+2r²T')T' ≤ (2+4r²)m<sup>-3</sup> ≤ 1/(8m), 2R/m ≤ β/4 (this is m ≥ 32k<sup>1/2</sup>). |c<sub>i</sub>−û(t<sub>i</sub>)| ≤ r(1/(8m)+1/(8m)+r²τ/(16m)) ≤ r/m.

### (f) Step 2', (a') to (d')

(a') |u−û| ≤ r/(2m), hence |q<sub>i'</sub>−K| ≤ (1+1/m)/(2m)+1/m ≤ 3/m. (b'), (c'): as printed.

(d') δ<sub>0</sub> = ∫<sub>iτ</sub><sup>t</sup>(α'−ω<sub>i,0</sub>), and the same for δ<sub>p</sub>. With |ϱ²−ϱ<sub>i</sub>²| ≤ 1.53R·2εPτ and |Σ<sub>i'</sub>|q<sub>i'</sub>|<sup>D</sup> sin(α−θ<sub>i'</sub>)| ≤ 2Ωτ+ε<sup>10</sup> ≤ 3Ωτ I get the printed bounds of δ<sub>0</sub> and δ<sub>p</sub>. The gain of one factor τ comes from the pulse i itself: its force on y is parallel to e<sup>-iθ<sub>i</sub></sup>.

- First terms: ≤ 2Ω+4a<sub>1</sub>R²+12Ω, times εPτ².
- Terms p, summed with b<sub>\*</sub>: 24·15·Ωk<sup>5/2</sup>/m = 360Ωk<sup>5/2</sup>/m ≤ 1, times εPτ².
- f<sub>i</sub>: odd; f<sub>i</sub><sup>(2l+1)</sup>(0) = (−1)<sup>l</sup>ϱ<sub>i</sub>ω<sub>i,0</sub>(ω<sub>i,0</sub><sup>2l</sup>+Σχω<sup>2l</sup>) = 0 for l ≤ k−1; so all derivatives of order ≤ 2k vanish at 0, and the remainder is (τ/2)(kω<sub>\*</sub>τ)<sup>2k</sup>RΩ(1+3k)/(2k+1)! ≤ RΩτm<sup>-2k</sup>. m<sup>-2k</sup> ≤ e<sup>-24L</sup> = ε<sup>24</sup>, and RΩε<sup>23</sup> ≤ Pτ.

So C<sub>3</sub> = 14Ω+4a<sub>1</sub>R²+2 works. It depends on R, λ<sub>1</sub>, a<sub>1</sub> only, not on m, k, D, s, ε. The estimates used for C<sub>3</sub> do not involve C<sub>2</sub>. The order R, λ<sub>1</sub>, a<sub>1</sub> → C<sub>3</sub> → C<sub>2</sub> = 3C<sub>3</sub>/r² → ε<sub>\*</sub> is free of circles.

### (g) (e'), (f')

|k<sub>n</sub>| ≤ εP(D/2)(4m)<sup>2s</sup>r<sup>-2</sup>·2σ<sub>0</sub>(2C<sub>3</sub>εPτ²+2Rε<sup>10</sup>) ≤ (3C<sub>3</sub>/r²)(εP)²D(4m)<sup>2s</sup>τ²σ<sub>0</sub> = ησ<sub>0</sub>. |J<sub>n</sub>'| ≤ 2·2σ<sub>0</sub>·ησ<sub>0</sub>. |φ<sub>n</sub>'| ≤ 4ηr²T'+2η. (f'): the error of ϱ' is ≤ (εP/2)·7D/m, and (εP/2)τ ≤ 4√Dγ/μ by (3.6), so the increment differs from γ by ≤ 28D<sup>3/2</sup>m<sup>-3/4</sup>γ. |ϱ<sub>p</sub>'| ≤ (1/m)(εP/2)Σ|q<sub>i'</sub>|<sup>D</sup>, so ϱ<sub>p</sub> changes by ≤ 1.01γ/m. Every inequality in (4.5') is strict on the segment, and the end point satisfies all six conditions of 𝒞<sub>i+1</sub>.

### (h) Step 3' and conclusion

𝒦 is a product of finitely many compact boxes in R<sup>2+2k+2m</sup>; Φ is continuous since the right-hand side is smooth in state and parameters for ϱ, ϱ<sub>p</sub>, J<sub>n</sub> > 0. |z|<sub>s</sub>² ≤ 0.5929R²+(R²/16)(1+2R/(mβ))²+(R²/16)(1+1/m)² → 0.718R² \< 0.75R²; here kβ² = r² is used. |y(Mτ)| ≥ R/4+0.99R/2 = 0.745R, and 0.745² > 1/2. [2m<sub>j</sub>,4m<sub>j</sub>) are disjoint if m<sub>j+1</sub> ≥ 2m<sub>j</sub>. Every monomial of F<sub>j'</sub> has degree D<sub>j'</sub> ≥ 2 in the clock variables of block j'. So all first derivatives of F<sub>j'</sub> vanish where these variables vanish, also those in y and in the absorber variables, whatever the values of the latter.

## 3. Second derivation of the critical step (d')

No polar coordinates, no δ's, and no use of |χ| ≤ 3 for the free part. Fix the segment i, t<sub>0</sub> = iτ. Put w<sub>0</sub> = y, w<sub>p</sub> = v<sub>p</sub>; frozen frequencies ω̄<sub>0</sub> = ω<sub>i,0</sub>, ω̄<sub>p</sub> = ω<sub>i,p</sub>; ϑ<sub>0</sub> = θ<sub>i</sub>, ϑ<sub>p</sub> = θ<sub>i,p</sub>; B<sub>0</sub> = 1, B<sub>p</sub> = b<sub>i,p</sub>; W<sub>0</sub> = 1, W<sub>p</sub> = n<sub>p</sub><sup>2s</sup>. Then ℓ<sub>i</sub> = Σ<sub>q=0</sub><sup>k</sup>B<sub>q</sub> Im[e<sup>iϑ<sub>q</sub></sup>w<sub>q</sub>] and, with Δ<sub>q</sub>(t) = ω<sub>q</sub>(|w<sub>q</sub>(t)|)−ω̄<sub>q</sub> and the force κ<sub>q</sub> (= k<sub>0</sub>, h<sub>p</sub>),

w<sub>q</sub>(t) = e<sup>-iω̄<sub>q</sub>(t−t<sub>0</sub>)</sup>w<sub>q</sub>(t<sub>0</sub>)+∫<sub>t<sub>0</sub></sub><sup>t</sup>e<sup>-iω̄<sub>q</sub>(t−t')</sup>\[κ<sub>q</sub>−iΔ<sub>q</sub>w<sub>q</sub>\](t')dt'.

*Free part.* w<sub>q</sub>(t<sub>0</sub>) = ϱ̄<sub>q</sub>e<sup>-iᾱ<sub>q</sub></sup>, ϑ<sub>q</sub> = ᾱ<sub>q</sub>+ω̄<sub>q</sub>τ/2, so the free part of ℓ<sub>i</sub> is −ΣB<sub>q</sub>ϱ̄<sub>q</sub> sin(ω̄<sub>q</sub>(t−t<sub>i</sub>)) = −f<sub>i</sub>(t−t<sub>i</sub>).

*Force of pulse i.* It is κ<sub>q</sub> = (εP/2)W<sub>q</sub>B<sub>q</sub>|q<sub>i</sub>|<sup>D</sup>e<sup>-iϑ<sub>q</sub></sup>, and Im[e<sup>iϑ<sub>q</sub></sup>e<sup>-iω̄<sub>q</sub>(t−t')</sup>e<sup>-iϑ<sub>q</sub></sup>] = −sin(ω̄<sub>q</sub>(t−t')). So its contribution is −(εP/2)ΣW<sub>q</sub>B<sub>q</sub>²∫|q<sub>i</sub>|<sup>D</sup> sin(ω̄<sub>q</sub>(t−t'))dt'. (Conceptual reason: the flow of P|q<sub>i</sub>|<sup>D</sup>ℓ<sub>i</sub> leaves ℓ<sub>i</sub> invariant, {ℓ<sub>i</sub>,ℓ<sub>i</sub>} = 0; only the rotation between t' and t matters.) The other pulses have total weight ε<sup>10</sup>. With |ω̄<sub>0</sub>| ≤ Ω, |ω̄<sub>p</sub>| ≤ 2kω<sub>\*</sub>, W<sub>p</sub>b<sub>\*</sub> ≤ 1/m: the total force part is ≤ (3/2)ΩεPτ²+kb<sub>\*</sub>·(5/2)kω<sub>\*</sub>εPτ²/m.

*Frequency shift.* |Δ<sub>0</sub>||y| ≤ a<sub>1</sub>·1.53R·2εPτ·0.77R ≤ 2.4a<sub>1</sub>R²εPτ; |Δ<sub>p</sub>||v<sub>p</sub>| ≤ 4β·(2εPτ/m)·2β = 16β²εPτ/m. Integrate over a time ≤ τ.

Since kb<sub>\*</sub>(5/2+1)kω<sub>\*</sub>/m = 84Ωk<sup>5/2</sup>/m ≤ 1 and 16β² ≤ kω<sub>\*</sub> for small ε,

|ℓ<sub>i</sub>(t)+f<sub>i</sub>(t−t<sub>i</sub>)| ≤ ((3/2)Ω+2.4a<sub>1</sub>R²+1)εPτ².

*Free part by divided differences.* f<sub>i</sub>(0) = 0 and f<sub>i</sub>'(x) = ϱ<sub>i</sub>ω<sub>i,0</sub>Σ<sub>q=0</sub><sup>k</sup>χ<sub>q</sub>h(X<sub>q</sub>), χ<sub>0</sub> = 1, h(X) = cos(√X x). By Newton's remainder formula Σχ<sub>q</sub>h(X<sub>q</sub>) = h[X<sub>0</sub>,…,X<sub>k</sub>]Π<sub>p</sub>(X<sub>0</sub>−X<sub>p</sub>) = (h<sup>(k)</sup>(ξ)/k!)Π<sub>p</sub>(X<sub>0</sub>−X<sub>p</sub>) with ξ ≥ 0. As cos(√X x) = ₀F₁(;1/2;−x²X/4) and |₀F₁(;c;−t)| ≤ 1 for c ≥ 1/2, t ≥ 0 (Poisson's integral), |h<sup>(k)</sup>(ξ)| ≤ x<sup>2k</sup>k!/(2k)!. Hence

|f<sub>i</sub>(x)| ≤ ϱ<sub>i</sub>|ω<sub>i,0</sub>|·|x|<sup>2k+1</sup>Π<sub>p</sub>|ω<sub>i,0</sub>²−ω<sub>i,p</sub>²|/((2k)!(2k+1)) ≤ RΩ|x|((1+e)ω<sub>\*</sub>|x|)<sup>2k</sup>(k!)²/((2k)!(2k+1)).

This is smaller than the bound of the text. So (d') holds with C<sub>3</sub>' = 1.5Ω+2.4a<sub>1</sub>R²+2.

Numerical controls: the decomposition term by term on one segment (t8), difference ≤ 2·10<sup>-13</sup>; the last formula in 4000 random cases with 160 digits, never violated, ratio up to 0.99999996 (t5). The order εPτ² in (d') is sharp: after the pulse ℓ<sub>i</sub>(t) ≈ −γ(ω<sub>i,0</sub>+2a<sub>1</sub>ϱ<sub>i</sub>²)(t−t<sub>i</sub>).

## 4. Sections 2 to 4 (second reader)

*Lemma 1.* EK(t) = (1/Λ)∫<sub>Λ</sub><sup>2Λ</sup>e<sup>-iνt</sup>dν has modulus ≤ 2/(Λ|t|). ψ'' ≤ 1 (variance on an interval of length 2), so both tails give 2exp(−mx²/2); x = μ/8 for real and imaginary part gives 4exp(−mμ²/128), and √2μ/8 \< μ/4. At most 1+8ΛT'/μ grid points; |K'| ≤ 2Λ and 2Λδ = μ/4. Correct.

*Lemma 2.* Correct; d must be an integer, and it is.

*(3.1) to (3.6).* Correct, see 2(a). |K(t)| ≥ 1−Λ²t²/8 since |ν<sub>n</sub>−3Λ/2| ≤ Λ/2; Bernoulli gives (1−1/(2D))<sup>D</sup> ≥ 1/2; 2/(Λ√D) ≤ τ/2.

*Lemma 3.* Correct. The Hölder step: (2(ρ/r)<sup>D</sup>)<sup>1−1/D</sup>(2r<sup>-D</sup>)<sup>1/D</sup>ρ = 2(ρ/r)<sup>D</sup>. The vectors c̄<sub>i</sub> have the same Γ. The derivatives with respect to w<sub>n</sub>, with signs, were checked by t1 D.

*Proposition 4.* (4.1) to (4.3), Step 1 (ετT' ≤ 8ε<sup>15/8</sup>m<sup>1/4</sup>, ετT'² ≤ 8ε<sup>3/4</sup>m<sup>1/4</sup>), (a) to (f), and the continuation argument are correct with the printed constants; C<sub>1</sub> = 3RΩ/r² fits 2σ<sub>0</sub>·3RΩτ·ε/(2r²). Step 3: Φ(x) = x gives by uniqueness and induction one orbit of one autonomous system. 𝒞<sub>0</sub> is a point, so |y(0)| = R/4.

## 5. Numerical controls (no proof)

**Section 9.** Rerun of `sim2.py`: without absorbers (Λ = 100) 0.25 → 0.321258 (predicted 0.321273), clock actions 1.463 %; two absorbers 0.321273, clock actions 0.0022 %. My own integrator with the author's clock frequencies gives 0.3212576, 1.463 % and 0.3212731, 0.0022 %. So the numbers of Section 9 are correct. `check.py` reports no violated inequality.

**Own integrator (t3).** One block of Section 6 with the true weights n<sup>2s</sup>, a<sub>n</sub> = n<sup>2s'</sup>, ω<sub>\*</sub> = m<sup>2s+2</sup>, Λ = m<sup>2s+4</sup>, all M pulses present all the time, collocation of order 24. Only εP is a free parameter; it is fixed by γ = R/(2M), so in these toy instances εPτ is small, but εP is not. m = 81 (m = 100 for M = 1200), D = 40, M = 100, 300, 1200, k = 0,…,12, s = 1/4 and 1, λ<sub>1</sub> = 0.3, −0.25 (ω<sub>0</sub> changes sign), −0.0625 (ω<sub>0</sub> = 0 at the start), −20. The table is for s = 1/4, s' = 0.1, R = 1, λ<sub>1</sub> = 0.3.

| case | \|y\|/R at the end | max\|ℓ<sub>i</sub>\|/(εPτ²) | max\|J<sub>n</sub>/σ<sub>0</sub>²−1\| |
|---|---|---|---|
| k = 0, M = 100 / 300 / 1200 | 0.74999996 to 0.74999999 | 1.83 / 5.49 / 20.9 | 1.2·10<sup>-6</sup> (M = 300) |
| k = 2, M = 100 / 300 / 1200 | 0.75000000 | 0.0280 / 0.0281 / 0.0268 | 3.6·10<sup>-9</sup> (M = 300) |
| k = 1, 3, M = 300 | 0.75000000 | 0.0281 / 0.0282 | 3.6·10<sup>-9</sup> |
| k = 5, 8, 12, M = 300 | 0.75000000 | 0.0285 / 0.0289 / 0.0295 | 3.6 to 3.7·10<sup>-9</sup> |
| k = 2, τ·16 and τ/16 | 0.75000000 | 0.0281 / 0.0281 | |

This is the scaling claimed in (d'); C<sub>3</sub> is about 38 here. The slight growth with k is the term Σ<sub>p</sub>n<sub>p</sub><sup>2s</sup>b<sub>i,p</sub>²ω<sub>i,p</sub> of my second derivation: relative to k = 1 it predicts 1.0024, 1.0056, 1.0136, 1.0283, 1.0508 for k = 2, 3, 5, 8, 12, observed are 1.0021, 1.0053, 1.0135, 1.0281, 1.0513 (t9). This term is O(4<sup>2s</sup>Ω²k³/m²) and disappears for large m. If ω<sub>\*</sub> is enlarged on purpose, the Taylor remainder of f<sub>i</sub> becomes visible for k = 1 (0.058, 0.149, 0.50 for kω<sub>\*</sub>τ = 0.37, 0.73, 1.46), and it is much smaller for k = 2, 3, as it must be. In the cases λ<sub>1</sub> = −0.25, −0.0625 and s = 1 the constant is 0.020, 0.023, 0.029. In the case λ<sub>1</sub> = −20 it is 0.27 (C<sub>3</sub> = 314). These toy instances violate some of the "small ε" conditions, for example (4m)<sup>2s</sup>b<sub>\*</sub> ≤ 1/m by a factor 1.4 to 5 in the table and by a factor of about 20 for s = 1 and for λ<sub>1</sub> = −20. Only in the last case one box is exceeded: |ϱ<sub>p</sub>−β| reaches 1.045 times 2iγ/m. This does not contradict the text, which assumes the condition.

The order of vanishing of ℓ<sub>i</sub> along the free orbit, computed from the definition with complex variables (t1 C), is 3, 5, 7, 9 for k = 1, 2, 3, 4, with the leading coefficient of 2(d).

**Step 2' for all x, not only the fixed point (t6).** Random points and corners of 𝒦, three parameter sets which satisfy (6.1), (4m)<sup>2s</sup>b<sub>\*</sub> ≤ 1/m and the bounds 1/(8m) of Step 1' literally (m = 128 or 200, k = 1, 2, 3, Λ enlarged by a factor 2000 to 5000): every segment ends in 𝒞<sub>i+1</sub> (largest ratio 0.995). In instances where the bounds of Step 1' fail (T' ≪ 1, boxes for J and φ too wide) the ϱ-box is missed (ratio up to 3.5); so this smallness condition is really used.

**Inequalities "for small ε" (t4).** My own list for Section 6 has 49 entries. All hold on a grid 2·10⁴ ≤ √L ≤ 10⁹ in 66 parameter sets (s from 0.01 to 10, R from 10<sup>-3</sup> to 10³, |λ<sub>1</sub>| ≤ 10³, a<sub>1</sub> from 10<sup>-6</sup> to 1); the binding one is T' ≤ ε<sup>-9/8</sup>. Analytically, apart from trivial ones and from the choice of C in (3.1), each is of one of two types ((3.3) after taking logarithms): (polynomial in L, Ω, R, 1/R, 4<sup>s</sup>)·m<sup>-a</sup> ≤ 1 with a ≥ 1/8, or ε<sup>b</sup>·e<sup>O(√L log L)</sup> ≤ 1 with b ≥ 1/8. Both hold for all sufficiently small ε.

## 6. Findings (all editorial)

**E1. Section 6, conclusion, with Section 5, first paragraph.** "The rest is as in Section 5" imports the sentence "For n ≥ 2 in no G<sub>j</sub> put λ<sub>n</sub> = 0". The absorber indices are in no G<sub>j</sub>, so read literally this contradicts λ<sub>n<sub>p</sub></sub> = pω<sub>\*</sub>. Correct text: "For n ≥ 2 in no block {2m<sub>j</sub>,…,3m<sub>j</sub>+k<sub>j</sub>−1} put λ<sub>n</sub> = 0."

**E2. Section 6, conclusion.** "On the orbit of block j all derivatives of F<sub>j'</sub>, j' ≠ j, vanish" is true for the first derivatives, and only these are needed; the derivatives of order D<sub>j'</sub> in the clock variables do not vanish. Correct text: "all first derivatives".

**E3. Step 1'.** The range of ϱ is used later (|ω<sub>i,0</sub>| ≤ Ω, ϱ<sub>i</sub> ≤ R, strictness in (4.5')) but not repeated. Add: "As in Step 1, R/4 ≤ ϱ ≤ 0.76R in the boxes."

**E4. Step 1'.** ηT' ≤ ηT'² needs T' ≥ 1. Add: "since T' ≥ 4R/ε ≥ 1 for small ε" (`check.py` tests this inequality, the text does not mention it).

**E5. Steps 3 and 3'.** "(4.5) is a compact subset" is not literally true, because α (and α<sub>p</sub>) are not bounded in (4.5), (4.5'). Correct text: "The solutions exist on the closed segment and stay in the open region ϱ > 0, ϱ<sub>p</sub> > 0, J<sub>n</sub> > 0; so the end point depends continuously on the initial point and the parameters."

**E6. (d') and "Size".** 16β² ≤ kω<sub>\*</sub> is used silently for small ε (`check.py` tests it; one half-sentence in the text is enough). The extension of ℓ<sub>i</sub> used in "Size" is not written down; it is (e<sup>iθ<sub>i</sub></sup>z<sub>1</sub>−e<sup>-iθ<sub>i</sub></sup>w<sub>1</sub>)/(2i)+Σ<sub>p</sub>b<sub>i,p</sub>n<sub>p</sub><sup>s</sup>(e<sup>iθ<sub>i,p</sub></sup>z<sub>n<sub>p</sub></sub>−e<sup>-iθ<sub>i,p</sub></sup>w<sub>n<sub>p</sub></sub>)/(2i).

**E7. Boxes.** C<sub>2</sub> is used before it is chosen. The text says so, and there is no circle. Clearer: "Put C<sub>3</sub> = 14Ω+4a<sub>1</sub>R²+2 and C<sub>2</sub> = 3C<sub>3</sub>/r²" at this place.

**E8. Section 9.** "The inequalities used 'for small ε' were also evaluated … all of them hold" is slightly too strong. `check.py` does not contain k ≤ m, r² ≤ Λ, Ω ≤ ω<sub>\*</sub>, εPT' ≤ 5R√D/μ, |α'| ≤ Ω, 0.76R, 0.77R, 0.75R². They are trivial, and I checked them (t4). Write "The main inequalities", or add them.

**E9. Title of Section 6.** "Polynomial growth" is only an upper bound; λ<sub>n</sub> = 0 for infinitely many n. The theorem states this correctly. If a two-sided statement is wanted, it is free: F does not depend on z<sub>n</sub> for n in no block, and these z<sub>n</sub> vanish on all orbits used. So one may put λ<sub>n</sub> = n<sup>2s+3</sup> there, and then c(s)n<sup>2s+2</sup> ≤ λ<sub>n</sub> ≤ n<sup>2s+4</sup> for all n ≥ 2 and ε<sub>\*</sub> small.

**E10. Outside my part, seen while reading.** (i) Section 7: "with bounded X" should read "with X bounded on bounded sets"; "The time is ε<sup>-1-b<sub>j</sub></sup>" should read "at most". (ii) Sections 1 to 5 refer to the statement which the author was given ("the task"); for publication the hypotheses (H1) to (H3) must be written out. (iii) Section 8: the data of both quoted papers are correct (arXiv API, Crossref). Crossref also lists J. Bourgain, *On diffusion in high-dimensional Hamiltonian systems and PDE*, J. Anal. Math. 80 (2000), 1–35. I have not read it; the authors should look at it before they fix the attribution. (iv) Letters with two meanings: v (Lemma 3 and absorbers), η (Section 3 and boxes), b (exponent, vector, coefficients), e.

## 7. General points

- Constants used before they are chosen: only C<sub>2</sub>, announced and harmless (E7).
- Forbidden dependence: none. C<sub>2</sub>, C<sub>3</sub> depend on R, λ<sub>1</sub>, a<sub>1</sub>; C in the time bound on s, R; ε<sub>\*</sub> on s, R, λ<sub>1</sub>, a<sub>1</sub>. s' enters only through a<sub>n</sub>n<sup>-2s</sup> ≤ 1.
- Sentences stronger than the proof: E2 (wording), E8 and E10(i); the last two are outside the proof.
- Hidden genericity or smallness: none beyond "for small ε" (E4, E6).
- Quoted theorems: Hoeffding is proved in the text; Brouwer, continuous dependence and Lagrange interpolation are used under their hypotheses.
- Attempts to break the statement: ω<sub>i,0</sub> = 0 and \< 0, large |λ<sub>1</sub>|, s small and large, a<sub>n</sub> = n<sup>2s'</sup> maximal, corners of the boxes, energy balance. On the computed orbits H+εF is conserved, and to leading order the absorbers pay the energy gained by mode 1, because Σχ<sub>p</sub> = −1 (this is (6.3) for l = 0). No contradiction found.

## 8. Limits of this audit

The numerical instances are toy instances (m ≤ 200); the true threshold √L ≈ 2·10⁴ means m ≈ e<sup>20000</sup> and cannot be simulated. They test formulas and scaling, not the asymptotic statement, which rests on the proof. I read Sections 1, 7 and 8, but did not audit them; of Section 5 I checked the parts that Section 6 uses ((A), (B), (C)), and they are correct. I did not judge novelty.

## 9. Files

In the folder `checks/loss-of-stability-audit-2`: `t1_algebra.py`, `t3_block.cpp`, `t3b_block.cpp`, `t4_inequalities.py`, `t5_size_and_remainder.py`, `t6_boxes.cpp`, `t7_h3.py`, `t8_second_derivation.py`, `t9_k_dependence.py`, and their outputs.
