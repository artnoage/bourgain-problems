*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026, that had no part in writing the paper `papers/p402-essential-spectral-gap-above-obstruction.tex`, and that had audited another part of `NOTE-GAP-ABOVE-OBSTRUCTION.md` before. The part of this auditor: Sections 13 to 15, Sections 1 and 16, and the logic of the whole; the other sections as a reader. The report is about the version of the paper before the corrections (43 pages, sha256 of the .tex `08c927f9b8c1f68d2024abc5b67053d8829baa438799bf54888afb98293a13a3`); numbers of lines refer to that version. It found one place where the text did not prove what is needed (F1): the ball that contains the limit set and the poles of the maps was not normalised, so that the exponents in Lemma 9.5, and with them the number ε of Theorem 1, could have depended on the group. In the published version it is the closed unit ball (Section 3.1). It found no other gap. F2 and F4 to F7 concern a list of uses, a quotation and credits, the table concerns references and words; all are carried out, partly in other words, and also the geometric remark in Section 13 that the report proposes. The paper refers to the proof of Lemma 9.4 in Section 12 of the report; otherwise the second derivations in Sections 12 and 13 are not used. The programs are in `checks/paper-gap-above-obstruction-4/`. No human has checked the paper or this report. sha256 of the original report: `fba712d8580838a7663d2aaea568eec1863425a751ad95de0911b2d285ce09c1`.*

# Audit D: "Uniform improvements of the essential spectral gap for convex cocompact hyperbolic manifolds of higher dimension"

31 December 2026.

**Object.** `papers/p402-essential-spectral-gap-above-obstruction.tex`, version before the corrections (1747 lines, 213197 bytes, sha256 `08c927f9b8c1f68d2024abc5b67053d8829baa438799bf54888afb98293a13a3`, checked) and its pdf (43 pages). "Line" always means a line of this .tex file.

**My part.** Sections 13 to 15 line by line; the logic of the whole proof with the order of all constants; Sections 1 and 16, credits, Provenance, bibliography; the rest as a reader.

## 1. Result

**The paper as a whole: VALID WITH MINOR FIXES.**

- I found no gap in the ideas or in the estimates. I read Sections 9 to 15 line by line several times (four complete passes before this report was written, further ones against it), all other sections more than once, and I computed the bounds again.
- There is one place where the text does not prove what is needed (F1). By their proof the constants of Lemma 9.5, which are used as exponents later, depend on the ball 𝓑₀, and 𝓑₀ depends on the group. As written, the number ε of Theorem 1 would therefore depend on the group, and this is exactly what the theorem excludes. One sentence repairs it completely: normalise 𝓑₀ by a similarity. The public note has this sentence; it was lost when the paper was written.
- One thing must be done before publication: the text on the audits of this paper in the Provenance section is still open (F3).
- All other findings are about credits, a quotation, lists of uses, and wording.

The changes of the lines 239, 343, 1110, 1113 are the repair F1 and have to be made in any case; the change of line 1494 (Section 15 below) is optional; the others are recommended.

## 2. Findings

### F1. Lemma 9.5: the constants, which are used as exponents, depend on 𝓑₀, and 𝓑₀ depends on Γ (minor fix, complete repair; the most important finding)

*Places:* lines 343 (Section 3.1), 1110 and 1112–1149 (Lemma 9.5), 1201 (Section 11.2).

*What is wrong.*
- Line 343: 𝓑₀ is "the closed ball with the same centre and twice its radius" of a ball that contains Λ and all p\_γ, q\_γ. Nothing is normalised, so 𝓑₀ depends on Γ.
- Line 1110: "Constants in this section depend on d and on the radius of 𝓑₀ only, exponents only on d."
- The proof of Lemma 9.5 uses Łojasiewicz's inequality "for finitely many triples (Ξ,f,g) for every d". But in the items (d), (e), (f), (h) the points y, x, y^j of 𝓑₀ are variables. So these triples depend on 𝓑₀, and the proof gives only 𝖭 = 𝖭(d,𝓑₀). (The items (a), (b), (c), (g) contain no points of ℝ^d.)
- The constant C of the lemma may depend on 𝓑₀ by line 1110 (also on the centre, because the Euclidean norm of V is not invariant under translations). But C is also an exponent: η = Cν^{−C}ε^{1/𝖭}, and ν is a power of ϱ.
- Line 1201 says that 𝖭 and C depend only on d and β, and uses this for Q₀. The items (d), (e), (f), (h) are used in Section 13, for instance for c\_♮′ ≪ σ′.

*How serious.* Without a repair Q₀, ϖ, k, ε₅, ε₆, c\_\*, N₀ and hence ε in Theorem 1 would depend on Γ through 𝓑₀. The repair is one sentence, and nothing else changes.

*Repair.* A similarity x ↦ ax+b conjugates Γ to a group of the same kind (λ\_γ becomes a²λ\_γ; p\_γ, q\_γ become their images; δ, the α\_j and the poles do not change). So we may assume that the fixed ball of line 343 is the closed unit ball. Then the triples depend only on d, and so do 𝖭 and C.

Line 343, new end:

```latex
After conjugation with a similarity of $\R^d$ \emph{we may also assume that this
ball is the closed unit ball}. Let $\sB_0=\{x\in\R^d:|x|\le2\}$. (So $\sB_0$ does
not depend on $\Ga$. This is needed in Lemma~\ref{lem:quant}: the constants there
depend on $\sB_0$, and they occur in exponents, which enter the number $\eps$ of
Theorem~\ref{thm:main}.)
```

Line 1110, new end:

```latex
All points of $\R^d$ in this section belong to the ball
$\sB_0=\{x\in\R^d:|x|\le2\}$ of Section~\ref{subsec:group}.
\emph{Constants and exponents in this section depend only on $d$.}
```

Line 1113: `There are $\sfN\ge1$ and $C\ge1$, depending only on $d$, with the following property.` Line 239: `the ball $|x|\le2$, which contains all $p_\ga,q_\ga$`.

