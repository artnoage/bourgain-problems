*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version of `NOTE-NLS-DIRICHLET-WITHOUT-PARAMETERS.md` (one file at that time), Sections 8 and 9; the other parts are the subject of the reports `AUDIT-NLS-INTERVAL-DIRICHLET-1.md`, `AUDIT-NLS-INTERVAL-DIRICHLET-2.md`, `AUDIT-NLS-INTERVAL-DIRICHLET-3.md`, `AUDIT-NLS-INTERVAL-DIRICHLET-4.md`, `AUDIT-NLS-INTERVAL-DIRICHLET-6.md`, `AUDIT-NLS-INTERVAL-DIRICHLET-7.md`. The five remarks on wording in Section 6 are carried out in the published version. The programs are in `checks/nls-interval-dirichlet-audit-5`. sha256 of the original report: 435ea614b0c3fae72f7a0cad0ca2519ccfd669f0f07dc4db0548813418c1edb9.*

# Audit 5: Sections 8 and 9 of "The nonlinear Schrödinger equation on an interval with Dirichlet boundary conditions"

**Object.** The audited version of `NOTE-NLS-DIRICHLET-WITHOUT-PARAMETERS.md` (one file at that time), 268 740 bytes, sha256 6fcefa69a89b778c9c12810d0392d98e17a08640eff043142c1907d95088b5f3 (checked). [K] is `NOTE-NLS-CIRCLE-WITHOUT-PARAMETERS.md` (its audited version; hash checked).

**Scope.** Sections 8 and 9 line by line, and their use in Section 10. The statements of the other sections were taken as given, but I re-read or re-derived those on which 8 and 9 rest (list in Section 7). I made eight passes over Sections 8 and 9; in the last three I also compared this report with the text statement by statement. I audited the same sections of [K] before. Nothing was taken over from that audit, and every place where the new text differs was compared separately. I did not look for reports of other auditors.

## 1. Verdicts

| Statement | Verdict |
|---|---|
| Lemma 8.1 | VALID |
| Section 8.2: first estimate of (6.4), completion of Prop. 6.1, (8.3) | VALID |
| Proposition 8.2 | VALID |
| Lemma 8.3 | VALID |
| (9.1), (9.2) | VALID |
| Lemma 9.1 | VALID |
| Lemma 9.2 | VALID |
| Lemma 9.3, (9.3) | VALID |
| Lemma 9.4 | VALID |
| Proposition 9.5, with (9.5) | VALID |
| Lemma 9.6 | VALID |
| **Sections 8 and 9 as a whole** | **VALID** |

I found no gap and no error. Section 6 contains five optional remarks on wording; none is needed for correctness. This is a verdict on my part only. Theorem 1 depends also on the other parts, above all on Sections 3 and 6.

## 2. What is new against [K] in this part

1. *Folded indices.* Only the κ-letters, |κ| of them, may be counted, not all 𝗄-letters. The text does this everywhere.
2. *Quadruples.* Weak terms may have only four κ-letters as long as n \< n\_2. So Lemma 8.1 has a second case ν = 4, and the generation n\_2 needs an argument.
3. *Mirrored pairs* u\_j ū\_{−j}. The mode h of minimal unit may belong to such a pair, and the partner given by conservation of momentum may be −h or an active mode.
4. *Resonance claim in Prop. 8.2.* Indices without active mode are excluded by Lemma 6.4(c) if D(κ) ≠ 0, and by Lemma 6.5 if κ is a quadruple.
5. *Section 9.* There is no Galerkin system. The normal form is restricted to 1 ≤ |n| ≤ N, and one gets approximate solutions of the full equation with an error ≤ N^{−M/8}. The defect (9.5), the push-forward by Ξ and the error formula are new.
6. *Derivatives.* The entries between two spectators contain 1/d\_{hl}, which has the additional part |h−l|^{−8}.

All six points are treated correctly.

## 3. Section 8, line by line

