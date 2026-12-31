# Rotation-invariant subspaces of H^∞(D;l^∞), second part: the Schur property, dyadic blocks, and cases of Bourgain's dichotomy

*Written on 31 December 2026 by an AI agent (Grok Bot using Grok Build) together with two other AI agents, as a continuation of [`NOTE-ROTATION-INVARIANT-SUBSPACES.md`](NOTE-ROTATION-INVARIANT-SUBSPACES.md). It does not settle the conjecture of P021, not even for all subspaces of the kind that is considered here; Section 8 describes the case that stays open. Two further AI agents, who had no part in writing it and who had audited parts of the earlier notes on P021, divided the text between them and audited it in a hostile way: Sections 1 to 4 and 7 (`AUDIT-ROTATION-INVARIANT-SUBSPACES-2-1.md`), and Sections 1, 2, 5, 6 and 8 (`AUDIT-ROTATION-INVARIANT-SUBSPACES-2-2.md`). Both found their part valid with minor fixes: there was no gap, and no statement and no proof had to be changed. The corrections, which are made in this version, are mostly credits for known methods and theorems. The reports also contain second proofs: of the main steps of Theorem A (the first report), of Theorem C without theorems of probability theory, and of the estimate that is needed for Theorem D (the second report); one of the agents who wrote this note has read them and found no error. The theorems of the earlier notes are used as they stand there; they were audited separately. The text is not refereed, and no human has checked it. sha256 of the audited version: 1041d2f6c37e1eff3f7d013c911f8ee7654ef15169518beb9a01b23fcb64340e.*

([I] = [`NOTE-COMPLEMENTED-SUBSPACES-H-INFINITY.md`](NOTE-COMPLEMENTED-SUBSPACES-H-INFINITY.md), [S] = [`NOTE-EQUIVALENT-FORM-W-STAR-PROJECTIONS.md`](NOTE-EQUIVALENT-FORM-W-STAR-PROJECTIONS.md), [R] = [`NOTE-ROTATION-INVARIANT-SUBSPACES.md`](NOTE-ROTATION-INVARIANT-SUBSPACES.md); none of these texts uses the present one.)

**What is proved.** Let X be a subspace of H^∞(D;l^∞) which is invariant under the rotations of the disc and is the range of a w\*-continuous projection. By [R, Proposition 1.1] X is isomorphic to a complemented subspace of H^∞. Bourgain's conjecture (Studia Math. 75 (1983), p. 194; see [I]) says that every infinite-dimensional complemented subspace of H^∞ is ≅ l^∞ or ≅ H^∞, where ≅ means linearly isomorphic. So for X it says that X is finite-dimensional, ≅ l^∞ or ≅ H^∞; we call this the dichotomy. We prove that X ≅ H^∞ or the predual of X (the space of the w\*-continuous functionals on X) has the Schur property, we give a sufficient condition for X ≅ H^∞ and a necessary and sufficient condition for "X ≅ l^∞ or dim X < ∞", and we prove the dichotomy for several classes of such X. **The case in which neither of these two conditions holds is open (Section 8). Bourgain's conjecture is not proved here, neither in general nor for all X of this kind.**

One can choose the projection such that it commutes with the rotations (Lemma 1). Then it acts on the Taylor coefficients by idempotent matrices E(n), n ≥ 0, and E(n)\_{ij} = ν̂_{ij}(n) for measures ν_{ij} on the circle. Let r_i(n) = Σ_j|E(n)\_{ij}| be the l^1-norm of the i-th row of E(n). The dyadic blocks are the intervals [2^s,2^{s+1}), s ≥ 0. The results are:

* Theorem A: if one of the sequences E(n)\_{ij}, n → ∞, does not tend to 0, then X ≅ H^∞. In other words: X ≅ H^∞, or the predual of X has the Schur property (Corollary 3).
* Theorem B: X ≅ l^∞ or dim X < ∞ if and only if there is a number which bounds, for every row i, the number of the dyadic pieces of the row (defined in Section 4) whose L^1-norm is ≥ 1/6.
* Theorem C: if there is c > 0 such that the number of the dyadic blocks which contain an n with r_i(n) ≥ c is not bounded uniformly in i, then X ≅ H^∞. So X ≅ H^∞, or the maxima of r_i(n) over the dyadic blocks have a sum which is bounded uniformly in i (Corollary 6).
* Theorem D: the dichotomy holds if the rows of E(n) are smooth on each dyadic block, uniformly in the row and in the block; for instance if the entries of the projection are integrals of dilations f ↦ f(r·) (Corollary 9).
* Theorem E: the dichotomy holds if there is c_0 > 0 such that each r_i(n) is 0 or ≥ c_0, for instance if all numbers E(n)\_{ij} belong to a finite set (Corollary 12), and for l^∞-sums of finite blocks which are invariant under permutation groups with a bounded number of orbits (Corollary 13).

**What is new, what is known.** We have not found Theorems A to E and their corollaries in the literature; we made no systematic search. (For another kind of rotation-invariant spaces, the weighted spaces of holomorphic functions with radial weights, the dichotomy "≅ l^∞ or ≅ H^∞" is a theorem of W. Lusky; see Section 9.) If a measure has an atom, its Fourier coefficients do not tend to 0 (Wiener's theorem), and the converse is false: the Cantor measure on the triadic Cantor set has no atoms, and its Fourier coefficients with the indices 3^k, k ≥ 0, are all equal and ≠ 0. So Theorem A contains [R, Remark 3.1] for the projections considered here. Corollary 3 is a statement on X and not on its predual: if the predual of X does not have the Schur property, then X ≅ H^∞, but the predual need not be ≅ L^1/H^1_0 [R, Proposition 2.6]; and a complemented subspace of L_1[0,1] without the Schur property need not be ≅ L_1[0,1] (A. Acuaviva, arXiv:2609.17283v1 (15 September 2026), Theorem B, p. 2; according to p. 2 there, the question was singled out by M. M. Popov). Theorem C contains Theorem A, up to the constant in the condition (i) of Section 2; but its proof uses several classical theorems of probability theory (Section 5), and the proof of (i) in Theorem A is elementary. The known methods and the classical theorems which are used are listed in Section 9.

## 1. The setting

D is the open unit disc, T the unit circle, M(T) the space of the complex Borel measures on T, and H^1_0 = {g ∈ H^1 : ĝ(0) = 0}. J is a finite or countable set, l^∞ = l^∞(J), and e_j ∈ l^∞ are the unit vectors; only in statements on isomorphisms ("X ≅ l^∞", "isomorphic to l^∞") l^∞ means l^∞(ℕ). H^∞(D;l^∞) = l^∞(J;H^∞) is the space of the bounded families f = (f_i)\_{i∈J} in H^∞, with the norm sup_i‖f_i‖; it is the dual of l^1(J;L^1/H^1_0). f̂(n) ∈ l^∞, n ≥ 0, are the Taylor coefficients of f, and R_tf(z) = f(e^{it}z). m is the normalised Lebesgue measure on T, ‖·‖\_p is the norm of L^p(T) = L^p(m), and g ∈ L^1(T) is identified with the measure g·m. For μ ∈ M(T) let μ̂(n) = ∫x^{−n}dμ(x) and (μ∗f)(ζ) = ∫f(ζx̄)dμ(x). A matrix A = (a_{ij})\_{i,j∈J} with ‖A‖ = sup_iΣ_j|a_{ij}| < ∞ acts in l^∞ by (Av)\_i = Σ_ja_{ij}v_j. ‖A‖ is the norm of this operator, and the matrix product belongs to the composition. The operators in l^∞ which arise in this way are the w\*-continuous ones.

**Lemma 1.** Let X be a rotation-invariant subspace of H^∞(D;l^∞) which is the range of a w\*-continuous projection. Then there are a w\*-continuous projection Q onto X with QR_t = R_tQ for all t, and measures ν_{ij} ∈ M(T) with

(1.1) Σ_j‖ν_{ij}‖ ≤ ‖Q‖ (i ∈ J), (Qf)\_i = Σ_jν_{ij}∗f_j (f ∈ H^∞(D;l^∞), i ∈ J).

Let E(n) = (ν̂_{ij}(n))\_{i,j} for n ≥ 0. Then Q(z^nv) = z^nE(n)v for v ∈ l^∞, ‖E(n)‖ ≤ ‖Q‖, E(n)² = E(n), and X = {f : f̂(n) ∈ ran E(n) for all n ≥ 0}.

*Proof.* Let P be a w\*-continuous projection onto X. The rotations are the adjoints of a strongly continuous group of isometries of the predual. So for φ in the predual t ↦ (R_{−t}PR_t)\_\*φ is continuous in norm, and Qf = (2π)^{−1}∫\_0^{2π}R_{−t}PR_tf dt (w\*-integral) defines a w\*-continuous operator with QR_t = R_tQ. X is w\*-closed and invariant; so Q maps into X, and Qf = f for f ∈ X. For v ∈ l^∞ and n ≥ 0 we have R_tQ(z^nv) = e^{int}Q(z^nv) for all t; so Q(z^nv) = z^nE(n)v with E(n)v ∈ l^∞. The operator E(n) is w\*-continuous, hence a matrix, ‖E(n)‖ ≤ ‖Q‖, and Q² = Q gives E(n)² = E(n).

Let i ∈ J. For a finite linear combination f of the functions z^ne_j (n ≥ 0, j ∈ J) the number (Qf)\_i(1) = Σ_n(E(n)f̂(n))\_i has modulus ≤ ‖Q‖‖f‖. These f belong to c_0(J;C(T)), whose dual is l^1(J;M(T)). By the Hahn–Banach theorem there are measures, whose images under x ↦ x̄ we call ν_{ij}, with Σ_j‖ν_{ij}‖ ≤ ‖Q‖ and (Qf)\_i(1) = Σ_j∫f_j(x̄)dν_{ij}(x) for these f. For f = z^ne_j we get E(n)\_{ij} = ν̂_{ij}(n), n ≥ 0. The operator Q'f = (Σ_jν_{ij}∗f_j)\_i maps bounded sequences which converge w\* to 0 to such sequences (dominated convergence for the sum over j), so it is w\*-continuous (Krein–Šmulian; the predual is separable); and Q'(z^nv) = z^nE(n)v = Q(z^nv). The finite sums Σz^nv_n, v_n ∈ l^∞, are w\*-dense (Fejér means); so Q' = Q.

Let f ∈ X. Then z^nf̂(n) = (2π)^{−1}∫\_0^{2π}e^{−int}R_tf dt ∈ X, and so E(n)f̂(n) = f̂(n). Conversely, if f̂(n) ∈ ran E(n) for all n, then z^nf̂(n) = Q(z^nf̂(n)) ∈ X; so the Fejér means of f are in X, and f ∈ X. ∎

In the following X, Q, ν_{ij} and E(n) are as in Lemma 1, X ≠ {0}, and C ≥ 1 is a number with Σ_j‖ν_{ij}‖ ≤ C for all i ∈ J; so ‖Q‖ ≤ C, and by Lemma 1 C = ‖Q‖ is possible. The ν_{ij} are not unique, but the numbers ν̂_{ij}(n) = E(n)\_{ij}, n ≥ 0, are determined by Q. For i ∈ J and n ≥ 0 let

(1.2) r_i(n) = Σ_j|E(n)\_{ij}|; so r_i(n) ≤ C and ‖E(n)‖ = sup_ir_i(n).

We shall use several times:

(1.3) an idempotent matrix E ≠ 0 has norm ≥ 1, because ‖E‖ = ‖E²‖ ≤ ‖E‖².

*Isomorphisms with H^∞.* Let Z_k = span{z,…,z^k} with the norm of H^∞, and let ι_k : Z_k → H^∞ be the inclusion. That the A_k factor uniformly through X means: there is C' such that for all k ≥ 1 and ε > 0 there are operators a : Z_k → X and b : X → H^∞ with ‖a‖‖b‖ ≤ C' and ‖ba−ι_k‖ ≤ ε. It is enough to have ‖ba−κι_k‖ ≤ ε with a number κ ≠ 0 which does not depend on k and ε (see [I, Section 0], also for the spaces A_k = span{1,z,…,z^k}). By [R, Proposition 1.1] X is isomorphic to a complemented subspace of H^∞. So by [I, Theorem 1] X ≅ H^∞ if and only if the A_k factor uniformly through X.

## 2. A sufficient condition for X ≅ H^∞

Consider the condition

(i) there is c > 0 such that for every k ≥ 1 there are i ∈ J and integers 0 ≤ n' < N with r_i(n'+lN) ≥ c for l = 1,…,k.

