*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026, that had no part in writing the text. No human has checked it. The object is `INDEPENDENT-PROOF-SQUARE.md`, Sections 8.1 and 8.3 to 8.5, Proposition 8 and Part 9. The report lists six findings and two remarks on version 1. An addendum is about version 2, the final version of the author, who has repaired Findings 1 and 2 himself. The list A.5 of the addendum and both remarks are carried out in the published version. For F_4 in the text of Finding 5 the published version uses the function F_4^\* that auditor D proposed for the same purpose. Of the scripts that A.4 lists as not named in the text only `foldcheck.py`, a module, is published, and the path in line 1 of `test_chk5.py` is changed as A.4 says. sha256 of the original report: `c2e1b4594858f8fa75179f9de5bee3418745d43a814f4d97861aa05421d72172`.*

# Audit by auditor E: Parts 8 and 9 of the independent proof for the square lattice

Object: the complete text (Parts 0–9), version 1, 101948 bytes, sha256 `eba5b190c5b00cf1759875d0a9322ffe027b299258e53cfe536d91262f422f84` (verified), and the programs of the author.
My part: 8.1, 8.2 (α) as used in 8.3, 8.3, 8.4, 8.5, Proposition 8, Part 9. Parts 0–7 were read completely and their statements were taken as given.
I opened no other text on this question, not the working notes or an earlier version of the author, and not the proof in the public repository. Line numbers "l. n" refer to version 1.
Sections 1–8 are the report on version 1. The final version 2 is treated in the section "Addendum: version 2" at the end.

**Short result.**
- Version 1 (sha256 eba5b190…2f84): **VALID WITH MINOR FIXES**, no gap (Section 1).
- Version 2 (sha256 74bdc5e1…e6a5): **VALID WITH MINOR FIXES**, no gap. Findings 1 and 2 are repaired completely; Findings 3, 4, 5, 6 not at all; the repairs are written out in Section 2 and collected in A.5.
- The digit in the table of 8.5, [B<], F_2 (12): **−0.0041379 is right**, −0.0041380 is wrong.

## 1. Verdict

**Part 8 (8.1, 8.3, 8.4, 8.5) and Part 9 as a whole: VALID WITH MINOR FIXES. No gap. Every number that the proof uses is right.**

| item | verdict | findings |
|---|---|---|
| 8.1 (rules, exact data of the eight pair coins) | VALID WITH MINOR FIXES | 2, 3, 4 |
| 8.2 (α), formula (8.3) | VALID | |
| 8.3, formula (8.4) with its proof | VALID | remark 7 |
| 8.4, table for Φ_3, Φ_4, Φ_5 | VALID | |
| 8.4, curve C(t) and local data in Case II | VALID WITH MINOR FIXES | 1 |
| 8.5, "F_1,…,F_6 ≠ 0 imply (C1)–(C6)" | VALID WITH MINOR FIXES | 6 |
| 8.5, the table (all F_i ≠ 0, both orders in F_2) | VALID WITH MINOR FIXES | 2, 3 |
| 7.11/8.5, "one coin of each class is enough" | VALID WITH MINOR FIXES | 5, 8 |
| Proposition 8 | VALID WITH MINOR FIXES (given Parts 1–7) | 5 |
| Theorem, proof in Part 9 | VALID (given Parts 1–8) | |
| 9.1 | VALID | |
| 9.3 (credits) | VALID (the remark on L. Eriksson could not be checked) | |

All findings are of the lowest degree: a sentence which is literally false but has no consequence for the numbers (1), missing half-sentences (5, 6, 7), documentation (2, 3, 4). The repairs below are complete.

## 2. Findings, with corrected text

**Finding 1 (8.4, l. 429; minor).** *"These are the quantities α_j^{(2)}, c̃_j^{(i)} in (6.18)."* This is not literally true. (6.18) is written with the moving frame F(t) ⊥ V(t). The vector q of l. 425 is the first order variation of the eigenvector modulo the *fixed* space U = U(0). It contains the motion of u_2(t): at τ=0, s=t one has q = t·P_F u̇_2(0), and P_F u̇_2(0) ≠ 0 at both coins (exactly, for [C+] in the basis (\*,1,\*,0),(\*,0,\*,1): F^\*u̇_2(0) = (−619/720−2561i/5760, −131/144+151i/1152)). So the residue formulas of l. 427 give the second order part of F^#a_jF and the full first order part of F^#a_j for the *constant* matrix F = F(0). In particular the first order part of F^#a_2 is not divisible by s−t. If one took α_j^{(2)} from q but kept c̃_2(s−t) from the moving frame, β_1 and β_2 would change by 0.23 to 0.35 (norm of the difference; |β_j| is between 1.9 and 5.2) at the two coins. The author's program uses the constant frame consistently, and its β_j are right (Section 3 (d)).

*Corrected text:* "These are the second order part of F^#a_jF and the full first order part of F^#a_j for the constant matrix F = F(0). They may be used in (6.18) instead of α_j^{(2)} and ℓ_1 s c̃_1+ℓ_2(s−t)c̃_2, and Γ, β_1, β_2, 𝔅 do not change. Proof: let |L| ~ |t|^{-2} and let ℓ be in the polydiscs of (6.6), whose radius is c|L|, so that t^2ℓ_1 and t^2ℓ_2 vary independently. Then 𝒩_UU = O(t^2), 𝒩_UF, 𝒩_FU = O(|t|), 𝒩_FF = O(1), and F(t) = F+O(|t|). So F^#𝒩F − F(t)^#𝒩F(t) = O(|t|), and (F^#𝒩F)^{-1} has the same limit D_0+Γ as (F(t)^#𝒩F(t))^{-1}. The Schur complement of M on F in the constant decomposition U⊕F is (6.18) with the data of the constant frame. For 𝔅: F(t)^\*u_1 = 0 for all t, so the first order part of a_1F is the same in both frames; the first order part of a_2F changes by a multiple of u_2 only, and 𝔅 contains only the coefficient c_2^{(1)} of u_1."
A second proof without estimates: write M = VmV^#+VnF^#+FñV^#+FM_FFF^# to leading order, with m = diag(d_jℓ_j). Going over from F(t) = F+tVX to F replaces n by n+tmY, ñ by ñ+tY^#m and M_FF by M_FF+t(Y^#n+ñY)+t^2Y^#mY, with Y = −V^#VX, and then M_FF−ñm^{-1}n is the same expression for all ℓ, s, t.

