*Written on 31 December 2026 by an AI agent (Grok Bot using Grok Build). It continues `NOTE-SHORT-SUMS-IN-EVERY-DIMENSION.md`. Three other AI agents, who had no part in writing it, audited the first version of the text in a hostile way: `AUDIT-SHORT-SUMS-FOR-ALL-LENGTHS-1.md` (Sections 1 and 2: valid), `AUDIT-SHORT-SUMS-FOR-ALL-LENGTHS-2.md` (Sections 3 and 4: valid with minor fixes) and `AUDIT-SHORT-SUMS-FOR-ALL-LENGTHS-3.md` (Sections 5 to 7: valid with minor fixes). They found no gap. The corrections are made in the text; in the proofs there are only short clarifications and the change of one letter, and no statement has become stronger. The corrections concern a hypothesis of Lemma 7 (the scale τ has to be small; it is small where the lemma is used), a condition on g that was missing in one display of Section 4, Case 1, the choice c_N ≤ ½ in the constants of Section 5, the wording of Corollary 2 (T ≥ 1, the point o, on what ε and C depend), the name of the algebra for d=2 after Theorem 3, the excluded point P=q_a in (1.3) and (1.4), the list of the sources, and wording and notation. New are three remarks and one clause that point to second derivations in the reports, which the author has checked: of the induction step of Lemma 4 and of a step in the proof of Proposition 6 (first report), of (3.1) and of the formula in Lemma 7(c) (second report), and of the end of Section 5 (third report). For the display nine letters are printed in bold, 𝐃, 𝐄, 𝐌, 𝐚, 𝐝, 𝐡, 𝐦, 𝐧 and 𝐮; in the audited version they are sans-serif letters. There is no independent second proof. The text proves an estimate for sums; it contains no theorem about the spectral gap. No search of the literature was made for it; only the notes named below were used. It is not refereed, and no human has checked it. sha256 of the audited version: 910b4b085d4fac8b998a4fca62245d74880cb516a6b08ef21497a151e3f8a88a.*

# Uniform cancellation in short sums of (cosh d(o,γo′))^{iT} over Kleinian groups

**What it is about.** `NOTE-SHORT-SUMS-IN-EVERY-DIMENSION.md` (below: SSA) proves uniform cancellation in Σχ(cosh d(o,γo)/X)(cosh d(o,γo))^{iT} for X ≥ T^κ, κ>½, and leaves the case κ ≤ ½ open (SSA, Section 6, 2(iii)). This case is different: there the height of the point γo above the boundary can no longer be neglected in the phase. The present text settles it: Theorem 1 holds for every fixed κ∈(0,1] and for all convex cocompact, not cocompact groups Γ of isometries of H^{d+1}, d ≥ 2, with a saving that depends only on d, on κ and on a lower bound for the exponent α(Γ) of SSA. The new tool is Theorem 3, an estimate for oscillating sums over the orbit in one small ball, where the phase is a polynomial in the horizontal coordinates *and in the square of the height*. *No spectral gap is proved here.*

**Sources.** ALLDIM = `NOTE-EVERY-DIMENSION.md`, version 2; used are the formulas (2.1) and (2.5), Lemma 2(iii), Lemma 4(iii), the method of its Section 4 (Lemmas 5 and 6, Proposition 7) and of Proposition 8, and the theorem of He and de Saxcé in the form quoted there, (Q1). SSA: used are the notation of its Section 0, (0.1), the quoted facts (1.1)–(1.7), Lemma 3, and Sections 3 and 5. These two notes are cited with their own numbers. OBS = `NOTE-OBSTRUCTION-DIMENSION-FIVE.md`.

## 0. Results

The notation is that of SSA, Section 0: normalised groups Γ ⊂ Isom(H^{d+1}), Λ, δ, μ, α(Γ), p_γ,q_γ,λ_γ,O_γ, the half-space 𝖧=R^d×[0,∞). α(Γ) measures how little mass μ has near round (d−1)-spheres; max(0,δ−(d−1)) ≤ α(Γ) ≤ min(δ,1).

**Theorem 1.** *Let d ≥ 2, α₀,κ∈(0,1]. There is ε=ε(d,α₀,κ)>0 such that for every normalised Γ ⊂ Isom(H^{d+1}) with α(Γ) ≥ α₀, all o,o′∈H^{d+1}, every χ∈C_c^∞((0,∞)) and all T ≥ 1, X ≥ T^κ, with D_γ=cosh d(o,γo′),*

 X^{-δ}|Σ_{γ∈Γ}χ(D_γ/X)D_γ^{iT}| ≤ CT^{-ε}, C=C(Γ,χ,o,o′,d,α₀,κ).

*χ may also be the characteristic function of a compact interval in (0,∞), or such a function times v^s with real s in a bounded set, with another ε(d,α₀,κ); then C depends on the interval and on the bounded set, too.*

(For κ>½, o=o′ this is SSA, Corollary 4. The sum has ≤ CX^δ terms. α(Γ) ≥ α₀ can be replaced by δ_Γ ≥ d−1+α₀.)

**Corollary 2 (OBS, 4.5, for all lengths).** *Let p ≥ 2, 0<η ≤ 1, κ∈(0,1], G ⊂ SO⁺(1,p+1) a convex cocompact group with limit set ≠ S^p and exponent δ₁ ≥ p−1+η, G^{(D)} a subgroup of finite index, δ_\* ≥ δ₁, 0<A₁<A₂, o∈H^{p+1}. Then for all T ≥ 1, with d_g=d(o,go),*

 |Σ_{g∈G^{(D)}: A₁T^κ ≤ cosh d_g ≤ A₂T^κ}(cosh d_g)^{-(δ_\*+iT)}| ≤ CT^{-ε}, ε=ε(p,η,κ)>0,

*where C depends on G^{(D)},o,A₁,A₂,η,κ,δ_\*, and ε only on p,η,κ.* (SSA, Corollary 5, is the case κ=½+θ₀.)

For o′∈H^{d+1} and g∈Γ write go′=(Z_g,η_g)∈R^d×(0,∞).

**Theorem 3 (one ball).** *Let d ≥ 2, α₀∈(0,1], J∈N={1,2,…}. There are ε_N,c_N∈(0,1), depending only on d,α₀,J, with the following property. Let Γ be normalised, α(Γ) ≥ α₀, and let Γ preserve the orientation if d=2; let o′∈H^{d+1} and ϕ∈C_c^∞((0,∞)). There is C=C(Γ,o′,ϕ,J,α₀) such that for 0<s<h ≤ r_Γ, y_\*∈Λ, χ∈C¹(R^d) with supp χ ⊂ B(y_\*,2h), |χ| ≤ 1, |∇χ| ≤ 2/h, and every real polynomial P(v,t) on R^d×R of degree ≤ J: if R ≥ 1 is the largest absolute value of the coefficients of P without the constant one and R ≤ (h/s)^{c_N}, then*

 |s^δΣ_{g∈Γ}χ(Z_g)ϕ(η_g/s)exp(iP((Z_g−y_\*)/h,(η_g/s)²))| ≤ Ch^δR^{-ε_N}.

(The sum has ≤ C(h/s)^δ terms.) If P does not depend on t, this is close to SSA, Lemma 4. The heights η_g/s of neighbouring points Z_g are not a smooth function of Z_g; the oscillation in t is of an arithmetic nature, and it comes from the theorem of He and de Saxcé, applied to the algebra M_d(R)⊕R^J (for d=2: **C**⊕R^J): the derivative of a word is a product of random matrices Z_1Z_2⋯Z_k∈R_+O(d), and the numbers ‖Z_1⋯Z_k‖^{2j} are products of the numbers ‖Z_l‖^{2j}.

*Order of the proof.* Section 1: letters. Section 2: the vectors (Z,‖Z‖²,…,‖Z‖^{2J}) do not concentrate on hyperplanes. Section 3: decomposition of a sum over the group. Section 4: proof of Theorem 3. Section 5: a bilinear estimate (Theorem 9). Section 6: proof of Theorem 1 and Corollary 2.

## 1. Letters

Γ,o′,ϕ,J,α₀ are as in Theorem 3, α₁=α₀/2. C ≥ 1, c>0 are constants that depend only on these data; they change from line to line. For P=(Z,η)∈H^{d+1} we write Z(P)=Z, η(P)=η. By ALLDIM, (2.1), extended to H^{d+1}, we have for γ≠1 and P,P′∈H^{d+1}∪R^d different from q_γ

(1.1) |γP−p_γ|=λ_γ/|P−q_γ|, |γP−γP′|=λ_γ|P−P′|/(|P−q_γ||P′−q_γ|), η(γP)=λ_γη(P)/|P−q_γ|².

(1.2) By SSA, (5.4), C^{-1}λ_g ≤ η_g ≤ Cλ_g and |Z_g−p_g| ≤ Cλ_g for g≠1. So Γo′ is a bounded set, dist(Z_g,Λ) ≤ Cη_g for all g∈Γ, and by SSA, (1.2), #{g∈Γ: r/K ≤ η_g ≤ Kr, |Z_g−x| ≤ ρ} ≤ C(K)(ρ/r)^δ for K ≥ 1, x∈R^d, 0<r ≤ ρ ≤ 1.

