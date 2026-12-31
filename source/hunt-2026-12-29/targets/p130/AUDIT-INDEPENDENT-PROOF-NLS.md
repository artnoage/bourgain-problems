*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version of `INDEPENDENT-PROOF-NLS.md`, the whole text. Its corrections T1 to T7 are carried out in `INDEPENDENT-PROOF-NLS.md`, S1 and S2 on the sheet of P130; the optional remark T8 is not inserted. The programs are in `checks/independent-proof-nls-audit`. sha256 of the original report: 1731d91a7d246856e5fe14cb4d3c55f1178a588d8fa142fedb5312c48080a30b.*

# Audit of the second proof for P130, Schrödinger equation with a random potential

31 December 2026. The auditor is an AI agent that had no part in writing the text.

Object: `INDEPENDENT-PROOF-NLS.md`, 69960 bytes, sha256 `b6b28cbe239e4de29b7d3be46c655aba3004d91d3503d0e9b72e20e5ab695f95` (checked; the file in the public repository is the same). My part is the whole text, Sections 0 to 8.

I read no other report on this text or on the first proof. I opened the first proof only for the comparison of the statements, after I had formed my opinion on the text.

## 1. Result

**Whole text: VALID WITH MINOR FIXES.** I re-derived every lemma, proposition and theorem. I found no error and no gap in the mathematics. Theorem 1 and Corollary 2 are proved as they stand in Section 0. No constant is used before it is chosen. No small divisor term is deferred for ever.

**The sentence on the sheet about this second proof is not exact and should be corrected.** The second proof is weaker than Theorem 3 of the sheet in three points that the sheet does not name:

1. *Size of the potential.* The text needs Σκ\_i ≤ c\_\* with an absolute constant c\_\*. As the proof is written, c\_\* is smaller than 1/60, which is the size that Theorem 3 allows for V\_1 = 0. (Repair: complete, see F2.)
2. *Probability.* The text has 1−C|μ|^{1/1000}; Theorem 3 has 1−C|μ|^{1/100}. (Not repaired; the sheet should say it.)
3. *Regularity.* The text states solutions in H¹\_0; Theorem 3 says H². (Repair: complete, one line, see F1.)

It is stronger than Theorem 3 in one point: every sequence 0 \< I\_j ≤ j^{−M} is allowed.

None of this touches the main claim: polynomial decay, full dimension, exact actions, potential V(x) of finite smoothness.

## 2. Verdicts

| Item | Verdict |
|---|---|
| Theorem 1 (as stated in Section 0) | VALID |
| Corollary 2 | VALID |
| 1.1, (1.1), (1.7), signs of bracket and vector field | VALID |
| Lemma 1 (Lie series in quasi-norms) | VALID; own second derivation in 5.A |
| Lemma 2 (projections, orders) | VALID |
| Lemma 3 (analytic functions and flows) | VALID |
| Lemma 4 (eigenvalues and eigenfunctions) | VALID |
| 3.1 (weight γ, (3.1), (3.3), (3.4)) with the remark on other nonlinearities | VALID |
| Lemma 5 (no loss for low–high generators) | VALID |
| Proposition 6 (removal of the low–high terms) | VALID |
| Lemma 7 (start of the iteration) | VALID |
| 4.2, (4.4), Lemma 8 | VALID |
| Lemma 9 (deferral) | VALID; own second derivation in 5.B |
| Proposition 10 (one step) | VALID |
| (6.1)–(6.4), Proposition 11, Lemma 12 | VALID |
| 7.1–7.3 | VALID WITH MINOR FIXES (domain in (7.2), F3) |
| 7.4, 7.5 | VALID (F1 is an addition, not a correction) |
| Section 8 | wording, F4 |

## 3. Findings

**F1. Theorem 1 (i) and 7.5 (i): H¹ instead of H². Minor; the repair is complete.**

