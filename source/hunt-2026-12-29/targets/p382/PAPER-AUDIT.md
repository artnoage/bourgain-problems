# Audit of p382, "Uniform exponential mixing for convex cocompact congruence subgroups of SL_2(Z), for all moduli"

**Object.** `p382-uniform-exponential-mixing-all-moduli.tex` (sha256 a58c5b1188c3a02e55b2b367715a520ec6ec163d60d0a74f2c09f5381bf4325a) and `.pdf` (sha256 4cc9d6c2491d89815e766a64cce5f6a92ee65b2537d5fa28b9239d22bf4a4ec0), 28 pages, dated 29 December 2026. The PDF has the same text as a fresh compile of the TeX file.

**Date of the audit.** 29 December 2026 (UTC).

**Numbering.** Statements and equations have the numbers of the PDF. "Line" means a line of the TeX file. Short names such as [OW16] are those of the paper.

---

**Added when the report was put here:** the report was written by an independent AI agent; no human has checked it. The changes F1, F3, F4, F5, F7 and the part of F6 on the abstract were made in the version of 30 December 2026, and for F9 the place of the second proof is now given. The text of F2 is shortened here.

---

## 1. Verdicts

| Object | Verdict |
|---|---|
| Theorem 1 (Haar measure) | **VALID** |
| Theorem 2 (Bowen-Margulis-Sullivan measure, "BMS measure" below) | **VALID** |
| Theorem 3 (congruence transfer operators) | **VALID** |
| The paper | **VALID WITH MINOR FIXES** |

I re-derived every step of Sections 2 to 10. I found no gap and no mathematical error in the proofs, so no repair of a proof is needed.

The fixes concern the text around the proofs:

* **F1 should be fixed before the paper is used.** The abstract claims more for the case δ > 1/2 than the paper supports.
* **F2 is recommended.** A remark on published proofs does not name the places it is about.
* F3 to F5 are trivial. F6 to F9 are optional.

Theorem 1 is the statement asked for on the problem sheet: [OW16, Theorem 1.1] for all q coprime to a fixed integer, without the square-free condition.

The proofs depend on results quoted from [BV12] and [OW16]. I checked their statements and hypotheses at the sources (Section 6). Section 8 says which proofs I did not check.

---

## 2. Findings

I inserted the corrected texts of F1 to F8 into a scratch copy of the paper. It compiles without undefined references. The originals were not changed.

### F1. The claim on δ > 1/2 (minor, should be fixed)

**Place.** Abstract, line 92. Section 1.3, line 146. Section 1.4(i), line 159.

**What is wrong.**

* The abstract says as a fact, for both measures: "If the critical exponent δ of Γ is larger than 1/2, then the result can be deduced from known theorems." Section 1.3 says that this deduction has not been seen in writing. Its sketch covers only Haar measure. I checked the sketch, and it is sound, also for odd functions.
* For the BMS measure the paper gives no argument and no reference for a constant that is polynomial in q. The sources do not give it either. [EO21, Corollary 1.3] states uniform exponents for square-free q and says nothing on how the constant for the BMS measure depends on q.
* The step from a spectral gap to both asymptotic formulas was carried out by Mohammadi and Oh. They are not cited.
* "The new case is δ ≤ 1/2" lacks the "as far as we know" of the introduction.

**Seriousness.** Minor. No proof uses the claim.

**Corrected text.** In the abstract, replace the two sentences by

```latex
If the critical exponent $\de$ of $\Ga$ is larger than $\frac12$, then the result for Haar measure can be deduced from known theorems, as we indicate in the introduction. As far as we know, the case $\de\le\frac12$ is new.
```

In Section 1.3, replace "The same is true for our theorems." by "The same is true for Theorem~\ref{thm:haar}." After "We have not seen this deduction written out." insert

```latex
The step from a spectral gap to the asymptotic formula for Haar measure, and from there to exponential mixing for the Bowen--Margulis--Sullivan measure, was carried out by Mohammadi and Oh \cite[Theorems~1.4 and~1.6]{MO15}; see also \cite[Theorems~1.1 and~1.2]{EO21}. For the Bowen--Margulis--Sullivan measure we have not checked how the constant in this step depends on $q$.
```

In Section 1.4(i), replace the second sentence by

```latex
For Haar measure, the part that does not follow from known theorems is the case $\de\le\frac12$.
```

New reference:

```latex
\bibitem[MO15]{MO15} A.~Mohammadi and H.~Oh, \emph{Matrix coefficients, counting and primes for orbits of geometrically finite groups}, J. Eur. Math. Soc. (JEMS) \textbf{17} (2015), no.~4, 837--897; arXiv:1208.4139v5. We use the numbering of the arXiv version.
```

### F2. Remark 11.3(a) does not say where it applies (minor, recommended)

The remark is correct. The referee recommends naming the places in two other papers that it is about, and saying that the theorems of these papers are not affected. The remark was left general, because nothing in this paper depends on it.

### F3. Where the square-free condition occurs (trivial)

**Place.** Section 11.2, line 1176: "Apart from the statements of the theorems, the condition occurs only in [OW16, Section 4]". It also occurs in the statement of [OW16, Proposition 5.5].

**Corrected text.** "Apart from the statements of the theorems and of \cite[Proposition~5.5]{OW16}, which is deduced from \cite[Theorem~2.15]{OW16}, the condition occurs only in \cite[Section~4]{OW16}, for bounded $b$."

### F4. Place of a quotation (trivial)

**Place.** Section 1.1, line 112. The sentence "We expect analogous arguments …" is quoted correctly. It stands at the end of Section 1 of [BKM15], and that section has the title "Statements".

**Corrected text.** "write at the end of Section 1" instead of "write at the end of the introduction".

### F5. Why −e is not in Γ(q) (trivial)

**Place.** Section 1.2, line 143: "If q > 1 is coprime to q_0, then −e ∉ Γ(q)". This needs that q_0 is even, which one sees only in (8.1). For an odd q_0 the value q = 2 would be an exception.

**Corrected text.** "Since $q_0$ is even by \eqref{eq:q0}, we have $-e\notin\Ga(q)$ if $q>1$ is coprime to $q_0$, and so there are functions …"

### Optional changes

* **F6. Title and abstract.** The title says "for all moduli"; the theorems need q coprime to q_0. Section 1.5 says this clearly, and titles in this field use the same short form, so I do not count it as an error. A strict title would end with "without the square-free condition". In the abstract the letter q_0 stands for the integer of Oh and Winter and also for ours, which may be larger. Better: "We write out a proof for all $q$ coprime to a fixed integer".
* **F7. Section 1.4(iii), line 161.** The passage from the BMS measure to Haar measure is that of [OW16, Section 5.2], as Section 1.6 says. In the list of new points this should be said too: "A detailed version of the passage of \cite[Section~5.2]{OW16} from the Bowen--Margulis--Sullivan measure to Haar measure, in which all constants are uniform under translation by $\Ga$, and therefore in $q$".
* **F8. Remark at the end of Section 3, line 432.** The proof of [OW16, Proposition 3.16] also uses that the sets X_{i,j} are pairwise disjoint. This needs that σ^{n_1} is injective on U_0 ∩ Û, which [OW16, Lemma 3.8] does not state. It is not a gap: the source has it (Stoyanov, arXiv:0810.1126v4, Lemma 4.5). One sentence could be added: "The proof of \cite[Proposition~3.16]{OW16} also uses that $\hsi^{n_1}$ is injective on $U_0\cap\hU$; this is part of the construction in the paper of Stoyanov (arXiv:0810.1126v4, Lemma~4.5)."
* **F9. Section 1.6, "A second proof", line 182.** The reader cannot check this sentence. Give the place (`source/hunt-2026-12-29/targets/p382/SECOND-PROOF.md` in the repository) or delete it. That file is not part of this audit.

### Records, not the paper

* **M11 and M12 do not exist.** Section 4 of `CHECK.md` lists M1 to M10 and a paragraph "Other changes". Both copies that I found are identical. I compared `RESULT.md` with the paper myself and found no other mathematical change, only short added explanations. So the count "twelve" is an error in the records.
* `CHECK.md` gives the date 30 December 2026; the audited file has 29 December. The later build copy differs from the audited file only in the date.

---

## 3. The points named in the request

### 3.1 From the BMS measure to Haar measure (Section 10): correct, constants uniform

* The leaf measures (10.1) do not depend on the base point, so γ ∈ Γ carries the measure on gN^± to the measure on γgN^±. I recomputed (10.2) to (10.5).
* No double counting from ±e: the sets PN^+ and N^+AN^- consist of the matrices with positive lower right entry and with positive upper left entry. So g and −g are never both in the chart, and the coordinates are unique.
* Every constant is uniform under z → γz:
  * Z^± is Γ-invariant, so its bounds on ΓQ_1 come from the compact set Q_1.
  * C_K in (10.7) is unchanged, because conjugation by γ_1 preserves the number of elements.
  * The measure ϱ_z on P is unchanged by (10.5).
  * C¹ norms are taken with left-invariant fields, so the coordinates (p,n) → zpn cost the same constant for every z.
