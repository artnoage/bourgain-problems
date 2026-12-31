*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026, that had no part in writing the text. No human has checked it. The object is the first version of `NOTE-GAP-ABOVE-OBSTRUCTION.md` (Sections 0 and 8, the reduction, the corollaries and the logic of the whole). [X] is `NOTE-GAP-EVEN-DIMENSIONS.md`, [D3] is `NOTE-GAP-DIMENSION-THREE.md`, [C] is `NOTE-SPHERES-OF-HALF-DIMENSION.md`, [E] is `NOTE-EVEN-DIMENSIONS.md`, [O] is `NOTE-GAP-ODD-DIMENSIONS.md`, [U] is `NOTE-ODD-DIMENSIONS.md`, ALLDIM is `NOTE-EVERY-DIMENSION.md`, P402 is `NOTE.md`, OBS is `NOTE-OBSTRUCTION-DIMENSION-FIVE.md`, all in this folder. The findings P1 to P8 are corrected in the published version, and S2 to S8 are taken into account in the problem sheet, in the other public files and in the older notes; S1 is about a draft that is not published. sha256 of the original report: cda247ab476dcaa1a8ae54c8ac0ef0b1abc9cb28a6563d83441066443b961655.*

# Audit 4 of `NOTE-GAP-ABOVE-OBSTRUCTION.md`: Sections 0 and 8, 3.1 and 3.2, the reduction to [X] for every d, the corollaries, the texts for the public files, the logic of the whole; Section 7 as second reader

**Object.** The first version of `NOTE-GAP-ABOVE-OBSTRUCTION.md`, 92815 bytes, sha256 575feda0ab36625064515e9496c682cafa78bff44b2be4161305f17a3e15c6e8 (checked), with three corrections of the author, and a draft of the author for the changes in the problem sheet and in the other public files (below: "the sheet text"; the draft itself is not published). Line numbers of the text refer to the first version; from Section 1 on, line n of it is line n+6 of the published version. Abbreviations are those of the text; [X] is the published `NOTE-GAP-EVEN-DIMENSIONS.md` (62752547…), [D4] is `NOTE-GAP-DIMENSION-FOUR.md`, [U] is `NOTE-ODD-DIMENSIONS.md`, "the sheet" is the sheet of P402. Public files are quoted as of commit 2b08191f of this repository.

**Result.** *Part 4 as a whole: VALID WITH MINOR FIXES.* I found no gap and no wrong step in a proof.

- Proposition 3.1 follows from Claims 1 and 2, Theorem Y follows from Proposition 3.1, and Corollaries 1 to 4 follow as the text says.
- The parts of [X] that are used hold for every d. Nothing in them depends on the decision tree of [X], and [X, Section 7] needs no more about the windows than what is proved here.
- Section 7 is correct (second reader).
- The corrections concern the list of sources (P1), references and wording (P2–P8), and the texts for the public files (S1–S8). In the latter some sentences with the old range are missing in the list of changes, and for some listed sentences it is not enough to replace the range.
- Section 4 has second derivations of Section 7, of (3.1) and of the passage from the main estimate to resonances. The first one gives a slightly stronger form of Claim 2 with a shorter proof.

## 1. Verdicts

| Statement | Verdict | Finding |
|---|---|---|
| Header (list of the used notes) | VALID WITH MINOR FIXES | P1, P2, P4 |
| Definitions in Section 0, (0.1) | VALID | |
| Theorem Y, as a consequence of Proposition 3.1 | VALID | P8 (a remark after it) |
| Corollary 1 | VALID | |
| Corollary 2 | VALID | |
| Corollary 3 (with its proof in 8.1) | VALID | |
| Corollary 4 (with its proof in 8.1) | VALID | |
| 0.1 | VALID WITH MINOR FIXES | correction 1 of the author |
| 0.2, 0.3 | VALID | |
| 3.1: (3.1) from α_{p−1}(Γ) ≥ α₀, with β=α₀/9 | VALID | |
| 3.1: "Parts of [X] which are used" hold for every d | VALID WITH MINOR FIXES (the claim is right, the list is incomplete) | P1, P6 |
| 3.2, the constants and their order | VALID | P3 |
| 3.3, 3.4; Proposition 3.1 from Claims 1 and 2 | VALID | |
| Proposition 3.1 ⇒ Theorem Y | VALID | |
| 3.5, (3.4)–(3.6) as quotations of [X] | VALID | correction 3 of the author |
| Lemma 7.1 (second reader) | VALID | |
| Claim 2 (second reader) | VALID | |
| 8.2, 8.4 | VALID | P8 |
| 8.3 | VALID WITH MINOR FIXES | P1, P2, P7 |
| 8.5 | VALID WITH MINOR FIXES | P5 |
| Corrections 1, 2, 3 of the author | VALID | |
| Sheet text, Section 1 | VALID WITH MINOR FIXES | S1, S8 |
| Sheet text, Section 2 (item (11) and "Beyond the question") | VALID WITH MINOR FIXES | S2, S3, S4, S7 |
| Sheet text, Section 3 (list of pointers) | VALID WITH MINOR FIXES | S5, S6 |
| Logic of the whole | VALID | |
| **Part 4 as a whole** | **VALID WITH MINOR FIXES** | |

I read Sections 1, 2, 4, 5 and 6 completely three times and found no error; their verdicts belong to the other auditors.

## 2. Findings

### 2.1 The text

**P1. The list of sources is incomplete. Minor.**
- *Place:* header, lines 5–8; 8.3, line 506.
- *What is wrong:* The header says that [E] and ALLDIM are used "only for the corollaries, the history and the discussion". But Theorem Y depends on them, and on [U], through the quoted results. The proof of [X, Theorem 2.1] uses [E, (2.1), (2.2)], Steps 1 to 3 and the beginning of Step 4 of the proof of [E, Proposition 1], and [U, Proposition 3.1] (this is (T6) of [E]). [C, Lemma 1 and Proposition 3] use [E, Section 1 and Lemma 4]. The coding, (T1) of [E], comes from ALLDIM, §2. 8.3(d) itself speaks of theorems "quoted in [E]". Of [D3] more is used through [X] than Section 8. And "Sections 1 and 4–6 of [X] are not used" is true for Theorem Y, but Corollary 1 for d=4 and Corollary 3 for limit sets in a round 4-sphere quote [X, Corollaries 1 and 3], whose proofs use the decision tree with p=1.
- *Corrected text* for the header, and the same list in 8.3:

