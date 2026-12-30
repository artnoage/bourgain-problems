*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is the first version of `RESULT-EVERY-DENSITY.md`; the two wrong references F1 and F2 are corrected in the published version. The programs are in `checks/every-density-audit-b`. sha256 of the original report: 1392d03d7e33f64e9a443de18ae7a45514f1365e61bd14f7c353e40aa9cf7e25.*

# AUDIT B of `RESULT-EVERY-DENSITY.md` (P308: `γ_W(E) >= c W^{-150}` for every bounded density)

Auditor: an AI agent, 30 December 2026. This is a machine reading. No human and no proof assistant has checked it.

**Object.** The first version of `RESULT-EVERY-DENSITY.md`, 90794 bytes, sha256 `9471571a3903dbf95d2185b8fdc64d729eceb03641e1a17510d15b46f7c2f804` (checked at the start and at the end).

**Scope.** Section 1, Section 6, Section 8, Section 9, Section 10, the order of the constants in Section 0, and the interface to Sections 2-5 and 7, which belong to audit A.

**How I worked.** Six complete readings of the whole text and one more of my part. In each of them the statements were derived again. The first was done before any older text was opened; the last three after a reset of my context, so without memory of the earlier derivations. Then own numerical tests, and the source of the external theorem in 9.6.

---

## 1. Verdict

**My part as a whole: VALID.**

I found no mathematical error, no gap and no wrong constant, neither in a statement nor in a proof of my part. Two cross references in the "Source" paragraphs are wrong (F1, F2 in Section 2 below); they have no influence on any proof.

*Condition.* Theorem 6.3, and with it Theorems 9.1 and 1, use Lemmas 2.1-2.3, 3.4, 4.1, formulas (4.2)-(4.8), Proposition 5.3 and Proposition 7.4. I also derived these in my readings and found no error, but the formal verdict on them belongs to audit A. Theorem 2 (Section 10) does not depend on audit A.

| Statement | Verdict | What the constants depend on |
|---|---|---|
| Section 0: deduction of Theorems 1, 2; order of the constants | VALID | see Section 3(d) |
| (1.1)-(1.6) | VALID | no constants |
| Lemma 1.1 (closing a port) | VALID | no constants |
| (1.7), (1.8), bound `2H_0/N` for `μ` | VALID | absolute numbers only |
| 6.1, (6.1): `h = h_Φ`, `h` bounded by `π` | VALID | no constants (`H_0 = π`) |
| 6.2, (6.2), (6.3), and (F1) for `F''` | VALID | `F'', c_Φ, ω` depend on `F` only |
| Lemma 6.1 | VALID | `C = C(c_E)`; needs `2ε <= 1`, `10s_0 <= ε` |
| 6.4: measure of `𝒮(j)` at least `s_0`, (6.4), (6.5) | VALID | `L_0(ν,C_3,c_E,c_Φ,ω)`; `C(L), p` depend on `L, D_1, ν, σ, c_N, c_0`; `H_μ = 4π/c_Φ` |
| Lemma 6.2 | VALID | `L_0(ν,C_2,C_3,c_E)` |
| Theorem 6.3 (cell inequality) | VALID | `θ_L, L_0`: only `ν,C_2,C_3,c_E,c_Φ,ω` |
| 7.5: (C1), (C2) as delivered to Section 8 | VALID | the good cell depends on `ρ, E` |
| 8.1 (mixture) | VALID | `p` |
| Lemma 8.1 (observation) | VALID | `l_0` absolute |
| Corollary, (8.1) | VALID | `l = l(η_1,p,L)`, `K_0 = K_0(ρ,E,l,good cell)`; not on `W, N, z` |
| (8.2) | VALID | no constants |
| Lemma 8.2 | VALID | `C = 4^8/3`, absolute |
| Lemma 8.3 | VALID | `C_5 = 256·560^2 K_0^4 l^2/σ^2` |
| 8.5, (8.3) | VALID | `C_6 = C_6(l,L)` |
| 8.6, (8.4)-(8.6) | VALID | `C_7 = C_7(C_6,H_μ)`; `C` in (8.6): `C_5, C_7` |
| Proposition 8.4 | VALID | `W_0 = 9l`; `C_8(ρ,E,good cell,l,K_0)` |
| 9.1 | VALID | - |
| Lemma 9.2, (9.1) | VALID | `D_0` |
| 9.3: (9.2), (9.3) | VALID | `W_1(D_0,C_8)` |
| 9.4: (9.4), (9.5) | VALID | `W_1(D_0,C_8)` |
| 9.5 | VALID | - |
| 9.6 (small widths, quoted theorem) | VALID | quotation correct and applicable |
| Theorem 9.1 | VALID | `c = c(ρ,E)` |
| Theorem 10.1 = Theorem 2 | VALID | no constants |
| Theorem 1, as far as my part is concerned | VALID | `c = c(ρ,E)` |

---

## 2. Findings

**Mathematical findings: none.**

**F1. Section 9, first paragraph ("Source").** *Text:* "The removal of the hard ports is (9.3) of [PR]". *Wrong:* `RESULT.md` (the earlier note) has no formula (9.3); its 9.3 is the paragraph "What is not settled". The error comes from a global renumbering 6 -> 9: a preliminary version of the text, Section 6, has the correct "(6.3) of [PR]". *Serious?* No, cosmetic. *Corrected text:* "The removal of the hard ports is 6.4, (6.3) of [PR];".

