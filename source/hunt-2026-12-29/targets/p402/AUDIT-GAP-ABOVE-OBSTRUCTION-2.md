*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026, that had no part in writing the text. No human has checked it. The object is the first version of `NOTE-GAP-ABOVE-OBSTRUCTION.md` (Sections 3 and 4). [X] is `NOTE-GAP-EVEN-DIMENSIONS.md`, [D3] is `NOTE-GAP-DIMENSION-THREE.md`, [C] is `NOTE-SPHERES-OF-HALF-DIMENSION.md`, [E] is `NOTE-EVEN-DIMENSIONS.md`, [O] is `NOTE-GAP-ODD-DIMENSIONS.md`, [U] is `NOTE-ODD-DIMENSIONS.md`, ALLDIM is `NOTE-EVERY-DIMENSION.md`, P402 is `NOTE.md`, OBS is `NOTE-OBSTRUCTION-DIMENSION-FIVE.md`, all in this folder. All findings are taken into account in the published version (F7 with the number 2p+4 of the first report; F8 had been corrected by the author before). sha256 of the original report: 911b4bc1d589952f38dae6d85bc2a24f699d4123135fc7bbb797bf3361f9d828.*

# Audit 2 of `NOTE-GAP-ABOVE-OBSTRUCTION.md`: Sections 3 and 4

**Object.** The first version of `NOTE-GAP-ABOVE-OBSTRUCTION.md`, sha256 `575feda0ab36625064515e9496c682cafa78bff44b2be4161305f17a3e15c6e8` (checked), with three corrections of the author. Notes that the text uses: [X] = `NOTE-GAP-EVEN-DIMENSIONS.md` (62752547…), [D3] = `NOTE-GAP-DIMENSION-THREE.md` (90f4fd4f…), [C] = `NOTE-SPHERES-OF-HALF-DIMENSION.md` (02e5e381…).

**What was done.** I read the whole text once and derived Sections 3 and 4 line by line twice. The lemmas of Sections 1 and 2 that are used there (1.1(a), 1.2, 1.3, 1.5(a),(b),(c),(g), 2.1, 2.2 and (2.1)) were derived once. Sections 5–7 were followed step by step, but only to check how they use Sections 3 and 4. The statements of [X], [D3] and [C] are taken as given; I checked that they are quoted correctly and that the parts which are used hold for every d.

## 1. Verdict

**Sections 3 and 4 as a whole: VALID WITH MINOR FIXES.** I found no gap and no false step. The fixes in Section 2 concern wording, notation and trivial cases; no proof needs a repair. The only statement of this part that is false as written is a half-sentence in 3.6 (F1), and nothing depends on it.

The most critical step of this part is Proposition 4.3. Section 5 below contains a second derivation of it. It uses neither Łojasiewicz's inequality nor the "ping-pong" argument of Lemma 2.2, and it gives (iii) with ϵ in the place of ϵ^{1/N}.

| Item | Verdict | Findings |
|---|---|---|
| 3.1: (3.1) from α_{p−1}(Γ) ≥ α₀; use of [X] for every d | VALID | |
| 3.2: the constants (3.2) | VALID WITH MINOR FIXES | F3, F4 |
| 3.3: paths, windows, splittings | VALID | |
| 3.4: full subspaces, linking pairs | VALID WITH MINOR FIXES | F5 |
| Proposition 3.1 ⇒ Theorem Y | VALID | |
| Proposition 3.1 from Claims 1 and 2 | VALID | |
| 3.5: data of a bad window | VALID WITH MINOR FIXES | F8 (already made by the author) |
| 3.6: tuples (T1)–(T3) | VALID WITH MINOR FIXES | F1, F2 |
| 3.7: the spaces 𝔳_i, 𝔫_i, (3.7) | VALID | |
| Lemma 3.2(a), (b), (c), with (3.8), (3.9) | VALID | F10(i), optional |
| 4.1: families, 𝔽-small numbers | VALID WITH MINOR FIXES | F3 |
| Lemma 4.1 | VALID | |
| 4.2: persistent steps, (4.1) | VALID | (F9 concerns 0.2) |
| Lemma 4.2 | VALID | F10(ii), optional |
| Proposition 4.3 | VALID WITH MINOR FIXES | F6; F7 in Lemma 2.2 |
| 4.3: types | VALID | |

Proposition 3.1 and Theorem Y also depend on Claims 1 and 2 (Sections 5–7). These belong to `AUDIT-GAP-ABOVE-OBSTRUCTION-3.md`. When I followed them I found no error, but this was not a line-by-line audit.

## 2. Findings, with corrected texts

*Seriousness.* All findings are minor, and none of them affects a later step. F1, F2, F3, F6 and F7 should be corrected; F4, F5 and F9 are recommended for clarity; F8 is already done by the author; F10 is optional.

**F1. 3.6, first sentence (false as written, harmless).** "points y⁰,…,y^{r₀} and x⁰,…,x^{r₀′} of Λ". By (T1) x^j=p_R=R(∞), a point of the orbit of ∞, and this is not in Λ. I checked all later uses: only x^j ∈ B₀ and |x^j−q_𝐦| ≥ c₂/3 are needed. *New:* "points y⁰,…,y^{r₀} of Λ and points x⁰,…,x^{r₀′} of B₀, and a set …".

**F2. 3.6, Case II for the right tuple (a constant is missing).** "Then we apply the same argument to 𝖥₀ and the sets 𝖣′(𝐦)." On the right side (3.6) contains a C/T-neighbourhood. So one obtains μ(𝖫^{[2ϱ^{b₀}]}) ≥ cϱ^{11ω}, uses Lemma 2.1(b) with T=½P_{𝖫^⊥}, and gets 𝒱(x) ⊂ 𝖫 up to 2ϵ°. *Add:* "(On the right side the sets A have to be replaced by their C/T-neighbourhoods, because of (3.6); so 𝖫^{[ϱ^{b₀}]} becomes 𝖫^{[2ϱ^{b₀}]}. This changes only constants.)"

