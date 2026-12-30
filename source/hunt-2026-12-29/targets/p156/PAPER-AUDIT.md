*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, about the paper `papers/p156-skew-shift-integrated-density-of-states.tex` in the version before the corrections (35 pages). The agent had no part in writing the paper. Its corrections F1 to F3 and its small remarks are taken into account in the published version (36 pages), so the line numbers below belong to the older file. The programs are in `checks/paper-audit`. No human has checked the paper or this report. sha256 of the original report: 72cdf2a3cb26475b8343f2251dbdd44a21bdaa4eef9c4e7e5316ab88ec53b2f9.*

# Audit of "The integrated density of states of the skew-shift Schrödinger operator at large coupling"

Object: `p156-skew-shift-integrated-density-of-states.tex`, sha256 `cb56ad72b4ff926dc0f4947a8b4d5aa671efb2af81416f241a53846a4805e849` (the expected value), and its PDF (35 pages, sha256 `1f489e8aacf3d461275e90c54c3b162f6e173e27121e47c0d6537ce577493e2e`).
Date: 30 December 2026. "Line" means line of the .tex. Numbers of statements and formulas are those of the PDF. The audit was made by an AI agent; no human has checked it.

## 1. Verdict

**The paper as a whole: VALID WITH MINOR FIXES.**

- Every numbered statement is **VALID** (table in Section 3).
- I read the proof line by line several times and derived every estimate again. I found no gap, no constant that is used before it is chosen, and no dependence on the scale where it is not allowed.
- The fixes concern Section 1.4 only. Two sentences there say too much about the earlier literature (F1, F2), and a third one should be attributed more carefully (F3). No theorem and no proof changes.
- I found no earlier or simultaneous result with an exponent larger than 1/3 for this model.

## 2. Findings

### F1 (minor, credit). Line 179, last sentence, Section 1.4

Text: "For the skew-shift and other polynomial orbits the best earlier bounds that we know are those of Liu, Powell and Wang [LPW24, Theorems 3.1 and 4.1]."

This is false for the skew-shift on T², which is the case of the paper:

- LPW24 (arXiv:2411.00176v1), Theorems 3.1 and 4.1 with b = m = 2 give N^{1−1/(4τ)+ε} with τ > 1, so never better than N^{3/4+ε}. LPW24 treats Diophantine ω and compares itself with earlier bounds in this setting only (pp. 4–5). It cites BGS01 only for localization (p. 3).
- Bourgain, Goldstein and Schlag have N^{2/3+ε} for almost every ω. This is formula (3.53) of BGS01, quoted in Liu22, p. 2100, formula (147). (BGS01 is not open; I read only the quotation.)
- The sentence also contradicts line 177 of the paper, which states δ₀ = ½, that is, the bound N^{1/2+ε}, for the model of the paper. (For this bound see F3.)

The sentence goes back to finding F4 of the second audit of the earlier note. It is not used in any proof.

Corrected text:

```latex
For the skew-shift on $\T^2$ and semialgebraic sets of small measure Bourgain, Goldstein and Schlag have the bound $N^{\frac23+\ve}$ for almost every $\omega$ (formula (3.53) of \cite{BGS01}, quoted in \cite[p.~2100, (147)]{Liu22}). For general polynomial orbits and Diophantine frequencies the best earlier bounds that we know are those of Liu, Powell and Wang \cite[Theorems~3.1 and~4.1]{LPW24}; for the skew-shift on $\T^2$ they give at best $N^{\frac34+\ve}$.
```

### F2 (minor, credit). Line 182, first sentence, and line 177, last sentence, Section 1.4

Texts: "As far as we know, the bound N^ε for the number of bad blocks on every orbit is new" and "We use the scheme in the range where the number of bad blocks is at most N^{ε′} with a small ε′."

The first sentence is meant for the skew-shift, but it does not say so, and without this restriction it is false. The second one should say that the scheme was used in this range before. Liu22, Section 3B (p. 2075), treats operators on Z^d with an analytic potential v(x+n·ω), x ∈ T:

- The bad phases form at most e^{(log N₁)^C} very short intervals, so every orbit of length N₃ meets them at most e^{(log N₁)^C} ≤ N₃^ε times (proof of Theorem 3.15, p. 2100, formula (145)).
- This gives a large deviation estimate with the exponent σ−ε (Theorem 3.15) and, for the integrated density of states, the modulus of continuity exp(−(log 1/|E₁−E₂|)^{1−ε}) with a threshold λ₀ that depends on ε, the Diophantine constants, v and the hopping term (Theorem 3.16).

So Theorem 1 of the paper has a counterpart of exactly the same form for another model, obtained by the same scheme, and it should be cited. In the arXiv version (2007.00578v1) these are Theorems 3.11 and 3.12 and formula (143). The earlier note and its two audits do not mention them either.

The novelty of Theorem 1 is not affected. For the skew-shift the bad points fill a thin neighbourhood of a curve in T², and Liu's argument for the count does not apply.

Corrected text. In line 177, after the last sentence, add:

```latex
In this range the scheme was used before for shifts with a one-dimensional phase. For operators on $\Z^{\mathfrak d}$ with a quasi-periodic analytic potential on $\T$ the set of bad phases consists of few very short intervals, so every orbit of length $N$ meets it at most $N^\ve$ times, and Liu \cite[Theorems~3.15 and~3.16, and (145)]{Liu22} obtains a large deviation estimate and the modulus of continuity $\exp(-(\log\frac1h)^{1-\ve})$ with a threshold for $\lambda$ that depends on $\ve$. For the skew-shift the bad points lie near a curve in $\T^2$, and this way of counting is not available.
```

