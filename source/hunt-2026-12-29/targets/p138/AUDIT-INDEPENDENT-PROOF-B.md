*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version of the second proof for P138, now `INDEPENDENT-PROOF.md` and `INDEPENDENT-PROOF-2.md`: Sections 7 to 10 line by line, after a reading of Sections 0 to 6; the other parts are the subject of the reports `AUDIT-INDEPENDENT-PROOF-A.md` and `AUDIT-INDEPENDENT-PROOF-C.md`. The remarks R1 to R5 are carried out in the published version. The second derivations in Section 5 are not repeated in the proof. In Section 3 the letters (a) to (i) are groups of questions. The programs are in `checks/independent-proof-b`. sha256 of the original report: 8c7a5c74bb4c85a83d554616a60c3d377eef0c6b7ef945038b187914053756f0.*

# Audit B of the second proof: Sections 7 to 10

**Audited version: version 2 (v2)**, 46,986 bytes, sha256 `2ccf74f18181b5e5546b86e7fa07addba00b65f54cf949badfdec93538480c13`. I audited version 1 (v1) completely first. My own comparison of v1 and v2, word by word, is identical with the list of changes of the author, and I re-derived every changed place in Sections 5–10. A mechanical comparison confirms the author's statement for my part: in Sections 7–10 no number and no exponent of v1 was removed or altered; v2 only adds reasons and corrects the definition of Z^(i). The two supplements (now Parts A and B of `INDEPENDENT-PROOF-DETAILS.md`) are byte-identical with v1 and agree with the proof where they concern my part (one misprint, see R5).

**Result: no gap found. Sections 7–10 are VALID.** One slip of definition that I had found in v1 (minor) is correctly repaired in v2. Five editorial remarks remain; none is needed for correctness.

Basis: the lemmas of Sections 3–6 are taken as given and every hypothesis is checked where it is used. (I also re-derived them, without a program, and found no error.) After writing the report I read v2 once more from Section 3 to Section 10 and found nothing new. I did not use the first proof and did not look for other reports. All places below are places in v2.

## 1. Verdicts

| Item | Verdict |
|---|---|
| 7.1: domains, (7.1), (7.2) | VALID |
| Proposition 7.1 (A), (B), (C) with 7.2–7.7, (7.3)–(7.12) | VALID |
| Lemma 8.1 | VALID |
| Lemma 8.2 | VALID |
| Lemma 9.1 | VALID |
| Lemma 9.2 | VALID |
| Section 10, Steps 1–4 (Proposition 1, given Sections 2–9) | VALID |
| **Sections 7–10 as a whole** | **VALID** |

## 2. Findings

**Found in v1, repaired in v2**

1. (7.3, 7.7, Prop. 7.1(B); minor.) v1 defined Z^(i) as the k=0 part "without its constant". The constant term of the expansion is the value at I=(ξ,0). It depends on the centre, so this was not one function on the union 𝒱\_i. It did no harm, since f̂^ν omits m=0 and only derivatives of Z^(i) are used. v2 takes the whole k=0 part, h\_{i+1}=h\_i+Z^(i), and applies (5.1) to Z^(i) minus its constant term in the frame (i,ξ). This is correct and used consistently in (B), (C), 7.3 and 7.7.
2. (Section 10, Step 3; very minor.) v1 did not say why m\_κ is preserved for every κ and not only for almost every κ. v2 gives the right reason: Ψ\*dLeb=dLeb and Ψ\*dM=dM, and the Leray form on {M=κ} is unique because dM≠0 there.

**Remaining in v2 (editorial, optional)**

- R1. Prop. 7.1 (A), (C) for i=−1: Ξ\_{−1}, 𝒰\_{−1}(ξ), 𝒱\_{−1}(ξ) are used but not defined. Add in 7.2: "For i=−1 the only centre is the empty one: Ξ\_{−1}={∅}, 𝒰\_{−1}(∅)=𝒰\_{−1}, 𝒱\_{−1}(∅)=𝒱\_{−1}."
- R2. 7.4: at points with I\_l=0, ∂\_{I\_l} means the derivative of the power series (independent of the centre by continuity). In (7.5) put ξ\_l:=0 for outer l.
- R3. Section 4: if n and −n are both maximal in supp k, fix one choice of n\_1(k). Then each k is counted for exactly one f in Lemma 9.2.
- R4. 7.7, (B) for i+1, "y'∈𝒴\_i, since y'\_n≥y\_n": the full reason is Σy'\_n/R\_n^(i)=Σy\_n/R\_n^(i+1)≤1 and y'\_n≥y\_n≥ζ\_n for n∈In\_i.
- R5. The two supplements and Section 11 name files that are not published. In the second supplement (now Part B), line on Lemma 8.1, "b/4" should be "|b|/4", since b may be negative.