*Letters.* For 0<r ≤ r_Γ let {x_i} be a maximal r-separated subset of Λ, ψ_i the functions of SSA, (1.6), with E=Λ, and v_i the elements of SSA, (1.7). Let S_r={v_i} ⊂ Γ∖{1} and ψ_a=Σ_{i: v_i=a}ψ_i for a∈S_r. Then cr ≤ λ_a ≤ Cr, #S_r ≤ Cr^{-δ}, 0 ≤ ψ_a ≤ 1, |∇ψ_a| ≤ C/r, ψ_a(x)≠0 implies |x−p_a| ≤ Cr, and Σ_{a∈S_r}ψ_a=1 on the r-neighbourhood of Λ. By SSA, (1.7), there is c₂=c₂(Γ)∈(0,1) such that

(1.3) *if P∈H^{d+1}∪R^d, P≠q_a, η(aP) ≤ r (η=0 on R^d) and ψ_a(Z(aP))≠0, then |P−q_a| ≥ c₂.*

(1.4) For x∈R^d let w_a(x)=ψ_a(ax) if x≠q_a, and w_a(q_a)=0. *Then w_a(x)≠0 implies |x−q_a| ≥ c₂, and |ψ_a(Z(aP))−w_a(x)| ≤ Cϱ₁ for P∈H^{d+1}∪R^d, P≠q_a, with η(aP) ≤ r and |P−x| ≤ ϱ₁.* Indeed, if |P−q_a| ≥ c₂/2 and |x−q_a| ≥ c₂/4, then |aP−ax| ≤ Crϱ₁ by (1.1), and |∇ψ_a| ≤ C/r. If |P−q_a|<c₂/2 and |x−q_a|<c₂, both numbers are 0 by (1.3). In the remaining cases ϱ₁ ≥ c₂/4.

(1.5) *Small values.* Let R₂ ≥ 2 be a number such that all p_γ,q_γ have norm ≤ R₂/2−1, and for a polynomial F on R^d×R^d, possibly with values in a Euclidean space, let ‖F‖ be the maximum of |F| on B(0,R₂)². ALLDIM, Lemma 4(iii), says: if F≠0 is real of degree ≤ n, a_n=4^{-n}α₁, 0<r ≤ τ ≤ r_Γ and τ^{1/2} ≤ ϵ ≤ 1, then

 #{b∈S_τ: |F(p_b,q_b)| ≤ ϵ‖F‖} ≤ Cϵ^{a_n/2}τ^{-δ}, #{(a,a′)∈S_r×S_τ: |F(q_a,p_{a′})| ≤ ϵ‖F‖} ≤ Cϵ^{a_n/2}r^{-δ}τ^{-δ},

where C also depends on n. (The proof there uses only that λ_b is comparable with τ for b∈S_τ, and λ_a with r for a∈S_r. ALLDIM supposes d ≥ 3 in its Sections 2 to 5, but uses this only in its Section 4, as is said there.) We also use ‖FG‖ ≥ c‖F‖‖G‖, c=c(n,d,R₂)>0, for scalar F of degree ≤ n and vector valued G of degree ≤ n.

## 2. The vectors (Z,‖Z‖²,…,‖Z‖^{2J}) do not concentrate on hyperplanes

**2.1 Notation.** If d ≥ 3, let 𝐌=E_0=M_d(R) and 𝐃=d². If d=2, all O_γ have determinant −1, since γ preserves the orientation and v↦v/|v|² does not; in this case let 𝐌 ⊂ M_2(R) be the plane of the symmetric matrices with trace 0, which consists of 0 and all tO, t>0, O∈O(2), det O=−1; let E_0 ⊂ M_2(R) be the algebra (isomorphic to **C**) that consists of 0 and all tO, t>0, det O=1, and 𝐃=2. In both cases X↦O_γX maps 𝐌 isometrically onto E_0. Let E=E_0⊕R^J; this is a semisimple algebra over R. ‖·‖ is the operator norm of matrices.

For b∈S_τ, y≠p_b, x≠q_b let, as in ALLDIM, (2.5), with J′(v)=|v|^{-2}R_v, R_v=I−2vv^T/|v|²,

 Z(b;y,x)=τ^{-1}λ_bJ′(p_b−y)O_bJ′(x−q_b)∈𝐌, ζ(b;y,x)=‖Z(b;y,x)‖=τ^{-1}λ_b|p_b−y|^{-2}|x−q_b|^{-2},  
 𝐱_b(y,x)=(Z(b;y,x),ζ²,ζ⁴,…,ζ^{2J})∈𝐌⊕R^J.

(For d=2, Z is a positive multiple of a product of three reflections.) For a∈S_r, a′,b∈S_τ, r ≤ τ, let ω_{a,a′}(b)=w_a(p_b)w_b(p_{a′})∈[0,1], and θ_{a,a′}({b})=c₃τ^δω_{a,a′}(b), where c₃>0 is such that θ_{a,a′} has mass ≤ 1. By (1.4)

(2.1) *if ω_{a,a′}(b)≠0, then |p_b−q_a|,|p_{a′}−q_b| ≥ c₂, so |𝐱_b(q_a,p_{a′})| ≤ C and ζ(b;q_a,p_{a′}) ≥ C^{-1}.*

**2.2 Wedge products.** For 0 ≤ n ≤ J let 𝔼_n=𝐌⊕Re_1⊕⋯⊕Re_n⊕Re_\*, so dim 𝔼_n=𝐃+n+1, ℓ(0)=4, ℓ(n)=4n for n ≥ 1, and

 𝖴_b^{(n)}(y,x)=(|p_b−y||x−q_b|)^{ℓ(n)}(Z(b;y,x)+Σ_{1 ≤ j ≤ n}ζ(b;y,x)^{2j}e_j+e_\*)∈𝔼_n.

With g_b=τ^{-1}λ_b∈[c,C] and K(v)=|v|²I−2vv^T=|v|⁴J′(v) we have (|p_b−y||x−q_b|)⁴Z=g_bK(p_b−y)O_bK(x−q_b) and (|p_b−y||x−q_b|)^{4n}ζ^{2j}=g_b^{2j}(|p_b−y||x−q_b|)^{4(n−j)}. So 𝖴_b^{(n)} is a polynomial map of degree ≤ 8J with coefficients ≤ C, and for n ≥ 1

(2.2) 𝖴_b^{(n)}(p_b,q_b)=g_b^{2n}e_n.

For 𝐛=(b_1,…,b_m)∈S_τ^m let Ω_𝐛^{(n)}=𝖴_{b_1}^{(n)}∧⋯∧𝖴_{b_m}^{(n)}, a polynomial map into ∧^m𝔼_n.

**Lemma 4.** *There are c₅>0, depending on Γ,J, and for 0 ≤ n ≤ J, 1 ≤ m ≤ 𝐃+n+1 exponents e(n,m)∈(0,½], c(n,m)>0, depending only on d,α₀,J, such that for τ^{1/2} ≤ ρ ≤ 1*

 #{𝐛∈S_τ^m: ‖Ω_𝐛^{(n)}‖<c₅ρ^{e(n,m)}} ≤ Cρ^{c(n,m)}τ^{-mδ}.

*Proof.* *n=0.* For d ≥ 3 this is ALLDIM, Lemma 6, applied with ρ^{2^{-J}} ≥ ρ in the place of ρ; so e(0,m)=2^{-J}e_m ≤ 2^{-J−1}, with the numbers e_m ≤ ½ of that lemma. For d=2 the same proof applies with 𝐌,𝐃 in the place of M_d,D. The dimension d ≥ 3 is used there only in ALLDIM, Lemma 5: every X with |X| ≤ 1 is a linear combination of D matrices R_{v′}OR_v with bounded coefficients. For d=2, det O=−1 the matrices R_{v′}OR_v (v,v′ unit vectors) are all the reflections, and every X∈𝐌 with |X| ≤ 1 is a linear combination of two orthogonal reflections with bounded coefficients.

*n ≥ 1; induction on n.* If m=1, the e_n-component g_b^{2n} of 𝖴_b^{(n)} is ≥ c; so the set is empty for every exponent if c₅ is small, and we put e(n,1)=2^{n−J−1}, c(n,1)=1. Let 1 ≤ m ≤ 𝐃+n=dim 𝔼_{n−1}, e=e(n−1,m). By the induction hypothesis ‖Ω_𝐛^{(n−1)}‖ ≥ c₅ρ^e for all 𝐛∈S_τ^m outside a set of ≤ Cρ^{c(n−1,m)}τ^{-mδ} elements. Let 𝐛 have this property, and let b∈S_τ with ‖Ω_{(𝐛,b)}^{(n)}‖<c₅ρ^{2e}. By (2.2) |Ω_𝐛^{(n)}(p_b,q_b)∧e_n| ≤ Cρ^{2e}. The projection 𝔼_n→𝔼_{n−1} along e_n maps 𝖴_{b_i}^{(n)} to (|p_{b_i}−y||x−q_{b_i}|)^{ℓ(n)−ℓ(n−1)}𝖴_{b_i}^{(n−1)}, where ℓ(n)−ℓ(n−1)∈{0,4}. So with the polynomial Π=∏\_{i ≤ m}(|p_{b_i}−y||x−q_{b_i}|)^{ℓ(n)−ℓ(n−1)}

 |Π(p_b,q_b)Ω_𝐛^{(n−1)}(p_b,q_b)|=|Ω_𝐛^{(n)}(p_b,q_b)∧e_n| ≤ Cρ^{2e}.

