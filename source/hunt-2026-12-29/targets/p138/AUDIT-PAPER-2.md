*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026, that had no part in writing the paper `papers/p138-invariant-measure-smooth-functions-nls-circle.tex`. It is about the version of the paper before the corrections (70 pages, sha256 of the .tex `757a6ec8bf03a03bb831f2a03ebaa9d1d27f6377e30bcd0123fc7ac946fee97b`); line numbers refer to that version. The six findings, the remark on Lemma 3.6 at the end of Section 3 and the remark on 13.3 in Section 9 of this report are carried out in the published version. The programs are in `checks/paper-2/`. No human has checked the paper or this report. sha256 of the original report: `7b912787af68352944e639005a14ccd2071bc3552f6e5c0409fae999a9acbc8c`.*

# Audit 2 of the paper "An invariant measure on smooth functions and invariant tori for the nonlinear Schrödinger equation on the circle"

## Part 2: Sections 2 to 6 and the parts of Appendix A which belong to them

Object: `p138-invariant-measure-smooth-functions-nls-circle.tex`, sha256 `757a6ec8bf03a03bb831f2a03ebaa9d1d27f6377e30bcd0123fc7ac946fee97b` (2431 lines; PDF with 70 pages, same text). Date of the audit: 31 December 2026. The auditor is an AI agent with no part in the writing of the paper. All line numbers (l.) are those of the .tex.

## 0. Result

* **My part (Sections 2–6, and Appendix A as far as it concerns them): VALID.** Every numbered statement is VALID. I found no gap and no error in a proof. No constant is used before it is chosen, and no constant depends on N, on the angles, on the point v or on the box.
* Three texts without a number are VALID WITH MINOR FIXES: l.339 (an imprecise "≤"), l.571 (Remark (3) in 3.7 says more than the quoted theorem gives), l.2279 (a unit is missing). Two short additions (l.904, l.1029) save the reader a search. Outside my part, one sentence of the introduction (l.245) is false as it stands; it only describes the idea of the proof. None of the six changes touches a proof. The new texts are given in part 3.
* **Paper as a whole: VALID WITH MINOR FIXES**, as far as my reading goes. Sections 2–6 were checked line by line several times. Sections 7–10 and 13–15 belong to other auditors; I followed them once line by line, re-derived the main estimates, and found no error. Sections 1, 11 and 12 were read. The minor fixes are the six wording changes and four places in "Provenance" which were still open in this version.

## 1. What was done

The whole paper was read once. Then Sections 2–6 and Appendix A were worked through several times line by line with all estimates re-derived. The last complete pass was made after a first version of this report was written, in order to check every line number and constant in it. In that pass I also followed Sections 7–10 and 13–15, because they use my part and because this report also gives a verdict on the whole paper. Only after my own opinion on Sections 2–6 was complete did I read the public note on which they are based and its first three audits. I made my own table of all exponents in exact rational arithmetic (79 inequalities), attacked the lemmas with random and exhaustive tests, and wrote second derivations of the two steps which I consider the most critical ones.

## 2. Verdict for every numbered statement, and what the constants depend on