**F3. 3.2 and 4.1, the letter Q (notation, can be misread).** In 3.2 Q=Q(d,β) is the number in "a ≪ b, if a ≤ b/Q". From 4.1 on Q also stands in exponents: r^{−Qs}, ϱ^{Qσ}, r^{−Qℓ′}, r^{−QL}. If it were the same number, the sentence "an 𝔽-small number remains 𝔽-small, if it is multiplied by r^{−Qs}" would not follow, because σ ≤ b/Q allows r^{−Qs}=ϱ^{−b}. *New in 3.2:* "a ≤ b/Q₀ with a number Q₀=Q₀(d,β) which is large enough …", and: "The numbers N, C of Lemma 1.5, C₁ of Lemma 2.2, Q₁, Q₂, Q₃, all c(d), C(d), C(d,β), and the numbers that are denoted by Q in exponents such as r^{−Qs}, ϱ^{Qσ}, r^{−QL} depend only on d and β. They are fixed before Q₀."

**F4. 3.2, the letter c₂ (notation).** It is an exponent in (3.2) and also the constant of [D3, 4.2] in 2.2, 3.5, Lemma 3.2 and in the proof of Proposition 4.3. (In the same way κ is an exponent of [X, Theorem 2.1] in 3.2, and everywhere else it is the form of 1.1.) *Add after (3.2):* "(In conditions like |x−q_h| ≥ c₂/3 the letter c₂ denotes the constant of [D3, 4.2], which depends on Γ. It has nothing to do with the exponent c₂ in (3.2).)"

**F5. 3.4, number of values of 𝒞(h) (exponent).** "at most ϱ^{−Cc_𝒞} values". By 3.1 the letter C stands for constants that may depend on Γ, and an exponent must not. (3.1 also says that exponents never depend on Γ, so the meaning is clear.) Lemma 2.1(a) gives the exponent 3^{D²}c_𝒞. *New:* "at most ϱ^{−C(d)c_𝒞} values", as in Section 7.

**F6. Proposition 4.3(iii) (a trivial case is not mentioned).** (iii) is stated for every ϵ, but Lemma 1.5(b) needs η<1. *Add:* "(If η ≥ 1 in Lemma 1.5(b), then the right side of (iii) is larger than every possible value of ι, provided that Q₂ is large.)" In all applications ϵ is a power of ϱ with η<1.

**F7. 2.2, proof of Lemma 2.2 (outside my part, used in 4.3).** Two numbers are too weak for large p. (i) "r^s ≤ ϑ⁸": the bound for |𝐯(P₁)∧⋯∧𝐯(P_{p+2})| needs Cr^s/ϑ ≤ cϑ^{p+1}. (ii) "<ϱ^c/10": the choice of h_k′ has to avoid up to 2p+4 balls. Both are covered by "if C₁ is large" and by Cϑ^β=Cϱ^{2c}. *New:* "Let ϑ=ϱ^{2c/β}. If C₁ is large, then r^s ≤ ϑ^{p+8}." and "<ϱ^c/(10p)".

**F8. 3.5, T₀ (already corrected by the author).** The functions of 3.4 depend on T, so T₀ in [X, Proposition 3.3] must not depend on the functions. The published [X] says this. The author's correction is right and sufficient.

**F9. 0.2 (stronger than what is proved).** "In a short step h of the word from i to i+s we have 𝒱_i=Ad(h)𝒱_{i+s} at most times". What 4.2 proves is that every block of m=2D steps contains such a step. *New:* "In every block of 2D short steps there is a step h, from i to i+s, with 𝒱_i=Ad(h)𝒱_{i+s} and 𝒩_i=Ad(h)𝒩_{i+s}, and as there are few values, *this is true for many words h with the same subspaces.*"

**F10. Optional additions.** (i) Lemma 3.2(b), the mirror image in formulas; it is used in 6.4: "Let i>u, i−u ≤ L, 𝐦=hg′ with h ∈ 𝖶_{i−u}, w ∈ 𝖶_a, a ≤ L, (y,l₁w),(ȳ,l̄₁w) ∈ 𝖣(𝐦), z=l₁^{-1}(y), z̄=l̄₁^{-1}(ȳ). Then |κ(Ad((wh)^{-1})(𝐯(z)∧𝐯(z̄)),ω)| ≤ ϱ^{1/4} for all unit vectors ω ∈ 𝔫_i(g′)." (ii) Lemma 4.2: "(Where no function is named, 𝖿_t is constant.)"

## 3. Points that were checked with special attention

### (a) The order (3.2)

*Order of choice.* β=α₀/9; then N, C, C₁, Q₁, Q₂, Q₃, c(d), C(d); then Q₀ (see F3); then the numbers of (3.2) from the right to the left; then k, ε₅, ε₆ from [X, Theorem 2.1] for d, κ₁, ω, ¼; then c_\*, N₀, K_\*, the lengths s, ℓ, L, and ε\*. Nothing is used before it is chosen, and there is no circle: (3.2) does not contain k, c_\* or N₀. Apart from N₀, K_\* and ε\*, the number k enters Sections 3–7 only through the splittings and the number of grid times, which is ≤ 10⁴k/σ+1.

*Dependence on Γ and T.* All exponents depend only on d and β. Γ enters only the constants C, c and T₀. T enters only through r and ϱ and through the lists of subspaces, not through an exponent or a number of steps. Losses do not accumulate along a window: the inductions over the times (Section 5 Step 3, (6.3), Section 7) pass on only types and states, and never an error.

*All later uses of (3.2).* 𝔽=𝔽(σ,c,b) is any of the four families, 𝔽′=𝔽(σ′,c′,b′) the auxiliary family of a main family; M=4(d+2), b_Z=c(d)b₀.

