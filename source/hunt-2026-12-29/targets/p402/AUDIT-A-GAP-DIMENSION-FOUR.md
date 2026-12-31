*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026, that had no part in writing the text. No human has checked it. The object is the first version of `NOTE-GAP-DIMENSION-FOUR.md` (Sections 1 and 2). [D3] is `NOTE-GAP-DIMENSION-THREE.md`, [C] is `NOTE-SPHERES-OF-HALF-DIMENSION.md`, [E] is `NOTE-EVEN-DIMENSIONS.md`, [O] is `NOTE-GAP-ODD-DIMENSIONS.md`, [U] is `NOTE-ODD-DIMENSIONS.md`, ALLDIM is `NOTE-EVERY-DIMENSION.md`, P402 is `NOTE.md`, all in this folder. The findings 1 to 7 are corrected in the published version (in 7(i) the missing sum is added; the parts that are not used stay, and for 7(ii) the text now says so); 8 asks for no change. sha256 of the original report: d89562a3f8843cf53236322c42bc11647af6e77dd3fdf07e6e7040061cf734c0.*

# Audit A of `NOTE-GAP-DIMENSION-FOUR.md`: Sections 1 and 2

Audited version: the first version of `NOTE-GAP-DIMENSION-FOUR.md`, sha256 35fae4a0…f1cc, with the program `check_d4.py`, 89dc3518…0c7; the hashes of the notes that it uses agree with the header of the text. Line numbers (l.) refer to this first version. I did not look for reports of other readers.

## 1. Result

**Part A as a whole: VALID WITH MINOR FIXES.** I found no gap and no false statement. All proofs of Sections 1 and 2 were re-derived by hand in three passes. Theorem 2.1 and its new core, Lemma 2.4, are correct as stated. For Lemma 2.4 there is a second derivation in Section 5 below. The fixes are eight points of wording (Section 2). None of them changes a statement, an exponent or a later use.

| Statement | Lines | Verdict |
|---|---|---|
| (1.1), (1.2), (1.3) | 51–71 | VALID (see finding 4) |
| Lemma 1.1 (a)–(d) | 61–71 | VALID |
| 1.3, two subspaces and a reflection ([O, Lemma 4]) | 73–75 | VALID |
| Lemma 1.2 | 77–90 | VALID |
| 1.4: H_w, w-free pairs, (1.6), (1.7) | 92–98 | VALID |
| Lemma 1.3 (a)–(c) | 100–105 | VALID (see finding 5) |
| (1.8), (1.9), Lemma 1.4 (a), (b) | 107–117 | VALID (see finding 3) |
| Lemma 1.5 (a), (b) | 119–127 | VALID (see findings 3, 7) |
| Lemma 1.6 | 131–133 | VALID |
| Lemma 2.2 | 155–190 | VALID (see finding 6) |
| Lemma 2.3 | 195–197 | VALID |
| (2.5), (2.6) | 199–203 | VALID |
| Lemma 2.4 | 205–235 | VALID (see finding 7) |
| Theorem 2.1 (with the proof in 2.4) | 145–149, 237–245 | VALID WITH MINOR FIXES (see findings 1, 2) |
| **Part A** | 41–245 | **VALID WITH MINOR FIXES** |

## 2. Findings

All are minor: the argument is right, a phrase is missing or inexact.