*Another repair.* The claim on the exponents is true for every ball: the linear map of V that belongs to a similarity preserves 𝔅 and changes n(B), ι(B,𝒱), distances and angles only by factors that depend on 𝓑₀. So only the factor C changes. But the paper does not say this, and one would have to separate the two roles of C. The normalisation is simpler.

*Is it the only such place?* Yes. I looked at every exponent that enters ε: Section 6 (explicit), Section 7 (the constants a, c in (A4) depend on d; s, ε₄ of Proposition 7.1, k₁, ε₃, ε₅, ε₆ of Lemma 7.4 and ℓ, e₀, ε₅ of Lemma 7.6 do not depend on C₀; C₀ enters only through "ς small" and through factors), Section 8 (explicit), Section 10 (only D₀), Sections 11 to 15 (explicit or Lemma 9.5), Section 5 (ε = min(ε\_\*,1/N₀)/20).

### F2. Line 1691 (Section 16.1): the list of uses of the hypothesis is incomplete (minor)

(3.4) is also used for the spaces Z₁ in Step 2 of Section 13 (line 1543), and (3.3) is also used in Proposition 12.1 (line 1369) and for (Z2) (line 1612); Section 6 needs only (3.2) and β ≤ δ. New text:

```latex
We use it for Lemma~\ref{lem:tuples}, for the choice of the words in Step~0 of the
proof of Proposition~\ref{prop:rigidset}, for the spaces $Z_1$ in Step~2 of
Section~\ref{sec:typeop}, and for (Z2) in Section~\ref{subsec:secondcase}. The special
case of balls, \eqref{eq:massball}, is used at the last three of these places and in
Lemma~\ref{lem:classes}. In Section~\ref{sec:conf} \eqref{eq:regular} and $\beta\le\de$
are sufficient.
```

### F3. Lines 1706–1707: an open place (must be done before publication)

The text on the audits of this paper is still open. It depends on the reports of all auditors. The sentence of line 1704 that the corrections of the earlier auditors "are made here" is right as far as I compared it; none of them was about F1. For my part of the result I suggest:

```latex
One of the agents who audited this paper found that the constants of
Lemma~\ref{lem:quant}, which are used as exponents, depended on the group in the
first version. The normalisation of the ball $\sB_0$ in Section~\ref{subsec:group}
repairs this.
```

### F4. Line 204 (Section 1.3): what [BKS24] write (minor)

The paper says that they write that "a dependence only on δ\_Γ" remains open. The words in v3, Section 1.7.2, are: "the question of producing an improvement that is independent of such constant à la Bourgain and Dyatlov remains open in higher dimensions", and the constant is the doubling constant C\_D of the measure. Their Corollary 1.22 is independent of C\_D, but depends on C and α of their non-concentration hypothesis; Remarks 1.10(2) and 1.23 ask for the removal of C. The sentence has to be corrected. I also suggest to add for Peng and Wu: "in their examples δ\_Γ tends to 0".

### F5. Line 206 (credit, minor)

For d = 5, 6, 8 not only Corollary 1 but also Theorem 1 was known in the collection: Theorems W and X have the hypothesis α\_j(Γ) ≥ α\_\* with j = ⌊(d−3)/2⌋, and this is p−1 for these d. New: "in these dimensions Theorem 1 (the hypothesis of Theorems W and X is …) and Corollary 1 were known in this sense, and we give another proof".

### F6. Line 225 (Section 1.5, minor)

The version that I read leaves a place for a sentence on q = 1. It can now be written, because the note on short sums is in the collection (`NOTE-SHORT-SUMS-OVER-FUCHSIAN-GROUPS.md`, Corollary 2). Suggested:

```latex
For $q=1$, that is for $5\le d\le7$, such an estimate is proved for convex cocompact
Fuchsian groups with an exponent $<1$ and elements with $\la_g$ of the size
$T^{-\theta}$, for every fixed $\theta\in(\frac12,1]$ (...). It has not been combined
with estimates for the other classes of words, so the question is open for these $d$, too.
```

### F7. Line 178 (credit, minor)

The sphere exponents α\_j and the chain (1.2) are taken from `NOTE-SPHERES-OF-HALF-DIMENSION.md`, Section 0. The paper gives no reference.

### Trivial corrections

| Line | Correction |
|---|---|
| 171 | in the verbatim quotation the label [BD16] of the original was replaced by [BD18]; say so |
| 201 | "This contains the groups with δ ≥ 1+α\_\*": true for d = 3, 4, empty for d = 2; new: "For d=3 and d=4 this contains …" |
| 229 | facts on semialgebraic functions (Tarski–Seidenberg, Puiseux) are missing in the list of what is quoted |
| 248 | L = 10m𝗌₁ is not the length of a block; a block has the length ℓ = m𝗌 |
| 679 | give the number: [Kh26, Theorem 11.10] |
| 1297 | the letter b₁ clashes with b₁′ of (11.1); write 2b\_Z for 8b₁ |
| 1302 | "a small neighbourhood of it carries mass", not the sphere itself |
| 1488 | the reduction by symmetry in half a sentence more: the mirror image of 𝒱\_t with B\_t is 𝒩\_t⁺ with B\_t⁺, and 𝒩\_t = Ad(h)𝒩\_t⁺ |
| 1683 | exact places: item (a) of Lemma 9.4 is used in Lemma 14.1(a), (c), items (b), (c) in Lemma 15.2 |

### Remarks

- Line 1739: say whether Sullivan's paper was seen, or quote it from [BLT25, DZ16], which use the same Theorem 7.
- Line 209: the power of the operator is 8N₀+2, the words of a path have n = 7N₀ letters. This is no error; the first section simplifies.
- Line 1103: "linked" is a definition here (Λ²B ⊥ Λ²B₁). It is linking in the topological sense only for d = 2p+1.
- Some letters have two meanings: K (a number, and a set in the proof of Lemma 10.1); a (type, level, and length in Lemma 13.2); L (length) and L\_x (chords).

## 3. Verdict for every numbered statement

A verdict is about the statement and its own proof, if the statements that it quotes are given. With the repaired Lemma 9.5 all statements that rest on it, in particular the uniformity in Theorem 1, are proved.