* Counting (10.14): each interval I_γ has δ-leaf measure at least C^{-1}e^{−δt}, all of them lie in {|s| ≤ 5s_0}, and a point lies in at most C_K of them. So the number of γ is at most Ce^{δt}, for all t ≥ 0 and all translates.
* Step 2 uses (10.4) with exponents (δ,1) and (δ,δ); the factor e^{δv} is the same in both. The masses agree: m^BMS(Ψ′) = m^BR(Ψ) and m^BMS(Φ′) = m^{BR_*}(Φ).
* There are at most J²q⁶ pairs of boxes. Theorem 1 follows with η = min(η_\*, 1) and exponent C_\* + 6.

### 3.2 Functions that are odd under −e: covered

The proof stays on SL_2(R) and on the full group G_q. The three critical places are correct.

1. The injectivity radius includes −e, and d(g,−g) = d(e,−e) > 0. So the cocycle has values in SL_2(Z) with signs, and it is constant on R_i ∩ P^{-1}R_j.
2. The gap (4.1) holds on all of L²_0(G_q).
3. Lemma 10 includes representations in which −1 acts as −1.

The bound (F3) also holds with signs, since prescribing the sign only removes words.

### 3.3 Return sets and generators (Section 4): the gap is uniform

* **Which sets occur.** In (5.6) the operator A_j contains only products g_W for the pair (y_j,z_j). So only the k² sets S(y,z) occur, and one generating set of Γ. They are fixed before q is chosen.
* **Zariski density is proved for each of them.** Suppose that ⟨S_n(y,z)⟩ is not Zariski dense. Then it lies in an algebraic group of dimension at most 2, so it is virtually solvable. The image of Γ in PSL_2(Z) is a free group without parabolic elements, so the image of ⟨S_n(y,z)⟩ is cyclic. A comparison of matrix norms then shows that g_W takes at most C′n values. By (F2) and (F3) it takes at least c·e^{δn·inf τ} values. Both constants are independent of (y,z), so one n_0 works for all pairs.
* **Theorem of Bourgain and Varjú.** It needs a finite symmetric set that generates a Zariski dense subgroup of SL_d(Z). It gives one expansion constant for all q, and an integer such that the reduction is onto for all q coprime to it. The smallest of finitely many constants and the product q_2 of finitely many integers give (4.1) for all q coprime to q_2.
* **Lemma 6** (edges to displacement) is correct: median, layer cake formula, each edge counted at least twice, factor 1/√2 for complex functions. It does no harm if some elements of S(y,z) agree modulo q, because edges are pairs of different vertices.

### 3.4 Decoupling of the windows (Section 5): correct, no circular choice

* The factorisation (5.3) has r′(n_0+1) + r′(ℓ−n_0−1) + 1 = r+1 factors, in the right order.
* After the change of weights, ω_j depends only on W_j, F_j and F_{j+1}. The error is at most κ_ℓ for each block.
* The contraction factor is ρ_0 = (1 − ε_0²/(2K_0²k^{2n_0}))^{1/2} with K_0 = e^{2n_0M+L′}. It does not depend on ℓ. So ℓ may be chosen after ρ_0.
* The comparison (5.5) is used only for ℓ¹ and ℓ² norms of positive measures. This is the point of F2, and here it is done correctly.
* With r′ ≥ 3 log q/(2|log ρ_0|) one gets ρ_0^{r′} ≤ |G_q|^{−1/2}, and the loss is e^{2r′κ_ℓ} ≤ Cq^{1/10}.

### 3.5 Dimension of new representations (Lemma 10): correct for all q coprime to q_0

* V splits as a tensor product over the prime powers p^r of q. By Lemma 9(c), K = ker(G_{p^r} → G_{p^{r−1}}) fixes no non-zero vector of V_p.
* The normal subgroup generated by u(p^{r−1}) is K. I recomputed the two conjugation formulas in sl_2(F_p). So a character of order p^r of the group {u(s)} occurs, and its orbit under diag(a,a^{−1}) has p^{r−1}(p−1)/2 elements.
* (p−1)³ ≥ 8p² for p ≥ 11 (1000 ≥ 968 for p = 11). Hence dim V ≥ q^{2/3}, also for q with many prime factors.
* **Powers of small primes.** By (8.1), q_0 is divisible by every prime p ≤ max(q_1, 11). So neither q nor any divisor d of q used in Section 8 contains a small prime, to any power. For the other primes the proof works for every exponent r ≥ 1.

