*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026, that had no part in writing the paper `papers/p258-moebius-schroedinger-operators-almost-every-boundary-condition.tex`. It is about the version of the paper before the corrections (19 pages, sha256 of the .tex `3a9af4713a179bc066cad4ada90b15c273c36a4a49eb24bcfc984e784812800b`); line numbers refer to that version. F1 to F5 and O2 to O7 are carried out in the published version (F2 and F5 partly in other words); O1 and O8 are not. Its Sections 4.6, 5, 7 and 8 refer to the derivations in Section 6 of this report. The programs are in `checks/paper-audit-2/`. No human has checked the paper or this report. sha256 of the original report: `ddcb149556f1c177ab58475480305459a34948840ec3b137f73ba78ca8309944`.*

# Audit 2 of "Möbius Schrödinger operators: pure point spectrum for almost every boundary condition"

Date: 31 December 2026.

Object: the file `p258-moebius-schroedinger-operators-almost-every-boundary-condition.tex` (860 lines, sha256 `3a9af4713a179bc066cad4ada90b15c273c36a4a49eb24bcfc984e784812800b`) and its PDF (19 pages, sha256 `5c01cada56336e6fa95624f8a112f58946cb9bed6358939e01f952feda350062`). I compiled the .tex. The text is the same as in the PDF, and no reference is undefined.

## 1. Result

**Paper as a whole: VALID WITH MINOR FIXES.** I found no gap. Every numbered statement is proved as it is stated.

- There is one definite error: a wrong lemma number in a citation (F1, line 776).
- There is one strengthening at no cost: remark (ii) of Section 6 holds for every V with condition (P), and it gives another proof of Bourgain's theorem (F2, line 631).
- Two credits should be added (F3, F4), and one phrase should be changed (F5).
- Corrected texts for F1 to F5 are given below.

Order of work: I derived every step twice and fixed my opinion. Only then did I open the note `NOTE-ALMOST-EVERY-BOUNDARY-CONDITION.md` and its two audits (`AUDIT-ALMOST-EVERY-BOUNDARY-CONDITION-A.md` and `-B.md`); below they are called the old note and the old audits. After that I read the complete source a third time.

| Statement | Lines | Verdict | On what the constants depend |
|---|---|---|---|
| Theorem 1 | 87-98 | VALID | the set of t on λ; κ on the eigenfunction |
| Theorem 2 | 102-104 | VALID | the set of t on V; κ on the eigenfunction |
| Theorem 3 | 108-110 | VALID | the dense G_δ set on V |
| Theorem 4 | 155-162 | VALID | κ on E, or on the eigenfunction |
| Definitions 2.1, 2.2 | 141-153 | consistent | Λ_K on V and K, not on m or N |
| Lemma 3.1 | 189-222 | VALID | universal; no bound on V is needed |
| Corollary 3.2 | 224-233 | VALID | 2π is universal |
| Lemma 3.3 | 235-244 | VALID | c_E on E and V |
| Lemma 3.4 | 248-277 | VALID | C_E on E and V |
| Lemma 3.5 | 282-301 | VALID | none |
| Lemma 3.6 | 303-321 | VALID | one null set for all t |
| Lemma 4.1 | 329-353 | VALID | only m, M, δ |
| Proposition 4.2 | 358-535 | VALID | K_0, m_0, c on c_0, C_0, I |
| Lemma 4.3 | 434-444 | VALID | none |
| Lemma 4.4 | 451-513 | VALID | K_0 and q on c_0, C_0, I |
| Proposition 5.1 | 539-590 | VALID | Λ, c, m_1 on V and I |
| Section 6, remarks (i), (ii) | 592-632 | VALID | B on V and I |
| Lemma 7.1 | 636-686 | VALID | Λ_K = 9K³, the same for all V |
| (7.4) | 690-694 | VALID for every t | none |
| Section 8 | 699-703 | VALID | |
| Section 9 | 705-757 | VALID | C on λ (and I) |
| Section 10, Provenance | 759-784 | correct except F1 | |

## 2. Findings

### To be changed