| Statement | Verdict | Constants |
|---|---|---|
| Lemma 2.1 (l.302) | VALID | C(f) only (degree and coefficients of f); β(m)=b+O(m) with the same β for all modes |
| Lemma 2.2 (l.323) | VALID | none; signs checked (θ' = ∂\_I F, I' = −∂\_θ F, {𝒩,X^λ} = −iD(λ)X^λ) |
| (3.1), (3.2) | right | none; the map 𝔠 ↦ ℓ(𝔠) can be chosen injective at each vertex |
| Lemma 3.1 (a), (b), (c) (l.351) | VALID | C\_2 = C\_2(C\_1) |
| Lemma 3.2 (a), (b), and "\|k\| ≥ 6 if D = 0" (l.379, 393) | VALID | explicit |
| Lemma 3.3 (l.407) | VALID | explicit |
| Lemma 3.4 (a), (b) (l.415) | VALID | explicit; second derivation in 6 (A) |
| Proposition 3.5 (l.441) | VALID | ε\_1, C, c depend on p only; N\_0 = N\_0(p); Σ 3δ\_j = 0.2467 ≤ 1/2 |
| Lemma 3.6 (l.495) | VALID | c', C' depend on p and M' only (M' ≥ 8) |
| (3.7) | right | C\_0 = C\_0(f), since p = 4q is fixed; c'(f,M') |
| 3.7: (a'), (b') (l.541, 543) | VALID | c\_e = min(1/8, 2^{3−2e}) |
| 3.7: Remark (1) | statement quoted from [NM], not proved here, and the text says so; it agrees with [NM] | |
| 3.7: Remark (2) | VALID | |
| 3.7: Remark (3) | VALID WITH MINOR FIXES | finding 2 |
| (4.2), (4.4), (4.5), (4.7), (4.8), (4.10) | right | none |
| Lemma 4.1 (l.643) | VALID | absolute; c\_s = 6.6428 |
| Lemma 4.2 (l.661) | VALID | c\_1 = s/(4c\_s) |
| Lemma 4.3 (a), (b) (l.681) | VALID | c\_2 = c\_1/4, C absolute |
| Lemma 4.4 (a), (b) (l.698) | VALID | C absolute (C = 17 is enough) |
| Lemma 4.5 (l.718) | VALID | C absolute |
| Lemma 4.6 (a), (b) (l.763) | VALID | C' = C'(C\_R); c\_3 absolute (about 10^{-23}; harmless, because R\_j ≤ 2^{−gm\_n}/50 and m\_0 is large) |
| (5.1)–(5.8) | right | m\_0 ≥ m\_\*(f,M) |
| Lemma 5.1 (l.863) | VALID | m\_0 ≥ m\_\* |
| Lemma 5.2 (a), (b) (l.886) | VALID | C(q) |
| Lemma 5.3 (l.906) | VALID | C(M) |
| (5.9)–(5.12) | right | C\_0(f), m\_0 ≥ m\_\*(f,M) |
| Lemma 5.4 (l.944) | VALID | C(f), m\_0 ≥ m\_\*(f) |
| Lemma 5.5 (a), (b), (c) (l.955) | VALID | m\_0 ≥ m\_\*(f,M) |
| (6.1) ⇒ (5.7); (𝒮\_0) | right | |
| Proposition 6.1 (l.1035) | VALID | m\_\*(f,M) |
| Lemma 6.2 (a), (b) (l.1043) | VALID | m\_\*(f,M) |
| Lemma 6.3 (a), (b), (c) (l.1083) | VALID | m\_\*(f,M) |
| (6.8)–(6.15), Remark on θ\_\* | right | m\_\*(f,M) |
| Appendix A, both tables, order of the choices | right | |
| Appendix A, sentence l.2279 | VALID WITH MINOR FIXES | finding 5 |

The last lemma of Section 4 is 4.6; the initial Hamiltonian is treated in Lemmas 5.4 and 5.5, and the inductive step is Proposition 6.1 (proved in 6.4, 6.5 and 8.2).

Outside my part I followed Lemmas 7.1, 7.2, 8.1–8.3, Proposition 8.2, Lemmas 9.1–9.4, 9.6, Proposition 9.5, Lemmas 10.1, 10.2, 13.1, 13.2, 14.1–14.3, 15.1, 15.3, Proposition 15.2 and the proofs of Theorems 1–4 once. I found no error. The detailed verdicts on them are given by the other auditors.

## 3. Findings

All are of the kind "wording"; no proof is affected.

**Finding 1 (3.1, l.339).** Text: "the usual coefficient of X^λ is F̃(λ) times a multinomial coefficient ≤ (number of orderings)". The factor is *equal* to the number of the different orderings of λ. This matters a little, because (5.9) uses exact quotients of these numbers. New text: "… is F̃(λ) times the number of the different orderings of λ (a multinomial coefficient)."

**Finding 2 (3.7, Remark (3), l.571).** Text: "For the quintic equation … the corresponding statement is false: for every M>3 Tong and Li construct …". The facts quoted from Tong and Li (arXiv:2610.22072v4, Theorem 1.1) are right. But their theorem says that no solution stays in the set where |u\_n|²/(A⟨n⟩^{−M}) is within 3/10 of 1. Data as in (1.2) have |ζ\_n|² between 1/2 and 1, a quotient 2 > 1.3/0.7. So such data are typically outside every set of this form, and for them the theorem says nothing. It does contradict the statement for data with 3/5 ≤ |ζ\_n|² ≤ 1 (use 4A/5 in place of A: the quotients are in [0.75, 1.25], and (1.4) keeps them in [0.7, 1.3] for small A). By comment (8) in 1.4 the lower bound 1/2 is only a convention, so the sense of the remark is right, but the sentence is stronger than what is quoted. New text: "… is false, at least for data as in (1.2) with 3/5 ≤ |ζ\_n|² ≤ 1: for every M>3 …", and at the end "(With 4A/5 in place of A this set contains these data and, for small A, all functions which satisfy (1.4).)"

**Finding 3 (5.4, l.904).** "Then 𝔲^a\_{n,j} ≤ a\_j/50 for all j": for close modes this needs 2^{gm\_0} ≥ 50, whereas the only condition of this kind that is written (l.858) is 2^{gm\_0} ≥ 40, for another purpose. It is covered by "m\_0 large". New text: "… for all j (for close modes if 2^{gm\_0} ≥ 50), and …".

