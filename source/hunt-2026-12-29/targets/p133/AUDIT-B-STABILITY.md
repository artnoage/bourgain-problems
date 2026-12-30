*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object (`STABILITY.md`) is the version before `NOTE-STABILITY-DIMENSION-1.md`; the findings are carried out there. The programs are in `checks/stability-audit-b`. sha256 of the original report: 34284086910c74504b09705aa9bcb0561f25e65b72776ef668247bb1698e4c18.*

# Audit B of `STABILITY.md`: Sections 3 to 6

**Object.** `STABILITY.md`, 108858 bytes, sha256 `cfa8c37c4f387a38d283cd71f11d0cc7d460b941e13d746664067b3fdf07639f` (hash checked). I read the whole text. This report covers Section 3 (nonlinear estimates), Section 4 (Theorem A), Section 5 (Theorem B), Section 6 (what is new), the statements of Section 0, and those statements of Sections 1 and 2 that my part uses. The rest belongs to audit A.

**Notation.** Numbers of equations and lemmas, and the labels [BW], [KS], [MRS], [KLR], [RSZ], [MN], [CGNT], [P], are those of the object. As there, \(T=\langle\tau\rangle\), \(\kappa=\frac N2+\frac34\), and \(\|\cdot\|_{\mathcal B_T}\) is the norm (2.11). \(\Pi\) stands for \(\prod_j|z_j|_\tau\).

---

## 1. Result

**The mathematics of Sections 3, 4 and 5 is correct. No statement and no proof there has to be changed.** I found no gap, no circular argument, no constant that depends on \(\tau\) or on the solution, and no step that uses more decay or regularity than \(X_N\) gives. My corrections concern wording and credit in Sections 0.5, 1.2, 6 and 7. I found no earlier proof of the theorem in the literature.

| Item | Verdict |
|---|---|
| Lemma 3.1 | VALID |
| Proposition 3.2 | VALID |
| Lemma 4.1 | VALID |
| Lemma 4.2 | VALID |
| Lemma 4.3 | VALID |
| Section 4.2: codimension (4.9), map \(\Psi\) (4.10) | VALID |
| Theorem A, parts 1, 2, 3 and 4 (each) | VALID |
| Theorem B, parts 1, 2, 3 and 4 (each) | VALID |
| Section 6.5, statement on phase rotations (codimension \(2N+5\)) | VALID |
| Section 6, text | VALID WITH MINOR FIXES |
| **Part as a whole (Sections 3 to 6)** | **VALID WITH MINOR FIXES** |

The verdicts on Sections 3 to 5 presuppose Sections 1 and 2. I re-derived every statement of Sections 1 and 2 that my part uses and found it correct (Section 3 below).

---

## 2. Findings

F1 to F3 should be fixed. F4 to F6 are recommended. F7 and F8 are optional or trivial. None of them touches a proof. The corrected texts are set as quotations.

### F1. Section 6.2: the abstracts of [KS] claim more than its Theorem 1.3, and the note does not say so (credit, minor, should be fixed)

This is the most important of my findings, because a reader may believe that a stronger theorem is already known. There are three such texts.

* Journal version of [KS] (J. Eur. Math. Soc. 11 (2009), p. 1): "More specifically, we prove a version of a conjecture of Perelman, establishing the existence of a codimension one stable blow-up manifold in the measurable category."
* Abstract on the arXiv page of math/0508576v1: "However, Bourgain, Wang and Perelman formulated the possibility of codimension one stable manifolds for the non-generic blow-up solutions. This paper established the existence of such manifolds, albeit only in the measurable category."
* Review in zbMATH Open, Zbl 1163.35035: "one can identify a manifold of codimension 1 in a space of initial perturbations around the exact soliton, with some reasonably defined norm, such that the nongeneric collapse is stable on that manifold".

Theorem 1.3 of [KS] (p. 5) is weaker than these sentences. It says that for each \(U\) there *exist* numbers \(\tilde\lambda_i\) and parameters \(a_\infty,b_\infty,v_\infty,y_\infty,\gamma_\infty\). It claims neither uniqueness nor any kind of dependence on \(U\), and the remark after it says that continuous dependence is out of reach. Section 6.2 of the note describes the theorem and quotes the remark, so the comparison is fair. But it does not mention the abstracts, and so it leaves the reader with an apparent contradiction.

*Correction.* After "The fixed point is found by the Schauder–Tikhonov theorem." (line 891) add:

> In their abstract the authors describe the result as "establishing the existence of a codimension one stable blow-up manifold in the measurable category". Theorem 1.3 itself gives the existence of the numbers \(\tilde\lambda_i\) for each \(U\); it claims neither their uniqueness nor continuity in \(U\), so it does not say that the set of these data is a manifold in the sense of Section 0.2.

The problem file of the project has the same difficulty: line 72 of `problems/p133-mass-quantization-l-critical-nls-stability-bourg/problem.tex` describes [KS] by "codimension-one stable manifolds, 'albeit only in the measurable category'". I did not change it. I suggest to make it precise in the same way.

### F2. Sections 1.2 and 6.4: a known theorem on embedded eigenvalues is not cited (credit, minor, should be fixed)