**F2. Section 8, first paragraph ("Source").** *Text:* "The path cost and the mixture of good cells with the original law have counterparts in Section 8 of [OAI]". *Wrong:* only the path cost is there (8.2, 8.3). The realization of rare cells inside the i.i.d. law is Section 7.1 of [OAI]. *Serious?* No, cosmetic. *Corrected text:* "The path cost has a counterpart in Sections 8.2, 8.3 of [OAI] (Propositions 8.2, 8.3), the mixture of good cells with the original law in Section 7.1 of [OAI] (Proposition 7.1, Lemma 7.2);".

All other references in the "Source" paragraphs of my part were looked up; they are right.

**Optional additions for the reader** (the text is correct without them; I had to supply these lines myself):

- O1. Corollary to Lemma 8.1, number of candidate roots: "The square `|x_1-o_1|, |x_2-o_2| <= m/2` contains at least `(m/ℓ_T-1)(m/(2ℓ_T)-1) >= (3/16)m^2/ℓ_T^2` of them if `m >= 4ℓ_T`."
- O2. Same proof, finitely many patterns: "If a tile or the seam meets the box from both sides, then `W <= 6l+1+2ℓ_T`, and there are again only finitely many cases."
- O3. Proof of Lemma 8.2: "The number `B` of the indices `b` satisfies `0 < W-(B-1)l <= l`; so a cyclic index distance `>= 9` means a distance `>= 8l` of the points also across the seam, and the boxes have a distance `>= 2l`."
- O4. Lemma 8.3: a site is in at most `7·7` boxes `z+B_{3l}`; the `7·8` of the text is a safe bound.

---

## 3. Special questions

**(a) Section 6.**

- *Bounded transform on an arbitrary set.* `Im G_1 in (0,π/2)`, so `𝗐 = e^{G_1}` is in the open first quadrant and `h = π(𝗐-1)/(𝗐+1)` is bounded by `π`. Fatou gives `h*`. On `F`, `Im h* = π/cosh R`; off `F`, `h*` is real. `h` and `h_Φ` are analytic, have the same imaginary part (the Poisson integral of `Im h*`) and vanish at `i∞`; so `h = h_Φ`, with `0 <= Φ <= 1`. Nothing about `F` is used except measurability, boundedness and `|F| > 0`.
- *Lebesgue points.* `c° = v⁰_0(ν,u_L)` changes with `L`. This is why uniformity (Egorov) is needed, and it is there: `ω` belongs to `F''`, not to a point.
- *Average over `s`.* `s` is an auxiliary variable, drawn together with the tile. For all `j` the admissible set `𝒮(j)` has measure `>= s_0`, so the law of `s` has a density `<= 1/s_0`.
- *Second-order terms in Lemma 6.2.* All powers of `ε` were recomputed: `X_s-X_0 = O(ε^{1/2-2κ})`, `t_s-t_0 = O(ε^{1/2-5κ})|r| = O(ε^{3/8})|r|`. In Section 5 I give exact identities without any expansion, which confirm this.
- *Maximal function.* It is needed because `Im ξ_s` can be arbitrarily small and varies with `s`; Lemma 6.1 allows any measurable height `y(s)`. The `L^2` maximal theorem is applied on an interval of length `20s_0`, comparable with the window of `s`. Correct. A second proof with the Carleson embedding theorem is in Section 5.
- *The weight.* Lemma 1.1 needs `Σ_j|S_ja|^2(f_j-f_a)^2|μ|`. By (2.1) `|S_ja|^2 = 4|t_j|^2`. Theorem 6.3 is proved for `|t_j|^2` for each source `j`, with the same `μ`, the same `c°_s`, the same `σ` and the same `N_s`. So it is exactly the weight of the closing inequality.
- *Small response.* On the bad set `𝓑` (probability `L^Cε^κ`, exponentially small in `L`) `|t|^2` is controlled by `Σ|u_x|^2` and by one-site averages. The lower bound of `E|t|^2` is only quasi-polynomially small, `exp(-C(log L)^2)|r|^2`. The choice `A = A_1(log L)^2`, `A_1 = 2C_pA_0^2+1`, makes both error terms smaller than `L^{-1}E|t|^2`. Correct.

**(b) Domination.** There is no domination factor in the strip at all. (6.4) says `ρ^{⊗Q} >= p∫q_s⊗𝔭(s,·)ds`, and 8.1 uses it as an exact decomposition of the i.i.d. law into a mixture with independent coins. So no Radon-Nikodym factor is multiplied over many cells. Return to the original law: in the system `𝒜 = ∅` the potential is exactly `V`; one averages over the coins, for which (8.6) holds with a constant that does not depend on them.

**(c) Section 8.**

- *Random order.* If `o` is uniform in `𝒜_k`, then `𝒜_k\{o}` has the law of `𝒜_{k-1}`, and `E[M_o] = (1/k)E Σ_{o in 𝒜_k}M_o <= (2/k)e_k`. Correct.
- *Conditional expectations.* The pair `(𝒜_k,o)` is independent of the potentials. Given everything outside the tile, `(s_o,V|_{o+Q*})` has the law `𝒫`; `V_o` enters neither `S`, nor `μ_o`, nor `φ`.
- *Independence of the tiles.* The tiles are disjoint, also across the seam.
- *The variable `s_o`.* I compared Section 8 with Section 5 of a preliminary version of the text sentence by sentence. The only mathematical change is the insertion of `s_o`, and it is present at every place where it is needed: `v_o = c°_{s_o}`, `kap`, `φ`, `φ^o`, `μ_o`, `N_{s_o}`.
- *The cut-off.* `φ` depends on the coins, on the `s_o`, and on `v` off `O`, but not on the `V_o`. So the data are the same before and after a closing. `φ` does depend on the tile that is being closed; this is repaired by `φ^o`, at the price `C_6/N`.
- *Ends of the strip.* Only tiles inside `[1,N-1]×Z_W` get a port, only boxes `z+B_{3l+1} ⊂ Λ` are tested, and `φ` is constant near the ends. Correct.
- *`W` close to the side of the cell.* Section 8 assumes `W >= 9l`, and `l` is much larger than `ℓ_T`. All smaller widths are treated in 9.6.

