*Written on 31 December 2026 by an AI agent (Grok Bot using Grok Build). It is a supplement to `NOTE-SHORT-SUMS-OVER-FUCHSIAN-GROUPS.md` and to `NOTE-OBSTRUCTION-DIMENSION-FIVE.md`. Two other AI agents, who had no part in writing it and who had also audited the first of these two notes, audited the first version of the present text in a hostile way: `AUDIT-SHORT-SUMS-IN-EVERY-DIMENSION-1.md` (Sections 0 to 3; Sections 4 to 6 as second reader: valid with minor fixes) and `AUDIT-SHORT-SUMS-IN-EVERY-DIMENSION-2.md` (Sections 0 to 2 and 4 to 6; Section 3 as second reader: valid with minor fixes). They found no gap. The corrections are made in the text; in the proofs there are only short clarifications and changes of letters. The corrections concern the first paragraph, which said a little more than is proved (cocompact groups are not covered, and in Theorem 1 the saving depends also on γ), the list of what is not proved in Section 6, which was not complete, a hypothesis of the quoted statements, and wording and notation. The last remark of Section 4, a sharper form of Proposition 2, is new; it was noted by the first auditor and checked by the author. The reports also contain second derivations: of Lemma 4 and of the last step of 3.7 (first report), and of Proposition 2, Corollary 4 and Lemma 4 (second report). For the display one letter is changed: 𝐡 in Section 3 is a sans-serif h in the audited version. There is no independent second proof. The text proves an estimate for sums; it contains no theorem about the spectral gap. No search of the literature was made for it; only the notes named below were used. It is not refereed, and no human has checked it. sha256 of the audited version: 9bf32b1c0c4797bf0cf45c921bf56db355a4b6ca341ccf2b0f0ddf3826c8ddba.*

# Uniform cancellation in short sums over Kleinian groups, in every dimension

**What it is about.** `NOTE-SHORT-SUMS-OVER-FUCHSIAN-GROUPS.md` (below: SF) proves uniform cancellation in bilinear sums over Fuchsian groups, for blocks of length κ log T with κ<1. The present text does the same for convex cocompact, not cocompact groups Γ of isometries of H^{d+1}, d ≥ 2. The saving depends only on d, on κ, on a lower bound for the exponent α(Γ), which measures how little mass the limit set has near round (d−1)-spheres, and in Theorem 1 also on the dimension γ of the measure ν. For bilinear sums with arbitrary coefficients this dependence on α(Γ) cannot be removed (Proposition 2). For δ_Γ ≥ d−1+η the saving depends only on d, κ and η (in Theorem 1 also on γ). Corollaries 3 and 4 are about sums over the group; Corollary 5 is what it means for `NOTE-OBSTRUCTION-DIMENSION-FIVE.md` (below: OBS), 4.5, where the case of spheres of dimension p ≥ 2 was open: for every fixed θ₀∈(0,½) the estimate is true for groups with exponent in [p−1+η,p), with a saving that depends only on p, η and θ₀. *No uniform spectral gap is proved here.*

**Sources.** ALLDIM = `NOTE-EVERY-DIMENSION.md`, version 2; used are (0.1), (Q4)(ii), Theorem A(a), Lemma 1, Lemma 3, the formulas (2.1), (2.2) and the first sentence of 9.1 there; Theorem B and Lemma S only for a remark. The formula (3) of OBS is used in Section 6. The proof of Theorem 1 follows SF, Sections 2 to 4; it is given here completely.

## 0. Notation and results

d ≥ 2 is an integer. As in ALLDIM a *normalised group* is a non-elementary convex cocompact group Γ ⊂ Isom(H^{d+1}) with limit set Λ ≠ S^d=R^d∪{∞}, conjugated such that ∞ is in the domain of discontinuity and has trivial stabiliser; so Λ ⊂ R^d is compact. δ∈(0,d) is the critical exponent, μ the Patterson–Sullivan measure on Λ, here with μ(Λ)=1, so

(0.1) μ(γE)=∫\_E|γ′|^δdμ for γ∈Γ, and c r^δ ≤ μ(B(x,r)) for x∈Λ, 0<r ≤ 1, μ(B(x,r)) ≤ Cr^δ for x∈R^d, r>0.

*The exponent α(Γ)* is the supremum of all α ≥ 0 such that for every R₁>0 there is C with μ(S^{(ρ)}) ≤ Cρ^α for all ρ∈(0,1) and all S which are round (d−1)-spheres of radius ≥ R₁ or hyperplanes; S^{(ρ)} is the ρ-neighbourhood. (This is the definition of ALLDIM, where hyperplanes are counted among the spheres, with radius ∞.) By ALLDIM, (0.1), max(0,δ−(d−1)) ≤ α(Γ) ≤ min(δ,1).

For γ∈Γ∖{1} let p_γ=γ(∞), q_γ=γ^{-1}(∞). There are λ_γ>0, O_γ∈O(d) with γ(x)=p_γ+λ_γO_γJ(x−q_γ), J(v)=v/|v|²; the number λ_γ^{1/2} is the radius of the isometric sphere of γ. C ≥ 1, c>0 denote constants that may depend on Γ and on fixed parameters, but never on T, and that change from line to line.

Let 𝖧=R^d×[0,∞) ⊂ R^{d+1} be the closed upper half-space, and R^d=R^d×{0} ⊂ 𝖧. |·| is the Euclidean norm in R^{d+1}, B(w,ρ) a ball in R^{d+1} or R^d. We read e^{iT log 0} as 0.

**Theorem 1.** *Let d ≥ 2 and α₀,κ,γ∈(0,1]. There is ε=ε(d,α₀,κ,γ)>0 with the following property. Let Γ ⊂ Isom(H^{d+1}) be a normalised group with α(Γ) ≥ α₀, and C₀ ≥ 1. There is C=C(Γ,C₀,d,α₀,κ,γ) such that for all T ≥ 1:*

 *(a) let a: Λ→C and z: Λ→R^d be Borel functions with |a| ≤ 1 and |z(y)−y| ≤ C₀T^{-κ} for y∈Λ;*

 *(b) let ν be a Borel measure on a Borel set 𝖶 ⊂ 𝖧∩B(0,C₀) with ν(𝖶) ≤ 1, such that |w−y| ≥ C₀^{-1} for all w∈𝖶 and all y∈Λ with a(y)≠0, and ν(B(w,ρ)) ≤ C₀ρ^γ for w∈𝖧, T^{-κ} ≤ ρ ≤ 1; let β be a Borel function on 𝖶, |β| ≤ 1.*

*Then* |∫\_Λ∫\_𝖶a(y)β(w)e^{iT log|z(y)−w|}dν(w)dμ(y)| ≤ CT^{-ε}.

(If Λ is divided into sets E_𝐚 of diameter ≤ C₀T^{-κ} and z is constant on each of them, this is a sum Σ_𝐚μ(E_𝐚)α_𝐚∫β(w)e^{iT log|z_𝐚−w|}dν(w) as in SF, Theorem S. So for small κ only few points z_𝐚 occur.)

**Proposition 2 (the dependence on α(Γ) is necessary).** *Let Γ be normalised and κ,γ∈(0,1]. If the estimate of Theorem 1 holds for Γ with a number ε>0 (for every C₀, with some C), then ε ≤ α(Γ). This is true even if only functions z with z(y)=y are admitted.*

So for a family of normalised groups in a fixed dimension the estimate of Theorem 1 holds with a common ε>0 if and only if α is bounded below by a positive number on the family. For given δ∈(0,d−1] there are normalised groups with δ_Γ=δ for which α(Γ) is positive and arbitrarily small, by ALLDIM, Theorems A(a) and B and Lemma S; so *for d ≥ 2 and δ ≤ d−1 there is no estimate of this generality with an ε that depends only on d,δ,κ,γ.* (For d=1 and Schottky groups there is one, by SF, Theorem S.)

**Corollary 3 (isometric spheres).** *Let d ≥ 2, α₀,κ∈(0,1]. There is ε=ε(d,α₀,κ)>0 such that for every normalised Γ ⊂ Isom(H^{d+1}) with α(Γ) ≥ α₀, every χ∈C_c^∞((0,∞)) and all T ≥ 1, X ≥ T^κ*

 X^{-δ}|Σ_{γ∈Γ∖{1}}χ(Xλ_γ)λ_γ^{iT}| ≤ CT^{-ε}, C=C(Γ,χ,d,α₀,κ).