### 3.6 Trace argument (Lemma 11): correct

T_μ consists of right translations, so every eigenspace of T_μ*T_μ on E_q^q is invariant under left translations and has dimension at least q^{2/3}. The trace on L²(G_q) is |G_q|·‖μ‖_2². With Proposition 8 the norm is at most Cq^{1/10−1/3} = Cq^{−7/30}. The constant C_5 is absorbed by q_1 = C_5^{30}, which gives q^{−1/5}.

### 3.7 The range |b| > 1 (Section 3): correct

* Theorem B is quoted as in [OW16, Theorem 3.3]. It holds for every normal subgroup of finite index, with constants and operators that do not depend on the subgroup.
* In Lemma 4 the cone condition holds with h_0 = 2‖H‖\_{D,b}, because Lip_D(H) ≤ (1+|b|)‖H‖\_{D,b} ≤ |b|h_0. Induction gives (1−ε′)^{j/2}. The exponents that are not multiples of N cost a constant.
* I also read the proof of [OW16, Theorem 3.3]. Its constants work for all |b| > 1.
* The proof of [OW16, Lemma 3.19] does need the detail that the paper adds: the index i must be the same on the whole set. The remark in the paper settles this completely. I re-derived the equivalence of the two inequalities and the condition μ(K+1) ≤ 1 − cos θ. For this step Stoyanov's paper only refers to earlier papers (end of the proof of Lemma 5.10), so the remark is useful.

---

## 4. The changed places M1 to M10

| No. | Content | Check | Result |
|---|---|---|---|
| M1 | Lemma 4 from [OW16, Theorem 3.3] alone; remark on Lemma 3.19 | See 3.7 | OK |
| M2 | (2.9) only for points of the core | x and u lie on one leaf of N^-, and so do P(x) and P(u). All displacements are small, so a_{τ(u)−τ(x)} lies in N^- and τ(u) = τ(x). The core has full measure, and (9.1), (9.2) and (9.11) use nothing else | OK |
| M3 | Injectivity radius with −e; all powers Tr^m, m ≥ m_0, positive; ρ_1 < 1 | See 3.2. If Tr^{m_0} is positive, then Tr has no zero row, so all later powers are positive. ρ_1 < 1 is Lemma 3.2 in Stoyanov's paper | OK |
| M4 | Complex functions; comparison of norms | All formulas are bilinear. d ≤ D and max(1,\|b\|) ≤ 1+\|b\| give ‖H‖\_{D,b} ≤ ‖H‖\_{1,b} | OK |
| M5 | Normalisation of the densities | A factor κ changes m^BR and m^{BR_*} by κ and m^BMS by κ². The main term in Theorem 1 does not change | OK |
| M6 | (9.3) as definition of ν_u for all u | It agrees with the conditional measures for almost all u. The denominators are bounded below, because y^- runs through a neighbourhood of z_i^- in the limit set. This gives (9.4) | OK |
| M7 | Multiplicity for K_2 and K_3; leaf integrals of \|Ψ′\|; derivatives of Ξ | See 3.1. Ξ is Γ-invariant and positive on ΓQ, so the bounds follow by compactness | OK |
| M8 | Lemma 9(c) in full | e_q is the product of the commuting projections 1 − Π_{q/p}; reduction maps G_q(d′) onto G_d(d′) | OK |
| M9 | Explicit constants in Lemmas 4, 5 and Corollary 7; q_1 ≥ 2 | Recomputed | OK |
| M10 | (9.7) from (2.17) | f^{(0)} − ξτ = f^{(a)} + log λ_a + ibτ for ξ = a − ib, and γ → γc_n(u′)^{−1} | OK |

---

## 5. The remaining steps

