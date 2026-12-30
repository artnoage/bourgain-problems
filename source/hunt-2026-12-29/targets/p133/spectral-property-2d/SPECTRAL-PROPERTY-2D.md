# The spectral property of Fibich–Merle–Raphaël in dimension 2

Computer-assisted proof, 30 December 2026 (corrected version).

**About this version.** This is the corrected version of a text which was audited on the same day. The audited version has the sha256
`882a15f766da6e34c840f27944380a3eef54225e35bce3193617e9a48cbc067c`; the auditor had it together with a list of 24 corrections. The audit derived every
statement again, read the three programs line by line against the text, ran them with other parameters and with another arithmetic in place of
python-flint, and certified the five problems of Proposition 7 and the inequalities of Section 8 with separate programs, which do not use
FLINT. It found no error and no gap. Two earlier readers, one for the text and one for the programs, had come to the same result. Theorem 1,
Corollary 2, the programs and their outputs are the same as in the audited version. The corrections are: (1) *Completions.* Propositions 7
and 13 now contain all hypotheses which the proofs use (the programs had checked them already), and the place where they are used is named;
the continuity of u' in Lemma 8(a); the error bounds of one function of the second program (Section 7.2); the hypotheses of Lemma 12 (Section
7.4); the undefined operation (Section 6.1); the lists of the trusted operations (Section 10.2). (2) *Credit and references* (first page,
Sections 0 and 9, [Per]). (3) *Wording*, and one rounded number (Section 8). The author and all readers are AI agents; no human mathematician
has checked the text.

**What is proved, quoted and computed.** *Proved:* the spectral property of Fibich, Merle and Raphaël [FMR] in dimension d = 2, with the
constant δ_0 = 1/20 (Theorem 1 and Corollary 2). All lemmas are proved here. *Quoted:* textbook facts only, namely existence, uniqueness and
smooth dependence on parameters for ordinary differential equations, the contraction principle, Cauchy's estimates, Parseval's identity for
Fourier series, the density of C_c^∞(R²) in H¹(R²), and the smoothness and decay of radial H¹ solutions of the equation for Q. The
uniqueness of the ground state Q is proved in Section 8 with the program `verify_unique.py`; instead one can quote Kwong's theorem [Kw], and
then Section 8 and this program are not needed. *Computed with rigorous enclosures:* a finite list of inequalities between real numbers,
namely Proposition 7 (`verify_sp2.py`, ball arithmetic) or, instead of it, Proposition 13 (`verify_sp2_second.py`, exact integer
arithmetic), and the inequalities (a), (b), (c) of Section 8 (`verify_unique.py`, ball arithmetic). The proof uses no result of ordinary
floating-point arithmetic.

**Not claimed as new.** The result for d = 2 is not claimed as new. Fibich, Merle and Raphaël [FMR] (2006) reduced it to the numbers
of zeros of a few solutions of ordinary differential equations and to the signs of a few scalar products, which they computed in ordinary
floating-point arithmetic without error bounds. Two unrefereed deposits of December 2026, [Ano]
(ball arithmetic) and [Per] (interval arithmetic), claim proofs with rigorous arithmetic. These two deposits were not checked here, and
nothing is taken from them. Details are in Section 0.

| file | content |
|---|---|
| `SPECTRAL-PROPERTY-2D.md` | this text: statement, complete proof, tables, exact description of what the programs prove |
| `verify_sp2.py`, `out_sp2.txt` | first program (ball arithmetic: python-flint/Arb), 17 s: PASS |
| `verify_sp2_second.py`, `out_sp2_second.txt` | second program (pure Python integers, a different argument), 8 s: PASS |
| `verify_unique.py`, `out_unique.txt` | uniqueness of the ground state (ball arithmetic), 33 s: PASS; not needed if [Kw] is quoted |
| `README.md` | how to run the programs; which printed check belongs to which lemma |
| `tests/` | negative controls, check of the tables of this text against the outputs, comparisons; not part of the proof |

Contents: 0 Result. 1 Idea and notation. 2 The ground state. 3 Radial sectors. 4 Three lemmas on radial forms. 5 The certified statements
and the proof of Theorem 1. 6 The first program. 7 The second program and a second proof of Theorem 1. 8 Uniqueness of the ground state. 9
Comparisons, what is not claimed, how to reproduce. 10 For the auditor: where to look, trust base. References.


## 0. Result

Let Q be the ground state: the positive radial solution in H¹(R²) of ΔQ - Q + Q³ = 0. It is unique (Section 8; [Kw]). Write r = |y|, Q' =
dQ/dr, ΛG = G + y·∇G, and

    Q_1 = ΛQ = Q + rQ',     Q_2 = ΛQ_1 = Q + 2rQ' + r²(Q - Q³),                                                  (0.1)
    V_1 = 3Q rQ',           V_2 = Q rQ',           L_i = -Δ + V_i   (i = 1,2).

(For Q_2: ΛQ_1 = Q + 3rQ' + r²Q'' and r²Q'' = r²(Q - Q³) - rQ'.) All functions are real, (f,g) = ∫_{R²} fg dy. For ε ∈ H¹(R²) let

    H_i(ε) = ∫|∇ε|² + ∫V_i ε²  ( = (L_i ε,ε) ),        N(ε) = ∫|∇ε|² + ∫ε² e^{-|y|}.

**Theorem 1.** Let ε ∈ H¹(R²) be real-valued.

(i) If (ε,Q) = (ε,y_1Q) = (ε,y_2Q) = 0, then H_1(ε) ≥ (1/20) N(ε).

(ii) If (ε, Q_1 + (7/20)Q_2) = 0, then H_2(ε) ≥ (1/20) N(ε).

**Corollary 2 (spectral property, d = 2).** Put δ_0 = 1/20. For all real ε_1, ε_2 ∈ H¹(R²) with

    (ε_1,Q) = (ε_1,Q_1) = (ε_1,y_iQ) = 0,      (ε_2,Q_1) = (ε_2,Q_2) = (ε_2,∂_iQ) = 0      (i = 1,2)

one has (L_1ε_1,ε_1) + (L_2ε_2,ε_2) ≥ δ_0 ( ∫|∇ε|² + ∫|ε|² e^{-|y|} ), where ε = ε_1 + iε_2.

*Proof.* The conditions on ε_1 contain those of (i), and those on ε_2 imply that of (ii). Add (i) and (ii). ∎

Corollary 2 is the spectral property as it is stated in [FMR], for d = 2: eight linear conditions, and the same operators L_1, L_2. Theorem
1 uses only four conditions: (ε_1,Q_1) = 0 and (ε_2,∂_iQ) = 0 are not used, and of (ε_2,Q_1) = (ε_2,Q_2) = 0 only one combination is used.

**Structure of the proof.** The proof of Theorem 1 consists of the analysis in Sections 2-5 and of a finite list of inequalities
(Proposition 7), which `verify_sp2.py` proves with rigorous error bounds (Section 6). Section 7 gives a second proof of Theorem 1 from a
different list of inequalities (Proposition 13), which `verify_sp2_second.py` proves in exact integer arithmetic. One of the two is enough.
The computed function is identified with the ground state by Lemma 1 (existence near the computed value) and by uniqueness (Section 8, or
[Kw]). What is not claimed is listed in Section 9; the places which deserve the most careful check, and the trust base, are listed in
Section 10.

**Relation to earlier work.** Fibich, Merle and Raphaël [FMR] stated the property and gave a computer-assisted proof for d = 2, 3, 4: a
rigorous reduction to the numbers of zeros of a few solutions of ordinary differential equations and to the signs of a few scalar products,
which were computed in floating-point arithmetic without certified error bounds. Yang, Roudenko and Zhao [YRZ] recomputed the scalar
products of the radial part for d = 2 in the same sense ([YRZ, Table 27]). They mention an erratum to [FMR] ("personal communication"),
which was not available here; Corollary 2 is the statement as it is printed in [FMR], and its proof does not use [FMR]. Two recent deposits, both unrefereed, claim proofs with rigorous
arithmetic for 2 ≤ d ≤ 10, hence also for d = 2: [Ano] (23 December 2026; ball arithmetic; according to its report the constant δ_0 comes
from a compactness argument and is not explicit) and [Per] (25 December 2026; interval arithmetic in double precision, with the explicit
constant 0.000999...). They were not checked here; only their statements and printed values are quoted.

So the following is **not** claimed to be new: the property for d = 2; the existence of an explicit constant; the device of putting the
constant into the operator, see (1.1), which is also used in [Per] and, for the term with e^{-|y|}, already in [FMR, (13)]; the
larger spaces E_l and the logarithmic cut-off (compare [FMR, Section 4, (36), (37)] and [FMR, (18)]); and the fact that for d = 2 the conditions (ε_1,Q_1) = 0 and (ε_2,∂_iQ)
= 0 are not needed and that one combination of (ε_2,Q_1) = 0 and (ε_2,Q_2) = 0 is enough, which can be read off already from the proof in
[FMR] for N = 2 (Section 2.4, Steps 1 and 3, and Section 3.4; the combination there is Q_1 + 0.355 Q_2), and also from both deposits. The purpose of this document is a complete written proof for d = 2 which can
be checked on its own, with two programs which use different arguments and different arithmetic, and with a certificate for the uniqueness
of Q.


## 1. Idea and notation

**The constant is put into the operator.** For 0 ≤ δ < 1 put

    Vt_i(r) = (V_i(r) - δ e^{-r}) / (1-δ)        (written Vt in the programs).

Then, for ε ∈ H¹(R²),

    H_i(ε) - δ N(ε) = (1-δ) ∫ ( |∇ε|² + Vt_i ε² ).                                                             (1.1)

So the *coercivity* of H_i with the constant δ is the same as the *non-negativity* of the form with the potential Vt_i. No compactness
argument is needed, and the constant is explicit. Non-negativity under one linear condition is decided in each angular sector by the regular
solution of the zero-energy equation (one zero, or none) and by the sign of one number (φ,f), where φ is the bounded solution of the
equation with right side f.