| Place | Inequality that is used | Follows from |
|---|---|---|
| 3.2 | 10mσ₁ ≤ 1/100, so L ≤ K_\*/100 | σ₁≪b₀ |
| 3.3 | 2L<6K_\* ≤ 6K′ | σ₁≪b₀ |
| 3.4 | b_ℓ<b_𝒞°=(4D²)^{−D²}b_𝒞/8 | b_ℓ≪b_𝒞 |
| 3.4, third window | 6L+s₁ ≤ 2K_\* | σ₁≪b₀ |
| 3.6, Case I | 40pω/β<b₀ | ω≪b₀ |
| 3.6, Case II | 20·3^{d+2}ω<βb₀M^{−(d+2)}; Q₁ω<2b₀ | ω≪b₀ |
| 3.7 | b<b_Z | b≪b₀ |
| Lemma 3.2(a) | ½−4b₀>¼ | b₀=1/100 |
| Lemma 3.2(b) | 3L ≤ 3K_\*/100, ½−2b₀−3/100>¼ | σ₁≪b₀ |
| 4.1, (R1) | b<¼ | b≪b₀ |
| 4.1, (R2) | 4b^{(j)}−2σ ≥ b^{(j+1)}, j ≤ 2m+1 | σ≪b |
| Lemmas 4.1, 4.2 | Q₁ω<2c: the exceptional sets are smaller than 𝖥₁ | ω≪c |
| Lemma 4.1 | c^{(0)} ≥ 5c, 2c^{(a+1)}−3^Dc^{(a)} ≥ c^{(a+1)} | definition of c^{(a)} |
| Lemma 4.2 | c_♯>2c | definition of c_♯ |
| Lemma 2.2 in 4.3 | 4C₁c_♯ ≤ σ, r^s ≤ ϑ^{p+8} | c≪σ |
| Prop. 4.3(i) | 4C₁c_♯ ≤ c_♮<σ/2 | c≪σ |
| Prop. 4.3(ii), (iii); 4.3; (6.3) | Q₂σ, Qσ, 4mσ<c(d)b/(2N) | σ≪b |
| Section 7 | 𝖿_t has ≤ ϱ^{−C(d)c_𝒞} ≤ ϱ^{−c₂} values | c_𝒞≪c₂ |
| 5, reduction | b′ ≤ c(d)b, b′<σ/2: 𝔽-small numbers and ϱ^{σ/2} are 𝔽′-small | b′≪σ≪b |
| 5, reduction | b_Z−300mσ′−Q₁ω ≥ b′ | σ′,b′,ω≪b₀ |
| Lemma 5.3 | Q₁²ω ≤ c_♯′, c_♯ ≤ c_♯′ | ω≪c′, c≪c′ |
| Lemma 5.3 | 4c_♯′<βc_♮′; c_♮′<σ′/2 | definition of c_♮′; c′≪σ′ |
| 5, Step 1 | Cc_♮<σ/(4N), σ/(4N)<c(d)b, b′<σ/(4N) | c≪σ≪b, b′≪σ |
| 5, Step 1 | 2c′^{(0)}−2c_♯>2c′ | c≪c′ |
| 5, Step 1 | Cc_♮′<min(c(d)b′,σ′/2)/N | c′≪σ′≪b′ |
| 5, Step 2 | 200mσ′<b_Z/2 | σ′≪b₀ |
| 5, Step 2 | 8Q₁3^{d+2}ω<β(b_Z/2)M^{−(d+2)} | ω≪b₀ |
| 5, Step 2 | 3Q₁²ω ≤ c_♮′ | ω≪c′ |
| 5, Steps 2, 3 | 58mσ′<c(d)b′, 2Q₁ω<42mσ′ | σ′≪b′, ω≪σ′ |
| 5, Steps 2, 3 | η<1: Cc_♮′<50mσ′/N | c′≪σ′ |
| 5, Step 3 | 102ℓ′<ℓ; s is a multiple of ℓ′ | σ′≪σ, powers of 1/(2m) |
| 5, end | 2Q₁ω<c, 2Q₁ω<c′ | ω≪c, ω≪c′ |
| (6.2) | c_♮ ≤ σ₁ for 𝔽₁ and 𝔽₂; b_ℓ ≤ c(d)b | c₁,c₂≪σ₁; b_ℓ≪b |
| (6.4) | b_𝒞 ≤ c(d)b; 2c_♯+c₁<c_𝒞; b_ℓ<b_𝒞° | b_𝒞≪b; c₁≪c_𝒞; b_ℓ≪b_𝒞 |
| 6.3 | 4mσ₁+b_ℓ<c(d)b | σ₁,b_ℓ≪b |
| 6.4 | 3Q₁ω<c₁; b<b^{[a]} | ω≪c₁; b≪b₀ |
| 6.4 | 12ω, Q₁ω<c₀; 2c^{[a]}<c₁, Q₃c₀<c₁ | ω≪c₀; c₀≪c₁ |
| (Z1) | 2σ₁<4b^{[a+1]}−b^{[a+2]} | σ₁≪b₀ |
| (Z2) | Q₃c₀<βb^{[a]}M^{−(d+2)}; 5Q₃c₀/β ≤ σ₁ | c₀≪b₀; c₀≪σ₁ |
| (Z3) | Q₃c₀+c₀<2c_𝒞 | c₀≪c_𝒞 |
| (6.5) | 10mσ₁<3b^{[a+1]} | σ₁≪b₀ |
| (6.6); Section 7 (I), (II) | 40mσ₁+b_ℓ<c(d)b | σ₁,b_ℓ≪b |
| Lemma 7.1; Section 7 (I), (II) | Q₂σ₂+Cσ₁<c(d)b_ℓ | σ₂≪σ₁≪b_ℓ |
| Section 7 | s₁ is a multiple of 2ms₂; 2Q₁ω<c₂ | σ₂≪σ₁, powers of 1/(2m); ω≪c₂ |

Every inequality has the direction that (3.2) allows. The program `constants_table.py` writes these inequalities separately for all families (110 of them) and confirms them for explicit numbers with d=5,…,10,13. The only neighbouring pair of (3.2) that is never used directly is σ₂≪c₁′.

### (b) 3.3–3.4: windows and the reduction to the claims

*Splittings exist.* 2k+1 pieces of length 6K′ are needed. As K′ ≤ 3K_\*=3N₀/(10⁴k), their total length is ≤ 54N₀/10⁴<N₀/2 ≤ v−u.