> - \[X\] = `NOTE-GAP-EVEN-DIMENSIONS.md` (62752547…). *We use Theorem 2.1, 3.2–3.4 with Lemma 3.1 and Proposition 3.3, and Section 7.* They hold for every d (see 3.1 below). For Theorem Y and Proposition 3.1 Sections 1 and 4–6 of [X], in particular its decision tree, are not used, except for the conventions in 1.1. (Corollaries 1 and 3 quote [X, Corollaries 1 and 3] for d ≤ 4 and for limit sets in a round 4-sphere.)
> - [D3] = `NOTE-GAP-DIMENSION-THREE.md`: formulas of 1.2, words and (4.1)–(4.4), and through [X] also Lemma 8(ii), the proof of Lemma 9, 4.5, Lemma 14, 6.1–6.4 and Section 8.
> - [C] = `NOTE-SPHERES-OF-HALF-DIMENSION.md`: (0.2), Lemma 1 and Proposition 3.
> - Only through [X, Theorem 2.1], [D3] and [C]: [E] = `NOTE-EVEN-DIMENSIONS.md` (Section 1, (2.1), (2.2), Lemma 4, Steps 1 to 3 and the beginning of Step 4 of the proof of Proposition 1), [U] = `NOTE-ODD-DIMENSIONS.md` (Proposition 3.1), ALLDIM = `NOTE-EVERY-DIMENSION.md` (Section 2).
> - Only for the corollaries, the history and the discussion: [O], P402, OBS, [E, Corollaries 1 and 3], ALLDIM, Theorem D(b).

**P2. A wrong subsection number of [D3]. Cosmetic.**
- *Place:* line 6 ("formulas of 1.1"), line 111 ("the ball B₀ of [D3, 1.1]"), line 506 ("the formulas of 1.1").
- *What is wrong:* [D3, 1.1] contains only conventions. The formulas (1.1)–(1.6) and the ball B₀ are in [D3, 1.2]. *Corrected text:* "1.2" at the three places.

**P3. Letters with two meanings. Cosmetic.**
- *Place:* 3.2 against 2.2, 3.5 and Section 4.
- *What is wrong:* c₂ is the distance constant of [D3, 4.2] and also an exponent in (3.2); D is dim 𝔤 and also the dimension of the ambient space in Corollaries 3 and 4. The context always decides.
- *Corrected text,* one sentence after (3.2): "(The exponent c₂ has nothing to do with the distance c₂ of [D3, 4.2], which occurs only in conditions like |x−q_h| ≥ c₂/3.)"

**P4. Versions in the header. Cosmetic.**
- *Place:* lines 3–8. The hashes are those of older versions. *Corrected text:* the published ones, [X] 62752547, [D3] 90f4fd4f, [C] 02e5e381, [E] 0abf50f8, [O] 5bb1731b, ALLDIM dc5a1a3e, P402 4850246f, OBS 544c3858. I compared the versions of the last seven in the history of the repository. They differ in 1 to 4 paragraphs each, and only in sentences on later results, one qualification, one corrected remark and some credits. No proof and no formula number has changed.

**P5. A program that is not enclosed. Cosmetic.**
- *Place:* 8.5. I have not seen the program `check_above.py`. It should be published with the note, or the sentence should be deleted.

**P6. The list in 3.1. Cosmetic.**
- *Place:* line 189. The first sentence omits 3.3 of [X], where admissible sets and 𝒮(𝒬;u,v) are defined. *Corrected text:* "We use Theorem 2.1, 3.2 with Lemma 3.1, 3.3, 3.4 with Proposition 3.3, and Section 7 of [X]."
- *Optional:* The passage from the main estimate to Theorem Y could be stated as a proposition for every d, with the exact conditions on the windows; see 4.3.

**P7. Sentences on audits. Cosmetic.**
- *Place:* line 3 ("not audited"); 8.3 ("No audit has checked our remark in 3.1 that the parts of [X] used here hold for every d"). After these audits they are no longer true. The remark in 3.1 is checked in 3(a) below.

**P8. Two short sentences. Cosmetic.**
- *Line 22:* "The proof works for all p ≥ 2 and d ≤ 3p+1." This needs p ≤ d, because round (p−1)-spheres and Gr(p+2,V) are used. *Corrected text:* "The proof works for all p with 2 ≤ p ≤ d ≤ 3p+1."
- *8.2:* "These dimensions are covered by [D3] and [X]" (d ≤ 4). For d=1, 2 the sources are Bourgain–Dyatlov and P402, as Corollary 1 says. *Corrected text:* "These dimensions are covered by the results quoted in the proof of Corollary 1".

### 2.2 The texts for the public files

**S1. Where d ≤ 3p+1 enters. Cosmetic.**
- *Place:* Section 1, "a third space of dimension p+1 cannot be orthogonal to two linked p-spheres". This is only Lemma 1.4(c). The condition is also used in (a) and (b), where no pair of linked spheres occurs.
- *Corrected text:* "The condition d ≤ 3p+1 enters through one fact: a Lorentzian subspace of dimension 2p+3 of R^{d+2} has no orthogonal subspace of dimension p+1. For example, no space of dimension p+1 is orthogonal to two linked p-spheres."

**S2. Item (8) of the sheet is not in the list of changes. Minor.**
- *Place:* its last sentence, "for d=4 it cannot, by (10), and for δ>⌊(d−3)/2⌋ see (9) and (10)".
- *Corrected text:* `for \(d=4\) it cannot, by (10), and for \(\delta>\lfloor(d-2)/3\rfloor\) see (9), (10) and (11)`.

**S3. Label and list of proofs in the sheet. Minor.**
- *Places:* the label "the additional statements (4) to (10) passed hostile audits"; in "Complete proofs" the sentences "for (4) to (10) there is no second proof" and "the two notes on (10) by four".
- *Corrected text:* "(4) to (11)" in the label; "for (4) to (11) there is no independent second proof" (for d=5, 6, 8 the new note proves a part of (9) and (10) in another way, see S8); "`NOTE-GAP-ABOVE-OBSTRUCTION.md` there for (11)" in the list; "the two notes on (10) and the note on (11) by four".

