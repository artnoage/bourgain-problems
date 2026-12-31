*Written on 30 December 2026 by an AI agent (Grok Bot using Grok Build) that was given only the statement of the claim: Theorem 1 of `NOTE-NLS-RANDOM-POTENTIAL.md` for the cubic equation, V_1 = 0 and M large depending on K, with the actions prescribed up to a factor 1+o(1). It used the open literature, the problem sheet P130 of this collection in the version of 29 December 2026, which contained nothing about this theorem, and the first part of a paper of this collection on P218, from which no statement is used. It did not see `NOTE-NLS-RANDOM-POTENTIAL.md`. Both proofs first remove the couplings of one high mode to low modes and then postpone the terms with small divisors, an idea of Tong and Li; the norms, the normal form and the treatment of the parameters are different. Two other AI agents, started by the author, read an earlier version, and their remarks are worked in. The coordinating AI agent then read this text line by line and found no gap. Another AI agent, who had no part in writing the text, audited it on 31 December 2026 (`AUDIT-INDEPENDENT-PROOF-NLS.md`; verdict: VALID WITH MINOR FIXES). Corrected on 31 December 2026 after the audit (`AUDIT-INDEPENDENT-PROOF-NLS.md`): the solutions are stated in H² (before: in H¹<sub>0</sub>; Theorem 1 (i), Section 7.5), the domain in (7.2) was corrected, and the sentence on the question of 2004 (Section 8) and the one on the paper on P218 (here) were made more exact. sha256 of the audited version: b6b28cbe239e4de29b7d3be46c655aba3004d91d3503d0e9b72e20e5ab695f95. It is unrefereed, and no human has checked it. Some programs with which the author tested single lemmas are in `checks/independent-proof-nls`; the proof does not depend on them. sha256 of the original file: 1250133f93ff0a3628af397a050e3278599291c5e2f8c4cb7809c711a2da5d6c; apart from the corrections after the audit only three phrases about the order that the agent was given are changed here.*

# Invariant tori of full dimension with polynomially decaying actions for the cubic NLS with a random potential V(x)

(30 December 2026. The proof is self-contained: only textbook facts are used, and no unrefereed text is an input. Credits are in Section 8.)

## 0. Statement

Let κ = (κ_i)_{i≥1} be positive numbers with

    κ_i ≥ c_0i^{−K}  (K>1, c_0>0),        κ_* := Σ_iκ_i ≤ c_*,                                                          (0.1)

let v_i be independent and uniformly distributed on [−κ_i,κ_i], V_v(x) = −2Σ_iv_i cos(2ix), and let λ_1(v)<λ_2(v)<… and ψ_j = ψ_j^v be the Dirichlet eigenvalues and the real normalised eigenfunctions of −d²/dx²+V_v on (0,π). Consider

    iu_t = −u_xx+V_vu+μ|u|²u,   0<x<π,   u(t,0) = u(t,π) = 0,      μ∈ℝ∖{0}.                                                (0.2)

With q_j = (u,ψ_j) this is i dq_j/dt = ∂H/∂q̄_j, H = Σ_jλ_j|q_j|²+(μ/2)∫_0^π|u|⁴dx. The symplectic form is normalised as usual, so that |q_j|² is the j-th action of the linear torus {|q_i| = const for all i}.

**Theorem 1.** There is an absolute constant c_*>0, and for every K>1 there is M_0(K)<∞, such that the following holds. Assume (0.1) and let M ≥ M_0(K). There are μ_0>0 and C, depending only on K,c_0,M, such that for every sequence I = (I_j) with 0 < I_j ≤ j^{−M}, in particular for every sequence with ½j^{−M} ≤ I_j ≤ j^{−M}, and every real μ with 0<|μ|≤μ_0
there is a Borel set 𝒢 of potentials v with probability at least 1−C|μ|^{1/1000}, and for every v∈𝒢 there are frequencies ω = (ω_j)_{j≥1} and a map 𝐊: 𝕋^ℕ→H²(0,π)∩H¹_0(0,π) with:

(i) 𝐊 is continuous (product topology on 𝕋^ℕ) and injective, and for every θ the function u(t) = 𝐊(θ+tω) belongs to C(ℝ;H²∩H¹_0)∩C¹(ℝ;L²) and solves (0.2) (as an equation in L²; equivalently, all equations for the coefficients q_j = (u,ψ_j) hold);

(ii) the numbers ω_j are linearly independent over ℚ, and |ω_j−λ_j(v)| ≤ C|μ| for all j;

(iii) 𝐊(θ) = Σ_jΦ_j(z_θ)ψ_j, z_θ = (I_i^{1/2}e^{−iθ_i})_i, where Φ is a real analytic symplectic map (defined on a ball of a weighted ℓ^∞ space, see 7.1 and 7.4), a C¹-limit of compositions of time-one maps of Hamiltonian flows; the j-th action of the torus 𝐊(𝕋^ℕ), i.e. (1/2π) times the integral of the canonical one-form over the j-th basic cycle, is *exactly* I_j;

(iv) the coefficient of ψ_je^{−iω_jt} in u(t), i.e. lim_{T→∞}T^{−1}∫_0^T(u(t),ψ_j)e^{iω_jt}dt, is equal to I_j^{1/2}e^{−iθ_j}(1+r_j) with |r_j| ≤ C|μ|^{2/5} for all j and θ.

The set 𝐊(𝕋^ℕ) is invariant under the flow of (0.2) (see 7.5). This is the claim that was to be proved or disproved, with exactly prescribed actions. Our M_0(K) is C(K+1) with a very large absolute constant C.

**Corollary 2 (one potential for all small μ).** Assume (0.1), let M ≥ M_0(K) and let I be as in Theorem 1. For almost every v there is μ_1(v)>0 such that for all μ with 0<|μ|≤μ_1(v) equation (0.2) has an invariant torus with the properties (i) and (ii) (with 2C instead of C in (ii)), whose actions are c(μ)I_j (j≥1) and whose coefficients in the sense of (iv) are
(c(μ)I_j)^{1/2}e^{−iθ_j}(1+o(1)) uniformly in j, where c(μ)→1 as μ→0.

*Proof (from Theorem 1).* Let μ_i = 2^{−√i}. The numbers Cμ_i^{1/1000} are summable. So by the Borel–Cantelli lemma for almost every v Theorem 1 applies to μ_i and to −μ_i for all i≥i_0(v), where also μ_{i_0}≤μ_0. If μ_{i+1}<|μ|≤μ_i, i≥i_0, take the torus for sgn(μ)μ_i and multiply its solutions by (μ_i/|μ|)^{1/2}. They solve (0.2) with the coupling μ, the
frequencies do not change, and all actions are multiplied by c(μ) = μ_i/|μ|∈[1,2^{√(i+1)−√i}], which is <2. ∎

**Conventions.** Throughout

    p = 2/5,   p' = 3/5,   β = p'/p = 3/2,   α = 21/20.                                                                (0.3)

C,c denote positive absolute constants that may change from line to line; C_M etc. may also depend on the indicated quantities. ℙ and 𝔼 are probability and expectation (P,P_0,P_1,P_2 denote other things). |v|\_∞ is the sup norm of sequences, |·|\_1 the ℓ¹ norm, ℕ = {1,2,…}, x_+ = max(x,0), log = natural logarithm.

**Idea of the proof.** (1) In the coordinates q_j the Hamiltonian is N+P with N = Σλ_j|q_j|² and P quartic. As V has only summable Fourier coefficients, P contains "low–high" monomials (one mode much higher than all the others), whose vector field is not bounded in the space of sequences O(j^{−M/2}) if M is large. They are never resonant, and
they are removed first (Section 3); this creates the small, slowly decaying tails that the solutions really have. (2) The remaining Hamiltonian is bounded in all the weighted spaces that we need. We carry out a KAM iteration on nested cells of the parameter space (Sections 4–6). In step n only divisors larger than 2^{−H_n}, H_n = H_0α^n, are
inverted; the terms with smaller divisors are *deferred* to the next step. All sizes are measured by ℓ^p *quasi-norms*, p<1/2, of the coefficients, and we estimate their *expectation*: given the information of step n−1, a term is deferred with probability about 2^{−(H_n−H_{n−1})}, and because of p<1/2 this pays for the inverse divisors, which
occur squared because of the twist. So the union bound over the infinitely many integer vectors is replaced by the summability of the quasi-norm. With a Diophantine condition alone a term may lose a power of its labels at every scale, and this is what restricted earlier proofs to a decay faster than every power.

## 1. Hamiltonians, quasi-norms, Lie series

**1.1 Notation.** Let 𝒵 = ℕ×{+,−}. For ξ = (j,ς)∈𝒵 put |ξ| = j, ξ̄ = (j,−ς), ς(ξ) = ς. We use independent complex variables z_ξ and write q_j = z_{(j,+)}, q̃_j = z_{(j,−)}; the *real subspace* is {q̃_j = conj(q_j) for all j}. 𝓜 is the set of finite multisets in 𝒵, i.e. of maps m: 𝒵→{0,1,2,…} with finite support; |m| = Σm(ξ),
z^m = ∏z_ξ^{m(ξ)}, m+ξ is m with one more ξ, pair_j = (j,+)+(j,−); ℓ(m)∈ℤ^ℕ, ℓ_j(m) = m(j,+)−m(j,−), |ℓ|_1 = Σ|ℓ_j|; ν_1(m) ≥ ν_2(m) ≥ … are the numbers |ξ|, ξ∈m, with multiplicity (ν_i = 0 for i>|m|). We call |ξ| the *label* of ξ.

A *Hamiltonian* is a formal series G = ΣG_mz^m over m with |m|≥2 and Σ_jℓ_j(m) = 0 (gauge invariance; so |m| is even). Constants play no role and are omitted everywhere. G is real if G_{m̄} = conj(G_m). Put

    {G,F} = −iΣ_ξς(ξ)∂_ξG∂_{ξ̄}F,   X_F = (∓i∂_{(j,∓)}F)_{(j,±)},   ad_FG = {G,F},   N_ω = Σ_jω_jq_jq̃_j .

Along ż = X_F(z) one has dG/dt = {G,F}, and

    {N_ω,F} = iΣ_m(ℓ(m)·ω)F_mz^m .                                                                                     (1.1)

**1.2 Quasi-norms.** A *weight system* is a pair (γ,W), γ: ℕ→(0,1], W(m;ξ)>0 for m∈𝓜∖{∅}, ξ∈𝒵, depending on ξ only through |ξ|, with

    (W1) γ(m)/γ_{|ξ|} ≤ W(m;ξ),     (W2) W(m+m';ξ) ≤ W(m+η;ξ)W(m';η)   for all m∈𝓜, m'≠∅, ξ,η∈𝒵,

where γ(m) = ∏_ηγ_{|η|}^{m(η)} (in (W1) and below m≠∅ whenever W(m;ξ) occurs). For a family π = (π_m)_{|m|≥2}, π_m∈[0,∞], and σ≥0 let

    O_σ(π) = Σ_{m∈𝓜}γ(m)e^{σ|m|} sup_ξΣ_ηπ_{m+ξ+η},     R_σ(π) = sup_ξΣ_{m≠∅}W(m;ξ)e^{σ(|m|−1)}π_{m+ξ},     N_σ = O_σ+R_σ.              (1.2)

N_σ is monotone and countably subadditive, and N_σ(π) = e^{σ(d−2)}N_0(π) if π lives on {|m| = d}. In O_σ all ways to write a monomial as m+ξ+η occur, and *the supremum over ξ stands inside the sum over m*; this is what makes union bounds possible although there are infinitely many modes (Lemma 9). R_σ is the usual row norm (a bound for the vector field).

