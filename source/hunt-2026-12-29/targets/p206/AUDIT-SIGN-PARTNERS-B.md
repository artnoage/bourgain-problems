*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. Part B: Section 4 and Sections 5.1 to 5.7. It read version 1 of `NOTE-SIGN-PARTNERS.md` (sha256 c21b3fa010bd3cf0b7fe200a3c62ad7e2fec91288c6524b275e02fc88c82e34f); line and section numbers refer to that version, whose numbering is the same. The findings are carried out in the public version. The original of this report has the sha256 a453cd07863f4ce868c0211d5f33cc29cf45404899fea49fc302fa188d8eae00; internal file names were removed.*

# Audit B: Section 4 and Sections 5.1-5.7 (Steps A, B, C) of the note on sign partners

Object: version 1 of the note, 71807 bytes, sha256 `c21b3fa010bd3cf0b7fe200a3c62ad7e2fec91288c6524b275e02fc88c82e34f`.
Date: 30 December 2026.

## 1. Verdict

**Part as a whole (Section 4 and 5.1-5.7): VALID.**
I re-derived every line, gave a second derivation of the signs and of the flux in Steps B and C, and tried to break the statements with my own programs. I found no gap and no wrong statement. The remarks in Section 7 are about wording only.

| Item | Verdict |
|---|---|
| Lemma 4.1 (walls c, c') | VALID |
| 4.2 (sparse labels, On(u), constants q_1, n_1, M_1, C_1) | VALID |
| Lemma 4.3 (dyadic isotropic vectors) | VALID |
| Lemma 4.4 (gadget) | VALID |
| 4.5 (smooth version, (4.1), K_v-averages) | VALID |
| 5.1 (kink, (5.0)) | VALID |
| 5.2 (definition of a state; consistency of (S1)-(S6)) | VALID |
| 5.4 (order of the choices, "design", "negligible", (5.1)) | VALID |
| 5.5 Step A (Claim) | VALID |
| 5.6 Step B ((5.2)-(5.10), signs, correction) | VALID |
| 5.7 Step C (signs, flux, frozen set, sizes, correction, (5.11), (5.12)) | VALID |
| Proposition 5.3, Steps A-C only (Steps D, E are not in my part) | VALID |

What the part uses from outside: Lemmas 2.1-2.6 and 3.1. I re-derived these too and saw no error; their hypotheses hold at each place where my part uses them. The only quoted theorem is the value of the quadratic Gauss sum for a prime q = 1 mod 4, and it is used correctly.

What I did not audit: Sections 1, 3 (except 3.1), 5.8, 5.9, 6, 7. I read them once or twice and saw no error. That is not an audit.

I formed this opinion before I opened the author's scripts. I have not looked for any report of the author's own readers.

## 2. Section 4, line by line

**Lemma 4.1.** Σ_r S_q(r)e(rj/q) = S_q(0) + (j/q)√q, so κ_q(0) = 1/q, κ_q(j) = (1+(j/q)√q)/q, and |κ_q(j)| ≤ (1+√q)/q ≤ 2/√q.
A function v supported on at most √q/16 points of a fibre has |T_q v| ≤ max|v|/8.

* Equation for b: the factor (1+1/q)^{−1}ζ is ≤ 1, so |b| ≤ 8/7 and |T_q b| ≤ 1/7.
* Equation for b': the factor is ≤ 5/4 (q ≥ 5), so |b'| ≤ (5/4)/(1−5/32) = 40/27 < 2 and |T_q b'| ≤ 1/4.
* The matrix of the fibre system depends smoothly on (y,x) and is invertible everywhere, so b, b' are smooth. They are consistent under y → y+1/q by uniqueness.
* 1 − (1+S_q)b = (1−ζ)(1−T_q b) and 1 − (1−S_q)b' = (1−ζ)(1+T_q b'): both correct.
* The slice of supp ζ has measure ≤ 1/(16√q), so |∫b dy| ≤ 1/(14√q) and the denominator lies in [0.93, 1.07]. All bounds of the lemma follow.
* Since S_q(n) = 1 for q | n, multiples of q are allowed for c and excluded for c'. So c' has mean exactly 1 on each q-fibre, not only on T.
* Consequence used in my second derivation: ∫cc' dy = 1, because the non-zero frequencies of c and c' are disjoint.