In line 182 write "the bound $N^\ve$ for the number of bad blocks on every orbit of the skew-shift is new". In the bibliography entry (line 1601) add the numbers of the arXiv version: Theorems 3.15, 3.16 and 3.24 are Theorems 3.11, 3.12 and 3.18 there, and (145), (147) are (143), (145).

### F3 (very minor for the paper; an open doubt about a source). Line 177, Section 1.4

Text: "For the model of this paper this dimension is 1 and δ₀ = ½, and this gives the exponent ¼."

This reads as if the bound N^{1/2+ε} for the number of bad blocks were a known fact for this model. In Liu22 it is not stated as a result; it is a step in the proof of Theorem 3.24 (p. 2100), and I could not verify this step:

- By (15) of Liu22 one has to count the visits of the orbit to the set X_{N₁} of bad phases. This is a subset of T^b, and it depends on all coordinates.
- The proof is three sentences long. For the count it refers to Lemma 8.5 (p. 2097), a discrepancy bound for the last coordinate of the orbit. It does not say how this controls the visits to a set that is not determined by the last coordinate.
- For b = 2 this matters. The bad points lie near a curve on which the last coordinate (x in the notation of the paper) is in general not constant: by (8.8) of the paper it varies with y through the term λ^{−2}R_χ(ζ,Y).
- Covering by balls (Lemma 8.3 and Theorem 8.8 of Liu22) gives N^{3/4+ε} for b = 2, and BGS01 has N^{2/3+ε} for almost every ω. The formula δ₀² then gives 1/16 and 1/9 instead of ¼.

I do not claim that Liu's theorem is false; I only did not find the missing argument. The arXiv version has the same three sentences. The paper quotes the theorem correctly and uses it in no proof. If the step cannot be repaired, only the comparison with earlier work changes: the exponent ¼, and with it the remark about ⅓, would be without proof. The result of the paper stands in any case.

Corrected text:

```latex
In Liu's proof for the model of this paper \cite[Theorem~3.24]{Liu22} this dimension is $1$ and $\delta_0=\frac12$, and this gives the exponent $\frac14$.
```

The sentence goes back to finding F1 of the second audit of the earlier note, which took δ = ½ from the exponent ¼ and does not mention this step.

### Trivial remarks (no effect on the verdict)

- T1. Line 143, Theorem 2: "λ₀ and N₀, which depend on v, ω, ε only". They also depend on the pair (c_ω, A) chosen in (1.3), because D(N) in part (ii) contains A. Add: "The constants c_ω, A of (1.3) are regarded as fixed together with ω."
- T2. Lines 881–882, (8.1): the condition c₀ ≤ 1/(16M) follows from 5Mc₀ ≤ ¼.
- T3. Line 179: Lemma 3.3 of BGS02 holds for frequency vectors outside a set of small measure. Add "for most frequency vectors".
- T4. Line 173: for 𝔡 = 1 Hölder continuity was known before (Goldstein and Schlag and others; see CSZ26, Section 1.2.2). One could say so.
- T5. LPW24 has appeared: J. Funct. Anal. 290 (2026), no. 9, 111378, doi:10.1016/j.jfa.2026.111378.
- T6. Line 78, abstract: "generated using Grok Bot using Grok Build" has "using" twice.

## 3. Verdict for every statement, and what its constants depend on

"Large" thresholds that depend on ω depend on it through c_ω and A only, except where Lemma 8.1 enters.

| Statement | Line | Verdict | Constants depend on |
|---|---|---|---|
| Theorem 1 | 121 | VALID | λ₀: v, ω, ε. C: v, ω, ε, λ |
| Theorem 2 | 142 | VALID (see T1) | λ₀, N₀: v, ω with c_ω and A, ε |
| Lemma 2.1 | 247 | VALID | none, all hypotheses explicit |
| Lemma 2.2 | 261 | VALID | none |
| Lemma 2.3 | 313 | VALID | none; Θ is explicit in λ, C_v, μ₀, g |
| Lemma 2.4 | 349 | VALID | none; C_v is explicit |
| Lemma 3.1 | 365 | VALID | none; needs λ^θ ≥ 100 |
| Lemma 3.2 | 401 | VALID | ϱ₀, C″: only r₀, c′, C′ |
| Definition 4.1 | 448 | VALID (consistent) | – |
| Lemma 4.2 | 461 | VALID | N, λ large: v |
| Definition 4.3 | 493 | VALID (consistent) | – |
| Remark 4.4 | 505 | VALID | λ large: d and the curve |
| Proposition A | 511, proof 609 | VALID | c₃ = 1/(256M²A): v, A. N, λ large: v, ω, ε |
| Proposition B | 515, proof 703 | VALID | N, λ large: v, A, ε |
| Proposition C | 519, proof 719 | VALID | q, λ large: v, A, ε |
| Proposition D | 523, proof 819 | VALID | q_D: v, ω, ε. λ_D: v, ω, ε and q_max |
| Proposition E | 527, proof 1048 | VALID | N, λ large: v, ω, ε (through c_ω, A, c₃, d₁) |
| Lemma 5.1 | 535 | VALID | ρ₁, M, C_R: v only |
| Lemma 5.2 | 553 | VALID | λ large: v, c_ω, A, c₀ |
| Lemma 5.3 | 572 | VALID | b large: v, ε. λ large: v, ω, ε, c₀ |
| Lemma 6.1 | 645 | VALID | N, λ large: v, A, ε |
| Lemma 6.2 | 695 | VALID | N, λ large: v, A, ε |
| Lemma 8.1 | 841 | VALID | ρ₂, r₀, c′: v, ω, d (by compactness, not effective) |
| Lemma 9.1 | 1053 | VALID | C(r₁): r₁ only |
| Lemma 9.2 | 1106 | VALID | C(n₀): n₀ only |
| Lemma 9.3 | 1191 | VALID | N large: v, ω, ε |
| Proposition F | 1361 | VALID | N₀, λ₀: v, ω, ε |
| Remark 10.1 | 1395 | VALID | λ₀, N₀: v, ε, c_ω, A and the compact set 𝒦 |
| Lemma 10.2 | 1422 | VALID | λ₀, N₀ of Proposition F; the bound is explicit |
| Proposition G | 1468 | VALID | – |
| Proposition 11.1 | 1516 | VALID | – |
| Counterexample after 11.1 | 1533 | VALID | – |
| Example (11.4) | 1539 | VALID | – |
| Remark 11.2 | 1545 | VALID | – |
| Section 1.4 (not numbered) | 160 | VALID WITH MINOR FIXES (F1, F2, F3) | – |

