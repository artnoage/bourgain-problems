*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026, that had no part in writing the paper `papers/p189-random-discrete-nls-typical-data-localized-for-all-times.tex` or the notes on which it is based. The part of this auditor: the abstract, the introduction, Sections 1 to 3 and 11 to 14, Appendices C and D, and "Provenance". The report is about the version of the paper before the corrections (64 pages, sha256 of the .tex `bf93ada13e69bef85911447c6482772456421cedb33cf115fae228e21c5e1c3d`); line numbers refer to that version. All eight findings are carried out in the published version. For F8 and for finding 1 of the second report there is one common text; so its wording is not the one which is proposed here. The programs are in `checks/paper-all-times-1/`. No human has checked the paper or this report. sha256 of the original report: `82efadb010d6ef028fa707b9bc4a0d28750fe749cb267ceb457870fd526d230c`.*

# AUDIT 1 of "Typical small solutions of the discrete nonlinear Schrödinger equation with a random potential stay localized for all times"

Object: `p189-random-discrete-nls-typical-data-localized-for-all-times.tex` / `.pdf` (64 pages), the version before the corrections.

sha256 of the `.tex`: `bf93ada13e69bef85911447c6482772456421cedb33cf115fae228e21c5e1c3d`.

sha256 of the `.pdf`: `3fef0fc05050ede651abed13fc0b8f5473290e2950a8496fb04448dea0851cc0`.

My part: abstract, introduction, Sections 1, 2, 3, 11, 12, 13, 14, Appendices C and D, "Provenance". Sections 4 to 10 and Appendices A, B belong to two other agents; I went through them line by line once, too (see 1.2). I opened the notes from which the paper was made only after I had finished my own derivation. I have not looked at the reports of the two other agents.

## 1. Verdict

**Paper as a whole: VALID WITH MINOR FIXES.**

* I found no gap and no error in a theorem, proposition or lemma. Every statement of my part was derived again by hand, several times, before I looked at the notes.
* There are eight findings, all minor. None of them touches a proof. Two of them are wrong sentences which are not used anywhere: in a remark (F2), and on the main reason for the size of M\_0 (F8; the sizes of M\_0 and rho\_0 which the introduction names are true bounds, but far too optimistic as a description of what the proof gives). The others concern the wording of a dependence (F1), a reservation on novelty (F3), credits (F4, F5), the history in "Provenance" (F6) and the plan in Section 1.4 (F7).
* I wrote corrected texts for all findings. With them the `.tex` compiles (Tectonic 0.15.0, 64 pages, no undefined reference or citation).

### 1.1 Numbered statements of my part

| Statement (line) | Verdict | On what the constants depend (checked) |
|---|---|---|
| Theorem 1 (144), given Theorem 2 | VALID | M\_0: d. gamma\_0, rho\_0: d, W. C\_1, c\_1, A\_0: d, W, b\_\*, C\_a |
| Corollary (175) | VALID | n\_0 depends on V, respectively on (V,z) |
| Theorem 2 (203), statement and use | VALID (proof: Sections 4 to 10, see 1.2) | M\_0: d, K\_0. rho\_0: d, gamma\_0. C\_1, c\_1, A\_0: d, W, r\_T, b\_\*, C\_a and the constants of (H) |
| Remark after Theorem 2 (211) | VALID | |
| Lemma 1 (231) | VALID | gamma, C: W only. Uniform in n, x, y, in all W > 0 and all energies |
| Lemma 2 (286) | VALID | t\_0, C: W only |
| Lemma 3 (336) | VALID | C: W only |
| Lemma 4 (359) | VALID | c\_3, C: W only. Order: C\_4, C\_5, then c\_3, then C\_6, then C |
| Remark after Lemma 4 (435) | VALID | |
| Proposition 1 (441) | VALID | C: W only |
| Proposition 2 (462) | VALID | gamma\_0 = gamma/2, C\_H: W. K\_0 = 4608, c\_H = 1, N\_0 = 1000 absolute |
| Lemma 17 (1349) | VALID | constant 3; mu: d, W |
| Lemma 18 (1361) | VALID | L\_0: d. C: d, W, uniform in c |
| Proposition 3 (1375) | VALID | K\_0 = 56d+41, N\_0 = L\_0: d. gamma\_0, C\_H: d, W |
| Remarks 1 and 2 in 11.4 (1508, 1510) | VALID | |
| Remark 3 in 11.4 (1512) | VALID WITH MINOR FIXES (F2) | not used anywhere |
| Lemma 26 (2002) | VALID | no constant |
| Lemma 27 (2074) | VALID | exact identity |
| Lemma 28 (2097) | VALID | C: d, W |
| Lemma 29 (2111) | VALID | explicit |
| Lemma 30 (2133) | VALID | C: d, W |
| Lemma 31 (2151) | VALID | C\_t: d, W, t |
| Lemma 32 (2186) | VALID | C: d, W |
| Lemma 33 (2207) | VALID | c\_4: d, W |
| Lemma 34 (2267) | VALID | explicit, linear in m/W |

### 1.2 Numbered statements of the two other parts

