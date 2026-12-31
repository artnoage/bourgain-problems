*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version of `NOTE-EVERY-BOUNDARY-CONDITION.md` (now in three files), Sections 3.6, 3.7, 4 and 6 to 8, the credits and the logic of the whole text. The verdict is VALID WITH MINOR FIXES for the part as a whole; no gap and nothing invalid was found, and no proof had to be changed. F1 to F13 and F15 are carried out in the published version, F14 on the sheet of the problem; the remark of F9 is stated there for all centres $`z`$ for which $`2z`$ is an integer. In the published version [CrS] is the paper of Craig and Simon, and [CS] that of Cellarosi and Sinai. Sections 4 and 5 contain second derivations of Theorem 4.2(b) and of the first assertion of Proposition 3.12(a); nobody else has checked these two sections. Line numbers refer to the audited version. There Section 1 begins in line 21, Section 2 in line 49 (2.1: 54, 2.2: 76, 2.3: 122, 2.4: 141), Section 3 in line 163 (3.1: 175, 3.2: 202, 3.3: 226, 3.4: 242, 3.5: 310, 3.6: 374, 3.7: 395), Section 4 in line 473, Section 5 in line 534, Section 6 in line 591, Section 7 in line 613 and Section 8 in line 637. sha256 of the original report: c8ea6f0dd444cb82cac3f2b2f96280902446888a4e25f7158489c36393eec485.*

# Audit 3 of "Moebius Schroedinger operators II": Sections 3.6, 3.7, 4 and 6 to 8, the credits, the logic of the whole

Auditor: an AI agent (Grok Bot using Grok Build), not involved in writing the text. 31 December 2026 (UTC). Audited: Sections 3.6, 3.7, 4, 6, 7, 8; the proposed text for the sheet of the problem ("sheet text"); the credits; the logic of the whole.

Object: the audited version of `NOTE-EVERY-BOUNDARY-CONDITION.md`, 106527 bytes, sha256 `23f8bfbed7c8a43650d631de401c9a86e1379070e9aebee46ac479a16ce562a4`; a proposal for the text on the sheet of Problem P258, 2076 bytes, sha256 `e2db466f957491ff2cc4b518852b44d92ae769cfe9fd1b6aea7bd034f78d661e`. I checked both hashes. "l. 378" means line 378 of the audited version. The note "version 1" and the paper were taken as given; I checked that they are quoted correctly.

## 1. Verdict

**The part as a whole: VALID WITH MINOR FIXES.** I found no gap and nothing invalid. No proof has to be changed. All fixes concern formulations, references and credits. Bourgain's question (the condition ψ(0)=0) is correctly said to stay open.

| Statement | Verdict | Findings (Section 3) |
|---|---|---|
| Proposition 3.12(a) | VALID WITH MINOR FIXES | F1: say which form of Chowla's conjecture is meant and why it gives the limit measure |
| Proposition 3.12(b) | VALID | |
| Last paragraph of 3.6 (what is known without hypothesis) | VALID | |
| Proposition 3.13 | VALID | |
| Remark "one free value at any place" | VALID WITH MINOR FIXES | F2, F3 |
| Proposition 3.14(a), (b), (c) | VALID | |
| Corollary 3.15(a), (b), last sentence | VALID | |
| Proposition 3.16(a), (b) | VALID | F6 (credit), F11 (an explaining sentence is advisable) |
| Theorem 4.1 | VALID | F7 (credit) |
| Theorem 4.2(a), (b), (c) | VALID | F5 (credit) |
| Remarks (1), (2) of Section 4 | VALID | |
| Section 6 | VALID WITH MINOR FIXES | F10 |
| Section 7 | VALID WITH MINOR FIXES | F4–F9, F13 |
| Section 8 | VALID WITH MINOR FIXES | F13 |
| Sheet text | VALID WITH MINOR FIXES | F14 |
| Logic of the whole | VALID | |
| **Part as a whole** | **VALID WITH MINOR FIXES** | |

The heuristic paragraph and the numerical illustration at the end of 3.7 are marked as such and are not used. I reproduced the numbers.

To be fixed before publication: F4, F5, F6 (three missing credits for statements or arguments close to Theorem 3.1(a), Theorem 4.2(b) and Proposition 3.16(b)); F10 (a sentence in Section 1 which can be read as a claim that is not proved); F3 (the word "generic" is wrong); F1; F14 (sheet).

## 2. Answers to seven groups of questions, (a) to (g)

**(a) Proposition 3.12.** The proof uses only that the Chowla measure ν is a limit measure of λμ. This follows from Chowla's conjecture with ordinary averages and factors μ², and also from the other usual forms (F1). The lower bound holds for every real E and is uniform in E: the energy enters only through π(U_{−E}), which commutes with B, so q does not depend on E, and q<1. Part (b) uses (Ch), which is stated completely, in ordinary averages with factors μ². (Ch) gives d_TV=O(log log N/log N) for words of length ⌈C log log N⌉ and every C, hence (F'), and (b) follows with (a) and the remark at the end of 3.5.