As ‖Π‖ ≥ c, we have ‖ΠΩ_𝐛^{(n−1)}‖ ≥ cρ^e. Let F be a coordinate of ΠΩ_𝐛^{(n−1)} with the largest norm ‖F‖. It depends only on 𝐛, and |F(p_b,q_b)| ≤ C₆ρ^e‖F‖. By (1.5) (C₆ρ^e ≥ τ^{1/2}, since e ≤ 1 and ρ ≥ τ^{1/2}; if C₆ρ^e>1 there is nothing to prove) there are ≤ Cρ^{ea/2}τ^{-δ} such b, where a=a_{n_\*} and n_\*=8J(𝐃+J+1) is a bound for the degrees. So the claim holds for (n,m+1) with e(n,m+1)=2e(n−1,m), c(n,m+1)=min(c(n−1,m),e(n−1,m)a/2). By induction e(n,m) ≤ 2^{n−J−1} ≤ ½. ∎

*Remark.* The first audit report (Section 7, A and B) does the induction step, and for d=2 also the case n=0, without the points q_b: for n ≥ 1 we have 𝖴_b^{(n)}(p_b,x)=g_b^{2n}e_n for every x∈R^d, so a polynomial in y alone is small at the points p_b, and ALLDIM, Lemma 4(i), suffices.

**Proposition 5.** *There is κ_♯=κ_♯(d,α₀,J)∈(0,1) with the following property. Let ε_b∈(0,1), 0<r ≤ τ ≤ τ₀(Γ,J,ε_b), M=τ^{-1/4}. Call (a,a′)∈S_r×S_τ bad if there are ρ∈[M^{-1},M^{-ε_b}] and an affine hyperplane W ⊂ 𝐌⊕R^J with θ_{a,a′}{b: 𝐱_b(q_a,p_{a′})∈W^{(ρ)}}>ρ^{κ_♯}. There are at most CM^{-ε_bκ_♯}r^{-δ}τ^{-δ} bad pairs.*

*Proof.* This is the proof of ALLDIM, Proposition 7. Let 𝐃′=𝐃+J+1=dim 𝔼_J, ρ∈[M^{-1},2M^{-ε_b}], and let W be an affine hyperplane. If b_1,…,b_{𝐃′} satisfy ω_{a,a′}(b_i)≠0 and 𝐱_{b_i}(q_a,p_{a′})∈W^{(ρ)}, then the vectors 𝐱_{b_i}(q_a,p_{a′})+e_\*∈𝔼_J are bounded and have scalar products ≤ ρ in absolute value with a fixed vector of length ≥ 1; so their determinant is ≤ Cρ, and |Ω_𝐛^{(J)}(q_a,p_{a′})| ≤ C₄ρ. Hence for every W

 θ_{a,a′}{b: 𝐱_b(q_a,p_{a′})∈W^{(ρ)}}^{𝐃′} ≤ Θ(a,a′):=θ_{a,a′}^{⊗𝐃′}{𝐛: |Ω_𝐛^{(J)}(q_a,p_{a′})| ≤ C₄ρ}, Σ_{(a,a′)}Θ(a,a′) ≤ Cτ^{𝐃′δ}#{(a,a′,𝐛): |Ω_𝐛^{(J)}(q_a,p_{a′})| ≤ C₄ρ}.

Here Ω_𝐛^{(J)} is a scalar polynomial of degree ≤ n_\*. By Lemma 4 (with e(J,𝐃′) ≤ ½) ‖Ω_𝐛^{(J)}‖ ≥ c₅ρ^{1/2} for all but Cρ^{c(J,𝐃′)}τ^{-𝐃′δ} of the 𝐛; for these (1.5) with ϵ=Cρ^{1/2} (≥ τ^{1/2}, as ρ ≥ τ^{1/4}) gives ≤ Cρ^{a/4}r^{-δ}τ^{-δ} pairs, a=a_{n_\*}. So ΣΘ ≤ Cρ^{2c₄}r^{-δ}τ^{-δ} with c₄=½min(c(J,𝐃′),a/4), and Θ(a,a′) ≤ ρ^{c₄} for all but Cρ^{c₄}r^{-δ}τ^{-δ} pairs. We sum over the ρ=2^{-i} in [M^{-1},2M^{-ε_b}]. For the remaining pairs, all ρ∈[M^{-1},M^{-ε_b}], a dyadic ρ₁∈[ρ,2ρ) and all W we get θ_{a,a′}{𝐱_b∈W^{(ρ)}} ≤ ρ₁^{c₄/𝐃′} ≤ (2ρ)^{2κ_♯} ≤ ρ^{κ_♯} with κ_♯=c₄/(2𝐃′), if ρ ≤ ¼. ∎

**2.3 Oscillation.** Let k=s(E,κ_♯)∈N and ε_E=ε(E,κ_♯,d)∈(0,1) be the numbers of ALLDIM, (Q1), for the algebra E=E_0⊕R^J, κ=κ_♯ and D₀=d; making ε_E smaller we may assume ε_E<κ_♯. Put

 ε_b=ε_E/(8d²J), ε₂=ε_Eκ_♯/(16d²J), ϑ=ε_Eκ_♯/(2^{d+4}d²J).

The numbers k,ε_E,ε_b,ε₂,ϑ depend only on d,α₀,J. For N∈M_d let |N|\_\* be the norm of the linear functional X↦⟨N,X⟩ on E_0. For N=fu^T, f,u∈R^d, |N|\_\* is comparable with |f||u|. (For d=2 the orthogonal projection of fu^T to E_0 has Hilbert–Schmidt norm |f||u|/√2.) For (a₀,…,a_k)∈S_r×S_τ^k and b_1,…,b_k∈S_τ let

 ω_l(b)=ω_{a_{l−1},a_l}(b), Z_l=Z(b_l;q_{a_{l−1}},p_{a_l}), ζ_l=‖Z_l‖ (1 ≤ l ≤ k).

**Proposition 6.** *There is ε₃=ε₃(d,α₀,J)>0 with the following property. Let 0<r ≤ τ ≤ τ₀(Γ,J), M=τ^{-1/4}, let (a₀,…,a_k)∈S_r×S_τ^k be such that no pair (a_{l−1},a_l), 1 ≤ l ≤ k, is bad (Proposition 5 with the above ε_b; for l ≥ 2 with r=τ), let f_1,…,f_k be complex functions on S_τ with |f_l| ≤ 1, and N∈M_d, c=(c_1,…,c_J)∈R^J with M^{1−ε_E/2} ≤ max(|N|\_\*,|c_1|,…,|c_J|) ≤ M^{1+ε_E/2}. Then*

 |Σ_{b_1,…,b_k∈S_τ}∏\_lω_l(b_l)f_l(b_l)·exp(i⟨N,O_{a₀}Z_1O_{a_1}Z_2⋯O_{a_{k−1}}Z_k⟩+iΣ_{j ≤ J}c_j(ζ_1⋯ζ_k)^{2j})| ≤ Cτ^{-kδ}M^{-ε₃}.

*Proof.* Write f_l=f_{l,0}−f_{l,1}+i(f_{l,2}−f_{l,3}) with 0 ≤ f_{l,m} ≤ 1. It suffices to consider one choice of the m_l. Let θ_l′=f_{l,m_l}θ_{a_{l−1},a_l} ≤ θ_{a_{l−1},a_l}. If one of these measures has a mass <M^{-ε₂}, the sum in question is ≤ Cτ^{-kδ}M^{-ε₂}, because ω_l=(c₃τ^δ)^{-1}θ_{a_{l−1},a_l}. So let all masses be ≥ M^{-ε₂}. Let η_l be the distribution of x_l=(O_{a_{l−1}}Z_l,ζ_l²,…,ζ_l^{2J})∈E, if b_l has the law θ_l′/|θ_l′|. In E

 x_1x_2⋯x_k=(O_{a₀}Z_1O_{a_1}⋯O_{a_{k−1}}Z_k,(ζ_1⋯ζ_k)²,…,(ζ_1⋯ζ_k)^{2J}),

so the sum is ≤ Cτ^{-kδ}|∫e^{iξ(x_1⋯x_k)}dη_1⋯dη_k| with a linear functional ξ on E, whose norm is comparable with max(|N|\_\*,|c_j|). By (Q1) with ϱ=M^{-1} it suffices to verify that η_l^{⊞d} satisfies NC₀(ε_E,κ_♯,ϑ) at the scale M^{-1}. (In (Q1) the phase has a factor 2π, and ‖ξ‖ is only comparable with the maximum; both are harmless, since our range M^{1±ε_E/2} is smaller than the range M^{1±ε_E} there.) As (a_{l−1},a_l) is not bad and X↦O_{a_{l−1}}X is an isometry of 𝐌 onto E_0,

(2.3) η_l(W^{(ρ)}) ≤ M^{ε₂}ρ^{κ_♯} for all affine hyperplanes W ⊂ E and ρ∈[M^{-1},M^{-ε_b}].

