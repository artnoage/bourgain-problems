# Audit of the paper "A uniform fractal uncertainty principle for convex cocompact Kleinian groups"

Report by an independent AI agent, 30 December 2026. This is not peer review, and no human has checked it.

*Remark.* The report is about the first version of the paper (commit 1c9ba5a, 49 pages). All 15 findings of Section 2 are carried out in the present version (51 pages) in the folder `papers/`. No theorem, lemma or displayed formula has changed. The only changed proof is that of Lemma 11.6 (finding 11); it differs slightly from the text proposed here and was read again by another AI agent.

**Object.** `p402-uniform-fractal-uncertainty-kleinian-groups.tex`, 2040 lines, sha256 `8268aa00835122b2c84c78a32ed5b9b5cc11bd7176ed0736a0ca5ab4f671aa50` (the expected value), and the PDF with 49 pages, sha256 `2acf49176c293e1d20f4cc4a2aaa1c49e5f3f8fe047990658a5cc93f433d94d7`. The source compiles without warnings and undefined references and gives the same text as the PDF. "Line" means a line of the .tex. Numbers in parentheses, such as (4.22), are the numbers printed in the PDF.

## 1. Verdicts

| Statement | Line | Verdict |
|---|---|---|
| Theorem 1 (a), (b), (c) | 159 | **VALID** |
| Corollary 1, with the statement on resonances after it | 178, 185 | **VALID** |
| Theorem 2 | 189 | **VALID** |
| Theorem 3 | 198 | **VALID** |
| Theorem 4 (a), (b) | 206 | **VALID** |
| Corollary 2 | 216 | **VALID** |
| Theorem 5 | 225 | **VALID** |
| Theorem 6 | 235 | **VALID** |
| The paper as a whole | | **VALID WITH MINOR FIXES** |

I found no gap and no mathematical error. The findings in Section 2 concern provenance, credit, bibliography and presentation; none of them touches a proof.

The verdicts take the quoted theorems of He and de Saxcé, Dyatlov and Zahl, and Sullivan for granted. I checked that they are quoted correctly and used within their hypotheses, not that they are true.

**Answers to the main questions**

- *Is anything used that holds only for Zariski dense groups?* No. The only non-concentration input in Sections 3 to 9 is Lemma 4.1 (small discs). It uses the regularity of μ with δ ≥ δ₀ and the counting in Lemma 3.1(ii), and nothing else. Concentration near circles is allowed throughout.
- *Does the final exponent depend on δ₀ only, for all convex cocompact groups?* Yes, this is really proved. The group enters only through constants C and thresholds for T. The regularity constant of μ and the distance 2 − δ do not enter any exponent (Section 3 below).
- *Is the passage to the spectral gap correct?* Yes. Theorem 1(b) has exactly the order of quantifiers of [DZ16, Definition 1.1], and [DZ16, Theorem 3] has no further hypothesis for torsion-free Γ ⊂ PSL₂(ℂ).
- *Does the proof prove too much?* No. For d ≥ 3 the statement is false by Theorem 6, and the proof breaks at the right place: Lemma 6.3 needs that two different circles share at most two small pieces. In dimension 3 two heavy spheres can share a heavy circle, and this is what happens for linked circles.

## 2. Findings

| No. | Line | What | Weight |
|---|---|---|---|
| 1 | 1966 | The sentence "It is new and has not been audited" is no longer true | necessary |
| 2 | 1998 | [Kh23] has been published | recommended |
| 3 | 251 | Results of Dyatlov–Zahl and Cladek–Tao in all dimensions, and Dyatlov's conjecture for the phase log\|x−y\| in dimension 2, are not mentioned | recommended (credit) |
| 4 | 1656 | The strict increase of the exponent is older than Furusawa's paper | recommended (credit) |
| 5 | 1961, 1963 | The groups, maps and cutoffs of computations (3) and (4) are not specified | recommended |
| 6 | 257 | "Three preprints … appeared" can be read as "only three" | cosmetic |
| 7 | 245, 2008 | No address for the authors' version of [LNP21] | cosmetic |
| 8 | 135 | α(Γ) is defined for PSL₂(ℂ) only, but used for Isom(ℍ³) | cosmetic |
| 9 | 176 | Necessity of the dependence on δ₀ is shown for (a), (b), not for (c) | optional |
| 10 | 410 | Invariance of κ under finite index was observed before | optional (credit) |
| 11 | 1862 | Lemma 11.6 for d ≥ 3 rests on a reference written for torsion-free groups | optional |
| 12 | 243, 253 | Two related papers are not cited | optional |
| 13 | 249 | Theorem 3 for hyperplanes is contained in a theorem of Fraser that is not cited | recommended (credit) |
| 14 | 239 | The linked circles are Lenz's construction; the special role of log\|x−y\| for d = 2 was noted by Dyatlov | optional (credit) |
| 15 | 220 | A qualitative form of Theorem 2 for Schottky groups is [LNP21, Corollary 1.4] | optional (credit) |