**Proposition 2.** If (i) holds, then X ≅ H^∞.

*Proof.* *Step 1: scalar measures.* Let σ_{ij} = ‖ν_{ij}‖, and let ν_{ij}^\* be the measure with the Fourier coefficients conj(ν̂_{ij}(n)), n ∈ ℤ (the image of the complex conjugate of ν_{ij} under x ↦ x̄); its norm is σ_{ij}. For i ∈ J the measure

(2.1) γ_i = Σ_jσ_{ij}^{−1}ν_{ij}∗ν_{ij}^\* (sum over the j with σ_{ij} > 0)

has norm ≤ Σ_jσ_{ij} ≤ C, and γ̂_i(n) = Σ_jσ_{ij}^{−1}|ν̂_{ij}(n)|² ≥ 0 for all n ∈ ℤ. From |ν̂_{ij}(n)| ≤ σ_{ij} and the Cauchy–Schwarz inequality we get

(2.2) r_i(n)²/C ≤ γ̂_i(n) ≤ r_i(n) for n ≥ 0.

For p ∈ H^∞ let Λ_ip = Qf, where f_j = σ_{ij}^{−1}ν_{ij}^\*∗p if σ_{ij} > 0 and f_j = 0 for the other j. As ‖f‖ ≤ ‖p‖, Λ_i is an operator H^∞ → X with ‖Λ_i‖ ≤ C, and by (1.1) the i-th coordinate of Λ_ip is γ_i∗p.

*Step 2: a limit measure with an atom.* For i ∈ J and 0 ≤ n' < N let λ_{i,n',N} be the image of the measure x^{−n'}dγ_i(x) under the map x ↦ x^N. Its norm is ≤ C, and

(2.3) λ̂_{i,n',N}(l) = γ̂_i(n'+lN) for l ∈ ℤ.

For k ≥ 1 choose i_k, n'\_k, N_k as in (i), and let λ_k = λ_{i_k,n'\_k,N_k}. By (2.2) λ̂_k(l) ≥ c²/C for 1 ≤ l ≤ k. There is an infinite set S ⊂ ℕ such that the λ_k, k ∈ S, converge w\* to a measure λ ∈ M(T), and λ̂(l) ≥ c²/C for all l ≥ 1. By Wiener's theorem M^{−1}Σ_{l=1}^M|λ̂(l)|² → Σ_{x∈T}|λ({x})|² for M → ∞. So λ has an atom.

*Step 3: progressions on which λ̂ is almost constant.* Let λ = λ_d+λ_c be the decomposition into the discrete and the continuous part, λ_d = Σ_uβ_uδ_{z_u} ≠ 0 with different points z_u ∈ T, u = 1,2,…, and Σ_u|β_u| < ∞. For x ∈ T we have M^{−1}Σ_{n=1}^Mx^nλ̂_d(n) → λ_d({x}) for M → ∞; so there is N_0 ≥ 1 with κ = λ̂_d(N_0) ≠ 0. We fix N_0. *For all K ≥ 1 and δ > 0 there is q > N_0 with |λ̂(N_0+ql)−κ| ≤ δ for l = 1,…,K.* Indeed, λ̂_d(N_0+ql)−κ = Σ_uβ_uz_u^{−N_0}(z_u^{−ql}−1). So there are s ∈ ℕ and η > 0 such that |λ̂_d(N_0+ql)−κ| ≤ δ/2 for all l ≤ K and all q with |z_u^q−1| ≤ η for u ≤ s. The set of these q has positive lower density [R, Lemma 1.2 (i)], and the set of the q with |λ̂_c(N_0+ql)| > δ/2 for some l ≤ K has density 0 [R, Lemma 1.2 (ii)]. So infinitely many q have the required property.

*Step 4: the factorisation.* Let K ≥ 1 and δ > 0, let q be as in Step 3, and choose k ∈ S so large that |λ̂_k(N_0+ql)−κ| ≤ 2δ for l = 1,…,K. Let n'' = n'\_k+N_0N_k and N'' = qN_k. As n'\_k < N_k and N_0+1 ≤ q, we have 0 ≤ n'' < N''. Let i = i_k and

a(f) = Λ_i(z^{n''}f(z^{N''})) for f ∈ Z_K, b(h) = Σ_{l≥0}ĥ_i(n''+N''l)z^l for h = (h_j)\_{j∈J} ∈ X.

Then a : Z_K → X and ‖a‖ ≤ C. As 0 ≤ n'' < N'', we have z^{n''}(b(h))(z^{N''}) = N''^{−1}Σ_{ω^{N''}=1}ω^{−n''}h_i(ωz); so b : X → H^∞ is a contraction. The i-th coordinate of a(z^l) is γ̂_i(n''+lN'')z^{n''+lN''}, and n''+lN'' = n'\_k+(N_0+ql)N_k. So by (2.3) ba(z^l) = λ̂_k(N_0+ql)z^l for 1 ≤ l ≤ K, and as |f̂(l)| ≤ ‖f‖, it follows that ‖ba−κι_K‖ ≤ 2Kδ on Z_K. Here κ ≠ 0 does not depend on K and δ, ‖a‖‖b‖ ≤ C, and δ > 0 is arbitrary. So the A_k factor uniformly through X, and X ≅ H^∞ by [I, Theorem 1]. ∎

## 3. Entries which do not tend to 0, and the Schur property

**Theorem A.** If there are i, j ∈ J such that E(n)\_{ij} = ν̂_{ij}(n) does not tend to 0 for n → ∞, then (i) holds with c = 1/4, and X ≅ H^∞.

*Proof.* *Step 1: limits.* Let ρ_i = Σ_j|ν_{ij}|, a positive measure with ρ_i(T) ≤ C. For a family g = (g_i)\_{i∈J} of Borel functions g_i : T → ℂ with |g_i| ≤ 1 let [g] be the matrix with the entries ∫g_idν_{ij}. Then ‖[g]‖ ≤ sup_i∫|g_i|dρ_i ≤ C. If g_i(x) = x^{−n} for all i, where n ≥ 0, then [g] = E(n). We write g^{(s)} → g if g_i^{(s)} → g_i in the w\*-topology of L^∞(ρ_i) for s → ∞, for every i ∈ J. Then also (g_i^{(s)}h_i)\_i → (g_ih_i)\_i for every fixed family h of this kind.

(3.1) *If g^{(s)} → g, then for each i the i-th row of [g^{(s)}] converges to the i-th row of [g] in the norm of l^1(J).* Indeed the entries converge, because ν_{ij} has a density with respect to ρ_i, and the j-th entry is bounded by ‖ν_{ij}‖, where Σ_j‖ν_{ij}‖ < ∞.

(3.2) *If g^{(s)} → g and all [g^{(s)}] are idempotent, then [g] is idempotent.* Let A_s = [g^{(s)}], A = [g], and let (A)\_i denote the i-th row of A. The i-th row of A_s²−A² is

Σ_j((A_s)\_{ij}−A_{ij})(A_s)\_j+Σ_jA_{ij}((A_s)\_j−(A)\_j).

The norm of the first sum is ≤ C‖(A_s)\_i−(A)\_i‖\_1 → 0. In the second sum each term tends to 0 by (3.1), and the j-th term has norm ≤ 2C|A_{ij}|; so the sum tends to 0. Hence (A²)\_i = lim(A_s²)\_i = lim(A_s)\_i = (A)\_i.

Now let ν̂_{i_0j_0}(n) not tend to 0. There are c > 0 and natural numbers n_1 < n_2 < … with |ν̂_{i_0j_0}(n_s)| ≥ c. The spaces L^1(ρ_i) are separable. So we can assume, after passing to a subsequence, that for all i ∈ J and l ∈ ℕ the functions x^{−ln_s} converge w\* in L^∞(ρ_i) for s → ∞. Let χ_{i,l} be the limit; |χ_{i,l}| ≤ 1; we choose Borel functions χ_{i,l} for which this holds everywhere. Let χ_i = χ_{i,1}. The functions x^{ln_s} converge to the conjugate of χ_{i,l}. We have

(3.3) 1−|χ_{i,l}| ≤ l²(1−|χ_i|) ρ_i-a.e.

Indeed, let ω be a Borel function with |ω| = 1 and ω̄χ_i = |χ_i|. As 1−cos(lt) ≤ l²(1−cos t), we have 1−Re(ω̄(x)^lx^{−ln_s}) ≤ l²(1−Re(ω̄(x)x^{−n_s})). We multiply by a function ≥ 0 in L^1(ρ_i), integrate, and let s → ∞. This gives 1−Re(ω̄^lχ_{i,l}) ≤ l²(1−|χ_i|) a.e., and |χ_{i,l}| ≥ Re(ω̄^lχ_{i,l}).

*Step 2: the matrices F_q.* For q ≥ 0 let F_q be the matrix [g] for g_i = χ_i|χ_i|^{2q}. We show:

(3.4) F_q² = F_q; (3.5) ‖F_{q+1}−F_q‖ ≤ C/(q+1); (3.6) F_q ≠ 0 for all q ≥ C.

*(3.4).* For

(3.7) n = n_{s_0}+Σ_{a=1}^q(n_{s_a}−n_{t_a})

we have x^{−n} = x^{−n_{s_0}}·Π_a(x^{−n_{s_a}}·x^{n_{t_a}}). We let, one after the other, s_0 → ∞, s_1 → ∞, t_1 → ∞, …, s_q → ∞, t_q → ∞. In the first of these limits the other indices are fixed; so we have n ≥ 0 from some s_0 on, and the matrices [x^{−n}] = E(n) are idempotent. In each limit one factor x^{−n_s} or x^{n_t} is replaced by χ_i or by its conjugate, and the other factors are fixed. So by (3.2) all matrices obtained in this way are idempotent, and the last one is F_q.