The detailed audit of these parts belongs to the two other agents. Because Theorem 1 depends on them, I went through them line by line once, after a first reading, and recomputed all formulas, exponents and choices of constants by hand. I found no gap and no error; only the wording findings F1 and F8 concern these sections. This is one pass by one reader, not the repeated check which I made for my own part.

| Statement (line) | Verdict after one complete pass |
|---|---|
| Lemmas 5 to 13 (578, 596, 652, 706, 750, 780, 882, 927, 969) | VALID. Constants: d, W, r\_T, b\_\*, C\_a, (H); the numbers C' in ≺, ell and L: d only |
| Theorem 3 (1034) | VALID; all objects in its statement are defined |
| Lemmas 14 to 16 (1178, 1210, 1272) | VALID; Lemma 14 (compactness) checked several times, because (a) needs it |
| Lemmas 19 to 25 (1626, 1650, 1736, 1755, 1763, 1813, 1840) | VALID |

## 2. Findings

Severity: *minor* = no mathematical statement of the paper changes; *cosmetic* = history or form.

**F1 (minor, wording; line 489, beginning of Section 4).** "$`d,T,W,b_*`$ and $`C_{𝔞}`$ are given. $`C`$ and $`c>0`$ denote constants which depend only on these quantities and on the constants in (H)". So the constants may depend on T. Theorem 2 claims more: C\_1, c\_1, A\_0 depend on T only through its range r\_T. The stronger claim is true: T enters Sections 4 to 10 only through (H) and through the equation in (A5) (line 1168): its limit needs the finite range (line 1203), and the uniqueness of the solution in ℓ² needs that T is bounded. No constant comes from there.

Text: "$`C`$ and $`c>0`$ denote constants which depend only on $`d,W,r_T,b_*,C_{𝔞}`$ and on the constants in (H), and".

**F2 (minor, but the sentence is wrong; line 1512, Remark 3 in Section 11.4).**

(i) "The proof of Lemma 4 gains a small factor from each of many groups of sites. This cannot be done for $`d\ge2`$." The paper does it itself: in Lemma 33 every one of S^d small cubes gives a factor, see (D.11), and Section 0.4, item 1, says so ("a related argument").

(ii) "In a larger box one expects the same, near a slightly different set of potentials." "The same" would be that the gradient vanishes. This is not what one expects. Let u be a neighbour of the square. At potentials for which the combination of the four eigenvalues is balanced on the square, the gradient at u is in second order ½[α²f(E\_3) + β²f(E\_4) − f(p)] with f(z) = (z − V\_u)^(-2), α² + β² = 1 and E\_3, E\_4 = p ± O(1); by the convexity of f this is about 6/(V\_u − p)^4 > 0 in the example. So the gradient is small for large W, but in general not zero. My minimization over the four potentials of the square, with random fixed potentials outside, confirms it: the smallest value of max|gradient| is 0 for the isolated square, 7e-2 to 1e-1 for a 6×6 box with W = 10, 4e-3 to 3e-2 for W = 30, and 6e-6 to 2e-4 for W = 130.

An earlier auditor had already corrected exactly this point in the note on d ≥ 2 ("small, according to second-order perturbation theory, near a set which is given by two conditions"). The correction was lost when the remark was shortened. So the sentence of "Provenance" that the corrections of the auditors "are contained here" is not quite true at this place, until F2 is repaired. The remark is not used in any proof.

Text (complete): "3. The proof of Lemma 4 gains a small factor from each of many groups of six consecutive sites. In Appendix D the same is done with small cubes in a cube of the fixed side $`L_0`$; there the constants depend on $`W`$, and the lower bound for $`\psi_1`$ on all these small cubes holds only with large probability (Lemma 32). The following example shows that for $`d\ge2`$ and large $`W`$ the gradient can be very small as soon as only two conditions on the potential are satisfied. […] In a larger box with large disorder one expects, by perturbation theory, that the gradient is small, but in general not zero, near a slightly different set of potentials, which is again given by two conditions. This is no contradiction […]" (the rest unchanged).

**F3 (minor; line 85, Section 0.3).** "(In dimension $`d\ge2`$ this statement has the reservations which are explained in Section 14: we do not know whether the theorems of [FSW86] and [CLZZ26] apply to the equation." Section 14 makes these reservations twice (lines 1570 and 1588) without a restriction on d, and according to Yuan the theorem of [FSW86] is stated on Z^d for every d. So for d = 1 the introduction claims more than Section 14. Delete "In dimension $`d\ge2`$": "(This statement has the reservations which are explained in Section 14: …".

**F4 (minor, credits; line 1570, Section 14).** The paper reports only Yuan's sentence that the theorem of [FSW86] "can also be applied" to an equation with hopping, and adds "We do not know what is proved in that section." Sources which the paper cites, partly at the same pages, say more, and in favour of the paper:
* [Bo04, p. 243]: "The main result of [34] is the construction of tori of full dimension for (3.24) with ε = 0"; [34] is [FSW86], and (3.24) with ε ≠ 0 contains the hopping.
* [Bo06, p. 184]: Theorem 1.1 states a theorem of the same authors for ε = 0 (the reference there is another paper of 1986, in Lecture Notes in Physics 262), and the case ε ≠ 0 is posed as a problem on the same page.
* [JKA10, p. 2 of the preprint]: these tori were proved to exist "only in a special family of modified random DNLS-type systems not including eq. (1)"; eq. (1) is the random DNLS with hopping in d = 1.
* [Au22, Section 3.1, p. 9 of the preprint]: "They also conjecture that their theorem remains still valid in general for lattice Hamiltonian where the linear spectrum exhibits complete Anderson localization".
The companion paper [Tor] reports these sentences. They belong also here, because the claim of novelty rests on them. I wrote a text for this.

