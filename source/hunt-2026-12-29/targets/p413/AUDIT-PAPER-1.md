*Report of an AI agent (Grok Bot using Grok Build), 30/31 December 2026, that had no part in writing the paper `papers/p413-localization-all-energies-two-interacting-quasiperiodic-particles.tex` or the text on which it is based. It is about the version of the paper before the corrections (51 pages, sha256 of the .tex `ee62d7623e17fdd33a9c1548ce221ff03b613fd704ab337ea457fecfc3b36756`); line numbers refer to that version. The findings F1 to F6 are carried out in the published version; one phrase of the text which this report proposes in F6 has another wording there. The credit in `INDEPENDENT-PROOF.md`, Section 9, is corrected, too. The programs are in `checks/paper-audit-1/`. No human has checked the paper or this report. sha256 of the original report: `cd51ed73d834244757af0b102e18fbdc6847bfdaadd07b75a4d3b349c7bbcc25`.*

# First audit of the paper "Localization at all energies for two interacting quasi-periodic particles": abstract, Sections 0 to 4, 7 and 8

**Object.** `p413-localization-all-energies-two-interacting-quasiperiodic-particles.tex`, 1744 lines, sha256 `ee62d7623e17fdd33a9c1548ce221ff03b613fd704ab337ea457fecfc3b36756` (checked), and the PDF with 51 pages. "l. n" is line n of the .tex. [BK] is arXiv:1811.09692v2 (24 December 2018), read in the TeX source. All other notation is that of the paper.

## 1. Verdict

**My part (abstract, Sections 0-4, 7, 8): VALID WITH MINOR FIXES.**

I found no gap and no mathematical error. The fixes concern a claim of novelty that is too strong, with missing credit (F6), the history in 0.3 (F1, F3), and one sentence in 7.2 whose reason is not the right one (F2). No estimate, no constant and no theorem changes. F6, F1 and F2 should be carried out before publication; F3, F4 and F5 are optional.

**Paper as a whole: VALID WITH MINOR FIXES.** Theorem 1 follows from my part and from one statement that is proved outside of it, Proposition 5.1 (in the strong form of l. 889-893: "strongly norm-good", "strongly good"). Sections 5, 6 and 9 are the subject of the other audit. In addition I checked the proofs in Sections 5, 6 and 9.1 in two complete passes, line by line, including the exponents and the order of the constants, and found no error (record in Section 6 below). I wrote no second derivation for these sections; for them the other audit has the greater weight.

How I worked. I read the whole paper once, then my part line by line several times, each time re-deriving the estimates from the text and not from my notes. (A last complete pass through Sections 1 to 4, after the report was written, found nothing new.) Only after the second of these readings did I open the original text and its two audits (Section 9 below). I wrote second derivations of the two steps that I consider most critical in my part (Proposition 3.6 and Lemma 7.3(b)), and a third one for the norm bound in Lemma 4.1. The numerical tests are in `checks/paper-audit-1/`; they are evidence, not proof.

| Statement | Verdict | "λ large" and constants depend on |
|---|---|---|
| Measure of Ω_φ (0.2) | VALID | nothing: 202a+5a ≤ 207a ≤ ε |
| Statement A, and the form in which it is used | VALID | C absolute, C_a on a |
| (S1)-(S5) | VALID | absolute |
| Lemmas 1.1, 1.2, 1.3, 1.4, 1.9 | VALID (1.4: source to be named, F6) | absolute |
| Lemma 1.5 | VALID | the family F |
| Lemma 1.6, formula (1.2), Lemma 1.7, approximants | VALID (1.6: source to be named, F6) | v |
| Lemma 1.8 | VALID | a, that is η, ε |
| Lemma 2.1, Proposition 2.2 | VALID | v, a |
| Lemma 2.3 | VALID | C absolute |
| Remark 2.4 | VALID; item 2 is never used (F4) | v, a |
| Lemmas 3.1, 3.2, 3.3, 3.4, 3.5 | VALID | v, a, and C in \|ζ_0\| ≤ Cλ |
| Proposition 3.6 | VALID | same |
| Lemmas 4.1, 4.2, Proposition 4.3, Lemma 4.4 | VALID (4.1: source of (4.2) to be named, F6) | same, and C in \|E\| ≤ Cλ |
| Lemma 7.2, Lemma 7.3(a), (7.2), Lemma 7.3(b) | VALID | "N large": exponents, C_M, ν |
| Proposition 7.1 | VALID WITH MINOR FIXES (F2), given Prop. 5.1(b) | "N large": also λ, φ, f, x = θ_1; not ω |
| Proposition 8.1 | VALID, given Prop. 5.1 and 7.1 | "N large": also ω, ψ |
| Proposition 8.1 ⇒ Theorem 1 | VALID | |
| Remark 8.2(a), (b) | VALID | |
| Theorem 1 | VALID, given Prop. 5.1 | λ_0 = λ_0(v,R,m,η,ε) |
| Abstract, 0.1, 0.2, 0.4-0.7, 0.9 (list of constants) | VALID (in 0.6 a credit is missing, F6) | |
| 0.3 (what was known) | VALID WITH MINOR FIXES (F1, F3) | |
| "Provenance", claim of novelty (l. 1718) | VALID WITH MINOR FIXES (F6) | |
| *Not my part, two passes:* Prop. 5.1, Lemmas 5.2-5.5, Prop. 5.6, Prop. 6.1, Lemmas 6.2, 6.3 | VALID | v, R, m, η, ε |
| *Not my part, two passes:* Lemma 9.1, Prop. 9.2 | VALID | |

## 2. Findings