All texts proposed below were inserted together into a copy of the .tex. It compiles without warnings and undefined references (50 pages).

**Finding 1 (line 1966).** Replace "It is new and has not been audited." by

```latex
Another AI agent then audited it line by line and found no gap; the editorial
corrections of that audit are made here.
```

**Finding 2 (line 1998).** Checked with Crossref (doi:10.1090/jams/1076). None of the other cited preprints shows a journal version there.

```latex
\bibitem[Kh23]{Kh23} O.~Khalil, \emph{Exponential mixing via additive combinatorics},
J. Amer. Math. Soc. \textbf{39} (2026), no.~3, 781--856; arXiv:2305.00527v3,
28 December 2024. We use the numbering of the arXiv version.
```

**Finding 3 (line 251).** Three things are missing in the history of the problem.

- The paper credits [DZ16] only with the introduction of the uncertainty principle (line 243). But [DZ16, Theorem 4] holds in every dimension.
- L. Cladek and T. Tao proved the additive energy bound that this theorem needs for all regular sets of non-integer dimension. So for odd d and δ_Γ near d/2 there is a gain for *all* limit sets, without Zariski density. It depends on the regularity constant. (They state the uncertainty principle for the Fourier transform. For limit sets it follows from their Theorem 1.5 with [DZ16, Theorem 4, Lemma 7.1].)
- S. Dyatlov conjectured in 2019 an uncertainty principle for exactly the phase and the dimension of Theorem 1. That the exponent in Theorem 1(b) is positive for δ_Γ ≤ 1+η₀ is a special case of this conjecture, with an absolute exponent instead of one that depends on the porosity constant. This deserves a sentence.

After the sentence on Stoyanov add:

```latex
Dyatlov and Zahl work in all dimensions. By \cite[Theorem~4]{DZ16} an additive energy
bound with exponent $\beta_E$ for the stereographic projections of the limit set gives
the uncertainty principle with exponent $\frac38(\frac d2-\de_\Ga)+\frac1{16}\beta_E$;
this can improve the trivial exponent only for $\frac5{11}d<\de_\Ga<\frac35d$. They
prove such a bound for $d=1$, and they note that for $d=2$ it fails if the limit set is
a round circle, because its stereographic projections are lines
\cite[Remark~(ii) after Theorem~5]{DZ16}. Cladek and Tao \cite[Theorem~1.5]{CT21} proved
additive energy bounds for all $\de$-regular sets in $\R^d$, $\de\notin\Z$, with an
exponent that depends on the regularity constant. Together with \cite[Theorem~4]{DZ16}
this gives a gain for all limit sets if $d$ is odd and $\de_\Ga$ is sufficiently close to
$\frac d2$ in terms of that constant, but nothing if $d$ is even. For $d=2$ and the phase
$\log|x-y|$ Dyatlov
\cite[Conjecture~6.2]{Dy19} conjectured an uncertainty principle with an exponent
$\beta(\nu)>0$ for all pairs of $\nu$-porous sets. Theorem~\ref{thm:gap}(b) confirms this
for neighbourhoods of limit sets with $\de_\Ga\le1+\eta_0$, with an absolute exponent.
```

```latex
\bibitem[CT21]{CT21} L.~Cladek and T.~Tao, \emph{Additive energy of regular measures in
one and higher dimensions, and the fractal uncertainty principle}, Ars Inveniendi
Analytica (2021), Paper No.~1, 38~pp.; arXiv:2012.02747v4, 22 June 2021.

\bibitem[Dy19]{Dy19} S.~Dyatlov, \emph{An introduction to fractal uncertainty principle},
J. Math. Phys. \textbf{60} (2019), no.~8, 081505, 31~pp.; arXiv:1903.02599v2,
4 August 2019. We use the numbering of the arXiv version.
```

