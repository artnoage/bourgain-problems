*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version of `SECOND-PROOF.md`, Sections 0 to 5; the other sections were given to another auditor. Its corrections F1 to F3 are carried out in `SECOND-PROOF.md`, F4 and F5 on the sheet of P382. The programs are in `checks/second-proof-audit-1`. sha256 of the original report: 1f2b2ce62baf4b7c850a76c73405733d3a36a09bfa93b80c1b867f509dadb687.*

# Audit of the second proof of P382, Sections 0 to 5

Date: 31 December 2026. The auditor is an AI agent.

Object: `SECOND-PROOF.md`, 102322 bytes, sha256 `f5ab5ad119a08d308a5f4f0fb98deca3703d20502f90db751f4a40ed4f6ff421` (checked; the copy in the public repository has the same hash). Sheet: `problem.tex` of P382, sha256 `034a75d7362a99327c15100eb1a1ac7dbe17280992a7dce9717499554c80a0ca`.

I did not read any report on this text. I opened the first paper only at the end, for its three theorems, its section headings and its remarks on the constants.

## 1. Result

**Sections 0 to 5 as a whole: VALID WITH MINOR FIXES.** I found no error and no gap. The only fix in my part is one classical fact (0 \< δ \< 1) that is used but is neither proved nor listed among the quoted facts.

The new idea of the text is Lemma 4.3: a spectral gap that no choice of phases can destroy. It is correct. My own second derivation (Section 5 below) gives the same constant.

I also read Sections 6 to 10 and 12, which belong to the other auditor, and checked their computations. I found no gap there either.

The proof covers the question on the sheet completely: Haar form, every q prime to q\_0, odd functions included, C = 3. Nothing in this audit speaks against the label of the problem. The sheet's sentence about the second proof is too general in one respect: this text does not prove Theorem 2.15 of Oh and Winter itself (finding F4).

## 2. Verdicts

| Item | Verdict |
|---|---|
| Theorem in 0.1, conventions 0.4, coordinates and measures 0.5, formulas (0.2)–(0.8) | VALID |
| Quoted results (Q1)–(Q6) and their use | VALID WITH MINOR FIXES (F1) |
| Lemma 1.1 | VALID WITH MINOR FIXES (F1: uses δ \< 1) |
| Reduction 1.2 | VALID |
| Lemma 2.1 | VALID |
| Lemma 2.2 | VALID |
| Lemma 2.3 | VALID |
| 3.1 (sign cocycle, formula (3.1)) | VALID |
| Lemma 3.1 | VALID |
| Lemma 3.2 | VALID |
| Lemma 3.3 | VALID |
| Lemma 4.1 and the decomposition (4.1) | VALID |
| Lemma 4.2 | VALID |
| Lemma 4.3 | VALID |
| Lemma 4.4 and the choice (4.3) of q\_0, K, η\_0 | VALID |
| Proposition 5.1 | VALID |
| **Sections 0–5 as a whole** | **VALID WITH MINOR FIXES** |

## 3. Quoted theorems