Corrected texts for all findings except F4 came with this report. The order of the findings is not the order of their weight: F6 is the most important one.

**F1. l. 130 (0.3, "Delocalization"), incomplete report of [BK, Section 1].** The paper reports that Bourgain and Kachkovskiy announce some absolutely continuous spectrum near u for the interaction uδ_{n1,n2}, u ≫ λ, and suitable phase differences near 1/2. The sentence just before that one in [BK] is not mentioned: "One can show that, for fixed phase difference θ_1−θ_2 and large λ, the spectrum in the interval [u−4−4λ, u+4+4λ] is purely point, for a full measure set of frequencies ω." So in the regime u ≫ λ and near the excluded energy u, *localization* was announced before, without proof. This overlaps with Theorem 1 (f = uδ_0, m large, E near u). The sentence "We know of no published proof" (l. 126) and the claim of novelty for the energies in the non-interacting spectrum stay correct. *Seriousness:* no effect on the mathematics; minor, but a referee who knows [BK] will see it, so it should be fixed. The file [N1] (12.4) reports both halves of the announcement. *Corrected text,* at the end of the paragraph: "In the same section of [BK] it is also stated, without proof, that for a fixed phase difference and large λ the spectrum near u is purely point for almost every ω. So for u ≫ λ and for the energies near u, which are separated from the non-interacting spectrum, localization was announced before."

**F2. l. 1496 (7.2, Step 1), wrong reason for a true statement.** Printed: if Q_N(k) is not good at E_j(ω), "then (ω,y_1(ω)) ∈ S_κ by (5.0), because E_j(ω) is very close to an eigenvalue of the approximant". (5.0) compares good and 𝒴 at one and the same energy. Here one needs: not good at E_j ⇒ (y_1,ω,E') ∈ 𝒴 for a *different* energy E', the eigenvalue of the N^30-approximant. This does not follow from (5.0), but from the factors 1/2 in the definition of 𝒴: |E'−E_j| ≤ 2λe^{−N^60} changes the inverse by at most e^{−N²/3}, which is smaller than half of each threshold (e^{3N^b} and e^{−γ_N|q|} ≥ e^{−N^{3/2}}). *Seriousness:* one line, the statement is right. *Corrected text:* "then (ω,y_1(ω)) ∈ S_κ. Indeed, let E' be the eigenvalue of the N^30-approximant which corresponds to E_j(ω), so |E'−E_j(ω)| ≤ 2λe^{−N^60}. If (y_1(ω),ω,E') ∉ 𝒴, then Q_N(k) is good at E_j(ω). This follows like the second implication in (5.0): the factors 1/2 in the definition of 𝒴 leave room also for this change of the energy."

**F3. 0.3, a source is missing.** [BK, Section 1] names as its "second source of motivation" the numerical work of Frahm and Shepelyansky (Eur. Phys. J. B 88 (2015), 337; arXiv:1509.02788v2, read): for v = cos, equal phases (φ = 0), λ = 2.5 and some interactions they find delocalized pairs up to system size 10946. An expert will ask how this fits to Theorem 1. The answer is easy (λ ≥ λ_0 against λ = 2.5) and shows what the theorem says. *Seriousness:* completeness only. *Text,* at the end of 0.3: "*Numerical work.* One of the motivations of [BK] is the numerical work of K. M. Frahm and D. L. Shepelyansky [FS]. For v(x) = cos 2πx, φ = 0, λ = 2.5 and certain interactions they find pairs of particles which are delocalized, up to the largest system size 10946 that they reach. Theorem 1 says that for λ ≥ λ_0 and typical ω and θ_1 there are no such states; it says nothing about λ = 2.5." *Bibliography:* [FS] K. M. Frahm, D. L. Shepelyansky, "Freed by interaction kinetic states in the Harper model", Eur. Phys. J. B 88 (2015), no. 12, 337, arXiv:1509.02788v2.

**F4. l. 524 (Remark 2.4, item 2), superfluous.** The remark is correct, but nothing refers to it (the only reference to Remark 2.4 is l. 777, and it concerns item 1). In 7.2 the degree in the variables (ω,y,ζ,E) is discussed where it is needed. It can be deleted.

**F5. l. 7, cosmetic.** The comment says that the running head is kept in normal capitals; in the PDF it is "CURATED BY PAATA IVANISVILI". The author line on page 1 is as required. If the running head is to look the same, put `\markboth{...}{...}` after `\maketitle`.

**F6. l. 1718 ("Provenance"), also l. 150 and 152 (0.6), l. 307 (Lemma 1.4), l. 344 (before Lemma 1.6), l. 775 (after (4.2)): a claim of novelty that is too strong, and missing credit.** Printed: "As far as we know, the following is new: the comparison lemma (Lemma 1.1), the exclusion of flat resonances by normalized resultants (Section 3), the contour depending on the resonance set (Lemma 4.1), and the treatment of the crossing (Section 6)." I compared the four items with the literature and with [N1].

*Normalized resultants.* For differences of the eigenvalues at two phases (the case τ = −1, s = 1, e = 0 of the paper) this tool is known. I read the following places.