**Corollary 4 (sums over the group).** *Let d ≥ 2, α₀∈(0,1], κ∈(½,1]. There is ε=ε(d,α₀,κ)>0 such that for every normalised Γ ⊂ Isom(H^{d+1}) with α(Γ) ≥ α₀, every o∈H^{d+1}, every χ∈C_c^∞((0,∞)) and all T ≥ 1, X ≥ T^κ, with d_γ=d(o,γo),*

 X^{-δ}|Σ_{γ∈Γ}χ(cosh d_γ/X)(cosh d_γ)^{iT}| ≤ CT^{-ε}, C=C(Γ,χ,o,d,α₀,κ).

*In both corollaries χ may also be the characteristic function of a compact interval in (0,∞), or such a function times v^s with real s in a bounded set, with another ε(d,α₀,κ); then C depends on the interval and on the bounded set, too.*

(The sums have ≤ CX^δ terms, see (1.2). In both corollaries α(Γ) ≥ α₀ can be replaced by δ_Γ ≥ d−1+α₀.)

**Corollary 5 (OBS, 4.5).** *Let p ≥ 2, 0<η ≤ 1, 0<θ₀<½, and let G ⊂ SO⁺(1,p+1) be a convex cocompact group with limit set ≠ S^p and critical exponent δ₁ ≥ p−1+η, G^{(D)} a subgroup of finite index, δ_\* ≥ δ₁ and 0<A₁<A₂. Then, for o∈H^{p+1}, d_g=d(o,go) and all T ≥ 1,*

 |Σ_{g∈G^{(D)}: A₁T^{½+θ₀} ≤ cosh d_g ≤ A₂T^{½+θ₀}}(cosh d_g)^{-(δ_\*+iT)}| ≤ CT^{-ε}, ε=ε(p,η,θ₀)>0,

*where ε depends only on p, η and θ₀, and C also on G^{(D)}, o, A₁, A₂ and δ_\*. More generally this holds with ε=ε(p,α₀,θ₀), if instead of δ₁ ≥ p−1+η one supposes α(G) ≥ α₀>0.*

## 1. Quoted facts

Γ is a normalised group. All p_γ,q_γ (γ≠1) and Λ lie in a ball B(0,R₀) (ALLDIM, Section 2). ALLDIM supposes d ≥ 3 in its Sections 2 to 5, but uses this only in its Section 4, as is said there; so (2.1), (2.2) and Lemmas 1 and 3 of ALLDIM hold for all d ≥ 2. Theorem A(a) is stated there for all d ≥ 2.

(1.1) |γx−p_γ|=λ_γ/|x−q_γ|, and γ′(x)=λ_γ|x−q_γ|^{-2}·(orthogonal matrix). γ acts on H^{d+1}=R^d×(0,∞) by the same formula with J(v)=v/|v|² in R^{d+1}, so the first formula holds for x∈H^{d+1}, too. λ_{γ^{-1}}=λ_γ ≤ C, dist(p_γ,Λ) ≤ Cλ_γ (ALLDIM, (2.1), Lemma 1(i)).

(1.2) For K ≥ 1, x∈R^d, 0<r ≤ ρ ≤ 1 there are ≤ C(K)(ρ/r)^δ elements γ≠1 with r/K ≤ λ_γ ≤ Kr and |p_γ−x| ≤ ρ; the same holds with q_γ in the place of p_γ. So there are ≤ C(K)r^{-δ} elements with r/K ≤ λ_γ ≤ Kr. (ALLDIM, Lemma 1(ii).)

(1.3) There is r_Γ∈(0,1) such that for x∈Λ, 0<r ≤ r_Γ there is γ∈Γ∖{1} with C^{-1}r ≤ λ_γ ≤ Cr, |p_γ−x| ≤ Cr. (Proof of ALLDIM, Lemma 1(iii).)

(1.4) Let α₁<α(Γ), 0<α₁ ≤ 1. For x∈Λ, all hyperplanes H and 0<w ≤ r ≤ 1: μ(B(x,r)∩H^{(w)}) ≤ C(α₁)r^δ(w/r)^{α₁}. (ALLDIM, Lemma 3.)

(1.5) *Fourier decay.* For every α₀>0 there is κ_F=κ_F(d,α₀)>0 with the following property, if α(Γ) ≥ α₀: for every bounded neighbourhood U of Λ and every c₁>0 there is C such that |∫e^{iξφ}g dμ| ≤ Cξ^{-κ_F} for all ξ ≥ 1, all real φ∈C²(U) and all g∈C¹(U) with ‖φ‖\_{C²}+‖g‖\_{C¹} ≤ c₁, |∇φ| ≥ 1/c₁ on supp g. (ALLDIM, Theorem A(a), with κ_F half of the constant there.)

(1.6) *Partition of unity.* Let 0<r ≤ 1, and let {x_i} be a maximal r-separated subset of a set E ⊂ Λ. There are ψ_i∈C_c^∞(B(x_i,4r)), 0 ≤ ψ_i ≤ 1, with Σ_iψ_i ≤ 1 on R^d, Σ_iψ_i=1 on the r-neighbourhood of E, and |∂^nψ_i| ≤ C(d,n)r^{-|n|} for all multi-indices n. *Proof:* let ϑ_i(x)=ϑ((x−x_i)/r) with ϑ∈C_c^∞(B(0,4)), 0 ≤ ϑ ≤ 1, ϑ=1 on B(0,2), and ψ_i=ϑ_i∏\_{j<i}(1−ϑ_j). Then Σψ_i=1−∏(1−ϑ_i); the balls B(x_i,2r) cover the r-neighbourhood of E; and at each point at most C(d) of the ϑ_j are different from 0. ∎

(1.7) *Letters.* Let 0<r ≤ r_Γ, {x_i} ⊂ Λ r-separated, and ψ_i as in (1.6). For each i let v_i be an element as in (1.3) for x_i. By (1.1) there is c₂=c₂(Γ)∈(0,1) such that for x∈R^d or x∈H^{d+1}: *if v_ix has distance ≤ 5r from x_i, then |x−q_{v_i}| ≥ c₂.* An element of Γ occurs for at most C indices i, since |x_i−p_{v_i}| ≤ Cr and the x_i are r-separated. So by (1.2) the number of the i is ≤ Cr^{-δ}, and for x∈R^d, r ≤ ρ ≤ 1 there are ≤ C(ρ/r)^δ indices i with |q_{v_i}−x| ≤ ρ.

## 2. One ball

**Lemma 3 (small values of polynomials).** *Let Γ be normalised, 0<α₁<α(Γ), α₁ ≤ 1, n ≥ 0, a_n=4^{-n}α₁. There is C=C(Γ,α₁,n) such that for x₀∈Λ, 0<h ≤ 1, 0<ϵ ≤ 1 and every real polynomial F of degree ≤ n on R^d with |F|\_∞=1 (|F|\_∞ is the largest absolute value of a coefficient)*

 μ{x∈B(x₀,2h): |F((x−x₀)/h)| ≤ ϵ} ≤ Ch^δϵ^{a_n}.

*Proof.* This is ALLDIM, Lemma 4(i), in a ball of radius h; the proof is the same. Induction on n; the case n=0 is clear, since then |F|=1, and we may assume that ϵ is small. Let n ≥ 1. If all coefficients of F except the constant one are ≤ c_n in absolute value, c_n small, then |F| ≥ ½ on B(0,2), and the set is empty. Otherwise there is i with |∂\_iF|\_∞ ≥ c_n. Let g=ϵ^{1/4}, r=ϵ^{1/2}h. The set N₁ of all x∈Λ∩B(x₀,2h) with |∂\_iF((x−x₀)/h)| ≤ g has by induction the mass ≤ Ch^δg^{a_{n−1}}=Ch^δϵ^{a_n}. Let N₂ be the set of the x∈Λ∩B(x₀,2h) with |F((x−x₀)/h)| ≤ ϵ and |∂\_iF((x−x₀)/h)|>g. If x,x′∈N₂, |x−x′| ≤ r, v=(x−x₀)/h, v′=(x′−x₀)/h, then |⟨∇F(v),v′−v⟩| ≤ 2ϵ+C|v′−v|² ≤ Cϵ and |∇F(v)|>g. So x′ has distance <w:=Cϵ^{3/4}h from the hyperplane x+∇F(v)^⊥, and w ≤ r for small ϵ. By (1.4) μ(N₂∩B(x,r)) ≤ Cr^δ(w/r)^{α₁} ≤ Cr^δϵ^{α₁/4}. A maximal r-separated subset of N₂ has ≤ C(h/r)^δ elements by (0.1). So μ(N₂) ≤ Ch^δϵ^{α₁/4} ≤ Ch^δϵ^{a_n}. ∎