The text states 𝐊: 𝕋^ℕ→H¹\_0 and u∈C(ℝ;H¹\_0). The first proof and the sheet have H². The text proves more than it says: Φ(z\_θ) lies in X\_χ and depends continuously on θ there, χ\_j = j^{−2}g\_j, ‖ψ\_j‖\_{H²} ≤ Cj² (as V is bounded), and Σj²χ\_j = Σg\_j ≤ Σγ\_j ≤ 1. So Σq\_jψ\_j converges absolutely in H², and 𝐊 is continuous into H²∩H¹\_0. Then R = −u\_xx+Vu+μ|u|²u∈C(ℝ;L²), so u∈C¹(ℝ;L²) and (0.2) holds in L². Corrections T1–T4.

**F2. Size of the potential. The text is correct; the sheet omits the restriction. The repair is complete.**

In 3.1 all row sums of 𝒦 = 4(τ+τ^t)+θ(τ'+τ'^t) must be ≤ 1/2. Take κ\_1 close to 1/60 and the other κ\_i very small. Then sup|T\_{13}| and sup|T\_{31}| are about κ\_1/8, and the single term 4(τ\_{13}+τ\_{31}) ≈ 8(1/480)^{2/5} ≈ 0.68 is already too large. For κ\_i proportional to i^{−1.2} the first-order row sum is about 2 at κ\_\* = 1/60 and 0.67 at κ\_\* = 10^{−3}. So the c\_\* of the text is below 1/60, in fact below 10^{−3}.

The restriction can be removed:

- Smallness of τ is not needed in Section 3. With 𝒦 = θ(τ+τ^t+τ'+τ'^t), θ small, one gets (τ+τ^t)γ ≤ Cγ, and (3.4) uses nothing more.
- Lemma 4 holds for κ\_\* ≤ 1/60 with C instead of Cκ\_\*^p in (2.2). V\_{ab} = 0 if a−b is odd, so all sums run over a ≡ b (mod 2), where |a²−b²| ≥ 8. Moreover sup\_bΣ|a²−b²|^{−2/3} ≤ 1.26 and sup\_bΣ|a²−b²|^{−3/2} ≤ 0.07. I computed these for b \< 60 with a bound for the tail; for b ≥ 60 the integral bound gives at most 0.81 and 0.003.
- Hence Σx̂\_a^p ≤ 0.347/(1−0.459) ≤ 0.65, the contraction factor of Ψ\_v is at most 0.54, and the coefficient of Σt\_a^{p'} in the recursion for this sum is ≤ 0.12.
- The normalisation adds at most (|x|\_1²/2)^p ≤ 0.014 to Σ\_aŶ\_{ab}^p. The total is \< 1, so the Neumann series for T^t converges.
- For Lip(g\_b) use the formula ∂\_wλ\_b = (ψ\_b,V\_wψ\_b) and |(V\_w)\_{ab}| ≤ 2|w|\_∞. This gives Lip(g\_b) ≤ 4|x|\_1+3|x|\_1² with |x|\_1 ≤ 0.0064, which is \< 1/16.

So Theorem 1 holds with c\_\* = 1/60. Either correct the sheet by S1, or add the remark T8 and use S1′.

**F3. (7.2), domain. Cosmetic.**

The induction from n to n+1 needs (7.2) on φ^1\_{F\_n}(B\_{ρ\_♭}(2)), which is not contained in B\_{ρ\_♭}(2). The identity holds by the same argument on B\_{ρ\_♭}(𝗋\_n), where Ψ\_n is defined. Correction T5.

**F4. Section 8, "this answers the question of Bourgain". Wording.**

Bourgain does not say which decay he calls realistic. By (0.1) random C^∞ and real analytic potentials are not covered; the sheet says that the potential of 1996 is real analytic. Correction T6.

**F5. Head of the text, "the first part of the paper on P218". Wording.**

The collection contains five papers on P218, and the text does not say which one was read. No statement of any of them is used. Correction T7.

**F6. Probability. The text is correct; the sheet omits it.**

The exponent 1/1000 comes from .0025·4/9 = .00111. I see no quick way to 1/100 with these norms. The sheet should name the exponent (S1).

**Remark on M\_0(K).** The only condition on L\_0 that is used is L\_0 ≥ 10⁵ (in Lemma 9). So M\_0(K) = 2·10⁵K+20 is admissible, against 100(K+5) in Theorem 3.

## 4. Answers to further questions

**Do the eigenvalues move independently enough?** Yes. λ\_j = j²+v\_j+g\_j with Lip(g\_j) ≤ 1/16 for the sup norm, that is Σ\_i|∂λ\_j/∂v\_i−δ\_{ij}| ≤ 1/16. I checked this in two ways: by the fixed point argument of the text, and by the derivative formula of F2. For an integer vector ℓ the function ℓ·ω then grows at the rate at least ¾|ℓ|\_1 in the direction sgn ℓ. This is all that Lemma 8(a) needs.

**Is finite smoothness enough?** Yes. The lower bound for κ\_i enters only in (4.4). The resonances that need a probability estimate have labels ≤ Λ\_n = 2^{O(ι\_0/K)H\_n}; this costs Λ\_n^K ≤ C2^{H\_n/10000}. Monomials with a higher third label are paid for by the shrinking radii ρ\_n (class II), and this is where M ≥ 2L\_0K+20 is needed.

**Double or nearly double eigenvalues.** They do not occur: Dirichlet conditions give |λ\_j−j²| ≤ 1/16. The text treats the interval with Dirichlet conditions only, as does Theorem 3 of the sheet. The circle is excluded in Section 8.

**Low–high terms.** Every low–high monomial has a divisor ≥ (7/16)ν\_1². Lemma 5 has no loss in σ for the generator, so the Neumann series for F\_i converges and the scheme is quadratic. I checked all six contributions in Lemma 5 and the shifts of σ in Proposition 6. Later steps create low–high monomials again; they need not be removed again, because the weights W\_n are submultiplicative.

**Is a term deferred for ever?** No. Let v∈𝒢 and ℓ ≠ 0. By Lemma 12 ℓ·ω\_∞(v) ≠ 0. If ℓ is resonant at step n and |ℓ|\_1 ≤ 𝖽\_n, then |ℓ·ω\_n(v)| ≤ 2^{1−H\_n}; since ω\_n→ω\_∞ and 𝖽\_n→∞, this is false for all large n. So every ℓ is deferred only finitely often. Uniformly in ℓ: ‖E\_n‖ ≤ 2^{−.4H\_n}→0 on 𝒢.

**Are the frequencies on the cells controlled?** Yes. (4.5) holds on every cell in use: |ω\_n−λ|\_∞ ≤ C|μ| and Lip(ω\_{n,j}−v\_j) ≤ 1/16+C|μ|+Σ\_i2^{−.08H\_i} ≤ 1/4. The families in Lemma 9 are suprema over the parent cell, so they do not depend on the event. For Y, which depends on the child cell, the text uses a common majorant; this is necessary and it is done correctly.

**One step and its loss.** I checked all exponents of (5.2)–(5.9), of the table in (d), of (6.2)–(6.4) and of Proposition 11 in exact arithmetic. All inequalities hold. The smallest reserve that has to absorb constants is 0.0004·H\_n, in class III of Lemma 9; it only fixes how large H\_0 must be.

**Limit, torus, solutions.** The unbounded vector fields are treated correctly. X\_{N\_ω} maps X\_{ρ\_∞} into X\_{ρ\_♭} and X\_χ into X\_g, and Ω is defined on the larger space each time. The gain ν\_1^{−2} in the generators of Section 3 is exactly what maps B\_g into X\_χ. The frequencies are rationally independent, all I\_j > 0 and 𝐊 is injective; so the torus has full dimension, and the solutions are almost periodic with orbits dense in it. Uniqueness in C(ℝ;H¹\_0) holds because V is bounded and |u|²u is locally Lipschitz.

**Actions.** They are exactly I\_j, not only up to 1+o(1), because the flows preserve the integrals of α\_1 over closed curves. The coefficient of ψ\_j at the frequency ω\_j is I\_j^{1/2}e^{−iθ\_j}(1+O(|μ|^{2/5})), uniformly in j. As usual for a potential V(x), this is no statement on the full coefficient (u(t),ψ\_j).

**Order of the constants.** Absolute: p, p', α, c\_2, θ, c\_\*, then the constants C of Lemmas 1 and 2, then ι\_0, and L\_0 ≥ 10⁵. Then K gives ι, L, M\_0(K). Then M gives C\_5. Then H\_0 is large depending on K, c\_0, M, and this is μ\_0. No constant depends on the sequence I; the set 𝒢 does, as the theorem says.

## 5. Own second derivations

### 5.A Lemma 1 by a generating function

This is the step on which everything rests: iterating the case l=1 would produce factors l^{cl}, which (1/l!)^s does not compensate.

Let φ,π ≥ 0, f = Σφ\_mz^m, u = Σπ\_mz^m. Let Y be the formal solution of

```text
Y_ξ = z_ξ+λG_ξ,   G_ξ = (∂_{ξ̄}f)(Y),   and   T = u(Y).
```

Replace z\_ξ by Y\_ξ slot by slot. Then T = Σ\_lλ^lΣ\_𝔠π\_{m\_0}∏φ\_{m\_h}z^{result}, summed over the configurations of Lemma 1(a). So the majorant Λ is the coefficient [λ^l]T, without factorials. All coefficients are ≥ 0, hence N([λ^l]T) ≤ λ^{−l}N(T) for every λ>0. It remains to bound T for λ = c\_1δ²/N\_σ(φ). Put τ = σ−δ, τ' = σ−δ/2.

*R-part.* For vector series put ‖h‖\_τ = sup\_ξΣ\_mW(m;ξ)e^{τ(|m|−1)}h\_{ξ,m}.

1. By (W2), applied to each replaced slot, ‖h(Y)‖\_τ ≤ 2‖h‖\_{τ'} as long as 1+λ‖G‖\_τ ≤ e^{δ/2}. Since ‖(∂\_{ξ̄}f)\_ξ‖\_{τ'} ≤ Cδ^{−1}R\_σ(φ), iteration gives λ‖G‖\_τ ≤ δ/4.
2. From DY = (1−λB)^{−1}, B\_{βη} = (∂\_η∂\_{β̄}f)(Y), one gets ∂\_ηT = (∂\_ηu)(Y)+λΣ\_β∂\_βT·B\_{βη}.
3. By (W2) ‖∂T‖\_τ ≤ Cδ^{−1}R\_σ(π)+Cλδ^{−2}R\_σ(φ)‖∂T‖\_τ (first for the partial sums in λ, which are finite). For small c\_1 this gives R\_τ(T) ≤ ‖∂T‖\_τ ≤ Cδ^{−1}R\_σ(π).

*O-part.* For matrix series put |A|\_τ = Σ\_mγ(m)e^{τ|m|}|A\_m|\_S, where |·|\_S is the maximum of the row and column sums. This is an algebra norm.

1. By (W1) the weighted sum of the coefficients of Y\_ξ is ≤ γ\_{|ξ|}e^{τ'}, so |A(Y)|\_τ ≤ |A|\_{τ'}. Hence |λB|\_τ ≤ Cλδ^{−2}O\_σ(φ) ≤ 1/2 and |DY|\_τ ≤ 2.
2. Differentiating twice, D²T = (DY)^t[(D²u)(Y)+λΣ\_α∂\_αT·(D²∂\_{ᾱ}f)(Y)]DY.
3. By (W1) and the bound for ∂T, |D²T|\_τ ≤ C[δ^{−2}O\_σ(π)+λδ^{−1}R\_σ(π)δ^{−3}O\_σ(φ)] ≤ Cδ^{−2}N\_σ(π). Finally O\_τ(T) ≤ |D²T|\_τ.

Together

```text
N_{σ−δ}([λ^l]T) ≤ Cδ^{−2}(Cδ^{−2}N_σ(φ))^lN_σ(π).
```

This is (1.3), with slightly better powers of δ. For two letters use two variables λ\_0 = c\_1δ²/(2a), λ\_1 = c\_1δ²/(2b) and add the words with i ≥ k letters F⁰; the result is a^k(a+b)^{l−k}. For (1.4) use one more letter that occurs exactly once. ∎

### 5.B Lemma 9 and the total gain

Fix Q and let χ\_ℓ(v) = 1 if ℓ∈Res(Q'(v)), and 0 otherwise. If |ℓ|\_1 ≤ 𝖽\_n and supp ℓ⊂[1,Λ\_n], then 𝔼χ\_ℓ ≤ 𝔭\_n by Lemma 8(a).

*O-part.* Fix the outer multiset n and put S(n) = {ξ: |ξ| ≤ Λ\_n or ξ̄∈n}; |S(n)| ≤ 2Λ\_n+𝖽\_n. Let ξ∉S(n) and m = n+ξ+η∈𝓡. If η ≠ ξ̄, then ξ̄∉m, so |ξ|∈supp ℓ(m), although |ξ| > Λ\_n; this is impossible. So η = ξ̄ and ℓ(m) = ℓ(n). Therefore

```text
sup_ξΣ_ηπ_{n+ξ+η}χ_{ℓ(m)}1_𝓡(m) ≤ Σ_{ξ∈S(n)}Σ_ηπ_{n+ξ+η}χ_{ℓ(m)}1_𝓡(m)+χ_{ℓ(n)}sup_ξπ_{n+ξ+ξ̄},
```

where the last term occurs only if n∈𝓡. Its expectation is ≤ (2Λ\_n+𝖽\_n+1)𝔭\_nsup\_ξΣ\_ηπ\_{n+ξ+η}. Because the supremum stands inside the sum over n, one can now sum over n.

*R-part.* Rows with |ξ| ≤ Λ\_n are added. In a row with |ξ| > Λ\_n every m∈𝓡 contains ξ̄, m = n+ξ+ξ̄, and the weight is sup\_ϖϖ(n) = ∏\_{η∈n}|η|³ρ\_{n+1}(|η|), which does not depend on ξ. So all these rows are bounded by the term χ\_{ℓ(n)}sup\_ζπ\_{n+ζ+ζ̄} of the O-part.

*Total gain.* Each step gains about 2^{−(H\_n−H\_{n−1})}, so n steps gain about 2^{−H\_{n−1}} = 2^{−H\_n/α}. Because of the twist two inverse divisors are needed, which cost 2^{2pH\_n}. So the scheme closes if 2p \< 1/α = .952. The text has 2p = .8 and proves the rate .91. So there is real room, and the choice p \< 1/2 is what matters.

## 6. Comparison with the sheet and with the first proof

| | Theorem 3 of the sheet (first proof) | Second proof |
|---|---|---|
| Equation | g'(\|u\|²)u, g a real polynomial | cubic; by the remark in 3.1 (checked) also f(\|u\|²)u, f a real polynomial with f(0) = 0 |
| V\_1 | any bounded V\_1 | V\_1 = 0 |
| Size | ‖V\_1‖\_∞+2Σκ\_i ≤ 1/30 | Σκ\_i ≤ c\_\* (\< 1/60 as written; 1/60 with T8) |
| Exponent | M ≥ 100(K+5) | M ≥ M\_0(K) = 2L\_0K+20, L\_0 ≥ 10⁵ |
| Actions | exactly I\_j, ½j^{−M} ≤ I\_j ≤ j^{−M} | exactly I\_j, 0 \< I\_j ≤ j^{−M} |
| Probability | 1−C\|μ\|^{1/100} | 1−C\|μ\|^{1/1000} |
| Solutions | almost periodic in H² | H¹\_0 as stated, H² by F1 |
| Frequencies | λ\_j+O(μ), rationally independent | the same |
| Amplitude at ω\_j | I\_j^{1/2}(1+O(\|μ\|^{2/5})) | the same |
| Almost every potential, small data | yes | yes, by Corollary 2 and scaling |

The quantifiers agree: first μ and I, then the set of potentials. Items (v) and (vi) of the first proof (size of the full coefficients, normal form coordinates) are not on the sheet as part of Theorem 3 and are not claimed by the second proof.

The other statements of the sheet about the second proof are right: the two quasi-norms ℓ^{2/5} and ℓ^{3/5}, the supremum inside the sum, the v\_i as parameters, and the two common ideas.

## 7. Inputs, sources, independence

- **No unpublished input.** The text uses textbook facts only (contraction principle, min-max principle, flows of analytic vector fields, Kronecker–Weyl, Borel–Cantelli) and proves the rest. No theorem of another paper is an input.
- **Tong–Li.** I opened arXiv:2610.22072v4. The slicing argument of Lemma 8(a) is (3.3) there; the heights H\_n = H\_0α^n, the deferred terms and the conditional estimate are in its Section 3. The text names these debts and proves what it needs. The sentence that a Diophantine condition is not enough for multipliers agrees with the abstract.
- **Cong.** I opened arXiv:2103.14777. Its Sections 1 and 2 describe Bourgain's observation on the two highest modes and introduce the variables J\_n = |q\_n|²−I\_n(0), as the text says. I could not check Bourgain's paper of 2005 itself.
- **Independence.** The version of the sheet of 29 December 2026 contains nothing about this theorem, quasi-norms or postponed terms; I checked this in the history of the repository. A word search of the five P218 papers for quasi-norms and for the deferral of small divisors found nothing. So the statement in the head of the text, that only the claim was given, is consistent with what I could check.

## 8. Exact corrections

Each old text occurs exactly once in its file. I checked this by program for the audited versions and for the files of the repository at commit 59af46bd.

**T1** (Theorem 1)
- old: `a map 𝐊: 𝕋^ℕ→H¹_0(0,π) with:`
- new: `a map 𝐊: 𝕋^ℕ→H²(0,π)∩H¹_0(0,π) with:`

**T2** (Theorem 1 (i))
- old: `the function u(t) = 𝐊(θ+tω) belongs to C(ℝ;H¹_0) and solves (0.2) (as an equation in H^{−1}; equivalently,`
- new: `the function u(t) = 𝐊(θ+tω) belongs to C(ℝ;H²∩H¹_0)∩C¹(ℝ;L²) and solves (0.2) (as an equation in L²; equivalently,`

**T3** (7.5 (i))
- old: `and q↦Σq_jψ_j is continuous from X_χ to H¹_0, since ‖ψ_j‖\_{H¹} ≤ Cj and Σjχ_j ≤ Σg_j ≤ Σγ_j. So 𝐊 is continuous.`
- new: `and q↦Σq_jψ_j is continuous from X_χ to H²∩H¹_0, since ‖ψ_j‖\_{H²} ≤ Cj² (V_v is bounded) and Σj²χ_j = Σg_j ≤ Σγ_j. So 𝐊 is continuous as a map into H²∩H¹_0.`

**T4** (7.5 (i))
- old: `so iu(t)−iu(0) = ∫_0^tR ds in H^{−1}, i.e. u solves (0.2).`
- new: `so iu(t)−iu(0) = ∫_0^tR ds in H^{−1}. As u∈C(ℝ;H²∩H¹_0), we have R∈C(ℝ;L²); so u∈C¹(ℝ;L²), and u solves (0.2) in L².`

**T5** ((7.2); the old text ends with one space)
- old: `+const     on B_{ρ_♭}(2). `
- new: `+const     on B_{ρ_♭}(𝗋_n)⊃B_{ρ_♭}(2). `

**T6** (Section 8)
- old: `For this model this answers the question`
- new: `For this model (random potentials whose coefficients are, by (0.1), at least of the size of a power of 1/i; random C^∞ and real analytic potentials are not covered) and with "realistic" read as "power-law" this answers the question`

**T7** (head)
- old: `and the first part of the paper on P218. It did not see`
- new: `and the first part of a paper of this collection on P218, from which no statement is used. It did not see`

**T8** (optional; inserts a remark before 3.2)
- old: `**3.2 Low–high monomials.** We call m *low–high (lh)* if`
- new: the following remark, an empty line, and then the old text:

> `*Remark (size of the potential; from the audit of 31 December 2026, not needed for Theorem 1).* The value c_\* = 1/60, that is ‖V_v‖\_∞ ≤ 1/30, is possible. In 3.1 replace 𝒦 by θ(τ+τ^t+τ'+τ'^t) with a small absolute constant θ; then (3.1) holds with (τ+τ^t)γ ≤ Cγ in place of (τ+τ^t)γ ≤ γ/4, and nothing more is used below. In Lemma 4 note that V_{ab} = 0 if a−b is odd. So all sums there run over a ≡ b (mod 2), where |a²−b²| ≥ 8 for a≠b, and sup_bΣ_{a≠b}|a²−b²|^{−s/(1−s)} is ≤ 1.26 for s=p and ≤ 0.07 for s=p'. If κ_\* ≤ 1/60, this gives Σ_ax̂_a^p ≤ 0.65 (with the contraction factor 0.54), Σ_at_a^{p'} ≤ C and sup_bΣ_aŶ_{ab}^p ≤ 0.67 < 1; hence (2.2) holds with C in place of Cκ_\*^p. Moreover |x|\_1 ≤ 3κ_\*(1+|x|\_1)/(8−2κ_\*), so |x|\_1 ≤ 0.0064; and since the derivative of λ_b in the direction w is (ψ_b,V_wψ_b) and |(𝐬_a,V_w𝐬_{a'})| ≤ 2|w|\_∞, we get Lip_𝒱(g_b) ≤ 4|x|\_1+3|x|\_1² ≤ 1/16.`

**S1** (sheet P130, paragraph "A second proof for the cubic equation with V\_1 = 0" in Part 2)
- old: `proved it for \(M\ge M_0(K)\) with a much larger \(M_0(K)\), and for every sequence with \(0<I_j\le j^{-M}\).`
- new: `proved it for \(M\ge M_0(K)\) with a much larger \(M_0(K)\), for small potentials, \(\sum_i\kappa_i\le c_*\) with an absolute constant \(c_*>0\) which is not computed and smaller than \(\frac1{60}\), with probability at least \(1-C|\mu|^{1/1000}\) in place of \(1-C|\mu|^{1/100}\), and for every sequence with \(0<I_j\le j^{-M}\).`

**S1′** (instead of S1, only if T8 is carried out; same old text)
- new: `proved it for \(M\ge M_0(K)\) with a much larger \(M_0(K)\), with probability at least \(1-C|\mu|^{1/1000}\) in place of \(1-C|\mu|^{1/100}\), and for every sequence with \(0<I_j\le j^{-M}\).`

**S2** (sheet P130, line "Label")
- old: `for Theorems 3, 4 and~5 (29 and 30~December 2026).`
- new: `for Theorems 3, 4 and~5, within the limits named at their second proofs (29 and 30~December 2026).`

If T1–T4 are not carried out, S1 should also say that the solutions are stated to have values in H¹\_0.

## 9. Tests and limits

The programs are in `checks/independent-proof-nls-audit`. They are tests, not proofs; no verdict rests on them, except that two numerical sums enter the optional repair of F2.

- `exponents.py`: all exponents of Sections 4 to 6 in rational arithmetic. No failure.
- `lemma1_contraction.py`: (1.5) for 4000 random pairs with weights as in (4.2). Largest ratio 1.
- `lemma1_majorant.py`: the generating function of 5.A dominates (1/l!)ad\_F^lU, l ≤ 4, for s = 1 and s = 2/5; 2016 coefficients. No violation.
- `lemma2_order.py`: all rules of 1.3 for 400 random pairs of polynomials, exact. No violation.
- `lemma4_spectrum.py`: (2.1), the Lipschitz constants and the kernels of Lemma 4 for five types of κ. At κ\_\* = 1/60 the largest value of Lip(g\_j) was 0.007.
- `sec3_weight_and_P.py`: the weight γ; the two parts of the quasi-norm of the quartic coefficients for 8 to 20 modes increase slowly, which is consistent with a uniform bound; the constants of F2.
- `lemma8_9.py`, `lemma8b_exhaustive.py`: (3.5), (3.7), (W3), class II, Lemma 8(a), and Lemma 8(b) for about 4000 near-resonant vectors. No violation.

I did not check the author's own programs. I did not audit the first proof or the other parts of the sheet.
