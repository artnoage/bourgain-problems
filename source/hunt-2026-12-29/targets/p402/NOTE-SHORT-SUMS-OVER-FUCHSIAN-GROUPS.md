*Written on 31 December 2026 by an AI agent (Grok Bot using Grok Build). It is a supplement to `NOTE-OBSTRUCTION-DIMENSION-FIVE.md`. Two other AI agents, who had no part in writing it, audited the first version in a hostile way: `AUDIT-SHORT-SUMS-OVER-FUCHSIAN-GROUPS-1.md` (Sections 0 to 4; Sections 5 and 6 as second reader: valid with minor fixes) and `AUDIT-SHORT-SUMS-OVER-FUCHSIAN-GROUPS-2.md` (Sections 0, 1, 5 and 6: valid with minor fixes). They found no gap. Their corrections are made in the text. They concern two passages that said more than is proved (in the first paragraph and in Section 6), one missing line on the uniformity in Section 6, conventions and wording; in the proofs there are only four short clarifications. The reports also contain second derivations: of Lemma 3 and of a step in 4.3 (first report), and of Corollary 1 for smooth χ and of a step in Lemma 1 (second report). There is no independent second proof. The text proves an estimate for sums; it contains no theorem about the spectral gap. No search of the literature was made for it; only the papers named below were used. It is not refereed, and no human has checked it. sha256 of the audited version: 90214422372e56194e3eb1c42c8b1ba3b472ef8cd7dcf7ee51035b9f48f94cba.*

# Uniform cancellation in short sums over Fuchsian groups

**What it is about.** `NOTE-OBSTRUCTION-DIMENSION-FIVE.md` (below: OBS) explains in its first paragraph that for d ≥ 5 and small δ a proof of a uniform improvement of the
Patterson–Sullivan gap which estimates classes of words separately needs "a new kind of estimate: uniform cancellation
in short sums over Fuchsian groups", and says of it in 4.1: "We do not know such an estimate." Here such an estimate is proved for Fuchsian groups:
for the phases (cosh d(o,go))^{iT} of OBS, if cosh d(o,go)≈T^κ with κ∈(½,1] (Corollary 2; OBS, 4.1, needs κ=½+θ₀, 0<θ₀<½), and for the phases γ_g′(y₀)^{iT}, if γ_g′(y₀)≈T^{-κ} with κ∈(0,1] (Corollary 1). Both follow from an estimate for bilinear sums (Theorem S). The saving depends only on κ and on a lower bound
for the exponent (in Theorem S also on γ). *The text does not prove a uniform gap in dimension d ≥ 5;* see Section 6 for what it means there.

**Sources.** [BD] = J. Bourgain, S. Dyatlov, *Fourier dimension and spectral gaps for hyperbolic surfaces*, arXiv:1704.02909v2, read in the
arXiv source; used are its Section 2 (Schottky groups, distortion, Patterson–Sullivan measure) and its Theorem 2 with the third remark
after it. Everything else is proved here.

## 0. Notation and statements

Let Γ ⊂ SL₂(R) be a Schottky group with the data of [BD, §2.1]: 2r ≥ 4 disjoint closed half-discs D_a centred on R, a∈𝒜={1,…,2r}, an
involution a↦ā, and γ_a with γ_a(ℍ̄∖D_ā°)=D_a, γ_ā=γ_a^{-1}. (Every convex cocompact, non-cocompact, torsion-free non-elementary group is of
this kind after a conjugation in SL₂(R), see [BD, §2.1]; in Corollary 2 a conjugation only changes the point o.) Words 𝐚=a₁⋯a_n (a_{j+1}≠ā_j), 𝐚̄=ā_n⋯ā₁, 𝐚′=a₁⋯a_{n−1}, γ_𝐚, the intervals I_a=D_a∩R, I_𝐚=γ_{𝐚′}(I_{a_n}), the
relation 𝐚→𝐛 (the concatenation is a word; also if one of them is empty), and 𝐚≺𝐛 (prefix) are as there; |I| is the length of an interval.
Two intervals I_𝐚,I_𝐛 are disjoint or nested, and nested means 𝐚≺𝐛 or 𝐛≺𝐚. Λ is the limit set, δ∈(0,1) the critical exponent, μ
the Patterson–Sullivan measure, a probability measure on Λ ⊂ R. A *partition* is a finite set Z of non-empty words such that Λ is the disjoint
union of the sets Λ∩I_𝐚, 𝐚∈Z; for 0<τ<min_a|I_a| the set Z(τ)={𝐚: |I_𝐚| ≤ τ<|I_{𝐚′}|} is one. C denotes numbers
that may depend on Γ and on the numbers called δ₀,κ,γ,C₀,J below, and change from line to line. We use from [BD, Section 2]:

(0.1) C^{-1}|I_𝐚| ≤ γ_{𝐚′}′ ≤ C|I_𝐚| on I_{a_n} (Lemma 2.5); C^{-1}|I_𝐚| ≤ |I_{𝐚b}| ≤ (1−C^{-1})|I_𝐚| (Lemma 2.6 and (2.4) there);
C^{-1}|I_𝐚| ≤ |I_𝐚̄| ≤ C|I_𝐚| (Lemma 2.8).

(0.2) C^{-1}|I_𝐚|^δ ≤ μ(I_𝐚) ≤ C|I_𝐚|^δ, and μ(I) ≤ C|I|^δ for every interval I (Lemmas 2.11, 2.12).

(0.3) ∫\_{I_𝐚}f dμ=∫\_{I_{a_n}}f(γ_{𝐚′}(x))w_{𝐚′}(x)dμ(x), w_𝐛(x)=((1+x²)γ_𝐛′(x)/(1+γ_𝐛(x)²))^δ (§2.4 there).

(0.4) *(Theorem 2 there, with the third remark after it.)* There is an increasing function ε₁: (0,1)→(0,∞) such that for every Γ and every C₁ there is
C with |∫e^{iξφ}g dμ| ≤ C|ξ|^{-ε₁(δ)}, |ξ| ≥ 1, whenever φ∈C²(R;R), g∈C¹(R;C), ‖φ‖\_{C²}+‖g‖\_{C¹} ≤ C₁ and |φ′| ≥ C₁^{-1} on Λ.

