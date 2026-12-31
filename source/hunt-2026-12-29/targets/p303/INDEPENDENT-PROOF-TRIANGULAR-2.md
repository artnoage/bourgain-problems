*Second independent proof of Theorem 1 of `GENERIC-SIMPLICITY.md` (triangular lattice), written on 30 December 2026 by an AI agent (Grok Bot using Grok Build). The agent was given only the statement, which is printed at the beginning of the text, and could use the published literature. The question came with its source, with the formula for R as an integral over the unit circle, and with the remark that coins with three different eigenvalues are known (L. Eriksson, 2026) but do not settle the question, because R is not a real-analytic function of the coin on all of U(3). The agent did not see `GENERIC-SIMPLICITY.md`, the report on it, the sheet of Problem P303 or the other independent proof (`INDEPENDENT-PROOF-TRIANGULAR.md`). As in these two texts, the torus is shifted into the complex domain and R is studied near the logarithms that appear at the critical levels, and the proof ends at the same coin, up to its sign and a permutation of the channels. The exceptional coins are described here in other coordinates, the squares of the moduli of the entries, and the proof that the three eigenvalues of this coin are different is another one. Another AI agent audited the whole text (`AUDIT-INDEPENDENT-PROOF-TRIANGULAR-2.md`). It found the whole proof valid, without a gap, and listed eleven small points of wording and detail. Its report also contains second proofs of Lemmas 3.2, 5.3 and 5.5. The coordinating AI agent read the text line by line and found no error. It is not refereed, and no human has checked it. Compared with the audited version, the following is changed here: some phrases about the order that the agent was given, the names of the programs, one reference, the layout, and the corrections and additions for which the auditor asked. An AI agent that edited the text made them: the sentences in square brackets that begin with "Added" (after (1.3) and in the proofs of Lemmas 3.2, 3.3 and 5.5), one more wall in the paragraph "Idea", the last digit of one number (in "Idea" and at the end of 6.5, where it is now also said what the simulation gives), half a sentence in Section 8(e), and two more facts in the last item of Section 10. sha256 of the audited version: `ae8c31344aecc638ef372d23c188c2ae5e92c61af3b5aa7b99df7c7df8d56e2f`.*

# For almost every coin in U(3) the return operator has three different eigenvalues

**Result.** For almost every coin C in U(3) the operator R(C) has three different eigenvalues. A little more is proved: R is real-analytic on an explicit open set 𝒢 of full measure, and the coins with three different eigenvalues contain an open dense set of full measure.

## 0. Statement

Hilbert space l²(Z²)⊗C³, steps v_1=e_1, v_2=e_2, v_0=−e_1−e_2, S|x>|j>=|x+v_j>|j>, U=S(1⊗C) with C∈U(3), P = projection on the site 0 (its range is identified with C³), Q=1−P, a_n=PU(QU)^{n−1}P, R(C)=Σ_{n≥1}a_n^\*a_n. Matrix indices and channel indices are 0,1,2 and are read modulo 3.

For C∈U(3) let B_ij=|C_ij|², S=B_00+B_11+B_22 and

 x_j = B_jj − S/3,  y_0=(S−1)/3, y_1=(B_01+B_12+B_20−1)/3, y_2=(B_02+B_10+B_21−1)/3.

Then x and y lie in V={v∈R³: v_0+v_1+v_2=0}. For v∈V let μ(v)≥0 be the unique number for which there is s∈R³ with s_j²=v_j+μ(v) and s_0s_1+s_1s_2+s_2s_0=0 (Lemma 4.2). Let 𝒢 be the set of all C∈U(3) with

 (G1) all entries of C are different from 0, and C_00C_11·conj(C_01C_10) is not real;  
 (G2) x_0,x_1,x_2 are pairwise different;  
 (G3) y_0,y_1,y_2 are pairwise different;  
 (G4) Φ(x,y):=3μ(x)+3μ(y) ≠ 1.

**Theorem.** (i) 𝒢 is open and U(3)∖𝒢 is a Haar null set. (ii) R is real-analytic on 𝒢. (iii) The discriminant of the characteristic polynomial of R(C) does not vanish identically on any connected component of 𝒢. Consequently, for Haar-almost every C∈U(3) the operator R(C) has three different eigenvalues; the coins with this property contain an open dense subset of U(3) of full measure.

**Idea.** R is an integral over the unit circle of a function of the 3×3 matrix M(z)=∫(1−zD(β)C)^{-1}dβ. M is singular at the van Hove points of the bands of U. As long as these points are nondegenerate and lie at different levels, R is real-analytic in C (Section 3). The coins where this fails are contained in (G1)–(G4)-walls that can be written down explicitly (Section 4). In the coordinates (x,y) the walls are six hyperplanes through 0, one star-shaped surface around 0 and the boundary of the star-shaped set 𝒟° of the moduli of all coins with (G1), and *every* chamber has the same coin (up to trivial symmetries)

 C♭ = (1/3)[[−2,1,2],[1,−2,2],[2,2,1]]

in its closure (Section 5). R is continuous at C♭, and R(C♭) has three different eigenvalues (0.0610, 0.2273, 0.4328; Section 6). So the discriminant is not identically zero on any chamber.

## 1. Preliminaries

**1.1 The matrix M.** Let 𝕋²={β∈(R/2πZ)³: β_0+β_1+β_2=0} with normalised Haar measure dβ (coordinates β_1,β_2), D(β)=diag(e^{iβ_j}). In Fourier space U is multiplication by D(β)C, so PU^nP=∫(D(β)C)^n dβ and

 (1.1) M(z):=Σ_{n≥0}z^nPU^nP=∫_{𝕋²}(1−zD(β)C)^{-1}dβ, |z|<1.

Splitting according to the first return, PU^nP=Σ_{j=1}^n(PU^{n−j}P)a_j for n≥1, hence a(z):=Σ_{n≥1}a_nz^n=1−M(z)^{-1}. For a unitary matrix V and X=(1−zV)^{-1} one has X+X^\*−1=(1−|z|²)XX^\*. Therefore

 (1.2) M(z)+M(z)^\*≥1, so M(z) is invertible, ‖M(z)^{-1}‖≤2, and 1−a^\*a=M^{-1*}(M+M^\*−1)M^{-1}≥0.

So a is a bounded analytic function in the disc, it has boundary values almost everywhere on |z|=1, and by Parseval's identity and a(0)=0

 (1.3) 1+R(C)=∫_{|z|=1}(M_+^{-1})^\*M_+^{-1} (normalised arc length), M_+=boundary values from |z|<1, wherever they exist.

[Added: det M(z)^{-1}=det(1−a(z)) is bounded and analytic in the disc and equals 1 at z=0, so its boundary values are different from 0 almost everywhere. Hence M_+ exists almost everywhere and M_+^{-1}=1−a_+.]

**1.2 Symmetries.** (a) If E_1,E_2 are diagonal unitary matrices, write E_2E_1=λD(β°) with λ³=det(E_1E_2). Then D(β)E_1CE_2=E_2^{-1}(λD(β+β°)C)E_2, hence M_{E_1CE_2}(z)=E_2^{-1}M_C(λz)E_2 and R(E_1CE_2)=E_2^{-1}R(C)E_2. (b) For a permutation matrix Π, R(ΠCΠ^{-1})=ΠR(C)Π^{-1}, because permutations preserve 𝕋². (c) M_{C̄}(z)=conj(M_C(z̄)), so R(C̄)=conj(R(C)). In all three cases the spectrum of R is unchanged. (d) With β°=(2π/3)(1,1,1) one gets M(e^{2πi/3}z)=M(z), so M is a power series in w=z³.

**1.3 A fact on zero sets.** *If F is real-analytic on a connected real-analytic manifold and F≢0, then F^{-1}(0) is a null set.* Proof. Otherwise, in some chart, F^{-1}(0) has a point c of Lebesgue density one. If F≢0 near c, then F(c+ξ)=F_m(ξ)+O(|ξ|^{m+1}) with a homogeneous polynomial F_m≢0 of degree m. For small η>0 the cone |F_m(ξ)|≥η|ξ|^m has a positive proportion in each ball, and F(c+ξ)≠0 on it for small ξ≠0; this contradicts density one. So F≡0 near c, and then everywhere because the manifold is connected. ∎

## 2. The characteristic function and its critical zeros

Let C∈U(3), det C=e^{iφ}, C_jj=ρ_je^{iγ_j}, and p(θ,β,C)=det(1−e^{iθ}D(β)C).

**Lemma 2.1.** p=−2i e^{i(3θ+φ)/2}·p̃ with p̃(θ,β,C)=sin((3θ+φ)/2)+Σ_jρ_j sin(β_j+γ_j−(θ+φ)/2). *In particular p̃ is real for real θ,β.*

Proof. Let X=e^{iθ}D(β)C and A=(3θ+φ)/2. Then det X=e^{2iA}, adj X=det X·X^\*, tr X=Σρ_je^{i(A+b_j)} with b_j=β_j+γ_j−(θ+φ)/2. Hence det(1−X)=1−tr X+tr adj X−det X=e^{iA}[e^{−iA}−e^{iA}−Σρ_j(e^{ib_j}−e^{−ib_j})]. ∎

(A branch of φ is fixed; the other choice only changes the sign of p̃.) A pair (θ,β) of real points is called a *zero* if p̃=0, and a *critical zero* if also ∇_βp̃=0 (gradient on 𝕋²). θ is a *critical angle* if there is a critical zero (θ,β).

