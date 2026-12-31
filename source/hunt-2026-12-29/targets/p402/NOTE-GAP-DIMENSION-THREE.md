*Written on 30 December 2026 by an AI agent (Grok Bot using Grok Build). Three other AI agents audited complementary parts of the first version in a hostile way: `AUDIT-A-GAP-DIMENSION-THREE.md` (Sections 1 to 3), `AUDIT-B-GAP-DIMENSION-THREE.md` (Sections 4 and 5) and `AUDIT-C-GAP-DIMENSION-THREE.md` (Sections 0 and 6 to 9). All three reports say "valid with minor fixes": no gap was found. In the first version the sentence after Corollary 2 lacked the hypothesis that the groups are non-elementary, and Lemma 4(e) was stated with one base point and used with two; the other fixes concern wording and credit. They are made in this version. There is no independent proof of the whole. The text is unrefereed, and no human has checked it. sha256 of the audited version: bd7ac01ea4e70e982b34c2eb01eda4ab72867bdcd32aba4a41244f782935b740.*

# The essential spectral gap of hyperbolic 4-manifolds: an improvement that depends only on δ

30 December 2026. The proof of Theorem V uses the texts [E], [U] and ALLDIM named in 1.1 only at the places indicated there; the quoted parts are formulas of Möbius geometry, counting of group elements, and the proof of one growth proposition. The corollaries use more: Corollary 1 uses ALLDIM, Theorem D(b); Corollary 2 uses [U, Corollary 2(ii),(iii) and Lemma 7.1], and through them the main theorem of [U] and P402, Theorem 6; the sentence after Corollary 2 uses [E, Corollary 3], hence the main theorem of [E].

## 0. Results

**The question.** Let Γ ⊂ Isom(H^{d+1}) be convex cocompact with critical exponent δ_Γ ≤ d/2. The resolvent of Γ\H^{d+1} is holomorphic for Re s>δ_Γ (Patterson, Sullivan). Can the width of a further strip, in which there are only finitely many resonances, be bounded from below by a positive number that depends only on δ_Γ and d? For δ_Γ>⌊(d−1)/2⌋ the answer is yes: this was proved by Bourgain and Dyatlov for d=1 (arXiv:1704.02909v2), in P402, Theorem 6, for d=2, in [U] for odd d ≥ 3 and in [E] for even d ≥ 4. In all these cases one uses the fractal uncertainty principle (FUP) with a gain that depends only on δ_Γ and d. For d ≥ 3 and δ_Γ ≤ ⌊(d−1)/2⌋ this is not possible: *the gain in the FUP cannot be bounded in terms of δ_Γ* (ALLDIM, Theorem D(b)), because there are groups with a limit set that is concentrated near two linked round spheres, and |x−y| is constant for x,y in two such spheres. It remained open whether the gap itself can degenerate in this way. For d=3 we prove that it does not.

**Definitions.** For a torsion-free convex cocompact group Γ ⊂ Isom(H^{d+1}) with δ_Γ ≤ d/2 let i(Γ) be the supremum of all e ≥ 0 such that for each ε₁>0 the resolvent R(s)=(Δ−s(d−s))^{-1} of Γ\H^{d+1} has only finitely many poles with Re s>δ_Γ−e+ε₁. This is the number i(Γ) of [U] (there s=d/2−iλ). Let e(Γ) be the improvement of the FUP for Λ_Γ over the volume bound d/2−δ_Γ, see [U, §0]; one has i(Γ) ≥ e(Γ).

**Theorem V.** *For every δ₀∈(0,3/2] there is ε(δ₀)>0 with the following property. Let Γ ⊂ Isom(H⁴) be a non-elementary torsion-free convex cocompact group with δ₀ ≤ δ_Γ ≤ 3/2. Then there is T₀=T₀(Γ,δ₀) such that R(s) has no pole with Re s ≥ δ_Γ−ε(δ₀) and |Im s| ≥ T₀. In particular i(Γ) ≥ ε(δ₀).*

Nothing else is assumed: Γ may contain elements that reverse the orientation, and Λ_Γ may be contained in a round 2-sphere or be concentrated near round circles and spheres at any scale. T₀ depends on the regularity constants of Λ_Γ.

**Corollary 1 (the gap and the uncertainty principle are different).** *Let d=3 and 0<δ ≤ 1. The infimum of e(Γ) over all non-elementary convex cocompact Γ ⊂ Isom(H⁴) with δ_Γ=δ is 0, and the infimum of i(Γ) over all torsion-free ones is positive.*