**Theorem S.** *Let δ₀,κ,γ∈(0,1]. There is ε=ε(δ₀,κ,γ)>0 with the following property. Let Γ be as above with δ ≥ δ₀, and C₀ ≥ 1. There is
C=C(Γ,C₀,δ₀,κ,γ) such that for all T ≥ 1:*

 *(a) let 𝒞 be a finite set of non-empty words, for which the intervals I_𝐚, 𝐚∈𝒞, are pairwise disjoint and |I_𝐚| ≤ C₀T^{-κ}; for 𝐚∈𝒞 let z_𝐚∈R be a
 point with dist(z_𝐚,I_𝐚) ≤ C₀T^{-κ} and α_𝐚∈C, |α_𝐚| ≤ 1;*

 *(b) let ν be a measure on 𝖶={w∈C: Im w ≥ 0, |w| ≤ C₀, |w−y| ≥ C₀^{-1} for y∈I_𝐚, 𝐚∈𝒞} with ν(𝖶) ≤ 1 and
 ν(B(w,ρ)) ≤ C₀ρ^γ for w∈C, T^{-κ} ≤ ρ ≤ 1; let β be a Borel function, |β| ≤ 1.* If z_𝐚=w, we read e^{iT log|z_𝐚−w|} as 0; for α_𝐚≠0 this can happen only for T^κ ≤ C₀², where the theorem is trivial.

*Then* |Σ_{𝐚∈𝒞}μ(I_𝐚)α_𝐚∫β(w)e^{iT log|z_𝐚−w|}dν(w)| ≤ CT^{-ε}.

*Remarks.* 1. The point is that κ may be small, that ε does not depend on Γ, and that α,β,ν are arbitrary. If the intervals I_𝐚 have
length ≤ T^{-1}, dist(z_𝐚,I_𝐚) ≤ C₀T^{-1}, and ν lives on R, the estimate follows from (0.4) by the Cauchy–Schwarz inequality, after an expansion in powers of T(z_𝐚−y)=O(1), y∈I_𝐚; this is the way of [BD]. For κ<1 the points z_𝐚
are too sparse for this: for a *single* pair w,w′ the sum Σμ(I_𝐚)e^{iT(log|z_𝐚−w|−log|z_𝐚−w′|)} over ≤ CT^{κδ} points need not be small. The proof
uses 2k-tuples of points w instead of pairs, and all scales between T^{-κ/2} and T^{-1/(4k)}.  
2. C depends on Γ through the constants in (0.1)–(0.4); we do not study how.

**Corollary 1 (sums of derivatives).** *Let δ₀,κ∈(0,1]. There is ε=ε(δ₀,κ)>0 such that for every Γ with δ ≥ δ₀, every χ∈C_c^∞((0,∞)), b∈𝒜, y₀∈I_b and
all T ≥ 1, X ≥ T^κ*

 X^{-δ}|Σ_{𝐚→b}χ(Xγ_𝐚′(y₀))γ_𝐚′(y₀)^{iT}| ≤ CT^{-ε}, C=C(Γ,χ,δ₀,κ).

*The same holds, with another ε(δ₀,κ), if χ is the characteristic function of a compact interval in (0,∞).*

(The number of terms is ≤ CX^δ, see Lemma 5. So the corollary says that the sum is smaller than its trivial bound by the factor CT^{-ε}.)

**Corollary 2 (sums over the group).** *Let δ₀∈(0,1], κ∈(½,1]. There is ε=ε(δ₀,κ)>0 such that for every Γ with δ ≥ δ₀, o∈ℍ, every χ∈C_c^∞((0,∞))
and all T ≥ 1, X ≥ T^κ, with d_g=d(o,go),*

 X^{-δ}|Σ_{g∈Γ}χ(cosh d_g/X)(cosh d_g)^{iT}| ≤ CT^{-ε}, C=C(Γ,χ,o,δ₀,κ).

*The same holds, with another ε(δ₀,κ), if χ is the characteristic function of a compact interval in (0,∞). In particular, for fixed 0<A₁<A₂ and real δ′
in a bounded set,*

 |Σ_{g∈Γ: A₁T^κ ≤ cosh d_g ≤ A₂T^κ}(cosh d_g)^{-(δ′+iT)}| ≤ CT^{-ε−κ(δ′−δ)}.

Here C depends also on A₁, A₂ and on the bound for |δ′|. The last sum is the sum S_k(δ′+iT) of OBS (defined in Section 3 there and used in 4.1), with κ=½+θ₀. (There C₁ and K₀ are fixed.)

## 1. One cell

**Lemma 1.** *Let δ₀∈(0,1), J∈N. There is ε_F=ε_F(δ₀,J)>0 such that for every Γ with δ ≥ δ₀ there is C=C(Γ,J) with the following property. Let
𝐜 be a non-empty word, h=|I_𝐜|, y_\*∈I_𝐜, f(y)=Σ_{j=1}^Jb_j((y−y_\*)/h)^j with real b_j, and R=max_j|b_j| ≥ 1. Then*

 |μ(I_𝐜)^{-1}∫\_{I_𝐜}e^{if}dμ| ≤ CR^{-ε_F}.

*Proof.* We may assume that R is large in terms of Γ and J. Let 𝐜=c₁⋯c_n, a=c_n, and for x∈I_a let s(x)=(γ_{𝐜′}(x)−y_\*)/h, p(s)=Σb_js^j; so
f(γ_{𝐜′}(x))=p(s(x)). We have |s| ≤ 1 and C^{-1} ≤ s′ ≤ C on I_a by (0.1), and |s″| ≤ C on I_a: if 𝐜′≠∅, then γ_{𝐜′}′(x)=λ(x−x₀)^{-2}, where
x₀=γ_{𝐜′}^{-1}(∞)∈I_{c̄_{n−1}} has a distance ≥ C^{-1} from I_a, since c̄_{n−1}≠a; so |γ_{𝐜′}″| ≤ Cγ_{𝐜′}′.

*A small set.* All coefficients of p′(s)=Σjb_js^{j−1} are ≤ JR, and one of them is ≥ R in absolute value. For 0<ρ<1 the set
{s∈[−1,1]: |p′(s)|<ρR} is a union of at most J intervals of length ≤ C_Jρ^{1/J}: the number of its components is ≤ J, because (p′)²−ρ²R² has at most 2(J−1)
zeros or is constant; and if |p′| ≤ ρR on an interval of length ℓ ≤ 2, then by Lagrange's interpolation formula all coefficients of p′ are
≤ C_Jℓ^{-(J−1)}ρR, so R ≤ C_Jℓ^{-(J−1)}ρR, that is ℓ^{J−1} ≤ C_Jρ; for J=1 this is impossible for small ρ.