A warning for the author: [LNP21, Remark 1.2(3)] says that for groups in PSL₂(ℂ) with δ_Γ close to 1 an improved gap "was already obtained by Dyatlov and Zahl". I did not find this in [DZ16], where the additive energy bound is proved for surfaces only, and by [CT21, p. 8] the method gives no gain in even dimensions. I would not repeat that remark.

**Finding 4 (line 1656).** Furusawa says in his introduction that the strict inequality for Schottky groups is due to Akaza and Shimazaki. I read their theorem on p. 62 of the 1973 paper. After "lower bounds and the strict increase" add:

```latex
in general. For groups in $\PSL_2(\C)$ that are generated by pairings of disjoint
circles and by half-turns the strict increase is an earlier theorem of Akaza and
Shimazaki \cite[Theorem on p.~62]{AS73}. Patterson \cite[p.~368]{Pa83} notes the strict
increase for groups of divergence type and attributes the first inequalities of this
kind to Beardon.
```

```latex
\bibitem[AS73]{AS73} T.~Akaza and T.~Shimazaki, \emph{The Hausdorff dimension of the
singular sets of combination groups}, Tohoku Math. J. (2) \textbf{25} (1973), no.~1, 61--67.
```

**Finding 5 (lines 1961, 1963).** The data are in the scripts in `source/hunt-2026-12-29/targets/p402/checks`. Either point to them or add:

```latex
% (3)
The groups are generated by the inversions in three circles of equal radius about
$-2.2$, $0$, $2.2$ and in a fourth circle about $0.9+2.2i$; the radii are determined by
$\sigma$ and $\de$, and $\chi$ rises from $0$ to $1$ for $0.2\le|x-y|\le0.4$.
% (4)
Here $\fB$ consists of the unit balls about $-2.2$, $0$, $2.2$ on a line, $\mathsf m_1$
and $\mathsf m_2$ are inverse stereographic projections onto the great circles in
$\spn(e_1,e_4)$ and $\spn(e_2,e_3)$, and $\chi$ rises from $0$ to $1$ for
$0.3\le|x-y|\le0.6$. (In the control the planes are $\spn(e_1,e_3)$ and $\spn(e_2,e_3)$ in $\R^3$.)
```

**Finding 6 (line 257).** The paper itself cites a fourth preprint of these authors ([WP26b], line 243), and there are more on Zenodo. Text: "Three preprints of P. Wu and Q. Peng, dated 27 and 29 December 2026, are closely related to this paper."

**Finding 7 (lines 245, 2008).** What line 245 reports is correct. Suggested addition to [LNP21]: the address `https://www.math.u-bordeaux.fr/~jli004/publications/Schottky_Fourier.pdf` with the date of access, and the note that the remark on the uniform decay rate is Remark 1.2(2) there. I could read this version only in a cached copy; the address did not answer from my machine.

**Finding 8 (line 135).** Write "For a normalised group $\Ga\subset\Isom(\HH^3)$ let $\alpha(\Ga)$ be …". Lemma 2.2 and Section 10.4 use it in this generality, and the proofs there are correct for it.

**Finding 9 (line 176).** The bound δ/2 for the gain concerns the uncertainty principle. This suffices for the sentence as it stands. For the gap itself one can add:

```latex
The same is true for the gap in (c): by a theorem of Guillarmou and Naud
\cite[Theorem~1.2]{GN09} there are for every $\eps_1>0$ infinitely many resonances with
$\im\la>-1-2\de_\Ga-\eps_1$, so the gap exceeds $1-\de_\Ga$ by at most $3\de_\Ga$. (The
same argument is in \cite[Section~6]{PW26g}.)
```

```latex
\bibitem[GN09]{GN09} C.~Guillarmou and F.~Naud, \emph{Wave decay on convex co-compact
hyperbolic manifolds}, Comm. Math. Phys. \textbf{287} (2009), no.~2, 489--511;
arXiv:0802.1345v1, 10 February 2008.
```

**Finding 10 (line 410).** Add "For $\ka$ this was observed in \cite[Remark~1.2(2)]{LNP21} and \cite[Remark~1.10(1)]{BKS24}."

**Finding 11 (line 1862).** The lemma is correct. The argument in [LP23, Section 3] uses neither torsion-freeness nor cusps at this point; one could say so. Or give this proof for all d:

> Let H be the identity component of the Zariski closure of Γ in SO(d+1,1)°, and Γ₁ = Γ ∩ H, which has finite index. If the unipotent radical of H is not trivial, it fixes exactly one point of S^d. Since H normalises it, Γ₁ fixes this point, so Γ is elementary, a contradiction. So H is reductive, and by a theorem of Mostow it is stable under the Cartan involution of some point o. Then Ho is a totally geodesic subspace ℍ^m. We have m ≥ 2, because Γ₁ is infinite, discrete and non-elementary. If m = d+1, then the Lie algebra of H contains the complement 𝔭 of the isotropy algebra at o, and 𝔭 generates 𝔰𝔬(d+1,1); so Γ is Zariski dense. If m ≤ d, then Γ₁ preserves ℍ^m, and Λ_Γ ⊂ ∂ℍ^m.

**Finding 12 (lines 243, 253).** (a) P. Wu and Q. Peng, "Logarithmic FUP Counterexamples and Primitive-Length Criteria for Spectral Gaps", doi:10.5281/zenodo.25716828, v1.0.0, 28 December 2026: for 0 < δ < 1/2 the largest conceivable exponent (1−δ)/2 fails for the phase log|x−y| on some regular subsets of the circle. This is a different question from Theorem 6, so the last sentence of line 253 stays true. (b) A. Cohen and S. Dyatlov, "Nonlinear uncertainty principle", arXiv:2610.37549v1, 27 October 2026: one-dimensional, no overlap.

**Finding 13 (line 249).** The paper cites [Fr26, Theorems 2.16 and 2.17], but the same preprint has theorems on slices that are closer to Theorem 3. For a hyperplane S the bound of Theorem 3 is [Fr26, Theorem 4.19(3)] with k = d−1 and θ → 0, because the box dimension of μ is δ. So the last sentences of the remark at line 1633 are also Fraser's result. For a sphere his Theorem 4.22 and Corollary 4.23 give dim_F μ ≤ 2δ−1 if Λ contains an arc of a circle in the plane, that is, δ − 1/2 instead of δ − 1; the loss comes from the curvature. The paper does not claim that Theorem 3 is new (it calls the bound elementary, and line 257 lists only Theorems 2, 4 and 6), so no claim is wrong. Replace the end of the sentence "gives a general form of this principle, and Theorem 3 is …" by

```latex
gives a general form of this principle and applies it to sets with large slices. If $S$
is a hyperplane, then \eqref{eq:upperbound} follows from \cite[Theorem~4.19]{Fr26} with
$\theta\to0$, already for the plain Fourier transform. For circles and other curved
surfaces \cite[Theorem~4.22 and Corollary~4.23]{Fr26} give bounds for the plain Fourier
transform that are weaker, because of the curvature. Theorem~\ref{thm:upper} is a version
for limit sets and for the phase functions that belong to spheres; for these there is no
such loss.
```

**Finding 14 (line 239).** Two circles in orthogonal planes with all mutual distances equal are the classical example of Lenz for the unit distance problem in ℝ⁴. I found this obstruction for the phase log|x−y| in none of [BLT25], [BKS24], [KM25], [DZ16], [Co25], [Ta26], [JZZ26], [WP26a], [PW26a], [PW26b], [CT21], [Dy19], so the last sentence of line 253 stays true. After the first sentence of line 239 add the first text, and after "On S² there are no linked circles in this sense." the second:

```latex
(This is Lenz's construction for the unit distance problem in $\R^4$, see \cite[p.~1]{Sw09}.)
```

```latex
(Dyatlov \cite[p.~38]{Dy19} notes that for $d=2$ his example of two orthogonal segments
for the Fourier transform has no analogue for the phase $\log|x-y|$.)
```

```latex
\bibitem[Sw09]{Sw09} K.~J.~Swanepoel, \emph{Unit distances and diameters in Euclidean
spaces}, Discrete Comput. Geom. \textbf{41} (2009), no.~1, 1--27; arXiv:0707.0213v1,
2 July 2007.
```

**Finding 15 (line 220).** After "… by \cite[Theorem~1.9]{BKS24} in general." add:

```latex
For Schottky groups a qualitative form of this dichotomy is \cite[Corollary~1.4]{LNP21}:
the limit set has ``$C^2$-stable positive Fourier dimension'' if and only if the group is
Zariski dense.
```

## 3. Order of the choices and dependence on δ₀