**S4. "Fuchsian groups". Minor.**
- *Place:* "Beyond the question", the sentence whose beginning is changed: "would need a uniform cancellation in short sums over Fuchsian groups".
- *What is wrong:* This is right for δ<1. The new sentence speaks of a dense set of all δ ≤ ⌊(d−2)/3⌋, and there the groups act on spheres of dimension ⌊(d−2)/3⌋ (OBS, 4.5).
- *Corrected text:* `short sums over the groups that act on these spheres (Fuchsian groups, if \(\delta<1\))`.

**S5. It is not everywhere enough to replace the range. Minor.**
- *Place:* Section 3, first sentence ("In all of them it is enough to replace the range …").
- *Necessary changes:*
  - [X, 0.1], last sentence. After the replacement it would speak of an empty set of exponents. *New:* "In the other dimensions, d=7 and d ≥ 9, the exponents ⌊(d−2)/3⌋<δ ≤ ⌊(d−3)/2⌋ remained, for example d=7 and 1<δ ≤ 2. They were settled later, in `NOTE-GAP-ABOVE-OBSTRUCTION.md`, Corollary 1."
  - [X, 8.1]. *New item in the list:* "for d ≥ 5 and δ_Γ>⌊(d−2)/3⌋ (`NOTE-GAP-ABOVE-OBSTRUCTION.md`, Corollary 1, proved later)". *New first sentence of "Open":* "d ≥ 5 and δ_Γ ≤ ⌊(d−2)/3⌋, for example d=5, 6 or 7 and δ_Γ ≤ 1, except for the groups with a limit set in a round q-sphere, q<d, and with δ_Γ>⌊(q−2)/3⌋ (Corollaries 1 and 3 there)." *New last sentences:* "By Theorem Y there the exponents α_j, j=⌊(d−2)/3⌋, of the groups in such a family tend to 0; if δ is fixed, the limit sets are by Corollary 4 there, up to finitely many, not contained in round spheres of dimension <3⌈δ⌉+2. For d ≥ 5 the bound may degenerate for δ_Γ↓⌊(d−2)/3⌋; we do not know whether it does." The old text has the example "d=7 and δ_Γ ≤ 2" and the numbers ⌊(q−3)/2⌋, α_{t_d}, 2⌈δ⌉+3 and t_d.
  - [O, 0.1] has the ranges "δ ≤ (d−3)/2" and "δ ≤ d/2−2". *Add:* "(Later the range ⌊(d−2)/3⌋<δ ≤ ⌊(d−3)/2⌋ was settled, too: `NOTE-GAP-ABOVE-OBSTRUCTION.md`, Corollary 1.)"
  - [D4], line 33, "δ ≤ ⌊(p_n−3)/2⌋", is not in the list. *Add:* "and by `NOTE-GAP-ABOVE-OBSTRUCTION.md`, Corollary 4, proved later, δ ≤ ⌊(p_n−2)/3⌋".
  - [D4, 8.1]: one more item in the list, and "δ_Γ>⌊(p−3)/2⌋" → "δ_Γ>⌊(p−2)/3⌋" with a reference to Corollary 3.
- *Improvements that are not necessary:* [O, 8.1] "<2⌈δ⌉+2" → "<3⌈δ⌉+2" and "α_{t_d}" → "α_j, j=⌊(d−2)/3⌋"; there and in [D4, 8.1] "d=5 or 6" → "d=5, 6 or 7". In OBS, 4.5, the added sentence is right, and it makes the last sentence superfluous.
- For the other listed places the rule is right, and so are the proposals for [X, 8.2], [X, Corollary 4] and [O, Corollary 3].

**S6. More public files with the old range. Minor.**
- *Places:* `problems.yaml`, line 4806; `project_status.yaml`, line 10; `scripts/target_pages.py`, line 25; `papers/p402-uniform-fractal-uncertainty-kleinian-groups.tex`, line 276. In all four it is enough to replace ⌊(d−3)/2⌋ by ⌊(d−2)/3⌋.
- *Version.* These are the lines of commit 2b08191f. In 2c03ae50, the newest commit that I have seen, the place in `project_status.yaml` is line 11; the other three places and all files in the folder of P402 are unchanged. I searched 2c03ae50 for the old range, also in the form d/2−2. All other places are in the author's list, in S2, S3 or S5, or they describe what the older notes prove, and then they stay true. The audit reports are records and should not be changed.

**S7. "Not heavy, in the sense of (8)". Minor.**
- *Place:* last sentence of the new item (11). (8) defines the exponent α_m. It does not define "heavy".
- *Corrected text:* `As in (9) and (10), the condition \(\delta\ge t+\eta\) can be replaced by \(\alpha_t\ge\eta\), where \(\alpha_t\) is defined as in (8) with round spheres of dimension \(t\).` One may add Corollary 3: `If \(\Lambda\) lies in a round sphere of dimension \(q\ge5\), the same holds in every dimension \(d\ge q\) for \(\lfloor(q-2)/3\rfloor+\eta\le\delta\le\frac d2\), with a bound that depends only on \(q\) and \(\eta\).`

**S8. "The new proof is a second one". Cosmetic.**
- *Place:* Section 1, for d=5, 6, 8. The proof is a different one, but it is not independent. *Corrected text:* add "(it has the words and the deduction of the gap in common with the first one, and for d=6, 8 also the inverse theorem and the analysis of a bad window)".

## 3. Record of the check

### (a) The use of [X], [D3] and [C] for every d

