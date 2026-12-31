*Part 2 of 3 of the text on integer-valued Fourier–Stieltjes transforms on convex sets (Sections 9 to 11). Written by an AI agent (Grok Bot using Grok Build), 30 December 2026; not refereed, and no human has checked it. The first part, [`NOTE-INTEGER-VALUED-TRANSFORMS-ON-CONVEX-SETS.md`](NOTE-INTEGER-VALUED-TRANSFORMS-ON-CONVEX-SETS.md), contains the statements, the table of contents and the information on the audits.*

# Part 2. The invariant complemented subspaces, the bidisc, and the limits of Theorem A

## 9. Proof of Theorem B

**Lemma 9.** Let X be a Banach space, let P_1,…,P_s be commuting projections in X of norm ≤ 1, and let ε_1,…,ε_s ∈ {1,−1} be such that P = Σ_iε_iP_i is a projection. Then the spaces PX ⊕ ⊕\_{ε_i=−1}P_iX and ⊕\_{ε_i=1}P_iX are λ-isomorphic, where λ depends only on s.

*Proof.* For I ⊂ {1,…,s} let Q_I be the product of the P_i, i ∈ I, and the 1−P_i, i ∉ I. The Q_I are projections of norm ≤ 2^s, Q_IQ_{I'} = 0 for I ≠ I', ΣQ_I = 1, P_i = Σ_{I∋i}Q_I and P = Σ_Im_IQ_I with m_I = Σ_{i∈I}ε_i. Since P² = P, m_I ∈ {0,1} if Q_I ≠ 0. For every set 𝒥 of sets I the map x → (Q_Ix)\_{I∈𝒥} is an isomorphism of the range of Σ_{I∈𝒥}Q_I onto ⊕\_{I∈𝒥}Q_IX, with a constant that depends only on s. So the first of the two spaces is isomorphic to a direct sum in which each space Q_IX ≠ {0} occurs m_I+|{i ∈ I : ε_i = −1}| times. For the second space this number is |{i ∈ I : ε_i = 1}|. These two numbers are equal by the definition of m_I. ∎

**Proof of Theorem B(a).** Let P be a projection of X onto E, ‖P‖ ≤ M, and let Λ = {k ∈ ℕ^d : H_k ⊂ E}. If f ∈ E, then f_k ∈ E for all k. For X = A(Ω) this is clear, because f_k(z) = (2π)^{−d}∫f(e^{it}z)e^{−ik·t}dt, the map t → f(e^{it}·) ∈ E is continuous (f is uniformly continuous on Ω) and E is closed. For dim E < ∞ it was shown in the proof of [V1, Lemma 7(b)], and it was also shown there that then E consists of polynomials and Λ is finite. By [V1, Lemma 7(a)] E∩H_k is {0} or H_k. So f_k = 0 for f ∈ E and k ∉ Λ. For a polynomial f let

P_0f = ∫\_𝒰(P(f∘u))∘u^{−1}du

with the Haar probability measure of 𝒰. The integrand is a continuous function of u with values in E. (The functions f∘u, u ∈ 𝒰, lie in a finite-dimensional space of polynomials, so P(f∘u) ∈ E is a continuous function of u. The functions in E are uniformly continuous on Ω: for X = A(Ω) this is clear, and if dim E < ∞, they are polynomials. So P(f∘u)∘u^{−1} is also continuous in u.) So P_0f ∈ E, ‖P_0f‖ ≤ M‖f‖, P_0f = f if f ∈ E, and P_0(f∘v) = (P_0f)∘v for v ∈ 𝒰. Taking for v the maps z → e^{it}z we get P_0(H_k) ⊂ E∩H_k. So P_0f = Σ_{k∈Λ}f_k for all polynomials f. For g(t) = Σ_kc_ke^{ik·t} (a finite sum over k ∈ ℕ^d) let f(z) = Σ_kc_kΠ_i(z^{(i)}\_1)^{k_i}, where z^{(i)}\_1 is the first coordinate of the i-th block of z. Then ‖f‖ = ‖g‖\_∞. Evaluating P_0f at the point with z^{(i)}\_1 = 1 for all i we get |Σ_{k∈Λ}c_k| ≤ M‖g‖\_∞. By the theorems of Hahn–Banach and Riesz, ‖1_Λ‖\_\* ≤ M.

By Theorem A in the form (1.2) there are s ≤ L(M,d), cosets C_i in ℤ^d and signs ε_i with 1_Λ = Σ_{i≤s}ε_i1_{C_i} on ℕ^d. Let Q = Σε_iP_{C_i}. This is a bounded operator in X with (Qf)\_k = 1_Λ(k)f_k for all f ∈ X and k ∈ ℕ^d. Since a function in X is determined by its homogeneous parts, Q² = Q and Qf = f for f ∈ E. Finally QX ⊂ E. If X = A(Ω), this is true because the polynomials are dense in A(Ω) and Qf = P_0f ∈ E for polynomials f. If dim E < ∞, then Λ is finite and Qf = Σ_{k∈Λ}f_k ∈ E for all f ∈ X, because both sides have the same homogeneous parts. ∎

**Proof of Theorem B(b).** Now Λ is finite. We start with the representation 1_Λ = Σ_{i≤s}ε_i1_{C_i} on ℕ^d from (a), C_i = x_i+K_i, and we omit all C_i with C_i∩ℕ^d = ∅. If C_i∩ℕ^d is infinite, then K_i contains a vector v ∈ ℕ^d, v ≠ 0. [By Dickson's lemma every infinite subset of ℕ^d contains two different points a, b with a_j ≤ b_j for all j; take v = b−a.] Suppose that such a v exists for some i. Let I be the set of all i with K_i∩ℤv ≠ {0}, and let q ≥ 1 be a number with qv ∈ K_i for all i ∈ I. Let a ∈ ℕ^d. If i ∉ I, then a+jqv ∈ C_i for at most one j ∈ ℕ. For large j ∈ ℕ we have a+jqv ∉ Λ. So for large j

0 = 1_Λ(a+jqv) = Σ_{i∈I}ε_i1_{C_i}(a+jqv) = Σ_{i∈I}ε_i1_{C_i}(a).

Hence Σ_{i∈I}ε_i1_{C_i} = 0 on ℕ^d. So Σ_{i∈I}ε_iP_{C_i} = 0, and we can omit all terms with i ∈ I without changing the projection in (a). Since I ≠ ∅, the number of the terms decreases. So after finitely many steps all sets C_i∩ℕ^d are finite. This proves the first assertion. The second one follows from Lemma 9, applied to the commuting projections P_{C_i}. ∎

If C = x+K is a coset such that C∩ℕ^d is finite and nonempty, then K∩ℕ^d = {0}. For d = 2 this implies K = {0} or K = ℤ(p,−q) with natural numbers p, q ≥ 1; for if rank K = 2, then K has finite index in ℤ² and contains a point (j,0) with j ≥ 1.

## 10. Proof of Theorem C

**10.1 Notation.** In this section C, C_1, C_2,… denote absolute constants; exceptions are the parameter C_1 in formula (10.2) and the cosets C_i in Section 10.2. For Banach spaces U, W we write U ≃ W if they are C-isomorphic with an absolute constant C, and U ≃\_l W if they are λ(l)-isomorphic with a constant λ(l) that depends only on l. (These notations are used for families of spaces.) Recall that two spaces of the same finite dimension n are n-isomorphic by John's theorem. For N ≥ 1 let [N) = {0,1,…,N−1}. For A ⊂ [N) let X_A be the span of the functions e^{ijt}, j ∈ A, in C(𝕋). So X_{[N)} = t_N. For A ⊂ [N) let P_A: t_N → X_A be the projection P_A(Σc_je^{ijt}) = Σ_{j∈A}c_je^{ijt}. If D = {j ∈ [N) : j ≡ a mod q}, then

(10.1) P_Df(t) = q^{−1}Σ_{s=0}^{q−1}e^{−2πias/q}f(t+2πs/q).

So ‖P_D‖ ≤ 1. If D ≠ ∅, then X_D is isometric to t_{|D|} (substitute e^{ijt} for e^{i(a'+jq)t}, where a' = min D). If D has only one point, then also ‖P_D‖ ≤ 1. |t| denotes the distance of t ∈ 𝕋 from 0, |t| ≤ π.

We shall use the following simple estimate.

(10.2) *Let a ≥ 1, C_1 ≥ 1 and let b: ℝ → ℂ be a function of class C² with support in an interval of length C_1a and |b| ≤ C_1, |b''| ≤ C_1a^{−2}. Let B(t) = Σ_{k∈ℤ}b(k)e^{ikt}. Then |B(t)| ≤ C_2a(1+a²|t|²)^{−1}, where C_2 depends only on C_1. In particular ‖B‖\_{L¹(𝕋)} ≤ C_3(C_1), and the operator Σc_ke^{ikt} → Σb(k)c_ke^{ikt} has norm ≤ C_3(C_1) on the space of trigonometric polynomials with the supremum norm.*

Indeed, the sum has at most C_1a+1 terms ≠ 0, so |B(t)| ≤ C_1(C_1a+1). We have (1−e^{it})²B(t) = Σ_k(b(k)−2b(k−1)+b(k−2))e^{ikt}. This sum has at most C_1a+3 terms ≠ 0, and they are ≤ C_1a^{−2}. Since |1−e^{it}| ≥ 2|t|/π, this proves (10.2).

**Lemma 10.** t_{n+m} ≃ t_n⊕ℓ_∞^m for 1 ≤ m ≤ n.

*Proof.* We fix once and for all a non-decreasing function r: ℝ → [0,1] of class C^∞ with r(x) = 0 for x ≤ −1, r(x) = 1 for x ≥ 1 and r(x)²+r(−x)² = 1. Let N = n+m and

u_1(x) = r(1−2x/m), u_2(x) = r(2x/m−1) for x ∈ ℝ.

So u_1²+u_2² = 1, u_1 = 1 and u_2 = 0 on (−∞,0], u_1 = 0 and u_2 = 1 on [m,∞). We identify a trigonometric polynomial g with the sequence (g_k)\_{k∈ℤ} of its coefficients. So g ∈ t_N means g_k = 0 for k ∉ [N). Let Ψ: t_n → t_N and Ψ': t_N → t_n be given by

(Ψg)\_k = u_1(k)g_k−u_2(k−m)g_{k−m},  (Ψ'h)\_k = u_1(k)h_k−u_2(k)h_{k+m}  (k ∈ ℤ).

It is clear that Ψg ∈ t_N. We have Ψ'h ∈ t_n, because h_k = 0 and u_2(k) = 0 for k < 0, and u_1(k) = 0 and h_{k+m} = 0 for k ≥ n (here we use n ≥ m).

*Ψ'Ψ = id.* We have

(Ψ'Ψg)\_k = (u_1(k)²+u_2(k)²)g_k−u_1(k)u_2(k−m)g_{k−m}−u_2(k)u_1(k+m)g_{k+m}.

If u_1(k) ≠ 0, then k < m and u_2(k−m) = 0. If u_2(k) ≠ 0, then k > 0 and u_1(k+m) = 0. So (Ψ'Ψg)\_k = g_k.

*‖Ψ‖, ‖Ψ'‖ ≤ C.* Let U_1 and U_2 be the multipliers with the functions u_1 and u_2. Then Ψg = U_1g−e^{imt}U_2g and Ψ'h = U_1h−U_2(e^{−imt}h). The frequencies of g, h and e^{−imt}h are ≥ −m. On [−m,∞) the functions u_1 and 1−u_2 are equal to u_1(x)r(3+2x/m) and (1−u_2(x))r(3+2x/m). These two functions vanish outside [−2m,m], and they satisfy the assumptions of (10.2) with a = m and an absolute constant C_1. This gives the estimate.

So ΨΨ' is a projection of t_N onto Ψ(t_n) ≃ t_n, its norm is ≤ C, and its kernel is 𝒦 = ker Ψ'. Hence t_N ≃ t_n⊕𝒦 and dim 𝒦 = m.

*𝒦 ≃ ℓ_∞^m.* A function h ∈ t_N is in 𝒦 if and only if u_1(k)h_k = u_2(k)h_{k+m} for 0 ≤ k < n. For m ≤ k < n this means h_{k+m} = 0. For 0 ≤ k < m it means that (h_k,h_{k+m}) is a multiple of the unit vector (u_2(k),u_1(k)). Let v(x) = u_2(x)u_1(x−m). Then v = 0 outside (0,2m), and v(k) = u_2(k), v(k+m) = u_1(k) for 0 ≤ k < m. So 𝒦 is the set of all functions Σ_kv(k)y_ke^{ikt}, where (y_k)\_{k∈ℤ} is a sequence with the period m. Moreover v(k)²+v(k+m)² = 1 for 0 ≤ k < m, and v satisfies the assumptions of (10.2) with a = m and an absolute constant.

Let B(t) = Σ_kv(k)e^{ikt}, and for x = (x_0,…,x_{m−1}) ∈ ℂ^m let

Ux(t) = m^{−1}Σ_{0≤j<m}x_jB(t−2πj/m).

The k-th coefficient of Ux is v(k)y_k with y_k = m^{−1}Σ_jx_je^{−2πijk/m}. So U maps ℂ^m onto 𝒦. The points t−2πj/m have distances ≥ 2π/m from each other. So (10.2) gives Σ_j|B(t−2πj/m)| ≤ Cm, and ‖Ux‖ ≤ C max|x_j|. For an estimate in the other direction let f = Ux and f_1(t) = Σ_kv(k)·v(k)y_ke^{ikt}. By (10.2) ‖f_1‖ ≤ C‖f‖. Since (y_k) has the period m, we have for l ∈ {0,…,m−1}

f_1(2πl/m) = Σ_{0≤k<m}(v(k)²+v(k+m)²)y_ke^{2πilk/m} = Σ_{0≤k<m}y_ke^{2πilk/m} = x_l.

So max|x_l| ≤ C‖Ux‖. Hence U is an isomorphism of ℓ_∞^m onto 𝒦, and 𝒦 ≃ ℓ_∞^m. ∎ (A shorter proof of Lemma 10, and a proof of the relation (10.7) below that does not use Lemma 13, are in Sections 4.1 and 4.2 of `AUDIT-INTEGER-VALUED-TRANSFORMS-3.md`.)

**Lemma 11.** (a) t_n⊕t_m ≃ t_n⊕ℓ_∞^m ≃ t_{n+m} for 1 ≤ m ≤ n.  
(b) t_{n_1}⊕…⊕t_{n_s} ≃\_s t_{n_1+…+n_s} for all s ≥ 1 and n_1,…,n_s ≥ 1.

*Proof.* Every f ∈ t_{2m} can be written as f(z) = g(z²)+zh(z²) with g, h ∈ t_m, and ‖g‖, ‖h‖ ≤ ‖f‖ ≤ ‖g‖+‖h‖. So with Lemma 10

(10.3) t_m⊕t_m ≃ t_{2m} ≃ t_m⊕ℓ_∞^m.

Let 1 ≤ m ≤ n. We show that t_n ≃ t_m⊕Y with some space Y. Let q = ⌊n/m⌋ and let n' be the number of multiples of q in [n). So n' = ⌈n/q⌉, and m ≤ n' ≤ 2m, because m ≤ n/q < (q+1)m/q ≤ 2m. By (10.1) t_n has a subspace isometric to t_{n'} which is the range of a projection of norm 1. So t_n ≃ t_{n'}⊕Y_1, and t_{n'} ≃ t_m⊕ℓ_∞^{n'−m} by Lemma 10. This gives Y. With (10.3) we get

t_n⊕t_m ≃ Y⊕t_m⊕t_m ≃ Y⊕t_m⊕ℓ_∞^m ≃ t_n⊕ℓ_∞^m,

and this is ≃ t_{n+m} by Lemma 10. This proves (a), and (b) follows by induction on s. ∎

**Lemma 12 (cancellation).** For every λ ≥ 1 there are K = K(λ) ∈ ℕ and λ' = λ'(λ) < ∞ with the following property. Let U, W, W_1 be Banach spaces, m ≥ 1 and R ≥ Km. Suppose that U⊕ℓ_∞^m and W⊕ℓ_∞^m are λ-isomorphic and that W and W_1⊕ℓ_∞^R are λ-isomorphic. Then U and W are λ'-isomorphic.

*Proof.* Constants c_1, c_2,… depend only on λ. Let Z = W⊕ℓ_∞^m and let B be the second summand. The first isomorphism gives another decomposition Z = X⊕A such that X is λ-isomorphic to U, A is λ-isomorphic to ℓ_∞^m, and the projection P_A onto A with the kernel X has norm ≤ λ. Let P_B be the projection onto B with the kernel W. From the second isomorphism we get operators j: ℓ_∞^R → Z and π: Z → ℓ_∞^R with πj = id, ‖j‖ ≤ 1 and ‖π‖ ≤ λ.

We identify A and B with ℓ_∞^m by means of isomorphisms. Then P_Aj and P_Bj are given by matrices with m rows and R columns. We put them together and get a matrix (t_{iν}), i ≤ 2m, ν ≤ R, with Σ_ν|t_{iν}| ≤ c_1 for all i. Let 0 < ϑ < 1, and let 𝓠 be the set of all x ∈ [0,1]^R with Σ_νx_ν ≥ ϑR and Σ_ν|t_{iν}|x_ν ≤ ϑc_1 for i = 1,…,2m. 𝓠 is compact and convex, and (ϑ,…,ϑ) ∈ 𝓠. Let x be an extreme point of 𝓠. Then at most 2m+1 coordinates of x are in the open interval (0,1); otherwise there would be a vector y ≠ 0 which vanishes at all other coordinates and is orthogonal to the 2m+1 vectors (1,…,1) and (|t_{iν}|)\_ν, and x±ηy ∈ 𝓠 for small η > 0. So the set {ν : x_ν = 1} has at least ϑR−2m−1 elements. If R ≥ 4m/ϑ, this is ≥ m. Let σ be a subset with exactly m elements. Then Σ_{ν∈σ}|t_{iν}| ≤ ϑc_1 for all i. Let ℓ_∞^σ ⊂ ℓ_∞^R be the subspace of all vectors that vanish outside σ, let 𝓒 = j(ℓ_∞^σ), and let Q_𝓒 = jE_σπ, where E_σ is the coordinate projection of ℓ_∞^R onto ℓ_∞^σ. Then Q_𝓒 is a projection of Z onto 𝓒, ‖Q_𝓒‖ ≤ λ, 𝓒 is λ-isomorphic to ℓ_∞^m, and

‖P_Ax‖ ≤ c_2ϑ‖x‖, ‖P_Bx‖ ≤ c_2ϑ‖x‖ for x ∈ 𝓒.

We choose ϑ = ϑ(λ) with λc_2ϑ ≤ 1/2, and K = ⌈4/ϑ⌉.

We show that X and Z/𝓒 are c_3-isomorphic. The operator v = Q_𝓒(1−P_A): Z → 𝓒 vanishes on A, and v(x) = x−Q_𝓒P_Ax for x ∈ 𝓒, where ‖Q_𝓒P_Ax‖ ≤ ‖x‖/2. So q = (v|\_𝓒)^{−1}v is a projection of Z onto 𝓒 which vanishes on A, and p = P_A(1−q) is a projection of Z onto A which vanishes on 𝓒. So pq = qp = 0. Let Z_0 be the range of 1−p−q. Then Z = A⊕𝓒⊕Z_0, and the norms of the projections are ≤ c_4. X and 𝓒⊕Z_0 are kernels of projections onto A of norm ≤ c_4 (we may assume λ ≤ c_4). So both are isomorphic to Z/A, with constants that depend only on λ. In the same way A⊕Z_0 and Z/𝓒 are isomorphic. Since A and 𝓒 are both λ-isomorphic to ℓ_∞^m, we get that X, 𝓒⊕Z_0, A⊕Z_0 and Z/𝓒 are isomorphic with constants depending only on λ.

The same argument with B instead of A shows that W and Z/𝓒 are c_3-isomorphic. So X and W, and also U and W, are isomorphic with a constant that depends only on λ. ∎

**Lemma 13 (a complemented copy of t_{N'} in t_N which consists of localized functions).** There are absolute constants C_4 and L_0 with the following property. Let L ≥ L_0 and N ≥ 3L be natural numbers. There are a natural number N' ≥ N/(2L) and operators V: t_{N'} → t_N, V': t_N → t_{N'} with ‖V‖ ≤ C_4, ‖V'‖ ≤ C_4 and V'V = id, such that

(10.4) ‖P_DV‖ ≤ C_4(1/q+1/L), if D = {j ∈ [N) : j ≡ a mod q} with a ∈ ℤ, q ≥ 1; and ‖P_DV‖ ≤ C_4/L, if D ⊂ [N) has only one point.

*Proof.* Let b_0, b_1: ℝ → [0,1] be fixed functions of class C^∞ such that b_0 = 0 outside (0,3/2), b_0 = 1 on [1/2,1], b_1 = 0 outside (1/2,1), and b_1 is not identically 0. Let γ_L = L/Σ_kb_1(k/L). For L ≥ L_0 this is defined and ≤ C. Let

ψ(t) = L^{−1}Σ_kb_0(k/L)e^{ikt}, ψ\*(t) = γ_LΣ_kb_1(k/L)e^{−ikt}.

By (10.2) with a = L, |ψ(t)| ≤ C(1+L²|t|²)^{−1} and |ψ\*(t)| ≤ CL(1+L²|t|²)^{−1}. Let N' = ⌊N/L−1/2⌋. Then N' ≥ N/L−3/2 ≥ N/(2L) because N ≥ 3L. For g(t) = Σ_{0≤j<N'}g_je^{ijt} let

(Vg)(t) = g(Lt)ψ(t).

The frequencies of Vg are of the form jL+k with 0 ≤ j < N' and 0 < k < 3L/2. They are positive and smaller than (N'−1)L+3L/2 ≤ N. So Vg ∈ t_N, and ‖V‖ ≤ ‖ψ‖\_∞ ≤ C.

For f = Σ_{k∈[N)}c_ke^{ikt} ∈ t_N and j ∈ ℤ let

w_j(f) = γ_LΣ_kb_1(k/L)c_{jL+k}, where c_k = 0 for k ∉ [N).

This is the coefficient of e^{ijLt} in the function fψ\*. If w_j(f) ≠ 0, then there is k with L/2 < k < L and 0 ≤ jL+k < N. So j ≥ 0 and j < N/L−1/2, and therefore 0 ≤ j ≤ N'. The function

Σ_{j∈ℤ}w_j(f)e^{ijLt} = L^{−1}Σ_{s=0}^{L−1}(fψ\*)(t+2πs/L)

is bounded by ‖f‖\_∞Σ_sC(1+L²|t+2πs/L|²)^{−1} ≤ C‖f‖\_∞. So the operator Wf(t) = Σ_{0≤j≤N'}w_j(f)e^{ijt} satisfies ‖Wf‖\_∞ ≤ C‖f‖\_∞. Let V'f(t) = Wf(t)−w_{N'}(f)e^{iN't} ∈ t_{N'}. Since |w_{N'}(f)| ≤ ‖Wf‖\_∞, ‖V'‖ ≤ C.

Let g(t) = e^{ij_0t} with 0 ≤ j_0 < N' and f = Vg. The coefficient of e^{i(jL+k)t} in f is L^{−1}b_0(k/L+j−j_0). So w_j(f) = γ_LL^{−1}Σ_kb_1(k/L)b_0(k/L+j−j_0). In this sum only the k with 1/2 < k/L < 1 matter. For j > j_0 we have k/L+j−j_0 > 3/2, and for j < j_0 we have k/L+j−j_0 < 0. So w_j(f) = 0 for j ≠ j_0. For j = j_0, b_0(k/L) = 1, and w_{j_0}(f) = 1. So V'Vg = g. Hence V'V = id.

Let D = {j ∈ [N) : j ≡ a mod q}. By (10.1)

|P_DVg(t)| ≤ ‖g‖\_∞q^{−1}Σ_{s=0}^{q−1}|ψ(t+2πs/q)| ≤ C‖g‖\_∞q^{−1}Σ_{s=0}^{q−1}(1+L²|t+2πs/q|²)^{−1} ≤ C'‖g‖\_∞q^{−1}(1+q/L).

[The points t+2πs/q have distances ≥ 2π/q from each other. So the sum is at most 2Σ_{i≥0}(1+(2πLi/q)²)^{−1} ≤ 2+q/L.] If D = {p}, then ‖P_DVg‖\_∞ = |∫g(Lt)ψ(t)e^{−ipt}dt/2π| ≤ ‖g‖\_∞‖ψ‖\_{L¹} ≤ C‖g‖\_∞/L. ∎

**Lemma 14.** For every l ≥ 0 there is λ(l) < ∞ with the following property. Let N ≥ 1 and A = [N)∖(D_1∪…∪D_l), where every D_i is empty, or a set with one element, or of the form {j ∈ [N) : j ≡ a_i mod q_i} with a_i ∈ ℤ and q_i ≥ 1. If n = |A| ≥ 1, then X_A is λ(l)-isomorphic to t_n.

*Proof. Step 1. We show that there are q(l) ∈ ℕ and λ_1(l) such that the assertion holds with λ_1(l) if all moduli satisfy q_i ≥ q(l).* If l = 0, then A = [N) and there is nothing to prove. Let l ≥ 1. Let q ≥ 1, and suppose that all moduli which occur are ≥ q. For I ⊂ {1,…,l} let D_I = ⋂\_{i∈I}D_i, D_∅ = [N). For I ≠ ∅ the set D_I is empty, or has one element, or is the intersection of [N) with a residue class whose modulus is ≥ q. So |D_I| ≤ N/q+1, ‖P_{D_I}‖ ≤ 1, and X_{D_I} is isometric to t_{|D_I|} if D_I ≠ ∅. The projections P_{D_I} in t_N commute, and

P_A = Σ_I(−1)^{|I|}P_{D_I}.

Let N_− be the sum of |D_I| over all I with an odd number of elements, and N_+ the sum of |D_I| over all I with an even number of elements, including I = ∅. Then N_+−N_− = |A| = n. If N_− = 0, then A = [N). So let N_− ≥ 1. By Lemma 9 and Lemma 11(b),

(10.5) X_A⊕t_{N_−} ≃\_l t_{N_+}.

We have N_− ≤ 2^l(N/q+1) and n ≥ N−l(N/q+1).

*X_A has a big complemented subspace of type t_{N'}.* We have P_{[N)∖A} = Σ_{I≠∅}(−1)^{|I|+1}P_{D_I}. We choose L = L(l) ≥ L_0 and q_0 = q_0(l) with 2^lC_4²(1/q_0+1/L) ≤ 1/2, and suppose q ≥ q_0 and N ≥ 3L. Let N' ≥ N/(2L), V, V' be as in Lemma 13. Let V_1 = P_AV: t_{N'} → X_A, and let V'\_1 be the restriction of V' to X_A. Then

V'\_1V_1 = V'P_AV = id−V'P_{[N)∖A}V, and by (10.4) ‖V'P_{[N)∖A}V‖ ≤ C_4·2^l·C_4(1/q+1/L) ≤ 1/2.

So V'\_1V_1 is invertible in t_{N'}, and the norm of the inverse is ≤ 2. Hence V_1(V'\_1V_1)^{−1}V'\_1 is a projection of X_A onto V_1(t_{N'}), its norm is bounded by a constant that depends only on l, and V_1 is an isomorphism onto its range. So

(10.6) X_A ≃\_l t_{N'}⊕Y with some space Y.

*Replacing t_{N_−} by ℓ_∞^{N_−}.* Suppose N_− ≤ N' and N_− ≤ n. By (10.6) and Lemma 11(a)

X_A⊕t_{N_−} ≃\_l Y⊕t_{N'}⊕t_{N_−} ≃\_l Y⊕t_{N'}⊕ℓ_∞^{N_−} ≃\_l X_A⊕ℓ_∞^{N_−},

and t_{N_+} = t_{n+N_−} ≃ t_n⊕ℓ_∞^{N_−}. So (10.5) gives

(10.7) X_A⊕ℓ_∞^{N_−} ≃\_l t_n⊕ℓ_∞^{N_−}.

*Cancellation.* For n ≥ 2 we have t_n ≃ t_{⌈n/2⌉}⊕ℓ_∞^{⌊n/2⌋} by Lemma 10. Let λ_2(l) be a constant which is suitable for this isomorphism and for (10.7), and let K = K(λ_2(l)) be the number from Lemma 12. The numbers L, q_0, λ_2(l) and K depend only on l. Therefore we can choose q(l) ≥ q_0 and N_0(l) ≥ 3L such that for all q ≥ q(l) and all N ≥ N_0(l) we have n ≥ N/2 ≥ 2, 2^l(N/q+1) ≤ N/(2L), 2^l(N/q+1) ≤ n and K·2^l(N/q+1) ≤ ⌊n/2⌋. So for q = q(l) and N ≥ N_0(l) all conditions above are satisfied, and Lemma 12 with U = X_A, W = t_n, m = N_−, R = ⌊n/2⌋ gives X_A ≃\_l t_n. If N < N_0(l), then X_A and t_n are two spaces of the same dimension n < N_0(l), and they are N_0(l)-isomorphic. This finishes Step 1.

*Step 2. The general case.* For Q ∈ ℕ, Q ≥ 1, and b ∈ {0,…,Q−1} let N_b be the number of elements of [N)∩(b+Qℤ) = {b+Qj : 0 ≤ j < N_b}. The map b+Qj → j transforms D_i∩(b+Qℤ) into a set D_i^b ⊂ [N_b). If D_i is a residue class modulo q_i (in [N)), then D_i^b is empty or a residue class in [N_b) with the modulus q_i/gcd(q_i,Q). If D_i has at most one element, the same is true for D_i^b. We claim that there is Q ≤ q(l)^l such that for every i for which D_i is given as a residue class, the number q_i/gcd(q_i,Q) is 1 or ≥ q(l). We begin with Q = 1. If there is an i with 2 ≤ q_i/gcd(q_i,Q) < q(l), we replace Q by Q·q_i/gcd(q_i,Q), which is the least common multiple of q_i and Q. After this step q_i/gcd(q_i,Q) = 1 for this i, and this remains true in all later steps. So after at most l steps we have a number Q as required.

We fix this Q. Let A_b = A∩(b+Qℤ). The projections P_{[N)∩(b+Qℤ)}, b = 0,…,Q−1, have norm ≤ 1, and their sum is 1. So X_A ≃\_l ⊕\_bX_{A_b}, where the sum is over all b with A_b ≠ ∅. The space X_{A_b} is isometric to X_{A^b} with A^b = [N_b)∖(D_1^b∪…∪D_l^b). If A_b ≠ ∅, then no D_i^b is equal to [N_b), so all D_i^b which are residue classes modulo 1 are empty, and Step 1 gives X_{A_b} ≃\_l t_{|A_b|}. Since the number of the b is at most q(l)^l, Lemma 11(b) gives X_A ≃\_l ⊕\_bt_{|A_b|} ≃\_l t_n. ∎

**10.2 End of the proof of Theorem C.** Let E be an n-dimensional rotation invariant M-complemented subspace of X = A(𝔻²) or X = H^∞(𝔻²), n ≥ 1. By Theorem B there are s ≤ L(M,2), cosets C_i in ℤ² with finite sets C_i∩ℕ² ≠ ∅ and signs ε_i such that Σ_{i≤s}ε_iP_{C_i} is a projection of X onto E. By the remark at the end of Section 9, each C_i is a point or a coset of a group ℤ(p,−q) with p, q ≥ 1. As in the proof of Lemma 9 let Q_I, ∅ ≠ I ⊂ {1,…,s}, be the product of the P_{C_i}, i ∈ I, and the 1−P_{C_i}, i ∉ I. Then E is the direct sum of the spaces Q_IX with Σ_{i∈I}ε_i = 1 and Q_I ≠ 0, and the isomorphism constant depends only on s. [For I = ∅ we have m_I = 0.] Q_IX is the span of the monomials z^k with k ∈ A_I = (⋂\_{i∈I}C_i∖⋃\_{i∉I}C_i)∩ℕ². We fix I with A_I ≠ ∅. The set ⋂\_{i∈I}C_i is a point or a coset x+ℤv with v = (p,−q), p, q ≥ 1. If it is a point, then Q_IX is isometric to t_1. In the other case its intersection with ℕ² is of the form {x+jv : 0 ≤ j < N} with a suitable choice of x. The linear map with z^{x+jv} → e^{ijt} is an isometry of the span of these monomials onto t_N, because the maximum of |Σc_jz^{x+jv}| over the torus {|z_1| = |z_2| = 1} is max_t|Σc_je^{ijt}|. For i ∉ I the set {j ∈ [N) : x+jv ∈ C_i} is empty, or a point, or the intersection of [N) with a residue class. So Q_IX is isometric to a space X_A as in Lemma 14 with l ≤ s. By Lemma 14, Q_IX is isomorphic to t_{|A_I|} with a constant that depends only on s. Now Lemma 11(b) shows that E is isomorphic to t_n with a constant that depends only on s, that is, only on M. ∎

**10.3 Proof of Corollary D.** By Theorem C it suffices to consider E = t_n. (a) By Lemma 10 t_n ≃ t_{⌈n/2⌉}⊕ℓ_∞^{⌊n/2⌋} for n ≥ 2. We apply this s times (or until the first summand has the dimension 1) and get t_n ≃\_s t_{n'}⊕ℓ_∞^{n−n'} with n'−1 ≤ 2^{−s}(n−1). [Since ⌈n/2⌉−1 ≤ (n−1)/2.] Choose s with 2^{−s} ≤ (1−ϑ)/2. If n ≥ 2/(1−ϑ), then n−n' ≥ (1−2^{−s})(n−1) ≥ (1+ϑ)(n−1)/2 ≥ ϑn. If n < 2/(1−ϑ), we use that t_n is n-isomorphic to ℓ_∞^n.

(b) Let u: t_n → ℓ_∞^n be an isomorphism. By the Hahn–Banach theorem u has an extension ũ: C(𝕋) → ℓ_∞^n with ‖ũ‖ = ‖u‖. So u^{−1}ũ is a projection of C(𝕋) onto t_n. Averaging it over the translations of 𝕋 we get the projection Σc_je^{ijt} → Σ_{0≤j<n}c_je^{ijt}. So ‖u^{−1}‖‖u‖ ≥ ‖Σ_{0≤j<n}e^{ijt}‖\_{L¹} ≥ c log(n+1). In the other direction let uf = (f(2πj/n))\_{0≤j<n}. Then ‖u‖ ≤ 1, and f(t) = Σ_jf(2πj/n)n^{−1}Δ_n(t−2πj/n) for f ∈ t_n, where Δ_n(t) = Σ_{0≤k<n}e^{ikt}. Since |Δ_n(t)| ≤ min(n,π/|t|), ‖u^{−1}‖ ≤ C log(n+1). ∎

## 11. Proof of Theorem E

**11.1 The proof.** Let N ≥ 1 be an integer with 1+1/N ≤ M, q = 4N+1, τ_j = q^j and v_j = (τ_j,τ_j²,τ_j³) for j = 1,2,3,…, and let V = {v_1,v_2,…}. For m ≥ 1 let Ω_m be the set of all x ∈ ℝ³ with

(11.1) x_1 > 0,  τ_a²−2τ_ax_1+x_2 > −1  and  τ_a²x_1−2τ_ax_2+x_3 > −1  for a = 1,…,m.

For x ∈ Ω_0 and all real t we have t²−2tx_1+x_2 = (t−x_1)²+x_2−x_1² > −1 and t²x_1−2tx_2+x_3 = x_1(t−x_2/x_1)²+x_3−x_2²/x_1 > −1. So Ω_0 ⊂ Ω_m for all m ≥ 1. For x ∈ V we have x_2 = x_1² and x_1x_3 = x_2². So V ⊂ Ω_0.

*Claim.* Let n_1,…,n_m ∈ {−N,…,N} and x = Σ_{j≤m}n_jv_j ∈ Ω_m. Then exactly one of the numbers n_j is not 0, and it is equal to 1.

*Proof.* Note that NΣ_{j<a}τ_j < Nτ_a/(q−1) = τ_a/4. Since x_1 > 0, not all n_j are 0. Let a be the largest index with n_a ≠ 0. If n_a ≤ −1, then x_1 ≤ −τ_a+τ_a/4 < 0. So n_a ≥ 1. The numbers

(11.2) τ_a²−2τ_ax_1+x_2 = τ_a²−Σ_{j≤a}n_jτ_j(2τ_a−τ_j)  and  τ_a²x_1−2τ_ax_2+x_3 = Σ_{j≤a}n_jτ_j(τ_a−τ_j)²

are integers and by (11.1) > −1 (note that a ≤ m), so they are ≥ 0. If n_a ≥ 2, then the first one is ≤ τ_a²−2τ_a²+2τ_a·τ_a/4 < 0. So n_a = 1. Suppose that there are other indices j with n_j ≠ 0, and let b be the largest of them. So b < a and τ_b ≤ τ_a/5. If n_b ≥ 1, then the first number in (11.2) is −Σ_{j≤b}n_jτ_j(2τ_a−τ_j) ≤ −τ_b(2τ_a−τ_b)+2τ_a·τ_b/4 < 0. If n_b ≤ −1, then the second number is Σ_{j≤b}n_jτ_j(τ_a−τ_j)² ≤ −τ_b(τ_a−τ_b)²+τ_a²·τ_b/4 ≤ (−16/25+1/4)τ_a²τ_b < 0. Both are impossible. ∎

*The measures.* Let K_N(ϑ) = Σ_{|n|≤N}(1−|n|/(N+1))e^{inϑ} be the Fejér kernel. It is ≥ 0. Let W ⊂ V, and let ρ_m = ρ_{m,W} be the measure on 𝕋³ whose density with respect to the normalized Lebesgue measure is Π_jK_N(v_j·x), where the product is over all j ≤ m with v_j ∈ W. The numbers Σ_jn_jτ_j with n_j ∈ {−N,…,N} are different for different (n_j). [The difference of two of them is Σn'\_jτ_j with |n'\_j| ≤ 2N. If a is the largest index with n'\_a ≠ 0, then its absolute value is at least τ_a−2τ_a/4 > 0.] So ρ̂_m has at the point Σn_jv_j, where n_j = 0 if j > m or v_j ∉ W, the value Π_j(1−|n_j|/(N+1)), and at all other points of ℤ³ the value 0. Hence ρ_m is a probability measure, and by the claim

(11.3) (1+1/N)ρ̂_m is equal to 1 on W∩{v_1,…,v_m} and equal to 0 at all other points of Ω_m∩ℤ³.

For m → ∞ the numbers ρ̂_m(a) converge for every a ∈ ℤ³. So the measures ρ_m have a weak\* limit ρ_W, a probability measure. Let μ = (1+1/N)ρ_W. Then ‖μ‖ = 1+1/N ≤ M, and μ̂ = 1_W on Ω_0∩ℤ³ by (11.3).

*The number of cosets.* Let Ω' ⊂ ℝ³ be a set which contains balls of every radius R > 0. For example Ω_0 contains the ball with the radius R and the centre (t,2t²,8t³) if t is sufficiently large; so all sets Ω_m have this property, and also the set {x ∈ ℝ³ : (1,x) ∈ 𝒦_0}. Let W ⊂ V∩Ω', and suppose that 1_W = Σ_{i≤s}ε_i1_{C_i} on Ω'∩ℤ³ with cosets C_i in ℤ³ and ε_i ∈ {1,−1}. We show |W| ≤ 3s. Let g be the sum of those terms ε_i1_{C_i} for which C_i is a coset of a subgroup of finite index. There is Q ≥ 1 such that g is invariant under translations by Qℤ³. The other C_i are contained in planes. For large R a ball of radius R in Ω' contains at least cR³ points of every class modulo Q, with c > 0 independent of R; at most CR² lattice points of the ball are in the planes, and at most 2R+1 points of the ball belong to W, because the first coordinates of the points of W are different integers. So every class modulo Q contains a point of Ω'∩ℤ³ at which 1_W and all terms with C_i in a plane are 0. Hence g = 0. So the points of W are contained in the union of at most s planes. A plane contains at most three points of the curve {(t,t²,t³) : t ∈ ℝ}. So |W| ≤ 3s. With Ω' = Ω_0 this proves (a) for Ω_0.

*The cone 𝒦_0.* Let w_j = (1,τ_j,τ_j²,τ_j³). These points are in 𝒦_0∩ℤ⁴. If (1,x_1,x_2,x_3) ∈ 𝒦_0, then x_1² ≤ x_2 and x_2² ≤ x_1x_3, so (x_1,x_2,x_3) ∈ Ω_0. For W ⊂ V let κ_W be the product of the measure e^{iϑ}dϑ/2π on 𝕋 and the measure (1+1/N)ρ_W on 𝕋³. Then ‖κ_W‖ = 1+1/N ≤ M, and κ̂_W(k,x) = 0 for k ≠ 1, κ̂_W(1,x) = (1+1/N)ρ̂_W(x) for x ∈ ℤ³. So κ̂_W is on 𝒦_0∩ℤ⁴ equal to the indicator function of {1}×W. If this function is on 𝒦_0∩ℤ⁴ a signed sum of the indicator functions of s cosets in ℤ⁴, we consider the points with the first coordinate 1. The last paragraph with Ω' = {x ∈ ℝ³ : (1,x) ∈ 𝒦_0} gives s ≥ |W|/3. This proves the last assertion of (a), with the set {w_1,w_2,…} = {1}×V instead of V.

*Proof of (b).* We may assume D ≥ 3. Let m = ⌊(D−1)/2⌋, so m ≥ 1 and m ≥ (D−2)/2, and let W = {v_1,…,v_m}. The set Ω_m is an intersection of 2m+1 ≤ D open half-spaces, and by (11.3) the measure μ = (1+1/N)ρ_m satisfies ‖μ‖ ≤ M and μ̂ = 1_W on Ω_m∩ℤ³. By the paragraph on the number of cosets, with Ω' = Ω_m, at least m/3 cosets are necessary. So L(M,D) ≥ m/3 ≥ (D−2)/6.

For ℕ^D we consider the map h: ℤ³ → ℤ^D,

h(x) = (x_1−1, (τ_a²−2τ_ax_1+x_2)\_{a≤m}, (τ_a²x_1−2τ_ax_2+x_3)\_{a≤m}),

with one more coordinate 0 if D = 2m+2. We have h(x) = h(0)+A(x) with an injective homomorphism A, and for x ∈ ℤ³ we have h(x) ∈ ℕ^D if and only if x ∈ Ω_m. Let ψ(h(x)) = μ̂(x) for x ∈ ℤ³ and ψ = 0 outside h(ℤ³). Then ψ ∈ B(ℤ^D) and ‖ψ‖\_{B(ℤ^D)} = ‖μ‖ ≤ M. [Every function in B(A(ℤ³)) is the restriction of a function in B(ℤ^D) with the same norm. This we multiply by the indicator function of A(ℤ³), which has norm 1, and then we translate.] On ℕ^D the function ψ is the indicator function of the set Λ = {h(v_1),…,h(v_m)}. So ‖1_Λ‖\_\* ≤ M. If 1_Λ = Σ_{i≤s}ε_i1_{C_i} on ℕ^D, then 1_W = Σ_{i≤s}ε_i1_{h^{−1}(C_i)} on Ω_m∩ℤ³, and each set h^{−1}(C_i) is empty or a coset. So s ≥ m/3 ≥ (D−2)/6.

*Proof of (c).* Let w_j and κ = κ_V be as above. Then κ̂ is on S equal to the indicator function of {w_1,w_2,…}, since κ̂(0) = 0. We regard the functions in A_S as functions on 𝕋⁴. Then the convolution with κ is a projection of A_S, with norm ≤ M, onto the closed linear span Y of the functions z^{w_j}, j = 1,2,…. Y is rotation invariant. Let g = Σ_jc_jz^{w_j} be a finite sum, let ω_j = e^{iϑ_j} be such that c_jω_j = |c_j|, and let ρ be the measure on 𝕋³ with the density Π_jK_N(v_j·x−ϑ_j), where j runs through the indices of the sum. As above, ρ is a probability measure and ∫e^{iv_j·x}dρ(x) = ω_jN/(N+1). So Σ|c_j| = (1+1/N)∫Σ_jc_je^{iv_j·x}dρ(x) ≤ (1+1/N)‖g‖\_∞. Since ‖g‖\_∞ ≤ Σ|c_j|, Y is M-isomorphic to ℓ_1. With {v_1,…,v_n} instead of V we get n-dimensional subspaces. ∎

**11.2 The case M = 1.** Let g(a) = ∫χ(a)dν(χ) with ‖ν‖ ≤ 1. If g(a_0) = 1, then χ(a_0)dν(χ) = d|ν|(χ) and ‖ν‖ = 1. So g(a) = ∫χ(a−a_0)d|ν|(χ) for all a ∈ Δ, and g(a) = 1 if and only if χ(a−a_0) = 1 for |ν|-almost all χ. So the set of all a ∈ Δ with g(a) = 1 is empty or a coset. The same is true for −g. If g is integer-valued on P, it has there only the values −1, 0, 1. So g = 1_C−1_{C'} on P, where C and C' are cosets or empty.

**11.3 The question of Svensson.** Let ℝ^n_d be the group ℝ^n with the discrete topology. E. Svensson [Sv] proved in 1979: *if Ω ⊂ ℝ^n is a bounded open convex set, or more generally an open convex set which is an affine image of a product U×ℝ^l with a bounded set U, and if g ∈ B(ℝ^n_d) has values in ℤ on Ω, then there is a function g' ∈ B(ℝ^n_d) with values in ℤ on ℝ^n and g' = g on Ω.* This is his Theorem B. For open half-spaces he derives the same from a theorem of Kessler. He writes (p. 106): "It is conceivable that Ω in Theorem B can be allowed to be an arbitrary open convex subset of ℝ^n, but we cannot prove that." For n = 1 this is true by the theorems of Cohen, Kessler and Svensson. For n = 2 it is true by Theorem A(ii) with Δ = ℝ²_d and π(a) = a: take g' = Σε_i1_{C_i}. Then even ‖g'‖ ≤ L'(M), where M = max(1,‖g‖), and Ω can be any convex subset of ℝ². In the same way it is true for all convex cones in ℝ³ and their translates. For every n ≥ 3 there are open convex subsets of ℝ^n for which it is not true. Indeed, let V be as in the first part of Theorem E(a) for M = 2, and let μ be the measure from there with μ̂ = 1_V on Ω_0∩ℤ³. Let g(x,y) = μ̂(x) if x ∈ ℤ³ and y = 0 ∈ ℝ^{n−3}, and g(x,y) = 0 for all other points of ℝ³×ℝ^{n−3}. Then g ∈ B(ℝ^n_d), since ℤ³×{0} is a subgroup, and g is equal to the indicator function of V×{0} on the open convex set Ω_0×ℝ^{n−3}. If there were a function g' as in the theorem, then its restriction to ℤ³×{0} would be by (C) a finite signed sum of indicator functions of cosets, and it would be equal to 1_V on Ω_0∩ℤ³. This contradicts Theorem E(a).

---

Next part: [`NOTE-INTEGER-VALUED-TRANSFORMS-ON-CONVEX-SETS-3.md`](NOTE-INTEGER-VALUED-TRANSFORMS-ON-CONVEX-SETS-3.md) (Sections 12 to 14).
