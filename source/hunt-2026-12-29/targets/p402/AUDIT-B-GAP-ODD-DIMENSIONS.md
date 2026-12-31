*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is the first version of `NOTE-GAP-ODD-DIMENSIONS.md` (Sections 3 and 4). [D3] is `NOTE-GAP-DIMENSION-THREE.md`, [C] is `NOTE-SPHERES-OF-HALF-DIMENSION.md`, [E] is `NOTE-EVEN-DIMENSIONS.md`, [U] is `NOTE-ODD-DIMENSIONS.md`, ALLDIM is `NOTE-EVERY-DIMENSION.md`, P402 is `NOTE.md`, all in this folder. The remarks R1, R2, R3, R4 and R6 are carried out in the published version; R5 asks for no change. sha256 of the original report: 41fae889953b6b5b5776d4a98af99be4b2802cbfbd4366d7f5668188ba409871.*

# Audit B of `NOTE-GAP-ODD-DIMENSIONS.md`: Section 3 and Section 4

30 December 2026. Written by an AI agent.

**Object.** The first version of `NOTE-GAP-ODD-DIMENSIONS.md` ("the object"), sha256 be6b1d7b71b4bdc379ae359dbe9c024ff307e1cbfa0293d45588bc95b0519d21 (hash checked). My part: Section 3 (constants, words, paths, classes) and Section 4 (heavy (p+1)-planes and heavy p-spheres that are compatible).

**Read.** The whole object, [D3], [C] with the author's list of corrections (which is not published separately), [E] §1–3, `NOTE-OBSTRUCTION-DIMENSION-FIVE.md`. Sections 3 and 4 were re-derived line by line four times and compared with [D3, §4, §5]. I did not look for or read any report of AI agents that assisted the author, nor the audit files of [D3] that the object names.

**Result.** I found no error. **The part as a whole is VALID.** The six remarks in §2 are editorial and change nothing.

**Where the main points are treated.** Constants, words, classes: §3. Every case and the randomness in Section 4: §4. All places of [D3] with a dimension: §5. What is used from [C]: §6. d=5 and d=7: §7. Uniformity: §10. Numerical tests: §8. Second derivation of the critical steps: §9.

---

## 1. Verdicts

| Item | Verdict |
|---|---|
| 3.1 choice of the constants | VALID |
| 3.2 words, paths, (3.1), (3.2) for general d | VALID |
| 3.3 heavy p-spheres, bits, classes, number of classes | VALID |
| Lemma 10 (N1), (N2), (3.3) | VALID |
| 3.4 bilinear forms, 𝒮 ≤ C\|𝒬\| | VALID |
| Proposition 11 (the reduction) | VALID, given Propositions 14 and 15 (`AUDIT-C-GAP-ODD-DIMENSIONS.md`) |
| Lemma 12 | VALID |
| (4.1), (4.2) | VALID |
| (4.3), (4.4), (4.5) | VALID |
| Proposition 13: Step 1, Step 2 with (4.10), Step 3 | VALID |
| Remark after Proposition 13 | VALID |
| Used from Section 1: Lemmas 1, 2, 3, 4 | VALID |
| Used from [C]: Lemma 1, Proposition 3 | VALID |
| Used from [C]: Proposition 4 | VALID, given (T6), (T7) as quoted in [E] |
| **Sections 3 and 4 as a whole** | **VALID** |

---

## 2. Findings (all editorial, no effect on any statement)

- **R1. Step 3, last sentence before "Tangent type".** "By Step 1 o has tangent type or normal type at i" holds by the definition of 𝓞_i^0, not by Step 1. Better: "As o ∉ 𝓞_i^0, o has tangent type or normal type at i."
- **R2. (4.10).** The hypothesis |ω| ≤ C is not used.
- **R3. Lemma 10 (N1).** The last step is not written. Add: "and w=ϱ^{b_{m+1}} ≤ ϱ^{b₁}, so this is ≤ Cϱ^{b₁ω₁/2}."
- **R4. Proof of Proposition 13, definition of 𝗆₂.** 𝗆₂ lives on |x−q_{R_i}| ≥ c₂/5. Add: "every o∈𝓞 satisfies this for large T, since |x−q_𝐦| ≥ c₂/4 and |q_𝐦−q_{R_i}| ≤ Cr^{m−i} ≤ Cr by [D3, (4.2)]."
- **R5. Lemma 4(i).** Two lines suffice instead of four (see §9, II). No change needed.
- **R6. End of 3.2.** Besides [D3, (1.1)–(1.5)], packing in R^d is used ("every ball of radius Cr contains ≤ C of the points p_a"). It only makes C depend on d.