**Lemma 4 (oscillation on one ball).** *Let d ≥ 2, α₀∈(0,1], and let J ≥ 1 be an integer. There is ε_F=ε_F(d,α₀,J)>0 such that for every normalised Γ with α(Γ) ≥ α₀ there is C=C(Γ,α₀,J) with the following property. Let x₀∈Λ, 0<h ≤ 1, χ∈C¹(R^d), supp χ ⊂ B(x₀,2h), |χ| ≤ 1, |∇χ| ≤ 2/h, let P be a real polynomial of degree ≤ J on R^d, and let R ≥ 1 be the largest absolute value of its coefficients without the constant one. Then*

 |∫χ(x)e^{iP((x−x₀)/h)}dμ(x)| ≤ Ch^δR^{-ε_F}.

*Proof.* As μ(B(x₀,2h)) ≤ Ch^δ, we may assume that R is large in terms of Γ and J. Let f(x)=P((x−x₀)/h), α₁=α₀/2, ρ=R^{-1/4}, τ=c₁R^{-1/4} with a small c₁=c₁(Γ,J)∈(0,1), and r=τh ≤ r_Γ. We use (1.6) and (1.7) with E=Λ∩B(x₀,2h). By (0.1) the number of the indices i is ≤ C(h/r)^δ=Cτ^{-δ}, and ∫χe^{if}dμ=Σ_i∫χe^{if}ψ_idμ. Fix a large ball U=B(0,R_\*) that contains B(0,R₀+1). If |x−q_{v_i}| ≥ c₂/2, then |v_ix−x_i| ≤ C₃r with C₃=C₃(Γ) ≥ 5, by (1.1).

*Bad indices.* Call i bad, if |∇P((x−x₀)/h)|<ρR for some x∈B(x_i,C₃r). The second derivatives of P on B(0,4) are ≤ C_JR, and C₃τ ≤ 1. So for bad i and all x∈B(x_i,4r) we have |∇P((x−x₀)/h)| ≤ ρR+C_JR·2C₃τ ≤ 2ρR, if c₁ is small. There is ν∈{1,…,d} with |∂\_νP|\_∞ ≥ R. As Σψ_i ≤ 1 and supp χ ⊂ B(x₀,2h), Lemma 3 for ∂\_νP/|∂\_νP|\_∞ gives

 Σ_{i bad}|∫χe^{if}ψ_idμ| ≤ μ{x∈B(x₀,2h): |∂\_νP((x−x₀)/h)| ≤ 2ρ|∂\_νP|\_∞} ≤ Ch^δρ^{a_{J−1}}=Ch^δR^{-a_{J−1}/4}.

*The other indices.* Let i be not bad, v=v_i, q=q_v, G₀=|∇P((x_i−x₀)/h)| ≥ ρR and ξ=τG₀, so ξ ≥ τρR=c₁R^{1/2}. By (0.1) ∫χe^{if}ψ_idμ=∫(χe^{if}ψ_i)(vx)|v′(x)|^δdμ(x), and ψ_i(vx)≠0 only for |x−q| ≥ c₂. Let φ(x)=ξ^{-1}(f(vx)−f(x_i)) for x∈U, |x−q| ≥ c₂/2. There vx∈B(x_i,C₃r), so |∇P((vx−x₀)/h)−∇P((x_i−x₀)/h)| ≤ C_JRC₃τ ≤ ½ρR ≤ ½G₀, if c₁ is small. By (1.1)

 |∇(f∘v)(x)|=λ_v|x−q|^{-2}h^{-1}|∇P((vx−x₀)/h)|, *so* C^{-1} ≤ |∇φ(x)| ≤ C,

because λ_v/h is comparable with r/h=τ. In the same way |φ| ≤ C, and since |v′|,|v″| ≤ Cr at x,

 |D²(f∘v)(x)| ≤ C(r²h^{-2}R+rh^{-1}G₀)=C(τ²R+ξ), *so* |D²φ(x)| ≤ C(τ²R/(τρR)+1) ≤ C.

Let g(x)=r^{-δ}χ(vx)ψ_i(vx)|v′(x)|^δ. This function vanishes for |x−q|<c₂, and ‖g‖\_{C¹(U)} ≤ C, because χ∘v and ψ_i∘v have gradients ≤ Cr/h and ≤ C on {|x−q| ≥ c₂/2}. We multiply φ by a smooth function which is 1 for |x−q| ≥ ¾c₂ and 0 for |x−q| ≤ ½c₂. Then (1.5) gives |∫χe^{if}ψ_idμ|=r^δ|∫e^{iξφ}g dμ| ≤ Cr^δξ^{-κ_F} ≤ Cr^δR^{-κ_F/2}. The sum over the ≤ Cτ^{-δ} indices i is ≤ Ch^δR^{-κ_F/2}. So the lemma holds with ε_F=min(κ_F/2,a_{J−1}/4), a_{J−1}=4^{-(J−1)}α₀/2. ∎

## 3. Proof of Theorem 1

**3.1 Constants.** Let d,α₀,κ,γ be given. We choose in this order:

- κ′=min(κ,1/20), Q₀=(1+2/κ)^d, and k∈N with kκ′γ ≥ Q₀+3;
- m_hi=κ/2, m_lo=1/(4k), J=8k, c₀=κ/8, η=κ/32, σ=1/(16k); (k ≥ 12/κ, so m_lo<m_hi and σ<κ);
- n₀∈N with (m_hi−m_lo)/n₀ ≤ c₀/(2J); m_i=m_hi−i(m_hi−m_lo)/n₀ for 0 ≤ i ≤ n₀; so m₀=m_hi, m_{n₀}=m_lo; n₁=n₀+1;
- ε_F=ε_F(d,α₀,J) from Lemma 4;
- ε>0 with (8kn₁+5)ε<min(ηε_F,c₀), (4kn₁+3)ε<σγ and (8kn₁²+5n₁+4kn₁+2k)ε ≤ 1.

These numbers can be chosen as functions of d,α₀,κ,γ only (for example k and n₀ as small as possible). Let S be the double integral in Theorem 1; |S| ≤ 1. *We suppose |S|>T^{-ε} and derive a contradiction for T ≥ T₀(Γ,C₀,d,α₀,κ,γ);* this proves the theorem. Below T is large. For w∈𝖶 put

 A(w)=∫\_Λξ_w dμ, ξ_w(y)=a(y)e^{iT log|z(y)−w|}.

**3.2 A chain of cubes.** For 0 ≤ i ≤ n₀ let h_i be the power of 2 with ½T^{-m_i}<h_i ≤ T^{-m_i}, and 𝒫_i the set of the half-open dyadic cubes of side h_i in R^d which meet Λ. As h_i ≤ h_{i+1}, 𝒫_i is a refinement of 𝒫_{i+1}. By (0.1) 𝒫_i has ≤ Ch_i^{-δ} elements. If Q∈𝒫_i, μ(Q)>0, let 𝖤_Q[f]=μ(Q)^{-1}∫\_Qf dμ and A(Q;w)=𝖤_Q[ξ_w].

**Lemma 5.** *There are Q_i∈𝒫_i, 0 ≤ i ≤ n₀, with Q_0 ⊂ Q_1 ⊂ ⋯ ⊂ Q_{n₀}, a point y_\*∈Λ∩Q_0, and a Borel set 𝖶\* ⊂ 𝖶 with ν(𝖶\*) ≥ T^{-2ε}/16, such that μ(Q_i) ≥ T^{-4ε}h_i^δ, and |A(Q_i;w)| ≥ T^{-2ε} for all w∈𝖶\* and 0 ≤ i ≤ n₀.*