**F5 (minor, completeness; line 1578, "Long times").** Two results for t → ∞ are not mentioned, although they concern exactly the data which Theorem 1 does not cover (finite support):
* W. De Roeck, L. Giacomin, A. Hannani, F. Huveneers, Nonlinearity 39 (2026), no. 4, 045002; arXiv:2502.02344v1, Theorem 1 and Remark 2: for two disordered chains with quartic coupling of neighbours, without linear hopping, and data with finite support, almost surely max ≥ exp(−2(log t)^(3/4)) for all large t.
* [LT, Theorem 1], a companion paper which is already cited for its Theorem 2: for d = 1, fixed hopping, almost every potential and every datum ≠ 0 in ℓ², max\_x |q\_x(t)|² ≥ exp(−C(log t)^(3/4)) for all large t.
They do not weaken the claim of novelty, because they do not exclude spreading. I wrote three sentences and a new entry [DGHH26] of the bibliography.

**F6 (cosmetic; line 2316, "Provenance").** "a fifth agent read Sections 1 and 4–10 again for general d" and "was audited by two agents": the fifth agent is one of these two. So there were six auditors, not seven. All other statements of "Provenance" agree with the reports in the repository.

**F7 (minor, readability; line 217, Section 1.4).** The plan of the proof does not describe the sections as they are: "the scheme of the boxes and of the normal forms (Section 4), the frozen eigenfunctions (Section 5), the parameters (Section 6), two steps of the normal form (Sections 7 and 8)". Section 4 contains numbers, good potentials and classes of functions, but no boxes of parameters and no normal form. The first normal form is Section 5. Section 7 contains coordinates around the given point. Only Section 8 is a step of the normal form.

Text: "the numbers of the proof, good potentials and classes of functions (Section 4), the first normal form, in the eigenfunctions of a fixed good potential (Section 5), the effective potential, the boxes of parameters and the first exclusion (Section 6), coordinates around the given point (Section 7), the second normal form (Section 8), the abstract KAM theorem and its application (Section 9), …".

**F8 (minor, honesty of the limits; one sentence is wrong; lines 75, 187 and 1336, Sections 0.2, 1.2 and 10.5).** The paper names as sizes: M\_0 "more than 1.8·10^6" for d = 1, "more than 6·10^4" for d = 2, rho\_0 "less than 10^(-5) gamma\_0". These bounds are true, but they use only beta ≤ 1/100. The proof needs more: C'·beta ≤ kappa/1000 = 1/32000 for every number C' which occurs in the relation ≺ (Sections 4.1 and 10.5), and numbers C' ≥ 1 occur at once (the bound for the divisors in the proof of Lemma 7 contains a\_j^(-beta); (5.3) contains a\_j^(-4beta)). Therefore
* M\_0 ≥ 4K\_0/beta ≥ 1.28·10^5 K\_0, that is more than 5·10^8 for d = 1 and more than 10^7 for d = 2, and really still more, since C' grows with the number of the steps;
* rho\_0 = beta/(ell\_\* C\_0) ≤ 10^(-8) gamma\_0, already with ell\_\* ≥ 10 and gamma\_0 C\_0 ≥ 1205. As the proof is written, ell\_\* is at least 10^293 (Lemma 5 multiplies the range by at least 10, and it is applied K\_1 + 1 ≥ 293 times in the proof of Lemma 7), so rho\_0 is below 10^(-300) gamma\_0. A more careful count of the ranges would improve this, but nobody has made it.

The sentence "For M\_0 in dimension one the main reason is that the lower bound for the combinations of four eigenvalues in Section 3 has a very bad exponent" (line 187) is wrong: the factor 4/beta ≥ 128000 is larger than K\_0 = 4608. Even with K\_0 = 97 (Remark 2 in Section 11.4) M\_0 would be more than 10^7. Section 13, item 3, describes the situation correctly; it names beta and the exponential growth of ell\_\*. So the introduction is more optimistic than Section 13, and a reader will believe that the class of data is larger than it is. No theorem changes.

Text: line 75 "more than $`5\cdot10^8`$ for $`d=1`$, and more than $`10^7`$ for $`d=2`$. The rate $`\rho_0`$ is less than $`10^{-8}`$ times the rate of the decay of the eigenfunctions, and $`A`$ has to be extremely small. (These are only bounds for $`M_0`$ and $`\rho_0`$; the values which the proof gives are still much worse, see Section 10.5.)"; line 187 the same numbers and "The main reason is the number $`\beta`$ of Section 4.1: it has to be so small that it absorbs the losses in all steps of the two normal forms. For $`M_0`$ in dimension one another reason is that the lower bound for the combinations of four eigenvalues in Section 3 has a very bad exponent."; line 1336 the short computation above in place of "In particular $`M_0\ge4K_0/\beta\ge400K_0`$."