## 4. What I derived again

Parts that are new against the note are marked "(new)".

### 4.1 Sections 1 and 2

- Line 117: the sign of the second order correction is right. If E = λμ is the eigenvalue near λv(x_k), then λμ = λv(x_k) − λ^{−1}R + …. I confirmed this in 80-digit arithmetic (Section 8).
- Line 130: the form with ε(λ) → 0 is equivalent to Theorem 1; take ε = 1/n and increasing thresholds.
- Lemma 2.1: the central interval has the distances ⌊D/2⌋ and ⌈D/2⌉−1 to its ends, both at least D/4 for D ≥ 4. Since |Λ| ≥ D it leaves Λ on one side only, and the shift removes the boundary pair on this side. Then 2·2λ^{−D/16} ≤ ½. No self-adjointness is used; this matters in Section 7, where the points are complex.
- Lemma 2.2, path count (new): the segments of the walk and the segment from the last point m_* to n cover the segment from m to n. The crossings of one component U of V⁺ stay in U and its two neighbours, an interval of length |U|+1. V⁺ has at most n_V components, and |m_*−n| ≤ D+|V⁺|. So |m−n| ≤ L_f + 2|V⁺| + n_V + D. The free length between two crossings is at least ℓ−D, hence (n_c−1)(ℓ−D) ≤ L_f, also for n_c = 0. The cases V = ∅ and "the walk does not stop" are treated correctly.
- Lemma 2.3, block factorization (new): I multiplied the three factors out. (c) is S^{−1} = 1_V G_Λ 1_V. (d) uses (1+2g)² ≤ 9g² and ‖adj S‖ ≤ |V|Θ^{|V|−1}. The case φ = 0 corresponds to ‖G_Λ‖ = ∞.
- Lemma 2.4: Neumann series; nothing to add.

### 4.2 Sections 3 and 4

- Lemma 3.1 (new): Jensen's formula between the radii ρ′ = ρλ^{−θ/2} and ρ gives ν ≤ 4η/θ. Harnack at radius ρ′/10 gives the factor 2·1.1/0.9 = 2.44… < 3. 2ρ′ ≤ ρ holds since λ^{θ/2} ≥ 10. Zeros on the circle of radius ρ′ do no harm, and the last display excludes ν = 0. All exponents are in base λ, so no factor log λ is lost.
- Lemma 3.2 (new): the choice of the points t_i works, because the part of 𝒵 to the left of the next candidate has measure at most (i+1)|𝒵|/(r₀+1) < |𝒵|. The factor 2 in 2C′ϱ comes from the real and the imaginary part. |𝒵| ≤ 2ϱ ≤ 1 is used for |𝒵|^{−r} ≤ |𝒵|^{−r₀}. Both explicit constants are right.
- Lemma 4.2: the resolvents change by at most 2λ^{−2N} < ¼λ^{−N}. Part (b) is used in (9.4) with s = ¼ and, with v and ṽ interchanged, with s = ½. Both are allowed.
- Remark 4.4 (new): the space has the dimension (d+1)(d+2)/2, and one condition less gives the order (d²+3d)/2. The condition q^{8/3} < (d²+3d)/2 is what is needed. The remark is right, and it explains why Proposition D needs q ≥ q_D.

### 4.3 Section 5

- Lemma 5.1: compactness and Hurwitz's theorem, twice. The multiplicity satisfies m ≤ M because x_* lies in the smaller strip.
- Lemma 5.2: Σp_j = Σp_jk_j = 0, Σp_jk_j² = −2p₀, so Σp_jx_{k_j} = −p₀ω with 1 ≤ p₀ ≤ k₀³. Then c_ωk₀^{−3A} ≤ 2k₀ϱ, and 3A+1 ≤ 4A gives the contradiction.
- Lemma 5.3(c), second claim (new): it uses only ‖G_{Λ′}(z)‖₂ ≥ ⅛λ^{b^β}, part (a) and Lemma 2.3(d) with g = 1. Whether z is bad plays no role. The claim is needed in this form, because after the choice of Λ′ in Section 8.3 only this lower bound is known.
- Proposition A: a bad block contains a resonant site in [0,2N]; there are at most 2M such sites, each in at most D blocks. For the large deviation part, 2M² discs of radius ≈ λ^{−4c₀} do not cover a disc of radius λ^{−3c₀}. This gives x₁ with |φ(x₁,y)| ≥ 1, and Lemma 3.1 with θ = c₀/2 gives the estimate with β, hence with σ < β.