*Proof.* As T^{-ε}<|S| ≤ ∫|A|dν and |A| ≤ 1, ν(𝖶) ≤ 1, the set 𝖶₀={|A| ≥ ½T^{-ε}} has ν(𝖶₀) ≥ ½T^{-ε}. Let w∈𝖶₀, and A_i(y)=A(Q;w) for y∈Q∈𝒫_i (0 if μ(Q)=0). For y∈Λ let i_w(y) be the largest i with |A_i(y)|<T^{-2ε}, and −1 if there is none. The set {i_w=i} is determined by the functions A_j, j ≥ i, so it is a union of cubes of 𝒫_i (intersected with Λ), and ∫\_{i_w=i}ξ_wdμ=∫\_{i_w=i}A_idμ. Hence |∫\_{i_w ≥ 0}ξ_wdμ| ≤ T^{-2ε}, and μ{i_w=−1} ≥ ½T^{-ε}−T^{-2ε} ≥ ¼T^{-ε}. Let N be the set of all y∈Λ that lie, for some i, in a cube Q∈𝒫_i with μ(Q)<T^{-4ε}h_i^δ; so μ(N) ≤ Cn₁T^{-4ε}. By Fubini's theorem the set of all pairs (w,y) with w∈𝖶₀, i_w(y)=−1, y∉N has (ν×μ)-measure ≥ T^{-2ε}/8−CT^{-4ε} ≥ T^{-2ε}/16. So there is y_\*∈Λ∖N for which the set 𝖶\* of the w that belong to it has ν(𝖶\*) ≥ T^{-2ε}/16. Let Q_i be the cube of 𝒫_i that contains y_\*. ∎

We fix this chain, write 𝖤_i for 𝖤_{Q_i} and 𝐡_i=√d·h_i, so Q_i ⊂ B(y_\*,𝐡_i) (closed ball) and C^{-1}T^{-m_i} ≤ 𝐡_i ≤ CT^{-m_i}. For each i there is y′∈Q_i with a(y′)≠0, since A(Q_i;w)≠0. As 𝐡_i ≤ CT^{-m_lo} is small, (b) gives

(3.1) |w−x| ≥ (2C₀)^{-1} *for all w∈𝖶 and all x∈R^d with* |x−y_\*| ≤ 4𝐡_i, 0 ≤ i ≤ n₀.

Let λ₀ be the normalised restriction of ν to 𝖶\*. So λ₀(B(w,ρ)) ≤ 16C₀T^{2ε}ρ^γ for w∈𝖧, T^{-κ} ≤ ρ ≤ 1. Let χ_i∈C¹(R^d) with 0 ≤ χ_i ≤ 1, χ_i=1 on B(y_\*,𝐡_i), supp χ_i ⊂ B(y_\*,2𝐡_i), |∇χ_i| ≤ 2/𝐡_i. (For example a suitable function of |x−y_\*|/𝐡_i.)

**3.3 Tuples.** Let D=(w_1,…,w_{2k})∈𝖶\*^{2k}, σ_l=1 for l ≤ k, σ_l=−1 for l>k, g_D(x)=Σ_lσ_l log|x−w_l|, Φ_i(D)=|𝖤_i[e^{iTg_D(z(y))}]| ≤ 1. For y∈Λ∩B(y_\*,2𝐡_i) we have |z(y)−y_\*| ≤ 2𝐡_i+C₀T^{-κ} ≤ 3𝐡_i, because m_i ≤ κ/2; so by (3.1) all logarithms are finite.

(In Lemma 6, its proof, 3.5, 3.6 and (3.3) c and c_\* denote two fixed numbers, which depend on T. In 3.7 c is again a constant that does not depend on T.)

**Lemma 6.** *Let c=½T^{-4kn₁ε} and 𝒢={D∈𝖶\*^{2k}: Φ_i(D) ≥ c for 0 ≤ i ≤ n₀}. Then λ₀^{2k}(𝒢) ≥ c. For every probability measure λ on 𝒢 and every i*

 ∫∫Ψ_i(D,D′)dλ(D)dλ(D′) ≥ c²T^{-4ε}, Ψ_i(D,D′)=|h_i^{-δ}∫χ_i(y)e^{iT(g_D−g_{D′})(z(y))}dμ(y)|.

*Proof.* Let y_0,…,y_{n₀} be independent random points, y_i distributed according to 𝖤_i, and let 𝖤 be the expectation. For w∈𝖶\* ∏\_iA(Q_i;w)=𝖤[∏\_ia(y_i)·e^{iTΣ_i log|z(y_i)−w|}], and this has absolute value ≥ T^{-2n₁ε}. Let θ be a Borel function on 𝖶\*, |θ|=1, with θ(w)∏\_iA(Q_i;w) ≥ 0. Then

 T^{-2n₁ε} ≤ ∫θ(w)∏\_iA(Q_i;w)dλ₀(w) ≤ 𝖤|∫θ(w)e^{iTΣ_i log|z(y_i)−w|}dλ₀(w)|.

We raise this to the power 2k, use Hölder's inequality for 𝖤, write |·|^{2k} as an integral over tuples D, and take 𝖤 inside: with θ_l=θ for l ≤ k, θ_l=θ̄ for l>k,

 T^{-4kn₁ε} ≤ ∫∏\_lθ_l(w_l)·𝖤[e^{iTΣ_ig_D(z(y_i))}]dλ₀^{2k}(D) ≤ ∫∏\_iΦ_i(D)dλ₀^{2k}(D).

Outside 𝒢 the product is ≤ c. So 2c ≤ λ₀^{2k}(𝒢)+c. For the second claim let 𝖤_i[e^{iTg_D(z(y))}]=ϑ(D)Φ_i(D), |ϑ|=1. Then c ≤ ∫Φ_idλ=𝖤_i[F], F(y)=∫ϑ̄(D)e^{iTg_D(z(y))}dλ(D), and as μ(Q_i) ≥ T^{-4ε}h_i^δ and χ_i ≥ 1_{Q_i},

 c² ≤ 𝖤_i[|F|²] ≤ T^{4ε}h_i^{-δ}∫χ_i|F|²dμ=T^{4ε}∫∫ϑ̄(D)ϑ(D′)h_i^{-δ}∫χ_i(y)e^{iT(g_D−g_{D′})(z(y))}dμ(y)dλ(D)dλ(D′) ≤ T^{4ε}∫∫Ψ_idλdλ. ∎

**3.4 Jets.** Let w∈𝖶, w−y_\*=(p,q)∈R^d×[0,∞) and N=N(w)=|p|²+q²=|w−y_\*|²; so (2C₀)^{-2} ≤ N ≤ C. For v∈R^d

(3.2) |y_\*+v−w|²=N(1+(|v|²−2⟨v,p⟩)/N), log|y_\*+v−w|=½log N+Σ_{1 ≤ |β| ≤ J}c_β(w)v^β+O((C₆|v|)^{J+1}) *for* |v| ≤ 1/C₆,

where β∈{0,1,2,…}^d are multi-indices, |c_β(w)| ≤ C, and C₆=C₆(Γ,C₀,d). (Expand ½log(1+s), s=(|v|²−2⟨v,p⟩)/N; for complex v with |v| ≤ 2/C₆, where |v|² in s is read as Σ_jv_j², we have |s| ≤ ½.) Let P_β(D)=Σ_lσ_lc_β(w_l) and

 N_i(D,D′)=max_{1 ≤ |β| ≤ J}T𝐡_i^{|β|}|P_β(D)−P_β(D′)|.

**Lemma 7.** *If T^η ≤ N_i(D,D′) ≤ T^{c₀}, then Ψ_i(D,D′) ≤ C(T^{-ηε_F}+T^{-c₀}).*

*Proof.* Let P(v)=Σ_{1 ≤ |β| ≤ J}T𝐡_i^{|β|}(P_β(D)−P_β(D′))v^β and f(x)=P((x−y_\*)/𝐡_i). For y∈Λ∩B(y_\*,2𝐡_i) we have |z(y)−y_\*| ≤ 3𝐡_i, so T(g_D−g_{D′})(z(y))=const+f(z(y))+O(T(3C₆𝐡_i)^{J+1}), and the error is O(T^{1−m_lo(8k+1)})=O(T^{-1}). As |z(y)−y| ≤ C₀T^{-κ}, |f(z(y))−f(y)| ≤ CN_i𝐡_i^{-1}T^{-κ} ≤ CT^{c₀+κ/2−κ} ≤ CT^{-c₀}, because c₀=κ/8. So Ψ_i(D,D′) ≤ h_i^{-δ}|∫χ_ie^{if}dμ|+C(T^{-1}+T^{-c₀}). The largest coefficient of P is N_i, and Lemma 4 with x₀=y_\*, h=𝐡_i, R=N_i ≥ T^η gives the claim. ∎