**(d) Order of the constants.** `(ρ,E) -> c_0, F -> h, Φ, F'', ω, c_Φ -> q, a, C_j, ν, C_3, c_E` (and `C_1 = 5`, `C_2 = 6`) `-> A_0, C_p, A_1, L_0 -> L` (with `θ_L <= 1/64`) `-> ε, σ, s_0`, design, `𝒫`, `p`, `H_μ -> η_1 = 32^{-510} -> l -> K_0 -> W_0 = 9l, C_5,...,C_8 -> W_1 -> c`. Every quantity depends only on earlier ones. The two dangerous places are correct: `ω` does not depend on `L`, and `K_0` does not depend on `W, N, z` (finitely many patterns). The number of cells `n <= NW` enters only through the factor `n^{1/4}` in (8.6). `N = ⌈W^{150}⌉` is chosen last.

**(e) Section 9.** `γ_W` is the smallest non-negative exponent, because `γ_{2W+1-k} = -γ_k`. The bound is a lower bound of the `W`-th singular value: `σ_W(A_n) >= σ_W(a) = 1/||G(1,n)||`. The gluing gives an upper bound of `E log||G(1,n)||`, which is the right direction. The hard ports at the ends are removed by (9.2). The finite moment is used only for the existence of the exponents and for hypothesis (A) in 9.6. Exponent: Chebyshev needs `98 + 5/4 - (3/4)α < 0`; `α = 150` gives `W^{-13.25}`. The theorem of Goldsheid and Margulis is quoted correctly and applies to every law with at least two points in its support and a finite moment, to every `W >= 3` and every real `E`; see 4.4.

**(f) Theorem 2.** The counting is correct: one factor for each *different* site; at least one different site for each different first coordinate; expected number of steps with exactly `m` visited first coordinates equal to `2m`. In the boundary case `dist = 4` equality `|v-E| = 4` holds for at most two `v`, a null set for a density, so `ζ < 1`, and the Neumann series converges almost surely on each finite piece.

---

## 4. Line-by-line record

### 4.1 Section 1

- (1.1): `Im<h,x> = Im<Dx,x> = -Im<x,Dx> = <x,(-Im D)x>`. (1.2), (1.3) follow. (1.4) is block inversion with `v-ζ = <w,Dw>`; (1.5) uses `Im ζ <= |v-ζ|`; `(D^{-1})_ss = det D_(s)/det D` covers the case of a singular `D_(s)`.
- 1.2: `S*S = 1 + 2iY^T(G-G*)Y + 4Y^TG*YY^TGY = 1`. Several ports at one site are allowed. (1.6): the determinant has the leading monomial `Πv_x`.
- Lemma 1.1: `σG(e,e) = -1/(X+i)`, `b = (X-i)/(X+i)`, `1+σ(t+i)G(e,e) = -(t-i)(1-zb)/(2i)`, `w = (X+i)(t+i)/(2i(t-X))`. By unitarity `Σ_{k≠a}conj(S_jk)S_ak = -b conj(S_ja)`, so the cross term is `-2bV_a-2R`. With `m|w|^2 = 1+2Re(bw)`: `Q_{S(t)}-Q_S = -(M_a-V_a)-2Re(wR)`, `|R| <= V_a <= M_a`. The mean is at most `2|μ|V_a`, slightly better than stated. The case `Im X = 0`: `m = 1-|b|^2 = 0`, nothing couples to `a`.
- (1.8): partial fractions and `y = c+σt`. For `|X-i| >= 1/2` the bound is `10H_0/(2πN)`, for `|X-i| < 1/2` it is `5H_0/(2πN)`; both are below `2H_0/N`.

### 4.2 Section 6

- 6.1, 6.2: see 3(a). (F1) follows from the first summand of `m_r`, the lower bound of `N_s` from the second.
- Lemma 6.1: far part `<= 2y||𝖿||_∞/(πε) <= 4ε^{1/2}`; averages with `5s_0 <= a <= ε`: `<= 2ω(2a)`; averages with `a < 5s_0`: maximal function of `𝖿1_𝖨`, `|𝖨| = 20s_0`, `∫_𝖨𝖬_0 <= C(20s_0)^{1/2}(2π·20s_0ω(10s_0))^{1/2} = C's_0ω^{1/2}`. Change of variables with `|x'| >= c_E/2`; the image is in `𝖨`.
- 6.4: `s -> v⁰_x(s)+j_x` has the derivative `1/((1+s)^2ψ_x)`; so the exceptional `s` have the measure `Cω(Cs_0)s_0`. `{N_s < c_N}` has a measure `<= (2/(πc_Φ))s_0θ_1(L)`. (6.4) holds with `p = min(1/2, c_0^{|Q|}πc_Nσ/(2s_0C(L)))`. The remainder `(ρ^{⊗Q}-p∫q_s𝔭ds)/(1-p)` is a probability density.
- Lemma 6.2: `||G_0|| <= ε^{-2κ}` by (4.5), `||G_s|| <= 2ε^{-2κ}`; `(G_sp)_x = -ψ_x+O(ε^{1-2κ})` on `𝖭`; `dξ_s/ds = -Σδ'_x(s)(G_sp)_x^2 = c°-E+O(ε^{1-2κ})` by (D3) at the root; `|X_0| <= ε^{-3κ/2}`, `|ξ_s-c°_s| <= ε^{2-2κ}`; `|t_s-t_0| <= C(ε^{1/2-2κ}+ε^{1/2-2κ}ε^{-3κ})|r|`. `Θ` and `r` do not depend on `s`.
- Theorem 6.3:
  - The final shape is determined by the exterior and by `v_{Q\V}`, not by `s`, `c_0` or `v_𝖭`. So the conditioning leaves the law of the remaining variables unchanged (Lemma 3.4).
  - (6.6): Proposition 5.3(i) with `A = A_0log L`.
  - `P_V(𝓑) <= 8L·(64L/S)·CL^{D_1}` with `S = ε^{-κ}` (Lemma 2.2).
  - (6.7): `u = u_0φ_v-(A°_v)^{-1}B^Tu_Z`, `|u_0| <= 1/ε`, `|φ_v| <= L^Cε` on `Z_1`; then (2.5) in both forms, and Proposition 5.3(ii) with `A = A_1(log L)^2 <= L^{1/4}`.
  - (6.8): `4E_s|μ_s|E_s|t_s|^2+6H_με^{1/2}|r|^2`.
  - The claim: `|X-i| >= 1/2`: factor 5; `|X-i| < 1/2`: Cauchy on discs of radius 1/4 (factor 4) and Harnack for `|X'-i| <= 3/4` (factor 7), together 28.
  - `|Re ξ_s-c°| <= ε^{3/2}+4s_0 = 5s_0` and `|Re ξ'_s| >= c_E-ε^{1/2} >= c_E/2`, so Lemma 6.1 applies.
  - Sum: `θ_L = Cθ_1(L)+(1+H_μ)L^{-1}`.