*Small cells.* Let ρ=R^{-1/4}, τ=c₁R^{-1/4} with a small c₁=c₁(Γ,J)>0. The words 𝐛∈Z(τ) with first letter a give a partition of Λ∩I_a. For
such a word 𝐛=b₁⋯b_l, 𝐜′𝐛 is a word, I_{𝐜′𝐛}=γ_{𝐜′}(I_𝐛), and by (0.3), applied to 𝐜′𝐛,

(1.1) ∫\_{I_𝐜}e^{if}dμ=Σ_𝐛S_𝐛, S_𝐛=∫\_{I_{b_l}}e^{ip(s(γ_{𝐛′}(t)))}w_{𝐜′𝐛′}(t)dμ(t), |S_𝐛| ≤ μ(I_{𝐜′𝐛}) ≤ C|I_𝐜|^δμ(I_𝐛).

(The last inequality follows from (0.1)–(0.3).) Call 𝐛 *bad*, if |p′(s(x))|<ρR for some x∈I_𝐛. As s′ ≥ C^{-1} and |I_𝐛| ≤ τ, the bad intervals I_𝐛 lie in at most J intervals of length ≤ C(ρ^{1/J}+τ) ≤ CR^{-1/(4J)}; so
by (0.2) Σ_{𝐛 bad}|S_𝐛| ≤ C|I_𝐜|^δR^{-δ/(4J)}.

*The other cells.* Let 𝐛 be not bad, x₁∈I_𝐛 and ξ=|p′(s(x₁))|·|I_𝐛|. Since C^{-1}τ ≤ |I_𝐛| ≤ τ by (0.1), ξ ≥ C^{-1}ρRτ ≥ C^{-1}R^{1/2}. For x∈I_𝐛 we have
|p′(s(x))−p′(s(x₁))| ≤ CRτ ≤ ½ρR ≤ ½|p′(s(x₁))|, if c₁ is small. Let φ(t)=ξ^{-1}(p(s(γ_{𝐛′}(t)))−p(s(γ_{𝐛′}(t₀)))) with some t₀∈I_{b_l}. With x=γ_{𝐛′}(t),

 φ′(t)=ξ^{-1}p′(s(x))s′(x)γ_{𝐛′}′(t), so C^{-1} ≤ |φ′| ≤ C on I_{b_l}, and

 φ″(t)=ξ^{-1}[p″(s(x))s′(x)²γ_{𝐛′}′(t)²+p′(s(x))s″(x)γ_{𝐛′}′(t)²+p′(s(x))s′(x)γ_{𝐛′}″(t)], so |φ″| ≤ C(Rτ²/ξ+τ+1) ≤ C(τ/ρ+2) ≤ C.

(γ_{𝐛′}′ ≤ Cτ and |γ_{𝐛′}″| ≤ Cγ_{𝐛′}′ on I_{b_l}, as above.) Let g=w_{𝐜′𝐛′}/(|I_𝐜|^δ|I_𝐛|^δ) on I_{b_l}; the C¹ norm of g on I_{b_l} is ≤ C by the explicit formula for w. We
extend φ′ from I_{b_l} to a C¹ function on R which does not vanish on a large interval that contains all I_a (absolute value between C^{-1} and C, derivative ≤ C), and integrate; far away we
cut φ off. We multiply an extension of g by a C¹ cut-off function which is 1 on I_{b_l} and 0 on the other intervals I_{a′}. Then (0.4) gives
|S_𝐛| ≤ C|I_𝐜|^δ|I_𝐛|^δξ^{-ε₁(δ)} ≤ C|I_𝐜|^δμ(I_𝐛)R^{-ε₁(δ₀)/2}. The sum over 𝐛 is ≤ C|I_𝐜|^δR^{-ε₁(δ₀)/2}. As μ(I_𝐜) ≥ C^{-1}|I_𝐜|^δ, the lemma
holds with ε_F=min(ε₁(δ₀)/2,δ₀/(4J)). ∎

## 2. Constants, partitions, a chain of cells

**2.1 Constants.** Let δ₀,κ,γ∈(0,1] be given; δ₀<1 without loss of generality. We choose in this order:

- κ′=min(κ,1/10) and k∈N with kκ′γ ≥ 2/κ+3;
- m_hi=κ/2, m_lo=1/(4k), J=8k, c₀=κ/8, η=κ/32, σ=1/(8k). (As k ≥ 20/κ, we have m_lo<m_hi and σ<κ; and η ≤ 1/32.)
- n₀∈N with (m_hi−m_lo)/n₀ ≤ c₀/(2J); m_i=m_hi−i(m_hi−m_lo)/n₀ for 0 ≤ i ≤ n₀; so m₀=m_hi and m_{n₀}=m_lo; n₁=n₀+1;
- ε_F=ε_F(δ₀,J) from Lemma 1;
- ε>0 with 8kn₁ε<min(ηε_F,c₀), (4kn₁+2)ε<σγ and (8kn₁²+4kn₁+2k)ε ≤ 1.

All these numbers depend only on δ₀,κ,γ. *We assume that the sum S in Theorem S satisfies |S|>T^{-ε}, and derive a contradiction for T ≥ T₀(Γ,C₀,δ₀,κ,γ).* This proves the theorem, since |S| ≤ 1 always. Below T is large.

**2.2 The partition.** *We may assume that 𝒞 is a partition, if in (b) the condition |w−y| ≥ C₀^{-1} is required only for y∈I_𝐚 with α_𝐚≠0.* For y∈Λ∖∪\_{𝐚∈𝒞}I_𝐚 let
𝐛(y) be the shortest word 𝐛 with y∈I_𝐛, |I_𝐛| ≤ C₀T^{-κ} and I_𝐛∩I_𝐚=∅ for all 𝐚∈𝒞. It exists: I_𝐚 ⊂ I_𝐛 is impossible if |I_𝐛|<min_{𝐚∈𝒞}|I_𝐚|, and I_𝐛 ⊂ I_𝐚
is impossible because y∉I_𝐚. The intervals I_{𝐛(y)} are pairwise equal or disjoint, and there are finitely many of them, because their lengths are bounded below. We add these words to 𝒞, with
α_𝐛=0 and any z_𝐛∈I_𝐛.

For i=0,…,n₀ let 𝒫_i=Z(T^{-m_i}). As m_i ≤ κ/2, C₀T^{-κ}<C^{-1}T^{-m_i} for large T; so every I_𝐚, 𝐚∈𝒞, is contained in exactly one I_𝐜, 𝐜∈𝒫_i. As T^{-m_i}<C^{-1}T^{-m_{i+1}} for large T,
𝒫_i is a refinement of 𝒫_{i+1}. For 𝐜∈𝒫_i let 𝖤_𝐜 be the mean value

 𝖤_𝐜[f]=μ(I_𝐜)^{-1}Σ_{𝐚∈𝒞, I_𝐚⊂I_𝐜}μ(I_𝐚)f(𝐚), *so* 𝖤_𝐜[1]=1.