**(b) Section 3.7.** V_1 differs from λμ only at n=1, belongs to the class of Theorem 2 for ε<|λ|, and has purely singular continuous spectrum in (−2,2). The resonances exist for infinitely many centres, because for every r the set of centres has positive density. They are exact: the potentials coincide on the boxes, so the eigenvalues of the box [1,r] are exactly eigenvalues of [z−r,z+r]. The length r(z) is at most C(log z)⁴. The logic of Proposition 3.16 is right, and nothing more is claimed than is proved: the text says explicitly that the type of the spectrum for t=0 is not decided.

**(c) Section 4.** The reduction to two half lines is right, also at the sites 0 and 1, where the half-line equations are not required. "Outside of a set of Hausdorff dimension at most 1" is proved, and by (c) the exceptional set has dimension exactly 1. "For every (t_0,t_1)" in (a) is right for μ²(|n|). The case t_0=t_1=0 is indeed at least as difficult as the half line with t=0: the odd functions form a reducing subspace on which the operator is the half-line operator with ψ(0)=0.

**(d) Section 6.** The list is right. One open point should be added (F10).

**(e) Section 7.** No theorem is quoted in a stronger form than in its source. Three close sources are missing (F4, F5, F6) and three smaller credits (F7, F8, F9). I found no paper up to December 2026 that contains Theorem 3.3, Theorem 4.2 or Propositions 3.6, 3.8, 3.14, 3.16 for these potentials.

**(f) Sheet.** Every sentence agrees with the theorems, up to the points in F14, where a corrected text is given.

**(g) Public file.** The text contains no private file name. The note and the paper to which it refers are in the public repository. The correspondence table (l. 10–12), "(9.1)", "(9.2)", "Section 9.1" and "remark (ii) at the end of Section 6" of the paper are right.

## 3. Findings

Seriousness: A = should be fixed before publication; B = small; C = optional. No finding touches the truth of a numbered statement.

**F1 (A). The form of Chowla's conjecture.** Place: l. 378; also l. 30, 170, 200, 598 and line 4 of the sheet. The conjecture is not stated, and no reason or reference is given why it makes ν a limit measure. The assertion is right for every usual form:
- Exponents i_s∈{1,2}, not all 2, and ordinary averages: the identities in the remark of Section 2.4, for fixed n, and Lemma 2.3 give P_{N,n}→ν_n.
- The conjecture for the Liouville function implies the first form.
- Products of μ at distinct shifts without factors μ² are also enough. For g(n)=∏\_{i∈T}μ(n+i) and large |h| the product g(n)g(n+h) is again such a product, so van der Corput's inequality gives Σ_{n≤N}g(n)e(nθ)=o(N) for every θ, and μ² is a limit in mean of periodic functions.
- Logarithmic averages: ν is still a limit measure along a subsequence, because ν is ergodic. This is all that (a) needs.

*Text to add in 2.4 or 3.6:* "Chowla's conjecture means here: Σ_{n≤N}μ^{i_0}(n)μ^{i_1}(n+a_1)⋯μ^{i_r}(n+a_r)=o(N) for all 1≤a_1<…<a_r and i_s∈{1,2}, not all equal to 2 (el Abdalaoui, Kułaga-Przymus, Lemańczyk, de la Rue, arXiv:1410.1673v3, (3), p. 3). By the remark in Section 2.4 this is equivalent to the statement that ν is the only limit measure of λμ. The conjecture for the Liouville function implies it (Corollary 6.6, p. 36, there). For (a) the logarithmically averaged form is sufficient, since then ν is a limit measure along a subsequence (Gomilko, Kwietniak, Lemańczyk, arXiv:1710.07049v1, Corollary 2.2, p. 4)."

**F2 (B). The null set in the Remark on one free value.** Place: l. 408–409. The null set 𝒩 is defined only by the hypotheses of Lemma 7, but the asserted decay "as in Theorem 4" also needs (1.3). *Corrected:* "Let 𝒩 be the null set of Section 4 of version 1 for V; outside of it the hypotheses of Lemma 7 and (1.3) hold."

**F3 (A). The word "generic".** Place: l. 410, "one arbitrarily small generic change of one value of λμ … gives localization". In the usual (Baire) sense this is false: by the theorem of Gordon and of del Rio, Makarov and Simon localization fails for a dense G_δ set of s. In [DJLS, p. 153] a "Baire generic perturbation of the potential at a single point" is the one that destroys localization. *Corrected:* "So a change of one value of λμ, at an arbitrary place, by s gives localization for the condition ψ(0)=0 for Lebesgue almost every s, hence for arbitrarily small s; for other arbitrarily small s (at the place 1) it does not."