**Lemma 2.2.** Let (θ,β) be a zero, V=e^{iθ}D(β)C. If ∂_θp̃(θ,β)=0, then ∇_βp̃(θ,β)=0. If ∂_θp̃(θ,β)≠0, then 1 is a simple eigenvalue of V, and adj(1−V)=c·uu^\* with c≠0, where u is a unit vector spanning ker(1−V).

Proof. If λ_1=1,λ_2,λ_3 are the eigenvalues and u_i orthonormal eigenvectors of V, then ∂_θp=−i(1−λ_2)(1−λ_3), and adj(1−V)=Σ_i∏_{j≠i}(1−λ_j)u_iu_i^\*. If ∂_θp=0, a second eigenvalue is 1, so adj(1−V)=0 and dp=−tr(adj(1−V)dV)=0. Otherwise only the term i=1 is left. At a zero, dp and dp̃ differ by a nonzero factor. ∎

**Description of the critical zeros.** Put α_j=β_j+γ_j−(θ+φ)/2, σ=α_0+α_1+α_2 and δ=φ−γ_0−γ_1−γ_2. As Σβ_j≡0, we have σ+δ≡−(3θ+φ)/2 mod 2π and

 p̃=Σρ_j sinα_j − sin(σ+δ).

On 𝕋² the tangent vectors are the ξ with Σξ_j=0. So (θ,β) is a critical zero iff p̃=0 and ρ_jcosα_j=:κ does not depend on j. At a critical zero we put

 (2.1) s_j=ρ_j sinα_j, g=cos(σ+δ); then ρ_je^{iα_j}=κ+is_j, e_1(s)=sin(σ+δ), g²+e_1(s)²=1.

(e_1,e_2,e_3 are the elementary symmetric polynomials.) Moreover

 (2.2) ∂_θp̃=(3/2)(g−κ), and the Hessian of p̃ on 𝕋² is ξ↦−Σs_jξ_j² on {Σξ_j=0}, with determinant e_2(s) in the basis (1,−1,0),(0,1,−1).

We call a critical zero *nondegenerate* if e_2(s)≠0 and g≠κ. We call C *regular* if all its critical zeros are nondegenerate and if for every critical angle θ there is only one β∈𝕋² such that (θ,β) is a critical zero.

**Lemma 2.3.** A regular coin has only finitely many critical angles modulo 2π.

Proof. By (2.2) and the implicit function theorem the solutions of ∇_βp̃=0 near a critical zero (θ_1,β_1) form a curve β=β^c(θ), and d/dθ p̃(θ,β^c(θ))=∂_θp̃≠0 at θ_1. So critical zeros are isolated; they form a compact set. ∎

## 3. Analyticity of R at regular coins

Near C_0∈U(3) we write C=C_0e^{iH}; C∈U(3) corresponds to Hermitian H near 0, and all H∈Mat_3(C) near 0 give a complex neighbourhood. "Holomorphic in C" means holomorphic in H. A function on U(3) is real-analytic near C_0 iff it is the restriction of a holomorphic function of H. If G is holomorphic in H, then so is H↦G(H^\*)^\*. The function p is entire in (θ,β,H), and p̃ is holomorphic for (θ,β) complex and H small (branch of φ=−i log det C). Let N=adj(1−e^{iθ}D(β)C), so (1−e^{iθ}D(β)C)^{-1}=N/p.

**Lemma 3.1.** Let C_0∈U(3) and let θ_0∈R be not critical for C_0. Then there is a holomorphic matrix function M_+(θ,C) in a complex neighbourhood of (θ_0,C_0) with M_+(θ,C)=M(e^{iθ};C) for Im θ>0, C∈U(3).

Proof. Let Z={β∈𝕋²: p̃(θ_0,β,C_0)=0} and let 𝒳=∂_θp̃·∇_βp̃, taken at (θ_0,β,C_0); this is a smooth real vector field on 𝕋². On Z we have ∂_θp̃≠0 by Lemma 2.2, and ∂_θp̃·dp̃(𝒳)=(∂_θp̃)²|∇_βp̃|²>0. Let Ψ_s(β)=β+is𝒳(β)∈𝕋²_ℂ=(C/2πZ)². 

*Claim.* For small s_0>0, all β∈𝕋², s∈[0,s_0], |θ−θ_0|≤s_0 with Im θ≥0, C∈U(3) close to C_0, and s+Im θ>0 one has p̃(θ,Ψ_s(β),C)≠0. Indeed p̃ is real for real arguments, so integration along the segment from (Re θ,β) to (θ,Ψ_s(β)) gives

 Im p̃(θ,Ψ_s(β),C)=Im θ·c_1+s·c_2, c_1,c_2 continuous in (θ,s,β,C), c_1=∂_θp̃, c_2=dp̃(𝒳) at (θ_0,0,β,C_0).

Near Z the numbers c_1,c_2 have the same sign and are bounded away from 0 if s_0 is small; away from Z, |p̃| is bounded below by continuity.

The form (N/p)dβ_1∧dβ_2 is closed where p≠0. By Stokes' theorem on [0,s_0]×𝕋² and (1.1), M(e^{iθ};C)=(1/4π²)∫_{𝕋²}Ψ_{s_0}^\*((N/p)dβ_1∧dβ_2) for C∈U(3) near C_0, 0<Im θ, |θ−θ_0|<s_0. On the compact set Ψ_{s_0}(𝕋²) we have p(θ_0,·,C_0)≠0. So the right side is holomorphic in a complex neighbourhood of (θ_0,C_0). ∎

**Lemma 3.2.** Let C_0∈U(3) and let θ_1∈R be a critical angle with exactly one critical zero (θ_1,β*), and let this critical zero be nondegenerate. Then there are holomorphic functions ϑ(C) near C_0, real for C∈U(3), ϑ(C_0)=θ_1, and 𝒜(τ,C), ℬ(τ,C) (3×3 matrices) near (0,C_0), such that for C∈U(3) near C_0 and small τ with Im τ>0

 (3.1) M(e^{i(ϑ(C)+τ)};C)=𝒜(τ,C)+ℓ(τ)ℬ(τ,C), ℓ(τ)=log(−iτ), |arg(−iτ)|<π/2.

Moreover rank ℬ(0,C)≤1 for all C near C_0, and ℬ(0,C_0)=b·uu^\* with b≠0, |u|=1.

Proof. *Step 1: normal form.* By (2.2) the equation ∇_βp̃=0 has near (θ_1,β*,C_0) a unique solution β=β^c(θ,C), holomorphic, real for real θ and unitary C. Put v(θ,C)=p̃(θ,β^c(θ,C),C). Then v(θ_1,C_0)=0 and ∂_θv(θ_1,C_0)=∂_θp̃(θ_1,β*,C_0)≠0. So v=0 defines θ=ϑ(C), and v(ϑ(C)+τ,C)=τv_1(τ,C) with v_1(0,C_0)=∂_θp̃(θ_1,β*,C_0)=:v*≠0. By the Morse lemma with parameters there is a holomorphic map B(t;τ,C), t∈C², |t|<r_1, (τ,C) near (0,C_0), real for real t,τ and unitary C, biholomorphic and orientation preserving in t, with B(0;τ,C)=β^c(ϑ(C)+τ,C) and

 (3.2) p̃(ϑ(C)+τ,B(t;τ,C),C)=v_1(τ,C)(τ+q(t)), q(t)=ε_1t_1²+ε_2t_2², ε_1,ε_2∈{1,−1}.