**Finding 2 (8.1 l. 383 and 8.5 l. 441; minor, documentation).** "The formulas below suffice to repeat everything" is true for the statements F_i ≠ 0 but not for the printed digits of F_1, F_2, F_5 and of F_6 in (C0), because the normalisations are not stated; u_1=(1,1,1,1) in 8.4 is not the one used in the table. *Text to add:* "In the table u_1 = ½(1,1,1,1), and u_2 is the vector printed by cert_poles.py ((K_T+i)𝐟 times a column of adj 𝒦(r_0) in (A),(B); (1−C)u_2 = 2i𝐛 in (C0)). The row k of the 3×4 matrix is divided by |(Φ_k)\_12|+|(Φ_k)\_11|+|(Φ_k)\_22|; the row k of the 4×5 matrix is divided by σ^k, σ = |(𝔎_1)\_12|+|(𝔎_1)\_11|+|(𝔎_1)\_22|." With these rules my own data reproduce 65 of the 66 printed numbers in all digits. The scaling factors are positive, so nothing changes for the proof.

**Finding 3 (8.5, table, l. 450; trivial).** [B<], F_2 (12) = −0.004137949480…(own balls, radius below 10^{-20}), so the last printed digit is wrong: read **−0.0041379** instead of −0.0041380. The wrong digit comes from rounding twice: cert_q1b.py prints −0.00413795. "All digits are certified" is true for the other 65 numbers.

**Finding 4 (8.1, l. 383; minor, documentation).** cert_cond.py is named among the certificates, but if it is run as a script it prints "FAIL" for all six coins of (A),(B). The reason is that it still tests two conditions which do not occur in the text: gC ≠ 0 (gC = 0 at the four (A) coins) and "P8", a 5×5 determinant (its ball contains 0 at [EE±], [B≷]). The other quantities it prints, P0, P3, P5, P10, are F_1, F_3, F_4, F_6, and they are certified ≠ 0. *Fix:* delete these two tests, or say: "The conditions of 8.5 are certified by cert_q1b.py (F_1 and F_2 in both orders, all eight coins) and cert_d4.py (F_1, F_3–F_6, all eight coins); cert_cond.py serves only as a library."

**Finding 5 (7.11 l. 379, 8.5 l. 441; minor, the repair is complete).** For (4.6) one needs functions which are real-analytic on the *whole* connected stratum 𝒯. As printed, this is not so for all F_i: (a) the basis (\*,1,\*,0),(\*,0,\*,1) of U^⊥, to which F_4, F_5 refer, exists only where the minor m = u_{1E}u_{2N}−u_{1N}u_{2E} is ≠ 0; (b) F_4 contains Φ_3^{-1}, which exists only where γ_\* ≠ 0; (c) the formulas A' = (V^\*M_0^{-1}V)^{-1}, W = M_0^{-1}VA' of l. 422 need M_0 to be invertible.
*Text to add:* "On 𝒯 we use W and A' as defined in 6.4; there only D_0^{-1} occurs, and D_0 is invertible on all of 𝒯. Let F be orthonormal (it can be chosen analytically near every point of 𝒯). F_1, F_2 do not involve F. F_3 and F_6 do not depend on F. F_5 is multiplied by |det g|^{10} if F is replaced by Fg, so for orthonormal F it does not depend on F. (C4) is equivalent to F_4' ≠ 0, where F_4' = (tr T)^2−4 det T, T = G_ff^{-1}𝔛 in Case I (T is selfadjoint for G_ff > 0, so F_4' = 0 iff T is a multiple of 1), and F_4' = |det 𝔅|^2 in Case II; F_4' does not depend on F, and |γ_\*|^4F_4' is analytic because |γ_\*|^2𝔛 = |γ_\*|^2𝔎_1+𝔤^\*adj(Φ_3)𝔤. (|F_1|^2 and F_2 are changed only by positive factors if u_1, u_2 are multiplied by constants.) So |F_1|^2, F_2 (both orders), F_3, |γ_\*|^4F_4', F_5, F_6 are real-analytic on 𝒯. At the certificate coin F_4 ≠ 0 implies F_4' ≠ 0, and F_5 in the basis (\*,1,\*,0),(\*,0,\*,1) is a positive multiple of F_5 in an orthonormal basis."
(I also checked the transformation rules for F_3, F_4', F_5, F_6 numerically with random g: ratios 1.0000000000.)
(Another way: multiply the special basis by the complex conjugate of m. It becomes polynomial in the conjugates of u_1, u_2, F_4 is multiplied by |m|^4 in Case I and by a factor of modulus |m|^2 in Case II, F_5 by |m|^{20}.)

**Finding 6 (8.5, l. 439; trivial).** (C5) allows complex κ'. The vector (|f_1|^2,|f_2|^2,Re f̄_1f_2,Im f̄_1f_2,κ') is then complex. *Text to add:* "The rows are real, so the vector with κ' replaced by Re κ' is also in the kernel."

**Remark 7 (8.3, l. 410).** (8.4) contains log β_j and so needs (H_1)\_11 ≠ 0 and (H_2)\_11 ≠ 0. This holds automatically and should be said: (H_1)\_11 is a multiple of p, and (H_2)\_11 is a multiple of q in (A),(B) and of c' in (C0).

**Remark 8 (4.6, 7.11; simplification).** The "compatibility of the conditions with the symmetries" is not needed. If g is one of the symmetries 0.4 (iii),(iv) and W_i is bad, then g(W_i) is a component of W, it is bad, and it has a boundary point in W^c∖Σ with the event in g(𝒯). So one may move the bad component instead of the conditions, and one uses only that the symmetries permute the components of each class transitively (Lemma 4.2). Also, the certificate coins need not lie outside Σ: they have to lie on 𝒯, where by Lemma 4.2 the two event points are the only critical points of their energy, and this is all that is needed for the analyticity of the F_i.

## 3. Seven groups of questions, (a)–(g)