### 4.3 Section 8

- 8.1: exact mixture; given the coins and the `s_o`, `V|_{o+Q*}` has the density `𝔭(s_o,·)` up to normalization, and `V_o` has the density `q_{s_o}`.
- Lemma 8.1: (a) `r_i+1 = r_{i+1}-m`, `(6l+3)^2 >= exp(J/(100m^2))`, `J/m^2 >= cl^{1/4}`, false for large `l`. (b) the ball count is `2(m+2)^2+2(m+2)+1 <= 25m^2` for `m >= 1`; points of `Z'` have disjoint sets of neighbours, so the `|Z'|` equations are independent; `n(r+1)-n(r) <= d/(50m^2) < d/(25m^2) <= |Z'|`; so `dim 𝓛 < n(r)`. (c) a smooth image of a lower-dimensional space is a null set; finitely many triples. The equation at a point `y in Z' ∩ O` is no problem, since `u_y = 0`.
- Corollary: O1, O2. `(4l+1)^2(1-p)^{m^2/(8ℓ_T^2)} -> 0` since `m^2 >= l^{1/2}`.
- (8.2): a bond of cost 0 has `h(x) = h(y)`, a bond of cost 1 has `|h(x)-h(y)| <= 1`.
- Lemma 8.2: `a_* >= 12` for `N >= 16l`; `n+1 >= a_*-3 >= N/l-7`; `N/l-8 >= N/(2l)` iff `N >= 16l`; `15·17 = 255` indices in conflict with a given one; `Σ W4^n2^{n+1}32^{-(n+1)} = (W/4)Σ4^{-(n+1)} <= (4^8/3)W4^{-N/l}`. The step after the first visit to a cell exists also for the last cell, since the column `a_*` does not contain the slice `N`.
- Lemma 8.3: `||Y^Tu|| <= 1`, `||(A_Λ+v-E)u|| <= 2`, `||u||^2_{D_g} <= 112K_0^2(4+1/σ) <= 560K_0^2/σ`; `Q_S(f) = 2||Y^TG𝖡GY||^2_HS`; `||𝖡||^2_HS <= 4(N+1)W·16l^2/N^2 <= 128l^2W/N`.
- 8.5: the number of bonds that change their cost is bounded by `C(l,L)`; an optimal path without repeated vertices uses each bond at most once.
- 8.6: `E[|μ_o|M_o] <= (1/16)E[M_o]+CN^{-2}`; `2·(1/16)·(2/k) = 1/(4k)`; `Π(1+1/(4k)) <= e^{1/4}n^{1/4} <= 2n^{1/4}`; with `n <= NW`: `(NW)^{1/4}·W/N = W^{5/4}N^{-3/4}`. For `n = 0`, `W/N <= W^{5/4}N^{-3/4}`.
- Proposition 8.4: on `Good`, `τ_S <= Q(∅)`; else `τ_S <= W`; `W^2 4^{-N/l} <= C(l)W^{5/4}N^{-3/4}` for `N >= W`.

### 4.4 Section 9