**Finding 4 (6.1, after (6.5), l.1029).** The terms V^{(l)}\_{(n)} are series with respect to other systems than R\_n and W\_n. The reader has to find out where the sum H\_n = h\_n + R\_n + W\_n + ΣV^{(l)}\_{(n)} is defined. The needed fact is proved in 5.4 (l.884), and the sum is finite for given N. One sentence should be added: "The decomposition of H\_n holds where all terms are defined. (The domains of the systems 𝔖\_{n,l}(B\_n), l>n, are smaller than the one of 𝔖\_n(B\_n), see Section 5.4, and for given N only finitely many of the V^{(l)}\_{(n)} are different from 0.)"

**Finding 5 (Appendix A, l.2279).** "The sizes of the functions themselves are the tenth powers of these numbers." By (4.4) a function is bounded by 𝔲^+ times the tenth power. New text: "The sizes of the functions themselves, measured in the units of Section 5.2, are the tenth powers of these numbers: by (4.4) they have to be multiplied by 𝔲\_n^+, and for the terms V^{(l)}, whose quasi-norms are flat, by 𝔲\_l^−."

**Finding 6 (outside my part: introduction, 1.5, item (4), l.245).** Text: "So no step needs a divisor with a precision which is better than the action of the smallest mode of k; the precision is always tied to the largest action." The first half is false as it stands. When k becomes strong at the generation n, the threshold for the divisor is χ\_{n+1} ≈ 2^{−1.0009m\_n}, whereas only a\_max ≥ 2^{−0.99m\_n} is known. If all modes of k are of comparable size, the threshold is therefore smaller than *every* action of k. Example: k=e\_J+e\_{J+4}+e\_{J+5}−e\_{J+1}−e\_{J+2}−e\_{J+6} with J large compared with M; here Σk\_j=Σjk\_j=Σj²k\_j=0. What is meant, and what the proof does, is this: the threshold is about a\_max^{1.011}, and it does not depend on the smaller actions. New text: "So the lower bound which is needed for the divisor when a term becomes strong is about a\_max^{1.011}, however small the other actions of the modes of k are: the precision is tied to the largest action, not to the smallest one."

Not necessary, only remarks: several letters have more than one meaning (u\_n(w), u\_n, u^{(n)}; p, A, κ, n), mostly announced in the text. In Lemma 3.6 (A) the hypothesis k\_n(λ) ≠ 0 is not needed for the first estimate, only for the gain. The open places in "Provenance" have to be filled.

## 4. Record of the check, in eight groups (a) to (h)