**F1. Wrong lemma number. Line 776, Section 10.3. Error, minor.**
The paper says "Lemma 6 of Bourgain [B]". The cited version arXiv:1012.5217v1 has only Lemmas 1 to 4. The lemma on good blocks is Lemma 4 (p. 6). Bourgain recalls it from [B00], "Lemma 6.1 and Corollary 6.54" (p. 5). The wrong number comes from the second old audit and from Section 7 of the old note.
Correct text: `is Lemma~4 of Bourgain \cite{B}, which he takes from \cite{B00}.`

**F2. Remark (ii) can be strengthened at no cost. Line 631, end of Section 6. Recommended.**
The remark is true, but it is weaker than what the paper proves. Fix m in Proposition 5.1 and let N → ∞. If limsup (1/n) log R_E(n) < exp(-Λ^m), then E is in the set of (5.1) for all large N. By Fatou's lemma the set of these E ∈ I has measure at most e^{-cm/3}. Now let m → ∞. So limsup (1/n) log R_E(n) > 0 for almost every E, for every V with condition (P). For λμ this is Bourgain's Theorem 1, with a proof that does not use the theorems of Kotani and Remling. Remark (ii) then holds for all potentials of Theorem 2. The same argument gives a rate: |{E ∈ I : limsup (1/n) log R_E(n) < ε}| ≤ C (log(1/ε))^{-c/(3 log Λ)} for small ε > 0.
Correct text (complete remark):
`(ii) Let $V$ satisfy condition {\rm(P)}. Then $\limsup_n\frac1n\log R_E(n)>0$ for almost every $E\in\R$. Indeed, let $I$, $\Lambda$, $c$ and $m_1$ be as in Proposition~\ref{prop:onescale} and let $m\ge m_1$. If $\limsup_n\frac1n\log R_E(n)<\exp(-\Lambda^m)$, then $E$ is in the set in~\eqref{eq:onescale} for all large $N$. By Fatou's lemma the set of all such $E\in I$ has measure at most $e^{-cm/3}$. Now let $m\to\infty$. For $V=\lambda\mu$, $\lambda\ne0$, this is Bourgain's theorem \cite[Theorem~1]{B}, here with a different proof, which does not use the theorems of Kotani and Remling. The energies with $\limsup_n\frac1n\log R_E(n)\le0$ form a Borel set of measure zero, and we can add this set to $\cN$. Then~\eqref{eq:uE} shows the following for almost every $t$: for each eigenfunction $u$ of $H_t$ there are $\beta>0$ and infinitely many $n$ with $|u(n)|+|u(n+1)|\le e^{-\beta n}$.`
Line 135 refers to this remark and needs no change.

**F3. Credit for the method. Line 778, Section 10.3. Recommended.**
The paper says that [B00] could not be read. Krüger, whom the paper cites, compares his own proof with it. He writes on p. 110 of [Kr11]: "Arguments similar to the one used in this proof were first used by Kirsch, Molchanov, and Pastur [6], [7], then Stolz [19], and last Bourgain [1]. Bourgain's proof is closest to the one given in this paper." His [1] is [B00]. This should be quoted.
Text to add after the first sentence of the paragraph: `Kr\"uger writes \cite[p.~110]{Kr11} that arguments similar to those of his proof were first used by Kirsch, Molchanov and Pastur, then by Stolz and by Bourgain \cite{B00}, and that Bourgain's proof is closest to his.`

**F4. Credit for the ergodic system. Line 710, Section 9.1. Recommended.**
The system (G, P, T) is known. Cellarosi and Sinai, arXiv:1112.4691v2 (5 April 2013), Main Theorem, p. 4, prove that the shift with the pattern frequencies of the squarefree numbers is ergodic and isomorphic to the translation by (1,1,1,...) on ∏ Z/p²Z. They refer to Sarnak for this system and to Mirsky for the frequencies. The paper proves what it uses, so this is not a gap.
Text to add at the end of the paragraph: `Up to isomorphism this is the known dynamical system of the squarefree numbers; see Cellarosi and Sinai \cite[Main Theorem, p.~4]{CS}, who also refer to Sarnak and, for the frequencies of patterns, to Mirsky.`
New entry: F. Cellarosi and Ya. G. Sinai, Ergodic properties of square-free numbers, J. Eur. Math. Soc. 15 (2013), no. 4, 1343-1374.

**F5. Wording. Line 117, Section 1.3. Minor.**
"New, as far as we know, are the potential and the estimate ...". The potential λμ is Bourgain's. The result for it is new.
Correct text: `New, as far as we know, are the result for these potentials and the estimate for barriers with unknown values, Proposition~\ref{prop:barrier}.`