### 4.4 Section 6

- Lemma 6.1(a): V has at most 2|𝒥|+1 ≤ 3N^{ε′} pieces of length at most D, and every component of Λ′∖V has length at least D.
- Lemma 6.1(b), first claim: the loss in the decay rate is γ_D−γ_N−8/D−504N^{−ε′} ≥ ⅛D^{−1/2}, which needs D ≥ 6400. The last step of condition (i) needs ½+log 4 = 1.886 ≤ 2. Both hold.
- Lemma 6.1(b), second claim (new): as in Lemma 5.3(c), only the lower bound for ‖G_{Λ′}(z)‖₂ is used. It is needed in Section 7, Steps 1 and 3.
- Lemma 6.2: D(D₁(N)) ≤ D(N)−1, so ρ_{D₁} ≥ λ^{−5D−1}, and Nλ^{−10D} ≤ λ^{−9D}.
- Proposition B: η = 6N^{ε′}DD₁ ≤ N^{2ε′}/40, so (η′−2η)/(4η) ≥ 5N^{σ+ε′}−½ ≥ 2N^σ. Here β−2ε′ = σ+ε′ is used.

### 4.5 Section 7, the extension lemma

- Step 2: the circles that meet the exceptional discs have radii in a set of measure at most 2λ^{−9D}, less than the length λ^{−5D−1}/16 of the interval for r_x. By (7.2) the number ν of zeros does not depend on y. Jensen gives ν ≤ (2D+D₁)|V| ≤ q^{1/4}, because b^{ε′} ≤ 2^{1/40}q^{0.15}.
- Step 3: |x−ξ_i(y)| ≤ λ^{−b^β/(4ν)} ≤ λ^{−q⁴}, because b^β ≥ q^{5.4}. The lower bound for φ divided by the Blaschke product is the minimum principle for a function without zeros.
- Step 4: Lemma 3.1 with θ = 1, η = q²/20, η′ = q³/2 covers ℰ₁ by q²/5 discs of radius λ^{−5q/2+1/2}. This contradicts |ℰ₁| ≥ b^{−2}λ^{−q}. A second derivation is in Section 7.
- Step 5: from |𝒬(y)| ≤ λ^{−q²/20} and ν ≤ q^{1/4} one factor is at most λ^{−q^{3/2}} if q^{1/4} ≥ 20. At (ξ_i(y),y) the energy is an eigenvalue of H_{Λ′}, so by Lemma 2.1 a block of length b′ in Λ′ is bad.
- Step 6: in the shifted coordinates x′−x₀′ = (x−x₀)+k(y−y₀). The set ℰ′ has measure at least λ^{−6D₁} = λ^{−q′}, and λ^{−q^{3/2}} beats both the factor (1+b)^d and λ^{−q′³}. The new datum satisfies (D1)–(D3) with q′ in place of q and with the same d.

### 4.6 Section 8, the base lemma

- **Second order correction.** Lemma 2.3(a) with V = {k} gives λ(v(X)−μ) = Σχ_±G(k±1,k±1), and the Neumann series gives (8.6) with the error O(λ^{−2+3c₂}). Replacing X by ζ costs O(λ^{2c₂−1/M}). Both errors are O(λ^{−1/(2M)}) because c₂ ≤ 1/(8M).
- **Critical energies** (v′(ζ) = 0) are covered, because one never divides by v′(ζ); the Taylor polynomial 𝒯 of degree 3M is used, with the remainder λ^{2−(3M+1)/M} ≤ λ^{−1}. **End sites** are covered by χ = (1,0), (0,1). **Several resonant sites** are excluded for y outside the set 𝒳, whose measure is at most Cb²λ^{−20Mc₀} ≤ ½|I₀|.
- **Why ω ∉ F_v is needed.** If R(x_*,·) ≡ c for a real x_*, then with a₀₁ = 1, a₀₀ = −c, and all other a_{ij} = 0, one has Ξ = W^{d₃−1}(W_χ−cW) ≡ 0 for χ = (1,1), and Lemma 8.1 fails. For χ = (1,0), (0,1) the function R_χ is never constant, since f_+(ζ,0) = 0 and f_−(ζ,ω) = 0. So the assumption enters only in part (1) of the proof of Lemma 8.1, for χ = (1,1).
- **Lemma 8.1.** (2) "R_χ(ζ,·) is constant" is equivalent to the closed relation W_χ(Y)W(Y′) = W_χ(Y′)W(Y), because W(ζ,·) is never identically zero. (3) uses the period 1 in Y: a polynomial in Y+m with infinitely many zeros m vanishes, so R_χ takes finitely many values. (4) is compactness; the parameter set is compact, because Ξ is 1-periodic in ζ and Y₀.
- **Elimination.** The quotient space has the dimension d̂(2d₄+3−d̂)/2 ≤ d₃²+d < (d₃+1)². At the points of ℰ₂ the right side of (8.11) is at most Cλ^{2d₃+1−η₁} = Cλ^{−2}. The passage from 𝒯 to R_χ costs λ^{c₂d₃−1/(2M)} ≤ λ^{−1/(4M)}.
- **Contradiction.** |ℰ₂| ≥ λ^{−8Mc₀} ≥ λ^{−1/(8Mr₀)} against |ℰ₂| ≤ Cλ^{−1/(4Mr₀)}.