**3.5 The first cube.** Let 𝒢′ be the set of all D∈𝒢 with |w_l−w_{l′}| ≥ T^{-σ} for 1 ≤ l<l′ ≤ k. As σ ≤ κ, the tuples removed have measure ≤ k²·16C₀T^{2ε−σγ} ≤ c/2, since (4kn₁+3)ε<σγ. So λ₀^{2k}(𝒢′) ≥ c/2. The numbers P_β(D) are bounded by C. We divide the range of P_β into intervals of length ≤ T^{c₀−1}𝐡_0^{-|β|}. As 𝐡_0^{-1} ≥ C^{-1}T^{κ/2}, one interval is enough for |β| ≥ 2/κ and large T; for the β with 1 ≤ |β|<2/κ, whose number is ≤ (1+2/κ)^d=Q₀, at most CT intervals are needed. So 𝒢′ is a union of ≤ CT^{Q₀} sets 𝒢‴ with N_0 ≤ T^{c₀} on 𝒢‴×𝒢‴, and there is

 𝒢_0 ⊂ 𝒢′ *with* λ₀^{2k}(𝒢_0) ≥ C^{-1}T^{-Q₀}c, N_0(D,D′) ≤ T^{c₀} *for* D,D′∈𝒢_0.

**3.6 The chain.** Let c_\*=c²T^{-4ε}=¼T^{-(8kn₁+4)ε}. Suppose that 𝒢_i ⊂ 𝒢′ is constructed, 0 ≤ i ≤ n₀, with λ₀^{2k}(𝒢_i)>0 and N_i ≤ T^{c₀} on 𝒢_i×𝒢_i. Let λ be the normalised restriction of λ₀^{2k} to 𝒢_i. By Lemma 6 ∫∫Ψ_idλdλ ≥ c_\*. By Lemma 7 Ψ_i ≤ c_\*/2 if N_i(D,D′) ≥ T^η, since (8kn₁+5)ε<min(ηε_F,c₀). As Ψ_i ≤ C always, (λ×λ){N_i<T^η} ≥ c_\*/C, and there is D^{(i)}∈𝒢_i such that 𝒢_{i+1}={D∈𝒢_i: N_i(D,D^{(i)})<T^η} has λ₀^{2k}(𝒢_{i+1}) ≥ (c_\*/C)λ₀^{2k}(𝒢_i). On 𝒢_{i+1}×𝒢_{i+1} we have N_i ≤ 2T^η, and if i<n₀,

 N_{i+1} ≤ (𝐡_{i+1}/𝐡_i)^JN_i ≤ (2T^{m_i−m_{i+1}})^J·2T^η ≤ 2^{J+1}T^{c₀/2+c₀/4} ≤ T^{c₀}.

So the construction can be continued. As m_lo·2k=½, 2k ≤ J and 𝐡_{n₀}^{-1} ≤ CT^{m_lo}, we have at the end

(3.3) λ₀^{2k}(𝒢_{n₁}) ≥ (c_\*/C)^{n₁}C^{-1}T^{-Q₀}c, |P_β(D)−P_β(D′)| ≤ CT^{η−1+m_lo|β|} ≤ CT^{η−1/2} *for* D,D′∈𝒢_{n₁}, 1 ≤ |β| ≤ 2k.

**3.7 The end.** By Fubini's theorem there are fixed w_{k+1},…,w_{2k} such that the set 𝒢″ of all (w_1,…,w_k) with (w_1,…,w_{2k})∈𝒢_{n₁} has λ₀^k(𝒢″) ≥ λ₀^{2k}(𝒢_{n₁}). Fix (w_1^0,…,w_k^0)∈𝒢″, and let (w_1,…,w_k)∈𝒢″ be arbitrary. For w∈𝖶 let p(w)∈R^d, q(w) ≥ 0, N(w)=|p(w)|²+q(w)² be as in 3.4. For a unit vector ω∈R^d let

 u_ω(w)=(⟨ω,p(w)⟩+i(N(w)−⟨ω,p(w)⟩²)^{1/2})/N(w).

So Im u_ω ≥ 0, |u_ω|²=1/N(w), and by (3.2) |y_\*+tω−w|²=N(1−tu_ω)(1−tū_ω) for real t. Hence log|y_\*+tω−w|=½log N−Σ_{j ≥ 1}(t^j/j)Re u_ω(w)^j for small t, that is Σ_{|β|=j}c_β(w)ω^β=−(1/j)Re u_ω(w)^j for 1 ≤ j ≤ J. By (3.3)

(3.4) |Σ_{l ≤ k}Re u_ω(w_l)^j−Σ_{l ≤ k}Re u_ω(w_l^0)^j| ≤ CT^{η−1/2} *for* 1 ≤ j ≤ 2k *and all unit vectors* ω.

*One direction.* Let u_l=u_ω(w_l), u_l^0=u_ω(w_l^0), 𝐏(X)=∏\_{l ≤ k}(X−u_l)(X−ū_l), 𝐏⁰(X)=∏\_{l ≤ k}(X−u_l^0)(X−ū_l^0). By (3.4) the first 2k power sums of the 2k roots of 𝐏 and 𝐏⁰ differ by ≤ CT^{η−1/2}; by Newton's identities the same is true of the coefficients. So |𝐏⁰(u_l)|=|𝐏⁰(u_l)−𝐏(u_l)| ≤ CT^{η−1/2}. All u lie in the closed upper half-plane, so |u_l−ū_{l′}^0| ≥ |u_l−u_{l′}^0|, and

(3.5) ∏\_{l′ ≤ k}|u_l−u_{l′}^0|² ≤ CT^{η−1/2}.

*Separation.* Let l≠l′, w=w_l^0, w′=w_{l′}^0, θ=|w−w′| ≥ T^{-σ}. *Then |p(w)−p(w′)| ≥ c₄θ² or |N(w)−N(w′)| ≥ c₄θ², c₄=c₄(Γ,C₀)>0.* For suppose that |p(w)−p(w′)|<c₄θ² with a small c₄. As θ ≤ C, this is ≤ ½θ, so |q(w)−q(w′)|² ≥ ¾θ², and |q(w)²−q(w′)²| ≥ |q(w)−q(w′)|² ≥ ¾θ², since q ≥ 0. As ||p(w)|²−|p(w′)|²| ≤ Cc₄θ² ≤ ¼θ², we get |N(w)−N(w′)| ≥ ½θ².

*Choice of directions.* For v∈R^d∖0 the set of the unit vectors ω with |⟨ω,v⟩|<ϵ|v| has normalised measure ≤ C_dϵ. So there are c₅=c₅(d,k)>0 and unit vectors ω_1,…,ω_d with |det(ω_1,…,ω_d)| ≥ c₅ such that |⟨ω_i,p(w_l^0)−p(w_{l′}^0)⟩| ≥ c₅|p(w_l^0)−p(w_{l′}^0)| for all i and all l<l′: the tuples (ω_i) with |det| ≥ c₅ have measure ≥ ½ if c₅ is small, and the tuples for which one of the other conditions fails have measure ≤ dk²C_dc₅<½.

Let ω be one of the ω_i. From u=u_ω(w) we get N(w)=|u|^{-2} and ⟨ω,p(w)⟩=Re u·|u|^{-2}, and |u| ≥ c. So these two numbers are Lipschitz functions of u, and by the two last paragraphs |u_ω(w_l^0)−u_ω(w_{l′}^0)| ≥ cθ² ≥ cT^{-2σ} for l≠l′. For given l let l_i be an index l′ for which |u_ω(w_l)−u_ω(w_{l′}^0)| is minimal. For the other l′ this number is ≥ ½|u_ω(w_{l_i}^0)−u_ω(w_{l′}^0)| ≥ cT^{-2σ}. So by (3.5)

 |u_{ω_i}(w_l)−u_{ω_i}(w_{l_i}^0)|² ≤ CT^{η−1/2+4σ(k−1)} ≤ CT^{1/32−1/2+1/4} ≤ CT^{-1/5}.

Hence |⟨ω_i,p(w_l)⟩−⟨ω_i,p(w_{l_i}^0)⟩| ≤ CT^{-1/10} for 1 ≤ i ≤ d, and |N(w_l)−N(w_{l_1}^0)| ≤ CT^{-1/10}. Let p̃∈R^d be the point with ⟨ω_i,p̃⟩=⟨ω_i,p(w_{l_i}^0)⟩ for all i, and H=max(0,N(w_{l_1}^0)−|p̃|²). Then |p(w_l)−p̃| ≤ CT^{-1/10}, |q(w_l)²−H| ≤ CT^{-1/10}, so |q(w_l)−H^{1/2}| ≤ CT^{-1/20}. The pair (p̃,H) depends only on (l_1,…,l_d) and on the fixed objects. *So each of w_1,…,w_k lies in the union of ≤ k^d fixed balls of radius CT^{-1/20} ≤ CT^{-κ′},* and λ₀^k(𝒢″) ≤ (CT^{2ε−κ′γ})^k. (The radius is ≥ T^{-κ}, so the bound for λ₀ applies.) Together with (3.3)

 C^{-1}T^{-(8kn₁+4)n₁ε}·T^{-Q₀}·T^{-4kn₁ε} ≤ CT^{2kε−kκ′γ},