### Optional

- **O1, line 748.** With N_j = ⌈exp(j^B)⌉ and any B > 2 in place of 4, Section 9 gives every κ < 1/2 instead of every κ < 1/4.
- **O2, Section 7.** The proof of Lemma 7.1 works for the k-free numbers, k ≥ 2, with p^k in place of p². Only Λ_K changes. So Theorems 2 and 3 hold for potentials of this kind too.
- **O3, line 115.** Bourgain's Theorem 2 ([B, p. 8]: finitely many values and condition (4.1)) also covers λμ².
- **O4, line 766.** The paper follows [LS98] and names Gordon [G90] for the first deterministic examples. [R97] names [GMT] and Kirsch, Molchanov and Pastur instead. This is not an error, but both could be named.
- **O5, line 115.** There is numerical work on finite models with Möbius and Liouville potentials: arXiv:2208.10239v2, Phys. Rev. B 106, 224203 (2022).
- **O6, line 781.** The "later list of small corrections" is not in the public folder that is named at the end of the paragraph. One could say so.
- **O7, line 560.** One sentence could explain the shift h. Without it the bound for the exceptional set is only O(1/m), and this is not summable over the scales.
- **O8, style.** Some letters have several meanings: P (condition, projection, Haar measure), G (function in Section 5, group in Section 9), T (number in Section 7, translation in Section 9), dk (variable in Section 4, measure in Section 9). I saw no place where this leads to an error.

## 3. Order of the constants

(c_0, C_0, I) → σ, v_\*, D, M, τ, q_0, q → K_0, m_0, c → K ≥ K_0 from condition (P) → Λ = Λ_K → m_1 → B = (6/c) log Λ + 2 → κ < 1/B.

- No constant is used before it is chosen.
- K_0, m_0 and c do not depend on K, m, x or on V outside the barrier. This is necessary, because K is chosen after them and because Proposition 5.1 uses the same c for all barriers.
- Λ_K may grow with K. This does no harm, because Λ enters only in B.
- For each compact I one value of K is enough. Condition (P) for arbitrarily large K is needed because the K_0(I) of the proof is not bounded when I grows towards ±2.
- The constants are extreme but finite. For I = [-1,1] and c_0 = C_0 = 1 the proof needs K_0 ≈ 3.6·10⁴ and gives c ≈ 0.0046 and B ≈ 4·10⁴.

## 4. Record of the check

The letters (a) to (h) number groups of questions.

### Sections 2 to 6

- **Lemma 3.1.** W_n - W_{n-1} = ψ_E(n)² and W_0 = 0, so s(E) increases between the zeros of ψ_E(b). There are exactly b eigenvalues for every s, so there are exactly b intervals, and each of them is mapped onto R. The substitution is right.
- **Corollary 3.2.** The integral is 2π for a ≥ 1 and π for a = 0. The case a ≥ 1 needs a + 1 ≤ b, which holds.
- **Lemma 3.3.** There are b pairs for each b, and the measures are 2πb^{-4}. The sum is finite.
- **Lemma 3.4.** I derived (3.7) and (3.8) again. For n < j ≤ n³ the exponent is 12 + 3 = 15. For j > n³ the bound R_E(n)² ≤ exp(2j^{1/3} log M_E) is right.
- **Lemma 3.5.** ν is σ-finite because ∫ dν/(1+x²) = π, so Fubini's theorem may be used. The result holds for all Borel sets.
- **Lemma 3.6.** The null set is defined by V alone. So one null set serves all t, and spectral averaging applies. Eigenvalues in the null set are excluded because ρ_t({E}) > 0.
- **Lemma 4.1.** Correct for all products in SL(2,R). No lower bound for s is needed.
- **Section 4.3.** I checked the zero run also for m = 1. The exponent is 1 - 1/2 - 1/16 = 7/16 > 1/4.
- **Lemmas 4.3 and 4.4.** All formulas in Section 4.4 are right. K_0 has to satisfy K ≥ max(4, 2D, 12M², 16π/r), Mη < 1 and the inequality with q_0 < q. The number m does not enter. The complete turns stay in [k_1, β_{i-1}].
- **Section 4.6.** The exceptional set depends on V to the left of x, and its measure bound does not. The paper says this correctly in line 365.
- **Proposition 5.1.** I derived the telescoping sum, (5.4) and the final numbers again. J ≥ 1 because N ≥ exp(Λ^m).
- **Section 6.** Λ^{m_j} ≤ j^{B-1}, the measures (j+1)^{-2} are summable, and (6.2) follows from Lemma 3.3. The set 𝒢 is Borel because the conditions for κ are monotone in κ.
- **Remarks (i) and (ii)** are correct.