## 3. Line by line

**(a) 7.1.** (7.1): |u\_n|²≤ξ\_n+|J\_n|≤ζ\_n²/4+y\_n²/4, and e^{τ\_n}ς\_i^{1/2}/R\_n=1/(4#\_i²), so Σy\_n/R\_n≤0.01+1/(4#\_i)+1/4≤1/2. (7.2) for i=−1: 0.01R\_\*+e^{−1.06λ\_0}/(4#\_0)+R\_\*/8\<R\_\*/2. For i≥0 there are three groups.
- Old inner modes: ς\_{i+1}\<ς\_i/2.
- Modes outer at i+1: ratio of radii ≤e^{−0.00733ℓ\_i}≤1/8, contribution ≤1/32.
- Modes changing from outer to inner (4.6ℓ\_i\<λ\_n≤4.646ℓ\_i): 2η\_i(n)≤1.04326ℓ\_i against ς\_{i+1}^{1/2}=e^{−1.0706ℓ\_i}/(4#\_{i+1}²), contribution ≤0.01+1/(4#\_{i+1}).

The sum is ≤0.0725\<1/8.

**(b) 7.2.** The unions are open and invariant under all rotations, so G\_k(I)u^(k) is a Fourier component, hence one function. G\_k(I) is then fixed on a dense set and by continuity everywhere. The order of definition is Ξ\_i^−, H\_i on 𝒰\_i^−, ω^(i), Ξ\_i, F\_i on 𝒰\_i, then 𝓡\_i, Z^(i), P\_{i+1} on 𝒱\_i, then Ξ\_{i+1}^−. There is no circle, and 𝒰\_i^−⊂𝒱\_{i'} for all i'\<i by iterating (7.2). Changing the frame is a rearrangement of an absolutely convergent series. No constant accumulates with i: (B) carries π\_i≤1 explicitly and (C) is exactly e^{−4.53ℓ\_i}.

**(c) 7.3.** {h\_{−1},F\_{−1}}=−Q\_K. One index is fixed by momentum, so ‖P\_{−1}‖≤CR\_\*^4 without a factor N. Lemma 5.2 is used with (δ',δ)=(0,1/4) and then (1/4,1/4). 𝓡\_{−1} has size 𝔭\_0e^{−4.8λ\_0}. Quartic terms with four far legs have R\_n^(0)=r\_0, and 𝐃\_0[Q\_4]≤Cr\_0^4=Ce^{−4.4λ\_0−44σ\_\*λ\_0}; the last factor absorbs C, so they need not be removed. In this norm they could not be removed uniformly in N: for k=e\_m+e\_{m+3}−e\_{m+1}−e\_{m+2} one has k·n²=4, so ⟨n\_1⟩/|k·n²| is unbounded. Total ≤½e^{−4.4λ\_0}.

**(d) 7.4, 7.5.**
- (7.4): Lemma 6.1(b) applies at (ξ,0) with w\_n=(ζ\_n/R\_n^(i'))², also for i'=−1, where X̂=R\_\*²/4 is matched by ⟨n⟩ξ\_n≤ζ\_n²/4. Exponent −4.53+2.2008=−2.3292.
- (7.6): the b-part is ≤4|b||k|max X̂\_l^(i)≤4|b||k|e^{−2.08ℓ\_i}, also for outer l (this is why "inner" ends at 4.6ℓ\_i). The Z-part is Lemma 6.2, and the sum over i' converges.
- ⟨n\_1(k)⟩>p\_i: the perturbation ≤|k|e^{−λ\_0}≤p\_ie^{−λ\_0} is compared with ½|n\_1|>½(p\_i−1). The factor p\_i cancels, so it does not matter that p\_ie^{−λ\_0} is not small.
- (7.10): if k\_ν≠0, every monomial has weight ⟨ν⟩≤⟨n\_1(k)⟩. If k\_ν=0, then t̃\_ν=t\_ν, and Lemma 6.2 applies because every l∈supp k is ≠ν. In both cases 𝐃\_i(A/(D−g))≤(2/D)𝐃\_iA+(4/D²)(D/2)A≤(4/D)𝐃\_iA. With ⟨n\_1⟩/D≤4p\_ie^{2.06ℓ\_i} this gives the factor 16p\_ie^{2.06ℓ\_i}.

**(e) 7.6, 7.7.** Inner modes: e^{−2.339ℓ\_i}\<ς\_i/2. Outer modes: −2.339+2.201=−0.138. Φ\_{F\_i} is injective by uniqueness for the ODE of one function on the open set 𝒰\_i. (7.11) follows by differentiation. (7.12): Lemma 5.2 is used with (δ',δ)=(0,δ\_i) and (δ\_i,δ\_i), so δ+δ'≤1/16 and the hypothesis δ+δ'≤1/2, which is new in v2, holds (also in 7.3, where the sum is 1/4 and 1/2); 4χ\_i/δ\_i=32(i+2)²e^{−0.138ℓ\_i}≤e^{−0.13ℓ\_i}. (C): 3/4+1/100≤1−2δ\_i. For k∉K\_i, S\_n≥|k\_n| and Lemma 4.1 give the factor e^{−4.4(ℓ\_{i+1}−ℓ\_i)}. 𝒴\_{i+1}⊂𝒴\_i^{2δ\_i}: e^{−x}≤1−x/2 with x=2/((i+1)(i+2)), and 1/((i+1)(i+2))≥2δ\_i. Next step: 4.444+0.08=4.524≤4.53.

**(f) Lemma 8.1.** Case (a): on the whole segment |J\_n|≤ς\_{i'}/4 for n∈In\_{i'}, and the other coordinates lie in [0,10λ\_na\_n] by convexity. So the segment is in 𝒱\_{i'}(ξ|\_{In\_{i'}}), the domain of one series, although it need not lie in Ξ\_i^−. Negative X\*\_n are allowed in Lemma 6.1(b). Hardy: Schur's test gives norm ≤8 on ℓ²(ℤ). Case (b): the segment is not used; (7.4) holds at both ends with their own centres, and 4/ς\_{i'}=64#\_{i'}^4e^{2.12ℓ\_{i'}} gives −0.2. The sum over i' is ≤¼|b||t||k\_low|\_2², against 0.9|b||t||k\_low|\_2².

**(g) Lemma 8.2.** The law of I on the simplex is const·e^{−ΣI\_n/a\_n}. Any two bad points on a segment satisfy |t|≤4e^{−2.06ℓ\_i}/|b|, so all bad points of the segment do lie in ONE interval of that length. Density ≤|s|+1/L with |s|≤p\_ie^{2.02ℓ\_i}. L≥min I\_n/|e\_n| holds because e≠0 has entries of both signs. Number of vectors: 0.006−0.038\<−0.03.

**(h) Lemma 9.1.** The identity y\*^S/((R\_{n'}/ŷ\_{n'})ŷ^S)=4ϖ\_nϖ\_{n'}Π\_rest(y\*\_l/ŷ\_l) also holds for n'=n. The rest is never empty (|k|≥4). Further legs n (large |k\_n|) give 4ϖ\_n≤ϖ\_n^{1/2}. Worst case n' inner, n outer: c\_{n'}/c\_n≤1.91(p\_iλ\_{n'}/λ\_n)^{1/2}. Pairs from J^m drop out of the momentum sum. **Lemma 9.2.** Inner: 4η\_i=2.12ℓ\_i−2τ\_n and 2.12−2.34=−0.22. Outer: 2.201−2.34=−0.139 and λ\_n/⟨n⟩≤λ\_0+1. Energy far: Lemma 4.2(c) with D≥½|k·n²|; Σ\_fλ\_f⟨f⟩^{θ−2}\<∞ uniformly in N. Energy near: at most 2p\_i modes f, exponent −0.139. i=−1: exponent −1.6 three times.

**(i) Section 10.** Step 1: with c\_i included, the bound gives ≤½e^{−2τ\_n^(i)} (inner) and ≤½ (outer) times a\_n. This is i-typical with room, so the open-closed argument works and the orbit stays in 𝒰\_i(ξ|\_{In\_i}) by (A). Step 2: (10.1) gives |I\_n(v(t))−ξ\_n|≤e^{−2.2ℓ\_J}a\_n/100 for all |t|≤T, so Step 1 applies at every such t; total 0.21≤1. Step 3: correct, e^{−1/10} from E∘Ψ≤E+1/10. Step 4: measurability of Ξ\_J, Ψ, K\_κ in κ is indeed not needed. A is one fixed closed set, κ↦𝐏\_κ(A) and κ↦𝐏\_κ(I∉𝒯) are measurable by disintegration, and the lower bound is used pointwise. 0.91·0.75·e^{−0.1}=0.617>1/4.

## 4. Common and general points

1. **Uniformity.** Sums over modes occur only as Σζ\_n/R\_n, as 𝐃-norms (one leg free by momentum), in Hardy's inequality, as Σ⟨l⟩^{−2}, as Σλ\_f⟨f⟩^{θ−2}, and as a count of ≤2p\_i modes. No bound depends on N, T, J, i, a mode or κ; only J depends on N and T. Order of choice: f, θ; κ\_0; σ\_\*, B\_i; C\_1(θ); λ\_0 last.
2. **Exponents.** All recomputed in exact rational arithmetic, with the true maxima 2υ\_i≤2.20044ℓ\_i, η\_i≤0.55011ℓ\_i, τ\_n≥0.0198ℓ\_i. All are correct. The divisor exponent has the window 2.02\<2.06\<2.08 (measure loss; shift of the frequencies on 𝒴\_i).
3. **One function on unions.** Correct in v2, see (b).
4. **Small systems.** For N=1 there is no resonance. For N=2, k=2e\_{−1}+e\_2−2e\_1−e\_{−2} has |k|=6 and k·n²=0. Such k are controlled only by (7.7), and the loss of measure is paid by the twist (here e=k, k·e=10). Equal a\_n for ±n play no role.

No constant is used before it is chosen. I found no unstated genericity assumption and no sentence stronger than what is proved. The standard facts used in my part (Schur's test, conditional law of independent exponential variables, Markov's inequality, uniqueness for ODEs, uniqueness of the Leray form) are applied under their hypotheses.

## 5. Second derivations

**A. Lemma 8.1 with Lemma 8.2** (Lipschitz map on the whole closed set, then packing instead of conditional densities).

*Step 1.* Let S=Ξ\_i^−, −1≤i'\<i, ψ(ξ)=(∂\_{I\_l}Z^(i')(ξ,0))\_{l∈Λ}, and ε\_{i'}=ϵ\_{i'}max1/(X̂\_lX̂\_n)≤e^{−0.12ℓ\_{i'}}. Claim: |ψ(ξ)−ψ(ξ')|\_2≤c\_{i'}|ξ−ξ'|\_2 for all ξ,ξ'∈S, where c\_{i'}=max{9·2^9ε\_{i'}, 200#\_{i'}^4e^{−0.2ℓ\_{i'}}} (only the first term if i'=−1). Let d=|ξ−ξ'|\_2 and r=ς\_{i'}/4 (r=∞ if i'=−1).
- If d>r: (7.4) at both points gives |ψ|\_2≤1.52e^{−2.32ℓ\_{i'}}. The difference is ≤3.04e^{−2.32ℓ\_{i'}}d/r≤200#\_{i'}^4e^{−0.2ℓ\_{i'}}d.
- If d≤r: the segment lies in 𝒱\_{i'}(ξ|\_{In\_{i'}}) and satisfies the hypothesis of Lemma 6.1(b), as in (f). So ψ(ξ')−ψ(ξ)=∫\_0^1A(s)(ξ'−ξ)ds with |A\_ln|≤2^9ε\_{i'}/max(⟨l⟩,⟨n⟩) for l≠n and |A\_ll|≤2^9ε\_{i'}. Schur's test with ⟨n⟩^{−1/2} gives ‖A‖≤(8+1)2^9ε\_{i'}.

Hence k·(ω^(i)(ξ+te)−ω^(i)(ξ)) differs from −b\_κt|k\_low|\_2² by at most |t||k|\_2|e|\_2Σc\_{i'}≤36|t||k\_low|\_2²Σc\_{i'}. For λ\_0 with 36Σc\_{i'}≤0.4|b| this is Lemma 8.1.

*Step 2.* Let 𝔅\_k be the bad set, δ=5e^{−2.06ℓ\_i}/|b|, ρ=ϵ\_\*e^{−2ℓ\_{i+1}}/(2p\_i³), m=⌊ρ/δ⌋. Consider the translates 𝔅\_k+jδe, 0≤j≤m.
- They are pairwise disjoint, since two bad points on one line differ by less than δ (Step 1).
- They stay in the simplex: Σe\_n=0, and jδ|e\_n|≤ρp\_i≤½I\_n on 𝒯 for e\_n≠0.
- Along them E changes by at most ρΣ|e\_n|/a\_n≤ρp\_ie^{2ℓ\_{i+1}}≤1.

So 1≥(m+1)e^{−1}𝐏\_κ(𝔅\_k), and 𝐏\_κ(𝔅\_k)≤eδ/ρ=(10e·p\_i³/(ϵ\_\*|b|))e^{−0.04ℓ\_i}. Summing over e^{0.006ℓ\_i} vectors gives ≤e^{−0.03ℓ\_i}. ∎

**B. Lemma 9.1 with the energy estimate.** Take the test point y°\_n=R\_n/4, y°\_l=e^{0.01λ\_l}y\*\_l (l≠n), which is in 𝒴\_i for λ\_0 large. A monomial with k\_n≠0 has ratio ≤4ϖ\_nϖ\_{n'}Π\_reste^{−0.01λ\_l}, and ϖ\_{n'}≤2p\_i^{1/2}ϖ\_nΠ\_reste^{0.007λ\_l}. So [P^[n]]\(y\*)≤8p\_i^{1/2}ϖ\_n²‖P‖\_i. For the far energy let X=|f|>p\_i−1 and G(x)=e^{2λ\_0+2|x|^θ}.
- Two far legs of opposite sign, f\_1−f\_2=r≠0: |G(f\_1)−G(f\_2)|≤4θ|r|X^{θ−1}G(X) and |k·n²|≥|r|X.
- Three far legs, by (4.1): numerator ≤16θBX^{θ−1}G(X) up to smaller terms, |k·n²|≥AB, A≥X/4; or A,B≥X/8 and |k·n²|≥X²/64.
- Equal signs: |k·n²|≥X²/2.

In all cases |Σk\_n/a\_n|/D(k)≤C⟨f⟩^{θ−2}/a\_f. With the bound for P^[f] this gives 𝔭\_ie^{(2.201−4.4)ℓ\_i}Σλ\_f⟨f⟩^{θ−2}, as in the text. ∎

## 6. Attempts to break statements (evidence only, not proof)

- Lemma 5.1: 840 random exact cases, no failure. With t\_ν instead of t̃\_ν it fails, so the weight is needed. Lemma 5.3: 3000 exact cases, no failure. Lemma 5.2: 60 random cases, no failure.
- Lemmas 6.1, 6.2: random series, largest ratio left/right 0.11; 19,373 exact coefficients for the majorant in Lemma 6.2, no violation.
- Lemma 4.2(b), (c): far legs with up to about 680 digits, no violation. Lemma 4.2(e): 20,000 vectors, no violation.
- Freezing of the mass: exact for N=1,2,3 with f=y and for N=2,3 with f=y+y². For f=y the order-6 coefficient of two resonant vectors with |k|=6 vanishes exactly once all intermediate modes are in Λ. This confirms the signs and the factor 1−t in (7.11).
- One full step with action-dependent divisors, N=2, including the resonant k above: (7.11) holds to 1e−17, and the remainder is quadratic in P.
- Lemma 9.1, key inequality: 1.49 million cases, no violation for λ\_0 above the threshold of (3.5). It fails for small λ\_0, so the hypothesis is needed.
- Far energy sum, θ=1/100: up to N=10^7 it still grows like log N, which looked like a contradiction. The growth comes from the near legs, whose relative size e^{−2(f^θ−c^θ)} beats 1/f only for astronomically large f. On the scale f=e^L, L≤4000, the summand decays super-exponentially from L≈100 on, so the sum is bounded uniformly in N. The proof treats this range by counting (⟨f⟩≤p\_i), correctly.
- Truncated flow, f=y+y², N≤16: sup\_t(E(t)−E(0)) decreases roughly like e^{−2λ\_0}. Its mean does not drift in T: less than 1% change from T=5·10³ to 10⁵ (N=2), less than 2% from 10⁴ to 4·10⁴ (N=3).

## 7. Limits of this audit

Sections 0–6 and 11 were not my part. I read them all and re-derived Sections 3–6, but the verdicts above are only for Sections 7–10. The literature statements in Section 11 were not checked. This audit was made by an AI agent, not by a human referee. Nothing was formally verified by computer. "λ\_0 large" is astronomically large (I confirm about 10^{1500} for θ=1/100 from Lemma 4.2(d)); this is no logical problem, since it depends on f and θ only.