---

## 3. Section 3

### 3.1 The constants

**Order.** Each constant uses only d, β and earlier ones:

κ₁ → (k_A,ε₅^A,ε_A) → (ε′,ε̂,c₃,c₅,ε″) → (ω₁,ω) → (k_B,ε₅^B,ε₆^B,β′) → (q,b₁,𝖡) → κ → (N₀,K).

- κ₁=a₂β2^{-d-3} with a₂=1/(64(d+3)) is the exponent of [C, Proposition 3] (L=d+3, δ₀=β ≤ δ).
- Proposition 9 is used with η=β/3<1. Proposition 8 is used with ε̂ ≤ ¼ and ω ≤ κ₁ε̂/256. The second condition no longer follows automatically from the other choices, because κ₁ now decreases exponentially in d. The minimum in the definition of ω secures it, and it does no harm.
- ε″=0.2475ε′<ε′/2; c₃−4ε̂−c₅=0.05375ε′>ε′/20.

**Dependence on Γ.** Only C, c, C₁,…,C₇, C_N, c₂, c₆, ρ₀, T₀ depend on Γ. No exponent depends on Γ or δ. Where δ could enter an exponent it is estimated away: ϱ^{c₅δ} ≤ ϱ^{c₅β}, and #S ≤ Cr^{-δ} ≤ Cr^{-d}.

**Exact check.** The 43 inequalities between constants that are used in Sections 3 and 4 and at the interface to 5 and 6 were tested in rational arithmetic for 4096 parameter sets (d=5,…,101; β, ε_A, ε₅^A, ε₅^B down to 10^{-8} or smaller; k_A,k_B up to 10⁶). There was no failure. The tightest relations are simple:

- 4ω ≤ ε′ω₁/1000 ≤ ω₁/1000 and c₅β/2=ε′β/64>ω₁/4 (Step 1);
- b₁−ε̂ω₁/2 ≤ ω/2−20ω<−4ω ((4.2));
- (d+2)/K ≤ β/100 (Step 2);
- 2/K ≤ b₁ε′/16 (Lemma 10).

**Tree and levels.** The levels are b_i=(1−ε′)(4/5)^{q−i}, so b_q=1−ε′ and b₁ ≤ ω/2. In the tree of Proposition 8, a₀=ε̂/(4(d+2)), the depth k₁ comes from (2.1) for ε=a₀, a=a₀/(k₁+3), w_j=ϱ^{1−(j+1)a} and ϑ_j=ϱ^{1−(j+½)a}. All of these depend only on d, η, κ, ε̂, ω.

### 3.2 Words and paths

I re-derived [D3, (4.1)–(4.4), Lemma 14] for general d.

- **Weak words are ≠ 1.** This follows by induction from |p_{g₁g₂}−p_{g₁}|=λ_{g₁}/|e| and |e| ≥ c₂/4.
- **Multiplicity.** An element is the product of ≤ C weak words of given length.
- **(3.2) for i<K.** Substitute y=l(y′) with |l′(y′)| ≤ Cr^{-i}. For given y′ there are ≤ C words l, because |y′−q_l| ≤ Cr^i.
- **The number 3.** In [D3, 4.2, 4.3] the 3 in 3N₀, c₂/3 and C₁+3 is not the dimension.

### 3.3 Definitions, Lemma 10

L↦μ(L^{[w]}) is upper semicontinuous, so H_w is compact and the bits are Borel functions of y. There are ≤ 2^{(2N₀+1)q+4N₀} classes. The total measure of all paths is ≤ C.

**(N1).** w=ϱ^{b_{m+1}}, s=w^{9/10}.
- C₂w^{β/10} ≤ w^{2ω₁}/16 holds, so #𝓛 ≤ 2w^{-ω₁}.
- π_{i,b_m}=0 excludes L∈H_{w^{4/5}}, because Cs ≤ w^{4/5}.
- (3.2) gives 2w^{-ω₁}·w^{8ω₁/5}=2w^{3ω₁/5}. The neighbourhood of size Cϱ in (3.2) is harmless, as ϱ ≤ s.