For 0<s≤1 we use |a+b|^s ≤ |a|^s+|b|^s, hence Σ|a_i| ≤ (Σ|a_i|^s)^{1/s}. If the coefficients are functions on a set 𝒟 of real sequences v, put [G]^s_𝒟 = (sup_𝒟|G_m|^s)\_m, Lip_𝒟(f) = sup_{v≠v'∈𝒟}|f(v)−f(v')|/|v−v'|_∞ and [G]'_𝒟 = (Lip_𝒟(G_m)^{p'})_m.

**Lemma 1 (Lie series).** Let 0<s≤1, 0<δ≤min(1,σ), F = F⁰+F¹, |U_m|^s ≤ π_m, |F^i_m|^s ≤ φ^i_m, a = N_σ(φ⁰), b = N_σ(φ¹), and N_σ(π),a,b<∞. For 0≤k≤l, l≥1, let L_{l,k} be the part of (1/l!)ad_F^lU that is given by the words (F^{i_1},…,F^{i_l}) with at least k letters F⁰. All its coefficients converge absolutely, and
|(L_{l,k})_m|^s ≤ Λ_m with a family Λ (depending monotonically on π,φ⁰,φ¹) such that

    N_{σ−δ}(Λ) ≤ Cδ^{−4}(Cδ^{−3})^lN_σ(π)a^k(a+b)^{l−k}.                                                               (1.3)

If the coefficients are functions on 𝒟, the bounds above hold for sup_𝒟, Lip_𝒟(U_m)^s ≤ π'\_m, Lip_𝒟(F^i_m)^s ≤ φ'^i_m, a' = N_σ(φ'⁰), b' = N_σ(φ'¹), then Lip_𝒟((L_{l,k})\_m)^s ≤ Λ'\_m with N_{σ−δ}(Λ') bounded by

    Cδ^{−4}(Cδ^{−3})^l{ N_σ(π')a^k(a+b)^{l−k}+N_σ(π)[a'a^{(k−1)_+}(a+b)^{l−1−(k−1)_+}+1_{l>k}b'a^k(a+b)^{l−k−1}] }.                    (1.4)

*Proof.* (a) *Configurations.* Fix a total order of 𝒵 and write z^m = z_{ξ_1}⋯z_{ξ_d}, ξ_1≤…≤ξ_d; the numbers 1,…,d are the *slots* of m. ∂_ξz^m is the sum, over the slots i with ξ_i = ξ, of z^m without the slot i. So {z^m,z^{m'}} is the sum of −iς(ξ_i)z^{(m−ξ_i)+(m'−ξ'\_{i'})} over all pairs of slots with ξ'\_{i'} = ξ̄_i. Hence
ad_{F_l}⋯ad_{F_1}U is a sum over the following data: monomials m_0 of U and m_h of F_h (1≤h≤l), and for each h≥1 an *entry slot* of m_h, a number h'<h and a slot of m_{h'} that has not been used before, with conjugate labels. This is a rooted tree on {0,…,l} (h' is the parent of h) in which the children of a vertex are attached to different
slots. A *configuration* 𝔠 is such a tree with its monomials, letters (F⁰ or F¹) and slots, but without the numbering of the vertices other than the root. The children of a vertex are distinguished by their slots; so the different admissible numberings of 𝔠 are different data, their number n(𝔠) is at most l!, and all of them give the same term (the factor −iς(ξ_i) of an edge is read off at the slot of the parent, which always belongs to the left entry of the bracket). Therefore
(1/l!)ad_F^lU = Σ_𝔠(n(𝔠)/l!)·term(𝔠) with n(𝔠)/l! ≤ 1, and the first claim holds with Λ_m = Σπ_{m_0}∏_hφ^{i_h}\_{m_h}, summed over the configurations with result m and at least k letters F⁰. (If Λ_m<∞, the sum over all these configurations is absolutely convergent.) For Lipschitz constants use Lip(∏f_i) ≤ Σ_iLip(f_i)∏_{i'≠i}sup|f_{i'}|: in Λ' one of the
factors is replaced by its primed version, and one sums over the choice of this factor.

(b) *One contraction with prescribed slots.* For κ: 𝒵^d→[0,∞] and slots i≠i' let O_{ii'}(κ) = Σ_{ξ_j, j≠i,i'}∏_jγ_{|ξ_j|}·sup_{ξ_i}Σ_{ξ_{i'}}κ, let R_i(κ) = sup_{ξ_i}Σ_{ξ_j,j≠i}W({ξ_j}_{j≠i};ξ_i)κ, and let 𝖭(κ) be the maximum of all these numbers. For κ on 𝒵^d, κ' on 𝒵^{d'} and slots e,e' let κ∗κ' be the function on 𝒵^{d+d'−2} obtained by
putting ζ into the slot e of κ, ζ̄ into the slot e' of κ', and summing κκ' over ζ∈𝒵. Then

    𝖭(κ∗κ') ≤ 𝖭(κ)𝖭(κ').                                                                                             (1.5)

Indeed, if i is a slot of κ and i' one of κ', then O_{ii'}(κ∗κ') ≤ O_{ie}(κ)O_{e'i'}(κ'): for fixed outer variables sup_{ξ_i}Σ_ζκΣ_{ξ_{i'}}κ' ≤ sup_{ξ_i}Σ_ζκ·sup_ζΣ_{ξ_{i'}}κ'. The same holds with κ,κ' exchanged. If i,i' both belong to κ, then O_{ii'}(κ∗κ') is at most the sum over ζ and over the other outer variables of κ, with the weight ∏γ·γ_{|ζ|}, of sup_{ξ_i}Σ_{ξ_{i'}}κ,
multiplied by sup_ζγ_{|ζ|}^{−1}Σ∏γκ' (sum over all variables of κ' except the slot e'); by (W1) this is ≤ O_{ii'}(κ)R_{e'}(κ'). Similarly if both belong to κ'. Finally R_i(κ∗κ') ≤ R_i(κ)R_{e'}(κ') for i in κ by (W2), and symmetrically.

(c) *Counting.* Fix the *shape* of a configuration: the plane tree (children ordered by their slots), the letters, the degrees d_0,…,d_l of the monomials, all slots. The configurations of this shape arise by l contractions with prescribed slots from the functions κ_h on 𝒵^{d_h} that are equal to π resp. φ^i on ordered tuples and 0 otherwise. We have
𝖭(κ_h) ≤ N_0 of the restriction of φ^{i_h} to {|m| = d_h}, which is ≤ e^{−σ(d_h−2)}N_σ(φ^{i_h}) (the same for π and h=0). The result has d_* slots, d_*−2 = Σ(d_h−2), and if it is viewed as a family over 𝓜, its N_0 is at most 2d_*² times its 𝖭 (sum over the possible slots of ξ and η). So the shape contributes to N_{σ−δ}(Λ) at most
2d_*²e^{−δ(d_*−2)}N_σ(π)∏N_σ(φ^{i_h}). There are at most 4^l plane trees with l+1 vertices. For a vertex of degree d with c children the slots can be chosen in at most d·binom(d,c) ≤ d(1+δ/4)^d(4/δ)^c ways. As d_*²e^{−(δ/4)(d_*−2)} ≤ Cδ^{−2}, Σ_{d≥2}d e^{δd/4}e^{−(3δ/4)(d−2)} ≤ Cδ^{−2}, and the numbers c add up to l, the sum over all shapes with given
letters (on the l vertices other than the root) is at most Cδ^{−4}(Cδ^{−3})^lN_σ(π)∏N_σ(φ^{i_h}). The sum over the letters gives Σ_{i≥k}binom(l,i)a^ib^{l−i} ≤ 2^la^k(a+b)^{l−k}. This is (1.3). For (1.4) choose in addition the vertex that carries the Lipschitz constant (l+1 ≤ 2^l possibilities); if it has the letter F⁰, at least (k−1)_+ of the others have the letter F⁰; if it has the letter F¹, then l>k
and at least k others have the letter F⁰. ∎

For l=1 this is a bound for {U,F}.

**1.3 Projections.** Let I_j>0, J_j = q_jq̃_j−I_j. For m∈𝓜 let a_j(m) = min(m(j,+),m(j,−)), m̂ = m−Σ_ja_j(m)pair_j (the *reduced* part of m), I^a = ∏I_j^{a_j}, and

    P_0z^m = I^{a(m)}z^{m̂},   P_1z^m = Σ_ja_j(m)I^{a(m)−e_j}J_jz^{m̂},   P_2 = 1−P_0−P_1.                                  (1.6)

These linear maps do not change ℓ(m), and P_iP_{i'} = δ_{ii'}P_i. We write ord G ≥ 1 if P_0G = 0 and ord G ≥ 2 if P_0G = P_1G = 0 (up to constants). On the torus 𝕋_I = {q_jq̃_j = I_j, q̃_j = conj q_j} we have P_1G = 0, P_2G = 0 and d(P_2G) = 0.

**Lemma 2.** (a) Let (γ,W) satisfy, for the exponent s,

    (W3)  I_j^s ≤ γ_j²,   I_j^sW(m;ξ) ≤ W(m+pair_j;ξ).

If |G_m|^s ≤ π_m, then |(P_iG)\_m|^s ≤ (𝒫_iπ)\_m, i=0,1,2, with families 𝒫_iπ that depend linearly and monotonically on π, and N_{σ−δ}(𝒫_iπ) ≤ Cδ^{−2}N_σ(π), 0<δ≤min(1,σ). The same holds for Lipschitz constants. (b) For G,F of finite quasi-norm: if ord G≥2, then ord{G,F}≥1; if ord G≥1 and ord F≥1, then ord{G,F}≥1; if ord G≥2 and ord F≥1, then ord{G,F}≥2.