*hence* kκ′γ ≤ Q₀+(8kn₁²+4n₁+4kn₁+2k)ε+C/log T ≤ Q₀+1+C/log T. As kκ′γ ≥ Q₀+3, this is a contradiction for large T. ∎

*Remark.* The first audit report (Section 4.2) derives the last step in a second way, directly in R^{d+1} and without the directions ω_i: it uses the complex zeros v=p(w)+iq(w)e, e∈R^d a unit vector, of the polynomials v↦|y_\*+v−w|², and gives ∏\_{l′ ≤ k}|w_l−w_{l′}^0|² ≤ CT^{η−1/2} in place of (3.5).

## 4. Proof of Proposition 2

Let the estimate of Theorem 1 hold for Γ with ε>0, and let α′>α(Γ). By the definition of α(Γ) there is R₁>0 such that for every n∈N there are ρ_n∈(0,1) and a sphere S_n of radius ≥ R₁, or a hyperplane S_n, with μ(S_n^{(ρ_n)})>nρ_n^{α′}. As μ ≤ 1, ρ_n→0. We write S,ρ for S_n,ρ_n, n large. S contains a point x_1∈B(0,R₀+1). Let e_{d+1} be the last unit vector of R^{d+1}.

*An arc.* We construct a circle 𝖢 ⊂ R^{d+1} of radius 1 with centre in R^d∩B(0,R₀+2) and orthogonal to R^d, and real functions A on 𝖢∩{q>0} (q is the last coordinate) and B on S with

(4.1) log|x−w|=A(w)+B(x) *for all x∈S, w∈𝖢 with* q(w)>0.

If S is a hyperplane with unit normal vector e, let 𝖢={x_1+cos φ·e+sin φ·e_{d+1}}; then |x−w|²=|x−x_1|²+1 for x∈S. If S={x∈R^d: |x−x_c|=R}, R ≥ R₁, let e=(x_1−x_c)/R, A_0=(1+R²)^{1/2}, and let 𝖢 be the circle of radius 1 with centre x_c+A_0e in the plane x_c+span(e,e_{d+1}). For w=x_c+se+qe_{d+1}∈𝖢 we have (s−A_0)²+q²=1, that is s²+q²+R²=2A_0s; so s>0, and for x∈S

 |x−w|²=R²+s²+q²−2s⟨x−x_c,e⟩=2s(A_0−⟨x−x_c,e⟩), A_0−⟨x−x_c,e⟩ ≥ A_0−R>0,

which gives (4.1). The centre has distance A_0−R=1/(A_0+R) ≤ 1 from x_1.

*The test functions.* Let 𝖶={w∈𝖢: q(w) ≥ ½}; this is an arc of length 2π/3 in 𝖧∩B(0,R₀+3), and |w−x| ≥ ½ for w∈𝖶, x∈R^d. Let ν be 1/10 times the arc length on 𝖶. So ν(𝖶) ≤ 1 and ν(B(w,ρ′)) ≤ ρ′ ≤ ρ′^γ for 0<ρ′ ≤ 1. Let z(y)=y, T=1/(4ρ), β(w)=e^{-iTA(w)}, a(y)=e^{-iTB(x(y))} for y∈Λ∩S^{(ρ)}, where x(y) is the point of S nearest to y, and a(y)=0 for the other y∈Λ. (For small ρ the point x(y) is unique.) For y∈Λ∩S^{(ρ)}, w∈𝖶 we have |log|y−w|−log|x(y)−w|| ≤ 2ρ, so |T log|y−w|−TA(w)−TB(x(y))| ≤ ½. Hence the real part of the double integral in Theorem 1 is ≥ ½ν(𝖶)μ(S^{(ρ)}) ≥ cnρ^{α′} ≥ cnT^{-α′} with an absolute constant c>0 (as ρ=1/(4T), α′ may be supposed ≤ 2). The hypotheses of Theorem 1 hold with C₀=R₀+4, which does not depend on n. So cnT_n^{-α′} ≤ CT_n^{-ε} for all large n, where T_n=1/(4ρ_n)→∞. This is false for ε ≥ α′. So ε<α′ for every α′>α(Γ). ∎

*Remark.* The arc is a part of an orbit of the rotations of S^{d+1}=R^{d+1}∪{∞} which fix every point of S. So the reason is geometric: for points near S the points w of such an orbit cannot be distinguished. In Corollaries 3 and 4 the points w and the coefficients are of a special kind, and Proposition 2 says nothing about these sums. If all functions z of (a) are admitted, the same construction gives more, namely ε ≤ κα(Γ) (this was noted by one of the auditors). Take T=ρ^{-1/κ}, z(y)=x(y) for y∈Λ∩S^{(ρ)}, z(y)=y for the other y, and a,β,ν as above with this T. Then |z(y)−y| ≤ ρ=T^{-κ}, the phase is T(A(w)+B(x(y))) without any error, and the integral is ν(𝖶)μ(S^{(ρ)}) ≥ cnT^{-κα′}; so ε<κα′ for every α′>α(Γ).

## 5. Proof of the corollaries

**5.1 Localisation.** Let Γ be normalised with α(Γ) ≥ α₀, 0<t ≤ r_Γ, {x_i} a maximal t-separated subset of Λ, ψ_i the functions of (1.6) with E=Λ, r=t, and v_i the elements of (1.7), so C^{-1}t ≤ λ_{v_i} ≤ Ct. Let L=R₀+2, ϑ₀∈C_c^∞(B(0,L)), ϑ₀=1 on B(0,R₀+1), and Θ_i(x)=ϑ₀(x)ψ_i(v_ix) for x∈R^d∖{q_{v_i}}, Θ_i(q_{v_i})=0. By (1.7)

(5.1) Θ_i(x)=0 *for* |x−q_{v_i}|<c₂,

and by (1.1) and (1.6) all derivatives of Θ_i of order ≤ d+2 are ≤ C, uniformly in i and t. So there are complex numbers θ_{i,m}, m∈Z^d, with |θ_{i,m}| ≤ C(1+|m|)^{-d−1} and

(5.2) Θ_i(x)=Σ_{m∈Z^d}θ_{i,m}e^{πi⟨m,x⟩/L} *for* x∈B(0,L).

**Lemma 8.** *Let κ₁∈(0,1], K ≥ 1. With ε=ε(d,α₀,κ₁,α₀) from Theorem 1 there is C=C(Γ,K,d,α₀,κ₁) such that for T ≥ 1, 0<s,t ≤ KT^{-κ₁}, t ≤ r_Γ, s ≤ 1 the following holds. Let 𝒬={g∈Γ∖{1}: s/K ≤ λ_g ≤ Ks}, let Z_g∈R^d∩B(0,L), g∈𝒬, be points with |Z_g−p_g| ≤ Ks, and w_i∈𝖧 points with |w_i−q_{v_i}| ≤ Kt. Then for all complex numbers a_g,b_i with |a_g|,|b_i| ≤ 1*

 |Σ_{g∈𝒬}Σ_iΘ_i(Z_g)a_gb_ie^{iT log|Z_g−w_i|}| ≤ C(st)^{-δ}T^{-ε}.

*Proof.* By (1.2) and (1.7) there are ≤ C(st)^{-δ} terms. So we may assume that T is large. We divide B(0,L) into ≤ C Borel sets 𝖪_1,𝖪_2,… of diameter ≤ c₂/8, and consider the pairs (g,i) with Z_g∈𝖪_a, q_{v_i}∈𝖪_b for fixed a,b. If dist(𝖪_a,𝖪_b)<c₂/2, then |Z_g−q_{v_i}|<c₂ for all these pairs, and the terms vanish by (5.1). So let dist(𝖪_a,𝖪_b) ≥ c₂/2. We insert (5.2) and fix m. For g∈𝒬 let y_g∈Λ be a point with |y_g−p_g| ≤ Cs. By (1.2) there are for each g∈𝒬 at most C elements g′∈𝒬 with |y_g−y_{g′}| ≤ 2s. So 𝒬 is the union of ≤ C classes, such that |y_g−y_{g′}|>2s for different elements of one class. We fix a class 𝒬′. The sets E_g=Λ∩B(y_g,s), g∈𝒬′, are disjoint and μ(E_g) ≥ cs^δ. Let

 z(y)=Z_g, a(y)=c₇s^δμ(E_g)^{-1}a_ge^{πi⟨m,Z_g⟩/L} *for* y∈E_g, g∈𝒬′, Z_g∈𝖪_a, *and* z(y)=y, a(y)=0 *for the other* y∈Λ,