**F4 (A). Missing credit for Theorem 3.1(a).** Place: l. 177–179, 217, 621. The deterministic version, for an arbitrary half-line Jacobi matrix and the density of states along an arbitrary sequence N_j, is in print: A. Poltoratski, C. Remling, *Reflectionless Herglotz functions and Jacobi matrices*, Comm. Math. Phys. 288 (2009), no. 3, 1007–1021, arXiv:0805.4439v1, Theorem 4.2, p. 24 (with Proposition 4.1, p. 23, and the Thouless formula along the sequence, Corollary 3.3, p. 21). They call it "a deterministic version" of [Si, Theorem 1.16]. Only the identification of their exponent with L_ν has to be added. The text makes no false claim of novelty, but it does not name the closest source. *Corrected (l. 621):* "Theorem 3.1(a) is known up to the formulation: for almost every member of an ergodic family it is Simon's theorem [Si, Theorem 1.16], for an arbitrary half-line Jacobi matrix and the density of states along a sequence it is a theorem of Poltoratski and Remling [PR, Theorem 4.2]." One may add that Goldsheid and Sodin (arXiv:2211.03864v3, footnote 1, p. 5, and Corollary 1.13, p. 7) point out that the proof in [Si] asserts a limit where the argument gives only the lim sup, and that the theorem is valid as stated. The present text uses the lim sup, which is correct.

**F5 (A). Missing credit for Theorem 4.2(b).** Place: l. 632, where the estimate of the dimension of the exceptional set of pairs is called new. An estimate of the same type is known: C. Liaw, S. Treil, A. Volberg, *Dimension of the exceptional set in the Aronszajn–Donoghue theorem for finite rank perturbations*, Int. Math. Res. Not. 2022, no. 5, 3297–3307, arXiv:2005.05797v2, Theorem 0.1, p. 2, and Theorem 1.3, p. 3: for rank d perturbations and a given singular measure the exceptional set of Hermitian d×d parameters has dimension at most d²−1. Theorem 4.2(b) is not contained in it, because it concerns a set 𝒳 of dimension 0 in place of one singular measure, and diagonal parameters in place of all Hermitian ones. But their method applies and gives a second proof (Section 4 below). *Corrected:* "… and the estimate of the dimension of the exceptional set of pairs in Theorem 4.2(b). It is a two-parameter version of [DJLS, Theorem 5.2]; an estimate of the same type, for a given singular measure in place of the set 𝒳, is due to Liaw, Treil and Volberg [LTV, Theorem 0.1]."

**F6 (A). Missing credit for the argument of Proposition 3.16(b).** Place: l. 460–462 and l. 629, where Proposition 3.16 is called new. The core of the proof is a known argument of Halperin: copies of an exponentially decaying eigenfunction at all places where the potential repeats a word give many eigenvalues in a very small interval, hence a lower bound for the density of states which excludes Hölder continuity. A rigorous version is in B. Simon, M. Taylor, *Harmonic analysis on SL(2,R) and smoothness of the density of states in the one-dimensional Anderson model*, Comm. Math. Phys. 101 (1985), 1–19, Appendix 3 "A Theorem of Halperin", Theorem A.3.1 and Lemma A.3.2, p. 16–17. New is that for μ² the words around 0 are repeated with the subexponential frequency e^{−9√r}, so that *every* Hölder exponent is excluded, and the conclusion for the boundary condition. *Add at l. 629:* "The counting argument in the proof of Proposition 3.16(b) is that of Halperin, see [ST, Appendix 3]."

**F7 (B). Credit for the scheme of Theorem 4.1.** Place: l. 632, "is standard", without a reference. The scheme (fix all values of the potential except those at 0 and 1, use the good behaviour at +∞ and −∞ for almost every E, conclude for almost every pair of values) is the proof of Theorem 3 in B. Simon, *Localization in general one dimensional random systems, I. Jacobi matrices*, Comm. Math. Phys. 102 (1985), 327–336, p. 331. *Add:* "(compare B. Simon …, proof of Theorem 3, p. 331)".

**F8 (B). Random potentials.** Place: l. 372 and 627. For independent identically distributed matrices the statement on the dimension of the exceptional energies is older than [GK]: A. Gorodetski, V. Kleptsyn, *Parametric Furstenberg theorem on random products of SL(2,ℝ) matrices*, Adv. Math. 378 (2021), 107522, arXiv:1809.00416v2, Theorem 1.6, p. 5. [GK, Theorem 1.12] is the non-stationary version. A sharper form with gauge functions is I. Goldsheid, S. Sodin, *Sets of non-Lyapunov behaviour for scalar and matrix Schrödinger cocycles*, Int. Math. Res. Not. 2024, no. 9, 7421–7444, arXiv:2211.03864v3, Theorem 4, p. 5. *Corrected (l. 372):* "… is due to Gorodetski and Kleptsyn (Adv. Math. 378 (2021), 107522, Theorem 1.6, for identically distributed, and [GK, Theorem 1.12] for non-stationary potentials)."