*𝒬 is admissible for every window.* Neighbouring sets among the k+2 sets (−∞,u], 𝖨₁,…,𝖨_k, (v,∞) have distances ≥ 6K′ ≥ 6K_\*. The range (j,j′+s₁] of "(j,j′) is a linking pair" has length ≤ L+s₁ ≤ 2L ≤ K_\*/50. So it meets at most one of these sets, for every window and every splitting. The number of the functions, and so the number of the sets 𝒬, is bounded in terms of d and β.

*The three windows.*

| | u | v | K′ |
|---|---|---|---|
| first | N₀ | 2N₀−K_\* | K_\* |
| second | j₀+4L | j₀+4L+N₀−3K_\* | 3K_\* |
| third | j₀−L | j₀−L+N₀−K_\* | K_\* |

All numbers are multiples of s₁, all u, v lie in [N₀−2L,3N₀], and all pairs that occur satisfy j ≥ N₀/4 and j′+s₁ ≤ 5N₀, so they belong to the prescribed functions. For the third window:
- j₀=u₂+L ≥ u₂+s₁, and j₁ ≥ u₁−L=j₀+3L.
- j₀′+2s₁ ≤ j₀+L+2s₁<j₀+3L ≤ j₁, since 2s₁<2L.
- j₁′+s₁ ≤ v₁+L=j₀+5L+N₀−3K_\*, and this is ≤ v₂−s₁ if and only if 6L+s₁ ≤ 2K_\*. The text's condition 7L ≤ 2K_\* implies this.

So both pairs lie in (u₂+s₁,v₂−s₁] in the order that Claim 2 needs. The windows depend only on 𝒬, since the linking pairs are constant on 𝒬. *If the paths of 𝒬 have no linking pair, or none near the first window,* Claim 1 says that the first window is not bad, and the proof ends there; the same holds for the second window.

*"Bad".* 𝒮>r^{K′c_\*} is exactly the hypothesis 𝒮>𝖬^{−c_\*}, 𝖬=r^{−K′}, of [X, Proposition 3.3]. For a window that is not bad 𝒮 ≤ r^{K′c_\*} ≤ r^{K_\*c_\*}=T^{−ε\*}.

*Proposition 3.1 ⇒ Theorem Y.* [X, 7.1–7.4] uses the following facts on the windows and the sets 𝒬: 0 ≤ u<v ≤ 4N₀, v−u ≥ N₀−3K_S, admissibility, and a number of sets that does not depend on T. All of them hold with K_S=K_\*. The number p does not occur there.

### (c) 3.5: the data of a bad window

They are used exactly.
- (3.4) is [X, (3.7)] with 𝗁₁=ϱ^{10ω}. In [X] the masses come from 𝖬^{−3ω} ≥ ϱ^{9ω}, which needs K′ ≤ 3K_\*.
- (3.5) is [X, (3.8)] with the same exponent ½. It comes from 𝖬^{−3/4}+τ ≤ 2ϱ^{3/4}, which needs K′ ≥ K_\*.
- \[X\] says that the paths (y;l,𝐦,R) are paths on which the functions have the same values as on 𝒬. Here 𝒬 is the set of *all* paths with these values, so they belong to 𝒬.
- [X, 3.1] fixes a special ω. The proof of [X, Proposition 3.3] uses only c_\*=min(ε₅,ε₆,ω)/8 and Theorem 2.1 for this ω. So every ω ∈ (0,1) is allowed.
- [X, Theorem 2.1] is stated and proved for every d ≥ 1. [C, Proposition 3] holds for every d ≥ 1 and 0<δ₀ ≤ δ, and here δ₀=β ≤ δ. The equation d=2p+2 is not used in [X, 3.2–3.4].
- T₀ does not depend on the functions; see F8.
- (3.6) is [X, Lemma 3.1(b)] for i=u and i=v, with v ≤ 4N₀ ≤ 5N₀.
- The distances ≥ c₂/3 follow from |y_u−p_{e_{u+1}}| ≥ c₂−Cr and |p_𝐦−p_{e_{u+1}}| ≤ Cr, and in the same way on the right.

### (d) 3.6: the tuples

*Exhaustion.* If Case I fails, then for some general tuple the pairs with dist ≥ ϱ^{b₀} have mass <ϱ^{11ω}. So those with dist<ϱ^{b₀} have mass ≥ ϱ^{10ω}−ϱ^{11ω} ≥ ϱ^{11ω}. This is Case II.

*General tuples.* The spaces in the definition have dimension ≤ p+1. So the violating pairs have mass ≤ Cν₁^β=Cϱ^{40ω} ≤ ϱ^{30ω}, and the general tuples in 𝖣₁ have mass ≥ (ϱ^{11ω}/2)^{p+1} ≥ ϱ^{12(p+1)ω}. No condition on y⁰ is needed, since |y⁰−p_𝐦| ≥ c₂/3.

*Case I.* The mass is ≥ ϱ^{12(p+1)ω+11ω} ≥ ϱ^{13(p+2)ω}, and the wedge product is ≥ cν₁^pϱ^{b₀} ≥ ϱ^{2b₀}.

*Case II.* The set where 𝒱(x) does not exist or where the conclusion of Lemma 2.1(b) fails has measure ≤ ϱ^{20ω}+Cϱ^{40ω}<cϱ^{11ω}. So there is a point x as claimed. If l=dim 𝒱(x) ≤ p+1, then ϱ^{20·3^{d+2}ω} ≤ θ_l ≤ μ(𝒱(x)^{[Cϵ_l]}) ≤ Cϵ_l^β, a contradiction. So dim 𝒱(x)=p+2, and 𝒱(x)=𝖫 up to ϵ°. Hence (T3) holds with Z=𝒱(x). The wedge product is ≥ cν₁^p ≥ ϱ^{Q₁ω} for Q₁>40p/β.