(Direct proof: by Taylor's formula p̃−v=v_1·ξ^TKξ with ξ=β−β^c and K(ξ;τ,C) a holomorphic symmetric matrix. With K_0=K(0;0,C_0) the matrix L=K_0^{-1}K is close to 1 and L^TK_0=K_0L, so K=(L^{1/2})^TK_0L^{1/2} with the binomial series for L^{1/2}; then diagonalise K_0 by a real linear map.) 

*Step 2: deformation of 𝕋².* For 0≤s≤1 let T_st=((1+iε_1s)t_1,(1+iε_2s)t_2). For real t

 (3.3) q(T_st)=(1−s²)q(t)+2is|t|².

Let 𝒱⊂𝕋² be the image of {t∈R²: |t|<r_1} under B(·;0,C_0), let t(β) be the inverse chart on 𝒱, and let 𝒳_loc be the vector field on 𝒱 which is (ε_1t_1,ε_2t_2) in this chart; by (3.2), dp̃(𝒳_loc)=2v*|t|² at (θ_1,C_0). Write c(β)=∂_θp̃(θ_1,β,C_0); c(β*)=v*, and for small r_1 the function c has the sign of v* on 𝒱. Let 𝒳=χ_1𝒳_loc+(1−χ_1)c∇_βp̃(θ_1,β,C_0), where χ_1 is a smooth cut-off with χ_1=1 for |t|≤2r_1/3 and support in 𝒱. Let Z_1={p̃(θ_1,·,C_0)=0}. All zeros other than β* are noncritical, so by Lemma 2.2

 (3.4) c·dp̃(𝒳)>0 on Z_1∖{β*}, and c≠0 on Z_1.

Let χ be a smooth cut-off with χ=1 for |t|≤r_1/3 and support in {|t|<2r_1/3}, and (in the coordinates β_1,β_2)

 Ψ_s(β;τ,C)=(1−χ(β))(β+is𝒳(β))+χ(β)B(T_st(β);τ,C).

This is smooth in (s,β), holomorphic in (τ,C), Ψ_0(β;0,C_0)=β, and ∂_sΨ_s(β;0,C_0)|\_{s=0}=i𝒳(β).

*Claim.* For small s_0,τ_0>0, C∈U(3) close to C_0, 0<|τ|<τ_0, Im τ>0 and all β∈𝕋²:  
 (A) p̃(ϑ(C)+τ,Ψ_0(β;Re τ+ik Im τ,C),C)≠0 for 0≤k≤1; (B) p̃(ϑ(C)+τ,Ψ_s(β;τ,C),C)≠0 for 0≤s≤s_0.  
Moreover (B) remains true for s=s_0, (τ,C)=(0,C_0) and |t(β)|≥r_1/3 (or β∉𝒱). [Added: First r_1 is fixed, then s_0, then τ_0 and the neighbourhood of C_0.]

Proof of the claim. For |t(β)|≤r_1/3, (B) follows from (3.2) and (3.3), since Im(τ+q(T_st))=Im τ+2s|t|²>0. In the remaining cases consider p̃(ϑ(C)+Re τ+iλ_1,Ψ_s(β;Re τ+iλ_2,C),C) for small real λ_1,λ_2,s. It is real for λ_1=λ_2=s=0, so its imaginary part is λ_1c_1+λ_2c_2+sc_3 with continuous c_i, which at λ_1=λ_2=s=Re τ=0, C=C_0 are

 c_1=c(β), c_2=χ(β)·dp̃(∂_τB(t(β);0,C_0)), c_3=dp̃(𝒳)(β).

Differentiating (3.2) with respect to τ gives c+dp̃(∂_τB)=v*+∂_τv_1(0,C_0)q(t), which is v* on Z_1∩𝒱. So on Z_1 we have c_1+c_2=(1−χ)c+χv*, and c_1 and c_1+c_2 have the same sign as c. In (A), λ_1=Im τ, λ_2=kIm τ, s=0, and λ_1c_1+λ_2c_2=Im τ[(1−k)c_1+k(c_1+c_2)]≠0 near Z_1. In (B), λ_1=λ_2=Im τ, and Im τ(c_1+c_2)+sc_3≠0 for β near Z_1 with |t(β)|≥r_1/3 or β∉𝒱, by (3.4). Away from Z_1, |p̃| is bounded below. ∎(Claim)

Now let C∈U(3) be close to C_0, 0<|τ|<τ_0, Im τ>0. The real maps β↦(1−k)β+kΨ_0(β;Re τ,C), 0≤k≤1, stay in 𝕋², where p≠0 because Im(ϑ(C)+τ)>0. Together with (A) and (B) this gives a homotopy from 𝕋² to Ψ_{s_0}(·;τ,C) in {p≠0}, and by Stokes' theorem

 M(e^{i(ϑ(C)+τ)};C)=(1/4π²)∫_{𝕋²}Ψ_{s_0}(·;τ,C)^\*((N/p)dβ_1∧dβ_2).

*Step 3: evaluation.* The part of the integral over the complement of 𝒱'={|t(β)|<r_1/3} is holomorphic in (τ,C) near (0,C_0) by the last sentence of the claim. [Added: The Jacobian determinant of β↦Ψ_{s_0}(β;τ,C) is also holomorphic in (τ,C).] On 𝒱' we use the variable t. Put r=r_1/3, and h(t;τ,C)=(N·det∂_tB)/(ϖv_1), where p=ϖp̃, evaluated at θ=ϑ(C)+τ, β=B(t;τ,C); h is holomorphic. The contribution of 𝒱' is (det T_{s_0}/4π²)∫_{|t|<r}h(T_{s_0}t;τ,C)/(τ+q(T_{s_0}t))dt. In polar coordinates t=ϱe we have q(T_{s_0}t)=ϱ²Q(e), Im Q(e)=2s_0. The even part in ϱ of h(ϱT_{s_0}e;τ,C) is H(ϱ²,e;τ,C) with H(x,e;τ,C) holomorphic in (x,τ,C); the odd parts for e and −e cancel. So the contribution is

 (det T_{s_0}/8π²)∫_{|e|=1}de∫_0^{r²}H(x,e;τ,C)/(τ+xQ(e))dx.

With x*=−τ/Q(e) write H(x)=H(x*)+(x−x*)K(x), K holomorphic. As (x−x*)/(τ+xQ)=1/Q, the inner integral is a holomorphic function of (τ,C) plus H(x*)Q^{-1}[log(−i(τ+r²Q))−log(−iτ)], and log(−i(τ+r²Q)) is holomorphic near τ=0 since Re(−iQ)>0. This proves (3.1) with

 ℬ(τ,C)=−(det T_{s_0}/8π²)∫_{|e|=1}H(−τ/Q(e),e;τ,C)Q(e)^{-1}de.

At τ=0, H(0,e;0,C)=h(0;0,C). For e=(cos k,sin k), Q(e)=a_1cos²k+a_2sin²k with a_1,a_2 in the open upper half plane, and ∫_0^{2π}dk/Q=2π/(√a_1√a_2)≠0 (principal branches; analytic continuation from a_1,a_2>0). [Added: Both sides are holomorphic on the connected set of all (a_1,a_2) with arguments in (−1,π) and |arg a_1−arg a_2|<π, because there 0 is not on the segment [a_1,a_2]; they agree for a_1,a_2>0.] So ℬ(0,C) is a nonzero multiple of N=adj(1−e^{iϑ(C)}D(β)C) at β=β^c(ϑ(C),C), where the determinant p vanishes. Hence its rank is at most 1, and for C=C_0 it is b·uu^\*, b≠0, by Lemma 2.2. ∎

**Lemma 3.3.** R is real-analytic in a neighbourhood of every regular coin C_0.

Proof. Let θ_1<…<θ_n<θ_1+2π=:θ_{n+1} be the critical angles of C_0 (Lemma 2.3; if there is none, only the second type of integrals below occurs). Lemma 3.2 applies to each θ_i; let ϑ_i(C), 𝒜_i, ℬ_i be the corresponding functions, ϑ_{n+1}=ϑ_1+2π. For small τ_0>0 and C∈U(3) near C_0, (1.3) gives 2π(1+R(C))=Σ_iI_i(C)+Σ_iJ_i(C) with

 I_i=∫_{−τ_0}^{τ_0}K(ϑ_i(C)+τ,C)dτ, J_i=∫_{ϑ_i(C)+τ_0}^{ϑ_{i+1}(C)−τ_0}K(θ,C)dθ, K=(M_+^{-1})^\*M_+^{-1}.

*J_i.* By Lemma 3.1 and compactness, M_+(θ,C) is holomorphic in a complex neighbourhood of [θ_i+τ_0/2,θ_{i+1}−τ_0/2]×{C_0} (the local functions of Lemma 3.1 agree on overlaps, since they agree for Im θ>0, C∈U(3)). [Added: The neighbourhoods are taken as products of a disc around a real point and a ball ‖H‖<r. Then each nonempty overlap is convex and contains points with Im θ>0 and Hermitian H.] At real θ and C∈U(3) it is a limit of matrices with (1.2), so it is invertible there, and in a (smaller) complex neighbourhood. Then K(θ,H)=[M_+^{-1}(θ̄,H^\*)]^\*M_+^{-1}(θ,H) is a holomorphic extension of K. After an affine substitution to a fixed interval, J_i is holomorphic in H near 0.

*I_i.* We drop the index i. By (3.1) and continuity, M_+(ϑ(C)+τ,C)=𝒜(τ,C)+ℓ(τ)ℬ(τ,C) for real τ≠0, where ℓ(τ)=log|τ|−(iπ/2)sgn τ.

*Claim.* There are τ_0>0, k_0<∞ and a complex neighbourhood 𝒩 of C_0 such that 𝒜(τ,C)+ℓ(τ)ℬ(τ,C) is invertible with ‖(𝒜+ℓℬ)^{-1}‖≤k_0 for all real τ with 0<|τ|≤τ_0 and all C∈𝒩.

Write ℬ(τ,C)=𝔟(C)+τℬ_1(τ,C) with 𝔟(C)=ℬ(0,C) of rank ≤1, and 𝒜'=𝒜+τℓ(τ)ℬ_1. For 3×3 matrices the adjugate is quadratic and adj 𝔟=0, so, with the bilinear polarisation 𝒬 of adj,

 adj(𝒜'+ℓ𝔟)=adj 𝒜'+ℓ𝒬(𝒜',𝔟), det(𝒜'+ℓ𝔟)=det 𝒜'+ℓ tr(adj(𝒜')𝔟),  
 (𝒜+ℓℬ)^{-1}=[ℓ^{-1}adj 𝒜'+𝒬(𝒜',𝔟)]/[ℓ^{-1}det 𝒜'+tr(adj(𝒜')𝔟)].