## 3. Record of the check, in seven groups (a) to (g)

### (a) Section 1

* *Definitions.* Profile, rates, (H), the equation, the data, the probability space, almost periodic functions and all objects in (a) to (d) are defined before they are used. The three examples of profiles are correct: for w\_x^(-M) use w\_y ≤ w\_x(1+|x−y|) and (1+r)^M ≤ C e^(rho\_0 r); the dependence of C\_a on M, rho, varsigma is stated (line 132). It matters: C\_a tends to infinity for rho → 0, so for a fixed A\_0 the theorem says nothing about flat profiles of a fixed total norm.
* *Order of the constants.* beta and ell\_\* depend on d only and are chosen from the finite lists of losses of Sections 4 to 10; then C\_0 (d, gamma\_0), M\_0 = max(4K\_0/beta, 200d), rho\_0 = beta/(ell\_\* C\_0). Then come b\_\*, C\_a and at last C\_1, c\_1, A\_0. There is no circle. The sizes of M\_0 and rho\_0 which the introduction names are true as bounds, but see F8.
* *Theorem 1 from Theorem 2.* Proposition 2 and Proposition 3 give (H) with K\_0 depending on d only and gamma\_0 depending on d, W. So M\_0 depends on d only, and rho\_0 on d and W, as claimed.
* *Corollary.* Chebyshev gives C\_1 A^(2c\_1/3) for the bad potentials and C\_1 A^(c\_1) for the bad pairs. Both are summable over A = 2^(-n). "For almost every potential" is meant for fixed b, a, alpha\_0, and this is said.
* *"The laws of the data for different A are mutually singular"*: correct (the essential supremum of |q\_x|²/a\_x along infinitely many sites determines A).
* *Probability space.* V and z are independent and P is their joint law everywhere. In Section 6 the pair (V, q(0)) restricted to a box is uniform on Q × An\_N, and U is orthogonal; so (h, u) is uniform on the set U of (6.1). In Section 10 the good sets are events in the infinite product space which depend on the restriction to Λ\_N.
* *Finite boxes.* (H) is an assumption on H\_{V,N} on Λ\_N with Dirichlet conditions, uniformly in N. The torus is constructed for the restriction of the equation to Λ\_N, with bounds which do not depend on N. Lemma 14 passes to the limit along a subsequence which may depend on (V,z); the limit is the solution on Z^d, because a solution with values in ℓ² is unique. It is used that P(limsup of the good events) ≥ limsup of the probabilities. No relation between the labels in different boxes is needed, and none is claimed.
* *Scaling, sign of the hopping*: correct.

### (b) Section 2

* *Change of variables.* With V\_1 = λ − z\_1, V\_k = λ − z\_k − 1/z\_{k−1}, V\_n = λ − 1/z\_{n−1}, multiply the k-th row of the Jacobian by φ(k)² and add: only the entry ∂/∂λ survives. The modulus of the determinant is Σφ(k)²/φ(n)² = φ(n)^(-2) for a normalized φ. Checked also symbolically for n = 2, …, 5. Almost every V has exactly n preimages.
* *Operators.* T\_1 = 𝒞𝖩 with 𝖩 unitary in L² and ‖𝒞‖ ≤ 1. The integration over z\_y, …, z\_{n−1} after ζ = 1/z gives factors 1; the case y = n is treated. Constant (W+4)/W.
* *Two steps.* ‖T\_1²‖² ≤ 1 − δ: if not, h and 𝖩h are both nearly band-limited to |k| ≤ 1/8, so each has norm \< 0.29 + 0.1 on [−1,1]; but ‖h‖² is the sum of the two squares, \< 2·0.39² \< ½. The argument does not depend on λ, because |ϱ̂| does not. So all energies in [−2, W+2] and all W > 0 are covered; δ depends on W only (δ → 0 for W → 0 is allowed).
* *Uniformity in the box:* the estimate is for all intervals and all n.
* *Centre and labels.* x\_j is the first maximum point of |φ|. The counting (2.9) gives |x\_j − j| ≤ 2 + (8/γ) log(t w\_{x\_j}). The exponents 3, 8, 24 and −3 are right. The labels depend on the box; consistency for different boxes is not needed (see (a)).

### (c) Section 3