**(a) The first transformation.**
* *Domain.* Ξ and Ξ^{-1} are defined on the full complex polydisc {|X\_𝔫| ≤ 2ϖ⟨𝔫⟩^{−M'/2}}, i.e. on a full ball of the weighted ℓ^∞ space with the weight ⟨n⟩^{M'/2}, with values in the ball with 3ϖ, for every M' ≥ 8 and ϖ ≤ c'(f,M'), |m|\<1, uniformly in N. No set of data is excluded. Nothing is claimed for H^σ norms, and nothing is claimed for all M' at once. The later sections use M' = M, M/2, M−0.1, M\_0−0.1, M\_0/2, which is allowed.
* *Order at least 6 without small divisors.* Yes. The terms of degree 4 with k≠0 are removed with |D| ≥ 2; those with k=0 are −½β(m)Σ|u\_n|⁴ and stay. All later divisors satisfy |D| ≥ w\_1/2 ≥ N\_j/2 by Lemma 3.2(b). All divisors are non-zero integers.
* *Weak terms.* A term with the index k is weak at the generation n if D(k)=0 and no mode of k is active (all a\_j \< 2^{−0.99m\_n}). Then |k| ≥ 6. They are not removed, because the actions of their own modes move the divisor only by about |k|a\_max, which is hardly more than χ\_{n+1}, and no other lower bound for the divisor is available. They do no harm: six letters give 6·0.495 = 2.97, hence 1.77 in relation to the unit 2^{−1.2m\_n}, and 1.752 is needed. With four letters one would get 0.78; there the scheme would fail, as the paper says.

**(b) Section 3.7.** "n² is used only in two ways" is right; I checked every place in Sections 2–10 and 13. (D(k) is an integer: Lemma 6.3(c). Lemma 3.2 and its remark: 3.4, 3.5, 5.5, 6.1. Everywhere else n² is only the name of the main part of the frequency.) Remark (2) is right: the derivative of |w\_{n\_1}|² at 0 is a polynomial which is not identically 0, because the monomial φ\_{n\_3}φ\_{n\_4}φ̄\_{n\_2}φ̄\_{n\_1} is not cancelled by the complex conjugate (n\_1 ≠ n\_3, n\_4); it uses f'(0) ≠ 0. The convergence for A→0 needs only finitely many modes up to a small error, and the law of φ does not depend on A. The sentence on 𝕋^d is right: every rectangle gives n\_1+n\_2=n\_3+n\_4 and |n\_1|²+|n\_2|²=|n\_3|²+|n\_4|², and the proof is the same. It agrees with 1.6. The sharpness example V\_0=1/2, V\_{±1}=−1/2 is right.

**(c) Section 4.** All lemmas are right. The conservation of momentum enters only in (4.10), with the right signs: κ(z\_j)=−e\_j, κ(z̄\_j)=+e\_j, e^{ik\_jθ\_j} has κ\_j=k\_j. If a monomial has exactly one letter of the far mode h, then κ\_h=±1, and Σjκ\_j=0 (Σκ\_j=0 if h=0) gives a second mode j' with ⟨j'⟩ ≥ ⟨h⟩/r. This is really needed: in a random test without conservation of momentum (4.10) fails.

**(d) Section 5.** See part 5. The three cases in Lemma 5.5(c), after the allowed factors: w\_4 ≥ Y\_l^{0.4} gives 2^{−4.8x}; Y\_l^{1/4} ≤ w\_4 \< Y\_l^{0.4} gives 2^{−6m\_{l−1}} ≤ 2^{−5.994x+6}; w\_4 \< Y\_l^{1/4} gives 2^{−2.4x+3x−6m\_{l−1}} ≤ 2^{−5.394x+6}. All are at most 2^{−4.8x}, x=m\_l. The order of the choices (s, q, μ, g, κ, M; then the constants of f; then m\_\*; then A and m\_0) is respected.

**(e) Section 6.** (6.1)–(6.15) are right. The splittings into strong, weak and index-k parts are Fourier projections with respect to the angles. So R\_n, W\_n, F\_n are functions of (u;m) which do not depend on v ∈ B\_{n+1}, although their coefficients do. The homological equation is solved exactly with the divisor k·∂\_I h\_n(I,m) as a function of I; there is no linearization error. In each step 4δ\_n of the available 32δ\_n = σ\_n−σ\_{n+1} is used. The sums over n converge (exponents 0.07 in (6.5), 0.7 in (6.1), 0.047 in Lemma 6.2). The number of active modes enters only through K\_{n+1}/w\_n in (6.8). There is no circle between 6.4 and 6.5: 6.4 uses (6.1) for n+1, and 6.5 proves it from (6.11), Lemma 5.3 and Lemma 4.3(a) alone.

**(f) Interface to Sections 7 and 8.** Section 6 assumes *no* statement on probabilities. Terms with |k·Ω^{(n)}(c)| \< χ\_{n+1} at the centre c of B\_{n+1}, or with |k|>K\_{n+1}, are kept. F\_n contains only indices k which are strong at n, with supp k ⊂ Λ\_n, |k| ≤ K\_{n+1} and |k·Ω^{(n)}(c)| ≥ χ\_{n+1}. Lemma 6.3(a) transfers this to all v in the box, with an error ≤ χ\_{n+1}/4; Lemma 6.3(c) treats D(k)≠0 without active modes, where the divisor is ≥1/2. Section 7 proves for Σk\_j=0, supp k∩𝒜\_n≠∅, |k| ≤ K\_{n+1} and v uniform in B\_n that |k·Ω^{(n)}| ≤ χ has probability ≤ (16/|b|)2^{m\_n}χ, and 8.3 uses it with χ = 2χ\_{n+1}. This is exactly what is needed. In the other direction Section 7 needs (5.6), (6.2), (6.6), (6.8); all are proved in Sections 5 and 6 on the whole box, and h\_n is holomorphic on the polydisc 𝒫\_{Q\_n}(v), so the derivatives exist. Lemma 7.1, Lemma 7.2, Lemma 8.1, (6.4) for n+1 and the estimates in 8.3 were re-derived and are right.

**(g) The initial datum is the only parameter.** v enters only through J^{(n)}(v), θ^{(n)}(v) and 𝗆(v). The close modes are expanded at J\_j^{(n)}(v), the far modes at 0, the spectators are parameters with |s\_i|\<p\_{n,i}. The norms of the coefficients are suprema over the box, so every estimate is uniform over the box, and also in N, ϑ and the box itself.

**(h) Form.** Author line, running head and metadata: "Curated by Paata Ivanisvili", nothing else; no affiliation, no address, no e-mail. "Grok Bot"/"Grok Build" and "not checked by a human" are in the abstract and in Provenance. The items [N1]–[N7] of the bibliography give file names in the public repository, which are needed as references. What the abstract and 1.4, 1.5 say on Sections 2–6 is proved, except for the sentence in finding 6. The PDF has no overfull lines, no missing glyphs and no undefined references, and every item of the bibliography is cited.

## 5. Numbers in exact arithmetic

s=1/10, q=10^8, p=4q, M ≥ 10^15, μ=10^{-3}, g=10^{-4}, κ=1/25. The complete table with 79 inequalities is in `checks/paper-2/numbers_table.txt` (program `t_numbers.py` in the same folder, rational arithmetic); all are true. The most important and the tightest ones, as coefficients of m\_n if nothing else is said; the summand 10^{-5} stands for the allowed factor Υ\_n=2^{10^{-5}m\_n}:

| Place | Inequality | Margin |
|---|---|---|
| Lemma 5.1 (times Δ\_n; with 2g(1+μ) ≤ 0.21μ) | 2.4s+0.21s+0.01 = 0.271 ≤ 0.28 | 9·10^{-3} |
| Lemma 5.2(a), slope | 7.4q ≤ 8q | 0.6q |
| smallest close unit, Lemma 5.5 | 1.2+2g+2·10^{-7} = 1.2002002 ≤ 1.20021 | 9.8·10^{-6} |
| Lemma 5.5(a) | 0.1769 ≤ 1.76979s−10^{-5} = 0.176969 | 6.9·10^{-5} |
| Lemma 5.5(b) | 0.1765 ≤ 1.76682s−10^{-5} = 0.176672 | 1.7·10^{-4} |
| Lemma 5.5(c) | 0.239 ≤ 2.4s−10^{-5} = 0.23999 | 9.9·10^{-4} |
| Lemma 6.2, Hessian of e\_n | 0.047+3·10^{-8} ≤ 2.448−2.4 = 0.048 | 10^{-3} |
| Lemma 6.2, sum over n | 0.99κ = 0.0396 ≤ 0.047 | 7.4·10^{-3} |
| (6.7) | 2.4+2.4−2.448 = 2.352 ≤ 2.4 | 0.048 |
| Lemma 6.3(b) | 1.000875+(1+μ)/(2M) ≤ 1.2 | 0.199 |
| (6.11) | 0.0724 ≤ 0.1725−s(1−μ/8)(1+μ) = 0.0724125 | 1.25·10^{-5} |
| (6.12) | 0.2448 ≤ 0.0724+0.1725−10^{-5} = 0.24489 | 9·10^{-5} |
| 6.5, polar norm of F\_n | 0.0723 ≤ 0.0724−2sg−10^{-5} = 0.07237 | 7·10^{-5} |
| 6.5, induction for (6.2) | 0.7 ≤ 0.72−12/q−2g−10^{-5} = 0.71979 | 0.02 |
| 8.3, mean value (times Δ\_n) | 0.28−1+(1+μ)/8 = −0.594875 ≤ −0.59 | 4.9·10^{-3} |
| Lemma 8.1, E\_1 | 1.965 ≤ 1.967625·0.999−6g−6·10^{-7} = 1.9650568 | 5.7·10^{-5} |
| Lemma 8.1, E\_2 | 1.75386 ≤ 2.957625·0.999−1.2−8g−6·10^{-7} = 1.7538668 | 6.8·10^{-6} |
| weak terms | 0.1752 ≤ s(6·0.495−1.2) = 0.177 | 1.8·10^{-3} |

The margin in (6.11) is small; it is sufficient, because the constant 4 and the rounding of m\_{n+1} are absorbed for m\_0 larger than about 2·10^5. In Lemma 8.1 nothing has to be absorbed: −1.753866775x+2.957625 ≤ −1.75386x+3 for all x ≥ 0.

## 6. Second derivations of the most critical steps

### (A) Lemma 3.4, by "balanced modes"

Let v=v\_1(λ) in (a) and v=v\_2(λ) in (b), and call a letter *large* if ⟨·⟩ > Rv. Adding (2.2) over a branch shows: a letter whose branch has only leaves ≤ v is not large; if the branch contains exactly one large leaf ℓ, the letter is within Rv of ℓ. Branches of different letters of a vertex are disjoint.

*(a)* Let ⟨i⟩ > 2R²v. Take the path v\_0,…,v\_t from the vertex with the leaf (i,+) to the one with (i,−). Let 𝔠\_s be the letter of v\_s which points to (i,−), 𝔠\_t=(i,−), and 𝔠\_{−1}:=(i,−). At v\_s only 𝔠̄\_{s−1} and 𝔠\_s can be large. If the sequence (𝔠\_s) is constant, each v\_s has i as its first simple pair and V\_1(λ\_{v\_s}) ≥ ⟨i⟩/(Rv). Otherwise the sequence, which begins and ends with (i,−), has a first and a last change, at two different vertices, and at both of them k\_i ≠ 0, so w\_1 ≥ ⟨i⟩. One of them is not the root. It has at most two large letters, so it is not bad, so it is good.

*(b)* If j does not exist or ⟨j⟩ ≤ 4R²v, then V\_2(λ) ≤ 4R²V\_1(λ), and (a) applies. If ⟨i⟩ ≤ 8R⁴v, there is nothing to prove. So let ⟨i⟩ > 8R⁴v, ⟨j⟩ > 4R²v. The large leaves are (i,±), (j,±).

*Change lemma.* Let the branch of a letter 𝔠 contain exactly one large leaf ℓ ≠ 𝔠, ⟨𝔠⟩,⟨ℓ⟩ > 2Rv. Follow the path from 𝔠 to ℓ. At every vertex of it only the letter pointing back and the letter pointing forward can be large. At the first change of the forward letter the mode of 𝔠 has a non-zero index, so w\_1 ≥ ⟨𝔠⟩; at the last change the mode of ℓ has a non-zero index, so w\_1 ≥ ⟨ℓ⟩. With two large letters these vertices are not bad; so they are good, if they are not the root.

*Step 1.* Suppose (N): no good vertex besides possibly the root has w\_1 ≥ ½⟨j⟩. Then k\_n(λ\_x)=0 for **all** vertices x and all ⟨n⟩ ≥ ½⟨j⟩. In fact, a vertex x, not the root, with such a k\_n ≠ 0 is bad. Its four letters are ≥ ¼⟨j⟩ > R²v ≥ 2Rv, so they correspond one-to-one to the four large leaves, and three of their branches do not contain the root. If one of these three letters is different from its leaf, the change lemma contradicts (N). Otherwise two of the three are conjugate, which is impossible by Lemma 3.2(a). For the root use Σ\_x k(λ\_x)=k(λ).

*Step 2.* Under (N) let x be the vertex with the leaf (i,+). By Step 1 it contains a letter (i,−). Let O be the other large letters; #O ≤ 2. If O=∅, V\_1(λ\_x) ≥ ⟨i⟩/(Rv). If #O=1, momentum gives ≤ R²v for this letter and V\_1(λ\_x) ≥ ⟨i⟩/(R²v). If #O=2, each of the three letters (i,−), O has exactly one large leaf, so the letters of O are ≥ ¾⟨j⟩, and by Step 1 they are conjugate. If their mode is not i, V\_2(λ\_x) ≥ ⟨i⟩/(Rv). If it were i, a letter of mode i would point to a leaf (j,±), and at the last change on this path k\_j ≠ 0, against Step 1. So (N) implies V\_2(λ) ≤ R²V\_2(λ\_x).

*Step 3.* If the first alternative fails, (N) is false: there is a good v', not the root, with w\_1 ≥ ½⟨j⟩. If a good vertex, not the root, has w\_1 ≥ ½⟨i⟩, we have the second alternative. Otherwise, if ⟨i⟩ ≤ 2⟨j⟩, the third one holds with V\_1 ≥ 1. Let ⟨i⟩ > 2⟨j⟩. As in Step 1 (with the first change in place of the last one) k\_i(λ\_x)=0 for all x. The vertex x with the leaf (i,+) has a letter (i,−), whose branch contains (i,−), because the leaves (j,±) and the small ones give at most ⟨j⟩+Rv \< ⟨i⟩. All other letters of x are ≤ ⟨j⟩+Rv ≤ 2⟨j⟩ \< ⟨i⟩. So i=i\_1(λ\_x) and ⟨i⟩ ≤ 2⟨j⟩V\_1(λ\_x): the third alternative. ∎

### (B) The relative size of the changes of the actions, (6.1), without polar quasi-norms

This avoids Lemmas 4.6 and 5.3. Let r=|𝔪|, x\_𝔪=|F\_𝔪|e^{σ\_n r}/𝔲(supp 𝔪). By (6.11) and s\<1, Σ\_𝔪 x\_𝔪 ≤ ε\_F := 2^{−0.724m\_n}. Follow the flow from u^{(n)}(v), as long as |y\_h| ≤ 1 for close h and I\_h ≤ 2J\_h for far h. Then all letters are ≤ 1 in absolute value, since |z\_h|² ≤ 4.2a\_h/𝔲\_h ≤ 4.2·2^{−gm\_n}. We have İ\_h = −∂\_{θ\_h}F\_n, and only monomials with k\_h≠0 contribute, with a factor |k\_h| ≤ r.

* *h close:* |İ\_h| ≤ Σ r e^{−σ\_n r}x\_𝔪𝔲\_h ≤ ε\_F𝔲\_h.
* *h far, at least two letters of the mode h:* |F\_𝔪𝔪| ≤ x\_𝔪e^{−σ\_n r}𝔲\_h|z\_h|² = x\_𝔪e^{−σ\_n r}I\_h ≤ 4.2a\_h x\_𝔪e^{−σ\_n r}.
* *h far, exactly one letter:* k\_h=±1, and by momentum (charge, if h=0) there is j'≠h with k\_{j'}≠0, ⟨j'⟩ ≥ ⟨h⟩/r.
  * j' far: a\_j/𝔲\_j is a nonincreasing function of ⟨j⟩ with logarithmic slope ≥ −M; so 𝔲\_h|z\_hz\_{j'}| ≤ 4.2a\_h[(a\_{j'}/𝔲\_{j'})/(a\_h/𝔲\_h)]^{1/2} ≤ 4.2r^{M/2}a\_h.
  * j' close: a\_h ≥ r^{−M}a\_{j'} ≥ r^{−M}2^{−(1.2+g+2·10^{-7})m\_n}, and 𝔲\_h ≤ 2^{−1.2m\_n}; so 𝔲\_h ≤ r^M2^{2gm\_n}a\_h.