1. **2.4, l. 237–245: the constant C₀ grows.** Lemmas 2.2–2.4 are applied to ν^♮ and P^♮ (which live in larger balls), to boxes with sides up to C, and to combined factors with norms in [C₀^{-k},C₀^k]. So they are used with a larger constant than C₀. This is harmless, because k,ε₅,ε₆ do not depend on C₀, but it is not said. *Add at the beginning of 2.4:* "Let C₀′ ≥ C₀ depend only on C₀,d,k and be so large that all vectors and boxes that occur lie in B(0,C₀′) and all products of at most k of the X_j have norms in [1/C₀′,C₀′]. We use Lemmas 2.2–2.4 with C₀′ in the place of C₀; this changes M₀ only."
2. **2.4, l. 245: choice of ζ,ζ′.** "ζ,ζ′ (depending on the X_j)" is too vague for the independence of the three events. *Replace by:* "ζ a Borel function of (X₁,…,X_i) and ζ′ one of (X_{k−i′+1},…,X_k)". (Or define the first and the third event by "the supremum is ≥ ½ϱ^{ω/4}". The suprema are attained and upper semicontinuous in the matrices, since B,B̃ are compact.)
3. **1.5, Lemmas 1.4 and 1.5, l. 117 and 125: (1.8) alone is not enough.** The proofs need w^{2ω₁} ≤ 𝗁^{4000}/16 and 4𝗁^{-4000}w^{2ω₁} ≤ w^{ω₁} (Lemma 1.4), w^{ω₁} ≤ 𝗁^{200}/16 and 4𝗁^{-200}w^{ω₁} ≤ w^{ω₁/2} (Lemma 1.5). These do not follow from (1.8) if 𝗁 is close to 1. They hold for w small, uniformly in 𝗁: if 𝗁^{100} ≤ 1/16, they follow from (1.8); otherwise 𝗁 is bounded below by an absolute constant, and small w is enough. In the application 𝗁→0. *Add after (1.8):* "Here 'small' does not depend on 𝗁."
4. **(1.2), l. 57:** the conditions γ≠1, x,y≠q_γ and γx,γy ∈ B₀ are not stated. They hold wherever (1.2) is used.
5. **Lemma 1.3(c), l. 103:** S, r and ẽ are used before they are introduced (3.1, 3.2). *Add:* "(notation of 3.1 and 3.2; only ‖ẽ‖‖ẽ^{-1}‖ ≤ Cr^{-2} is used)".
6. **What is taken from [E] and [U].** (i) l. 149: the growth argument of [E, Proposition 1] is not used "up to its Step 3". The first paragraph of its Step 4 (the pairs 𝒫 and the sets 𝖳(a,b)) is used too, as l. 177 says; the header (Steps 1–4) is right. (ii) Header, l. 9: [U] is not used "only for the corollaries and for the history". The tool [E, (T6)] of Lemma 2.2 is [U, Proposition 3.1], with its proof in [U, Section 3], so Theorem A depends on it. *Add this to the header and to 8.2(c).*
7. **Parts that are not used.** (i) Lemma 1.5(b) is used nowhere in the text; only (a) is used (l. 508, 552–556). It is correct, but its proof does not mention the sum over ≤ 4𝗁^{-200} pairs. Delete (b) or add this. (ii) 2.3, l. 219 and 229: the inequality |Z_i| ≤ C|Z_{i+1}| of (2.9), and with it the extra step that gives m ≥ 1, is correct but not used later. Both can be deleted.
8. **Notation.** β is η/3 in Section 1 and a bilinear form in Lemma 2.4; ε is given in Theorem 2.1 and equal to ε₃² in Lemma 2.4; A and K have several meanings. No confusion arises in a proof.

## 3. Section 1, step by step

**(1.1).** δ ≥ η gives the first bound. The second one is [D3, Lemma 1(a)], whose proof does not depend on the dimension: the Gram determinant of 𝐯(x₁),𝐯(x₂),𝐯(x₃) for 𝔅 is 2|x₁−x₂|²|x₂−x₃|²|x₁−x₃|², and it is O(ϵ²) if the three vectors are within ϵ of S₁, dim S₁ ≤ 2 (all 3×3 minors are O(ϵ)). So S₁^{[ϵ]} lies in two balls of radius 2(C₀ϵ)^{1/3}, and its measure is ≤ Cϵ^{δ/3} ≤ Cϵ^β.

**(1.2).** By [D3, (1.6)(ii)] F(x,R_{x−y}U) ⊂ 𝕊(y,x;U), also 𝐯(y) ∈ 𝕊(y,x;U), and the dimensions agree. The second identity is (1.6)(i) together with γ̃𝐯(x) ∈ R𝐯(γx). "Hence" follows from both; it even holds as an identity of matrices.

**(1.3).** A vector of 𝕊(y,x;U) is D_yu+s′𝐯(y)+s(D_yz+𝐨), z=J(x−y). If it is within ϵ′ of D_yh, the coefficient at 𝐨 gives |s| ≤ Cϵ′, and then |h−u| ≤ C(1+|z|)ϵ′. The basis (𝐯(y),D_yh_ν,𝐨) has determinant ±1 and bounded entries, so its condition number is bounded.

**Lemma 1.1.** (a) The map that sends l_x,l_y to 𝐯(x),𝐯(y) and is the identity on the complement differs from the inclusion L→R⁶ by ≤ Cϵ; so dim L°=j+2 and d(L,L°) ≤ Cϵ. The functional 𝔅(𝐯(y),·) has the value |x−y|² ≥ c₁² at 𝐯(x), so its kernel in L° is R𝐯(y)+D_yU with dim U=j. Uniqueness: ω=f+s𝐯(x) with |s||x−y|²=|𝔅(𝐯(y),ω)| ≤ Cϵ. (b) Both directions hold; the second one is (1.3) after D_{y′}h is replaced by D_yh. (c) l=P_LD_yt satisfies |P_{B^⊥}l| ≥ cσ/4, so σ₀ ≥ c′σ, and dist(ω,S₁) ≤ ϵ+2ϵ/σ₀. The vector f is a singular vector of P_{B^⊥}|\_L for the largest singular value. It is a function of (L,B) alone, by a fixed choice if the value is multiple; so S₁ depends on L and B only. (d) dim B^⊥=2, so s₃=s₄=0 and S₁=A∩B; s₂ ≥ c by the min–max principle, because |P_{dir(B,y)^⊥}h| ≥ √3/2 for the unit vectors h of dir(A,y).