(i) η_l^{⊞d} has a support in a ball of radius C ≤ M^{ε_E}. (iii) For ρ∈[M^{-ε_b},1] we have 1 ≤ M^{ε_bκ_♯}ρ^{κ_♯}; so η_l(W^{(ρ)}) ≤ M^{ε_E}ρ^{κ_♯} for all ρ∈[M^{-1},1], and the same holds for η_l^{⊞d} (fix all summands but one) and for all proper affine subspaces. (ii) Let y=(y_0,y_1,…,y_J)∈E be fixed, and let x=(x_0,…,x_J) have the law η_l^{⊞d}. For a=(a_0,…,a_J)∈E we have |det_E(a)|=|det a_0|^{d′}∏\_{j ≥ 1}|a_j| with d′=d for d ≥ 3 and d′=1 for d=2. So if |det_E(y+x)| ≤ M^{-ε_E}, then |det(y_0+x_0)| ≤ M^{-ε_E/(2d)} or |y_j+x_j| ≤ M^{-ε_E/(2J)} for some j ≥ 1. By (2.3), used with 2ρ in the place of ρ, and with all summands but one fixed, each of the last events has probability ≤ 2M^{ε₂−ε_Eκ_♯/(2J)} ≤ M^{-ε_Eκ_♯/(4J)} for large M. For the first event the argument in the proof of ALLDIM, Proposition 8, (ii), applies: x_0 is a sum of d independent terms, and d applications of the Cauchy–Schwarz inequality bound P^{2^d} by the probability that |𝐃₀(Y_1,…,Y_d)| ≤ 2^dt, t=M^{-ε_E/(2d)}, where 𝐃₀ is the polarisation of det and the Y_i are differences of independent copies of the terms. (𝐃₀(I,…,I)>0, and I∈E_0.) If this holds, then for one i ≤ d the term Y_i lies in the ρ-neighbourhood of a hyperplane of E_0 which depends only on Y_1,…,Y_{i−1}, with ρ=C_dt^{1/d}=C_dM^{-ε_E/(2d²)}: otherwise |𝐃₀(Y_1,…,Y_i,I,…,I)| ≥ c_dρ|𝐃₀(Y_1,…,Y_{i−1},I,…,I)| for all i, hence |𝐃₀(Y_1,…,Y_d)| ≥ (c_dρ)^d𝐃₀(I,…,I)>2^dt. (Let L_i(Y)=𝐃₀(Y_1,…,Y_{i−1},Y,I,…,I) and c_d ≤ 1/|I|. The norm of L_i is ≥ |L_i(I)|/|I|, so |L_i(Y_i)|<c_dρ|L_i(I)| implies that Y_i has distance <ρ from the hyperplane ker L_i. The first audit report, Section 7, C, writes this out; for d=2 it needs no polarisation.) This ρ lies in the range of (2.3), since ε_b<ε_E/(2d²). So P^{2^d} ≤ CM^{ε₂−ε_Eκ_♯/(2d²)} ≤ M^{-ε_Eκ_♯/(4d²)}. Together the probability in (ii) is ≤ M^{-ε_Eκ_♯/(2^{d+2}d²)}+JM^{-ε_Eκ_♯/(4J)} ≤ M^{-ϑ} for large M. As ϑ<ε_Eκ_♯, (Q1) can be used. ∎

## 3. Decomposition of a sum over the group

Let 0<h ≤ r_Γ, 0<r′ ≤ τ ≤ r_Γ, 𝐮∈S_h, a₀∈S_{r′}, a_1,…,a_k,b_1,…,b_k∈S_τ. We consider the words 𝐞=(e_1,…,e_n)=(𝐮,a₀,b_1,a_1,b_2,…,b_k,a_k), n=2k+2; r_i is the scale of e_i, so (r_1,…,r_n)=(h,r′,τ,…,τ). Let F be a bounded function on Γo′ with |F| ≤ 1 and F(P)=0 unless s/K ≤ η(P) ≤ Ks; K is fixed. Put

 s₁=s/(hr′τ^{2k}), 𝒢₁={g∈Γ: s₁/K₁ ≤ η_g ≤ K₁s₁}, W̃_𝐞=w_𝐮(p_{a₀})∏\_{l=1}^kω_l(b_l).

**Lemma 7.** *There are K₁ and c₆>0, depending on Γ,o′,K,k, such that for τ ≤ c₆ and s₁ ≤ c₆τ:*

(a) Σ_{g∈Γ}F(go′)=Σ_{𝐮∈S_h}Σ_{a₀∈S_{r′}}Σ_{a_1,…,a_k,b_1,…,b_k∈S_τ}Σ_{g∈𝒢₁}F(e_1⋯e_ngo′)∏\_{i=1}^nψ_{e_i}(Z(e_i⋯e_ngo′)). *Here τ may depend on 𝐮 and a₀; then s₁, 𝒢₁ and S_τ depend on them, too, and the hypotheses are supposed for each of these values.*

(b) *Let g∈𝒢₁, P_i=e_i⋯e_ngo′, P_{n+1}=go′, and suppose that W̃_𝐞w_{a_k}(Z_g)≠0, or that F(P_1)≠0 and the product in (a) is ≠0. Then*  
 |P_i−p_{e_i}| ≤ Cr_i, η(P_i) ≤ r_i (1 ≤ i ≤ n), |P_{i+1}−q_{e_i}|,|p_{e_{i+1}}−q_{e_i}| ≥ c₂/2 (i<n), |Z_g−q_{a_k}| ≥ c₂/2,  
 |∏\_iψ_{e_i}(Z(P_i))−W̃_𝐞w_{a_k}(Z_g)| ≤ Cτ, *and*

(3.1) η(P_1)/s=(1+O(τ))ρ_gζ_1⋯ζ_k, ρ_g=s^{-1}η_g|Z_g−q_{a_k}|^{-2}·λ_𝐮|p_{a₀}−q_𝐮|^{-2}·τ^kλ_{a₀}λ_{a_1}⋯λ_{a_k}, C^{-1} ≤ ρ_g ≤ C.

(c) *If W̃_𝐞w_{a_k}(Z_g)w_{a_k}(Z_{g′})≠0, g,g′∈𝒢₁, E′=a₀b_1a_1⋯b_ka_k, m(z)=J(z−q_{a_k}), J(v)=v/|v|², then*  
 |Z(𝐮E′go′)−𝐮(E′Z_g)| ≤ Chs₁², |E′Z_g−p_{a₀}| ≤ Cr′, *and*  
 E′Z_g−E′Z_{g′}=σO_{a₀}Z_1O_{a_1}Z_2⋯O_{a_{k−1}}Z_kO_{a_k}(m(Z_g)−m(Z_{g′}))+O(τσ), σ=τ^kλ_{a₀}⋯λ_{a_k}, C^{-1}r′τ^{2k} ≤ σ ≤ Cr′τ^{2k}.

*Proof.* (a) *One letter.* Let G be a function on Γo′ with G(P)=0 unless η(P) ≤ cr, where c is so small that dist(Z(P),Λ) ≤ r for these P∈Γo′ (1.2). Then Σ_{e∈S_r}ψ_e(Z(P))=1 if G(P)≠0, and with P=eP′ for each e

 Σ_{P=go′}G(P)=Σ_{e∈S_r}Σ_{g∈Γ}ψ_e(Z(ego′))G(ego′).

If a term is ≠0, then |go′−q_e| ≥ c₂ by (1.3), and |go′−q_e| ≤ C, since Γo′ is bounded; so η(go′) lies between C^{-1}η(ego′)/r and Cη(ego′)/r by (1.1). We use this n times. After i steps, 0 ≤ i<n, the heights that occur are comparable with s/(r_1⋯r_i)=s₁r_{i+1}⋯r_n ≤ c₆r_{i+1}. So the condition is satisfied in each step if c₆ is small, and at the end g∈𝒢₁ for a suitable K₁. As the letters are introduced one after the other, the scale τ may depend on 𝐮 and a₀.

(b) If F(P_1)≠0 and the product in (a) is ≠0, then by the proof of (a) η(P_i) ≤ r_i for all i, and ψ_{e_i}(Z(P_i))≠0 gives |P_i−p_{e_i}| ≤ Cr_i and |P_{i+1}−q_{e_i}| ≥ c₂. Since |P_{i+1}−p_{e_{i+1}}| ≤ Cr_{i+1} ≤ Cτ for i<n and |go′−Z_g| ≤ Cs₁, the other claims of the first line follow for small τ. If W̃_𝐞w_{a_k}(Z_g)≠0, we argue from the right to the left. We have |Z_g−q_{a_k}| ≥ c₂, so |P_n−p_{a_k}| ≤ Cτ and η(P_n) ≤ Cτs₁ by (1.1); and if |P_{i+1}−p_{e_{i+1}}| ≤ Cr_{i+1} and η(P_{i+1}) ≤ r_{i+1} are known, then w_{e_i}(p_{e_{i+1}})≠0 gives |p_{e_{i+1}}−q_{e_i}| ≥ c₂, |P_{i+1}−q_{e_i}| ≥ c₂/2, and again by (1.1) |P_i−p_{e_i}| ≤ Cr_i, η(P_i) ≤ Cr_iη(P_{i+1}) ≤ r_i (all heights are ≤ Cs₁). So in both cases the first line holds. By (1.4) with P=P_{i+1}, x=p_{e_{i+1}} (for i=n: x=Z_g) we have |ψ_{e_i}(Z(P_i))−w_{e_i}(p_{e_{i+1}})| ≤ Cτ for i<n and |ψ_{a_k}(Z(P_n))−w_{a_k}(Z_g)| ≤ Cs₁ ≤ Cτ. All factors are in [0,1], and W̃_𝐞=∏\_{i<n}w_{e_i}(p_{e_{i+1}}). This is the second line. By (1.1) η(P_1)=η_g∏\_iλ_{e_i}|P_{i+1}−q_{e_i}|^{-2}. We replace P_{i+1} by p_{e_{i+1}} for i<n and by Z_g for i=n; this changes the product by a factor 1+O(τ). The factors for b_l and a_{l−1} together are λ_{a_{l−1}}|p_{b_l}−q_{a_{l−1}}|^{-2}λ_{b_l}|p_{a_l}−q_{b_l}|^{-2}=τλ_{a_{l−1}}ζ_l. This gives (3.1), and ρ_g is comparable with s^{-1}s₁hτ^kr′τ^k=1.

