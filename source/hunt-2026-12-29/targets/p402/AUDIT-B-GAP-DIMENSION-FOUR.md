*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026, that had no part in writing the text. No human has checked it. The object is the first version of `NOTE-GAP-DIMENSION-FOUR.md` (Sections 0, 3, 4, 7 and 8). [D3] is `NOTE-GAP-DIMENSION-THREE.md`, [C] is `NOTE-SPHERES-OF-HALF-DIMENSION.md`, [E] is `NOTE-EVEN-DIMENSIONS.md`, [O] is `NOTE-GAP-ODD-DIMENSIONS.md`, [U] is `NOTE-ODD-DIMENSIONS.md`, ALLDIM is `NOTE-EVERY-DIMENSION.md`, P402 is `NOTE.md`, all in this folder. The findings F1 to F11 are corrected in the published version. sha256 of the original report: ca1c9be76b6354d76f5fa4c3d6ed210891ae1abf4e9a6135a73aaacd0c8dfbf8.*

# Audit B of `NOTE-GAP-DIMENSION-FOUR.md`: Sections 0, 3, 4, 7, 8

31 December 2026. Written by an AI agent. I did not look for reports of other readers of this text.

*Object.* The first version of `NOTE-GAP-DIMENSION-FOUR.md`, sha256 35fae4a04c6cd99d76e34e26e396a4edf0636087f375c09bb79db2e6a767f1cc, with `check_d4.py` (89dc3518…) and the notes that it uses; their hash prefixes agree with the header of the text. "Line n" is the line of this first version. Names as in the text: [D3], [C], [E], [O], [U], ALLDIM, P402.

*Taken as given:* the statements of Sections 1, 2 (part A), 5 (part C), 6 and the second half of 5 (part D). I read them completely, and I checked that they are used, and that they use my part, exactly as stated (Section 5 below). I did not audit their proofs.

## 1. Verdicts

**Part B as a whole: VALID WITH MINOR FIXES.** There is no gap and no wrong mathematical statement that is used. One hypothesis is missing in the statement of Proposition 3.2 (F3); it is true for all windows that occur. All other findings concern wording, scope and credit.

| Item | Verdict |
|---|---|
| Theorem A (deduction from Proposition 3.2) | VALID |
| Corollary 1 | VALID |
| Corollary 2 | VALID |
| Corollary 3 | VALID |
| Section 0, wording and history | VALID WITH MINOR FIXES (F1, F2, F4, F5, F10) |
| 3.1 constants, (3.1) | VALID |
| (3.2), (3.3), Lemma 3.1 | VALID (F6, cosmetic) |
| (3.4), (3.5) | VALID |
| Proposition 3.2 (statement and use) | VALID WITH MINOR FIXES (F3) |
| 3.4, Proposition 3.3 with (3.6)–(3.11) | VALID (F6, cosmetic) |
| (4.1)–(4.4) | VALID |
| Lemma 4.1 | VALID (F6, cosmetic) |
| Lemma 4.2 with the extension to indices | VALID |
| Lemma 4.3 | VALID |
| 7.1–7.3 with (7.1)–(7.4) | VALID (F8, cosmetic) |
| 7.4, 7.5, 7.6 | VALID (F10, cosmetic) |
| Section 8 | VALID WITH MINOR FIXES (F1, F5, F7, F8, F9, F11) |

## 2. Findings

**F3 (line 299, used in lines 695 and 725). Minor, but the only one that touches a mathematical statement.** Proposition 3.2 says only "there is a window (u,v)". By 3.3 this gives v−u ≥ N₀/2. In 7.3 one needs λ_𝐦+Tλ_𝐦² ≤ CT^{-1+6K_S/N₀} ≤ Cr, that is v−u ≥ N₀−3K_S; with v−u=N₀/2 the term Tλ_𝐦² is only O(1) and the expansion of the phase is useless. The property is true: a class is finished (6.2) only with a window that has a splitting, and by 3.4 such a window has K′=N₀−(v−u) ≤ 3K_\* ≤ 3K_S. I checked all windows of Section 6 one by one: always K_\* ≤ K′ ≤ 3K_\*, u ≥ 0, v ≤ 4N₀. *Corrected text:* "… the set of all paths is the disjoint union of ≤ C sets 𝒬 (C depends only on N₀) with the following property: there is a window (u,v) **with v−u ≥ N₀−3K_S**, for which 𝒬 is admissible and 𝒮(𝒬;u,v) ≤ T^{-ε\*}." The repair is complete.