**1.3 (two subspaces and a reflection).** Compared word by word with [O, Lemma 4] (`NOTE-GAP-ODD-DIMENSIONS.md`, l. 81): same statement, same proof. Re-derived:
- P_{N^⊥}P_{R_eN}=−2ab e₂f₁^T and P_{(R_eN)^⊥}P_N=−2ab f₂e₁^T, so d(N,R_eN)=2ab.
- *All four lines.* gu₂=Av₂, gv₂=A^Tu₂, gv₁=B^Tu₁, gu₁=Bv₁ are within ϵ of Re₂, Rf₁, Re₁, Rf₂. With 2ae=e₁−f₁ or 2be=e₂−f₂ the error is 2√2ϵ/(2ag) ≤ 2ϵ/g.
- *Multiplicity.* If the largest singular value g of A is multiple, then g ≤ ϵ, because A is within ϵ of a matrix of rank one. Then (i) is trivial.
- *g=1* is allowed. For l=1 and N ⊥ N₂ both solutions R(v₁±v₂) are in the list. For g>0 all four members of 𝔤(N,N₂) have dimension 1.
- The proof is valid for all 1 ≤ l<d, so for l=1,2 and d=4.

**Lemma 1.2.** (1.6)(iv) of [D3] with (w,y,x) → (x,y′,y) gives R_{x−y′}R_{x−y}=R_{y′−y}R_e, so d(R_eN,N₂) ≤ ϵ with N₂=R_{y′−y}N′. (1.5) is the difference of two formulas (1.6)(iii).
- *g ≥ ϵ^{1/2}*: z−z₂ is within |z−z₂|·2ϵ/g ≤ Cϵ^{1/2}ς^{-1} of G₀, which is (i). G=F(y,G₀)+R𝐯(y′) depends on y,y′,N,N′ only.
- *g<ϵ^{1/2}*: |P_Ne| or |P_{N^⊥}e| is ≤ 2ϵ^{1/2}, which gives (iii) or (ii). Σ depends on y,y′,N only.
- *Second claim of (ii), (iii)*: the part of 𝐯(y′) orthogonal to F(y,N) can be as short as ς². This costs nothing: s times this part is within O(ϵ₁) of the orthogonal part of 𝐯(x), which has length ≥ c by [D3, (1.7)(iii)]. So Σ and 𝕊(y,x;N) are F(y,N) plus lines spanned by two vectors of length ≥ c/2 with a difference O(ϵ₁).

**1.4.** L ↦ μ(L^{[w]}) is upper semicontinuous, so H_w is compact, and the set of w-free pairs is open in {|x−y| ≥ c₂/5}. (1.7): L^{[2w]} contains x,y with |x−y| ≥ c₂/5>c₂/6, so L ∉ H_w can only mean μ(L^{[w]})<w^{ω₁}. This is a little more than (1.7) claims.

**Lemma 1.3.** The pigeonhole argument is 1 ≥ Nh−N²h²/32 with N=⌊2/h⌋+1, h=w^{ω₁}, a contradiction. Exponents: (a) β/4>2ω₁. (b) The intersections have measure ≤ Cw^{4β/15}, the number of pairs is ≤ 4w^{−1001ω₁}, 1001ω₁<β/900 and 4/15−1/900>1/10. (c) d(ẽL′,ẽL₀′) ≤ Cw^{3/4−1/100} ≤ w^{7/10}.

**Lemma 1.4 (μ×μ restricted to free pairs).** For d(Σ,Σ′) ≥ s the set Σ^{[ϵ]}∩Σ′^{[ϵ]} lies in one set L^{[3ϵ/s]}, dim L=3. Either it carries no free pair, or (1.7), applied to one free pair, gives μ(L^{[w/2]})<w^{ω₁}, and the free pairs in it have (μ×μ)-measure ≤ w^{2ω₁}. The widths are 3w⁵ in (a) and 3w^{3/2} in (b), both ≤ w/2. The counting argument needs only a measure of total mass ≤ 1, so it applies to μ×μ. **Lemma 1.5:** the widths are 3ϵ^{1/2} ≤ 3w⁴ and 3ϵ^{3/20} ≤ 3w^{6/5}. **Lemma 1.6:** if L ∈ H_w∖H_{w⁺}, the second condition of (1.6) holds at the level w⁺, so the first one fails. The sum is 2w^{-ω₁}(w⁺)^{2ω₁}=2(w⁺)^{3ω₁/4}. All sets that occur are Borel sets.

## 4. Section 2, step by step

### 4.1 Lemma 2.2 and [E, Proposition 1], Steps 1–4

*Order of the constants:* ε₁ → ε₀=ε₁/(4d) → (s,ε₄) from (T6) → ε₅=ε₄ → ε₃ → k₁ → ε₆ (one needs 2^{k₁}ε₆<ε₃/k₁) → M₀. The constant C∗ in ⪅ depends on s, hence on d,κ,ε₁, not on ε₃. In (T6) the numbers s,ε₄ do not depend on C₀. There is no circle.