*Independence of 𝐦.* Z is an element of one list of Lemma 2.1 for (Λ,μ); this list does not involve 𝐦 and has ≤ ϱ^{−Q₁ω/8} elements. One case, and one Z, occurs on a set of measure ≥ ϱ^{10ω+Q₁ω/8}/3 ≥ ϱ^{Q₁ω/4}. Fubini's theorem on the product of this set with the space of the tuples gives one tuple that is good for a set of measure ≥ cϱ^{Q₁ω/4+13(p+2)ω} ≥ ϱ^{Q₁ω/2}. The right tuple is then chosen for the smaller set 𝖥₀; the left one remains good. So ν(𝖥₁) ≥ ϱ^{Q₁ω}. The values r₀, r₀′ are the same for all 𝐦 ∈ 𝖥₁.

(T2) and (T3) are correct, with F1 and F2.

### (e) 3.7 and Lemma 3.2

*Dimensions.* dim 𝔳_i(g)=r₀ and dim 𝔫_i(g′)=r₀′ for all words g, g′, since the vectors 𝐯(y⁰),…,𝐯(y^{r₀}) are independent by (T2) and Ad(g^{-1}) is invertible. The bound r₀ ≥ p is sharp: if Λ lies in a round p-sphere, then the chords on the left side lie in one p-dimensional space, up to errors Cr^{v−u}.

*Change under a step.* (3.7) is the multiplicativity of Ad, and 𝔳_i(g)=𝐯(y_i)∧W because g̃^{-1}𝐯(y⁰) is a multiple of 𝐯(y_i).

*(3.8).* With a_j=z_j−z₀, (T2) gives |a₁∧⋯∧a_{r₀}| ≥ cϱ^{2b₀}, hence |Σ_jc_ja_j| ≥ cϱ^{2b₀}|c| by Cramer's rule. (1.1) at 𝗉 and (1.2) for g^{-1} then give |L_{x\*}Ad(g^{-1})W₀| ≥ cr^{−(i−u)}ϱ^{2b₀}|c| with x\*=p_𝐡, and |L_{x\*}| ≤ C. This needs i<v, so that 𝐡≠1 and |x\*−q_g| ≥ c₂/2. There is no loss that grows with the length of g. On the other side one needs i′>u.

*(3.9).* In the identity before (3.9) the difference of the two products, divided by |y⁰−𝗉|²|y^j−𝗉|², is exactly 2λ⟨z_j−z₀,ζ−ζ̄⟩ plus terms of order λ² and λ³ (`exact_identities.py`). The remainder O(1) is smaller than r^{−(v−u)}ϱ^{1/2}, since v−u ≥ N₀−3K_\*. For W₀′ one uses the pairs (x⁰,x^l), both from 𝖣′(𝐦).

*(a)* The product of (3.9) and the two bounds (3.8) is Cr^{−(i′−i)}ϱ^{1/2−4b₀}, and r^{i′−i} is the factor in the definition of ⊥_h. *(b)* The loss is r^{−2a−(v−i)} ≤ r^{−3L} ≤ ϱ^{−3/100}, so the bound is ϱ^{1/2−2b₀−3/100}. *(c)* 𝔅(𝐯(y_i),w₁)=Σ_jc_j|y⁰−y^j|² is an identity, because g̃ preserves 𝔅. The bound follows from (3.8) with ϱ^{Q₁ω}, which is allowed since r₀=p.

### (f) Section 4

*Families.* The width ϱ^{b^{(j)}} gives ϵ°=ϱ^{4b^{(j+1)}}, because b^{(j+1)}=(4D)^{−D}b^{(j)}/32. A list has ≤ Cϱ^{−3^Dc^{(m)}} elements, so c_♯=C(d)c. Auxiliary families are defined in the same way, and all statements of Section 4 hold for them.

*Lemma 4.1, what the linear maps depend on.* This is the point where Lemma 2.1(b) could be misused; it is not.
- (R1), first step: T depends only on (h,g′). Second step: T′ depends only on (g,h). For a ≤ a′ the widths used are b^{(2a)} → 4b^{(2a+1)} ≥ b^{(2a′+1)} → 4b^{(2a′+2)}. For a>a′ the order is reversed, and b^{(2a′+2)} ≥ b^{(2a)}.
- (R2): T depends on h and on one of the ≤ Cϱ^{−3^Dc^{(a)}} values of 𝒱′. The loss r^{−2s} is covered by 4b^{(2a+1)}−2σ ≥ b^{(2a+2)}.

*Lemma 4.1, exceptional sets.* The spaces exist outside sets of measure ≤ Cϱ^{c^{(0)}}, (R1) fails on sets of measure ≤ Cϱ^{2c^{(0)}}, and (R2) on sets of measure ≤ ϱ^{c^{(1)}}. There are at most (10⁴k/σ+1)² pairs of times and (m+1)² pairs of levels. This number depends only on d and β. As c^{(0)} ≥ 5c, the union has measure ≤ Cϱ^{5c} ≤ ϱ^{3c}. For i=u the word space is one point of mass 1, and nothing changes. The case i=i′ is included; it is used in (6.1).

*Persistent steps.* Along a block dim 𝒱^k increases at most D−1 times and dim 𝒩^k decreases at most D−1 times. So at most 2D−2 of the m=2D steps are not persistent, and there is a first persistent one. With m=2D−2 this counting would fail. Blocks lie in the open interval (u,v), so t>u and t+s<v. The first persistent time is ≤ u+2ℓ, the last one is ≥ v−2ℓ, and consecutive ones differ by at least s and by less than 2ℓ.

*Lemma 4.2.* For fixed g, g′ and step there are ≤ ϱ^{−2c_♯−c} ≤ ϱ^{−3c_♯} classes. Classes of measure <ϱ^{4c_♯} have total measure ≤ ϱ^{c_♯}, and c_♯>2c. The position k of the step in the block is the same for 𝐦 and 𝐦₁, so 𝒱_t (a function of g and k) and 𝒩_t⁺ (a function of g′ and k) also agree. Hence all four spaces in (4.1) are the same for 𝐦₁. The word h belongs to H_t(𝐦).