**Notation.** ⟨f,g⟩ = ∫_0^∞ f g r dr for functions of r > 0. The number l = 0,1,2,... is the angular sector, and m = 2l+1. If w = r^l y,
then

    w'' + w'/r - l²w/r² = r^l ( y'' + (m/r) y' ).                                                              (1.2)

For l = 0,1,2,... let E_l be the space of all locally absolutely continuous w : (0,∞) → R with

    N_l(w) = ∫_0^∞ ( w'² + l²w²/r² + e^{-r}w² ) r dr < ∞.

E_l is larger than the corresponding part of H¹(R²): its elements need not be in L²(r dr); for example the constants are in E_0. If Ṽ is a
continuous function on [0,∞) with |Ṽ(r)| ≤ C e^{-r}, put for v,w ∈ E_l

    B_l(v,w) = ∫_0^∞ ( v'w' + l²vw/r² + Ṽ v w ) r dr,        q_l(w) = B_l(w,w).

By the Cauchy–Schwarz inequality |B_l(v,w)| ≤ max(1,C) N_l(v)^{1/2} N_l(w)^{1/2}; so B_l and q_l are continuous with respect to N_l. Also
⟨f,w⟩ converges absolutely and is continuous in w if ∫f²e^r r dr < ∞, because ⟨|f|,|w|⟩² ≤ ∫f²e^r r dr · ∫w²e^{-r} r dr.


## 2. The ground state

**The initial value problem.** For β > 0 let u = u_β be the solution of

    u'' + u'/r - u + u³ = 0  (r > 0),     u(0) = β,  u'(0) = 0,                                                (2.1)

and H = H_β = u'²/2 - u²/2 + u⁴/4. We use the following standard facts. (2.1) is (ru')' = r(u-u³), which is equivalent to u(r) = β + ∫_0^r s
log(r/s)(u-u³)(s) ds; by the contraction principle (note ∫_0^r s log(r/s)ds = r²/4) there is exactly one solution near r = 0, and u, u'
depend continuously on (β,r); for r > 0 the equation is regular. We have

    H' = -u'²/r ≤ 0,        H = u'²/2 + (u²-1)²/4 - 1/4 ≥ -1/4.                                                (2.2)

So u and u' stay bounded, the solution exists on [0,∞), and (β,r) ↦ (u,u') is continuous on (0,∞)×[0,∞). u is analytic. Finally

    u and u' have no common zero                                                                               (2.3)

(otherwise u ≡ 0 by uniqueness for the regular equation, but u(0) = β > 0).

**(2.4)** *If u = u_β > 0 on [r_1,∞) and u(r) → 0 as r → ∞, then u' → 0, H → 0, and H > 0 on [0,∞).* Indeed H has a limit by (2.2), so u'²
has a limit, and this limit is 0 because u converges. So H → 0. H is non-increasing, so H ≥ 0; if H(r_0) = 0, then H = 0 and u' = 0 on
[r_0,∞), so u is constant there, hence 0, contrary to (2.3).

**Lemma 1 (shooting).** Let 0 < β_- < β_+ and R > 0, and assume:

(a) for every β ∈ I = [β_-,β_+]: u_β > 0 on [0,R], u_β(R) < 1, u_β'(R) < 0;

(b) there is r_- with u_{β_-} > 0 on [0,r_-] and H_{β_-}(r_-) < 0;

(c) there is r_+ with u_{β_+}(r_+) < 0.

Then there is β* ∈ (β_-,β_+) such that u = u_{β*} satisfies u > 0 on [0,∞), u' < 0 on [R,∞), u(r) → 0 as r → ∞, and H ≥ 0.

*Proof.* For β ∈ I let T = T(β) = sup{ t > R : u_β > 0 and u_β' < 0 on [R,t] } ∈ (R,∞]. If T < ∞, then by (2.3) exactly one of the following
holds: u_β(T) = 0 and u_β'(T) < 0 (we write β ∈ Z), or u_β(T) > 0 and u_β'(T) = 0 (β ∈ N). If T = ∞ we write β ∈ D. So I is the disjoint
union of Z, N, D.

*Z is open in I.* If β ∈ Z, there is η > 0 with u_β' < 0 on [R,T+η] and u_β(T+η) < 0. The same inequalities hold for β̃ ∈ I near β, by
continuity and compactness. So u_β̃ has a first zero in (R,T+η), and u_β̃' < 0 up to this zero, i.e. β̃ ∈ Z.

*N is open in I.* If β ∈ N, then 0 < u_β(T) < u_β(R) < 1, so u_β''(T) = u_β(T) - u_β(T)³ > 0. There is η > 0 with u_β > 0 on [R,T+η] and
u_β'(T+η) > 0. The same holds for β̃ near β; so u_β̃' has a first zero in (R,T+η), and u_β̃ > 0 up to it, i.e. β̃ ∈ N.

*If β ∈ N, then u_β > 0 on [R,∞).* At T we have H = u²(u²-2)/4 < 0, since 0 < u(T) < 1. So H < 0 on [T,∞) by (2.2), but H = u'²/2 ≥ 0 at a
zero of u.

*If β ∈ D, then u_β → 0.* u = u_β decreases on [R,∞) to a limit a ∈ [0,1). By (2.2) H has a limit, so u'² has a limit, which is 0 because u
converges. By (2.1) u'' → a - a³, so a - a³ = 0 and a = 0. By (2.4) H > 0.

*β_+ ∈ Z:* by (a) and (c), u_{β_+} has a zero in (R,∞), which excludes N and D. *β_- ∈ N:* in case D we would have H > 0 on [0,∞), contrary
to (b); in case Z, u_{β_-}(T) = 0, so T > r_- by (b), and H(T) = u'(T)²/2 > 0 contradicts H(T) ≤ H(r_-) < 0.

I is connected and Z, N are disjoint, non-empty and open in I. So D ≠ ∅, and D contains neither β_- nor β_+. Take β* ∈ D. ∎

**Lemma 2 (decay).** Let u = u_{β*} be as in Lemma 1, R ≥ 1, q = u(R), and assume Rq² ≤ 1/2. Then for all r ≥ R

    0 < u(r) ≤ q e^{-(r-R)},        0 ≤ -r u'(r) ≤ (r+1) q e^{-(r-R)}.                                         (2.5)

*Proof.* On [R,∞): 0 < u ≤ q < 1 and H ≥ 0, so u'² ≥ u² - u⁴/2 ≥ u²/2 and -u' ≥ u/2. Hence (ru²)' = u² + 2ruu' ≤ u²(1-r) ≤ 0, and so ru² ≤
Rq² ≤ 1/2, i.e. u² ≤ 1/(2r), on [R,∞). Let p = -u'/u > 0. From (2.1),

    p' = p² - p/r - 1 + u².

Suppose p(r_1) ≤ 1 for some r_1 ≥ R. If 0 < p ≤ 1 at a point r ≥ R, then p² - p/r ≤ 1 - 1/r there (a convex function of p on [0,1] is at
most the larger of its values 0 and 1 - 1/r at the end points, and r ≥ 1), so p' ≤ -1/r + u² ≤ -1/(2r). Therefore p stays ≤ 1 on [r_1,∞) and
p(r) ≤ 1 - (1/2)log(r/r_1) → -∞, contrary to p > 0. So p > 1 on [R,∞), which gives the first estimate. Next, (ru')' = r(u-u³) is integrable
on [R,∞), so ru' has a limit; it is 0, because otherwise |u'| ≥ c/r for large r and u could not converge. Hence -ru'(r) = ∫_r^∞ s(u-u³)ds ∈
[0, ∫_r^∞ s q e^{-(s-R)}ds] = [0,(r+1)q e^{-(r-R)}]. ∎

**Identification with Q.** u_{β*}(|y|) is a positive radial solution of ΔQ - Q + Q³ = 0, and it is in H¹(R²) by (2.5). Conversely, a
positive radial solution Q in H¹(R²) is smooth, tends to 0 at infinity (radial functions in H¹(R²) are O(r^{-1/2})), and Q = u_β with β =
Q(0) > 0. By uniqueness (Section 8, or [Kw]) **Q = u_{β*}**. From now on Q = u_{β*}. If the hypotheses of Lemmas 1, 2 hold with a number R ≥
1 and q = Q(R), then for r ≥ R, with V = kQ rQ', k = 3 or 1,

    |Q| ≤ q e^{-(r-R)},   |rQ'| ≤ (r+1) q e^{-(r-R)},   |V| ≤ k(r+1) q² e^{-2(r-R)},
    |Q_1| ≤ (r+2) q e^{-(r-R)},   |Q_2| ≤ (r²+2r+3) q e^{-(r-R)}.                                              (2.6)

In particular |V_i|, |Vt_i| ≤ C e^{-r} on [0,∞), and the functions Q, rQ, Q_1, Q_2 are O((1+r)³e^{-r}).


## 3. Radial sectors

For ε ∈ H¹(R²), in polar coordinates, let a_0(r) = (1/2π)∫_0^{2π} ε dθ and, for l ≥ 1, a_l(r) = (1/π)∫_0^{2π} ε cos lθ dθ, b_l(r) =
(1/π)∫_0^{2π} ε sin lθ dθ. Then a_l, b_l ∈ E_l, and for every continuous Ṽ with |Ṽ| ≤ Ce^{-r}

    ∫ ( |∇ε|² + Ṽ ε² ) dy = 2π q_0(a_0) + π Σ_{l≥1} ( q_l(a_l) + q_l(b_l) ).                                    (3.1)

*Proof.* For ε ∈ C_c^∞(R²) this is Parseval's identity in θ for ε, ∂_rε and r^{-1}∂_θε. For these ε it holds for
every bounded continuous Ṽ; with Ṽ = 1 it shows that ε ↦
(a_0,(a_l,b_l)_{l≥1}) is, up to the factors 2π and π, an isometry from H¹(R²) into the direct sum of the Hilbert spaces {w : ∫(w'² + l²w²/r²
+ w²) r dr < ∞} ⊂ E_l. By density of C_c^∞(R²) the statement follows for all ε ∈ H¹(R²), since both sides of (3.1) are continuous on H¹(R²).
∎

For a radial function G, and for y_1 = r cos θ, y_2 = r sin θ,

    (ε,G) = 2π⟨a_0,G⟩,      (ε,y_1Q) = π⟨a_1,rQ⟩,      (ε,y_2Q) = π⟨b_1,rQ⟩.                                   (3.2)

If l ≥ l' ≥ 1, then E_l = E_{l'} and, for the same potential,

    q_l(w) = q_{l'}(w) + (l²-l'²)∫_0^∞ w² dr/r ≥ q_{l'}(w).                                                    (3.3)

**Lemma 3 (behaviour at 0 and ∞, cut-off).** Let w ∈ E_l.

(a) If l ≥ 1, then w(r) → 0 as r → 0 and as r → ∞. If l = 0, then w(r)²/|log r| → 0 as r → 0 and as r → ∞.

(b) For A > 1 let χ_A(r) = 1 for r ≤ A, χ_A(r) = 2 - (log r)/(log A) for A ≤ r ≤ A², χ_A(r) = 0 for r ≥ A². Then N_l(χ_A w - w) → 0 as A →
∞.

(c) If w(r_0) = 0, then w(r)² = o(|r-r_0|) as r → r_0.

*Proof.* (a) l ≥ 1: |(w²)'| = 2|ww'| ≤ r w'² + w²/r is integrable on (0,∞), so w² has limits at 0 and at ∞; they are 0 because ∫w² dr/r < ∞.
l = 0: for r > a > 1, |w(r)-w(a)| ≤ ∫_a^r|w'|ds ≤ (∫_a^∞ w'² s ds)^{1/2} (log(r/a))^{1/2}. So limsup_{r→∞} w(r)²/log r ≤ ∫_a^∞ w'² s ds for
every a > 1, and the right side tends to 0 as a → ∞. At 0 the proof is the same.

(b) (χ_Aw - w)' = -(1-χ_A)w' + χ_A'w. The integrals of (1-χ_A)²(w'² + l²w²/r² + e^{-r}w²) r tend to 0 by dominated convergence. The
remaining term is ∫χ_A'²w² r dr = (log A)^{-2}∫_A^{A²} w² dr/r. For l ≥ 1 it is at most (log A)^{-2}∫w²dr/r → 0. For l = 0 it is at most
(log A)^{-2} · sup_{r≥A}(w²/log r) · ∫_A^{A²}(log r)dr/r = (3/2) sup_{r≥A}(w²/log r) → 0 by (a).