| Part | What it uses | Do d=2p+2, the parity of d or the tree occur? |
|---|---|---|
| [X, Theorem 2.1] with Section 2 | (2.1) for the norms; no condition on ν and P. [E, (2.1), (2.2)], Steps 1–3 and the beginning of Step 4 of [E, Proposition 1], (T6), [D3, Lemma 8(ii), proof of Lemma 9], John's theorem | No. In [E, Proposition 1] there are a number p<d and a hypothesis on ν₀. They enter only in the choice of j before Step 1 (replaced in [X] by another one), in the bounds for N(𝖠∩B(x,r)), and from the second half of Step 4 on. [X] does not use these parts |
| [X, 3.1] | κ₁, k, ε₅, ε₆, c_\*=min(ε₅,ε₆,ω)/8, N₀ and one scale K_\*=K_S | The other numbers belong to the tree and are not used. Every ω ∈ (0,1) is allowed |
| [X, 3.2], Lemma 3.1 | words, (4.1)–(4.4) and Lemma 14 of [D3], counting | No |
| [X, 3.3] | definitions | No |
| [X, 3.4], Proposition 3.3 | splittings with K_\* ≤ K′ ≤ 3K_\*; [D3, 6.1–6.4]; [C, Proposition 3] with δ₀=β, c₁=c₂/2; Theorem 2.1 with (κ₁,ω,¼) | No. T₀ does not depend on the functions f_i (correction 3). This is needed, because the functions of 3.4 depend on T |
| [X, Proposition 3.2] | proved by the tree | Not used. Proposition 3.1 takes its place |
| [X, 7.1–7.4] | (H) for S^d; [D3, 8.1–8.5] with Lemmas 21, 22; the windows | No |
| [D3, 1.2, Lemma 8(ii), proof of Lemma 9, 4.2–4.5, 6.1–6.4, Section 8] | written for d=3 | Every step is the same for R^d; 𝔅 has the signature (1,d+1). In the proof of Lemma 9 the factors ϱ^{−3} become ϱ^{−d} |
| [C, (0.2), Lemma 1, Proposition 3] | stated for all d ≥ 1, 0 ≤ j ≤ d−1, 0<δ₀ ≤ δ | κ₁ depends only on d and δ₀ |

*All places in Sections 1 to 7 of [X] where p, d=2p+2 or the tree occur:* Section 1 (1.1: "From now on p ≥ 1 and d=2p+2"); in 3.1 the numbers ω₁, A, b₀, b₁, K, K₃, K₄, K₈, 𝗁, the levels w and the special value of ω; Sections 4–6; 7.5 and 7.6. None of them is used for Theorem Y. ω is now the number in (3.2), and 8.1 replaces 7.5 and 7.6; from 7.5 only the passage from Γ_S to Γ is taken, and it does not use the parity of q.

*What [X, Section 7] needs about the windows.* It needs exactly this. The number of classes is bounded for T → ∞. Every non-empty class is admissible for its window. v ≤ 4N₀, so that the factor G depends only on R, and n−v ≥ 3N₀. And v−u ≥ N₀−3K_S with 6K_S+1 ≤ N₀, so that λ_𝐦+Tλ_𝐦² ≤ CT^{−1+6K_S/N₀} ≤ Cr. Here K_S=K_\*=N₀/(10⁴k), and all windows of the proof satisfy this. So nothing more is needed.

*Classes.* The number of pairs (j,j′) is ≤ (5N₀/s₁)(L/s₁), independent of T, so there are ≤ C classes. The functions depend only on letters e_i with N₀/4<i ≤ 5N₀, not on y; there is no question of measurability. A range of length ≤ 2L ≤ K_\*/50 meets at most one of the k+2 sets of a splitting, because these have distances ≥ 6K_\* from each other. So every class is admissible for every window, and Proposition 3.3 applies.

### (b) The hypothesis (3.1)

- [C, Lemma 1] with j=p−1 covers all subspaces of dimension ≤ p+1, of any signature, with the exponent α/8 for every α<α_{p−1}(Γ). I read its proof. With α ∈ (8α₀/9,α₀) it gives α₀/9. The first half of (3.1) holds because β=α₀/9<α₀ ≤ α_{p−1}(Γ) ≤ δ. Also β<1.
- Planes are round spheres through ∞. The exponents α_j are defined on S^d, and on the ball B₀ the two metrics are comparable; ∞ ∉ Λ.
- C depends on Γ, through the constants for the sphere measure and the regularity of μ. The exponent does not. My own derivation is in 4.2. It gives the exponent α/4.

### (c) Theorem Y

- *Order of the quantifiers:* for all d, α₀ there is ε, such that for all Γ there is T₀(Γ,α₀), such that for all poles … . All exponents, k and N₀ are chosen from (d,β) alone.
- *Orientation.* The subgroup Γ⁺ has the same limit set, the same δ, the same measure up to a constant and the same α_j. Every pole for Γ is a pole for Γ⁺.
- *δ near d/2.* δ ≤ d/2 is used only for "no poles with Re s>δ" and so for the finiteness in the compact part. δ=d/2 is allowed. Λ ≠ S^d is automatic, since δ ≤ d/2<d.
- *Limit sets in smaller spheres.* If Λ lies in a round (p−1)-sphere, then α_{p−1}(Γ)=0, and the theorem says nothing. If Λ lies in a round j-sphere, j ≥ p, nothing in the proof is disturbed; no step uses that Γ is Zariski dense.

### (d) The corollaries

*Corollary 1.* The two numbers are

| d | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 |
|---|---|---|---|---|---|---|---|---|---|---|
| ⌊(d−2)/3⌋ | 1 | 1 | 1 | 2 | 2 | 2 | 3 | 3 | 3 | 4 |
| ⌊(d−3)/2⌋ | 1 | 1 | 2 | 2 | 3 | 3 | 4 | 4 | 5 | 5 |

They agree for d ≥ 5 only for d=5, 6, 8. All examples in Section 0 are right. For d ≤ 4 both formulas for t_d give 0, and [X, Corollary 1] is quoted correctly.

*Corollary 2.* ALLDIM, Theorem D(b) holds for d ≥ 3, all 0<δ ≤ ⌊(d−1)/2⌋ and with δ_Γ=δ exactly; the groups can be chosen torsion-free (remark at the end of 8.5 there). ⌊(d−1)/2⌋<d/2. The infimum of i(Γ) is positive by Corollary 1 with η=min(1,δ−t_d).

*Corollary 3.*
- The kernel of the action on H^{q′+1} fixes S pointwise. So it is finite, hence trivial, as Γ is torsion-free. Γ_S has the same limit set and the same exponent.
- The case Λ=S gives i(Γ) ≥ ½ (in fact i(Γ)=q′/2).
- The cases "q′ ≤ 3 and D ≤ 3", "q′ ≤ 4 and D ≥ 4", "q′ ≥ 5" are exhaustive. t_{q′} ≤ t_q, so the hypothesis is inherited.
- δ_Γ>q′/2 is possible, because only δ_Γ ≤ D/2 is assumed. It is covered by the first subcase, δ_Γ ≥ q′/2−¼, through [X, (7.5)] with η₁=¼. That bound comes from the uncertainty principle and does not need δ_Γ ≤ q′/2.
- In the second subcase δ_Γ<q′/2, and Proposition 3.1 is applied to Γ_S in dimension q′. The deduction for Γ in dimension D is that of [X, 7.5]. The bound does not depend on D.