As τ→0, C→C_0 we have 𝒜'→𝒜_0:=𝒜(0,C_0) and ℓ^{-1}→0, so the denominator tends to b·⟨u,adj(𝒜_0)u⟩=b·det(𝒜_0|\_{u^⊥}), where 𝒜_0|\_{u^⊥} is the compression of 𝒜_0 to the plane u^⊥. For a unit vector ξ⊥u and C=C_0, (1.2) gives

 1/2 ≤ Re⟨ξ,(𝒜(τ,C_0)+ℓ(τ)ℬ(τ,C_0))ξ⟩ = Re⟨ξ,𝒜(τ,C_0)ξ⟩+Re(τℓ(τ)⟨ξ,ℬ_1(τ,C_0)ξ⟩),

because ⟨ξ,𝔟(C_0)ξ⟩=b|⟨u,ξ⟩|²=0. For τ→0: Re⟨ξ,𝒜_0ξ⟩≥1/2. So the compression is injective, its determinant is not 0, and the claim follows.

We may take 𝒩 invariant under H↦H^\*. For fixed τ, K(ϑ(C)+τ,C) has the holomorphic extension [(𝒜+ℓℬ)^{-1}(τ,H^\*)]^\*(𝒜+ℓℬ)^{-1}(τ,H), bounded by k_0² and continuous in τ≠0. Hence I_i is holomorphic in H (Morera and Fubini). ∎

**Lemma 3.4.** If C_♯∈U(3) has only finitely many critical angles, then R is continuous at C_♯.

Proof. Let C_n→C_♯ in U(3). For every noncritical θ, M_+(θ,C_n)→M_+(θ,C_♯) by Lemma 3.1, so K(θ,C_n)→K(θ,C_♯) for almost all θ. As ‖K‖≤4, (1.3) and dominated convergence give R(C_n)→R(C_♯). ∎

## 4. Which coins are regular

**4.1 Coordinates.** Let 𝒟 be the 4-dimensional affine space of real 3×3 matrices with all row and column sums equal to 1. The formula

 (4.1) B_ij=1/3+x_{−i−j}+y_{j−i} (indices mod 3), x,y∈V,

defines an affine map V×V→𝒟. The numbers x_j,y_b are recovered from B by the formulas of Section 0 (for instance B_jj=1/3+x_j+y_0, so S=1+3y_0, and Σ_iB_{i,i+b}=1+3y_b). So the map is injective, hence bijective, and (4.1) holds for B=(|C_ij|²) with the x,y of Section 0. Note

 (4.2) η:=B_01−B_10=y_1−y_2, 1−S=−3y_0.

**Lemma 4.1.** For C∈U(3), with ρ_j=|C_jj|, δ as in Section 2: η²=(1−S)²−4e_2(ρ_0²,ρ_1²,ρ_2²)+8ρ_0ρ_1ρ_2cosδ.

Proof. From C^{-1}=C^\*, C_00C_11−C_01C_10=det C·conj(C_22), so B_01B_10=|C_00C_11−e^{iφ}conj(C_22)|²=ρ_0²ρ_1²+ρ_2²−2ρ_0ρ_1ρ_2cosδ. The row and column sums give B_01+B_10=1−ρ_0²−ρ_1²+ρ_2². Insert this in η²=(B_01+B_10)²−4B_01B_10. ∎

**Lemma 4.2.** For every v∈V there is exactly one real μ=μ(v) such that some s∈R³ satisfies s_j²=v_j+μ (j=0,1,2) and e_2(s)=0. One has 3μ(v)=e_1(s)². μ is continuous, μ(kv)=kμ(v) for k≥0, and μ(v)>0 for v≠0.

Proof. Since Σs_j²=e_1(s)²−2e_2(s), always 3μ=e_1(s)². For v=0 all s_j² are equal, and e_2(s)=0 forces s=0, μ=0. Let v≠0, v_a≤v_b≤v_c, so v_a<0, v_a<v_c, and let X_j=√(v_j+μ), μ≥−v_a. If e_2(s)=0 and at least two s_j≠0, then all s_j≠0, not all signs are equal, and if s_i is the one with the different sign, X_i=X_jX_k/(X_j+X_k)<X_j,X_k. So i=a, and the condition is X_a/X_b+X_a/X_c=1; if two of the s_j vanish, then X_a=X_b=0. If v_a<v_b, then X_a/X_b+X_a/X_c increases strictly from 0 to 2 for μ from −v_a to ∞, so there is exactly one solution. If v_a=v_b, then the sum is >1 for μ>−v_a, and the only solution is μ=−v_a. In both cases X_a/X_c≤1/2, that is 0<−v_a≤μ≤(v_c−4v_a)/3. So μ is positive and locally bounded; its graph is closed; hence μ is continuous. Homogeneity is clear. ∎

**Proposition 4.3.** Let C∈U(3) have nonzero diagonal entries and satisfy (G2), (G3), (G4). Then C is regular.

Proof. We use (2.1).

*Step 1.* At a critical zero

 (4.3) η²=(g−κ)²[(g−κ)(g+3κ)+4e_2(s)].

Indeed ρ_j²=κ²+s_j², e_1(s)²=1−g²; writing e_j=e_j(s) we get 1−S=g²−3κ²+2e_2, e_2(ρ²)=3κ⁴+2κ²(e_1²−2e_2)+e_2²−2e_1e_3, and, since ρ_0ρ_1ρ_2e^{iσ}=∏(κ+is_j), ρ_0ρ_1ρ_2cosδ=Re[(g+ie_1)∏(κ−is_j)]=gκ³−gκe_2+κ²e_1²−e_1e_3. With Lemma 4.1, η²=(g²−3κ²+2e_2)²−12κ⁴+16κ²e_2−4e_2²+8gκ³−8gκe_2, which is the right side of (4.3).

*Step 2: g≠κ.* If g=κ, then η=0 and y_1=y_2, against (G3).

*Step 3: e_2(s)≠0.* Suppose e_2(s)=0. Then x_j=ρ_j²−S/3=s_j²−e_1(s)²/3, so 3μ(x)=e_1(s)². Next, η²=(g−κ)³(g+3κ) and g≠κ, so the polynomial X²−(g−κ)X−κ(g−κ) has the discriminant (g−κ)(g+3κ)=η²/(g−κ)²≥0. Let r_1,r_2 be its roots, numbered such that r_1−r_2=η/(g−κ), and r_0=κ. Then e_1(r)=g, e_2(r)=κ(g−κ)−κ(g−κ)=0, r_1²−r_2²=η=y_1−y_2, r_0²−g²/3=(3κ²−g²)/3=(S−1)/3=y_0. As Σ(r_b²−g²/3)=0=Σy_b, we get y_b=r_b²−g²/3 for all b, so 3μ(y)=g². Hence Φ(x,y)=e_1(s)²+g²=1, against (G4).

*Step 4: one critical zero for each critical angle.* Let (θ,β),(θ,β') be critical zeros, with α,κ,s and α',κ',s'. The numbers σ+δ≡−(3θ+φ)/2, g and e_1(s)=sin(σ+δ)=:e are the same for both. Comparing ρ_j² and ρ_0ρ_1ρ_2e^{iσ}=∏(κ+is_j) we get

 (4.4) s_j²−s_j'²=κ'²−κ²=:D, e_1(s)=e_1(s')=e, κ³−κe_2(s)=κ'³−κ'e_2(s'), κ²e−e_3(s)=κ'²e−e_3(s').

