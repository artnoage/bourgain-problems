*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version of the second proof for P138, now `INDEPENDENT-PROOF.md` and `INDEPENDENT-PROOF-2.md`: Sections 0 to 6 line by line, with a reading of Sections 7 to 10; the other parts are the subject of the reports `AUDIT-INDEPENDENT-PROOF-B.md` and `AUDIT-INDEPENDENT-PROOF-C.md`. The findings F1 to F5 are carried out in the published version. What the audited version called "targets 1, 2, 3" are the three weaker statements which the published version lists in Section 0. The remarks R1 to R3 ask for no change, and the second derivations in Section 4 are not repeated in the proof. The programs are in `checks/independent-proof-a`. sha256 of the original report: 6be6978353d274d9db01a2951ee2f571bf49ac88d40e6ddba22015ff5fc63ce2.*

# Audit A of the second proof: Sections 0 to 6, and the use of their lemmas in Sections 7 to 10

**Audited version: version 2 (v2)**, 46,986 bytes, sha256 `2ccf74f18181b5e5546b86e7fa07addba00b65f54cf949badfdec93538480c13` (hash checked before the work on v2 and again at the end).

I first audited version 1 (v1). Then I made my own comparison of v1 and v2, word by word. It is identical to the list of changes of the author, so nothing else was changed. I read every change, and then read Sections 0 to 10 of v2 completely a second time. All places below refer to v2.

## 1. Verdict

**Sections 0 to 6 as a whole: VALID.** I found no gap, no false statement, no constant that is used before it is chosen, and no unstated assumption. The findings in Section 2 of this report are editorial; none is needed for correctness.

| Item | Verdict |
|---|---|
| Section 0: conventions, (i), the remark on target 3 | VALID |
| Section 1: Proposition 1 implies the Theorem, Steps 1, 2, 3, 4 | VALID |
| Section 2: brackets, the lattice 𝒦 | VALID |
| Lemma 2.1 with (2.1) | VALID |
| (2.2) | VALID |
| (3.1), (3.2), (3.3), (3.4), (3.5) | VALID |
| Lemma 4.1 | VALID |
| Lemma 4.2 (a), (b) with (4.1), (c), (d), (e) | VALID (each part) |
| (5.1), (5.2) | VALID |
| Lemma 5.1 | VALID |
| Lemma 5.2 with (5.3), (5.4) | VALID |
| Lemma 5.3 with (5.5) | VALID |
| Lemma 6.1 (a), (6.1), (6.2) | VALID |
| Lemma 6.2 | VALID |
| Use of these lemmas in Sections 7 to 10 | hypotheses satisfied at every place |

Scope: the Theorem also rests on Sections 7 to 10, which are not my part. I read them twice for the use of the lemmas and saw no error, but I give no formal verdict on them.

## 2. Findings