*Corollary 4.* As p_n ≤ D, there is a subsequence with constant p_n, and Corollary 3 applies to it. From δ ≤ ⌊(p_n−2)/3⌋ one gets ⌈δ⌉ ≤ ⌊(p_n−2)/3⌋, that is p_n ≥ 3⌈δ⌉+2 ≥ 5.

### (e) 0.1, 8.2–8.5, OBS and the corrections of the author

- OBS is described correctly: a dense set of exponents below ⌊(d−2)/3⌋, and the end point as a limit from above. Three mutually orthogonal subspaces of dimension q+1 of R^{d+1} exist if and only if q ≤ ⌊(d−2)/3⌋. "Nothing is proved" for δ_Γ=⌊(d−2)/3⌋ refers to a uniform bound.
- *Correction 1* is necessary: without "bounded from below" the last sentence of 0.1 is false, see [C, Section 0]. *Correction 2* is right: the numbers agree with the published version, and its Proposition 3.2 contains v−u ≥ N₀−3K_S. *Correction 3* is right and needed, see (a).
- *8.2.* I searched all uses. d ≤ 3p+1 is used only in Lemma 1.4 (and so in 1.5(g)). p ≥ 2 is used only in Lemmas 1.1 and 1.2(b). (3.1) is used at the places that are named there. δ ≤ d/2 is used only in [X, 7.4].
- *8.3.* The statement on the four audits of [X] agrees with the published reports.
- *8.4, 8.5.* The list of new results agrees with (d). I made no search of the literature.

### (f) The sheet text

I compared every sentence with the theorem. The hypotheses and the conclusion of Theorem Y, the comparison with [O] and [X], the examples (d=7: 1<δ ≤ 2; d=9, 10: 2<δ ≤ 3; d=13: 3<δ ≤ 5), "What stays open" and the new item (11) are true statements, up to the wording in S1, S7 and S8. "With (7) and (10) such a bound now exists in every dimension d ≥ 3" is right: (7) is d=3, and (10) contains d=4 for all δ>0. The two changes in "Beyond the question" are right, with S4. What is missing is in S2, S3, S5 and S6.

### (g) The logic of the whole

*Which statement is used where.*

- Section 1: Lemma 1.1 → 1.2(b); 1.2(a), 1.3 → 1.5(b); d ≤ 3p+1 → 1.4 → 1.5(g).
- (3.1) with [D3, (4.3)] → 2.2, 3.6, 5.3, Step 2 of Section 5, (Z2) in 6.4.
- [X, Theorem 2.1], [C, Proposition 3], [D3, 6.1–6.4] → [X, Proposition 3.3] → 3.5 → 3.6 → 3.2 → 4.1 → 4.2 → (with 2.2, 1.5(b)) 4.3 → (with 5.2, 5.3, 1.5(c)–(f)) 5.1 → (6.1), (6.3).
- (6.1)–(6.4) for 𝔽₁, Lemmas 2.1(c), 3.2(b) and [X, Lemma 3.1(b)] → Claim 1.
- 4.3(iii) for 𝔽₂ with 𝖿_t=𝒞(·) → 7.1; with (6.3), (R1), 1.5(g) → Claim 2.
- Claims 1, 2 → Proposition 3.1 → (with [X, 7.1–7.4], [C, Lemma 1]) Theorem Y → Corollary 1 (for d ≤ 4: [X, Corollary 1]) → Corollary 2 (with ALLDIM, D(b)).
- Proposition 3.1 for Γ_S, [X, 7.5], [X, Corollary 3] for q=4, Corollary 1 for d ≤ 3 → Corollary 3 → Corollary 4.

*There is no circle.* The forward reference to (3.1) in Lemma 2.2 is harmless, since (3.1) is a hypothesis. The linking pairs are defined before the classes 𝒬, by the words alone. The decision tree of [X] enters only through the two quoted corollaries for d=4 and q=4, and these are not used for Theorem Y.

*Constants (3.2).* The exponents are chosen from b₀ to ω, from right to left. The numbers that decide how large the quotients must be are N, C (Lemma 1.5), C₁ (Lemma 2.2), Q₁, Q₂, Q₃. They depend only on d and β, not on ω, k or N₀. After ω come k, ε₅, ε₆ (κ₁ depends only on d and β), then c_\*, then N₀. The quantities k and N₀ enter later only through constants C and through the number of times. My own list of 54 inequalities between the exponents contains none that goes against (3.2). L ≤ K_\*/100 means σ₁ ≤ 1/(1000m); this is contained in σ₁ ≪ b₀.

*Proposition 3.1 from the claims.* N₀−L ≤ j₀ ≤ 2N₀−K_\*+L, so v₁ ≤ 3N₀−4K_\*+5L ≤ 4N₀, v₂ ≤ 3N₀−2K_\* and u₂ ≥ N₀−2L ≥ N₀/2. Both pairs lie in (u₂+s₁,v₂−s₁], because L ≥ s₁ and 6L+s₁ ≤ 2K_\*; and j₀′+2s₁ ≤ j₀+L+2s₁<j₀+3L ≤ j₁. All numbers are multiples of s₁. All pairs satisfy N₀/4 ≤ j, j′+s₁ ≤ 5N₀, so they are constant on 𝒬.

### Section 7 as second reader

*Lemma 7.1.* The spaces 𝒱,𝒱′,𝒩,𝒩′ are functions of 𝒞(h_j), w, 𝒞(h_{j′}). For h₁ ∈ H_i(𝐦) these three data do not change, by the choice of 𝖿_i. (3.3) gives Ad(a₁h₁a₂)𝒱′=𝒱 up to ϱ^{c(d)b_ℓ} with the same 𝒱,𝒱′ for all h₁, and Proposition 4.3(iii) applies. The loss is at most r^{−QL}=ϱ^{−10Qmσ₁}, which is harmless since σ₁ ≪ b_ℓ. For 𝒩 one uses the same argument at the time i′ (not its mirror image). The product a₁^{-1}h_jwa₃ is e_{i+1}⋯e_{i′}; this gives (7.1).