* *Formulas (3.4) to (3.7)* are exact consequences of the difference equation; for m = 3 the artificial E\_4 = W + 4 makes the degree uniform. Also checked in exact arithmetic for seven patterns with m = 3 and m = 4.
* *Division:* the coefficient of E^0 is not needed. Correct.
* *Step 2 (a):* five sites, κ/κ\_1 = κ\_2²; the restricted variable is V\_{x+1} and the bound depends on V\_z, z ≤ x. *(b):* the ranges of sites for [E²]F, [E²]G, [E]F and for the comparison of G\_{y−2}, G\_{y−1}, G\_y are right: all comparisons use only the six sites and the five equations. (3.9) restricts V\_y to a set of measure C(κ\_1/κ\_2)^(1/2) = Cκ\_2 which depends on V\_z, z ≤ y − 1.
* *(b2):* evaluation at E = E\_1 leaves l\_1ψ\_1(x)²P\_1(E\_1), |P\_1(E\_1)| ≥ (g/2)³. This replaces the determinant argument. *Nearly equal eigenvalues* are excluded by the event 𝗀 ≥ g; the approximating net points still have distances ≥ g/2. *Coinciding indices* are the patterns with ±2 (m = 3), and (2,−2) is reduced to Lemma 3.
* *Why 12 numbers:* E\_i and two neighbouring values determine a solution of a difference equation of second order when V is given.
* *Product of the conditional probabilities:* the event for a group depends on V\_z, z ≤ y + 1; the next group starts at y + 3. The numbers E\_i and the initial values are fixed net points, not eigenvalues, so conditioning is legitimate. (C\_5κ\_2)^70 = Cκ^14.
* *Covering:* (C/κ)^12 net points, n positions x\_0, two directions, finitely many patterns: Cnκ². 421 sites on one side exist, since n ≥ 1000. The constant 13 in (3.8) is fixed before C\_6, so there is no circle.
* *From the gradient to the probability (Proposition 1):* one coordinate V\_y with |∂\_y f| > κ at the given V; [0,W] is divided into C/(κg) intervals of length κg/32; on an interval which contains such a point 𝗀 ≥ g/2, |∂\_y²f| ≤ 16/g, |∂\_y f| ≥ κ/2, so f is monotone there and |f| ≤ η has measure ≤ 4η/κ. Sum over n^4 choices of indices and n of y: n^15 g^(-31) η, and g = η^(1/32).
* *Proposition 2:* varsigma\_0 = 576 gives (t w\_x r)^(-18) and Σ\_r r^(15−18) \< ∞; η ≥ Q^(-6·576); K\_0 = 8·576 = 4608. The transfer from Λ\_N to B(x\_j, r) (restrictions, different k(i)) is correct.

### (d) Section 11, Appendices C and D

* *Fractional moments:* D\_1 = (8/W)^(1/2) is the supremum of 𝔼|V − v|^(-1/2); q = 2dD\_1 = (32d²/W)^(1/2) \< 1; |I|/W = 1 + 4d/W ≤ 3; mu = ½ log(W/32d²). Correct, for every finite set.
* *Appendix D.* Lemma 27: the coefficients 1, E, E² − vE + 2d − 3 and 0, 1, E − v are right (also checked exactly for d = 1, …, 4). Lemma 28: monic polynomials of degree 0, 1, 2, 3. Lemma 30: nested intervals, dyadic decomposition. Lemma 31: the four steps are right; the large coefficient of det M' belongs to a shortest path. Lemma 32: the spectrum of A is avoided almost surely. Lemma 33: q = m(2 + 2dL\_0^(d−1)); 2q ≤ 32 d 7^(d−1) S^(d−1), νS^d/16 = 36 d 7^(d−1) S^(d−1), so the net is paid. Lemma 34: degree of P\_b at most mn^(m−1). End of the proof: n^14 and u^(-4), so (n^14 η)^(1/5).
* *Proposition 3:* (6d+14)/mu, 5d+11, mu K = 464d + 360, varsigma = 14d + 10, 4·varsigma + 1 = 56d + 41 are right; Hall's condition is proved with the trace argument; the sums over x and r converge because (14d+10)/5 > d and ≥ 2 + 14d/5. (The paper needs only Chebyshev here, no Borel–Cantelli.)
* *Numerical test of Lemma 18* (evidence only): see Section 5.

### (e) Sections 12 to 14 and the literature

Section 12 agrees with the proofs. Section 13 names all limits which I could find (finite support, fast decay, exceptional set for each A, size of M\_0 and rho\_0, small disorder for d ≥ 2, other hopping, other laws, other nonlinearities, prescribed data, stability). No sentence on what is new is too strong, after F3. The sizes of M\_0 and rho\_0 in the introduction should be corrected (F8). The quotations are correct; details in Section 6.

### (f) Attempt to refute Theorem 1 with physics

No contradiction.