with c₇=c₇(Γ)>0 such that |a| ≤ 1. Let ν have the mass c₈t^δ·#{i: w_i=w, q_{v_i}∈𝖪_b} at each point w, c₈>0 small, and let β(w) be the mean value of the numbers C^{-1}(1+|m|)^{d+1}θ_{i,m}b_i over the i with w_i=w, q_{v_i}∈𝖪_b. Then |β| ≤ 1, ν(𝖧) ≤ 1, and |z(y)−y| ≤ Cs ≤ CT^{-κ₁}. If |w_i−w| ≤ ρ, T^{-κ₁} ≤ ρ ≤ 1, then |q_{v_i}−w′| ≤ ρ+Kt ≤ Cρ for the orthogonal projection w′ of w to R^d; so by (1.7) ν(B(w,ρ)) ≤ Cρ^δ ≤ Cρ^{α₀}, because δ ≥ α(Γ) ≥ α₀. If a(y)≠0, y∈E_g, then |y−w_i| ≥ |Z_g−q_{v_i}|−Cs−Kt ≥ c₂/4 for large T. So the hypotheses of Theorem 1 hold with κ₁ and γ=α₀, and

 |Σ_{g∈𝒬′,Z_g∈𝖪_a}Σ_{i: q_{v_i}∈𝖪_b}θ_{i,m}e^{πi⟨m,Z_g⟩/L}a_gb_ie^{iT log|Z_g−w_i|}| ≤ C(1+|m|)^{-d−1}s^{-δ}t^{-δ}T^{-ε}.

We sum over m, over the classes and over a,b. ∎

**5.2 Corollary 3 for smooth χ.** Let κ₁=κ/2, T large, s=T^{-κ₁}, t=X^{-1}T^{κ₁}; so st=X^{-1} and t ≤ T^{κ₁−κ}=T^{-κ₁}. By (1.1), if v,g,vg∈Γ∖{1},

(5.3) λ_{vg}=λ_vλ_g|p_g−q_v|^{-2}.

(Multiply |(vg)′(x)|=|v′(gx)||g′(x)| by |x|² and let x→∞; p_g≠q_v, since vg≠1 does not fix ∞.) Let γ∈Γ∖{1}, Xλ_γ∈supp χ. Then λ_γ ≤ Cst, so dist(p_γ,Λ) ≤ Cst ≤ t and Σ_iψ_i(p_γ)=1. For given i let g=v_i^{-1}γ. As λ_γ<λ_{v_i} for large T, g≠1. We have p_γ=v_i(p_g), so ψ_i(p_γ)=Θ_i(p_g). If this is not 0, then c₂ ≤ |p_g−q_{v_i}| ≤ C by (5.1), and by (5.3) λ_g is comparable with λ_γ/t, that is with s; so g∈𝒬 (as in Lemma 8) with a suitable K=K(Γ,χ). Conversely each pair (i,g) with g∈𝒬, v_ig≠1 belongs to exactly one γ. (If v_ig=1, then p_g=q_{v_i} and Θ_i(p_g)=0. Below, terms with Θ_i(p_g)=0 are read as 0.) So with U_{i,g}=log(Xλ_{v_i}λ_g|p_g−q_{v_i}|^{-2})

 Σ_{γ≠1}χ(Xλ_γ)λ_γ^{iT}=X^{-iT}Σ_iΣ_{g∈𝒬}Θ_i(p_g)χ(e^{U_{i,g}})e^{iTU_{i,g}}=X^{-iT}∫χ̂(θ)Σ_iΣ_{g∈𝒬}Θ_i(p_g)e^{i(T+θ)U_{i,g}}dθ,

where χ(e^U)=∫χ̂(θ)e^{iθU}dθ, |χ̂(θ)| ≤ C(1+|θ|)^{-3}. There are ≤ C(st)^{-δ}=CX^δ pairs, so the part |θ|>T/4 is ≤ CX^δT^{-2}. For |θ| ≤ T/4 let T_1=2(T+θ), so 3T/2 ≤ T_1 ≤ 5T/2, and e^{i(T+θ)U_{i,g}}=(Xλ_{v_i}λ_g)^{i(T+θ)}e^{-iT_1log|p_g−q_{v_i}|}. The complex conjugate of Lemma 8 with T_1 in the place of T, Z_g=p_g, w_i=q_{v_i}, gives the bound CX^δT^{-ε}. This proves the corollary for smooth χ, with ε=ε(d,α₀,κ/2,α₀).

**5.3 Corollary 4 for smooth χ.** Let κ₁=(κ+½)/2 and κ₂=(κ−½)/2, so κ₁+κ₂=κ, 2κ₁−1=2κ₂>0. Let T be large, s=T^{-κ₁}, t=X^{-1}T^{κ₁} ≤ T^{-κ₂}, st=X^{-1}. Constants may depend on o. For γ∈Γ let γo=(Z_γ,η_γ)∈R^d×(0,∞). By ALLDIM, (2.2), for γ≠1 the point γo has a hyperbolic distance ≤ C from (p_γ,λ_γ); so

(5.4) C^{-1}λ_γ ≤ η_γ ≤ Cλ_γ, |Z_γ−p_γ| ≤ Cλ_γ *for* γ≠1; cosh d(P,P′)=(|Z−Z′|²+η²+η′²)/(2ηη′) *for* P=(Z,η), P′=(Z′,η′)∈H^{d+1}.

In particular cosh d(o,γo) lies between C^{-1}λ_γ^{-1} and Cλ_γ^{-1} for γ≠1. Let cosh d_γ/X∈supp χ. For large T then γ≠1, λ_γ is comparable with st, and dist(Z_γ,Λ) ≤ Cst ≤ t, so Σ_iψ_i(Z_γ)=1. Let g=v_i^{-1}γ; for large T g≠1, as before. Suppose ψ_i(Z_γ)≠0. Then γo=v_i(go) has distance ≤ 4t+η_γ ≤ 5t from x_i, so |go−q_{v_i}| ≥ c₂ by (1.7). By (1.1), extended to H^{d+1},

(5.5) η_γ=λ_{v_i}η_g|go−q_{v_i}|^{-2}, Z_γ=p_{v_i}+λ_{v_i}O_{v_i}(Z_g−q_{v_i})/(|Z_g−q_{v_i}|²+η_g²).

So η_g and λ_g are comparable with s, that is g∈𝒬 with a suitable K, and Z_g∈B(0,R₀+1). *Conversely let g∈𝒬, γ=v_ig and cosh d_γ/X∈supp χ. Then* |ψ_i(Z_γ)−Θ_i(Z_g)| ≤ Cs². For if |Z_g−q_{v_i}| ≥ c₂/2, then |Z_γ−v_i(Z_g)| ≤ Cλ_{v_i}η_g² ≤ Cts² by (5.5), and |∇ψ_i| ≤ C/t. If |Z_g−q_{v_i}|<c₂/2, then Θ_i(Z_g)=0 by (5.1), and |go−q_{v_i}|<c₂ for large T; so by (1.7) γo has a distance >5t from x_i, and as η_γ ≤ Cst ≤ t, we have |Z_γ−x_i|>4t and ψ_i(Z_γ)=0. Let w_i=v_i^{-1}o. By (5.4), applied to v_i^{-1}, |w_i−q_{v_i}| ≤ Ct. As d(o,v_igo)=d(w_i,go) and as there are ≤ CX^δ pairs (i,g),

 Σ_γχ(cosh d_γ/X)(cosh d_γ)^{iT}=X^{iT}Σ_iΣ_{g∈𝒬}Θ_i(Z_g)χ(e^{U_{i,g}})e^{iTU_{i,g}}+O(X^δs²), U_{i,g}=log(X^{-1}cosh d(w_i,go)).

(Pairs with v_ig=1 do not contribute to either side for large T, since χ(1/X)=0.) Let η(w_i) be the height of w_i. By (5.4) cosh d(w_i,go)=(|Z_g−w_i|²+η_g²)/(2η(w_i)η_g), where |Z_g−w_i| is the distance in R^{d+1}; if Θ_i(Z_g)≠0, it is ≥ c₂/2 for large T. So for |θ| ≤ T/4

 (T+θ)U_{i,g}=(T+θ)log(1/(2Xη(w_i)η_g))+2(T+θ)log|Z_g−w_i|+O(Ts²), Ts²=T^{1−2κ₁}=T^{-2κ₂}.