*Claim 2.* The blocks at j−ℓ and j′+s₁ lie in the open interval (u,v), since the pair lies in (u+s₁,v−s₁] and 2ℓ ≤ s₁. (I) uses (6.3), (R1) for the pairs of times (i,i₊), (i′,i₊), Lemma 1.4(b) twice and 1.4(c). All words between these times have lengths ≤ 2L, and n(h\*B_{i′}) ≥ ϱ^{Qσ₁}. (II) is its mirror image. The order i₊<j₁′+s₁+ℓ ≤ j₂−ℓ ≤ i₋ is right.

## 4. Second derivations

The most critical step of my part is Claim 2 with Lemma 7.1. There d ≤ 3p+1, the order of the states and the definition of a linking pair are used together, and Proposition 3.1 rests on it. My derivation is in 4.1. 4.2 and 4.3 treat the two interfaces with the published notes.

### 4.1 Section 7 without types, and a stronger form of Claim 2

**Lemma A.** *Let B,B′ ⊂ V be Lorentzian of dimension ≥ 4, let 𝒱 ⊂ 𝔤 be B-invariant and B′-invariant, and Λ²B ⊂ 𝒱. Then Λ²(B+B′) ⊂ 𝒱.*

*Proof.* 𝔩={X: [X,𝒱] ⊂ 𝒱} is a Lie algebra with Λ²B,Λ²B′ ⊂ 𝔩. As in the proof of Lemma 1.2(b), Lemma 1.2(a) gives 𝔥:=Λ²(B+B′) ⊂ 𝔩. Here 𝔥 ≅ so(1,l−1) with l=dim(B+B′) ≥ 4, so 𝔥 is simple. 𝒱∩𝔥 is an ideal of 𝔥, because [𝔥,𝒱∩𝔥] ⊂ 𝒱∩𝔥, and it contains Λ²B≠0. So 𝒱∩𝔥=𝔥. ∎

*Quantitative version.* On Gr(p+2,V)²×Gr(j,𝔤) let f=ι(B,𝒱)+ι(B′,𝒱)+max dist(X,𝒱), the maximum over the unit vectors X of Λ²B, and g=n(B)n(B′)max dist(X′,𝒱), over the unit vectors X′ of Λ²B′. Both are continuous and semialgebraic, and f=0 implies g=0 by Lemma A. So by Łojasiewicz's inequality, if n(B),n(B′) ≥ ν and f ≤ ϵ, then Λ²B′ ⊂ 𝒱 up to Cν^{−2}ϵ^{1/N}. No closures X_τ and no types are needed.

**Lemma 7.1 from Lemma A.** Let 𝒳=Ad(a₁^{-1})𝒱. By (2.1) n(a₁^{-1}B) ≥ ϱ^{4σ₁}, ι(a₁^{-1}B,𝒳) is small, and Λ²(a₁^{-1}B) ⊂ 𝒳 up to a small error. By Proposition 4.3 n(B_i) ≥ ϱ^{c_♮}, and ι(B_i,𝒳) is small. So Λ²B_i ⊂ Ad(a₁^{-1})𝒱 up to a small error. In the same way Λ²B_{i′} ⊂ Ad(a₃^{-1})𝒩. With 𝒱 ⊥ Ad(h_jw)𝒩 this gives (7.1). ∎

**Claim 2′.** *Let (u,v) be bad for 𝒬, (j,j′) a linking pair of 𝒬 that lies in (u,v], 𝐦 typical for 𝔽₂, i a persistent time with j ≤ i, i+s ≤ j+s₁, and i′ one with j′ ≤ i′, i′+s ≤ j′+s₁. Then i has the state A and i′ has the state B.*

*Proof.* Suppose that i′ has the state A. By (6.3) i has the state A, too. So Λ²B_i ⊂ 𝒱̂_i, and B_{i′}∧E₁ ⊂ 𝒩̂_{i′} for some E₁ ⊂ B_{i′}^⊥ of dimension p+1. (R1) for the times i ≤ i′ gives Λ²B_i ⊥ h\*B_{i′}∧h\*E₁ up to a small error, and Lemma 1.4(b) gives B_i ⊥ h\*E₁. Also h\*B_{i′} ⊥ h\*E₁, exactly. So the space h\*E₁ of dimension p+1 is orthogonal to B_i and to h\*B_{i′}, while Λ²B_i ⊥ Λ²(h\*B_{i′}) by (7.1). This contradicts Lemma 1.4(c), in the form 1.5(g).

Suppose that i has the state B. By (6.3) i′ has the state B, too. So B_i∧E ⊂ 𝒱̂_i with E ⊂ B_i^⊥, dim E=p+1, and Λ²B_{i′} ⊂ 𝒩̂_{i′}. By (R1) and Lemma 1.4(b) E is orthogonal to h\*B_{i′}, and it is orthogonal to B_i. This is the same contradiction. ∎

Such times i,i′ exist also if j=u or j′+s₁=v, because s₁ is a multiple of 2ℓ₂. *So two linking pairs of 𝒬 in (u,v] never satisfy j₁′+s₁ ≤ j₂:* the first one gives a state B in its second step, the second one a state A in its first step, contrary to (6.3). This contains Claim 2. The outer times i₋,i₊ and the margins s₁ are not needed. The author may use this as a simplification; it is not a correction.

### 4.2 The hypothesis (3.1), with the exponent α/4

Let 0<α<α_{p−1}(Γ), S₁ ⊂ V, l=dim S₁ ≤ p+1, ϵ small, n=n(S₁).

*Case n<ϵ^{1/2}.* Let x,y ∈ S₁^{[ϵ]}. There is ω ∈ S₁ with |ω−𝐯(x)−𝐯(y)| ≤ 2ϵ. So

 2|x−y|²=𝔅(𝐯(x)+𝐯(y),𝐯(x)+𝐯(y)) ≤ 𝔅(ω,ω)+Cϵ ≤ Cn+Cϵ ≤ Cϵ^{1/2}.