(c) For P=(Z,η), z∈R^d with |P−q_a|,|Z−q_a|,|z−q_a| ≥ c₂/4 we have |Z(aP)−az| ≤ |Z(aP)−aZ|+|aZ−az| ≤ Cλ_a(η²+|Z−z|), because Z(aP)=p_a+λ_aO_a(Z−q_a)/(|Z−q_a|²+η²). We apply this to the letters e_n,…,e_1, P_{i+1} and z_{i+1}=e_{i+1}⋯e_nZ_g (z_{n+1}=Z_g). By induction |Z(P_i)−z_i| ≤ Cr_i⋯r_ns₁², since η(P_{i+1}) ≤ Cr_{i+1}⋯r_ns₁ ≤ Cs₁. (The points Z(P_{i+1}) and z_{i+1} have distance ≥ c₂/4 from q_{e_i}, because |P_{i+1}−q_{e_i}| ≥ c₂/2 by (b), η(P_{i+1}) ≤ Cs₁ and |Z(P_{i+1})−z_{i+1}| ≤ Cs₁².) This is the first claim; the second is (1.1). The formula for E′Z_g−E′Z_{g′} is ALLDIM, Lemma 2(iii). (There the points z,z′ are in Λ; the proof uses only that |z−q_{a_k}|,|z′−q_{a_k}| ≥ c, and that |p_{b_l}−q_{a_{l−1}}|,|p_{a_l}−q_{b_l}| ≥ c.) ∎

*Remark.* The second audit report (Section 7) derives (3.1) and the formula in (c) together, without the points P_i, from one conformal matrix: λ_{E′}O_{E′}=A+O(τσ) with A=σO_{a₀}Z_1O_{a_1}Z_2⋯O_{a_{k−1}}Z_kO_{a_k}. Up to small errors the horizontal part of E′P is linear in A, and the height of E′P depends only on ‖A‖ and P.

## 4. Proof of Theorem 3

Let k,ε_E,ε_b,ε₃ be the numbers of 2.3 for d,α₀,J, and

 c₇=1/(100k), c_N=1/(40(k+1)), 𝐚=4^{-J}α₁.

By (1.2) the sum in Theorem 3 has ≤ C(h/s)^δ terms ≠0. So we may assume that R is large in terms of Γ,o′,ϕ,J,α₀, and that |ϕ| ≤ 1. By hypothesis h/s ≥ R^{40(k+1)}. Write

 F(P)=χ(Z)ϕ(η/s)exp(iP((Z−y_\*)/h,(η/s)²)) for P=(Z,η), P(v,t)=Σ_{0 ≤ j ≤ J}P_j(v)t^j.

For a polynomial G on R^d let |G|\_∞ be the largest absolute value of its coefficients. Let R_ver=max_{j ≥ 1}|P_j|\_∞, and let R_hor be the largest absolute value of the coefficients of P_0 without the constant one; so R=max(R_ver,R_hor). We use Lemma 7 with numbers r′=R^{-e′}, τ=R^{-e}, 0<e ≤ e′ ≤ 5, where e belongs to a finite set 𝐄 which depends only on d,α₀,J, and may depend on (𝐮,a₀). Then

(4.1) s₁=s/(hr′τ^{2k}) ≤ R^{-40(k+1)+5+10k} ≤ R^{-30}, *and for given 𝐮,a₀ there are* ≤ Cτ^{-2kδ}s₁^{-δ}=C(hr′/s)^δ *tuples* (a_1,…,a_k,b_1,…,b_k,g), g∈𝒢₁. So for large R the hypotheses τ ≤ c₆, s₁ ≤ c₆τ of Lemma 7 are satisfied, since R^{-5} ≤ τ ≤ R^{-min 𝐄}.

Only the letters 𝐮∈S_h with |p_𝐮−y_\*| ≤ Ch are needed; there are ≤ C of them, and we fix one. For a₀∈S_{r′} with w_𝐮(p_{a₀})≠0 let v(a₀)=(𝐮(p_{a₀})−y_\*)/h; |v(a₀)| ≤ C by (1.1).

(4.2) *Let G be a polynomial of degree ≤ J on R^d with |G|\_∞=1, r′ ≤ ϵ ≤ 1. There are ≤ Cr′^{-δ}ϵ^{𝐚} elements a₀∈S_{r′} with w_𝐮(p_{a₀})≠0 and |G(v(a₀))| ≤ ϵ.* Proof: let z_{a₀}∈Λ be a point with |z_{a₀}−p_{a₀}| ≤ Cr′. The sets Λ∩B(z_{a₀},r′) have μ-measure ≥ cr′^δ and bounded overlap by (1.2) and SSA, (0.1). On them |x−q_𝐮| ≥ c₂/2, so |𝐮′| lies between ch and Ch, and their images under 𝐮 have μ-measure ≥ ch^δr′^δ, bounded overlap, and lie in B(𝐮(p_{a₀}),Chr′) ⊂ B(y_\*,Ch). On these images |G((x−y_\*)/h)| ≤ ϵ+Cr′ ≤ Cϵ. We cover Λ∩B(y_\*,Ch) by ≤ C balls B(x_ν,h), x_ν∈Λ. The polynomials G_ν(v)=G(v+(x_ν−y_\*)/h) have |G_ν|\_∞ ≥ c, since the translations by bounded vectors are invertible on the space of polynomials of degree ≤ J with bounded inverses. By SSA, Lemma 3, μ{x∈B(x_ν,2h): |G_ν((x−x_ν)/h)| ≤ Cϵ} ≤ Ch^δϵ^{𝐚}. Comparing the measures we get the claim. ∎

By Lemma 7(a),(b) and (4.1)

(4.3) |s^δΣ_gF(go′)| ≤ s^δΣ_𝐮|Σ_{a₀}Σ_{a_1,…,a_k}Σ_{b_1,…,b_k}Σ_{g∈𝒢₁}F(P_1)W̃_𝐞w_{a_k}(Z_g)|+Ch^δmax τ.

For the terms with W̃_𝐞w_{a_k}(Z_g)≠0 we have by Lemma 7(b) |P_2−p_{a₀}| ≤ Cr′, so by (1.1) |Z(P_1)−𝐮(p_{a₀})| ≤ Chr′, and by (3.1)

(4.4) (Z(P_1)−y_\*)/h=v(a₀)+O(r′), (η(P_1)/s)²=(ρ_gζ_1⋯ζ_k)²+O(τ), χ(Z(P_1))=χ(𝐮(p_{a₀}))+O(r′), ϕ(η(P_1)/s)=ϕ(ρ_gζ_1⋯ζ_k)+O(τ), ϕ(ρ_gζ_1⋯ζ_k)=∫ϕ̃(θ)ρ_g^{iθ}(ζ_1⋯ζ_k)^{iθ}dθ,

where ϕ(e^x)=∫ϕ̃(θ)e^{iθx}dθ, |ϕ̃(θ)| ≤ C(1+|θ|)^{-2}. The numbers ρ_g and ζ_l^{±1} are bounded, and ρ_g does not depend on b_1,…,b_k. *Bad pairs.* For a fixed τ=R^{-e} and M=τ^{-1/4} the number of the tuples (a₀,…,a_k)∈S_{r′}×S_τ^k in which a pair (a_{l−1},a_l) is bad is ≤ CM^{-ε_bκ_♯}r′^{-δ}τ^{-kδ} by Proposition 5 (r=r′ for l=1, r=τ for l ≥ 2). They contribute to (4.3) at most s^δ·CM^{-ε_bκ_♯}r′^{-δ}τ^{-kδ}·τ^{-kδ}s₁^{-δ}=CM^{-ε_bκ_♯}h^δ, and there are finitely many e∈𝐄. *Below only tuples without bad pairs are considered.*

**Case 1: R_ver ≥ R^{c₇}.** Let r′=R^{-5}, M₂(a₀)=max_{1 ≤ j ≤ J}|P_j(v(a₀))| ≤ CR. By (4.2) with G=P_j/R_ver, |P_j|\_∞=R_ver, and ϵ=R_ver^{-1/2}, there are ≤ Cr′^{-δ}R^{-𝐚c₇/2} elements a₀ with M₂(a₀)<R_ver^{1/2}. By (4.1) they contribute ≤ Ch^δR^{-𝐚c₇/2} to (4.3), whatever τ is; we take for them one fixed e∈𝐄 (𝐄 is chosen now). For the other a₀ let M₂(a₀)=R^y, c₇/2 ≤ y ≤ 21/20. There is a finite set 𝐄 ⊂ (0,5], depending only on c₇,ε_E, such that for each such y there is e∈𝐄 with |y−e/4| ≤ (ε_E/8)(e/4). We choose τ=R^{-e} in this way. So with M=τ^{-1/4}=R^{e/4}

 M^{1−ε_E/8} ≤ M₂(a₀) ≤ M^{1+ε_E/8}, M ≥ R^{c₇/3}, r′ ≤ τ=M^{-4}.