**F1 (line 17; line 750). Minor; the text says less than it proves.** "For δ_Γ>1 the statement is contained in [E]" is true only for δ_Γ ≥ 1+η′ with a fixed η′>0. The bound ε(d,η′) of [E, Corollary 2(a)] needs ⌊(d−1)/2⌋+η′ ≤ δ_Γ and is not bounded below for δ_Γ↓1. Theorem A is uniform on [η,2]. *Corrected text:* "For δ_Γ ≥ 1+η′ with a fixed η′>0 the statement is contained in [E, Corollary 2(a)], with a bound that depends on η′; *new are the exponents 0<δ_Γ ≤ 1 and the uniformity of the bound for δ_Γ↓1.*" In 8.1, first item: "d=4: this text; for δ_Γ ≥ 1+η′ also [E]".

**F2 (line 29). Minor.** "So a family of groups along which the improvement degenerates, if there is one, must live in dimension ≥ 5." Corollary 3 is about a fixed exponent δ. Add "with a fixed exponent, or with exponents bounded away from 0" (Theorem A and Corollary 2 give this form at once).

**F5 (line 13; line 751). Minor.** For even d ≥ 4 the bound of [E], and for odd d ≥ 5 the bounds of [U] and [O], depend on a lower bound of the distance of δ_Γ to the threshold (d/2−1, resp. (d−3)/2), not only on d and a lower bound of δ_Γ. *Corrected text* (line 751): "for even d ≥ 6 and δ_Γ ≥ d/2−1+η′ ([E]); for odd d ≥ 5 and δ_Γ ≥ (d−3)/2+η′ ([U], [O]); here the bound depends on d and η′". In line 13 add "with a bound that also depends on the distance of δ_Γ to this threshold".

**F7 (line 753, last sentence). Minor.** "By `NOTE-OBSTRUCTION-DIMENSION-FIVE.md` this is not only a defect of the proof" is stronger than this note. The note concerns "every argument that bounds the iterated sum (8.2) of [D3] by estimating classes of words separately", for 0<δ ≤ ⌊(d−2)/3⌋ (in its 4.5: a dense set of exponents and the end point), and it says "We say nothing about proofs of another kind". *Corrected text:* "By this note, for δ ≤ ⌊(d−2)/3⌋ (a dense set of exponents and the end point), this is a limitation of every argument that estimates classes of words separately, unless one has a new estimate for short sums; the note says nothing about other proofs." In line 29 "for which one needs an additional estimate" should be, for the same reason, "for which this method needs an additional estimate". In the paragraph of line 753 "*Open:* d ≥ 5 and δ_Γ ≤ ⌊d/2⌋−1" should except the groups of Corollary 2 and the groups with a limit set in a round p-sphere, p<d, with δ_Γ>⌊p/2⌋−1 ([O, Corollary 3] and the remark after its proof).

**F4 (line 9). Cosmetic.** [U] and ALLDIM are used "only for the corollaries and for the history". They also enter Theorem A, through Section 2 ([E, (T6)] is [U, Proposition 3.1], [E, (T7)] is [U, (Q4), (Q5)]) and through the coding ([E, (T1)], [D3, Lemma 5]). Write "*directly* only for …".

**F6 (Lemma 3.1(b), Lemma 4.1, Proposition 3.3). Cosmetic.** (a) In Lemma 3.1(b) say 0 ≤ i ≤ 5N₀, and that the sums in 𝗆₁ and 𝗆₂ run over left and right parts of paths (words; |y−p_{e₁}| ≥ c₂ if i ≥ 1). The proof uses this (|z−q_l| ≤ Cr^i, ≤ C words l for given z), and for other sequences of letters x_i=p_{e_{i+1}⋯e_n} need not exist. (b) In Lemma 4.1 "for all i" means 0 ≤ i ≤ 5N₀, in the second claim of (a) i+1 ≤ 5N₀. (c) In Proposition 3.3 "Let T be large" should be "T ≥ T₀(Γ,η), where T₀ does not depend on f₁,…,f_ν"; the proof gives this, and Section 6 needs it. (d) [C, Proposition 3] counts elements of Γ, the proof counts words; the step between them is [D3, (4.3)] (every γ is the product of ≤ C weak words of a given length). One could say so.

**F8 (line 697). Cosmetic.** AUDIT-C does not give "two further derivations" of (H). *Corrected text:* "(`AUDIT-C-GAP-DIMENSION-THREE.md`, §3(c), checks this source for every n; its §4.5 gives a direct argument for (H) for every n; its §4.1, written for d=3, proves the passage from the main estimate to the gap without (H).)"