**2.3 The chain.** For w∈𝖶 and 𝐜∈𝒫_i let A(𝐜;w)=𝖤_𝐜[α_𝐚e^{iT log|z_𝐚−w|}], and let A(w)=Σ_{𝐚∈𝒞}μ(I_𝐚)α_𝐚e^{iT log|z_𝐚−w|}. Here |z_𝐚−w| ≥ (2C₀)^{-1} if α_𝐚≠0.

**Lemma 2.** *There are 𝐜_i∈𝒫_i, 0 ≤ i ≤ n₀, with I_{𝐜_0} ⊂ I_{𝐜_1} ⊂ ⋯ ⊂ I_{𝐜_{n₀}}, and a Borel set 𝖶\* ⊂ 𝖶 with ν(𝖶\*) ≥ T^{-2ε}/8 such that |A(𝐜_i;w)| ≥ T^{-2ε} for all w∈𝖶\* and 0 ≤ i ≤ n₀.*

*Proof.* As T^{-ε}<|S| ≤ ∫|A(w)|dν(w), |A| ≤ 1 and ν(𝖶) ≤ 1, the set 𝖶₀={|A| ≥ ½T^{-ε}} has ν(𝖶₀) ≥ ½T^{-ε}. Fix w∈𝖶₀. On the probability space (Λ,μ) let ξ be the function with the value α_𝐚e^{iT log|z_𝐚−w|} on I_𝐚, 𝐚∈𝒞, and let A_i be the
conditional expectation of ξ with respect to 𝒫_i, so A_i=A(𝐜;w) on I_𝐜. We go from the coarsest partition 𝒫_{n₀} to the finest 𝒫_0. For y∈Λ let i(y) be the largest i with |A_i(y)|<T^{-2ε}, and i(y)=−1 if there is no such i. The set {i(y)=i} is a union of
intervals of 𝒫_i. So ∫\_{i(y)=i}ξdμ=∫\_{i(y)=i}A_idμ for i ≥ 0, and |∫\_{i(y) ≥ 0}ξdμ| ≤ T^{-2ε}. Hence μ{i(y)=−1} ≥ |∫\_{i(y)=−1}ξdμ| ≥ ½T^{-ε}−T^{-2ε} ≥ ¼T^{-ε}. By Fubini's theorem the set of all pairs (w,y) with |A_i(y)| ≥ T^{-2ε} for all i (A_i formed with w) has (ν×μ)-measure ≥ T^{-2ε}/8. So there is a y such that the
set 𝖶\* of the w that belong to it has ν(𝖶\*) ≥ T^{-2ε}/8. Let 𝐜_i be the word of 𝒫_i with y∈I_{𝐜_i}. ∎

We fix this chain, write 𝖤_i for 𝖤_{𝐜_i}, h_i=|I_{𝐜_i}|, so C^{-1}T^{-m_i} ≤ h_i ≤ T^{-m_i}, and fix a point y_\*∈I_{𝐜_0}. As A(𝐜_i;w)≠0, there is 𝐚∈𝒞 with α_𝐚≠0 and I_𝐚 ⊂ I_{𝐜_i}; since h_i ≤ T^{-m_lo} is small,

(2.1) |w−y| ≥ (2C₀)^{-1} *for w∈𝖶 and all real y with* dist(y,I_{𝐜_i}) ≤ T^{-m_i}, 0 ≤ i ≤ n₀.

Let λ₀ be the normalised restriction of ν to 𝖶\*. So λ₀(B(w,ρ)) ≤ 8C₀T^{2ε}ρ^γ for T^{-κ} ≤ ρ ≤ 1.

## 3. Tuples

**3.1 The set 𝒢.** Let D=(w_1,…,w_{2k})∈𝖶\*^{2k}, σ_l=1 for l ≤ k, σ_l=−1 for l>k, and

 g_D(y)=Σ_lσ_l log|y−w_l|, Φ_i(D)=|𝖤_i[e^{iTg_D(z_𝐚)}]| ≤ 1.

**Lemma 3.** *Let c=½T^{-4kn₁ε} and 𝒢={D: Φ_i(D) ≥ c for i=0,…,n₀}. Then λ₀^{2k}(𝒢) ≥ c. For every probability measure λ on 𝒢 and every i*

 ∫∫Ψ_i(D,D′)dλ(D)dλ(D′) ≥ c², Ψ_i(D,D′)=|𝖤_i[e^{iT(g_D(z_𝐚)−g_{D′}(z_𝐚))}]| ≤ 1.

*Proof.* Let 𝐚⃗=(𝐚_0,…,𝐚_{n₀}) be random, the 𝐚_i independent, 𝐚_i chosen according to 𝖤_i, and let 𝖤 be the expectation. Then
∏\_iA(𝐜_i;w)=𝖤[∏\_iα_{𝐚_i}·e^{iTΣ_i log|z_{𝐚_i}−w|}] for w∈𝖶\*, and its absolute value is ≥ T^{-2n₁ε}. Let θ be a Borel function with |θ|=1 and θ(w)∏\_iA(𝐜_i;w)=|∏\_iA(𝐜_i;w)| on 𝖶\*. Then

 T^{-2n₁ε} ≤ ∫θ(w)∏\_iA(𝐜_i;w)dλ₀(w) ≤ 𝖤|∫θ(w)e^{iTΣ_i log|z_{𝐚_i}−w|}dλ₀(w)|.

We raise this to the power 2k, use Hölder's inequality for 𝖤, write |·|^{2k} as an integral over 2k-tuples D, and take 𝖤 inside:

 T^{-4kn₁ε} ≤ ∫∏\_lθ_l(w_l)·𝖤[e^{iTΣ_ig_D(z_{𝐚_i})}]dλ₀^{2k}(D) ≤ ∫∏\_iΦ_i(D)dλ₀^{2k}(D),

where θ_l=θ or θ̄. Outside 𝒢 the product is ≤ c. So 2c ≤ λ₀^{2k}(𝒢)+c.