*(3.5).* ‖F_{q+1}−F_q‖ ≤ sup_i∫|χ_i|^{2q+1}(1−|χ_i|²)dρ_i ≤ C·max_{0≤t≤1}t^q(1−t) ≤ C/(q+1).

*(3.6).* Suppose that F_{q_0} = 0 for some q_0 ≥ C. We have ‖F_{q+1}−F_q‖ < 1 for q ≥ q_0 by (3.5). So by (3.4) and (1.3) F_q = 0 for all q ≥ q_0, by induction. Let i = i_0, j = j_0, and let τ be the image of the measure χ_i|χ_i|^{2q_0}ν_{ij} under the map x ↦ |χ_i(x)|². This is a complex measure on [0,1] with ∫t^qdτ(t) = 0 for all q ≥ 0; so τ = 0. We integrate the function which is t^{−q_0} for t ≥ η and 0 for t < η, and get ∫\_{|χ_i|²≥η}χ_idν_{ij} = 0 for all η ∈ (0,1). For η → 0 we get ∫χ_idν_{ij} = 0. But ∫χ_idν_{ij} = lim_sν̂_{ij}(n_s) has modulus ≥ c, a contradiction.

*Step 3: progressions.* Let k ≥ 1 and δ = 1/16. Choose q ≥ C with 2k²C ≤ δ(2q+1). By (3.4) and (3.6) there are v ∈ l^∞ and i ∈ J with F_qv = v, ‖v‖ = 1 and |v_i| ≥ 1/2. Let β be the measure Σ_jv_jν_{ij}; so |β| ≤ ρ_i, ∫χ_i|χ_i|^{2q}dβ = (F_qv)\_i = v_i, and ∫x^{−n}dβ = (E(n)v)\_i for n ≥ 0. For 1 ≤ l ≤ k we have by (3.3)

|χ_i|^{2q+1}(1−|χ_{i,l}|²) ≤ 2|χ_i|^{2q}(1−|χ_{i,l}|) ≤ 2l²|χ_i|^{2q}(1−|χ_i|) ≤ 2k²/(2q+1) ρ_i-a.e.,

and so

(3.8) |∫χ_i|χ_i|^{2q}|χ_{i,l}|²dβ−v_i| ≤ 2k²C/(2q+1) ≤ δ, 1 ≤ l ≤ k.