* **(Q1), Bourgain–Varjú, Theorem 1.** Read in arXiv:1006.3365v1. The quotation is word for word. The graph convention (x, y joined iff y ∈ Sx) and the expansion constant c(𝒢) = min |∂X|/|X| over |X| ≤ |V|/2 are also as quoted. Hypotheses: S ⊂ SL\_d(ℤ) finite and symmetric, generating a Zariski dense subgroup. The modulus q runs through all integers, with no square-free condition. In the text S = {v′v⁻¹ : v, v′ ∈ 𝒱\_{a,j}}, conjugated back into SL\_2(ℤ). This set is finite and symmetric, and it is Zariski dense by Lemma 4.4. It contains e, which is harmless: a loop belongs to no ∂X. Only finitely many sets S occur, one for each pair of letters, so one constant and one q\_0 suffice. I found no erratum in the Crossref record (Invent. Math. 188 (2012), 151–173).
* **(Q2), discrete Cheeger inequality.** Hoory–Linial–Wigderson, Theorem 2.4, read in an archived copy of the authors' PDF: h(G) ≤ √(2d(d−λ\_2)). This is (Q2).
* **Oh–Winter.** Read in arXiv:1410.4401v3 (Sections 1, 2 and 5). The matrix coefficient ∫ψ\_1(ga\_t)ψ\_2(g)dg for real functions, the four measures (Sections 2 and 5.2), and the normalisation of the BMS mass to #SL\_2(q) (start of Section 5) agree with 0.5. In particular BR has the invariant (Lebesgue) measure at u⁺ and the Patterson–Sullivan measure at u⁻, and it is paired with ψ\_1.
* **(Q3)–(Q6)** are standard and are used within their hypotheses, except for F1.
* **Section 13 (commentary).** I compared the remark on the preprint of Bourgain, Kontorovich and Magee with the sources. Version 1 of arXiv:1507.07993 does claim ratios ≤ exp(cγ^{−L+1}). The final version (arXiv:1601.03705v3, Lemma 40, Theorem 41, Proposition 42) claims only a bounded ratio, with free blocks of two letters. The remark is accurate, and so is the one on Sarkar's paper.

## 4. What I re-derived

**0.5.** All formulas, including the Jacobian dy ds = 2(cd)⁻² dc dd and the factors 2/π², 2/π, 2/π in (0.8). The main term does not change if the density is rescaled, and both terms on the left of (0.1) scale in the same way if all four measures are multiplied by κ.

**Lemma 1.1.** I checked the topological argument step by step.
* Each half of the product neighbourhood lies in one translate of Y.
* The two copies of an arc go to different lifts.
* The half planes O\_j are disjoint, and so are the closed arcs I\_j, end points included.
* No side is paired with itself, because the action is free.
* The g\_j generate, by the coset argument.
* For (c), n ≥ 2 is needed so that the last letter survives, and this is respected.

**Section 2.** The contraction factor θ needs only that g\_i I\_j is a proper subinterval of I\_i. This holds because I\_i contains at least three disjoint intervals g\_i I\_l. In Lemma 2.3 both bounds for μ([x−ϱ, x+ϱ]) follow with constants that depend only on Γ.

**Section 3.** The order of the factors in (3.1), U\_w(x)⁻¹ = U\_{g\_i}(x)⁻¹ U\_{w′}(g\_i x)⁻¹ for w = w′g\_i, is right. All estimates are free of dim V. In Lemma 3.3 the common masses m\_u = c\_5|c\_u|^{−2δ} have sum at least c\_6 by Lemma 2.2, and the contraction in the norm osc + η′Lip follows.

**Lemma 4.2.** The graph on G\_q after removal of the loops is k-regular with Adj = Σ λ(s), and 2⟨(k−Adj)f, f⟩ = Σ‖λ(s)f−f‖². Every representation of G\_q without invariant vectors embeds, irreducible piece by irreducible piece, in ℓ²(G\_q) ⊖ ℂ1. So κ\_0(S) = c\_S/|S| is right for all of them at once.

**Lemma 4.4.** Every power y\_l^{±k} is a reduced word with first letter l. This needs m, m′ ∉ {l̄} and m ≠ m′, and both hold. For r = 2 there are still at least two admissible letters m and three admissible letters l.

**Proposition 5.1.**
* The order of choices is b\_0, then E\_1, N\_1, a\_0. The constants K and η\_0 are fixed earlier and depend on none of these.
* K bounds the ratio of the coefficients for every u. Indeed J\_u(vx) varies by at most (R\_0/d\_0)², J\_v(x) by at most e^{4C\_1}, h\_0 by at most H\_+, and σ ≤ 2.
* With ε = E\_1δ\_{N\_1}, the bracket (1−η\_0)e^ε + εe^ε is ≤ 1−η\_0/2 by the choice of N\_1.
* The derivative bounds give ¾E\_1 ≤ (1−η\_0/4)E\_1.