| Statement | Line | Constants depend on | Verdict |
|---|---|---|---|
| Theorem 1 | 183 | ε on d, α\_\*; T₀ on Γ, α\_\* | VALID (needs F1 in Lemma 9.5) |
| Corollary 1 | 193 | ε on d, η; for d ≤ 4 quoted | VALID (for d ≤ 4 as far as the quoted texts are) |
| Lemma 2.1 | 267 | identities | VALID |
| Lemma 2.2 | 297 | identities | VALID |
| Lemma 2.3 | 324 | C, d, ball | VALID |
| Lemma 3.1 | 354 | ς, Γ | VALID |
| Lemma 3.2 | 375 | exponent α/4; C on Γ, α | VALID |
| Lemma 4.1 | 445 | Γ, N₀ | VALID |
| Proposition 5.1 | 470 | ε = min(ε\_\*,1/N₀)/20; T₀ on Γ, N₀, K, C₃, T₁ | VALID |
| Proposition 6.1 | 593 | ϰ on d, β; C on Γ, N₀ | VALID |
| Theorem 2 | 665 | k, ε₅, ε₆ on d, ϰ, ϖ, ε; M₀ also on C₀ | VALID |
| Proposition 7.1 | 688 | s, ε₄ on d, ϰ, ε₀; ς₀ also on C₀ | VALID |
| Lemma 7.2 | 738 | absolute (factor 3) | VALID |
| Lemma 7.3 | 746 | C₈ on d; s′ = 20(d²+1)s³ | VALID |
| Lemma 7.4 | 778 | k₁, ε₅, ε₆ on d, ϰ, ε₁; M₀ on C₀, k | VALID |
| Lemma 7.5 | 843 | d, C | VALID |
| Lemma 7.6 | 866 | ℓ, e₀, ε₅ on d, ϰ, ε′; M₀ on C₀ | VALID |
| Proposition 8.1 | 927 | "T large" does not depend on the functions | VALID |
| Lemma 9.1 | 1019 | exact | VALID |
| Lemma 9.2 | 1049 | exact | VALID |
| Lemma 9.3 | 1067 | exact | VALID |
| Lemma 9.4 | 1076 | exact | VALID |
| Lemma 9.5 | 1112 | 𝖭, C on d (after F1) | **VALID WITH MINOR FIXES** (F1) |
| Lemma 10.1 | 1173 | C₀, D₀ | VALID |
| Definition (full, linking pair) | 1222 | – | VALID |
| Proposition 11.1 | 1241 | ε\_\* on d, β; T₀ on Γ, β | VALID |
| Claim 1 | 1251 | – | VALID |
| Claim 2 | 1255 | – | VALID |
| Lemma 11.2 | 1283 | Q₁ on d, β; b\_Z = c(d)b₀ | VALID |
| Lemma 11.3 | 1315 | Q₁ | VALID |
| Proposition 12.1 | 1354 | Q₂ on d; Q₃ on d, β; ϱ small on Γ, β, c, σ | VALID |
| Lemma 12.2 | 1426 | – | VALID |
| Lemma 12.3 | 1459 | c\_♯ = C(d)c ≥ 3c | VALID |
| Proposition 12.4 | 1467 | c\_♮ = C(d,β)c ≥ 5c\_♯/β | VALID |
| Proposition 13.1 | 1484 | – | VALID |
| Lemma 13.2 | 1496 | 𝖭, C of Lemma 9.5 | VALID |
| Lemma 13.3 | 1515 | – | VALID |
| Lemma 14.1 | 1559 | – | VALID |
| Lemma 14.2 | 1580 | – | VALID |
| Lemma 15.1 | 1644 | – | VALID |
| Lemma 15.2 | 1667 | – | VALID |
| **Paper as a whole** | | | **VALID WITH MINOR FIXES** |

## 4. The order of all constants

With F1 the order is without a circle, and nothing depends on a later number:

1. α\_\* → β = α\_\*/5 \< 1, β ≤ δ. (Lemma 3.2 gives the exponent α/4 for α \< α\_{p−1}(Γ); with α between 4α\_\*/5 and α\_\* this is larger than α\_\*/5.)
2. d → D = dim 𝔤, m = 2D, 𝖭 and C of Lemma 9.5, all c(d), C(d). Then Q₁(d,β), Q₂(d), Q₃(d,β), Q₄(d), then Q₀(d,β), which gives "≪" its meaning.
3. b₀ = 1/100, then (11.1) from right to left: b, b\_𝒞, b\_ℓ, σ₁, b₁′, σ₁′, c₁′, σ₂, b₂′, σ₂′, c₂′, c₂, c\_𝒞, c₁, c₀, ϖ.
4. ϰ = β2^{−(d+3)}/(64(d+3)) → k, ε₅, ε₆ from Theorem 2 for d, ϰ, ϖ and ε = 1/4 → c\_\* = min(ε₅,ε₆,ϖ)/8.
5. K = N₀/(10⁴k), a multiple of 1/σ for the four σ, K ≥ 10³(d+3)/ε₅, N₀ ≥ 1/β. Then 𝗌\_i = σ\_iK, L = 10m𝗌₁ ≤ K/100.
6. ε\_\* = c\_\*/(10⁴k), ε = min(ε\_\*,1/N₀)/20. **So ε depends only on d and α\_\*.**
7. Only now constants of Γ enter: c\_Γ, C, C₀, M₀, and T₀(Γ,α\_\*).

ε₅ and ε₆ are chosen after ϖ, and ϖ after all other small numbers, so no number in (11.1) may depend on k or N₀. I checked this for all of them. It is the reason for the chain of short steps in Section 13: a direct comparison of 𝒱\_u with 𝒱\_t by (R2) would need a number of levels that grows with N₀/K = 10⁴k, and this would be a circle.

I wrote down all inequalities between the numbers of (11.1) that are used: 89 uses, 37 different relations. All of them go in the direction of (11.1) (script `constants_order.py`). The main ones, with lines:

| Relation | Where |
|---|---|
| c\_\* ≤ ϖ/8, 4c\_\* ≤ ε₆/2, K ≥ 10³(d+3)/ε₅ | 911, 975–981 |
| ϖ ≪ b₀; b ≪ b₀ because b\_Z = c(d)b₀ ≫ b | 1295–1302 |
| b\_ℓ ≪ b\_𝒞 | 1219, 1595, 1654 |
| c ≪ σ ≪ b for the four families | 1355, 1418–1437, 1468 |
| c ≪ c′ ≪ σ′ ≪ b′ ≪ σ ≪ b for both main families | 1492 |
| σ′, b′ ≪ b₀; ϖ ≪ c′; 3Q₁²ϖ ≤ c\_♮′; c\_♮′ ≪ σ′ | 1492, 1524, 1539–1547 |
| c\_♮ ≪ σ₁ ≪ b\_ℓ ≪ b | 1570 |
| c₁ ≪ c\_𝒞; b\_𝒞 ≪ b | 1595 |
| ϖ ≪ c₀ ≪ c₁; c₀ ≪ c\_𝒞; c₀ ≪ σ₁; c₀ ≪ b₀ | 1608–1631 |
| c\_𝒞 ≪ c₂ | 1642 |
| σ₂ ≪ σ₁ ≪ b\_ℓ; c\_♮(𝔽₂) ≪ σ₁ | 1652–1660 |

## 5. From the main estimate to Theorem 1

- *Ranges.* A linking pair (j,j′) is a function of the letters in (j,j′+𝗌₁], a range of length ≤ L+𝗌₁ ≤ 2L \< 6K′. Two of the k+2 sets of a splitting have a distance ≥ 6K′. So every such function is compatible with every splitting of every window, and the same 𝒬 is admissible for all three windows. The conditions in the definition of a path have ranges of length ≤ 2.
- *Number of the sets 𝒬.* It is bounded in terms of N₀, m, σ₁, so by a constant that does not depend on T. The "T large" of Proposition 8.1 does not depend on the functions. This is needed and stated.
- *Windows.* Lengths: N₀−K, N₀−3K, N₀−K. First pair: N₀−L ≤ j₀. Second window u₁ = j₀+4L, so j₁ ≥ j₀+3L > j₀+L+𝗌₁ ≥ j₀′+𝗌₁. Third window u₂ = j₀−L: j₀ ≥ u₂, and j₁′+𝗌₁ ≤ v₁+L = j₀+5L+N₀−3K ≤ j₀−L+N₀−K = v₂, because 6L ≤ 2K. All u\_i, v\_i are multiples of 𝗌₁, because K/𝗌₁ = 1/σ₁ is an integer; N₀/2 ≤ u\_i, v\_i ≤ 4N₀; all pairs are in the range N₀/4 ≤ j, j′+𝗌₁ ≤ 5N₀. All right.
- *Bad.* r^{K′c\_\*} ≤ r^{Kc\_\*} = T^{−ε\_\*} because K = N₀/(10⁴k).
- *Section 5.* 1.01ε(8N₀+2)/N₀ ≤ 9ε, and T^{−ε\_\*}+2r ≤ 3T^{−20ε}. So the power of the operator has norm ≤ 1/2. N₀ ≥ 1/β ≥ 1/δ is satisfied.
- Section 1.6 says that Sections 5 to 8 hold for every d. This is right, also for d = 1, 2.

## 6. Section 13 line by line

*Reduction (1488).* Inversion exchanges 𝒱\_t, B\_t with 𝒩\_t⁺, B\_t⁺. The type of (B\_t⁺,𝒩\_t⁺) is the type of (B\_t,𝒩\_t) by 𝒩\_t = Ad(h)𝒩\_t⁺, (4.5) and Lemma 9.5(a), (c). The choice of the persistent time in a block ("the first k") is not symmetric, but the proof uses only what the text lists: (12.7), Lemma 12.3, Proposition 12.4, t−u ≥ 𝗌, v−t−𝗌 ≥ 𝗌, 𝗌 ≥ 101ℓ′, and that t is a grid time. The grids are symmetric because v is a grid time.

*(13.1).* From 𝔳\_t ⊂ 𝒱\_t and Lemma 9.5(d), with n(B\_t) ≥ ϱ^{c\_♮}, c\_♮ ≪ σ ≪ b. It holds for 𝔽′ as well.

*Lemma 13.2.* I computed all powers again: |w₁| ≥ cr^a; |h′(y₂)| ≤ Cr^{−a}; |𝔅(𝐯(y₁),w₁)| ≤ Cr^{−a}ε₂; dist(w₁,B₁) ≤ Cr^{−2a}ε by the contraction Λ²B₁ → B₁; after normalisation r^{−3a}ε and r^{−2a}ε₂. If no three points have mutual distances ≥ ν₀, two balls of radius ν₀ are enough. Lemma 9.5(h) gives the contradiction. Right.

*Lemma 13.3.* For a fixed rest 𝐡 there are ≤ ϱ^{−3c\_♯′} classes; the classes of measure \< ϱ^{4c\_♯′} together have measure ≤ ϱ^{c\_♯′}. The condition i₁−u ≥ 𝗌′ is needed for |g̃₁^{−1}(y⁰)−q\_{g̃₁}| ≤ Cr^{i₁−u} ≤ Cϱ^{σ′} ≤ ϱ^{c\_♮′}, since c\_♮′ ≪ σ′. Then (4.3) and (3.3) give ≤ Cϱ^{βc\_♮′} ≤ Cϱ^{5c\_♯′} \< ϱ^{4c\_♯′}. Right. In the applications i₁−u ≥ 100ℓ′.