* *Spectators:* I\_h is constant.

The powers r^{M+1} are absorbed by e^{−σ\_n r}, σ\_n ≥ ½. So |İ\_h| ≤ C(M)2^{2gm\_n}ε\_F a\_h ≤ 2^{−0.72m\_n}a\_h/50 for far h and ≤ 2^{−0.72m\_n}𝔲\_h for close h. This closes the continuity argument and gives the first half of (6.1), with 0.72 in place of 0.7. For the angles, θ̇\_h=∂\_{I\_h}F\_n: for close h |θ̇\_h| ≤ ε\_F; for far h ∂\_{I\_h}𝔪=((α\_h+β\_h)/2)𝔪/I\_h with I\_h ≥ 0.1a\_h, so |θ̇\_h| ≤ C(M)2^{2gm\_n}ε\_F; for spectators |θ̇\_h| ≤ ε\_F/⟨h⟩ by the weights ω(·,{1}). This is the second half of (6.1). The argument works on the complex polar domain as well, and a monomial with letters of the modes h and l is bounded by the smaller one of the two bounds. So Cauchy's estimates give the entries of DΦ\_n^{-1}−1 and (6.2) as in the paper. ∎

### (C) The balance of the exponents in one step, in ordinary sup norms (m=m\_n)

R\_n: 2^{−1.2m−1.725m}. Divisor: 2^{−1.000875m}. F\_n: 2^{−1.2m−0.724m}. New terms E\_n: 2^{−1.2m−2.448m}. Part of index 0 of E\_n in the frequencies: second derivatives ≤ 2^{−2.448m}/𝔲\_n^− = 2^{−0.048m}, summable and below A^κ; so the twist −b survives. This is the point where the smallest unit 2^{−2.4m} must be larger than E\_n in relative size, and where the precision 1.725 > ½(2.4+1.000875) = 1.7004… of R\_n is used: the relative size of E\_n is 2^{−(2·1.725−1.000875)m} = 2^{−2.449m}, and 2.449 > 2.4 is needed. Weak terms: 2^{−2.97m}, needed 2^{−2.952m}. Loss by the change of units: 2^{0.28Δ\_n} in the quasi-norm, gain by the probability: 2^{m\_n}χ\_{n+1} ≤ 2^{−0.87Δ\_n}; product 2^{−0.59Δ\_n}. This is why the exponent s\<1 is needed: with s=1 the loss would be at least 2^{2.4Δ\_n}.