*The sequence ν_j:* J_{j+1} ≥ J_j²/4 gives J_j ≥ 4(J₀/4)^{2^j}. This uses [D3, Lemma 8(ii)], whose proof is dimension-free, for ν_j^♭. From ν_j^♭ ≤ (2/J_j)ν_j′ one gets Q(ν_{j+1}) ≤ Cϱ^{−2ε₃}Q(ν_j). Since Q(ν_{k₁}) ≥ cϱ^d and ε₃k₁ ≥ d+1, some j<k₁ satisfies Q(ν_{j+1}) ≥ ϱ^{ε₃}Q(ν_j).

| Step in [E] | What its proof uses | Available here |
|---|---|---|
| 1 (structured set) | Q(ν′∗ν̌′) ≥ K₀^{-1}Q(ν′); Balog–Szemerédi–Gowers, Ruzsa, Plünnecke | yes, for ν′=ν_j^♭, with K₀=Cϱ^{−3ε₃} |
| 2 (many matrices) | mass ⪆ 1 of 𝖠′ under the full push-forward; Q(ν) ⪅ q | ν_j′(𝖠′) ≥ ½J_jν_j^♭(𝖠′) ⪆ 1; Q(ν_j) ⪅ q by the choice of j |
| 3 (scalars) | θ(𝒢₂) ≥ ϱ^{ε₄}, the condition (2.1), (T6), Lemma 30 of He | yes; 𝖠 ⊂ B(0,C), N(𝖠+𝖠) ⪅ N(𝖠), g̃^{±1} bounded |
| 4, first paragraph (𝒫, 𝖳(a,b)) | N(𝖠+t𝖠) ⪅ N(𝖠) for 0 ≤ t ≤ ϱ^{ε₀} | yes |

*Non-concentration of ν is really not needed.* It enters in [E] at three places only: in the bound of N(𝖠′∩B(x,r)), in the choice of the y_i in Step 4 (distance >ϱ^{c₆} from the span of the previous ones), and in Step 5 through q ⪆ ϱ^{p+ε/8}. None of them is used here. The choice of the y_i with *maximal* distances replaces the second one.

*Step 3 (choice of the y_i, box).* 𝒫 is finite, so the maxima exist. r₁ ≥ r₂ ≥ …, and |⟨a−b,e_i⟩| ≤ dist(a−b,span(y₁,…,y_{i−1})) ≤ r_i, so a−b ∈ B₁. |y₁∧⋯∧y_{p′}|=∏r_i, so N(𝖸) ⪆ ϱ^{dε₀}N(B₁), also for p′=0. All sides of B=Cg₀B₁ are in [ϱ,C]. This gives (a), because dε₀=ε₁/4. (b) follows because ν^♮ lives on G_{j+1}.

*Step 4 (descent).* All ν_l are deterministic. a_l(g) ≤ (2/J_{l−1})E a_{l−1}(gX_l^T) holds for each fixed g; then g=X_{j+1}^T⋯X_{l+1}^T is inserted, which is independent of X_l. The total loss is ≤ ϱ^{−ε₃}. X_{j+1}^T⋯X₁^T=(X₁⋯X_i)^T with i=j+1. For closed B the suprema are upper semicontinuous in g, so they are measurable.

(T6)=[U, Proposition 3.1] is quoted correctly, and its proof covers every d ≥ 1. The hypotheses hold with ε₅=ε₄, since ‖X^T‖=‖X‖.

### 4.2 Lemma 2.3

The proof works for all side lengths in [ϱ,C], also for r_i=ϱ: smoothing at scale ϱ enlarges B at most to CB, |φ̂| ≥ ½ on the bounded set that matters, and ‖F₁‖₂² ≤ Cϱ^{-d}Q(ν^♮) ≤ Cϱ^{-e}/|B|. The kernel in (z_i,t_l) has norm ≤ C(r_is_l)^{1/2}(1+Mm)^{-1/2} (Hilbert–Schmidt norm or Plancherel). Cauchy–Schwarz in the other variables gives the factor (|B||B̃|/(r_is_l))^{1/2}. Only the products r_is_l enter, so very different side lengths do no harm. H need not be conformal.

### 4.3 (2.5), (2.6), Lemma 2.4

(2.5): correct. Short second proof, with C_d=d: let z ∈ Z∖K, x=z/λ ∈ ∂K, f a support functional of K at x, D₀=K∩ker f, h the distance of x from ker f. By Brunn's theorem D₀ is the largest section parallel to it, so |K| ≤ 2h|D₀|, while |Z| ≥ |conv(D₀,±z)|=2λh|D₀|/d. So λ ≤ d|Z|/|K|. (2.6): correct; the proof even gives the exponent d−1 of L+1.