The set S₁^{[ϵ]} lies in a ball of radius Cϵ^{1/4}, and its mass is ≤ Cϵ^{δ/4} ≤ Cϵ^{α/4}.

*Case n ≥ ϵ^{1/2}.* Let e ∈ S₁, |e| ≤ 1, 𝔅(e,e)=n; let x ∈ S₁^{[ϵ]}, ω ∈ S₁, |ω−𝐯(x)| ≤ ϵ, so |𝔅(ω,ω)| ≤ Cϵ. As 𝔅 has the signature (1,d+1), 𝔅(ω,e)² ≥ 𝔅(ω,ω)𝔅(e,e). Hence 𝔅(ω+te,ω+te)=nt²+2𝔅(ω,e)t+𝔅(ω,ω) has two real roots with a product of absolute value ≤ Cϵ/n ≤ Cϵ^{1/2}, and one of them satisfies |t| ≤ Cϵ^{1/4}. The vector ω+te ∈ S₁ is isotropic, and its last coordinate is 1+O(ϵ^{1/4}). So it is a multiple of some 𝐯(y) ∈ S₁, and |x−y| ≤ Cϵ^{1/4}. Thus x is in the Cϵ^{1/4}-neighbourhood of {y: 𝐯(y) ∈ S₁}. This is a round (l−2)-sphere, or a plane if S₁ contains (0,1,0) (and it is empty for l ≤ 1, so then S₁^{[ϵ]}=∅). It is contained in a round (p−1)-sphere of S^d. So the mass is ≤ C(ϵ^{1/4})^α. ∎

### 4.3 From the main estimate to resonances, for every d

**Proposition T.** *Let d ≥ 2, and let Γ ⊂ Isom(H^{d+1}) be torsion-free, non-elementary, convex cocompact and orientation preserving, ∞ ∉ Λ, δ ≤ d/2. Let N₀,K_S ∈ N, 6K_S+1 ≤ N₀, ε\*>0, C₁ ≥ 1, n=7N₀, r=T^{−1/N₀}. Suppose that for all T ≥ T₁ the set of all paths is a disjoint union of ≤ C₁ sets 𝒬, and that every 𝒬≠∅ is admissible for a window (u,v) with v ≤ 4N₀, v−u ≥ N₀−3K_S and 𝒮(𝒬;u,v) ≤ T^{−ε\*}. Then there is T₀ such that R(s) has no pole with Re s ≥ δ−min(ε\*,1/N₀)/20 and |Im s| ≥ T₀.*

*First proof.* This is [X, 7.1–7.4]. I went through it once more with these hypotheses only. (7.2) and (7.3) do not use the classes. In (7.4) the sum over 𝒬 has ≤ C₁ terms. The phase is expanded with the error λ_𝐦+Tλ_𝐦² ≤ Cr; p_R is replaced by x with the error CTr^{n−u} ≤ CT^{−2}; G is a function of R. With ε=min(ε\*,1/N₀)/20 one gets F_max ≤ CT^{9ε}(C₁T^{−ε\*}+T^{−1/N₀})F_max ≤ CT^{−ε}F_max with 0<F_max<∞, a contradiction for large T.

*Second proof, without the external statement (H).* It is written in `AUDIT-B-GAP-EVEN-DIMENSIONS.md`, Section 4.3. I checked again that it uses only the hypotheses of Proposition T. In short: on bounded Lipschitz functions on R^d×[0,∞) with the norm max(sup|F|,T^{−1}Lip F) let L_sF=Σ_{a ∈ S}|a′|^sw_a·F∘a. A word of length 8N₀+1 is divided into k₀=N₀+1 outer letters, over which one averages, and a path of length n. This turns L_s^{8N₀+1} into the sums that define 𝒮(𝒬;u,v), and ‖L_s^{8N₀+2}‖ ≤ CT^{9ε}(T^{−ε\*}+2T^{−1/N₀}) ≤ ½. Hence (1−L_s)^{-1} is holomorphic for δ−1.01ε<Re s<δ+1, |Im s−T|<1. The resolvent kernel is, up to finitely many explicit terms, h^sQ_s(1−L_s)^{-1}F_{s,w}, where Q_sF=Σ_γ|γ′|^s((1−Ψ)F)∘γ is a locally finite sum. So it has no pole there. ∎

Section 4.2 of the same report contains another proof of [X, Proposition 3.3] by a Schatten norm. It is also valid for every d.

## 5. Account of the whole proof, with the order of the quantifiers

*Before Γ is given.* Let d ≥ 5 and α₀ be given; p=⌈(d−1)/3⌉, β=α₀/9. The constants of the linear algebra in Λ²R^{d+2} (Lemma 1.5) and β decide how far apart the exponents in (3.2) must be. These are chosen one after the other, from b₀=1/100 down to ω. The inverse theorem for d, κ₁(d,β), ω and ¼ gives k, ε₅, ε₆. Then come c_\*, N₀, ε\*=c_\*/(10⁴k) and ε=min(ε\*,1/N₀)/20.

*Γ and T.* Now let Γ with α_{p−1}(Γ) ≥ α₀ be given, without loss of generality orientation preserving. (3.1) holds with the exponent β and a constant C(Γ). Then T₀(Γ,α₀) is chosen, and everything that follows is claimed for all T ≥ T₀. Let r=T^{−1/N₀}. The words have 7N₀ letters of size r. For a word h of s₁ letters 𝒞(h) is a minimal heavy space of matrices that contains Ad(h) approximately, and it has few values. "(j,j′) is a linking pair" means: there are two spaces 𝒱, 𝒩, each of which contains the Lie algebra of a round p-sphere and is invariant under it, such that all elements of 𝒞(h_j) map one space 𝒱′ into 𝒱, all elements of 𝒞(h_{j′}) map one space 𝒩′ into 𝒩, and 𝒱′ ⊥ Ad(w)𝒩. This depends on ≤ 2L letters. The answers for all (j,j′) divide the paths into ≤ C classes 𝒬.