**Order.** δ₀ → κ₁ = δ₀/16 → (κ_o, s_o, ε_o), (κ_a, s_a, ε_a), c₃ → (κ_g, s_g, ε_g), ε₂ → n, k → ε_b, ε′ → c_* → ε₃′ = 1/(8k+8), ε₃ → ε₄ by (7.9) → ε₅, ε₅′ → ε. Each number is defined by earlier ones, so there is no circle. The constant c_* of Proposition 5.1 is decreased once more in the proof of Lemma 7.3 (line 1240). This is harmless, because it happens before ε₄ is chosen.

**Where δ ≥ δ₀ is used.** Lemma 4.1 (δ/16 ≥ κ₁, and the exceptional set M^{−ε_bδ/4}); the end of the proof of Proposition 5.1 (line 927); Lemma 5.2 (N_min^{−ε′δ/2}); Lemma 6.3 (d = c₈θ^{2/δ}, C₇^{−1/δ} ≥ C₇^{−1/δ₀}); Lemma 7.2 ((N_min^{−ε′/2})^δ); Lemma 7.3 (ε₅′ < δ/2); (7.33) (8ε₄/δ ≤ 1/50); Lemma 7.5 (8ε₅′/δ ≤ 1/500 and δ/12 − 4ε₄ ≥ δ₀/20).

**Where δ < 2 is used.** Only for Λ ≠ S², for α′ < 2 at the end of Section 9, and for κ < 1 in Lemma 10.1. So nothing degenerates as δ → 2.

**Where Γ enters.** Through C₁, r_Γ, R₀, C₂, C₃, C₇ (hence c₈, C₈), r₁ and the thresholds τ₀, T₀. All of them end up in the constant C.

**Finite sums.** A dependence on Γ or T could still hide in the number of steps. It does not: there are k letters, 2n+1 types, and L ≤ 1 + 128/(ε₃c₃ε₂) levels, all bounded in terms of δ₀. The number i_max ≤ C(ϖ′)^{−ε₅} of heavy lines grows with T, but Lemma 7.3 pays for it: (ϖ′)^{−ε₅}·(ϖ′)^{ε₅′/2} = (ϖ′)^{ε₅}, and (M′)^{c_*/8 − c_*/2} is still small.

## 4. The quoted theorems

**He and de Saxcé (Theorem A, line 321).** Quoted correctly from arXiv v2, Theorem 2.1. Conditions (i)–(iii) at lines 315–319 are the stronger form of their condition NC. ℝ and ℂ are simple algebras, and the proper affine subspaces are points and real lines. Lemma 2.1 is a correct translation: det a = |a|² on ℂ, so condition (ii) is the mass of a disc of radius N^{−ε₀/2}, which lies in a strip. The first step of its proof, replacing ε₀ by a smaller number with the same s, is legitimate. The number of factors is right in each use: s_g, s_a products of pairs, and s_o.

**Dyatlov and Zahl (Theorem B, line 356).** Quoted correctly from arXiv v3, Theorem 3. In their Definition 1.1 ρ may depend on ε₁ only, and C on C₁′ and χ. At line 1453 the paper chooses ρ from 4(1−ρ) ≤ ε₁, before C₁′ and χ. Their Theorem 3 has no regularity hypothesis beyond the uncertainty principle with β > 0. The volume bound for neighbourhoods of the limit set that they use holds for every convex cocompact group. The regularity constant enters [DZ16] only where they *prove* the uncertainty principle, for surfaces. Their M is a manifold, hence "torsion-free" in Theorem 1(c), and Γ ⊂ PSL₂(ℂ) preserves the orientation. The Patterson–Sullivan gap (1.2) and the maximal exponent d/2 − δ/2 are also quoted correctly.

**Sullivan (Theorem C, line 372).** [Su79, Theorems 7 and 8] give what is used. The paper needs the theorem also for groups with torsion or reflections. This follows from the torsion-free case: take a torsion-free orientation-preserving normal subgroup Γ₁ of finite index. For γ ∈ Γ the measure obtained from μ by γ is again Γ₁-conformal, so it is c(γ)μ by uniqueness, and c is a homomorphism from the finite group Γ/Γ₁ to the positive numbers, hence trivial.

## 5. What was re-derived

I read the whole text line by line ten times and derived every statement anew. I formed my opinion on all sections before I opened NOTE.md and the two earlier audits.

**The parts that are new against the note**