*Construction.*
- Independence: every 𝒢_i is a fixed set of values of (X₁,…,X_i), and 𝒴_i is a product of fixed sets of values of X_{i+1},…,X_ℓ. The index i of the stable step is deterministic, too. So the two events at the end are independent.
- Fubini: E_g P(𝒢^{(m)}∩𝒢(g)) ≥ ½ϱ^{a_{i+1}}P(𝒢^{(m)}), because 𝒢^{(m)} ⊂ 𝒢^{(0)}. Hence P(𝖦^{(m)}) ≥ ¼ϱ^{a_{i+1}}.
- Number of steps: cϱ^d ≤ |K^{(m)}| ≤ C, so m ≤ (d+1)/ε+1 including the extra step. A−(m+1) ≥ 1/ε, so the factor ϱ^{a_{i+1}/ε} absorbs the constants, and P(𝒢_i) ≥ ϱ^{a_i}.
- Z_i ⊃ B(0,ϱ): yes, by the summand B(0,ϱ); so K^{(m)} ⊃ B(0,ϱ/C₀) for all m.
- Order of factors: G_{i+1}=gG_i with g=X_{i+1}^T, ⟨gz,Y_{i+1}u⟩=⟨z,X_{i+1}Y_{i+1}u⟩=⟨z,Y_iu⟩. So Z(g^TY)=g^{-1}Z(Y) up to the truncation. The truncation is harmless, because all vectors G_iζ and their differences lie in B(0,C).
- (2.7), (2.8), (2.9) follow as written. The extra step (m ≥ 1) is needed only for |Z_i| ≤ C|Z_{i+1}|, which is not used afterwards.
- Case i=0: G₀=1, 𝒢₀ is one point, Z₀ is as constructed. Everything makes sense.

*Stable step.* If |Z_{i+1}|>ϱ^{−ε₃}|Z_i| for all i<ℓ, then |Z_ℓ| ≥ ϱ^{−ℓε₃}|Z₀| ≥ cϱ^{−2d−2+d}, which contradicts |Z_ℓ| ≤ C. (2.10): |K| ≥ cϱ^{dε+ε₃}|Z⁺| and dε ≤ ε₃/40, so (2.5) loses at most ϱ^{−3ε₃}.

*The constant.* (G_∗−G)B ⊂ Z gives gG_∗ ∈ c_{i+1}+Hom(B,Z⁺+gZ). For g,g′ ∈ 𝖦_i with different norms, h=g^{-1}g′ satisfies (1−h)G_∗ ∈ Hom(B,4L²Z), hZ ⊂ L²Z. *(2.1) is used with the correct loss:* at ρ₁=ϱ^{3ε₃} one needs ϱ^{3κε₃−ε₅}<¼ϱ^{a_{i+1}}, which holds since ε₅ ≤ κε₃ and a_{i+1} ≤ ½κε₃. So not all g ∈ 𝖦_i have norms within ρ₁ of one number. (2.6) costs (9d+12)ε₃ ≤ (10d+13)ε₃.

*End.* e_i ≤ (4d+8)ε₃, total loss (14d+21)ε₃<ε′=40(d+1)ε₃, probability ≥ ϱ^{2a₀} ≥ ϱ^{κε₃} ≥ ϱ^{ε′}.

### 4.4 Proof of Theorem 2.1

- *Order:* ε′ → (ℓ,e) → e₂=e/10 → constants (2) → constants (1), with ε₁ ≤ ε₆^{(2)} → k,ε₆,ε₅. No circle.
- *Second application of Lemma 2.2:* to (P;X_k^T,…,X_{i+1}^T;ν^♮). Its hypothesis is (b) of the first application; the number of factors k−i ≥ k₁^{(2)}+ℓ+1 is large enough. Conclusion (c) becomes the statement on X_{k−i′+1}⋯X_ku. B,B̃,ν^♮,P^♮,i,i′ are deterministic.
- *Cauchy–Schwarz and Lemma 2.3:* ϱ^{2e₂} ≤ P(|X−X′|\_{B,B̃} ≤ ϱ^{1−7e₂})+Cϱ^{2.5e₂}. Fubini gives X_∗, and Lemma 2.4 is applied with the bilinear form ⟨ζ,X_∗u⟩, as 7e₂<e and ½ϱ^{2e₂} ≥ ϱ^e.
- *Combined factors:* P(|‖X‖‖X″‖−t| ≤ ρ) ≤ M^{ε₅}(C₀^kρ)^κ (trivial if C₀^kρ>1), absorbed by halving ε₅.
- *Three groups* X₁…X_i | X_{i+1}…X_{k−i′} | X_{k−i′+1}…X_k are independent; the probability is ≥ ϱ^{3ω/4}/16 ≥ ϱ^ω.
- *D and D′:* D={ξ:(X₁⋯X_i)^Tξ ∈ ζ+B} and D′={u:X_{k−i′+1}⋯X_ku ∈ ζ′+B̃} have the asserted measures, and (X₁⋯X_i)^T(ξ−ξ′) ∈ 2B, X_{k−i′+1}⋯X_k(u−u′) ∈ 2B̃. So the form is ≤ 4|X|\_{B,B̃} ≤ 4ϱ^{1−ε′} ≤ ϱ^{1−ε}.