By (4.4) the phase is P_0(v(a₀))+Σ_{j ≥ 1}P_j(v(a₀))(ρ_gζ_1⋯ζ_k)^{2j}+O(Rr′+M₂(a₀)τ), and the error is O(M^{-2}). So by (4.1), up to an error O((hr′)^δ(M^{-2}+τ)), the contribution of a₀ to (4.3) is ≤ s^δ times the integral over θ with the weight |ϕ̃(θ)| of

 Σ_{a_1,…,a_k}Σ_{g∈𝒢₁, w_{a_k}(Z_g)≠0}|Σ_{b_1,…,b_k}∏\_lω_l(b_l)ζ_l^{iθ}·exp(iΣ_{j ≥ 1}c_j(ζ_1⋯ζ_k)^{2j})|, c_j=P_j(v(a₀))ρ_g^{2j}.

For these g the number ρ_g is comparable with 1, since |p_{a₀}−q_𝐮|, |Z_g−q_{a_k}| ≥ c₂. So max|c_j| is comparable with M₂(a₀), and it lies in [M^{1−ε_E/2},M^{1+ε_E/2}]. By Proposition 6 with N=0, f_l=ζ_l^{iθ}, the inner sum is ≤ Cτ^{-kδ}M^{-ε₃}. So the contribution of a₀ is ≤ Cs^δτ^{-2kδ}s₁^{-δ}M^{-ε₃}+C(hr′)^δM^{-2} ≤ C(hr′)^δM^{-min(ε₃,2)}, and the sum over a₀ is ≤ Ch^δR^{-c₇min(ε₃,2)/3}.

**Case 2: R_ver<R^{c₇}.** Then R_hor=R. Let r′=R^{-2/3} and Φ(x)=P_0((𝐮(x)−y_\*)/h), |x−q_𝐮| ≥ c₂/4, |x| ≤ R₂. The first and second derivatives of Φ are ≤ CR. Let 𝐝=∇Φ(p_{a₀})=h^{-1}𝐮′(p_{a₀})^T∇P_0(v(a₀)). As 𝐮′(p_{a₀}) is λ_𝐮|p_{a₀}−q_𝐮|^{-2} times an orthogonal matrix, |𝐝| is comparable with |∇P_0(v(a₀))|. There is ν∈{1,…,d} with |∂\_νP_0|\_∞ ≥ R. By (4.2) with G=∂\_νP_0/|∂\_νP_0|\_∞ and ϵ=R^{-1/10} there are ≤ Cr′^{-δ}R^{-𝐚/10} elements a₀ with |∇P_0(v(a₀))|<R^{9/10}; as before they contribute ≤ Ch^δR^{-𝐚/10} to (4.3). For the other a₀ let Y=|𝐝|r′=R^y; so 1/5 ≤ y ≤ 2/5. There is a finite set 𝐄 (depending only on k,ε_E) such that for each such y there is e∈𝐄 with |y−(2k+¼)e| ≤ (ε_E/16)(e/4). Then 2/(25k) ≤ e ≤ 1/(4k), and with τ=R^{-e}, M=τ^{-1/4}=R^{e/4}

(4.5) M^{1−ε_E/16} ≤ Yτ^{2k} ≤ M^{1+ε_E/16}, M ≥ R^{1/(50k)}=R^{2c₇}, r′ ≤ τ=M^{-4}.

*The phase.* Let E′=a₀b_1a_1⋯b_ka_k. By Lemma 7(c) and (4.1), with |x−q_𝐮| ≥ c₂/2 on the segment from p_{a₀} to E′Z_g,

 P_0((Z(P_1)−y_\*)/h)=Φ(E′Z_g)+O(Rs₁²)=Φ(p_{a₀})+⟨𝐝,E′Z_g−p_{a₀}⟩+O(Rr′²+Rs₁²), Rr′²=R^{-1/3}.

By (4.4) Σ_{j ≥ 1}P_j((Z(P_1)−y_\*)/h)(η(P_1)/s)^{2j}=Σ_{j ≥ 1}c_j(g)(ζ_1⋯ζ_k)^{2j}+O(R^{c₇}τ) with c_j(g)=P_j(v(a₀))ρ_g^{2j}, and R^{c₇}τ ≤ M^{1/2−4}. All errors together contribute ≤ Ch^δ(R^{-1/3}+M^{-3}) to (4.3). It remains to bound, for each θ and each tuple a₀,…,a_k,

 𝒮=|Σ_{b_1,…,b_k}∏\_lω_l(b_l)ζ_l^{iθ}Σ_{g∈𝒢₁}w_{a_k}(Z_g)ρ_g^{iθ}exp(i⟨𝐝,E′Z_g⟩+iΣ_{j ≥ 1}c_j(g)(ζ_1⋯ζ_k)^{2j})|.

By the Cauchy–Schwarz inequality for the sum over the b_l with the weights ∏ω_l(b_l), whose sum is ≤ Cτ^{-kδ},

 𝒮² ≤ Cτ^{-kδ}Σ_{g,g′}|Σ_{b_1,…,b_k}∏\_lω_l(b_l)exp(i⟨𝐝,E′Z_g−E′Z_{g′}⟩+iΣ_{j ≥ 1}(c_j(g)−c_j(g′))(ζ_1⋯ζ_k)^{2j})|,

g,g′∈𝒢₁, w_{a_k}(Z_g)w_{a_k}(Z_{g′})≠0. By Lemma 7(c) ⟨𝐝,E′Z_g−E′Z_{g′}⟩=⟨N,O_{a₀}Z_1O_{a_1}⋯O_{a_{k−1}}Z_k⟩+O(|𝐝|στ) with N=σ𝐝u^T, u=O_{a_k}(m(Z_g)−m(Z_{g′})), which does not depend on the b_l; |𝐝|στ ≤ CYτ^{2k}τ ≤ CM^{-2}. Since |m(z)−m(z′)|=|z−z′|/(|z−q_{a_k}||z′−q_{a_k}|), |N|\_\* is comparable with Yτ^{2k}|Z_g−Z_{g′}|. Suppose that |Z_g−Z_{g′}| ≥ M^{-ε_E/4}. Then M^{1−ε_E/2} ≤ |N|\_\* ≤ M^{1+ε_E/2} by (4.5), and |c_j(g)−c_j(g′)| ≤ CR^{c₇} ≤ M. So Proposition 6 (with f_l=1) shows that the inner sum is ≤ Cτ^{-kδ}(M^{-ε₃}+M^{-2}). By (1.2) (with r=s₁ ≤ R^{-30} and ρ=M^{-ε_E/4} ≥ s₁) there are ≤ Cs₁^{-2δ}M^{-ε_Eδ/4} pairs g,g′∈𝒢₁ with |Z_g−Z_{g′}|<M^{-ε_E/4}, and δ ≥ α(Γ) ≥ α₀. Hence

 𝒮² ≤ C(τ^{-kδ}s₁^{-δ})²(M^{-ε₃}+M^{-2}+M^{-ε_Eα₀/4}).

Summing over a_1,…,a_k and over a₀ we see that these terms contribute ≤ s^δ·Cr′^{-δ}τ^{-2kδ}s₁^{-δ}M^{-c₈}=Ch^δM^{-c₈} to (4.3), c₈=½min(ε₃,2,ε_Eα₀/4), and M ≥ R^{2c₇}.

In both cases the sum is ≤ Ch^δR^{-ε_N}, where ε_N is the smallest of the exponents that occurred; it depends only on d,α₀,J. ∎

## 5. A bilinear estimate

**Theorem 9.** *Let d ≥ 2, α₀,κ₁,γ∈(0,1]. There is ε=ε(d,α₀,κ₁,γ)>0 with the following property. Let Γ be normalised, α(Γ) ≥ α₀, and let Γ preserve the orientation if d=2; let o′∈H^{d+1}, C₀ ≥ 1. There is C=C(Γ,o′,C₀,d,α₀,κ₁,γ) such that for all T ≥ 1, C₀^{-1}T^{-κ₁} ≤ s ≤ C₀T^{-κ₁}, s ≤ 1,*

 s^δ|Σ_{g∈𝒬}∫\_𝖶a_gβ(w)exp(iT log(|Z_g−w|²+η_g²))dν(w)| ≤ CT^{-ε},

*if 𝒬 ⊂ {g∈Γ∖{1}: s/C₀ ≤ λ_g ≤ C₀s}, 𝖶 ⊂ 𝖧∩B(0,C₀) is a Borel set, ν a measure on 𝖶, ν(𝖶) ≤ 1, ν(B(w,ρ)) ≤ C₀ρ^γ for w∈𝖧, T^{-κ₁} ≤ ρ ≤ 1, |a_g| ≤ 1, β is a Borel function on 𝖶, |β| ≤ 1, and |w−Z_g| ≥ C₀^{-1} for all w∈𝖶 and all g∈𝒬 with a_g≠0. (|Z_g−w| is the distance in R^{d+1}.)*

*Proof.* This is the proof of SSA, Theorem 1 (SSA, Section 3); the measure μ is replaced by a measure on 𝒬, and SSA, Lemma 4, by Theorem 3. We give the constants and all changes.