1. *Lemma 2.2.* Correct. |𝗆′|^δ μ, moved by 𝗆, is conformal for 𝗆Γ𝗆⁻¹ by the chain rule, and uniqueness applies. Admissible pairs (φ, g) go to (φ∘𝗆, (g∘𝗆)|𝗆′|^δ) with controlled norms. Circles of radius ≥ R₁ that meet a neighbourhood of the limit set go to circles of bounded curvature, and neighbourhoods S^{(ρ)} to S^{(Cρ)}. Finite index is uniqueness for the subgroup.
2. *Lemma 10.1.* Correct. For δ < 2κ < d the Gaussian average of |μ̂|² gives cR^{d−δ} ≤ CR^{d−2κ}. The case 2κ ≥ d is excluded by taking a smaller κ, which is possible since δ < d.
3. *Theorem 1(b), Corollary 1, resonances.* Correct for all δ. For δ < 1/2, 1/2 ≤ δ ≤ 1 and 1 < δ ≤ 1+η₀ the choices ε(min(δ,1/2)) and η₀ = ½min{ε(1/2),1} work. Since Re s = 1 + Im λ, the statement at line 185 for δ > 1 is the finiteness of the set of resonances with Im λ > 0, as the paper says itself.
4. *Theorem 4(b), Lemma 11.1.* Correct. I checked ping-pong and uniqueness of the normal form, discreteness, and steps (a)–(c) of convex cocompactness: the nearest reflected point, local finiteness of the balls gB_j, the contradiction from two different balls, and compactness of (ℍ^{d+1} ∪ Ω(G))/G, also for G = {1}. C_𝖣 = c₀^{−2d} does not depend on the balls. Continuity follows from 2m+1 factors that each change by 1+O(ϱ), against |γ′| ≤ q₀^m. The orientation-preserving subgroup in (b) is G * ιGι, so it is torsion-free if G is.
5. *Lemma 11.6.* Correct in every dimension. The direct proof for d = 2 is complete. For d ≥ 3 see Finding 11.
6. *Theorem 3 without the minimum with 1.* Correct, since κ ≤ δ/2 < 1.
7. *Lemma 7.5.* Correct. The exceptional set lies in a finite union of discs, which is a Borel set. The radii are r′ϖ^{7/80}, r′ϖ^{34/160} and Cϖ^{39/160}, all at most ϖ^{1/12}r′ for large T.
8. *Lemma 5.2.* Correct. |Ξ| ≥ c d₀N|ξ−ξ′|, and the exceptional set of configurations does not depend on D, d₀, Ψ or the restriction. This is needed when one integrates over (x,x′).
9. *Disjoint partition in Section 8 (line 1460).* Correct. At most Ch^{−2(1−ρ)} disjoint pieces on each side cost at most Ch^{−4(1−ρ)}. The exponent then is h^{−δ}·h²·h^{2ε−δ} = h^{2(1−δ+ε)}.

**Section by section**

- *Section 3.* All Möbius identities recomputed. In Lemma 3.2(i) the replacements must go from left to right, and they do. In (iii) the recursion for λ and q is correct for both choices of V.
- *Section 4.* Lemma 4.1: ζ(b)/ζ(b′) = RΘ(p)², the count of triples Cτ^{−3δ}ρ^{δ/2}, Chebyshev, dyadic sum. Classes are full products of label sets, and a popular type exists because k is the sum of the quotas. For type g the trivial range matches exactly, since N^{ε_g−κ_gε₂} = 1. For type (a,l) the final exponent is 4κ_g − 19c₃κ_a < 0. For type (o,l) the real case is applied at the scale |x| ∈ [N^{1/2}, CN^{1+ε′}], and the radii stay in [M^{−1}, M^{−ε_b}].
- *Section 5.* The restriction function exists by Radon–Nikodym. It is essential that Q does not depend on B, and this is true in both applications. The two Cauchy–Schwarz steps give s^{2δ}, and the discarded terms are at most Cs^δM^{−c}.
- *Section 6.* Kernel spanned by g_K with norm ≤ C/d; ‖L_i‖ ≤ Cd^{−2}; J ≤ 2C₇²θ^{−2}.
- *Section 7.* Bilinear identity (7.2); errors Tr²s² ≤ τ^{1/2}T^{−1/2}; in Lemma 7.2 the circle S passes through x′ ∈ P_j, so it is not heavy; in Lemma 7.3 a heavy set H would lie in Z_i and contradict ξ′ ∈ Q_i; in Lemma 7.4 direction, orthogonality, mass and null sets; the index j_* exists and is at least 2 by (7.34); in Lemma 7.6 the sum of the angles is at most Lϖ^{1/8}. The variant in the remark at line 1432 is only sketched and nothing depends on it; I re-derived it, and it is correct for small ε₄.
- *Section 9.* Tsτ^{2k} = M with ε₆ = 1/(6k+3/4), and Ts² = T^{−1/3} is much smaller than τ^{1/2}. The circle S passes through q_f and ξ′, so its radius is at least c/4.
- *Section 10.* The constants are uniform for circles of radius ≥ R₁. The bound α ≥ δ − 1 is a covering by C/ρ discs.
- *Section 12.* Corollary 2, Theorem 5 and Theorem 6 as stated. K₁ and K₂ have mutual distance √2. The exponent of the group on the linked circles tends to δ′ as the balls shrink, by the factor ϱ² in (12.5).