Now we argue as in 5.2, with Lemma 8 for κ₂ in the place of κ₁ (s,t ≤ T^{-κ₂}) and T_1=2(T+θ). The result is the bound CX^δ(T^{-ε}+T^{-2κ₂}+T^{-2}) with ε=ε(d,α₀,κ₂,α₀). ∎

*Remark.* The second audit report (Section 4.2) proves this in a second way: the roles of v_i and g are exchanged, so that the height of v_i^{-1}o is neglected and not that of go, and with the weights ψ_i(p_γ)=Θ_i(p_g) the decomposition of the sum over γ is exact.

**5.4 Intervals.** This is SF, 5.3. In Corollary 3 let V_γ=Xλ_γ, in Corollary 4 V_γ=cosh d_γ/X; let ε<1 be the exponent for smooth χ (for Corollary 4 the smaller one of ε(d,α₀,κ₂,α₀) and 2κ₂), K_1 ≥ 1. *For |u₀| ≤ K_1, T^{-1} ≤ ρ ≤ 1 and X ≥ T^κ there are ≤ C(K_1)X^δρ^ε elements γ with |log V_γ−u₀| ≤ ρ.* Let ψ ≥ 0 be a Schwartz function on R with ψ ≥ 1 on [−1,1] and ψ(u)=∫\_{−1}^1ψ̂(θ)e^{iθu}dθ, and χ_1 ≥ 0 in C_c^∞((0,∞)) with χ_1(e^u)=1 for |u| ≤ K_1+1. The number is ≤ Σ_γχ_1(V_γ)ψ((log V_γ−u₀)/ρ)=ρ∫\_{|θ| ≤ 1/ρ}ψ̂(ρθ)e^{-iθu₀}Σ_γχ_1(V_γ)V_γ^{iθ}dθ. The inner sum is ≤ CX^δ for |θ| ≤ 1, and ≤ CX^δ|θ|^{-ε} for 1 ≤ |θ| ≤ 1/ρ ≤ T by the smooth case with |θ| in the place of T, since X ≥ T^κ ≥ |θ|^κ. So the number is ≤ CX^δρ(1+ρ^{ε−1}).

Let χ be the characteristic function of [A,B], ρ=T^{-1/2}, and let u↦χ_ρ(e^u) be the convolution of u↦χ(e^u) with ρ^{-1}φ(u/ρ), φ∈C_c^∞((−1,1)), φ ≥ 0, ∫φ=1. Replacing χ(v)v^{s′} by χ_ρ(v)v^{s′}, s′ in a bounded set of real numbers, changes the sum by ≤ CX^δT^{-ε/2}. The function u↦χ_ρ(e^u)e^{s′u} has a Fourier transform with |χ̂_ρ(θ)| ≤ C_n(1+|θ|)^{-1}(1+ρ|θ|)^{-n} for all n, and its support lies in a fixed compact set. In 5.2 and 5.3 the part |θ| ≤ T/4 is then ≤ CX^δT^{-ε}log T (in 5.3 with T^{-ε}+T^{-2κ₂}), and the part |θ|>T/4 is ≤ CX^δT^{-1}. (In 5.3 the replacement of ψ_i(Z_γ) by Θ_i(Z_g) is made before the integral over θ is introduced.) This proves both corollaries for intervals. ∎

**5.5 Corollary 5.** As δ₁>0, G is not elementary. As its limit set is not S^p, there is a point of S^p in the domain of discontinuity with trivial stabiliser in G; we move it to ∞ by an isometry h of H^{p+1}. Then hGh^{-1} and hG^{(D)}h^{-1} are normalised subgroups of Isom(H^{p+1}), d=p, with the same limit set, the same exponent δ₁ and the same measure μ (it is unique up to a factor), so with the same exponent α. This number is called α(G) in the last sentence of the corollary; it does not depend on the choice of h (ALLDIM, 9.1). We have α(G) ≥ δ₁−(p−1) ≥ η by ALLDIM, (0.1). As d(o,go)=d(ho,hgh^{-1}ho), Corollary 4 applies with κ=½+θ₀, X=T^κ, the interval [A₁,A₂], the factor v^{-δ_\*}, and −T in the place of T (complex conjugation). So the sum is ≤ X^{-δ_\*}·CX^{δ₁}T^{-ε} ≤ CT^{-ε}, where ε depends only on p, on the lower bound for α, and on θ₀. ∎

## 6. What it means, and what is not proved

1. *OBS, 4.5.* Let p ≥ 2, 3(p+1) ≤ d+1, let P_0,P_1,P_2 ⊂ R^{d+1} be mutually orthogonal subspaces of dimension p+1 with unit spheres C_k, G_k ⊂ SO⁺(Re₀⊕P_k)≅SO⁺(1,p+1) convex cocompact groups with limit sets ≠ C_k and the same exponent δ₁ ≥ p−1+η, and Γ=Γ^{(D)} as in OBS. Let 𝒲 be the set of words of OBS, (2), for a fixed θ₀∈(0,½). By (3) of OBS and Corollary 5, applied with δ_\*=δ_Γ ≥ δ₁, we have for y∈C_0

   |Σ_{g∈𝒲}⟨ι(y),ge₀⟩^{-(δ_Γ+iT)}| ≤ C(T^{-3qε}+T^{-2θ₀}), ε=ε(p,η,θ₀)>0.

   So for these groups the estimate that OBS, 4.1, asks for holds, with a saving that depends only on p,η,θ₀,q. If only δ_Γ ≥ p−1+2η is supposed, the same is true with min(ε,η/2) in the place of ε: if δ₁<p−1+η, then |S_k(δ_Γ+iT)| ≤ S_k(δ_Γ) ≤ CT^{-(½+θ₀)(δ_Γ−δ₁)} ≤ CT^{-η/2} by counting. So for these groups the saving is uniform in the range δ_Γ ≥ p−1+2η. (For p=1 see SF, Corollary 2 and Section 6, item 1: there δ₁∈(0,1) is arbitrary, and the saving depends only on q, θ₀ and a lower bound for δ_Γ.)

2. *What is not proved.* (i) A uniform improvement of the spectral gap for d ≥ 5 and δ ≤ ⌊(d−2)/3⌋, not even for the groups Γ^{(D)} of item 1: there are many other classes of words, and Theorem 1 has not been combined with the estimates of the earlier notes. The sum over 𝒲 is estimated only for y∈C_0, in general a set of measure 0. (ii) For p ≥ 2 and δ₁ ≤ p−1 an estimate for the sums of Corollary 5 whose saving depends only on p, θ₀ and on a lower bound for δ₁. In this range α(G) can be arbitrarily small, and by Proposition 2 an estimate for arbitrary coefficients is then not sufficient; a proof by bilinear sums would have to use more about the points w_i and the coefficients. Also for δ₁↓p−1 the saving that we obtain in terms of δ₁ tends to 0. So for d ≥ 8 we know the estimate of OBS, 4.1, with a saving that depends only on d, q, θ₀ and a lower bound δ₀ for δ_Γ, for all groups of OBS, 4.5, with G_k not cocompact only if δ₀>⌊(d−2)/3⌋−1. (iii) Corollary 4 for κ ≤ ½; so nothing for θ₀=0 in OBS, and nothing uniform for θ₀→0. (*Added on 31 December 2026:* Corollary 4 is now proved for every fixed κ∈(0,1], with ε=ε(d,α₀,κ), in `NOTE-SHORT-SUMS-FOR-ALL-LENGTHS.md`, Theorem 1. So the sums of Corollary 5 have a saving also for θ₀=0, and a uniform one for θ₀→0. For θ₀=0 this does not give the estimate of OBS, 4.1, for the sum over 𝒲, because the error term in (3) of OBS is then only O(qK₀^{-2}).) (iv) Cocompact groups (δ₁=p).

3. *What is different from SF.* In place of the partition into cylinder sets, which exists for Schottky groups, dyadic cubes are used; the smooth functions that are needed for the Fourier decay come in by positivity (Lemma 6). In SF, Lemma 1, a polynomial in one variable has a small derivative only near few points; here Lemma 3 replaces this, and it is here that α(Γ) enters, together with the Fourier decay (1.5). At the end (3.7) the points w are found from their images for d directions ω. For d=1 the same scheme, with δ in the place of α(Γ), is the proof in SF.