## 7. Attempts to break the statements (numerical evidence, not proof)

No test found a violation. The programs are in `checks/paper-2/`; the file `README.md` there says which program belongs to which test.

* Lemma 2.1: exact comparison of coefficients for (p,N)=(1,2),(1,3),(2,1),(2,2),(3,1). Lemma 2.2: numerical integration, error 8·10^{-11}.
* Lemma 3.2(a): all cases with modes up to 40 (86920). (b), (b'): 1.7 million cases chosen near the critical configurations. (a') for e=2,3,4. The remark is sharp: |k|=6 with D=0 exists, e.g. (−5)+(−2)+(−2)=(−4)+(−4)+(−1), 25+4+4=16+16+1.
* Lemmas 3.3, 3.4: 2.55 million random trees. In 396 cases only the third alternative of 3.4(b) is true, so it cannot be omitted.
* Proposition 3.5: the exact terms of degree 6 after Step 0 (cubic equation, N=4 to 16) and of degree 6 and 8 (cubic plus quintic, N=3 to 6): sup V\_2|P̃'| does not grow with N (0.0094; 0.0667 and 0.0080). For the coefficients of I\_iI\_jI\_l the maximum of |c\_{ijl}|d\_{ij}/⟨l⟩ is between 2.1 and 2.7 for all N. For 120 resonances of six waves the coefficient of the cubic equation is 0, as it must be by integrability.
* (4.2), (5.10): 940000 exact cases.
* Lemmas 4.1, 4.3, 4.4(b), 4.5, 4.6 with (4.10): random systems with extremal coefficients. Largest quotients to the bounds of the proofs: 0.04, 0.23, 0.63, 0.5, 0.53. Control: without conservation of momentum (4.10) is violated by a factor 85.
* Outside my part: Lemma 15.1, 717060 exact cases with 𝓛(t)=Mt and 283033 cases with increasing slope, largest quotient to the bound 0.19. Lemma 14.3 in its critical configuration n=3c, o\_1=o\_2=c with the extremal slope: the quotient of the two sides is bounded for α\_\*=0.5 and 0.9 and unbounded for α\_\*=1, as the paper says.