**F9 (line 757; line 759). Cosmetic.** (a) L. Stoyanov treats higher dimensions already: arXiv:2302.11708v3 says in its introduction that the gap was first proved by Naud in dimension 2 and generalised by Stoyanov to higher dimensions. (b) Backus, Leng and Tao use Dolgopyat's method for a fractal uncertainty principle, not for a transfer operator, and obtain the gap from it. (c) They and Baker, Khalil and Sahlsten assume that Γ is Zariski dense. *Corrected text* (line 757): "… is Dolgopyat's method, used for gaps by Naud (surfaces) and Stoyanov (also in higher dimensions); A. Backus, J. Leng and Z. Tao, arXiv:2302.11708v3, use it for a fractal uncertainty principle in every dimension and obtain the gap from it; S. Baker, O. Khalil and T. Sahlsten, arXiv:2407.16699v3, use L²-flattening; both texts assume that Γ is Zariski dense." (d) 8.4 claims a little more than `check_d4.py` does: of the seven inequalities in (3.1) the script tests three, (3.9) for one block, and for the phase only the exact identity for |y′−𝐦(x)|², not the power −2s. *Corrected text* (line 759): "… (3.9) for k=1 …, and the formula for |y′−𝐦(x)|² in 7.3 were tested …, and some of the inequalities between exponents in (3.1), …". My own scripts (Section 7) cover the rest of Part B.

**F10 (line 19; line 742). Cosmetic.** e(Γ) is not defined in the text; add: "e(Γ)=β_d^\*(Λ_Γ)−(d/2−δ_Γ), the gain of the best exponent in the uncertainty principle over the volume bound, [U, §0]". In 7.5 say, as [D3, 9.1] does, that ψ_a,w_a are now functions on R^d. In 0.1 "one of a finite number of 2-spheres" means "at most 2𝗁^{-2000} spheres", a small power of T.

**F11 (line 755). Cosmetic.** "[D3] … (audited by three AI agents)" and "[C, Proposition 3] … (audited by two AI agents)". By the headers of these notes the auditors divided the work: Sections 1, 4 and 6, 8 of [D3] were each read by one auditor (reports A, B, C), and Proposition 3 of [C] by one (report A). Write "each part by one of three (two) AI agents".

## 3. The sections one by one

**(a) Section 0.** i(Γ) is the number of [D3, §0] and [U]; e(Γ) see F10. The theorems quoted for other dimensions have the stated ranges (F1, F5 for the dependence of the bounds). *Corollary 1:* ALLDIM, Theorem D(b), holds for d ≥ 3 and every 0<δ ≤ ⌊(d−1)/2⌋, end point included, and gives for every η>0 a group with δ_Γ=δ *exactly* for which no exponent >d/2−δ+η is admissible. For d=4 this is every δ ∈ (0,1]. e(Γ) ≥ 0, so the infimum is 0. *Torsion:* a torsion-free subgroup of finite index (Selberg) has the same limit set, so the same δ and e. *Orientation:* a pole for Γ is a pole for Γ⁺ (7.4), so i(Γ) ≥ i(Γ⁺); Γ⁺ is again torsion-free, non-elementary, convex cocompact with the same δ. *δ_Γ=2:* this is d/2, so there are no poles with Re s>δ_Γ, and nothing in Sections 3, 4, 7 uses δ<2.

**(b) 3.1.** Order: η → β, ω₁, κ₁ → A, b₁, b₀, ω → k, ε₅, ε₆ (Theorem 2.1 with d=4, κ=κ₁, this ω, ε=¼) → c_\* → N₀. Nothing is used before it is chosen, and no exponent depends on Γ (κ₁=a₂η2^{-7} by [C, Proposition 3]). N₀=10^{14}k²j, K=1000j, K_S=10⁷kK=1000K₄ are integers, also K_\*/1000 at both scales. q depends only on k. (3.1), both scales: w^{ω₁} ≤ ϱ_\*^{b₁ω₁} ≤ ϱ_\*^{b₀ω₁}=𝗁^{10⁴} (equality for w₀); 10ωK_\* ≥ 1000; w ≥ ϱ_\*^{5b₁/4} gives w^{80} ≥ ϱ_\*^{1/1000}=r^{K₈} and w^{4000} ≥ ϱ_\*^{1/20}; 𝗁^{-20/η} ≤ w^{-20ω₁/(10⁴η)}=w^{-6.7·10^{-10}}, since ω₁/η=10^{-6}/3; A/22=12.03. All verified again in exact arithmetic for η ∈ {1,10^{-1},10^{-6}} and k up to 10⁹.