*Case D≠0.* Let m_j=s_j+s_j'. Then m_j≠0, s_j−s_j'=D/m_j, ΣD/m_j=0, so e_2(m)=0, and e_1(m)=2e. From s_j=(m_j+D/m_j)/2, s_j'=(m_j−D/m_j)/2,

 e_3(s)−e_3(s')=¼[DΣ_i m_jm_k/m_i+D³/e_3(m)] ({i,j,k}={0,1,2}), Σ_i m_jm_k/m_i=(e_2(m)²−2e_1(m)e_3(m))/e_3(m)=−4e.

So e_3(s)−e_3(s')=−De+D³/(4e_3(m)), while (4.4) says e_3(s)−e_3(s')=−De. This contradicts D≠0.

*Case D=0.* Then κ'=±κ, s_j'=±s_j, and e_3(s')=e_3(s) by (4.4). Let J be the set of j with s_j'=−s_j≠0. From e_1(s)=e_1(s'), Σ_{j∈J}s_j=0. |J|=1 is impossible. If J={i,j}, then s_i=−s_j, so ρ_i=ρ_j and x_i=x_j, against (G2). If |J|=3, then e_3(s')=−e_3(s)≠e_3(s). So J is empty and s'=s. If κ'=κ, then α'=α because ρ_j≠0, and β'=β as claimed. If κ'=−κ≠0, the third equation in (4.4) gives e_2(s)=κ². Then (4.3) reads η²=(g−κ)²(g+κ)², and 1−S=g²−3κ²+2κ²=g²−κ². So η²=(1−S)², that is y_1−y_2=±3y_0 by (4.2); with y_0+y_1+y_2=0 this means y_0=y_1 or y_0=y_2, against (G3). ∎

## 5. The chambers

For B∈𝒟 with nonnegative entries let L_j=√(B_0jB_1j) and

 f(B)=4L_0²L_1²−(L_2²−L_0²−L_1²)²=(L_0+L_1+L_2)(L_0+L_1−L_2)(L_0−L_1+L_2)(−L_0+L_1+L_2),

a polynomial in B; put 𝒟°={B∈𝒟: all B_ij>0, f(B)>0}. Since at most one of the last three factors can be ≤0 (the sum of any two of them is positive), f(B)>0 means that L_0,L_1,L_2 satisfy the strict triangle inequalities.

**Lemma 5.1.** (a) For C∈U(3), C satisfies (G1) iff (|C_ij|²)∈𝒟°. (b) For every B∈𝒟° there are two matrices N_±(B)∈U(3), depending continuously on B∈𝒟°, with |N_±(B)\_ij|²=B_ij, such that every C∈U(3) with |C_ij|²=B_ij has the form E_1N_+(B)E_2 or E_1N_−(B)E_2 with diagonal unitary E_1,E_2. (c) In the coordinates (4.1)

 f=1/27−(1/3)(|x|²+|y|²)+4(x_0x_1x_2+y_0y_1y_2)−¼(|x|²−|y|²)².

Proof. The numbers z_j=C_0j·conj(C_1j) have sum 0 and |z_j|=L_j, so f=4(Im z_0 conj(z_1))² (Heron). This gives (a). (b) Multiplying rows and columns by phases we can make the first row and the first column of C positive. Then C_1j=√B_1j·e^{iψ_j}, ψ_0=0, and L_0+L_1e^{−iψ_1}+L_2e^{−iψ_2}=0. This is a nondegenerate triangle with given sides; there are exactly two solutions, complex conjugate to each other, depending continuously on B. The third row is the unit vector orthogonal to the first two rows whose first entry is positive (this entry has the modulus √B_20≠0); it is continuous in B, and |C_2j|²=1−B_0j−B_1j=B_2j. Conversely these formulas define a unitary matrix for each B∈𝒟°. (c) is a direct expansion with (4.1). ∎

**Lemma 5.2 (star shape).** Let (x,y)≠0 in V×V, and let B(t) belong to (tx,ty). Then {t>0: B(t)∈𝒟°} is an interval (0,r(x,y)), 0<r<∞.

Proof. B(t) has entries 1/3+tb_ij with Σ_jb_ij=0, b≠0. The set of t>0 with all entries positive is an interval (0,t_1), t_1<∞. f(B(0))=1/27>0. Let t_0∈(0,t_1) be a zero of f(B(t)); then one of the triangle equalities holds, say L_0=L_1+L_2. With u=1/t and l_j(u)=L_j/t=√((u/3+b_0j)(u/3+b_1j)) write u/3+b_0j=l_je^{k_j}, u/3+b_1j=l_je^{−k_j}, k_j∈R. Then dl_j/du=(1/3)cosh k_j. The two rows have the same sum u, so Σ_jl_j sinh k_j=0, and with l_0=l_1+l_2

 sinh k_0=−(l_1sinh k_1+l_2sinh k_2)/(l_1+l_2), so |k_0|≤max(|k_1|,|k_2|) and cosh k_0<cosh k_1+cosh k_2.

So d/du(l_1+l_2−l_0)>0 at u=1/t_0: as t increases through t_0, f(B(t)) changes from positive to negative. This holds at every zero of f in (0,t_1), so there is at most one, and f>0 before it and f<0 after it. ∎

By a *sector* we mean a connected component of the set {(x,y)∈V×V: (G2),(G3)}, i.e. the product of an open chamber {x_a<x_b<x_c} and an open chamber {y_a'<y_b'<y_c'}. It is an open convex cone.

**Lemma 5.3.** If (x,y) lies in a sector and Φ(x,y)=1, then the corresponding B lies in 𝒟°.

Proof. Choose s,r∈R³ with s_j²=x_j+μ(x), e_2(s)=0, r_b²=y_b+μ(y), e_2(r)=0. Put e=e_1(s), g=e_1(r). Then e²+g²=3μ(x)+3μ(y)=1, and (4.1) becomes B_ij=s_{−i−j}²+r_{j−i}², because μ(x)+μ(y)=1/3. If s_a=0 for some a, then e_2(s)=0 implies that a second s_j vanishes, and two of the x_j are equal; this is excluded. So all s_j≠0, similarly all r_b≠0, and B_ij>0. From e_2(s)=0 we get 0<e_2(s_0²,s_1²,s_2²)=−2e·e_3(s), so e·e_3(s)<0, and similarly g·e_3(r)<0. Now insert x_j=s_j²−e²/3, y_b=r_b²−g²/3 in Lemma 5.1(c). With h=e_3(s), k=e_3(r) one has

 −|x|²/2=−2eh−e⁴/3, x_0x_1x_2=h²+(2/3)e³h+(2/27)e⁶ (and the same for y with g,k),

and, using e²+g²=1, the result is f=4(gh+ek)². Since eg(gh+ek)=g²(eh)+e²(gk)<0, f>0. ∎

(Remark: the matrix C_ij=r_{j−i}+i·s_{−i−j} is unitary in this situation, and |C_ij|²=B_ij. So this part of the wall is given by explicit coins.)

**Lemma 5.4.** 𝒢 is open and U(3)∖𝒢 is a null set.

Proof. The conditions are open, because Φ is continuous. Let s=r=(3,6,−2)/(7√2); then e_2(s)=0, e_1(s)²=1/2, and the s_j² are different. The point x_j=s_j²−1/6, y_b=r_b²−1/6 lies in a sector and has Φ=1. By Lemma 5.3 and Lemma 5.1(b) there is a coin with these coordinates, and it satisfies (G1), (G2), (G3). So the real-analytic functions |C_ij|², Im(C_00C_11conj(C_01C_10)), x_i−x_j, y_i−y_j (i≠j) on the connected manifold U(3) are not identically 0, and by 1.3 the set where (G1), (G2) or (G3) fails is null. The map Λ:U(3)→V×V≅R⁴, C↦(x,y), is real-analytic and by Lemma 5.1(b) its image contains the nonempty open set 𝒟°. By Sard's theorem Λ has rank 4 at some point. The set where the rank is <4 is the zero set of the real-analytic function det(dΛ dΛ^T) (invariant metric on U(3)), so it is null by 1.3; on its complement Λ is a submersion, and there preimages of null sets are null sets. Finally {Φ=1} is a null set in V×V, since Φ is homogeneous of degree 1 and positive away from 0, so that {Φ=1} meets every ray from 0 in exactly one point. ∎

**Lemma 5.5.** Let C_0∈𝒢 and let 𝒢' be the connected component of 𝒢 containing C_0. Then the closure of 𝒢' in U(3) contains a matrix C_\*=E_1ΠC♭Π^{-1}E_2 with diagonal unitary E_1,E_2 and a permutation matrix Π.

Proof. Let (x,y) be the coordinates of C_0, 𝒦 their sector, x_a the smallest x_j, and let x\*∈V have the entry −2/9 at the position a and 1/9 at the two other positions. The vector s with the entry −1/3 at a and 2/3 at the other positions has e_2(s)=0 and s_j²=x\*\_j+1/3; so μ(x\*)=1/3 and Φ(x\*,0)=1. For 0≤k≤1 let

 W(k)=Φ(X_k)^{-1}X_k, X_k=((1−k)x+kx*,(1−k)y).

For k<1, X_k∈𝒦, since x* is in the closure of the chamber of x. So W is continuous on [0,1], W(0)=Φ(x,y)^{-1}(x,y), W(1)=(x*,0), Φ(W(k))=1, and W(k)∈𝒦 for k<1; by Lemma 5.3 the matrices of W(k), k<1, are in 𝒟°. Let Φ_0=Φ(x,y)≠1 and ε_0=sgn(Φ_0−1). As 𝒟° is open, there is a continuous function ε:[0,1)→(0,1) with ε(k)→0 for k→1, such that (1+ε_0ε(k))W(k) belongs to 𝒟° for all k<1 (for ε_0=−1 this is automatic by Lemma 5.2). [Added: An explicit choice: let d(k)>0 be the distance in V×V from W(k) to the complement of 𝒟°, and put ε(k)=½·min{1, 1−k, d(k)/|W(k)|}.] Now we go

 first from (x,y)=Φ_0W(0) along the ray to (1+ε_0ε(0))W(0), then along k↦(1+ε_0ε(k))W(k), 0≤k<1.

The first part stays in 𝒟°, because by Lemma 5.2 the points of the ray in 𝒟° form an interval (0,r), which contains Φ_0 and 1. Along the whole path we are in 𝒦, and Φ≠1 (always on the same side of 1). So this is a path in 𝒟° along which (G2)–(G4) hold, and it converges to the matrix B* of (x*,0). By Lemma 5.1(b) it lifts to a path E_1'N_±(·)E_2' in 𝒢 starting at C_0. By compactness of U(3) there are points C(k_n), k_n→1, of the lifted path with a limit C_\*, and |(C_\*)\_ij|²=B*\_ij.

For a=2, B*=(1/9)[[4,1,4],[1,4,4],[4,4,1]]=(|C♭_ij|²). The other two cases arise from this one by simultaneous permutation of rows and columns, since for y=0 the index −i−j in (4.1) is i if i=j and the third index if i≠j. So let a=2 without loss of generality. After multiplying rows and columns by phases, C_\* has the same first row and first column as C♭. The three numbers z_j=(C_\*)\_0jconj((C_\*)\_1j) have sum 0 and moduli 2/9,2/9,4/9, so z_1=z_0, z_2=−2z_0; since z_0=−2/9, this gives (C_\*)\_11=−2/3, (C_\*)\_12=2/3. For the rows 0 and 2 the moduli are 4/9,2/9,2/9, z_0=−4/9, so z_1=z_2=2/9, (C_\*)\_21=2/3, (C_\*)\_22=1/3. So C_\*=C♭ up to the phases. ∎

## 6. The coin C♭

C♭=2nn^T−1 with n=(1,1,2)/√6; it is real, symmetric and unitary, det C♭=1.

**6.1 Critical angles.** Here φ=0, ρ=(2/3,2/3,1/3), γ=(π,π,0), δ≡0. At a critical zero cosα_0=cosα_1=½cosα_2, and with σ=α_0+α_1+α_2 we have ⅔(sinα_0+sinα_1)+⅓sinα_2=sinσ, e^{3iθ}=e^{−2iσ}. If α_1=−α_0, then ⅓sinα_2=sinα_2, so sinσ=0 and e^{3iθ}=1. If α_1=α_0, put c=cos²α_0; expanding sin(2α_0+α_2) with cosα_2=2cosα_0 we get 2sinα_0(1−3c)=sinα_2(3c−2), and after squaring

 4(1−c)(1−3c)²=(1−4c)(2−3c)², i.e. 3c²=0.

So cosα_0=cosα_2=0, 2σ≡π and e^{3iθ}=−1. Hence C♭ has only finitely many critical angles. The same is true for every C_\*=E_1ΠC♭Π^{-1}E_2, because by 1.2(a),(b) its function p arises from that of C♭ by a translation in (θ,β) and a permutation of the β_j. By Lemma 3.4, R is continuous at C♭ and at every such C_\*.

**6.2 The matrix M.** Let |z|<1, ζ_j=ze^{iβ_j}, h_j=(1−ζ_j)/(1+ζ_j), h=diag(h_0,h_1,h_2), H=n^Thn=(h_0+h_1+4h_2)/6, and let ⟨·⟩ be the mean over 𝕋². Then Re h_j>0, Re H>0, ⟨h_j⟩=1, ⟨H⟩=1. The Sherman–Morrison formula gives, with E=zD(β)=(1−h)(1+h)^{-1},

 (1−EC♭)^{-1}=(1+E−2Enn^T)^{-1}=½(1+h)+(1/(2H))(1−h)nn^T(1+h), so M=1+½⟨H^{-1}(1−h)nn^T(1+h)⟩.

Put F=⟨1/H⟩, A_j=⟨h_j/H⟩, A_jj=⟨h_j²/H⟩, and use the orthonormal basis v=(1,−1,0)/√2, n, ν=(1,1,−1)/√3. Here v^Thn=(h_0−h_1)/√12 and ν^Thn=√2(H−h_2). Therefore

 M_nn=1+½⟨(1−H²)/H⟩=½(1+F), M_νν=1−⟨(H−h_2)²/H⟩=2−A_22, M_nν=−M_νn=(1−A_2)/√2,  
 M_vv=1−(1/24)⟨(h_0−h_1)²/H⟩=½−A_00/6+(2/3)A_22,

and the other entries vanish by the symmetry β_0↔β_1. (For M_vv use (h_0−h_1)²=2h_0²+2h_1²−(6H−4h_2)².) Since Re H>0, log H is a smooth function on 𝕋², so ⟨(∂_{β_0}−∂_{β_2})log H⟩=0; with ∂h_j/∂β_j=−(i/2)(1−h_j²) this reads F−A_00=4(F−A_22). Hence M_vv=½(1+F).

**6.3 Reduction to one variable.** F, A_2, A_22 are functions of w=z³. Let ω=(1−w)/(1+w) (so Re ω>0), ζ=ζ_2, h=h_2 (from now on a scalar), and q=w/ζ=ζ_0ζ_1. From h_0+h_1=2(1−q)/(1+q+ζ_0+ζ_1) we get

 1/H=(3/(2h))[1−((1−q)/(2h))/(K+ζ_0+q/ζ_0)], K=1+q+(1−q)/(2h).

For |w|<|ζ|<1 let W(ω,ζ)=((1−q)/(2h))·(mean of 1/(K+ζ_0+q/ζ_0) over |ζ_0|=√|q|). On this circle |ζ_0|=|ζ_1|<1, so Re H>0 and the denominator does not vanish; W is holomorphic. The quadratic polynomial ζ_0²+Kζ_0+q has no zero with |ζ_0|=√|q|, and the product of its zeros is q; so the residue theorem gives W²=((1−q)/(2h))²/(K²−4q), and an elementary computation

 W²=(ω−h)/(ω+3h−4h³).

Here ω−h≠0 because q≠1. So Y:=(ω−h)/W is holomorphic and without zeros for |w|<|ζ|<1, and Y²=𝒴:=(ω−h)(ω+3h−4h³). By Cauchy's theorem and dζ/ζ=−2dh/(1−h²)

 ⟨h_2^k/H⟩=(1/2πi)∮(3/2)h^{k−1}(1−W)dζ/ζ, k=0,1,2, over |ζ|=r with any r∈(|w|,1).

For fixed ζ, ∂_ωW=2h(1−h²)(ω−h)Y^{−3}. Hence

 (6.1) (d/dω)⟨h_2^k/H⟩=6I_k, I_k=(1/2πi)∮h^k(ω−h)Y^{−3}dh.

An identity ∂_h[qY^{−3}]=TY^{−5} (or ∂_h[qY^{−1}]=TY^{−3}) means the polynomial identity T=q'𝒴−(3/2)q𝒴_h (or T=q'𝒴−½q𝒴_h). In this way one checks the following three identities (partial derivatives in the independent variables h, ω):

 (E1) h²(ω−h)Y^{−3}=∂_h[(h−ω)(2h+ω)/(6(1−ω²)Y)],  
 (E2) ∂_ω[(ω²−h²)Y^{−3}]+(2/3)(ω−h)Y^{−3}=∂_h[q_1Y^{−3}],  
 (E3) 6∂_ω[ω(1−ω²)(ω−h)Y^{−3}]+8ω(ω²−h²)Y^{−3}=∂_h[q_2Y^{−3}],

 q_1=(h−ω)(2h²−ωh−1)(8h³−ω²h−5h−ω³−ω)/(3(1−ω²)²),  
 q_2=2(h−ω)(32h⁵−16ωh⁴−4ω²h³−36h³−6ω³h²+10ωh²+3ω⁴h+4ω²h+9h+4ω³)/(3(1−ω²)).

(Derivatives with respect to ω: ∂_ω[AY^{−3}]=(A_ω𝒴−(3/2)A𝒴_ω)Y^{−5}.) At w=0 all h_j are 1, so F=A_2=A_22=1 there. For w≠0 we integrate over the closed contour. For w→0, q→0 and W→1/(1+2h).

* (E1) gives I_2=0. By (6.1) A_22 is constant, A_22=1, M_νν=1.
* Let J=(1/2πi)∮(ω²−h²)Y^{−3}dh=ωI_0+I_1. By (E2) and (6.1), dJ/dω+F'/9=0. At w=0 (ω=1, Y=(1−h)(1+2h), contour around h=1) J is the residue of (1+h)(1−h)^{−2}(1+2h)^{−3} at h=1, i.e. −1/9. So F=−9J.
* (E3) and (6.1) give (ω(1−ω²)F')'=−8ωJ=(8/9)ωF. In the variable s=1−ω²=4w/(1+w)² this is s(1−s)F_ss+(1−2s)F_s−(2/9)F=0, the hypergeometric equation with parameters 1/3, 2/3; 1. As F is holomorphic at w=0 with the value 1, F=₂F₁(1/3,2/3;1;s).
* Let Γ=A_2−1. Then Γ=0 at w=0 and dΓ/dω=6I_1=6J−ωF'=−(2/3)F−ωF'.

**Result of 6.2–6.3.** For |w|<1, w=z³, with ω=(1−w)/(1+w), in the orthonormal basis (v;n,ν)

 (6.2) M=m ⊕ [[m, −Γ/√2],[Γ/√2, 1]], m=½(1+F), F=₂F₁(1/3,2/3;1;4w/(1+w)²), dΓ/dω=−(2/3)F−ω dF/dω, Γ|\_{w=0}=0.

**6.4 Taylor coefficients.** Let F=ΣF_lw^l, m=1+Σ_{l≥1}β_lw^l (so β_l=F_l/2), Γ=Σ_{l≥1}γ_lw^l. With 𝖣=w d/dw the two differential equations become

 (1+w)²(1−w)𝖣²F−2w(1+w)𝖣F=(8/9)w(1−w)F, (1+w)²𝖣Γ=(4/3)wF−(1−w²)𝖣F,

that is, for l≥1 (F_0=1, γ_0=0, coefficients with negative index are 0)

 (6.3) l²F_l=−[(l−1)²−2(l−1)−8/9]F_{l−1}+[(l−2)²+2(l−2)−8/9]F_{l−2}+(l−3)²F_{l−3},  
   lγ_l=(4/3)F_{l−1}−lF_l+(l−2)F_{l−2}−2(l−1)γ_{l−1}−(l−2)γ_{l−2}.

The first values are β=4/9, 8/81, 748/6561 and γ=4/9, −4/81, 484/6561.

**Lemma 6.1.** 0≤β_l≤√3/(πl) and |γ_l|≤3/(πl) for l≥1. Moreover F and Γ belong to the Hardy space H².

Proof. F is holomorphic in s∈C∖[1,∞), with a logarithmic singularity at s=1 (w=1) and |F|=O(|s|^{−1/3}) at ∞ (w=−1), and it is continuous up to both sides of the cut elsewhere. So F∈H². Integrating (6.2) from ω=1, Γ=1−ωF−(1/3)∫_ω^1F dω; hence |Γ|=O(1+|ω|^{1/3})=O(|1+w|^{−1/3}), and Γ∈H².

Let w=e^{iφ}, 0<φ<π, T=tan(φ/2). Then ω=−iT, s=1+T²+i0. In Euler's integral

 F=(√3/(2π))∫_0^1t^{−1/3}(1−t)^{−2/3}(1−st)^{−1/3}dt

only t>1/(1+T²) contributes to the imaginary part, with the phase e^{iπ/3} of (1−st)^{−1/3}. The substitution t=1/(1+T²x) gives

 Im F=(3/(4π))∫_0^1x^{−2/3}(1−x)^{−1/3}(1+T²x)^{−2/3}dx=(3/(4π))∫_0^1t^{−1/3}(1−t)^{−2/3}(1+T²t)^{−1/3}dt=:P(T);

the second equality is the symmetry of ₂F₁(1/3,2/3;1;−T²) in the first two parameters. So P>0 is decreasing in T, and P(0)=(3/(4π))·(2π/√3)=√3/2. As the F_l are real, F_l=(2/π)∫_0^πP(tan(φ/2)) sin(lφ)dφ. For a positive decreasing function the integrals over the intervals between consecutive zeros of sin lφ alternate in sign and decrease in modulus; so 0≤F_l≤(2/π)·P(0)·(2/l)=2√3/(πl).

On the same arc (6.2) gives dΓ/dT=i((2/3)F+T dF/dT), so d(Re Γ)/dT=−((2/3)P+TP')=−(1/(2π))∫_0^1t^{−1/3}(1−t)^{−2/3}(1+T²t)^{−4/3}dt<0. Thus Re Γ is monotone in φ∈(0,π) and its total variation is

 (1/(2π))∫_0^∞∫_0^1t^{−1/3}(1−t)^{−2/3}(1+T²t)^{−4/3}dt dT=(1/(4π))B(1/2,5/6)B(1/6,1/3)=(1/(4π))Γ_E(5/6)Γ_E(1/6)·3=3/2

(Γ_E is Euler's function). Finally γ_l=(2/π)∫_0^πRe Γ cos(lφ)dφ=−(2/(πl))∫_0^πsin(lφ) d(Re Γ), so |γ_l|≤(2/(πl))(3/2). ∎

**6.5 The eigenvalues of R(C♭).** By (6.2) R:=R(C♭) maps the line Cv into itself and the plane spanned by n,ν into itself. Put R_ξξ=⟨ξ,Rξ⟩.

**Proposition 6.2.** R_νν < 1/5 < 11/50 < R_vv < 3/10 < 33/100 < R_nn. *Hence R(C♭) has three different eigenvalues*: R_vv is an eigenvalue, and the two eigenvalues on the plane satisfy λ_min≤R_νν<R_vv<R_nn≤λ_max.

Proof. Let ξ be a vector, u=M^{-1}ξ=Σ_{l≥0}u_lw^l (bounded by (1.2), u_0=ξ). By (1.3), R_ξξ=Σ_{l≥1}|u_l|². From (6.2), with Δ=m+Γ²/2,

 M^{-1}v=m^{-1}v, M^{-1}n=Δ^{-1}n−(Γ/Δ)ν/√2, M^{-1}ν=(Γ/Δ)n/√2+(m/Δ)ν,

 1/m=1−(4/9)w+(8/81)w²−(748/6561)w³+…, 1/Δ=1−(4/9)w+0·w²−(28/6561)w³+…,  
 Γ/Δ=(4/9)w−(20/81)w²+(628/6561)w³+…, m/Δ=1−(8/81)w²+(16/243)w³+….

*Lower bounds.* Taking the terms l=1,2,3 only, R_vv≥(4/9)²+(8/81)²+(748/6561)²>0.2202 and R_nn≥Σ_{l=1}^3([1/Δ]\_l²+½[Γ/Δ]\_l²)>0.3313.

*Upper bounds.* Let ϱ=M+M^\*−1, which is ≥0 on the circle by (1.2). By (1.2), (1.3) and ϱM^{-1}ξ=ξ+(M^\*−1)u we get for every vector polynomial ψ(w)

 |ξ|²−R_ξξ=∫⟨u,ϱu⟩≥2Re∫⟨ψ,ϱu⟩−∫⟨ψ,ϱψ⟩=2Re⟨ψ_0,ξ⟩+2ReΣ_{l≥1}⟨V_l,u_l⟩−∫⟨ψ,ϱψ⟩,

where V=(M−1)ψ=Σ_{l≥1}V_lw^l; the integrals exist and Parseval's formula holds because M∈H². Let Λ=Σ_{l=1}^3|u_l|², X=(Σ_{l>3}|u_l|²)^{1/2}, ε≥(Σ_{l>3}|V_l|²)^{1/2}. The Cauchy–Schwarz inequality gives X²≤2εX+κ_0 with

 κ_0=|ξ|²−Λ−2Re⟨ψ_0,ξ⟩−2ReΣ_{l=1}^3⟨V_l,u_l⟩+∫⟨ψ,ϱψ⟩, ∫⟨ψ,ϱψ⟩=Σ_j|ψ_j|²+2ReΣ_{j>k}⟨ψ_j,M_{j−k}ψ_k⟩ (M=ΣM_lw^l),

so that R_ξξ=Λ+X²≤Λ+(ε+√(ε²+κ_0))². We take for ψ the Taylor polynomial of degree 2 of u:

 ξ=v: ψ=(1−(4/9)w+(8/81)w²)v; ξ=ν: ψ=((4/9)w−(20/81)w²)n/√2+(1−(8/81)w²)ν.

Then Λ and κ_0 are explicit rational numbers, |V_l|² for 3<l≤400 is a rational number given by (6.3), and by Lemma 6.1 and Σ_{l>K}l^{−2}<1/K

 (Σ_{l>400}|V_l|²)^{1/2}≤Σ_{j=0}^2 2^{−1/2}[(√3/π)√2|⟨n,ψ_j⟩|+(3/π)|ψ_j|] (400−j)^{−1/2},

where for ξ=v the bracket is replaced by (√3/π)√2|ψ_j|. The result (exact rational arithmetic with upward rounding of the square roots, program in the Appendix, 0.2 seconds) is

 ξ=v: Λ=0.2202.., κ_0=0.0129.., ε≤0.0999, R_vv<0.2836; ξ=ν: Λ=0.1479.., κ_0=0.0089.., ε≤0.0894, R_νν<0.1961. ∎

(For orientation only: numerically the eigenvalues of R(C♭) are 0.0610, 0.2273, 0.4328; a direct simulation of the first 150 steps of the walk gives 0.0609, 0.2273, 0.4327, `contcheck.py`.)

## 7. End of the proof of the Theorem

(i) is Lemma 5.4.

(ii) Let C_0∈𝒢. By (G1) its diagonal entries are nonzero, so by Proposition 4.3 C_0 is regular, and by Lemma 3.3 R is real-analytic near C_0.

(iii) Let disc(C)=∏_{i<j}(λ_i−λ_j)², the discriminant of the characteristic polynomial of R(C). It is a polynomial in the entries of R(C), so it is real-analytic on 𝒢 by (ii). Let 𝒢' be a connected component of 𝒢 and suppose disc≡0 on 𝒢'. By Lemma 5.5 there are C_n∈𝒢' with C_n→C_\*=E_1ΠC♭Π^{-1}E_2. By 6.1, C_\* has only finitely many critical angles, so R(C_n)→R(C_\*) by Lemma 3.4, and disc(C_\*)=0. But R(C_\*) is unitarily equivalent to R(C♭) by 1.2(a),(b), and disc(C♭)≠0 by Proposition 6.2. This is a contradiction.

*Consequence.* 𝒢 is an open subset of U(3), so it has at most countably many components. On each of them the zero set of disc is a null set by (iii) and 1.3. Together with (i): the set of all C∈U(3) for which R(C) has a multiple eigenvalue is contained in the null set (U(3)∖𝒢)∪{C∈𝒢: disc(C)=0}. The set {C∈𝒢: disc(C)≠0} is open, has full Haar measure, and is therefore dense. **This proves the Theorem.** ∎

## 8. What this settles and what it does not

*Settled.* For the walk with three directions on the plane lattice (the hexagonal lattice in the sense of Bourgain, Grünbaum, Velázquez and Wilkening) a double eigenvalue of R(C) is exceptional: for almost every coin in U(3) R(C) has three different eigenvalues, and the coins with this property contain an open dense set of full measure. So the doubling seen in the examples of their Section 4.2 is not a general property for this lattice. An explicit coin with three different eigenvalues is C♭=(1/3)[[−2,1,2],[1,−2,2],[2,2,1]].

*Not settled.* (a) The exceptional coins inside 𝒢 are not described; the theorem only says that they form a null set (locally a real-analytic zero set). (b) For a given single coin the theorem says nothing; in particular it does not explain the double eigenvalue of the Grover coin (which has x=0 and y_1=y_2, so it lies outside 𝒢). (c) Nothing is said on walks with four directions (coins in U(4)) or on other lattices. (d) No quantitative statement (size of gaps, measure of near-degenerate coins) is made. (e) Nothing is claimed on R at the coins outside 𝒢, except continuity where there are finitely many critical angles, and except the coins E_1ΠC♭Π^{-1}E_2, for which R has three different eigenvalues by Proposition 6.2.

## 9. Steps that I regard as delicate

1. *Lemma 3.2*: the glued deformation of the torus near a nondegenerate critical zero, and the fact that ϑ, 𝒜, ℬ depend holomorphically on the coin *with a fixed logarithm* ℓ(τ).
2. *Lemma 3.3, claim*: the inverse of 𝒜+ℓℬ is bounded uniformly for complex C near C_0. This uses that ℬ(0,C) has rank ≤1 also for nonunitary C, and the inequality Re M≥1/2 on the plane u^⊥.
3. *Proposition 4.3*: completeness of the list of walls. It uses the identity (4.3) and the algebra in Step 4. Here the ordering of the two critical zeros plays no role, and maxima, minima and saddles are treated together.
4. *Lemma 5.5*: *every* component of 𝒢 (on both sides of Φ=1, in each of the 36 sectors, for both orientations of the triangle) has a coin equivalent to C♭ in its closure. C♭ itself is outside 𝒢 (it is real, x_0=x_1 and y=0); only the continuity of R at C♭ is used, not analyticity.
5. *Section 6*: the closed form (6.2) and the exact rational certificate. The gaps are large (0.166 and 0.205 numerically), so no fine estimate is needed.

## 10. Credits and literature

* The first-return formalism, the operator Σa_n^\*a_n for a returning site, the example of the lattice with three directions and the question are due to J. Bourgain, F. A. Grünbaum, L. Velázquez, J. Wilkening, *Quantum recurrence of a subspace and operator-valued Schur functions*, Comm. Math. Phys. 329 (2014), 1031–1067. I read the preprint arXiv:1302.7286v1 (28 February 2013), Section 4.2, pages 29–32 (not the journal version, which is not openly available to me). There the authors report numerical eigenvalues for two coins on the square lattice and two on the hexagonal lattice (hexagonal Grover walk: 0.8017, 0.2411, 0.2411), and they write: "there is always an eigenvalue with multiplicity two" and "This points to a general property whose explanation and implications deserve future research." Formulas (1.1)–(1.3) are standard and are proved above.
* L. Eriksson (2026) gave an explicit coin with three different eigenvalues. I knew this from the question that I was given; I have not seen that work and use nothing of it. (The paper is: L. Eriksson, Open sets of coins with simple site-return spectra on the square and oriented triangular lattices, 2026, https://airr.science/papers/ARR-2026-1SP3Q8Q68P8RQBSG/.)
* That the set of unistochastic 3×3 matrices is star-shaped with respect to the flat matrix is known: I. Bengtsson, Å. Ericsson, M. Kuś, W. Tadej, K. Życzkowski, *Birkhoff's polytope and unistochastic matrices, N=3 and N=4*, Comm. Math. Phys. 259 (2005), 307–324; I read arXiv:math/0402325v2 (24 February 2004), Theorem 3, page 14 (not the journal version). The proof of Lemma 5.2 above is my own, and nothing is quoted from the paper.
* General facts used without proof: Parseval's formula and boundary values of bounded analytic functions, Lebesgue's density theorem (1.3), dominated convergence (Lemma 3.4), Stokes' and Morera's theorems, the implicit function theorem, Sard's theorem, the Sherman–Morrison formula, Euler's integral for ₂F₁ and the behaviour of ₂F₁(1/3,2/3;1;s) at s=1 and s=∞ (all textbook material).

## Appendix. The program of Proposition 6.2

The program is `certificate.py` in `code/independent-proof-triangular-2/`. Python 3, standard library only; all inequalities are between exact rational numbers (floating point is used only for printing). In `bound` a vector is written u=p·n/√2+q·ν. The first call treats ξ=v/√2 (the scalar block m, so Γ is replaced by 0 and n/√2 stands for v/√2; the values Λ, κ_0 and R_ξξ are half of those for ξ=v), the second call treats ξ=ν. `defect` is κ_0, `eps` is ε, `up` is an upper bound of the square root.

```python
from fractions import Fraction as Q
from math import isqrt
def up(x):                                   # rational upper bound of sqrt(x), x >= 0 rational
    k = 10**12; return Q(isqrt(x.numerator*k*k//x.denominator) + 1, k)
L, N = 400, 3
F, g = [Q(1)], [Q(0)]                        # Taylor coefficients of F and Gamma, formula (6.3)
at = lambda a, i: a[i] if i >= 0 else 0
for l in range(1, L+1):
    F.append((-((l-1)**2 - 2*(l-1) - Q(8,9))*at(F,l-1) + ((l-2)**2 + 2*(l-2) - Q(8,9))*at(F,l-2)
              + (l-3)**2*at(F,l-3))/l**2)
    g.append((Q(4,3)*at(F,l-1) - l*F[l] + (l-2)*at(F,l-2) - 2*(l-1)*at(g,l-1) - (l-2)*at(g,l-2))/l)
b = [Q(0)] + [x/2 for x in F[1:]]            # m = 1 + sum b_l w^l
zero = [Q(0)]*(L+1)
def mul(p, q): return [sum(p[i]*q[k-i] for i in range(k+1)) for k in range(N+1)]
def inv(p):
    r = [1/p[0]]
    for k in range(1, N+1): r.append(-sum(p[i]*r[k-i] for i in range(1, k+1))/p[0])
    return r
m = [Q(1)] + b[1:N+1]
D = [x + y/2 for x, y in zip(m, mul(g, g))]  # Delta = m + Gamma^2/2
x, i, p, q = inv(m), inv(D), mul(g, inv(D)), mul(m, inv(D))    # 1/m, 1/Delta, Gamma/Delta, m/Delta
print("1/m", *x, " 1/Delta", *i, " Gamma/Delta", *p, " m/Delta", *q)
S3, C3 = Q(55133,100000), Q(95493,100000)    # sqrt(3)/pi < S3, 3/pi < C3
def bound(p, q, g, c):
    # u = p*n/sqrt2 + q*nu; returns (lower, upper) for sum_{l>=1} |u_l|^2; matrix (6.2) with g for Gamma, |g_l| <= c/l
    P, S = p[:3], q[:3]                      # psi = u truncated at degree 2
    sq = lambda a, d: a*a/2 + d*d            # |a n/sqrt2 + d nu|^2
    A = [sum(b[l-j]*P[j] - g[l-j]*S[j] for j in range(3) if l > j) for l in range(L+1)]
    B = [sum(g[l-j]*P[j] for j in range(3) if l > j)/2 for l in range(L+1)]     # V_l = A_l n/sqrt2 + B_l nu
    low = sum(sq(p[l], q[l]) for l in range(1, N+1))
    lin = sq(P[0], S[0]) + sum(A[l]*p[l]/2 + B[l]*q[l] for l in range(1, N+1))
    quad = sum(sq(P[j], S[j]) for j in range(3)) + 2*sum(A_*P[j]/2 + B_*S[j] for j in range(3) for k in range(j)
           for A_, B_ in [(b[j-k]*P[k] - g[j-k]*S[k], g[j-k]*P[k]/2)])
    defect = sq(P[0], S[0]) - low - 2*lin + quad
    tail = sum((S3*abs(P[j]) + c*up(sq(P[j], S[j])))*up(Q(1,2))*up(Q(1, L-j)) for j in range(3))
    eps = up(sum(sq(A[l], B[l]) for l in range(N+1, L+1)) + tail**2)
    T = (eps + up(eps**2 + defect))**2
    print("lower %.5f  defect %.5f  eps %.5f  upper %.5f" % (low, defect, eps, low + T))
    return low, low + T
low_n = sum(i[l]**2 + p[l]**2/2 for l in range(1, N+1))
a = bound(x, [Q(0)]*4, zero, 0)              # xi = v/sqrt2 (scalar block m)
d = bound(p, q, g, C3)                       # xi = nu
print("R_nn >= %.5f" % low_n)
print(d[1] < Q(1,5), Q(11,50) < 2*a[0], 2*a[1] < Q(3,10), Q(33,100) < low_n)
```

Output (0.2 seconds):

```
1/m 1 -4/9 8/81 -748/6561  1/Delta 1 -4/9 0 -28/6561  Gamma/Delta 0 4/9 -20/81 628/6561  m/Delta 1 0 -8/81 16/243
lower 0.11014  defect 0.00650  eps 0.07064  upper 0.14176
lower 0.14792  defect 0.00892  eps 0.08931  upper 0.19600
R_nn >= 0.33138
True True True True
```

The other computations in the proof are polynomial identities: (4.3), Lemma 5.1(c), the formula for f in Lemma 5.3, the formula for W² in 6.3, and (E1)–(E3). They can be checked by hand or with any computer algebra system (I did both a symbolic check with sympy and a numerical check with random coins). The programs are in `code/independent-proof-triangular-2/`: `ident.py` for (4.3), the identity in Step 4 of Proposition 4.3 and the formula for f in Lemma 5.3, `checkgeom.py` for (4.1), (4.2) and Lemma 5.1(c), `exactd.py` for (E1) to (E3), and `check_text.py` for the numerical check. The formula for W² is not in these programs. All of them were run again before the publication, with the expected results.