### (a) Section 7

- **Step 1.** Bertrand's postulate gives distinct primes q_j > A ≥ z, and Q ≤ exp(K^{3m}).
- **Step 2.** All primes p ≤ z divide Q, also those that divide K. So a square that divides x + K^i belongs to a prime p > z with p ∤ Q.
- **Step 3.** Q ≤ N^{1/9}, T ≥ N/(2Q) ≥ ½N^{8/9}, the loss is at most T/4 + m√N ≤ T/2, and T/2 ≥ N exp(-9^m K^{3m}). The intervals are disjoint because Q > A.
- My own counting (6.4 below) gives the same result with a smaller Λ_K.
- **(7.4).** The test functions live on zero runs that start at y_l ≥ 3. So the term with t does not see them, and the proof is right for every t. The norm is 2(l+1)^{-1/2}.
- **Part (ii).** Every open interval that meets [-2,2] contains an eigenvalue. So every point of [-2,2] is a limit of other eigenvalues, also if it is an eigenvalue itself.

### (b) Section 8

Corollary 4.2 of del Rio, Makarov and Simon (p. 65) reads: "Suppose that A_0 is an operator with no a.c. spectrum and an interval [α,β] ⊂ spec(A_0). Let P be a rank one projection whose range is a cyclic vector for A_0. Then for a dense G_δ of λ's, A_0 + λP has singular continuous spectrum on all of (α,β) and only singular continuous spectrum there."

- All hypotheses hold for A_0 = H_{t_0}. There is no absolutely continuous spectrum by Theorem 2, [-2,2] ⊂ σ(H_{t_0}) by (7.4), and δ_1 is cyclic.
- The parameter is s = t - t_0. A translation maps dense G_δ sets to dense G_δ sets, so the choice of t_0 does not matter.
- The statement "purely singular continuous in (-2,2)" is exactly what the corollary gives. Together with (7.4) this is Theorem 3.
- Remling's Theorem 1.1 applies to λμ + tδ_1. This potential takes finitely many values and is not eventually periodic. So the remark that Theorem 3 for λμ does not depend on Theorem 1 is right.
- The credit to Gordon agrees with p. 60 of [DMS] and with the abstract of [G].

A proof without [DMS] is in 6.3 below.

### (c) Section 9

- **9.1.** The multiples of (1,1,...) are dense, so T is ergodic. The argument against periods is right, since p ∤ d makes d invertible modulo p². The survey [D] works with an invertible ergodic T and a bounded measurable f (p. 2). So it does no harm that V_g(0) is not continuous in g. Theorem 9 (p. 17) and the Thouless formula (4) are quoted correctly.
- **9.2.** W ≤ N^{0.3466}. The three errors are CL/log N, CL/log N and W/(N-2L). The bound is uniform in the set of patterns.
- **9.3.** The diagonal entries are functions of the pattern of radius L. The 2L sites near the ends cost CL/N. With L = ⌈(log N)^{1/2}⌉ the terms 1/L and L/log N are balanced.
- **9.4.** det(E - H_(N)) = ψ_E(N+1). I computed (9.3) again and got C_1 = C_2 + 4. On (0,2a] the function Ω is increasing and concave. Fubini's theorem and Jensen's inequality are used correctly. The sum of j^{-2} log j is finite, so u_{N_j}(E) → 0 for almost every E. The other exceptional energies are the eigenvalues of the matrices H_(N) (a countable set), the null set where γ(E) = 0 and the null set of Lemma 3.3. The places n between two scales follow from Lemma 3.3.
- **Conclusion.** Yes, Section 9 gives all statements of Theorem 1 for λμ² with every κ < 1/4. Part (ii) still uses the zero runs through (7.4), and the paper says so.
- The credit to Simon and Zhu for the method is right.

### (d) Section 1