**(c) 3.2, 3.3.** (3.3): y_{i′}=g^{-1}(y_i), g=e_{i+1}⋯e_{i′}, |g^{-1}(z)−q_g|=λ_g/|z−p_g|, and |y_i−p_{e_{i+1}}| ≥ c₂−Cr; the same for x_i. *Lemma 3.1:* substitution z=(e₁⋯e_i)^{-1}y with density |l′(z)|^δ ≤ Cr^{-iδ}, and ≤ C words l for given z, because |z−q_l| ≤ Cr^i; for the right parts [D3, (4.3)], r^{n−i′} ≤ T^{-2} as i′ ≤ 5N₀; Fubini for general 𝖠. (b) is the case i′=i. *(3.4), (3.5):* r^{uδ}Σ_l∫1[(y,l,𝐦) ∈ 𝒬^-]dμ ≥ cμ(Y(𝐦)) since |l′| ≥ cr^{-u}, and r^{(n−v)δ}#{R} ≥ cμ(X(𝐦)) by covering with the balls B(p_R,C₃r^{n−v}).

**(d) 3.4 and Proposition 3.3.** A range is an interval, and two of the k+2 sets are separated by a fixed part of length ≥ 6K′; so a compatible range concerns A and one coordinate only, *and every range of length ≤ 6K′ is compatible with every splitting*. The conditions for a path concern y and e₁, or two neighbouring letters, so they are of this kind. Hence every combination of values from 𝖯_A^-, 𝓑_h(A), 𝖯_A^+ is a path with the prescribed values. *Linearisation:* by [D3, (1.5)] λO is multiplicative with the factors |e|^{-2}R_e at the junctions; replacing the q-points and p-points of long products by those of the neighbouring blocks costs O(r^{6K′})=O(τ); so (3.9) holds, and the error in the phase is O(𝖬τ)=O(𝖬^{-5}). *(3.10):* two Cauchy–Schwarz inequalities and Jensen; the b_h range over the full product ∏𝓑_h(A), which is allowed because the terms are ≥ 0; ∫∫E_A e^{i𝖬⟨ζ,Hz⟩} ≤ 𝒥_A. *Subsets:* P(·)=#(·∩𝓑_h(A))/#𝓑_h(A) ≤ P_h(A)^{-1}#(·)/#𝓑_h ≤ C𝖬^{ε₅/2}ρ^{κ₁}, which is (2.1); [C, Proposition 3] holds for all x,y ∈ B₀, t ∈ R, τ^{1/6} ≤ ρ ≤ ρ₀, and τ^{1/6}=𝖬^{-1} is exactly the lower end in (2.1). *The sets:* P_A⁰(D) ≥ 𝖬^{-ω} gives ξ′ with P_A(ξ′+D) ≥ 𝖬^{-ω}, so μ(D₁) ≥ 𝖬^{-2ω}; m⁰(𝖥) ≥ c𝖬^{-2ω}; and 𝖬^{-3ω} ≥ ϱ_\*^{9ω} ≥ C𝗁. (3.8): errors 𝖬^{-3/4}+τ+r^{n−v} ≤ Cϱ_\*^{3/4}. *The Remark after the proof is respected:* Sections 5 and 6 use of 𝖥,𝖣,𝖣′ only the sizes, (3.8), and the values of functions with compatible ranges.

