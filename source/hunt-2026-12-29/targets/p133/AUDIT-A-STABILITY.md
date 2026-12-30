*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object (`STABILITY.md`) is the version before `NOTE-STABILITY-DIMENSION-1.md`; the findings are carried out there. The programs are in `checks/stability-audit-a`. sha256 of the original report: 3840b296df1f697a2d2d94986666b0429c0bd7bd12651eee3e1e0e7e4d82e9e0.*

# Audit A of "Stability of the pseudo-conformal blow-up solution on a finite-codimensional manifold of initial data (quintic NLS on the line)"

**Part audited:** Sections 0, 1, 2 and 7, and the interface to Sections 3–6.
**Object:** `STABILITY.md`, 108858 bytes, SHA-256 `cfa8c37c4f387a38d283cd71f11d0cc7d460b941e13d746664067b3fdf07639f`.
**Date:** 30 December 2026.

## 1. Result

**My part as a whole: VALID WITH MINOR FIXES.**

I re-derived every lemma, proposition and formula of Sections 1 and 2 line by line. I found no mathematical error, no gap, no circularity, no constant that depends on \(\tau\) or on the solution, and no estimate that uses more than \(X_N\). The fixes concern one sentence of Section 0.5, missing references and fair credit in Sections 1.2, 2 and 6, and a few half-sentences. No statement has to be changed, and no proof beyond one added sentence (F6).

To the extent of my searches the theorem is new (Section 6). The nearest known result for this equation is Krieger–Schlag 2009: codimension one, but without continuity of the corrections.

| Item | Verdict |
|---|---|
| 0.1 transformation, (0.4), (0.5) | VALID |
| 0.2 spaces, definition of submanifold | VALID |
| Theorem A (statement; agrees with what Section 4 proves) | VALID |
| Theorem B (statement; agrees with what Section 5 proves) | VALID |
| 0.5 Remarks | VALID WITH MINOR FIXES (F1) |
| 0.6 Plan | VALID |
| 1.1 Linearisation, (1.1)–(1.7) | VALID |
| 1.2 List of spectral facts, literature remarks | VALID WITH MINOR FIXES (F2, F8) |
| Lemma 1.1 (S1), (S2) | VALID |
| Lemma 1.2 (1.10)–(1.13) | VALID |
| Lemma 1.3 (S3) | VALID |
| Lemma 1.4 (S4) | VALID |
| Section 2, credit for the linear theory | VALID WITH MINOR FIXES (F10) |
| Lemma 2.1 (Jost solutions) | VALID |
| Lemma 2.2 (distorted waves) | VALID |
| Proposition 2.3 (transform, completeness, projection) | VALID (remark F6) |
| Lemma 2.4 | VALID |
| Lemma 2.5 | VALID |
| Lemma 2.6 (B1)–(B7) | VALID (remark F7) |
| Lemma 2.7, (2.16)–(2.20) | VALID |
| Lemma 2.8 (local decay) | VALID |
| Proposition 2.9 | VALID |
| Codimension \(2N+6\), (4.7)–(4.9) | VALID |
| Section 7 | VALID WITH MINOR FIXES (F5) |
| Interface to Sections 3, 4, 5 | VALID |
| Section 6 (credit, novelty) | VALID WITH MINOR FIXES (F2, F3, F9, F10; F4 recommended) |

Theorems A and B are judged here as statements and for what they take from Sections 1 and 2. I read Sections 3–5 completely for the interface and found no error there, but their verdict belongs to audit B.

## 2. Findings

None of the findings changes a statement of a lemma, proposition or theorem. F6 adds one sentence to a proof. The most important ones for a referee are F1, F2 and F10.

**F1. Section 0.5, second bullet. Minor (one sentence is stronger than what is proved).**
The text says that the correction is "quadratically small, unique and analytic in the datum". Uniqueness is proved only relative to \(\mathcal M\) (Theorem A, part 3), or in the class of Theorem A, part 4. It is not proved that no other correction gives blow-up like \(S\). Sections 6.1 and 6.5 say this correctly.
*Corrected text:* "… up to a correction in a fixed finite-dimensional space, which is quadratically small and analytic in the datum; and then the solution stays close to \(S\) up to the blow-up time. The correction is unique under the condition that the corrected datum lies in \(\mathcal M\); by Theorem A, part 4, this condition can be replaced by smallness of \(\sup_\tau|z(\tau)|_\tau\). It is not claimed that no other correction leads to blow-up like \(S\)."

**F2. Sections 1.2 and 6.4. Minor (missing references that a referee will ask for; one claim of own work is too strong).**
(S1)–(S4) are known for this operator, as the note says. But the papers that are closest to the statements and to the proofs are not cited.