*Proposition 4.3, from "many h" to Λ²B.* (4.1) for all 𝐦₁=gh₁g′ gives Ad(g_k)𝒳=𝒳 up to Cr^{−4s}ϵ for g_k=h_kh_k′^{-1}. Then Lemma 1.3 puts 𝐯(P_k)∧𝐯(Q_k) into the Lie algebra that preserves 𝒳, and Lemma 1.2(a) puts all 𝐯(P_j)∧𝐯(P_k) into it. Lemma 1.5(b) is the quantitative form, used with ν=r^{3s}=ϱ^{3σ}. All steps are correct; see also Section 5.

- *Common smaller sphere.* This is excluded by the choice of the words: |𝐯(P₁)∧⋯∧𝐯(P_{p+2})| ≥ ϱ^{4C₁c_♯}. This is possible because (3.1) covers all subspaces of dimension ≤ p+1. The four fixed points of two maps may be concyclic; Lemma 1.2(a) and Section 5 allow this.
- *Why dim B=p+2.* By (3.1) one can always choose p+2 independent vectors 𝐯(p_{h_k}). One cannot promise p+3, because a round p-sphere may carry all the mass. If 𝒱_t is invariant under a larger algebra, this does no harm. A smaller B would not suffice in Lemma 1.4, where B⊕E and B+B₁ need dimension ≥ 2p+3.
- *Uniqueness.* B_t is not unique, for example if 𝒱_t is invariant under a larger algebra. It need not be: by Lemma 1.5(c) the number a_t, and for a_t=0 also e_t, is the same for all admissible B.
- *Measurability.* There is no problem. 𝖥₁ is a finite set of words, and Sections 5–7 use B_t(𝐦) only for one fixed 𝐦 and its class H_t(𝐦) or 𝖦. The one place where a dependence on 𝐦 could spoil Lemma 2.1(b) is Section 5, Step 1; there U is chosen as a function of x_t and 𝒱_t only.
- *(i).* x_t=h(x_{t+s}) and |x_{t+s}−q_h| ≥ c₂/3 give |x_t−p_h| ≤ Cr^s, so dist(𝐯(x_t),B_t) ≤ Cϱ^{σ−4C₁c_♯} ≤ ϱ^{σ/2}.

*4.3, types.* The transport is right: n(hB_t⁺) ≥ cr^{2s}n(B_t⁺) and ι(hB_t⁺,Ad(h)𝒱_t⁺) ≤ Cr^{−4s}ι(B_t⁺,𝒱_t⁺). So (hB_t⁺,𝒱_t) has the type of (B_t,𝒱_t) by Lemma 1.5(c).

## 4. Other steps that were derived again

- *3.1.* [C, Lemma 1] with j=p−1 and some α ∈ (8α₀/9,α₀) covers all subspaces of dimension ≤ p+1, degenerate ones included, with the bound Cw^{α/8}. As α/8>α₀/9=β, this is (3.1). Moreover β<α₀ ≤ δ.
- *3.4.* 𝒞(h) belongs to one fixed list for 𝖶_{s₁}, so "(j,j′) is a linking pair" is a function of 𝒞(h_j), w, 𝒞(h_{j′}), and its range is (j,j′+s₁].
- *Mirror image.* Under g ↦ g^{-1} the pairs 𝒱_t ↔ 𝒩_t⁺ and B_t ↔ B_t⁺ are exchanged. The lists for 𝒱 have the even widths and those for 𝒩 the odd ones, so the symmetry is not literal; but only the smallness of the widths is used.
- *Interface with Sections 5–7.* The following uses agree with what Sections 3 and 4 prove: (5.1) (𝔳_t ⊂ 𝒱_t), Lemma 5.2 (Lemma 3.2(c)), Lemma 5.3 (the lengths of the lists in 4.1, and c_♮′ ≥ 5c_♯′/β), (6.1)–(6.3) ((R1), also for i=i′ and for distances ≤ 2ℓ), (6.4) (relation (4.1)), 6.4 (Lemma 3.2(b) and its mirror image), Lemma 7.1 (Lemma 4.2 with 𝖿_t=𝒞(h_j), and Proposition 4.3(iii)), Claim 2 (existence of the four blocks, 2ℓ₂ ≤ s₁).
- *General points.* No constant is used before it is chosen. The only smallness condition that is used but not stated is the one in F6. Apart from F1, the only sentence that says more than is proved is the one in F9; it is in the introduction.

## 5. A second derivation of Proposition 4.3

Let H ⊂ 𝖶_s, ν_s(H) ≥ ϱ^{4c_♯}, h ∈ H, c≪σ. Constants C may depend on Γ, exponents depend only on d and β. *Claim:* there are words h₁=h,h₂,…,h_{p+2},h₁′,…,h_{p+2}′ in H such that the maps g_k=h_kh_k′^{-1} are loxodromic, with attracting and repelling fixed points P_k and Q_k, and for B=span(𝐯(P₁),…,𝐯(P_{p+2})) we have dim B=p+2, n(B) ≥ ϱ^{C(d,β)c_♯}, dist(𝐯(p_h),B) ≤ r^sϱ^{−C(d,β)c_♯}, and

(5.1) ι(B,𝒳) ≤ ϱ^{−Q₂′σ}ϵ, Q₂′=Q₂′(d),

whenever 𝒳,𝒳′ ⊂ 𝔤 have the same dimension and 𝒳=Ad(h̄)𝒳′ up to ϵ for all h̄ ∈ H. For H=H_t(𝐦) this gives (i), because |x_t−p_h| ≤ Cr^s, and (iii) with N=1; (ii) follows as in the text. For B_t⁺ exchange h̄ and h̄^{-1}, p and q, 𝒳 and 𝒳′.

**Step 0: choice of the words.** Let ϑ=ϱ^{8c_♯/β}; then r^s=ϱ^σ ≤ ϑ^{p+8}. Let h₂,…,h_{p+2},h₁′,…,h_{p+2}′ be independent with the law ν_s|\_H/ν_s(H). We want

 dist(𝐯(p_{h_{k+1}}),span(𝐯(p_{h₁}),…,𝐯(p_{h_k}))) ≥ ϑ, |p_{h_k′}−p_{h_j}| ≥ ϑ, |p_{h_k′}−p_{h_j′}| ≥ ϑ (j<k), |q_{h_k′}−q_{h_k}| ≥ ϑ.