*Constants.* κ′=min(κ₁,1/20), Q₀=(1+2/κ₁)^{d+1}, 𝐧∈N with 𝐧κ′γ ≥ Q₀+3 and 𝐧 ≥ 12/κ₁ (it is called k in SSA); m_hi=κ₁/2, m_lo=1/(4𝐧), J=8𝐧, σ=1/(16𝐧); ε_N,c_N from Theorem 3 for d,α₀,J; c₀=c_Nκ₁/4, ς=c₀/4 (it is called η in SSA; c_N may be replaced by a smaller number, so let c_N ≤ ½; then ς ≤ 1/32); n₀∈N with (m_hi−m_lo)/n₀ ≤ c₀/(2J), m_i=m_hi−i(m_hi−m_lo)/n₀, n₁=n₀+1; ε>0 with (8𝐧n₁+5)ε<min(ςε_N,c₀), (4𝐧n₁+3)ε<σγ, (8𝐧n₁²+5n₁+4𝐧n₁+2𝐧)ε ≤ 1. They can be chosen as functions of d,α₀,κ₁,γ only (for example 𝐧 and n₀ as small as possible).

*The measure.* By (1.2) 𝒬 has ≤ Cs^{-δ} elements. Let 𝐦=c₉s^δΣ_{g∈𝒬}δ_g with c₉>0 such that 𝐦(𝒬) ≤ 1, L(g,w)=log(|Z_g−w|²+η_g²), ξ_w(g)=a_ge^{iTL(g,w)} and S=∫∫ξ_w(g)β(w)d𝐦(g)dν(w). We suppose |S|>T^{-ε} and derive a contradiction for large T; for bounded T there is nothing to prove.

*Cubes (SSA, 3.2).* Let h_i be the power of 2 with ½T^{-m_i}<h_i ≤ T^{-m_i}, 𝒫_i the set of the half-open dyadic cubes of side h_i in R^d that contain a point Z_g, g∈𝒬. As dist(Z_g,Λ) ≤ Cs ≤ h_i for large T, 𝒫_i has ≤ Ch_i^{-δ} elements. Let 𝐦(Q)=𝐦{g: Z_g∈Q}, 𝐄_Q[f]=𝐦(Q)^{-1}∫\_{Z_g∈Q}f d𝐦, A(Q;w)=𝐄_Q[ξ_w]. The proof of SSA, Lemma 5, uses only that 𝒫_i refines 𝒫_{i+1}, that #𝒫_i ≤ Ch_i^{-δ}, and that the masses are ≤ 1. So there are cubes Q_0 ⊂ ⋯ ⊂ Q_{n₀}, Q_i∈𝒫_i, an element g_\*∈𝒬 with Z_{g_\*}∈Q_0, and 𝖶\* ⊂ 𝖶 with ν(𝖶\*) ≥ T^{-2ε}/16, 𝐦(Q_i) ≥ T^{-4ε}h_i^δ, |A(Q_i;w)| ≥ T^{-2ε} for w∈𝖶\*, 0 ≤ i ≤ n₀. Let y_\*∈Λ be a point with |y_\*−Z_{g_\*}| ≤ Cs, and 𝐡_i=(√d+1)h_i; so Q_i ⊂ B(y_\*,𝐡_i) for large T. Since A(Q_i;w)≠0, there is g∈𝒬 with Z_g∈Q_i, a_g≠0. Hence

(5.1) |w−x| ≥ (2C₀)^{-1} *for w∈𝖶 and all x∈R^d with* |x−y_\*| ≤ 4𝐡_i, 0 ≤ i ≤ n₀.

Let λ₀ be the normalised restriction of ν to 𝖶\*, so λ₀(B(w,ρ)) ≤ 16C₀T^{2ε}ρ^γ for T^{-κ₁} ≤ ρ ≤ 1. Let χ_i be as in SSA, 3.2: χ_i∈C¹, 0 ≤ χ_i ≤ 1, χ_i=1 on B(y_\*,𝐡_i), supp χ_i ⊂ B(y_\*,2𝐡_i), |∇χ_i| ≤ 2/𝐡_i. By (1.2) there is K₂=K₂(Γ,o′,C₀) with η_g/s∈[1/K₂,K₂] for g∈𝒬; let ϕ∈C_c^∞((0,∞)), 0 ≤ ϕ ≤ 1, ϕ=1 on [1/K₂,K₂].

*Tuples (SSA, 3.3).* For D=(w_1,…,w_{2𝐧})∈𝖶\*^{2𝐧} let σ_l=1 for l ≤ 𝐧, σ_l=−1 for l>𝐧, G_D(Z,η)=Σ_lσ_l log(|Z−w_l|²+η²), Φ_i(D)=|𝐄_{Q_i}[e^{iTG_D(Z_g,η_g)}]|, and

 Ψ_i(D,D′)=h_i^{-δ}s^δ|Σ_{g∈Γ}χ_i(Z_g)ϕ(η_g/s)e^{iT(G_D−G_{D′})(Z_g,η_g)}| ≤ C.

(From here to (5.3) c and c_\* denote two fixed numbers, which depend on T.) *Let c=½T^{-4𝐧n₁ε}, 𝒢={D: Φ_i(D) ≥ c for all i}. Then λ₀^{2𝐧}(𝒢) ≥ c, and ∫∫Ψ_idλdλ ≥ C^{-1}c²T^{-4ε} for every probability measure λ on 𝒢 and every i.* The first claim is proved as in SSA, Lemma 6. For the second let 𝐄_{Q_i}[e^{iTG_D(Z_g,η_g)}]=ϑ(D)Φ_i(D), |ϑ|=1, F(g)=∫ϑ̄(D)e^{iTG_D(Z_g,η_g)}dλ(D). Then c ≤ ∫Φ_idλ=𝐄_{Q_i}[F]. Since |F|² ≥ 0 and χ_i(Z_g)ϕ(η_g/s) is ≥ 0 for all g∈Γ and =1 for g∈𝒬, Z_g∈Q_i,

 c² ≤ 𝐄_{Q_i}[|F|²] ≤ T^{4ε}h_i^{-δ}c₉s^δΣ_{g∈Γ}χ_i(Z_g)ϕ(η_g/s)|F(g)|² ≤ CT^{4ε}∫∫Ψ_idλdλ.

*Jets (SSA, 3.4).* Let w∈𝖶, w−y_\*=(p,q)∈R^d×[0,∞), N=|p|²+q²∈[(2C₀)^{-2},C]. For v∈R^d, ζ ≥ 0 we have |y_\*+v−w|²+ζ=N(1+(|v|²−2⟨v,p⟩+ζ)/N), so

(5.2) log(|y_\*+v−w|²+ζ)=log N+Σ_{1 ≤ |β|+j ≤ J}c_{β,j}(w)v^βζ^j+O((C₆(|v|+ζ))^{J+1}) *for* |v|+ζ ≤ 1/C₆, |c_{β,j}(w)| ≤ C.

(Expand log(1+·); for complex v,ζ with |v|,|ζ| ≤ 2/C₆ the argument has absolute value ≤ ½.) Let P_{β,j}(D)=Σ_lσ_lc_{β,j}(w_l) and

 N_i(D,D′)=max_{1 ≤ |β|+j ≤ J}T𝐡_i^{|β|}s^{2j}|P_{β,j}(D)−P_{β,j}(D′)|.

*If T^ς ≤ N_i(D,D′) ≤ T^{c₀}, then Ψ_i(D,D′) ≤ C(T^{-ςε_N}+T^{-1}).* Let P(v,t)=Σ_{1 ≤ |β|+j ≤ J}T𝐡_i^{|β|}s^{2j}(P_{β,j}(D)−P_{β,j}(D′))v^βt^j. If χ_i(Z_g)ϕ(η_g/s)≠0, then |Z_g−y_\*| ≤ 2𝐡_i, η_g² ≤ Cs², and by (5.2)

 T(G_D−G_{D′})(Z_g,η_g)=const+P((Z_g−y_\*)/𝐡_i,(η_g/s)²)+O(T(C(𝐡_i+s²))^{J+1}),

and the error is O(T^{1−m_lo(8𝐧+1)})=O(T^{-1}). The largest coefficient of P is R=N_i ≥ T^ς, and (𝐡_i/s)^{c_N} ≥ C^{-1}T^{c_Nκ₁/2} ≥ T^{c₀} ≥ R for large T. So Theorem 3 with h=𝐡_i gives the claim. ∎

*The first cube (SSA, 3.5).* Let 𝒢′={D∈𝒢: |w_l−w_{l′}| ≥ T^{-σ} for 1 ≤ l<l′ ≤ 𝐧}; as in SSA λ₀^{2𝐧}(𝒢′) ≥ c/2. We divide the range of each P_{β,j} into intervals of length ≤ T^{c₀−1}𝐡_0^{-|β|}s^{-2j}. As 𝐡_0,s² ≤ CT^{-κ₁/2}, one interval is enough if |β|+j ≥ 2/κ₁ and T is large; for the other (β,j), whose number is ≤ Q₀, at most CT intervals are needed. So there is 𝒢_0 ⊂ 𝒢′ with λ₀^{2𝐧}(𝒢_0) ≥ C^{-1}T^{-Q₀}c and N_0 ≤ T^{c₀} on 𝒢_0×𝒢_0.