| Step | What I verified | Result |
|---|---|---|
| (2.1) to (2.3) | Matrix computations; (2.2) by integration along a curve | OK |
| (2.4) to (2.8) | Invariance of the four measures; names as in [OW16]; total mass [Γ:Γ(q)] | OK |
| Coding, (2.10) to (2.12) | The points jx are the preimages of x; D ≤ C·d_θ for x_0 = x_0′; the cocycle is a function of two letters | OK |
| (F1), (F2) | With w = h_a/h_0 the sum is at most sup w/inf w, and it is 1 for a = 0 | OK |
| (F3) | [OW16, Lemma 4.13]; and an independent proof, see below | OK |
| (2.17) to (2.20) | (2.18) is the n-th power and is the operator of [OW16] | OK |
| Lemma 9(a), (b) | The product of two kernels is G_q(gcd(d,d′)); telescoping sum for each prime | OK |
| Proposition 12 | Splitting βα; φ_β stays in E_q^q; sum of the B_β at most e^{L′}kC_1; in the Lipschitz part the complex weights stay inside the measure μ′_β | OK |
| Corollary 13, Section 8 | Iteration in E_q^q; factor \|G_q(d)\|^{1/2} on both sides; at most q divisors; total factor q^{6/5} | OK |
| (9.1), (9.2) | Shift by c_n(u); covering with fibre G_q | OK |
| Proposition 14 | The restricted function ρ is continuous; transform (9.6), (9.7); decay (1+\|b\|)^{−2}; inversion; shift to Re ξ = −a_1/2; small t by the trivial bound | OK |
| Lipschitz bound before (9.9) | If u, u′ have no common cylinder of length 1, then D(u,u′) = diam Û_i ≥ C^{−1} | OK |
| Section 9.3 | Invariant part by Theorem C; contraction (9.11) along N^-; the function ψ_0 has fibre sum 0 | OK |

**Independent proof of (F3).** For given y, x and v at most k words α of length n satisfy c_{n+1}(yαx) = v. Indeed, let i be the first letter of α and u′ = αx. Then c_n(αx) = c(y,i)^{−1}v is known. The lifts satisfy (ũ′)^+ = c_n(u′)·x̃^+, and the map w → w^+ is injective on the leaf that contains the lift of U_i. So i determines u′, and u′ determines α. Each term of the sum is at most (sup h_0/inf h_0)e^{−δn·inf τ}. This gives (F3) with C_2 = k·sup h_0/inf h_0, signs included, without the shadow lemma.

---

## 6. Quoted theorems at their sources

### 6.1 Results that the proofs use

| Result | Source | Hypotheses | Where the paper verifies them | Result of the check |
|---|---|---|---|---|
| Theorem A | [BV12, Theorem 1] | S finite and symmetric in SL_d(Z), generates a Zariski dense subgroup | Lemma 5 and Corollary 7, for each of the finitely many sets | Quoted word for word. It covers all q |
| Theorem B | [OW16, Theorem 3.3] | Γ′ normal of finite index; \|b\| > 1; h ∈ K_{E\|b\|}, and (h,H) satisfies (3.1) | Lemma 4 | As in the source |
| Theorem C | [OW16, Theorem 1.5], q = 1 | C¹ functions with compact support on Γ\G | Section 9.3 | As in the source. The value q = 1 is allowed there: it is square-free and coprime to every integer |
| Markov section, coding, suspension | [OW16, Sections 2.1 to 2.5, Theorem 2.8, Lemma 2.14] | Section small compared with the injectivity radius of Γ | Section 2.3, with −e included | As in the source |
| Invariance (2.17) | [OW16, Theorem 2.11] | Potential −δτ, Lipschitz for d_θ | Section 2.4 | Follows from the eigenmeasure for the eigenvalue 1 |
| Diameters of cylinders | [OW16, (3.2), Lemma 3.5] | None | Section 2.3 | As in the source |
| τ is Lipschitz | [OW16, (3.5)] | Both points in one cylinder of length 1 | Before (9.9); other pairs are treated separately | Used only where it holds |
| (F3) | [OW16, Lemma 4.13] | Stated for Γ without signs | After (F3) | Correct; see also Section 5 |

Theorems B and C go back to Stoyanov. The paper names him but does not cite his text. I read the statements in arXiv:0810.1126v4 and the steps that Oh and Winter use. His hypotheses hold here: the flow is a contact flow, and its stable and unstable laminations are one-dimensional (Corollary 1.2). His Corollary 1.5 gives Theorem C.

### 6.2 Other works