| No. | Place in v2 | What | How serious | Corrected text |
|---|---|---|---|---|
| F1 | Section 2, proof of Lemma 2.1, "So the sum over S is the elementary symmetric polynomial e\_t" | If t>\|Λ∖W\| there is no S and e\_t=0, but the expression by power sums is then zero only after M=ΣI\_n is inserted. So the representation is not unique for few modes. Example: N=1, r=4; the coefficient of M²ΣI\_n² is −72 if these zero sums are expanded and +72 if they are left out. Both are correct, and both only change b\_κ by O(κ²). | cosmetic | add "(if t>\|Λ∖W\| this is 0; one may leave it out)" |
| F2 | Section 5, proof of Lemma 5.2, "which may be differentiated term by term" | For points on the boundary of 𝒴\_i^{δ'+δ} one needs that the series converges a little further. It does. | cosmetic | add "(the same argument applies to y+ε(R\_n)\_n for small ε>0, so y is an interior point of the domain of convergence)" |
| F3 | Section 4, proof of Lemma 4.2(b), choice of C\_1 | "C as large as needed here and in (c)" must also cover \|e\|≤\|k\|+5≤p\_i in (e). Trivial, since p\_i≥Cq²Q². | cosmetic | "here, in (c) and in (e)" |
| F4 | Section 7.1, (7.1) (not my part) | y(u)∈𝒴\_i^{1/2} uses 1/100+1/(4#\_i)+1/4≤1/2, which needs #\_i≥2. This is stated only later, in (7.2). | cosmetic | add "(#\_i≥#\_0≥8 for λ\_0 large)" |
| F5 | Section 0 "targets 1, 2, 3"; Section 11 and the two supplements: names of files that are not published | Labels that a reader cannot resolve. So I can confirm the remark on target 3, but not the sentence that targets 1 and 2 follow. | cosmetic | define or delete them |

Remarks without a request for change:

- R1. In v1 the parts Z^{(i)} were defined "without its constant". For i≥0 this was not a function on the union 𝒱\_i, because the constant term of a series in the frame (i,ξ) depends on ξ. I had found this slip independently. v2 repairs it completely: Z^{(i)} is the whole k=0 part, and constants drop out in {·,·}, in ∂\_I, in g\_k and in Lemma 6.1.
- R2. The restriction ν≠l in Lemma 6.2 is necessary for a bound that is uniform in N. Example: f=cI\_l² with l outer in both frames. In f̂^ν the monomial X\_l² has weight 1, but ∂\_{I\_l}f=2cI\_l has weight ⟨l⟩ for ν=l, and ⟨l⟩ is not bounded in N. In (7.6) only k\_ν=0 is used with a weight, so ν≠l holds there.
- R3. Lemma 4.2(c) is true with the numerical constant 36 instead of p\_i (Section 4.3 below). This is not needed.

## 3. Re-derivation, statement by statement

### 3.1 Section 1

*Step 1.* While ‖u(t)‖\_{H^1}≤2δ, conservation of M and H gives ‖u(t)‖²≤δ²+C'δ⁴+C'(2δ)⁴=δ²+17C'δ⁴\<4δ², so the bound 2δ is not reached. C' depends on f only, and the argument is the same for Φ^N, the flow of H on V\_N. H^1 local theory, the tame estimate and Gronwall give global solutions on B and persistence in every H^s, hence C(ℝ;C^∞). In the estimate of w the set {𝒩(u(s)):|s|≤t} is compact in H^1, so 1−Π\_N tends to 0 uniformly on it.

*Step 2.* E⁺≤M·max\_Λ 1/a\_n\<∞, E⁺ is a supremum of continuous functions, and it is invariant. {E⁺−E≤1} is the intersection of the sets in (★) over T, so its measure is ≥1/4 by continuity from above. This is where (★) is needed for all T with the same constant, for the one fixed λ\_0. G\_N·rho\_N has the density const·1\_{S\_N}e^{−E⁺} with respect to Lebesgue measure; both factors are invariant and Liouville's theorem applies. Z\_N≥e^{−1}(1/4−1/8).

*Step 3.* L^1(rho) is separable, so bounded sets of L^∞(rho) are sequentially weak-\* compact. The test functions 1 and 1\_{B^c} give ∫g drho=1 and mu(B^c)=0, since ‖Π\_Nu‖↑‖u‖.

*Step 4.* In both limits a bounded sequence of functions that converges pointwise is paired with g\_N, which converges weak-\* and is bounded by 8e. First replace the functions by their limits (dominated convergence), then use weak-\* convergence with the fixed bounded Borel functions φ and 1\_B·φ∘Φ\_t. No strong convergence of g\_N is needed. So (Φ\_t)\_\*mu=mu on H^1. mu(C^∞)=1 because mu≪rho. mu(Φ\_t^{-1}B)=1 for rational t and continuity in t give mu(X)=1; X is invariant. By Lusin–Souslin the Borel sets of C^∞ are the traces of those of H^1, so mu is invariant as a Borel measure on C^∞(T).

### 3.2 Section 2

*Lemma 2.1.* For fixed (k,m°) the set S runs through all subsets of Λ∖W of size t=r−|k|/2−|m°|, and the coefficient does not depend on S because the modes in S contribute 1/(1!1!)=1. After Newton's identities the only factor that can create a pair (0,1) is the power sum with j=1 over all of Λ. This is M, and it is frozen. Factors I\_n^j with j≥2 give m\_n≥2; factors with n∈W meet k\_n≠0 or m°\_n≥2. A monomial (k,m) determines m°≤m and the factors up to C(r) choices, so the bounds are uniform in N. Degree 2 disappears; degree 4 contains only ΣI\_n² and u^{(k)}, |k|=4.

*Examples (k=0 parts):* r=2: 2M²−ΣI\_n². r=3: 6M³−9MΣI\_n²+4ΣI\_n³. r=4: ΣI\_n² has the coefficient −72M². So b\_κ=b+O(κ), and |b\_κ|≥0.9|b| for κ≤κ\_0(f). On 𝒯 one has M≤Σ10λ\_na\_n≤κ\_0 for λ\_0 large, so b\_κ is bounded away from 0 where it is used.

*(2.2).* H(u)=𝓗^{M(u)}(u) gives dH=d𝓗^κ+(∂\_κ𝓗^κ)dM on {M=κ}. If u solves the equation of H and β'(t)=∂\_κ𝓗^κ(u(t)), then v=e^{iβ}u solves the equation of 𝓗^κ by gauge invariance. So all |u\_n(t)|² agree, hence E agrees.

### 3.3 Section 3

The breaks of φ are 1 and 5.5, φ(4.6)=0.52.

- *(3.1)* sup 2η\_i/ℓ\_i=1.10022; η\_i increases with i because each branch of min{0.4λ,(11/30)ℓ+λ/30,0.55ℓ} and σ\_i·min(λ,5.5ℓ\_i) do.
- *(3.2)* inf τ\_n/ℓ\_i=0.019816≥0.0198; 2(η\_{i+1}−η\_i)≤(22/30+0.0046)Δ≤0.74Δ\<1.06Δ, with Δ=ℓ\_{i+1}−ℓ\_i.
- *(3.3)* υ\_i/ℓ\_i∈[1.04,1.10022]. For υ\_{i'}−υ\_i≥0.007ℓ\_i: inner–inner ≥0.0106ℓ\_i; outer–outer ≥(22/3000)ℓ\_i=0.00733ℓ\_i; outer→inner ≥0.0273ℓ\_i; inner→outer does not occur. For i=−1: X̂^{(i')}/X̂^{(−1)}≤e^{−(2.08−1.6)λ\_0}.
- *(3.4)* The slopes of β\_i in λ lie in [0.19996,1]; β\_{−1} has slope 1 and β\_{−1}≥0.2λ\_n.
- *(3.5)* The sums converge over n∈ℤ and tend to 0 as λ\_0→∞, uniformly in i≥−1 and N.

### 3.4 Section 4

*Lemma 4.1.* Six legs with λ\_n≥ℓ\_{i+1} give 6·(11/30)Δ=2.2Δ, four legs with λ\_n≥5.5ℓ\_{i+1} give 4·0.55Δ=2.2Δ, and the σ-part gives σ\_\*·2200ℓ\_i=0.022ℓ\_i=2.2Δ. All three are equalities in the constants.

*4.2(a).* |k|≤B\_i(1.01)^i.

*4.2(b).* All cases checked, legs counted with multiplicity. No far leg or one far leg contradicts X≥12q²Q². Equal signs (2 or 3 far legs): ≥X²/2. Two far legs of opposite sign: |r|(2X−|r|)≥2X−1. Three far legs: (4.1) is an identity, A,B≥1 because nothing cancels in k, X≤A+B+qQ holds for each of |g\_1|,|g\_2|,|g\_3|, and 2AB≥2(A+B)−2. The modes n and −n need no extra case: as two far legs of opposite sign they have r=2n, with equal signs the case of equal signs applies, and with a third far leg (4.1) applies. For |k|=4, k·n²=−2(c−a)(c−b)≠0.

*4.2(c).* All cases checked, also when the largest far leg is g\_3. In the first case |g\_3|≤1.5|g\_1|+qQ, so |g\_1|≥(2/3)(X−qQ)≥X/2; in the second |g\_2|≥(X−qQ)/3≥X/4. The conditions on p\_i are 32q≤p\_iX^{2+θ}, 192≤p\_iX^θ, 128θqQ≤p\_i, 2048θ≤p\_i, 6144≤p\_iX^θ; all follow from p\_i≥Cq²Q². The proof uses (b) and not the reverse, so there is no circle.

*4.2(d).* log(1+2/(e^{x}−1))≤2e^{−x}(1+1/x). The sum over all n with ⟨n⟩≤p\_i splits into Σ\_{n∈ℤ}e^{−ε|n|^θ}≤1+2ε^{−1/θ}Γ(1+1/θ), a power of i, and 2p\_ie^{−0.0275ℓ\_i/B\_i}, which is ≤1 since ℓ\_i/B\_i≥c(λ\_0ℓ\_i)^{1/2}. K\_i is defined without p\_i, so C\_1 is chosen before λ\_0. For θ=1/100 the condition is about λ\_0≥10^{1500}, as the author says. This is finite, and that is all that is claimed.

*4.2(e).* n\_0≤|k|+1, and (|k|+1)^θ\<0.01·(1.01)^iλ\_0≤ℓ\_{i+1}−λ\_0 for λ\_0 large, uniformly in i. n\_0>N would give k=k\_low and s=0. So n\_0∈Λ, and k·e=|k\_low|\_2² since k\_{n\_0}=0. The bounds with 6 use |k\_low|\_2≥1.

### 3.5 Section 5

*(5.2)* (1−e^{−2τ})y²−⟨n⟩ξ≥(3/4)(ζ+z)²−ζ²/4 has nonnegative coefficients in z. In powers of y the statement is false (the constant term is ⟨n⟩ξ against 0). So the order ≪ must refer to z, as the text says.

*Lemma 5.1.* All one-mode cases (outer, inner; products, brackets; κκ'≥0, \<0) recomputed. The weight ⟨ν⟩ has to be paid only for v''=J\_ν. Then κ'=−κ. If κ'≠0, t̃\_ν pays; if κ=κ'=0, the bracket is zero and in the product one factor is J\_ν.

*Lemma 5.2.* The bracket estimate needs no smallness of χ. For the Lie series: Y(s) stays in 𝒴\_i^{δ'+3δ/4}; g and V converge at y°+ε(R\_n)\_n, so g(Y(s)) is analytic near every point of [0,1]. Pringsheim's theorem (nonnegative coefficients, so the point s=radius is singular) then gives a radius >1. W\_n: (5.4) with δ''=3δ/4 gives dW\_n/ds≤(8/3)χR\_n/δ, hence W\_n≤(1+2/3)R\_n\<2R\_n, and the continuity argument closes.

*Lemma 5.3.* For a mode that becomes inner, x=e^{−2τ^{(i+1)}}y²: ν≠n uses (ξ+x)^m≪y^{2m}; ν=n uses ξ+⟨n⟩x≪⟨n⟩y² (m=1) and m⟨n⟩ξ^{m−1}≤m(⟨n⟩ξ)^{m−1} (m≥2). For modes that stay inner only e^{−2τ} changes, and it decreases by (3.2). (5.5) is the substitution y\_n=y'\_nR\_n^{(i+1)}/R\_n^{(i)}.

### 3.6 Section 6

*Lemma 6.1.* (a) X' lies in the domain (1/8+1/4+1/4; for l=n 1/8+(1/8)^{1/2}); the second Taylor coefficient is ≥2^{−8}X̂\_lX̂\_n, and 2^{−7}X̂\_l² for l=n. (6.1): terms with m\_l=1 give 4ϵ/(⟨l⟩X̂\_l) from the weight ν=l; terms with m\_l≥2 gain x\_l/X'\_l≤4w\_l/⟨l⟩. (6.2): m\_l=1 gives 2^8, m\_l≥2 gives 2^7, both with 1/⟨l⟩. The same with l and n exchanged gives 1/⟨n⟩, hence 1/max(⟨l⟩,⟨n⟩). X\* may have negative entries; only |X\*\_n| enters.

*Lemma 6.2.* The shift X^♯\_ν=⟨ν⟩ξ\_ν is what the weight needs, as in Lemma 5.3. The domain sum is ≤2Σζ\_n/R\_n^{(i')}+max(X̂^{(i)}/X̂^{(i')})^{1/2}≤1/50+e^{−0.007λ\_0}≤1/8. For i'=−1 one has X̂^{(−1)}=(R\_\*/2)², so a mode contributes (X^♯\_n/X̂\_n)^{1/2}≤(ζ\_n/2)/(R\_\*/2)=ζ\_n/R\_\*, which is inside the bound 2ζ\_n/R\_n^{(−1)}. 𝐃\_i in the variables X gives 2max X̂^{(i)}≤2e^{−2.08ℓ\_i}.

## 4. Second derivations

The steps that I consider most critical in this part are Lemma 5.1 (weights, order in z), because the uniformity in N of the whole iteration rests on it, and Lemma 4.2(c), because the variation of E is uniform in N only through it. Lemma 5.2 is the third.

### 4.1 Lemma 5.2 without a differential equation and without Pringsheim's theorem

*Bracket.* Let 0≤δ\_1\<δ\_2≤1/2, η=δ\_2−δ\_1, y∈𝒴\_i^{δ\_2}, g=[G]^ν, V\_n=e^{2τ\_n}∂\_{y\_n}[F]^{ν\~}, ψ=𝐃\_i[F]^{ν\~}, and χ as in the text with δ'=δ\_1. All are series in z with nonnegative coefficients, so a(y+W)≥a(y)+W·∇a(y) for W≥0. Since ΣV\_n/R\_n≤χ, the point y+(η/χ)V(y) is in 𝒴\_i^{δ\_1}, so V·∇(𝐃\_ig)≤(χ/η)‖G‖\_{i,δ\_1}. The point y+ηR\_ne\_n is in 𝒴\_i^{δ\_1}, so 𝐃\_iV\_n=e^{2τ\_n}∂\_{y\_n}ψ≤χR\_n/η and Σ(𝐃\_iV\_n)∂\_{y\_n}g≤(χ/η)𝐃\_ig. With Lemma 5.1, ‖{G,F}‖\_{i,δ\_2}≤(2χ/η)‖G‖\_{i,δ\_1}, for every size of χ.

*Series.* Use this r times with loss δ/r each time: ‖ad\_F^rG‖\_{i,δ'+δ}≤(2χr/δ)^r‖G‖\_{i,δ'}. Since r^r≤e^r·r!, Σ\_r‖ad\_F^rG‖\_{i,δ'+δ}/r!≤‖G‖\_{i,δ'}/(1−x) with x=2eχ/δ. For χ≤δ/(8e) we have x≤1/4 and 1/(1−x)≤1+(4/3)x≤1+7.25χ/δ.

*Enough for all uses.* In 7.7, χ\_i/δ\_i≤8(i+2)²e^{−0.138ℓ\_i} is tiny, so (2χ\_i/δ\_i)(1+7.25χ\_i/δ\_i)≤4χ\_i/δ\_i and (7.12) is unchanged. In 7.3, χ≤Cp\_0R\_\*². The statement "Taylor series with radius >1" in 7.7 also follows, with radius ≥1/x≥4. So Pringsheim's theorem is not essential for the proof. ∎

### 4.2 Lemma 5.1 from the derivation property

One mode: a=u\_n, b=ū\_n, J, with the relation ab=ξ+J (outer n: ξ=0, τ=0). For J^ma^αb^β with αβ=0 the majorant is e^{−2τm}y^{S}, S=2m+α+β. Put x=e^{−2τ}y².

*Products.* The only reduction is a^cb^c=(ξ+J)^c, with majorant (ξ+x)^c≪y^{2c} by (5.2). So [vw]≪[v][w] (P).

*Brackets.* Let v'=J^{m'}u^{(κ')}, S'=2m'+|κ'|. The map D={·,v'} is a derivation with D(J)=iκ'v', D(a)=−i∂\_bv', D(b)=i∂\_av', where J=ab−ξ. Hence [D(J)]=|κ'|[v']≤S'[v']=y∂\_y[v']. By (P), [D(a)] and [D(b)] are ≪(m'e^{2τ}+|κ'|)e^{−2τm'}y^{S'−1}≪e^{2τ}∂\_y[v']. By the product rule and (P), for v=J^ma^αb^β,

[{v,v'}]≪m·e^{−2τ(m−1)}y^{S−2}·y∂\_y[v']+(α+β)e^{−2τm}y^{S−1}·e^{2τ}∂\_y[v']=(m+α+β)e^{2τ}e^{−2τm}y^{S−1}∂\_y[v']≪e^{2τ}∂\_y[v]·∂\_y[v'],

because m+α+β≤S. The bracket {u^{(κ)},u^{(κ')}} need not be computed. Several modes: Leibniz rule, as in the text.

*Weights.* The charge κ is additive. A result J\_ν has charge 0 and degree 1 in J. If κ'≠0, t̃\_ν(v')=⟨ν⟩. If κ'=0, then κ=0, the bracket vanishes, and J^{m+m'}=J forces m=1 or m'=1. ∎

### 4.3 Lemma 4.2(c) with a different case distinction

Notation of the text; G(x)=e^{2λ\_0+2|x|^θ}, X≥12q²Q², X≥Q², Q^θ≥4, λ\_0 large. Claim: |Σk\_n/a\_n|≤9X^{θ−2}|k·n²|G(X). As (1+X)^{θ−2}≥¼X^{θ−2}, this gives (c) with 36 instead of p\_i. If f,f' lie on the same side of 0 with X/2≤|f|,|f'|≤X, then |G(f)−G(f')|≤4θ|f−f'|X^{θ−1}G(X) (D).

*Near legs.* X^θ≥4Q^θ, so qG(Q)≤qe^{−X^θ}G(X). In each case below |k·n²|≥X/2, so this is ≤X^{θ−2}|k·n²|G(X) for λ\_0 large.

*Far legs of equal sign.* |k·n²|≥X²/2 and the sum is ≤3G(X)≤6X^{−2}|k·n²|G(X).

*Two far legs of opposite sign.* r=f\_1−f\_2≠0, |r|≤qQ, |k·n²|≥|r|(2X−|r|)−qQ²≥|r|X. By (D) the difference is ≤4θ|r|X^{θ−1}G(X)≤4θX^{θ−2}|k·n²|G(X).

*Three far legs, g\_3=g\_1+g\_2+R\_1.* Let A=|g\_3−g\_2|, B=|g\_3−g\_1|, and B≤A without loss (g\_1,g\_2 play the same role). A+B≥X−qQ, so by (4.1) |k·n²|≥(X−qQ)B−2q²Q²≥XB/2.

- If B≥X^{1−θ}, then X^{θ−2}|k·n²|≥1/2 and the trivial bound 3G(X)≤6X^{θ−2}|k·n²|G(X) is enough.
- If B\<X^{1−θ}, then |g\_2|≤B+qQ≤2X^{1−θ}, so G(g\_2)/G(X)≤exp(2^{1+θ}X^{θ−θ²}−2X^θ)≤e^{−X^θ}, because X^{θ²}≥2^{1+θ}. This is negligible as for the near legs. The largest mode is then g\_1 or g\_3 (it does not matter which), |g\_1−g\_3|=B\<X/2, both are on the same side with modulus ≥X/2, and (D) gives |G(g\_1)−G(g\_3)|≤4θBX^{θ−1}G(X)≤8θX^{θ−2}|k·n²|G(X).

The sum of all parts is ≤(1+6+1+8θ)X^{θ−2}|k·n²|G(X), which is below the claimed 9. ∎

The numerical test gives the largest quotient ≈θ (two far legs f, f+1), so the order X^{θ−2}|k·n²|G(X) is sharp.

## 5. Common points

**(1) Uniformity, order of the constants.** f, θ → C, δ\_0, κ\_0 → C\_1(θ) → λ\_0 → N, T → J. The numbers σ\_\*, ϵ\_\*, B\_i, δ\_i are explicit. K\_i does not contain p\_i or C\_1. All implied constants are independent of N, T, J, i, the mode and κ. The conditions on λ\_0 in Sections 3 to 6 are: e^{−0.0396λ\_0}≤1/4, (3.5), the conditions in 4.2(c), (d), (e), and 1/50+e^{−0.007λ\_0}≤1/8. In Section 7 also σ\_\*λ\_0≥1 is used, and it is stated there.

**(2) Exponents, recomputed in exact rational arithmetic.**

| Place | Exact value |
|---|---|
| 6·(11/30), 4·0.55, σ\_\*·2200·100 | 11/5, 11/5, 11/5 |
| inf τ/ℓ; sup υ/ℓ; inf slope of β | 0.019816; 1.10022; 0.19996 |
| Lie series −4.4+2.06+2.201; with (7.10): −2.339+2.201 | −0.139; −0.138 |
| next step −4.53+4.4·1.01; with the reserve 0.08 | −0.086; −0.006 |
| gradient of Z: −4.53+2.2008+2.32 | −0.0092 |
| Hessian of Z: −4.53+2·2.2008; for i'=−1: −4.7+3.2 | −0.1284; −1.5 |
| g\_k against the divisor: −2.07+2.06 | −0.01 |
| Lemma 8.1(b): −2.32+2.12 | −0.2 |
| Lemma 8.2: 2.02+0.006−2.06 | −0.034 |
| (7.2), mode that becomes inner | −0.02735 |
| Q\_4: 4(1.1+11σ\_\*)−4.4 | 0.00044 |

Every exponent has the sign that is needed. The small margins (0.0092, 0.006, 0.00044) are enough because λ\_0 is chosen last.

**(3) Well-definedness.** 𝒰\_i(ξ) and 𝒱\_i(ξ) are given by conditions on |u\_n|, so they and their unions are invariant under the torus. G\_k(I)u^{(k)} is the average of G(e^{iϑ}u)e^{−ik·ϑ} and does not see ξ; G\_k(I) itself is fixed on the dense set u^{(k)}≠0 and by continuity. On each 𝒰\_i(ξ) the absolutely convergent series has the same decomposition. So H\_i, P\_i, Z^{(i)}, ω\_i, F\_i are functions on the unions, and D(k) and the frames only enter bounds. With the v2 definition of Z^{(i)} this is correct also for the constants.

**(4) Small systems and examples.**

- N=1: 𝒦={j(1,−2,1)}, k·n²=2j≠0.
- |k|=4 with far modes: k=e\_m+e\_{m+3}−e\_{m+1}−e\_{m+2} has k·n²=4 for every m. Four far legs are therefore not in K\_{−1}, and Q\_4 stays in P\_0, where it is small enough.
- |k|=6, exact resonances k·n²=0: k=e\_{−2}+2e\_1−e\_2−2e\_{−1}, and with far modes k=e\_{m²−m}−e\_{m²−m+1}+e\_m+e\_{1−m}−2e\_0 (m≥3). So a threshold of order Q² in Lemma 4.2(b) cannot be avoided. These k have ⟨n\_1(k)⟩≤p\_i; they are controlled only by the condition (7.7) and Lemmas 8.1 and 8.2, that is by the twist, and k\_low≠0 is what makes this possible. For ⟨n\_1(k)⟩>p\_i Lemma 4.2(b) excludes resonances. If six or more legs have λ\_n≥ℓ\_{i+1}, then k∉K\_i, and Lemma 4.1 takes care of the term.
- n and −n (a\_n=a\_{−n}): e\_n−e\_{−n} alone violates the momentum condition; together with near legs only, |n|≤qQ/2, which is below the threshold; with a third far leg (4.1) applies.

**(5) Quoted theorems.** Each is used with its hypotheses: Newton's identities (rational coefficients); Pringsheim (nonnegative Taylor coefficients, finite radius); sequential weak-\* compactness (L^1(rho) separable); Liouville (Hamiltonian flow on V\_N); Lusin–Souslin (injective continuous map between Polish spaces); Schur's test (symmetric kernel, weight ⟨n⟩^{−1/2}); analytic dependence for a differential equation with analytic right side in finite dimension.

**(6) Strength of the sentences.** In Sections 0 to 6 no sentence claims more than is proved, except possibly the one on targets 1 and 2 (F5), which I cannot judge from the file.

## 6. Uses in Sections 7 to 10

| Use | Hypotheses |
|---|---|
| 7.3: Lemma 4.2(b) for K\_{−1}; Lemma 5.2 with δ=1/4, δ'=0 and then δ'=δ=1/4 | \|k·n²\|≥2 or ≥\|n\_1\|; δ+δ'≤1/2; χ≤Cp\_0R\_\*²≤1/16 |
| 7.3: Lemma 5.3 from −1 to 0 | norm finite on 𝒴\_{−1}^{1/2}, which contains 𝒴\_0 since R\_n^{(0)}≤R\_\*/2 |
| (7.4): (6.1) at (ξ,0) in the frame i' | w\_n=(ζ\_n/R\_n^{(i')})²≤10^{−4}, Σw\_n^{1/2}≤1/100; for i'=−1 X̂=(R\_\*/2)² fits |
| (7.6): Lemma 6.2 | l∈supp k and k\_ν=0, so ν≠l; for k\_ν≠0 only the version without weight is used |
| (7.8): Lemma 4.2(a), (b) | p\_ie^{−λ\_0}≤½(p\_i−1) |
| (7.9), (7.10): Lemma 5.1 | for k\_ν=0 the factors are functions with t̃\_ν=t\_ν; (5.1) applies because P\_i has no k=0 part and g\_k has no constant |
| (7.12): Lemma 5.2 twice | δ+δ'≤2δ\_i≤1/16, χ\_i≤δ\_i/4 |
| (C): (5.1), Lemma 6.1 | 3/4+1/100≤1−2δ\_i; the constant is removed before (5.1) is used |
| (B) at i+1: Lemmas 4.1, 5.3, (5.5) | S\_n≥\|k\_n\|, R^{(i+1)}≤R^{(i)}, y'∈𝒴\_i |
| Lemma 8.1: 4.2(e), (6.2), (7.4) | in case (a) w\_n≤1/64 and Σw\_n^{1/2}≤1/(8·8^{1/2})+1/100≤1/8; Schur's test for the symmetric kernel 1/max |
| Lemma 8.2: 4.2(d), (e) | only k with ⟨n\_1(k)⟩≤p\_i are counted; Σe\_n=0 keeps {M=κ} |
| Lemma 9.1: (3.4), (3.5) | ŷ∈𝒴\_i |
| Lemma 9.2: 4.2(c) | used only for ⟨n\_1(k)⟩>p\_i, where n\_1(k) is outer because #\_i≤p\_i; Σ\_fλ\_f⟨f⟩^{θ−2} converges, which gives uniformity in N |
| Section 10: (2.2), (3.2) | M is preserved by all maps; τ\_n^{(j)}≥τ\_n^{(i)} for j≥i |

All hypotheses are satisfied.

## 7. Computer tests

They are sanity checks and no part of a proof. The scripts are in the folder `checks/independent-proof-a`.

| Statement | Test | Result |
|---|---|---|
| Lemma 2.1 | exact expansion with frozen mass: r=2,3,4 for N=1,2,3; r=2,3 for N=4,5; r=5 for N=1,2; r=6 for N=1 | no (0,1), identity exact, coefficients do not grow with N |
| (2.2) | both flows integrated, N=1,2,3, f=y, y+y², −0.7y+0.4y²+0.9y³ | actions agree to 10^{−8} or better while they move by 10^{−4} to 10^{−1} |
| Section 3 | exact rational arithmetic at all break points, i up to 800 | all inequalities true |
| Lemma 4.1, (4.1) | exact | true |
| Lemma 4.2(b) | all near legs for Q≤4, q≤8, X near 12q²Q² | min \|k·n²\|/X=1.99 |
| Lemma 4.2(c) | θ=1/100, 1/200 with up to 9,000 digits; θ=1/2, 1/3 | true with a very large margin |
| my version of 4.2(c) | 70,000 random k tried, θ=1/2, 1/3, 1/5 | max quotient 0.503, 0.336, 0.200 against 9 |
| Lemma 4.2(e) | 70,221 random k, small N included | true |
| Lemma 5.1 | 10,368 one-mode cases with the worst constants, 2,975 random cases with several modes | no failure in the order in z; thousands of failures in powers of y |
| my version of Lemma 5.1 | 7,920 one-mode brackets, exact | derivation formula equals the formula of the text, no failure of ≪ |
| Lemma 5.2 | 395 random cases | bracket ≤0.153 of the bound, Lie series ≤0.77 of the bound |
| Lemma 5.3 | 4,315 cases | no failure |
| Lemma 6.1 | random series | at most 0.154 of the bounds |
| Lemma 6.2 | 2,942 cases | at most 0.099 of the bound for ν≠l; the excluded case ν=l violates it (quotient 12.4) |
| 1/max(⟨l⟩,⟨n⟩), first correction for f(y)=y | k=0 part of ½{Q,F\_{−1}} with K\_{−1} (Q=6) and with all \|k\|=4 | with K\_{−1}: \|coefficient\|·max(⟨l⟩,⟨n⟩)≤9 for N=24 and N=36; with all k it grows (25, 37) |

The last line shows why the four-leg terms must stay in P\_0: without the restriction in K\_{−1} the decay in (6.2) would fail.

## 8. Independence

I did not look for the checks which other AI agents had made for the author, and I used nothing from the first proof in this repository.