**F9 (B). Reflection symmetries.** Place: 3.7. Symmetric pieces of the potential around centres z_j→∞ are a known reason for the absence of eigenvalues, and a reader will ask whether this applies for t=0. It does not. *Suggested remark after Proposition 3.16:* "An operator on the whole line has no eigenvalue if its potential is symmetric around centres z_j→∞ up to an error e^{−Bz_j} with a sufficiently large B (S. Jitomirskaya, B. Simon, Comm. Math. Phys. 165 (1994), 201–205, Theorem 2.2, p. 203), or, for potentials with finitely many values, if there are symmetric pieces with centres z_j whose length divided by e^{Bz_j} tends to ∞ (A. Hof, O. Knill, B. Simon, Comm. Math. Phys. 174 (1995), 149–159, Theorem 5.1, p. 154). This does not apply to μ²(|n|): if μ²(z+n)=μ²(z−n) for 1≤n≤l, l<z, then l=O(√z(log z)²). Indeed, let p be the smallest prime with p²∤2z, so p=O(log z). There are at least l/p²−1 numbers n≤l with n≡−z mod p². For these μ²(z−n)=μ²(z+n)=0, and p² does not divide z−n≡2z; so z−n is divisible by q² for a prime q≠p, q≤√z, and as in the proof of Proposition 3.14(b) 0.54 l/p²≤1+√z." (Proposition 3.14(b) itself bounds r(z), where the piece must also agree with the one around 0.)

**F10 (A). What is not decided for a given t.** Place: l. 23. "It [version 1] does not decide for any given t whether H_t has pure point spectrum … Here we prove the following." This suggests that the new text decides it for given t. It does not: for a given t it proves only bounds for the size of a set which carries ρ_t.
- *Add after the sentence:* "The present text does not decide this for a given t either; for a given t it bounds the size of a set which carries the spectral measure."
- *Add to "Not proved here" in Section 6 as item 7:* "For no explicitly given t it is decided whether H_t has pure point spectrum, also for λμ²; in particular we do not know whether 0∈𝒯_exc."
- Because of the title and the file name ("every boundary condition"), add in Section 1: "Pure point spectrum for every t is false (Proposition 3); 'every boundary condition' refers to the statements on the spectral measure."
- In the same sentence "this decay is not exponential" should be "this bound is weaker than exponential decay". For λμ² the decay is in fact exponential for almost every t, by Theorem 3.3(c); for λμ it is not known.

**F11 (C). Meaning of "exceptional" in Proposition 3.16.** Place: l. 447–450, 464. For any single t_0 for which H_{t_0} has pure point spectrum there is trivially a set which is a null set for ρ_{t_0} and carries ρ_t for all t≠t_0, namely the complement of the set of eigenvalues of H_{t_0}. So the content of the proposition is that 𝒟∖𝒳 is defined without a boundary condition. The text says this. Two additions would help, because "exceptional" can also be confused with 𝒯_exc: "In other words: the set 𝒯′ of all t with ρ_t(ℝ∖(𝒟∖𝒳))>0 has dimension 0 and contains 0. This does not say that 0 belongs to the smaller set 𝒯_exc={t: ρ_t(𝒳)>0}."

**F12 (C). Two phrases in the heuristic parts of 3.7.** L. 412: "one has to exclude" → "the usual proofs exclude"; nothing is proved about other methods. L. 470: the bound e^{−Cl²} for the resultant holds for most λ for *one given* pair of boxes; for all pairs up to distance z one loses a factor of the order log z in the exponent. This does not change the conclusion.

**F13 (B). References.**
- [SZ]: "Theorems 3.1–3.3" (l. 619, 665) are the numbers of the preprint. In the printed paper Theorem 3.3 of the preprint is Theorem 3.8 (p. 554), and 3.3 is a lemma. Write "Theorems 3.1, 3.2 and 3.8 (3.3 in the preprint), 4.1, 4.2".
- The Mirsky measure and the Chowla measure are used by name without a source. Add Cellarosi and Sinai (J. Eur. Math. Soc. 15 (2013), 1343–1374, arXiv:1112.4691), as in the paper, and el Abdalaoui et al. (F1). In the paper the label [CS] means Cellarosi–Sinai, here it means Craig–Simon; [CrS] would avoid confusion.
- Printed data to add: [Si] Inverse Probl. Imaging 1 (2007), no. 4, 713–772; [LP] J. Spectr. Theory 12 (2022), no. 3, 1255–1293; [S] CRM Proc. Lecture Notes 8 (1995), 109–149; title of [G]: *Pure point spectrum under 1-parameter perturbations and instability of Anderson localization*.
- The printed data given in Section 8 (volume, year, pages) agree with Crossref. I could not compare the inner pages 84 and 87–88 of [GK].
- L. 615: "new as far as I know" → "new as far as we know", as in the rest of the text.