**(e) Section 4.** (4.1)–(4.3): chain rule for the orthogonal parts, (1.2), and |y_{i′}−q_𝐠| ≤ Cr^{i′−i}. (4.4): widths w/2+Cw²+Cϱ_\*<w and w+Cϱ_\*<2w. *Lemma 4.1:* the exceptional set is a union over ≤ 5N₀+1 times, and for the sets 𝖤_e over the letters: Σ_eCr^δw^{β/10} ≤ Cw^{β/10} by Lemma 3.1(a). So one bound for all times is right, because N₀ is fixed. *"𝗍_i at y_i is a function of y_i alone":* right; for y_i ∉ 𝖤_{w,w} all L ∈ H_w with y_i ∈ L^{[2w]} are within w^{2/5} of each other, and dir(L,y_i) is defined by L and y_i, because L^{[2w]} contains a point at distance ≥ c₂/12 from y_i; this is the reason for the second condition in (1.6). *Lemma 4.2:* Lemma 1.2 with l=1, ς=w, ϵ=2w⁶ gives ϵ₁=Cw². (i), (ii): five circles through 𝐯(y), and (1.7) applies because Cw² ≤ w/2. (iii): a 3-sphere B with dir(B,x)=t^⊥; by (R) a circle ẽL₀ through x,y whose direction at x is within 1/9 of t, so its component along t is >½; Lemma 1.1(c). The exponent: r^{-4}w^{7β/10−ω₁} ≤ w^{ω₁}. Then |𝓔|² ≤ C(w^{ω₁}+w^η) ≤ w^{4ω₁/5}. *Indices:* 𝗁^{-2500}w^{2ω₁/5} ≤ w^{(2/5−1/4)ω₁}=w^{3ω₁/20} ≤ w^{ω₁/7}. *Lemma 4.3:* with l̂, B, 𝐠, L₀ fixed the two-dimensional space S₁ is fixed; width Cw^{3/4}/(½w^{1/4})=Cw^{1/2}; the sum over 𝐠 costs C, not a power of r, because r^{(j−i)δ} is part of the measure; 𝗁^{-2500}w^{-ω₁+β/2} ≤ w^{β/5}. In its use r^{-12K₈}ϱ_\*^{1/23}=ϱ_\*^{1/23−12/1000}, 1/23−0.012=0.0315>1/40.

**(f) Section 7.** I went through [D3, Section 8] line by line with n=7N₀, r^n=T^{-7}. The length 7N₀ gives 3N₀ letters after v ≤ 4N₀, so g^{-1}(y),z\* are within CT^{-3} of q_{R₀}, |s|T^{-3} ≤ r, and G depends only on R. Σ_𝐞|(g^{-1})′(y)|^σ ≤ Cr^{n(σ−δ)} ≤ CT^{7ε}. The identity for |(g^{-1})′(y)| is the chain rule with |𝐦x−𝐦x′|²=|𝐦′(x)||𝐦′(x′)||x−x′|². |y′−𝐦(x)|²=|y′−p_𝐦|²(1−2λ_𝐦E_𝐦+O(λ_𝐦²)), so the power −2s gives e^{2iTλ_𝐦E_𝐦}+O(λ_𝐦+Tλ_𝐦²). Replacing p_R by x costs CTr^{v−u}r^{n−v}=CTr^{n−u} ≤ CT^{-2}. The coefficient is a product of φ_y(p_{e₁}) and of functions of two neighbouring letters, so it factorises over (y,l,𝐦) and (𝐦,R), also for u=0. |α_𝐦| ≤ Cr^{-u(δ−σ)}; |β_𝐦| ≤ CF_max r^{(n−u)σ−(n−v)δ}=CF_max r^{(v−u)δ}r^{-(n−u)(δ−σ)}; together r^{-n(δ−σ)} ≤ T^{7ε}. [D3, Lemma 22] with m=2N₀ gives T^{2ε}. So F_max ≤ CT^{9ε}(T^{-ε\*}+T^{-1/N₀})F_max, and ε(η)=min(ε\*,1/N₀)/20 leaves T^{-11ε(η)}. [D3, Lemmas 21, 22] and [D3, 8.2] do not depend on the dimension; the extension of f to C¹ needs only σ>δ−1. (H) is used only for s ∉ R; for these the exceptional set −n/2−½N₀ of λ₀=s−n plays no role. *7.5:* i(Γ) ≥ e(Γ) is [U, (Q8)]. p ≤ 3: [D3, Corollary 2] allows all δ_Γ with δ₀ ≤ δ_Γ ≤ d/2. p=4, δ_Γ ≥ 3/2: e(Γ)=e(Γ_S) by [U, (7.1) and Lemma 7.1]; [E, Theorem E] with d=4 and ½ holds also for δ_Γ>2; if Λ_Γ=S, then e(Γ) ≥ δ_Γ−p/2=2. p=4, δ_Γ<3/2: Proposition 3.2 for Γ_S; determinants of O_γ are not used in Sections 1–6; f ∈ 𝒟′(R^d), and only points of R⁴ and O_γ|\_{R⁴} enter the phase. ε′(η) is the minimum of three numbers that do not depend on d. *7.6* is right with η=min(δ,1).

**(g) Section 8.** Nothing is claimed as proved that is not proved, except the last sentence of 8.1 (F7). The sentences about papers: see F9 and Section 8 below.

## 4. Second derivations

### 4.1 Lemma 4.2 (the step I find most critical)