- The quotation from Bourgain is exact ([B, p. 1]). His Theorem 1 has the limsup and the condition ψ(0) = 0, as stated. The definition of localization is on p. 836 of [BG].
- The abstract, Section 1.1 and Section 1.5 say clearly that the case ψ(0) = 0 stays open and that the decay is weaker than exponential. The paper avoids the word "localization" for its result.
- I found no overclaim. Only F5 should be changed.
- "ψ(0) = tψ(1)" and "almost every θ" are used correctly, because t = tan θ is a smooth change of variables.

### (e) Section 10, bibliography, earlier results

- All places that I could open say what the paper says, except F1. The list is in Section 8 of this report.
- For |E| > 2 I checked that Theorem 1 of [M] can be applied, as the paper claims. One uses about C log N zero runs per scale.
- The bibliographic data agree with Crossref, journal pages or scans.
- I searched again for the years 2012 to 2026 (arXiv, web, Semantic Scholar, Crossref). I found no theorem on pure point spectrum or localization for Möbius, squarefree or B-free potentials. Semantic Scholar and Crossref list no paper that cites [B], but such lists are incomplete.

### (f) Known theorems

I found no contradiction.

- **Gordon's argument** needs repetitions such as V(n+q) = V(n) for 1 ≤ n ≤ q, for infinitely many q. If p² ∤ q and p ≤ cq^{1/4}, then the class of -q modulo p² contains a squarefree n ≤ q, and there V(n) ≠ 0 = V(n+q). So q would be divisible by p² for all p ≤ cq^{1/4}. This is false for large q.
- **Sparse potentials.** One bump per scale K^i gives only power growth ([KLS, Theorem 1.7], [Z, Theorem 4.1]). This agrees with Proposition 4.2: one barrier of length K^m gives only the factor e^{cm}. The large growth comes from N^{1-o(1)} barriers in [1,N].
- **Remling's theorem.** A single bump on a zero background is a right limit of V and is not reflectionless. So there is no absolutely continuous spectrum, in agreement with Theorem 4.
- **Zero Lyapunov exponent.** Kotani's theorem gives γ > 0 only for almost every E. Energies with γ(E) = 0 form a null set, and the theorems say nothing about them.
- **Dense G_δ set.** Theorem 3 and Theorem 1 are compatible, because the G_δ set has measure zero.

### (g) Strengthening

F2 is the only one that I recommend. O1 and O2 are free as well. Both remarks at the end of Section 6 are correct.

### (h) Form

- The author line is exactly "Curated by Paata Ivanisvili", in the text and in the PDF data. There is no affiliation, address or e-mail.
- The Grok Bot/Grok Build statement and the statement that no human has checked the proofs are in the abstract and in "Provenance".
- The folder named in "Provenance" is public.
- Section 1.3 and the criteria paragraph in Section 10.3 say what is not claimed as new. I found no unproved statement that is presented as proved.

## 5. Critical points where I tried to break the proof

- **Independence.** The barriers are not independent, and the paper does not claim it. Proposition 4.2 bounds each exceptional set by itself, and Proposition 5.1 uses only the linearity of the integral.
- **Losses between barriers.** With plain expectations of the losses one gets a term of constant size per barrier and a measure O(1/m). The shift h = cm/4 is what makes the measure exponentially small in m.
- **Contracted vectors.** The transfer matrix may be large while the vector of ψ_E shrinks. Lemma 4.1 with Corollary 3.2 excludes this outside a small set. Derivation 6.1 confirms this in another way.
- **Null sets.** The passage from almost every E to almost every t needs a null set that does not depend on t. This holds.
- **Large primes and primes that divide K** in Lemma 7.1. Both cases are covered.

## 6. Second derivations

The two steps that I find most critical are Proposition 4.2 (from the matrix to the vector) and Proposition 5.1 (many barriers on one scale). 6.3 and 6.4 are additional.

### 6.1 Proposition 4.2 with Boole's identity, without Lemma 4.1 and Corollary 3.2

**Claim (\*).** Let V : Z_+ → R, x ≥ 0, x + 2 ≤ b, 0 < η ≤ 1 and P(E) = A_b(E)⋯A_{x+1}(E). Then

|{E ∈ R : R_E(b) < (η/(3√2)) ‖P(E)‖ R_E(x)}| ≤ 16η.