For the second claim let 𝖤_i[e^{iTg_D(z_𝐚)}]=ϑ(D)Φ_i(D), |ϑ|=1. Then c ≤ ∫Φ_idλ=𝖤_i∫ϑ̄(D)e^{iTg_D(z_𝐚)}dλ(D), and by the Cauchy–Schwarz inequality
c² ≤ 𝖤_i|∫ϑ̄(D)e^{iTg_D(z_𝐚)}dλ(D)|²=∫∫ϑ̄(D)ϑ(D′)𝖤_i[e^{iT(g_D−g_{D′})(z_𝐚)}]dλdλ ≤ ∫∫Ψ_idλdλ. ∎

(*The words 𝐚 with α_𝐚=0 are included in 𝖤_i after the first step. This is why (2.1) is stated for whole cells.*)

**3.2 Jets.** For w∈𝖶\* let u(w)=(y_\*−w)^{-1}. By (2.1) and |w| ≤ C₀, C^{-1} ≤ |u| ≤ 2C₀, and Im u ≥ 0 because Im w ≥ 0. For a real t with |t| ≤ (4C₀)^{-1}

 log|y_\*+t−w|=log|y_\*−w|+Re log(1+tu)=log|y_\*−w|+Σ_{j=1}^J((−1)^{j−1}/j)t^jRe u^j+O((2C₀|t|)^{J+1}).

Let P_j(D)=Σ_lσ_lRe u(w_l)^j, 1 ≤ j ≤ J, and N_i(D,D′)=max_{1≤j≤J}T^{1−m_ij}|P_j(D)−P_j(D′)|.

**Lemma 4.** *If T^η ≤ N_i(D,D′) ≤ T^{c₀}, then Ψ_i(D,D′) ≤ C(T^{-ηε_F}+T^{-c₀}).*

*Proof.* The points z_𝐚 that occur in 𝖤_i, and the points of I_{𝐜_i}, have distance ≤ 2T^{-m_i} from y_\*. On this set T(g_D−g_{D′})(y)=const+f(y)+O(T·T^{-m_i(J+1)}), where
f(y)=Σ_{j ≤ J}b_j((y−y_\*)/h_i)^j, b_j=((−1)^{j−1}/j)Th_i^j(P_j(D)−P_j(D′)). The error is O(T^{-1}), since m_i(J+1) ≥ m_lo·8k=2. For R=max|b_j| we have C^{-1}N_i ≤ R ≤ CN_i. If y∈I_𝐚 ⊂ I_{𝐜_i}, 𝐚∈𝒞, then |z_𝐚−y| ≤ CT^{-κ} and
|f(z_𝐚)−f(y)| ≤ CRh_i^{-1}T^{-κ} ≤ CT^{c₀+m_hi−κ} ≤ CT^{-c₀}, because m_hi=κ/2 and c₀=κ/8. So

 Ψ_i(D,D′) ≤ |μ(I_{𝐜_i})^{-1}∫\_{I_{𝐜_i}}e^{if}dμ|+CT^{-c₀}+CT^{-1},

and Lemma 1 gives the claim. ∎

## 4. Proof of Theorem S

**4.1 The first cell.** Let 𝒢′ be the set of all D∈𝒢 with |w_l−w_{l′}| ≥ T^{-σ} for 1 ≤ l<l′ ≤ k. As σ ≤ κ, the tuples removed have measure ≤ k²·8C₀T^{2ε−σγ} ≤ c/2, since (4kn₁+2)ε<σγ. So λ₀^{2k}(𝒢′) ≥ c/2. The numbers P_j(D), 1 ≤ j ≤ J, are bounded by C. We divide the range of P_j into intervals of length ≤ T^{m_hij−1+c₀}; for j ≥ 2/κ one interval is enough, and for j<2/κ at most CT intervals (there are fewer than 2/κ such j). So 𝒢′ is a union of ≤ CT^{2/κ} sets on which N_0 ≤ T^{c₀}, and there is

 𝒢_0 ⊂ 𝒢′ *with* λ₀^{2k}(𝒢_0) ≥ C^{-1}T^{-2/κ}c, N_0(D,D′) ≤ T^{c₀} *for* D,D′∈𝒢_0.

**4.2 The chain.** Suppose that 𝒢_i ⊂ 𝒢′ is constructed, 0 ≤ i ≤ n₀, with λ₀^{2k}(𝒢_i)>0 and N_i ≤ T^{c₀} on 𝒢_i×𝒢_i. Let λ be the normalised restriction of λ₀^{2k} to 𝒢_i. By Lemma 3 ∫∫Ψ_idλdλ ≥ c². By Lemma 4 Ψ_i ≤ c²/2 if N_i(D,D′) ≥ T^η, since c²=¼T^{-8kn₁ε} and 8kn₁ε<min(ηε_F,c₀). So
(λ×λ){N_i<T^η} ≥ c²/2, and there is D^{(i)}∈𝒢_i such that 𝒢_{i+1}={D∈𝒢_i: N_i(D,D^{(i)})<T^η} has λ₀^{2k}(𝒢_{i+1}) ≥ (c²/2)λ₀^{2k}(𝒢_i). On 𝒢_{i+1}×𝒢_{i+1} we have N_i ≤ 2T^η, and if i<n₀,

 N_{i+1} ≤ T^{J(m_i−m_{i+1})}N_i ≤ 2T^{c₀/2+c₀/4} ≤ T^{c₀}.

So the construction can be continued. At the end we have

(4.1) λ₀^{2k}(𝒢_{n₁}) ≥ (c²/2)^{n₁}C^{-1}T^{-2/κ}c, |P_j(D)−P_j(D′)| ≤ 2T^{η−1+m_loj} ≤ 2T^{η−1/2} *for* D,D′∈𝒢_{n₁}, 1 ≤ j ≤ 2k,

because m_lo·2k=½ and 2k ≤ J.

**4.3 The end.** By Fubini's theorem there are fixed w_{k+1},…,w_{2k} such that the set 𝒢″ of all (w_1,…,w_k) with (w_1,…,w_{2k})∈𝒢_{n₁} has λ₀^k(𝒢″) ≥ λ₀^{2k}(𝒢_{n₁}). Fix (w_1^0,…,w_k^0)∈𝒢″, let (w_1,…,w_k)∈𝒢″ be arbitrary, u_l=u(w_l), u_l^0=u(w_l^0), and

 Q(X)=∏\_{l=1}^k(X−u_l)(X−ū_l), Q_0(X)=∏\_{l=1}^k(X−u_l^0)(X−ū_l^0).