- Lemma 9.2: diagonal case `2D_0/t`. Off-diagonal: `|uv-α^2| < α/t`; the parts `|v| >= α`, `|u| >= α` give `2D_0/t` each; the square gives an area `2(δ+(1-δ)log(1-δ)) <= 2δ^2`, or `4 <= 4δ^2`. (9.1): `∫_0^M ds/(1+s)+∫_M^∞ M ds/(s(1+s)) <= log(1+M)+1` with `M = 8D_0W^3`.
- (9.2): derived again from `(1-iK)K^h = K`. `||(1-iK_11)^{-1}|| <= 1` since `K_11` is real symmetric.
- (9.3): `3W^{20}·2W^{10}·W^{-49}/6 = W^{-19}`; `36W^{98}·C_8W^{5/4}·W^{-112.5} = 36C_8W^{-13.25}`; exceptional event: `11π_Wlog W+8D_0W^{-7}`.
- (9.4): derived again; `R[1+G(m+1,m+1)G_1(m,m)] = 1`, so `R` is invertible as soon as `G` exists. (9.5): `-18k log W+(k-1)(6log W+C) <= -k log W`.
- 9.5: `aG(1,n) = -1`, `σ_W(A_n) >= σ_W(a)`, `γ_W >= log W/(N+1)`.
- 9.6: hypotheses (A), (B), (C) and the corollary are quoted verbatim from arXiv:2110.00097v2 (17 April 2022). That paper says itself that `Z×Γ` with a connected finite graph `Γ` is covered. *Own check of the Zariski density:* `T(v)T(v')^{-1} = [[1,v'-v],[0,1]]` and `T(v')^{-1}T(v) = [[1,0],[v-v',1]]` with `v, v'` that differ in one coordinate generate `SL_2` in each coordinate plane. Then `[[1,E-J-v],[0,1]]` and so `[[1,-J],[0,1]]` are in the Zariski closure. The Cartan elements of `sl_2^W` separate the bonds of the cycle, since their weights `t_i+t_j` are different. As the cycle is connected, the brackets give all of `sp(2W,R)`. This holds for every real `E` and every `W >= 3`.

### 4.5 Section 10

- `|G(x,y)| <= Σ_paths Π|V_{x_i}-E|^{-1}`; a path with `k` steps has the weight `4^{-k-1}Π4/|V-E|`, and its mean is at most `4^{-k-1}ζ^R`. All factors `4/|V-E|` are `<= 1`, so repeated visits may be dropped.
- The first coordinate is a lazy walk with steps `±1, 0` with probabilities `1/4, 1/4, 1/2`; the exit time from an interval of `m` points, started at an end point, has the mean `2m`.
- `Σ_{m>=n}mζ^m = ζ^n(n(1-ζ)+ζ)/(1-ζ)^2 <= nζ^n/(1-ζ)^2`. Jensen's inequality in the right direction.

---

## 5. Second derivation of the most critical step

I regard step (c) of Theorem 6.3 (Lemmas 6.1 and 6.2 together) as the most critical one: the mean over `s` is the only mechanism that makes `|μ|` small, and it must work for a curve `ξ_s` that depends on the exterior. Here is a derivation by a different route: exact identities instead of a perturbation expansion, and the Carleson embedding theorem instead of the maximal function.

**5.1 Exact identities.** Let `N_s` be the matrix `N_v` of 4.4 for the parameter `s` (potential `v⁰_x+δ_x(s)+j_x` on `𝖭`, the other potentials fixed), `G_s = N_s^{-1}`, `y_s := -G_sp`, `e := (1-iΘ)r`, `z_s = -G_se`, and `f = ε^{-1}p` as in (4.7). `e` does not depend on `s`. Put `ρ_s(x) := s( (y_0)_x/ψ_x - 1 )` for `x in 𝖭`, and `ρ_s := 0` elsewhere. Then

    (I1)  y_s = (1+s) y_0 - G_s ρ_s ,
    (I2)  ξ_s - E = (1+s)(ξ_0 - E) - y_s^T ρ_s ,
    (I3)  p^T z_s = (1+s) p^T z_0 + ρ_s^T z_s .

*Proof.* `N_s = N_0+diag(δ_x(s))` and `(1+s)δ_x(s) = s/ψ_x` on `𝖭`; `N_0y_0 = -p`, and `p = 1_𝖭`. So `N_s(1+s)y_0 = -(1+s)p + s(y_0/ψ)1_𝖭 = -p+ρ_s`; this is (I1). As `ξ_s-E = p^TG_sp = -p^Ty_s` and `p^TG_s = -y_s^T`, (I1) gives (I2). As `p^Tz_s = y_s^Te` and `G_s` is symmetric, (I1) gives `p^Tz_s = (1+s)y_0^Te-ρ_s^TG_se`; this is (I3). QED

*Consequence.* Let `||(G_0)_ZZ|| <= ε^{-κ}`. Then `||G_s|| <= 2ε^{-2κ}` by (4.5) and `|δ_x(s)| <= Cs_0`. By (4.6), (4.2) `|(y_0)_x-ψ_x| <= ε^{1-2κ}` on `𝖭`; so `|ρ_s| <= Cs_0ε^{1-2κ} = Cε^{5/2-2κ}`. With `c°_s-E = (1+s)(c°-E)`, and division by `σ = ε^2`,

    X_s = (1+s) X_0 + O(ε^{1/2-2κ}) ,        f^T z_s = (1+s) f^T z_0 + O(ε^{3/2-4κ})|r| .

So the family `s` multiplies `X` and `f^Tz` by `1+s`, up to a small error. With `|X_0| <= ε^{-3κ/2}`, `|f^Tz_0| <= ε^{-3κ}|r|` and `t_s = f^Tz_s/(X_s+i)` this gives again `|t_s-t_0| <= Cε^{1/2-5κ}|r| <= ε^{1/4}|r|` and `|ξ_s-c°_s| <= ε^{2-2κ}`. By (I1) `y_s = ψ+O(ε^{1-2κ})` on `𝖭`; so `dξ_s/ds = -Σ_{x in 𝖭}(y_s)_x^2/((1+s)^2ψ_x) = -Σψ_x+O(ε^{1-2κ}) = c°-E+O(ε^{1-2κ})`. This is Lemma 6.2.

**5.2 The mean over `s`.** Let `γ(s) = x(s)+iy(s)` be one of the curves `ξ_s` (where `Im ξ_s > 0`) or `c°_s+iσ`. Let `ν_γ` be the image of `ds` under `γ`. For every interval `I`

    ν_γ( I×(0,|I|] ) <= |{ s : x(s) in I }| <= (2/c_E)|I| ,