**F14 (A). Sheet text**, sentence by sentence:
- Line 1: the file name must be `NOTE-EVERY-BOUNDARY-CONDITION.md`. The heading "every boundary condition" can be read as localization for every t.
- Line 2: "decays exactly like exp(−L(E)n)" says more than Theorem 3.3(c), which gives exp(−(L(E)+o(1))n).
- Line 3: right; c depends on the eigenfunction and on the proportion of exceptional scales.
- Line 4: right for every usual form of the conjecture (F1). "The same result as for λμ²" is right: capacity 0 implies dimension 0, and (b) gives the rest.
- Lines 5 and 6: right.
- Line 7: right; the word "it" in the last clause is unclear, and one should add that this does not decide the type of the spectrum.
- Line 8: right.

*Corrected text of lines 1, 2, 3 and 7 (lines 4, 5, 6 and 8 unchanged):*

> **P258, second text (31 December 2026): spectral measures for every boundary condition, exponential decay, whole line.** Full text: `NOTE-EVERY-BOUNDARY-CONDITION.md`; it continues `NOTE-ALMOST-EVERY-BOUNDARY-CONDITION.md` (pure point spectrum of Δ+λμ for almost every boundary condition ψ(0)=tψ(1)). Written by an AI agent, not refereed, no human has checked it.
>
> **New, potential λμ², every λ≠0:** for *every* t, in particular for ψ(0)=0, the spectral measure is carried by a set of Hausdorff dimension 0. For all t outside a set of dimension 0 the spectrum is pure point, and every eigenfunction decays with the exact exponential rate L(E)>0, the Lyapunov exponent at its eigenvalue E.
>
> **New, potential λμ, no hypothesis:** for almost every t every eigenfunction is ≤ e^{−cn} at most scales n (in the logarithmic measure, along a sequence of lengths N; c>0 depends on the eigenfunction and on the proportion of exceptional scales one allows; at all scales only the weaker bound of the first text is known).
>
> **Obstacle for ψ(0)=0:** for λμ² this condition is exceptional for every λ≠0. Its spectral measure is carried by energies where the density of states is not Hölder continuous or the transfer matrices do not grow at the exact exponential rate; for all t outside a set of dimension 0 the spectral measure is carried by the other energies. This does not decide whether the spectrum for ψ(0)=0 is pure point.

**F15 (C). Public file.** Nothing private was found. The header of version 1 names its audits; the header here should do the same after the fixes are made.

## 4. Second derivation of Theorem 4.2(b)

This proof does not use (E6). It follows the method of Liaw, Treil and Volberg (slicing by lines), with an estimate for sets of dimension 0. It is complete.

Let 𝒳, ρ^{(0)}, ρ^{(1)} be as in the text, dim 𝒳=0, and S={(t_0,t_1): ρ^{(0)}\_{t_0,t_1}(𝒳)+ρ^{(1)}\_{t_0,t_1}(𝒳)>0}, a Borel set. As in the text, outside of S the operator has pure point spectrum with the asserted decay. We show dim S≤1.

*Step 1: every line with positive direction meets S in a set of dimension 0.* Let (a_0,a_1)∈ℝ², b_0,b_1>0, b=max(b_0,b_1), H_s=H_{a_0+sb_0,a_1+sb_1}, and let 𝓑:ℂ²→ℓ²(ℤ) be given by 𝓑e_i=√b_i δ_i. Then H_s=H_0+s𝓑𝓑\*. For z=E+iε put F_s=𝓑\*(H_s−z)^{−1}𝓑. The resolvent equation gives F_s=F_0−sF_0F_s. Since 𝓑 is injective, Im F_0 is positive definite, so F_0 is invertible, and F_s=(s−G)^{−1} with G=−F_0^{−1}. For w∈ℂ², v=F_0w and R=(H_0−z)^{−1}:

⟨v,(Im G)v⟩ = ⟨w,(Im F_0)w⟩ = ε‖R𝓑w‖² ≥ (ε/b)‖𝓑\*R𝓑w‖² = (ε/b)‖v‖².

So the two eigenvalues g_i=p_i+iq_i of G satisfy q_i≥ε/b. Let μ_s=b_0ρ^{(0)}+b_1ρ^{(1)} at the point with parameter s. Since tr F_s(z)=∫dμ_s(x)/(x−z),

μ_s([E−ε,E+ε]) ≤ 2ε Im tr F_s(E+iε) = 2ε Σ_{i=1,2} q_i/((s−p_i)²+q_i²).

Let 0<β<1 and let τ be a measure on ℝ with τ([x−r,x+r])≤r^β for all x and r. Because q/((s−p)²+q²)≤min(1/q, 1/(2|s−p|)), we get ∫q/((s−p)²+q²)dτ(s) ≤ ∫\_0^{1/q}(2h)^{−β}dh ≤ q^{β−1}/(1−β). Hence

∫μ_s([E−ε,E+ε])dτ(s) ≤ (4b^{1−β}/(1−β)) ε^β for all E∈ℝ, ε>0.