The text squares over the left data. I square over the right data; then Lemma 1.2 is used with the roles of x and y exchanged, and the letter e_{i+1} is fixed. Let (R) hold, and let a left datum be λ=(l̂,ν), a right datum ϱ̂=(R̂,ν′), with the measures m₁=𝗆₁⊗𝖭₁, m₂=𝗆₂⊗𝖭₂. By Cauchy–Schwarz

 |𝓔|² ≤ m₁(1)∫∫m₁{λ: (λ,ϱ̂),(λ,ϱ̂′) ∈ 𝓔}dm₂(ϱ̂)dm₂(ϱ̂′).

Fix ϱ̂,ϱ̂′ with the points x,x′ (the values of x_i) and the lines t,t′. Let λ be in the set, y=y_i(l̂), n=n(λ). As R_{x−y} is an orthogonal involution, (4.5) gives d(n,R_{y−x}t) ≤ w⁶ and d(n,R_{y−x′}t′) ≤ w⁶, so d(R_{y−x}t,R_{y−x′}t′) ≤ 2w⁶.

- *|x−x′|<w:* for given ϱ̂ these ϱ̂′ have measure ≤ Cw^η by Lemma 3.1(b) and (1.1).
- *|x−x′| ≥ w:* Lemma 1.2 with (y;x,x′;t,t′) in the place of (x;y,y′;N,N′), l=1, ς=w, ϵ=2w⁶, ϵ₁=Cw².
 - (i), (ii): y ∈ G^{[Cw²]} for one of five circles G with 𝐯(x) ∈ G that depend only on ϱ̂,ϱ̂′. As (y,x) is w-free, (1.7) and Lemma 3.1(b) give m₁-measure ≤ Cw^{ω₁}.
 - (iii): y ∈ B^{[Cw²]}, B=F(x,t^⊥)+R𝐯(x′), and dir(B,x)=t^⊥ up to Cw². The letter e=e_{i+1} is the first letter of R̂, so it is *given*. By (R) there are L ∈ H_w with y_{i+1},x_{i+1} ∈ L^{[2w]} and L₀ ∈ 𝓛_w with d(L,L₀) ≤ w^{3/4}. So y,x ∈ (ẽL₀)^{[w^{7/10}]}, and dir(ẽL₀,x) is within 1/9 of t; its component along t is >½, so it is not contained in dir(B,x) up to ½. By Lemma 1.1(c) y ∈ S₁^{[Cw^{7/10}]}, dim S₁=2, where S₁ depends only on ϱ̂,ϱ̂′,L₀. By Lemma 1.3(a), Lemma 3.1(b) and (1.1) the measure is ≤ 2w^{-ω₁}·Cw^{7β/10} ≤ w^{ω₁}.

So |𝓔|² ≤ C(w^{ω₁}+w^η) ≤ w^{4ω₁/5}, the bound of the text, and no factor r^{-4} is needed. For (L) use two left data with e=e_i, the last letter of l̂, B=F(y,n^⊥)+R𝐯(y′) and ẽ^{-1}L₀, whose direction at y is within 1/9 of n. So each of (R) and (L) can be proved with either order of the two sides. This confirms the lemma, and it shows that the condition "within 1/10" is used only to exclude dir(L) ⊂ t^⊥ (resp. n^⊥).

### 4.2 Proposition 3.3 (operator norms and the contrapositive)

*(a) The bound for one word.* For 𝐦=a₀b₁⋯b_ka_k with b_h ∈ 𝓑_h(A) let H=X₁⋯X_k, and let 𝖪 be the operator L²(X_A,μ) → L²(Y_A,μ) with the kernel e^{i𝖬⟨ξ(y′),H𝗎(x)⟩}. Then |∫∫α_𝐦β_𝐦e^{…}| ≤ μ(Y_A)^{1/2}μ(X_A)^{1/2}‖𝖪‖+O(𝖬τ)μ(Y_A)μ(X_A), and

 ‖𝖪‖⁴ ≤ ‖𝖪𝖪\*‖²_{HS}=μ(Y_A)²μ(X_A)²I_A(H), I_A(H)=∫∫e^{i𝖬⟨ζ,Hz⟩}dP_A⁰(ζ)dν_A⁰(z) ∈ [0,1].

So the integral is ≤ μ(Y_A)μ(X_A)(I_A(H)^{1/4}+C𝖬τ), *whatever the dependence of α_𝐦 and β_𝐦 on 𝐦 is*. By Jensen 𝖤_AI_A(H)^{1/4} ≤ (𝖤_AI_A(H))^{1/4} ≤ 𝒥_A^{1/4}. This is (3.10).