### 4.7 Section 9, the counting

- Lemma 9.1: there are at most C𝒟² intervals J, 𝒟 functions on each, C(r₁)𝒟² intervals J′ for each function, and a logarithmic number of intervals I′. I checked the recursion for 𝒰_r and its degree. **Last paragraph (new):** let t ∉ I_exc and |w| ≤ w₀ with P(t,w) = 0. Then w = ξ(t) for a branch on J, and t is not a dividing point. The zeros of ξ∓w₀ are dividing points (or ξ is constant ±w₀), so |ξ| ≤ w₀ on the whole interval J′ of t. So J′ was kept, and t lies in one of its intervals I′. The argument is complete.
- Lemma 9.2: right. In a nonzero term the rows without remainder contain different monomials, and each remainder has the exponent n₀, which is larger than the degree of any of the first n₀ monomials.
- Section 9.2: the polynomials P_i have degree at most CD⁴log λ, their product at most 𝒟. The bad set on a line t = const has measure less than δ, so P(t_j,·) has a zero within δ of w_j.
- Lemma 9.3: {|h| ≤ δ₁} has at most one component more than h∓δ₁ have zeros. If more than 𝒟³ times occurred, one component would contain two different t_j, so it would have length at least 2ℓ₀, and one gets a q-datum with |ℰ| = N^{−2A−2}λ^{−q^{1/3}} ≥ λ^{−q}. This uses (2A+2)log N ≤ q/2, which is the reason for A₁ = 2A+4.
- Section 9.3: Σ|α|_* = 4·binom(d₁+3,4) ≤ 0.19d₁⁴ and w₂(n₁) ≥ 0.06d₁^{9/2}. With d₁^{1/2} ≥ 6/κ this gives κw₂(n₁) ≥ 0.36d₁⁴, so the determinant is an integer of modulus less than 1.
- Section 9.4: the detour with ±2δ₃ gives exact real solutions u_j of a polynomial equation. P_± ≢ 0 by Gauss's lemma. **No pairs (new):** then all t_j, j ∈ 𝒥₄, lie in I_exc, so |𝒥₄| ≤ C𝒟^{15}, and (9.16) holds with 𝒥₅ = ∅. **(9.17) (new):** |𝒥₅| ≤ 2N^κ|𝒥₆| and |𝒥₆| ≤ 𝒟³ by Lemma 9.3; for 𝒥₅ = ∅ it is trivial.
- Section 9.5: n₂ ≥ binom(d₁+2,2), so (κ/2)(n₂−1) ≥ 9d₁ > 2d₁. **Coprimality over Q and over R (new):** Π and Π₂ have a common factor if and only if ΠU₁ = Π₂U₂ has a solution with U₂ ≠ 0 and deg U₂ < deg Π. If U₂ = 0, then U₁ = 0, so this means that a linear system with rational coefficients has a nontrivial kernel. That does not depend on the field. The step is right. Π^* has positive degree in u because 𝒥₄ ≠ ∅. Finally deg Q₂ ≤ 4d₁² = d, which explains the choice of d.
- Bookkeeping: |𝒥| ≤ N^{3κ}𝒟^{31} ≤ N^{4κ} = N^{ε′/2}.

### 4.8 Section 11

- **Proposition G with the explicit matrix (new).** The matrix 𝕄(w₁,w₂,w₃) sends w₁, w₂, w₃ to 0, 1, ∞. Its determinant is (w₂−w₃)(w₂−w₁)(w₁−w₃) ≠ 0, so adj 𝕄(w′)·𝕄(w) is a nonzero multiple of the identity for w′ = w, and the division by the first entry is allowed near τ = 0. The derivative at τ = 0 is a polynomial of degree at most 2 in w. The equation v′ = ℒ̇(v) and a critical point of v force v to be constant. The other steps are right too: c_*f_+−1 has no zeros; ℳ′(v(x_*)) = −1, so ℳ ≠ id; 𝒢 is closed because three values determine a Möbius transformation. For the cosine ς ∈ {0,½}, and F_v = {0}.
- **Proposition 11.1 (new).** A real non-constant trigonometric polynomial has positive and negative powers of e^{2πix}, so it takes every complex value, and c_* ≠ 0 is impossible. The rest is integration over T.
- **Counterexample (new).** R(0,Y) = 1 for v = 2s/(2+s), s = sin(2πx). The mean of maximum and minimum is −2/3, and ∫v = 2−4/√3 ≈ −0.309.
- **Example (11.4) (new).** v is odd, v((1−ω)/2) = 0, so ω−1 ≡ ω belongs to F_v.
- **Remark 11.2 (new).** Right, and it claims nothing for ω ∈ F_v.

## 5. The induction over the scales

**Order of the constants.** Everything is a function of v, ω (with c_ω, A) and ε, chosen in this order:

1. ε′, β, σ, A₁, κ, d₁, d.
2. ρ₁, M, C_R (Lemma 5.1) and c₃ (Proposition A).
3. d₃, d₄, then ρ₂, r₀, c′ (Lemma 8.1), then c₀ and c₂ in (8.1), then η₁, η₂, then q_D. The constants of Lemma 8.1 depend on d but not on c₀, so (8.1) is not circular.
4. N₀ (the lower bounds in Propositions A, B, E), then q_* (Proposition C, D₁(b(q_*)) ≥ N₀, Φ(q_*) ≥ q_D), then λ_D(q_*), then λ₀.

No constant is used before it is chosen.

**Dependence on the scale.** Only one threshold depends on a scale: λ_D(q_max) in Proposition D. It is used with q_max = q_*, which is fixed before λ₀. All other "large" are uniform in the scale, in z and in μ. In Section 8 the exception is stated.

**One step of the induction.** Let N > λ^{c₃} and assume Cnt and LDT on [N₀,N).

- The chain q₀ = q(N), q_{i+1} = Φ(q_i) decreases strictly and has integer values from q₁ on, so it reaches a value in [q_D,q_*). There Proposition D applies.
- Going back, Proposition C is applied with q = q_i. It needs Cnt(b(q_i)) and LDT(D₁(b(q_i))), and N₀ ≤ D₁(b(q_i)) ≤ b(q_i) ≤ D(N) < N. So only smaller scales are used.
- Proposition E gives Cnt(N) from LDT(D(N)) and NA(q(N)). After that Proposition B gives LDT(N) from Cnt(N) and LDT(D₁(N)).
- The remark λ₀^{c₃} ≥ N₀ in line 1374 is right: for N = ⌊λ₀^{c₃}⌋+1 the integer D(N) is less than N and at least N₀.

**No accumulation of losses.** The number of steps in the chain grows with N. This does no harm: NA(q) is one statement with fixed d and fixed exponents (q^{1/3}, q, q³), and Proposition C gives NA(q) from NA(Φ(q)) exactly, with no constant that gets worse from step to step.

**Remark 10.1 (new).** ω enters through c_ω, A and through ρ₂, r₀, c′ only; c₃ depends on A and v. With (ζ,ω) ∈ {|Im ζ| ≤ ρ_v}/Z × 𝒦 in part (2) of the proof of Lemma 8.1 and 𝒦 as an additional factor in part (4), the constants are uniform. The remark is right.

## 6. From the large deviation estimate to the modulus of continuity (Section 10.2)

- **Equidistribution.** x_{j+k}−x_j = ky+jkω+k(k−1)ω/2, so the inner sums are geometric with the ratio e^{2πiakω}, and the bound (4δ+o(1))L²+L/δ is right.
- **Existence of the integrated density of states (new).** Moments converge for every z; all measures live on a fixed compact interval; so 𝔫_{L,z} converges weakly to a measure that does not depend on z. Lemma 10.2 with N → ∞ shows that this measure has no atoms. So the limit (1.2) exists for every E and every z. There is no circle, because the proof of Lemma 10.2 uses the weak limit only.
- **Lemma 10.2.** E ∈ [E₁,E₂] with |E| ≤ λμ₀ exists because λ ≥ 2. The energy moves by at most λ^{−4N}, the resolvents by at most λ^{−N}. A site is l′ for at most two m, so the sum over m ∉ 𝒥 is at most 16λ^{−N/8} ≤ ½. The set 𝒥 does not depend on ψ. The bound |𝒥| ≤ 2N+#{bad j} is generous. The bad set is closed, so (10.4) applies.
- **Choice of N.** N is maximal with 2h ≤ λ^{−4N}; then N ≥ log(1/h)/(16 log λ), since h ≤ ¼. This gives 2exp(−c_λ(log 1/h)^σ) with c_λ = ½(16 log λ)^{−σ}log λ, and σ = 1−7ε′ > 1−ε gives Theorem 1. The case ε > ½ and the case of large h are trivial.
- **Theorem 2.** (i) is (10.2); (ii) is Cnt(N), with 2A₁ = 4A+8.

## 7. Second derivation of the two most critical steps

I consider these two steps critical. The first one is the step in which the information "small on an extremely short set" is carried to a much longer interval; the whole chain of scales rests on it. The second one is the only place where something is really shown not to be algebraic, and the only place where F_v enters.

### 7.1 Extension of smallness: (7.5) in Section 7, and the Claim in Section 8.3

**Lemma (two constants).** Let 𝒬 be holomorphic in B(y₀,r) with |𝒬| ≤ M₀. Let L ≥ 1, let K ⊂ [y₀−r/(4L), y₀+r/(4L)] be compact with |K| > 0, and let |𝒬| ≤ m < M₀ on K. Then

|𝒬(y)| ≤ M₀ (m/M₀)^{log L / log(8r/|K|)} for all complex y with |y−y₀| ≤ r/(4L).

*Proof.* Let y₀ = 0, let τ be the equilibrium measure of K, and G(y) = ∫ log |(r²−ys)/(r(y−s))| dτ(s).