*whatever the heights `y(s)` are*. So `ν_γ` is a Carleson measure with a constant that depends only on `c_E`, and Carleson's embedding theorem gives `∫|P𝗀(γ(s))|^2ds <= (C/c_E)||𝗀||_2^2` for `𝗀 in L^2(R)`. Let `𝖨_k := [c°-2^k·10s_0, c°+2^k·10s_0]`.

- *Near part*, `𝗀 = 𝖿1_{𝖨_0}`: `||𝗀||_2^2 <= 2π∫_{𝖨_0}𝖿 <= 40πs_0ω(10s_0)`. By the Cauchy-Schwarz inequality the mean over `|s| <= s_0` is at most `Cω(10s_0)^{1/2}`.
- *Far part.* For `|x-c°| <= 5s_0`, `y <= s_0`, `x' in 𝖨_k\𝖨_{k-1}`, `k >= 1`, the Poisson kernel is at most `C4^{-k}/s_0`. So this part is at most `CΣ_{k>=1}2^{-k}(mean of 𝖿 over 𝖨_k) <= C(ω(2ε)+s_0/ε)`: for `2^k·10s_0 <= 2ε` the mean is at most `ω(2ε)`, for the other `k` it is at most `2π`.

Together `(1/s_0)∫P𝖿(γ(s))ds <= C(ω(2ε)^{1/2}+ω(2ε)+ε^{1/2})`. This is Lemma 6.1. With (6.5), Cauchy's estimate and Harnack's inequality near `X = i` one gets `E_s|μ_s| <= Cθ_1(L)`. QED

The two routes agree in the powers of `ε` and in the dependence of the constants.

---

## 6. Interface with audit A

What my part uses, and whether it is used as proved there:

| Used in my part | Proved in | Used correctly? |
|---|---|---|
| `t` is at most `C`(norm of `r`)(norm of `u` on `Z+`), if `v_x` is within `C_1` of `E` on `Z` | Lemma 2.1(a) | yes; `F ⊂ (E-4,E+4)`, `C_1 = 5` |
| tests, `Im (D^{-1})_yy` large on an interval of length `8n/S` | Lemma 2.2 | yes; `R = Z`, density `<= CL^{D_1}` on `Z` because `dep <= 12` |
| (2.5) for `u_x`, for almost all other variables | Lemma 2.3 | yes; `ζ_x` does not depend on `v_x` |
| final shape, law after conditioning | 3.5, Lemma 3.4 | yes; `𝖭` and the root are in all 16 shapes, `Θ_i` contains neither `s` nor `c_0` |
| (4.2), (4.4)-(4.8) | Lemma 4.1, 4.4 | yes; also at `s ≠ 0`, with the root potential `c°_s` |
| Proposition 5.3(i) with `A = A_0log L` | 5.4 | yes; for all `(j,s)`, corners open |
| Proposition 5.3(ii) with `A = A_1(log L)^2` | 5.4 | yes; `A_0log L <= A <= L^{1/4}` for `L >= L_0` |
| design with constants that do not depend on `L`, `v⁰_x in F''`, distance of `c°` and `E` at least `c_E` | Proposition 7.4 | yes |
| (C1), (C2) | 7.5 | yes; Sections 8, 9 use nothing else about the cell except `σ`, `L`, and that `𝔭`, `q_s` are densities |

Exceptional sets: "invertible for almost all `v_Z`" (4.4), "almost all potentials on `Q\V`" (2.2), "almost surely" (1.6) are only used under laws that have a joint density. Correct.

Statements of the other part that I derived again without finding an error: (G1)-(G5), (2.1)-(2.5), Lemmas 2.1-2.3; Lemmas 3.1-3.4, with the dimension count `(K-6)+(K-11) = 23 > 20`; Lemma 4.1, (4.2)-(4.8); Lemmas 5.1, 5.2, (5.1)-(5.5), Proposition 5.3; Lemmas 7.1-7.3, Proposition 7.4. The remark on regular subsets in Section 12 is also correct.

---

## 7. Attempts to break the theorem (numerical; evidence only)

Own code, independent of the author's scripts. In all cell tests `K = 3`, `D_1 = 1`, and `L` is far below every provable `L_0`. So they test the mechanism, not the constants.

**7.1 Identities; sets with gaps on all scales (Lemma 6.1).**

- `n1`: (6.1) and (1.8) hold to 30 digits, the identities in the proof of Lemma 1.1 to `10^{-14}`.
- `n2b`: one gap of relative size `g_n` on each side of `c°` in the ring `2^{-n} <= |x-c°| <= 2^{-n+1}`. `sup_X E_s|μ_s(X)|`, with `|X|` up to `10s_0/σ`:

| `g_n` | `ε = 2^{-8}` | `2^{-14}` | `2^{-20}` | `2^{-26}` | `2^{-32}` | `2^{-40}` |
|---|---|---|---|---|---|---|
| 0 | .0017 | .0000 | .0000 | .0000 | .0000 | .0000 |
| `2^{-n/8}` | .71 | .48 | .42 | .26 | .15 | .072 |
| `1/(n+2)` | .35 | .21 | .23 | .18 | .16 | .14 |
| `(n+2)^{-1/2}` | .61 | .51 | .55 | .55 | .42 | .48 |
| 0.3 (control: `c°` is no density point) | .65 | .68 | .61 | .62 | .58 | .65 |

  The control does not decay, the density points do, at a speed given by `g_n` at the scale `s_0 = ε^{3/2}`. (For `(n+2)^{-1/2}` this is still .13 at the scale `2^{-60}`, so no decay can be expected in this range.) If the height is chosen adversarially for every `s`, the values are at most 10 % larger. *Correction of my own first version:* `n2` let `|X|` go up to 100 only. For small `ε` this is far below `s_0/σ`, and the values are then small also for the control. So `n2` is no evidence; `n2b` replaces it.