**4.2.** An open arc of length 1/q_1 contains at most one point of a q_1-fibre, and √q_1/16 > 1, so Lemma 4.1 applies. The density is d = 1−1/(2q_1). An arc of length a meets the ν-th set in measure ≤ da + M_1^{−ν}.
A set that is an intersection of unions of closed arcs has at most as many components as there are left end points, that is ≤ M_1+…+M_1^ν. This gives |I_{ν+1}| ≤ d|I_ν| + 2/M_1, hence the stated bound for every u.
n_1 depends on q_1 only, M_1 on q_1 and n_1, and C_1 = 3^{n_1+1}. All are absolute.

**Lemma 4.3.** The solved value y°(κ_1) is in Z[1/2], because each x°(κ), κ ≠ κ_1, is in m_1Z[1/2] and x°(κ_1) = m_1/2^i. It is close to y(κ_1) by Σxy = 0. Zeros are kept at all κ where x = y = 0 (κ_1 is not such a point).
The hypothesis Σxy = 0 is needed exactly, and (S6) gives it exactly.

**Lemma 4.4.** In {±1}^l the equation φ = 1 has the solutions: w_1 = 1 and exactly one + among R+1 others; w_1 = −1 and all others +. This is l points, so |A| = |B| = l.
The moments are Σm = 1, Σm w_1 = 1/R, Σm w_j = 0. The matrix is I−G with trace G = l(l+1)2^{−l} ≤ 110/1024 for l ≥ 10.
The factor of |v| is 0.4003 for l = 10 and decreasing. So sup|λ| ≤ 3/(2R), sup|λ^0| ≤ 3/2, μ ≤ 3/(2R).
All of (i)-(iii) follow; 1^c, λ and m do not depend on w_0, and this is what makes the mixed terms vanish.

**4.5.** The coefficient formula is right (e(−k·κ) = w^k), and it gives (4.1). For each v at most one κ is active, so every K_v-average reduces to an average over W times a factor depending on v only.
This gives avg_v(χ̃χ̃') = 0, avg_v(χ̃φ̃) = avg_v(χ̃'φ̃) = avg_v(χ̃_0φ̃) = avg_vφ̃ = 0, equality of the three averages avg_vχ̃, avg_vχ̃', avg_vχ̃_0, and avg_v(f²) ≥ 1/2.
The statements near A+supp η, B+supp η and (A∪B)+supp η, and the bound 8/R, are correct.

## 3. 5.1-5.5

**5.1, 5.2: can (S1)-(S6) hold with small α?** Necessary conditions that I derived:

1. *Derivative.* (S1) gives ∫∫Q ∂_tH = 0. The kink contributes ∫Q_KH_K' = ½∫_0^{π/2}cos²b db = π/8, the mixed terms vanish because x = y = 0 near F, and Q_f∂_tH_f = 0 off F_0. So **∫∫x ∂_ty = −π/8 in every state**, whatever α is.
 This forces ||∂_ty||_1 ≥ π/(8α). It does not contradict |x|,|y| ≤ α, since no bound on derivatives is part of a state.
2. *Finite shifts.* For small s, ∫∫x(z)y(z+s) = −∫∫Q_f(z)H_f(z+s). The kink part is πs/8+O(s²) and at most ι/4 in size. In the first state ι/4 = 1/(1600p) is far below α² of order 1/p.
 In later states Q_f and H_f are also non-zero off F_0 (values up to about 2^lα), so the right side has further terms. The condition gives no contradiction in either case.