*Step 1.* U depends only on x\_t, which is fixed with 𝐡, and on the value of 𝒱\_t. So for fixed 𝐡 and one of ≤ ϱ^{−2c\_♯} values the map T is fixed, as Lemma 10.1(b) requires, and the exceptional measure is ≤ Cϱ^{−2c\_♯+10c′}. There is no loss in (13.3), because |h₁′(x\_t)| ≤ Cr^{t−t′} compensates |ω| ≤ Cr^{−(t−t′)}|ω₁|. The passage from 𝔳 to 𝒱^♭ needs b′ ≪ σ.
*The error ϱ^{σ′/2}:* dist(𝐯(x\_{t′}),B^♭) ≤ ϱ^{σ′/2} is not 𝔽′-small, because σ′ ≪ b′. This does no harm: in the second part of Lemma 9.5(f) it is only needed that η = Cν^{−C}ε^{1/𝖭} \< 1 with ν = ϱ^{c\_♮′} and ε = ϱ^{σ′/2}, that is c\_♮′ ≪ σ′. The first part of (f) is used for 𝔽 with ν = ϱ^{c\_♮}, ε = ϱ^{σ/2}, and c\_♮ ≪ σ gives ϱ^{σ/(4𝖭)}. Both uses are right. Then a^♭p+e^♭ ≤ p, and with (13.1) only (1,0) and (0,p) remain.

*Step 2.* dist(𝐯(p\_𝐡),g₁^{−1}Z) ≤ Cr^{−200ℓ′}ϱ^{b\_Z}; the space g₁^{−1}Z is one of ≤ ϱ^{−Q₁²ϖ} spaces up to ϱ^{c(d)b\_Z}. This uses (3.4) again (F2). n(Z₁) ≥ ϱ^{3Q₁²ϖ} ≥ ϱ^{c\_♮′}. In Lemma 13.2: a ≤ ℓ′ and i₂−u ≥ 100ℓ′, so r^{−4a}r^{i₂−u}ϱ^{−2Q₁ϖ} ≤ ϱ^{96mσ′−2Q₁ϖ} ≤ ϱ^{50mσ′}. Right. The 100 blocks before i₁ are needed for this.

*Step 3.* If σ/σ′ = (2m)^q, then 𝗌/ℓ′ = 2(2m)^{q−1} is an integer, so t−u is a multiple of ℓ′, and 𝗌 ≥ 101ℓ′ because σ′ ≪ σ. Each step of the induction has a ≤ 2ℓ′. **The errors do not add up in the induction**, although the number of steps depends on k: the induction statement is discrete ("the type is (1,0)"), and each step starts with fresh small errors. The exceptional sets together have measure ≤ ϱ^{2Q₁ϖ}. Right.

## 7. Section 14 line by line

*Lemma 14.1.* (a) If a\_t = a\_t′ = 1, then Λ²B\_t would be orthogonal to itself; if a\_t = a\_t′ = 0, then Proposition 13.1 and the first statement of Lemma 9.5(g) with B = B₁ contradict each other. (b) n(B\_t) ≥ ϱ^{c\_♮} ≥ ϱ^{σ₁}. (c) Only consecutive persistent times are compared, h has length ≤ 2ℓ, n(hB\_{t₂}) ≥ ϱ^{Qσ}. Right.

*Lemma 14.2, (14.1).* Variable h; fixed are g, g′, t, the position of the step and one of ≤ ϱ^{−2c\_♯} values of (𝒱\_t⁺,𝒩\_t). The map T is then fixed. Exceptional measure ≤ Cϱ^{2c\_𝒞−2c\_♯}. Right.

*First case.* 𝗌₁ ≤ t₂−t₁ ≤ 2ℓ ≤ L; t₁, t₂ are multiples of 𝗌₁; (R1) for the times t₁+𝗌, t₂ gives 𝒱\_{t₁}⁺ ⊥\_w 𝒩\_{t₂}. The pair lies in (u,v]. The path (y;l,𝐦,R) with (y,l) ∈ 𝒟(𝐦), R ∈ 𝒟′(𝐦) belongs to 𝒬, so the pair is a linking pair for all paths of 𝒬. Right.

*Second case, state A, last block.* i₀+2ℓ ≥ v and i₀+ℓ ≤ v−𝗌, so v−2ℓ ≤ t ≤ v−2𝗌, also if v−u is not a multiple of ℓ.
- (Z1): 2c^{[a+1]}−3^{d+2}c^{[a]} ≥ c^{[a+1]}; the result of Lemma 10.1 for the width ϱ^{b^{[a]}} is ϱ^{4b^{[a+1]}}, and r^{−2𝗌} does no harm. Right.
- (Z2): a space of the list of dimension ≤ p+1 would have too much mass by (3.4); two points with distance ≥ ϱ^{2Q₄c₀/β} give n ≥ ϱ^{5Q₄c₀/β} ≥ ϱ^{σ₁}. Right. (For the space V itself it is trivial.)
- (Z3): variable h\_a; fixed are R\_{a+1} and the value of Z\_a; exceptional measure ≤ Cϱ^{2c\_𝒞−Q₄c₀}. Right.
- There are d+2 steps and at most d−p strict decreases of the dimension, so an a with dim Z\_a = dim Z\_{a+1} exists.
- *Pairs with the same first letters:* Lemma 11.3(b) needs that R and R̄ begin with the same w\_a. The text applies Lemma 10.1(c) for a fixed pair (𝐦,w\_a), with a bilinear map that depends on this pair, to the set 𝓡(𝐦,w\_a) of mass ≥ ϱ^{12ϖ}. The set 𝒜 of the pairs has measure ≥ ϱ^{3Q₁ϖ}. So the small measure of the pairs in 𝒟′(𝐦)² plays no role. Right.
- (14.2): from |κ| ≤ ϱ^{1/4} by Lemma 10.1(c); r^{−L} = ϱ^{−10mσ₁} and σ₁ ≪ b₀. (14.3): variable gh, fixed h₀, w\_a, Z; exceptional measure ≤ Cϱ^{−Q₄c₀+2c₁} ≤ ϱ^{c₁} \< ϱ^{3Q₁ϖ}. Right.
- *The pair:* j = t, j′ = v+a𝗌, w = h₀w\_a; j+𝗌 ≤ j′ ≤ j+2ℓ+(d+1)𝗌 ≤ j+L; j′+𝗌 ≤ v+(d+2)𝗌 ≤ v+L. 𝒩 = Λ²Z\_a is full with any B ⊂ Z\_a that contains a vector with 𝔅(ω,ω) = n(Z\_a). Right.