*(b) The contrapositive.* For A with P_h(A) ≥ 𝖬^{-ε₅/2} and μ(Y_A),μ(X_A) ≥ 𝖬^{-ω} let 𝖤𝗏_A be the event that D,D′ as in (3.11) exist, and call A *rich* if P(𝖤𝗏_A) ≥ 𝖬^{-ω}. If A is not rich, then 𝒥_A<𝖬^{-ε₆} by Theorem 2.1. Let 𝖥 be the set of the 𝐦 with A rich and (b_h) ∈ 𝖤𝗏_A; for these 𝐦 the sets 𝖣(𝐦),𝖣′(𝐦) of the text have (3.7), (3.8) and the prescribed values. We have r^{(v−u)δ}#𝖥 ≥ c𝖬^{-ω}Σ_{A rich}r^{|A|δ}∏P_h(A). Suppose that r^{(v−u)δ}#𝖥<𝗁. As 𝗁=ϱ_\*^{10ω} ≤ 𝖬^{-10ω/3}, the rich A have together a weight ≤ C𝖬^{-7ω/3}, and (3.10) gives

 𝒮(𝒬;u,v) ≤ C(𝖬^{-5}+𝖬^{-7ω/3}+𝖬^{-ε₆/4}+𝖬^{-ε₅/2}+𝖬^{-ω}) ≤ 𝖬^{-c_\*}, c_\*=min(ε₅,ε₆,ω)/8.

So 𝒮>𝖬^{-c_\*} implies r^{(v−u)δ}#𝖥 ≥ 𝗁. The margins in the choice of c_\* and 𝗁 are confirmed.

## 5. The interface with the other parts

- *Theorem 2.1* is used with d=4, κ=κ₁, the ω of 3.1, ε=¼, and P_A⁰,ν_A⁰ on a ball whose radius depends on Γ only. The measures are arbitrary there and M₀ depends on C₀ only, so uniformity in A is given.
- *Lemmas 1.1–1.3* are used with their hypotheses: |x_i−y_i| ≥ c₂/3 ≥ c₁; w₁=w₀^A ≥ w₀^{1000} for 𝖤_{w₀,w₁}; r^{-2} ≤ w^{-1/100}.
- *Use of Proposition 3.3 in Sections 5, 6.* It is applied only to windows with K_\* ≤ K′ ≤ 3K_\* that have a splitting; there is room, since (2k+1)·6K′ ≤ 54kK_S<N₀/2. Ranges longer than 6K′ occur only for 𝖺,𝖻,𝖼, for 𝖺^-,𝖻^-, and for the functions of an earlier application of Propositions 6.1, 6.2. In all cases of 6.3–6.5 the intervals 𝖨_h are placed so that these ranges meet at most one of the sets (−∞,u], (v,∞) and no 𝖨_h. I checked every case.
- *Use of Lemmas 4.2, 4.3 in Sections 5, 6:* Lemma 5.4 Step 2, (B2), Proposition 6.2, Cases 3.1, 3.2.1, 3.2.2; Lemmas 5.7(b), 5.11. Levels, numbers of indices (≤ 𝗁^{-2500} pairs), (R) or (L), and the additional parameters R̄ or (ȳ,l̄) with masses ≤ C are as required. The errors w^{1/22}, Cw^{1/16}, Cw^{1/19} are ≤ w₀⁶, as A/22>12.
- *(6.1)* gives T^{-ε\*} with ε\*=K min(c_\*,b₀ω₁/9)/(2N₀), which depends only on η. The number of the sets 𝒬 is bounded in terms of N₀. All windows have v ≤ 4N₀, which 7.3 needs.

## 6. Attempts to break the statements

- *Γ cocompact on H²⊂H⁵ or H³⊂H⁵* (Λ a round circle, δ=1, or a round 2-sphere, δ=2). A distribution on Λ=S^p with (7.1) has, by its Poisson transform on the compact quotient Γ\H^{p+1}, a real eigenvalue s(p−s), so Re s=p/2 for s ∉ R; transversal derivatives of order j replace s by s+j. So i(Γ)=p/2=½ or 1. No contradiction, also at the end point δ=2.
- *Lemma 4.2 without (R) and (L) is false.* Let Λ lie in a hyperplane R³ ⊂ R⁴ with constant normal line n=t. Then R_{x−y}n=n for all x,y ∈ Λ, so (4.5) holds for all free pairs. With (R) there is no contradiction: a circle that carries mass ≥ w^{ω₁} is almost tangent to R³, so its direction is not near n. So the hypothesis is needed, and it is used at the right place (case (iii)).
- *A circle C and a linked 2-sphere Σ₂.* In R⁴=R²×R² with C the unit circle in R²×0 and Σ₂=0×R², the tangent t(x) of C satisfies R_{x−y}t(x)=t(x) for y ∈ Σ₂. It turns with x and stays in the normal plane of Σ₂ at y. This is what Lemmas 4.2 and 5.4 predict.
- *Ranges that are not compatible.* In a toy model (all paths of length 11 over a free group on two letters, k=2) recombination fails for 28–36 % of the combinations as soon as one range is not compatible; with compatible ranges it never fails (0 of 45 927 to 187 110 combinations in each of six tests).
- *Windows with v−u=N₀/2:* the expansion in 7.3 fails (F3).
- *Limit cases* η=1, δ=2, u=0, i=0, i=j, empty words l or 𝐠, i_c=v−K/4: all right.