By (3.1), for subspaces of dimension ≤ p+1 and for balls, each condition fails with probability ≤ Cϱ^{−4c_♯}ϑ^β=Cϱ^{4c_♯}. So almost all choices are good. (3.1) is used only here.

**Step 1: the maps g_k by perturbation of a map of rank one.** Let h̄(x)=p+λOJ(x−q), and let h̃ be its lift (1.1). From h̃𝐯(x)=|h̄′(x)|^{-1}𝐯(h̄x) and 𝐯(p+λz)=𝐯(p)+λD_pz+λ²|z|²𝐨 one gets, for ω=(ω′,ω_{d+1},ω_{d+2}), the exact formula (with 𝐨=(0,1,0) as in the proof of Lemma 3.2)

(5.2) h̃ω=λ^{-1}𝔅(ω,𝐯(q))𝐯(p)+D_pO(ω′−ω_{d+2}q)+λω_{d+2}𝐨.

So h̃ is a map of rank one up to an error of norm ≤ C. The inverse has the data (q,p,λ,O^{-1}). Let h=h_k, h′=h_k′, g=hh′^{-1}. By (5.2)

 g̃=A₀+E, A₀ω=σ₀𝔅(ω,𝐯(p_{h′}))𝐯(p_h), σ₀=|q_h−q_{h′}|²/(λ_hλ_{h′}), ‖E‖ ≤ Cr^{−s}.

A₀ has the eigenvector 𝐯(p_h) with the eigenvalue Λ₀=σ₀|p_h−p_{h′}|² ∈ [cr^{−2s}ϑ⁴,Cr^{−2s}] and the kernel 𝐯(p_{h′})^⊥. Let ω ↦ π(ω)𝐯(p_h) be the projection to R𝐯(p_h) along this kernel; so |π(ω)| ≤ Cϑ^{−2}|ω|. The equation g̃(𝐯(p_h)+ξ)=z(𝐯(p_h)+ξ) with 𝔅(ξ,𝐯(p_{h′}))=0 is equivalent to

 z=Λ₀+π(ω₁), ξ=z^{-1}(ω₁−π(ω₁)𝐯(p_h)), ω₁=E(𝐯(p_h)+ξ).

By the contraction principle it has a solution with |z/Λ₀−1|,|ξ| ≤ Cr^sϑ^{−6}. As z>1 and 𝔅(ω,ω)=𝔅(g̃ω,g̃ω)=z²𝔅(ω,ω) for ω=𝐯(p_h)+ξ, this vector is isotropic. Its last coordinate is not 0, so it is a multiple of some 𝐯(P), and g̃𝐯(P)=z𝐯(P) means g(P)=P and |g′(P)|=z^{-1}<1. So g is loxodromic, |P−p_h| ≤ Cr^sϑ^{−6}, and its multiplier t=z^{-1} is in [cr^{2s},Cr^{2s}ϑ^{−4}]. The same argument for g^{-1}=h′h^{-1} gives |Q−p_{h′}| ≤ Cr^sϑ^{−6}.

So the 2(p+2) points P_k,Q_k have mutual distances ≥ cϑ, |𝐯(P₁)∧⋯∧𝐯(P_{p+2})| ≥ cϑ^{p+1}, and n(B) ≥ c|P₁−P₂|² ≥ cϑ², because 𝔅(𝐯(P₁)+𝐯(P₂),𝐯(P₁)+𝐯(P₂))=2|P₁−P₂|². This proves the first claims. Put ν=r^{3s}=ϱ^{3σ}; all these quantities and all t_k are ≥ ν, and t_k ≤ ½.

**Step 2: spectral projections.** For X ∈ 𝔤 let ι_X be the maximum of dist([X,ω],𝒳) over the unit vectors ω ∈ 𝒳. Then ι_{X+Y} ≤ ι_X+ι_Y, ι_{xX}=|x|ι_X for x ∈ R, and by the Jacobi identity

(5.3) ι_{[X,Y]} ≤ C(|X|ι_Y+|Y|ι_X).

If ϵ ≥ 1, (5.1) is trivial. Let ϵ<1, g=g_k, A=Ad(g), t=t_k, P=P_k, Q=Q_k. For a unit vector ω ∈ 𝒳 there is ω′ ∈ 𝒳′ with |ω−Ad(h_k′)ω′| ≤ ϵ. So dist(Aω,𝒳) ≤ ϵ₁:=Cr^{−2s}ϵ.

Let N={𝐯(P),𝐯(Q)}^⊥. The norm |x𝐯(P)+y𝐯(Q)+n|′²=x²+y²−𝔅(n,n), n ∈ N, on V is comparable with the Euclidean norm up to factors Cν^{−2}. In the norm that it induces on 𝔤=Λ²V, A is the orthogonal sum of t^{-1} times an isometry on 𝐯(P)∧N, an isometry on R𝐯(P)∧𝐯(Q)⊕Λ²N, and t times an isometry on 𝐯(Q)∧N. So ‖(z−A)^{-1}‖ ≤ R:=Cν^{−C} for |z|=t^{1/2} and for |z|=t^{−1/2}. For these two radii ρ let Π(ρ)=(2πi)^{-1}∮_{|z|=ρ}(z−A)^{-1}dz. Then

(5.4) dist(Π(ρ)ω,𝒳) ≤ 2ρR²ϵ₁ *for unit vectors ω ∈ 𝒳.*

*Proof of (5.4).* If ϵ₁R>½, use |Π(ρ)ω| ≤ ρR. Let ϵ₁R ≤ ½ and let A_𝒳 be A followed by the orthogonal projection to 𝒳, restricted to 𝒳. For v ∈ 𝒳 (complexified) |(z−A_𝒳)v| ≥ (R^{-1}−ϵ₁)|v| ≥ |v|/(2R). So v=(z−A_𝒳)^{-1}ω exists, |v| ≤ 2R, and (z−A)^{-1}ω=v+(z−A)^{-1}(Av−A_𝒳v) has distance ≤ R·ϵ₁·2R from 𝒳. Integrate over the circle. ∎