**(a) The eight coins.** Own exact program (Q(i), starting from C and from Y = K_T(1−C)−i(1+C), not from (4.1)–(4.3)). For all eight coins: C is unitary with entries in Q(i); Cu_1 = u_1; at both points the eigenvalue is simple and the vector is balanced with full support; det 𝒦 is a real polynomial of degree 2 whose only singular point is (X_0,v_0) (for (C0): κ_1 = 0, v_0 = 1/3, with x ≠ 0, p ≠ 0, c' = ±5/8 ≠ 0); so there are exactly two critical points at energy 0 (mod π). Class data:

| coin | class condition (exact) | types x_1/x_2 |
|---|---|---|
| SS+ | det Q = −9/16, pq = 1 | saddle/saddle |
| SS− | det Q = −25/16, pq = −1 | saddle/saddle |
| EE+ | det Q = 16/25, det K' = 12/25 | max/min |
| EE− | det Q = 16/25, det K' = −4/5 | max/max |
| B> | λK_33 = 1 > 148/1225 = \|μ\|² | max/min |
| B< | λK_33 = −1/2 < 29/50 = \|μ\|² | max/max |
| C± | q = 0, pc' = ±5/8 | saddle/saddle |

Hessians and d_j of (1.5), all poles t_p^± (simple, in Q(i), none on the path), all residues, ρ_++ρ_- = 0, ρ_-+Σr_p^- = −ρ_1 and ρ_j = −πd_ju_ju_j^\* were verified exactly for all eight coins.

**(b) (8.3), (8.4).** Re-derived by hand (Section 4.1) and tested by direct two-dimensional integration of M(iσ;C), σ = 10^{-6},…,10^{-15}, not for two but for all eight coins: |M(iσ)−(a_1+a_2)log(iσ)−M_0| behaves like σ log(1/σ) and lies between 8·10^{-15} and 6·10^{-14} at σ = 10^{-15}. All branches and constants are confirmed.

**(c) The table for Φ_3, Φ_4, Φ_5.** Derived again with an own exact program from (6.4) and 6.4 (a): all 65 monomials of total degree 2, 3, 4, i.e. 195 numbers; no difference to the text (the zeros and the rule for interchanged exponents included). Tests: (i) difference equation: |P(L+2πi)−P(L)−δ_1(L)|·|L|^7 stays bounded for L = −200, −400, −800 at [SS+], [EE+], [C+]; (ii) full expansion: Section 4.3, R(C(t)) itself, for all eight coins and for both sides of the wall.

**(d) Case II.** The curve: ω_1(t) = 0, ω_2'(0) = 1 exactly. q, h_1, h_2, δ_\*, d_1, d_2 re-derived by hand and exactly: correct (δ_\* = −4, d_1 = −1/(4π), d_2 = −1/(4π(1+v_0²))). I computed a_j(s,t) as period integrals (Remark 1.5; no local formula is used) with 40 digits. From them I computed β_1, β_2, 𝔅 in the moving frame of (6.18), in the constant frame, and from the residue formulas of 8.4: the three results agree to 10^{-37}, β_1 and β_2 are Hermitian. Exact values: (πδ_\*)²det 𝔅 = 8997527/1628160+(417571/271360)i for [C+] and 3897047/1628160+(1433971/271360)i for [C−]; their complex conjugates are the printed F_4. α_1 = α_2 = 0 in Case II and (6.3) in Case I are confirmed by the period integrals. See Finding 1. The constants of (6.15)–(6.17), (6.19) are confirmed in Section 4.4.

**(e) Do F_1,…,F_6 ≠ 0 imply (C1)–(C6)?** Yes, each one:
- (C1): γ_\* = (G_W)\_12/(3i d̄_1d_2) and d_j ≠ 0, ∞. Equivalent to F_1 ≠ 0.
- (C2): Φ(ξ,ξ) is the product of the row with (|ξ_1|²,|ξ_2|²,Re ξ̄_1ξ_2,Im ξ̄_1ξ_2) (signs correct). F_2 ≠ 0 implies n ≠ 0, so the rank is 3 and the kernel is ℝn; the quadratic form vanishes on the vector of ξ. If the rank is < 3, F_2 = 0, so this case is not overlooked. F_2 is given for both orders, as is necessary: Φ_4 and Φ_5 are not just permuted when the order is changed.
- (C3): clear. By 6.4 (e) F_3 < 0 whenever 𝔎_1 ≠ 0; all eight printed values are negative.
- (C4): 𝔛 = cG_ff gives F_4 = 0. Case II: definition of 𝔅.
- (C5): as printed, with Finding 6. The coefficient of λ in det 𝓚 is 0, and det 𝓚 = O(λ²) is used only up to λ⁴; correct.
- (C6): F_6 = (t_1−τ_+t_0)(t_1−τ_-t_0) = −(τ_+−τ_-)²𝔓(f_+,f_+)𝔓(f_-,f_-). So F_6 ≠ 0 gives τ_+ ≠ τ_-, so f is a multiple of f_+ or f_-, G_xff_± ≠ 0, and ζ^\*adj(X)ζ = (|ζ|²/|ξ|²)ξ^\*Xξ for ξ ⊥ ζ. Correct.
- Row scalings are by positive numbers. A change of u_1, u_2 by constant factors and a change of F multiply F_2, F_5, F_6 by positive factors, F_1 and F_4 (in the sense of Finding 5) by non-zero ones.
- As an independent check I minimised the defects directly, without the F_i: over all rays ξ the minimum of max_k |Φ_k(ξ,ξ)|/|Φ_k| is between 1.06·10^{-3} ([B>], order (12)) and 4.1·10^{-2} for the eight coins and both orders; the least defect in (C5) over f_\* and κ' is between 8·10^{-4} and 9·10^{-2}; the distance of 𝔛 from ℂG_ff is 97% to 100% of |𝔛|; the values |Φ_3(ξ,ξ)|/|Φ_3| in (C6) are ≥ 0.13.
- Analyticity on the whole stratum: Finding 5. One coin per class: I checked the number of components (4, 2, 2, 4 for (A); 4, 4 for (B); 4, 4 for (C0)) and that E↔W and complex conjugation act transitively in each class. (iv) reverses the energies, so it exchanges the order; (7.9) is correct, and F_2 is ≠ 0 for both orders.

My own values (own ball program, 300 bits, own vectors u_2; F_1, F_2, F_5 depend on positive or non-zero scalings, so only F_3, F_4, F_6 and the signs of F_2, F_5 can be compared directly; for the printed normalisation see Finding 2):

| coin | F_3 | F_4 | F_6 | sign F_2 (12),(21) | sign F_5 |
|---|---|---|---|---|---|
| SS+ | −0.003182807690 | −0.9536452991 | −150.6497973 | −, − | + |
| SS− | −0.0001004520317 | −0.4162519077 | −1.072364630 | +, − | − |
| EE+ | −0.0001660734422 | 0.02657848234 | −13.88918004 | +, + | + |
| EE− | −0.008783053455 | 0.8213481028 | −3781.291219 | −, − | + |
| B> | −0.004834200509 | 0.2296235696 | −18.49458630 | +, + | + |
| B< | −0.004834200509 | −0.6360441781 | −18.49458630 | −, − | + |
| C+ | −3.295514074·10^{-5} | 5.526193372−1.538808225i | 2.795146·10^{-5} | −, − | − |
| C− | −1.397111072·10^{-4} | 2.393528277−5.284386055i | 6.231924·10^{-6} | −, − | + |

The equal values of F_3 and F_6 for [B>] and [B<] looked like a copying error. They are genuine: for fixed z, λ, r_0 also |F_1|, F_3 and F_6 at three further coins of (B) with other μ, K_33 are the same to all digits, while F_2, F_4, F_5 change.

**(f) The author's programs.** I ran them after my own computation. cert_q1b.py, cert_d4.py, cert_c0cond.py reproduce the table of 8.5; cert_poles.py: no pole on the path; p1table.py gives the table of 8.4; cert_fold.py gives the five determinants of 8.2. Exact parts: Python `fractions`. Logarithms, square roots and the algebra after them: Arb balls with 200 bits; "≠ 0" is tested as "the ball does not contain 0". Floating point (numpy) occurs only in tests (cert_test.py, the main part of cert_c0.py) and in printing (cert_fold.py, cert_a.py). So nothing is floating point where the text claims exact or ball arithmetic. See Findings 3, 4.

**(g) Part 9.** The proof is complete. W^c has dimension ≤ 15, so measure 0; W is open and semialgebraic, so it has finitely many components. If 𝔡 ≡ 0 on W_i, Proposition 3, which is stated for *every* component, gives a point of ∂W_i∩(W^c∖Σ) whose event is a fold or a pair with T_1 ≠ T_2; no third case is left. Propositions 5.4 and 8 exclude the two cases. So 𝔡 ≢ 0 on each W_i, and the zero set of a real-analytic function ≢ 0 on a connected manifold has measure 0. 9.1 is correct ({𝔡 ≠ 0} is open in W and has full measure, so it is dense).
*Proposition 8 written out:* let W_i be bad with a pair point C_0 (T_1 ≠ T_2) in ∂W_i∩(W^c∖Σ). After a symmetry (Remark 8) the event of C_0 belongs to the component 𝒯 which contains a certificate coin. By 4.4 ∂W_i contains the image of a non-empty open set O ⊂ 𝒯. The functions of Finding 5 are analytic on the connected manifold 𝒯 and ≢ 0, so they are all ≠ 0 at a point of O outside the preimage of Σ (dim Σ ≤ 14). There (C1)–(C6) hold for both orders, in particular for the order which belongs to the side of W_i, and Proposition 7 says that W_i is not bad. Contradiction.
*Credits:* arXiv:1302.7286v1 (28 February 2013; there is only this version), Section 4.2, p. 30: "there is always an eigenvalue with multiplicity two" is a literal quotation and is said of the walks considered there; the table on p. 32 shows the double eigenvalues; the authors add that this "points to a general property whose explanation and implications deserve future research". Comm. Math. Phys. 329 (2014) 1031–1067 is correct (Crossref). Bierstone–Milman, Publ. Math. IHES 67 (1988) 5–42 (numdam): Theorem 1.5, Corollary 1.8 with the lines after it, Corollary 2.7, Corollary 2.11, Remark 2.12, Lemma 3.6 have the numbers and the content used in 0.5. The remark on L. Eriksson could not be checked by me (I did not open the repository); it is not used in the proof.

## 4. Second derivations

I consider (8.4) and the table for Φ_4, Φ_5 the most critical steps. Both were derived twice, and the result was compared with R(C(t)) itself.

**4.1 (8.3), (8.4) by hand.** w det(1−e^{is}D(κ)C), w = e^{iκ_1}, has degree ≤ 2 in w and no zero on |w| = 1 for Im s > 0; for Im s → ∞ one zero tends to 0, the other one to ∞. X = cot(κ_1/2) = i(w+1)/(w−1); |w| < 1 iff Im X < 0; w = 0 is X = −i; dκ_1/2π = dX/(π(1+X²)). The residue at X = −i gives 𝒢(−i,v) and the one at X_in gives T/((1+X_in²)∂_XP): (8.3). A real zero moves into |w| < 1 iff ∂_1E > 0, and ∂_1E = ½(1+X²)∂_XP/∂_sP, where ∂_sP has the sign of tr adj 𝒦. In the case X_in = ∞ the residue is P/∂_1E = u(v)u(v)^\*/(δ_\*τ).
Integration of R_+ over (ε,1/ε) and of R_- over (−1/ε,−ε) gives (1/π)[−Σr_p^+log(−t_p^+)+Σr_p^-log t_p^-−2(ρ_1+ρ_2)log ε]; here −t_p^+ and t_p^- are not on the cut. Near x_2, ∫_{−ε}^{ε}(t²+β_2s)^{-1/2}dt = 2 log 2ε−log(β_2s)+o(1); β_2 follows from the discriminant −det H κ_2²+2H_11s with κ_2 = −2t/(1+v_0²)+…; for Im s > 0 and β < 0, log(βs) = log|β|−iπ+log s. The same holds near x_1 with 1/v = κ_2/2+…. The terms with log ε cancel. This is (8.4). For the eight coins direct integration gives the same M_0 (Section 3 (b)).

**4.2 The leading constants without the loop formula.** For real s I put ℓ_1 = log(s+i0), ℓ_2 = log(s−t+i0), m_j = conj ℓ_j and computed the non-analytic part (NA) of the integral over s directly by matched asymptotics: the finite part of the region s ~ t plus the contribution of the t-expansion in the region |s| ≫ t. By hand, for t > 0, L = log t:
- NA∫ds/(m_1ℓ_2) = (−iπ+iπ/3) t/L³+… = −(2πi/3) t/L³+…, so Φ_3 gets −i/3 from this monomial: γ_\* = (G_W)\_12/(3i d̄_1d_2). ✓ (6.14)
- NA∫(s−t)ℓ_2/m_1 ds = (−iπ/2−iπ/2) t²/L+…, NA∫sℓ_1/m_2 ds = (iπ/2−3iπ/2) t²/L+…: both −iπ t²/L, which gives (6.15) with the factor i/2. ✓
- NA∫(s−t)ℓ_2/(ℓ_1m_1)ds, NA∫(s−t)ℓ_2/(ℓ_1m_2)ds, NA∫sℓ_1/(ℓ_2m_1)ds, NA∫sℓ_1/(ℓ_2m_2)ds are all −(iπ/2) t²/L²+…, which gives (6.17) with the factor i/4. ✓
- for a polynomial q homogeneous of degree n in (s,t): NA∫q m_1ℓ_2 ds = 2πi t^{n+1}L∫_0^1q(ξ,1)dξ+(t^{n+1}·const), and terms which contain only logarithms of s, or only logarithms of s−t, have no non-analytic part. With q = s(s−t) this gives 𝔎_1 = (1/6i)(α_1^\*𝖧α_2−α_2^\*𝖧α_1) in Case I, and in Case II 𝔎_1 = i∫_0^1(β_1𝖧β_2−β_2𝖧β_1)dξ. ✓ (6.16), 6.4 (e)

So the relative constants between Φ_3, 𝔤, 𝔟_2 and 𝔎_1, on which F_4, F_5, F_6 depend, are confirmed by a method which does not use Lemma 6.1.

**4.3 End-to-end test with R(C(t)).** For the actual coin families C(t) through the certificate coins (Case II: the curve of 8.4; Case I: K(t) = K−2t|u_2|²ee^\*/|e|⁴, e = (1−C)u_2) I computed R_\* = (R+1)/2 from its definition (0.3): M(s) by residues in one variable and tanh-sinh quadrature in the other one, the energy integral by tanh-sinh quadrature between consecutive critical energies (all critical points were located first: 8 to 16 modulo ι, with #extrema = #saddles at each of the eight coins), absolute accuracy of R_\* about 10^{-20}. The blocks V^\*R_\*V were taken at t = 2^jt_0, j = 0,…,3, t_0 = ±10^{-8}; the divided differences which eliminate 1, t, t² were compared with those of tP_1(log|t|), where P_1 is the solution of P_1(L+2πi)−P_1(L) = δ_1(L) with the asymptotics Φ_3L^{-3}+Φ_4L^{-4}+Φ_5L^{-5} and with A', G_W, d_j from (8.4) at the wall coin. Relative difference (maximum over the matrix entries):

| coin | SS+ | SS− | EE+ | EE− | B> | B< | C+ | C− |
|---|---|---|---|---|---|---|---|---|
| t > 0, order (12) | 6·10^{-6} … 4·10^{-8} (*) | 5.4·10^{-7} | 1.5·10^{-6} | 1.0·10^{-6} | 6.4·10^{-7} | 2.1·10^{-6} | 1.0·10^{-7} | 5.1·10^{-7} |
| t < 0, order (21) | 6·10^{-6} … 4·10^{-8} (*) | 3.7·10^{-7} | 5.6·10^{-7} | 8.1·10^{-7} | 1.3·10^{-7} | 1.2·10^{-6} | 9.1·10^{-8} | 4.1·10^{-7} |

(*) t_0 = 10^{-7} and 10^{-9}.
The compared quantity itself has size 2·10^{-15} to 3·10^{-13}, so this is a sharp test. It confirms at the same time (0.3), (1.4), (1.5), (8.4), the loop formula for the xx-block, the table for Φ_k, the signs of d_j for minima, maxima and saddles, and that the exchange of the order is the right rule for the other side of the wall.

**All blocks.** The table tests the xx-block only; F_3,…,F_6 depend also on 𝔤, 𝔟_2, 𝔎_1, i.e. on the blocks xf and ff. For them there are two steps.
(i) R_\*(C(t)) in the frame T(t) = [V(t) | M_reg(0,t)F(t)] of 6.3 against the frozen integrals J_xx, J_xf, J_ff = (1/2π)∫𝔤^\*𝔤 ds, which contain only data of the wall coin: M is replaced by M_0+ℓ_1a_1(0,0)+ℓ_2a_2(0,0), and 𝔤_f by −𝒩[sM'+ℓ_1sc_1+ℓ_2(s−t)c_2] with M', c_1, c_2 at s = t = 0. By (6.8) the differences are, apart from terms analytic in t, of the relative order t|L|^c. After elimination of 1, t, t², … by 4, 5, 6 points t = 2^jt_0 (xx, xf, ff) the relative differences for |t_0| = 10^{-6} are:

| coin | t > 0: xx / xf / ff | t < 0: xx / xf / ff |
|---|---|---|
| SS+ | 1.2·10^{-4} / 1.1·10^{-4} / 1.7·10^{-4} | 1.2·10^{-4} / 1.3·10^{-4} / 1.5·10^{-4} |
| SS− | 3.5·10^{-5} / 1.1·10^{-4} / 4.5·10^{-5} | 3.2·10^{-5} / 1.2·10^{-4} / 5.9·10^{-5} |
| EE+ | 9.5·10^{-5} / 8.9·10^{-5} / 3.0·10^{-4} | 4.8·10^{-5} / 1.1·10^{-4} / 5.1·10^{-5} |
| EE− | 1.3·10^{-4} / 2.4·10^{-4} / 4.3·10^{-4} | 8.5·10^{-5} / 2.3·10^{-4} / 3.0·10^{-4} |
| B> | 8.3·10^{-5} / 1.4·10^{-4} / 4.0·10^{-4} | 4.0·10^{-5} / 1.5·10^{-4} / 4.2·10^{-4} |
| B< | 3.6·10^{-4} / 1.3·10^{-4} / 2.4·10^{-4} | 7.8·10^{-5} / 1.7·10^{-4} / 2.7·10^{-4} |
| C+ | 1.2·10^{-5} / 3.1·10^{-5} / 6.9·10^{-5} | 9.1·10^{-6} / 2.9·10^{-5} / 2.6·10^{-4} |
| C− | 3.5·10^{-5} / 7.7·10^{-5} / 7.5·10^{-5} | 2.5·10^{-5} / 7.0·10^{-5} / 3.4·10^{-4} |

For |t_0| = 10^{-5} (five coins, both signs) they lie between 1·10^{-4} and 8·10^{-3}; they are typically ten times larger, as they should be.
(ii) J_xx, J_xf, J_ff against the loop formula (6.5), the functions P_k being computed from the difference equation only; eight coins, both signs, |t_0| = 10^{-8}: relative differences at most 2.4·10^{-8} (xx), 1.2·10^{-9} (xf), 5.2·10^{-9} (ff). The leading coefficients of P_k agree with 𝔤 of (6.15), 𝔟_2 of (6.17), 𝔎_1 of (6.16) with errors below 10^{-16}; for t < 0 one finds 𝔎_1→−𝔎_1, 𝔤→𝔤, 𝔟_2→𝔟_2, as (7.9) says.
So (8.4), Lemma 6.1 and these constants are confirmed by R(C(t)) itself in all blocks. In Case II the term 𝔎_1t^5L (it enters F_3, F_5, F_6) is too small to be seen in this way; for it see 4.2 and 4.4.

**4.4 The constants of 6.4 through the loop formula.** Δ(t,L) of (6.5), evaluated with the true second order Taylor polynomials of a_j(s,t) (period integrals) for the eight coins, gives L²Δ_xf/(−2πit²) → 𝔤, L³Δ_xf/(−4πit²) → 𝔟_2 with errors O(1/|L|) (down to 4·10^{-5}…5·10^{-4} at L = −10^5), and Δ_ff/(2πit³) → 𝓚'(tL), Δ_ff/(2πit⁵) → 𝓚'(t²L) with errors O(t), where 𝓚 is taken up to λ⁴. So 𝔎_1,…,𝔎_4 in F_5 are right.

## 5. Attempts to break the statements

- Wrong branch of a logarithm or a missing factor 2 in (8.4): excluded by the direct integration at all eight coins.
- A third critical point at the energy of a certificate coin: excluded exactly.
- The equal values for [B>] and [B<]: genuine, see 3 (e).
- Frame F against F(t): found (Finding 1), harmless.
- Basis of U^⊥ or Φ_3^{-1} not defined on the whole stratum: found (Finding 5), repaired.
- Conditions checked for one side of the wall only: no; F_2 is given for both orders, and the rule for the exchange was tested with R(C(t)) for t < 0.
- Rank defects in the matrices of F_2, F_5: they would give F_2 = 0, F_5 = 0, so they cannot be overlooked.
- Direct search for common zeros in (C2), (C5), (C6): none.
- The Theorem itself at 30 pseudo-random coins (Cayley transforms of random Hermitian matrices with entries in (1/16)ℤ[i]; all critical points located, 8 to 14 modulo ι, #extrema = #saddles): the four eigenvalues of R are always different. The smallest gap is 0.0048; the gap is always at least 14 times the difference between two quadrature resolutions (at most 5.2·10^{-4}).
- The definition of R in 0.1 at the Fourier and Grover coins: the partial sums of Σa_n^\*a_n up to n = 480 have the eigenvalues 0.55184, 0.38833, 0.38833, 0.28848 and 0.65941, 0.40695, 0.40695, 0.28789; the published values (arXiv:1302.7286v1, p. 32) are 0.5517, 0.3882, 0.3882, 0.2880 and 0.6593, 0.4069, 0.4069, 0.2878. So the text and the paper speak about the same operator, and the double eigenvalue at these special coins is reproduced.

## 6. What is proved and what is numerical evidence

Proved or certified by me: the exact statements of 3 (a) and (d); F_i ≠ 0 for the eight coins (balls, 300 bits, own program, given the formulas of Parts 6 and 8); the table for Φ_3, Φ_4, Φ_5 (exact); the hand derivations 4.1, 4.2; the implications in 3 (e); the repairs in Section 2; the logic of Part 9. Numerical evidence only: the direct integrations in 3 (b), the tests with period integrals in 3 (d) and 4.4, the end-to-end tests in 4.3 (both steps), the minimisations in 3 (e), the random coins and the published examples in Section 5. No statement of the verdict needs the numerical evidence except as a confirmation.
Not checked by me: the statements of Parts 0–7, which I took as given (I used and tested parts of them, as described).

## 7. Sources read

- J. Bourgain, F. A. Grünbaum, L. Velázquez, J. Wilkening, *Quantum recurrence of a subspace and operator-valued Schur functions*, arXiv:1302.7286v1, 28 February 2013: Section 4.2 (pp. 29–32). Bibliographic data: Crossref.
- E. Bierstone, P. D. Milman, *Semianalytic and subanalytic sets*, Publ. Math. IHES 67 (1988) 5–42, numdam: Sections 1–3 (the statements named in 3 (g)). Bibliographic data: Crossref.

## 8. Programs (in `checks/independent-proof-square-audit-e/`; the file `README.md` there gives the commands)

gq.py, coins.py, step1.py (exact data); m0.py, num_M.py (M_0, direct integration); table.py, looptest.py (table of 8.4, difference equation); periods.py, per_test.py, case2_a.py, case2_b.py (Case II); own_F.py, repro.py, direct_C.py, testB.py (F_1–F_6, printed digits, direct search, class (B)); loop_const.py (constants of 6.4); endtoend.py, e2e.py, e2e_conv.py, e2e_xx_all.py, e2e_full.py, e2e_full_small.py, e2e_full_all.py, crit_all.py, fullblock_table.py, model_loop.py (R(C(t)), lists of critical points, frozen integrals against the loop formula); random_coins.py, fourier_check.py (Section 5); basis_check.py (Finding 5); v2_table.py, v2_fold_tau.py (Addendum); the outputs `*.txt`.

## Addendum: version 2

Object: version 2, the final version of the author, 111049 bytes, sha256 `74bdc5e18eeaeb7287300a165a017d93a8dfe1bf637da91ba3bd836ff7fee6a5` (verified), and its programs. "v2 l. n" are its line numbers; the published version has the same lines up to Section 8.5. My own comparison of the two versions, line by line, gives the same places as the list of changes by the author (22 places), so this list is complete. The 32 programs of version 1 are unchanged; ten files are new (mnum.py, recheck.py, recheck_fold.py and seven files `test_ind*.py`).

### A.1 Verdict for version 2

**Part 8 (8.1, 8.3, 8.4, 8.5) and Part 9 as a whole: VALID WITH MINOR FIXES. No gap.** All changes are correct. They repair completely the one sentence of Part 8 that was false (Finding 1) and the missing normalisation (Finding 2). What is left are one digit, one paragraph of documentation and three short additions (A.5); none of them touches a number that the proof uses.

| item | verdict for version 2 | open findings |
|---|---|---|
| 8.1 (rules, list of programs, exact data) | VALID WITH MINOR FIXES | 4 |
| 8.2 (α), formula (8.3) | VALID | |
| 8.2 (β), (γ), new text | VALID | |
| 8.3, formula (8.4) (text unchanged) | VALID | remark 7 |
| 8.4, table for Φ_3, Φ_4, Φ_5 (unchanged) | VALID | |
| 8.4, curve C(t), local data, constant frame F(0) | VALID | |
| 8.5, "F_1,…,F_6 ≠ 0 imply (C1)–(C6)" | VALID WITH MINOR FIXES | 6 |
| 8.5, normalisation (new) and table | VALID WITH MINOR FIXES | 3 |
| 7.11/8.5, "one coin of each class is enough" | VALID WITH MINOR FIXES | 5 |
| Proposition 8 | VALID WITH MINOR FIXES (given Parts 1–7) | 5 |
| Theorem, proof in Part 9 (unchanged) | VALID (given Parts 1–8) | |
| 9.1 (unchanged) | VALID | |
| 9.2, 9.3, 9.4 (new text) | VALID (the remark on L. Eriksson in 9.3 could not be checked) | |
| status table | VALID | |
| "Idea of the proof" | VALID WITH MINOR FIXES (one sentence is too strong, see A.4) | |

### A.2 My findings: repaired completely, partly or not at all?

| finding on version 1 | version 2 |
|---|---|
| 1 (8.4: moving frame F(t) against constant frame F(0)) | repaired completely |
| 2 (8.1, 8.5: normalisation of the printed numbers) | repaired completely |
| 3 (8.5: digit of [B<], F_2 (12)) | not at all |
| 4 (8.1: cert_cond.py prints "FAIL") | not at all |
| 5 (7.11, 8.5: F_4, F_5 are not defined on the whole stratum) | not at all |
| 6 (8.5, (C5): complex κ') | not at all |
| remarks 7 and 8 (optional) | not taken up |

The author did not know this report, so this is no reproach. The repairs for 3–6 in Section 2 can be inserted into version 2 as they stand.

### A.3 The digit

**[B<], F_2 (12): −0.0041379 is right, −0.0041380 is wrong.** With the normalisation of v2 l. 459 taken literally my balls give −0.00413794948058156…, radius below 10^{-20}; rounding and truncation to five significant digits both give −0.0041379. The same follows from the author's programs: cert_q1b.py prints −0.00413795 ± 5.2·10^{-10} (which was rounded a second time), and the new recheck.py prints −0.0041379. All other 65 numbers of the table are correctly rounded; I compared the numbers as they stand in the text of version 2. For the proof only F_2 ≠ 0 matters.

### A.4 The changes, one by one

**8.3.** The text of 8.3 is unchanged, word for word. What changed is 8.2 (β), (γ), to which the proofs in 8.3 refer.
- *(β), v2 l. 413.* The new sentence closes a small hole: Ψ_s → Ψ_0 is not uniform near the second point v = −2/3 where the two zeros X of P(·,v) meet. I checked: there τ = 0, ∂_XP = 0, ∂_vP = 3/2 ≠ 0, so the discriminant has a simple zero in κ_2 and |κ_2−κ_\*(s)|^{-1/2} is integrable, uniformly in s. P(−i,v) has no real zero (Im P(−i,v) = v−½, and at v = ½ Re P = 5/4), so 𝒢(−i,v) gives no further singular point. For the eight pair coins there is no such second point: the two zeros meet only at t = 0 and t = ∞, which are the two critical points. So the reference to (β) in 8.3 is in order.
- *(γ), v2 l. 414.* The parity argument for "no term τ^{-1}" is correct. I also computed the expansion exactly: on the level curve T/((1+v²)(1+X²)) tends to −¼(1,1,1,1)^T(1,1,1,1) for τ → ∞, and the coefficient of τ^{-1} is exactly 0.

**8.4, v2 l. 447 (constant frame F(0) instead of F(t)).** Correct and complete. In the regime |L| ~ |t|^{-2} one has 𝒩_FU, 𝒩_UF = O(|t|) and 𝒩_UU = O(|t|²), so F(t)^#𝒩F(t)−F^#𝒩F = O(|t|²); as Γ is homogeneous and ℓ_1, ℓ_2 are independent on the polydiscs of (6.6), Γ is the same. The argument for 𝔅 is correct too: a_1(0,0)VX = d_1u_1(u_1^\*VX) = 0, and a_2(0,0)VX is a multiple of u_2. The statement agrees with my two proofs (Finding 1), with my period integrals (three ways to β_1, β_2, 𝔅, equal to 10^{-37}), and with the author's own programs: cert_c0cond.py works in the constant frame, the new recheck.py in the moving frame, and F_3,…,F_6 at [C+], [C−] are the same.
Optional, for the reader: (i) F(t) = F+tVX+O(t²) supposes that F(t) is chosen with F^\*F'(0) = 0; in general there is a term tFY with Y^\* = −Y, which changes F^#𝒩F by O(|t|) only, and that is enough as well. (ii) Say that in the constant frame the first order part of F^#a_2 is not a multiple of s−t (the coefficient of u_2 has an additional term with t), and that in (6.18) the full first order part has to be inserted.

**8.5, v2 l. 459 (normalisation).** Correct and complete. The printed vectors were checked exactly in Q(i): T_2Cu_2 = u_2 for all eight coins, and (1−C)u_2 = 2i𝐛 for [C±]. With exactly these vectors, this basis of U^⊥ and these divisors, my own data reproduce 65 of the 66 numbers of the table; the exception is the digit of A.3. The sentence "the formulas below suffice to repeat everything" in 8.1 is now true also for the printed digits. "All digits are certified" is still not true for one digit.

**Part 9.**
- *9.2, item 3.* Correct. The error bounds (6.11), (6.12), (6.20) are indeed used up to |L| = ε/|t| (Case I) and ε/|t|² (Case II), the domain of Proposition 6.3; the references to 9.4 (d), (e) are right.
- *9.3.* The two added facts (Cauchy–Binet formula, transversality of generic paths in (S5)) belong there. "Everything else is proved above" is meant apart from elementary analysis (residue theorem, Cauchy's estimates, Parseval's identity and the like), which is acceptable. The remark on L. Eriksson needs a source in a publication (the published version names his paper). I could not check it (see Section 3 (g)); it is not used.
- *9.4.* "Nothing else in the proof depends on a computation" is true: I looked through Parts 0–7 for computations and found none. The list (a)–(g) agrees with the programs: (a) test_chk4, test_chk5, test_chk3; (b) test_ind1, test_ind2, test_ind3; (c) test_ind5; (d) test_chk6, test_ind6, test_ind8; (e) test_pair, test_c0, test_d4; (f) test_ind7; (g) recheck, recheck_fold. The results of my runs are in A.6. Four remarks, all about tests only. In (b), "differences proportional to t" holds for [C+] and for the U-parts; at [C−] the differences of the FF-parts are about ten times larger at t=1/500 than at t=1/1000. In (g), recheck.py still takes the constants logβ_j from (8.4), so (8.4) is only partly by-passed there (test_ind2 and my own integrations test all of (8.4)). The scripts c0num, ccoin, coin, crit, cwall, foldcheck, foldcoin, foldconst, foldindep, mastertest, mastertest2, seqrun and cert_test are named neither in 8.1 nor in 9.4; a half-sentence should say which of them are only imported by other programs and which are old tests. Line 1 of test_chk5.py contains an absolute path of the author's computer; it should be '.' (the program runs all the same if it is started in its folder).
- *The proof of the Theorem and 9.1* are unchanged; Section 3 (g) applies.

**Status table (v2 l. 5–16).** Correct: contents, numbers of the propositions, and the places where certificates are used (8.2 in Part 5, 8.5 in Part 7) agree with the text. "Complete" is justified for Parts 8 and 9.

**"Idea of the proof" (v2 l. 18).** Correct and consistent with the text (Proposition 3 for every component; exactly one event; −(3/2π)t³B_3 log|t|; continuation around t = 0; 1+8 classes of strata: the 16 fold components form one class by Lemma 4.1, the pair strata eight classes by Lemma 4.2). One sentence is too strong: "At C_0 R is not analytic." This is not proved for every wall coin (it is clear where B_3 ≠ 0, resp. γ_\* ≠ 0) and it is not used. Better: "At C_0 R is in general not analytic."

**8.1 (list of programs, v2 l. 401).** Unchanged. The ten files exist, have together exactly 700 lines, need only python-flint (numpy for printing and tests) and run in about three seconds, apart from a floating point comparison at the end of cert_c0.py. Two things are missing: Finding 4 (cert_cond.py still prints "FAIL" for the six coins of (A), (B)), and p1table.py, the exact computation of the table in 8.4, which is named there and in 9.4 but not in 8.1. It would also help to say which program certifies which statement (A.5, item 2).

### A.5 What should still be changed (complete list)

1. **8.5, table, v2 l. 468:** replace −0.0041380 by −0.0041379.
2. **8.1, v2 l. 401, after the list of the scripts:** "The conditions of 8.5 are certified by cert_q1b.py (F_1 and F_2 in both orders, all eight coins) and cert_d4.py (F_1, F_3–F_6, all eight coins); cert_poles.py checks the poles, cert_fold.py gives 8.2, p1table.py gives the table in 8.4. The other files are used by these. cert_cond.py, if it is run by itself, also tests two conditions of an earlier version which do not occur here (gC, P8), and therefore prints FAIL."
3. **7.11 or 8.5:** the text of Finding 5 (functions which are analytic on the whole stratum 𝒯).
4. **8.5, v2 l. 457, at the end of the bracket:** "(The rows are real, so with κ' also Re κ' gives a kernel vector; so we may assume κ' real.)"
5. **Idea of the proof, v2 l. 18:** "At C_0 R is in general not analytic."
6. Optional: remarks 7 and 8; the two half-sentences for 8.4 above.

### A.6 Programs which I ran for version 2

All programs ran without an error. The comparison is with what 9.4 says.

| program (item of 9.4) | result of my run |
|---|---|
| cert_c, cert_cond, cert_q1, cert_q1b, cert_d4, cert_c0, cert_c0cond, cert_a, cert_fold, cert_poles, p1table (inside the proof) | unchanged files, see 3 (f); all numbers of 8.2, 8.4, 8.5 are reproduced, except the digit of A.3; cert_cond.py prints FAIL (Finding 4) |
| test_chk4, test_chk5, test_chk3 (a) | (4.1)–(4.3), (4.5): 10^{-15}; (2.3): 3·10^{-7} (finite differences); (2.4): 7 digits; (5.3): 12 digits and more; four random constructions of 3.3 are correct |
| test_ind1 (b) | K: 8.2·10^{-8}; coefficients of ς^{-1}, ς, ς^3, ς^5: 3·10^{-9}, 7·10^{-7}, 3·10^{-5}, 1.4·10^{-3} |
| test_ind2 (b) | M_0: at most 5.0·10^{-8}; coefficient of log s: at most 4.6·10^{-9} |
| test_ind3 (b) | the a_j-blocks and β_1, β_2 agree up to O(t), equally well for F(0) and for F(t) (as it must be, by v2 l. 447) |
| test_ind5 (c) | two models, both signs of t: relative differences 8·10^{-7} to 1.1·10^{-6} |
| test_chk6, test_ind6, test_ind8, p1check (d) | nine monomials: differences ≤ 3·10^{-7}; Φ_3, Φ_4, Φ_5: 7 digits; 𝔤: all 7 printed decimals; 𝔎_1: differences ≤ 8.1·10^{-6}; two more monomials against direct integrals: agreement within the truncated series |
| test_pair, test_c0, test_d4 (e) | ratios tend to 1 as they should (test_c0 prints 4, 2, 2, 1 for the xx-block because it uses u_1/2 there); ff: errors proportional to t; 𝔎_1,…,𝔎_4: relative errors ≤ 2.4·10^{-7} |
| test_ind7 with 60 coins (f) | in all 60 cases four different eigenvalues; smallest gap 0.0078, median 0.0536 |
| recheck, recheck_fold (g) | all entries of the table, [B<], F_2 (12) as −0.0041379; eigenvalues −141.63379934, −0.05615276925, 0, 1.97583668206 and the five determinants to 10 digits |

So the description in 9.4 is accurate.