## 5. A second derivation of Lemma 2.4

It uses the constants ε₃,ℓ,ε,A,e,ε₅,a_i and the notation G_i,Y_i of the text. There are no auxiliary matrices c_i and no sets K^{(m)},Z(Y). The bodies are convex hulls of actual differences, and (2.6) is replaced by the Cayley–Hamilton theorem. The laws of the X_j live on {C₀^{-1} ≤ ‖·‖ ≤ C₀}, and all sets of values are subsets of this set.

For a Borel set 𝒢 of i-tuples (X₁,…,X_i) with P(𝒢)>0 let

 W(𝒢)=closed convex hull of B(0,ϱ) ∪ {(G−G′)b: G,G′ values of G_i on 𝒢, b ∈ B}.

W(𝒢)=−W(𝒢), cϱ^d ≤ |W(𝒢)| ≤ C, and W is monotone in 𝒢. If 𝒢⁺ is a set of (i+1)-tuples and 𝒢⁺(g)={(X₁,…,X_i):(X₁,…,X_i,g^T) ∈ 𝒢⁺}, then, because g(G−G′)b=(gG)b−(gG′)b,

(D1) gW(𝒢′) ⊂ C₀W(𝒢⁺) for every 𝒢′ ⊂ 𝒢⁺(g).

*Start.* Let 𝒢_ℓ be the event of the hypothesis, W_ℓ=W(𝒢_ℓ). For u ∈ B̃ the function z ↦ |⟨z,u⟩| is convex, ≤ 2ϱ^{1−e} on the differences and ≤ Cϱ on B(0,ϱ). So |⟨z,u⟩| ≤ ϱ^{1−2e} for z ∈ W_ℓ, u ∈ B̃.

*Backward step.* Let 𝒢_{i+1} be given, P(𝒢_{i+1}) ≥ ϱ^{a_{i+1}}. Define 𝒢(g), 𝒢^{(0)} and 𝖦^{(m)} as in the text. First choose any g ∈ 𝖦^{(0)} and put 𝒢^{(1)}=𝒢^{(0)}∩𝒢(g). Then, as long as some g ∈ 𝖦^{(m)} satisfies |W(𝒢^{(m)}∩𝒢(g))|<ϱ^ε|W(𝒢^{(m)})|, put 𝒢^{(m+1)}=𝒢^{(m)}∩𝒢(g). This stops with m ≤ (d+1)/ε+1. Let 𝒢_i=𝒢^{(m)}, 𝖦_i=𝖦^{(m)}, W_i=W(𝒢_i). As in the text P(𝒢_i) ≥ ϱ^{a_i} and P(X_{i+1}^T ∈ 𝖦_i) ≥ ¼ϱ^{a_{i+1}}. (By the first choice, monotonicity and (D1) also |W_i| ≤ C|W_{i+1}|. This is not needed below.) For g ∈ 𝖦_i let K_g=W(𝒢_i∩𝒢(g)) ⊂ W_i. Then |K_g| ≥ ϱ^ε|W_i|, so (2.5) and (D1) give

(D2) gW_i ⊂ C_dϱ^{-ε}gK_g ⊂ Cϱ^{-ε}W_{i+1} for g ∈ 𝖦_i.

If X_{j+1}^T ∈ 𝖦_j for i ≤ j<ℓ, then ⟨z,Y_iu⟩=⟨X_ℓ^T⋯X_{i+1}^Tz,u⟩, and iteration of (D2) gives

(D3) |⟨z,Y_iu⟩| ≤ (Cϱ^{-ε})^{ℓ−i}ϱ^{1−2e} for z ∈ W_i, u ∈ B̃.

*Stable step.* As |W₀| ≥ cϱ^d, |W_ℓ| ≤ C and ℓε₃ ≥ 2d+2, there is i<ℓ with |W_{i+1}| ≤ ϱ^{−ε₃}|W_i|. For g ∈ 𝖦_i we have gK_g ⊂ C₀W_{i+1} and |gK_g| ≥ cϱ^{ε+ε₃}|W_{i+1}|. So by (2.5) W_{i+1} ⊂ Cϱ^{−ε−ε₃}gK_g. With (D2) and L=ϱ^{−2ε₃}

(D4) g^{-1}W_{i+1} ⊂ LW_i, gW_i ⊂ LW_{i+1} for g ∈ 𝖦_i.