*Mirror case.* I wrote it out. First block [u+ℓ,u+2ℓ], t ≤ u+2ℓ−𝗌. l\_a = l\_{a+1}h\_j, and 𝐯(l\_a^{−1}y) is a multiple of h̃\_j^{−1}𝐯(l\_{a+1}^{−1}y). 𝒱 = Λ²Z\_{a+1} at the time j = u−(a+1)𝗌, 𝒱′ = Λ²Z\_a at the time u−a𝗌. (Z3): variable h\_j, fixed (y,l\_{a+1}) and the value of Z\_a. Orthogonality from the second half of Lemma 11.3(b). The right space is 𝒩\_t (not 𝒩\_t⁺), 𝒩′ = 𝒩\_t⁺, as the text says. The pair (j,t) lies in (u−L,v]. Right.

## 8. Section 15 line by line

*Lemma 15.1.* 𝖿\_i = 𝒞(h\_j) has ≤ ϱ^{−c₂} values because c\_𝒞 ≪ c₂; it is constant on H\_i(𝐦). For all h₁ ∈ H\_i(𝐦) the matrix Ad(a₁h₁a₂) is close to the same space 𝒞(h\_j). So Ad(a₁h₁a₂)𝒱′ = 𝒱 with the same 𝒱, 𝒱′, that is 𝒳 = Ad(h₁)𝒳′. Proposition 12.4(iii) gives the invariance under Λ²B\_i, and Lemma 9.5(b) with ν = ϱ^{4σ₁} gives Λ²B\_i ⊂ Ad(a₁^{−1})𝒱. The same for 𝒩 and i′. The words fit: a₁^{−1}h\_jwa₃ = e\_{i+1}⋯e\_{i′} = h\*. (15.1) follows. This is the point where the definition with 𝒞(h\_j) instead of h\_j is needed. Right.

*Lemma 15.2.* Both parts are right. If i′ has the state A, then i has the state A by Lemma 14.1(c), and Λ²B\_i ⊥ h\*B\_{i′} ∧ h\*E₁; the third statement of Lemma 9.5(g) gives B\_i ⊥ h\*E₁, so h\*E₁ is orthogonal to B\_i and to h\*B\_{i′}, against (15.1) and the last statement of (g). If i has the state B, then i′ has the state B, and E is orthogonal to both. The length of h\* is ≤ L+𝗌₁, so r^{−QL} does no harm (σ₁ ≪ b\_ℓ).

*Claim 2 in the stronger form.* The two pairs need only lie in (u,v] and satisfy j₁′+𝗌₁ ≤ j₂. Each interval [j,j+𝗌₁] contains a block of 𝔽₂, because 𝗌₁ is a multiple of 2ℓ₂. At the left end j = u the block [u+ℓ₂,u+2ℓ₂] can be used, at the right end j+𝗌₁ = v the block [v−2ℓ₂,v−ℓ₂]. The persistent step lies in [j,j+𝗌₁]. The word 𝐦 is the same for both pairs. The first time (state B) is smaller than the second one (state A), against Lemma 14.1(c). Right.

## 9. Where the hypotheses are used

- *d ≤ 3p+1:* only in Lemma 9.4, hence in Lemma 9.5(g), hence in Lemma 14.1(a), (c) and Lemma 15.2.
- *p ≥ 2:* in Lemmas 9.1 and 9.3 (dim B ≥ 4), hence in Lemma 9.5(b), (c) and in the notion of type. For p = 1 the modules Λ²B and B are isomorphic.
- \*α\_{p−1}(Γ) ≥ α\_\*:\* only through (3.4) and (3.3). (3.4) at lines 1293 and 1297 (Lemma 11.2), 1369 (Proposition 12.1), 1543 (Section 13, Step 2), 1612 ((Z2)). (3.3) at 1369, 1524, 1543, 1612.
- *δ ≤ d/2:* only to exclude Λ = 𝕊^d.
- *Corollary 1* is exactly what follows: α\_{p−1} ≥ δ−(p−1) ≥ η for d ≥ 5; for d ≤ 4 it is quoted, and the paper says so clearly. The step from orientation-preserving to all groups (subgroup of index 2) is right.
- *Known before:* d = 1 ([BD17]); d = 2 ([UF]); d = 3, 4 (Theorems V, A of the notes); d ≥ 5 with δ > ⌊(d−3)/2⌋ (Theorems W, X). For d = 5, 6, 8 this is the whole range of the paper. New are d = 7 and d ≥ 9 with ⌊(d−2)/3⌋ \< δ ≤ ⌊(d−3)/2⌋, as the paper says, and there also that the bound does not degenerate at the upper end.
- *Section 1.5* is right (compared with `NOTE-OBSTRUCTION-DIMENSION-FIVE.md`): 3(q+1) ≤ d+1, a dense set of exponents below q, exponents that tend to q from above, factors a little smaller than T^{−1/2}. It is correctly called an obstruction to a method and not a counterexample.
- The remark that all p with 2 ≤ p ≤ d ≤ 3p+1 are allowed is right, also in the extreme case d = p: then B = V, B^⊥ = 0, both spaces have a = 1, and Lemma 14.1(a) says that there is no bad window.

## 10. Sections 1 and 16, credits, quotations

I compared every sentence of Sections 1 and 16 with the proofs. Apart from F2 to F7 and the trivial corrections all of them are right. **Nothing is claimed as new that is only quoted.** The paper says clearly that d ≤ 4 rests on other unrefereed texts, that there is no independent second proof, and that no human has checked the proofs.

Quoted theorems, compared with the cited versions at the cited places: [BD17] v2, Theorems 1, 2 and the remarks (the quotation in Section 1.1 is verbatim, except for the label of line 171); [BD18] v2; [BKS24] v3, Theorem 1.9, Corollary 1.22, Remarks 1.10(2), 1.23 (F4); [BLT25] v3, Theorem 1.6; [DZ16] v3; [He19] v2, Lemma 10, Theorem 13, Lemma 30; [HS21] v3, Theorem 2.3; [Kh26] v3, Theorem 11.10 (= [TV06, Corollary 2.36]); [LNP21] v1; [PW26] (main.tex of version 1.0.1); [UF], Theorems 1, 4, 6; the notes, Theorems V, A, W, X, D(b). All are correct except F4. The numbers of auditors in the Provenance section (four; four, three, two, two, two, two) and "no gap" are correct.