* L. H. Eliasson, *Discrete one-dimensional quasi-periodic Schrödinger operators with pure point spectrum*, Acta Math. 179 (1997), 153-196. Condition (C6), p. 166, bounds the θ-derivatives of the resultant u_Ω(x,θ) of the characteristic polynomials of a cluster at the phases θ+x and θ from below by β∏_{k,l∈Ω}‖x+(k−l)ω‖. On p. 182-183 u_Ω is divided by the product of these distances; the quotient is bounded because u_Ω(y,θ) = O(|y|^{#Ω}), and it is a product of such quotients of the preceding scale. In the case named above this is the normalized resultant of Section 3, and the product formula corresponds to (3.4).
* H. Cao, Y. Shi, Z. Zhang, arXiv:2603.07180v2 (13 April 2026), Hypothesis 4 (p. 29) and Proposition 2.39 (p. 39-42): the same tool in a multiscale analysis; the first scale is Proposition 2.18 (p. 23), with the lower bound δ_0‖φ‖^{|Ω|}.
* [N1], 17.4 (Lemma 17.3): the division z^{−d}𝒬(t,z), already for sums of energies and for reflections, with slope and detuning and with the value at z = 0. [N1], 22.6, gives the credit to Eliasson and to Cao, Shi and Zhang. The paper cites [N1], but it does not mention this.

Compared with the published literature the following stays new in Section 3, as far as I know: sums and reflections, a slope s' and an energy e' that vary along the line, the limit ε → 0 as a state of its own, and the descent for sets of given measure in place of lower bounds for derivatives.

*Contour.* The integral formula (4.2) is known, for instance M. Aizenman, S. Warzel, Comm. Math. Phys. 290 (2009), 903-934, formula (5.2) (read in arXiv:0809.3436v3). The point is the choice of the contour. I found no published source for it; but [N1], Lemma 18.1(b), has a contour with the same purpose (circles around short intervals that contain relevant eigenvalues of one particle and no relevant ones of the other). The construction in the paper is different (one curve that runs above or below the real axis according to 𝒵), and it gives the whole inverse matrix, not only one column.

*Comparison lemma.* Complex absorbing potentials −iW are a standard tool in the theory of resonances (P. Stefanov, Comm. Partial Differential Equations 30 (2005), 1843-1862, Section 1, read). Lemma 1.1 in its form, and absorption in a multiscale analysis, do not occur in [N1], and I found no source for them.

*Crossing.* [N1] has another argument (interlacing of zeros, Sections 8, 9, 21). For the argument by harmonic measure in Section 6 I found no source.

*Two smaller omissions.* Lemma 1.6(a), (b) for τ = 1 is [BK, Lemma 3.1], with the same proof, and [BK, Lemma 3.4] is a forerunner of (d). Lemma 1.4 is a variant of the Cartan estimate for matrices [BK, Proposition 10.1]. The paper does not say that these lemmas are new, but it should name the source.

*Seriousness:* no effect on any proof. But the sentence in l. 1718 is not correct as it stands, and an expert will notice it; it should be fixed before publication. *Corrected text,* l. 1718: "As far as we know, the following is new compared with the published literature: the comparison lemma (Lemma 1.1) and the use of absorption in a multiscale analysis, the exclusion of flat resonances by normalized resultants for sums of eigenvalues and for reflections (Section 3; for differences of the eigenvalues at two phases the tool is due to Eliasson [E], see 0.6), the contour depending on the resonance set (Lemma 4.1), and the treatment of the crossing (Section 6). The file [N1], which was written independently, contains a similar extension of the normalized resultants (Section 17) and a contour with the same purpose (Lemma 18.1); it treats the crossing by another argument." (That the author of the original text had not seen [N1] is said in "Provenance".) At the end of l. 152: "For the eigenvalues at two phases x and x+c of one particle (the case τ = −1, s = 1, e = 0) this tool is known: the division of the resultant of two clusters by the distances, and the passage to the next scale by factorization, are due to L. H. Eliasson [E, condition (C6), p. 166 and 182-183], and H. Cao, Y. Shi and Z. Zhang [CSZ, Hypothesis 4 and Proposition 2.39] use it in a multiscale analysis. Here we need it also for sums of eigenvalues and for reflections, with a slope and an energy which vary along the line. A similar extension is contained in [N1, Section 17]; the two were found independently." One sentence each for l. 150, 307, 344 and 775 and the references [AW], [CSZ], [E], [St] came with this report.

Not a finding, only a remark: in the proof of Lemma 2.3 the letter n denotes a site, a number of steps and a number of intervals. Nobody will be misled.

## 3. Record of the most delicate points

**(a) Statement A, facts, constants.** |{ω ∈ [0,1]: ‖kω+x‖ < s}| ≤ 2s; (0.1) removes ≤ 2a(1+100), (0.2) ≤ 5a (the sum over κ ≠ 0 of 1/(1+κ²) is 2.153...). For κ = 0 one uses a ≤ η. [BK, Theorem 5.1] is quoted correctly: Diophantine condition, closed set given by conditions without negations, η(𝒜) < min_{1≤|k|≤2N}‖kω‖, exponent 3/4+3δ; the dependence C_a is Remark 5.2 there. The definition of the degree in [BK, (sa1)] counts inequalities, the one in the paper counts polynomials; both agree up to B^C. I went through the whole proof in [BK]. Step (4) there is indeed too short: "the graph will not intersect at least one line segment" is only asserted. The argument in l. 189 is complete: after the reduction (2) of [BK] both boundary functions are strictly convex (the concave case is reflected); four different lattice points with p_2−p_1 = p_4−p_3 have different first coordinates, can be ordered so that q_1q_2 and q_3q_4 are parallel chords with disjoint projections, each chord leaves 𝒜 through the graph of Θ_+, so Θ_+' takes the same value in two disjoint intervals, against strict monotonicity. The form used (arbitrary x_1, x_2, exponent 4/5) follows with four translates. (S3)-(S5) are proved correctly; in (S4) the minimal degree in z and the maximal number of simple real zeros are what is needed.
*Order of the constants (0.9):* absolute numbers δ, b, β, b_1, c_1; a(η,ε); c_v(v); c'', c', c_\*(c_v); C_0 absolute; τ_3, τ_2, c_2(C_0); then the constants of Sections 5-7; λ_0 last. No constant is used before it is chosen. λ_0 depends on v, R, m, η, ε only: ω enters only through a, φ only through (0.2), f only through R and |f| ≤ mλ, the energy only through |E| ≤ Cλ, θ_1 not at all. In Section 7 "N large" depends on x = θ_1 (through ‖2x+φ−c_I‖ > 0), and in Section 8 on ω, x, ψ. This is allowed, because Borel-Cantelli is applied for fixed x, and it does not touch λ_0.

**(b) Section 1.** Lemma 1.1: Im⟨u,(G−iλS)u⟩ = −λ⟨u,Su⟩, so the sign is right; the constant is 2/√3+2√3+1/3 = 4.95 ≤ 7. Lemma 1.3: h ≤ 1 everywhere, lim sup h ≤ 0 at the circle, log(7/3) ≥ 1/2, 28e ≤ 80. Lemma 1.4: both determinants, value at a complex z_1 allowed. Lemma 1.5: the points x_i exist because S is compact. Lemma 1.6: every (s,c,e) is covered (|e| > 4 empty set; ε_τ ≥ 1/4 compactness; 0 < ε_τ < 1/4 blow-up with compact parameter set including ε = 0); small s belongs to the second case, since ε_τ ≥ 1/2 there; exact symmetries are excluded in (d), correctly, and it is shown that a second symmetry point is at distance ≥ 7/4. (1.2) is right for all four (τ,s_0). Lemma 1.7: arguments up to 9N suffice at each place where approximants are used (2N+R for κ, 300l, 100m). Lemmas 1.8 and 1.9: right.

**(c) Section 2.** c''c_v = 16c' and c_\*−16c' < −2c' give the good point z_1 at the initial scales; there the norm is ≤ 1 for every ζ. For L > λ^{c_\*}: τ_3c_1 > τ_3², U ≤ L^{2τ_3}. The bad set is given by three polynomial inequalities of degree ≤ CL^4 in x, for every real ζ. Lemma 2.3: the claim (2.1), the iteration at both ends, (2.2) also in the trivial cases r_2−r_1 small, and the product over at most k+1 gaps are right; the additional condition S = 0 on I_{l/2}(p) (instead of I_l(p)) is sufficient, because T1_D = T_p1_D needs only D and T_p has its own layer. (c) loses nothing in the rate, since γ_{l_0}−γ_L ≈ l_0^{−1/2}log λ/2 dominates all errors.

**(d) Section 3.** See the second derivation in Section 5. Points that could fail and do not: ν_l² ≤ l^{1/500}, so the loss 1/ν_l² in exponents is harmless; the window at scale l' is larger than the one at scale l, and the same x_0, ζ_0 can be kept; clean intervals of the decomposition are clean at the unshifted centre, so the shift (Tx_0, ζ_0−λεe') is within the tolerance (this is the reason for the two parameters x_1, ζ_1 in the definition); the normalized resultant has exactly ν small factors, and the diagonal factor at single sites is −λ[s_0v'(x+jω)(s'x+c')+e']+O(λε+λ^{1/4}), which is large for some x ∈ X uniformly for 0 ≤ ε < λ^{−1/2}; with s', c', e' fixed the limit ε → 0 is continuous; in Case 2 of Step 3 the new O-state has τ̂ = −1, ŝ = 1+εs_0s' and distance ≥ l^{−2} to the symmetries, because i ≠ i'; the descent ends at a scale in [L_0, λ^{c_\*}], where l_0 = 0.

**(e) Section 4.** The contour is legitimate: 𝒵 is open, given by one polynomial inequality of degree 2(2m+1); at its end points both resolvent bounds hold; the spectrum of T_1 is inside and that of E−T_2 outside of Γ. If both particles are resonant at the same ζ, Lemma 4.1 says nothing, as it should. Lemma 4.2: the number of data is ≤ e^{7l_0} or ≤ λ^{1/2}. Tubes: (4.2a) holds modulo 1, p = k−s_0j, |p| ≤ 6m, 3e^{−m^{1/2}} < 4e^{−m^{1/2}}; the interchange of coordinates respects 𝒮 and the tubes, because c_0 ∈ {0,1/2} for s_0 = 1. Statement A needs 4ς_m < a(2N)^{−1−δ}; this follows from N ≤ ς_m^{−1/2} for λ large depending on a. In Lemma 4.4 the separation of the eigenvalues of Jacobi matrices justifies the passage to approximants.

**(f) Section 7.** Sizes: M = (log N)^{C_M}, K = exp((log N)^{C_M+1}), so B = N^C ≪ e^{cM^{c_2}} and K ≥ e^{2M}; ν = 5: short components have total measure ≤ CBK^{−2}. Lemma 7.2 and both parts of Lemma 7.3 are right (second derivation of (b) in Section 5). Frozen energy and frequency: ω_ℐ ∈ Ω_φ, the energy moves by ≤ CλN^30/K, the matrix by ≤ CλM/K, and the two thresholds of Lemma 4.2 absorb this. I verified both congruences in Step 4 and their versions after the interchange of the coordinates, the number of exceptional pairs (≤ BK), and that κ+q = 0 (p+q = 0) needs only ‖φ−1/2‖ ≥ η (only 2x+φ−c_I ∉ ℤ). The ruled surface {(ω, uω+w−K, w(ω−ω_0)+(w−K)²)} shows that an exceptional u with an interval of w can occur; it is compatible with (a) and (b).

**(g) Section 8.** The sets are Borel; for every fixed x the ω-section is null; Fubini is used in the right direction. The deduction of pure point spectrum through the densities F_{nm} is complete and needs no quoted theorem. Step 1: 5M·M^C+M^CN^24 ≤ N^{24.3} bad boxes against ≥ N^27/9 disjoint annuli; 𝒯_M^1(E) is excluded by (0.2) and by (ω,x) ∉ 𝔛'. Step 2: the iteration stays in K/10 ≤ |k| ≤ 10K, and K(N+1)/K(N) → 1.

**(h) The statement itself:** see Section 7.

**(i) Form.** The author line is exactly "Curated by Paata Ivanisvili" (l. 60, page 1, PDF metadata); there is no affiliation, address or e-mail. The abstract says that the proofs were generated using Grok Bot using Grok Build, are unrefereed and have not been checked by a human; "Provenance" repeats the last point. The only path in the .tex is the public folder of the repository, which exists. No unresolved references in the PDF. The abstract and the introduction contain no mathematical claim that is not proved or quoted; the claim of novelty in "Provenance" is too strong (F6). "The value φ = 1/2 has to be excluded" is covered by Proposition 9.2 (f = 0). The statements in "Provenance" on the audits of the original text agree with the headers of the two reports, and the numbers given there and in 9.3 (55 changes; eight auditors in eight parts) agree with the headers of the files. All files named there and in the bibliography exist in the public folder. The gap in "Provenance" for the audits of this paper is intended.

## 4. Attempts to break the statements

* Lemma 1.6(d) near two symmetries at once (even potential of type I and II): the second one is at distance ≥ 2−1/4 in s.
* Prop. 3.6 for the potentials with v' constant on an arc: not analytic; for analytic v Lemma 1.5 gives the uniform exponent.
* O-states between an interval and its own translate (τ = −1, s = 1, c = kω): excluded by (0.1), distance ≥ a(300l)^{−1−δ}.
* Exact reflection symmetry (v even, s = −1, τ = −1): the gap of the double well is 5.7e-3 to 2.5e-13 for distances 5 to 34 at the symmetric point, but 0.12 to 0.019 within |x−x_0| < 0.01. The normalized resultant is what separates these two facts.
* Lemma 4.1 with both particles resonant at the same ζ (24 cases, m = 10, λ = 200 to 5000): ‖𝒜^{-1}‖/R lies between 0.5 and 1. So the hypothesis cannot be dropped, and the lemma does not claim it.
* Prop. 4.3 with N > ς_m^{−1/2}: the hypothesis on segments of Statement A fails; the restriction is respected in 4.3, 5.1 and 8.2.

## 5. Second derivations

### A. Proposition 3.6 by lower bounds and induction upwards in the scale

This proof uses Lemmas 1.3, 3.1-3.4 and the computation at single sites in Step 1, but neither Lemma 3.5 nor the descent of states.

*Data.* An O-datum at scale l consists of the objects in (O1) with (O2); F := ∏_{a,a'}(E_a(x)+τE'\_{a'}(sx+c)−λe). A D-datum consists of the objects in (D1); F := ℛ_ε[p_J]. In both cases log|F| ≤ U_l for |x−x_0| < 8ϱ_l, X_l := [x_0−ϱ_l,x_0+ϱ_l]. Let A_l^D, A_l^far, A_l^O be the suprema of (−log sup_{X_l}|F|)\_+ over all D-data, over the O-data with ε_{jk} ≥ ϑ_l for all j, k, and over all O-data.

*(∗)* If log sup_{X_l}|F| ≥ −A, ℓ > 0 and Λ ≥ 2(U_l+A)log(40r_l/ℓ), then |{x ∈ X_l: |F| ≤ e^{−Λ}}| < ℓ. This is Lemma 1.3 at the point where the supremum is attained, with q = Λ+U_l.

*Claim:* A_l^D, A_l^far ≤ l^{0.3}, A_l^O ≤ l^{0.51} for all scales l ≥ L_0.

(i) *l ≤ λ^{c_\*}.* A_l^D = 0: this is Step 1 of the paper (X' ≠ ∅ and |ℛ_ε| ≥ 1 there). A_l^far = 0: outside of a set of measure ≤ Cl²λ^{−c_v/2} < |X_l| we have |λ(v(y)+τv(sy+c_{jk})−e)| > 5 for all j, k, so every factor of F is > 1.

(ii) *l > λ^{c_\*}, l' = [l^{1/2}], O-data with ε_{jk} ≥ ϑ_l.* Decompose J_1, J_2 by Lemma 3.3. For x ∈ X_l each factor of F is within 2e^{−γw'/2} of a number f̂ = Ê+τÊ'−λe, where Ê, Ê' are eigenvalues of pieces J_{1i}, J_{2i'}. f̂ is a factor of the function F' of an O-datum at scale l' (condition (O2) holds since ϑ_l ≥ ϑ^O_{l'}), and all partial products are ≤ e^{U_{l'}}, so |f̂| ≥ |F'|e^{−U_{l'}}. Apply (∗) at scale l' to the ≤ ν_{l'}² functions F' with ℓ = r_l/(8ν_l²); then log(40r_{l'}/ℓ) ≤ 5l_0(l). The exceptional sets do not cover X_l ⊂ X_{l'}. So at some x ∈ X_l all |f̂| ≥ exp(−12(U_{l'}+A_{l'}^O+1)l_0(l)), which is much larger than e^{−γw'/2}, and A_l^far ≤ Cν_l²(U_{l'}+A^O_{l'}+1)l_0(l). With U_{l'} ≤ Cl^{1/6} and A^O_{l'} ≤ l^{0.255} this is ≤ l^{0.3}.

(iii) *l > λ^{c_\*}, D-data.* By Step 3 of the paper |ℛ_ε[p_J]−ℛ_ε[p̂]| ≤ e^{−γw'/60} on X_l, and ℛ_ε[p̂] is the product of the ℛ_ε[p_{J_i}] and of ≤ ν_l² mixed factors. |ℛ_ε[p_{J_i}]| ≥ |ℛ_ε[p_i^+]|e^{−2l'^{1/2}}, where p_i^+ belongs to a D-datum at scale l' (Case 1); each mixed factor is a factor of F' for an O-datum at scale l' with τ̂ = −1 (Case 2). As in (ii) there is x ∈ X_l where all of them are bounded from below, and A_l^D ≤ Cν_l²((U_{l'}+A^O_{l'}+A^D_{l'}+1)l_0(l)+l'^{1/2}) ≤ l^{0.3}.

(iv) *O-data with ε := ε_{jk} ∈ [e^{−l^{1/2}},ϑ_l) for some j, k.* Take the D-datum on J ⊃ Ĵ_1 ∪ s_0Ĵ_2 of Step 2a. For every x and every pair (a,a') the factor f of F satisfies |ℛ_ε\[p_J\](x̂)| ≤ ε^{−ν}(Cλ)^{ν²}(|f|+4e^{−γw(l)}). At the point where |ℛ_ε[p_J]| ≥ e^{−A_l^D} all factors are ≥ ½ε^ν(Cλ)^{−ν²}e^{−A_l^D}, so A_l^O ≤ ν_l²(ν_ll^{1/2}+Cν_l²log λ+l^{0.3}+1) ≤ l^{0.51}.

*Conclusion.* In a D-state |{x ∈ X_l: |F| ≤ e^{−l^β}}| ≥ σ_l, so by (∗) l^β < 2(U_l+A_l^D)log(40r_l/σ_l). For l > λ^{c_\*} the right side is ≤ Cl^{0.3+c_2}; for l ≤ λ^{c_\*} it is ≤ C log λ · l^{1/2} ≤ Cl^{5/6}. Both contradict β = 0.9. The same argument excludes O-states with all ε_{jk} ≥ ϑ_l (|F| ≤ e^{−2l^β+U_l} on S). An O-state with some ε_{jk} < ϑ_l gives a D-state at the same scale (Step 2a), which is excluded. ∎

(Near a symmetry one must not argue with A_l^O ≤ l^{0.51} directly: at the initial scales this does not contradict the bound −cl^{0.4} that Lemma 1.3 gives. The detour through the D-state is necessary there. The paper does it right.)

### B. The norm bound of Lemma 4.1 without a contour

Let n = 2m+1, R = ½e^{m^{b_1}}, ‖u‖ = 1, 𝒜u = g, ‖g‖ = κ ≤ λ. The imaginary part gives ‖(w⊗1)u‖, ‖(1⊗w)u‖ ≤ (κ/λ)^{1/2}, so ‖(h_1⊗1+1⊗h_2−E)u‖ ≤ κ_1 := 3(λκ)^{1/2}. Split spec(h_1) ∪ (E−spec(h_2)) into q ≤ 2n clusters C_i with gaps > r and diameters ≤ 2nr; P_i := 1_{C_i}(h_1), Q_i := 1_{C_i}(E−h_2), v_i := (P_i⊗Q_i)u. On the range of P_i⊗Q_{i'}, i ≠ i', the operator is ≥ r in modulus, so ‖(1⊗Q_i)u−v_i‖, ‖(P_i⊗1)u−v_i‖ ≤ κ_1/r. As 1⊗Q_i commutes with w⊗1, both ‖(w⊗1)v_i‖ and ‖(1⊗w)v_i‖ are ≤ δ' := (κ/λ)^{1/2}+κ_1/r. If κ_1/r ≤ 2^{−1/2}, then ‖v_i‖² ≥ 1/(4n) for some i. The singular value decomposition of v_i gives unit vectors f ∈ Ran P_i, g' ∈ Ran Q_i with ‖wf‖, ‖wg'‖ ≤ 2√n δ'. For ζ ∈ C_i this gives ‖(T_1−ζ)f‖, ‖(T_2−E+ζ)g'‖ ≤ 2nr+2√n λδ': the *same* ζ for both particles. If m is non-resonant, 2nr+2√n λδ' > 1/R. With r = 1/(8nR) we get ‖𝒜^{-1}‖ ≤ 4445 n³λ³R⁴ ≤ e^{5m^{b_1}} ≤ e^{2m^b}. (If κ_1/r > 2^{−1/2}, κ is even larger.) This is what "strongly norm-good" needs. It shows why the common ζ is the right condition. The decay still needs the contour formula. ∎

### C. Lemma 7.3(b) with the area formula instead of the L² argument

Suppose that a component of 𝔇\* contains two integer points; T_0 is an interval of length 1 in its projection to the axis e_0. Let k'(s) ∈ 𝔇\*, s ∈ T_0, be a selection with k'(s)_{e_0} = s, so |∂_sk'| ≥ 1, and c(s,ω_0) the smallest c in the definition of O(k'(s)). Both are simple functions, C¹ outside of simple null sets.

(1) By Steps 1 and 2 of the paper, for every s there are e, i, q, l and an interval A_s ⊂ [ih/4,(i+1)h/4] on which c(s,·) is continuous, with |c_e(s,A_s)| ≥ hK^{−2} and ℓ_{k'(s),c(s,ω_0)}(J_l) ⊂ L_q for ω_0 ∈ A_s. (Split A_s into the ≤ B intervals that belong to one pair (q,l).) There are ≤ K²/h quadruples, so one of them occurs for all s in a set T_1 with |T_1| ≥ h/K². Fix it, t := t_q ≤ ς'.

(2) Let Z be the set of all (s,ω_0), s ∈ T_1, with ℓ_{k'(s),c(s,ω_0)}(J_l) ⊂ L_q. For ω ∈ J_l the map Φ_ω(s,ω_0) = ωk'(s)+c(s,ω_0) sends Z into L_q(ω), and it has ≤ B isolated preimages. By the area formula and (7.2), ∫_{J_l}∫_Z|det DΦ_ω| ≤ B|L_q| ≤ Bt. Here det DΦ_ω = ωD_1+D_2 with D_1 = det(∂_sk',∂_{ω_0}c), and ∫_J|ωD_1+D_2|dω ≥ ¼|J|²|D_1|, |J_l| = h/K. So ∫_Z|D_1| ≤ BK^{2ν+2}t.

(3) Let n(s) be the unit normal of ∂_sk'(s). |D_1| ≥ |n(s)·∂_{ω_0}c|. So there is s ∈ T_1 for which the total variation of n(s)·c(s,·) on A_s is ≤ BK^{3ν+4}t (for almost every s the function c(s,·) is C¹ on A_s outside of ≤ B points, and it is continuous).

(4) Divide the interval c_e(s,A_s) into [K^{3ν+6}] equal parts and choose for each part a minimal interval in A_s which is mapped onto it. These have disjoint interiors, so on one of them n(s)·c varies by ≤ t/10, while c_e covers an interval of length ≥ K^{−4ν−8}. The curve c(s,·) on it is connected and lies within t/10 of a straight line; its projection to this line contains a segment of length ≥ ½K^{−4ν−8}.

(5) For ω ∈ J_l the points ωk'(s)+c(s,ω_0) have d ≥ t. So S'(ω) contains a translate of this segment, which is longer than ς'. This contradicts (7.1). ∎

## 6. Additional check of Sections 5, 6 and 9.1 (two passes, not my part)

I followed these sections line by line because Theorem 1 rests on Proposition 5.1. No error found. What I checked:

* **Prop. 5.1, (5.0), (5.0a).** The strong form (norm ≤ e^{2N^b}, elements ≤ ¼e^{−γ_N|q|}) is what is proved and what Section 7 uses. Boxes without interaction: Lemma 4.1 gives e^{3N^{b_1}} ≤ e^{2N^b}, and the rate 9/5·γ leaves room for γ_N. Initial scales: diagonal entries ≥ λ^{4/5} against γ_N ≤ ¾ log λ.
* **Lemmas 5.2, 5.3.** Number and size of the bad clusters: N^{0.81−0.85} < 1 and (k+1)l ≤ 2M^{0.9983} against M^{0.999}. The matrix is symmetric, so rows and columns can be interchanged. Tubes of type II are excluded by (0.2), tubes of type I give (5.1).
* **Lemmas 5.4, 5.5, reduction to Prop. 5.6.** U ≤ N^{0.82}, and s/(4U) = N^{0.13}/8 is a positive power of N. The choice of constants in Regime A (c''c_v = 16c') and in Regime B (τ_1c_4 > τ_0) is consistent with 0.9.
* **Prop. 6.1.** The identities 𝒜R = (1+X)Ã, RR' = 1−𝒪 and Ã R' = 𝒜−iλ1_𝔅R'−𝒪' are right (R and its approximate inverse R' are the operators defined in Steps 2 and 3 of that proof); upper and lower bound of log|D_\*| from Lemma 1.2; the count p_\* ≤ 4N^{−0.13}.
* **6.2.** Bounds of the Green function, the chain of discs and (6.10). Exponents: 1/190+1/1000 < 1/100, 1/190+1/100 < 1/20.
* **6.3 (Regime A).** 1/12 < 1/11, 2/11 < 1/5, 2/5 < 1/2, 1/6 < 1/5; (6.11)-(6.13) and the count of 𝔅.
* **6.4, 6.5 (Regime B).** (6.14)-(6.17), Lemma 6.2(a), (b) with its three cases, decay of P_a (1.9/8 > 1/5), counts of 𝔅_1 and 𝔅_2, the lower bound κ_1 ≥ e^{−4m_x^b}, complex ξ (0.96 > b = 0.95).
* **6.6.** (X5) from Lemma 6.3; Lemma 6.3 (1)-(3).
* **Lemma 9.1, Prop. 9.2.** Right.

One harmless clash of notation: M_0 is a scale in Lemma 5.2 and a bound of a norm in 1.4, 5.5 and 6.1.

## 7. Tests of the statement

*Exceptional phases (9.1).* For f = 0 and 2θ_1+φ+kω ∈ c_I+ℤ all u_a⊗𝒱_ku_a are zero modes. This is a null set of θ_1 for given ω, and it is excluded in Prop. 8.1 through 𝔛'. For φ ≡ 1/2+kω (type II) condition (0.2) fails for every a > 0. No contradiction.

*Delocalization for u ≫ λ and φ close to 1/2.* On the diagonal the potential is u+2λcos(πφ)cos(2πt+πφ), and the effective hopping is of order 2/u. So extended states near u need |φ−1/2| ≲ 1/(λu), that is ≲ λ^{−2}/m for u = mλ. For fixed η and λ ≥ λ_0(η) this is outside of Theorem 1. In the same way for φ near 1/2+κω, |κ| ≤ R+1: there λ_0 has to depend on a, hence on ε. For large |κ| the hopping along n_1−n_2 = κ induced by the interaction is λ^{−c|κ|}, while (0.2) gives a potential ≥ cλa/κ²; no obstruction.

*f = 0.* The eigenvalues are E_a(θ_1)+E_b(θ_2), and the theorem follows from localization in one dimension unless infinitely many sums coincide, which happens only for the exceptional phases.

*Numerics (floating point, finite boxes; `checks/paper-audit-1/`).* Width = largest distance from the maximum at which |ψ| ≥ 10^{−3}; box 49×49, v = cos 2πx, golden mean, f = uδ_0.

| case | width |
|---|---|
| φ = 0.25, typical θ_1, λ = 6, u = 0, 3, 6, 12, all inner states (also \|E\| < 0.5 and \|E−u\| < 0.5) | 7-12 |
| same, λ = 12 | 5-9 |
| exact crossing 2θ_1+φ = 1/2, E near 0 | 39-46 |
| crossing shifted by 1e-4 / 1e-2 | 6-13 / 7-12 |
| φ = 0.45 / 0.49 / 0.499 | 8-11 / 9-22 / 43-46 |
| φ = 1/2, E near u | 48 (extended along the diagonal) |
| φ = 0.1234, where ‖φ−1/2−ω‖ = 0.0054, λ = 6, u = 3, 6, 12, \|E\| < 0.5 | extended along n_1−n_2 = 1 |
| same phase, u = 2λ, λ = 12 / 24 / 48 | 11-14 / 6 / 3 |

The last two lines show the mechanism that (0.2) with κ = 1 and λ_0 = λ_0(a) exclude. Everything is consistent with Theorem 1. The single lemmas were tested too: Lemmas 1.1, 1.2, 1.3, 1.9 (300 to 400 random cases each, no violation), Lemma 2.3 (needed constant C ≤ 0.53), (4.2) with the contour depending on 𝒵 (relative error ≤ 2.2e-13), (3.2), (3.4) and the limit ε → 0, and a search for D-states with ν ≤ 5 and |J| = 21, 61, 181: min over data of sup_X log|ℛ| divided by ν²log(1/r) between −1.10 and −1.54, without dependence on |J|, as Prop. 3.6 predicts.

## 8. Readability

The paper can be read by an expert. The table of constants (0.9), the table at the beginning of Section 3 and the paragraphs "Ideas of the proof" help. The hardest pages are 3.3 (states) and 7.1 (Lemma 7.3(b)); both are complete. The conventions on scales in 0.7 are used heavily; a reader must keep in mind that log λ ≤ 2L^{1/3}. The conditions on λ are astronomical (4.2 needs m^{0.01} ≥ 7, so log λ ≥ 7^{33}); the paper says that no explicit λ_0 is given and that it is far from realistic (9.2(iii)). This is honest and enough. In 8.1 the passage from polynomially bounded solutions to pure point spectrum is a standard argument; the paper proves it completely, and half a sentence saying that it is standard would help.

## 9. Comparison with the original text and its audits

Done after I had formed my opinion. The structure, the exponents and the estimates are those of the original text. All 17 findings of the earlier audit A (Sections 0-4, 7) are repaired in the paper. The nine slips of the earlier audit B concern Sections 0, 5, 6, 9; I checked the ones that touch my part (approximants on [−9N,9N], restriction |κ| ≤ 2N+R in Prop. 5.1(b), list of constants): repaired. New in the paper and checked by me: the complete argument for step (4) of [BK, Theorem 5.1]; (S3)-(S5); the sublevel estimate in 1.5; the integral form in 1.6(d); the written-out iteration in 2.3; the choice of w_\* in 3.3; the integral formula for K in 3.4 and the resulting comparison of p_J and p̂ in Step 3; the separation of eigenvalues in 4.4; the set 𝒴 in 7.2, Step 1 (here F2 arose); the case |k_1| < |k_2| in Step 4; the general power q_0 in Prop. 8.1; Remark 8.2. The earlier audit A contains a second derivation of Prop. 3.6 with the same idea as my A (lower bounds upwards in the scale); mine was written down before I opened that file. Derivations B and C are not in the earlier audits.

The claim of novelty criticized in F6 is taken over from the original text, and neither of its two audits objects to it. The same omission had been found before in the first proof [N1] by one of its auditors, and it is corrected there (22.6). I noticed it only at the end, when I compared 0.3 and "Provenance" with the literature sections of [N1]; after that I read the sources.

## 10. Limits

Sections 5, 6 and 9.1 were checked in two passes, but without a second derivation (Section 6). The proofs in the unrefereed texts [N1], [N2], [N3], [P412] were not checked; the statements which 0.3 and 9.3 quote from them ([N1] 1.1, Theorems 1, 4, 5(d), Proposition 24.4; [N2] Theorem 6, Corollary 7, Proposition 8; [N3] Theorem 9, Corollary 10; [P412] Theorem 1, Theorem 5, Remark 7) were compared with the files in the public repository and agree. Not checked: the journal version of [BK] (not openly available to me; numbers are those of arXiv v2); the proofs of [Ba, Theorems 2.27, 3.1]. Of the papers in F6 I read the places named there, not the whole papers; for absorption, the contour and harmonic measure I made only a short search. I found no other proof of localization at all energies in the literature up to 30 December 2026 (arXiv, web); a search cannot exclude that something was missed.