## 6. Second derivations of the two most critical steps

### A. Products of two factors do not concentrate near lines (4.22)

This avoids the comparison of angles in Cases 1 and 2.

Let ρ ∈ [1/N, N^{−17c₃}). For b ∈ F_j and b′ ∈ F_{j′} write

ζ_j(b) = e^{iα}(x + id) + O(ρ), ζ_{j′}(b′) = e^{iα′}(x′ + id′) + O(ρ), with x, x′ real, d′ > N^{−4c₃} and |x|, |x′|, d, d′ ≤ C₀.

Let ℓ = {Re(e^{−iγ}w) = t} and β = α + α′ − γ. If the product lies in ℓ^{(ρ)}, then

|x·a(x′) + b(x′) − t| ≤ C₁ρ, where a(x′) = x′cos β − d′sin β and b(x′) = −d(d′cos β + x′sin β).

1. If |a(x′)| ≥ ρ^{1/2}, then x lies in an interval of length Cρ^{1/2} that is determined by b′. So ζ_j(b) lies in a disc of radius Cρ^{1/2} determined by b′.
2. Let |a(x′)| < ρ^{1/2}. If |cos β| ≥ d′/(4C₀), then x′ lies in one fixed interval of length 8C₀ρ^{1/2}/d′ ≤ CN^{4c₃}ρ^{1/2}, so ζ_{j′}(b′) lies in one fixed disc of this size. If |cos β| < d′/(4C₀) ≤ 1/4, then |a(x′)| ≥ 0.96d′ − d′/4 ≥ d′/2 ≥ N^{−4c₃}/2, which is larger than ρ^{1/2} < N^{−8.5c₃} for large N. So this case does not occur.

By (4.20) the mass is at most N^{4κ_g}[(Cρ^{1/2})^{κ₁} + (Cρ^{1/2}N^{4c₃})^{κ₁}] ≤ CN^{4κ_g−19c₃κ_a}ρ^{κ_a}, as in the paper. Only one of the two lines has to stay away from 0.

### B. The orthogonal crossing (Lemmas 7.4 to 7.6)

**Orthogonality without U and V.** Work at the transposed level with V(v) = v. Taylor's formula at x₀ gives

T log|x−y′| − T log|x−y| = const + Re(D(x−x₀)) + O(Ts²), D = T(G(y′) − G(y)), G(y) = 1/(x₀−y).

For x = γ_{AB}γξ and x₁ = γ_{AB}γξ₁, (3.11) and (4.18) give Ξe^{iϑ(𝒞)} = ±|∏ζ_j|⁻¹ D(x−x₁)(1 + O(τ′ + N^{−2})) for every B ∈ 𝒞. So (B2) says: the linear phase Re(D·) does not oscillate along the chord x₁−x.

Let y and y′ lie on a circle S_* through x₀. Then G(S_*) is a line of some direction φ, so D has direction φ, and the chord has direction π/2 − φ. Since y − x₀ = −1/G(y), the tangent of S_* at x₀ has direction −φ. So the chord is orthogonal to S_*. The geometric reason: the level curves of log|x−y′| − log|x−y| are the Apollonius circles, which are orthogonal to every circle through y and y′. (The map U of the paper is 1 + (y_J−x₀)G, an affine function of G.)

**The crossing set is small, by Newton's method instead of Lemma 6.2.** Scale to r′ = 1 and let F = (g_{S⁰}, g_{S′⁰}). At a point x ∈ 𝒟_j:

- |F(x)| ≤ Cϖ^{1/2−1/40} by (7.35);
- |det DF(x)| = 4|Im(n n̄′)| ≥ cϖ^{1/8} by (7.36), so |DF(x)⁻¹| ≤ Cϖ^{−1/8};
- |D²F| ≤ C/d ≤ Cϖ^{−1/200}, because both radii are at least 3d.

The first Newton step is at most Cϖ^{0.35}, and the Kantorovich quantity is at most Cϖ^{0.35−0.125−0.005} = Cϖ^{0.22} → 0. So x is within Cϖ^{0.35} of a point of S⁰ ∩ S′⁰. There are at most two such points: S⁰ = S′⁰ is impossible, because then Im(n n̄′) = 0. With at most Cϖ^{−4ε₄} pairs this gives μ₁(𝒟_j) ≤ Cϖ^{0.35δ−4ε₄}, better than needed. The same argument gives the radii Cϖ^{0.85}r′ for 𝒟*_N and Cϖ^{0.975} for 𝒟_∞.

**Sanity check.** For x ∈ ℝ and y = e^{iθ} the mixed derivative of log|x−y| is sin θ(1−x²)/|x−y|⁴. It vanishes for all θ only at the crossing points x = ±1. For ℝ and iℝ it is −2xy/(x²+y²)². So the exceptional points of the proof are exactly where the phase degenerates.

## 7. Numerical checks (these prove nothing)

- *Exponents.* `exponents.py` tests the inequalities between the exponents of Sections 4 to 9 in exact rational arithmetic, for 20 000 random admissible parameter sets: 2 906 104 inequalities, no failure.
- *Identities.* `identities.py` checks 25 algebraic identities of the paper symbolically; all hold.
- *Linearisation (3.11).* The relative error divided by τ stays bounded for τ from 3·10⁻² to 3·10⁻⁴.
- *Section 13.* I ran the original scripts again. All printed numbers of (1) to (4) are reproduced. My own code gives the same exponents in (1) and (4) and close values in (2) and (3).
- *A further test of Theorem 1.* For limit sets on two orthogonal circles (six families, δ between 0.35 and 0.59, T up to 2¹²) the norms with the phase log|x−y| decay with observed exponents between 0.087 and 0.187. With the phase Im(zw) they drop to 0.039 and 0.052 in the worst cases. This agrees with Theorems 1 and 5.

## 8. Literature, credit and strength of the statements

- I compared every citation that gives a theorem, remark, section or quotation with the source, as far as it is open. All are correct, including the long quotations from [BD17], [LNP21], [BKS24], [Fr26] and [Ta26].
- The credit to Bourgain–Dyatlov, Li–Naud–Pan, Baker–Khalil–Sahlsten, Backus–Leng–Tao, Tao, Cohen, Jin–Zhang–Zhang and Wu–Peng is fair. The additions I recommend are Findings 3, 4 and 13; Findings 10, 14 and 15 are smaller ones. To find them I searched the main sources not only at the places that the paper cites, but also for statements that are closer to its theorems.
- [PW26b, Theorem 1.3] says that no gain is common to all M. Its proof lets δ → 0, so it does not contradict Theorem 1, where δ ≥ δ₀.
- No sentence is stronger than the theorem behind it. I looked in particular at the abstract and at lines 118, 176, 185, 220, 233, 239, 251, 257, 270 and 276–279. The novelty claims are worded with "as far as we know"; my searches (arXiv, Zenodo, Hexagon, OpenAlex, Crossref) found nothing against them.

## 9. Comparison with the note and its two audits

The statements in the paper are the same as in the note or stronger: κ ≤ δ/2, no minimum with 1 for δ < 2, Zariski density in every dimension, groups with torsion and reflections, and Corollary 1 also for δ < 1/2. No hypothesis was lost. The corrections of the two earlier audits are carried out, as far as I can see. The remark at line 1432 is the variant from AUDIT-1.

## 10. What was not checked

- The proofs of the quoted theorems ([HS25], [DZ16], [Su79], [LP23, Section 3]).
- The proofs in the simultaneous preprints of Wu and Peng.
- [Bo10], [Na05] and [St11], which I could not read openly; the paper says that it quotes them second-hand. I also have not read Beardon's original papers.
- Explicit values of constants.

Files in the output folder: `AUDIT.md`, `NOTES.md` (working notes), `exponents.py`, `identities.py`.