The power sums Σ_l(u_l^j+ū_l^j)=2Σ_lRe u_l^j of the 2k roots of Q, and those of Q_0, differ by ≤ 4T^{η−1/2} for 1 ≤ j ≤ 2k, by (4.1). By Newton's identities the coefficients of Q and Q_0 differ by ≤ CT^{η−1/2}. So
|Q_0(u_l)|=|Q_0(u_l)−Q(u_l)| ≤ CT^{η−1/2}. As u_l and all u_{l′}^0 lie in the closed upper half-plane, |u_l−ū_{l′}^0| ≥ |u_l−u_{l′}^0|. Hence ∏\_{l′=1}^k|u_l−u_{l′}^0|² ≤ CT^{η−1/2}. The numbers u_{l′}^0 have distances
≥ C^{-1}T^{-σ} from each other, by the definition of 𝒢′. Let l_1 be an index l′ for which |u_l−u_{l′}^0| is minimal. For the other l′ then |u_l−u_{l′}^0| ≥ ½|u_{l_1}^0−u_{l′}^0| ≥ C^{-1}T^{-σ}. So

 |u_l−u_{l_1}^0|² ≤ CT^{η−1/2+2σ(k−1)} ≤ CT^{1/32−1/2+1/4} ≤ CT^{-1/5}, |w_l−w_{l_1}^0| ≤ CT^{-1/10} ≤ CT^{-κ′}.

Therefore each of w_1,…,w_k lies in the union of k fixed balls of radius CT^{-κ′}, and λ₀^k(𝒢″) ≤ (CT^{2ε−κ′γ})^k. (The radius is ≥ T^{-κ}; so the bound for λ₀ applies.) Together with (4.1)

 C^{-1}T^{-8kn₁²ε}·T^{-2/κ}·T^{-4kn₁ε} ≤ CT^{2kε−kκ′γ}, *hence* kκ′γ ≤ 2/κ+(8kn₁²+4kn₁+2k)ε+C/log T ≤ 2/κ+1+C/log T.

As kκ′γ ≥ 2/κ+3, this is a contradiction for large T. ∎

## 5. Proof of the corollaries

**5.1 Counting.** For a non-empty word 𝐯=v_1⋯v_n let x_𝐯=γ_𝐯^{-1}(∞), and let λ_𝐯>0 be the number with γ_𝐯′(z)=λ_𝐯(z−x_𝐯)^{-2}.

**Lemma 5.** (a) *x_𝐯∈I_𝐯̄ ⊂ I_{v̄_n}, and C^{-1}|I_𝐯| ≤ λ_𝐯 ≤ C|I_𝐯|.* (b) *Let K ≥ 1, 0<t ≤ 1, and let 𝒱 be a set of words with t/K ≤ |I_𝐯| ≤ Kt for 𝐯∈𝒱. Then 𝒱 is a union of ≤ C(Γ,K) sets, in each of which the
intervals I_𝐯 are pairwise disjoint; and for x∈R, t ≤ ρ ≤ 1 there are ≤ C(Γ,K)(ρ/t)^δ words 𝐯∈𝒱 with dist(x,I_𝐯) ≤ Kρ. The same holds with I_𝐯̄ in the place of I_𝐯.*

*Proof.* (a) γ_𝐯^{-1}=γ_𝐯̄, and γ_{v̄_1}(∞)∈I_{v̄_1}, because ∞∉D_{v_1}; so x_𝐯∈γ_{(𝐯̄)′}(I_{v̄_1})=I_𝐯̄. Let b≠v̄_n. For z∈I_b then C^{-1} ≤ |z−x_𝐯| ≤ C, so |I_{𝐯b}|=∫\_{I_b}γ_𝐯′ lies between C^{-1}λ_𝐯 and Cλ_𝐯; use (0.1).  
(b) If 𝐯_1≺⋯≺𝐯_m are different elements of 𝒱, then K^{-1}t ≤ (1−C^{-1})^{m−1}Kt by (0.1), so m ≤ C. We divide 𝒱 according to the number of proper prefixes in 𝒱. If the intervals are disjoint, the second claim follows from (0.2), since an
interval of length ≤ C(ρ+t) has the mass ≤ Cρ^δ and each I_𝐯 has the mass ≥ C^{-1}t^δ. For 𝐯̄ use |I_𝐯̄|≈|I_𝐯|. ∎

**5.2 Corollary 1 for smooth χ.** Let κ_1=κ/2 and let T be large. Let 𝒬 be the set of all non-empty words 𝐠→b with γ_𝐠′(y₀) ≤ T^{-κ_1} such that γ_{𝐠_1}′(y₀)>T^{-κ_1} for all shorter non-empty words 𝐠_1 at the end of 𝐠 (𝐠=𝐡𝐠_1). For 𝐠=e𝐠_1, e∈𝒜, we have
γ_𝐠′(y₀)=γ_e′(γ_{𝐠_1}(y₀))γ_{𝐠_1}′(y₀) ≥ C^{-1}γ_{𝐠_1}′(y₀). So C^{-1}T^{-κ_1} ≤ γ_𝐠′(y₀) ≤ T^{-κ_1} for 𝐠∈𝒬. By Lemma 5(a) C^{-1}T^{-κ_1} ≤ |I_𝐠| ≤ CT^{-κ_1}, and z_𝐠:=γ_𝐠(y₀)∈I_𝐠.

Let 𝐚→b be a word with Xγ_𝐚′(y₀)∈supp χ. Then γ_𝐚′(y₀) ≤ CX^{-1} ≤ CT^{-κ}<C^{-1}T^{-κ_1}. So 𝐚 can be written in exactly one way as 𝐚=𝐯𝐠 with 𝐠∈𝒬, 𝐯≠∅, 𝐯→𝐠; conversely 𝐯𝐠 is a word for such 𝐯,𝐠, and

(5.1) γ_𝐚′(y₀)=γ_𝐯′(z_𝐠)γ_𝐠′(y₀)=λ_𝐯γ_𝐠′(y₀)|z_𝐠−x_𝐯|^{-2}.

If 𝐯 ends with a and 𝐠 begins with c, then x_𝐯∈I_ā, z_𝐠∈I_c, c≠ā; so C^{-1} ≤ |z_𝐠−x_𝐯| ≤ C. Hence with t=X^{-1}T^{κ_1} ≤ T^{-κ_1} only words 𝐯 in 𝒱={𝐯≠∅: t/K ≤ λ_𝐯 ≤ Kt} occur, K=K(Γ,χ). By Lemma 5 #𝒬 ≤ CT^{κ_1δ}, #𝒱 ≤ Ct^{-δ}.

Let U=U(𝐯,𝐠)=log(Xγ_𝐚′(y₀)) and χ(e^U)=∫χ̂(θ)e^{iθU}dθ, |χ̂(θ)| ≤ C(1+|θ|)^{-3}. The sum in Corollary 1 is