**(N2).** s=w^{1−ε′/4}, r^{-2} ≤ w^{-ε′/16}.
- z=e^{-1}(Y_i) has |z−Y_{i+1}| ≤ Cϱ, |e′(z)| ≤ C/r and ‖ẽ‖ ≤ C/r. So dist(𝐯(Y_i),ẽL₀′) ≤ Cr^{-2}s.
- d(L₀,ẽL₀′) ≥ ½w^{1−ε′/2}, and ϵ ≤ Cw^{3ε′/16}.
- S₁ has dimension p+1, so (1.1) applies, and it depends only on (e,L₀,L₀′).
- The sum over e costs r^{-δ}, which the factor r^δ in (3.2) compensates.
- Exponent: −2ω₁+3ε′β/16 ≥ ε′β/8.

"Not negligible and π_{i,b₁}=0 imply π_{i,b}=0 for all b" is an induction over the levels. It is correct.

### 3.4 Bilinear forms and Proposition 11

Each bit at time i depends on the letters i−K+1,…,i+K+1 (and on y for i<K). As i₂−i₁ ≥ 2K+2, it is a function of (y,l,𝐦) or of (𝐦,R). So the product form of a class is correct.

Case distinction:
- **Negligible:** (0,N₀), bound C|𝒬|.
- **Case 1:** (0,N₀−⌈2b₁K⌉). **Case 2a:** (u,v). **Case 2b:** (u+K,v).
- In all cases i₁ ≤ N₀+K, i₂ ≤ 2N₀−1 and i₂−i₁ ≥ N₀−2K. The cases are exhaustive.
- ε* is a minimum of finitely many numbers that depend only on d and β.

---

## 4. Section 4

### 4.1 Left side

**Lemma 12.** By Lemma 1 (l=p) the set lies in L^{[C₄ρ]} with 𝐯(p_𝐤)∈L, dim L=p+2.
- If 2C₄ρ>ϱ^{b₁}, the right side is ≥ 1 for a suitable C.
- Otherwise take the largest level with w=ϱ^{b_i} ≥ 2C₄ρ. If L∈H_w, the definition of Y(𝐤) makes the set empty. If not, its mass is <w^{ω₁} ≤ Cρ^{ω₁/2}, both for i<q and for i=q.

**(4.2).** This is a place where a careless generalisation of [D3] would fail. For p ≥ 2 only *one* principal angle between N̂^⊥ and N̂′^⊥ is known to be ≥ ϱ^{1−2ε̂}. So the two slabs meet near an affine p-plane, and not near a translate of N̂^⊥∩N̂′^⊥. The object proves exactly the p-plane statement, by the singular value decomposition, and Lemma 12 is formulated for p-planes. The mass is ≤ CM^{b₁−20ω} ≤ M^{-4ω}/16, and the counting argument of Lemma 2(b) applies.

### 4.2 Transport (4.4)

O_eR_{y_{i+1}−q_e} maps N_{i+1} to N_i and dir(L,y_{i+1}) to dir(ẽL,y_i). Hence the distance is preserved exactly. No determinant is used, so orientation reversing elements are covered. The geometric reason is simple: *l̃_iL_i is, for every i, the same affine p-plane 𝐦(x)+N̂.* So all L_i are preimages of one plane. Second derivation: §9, I.

### 4.3 Proposition 13: which randomness is used

| Event | Varied point | Fixed data | Set, determined by the fixed data | Bound |
|---|---|---|---|---|
| (4.2) | y′ (law μ on Y(𝐤)) | 𝐤, N̂, N̂′, ξ, ξ′ | affine p-plane | CM^{b₁}ϱ^{ε̂ω₁/2} |
| Step 1, \|y−y′\|<ϱ^{c₅} | l̂′ | l̂ | ball at y | CM^{2ω}ϱ^{c₅β} |
| Step 1(a) | x_i=R_i(x) | l̂, l̂′ | ≤ 4 spaces L_G, dim ≤ 3 ≤ p+1 | Cϱ^{ε′β/20} by (1.1) |
| Step 1(b) | x_i | l̂, l̂′ | L_* (dim p+2), Σ_* (dim p+3) | <h₂ by definition of 𝓞_i^0 |
| #𝔖(l̂) | x′ (law μ) | l̂ | ball at y_i, radius Cϱ^{1/8} | Cϱ^{β/8} |
| 𝓞_i^1 | x_i | e, K₁, K₂ | S₁, dim p+1 | Cϵ₁^β by (1.1) |
| 𝓞_i^2 | x_i | l̂, e, K₁, Σ₀ | S(ẽK₁,Σ₀), dim p+1 | Cϵ₁^β by (1.1) |