*Proof.* Let x ≥ 1. For β = 0, 1 let ψ^β be the solution with the vector Ψ^β(b) = e_β, where e_1 = (1,0)^T and e_0 = (0,1)^T. The number W = det(Ψ_E(n), Ψ^β(n)) does not depend on n, and at n = b we see |W| ≤ R_E(b). Only finitely many E have W = 0. Let H' be the restriction of Δ + V to {1,...,b} for β = 0 and to {1,...,b-1} for β = 1. Then G = (E - H')^{-1} has the entries G(y,y') = ψ_E(y) ψ^β(y')/W for y ≤ y'.

For a unit vector φ we have ⟨φ, Gφ⟩ = Σ w_j/(E - E_j) with w_j ≥ 0 and Σ w_j = 1. By Boole's identity |{E : |⟨φ, Gφ⟩| > 1/η}| = 2η. We use this for δ_x, for δ_{x+1} and, by polarisation, for (δ_x ± δ_{x+1})/√2. So outside a set of measure 8η the numbers |ψ_E(x)ψ^β(x)|, |ψ_E(x+1)ψ^β(x+1)| and |ψ_E(x)ψ^β(x+1)| are at most |W|/η. Then |ψ_E(x+1)ψ^β(x)| = |W + ψ_E(x)ψ^β(x+1)| ≤ 2|W|/η. Together R_E(x)|Ψ^β(x)| ≤ √7 |W|/η ≤ 3R_E(b)/η.

Finally Ψ^β(x) = P^{-1}e_β and ‖P^{-1}‖ = ‖P‖, so |Ψ^β(x)| ≥ ‖P‖/√2 for one of the two β. For x = 0 the entry G(1,1) alone is enough, because ψ_E(0) = 0 and |ψ^β(0)| = |W|. ∎

**The matrix is large (Lemma 4.4 without larger intervals).** Let J = [k_1,k_2] with k_1 < k_2, and let ω_i, D_i, q_0, q be as in the paper. I claim that ∫_J dk/|ω_i| ≤ q ∫_J dk/|ω_{i-1}| for K ≥ K_0(c_0, C_0, I) and 1 ≤ i ≤ m. Cut J from the left into complete turns of the argument of e^{ig_ik}ω_{i-1} and a rest J_0 with |J_0| ≤ 8πK^{-i}.

- On a complete turn |ω_{i-1}| is constant up to a factor 1 + O(1/K), v_i is constant up to O(1/K), and the argument is a new variable with almost constant speed. So the integral is multiplied by at most Φ(v)(1 + O(1/K)) ≤ q_0(1 + O(1/K)).
- On J_0 we have |ω_i| ≥ |ω_{i-1}|/M. For i = 1 we have ω_0 = 1 and |J_0|/|J| = O(1/K). For i ≥ 2 and K ≥ 1/|J| there is an interval of length K^{-(i-1)} in J that contains J_0, and on it |ω_{i-1}| changes at most by the factor e^{3M²}, because D_{i-1} ≤ 3M²K^{i-1}. So in all cases the rest contributes at most O(1/K) ∫_J dk/|ω_{i-1}|.

By iteration ∫_J dk/|ω_m| ≤ q^m|J|. So |ω_m| ≥ q^{-m/2} outside a set of energies of measure 2πq^{m/2}, and there ‖P‖ ≥ (τ/√2)|ω_m| ≥ (τ/√2)q^{-m/2}.

**Conclusion.** With η = q^{m/4}, claim (\*) gives R_E(x+K^m) ≥ (τ/6) q^{-m/4} R_E(x) outside a set of measure 2πq^{m/2} + 16q^{m/4}. This is Proposition 4.2 in (-2,2). For |E| > 2 one uses (\*) with a = x + K^{m-1} in place of x, ‖A_bS^L‖ ≥ e^{γ_0L}/M and η = e^{-γ_0L/4}, and one loss bound between x and a.

### 6.2 Proposition 5.1 with arithmetic and geometric means, without truncated logarithms

Let r_j = R_E(x_j)/R_E(b_j) for 1 ≤ j ≤ J and s_j = R_E(b_j)/R_E(x_{j+1}) for 0 ≤ j ≤ J. In the notation of the paper X_j = -log r_j and Y_j = -log s_j. Let C be a constant that depends only on I.