As [𝐯(P)∧𝐯(Q),·]=|P−Q|²(1−Π(t^{−1/2})−Π(t^{1/2})), we get

(5.5) ι_{𝐯(P_k)∧𝐯(Q_k)} ≤ Cν^{−C}ϵ *for all k.*

**Step 3: an identity.** Let j≠k, a=𝐯(P_j), b=𝐯(Q_j), c=𝐯(P_k), e=𝐯(Q_k), τ=𝔅(a,b), X=a∧b, Y=c∧e, ⟨·,·⟩=−𝔅 on {a,b}^⊥. Write c=c₁a+c₂b+c′, e=e₁a+e₂b+e′ with c′,e′ ∈ {a,b}^⊥, and w₁=c₁e′−e₁c′. Then

 a∧w₁=(ad X)(ad X+τ)Y/(2τ²), c′∧e′=Y−(ad X)²Y/τ²−(c₁e₂−c₂e₁)X,

(5.6) |w₁|²(a∧c′)=⟨c′,w₁⟩(a∧w₁)−c₁[c′∧e′,a∧w₁],

(5.7) |w₁|²=2c₁e₁𝔅(c,e)=2|P_k−Q_j|²|Q_k−Q_j|²|P_k−Q_k|²/|P_j−Q_j|⁴ ≥ ν⁶/8.

*Proof.* ad X is τ on a∧{a,b}^⊥, −τ on b∧{a,b}^⊥ and 0 on RX⊕Λ²{a,b}^⊥; this gives the first line. As (c′∧e′)a=0, [c′∧e′,a∧w₁]=a∧(⟨c′,w₁⟩e′−⟨e′,w₁⟩c′), and (5.6) follows. From 𝔅(c,c)=𝔅(e,e)=0 one has ⟨c′,c′⟩=2c₁c₂τ, ⟨e′,e′⟩=2e₁e₂τ, and ⟨c′,e′⟩=(c₁e₂+c₂e₁)τ−𝔅(c,e). Insert this into |w₁|²=c₁²⟨e′,e′⟩+e₁²⟨c′,c′⟩−2c₁e₁⟨c′,e′⟩, and use c₁=𝔅(c,b)/τ, e₁=𝔅(e,b)/τ. ∎

So a∧c=c₂X+a∧c′ is obtained from X and Y by three brackets and by linear combinations with coefficients ≤ Cν^{−C}. By (5.3) and (5.5)

(5.8) ι_{𝐯(P_j)∧𝐯(P_k)} ≤ Cν^{−C}ϵ *for all j≠k.*

There is no case distinction here. In particular the four points may be concyclic.

**Step 4: end.** By |𝐯(P₁)∧⋯∧𝐯(P_{p+2})| ≥ ν an orthonormal basis of B is a combination of the 𝐯(P_k) with coefficients ≤ C/ν. So ι(B,𝒳) ≤ Cν^{−2}max_{j<k}ι_{𝐯(P_j)∧𝐯(P_k)} ≤ Cν^{−C}ϵ, and ν=ϱ^{3σ}. This is (5.1). ∎

*What the second derivation shows.* Proposition 4.3 is confirmed by an independent route. (5.1) holds for all ϵ, so F6 disappears if one uses it. The number p+2=dim B comes only from the range of (3.1) in Step 0.

## 6. Tests

*These are protections against misprints and wrong powers, and no part of a proof.* All programs and outputs are in the folder `checks/gap-above-obstruction-2`.

- `exact_identities.py`, exact rational arithmetic, 140 configurations with d=3,5,7,8,10, among them collinear, concyclic and coplanar points: (1.1), (1.2), the identity before (3.9) with its exact remainder, the identity of Lemma 3.2(c), and all identities of Step 3. All correct.
- `second_derivation_step0.py`: (5.2), its invariance and its inverse, exact, 72 cases. Eigenvalue and fixed points of g=hh′^{-1} for r^s=10^{−14},…,10^{−30}: the constants stay bounded.
- `second_derivation.py`: (5.4) in 5184 cases, no violation. ι(B′,U)/defect ≤ 0.38 for random subspaces and for perturbations of size 10^{−2},…,10^{−8} of invariant ones.
- `rigidity.py`, `rigidity_local.py`: I looked for subspaces U with small defect max_k dist(Ad(g_k)U,U) and large ι(B,U). Gradient ascent (d=5,7,8) found ratios ≤ 2.7; its maxima have a defect of order 1, so it says nothing about small defects. The linearised problem at invariant subspaces (92 cases) covers these: the kernel of the defect map is always contained in the kernel of the ι-map, and the largest constant is 5.6. No sign of a counterexample.
- `bad_window_data.py`: artificial data that satisfy (3.5), 260 digits, d=5,7,8, r=10^{−2},10^{−4},10^{−7}. The constants in Lemma 3.2(a), (c) stay ≤ 1.3 and the one in (3.8) stays ≥ 0.4. So there is no sign of a wrong power of r.
- `constants_table.py`: the 110 inequalities behind the table in 3(a), for explicit numbers. All true.
- `windows.py`: splittings, ranges ≤ 2L and the three windows by complete enumeration, 347487 configurations, all correct. A persistent step exists for m=2D and need not exist for m=2D−2.

*Simple examples that show that the hypotheses are needed.* A relation 𝒱=Ad(h)𝒱⁺ for one word h says nothing about 𝒱, as 𝒱⁺ is arbitrary; so the "few values" of Lemma 4.2 are essential. If (3.1) failed for a subspace of dimension p+1, all points p_{h̄} could lie near one (p−1)-sphere, and Proposition 4.3 would give only dim B=p+1.

## 7. What this report does not cover

- Sections 0, 1, 2 and 8, the corollaries and the author's text for the problem sheet were read, but not audited beyond what is said above. Sections 5–7 were followed only for the interface.
- The statements of [X], [D3], [C] and of the literature behind them (sum-product theorems, Balog–Szemerédi–Gowers, Hadfield) were taken as given.
- No search of the literature was made.
- I have not seen the program `check_above.py`, which 8.5 of the text mentions.