- The only independence used is the product structure 𝗆₁⊗𝗆₂ of l̂=(l_i,N̂) and R̂=(R_i,L,x), together with (4.6). It is still available in every step, because each step starts again from the full product measure.
- N̂∈𝔑(𝐤) is a condition on l̂ alone, because i ≥ K.
- **A dependence that must be handled:** e=e_{i+1} is the first letter of R_i, so it is not independent of x_i. The object takes the union over all e∈S and pays r^{-δ}. This is correct and sufficient.

**(4.6).** This is [D3, Lemma 2] for t=r^{m−i}, times the multiplicity ≤ C of representations by weak words, times #𝔏 ≤ 2M^{2ω}.

**Step 1.** Both elements have the same (R_i,L,x). So d(L_m,L_m′) ≤ 2ϱ^{1−4ε̂}, and the two directions at x_i arise from those at x by the same matrix O_RR_{x−q_R}. This gives (4.7). I checked (4.8), (4.9), |z₂| ≤ ϱ^{-c₅} and |z−z₂|=|x_i−y′|/(|x_i−y||y−y′|) ≤ Cϱ^{-c₅}.
- *g ≥ ϱ^{1−c₃}:* dist(ê,G) ≤ 2ϵ/g ≤ Cϱ^{c₃−4ε̂}. After multiplication by |z−z₂| the exponent is c₃−4ε̂−c₅>ε′/20, and (1.1) applies to L_G. For p=2 this is the border case dim L_G=3=p+1, which (1.1) allows.
- *The four lines depend only on (N,N₂), also if the largest principal angle is not simple.* In that case the choice of the singular vectors is arbitrary. But P_{N^⊥}P_{N₂} is within ϵ of a matrix of rank 1, so its second singular value is ≤ ϵ. Hence g ≤ ϵ, and the claim of Lemma 4(i) is trivial.
- *g<ϱ^{1−c₃}, including g=0:* Lemma 4(ii) puts ê within 2ϱ^{1−c₃} of N or N^⊥, and c₃+c₅=0.15625ε′<ε″. If L_* or Σ_* had mass ≥ h₂, the element (l̂,R̂) would have a type at i.
- *Cauchy–Schwarz:* |𝓞_i^0|² ≤ CM^{8ω}(ϱ^{c₅β}+h₂), so |𝓞_i^0| ≤ CM^{4ω}(M^{-ε′β/64}+M^{-ω₁/4}) ≤ CM^{-ω₁/5}.

**Step 2.** #𝔎 ≤ 2/h₂ by Lemma 2(b). In 𝔖(l̂) the spaces are F⊕Rσ with F=F(y_i,N_i^⊥) of dimension p+2 and σ in the (p+1)-dimensional space F^⊥. So d(Σ,Σ₁) is the sine of the angle in every dimension. (4.10) is correct. The total exponent is 4ω+ω₁+(d+2)/K−β/4<−ω₁/5.

**Step 3.**
- *i=m:* (4.5) and ε″ ≥ 6ε̂ transfer the mass from L to L_m; M^{-2ω} ≥ h₂.
- *Tangent type:* o∉𝓞_i^1 gives d(L″,L⁰) ≤ 2ϱ^{1/4}, so the direction error grows by ≤ ϱ^{1/5}. The error at x_i does not accumulate: each step takes the new space L″ from the definition of the type.
- *Normal type:* Σ₀ is close to Σ₂=F(y_i,N_i^⊥)+R𝐠, and D_{y_i}u for u∈N_i has distance ≥ c from it. L⁰ contains vectors close to D_{y_i}N_i by (4.11). So ẽK₁ is not close to a subspace of Σ₀, and o∈𝓞_i^2.
- *No circularity:* c₆ depends only on c₂ and B₀; C₅ depends only on constants fixed before; the bound for |𝓞_i^2| comes afterwards.