## 7. Computations (no part of a proof)

The programs and their outputs are in `checks/gap-dimension-four-audit-b`.

- `exps.py`, exact rational arithmetic: every inequality between exponents in (3.1), 3.4, Lemmas 4.1–4.3 and 7.3, for both scales and all levels. All true.
- `mobius.py`, 80 digits, 60 random groups with 5 generators and contraction 10^{-3}: product formula 3·10^{-55}; (3.9) for k=3, relative error/τ ≤ 4.1; |p_𝐦−p_{a₀}|/λ_{a₀} ≤ 1.4, |q_𝐦−q_{a_k}|/λ_{a_k} ≤ 1.7; (4.2) 10^{-77}; (4.3) distance/λ_𝐠 ≤ 1.8; the identity for |(g^{-1})′(y)| in 7.3, 2·10^{-80}; the expansion of |y′−𝐦(x)|^{-2s} with complex s and Tλ=10³, error/(λ+Tλ²) ≤ 1.02.
- `lemma12.py`, 25 541 configurations, many of them nearly degenerate: the three cases of Lemma 1.2 with l=1; distance to the nearest of the five circles or the 3-sphere ≤ 1.5·ϵ^{1/2}/|y−y′|; in case (iii) dir(B,x)=t^⊥ with constants that do not grow for ϵ₁ from 10^{-4} to 10^{-6}.
- `recomb.py` (Section 6) and `cs.py` (the inequality in 4.2(a): largest quotient 1.0000).
- The author's `check_d4.py`: errors ≤ 5·10^{-11} in the identities, 7·10^{-10} in (4.3), where the distance need not be 0; all lines on exponents true.

## 8. Quoted papers that I read in the source

- C. Hadfield, arXiv:1708.01200v1 (August 2017), Section 6, last proposition: Γ ⊂ SO₀(1,n+1) convex cocompact without elliptic elements, λ₀ ∉ −n/2−½N₀; the push-forward from Res^j_{A,m}(λ₀)∩ker tr∩ker ∇_- to Res^j_{Δ,m}(λ₀+n) is an isomorphism, and the lifts are given by distributions with support in the limit set. With m=0, j=1, λ₀=s−n this is (H) for every n ≥ 2. The use in 7.1 and 7.5 is right.
- J. Bourgain and S. Dyatlov, arXiv:1704.02909v2, main theorem, Remark 3 after it and the paragraph before the subsection on higher dimensions (ε₀ depends only on δ and can be chosen increasing in δ). The sentence in line 13 is right.
- A. Backus, J. Leng and Z. Tao, arXiv:2302.11708v3, introduction; S. Baker, O. Khalil and T. Sahlsten, arXiv:2407.16699v3, introduction and the remarks on the dependence on C. The sentences are right up to F9.
- W. He, arXiv:1611.09639v2, Lemma 30 (the "approximate ring" of the f with N(X+fX) ≤ δ^{-ε}N(X)), and W. He and N. de Saxcé, arXiv:1806.06375v3, Theorem 2.3. The descriptions in 8.2 and 8.3 are right.

## 9. Limits of this report

- Sections 1, 2, 5, 6 are taken as given, except for the interface. The notes that the text uses were read at the places that are used; their proofs were not audited again, except [D3, Section 8], which I went through line by line for general d.
- The record of Q. Peng and P. Wu (doi:10.5281/zenodo.25736469) could not be read (the server refused access). The sentence about it in 8.3 agrees with [D3, 9.4(f)] and [C, §0], but I did not compare it with the record.
- I made no search of the literature. No claim of novelty was checked.
- My second derivations are independent of the text in the order of the steps, but they use the same Lemmas 1.1–1.3, 3.1 and Theorem 2.1.