* *Numerics on spreading* (Pikovsky–Shepelyansky, the review [FKS12], and others) are for one or a few excited sites, or for packets of moderate or large density. Theorem 1 excludes data with finite support and is about A → 0 for a fixed profile. For a fixed profile the number of sites with an amplitude comparable to A is fixed; the probability of a resonance at the site x is of the order of a power of a\_x, and Σ\_x a\_x^c → 0 for A → 0. For 𝔞\_x = max(1,|x|)^(-M) with M ≥ M\_0 > 5·10^8 (F8) all sites with |x| ≥ 2 have amplitudes below 2^(-M), so numerically the datum is a packet on {|x| ≤ 1}. For 𝔞\_x = e^(-ρ|x|) about 1/ρ sites are excited; the theorem says nothing uniform for ρ → 0.
* *Expectations for small norm:* [JKA10] and [Au22] predict tori with a probability which tends to one when the norm tends to zero. Ivanchenko, Laptyeva and Flach (arXiv:1108.0899v1, abstract) report for every small nonlinearity a positive probability that localization breaks down, which increases with the energy, and which stays positive for wide packets of a fixed total energy. This is consistent with the exceptional set of probability C\_1A^(c\_1), and with the fact that nothing uniform is claimed for flat profiles (C\_a → ∞).
* *Conserved quantities:* norm and energy are constant on the torus; they give no obstruction. [KKFA08] excludes complete spreading for large amplitudes only.
* *Where the statement would be implausible:* data with a density that does not decay, or infinitely many independent chances of the same size. Both are excluded by the condition 𝔞\_x ≤ C w\_x^(-M\_0).
* *Small simulation* (81 sites, W = 4, 96 pairs (V,z), t ≤ 3·10^5, symplectic splitting; `dnls_actions.py`): see Section 5. The share of pairs for which every action changes by less than one half is 0.97 or more for A ≤ 1e-4 for both profiles, but only 0.08 (A = 1e-4) and 0.27 (A = 1e-5) for one excited site. This fits the picture of Theorem 1 and of item 1 in Section 13.

### (g) Form

* The author line and the PDF author are exactly "Curated by Paata Ivanisvili". No affiliation, no address, no e-mail.
* The abstract, Section 0.5 and "Provenance" say that the proofs were generated using Grok Bot using Grok Build and that no human has checked them.
* "Provenance" and Section 14 name files and folders of the public repository.
* The abstract and the introduction claim nothing that is not proved (after F3; the sentence on the reason for the size of M\_0 is wrong, F8).
* In this version the sentences on the audits of the paper were still missing in "Provenance". Title page and margins of the PDF are in order. I compared the 374 links to formulas in the PDF with the printed numbers: all point to the right formula, only the links to (D.1) jump to (D.0) a few lines above on the same page.

## 4. Two second derivations

I chose the two steps on which (H) depends most: Step 2 of Lemma 4 (d = 1) and the lower bound for eigenvectors, Lemma 32 (d ≥ 2).

### (A) Lemma 4, Step 2, by moments instead of polynomials in E

Let S^k(x) = Σ l\_i E\_i^k ψ\_i(x)², C^k(x) = Σ l\_i E\_i^k ψ\_i(x)ψ\_i(x+1). Multiply ψ\_i(x+1) + ψ\_i(x−1) = (E\_i − V\_x)ψ\_i(x) by l\_iE\_i^kψ\_i(x), respectively by l\_iE\_i^k(ψ\_i(x−1) − ψ\_i(x+1)), and sum:

```text
S^{k+1}(x) = V_x S^k(x) + C^k(x) + C^k(x−1),
C^{k+1}(x−1) − C^{k+1}(x) = V_x (C^k(x−1) − C^k(x)) + S^k(x−1) − S^k(x+1).
```

Let S^0 = O(κ) on y−3..y+2, and, after part (a), C^0 = O(κ\_1) on y−3..y+1. Then in turn, with errors O(κ\_1):

```text
S^1 = 0 on y−2..y+1;   C^1 = γ on y−3..y+1;   S^2 = 2γ on y−2..y+1;   C^2 = γ_2 on y−2..y;
S^3(x) = 2γV_x + 2γ_2 for x = y−1, y;   C^3 = γ_3 on y−2..y;   S^4(y) = 2γV_y² + 2γ_2V_y + 2γ_3,
```

where γ, γ\_2, γ\_3 are the values of C^1, C^2, C^3 at y−1 and depend on V\_z, z ≤ y−1, only. For m = 4 let Π(E−E\_i) = E^4 + p\_3E³ + p\_2E² + p\_1E + p\_0. Since Σ\_k p\_kS^k(y) = 0,

```text
| γV_y² + (γ_2 + p_3γ)V_y + (γ_3 + p_3γ_2 + p_2γ) | ≤ Cκ_1 .
```