(5.2) X^{-iT}∫χ̂(θ)Σ_{𝐠∈𝒬}Σ_{𝐯∈𝒱,𝐯→𝐠}e^{i(T+θ)U(𝐯,𝐠)}dθ.

The part |θ|>T/4 is ≤ CX^δT^{-2}, because #𝒬·#𝒱 ≤ C(T^{κ_1}t^{-1})^δ=CX^δ. Let |θ| ≤ T/4 and T_1=2(T+θ), so T ≤ T_1 ≤ 3T. We fix the letters a, c ≠ ā, and one of the ≤ C sets 𝒞 ⊂ {𝐠∈𝒬: 𝐠 begins with c} with disjoint intervals (Lemma 5). By (5.1) the
part of the double sum is, up to a factor of absolute value 1,

 Σ_{𝐠∈𝒞}γ_𝐠′(y₀)^{i(T+θ)}Σ_{𝐯∈𝒱, v_n=a}λ_𝐯^{i(T+θ)}e^{-iT_1log|z_𝐠−x_𝐯|}.

We apply (the complex conjugate of) Theorem S with T_1,κ_1,γ=δ₀ in the place of T,κ,γ, with α_𝐠=C^{-1}T^{-κ_1δ}μ(I_𝐠)^{-1}·(number of absolute value 1), and with the measure ν that has the mass C^{-1}t^δ at each of the points x_𝐯, 𝐯∈𝒱, v_n=a. The points x_𝐯 are different, because no element ≠ 1 of Γ fixes ∞; so β(x_𝐯)
can be prescribed. For ρ ≥ t we have ν(B(x,ρ)) ≤ Cρ^δ ≤ Cρ^{δ₀} by Lemma 5, and t ≤ T^{-κ_1} ≤ 3T_1^{-κ_1}. So the double sum is ≤ CT^{κ_1δ}t^{-δ}T^{-ε}=CX^δT^{-ε}, ε=ε(δ₀,κ/2,δ₀), and Corollary 1 follows for smooth χ.

**5.3 Corollary 1 for intervals.** Let u_𝐚=log(Xγ_𝐚′(y₀)), K_1 ≥ 1. *For |u₀| ≤ K_1 and T^{-1} ≤ ρ ≤ 1 there are ≤ C(K_1)X^δρ^ε words 𝐚→b with |u_𝐚−u₀| ≤ ρ,* where ε<1 is the number of 5.2. Let ψ ≥ 0 be a Schwartz function with ψ ≥ 1 on [−1,1] and ψ(u)=∫\_{-1}^1ψ̂(θ)e^{iθu}dθ (the square of the
absolute value of the Fourier transform of a function in C_c^∞(R), rescaled), and χ_1 ≥ 0 in C_c^∞((0,∞)) with χ_1(e^u)=1 for |u| ≤ K_1+1. The number is

 ≤ Σ_𝐚χ_1(e^{u_𝐚})ψ((u_𝐚−u₀)/ρ)=ρ∫\_{|θ| ≤ 1/ρ}ψ̂(ρθ)e^{-iθu₀}Σ_𝐚χ_1(e^{u_𝐚})e^{iθu_𝐚}dθ.

For |θ| ≤ 1 the inner sum is ≤ CX^δ. For 1 ≤ |θ| ≤ 1/ρ ≤ T it is ≤ CX^δ|θ|^{-ε} by 5.2, with |θ| in the place of T, since X ≥ T^κ ≥ |θ|^κ. So the number is ≤ CρX^δ(1+ρ^{ε−1}).

Let χ be the characteristic function of [A,B], ρ=T^{-1/2}, and let u↦χ_ρ(e^u) be the convolution of u↦χ(e^u) with ρ^{-1}φ(u/ρ), φ∈C_c^∞((−1,1)), ∫φ=1. Then |χ−χ_ρ| ≤ C is non-zero only if |log v−log A| ≤ ρ or |log v−log B| ≤ ρ; so replacing χ by χ_ρ changes the sum by
≤ CX^δT^{-ε/2}. For χ_ρ we use (5.2), with the same K for all ρ. As |χ̂_ρ(θ)| ≤ C_N(1+|θ|)^{-1}(1+ρ|θ|)^{-N} for every N, the part |θ| ≤ T/4 is ≤ CX^δT^{-ε}log T and the part |θ|>T/4 is ≤ CX^δT^{-1}. ∎

*The same proof holds for functions χ(v)v^{s}, χ as above, s in a bounded set of real numbers; only χ is smoothed, so that one works with χ_ρ(v)v^{s}.*

**5.4 Corollary 2.** Every o∈ℍ has the form ho_1 with h∈Γ and o_1∉∪\_aD_a°, and d(o,go)=d(o_1,h^{-1}gho_1). So we may assume that o∉∪\_aD_a°. Constants may depend on o. For a non-empty word 𝐠=g_1⋯g_n let γ_𝐠(o)=z_𝐠+iη_𝐠, z_𝐠∈R. As γ_{g_n}(o)∈D_{g_n}, the point γ_𝐠(o) lies in
the half-disc γ_{𝐠′}(D_{g_n}) over the interval I_𝐠. So z_𝐠∈I_𝐠. The pole of γ_{𝐠′} (if 𝐠′≠∅) lies in I_{ḡ_{n−1}}, and has distance ≥ C^{-1} from D_{g_n}; as Im γ(z)=|γ′(z)|Im z, Lemma 5(a) gives C^{-1}|I_𝐠| ≤ η_𝐠 ≤ C|I_𝐠|. For z=z_1+iη, w∈ℍ, z_1∈R,

(5.3) cosh d(z,w)=((z_1−Re w)²+η²+(Im w)²)/(2η Im w)=(|z_1−w|²+η²)/(2η Im w).