*Close to the statements:*
1. Z. Li, *Mode stability for self-similar blowup of slightly supercritical NLS: II. High-energy spectrum*, arXiv:2507.11259v1 (15 July 2025), Theorem 1.1 (p. 3). For the mass-critical equation in dimensions \(1\le d\le10\), zero is the only eigenvalue, with the known generalised kernel; there are no embedded eigenvalues; the edges \(\pm1\) are not resonances. For \(d=1\) this is (S1)–(S4) together. The proof (pp. 10–13) is a virial argument under orthogonality conditions. Its main input is a coercivity estimate, Proposition 2.1(2) (p. 7), and the author writes: "We emphasize that (2) is proven with numerical help." For \(d=1\) this estimate is from F. Merle, P. Raphaël, *The blow-up dynamic and upper bound on the blow-up rate for critical nonlinear Schrödinger equation*, Ann. of Math. 161 (2005), 157–222; there three sign conditions "are checked numerically" (Lemma 11 and Remark 6, p. 217; the three values are given on p. 219). Other authors count this as a proof for \(d=1\) (G. Perelman's survey named in Section 6 below, p. 3861).
2. C. Collot, P. Germain, E. Pacherie, *Absence of embedded spectrum for nonlinear Schrödinger equations linearized around one dimensional ground states*, arXiv:2503.02957v2 (26 June 2025), Theorem 1.1 (p. 3). For every even, positive, exponentially decaying ground state with \(Q'<0\) on \((0,\infty)\) there is no \(L^2\) eigenfunction for any \(\lambda\) in the essential spectrum, edges included. This contains the part "no embedded eigenvalue" of (S3), by a different and very short proof. It says nothing about resonances (S4) or about eigenvalues outside the essential spectrum.
3. T. Kim, *Absence of non-threshold embedded eigenvalues for nonlinear Schrödinger equations*, arXiv:2610.26111v1 (19 October 2026), Theorem 1.1 (p. 2): no eigenvalue \(i\omega\) with \(|\omega|>1\), for \(d=1,2\) and all \(p>1\), and for \(d\ge3\) in the energy-subcritical range. The starting point (pp. 3–5) is a fourth-order operator that for \(d=1\) is \(\mathsf DL_+\mathsf D^*\) of (1.10), and the search for a virial identity; the end is a sign argument for the differential equation. "Note that Theorem 1.1 does not address internal modes or threshold resonances."

*Close to the proofs:*
4. Y. Martel, *Asymptotic stability of solitary waves for the 1D cubic-quintic Schrödinger equation with no internal mode*, arXiv:2110.01492v1 (4 October 2021), Lemma 2 (p. 6): \(S^2L_+L_-=M_+M_-S^2\) for general nonlinearities, derived from [CGNT, (3.25)–(3.26)] and used together with virial identities. For \(p=5\) one has \(S=\mathsf D\), \(M_-=L_-=\mathsf D^*\mathsf D\), \(M_+=\mathsf D\mathsf D^*\); one more factor \(\mathsf D\) on the left gives (1.11).
5. G. Rialland, *Asymptotic stability of solitary waves for the 1D near-cubic non-linear Schrödinger equation in the absence of internal modes*, arXiv:2310.01019v4 (26 February 2026). The same relation (Lemma 6, p. 13) and a virial identity (Proposition 2, p. 15) exclude all non-zero eigenvalues (Theorem 1, p. 2) and all resonances (Corollary 2, p. 18), for nonlinearities close to the cubic one and small frequencies. This is the strategy of Lemma 1.3. So the sentence "The use of (1.10) for (S3) and (S4) below is our own argument" is too strong.
6. J. L. Marzuola, G. Simpson, *Spectral analysis for matrix Hamiltonian operators*, arXiv:1003.2474v2, Theorem 1 (p. 4), attributed there to G. Perelman: positivity of a virial form excludes embedded eigenvalues. Their numerically assisted check of positivity was "inconclusive" for exactly this operator (Section 6.2.3, p. 33: "The critical 1D problem, with \(\sigma=2\), is also inconclusive"). (The follow-up by R. Asad and G. Simpson, arXiv:1101.2485v3, Theorem 3, p. 4, covers in dimension 1 only \(2.45<\sigma<6.13\).)

*What remains new in Section 1, as far as I can see:* the third factor \(\mathsf D\) in (1.11), which gives the self-adjoint operator \(\mathcal T_0\) with the bound (1.13); the virial identity (1.15) with the growing weight \(\sinh(\sqrt2y)\); and (S4) from positivity alone. These proofs are analytic and need neither orthogonality conditions nor numerical values. It is worth saying so. (I could not compare with [P].)

*Corrected text, new bullets in Section 1.2:*
"* Z. Li [L, Theorem 1.1] contains (S1)–(S4) for the mass-critical equation in dimensions 1 to 10. The proof is a virial argument under orthogonality conditions; the coercivity estimate used there is proved with numerical help (for \(d=1\) see F. Merle, P. Raphaël [MR, Lemma 11]).
* C. Collot, P. Germain, E. Pacherie [CGP, Theorem 1.1] and T. Kim [K, Theorem 1.1] exclude embedded eigenvalues for large classes of nonlinearities, by sign arguments for the differential equations; [CGP] includes the edges of the essential spectrum, [K] does not. Threshold resonances and eigenvalues outside the essential spectrum are not treated there.
* The relation \(S^2L_+L_-=M_+M_-S^2\) of Y. Martel [M, Lemma 2] gives (1.11) for \(p=5\) after one more factor \(\mathsf D\). It is used there together with virial identities. G. Rialland [R, Theorem 1, Corollary 2] excludes in this way all non-zero eigenvalues and all resonances for nonlinearities close to the cubic one and small frequencies. The proof of (S3) below follows this strategy, with another fourth-order operator and another virial identity.
* That positivity of a virial form excludes embedded eigenvalues was observed by G. Perelman; see [MS, Theorem 1]. For the operator considered here the numerically assisted approach of [MS, Section 6.2.3] was inconclusive."
*In Section 1.2 replace* "The use of (1.10) for (S3) and (S4) below is our own argument" *by* "The bound (1.13) for \(\mathcal T_0\), the virial identity (1.15) and the proof of (S4) by positivity are our own; the strategy for (S3), first a conjugation identity and then a virial identity, is that of [M] and [R]."
*Replace Section 6.4 by:* "(S1)–(S4) are known for this operator (references in Section 1.2, in particular [L, Theorem 1.1]). The strategy for (S3), a conjugation identity followed by a virial identity, is that of [M] and [R], and (1.11) is a variant of [M, Lemma 2]. The bound (1.13), the virial identity (1.15) and the proof of (S4) by positivity are our own; we did not find them in the literature, but we did not consult [P]."
*Add to the references:* [L], [MR], [CGP], [K], [M], [R], [MS] as listed above. (According to the bibliography of [K], [CGP] has appeared in Proc. Amer. Math. Soc. 154 (2026), no. 8, 3295–3301; according to that of [R], [M] has appeared in Prob. Math. Phys. 3 (2022), 839–867.)

**F3. Section 6.2. Minor (fair credit to Krieger–Schlag).**
The description of [KS] is correct and the quotations are exact, but only in the journal version; arXiv v1 has other wording and other page numbers. The authors' own summary is missing.
*Corrected text, add:* "The authors describe their result as 'a version of a conjecture of Perelman, establishing the existence of a codimension one stable blow-up manifold in the measurable category' (abstract). Quotations and page numbers refer to the journal version." In the reference list add to [KS]: "(Quoted from the journal version.)"

**F4. Sections 6.1 and 6.2. Recommended, not necessary (sentences in the literature that sound like the theorem).**
* [KLR] itself has a theorem with the title "Finite codimensional stability of the \(S(t)\) dynamics" (Theorem 2, p. 4), for the \(L^2\)-critical Hartree equation in \(\mathbb R^4\). It is a statement on *final* data, like Theorem 1′ of [BW]: for small radial data that are flat at \(0\) there exists a solution with this blow-up. Nothing is said on the set of initial data. The words are very close to the title of the note, so Section 6.1 should say this. *Text to add after the quotation from [KLR]:* "Theorem 2 of [KLR], with the title 'Finite codimensional stability of the \(S(t)\) dynamics', is a statement of the same kind on final data, for the \(L^2\)-critical Hartree equation in \(\mathbb R^4\) and radial data."
* K. Nakanishi, W. Schlag, arXiv:1007.4025v2 (4 March 2011), p. 6, write: "Bourgain, Wang [8] studied the conditional stability of the pseudo-conformal blowup on a submanifold of large codimension, and Krieger and the second author [39] established the existence of a codimension 1 submanifold (albeit with no regularity and in a strong topology)". A reader may take this as "already known". It should be mentioned next to the quotation from [KLR]. It is an informal description of [BW]; no manifold of initial data is stated or proved in [BW].
* Y. Martel, F. Merle, K. Nakanishi, P. Raphaël, arXiv:1502.04594v1, p. 4, on the \(L^2\)-critical NLS: "no construction of a threshold manifold has been achieved in that case". Their Theorem 1.5 (p. 3) is a \(C^1\) codimension-one threshold manifold for critical gKdV.
* K. Kim, S. Kwon, arXiv:2009.02943v2, Theorem 1.3 (p. 7): for the self-dual Chern–Simons–Schrödinger equation, equivariance index \(m\ge3\), the set of data whose solutions stay trapped near the soliton (and blow up in the pseudo-conformal regime) is a locally Lipschitz codimension-one manifold in \(H^5_m\). This is the closest theorem of this type that I found, for another equation.
* C. Collot, P. Germain, arXiv:2306.03668v1 (6 June 2023), p. 8: "Another interesting open problem would be to deal with the \(L^2\)-critical quintic Schrödinger equation". This supports the claim of novelty.

**F5. Section 7. Cosmetic.**
Also used and not listed: weak compactness of balls in \(H^N(0,\infty)\) (Lemma 2.8), monotone convergence (B2), Neumann series (Lemma 2.1). In Hardy's inequality add "\(g\) locally absolutely continuous", as in the proof of (B2).

**F6. Proof of Proposition 2.3, part 4(b). Cosmetic.**
\(\ker A^j\) is defined with \(f\in H^{2j}\), but the proof gives \(\mathrm{Ran}P_0\subset H^2\) only.
*Add:* "Since \(A\) maps \(\mathrm{Ran}P_0\subset H^2\) into itself, \(f''=-iAf+f-9wf-6w\bar f\) shows by induction that \(\mathrm{Ran}P_0\subset H^{2j}\) for all \(j\)."

**F7. Lemma 2.6. Cosmetic.** In (B3), (B5), (B6) state "for \(h,u_j\in X_N\)".

**F8. Reference [P]. Should be done before publication.**
[P] (Perelman 2001) is not open access. The authors have not consulted it, and neither have I. [KriSch1] refers to it for \(\sigma=2\), and T. Kim (p. 2 of the paper in F2) names [P] and [KriSch1] as the papers that exclude embedded eigenvalues for \(d=1\), \(p\ge5\). So somebody should look at Sections 2.1.2 and 2.1.3 in a library, also to compare the proofs. An open text that I read is G. Perelman, *On the blow up phenomenon for the critical nonlinear Schrödinger equation in 1D*, Séminaire É.D.P. 1999–2000, Exposé III (Numdam SEDP_1999-2000____A3_0), p. 4: in the space of even functions \(E=0\) has multiplicity 4, and "One can show that \(E=0\) is the only eigenvalue of \(H_0\)". It gives no proof there and says nothing about resonances.

**F9. Section 6.3. Cosmetic.**
"[MRS] contains no statement on a manifold of data" is literally too strong: Corollary 1.4 (p. 5 of arXiv v1) is titled "Instability of the manifold of forward scattering to Q".
*Corrected text:* "[MRS] does not prove that such data form a manifold (the word is used informally in Corollary 1.4 there); that solutions with the pseudo-conformal blow-up speed 'live on a codimension one manifold' is mentioned there (p. 3) as a conjecture."

**F10. Section 2 (opening) and Section 6.1. Minor (missing credit for the linear theory).**
The note never says that the scattering theory and the distorted Fourier transform for linearised NLS operators on the line are known. Section 6.1 lists "the distorted Fourier transform" among the tools under the heading "New here", without a reference. The theory is due to V. S. Buslaev and G. S. Perelman, *Scattering for the nonlinear Schrödinger equation: states that are close to a soliton*, Algebra i Analiz 4 (1992), no. 6, 63–102; translation in St. Petersburg Math. J. 4 (1993), no. 6, 1111–1142. The Russian text is open on Math-Net.Ru (mathnet.ru/eng/aa357). Chapter 2 there treats ground states of general nonlinearities, under assumptions that correspond to (S3) and (S4), and contains
* the Jost solutions (Lemmas 2.1.1–2.1.4) and the scattering solutions (Proposition 2.1.1);
* the distorted Fourier transform, its boundedness, and completeness (Section 2.2.2, with Proposition 2.2.3);
* the vanishing of the waves at \(k=0\), (2.2.4), and the local decay \(t^{-3/2}\) that follows from it (Section 2.3.1);
* the remark that for the critical power the root space has dimension at least 6 (examples at the end of Section 2.2).

The proofs are only sketched there; the authors call the material "rather routine" (my translation). Detailed versions are in J. Krieger, W. Schlag [KriSch1, Sections 5 and 6, from p. 38 and p. 51 of arXiv:math/0501126v1], who say that the theory "was developed by Buslaev and Perelman", and in C. Collot, P. Germain, *Asymptotic stability of solitary waves for one dimensional nonlinear Schrödinger equations*, arXiv:2306.03668v1, Sections 4 and 5. The second one is close to Sections 2.1–2.3 of the note. For even, exponentially decaying potentials without embedded eigenvalues and threshold resonances it gives bounds for all derivatives in the frequency, for the Jost solutions (Lemmas 4.1 and 4.2, pp. 12 and 14) and for the distorted waves, uniformly down to frequency zero (Lemmas 5.2 and 5.3, pp. 26–29), and the mapping properties with one derivative or one weight, with the condition of vanishing at zero frequency (Proposition 5.8, pp. 32–33). So the method of Sections 2.1–2.3 is known. What I did not find there is the exact image of \(X_N\) for all \(N\). It comes from the choice of real waves that are odd and smooth in \(k\).
*Corrected text, at the beginning of Section 2:* "The scattering theory and the distorted Fourier transform for linearised Schrödinger operators on the line are due to V. S. Buslaev and G. Perelman [BP, Chapter 2]; see also [KriSch1, Sections 5, 6] and [CG, Sections 4, 5]. That the distorted waves vanish at \(k=0\) when there is no threshold resonance is [BP, (2.2.4)], and bounds for all their derivatives in \(k\) are in [CG, Lemmas 5.2, 5.3]; the mapping properties with one derivative or one weight are in [CG, Proposition 5.8]. We give a self-contained proof in a real form. The real waves used here are odd and smooth in \(k\), and this gives the exact image of \(X_N\) for all \(N\)."
*Section 6.1, last sentence:* "The tools are the distorted Fourier transform (known, see Section 2), used in place of the \(H^1\) bound for the linearised flow [BW, (2.6)], and the scale of norms \(\mathcal B_T\)."
*Add to the references:* [BP] and [CG] as above.

## 3. Line-by-line record

Everything in this section was recomputed by hand in several separate passes; the last complete pass over Sections 0 to 2 and over the codimension was made after the first version of this report.

### 3.1 Section 0
* (0.4): \(iu_t\), \(u_{xx}\), the factor \(E\lambda^{-2}\) and \(S\leftrightarrow e^{i\tau}Q\) recomputed. \(\mathcal C\) is an isomorphism of \(X_N\).
* \(X_N\) and \(\mathcal P_N\) are exactly \(X_A\) and \(\mathcal P_A\) of [BW, (1.17)–(1.19)] for \(d=1\), \(A=N\).
* The statements of Theorems A and B were compared with Sections 4.1–4.3 and 5. Everything stated is proved, in the norms stated. The loss from \(X_N\) to \(X_{N/2}\) in Theorem B(1) is stated openly.

### 3.2 Section 1 (special care a)
* (1.8a), (1.8b) recomputed. Chains: odd \((Q',iyQ)\), even \((iQ,\Lambda Q,iy^2Q,\rho)\). The odd chain stops because \(\langle yQ,Q'\rangle\ne0\), the even one because \(\langle\rho,Q\rangle=\frac12\|yQ\|^2\ne0\). So \(\dim_{\mathbb R}N_0=2+4=6\) and \(A^4=0\).
* (1.9)–(1.13) by direct calculation and with a computer algebra system (difference identically 0). In particular \(\mathsf DL_+\mathsf D^*=\mathsf D^*L_-\mathsf D\) and \(\mathsf D^3L_+L_-=\mathsf D^2(\mathsf D^*)^2\mathsf D^3\) are correct.
* Lemma 1.3:
  * Step 1 (\(\mathsf D^3b\ne0\)) uses \(L_+L_-\big((c_0+c_1y+c_2y^2)Q\big)=8c_2Q\); correct.
  * Step 2 covers all \(\nu\ne0\) at once: complex, real, in the gap, and \(\nu=\pm i\). The strict inequality \(E>1\) also excludes an \(L^2\) eigenfunction at the threshold.
  * Step 3: the decay rates are right. Step 4: (1.15) recomputed; all boundary terms are \(O(e^{-\sqrt2|y|})\); \(\alpha_+\alpha_-\ge2\varphi'^2\) is right. The constant \(1-1/\sqrt2\) leaves room.
* Lemma 1.4: the bounded solution is not in \(L^2\), and the proof takes care of this with the cut-off. The commutator is \(O(R^{-2})\) on \(R\le|y|\le2R\), because every undifferentiated \(g\) comes with \(\chi_R''\), \(\chi_R''''\) or \(w'\). The threshold value \(1\) in (1.13) is used with equality and the remainder \(\int w|g|^2\) decides; correct.

### 3.3 Section 2 (special care b, c)
* Lemma 2.1: kernels, the Volterra bound \(C^j/j!\), the contraction in the cases I and II, the gluing, and \(b\ge2\) by \((E_k)\). The non-uniqueness of \(f_1\) up to multiples of \(f_3\) is harmless, as claimed.
* Lemma 2.2: the Wronskian tends to \(-2ik|\alpha|^2\). \(\Delta_\sigma\ne0\) uses (S3) for \(k\ne0\) and (S4) for \(k=0\), and nothing else. \(c_\sigma\) is real, odd and in \(\mathcal O_{-1}\). (2.7) holds for all \(k\in\mathbb R\), with all \(k\)-derivatives: at \(k=0\) the waves vanish, and for large \(k\) the corrections to \(\sin(ky+\delta_\sigma)\) are \(O(\langle k\rangle^{-1})\).
* Proposition 2.3: both bracket identities (factors \(k^2-\tilde k^2\) and \(k^2+\tilde k^2+2\)), \(B_0\), and the Dirichlet limit \(\pi h(\tilde k)\) recomputed. Completeness is not assumed: it follows from \(\mathcal F\mathcal G=I\), the compactness of \(I-\mathcal G\mathcal F\), and (S3) applied to the finite-dimensional range. There is no circularity.
* Mapping properties: \(\mathcal F\) maps \(X_N\) **onto** all of \(\mathbb H\) (pairs of odd functions in \(X_N(\mathbb R_k)\)), and \(X_N\cong N_0\times\mathbb H\). So the image is described exactly. Oddness across \(k=0\) is the only compatibility condition at \(k=0\).
* Lemma 2.4: \(A_b^2\le A_{b-1}A_{b+1}+CA_{b-1}A_b\) and the absorption are right. Lemma 2.5: (a) needs even \(m\), (b) has no boundary term at \(k=0\) because \(h\) is an odd function in \(H^N(\mathbb R)\).
* Lemma 2.6: (2.12), (2.13) recomputed. (B2): Hardy \(N-b\) times; the converse by monotone convergence. (B5): \(4nT\) times \(|s|\le1/T\). (B6): exponents \(4N-2\) and \(\frac12(i-4N+\frac32)\le0\) recomputed. (B7): \((i+N-b)+(b-i)=N\). All constants depend on \(N\) only.
* Lemma 2.7: all constants of (2.16)–(2.20) recomputed.
* Lemma 2.8: region I \(T^{-3/4-N/2}\), region II \(T^{-N+(2N-3)/4}=T^{-\kappa}\), region III \(T^{-N}\). So vanishing to order \(N\) gives exactly \(\kappa=\frac N2+\frac34\), where one power of \(k\) comes from the waves (\(K(y,0)=0\)).
* Proposition 2.9: (K1) and (K2) verified for \(e^{y/4}r_\sigma\), \(e^{y/4}q_\sigma\), \(e^{-cy}p_\sigma\).

### 3.4 Codimension (special care d)
By (4.7) the conditions on \(P_0f\) and on \(\mathcal F[f]\) are independent. For \(\mathbb H_0\): \(N/2\) odd orders \(j=1,3,\dots,N-1\), two sectors, real and imaginary part, that is \(2N\). They are independent, as \(k^j\chi_1\) and \(ik^j\chi_1\) show. The conditions with even \(j\) hold automatically. Total \(2N+6\) (\(22\) for \(N=8\)). This is consistent with \(\mathcal P_N\) having real codimension \(2N\) in \(X_N\).

### 3.5 Interface to Sections 3–6
* Proposition 3.2 uses Proposition 2.9, (B4)–(B7), (2.18), (2.19) within their hypotheses: \(\frac1{4\tau}\le\frac1T\) for \(\tau\ge1\); \(T^{N-2\kappa}=T^{-3/2}\); main part \(T^{-2}\).
* For finite \(\tau\) the profile \(h(\tau)\) need not vanish at \(k=0\); only \(h_\infty\) does. The norm \(\mathcal B_T\) is made for this, and Lemma 4.3(b) uses (B1) and (B2) correctly.
* Lemma 4.1 needs \(4-\kappa\le-\frac12\), that is \(N\ge8\) for even \(N\). \(\|e^{sA}|_{N_0}\|\le C\langle s\rangle^3\) is the right input.
* (4.11), its inverse, (5.2)–(5.6), and the claim of 6.5 on phase rotations (codimension \(2N+5\)) recomputed; correct.

## 4. Second derivations of the most critical steps

### 4.1 No embedded eigenvalue, by positivity (the method is that of [CGP], re-derived)
Let \(a,b\in H^2\) be real, \((a,b)\ne0\), \(L_-b=\lambda a\), \(L_+a=\lambda b\), \(\lambda=1+k^2\ge1\). On \([0,\infty)\) the solutions of \((E_k)\) that tend to 0 are multiples of \(f_3\), so \((p,q)=\beta f_3\), \(\beta\ne0\), and \(p/q\to0\). With \(\beta>0\) we get \(a>0>b\) for large \(y\). Since \(L_-=-Q^{-1}\partial Q^2\partial Q^{-1}\), \(L_+=-(Q')^{-1}\partial(Q')^2\partial(Q')^{-1}\) for \(y>0\), and \(\mu>1\),

\[ b=-\lambda Q\int_y^\infty Q^{-2}\int_t^\infty Qa\,ds\,dt,\qquad a=-\lambda Q'\int_y^\infty (Q')^{-2}\int_t^\infty Q'b\,ds\,dt . \]

As \(Q>0>Q'\), these formulas carry the signs \(a>0>b\) from infinity down to all \(y>0\). Hence \(b(0)<0\), and \(b'(0)=\lambda Q(0)^{-1}\int_0^\infty Qa>0\), so \(b(0)b'(0)<0\). The reflected solution \((a(-y),b(-y))\) satisfies the same, which gives \(b(0)b'(0)>0\). Contradiction. \(\square\)

### 4.2 Completeness and the number 6, by a trace formula (Levinson)
This derivation uses only \(\Delta_\sigma\ne0\) and that \(P_0\) is a compact projection, not Lemma 1.1. The real trace of \(f\mapsto K_1f+K_2\bar f\) is \(2\,\mathrm{Re}\int K_1(x,x)dx\). For \(P_0=I-\mathcal G\mathcal F\) in the sector \(\sigma\), on the half-line,

\[ K_1(x,x)=\mathfrak h_\sigma(2x)-\frac2\pi\int_0^\infty\big[p_\sigma^2-q_\sigma^2-\sin^2(kx+\delta_\sigma)\big]dk . \]

Differentiating the first bracket identity of Proposition 2.3 in \(\tilde k\) at \(\tilde k=k\) gives \(\int_0^X(p^2-q^2)dx=\frac12(X+\delta')-\frac{\sin(2kX+2\delta)}{4k}+o(1)\). Hence \(\int_0^\infty[p^2-q^2-\sin^2(kx+\delta)]dx=\frac12\delta'-\frac{\sin2\delta}{4k}\). Moreover \(\int_0^\infty\mathfrak h_\sigma(2x)dx=\frac14(1-\varepsilon_\sigma)-\frac1{2\pi}\int_0^\infty\frac{\sin2\delta_\sigma}kdk\). The \(\sin2\delta\) terms cancel. (The integrals may be exchanged because \(r_\sigma=-\frac9{2k}W(x)\cos(kx+\delta)+O(k^{-2}e^{-x/2})\), \(W(x)=\int_x^\infty w\).) So

\[ \dim_{\mathbb R}\mathrm{Ran}P_0\big|_\sigma=\frac{1-\varepsilon_\sigma}2-\frac2\pi\,\delta_\sigma(\infty). \]

Since \(e^{2i\delta_\sigma(\infty)}=\varepsilon_\sigma\), this is always an even integer. Numerically \(\delta_+(\infty)=-\frac{3\pi}2\) and \(\delta_-(\infty)=-\pi\), which gives \(4+2=6\). As the six root functions of Lemma 1.1 are known explicitly, no other eigenvalue exists. This agrees with (S2), (S3) and Proposition 2.3(4). (The phases are numerical, so this is a check and not a second proof.)

### 4.3 (S4) by rigorous ball arithmetic
Bounded solutions of \((E_0)\) on \([0,\infty)\) are combinations of \(f_1,f_3\), so (S4) is equivalent to \(\Delta_+(0)\ne0\ne\Delta_-(0)\). With Frobenius series in \(x=\frac12(1-\tanh2y)\) at \(x=\frac12\), 300 terms, 400 bits and a proved bound for the tails, I obtain

\[ \Delta_-(0)=-0.12599134974708478546399194814\ldots,\qquad \Delta_+(0)=0.16757158940360564751032936194\ldots \]

with radii below \(5\cdot10^{-31}\). Both are different from 0. This is an independent proof of (S4) (`code/s4_rigorous.py`).

### 4.4 The exponent in Lemma 2.8, by scaling
Put \(k=T^{-1/2}\tilde k\) and let \(g\) live on this scale. The waves give one factor \(k\), so the integral scales like \(T^{-1}\), and \(\|g\|_{\mathcal B_T}\) scales like \(T^{N/2-1/4}\). The quotient is \(T^{-1-N/2+1/4}=T^{-\kappa}\). The functional \(g\mapsto\int\tilde ke^{-i\tilde k^2}g\) is bounded on the scaled space, by \(N\) integrations by parts (\(\tilde k^{1-N}\in L^2(1,\infty)\)). So the exponent is right, and it is sharp for the class.

## 5. Numerical tests (not proof)
* **Spectrum.** Eigenvalues \(E\) of \(L_+L_-\) on \([-L,L]\), \(L=15,20,30\): \(E=0\) with multiplicity 2 (even) and 1 (odd), i.e. \(4+2\) for \(A\); all others real and larger than 1.
* **Waves.** On \(0\le k\le30\): \(\min|\Delta_+|/\langle k\rangle^2=0.1676\) and \(\min|\Delta_-|=0.1260\), both at \(k=0\). \(\delta_+/\pi=-0.837,-1.144,-1.429,-1.476\) and \(\delta_-/\pi=-0.468,-0.671,-0.929,-0.976\) at \(k=1,2,10,30\).
* **Transform.** \(|\mathcal F[n]|\le6\cdot10^{-8}\) for the six root functions; \(|\mathcal G\mathcal Ff-(1-P_0)f|\) between \(2\cdot10^{-10}\) and \(2\cdot10^{-6}\) for six test functions; \(|\mathcal F\mathcal Gh-h|\le10^{-14}\).
* **Linear flow.** \(e^{\tau A}\mathcal G[h]\) by an independent splitting scheme against \(\mathcal G[e^{-i\tau(1+k^2)}h]\): difference \(10^{-8}\) at \(\tau=1\), \(7\cdot10^{-7}\) at \(\tau=8\).
* **Local decay.** Profiles \(\sim|k|^s\) should decay like \(\tau^{-(s+2)/2}\). Measured slopes for \(10\le\tau\le160\): \(s=3.6\): 2.800 (expected 2.80); \(s=7.6\): 4.79–4.80 (4.80); \(s=9\): 5.49 (5.50). So \(\kappa\) cannot be improved.
* **Norms.** The constant in (B5) shows no growth for \(1\le T\le10^5\); it is largest at \(T=1\).
* **Nonlinear solutions.** \(N=8\). A profile \(h_\infty\) was prescribed at \(\tau=12\) and (0.1) was solved backwards to \(\tau=0\) by a splitting scheme. With \(\|f\|_{L^2}=0.064,\,0.128,\,0.256\) one gets \(\|\Psi(f)\|_{L^2}/\|f\|_{L^2}^2=1.72,\,1.79,\,1.98\), so \(\Psi\) is quadratic. The integral equation (4.1), evaluated with \(\mathcal F\) and \(P_0\), holds up to \(2\cdot10^{-6}\) (left-hand side up to \(0.12\)). On \(0\le\tau\le12\) the local size \(\|e^{-|y|}\eta\|_{L^2}\) of the corrected solution falls from \(3\)–\(18\cdot10^{-2}\) to \(1\)–\(5\cdot10^{-7}\), while the uncorrected datum \(Q+f\) leaves the soliton (local size 1–2). For the middle amplitude \(\|u-S-z^*\|_{L^2}=0.082\) at \(t=-0.143\) and \(0.046\) at \(t=-0.077\), with \(\|z^*\|_{L^2}=0.117\): it decreases about like \(|t|\), as one expects from (5.2).

## 6. Is the theorem already known? Is the credit fair?

**To the extent of my searches the theorem is new.** I searched arXiv and the web by keyword and author, followed references in the papers below, looked through the titles of the papers that cite [BW] (111), [KS] (65), [MRS] (68) and [P] (132) (Semantic Scholar, 30 December 2026), and read the cited places. I found no paper that proves a finite-codimensional manifold of initial data, in one fixed space, for pseudo-conformal blow-up of (0.1). The nearest result for (0.1) itself is [KS]: codimension one, but only "in the measurable category", without continuity.

* **Bourgain–Wang 1997.** Theorem 1′ and (3.47) are statements about final data, with a loss \(A_1>A\). The description in 6.1 and the quotation from p. 201 are exact. The note answers what is asked there, for \(d=1\).
* **Krieger–Schlag 2009 (JEMS 11).** Theorem 1.3: codimension one, existence of the corrections only, no continuity. The description in 6.2 is exact and fair, up to F3. Conjecture 1.2 there (codimension one) stays open, and the note says so.
* **Krieger–Schlag 2006,** arXiv:math/0501126v1, Proposition 9.2 (pp. 75–76): correctly cited as a source of (S2)–(S4). (S. Cuccagna and M. Maeda, arXiv:2405.11763v3, p. 2, cite pp. 914–915 of the journal version for the absence of embedded eigenvalues.)
* **Surveys.** W. Schlag, arXiv:math/0509019v2, p. 8, only points to [KS] for this problem. G. Perelman, *Formation of singularities in nonlinear dispersive PDEs*, Proc. Int. Congr. Math. 2022, vol. 5, 3854–3879 (DOI 10.4171/ICM2022/123, open), p. 3862, names for blow-up with the pseudo-conformal rate near the ground state only [BW] (solutions constructed from the limiting profile), [KS] and [MRS] (instability). A manifold of initial data is not mentioned. This supports the claim of novelty, up to 2022.
* **Merle–Raphaël–Szeftel, Krieger–Lenzmann–Raphaël, Röckner–Su–Zhang, Martel–Naumkin:** cited at the right places with the right content, up to F4 and F9.
* **Asymptotic stability of solitons.** Buslaev–Perelman 1992 (Section 1.2.4, assumption \(T_2\): root space of dimension 4), Buslaev–Sulem (Ann. I. H. Poincaré AN 20 (2003), abstract, p. 419: "a stable solitary wave"), Cuccagna (arXiv:0711.4192v3, hypothesis (H4), p. 1: \(\frac{d}{d\omega}\|\phi_\omega\|^2>0\)) and Collot–Germain (arXiv:2306.03668v1, Theorem 1.1, pp. 4–5: \(c_\omega>0\)) all exclude the critical power. The review of P. Germain, arXiv:2410.04508v1 (6 October 2024), gives the same picture: its Theorems 3.1 (p. 8), 4.1 (p. 11) and 6.1 (p. 13) assume \(c_\omega>0\), and Theorem 3.2 (p. 9), codimension one, is for \(\sigma>2\). None of these contains the theorem.
* **Martel–Raphaël,** arXiv:1512.00900v1: special multi-bubble solutions in dimension two, no manifold of data. **Jendrej:** the arXiv papers with "blow-up" in the title concern wave equations and wave maps (titles and abstracts only).
* **Closest theorem of the same type:** Kim–Kwon for the Chern–Simons–Schrödinger equation (F4).

*Sentences stronger than what is proved.* In Section 0: only the word "unique" in 0.5 (F1). In Section 6: the sentence on [MRS] in 6.3 (F9), and two places where known things appear as new, namely the strategy of the proof of (S3) (1.2 and 6.4, F2) and the distorted Fourier transform (6.1, F10). The sentence in 0.5 that Theorem B "is a statement of this type for \(d=1\)" is fair, because [BW] ask for "appropriate finite codimensional spaces" and the exact codimension is stated.

## 7. Traps that I looked for and did not find
* Dependence of a constant on \(\tau\), \(T\) or the solution: none. In Section 5 the constants use \(r\le1\), and this is stated.
* Use of completeness before it is proved: none.
* Use of \(\mathcal F[f](0)=0\) to higher order for general \(f\in X_N\): none; only the first order is automatic.
* Loss of the factor \(k\) at the threshold for \(q_\sigma\) or \(r_\sigma\): none, \(r_\sigma(y,0)=q_\sigma(y,0)=0\).
* Complex-linear arguments applied to the real-linear \(A\): handled correctly (complexification in 2.3(4)(b), \((-i)^4=1\) in 2.3(4)(d), conjugates in (2.17)).
* Boundary terms at \(y=0\) on half-lines: handled (cut-off \(a\) in Section 3, parity in Section 2).

## 8. Limits of this audit
* Perelman 2001 [P] is not open access and was not read. (A search engine returned a text extract from the publisher's page; I do not use it as a source.)
* Buslaev–Perelman 1992 was read in an automatically extracted text of the open Russian original. Many formulas are illegible in that extract, so I cite only statements that are clear from the text.
* Sections 3–6 were read for the interface only; audit B gives their verdict.
* Novelty can only be stated to the extent of the searches. Of the citing papers I read the titles only.
* The numerical tests are not proofs, with the exception of 4.3 (ball arithmetic with proved tail bounds).
* Read at the cited places: [BW]; [KS] (journal version and arXiv v1); arXiv:math/0501126v1; math/0611483v1; math/0509019v2; 0808.2324v1; 1010.5168v1; 2110.04107v1; 2212.00064v1; 2503.02957v2; 1007.4025v2; 2009.02943v2; 1502.04594v1; 2110.01492v1; 2310.01019v4; 2507.11259v1; 2610.26111v1; 2306.03668v1; 2410.04508v1; 0711.4192v3; 1512.00900v1; 1003.2474v2; 1101.2485v3; 2405.11763v3; Merle–Raphaël 2005 (pp. 164, 217–219); Buslaev–Perelman 1992 (Sections 1.2.4, 2.1–2.3) and their short English version, Astérisque 210 (1992), 49–63; Buslaev–Sulem 2003; Perelman's exposé 1999–2000 and ICM survey 2022 (pp. 3859–3862).

## 9. Files
In the output folder: `AUDIT.md`, `NOTES.md` (running notes), `code/` (`sec1_symbolic.py`, `jost.py`, `waves.py`, `test_complete.py`, `s4_rigorous.py`, `direct_spectrum.py`, `flow_test.py`, `run_linear.py`, `run_nonlinear.py`, `decay_rate.py`, `bt_norms.py`, `arxiv_search*.py`, `citing_s2*.py`).