So V\_y lies in a set of measure C(κ\_1/κ\_2)^(1/2) = Cκ\_2, unless |γ|, |γ\_2| ≤ Cκ\_2. In the second case S^0, …, S^3 are O(κ\_2) at y−1 and y, and the combination with the coefficients of Π\_{i≥2}(E−E\_i) gives |l\_1| ψ\_1(x)² Π\_{i≥2}|E\_1−E\_i| ≤ Cκ\_2, i.e. ψ\_1(y−1)² + ψ\_1(y)² ≤ Cκ\_2g^(-3). For m = 3 the characteristic polynomial is cubic and gives 2γV\_y + 2γ\_2 + 2p\_2γ = O(κ\_1), a linear restriction; the rest is the same. This is (3.9) and (3.10), with the same six sites and without the artificial E\_4. (It is close to an older form of this step in the note; the formulas agree with the ones of the paper: γ' = γ\_2 + p\_3γ, γ'' = γ\_3 + p\_3γ\_2 + p\_2γ. Checked in exact arithmetic, `check_second_derivations.py`.)

### (B) Lemma 32 in a qualitative form, by fractional moments, without Lemma 31 and without minors

*Claim.* There are t > 0, depending on d only, and C, depending on d, W only, such that for neighbours x, y ∈ Λ, for A = H\_Λ with V\_y replaced by 3W\_1, and for real E ∈ [−W\_1, W\_1]: 𝔼|g(E)|^(-t) ≤ C, where g(E) = ⟨δ\_x, (A−E)^(-1)δ\_y⟩.

This is sufficient: as in the paper, an eigenvector with ψ(y)² ≥ h and ψ(x)² ≤ θ has an eigenvalue E with |g(E)| ≤ θ\_1 = (θ/h)^(1/2)/(2W\_1), and averaging over V\_y (Lemma 29(a)) gives the probability ≤ C h^(-1)θ\_1^t. For points at a distance ≤ dL\_0 go along a path, with bounds h\_0 > h\_1 > … such that each step has a small probability; the number of steps depends on d only, hence so do the exponents.

*Factorization.* G\_B denotes the resolvent of the restriction to B at the energy E, and χ\_x the sum of the unit vectors of the neighbours of x in the set in question. Remove y, then x:

```text
g = −G_A(y,y) · G_{Λ∖y}(x,x) · (1 − F),    F = ⟨χ_x, G_{Λ∖{x,y}} χ_y⟩,
1/G_A(y,y) = 3W_1 − E − ⟨χ_y, G_{Λ∖y}χ_y⟩,    1/G_{Λ∖y}(x,x) = V_x − E − ⟨χ_x, G_{Λ∖{x,y}}χ_x⟩.
```

*A priori bound:* 𝔼|G\_B(u,v)|^s ≤ C\_s for 0 \< s \< 1, uniformly in B, E, u, v. For u = v integrate over V\_u. For u ≠ v, G\_B(u,v) = −b/(αδ − b²) with α = V\_u + a, δ = V\_v + a', and a, a', b independent of V\_u, V\_v. If |b| ≤ 1, integrate over V\_u and then over V\_v. If |b| > 1: where |δ| ≥ |b|/2, integrate over V\_u; where |α| ≥ |b|/2, integrate over V\_v; elsewhere |αδ − b²| ≥ ¾b². So the first two factors of g have inverse moments of every order \< 1.

*The factor 1 − F.* Let x' ≠ y be another neighbour of x (there are at most 2d − 1), v = V\_{x'}, and let B be the current set. Then

```text
1 − F_B = A_0 − β/(v − c),   A_0 = 1 − F_{B∖x'},   c = E + ⟨χ_{x'}, G_{B∖x'}χ_{x'}⟩,   β = ⟨χ_x,u⟩⟨u,χ_y⟩,  u = δ_{x'} − G_{B∖x'}χ_{x'},
```

and A\_0, β, c do not depend on v. Hence

```text
𝔼_v|A_0 − β/(v−c)|^(-t) = |A_0|^(-t) 𝔼_v ( |v−c| / |v − c − β/A_0| )^t ≤ C |A_0|^(-t) (1+|c|)^t ,
```