## 5. The critical step: a second derivation of Lemma 4.3

Let ρ be irreducible on V with D = dim V ≥ 2, and put p\_v = |κ(v)|/Σ|κ|. For X ∈ End(V) let A(X) = Σ\_v p\_v ρ(v)⁻¹Xρ(v). Let ξ, η be unit vectors with projections P\_ξ, P\_η onto their lines. By Cauchy–Schwarz

|⟨Σκ(v)ρ(v)⁻¹ξ, η⟩|² ≤ (Σ|κ|)² Σ\_v p\_v |⟨ρ(v)⁻¹ξ, η⟩|² = (Σ|κ|)² tr(A(P\_ξ)P\_η).

The phases of κ have disappeared. Write P\_ξ = 1/D + X and P\_η = 1/D + Y with X, Y of trace zero. Then ‖X‖² = ‖Y‖² = 1−1/D in the Hilbert–Schmidt norm. A fixes the scalars and preserves the space W of trace-zero matrices. So

tr(A(P\_ξ)P\_η) ≤ 1/D + (1−1/D)‖A|\_W‖.

For X ∈ W we have ‖A(X)‖² = ‖X‖² − ½Σ p\_v p\_{v′} ‖ρ(s)Xρ(s)⁻¹ − X‖², where s = v′v⁻¹. By Schur's lemma W has no invariant vector, so by Lemma 4.2 one pair (v, v′) has norm at least κ\_0‖X‖. For this pair p\_v p\_{v′} ≥ 1/(K|𝒱|)². Hence ‖A|\_W‖ ≤ 1 − κ\_0²/(2K²|𝒱|²). As 1−1/D ≥ ½, we get

‖Σκ(v)ρ(v)⁻¹‖² ≤ (Σ|κ|)² (1 − κ\_0²/(4K²|𝒱|²)).

So the norm is at most (1 − κ\_0²/(8K²|𝒱|²)) Σ|κ|. This is η\_𝒱, the same constant as in the text.

This shows where the hypotheses enter. For D = 1 the bound is empty, as it must be: phases can cancel a character. Dimension at least 2 comes from G\_q being perfect, which is where (q,6) = 1 is used. For a reducible ρ one must first pass to the irreducible blocks, since otherwise W has invariant vectors; the text does this.

## 6. Delicate points

* **Uniformity in q.** q enters Sections 1–5 only through the condition (q,q\_0) = 1. κ\_0 and q\_0 come from (Q1) for finitely many sets S. All other constants come from the coding and from μ.
* **Levels q′ \< q, new and old vectors, high prime powers.** No separation of levels is needed. Lemma 4.2 for the modulus q covers every irreducible representation of G\_q, whatever its level, with one constant. High prime powers are covered because (Q1) holds for all integers q.
* **The element −e and odd functions.** Γ = F×{±e}. On V\_1 the element −e acts by −1, and the sum over Γ becomes a sum over F with the sign sgn(c\_w x + d\_w). In Section 5 this sign is one more phase.
* **Phases.** They are arbitrary unit scalars and cannot destroy the gap (Section 5 above).
* **Separation of word and matrix.** In Σ\_v κ(v)ρ(v)⁻¹[ρ(u)⁻¹H(y\_u)] the vector in brackets does not depend on v. The error H(uvx) − H(y\_u) is controlled by the contraction of u. The two free letters are those next to x, so ρ(v)⁻¹ is the outermost factor. This is the right order.
* **L² flattening and its number of steps.** The text does not use it. The gap is gained in every block of N\_1 letters, and there is no condition n ≥ C log q.

## 7. Interface with Sections 6 to 12