**Direction of the induction.** It must run from i=m to i=K, because only at i=m the heavy space L is given and tangent. The object does this.

---

## 5. All places in [D3, §4, §5] where the dimension or the hypothesis enters

| [D3] | Here |
|---|---|
| 4.1: δ₀ ≤ δ ≤ 3/2 | β ≤ δ ≤ d/2 |
| 4.1: κ₁=δ₀/1080 | [C, Proposition 3] |
| 4.1: Proposition 13, η=δ₀/3 | Proposition 9, η=β/3 |
| 4.1: ε′=…/400; ω₁=ε′δ₀/2000; ω | /(400d); /(2000d(k_A+2)); minimum with κ₁ε̂/256 |
| 4.1: Proposition 12 for (1,2), transposed | Proposition 8 for (p+1,p), not transposed |
| 4.1: N₀ | factor d added |
| 4.2, 4.3: balls, cut-offs, Borel sets in R³; O(3) | R^d; O(d) |
| 4.4: Gr(3,5); mass exponent δ/3; dim S₁=2 | Gr(p+2,d+2); β; p+1 |
| 4.4: exponent b₁ε′δ₀/24 in (N2) | b₁ε′β/8 |
| 4.5 | no dimension |
| 5.1: affine line, L∈Gr(3,5) | affine p-plane, Lemma 1 with l=p |
| 5.1: n̂∈S², slabs around planes | N̂∈Gr(p,d), slabs around (p+1)-planes |
| 5.1: two slabs meet near a line | near a p-plane (singular value argument) |
| 5.2: directions up to sign | subspaces, metric d(·,·) |
| Prop. 18: R_ên=±n₂ solved for ê | Lemma 4 |
| Prop. 18: threshold \|g_±\| ≥ ϱ^{c₃} | g ≥ ϱ^{1−c₃} |
| Prop. 18: L_± may be heavy | L_G is not heavy, by (1.1) |
| Prop. 18: sphere type, precision ϱ^{c₄}, Gr(4,5) | normal type, precision ϱ^{1−ε″}, Gr(p+3,d+2) |
| Prop. 18: complement of F(y,n^⊥) has dim 2 | dim p+1 |
| Prop. 18: dim(ẽK₁∩Σ₀)=2, as Σ₀ is a hyperplane | S(A,B) and (4.10) |
| Prop. 18: r^{-3}=M^{3/K} | r^{-(d+2)}=M^{(d+2)/K} |
| Prop. 18: "dim Σ₀=4 in R⁵" excludes the sphere type | the space Σ₂ |

The object handles all of them. I found no further place.

---

## 6. What is used from [C]

- **Lemma 1:** VALID. Both cases re-derived. With j=p−1 and α∈(8α₀/9,α₀) it gives (1.1) with β=α₀/9, and β<α₀ ≤ δ.
- **Proposition 3:** VALID. I checked the factorisation, (2.1), (2.2), the box inequality with exponent 2^L, (2.5), (2.6) and the recursion (2.4). The total loss is ρ^{L(2a+2a₂)}=ρ^{5/32}≫ρ. So L=d+3 independent vectors in R^{d+2} would result, a contradiction. All x,y∈B₀ are allowed, and orientation reversing elements are allowed.
- **Proposition 4:** VALID given (T6), (T7). I read the proof of [E, Proposition 1] completely with the three changes. Steps 1–4, which give (a), do not use p<d. So (a) may be used for l equal to the dimension of the space, as in Proposition 9.

---

## 7. The cases p=2, d=5 and p=3, d=7; coincidences of dimensions

| Space | general | d=5 | d=7 |
|---|---|---|---|
| R^{d+2} | 2p+3 | 7 | 9 |
| N; N^⊥ | p; p+1 | 2; 3 | 3; 4 |
| F(y,N); F(y,N^⊥) | p+1; p+2 | 3; 4 | 4; 5 |
| L, L_\*; Σ, Σ_\* | p+2; p+3 | 4; 5 | 5; 6 |
| S₁, S(A,B) (not heavy) | p+1 | 3 | 4 |
| L_G | ≤ 3 | 3 (border case) | 3 |