and by Cauchy–Schwarz and the a priori bound 𝔼|1−F\_B|^(-t) ≤ C (𝔼|1−F\_{B∖x'}|^(-2t))^(1/2). After all other neighbours of x have been removed, χ\_x = 0 and F = 0. So 𝔼|1−F|^(-t) ≤ C if t is small, depending on d. Hölder's inequality for the three factors gives the claim. ∎

With this in the place of Lemma 32 the rest of Appendix D gives (11.2) with other exponents which depend on d only, and then (H) with another K\_0(d). So the qualitative content of Proposition 3 and of Theorem 1 does not depend on the argument with minors in Lemma 31. (The formulas were also checked numerically.)

## 5. Numerics (evidence only, no proof)

All programs are in `checks/paper-all-times-1/`; the file `README.md` there says which program belongs to which test.

* *Exact checks:* (3.4) to (3.7) for seven patterns (m = 3 and m = 4) with rational data; the Jacobian for n = 2, …, 5; Lemma 27 for d = 1, …, 4; the degrees in Lemma 28; the example of period 2 after Lemma 4; the characteristic polynomial of the four sites in Remark 3.
* *Lemma 18* (`lemma18.py`): P(min |c·E| ≤ η) for the patterns (1,−1), (2,−1,−1), (1,1,−1,−1), (1,1), (1,1,1), (1,−2), for d = 1 with n = 6, 8, 12, 16 and d = 2 with the sides 2, 3, 4, W = 1, 5, 40, 150. The probability is linear in η for small η, much smaller than the bound (n^14 η)^(1/5); no resonance persists. Only for the 2×2 square with W = 1 the decay is a little slower (7.0e-2, 1.3e-2, 2.0e-3, 2.9e-4 for η = 1e-4, …, 1e-7), as one expects from η log(1/η) at the saddle described in Remark 3.
* *Gradient* (`grad.py`): smallest max\_y|gradient| over all quadruples in the sample: 1.6e-5 (2×2), 3.8e-3 (3×3), 1.3e-2 (4×4 and 5×5), ≥ 6e-3 (chains with n = 8, …, 30).
* *Remark 3* (`remark3.py`): see F2.
* *Second derivation (B)* (`check_second_derivations.py`): the factorization holds up to rounding; the means of |g|^(-1/4) and |g|^(-1/2) for neighbours in boxes of side 3, 5, 7 (W = 3, five energies) do not grow with the box.
* *Part (f)* (`dnls_actions.py`, output `dnls_actions.txt`): chain of 81 sites, W = 4, 96 pairs (V,z), t ≤ 3·10^5. Share of pairs for which all actions ⟨ψ\_j,q⟩² with centre at a distance ≥ 8 from the ends change by less than one half, and mean number of eigenfunctions with a larger change:

| profile of \|q\_x(0)\|² | A = 1e-1 | 1e-2 | 1e-3 | 1e-4 | 1e-5 |
|---|---|---|---|---|---|
| A e^(−0.1\|x\|) | 0 / 63.7 | 0 / 15.4 | 0.531 / 0.79 | 0.969 / 0.03 | 1 / 0 |
| A max(1,\|x\|)^(−4) | 0 / 46.0 | 0.021 / 5.8 | 0.688 / 0.44 | 0.979 / 0.02 | 1 / 0 |
| one site | 0 / 54.1 | 0 / 15.9 | 0 / 6.4 | 0.083 / 3.3 | 0.271 / 1.7 |

  For the first two profiles the median of the largest relative change is proportional to A for small A (0.47, 0.053, 0.0053 and 0.23, 0.031, 0.0028 for A = 1e-3, 1e-4, 1e-5). For one excited site the distant actions are only exponentially small tails, and a small coupling changes them by large factors. Such data are excluded by the theorem.

## 6. Sources

*Opened by me at the place which the paper cites, and in agreement with it:* [Bo04, pp. 241–243] (English text at mathnet.ru), [Bo06, p. 184] (Project Euclid), [BW08, (1.4), p. 4], [JKA10] abstract and p. 2, [BCGP24] abstract and Section 1.1, [LW24] Theorem 1.1, Section 3, Appendix A, [FKS12] p. 2 and Section 5.1 (iv), (vi), [Au22], [Yu14] pp. 1–3, [WZ09] p. 2 and Theorem 1.1, [MSWZ26] pp. 2, 3, 5, [KKFA08] pp. 1–2, [FKS08a] Theorem 7, [AW09] Theorem 3.1, [DHP25] Theorem 5 and p. 4, [CGK09] Theorems 2.1 and 2.3, [Kl11] Lemma 2.4(2), [Da11] (38), (39), Theorem 4.1, [EK16], [CSZ21], [TL26], Zbl 0629.60105, the note of withdrawal of arXiv:2008.10171. The bibliographic data agree with Crossref. The descriptions of [Eig], [LT], [Tor] agree with the files in the repository.
*Only abstracts:* [CLZZ26], [Wa26], [GSW23]. *Not openly available, not read:* [FSW86], full texts of [CLZZ26], [GSW23], [GSW26]. The paper says honestly that it did not have [FSW86].

*New search* (31 December 2026; about 50 queries to the arXiv, OpenAlex, the web and one more search service; 2020 to 2026) for invariant tori, almost periodic solutions or localization for all times for the random discrete Schrödinger equation with typical data: I found no other proof for fixed hopping. Nearest results: Biasco–Corsi–Gentile–Procesi (circle, cited); De Roeck et al. 2026 (lower bound for the maximum, F5); Bottini–Corsi arXiv:2612.20670v1 and Corsi–Gentile–Procesi arXiv:2404.09025v1 (chains of rotators, large measure of tori); Hu–Sun arXiv:2603.09243v1 and Dong–Jian–Yuan arXiv:2609.22808v1, 2611.26634v1 (finitely many frequencies or other potentials). A search cannot prove that nothing exists.

## 7. Comparison with the notes

After my own derivation I read the list of checks of the author of the paper (it is not published), and `CORRECTIONS.md` and the earlier audits of the notes in `targets/p130`. They agree with my results at every point of my part, except for two sentences. (i) F2: a correction of an earlier auditor was lost. (ii) F8: the note on d = 1 said that the bad exponent in Section 3 is "one reason" for the size of M\_0, and the note on d ≥ 2 that M\_0 "is in fact much larger" than 400(56d+41); in the paper "one reason" became "the main reason", and the second warning is missing. The list of checks of the author says that the two numbers are lower bounds only; the introduction does not make clear how far they are from the truth.

## 8. Is the paper readable?

Yes, for an expert in KAM theory or random operators. The introduction names the difficulty and the four ideas, the limits are stated before the theorem, and every section says what it needs. Three remarks, no findings:
* The letters κ, g, η, ε, s, T\_i, K\_1, Q have different meanings in different sections; the paper says so in Section 1.4 and at the beginning of Section 11. A reader who jumps into Section 11 needs this warning, and it is there.
* Only two passages of my part are wrong: Remark 3 in 11.4 (F2; one could also delete it) and the sentence on the main reason for the size of M\_0 in Section 1.2 (F8).
* Section 12 repeats what can be seen in the proofs; it is useful for comparing d = 1 and d ≥ 2 and does no harm.

## 9. What I did not check

* Sections 4 to 10 and Appendices A, B more than once line by line (see 1.2).
* The texts named in Section 6 as not available.
* Optimality of any constant.