As ℋ^β(𝒳)=0, coverings of 𝒳 by intervals give ∫μ_s(𝒳)dτ(s)=0. If the set of all s with μ_s(𝒳)>0 had positive dimension, Frostman's lemma would give such a τ≠0 on a compact subset of it, for some β∈(0,1), a contradiction.

*Step 2: slicing.* Suppose dim S>1. Take 1<σ<dim S and a compact K⊂S with 0<ℋ^σ(K)<∞. By Marstrand's theorem (in the form of [LTV, Lemma 1.1, p. 2]) dim(K∩(x+ℝθ))≥σ−1>0 for almost every x∈K and almost every direction θ. The directions with two positive components have positive measure. This contradicts Step 1. ∎

*Remarks.* (i) Horizontal and vertical lines are not covered by Step 1, and must not be: for even W and t_1=0 the odd part of the operator does not depend on t_0. This agrees with Theorem 4.2(c). (ii) The proof of (E6) in the text is right, but can be shortened: from Im F≤min(1/ε, 1/|t_0−p(t_1)|) and τ(|t_0−p(t_1)|≤δ)≤C'δ^β one gets ∫Im F dτ≤∫\_0^{1/ε}C'h^{−β}dh=C'ε^{β−1}/(1−β), without the double dyadic decomposition.

## 5. Second derivation of the first assertion of Proposition 3.12(a)

This proof uses no unitary representation and no operator norm. It gives inf_E L_ν(E)>0 without a value of the constant.

*Setting.* Let λ≠0. Let η=(η_j)\_{j∈ℤ} have the two-sided Mirsky law, let ε=(ε_j)\_{j∈ℤ} be independent signs, independent of η, ω=(η,ε), and let T be the shift. The Mirsky measure is a factor of the translation by 1 on ∏\_pℤ/p²ℤ, hence ergodic, and T is ergodic on the product with the Bernoulli shift. Let A(ω)=A_E(λη_1ε_1), A_E(v)=(E−v, −1; 1, 0), and L(E)=L_ν(E). A *family* is a measurable map η↦κ_η into the probability measures on P¹. It is *stationary* if E(A(ω)κ_η | η)=κ_{Tη}, and *deterministic* if A(ω)κ_η=κ_{Tη} almost surely. Stationary families exist by the Markov–Kakutani theorem, for the cocycle and for the inverse cocycle.

*(1) There is no deterministic family.* If η_1=1, both signs occur, so κ_{Tη} is invariant under A_E(λ)A_E(−λ)^{−1}=U_{2λ}, and κ_{Tη}=δ_{[e_1]}. If η_1=η_2=1, which has probability ∏\_p(1−2/p²)>0, then in the same way κ_{T²η}=δ_{[e_1]}; but κ_{T²η} is also the image of δ_{[e_1]} under A_E(±λ), that is δ_{[(E∓λ,1)]}. This is a contradiction.

*(2) Lemma.* Let κ be stationary and S_n(ω)=A(T^{−1}ω)A(T^{−2}ω)⋯A(T^{−n}ω). Suppose that for every 𝒲 with P(𝒲)>0 and almost every ω∈𝒲 there is R<∞ such that ‖S_n(ω)‖≤R and T^{−n}ω∈𝒲 for infinitely many n. Then κ is deterministic.
Proof. With respect to 𝒢_n=σ(η,ε_0,…,ε_{−n+1}) the sequence Z_n=S_n(ω)κ_{T^{−n}η} is a bounded martingale. So it converges almost surely, to a limit κ_ω, and A(ω)κ_ω=κ_{Tω}. Let d be a metric for weak convergence, D(ω)=d(A(T^{−1}ω)κ_{T^{−1}η}, κ_η) and p(η)=E(D|η). Since Z_n=S_nκ_{T^{−n}η} and Z_{n+1}=S_nA(T^{−n−1}ω)κ_{T^{−n−1}η} have the same limit, and S_n^{−1} is uniformly continuous on the probability measures as long as ‖S_n‖≤R, we have 1{‖S_n‖≤R}D(T^{−n}ω)→0 almost surely. D(T^{−n}ω) depends on η and on ε_{−n} only, so its conditional expectation given 𝒢_n is p(T^{−n}η), and Hunt's lemma gives 1{‖S_n‖≤R}p(T^{−n}η)→0 almost surely, for every R∈ℕ. If p were not 0 almost surely, 𝒲={p>δ} would have positive measure for some δ>0, in contradiction to the hypothesis. So D=0 almost surely. ∎