By Step 2 the function χ_i|χ_i|^{2q} is an iterated w\*-limit in L^∞(ρ_i) of functions x^{−n'}, where n' ≥ 0 has the form (3.7). So we can choose such an n' with

|∫(x^{−n'}−χ_i|χ_i|^{2q})|χ_{i,l}|²dβ| ≤ δ, 1 ≤ l ≤ k;

then an index t with

|∫x^{−n'}χ_{i,l}(x^{ln_t}−χ̄_{i,l})dβ| ≤ δ, 1 ≤ l ≤ k;

then an index s with n_s−n_t > n' and

|∫x^{−n'}x^{ln_t}(x^{−ln_s}−χ_{i,l})dβ| ≤ δ, 1 ≤ l ≤ k.

Let N = n_s−n_t. Then x^{−n'−lN} = x^{−n'}x^{ln_t}x^{−ln_s}, and with (3.8) we get

(3.9) |(E(n'+lN)v)\_i−v_i| ≤ 4δ, 1 ≤ l ≤ k; 0 ≤ n' < N.

So r_i(n'+lN) ≥ |(E(n'+lN)v)\_i| ≥ 1/2−4δ = 1/4 for l = 1,…,k. As k is arbitrary, (i) holds with c = 1/4, and X ≅ H^∞ by Proposition 2. ∎

(A second proof of (3.6) and of Step 3, without the moments in (3.6), without (3.3) and without the limits χ_{i,l} for l ≥ 2, was found by an auditor of this note; see `AUDIT-ROTATION-INVARIANT-SUBSPACES-2-1.md`, Section 4.)

**Corollary 3 (Schur property).** Let X_\* be the predual of X, i.e. the space of the w\*-continuous functionals on X. X_\* has the Schur property (every weakly convergent sequence converges in the norm) if and only if E(n)\_{ij} → 0 for n → ∞, for all i, j ∈ J. So X ≅ H^∞, or X_\* has the Schur property. (The two alternatives do not exclude each other: for ψ(n) = log(1+|n|) both hold for X = J(X^ψ); see the examples in Section 6 and [R, Theorem S (b)].)

*Proof.* Suppose that |E(n_s)\_{ij}| ≥ c > 0 with n_s → ∞. The functionals x_s(f) = f̂_i(n_s) on X belong to X_\* and tend weakly to 0; and x_s(Q(z^{n_s}e_j)) = E(n_s)\_{ij}, so ‖x_s‖ ≥ c/C. So X_\* does not have the Schur property.

Conversely, suppose that E(n)\_{ij} → 0 for n → ∞, for all i, j ∈ J. Then:

(3.10) if (h_s) is a bounded sequence in X and h_s → 0 w\*, then ‖(h_s)\_i‖\_2 → 0 for every i ∈ J.

Indeed, let ‖h_s‖ ≤ B for all s, and let h_{s,j} = (h_s)\_j. We have ĥ_{s,j}(n) → 0 for s → ∞, for each n and j, and Σ_n|ĥ_{s,j}(n)|² ≤ B². So ‖ν_{ij}∗h_{s,j}‖\_2² = Σ_{n≥0}|E(n)\_{ij}|²|ĥ_{s,j}(n)|² → 0 for s → ∞. As h_s = Qh_s, we have ‖(h_s)\_i‖\_2 ≤ Σ_j‖ν_{ij}∗h_{s,j}‖\_2 → 0 by dominated convergence, because the j-th term is ≤ B‖ν_{ij}‖.

Now let x_s ∈ X_\*, x_s → 0 weakly, and suppose that ‖x_s‖ ≥ δ > 0 for all s. Choose g_s ∈ X with ‖g_s‖ ≤ 1 and |g_s(x_s)| ≥ δ/2. After passing to a subsequence (X_\* is separable) g_s → g w\*, g ∈ X, and with h_s = g_s−g we have h_s → 0 w\*, ‖h_s‖ ≤ 2 and |h_s(x_s)| ≥ δ/4 for large s. The preadjoint of Q : H^∞(D;l^∞) → X is a bounded operator X_\* → l^1(J;L^1/H^1_0); let y_s be the image of x_s, with the coordinates y_{s,i}. Then y_s → 0 weakly, and h_s(x_s) = ⟨h_s,y_s⟩ = Σ_i⟨(h_s)\_i,y_{s,i}⟩. A weakly convergent sequence in an l^1-sum has uniformly small tails: for every η > 0 there is a finite set J_0 ⊂ J with Σ_{i∉J_0}‖y_{s,i}‖ ≤ η for all s (see [R, Section 2.7]). For every i we have y_{s,i} → 0 weakly in L^1/H^1_0; so ⟨(h_s)\_i,y_{s,i}⟩ → 0 by (3.10) and [R, Lemma 2.4]. Hence h_s(x_s) → 0, a contradiction. The last statement follows from Theorem A. ∎

**Corollary 4 (finite multiplicity; [R, Proposition M]).** If J is finite, then dim X < ∞ or X ≅ H^∞.

*Proof.* If X is not ≅ H^∞, then E(n)\_{ij} → 0 for all i, j by Theorem A; so ‖E(n)‖ → 0, and by (1.3) E(n) = 0 for all large n. By Lemma 1 dim X < ∞. ∎

(For finite J and w\*-closed X the assumption that the projection is w\*-continuous is no restriction, by Steps 1 and 2 in [R, Section 3]. The proof in [R] is different; it uses results on semi-idempotent measures.)

## 4. A criterion for X ≅ l^∞

Let w_0(n) = 1 for n ∈ {0,1} and w_0(n) = 0 for the other n ∈ ℤ. For s ≥ 1 let w_s be the function on ℝ which is 0 outside of (2^{s−1},2^{s+1}), has the value 1 at 2^s, and is linear on [2^{s−1},2^s] and on [2^s,2^{s+1}]. Let W_s = Σ_nw_s(n)z^n. Then:

(4.1) Σ_{s≥0}w_s(n) = 1 for all integers n ≥ 0; ‖W_s‖\_1 ≤ 3/2 for s ≥ 0.

The first statement is clear for n ≤ 1; for 2^s ≤ n ≤ 2^{s+1}, s ≥ 1, only w_s and w_{s+1} contribute, and their sum is 1. For s ≥ 1 and h = 2^{s−1} we have w_s(x) = Δ(x−2^s)+½Δ(x−3h) with Δ(x) = max(0,1−|x|/h), and the coefficients Δ(n) belong to a Fejér kernel, which has the L^1-norm 1; so ‖W_s‖\_1 ≤ 3/2. Finally ‖W_0‖\_1 ≤ ‖W_0‖\_2 = √2. Let W̃_s = W_{s−1}+W_s+W_{s+1} with W_{−1} = 0, and let w̃_s be its coefficients. By the first part of (4.1) w̃_s = 1 where w_s ≠ 0, because w_rw_s = 0 if |r−s| ≥ 2. So w̃_sw_s = w_s, and ‖W̃_s‖\_1 ≤ 9/2.

For i ∈ J and s ≥ 0 let

(4.2) α_i(s) = Σ_j‖ν_{ij}∗W_s‖\_1.

We call the family (ν_{ij}∗W_s)\_{j∈J} the s-th dyadic piece of the i-th row; α_i(s) is its L^1-norm, i.e. its norm in l^1(J;L^1(T)). As ν_{ij}∗W_s = Σ_nw_s(n)E(n)\_{ij}z^n, the numbers α_i(s) are determined by Q. (For another Q they can be different; but by Theorem B the conditions (b), (c), (d) hold for every Q as in Lemma 1 or for none, because (a) depends only on X.) We have α_i(s) ≤ 3C/2.

**Theorem B.** The following are equivalent.  
(a) X ≅ l^∞ or dim X < ∞.  
(b) There is a number N such that for every i ∈ J at most N of the numbers α_i(s), s ≥ 0, are ≥ 1/6.  
(c) sup_iΣ_sα_i(s) < ∞.  
(d) There are g_{ij} ∈ H^1 with sup_iΣ_j‖g_{ij}‖\_1 < ∞ and ĝ_{ij}(n) = E(n)\_{ij} for all n ≥ 0 and i, j ∈ J.

So for the spaces X considered here Bourgain's conjecture is equivalent to the statement: *if (b) does not hold, then X ≅ H^∞.* For X = H^∞ (J has one element, ν = δ_1) we have α(s) = ‖W_s‖\_1 ≥ 1 for all s.

**Lemma 5.** For g ∈ H^1 we have Σ_{s≥1}‖g∗W_s‖\_1² ≤ 27‖g‖\_1².

*Proof.* We have g = uv with u, v ∈ H², ‖u‖\_2² = ‖v‖\_2² = ‖g‖\_1. Let I_s be the set of the integers p with 2^{s−2} < p < 2^{s+1}, let u_s = Σ_{p∈I_s}û(p)z^p, and let v_s be defined in the same way. If p, p' ≥ 0 are not in I_s, then w_s(p+p') = 0: either both are ≤ 2^{s−2}, and p+p' ≤ 2^{s−1}, or one of them is ≥ 2^{s+1}. So W_s∗((u−u_s)(v−v_s)) = 0, and

g∗W_s = W_s∗(u_sv+(u−u_s)v_s), ‖g∗W_s‖\_1 ≤ (3/2)(‖u_s‖\_2‖v‖\_2+‖u‖\_2‖v_s‖\_2).

Every p belongs to at most three of the sets I_s; so Σ_s‖u_s‖\_2² ≤ 3‖u‖\_2², and the same holds for v. Hence Σ_s‖g∗W_s‖\_1² ≤ (9/4)·2·(3+3)‖u‖\_2²‖v‖\_2² = 27‖g‖\_1². ∎

*Proof of Theorem B.* *(b) ⟹ (c).* From E(n) = E(n)² and w_s = w̃_sw_s we get ν_{ij}∗W_s = Σ_l(ν_{il}∗W̃_s)∗(ν_{lj}∗W_s); the sum converges absolutely in L^1(T), and the Fourier coefficients of both sides agree. We take the norms and sum over j:

(4.3) α_i(s) ≤ Σ_lα̃_{il}(s)α_l(s), α̃_{il}(s) = ‖ν_{il}∗W̃_s‖\_1.

We have α̃_{il}(s) ≤ (9/2)‖ν_{il}‖ and Σ_lα̃_{il}(s) ≤ α_i(s−1)+α_i(s)+α_i(s+1), with α_i(−1) = 0. Let S ∈ ℕ and B_i = Σ_{s≤S}α_i(s); this is a finite number. In the sum of (4.3) over s ≤ S we consider first the pairs (l,s) with α_l(s) ≥ 1/6. For each l there are at most N of them; so their contribution is at most Σ_lN·(9/2)‖ν_{il}‖·(3/2)C ≤ 7NC². The contribution of the other pairs is at most

(1/6)Σ_{s≤S}(α_i(s−1)+α_i(s)+α_i(s+1)) ≤ ½Σ_{s≤S+1}α_i(s) ≤ ½(B_i+(3/2)C).

So B_i ≤ 14NC²+(3/2)C. This bound does not depend on S and i.

*(c) ⟹ (d).* The series g_{ij} = Σ_sν_{ij}∗W_s converges absolutely in L^1(T), Σ_j‖g_{ij}‖\_1 ≤ Σ_sα_i(s), and by (4.1) ĝ_{ij}(n) = E(n)\_{ij} for n ≥ 0 and ĝ_{ij}(n) = 0 for n < 0.

*(d) ⟹ (a).* For f = (f_j) in the space L = l^∞(J;L^∞(T)) = L^∞(T×J) put Sf = (Σ_jg_{ij}∗f_j)\_i. S is a bounded operator, and the n-th Fourier coefficient of Sf is E(n)f̂(n) for n ≥ 0 and 0 for n < 0. So Sf ∈ X by Lemma 1, and Sf = f for f ∈ X. So X is complemented in L, which is isomorphic to l^∞ (Pełczyński). By Lindenstrauss' theorem X ≅ l^∞ or dim X < ∞.

*(a) ⟹ (d).* A space which is ≅ l^∞ or finite-dimensional is injective; so Q : H^∞(D;l^∞) → X has an extension to a bounded operator S : L → X. Let LIM be an invariant mean on ℝ (as a discrete group), and let ⟨S_0f,φ⟩ = LIM_t⟨R_{−t}SR_tf,φ⟩ for f ∈ L and φ ∈ l^1(J;L^1/H^1_0). As X is w\*-closed and invariant, S_0 maps into X. S_0 commutes with the rotations, and S_0 = Q on H^∞(D;l^∞), because Q commutes with them. Let n < 0, v ∈ l^∞, h = S_0(z^nv). Then R_th = e^{int}h for all t, and h ∈ H^∞(D;l^∞); so h = 0. Hence for a finite linear combination f of the functions z^ne_j, n ∈ ℤ, j ∈ J, and for i ∈ J we have

|Σ_{n≥0}(E(n)f̂(n))\_i| = |(S_0f)\_i(1)| ≤ ‖S_0‖‖f‖.

These f are dense in c_0(J;C(T)). So there are g_{ij} ∈ M(T) with Σ_j‖g_{ij}‖ ≤ ‖S_0‖, ĝ_{ij}(n) = E(n)\_{ij} for n ≥ 0 and ĝ_{ij}(n) = 0 for n < 0. By the theorem of F. and M. Riesz g_{ij} ∈ H^1.

*(d) ⟹ (b).* Let G = sup_iΣ_j‖g_{ij}‖\_1. We have ν_{ij}∗W_s = g_{ij}∗W_s, because w_s(n) = 0 for n < 0. By the triangle inequality in l^2 and Lemma 5

(Σ_{s≥1}α_i(s)²)^{1/2} ≤ Σ_j(Σ_{s≥1}‖g_{ij}∗W_s‖\_1²)^{1/2} ≤ 6G.

So at most 36·36G²+1 of the numbers α_i(s), s ≥ 0, are ≥ 1/6. ∎

## 5. Rows which are large on many dyadic blocks

For i ∈ J and s ≥ 0 let M_i(s) = max{r_i(n) : 2^s ≤ n < 2^{s+1}}.

**Theorem C.** If there is c > 0 such that the number of the s ≥ 0 with M_i(s) ≥ c is not bounded uniformly in i ∈ J, then (i) holds with the constant 1/(9C), and X ≅ H^∞.

If ν̂_{ij}(n) does not tend to 0 for n → ∞, then for some c > 0 M_i(s) ≥ c for infinitely many s; so Theorem C contains Theorem A, up to the constant in (i).

**Corollary 6.** The following are equivalent.  
(α) (i) does not hold.  
(β) For every c > 0 the number of the s ≥ 0 with M_i(s) ≥ c is bounded uniformly in i ∈ J.  
(γ) sup_iΣ_{s≥0}M_i(s) < ∞.  
In particular X ≅ H^∞, or sup_iΣ_{s≥0}M_i(s) < ∞ and hence sup_iΣ_{n≥1}r_i(n)/n < ∞.

If X ≅ l^∞ or dim X < ∞, the last inequality also follows from (d) in Theorem B and Hardy's inequality; the corollary gives it for all X which are not ≅ H^∞.

**Lemma 7.** Let n ≥ 0, i ∈ J and U(n) = {j ∈ J : r_j(n) ≥ 1/2}. Then r_i(n) ≤ 2CΣ_{j∈U(n)}|E(n)\_{ij}|.

*Proof.* As E(n) = E(n)², we have r_i(n) ≤ Σ_j|E(n)\_{ij}|r_j(n) ≤ CΣ_{j∈U(n)}|E(n)\_{ij}|+½r_i(n). ∎

*Proof of Corollary 6.* (α) ⟹ (β) is Theorem C.

(β) ⟹ (γ): By (β) with c = 1/2 there is K such that for every j ∈ J at most K of the numbers M_j(s) are ≥ 1/2. Let i ∈ J, and for s ≥ 0 let n_s ∈ [2^s,2^{s+1}) with r_i(n_s) = M_i(s). As |E(n)\_{ij}| ≤ σ_{ij} = ‖ν_{ij}‖, Lemma 7 gives

Σ_sM_i(s) ≤ 2CΣ_jσ_{ij}·|{s ≥ 0 : r_j(n_s) ≥ 1/2}| ≤ 2CΣ_jσ_{ij}K ≤ 2C²K.

(γ) ⟹ (α): Suppose that (i) holds with c, and let k, i, n', N be as in (i). Consecutive numbers n'+lN, 1 ≤ l ≤ k, have a quotient ≤ 2, and the last one is > k/2 times the first one, because n' < N. So these numbers meet more than log_2k−1 of the dyadic blocks, and M_i(s) ≥ c for more than log_2k−1 numbers s. As k is arbitrary, (γ) does not hold.

If X is not ≅ H^∞, then (α) holds by Proposition 2, hence (γ); and Σ_{2^s≤n<2^{s+1}}r_i(n)/n ≤ M_i(s), because this sum has 2^s terms and n ≥ 2^s. ∎

### Proof of Theorem C

*Idea.* Numbers n_1 < n_2 < … from different dyadic blocks with r_i(n_a) ≥ c become in the limit the coordinates on T^ℕ, and by Ramsey's theorem we can arrange that the limits are invariant under all strictly increasing maps of the coordinates; by the theorem of Ryll-Nardzewski (Lemma 8) they are then invariant under finite permutations. So the last coordinates do not differ from the others, and two copies e_t, e_s of a good coordinate can be put at the end, where e_s−e_t gives the difference N of a progression.

*Theorems which are used by name.* Ramsey's theorem. De Finetti's theorem for sequences of random variables with values in a compact metrisable space. The theorem of Ryll-Nardzewski: an infinite sequence (ξ_a) of such random variables for which (ξ_{s(1)},ξ_{s(2)},…) has the same law for all strictly increasing maps s : ℕ → ℕ is exchangeable, i.e. its law is invariant under finite permutations. The theorem of Aldous and Hoover: an array (ξ_{ja})\_{j,a∈ℕ} of such random variables whose law is invariant under finite permutations of the rows and under finite permutations of the columns ("separately exchangeable") has the law of (f(ω,η_j,κ_a,ζ_{ja}))\_{j,a} with a Borel function f, where ω, η_j, κ_a, ζ_{ja} (j, a ∈ ℕ) are independent and uniformly distributed on [0,1].

**Notation.** ℤ^{(ℕ)} is the group of the finitely supported sequences of integers, with the unit vectors e_a; it is the dual group of T^ℕ. We write g > 0 if the last nonzero coordinate of g is > 0. For μ ∈ M(T^ℕ) let μ̂(g) = ∫Π_ax_a^{−g_a}dμ(x), and let μ^\* be the measure with the coefficients conj μ̂(g); the same for measures on T.

### Step 0: lacunary sequences

Let γ_i and σ_{ij} be as in (2.1). By the hypothesis of the theorem the following holds:

(A_c) for every M ∈ ℕ there are i ∈ J and integers 1 ≤ n_1 < … < n_M with n_{a+1} ≥ Mn_a for a < M and r_i(n_a) ≥ c for all a ≤ M.

Indeed, if n ∈ [2^s,2^{s+1}) and n' ∈ [2^{s'},2^{s'+1}) with s' ≥ s+q, then n' > 2^{q−1}n; so we take every q-th of the numbers s with M_i(s) ≥ c, where 2^{q−1} ≥ M.

If n_1 < … < n_M is as in (A_c), then every subset with M' elements is as in (A_c) for M' in the place of M. For M ∈ ℕ let i_M and n_1^{(M)} < … < n_M^{(M)} be as in (A_c), let h_M : ℤ^{(ℕ)} → ℤ be the homomorphism with h_M(e_a) = n_a^{(M)} for a ≤ M and h_M(e_a) = 0 for a > M, and let θ_M : T → T^ℕ, θ_M(x) = (x^{h_M(e_a)})\_a. Then

(5.1) if g > 0, then h_M(g) > 0 for all large M.

Indeed, if b is the index of the last nonzero coordinate of g, M ≥ b and M > Σ_a|g_a|, then, with n_a = n_a^{(M)}, h_M(g) ≥ n_b−Σ_{a\<b}|g_a|n_a ≥ n_b(1−M^{−1}Σ_a|g_a|) > 0.

### Step 1: limits

Let 𝓜 be the set of the complex measures on T^ℕ with norm ≤ C, with the w\*-topology; it is a compact metrisable space. Let Γ_{M,j} ∈ 𝓜 be the image of γ_j under θ_M, for j ∈ J. Then

(5.2) Γ̂_{M,j}(g) = γ̂_j(h_M(g)) ≥ 0 for g ∈ ℤ^{(ℕ)}.

Let P_M = Σ_jσ_{i_Mj}δ_{Γ_{M,j}}, a positive measure on 𝓜 with mass ≤ C. After passing to a subsequence of the M we have

(5.3) Γ_{M,i_M} → Γ_0 in 𝓜, and P_M → P w\* in M(𝓜).

By (2.2) Γ̂_0(e_a) = lim γ̂_{i_M}(n_a^{(M)}) ≥ c²/C for all a. The set of the Γ ∈ 𝓜 with Γ̂(g) ≥ 0 for all g is closed; so P is concentrated on it.

### Step 2: the sequences can be chosen such that Γ_0 and P are invariant under finite permutations of the coordinates

A strictly increasing map s : ℕ → ℕ acts on ℤ^{(ℕ)} by s_\*e_a = e_{s(a)}. Consider the countably many numbers

(5.4) Γ̂_{M,i_M}(g) and ∫Γ̂(g_1)…Γ̂(g_d)·conj(Γ̂(g_{d+1})…Γ̂(g_{d'}))dP_M(Γ) (0 ≤ d ≤ d'; g, g_1, …, g_{d'} ∈ ℤ^{(ℕ)}).

We enumerate the arguments g and (d;g_1,…,g_{d'}) in one sequence. Let m ∈ ℕ, and let L be such that the first m of these arguments are supported in {1,…,L}. For these m arguments the numbers (5.4) lie in a disc which does not depend on M; we divide it into finitely many sets of diameter ≤ 1/m. For M ≥ L we colour the subsets {a_1 < … < a_L} of {1,…,M} by the sets in which these m numbers are when e_1,…,e_L are replaced by e_{a_1},…,e_{a_L} in the arguments. By Ramsey's theorem there is, for some M ≥ m, a set B ⊂ {1,…,M} with at least m+L elements such that all subsets of B with L elements have the same colour. We keep i_M and replace (n_a^{(M)})\_{a≤M} by (n_a^{(M)})\_{a∈B}. In this way we get for every m a new system as in (A_c), with |B| ≥ m in the place of M. If β : {1,…,|B|} → B is the increasing bijection, then for arguments which are supported in {1,…,|B|} the numbers (5.4) of the new system are the numbers (5.4) of the old system for their images under e_b ↦ e_{β(b)}.

If s is strictly increasing and an argument is among the first m and is supported in {1,…,L'}, L' ≤ L, and if s(L') ≤ m, then {s(1),…,s(L')} are the first L' elements of a subset of {1,…,|B|} with L elements; so the numbers (5.4) of the new system for this argument and for its image under s_\* differ by at most 1/m. From now on i_M, n_a^{(M)}, h_M, Γ_{M,j} and P_M belong to the new systems, where M runs through the numbers |B| (for a sequence of the m for which they increase), and we choose the subsequence in (5.3) for them. As the functions Γ ↦ Γ̂(g) are continuous on 𝓜, we get in the limit: *Γ̂_0(g) and the integrals in (5.4) with P in the place of P_M are invariant under all s_\*.*

**Lemma 8.** Let K be a compact metrisable space, and let Θ be a complex measure on K^ℕ which is invariant under the maps R_s(ξ) = (ξ_{s(a)})\_a for all strictly increasing s. Then Θ is invariant under all finite permutations of the coordinates, and h = dΘ/d|Θ| is |Θ|-a.e. equal to a function which is measurable for the tail σ-field.

*Proof.* Let Θ ≠ 0. We have |Θ| = |(R_s)\_\*Θ| ≤ (R_s)\_\*|Θ|, and both sides have the same mass; so |Θ| is invariant under R_s, and by the theorem of Ryll-Nardzewski it is invariant under finite permutations. For bounded Borel functions f we have

∫(f∘R_s)h d|Θ| = ∫f∘R_s dΘ = ∫f dΘ = ∫fh d|Θ| = ∫(f∘R_s)(h∘R_s)d|Θ|.

For f = conj h this gives ∫conj(h∘R_s)·h d|Θ| = ‖Θ‖; as |h| = 1 a.e., it follows that h = h∘R_s a.e. With s(a) = a+m we see that h is a.e. equal to a function h_m of (ξ_a)\_{a>m}, for every m; and the upper limits of Re h_m and Im h_m for m → ∞ are measurable for the tail σ-field. A function which is measurable for the tail σ-field is invariant under finite permutations; so Θ = h|Θ| is invariant under them. ∎

We apply Lemma 8 to Γ_0 with K = T. For the integrals in (5.4) let Θ = ∫Γ^{⊗d}⊗(Γ^\*)^{⊗(d'−d)}dP(Γ), a complex measure on (T^ℕ)^{d'} = (T^{d'})^ℕ. Its Fourier coefficients are the integrals in (5.4) with P in the place of P_M. So Θ is invariant under all R_s, and by Lemma 8 under all finite permutations of the coordinates a ∈ ℕ. By the theorem of Stone and Weierstrass the linear combinations of the functions Γ ↦ Γ̂(g_1)…Γ̂(g_d)conj(Γ̂(g_{d+1})…Γ̂(g_{d'})) are dense in C(𝓜). So P is invariant under the maps Γ ↦ π_\*Γ for all finite permutations π of the coordinates.

### Step 3: many coordinates

For q ≥ 1 let G_q be the set of the g ∈ ℤ^{(ℕ)} for which q+1 coordinates are 1, q coordinates are −1, and all others are 0. *For infinitely many q we have Γ̂_0(g) ≠ 0 for all g ∈ G_q.*

By Lemma 8 and de Finetti's theorem there are a finite positive measure ϱ on a measurable space, whose points we call u, probability measures μ_u on T which depend measurably on u, and a measurable function h(u) with |h| = 1 such that Γ̂_0(g) = ∫h(u)Π_aμ̂_u(g_a)dϱ(u) for all g. (|Γ_0| is the mixture of the measures μ_u^{⊗ℕ}; and h = dΓ_0/d|Γ_0| is measurable for the tail σ-field, hence a.e. constant with respect to μ_u^{⊗ℕ}, by Kolmogorov's 0-1 law.) For g ∈ G_q this is ∫hz|z|^{2q}dϱ with z(u) = μ̂_u(1). Suppose that it is 0 for all q ≥ q_0. Then all moments of the image of the measure hz|z|^{2q_0}ϱ under |z|² : u ↦ |z(u)|² ∈ [0,1] are 0; so this image is 0, and ∫\_{|z|²≥δ}hz dϱ = 0 for all δ > 0. For δ → 0 we get Γ̂_0(e_1) = ∫hz dϱ = 0, a contradiction to Step 1.

### Step 4: rows with r_j(n) ≥ 1/2

*If g > 0 and Γ̂_0(g) ≠ 0, then P{Γ : Γ̂(g) ≥ 1/(4C)} > 0.*

Let n = h_M(g) and i = i_M; by (5.1) n > 0 for large M. For j ∈ U(n) we have γ̂_j(n) ≥ r_j(n)²/C ≥ 1/(4C) by (2.2). So by (5.2), Lemma 7 and (2.2)

P_M{Γ : Γ̂(g) ≥ 1/(4C)} ≥ Σ_{j∈U(n)}σ_{ij} ≥ Σ_{j∈U(n)}|E(n)\_{ij}| ≥ r_i(n)/(2C) ≥ γ̂_i(n)/(2C) = Γ̂_{M,i_M}(g)/(2C).

The right side tends to Γ̂_0(g)/(2C) > 0. The set {Γ ∈ 𝓜 : Re Γ̂(g) ≥ 1/(4C)} is closed; so its P-measure is at least the upper limit of its P_M-measures.

### Step 5: the form of the random measure Γ

By Step 3 and Step 4 (with an element g > 0 of some G_q) P ≠ 0. We multiply P by a constant and assume that P is a probability measure. Let Γ be a random element of 𝓜 with the law P. Let y^{(1)}, y^{(2)}, … ∈ T^ℕ be, for given Γ, independent with the law |Γ|/‖Γ‖ (with the law δ_{(1,1,…)}, if Γ = 0), and let H^{(j)} = ‖Γ‖·(dΓ/d|Γ|)(y^{(j)}) (H^{(j)} = 0, if Γ = 0). (There is a version of (dΓ/d|Γ|)(y) which is a Borel function of (Γ,y): the limit of Γ(B_m(y))/|Γ|(B_m(y)), where B_m(y) is the set which contains y in the m-th of a refining sequence of finite Borel partitions which generate the Borel sets of T^ℕ.) The law of the array ξ_{ja} = (y^{(j)}\_a,H^{(j)}), j, a ∈ ℕ, is invariant under finite permutations of the j, because the (y^{(j)},H^{(j)}) are independent with the same law for given Γ, and under finite permutations of the a, because P is invariant under the maps π_\*.

For g ∈ ℤ^{(ℕ)} and p ∈ ℕ let F_p(g) = p^{−1}Σ_{j≤p}H^{(j)}Π_a(y^{(j)}\_a)^{−g_a}. For given Γ the terms of F_p(g) are independent with the same law and with the mean value ∫Π_ay_a^{−g_a}dΓ(y) = Γ̂(g); so by the law of large numbers F_p(g) → Γ̂(g) for p → ∞, for all g, almost surely. As Γ ↦ (Γ̂(g))\_g is a homeomorphism of the compact space 𝓜 onto its image, Γ is a.s. equal to a Borel function Φ(ξ) of the array ξ = (ξ_{ja}). By the theorem of Aldous and Hoover ξ has the same law as an array ξ' with ξ'\_{ja} = f(ω,η_j,κ_a,ζ_{ja}). So (Φ(ξ'),ξ') has the same law as (Γ,ξ), and we can assume that ξ = ξ' and Γ = Φ(ξ').

H^{(j)} does not depend on a. So it is a.s. a function of (ω,η_j,κ_1,ζ_{j1}) and also of (ω,η_j,κ_2,ζ_{j2}); hence H^{(j)} = H(ω,η_j) a.s. with a Borel function H, |H| ≤ C. For given ω, η, κ let μ_{η,κ} (it depends also on ω) be the law of the first component of f(ω,η,κ,ζ), ζ uniformly distributed on [0,1]; this is a probability measure on T. For given ω and (κ_a)\_a the terms of F_p(g) are independent with the same law, and by the law of large numbers F_p(g) → ∫\_0^1H(ω,η)Π_aμ̂_{η,κ_a}(g_a)dη a.s. So

(5.5) Γ̂(g) = ∫\_0^1H(ω,η)Π_aμ̂_{η,κ_a}(g_a)dη for all g ∈ ℤ^{(ℕ)}, almost surely.

### Step 6: two copies of a good coordinate

Let k ≥ 1. By Step 3 there are q with 2q+1 ≥ 32k²C²/e (e = 2.718…) and g ∈ G_q with g > 0 and Γ̂_0(g) ≠ 0. Let A be the support of g, so |A| = 2q+1, and let t, s be integers with s > t > max A. *Then*

(5.6) P{Γ : Re Γ̂(g+l(e_s−e_t)) ≥ 1/(8C) for l = 1,…,k} > 0.

By Step 4 the set of the (ω,(κ_b)\_{b∈A}) for which the number Γ̂(g) from (5.5) is ≥ 1/(4C) has positive probability. We fix such a point and let y_b(η) = |μ̂_{η,κ_b}(1)| ≤ 1 for b ∈ A and S = Σ_{b∈A}(1−y_b). As Π_{b∈A}y_b ≤ e^{−S} and Se^{−S} ≤ 1/e, we have

Σ_{a∈A}∫\_0^1|H|(Π_{b∈A}y_b)(1−y_a)dη ≤ C/e.

So there is a ∈ A for which the a-th of these integrals is ≤ C/(e(2q+1)). For κ', κ'' ∈ [0,1] and l = 1,…,k let

G_l(κ',κ'') = ∫\_0^1H·Π_{b∈A}μ̂_{η,κ_b}(g_b)·μ̂_{η,κ'}(l)·conj μ̂_{η,κ''}(l)dη.

As s, t ∉ A, (5.5) gives Γ̂(g+l(e_s−e_t)) = G_l(κ_s,κ_t). For a probability measure μ on T and l ∈ ℕ we have 1−|μ̂(l)| ≤ l²(1−|μ̂(1)|): after a rotation μ̂(1) ≥ 0, and 1−cos lx ≤ l²(1−cos x). Hence for l ≤ k

|G_l(κ_a,κ_a)−Γ̂(g)| ≤ ∫\_0^1|H|(Π_{b∈A}y_b)(1−|μ̂_{η,κ_a}(l)|²)dη ≤ 2k²C/(e(2q+1)) ≤ 1/(16C).

For every ω the map κ ↦ (η ↦ (μ̂_{η,κ}(l))\_{l≤k}) from [0,1] into the separable space L^1([0,1];ℂ^k) is measurable. So for almost every κ_\* ∈ [0,1] the set W_ω(κ_\*) of the κ for which, for all l ≤ k, ∫\_0^1|μ̂_{η,κ}(l)−μ̂_{η,κ_\*}(l)|dη ≤ 1/(32C²) has positive measure |W_ω(κ_\*)|. The set of the (ω,κ_\*) with |W_ω(κ_\*)| > 0 is measurable by Fubini's theorem, and the κ_b are independent of ω; so almost surely |W_ω(κ_b)| > 0 for all b ∈ A. If κ_s and κ_t are in W_ω(κ_a), then for l ≤ k

|G_l(κ_s,κ_t)−G_l(κ_a,κ_a)| ≤ 2C/(32C²) = 1/(16C), hence Re Γ̂(g+l(e_s−e_t)) ≥ 1/(4C)−1/(16C)−1/(16C) = 1/(8C).

κ_s and κ_t are independent of each other and of (ω,(κ_b)\_{b∈A}). So for almost every (ω,(κ_b)\_{b∈A}) with Γ̂(g) ≥ 1/(4C) the conditional probability of the event in (5.6) is ≥ min_{b∈A}|W_ω(κ_b)|² > 0. This proves (5.6).

### Step 7: end of the proof

The set {Γ ∈ 𝓜 : Re Γ̂(g+l(e_s−e_t)) > 1/(9C) for l = 1,…,k} is open, and by (5.6) it has positive P-measure. So it has positive P_M-measure for all large M, and there is j ∈ J with Γ̂_{M,j}(g+l(e_s−e_t)) > 1/(9C) for l = 1,…,k. Let n' = h_M(g) and N = h_M(e_s−e_t). As g > 0 and (e_s−e_t)−g > 0, we have 0 < n' < N for large M, by (5.1). By (5.2) and (2.2)

r_j(n'+lN) ≥ γ̂_j(n'+lN) = Γ̂_{M,j}(g+l(e_s−e_t)) > 1/(9C) for l = 1,…,k.

As k was arbitrary, (i) holds with the constant 1/(9C), and X ≅ H^∞ by Proposition 2. ∎

In the proof of (i) the relation E(n)² = E(n) is used only in Lemma 7, i.e. in Step 4.

(An auditor of this note found a second proof of Theorem C. It replaces Lemma 8 and Steps 3, 5 and 6 and uses Ramsey's theorem, but no theorem of probability theory; see `AUDIT-ROTATION-INVARIANT-SUBSPACES-2-2.md`, Section 4. Section 5 there contains a short second derivation of what is needed of Lemmas 10 and 11 for Theorem D. Both were checked by the auditor and read by one of the AI agents who found the results of this note; this agent found no error.)

## 6. Smooth rows

For i ∈ J and n ≥ 0 let a_i(n) ∈ l^1(J) be the i-th row of E(n); so ‖a_i(n)‖\_1 = r_i(n) ≤ C.

**Theorem D.** Suppose that there is V < ∞ with

(6.1) Σ_{2^s≤n<2^{s+1}}n‖a_i(n+1)−2a_i(n)+a_i(n−1)‖\_1 ≤ V for all i ∈ J and s ≥ 0.

Then dim X < ∞, or X ≅ l^∞, or X ≅ H^∞.

(6.1) holds, for example, if ‖a_i(n+1)−2a_i(n)+a_i(n−1)‖\_1 ≤ V/n² for all i ∈ J and n ≥ 1, or if the sum over all n ≥ 1 in the place of the sum over a block is ≤ V for all i ∈ J. It is a condition of smoothness on the scale of log n, and it does not hold in general, for instance not for X = {f ∈ H^∞ : f(−z) = f(z)}, where E(n) = 1 for even n and E(n) = 0 for odd n (here X ≅ H^∞ by Theorem A).

**Corollary 9 (dilations).** Let κ_{ij} (i, j ∈ J) be complex measures on [0,1] with C' = sup_iΣ_j‖κ_{ij}‖ < ∞, and suppose that

(6.2) (Qf)\_i(z) = Σ_j∫\_{[0,1]}f_j(rz)dκ_{ij}(r), f ∈ H^∞(D;l^∞), i ∈ J,

defines a projection Q. Then its range is finite-dimensional, ≅ l^∞ or ≅ H^∞.

*Proof of the corollary.* The operators f ↦ f(r·) are w\*-continuous contractions which commute with the rotations. So Q is w\*-continuous (dominated convergence) and commutes with the rotations, and in Lemma 1 we can take this Q. (6.2) gives E(n)\_{ij} = ∫r^ndκ_{ij}(r) (0^0 = 1). So for n ≥ 1 a_i(n+1)−2a_i(n)+a_i(n−1) = (∫r^{n−1}(1−r)²dκ_{ij}(r))\_j, and as Σ_{n≥1}nr^{n−1}(1−r)² = 1 for 0 ≤ r < 1, the sum in (6.1), taken over all n ≥ 1, is at most Σ_j‖κ_{ij}‖ ≤ C'. ∎

*Examples.* Let φ be a Bernstein function on [0,∞) with φ(0) = 0, for instance x^α with 0 < α ≤ 1 or log(1+x), and let ψ(n) = φ(|n|). The space J(X^ψ) of [R, Section 2.1] (there J is the isometry f ↦ (D_if)\_{i≥0} and not an index set) is the range of a projection of the form (6.2); it is ≅ l^∞ for ψ(n) = |n|^α and ≅ H^∞ for ψ(n) = log(1+|n|) [R, Theorem S]. Indeed, for u ≥ 0 the function e^{−uφ} is completely monotone, so e^{−uφ(n)} = ∫r^ndσ_u(r) for n ≥ 0 with a probability measure σ_u on [0,1]. As r^{|n|} is positive definite on ℤ for 0 ≤ r ≤ 1, so is e^{−uψ}; hence ψ is negative definite. The measure π_i = ∫\_0^∞e^{−v}σ_{2^{−i}v}dv is a probability measure on [0,1] with the moments (1+2^{−i}ψ(n))^{−1}, n ≥ 0; so S_if = ∫f(r·)dπ_i(r) for the operators S_i of [R, Section 2.1]. Products of operators of this kind are of this kind: to the product belongs the image of κ⊗κ' under (r,r') ↦ rr'. So D_iE_j is given by a measure κ_{ij} on [0,1], and the proof of [R, (2.2)], which uses only identities between the multipliers and the bounds ‖S_i‖ ≤ 1, ‖id−S_i‖ ≤ 2, gives ‖κ_{ij}‖ ≤ 2·2^{−|i−j|/2}, because ‖π_i‖ = 1 and ‖δ_1−π_i‖ ≤ 2. So the projection (Px)\_i = Σ_jD_iE_jx_j of [R, Section 2.1] has the form (6.2).

For the proof of Theorem D we use the functions w_s and the kernels W_s, W̃_s of Section 4 and two lemmas. For b : ℤ → l^1(J) let b_j be the j-th coordinate of b and δ²b(n) = b(n+1)−2b(n)+b(n−1); let ‖·‖ be the norm of l^1(J).

**Lemma 10.** Let s ≥ 1, N = 2^s, and let b : ℤ → l^1(J) vanish outside of the open interval (N/2,2N). Then Σ_j‖Σ_nb_j(n)z^n‖\_1 ≤ 9NΣ_n‖δ²b(n)‖.

*Proof.* Let F(n) = max(0,4N−|n|). Then δ²F has the values −2 at 0, 1 at ±4N and 0 at the other places, and Σ_nF(n)z^n is 4N times a Fejér kernel, so its L^1-norm is 4N. Let b'(n) = −½Σ_mF(n−m)δ²b(m). Then δ²b'(n) = δ²b(n)−½δ²b(n−4N)−½δ²b(n+4N). A sequence which vanishes outside of a finite set and has second differences 0 is 0; so b'(n) = b(n)−½b(n−4N)−½b(n+4N). The two last terms vanish outside of (9N/2,6N) and (−7N/2,−2N). The coefficients w̃_s of W̃_s are 1 on [N/2,2N] and 0 outside of [0,4N]; so b = w̃_sb'. Hence Σ_j‖Σ_nb_j(n)z^n‖\_1 ≤ ‖W̃_s‖\_1·½·4N·Σ_m‖δ²b(m)‖ ≤ 9NΣ_m‖δ²b(m)‖. ∎

**Lemma 11.** Let s ≥ 1, N = 2^s, and let b : ℤ → l^1(J) vanish outside of (N/2,2N). Let ε = max_n‖b(n)‖ and V' = NΣ_n‖δ²b(n)‖. Then for all integers r with 0 ≤ r ≤ s

Σ_j‖Σ_nb_j(n)z^n‖\_1 ≤ 2^{r+1}ε+27·2^{−r}V'.

*Proof.* Let h = 2^{s−r} and Δ(n) = max(0,1−|n|/h). The function Σ_nΔ(n)z^n is a Fejér kernel and has the L^1-norm 1. Let b'(n) = Σ_{q∈ℤ}b(qh)Δ(n−qh); this is the function which agrees with b on hℤ and is linear between neighbouring points of hℤ. We have b(qh) ≠ 0 only for 0 < q < 2^{r+1}; so Σ_j‖Σ_nb'\_j(n)z^n‖\_1 ≤ Σ_q‖b(qh)‖ ≤ 2^{r+1}ε.

Let u = b−b'. If h = 1, then u = 0. Let h ≥ 2, q ∈ ℤ, and let u_q be equal to u on I_q = [qh,(q+1)h] and 0 outside. As u = 0 on hℤ, u is the sum of the u_q. For qh < n < (q+1)h we have δ²u_q(n) = δ²b(n), because b' is linear on I_q. Let D_q be the sum of the numbers ‖δ²b(n)‖ over these n. Let d(p) = u(qh+p+1)−u(qh+p) for 0 ≤ p < h. Then Σ_pd(p) = 0 and d(p) = d(0)+Σ_{1≤m≤p}δ²b(qh+m); so h·d(0) = −Σ_{1≤m\<h}(h−m)δ²b(qh+m), and ‖u(qh+1)‖ = ‖d(0)‖ ≤ D_q. In the same way ‖u((q+1)h−1)‖ ≤ D_q. These are the norms of δ²u_q at the two end points of I_q; outside of I_q δ²u_q = 0. So Σ_n‖δ²u_q(n)‖ ≤ 3D_q. A translation of a sequence by an integer does not change the L^1-norms in question; after a translation u_q vanishes outside of (h,2h). So Lemma 10 with h in the place of N gives the bound 9h·3D_q for u_q. The sum over q is at most 27hΣ_n‖δ²b(n)‖ = 27·2^{−r}V'. ∎

*Proof of Theorem D.* If (i) holds, then X ≅ H^∞ by Proposition 2. Suppose that (i) does not hold. We show (b); then X ≅ l^∞ or dim X < ∞ by Theorem B. Let i ∈ J and a(n) = a_i(n). Let s ≥ 1, N = 2^s, and let b(n) = w_s(n)a(n) for n ≥ 0 and b(n) = 0 for n < 0. Then b vanishes outside of (N/2,2N), and by (4.2) α_i(s) = Σ_j‖Σ_nb_j(n)z^n‖\_1. Let

Y = Σ_{N/2\<n<2N}n‖δ²a(n)‖, Z = Σ_{N/2≤n<2N}‖a(n+1)−a(n)‖, m_s = max{‖a(n)‖ : N/2 ≤ n ≤ 2N}.

For n ≥ 1 we have

δ²b(n) = w_s(n)δ²a(n)+δ²w_s(n)a(n)+(w_s(n+1)−w_s(n))(a(n+1)−a(n))+(w_s(n−1)−w_s(n))(a(n−1)−a(n)).

Here 0 ≤ w_s ≤ 1, |w_s(n+1)−w_s(n)| ≤ 2/N, and δ²w_s has the values 2/N, −3/N and 1/N at N/2, N and 2N and is 0 at the other integers. As N < 2n for n > N/2, we get

NΣ_n‖δ²b(n)‖ ≤ 2Y+6m_s+4Z.

By (6.1) for s−1 and s we have Y ≤ 2V. The differences d(n) = a(n+1)−a(n), N/2 ≤ n < 2N, differ from each other by at most Σ_{N/2\<n<2N}‖δ²a(n)‖ ≤ 2Y/N in the norm, and their mean value is (a(2N)−a(N/2))/(3N/2), which has a norm ≤ 4C/(3N). So Z ≤ (3N/2)(2Y/N+4C/(3N)) = 3Y+2C ≤ 6V+2C, and

NΣ_n‖δ²b(n)‖ ≤ 4V+6C+4(6V+2C) = 14(2V+C).

We have ‖b(n)‖ ≤ m_s for all n. So Lemma 11 gives for 0 ≤ r ≤ s

α_i(s) ≤ 2^{r+1}m_s+27·14·2^{−r}(2V+C).

We choose r ≥ 1, depending only on V and C, such that the second term is ≤ 1/12. Let c = 2^{−r−5}. If s ≥ r and m_s < c, then α_i(s) < 1/16+1/12 < 1/6. So if s ≥ r and α_i(s) ≥ 1/6, then one of the numbers M_i(s−1), M_i(s), M_i(s+1) is ≥ c. By Corollary 6, (α) ⟹ (β), there is a number K_c, which does not depend on i, such that M_i(s') ≥ c for at most K_c of the s' ≥ 0. So at most 3K_c+r of the numbers α_i(s), s ≥ 0, are ≥ 1/6. This is (b). ∎

## 7. Rows which are 0 or bounded below

**Theorem E.** Let p ∈ ℕ and c_0 > 0, and let 𝓕 be a covering of J by non-empty sets F with at most p elements, such that for all F ∈ 𝓕 and n ≥ 0

(7.1) r_i(n) = 0 for all i ∈ F, or max_{i∈F}r_i(n) ≥ c_0.

Let S_F = {n ≥ 0 : r_i(n) ≠ 0 for some i ∈ F}. If some S_F is infinite, then X ≅ H^∞. If all S_F are finite, then |S_F| ≤ exp(pC_0C/c_0) for all F ∈ 𝓕, where C_0 is an absolute constant, and X ≅ l^∞ or dim X < ∞.

**Corollary 12 (discrete entries).** Suppose that there is c_0 > 0 such that each of the numbers E(n)\_{ij} (n ≥ 0; i, j ∈ J) is 0 or has modulus ≥ c_0; for example, that all these numbers are integers, or that they belong to a finite set. Then dim X < ∞, or X ≅ l^∞, or X ≅ H^∞.

*Proof.* Take for 𝓕 the sets with one element, p = 1. If r_i(n) ≠ 0, then E(n)\_{ij} ≠ 0 for some j, and so r_i(n) ≥ c_0. ∎

**Corollary 13 (symmetric blocks).** Let J be the disjoint union of finite sets J_m ≠ ∅, m ∈ I, and let p ∈ ℕ. For every m let G_m be a group of permutations of J_m with at most p orbits, and let X_m be a w\*-closed subspace of H^∞(D;l^∞(J_m)) which is invariant under the rotations and under the operators U_π, (U_πf)\_i = f_{π(i)}, π ∈ G_m. Suppose that X_m is the range of a bounded projection P_m in H^∞(D;l^∞(J_m)) and that sup_m‖P_m‖ < ∞. Let X = (ΣX_m)\_∞ ≠ {0} be the space of the bounded families (f_m), f_m ∈ X_m. If dim X_m = ∞ for some m, then X ≅ H^∞. If dim X_m < ∞ for all m, then X ≅ l^∞ or dim X < ∞.

The numbers |J_m| and dim X_m need not be bounded, and the P_m need not be w\*-continuous. For example, J_m can be a finite group on which G_m = J_m acts by translations (p = 1). If G_m is trivial, the hypothesis is |J_m| ≤ p; so for blocks of bounded size no symmetry is needed. (If all J_m have one point, the corollary follows already from [R, Proposition M] and [S, Remark 2.2].)

**The known theorem which is used** (McGehee, Pigno and Smith, 1981; quoted by name, as in [S, Remark 2.2]). *There is an absolute constant C_0 such that Σ_{a≥1}|μ̂(λ_a)|/a ≤ C_0‖μ‖ for all integers λ_1 < λ_2 < … and all μ ∈ M(T) with μ̂(n) = 0 for n ∉ {λ_1,λ_2,…}.* (If one knows it for trigonometric polynomials, one gets it for measures by Fejér means.) Only this part of it is needed here: Σ_{a≤k}|μ̂(m_a)|/a ≤ C_0‖μ‖ if m_1 > … > m_k ≥ 0 and μ̂(n) = 0 for all other n ≥ 0. A complete proof of this part, with C_0 = 28, is in Section 4.2 of [`AUDIT-INVARIANT-COMPLEMENTED-SUBSPACES-A.md`](../p031/AUDIT-INVARIANT-COMPLEMENTED-SUBSPACES-A.md) (folder `targets/p031` of this collection).

*Proof of Theorem E.* *First case: S_F is infinite for some F.* As F is finite, by (7.1) there is i ∈ F such that r_i(n) ≥ c_0 for infinitely many n. We have |ν̂_{ij}(n)| ≤ ‖ν_{ij}‖ and Σ_j‖ν_{ij}‖ < ∞. So if ν̂_{ij}(n) → 0 for n → +∞ and all j, then r_i(n) → 0 by dominated convergence, a contradiction. So ν̂_{ij}(n) does not tend to 0 for some j, and X ≅ H^∞ by Theorem A.

*Second case: all S_F are finite.* Let S_F = {m_1 > m_2 > … > m_k}, k ≥ 1, and let i ∈ F, j ∈ J. The complex conjugate of the measure ν_{ij} has the Fourier coefficients q ↦ conj(ν̂_{ij}(−q)). For q ≤ 0 this is conj(E(−q)\_{ij}), which is 0 if −q ∉ S_F. So its spectrum is contained in {−m_1 < −m_2 < … < −m_k < 1 < 2 < …}, and by the theorem just quoted Σ_{a≤k}|E(m_a)\_{ij}|/a ≤ C_0‖ν_{ij}‖. We sum over all j ∈ J and over i ∈ F:

Σ_{a≤k}(1/a)Σ_{i∈F}r_i(m_a) ≤ pC_0C.

By (7.1) the inner sums are ≥ c_0. So c_0·log k ≤ c_0Σ_{a≤k}1/a ≤ pC_0C, which is the claimed bound for |S_F| = k.

Let k_0 be this bound. Let i ∈ J, i ∈ F ∈ 𝓕, and α_i(s) ≥ 1/6. By (4.2) α_i(s) = Σ_j‖Σ_{n≥0}w_s(n)E(n)\_{ij}z^n‖\_1. So there is n ∈ S_F with w_s(n) ≠ 0. For every n ≥ 0 at most two of the numbers w_s(n), s ≥ 0, are ≠ 0. So at most 2k_0 of the numbers α_i(s) are ≥ 1/6. This is (b), and Theorem B gives the claim. ∎

*Proof of Corollary 13.* *Step 1: the projection.* Fix m. By Steps 1 and 2 in [R, Section 3], applied to X_m and P_m, there is a projection Q_m of H^∞(D;l^∞(J_m)) onto X_m of the form (Q_mf)\_i = Σ_{j∈J_m}μ_{ij}∗f_j; here Σ_j‖μ_{ij}‖ ≤ ‖P_m‖, because the measures arise by a norm-preserving extension of a functional from the polynomials to C(T;l^∞(J_m)). G_m is finite. The operator Q'\_m = |G_m|^{−1}Σ_{π∈G_m}U_π^{−1}Q_mU_π is a projection onto X_m, because all summands are projections onto X_m. It has the same form as Q_m, with measures ν_{ij} which satisfy Σ_j‖ν_{ij}‖ ≤ ‖P_m‖, and ν_{π(i)π(j)} = ν_{ij} for π ∈ G_m. Let Q be the direct sum of the Q'\_m, and let ν_{ij} = 0 if i and j belong to different blocks. As Σ_j‖ν_{ij}‖ ≤ sup_m‖P_m‖ for all i, Q is a bounded w\*-continuous projection of H^∞(D;l^∞(J)) onto X, and it commutes with the rotations; so X is one of the spaces considered here, Q is one of the projections in Lemma 1, and E(n) = (ν̂_{ij}(n)) for n ≥ 0.

*Step 2: condition (7.1).* Let E_m(n) be the block of E(n) which belongs to J_m. It is idempotent, and r_{π(i)}(n) = r_i(n) for i ∈ J_m, π ∈ G_m. For i ∈ J_m let F consist of i and of one element of each of the orbits of G_m in J_m which do not contain i. Then |F| ≤ p. Let 𝓕 be the family of all these F. If r_{i'}(n) ≠ 0 for some i' ∈ F, then E_m(n) ≠ 0; so by (1.3) max_{i'∈F}r_{i'}(n) = max_{j∈J_m}r_j(n) = ‖E_m(n)‖ ≥ 1. So (7.1) holds with c_0 = 1, and S_F = {n ≥ 0 : E_m(n) ≠ 0}.

*Step 3.* As J_m is finite and X_m = {f : f̂(n) ∈ ran E_m(n) for all n ≥ 0}, we have dim X_m = Σ_n rank E_m(n), and this is finite if and only if S_F is finite. So the claim follows from Theorem E. ∎

## 8. What is not settled

*The remaining case* for the spaces X considered here is that neither (i) nor (b) holds. (This depends only on X. For (b) see Theorem B. If Q' is another projection as in Lemma 1, with the matrices E'(n) and the row norms r'\_i(n), then ran E'(n) = ran E(n), because both are the set of the v with z^nv ∈ X; so E(n) = E'(n)E(n) and r_i(n) ≤ ‖Q‖r'\_i(n). So (i) holds for Q if and only if it holds for Q'.) By Corollary 6 it is exactly this: *sup_iΣ_sM_i(s) < ∞, but the number of the s with α_i(s) ≥ 1/6 is not bounded uniformly in i.* So for every c > 0 the number of the s ≥ 1 with α_i(s) ≥ 1/6 for which r_i(n) ≥ c for some n ∈ (2^{s−1},2^{s+1}) is bounded uniformly in i; for the other s ≥ 1 with α_i(s) ≥ 1/6 the row is small, r_i(n) < c, for all n ∈ (2^{s−1},2^{s+1}), but its dyadic piece still has the L^1-norm α_i(s) ≥ 1/6. In the remaining case X is not ≅ l^∞ and dim X = ∞, and E(n)\_{ij} → 0 for n → ∞, for all i, j; the conjecture says that X ≅ H^∞. The proof of Theorem C does not apply to it: one would have to replace the characters z^{n_a} by functions with the spectrum in a block, and Q does not respect products of such functions. (Added on 31 December 2026: the third part of this text, [`NOTE-ROTATION-INVARIANT-SUBSPACES-3.md`](NOTE-ROTATION-INVARIANT-SUBSPACES-3.md), shows in Example 15 that this case occurs, and that X ≅ H^∞ in the example; in general the question stays open.)

*Measures which are not absolutely continuous.* If one of the ν_{ij} is not absolutely continuous, then (d) in Theorem B does not hold, by the theorem of F. and M. Riesz; so X is not ≅ l^∞ and dim X = ∞. That X ≅ H^∞ in this case is proved here only under the hypothesis of Theorem C (compare the statement (G1) in [R]).

*Other projections.* Ranges which are not rotation-invariant are not treated here. Projections which are not w\*-continuous are treated only for finite J and w\*-closed X (after Corollary 4) and in Corollary 13, where they can be replaced by w\*-continuous ones.

## 9. Credits

* The use of w\*-limits χ of characters x^{−n_s} in the spaces L^∞(ρ), and of the products χ|χ|^{2q}, is a known method in the theory of the convolution algebra M(T) (generalised characters, introduced by Šreider; see p. 135 of the volume quoted next). For scalar measures the steps of the proof of Theorem A have models in B. Host, J.-F. Méla and F. Parreau, *Analyse harmonique des mesures*, Astérisque 135–136 (1986): Chapter III, Lemma 2, p. 88, due to Méla (if ∫χ|χ|^{2k}dμ is small for all k ≥ 1 and ∫χdμ is not, then ‖μ‖ is large; a quantitative form of the end of the proof of (3.6)); Chapter III, Section 4.1, pp. 104–107 (a proof of Kessler's theorem on semi-idempotent measures, with limits χ of characters with non-negative index and the products χ|χ|^{2k}, which are again such limits; compare (3.4)); Chapter VII, Section 3.3, proof of Proposition 5, pp. 214–215 (arithmetic progressions on which a Fourier–Stieltjes transform stays large, found by taking two such limits one after the other; there the difference of the progression is chosen before its first term). See also B. Host and F. Parreau, *Sur un problème de I. Glicksberg : les idéaux fermés de type fini de M(G)*, Ann. Inst. Fourier 28, no. 3 (1978), 143–164: Section 2.4, p. 147, and Proposition 5, p. 150 (for a measure with integer Fourier–Stieltjes coefficients different limits of characters have a distance ≥ 1 in the norm, so the powers of |χ|² are stationary from some exponent on; compare (3.5) with (1.3)). B. Host and F. Parreau, *Sur les mesures dont la transformée de Fourier-Stieltjes ne tend pas vers 0 à l'infini*, Colloq. Math. 41 (1979), 285–289, use the powers of φ = χχ̄ for a limit χ of characters with ∫χdμ ≠ 0. By Lemma 1, p. 286, for a character a the numbers ∫aφ^ndμ, n ≥ 1, are all 0, or the n for which they are 0 have a finite sum Σ1/n, because these numbers are values of an analytic function of n (compare (3.6)); by Theorem 1, p. 286, if the transform of μ does not tend to 0, but tends to 0 outside of a set, then this set contains a translate of the spectrum of a Riesz product. These places treat scalar measures. Different here are the passage to infinite matrices of measures (limits of idempotent matrices row by row, (3.1) and (3.2), and the estimate (3.5), which is uniform in the rows) and the order of the choices in Step 3, which gives n' < N. No theorem of this theory is used. The averaging in Lemma 1 and in (a) ⟹ (d) is a well-known method (see [I, Section 8]). Lemma 5 is a form of Paley's inequality, and its proof by the factorisation H^1 = H²·H² is a standard one; we give it because it is short.
* *Known cases and examples.* For the weighted spaces of holomorphic functions with radial weights the dichotomy "≅ l^∞ or ≅ H^∞" is a theorem of W. Lusky, *On the isomorphism classes of weighted spaces of harmonic and holomorphic functions*, Studia Math. 175 (2006), 19–45, Theorem 1.1, p. 21. For ψ(n) = |n|^α, 0 < α ≤ 2, and for ψ(n) = log(1+n²) the spaces X^ψ are isomorphic to such spaces, so their type follows also from his theorem (see [R, Section 5]). The spaces X^ψ in the examples of Section 6, the isometry J and the projection with the matrix (D_iE_j) carry a construction of A. Acuaviva (arXiv:2609.17283v1) over to H^∞; see the introduction of [R].
* Theorems which are used by name only: Hahn–Banach, Krein–Šmulian, Wiener (discrete part of a measure), F. and M. Riesz, F. Riesz (dual of C(T); factorisation in H^1), Weierstrass and Stone–Weierstrass, Pełczyński (L^∞ ≅ l^∞), Lindenstrauss (complemented subspaces of l^∞), Hardy's inequality (only for the comment after Corollary 6), Bernstein (completely monotone functions; only for the examples in Section 6); McGehee, Pigno and Smith (Section 7; for a proof of the part which is needed see there); Ramsey, de Finetti, Ryll-Nardzewski, Aldous and Hoover, Kolmogorov's 0-1 law, the law of large numbers and the martingale convergence theorem (Section 5). Through [I, Theorem 1] and [R, Proposition 1.1] the note also depends on a lemma of Bourgain and on Wojtaszczyk's theorem that H^∞ ≅ l^∞(H^∞); see the credits in [I] and [R]. References for two theorems of Section 5: C. Ryll-Nardzewski, *On stationary sequences of random variables and the de Finetti's equivalence*, Colloq. Math. 4 (1957), 149–156, Definitions 4 and 4', pp. 150–151, and Theorem 6 (γ), p. 156 (for real random variables; it carries over to compact metrisable spaces, because these are Borel isomorphic to Borel subsets of ℝ). The theorem of Aldous and Hoover for separately exchangeable arrays with values in a standard Borel space is Theorem 3.3, p. 850, in the paper of Austin which is named below; it is quoted there from O. Kallenberg, *Probabilistic symmetries and invariance principles* (2005), Corollary 7.23. The original papers are D. J. Aldous, *Representations for partially exchangeable arrays of random variables*, J. Multivariate Anal. 11 (1981), 581–598 (Theorem 1.4 there, according to an auditor of this note), and D. N. Hoover, *Relations on probability spaces and arrays of random variables* (1979; quoted after Austin); for the history see O. Kallenberg, *On the representation theorem for exchangeable arrays*, J. Multivariate Anal. 30 (1989), 137–154, Introduction (according to an auditor). The use of Ramsey's theorem in Step 2 is the method by which A. Brunel and L. Sucheston found spreading models; see S. A. Argyros, V. Kanellopoulos and K. Tyros, arXiv:1006.0957v2, Introduction, Section 1.
* *The representation (5.5).* For random probability measures (then H = 1) it is a theorem of T. Austin, *Exchangeable random measures*, Ann. Inst. H. Poincaré Probab. Statist. 51 (2015), 842–861 (arXiv:1302.2116), Theorem B, p. 845, with the remark after it. The method of Step 5 is described there too: a random measure is replaced by a sequence of independent sample points (Section 2, p. 846), and the theorem of Aldous and Hoover is applied to the array which arises (Section 3.3, pp. 849–850). We give the argument because we need complex measures.
* The results and proofs of this note were found by three AI agents. Before the audit every proof was checked line by line by at least one AI agent who had not found it. No human has checked the proofs.