*The constant.* Let G_∗ be a value of G_i on 𝒢_i and c a value of G_{i+1} on 𝒢_{i+1}. For g ∈ 𝖦_i there is a value G of G_i on 𝒢_i∩𝒢(g), and (gG_∗−c)b=(gG−c)b+g(G_∗−G)b ∈ W_{i+1}+gW_i ⊂ 2LW_{i+1} for b ∈ B. By (2.1) at ρ₁=ϱ^{3ε₃}, as in the text, there are g,g′ ∈ 𝖦_i with |‖g‖−‖g′‖| ≥ ρ₁. Let h=g^{-1}g′, S=1−h. Then SG_∗b=g^{-1}(gG_∗−g′G_∗)b ∈ 4L²W_i, SW_i ⊂ W_i+hW_i ⊂ 2L²W_i, and |det S| ≥ (cρ₁)^d. The characteristic polynomial of S has bounded coefficients c_j and the constant term c_d=±det S, so

 S^{-1}=−c_d^{-1}(S^{d−1}+c₁S^{d−2}+⋯+c_{d−1}), S^{-1}W_i ⊂ Cρ₁^{-d}(2L²)^{d−1}W_i.

Hence G_∗B ⊂ Cρ₁^{-d}L^{2d}W_i=Cϱ^{−7dε₃}W_i.

*End.* If (X₁,…,X_i) ∈ 𝒢_i, then G_iB ⊂ G_∗B+W_i. If also X_{j+1}^T ∈ 𝖦_j for i ≤ j<ℓ, then by (D3), ℓε ≤ (2d+3)ε₃ and 2e ≤ ε₃

 |⟨ζ,X₁⋯X_ℓu⟩|=|⟨G_iζ,Y_iu⟩| ≤ Cϱ^{−7dε₃}(Cϱ^{-ε})^ℓϱ^{1−2e} ≤ ϱ^{1−(9d+5)ε₃} ≤ ϱ^{1−ε′} (ζ ∈ B, u ∈ B̃).

The two events are independent. Since Σ\_{j>i}a_j ≤ a_i/(A−1), the probability of their intersection is ≥ P(𝒢_i)∏\_{i ≤ j<ℓ}¼ϱ^{a_{j+1}} ≥ ϱ^{2a_i} ≥ ϱ^{ε′}. ∎

## 6. Attempts to break the statements

The programs and two outputs are in `checks/gap-dimension-four-audit-a`. Floating point results are evidence only. No statement above rests on them.

**Section 1** (`test_sec1.py`). (1.2), "Hence", (1.5), the reflection identity and |z−z₂|=|x−y′|/(|x−y||y−y′|): 300 random configurations in exact rational arithmetic for each j=1,2,3, no violation. [O, Lemma 4]: 60000 random and degenerate cases, d=2,…,6, all l; the largest value of dist(e,G)·g/(2ϵ) is 0.50. Lemma 1.1 with |x−y| ≥ 0.2: the constants stay ≤ 18 when ϵ→0 and σ→ϵ. Lemma 1.2: 200000 cases with ς down to 10^{-3} and ϵ down to 10^{-10}; C₀=4.5 is enough, and all three cases occur.

**Exponents** (`test_exponents.py`). All inequalities between exponents of Sections 1 and 2 in exact arithmetic; for Lemma 2.4 with 640 choices of (d,κ,ε′), d ≤ 40: no failure. The author's `checks/gap-dimension-four/check_d4.py` also runs without an error.

**Tools of Section 2** (`test_sec2_tools.py`). (2.5) with C_d=d: largest ratio 0.9994. (2.6): largest ratio 1.06 with the smaller exponent d−1 of L+1. Lemma 2.3 with the worst L² densities, d=2, sides between ϱ and 1: constant 1.93.

**Lemma 2.4, the construction executed** (`test_lemma24_run.py`). d=2, ℓ=3,4, finite laws, three pairs of boxes (one with two scales), ϱ=10^{-3},10^{-5}; the construction of the text and that of Section 5, 54 runs each. (2.7)–(2.10), the volume bound, the common value in (2.9), (1−h)G_∗ ∈ Hom(B,4L²Z), hZ ⊂ L²Z and the bound of G_∗B were tested in each run: no violation. This is a check of the order of factors and of the transposes. (If 𝖦_i consists of one matrix, h=1 and the last step is empty. This is what (2.1) excludes.)

**Examples for Theorem 2.1** (`test_thm21.py`).
- *Lattices, d=1:* X_j ∈ 1+Z/n, ν,P on Z/N, M=2πN²n². 𝒥=1 for k ≤ 2 without orthogonality; 𝒥=0.29, 0.18 for k=3,4 (0.17 is the share of the pairs with ξu=0). With M=2πN²n^{k₀}, N=M^{small}, one gets 𝒥=1 for all k ≤ k₀, and κ ≈ log n/log M. So k must be at least about 1/κ. *Gaussian lattices, d=2:* 𝒥=1,1,0.39,0.14,0.02 for k=1,2,3,4,6.
- *Subspaces, d=2:* scalars X_j and orthogonal segments: 𝒥=1 for all k, and (2.2) holds with D,D′ everything. Scalars times random powers of i, orthogonal segments: 𝒥=½ for all k; here (2.2) holds with probability ½ only. So "with probability ≥ M^{-ω}" cannot be replaced by "almost surely".
- *Spiral e^{(1+2i)s} and line 1+it,* segments at the angles 1 and π/2: decay.
- *Random fractals of dimension 1/4, d=1,* X_j=1+Cantor variable: 𝒥=0.066 and 0.017 for k=1, M=81² and 81³; from k=3 on only the noise of the simulation (0.0015).
- *Atoms and unions of M^{small} subspaces* (by hand): D is one atom or one piece, as the theorem allows.