(c) w(r)² = (∫_{r_0}^r w'ds)² ≤ |r-r_0| · |∫_{r_0}^r w'²ds|, and the last integral tends to 0. ∎

The case l = 0 of (b) is the reason for the logarithmic cut-off: in dimension 2 the elements of E_0 need not be small at infinity.


## 4. Three lemmas on radial forms

Fix l, m = 2l+1, and a continuous Ṽ on [0,∞) with |Ṽ| ≤ Ce^{-r}. "Piecewise C²" means: C² on the closed intervals between consecutive points
of a locally finite set of break points.

**Lemma 4 (positivity).** Let J ⊂ [0,∞) be a closed interval, bounded or not. Let y be continuous and piecewise C² on J and y > 0 on J, with
the possible exception of end points r_0 ∈ (0,∞) of J, where y(r_0) = 0 is allowed if y'(r_0) ≠ 0. Assume y'(ρ+) ≤ y'(ρ-) at each break
point ρ in the interior of J, and

    y'' + (m/r) y' ≤ Ṽ y      on J, away from the break points.                                               (4.1)

Let w ∈ E_l, and w(r_0) = 0 at each end point r_0 ∈ (0,∞) of J. Then ∫_J ( w'² + l²w²/r² + Ṽw² ) r dr ≥ 0.

*Proof.* By Lemma 3(b) we may assume that w vanishes for large r if J is unbounded (χ_Aw vanishes at r_0 if w does). In the interior of J
let u = r^l y > 0 and z = w/u. Then w' = u'z + uz' and, almost everywhere,

    r( w'² + l²w²/r² + Ṽw² ) = r u² z'² + ( r (u'/u) w² )' + (r w²/y) [ Ṽy - y'' - (m/r)y' ].                    (4.2)

(Proof of (4.2): (r(u'/u)w²)' = (ruu'z²)' = (ru')'uz² + ru'²z² + 2ruu'zz', so r w'² = ru²z'² + (r(u'/u)w²)' - (ru')'w²/u, and by (1.2)
(ru')'/r - l²u/r² = r^l(y'' + (m/r)y').) The first and the third term on the right are ≥ 0. Integrate over [a,b] ⊂ interior of J. The middle
term gives [r(u'/u)w²]_a^b plus the sum over the break points ρ ∈ (a,b) of ρ(w(ρ)²/y(ρ))(y'(ρ-) - y'(ρ+)) ≥ 0. Hence ∫_a^b(...)r dr ≥
[r(u'/u)w²]_a^b. Let a, b tend to the end points of J. The boundary terms tend to 0:

* at 0: r u'/u = l + r y'/y with y(0) > 0 and y' bounded near 0. If l ≥ 1, then w(r) → 0. If l = 0, then the term is O(r w(r)²) → 0 by Lemma
  3(a).
* at ∞: w = 0 for large r.
* at an end point r_0 ∈ (0,∞): |u'/u| ≤ C/|r-r_0| near r_0 and w² = o(|r-r_0|) by Lemma 3(c). ∎

**Lemma 5 (bounded solutions belong to E_l).** Let g and ê be piecewise continuous on [0,∞) with |g| + |ê| ≤ Ce^{-3r/4}. Let χ ∈ C¹([0,∞))
be piecewise C² with

    -( χ'' + (m/r)χ' ) + Ṽχ = g + ê                                                                            (4.3)

away from the break points, and assume: if l = 0, then χ = O(log r) and rχ' → 0 as r → ∞; if l ≥ 1, then χ = O(r^{-2l}) as r → ∞. Put φ =
r^lχ, f = r^lg, e = r^lê. Then φ ∈ E_l, and B_l(φ,w) = ⟨f+e,w⟩ for every w ∈ E_l. In particular q_l(φ) = ⟨f+e,φ⟩.

*Proof.* (r^mχ')' = r^m(Ṽχ - g - ê) =: r^m k, where k = O(e^{-r/2}). If l = 0, then rχ'(r) = -∫_r^∞ s k ds = O((1+r)e^{-r/2}); so χ' is
integrable, χ is bounded, and φ = χ ∈ E_0. If l ≥ 1, then r^mχ' is bounded, so χ' = O(r^{-2l-1}), φ' = O(r^{-l-1}), φ = O(r^{-l}) at
infinity, and φ = O(r^l), φ' = O(r^{l-1}) at 0; so φ ∈ E_l. Let w ∈ E_l vanish for large r. φ' is continuous on (0,∞), so ∫_0^∞ φ'w' r dr =
-lim_{a→0} aφ'(a)w(a) - ∫_0^∞ (rφ')' w dr. The limit is 0: for l ≥ 1 because aφ'(a) = O(a^l) and w(a) → 0, for l = 0 because aχ'(a)w(a) =
O(a|log a|^{1/2}). By (1.2) and (4.3), (rφ')' - l²φ/r = r(Ṽφ - f - e). This gives B_l(φ,w) = ⟨f+e,w⟩. Both sides are continuous in w with
respect to N_l, so by Lemma 3(b) the identity holds for all w ∈ E_l. ∎

**Lemma 6 (one linear condition).** Let r_0 > 0, and assume

(P) q_l(w) ≥ 0 for every w ∈ E_l with w(r_0) = 0;

(S) φ ∈ E_l, B_l(φ,w) = ⟨f+e,w⟩ for every w ∈ E_l, and ∫(f²+e²)e^r r dr < ∞;

(N) κ := -⟨f+e,φ⟩ > 0.

Then φ(r_0) ≠ 0, and for every w ∈ E_l with ⟨f,w⟩ = 0, with t = w(r_0)/φ(r_0),

    q_l(w) ≥ κt² + 2t⟨e,w⟩ ≥ -(1/κ) ∫_0^∞ e²e^r r dr · ∫_0^∞ w²e^{-r} r dr.                                    (4.4)

In particular, if e = 0, then q_l(w) ≥ κt² ≥ 0.

*Proof.* By (S) and (N) q_l(φ) = -κ < 0, so φ(r_0) ≠ 0 by (P). Let z = w - tφ. Then z ∈ E_l and z(r_0) = 0. By (P), (S) and ⟨f,w⟩ = 0, 0 ≤
q_l(z) = q_l(w) - 2tB_l(φ,w) + t²q_l(φ) = q_l(w) - 2t⟨e,w⟩ - κt². This is the first inequality; the second follows from κt² + 2tx ≥ -x²/κ
and the Cauchy–Schwarz inequality. ∎

Lemma 6 replaces the usual index argument ("the form has exactly one negative direction, and (L^{-1}f,f) < 0"). It needs no spectral theory,
and φ need not be in L²: for l = 0, φ has in general a non-zero limit at infinity.


## 5. The certified statements and the proof of Theorem 1

**Proposition 7 (certified by `verify_sp2.py`).** Let δ = 1/20, i.e. Vt_i = (V_i - δe^{-r})/(1-δ) = (20V_i - e^{-r})/19. Consider the five
problems

| problem | potential Ṽ | l | m | g | f = r^l g |
|---|---|---|---|---|---|
| (A) | Vt_1 | 0 | 1 | Q | Q |
| (B) | Vt_2 | 0 | 1 | Q_1 + (7/20)Q_2 | Q_1 + (7/20)Q_2 |
| (C) | Vt_1 | 1 | 3 | Q | rQ |
| (D) | Vt_2 | 1 | 3 | - | - |
| (E) | Vt_1 | 2 | 5 | - | - |

and let W be the solution of W'' + (m/r)W' = ṼW, W(0) = 1, W'(0) = 0 (so U = r^lW is the regular solution of the zero-energy equation in the
sector l).

(0) With β_-, β_+ as in Section 6.5 and R = 24: the hypotheses (a), (b), (c) of Lemma 1 hold, and 24u_β(24)² ≤ 1/2 for all β ∈ [β_-,β_+].
(So Lemmas 1 and 2 apply: Q = u_{β*} with β* ∈ (β_-,β_+), and (2.6) holds with R = 24.)

(1) In (D) and (E): W > 0 on [0,∞), and W has a positive limit at infinity.

(2) In (A), (B), (C): W has exactly one zero r_0 in (0,∞). Moreover lim rW' ≠ 0 in (A), (B), and lim W ≠ 0 in (C), as r → ∞.

(3) In (A), (B), (C) there is χ ∈ C²([0,∞)) with -(χ''+(m/r)χ') + Ṽχ = g, χ'(0) = 0, which satisfies the conditions of Lemma 5 at infinity,
and φ = r^lχ satisfies ⟨φ,f⟩ < 0.

The enclosures are in Table 1 (Section 6). The program proves the same statements also for δ = 0, i.e. for the operators L_1, L_2
themselves. This is not needed for Theorem 1; it serves for the comparison with published values (Section 9).

**Proof of Theorem 1 from Proposition 7.** By (0) and (2.6) |Vt_i| ≤ Ce^{-r}, and f and g decay as Lemmas 5 and 6 require. *(A).* W is analytic near [0,∞) and has a simple zero at r_0 (a common zero of W and
W' would give W ≡ 0). Apply Lemma 4 with y = W on [0,r_0] and with y = -W on [r_0,∞): equality holds in (4.1). Adding the two results,
q_0(w) ≥ 0 for all w ∈ E_0 with w(r_0) = 0. This is (P) of Lemma 6. (S) holds by Lemma 5 with ê = 0, and (N) is (3). So

    q_0[Vt_1](w) ≥ 0  for w ∈ E_0, ⟨w,Q⟩ = 0.                                                                  (5.1)

In the same way (B) and (C) give

    q_0[Vt_2](w) ≥ 0  for w ∈ E_0, ⟨w,Q_1+(7/20)Q_2⟩ = 0;       q_1[Vt_1](w) ≥ 0  for w ∈ E_1, ⟨w,rQ⟩ = 0.      (5.2)

By Lemma 4 with J = [0,∞) and y = W, (D) gives q_1[Vt_2] ≥ 0 on E_1 and (E) gives q_2[Vt_1] ≥ 0 on E_2. By (3.3)

    q_l[Vt_2] ≥ 0 on E_l for l ≥ 1;       q_l[Vt_1] ≥ 0 on E_l for l ≥ 2.                                       (5.3)

Let ε satisfy the conditions of (i). By (3.2) ⟨a_0,Q⟩ = ⟨a_1,rQ⟩ = ⟨b_1,rQ⟩ = 0. So all terms of (3.1) with Ṽ = Vt_1 are ≥ 0, and by (1.1)
H_1(ε) - (1/20)N(ε) ≥ 0. Let ε satisfy the condition of (ii). Then ⟨a_0,Q_1+(7/20)Q_2⟩ = 0, all terms of (3.1) with Ṽ = Vt_2 are ≥ 0, and
H_2(ε) - (1/20)N(ε) ≥ 0. ∎


## 6. The first program: `verify_sp2.py`

### 6.1 Ball arithmetic

The program uses the types `arb` (balls [mid ± rad] of real numbers) and `fmpq` (exact rationals) of python-flint, i.e. the library
FLINT/Arb [Jo]. The result of each operation on balls is a ball which contains all exact results for all points of the input balls. `x > 0`
is True only if every point of the ball x is positive. All step sizes, radii, degrees and precisions are exact rational or integer
parameters; the proof does not depend on how they are chosen, because the hypotheses of the lemmas below are checked in each step. If a
hypothesis fails, the program stops with an error. (The division by a ball which contains 0 gives the result nan; every comparison with nan
is False, and `contains(0)` is True for nan. So an undefined operation can make a check fail,
stop the program or keep it from ending, but it can never make a check pass.)

### 6.2 Bounds on complex discs and remainders

**Lemma 8.** Let m ≥ 1 be an integer, ρ ≥ 0, ϱ > 0, D = {z ∈ C : |z-ρ| ≤ ϱ}, and either ρ = 0 and κ = 1, or 2ϱ ≤ ρ and κ = ρ/(ρ-ϱ).

(a) Let 0 ≤ λ ≤ 1, let u solve u'' + u'/r = λu - u³ (with u'(0) = 0 if ρ = 0), and m_0 ≥ |u(ρ)| + ϱκ|u'(ρ)|. If ϱ²κ(1+4m_0²) ≤ 1/2, then u
has a continuation which is continuous on D and analytic inside D, and |u| ≤ 2m_0 on D. If |u| ≤ M on D, then also |u| ≤ m_0 + ϱ²κ(M+M³) and
|u'| ≤ κ(|u'(ρ)| + ϱ(M+M³)) on D; by (6.1) u' is continuous on D, too.

(b) Let Ṽ, g be continuous on D and analytic inside D, |Ṽ| ≤ M_V, |g| ≤ M_g, ϱ²κ^mM_V < 1, and let y solve y'' + (m/r)y' = Ṽy - g (with
y'(0) = 0 if ρ = 0). Then y has a continuation as in (a), and on D |y| ≤ ( |y(ρ)| + ϱκ^m|y'(ρ)| + ϱ²κ^mM_g ) / (1 - ϱ²κ^mM_V).

(c) Let y be continuous on D and analytic inside D, |y| ≤ M on D, y(ρ+t) = Σ a_n t^n, 0 < h < ϱ, x = h/ϱ. Then for 0 ≤ t ≤ h

    |y(ρ+t) - Σ_{n≤N} a_n t^n| ≤ M x^{N+1}/(1-x),
    |y'(ρ+t) - Σ_{1≤n≤N} n a_n t^{n-1}| ≤ (M/h) x^{N+1} ((N+1)-Nx)/(1-x)²,
    |∫_0^h y(ρ+t)dt - Σ_{n≤N} a_n h^{n+1}/(n+1)| ≤ M h x^{N+1}/(1-x).

*Proof.* Let y'' + (m/z)y' = F with F analytic inside D. Then (z^my')' = z^mF, and integration along the segment from ρ to z ∈ D gives

    y'(z) = (ρ/z)^m y'(ρ) + ∫_ρ^z (s/z)^m F(s) ds.                                                             (6.1)

If ρ = 0, the first term is absent and |s/z| ≤ 1 = κ. If ρ > 0 and s = ρ + τ(z-ρ), 0 ≤ τ ≤ 1, then |s/z| = |1 - (1-τ)(z-ρ)/z| ≤ 1 + ϱ/(ρ-ϱ)
= κ; for τ = 0 this is |ρ/z| ≤ κ. So

    |y'(z)| ≤ κ^m( |y'(ρ)| + ϱ sup|F| ),        |y(z)| ≤ |y(ρ)| + ϱκ^m|y'(ρ)| + ϱ²κ^m sup|F|.                  (6.2)

(b) The equation is linear with coefficients analytic inside D (for ρ > 0 the point 0 is not in D; for ρ = 0 the regular solution is given
by a power series), so y is analytic inside D. Apply (6.2) with F = Ṽy - g on a disc with a slightly smaller radius ϱ', where sup|y| < ∞,
solve for sup|y|, and let ϱ' → ϱ. By (6.2) y' is bounded, so y is continuous on D.

(a) On the closed set K = {v continuous on D, analytic inside D, |v| ≤ 2m_0} consider Φ(v)(z) = u(ρ) + ∫_ρ^z [ (ρ/ζ)u'(ρ) + ∫_ρ^ζ
(s/ζ)(λv-v³)(s)ds ] dζ. As in (6.2), |Φ(v)| ≤ m_0 + ϱ²κ(2m_0+8m_0³) = m_0(1 + 2ϱ²κ(1+4m_0²)) ≤ 2m_0. So Φ maps K into K. On the ray from ρ
through z, with b = κ(1+12m_0²), |Φ(v_1)-Φ(v_2)| at distance t is at most b times the double integral of |v_1-v_2| over 0 ≤ σ ≤ τ ≤ t; so
|Φⁿ(v_1)-Φⁿ(v_2)| ≤ (bϱ²)ⁿ/(2n)! · sup|v_1-v_2|, and a power of Φ is a contraction. The fixed point solves the initial value problem at ρ,
so it is the continuation of u. The last two bounds are (6.2) with F = λu - u³, |F| ≤ M+M³.

(c) Cauchy's estimate gives |a_n| ≤ Mϱ^{-n}. Sum the geometric series Σ_{n>N}x^n and Σ_{n>N}nx^n = x^{N+1}((N+1)-Nx)/(1-x)². ∎

### 6.3 One step

Let the values at ρ of Q, Q' and, for each problem, of W, W' and X, X' be enclosed in balls. Here X is the solution of

    X'' + (m/r)X' = ṼX - g,     X(0) = 0, X'(0) = 0.                                                          (6.3)

1. *Radius.* Try ϱ = 1/2, 1/4, 1/8, ... (at ρ = 0: 1/8, 1/16, ...) until ρ = 0 or 2ϱ ≤ ρ, the condition of Lemma 8(a) holds for Q (λ = 1),
   and ϱ²κ^mM_V ≤ 1/2 for all five problems. Here M_Q, M_{Q'} are the bounds of Lemma 8(a) on D, |z| ≤ ρ+ϱ on D, M_S = (ρ+ϱ)M_{Q'} bounds
   |zQ'|, M_V = (kM_QM_S + δe^{-(ρ-ϱ)})/(1-δ), and M_g = M_Q for g = Q, M_g = (1+C)M_Q + (1+2C)M_S + C(ρ+ϱ)²(M_Q+M_Q³) for g = Q_1+CQ_2, C =
   7/20.
2. *Step.* h = ϱ/8 (at ρ = 0: h = ϱ/2), shortened such that every integer is a grid point.
3. *Power series* at ρ up to degree N (N = 170 in the first step, then 56) of Q, S = rQ', Q-Q³, Ṽ = (kQS - δe^{-r})/(1-δ), g, W, X. An
   equation y'' + (m/r)y' = F, F = ΣF_nt^n, r = ρ+t, gives ρ(n+1)(n+2)a_{n+2} + (n+1)(n+m)a_{n+1} = ρF_n + F_{n-1}, and for ρ = 0:
   (n+2)(n+1+m)a_{n+2} = F_n. The coefficients are computed as balls.
4. *Values* at ρ+h, and ranges on [ρ,ρ+h], from the truncated series and the remainders of Lemma 8(c), with M from Lemma 8(a),(b).
5. *Zeros of W.* The signs of W at ρ and ρ+h must be certified. Either the range of W on the step does not contain 0, and there is no zero
   in the step; or the range of W' does not contain 0, W is strictly monotone, and there is exactly one zero in the step if the signs differ
   and none if they agree. (Otherwise the program stops.)
6. *Integrals.* ∫r^mWg dr and ∫r^mXg dr over the step, from the product series with Lemma 8(c), where |z^m g W| ≤ (ρ+ϱ)^mM_gM_W, and
   similarly for X.

The starting value Q(0) is the ball which contains [β_-,β_+]; so all enclosures hold for u_β for *every* β ∈ [β_-,β_+], in particular for Q
= u_{β*}. The grid ends at R = 24 (about 540 steps, 300 bits).

### 6.4 The half line r ≥ R

**Lemma 9.** Let R ≥ 1, let y solve y'' + (m/r)y' = Ṽy - g on [R,∞), and let η ≥ ∫_R^∞ r|Ṽ|dr, γ ≥ ∫_R^∞ r|g|dr.

(a) Let l = 0, η_1 ≥ ∫_R^∞ r|Ṽ|log(r/R)dr, η_1 < 1, T = Ry'(R), b = (|T| + |y(R)|η + γ)/(1-η_1), E = |y(R)|η + bη_1 + γ. Then for r ≥ R:
|y(r)| ≤ |y(R)| + b log(r/R), |ry'(r) - T| ≤ E, and ry' has a limit. If g = 0 (γ = 0), y(R)T > 0 and |T| > E, then y has no zero in [R,∞).

(b) Let l ≥ 1, η < 2l, S = y(R) + Ry'(R)/(2l), y* = (|y(R)| + R|y'(R)|/(2l) + γ/(2l))/(1 - η/(2l)), E = (y*η+γ)/(2l). Then for r ≥ R: |y| ≤
y*,

    |y(r) - y(R) - (Ry'(R)/(2l))(1-(R/r)^{2l})| ≤ E,                                                           (6.4)

y has a limit y_∞, |y_∞ - S| ≤ E, and y - y_∞ = O(r^{-2l}) if |Ṽ| + |g| = O(e^{-r/2}). If g = 0, and y(R), S have the same sign and |y(R)|,
|S| > E, then y has no zero in [R,∞).

*Proof.* (a) ry'(r) = T + ∫_R^r s(Ṽy-g)ds. Let r_1 > R and let β_1 be the maximum of |ry'| on [R,r_1]. Then |y(r)| ≤ |y(R)| + β_1log(r/R) on
[R,r_1], so β_1 ≤ |T| + |y(R)|η + β_1η_1 + γ, i.e. β_1 ≤ b. This gives the bounds; the integral converges absolutely, so ry' has a limit. If
y(R)T > 0 and |T| > E, then y' has the sign of T and of y(R) on [R,∞), so |y| increases.

(b) From (r^my')' = r^m(Ṽy-g), y(r) = y(R) + (Ry'(R)/(2l))(1-(R/r)^{2l}) + ∫_R^r (1-(s/r)^{2l})/(2l) · s(Ṽy-g)ds. If Y is the maximum of |y|
on [R,r_1], then Y ≤ |y(R)| + R|y'(R)|/(2l) + (ηY+γ)/(2l), so Y ≤ y*. This gives (6.4), and dominated convergence gives the limit and
|y_∞-S| ≤ E. If |Ṽ|+|g| = O(e^{-r/2}), then r^my' is bounded, y' = O(r^{-2l-1}), and y - y_∞ = O(r^{-2l}). The number y(R) +
(Ry'(R)/(2l))(1-(R/r)^{2l}) lies between y(R) and S; so its modulus is > E, and y(r) ≠ 0. ∎

*Constants.* By (2.6), with q ≥ Q(R) and J(j,c) = ∫_R^∞ r^je^{-c(r-R)}dr (computed in ball arithmetic by the formula J(j,c) = R^j/c + (j/c)J(j-1,c)),
and log(r/R) ≤ r/R, the program uses

    η   = [ kq²(J(2,2)+J(1,2)) + δe^{-R}J(1,1) ]/(1-δ),       η_1 = [ kq²(J(3,2)+J(2,2)) + δe^{-R}J(2,1) ]/((1-δ)R),
    |g| ≤ q e^{-(r-R)}Σ_jG_jr^j,   (G_j) = (1) for g = Q,  (2+3C, 1+2C, C) for g = Q_1+CQ_2,
    γ = qΣG_jJ(j+1,1) ≥ ∫_R^∞ r|g|,    γ_1 = qΣG_jJ(j+2,1)/R ≥ ∫_R^∞ r|g|log(r/R),    γ_m = qΣG_jJ(j+m,1) ≥ ∫_R^∞ r^m|g|.

*The function φ.* Let W_∞, X_∞ be the limits of rW', rX' (l = 0), or of W, X (l ≥ 1). If W_∞ ≠ 0, put c = -X_∞/W_∞ and χ = X + cW. Then
-(χ''+(m/r)χ') + Ṽχ = g, χ'(0) = 0; for l = 0 rχ' → 0 and χ = O(log r); for l ≥ 1 χ → 0, so χ = O(r^{-2l}). So χ satisfies the conditions of
Lemma 5, φ(0) = c for l = 0, and

    ⟨φ,f⟩ = ∫_0^∞ r^m g χ dr = ∫_0^∞ r^mgX dr + c∫_0^∞ r^mgW dr.                                              (6.5)

The parts ∫_R^∞ are bounded by |y(R)|γ + bγ_1 (l = 0) and y*γ_m (l ≥ 1), where y = X, W and b, y* are taken from Lemma 9.

### 6.5 What exactly the program proves

With M0 = 220620086465074607478363406457894019661027452060219, β_- = M0/10^50, β_+ = (M0+1)/10^50, R = 24:

* **(Q), `ground_state`** (400 bits, N = 100, h = ϱ/8 in every step, only u is integrated): u_{β_-} > 0 on [0,7331/128] and H_{β_-}(7331/128) < 0;
  u_{β_+}(7595/128) < 0. These are (b) and (c) of Lemma 1.
* **(Q), `sweep`:** for every β ∈ [β_-,β_+]: u_β > 0 on [0,24], u_β'(24) < 0, u_β(24) < 1, 24u_β(24)² ≤ 1/2. This is (a) of Lemma 1 and the
  hypothesis of Lemma 2. So Q(0) = β* ∈ (β_-,β_+) and (2.6) holds with R = 24.
* **`sweep`:** the number of zeros of W in (0,24] is 1 in (A), (B), (C) and 0 in (D), (E).
* **`tails_and_conclusion`:** W has no zero in [24,∞) (Lemma 9); W_∞ ≠ 0, and W_∞ > 0 in (D), (E); ⟨φ,f⟩ < 0 in (A), (B), (C).

This is Proposition 7. The program prints each inequality with its enclosure and counts the failed ones. It ends with PASS and with the exit
status 0 only if there is none.

### 6.6 Table 1: certified enclosures (from `out_sp2.txt`)

Q(0) = 2.20620086465074607478363406457894019661027452060219..., more precisely M0/10^50 < Q(0) < (M0+1)/10^50. Q(24) = 2.6972026e-11 ±
4.97e-19, Q'(24) = -2.7528320e-11 ± 3.35e-19.

**δ = 1/20** (used for Theorem 1). W_∞ = lim rW' in (A), (B) and W_∞ = lim W in (C), (D), (E); c = χ(0).

| | r_0 | W(24) | W_∞ | c | ⟨φ,f⟩ |
|---|---|---|---|---|---|
| (A) | (5/4, 81/64) | -1.36129703234 ± 2.25e-12 | -0.211928362 ± 2.50e-10 | -1.66966865 ± 5.18e-9 | **-0.43330058 ± 8.54e-9** |
| (B) | (71/32, 9/4) | -2.46663652390 ± 3.38e-12 | -1.031410282 ± 2.88e-10 | 1.642527 ± 5.65e-7 | **-0.44353 ± 6.49e-6** |
| (C) | (33/16, 67/32) | -0.230660931611 ± 3.72e-14 | -0.23206991416 ± 5.97e-12 | -2.55647924 ± 5.68e-9 | **-2.43574 ± 2.03e-6** |
| (D) | no zero | 0.254346899386 ± 2.01e-13 | **0.25189986967 ± 7.07e-12** | - | - |
| (E) | no zero | 0.138777851282 ± 1.71e-14 | **0.13876320233 ± 2.29e-12** | - | - |

**δ = 0** (the operators L_1, L_2 themselves; not needed for Theorem 1).

| | r_0 | W(24) | W_∞ | c | ⟨φ,f⟩ |
|---|---|---|---|---|---|
| (A) | (41/32, 83/64) | -1.66386672336 ± 2.90e-12 | -0.350425880866 ± 4.07e-13 | -1.11295857 ± 6.82e-9 | **-0.65343426 ± 6.75e-9** |
| (B) | (75/32, 19/8) | -2.38123105024 ± 2.84e-12 | -1.02079621222 ± 2.02e-12 | 1.675966 ± 3.01e-7 | **-0.55798 ± 5.60e-6** |
| (C) | (35/16, 71/32) | -0.221694051493 ± 3.61e-13 | -0.223342515751 ± 1.59e-13 | -2.75765117 ± 1.53e-9 | **-3.079755 ± 7.82e-7** |
| (D) | no zero | 0.293254418261 ± 3.21e-13 | **0.290943260991 ± 1.97e-13** | - | - |
| (E) | no zero | 0.163296768554 ± 3.15e-13 | **0.163282196512 ± 8.85e-14** | - | - |

Values of Q, Q', of W and of φ for r = 1,2,3,4,6,8,12,16,24 are printed in `out_sp2.txt`; for example Q(1) = 1.0586716 ± 1.18e-8, Q'(1) =
-1.2247570 ± 6.91e-9, Q(2) = 0.31657247 ± 4.72e-9, Q'(2) = -0.38144140 ± 3.58e-9.


## 7. The second program and a second proof of Theorem 1: `verify_sp2_second.py`

### 7.1 Idea

Here no linear differential equation is solved rigorously and no zeros are counted. The program constructs *explicit* functions, piecewise
polynomials with coefficients in 2^{-320}Z, and checks pointwise inequalities. Lemma 4 needs only a positive *supersolution*, and Lemma 6
allows an *approximate* φ with a defect e. The price is a small surplus of δ: put

    δ_1 = 1/20 + 1/1024 = 261/5120,       Vt_i = (V_i - δ_1e^{-r})/(1-δ_1) = (5120V_i - 261e^{-r})/4859,       B = 4859.

For w ∈ E_l let h_l(w) = ∫(w'² + l²w²/r² + Vw²) r dr. Then with q_l = q_l[Vt] for δ = δ_1, by the definition of Vt,

    h_l(w) - (1/20)N_l(w) = (1-δ_1) q_l(w) + (1/1024) N_l(w).                                                  (7.1)

So **it is enough that q_l(w) ≥ -(1/1024)∫w²e^{-r} r dr**: then the right side of (7.1) is ≥ (1/1024)(N_l(w) - ∫w²e^{-r} r dr) ≥ 0. By (4.4)
this holds for w ⊥ f if ∫e²e^r r dr ≤ κ/1024.

### 7.2 The grid and the function Q

R = 24, h = 2^{-4} on [0,2], h = 2^{-3} for r ≥ 2 (for u_{β_-} and u_{β_+} in (Q') the grid is continued beyond R). On the step [hs,h(s+1)] write r = h(s+τ), 0 ≤ τ ≤ 1. A polynomial p = Σc_nτ^n is
estimated by |p| ≤ Σ|c_n| and p ≥ c_0 + min(0, c_1 - Σ_{n≥2}|c_n|) on [0,1]. Sums, products and values at τ = 1 are exact integer
operations.

**Lemma 10 (a-posteriori bound).** Let v(τ) = u(h(s+τ)), where u solves (2.1), so (s+τ)v'' + v' = h²(s+τ)(v-v³) on [0,1]. Let P be a
polynomial, |P| ≤ A on [0,1], and

    |(s+τ)P'' + P' - h²(s+τ)(P-P³)| ≤ d(s+τ),     |v(0)-P(0)| ≤ e_0,     |v'(0)-P'(0)| ≤ e_1     (e_1 = 0 if s = 0).

Let η > 0, L ≥ h²max(1, 3(A+η)²-1), L < 2, μ = (2e_0+2e_1+d)/(2-L), and assume e_0 < η, μ < η. Then on [0,1], with G = Lμ+d,

    |v-P| ≤ μ,    |v'-P'| ≤ e_1+G,    |v(1)-P(1)| ≤ e_0+e_1+G/2,    |v'(1)-P'(1)| ≤ s e_1/(s+1) + G.

*Proof.* Let E = v-P and let [0,τ_1] be an interval on which |E| ≤ η. There |v-v³-(P-P³)| ≤ max(1,3(A+η)²-1)|E|, so ((s+τ)E')' = (s+τ)k with
|k| ≤ L|E|+d. Let E_1 = max_{[0,τ_1]}|E|. Because ∫_0^τ(s+σ)dσ ≤ τ(s+τ), |E'(τ)| ≤ s e_1/(s+τ) + τ(LE_1+d) and |E(τ)| ≤ e_0 + τe_1 +
(τ²/2)(LE_1+d). So E_1 ≤ e_0+e_1+(LE_1+d)/2, i.e. E_1 ≤ μ < η. Since |E(0)| ≤ e_0 < η, continuity gives |E| ≤ μ on [0,1], and the other
bounds follow with E_1 ≤ μ. ∎

The function `q_steps` applies this with a rounded Taylor polynomial P of degree 80 and η = 2^{-20}. It gives (Q') below and, for every β ∈
[β_-,β_+] and on every step, polynomials for Q and S = rQ' = (s+τ)v' with error bounds. `tables` forms from them, together with the
exponential series for e^{-r}, polynomials G (not the number G of Lemma 10) and g̃ with |BVt - G| ≤ ε_V and |g - g̃| ≤ ε_g.

*The bounds ε_V, ε_g.* Let A, μ be the numbers of Lemma 10, μ_1 = e_1+G the bound for |v'-P'| there, and S̃ = (s+τ)P'. Then |rQ' - S̃| ≤
(s+1)μ_1, |Q rQ' - PS̃| ≤ ε_1 := (A+μ)(s+1)μ_1 + μ max|S̃|, and |(Q-Q³) - (P-P³)| ≤ μ(1+3(A+μ)²). If |e^{-hs} - E| ≤ ε_E, then the series for
E e^{-hτ} up to degree 64, with coefficients rounded one after the other to multiples of 2^{-320} (each rounding error is less than one unit), approximates e^{-r} on
the step with an error ≤ ε_2 := ε_E + 2·65·2^{-320} + (E+ε_E)h^{65}/65!. Products of polynomials are exact, and the reduction to degree 64 and to
coefficients in 2^{-320}Z costs at most ε_R := 65·2^{-320} plus the sum of the absolute values of the omitted coefficients. So ε_V =
5120k ε_1 + 261 ε_2 + ε_R; for g = Q, g̃ = P and ε_g = μ; in (B') ε_g = 27μ + 34(s+1)μ_1 + 7h²(s+1)²μ(1+3(A+μ)²) + ε_R. The upper bound of e^R
which the program uses is 1/(E-ε_E) at r = R; there ε_E < 10^{-80}E.

### 7.3 Linear equations

**Lemma 11.** On one step let y(r) = p(τ) with a polynomial p, σ ≥ 0, and let

    Δ = B((s+τ)p'' + mp') - h²(s+τ)((G-σ)p - Bg̃),        |Δ| ≤ h²n(s+τ)  on [0,1].

Then B( y'' + (m/r)y' - Vt y + g ) = -σy + (G-BVt)y + B(g-g̃) + Δ/(h²(s+τ)). Hence:

(a) if g = g̃ = 0, y ≥ lo > 0, σ > ε_V and n ≤ (σ-ε_V)·lo, then y'' + (m/r)y' ≤ Vt y on the step;

(b) if σ = 0, then |y'' + (m/r)y' - Vt y + g| ≤ (ε_V max|p| + n)/B + ε_g on the step.

*Proof.* B(y''+(m/r)y') = (B/h²)(p'' + mp'/(s+τ)) = (G-σ)p - Bg̃ + Δ/(h²(s+τ)). ∎

The program uses rounded Taylor polynomials of degree 48, and σ = B·2^{-12}4^{-⌊r⌋} (r = left end of the step) for supersolutions. On
consecutive steps p(1), p'(1) are passed on exactly, so all functions are C¹ on [0,R].

**Lemma 12 (continuation to r ≥ R).** Let R ≥ 16, m < R/2, and |Vt| ≤ v_Re^{-(r-R)} for r ≥ R.

(a) l = 0. Let y(R) > 0, θ > 0, y'(R-) ≥ θy(R) and θ(1-1/R) ≥ v_R(1+θ). Then y(r) = y(R)(1+θ(1-e^{-(r-R)})), r ≥ R, satisfies y ≥ y(R),
y'(R+) ≤ y'(R-) and y'' + y'/r ≤ Vt y.

(b) l ≥ 1. Let θ > 0, α = (θ-y'(R))R/(2l), Y = |y(R)| + θ + max(-α,0), y(R) - max(α,0) > 0 and θ(1-m/R) ≥ v_RY. Then y(r) = y(R) +
θ(1-e^{-(r-R)}) - α(1-(R/r)^{2l}), r ≥ R, is a C¹ continuation, y ≥ y(R)-max(α,0) > 0 and y'' + (m/r)y' ≤ Vt y.

(c) Let |g| ≤ g_R(r/R)²e^{-(r-R)} for r ≥ R. Given χ(R), χ'(R), put for r ≥ R: χ = a + be^{-(r-R)}, b = -χ'(R), a = χ(R)-b, if l = 0; χ =
a(R/r)^{2l} + be^{-(r-R)}, b = -(χ'(R)+2lχ(R)/R)/(1-2l/R), a = χ(R)-b, if l ≥ 1. This is a C¹ continuation which satisfies the conditions of
Lemma 5 at infinity. With C_R = |b| + v_R(|a|+|b|) + g_R and ê = -(χ''+(m/r)χ') + Vtχ - g,

    |g|, |ê| ≤ C_R(r/R)²e^{-(r-R)} ≤ C_Re^{-(7/8)(r-R)},
    ∫_R^∞ ê²e^r r^m dr ≤ e^RC_R²R^m/(3/4-m/R),        ∫_R^∞ |χ|(|g|+|ê|) r^m dr ≤ 2(|a|+|b|)C_RR^m/(7/8-m/R).

*Proof.* The function r^{-2l} solves y'' + (m/r)y' = 0, and (e^{-(r-R)})'' + (m/r)(e^{-(r-R)})' = (1-m/r)e^{-(r-R)}. (a) y''+y'/r =
-y(R)θ(1-1/r)e^{-(r-R)} ≤ -y(R)θ(1-1/R)e^{-(r-R)} ≤ -v_Ry(R)(1+θ)e^{-(r-R)} ≤ Vt y; y'(R+) = θy(R).

(b) y'(R+) = θ - 2lα/R = y'(R); |y| ≤ Y; y''+(m/r)y' = -θ(1-m/r)e^{-(r-R)} ≤ -v_RYe^{-(r-R)} ≤ Vt y. (c) The matching conditions are
immediate; ê = -b(1-m/r)e^{-(r-R)} + Vtχ - g for all l; |χ| ≤ |a|+|b|. (r/R)² = (1+(r-R)/R)² ≤ e^{2(r-R)/R} ≤ e^{(r-R)/8}, and r^m ≤
R^me^{m(r-R)/R}. ∎

By (2.6) one may take v_R = (k(R+1)q² + δ_1e^{-R})/(1-δ_1), because (r+1)e^{-(r-R)} ≤ R+1; g_R = q for g = Q; and g_R = q(27+34(R+1)+7R²)
for g = 27Q+34rQ'+7r²(Q-Q³), because 0 < Q-Q³ ≤ Q and 1, (r+1)/(R+1) ≤ (r/R)² for r ≥ R.

### 7.4 What exactly the program proves

**Proposition 13 (certified by `verify_sp2_second.py`).** Let M0, β_± and R = 24 be as above.

(Q') u_{β_-} > 0 on [0,459/8], H_{β_-}(459/8) < 0; u_{β_+}(475/8) < 0; for all β ∈ [β_-,β_+]: u_β > 0 on [0,24], u_β'(24) < 0, u_β(24) < 1,
24u_β(24)² ≤ 1/2. (So Lemmas 1, 2 apply.)

For δ = δ_1 and Q = u_{β*}:

(A') l = 0, Vt_1, g = Q, r_0 = 5/4;   (B') l = 0, Vt_2, g = 27Q+34rQ'+7r²(Q-Q³) = 20(Q_1+(7/20)Q_2), r_0 = 17/8;   (C') l = 1, Vt_1, g = Q,
r_0 = 2: there are

* a C¹, piecewise C² function y_1 > 0 on [0,r_0], y_1(0) = 1, y_1'(0) = 0, and a continuous, piecewise C² function y_2 > 0 on [r_0,∞), y_2(r_0) = 1/64, y_2'(r_0) =
  1, which satisfy (4.1) and the jump condition of Lemma 4;
* a function χ as in Lemma 5 with defect ê; for φ = r^lχ, f = r^lg, e = r^lê one has ⟨φ,f+e⟩ ≤ -κ_0 < 0 and ∫_0^∞ e²e^r r dr ≤ κ_0/1024.

(D') l = 1, Vt_2 and (E') l = 2, Vt_1: there is a C¹, piecewise C² function y > 0 on [0,∞), y(0) = 1, y'(0) = 0, which satisfies (4.1).

*Second proof of Theorem 1.* (Q') identifies Q. Let l, V, f be as in (A'), (B') or (C') and w ∈ E_l, ⟨f,w⟩ = 0. By Lemma 4 with y_1, y_2,
(P) of Lemma 6 holds; (S) holds by Lemma 5; κ = -⟨f+e,φ⟩ ≥ κ_0 > 0. So by (4.4) q_l(w) ≥ -(1/κ)(κ_0/1024)∫w²e^{-r} r dr ≥ -(1/1024)∫w²e^{-r}
r dr, and by (7.1) h_l(w) ≥ (1/20)N_l(w). In (D'), (E') q_l ≥ 0 on E_l by Lemma 4, so h_l ≥ (1/20)N_l on E_l; by (3.3) q_{l'} ≥ q_l ≥ 0, and
so h_{l'} ≥ (1/20)N_{l'}, for l' ≥ l. Now sum over the sectors: by (3.1), H_i(ε) - (1/20)N(ε) = 2π(h_0-N_0/20)(a_0) +
πΣ_{l≥1}[(h_l-N_l/20)(a_l) + (h_l-N_l/20)(b_l)] ≥ 0. ∎

(The factor 20 in g of (B') only serves to have integer coefficients; ⟨φ,f⟩ is multiplied by 400.)

How the statements are checked: `supersolution` checks Lemma 11(a) on each step; `verify_problem` checks the hypotheses of Lemma 12(a),(b)
with θ = 2v_R (l = 0) and θ = 2v_R(|y(R)|+R|y'(R)|) (l ≥ 1); Lemma 12 applies because R = 24 ≥ 16 and m ≤ 5 < R/2; `particular` computes χ, its defect by Lemma 11(b), and bounds for ∫_0^R r^mgχ,
∫_0^R r^m|êχ| and ∫_0^R r^mê²e^r (with e^r ≤ 3^⌈r⌉); χ(0) is an arbitrary rational number, chosen such that b in Lemma 12(c) is small.
Everything is exact rational arithmetic.

### 7.5 Table 2: certified values (from `out_sp2_second.txt`)

| | y_1(r_0), min over [0,r_0] | y_2 or y at 24 | condition at 24 | ⟨φ,f⟩ | ∫e²e^r r dr ≤ | κ_0/1024 |
|---|---|---|---|---|---|---|
| (A') | 1.542863e-2, ≥ 1.205334e-2 | 0.9627237 | y_2' = 4.833830e-3 ≥ θy_2, θ = 4.055608e-12 | [-0.426622936, -0.426622932] | 7.752100e-10 | 4.166239e-4 |
| (B') | 5.888358e-2, ≥ 5.516307e-2 | 4.871873 | y_2' = 8.243565e-2 ≥ θy_2, θ = 4.055608e-12 | [-176.517340, -176.517238] (= 400 · (-0.441293)) | 1.573775e-2 | 1.723801e-1 |
| (C') | 2.314544e-2, ≥ 2.135815e-2 | 0.8435107 | y_2 ≥ 0.8435107 on [24,∞) | -2.42394232 (8 decimals) | 4.263923e-7 | 2.367131e-3 |
| (D') | - | 0.2535040 | y ≥ 0.2510542 on [24,∞) | - | - | - |
| (E') | - | 0.1382792 | y ≥ 0.1382645 on [24,∞) | - | - | - |

(The program prints truncated decimals of exact rational numbers, so a printed bound can be wrong by less than one unit of its last digit;
the comparisons are made with the exact numbers.)


## 8. Uniqueness of the ground state

The uniqueness of the positive radial decaying solution is a classical theorem (Kwong [Kw], for all dimensions and all subcritical powers).
**A reader who accepts this theorem can quote it and skip this section; the program `verify_unique.py` is then not needed.** For the
equation considered here the program gives a direct proof, so that this document does not depend on [Kw].

For λ ∈ [0,1/2] let w = w_λ be the solution of

    w'' + w'/s - λw + w³ = 0,     w(0) = 1, w'(0) = 0,                                                         (8.1)

z = z_λ = ∂w_λ/∂λ, i.e. z'' + z'/s = (λ-3w²)z + w, z(0) = z'(0) = 0, and h = h_λ = w'²/2 - λw²/2 + w⁴/4. (By the integral equation of
Section 2 with λ in place of 1, w_λ(s) and w_λ'(s) are continuously differentiable functions of λ, and z_λ solves the linearised equation.)

**Certified by `verify_unique.py`:**

(a) w_λ(4) < 0 for all λ ∈ [0,1/20];

(b) w_λ(4)² < λ/3, z_λ(4) > 0, z_λ'(4) > 0 for all λ ∈ [1/20,1/4];

(c) h_λ(4) < 0 for all λ ∈ [1/4,1/2].

**Lemma 14.** There is at most one β > 0 such that u_β > 0 on [0,∞) and u_β(r) → 0 as r → ∞.

*Proof.* Let u = u_β be such a solution. By (2.4) H > 0 on [0,∞).

*u' < 0 on (0,∞).* Since H(0) = β²(β²-2)/4 > 0, β² > 2 and u''(0) = (β-β³)/2 < 0, so u' < 0 on some interval (0,r_1). If r_1 is the first
zero of u' in (0,∞), then u''(r_1) ≥ 0; but H(r_1) = u²(u²-2)/4 > 0 gives u(r_1)² > 2 and u''(r_1) = u-u³ < 0, a contradiction.

*Scaling.* Put λ = β^{-2} ∈ (0,1/2) and w(s) = u(s/β)/β. Then w solves (8.1), w > 0, w' < 0 on (0,∞), w → 0, and h = β^{-4}H > 0. So λ ∉
[0,1/20] by (a) and λ ∉ [1/4,1/2] by (c). Hence λ ∈ (1/20,1/4).

*Two solutions.* Suppose that there are two such solutions, with parameters λ < μ in (1/20,1/4), and let D = w_λ - w_μ. By (b), D(4) =
-∫_λ^μ z_ν(4)dν < 0 and D'(4) = -∫_λ^μ z_ν'(4)dν < 0. Let [4,s_1) be the maximal interval on which D < 0. On it 0 < w_λ < w_μ ≤ w_μ(4) <
(μ/3)^{1/2}, because w_μ decreases. The function t ↦ μt - t³ is increasing on [0,(μ/3)^{1/2}], so

    (sD')'/s = (λw_λ - w_λ³) - (μw_μ - w_μ³) ≤ (μw_λ - w_λ³) - (μw_μ - w_μ³) < 0.

So sD'(s) ≤ 4D'(4) < 0 on [4,s_1); D decreases there, s_1 = ∞, and D(s) ≤ D(4) < 0 for all s ≥ 4. This contradicts w_λ, w_μ → 0. ∎

*The program.* [0,1/2] is covered by 327 closed intervals Λ of lengths ≤ 1/160 (8 + 256 + 63 in (a), (b), (c)). For each Λ, (w,w',z,z')(4)
is enclosed for all λ ∈ Λ by the method of Section 6 (Lemma 8 with 0 ≤ λ ≤ 1 and, for z, m = 1, Ṽ = λ-3w², g = -w; degree 26, 100 bits, h =
ϱ/4), and (w,w')(4) for the midpoint λ_0. By the mean value theorem w_λ(4) ∈ w_{λ_0}(4) + (Λ-λ_0)z_Λ(4), and similarly for w'(4) and for
h(4) with ∂_λh = w'z' - w²/2 - λwz + w³z. Then (a), (b) or (c) is checked for the resulting balls. The printed margins are lower bounds,
over all intervals, for -w(4) in (a), for min(λ/3-w(4)², z(4), z'(4)) in (b), and for -h(4) in (c); rounded down: 0.0197, 0.0160, 0.000246.


## 9. Comparisons, what is not claimed, how to reproduce

Nothing in this section is used in the proof.

**The two programs.** They use different arithmetic (Arb balls; Python integers), different error bounds for Q (Cauchy estimates on complex
discs; a-posteriori defect bounds), and different arguments for the linear problems (exact solutions and zero counting; supersolutions and
an approximate φ). For a direct comparison the first program was also run with δ = δ_1 = 261/5120 (`tests/crosscheck.py`,
`tests/out_crosscheck.txt`):

| | first program, δ = 261/5120 | second program |
|---|---|---|
| (A) ⟨φ,f⟩ | -0.42662293 ± 8.62e-9 | [-0.426622936, -0.426622932] |
| (B) ⟨φ,f⟩ | -0.44129 ± 5.43e-6 | [-176.517340, -176.517238]/400 = [-0.4412934, -0.4412930] |
| (C) ⟨φ,f⟩ | -2.423942 ± 8.31e-7 | -2.42394232 |

**Published values for δ = 0** (in the normalisation ∫...r dr). [FMR] and [YRZ] are floating-point computations; [Ano] uses ball arithmetic. (For
d = 2 the paper [Ano] prints only -0.6534 and 0.16328; the values quoted here are those of the file `validity/expected/verify_d2.txt` of the
deposit.)

| quantity | here (Table 1) | [FMR] | [YRZ] | [Ano] |
|---|---|---|---|---|
| (L_1^{-1}Q,Q), l = 0 | -0.65343426 ± 6.75e-9 | -0.65 | -0.65343 | -0.6534343 ± 4.08e-8 |
| (L_2^{-1}f,f), f = Q_1+0.35Q_2: J_1+0.7J_3+0.1225J_2 | -0.55798 ± 5.60e-6 | -0.568 (from 0.9969, -4.4095, 12.4211) | -0.5580 (from 1.0058, -4.4705, 12.7804) | -0.5580 (from 1.00576, -4.4705, 12.780) |
| (L_1^{-1}rQ,rQ), l = 1 | -3.079755 ± 7.82e-7 | -3.1 | | -3.079755 ± 4.25e-7 |
| lim rW', L_1, l = 0 | -0.350425880866 ± 4.07e-13 | | | -0.3504258809 ± 3.45e-11 |
| lim W, L_1, l = 1 | -0.223342515751 ± 1.59e-13 | | | -0.2233425158 ± 4.92e-11 |
| lim W, L_1, l = 2 | 0.163282196512 ± 8.85e-14 | | | 0.1632821965 ± 1.20e-11 |
| lim rW', L_2, l = 0 | -1.02079621222 ± 2.02e-12 | | | -1.020796212 ± 2.18e-10 |
| lim W, L_2, l = 1 | 0.290943260991 ± 1.97e-13 | | | 0.2909432610 ± 8.81e-12 |

(Here J_1 = (L_2^{-1}Q_1,Q_1), J_2 = (L_2^{-1}Q_2,Q_2), J_3 = (L_2^{-1}Q_1,Q_2).)

**Comparison with [Per].** The operator there is (1-δ)(-Δ) + V - δe^{-r} with δ = 0.000999..., and the weights are divided by Q(0); so ⟨φ,f⟩
here is (1-δ)Q(0)² times the corresponding number there. The first program was run with exactly this δ (`tests/compare_deposits.py`,
`tests/out_compare_deposits.txt`). The values of [Per] follow from the file `results/cases/pos_d2.txt` of the deposit.

| ⟨φ,f⟩ for the δ of [Per] | first program | from the values printed in [Per] |
|---|---|---|
| (A) | -0.65037075 ± 7.57e-9 | -0.6503708 ± 9.38e-8 |
| (B) | -0.55569 ± 5.78e-6 | -0.555686 ± 6.79e-7 |
| (C) | -3.06602 ± 1.03e-6 | -3.066020 ± 6.18e-7 |

**Negative controls** (`tests/negative.py`, `tests/out_negative.txt`). With wrong data the programs do not pass: M0±1 instead of M0; δ =
1/10 and 3/20; f = Q_1 instead of Q_1+(7/20)Q_2 in (B); V_1 instead of V_2 in (D); a point r_0 beyond the zero of W in (A'), (B'), or too
far to the left in (A'); wrong λ-intervals in Section 8. The script `tests/check_tables.py` checks that every enclosure "x ± y" in the tables of this text
occurs in the outputs (except the values quoted from [Ano]).

**What is not claimed.**

* Only d = 2 is treated.
* The constant 1/20 is not claimed to be optimal.
* Novelty for d = 2 is not claimed (Section 0).
* The deposits [Ano] and [Per] were not checked here; only their statements and printed values are quoted.

**How to reproduce** (used here: Python 3.12.3, python-flint 0.9.0; the second program needs no package). Each program prints PASS in its
last line and has the exit status 0 only in this case. The standard output does not depend on the running time, so it can be compared with
the files `out_*.txt`.

    python verify_sp2.py           # 17 s
    python verify_sp2_second.py    #  8 s
    python verify_unique.py        # 33 s,  not needed if [Kw] is quoted


## 10. For the auditor: where to look, trust base

### 10.1 Five places which deserve the most careful check

1. **Is the right problem certified?** A correct certificate for a wrong potential, a wrong right side or a wrong sector proves nothing.
   Compare (0.1), (1.1), (3.1)-(3.3) and the table in Proposition 7 with the statement in [FMR], and with the programs: `PROBLEMS`, `source`
   and the recurrences in `sweep` (first program); `PROBLEMS`, `tables` and `linear_step` (second program). In both, k = 3 belongs to L_1
   and k = 1 to L_2. All sectors l are covered by l = 0, 1, 2 only because of (3.3).

2. **The sector l = 0 in dimension 2 (Lemmas 3-6).** The elements of E_0, and also φ, need not tend to 0 at infinity and need not be in L².
   Check the logarithmic cut-off (Lemma 3(b)), the boundary terms at 0, at r_0 and at infinity (Lemma 4), the identity B_0(φ,w) = ⟨f,w⟩ for
   *all* w ∈ E_0 (Lemma 5), and that the choice c = -X_∞/W_∞ in Section 6.4 gives exactly the hypotheses of Lemma 5.

3. **Is the computed function the ground state (Lemmas 1, 2, Section 8)?** The exact value Q(0) is not known, so every enclosure has to hold
   for all β in [β_-,β_+]. In the first program the starting value is a ball which covers this interval (`ground_state`, `sweep`); in the
   second program the interval is the initial error e_0 (`q_steps` with `width` = 1). Existence is Lemma 1, the decay for r ≥ 24 is Lemma 2,
   uniqueness is Section 8 or [Kw].

4. **The error bounds of the first program (Lemmas 8, 9).** `disc_bounds_Q`, `Step` and `sweep`: the bounds on complex discs with the
   factors κ^m, the remainders of the truncated series, and the rule which counts the zeros of W in a step. `tail`: the constants η, η_1, γ,
   γ_1, γ_m for the half line r ≥ 24.

5. **The error bounds of the second program (Lemmas 10-12).** `q_steps`, `tables`, `linear_step`, `supersolution`, `particular`: every error
   bound has to be rounded up, while the integer operations // and >> round down. `verify_problem`: the continuation to r ≥ 24. In the text:
   how the surplus 1/1024 pays for the defect e, see (4.4) and (7.1).

### 10.2 Trust base

The analysis in Sections 1-4, and Section 8 or [Kw], is common to both proofs; the first proof uses in addition Sections 5 and 6, the second
Section 7. Besides it, one has to trust the hardware, the operating system, the Python
interpreter, and the following functions.

* *`verify_sp2.py` and `verify_unique.py`*: python-flint 0.9.0 (with FLINT 3.6.0). For the type `arb`: the conversion of integers and of
  `fmpq`; the constructor `arb(m, r)`; +, -, *, / (also the change of sign, and operations between a ball and an integer or an
  `fmpq`) and powers with a non-negative integer exponent; `exp`; `union`; `upper`, `lower`, `abs_upper`, `abs_lower`; `contains`, which must
  be False only if the number is not in the ball; the comparisons <, <=, >, >= (also with integers and `fmpq`), which must be True only if the
  relation holds for all points of the balls. For the type `fmpq`: exact arithmetic (also with integers), comparison, equality and hash value
  (the functions g are keys of dictionaries), absolute value, numerator, denominator and their integer quotient. The attribute `ctx.prec` sets the
  precision. The function `str` is used for printing only (Table 1 depends on it, the checks do not).
* *`verify_sp2_second.py`*: Python integers (+, -, *, //, %, **, <<, >>, `abs`, `sum`, `min`, `max`, comparisons) and `fractions.Fraction`
  (exact arithmetic, `int`, comparisons). No other library is used; `sys` and `time` serve for the exit status and the running time.

Theorem 1 needs only one of the two programs. With `verify_sp2_second.py` and with Kwong's theorem in place of Section 8, the computational
part of the proof rests on the Python interpreter and its standard module `fractions` alone.


## References

* [Ano] Anonymous, *The Merle–Raphaël spectral property for mass-critical NLS holds exactly in dimensions d ≤ 10*, version 0.1.0-candidate,
  23 December 2026, doi:10.5281/zenodo.25575538. Not refereed.
* [FMR] G. Fibich, F. Merle, P. Raphaël, *Proof of a spectral property related to the singularity formation for the L² critical nonlinear
  Schrödinger equation*, Physica D 220 (2006), 1-13.
* [Jo] F. Johansson, *Arb: efficient arbitrary-precision midpoint-radius interval arithmetic*, IEEE Trans. Comput. 66 (2017), 1281-1292.
* [Kw] M. K. Kwong, *Uniqueness of positive solutions of Δu - u + u^p = 0 in R^n*, Arch. Rational Mech. Anal. 105 (1989), 243-266.
* [Per] M. Perreault, *The radial Merle–Raphaël Spectral Property holds exactly up to dimension 12*, version 1.0.1, 25 December 2026,
  doi:10.5281/zenodo.25619397 (all versions: doi:10.5281/zenodo.25619369). Not refereed.
* [YRZ] K. Yang, S. Roudenko, Y. Zhao, *Blow-up dynamics and spectral property in the L²-critical nonlinear Schrödinger equation in high
  dimensions*, Nonlinearity 31 (2018), 4354-4392; arXiv:1712.07647.