C. Collot, P. Germain, E. Pacherie, *Absence of embedded spectrum for nonlinear Schrödinger equations linearized around one dimensional ground states*, arXiv:2503.02957v2 (26 June 2025), Theorem 1.1 (p. 3): if \(Q\) is an even positive solution of the profile equation in dimension one that tends to 0 exponentially fast and has \(Q'<0\) on \((0,\infty)\), then the linearised operator has no eigenvalue in its essential spectrum. The quintic \(Q\) satisfies the hypotheses. So the part \(\nu=\pm i(1+k^2)\), \(k\ge0\), of (S3) is contained in that theorem. It says nothing about the threshold resonance (S4) or about eigenvalues outside the essential spectrum, so it does not replace Lemmas 1.3 and 1.4.

I read the proof completely. For the present operator it reads as follows, and it confirms the embedded part of (S3) independently of Lemma 1.3. Let \((a,b)\ne0\) be a real \(L^2\) solution of \(L_-b=\lambda a\), \(L_+a=\lambda b\), \(\lambda=1+k^2\). At \(+\infty\), after a change of sign, \(a\sim ce^{-\mu y}\), \(b\sim-ce^{-\mu y}\) with \(c>0\). Write \(b=Qh\), \(a=-Q'g\). Then \((Q^2h')'=-\lambda Qa\) and \((Q'^2g')'=\lambda Q'b\). Integration from \(+\infty\) shows that the signs \(a>0>b\) persist on \((0,\infty)\), that \(b(0)<0\), and that \(b'(0)=\lambda Q(0)^{-1}\int_0^\infty Qa\,dy>0\). The same argument from \(-\infty\) gives fixed and opposite signs of \(a,b\) on \((-\infty,0)\). As \(b(0)<0\), they are again \(a>0>b\), and now \(b'(0)<0\). This is a contradiction.

*Correction.* Add to the list in Section 1.2 (after line 147):

> * C. Collot, P. Germain and E. Pacherie [CGP, Theorem 1.1] prove for all such ground states in dimension one that the linearised operator has no eigenvalue in its essential spectrum. For the present \(Q\) this is the part \(\nu=\pm i(1+k^2)\), \(k\ge0\), of (S3). Their proof (positivity of the two components on the half-line) is different from ours; it does not treat (S4) or eigenvalues outside the essential spectrum.

In Section 6.4 add: "The absence of embedded eigenvalues is also contained in [CGP]."

### F3. Section 0.5, second bullet: "unique" needs its class (wording, minor, should be fixed)

The text (line 83) says that the correction in the finite-dimensional space is "quadratically small, unique and analytic in the datum; and then the solution stays close to \(S\) up to the blow-up time". Theorem A, part 3, proves that there is exactly one correction for which the corrected datum lies in \(\mathcal M_0\). The sentence can be read as if the correction were the only one for which the solution stays close to \(S\). That is not proved, and it is false if closeness is measured in \(L^2\). Choose the complement \(Z_0\) so that \(iQ\in Z_0\); this is possible because \(iQ\notin Y_0\). By the statement on phase rotations in Section 6.5, every small \(f\in Y_0\) has a one-parameter family of corrections in \(Z_0\) that put the datum into \(\bigcup_\theta e^{i\theta}\mathcal M\), and the corresponding solutions satisfy \(\|u(t)-S(t)\|_{L^2}\le C(|\theta|+\|f\|_{X_N})\) up to the blow-up time.

*Correction.* Replace the phrase by:

> … up to a correction in a fixed finite-dimensional space, which is quadratically small, analytic in the datum, and uniquely determined by the condition that the corrected datum lies in \(\mathcal M\) (or, for small data, by the smallness condition of Theorem A, part 4); and then the solution stays close to \(S\) up to the blow-up time.

The corresponding sentence in Section 6.1 (line 887) is already correct: it says "such that the corrected datum is in \(\mathcal M\)".

### F4. Sections 6.1 to 6.3: two close results for other equations are not mentioned (credit, recommended)

(a) [KLR], Theorem 2 (p. 4), has the title "Finite codimensional stability of the \(S(t)\) dynamics", and the abstract announces "the finite-codimensional stability of this conformal blow up". The equation is the \(L^2\)-critical Hartree equation in \(\mathbb R^4\). The theorem prescribes the final profile: for \(\psi=\alpha\psi_0\), \(\psi_0\in C_0^\infty\) radial and flat at 0, \(\alpha\) small, there exists a solution \(u=S+z_\psi+\epsilon\) with \(\epsilon(t)\to0\) in \(H^1\). It makes no statement about the set of initial data. The note quotes only the sentence of [KLR] about [BW]. A reader who knows the abstract will ask for the difference.

*Correction.* After the quotation from [KLR] in Section 6.1 (line 883) add:

> Their own Theorem 2, "Finite codimensional stability of the \(S(t)\) dynamics", is a statement of the same kind for the \(L^2\)-critical Hartree equation in \(\mathbb R^4\): the final profile is prescribed, and the existence of a solution is proved.

(b) K. Kim, S. Kwon, *Construction of blow-up manifolds to the equivariant self-dual Chern–Simons–Schrödinger equation*, Ann. PDE 9 (2023), no. 1, Paper No. 6, arXiv:2009.02943v2 (30 July 2023). This equation is also mass-critical and has the pseudo-conformal symmetry. Theorem 1.1 constructs, for equivariance index \(m\ge1\), pseudo-conformal blow-up under a codimension one condition. Theorem 1.3 states for \(m\ge3\) that the set of data is "a locally Lipschitz codimension one manifold" in a fixed space.

*Correction.* Add for example:

> For another mass-critical equation with pseudo-conformal symmetry, the equivariant self-dual Chern–Simons–Schrödinger equation, K. Kim and S. Kwon constructed a codimension one set of data with pseudo-conformal blow-up (equivariance index \(m\ge1\)) and proved that it is a locally Lipschitz manifold (\(m\ge3\)).

### F5. Section 6.5, first bullet: the codimension one question is a published open problem (context, recommended)

Y. Martel, F. Merle, P. Raphaël, J. Szeftel, *Near soliton dynamics and singularity formation for \(L^2\) critical problems*, arXiv:1412.2375v1 (7 December 2014), Section 2.7, problem (1), p. 9: "Does the set of initial data corresponding to Bourgain-Wang solutions form a codimension 1 manifold? This is clearly suggested by [53] and [29]." Here [53] is [MRS] and [29] is [KS]. On p. 6 they refer to [KS] "for a further discussion on the construction of a manifold of Bourgain-Wang solutions". Also C. Collot, P. Germain, arXiv:2306.03668v1 (6 June 2023), Section 1.8, p. 8, call the \(L^2\)-critical quintic equation "another interesting open problem" for their method. Citing the first source makes clear which question remains open after this note.

### F6. Section 6.1, third paragraph: "initial data" is a reading of the sentence of [BW] (interpretation, recommended)

The text (line 885) says that the question "concerns the *initial* data; this is what the authors of [BW] expect". The sentence on p. 201 of [BW] says "provided we restrict data to appropriate finite codimensional spaces". It does not contain the word "initial", and it speaks of spaces, not of manifolds. The reading is convincing, because Theorem 1′ of [BW] already treats final data. The arXiv abstract of [KS], quoted in F1, reads the sentence in the same way. Still I suggest "this is, as we read it, what the authors of [BW] expect". The note says openly that its set of data is a nonlinear manifold. Section 7 below shows that a linear space of data is impossible within \(\mathcal M_0\), so this difference from the wording of [BW] cannot be removed in the class of Theorem A, part 4.

### F7. Section 6.1, list "not new": uniqueness for given final data (credit, optional)

[MRS], Theorem 1.1, quotes the theorem of Bourgain and Wang with a *unique* solution in the class \(\|u(t)-S(t)e^{i\theta}-z(t)\|_{X_{A_0}}\le|t|^{A_0}\). [RSZ], Theorem 1.4, also contains a uniqueness statement, which the note mentions. The abstract of D. Cao, Y. Su, D. Zhang, arXiv:2105.14554v1, announces uniqueness in a large energy class. The list could name "and its uniqueness in suitable classes".

### F8. Small points (trivial)

1. \(\kappa\) denotes \(\frac N2+\frac34\) in (0.8) and a different constant in the first bullet of Section 6.5 (line 905). Rename one of them.
2. Section 7 of the note omits two facts that are used: weak compactness of balls in \(H^N(0,\infty)\) (proof of Lemma 2.8, line 567) and Weinstein's global existence below the mass of \(Q\) (Section 6.3, line 897). M. Weinstein is named in Section 6.1 but has no entry in the references.
3. "\(N\) is even only for convenience (Lemma 2.5)" (line 909): evenness is also used in the iteration of Lemma 3.1 and in the count (4.9). For odd \(N\) the same definitions would give codimension \(2(N-1)+6=2N+4\), because the derivative of order \(N-1\) of an odd function then vanishes at 0 automatically.
4. The quotations from [KS] follow the journal version. In arXiv:math/0508576v1 the passage quoted from p. 10 stands on p. 7 and is worded slightly differently. A remark "journal version" would help.
5. Optional strengthening of Theorem B, part 1: (5.4) and (5.5) prove \(x^a\partial_x^b(u(t)-S(t)-z^*)\to0\) in \(L^2\) for all \(a+b\le N\) with \(b\le a+\frac N2\), not only for \(a+b\le\frac N2\).
6. Section 6.2 (line 891) says that "the datum corrected by a combination of six root functions" leads to the blow-up. In Theorem 1.3 of [KS] the datum is \(W(0,\cdot)+\mathcal T_\infty^{-1}[U+\sum\tilde\lambda_i\eta_i]\), and the parameters of the modulation \(\mathcal T_\infty\) also depend on \(U\). The words "after a modulation whose parameters also depend on \(U\)" would make the description exact.
7. [KS], p. 4, write that Conjecture 1.2 "is also implicitly mentioned, although in less precise form, in [B]", which is Bourgain's book *Global Solutions of Nonlinear Schrödinger Equations* (AMS Colloquium Publications 46, 1999). The note could pass on this reference. The book is not openly available, so I did not check it.
8. Optional: formula (6.1) below gives a more transparent equivalent of \(\|\cdot\|_{\mathcal B_T}\). It makes (B2) immediate, and it makes the uniqueness class of Theorem A, part 4, explicit. Up to a constant factor, \(\sup_\tau|z(\tau)|_\tau\le\varepsilon\) means that for all \(\tau\ge0\)
\[ \|h(\tau)\|_{X_N}\le\varepsilon,\qquad |\partial_k^jh(\tau)(0)|\le\varepsilon\,T^{-\frac12(N-j-\frac12)}\ (0\le j\le N-1),\qquad |n(\tau)|\le\varepsilon\,T^{-\kappa}. \]

---

## 3. Interface with Sections 1 and 2

All statements are used exactly as they are proved there, and their hypotheses hold at each place.

| Statement used | Where | Check of the hypotheses |
|---|---|---|
| Lemma 1.1 (decay \(e^{-3\lvert y\rvert/4}\) of \(N_0\); growth \(\langle s\rangle^3\) of \(e^{sA}\) on \(N_0\)) | (3.3), Lemmas 4.1, 4.3(b) | none needed |
| Prop. 2.3(2), (3), (4), formula (2.10) | (3.3), Lemma 4.3, (4.7), (4.8) | needs \(\eta(\tau)\in H^2\); true since \(X_N\subset H^2\) |
| Lemma 2.4(a), (b), (c) | Prop. 3.2, Lemma 4.1, Section 5 | (c) is used for \(\lvert s\rvert\le1\), or on compact sets by the group property |
| Lemma 2.5(a) with order \(N-2\), and (c) | Prop. 3.2, Lemma 4.3, (4.7) | \(N-2\) is even, as required |
| (2.7), (2.8), (2.16) to (2.20) | Prop. 3.2, (4.11), (0.10), (5.2) | \(\tau>0\) |
| (2.13), (B1), (B2) | Lemmas 4.1, 4.2, 4.3 | (B2) only for \(h_\infty\in\mathbb H_0\) or to prove \(h_\infty\in\mathbb H_0\) |
| (B4) to (B7) | Prop. 3.2 | (B5) needs \(\frac1{4\tau}\le\frac1T\); true because \(T\le\sqrt2\,\tau\) for \(\tau\ge1\). (B7) needs \(\lvert s\rvert\le T\), used with \(s=\tau\) |
| Prop. 2.9(a) to (d) | Prop. 3.2, (0.9), (0.10), (5.5) | (a), (b) only for \(\tau\ge1\); for \(\tau\le1\) the text uses (c), (d) |

I also re-derived these statements. The numbers that decide are the following.

* (B5): \(|(\omega_T^{-1})'|\le2T\) gives \(\big|\frac d{ds}\|\omega_T^{-n}u\|_{L^2}\big|\le4nT\|\omega_T^{-(n-1)}u'\|_{L^2}\), which is harmless for \(|s|\le1/T\).
* (B6): the exponent of \(\omega_T\) is \(4N-2\ge0\) if the cut-off is not differentiated. With \(i\ge1\) derivatives on the cut-off the power of \(T\) is \(\frac12(i-4N+\frac32)<0\).
* (B7): \(i+\frac{N-b}2\le N\) for \(i\le b\le N\).
* Lemma 2.7: the phases are \(e^{-3\pi i/4}\) in (2.18) and \(2(\pi\tau)^{1/2}e^{i\pi/4}\) in (2.19).
* Lemma 2.8: region I gives \(T^{-3/4-N/2}\), region II gives \(T^{-N+(2N-3)/4}=T^{-\kappa}\), region III gives \(T^{-N}\) with \(N\ge\kappa\).
* Everything rests on (S2), (S3) and (S4). I checked the identities (1.9) to (1.12) and (1.15) exactly by computer algebra. A numerical trace count (Section 8) also gives \(\dim\mathrm{Ran}P_0=6\).

---

## 4. Line-by-line check of my part

### 4.1 Section 3

**(3.1).** Three factors without and two with complex conjugation give the phase \(e^{i\alpha(3-2)}\).

**Lemma 3.1.** With \(p_\sigma=\mathfrak s+r_\sigma\) and \(\mathfrak s''=-k^2\mathfrak s\), \((E_k)\) gives both formulas for \(k^2r_\sigma\) and \(k^2q_\sigma\) as stated. Two integrations by parts give \(k^2E[g,\tilde g]=E[g_1,\tilde g_1]-\int_0^\infty w(9g+6\tilde g)\mathfrak s\,dy\) with the stated \(g_1,\tilde g_1\) and signs. After \(\frac N2\) steps the remaining powers of \(k\) are \(N-2-2j\). They are even, so \(k^{N-2-2j}\mathfrak s=\pm\partial_y^{N-2-2j}\mathfrak s\). There are no boundary terms: all functions vanish on \((0,1)\), and at infinity \(e^{y/4}\) is beaten by \(e^{-y/2}\) and by \(w\). The count of derivatives is right: \(g_j\) is controlled in \(H^{N-2j}\), and only \(N-2-2j\) derivatives fall on it. Plancherel's theorem applies because \(|e^{\pm i\delta_\sigma}|=1\).

**Proposition 3.2.**

* *\(\tau\le1\).* Here \(T\le\sqrt2\), and \(X_N\) is an algebra. Correct.
* *(3.3).* The dual basis decays like \(e^{-3|y|/4}\). Two factors, each with weight \(e^{-3|y|/8}\) in \(L^2\), give \(T^{-2\kappa}\); the others are bounded in \(L^\infty\).
* *Step 1, \(m\le4\).* \(\langle y\rangle^Ne^{y/2}Q^{5-m}\) is bounded with all derivatives, since \(Q^{5-m}=O(e^{-y})\). Two local factors give \(T^{-2\kappa}\).
* *Step 1, \(m=5\).* The exponential weights cancel: \(-\frac18+\frac14-4\cdot\frac1{32}=0\). Every one of the five factors gives \(T^{-\kappa}\). The term with \(1-a\) lives on \(0<y\le2\), where weights cost nothing.
* *Step 2.* \(T^N\cdot T^{-2\kappa}=T^{-3/2}\).
* *Step 3, sine part.* I recomputed \(\frac12\big(e^{i\delta_\sigma}\mathsf p(-k)-e^{-i\delta_\sigma}\mathsf p(k)\big)\). By (2.18) and (3.1), \(b=(4\pi\tau)^{-5/2}e^{-3\pi i/4}\tilde aF^{(5)}(u_1,\dots,u_5)\) with \(\tilde a(k)=a(2\tau k)\). By (2.19) the total power is \(\tau^{1/2-5/2}=\tau^{-2}\). The chain (B5), (B6), (B5), (B4) is applied in the right order and with admissible parameters.
* *Step 3, part with \(E_\sigma\).* Five weights \(e^{-y/20}\) make up \(e^{-y/4}\). The power is \(T^{N-5\kappa}\le T^{-3/2}\).

Section 3 holds for every even \(N\ge2\). The inequality that makes the scheme work is \(2\kappa-N=\frac32>1\).

### 4.2 Section 4

**Lemma 4.1.** By (B1) the norm at time \(\tau\) is dominated by the norm at \(\tau'\ge\tau\), so \(\int_\tau^\infty\langle\tau'\rangle^{-3/2}d\tau'\le C\langle\tau\rangle^{-1/2}\). For the root part, \(\langle\tau'-\tau\rangle\le\langle\tau'\rangle\) gives \(\int_\tau^\infty\langle\tau'\rangle^{3-2\kappa}d\tau'\le C\langle\tau\rangle^{4-2\kappa}\). The weight \(\langle\tau\rangle^\kappa\) leaves \(\langle\tau\rangle^{4-\kappa}\), and \(4-\kappa\le-\frac12\) holds for even \(N\ge8\). This is the only place where \(N\ge8\) is needed. The completeness of \(\mathcal Z\) is correct, because for fixed \(\tau\) all norms \(|\cdot|_\tau\) are equivalent to the norm of \(\mathbb H\times N_0\).

**Lemma 4.2.** \(\Phi=I-\mathcal N\) is a continuous polynomial with \(D\Phi(0)=I\). The analytic inverse function theorem applies, and the majorant series in the text is a complete proof of analyticity. Uniqueness in the ball is injectivity of \(\Phi\) there. (4.4) is correct.

**Lemma 4.3.** (a) Differentiation takes place in \(H^{N-2}\); Lemma 2.5(a) is used with the even order \(N-2\), and \(\mathcal G\mathcal F+P_0=I\) gives the equation. (b) \(P_0A=AP_0\) on \(H^2\) and Prop. 2.3(2) give (4.6). By (3.2) and (2.13) \(\int_0^\infty\|h'\|_{X_N}d\tau<\infty\). The limit satisfies \(\sup_T\|h_\infty\|_{\mathcal B_T}\le\|z\|_{\mathcal Z}\) by (B1), so \(h_\infty\in\mathbb H_0\) by (B2). The boundary term of the root part is \(O(\langle\tau_1\rangle^{3-\kappa})\to0\). Correct.

**Section 4.2.** (4.7) is an isomorphism by Lemma 2.5(c). \(\mathbb H_0\) is given by \(\frac N2\cdot2\cdot2=2N\) independent real conditions, and \(\dim N_0=6\); so the codimension is exactly \(2N+6\). \(\Psi\) is analytic, since \(z\mapsto z(0)\) is bounded and linear.

**Theorem A.** *Part 1:* (0.9) follows from Prop. 2.9 as stated. *Part 2:* \(\widehat{v_+}\) in (4.11) is in \(X_N\), because all derivatives of order \(\le N-1\) vanish at 0 from both sides. The function \(\widehat{w^\varsigma}\) vanishes for \(k>0\), so (2.20) gives (0.10). I recomputed the inverse formula \(h_{\infty,\pm}=\frac i2e^{-i\delta_\pm}(\widehat{v_+}(k)\pm\widehat{v_+}(-k))\); it maps onto \(\mathbb H_0\). So \(f\mapsto v_+\) is the restriction of a real-linear isomorphism of \(Y_0\) onto \(X_N^\flat\). *Part 3:* \(\beta=I+\pi\Psi\) is an analytic diffeomorphism near 0 and \(\mathcal M_0\) is a graph; at the other points one re-bases the graph. *Part 4:* the constants are chosen in the order \(\varepsilon_0,r_0\), then \(r\), then \(\varepsilon_1\). There is no circularity.

### 4.3 Section 5

* \(\lambda\tau=1-\lambda\) and \(T^{-1}\le\sqrt2\,\lambda\). The exponent in (5.2) is \(\frac{ix^2}{4\lambda}\big(\frac1{1-\lambda}-1\big)=\frac{ix^2}{4(1-\lambda)}\).
* (5.3), (5.4): the parameters \(\frac1{4\tau}\), \(\frac1{4(1-\lambda)}\) and the dilation factor \(\frac1{2(1-\lambda)}\) stay in compact sets, so Lemma 2.4(c) applies and \(W_\lambda\) converges in \(X_N\).
* (5.5): the remainder is \(O(\lambda^{a-b+\kappa})\). For \(b\le\frac N2\) this is \(O(\lambda^{3/4})\).
* (5.6): \(H_\infty^\varsigma(|x|/2)=i\,\widehat{v_+}(x/2)\) and \(i\,e^{-3\pi i/4}=e^{-i\pi/4}\). Correct.
* *Part 1:* \(\|f\|_{X_N}\le C\|u_0-S(-1)\|_{X_N}\) follows from \(\|\Psi(f)\|\le\frac12\|f\|\). Correct.
* *Part 2:* \(\lambda^2\|\partial_xS\|_{L^2}^2=\|Q'\|_{L^2}^2+\frac{\lambda^2}4\|yQ\|_{L^2}^2\), and part 1 bounds \(\|\partial_x(u-S)\|_{L^2}\). Correct.
* *Part 3:* the mixed term is split at \(|x|=\lambda^{1/2}\); both pieces tend to 0. \(\int Q^2\varphi(\lambda y)\,dy\to\|Q\|_{L^2}^2\varphi(0)\) by dominated convergence. Correct.
* *Part 4:* a composition of isomorphisms. Correct.

### 4.4 Section 6

I compared every statement about [BW], [KS], [MRS], [KLR], [RSZ], [MN], [CGNT] and [KriSch1] with the texts, at the places cited. They are correct, apart from F1 to F8. The three mathematical statements of Section 6.5 are correct. First, \(e^{i\theta}S(-1)\notin\mathcal M\), since \(e^{i\theta}S-S\) has constant \(L^2\) norm and tends weakly to 0. Second, the images \(g\mathcal M\) under the symmetries are manifolds of the same kind. Third, the union over small phase rotations is a manifold of codimension \(2N+5\).

---

## 5. Answers to the questions that I was asked

**(a) Localised and non-localised terms.** Both are treated correctly. The localised terms cost \(T^N\) for \(N\) derivatives in \(k\) and gain \(T^{-2\kappa}\) from two local factors. The quintic term loses nothing, because the factorisation of the free group turns it into a product on the profile side with the factor \(\tau^{-2}\). All time integrals converge with a margin \(T^{-1/2}\).

**(b) Fixed point and manifold.** The growth \(\tau^3\) on the generalised kernel is compensated by the source \(\tau^{-N-3/2}\); in the weighted norm \(T^\kappa|n|\) this needs \(N\ge8\). Analyticity, codimension \(2N+6\), the uniqueness class and the isomorphism \(f\mapsto v_+\) are proved.

**(c) Return to \((t,x)\).** Convergence is stated in \(X_{N/2}\), because \(b\) derivatives of the remainder cost \(\lambda^{-b}\) and the local decay pays \(\lambda^{N/2+3/4}\). The formula for \(z^*\), the gradient rate, the weak limit of the mass density and the blow-up time \(t=0\) are correct. The constructed solution is the usual one by uniqueness in \(C(H^1)\).

**(d) Relation to the sentence of Bourgain and Wang.** The description is fair, with the qualification in F6. The spaces agree with [BW]: (1.17) and (1.18) define \(X_A\), and (1.19) defines \(\mathcal P_A\) by \(D^\alpha\phi(0)=0\) for \(|\alpha|<A-[d/2]\). For \(d=1\), \(A=N\) these are exactly \(X_N\) and \(\mathcal P_N\).

**Is a sentence of Section 0 or 6 stronger than what is proved?** Only the word "unique" in Section 0.5 (F3) and the word "initial", if it is attributed to [BW] (F6).

**Objections that I tried and that fail.**

* *Index.* \(Y_0\) has codimension \(2N+6\) in \(X_N\), but it is isomorphic to \(X_N^\flat\), which has codimension \(2N\). This is no contradiction: \(f\mapsto v_+\) is a wave operator, and \(\mathcal F\) annihilates the six-dimensional space \(N_0\).
* *The cut-off \(a\) lives at \(y\sim1\),* that is at \(k\sim1/\tau\), far below the scale \(T^{-1/2}\) of the norm, and each derivative costs \(\tau\). The five factors are so small there that the loss is compensated; see (B6) above.
* *\(\|\eta(\tau)\|_{X_N}\) is not bounded in \(\tau\).* It is used only for continuity on compact time intervals, never with a uniform constant.
* *\(A\) is only real-linear.* The transform, its inverse, \(\omega\) and the fixed point argument are all set up over \(\mathbb R\).
* *(0.10) is proved on half-lines.* The function is in \(H^N(\mathbb R)\), so the norms of the two half-lines add up.
* *Modulation parameters are missing.* They are not needed. For flat \(z^*\) the root part is \(O(\tau^{4-2\kappa})\) and all symmetry parameters are fixed at \(\tau=\infty\).

---

## 6. Second derivation of the critical step (3.2)

I regard (3.2) as the critical step: the contraction, the manifold and all rates depend on its exponent \(\frac32>1\). The following derivation uses neither (2.18), (2.19), (B5), (B6) nor the regions of Lemma 2.8. Let \(\tau\ge1\). \(C\) depends only on \(N\) and on fixed cut-offs.

### 6.1 An equivalent norm

*For \(h\in X_N\) and \(T\ge1\)*

\[ C^{-1}\|h\|_{\mathcal B_T}\ \le\ \|h\|_{X_N}+\sum_{j=0}^{N-1}T^{\frac12(N-j-\frac12)}\,|h^{(j)}(0)|\ \le\ C\|h\|_{\mathcal B_T}. \tag{6.1}\]

*Proof.* The second inequality is (2.13) together with (B3) at \(k=0\), where \(\omega_T(0)=T^{-1/2}\). For the first one, \(\omega_T^{-1}\le2|k|\) on \(|k|\ge1\), so this part of the norm is at most \(C\|h\|_{X_N}\). On \(|k|\le1\) we have \(\omega_T^{-1}\le2m\) with \(m(k)=\min(T^{1/2},|k|^{-1})\). Write \(h=P+R\), where \(P\) is the Taylor polynomial of degree \(N-1\) at 0. For \(b\le N-1\), \(|R^{(b)}(k)|\le|k|^{N-b-1/2}\|h^{(N)}\|_{L^2(0,k)}\). So Hardy's inequality on \((0,1)\) and \((-1,0)\) has no boundary term at 0, and the one at \(\pm1\) has the good sign. Hence \(\||k|^{-(N-b)}R^{(b)}\|_{L^2(-1,1)}\le C\|h^{(N)}\|_{L^2}\). For the monomials in \(P^{(b)}\), \(b\le j\le N-1\), one computes \(\|m^{N-b}|k|^{j-b}\|_{L^2(-1,1)}^2\le CT^{N-j-1/2}\). \(\square\)

(6.1) implies (B2). It also shows that the loss \(T^N\) in (B7) comes from the \(X_N\) norm, that is, from \(|k|\gtrsim1\): for \(|s|\le T\) the Taylor coefficients of \(e^{isk^2}h\) at 0 cost at most \(T^{N/2-1/4}\).

### 6.2 Local decay

*Let \(K\) satisfy (K1), (K2) of Lemma 2.8. Then (2.21) holds.* Write

\[ g=(1-\chi_1)g+\sum_{j<N}\frac{g^{(j)}(0)}{j!}\,k^j\chi_1+\chi_1R . \]

* *First term.* \(N\) integrations by parts and (K2) give \(CT^{-N}\|g\|_{X_N}\).
* *Taylor terms.* As \(K(y,0)=0\), the function \(\partial_y^\ell K\,k^j\chi_1\) vanishes at \(k=0\) to order \(j+1\). Split at \(|k|\sim\tau^{-1/2}\) and integrate by parts \(N\) times outside (possible since \(2N>j+2\)). The integral is \(O(e^{-c_0y}\tau^{-(j+2)/2})\). By (6.1), \(|g^{(j)}(0)|\le CT^{-\frac12(N-j-\frac12)}\|g\|_{\mathcal B_T}\). The product of the powers is \(T^{-N/2-3/4}=T^{-\kappa}\) for every \(j\).
* *Remainder.* \(|\partial_y^\ell K\,R|\le Ce^{-c_0y}|k|^{N+1/2}\|g^{(N)}\|_{L^2}\), and each derivative costs \(|k|^{-1}\). The dyadic piece \(|k|\sim2^{-i}\) contributes at most \(Ce^{-c_0y}\min(1,(\tau4^{-i})^{-N})\,2^{-i(N+3/2)}\|g^{(N)}\|_{L^2}\). The sum over \(i\) is at most \(C\tau^{-(N+3/2)/2}=C\tau^{-\kappa}\). \(\square\)

If \(K(y,0)\ne0\), as for a threshold resonance, the same computation gives only \(T^{-N/2-1/4}\).

### 6.3 The localised terms

Two local factors give \(T^{-2\kappa}\) and (B7) costs \(T^N\). The result is \(T^{N-2\kappa}=T^{-3/2}\). With a threshold resonance it would be \(T^{-1/2}\), which is not integrable. So (S4) is used quantitatively and is indispensable for this proof.

### 6.4 The quintic term

Drop the index \(\varsigma\). Let \(\zeta_j=e^{i\tau\partial_y^2}\zeta_{0,j}\), \(\widehat{\zeta_{0,j}}=-iH_j\), \(\|H_j\|_{\mathcal B_T}\le C|z_j|_\tau\), and \(G=aG_0\), \(G_0=F^{(5)}(\zeta_1,\dots,\zeta_5)\) on \(y>0\). By (3.4) and (B4) it suffices to prove \(\|p\|_{\mathcal B_T}\le CT^{-2}\Pi\) for \(p(k)=e^{i\tau k^2}\widehat G(k)\).

*The operator \(J\).* Let \(J=y+2i\tau\partial_y=M(2i\tau\partial_y)M^{-1}\), \(M=e^{iy^2/4\tau}\). Then \(Je^{i\tau\partial_y^2}=e^{i\tau\partial_y^2}y\) and \(\partial_k^bp=(-i)^be^{i\tau k^2}\widehat{J^bG}\). Because \(3-2=1\), \(J\) acts on \(F^{(5)}(\zeta_1,\dots,\zeta_5)\) as a derivation, with \(-\overline{J\zeta_j}\) for the conjugated factors.

*Bounds for one factor.* For \(b\le N\) in the first and \(b\le N-1\) in the second estimate,

\[ \|J^b\zeta_j\|_{L^2}+\|\partial_y^b\zeta_j\|_{L^2}\le C|z_j|_\tau,\qquad \|J^b\zeta_j\|_{L^\infty}+\|\partial_y^b\zeta_j\|_{L^\infty}\le C\tau^{-1/2}|z_j|_\tau, \tag{6.2}\]

the second one because \(\|e^{i\tau\partial_y^2}g\|_{L^\infty}\le C\tau^{-1/2}\|g\|_{L^1}\). Moreover, for \(l\le N-1\) and \(y\ge0\),

\[ |J^l\zeta_j(y)|\le C\tau^{-1/2}\,s(y)^{N-l-\frac12}\,|z_j|_\tau,\qquad s(y):=T^{-1/2}+\min\Big(1,\frac y{2\tau}\Big). \tag{6.3}\]

*Proof of (6.3).* If \(4s\ge1\), this is (6.2). Let \(4s<1\). We have \(J^l\zeta_j(y)=c\int e^{iky-i\tau k^2}\partial_k^lH_j\,dk\). The stationary point is \(\frac y{2\tau}\le s\), and the second derivative of the phase is \(-2\tau\). By (B3), \(|\partial_k^bH_j|\le C(|k|+T^{-1/2})^{N-b-1/2}|z_j|_\tau\) for \(b\le N-1\). Decompose the integral with smooth cut-offs at \(|k|\sim4s\) and \(|k|\sim1\).

* On \(|k|\lesssim4s\), van der Corput's lemma gives \(C\tau^{-1/2}s^{N-l-1/2}|z_j|_\tau\). For \(l=N-1\) the derivative of the amplitude is \(\partial_k^NH_j\in L^2\), and the Cauchy–Schwarz inequality gives the same bound.
* On \(4s\lesssim|k|\le1\) the derivative of the phase is at least \(\tau|k|\). With \(n=N-l\) integrations by parts on dyadic pieces one gets \(C\tau^{-n}s^{1/2-n}|z_j|_\tau\le C\tau^{-1/2}s^{n-1/2}|z_j|_\tau\), since \(\tau s^2\ge c\).
* The part \(|k|\ge1\) gives \(C\tau^{-n}|z_j|_\tau\), which is smaller. \(\square\)

*The \(X_N\) norm of \(p\).* At most one of the five factors carries more than \(\frac N2\) operators \(J\) or \(\partial_y\). Put this factor in \(L^2\) and the other four in \(L^\infty\): by (6.2), \(\|aJ^bG_0\|_{L^2}+\|\partial_y^N(aG_0)\|_{L^2}\le CT^{-2}\Pi\) for \(b\le N\). The remaining terms of \(J^b(aG_0)\) are \((2i\tau)^ia^{(i)}J^{b-i}G_0\), \(i\ge1\). They live on \(1\le y\le2\), where \(s\le CT^{-1/2}\), and by (6.3) they are at most \(CT^{-\frac54-\frac{5N}2+\frac{b+i}2}\Pi\le CT^{-\frac54-\frac{3N}2}\Pi\). Hence \(\|p\|_{X_N}\le CT^{-2}\Pi\).

*The Taylor coefficients of \(p\).* If \(T\le16\), then \(\|p\|_{\mathcal B_T}\le C\|p\|_{X_N}\le C\Pi\) by (2.13), and nothing is left to prove. Let \(T\ge16\), \(0\le j\le N-1\), \(n:=N-j\ge1\). Then \(p^{(j)}(0)=(-i)^j\int J^jG\,dy\).

* The terms with \(a^{(i)}\), \(i\ge1\), are negligible as before. The part \(y\le2T^{1/2}\) is at most \(CT^{-\frac34-\frac{5N}2+\frac j2}\Pi\) by (6.3), taking absolute values.
* Use a smooth dyadic partition of unity on \(y\ge T^{1/2}\), where \(a=1\). On the piece \(y\sim Y\), \(Y\ge T^{1/2}\), write \(J^jG_0=MB\) and integrate by parts \(n\) times with \(M=\frac{2\tau}{iy}\partial_yM\) and \(M\partial_y^mB=(2i\tau)^{-m}J^{j+m}G_0\). This gives terms bounded by a constant times
\[ \Big(\frac\tau{Y^2}\Big)^mY^{-(n-m)}\int_{y\sim Y}|J^{N-m}G_0|\,dy,\qquad 0\le m\le n . \]
* For \(Y\le\tau\), (6.3) bounds each of them by \(C\tau^{-\frac32-n}(Y/\tau)^{4N-n-\frac32}\Pi\). If \(m=0\) and one factor carries all \(N\) operators \(J\), that factor is taken in \(L^2\), with the same result. The exponent of \(Y/\tau\) is at least \(3N-\frac32>0\), so the sum over \(Y\le\tau\) is at most \(C\tau^{-\frac32-n}\Pi\).
* For \(Y\ge\tau\) the prefactor is at most \(Y^{-n}\). By (6.2), with two factors in \(L^2\) and three in \(L^\infty\), \(\|J^bG_0\|_{L^1}\le C\tau^{-3/2}\Pi\) for \(b\le N\). The sum is again at most \(C\tau^{-\frac32-n}\Pi\).

So \(|p^{(j)}(0)|\le CT^{-\frac32-(N-j)}\Pi\) and \(T^{\frac12(N-j-\frac12)}|p^{(j)}(0)|\le CT^{-\frac94}\Pi\). By (6.1), \(\|p\|_{\mathcal B_T}\le CT^{-2}\Pi\).

### 6.5 Conclusion

The part with \(E_\sigma\) is \(O(T^{N-5\kappa}\Pi)\), as in the text. So (3.2) is confirmed with the same exponents: \(T^{-3/2}\) for the localised terms and \(T^{-2}\) for the main quintic part. The rate \(T^{-2}\) is the natural one. Since \(T^{-2}d\tau\) is comparable with \(dt\), it says that in the variables \((t,x)\) the regular part sees a smooth nonlinearity during a finite time.

---

## 7. Complement: a linear space of data is impossible within \(\mathcal M_0\)

This is my own addition for question (d). It is not needed for Theorems A and B, and nobody else has checked it.

**Proposition.** *Let \(Y\subset X_N\) be a closed real subspace of finite codimension and \(\varrho>0\). Then the set \(\{Q+f:f\in Y,\ \|f\|_{X_N}<\varrho\}\) is not contained in \(\mathcal M_0\).*

So the sentence of [BW], read literally with linear spaces, cannot hold in the class of Theorem A, part 4. A nonlinear correction is necessary, and it is non-zero already at second order.

*Proof.* Suppose the set is contained in \(\mathcal M_0\).

*Step 1.* Let \(Z_0,\pi,G\) be as in Theorem A, part 3, and \(f\in Y\). For small \(s>0\), \(Q+sf\in\mathcal M_0\) means \(G(s\pi f)=s(1-\pi)f\). As \(G\) is of second order, \((1-\pi)f=0\). So \(Y\subset Y_0\). Moreover \(sf=\tilde f_s+\Psi(\tilde f_s)\) with \(\tilde f_s=sf+O(s^2)\) in \(Y_0\).

*Step 2.* Let \(L:Y_0\to X_N^\flat\) be the isomorphism \(f\mapsto v_+\). Conservation of the \(L^2\) norm, (0.10), and \(e^{i\tau\partial_y^2}v_+\rightharpoonup0\) give \(\|Q+sf\|_{L^2}^2=\|Q\|_{L^2}^2+\|L\tilde f_s\|_{L^2}^2\). Compare the orders \(s\) and \(s^2\):

\[ \mathrm{Re}\int Q\bar f\,dy=0,\qquad \|f\|_{L^2}^2=\|Lf\|_{L^2}^2\qquad(f\in Y). \]

*Step 3.* By (4.11) and Plancherel's theorem \(\|Lf\|_{L^2}^2=\frac1\pi\int_0^\infty(|h_+|^2+|h_-|^2)\,dk\) with \(h=\mathcal F[f]\). So both sides of the second identity are quadratic forms, and it can be polarised on \(Y\).

*Step 4.* Let \(D\) be the space of pairs of odd functions in \(C_c^\infty(\mathbb R\setminus\{0\};\mathbb C)\). Then \(\mathcal G(D)\subset Y_0\), and \(A\mathcal G[h]=\mathcal G[-i(1+k^2)h]\in\mathcal G(D)\). As \(Y\) is the common kernel of finitely many continuous functionals, \(D_Y:=\{h\in D:\mathcal G[h]\in Y,\ A\mathcal G[h]\in Y\}\) has finite codimension in \(D\). For \(f=\mathcal G[h]\), \(h\in D_Y\), the polarised identity for the pair \(Af,f\) gives

\[ \mathrm{Re}\int Af\,\bar f\,dy=\frac1\pi\,\mathrm{Re}\int_0^\infty(-i)(1+k^2)\big(|h_+|^2+|h_-|^2\big)dk=0 . \]

On the other hand \(Af=i(f''-f+9wf+6w\bar f)\), and only the last term contributes to the real part: \(\mathrm{Re}\int Af\,\bar f\,dy=6\,\mathrm{Im}\int wf^2dy\). So \(\mathrm{Im}\int wf^2dy=0\) for all \(f\in\mathcal G(D_Y)\).

*Step 5.* \(D\) is dense in \((L^2_{odd})^2\), and \(\mathcal G\) is an isomorphism of \((L^2_{odd})^2\) onto \(\ker P_0\), which has codimension 6 in \(L^2\). So the \(L^2\) closure \(K\) of \(\mathcal G(D_Y)\) is a closed real subspace of finite codimension in \(L^2(\mathbb R;\mathbb C)\), and \(\mathrm{Im}\int wf^2dy=0\) on \(K\). The space \(\{e^{i\pi/4}\varphi:\varphi\in L^2(\mathbb R;\mathbb R)\}\) has infinite dimension, so it contains some \(f\ne0\) of \(K\). For this \(f\), \(\mathrm{Im}\int wf^2dy=\int w\varphi^2dy>0\). This is a contradiction. \(\square\)

*Remark (second order).* Let \(Z_0\) be any complement of \(Y_0\) and \(G_2\) the quadratic part of the map \(G:U\to Z_0\). For \(f\in Y_0\) we have \(\mathrm{Re}\int Q\bar f\,dy=0\), because \(iQ\in N_0\). Conservation of the \(L^2\) norm for the datum \(Q+sf+G(sf)\), as in Step 2, gives in the order \(s^2\)

\[ 2\,\mathrm{Re}\int Q\,\overline{G_2(f)}\,dy=\|Lf\|_{L^2}^2-\|f\|_{L^2}^2\qquad(f\in Y_0). \]

By Steps 3 to 5 the right-hand side does not vanish identically on any closed subspace of \(Y_0\) of finite codimension. So \(G_2\ne0\) on each of them.

---

## 8. Numerical tests (evidence, not proof)

| Test | Result |
|---|---|
| Distorted waves on \(0\le k\le12\) | \(\Delta_\pm\) has no zero: \(\min\lvert\Delta_+\rvert/\langle k\rangle^2=0.168\), \(\min\lvert\Delta_-\rvert=0.126\). \(\delta_+\to-\frac{3\pi}2\), \(\delta_-\to-\pi\), which agrees with Lemma 2.2(4) |
| Trace of \(P_0=I-\mathcal G\mathcal F\), computed from the phases alone | The formula for \(J_X\) at \(k=\tilde k\) in the proof of Prop. 2.3(3) gives (formally) \(\dim\mathrm{Ran}P_0=1-\frac2\pi\delta_+(\infty)\) in the even and \(-\frac2\pi\delta_-(\infty)\) in the odd sector. The computed limits are \(\delta_+(\infty)=-1.500001\,\pi\), \(\delta_-(\infty)=-1.000001\,\pi\), so the dimensions are 4 and 2. This agrees with (S2) to (S4): \(\dim N_0=6\), and there is no other eigenvalue |
| Transform | \(\mathcal F=0\) on \(N_0\) up to \(10^{-7}\); \(\mathcal F\mathcal G=I\) up to \(1.3\cdot10^{-4}\); \(I-\mathcal G\mathcal F=P_0\) up to \(6\cdot10^{-4}\) (grid errors) |
| (3.2) for \(N=4\), 11 values of \(\tau\) from 32 to 1000, profile of borderline regularity (\(\sim\lvert k\rvert^{3.52}\) at 0) | fitted power of \(T\) for the left-hand side: \(-1.54\) for \(m=2\) and \(-2.00\) for \(m=5\). This agrees with \(T^{-3/2}\) for the localised quadratic terms and with \(T^{-2}\) for the main quintic part. The terms with \(m=3,4\) decay faster |
| (3.2) for \(N=4\), \(m=2\), profile with \(h'(0)\ne0\), same \(\tau\) | \(T^{3/2}\lVert\cdot\rVert_{\mathcal B_T}/\lVert h\rVert_{\mathcal B_T}^2\) stays between 474 and 965, without growth |
| Norm equivalence (6.1), \(N=8\), 300 random functions, \(1\le T\le10^{12}\) | ratio between 0.75 and 3.7 |
| Theorem A, \(N=8\), equation solved backwards from \(\tau=30\), size \(\varepsilon\) | \(\lVert\Psi(f)\rVert/\varepsilon^2=0.634,\ 0.590,\ 0.573\) for \(\varepsilon=0.4,\ 0.2,\ 0.1\). The 6 root conditions and the Taylor coefficients of \(\mathcal F_\pm[\eta(0)]\) at \(k=0\) are \(O(\varepsilon^2)\), as they should be for the tangent space \(Y_0\) |
| Mass identity \(\lVert Q+f+\Psi(f)\rVert_{L^2}^2=\lVert Q\rVert_{L^2}^2+\lVert v_+\rVert_{L^2}^2\) | holds to six digits for the same three solutions |
| Theorem B, \(N=8\), \(\varepsilon=0.2\) | \(\lVert u-S-z^*\rVert_{X_4}=113,\ 66.2,\ 46.1,\ 35.3,\ 27.9\) at \(\lvert t\rvert=0.125,\ 0.0625,\ 0.0417,\ 0.0312,\ 0.0244\), with \(z^*\) from (5.6) and \(\lVert z^*\rVert_{X_4}=135.5\). The quotient by \(\lvert t\rvert\) is 906, 1060, 1108, 1130, 1145, so the norm is \(O(\lvert t\rvert)\) for this smooth datum. This confirms the constants and phases in (4.11) and (5.6). Moreover \(\lvert t\rvert\,\lVert\partial_xu\rVert_{L^2}-\lVert Q'\rVert_{L^2}\approx0.205\,\lvert t\rvert^2\), within the bound of part 2 |
| Section 7, Step 4: \(\frac d{d\tau}\lVert e^{\tau A}f\rVert^2=12\,\mathrm{Im}\int w\,(e^{\tau A}f)^2dy\), while \(\lVert Le^{\tau A}f\rVert\) is constant | four random \(f\in\mathcal G(D)\), \(\tau=0,\ 0.7,\ 2\): both sides agree up to \(1.1\cdot10^{-5}\) for values between \(0.04\) and \(2.95\) in modulus |
| Section 7, form \(q(f)=\lVert f\rVert_{L^2}^2-\lVert Lf\rVert_{L^2}^2\) on a 96-dimensional subspace of \(\mathcal G(D)\) | eigenvalues of both signs relative to \(\lVert Lf\rVert^2\), decreasing geometrically: \(2.58,\ 0.46,\ 0.46,\ 0.038,\dots\) and \(-0.17,\ -0.078,\ -0.022,\dots\) |
| Section 7, Remark: \(2\,\mathrm{Re}\int Q\overline{\Psi(f)}\,dy/\varepsilon^2\) for the solutions of the test of Theorem A | \(-0.132,\ -0.058,\ -0.035\) for \(\varepsilon=0.4,\ 0.2,\ 0.1\); the predicted limit is \(-q(f)/\varepsilon^2=-0.0205\), and quadratic extrapolation to \(\varepsilon=0\) gives \(-0.023\) |

The scripts are in the output folder.

---

## 9. Literature and credit

**Is the theorem known?** I found no earlier proof. I searched arXiv (more than 60 queries by author and by subject, last on 30 December 2026) and the web, and I screened the titles, and where necessary the reviews and abstracts, of the works that cite the three basic papers: in zbMATH Open for [BW] (75), [KS] (38) and [MRS] (40), together 102 different works; in OpenAlex for [KS] (59) and [MRS] (67), together 101 different works. The nearest results are the following.

* [KS]: codimension one, but existence only. Continuity of the correction is explicitly left open there. The comparison in Section 6.2 is fair once F1 is added.
* [KLR], Theorem 2: final data, existence, for the \(L^2\)-critical Hartree equation in \(\mathbb R^4\) (F4).
* J. Krieger, W. Schlag [KriSch1]: supercritical powers. A different equation and a different regime.
* W. Schlag's survey arXiv:math/0509019v2, p. 8: for the critical case it only refers to [KS].
* G. Perelman, *Formation of singularities in nonlinear dispersive PDEs*, Proc. Int. Congr. Math. 2022, vol. 5, 3854–3879, p. 3862: for the pseudo-conformal rate near the mass of \(Q\) she names the constructions of [BW] and [KS] and the instability theorem of [MRS], and no result on a manifold of data. She is the author of the codimension one conjecture. The database MathDB lists this conjecture (entry 379226 of August 2026) without any recorded progress; I saw that page only through a search engine.
* C. Collot, P. Germain, arXiv:2306.03668v1: asymptotic stability in one dimension under the condition \(\frac d{d\omega}\|\Phi_\omega\|_{L^2}^2>0\). The critical power is excluded and named as an open problem (F5).
* K. Kim, S. Kwon (F4): the closest analogue, for another equation.
* Y. Martel, F. Merle, K. Nakanishi, P. Raphaël, arXiv:1502.04594v1 (critical generalised Korteweg–de Vries equation, \(C^1\) threshold manifold of codimension one) and M. Beceanu, arXiv:0909.1180v2 (cubic equation in three dimensions, real-analytic centre-stable manifold of codimension one). Related manifolds, but no blow-up with the pseudo-conformal profile. I read the abstracts.
* S. Cuccagna, M. Maeda, survey arXiv:2009.00573v1: a search of the text for the critical case found no result of this kind.
* J. Jendrej: the arXiv lists of his papers on the Schrödinger equation and on manifolds contain nothing on this problem.

**Is the credit fair?** Yes, after F1 and F2. F4 and F5 complete the picture.

---

## 10. What I did not check

* The paper of G. Perelman [P] is not openly available to me, so I did not read it. The note says the same.
* T. Ritschl, *Stability of Solitary Waves for the nonlinear Schrödinger Equation*, dissertation, Bonn 2024 (hdl 20.500.11811/11701). The abstract announces a full characterisation of the spectrum of the linearised operator, including the critical exponent. I could read only the abstract. The authors may want to compare it with (S1) to (S4).
* J. Bourgain, *Problems in Hamiltonian PDE's*, Geom. Funct. Anal., Special Volume GAFA 2000, Part I, 32–56, and his book of 1999 (F8, point 7) are not openly available to me. So I do not know whether they contain a more precise form of the question.
* The OpenAlex list of works that cite [BW] (daily limit reached). I used the list of zbMATH Open instead.
* Sections 1 and 2 beyond the statements listed in Section 3 above. They belong to audit A.