Notation: x = m\_n, x^- = m\_{n−1} ≥ (x−1)/1.001, x' = m\_{n'} ≤ x^-, G = max(0, 0.495x^- − 0.505x').

### Lemma 8.1

*Assumptions of the direct change from 𝔖\_{n'} to 𝔖\_n.*

* (ii) of Lemma 4.5 is (5.6). It contains 𝔲\_{n,i}+2a\_i, which is enough because J ≤ 1.1a\_i.
* (i) holds with σ̃ = σ in the three cases of (4.9). Close–close: |α| ≤ 2·2^{−0.3x'} and ϱ = 2^{−(1.01+2g)(x−x')} with x−x' ≥ (μ/2)x. Far–far: ϱ ≤ 1. Far–close: J/𝔲\_{n',j} ≤ 1.1·2^{−gx'} and 𝔲\_{n,j}/J ≤ 10·2^{−gx}.
* The expansion of a holomorphic function in a given system is unique, and 𝗄, κ do not depend on the system. So the direct change is legitimate, although the terms were expanded in intermediate systems before.

*κ-letters and (8.1).* A mode j ∈ supp κ is not active at n−1, so a\_j \< 2^{−0.99x^-}.

* Close–close: 0.495x^- − 0.505x' ≤ (g/2+10^{−7})x' \< 10^{−4}x'. So G ≤ 10^{−4}x, and α = 1 is allowed.
* Far–far: ϱ\_j^{1/2} ≤ 2^{−0.505(x−x')} ≤ 2^{−G}.
* Far–close: (a\_j/𝔲\_{n',j})^{1/2} ≤ 2^{−0.495x^- + 0.505x' + 10^{−7}x}. Also α ≤ 1.

*The mode h of minimal unit (e = ∅).* The four cases are complete: h ∉ Λ\_{n'}; h ∈ Λ\_{n'} but h ∉ supp 𝗄; h ∈ supp 𝗄 close at n; h ∈ supp 𝗄 far at n. The new support is not empty, because κ ≠ 0.

* (1) One uses the pair ι = (h,h) and the second estimate in (4.8). The factor 𝔲\_{n,h} cancels. The sum over h costs ≤ 4Y\_n.
* (2) The letters of h have index 0, so they form a power of y\_h or of z\_h z̄\_h. In the case far–close z\_h z̄\_h = J/𝔲'+ϱỹ is a polynomial, so the square roots in (4.9) do no harm. Every new letter of h carries a factor ϱ\_h. Neutral factors with true pairs |u\_h|² are included.
* (3) The loss is ≤ 2^{1.0102002x − 1.01x'}. Here h may belong to supp κ or to a mirrored pair, and it may be an active mode. This is harmless, because no κ-letter is spent.
* (4) If h is far at n, it is far at n'. Two 𝗄-letters give ϱ\_h, up to r^{q/2}: two letters of h, or one of h and one of h' with |h'| ≥ |h|/r. This uses that log2(u\_{n'}/u\_n) is nondecreasing with slope ≤ q. The mode h' may be −h, or a mode with κ\_{h'} = 0; then fewer κ-letters are spent. If h' is close at n (possibly active), one gets the situation of (3) with the factor r^q.
* In all cases at least |κ|−2 κ-letters keep the gain (8.1).

*e ≠ ∅.* The weights 1/⟨ι\_i⟩ do not change, and 1/(𝔲^- d\_ι) increases. The directions of 𝔖\_n, also the quadruples, are directions of 𝔖\_{n'}, because S\_n ⊂ S\_{n'}. All κ-letters keep the gain.

*The exponents.* |κ| is even, because Σκ\_j = 0, and a weak index has |κ| ≥ 4. So ν ∈ {4, 6}. I re-derived S\_1, S\_2 and (8.2).

* ν = 6. S'−2.02x' is decreasing, since the slopes of S\_E, S\_V are ≤ 1.72. At x' = 0.98x^- one gets min(S\_1,S\_2) ≥ S'(0.979x) − 0.0313x − 3. The surplus over S\_\*(x)+0.05x is (up to constants)
  * S\_E, x ≤ 2m\_0: 0.6m\_0 − 0.085x ≥ 0.43m\_0;
  * S\_E, x ≥ 2m\_0: 1.6526x − 1.45x ≥ 0.2x;
  * S\_V: 0.98m\_0 + 1.535x against max(0.6m\_0+1.15x, 1.45x), so ≥ 0.76m\_0.
* ν = 4. Then n−1 \< n\_2, so x^- \< 2.1m\_0 and x ≤ 2.103m\_0. S'−1.01x' is increasing, and its value at x' = m\_0 is 1.31m\_0 for S\_E and 1.56998m\_0 for S\_V. With 1.98x^- − 1.0102002x ≥ 0.9678x − 2 one gets min(S\_1,S\_2) ≥ 1.31m\_0 + 0.967x − 3. The surplus is ≥ 0.344m\_0 for x ≤ 2m\_0 and ≥ 0.294m\_0 for 2m\_0 ≤ x ≤ 2.103m\_0.
* Conclusion: 0.05 − 0.0006 = 0.0494. The factors (C(q)/δ)^{C(q)}, δ ≥ δ\_{n'}, and 4Y\_n are ≤ 2^{10^{−6}x} by (5.2), and s(0.0494−0.03)x = 0.00194x. Correct.

### Section 8.2

* *Formula for W\_{n+1}.* The difference (R\_n+W\_n+T\_n)∘Φ\_n − (R\_n+W\_n+T\_n) belongs to E\_n, so weak terms are carried along unchanged. An index which is weak at n+1 is weak at every earlier generation at which its support is dynamic: 𝒜\_n increases, and the condition "|κ| ≥ 6 or n \< n\_2" is inherited downwards. So these monomials were never in some R\_{n'} or F\_{n'}, and the formula follows by induction from (6.15).
* *No circularity.* Lemma 8.1 needs (6.1) on B\_{n+1} for all n' ≤ n. This is proved in Section 6.6 without (6.4) for n+1.
* *Room in σ.* σ\_{n'}−4δ\_{n'}−σ\_{n+1} ≥ 28δ\_{n'}, and for V' it is ≥ 32δ\_{n'}.
* *Number of terms.* 𝖯\_0 (Lemma 5.6(b)): 1. E'\_{n'}, n' ≤ n: n+1. V'\_{n'}, 1 ≤ n' ≤ n, with the factor 2 from 2^{−10}: 2n. V'\_{n+1} directly by (6.6), since S\_V ≥ S\_\*+0.18x: 1. Together 3n+3 ≤ 4n+5.
* *From 0.03 to 0.02.* (4n+5)·2^{−0.001m\_{n+1}} ≤ ¼. Correct.
* *New strong terms.* The same bound holds for [W\_n]\_{strong at n+1}, whose monomials are weak at n. This covers the moment when a mode becomes active, and n+1 = n\_2, when all quadruples become strong. See Section 5.2.
* *(8.3).* S\_E(x) − 1.7Δ\_n − S\_\*(x) − 1.4Δ\_n − 0.02x − 0.02Δ\_n = S\_\*(x) − 1.1x − 3.12Δ\_n ≥ 0.3x − 3.12(0.001x+1) ≥ 0.29x. Correct.
* *n = 0.* (6.4) is Lemma 5.6(a): 1.95m\_0 ≥ 1.72m\_0. All boxes of generation 0 are good.

### Proposition 8.2

* *Conditional expectation.* The quasi-norms [[R\_{n,κ}]] belong to B\_n (supremum over v ∈ B\_n). Only the event "κ is resonant" depends on B\_{n+1}. So the conditional expectation can be taken term by term. By (4.4) the sum over κ of [[R\_{n,κ}]] is exactly r\_n.
* *Resonance claim.* Let κ be strong at n, |κ| ≤ K\_{n+1}, without active mode. By definition D(κ) ≠ 0, or [D(κ) = 0, |κ| ≤ 5 and n ≥ n\_2]. In the first case |κ·Ω| ≥ ½. In the second case |κ| = 4, since |κ| is even and |κ| = 2 gives D ≠ 0. So κ is a quadruple (3.17), also with c = d as in 1+49 = 25+25. Its support is in Λ\_n, and Lemma 6.5 gives |κ·Ω(c)| ≥ 2χ\_{n+1}. Correct.
* *Probability.* On the event |κ·Ω^{(n)}(v)| ≤ (5/4)χ\_{n+1} by Lemma 6.4(a). Lemma 7.1 applies, since Σκ\_j = 0 and |κ| ≤ K\_{n+1}. m\_n − (1−μ/8)m\_{n+1} ≤ −Δ\_n + ⅛(1+μ)Δ\_n = −0.874875Δ\_n, and 0.17 − 0.874875 = −0.704875. The constant 64/|b| is absorbed by 2^{0.004875Δ\_n}.
* *Tail.* A monomial with |κ| > K\_{n+1} has degree > K\_{n+1}. Lemma 5.1 loses nothing in σ, and σ\_n−σ\_{n+1} = 32δ\_n. This gives e^{−3.2δ\_nK\_{n+1}} ≤ e^{−3.2m\_{n+1}²}.
* *Induction.* ψ\_n/ψ\_{n+1} ≤ 2^{0.142Δ\_n}, x\_0 ≤ ψ\_0, and x\_{n+1} ≤ 2^{−0.7Δ\_n}x\_n + ψ\_{n+1}, because 𝒢\_n ⊂ 𝒢\_{n−1}. So x\_n ≤ 2ψ\_n.
* *Markov's inequality.* s(0.03+0.02)m\_n = 0.005m\_n. The sum over n ≥ 1 is ≤ 4·2^{−0.005m\_0} ≤ A^{0.004}, because 0.99·0.004 = 0.00396 \< 0.005.
* No separate sum over κ or over l is needed; both are contained in r\_n. Everything is uniform in ϑ and N.

### Lemma 8.3

* The box B\_n(v) is determined by the v\_j with ½a\_j > 2^{−m\_n}. These have j ≤ 2^{m\_n/M} ≤ Y\_n (1/M against 3/q).
* J^{(n''+1)} depends on ϑ only through ϑ\_j, j ∈ Λ\_{n''}, because F\_{n''} does not contain the angles of spectators. So 𝒩(B\_{n'+1}) and r\_n depend only on coordinates with index ≤ Y\_n.
* There are finitely many boxes and finitely many sets 𝒩. On each piece 𝐓\_{n'} the functions F\_{n''}, n'' \< n', are fixed functions of (u;m), and the coefficients of R\_{n'} are Taylor and Fourier coefficients of a fixed function at the point J^{(n')}(v;ϑ), which is continuous in ϑ. r\_{n'} is a supremum of sums of continuous functions, so it is lower semicontinuous. Hence 𝔅\_n is a Borel set up to the boundaries of the boxes.
* The use in Section 10.2 is correct: (eY\_n)^{A^{1/3}}·2·2^{−0.005m\_n} ≤ 2^{−0.0049m\_n}, and 0.0049 > 0.99·0.0015.

## 4. Section 9, line by line

**(9.1), (9.2).** The number of n with m\_n \< 2m\_0 is ≤ 694. S\_\*(x) − 1.032x − 0.008x = max(0.6m\_0+0.06x, 0.36x), so ε = min(2^{−0.36m\_n}, 2^{−0.65m\_0}) is allowed. The loss Υ\_n2^{2gm\_n} = 2^{0.000201m\_n} is covered: 0.36 − 0.000201 > 0.3, and 0.65 − 0.0005 > 0.6 for m\_n ≤ 2m\_0. A^{0.55} ≥ 2^{−0.5445m\_0−2} > 2^{−0.59m\_0}. Correct.

**Lemma 9.1.**

* 𝒪\_{n+1} ⊂ {|I\_h−I\_h^{(n)}| ≤ 0.6𝔲\_{n,h}}, because the polar units do not increase in n (¼+⅛ plus the displacement (6.1)). For spectators |s\_i| ≤ ½p\_{n,i} + 0.006a\_i \< p\_{n,i}. So Φ\_n is defined there.
* Φ\_n(𝒪\_{n+1}) ⊂ 𝒪\_n needs 2^{−n−3} ≥ 4·2^{−0.3m\_n}. True for m\_0 large.
* *Derivatives.* In the normalization |·|\_n I get the same entries as the text.
  * h, l ∈ Λ\_n: ≤ ε'. The minimum min(𝔲\_h,𝔲\_l) is really needed, and (6.16) gives it.
  * h ∈ Λ\_n, l ∈ S\_n: ≤ Y\_nε'l^{−2}, using 𝔲\_l l ≤ Y\_n𝔲\_n^{a−}.
  * h ∈ S\_n, l ∈ Λ\_n: ≤ ε'.
  * h, l ∈ S\_n: ≤ Y\_nε'/(l d\_{hl}).
  * Σ\_l 1/(l d\_{hl}) ≤ C uniformly in h and N, also with the part |h−l|^{−8} and d\_{hh} = 1.
* *Row of α\_n.* For l ∈ Λ\_n there are ≤ Y\_n entries, each ≤ Cε'2^{2gm\_n}. For l ∈ S\_n the sum is ≤ (Cε'/𝔲\_{n,\*})Σ\_{l>Y\_n}a\_l ≤ Cε'. This is uniform in N.
* The factor 2 between J and I, and the derivatives inside the manifold of odd points (sum over l and −l), are treated correctly.
* (b), (c): F\_n does not contain θ\_l, l ∈ S\_n, and all its indices satisfy Σ𝗄\_j = 0. Correct.

**Lemma 9.2.**

* |D(Φ̂\_{n'}∘…∘Φ̂\_{n−1})ξ|\_{n'} ≤ 2|ξ|\_n by the chain |·|\_{n'} ≤ |·|\_{n'+1}. 𝒪\_n is convex in (I,θ).
* The points Φ̂\_n(I^{(n+1)},θ,0) and (I^{(n)},θ,0) have the distance ≤ 3τ\_n, so each step costs 6τ\_n.
* (b) The recursion P\_{n'} = DΦ̂\_{n'}P\_{n'+1} gives 2Στ\_n, and 4Σ\_{n≥ν}τ\_n if the first ν maps do not change ξ (Lemma 9.1(b)).
* (c) 𝗊 = 𝒯\_n(θ^{(n)}(v)), θ^{(n)}(v) → 𝗑^0, and (a), (b) give 𝗊 = 𝒯(𝗑^0). So the given point lies on the torus.
* All estimates are relative to the units 𝔲\_{0,h} ≤ a\_h/100. This gives a bound with a constant independent of j.

**Lemma 9.3.** 𝔲\_{n,h} ≤ 2^{−1.01m\_n}h^{−q} for all h. The bracket is ≤ C(f)2^{−1.31m\_n}/j by Σ\_h h^{−q}/d\_{hj} ≤ C/j. The e\_n-terms are ≤ CY\_n2^{10−1.59998m\_n}/j and ≤ C2^{10−1.59998m\_n+2gm\_n}. The segment between the two points lies in 𝒫\_{Q\_n}(v). (9.3) follows from (6.8) and e\_0'(m) = 2bm+O(m²). Correct.

**Lemma 9.4.** For n ≥ n\_N all modes are active and dynamic. So S\_n = ∅, W\_n = T\_n = 0, V^{(l)} = 0 for l ≥ n, and at odd points H\_n = h\_n+R\_n with r\_n ≤ 2^{−1.37sm\_n}. |X\_{R\_n}|\_n ≤ C2^{−1.37m\_n+2gm\_n}; the last component is ∂\_mR\_n. The transformation is canonical in the extended phase space. The integrated equation for y\_n passes to the limit: X\_{H\_0} is continuous, y\_n converges locally uniformly by Lemmas 9.2 and 9.3 (N is fixed), and the error tends to 0. No Gronwall estimate is needed, because the torus maps themselves converge. n\_N depends on N, but it is used only in this limit. Correct.

**Proposition 9.5.**

* *Symmetry.* 𝖺\_1(θ+φ𝟏) = 𝖺\_1(θ) and 𝒦(θ) = e^{−i𝖺\_1(θ)}Ξ(𝒯(θ);m). Correct, by Lemma 9.2(c) and (2.5).
* *Defect (9.5).* H\_0 is the restriction of the full normal form. So the only defect of w(t) as a solution of the full system is ρ\_n for |n| > N. The component n = 0 of the full vector field vanishes at odd points, because K∘Ξ is 𝖲-invariant. A monomial with the letter (n,−) contains a second letter with mode ≥ |n|/r. r ≥ 4 leaves three letters, so A^{3/2}. The factor r^{2+M/2} comes from two positions and (|n|/r)^{−M/2}. Then |n|^{−M/2} ≤ N^{−M/4}|n|^{−M/4}. Correct.
* *Push-forward by (Ξ, A\_Ξ)* in the weighted sup norm with M' = M/2: correct. I re-derived ε\_n = −(DA\_Ξ(w)ρ)y\_n − ie^{−iθ\_\*}(DΞ(w)ρ)\_n and tested it numerically (Section 8, item 7).
* *Size.* |ε\_n| ≤ C(f,M)A N^{−M/4}⟨n⟩^{−M/4} ≤ N^{−M/8}, also for N = 1.
* *Phase algebra.* With θ^0 = θ+𝖺\_1(θ)𝟏 one has 𝖺\_1(θ^0+tω) = 𝖺\_1(θ+tω̂) and 𝖺\_1(θ^0) = 𝖺\_1(θ). So y(t) = 𝒦(θ+tω̂) with ω̂ = ω+ω\_\*𝟏. For 𝗑 = 𝗑^0−𝖺\_1(𝗑^0)𝟏 one gets 𝒦(𝗑) = Ξ(𝗊;m), the image of the cut-off point. It tends to the given initial value for N → ∞ (10.4).
* (b) g\_j^0 and 𝖺 are ≤ CA^{0.55} with a Lipschitz constant of the same size. ζ\_j/v\_j^{1/2} ≤ C(f,M)A/j. Cauchy's estimate on the complex line through X, X' gives a Lipschitz constant independent of N. All bounds are relative to v\_j^{1/2}, so the constant A^{1/2} does not depend on j. For j > N only ζ\_j remains.
* (c) ε\_j(L) is a combination of Σ\_{n≥ν(L)}τ\_n, L^{−M/4} and j^{M/4}. It depends only on f, M, A, j. Correct.
* (d) is (9.3).

**Lemma 9.6.** The two errors are ≤ ¼χ\_{n+1} each. The first one is estimated as in Lemma 6.4(a); Ω\_\* enters with the factor |Σk\_j| ≤ |k|, which is covered by the assumption 2|k| ≤ K\_{n+1}. The second one is ≤ 4|k|2^{−1.3m\_n}, and (1−μ/8)(1+μ) \< 1.0009 \< 1.3. The case Σk\_j ≠ 0 is included. Correct.

## 5. Second derivation of the most critical steps

### 5.1 Lemma 8.1 by another route

Differences to the text: there is one formula for all types of letters, and the partner of the minimal mode is found inside supp κ by D(κ) = 0, not by conservation of momentum. Put τ = 2·10^{−7}x and w = |j|.

**(A) One formula.** Let b'\_j = max(𝔲\_{n',j},a\_j), b\_j = max(𝔲\_{n,j},a\_j), θ\_j = (b\_j/b'\_j)^{1/2} ≤ 1. By (4.9) a 𝗄-letter of the mode ±j, expanded in the letters of 𝔖\_n, has s-sum ≤ (Cθ\_j)^s e^{sσ}. Indeed θ\_j is 1 for close–close, (𝔲\_{n,j}/𝔲\_{n',j})^{1/2} for far–far, (a\_j/𝔲\_{n',j})^{1/2} for far–close.

**(B) Bound for θ\_j, j ∈ supp κ.** Let β(w) = max(2^{−0.99x^-+τ}w^{−q}, 2^{−1.6x}).

* b\_j ≤ β(w). If j is close at n, then a\_j \< 2^{−0.99x^-} and w^q ≤ 2^τ by (5.4). If j is far at n, then b\_j = u\_n(w).
* b'\_j ≥ 𝔲\_{n',j} ≥ 2^{−2gx'}u\_{n'}(w).

So θ\_j² ≤ 2^{2gx'−Φ(w)} with Φ = log2(u\_{n'}/β). As a function of log2 w, Φ is constant, then has slope q, then is constant. So Φ is nondecreasing with slope ≤ q, and Φ ≥ Φ(1) = 0.99x^- − 1.01x' − τ.

**(C) Loss of the unit, h ∈ supp κ.** If h has the minimal unit, the loss is ≤ 𝔲\_{n',h}/𝔲\_{n,h} ≤ 2^{2gx}u\_{n'}(h)/u\_n(h) ≤ 2^{2gx+Φ(h)+1.01x−0.99x^-+τ}, since β/u\_n ≤ 2^{1.01x−0.99x^-+τ}.

**(D) Compensation.** If |κ\_h| ≥ 2, take two κ-letters of ±h. If |κ\_h| = 1, then D(κ) = 0 gives h' ∈ supp κ, h' ≠ h, with h'^2 ≥ h²/r, so h' ≥ h/r. By monotonicity and slope θ\_hθ\_{h'} ≤ r^{q/2}2^{2gx'−Φ(h)}. The dependence on h cancels in the product with (C).

**(E) The other ν−2 κ-letters** are ≤ C2^{gx'+τ/2−½(0.99x^-−1.01x')\_+} each. So the exponent is at least

S\_1' = S'(x') + ½(ν−2)(0.99x^-−1.01x')\_+ − (1.01x−0.99x^-) − (ν+2)gx − ½ντ.

The last three terms are together ≥ −0.0218x−1.

* ν = 6: S\_1' ≥ S'(0.979x) − 0.0218x − 3 (the text has −0.0313x).
* ν = 4: S\_1' ≥ 1.31m\_0 + 0.967x − 3.

**(F) h ∈ supp 𝗄, κ\_h = 0 (mirrored pair).** Then 𝗄\_{−h} = −𝗄\_h ≠ 0. The letters of h and of −h are not κ-letters and give θ\_h². If h is far at n, nothing is lost. If h is close at n (possibly active), the loss is ≤ 2^{1.0102002x−1.01x'}, but all ν κ-letters remain. The resulting exponent S\_2 is ≥ S\_1' − 0.0004x.

**(G)** If h ∉ supp 𝗄, or h ∉ Λ\_{n'}, or e ≠ ∅, nothing is lost (as in the text).

**(H) Norms.** Taking s-th powers, summing over h, and absorbing r^{C(q)} in e^{sδr} costs (C(q)/δ)^{C(q)}4Y\_n.

*Exact values* (rational arithmetic) of the minimum of (exponent − S\_\*(x) − 0.05x)/x over all admissible x', x: for ν = 4: 0.1399 (S\_E), 0.2636 (S\_V); for ν = 6: 0.2119 (S\_E), 0.0943 (S\_V). So Lemma 8.1 holds with room. For large x four letters would not suffice in this argument; six do. ∎

### 5.2 The generation n\_2, a second look

At n+1 = n\_2 all quadruples without active mode leave W and enter R. Here 2.1m\_0 ≤ x \< 2.103m\_0. In units of m\_0 the exponents S (size 2^{−sS}) are:

| | x = 2.1 | x = 2.103 |
|---|---|---|
| quadruple terms from 𝖯\_0: 0.99+1.98x^-−1.0102002x | 3.0224 | 3.0253 |
| quadruple terms from old E', V' (S\_1', S\_2 with ν = 4) | 3.3407 | 3.3436 |
| needed in Section 8.2: S\_\*+0.03x | 3.0030 | 3.0073 |
| needed for (6.4) and (8.3): S\_\*+0.02x | 2.9820 | 2.9863 |
| a box is good if the exponent is at least S\_\*−0.03x | 2.8770 | 2.8811 |

* The worst terms are those of 𝖯\_0 with one pair of a low mode, e.g. |q\_1|²q\_aq\_b q̄\_c q̄\_d. This is what one expects: A·(2^{−0.99x^-})² divided by a unit 2^{−1.01x}.
* So the total size of the new strong terms is ≤ (4n+5)·2^{−s(S\_\*+0.03x)}. This is smaller than the threshold of a good box by the factor (4n+5)·2^{−0.006x} ≤ 2^{−0.0125m\_0}. No box becomes bad because of n\_2. **So the answer to question (b) in Section 7 is yes.**
* *The window for n\_2.* The bound S\_\*+0.03x for the terms of 𝖯\_0 holds up to x = 2.142m\_0 (2.1166m\_0 with the reserve and the rounding of the text). Below the threshold of a good box they stay up to 2.46m\_0. On the other side Lemma 6.5 needs the actions of the four modes, which are ≲ 2^{−0.99m\_n}, to be much smaller than A²κ·z, i.e. m\_n above about 2.01m\_0. So 2.1m\_0 lies in a non-empty window of about [2.01m\_0, 2.12m\_0]. The window is narrow, but all inequalities are strict with margins proportional to m\_0, and one step has the relative length 10^{−3}.
* *Afterwards* a quadruple without active mode is never resonant (Lemma 6.5) and is removed at the next step. A quadruple with an active mode is removed unless it is resonant, and this is controlled by the probability (Lemma 7.1). So quadruples do not accumulate.

## 6. Remarks on wording (optional)

1. *Lemma 8.3.* "continuous functions of ϑ" deserves one more sentence. Suggestion: "On 𝐓\_{n'} the functions F\_{n''}, n'' \< n', are fixed; the coefficients are Taylor and Fourier coefficients of a fixed holomorphic function at the point J^{(n')}(v), which is a continuous function of ϑ by induction."
2. *Lemma 9.1.* "∂\_m costs the factor 1/𝔲\_{n,\*}": add "by Cauchy's estimate at the centre m = 𝗆(v) of the disc". No radius is lost, because m is fixed afterwards.
3. *Lemma 9.4.* "H\_0∘Ψ\_n = H\_n": add "for all m near 𝗆(v)". It is used for the component ∂\_mH, and it is true by construction.
4. *Section 9.3, first display after (9.5).* The formula is stated for all n ∈ ℤ, also n = 0. Add: "for n = 0 both sides vanish, because K∘Ξ is invariant under 𝖲".
5. *Section 5.5 or the beginning of 9.3.* It would help the reader to say that it is essential to restrict the *normal form* and not the equation. In a Galerkin system the coefficients for modes near N have no expansion in 1/h, the odd terms do not cancel, and the lower bound of Lemma 6.5 is false. Example (f(y) = y, standing wave of the mode 1, leading order): for the quadruple 7²+51² = 21²+47² the divisor is −0.268·I\_1²κ·z in the full equation, but +0.0009·I\_1²κ·z in the Galerkin system with 51 or 52 modes. See Section 8, item 6.

## 7. Answers to six groups of questions

**(a)** Lemma 8.1 is correct for quadruples and for |κ| ≥ 6, including neutral factors and mirrored pairs. All powers of the scale were re-derived by hand, by a second route (Section 5.1), by linear programming over all combinations of types, and on random monomials.

**(b)** The first estimate in (6.4) is proved without circularity. The new strong terms are ≤ ¼·2^{−s(S\_\*+0.02m)} when a mode becomes active, and also at n\_2. See Section 5.2.

**(c)** The estimate uses the conditional expectation of r\_{n+1} given B\_n, Lemma 7.1 and Markov's inequality. The parameters are the v\_j, which are independent and uniform for every fixed ϑ. The sum over κ and over l is inside r\_n. The sum over n is geometric. The passage to the true law of the data is Lemma 10.1.

**(d)** Domains, order of composition, convergence, frequencies, and the limit n → ∞ for fixed N are correct. The given point lies on the torus. The actions are controlled relative to v\_j with a constant independent of j. No Gronwall estimate is used or needed.

**(e)** The tori lie in the space of odd functions and have N angles θ\_1,…,θ\_N, not 2N. By (2.4) the maps are canonical in (I\_j,θ\_j), I\_j = |q\_j|², and 𝖲-invariance keeps the odd points invariant. The frequencies are ω\_j = ∂\_{I\_j}h with respect to the folded actions. This is consistent with the circle: θ\_j and θ\_{−j} = θ\_j+π move with the same velocity ∂\_{I\_j}h.

**(f)** All constants that Section 10 uses are independent of N, v, ϑ: the bounds of Prop. 8.2, Lemma 9.2, Prop. 9.5(a)–(d) with ε\_j(L), and Lemma 9.6. The only quantity depending on N is n\_N. It is used only for the limit n → ∞ with fixed N.

**General points.** The order of the choices is q, M, then C\_0(f), C(q), C\_1(f,M), 1/|b|, then m\_0 ≥ m\_\*(f,M). (5.2) is used a bounded number of times. No constant is used before it is chosen, and no assumption is used without being stated. I found no sentence in Sections 8 and 9 that is stronger than its proof.

**Does the argument prove too much?** I found no contradiction.

* *f(y) = by* is integrable, and the claims agree with this. For example the exact coefficient of |q\_1|²q\_3q\_{11}q̄\_7q̄\_9 in the normal form is 0 for the cubic equation, as integrability demands, and −6 for f(y) = y+2y².
* *Typical data.* Consider the resonant term I\_1q\_aq\_bq̄\_cq̄\_d of a quadruple (3.17). The relative change of the actions is of the order A(ab/(cd))^{M/2} if the divisor is dominated by the action of the mode a, and at most of the order A^{1−4/M} if it is dominated by A²κ·z. Here ab \< cd. Both agree with (1.5).
* *Exceptional data.* The linear part −(b/2)κ·I of the divisor and the part −(b²/4)I\_1²κ·z have opposite signs if bκ·I \< 0, and then they can cancel, but only if a\_a is not much smaller than A²κ·z. By (6.11) such a mode a is active for all n ≥ n\_2. Then Lemma 7.1 excludes these data by probability, and the theorem claims nothing for them.

**Statements outside my part.** To judge their use I re-read Sections 4 to 7 and 10 completely, and (2.4), Lemma 2.2, Lemmas 3.10–3.12 and (3.16)–(3.20). I found no error there. In particular:

* *The coefficient in (3.19), (3.20)*, on which the treatment of the quadruples rests, was derived in two other ways. (i) Second order perturbation theory in the sine basis at the standing wave of the mode l: the coefficient of I\_l² in the frequency of the mode j is −(b²/8)G\_l(j²), G\_l(j²) = 1/(j−l)²+1/(j+l)² (exact identity, checked for l ≤ 11, 2l \< j \< 200). (ii) High frequency averaging: with V = 2b|u|², B = bu² the coefficient of j^{−2} is ¼(⟨V²⟩−⟨V⟩²) − ½⟨|B|²⟩ = −(b²/4)Σ\_lI\_l². Both agree with the text.
* *Section 11, "Two checks"*, gives −0.1268 and −0.1275 for the quadruple 2²+11² = 5²+10² at I\_1 = 0.01, f(y) = ±y. My own program gives −0.12684 and −0.12746.

This reading was made for my purposes and does not replace the other audits.

## 8. Computations (illustrations and exact checks; not part of a proof)

The programs and their outputs are in `checks/nls-interval-dirichlet-audit-5`.

1. `exponents_L.py`: the exponent inequalities used in 5.6(b), 6.5, 8 and 9 in exact rational arithmetic. All hold.
2. `second_derivation_check_L.py`: the inequalities of Section 5.1 and the window of Section 5.2, exact.
3. `lp_lemma81_L.py`: maximum of the exponent in Lemma 8.1 over all combinations of types of letters at n' and n, with the partner by momentum, also with mirrored pairs and active partners. Let 2^E be the size of a coefficient divided by its weight. Worst value of (E+S\_\*(x))/x: −0.1910 for ν = 4, −0.1455 for ν = 6. Needed: ≤ −0.03. `lp_lemma56b_L.py`: the same for Lemma 5.6(b); for |κ| = 4 the margin at x = 2.1021m\_0 is 0.0185m\_0 (text: 0.01m\_0).
4. `random_lemma81_L.py`: 960 000 random explicit monomials with the exact expansions (4.9). Worst values of the same quantity: −0.197 (ν = 4) and −0.168 (ν ≥ 6).
5. `quadruple_divisor.py`, `quadruple_large.py`: spectrum of the linearization at the exact standing wave of the mode 1. For five quadruples and b = ±1 the values of κ·ω/I\_1², extrapolated to I\_1 = 0, agree with −(b²/8)Σκ\_jG\_1(j²) up to 2·10^{−6} (f(y) = ±y). With an additional term cy² in f there is for a = 2 the further contribution −(3/4)c·I\_1² (computed by hand; −1.4998 for c = 2 in the program); it comes from the mirrored pair of the mode 2 and is the term (2) in the proof of Lemma 6.5, which is negligible for large a. For 2472 quadruples with a ≥ 20 and I\_1 up to 0.5 the ratio κ·ω/κ·z is constant up to 4 per cent for each f. So there is no trace of odd powers of 1/j.
6. `galerkin_remark.py`, `truncation_effect.py` (for Remark 5 in Section 6): for 2480 quadruples with 2 \< a, b ≤ 120 the leading divisor divided by I\_1²κ·z lies in [−0.380, −0.250] for the full equation. In the Galerkin system with N = b it is positive for 1927 of them, and for 89 its absolute value is below 1/25.
7. `test_phase_L.py`: the formulas of Prop. 9.5(a) for six complex modes, three angles, 𝖲-invariant generating functions depending on m. Residual 2·10^{−9} after subtraction of ε\_n (2·10^{−4} without it). Controls: residual 0.10 if 𝖺\_1 is omitted, 0.53 with ω instead of ω̂.
8. `dirichlet_sim.cpp`: random data as in Theorem 1, but with M = 4 and 8, f(y) = y+2y², Galerkin system with 12 modes, times up to 10/A². For A = 0.01, 0.005, 0.0025 (36 runs) the largest relative change of an action is ≤ 20.3A. This is consistent with (1.5), but the system is truncated, M is far from 10^{15}, and the time is finite.
9. `strang_quad.cpp`, `reduced_quadruple.py`, `compare_strang.py`: the new mechanism in the full equation (24 modes, symplectic scheme, time 920/A², f(y) = y+2y²). |q\_1|² = A, the actions of the modes 3, 11, 7, 9 are between ½rA² and rA², all other modes are 0. Four runs for each line; the last column is the mean or the range of the four runs.

| A | r | largest relative change of the actions 7, 9, 11: simulation | resonant normal form | mean velocity of the resonant angle / A² |
|---|---|---|---|---|
| 0.05 | 0.1 | 1.18 | 0.76 | about 0 in three runs, −0.107 in one |
| 0.05 | 0.03 | 0.71 | 0.56 | −0.042 to −0.089 |
| 0.05 | 0.01 | 0.186 | 0.171 | −0.073 |
| 0.05 | 0.003 | 0.058 | 0.050 | −0.074 |
| 0.025 | 0.1 | 1.04 | 0.61 | about 0 in three runs, −0.071 in one |
| 0.025 | 0.03 | 0.60 | 0.48 | −0.026 to −0.061 |
| 0.025 | 0.01 | 0.135 | 0.128 | −0.051 |
| 0.025 | 0.003 | 0.040 | 0.037 | −0.051 |

   The exact linearization gives −0.0741 (A = 0.05), −0.0516 (A = 0.025) and −0.0325 for A → 0. So for small actions the exchange is proportional to r, and the divisor is given by the action of the low mode, as Lemma 6.5 says. For larger actions (r ≥ 0.1) the angle can be trapped; the theorem claims nothing for such data. (The mode 3 is not listed, because it has in addition the forced part of order A^{3/2} from the mode 1.)

   *A surprise that is explained.* My first simulation of this kind used a Galerkin system with N = 12 and r ≥ 0.1. I had expected the exchange to decrease with r, and it did not. There are two reasons. The coefficient −6 is large, so the exchange saturates for r ≥ 0.03, also in the full equation (see the table). And the truncation changes the divisor: the coupling of the mode 11 to the mode 13 is missing, and for A → 0 the divisor is −0.0108A² instead of −0.0325A². The second point led to Remark 5 in Section 6. It is not a problem of the text, which never uses a Galerkin system.

## 9. Not checked

Sections 2 and 3.1–3.6 line by line, the bibliographic statements of Section 12, and the comments in Sections 1.2 and 11 except for the numbers quoted above. The size of A\_0(f,M) was not computed; I checked only that it does not depend on N, n, v, ϑ.