I found no counterexample.

**Few factors.** For d ≥ 2 Lemma 2.4 is false with ℓ=d−1 factors and Theorem 2.1 with k=d−1, so the number of factors has to grow with d. Let e=e_d, s_j ∈ [1,2] uniform and independent, X₁^Te=e+s₁e₁, X_ℓe=e+s_ℓe₂, and for 1<j<ℓ X_je=e+s_je₂ and X_j=(1+s_j²)^{1/2}·(isometry) from span(e₂,…,e_{ℓ−j+1}) onto span(e₃,…,e_{ℓ−j+2}). (For d=2 only X₁^Te=e+s₁e₁.) The norms (1+s_j²)^{1/2} have bounded densities, but X₂⋯X_ℓe ∈ e+span(e₂,…,e_{d−1}), so ⟨e,X₁⋯X_ℓe⟩=1. With ν,P on the segment [−1,1]e one gets 𝒥=1 without orthogonality. This is no conflict: the text has ℓ ≥ (2d+2)/ε₃>80(d+1)² and k>ℓ. In the proof it appears as follows: in the example Z_i has about the volume ϱ^{d−i}, so there is no stable step.

## 7. Interface with Sections 3–7

Every use of a statement of Part A in the rest of the text was compared with the statement. All of them are used as stated, with the hypotheses satisfied.

| Statement | Used in (lines) | Checked |
|---|---|---|
| (1.1) | 393, 427, 485, 489, 546 | subspaces of dimension ≤ 2, or balls |
| (1.2) | 355–357, for (4.2) | orthogonal maps along an orbit |
| Lemma 1.1(a),(b), (1.3) | 359, 371, 438, 508, 524, 556 | the points have distance ≥ c₂/5>c₁ |
| Lemma 1.1(c) | 391 (L. 4.2), 405 (L. 4.3) | ϵ=w^{7/10}, σ=½; ϵ ≍ w^{3/4}, σ=½w^{1/4}; S₁ depends only on fixed data |
| Lemma 1.1(d) | 532 (L. 5.7(a)) | ϵ=w^{10/3} |
| Lemma 1.2 | 389 (L. 4.2), 518 (L. 5.6) | l=1, ς=w, ϵ=2w⁶, ϵ₁ ≤ Cw²; l=2, ς=w, ϵ=4w^{25}, ϵ₁ ≤ w^{11}, with the claim on y″ |
| (1.7) | 390, 438, 518 | both points within w/2 of one circle; the pair is free, for 438 by (4.4) |
| Lemma 1.3 | 371 (L. 4.1), 391–405 | w′=w, and w′=w₁=w₀^A with A<265<1000; r^{-2} ≤ w^{-1/100} by (3.1) |
| Lemma 1.4 | 522–524 (L. 5.6), 526 (5.6) | mass c𝗁^{1083} ≥ 𝗁^{2000} |
| Lemma 1.5(a) | 508 (Prop. 5.5(c)), 552–556 (L. 5.11) | ϵ=w^{60}; ϵ=ϱ_∗^{1/11} ≤ w⁸; mass ≥ c𝗁^{18} ≥ 𝗁^{100} |
| Lemma 1.6 | 578 (6.2), 636 (6.5) | 25 steps w₁→w₀; q steps w_S→w₁; the width 3w absorbs the C/T-neighbourhood of Lemma 3.1 |
| Theorem 2.1 | 335 (Prop. 3.3) | 𝖬 for M, ν=P_A⁰, P=ν_A⁰, κ=κ₁, ε=¼; finite laws |

(2.1) in Proposition 3.3 comes from [C, Proposition 3], which I compared with its use: τ=𝖬^{-6}, so τ^{1/6}=𝖬^{-1}; for ρ near 1 the bound is trivial with a larger C; the loss P_h(A)^{-1} ≤ 𝖬^{ε₅/2} is allowed. The formulas of [D3, 1.2–1.3] that are quoted in Section 1 are dimension-free, and the quotations are correct for d=4.

## 8. What was not checked

- The proofs in the notes that the text uses, except where stated. [U, Proposition 3.1]: read, not audited. [C, Proposition 3]: only the statement. The theorems of Balog–Szemerédi–Gowers, Plünnecke–Ruzsa, He (Lemma 30, Łojasiewicz) and He–de Saxcé I know here only as they are quoted in [U, (Q3)–(Q5)]. I did not open these papers.
- The proofs of Sections 3–7, apart from the places where they use Part A.
- Claims of novelty and the credits in Section 8.