1. By the proof of Corollary 3.2, ∫_I r_j² dE ≤ 2π and ∫_I s_j² dE ≤ 2π + |I|.
2. By Proposition 4.2, r_j ≤ e^{-cm} on I outside a set of measure e^{-cm}. With 1 and the Cauchy-Schwarz inequality, ∫_I r_j dE ≤ |I|e^{-cm} + (2πe^{-cm})^{1/2} ≤ Ce^{-cm/2}. Also ∫_I s_j dE ≤ C. So ∫_I (r_js_j)^{1/2} dE ≤ Ce^{-cm/4}.
3. The geometric mean of the numbers (r_js_j)^{1/2}, 1 ≤ j ≤ J, is at most their arithmetic mean. The integral of the latter over I is at most Ce^{-cm/4}. So outside a set of measure Ce^{-cm/8} the geometric mean is at most e^{-cm/8}. This means that Σ_{j=1}^J (X_j + Y_j) ≥ Jcm/4.
4. Y_0 ≥ -Jcm/8 outside a set of measure 2πe^{-Jcm/4} ≤ 2πe^{-cm/4}.

So log R_E(N) ≥ Jcm/8 ≥ J ≥ N exp(-Λ^m) for cm ≥ 8, outside a set of measure at most e^{-cm/9} for large m. With m_j = ⌈(18/c) log(j+1)⌉ the rest of Section 6 works as before.

### 6.3 Theorem 3 without the theorem of del Rio, Makarov and Simon

Let A_0 = H_{t_0} have no absolutely continuous spectrum, let μ_0 be its spectral measure for δ_1, and let A_s = A_0 + s⟨δ_1,·⟩δ_1. Put G(E) = ∫(y-E)^{-2} dμ_0(y) and F(E) = ∫(y-E)^{-1} dμ_0(y). I quote only the theorem of Aronszajn and Donoghue: for s ≠ 0 the number E is an eigenvalue of A_s if and only if G(E) < ∞ and F(E) = -1/s. By (7.4) the support of μ_0 contains [-2,2].

1. The set K_n = {E ∈ [-2+1/n, 2-1/n] : G(E) ≤ n} is closed by Fatou's lemma. It has no interior. Indeed, if an interval J is contained in K_n, then μ_0(E-h, E+h) ≤ nh² for E ∈ J. We cover J by O(1/h) such intervals and get μ_0(J) = 0, a contradiction.
2. On K_n the function F is Lipschitz with constant n. For E < E' in K_n we have F(E') - F(E) = (E'-E) ∫ dμ_0(y)/((y-E)(y-E')). The integrand is negative only for E < y < E'. As μ_0 is not a point mass, there are h_0 > 0 and c > 0 such that the part outside [E,E'] is at least 2c if E'-E < h_0. Let K_{n,j} be the closed set of all E ∈ K_n with ∫_{|y-E|<1/j} (y-E)^{-2} dμ_0(y) ≤ c. For E, E' ∈ K_{n,j} with E'-E < 1/j the part over (E,E') is at least -c by the Cauchy-Schwarz inequality. So F is strictly increasing on every compact piece of K_{n,j} of diameter less than min(h_0, 1/j). Moreover K_n is the union of the K_{n,j}.
3. A homeomorphic image in R of a compact set without interior is compact without interior. So the numbers s ≠ 0 for which A_s has an eigenvalue in (-2,2) form a countable union of nowhere dense sets that are closed in R∖{0}. Hence the complement contains a dense G_δ set.

No A_s has absolutely continuous spectrum, and (-2,2) ⊂ σ(A_s) by (7.4). This is Theorem 3. (It would not be enough to say that F maps null sets to null sets, because K_n can have positive measure.)

### 6.4 Own counting for Lemma 7.1

Let A = K^m. By Chebyshev's estimates there are A distinct primes in (A, CA log A]. We choose one of them, p_j, for every j ∈ {1,...,A} that is not a power K^i, and we require x ≡ -j mod p_j². For p ≤ 4m we require x ≡ 0 mod p² if p ∤ K and x ≡ 1 mod p² if p | K. The modulus Q satisfies log Q = O(A log A) = O(mK^m log K).

