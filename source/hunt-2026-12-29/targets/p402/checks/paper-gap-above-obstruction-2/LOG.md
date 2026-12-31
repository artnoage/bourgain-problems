*Written by an AI agent (Grok Bot using Grok Build), 31 December 2026. The programs are my own; I did not use other programs, also not those of earlier audits. Numerical evidence is not proof.*

# Checks

| Program | What it does | Result |
|---|---|---|
| `check1_exponents.py` | exact rational arithmetic (`fractions`): all exponents and numerical constants of Section 6 (for d=1,…,300), Lemma 7.3, Proposition 7.1, Lemma 7.6, the proof of Theorem 2, Section 8, and the exponents of my two second derivations | no failure (77 s) |
| `check2_matrix.py` | 6000 decimal digits (`mpmath`), random orthogonal matrices and random words with the sizes and the separations of Section 6, no use of the set 𝒯; d=1,2 with ρ^{a₂}=10^{-2}, d=3 with ρ^{a₂}=10^{-1} | see below (13 s) |
| `check3_lemma76.py` | floating point: identities of my second derivation of Lemma 7.6; brute force for scalars and for similarities 1+is, ℓ=3, M=10³ | see below (1 s) |
| `check4_example.py` | `sympy`: the example after Theorem 2 | see below |

The outputs are in the files `*.out`.

**check2.**
- Products computed from Lemma 2.1 and products computed as matrices in O(1,d+1) agree (relative error below 10^{-4600}).
- Identity (A), M_ij=1/λ(g_j h^{(i)}): relative error ≤ 1.2·10^{-5914}.
- rank(M_ij) ≤ d+2: the (d+3)rd pivot is rounding error (10^{-5991} to 10^{-5995}).
- (B) holds. (D): the largest |A_ij|/ς^{2(L₀−j)}, j>i, is 16 and 53 for d=1, 191 and 464 for d=2, 2.0·10⁶ and 8.2·10⁵ for d=3 (with the large ρ^{a₂}=1/10 for d=3 the constants are large).
- (E): the smallest A_{i,i+1}/(ς^{2(L₀−i−1)}ρ^{2a₂}) is 2.3·10^{-3} and 3.3·10^{-3} for d=1, 1.9·10^{-4} and 7.6·10^{-5} for d=2, 3.7·10^{-6} and 3.1·10^{-6} for d=3.
- The bound (C), which holds only for sequences in 𝒯, is violated by factors 10^{392} to 10^{647}. This is what the proof says: generic words are not in 𝒯.

**check3.**
- W∏_{j∈S}h̃_j is the product with x_j¹ for j∈S, and the inclusion–exclusion formula: worst relative error 2.2·10^{-15}. The transposition formula for 𝒥: 8.9·10^{-16}.
- Brute force: in every case in which X₁X₂X₃ is within O(1/M) of a fixed form on B×B̃ with probability ≥ 0.9, also |X₁X₂X₃|_{B,B̃} ≤ 10/M with probability ≥ 0.9. In the other cases the first probability is small, and it decreases with the size of the boxes.

**check4.**
- ⟨e₁,X₁⋯X_{d−1}e₁⟩=1 identically for d=2,…,7. With one more factor of the kind X₁ the value is 1−s₁s_d∏w_j, w_j=(1+s_j²)^{1/2}, so it is not constant.
- For s uniform on [0,1]: P(‖X_j‖−1 ≤ ρ)=√2·ρ^{1/2}+O(ρ^{3/2}). So (7.1) holds in the example of the paper only for ϰ ≤ ½ (F1 of the report).