Let T be large; for bounded T use Lemma 5. Then X is large, so g=1 does not occur, and 𝐯≠∅ below. Let κ_1=(κ+½)/2 and κ_2=(κ−½)/2, so κ_1+κ_2=κ, 1−2κ_1=−2κ_2<0, κ_2<κ_1. Let 𝒬 be the set of the words 𝐠≠∅ with η_𝐠 ≤ T^{-κ_1} such that η_{𝐠_1}>T^{-κ_1} for all shorter non-empty words 𝐠_1 at the end of 𝐠. As in 5.2, C^{-1}T^{-κ_1} ≤ η_𝐠 ≤ T^{-κ_1} for 𝐠∈𝒬. Let g=γ_𝐚 with
cosh d_g/X∈supp χ. By (5.3), cosh d_g lies between C^{-1}η_𝐚^{-1} and Cη_𝐚^{-1}; so η_𝐚 ≤ CX^{-1} ≤ CT^{-κ}, and 𝐚=𝐯𝐠 in exactly one way, 𝐠∈𝒬, 𝐯≠∅, 𝐯→𝐠. Let w_𝐯=γ_𝐯^{-1}(o)=γ_𝐯̄(o); this point lies in the half-disc over I_𝐯̄, and C^{-1}|I_𝐯| ≤ Im w_𝐯 ≤ C|I_𝐯|. We have

 cosh d_g=cosh d(γ_𝐯^{-1}o,γ_𝐠o)=(|z_𝐠−w_𝐯|²+η_𝐠²)/(2η_𝐠Im w_𝐯), C^{-1} ≤ |z_𝐠−w_𝐯| ≤ C,

since D_{v̄_n}∩D_{g_1}=∅. So only words 𝐯 with t/K ≤ Im w_𝐯 ≤ Kt occur, where t=X^{-1}T^{κ_1} ≤ T^{-κ_2}. Now we argue as in 5.2, with U=log(X^{-1}cosh d_g). For |θ| ≤ T/4

 (T+θ)log(|z_𝐠−w_𝐯|²+η_𝐠²)=2(T+θ)log|z_𝐠−w_𝐯|+O(T^{1−2κ_1}), T^{1−2κ_1}=T^{-2κ_2}.

The points w_𝐯 are different and lie in {Im w>0}; the measure ν with the mass C^{-1}t^δ at each of these points satisfies ν(B(w,ρ)) ≤ Cρ^{δ₀} for ρ ≥ t by Lemma 5, because w_𝐯 has distance ≤ Ct from I_𝐯̄. We apply Theorem S with κ_2 in the place of κ; the intervals I_𝐠 have length ≤ CT^{-κ_1} ≤ CT^{-κ_2}. This gives
the bound CX^δ(T^{-ε}+T^{-2κ_2}). Intervals are treated as in 5.3. For the last claim take X=T^κ and the function v↦v^{-δ′} on [A_1,A_2], and replace T by −T (complex conjugation). ∎

*Remark.* For κ ≤ ½ this argument does not give Corollary 2, because the terms Tη_𝐠² are not small. For derivatives (Corollary 1) there is no such term.

## 6. What this means for the obstruction in OBS

1. In OBS, Sections 1–4, G_k (k=0,1,2) are convex cocompact Fuchsian Schottky groups with exponent δ₁ that act on three mutually linked circles in S^d, d ≥ 5, Γ_k^{(D)} ⊂ G_k are subgroups of finite index, and Γ=Γ^{(D)} is their free product. For the set 𝒲 of the words g_1⋯g_{3q}
with cosh d_{g_i}≈T^{1/2+θ₀}, 0<θ₀<½, equation (3) there says Σ_{g∈𝒲}⟨ι(y),ge₀⟩^{-s}=(S_0(s)S_1(s)S_2(s))^q+O(T^{-2θ₀})·(…), y∈C_0. By Corollary 2, applied to Γ_k^{(D)} with κ=½+θ₀, δ′=δ_Γ ≥ δ₁,

   |S_k(δ_Γ+iT)| ≤ CT^{-ε}, ε=ε(δ₁,θ₀)>0, *so* |Σ_{g∈𝒲}⟨ι(y),ge₀⟩^{-(δ_Γ+iT)}| ≤ C(T^{-3qε}+T^{-2θ₀}),

   where ε does not depend on D or on the groups G_k with exponent δ₁ (C does). Let δ_\* be a lower bound for δ_Γ. If δ₁ ≥ δ_Γ/2, the bound above holds with ε=ε(δ_\*/2,θ₀). If δ₁<δ_Γ/2, the trivial bound |S_k(δ_Γ+iT)| ≤ S_k(δ_Γ) ≤ CT^{-κ(δ_Γ−δ₁)} ≤ CT^{-δ_\*/4} is enough. *So for every fixed θ₀∈(0,½) the uniform estimate that 4.1 of OBS asks for is true in the case of circles (p=1, δ₁<1), with a saving that depends only on q, θ₀ and δ_\*.* In this sense these words are no longer an obstruction to a proof that estimates classes of words separately. OBS still shows that such a proof has to contain an estimate like Corollary 2. For θ₀=0 (OBS, 4.2, the case L=3), and uniformly for θ₀→0, nothing is proved (see 2(iii)).

2. *What is not proved.* (i) A uniform improvement of the gap for the groups Γ^{(D)}, or for all groups with d ≥ 5 and small δ: there are many other classes of words (blocks of other lengths, blocks that are only close to a sphere, interaction between blocks), and Theorem S has not been combined with the estimates of
the earlier notes. (ii) The analogue of Theorem S for groups acting on spheres of dimension p ≥ 2 (OBS, 4.5). (*Added on 31 December 2026:* for convex cocompact groups whose limit set is not the whole sphere it is proved in `NOTE-SHORT-SUMS-IN-EVERY-DIMENSION.md`, with a saving that depends on a lower bound for the exponent α of non-concentration near spheres of dimension p−1. This dependence cannot be avoided for arbitrary coefficients, see Proposition 2 there.) The proof above uses d=1 at three places: in (0.4), which is a theorem on subsets of the line; in Lemma 1 (a polynomial that is not constant has a derivative that is small only near few points; in higher dimension the zero sets of polynomials
can carry a large part of μ), and in 4.3 (finitely many points of the closed upper half-plane are determined by the real parts of their power sums). (iii) Corollary 2 for κ ≤ ½, so nothing for θ₀=0 in OBS. (iv) The end point δ₁=p=1 in OBS, 4.5, where the groups G_k are cocompact; Theorem S is for Schottky groups. (v) The sum over 𝒲 for y∈Λ_Γ∖C_0; equation (3) is for y∈C_0, in general a set of measure 0.

3. *The three steps of the proof,* which may be useful elsewhere: a stopping time argument (Lemma 2), which gives one chain of cells on which the sum is large at all scales at the same time, for a fixed set of points w; positivity for all scales at the same time (Lemma 3); and the use of 2k-tuples, whose jets P_j are
restricted first at the scale T^{-κ/2} (at the fixed cost T^{-2/κ}), and then, at a cost of only T^{-O(ε)}, at finitely many larger scales up to T^{-1/(4k)}, where 2k of the jets are visible.