## 11. The rest of the paper, as a reader

- *Sections 2 and 3.* All formulas and Lemma 3.2 checked.
- *Section 5.* The phase error is ≤ C(λ\_𝐦+Tλ\_𝐦²) ≤ Cr because N₀ ≥ 6K+1; replacing p\_R by a point of B\_R costs O(T^{−2}); 𝒫\_s(1−𝐋\_s)F = 𝒫\_s(1−Ψ)F; the kernel formula of ℍ^{d+1} is right.
- *Section 6.* The sizes ρ², ς = ρ^{4a₂}, ≤ ρ³; the iterated Cauchy–Schwarz and Jensen argument; in the determinant 1/32 against an exponent > 7/8; rank d+3 against ≤ d+2. Right.
- *Section 7.* Order of the choices: ε′ = min(ε,ϖ)/4 → ℓ, e₀ → e₂ = e₀/10 → numbers of Lemma 7.4 for the second side → for the first side. The two-box lemma, the elimination of the bilinear form and the example after Theorem 2 are right.
- *Section 8.* (12k+6)K′ ≤ N₀−K′; compatible ranges give the product structure; 4c\_\* ≤ ε₆/2; 64(d+3) ≤ Kε₅/10. Right.
- *Sections 9 and 10.* Lemma 9.5: every item follows from the exact statement and the factors n(B), with F1. Lemma 10.1: exceptional sets ≤ Cθ\_\*², coefficients ≤ 4ε\_l^{−1/(4D₀)}. Right.
- *Sections 11 and 12.* Lemma 11.2 (Cases I, II, at most ϱ^{−Q₁ϖ/8} spaces Z), Lemma 11.3 (exponents 1/2−4b₀, and r^{−3L} ≤ ϱ^{−3/100}), Proposition 12.1 (r^{−7𝗌}, Q₂ = Q₂(d) because ϑ^{−1} ≤ r^{−𝗌}), Lemma 12.2 (interleaved widths), at most 2(D−1) \< m strict changes in a block. Right.

## 12. Second derivation 1: why d ≤ 3p+1 is enough (Lemma 9.4 and the states)

This is one argument for all three items. It could replace the proof in the paper.

**(∗)** Let B be Lorentzian of dimension p+2. On B^⊥ the form is negative definite, and dim B^⊥ = d−p ≤ 2p+1. Mutually orthogonal subspaces of a definite space are independent. *So B^⊥ does not contain two mutually orthogonal subspaces of dimension p+1.*

*(a)* Let B∧E ⊥ B₁∧E₁, that is 𝔅(b,b₁)𝔅(e,e₁) = 𝔅(b,e₁)𝔅(e,b₁) for all b, b₁, e, e₁.
- If 𝔅 = 0 on E×E₁, then 𝔅 = 0 on B×E₁ or on E×B₁. So E and E₁ are orthogonal subspaces of B^⊥, or of B₁^⊥, against (∗).
- Otherwise let 𝔅(e⁰,e₁⁰) = 1. Then 𝔅(b,b₁) = u(b)w(b₁) with u = 𝔅(·,e₁⁰) and w = 𝔅(e⁰,·), and u, w ≠ 0, because two Lorentzian spaces are never orthogonal. Let F = ker u ⊂ B, dim F = p+1. Then F ⊥ B₁. Put b ∈ F, e = e⁰ and b₁ with w(b₁) ≠ 0 into the identity: F ⊥ E₁. So F and E₁ are orthogonal subspaces of B₁^⊥, against (∗).

*(b)* Let Λ²B ⊥ B₁∧E₁, and suppose that 𝔅 ≠ 0 on B×E₁. The hypothesis says that 𝔅(·,b₁)|\_B and 𝔅(·,e₁)|\_B are always proportional. Since neither family is identically 0, all these functionals are multiples of one functional u. F = ker u has dimension p+1 and is orthogonal to B₁ and E₁. So F and E₁ contradict (∗) in B₁^⊥.

*(c)* Let Λ²B ⊥ Λ²B₁, and let E₂ be orthogonal to B and B₁. The rank of 𝔅 on B×B₁ is 1. So F = B∩B₁^⊥ has dimension p+1, and F and E₂ contradict (∗) in B₁^⊥. ∎

*Sharpness.* For d = 3p+2 let V = ℝo ⊕ F₁ ⊕ F₂ ⊕ F₃ be orthogonal with 𝔅(o,o) > 0 and dim F\_i = p+1. All three items fail: (a) for B = B₁ = ℝo⊕F₁, E = F₂, E₁ = F₃; (b) for B = F₁⊕ℝ(o+f), f ∈ F₃ small, f ≠ 0, B₁ = ℝo⊕F₂, E₁ = F₃; (c) for B = ℝo⊕F₁, B₁ = ℝo⊕F₂, E₂ = F₃. These are the three linked spheres of Section 1.5.

*Consequence, without errors.* At a persistent time 𝒱 ⊃ aΛ²B⊕(B∧E), 𝒩 ⊃ a′Λ²B⊕(B∧E′), 𝒱 ⊥ 𝒩. a = a′ = 1 is impossible because κ ≠ 0 on Λ²B. If a = a′ = 0, then E ⊥ E′ in B^⊥, both of dimension ≥ p+1, against (∗). If the state B is followed by the state A, then B\_{t₁}∧E ⊥ hB\_{t₂}∧hE₁, against (a). If (15.1) holds and i′ has the state A, then i has the state A, Λ²B\_i ⊥ h\*B\_{i′}∧h\*E₁, so B\_i ⊥ h\*E₁ by (b), and E₂ = h\*E₁ contradicts (c).

## 13. Second derivation 2: the type (0,p) does not occur (Proposition 13.1), without errors