- dim F(y,N)+dim L=d+2: the argument never uses an intersection of such spaces.
- dim F(y,N^⊥)=dim L=p+2: could a heavy L″ equal F(y_i,N_i^⊥)? No. The form 𝔅(𝐯(y_i),·) vanishes there, so F^{[w]} is contained in a ball of radius Cw^{1/2} and is not heavy.
- dim L⁰+dim Σ₀=d+4: they meet exactly in span(𝐯(y_i),𝐯(x_i)), dimension 2. The object uses only the weaker bound by a space of dimension p+1, which is enough and stable.
- For p=1 one has dim L_G=3=p+2, so L_G may be heavy. This confirms the Remark after Proposition 13 and shows where p ≥ 2 is used.

---

## 8. Attempts to break the statements, and numerical tests (programs in `checks/gap-odd-dimensions-audit-b`)

**Examples considered.**
- *Λ_Γ in a p-sphere:* Y(𝐤) is empty and all times are pure. Consistent.
- *Λ_Γ in a (p+1)-sphere:* that sphere is heavy with mass 1, and its normal spaces do occur in 𝔑(𝐤). But then L_m meets the sphere orthogonally, in only two points. So it is not near a heavy L, and (4.5) fails. Consistent, and it shows why the induction must start at i=m.
- *Two linked heavy p-spheres:* they produce exactly the (p+1)-planes on the left side. Consistent.
- *g=0, y′→y, ê exactly in N or N^⊥, both determinants of O_γ:* all covered.

**Exact rational arithmetic (d=5: 60 random configurations, d=7: 25; no failure).** (1.5), [D3, (1.6)(iv)], Lemma 3(a), all three statements of (4.4), (4.9), both equality cases of Step 1(b), dim(L⁰+Σ₀)=d+2, D_yN+Σ₀=R^{d+2}, and all identities of the second derivations I and II. Along random words with five letters and both determinants (12 words for d=5, 5 words for d=7): l̃_iẽ=l̃_{i+1}, ẽL_{i+1}=L_i, and l̃_iL_i=the plane 𝐦(x)+N̂ for every i.

**Floating point (d=5, 7, partly 9; evidence only).**

| Statement | Worst value found | Claim |
|---|---|---|
| Lemma 4(i): dist(ê,G)·g/ϵ | 1.00 (with two lines and with four) | ≤ 2 |
| Lemma 4(ii): min(a,b)/(g+ϵ) | 0.7071 | ≤ 1 |
| Step 1(a): dist(𝐯(x),L_G)·g\|y−y′\|/ϵ | 4.4 | ≤ C |
| Step 1(b): dist·\|y−y′\|/(g+ϵ) | 2.7 | ≤ C |
| (4.10): quotient of the two sides | 0.50 | ≤ 1 |
| Normal type: ‖P_{Σ₀^⊥}P_{ẽK₁}‖ | ≥ 0.94 | ≥ c₆ |
| Normal type: dist(D_{y_i}u,Σ₀) | ≥ 0.12 | ≥ c |
| III below: diameter of the admissible set/η | 2.5 | ≤ C |

(Step 1 was tested on about 2·10⁵ configurations with |x−y|,|x−y′| ≥ 0.3.)

---

## 9. Second derivations

I consider Step 1 (the dichotomy) and the exclusion of the normal type the most critical steps. I derive both again by other arguments, and also the transport (4.4) on which they rest. With I, II, III in place of (4.4), (4.7)–(4.9) with Lemma 4, and (4.10) with 𝓞_i^2, one gets a second proof of Proposition 13.

### I. Transport, through the point at infinity

From the explicit form of γ̃: γ̃𝐯(q_γ)=λ_γ𝐨 and γ̃D_{q_γ}h=D_{p_γ}O_γh. For M∋𝐨 let Dir(M)={h: (h,s,0)∈M for some s}. If 𝐯(q_γ)∈L and dir(L,q_γ) is defined, then Dir(γ̃L)=O_γdir(L,q_γ).