*The chain (SSA, 3.6).* Nothing changes, since N_{i+1} ≤ (𝐡_{i+1}/𝐡_i)^JN_i holds also here (the factors s^{2j} do not depend on i): with c_\*=C^{-1}c²T^{-4ε} we get sets 𝒢_{i+1} ⊂ 𝒢_i, 0 ≤ i ≤ n₀, with λ₀^{2𝐧}(𝒢_{i+1}) ≥ (c_\*/C)λ₀^{2𝐧}(𝒢_i) and N_i ≤ 2T^ς on 𝒢_{i+1}×𝒢_{i+1}. At the end

(5.3) λ₀^{2𝐧}(𝒢_{n₁}) ≥ (c_\*/C)^{n₁}C^{-1}T^{-Q₀}c, |P_{β,0}(D)−P_{β,0}(D′)| ≤ CT^{ς−1+m_lo|β|} ≤ CT^{ς−1/2} *for* D,D′∈𝒢_{n₁}, 1 ≤ |β| ≤ 2𝐧.

*The end (SSA, 3.7).* By (5.2) with ζ=0, c_{β,0}(w) is twice the coefficient c_β(w) of SSA, (3.2). So (5.3) is SSA, (3.3), with ς,𝐧 in the place of η,k. The argument of SSA, 3.7, uses only this inequality, (5.1), the bound for λ₀, the separation of w_1,…,w_{𝐧} by T^{-σ} and ς ≤ 1/32. It shows that 𝐧κ′γ ≤ Q₀+1+C/log T; this contradicts the choice of 𝐧 for large T. ∎

*Remark.* The third audit report (Section 6) proves this last step in a second way, directly in R^{d+1} and without Newton's identities: with w_l−y_\*=(p_l,q_l) the polynomial ∏\_{m ≤ 𝐧}|y_\*+v−w_m|² vanishes at v=p_l+iq_lω for every unit vector ω∈R^d, and for a suitable ω this gives ∏\_{m ≤ 𝐧}|w_l−w_m⁰|² ≤ CT^{ς−1/2} for l ≤ 𝐧 and any two D=(w_m), D⁰=(w_m⁰) in 𝒢_{n₁} with the same w_{𝐧+1},…,w_{2𝐧}. There ς<1/16 is enough.

## 6. Proof of Theorem 1 and Corollary 2

*Reduction.* If d=2 and Γ contains an element γ₁ that reverses the orientation, let Γ⁺ be the subgroup (of index 2) of the elements that preserve it. It is normalised and has the same Λ,δ,μ and α. The sum over Γ is the sum of the sums over Γ⁺ with the points o,o′ and o,γ₁o′. So we may assume that Γ preserves the orientation if d=2. For bounded T the bound is trivial, since the sum has ≤ CX^δ terms; let T be large.

*Smooth χ.* Let κ₁=κ/2, s=T^{-κ₁}, t=X^{-1}T^{κ₁} ≤ T^{-κ₁}; so st=X^{-1}. Write D_γ=cosh d(o,γo′), γo′=(Z_γ,η_γ). We use SSA, 5.1 and 5.3, with this s and t; the condition κ>½ is used there only after the formula for the sum. So let ψ_i,v_i,Θ_i be as in SSA, 5.1 (for the scale t), 𝒬={g∈Γ∖{1}: s/K ≤ λ_g ≤ Ks}, w_i=v_i^{-1}o. We recall the argument, because o′≠o is allowed here. If D_γ/X∈supp χ, then for large T γ≠1, λ_γ and η_γ are comparable with st, dist(Z_γ,Λ) ≤ Cst ≤ t, so Σ_iψ_i(Z_γ)=1. If ψ_i(Z_γ)≠0, g=v_i^{-1}γ, then g≠1, |γo′−x_i| ≤ 5t, |go′−q_{v_i}| ≥ c₂ by SSA, (1.7), and by (1.1) η_g is comparable with s; so g∈𝒬 for a suitable K. (Pairs with v_ig=1 do not contribute for large T, since then χ(D_1/X)=0.) Conversely, if g∈𝒬, γ=v_ig and D_γ/X∈supp χ, then |ψ_i(Z_γ)−Θ_i(Z_g)| ≤ Cs² (SSA, after (5.5); go is replaced by go′). There are ≤ C(st)^{-δ}=CX^δ pairs (i,g), and D_{v_ig}=cosh d(w_i,go′). Hence

 Σ_γχ(D_γ/X)D_γ^{iT}=X^{iT}Σ_iΣ_{g∈𝒬}Θ_i(Z_g)χ(e^{U_{i,g}})e^{iTU_{i,g}}+O(X^δs²), U_{i,g}=log(X^{-1}cosh d(w_i,go′)).

Let η(w_i) be the height of w_i. By SSA, (5.4), *without any error term*

(6.1) cosh d(w_i,go′)=(|Z_g−w_i|²+η_g²)/(2η(w_i)η_g).

Let χ(e^U)=∫χ̂(θ)e^{iθU}dθ, |χ̂(θ)| ≤ C(1+|θ|)^{-3}. The part |θ|>T/4 contributes ≤ CX^δT^{-2}. For |θ| ≤ T/4 let T_1=T+θ∈[¾T,5T/4]; then e^{iT_1U_{i,g}}=(2Xη(w_i)η_g)^{-iT_1}exp(iT_1log(|Z_g−w_i|²+η_g²)). So it suffices to show: for |a_g|,|b_i| ≤ 1

(6.2) |Σ_{g∈𝒬}Σ_iΘ_i(Z_g)a_gb_i exp(iT_1log(|Z_g−w_i|²+η_g²))| ≤ C(st)^{-δ}T^{-ε}, ε=ε(d,α₀,κ₁,α₀) from Theorem 9.

This is proved like SSA, Lemma 8. We divide B(0,L) into ≤ C Borel sets 𝖪_1,𝖪_2,… of diameter ≤ c₂/8 and consider the pairs with Z_g∈𝖪_a, q_{v_i}∈𝖪_b. If dist(𝖪_a,𝖪_b)<c₂/2, the terms vanish by SSA, (5.1). Otherwise we insert the Fourier series SSA, (5.2), and fix m∈Z^d. We apply Theorem 9 with T_1,κ₁,γ=α₀, the set {g∈𝒬: Z_g∈𝖪_a}, the coefficients a_ge^{πi⟨m,Z_g⟩/L}, the measure ν with the mass c₁₀t^δ#{i: w_i=w, q_{v_i}∈𝖪_b} at each point w (c₁₀>0 a small constant), and as β(w) the mean value of the numbers C^{-1}(1+|m|)^{d+1}θ_{i,m}b_i over these i. The hypotheses hold with a constant C₀: |w_i−q_{v_i}| ≤ Ct ≤ CT^{-κ₁}, so by SSA, (1.7), ν(𝖧) ≤ 1 and ν(B(w,ρ)) ≤ Cρ^δ ≤ Cρ^{α₀} for T_1^{-κ₁} ≤ ρ ≤ 1; and |Z_g−w_i| ≥ c₂/2−Ct ≥ c₂/4. So for fixed a,b,m the sum is ≤ C(1+|m|)^{-d−1}(st)^{-δ}T^{-ε}, and we sum over m,a,b. ∎

Altogether the sum in Theorem 1 is ≤ CX^δ(T^{-ε}+T^{-κ}+T^{-2}) for smooth χ, because s²=T^{-κ}.

*Intervals.* SSA, 5.4, applies word for word with V_γ=D_γ/X: it uses only the bound for smooth χ for all X ≥ T^κ and for all smaller T, and the way in which this bound is proved (here with the errors T^{-ε} and T^{-κ}). This proves Theorem 1. ∎

*Corollary 2.* As in SSA, 5.5: after a conjugation in Isom(H^{p+1}) the group G^{(D)} is normalised, d=p ≥ 2, with the exponent δ₁ and α(G^{(D)})=α(G) ≥ δ₁−(p−1) ≥ η. We apply Theorem 1 with α₀=η, o=o′ (the image of the base point), X=T^κ, the interval [A₁,A₂], the factor v^{-δ_\*} and −T in the place of T. The sum is ≤ X^{-δ_\*}·CX^{δ₁}T^{-ε} ≤ CT^{-ε}. ∎

## 7. Remarks

1. *What changes for κ ≤ ½.* In SSA the points Z_g could be treated as points of Λ, and η_g² gave only an error term: there Ts² is a negative power of T. Here Ts² may be a positive power of T. The phase then contains the terms Σ_jc_{0,j}(w)η_g^{2j} and mixed terms. As a function on the orbit, η_g/s is not smooth at the scale of the distances |Z_g−Z_{g′}|. Theorem 3 treats this. In Case 1 of its proof only the oscillation in ‖Z_1⋯Z_k‖ is used, for each g separately; in Case 2 the oscillation in the horizontal direction, while the terms with η_g are carried along as a part of the character of E_0⊕R^J.

2. *What is not proved.* (i) d=1: the same scheme with δ in the place of α(Γ) should work, but this is not written here. (ii) A saving that depends only on a lower bound for δ₁ in Corollary 2, for p ≥ 2 and δ₁ ≤ p−1. (iii) A uniform improvement of the spectral gap for d ≥ 5 and δ ≤ ⌊(d−2)/3⌋. (iv) Cocompact groups.