## 8. Comparison with the public note and its audits (after my own opinion)

Sections 2–6 are the text of the public note almost word for word (repository paatai/bourgain-problems, commit be57266f, folder `source/hunt-2026-12-29/targets/p130`). A comparison word by word gave about 400 differences, nearly all typographic. No formula, constant or hypothesis was lost or changed by mistake. The real changes are harmless and were checked: Lemma 3.1 is split into (a), (b), (c); |λ|³ became |λ|⁴ in the proof of Proposition 3.5, which is what Lemma 3.1(b) gives; "near u=0" was added in Proposition 3.5; the Remarks (1)–(3) in 3.7 are new; the inclusion of the domains was moved to 5.4; (6.15) was reorganized. The corrections demanded by the first three public audits are carried out. These audits also found no gap in this part.

## 9. What the later sections take from Sections 2–6

**The lists of changes in 13.3 and 14.3.** Theorems 2, 3 and 4 depend on the claim that these lists contain *all* places in Sections 5 and 6 where a\_j=A⟨j⟩^{−M} was used. I went through Sections 5 and 6 with this question. The places are: (5.3); 𝒜\_n ⊂ Λ\_n^c; (5.5); 𝗆(v) ≤ CA; (5.6); Lemma 5.2 through (5.3); Lemma 5.3; (5.11), (5.12); Lemma 5.5(a), (b); Lemma 6.2; w\_n and (6.8); Lemma 6.3(a), (b); in 6.5 the comparison of the units of spectators with those of the dynamic modes. Each of them is treated in both lists, and the new numbers are right (0.99002, 0.98999, 1.97998, 2.96997, 1.7667, 1.76976, 2.3·10^{-5}; (13.7)). I also re-derived (14.10) and Lemma 14.1. **The lists are complete for Sections 5 and 6.** One trifle: 13.3 does not say that 𝔲\_h ≤ 2^{−1.2m\_n} for spectators h, which 6.5 uses for ∂\_mθ\_h; it follows at once from the inequality a\_h⟨h⟩² ≤ 2^{−2.4m\_n} given there, and 14.3 says it.