*Proof.* (a) For a finitely supported a: ℕ→{0,1,…} put pairs(a) = Σa_jpair_j. Let (𝒫π)\_m = Σ_a|m+pairs(a)|I^{sa}π_{m+pairs(a)} if Σ_ja_j(m) ≤ 1, and 0 otherwise. By (1.6) the coefficient of P_0G resp. P_1G at a reduced m is Σ_aI^aG_{m+pairs(a)} resp. −Σ_a(Σ_ja_j)I^aG_{m+pairs(a)}, and the coefficient of P_1G at an m with exactly one pair, pair_j, is
Σ_a(a_j+1)I^aG_{m+pairs(a)}; all other coefficients of P_0G,P_1G vanish. So 𝒫_0 = 𝒫_1 = 𝒫, 𝒫_2 = 1+2𝒫 are admissible. By (W3), γ(m)I^{sa} ≤ γ(m+pairs(a)) and W(m;ξ)I^{sa} ≤ W(m+pairs(a);ξ). In the quasi-norm of 𝒫π the outer multiset m is a part of a multiset with at most one pair; so for a given m' = m+pairs(a) there are at most 1+|m'| possibilities for m (remove
all pairs of m', or all but one). Hence N_{σ−δ}(𝒫π) ≤ sup_{d≥2}d(1+d)e^{−δ(d−2)}·N_σ(π) ≤ Cδ^{−2}N_σ(π).
(b) Let (W1)–(W3) hold. If ord G≥2, then G = P_2G = ΣG_mP_2z^m, and P_i{G,F} = Σ_{m,m'}G_mF_{m'}P_i{P_2z^m,z^{m'}}: this multiple series, written out in monomials, converges absolutely, because the families in Lemma 1 and in (a) bound the sums of the absolute values of all its terms (more precisely, of their s-th powers). The same holds for
order 1 with P_1+P_2 instead of P_2. So it suffices to consider polynomials. Let 𝔞 be the ideal generated by the J_j in ℂ[q,q̃]. Expanding ∏(I_j+J_j)^{a_j} we see that G−P_0G∈𝔞 and G−P_0G−P_1G∈𝔞². Restricted to 𝕋_I, the reduced monomials are multiples of different characters. So G∈𝔞 implies
P_0G = 0. If G∈𝔞², then (P_0+P_1)G = Σc_ℓz^{(ℓ)}+Σc_{ℓ,j}J_jz^{(ℓ)}∈𝔞² (z^{(ℓ)}: the reduced monomial with ℓ(m) = ℓ); restriction to 𝕋_I gives c_ℓ = 0, and applying q_j∂/∂q_j, which maps 𝔞² into 𝔞, and restricting gives c_{ℓ,j} = 0. So ord G≥i iff G∈ℂ+𝔞^i, i = 1,2. Since {J_i,J_j} = 0, the Leibniz rule gives {𝔞²,·}⊂𝔞, {𝔞,𝔞}⊂𝔞, {𝔞²,𝔞}⊂𝔞². ∎

**1.4 Analytic functions.** Let ϖ: ℕ→(0,1], Σϖ_j²<∞, X_ϖ = {z: |z|\_ϖ := sup_ξ|z_ξ|/ϖ_{|ξ|}<∞}, B_ϖ(𝗋) = {|z|\_ϖ<𝗋}, and Ω(ζ,ζ') = Σ_j(ζ_{(j,+)}ζ'\_{(j,−)}−ζ_{(j,−)}ζ'_{(j,+)}) for ζ,ζ'∈X_ϖ. If dG(z)[ζ] = Σ_ξ∂_ξG(z)ζ_ξ, then

    dG(z)[ζ] = iΩ(X_G(z),ζ).                                                                                          (1.7)

**Lemma 3.** For a Hamiltonian G and 𝗋≥1 let |G|\_{ϖ,𝗋} := sup_ξϖ_{|ξ|}^{−1}Σ_m(m(ξ)+1)|G_{m+ξ}|𝗋^{|m|}ϖ(m); this is a bound for |X_G|\_ϖ on B_ϖ(𝗋) in which all terms of the series are replaced by their absolute values.
(a) Let σ≥s(1+log 𝗋), W(m;ξ) ≥ (ϖ(m)/ϖ_{|ξ|})^s, and ε = N_σ([G]^s)<∞. Then |G|\_{ϖ,𝗋} ≤ C𝗋ε^{1/s}, the series G converges absolutely and uniformly on B_ϖ(𝗋), and if also γ_j ≥ ϖ_j^s, then Σ_η|∂_ξ∂_ηG(z)| ≤ Cε^{1/s} on B_ϖ(𝗋) for all ξ.
(b) Let |F|\_{ϖ,𝗋+1} ≤ e ≤ 1/2, and let the series G converge absolutely and uniformly on B_ϖ(𝗋+1). Then for complex |t|≤3/2 the flow φ_F^t maps B_ϖ(𝗋) into B_ϖ(𝗋+1), |φ_F^t(z)−z|\_ϖ ≤ |t|e; Dφ_F^t(z): X_ϖ→X_ϖ is invertible and preserves Ω; and on B_ϖ(𝗋) the function G∘φ_F^1 is the sum of the formal series e^{ad_F}G := Σ_{l≥0}(1/l!)ad_F^lG, which
converges absolutely, i.e. Σ_lΣ_m(1/l!)|(ad_F^lG)_mz^m|<∞.

*Proof.* (a) Σ_m(m(ξ)+1)|G_{m+ξ}|𝗋^{|m|}ϖ(m) ≤ ϖ_{|ξ|}(Σ_m[|G_{m+ξ}|ϖ(m)/ϖ_{|ξ|}]^se^{σ(|m|−1)})^{1/s}·sup_{d≥1}(d+1)𝗋^de^{−(1+log 𝗋)(d−1)}. In the same way
Σ_η|∂_ξ∂_ηG| ≤ Σ_m(|m|+2)²𝗋^{|m|}ϖ(m)Σ_η|G_{m+ξ+η}| ≤ (Σ_m(|m|+2)^{2s}𝗋^{s|m|}ϖ(m)^sΣ_η|G_{m+ξ+η}|^s)^{1/s} ≤ CO_σ([G]^s)^{1/s}. Finally Σ_m|G_mz^m| ≤ Σ_ξ|z_ξ|·ϖ_{|ξ|}|G|\_{ϖ,𝗋} ≤ 𝗋|G|\_{ϖ,𝗋}Σ_ξϖ_{|ξ|}²<∞.
(b) The claims on the flow are standard for ordinary differential equations with an analytic right hand side in a Banach space; Ω is preserved since iΩ(DX_F(z)ζ',ζ) = D²F(z)[ζ,ζ'] is symmetric in ζ,ζ'. For fixed z∈B_ϖ(𝗋) the function t↦G(φ_F^t(z)) is analytic for |t|<3/2, its l-th derivative at t=0 is (ad_F^lG)(z), and its Taylor expansion at 0,
evaluated at t=1, is G(φ_F^1(z)) = Σ_l(1/l!)(ad_F^lG)(z). To see the absolute convergence replace the coefficients of F and G by their absolute values, the bracket by {G,F}\_+ := Σ_ξ∂_ξG∂_{ξ̄}F, and z_ξ by |z_ξ|. The corresponding vector field (∂_{ξ̄}F)_ξ is also bounded by e, so the same argument applies, and it gives the convergence of a series of nonnegative terms that
dominates Σ_lΣ_m(1/l!)|(ad_F^lG)_mz^m|. ∎

## 2. The linear operator

Let 𝒱 = ∏_i[−κ_i,κ_i]. Since κ_i→0, the product topology of 𝒱 is the topology of the sup norm; so functions on 𝒱 that are Lipschitz for |·|\_∞ are continuous, in particular Borel. Let 𝐬_a = (2/π)^{1/2}sin(ax), a∈ℕ, and V_{ab} = (𝐬_a,V_v𝐬_b). With v_x := 0 for x∉ℕ,

    V_{ab} = v_{(a+b)/2}−v_{|a−b|/2},   V_{aa} = v_a,   Σ_a|V_{ab}| ≤ 3κ_*,   |V_{ab}(v)−V_{ab}(v')| ≤ 2|v−v'|_∞ .                      (2.1)

**Lemma 4.** If κ_\* ≤ c_\* (absolute), then for every v∈𝒱: λ_j(v) = j²+v_j+g_j(v), |λ_j(v)−j²| ≤ 2κ_\* ≤ 1/16, Lip_𝒱(g_j) ≤ 1/16; and for the matrix T_{ab}(v) = (𝐬_a,ψ_b^v), with the sign (𝐬_b,ψ_b)>0, the kernels τ_{ab} = sup_𝒱|T_{ab}−δ_{ab}|^p and τ'\_{ab} = Lip_𝒱(T_{ab})^{p'} satisfy

    sup_bΣ_aτ_{ab}+sup_aΣ_bτ_{ab} ≤ Cκ_*^p,    sup_bΣ_aτ'_{ab}+sup_aΣ_bτ'_{ab} ≤ C.                                             (2.2)

*Proof.* |V_v| ≤ 2κ_\*, so |λ_j−j²| ≤ 2κ_\* by the min-max principle. Let V̂_{ab} = κ_{(a+b)/2}+κ_{|a−b|/2} (κ_x = 0 for x∉ℕ), a bound for |V_{ab}| with V̂_{ab} ≤ 2κ_\*, Σ_aV̂_{ab} ≤ 3κ_\*. By Hölder's inequality and |a²−b²| ≥ |a−b|²,

    Σ_{a≠b}V̂_{al}^s|a²−b²|^{−s} ≤ (3κ_*)^s(Σ_{a≠b}|a−b|^{−2s/(1−s)})^{1−s} ≤ Cκ_*^s     for s∈{p,p'} and all b,l,                       (2.3)

because 2p/(1−p) = 4/3>1 and 2p'/(1−p') = 3>1. Moreover Σ_{a≠b}|a²−b²|^{−p'} ≤ 2Σ_{d≥1}d^{−2p'} ≤ C, as 2p'>1. (This is the reason for p'>1/2; p>1/3 is needed in (2.3).)

Fix b. We look for an eigenfunction 𝐬_b+Σ_{a≠b}x_a𝐬_a. The eigenvalue equation is x = Ψ_v(x), where

    Ψ_v(x)_a = (a²−b²)^{−1}[−V_{ab}−Σ_{l≠b}V_{al}x_l+ϑ(x)x_a],   ϑ(x) = v_b+Σ_{l≠b}V_{bl}x_l,   a≠b,

and the eigenvalue is b²+ϑ(x). By (2.3) with s=p and |a+b|^p ≤ |a|^p+|b|^p, Ψ_v is a contraction of the set {Σ_a|x_a|^p ≤ C_1κ_\*^p} for the metric Σ|x_a−y_a|^p if κ_\* is small. The fixed point x(v) satisfies Σa²|x_a|<∞, so it gives an eigenfunction in H²∩H¹_0 with an eigenvalue in [b²−1/16,b²+1/16], which must be λ_b(v). To estimate x̂_a := sup_𝒱|x_a| and
t_a := Lip_𝒱(x_a) we look at the iterates Ψ_v^i(0). They are bounded by x̂^{(i)}\_a and have Lipschitz constants ≤ t^{(i)}\_a, where x̂^{(0)} = t^{(0)} = 0 and (as long as |x̂^{(i)}|\_1 ≤ 1/2, so that |ϑ| ≤ 2κ_\*)

    x̂^{(i+1)}_a = |a²−b²|^{−1}[V̂_{ab}+Σ_lV̂_{al}x̂^{(i)}_l+2κ_*x̂^{(i)}_a],
    t^{(i+1)}_a = |a²−b²|^{−1}[2+2|x̂^{(i)}|_1+Σ_lV̂_{al}t^{(i)}_l+(1+2|x̂^{(i)}|_1+2κ_*|t^{(i)}|_1)x̂^{(i)}_a+2κ_*t^{(i)}_a].

By (2.3) and induction Σ_a(x̂^{(i)}\_a)^p ≤ Cκ_\*^p, in particular |x̂^{(i)}|\_1 ≤ Cκ_\* ≤ 1/2, and, using |t|\_1^{p'} ≤ Σt_a^{p'}, Σ_a(t^{(i+1)}\_a)^{p'} ≤ C+Cκ_\*^{p'}Σ_a(t^{(i)}\_a)^{p'}; so both sums are bounded uniformly in i, and Σx̂_a^p ≤ Cκ_\*^p, Σt_a^{p'} ≤ C. Hence |g_b(v)−g_b(v')| ≤ (2|x̂|\_1+2κ_\*Σ_lt_l)|v−v'|\_∞ ≤ (1/16)|v−v'|\_∞. We divide by the norm (1+Σx_a²)^{1/2}, whose distance to 1 is ≤ Cκ_\*²
and whose Lipschitz constant is ≤ Σx̂_at_a ≤ C, and get (2.2) for the sums over a. T is an orthogonal matrix. Let Y = T−1 and Ŷ_{ab} = sup_𝒱|Y_{ab}|. The quantity sup_bΣ_a|·|^p is submultiplicative for matrix products, and small for Ŷ; in particular 1+Y is invertible on ℓ¹ with the inverse Σ(−Y)^i, which is equal to T^{−1} = T^t. Thus |T_{ab}−δ_{ab}| = |(T^t)\_{ba}−δ_{ba}| ≤
Σ_{i≥1}(Ŷ^i)\_{ba}, and Σ_bτ_{ab} ≤ Σ_{i≥1}(Cκ_\*^p)^i. Finally T^t(v)−T^t(v') = −T^t(v)(T(v)−T(v'))T^t(v') gives Lip(T_{ab}) ≤ Σ_{c,d}sup|T_{cb}|Lip(T_{cd})sup|T_{ad}|. We take p'-th powers and sum over b, then over c, then over d: the sums Σ_bsup|T_{cb}|^{p'} (row c of T), Σ_cLip(T_{cd})^{p'} (column d) and Σ_dsup|T_{ad}|^{p'} (row a) are ≤ C. ∎

In the coordinates q_j = (u,ψ_j), q̃_j = conj q_j, equation (0.2) is q̇_j = −i∂H/∂q̃_j with

    H = N_{λ(v)}+P,   P(q,q̃;v) = (μ/2)∫_0^π(Σ_a(Tq)_a𝐬_a)²(Σ_a(Tq̃)_a𝐬_a)²dx = (μ/2)Σ_{a_1..a_4}c_{a_1a_2a_3a_4}(Tq)_{a_1}(Tq)_{a_2}(Tq̃)_{a_3}(Tq̃)_{a_4},              (2.4)

(Tq)\_a = Σ_jT_{aj}q_j, c_{a_1..a_4} = ∫𝐬_{a_1}𝐬_{a_2}𝐬_{a_3}𝐬_{a_4}, |c| ≤ 2, and c = 0 unless (a_1,…,a_4)∈Z := {ε_1a_1+ε_2a_2+ε_3a_3+ε_4a_4 = 0 for some signs ε_i}.

## 3. Removal of the low–high terms

**3.1 The weight γ.** Let 𝒦 = 4(τ+τ^t)+θ(τ'+τ'^t), where the absolute constant θ>0 and then c_\* are so small that all row and column sums of 𝒦 are ≤ 1/2. For sequences γ,γ'≥0 on ℕ let Γ(γ,γ')\_a = Σγ_bγ'_{b'} over all b,b'∈ℕ with a = b+b' or a = |b−b'|; so |Γ(γ,γ')|_1 ≤ 2|γ|_1|γ'|_1. Let c_2 = 1/100, γ^{(0)} = 0,
γ^{(i+1)}_j = c_2j^{−2}+(𝒦γ^{(i)})_j+Γ(γ^{(i)},γ^{(i)})_j. The sequences increase with i, and |γ^{(i)}|_1 ≤ 8c_2 for all i, since 1.7c_2+4c_2+128c_2² ≤ 8c_2. The limit γ satisfies

    c_2j^{−2} ≤ γ_j,   Σγ_j ≤ 1,   (τ+τ^t)γ ≤ γ/4,   (τ'+τ'^t)γ ≤ Cγ,   Γ(γ,γ) ≤ γ.                                              (3.1)

In this section N_σ is the quasi-norm (1.2) for (γ,W), W(m;ξ) = γ(m)/γ_{|ξ|}; (W1), (W2) hold with equality. For Hamiltonians with coefficients on 𝒱 put

    𝒯_σ(G) = N_σ([G]^p_𝒱)+N_σ([G]^{p'}_𝒱)^{p/p'}+N_σ([G]'_𝒱)^{p/p'} .                                                       (3.2)

𝒯_σ is countably subadditive, 𝒯_σ(cG) = |c|^p𝒯_σ(G), and by Lemma 1 (with s=p and s=p')

    𝒯_{σ−δ}((1/l!)ad_F^lU) ≤ Cδ^{−4}(Cδ^{−3})^l𝒯_σ(U)𝒯_σ(F)^l,   l≥1.                                                        (3.3)

*Claim:*

    𝒯_σ(P) ≤ Ce^{2σ}|μ|^p.                                                                                              (3.4)

Let 𝖪 = 1+τ (1 the unit matrix), so sup_𝒱|T_{aj}|^s ≤ 𝖪_{aj} for s=p,p'. For m with the four labels j_1,…,j_4 we have sup_𝒱|P_m|^s ≤ C|μ|^sΣ_{(a_1,…,a_4)∈Z}∏_i𝖪_{a_ij_i}, and Lip(P_m)^{p'} is at most C|μ|^{p'} times the sum of the four expressions in which one of the factors 𝖪 is replaced by τ'. By (3.1) Σ_j𝖪_{aj}γ_j ≤ 2γ_a, Σ_jτ'\_{aj}γ_j ≤ Cγ_a,
and the same for 𝖪^t,τ'^t. For the O-part fix the two outer labels and |ξ|; sum first over the label of η (a row sum of 𝖪 or τ'), then over the at most 8 values of the index a belonging to η, then over the index a belonging to ξ (a column sum), then over the indices belonging to the outer labels (column sums), and finally over the outer labels with the weight
γγ; the result is ≤ C|μ|^s|γ|\_1². For the R-part we get at most C|μ|^sγ_j^{−1}Σ_a𝖪_{aj}Γ_3(a) (or τ' instead of 𝖪), j = |ξ|, where Γ_3(a) = Σγ_{a_1}γ_{a_2}γ_{a_3} over (a,a_1,a_2,a_3)∈Z. If (a,a_1,a_2,a_3)∈Z, then b := |±a_2±a_3| for suitable signs satisfies a = a_1+b or a = |a_1−b|; so Γ_3 ≤ Γ(γ,Γ(γ,γ))+|γ|_1²γ ≤ 2γ (the second term is the case
b=0), and 𝖪^tγ ≤ 2γ, τ'^tγ ≤ Cγ give (3.4).

*Remark (other nonlinearities; not needed for Theorem 1).* If |u|²u in (0.2) is replaced by f(|u|²)u with a real polynomial f, f(0) = 0, then P is a finite sum of terms const·μ∫|u|^{2k+2}, k≥1, and (3.4) holds with a constant that depends on f and σ: in the O-part the index belonging to η has at most 2^{2k+2} values if the other indices are given, and in the R-part one needs
Γ_{2k+1} ≤ C_kγ for the analogous sum Γ_{2k+1} over 2k+1 labels, which follows from Γ(γ,γ)≤γ and |γ|_1≤1 by induction (as above, the partial sum b=0 is treated separately). Nothing else below depends on the form of P except that it is real, gauge invariant and contains only monomials with |m|≥4. So Theorem 1 holds for these equations too, with μ_0,C depending also on f.

**3.2 Low–high monomials.** We call m *low–high (lh)* if ν_1(m)² > 4Σ_{i≥2}ν_i(m)², and denote by Π the projection onto the lh monomials. In an lh monomial the largest label occurs once. So, if |ω_j−j²| ≤ 1/4 for all j,

    |m| ≤ Σν_i(m)² ≤ (5/4)ν_1(m)²,    |ℓ(m)·ω| ≥ ν_1²−Σ_{i≥2}ν_i²−|m|/4 ≥ (7/16)ν_1(m)²    (m lh).                              (3.5)

For G with G = ΠG let (ℛG)_m = iG_m/(ℓ(m)·λ(v)); then {N_λ,ℛG} = −G by (1.1), and ℛG is real if G is. Let 𝒯^♮_σ(F) be defined like 𝒯_σ(F), but with an additional factor ν_1(m)^{2s} in the family with the exponent s (s = p,p',p' in the three terms). As Lip_𝒱(ℓ(m)·λ) ≤ (17/16)|m|, (3.5) gives |(ℛG)_m| ≤ Cν_1^{−2}|G_m| and
Lip((ℛG)_m) ≤ Cν_1^{−2}(Lip(G_m)+sup|G_m|), hence

    𝒯^♮_σ(ℛG) ≤ C𝒯_σ(G).                                                                                                 (3.6)

**Lemma 5 (no loss of regularity for lh generators).** If F = ΠF and 0<δ≤1, then 𝒯_σ({B,F}) ≤ Cδ^{−2}𝒯_{σ+δ}(B)𝒯^♮_σ(F).

*Proof.* Since ∂_ζz^m = m(ζ)z^{m−ζ}, we have |{B,F}\_m|^s ≤ Σ_ζΣ_{m_1+m_2=m}(m_1(ζ)+1)^s(m_2(ζ̄)+1)^s|B_{m_1+ζ}|^s|F_{m_2+ζ̄}|^s. As in part (b) of the proof of Lemma 1 the quasi-norm of the right hand side is bounded by the sum of the following contributions, in which the multiplicities still have to be inserted: in the O-part
O(B)O(F) twice (one of ξ,η in m_1, the other in m_2), O(B)R(F) (ξ,η∈m_1), O(F)R(B) (ξ,η∈m_2); in the R-part R(B)R(F) twice (ξ∈m_1 or ξ∈m_2). The multiplicity (m_1(ζ)+1)^s and the number of possible ζ, if ζ is an outer label of B, are at most C|m_1+ζ|² together; they are absorbed by e^{−δ(|m_1+ζ|−2)}, with a factor Cδ^{−2}. For F we must not lose anything:
  – O(B)O(F), O(B)R(F), and R(B)R(F) with ξ∈m_1: here ζ̄ is one of the two distinguished labels of F, or its row, and (m_2(ζ̄)+1)^s ≤ |m_2+ζ̄|^s ≤ Cν_1^{2s} by (3.5), ν_1 = ν_1(m_2+ζ̄).
  – O(F)R(B), and R(F)R(B) with ξ∈m_2: here ζ̄ belongs to the outer multiset n of F, i.e. the monomial of F is n+ξ+η resp. n+ξ, ζ̄∈n, and one has to sum over ζ̄∈n. The multiplicity of ζ̄ in this monomial is at most n(ζ̄)+2 ≤ 3n(ζ̄), and by Hölder's inequality

    Σ_{ζ∈n}n(ζ)^s ≤ (Σ_ζn(ζ)|ζ|²)^s(Σ_{ζ∈𝒵}|ζ|^{−2s/(1−s)})^{1−s} ≤ C(Σ_ζn(ζ)|ζ|²)^s ≤ Cν_1^{2s},                                       (3.7)

where ν_1 is the largest label of the monomial of F (we used (3.5) and 2s/(1−s)>1). The left hand side of (3.7) depends only on n, so for given n this factor can be moved inside sup_ξΣ_η.
For Lipschitz constants the proof is the same. ∎

**3.3 The iteration.** Recall e^{ad_F}G = Σ_{l≥0}(1/l!)ad_F^lG.

**Proposition 6.** For every σ_\*≥1 there are μ_1>0 and C_\* (depending only on σ_\*) such that for |μ|≤μ_1 there are real Hamiltonians F_i^{lh} = ΠF_i^{lh} and P^{(i)} (i≥0, P^{(0)} = P), with coefficients on 𝒱, such that e^{ad_{F_i^{lh}}}(N_λ+P^{(i)}) = N_λ+P^{(i+1)}, Σ_i𝒯^♮_{σ_\*}(F_i^{lh}) ≤ C_\*|μ|^p, and P^{(i)}→P̃ (𝒯_{σ_\*}(P^{(i)}−P̃)→0), where
ΠP̃ = 0, P̃ contains only monomials with |m|≥4, and 𝒯_{σ_\*}(P̃) ≤ C_\*|μ|^p.

*Proof.* Constants may depend on σ_\*. Let σ_i = σ_\*+2^{−i}, G_i = ΠP^{(i)}, B_i = P^{(i)}−G_i, D_0 = B_0, D_i = B_i−B_{i−1}, ε_i = 𝒯_{σ_i}(G_i). By (3.4) 𝒯_{σ_\*+2}(D_0)+𝒯_{σ_\*+2}(G_0) ≤ C|μ|^p. Suppose that 𝒯_{σ_h}(D_h) ≤ 2^{−4h}|μ|^{p/2} for 1≤h≤i. Put σ'_i = σ_i−2^{−i−2} and 𝓛F = ℛΠ{B_i,F} for F = ΠF. By (3.6) and Lemma 5, applied to
B_i = D_0+…+D_i (with δ=1 for D_0 and δ = 2^{−h−2} for D_h; note σ'_i+2^{−h−2} ≤ σ_h),

    𝒯^♮_{σ'_i}(𝓛F) ≤ C(|μ|^p+Σ_{1≤h≤i}2^{2h}2^{−4h}|μ|^{p/2})𝒯^♮_{σ'_i}(F) ≤ ½𝒯^♮_{σ'_i}(F).

So F_i := Σ_h𝓛^hℛG_i satisfies F_i = ℛ(G_i+Π{B_i,F_i}), i.e. {N_λ,F_i} = −Y_i with Y_i := G_i+Π{B_i,F_i}, and 𝒯_{σ'\_i}(F_i) ≤ 𝒯^♮_{σ'\_i}(F_i) ≤ Cε_i, 𝒯_{σ'\_i}(Y_i) ≤ Cε_i. Consequently e^{ad_{F_i}}(N_λ+P^{(i)}) = N_λ+P^{(i+1)} with

    P^{(i+1)} = B_i+(1−Π){B_i,F_i}+{G_i,F_i}+Σ_{l≥2}(1/l!)(ad_{F_i}^lP^{(i)}−ad_{F_i}^{l−1}Y_i).

We have 𝒯_{σ'\_i}(P^{(i)}) ≤ 1, and (3.3) with δ = 2^{−i−2} gives ε_{i+1} ≤ C2^{10i}ε_i² and 𝒯_{σ_{i+1}}(D_{i+1}) ≤ C2^{7i}ε_i, as long as C2^{3i}ε_i ≤ 1/2. As ε_0 ≤ C|μ|^p, for small |μ| all assumptions propagate, Σε_i ≤ C|μ|^p, and the limit P̃ = ΣD_h exists and has the stated properties (F_i^{lh} := F_i). ∎

## 4. Parameters, cells, deferral of small divisors

**4.1 Parameters and quasi-norms.** Let ι_0 be a sufficiently small and L_0 a sufficiently large absolute constant (ι_0 ≤ 10^{−4}, L_0 ≥ 10⁵; one more condition on ι_0 is in 5.1), and

    ι = ι_0/K,   L = L_0K,   M_0(K) = 2L+20,   M ≥ M_0(K).

H_0≥1 is a large number (it will be (4/9)log_2(1/|μ|)), and

    H_n = H_0α^n (n≥0), H_{−1} := 0,   h_n = (1+ι)H_n (n≥0), h_{−1} = 0,   𝖽_n = 2^{ιH_n/4},   N_n = 2^{H_{n−1}/(pL)},   δ_n = (6/π²)(n+1)^{−2},
    ρ_n(j) = j^{−M/2}max(1,(j/N_n)^L)  (0≤n<∞),   ρ_∞(j) = j^{−M/2}.                                                          (4.1)

So N_0 = 1 and ρ_0(j) = j^{L−M/2}; ρ_n decreases in n; j³ρ_n(j) ≤ 1 decreases in j. (In step n the modes j≤N_n have reached their final radius j^{−M/2}; the radii of the higher modes are still larger, and they shrink from step to step.) "H_0 large" always means: larger than a number that depends only on K,c_0,M. For s∈{p,p'} let the weight system
𝔴_n^s be γ_j = (j³ρ_n(j))^s, W = W_n^s,

    W_n(m;ξ) = sup{ϖ(m)/ϖ_{|ξ|}: ϖ_j = j^tρ_{n'}(j), t∈{0,3}, n≤n'≤∞}.                                                       (4.2)

(W1), (W2) are clear, and (W3) holds if 0<I_j≤j^{−M} (as I_j ≤ ϖ_j² for all these ϖ). N^{(s)}_{n,σ} is the corresponding quasi-norm (1.2); it decreases in n. For a Hamiltonian G with coefficients on a set 𝒟 of real sequences let

    ‖G‖_{n,σ;𝒟} = N^{(p)}_{n,σ}([G]^p_𝒟),    ‖G‖'_{n,σ;𝒟} = N^{(p')}_{n,σ}([G]'_𝒟).      Then   N^{(p')}_{n,σ}([G]^{p'}_𝒟) ≤ ‖G‖_{n,σ;𝒟}^β,  β = 3/2,       (4.3)

because Σ_msup_ξΣ_ηx^β ≤ (Σ_msup_ξΣ_ηx)^β for families x≥0. So values are measured with the exponent p<1/2 and Lipschitz constants with the exponent p'>1/2.

**Lemma 7 (start of the iteration).** Let σ_\* = 20 in Proposition 6. Then ‖P̃‖\_{0,4;𝒱}+(‖P̃‖'_{0,4;𝒱})^{p/p'} ≤ C_M|μ|^p for |μ|≤μ_1.

*Proof.* Let γ be the weight of Section 3 and s∈{p,p'}. As s(M/2−L−3) ≥ 2, we have (j³ρ_0(j))^s ≤ j^{−2} ≤ c_2^{−1}γ_j, so the O-parts are bounded by those of Section 3, because σ_\* ≥ 4+log(1/c_2). For the R-part let m+ξ be a monomial of P̃, d = |m+ξ|, and let η\*∈m have the largest label in m. Since m+ξ is not lh, |ξ| ≤ 2d^{1/2}|η\*|. All the ϖ in (4.2) are
decreasing, ϖ_j ≤ j³ρ_0(j), and ϖ_{|η\*|}/ϖ_{|ξ|} ≤ max(1,|ξ|/|η\*|)^{M/2}. So W_0(m;ξ)^s ≤ (2d^{1/2})^Mc_2^{−(d−2)}γ(m−η\*), and for a family π living on non-lh monomials the R-part is ≤ C_Msup_ξΣ_{m'}γ(m')e^{σ_\*|m'|}Σ_{η\*}π_{m'+ξ+η\*}, which is at most C_M times the O-part of Section 3 with σ = σ_\*. ∎

**4.2 Cells.** For n≥0 let i_n(j) be the least i≥0 with 2κ_j2^{−i} ≤ 2^{−h_n}, and divide [−κ_j,κ_j] into 2^{i_n(j)} intervals of equal length (half-open, the last one closed). 𝒬_n is the set of all products Q = ∏Q_j of such intervals; 𝒬_{−1} = {𝒱}. As κ_j→0, i_n(j) = 0 for all but finitely many j; so 𝒬_n is a finite partition of 𝒱 into convex boxes of positive probability. 𝒬_{n+1}
refines 𝒬_n, |v−v'|_∞ ≤ 2^{−h_n} for v,v'∈Q∈𝒬_n (n≥0), and by (0.1), for Q∈𝒬_n, n≥−1,

    |Q_j|^{−1} ≤ max(j^K/(2c_0), 2^{h_n+1}).                                                                              (4.4)

This is the only place where the lower bound in (0.1) is used. Given v∈Q, the coordinates v_j are independent and uniformly distributed on Q_j. We write ℙ(·|Q), 𝔼[·|Q] for conditional probabilities and expectations.

**Lemma 8.** Let Q∈𝒬_{n−1}, n≥0, and let ω: Q→ℝ^ℕ satisfy

    |ω_j(v)−j²| ≤ 1/4,   Lip_Q(ω_j−v_j) ≤ 1/4     for all j.                                                               (4.5)

(a) If 0≠ℓ∈ℤ^ℕ has finite support and u>0, then ℙ(|ℓ·ω(v)| ≤ u | Q) ≤ 3u·max_{j∈supp ℓ}|Q_j|^{−1}.
(b) Let m be a monomial with 0<|ℓ(m)|_1 ≤ 𝖽, |m| ≤ 𝖽+2, 𝖽≥2, and |ℓ(m)·ω(v)| ≤ 1/4 for some v∈Q. Then ν_1(m) ≤ 2(𝖽+2)^{1/2}ν_2(m), and j ≤ 2𝖽·max(1,ν_3(m))² for all j∈supp ℓ(m).

*Proof.* (a) (This slicing argument is taken from Tong–Li.) Let d_j = sgn ℓ_j. If v,v+td∈Q, t>0, then ℓ·ω(v+td)−ℓ·ω(v) ≥ Σ|ℓ_j|t−¼Σ|ℓ_j|t = ¾|ℓ|\_1t. So on each line in the direction d the set {|ℓ·ω|≤u} has length ≤ 8u/(3|ℓ|\_1) in t. Fix the coordinates outside supp ℓ. The box ∏_{j∈supp ℓ}Q_j is, up to a null set, the disjoint union of the segments in the
direction d that enter through its faces; as |d_j| = 1, the volume element is dy dt with y in the face, and the face orthogonal to the j-th axis has the area vol/|Q_j|. So the conditional probability is ≤ (8u/(3|ℓ|\_1))Σ_{j∈supp ℓ}|Q_j|^{−1}.
(b) If ν_1 > 2(𝖽+2)^{1/2}ν_2, then m is lh and |ℓ(m)·ω| ≥ 7/16 by (3.5). Let ν'_1≥ν'_2≥… be the labels of ℓ = ℓ(m), j counted |ℓ_j| times; so ν'_i ≤ ν_i(m). We have |Σℓ_jj²| ≤ ¼+¼𝖽 ≤ 𝖽, and |ℓ|_1 is even because Σℓ_j = 0. If |ℓ|_1 = 2, then ℓ = ±(e_a−e_b), a≠b, and a+b ≤ |a²−b²| ≤ 𝖽. Let |ℓ|_1≥4. If ν'_1,ν'_2 have the same sign in ℓ, then
ν'_1² ≤ 𝖽+𝖽ν'_3²; otherwise ν'_1≠ν'_2 and ν'_1 ≤ ν'_1²−ν'_2² ≤ 𝖽+𝖽ν'_3². ∎

**4.3 Deferral.** In the situation of Lemma 8, for Q'∈𝒬_n, Q'⊂Q, let Res(Q') be the set of all finitely supported ℓ≠0 with Σℓ_j = 0 such that

    |ℓ|_1 > 𝖽_n   or   inf_{v∈Q'}|ℓ·ω(v)| < 2^{−H_n}.

So |ℓ·ω| ≥ 2^{−H_n} on Q' and |ℓ|_1≤𝖽_n for the other ℓ≠0. If ℓ∈Res(Q') and |ℓ|_1≤𝖽_n, then by (4.5) |ℓ·ω| ≤ 2^{−H_n}+(5/4)𝖽_n2^{−h_n} ≤ 2^{1−H_n} on all of Q'.

**Lemma 9 (deferral).** Let H_0 be large, let (4.5) hold on Q∈𝒬_{n−1}, n≥0, let s∈{p,p'}, σ−δ_n≥0, and let π be a family that lives on {m: ℓ(m)≠0, |m| ≤ |ℓ(m)|_1+2}. For v∈Q let Q'(v) be the cell of 𝒬_n that contains v, and π^{res}_m = π_m1{ℓ(m)∈Res(Q'(v))}. Then

    𝔼[N^{(s)}_{n+1,σ−δ_n}(π^{res}) | Q] ≤ 2^{−0.046H_n}N^{(s)}_{n,σ}(π).                                                      (4.6)

*Proof.* We split the monomials into three classes. *Class I:* |ℓ(m)|\_1 > 𝖽_n. Then |m|>𝖽_n, and the change from σ to σ−δ_n gives the factor e^{−δ_n(|m|−2)} ≤ e^{−δ_n(𝖽_n−2)} ≤ 2^{−H_n}; the last inequality holds for all n≥0 if H_0 ≥ C_K, because δ_n ≥ cα^{−n} while 𝖽_n = 2^{(ιH_0/4)α^n} grows exponentially in α^n. For the other monomials |m| ≤ 𝖽_n+2 =: 𝖽'. Let N\* = 4𝖽'^{1/2}N_{n+1}.

*Class II:* |ℓ(m)|\_1≤𝖽_n, ν_3(m) ≥ N\*, and ν_1(m) ≤ 2𝖽'^{1/2}ν_2(m). Here the change of the weights from n to n+1 gives, for every such m and without any expectation, the factor ϑ^s ≤ 2^{−(H_n−H_{n−1})}, where ϑ := (N_n/N_{n+1})^L = 2^{−(H_n−H_{n−1})/p}. To see this let g_{n'} = ρ_{n'}/ρ_n for n+1≤n'≤∞ (N_∞ := ∞). This function is ≤1 and nonincreasing in j, equal to
(N_n/j)^L for N_n≤j≤N_{n'} and constant for j≥N_{n'}; so g_{n'}(j)/g_{n'}(j') ≤ (j'/j)^L if j≤j', and g_{n'}(j) ≤ g_{n+1}(j) = ϑ for j≥N_{n+1}. *O-part:* if m = m'+ξ+η, then m' contains one of the three largest labels of m; so the weight of m' decreases at least by the factor ϑ^s. *R-part:* let m = m'+ξ, let η\*∈m' have the largest label in m'; then m'−η\* contains a label
≥ν_3(m). For ϖ_j = j^tρ_{n'}(j), n'≥n+1, we have ϖ(m')/ϖ_{|ξ|} ≤ W_n(m';ξ)·X with X := g_{n'}(m')/g_{n'}(|ξ|) = [g_{n'}(|η\*|)/g_{n'}(|ξ|)]·g_{n'}(m'−η\*).
  – If |ξ|≤|η\*|, or if |ξ|>|η\*| and ν_3(m)≥N_{n'}, then the bracket is ≤1, and X ≤ g_{n'}(ν_3(m)) ≤ ϑ.
  – If |ξ|>|η\*| and ν_3(m)<N_{n'}, then |ξ| = ν_1(m), |η\*| = ν_2(m), and X ≤ (|ξ|/|η\*|)^Lg_{n'}(ν_3(m)) ≤ (2𝖽'^{1/2})^L(N_n/N\*)^L ≤ ϑ.
So W_{n+1}(m';ξ) ≤ ϑW_n(m';ξ).

*Class III:* the other m with ℓ(m)∈Res(Q') and |ℓ(m)|_1≤𝖽_n, for some child Q'⊂Q. For them |ℓ(m)·ω| ≤ 2^{1−H_n} ≤ 1/4 on Q', so ν_1(m) ≤ 2𝖽'^{1/2}ν_2(m) by Lemma 8(b), hence ν_3(m)<N*, and supp ℓ(m)⊂[1,Λ_n], Λ_n := 2𝖽_nN*². So class III is contained in the set 𝓡 = {m: 0<|ℓ(m)|_1≤𝖽_n, supp ℓ(m)⊂[1,Λ_n]}, which does not depend on Q'; we estimate the expectation of the contribution of all m∈𝓡. For every ℓ≠0 with |ℓ|_1≤𝖽_n and supp ℓ⊂[1,Λ_n]

    ℙ(ℓ∈Res(Q'(v)) | Q) ≤ ℙ(|ℓ·ω(v)| ≤ 2^{1−H_n} | Q) ≤ 𝔭_n := 6·2^{−H_n}max(Λ_n^K/(2c_0), 2^{h_{n−1}+1})                       (4.7)

by Lemma 8(a) and (4.4). *O-part.* Fix the outer multiset m', and consider m = m'+ξ+η.
  (i) If η = ξ̄, then ℓ(m) = ℓ(m') does not depend on ξ; so the expectation of sup_ξπ_{m'+ξ+ξ̄}1{ℓ(m')∈Res} (with supp ℓ(m')⊂[1,Λ_n], |ℓ(m')|\_1≤𝖽_n) is ≤ 𝔭_nsup_ξπ_{m'+ξ+ξ̄}.
  (ii) Let η≠ξ̄ and m∈𝓡. If ξ̄∈m', there are at most |m'| ≤ 𝖽_n possibilities for ξ. If ξ̄∉m', then ξ̄∉m, so |ξ|∈supp ℓ(m), and there are at most 2Λ_n possibilities for ξ. Replacing the supremum over these ξ by the sum we see that the expectation of sup_ξΣ_{η≠ξ̄} is ≤ (2Λ_n+𝖽_n)𝔭_nsup_ξΣ_ηπ_{m'+ξ+η}.
*R-part.* The rows with |ξ|≤Λ_n contribute at most 2Λ_n𝔭_nR(π) (sum instead of supremum). If |ξ|>Λ_n and m = m'+ξ∈𝓡, then |ξ|∉supp ℓ(m), so ξ̄∈m', m' = m''+ξ̄, ℓ(m) = ℓ(m''), and W_{n+1}(m';ξ) = sup_ϖϖ(m'') ≤ (j³ρ_{n+1})(m''). So the sum over m' in such a row is at most
Σ_{m''}(j³ρ_{n+1})(m'')^se^{σ|m''|}sup_ζπ_{m''+ζ+ζ̄}1{ℓ(m'')∈Res, supp ℓ(m'')⊂[1,Λ_n], |ℓ(m'')|\_1≤𝖽_n}, which does not depend on ξ and was estimated in (i). Altogether class III contributes at most (4Λ_n+𝖽_n+2)𝔭_nN^{(s)}_{n,σ}(π).

Finally Λ_n ≤ 100𝖽_n²N_{n+1}² = 100·2^{(ι/2+5/L)H_n} with K(ι/2+5/L) = ι_0/2+5/L_0 ≤ 10^{−4}, so Λ_n^K ≤ 100^K2^{10^{−4}H_n}, and h_{n−1} = (1+ι)H_n/α ≤ 0.9525H_n for n≥1. So (4Λ_n+𝖽_n+2)𝔭_n ≤ 2^{−0.047H_n} for large H_0 (also for n=0, where h_{−1} = 0). As H_n−H_{n−1} ≥ (1−1/α)H_n ≥ 0.0476H_n, the sum of the three factors is ≤ 2^{−0.046H_n}. ∎

The case (i), where infinitely many ξ share one small divisor, is the reason for having the supremum inside the sum in (1.2). It corresponds to the terms J_jz^{m'}, j→∞: a low resonance that modulates the frequencies of all high modes.

## 5. One step of the iteration

**5.1 Setting.** Fix n≥0 and Q∈𝒬_{n−1}, write 𝖧 := H_n, and let σ_0 = 3, σ_{n+1} = σ_n−2δ_n; so σ_n>1. On Q let a real Hamiltonian

    N_ω+E⁰+E¹+S,   P_0E⁰ = E⁰, P_1E¹ = E¹, P_2S = S,   E⁰ and E¹ contain no monomials with ℓ(m) = 0,                                (5.1)

be given, where ω satisfies (4.5). Let A = ‖E⁰‖, B = ‖E¹‖, A' = ‖E⁰‖', B' = ‖E¹‖' and 𝔰' = ‖S‖' be the quasi-norms at (n,σ_n;Q), let ‖S‖_{n,σ_n;Q} ≤ 𝔰 ≤ 1, and put D = B+𝔰2^{p𝖧}A. We assume

    A ≤ 2^{−.85𝖧},   D ≤ 2^{−.45𝖧},   2^{p𝖧}(A+D) ≤ 2^{−.05𝖧−.4H_0},   A' ≤ 2^{−.65𝖧},   B' ≤ 2^{−.05𝖧},   𝔰' ≤ 2^{.56𝖧}.               (5.2)

Δ denotes numbers of the form C((n+2)𝖽_n)^C with absolute constants C that may change from line to line (finitely many times). These constants C come only from Lemmas 1, 2 and the number of steps below, not from ι_0 and L_0; so we can choose the absolute constant ι_0 so small, and then H_0 so large, that Δ ≤ 2^{𝖧/1000} for all of them. *Budget of σ:* the losses in
Lemmas 1 and 2 are taken to be δ_n/8 each time; Y and F¹ are estimated at σ_n−δ_n/4, W at σ_n−δ_n, and in the estimate of the expectations Lemma 9 costs another δ_n.

Let Q'∈𝒬_n, Q'⊂Q. For a Hamiltonian X let X^{(0)}, X^{res}, X^{nr} be the parts with ℓ(m) = 0, with ℓ(m)∈Res(Q'), and with all other m; these projections commute with P_0,P_1,P_2. On Q' define F = F⁰+F¹,

    F⁰_m = iE⁰_m/(ℓ(m)·ω) if ℓ(m)∉Res(Q'), and 0 otherwise;     Y = E¹+P_1{S,F⁰};     F¹_m = iY_m/(ℓ(m)·ω) if 0≠ℓ(m)∉Res(Q'), and 0 otherwise.

These are real, and by (1.1) {N_ω,F⁰} = −(E⁰)^{nr}, {N_ω,F¹} = −Y^{nr}; ord F¹ ≥ 1.

**Proposition 10.** If H_0 is large (depending only on K,c_0,M), then on Q', up to a constant,

    e^{ad_F}(N_ω+E⁰+E¹+S) = N_{ω⁺}+E⁰⁺+E¹⁺+S⁺,                                                                       (5.3)

again of the form (5.1), and with all quasi-norms on the left hand sides and of (·)^{res} taken at (n+1,σ_{n+1};Q')

    ‖E⁰⁺‖ ≤ ‖(E⁰)^{res}‖+2^{−.049𝖧−.4H_0}A,       ‖E¹⁺‖ ≤ ‖Y^{res}‖+2^{−.049𝖧−.4H_0}(A+D),       ‖S⁺−S‖ ≤ 2^{−.049𝖧−.4H_0}(𝔰+A+D),            (5.4)
    ‖E⁰⁺‖' ≤ ‖(E⁰)^{res}‖'+2^{−.72𝖧},    ‖E¹⁺‖' ≤ ‖Y^{res}‖'+2^{−.12𝖧},    ‖S⁺‖' ≤ 𝔰'+2^{.555𝖧},                                 (5.5)
    |ω⁺−ω|_∞ ≤ min{2^{−1.12𝖧}, [2^{−.049𝖧−.4H_0}(𝔰+A+D)]^{1/p}},    Lip_{Q'}(ω⁺_j−ω_j) ≤ 2^{−.08𝖧},    ‖F‖_{n,1;Q'} ≤ 2^{−.049𝖧−.4H_0}.       (5.6)

Moreover, for Q' = Q'(v), with v uniformly distributed in Q,

    𝔼[‖(E⁰)^{res}‖|Q] ≤ 2^{−.046𝖧}A,   𝔼[‖Y^{res}‖|Q] ≤ 2^{−.045𝖧}D,   𝔼[‖(E⁰)^{res}‖'|Q] ≤ 2^{−.046𝖧}A',   𝔼[‖Y^{res}‖'|Q] ≤ 2^{−.095𝖧}.        (5.7)

*Proof.* (a) *Generators.* If ℓ(m)∉Res(Q'), ℓ(m)≠0, then |ℓ·ω|^{−1} ≤ 2^𝖧 and Lip_{Q'}(1/(ℓ·ω)) ≤ (5/4)𝖽_n2^{2𝖧} on Q'. So, with (4.3), at (n,σ_n;Q')

    ‖F⁰‖ ≤ a := 2^{p𝖧}A ≤ 2^{−.45𝖧},     ‖F⁰‖' ≤ 2^{.6𝖧}A'+Δ2^{1.2𝖧}A^β ≤ Δ2^{−.05𝖧}.                                               (5.8)

By Lemmas 1 (l=1) and 2, at (n,σ_n−δ_n/4;Q'), and using 𝔰≤1,

    ‖Y‖ ≤ B+Δ𝔰a ≤ ΔD,     ‖Y‖' ≤ B'+Δ(𝔰'a^β+‖F⁰‖') ≤ Δ(2^{−.05𝖧}+2^{(.56−.675)𝖧}) ≤ Δ2^{−.05𝖧},
    ‖F¹‖ ≤ b := Δ2^{p𝖧}D (with a fixed Δ),     ‖F¹‖' ≤ 2^{.6𝖧}‖Y‖'+Δ2^{1.2𝖧}D^β ≤ Δ(2^{.55𝖧}+2^{(1.2−.675)𝖧}) ≤ Δ2^{.55𝖧}.                                   (5.9)

By (5.2) a+b ≤ Δ2^{−.05𝖧−.4H_0} and (a+b)^β ≤ Δ2^{−.075𝖧}. In particular these numbers, multiplied by the factor Cδ_n^{−3} of Lemma 1, are ≤ 1/2; so in all sums over l below the first term dominates.

(b) *Algebra.* With E = E⁰+E¹ we have

    e^{ad_F}(N_ω+E+S) = N_ω+E+S−(E⁰)^{nr}−Y^{nr}+{S,F}+W,   W = {E,F}+Σ_{l≥2}(1/l!)[ad_F^l(E+S)−ad_F^{l−1}((E⁰)^{nr}+Y^{nr})].

By Lemma 2(b) P_0{S,F} = 0 and P_1{S,F} = P_1{S,F⁰}, because ord S≥2, ord F¹≥1. So (5.3) holds with

    E⁰⁺ = (E⁰)^{res}+P_0W,   E¹⁺ = Y^{res}+(P_1W−(P_1W)^{(0)}),   N_{ω⁺}−N_ω = Y^{(0)}+(P_1W)^{(0)},   S⁺ = S+P_2{S,F}+P_2W;

note that X = P_1X = X^{(0)} means X = Σc_jJ_j = Σc_jq_jq̃_j+const, and that Y^{(0)} = (P_1{S,F⁰})^{(0)}.

(c) *Which words contribute.* By Lemma 2(b) a bracket with F¹ does not lower the order (0, 1 or 2) of a Hamiltonian, and a bracket with F⁰ lowers it at most by one. So the words that contribute to P_0W contain, besides the root, at least k letters F⁰, where k=0 for the roots E⁰ and (E⁰)^{nr}, k=1 for the roots E¹ and Y^{nr}, and k=2 for
the root S. For P_1W we have k=0 for the roots E⁰,(E⁰)^{nr},E¹,Y^{nr}, and k=1 for the root S (where l≥2). Now apply Lemma 1 and Lemma 2(a). As 𝔰a = 𝔰2^{p𝖧}A ≤ D,

    ‖P_0W‖ ≤ Δ[A(a+b)+Da+𝔰a²] ≤ Δ2^{p𝖧}A(A+D),
    ‖P_1W‖ ≤ Δ[(A+D)(a+b)+𝔰a(a+b)] ≤ Δ2^{p𝖧}(A+D)²,        ‖P_2W‖+‖P_2{S,F}‖ ≤ Δ(𝔰+A+D)(a+b) ≤ Δ2^{p𝖧}(A+D)(𝔰+A+D).

With (5.2) this is (5.4). The coefficient of q_jq̃_j is a term of the O-part (m=∅, ξ=(j,+), η=(j,−)), hence |ω⁺−ω|_∞^p ≤ Δ[𝔰a+2^{p𝖧}(A+D)²], which is ≤ 2^{−.049𝖧−.4H_0}(𝔰+A+D) and, by (5.2), ≤ Δ(2^{−.45𝖧}+4·2^{(.4−.9)𝖧}) ≤ 2^{−.448𝖧} = 2^{−1.12p𝖧}.

(d) *Lipschitz constants.* Now all quasi-norms are taken with the exponent p'. By (4.3), (5.2), (5.8), (5.9) we have the following bounds for the sizes N([·]^{p'}) and the Lipschitz quasi-norms ‖·‖' (up to factors Δ; the table contains the exponents of 2^𝖧):

    Hamiltonian:        E⁰, (E⁰)^{nr}      E¹, Y^{nr}      S        F⁰         F¹
    size:               −1.275             −.675           0        −.675      −.075
    ‖·‖':               −.65               −.05            .56      −.05       .55

By (1.4), with the numbers k from (c), the exponents of the largest terms are, for P_0W,

    root E⁰ (k=0): −.65−.075, −1.275+.55;    roots E¹,Y^{nr} (k=1): −.05−.675, −.675−.05, −.675−.675+.55;    root S (k=2): .56−1.35, −.05−.675, −1.35+.55,

all ≤ −.725; for P_1W

    roots E⁰,(E⁰)^{nr},E¹,Y^{nr} (k=0): −.05−.075, −.675+.55;    root S (k=1, l≥2): .56−.675−.075, −.05−.075, −.675+.55,

all ≤ −.125; for P_2{S,F}+P_2W (k=0) they are ≤ max(.56−.075, .55) = .55. This gives (5.5), and Lip(ω⁺_j−ω_j)^{p'} ≤ ‖Y‖'+‖P_1W‖' ≤ Δ2^{−.05𝖧} ≤ 2^{−.048𝖧} gives the second bound in (5.6). The last bound in (5.6) is the bound for a+b (σ_n−δ_n/4 ≥ 1).

(e) *Expectations.* (E⁰)^{res} is treated by Lemma 9 with the families [E⁰]^p_Q and [E⁰]'\_Q; they live on reduced monomials, for which |m| = |ℓ(m)|\_1. For Y we need families that do not depend on the child Q'. On every Q' we have |F⁰_m|^p ≤ 2^{p𝖧}sup_Q|E⁰_m|^p and Lip_{Q'}(F⁰_m)^{p'} ≤ 2^{p'𝖧}Lip_Q(E⁰_m)^{p'}+Δ2^{2p'𝖧}sup_Q|E⁰_m|^{p'}. If we insert these
families in Lemma 1 and Lemma 2(a), we get families π^Y, π'^Y with sup_{Q'}|Y_m|^p ≤ π^Y_m, Lip_{Q'}(Y_m)^{p'} ≤ π'^Y_m that are the same for all Q', live on {|m| ≤ |ℓ(m)|_1+2} (as Y = P_1Y; see the definition of 𝒫 in the proof of Lemma 2), and satisfy the bounds of (5.9), N^{(p)}(π^Y) ≤ ΔD, N^{(p')}(π'^Y) ≤ Δ2^{−.05𝖧}, at (n,σ_n−δ_n). Lemma 9, applied to their
restrictions to {ℓ(m)≠0}, gives (5.7). ∎

*Remark.* The Lipschitz constant of F¹ contains three small divisors and grows like 2^{.55𝖧}; so the transformations are not Lipschitz functions of v in the limit. This does no harm, because the Lipschitz constant of S enters only together with F⁰, which is small enough.

## 6. The iteration

Fix I with 0<I_j≤j^{−M}, and define H_0 by |μ|^p = 2^{−.9H_0}, that is H_0 = (4/9)log_2(1/|μ|). So "H_0 large" means "|μ| small". Let P̃ be as in Proposition 6 with σ_* = 20. By Lemmas 7 and 2, on 𝒱

    N_λ+P̃ = N_{ω_0}+E⁰_0+E¹_0+S_0,   E⁰_0 = P_0P̃,  S_0 = P_2P̃,  E¹_0 = P_1P̃−(P_1P̃)^{(0)},  N_{ω_0}−N_λ = (P_1P̃)^{(0)}   (up to constants),

and with a constant C_5≥1 that depends only on M, at (0,σ_0;𝒱),

    ‖E⁰_0‖, ‖E¹_0‖, ‖S_0‖ ≤ C_5|μ|^p,    ‖E⁰_0‖', ‖E¹_0‖', ‖S_0‖' ≤ C_5|μ|^{p'} = C_52^{−1.35H_0},    |ω_0−λ|_∞, sup_jLip_𝒱(ω_{0,j}−λ_j) ≤ C_5|μ|.           (6.1)

Put 𝔰 = 2C_5|μ|^p. We construct sets 𝒱 = 𝒢_0⊃𝒢_1⊃…, where 𝒢_n is a union of cells of 𝒬_{n−1}, and on each cell Q∈𝒬_{n−1}, Q⊂𝒢_n, a Hamiltonian N_{ω_n}+E⁰_n+E¹_n+S_n as in (5.1), whose quasi-norms A_n = ‖E⁰_n‖, B_n = ‖E¹_n‖, A'_n = ‖E⁰_n‖', B'_n = ‖E¹_n‖' at (n,σ_n;Q) satisfy

    A_n ≤ C_5|μ|^p2^{−.85(H_n−H_0)},   B_n ≤ C_5|μ|^p2^{−.45(H_n−H_0)},   A'_n ≤ 2^{−.65H_n},   B'_n ≤ 2^{−.05H_n},                               (6.2)

and, moreover, ‖S_n‖ ≤ 𝔰, ‖S_n‖' ≤ 2^{.56H_n} and (4.5) for ω_n. For n=0 this holds by (6.1), by Lemma 4 and since H_0 is large. Suppose that it holds for n on Q. Then D_n := B_n+𝔰2^{pH_n}A_n satisfies

    D_n ≤ C_5|μ|^p2^{−.45(H_n−H_0)}(1+2C_52^{−.9H_0+.4H_0}) ≤ 2C_5|μ|^p2^{−.45(H_n−H_0)} = 2C_52^{−.45H_n−.45H_0},    A_n ≤ C_52^{−.85H_n−.05H_0},             (6.3)

so (5.2) holds for large H_0, and Proposition 10 can be applied on Q. It gives on every child Q'∈𝒬_n of Q a new Hamiltonian N_{ω_{n+1}}+E⁰_{n+1}+E¹_{n+1}+S_{n+1}. *We define 𝒢_{n+1} as the union of all children Q'⊂𝒢_n on which (6.2) holds with n+1 instead of n.* The other properties are automatic: by (5.4) and 𝔰+A_i+D_i ≤ 5C_5|μ|^p we have
Σ_i‖S_{i+1}−S_i‖ ≤ 5C_5|μ|^pΣ_i2^{−.049H_i−.4H_0} ≤ C_5|μ|^p; ‖S_{n+1}‖' ≤ 2^{.56H_n}+2^{.555H_n} ≤ 2^{.56H_{n+1}}; and by (5.6), (6.1) and Lemma 4

    |ω_{n+1}−λ|_∞ ≤ C_5|μ|+Σ_i[5C_5|μ|^p2^{−.4H_0−.049H_i}]^{1/p} ≤ C_M|μ|,    Lip_{Q'}(ω_{n+1,j}−v_j) ≤ 1/16+C_5|μ|+Σ_i2^{−.08H_i} ≤ 1/4 .                 (6.4)

**Proposition 11.** Let 𝒢_∞ = ∩𝒢_n. If |μ| is small (depending only on K,c_0,M), then the probability of 𝒢_∞ is at least 1−C|μ|^{1/1000}.

*Proof.* A_{n+1},B_{n+1},… are functions of v∈𝒢_n that are constant on the cells of 𝒬_n. We write 𝔼[X;𝒢'] for the integral of X over a set 𝒢', and 𝐀_0 = A_0, 𝐁_0 = B_0, 𝐀_n = 𝔼[A_n;𝒢_{n−1}], 𝐁_n = 𝔼[B_n;𝒢_{n−1}] for n≥1. By (5.4) and (5.7), summed over the cells Q⊂𝒢_n of 𝒬_{n−1}, for large H_0

    𝐀_{n+1} ≤ (2^{−.046H_n}+2^{−.049H_n})𝔼[A_n;𝒢_n] ≤ 2^{−.0455H_n}𝐀_n,
    𝐁_{n+1} ≤ 2^{1−.045H_n}𝔼[A_n+D_n;𝒢_n] ≤ 2^{1−.045H_n}(𝐀_n+𝐁_n+𝔰2^{pH_n}𝐀_n).

Since Σ_{i<n}H_i = (H_n−H_0)/(α−1) = 20(H_n−H_0), the first line gives 𝐀_n ≤ C_5|μ|^p2^{−.91(H_n−H_0)}. Then 𝔰2^{pH_n}𝐀_n ≤ C_5|μ|^p·2C_52^{(−.9+.4)H_0}2^{−.51(H_n−H_0)} ≤ C_5|μ|^p2^{−.5(H_n−H_0)}, and induction gives 𝐁_n ≤ C_5|μ|^p2^{−.5(H_n−H_0)}: indeed 𝐁_{n+1} ≤ 6·2^{−.045H_n}C_5|μ|^p2^{−.5(H_n−H_0)}, and 2^{−.5(H_{n+1}−H_n)} = 2^{−.025H_n}.
By Markov's inequality the probability that v∈𝒢_n violates one of the first two conditions in (6.2) for n+1 is at most 2^{−.06(H_{n+1}−H_0)}+2^{−.05(H_{n+1}−H_0)}.

Next, by (5.5), (5.7) and (6.2), 𝔼[A'\_{n+1};𝒢_n] ≤ 2^{−.696H_n}+2^{−.72H_n} and 𝔼[B'\_{n+1};𝒢_n] ≤ 2^{−.095H_n}+2^{−.12H_n}, while the thresholds are 2^{−.65H_{n+1}} = 2^{−.6825H_n} and 2^{−.05H_{n+1}} = 2^{−.0525H_n}. So the other two conditions are violated with probability at most 4·2^{−.0135H_n}. As H_{n+1}−H_0 ≥ .05(n+1)H_0, the sum over n≥0 of all these
probabilities is ≤ C2^{−.0025H_0} = C|μ|^{.0025·4/9}. ∎

For v∈𝒢_∞ we have, at the point v, real generators F_n = F_n⁰+F_n¹ (n≥0) with

    e^{ad_{F_n}}(N_{ω_n}+E_n+S_n) = N_{ω_{n+1}}+E_{n+1}+S_{n+1},   E_n = E⁰_n+E¹_n,   ‖F_n‖_{n,1;{v}} ≤ 2^{−.049H_n−.4H_0},   ‖E_n‖_{n,1;{v}} ≤ 2^{−.4H_n},   ‖S_n‖_{n,1;{v}} ≤ 𝔰,          (6.5)

and |ω_{n+1}−ω_n|_∞ ≤ 2^{−1.12H_n}. Let ω_∞ = lim ω_n; so |ω_∞−λ(v)|_∞ ≤ C_M|μ|.

**Lemma 12.** For almost every v∈𝒢_∞ the numbers ω_{∞,j}(v), j≥1, are linearly independent over ℚ.

*Proof.* Let ℓ≠0 be a finitely supported integer vector. If v∈𝒢_∞ and ℓ·ω_∞(v) = 0, then |ℓ·ω_n(v)| ≤ 2|ℓ|\_12^{−1.12H_n} for all n. By Lemma 8(a) and (4.4), applied on the cells of 𝒬_{n−1} in 𝒢_n, the probability of this is at most C_ℓ2^{−1.12H_n}·2^{h_{n−1}} for large n, and h_{n−1} ≤ .96H_n. Let n→∞. ∎

## 7. The torus and the solutions

**7.1 Spaces.** Let ρ_♭(j) = j³ρ_∞(j) = j^{3−M/2}, g_j = γ_j^{1/p} with the weight γ of Section 3, and χ_j = j^{−2}g_j. Since g_j ≥ c_2^{5/2}j^{−5} and M/2≥10, we have ρ_∞ ≤ ρ_♭ ≤ C_6χ ≤ C_6g with C_6 = c_2^{−5/2} = 10⁵, so X_{ρ_∞}⊂X_{ρ_♭}⊂X_χ⊂X_g. Moreover Σg_j² ≤ Σγ_j ≤ 1, Σj²χ_j² ≤ 1, Σj²ρ_♭(j)²<∞. So Ω is defined on X_g×X_g, and
N_ω, ω_j = O(j²), is analytic and bounded on bounded sets of X_{ρ_♭} and of X_χ; its vector field maps X_{ρ_∞} into X_{ρ_♭} and X_χ into X_g. Let v∈𝒢_∞ be fixed.

**7.2 The maps of Section 6.** We use Lemma 3(a) with s=p, σ=1, 𝗋=4 (note p(1+log 4)<1) for the weight systems 𝔴_n^p and for ϖ = ρ_∞ and ϖ = ρ_♭; its hypotheses hold by (4.2). By (6.5), for both ϖ and for small |μ| (recall |μ| = 2^{−(9/4)H_0}),

    |F_n|_{ϖ,4} ≤ e_n,   sup_ξΣ_η|∂_ξ∂_ηF_n(z)| ≤ e_n   on B_ϖ(4),   e_n := C2^{−(.049H_n+.4H_0)/p},   Σe_n ≤ C2^{−1.12H_0} ≤ |μ|^{2/5}.                  (7.1)

Let 𝗋_n = 2+2Σ_{i≥n}e_i. So |X_{F_n}|\_ϖ ≤ e_n on B_ϖ(4). By Lemma 3(b) (with 𝗋=3) φ^1_{F_n} is defined on B_ϖ(3), it maps B_ϖ(𝗋_{n+1}) into B_ϖ(𝗋_n), and ‖Dφ^1_{F_n}−1‖ ≤ Ce_n there by Cauchy's estimate. So Ψ_n := φ^1_{F_0}∘…∘φ^1_{F_{n−1}} is defined on B_ϖ(𝗋_n)⊃B_ϖ(2) with values in B_ϖ(5/2), and, since |Ψ_{n+1}−Ψ_n|\_ϖ = |Ψ_n∘φ^1_{F_n}−Ψ_n|\_ϖ ≤ Ce_n, Ψ_n converges uniformly on B_ϖ(2) to an analytic map Ψ_∞, |Ψ_∞(z)−z|\_ϖ ≤ C|μ|^{2/5}, ‖DΨ_∞−1‖ ≤ C|μ|^{2/5} on B_ϖ(3/2). All
these maps preserve the real subspace and Ω (on X_{ρ_♭}). By (6.5) and Lemma 3(b), applied to the series N_{ω_n}+E_n+S_n, which converge absolutely on B_{ρ_♭}(4), and by induction

    (N_λ+P̃)∘Ψ_n = N_{ω_n}+E_n+S_n+const     on B_{ρ_♭}(𝗋_n)⊃B_{ρ_♭}(2).                                                              (7.2)

**7.3 Solutions of the reduced equation.** Let G̃ = N_λ+P̃. For θ∈𝕋^ℕ let z_θ be the point with the coordinates I_j^{1/2}e^{−iθ_j} at (j,+) and I_j^{1/2}e^{iθ_j} at (j,−), and z^{(n)}(t) = z_{θ+tω_n}, n≤∞. Then |z^{(n)}(t)|\_{ρ_∞} ≤ 1. In X_{ρ_♭} the curve z^{(n)} is C¹ with the derivative X_{N_{ω_n}}(z^{(n)}(t)), since the j-th components of its first and second derivatives are
O(j^{−1}ρ_♭(j)) and O(jρ_♭(j)). We claim

    DΨ_n(z)X_{G̃∘Ψ_n}(z) = X_{G̃}(Ψ_n(z))     for |z|_{ρ_∞} ≤ 1.                                                             (7.3)

As Ψ_n(z)∈X_{ρ_∞}, both vector fields X_{G̃∘Ψ_n}(z), X_{G̃}(Ψ_n(z)) are in X_{ρ_♭}, and for ζ∈X_{ρ_♭} (1.7) gives iΩ(X_{G̃∘Ψ_n}(z),ζ) = dG̃(Ψ_n(z))[DΨ_n(z)ζ] = iΩ(X_{G̃}(Ψ_n(z)),DΨ_n(z)ζ) = iΩ(DΨ_n(z)^{−1}X_{G̃}(Ψ_n(z)),ζ). As ζ is arbitrary, (7.3) follows. On the torus 𝕋_I we have dS_n = 0, because S_n = P_2S_n. So w_n(t) := Ψ_n(z^{(n)}(t)) satisfies,
by (7.2) and (7.3),

    ẇ_n = DΨ_n(z^{(n)})X_{N_{ω_n}}(z^{(n)}) = X_{G̃}(w_n)−DΨ_n(z^{(n)})X_{E_n}(z^{(n)}).

For n→∞, |z^{(n)}(t)−z^{(∞)}(t)|\_{ρ_♭} ≤ |t||ω_n−ω_∞|\_∞→0, X_{E_n}→0 uniformly on B_{ρ_♭}(4) by (6.5) and Lemma 3(a), and every component of X_{G̃} is continuous and bounded on B_{ρ_♭}(5/2). Hence w(t) := Ψ_∞(z^{(∞)}(t)) satisfies the integrated equation w(t) = w(0)+∫_0^tX_{G̃}(w) in every component. Since w is a C¹ curve in X_{ρ_♭},

    ẇ = X_{G̃}(w),   |w(t)|_{ρ_∞} ≤ 2.                                                                                     (7.4)

**7.4 The maps of Section 3.** By Proposition 6 (σ_\* = 20) and Lemma 3(a) with s=p, ϖ=g and the weight system of Section 3 (where W(m;ξ) = (g(m)/g_{|ξ|})^p), the series P^{(i)}, P̃ and F_i^{lh} converge absolutely on B_g(𝗋_\*+1), 𝗋_\* := 10⁷ (note p(1+log(𝗋_\*+1))<20). The additional factor ν_1(m+ξ)^{2p} ≥ |ξ|^{2p} in 𝒯^♮ gives even Σ_m(m(ξ)+1)|(F_i^{lh})\_{m+ξ}|(𝗋_\*+1)^{|m|}g(m) ≤ C|ξ|^{−2}g_{|ξ|}𝒯^♮_{σ_\*}(F_i^{lh})^{1/p};
so X_{F_i^{lh}} maps B_g(𝗋_\*+1) into X_χ with |X_{F_i^{lh}}|\_χ ≤ e_i^{lh}, and |F_i^{lh}|\_{g,𝗋_\*+1}, |F_i^{lh}|\_{χ,𝗋_\*+1} ≤ e_i^{lh} (as χ≤g), where Σe_i^{lh} ≤ C|μ|. So Lemma 3(b) can be applied in X_g and in X_χ, and as in 7.2 the maps φ^1_{F_0^{lh}}∘…∘φ^1_{F_i^{lh}} converge to an analytic map Φ^{lh}: B_g(𝗋_\*−1)→B_g(𝗋_\*) with

    |Φ^{lh}(z)−z|_χ ≤ C|μ|,    (N_λ+P)∘Φ^{lh} = N_λ+P̃ on B_χ(𝗋_*−1).                                                       (7.5)

Φ^{lh} preserves the real subspace and Ω on X_g, and it maps B_χ(𝗋_\*−1) into X_χ. With H = N_λ+P the proof of (7.3) gives DΦ^{lh}(z)X_{G̃}(z) = X_H(Φ^{lh}(z)) for z∈B_χ(𝗋_\*−1): here both vector fields have values in X_g; one tests with ζ∈X_χ, for which DΦ^{lh}(z)ζ∈X_χ, and one uses the invariance of Ω on X_g×X_g and the invertibility of DΦ^{lh}(z) on X_g. Now
|w(t)|\_χ ≤ 2C_6<𝗋_\*−1, and w is a C¹ curve in X_{ρ_♭}⊂X_g. So q(t) := Φ^{lh}(w(t)) = Φ(z_{θ+tω_∞}), Φ := Φ^{lh}∘Ψ_∞, is a C¹ curve in X_g, and (Φ is analytic from B_{ρ_♭}(3/2) to X_χ)

    q̇ = DΦ^{lh}(w)X_{G̃}(w) = X_H(q).                                                                                    (7.6)

**7.5 Proof of Theorem 1.** Let 𝒢 be the set 𝒢_∞ without the null set of Lemma 12; its probability is ≥ 1−C|μ|^{1/1000}. For v∈𝒢 let ω = ω_∞ and 𝐊(θ) = Σ_jΦ(z_θ)_{(j,+)}ψ_j.

*(i)* θ↦z_θ is continuous from 𝕋^ℕ to X_{ρ_♭} (as |(z_θ)\_ξ|/ρ_♭(|ξ|) ≤ |ξ|^{−3}), Ψ_∞ is continuous on B_{ρ_♭}(2), Φ^{lh}: B_χ(𝗋_\*−1)→X_χ is continuous, and q↦Σq_jψ_j is continuous from X_χ to H²∩H¹_0, since ‖ψ_j‖\_{H²} ≤ Cj² (V_v is bounded) and Σj²χ_j = Σg_j ≤ Σγ_j. So 𝐊 is continuous as a map into H²∩H¹_0. It is injective, because Ψ_∞−id and Φ^{lh}−id have Lipschitz constants <1/2 on convex sets that
contain the points in question, and I_j>0. The points Φ(z_θ) are in the real subspace. By (7.6) and (2.4) q_j(t) = Φ(z_{θ+tω})_{(j,+)} satisfies iq̇_j = λ_jq_j+μ(|u|²u,ψ_j) for all j, where u(t) = Σq_j(t)ψ_j = 𝐊(θ+tω)∈C(ℝ;H¹_0). The right hand side is ⟨R,ψ_j⟩ with R = −u_xx+V_vu+μ|u|²u∈C(ℝ;H^{−1}), and the span of the ψ_j is dense in H¹_0; so iu(t)−iu(0) = ∫_0^tR ds in H^{−1}. As u∈C(ℝ;H²∩H¹_0), we have R∈C(ℝ;L²); so u∈C¹(ℝ;L²), and u solves (0.2) in L². As |u|²u is locally Lipschitz on H¹_0, solutions in C(ℝ;H¹_0) are
unique; so 𝐊(𝕋^ℕ) is invariant under the flow, and 𝐊 is a homeomorphism onto this compact set.

*(ii)* is Lemma 12 and (6.4).

*(iii)* On the real subspace let α_1 = −Σ_jIm(q̄_jdq_j), a continuous one-form on X_g; for q_j = I_j^{1/2}e^{−iθ_j} it is ΣI_jdθ_j, and dα_1 = −iΩ. If F is one of the real generators and c a C¹ loop, then d/dt∮_{φ_F^t∘c}α_1 = ∮_{φ_F^t∘c}dα_1(X_F,·) = −∮dF = 0 by (1.7). So the maps φ_F^1 preserve the integrals of α_1 over C¹ loops, and so does their C¹-limit Φ. The j-th basic
cycle of the torus {z_θ} is a C¹ loop in X_{ρ_♭}⊂X_g with ∮α_1 = 2πI_j. Hence the j-th action of 𝐊(𝕋^ℕ) is I_j.

*(iv)* For matrices (𝖬_{ξη}) let |𝖬|\_S be the maximum of sup_ξΣ_η|𝖬_{ξη}| and sup_ηΣ_ξ|𝖬_{ξη}|; this is an algebra norm. By (7.1) |DX_{F_n}(z)|\_S ≤ e_n on B_{ρ_∞}(4). The Picard series of the variational equation consists of absolutely convergent products of these matrices, so Dφ^1_{F_n} is given by a matrix with |Dφ^1_{F_n}−1|\_S ≤ exp(e_n)−1, and therefore |DΨ_n−1|\_S ≤ C|μ|^{2/5}; as the entries of DΨ_n converge, also |DΨ_∞−1|\_S ≤ C|μ|^{2/5} on B_{ρ_∞}(3/2). In the same way (with the O-part of the quasi-norm of Section 3 and the second bound in Lemma 3(a)) |DΦ^{lh}−1|\_S ≤ C|μ| on
B_g(𝗋_\*−1). So f := Φ(·)_{(j,+)} satisfies

    |∂f/∂z_{(j,+)}−1|+|∂f/∂z_{(j,−)}| ≤ C|μ|^{2/5}     for |z|_{ρ_∞} ≤ 1, uniformly in j.                                         (7.7)

As ω is rationally independent and θ↦f(z_θ) is continuous on 𝕋^ℕ, the limit in (iv) is ∫f(z_{θ+θ'})e^{iθ'\_j}dθ' by the Kronecker–Weyl theorem (trigonometric polynomials in finitely many angles are dense in C(𝕋^ℕ)). Let z = z_{θ+θ'}, and let z° be z with the two coordinates (j,±) replaced by 0. Then f(z) = f(z°)+∫_0^1(z_{(j,+)}∂_{(j,+)}f+z_{(j,−)}∂_{(j,−)}f)(z°+s(z−z°))ds. The term f(z°) does not depend on θ'\_j and gives no contribution, and by (7.7) the integral is
z_{(j,+)}+O(|μ|^{2/5}I_j^{1/2}). This proves (iv). ∎

## 8. What this does and does not settle; credits; delicate steps

**Settled.** The claim for the cubic equation (0.2): for M ≥ M_0(K), for every sequence I_j∈[½j^{−M},j^{−M}] (even for every sequence 0<I_j≤j^{−M}) and all small μ of either sign there is, with probability 1−O(|μ|^{1/1000}), an invariant torus of full dimension with exactly these actions; moreover one potential works for all small μ (Corollary 2). For this model (random potentials whose coefficients are, by (0.1), at least of the size of a power of 1/i; random C^∞ and real analytic potentials are not covered) and with "realistic" read as "power-law" this answers the question
of Bourgain (1996, 1998), whether almost periodic solutions with a full set of frequencies exist under a realistic (power-law) decay of the amplitudes, for equations with a potential V(x), i.e. a multiplication operator. From above only Σκ_i ≤ c_* is assumed, so V may be a rather rough function.

**Not settled.** (1) M_0(K) is a very large constant times K+1; the optimal decay is not known. (2) The potential is small (Σκ_i ≤ c_*); large potentials are not treated. (3) Only typical potentials are treated; nothing is claimed for every V that satisfies a Diophantine condition (for Fourier multipliers Tong and Li give an example in which such a condition is
not enough). (4) Periodic boundary conditions (pairs of close eigenvalues), the wave equation, and the lattice systems in Bourgain's survey of 2004 are not treated. (5) The tori are constructed for one given sequence I; nothing is said about the measure of the union of the tori in phase space.

**Due to others.** The variables q_j (instead of action-angle variables), the expansion in J_j = |q_j|²−I_j with separate treatment of the terms of degree 0 and 1, and the observation that in a one-dimensional resonance the two highest modes are controlled by the third one are used by Bourgain (J. Funct. Anal. 229 (2005), 62–94), see the account in H. Cong,
Math. Ann. 390 (2024), 671–719 (I used arXiv:2103.14777, Sections 1 and 2; I could not open Bourgain's paper itself). From the preprint of Z. Tong and Y. Li, arXiv:2610.22072v4 (20 December 2026, unrefereed; I read the introduction and the proof of persistence), which claims polynomial decay for the quintic equation on the circle with a random Fourier multiplier, I took these
ideas: to defer the terms with |ℓ·ω|<2^{−H_n}, H_n = H_0α^n, to later steps; to estimate the probability of a small divisor conditionally on coarser information about the parameters; the slicing argument in Lemma 8(a); the grouping of the orders of attachment in a Lie series (Lemma 1(a)); the two-step solution F⁰, F¹ of the homological equation in this
form; and the scaling argument in Corollary 2. No statement of that preprint is used; everything needed is proved here. Different from it are: the ℓ^p quasi-norms and their expectation, instead of a summation over trees with recorded labels; the quasi-norm with the supremum inside the sum, instead of momentum conservation; the treatment of a multiplication operator V(x)
(no momentum conservation, eigenfunctions depending on the parameters, low–high terms, Section 3); and v itself as the parameter, with moving frequencies, instead of prescribed frequencies and a counterterm.

**Steps that I regard as delicate** (for the referee): (a) Lemma 1: a Lie series can be estimated in an ℓ^s quasi-norm, s<1, without factorials; (b) the definition (1.2) of the quasi-norm with the supremum inside the sum, and case (i) in Lemma 9 (one low resonance acts on infinitely many high modes); (c) class II in Lemma 9: the n-dependent radii (4.1) pay for the
monomials with a high third label, also in the rows in which the distinguished label is the largest one; (d) the two exponents p<1/2<p': the values need p<1/2 (two small divisors, because of the twist), while the Lipschitz constants with respect to the sup norm need p'>1/2 (Lemma 4) and p'<1/α, and the bookkeeping in part (d) of the proof of Proposition 10; (e) Lemma 5
(no loss), which makes the iteration in Section 3 converge; (f) the conjugation of the unbounded vector fields in Section 7.