No p² with p | Q divides a number x + K^i. In the residue class modulo Q the proportion of the x for which some x + K^i is divisible by p² with p ∤ Q is at most m Σ_{p>4m} p^{-2} ≤ 1/4, up to O(m√N) exceptions. So for log N ≥ C log Q there are at least N/(2Q) good x ≤ N, and they have distances at least Q > A. This is condition (P). It even shows that Λ_K = CK log K is enough. Only κ would change.

## 7. Numerical tests (evidence, not proof)

Two programs with their outputs are in `checks/paper-audit-2/`; the file `README.md` there says which of the following tests they contain.

- **Lemma 3.1:** the integral divided by π is 1 up to 10^{-6} in 7 random cases. Corollary 3.2 holds in 18 cases.
- **Lemma 4.1:** in 20000 adversarial products the left side is at least 1.64 times the right side.
- **Lemma 4.3:** the mean of |U_v|^{-2} is 1, and Φ(1) = 0.9450.
- **Lemma 4.4:** for K = 4 to 1000 and m up to 12 the integral is close to its expected size q_0^m(k_2-k_1) and below πq^m. This holds also for K far below the K_0 of the proof.
- **Proposition 4.2** for one barrier with K = 12, m = 1, 2, 3, 4, random signs, and μ(1),...,μ(60) in front. The set of all E ∈ [-1.8,1.8] without growth has the measure 1.38, 1.18, 0.99, 0.89 for λ = 1, and 1.05, 0.73, 0.49, 0.36 for λ = 2. It decreases as expected. With a random potential in front the result is similar.
- **Claim (\*)** for 8 potentials and 5 values of η: the measure is at most 0.06·16η.
- **6.2:** for 12 barriers the exponential moments are below the bounds.
- **An explicit barrier of μ** (exact factorisations): K = 4, m = 2, x = 439008350045341. Here x+4 = 5·149·589272953081 and x+16 = 661·30697·21635921, so μ = -1 at both places. The other fourteen numbers x+j, 1 ≤ j ≤ 16, are divisible by the squares of 7, 13, 2, 3, 23, 2, 29, 5, 17, 2, 11, 19, 3, 2 (in the order of j). I do not claim that this x is the smallest one.

## 8. Sources

**Opened, and the cited place confirmed:** [B] (except F1), [BG] p. 836, [R] Theorem 1.1, [Kr] Theorem 4.1, [D] Theorem 9 and (4), [DMS] Corollary 4.2, Theorem 5.1 and p. 60, [LS98] Theorems 1.1 and 2.1 and pp. 514, 519, 520, [SZ] Theorem 4.1 and credits, [FL] Proposition 1.2(3) and Appendix A, [LS99] (3.12), (3.13) and Theorems 8.1-8.3, [S07] Theorem 2.1 and (2.7), [SW] Theorem 2, [DSS] Corollary 3.2, [GJMS] Lemma A.1, [KLS] Theorem 1.7, [Z] Theorems 4.1 and 6.3, [DK] Corollary 1, [R97] introduction (preprint mp_arc 97-19), [R98] Theorem 2.1 and pp. 200-202, [Kr11] Theorem 1.2, Remark 1.4 and p. 110, [St] Theorems 1 and 2 and introduction, [M] Theorems 1 and 2, [GHLM] Theorem 1.5(b) and p. 119, [MZ] Theorem III, [C] Lemma II.2, [S] Theorem 1.8.

**Only in part:** [R98] in the OCR text that the journal archive offers. [C] and [St] in the text that the journal page returned. Only the abstracts of [G], [B00] and [KMPV].

**Not read, because I found no open source:** [G90], [GMT], [K86], [K89], [KMP90], [KMP92]. The paper says that it knows them only through reviews or quotations.

**Added:** Cellarosi and Sinai, arXiv:1112.4691v2.

## 9. Comparison with the old note and its two audits

- Both old audits say VALID WITH MINOR FIXES and report no gap. I agree with them on the mathematics.
- The changes of the writer are correct. Examples: Lemma 4.1 no longer needs a lower bound for s, m_0 does not depend on K, and (7.4) holds for every t.
- The statements in "Provenance" on what comes from which report are right.
- The error F1 was in the old note and in the second old audit.
- Derivations 6.1 (Boole) and 6.2 (arithmetic and geometric means) are in neither of the old reports.

## 10. Formal remarks

- This audit was made by an AI agent. No human has checked it.