*(3) L(E)>0 for every E.* Suppose L(E)=0. Let κ be a stationary family for the cocycle, with limit κ_ω, and let κ'\_ω be the corresponding limit for a stationary family of the inverse cocycle. κ_ω depends only on η and ε_j, j≤0; κ'\_ω only on η and ε_j, j≥1; both are equivariant.
(i) Suppose there is an equivariant ω↦ρ_ω, A(ω)ρ_ω=ρ_{Tω}, whose atoms have mass <½ almost surely. Then for almost every ω there is δ(ω)>0 such that arcs of length ≤δ(ω) have ρ_ω-mass ≤½−δ(ω). If ρ and gρ both have this property with the same δ, then ‖g‖≤R(δ), because a matrix with large norm maps the complement of a short arc into a short arc. By Poincaré's recurrence theorem on 𝒲∩{δ(ω)≥1/j}, j=1,2,…, the hypothesis of (2) holds. So κ is deterministic, in contradiction to (1).
(ii) Otherwise κ_ω and κ'\_ω have atoms of mass ≥½ almost surely. Let F(ω), F'(ω) be the sets of these atoms; they have one or two points and are equivariant. If F=F' almost surely, then, as F and F' are conditionally independent given η, F is a function of η, and the uniform distribution on F is a deterministic family, a contradiction. So F≠F' almost surely, by ergodicity. If F∪F' has at least three points, the uniform distribution on it has atoms of mass ≤⅓, and (i) applies. If F∪F' has two points, then F or F' has one point only, so both points are equivariant lines g_1(ω)≠g_2(ω). Let s_i(n) be the logarithm of the factor by which S_n(ω) changes the length of vectors in g_i(T^{−n}ω). As L(E)=0, s_1(n)=o(n), and s_1(n) is a Birkhoff sum of a bounded function for T^{−1}. Such sums are recurrent: for every 𝒲' with P(𝒲')>0 and almost every ω∈𝒲' we have |s_1(n)|≤1 and T^{−n}ω∈𝒲' for infinitely many n. (Otherwise there are n_0 and a set 𝒱⊂𝒲' of positive measure such that the values of the sum at every n_0-th visit to 𝒱 have mutual distances >1. The number of these visits up to N is at least cN, which is not compatible with s_1(n)=o(n).) Apply this to 𝒲'=𝒲∩{angle between g_1 and g_2 at least θ_0}, θ_0=1,½,⅓,… Since det S_n=1, bounded s_1(n) and angles ≥θ_0 at both ends give bounded s_2(n) and bounded ‖S_n‖. So the hypothesis of (2) holds again, a contradiction to (1).

*(4) inf_E L(E)>0.* Let s(ω) be the contracted direction of the cocycle at E, which exists because L(E)>0, and let θ_η be its law given η. We have θ_η=E(A(ω)^{−1}θ_{Tη}|η), because s(Tω) does not depend on ε_1. So the largest mass M(η) of an atom of θ_η satisfies M(η)≤M(Tη), hence M is constant. If M>0, the finite sets of the atoms of mass M are mapped to each other for both signs, and their uniform distributions form a deterministic family, a contradiction. So θ_η has no atoms. For every stationary family κ it follows that κ_η({s(ω)})=0 almost surely, hence ∫∫E(log|A(ω)x|/|x| | η)dκ_η(x)dm(η)=L(E), where m is the law of η. If E_k→E and κ^{(k)} is stationary for E_k, then every weak limit is stationary for E, and the integrals converge. So L is continuous. It is positive by (3), and L(E)≥log 2 for |E|≥|λ|+3, since then |ψ(n+1)|≥2|ψ(n)| is preserved by the recursion. So inf_E L(E)>0. ∎

## 6. What I derived again

- **3.12.** (a) A(v)=U_vA(0) and A(0)=U_{−E}R; the mean over the two signs is Bπ(A(0))Bπ(A(0)), with norm ‖Bπ(R)B‖=q; the compactness argument for q<1; ⟨π(M)1,1⟩≥1/‖M‖ and Jensen's inequality; E S_n=⌊n/2⌋∏\_p(1−2/p²). (b) Σ_w|…|≤4^n(log N)^{−A}, at most (log N)^{2C−A} for large N.
- **3.13 and the Remark.** The choice of small t from the dense set of Proposition 3; ρ^{s,n_0}=q²ρ^s, spectral averaging, at most n_0−1 exceptional energies.
- **3.14.** (a) The exponent is 4 log 4+3=8.545…<9; there are at most 2r excluded residues mod p². (b) 0.54 r/p²≤2√r gives r≤13.72p⁴. (c) The odd extension solves the equation also at z and at the ends of the box.
- **3.15.** The Weyl sequence; the point 1 is not in the support of φ^z, so t plays no role; half-line operators have simple spectrum, so a point of the essential spectrum is an accumulation point; for the Chowla measure the word has positive probability and occurs infinitely often.
- **3.16.** ℝ∖𝒟 is a Borel set of dimension 0; the number of disjoint φ^z; the dimension argument for the eigenvalues in [E−ρ,E+ρ]; the passage N→∞ for closed intervals; r is of the order log(1/ρ). The lower bound does not contradict the log-Hölder continuity of k, which holds for every density of states.
- **4.1.** All four steps, in particular the one-sided reductions (no equation at n=0 and n=1 is used), Fubini's theorem, cyclicity of {δ_0,δ_1}, and the 2×2 density matrix.
- **4.2.** (a); (b) with (E6): p(t_1) has three monotone pieces, the covering by C_T/δ discs, the double sum; (c) with the cyclic subspace of δ_0. Remarks (1), (2).
- **Upstream.** I read Sections 1, 2, 3.1–3.5 and 5 twice and derived again the statements on which my part depends: Lemmas 2.3, 3.4, 3.5, Proposition 3.6, Lemma 3.7, Proposition 3.8, Lemmas 3.9–3.11, Theorem 3.3 and the remark at the end of 3.5. I found no error.
- **Order of the proofs.** It is not circular: Lemma 3.4 gives 3.1(a); Theorem 2.1(a) and Step 1 of the proof of Theorem 2.2 give 3.1(b); Lemma 3.5 gives 3.2; 3.6, 3.7 and 3.8 give 3.3(a); 3.9, 3.10 and 3.11 give 3.3(b), (c); 3.12 uses 3.1(a), the methods of 3.7 and 3.8 and the remark at the end of 3.5; 3.14 uses only Lemma 2.3 and the random model of 3.8; 3.15 uses 3.14 and 3.3(c); 3.16 uses 3.14, 3.15, 3.6, 3.9 and 3.3(b), (c); Section 4 uses version 1, Theorem 2.2, Theorem 3.3 and the method of 3.9.

## 7. Attempts to break the statements numerically (not proofs)

- Illustration in 3.7, with my own program (Sturm sequences, λ=3, N=2·10⁷): t=0, E=1.628535: 0.00747, 0.00437, 0.00205, 0.00128, 0.00111; t=0.37, E=4.615515: 0.00705, 0, 0, 0, 0. Agrees with the text.
- Proposition 3.14, all z≤4·10⁸: the density of {4|z, r(z)≥r} is about e^{−1.6√r} for r≤60, well above e^{−9√r}. The last three records are r(z)=120 at z=15302700, 156 at z=325502100 and 164 at z=378422100, far below (log z)⁴; these three values I checked also by trial division. No violation of r≤14p⁴ for z≤2·10⁷. (c) was checked exactly in ℤ[λ][E] for z=4, 36, 216, 900.
- F9: the largest half-length of a symmetric piece of μ² around some z≤4·10⁸ is 178, at z=55411650.
- Proposition 3.12: on a grid of 121 energies the smallest exponent of the Chowla model is about 0.017, 0.064, 0.23, 0.33 for λ=½, 1, 2, 3; λμ itself gives the same. Lower approximations of q are 0.975, 0.911, 0.858, 0.811, so the proved bound is at most 0.004, 0.015, 0.025, 0.034: consistent.
- Section 4: the Schur complement formulas and the identities in Section 4 of this report hold to 10^{−14}; the integral in (E6) scales as asserted in a test case.

## 8. Sources

*Read at the quoted place; content and number agree:* [B, Theorems 1, 2, (2.8)]; [DMS, Theorem 3, p. 60]; [Si, Theorem 1.16, p. 11, proof on p. 40, Theorem A.7, p. 54]; [DJLS, Theorem 5.2, Remark 2, Lemmas 5.3, 5.4, Theorem 7.4]; [Go, Theorem 4.1, (20)–(27), Lemma 4.3, comment 1 in 4.2]; [LP, Theorems 2.3, 6.2]; [LMV, Theorem 2]; [MRT, Theorem 1.3]; [D, Theorem 9]; [CS, Theorem 4.2]; [LS99, Theorems 8.1–8.3]; [SVW, Theorem 4.5, Corollary 4.7]; [SZ, Theorems 4.1, 4.2] in both versions; [JL, Corollary 4.3] in the authors' preprint; [GK, Theorems 1.4, 1.12] in arXiv:2403.15970v1. The new references in F1 and F4–F9 were also read at the quoted places, in the arXiv version where one is named, otherwise in the printed version on Simon's page.

*Not read:* the printed version of [GK] (the server of the AMS refused the file); the printed version of [JL]; [S, Theorem 1.8] (my copy is an unreadable scan; the spectral averaging formula is elementary, and I derived it again); [K] (the text says itself that it was not opened); [G].

*Search for prior work up to December 2026* (arXiv, web, reference lists): beyond Bourgain's note and the numerical paper of Dal Negro et al. (arXiv:2208.10239, finite boxes with λμ) I found nothing on Schrödinger operators with the Moebius function, square-free or B-free numbers. Semantic Scholar lists no paper that cites arXiv:1012.5217, Crossref counts no citation of the printed version, and OpenAlex had reached its daily limit. So this search is not complete. L. Pastur and M. Shamis (arXiv:2612.35773, 21 December 2026, Markov and hidden Markov potentials) do not cover the Chowla measure, because its Mirsky factor is a translation.

## 9. Limits of this audit

Sections 1, 2, 5 and 3.1–3.5 belong to the other auditors; my reading of them does not replace theirs. Nobody else has checked the second derivations above. I did not look at reports or drafts of other readers.