- `n8`: a comb of gaps of relative size `g` with the period `P`. This is the sharpest test I found, because `P` can be put at any scale relative to `σ`. With the height chosen adversarially for every `s` the mean of `|h-iπ|` is about `3.2·g·log(e/g)`, for all periods. `sup_X E_s|μ_s(X)|`, maximised over `P/σ` between `10^{-2}` and `10^4`, is .62, .22, .078, .025, .0084, .0026 for `g = 2^{-2}, 2^{-4}, 2^{-6}, 2^{-8}, 2^{-10}, 2^{-12}`. No scale was found at which the lemma fails.

**7.2 The cell inequality (Theorem 6.3).** The worst source `r` comes from a generalised eigenvalue problem; the ratio `E|μ||t|^2/E|t|^2` is then taken on independent samples.

- `n3c`: here `|μ|` is averaged over `s` at the fixed `X = X_0`. Admissible design (`max|v⁰-E| = 3.935`), `ν = .8`, `L = 10, 14, 18, 22` (`ε` from `3.4·10^{-4}` to `2.3·10^{-8}`). `F` has gaps as in `n2b`. Exteriors: decoupled, absorbing, random unitary with losses, closed corner, and (for `L <= 18`, gaps `1/(n+2)`) exteriors optimised for the ratio.

| gaps | `L = 10` | `L = 14` | `L = 18` | `L = 22` |
|---|---|---|---|---|
| `1/(n+2)`, decoupled exterior | .114 | .144 | .108 | .075 |
| `1/(n+2)`, all other exteriors | .058-.082 | .099-.113 | .081-.092 | .048-.064 |
| none | .0000 | .0000 | .0000 | .0000 |
| fixed 0.3 (control) | .29-.52 | .36-.56 | .32-.42 | .35-.47 |

  No growth with `L`, and the attack does detect a failure of the hypothesis. (Earlier runs `n3`, `n3b` with `ν = 1`, `L = 10, 14, 18` used a design with `max|v⁰-E| = 4.58`, slightly outside the allowed range. They gave the same picture: .029-.095, control .20-.52.)
- `n9`, `n9b`: the sharpest version. The true `X_s, t_s, μ_s` are computed for every sampled `s in 𝒮(j)`, without Lemma 6.2. `F` is a comb around `c°` and around the four values `v⁰_x`, `x in 𝖭` (so the condition `s in 𝒮(j)` is active); the other potentials are uniform on `I_x`. Worst ratio over all exteriors (random, wide range of sizes, closed corner, random search for bad ones):

| `g` | `L = 12`; `P/σ = 3, 12, 50` | `L = 14`; `P/σ = 3, 12, 50` | `L = 16`; `P/σ = 12, 50` | `L = 16`; `P/σ = 200` |
|---|---|---|---|---|
| `2^{-2}` | .60 | .62 | .65 | .61 |
| `2^{-4}` | .23 | .23 | .25 | .22 |
| `2^{-6}` | .055 | .065 | .067 | .086 |
| `2^{-8}` | .015 | .018 | .018 | .022 |

  Here `ε = 6.8·10^{-5}, 1.4·10^{-5}, 2.8·10^{-6}` and `s_0/σ = 122, 270, 602`. The ratio follows the mean of `|μ|`, tends to 0 with `g`, and its worst values are of the size of the suprema in `n8`. For exteriors of moderate size it does not depend on `L` (at `g = 2^{-2}`, `P = 12σ`: .29-.30 for all three `L`). The worst values come from other exteriors for each `L` (random search, or very large entries), so their small increase is no evidence for a growth. Statistical error of one value (`n9c`, 8 repetitions, `L = 12, 14`): mostly 1-5 %, at most 13 %.

- `n3d`, *an error of my own code.* My first runs (`n3_out_08.txt`) gave ratios up to 1.05. They used exteriors without any loss, so the exact value of `Im X` is 0. The computed `Im X` was round-off of either sign, and for `Im X < 0` my code evaluated `h` in the lower half plane, where `|μ|` is about 1. With the boundary value from above the ratio is .14-.15 for the design of that run and .07-.16 for the admissible design, the same as for exteriors with small losses. So this was not an error of the text. It shows which hypothesis is essential: `Im X >= 0`, that is, the exterior is dissipative. The proof uses this in Lemma 1.1 and in (6.5).
- `n7b`, *precision.* The double precision formulas behind `n3`, `n3b`, `n3c` agree with 400-bit ball arithmetic for the full matrix, for `σ` down to `4·10^{-18}`: relative differences at most `2·10^{-13}` in `X` and `2·10^{-12}` in `t`.

**7.3 Lemma 6.2 in ball arithmetic** (`n7`, 400 bits, admissible design, `L = 6, 8, 10`; exteriors random, with entries up to `10^8`, and with a closed corner). (I1)-(I3) hold to at least 100 digits. In the first and the third bound of the lemma the quotient left/right is at most .22 and `2.5·10^{-4}`. In the second bound the quotient is about `|X_0|ε^{1/2}`; it is 1.5-14 here, so *for these small `L` the second bound is false*. This is no contradiction: by (4.8) and the hypothesis `|X_0|ε^{1/2} <= CL^{14}ε^{1/2-κ}`, which tends to 0. The author reports the same (5.9, 2.0, .25, .10 for `L = 12, 18, 24, 30`). The words "for `L >= L_0`" are really needed there.

**7.4 Section 8.**