*A bad window.* Let 𝒬≠∅ and let (u,v) be a window for which 𝒮(𝒬;u,v) is not small. By [X, Proposition 3.3] there are a large set of middle parts 𝐦, and for each of them large sets of left and of right parts, such that all combinations belong to 𝒬 and the chords from the left are orthogonal to the chords from the right. By (3.1) we find on each side p+1 or p+2 points in general position that serve for many 𝐦. Moved to a time i in the window they give 𝔳_i, 𝔫_i ⊂ 𝔤 of dimensions ≥ p with 𝔳_i ⊥ 𝔫_i.

*Rigidity.* 𝔳_i and 𝔫_i are replaced by minimal heavy spaces 𝒱_i, 𝒩_i with few values. Orthogonality survives for all pairs of times. The dimensions are monotone along a chain of m=2 dim 𝔤 short steps, so in each chain there is a step h with 𝒱=Ad(h)𝒱⁺ and 𝒩=Ad(h)𝒩⁺. Because of the few values this holds for many h₁ with the same four spaces. So 𝒱 and 𝒩 are invariant under many loxodromic maps h₁h₁′^{-1} with fixed points in general position, hence under so(B), dim B=p+2. Therefore 𝒱=aΛ²B⊕(B∧E)⊕𝒞. If a=0, then dim E ≥ p+1. (If only p chords are available, this is proved by a chain of still shorter steps that starts near u, where a heavy p-sphere is known.)

*States.* a=1 for both 𝒱 and 𝒩 is impossible, since κ≠0 on Λ²B. a=0 for both is impossible by Lemma 1.4(a), because d ≤ 3p+1. So every persistent time has the state A (𝒱 ⊃ Λ²B) or B (𝒩 ⊃ Λ²B). B is never followed by A, again by Lemma 1.4(a).

*Claim 1.* If both states occur, the change from A to B is a linking pair in the window. If all states are A, the points behind v span a space Z of dimension ≥ p+2, Λ²Z is orthogonal to 𝒱, and one finds a linking pair that ends a little behind v. If all states are B, the mirror image applies. A linking pair of one path of 𝒬 is one of all paths of 𝒬.

*Claim 2.* A linking pair of 𝒬 inside the window forces the state A before it and B behind it. Otherwise a space of dimension p+1 would be orthogonal to two linked p-spheres, contrary to d ≤ 3p+1. So two consecutive pairs would give B before A.

*Three windows.* If the first window is bad, there is a linking pair near it. Behind this pair take a second window. If it is bad, there is a second pair behind the first one. The third window contains both pairs, so it is not bad. Hence for every T ≥ T₀ every class has a window with 𝒮(𝒬;u,v) ≤ T^{−ε\*}.

*Resonances.* A pole s=σ+iT with σ ≥ δ−ε gives a distribution on Λ. Its norm F_max satisfies F_max ≤ CT^{9ε}(Σ_𝒬𝒮(𝒬;u_𝒬,v_𝒬)+r)F_max<F_max, a contradiction. As δ ≤ d/2, there are no poles with Re s>δ, and only finitely many remain in the compact set |Im s| ≤ T₀. So i(Γ) ≥ ε(d,α₀).

## 6. Attempts to break the statements, and computations

1. *d=3p+2.* Each of the three parts of Lemma 1.4 fails, with explicit examples for p=1,…,6. For p=2 and d=5, 6, 7 a numerical minimisation with bounded boosts finds no approximate counterexample: the minimal violations are ≥ 1.0, 0.087 and 1.0 for (a), (b), (c), and for d=8 they are 0 up to rounding.
2. *An exact example in the new range.* Let Γ be torsion-free and cocompact in Isom(H^{m+1}), embedded in Isom(H^{d+1}), p ≤ m ≤ d/2. Then Λ=S^m, δ=m, α_{p−1}(Γ)=m−p+1 ≥ 1, and i(Γ)=m/2. For d=7 and m=2 the exponent δ=2 is in the new range 1<δ ≤ 2, and the improvement is 1. This agrees with Theorem Y.
3. *Heavy spheres of dimension ≤ p−1.* The groups of OBS on three linked p′-spheres have p′ ≤ p−1 and α_{p−1} → 0. So they do not contradict Theorem Y, for any d.
4. *Two linked p-spheres* (d ≥ 2p+1). If a word changes once in the window from letters that preserve the first sphere to letters that preserve the second one, the chords on the two sides are orthogonal; the window can be bad, and it contains one linking pair. After a second change, back to the first sphere, the chords on both sides belong to the same sphere, and the orthogonality is lost. This agrees with Claims 1 and 2.
5. *Functions that depend on T.* The classes depend on T through the widths ϱ^{b_ℓ}. If T₀ in [X, Proposition 3.3] depended on these functions, the proof would fail. It does not depend on them.
6. *Long ranges.* A prescribed function whose range meets two of the blocks 𝖨_h would make Proposition 3.3 unusable. No such function is prescribed.

*Programs* (folder `checks/gap-above-obstruction-4`, results in `LOG.md` there; no program is a part of a proof).

| Program | Arithmetic | What it tests | Result |
|---|---|---|---|
| `windows_exact.py` | integers | 3.2–3.4: divisibility, L ≤ K_\*/100, splittings, ranges, all inequalities in the proof of Proposition 3.1 from the claims; d=5,…,14, k=1, 2, 7 | all 176040 hold |
| `ranges.py` | integers | the two thresholds, all examples in Section 0 and in the sheet text, Corollaries 2 to 4; d ≤ 2000 | all hold |
| `algebra_exact.py` | modulo 2^61−1 | Lemma 1.2(a), Lemma A (p=2, 3; spheres with 0 to p+1 common points, tangent spheres), Lemma 1.4 for d=3p+2 | all as expected |
| `order_check.py` | combinatorial | my list of 54 inequalities against (3.2) | no contradiction |
| `break_lemma14.py` | floating point | item 1 | as stated there |
| `nonconc_check.py` | floating point | the geometry in 4.2 for d=2, 6662 cases | ratios to ϵ^{1/4} ≤ 1.7 |

## 7. Limits of this audit

- Sections 1, 2, 4, 5 and 6 were read three times, and I followed every step, but I did not write out second derivations for them.
- The notes that the text uses were taken as given, except for the passages named in 3(a) and 3(b), which I read again line by line with the question whether they hold for every d. The papers that these notes quote were not opened.
- No explicit constant was computed, and no literature search was made.
- A proof of this length, written by an AI system and checked by AI systems, still needs a human referee.