| Source and version read | What I compared | Result |
|---|---|---|
| Oh-Winter, arXiv:1410.4401v3 | All other cited places: Theorems 1.1, 2.15, 3.1, 5.8; Lemmas 3.17, 3.19, 4.7, 4.11, 5.4; Propositions 4.18, 4.20; Definitions 2.1, 2.2, 2.5; the cited equations; Remark 1.2; the remark at the end of the introduction | Numbers and quotations are right |
| Magee-Oh-Winter with appendix, arXiv:1601.03705v3, and the printed version | Theorems 1, 4; Propositions 39, 42, 45; Lemmas 40, 44; Theorem 41; Corollary 43; (A.20), (A.22) | As described. The weights in Lemma 40 are the corrected ones, also in print. There is no theorem on resonances and no sentence "We expect …". For Corollary 43 see F2 |
| Bourgain-Kontorovich-Magee, arXiv:1507.07993v1 | Theorem 1.1, Lemma 2.21, the quoted sentence | As described; see F4 |
| Magee, arXiv:1609.05500v4 | Theorems 1.4(C), 3.5; Propositions 5.8, 6.1; Lemmas 5.9, 5.10 | As described |
| Sarkar, arXiv:2006.07787v2, 1903.00825v2, 2108.00545v3, 2606.18674v1, and the thesis | The cited theorems and remarks; Lemmas 7.1, 9.4, 9.7, 9.8, 10.3; Definition 8.1, Corollary 8.4 | As described; for Lemma 9.7 see F2 |
| [BGS11], [EO21], [CM25], [KS13], [Soa24], [Zha26], [Oh26], in the versions of the bibliography | The cited statements | As described. For [EO21] see F1 |

All 17 entries of the bibliography are correct (Crossref, arXiv records, and the author's page for the thesis).

The remarks 11.3(a) to (h) are correct. The paper does not claim that a published theorem is wrong, and I agree with that.

---

## 7. Abstract and introduction

| Statement | Assessment |
|---|---|
| Oh and Winter proved the result for square-free q coprime to a fixed integer | Correct |
| The restriction comes from the ℓ²-flattening lemma; both quotations from [OW16] | Correct, word for word |
| "It was expected, and it has been announced several times" | Fair: [OW16], [BKM15], [Sar19], [Sar22] (for n ≠ 3), [Sar26], and a footnote in [EO21] |
| "As far as we know, no such proof has been written out for convex cocompact Γ" | Fair. My search found no earlier written proof |
| Case δ > 1/2 | Too strong for the BMS measure; Mohammadi and Oh are missing: F1 |
| Theorems 1, 2, 3 are Theorems 1.1, 1.5, 2.15 of [OW16] without "square free" | Correct |
| Odd functions; three places where PSL_2(R) would lose them | Correct; for the first sentence see F5 |
| [MOW19, Theorem 4] is the closest refereed predecessor of Theorem 3; Theorem 2 can "likely" be deduced from it | Fair, marked as an inference |
| Teichmüller flow (Magee), other groups (Sarkar), resonances ([BKM15], [Soa24]) | Correct. The limits of each source are stated |
| "What is new", (i) to (iv) | Fair with F1 and F7. The strategy for bounded frequencies is credited to its authors |
| "What stays open" | Correct |
| "Idea of the proof" and "What we quote" | Correct. The list of quoted results is complete |
| "They are unrefereed and have not been checked by a human" | This audit does not change that: it was also made by an AI system |

---

## 8. Limits of this audit

* **Proofs not checked:** the theorem of Bourgain and Varjú; Theorem C, that is, [OW16, Theorem 1.5] for q = 1 and Stoyanov's Corollary 1.5; and some preparations in Stoyanov's paper (Lemmas 4.4 and 4.6, Proposition 6.1, Theorem 7.1). The results of Ratner, Bowen and Bowen-Ruelle on Markov sections are quoted through [OW16].
* **Not read:** the papers of Button and of He and de Saxcé. The paper mentions them only through other sources.
* **Not seen:** the printed version of [OW16]. All numbers refer to arXiv version 3.
* **One download was blocked:** the PDF of Sarkar's thesis on the library server showed a browser check. I did not try again. I used the open copy that is linked on the author's page.
* **Computation:** the paper uses none. As a control of formulas I ran a script (`sanity_checks.py`, output in `sanity_checks.txt`). It tests the coordinate and Busemann formulas of Sections 2, 9 and 10, the algebra in Lemma 10, and the index conventions of (2.18), (5.3), (5.5), (5.6), (7.1) and Lemma 11 on a small artificial subshift. All 22 checks pass. No verdict rests on them.
* I did not assess explicit constants and did not try to improve the result.