My part uses nothing from later sections except the number b\_0, a free parameter in Proposition 5.1, and Lemma 7.3 in a remark on normalisation. Later sections use Lemmas 2.1–2.3, 3.2 and 3.3 with 0 \< σ ≤ 2, and Proposition 5.1 with the b\_0 of Section 6, which is chosen without Section 5. So there is no circle. Section 10 applies case (T) of Corollary 6.4 to V\_0 with ϑ = 0 and to V\_1 with ϑ = 1. Both are sums of non-trivial irreducible representations, as required.

In Sections 6–10 and 12 I recomputed, among other things:
* the constants in Lemma 6.2 (6.4ω \< 8ω; ratio at most e^{0.24}) and in Lemma 6.3;
* the residue in Proposition 7.2 and the mass κ\_∗ in Lemma 7.3;
* (8.2), (9.6)–(9.8), (10.4), (10.5) and the main term (10.7);
* the BMS computation in Section 12.

I found no gap. The formal verdict on these sections is for the other auditor.

## 8. Comparison with the sheet and with the first proof

| Part of the answer on the sheet | Second proof |
|---|---|
| Asymptotic formula (Haar form), every q ≥ 1 prime to q\_0, all t ≥ 0, constant depending only on Γ and the compact set, odd functions included | Yes: the Theorem in 0.1, same quantifiers, with C = 3. Stated for real functions; complex ones follow by bilinearity (F3). |
| BMS measure (Oh–Winter, Theorem 1.5) | Yes: Proposition 12.1. The constant is stated to depend on Q, while Theorem 1.5 and the first paper have a constant depending only on Γ. One sentence removes the difference (F2). |
| Decay of the congruence transfer operators (Oh–Winter, Theorem 2.15) | **No, only an analogue.** Corollary 6.4 is about the operators of the Schottky coding on the boundary, in other norms, not about the operators of the Markov coding of the flow. |

So "a second complete proof with C = 3" is right for the question itself, but not for the whole paragraph above it (F4). The sheet also says that explicit values of C are not covered, although it reports C = 3 for the second proof (F5).

**Independence.** The common input of both proofs is Bourgain–Varjú, Theorem 1, together with standard Patterson–Sullivan theory. The rest is different. The first paper uses a Markov coding of the flow, decoupling, new functions with a lower bound for the dimension of new representations, and a passage from the BMS form to the Haar form. The second proof uses a boundary coding, Lemma 4.3 and dim ≥ 2, and it computes with Haar measure directly.

**Unpublished results.** None are used, and no result of this collection is used.

## 9. Findings and corrections

Each old text occurs exactly once in its file (tested).

**F1 (minor; 0.2 and Lemma 1.1).** The text says "Everything else is proved here", but 0 \< δ \< 1 is only asserted in the setting. The bound δ \< 1 is needed in Lemma 1.1 to show that X has a boundary. Elsewhere δ ≤ 1 would do.

Old text:
```
with compact quotient.
```
New text:
```
with compact quotient; moreover 0 < δ ≤ 1, and δ < 1 if Γ̄\\ℍ<sup>2</sup> has infinite area. (This is the case for our Γ: a subgroup of finite index in SL<sub>2</sub>(ℤ) contains a matrix (1,n; 0,1) with n ≥ 1, which is not hyperbolic; so Γ has infinite index in SL<sub>2</sub>(ℤ).)
```
The same remark also gives the boundary in Lemma 1.1 without δ. If Γ̄\ℍ² were compact, Γ would have finite index in SL\_2(ℤ) and would contain a parabolic element, against (Q3).

**F2 (minor; Proposition 12.1).** The constant depends on Q, which is weaker than Theorem 1.5 of Oh and Winter.