- G ≥ 0 in the disc and G → 0 for |y| → r. By Frostman's theorem and cap K ≥ |K|/4, G ≤ log(2r/cap K) ≤ A := log(8r/|K|).
- G is harmonic in B(0,r)∖K. So u = log|𝒬| − log M₀ + A^{−1}log(M₀/m)·G is subharmonic there. Its upper limits are at most 0 at |y| = r and at K. By the maximum principle u ≤ 0.
- For |y|, |s| ≤ r/(4L) we have |r²−ys|/(r|y−s|) ≥ 2L(1−1/(16L²)) ≥ L, so G ≥ log L outside K. This is the claim there. On K it is trivial, because A ≥ log(16L) ≥ log L. ∎

*Section 7.* Take r = r_y = λ^{−5D₁}, L = λ, M₀ = (d+1)^{2ν}, m = λ^{−q³/2}, K = ℰ₁. By (7.1) ℰ₁ lies in the required interval. |K| ≥ b^{−2}λ^{−q} and 8b²r_y ≤ 1 give A ≤ q log λ. So the exponent is at least 1/q, and for |y−y₀| ≤ r_y/(4λ)

log|𝒬(y)| ≤ 2ν log(d+1) − (q²/2) log λ ≤ −(q²/4) log λ.

This is stronger than (7.5), which has q²/20.

*Section 8.3.* Take r = r_y = b^{−1}λ^{−5Mc₀}, L = λ^{c₀}, M₀ = λ, m = λ^{−q³/2}, K = ℰ₁. If 8b ≤ λ^{5Mc₀}, then A ≤ q log λ, the exponent is at least c₀/q, and |𝒬(y)| ≤ λ^{1−c₀q²/2} ≤ λ^{−η₂} as soon as c₀q_D² ≥ 2(η₂+1). This is the Claim, with a condition on q_D of the same kind.

So both extension steps hold without the covering lemma. The first audit of the earlier note contains the same idea for Section 7; I had this derivation before I read that report.

### 7.2 The base lemma: the second order relation, and the contradiction

**(a) The relation (8.6) by continued fractions.** Let y ∈ I₀∖𝒳, let x and k be as in (8.5), and a_l = λ(v(x_l)−μ). Then |a_l| ≥ λ^{1−c₂} > 2 for l ≠ k. Let ψ ≠ 0 with (H_{Λ′}−E)ψ = 0, that is, a_lψ(l)+ψ(l−1)+ψ(l+1) = 0 on Λ′, with ψ = 0 outside Λ′.

- ψ(k) ≠ 0. Otherwise |ψ| has its maximum at some l ≠ k, and |a_l||ψ(l)| ≤ 2|ψ(l)|, a contradiction. Let ψ(k) = 1.
- To the right of k, starting from the right end of Λ′, one gets ψ(l) = −m_lψ(l−1) with m_l = 1/(a_l−m_{l+1}), where m = 0 beyond the end, and |m_l| ≤ 2/|a_l| by induction. The left side is the same.
- The equation at k is a_k = m_{k+1}+m_{k−1}, and m_{k±1} = 1/a_{k±1}+O(λ^{−3+3c₂}).

Multiplication by λ gives (8.6), with the same sign and the same error, and with χ_± = 0 if k±1 ∉ Λ′.

**(b) The contradiction from (8.12) without Lemma 3.2 and without a finite order of vanishing.** Let ρ₂ ≤ ρ_v/2 and r_* = min(ρ_v/2,½). Then Ξ is holomorphic in |Ẏ| < r_* and bounded by some C_*(v,d). By part (3) of Lemma 8.1 and by compactness

c_* := min over all χ, 𝐚, ζ, Y₀ of max_{|Ẏ| ≤ r_*/2} |Ξ| > 0,

and c_* depends on v, ω, d only. Let K = ℰ₂−y₀ ⊂ [−r_y,r_y]. By (8.9) |K| ≥ λ^{−8Mc₀}, and by (8.12) |Ξ| ≤ Cλ^{−1/(4M)} on K. I use the function G of 7.1 for the disc |Ẏ| < r_*. For large λ

A = log(8r_*/|K|) ≤ 9Mc₀ log λ, and G ≥ ½ for |Ẏ| ≤ r_*/2,

because there |r_*²−Ẏs|/(r_*|Ẏ−s|) ≥ 2−o(1). Hence

max_{|Ẏ| ≤ r_*/2} |Ξ| ≤ C_* exp(−1/(72M²c₀)+o(1)) ≤ C_* exp(−1/(90M²c₀)).

If c₀ is so small that 90M²c₀ log(2C_*/c_*) ≤ 1, then the right side is less than c_*, a contradiction. This condition replaces the last one in (8.1). The order of the constants is the same, because C_* and c_* do not depend on c₀.

## 8. Numerical tests

Numerical evidence is not proof. Scripts are in `checks/paper-audit`. No test contradicted a statement.

| Script | What was tested | Result |
|---|---|---|
| `test_linear.py` | Lemma 2.3 (a)–(d); Lemma 2.2 on 4056 random instances; Lemma 3.1 at 90000 points; Lemma 3.2 on 24000 instances | no violation |
| `test_base.py` | (8.6)–(8.8) with exact roots of det(H_{Λ′}−E), 80 digits, v = cos 2πx + 0.3 sin 4πx, interior site and both end sites, and a critical energy | λ²(v(X)−v(ζ)) → R_χ with error O(λ^{−2}), and O(λ^{−1}) at the critical energy; sign confirmed |
| `test_algebra.py` | Σ\|α\|_*, w₂(n₁) ≥ 0.06d₁^{9/2}, dimension of the quotient space, recursion for 𝒰_r, Möbius matrix, counterexample, example (11.4) | all confirmed |
| `test_twoconst_det.py` | the two-constants lemma of 7.1 on 4000 random polynomials and sets; exponents of Lemma 9.2 | no violation; exponents 3, 10, 28 (one variable) and 2, 8, 20 (two variables), equal to w_ι(n₀) |
| `test_branches_weyl.py` | (9.2) with the constants of its proof on 285 branches of 60 random polynomials; the inequality before (10.4) on 300 random orbits | no violation |
| `test_parameters.py` | the inequalities between the exponents of N, q, λ and 𝒟 in Sections 4–10, in exact integer and rational arithmetic, for sample values of M, d, r₀, κ (11543 checks) | no failure; with deliberately wrong parameters the script reports failures |