- `n6`: geometry with the seam: 0 violations in 400 cases; path cost against the number of good points: 0 violations in 90 configurations; (8.2) never violated. Observation lemma: for random potentials the kernel vanishes on `B_l` (`<= 1.3·10^{-14}`); for the constant potential `v = E` and a checkerboard `O` it does not (.76), so randomness is needed, as in the proof. Closing inequality with cut-off laws: never violated; the quotient of the two sides goes up to .94, so there is no hidden slack.
- `n10`: Sections 1, 6 and 8 together in a real strip with several cells (`L = 8`; `3×1` cells, `W = 19`, `N = 58`; `2×2` cells, `W = 38`, `N = 39`), hard ports on the end slices, data `j/N`, soft ports closed one after the other in random order with the law `q_s`; potentials outside the cells uniform in `E±0.5` or `E±3.9`; `F` a comb with the period `3σ` or `12σ`; 4000 samples per case.

| `g` | largest `E[abs(μ_o)M_o]/E[M_o]` | worst pairs (cell, source), chosen on one half of the samples and tested on the other |
|---|---|---|
| `2^{-2}` | .40 | .47 |
| `2^{-4}` | .072 | .069 |
| `2^{-6}` | .024 | .034 |
| `2^{-8}` | .005 | .0043 |

  The mean energy `e_k` never increases when a port is closed; it decreases slightly. The successive closings agree with a direct solution of the final system (potential `V`, hard ports only) up to `6·10^{-12}`. The scale `l` and the cut-off `φ` of Section 8 cannot be reached numerically, so this run does not test them.

**7.5 Sections 9, 10** (`n4`, `n5`). (9.2), (9.4), `a^{-1} = -G(1,n)` hold up to round-off (`4·10^{-9}`); Lemma 9.2: at most 26 % of the bound. `γ_W` for the uniform law on a fat Cantor set (two sizes) and for two bumps of width .02: `W·γ_W` stays between .24 and .34, .059 and .089, .37 and .54 for `W = 3,...,16`; no sign of a decay faster than polynomial. Theorem 10.1, uniform law on `[4,4.01]`, `E = 0`: bound .00125, `γ_W = .071` for `W = 4, 6, 8`; no violation in five laws, also with support on both sides of `E`.

**7.6 The author's scripts.** `check_identities.py`, `check_cell.py`, `check_rest.py`, run again in a private copy, reproduce the numbers in Section 13, items 1, 3, 4. I did not run item 2 (closed corners; audit A).

---

## 8. What I did not check

1. The original papers of Goldsheid and Margulis and of Goldsheid. I read the statement in [MS] and checked the Zariski density myself (4.4). The theorem "Zariski dense implies simple spectrum" is taken from [MS].
2. Textbook theorems: Fatou, Lebesgue, Egorov, Hardy-Littlewood, Harnack, Rellich, and Carleson's embedding theorem in my Section 5.
3. Explicit values of the constants. The text claims none, and `c` is not effective (compactness for `K_0`, no rate for `ω`).
4. The novelty claims in Section 12.
5. The sizes of the proof (`K = 20`, `L >= L_0`, `l`, `W >= W_0`) are out of reach of any computation. The tests in Section 7 say nothing about them.

---

## 9. References and files

- [MS] D. Macera, S. Sodin, *Anderson localisation for quasi-one-dimensional random operators*, arXiv:2110.00097v2, 17 April 2022; the assumptions (A)-(C) in 1.1 and the section "Simplicity of the Lyapunov spectrum and large deviations". Published version (not compared): Ann. Henri Poincaré 23 (2022) 4227-4247, doi 10.1007/s00023-022-01191-z.
- [OAI] `oai-planar.txt`: Section 3, Sections 7.1, 8.1-8.3 compared for the credits.
- [PR] `RESULT.md` (the earlier note), a preliminary version of the text, `AUDIT-1.md`, `AUDIT-2.md`: read after my own opinion was formed. The older audits concern another text; none of their objections carries over. (The dependence of `kap` on `E` does not matter here, because `E` is fixed.)
- The programs and their outputs:

| Files | Content |
|---|---|
| `cell.py`, `n8h.py` | common code: cell with exterior; transform (6.1) for a comb |
| `n1_section1.py`, `n1_out.txt` | (1.8), (6.1), closing identities |
| `n2b_mu_average.py`, `n2b_out.txt` | Lemma 6.1, gaps on all scales |
| `n3c_admissible.py`, `n3c_out.txt`; `n3_cell_attack.py`, `n3_out_10.txt`; `n3b_controls.py`, `n3b_out.txt` | cell inequality with optimised exteriors and controls |
| `n3d_first_run_explained.py`, `n3d_out.txt` | explanation of the spoiled first run |
| `n4_sections9_10.py`, `n4_out.txt`; `n5_lyap.py`, `n5_out.txt` | Sections 9, 10; exponents |
| `n6_section8.py`, `n6_out.txt`; `n10_strip.py`, `n10_out.txt` | Section 8 |
| `n7_lemma62.py`, `n7_out.txt`; `n7b_double_vs_ball.py`, `n7b_out.txt` | Lemma 6.2 in ball arithmetic; precision |
| `n8_comb.py`, `n8_out.txt`; `n9_end_to_end.py`, `n9_out.txt`; `n9b_larger_L.py`, `n9b_12.txt`, `n9b_14.txt`, `n9b_16.txt`; `n9c_errorbars.py`, `n9c_12.txt`, `n9c_14.txt` | combs; direct test of the cell inequality; its statistical error |
| `n2_mu_average.py`, `n2_out.txt`; `n3_out_08.txt`; `n7_out_first.txt`; `n9_out_nu16.txt` | superseded first runs (range of `X` too small; sign of `Im X`; designs outside the allowed range), kept for the record |