Old text:
```
*Proof.* Sections 1–8, 9.1, 9.2 and Lemma 9.2 are unchanged
```
New text:
```
Here C<sub>Q</sub> can be replaced by a constant that depends only on Γ, as in [OW, Theorem 1.5]: m<sub>q</sub><sup>BMS</sup> is carried by the preimage of the set of all Γg with g<sup>+</sup>, g<sup>−</sup> ∈ Λ, which is compact and a<sub>t</sub>-invariant. So the left side does not change if ψ<sub>1</sub> and ψ<sub>2</sub> are multiplied by a fixed function in C<sub>c</sub><sup>∞</sup>(Γ\\G) that equals 1 on this set, and the C<sup>1</sup> norms grow at most by a constant factor.

*Proof.* Sections 1–8, 9.1, 9.2 and Lemma 9.2 are unchanged
```

**F3 (cosmetic; 0.1).** The Theorem is stated for real functions; the sheet does not say "real".

Old text:
```
this is the statement to be proved, with C = 3.
```
New text:
```
this is the statement to be proved, with C = 3. (For complex-valued functions the same holds with 4C<sub>Q</sub> instead of C<sub>Q</sub>, because the left side is bilinear before the absolute value is taken.)
```

**F4 (minor, but it should be corrected; the sheet).**

Old text:
```
found a second complete proof with \(C=3\)
```
New text:
```
found a second complete proof of the asymptotic formula, with \(C=3\), and of exponential mixing for the Bowen--Margulis--Sullivan measure; in place of Theorem~2.15 of Oh and Winter it proves the analogous bound for the transfer operators of a Schottky coding
```

**F5 (cosmetic; the sheet).**

Old text:
```
explicit values of \(\eta\) and \(C\)
```
New text:
```
explicit values of \(\eta\) and \(q_0\) (the first proof gives no value of \(C\) either; the second one gives \(C=3\))
```

## 10. Numerical tests (floating point; they prove nothing)

All tests use the example of Section 15. I wrote my own programs, and I also ran the author's `ps.py` and `gap.py`.

* **Lemma 4.3 with phases chosen against it.** I searched for the phases that maximise ‖Σe^{iθ\_v}λ(v)⁻¹‖/|𝒱| on ℓ²(G\_q) ⊖ ℂ1, over all sets 𝒱\_{a,j} that generate G\_q. The largest values found were 0.961 (q = 5), 0.973 (7), 0.891 (11), 0.958 (13), 0.915 (25), 0.942 (35), 0.924 (49). These come from a local search, so they are lower bounds for the true maxima.
* **Moduli not prime to 6.** For q = 3 and 9, where G\_q has non-trivial characters, the search reaches 1.0000 even for sets that generate G\_q. So the condition (q,6) = 1 is needed exactly where the text uses it.
* **Exceptional sets.** For q = 7 two of the 16 sets generate a subgroup of order 12, as stated in Section 15. The same two sets fail for q = 35 and 49. This confirms that q\_0 must be taken from the sets 𝒱\_{a,j}, as in (4.3).
* **Proposition 5.1.** The growth rates of the twisted operators at s = δ+ib, for b between 0 and 5, both parities and q = 5, 7, 11, 13, 25, are all below 0.92 (the untwisted rate at δ is 1).
* **Formulas (3.1) and (8.2)** hold up to a relative error of about 10⁻¹³ with random non-commuting unitary representations of F and both parities.
* **Constants.** I get δ = 0.3206044, κ\_∗ = 0.8369059 (in two ways), and the word counts of `count.py` to all digits given (502594 words for T = 10⁸).
* **Main term of (0.1), q = 1.** The left side was computed from Haar measure, word by word, for functions of my own. Its quotient by the predicted main term is 0.675, 1.065, 1.133, 0.969, 0.987, 0.997, 1.005, 1.011 for t = 4, 6, 8, 10, 12, 13, 14, 15.

## 11. What I did not check

* The proof of the theorem of Bourgain and Varjú, and the journal versions of the quoted papers.
* The numbers in Section 15 from `mix.py`, `bms.py`, `mixq.py` and `equi.py`.
* What the text and the sheet say about how the proof was found and who read it earlier.