Take γ=l_i, y_i=q_{l_i}, N_i=O_{l_i}^{-1}N̂. For every L′∋𝐯(y_i): d(dir(L′,y_i),N_i)=d(Dir(l̃_iL′),N̂). Both l̃_iẽ and l̃_{i+1} map 𝐯(x) to |l_{i+1}′(x)|^{-1}𝐯(l_{i+1}x), so l̃_iẽ=l̃_{i+1}. Hence for L∋𝐯(y_{i+1})

d(dir(ẽL,y_i),N_i)=d(Dir(l̃_{i+1}L),N̂)=d(dir(L,y_{i+1}),N_{i+1}). ∎

No formula for O_{l_{i+1}} is needed. For L_i itself: l̃_iL_i contains 𝐨 and a multiple of 𝐯(l_i(x_i))=𝐯(𝐦(x)), and Dir(l̃_iL_i)=N̂. So l̃_iL_i belongs to the affine p-plane 𝐦(x)+N̂, which does not depend on i. This gives ẽL_{i+1}=L_i at once.

### II. The dichotomy of Step 1, without (4.7)–(4.9) and without Lemma 4

**Set-up.** Let y≠y′, D=|y−y′|, H=span(𝐯(y),𝐯(y′)), and let E be the 𝔅-orthogonal complement of H. Then dim E=d and ⟨ξ,η⟩=−½𝔅(ξ,η) is a scalar product on E. For h∈R^d put a_h=D_yh−D^{-2}𝔅(D_yh,𝐯(y′))𝐯(y)∈E. The map h↦a_h is an isometry R^d→E. So F(y,N)=R𝐯(y)⊕A and F(y′,N′)=R𝐯(y′)⊕A′ with A,A′∈Gr(p,E). *A and A′ do not depend on x.*

**The point x.** Write 𝐯(x)=s𝐯(y)+s′𝐯(y′)+ξ, ξ∈E. Then sD²=|x−y′|², s′D²=|x−y|², |ξ|²=ss′D².

**Directions at x.** For a∈E let

ι(a)=a+(2⟨a,ξ⟩/(s′D²))𝐯(y), ι′(a)=a+(2⟨a,ξ⟩/(sD²))𝐯(y′).

Both are 𝔅-orthogonal to 𝐯(x) and define isometries E→F(x,R^d)/R𝐯(x)≅R^d. For L=F(y,N)+R𝐯(x) and L′=F(y′,N′)+R𝐯(x), dir(L,x) corresponds to ι(A) and dir(L′,x) to ι′(A′). A direct computation gives

ι(a)−ι′(R_ξa)=(2⟨a,ξ⟩/|ξ|²)𝐯(x).

Hence, *exactly*, **d(dir(L,x),dir(L′,x))=d(R_ξA,A′).**

**Spectral lemma.** Let e be a unit vector, d(R_eA,A′) ≤ ϵ, g=d(A,A′), a=|P_Ae|, b=|P_{A^⊥}e|.
- Δ=P_A−P_{A′} has the eigenvalues g and −g, because dim A=dim A′ and P_A+P_{A′}−1 anticommutes with Δ. Let w_+,w_- be unit eigenvectors, chosen as functions of (A,A′).
- Δ°=P_A−P_{R_eA}=e₁e₁^T−f₁f₁^T (e₁ the direction of P_Ae, f₁=R_ee₁) has the eigenvalues ±2ab and 0, and ⟨Δ°e,e⟩=0. For ab ≠ 0, e lies in the plane of its eigenvectors w_±°, so √2e=±w_+°±w_-°.
- ‖Δ−Δ°‖ ≤ ϵ gives 2ab ≤ g+ϵ, so min(a,b) ≤ g+ϵ. This is the statement of Lemma 4(ii).
- If ϵ<g/2, then ab ≠ 0. The spectrum of Δ° on the complement of w_+° is ≤ 0, so dist(w_+,Rw_+°) ≤ ϵ/g; the same holds for w_-. Hence e is within 2ϵ/g of one of the *two* lines R(w_++w_-), R(w_+−w_-).

**Conclusion.** Use the lemma with e=ξ/|ξ|, |ξ|=|x−y||x−y′|/D ≤ C/D. An error η∈E has distance ≤ C|η| from R𝐯(y), and 𝐯(y) lies in all target spaces. So 𝐯(x) has distance
- ≤ Cϵ/(gD) from H⊕R(w_++w_-) or H⊕R(w_+−w_-), of dimension 3, if g>0;
- ≤ C(g+ϵ)/D from H⊕A=L_* or H⊕A^⊥=Σ_*, in all cases.