## 9. Literature

### 9.1 Statements of the paper against the sources

| Statement in the paper | Source read | Result |
|---|---|---|
| Two zbMATH reviews (lines 87–90) | Zbl 1031.82023, Zbl 0994.82044 (zbMATH Open API) | right |
| Tao, exponent 1/30, and the quotation "we do not think it is still true" | EJDE 2019, no. 81, Theorem 1.1 and p. 2 | right |
| Tao, exponent not specified | arXiv:1712.07900v2 (1 May 2018), Theorem 2(C) | right |
| Liu, 1/4−ε, and 1/3 by a remark | Anal. PDE 15 (2022), 2061–2108, Theorem 3.25 and Remark 3.26 (p. 2077) | quoted correctly; λ₀(v) is chosen before ε; one step of the proof not verified, F3 |
| 1/24 in BGS01; Liu 1/18−ε; Liu 1/16−ε on Z² | same, p. 2076, Corollaries 3.23 and 3.29 | right |
| Exponent δ₀² divided by a dimension; the step to the integrated density of states | same, Theorems 2.7 and 2.10 | right; for δ₀ = ½ see F3 |
| Lemma 4.4, Lemma 3.3 and p. 43 of BGS02 | Acta Math. 188 (2002), 41–86, open copy | right, see T3 |
| LPW24, Theorems 3.1 and 4.1 | arXiv:2411.00176v1 (31 October 2024) | theorems right; the comparison is wrong, F1 |
| N^ε "new" | Liu22, Theorems 3.15, 3.16, (145) | too general, F2 |
| Wang, Peng and Piao | arXiv:2606.23316, v1 (22 June 2026) and v2 (4 October 2026) | right |
| Cao, Shi and Zhang | arXiv:2603.07180v2 (13 April 2026), Theorem 1.7 | right, see T4 |
| Jian, Shi and Yan | arXiv:2612.36474v1 (22 December 2026), Lemma 2.3 and Proposition 2.4 | right |
| Bloom and Lichtman; Marmon; Pila and Wilkie; Pila 2005 | arXiv:2312.12890v3 (27 July 2025); arXiv:0905.4443v2, Lemma 2.1; MIMS EPrint 2007.198, Section 6; Ann. Inst. Fourier 55 (2005) | right |

The published version of Liu22 is open in the NSF Public Access Repository (record 10405488). All numbers from it in the paper, and the translation into arXiv numbers in line 1601, are right.

Not open to me: BGS01, Sch01, Bou00, BP89, Pil04. The paper marks all five as cited through other sources. This is honest.

Except for F1, F2 and F3 the credit is fair, and no sentence is stronger than the theorem behind it. In particular the paper says clearly that its threshold depends on ω and ε, that it does not contain Liu's theorem, and that Hölder continuity is not proved.

### 9.2 Earlier or simultaneous results

I searched arXiv (all papers with "skew-shift", and combinations of integrated density of states, modulus of continuity, sublinear bound, Bombieri–Pila, determinant method, Schrödinger, localization), Crossref for 2020–2026, Hexagon and the web, up to 30 December 2026. For the skew-shift with an analytic potential on T I found no exponent larger than the 1/3 of Liu's Remark 3.26.

"Jitomirskaya and coauthors 2026": the paper cites no such work; [JSY26] is Jian, Shi and Yan. The nine arXiv papers of 2026 with Jitomirskaya as an author that I found do not treat the skew-shift.

## 10. Comparison with the earlier note and its two audits

I read `RESULT.md`, `AUDIT-1.md` and `AUDIT-2.md` in the repository only after I had my own verdict.

- The proof is the same. Sections 0–6 of the note correspond to Sections 1–7 of the paper, Sections 7–11 to Sections 8–11.
- All remarks R1–R7 of the first audit and all findings F1–F8 of the second audit have been carried out in the paper.
- There is no contradiction between their results and mine on the mathematics. New here are F1 and F3, which correct sentences proposed in the second audit, and F2, which both audits missed.
- The paragraph "Provenance" (line 1550) describes the two audits correctly: the division of the sections, "no mathematical error", the origin of Proposition 11.1 and of Remark 10.1 for the cosine, and the family of functions that contains the first example after Proposition 11.1.

## 11. Limits of this audit

- I did not check the proofs of the theorems that the paper quotes from the literature. The proof in the paper does not use them.
- For the five papers that are not open I could compare only with quotations and reviews.
- The scales in the proof are far beyond any computation (d₁ ≥ 3.6·10⁶), so the numerical tests concern single lemmas and formulas only.
- I did not compile the .tex; I checked that all references and citations in it are defined and that the PDF has no undefined reference.