**(14.9), the explicit constant in Lemma 4.6(b), is right.** In the proof of Lemma 4.6(b) C\_R occurs only in the factor r^{sC\_R}, all other constants are absolute, and r^{sC\_R} ≤ (C\_R/δ)^{sC\_R}e^{sδr} for all r>0.

**(U2), (U3) and (15.4) in 15.2 are right.** For F\_{(1)} the bound (15.4) follows from |P\_red|\_ρ ≤ C(f)ρ², for the sweeps from part (1) of the proof of Proposition 3.5 with the weight 1. The sets 𝒮\_j of one sweep are disjoint, because N\_j ≤ w\_1(k(λ)) \< 2N\_j. (U3) follows from (6.1), Lemma 9.1(a), and the fact that F\_n does not depend on θ\_j for j ∈ S\_n.

## 10. Readability

Sections 2–6 are dense but well organized. An expert in KAM theory for PDE can follow them line by line: every lemma says what its constants depend on, the hypotheses of the lemmas of Section 4 are verified explicitly where they are applied, and Appendix A helps. The hardest places are the proof of Lemma 3.4(b), Lemma 4.5 (a spectator becomes dynamic), Lemma 5.5(c), and the bookkeeping of the systems 𝔖\_{n,l}; Finding 4 removes one of the difficulties.

## 11. Limits of this audit

Sections 7–10 and 13–15 were followed once, without second derivations; Sections 1, 11 and 12 and the bibliography were read (in Section 11 the example of an exact resonance and the bound for A\_0 were checked). The theorem of Tong and Li and the note [NM] were compared with the quotations, not checked. The tests are finite and are no proof. I checked the .tex with my changes for balanced braces and for labels, but I could not compile it. The auditor is an AI agent; no human has checked this report.

## 12. Verdict

* Every numbered statement of Sections 2–6, (a') and (b') in 3.7, and the tables of Appendix A: **VALID**.
* Remark (3) in 3.7 and the sentences l.339 and l.2279 (and, outside my part, l.245): **VALID WITH MINOR FIXES**.
* Sections 2–6 with their part of Appendix A as a whole: **VALID**.
* The paper as a whole, with the limits stated in 11: **VALID WITH MINOR FIXES**.