With ϵ=Cϱ^{1−4ε̂}, D ≥ ϱ^{c₅} and the threshold g=ϱ^{1−c₃} these are the exponents of the object. ∎

### III. Exclusion of the normal type with the ball estimate only

Replace 𝓞_i^2 by the set 𝓞̃_i^2 of all o for which there are K₁∈𝔎, Σ₀∈𝔖(l̂) with

d(F(y_i,N_i)+R𝐯(x_i),ẽK₁) ≤ ϱ^{1/6}, d(F(y_i,N_i^⊥)+R𝐯(x_i),Σ₀) ≤ ϱ^{1/6}.

**It is small.** Fix l̂,e,K₁,Σ₀. Let x,x̃ be two admissible values of x_i, z=J(x−y_i), z̃=J(x̃−y_i).
- F(y_i,N_i)+R𝐯(x)=F(y_i,N_i)+R(D_{y_i}P_{N_i^⊥}z+𝐨). Comparing coefficients in the basis 𝐯(y_i), D_{y_i}h_ν, 𝐨 gives |P_{N_i^⊥}(z−z̃)| ≤ Cϱ^{1/6}.
- The second condition gives in the same way |P_{N_i}(z−z̃)| ≤ Cϱ^{1/6}. So |x−x̃| ≤ Cϱ^{1/6}.
- By (4.6) the 𝗆₂-mass is ≤ CM^{2ω}ϱ^{β/6}. Summation gives |𝓞̃_i^2| ≤ CM^{4ω+ω₁+d/K−β/6} ≤ CM^{-ω₁/5}.

**It contains the normal type.** Let (G_{i+1}) hold and let o have normal type at i.
- By (4.11), dist(𝐯(x_i),L⁰) ≤ Cϱ^{1−ε″} and |x_i−y_i| ≥ c₂/5: d(L⁰,F(y_i,N_i)+R𝐯(x_i)) ≤ Cϱ^{1/5}. Also d(L⁰,ẽK₁) ≤ Cr^{-2}ϱ^{1/2}.
- F(y_i,N_i^⊥) ⊂ Σ and dist(𝐯(x_i),Σ) ≤ ϱ^{1−ε″}: d(Σ₀,F(y_i,N_i^⊥)+R𝐯(x_i)) ≤ Cϱ^{1/2}.

So o∈𝓞̃_i^2. Neither c₆ nor (4.10) is needed, and (1.1) is used only for balls. ∎

---

## 10. Uniformity and later use of the constants

- Every "large T" is one of finitely many conditions (finitely many times i, levels, classes). So T₀=T₀(Γ,β) is legitimate. It is not uniform in Γ, as the object says.
- **Interface to Section 5.** The elements built in 5.3 satisfy all conditions in the definition of 𝓞: product words are weak words, |x−q_𝐦| ≥ c₂/4, N̂∈𝔑(𝐤), L∈𝔏, (4.5). Proposition 13 is applied at i=j−u∈[K,m], where it holds. Its conclusion gives L′∈H_w for w=ϱ^{1−ε′}, since ε″<ε′ and (1−ε′)ω₁ ≥ ω₁/2.
- I also checked that every use of a constant of 3.1 in Sections 5–7 is covered by its definition, e.g. ε_g+b₁<ε₅^B, 6ω<ω₁/10, K′ε′ ≥ 1 in Case 1, the lists ≤ C𝖬^{ε′/100} (the reason for the factor 1/(k_A+2)), and the cells 𝖬^{2dε′} against ε_A,ε₅^A ≥ 400dε′.

---

## 11. What this audit does not cover

- Propositions 14 and 15 and Sections 5–7 beyond the use of the constants and the interface above (`AUDIT-C-GAP-ODD-DIMENSIONS.md`).
- The proofs of Section 2 beyond the order of the constants and the tree of Proposition 8 (`AUDIT-A-GAP-ODD-DIMENSIONS.md`).
- The theorems quoted as (T6), (T7) (sum-product theorem, Balog–Szemerédi–Gowers, Plünnecke–Ruzsa) and the statements of [D3], [E], [U], ALLDIM, P402, which I used as given.