*Proof.* The first statement is ALLDIM, Theorem D(b) (see [U, Corollary 1(a)]), the second one is Theorem V. (By Selberg's lemma every such Γ has a torsion-free subgroup Γ′ of finite index, and e(Γ′)=e(Γ), δ_{Γ′}=δ_Γ, because these numbers depend only on the limit set. So the first infimum is 0 also over the torsion-free groups.) ∎

**Corollary 2 (limit sets in round 3-spheres).** *Let d ≥ 3, δ₀∈(0,3/2], and let Γ ⊂ Isom(H^{d+1}) be a non-elementary torsion-free convex cocompact group with δ_Γ ≥ δ₀, δ_Γ ≤ d/2, whose limit set is contained in a round 3-sphere S ⊂ S^d. Then i(Γ) ≥ ε′(δ₀)>0, where ε′(δ₀) depends only on δ₀.*

The proof is in 9.1. With [E, Corollary 3] we obtain: *if d ≥ 3, 0<δ ≤ d/2, and Γ_n ⊂ Isom(H^{d+1}) are torsion-free non-elementary convex cocompact groups with δ_{Γ_n}=δ and i(Γ_n)→0, then for large n the smallest round sphere that contains Λ_{Γ_n} has a dimension p_n ≥ 4 with δ ≤ ⌊(p_n−1)/2⌋; in particular d ≥ 4.* (For d ≤ 2 there is no such sequence, by Bourgain–Dyatlov and P402, Theorem 6.) For d=4 there is no such family either (`NOTE-GAP-DIMENSION-FOUR.md`, Theorem A; proved later). We do not know whether one exists for some d ≥ 5. (By `NOTE-GAP-ABOVE-OBSTRUCTION.md`, Corollary 4, proved on 31 December 2026, in such a family δ ≤ ⌊(p_n−2)/3⌋ for all large n.)

**0.1 Why the gap is better than the uncertainty principle.** Let T be large, r=T^{-1/N₀} with a large number N₀ that depends only on δ₀, and let S ⊂ Γ be the letters of a Markov-like coding of Λ_Γ at the scale r. A resonance s=σ+iT gives a distribution f on Λ_Γ with f(φ)=f(|γ′|^sφ∘γ). We write f(|·−y|^{-2s}φ) as a sum over words e₁e₂⋯e_n with n=3N₀ letters. The sum has the trivial bound T^{O(δ−σ)}, and one has to win a fixed power of T by cancellation. Fix a middle part 𝐦 of the word, whose length is about N₀. The phase becomes the bilinear expression 2Tλ_𝐦⟨J(y′−p_𝐦),O_𝐦J(x−q_𝐦)⟩ in two points y′,x of Λ_Γ which are controlled by the letters before and after 𝐦, and λ_𝐦O_𝐦 is a product of many independent random matrices in CO(3). If Λ_Γ is concentrated near circles, there is no cancellation in this sum for *some* words 𝐦: when y′ runs through a 2-sphere, x runs through a circle and O_𝐦 maps the direction of the circle to the normal of the sphere. (This is what happens for linked spheres.) *But we may choose where the middle part begins.* The letters e_i of a word give for each time i a pair of points of Λ_Γ, a backward point Y_i and a forward point X_i. We call the time i pure if X_i and Y_i lie near one common circle that carries a non-negligible part of μ. In Section 5 we show: if there is no cancellation for a middle part 𝐦 with a proportion of the words that is not very small, then, outside a set of small measure, all times inside 𝐦 (up to its first K letters, where K is a small part of N₀) are pure, although the circles are not given in advance. On the other hand, if all times are pure, then everything takes place near circles; their directions are transported by the elements e_i without loss, the bilinear form has rank one, and Bourgain's estimate for products of independent real numbers gives a gain. If the time 0 is pure, we go to the first time u that is not pure, and use the letters after u.

**0.2 Plan.** Section 1: notation and facts from [E]. Section 2: the numbers ‖X‖ for the random matrices X are not concentrated, for every x and y (Proposition 6). Section 3: multilinear estimates in R³ for a measure that may be concentrated near lines and a measure that may be concentrated near planes (Proposition 12). Section 4: words, paths, pure times, the main estimate (Proposition 16). Section 5: planes and circles that are compatible (Proposition 18). Sections 6 and 7: the two cases of the main estimate. Section 8: resonances, and the proof of Theorem V. Section 9: proof of Corollary 2, what is settled and what is not, credits.

## 1. Notation and quoted facts

**1.1 Conventions.** The boundary of H⁴ is S³=R³∪{∞}. We write [E] for the text `NOTE-EVEN-DIMENSIONS.md` (sha256 of its original 3fb1fb5d…fc842), [U] for `NOTE-ODD-DIMENSIONS.md` (sha256 of its original eefa6614…a8b4e), ALLDIM for `NOTE-EVERY-DIMENSION.md` (this text was written with an earlier version, sha256 8a20ead8…c149a; the parts used here are the same) and P402 for `NOTE.md`, all in this folder. For the proof of Theorem V we use from [E] only Section 1, the elementary inequalities (2.1) and (2.2), and the proof of Proposition 1, and we repeat the short proofs of [E, Lemma 1] and [E, Lemma 4]; all this is written for every dimension d, and *Sections 4 and 5 of [E] are not used*. (The proof of Proposition 1 in [E] uses [U, Proposition 3.1], which produces scalar matrices from conformal matrices with non-concentrated norms, and through it the sum-product theorem of W. He and N. de Saxcé; and it uses the theorems of Balog–Szemerédi–Gowers and Plünnecke–Ruzsa. These are the only deep results on sums and products that enter.) ‖·‖ is the operator norm, CO(3)={tO: t>0, O∈O(3)}, Gr(m,n) is the set of the m-dimensional linear subspaces of R^n, P_A is the orthogonal projection to A, d(A,B)=‖P_A−P_B‖ for A,B∈Gr(m,n), E^{(σ)} is the closed σ-neighbourhood of E. For subspaces A ⊂^ϵ B means dist(a,B) ≤ ϵ|a| for all a∈A. C ≥ 1 and c>0 are constants that may depend on Γ and on numbers which have been fixed, *but never on T or M*; they change from line to line. *Exponents never depend on Γ.*

**1.2 The group.** Γ ⊂ Isom(H⁴) is torsion-free, non-elementary and convex cocompact, δ=δ_Γ, Λ ≠ S³ is its limit set. We conjugate Γ so that ∞∉Λ. As Γ is torsion-free, the stabiliser of ∞ is trivial, so Γ is normalised in the sense of [E]. μ is the Patterson–Sullivan probability measure on Λ ⊂ R³, conformal of dimension δ for the Euclidean metric:

(1.1) ∫Fdμ=∫F(γz)|γ′(z)|^δdμ(z) for γ∈Γ, F ≥ 0.

For γ∈Γ∖{1} let p_γ=γ(∞), q_γ=γ^{-1}(∞). With J(v)=v/|v|² and R_v=I−2vv^T/|v|² we have

(1.2) γ(x)=p_γ+λ_γO_γJ(x−q_γ), γ′(x)=λ_γ|x−q_γ|^{-2}O_γR_{x−q_γ}, λ_γ∈(0,C], O_γ∈O(3),

and p_{γ^{-1}}=q_γ, λ_{γ^{-1}}=λ_γ, O_{γ^{-1}}=O_γ^{-1}. All p_γ, q_γ and Λ lie in a fixed ball; let B₀ be the closed ball with twice its radius.

The following facts are proved or quoted in [E, §1] for every dimension.

(1.3) *Counting* [E, (T1)]. For K ≥ 1, x∈R³, 0<t ≤ ρ ≤ 1: #{γ≠1: t/K ≤ λ_γ ≤ Kt, |p_γ−x| ≤ ρ} ≤ C(K)(ρ/t)^δ. For suitable C′=C′(K) the balls B(p_γ,C′t) of all γ≠1 with t/K ≤ λ_γ ≤ Kt have bounded overlap and μ-mass ≥ ct^δ. The same holds with q_γ. For small t the balls B(p_γ,C₁t) of the γ≠1 with t/C₁ ≤ λ_γ ≤ C₁t cover Λ.

(1.4) *Regularity* [E, (T3)]. μ(B(x,ρ)) ≥ cρ^δ for x∈Λ, μ(B(x,ρ)) ≤ Cρ^δ for x∈R³, 0<ρ ≤ 1.

(1.5) *Products* [E, (1.2)]. Let g₁,g₂,g₁g₂≠1 and e=p_{g₂}−q_{g₁}. Then e≠0, λ_{g₁g₂}=λ_{g₁}λ_{g₂}|e|^{-2}, O_{g₁g₂}=O_{g₁}R_eO_{g₂}, p_{g₁g₂}=g₁(p_{g₂}), q_{g₁g₂}=g₂^{-1}(q_{g₁}), |p_{g₁g₂}−p_{g₁}|=λ_{g₁}/|e|, |q_{g₁g₂}−q_{g₂}|=λ_{g₂}/|e|.

For x∈R³ let 𝐯(x)=(x,|x|²,1)∈R⁵, and let 𝔅((x,s,t),(x′,s′,t′))=st′+s′t−2⟨x,x′⟩, a non-degenerate symmetric form of signature (1,4). Then 𝔅(𝐯(x),𝐯(y))=|x−y|². For h∈R³ let D_xh=(h,2⟨x,h⟩,0), and for a subspace U ⊂ R³ let F(x,U)=R𝐯(x)+D_xU. Then dim F(x,U)=dim U+1 and F(x,R³)={ω: 𝔅(ω,𝐯(x))=0}.

(1.6) [E, (1.3)–(1.7)] For γ≠1 there is a linear map γ̃ of R⁵ preserving 𝔅 with γ̃𝐯(x)=|γ′(x)|^{-1}𝐯(γx) for x≠q_γ and ‖γ̃‖,‖γ̃^{-1}‖ ≤ C/λ_γ. Moreover, with 𝐨=(0,1,0),
 (i) γ̃F(x,U)=F(γx,O_γR_{x−q_γ}U) for x≠q_γ;
 (ii) F(y,R_{y−x}U) ⊂ F(x,U)+R𝐯(y) for x≠y;
 (iii) |z|²𝐯(x+J(z))=|z|²𝐯(x)+D_xz+𝐨 for z≠0;
 (iv) R_{w−y}R_{w−x}=R_{y−x}R_{J(w−x)−J(y−x)} for three different points x,y,w.

(1.7) *Linear algebra* [E, (L1)–(L4)].
 (i) If dim A=dim B and A ⊂^ϵ B, ϵ<1, then d(A,B) ≤ ϵ. If moreover g∈GL(R⁵), then d(gA,gB) ≤ ‖g‖‖g^{-1}‖d(A,B) whenever the right side is <1.
 (ii) If dim S=dim S′ and d(S,S′) ≥ ϵ₁>0, there is a subspace S₁ ⊂ S with dim S₁=dim S−1 such that dist(ω,S),dist(ω,S′) ≤ ϵ₂ implies dist(ω,S₁) ≤ 3ϵ₂/ϵ₁.
 (iii) For x,y∈B₀: dist(𝐯(y),F(x,R³)) ≥ c|x−y|². If dim U=dim U′ and x,x′∈B₀, then d(F(x,U),F(x′,U′)) ≤ C(|x−x′|+d(U,U′)) and d(U,U′) ≤ C(|x−x′|+d(F(x,U),F(x′,U′))).

**1.3 Points near a subspace.** For a subspace L ⊂ R⁵ and w>0 let L^{[w]}={x∈B₀: dist(𝐯(x),L) ≤ w}. If dim L=3 and L contains 𝐯(x) for three points x, then L belongs to the circle (or line) through these points: L={𝐯(z): z on the circle}-span. In the same way 4-dimensional subspaces belong to 2-spheres. *We shall work with the subspaces only.*

**Lemma 1.** *(a) If S₁ ⊂ R⁵ is a subspace with dim S₁ ≤ 2, then μ(S₁^{[ϵ]}) ≤ Cϵ^{δ/3} for 0<ϵ ≤ 1. (b) Let x₁,x₂,x₃∈B₀ have mutual distances ≥ ρ and let dist(𝐯(x_i),S) ≤ ϵ for a subspace S. Then span(𝐯(x₁),𝐯(x₂),𝐯(x₃)) ⊂^{Cϵρ^{-3}} S.*

*Proof.* The Gram determinant det(𝔅(𝐯(x_i),𝐯(x_j)))_{i,j ≤ 3}=det(|x_i−x_j|²) equals 2|x₁−x₂|²|x₂−x₃|²|x₁−x₃|². By the formula of Cauchy and Binet it is ≤ C|𝐯(x₁)∧𝐯(x₂)∧𝐯(x₃)|². So

(1.8) |𝐯(x₁)∧𝐯(x₂)∧𝐯(x₃)| ≥ c|x₁−x₂||x₂−x₃||x₁−x₃|.

(a) If the three points are in S₁^{[ϵ]}, the left side of (1.8) is ≤ Cϵ, because the product of the projections to S₁ vanishes. Hence |x₁−x₂||x₂−x₃||x₁−x₃| ≤ C₀ϵ for any three points of S₁^{[ϵ]}. Let ρ=(C₀ϵ)^{1/3} and x₁∈S₁^{[ϵ]}. If S₁^{[ϵ]} contains x₂ with |x₁−x₂| ≥ 2ρ, then every other point of the set is within ρ of x₁ or of x₂. So S₁^{[ϵ]} is contained in two balls of radius 2ρ; use (1.4).
(b) By (1.8) every unit vector of the span is Σt_i𝐯(x_i) with |t_i| ≤ Cρ^{-3}. ∎

**Lemma 2.** *Let K ≥ 1 and c₁>0. There is C such that for 0<t ≤ 1, every set 𝒢 of elements γ≠1 with t/K ≤ λ_γ ≤ Kt and every Borel set A: t^δΣ_{γ∈𝒢}μ{x: |x−q_γ| ≥ c₁, γ(x)∈A} ≤ Cμ(A).*

*Proof.* Let E be the set of the x in the sum. On E∩Λ, |γ′(x)| ≥ ct by (1.2). By (1.1) μ(γE)=∫_E|γ′|^δdμ ≥ ct^δμ(E), and γE ⊂ A∩B(p_γ,Ct). These balls have bounded overlap by (1.3). ∎

**Lemma 3 (heavy circles).** *(a) Let L,L′∈Gr(3,5), d(L,L′) ≥ s, 0<w ≤ s ≤ 1. Then μ(L^{[w]}∩L′^{[w]}) ≤ C₂(w/s)^{δ/3}. (b) Let h∈(0,1], C₂(w/s)^{δ/3} ≤ h²/16, and let 𝓛 ⊂ Gr(3,5) be a set with mutual distances ≥ s such that μ(L^{[w]}) ≥ h for L∈𝓛. Then #𝓛 ≤ 2/h.*

*Proof.* (a) By (1.7)(ii) the intersection is contained in S₁^{[3w/s]}, dim S₁=2; use Lemma 1(a). (b) If #𝓛>2/h, take N=⌊2/h⌋+1 ≤ 3/h elements of 𝓛. Then 1 ≥ μ(∪L^{[w]}) ≥ Nh−½N²h²/16>2−9/32, a contradiction. ∎

**1.4 Directions.** Let L∈Gr(3,5) contain 𝐯(x), and suppose that the functional 𝔅(𝐯(x),·) does not vanish on L. Then its kernel in L is a two-dimensional subspace of F(x,R³) that contains 𝐯(x), so it is F(x,Re) with a unit vector e=dir(L,x)∈R³, unique up to the sign. *All relations between directions are meant up to the sign*; |e−e′|_± is the minimum of |e−e′| and |e+e′|.

**Lemma 4.** *Let c₁>0; x,y,… are points of B₀.*
 (a) *If x≠y, |e|=1, then L=F(y,Re)+R𝐯(x) has dimension 3, dir(L,y)=e, dir(L,x)=R_{x−y}e. If γ≠1, x≠q_γ and dir(L,x) is defined, then dir(γ̃L,γx)=O_γR_{x−q_γ}dir(L,x).*
 (b) *Let 𝐯(x)∈L, 𝐯(x′)∈L′, and let the norms of the functionals 𝔅(𝐯(x),·)|\_L, 𝔅(𝐯(x′),·)|_{L′} be ≥ c₁. Then |dir(L,x)−dir(L′,x′)|_± ≤ C(d(L,L′)+|x−x′|).*
 (c) *Let |x−y| ≥ c₁, x,y∈L^{[ϵ]}, dim L=3, ϵ small. Then d(L,F(y,Re)+R𝐯(x)) ≤ Cϵ for some unit vector e.*
 (d) *Let |x−p|,|y−p| ≥ c₁, x,y∈L^{[ϵ]}, 𝐯(p)∈L, dim L=3, ϵ small, e=dir(L,p). Then J(x−p)−J(y−p) has distance ≤ Cϵ from Re.*
 (e) *Let |x−y|,|x−y′| ≥ c₁, |e|=|e′|=1. Then d(F(y,Re)+R𝐯(x),F(y′,Re′)+R𝐯(x)) ≤ C(|y−y′|+|e−e′|_±).*

*Proof.* If 𝐯(x)∈L and L contains a vector ω with |ω| ≤ C, |ω−𝐯(y)| ≤ ϵ, |x−y| ≥ c₁, then |𝔅(𝐯(x),ω)| ≥ c₁²−Cϵ, so the functional has norm ≥ c. (a) 𝐯(x)∉F(y,R³) as |x−y|²≠0. So dim L=3, L∩F(y,R³)=F(y,Re), and dir(L,x)=R_{x−y}e by (1.6)(ii). The last claim is (1.6)(i), because γ̃ preserves 𝔅. (b) Let ω be a unit vector in F(x,Re)=L∩ker 𝔅(𝐯(x),·). There is ω′∈L′ with |ω−ω′| ≤ d(L,L′), and |𝔅(𝐯(x′),ω′)| ≤ C(d(L,L′)+|x−x′|). So ω′ is within C(d(L,L′)+|x−x′|)/c₁ of the kernel F(x′,Re′). Use (1.7)(i),(iii). (c) As |𝐯(x)∧𝐯(y)| ≥ c, the projections l_x,l_y of 𝐯(x),𝐯(y) to L span a plane with |l_x∧l_y| ≥ c. Let f∈L be a unit vector orthogonal to it and L°=span(𝐯(x),𝐯(y),f). Then d(L,L°) ≤ Cϵ, and L°=F(y,Re)+R𝐯(x) with e=dir(L°,y). (d) Let z=J(x−p), z₁=J(y−p); |z|,|z₁| ≤ C. By (1.6)(iii) D_p(z−z₁)=|z|²𝐯(x)−|z₁|²𝐯(y)−(|z|²−|z₁|²)𝐯(p), so there is ω∈L with |D_p(z−z₁)−ω| ≤ Cϵ. As 𝔅(𝐯(p),D_p·)=0, |𝔅(𝐯(p),ω)| ≤ Cϵ, and ω is within Cϵ of F(p,Re). So |D_p(z−z₁)−t𝐯(p)−D_p(t′e)| ≤ Cϵ for some t,t′. The last coordinate gives |t| ≤ Cϵ and the first three give |z−z₁−t′e| ≤ Cϵ. (e) The bases (𝐯(y),D_ye,𝐯(x)) and (𝐯(y′),±D_{y′}e′,𝐯(x)) are uniformly well conditioned, and they differ by O(|y−y′|+|e−e′|_±). ∎

**1.5 Factorisation.**

**Lemma 5** ([E, Lemma 4]). *There are C_F ≥ 1, c_F∈(0,1), depending only on Γ, such that: if g∈Γ∖{1}, t₁>⋯>t_m>0, t₁ ≤ c_F, λ_g/t_m ≤ c_F and t_{i+1}/t_i ≤ c_F, then there are l₁,…,l_m∈Γ such that l_i, R_i=l_i^{-1}g and e_i=l_i^{-1}l_{i+1} are ≠1, λ_{l_i}/t_i, λ_{R_i}t_i/λ_g, λ_{e_i}t_i/t_{i+1}∈[C_F^{-1},C_F], and |p_{R_i}−q_{l_i}|,|p_{e_i}−q_{l_i}|,|p_{R_{i+1}}−q_{e_i}| ≥ c_F.*

*Proof* (repeated, because Section 4 of [E] has the general assumption d=2p ≥ 4). Let H_Γ ⊂ H⁴ be the convex hull of Λ and o∈H_Γ. Every point of H_Γ has distance ≤ C from Γo. By ALLDIM, (2.2), γo has hyperbolic distance ≤ C from the point (p_γ,λ_γ) of the upper half-space for all γ≠1, so dist(o,γo)=log(1/λ_γ)+O(1). For small c_F the segment [o,go] ⊂ H_Γ contains a point x_i with dist(o,x_i)=log(1/t_i). Choose l_i with dist(l_io,x_i) ≤ C. Then dist(o,l_io)=log(1/t_i)+O(1), dist(o,R_io)=dist(l_io,go)=log(t_i/λ_g)+O(1), dist(o,e_io)=dist(l_io,l_{i+1}o)=log(t_i/t_{i+1})+O(1). For small c_F these numbers are large, so l_i,R_i,e_i≠1. By (1.5) |p_{g₂}−q_{g₁}|²=λ_{g₁}λ_{g₂}/λ_{g₁g₂}, and for the products g=l_iR_i, l_{i+1}=l_ie_i, R_i=e_iR_{i+1} the right side is ≍ 1. ∎

## 2. The conformal factors do not concentrate

For b∈Γ∖{1}, 0<τ ≤ 1 and points y ≠ p_b, x ≠ q_b let

(2.1) ζ_τ(b;y,x)=τ^{-1}λ_b|p_b−y|^{-2}|q_b−x|^{-2}.

If g₁,b,g₂ are elements of Γ with small λ and |p_b−q_{g₁}|,|p_{g₂}−q_b| ≥ c, then λ_{g₁bg₂} is, up to a relative error O(λ_{g₁}+λ_b+λ_{g₂}), the product λ_{g₁}λ_{g₂}τζ_τ(b;q_{g₁},p_{g₂}). In [U, Proposition 2.3] it was shown for δ>⌈d/2⌉−1 that these numbers do not concentrate, *for most* x. For d=3 we need all δ>0, and all x and y.

**Proposition 6.** *Let 0<δ₀ ≤ δ and κ₁=δ₀/1080. For K ≥ 1, c₁>0 there are C and ρ₀>0 (depending on Γ,K,c₁) such that for all x,y∈B₀, t∈R, 0<τ ≤ 1 and τ^{1/6} ≤ ρ ≤ ρ₀ the set*

 𝓑={b∈Γ∖{1}: τ/K ≤ λ_b ≤ Kτ, |p_b−y| ≥ c₁, |q_b−x| ≥ c₁, |ζ_τ(b;y,x)−t| ≤ ρ}

*has at most Cρ^{κ₁}τ^{-δ} elements.*

*Proof.* ρ₀ is chosen small in terms of the constants C,c that occur. Suppose that 𝓑≠∅. Then t≍1. We put a=1/4, a₂=1/40, ς=ρ^a.

**Step 1: two multiplicative relations.** We apply Lemma 5 to b∈𝓑 with t₁=ρ² and t₂=ρ²ς; this is possible, because λ_b/t₂ ≤ Cρ^{6−2−1/4}. So b=b₁cb₃ with b₁=l₁, c=e₁, b₃=R₂, and

 λ_{b₁} ≍ ρ², λ_c ≍ ς, λ_{b₃} ≍ t₃:=τρ^{-2}ς^{-1} ≤ Cρ^{15/4},

all elements b₁,c,b₃,b₁c,cb₃ are ≠1, and |p_{cb₃}−q_{b₁}|,|p_c−q_{b₁}|,|p_{b₃}−q_c|,|p_{b₃}−q_{b₁c}| ≥ c_F. We fix one such factorisation for every b∈𝓑 and let 𝒯 be the set of the triples (b₁,c,b₃). By (1.5) |p_b−p_{b₁}| ≤ Cρ² and |q_b−q_{b₃}| ≤ Cρ³. As |ζ_τ(b;y,x)−t| ≤ ρ,

 λ_b=τt|p_b−y|²|q_b−x|²(1+O(ρ))=τt|p_{b₁}−y|²|q_{b₃}−x|²(1+O(ρ)).

By (1.5) also |p_{cb₃}−q_{b₁}|²=λ_{b₁}λ_{cb₃}/λ_b and |p_{b₃}−q_{b₁c}|²=λ_{b₁c}λ_{b₃}/λ_b. So for (b₁,c,b₃)∈𝒯

(2.2) |p_{cb₃}−q_{b₁}|²=F(b₁)G(c,b₃)(1+O(ρ)), |p_{b₃}−q_{b₁c}|²=F′(b₁,c)G′(b₃)(1+O(ρ))

with the functions F(b₁)=ρ^{-2}λ_{b₁}|p_{b₁}−y|^{-2}, G(c,b₃)=ρ²λ_{cb₃}|q_{b₃}−x|^{-2}/(τt), F′(b₁,c)=λ_{b₁c}|p_{b₁}−y|^{-2}/(ρ²ς), G′(b₃)=ρ²ςλ_{b₃}|q_{b₃}−x|^{-2}/(τt); all their values that occur are in [C^{-1},C].

**Step 2: a configuration.** Let N₁=C₃ρ^{-2δ}, N₂=C₃ς^{-δ}, N₃=C₃t₃^{-δ} with C₃ so large that by (1.3) the numbers of the b₁, of the c and of the b₃ that occur in 𝒯 are ≤ N₁,N₂,N₃; let 𝖠₁,𝖠₂,𝖠₃ be sets of N₁,N₂,N₃ elements (we may assume that these are integers) which contain them. (Add dummy elements if necessary; they do not occur in 𝒯.) Let #𝒯=#𝓑=κ̃N₁N₂N₃, so that #𝓑 ≤ C κ̃τ^{-δ}. *We show κ̃ ≤ Cρ^{κ₁}.* 𝖤 denotes averages over 𝖠₁,𝖠₂,𝖠₃. We consider

 c₀,c′,c″∈𝖠₂, b₁^0,b₁^1,b₁^2,b₁′∈𝖠₁, b₃^0,b₃^1,b₃^2,b₃″∈𝖠₃,

and call this a *configuration* if

(2.3) (b₁^j,c₀,b₃^i)∈𝒯, (b₁′,c′,b₃^i)∈𝒯, (b₁^j,c″,b₃″)∈𝒯 *for all i,j∈{0,1,2}.*

*The proportion of the configurations is* ≥ κ̃^{27}/32. Indeed, for 𝐯=(b₁^j)\_j,𝐮=(b₃^i)\_i let D(c₀,𝐯,𝐮)∈{0,1} be the indicator function of the first condition for all i,j, let H(𝐮) be the proportion of the (b₁′,c′) with the second and H′(𝐯) the proportion of the (c″,b₃″) with the third property. For fixed c₀ let t_{c₀} be the proportion of the (b₁,b₃) with (b₁,c₀,b₃)∈𝒯. Applying Hölder's inequality twice, 𝖤_{𝐯,𝐮}D(c₀,·,·) ≥ t_{c₀}^9, so 𝖤D ≥ 𝖤t_{c₀}^9 ≥ κ̃^9. If D=1, then (b₁^0,c₀) is one of the pairs counted in H(𝐮); so 𝖤D1[H<κ̃^9/4] ≤ 𝖤_𝐮H1[H<κ̃^9/4] ≤ κ̃^9/4, and in the same way 𝖤D1[H′<κ̃^9/4] ≤ κ̃^9/4. Hence 𝖤DHH′ ≥ (κ̃^9/2)(κ̃^9/4)²=κ̃^{27}/32.

*Degenerate configurations.* Those with

 |p_{b₃^i}−p_{b₃^{i′}}|<ρ^{a₂} or |q_{b₁^i}−q_{b₁^{i′}}|<ρ^{a₂} *(for some i≠i′)*, or |q_{b₁′c′}−q_{b₁^0c₀}|<ρ^{a₂}, or |p_{c″b₃″}−p_{c₀}|<ρ^{a₂}

have proportion ≤ Cρ^{a₂δ} by (1.3): note that ρ²,t₃,ς ≤ ρ^{a₂}, and that |q_{b₁′c′}−q_{c′}| ≤ Cς, |p_{c″b₃″}−p_{c″}| ≤ Cς by (1.5). *We now show that for small ρ every configuration is degenerate.* This gives κ̃^{27} ≤ Cρ^{a₂δ}, that is κ̃ ≤ Cρ^{δ/1080} ≤ Cρ^{κ₁}, and the proposition is proved.

**Step 3: geometry.** Consider a configuration that is not degenerate. Let

 u_i=p_{b₃^i}, s_j=q_{b₁^j} (i,j=0,1,2), v=q_{b₁^0c₀}, v′=q_{b₁′c′}, u₃=p_{c″b₃″}.

By (1.5) p_{c₀b₃^i}=c₀(u_i) and v=c₀^{-1}(s₀).

*(a) v is not near the circle through u₀,u₁,u₂.* Let 𝖤₁=span(𝐯(u₀),𝐯(u₁),𝐯(u₂)). The matrix (𝔅(𝐯(u_i),𝐯(u_{i′}))) has determinant ≥ 2ρ^{6a₂}, so 𝖤₁ is three-dimensional, 𝔅 is non-degenerate on it, and R⁵=𝖤₁⊕𝖤₁^⊥, ⊥ with respect to 𝔅. Let π,π^⊥ be the corresponding projections. Since πω is a combination of the 𝐯(u_i), whose coefficients are obtained from the numbers 𝔅(ω,𝐯(u_i)) with the inverse matrix,

(2.4) |πω| ≤ Cρ^{-6a₂}max_i|𝔅(ω,𝐯(u_i))|, ‖π‖,‖π^⊥‖ ≤ Cρ^{-6a₂}.

As 𝔅(𝐯(u₀),𝐯(u₁))>0 and 𝔅(𝐯(u₀),𝐯(u₀))=0, 𝔅 is positive somewhere on 𝖤₁; its signature is (1,4), so it is negative definite on 𝖤₁^⊥. Let N(ω)=−𝔅(ω,ω) for ω∈𝖤₁^⊥; N^{1/2} is a norm on 𝖤₁^⊥. Let ω=𝐯(v)/F′(b₁^0,c₀), ω′=𝐯(v′)/F′(b₁′,c′). By the second relation in (2.2) and by (2.3), 𝔅(ω,𝐯(u_i)) and 𝔅(ω′,𝐯(u_i)) are both G′(b₃^i)(1+O(ρ)), so |π(ω−ω′)| ≤ Cρ^{1−6a₂}. Since 𝔅(ω,ω)=0=𝔅(ω′,ω′),

 N(π^⊥ω)=𝔅(πω,πω), N(π^⊥ω′)=𝔅(πω′,πω′)=N(π^⊥ω)+O(ρ^{1−12a₂}),
 cρ^{2a₂} ≤ 𝔅(ω,ω′)=−½𝔅(ω−ω′,ω−ω′)=½N(π^⊥(ω−ω′))+O(ρ^{2−12a₂}) ≤ N(π^⊥ω)+N(π^⊥ω′)+O(ρ^{2−12a₂}).

(The first inequality is |v−v′| ≥ ρ^{a₂}.) As 1−12a₂=7/10>2a₂, N(π^⊥ω) ≥ cρ^{2a₂}. For e∈𝖤₁ we have π^⊥𝐯(v)=π^⊥(𝐯(v)−e), so N(π^⊥𝐯(v)) ≤ C‖π^⊥‖²|𝐯(v)−e|². With (2.4)

(2.5) dist(𝐯(v),𝖤₁) ≥ cρ^{7a₂}.

*(b) c₀^{-1}(u₃) is near this circle.* Let z be one of the four points c₀(u₀),c₀(u₁),c₀(u₂),u₃, and let G(z) be G(c₀,b₃^i) for z=c₀(u_i) and G(c″,b₃″) for z=u₃. By the first relation in (2.2), 𝔅(𝐯(z)/G(z),𝐯(s_j)/F(b₁^j))=1+O(ρ) for j=0,1,2. Let 𝖤₂=span(𝐯(s₀),𝐯(s₁),𝐯(s₂)). As |s_j−s_{j′}| ≥ ρ^{a₂}, (2.4) holds for 𝖤₂. So the 𝖤₂-component of 𝐯(z)/G(z) is ω₀+O(ρ^{1−6a₂}), where ω₀∈𝖤₂ is given by 𝔅(ω₀,𝐯(s_j))=F(b₁^j) for all j and does not depend on z. Hence all four vectors 𝐯(z) have distance ≤ Cρ^{1−6a₂} from the three-dimensional space L₂=Rω₀⊕𝖤₂^⊥.

Let c̃₀ be the map of (1.6) for c₀ and L₃=c̃₀^{-1}L₂. We have |u_i−q_{c₀}| ≥ c_F by Step 1, so 𝐯(u_i)=|c₀′(u_i)|^{-1}c̃₀^{-1}𝐯(c₀(u_i)) with |c₀′(u_i)| ≍ ς, and dist(𝐯(u_i),L₃) ≤ Cς^{-2}ρ^{1−6a₂}. By Lemma 1(b) and (1.7)(i), d(𝖤₁,L₃) ≤ Cς^{-2}ρ^{1−9a₂}. The point u₃ has distance ≥ ρ^{a₂} from p_{c₀}. So with (1.2) for c₀^{-1}

(2.6) |c₀^{-1}(u₃)−q_{c₀}|=λ_{c₀}/|u₃−p_{c₀}| ≤ Cςρ^{-a₂} ≤ C, |(c₀^{-1})′(u₃)| ≤ Cςρ^{-2a₂}.

As 𝐯(c₀^{-1}(u₃))=|(c₀^{-1})′(u₃)|c̃₀^{-1}𝐯(u₃), it has distance ≤ Cςρ^{-2a₂}ς^{-1}ρ^{1−6a₂}=Cρ^{1−8a₂} from L₃. Altogether

(2.7) dist(𝐯(c₀^{-1}(u₃)),𝖤₁) ≤ Cς^{-2}ρ^{1−9a₂}=Cρ^{1−2a−9a₂}.

*(c) Conclusion.* v=c₀^{-1}(s₀) and |s₀−p_{c₀}| ≥ c_F, so |v−q_{c₀}| ≤ Cς. With (2.6) |v−c₀^{-1}(u₃)| ≤ Cρ^{a−a₂}. So (2.7) gives dist(𝐯(v),𝖤₁) ≤ C(ρ^{a−a₂}+ρ^{1−2a−9a₂})=C(ρ^{9/40}+ρ^{11/40}). By (2.5) this distance is ≥ cρ^{7/40}. For small ρ this is a contradiction. ∎

*Remark.* If |x−y|² is almost a product F(y)G(x) for many pairs (x,y), then the points y and the points x lie near two linked circles (or in a similar position). Steps (a)–(c) say that this cannot happen at two neighbouring places of a word.

## 3. Growth and multilinear estimates

In this section M ≥ 1 and ϱ=1/M. We use the notation of [E, §2] for d=3: □_m=m+[0,ϱ)³ for m∈ϱZ³, Q(ν)=Σ_mν(□_m)² for a finite measure ν on R³, gν is the image of ν under g, ν̌ the image under x↦−x. By [E, (2.1), (2.2)]

(3.1) c∫ν(B(x,ϱ))dν(x) ≤ Q(ν) ≤ C∫ν(B(x,ϱ))dν(x), ∫ν(B(x,Rϱ))dν(x) ≤ CR³Q(ν) for R ≥ 1,

Q(gν) ≤ CQ(ν) if ‖g‖,‖g^{-1}‖ ≤ C₀, Q(ν∗ν″) ≤ CQ(ν), Q(∫ν_ωdP) ≤ ∫Q(ν_ω)dP for probability measures. An *affine p-plane* is a set ξ+V, V∈Gr(p,3); an affine 0-plane is a point.

**3.1 Growth.**

**Proposition 7.** *Let p∈{1,2}, η∈(0,1], κ∈(0,1), ε∈(0,½]. There are k₁∈N and ε₅∈(0,1), depending only on p,η,κ,ε, and for every C₀ ≥ 1 there is ϱ₀>0 with the following property for 0<ϱ ≤ ϱ₀. Let θ₁,…,θ_{k₁} be probability measures on {g∈CO(3): C₀^{-1} ≤ ‖g‖ ≤ C₀} and ν₀ a probability measure on B(0,C₀) with*

(3.2) θ_j{g: |‖g‖−t| ≤ ρ} ≤ ϱ^{-ε₅}ρ^κ, ν₀(E^{(ρ)}) ≤ ϱ^{-ε₅}ρ^η *for all t∈R, ρ∈[ϱ,1] and all affine (p−1)-planes E.*

*Let ν_j be the law of gξ−g′ξ′, where ξ,ξ′,g,g′ are independent, ξ,ξ′ with law ν_{j−1}, g,g′ with law θ_j.*
 (a) *Q(ν_j) ≤ ϱ^{p−ε} for some j∈{0,…,k₁}.*
 (b) *If ν₀(E^{(ϱ^{1−ε})})<ϱ^ε for every affine p-plane E, then Q(ν_j) ≤ ϱ^{p+ε/8} for some j∈{0,…,k₁}.*

*Proof.* This is [E, Proposition 1] for d=3, except that there the second condition in (3.2) is ν₀(B(ξ,ρ)) ≤ ϱ^{-ε₅}ρ^{p−1+η}. For p=1 there is no difference. In general the proof in [E] uses this condition only for the following statement in Step 4 there (𝖠_ϱ is a maximal ϱ-separated subset of the set 𝖠 constructed in Step 2, N₁=#𝖠_ϱ, c₆=ε/(8p)):

(∗) *if W ⊂ R³ is a subspace with dim W ≤ p−1 and b′∈𝖠_ϱ, then ⪅ ϱ^{c₆η−ε₅}N₁ points a′∈𝖠_ϱ satisfy dist(a′−b′,W) ≤ ϱ^{c₆}.*

We derive (∗) from (3.2); everything else in the proof remains unchanged, with ε₅=min(ε₄,c₆η/2) as in [E]. *First,* ν_i(E^{(ρ)}) ≤ Cϱ^{-ε₅}ρ^η for all i ≤ k₁, affine (p−1)-planes E and ρ∈[ϱ,1], where C depends on C₀,k₁: ν_i is the law of gξ−g′ξ′, and for fixed g,g′,ξ′ the condition gξ−g′ξ′∈E^{(ρ)} implies that ξ is in the C₀ρ-neighbourhood of the affine (p−1)-plane g^{-1}(E+g′ξ′); so the claim follows by induction. The same holds for the measure ν′=∫gν_{j−1}dθ_j(g) of Step 1 in [E]. *Second,* the set 𝖠′ in [E, (2.5)] is a union of cubes □_m with ν′(□_m) ⪆ q, and N(𝖠′) ≈ q^{-1}. So N(𝖠′∩E^{(ρ)}) ⪅ q^{-1}ν′(E^{(Cρ)}) ⪅ ϱ^{-ε₅}ρ^ηN(𝖠′). As 𝖠=g₀^{-1}𝖠′ with a conformal matrix g₀, C₀^{-1} ≤ ‖g₀‖ ≤ C₀, the set 𝖠 has the same property. *Third,* choose W⁺ ⊃ W with dim W⁺=p−1, E=b′+W⁺ and ρ=ϱ^{c₆}. The points a′ in (∗) lie in E^{(ρ)}. ∎

**3.2 The multilinear form.** Let X₁,…,X_k∈CO(3) be independent random matrices, C₀^{-1} ≤ ‖X_j‖ ≤ C₀, and let ν,P be probability measures on B(0,C₀). We put

 𝒥(ν;X₁,…,X_k;P)=∫∫|E e^{iM⟨ξ,X₁⋯X_ku⟩}|dν(ξ)dP(u)∈[0,1].

By transposition 𝒥(ν;X₁,…,X_k;P)=𝒥(P;X_k^T,…,X₁^T;ν). We consider the conditions

(3.3) P(|‖X_j‖−t| ≤ ρ) ≤ M^{ε₅}ρ^κ *for all t∈R, ρ∈[M^{-1},1],*
(3.4) ν(B(ξ,ρ)) ≤ M^{ε₅}ρ^η, P(E^{(ρ)}) ≤ M^{ε₅}ρ^η *for all ξ∈R³, all affine lines E and all ρ∈[M^{-1},1].*

As in the proof of Proposition 7, (3.4) is inherited, with an additional factor C, by the law of gξ−g′ξ′ if ξ,ξ′ have the law ν (or P), g,g′ are random elements of CO(3) with C₀^{-1} ≤ ‖g‖,‖g′‖ ≤ C₀, and ξ,ξ′,g,g′ are independent.

*On the notation.* The thresholds M₀ in this section depend also on the parameters η,κ,ε,ε̂,ω of the statements; these are fixed in 4.1 before T is large. The letter κ denotes the exponent in (3.3) here, in Proposition 7 and in Propositions 10 to 13, and the number K/N₀ from 4.1 on. ε″ is a different number in the proof of Proposition 12 and in 4.1, and 𝖼 is a matrix in Proposition 11 and a class in Proposition 12. P is a probability measure on R³ or, with an event as argument, the probability.

**Lemma 8** ([E, Lemma 1]). *Let ν^♭ be the law of X₁^Tξ and ν^{(1)} the law of X₁^Tξ−X₁′^Tξ′, where ξ,ξ′∼ν and X₁′ is a copy of X₁, all independent. Then*
 (i) 𝒥(ν;X₁,…,X_k;P) ≤ 𝒥(ν^♭;X₂,…,X_k;P) ≤ 𝒥(ν^{(1)};X₂,…,X_k;P)^{1/2};
 (ii) 𝒥(ν;X₁,…,X_k;P) ≤ 𝒥(ν∗ν̌;X₁,…,X_k;P)^{1/2}.
*By transposition there are the same inequalities for P, with X_ku−X_k′u′.*

*Proof.* Let g(ζ)=∫e^{i⟨ζ,w⟩}dm(w) with a probability measure m, let ν′ be a probability measure and |σ|=1, σg=|g|. Then ∫|g|dν′=∫(∫σ(ζ)e^{i⟨ζ,w⟩}dν′(ζ))dm(w) ≤ (∫|∫σ(ζ)e^{i⟨ζ,w⟩}dν′(ζ)|²dm(w))^{1/2} ≤ (∫∫|g(ζ−ζ′)|dν′(ζ)dν′(ζ′))^{1/2}. For fixed u use this for g_u(ζ)=E e^{iM⟨ζ,X₂⋯X_ku⟩}, ν′=ν^♭ (note E e^{iM⟨ξ,X₁⋯X_ku⟩}=E_{X₁}g_u(X₁^Tξ)), and for (ii) for g_u(ξ)=E e^{iM⟨ξ,X₁⋯X_ku⟩}, ν′=ν; integrate over u. ∎

**Lemma 9.** *Let H∈M₃, ‖H‖ ≤ C₀, I(H)=∫∫e^{iM⟨ζ,Hu⟩}dν(ζ)dP(u). C depends on C₀.*
 (i) *If |Hu| ≥ ρ₀|u| for all u, ϱ ≤ ρ₀ ≤ 1, then |I(H)| ≤ C(ϱρ₀)^{-3/2}Q(ν)^{1/2}Q(P)^{1/2}.*
 (ii) *Let V∈Gr(1,3), W∈Gr(2,3), ϱ ≤ w ≤ 1, supp ν ⊂ V^{(w)}, supp P ⊂ W^{(w)} and σ=‖P_VHP_W‖>0. Then |I(H)| ≤ Cϱ^{-3}w^{3/2}(ϱ/σ)^{1/2}Q(ν)^{1/2}Q(P)^{1/2}.*
 (iii) *If ν and P are supported on one line through 0 and H=hI, |h| ≥ ρ₀ ≥ ϱ, then |I(H)| ≤ C(ϱρ₀)^{-1/2}Q(ν)^{1/2}Q(P)^{1/2}.*

*Proof.* Let φ ≥ 0 be smooth, ∫φ=1, supported in a small ball B(0,c), with |φ̂(z)| ≥ ½ for |z| ≤ C₀(C₀+1), φ̂(z)=∫φ(x)e^{i⟨x,z⟩}dx. Let φ_ϱ=ϱ^{-3}φ(·/ϱ), F_ν=ν∗φ_ϱ; then ‖F_ν‖₂² ≤ Cϱ^{-3}Q(ν). As Mϱ=1, ∫e^{iM⟨ζ,Hu⟩}F_ν(ζ)dζ=φ̂(Hu)∫e^{iM⟨ζ,Hu⟩}dν(ζ).
(i) So I(H)=∫∫e^{iM⟨ζ,Hu⟩}F_ν(ζ)dζdP″(u), P″=φ̂(H·)^{-1}P, |P″| ≤ 2P. By the Cauchy–Schwarz inequality in ζ (with a Schwartz function that is ≥ 1 on the support of F_ν)
 |I(H)|² ≤ ‖F_ν‖₂²·C_N∫∫(1+M|H(u−u′)|)^{-N}dP(u)dP(u′) ≤ Cϱ^{-3}Q(ν)Σ_{i ≥ 0}2^{-iN}(P⊗P){|u−u′| ≤ 2^iϱ/ρ₀} ≤ Cϱ^{-3}Q(ν)ρ₀^{-3}Q(P)
by (3.1), if N>3. (iii) is the same computation in dimension one.
(ii) Put also F_P=P″∗φ_ϱ, so |F_P| ≤ 2P∗φ_ϱ and ‖F_P‖₂² ≤ Cϱ^{-3}Q(P). Then I(H)=∫∫e^{iM⟨ζ,Hu⟩}F_ν(ζ)φ̂(H^Tζ)^{-1}F_P(u)dζdu. Write ζ=ζ₁+ζ₂∈V⊕V^⊥, u=u₁+u₂∈W⊕W^⊥; on the supports |ζ₂|,|u₂| ≤ 2w. For fixed ζ₂,u₂ the phase M⟨ζ,Hu⟩ is M⟨ζ₁,P_VHP_Wu₁⟩ plus a function of ζ₁ plus a function of u₁. In suitable orthonormal coordinates ζ₁=s, u₁=(t,t₂) we have ⟨ζ₁,P_VHP_Wu₁⟩=σst. The kernel e^{iMσst} on bounded sets has norm ≤ C(ϱ/σ)^{1/2} from L²(W) to L²(V), by Plancherel's theorem in t and the Cauchy–Schwarz inequality in t₂. So the integral over ζ₁,u₁ is ≤ C(ϱ/σ)^{1/2}‖F_ν(·+ζ₂)‖\_{L²(V)}‖F_P(·+u₂)‖_{L²(W)}. We integrate over ζ₂ and u₂, which vary in sets of volume ≤ Cw² and ≤ Cw, with the Cauchy–Schwarz inequality. ∎

(3.5) *If (3.3) holds for X₁,…,X_ℓ, then P(|‖X₁⋯X_ℓ‖−t| ≤ ρ) ≤ CM^{ε₅}ρ^κ for t∈R, ρ∈[M^{-1},1]*, because ‖X₁⋯X_ℓ‖=∏‖X_i‖. *For X,X′∈CO(3) we have |(X−X′)u| ≥ |‖X‖−‖X′‖||u|. If X′ is an independent copy of X=X₁⋯X_k, then 𝒥(ν;X₁,…,X_k;P)² ≤ E|I(X−X′)|* by the Cauchy–Schwarz inequality in (ξ,u).

**Proposition 10 (no heavy line or no heavy plane).** *Let η,κ∈(0,1), ε∈(0,½]. There are k₂∈N and ε₅,ε₆∈(0,1), depending only on η,κ,ε, such that for all C₀,k with k ≥ k₂ and all M ≥ M₀(C₀,k): if X₁,…,X_k satisfy (3.3), ν and P satisfy (3.4), and if*

 ν(E^{(ϱ^{1−ε})})<ϱ^ε for every affine line E, *or* P(E^{(ϱ^{1−ε})})<ϱ^ε for every affine plane E,

*then 𝒥(ν;X₁,…,X_k;P) ≤ M^{-ε₆}.*

*Proof.* Let k₁′ be the largest of the numbers k₁ of Proposition 7 for p∈{1,2} and the parameters ε and ε/16, k₂=2k₁′+1, and let ε₅ be at most the corresponding numbers ε₅ and at most κε/400. Let ν_j be the measures of Proposition 7 for ν and the laws of X₁^T,X₂^T,…, and P_j those for P and the laws of X_k,X_{k−1},…. For ν we use p=1 and for P we use p=2; so (3.4) is the second condition in (3.2). In the first case there are j,j′ ≤ k₁′ with Q(ν_j) ≤ ϱ^{1+ε/8} and Q(P_{j′}) ≤ ϱ^{2−ε/16}, in the second case with Q(ν_j) ≤ ϱ^{1−ε/16} and Q(P_{j′}) ≤ ϱ^{2+ε/8}. In both cases Q(ν_j)Q(P_{j′}) ≤ ϱ^{3+ε/16}. By Lemma 8, 𝒥(ν;X₁,…,X_k;P) ≤ 𝒥(ν_j;X_{j+1},…,X_{k−j′};P_{j′})^{2^{-j−j′}}. Let X=X_{j+1}⋯X_{k−j′}, X′ an independent copy, ρ₀=ϱ^{ε/100}. If |‖X‖−‖X′‖| ≥ ρ₀, then by (3.5) and Lemma 9(i) |I(X−X′)| ≤ C(ϱρ₀)^{-3/2}ϱ^{3/2+ε/32}=Cϱ^{ε/32−3ε/200} ≤ Cϱ^{ε/100}. The opposite event has probability ≤ CM^{ε₅}ρ₀^κ ≤ Cϱ^{κε/200}. So 𝒥(ν_j;…;P_{j′})² ≤ Cϱ^{κε/200}, and the assertion follows. ∎

**Proposition 11 (a line and a plane).** *Let η,κ∈(0,1), ε̂∈(0,¼], a₀=ε̂/20, 0<ω ≤ κε̂/256, ε₅ ≤ κε̂/64, ℓ ≥ 2 and M ≥ M₀(C₀,ℓ,ω,ε̂,κ). Let X₁,…,X_ℓ satisfy (3.3). Let V∈Gr(1,3), W∈Gr(2,3), and let ν,P be probability measures on B(0,C₀) with supp ν ⊂ V^{(w)}, supp P ⊂ W^{(w)}, w=ϱ^{1−a₀}, Q(ν) ≤ ϱ^{1−a₀}, Q(P) ≤ ϱ^{2−a₀}. Then 𝒥(ν;X₁,…,X_ℓ;P) ≤ M^{-ω}, or*

 P(‖P_VX₁⋯X_ℓP_W‖ ≤ ϱ^{1−3ε̂/4}) ≥ ½M^{-2ω}.

*Proof.* Suppose that 𝒥>M^{-ω}. Let X=X₁⋯X_ℓ, and σ=‖P_V(X−X′)P_W‖. If σ ≥ ϱ^{1−ε̂/2}, then by Lemma 9(ii)

 |I(X−X′)| ≤ Cϱ^{-3+(3/2)(1−a₀)+1/2+(1−a₀)/2+(2−a₀)/2}σ^{-1/2}=Cϱ^{1/2−5a₀/2}σ^{-1/2} ≤ Cϱ^{ε̂/4−ε̂/8}=Cϱ^{ε̂/8}.

So by (3.5) P(‖P_V(X−X′)P_W‖ ≤ ϱ^{1−ε̂/2}) ≥ M^{-2ω}−CM^{-ε̂/8} ≥ ω₁′:=½M^{-2ω}, and there is a fixed matrix 𝖼 (a value of P_VX′P_W) with

(3.6) P(‖P_VXP_W−𝖼‖ ≤ ϱ^{1−ε̂/2}) ≥ ω₁′.

*We show that 𝖼 is small.* Let Y₁=X₁, Y₂=X₂⋯X_ℓ, and let 𝒮 be the set of all (y₁,y₂) with ‖P_Vy₁y₂P_W−𝖼‖ ≤ ϱ^{1−ε̂/2}. Let Y₁′,Y₂′ be independent copies. By the Cauchy–Schwarz inequality, used twice, (Y₁,Y₂),(Y₁′,Y₂),(Y₁,Y₂′),(Y₁′,Y₂′) are all in 𝒮 with probability ≥ ω₁′⁴=M^{-8ω}/16. Let ρ₀=ϱ^{ε̂/16}. By (3.5) |‖Y_i‖−‖Y_i′‖| ≤ ρ₀ has probability ≤ CM^{ε₅−κε̂/16} ≤ CM^{-3κε̂/64}, which is <M^{-8ω}/64 for large M, as 8ω ≤ 2κε̂/64. So there are values y₁,y₁′,y₂,y₂′ such that all four pairs are in 𝒮 and |‖y_i‖−‖y_i′‖|>ρ₀ for i=1,2.

Let G=(y₂−y₂′)W∈Gr(2,3); |(y₂−y₂′)u| ≥ ρ₀|u|. For unit vectors v∈V, u∈W we have |⟨y₁^Tv,(y₂−y₂′)u⟩| ≤ 2ϱ^{1−ε̂/2}. So |P_Gy₁^Tv| ≤ 2ϱ^{1−ε̂/2}/ρ₀, that is, y₁^TV ⊂^{Cϱ^{1−ε̂/2}/ρ₀} G^⊥. *Since dim V+dim W=3, dim G^⊥=1=dim V*, and so d(y₁^TV,G^⊥) ≤ Cϱ^{1−ε̂/2}/ρ₀. The same holds for y₁′. Hence d(y₁^TV,y₁′^TV) ≤ Cϱ^{1−ε̂/2}/ρ₀.

Let α=‖P_{y₁^TV}P_{y₂W}‖ and α′=‖P_{y₁′^TV}P_{y₂W}‖, so |α−α′| ≤ Cϱ^{1−ε̂/2}/ρ₀. As the matrices are conformal, ‖P_Vy₁y₂P_W‖=‖y₁‖‖y₂‖α and ‖P_Vy₁′y₂P_W‖=‖y₁′‖‖y₂‖α′. These two matrices differ by ≤ 2ϱ^{1−ε̂/2}. So

 ρ₀α ≤ |‖y₁‖−‖y₁′‖|α ≤ |‖y₁‖α−‖y₁′‖α′|+‖y₁′‖|α−α′| ≤ Cϱ^{1−ε̂/2}/ρ₀,

and α ≤ Cϱ^{1−ε̂/2}ρ₀^{-2}=Cϱ^{1−5ε̂/8}. Hence ‖𝖼‖ ≤ Cϱ^{1−5ε̂/8}, and on the event in (3.6) ‖P_VXP_W‖ ≤ Cϱ^{1−5ε̂/8} ≤ ϱ^{1−3ε̂/4} for large M. ∎

**Proposition 12.** *Let η,κ∈(0,1), ε̂∈(0,¼] and 0<ω ≤ κε̂/256. There are k∈N and ε₅,ε₆,β∈(0,1), depending only on η,κ,ε̂,ω, such that for every C₀ and all M ≥ M₀(C₀) the following holds. Let X₁,…,X_k satisfy (3.3), and let ν₀,P₀ be probability measures on B(0,C₀) that satisfy (3.4). Put*

 𝒱(ν₀)={V∈Gr(1,3): ν₀((ξ+V)^{(ϱ^{1−ε̂})}) ≥ M^{-ω} for some ξ∈R³},
 𝒲(P₀)={W∈Gr(2,3): P₀((ξ+W)^{(ϱ^{1−ε̂})}) ≥ M^{-ω} for some ξ∈R³},
 π=sup{P(‖P_VX₁⋯X_kP_W‖ ≤ ϱ^{1−ε̂}): V∈𝒱(ν₀), W∈𝒲(P₀)} (sup∅=0).

*Then 𝒥(ν₀;X₁,…,X_k;P₀) ≤ M^{-ε₆}+(M^{4ω}π)^β.*

*By transposition the same holds for 𝒥(P₀;X₁,…,X_k;ν₀), with ‖P_WX₁⋯X_kP_V‖ in the definition of π.*

*Proof.* The proof follows [E, Proposition 4]; since the dimensions and the precision are different, we give all steps. *Constants*, chosen in this order. Let a₀=ε̂/20, let k₁ be the larger and ε₅^{(1)} the smaller one of the constants of Proposition 7 for p=1,2 and ε=a₀, and

 a=a₀/(k₁+3), w_j=ϱ^{1−(j+1)a}, ϑ_j=ϱ^{1−(j+1/2)a}, ε″=ε₅^{(1)}/4, ε₂=min(ε″,aη)/8.

Let k₂,ε₅^{(2)},ε₆^{(2)} be the constants of Proposition 10 for ε=ε₂, ε₈=min(ω,a,ε₅^{(1)}/4,ε₅^{(2)}/4,aη/8), and let k₃,ε₅^{(3)},ε₆^{(3)} be the constants of Proposition 10 for ε=ε₈/2. Finally

 ε₇=min(ε₅^{(3)},ε₈)/4, ε₅=¼min(ε₅^{(1)},ε₅^{(2)},ε₅^{(3)},κε̂/16,aη/2), k=2k₁+max(k₂,k₃)+2, β=4^{-(k₁+1)}.

In the proof C depends on C₀ and all these constants, and M is large in terms of them.

*Step 0: lines in ν₀ and planes in P₀.* 𝒥 is the integral of a fixed non-negative function with respect to ν₀⊗P₀, hence additive in both measures. As long as this is possible we choose disjoint Borel sets D₁,D₂,… of the form D_i=E_i^{(ϱ^{1−a/2})}∩B(0,C₀)∖(D₁∪…∪D_{i−1}) with ν₀(D_i) ≥ ϱ^{ε₈}, E_i=ξ_i+V_i an affine line. The procedure ends. For the rest R=B(0,C₀)∖∪D_i we have ν₀(R∩E^{(ϱ^{1−a/2})})<ϱ^{ε₈} for every affine line E. If ν₀(R) ≤ ϱ^{ε₇}, the part of 𝒥 that belongs to R is ≤ ϱ^{ε₇}. Otherwise ν₀(R)^{-1}ν₀|\_R satisfies the first condition in (3.4) with ε₅+ε₇ ≤ ε₅^{(3)} in the place of ε₅, and it gives mass <ϱ^{ε₈−ε₇} ≤ ϱ^{ε₈/2} to E^{(ϱ^{1−ε₈/2})}; so Proposition 10 shows that this part is ≤ M^{-ε₆^{(3)}}. In the same way we choose D′\_{i′} and affine planes E′\_{i′}=ξ′\_{i′}+W_{i′} for P₀; with the rest R′=B(0,C₀)∖∪D′\_{i′} we have 𝒥(ν₀;X₁,…,X_k;P₀|\_{R′}) ≤ ϱ^{ε₇}+M^{-ε₆^{(3)}} by the second alternative in Proposition 10. By additivity and positivity 𝒥(ν₀;…;P₀) ≤ 𝒥(ν₀|\_R;…;P₀)+𝒥(ν₀;…;P₀|\_{R′})+Σ_{i,i′}𝒥(ν₀|\_{D_i};…;P₀|\_{D′\_{i′}}). So with the normalised restrictions ν_i of ν₀ to D_i and P_{i′} of P₀ to D′_{i′}

(3.7) 𝒥(ν₀;X₁,…,X_k;P₀) ≤ 2M^{-ε₇}+2M^{-ε₆^{(3)}}+max_{i,i′}𝒥(ν_i;X₁,…,X_k;P_{i′}).

As ε₈ ≤ ω and ϱ^{1−a/2} ≤ ϱ^{1−ε̂}, we have V_i∈𝒱(ν₀), W_{i′}∈𝒲(P₀). By Lemma 8(ii), used for both measures,

(3.8) 𝒥(ν_i;X₁,…,X_k;P_{i′}) ≤ 𝒥(ν_i⁰;X₁,…,X_k;P_{i′}⁰)^{1/4}, ν_i⁰=ν_i∗ν̌_i, P_{i′}⁰=P_{i′}∗P̌_{i′}.

ν_i⁰ and P_{i′}⁰ are supported in V_i^{(w₀)} and W_{i′}^{(w₀)}, neighbourhoods of *linear* subspaces, and satisfy (3.4) with CM^{ε₈+ε₅} in the place of M^{ε₅}. We fix i,i′.

*Step 1: a tree for ν_i⁰.* Here p=1; we write p, because Step 2 is the same with p=2. A vertex of level j∈{0,…,k₁} is a pair (V,ν), V∈Gr(p,3), ν a probability measure with

(3.9) supp ν ⊂ V^{(w_j)}∩B(0,C), ν(E^{(ρ)}) ≤ CM^{ε₈+ε₅}ρ^η *for all affine (p−1)-planes E and ρ∈[ϱ,1].*

The root is (V_i,ν_i⁰). (V,ν) is a *leaf* if Q(ν) ≤ ϱ^{p−a₀}. Let (V,ν) be a vertex of level j that is not a leaf. As long as this is possible we choose disjoint *classes*: sets 𝖼 of values of X_{j+1} with P(X_{j+1}∈𝖼) ≥ ϱ^{ε″}, consisting of all values x with d(x^TV,V_𝖼) ≤ ϑ_{j+1} for some fixed V_𝖼∈Gr(p,3) which are not in the classes chosen before. Let ∗ be the set of the remaining values, so P(X_{j+1}∈∗, d(X_{j+1}^TV,V′) ≤ ϑ_{j+1})<ϱ^{ε″} for all V′∈Gr(p,3). For a class 𝖼 let ν^{(𝖼)} be the law of X^Tξ−X′^Tξ′, where X,X′ have the law of X_{j+1} under the condition X_{j+1}∈𝖼, ξ,ξ′∼ν, all independent. For x∈𝖼 and ξ∈V^{(w_j)}, |ξ| ≤ C, dist(x^Tξ,V_𝖼) ≤ C₀w_j+Cϑ_{j+1}. So (V_𝖼,ν^{(𝖼)}) satisfies (3.9) with j+1 for j. The children of (V,ν) are the pairs (V_𝖼,ν^{(𝖼)}).

*Every vertex of level k₁ is a leaf.* The measures along a branch arise as in Proposition 7 from θ_j=law of X_j^T under the condition X_j∈𝖼_j. By (3.3), θ_j{|‖g‖−t| ≤ ρ} ≤ ϱ^{-ε″−ε₅}ρ^κ, and ε″+ε₅,ε₈+ε₅ ≤ ε₅^{(1)}/2. So Proposition 7(a) with ε=a₀ applies, and gives a leaf among the levels 0,…,k₁ of the branch; the vertices before the last one are not leaves. A vertex that is not a leaf may have no classes; then (3.10) below holds with an empty sum.

*Recursion.* Let P be a probability measure on B(0,C) which satisfies the second condition in (3.4) with CM^{ε₈+ε₅} in the place of M^{ε₅}, let m ≤ k and let (V,ν) be a vertex of level j, not a leaf, with m−j−1 ≥ k₂. By conditioning on the class of X_{j+1}, Lemma 8(i) and the Cauchy–Schwarz inequality

(3.10) 𝒥(ν;X_{j+1},…,X_m;P) ≤ e₀+(Σ_𝖼P(𝖼)𝒥(ν^{(𝖼)};X_{j+2},…,X_m;P))^{1/2}, e₀=ϱ^{ε″/2}+M^{-ε₆^{(2)}},

𝖼 running through the classes ≠∗. We have to show that the contribution of ∗ is ≤ e₀. We may assume P(∗)>ϱ^{ε″/2}. Let X have the law of X_{j+1} under the condition X_{j+1}∈∗, let ν^♭ be the law of X^Tξ, ξ∼ν; by Lemma 8(i) the contribution is ≤ 𝒥(ν^♭;X_{j+2},…,X_m;P). Let E=ξ₀+V′ be an affine p-plane. The event d(X^TV,V′) ≤ ϑ_{j+1} has probability ≤ ϱ^{ε″/2}. If x is a value of X with d(x^TV,V′)>ϑ_{j+1}, let α be a unit vector in x^TV with |P_{V′^⊥}α|=‖P_{V′^⊥}|\_{x^TV}‖>ϑ_{j+1}, a maximal singular vector. If ξ,ξ₁∈V^{(w_j)} are such that x^Tξ,x^Tξ₁∈E^{(w_j)}, and v,v₁ are their projections to V, then |P_{V′^⊥}x^T(v−v₁)| ≤ Cw_j, and so |⟨x^T(v−v₁),α⟩| ≤ Cw_j/ϑ_{j+1}=Cϱ^{a/2}. So all these ξ lie in the Cϱ^{a/2}-neighbourhood of one affine (p−1)-plane, and by (3.9) they have ν-measure ≤ CM^{ε₈+ε₅}ϱ^{aη/2} ≤ Cϱ^{aη/4}. Hence ν^♭(E^{(ϱ^{1−ε₂})}) ≤ ν^♭(E^{(w_j)}) ≤ ϱ^{ε″/2}+Cϱ^{aη/4}<ϱ^{ε₂}. ν^♭ satisfies the condition for ν in (3.4) with CM^{ε₈+ε₅} ≤ M^{ε₅^{(2)}}, and Proposition 10 gives 𝒥(ν^♭;X_{j+2},…,X_m;P) ≤ M^{-ε₆^{(2)}}.

*Iteration.* For a leaf λ reached through the classes 𝖼₁,…,𝖼_j let j(λ)=j, P(λ)=∏P(𝖼_i), and let (V_λ,ν_λ) be the pair. As Σ_λP(λ) ≤ 1, induction with (3.10), (x+y)^{1/2} ≤ x^{1/2}+y^{1/2} and Hölder's inequality Σ_𝖼P(𝖼)x_𝖼^θ ≤ (Σ_𝖼P(𝖼)x_𝖼)^θ (0<θ ≤ 1) give, if m ≥ k₁+k₂,

(3.11) 𝒥(ν_i⁰;X₁,…,X_m;P) ≤ k₁e₀^{2^{-k₁}}+(Σ_λP(λ)𝒥(ν_λ;X_{j(λ)+1},…,X_m;P))^{2^{-k₁}}.

*Step 2: a tree for P_{i′}⁰.* In the same way, with p=2, we define a tree with root (W_{i′},P_{i′}⁰), using X_k,X_{k−1},… and the planes X_kW,… in the place of X₁^T,X₂^T,…; here (3.9) is the condition on affine lines, and for the contribution of ∗ we use the second alternative in Proposition 10. This tree does not depend on the first one. Its leaves λ′ have the pairs (W_{λ′},P_{λ′}) and levels j′(λ′). For each leaf λ of the first tree we apply the transposed form of (3.11) with ν_λ in the place of P; the number of remaining matrices is always ≥ k−2k₁ ≥ k₂. Together with (3.11) for m=k, P=P_{i′}⁰, and Hölder's inequality we get

(3.12) 𝒥(ν_i⁰;X₁,…,X_k;P_{i′}⁰) ≤ Ce₀^{4^{-k₁}}+(Σ_{λ,λ′}P(λ)P(λ′)𝒥_{λλ′})^{4^{-k₁}}, 𝒥_{λλ′}=𝒥(ν_λ;X_{j(λ)+1},…,X_{k−j′(λ′)};P_{λ′}).

*Step 3: pairs of leaves.* By (3.9), w_j ≤ ϱ^{1−(k₁+1)a} ≤ ϱ^{1−a₀}, and the definition of a leaf, Proposition 11 applies to 𝒥_{λλ′}. So 𝒥_{λλ′} ≤ M^{-ω}, or the pair is *bad*, that is, P(‖P_{V_λ}X_{j(λ)+1}⋯X_{k−j′(λ′)}P_{W_{λ′}}‖ ≤ ϱ^{1−3ε̂/4}) ≥ ½M^{-2ω}. For a bad pair let 𝓔_{λλ′} be the event that this norm is ≤ ϱ^{1−3ε̂/4} and that X₁,…,X_{j(λ)} and X_k,…,X_{k−j′(λ′)+1} lie in the classes that lead to λ and λ′. By independence P(𝓔_{λλ′}) ≥ ½M^{-2ω}P(λ)P(λ′), and these events are disjoint. On 𝓔_{λλ′}, for unit vectors v∈V_i, u∈W_{i′}, the vector X_{j(λ)}^T⋯X₁^Tv has distance ≤ Cϑ_{k₁} from a vector of V_λ of length ≤ C, and X_{k−j′(λ′)+1}⋯X_ku has distance ≤ Cϑ_{k₁} from a vector of W_{λ′} of length ≤ C. So

 ‖P_{V_i}X₁⋯X_kP_{W_{i′}}‖ ≤ Cϱ^{1−3ε̂/4}+Cϑ_{k₁} ≤ ϱ^{1−ε̂}.

Hence Σ_{bad}P(λ)P(λ′) ≤ 2M^{2ω}π, and Σ_{λ,λ′}P(λ)P(λ′)𝒥_{λλ′} ≤ M^{-ω}+2M^{2ω}π. We insert this in (3.12), then (3.12) in (3.8) and (3.8) in (3.7), and obtain 𝒥(ν₀;X₁,…,X_k;P₀) ≤ 2M^{-ε₇}+2M^{-ε₆^{(3)}}+Ce₀^β+M^{-ωβ}+(2M^{2ω}π)^β. This proves the claim with a suitable ε₆. ∎

**3.3 Scalars.** The following statement is a form of a theorem of Bourgain; it is close to Bourgain–Dyatlov, arXiv:1704.02909v2, Proposition 3.2. We derive it from Proposition 7.

**Proposition 13.** *Let η,κ∈(0,1). There are k_A∈N and ε₅^A,ε_A∈(0,1), depending only on η,κ, such that for every C₀ and all M ≥ M₀(C₀): if ζ₁,…,ζ_{k_A} are independent random variables in [C₀^{-1},C₀] with P(|ζ_j−t| ≤ ρ) ≤ M^{ε₅^A}ρ^κ for t∈R, ρ∈[M^{-1},1], and ν,P are probability measures on [−C₀,C₀] which give mass ≤ M^{ε₅^A}ρ^η to every interval of length ρ∈[M^{-1},1], then* ∫∫|E e^{iMξζ₁⋯ζ_{k_A}u}|dν(ξ)dP(u) ≤ M^{-ε_A}.

*Proof.* We identify R with a line through 0 in R³ and ζ_j with ζ_jI∈CO(3). Let k₁,ε₅ be the constants of Proposition 7 for p=1 and ε=1/8, k_A=2k₁+1, ε₅^A=min(ε₅,κ/8)/2. As in the proof of Proposition 10 there are j,j′ ≤ k₁ with Q(ν_j),Q(P_{j′}) ≤ ϱ^{7/8}; these measures live on the same line. Let X=ζ_{j+1}⋯ζ_{k_A−j′}, X′ an independent copy and ρ₀=ϱ^{1/4}. If |X−X′| ≥ ρ₀, then |I(X−X′)| ≤ C(ϱρ₀)^{-1/2}ϱ^{7/8}=Cϱ^{1/4} by Lemma 9(iii). The opposite event has probability ≤ CM^{κ/16}ϱ^{κ/4} ≤ Cϱ^{κ/8}. So the integral for ν_j,P_{j′} is ≤ Cϱ^{κ/16}, and Lemma 8 gives the claim. ∎

## 4. Words, paths and classes

**4.1 The constants.** Let 0<δ₀ ≤ 1 and δ₀ ≤ δ ≤ 3/2. We choose, in this order and depending *only on* δ₀:

- κ₁=δ₀/1080 (Proposition 6); k_A,ε₅^A,ε_A from Proposition 13 for η=δ₀/3, κ=κ₁;
- ε′=min(ε_A,ε₅^A,1)/400, ε̂=ε′/100, c₃=ε′/8, c₅=ε′/32, ε″=6ε̂+c₃+2c₅ (<ε′/2);
- ω₁=ε′δ₀/2000, ω=ε̂ω₁/40; k_B,ε₅^B,ε₆^B,β from Proposition 12 for η=ω₁/2, κ=κ₁, ε̂, ω. (Note that ω ≤ κ₁ε̂/256.)
- q∈N so large that b₁:=(1−ε′)(4/5)^{q−1} ≤ ½min(ε₅^B/4,ω); 𝖡={b₁,…,b_q}, b_i=(1−ε′)(4/5)^{q−i}. So b_q=1−ε′ and b_i=(4/5)b_{i+1};
- a rational number κ∈(0,1) with κ ≤ 1/(100(k_A+k_B+2));
- N₀∈N with K:=κN₀∈N and 1/N₀ ≤ 10^{-3}ε′δ₀κb₁min(ε₅^B,ω)/(k_B+2).

Let T ≥ 1 be large and r=T^{-1/N₀}, ϱ=r^K=T^{-κ}, M=ϱ^{-1}. C,c may depend on Γ and all these constants, but not on T; T is always supposed to be large in terms of them.

**4.2 Words.** By (1.3) the balls B(p_γ,C₁r) of the γ∈Γ∖{1} with r/C₁ ≤ λ_γ ≤ C₁r cover Λ. Let S be a maximal set of such γ with |p_a−p_b| ≥ r for different a,b∈S. Then the balls B(p_a,(C₁+1)r), a∈S, cover Λ, and every ball of radius Cr contains ≤ C of the points p_a. Let φ∈C_c^∞(B(0,C₁+3)), 0 ≤ φ ≤ 1, φ=1 on B(0,C₁+2), φ_a=φ((·−p_a)/r), Φ=Σ_aφ_a, ψ_a=φ_ah(Φ) with h∈C^∞(R), h ≥ 0, bounded with all derivatives, h(t)=1/t for t ≥ ½. Then

(4.1) Σ_{a∈S}ψ_a=1 in the r-neighbourhood of Λ, 0 ≤ ψ_a ≤ C, |∇ψ_a| ≤ C/r, supp ψ_a ⊂ B(p_a,(C₁+3)r).

Let w_a=ψ_a∘a. If a(x)∈supp ψ_a, then |x−q_a|=λ_a/|a(x)−p_a| ≥ 4c₂ for some c₂>0 by (1.2). So w_a=0 on B(q_a,4c₂), and |w_a|,|∇w_a| ≤ C on R³. We may take c₂ as small as we like, depending on Γ.

A *word* of length m is a sequence (e₁,…,e_m)∈S^m with |p_{e_{i+1}}−q_{e_i}| ≥ c₂ for 1 ≤ i<m; if we only know that these numbers are ≥ c₂/3, we speak of a *weak word*. All words have length ≤ 3N₀. We do not distinguish in notation between a word and the product of its letters. By (1.5) and induction, for T large and every weak word 𝐞=(e₁,…,e_m), 1 ≤ m′ ≤ m:

(4.2) 𝐞≠1, cr^m ≤ λ_𝐞 ≤ Cr^m, |p_𝐞−p_{e₁⋯e_{m′}}| ≤ Cr^{m′}, |q_𝐞−q_{e_{m−m′+1}⋯e_m}| ≤ Cr^{m′}.

(4.3) *Every γ∈Γ is the product of ≤ C weak words of length m.* Indeed e₁ is one of the ≤ C elements of S with |p_{e₁}−p_γ| ≤ Cr; then consider e₁^{-1}γ. So by (1.3) the number of the weak words 𝐞 of length m with |p_𝐞−x| ≤ ρ is ≤ C(ρr^{-m})^δ for ρ ≥ r^m; the same holds for q_𝐞. The balls B(p_𝐞,C′r^m) of all weak words 𝐞 of length m have mass ≥ cr^{mδ} and bounded overlap; the same holds for B(q_𝐞,C′r^m). *If c₂ is small, then for all x,y∈B₀ and 1 ≤ m ≤ 3N₀ there are ≥ cr^{-mδ} words 𝐞=(e₁,…,e_m) with |p_{e₁}−y| ≥ c₂ and |q_{e_m}−x| ≥ c₂.* Indeed, by (1.4) and (1.3) there is c₀ independent of c₂ such that for every z∈B₀ and small c₂ at least c₀r^{-δ} elements e∈S have |p_e−z| ≥ c₂, and |q_e−x|<c₂ holds for at most Cc₂^δr^{-δ} ≤ ½c₀r^{-δ} of them; choose e₁,e₂,…,e_m successively.

**4.3 Paths.** Let n=3N₀. A *path* is a pair (y;𝐞) of a point y∈Λ and a word 𝐞=(e₁,…,e_n) with |y−p_{e₁}| ≥ c₂. For a set 𝒬 of paths (with Borel sections) let |𝒬|=r^{nδ}∫#{𝐞:(y;𝐞)∈𝒬}dμ(y); so |𝒬| ≤ C. For 0 ≤ i ≤ 2N₀ we define the *forward point* X_i=p_{e_{i+1}⋯e_{i+K}} and the *backward point*

 Y_i=q_{e_{i−K+1}⋯e_i} (i ≥ K), Y_i=(e₁⋯e_i)^{-1}(y) (i<K; Y₀=y).

By (1.2), applied to (e₁⋯e_i)^{-1}, and (4.2)

(4.4) |(e₁⋯e_i)^{-1}(y)−q_{e₁⋯e_i}| ≤ Cr^i (i ≥ 1), |Y_i−(e₁⋯e_i)^{-1}(y)| ≤ Cϱ, |X_i−p_{e_{i+1}⋯e_n}| ≤ Cϱ,
 |X_i−e_{i+1}(X_{i+1})| ≤ Cϱ, |Y_{i+1}−e_{i+1}^{-1}(Y_i)| ≤ Cϱ, |X_i−Y_i|,|Y_i−p_{e_{i+1}}| ≥ c₂/2, |X_i−q_{e_i}| ≥ c₂/2 (i ≥ 1).

(For the second line: e_{i+1} and e_{i+1}^{-1} contract by a factor ≤ Cr near X_{i+1} and Y_i, and the points are determined up to Cr^{K−1} by K−1 of the letters.)

**Lemma 14.** *Let 0 ≤ i ≤ 2N₀, e∈S, and let A,A′ ⊂ R³ be Borel sets. The set of the paths with Y_i∈A and X_i∈A′ has measure ≤ Cμ(A^{(Cϱ)})μ(A′^{(Cϱ)}), and the set of the paths with e_{i+1}=e and Y_i∈A has measure ≤ Cr^δμ(A^{(Cϱ)}).*

*Proof.* By (4.3) there are ≤ Cr^{-mδ} words of length m, and ≤ Cϱ^{-δ}μ(A^{(Cϱ)}) words 𝐤 of length K with p_𝐤∈A, or with q_𝐤∈A. This proves the claims for i ≥ K. Let i<K, l=e₁⋯e_i, y′=l^{-1}(y). By (1.1) ∫1[l^{-1}y∈A,|y−p_{e₁}| ≥ c₂]dμ(y)=∫_A1[|ly′−p_{e₁}| ≥ c₂]|l′(y′)|^δdμ(y′). Here |l′(y′)|=|y−p_l|²/λ_l ≤ Cr^{-i} and |y′−q_l| ≤ Cr^i, so for given y′ there are ≤ C such words l by (4.3). Hence r^{iδ}Σ_l∫1[…]dμ(y) ≤ Cμ(A). The remaining letters are counted as before. ∎

**4.4 Heavy subspaces; the bits.** For w∈(0,1) let

 H_w={L∈Gr(3,5): μ(L^{[w]}) ≥ w^{ω₁}}.

The sets L^{[w]} are closed, so L↦μ(L^{[w]}) is upper semicontinuous and H_w is compact. For a path, 0 ≤ i ≤ 2N₀ and b∈𝖡, w=ϱ^b, let

- π_{i,b}=1 if there is L∈H_w with X_i,Y_i∈L^{[w]}, and π_{i,b}=0 otherwise ("*the time i is pure*, or *not pure*, at the scale w");
- for i<2N₀ and b∈{b₁,b_q}: χ_{i,b}=1 if there are L,L′∈H_w with X_i,Y_i∈L^{[w]}, X_{i+1},Y_{i+1}∈L′^{[w]} and d(L,ẽ_{i+1}L′) ≥ w^{1−ε′/2}, and χ_{i,b}=0 otherwise.

By compactness these are Borel functions of y for fixed 𝐞. The paths with given values of all bits form a *class*; there are ≤ C classes.

**Lemma 15.** *Let 0 ≤ i ≤ 2N₀. (N1) The paths with π_{i,b_{m+1}}=1 and π_{i,b_m}=0 for some m<q have measure ≤ Cϱ^{b₁ω₁/2}. (N2) The paths with χ_{i,b}=1 have measure ≤ Cϱ^{b₁ε′δ₀/24} (b∈{b₁,b_q}, i<2N₀).*

*Proof.* (N1) Let w=ϱ^{b_{m+1}}, so ϱ^{b_m}=w^{4/5}, and s=w^{9/10}. Let 𝓛 be a maximal subset of H_w with mutual distances ≥ s. As C₂(w/s)^{δ/3} ≤ w^{δ₀/40} ≤ w^{2ω₁}/16, Lemma 3(b) gives #𝓛 ≤ 2w^{-ω₁}. If π_{i,b_{m+1}}=1, there is L∈𝓛 with X_i,Y_i∈L^{[Cs]} ⊂ L^{[w^{4/5}/2]}. If also π_{i,b_m}=0, then L∉H_{w^{4/5}}, that is, μ(L^{[w^{4/5}]})<w^{4ω₁/5}. By Lemma 14 the measure in question is ≤ C#𝓛·w^{8ω₁/5} ≤ Cw^{3ω₁/5}, and w ≤ ϱ^{b₁}.

(N2) Let w=ϱ^b, s=w^{1−ε′/4} and let 𝓛 be a maximal subset of H_w with mutual distances ≥ s. Now C₂(w/s)^{δ/3} ≤ Cw^{ε′δ₀/12} ≤ w^{2ω₁}/16, so #𝓛 ≤ 2w^{-ω₁}. By the choice of N₀, r^{-2}=ϱ^{-2/(κN₀)} ≤ ϱ^{-b₁ε′/16} ≤ w^{-ε′/16}. If χ_{i,b}=1 with L,L′, let L₀,L₀′∈𝓛, d(L,L₀),d(L′,L₀′) ≤ s, and e=e_{i+1}. The map ẽ satisfies ‖ẽ‖‖ẽ^{-1}‖ ≤ Cr^{-2}; so d(ẽL′,ẽL₀′) ≤ Cr^{-2}s and d(L₀,ẽL₀′) ≥ w^{1−ε′/2}−Cr^{-2}s ≥ ½w^{1−ε′/2}. We have Y_i∈L₀^{[Cs]}, Y_{i+1}∈L₀′^{[Cs]}. By (1.6) 𝐯(e(z))=|e′(z)|ẽ𝐯(z), and for z=e^{-1}(Y_i) we have |e′(z)| ≤ C/r and |z−Y_{i+1}| ≤ Cϱ; so 𝐯(Y_i) has distance ≤ Cr^{-2}s from ẽL₀′. By (1.7)(ii) Y_i∈S₁^{[ϵ]} with ϵ=Cr^{-2}s/w^{1−ε′/2} ≤ Cw^{3ε′/16} and a two-dimensional subspace S₁ that depends only on e,L₀,L₀′. By Lemma 14 and Lemma 1(a) the measure is ≤ Σ_{L₀,L₀′}Σ_eCr^δϵ^{δ₀/3} ≤ Cw^{-2ω₁+ε′δ₀/16} ≤ Cw^{ε′δ₀/24}, because #S ≤ Cr^{-δ}. ∎

A class is called *negligible* if it has a bit χ_{i,b}=1, or bits π_{i,b_{m+1}}=1, π_{i,b_m}=0. If a class is not negligible and π_{i,b₁}=0, then π_{i,b}=0 for all b∈𝖡.

**4.5 Bilinear forms.** Let 0 ≤ i₁<i₂ ≤ 2N₀, i₂−i₁ ≥ 2K+2. We write 𝐞=(l,𝐦,R) with l=(e₁,…,e_{i₁}), 𝐦=(e_{i₁+1},…,e_{i₂}), R=(e_{i₂+1},…,e_n). The bits π_{i,b},χ_{i,b} depend only on the letters e_{i′} with i−K+1 ≤ i′ ≤ i+K+1, and on y if i<K (then only on y and e_{i′} with i′ ≤ i+K+1). So each bit is a function of (y,l,𝐦) or a function of (𝐦,R). As 𝐦 is not empty, each of the conditions |y−p_{e₁}| ≥ c₂ and |p_{e_{i+1}}−q_{e_i}| ≥ c₂ on a path also concerns only (y,l,𝐦) or only (𝐦,R). So every class has the form

 𝒬={(y;l,𝐦,R): (y,l,𝐦)∈𝒬^-, (𝐦,R)∈𝒬^+}.

For a word 𝐦 let

 Y(𝐦)={l^{-1}(y): (y,l,𝐦)∈𝒬^-}, X(𝐦)={x∈Λ: |x−p_R| ≤ C₃r^{n−i₂} for some R with (𝐦,R)∈𝒬^+},

where C₃ is a constant that will be fixed in Section 8, depending only on Γ and the constants in 4.1. For x∈X(𝐦), y′∈Y(𝐦) we have |x−q_𝐦| ≥ c₂/2, |y′−p_𝐦| ≥ c₂/2. Let

(4.5) 𝒮(𝒬;i₁,i₂)=sup Σ_𝐦r^{(i₂−i₁)δ}|∫∫α_𝐦(y′)β_𝐦(x)e^{2iTλ_𝐦⟨J(y′−p_𝐦),O_𝐦J(x−q_𝐦)⟩}dμ(y′)dμ(x)|,

where 𝐦 runs through all words of length i₂−i₁ and the supremum is over all Borel functions with |α_𝐦| ≤ 1_{Y(𝐦)}, |β_𝐦| ≤ 1_{X(𝐦)}. As in the proof of Lemma 14, r^{i₁δ}Σ_l∫1[(y,l,𝐦)∈𝒬^-]dμ(y) ≥ cμ(Y(𝐦)), since |l′(y′)|=|y−p_l|²/λ_l ≥ cr^{-i₁}; and r^{(n−i₂)δ}#{R:(𝐦,R)∈𝒬^+} ≥ cμ(X(𝐦)). So

(4.6) 𝒮(𝒬;i₁,i₂) ≤ Σ_𝐦r^{(i₂−i₁)δ}μ(Y(𝐦))μ(X(𝐦)) ≤ C|𝒬|.

**Proposition 16 (main estimate).** *There is ε\*>0, depending only on δ₀, such that for every class 𝒬 and all T ≥ T₀(Γ,δ₀) there are 0 ≤ i₁ ≤ N₀+K, i₁<i₂ ≤ 2N₀−1, i₂−i₁ ≥ N₀−2K, with 𝒮(𝒬;i₁,i₂) ≤ T^{-ε\*}.*

*Proof, up to Propositions 19 and 20 below.* If 𝒬 is negligible, we take i₁=0,i₂=N₀ and use (4.6) and Lemma 15. Let 𝒬 be not negligible.

*Case 1: π_{i,b₁}=1 for all 0 ≤ i ≤ N₀.* We take (i₁,i₂)=(0,N₀−⌈2b₁K⌉) and use Proposition 20 with w=ϱ^{b₁}.

*Case 2: otherwise.* Let u∈[0,N₀] be the smallest number with π_{u,b₁}=0; so π_{u,b}=0 for all b∈𝖡. Let v=u+N₀−K.

*Case 2a: there is j∈[u+K,v] with π_{j,b_q}=0.* We take (i₁,i₂)=(u,v) and use Proposition 19.

*Case 2b: π_{j,b_q}=1 for all j∈[u+K,v].* We take (i₁,i₂)=(u+K,v) and use Proposition 20 with w=ϱ^{b_q}=ϱ^{1−ε′}. ∎

*Remark.* In Case 2 the points y′∈Y(𝐦) do not concentrate near circles through p_𝐦, seen from the time u; in Case 1 and Case 2b everything takes place near circles, and the estimate becomes one-dimensional. In Case 2b we cannot start at u, because for u ≤ i<u+K the circles seen at the time i are not determined with the precision ϱ^{1−ε′}.

## 5. Heavy planes and heavy circles that are compatible

In this section m=N₀−K, and 𝐦=(e₁,…,e_m) is a *weak word*; 𝐤=(e₁,…,e_K) consists of its first K letters. The section prepares the use of Proposition 12 in Case 2a. There the points y′ on the left side may be concentrated near a plane, *after the inversion J*, and the points x on the right side near a line, that is, near a circle. We show: if the word 𝐦 maps the direction of the line to the normal of the plane, for a proportion of the words and points which is not very small, then, outside a set of small measure, all times between K and m are pure.

**5.1 The left side.** For a weak word 𝐤 of length K let

 Y(𝐤)={y′∈Λ: |y′−p_𝐤| ≥ c₂/3, and y′∉L^{[w/2]} for all w=ϱ^b, b∈𝖡, and all L∈H_w with p_𝐤∈L^{[w]}}.

**Lemma 17.** *For every affine line E ⊂ R³ and ρ∈[ϱ,1]: μ{y′∈Y(𝐤): J(y′−p_𝐤)∈E^{(ρ)}} ≤ CM^{b₁}ρ^{ω₁/2}.*

*Proof.* Let E=z₀+Re, p=p_𝐤 and L=span(𝐯(p),D_pe,D_pz₀+𝐨)∈Gr(3,5). For y′ in the set let z=J(y′−p); |z| ≤ C and |z|^{-1}=|y′−p| ≤ C. By (1.6)(iii), |z|²𝐯(y′)=|z|²𝐯(p)+D_pz+𝐨 has distance ≤ Cρ from L. So y′∈L^{[C₄ρ]}, and 𝐯(p)∈L. If 2C₄ρ>ϱ^{b₁}, the claim is trivial. Otherwise let i be the largest index with ϱ^{b_i} ≥ 2C₄ρ and w=ϱ^{b_i}. If the set is not empty, then L∉H_w, and its mass is ≤ μ(L^{[w]})<w^{ω₁}. If i<q, then w=(ϱ^{b_{i+1}})^{4/5}<(2C₄ρ)^{4/5}; if i=q, then w=ϱ^{1−ε′} ≤ ρ^{1−ε′}. In both cases w^{ω₁} ≤ Cρ^{ω₁/2}. ∎

Let 𝔑(𝐤) ⊂ S² be a maximal set of unit vectors n̂ with mutual distances |·|_± ≥ ϱ^{1−2ε̂} such that

(5.1) μ{y′∈Y(𝐤): J(y′−p_𝐤)∈(ξ+n̂^⊥)^{(2ϱ^{1−ε̂})}} ≥ M^{-2ω} for some ξ∈R³,

and let 𝔏 ⊂ Gr(3,5) be a maximal set with mutual distances ≥ ϱ^{1−3ε̂} such that μ(L^{[ϱ^{1−2ε̂}]}) ≥ M^{-2ω} for L∈𝔏. *Then*

(5.2) #𝔑(𝐤) ≤ 2M^{2ω}, #𝔏 ≤ 2M^{2ω}.

For 𝔏 this is Lemma 3(b), as (ϱ^{ε̂})^{δ₀/3} is much smaller than M^{-4ω}. For 𝔑(𝐤): the intersection of two slabs in (5.1) with |n̂−n̂′|_± ≥ ϱ^{1−2ε̂} lies in E^{(Cϱ^{ε̂})} for an affine line E. By Lemma 17 the corresponding set of y′ has mass ≤ CM^{b₁}ϱ^{ε̂ω₁/2}=CM^{b₁−20ω} ≤ M^{-4ω}/16. Now argue as in the proof of Lemma 3(b).

**5.2 The set 𝓞.** Let 𝐦 be a weak word of length m, n̂∈𝔑(𝐤), and x∈Λ with |x−q_𝐦| ≥ c₂/4. For K ≤ i ≤ m let l_i=e₁⋯e_i, R_i=e_{i+1}⋯e_m (R_m=1), and

(5.3) y_i=q_{l_i}, x_i=R_i(x), n_i=O_{l_i}^{-1}n̂, L_i=F(y_i,Rn_i)+R𝐯(x_i)∈Gr(3,5).

By (4.2) |x_i−y_i| ≥ c₂/5, |x_i−p_{e_{i+1}}|,|y_{i+1}−q_{e_{i+1}}| ≤ Cr and |x_{i+1}−q_{e_{i+1}}|,|y_i−p_{e_{i+1}}| ≥ c₂/5 for large T.

(5.4) *Let e=e_{i+1}, K ≤ i<m. Then ẽL_{i+1}=L_i. More generally, if 𝐯(y_{i+1})∈L∈Gr(3,5) and dir(L,y_{i+1}) is defined, then 𝐯(y_i)∈ẽL and |dir(ẽL,y_i)−n_i|\_±=|dir(L,y_{i+1})−n_{i+1}|_±.*

Indeed y_{i+1}=e^{-1}(y_i) and x_i=e(x_{i+1}). By Lemma 4(a) dir(ẽL,y_i)=O_eR_{y_{i+1}−q_e}dir(L,y_{i+1}). By (1.2) y_i−p_e is a multiple of O_e(y_{i+1}−q_e), so O_eR_{y_{i+1}−q_e}=R_{y_i−p_e}O_e. By (1.5) O_{l_{i+1}}=O_{l_i}R_{p_e−y_i}O_e, so n_{i+1}=O_e^{-1}R_{p_e−y_i}n_i and O_eR_{y_{i+1}−q_e}n_{i+1}=n_i. This proves the second claim, and the first one follows, since L_i is determined by 𝐯(y_i), n_i and 𝐯(x_i).

*So the angle at y_i is transported without any loss.* Let 𝓞 be the set of all (𝐦,n̂,L,x), where 𝐦 is a weak word of length m, n̂∈𝔑(𝐤), L∈𝔏, x∈Λ, |x−q_𝐦| ≥ c₂/4, and

(5.5) d(L_m,L) ≤ ϱ^{1−4ε̂}.

For 𝓞′ ⊂ 𝓞 let |𝓞′|=r^{mδ}Σ_{𝐦,n̂,L}μ{x: (𝐦,n̂,L,x)∈𝓞′}.

**Proposition 18.** *There is a set 𝓞_exc ⊂ 𝓞 with |𝓞_exc| ≤ CM^{-ω₁/5} such that for every (𝐦,n̂,L,x)∈𝓞∖𝓞_exc and every i with K ≤ i ≤ m there is L′∈Gr(3,5) with*

 μ(L′^{[ϱ^{1−ε″}]}) ≥ ϱ^{ω₁/2} and x_i,y_i∈L′^{[ϱ^{1−ε″}]}.

*Proof.* Let h₂=ϱ^{ω₁/2}, c₄=c₃−2c₅=ε′/16. Fix i, K ≤ i<m. We split o=(𝐦,n̂,L,x)∈𝓞 into l̂=(l_i,n̂) and R̂=(R_i,L,x), where l_i and R_i are considered as weak words; note that n̂∈𝔑(𝐤) is a condition on l̂. Let 𝗆₁ be the measure that gives the mass r^{iδ} to each l̂, and let 𝗆₂=r^{(m−i)δ}Σ_{R,L}μ(dx) on the set of the R̂ with |x−q_{R_i}| ≥ c₂/5. By (5.2) 𝗆₁ and 𝗆₂ have total masses ≤ CM^{2ω}, and |𝓞′|=(𝗆₁⊗𝗆₂)(𝓞′). By Lemma 2 and (4.3)

(5.6) 𝗆₂{R̂: x_i∈A} ≤ CM^{2ω}μ(A) *for all Borel sets A.*

*Types.* We say that o has *circle type* at i if there is L′∈Gr(3,5) with 𝐯(y_i)∈L′, μ(L′^{[ϱ^{1−ε″}]}) ≥ h₂ and x_i∈L′^{[ϱ^{1−ε″}]}. We say that o has *sphere type* at i if there is Σ∈Gr(4,5) with F(y_i,n_i^⊥) ⊂ Σ, μ(Σ^{[ϱ^{c₄}]}) ≥ h₂ and x_i∈Σ^{[ϱ^{c₄}]}. Let 𝓞_i^0 be the set of all o∈𝓞 that have neither type at i.

**Step 1: |𝓞_i^0| ≤ CM^{-ω₁/5}.** Let l̂=(l,n̂) and l̂′=(l′,n̂′) belong to the same R̂=(R,L,x), that is, (l̂,R̂),(l̂′,R̂)∈𝓞. We write y,n and y′,n′ for the points y_i and the vectors n_i of l̂ and l̂′. The point x_i=R(x) is the same for both. The spaces L_m for l̂ and l̂′ both contain 𝐯(x), and by (5.5) their distance is ≤ 2ϱ^{1−4ε̂}. By Lemma 4(b) their directions at x differ by ≤ Cϱ^{1−4ε̂}. By (5.4) and Lemma 4(a) the directions of the spaces L_i at x_i are obtained from them by *one and the same* orthogonal matrix O_RR_{x−q_R}; and they are R_{x_i−y}n and R_{x_i−y′}n′ by Lemma 4(a). Hence with one of the signs

(5.7) |R_{x_i−y}n∓R_{x_i−y′}n′| ≤ Cϱ^{1−4ε̂}.

Suppose that |y−y′| ≥ ϱ^{c₅}. Let z=J(x_i−y), z₂=J(y′−y), ê=(z−z₂)/|z−z₂|, n₂=R_{y′−y}n′; so |z|,|z|^{-1} ≤ C, |z₂| ≤ ϱ^{-c₅}. By (1.6)(iv) R_{x_i−y′}R_{x_i−y}=R_{y′−y}R_ê. So (5.7) gives |R_ên∓n₂| ≤ Cϱ^{1−4ε̂}, that is,

(5.8) |g_±−2⟨n,ê⟩ê| ≤ Cϱ^{1−4ε̂}, g_±=n∓n₂.

Moreover, by (1.6)(iii), used for x_i and for y′,

(5.9) |z|²𝐯(x_i)−|z₂|²𝐯(y′)−(|z|²−|z₂|²)𝐯(y)=D_y(z−z₂).

*(a)* If |g_±| ≥ ϱ^{c₃}, then ê has distance ≤ Cϱ^{1−4ε̂−c₃} from Rg_±, so z−z₂ has distance ≤ Cϱ^{1−4ε̂−c₃−c₅} from Rg_±, and by (5.9) x_i∈L_±^{[ϱ^{1−ε″}]} with L_±=F(y,Rg_±)+R𝐯(y′)∈Gr(3,5). *(b)* If |g_±|<ϱ^{c₃}, then |⟨n,ê⟩| ≤ ϱ^{c₃}, so |⟨n,z−z₂⟩| ≤ Cϱ^{c₃−c₅}, and by (5.9) x_i∈Σ^{[ϱ^{c₄}]} with Σ=F(y,n^⊥)+R𝐯(y′)∈Gr(4,5). The subspaces L_+,L_-,Σ depend only on l̂,l̂′, and 𝐯(y)∈L_±, F(y,n^⊥) ⊂ Σ. If both elements are in 𝓞_i^0, then by definition the space L_± or Σ which contains x_i in its neighbourhood does *not* have mass ≥ h₂. So by (5.6), for fixed l̂,l̂′ with |y−y′| ≥ ϱ^{c₅},

 𝗆₂{R̂: (l̂,R̂),(l̂′,R̂)∈𝓞_i^0} ≤ CM^{2ω}h₂.

For fixed l̂, 𝗆₁{l̂′: |y−y′|<ϱ^{c₅}} ≤ CM^{2ω}ϱ^{c₅δ₀} by (4.3) and (5.2), because r^i ≤ ϱ ≤ ϱ^{c₅}. By the Cauchy–Schwarz inequality

 |𝓞_i^0|² ≤ 𝗆₂(1)∫∫𝗆₂{R̂: (l̂,R̂),(l̂′,R̂)∈𝓞_i^0}d𝗆₁(l̂)d𝗆₁(l̂′) ≤ CM^{2ω}(M^{6ω}ϱ^{c₅δ₀}+M^{6ω}h₂).

As h₂^{1/2}=M^{-ω₁/4}, 4ω ≤ ω₁/1000 and c₅δ₀/2=ε′δ₀/64>ω₁/4, Step 1 is proved.

**Step 2: lists.** Let 𝔎 be a maximal set with mutual distances ≥ ϱ^{1/2} in {L∈Gr(3,5): μ(L^{[ϱ^{1−ε″}]}) ≥ h₂}. By Lemma 3(b) #𝔎 ≤ 2/h₂. For given l̂ let 𝔖(l̂) be a maximal set with mutual distances ≥ ϱ^{c₄/2} in {Σ∈Gr(4,5): F(y_i,n_i^⊥) ⊂ Σ, μ(Σ^{[ϱ^{c₄}]}) ≥ h₂}. *Then #𝔖(l̂) ≤ 2/h₂.* To see this let Σ≠Σ₁ be in 𝔖(l̂) and x′∈Σ^{[ϱ^{c₄}]}∩Σ₁^{[ϱ^{c₄}]}. Both spaces contain the three-dimensional space F(y_i,n_i^⊥), and correspond to two lines in the two-dimensional orthogonal complement, whose angle has the sine d(Σ,Σ₁) ≥ ϱ^{c₄/2}. So dist(𝐯(x′),F(y_i,n_i^⊥)) ≤ Cϱ^{c₄/2}, and |x′−y_i| ≤ Cϱ^{c₄/4} by (1.7)(iii). Hence μ(Σ^{[ϱ^{c₄}]}∩Σ₁^{[ϱ^{c₄}]}) ≤ Cϱ^{c₄δ₀/4} ≤ h₂²/16, and we argue as in the proof of Lemma 3(b).

We define two exceptional sets. Here C₅ is a constant that depends only on Γ and the constants in 4.1; it is fixed in Step 3. Let 𝓞_i^1 be the set of all o∈𝓞 such that, with e=e_{i+1}, there are K₁,K₂∈𝔎 with d(K₂,ẽK₁) ≥ ϱ^{1/4}, dist(𝐯(x_i),K₂) ≤ C₅ϱ^{1/2} and dist(𝐯(x_i),ẽK₁) ≤ C₅r^{-2}ϱ^{1/2}. Let 𝓞_i^2 be the set of all o∈𝓞 such that there are K₁∈𝔎, Σ₀∈𝔖(l̂) with dim(ẽK₁∩Σ₀)=2 and x_i∈(ẽK₁∩Σ₀)^{[C₅ϱ^{c₄/2}]}. In both cases x_i∈S₁^{[ϵ]} with a two-dimensional space S₁ that is determined by e,l̂ and two elements of lists with ≤ 2/h₂ elements (for 𝓞_i^1 by (1.7)(ii)), with ϵ=Cr^{-2}ϱ^{1/4} or ϵ=C₅ϱ^{c₄/2}. By (5.6) and Lemma 1(a), summing over e∈S, #S ≤ Cr^{-δ},

 |𝓞_i^1|+|𝓞_i^2| ≤ CM^{4ω}h₂^{-2}r^{-δ}((r^{-2}ϱ^{1/4})^{δ₀/3}+ϱ^{c₄δ₀/6}) ≤ CM^{-ω₁/5}.

(Here c₄δ₀/6=ε′δ₀/96, h₂^{-2}=M^{ω₁}, ω₁=ε′δ₀/2000, and r^{-3}=M^{3/K} with 3/K ≤ ε′δ₀/300 by the choice of N₀.)

**Step 3: backward induction.** Let 𝓞_exc be the union of 𝓞_i^0,𝓞_i^1,𝓞_i^2 for K ≤ i<m. For o∈𝓞∖𝓞_exc we prove for i=m,m−1,…,K the assertion

(G_i) *there is L_i′∈Gr(3,5) with 𝐯(y_i)∈L_i′, μ(L_i′^{[ϱ^{1−ε″}]}) ≥ h₂, x_i∈L_i′^{[ϱ^{1−ε″}]} and |dir(L_i′,y_i)−n_i|_± ≤ (m−i)ϱ^{1/5}.*

(The direction is defined, because |x_i−y_i| ≥ c₂/5.) As y_i,x_i∈L_i′^{[ϱ^{1−ε″}]}, this proves the proposition.

*i=m.* Take L_m′=L_m. By (5.5) L^{[ϱ^{1−2ε̂}]} ⊂ L_m^{[ϱ^{1−ε″}]}, so the mass is ≥ M^{-2ω} ≥ h₂; the other properties are clear, dir(L_m,y_m)=n_m.

*From i+1 to i.* Let e=e_{i+1}, L⁰=ẽL_{i+1}′, and K₁∈𝔎, d(K₁,L_{i+1}′) ≤ ϱ^{1/2}. By (5.4) 𝐯(y_i)∈L⁰ and

(5.10) |dir(L⁰,y_i)−n_i|_± ≤ (m−i−1)ϱ^{1/5}.

As ‖ẽ‖‖ẽ^{-1}‖ ≤ Cr^{-2}, d(L⁰,ẽK₁) ≤ Cr^{-2}ϱ^{1/2}; and dist(𝐯(x_i),L⁰) ≤ Cϱ^{1−ε″}, since 𝐯(x_i)=|e′(x_{i+1})|ẽ𝐯(x_{i+1}) with |e′(x_{i+1})| ≤ Cr, ‖ẽ‖ ≤ C/r. By Step 1 o has circle type or sphere type at i.

*Circle type.* Let L″ be the space in the definition and K₂∈𝔎, d(K₂,L″) ≤ ϱ^{1/2}. Then dist(𝐯(x_i),K₂) ≤ Cϱ^{1/2} and dist(𝐯(x_i),ẽK₁) ≤ Cr^{-2}ϱ^{1/2}. As o∉𝓞_i^1, d(K₂,ẽK₁)<ϱ^{1/4}. So d(L″,L⁰) ≤ 2ϱ^{1/4}. Both spaces contain 𝐯(y_i) and a vector near 𝐯(x_i), so Lemma 4(b) gives |dir(L″,y_i)−dir(L⁰,y_i)|_± ≤ Cϱ^{1/4} ≤ ϱ^{1/5}. With (5.10) (G_i) holds for L_i′=L″.

*Sphere type is impossible.* Let Σ be the space in the definition and Σ₀∈𝔖(l̂), d(Σ,Σ₀) ≤ ϱ^{c₄/2}; so dist(𝐯(x_i),Σ₀) ≤ Cϱ^{c₄/2}. *First, dist(D_{y_i}n_i,Σ₀) ≥ c.* Let this distance be a. With z=J(x_i−y_i), |z|²𝐯(x_i)=|z|²𝐯(y_i)+D_{y_i}z+𝐨, and F(y_i,n_i^⊥) ⊂ Σ₀, we get dist(𝐨,Σ₀) ≤ C(ϱ^{c₄/2}+a). The vectors 𝐯(y_i),D_{y_i}h (h∈R³) and 𝐨 span R⁵, with uniform bounds; since dim Σ₀=4, a cannot be small. *Second,* L⁰ contains D_{y_i}dir(L⁰,y_i), so by (5.10) and d(L⁰,ẽK₁) ≤ Cr^{-2}ϱ^{1/2} there is a bounded vector f∈ẽK₁ with dist(f,Σ₀) ≥ c/2. Hence S₁=ẽK₁∩Σ₀ has dimension 2, and dist(ω,S₁) ≤ C(dist(ω,ẽK₁)+dist(ω,Σ₀)) for all ω∈R⁵ (project ω to ẽK₁ and subtract a multiple of f). So x_i∈S₁^{[Cϱ^{c₄/2}]}, and o∈𝓞_i^2 if C₅ was chosen large enough. This is a contradiction. ∎

## 6. The estimate when some time is not pure

**Proposition 19.** *Let 𝒬 be a class, 0 ≤ u ≤ N₀, v=u+N₀−K, such that π_{u,b}=0 for all b∈𝖡 and π_{j,b_q}=0 for some j with u+K ≤ j ≤ v. Then 𝒮(𝒬;u,v) ≤ M^{-c} for T ≥ T₀(Γ,δ₀), where c>0 depends only on δ₀.*

*Proof.* Let k=k_B, m=N₀−K, τ=M^{-6}=r^{6K}, w=ϱ^{1−ε′}=ϱ^{b_q}. The words 𝐦 of length m in (4.5) consist of the letters e_{u+1},…,e_v.

**6.1 Splitting the words.** We write 𝐦=a₀b₁a₁b₂⋯b_ka_k (concatenation), where all parts have length 6K, except the last one or the first one:

(α) if j ≥ u+12kK+K, then a₀,b₁,a₁,…,b_k have length 6K, and a_k consists of the letters e_i, u+12kK<i ≤ v;
(β) if j<u+12kK+K, then b₁,a₁,…,b_k,a_k have length 6K, and a₀ consists of the letters e_i, u<i ≤ v−12kK.

As κ ≤ 1/(100(k+2)), all parts have length ≥ 6K, and in the case (β) j+K ≤ v−12kK. *So the letters e_i with j−K<i ≤ min(j+K,v) belong to a_k in the case (α), and to a₀ in the case (β).* Let A=(a₀,…,a_k), |A| the sum of the lengths, and for given A let 𝓑_h be the set of all words b of length 6K with |p_b−q_{a_{h−1}}| ≥ c₂/2 and |q_b−p_{a_h}| ≥ c₂/2, h=1,…,k. If 𝐦 is a word, then b_h∈𝓑_h; conversely, for all b_h∈𝓑_h the concatenation 𝐦 is a weak word. By (4.3) cτ^{-δ} ≤ #𝓑_h ≤ Cτ^{-δ}. Let 𝖤 and P denote the average over (b₁,…,b_k)∈𝓑₁×⋯×𝓑_k. Then

(6.1) Σ_Ar^{|A|δ} ≤ C, and Σ_𝐦r^{mδ}G(𝐦) ≤ CΣ_Ar^{|A|δ}𝖤G(a₀b₁⋯b_ka_k) *for G ≥ 0.*

**6.2 Sets that depend only on A.** Let 𝐤 be the word of the first K letters of a₀, and Y_A=Y(𝐤) as in 5.1. For x∈Λ let x_j=e_{j+1}⋯e_v(x). In the case (α) let X_A be the set of all x∈Λ with |x−q_{a_k}| ≥ c₂/3 such that *no L′∈H_w satisfies x_j,Y_j∈L′^{[w/2]}.* In the case (β) let X_A={x∈Λ: |x−q_{a_k}| ≥ c₂/3} if no L′∈H_w satisfies X_j,Y_j∈L′^{[w]}, and X_A=∅ otherwise. (Here X_j=p_{e_{j+1}⋯e_{j+K}} and Y_j=q_{e_{j−K+1}⋯e_j}, as in 4.3.) By 6.1 these sets depend only on A. *For every word 𝐦 with Y(𝐦)≠∅ and X(𝐦)≠∅* (the other words do not contribute to (4.5))

(6.2) Y(𝐦) ⊂ Y_A, X(𝐦) ⊂ X_A.

Indeed, if (y,l,𝐦)∈𝒬^- and (𝐦,R)∈𝒬^+, then (y;l,𝐦,R) is a path of the class 𝒬. Let y′=(e₁⋯e_u)^{-1}(y)∈Y(𝐦). By (4.4) |y′−Y_u| ≤ Cϱ, |y′−p_𝐤| ≥ c₂/3, and X_u=p_𝐤. Let b∈𝖡 and L∈H_{ϱ^b}, p_𝐤∈L^{[ϱ^b]}. As π_{u,b}=0, Y_u∉L^{[ϱ^b]}, and so y′∉L^{[ϱ^b/2]}. Let x∈X(𝐦), |x−p_R| ≤ C₃r^{n−v}. As e_{j+1}⋯e_v contracts by a factor ≤ Cr^{v−j} near p_R, |x_j−X_j| ≤ Cϱ. Since π_{j,b_q}=0 for all paths of the class, no L′∈H_w satisfies X_j,Y_j∈L′^{[w]}. This proves the second inclusion.

**6.3 Linearisation.** For b∈𝓑_h let

 X_h=O_{a_{h−1}}Z(b_h;q_{a_{h−1}},p_{a_h}), Z(b;y,x)=τ^{-1}λ_b|p_b−y|^{-2}|q_b−x|^{-2}R_{p_b−y}O_bR_{q_b−x}∈CO(3),

so ‖X_h‖=ζ_τ(b_h;q_{a_{h−1}},p_{a_h}) in the notation (2.1), and C^{-1} ≤ ‖X_h‖ ≤ C. For fixed A these are independent random matrices. Let σ_A=τ^kλ_{a₀}λ_{a₁}⋯λ_{a_k}. By (1.5) and (4.2), for 𝐦=a₀b₁⋯b_ka_k,

(6.3) λ_𝐦O_𝐦=σ_A(X₁⋯X_kO_{a_k}+O(τ)), |p_𝐦−p_{a₀}|,|q_𝐦−q_{a_k}| ≤ Cτ.

As Tr^m=r^{-K}=M, the number t_A=2Tσ_A/M is in [C^{-1},C]. For y′∈Y_A, x∈X_A we put ξ=J(y′−p_{a₀}) and 𝗎=t_AO_{a_k}J(x−q_{a_k}); these vectors are bounded. By (6.3) the phase in (4.5) is M⟨ξ,X₁⋯X_k𝗎⟩+O(Mτ).

**6.4 Cauchy–Schwarz.** Let H∈M₃, |α| ≤ 1_{Y_A}, |β| ≤ 1_{X_A}. Two applications of the Cauchy–Schwarz inequality give

(6.4) |∫∫α(y′)β(x)e^{iM⟨ξ,H𝗎⟩}dμdμ| ≤ μ(Y_A)^{1/2}μ(X_A)^{1/2}(∫_{Y_A²}∫_{X_A²}e^{iM⟨ξ−ξ₁,H(𝗎−𝗎₁)⟩})^{1/4},

*and the last integral is ≥ 0:* it is ∫_{X_A²}|∫_{Y_A}e^{iM⟨ξ,H(𝗎−𝗎₁)⟩}dμ(y′)|²dμ(x)dμ(x₁). (First the integral over y′, with the function α removed; then the integral over (x,x₁).) So in the average over the b_h we may *extend the sum from the words 𝐦 to all (b_h)∈∏𝓑_h, after α_𝐦 and β_𝐦 have disappeared.* Let P_A be the law of ξ, if y′ has the law μ|\_{Y_A}/μ(Y_A), ν_A the law of 𝗎, if x has the law μ|_{X_A}/μ(X_A), P_A⁰=P_A∗P̌_A, ν_A⁰=ν_A∗ν̌_A and 𝒥_A=𝒥(P_A⁰;X₁,…,X_k;ν_A⁰). By (6.1)–(6.4) and Hölder's inequality

(6.5) 𝒮(𝒬;u,v) ≤ CMτ+CΣ_Ar^{|A|δ}μ(Y_A)μ(X_A)𝒥_A^{1/4}.

**6.5 The multilinear estimate.** Let ε_g=¼min(ε₅^B,ω). As 𝒥_A ≤ 1, the A with μ(Y_A)<M^{-ε_g} or μ(X_A)<M^{-ε_g} contribute ≤ CM^{-ε_g}. Let A be one of the others; we call it *thick*. We check the hypotheses of Proposition 12 in the transposed form, with P₀=P_A⁰, ν₀=ν_A⁰, η=ω₁/2, κ=κ₁. *(3.3):* by Proposition 6 with c₁=c₂/2, the lower bound for #𝓑_h and (4.3) (Proposition 6 counts elements of Γ, and every element is the product of ≤ C weak words), P(|‖X_h‖−t| ≤ ρ) ≤ Cρ^{κ₁} for all t and M^{-1}=τ^{1/6} ≤ ρ ≤ 1. *(3.4):* ν_A⁰(B(ζ,ρ)) ≤ CM^{ε_g}ρ^{δ₀} by (1.4), because x↦𝗎 is bi-Lipschitz on {|x−q_{a_k}| ≥ c₂/3}. As |p_{a₀}−p_𝐤| ≤ Cϱ, Lemma 17 gives P_A⁰(E^{(ρ)}) ≤ CM^{ε_g+b₁}ρ^{ω₁/2} for all affine lines E, and ε_g+b₁<ε₅^B. So

(6.6) 𝒥_A ≤ M^{-ε₆^B}+(M^{4ω}π_A)^β, π_A=sup P(‖P_WX₁⋯X_kP_V‖ ≤ ϱ^{1−ε̂}),

the supremum over all V∈𝒱(ν_A⁰)⊂Gr(1,3), W∈𝒲(P_A⁰)⊂Gr(2,3).

**6.6 Use of Proposition 18.** *We show*

(6.7) Σ_{A thick}r^{|A|δ}π_A ≤ CM^{2ω−ω₁/5}.

Let A be thick and π_A>0. We choose V=Rv,W=n^⊥ (|v|=|n|=1) as above with P(‖P_WX₁⋯X_kP_V‖ ≤ ϱ^{1−ε̂}) ≥ π_A/2. Since P_A⁰ and ν_A⁰ are convolutions, there are ξ₀,ζ₀∈R³ with

 P_A((ξ₀+W)^{(ϱ^{1−ε̂})}) ≥ M^{-ω}, ν_A((ζ₀+V)^{(ϱ^{1−ε̂})}) ≥ M^{-ω}.

*The plane.* As ε_g ≤ ω and |p_{a₀}−p_𝐤| ≤ Cϱ, the normal n satisfies (5.1). So there is n̂∈𝔑(𝐤) with |n−n̂|_± ≤ ϱ^{1−2ε̂}.

*The circle.* Let X_A′={x∈X_A: 𝗎∈(ζ₀+V)^{(ϱ^{1−ε̂})}}; so μ(X_A′) ≥ M^{-2ω}. With q=q_{a_k} and e=O_{a_k}^{-1}v, the vectors J(x−q), x∈X_A′, are within Cϱ^{1−ε̂} of an affine line z₀+Re. As in the proof of Lemma 17, X_A′ ⊂ L_A^{[Cϱ^{1−ε̂}]} with L_A=span(𝐯(q),D_qe,D_qz₀+𝐨). So μ(L_A^{[ϱ^{1−2ε̂}]}) ≥ M^{-2ω}, and there is L∈𝔏 with d(L,L_A) ≤ ϱ^{1−3ε̂}. For x∈X_A′ the space L_A contains F(q,Re), and 𝐯(x) has distance ≤ Cϱ^{1−ε̂} from L_A and ≥ c from F(q,Re); so d(L_A,F(q,Re)+R𝐯(x)) ≤ Cϱ^{1−ε̂}.

*The event.* Suppose that ‖P_WX₁⋯X_kP_V‖ ≤ ϱ^{1−ε̂}, and let 𝐦=a₀b₁⋯b_ka_k. Then P_WX₁⋯X_kO_{a_k}e has length ≤ ϱ^{1−ε̂}, so by (6.3) |O_𝐦e−n|_± ≤ Cϱ^{1−ε̂}. In the notation of (5.3) (with 𝐦 for the weak word (e₁,…,e_m) there) |n_m−e|_±=|O_𝐦^{-1}n̂−e|_± ≤ Cϱ^{1−2ε̂} and y_m=q_𝐦=q+O(τ). So for x∈X_A′ the space L_m=F(y_m,Rn_m)+R𝐯(x) has distance ≤ Cϱ^{1−2ε̂} from F(q,Re)+R𝐯(x) (Lemma 4(e)), and d(L_m,L) ≤ ϱ^{1−4ε̂}. *Hence (𝐦,n̂,L,x)∈𝓞.*

Let 𝓞^♯ be the set of all these elements, for all thick A with π_A>0, all (b_h) in the event and all x∈X_A′. As n̂ and L depend only on A, and 𝐦 determines A and the b_h,

 |𝓞^♯| ≥ cΣ_{A thick}r^{|A|δ}(π_A/2)M^{-2ω}.

*But 𝓞^♯ ⊂ 𝓞_exc.* For suppose that (𝐦,n̂,L,x)∈𝓞^♯∖𝓞_exc. By Proposition 18 (for the time j) there is L′∈Gr(3,5) with μ(L′^{[ϱ^{1−ε″}]}) ≥ ϱ^{ω₁/2} and x_j,y_j∈L′^{[ϱ^{1−ε″}]}, where y_j=q_{e_{u+1}⋯e_j}. As ε″<ε′/2, w=ϱ^{1−ε′} and w^{ω₁} ≤ ϱ^{ω₁/2}, we have L′∈H_w. By (4.2) |y_j−Y_j| ≤ Cϱ, because j−u ≥ K, and in the case (β) |x_j−X_j| ≤ Cϱ. So x_j,Y_j∈L′^{[w/2]}, and in the case (β) X_j,Y_j∈L′^{[w]}. This contradicts x∈X_A. So |𝓞^♯| ≤ CM^{-ω₁/5}, and (6.7) follows.

**6.7 Conclusion.** By (6.5), (6.6), (6.7) and Hölder's inequality (with Σ_Ar^{|A|δ} ≤ C)

 𝒮(𝒬;u,v) ≤ C(M^{-5}+M^{-ε_g}+M^{-ε₆^B/4}+(M^{6ω−ω₁/5})^{β/4}),

and 6ω=6ε̂ω₁/40<ω₁/10. ∎

## 7. The estimate for blocks of pure times

**Proposition 20.** *Let 𝒬 be a class that is not negligible, b∈{b₁,b_q}, w=ϱ^b, 0 ≤ i₁<i₂ ≤ 2N₀−1, and suppose that π_{i,b}=1 for all i₁ ≤ i ≤ i₂. Let K′=N₀−(i₂−i₁), 𝖬=r^{-K′}, and suppose that 1 ≤ K′ ≤ 2K and*

(7.1) 1 ≤ w²𝖬 ≤ 𝖬^{ε′}.

*Then 𝒮(𝒬;i₁,i₂) ≤ 𝖬^{-ε′/4} for T ≥ T₀(Γ,δ₀).*

*The two applications.* In Case 1, K′=⌈2b₁K⌉ and w=ϱ^{b₁}, so w²𝖬∈[1,r^{-1}], and r^{-1} ≤ 𝖬^{ε′}, because K′ε′ ≥ 2b₁κN₀ε′ ≥ 1. In Case 2b, K′=2K, 𝖬=ϱ^{-2}, w=ϱ^{1−ε′}, so w²𝖬=𝖬^{ε′}. In both cases 𝖬 ≥ T^{2κb₁}. Hence Propositions 19 and 20 complete the proof of Proposition 16.

*Proof.* Let s=w^{1−ε′/4}, w₁=w^{1−ε′/2}. From (7.1) and w ≤ 1

(7.2) w^{-2} ≤ 𝖬, 𝖬w₁² ≤ 𝖬^{3ε′/2}, s ≤ 𝖬^{-1/3}, ϱ ≤ w, r^{-2}w ≤ w₁.

(The second one: 𝖬w^{2−ε′} ≤ 𝖬^{ε′}w^{-ε′}; the third one: w ≤ 𝖬^{-(1−ε′)/2}; the last one as in the proof of Lemma 15.) Let 𝓛 be a maximal subset of H_w with mutual distances ≥ s. As in the proof of Lemma 15, #𝓛 ≤ 2w^{-ω₁}, so #𝓛² ≤ 4𝖬^{ω₁}.

**7.1 Splitting.** Let k=k_A, τ=𝖬^{-6}=r^{6K′}. We write the words 𝐦 of length i₂−i₁=N₀−K′ as 𝐦=a₀b₁a₁⋯b_ka_k, where a₀,b₁,…,a_{k−1},b_k have length 6K′ and a_k has length ≥ 6K′; this is possible, because κ ≤ 1/(100(k+2)) and K′ ≤ 2K. We use A, |A|, 𝓑_h, 𝖤, P and (6.1) as in 6.1. Let ζ_h=ζ_τ(b_h;q_{a_{h−1}},p_{a_h})∈[C^{-1},C], σ_A=τ^k∏_hλ_{a_h}. As in (6.3)

(7.3) λ_𝐦=σ_Aζ₁⋯ζ_k(1+O(τ)), |p_𝐦−p_{a₀}|,|q_𝐦−q_{a_k}| ≤ Cτ, C^{-1} ≤ 2Tσ_A/𝖬 ≤ C.

**7.2 The circles.** Consider a path (y;l,𝐦,R) of the class 𝒬. For i₁ ≤ i ≤ i₂ let L_i∈H_w with X_i,Y_i∈L_i^{[w]}; such spaces exist, *and we may choose L_{i₁} and L_{i₂} arbitrarily among them.* As 𝒬 is not negligible, χ_{i,b}=0, and so

(7.4) d(L_i,ẽ_{i+1}L_{i+1}) ≤ w₁ *for i₁ ≤ i<i₂.*

Let x^i=e_{i+1}⋯e_{i₂}(X_{i₂}). By (4.4) |x^i−X_i| ≤ Cϱ. By Lemma 4(c) there are unit vectors g_i such that d(L_i,L_i°) ≤ Cw for L_i°=F(x^i,Rg_i)+R𝐯(Y_i). Let e=e_{i+1}. The space ẽL_{i+1}° contains 𝐯(x^i), its direction there is O_eR_{x^{i+1}−q_e}g_{i+1} by Lemma 4(a), and its distance from L_i° is ≤ Cr^{-2}w+w₁+Cw ≤ Cw₁. So by Lemma 4(b) |g_i−O_eR_{x^{i+1}−q_e}g_{i+1}|\_± ≤ Cw₁. By (1.2) O_eR_{x^{i+1}−q_e} is the orthogonal part of the derivative e′(x^{i+1}). By the chain rule the product of these matrices for i₁ ≤ i<i₂ is O_𝐦R_{X_{i₂}−q_𝐦}. *All errors are only added,* and |g_{i₁}−O_𝐦R_{X_{i₂}−q_𝐦}g_{i₂}|\_± ≤ Cw₁. By Lemma 4(a) R_{X_{i₂}−Y_{i₂}}g_{i₂} is the direction of L_{i₂}° at Y_{i₂}, and |Y_{i₂}−q_𝐦| ≤ Cϱ. Hence

(7.5) |dir(L_{i₁}°,x^{i₁})−O_𝐦dir(L_{i₂}°,Y_{i₂})|_± ≤ Cw₁.

*Lists.* We fix A. Let L₁∈𝓛 and D₁={y′∈Λ: |y′−p_{a₀}| ≥ c₂/3, y′∈L₁^{[C₆s]}}. We consider only those L₁ for which D₁≠∅ and p_{a₀}∈L₁^{[C₆s]}. We fix some ŷ∈D₁; by Lemma 4(c) there is a unit vector 𝖾₁ with d(L₁,F(p_{a₀},R𝖾₁)+R𝐯(ŷ)) ≤ Cs. In the same way let L₂∈𝓛, D₂={x∈Λ: |x−q_{a_k}| ≥ c₂/3, x∈L₂^{[C₆s]}}≠∅, q_{a_k}∈L₂^{[C₆s]}, and let 𝖾₂ be the direction of L₂ near q_{a_k}, in the same sense. *L₁,D₁,𝖾₁ and L₂,D₂,𝖾₂ are chosen independently of b₁,…,b_k.*

Let 𝐦=a₀b₁⋯a_k be a word, y′∈Y(𝐦), x∈X(𝐦). There are l,y,R with y′=l^{-1}(y), |x−p_R| ≤ C₃r^{n−i₂} and (y;l,𝐦,R)∈𝒬. By (4.4) |y′−Y_{i₁}|,|x−X_{i₂}|,|q_𝐦−Y_{i₂}|,|p_𝐦−X_{i₁}| ≤ Cϱ. (Note that i₂−i₁ ≥ K and n−i₂ ≥ K.) Let L₁=L₁(𝐦,y′) be the first element of 𝓛 (in a fixed order) such that d(L_{i₁},L₁) ≤ s for some y,l as above and some L_{i₁}∈H_w with X_{i₁},Y_{i₁}∈L_{i₁}^{[w]}; let L₂=L₂(𝐦,x) be defined in the same way with the time i₂. If C₆ is large, then y′∈D₁, p_{a₀}∈L₁^{[C₆s]}, x∈D₂, q_{a_k}∈L₂^{[C₆s]}. By (7.5) and Lemma 4(b)

(7.6) |𝖾₁−O_𝐦𝖾₂|_± ≤ Cw₁.

So for every word 𝐦 we can write α_𝐦=Σ_{L₁}α_{𝐦,L₁}, β_𝐦=Σ_{L₂}β_{𝐦,L₂} with |α_{𝐦,L₁}| ≤ 1_{D₁}, |β_{𝐦,L₂}| ≤ 1_{D₂}, *and (7.6) holds if α_{𝐦,L₁}≠0 and β_{𝐦,L₂}≠0.*

**7.3 Reduction to one dimension.** We fix A,L₁,L₂. Let ξ(y′)=J(y′−p_{a₀}) on D₁ and 𝗎(x)=J(x−q_{a_k}) on D₂; these vectors are bounded, and y′↦ξ, x↦𝗎 are bi-Lipschitz. By Lemma 4(d) the orthogonal projection of ξ(y′)−ξ(y″) to 𝖾₁^⊥ has length ≤ Cs for y′,y″∈D₁, and the projection of 𝗎(x)−𝗎(x″) to 𝖾₂^⊥ has length ≤ Cs for x,x″∈D₂. We divide D₁ into ≤ C𝖬^{6ε′} Borel sets D (*cells*), such that for y′,y″∈D the projection of ξ(y′)−ξ(y″) to R𝖾₁ has length ≤ 𝖬^{-2ε′}, and the projection to 𝖾₁^⊥ has length ≤ s𝖬^{-2ε′}. Let y₀∈D and x₀∈D₂ be fixed points, ξ₀=ξ(y₀), 𝗎₀=𝗎(x₀), and

 ξ(y′)−ξ₀=s₁(y′)𝖾₁+η₁, 𝗎(x)−𝗎₀=s₂(x)𝖾₂+η₂, η₁⊥𝖾₁, η₂⊥𝖾₂.

For O=O_𝐦 as in (7.6), O𝖾₂=±𝖾₁+ζ, |ζ| ≤ Cw₁, we have ⟨𝖾₁,O𝖾₂⟩=±(1+O(w₁²)), ⟨𝖾₁,Oη₂⟩=±(⟨O𝖾₂,Oη₂⟩−⟨ζ,Oη₂⟩)=O(w₁s), ⟨η₁,O𝖾₂⟩=⟨η₁,ζ⟩=O(w₁|η₁|), and |⟨η₁,Oη₂⟩| ≤ |η₁||η₂|. Since |s₁| ≤ 𝖬^{-2ε′}, |η₁| ≤ s𝖬^{-2ε′}, |s₂| ≤ C, |η₂| ≤ Cs, s ≤ w₁, it follows that

(7.7) ⟨ξ−ξ₀,O_𝐦(𝗎−𝗎₀)⟩=±s₁(y′)s₂(x)+O(𝖬^{-2ε′}w₁²).

Now ⟨ξ,O𝗎⟩=⟨ξ₀,O𝗎⟩+⟨ξ,O𝗎₀⟩−⟨ξ₀,O𝗎₀⟩+⟨ξ−ξ₀,O(𝗎−𝗎₀)⟩. As 2Tλ_𝐦 ≤ C𝖬, (7.2), (7.3) and (7.7) show: on D×D₂ the phase in (4.5) is a function of y′ plus a function of x plus ±2Tλ_𝐦s₁(y′)s₂(x)+O(𝖬^{-ε′/2}). The first two functions are absorbed by α and β.

**7.4 Conclusion.** So the part of (4.5) that belongs to A,L₁,L₂,D is at most

 Cr^{|A|δ}(𝖬^{-ε′/2}μ(D)μ(D₂)+𝖤|∫_D∫_{D₂}α*(y′)β*(x)e^{±2iTλ_𝐦s₁(y′)s₂(x)}dμdμ|)

with functions |α*|,|β*| ≤ 1 that depend on 𝐦. We apply the Cauchy–Schwarz inequality twice as in (6.4). The resulting integral

 ∫_{D²}∫_{D₂²}e^{2iTλ_𝐦(s₁(y′)−s₁(y″))(s₂(x)−s₂(x″))}

is ≥ 0 and does not depend on the sign; so we can again extend the average to all (b_h)∈∏𝓑_h. By (7.3) we may replace 2Tλ_𝐦 by 2Tσ_Aζ₁⋯ζ_k with an error O(𝖬τ). Let P_D be the law of s₁ on D with respect to μ|\_D/μ(D), and ν the law of (2Tσ_A/𝖬)s₂ on D₂ with respect to μ|_{D₂}/μ(D₂). We get

(7.8) 𝖤|∫_D∫_{D₂}…| ≤ μ(D)μ(D₂)(𝒥′+C𝖬τ)^{1/4}, 𝒥′=∫∫|𝖤e^{i𝖬ξζ₁⋯ζ_ku}|d(P_D∗P̌_D)(ξ)d(ν∗ν̌)(u).

If μ(D) or μ(D₂) is less than 𝖬^{-ε₅^A/4}, we use the trivial bound for the left side. Otherwise we apply Proposition 13 with 𝖬 in the place of M, η=δ₀/3, κ=κ₁. The ζ_h are independent, and by Proposition 6 and (4.3), as in 6.5, P(|ζ_h−t| ≤ ρ) ≤ Cρ^{κ₁} for 𝖬^{-1}=τ^{1/6} ≤ ρ ≤ 1. If s₁(y′) lies in an interval of length ρ ≥ 𝖬^{-1}, then ξ(y′) lies in a ball of radius ≤ C(ρ+s), so by (7.2)

 P_D(I) ≤ Cμ(D)^{-1}(ρ+s)^{δ₀} ≤ C𝖬^{ε₅^A/4}(ρ+𝖬^{-1/3})^{δ₀} ≤ C𝖬^{ε₅^A/4}ρ^{δ₀/3};

the same holds for ν. So 𝒥′ ≤ 𝖬^{-ε_A}. We sum over A, over the ≤ 4𝖬^{ω₁} pairs (L₁,L₂) and over the ≤ C𝖬^{6ε′} cells, and use (6.1), Σ_Dμ(D) ≤ 1, ε_A ≥ 400ε′, ε₅^A ≥ 400ε′:

 𝒮(𝒬;i₁,i₂) ≤ C𝖬^{ω₁}(𝖬^{-ε′/2}+𝖬^{6ε′−100ε′}+𝖬^{-1}) ≤ 𝖬^{-ε′/4}. ∎

*Remark.* In Case 2b the estimate is critical: a circle is known with the precision ϱ^{1−ε′}, and the phase has the size ϱ^{-2}. It works, because two directions that are known with the error w₁ give the scalar product only the error w₁².

## 8. From resonances to the bilinear forms

**8.1 Distributions on the limit set.** Let Γ be as in 1.2 and *orientation preserving*. The resolvent R(s)=(Δ−s(3−s))^{-1} of X=Γ\H⁴ (Δ ≥ 0) has a meromorphic continuation to C; its poles are the resonances. We use the following result.

(H) *Let s∈C∖R be a resonance of X. There is a distribution 0≠ω∈𝒟′(S³) with supp ω ⊂ Λ such that u(x)=∫_{S³}P(x,y)^sω(y)dS(y), x∈H⁴, is Γ-invariant.* Here H⁴ is the unit ball, S³ its boundary, dS the round measure, and P(x,y)=(1−|x|²)/|x−y|² the Poisson kernel.

*Source.* C. Hadfield, Ruelle and quantum resonances for open hyperbolic manifolds, arXiv:1708.01200v1, Section 6. For Γ convex cocompact in SO₀(1,n+1) without elliptic elements and λ₀∈C∖(−n/2−½N₀) the last proposition of Section 6 there says: the push-forward π_{0*} is an isomorphism from the space Res^j_{A,m}(λ₀)∩ker tr∩ker ∇_- of Ruelle resonant states onto the space of quantum resonant states Res^j_{Δ,m}(λ₀+n). We use it for n=3, m=0, j=1, λ₀=s−3; for a pole s the space on the right side is not 0. By the identification at the beginning of that section, the lifts of the elements on the left side are Φ_-^{λ₀}·(B_-^*ω) with ω∈𝒟′(Sⁿ) supported on the limit set, and their push-forward is ∫P(x,y)^{n+λ₀}ω(y)dS(y). (For the history of this correspondence between eigenfunctions and distributions on the boundary see the end of the introduction of Dyatlov, Faure and Guillarmou, arXiv:1403.0256v2, who treat compact quotients.)

**Lemma 21.** *There is a compactly supported distribution 0≠f∈𝒟′(R³), supp f ⊂ Λ, such that*

(8.1) f(φ)=f(|γ′|^s·φ∘γ) *for all γ∈Γ and all φ∈C^∞ near Λ.*

*Proof.* From P(γx,γy)|γ′(y)|_S=P(x,y), |·|_S the conformal factor on S³, and the invariance of u we see that ω and the distribution ω_γ(ψ)=ω(|(γ^{-1})′|_S^s·ψ∘γ^{-1}) have the same transform u. *The transform is injective for s∉{0,−1,−2,…}:* if ω(|x−·|^{-2s})=0 for all |x|<1, we expand |x−y|^{-2s}=Σ_k|x|^kC_k(⟨x/|x|,y⟩), where C_k is a polynomial of degree k with the leading coefficient 2^ks(s+1)⋯(s+k−1)/k!≠0. The part of |x−y|^{-2s} of degree k in the spherical harmonics of y is therefore c|x|^kZ_k(x/|x|,y)+O(|x|^{k+1}), c≠0, Z_k the zonal harmonic; so the component of ω in the spherical harmonics of degree k vanishes, for every k. Hence ω=ω_γ. Let S³∖{point}=R³ by the stereographic projection, which has the conformal factor χ, and f(φ)=ω(χ^{-s}φ). As |γ′|_S=(χ∘γ)|γ′|/χ, we have f(φ)=ω(|γ′|_S^s(χ^{-s}φ)∘γ)=ω(χ^{-s}|γ′|^sφ∘γ)=f(|γ′|^sφ∘γ). ∎

**8.2 The functions F_c^\*.** Let 0<ε<½, s=σ+iT with δ−ε ≤ σ ≤ δ, T ≥ 1 large; constants C do not depend on s. *f extends continuously to C¹-functions near Λ.* To see this let S_t be a set as in 4.2 for a scale t instead of r, with functions ψ_a,w_a. By (8.1) f(φ)=Σ_{a∈S_t}f(ψ_aφ)=Σ_af(|a′|^sw_a·φ∘a). If f has order N, then, since a contracts by a factor ≤ Ct on supp w_a and #S_t ≤ Ct^{-δ}, |f(φ)| ≤ C_ft^{σ−δ}Σ_{i ≤ N}t^i‖φ‖\_{C^i}. For φ∈C^∞ let φ=φ₀+Σ_{j ≥ 1}φ_j with smoothings at the scales 2^{-j}, ‖φ_j‖\_{C^i} ≤ C2^{j(i−1)}‖φ‖\_{C¹}. With t=2^{-j}, |f(φ_j)| ≤ C_f2^{j(δ−σ−1)}‖φ‖_{C¹}, which is summable. (S_t exists only for small t; for the finitely many other scales one uses the order N of f. The constant C_f depends on f and on s, and it is used only for F_max<∞.)

For y∈Λ and c>0 let 𝒳_{y,c} be the set of all φ∈C¹(R³) with ‖φ‖_{C¹} ≤ 1 and φ=0 on B(y,c), and

 F_c^\*(y)=sup{|f(|·−y|^{-2s}φ)|: φ∈𝒳_{y,c}}, F_max=sup_{y∈Λ}F_{2c₂}^\*(y).

So F_c^* is decreasing in c, and F_max<∞. *F_max>0:* there is φ with f(φ)≠0, and we may assume that supp φ ⊂ B(z,c₂), z∈Λ. If c₂ is small, there is y∈Λ with |y−z| ≥ 3c₂, and φ=|·−y|^{-2s}(|·−y|^{2s}φ).

For γ∈Γ we have |γ′(x)|^s|γ(x)−y|^{-2s}=|(γ^{-1})′(y)|^s|x−γ^{-1}(y)|^{-2s}, because |γx−γz|²=|γ′(x)||γ′(z)||x−z|². With (4.1) and (8.1) we get for φ∈𝒳_{y,2c₂} and m ≤ 3N₀ by iteration

(8.2) f(|·−y|^{-2s}φ)=Σ_{𝐞∈S^m}|(g^{-1})′(y)|^sf(|·−g^{-1}(y)|^{-2s}Φ_𝐞), g=e₁⋯e_m, Φ_𝐞=φ∘g·∏_{i=1}^mw_{e_i}∘(e_{i+1}⋯e_m).

*Only the 𝐞 for which (y;𝐞) is a path contribute* (that is, 𝐞 is a word and |y−p_{e₁}| ≥ c₂). Indeed, let Φ_𝐞(x)≠0 and x_i=e_{i+1}⋯e_m(x). Then |x_i−q_{e_i}| ≥ 4c₂ for 1 ≤ i ≤ m, so |x_{i−1}−p_{e_i}| ≤ Cr, |p_{e_{i+1}}−q_{e_i}| ≥ 4c₂−Cr, and |y−p_{e₁}| ≥ |y−g(x)|−Cr ≥ 2c₂−Cr. Conversely, let (y;𝐞) be a path. On supp w_{e_m} the maps e_{i+1}⋯e_m, i<m, have values within Cr of p_{e_{i+1}} and derivatives ≤ Cr. So

(8.3) Φ_𝐞=c_𝐞(φ)w_{e_m}+O_{C¹}(r), c_𝐞(φ)=φ(p_{e₁})∏_{i<m}w_{e_i}(p_{e_{i+1}}),

and Φ_𝐞, w_{e_m} vanish on B(q_{e_m},4c₂) ⊃ B(g^{-1}(y),3c₂), as |g^{-1}(y)−q_{e_m}| ≤ Cr. Hence each term f(|·−g^{-1}(y)|^{-2s}Φ_𝐞) is ≤ CF_{3c₂}^*(g^{-1}(y)) ≤ CF_max. Moreover |(g^{-1})′(y)|=λ_g|y−p_g|^{-2}∈[cr^m,Cr^m].

**8.3 A lower bound.** Let {Q_j} be a finite partition of Λ into non-empty Borel sets of diameter ≤ ϵ₁/T, and y_j∈Q_j; ϵ₁>0 is a small constant.

**Lemma 22.** F_max ≤ CT^{2ε}Σ_jμ(Q_j)F_{5c₂/2}^*(y_j).

*Proof.* Choose y₀∈Λ and φ∈𝒳_{y₀,2c₂} with |f(|·−y₀|^{-2s}φ)| ≥ ½F_max. By (8.2) with m=2N₀, r^m=T^{-2},

 ½F_max ≤ CΣ_𝐞r^{mσ}F_{3c₂}^*(z_𝐞), z_𝐞=(e₁⋯e_m)^{-1}(y₀)∈Λ,

the sum over the words with |y₀−p_{e₁}| ≥ c₂. We have |z_𝐞−q_𝐞| ≤ Cr^m. If |y_j−z_𝐞| ≤ 2ϵ₁/T, then F_{3c₂}^\*(z_𝐞) ≤ 2F_{5c₂/2}^\*(y_j): for φ∈𝒳_{z_𝐞,3c₂} we write |·−z_𝐞|^{-2s}φ=|·−y_j|^{-2s}φ₁, φ₁=(|·−y_j|/|·−z_𝐞|)^{2s}φ, and ‖φ₁‖\_{C¹} ≤ 1+C|s|ϵ₁/T ≤ 2. This applies to all j for which Q_j meets B(z_𝐞,r^m). These balls have mass ≥ cr^{mδ} and bounded overlap by (4.3). So r^{mδ}F_{3c₂}^\*(z_𝐞) ≤ CΣ_jμ(Q_j∩B(z_𝐞,r^m))F_{5c₂/2}^\*(y_j). Sum over 𝐞 and use r^{m(σ−δ)} ≤ T^{2ε}. ∎

**8.4 An upper bound.** Now let n=3N₀, and let (i₁,i₂) be the numbers of Proposition 16 for the class 𝒬.

**Lemma 23.** Σ_jμ(Q_j)F_{5c₂/2}^*(y_j) ≤ CT^{3ε}F_max(Σ_𝒬𝒮(𝒬;i₁,i₂)+r).

*Proof.* *Test functions.* Choose φ_j∈𝒳_{y_j,5c₂/2} with |f(|·−y_j|^{-2s}φ_j)| ≥ ½F_{5c₂/2}^*(y_j). For y∈Q_j let φ_y=(|·−y|/|·−y_j|)^{2s}φ_j. If ϵ₁ is small, then ½φ_y∈𝒳_{y,2c₂}, and f(|·−y|^{-2s}φ_y)=f(|·−y_j|^{-2s}φ_j) is constant on Q_j. So with a function ϑ, |ϑ|=1, that is constant on each Q_j,

(8.4) ½Σ_jμ(Q_j)F_{5c₂/2}^*(y_j) ≤ I:=∫ϑ(y)f(|·−y|^{-2s}φ_y)dμ(y).

*The last factor.* We use (8.2), (8.3) with m=n. Let R₀=e_{2N₀}⋯e_n (N₀+1 letters), choose a point y\*∈Λ with |y\*−p_{e_{2N₀}}| ≥ c₂, depending only on e_{2N₀}, and let z\*=R₀^{-1}(y\*)∈Λ, G=f(|·−z\*|^{-2s}w_{e_n}). So |G| ≤ CF_max. For a path (y;𝐞) both g^{-1}(y) and z\* are within Cr^{N₀+1}=Cr/T of q_{R₀}. So

 |·−g^{-1}(y)|^{-2s}w_{e_n}=|·−z*|^{-2s}(w_{e_n}+w_{e_n}·O_{C¹}(|s|r/T)), f(|·−g^{-1}(y)|^{-2s}w_{e_n})=G+O(rF_max).

As Σ_𝐞|(g^{-1})′(y)|^σ ≤ Cr^{n(σ−δ)} ≤ CT^{3ε}, we get

(8.5) I=∫ϑ(y)Σ_{𝐞:(y;𝐞) path}|(g^{-1})′(y)|^sc_𝐞(φ_y)G(e_{2N₀},…,e_n)dμ(y)+O(T^{3ε}rF_max).

*The phase.* We split the paths into the classes 𝒬 and fix one of them, 𝐞=(l,𝐦,R) as in 4.5. As i₂ ≤ 2N₀−1, *G is a function of R.* Let y′=l^{-1}(y). By the chain rule and |𝐦^{-1}(y′)−x|²=|(𝐦^{-1})′(y′)||𝐦′(x)|^{-1}|y′−𝐦(x)|² for x=p_R

 |(g^{-1})′(y)|=|(l^{-1})′(y)||(𝐦^{-1})′(y′)|λ_R|𝐦^{-1}(y′)−p_R|^{-2}=|(l^{-1})′(y)|·λ_R|𝐦′(p_R)|·|y′−𝐦(p_R)|^{-2}.

By (1.2), y′−𝐦(x)=(y′−p_𝐦)−λ_𝐦O_𝐦J(x−q_𝐦), so with E_𝐦(y′,x)=⟨J(y′−p_𝐦),O_𝐦J(x−q_𝐦)⟩

 |y′−𝐦(x)|²=|y′−p_𝐦|²(1−2λ_𝐦E_𝐦(y′,x)+O(λ_𝐦²)), |y′−𝐦(x)|^{-2s}=|y′−p_𝐦|^{-2s}(e^{2iTλ_𝐦E_𝐦(y′,x)}+O(λ_𝐦+Tλ_𝐦²)).

As i₂−i₁ ≥ N₀−2K, λ_𝐦+Tλ_𝐦² ≤ CT^{-1+4κ} ≤ Cr. If |x−p_R| ≤ C₃r^{n−i₂}, then Tλ_𝐦|E_𝐦(y′,x)−E_𝐦(y′,p_R)| ≤ CTr^{n−i₁} ≤ CTr^{2N₀−K} ≤ Cr. So for these x we may replace p_R by x, with the error O(r).

*The sums over l and R.* The coefficient c_𝐞(φ_y) is a product of φ_y(p_{e₁}) and of functions of two neighbouring letters. So it has the form c′(y,l,𝐦)c″(𝐦,R) with bounded factors. (If i₁=0, then e₁ is a letter of 𝐦.) We substitute y=l(y′), dμ(y)=|l′(y′)|^δdμ(y′), where |(l^{-1})′(y)|=|l′(y′)|^{-1}, and put

 α_𝐦(y′)=Σ_l1[(l(y′),l,𝐦)∈𝒬^-]ϑ(ly′)c′(ly′,l,𝐦)|l′(y′)|^{δ−s}|y′−p_𝐦|^{-2s},
 β_𝐦(x)=Σ_R1[(𝐦,R)∈𝒬^+]c″(𝐦,R)G(R)(λ_R|𝐦′(p_R)|)^s1[|x−p_R| ≤ C₃r^{n−i₂}]/μ(B(p_R,C₃r^{n−i₂})),

where C₃ is the constant C′ in (4.3). (These are the functions for which C₃ was needed in 4.5.) They vanish outside Y(𝐦) and X(𝐦). For given y′ there are ≤ C words l in the sum (see the proof of Lemma 14), |l′(y′)|∈[cr^{-i₁},Cr^{-i₁}], and for given x there are ≤ C words R. So

 |α_𝐦| ≤ Cr^{-i₁(δ−σ)}, |β_𝐦| ≤ CF_maxr^{(n−i₁)σ}r^{-(n−i₂)δ}=CF_maxr^{(i₂−i₁)δ}r^{-(n−i₁)(δ−σ)}.

The part of (8.5) that belongs to 𝒬 is Σ_𝐦∫∫α_𝐦(y′)β_𝐦(x)(e^{2iTλ_𝐦E_𝐦(y′,x)}+O(r))dμ(y′)dμ(x), and r^{-n(δ−σ)} ≤ T^{3ε}. By (4.5) it is ≤ CT^{3ε}F_max(𝒮(𝒬;i₁,i₂)+r), where for the error term we use Σ_𝐦r^{(i₂−i₁)δ} ≤ C. ∎

**8.5 Proof of Theorem V.** Let Γ be as in the theorem, δ₀ ≤ 1 without loss of generality, ε*,N₀ the numbers of Section 4 for δ₀ and

 ε(δ₀)=min(ε*,1/N₀)/6.

*Orientation preserving groups.* Suppose that s=σ+iT is a resonance, δ−ε(δ₀) ≤ σ ≤ δ and |T| ≥ T₀(Γ,δ₀). As R(s̄) is the complex conjugate of R(s), we may assume T>0. Lemmas 22, 23 and Proposition 16 with ε=ε(δ₀) give

 F_max ≤ CT^{5ε}(T^{-ε*}+T^{-1/N₀})F_max ≤ CT^{-ε}F_max,

and 0<F_max<∞. This is impossible, if T₀ is large. There are no resonances with Re s>δ, and only finitely many in the compact set {δ−ε(δ₀) ≤ Re s ≤ δ, |Im s| ≤ T₀}. So i(Γ) ≥ ε(δ₀). *(For δ ≤ 3/2 the resolvent is holomorphic for Re s>δ.)*

*The general case.* If Γ contains elements that reverse the orientation, let Γ⁺ be the subgroup of index 2 of the others. It is torsion-free, convex cocompact and non-elementary, with the same limit set and the same δ. For f∈C_c^∞(Γ\H⁴) the function R(s)f lifts to R⁺(s)f̃, where f̃ is the lift of f to Γ⁺\H⁴, for Re s large, and hence for all s. So every pole of R is a pole of R⁺, and i(Γ) ≥ i(Γ⁺) ≥ ε(δ₀). ∎

## 9. Complements

**9.1 Proof of Corollary 2.** If Λ_Γ is contained in a round 2-sphere, then [U, Corollary 2(ii)], applied with min(δ₀,½), gives e(Γ) ≥ c(δ₀)>0; if δ_Γ ≥ 5/4, then [U, Corollary 2(iii)] with p=3, η=1/4 gives e(Γ) ≥ c>0. In both cases i(Γ) ≥ e(Γ) by the last statement of that corollary. So let δ_Γ ≤ 5/4, and let S be the smallest round sphere that contains Λ_Γ, dim S=3. Then Γ preserves S. An element of Γ that acts trivially on S fixes a 4-dimensional hyperbolic subspace of H^{d+1} pointwise, so it is 1, since Γ is discrete and torsion-free. Hence by [U, Lemma 7.1] Γ acts faithfully on the hyperbolic space H⁴ bounded by S as a torsion-free convex cocompact group Γ_S with the same limit set and the same δ. As δ_Γ<3, there is a point of S∖Λ_Γ; we take it as ∞, so S=R³∪{∞} ⊂ R^d∪{∞}. Every γ∈Γ∖{1} is loxodromic, and its two fixed points in S^d are in Λ_Γ; so ∞ has a trivial stabiliser, and Γ and Γ_S are normalised. For γ≠1 the points p_γ,q_γ are in R³, O_γ∈O(d) preserves R³, and λ_γ and O_γ|_{R³} are the data of the element of Γ_S. *Proposition 16 is a statement about Γ_S only; we use it for this group.* We may again pass to the subgroup of index ≤ 2 of the elements which preserve the orientation of H^{d+1}. In Section 8 the dimension 3 was used only in the statement (H) for n=3; it holds for n=d, for resonances s∉R of Γ\H^{d+1}. So there is f∈𝒟′(R^d), 0≠f, supp f ⊂ Λ_Γ ⊂ R³, with (8.1) for φ∈C^∞(R^d). In 8.2–8.5 we now use C¹-functions on R^d, and the functions ψ_a,w_a for points of R^d. All points y,y′,y_j,z_𝐞,z*,x,p_R,p_𝐦,q_𝐦 are in R³ or in Λ_Γ, and the bilinear forms are those of Γ_S. So i(Γ) ≥ ε(min(δ₀,1)). ∎

**9.2 What is settled.** (1) For hyperbolic 4-manifolds (d=3) the improvement of the essential gap over the Patterson–Sullivan gap is bounded below by a positive function of δ_Γ only, for all 0<δ_Γ ≤ 3/2. Together with Bourgain–Dyatlov (d=1) and P402, Theorem 6 (d=2), this answers the question of the introduction for all d ≤ 3: *yes*, for every δ_Γ>0. (2) For d=3 and δ_Γ ≤ 1 this cannot be proved by the uncertainty principle for Λ_Γ alone. (3) The same for limit sets in round 3-spheres, in every dimension.

**9.3 What is not settled.** (1) *d ≥ 4.* For δ_Γ>⌊(d−1)/2⌋ there is a uniform improvement of the gap ([U], [E, Corollary 2]). For d ≥ 4 and δ_Γ ≤ ⌊(d−1)/2⌋ the question is open, except for the groups of Corollary 2 and for groups whose limit set is contained in a round p-sphere with δ_Γ>⌊(p−1)/2⌋ (proof of [E, Corollary 3]). (Later a part of this was settled: for odd d ≥ 5 and δ_Γ>(d−3)/2 there is a uniform improvement of the gap, too, see `NOTE-GAP-ODD-DIMENSIONS.md`. For d=4 there is one for every δ_Γ>0, see `NOTE-GAP-DIMENSION-FOUR.md`, and for even d ≥ 6 there is one for δ_Γ>d/2−2, see `NOTE-GAP-EVEN-DIMENSIONS.md`. For every d ≥ 5 there is one for δ_Γ>⌊(d−2)/3⌋, see `NOTE-GAP-ABOVE-OBSTRUCTION.md` (31 December 2026). So the question is now open for d ≥ 5 and δ_Γ ≤ ⌊(d−2)/3⌋.) Our proof uses d=3 in Section 2 (Step 3(b) of the proof of Proposition 6), in Section 3 (dim V+dim W=3 with dim V=1, so that P_VX₁⋯X_kP_W has rank ≤ 1), in Section 5 (the set of all x with R_{x−y}n=±R_{x−y′}n′ is a circle or a 2-sphere) and in Section 7 (near a circle everything is one-dimensional). (2) We give no explicit value of ε(δ₀); it depends on the constants in a discretised sum-product theorem. It has to tend to 0 for δ₀→0: by Peng and Wu (see 9.4(f)) no gain is common to all groups of a given dimension. (3) T₀(Γ,δ₀) is not uniform. (4) Theorem V says nothing about the finitely many resonances with |Im s|<T₀(Γ,δ₀).

**9.4 What is new and what is due to others.** *New, as far as we know:* Theorem V and Corollaries 1 and 2; Proposition 6 (for d=3 and all δ>0, all x,y); the notion of pure times and Proposition 18; the combination of the multilinear estimate for a line and a plane (Propositions 11 and 12) with it.

*Due to others.* (a) The idea that the gain depends only on δ, because the numbers |γ′| do not concentrate, and the use of the discretised sum-product theorem for them: J. Bourgain and S. Dyatlov, arXiv:1704.02909v2 (d=1). Their proof for d=1 uses the uncertainty principle; we use the oscillating sums directly. (b) That cancellations in iterates of a transfer operator improve the gap is Dolgopyat's method. With it F. Naud proved an improvement for hyperbolic surfaces that depends on the surface, and L. Stoyanov (Nonlinearity 24 (2011), 1089–1120) extended this to higher dimensions (so the introductions of arXiv:2302.11708v3 and arXiv:2407.16699v3; we have not read his paper); see also Petkov–Stoyanov and Oh–Winter (quoted from the introduction of arXiv:1704.02909v2). J. Li, F. Naud and W. Pan, arXiv:1902.01103v1, extended the method of Bourgain and Dyatlov to Schottky groups with d=2; according to arXiv:2302.11708v3 the gain there depends on a further quantity of the group. In higher dimensions A. Backus, J. Leng and Z. Tao, arXiv:2302.11708v3, obtain by this method a gain for Zariski dense Γ that depends on δ, the regularity constant of Λ_Γ and a constant for non-orthogonality; S. Baker, O. Khalil and T. Sahlsten, arXiv:2407.16699v3, obtain for Zariski dense Γ a gain that depends on the constants (C,α) of affine non-concentration of μ and ask for the removal of the dependence on C (Remarks 1.10(2) and 1.23). Theorem V shows that for d=3 the gain in the gap can be chosen independently of C and of α. (c) Resonant states as distributions on the limit set, with the equivariance (8.1): for compact quotients S. Dyatlov, F. Faure and C. Guillarmou, arXiv:1403.0256v2, for convex cocompact ones C. Hadfield, arXiv:1708.01200v1; earlier work of Otal, Grellier–Otal, Bunke–Olbrich and others is described at the end of the introduction of the first paper. (d) Growth (Proposition 7) uses the theorems of Balog–Szemerédi–Gowers, Plünnecke, Ruzsa and the sum-product theorem of W. He and N. de Saxcé (arXiv:1806.06375v3, Theorem 2.3); see [E, §1, §2] and [U] for the exact statements. (e) The coding, the matrices Z(b;y,x) and the map 𝐯 are taken from ALLDIM and [E]. (f) Qian Peng and Peiwei Wu (doi:10.5281/zenodo.25736469, version 1.0.1, 29 December 2026) prove an essential gap for every non-elementary convex cocompact hyperbolic manifold of dimension ≥ 3 with an explicit bound that depends on the regularity constant and on the spread of the limit set; they reduce the gap of a group with a limit set in a round sphere to the smallest such sphere. The point of Theorem V is that such constants can be avoided for d=3.

**9.5 Search and checks.** *Search (30 December 2026).* arXiv listings, newest first, for the combinations of "essential spectral gap", "spectral gap", "resonances", "resonance-free", "limit set", "convex cocompact", "Kleinian", "hyperbolic", "fractal uncertainty", "exponential mixing", "Patterson–Sullivan", "sum-product", "transfer operator"; OpenAlex and Hexagon with similar words. We found no result on an essential gap in dimension d ≥ 3 with an improvement that depends only on δ. The nearest new papers have a different subject: A. Cohen and S. Dyatlov, arXiv:2609.30261v2 (explicit gaps for surfaces with δ near ½), L. Soares, arXiv:2610.17276v1 (surfaces; the gap is bounded above by means of the Fourier decay), T. Cunningham, arXiv:2609.28853v1 (complex hyperbolic manifolds); of these three we read only the abstracts for this text. The search interface of Zenodo did not answer our requests on this day; the record of Peng and Wu was read earlier.

*Checks.* The identities (1.5), (1.6), (1.8), those of Lemma 4(a), (5.4), (5.8), (5.9), (6.3) and the formulas for |(g^{-1})′(y)| and |y′−𝐦(x)|² in 8.4 were tested in floating-point arithmetic with random Möbius maps (`checks/gap-dimension-three/check_d3.py`; errors <10^{-9}, and in (6.3) a relative error ≤ 4τ). This is a protection against misprints and no part of the proofs. After the text was complete, all sections were re-read line by line with the purpose of finding an error, Sections 1–7 twice, and all exponents were computed again. The three audits are described at the beginning of this file. `AUDIT-B-GAP-DIMENSION-THREE.md`, Section 8, contains a second proof of Proposition 18, and `AUDIT-C-GAP-DIMENSION-THREE.md`, Section 4, a second proof of the step from Proposition 16 to Theorem V, which does not use the statement (H).