*Contact elements.* Let r₀ = p. By Lemma 11.3(c), in the limit, 𝔳\_i = 𝐯(y\_i)∧W with W ⊥ 𝐯(y\_i). So 𝔳\_i is given by a point y\_i and a p-dimensional space Π\_i of directions at y\_i: 𝔳\_i = 𝐯(y\_i)∧D\_{y\_i}Π\_i. A Möbius map h sends (y,Π) to (hy,h′(y)Π).
- *Type (1,0).* By Lemma 9.1(c) 𝐯(y) ∈ B and 𝔳 ⊂ Λ²B. So y lies on the p-sphere S\_B = {y: 𝐯(y) ∈ B}, and Π is its tangent space.
- *Type (0,p).* By Lemma 9.1(b) 𝔳 = 𝐯(y)∧E. So y lies on the (d−p)-sphere S^E = {y: 𝐯(y) ⊥ E}, and Π is its normal space.

*One change is impossible.* Let h be a fixed word, and suppose that for the same B and E₂ the element at the time i₁ has the type (1,0), and the element at the time i₂, i₂−i₁ = |h|, has the type (0,p). Transport with h: 𝐯(y)∧(B∩𝐯(y)^⊥) = 𝐯(y)∧E′ with E′ = hE₂. So E′ ⊂ B, and 𝐯(y) ∈ B∩E′^⊥. This space has dimension (p+2)−p = 2 and contains at most two isotropic lines. *So there are at most two such points y.* But for a fixed rest of the word the words g₁ with the same subspaces have measure ≥ ϱ^{4c\_♯′}, and only a set of measure ≤ Cϱ^{βc\_♮′} ≤ Cϱ^{5c\_♯′} of them has its point y\_{i₁} in two balls of radius ϱ^{c\_♮′}. Contradiction.

*Start.* By (T3) 𝔳\_{i₁} ⊂ Λ²(g₁^{−1}Z), and g₁^{−1}Z has few values. So the same argument with B = g₁^{−1}Z shows that the first persistent time of the short family does not have the type (0,p).

*In between only the two types are possible.* Let 𝒱\_t have the type (0,p). By Lemma 9.1(d) the chords of 𝒱\_t, seen from x\_t, lie in a p-dimensional space U. As L\_{hx}(Ad(h)X) = |h′(x)|·o·L\_x(X), the chords of 𝔳\_{t′}, seen from x\_{t′}, lie in an image U₁ of U for all t′ \< t, and U₁ depends only on the rest of the word and on the value of 𝒱\_t. By minimality this is true for 𝒱^♭\_{t′}, too. So a^♭p+e^♭ ≤ p, and e^♭ ≥ p if a^♭ = 0. Hence all types before t are (1,0) or (0,p).

*End.* The first type is (1,0), a change from (1,0) to (0,p) is impossible, so t does not have the type (0,p). ∎ (With errors one needs short steps, because r^{−a} has to be compensated by the widths; this is the role of the family 𝔽′.)

## 14. Attempts to break the statements, and tests

The scripts and their output (`LOG.txt`, all exit codes 0) are in `checks/paper-gap-above-obstruction-4/`. *Numerical evidence is not proof;* only the scripts marked "exact" use exact arithmetic.

- `ranks_exact.py` (exact): for d = 3p+2, p = 1..5, all three items of Lemma 9.4 fail; for d = 3p+1 the needed ranks are p+3, 2, 2. The Lie algebra generated by Λ²B and Λ²B₁ is Λ²(B+B₁) in five examples (Lemma 9.3).
- `formulas_exact.py` (exact): the formulas of Section 2 and all identities of Lemma 9.2, 240 random cases, d = 2, 3, 5, 7.
- `windows_exact.py` (exact): the windows, blocks and ranges, 8408 checks; ⌊(d−2)/3⌋ = ⌊(d−3)/2⌋ for d ≥ 5 only for d = 5, 6, 8.
- `constants_order.py`: the 89 uses of the inequalities; none is against (11.1).
- `min_lemma94.py` (floating point, p = 2): the minima that Lemma 9.5(g) needs are 0.04, 0.007, 0.09 for d = 7, and 0 up to rounding for d = 8.
- `model_linked_spheres.py` (floating point): a model with two linked spheres. Before the change the types are (1,0) and (0,p+1), after it they are exchanged, and 𝒱 ⊥ 𝒩, as Section 14 says. If the words of the second sphere begin at the time u and only p+1 fixed points y^j are used, the type (0,p) does occur; so the condition in (T3) that p\_𝐦 lies near Z, and i₁−u ≥ 𝗌′ in Lemma 13.3, are essential. With three linked spheres in d = 3p+2 both types are (0,p+1): the scheme breaks exactly where the paper says it does.
- `resolvent_kernel.py` (high precision): the kernel of Step 5 in Section 5 satisfies the radial equation.
- By hand: limit sets in a round p-sphere (then B^⊥ leaves no room and there is no bad window), p = 1, d = p, words of length 0, windows whose length is no multiple of ℓ, linking pairs at both ends of a window. No statement failed.

## 15. Readability

The paper is readable for an expert who sees it for the first time. Section 1.4 is a good guide, and the notation table helps. The hardest part is Section 13, because the reason for the chain of short steps comes late. I suggest for line 1494 the geometric picture of Section 13 above (tangent p-sphere against normal (d−p)-sphere, at most two common points). The three meanings of "small" (𝔽-small, 𝔽′-small, "small" in Section 15) are clearly defined. I found no superfluous passage of weight and no passage that is wrong.

## 16. Limits and disclosure

- Not seen: Naud 2005, Stoyanov 2011 (the paper says so, too), Sullivan 1979, Tao–Vu 2006. The notes for d = 3, 4 and the paper [UF] were compared with the quotations, but not proved again. No search of the literature was made.
- I audited another part of the public note `NOTE-GAP-ABOVE-OBSTRUCTION.md` before (`AUDIT-GAP-ABOVE-OBSTRUCTION-1.md`). I opened the notes and the older audits only after two complete passes of this paper. I did not see the reports of the other three auditors of this paper.
- The two second derivations are in the exact case. For the errors I followed the paper and computed its bounds again. They were written with knowledge of the text and are not an independent proof of Theorem 1.