3. *Periodic signs.* Suppose the sign were exactly P-periodic in n for all n, and F = F_0×T^m. Then Σ_j∫Q(t+j/P,a)H(t'+j/P,a)da = 0 for all t, t'. With t = c_1, t' = c_2 the term j = 0 is 1/2, so (P−1)α² ≥ 1/2.
 The exceptional range |n| ≤ L_0 in (S2) removes this obstruction. So this range is really needed, and so is the form of Lemma 2.3 that allows it.
4. *Limit.* For the limit functions q, h the shift identity gives ω_q(s)ω_h(s) ≥ πs/8 − O(s²) for the moduli of continuity off the kink. So q and h cannot both be Lipschitz. For functions that are only continuous this is no obstruction.

*A complete numerical state.* On a grid of 79440588 points I built a state of level 7 with all six conditions: p = 1009, P = 2187, ι = 9.9·10^{−6}, patterns Π_7, five carrier pairs, m'' = 10.
Wrong-sign coefficients are ≤ 3e−16; x̃ỹ+ΣA_νB_ν, which is the K-average of xy, is ≤ 5e−16; x = y = 0 near F; ν_M(F) ≤ M/2187 for M = 3^7..3^13. The bound for |x|, |y| over all b is 0.386, and ∫x̃ dỹ = −0.392699 = −π/8.
For p = 101 the same bound is 1.22. In both cases it is about 12.3·p^{−1/2}, so small amplitudes are reached by large p, as Lemma 6.1 says. So (S1)-(S6) are compatible at small amplitude.

(5.0) and the existence of b are correct (sin 2b changes sign at π/2).

**5.4: order of choices.** The dependence graph has no cycle:

* state → e_+, P → r_0 → θ;
* l → ε_2(l) → δ_1(l, ε_2, |K|) → M_0 → 𝒩 → σ, x°, y° → D → M → q → ε → ζ_0, walls → cells, sheets → 𝒰, q_0, h_0 → A_ν, B_ν → x̂, ŷ, S_new → gadgets, X, X', Ψ, Γ_G, A_G, B_G, S_gad → F_G, 𝒲_G, F^C, 𝒲 → θ_C;
* then L_1, …, L_J, L_P, L_G.

ε_2 and δ_1 use only C_1 and C_K, where C_K depends on |K|, and |K| is part of the given state. A_G, B_G, Γ_G are made from x̂, ŷ, that is from x, y of the given state and never from x^A, y^A. So they are design, as claimed.
(5.1) follows from Lemma 2.5(i), because the slices of F have measure ≤ |O|+5·10^{−4} ≤ 10^{−3}.

**5.5, Step A.** If S_j(n,k) = −1 and |n| > L_{j−1}, then S_j(n,k) = π(n) with π ∈ Π_{e+j−1} ∪ {g_{e+j}}. For j ≥ 2 this uses |(n,k)| ≥ |n| > L_{j−1}. So {S_j = −1} lies in {n mod 3^{e+j−1} ∉ R^−} ∪ {|n| ≤ L_{j−1}}.
Lemma 2.3 (m = 0, X = T^m) applies: |R^−| ≥ M/5 ≥ 2M/400 with M = 3^{e+j−1}. For {S_j = 1} the modulus is M = 3^{e+j}, and |R^+| ≥ M/100 ≥ 2M/400.
All moduli lie between 3^e and 3^{e_+}, the range for which r_0 was chosen. The constant c_0 depends on θ and L_{j−1}, not on L_j, so the correction tends to 0 as L_j → ∞.
P_𝒱Q_{j−1} has only frequencies with |(n,k)| > L_j, because S_j = S_{j−1} below. The change of the default sign in J steps is correct. Lemma 2.6 covers only the change from one level to the next; this is why the text takes J steps.

## 4. 5.6, Step B

* *References.* Lemma 4.3 is applied to finitely many K-orbits, on which Σxy = 0 exactly by (S6).
* *Walls.* For fixed p, supp ζ_W lies in M closed arcs of length 4ε/M and D closed arcs of length 4ε < 1/q. So a q-fibre has ≤ M+D ≤ √q/16 points in it, for every p ∈ T^D.
* *(5.3).* supp c ⊂ {||ξ_i|| ≥ ε for all i} ⊂ Ω, so cG and c'G are smooth. The same holds for ϑ(ϱ)G.
* *Cells.* There are M^{D+1} cells. Over an arc in w each p_i runs through an arc whose centre moves by less than 1/M². So a cell is contractible, with diameter ≤ 1/M+1/M². The covering Λ is trivial over it, and the sheets are a free transitive K̂-set.
* *Lifts.* β_κ is unique, because the other lifts are at distance ≥ 1/2−2/M_0 > 2/M_0 (M_0 ≥ 32).
* *Frozen sheets.* A sheet that meets F^[2r_0] stays in F^[3r_0], together with β_κ. So x = y = x° = y° = 0 there. The case 0 < n_𝒰 < |K| does occur, and the definition of 1_τ handles it.
* *(5.6)-(5.8).* On 𝒰, Σ_{τ≠0}1_τ(r−r(·+τ)) = n_𝒰 r − Σ_κ r(·+κ) = n_𝒰 r. The identity (x+q^♯)(y+h^♯) − q_0h_0 = r + ε_xh^♯ + q^♯ε_y is correct. In (5.8) one can take C_K = 1+√3(3+4(|K|−1)).
* *Table S_new.* I checked each of the ten terms. Even k_Q, k_H together with (k_u,k_w) = 0, k_b = 0 and k_new ≠ 0 does not occur, because the (u,w)-means of c and c' equal 1 for each fixed (t,p). No class is used by both functions. S_new is even.
* *Part k_new = 0.* It is exactly Q^A, H^A: the (u,w)-mean of c−1 is 0, and q^♯, h^♯, ρ have mean 0 over their own variables while c, c' are K̂-invariant.
* *Correction (7).* θ depends on (t,a) only and is K-invariant, so it changes n, k' and k'' by even vectors. S_new depends only on (k'' mod 2, k_new), so it is unchanged. Lemma 2.2 applies with ν_P(θ) ≤ P/400 against lengths ≥ P/5. The constant does not depend on L_P.

## 5. 5.7, Step C

* *Pairing.* By (5.6) the numbers of sheets with q_0h_0 = α² and −α² agree over each cell. In a pair exactly one of q_0, h_0 changes sign, so types 1 and 2 are exhaustive. All other sheets are singles or have q_0 = h_0 = 0. 2τ = 0, so the parity decomposition makes sense.
* *Smoothness.* 1_G is smooth on Ω only, but it is always multiplied by c, c' or by a function that vanishes for ϱ ≤ ε_2. avg_v(f²) ≥ 1/2.
* *Table S_gad.* All entries are correct for types 1 and 2 and for both kinds of singles. Γ_G is odd and A_G even, so ρ(b^G)A_G and ρ(b^G)B_G are in different classes.
* *Flux (3).* The K_n-average of x^{C*}y^{C*} on a type 1 pair is W_1x_evy_od + W_2x_ody_ev + W_3(xy)\_ev − cc'Γ_G. The first two terms average over b to cc'Γ_G and the third to 0, up to negligible terms. Type 2 is the same with exchanged parities, and singles give W_3cc'q_0h_0 = 0.
* *Frozen set (4).* On 𝒲_G: ϑ_1 = 1, Ψ = 0, f = 0, X = ϑ_2χ̃, X' = ϑ_2χ̃', and one of χ̃, χ̃' is 0. So x^{C*}y^{C*} = 0 there.
 On 𝒲_G∖F_G either ϱ < 3ε_2, hence ϑ_2 = 0, or v_G is outside (A∪B)+supp η, hence χ̃ = χ̃' = 0. In both cases x^{C*} = y^{C*} = 0.
 So 1_{𝒲_G}x^{C*} is supported in the compact set F_G inside the open set 𝒲_G, and it **is smooth**. The same holds for y^{C*}. U_G does not meet F, so Q_f^CH_f^C = 0 off F_0.
* *Sizes (5).* I re-derived every constant. For ϱ > 4ε_2 a point of U_G outside 𝒲_G has |X|,|X'| ≤ 8/R, because {η_1 = 1} contains a neighbourhood of supp η. The leading term is 16C_1α/R ≤ α/16 with the absolute R_* = 256C_1. The others are small by the choice of ε_2, then δ_1.
 |K| enters only through δ_1. **No factor that grows with the stage is lost.**
* *Correction (6).* ν_P(θ_C) ≤ (1/400+6·10^{−4})P < P/5. θ_C depends on (t,a,u) only and is K-invariant, so S_gad is unchanged. θ_C = 0 on 𝒲 because ϱ ≤ ϱ_S. (5.11) and (5.12) follow.
* *Why u is passive.* E^C lies over t ∈ On(u), and later group translations do not move u. This is what will give (S5) for the new state. The design is consistent at this point.

## 6. Second derivation of the critical step (signs and flux of B and C)

I consider the disjointness of the spectra in Steps B and C, together with the exact flux, as the critical step. Here is a proof that does not use the tables S_new and S_gad.

**Principle.** Real functions F, G on a torus have disjoint spectra iff ∫F(z)G(z+h)dz = 0 for all shifts h. The classes (k'' mod 2, k_new) of F and G are disjoint iff the same holds for θ_1F and θ_2G for all K-invariant θ_1, θ_2 in (t,a). If the classes are disjoint, a sign on classes exists, and it is even because F, G are real. This is all that S_new has to provide, including the compatibility with multiplication by θ.

**Step B.** F = Q^{B*}−Q^A, G = H^{B*}−H^A. A translation by an element of K̂ moves z and z+h together and does not change θ_1, θ_2, c, c'.

* (c−1)x against (c'−1)y: the (u,w)-integral is 0, because the non-zero frequencies of c and c' in (u,w) are disjoint.
* cq^♯ against (c'−1)y or c'h^♯: average over the a^Q-translations is 0. (c−1)x against c'h^♯: average over the a^H-translations is 0.
* ν = 1: A_1 has average 0 over a^Q and B_1 is invariant. ν = 2: B_2 has average 0 over a^H and A_2 is invariant. ν = τ: A_τ is even and B_τ odd under τ.
* Terms with different carriers, or a carrier and no carrier: 0, because ∫ρ = 0.

F and G have integral 0 over the new variables, so they are also orthogonal to all shifts of Q^A, H^A.

**Step C.** F = Q^{C*}−Q^B, G = H^{C*}−H^B; here θ_1, θ_2 may be any K̂-invariant functions of the variables other than v_G, b^G. Each gadget term has integral 0 over its own (v_G, b^G), so different gadgets do not interact. For one pair:

* (X−1) against (Ψ−1), and (Ψ−1) against (X'−1): the v_G-integral is 0, because one has classes [k] ∉ 𝒞_0 and the other [k] ∈ 𝒞_0.
* The rest is (even)(z)·(odd)(z+h)·C + (odd)(z)·(even)(z+h)·C', with C, C' depending on ϱ(z), ϱ(z+h) and the v_G-shift only. This is odd under τ, so its integral is 0.
* Carrier terms: A_G even, B_G odd, integral 0.

Singles: only (X−1) against (Ψ−1), or (Ψ−1) against (X'−1), occurs: 0.

**Conservation law as a test of the flux formulas.** By (S1), ∫∫x Dy is fixed for each derivation D in the old variables (−π/8 for ∂_t). So the design part of each step must conserve it. It does:

* *Step B.* x°, y°, q_0, h_0 are locally constant, so avg_b(x̂Dŷ) = (x+q^♯)Dy − q^♯Dy − Dr = −yDx. Averaging over K and using (S6) gives avg_K(xDy). The term with Dc' has the factor avg_{K̂}(q_0h_0) = 0. Finally ∫cc' du dw = 1 for each (t,p). Hence ∫(cx̂)D(c'ŷ) = ∫xDy.
* *Step C, type 1.* The sum over the pair of avg_n(x^{C*}Dy^{C*}) is 2[W_3(xDy)_ev + DW_3·x_ody_od], because everything else is odd under τ or vanishes by avg_v(Xφ̃) = 0 (here (·)_ev is the even part). Over the torus of v_G the mean of W_3 is 1 and that of DW_3 is 0. Hence ∫x^{C*}Dy^{C*} = ∫x^BDy^B. Type 2 and singles are the same.

On 𝒲_G we have x^{C*}Dy^{C*} = 0. So the unfrozen part, of size α/8, carries the whole amount −π/8.
This looks like a contradiction at first, but it is not: off the frozen set |χ| is of order 1/R, while Ψ = 1−φ̃ is of order R, and 𝔼[1^cχ(1−φ)] = 1. This is the role of the weight R in φ. It is also the point where a naive gadget would fail.

## 7. Remarks (wording only; no effect on validity)

1. **4.2**, "≤ 2M_1^ν arcs": true for M_1 ≥ 2. M_1 is chosen large anyway. Text: "let M_1 ≥ 2".
2. **Lemma 4.3**, "Multiply x, y by 1−δ/2": add "we may assume δ ≤ 1".
3. **5.6(4)**, B_τ has n_𝒰 in the denominator, and n_𝒰 = 0 over some cells. Text: "B_τ := 0 outside 𝒰" (on 𝒰 we have n_𝒰 ≥ 1).
4. **5.4**, "products of negligible functions with design functions are negligible": in C^s this needs design functions that are smooth on the whole torus. For functions that are smooth only on Ω (1_G, q_0, W_i) it holds in the sup norm. The text uses only sup norms at those places (5.7(3), (5)). Text: add "(smooth on the whole torus; in the sup norm for all bounded design functions)".
5. **Letters.** F is a closed set and also a generic function on U_G; f is the function f(v), an exponent in N_1 = 3^f and an element of J; c_0 is a point of the kink and a positivity constant. No ambiguity results, but it slows the reader.
6. A state with m'' = 0 cannot exist: (S6) would give xy = 0 everywhere, against ∫∫x∂_ty = −π/8. The construction never needs that case.

## 8. Own programs

All were written from the text. I wrote them before I opened the author's scripts, except the two `t52_` programs, which are later. They are tests, not proofs. The files are in `checks/sign-partners-audit-b`.

| File | What was tested | Result |
|---|---|---|
| `t41_walls.py` | Lemma 4.1 for 8 primes up to 65537, adversarial fibres with up to 16 points | bounds hold (worst \|b\| = 1.05, \|b'\| = 1.06); forbidden classes ≤ 1e−12 |
| `t42_labels.py` | \|On(u)\| with exact intervals and a greedy adversary for u | bound and number of arcs hold |
| `lem43.py` | Lemma 4.3 as an exact algorithm, 400 instances | all correct |
| `t44_gadget.py` | Lemma 4.4, R = 8..14, exact rationals (μ² exact) | (i)-(iii) hold; R·sup(\|λ\|+μ) ≤ 2.11 |
| `gad.py` | 4.5, R = 8..11 | averages, bounds, behaviour near A∪B hold |
| `t52_state.py` | the pair Q̃, H̃ before the flux removal, p = 29, 101, 257, period 81 | sup\|x\| = 0.213, 0.108, 0.066; spectra separated to 1e−19; ∫x dy = −0.392699 |
| `t52_fullstate.py` | complete states of level 7 with (S1)-(S6), p = 101 and 1009 (log: `fullstate_1009.log`) | see Section 3; the linear system of Lemma 3.2 has exactly one null direction for P = 2187, \|J\| = 0, 1, as the lemma says |
| `tA_positivity.py` | Lemma 2.6 for e = 7, 8, 9 (all residues); positivity in Step A for period 81 | true; smallest eigenvalues 1.4e−2 and about 4e−5, no decay for L_1 = 100..800 (frequencies cut at 1000) |
| `model.py`, `tB_identities.py` | Step B with \|K\| = 2, 4, σ = 2, M_0 = 32, M = 64, true primes q of size 1.3·10^6 | (5.4)-(5.8) and sheets correct, errors ≤ 2e−13; cells with 0 < n_𝒰 < \|K\| occur |
| `tB_signs.py` | table S_new on complete q-fibres | only the classes of the table occur |
| `tB_corr.py` | correlations of Step B at random shifts in all variables, with K-invariant multipliers | ≤ 2e−17 against terms of size 1e−2..2e−1 |
| `tC_gadgets.py` | R = 8, both types, both singles, all ranges of ϱ; full group K_n | flux ≤ 1.1e−16 relative; table S_gad and frozen set correct |
| `tC_corr.py` | correlations of Step C at random shifts; conservation law for random derivations | 1.7e−15 relative; 7e−17 relative; x^{C*}Dy^{C*} = 0 on 𝒲_G |
| `tC_sizes.py` | all bounds of 5.7(5), with ε_2, δ_1 chosen by the rule of the text | all hold |

A larger run of `tA_positivity.py` (frequencies up to 2600) was too slow and I stopped it; the table reports the smaller run.
The model checks the algebra of B and C. It does not realise the true constants (C_1 = 3^{n_1+1} with n_1 of order 10^4, R ≥ 256C_1), which are far too large.

## 9. Answers to the special questions

* **(a)** Section 4: all statements correct, constants absolute.
* **(b)** (S1)-(S6) are compatible at small amplitude. Necessary conditions and a complete numerical state are in Section 3.
* **(c)** No constant is used before it is chosen. "Design" and "negligible" are used consistently (Remark 4).
* **(d)** Step B is correct, including cells partly over the frozen set.
* **(e)** Step C is correct. 1_{𝒲_G}x^{C*} is smooth, the product is 0 on 𝒲_G, and both functions are 0 on 𝒲_G∖F_G.
* **(f)** The model confirms means, spectra, flux, frozen set and sizes.

Hidden global failures that I looked for and did not find: a contradiction between the conditions on a state; an object that depends on a later constant; a set that is not closed; a function that is not smooth where it is used; a frequency with two signs; a loss that grows with the stage.
