*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version of `ADDENDUM-NLS-RAPID-DECAY.md`, Sections 4 to 7. The findings F1 to F9 are carried out in the published version (F6 with the names of the public files, without hashes). The programs are in `checks/nls-rapid-decay-audit-b`. sha256 of the original report: 3c4b942f2c26148e19f66b7f6cb55e075e5117c44d1a70c615160b01f874f8f5.*

# Audit B of `ADDENDUM-NLS-RAPID-DECAY.md`: Sections 4 to 7

30 December 2026.

**Object.** The audited version of `ADDENDUM-NLS-RAPID-DECAY.md`, 84834 bytes, sha256 dd26299accf3147aad73afa2c92ee9649894767111541edb4849bbad3ad0ce15 (checked), called B2.

**Companions**, compared in their final versions: `NOTE-NLS-RANDOM-POTENTIAL.md` (sha256 of the version which I read: 3a2e1dc6...) with its author's list of corrections (5ed4e88b...), which are made in the public version, called [B]; `ADDENDUM-NLS-RANDOM-POTENTIAL.md` (version 3, 3122c6a4...), called [B′]; `NOTE-WAVE-RANDOM-POTENTIAL.md` (version 11, 633eb8f6...), called [C].

**What I did.** I read the whole text four times and derived the formulas of Sections 4 to 6 again each time. I used the statements of Sections 2 and 3 as they are written; their proofs are the subject of `AUDIT-NLS-RAPID-DECAY-A.md`. Theorem 8 is proved by changes in the proof of Theorem 2: I checked every changed step, and Lemma 3 completely; for the unchanged steps I rely on the proof of Theorem 2. I did not look for reports of other readers.

## 1. Verdict

**Sections 4 to 7 as a whole: VALID WITH MINOR FIXES.** I found no gap, and no error in a statement, a constant or an exponent of Sections 4 to 6. One sentence is missing in a proof (F1). The missing fact is true and is proved below, so the repair is complete. All other findings concern the wording of Section 7 or of the header, or are optional.

| Item | Verdict | Findings |
|---|---|---|
| Section 4.1: (26), (27), \(H_0\), boxes, (H1) | VALID WITH MINOR FIXES | F1 |
| Lemma 4, (28) | VALID | |
| (29)–(33), order of the constants | VALID | |
| Proposition 5 (a)–(e), (34)–(36) | VALID | |
| Section 5: the limit, assertions (i)–(v) | VALID | |
| Lemma 6 and assertion (vi) | VALID | |
| Theorem of Section 1, given Sections 2 and 3 | VALID | |
| Corollaries 1 and 2 in the situation of Section 1 | VALID | |
| (36′), use of Lemma 7.1 of [C], disjoint tori | VALID | |
| (40), Proposition 1′ | VALID | |
| Theorem 8 | VALID | F5 (cosmetic) |
| Lemma 9 | VALID | |
| (47), the tori and the limit in Section 6.4 | VALID | the sentence of F1 covers it |
| Theorem 7, examples, comparison | VALID | |
| Corollaries 1 and 2 in the situation of Theorem 7 | VALID | |
| Section 6.5 | VALID | F7 (optional) |
| Section 7 | VALID WITH MINOR FIXES | F2, F3, F4, F8, F9 |

## 2. Findings

**F1. Section 4.1, after the display of \(H_0\); used again in Section 6.4. Minor.**
The text passes from \(H^{(N)}\circ\Xi\) to the series \(H_0\), but does not say why the points (27) lie in the domain \(\{|q_j|\le Rj^{-3/2}\}\) of \(\Xi\). Theorem 2 works on the set \(|z_j|,|\bar z_j|\le\mathrm e\,\beta_{0,j}\), and \(\beta_{0,j}\) is not bounded in \(j\). The final version of [C] has such a remark in Section 5.1.
*Text to add:* "The identity \((\mathcal N+P^{(N)})\circ\Xi=\mathcal N+P'\) is used only near the torus of Theorem 2 (Theorem 8). There \(|\mathbf q'_j|\le C_4j^{-3/2}\) by Proposition 5(b), and \(|\mathbf q'_j|\le C_6j^{-5/2}\) in Section 6.4. As \(C_4,C_6<R\), a neighbourhood of the torus belongs to the domain of \(\Xi\). For \(m_0\) large (27) even maps the whole domain of level \(0\) into it. In Section 4 \(\mathsf b_0\le\frac14\mathfrak r\), and (33) gives \(\mathrm eI_j^{1/2}\beta_{0,j}\le\mathrm e\,(e^{-\mathfrak r\mathsf h(j)})^{3/4}\le\mathrm eC_4j^{-21/8}\le Rj^{-3/2}\). In Section 6.4 \(\mathrm eI_j^{1/2}\beta_{0,j}\le\mathrm e\,2^\ell j^{-\mathsf B}\le Rj^{-3/2}\) by (46) and \(R\ge2C_6\)."
There is no circle: the first estimate in Proposition 5(b) follows from Theorem 2(b), (30) and (33) alone.

**F2. Section 7, first paragraph, and "Not settled", item 1. Cosmetic.**
"A little faster than every power of \(\kappa_j\)" is right for the lower bound in (G) and (L), but not for \(\kappa_j\) itself, which may be much larger. "Smaller than a large power of the numbers \(\kappa_j\)" is right for large \(j\), or up to a constant: in Theorem 7 \(I_j\le j^{-M}c_0^{-2r}\kappa_j^{2r}\), and \(c_0^{-2r}\) can be large.
*Text:* "a little faster than every power of the assumed lower bound for \(\kappa_j\)"; "are, for large \(j\), smaller than a large power of \(\kappa_j\)".
Outside my part, the header says "a little faster than the Fourier coefficients of the potential". Better: "a little faster than every power of the lower bound for the random coefficients".

**F3. Section 7, first paragraph. Cosmetic.**
"The probability is \(1-C|\mu|^{1/100}\)". The theorems give only a lower bound.
*Text:* "The probability is at least \(1-C|\mu|^{1/100}\)".

**F4. Section 7, second paragraph and Sources. Minor (fairness).**
B2 cites Bourgain's paper of 1996 only for the parameters \(v_i\). Its existence result for typical real analytic potentials is the nearest earlier result to the example which B2 stresses, and it is not mentioned. ([B], Section 9, to which B2 refers, does mention it.)
*Text to add:* "In 1996 Bourgain constructed, for the wave equation \(u_{tt}-u_{xx}+Vu+\varepsilon f(u)=0\) with Dirichlet conditions and 'typical real analytic \(V\)', almost periodic solutions with a full set of frequencies, for amplitudes with \(|a_j|\to0\) 'sufficiently fast' (Geom. Funct. Anal. 6 (1996), Proposition 6.1.3, p. 229). The decay conditions are not made explicit there, and he writes that it 'looks worthwhile to try to reorganize it in order to get results for a less restrictive assumption' (p. 230). Theorem 7 gives an explicit condition of this kind for the Schrödinger equation and for random real analytic potentials with independent coefficients; for the wave equation see [C], Theorem 5."
Optional: the survey of 1998 speaks of two independent constructions, by J. Pöschel and by Bourgain; one may add "(constructed by J. Pöschel and by himself)" in the first sentence of the paragraph.

**F5. Theorem 8. Cosmetic.**
\(m_*\) need not depend on \(c_0\): the lower bound for \(\kappa_j\) enters only through (21), which Theorem 8 assumes. The statement is correct as it stands.

**F6. Header. Cosmetic.**
The header cites version 10 of [C] and an earlier version of [B′]. The numbers of all quoted sections, lemmas, theorems and formulas are the same in version 11 of [C] and version 3 of [B′]. Name the final versions with their hashes, and also the list of corrections to [B].

**F7. Section 6.5, the bracket on \(\Xi\) and \(\eta\). Optional.**
The dependence of \(\Xi\) on \(\eta\) can be avoided as in [B′] (final version, remark after Theorem B). Propositions 1 and 1′ use only the first two bounds in (4), and these hold on all of \(\mathcal V\) without (ND). With a separate constant for them in the definition of "fast" and in \(A\), \(\Xi\) does not depend on \(\eta\).

**F8. Section 7, last sentence. Minor (factual).**
"We have found no earlier result with an explicit rate for a multiplicative potential" is too wide. J. Rui, AIP Advances 13 (2023), 035235, Theorem 1.1, has tori of full dimension with explicit, super-exponentially small actions for a Schrödinger equation with a potential \(\psi(\omega t,x)\). This potential is multiplicative, depends on \(x\) and is almost periodic in time. Item 19 of the list of corrections to [B] has already corrected the same sentence there; B2 repeats the old wording. B2 also does not mention the preprint of Li, Wang and Wu on the wave equation, which was not accessible to the author of [C].
*Text:* "We have found no earlier result with an explicit rate for an equation with a time independent, non-constant multiplicative potential. (J. Rui, AIP Advances 13 (2023), 035235, Theorem 1.1, has an explicit super-exponential rate for a potential which is almost periodic in time. The preprint SSRN 5554672 of S. Li, P. Wang and X. Wu on the wave equation was not accessible to us.) This is a statement on our search, see Section 9 of [B]."
In the sentence on Tong and Li it would be clearer to say: "there the random numbers \(v_j\) are uniformly distributed in one fixed interval and do not decrease with \(j\)".

**F9. Section 7, "Not settled", item 5. Cosmetic.**
Item 7 of Section 8 of [B] gives numbers for \(m_0\) and \(\mu_0\). They are not those of B2.
*Text:* "What is said in Section 8 of [B] and in Section 6, item 4, of [B′] on the constants, the uniqueness, the stability and the measure of the tori applies here as well, except for the numbers: by (29) \(|\mu|\le C_2^{-1000}2^{-44m_0}\)."

## 3. Section 4

**Coordinates.** The bracket of Section 2 gives \(\{q_j,\bar q_j\}=-\mathrm i\), so (27) gives \(\{z_j,\bar z_j\}=\mathrm i/I_j\). The bracket (4.1) of [C] gives \(\mathrm i\varsigma_0/I_j\). So the equations of \(H^{(N)}\circ\Xi\) are those of \(\varsigma_0^{-1}H^{(N)}\circ\Xi\) for (4.1), and \(\lambda_jq_j\bar q_j=\lambda_jI_j(1+\varsigma_0y_j)\) gives \(H_0\) up to a constant. (26) is one term of (8), because \(d_k(\gamma)\ge1\).

**Boxes and (H1).** For \(j\le J_n\) we have \(\tau_j\ge\min(\kappa_j,\frac12 2^{-m_0})\ge\frac12 2^{-m_n}\), which is (21). Two points of a box differ by at most \(2\tau_i\) in the \(i\)-th coordinate. With the factor 2 in (2) this gives the bound \(4\sum_i(\dots)\), which tends to \(0\) for \(m_0\to\infty\). (5) gives the vector in (H1) with the required support. Here \(m_0\) must be large depending on \((\kappa_i),(\kappa_i'),\delta_0,J_*\); the dependence of \(\mu_0\) which the Theorem states covers this.

**Lemma 4.** I derived \(T_{k,\gamma}\) from (4.6) of [C] with \(\varkappa_k=1\), and then \(\mathsf E\). (18), applied to \(|e|,n_2^2,\dots,n_q^2\), gives \(\mathsf h(n_1)\le\mathsf h(n_2)+\bar{\mathsf H}(e)+(1-\eta)\sum_{i\ge3}\mathsf h(n_i)\), whichever of \(n_2^2\) and \(|e|\) is larger. This implies the bound for \(\mathsf E\). With \(\mathsf b_0\le\frac14\mathfrak r\eta\) and \(r_0\ge8^{1/s}\mathrm eC_3\) one gets (28). In a family \(\gamma\) is determined by \(n_1\), and also by \(n_2\). So there are at most \(J_0+1\le2J_0\) classes, and \(\sum(k/n_1)^2\le2+2n_3\le4n_3\). The last sum converges, because \(\zeta(3)^{q-2}\le2^{q/2}\).

**Order of the constants.** \((\mathsf h,\mathfrak r)\), then \(C_3,C_4,C_5,r_*\), then \(r_0\), then \(\rho=e^Ar_0\), then the constant in (26), then \(C_2\), then the lower bound for \(m_0\), then \(\mu_0\). There is no circle, and \(C_2\) does not depend on \(m_0\).

**(29) to (31).** \(\frac1{1000}+\frac1{30}+\frac1{100}=\frac{133}{3000}<\frac1{22}\). (30) gives \(2^{-m_0/2}\le C|\mu|^{0.011}\) (needed: \(\frac1{100}\)), \(2^{-8m_0}\le C|\mu|^{0.176}\) (needed: \(\frac17\)) and \(2^{-m_0/(300s)}\le C|\mu|^{22/300}\) (needed: \(\frac1{15}\)). In (31) the numbers \(n_i,\gamma_i\) do not depend on \(N\), and the excluded set has measure at most \(\sum_i2^{-i}|\mu|\).

**Proposition 5.** The order of the proof is (34), (35), (b), (a), (c), (d), (e). Nothing is used before it is proved.
* (b) \(e^{1/2}j(1+Cj|\mu|^{1/15})\le2j^2\), then (33) and (9).
* (c) follows from the bound for \(\dot{\mathbf q}_j\) and the equation. \(\lambda_j\ge\frac12j^2\) is used only for \(j^2\ge2C_0\); the other \(j\) are finitely many.
* (d) The cases \(k\ge j\) and \(k<j\) give \(|\mathbf q'_k|_{[j]}\le2\min\{I_k^{1/2},I_j^{1/2}\}\). The cases \(n_1\ge j\) and \(n_1<j\) give the bound \(4C_5(2C_4)^{|\gamma|}I_j^{1/2}j^{3/2}\Pi(\gamma)^{-3/2}\). (9) and \(2C_4\le R\) finish the proof.
* (e) Under (27) \(\varpi=-\mathrm{Im}\sum\bar q_kdq_k\) is the form \(\alpha\) of Theorem 2(e). \(\Xi\) preserves \(d\varpi\) and the polydisc is contractible, so the integrals over closed curves agree.

**Which terms cannot be small, and how they are treated.** These are the terms with one high mode \(n\) and otherwise low modes, the forced response of the mode \(n\). They are in general at least of the order of the \(n\)-th Fourier coefficient of \(V\), up to powers of \(n\), and this is not small relative to \(I_n^{1/2}\). But their energy \(|e|\) is of the order \(n^2\). The flow multiplies them by \(e^{-|e|/4}\), and in Section 6 by \(e^{-\mathsf T|e|/4}\). This beats \(I_n^{-1/2}\): in Section 4 because \(\mathsf h(n)=o(n^2)\), in Section 6 because \(\Upsilon(y)\le\Upsilon(1)y\) for \(y\ge1\) and \(\mathsf T/4=r\Upsilon(1)+M\). Terms with small energy and \(l\ne0\) are treated by the KAM theorem. If at least three factors lie above \(J_n\), the weights make them small. If at most two do, the step removes them, or postpones them when their divisor is small.

**Frequencies and uniformity.** The frequencies \(\lambda_j(v)\) are used only through (4) and (H1); no independence of the \(\lambda_j\) is assumed. All constants are independent of \(N\) and \(j\). By (d) the coefficient of \(\psi_j\) at the frequency \(\omega_j\) is \(I_j^{1/2}(1+O(|\mu|^{1/15}))\), uniformly in \(j\).

## 4. Section 5

* **Probability.** \(\mathcal G\) is the upper limit of the sets \(\mathcal G_N\), so \(\mathbb P(\mathcal G)\ge\limsup\mathbb P(\mathcal G_N)\ge1-C|\mu|^{1/100}\). The subsequence depends on \(v\). No measurable dependence of the torus on \(v\) is claimed.
* **Convergence of the tori.** For each \(X\) only finitely many \(l\) have \(\mathfrak w(l)\le X\), and the others contribute at most \(CX^{-1}j^{-3/2}\) to \(\sum_l|\mathbf q_{j,l}|\). So a diagonal sequence converges uniformly on \(\mathbb T^{\mathbb N}\).
* **Solution in \(H^2\).** \(|\mathbf q_j|\le Cj^{-7/2}\) gives \(\sum_jj^4|\mathbf q_j|^2<\infty\) uniformly in \(N\). \(V^{(N)}\to V\) and \(\psi_j^{(N)}\to\psi_j\) uniformly.
* **Rational independence.** \(|l^{(i)}\cdot\omega^{(N)}|>\gamma_i\) with \(\gamma_i>0\) independent of \(N\), so \(|l^{(i)}\cdot\omega|\ge\gamma_i\) in the limit.
* **Actions.** The terms of the sum in (e) are at most \(Ck^{-7/2}k^{-3/2}\). The limit gives exactly \(I_j\).
* **Injectivity.** If \(\mathcal K(\theta)=\mathcal K(\theta')\), uniqueness of the solutions and density of the orbits give \(\mathcal K(\theta+\varphi)=\mathcal K(\theta'+\varphi)\) for all \(\varphi\). The coefficient at \(-\mathbf e_j\) is not \(0\), so \(\theta_j=\theta_j'\).
* **Lemma 6.** The index \(l\) of the bracket contributes at most \(C(\gamma)l^{3-6}\), which gives the tail \(C(\gamma)J^{-2}\). The coefficients of \(\Xi\) are obtained degree by degree, with the tail from (14) for the row \(n\). Fatou's lemma gives (9) in the limit, and \(\Xi\) is injective on the ball with half the radius for small \(|\mu|\). \(\Xi\) depends on the data through \(C_0\) (the definition of "fast") and \(r_0\), but not on \((I_j)\).
* **Lemma 7.1 of [C]** is quoted correctly. In its final version it assumes only (i)–(v) and (6.3), whose analogue here is (36′). All hypotheses hold: linear flow with dense orbits, homeomorphism onto the image, uniqueness of bounded solutions, exact actions, and dominance of the coefficient at \(-\mathbf e_j\) for small \(|\mu|\) by (36′). The proof (automorphisms of \(\mathbb T^{\mathbb N}\), induction on \(j\)) does not use the wave equation.
* **Corollaries.** With \(\mu=A_i=i^{-200}\) the exceptional probabilities are at most \(Ci^{-2}\). \(\Xi\), \(m_0\), the boxes and \(n_i,\gamma_i\) do not depend on the sequence \(a\). Measurability in \((v,a)\) follows as in [C], Section 7: for fixed \(N\) each level has finitely many boxes and finitely many admissible vectors with \(|c_{\rm low}|\le K_n\).

## 5. Section 6

**Hypotheses of Theorem 7.** Only the lower bound (37) is assumed, with \(\Upsilon\) continuous, nondecreasing, concave and \(\Upsilon(0)=0\). No regularity or monotonicity of \(\kappa_j\) is needed or used. The last remark in "Examples" on functions \(H\ge r\Upsilon\) is right: a concave function \([0,\infty)\to[0,\infty)\) is automatically nondecreasing, and one takes \(H/r\) in place of \(\Upsilon\).

**The power of \(\kappa_j\).** If \(\kappa_i=c_0e^{-\Upsilon(i^2)}\), then (38) says \(I_j\approx j^{-M}(\kappa_j/c_0)^{2r}\) up to a factor in \([\frac12,1]\). So the power is \(2r\ge2\cdot10^6\) for the actions and \(r\ge10^6\) for the amplitudes. If only a lower bound for \(\kappa_i\) is known, the same holds with the lower bound in place of \(\kappa_j\).

**Random real analytic potentials, recomputed.** \(\Upsilon(y)=a\sqrt y\) is continuous, nondecreasing and concave, and \(\Upsilon(0)=0\). As \(\Upsilon(i^2)=ai\), (37) is \(\kappa_i\ge c_0e^{-ai}\), and (38) is \(\frac12j^{-M}e^{-2raj}\le I_j\le j^{-M}e^{-2raj}\) with \(r\ge10^6\), \(M\ge2\cdot10^6\). The statements in the header, in Section 6.1 and in Section 7 are right. (ND) is needed, for instance in the case (F) or (S). For \(V_v\) to be real analytic one needs in addition an upper bound \(\kappa_i,\kappa_i'\le Ce^{-a'i}\) and a real analytic \(V_1\).

**(40) and Proposition 1′.** In (40) the factor \((j_2/k)^{3/2}\) cancels \(j_2^{-3/2}\) and leaves \(k^{-3}(j_3\cdots j_{2p})^{-3/2}\). The sum over \(j_2\) then converges, because for given \(a_1,a_3,\dots,a_{2p}\) at most \(2^{2p-1}\) values of \(a_2\) give a nonzero integral. In Proposition 1′ the inequality \(\Lambda_k(\gamma)\le\Lambda_k(\gamma')\Lambda_l(\gamma'')\) holds because \(l\le n_1(\gamma')\), and the same argument covers compositions. (42) follows with \(r_0=eR\).

**Theorem 8.** \(\ell=369678.5<4\cdot10^5\), \(\frac34\ell c_2=\log2/(5s)\), \(J_n\le2^{m_n/1386}\). Lemma 3 uses only \(J_n\le2^{m_n/1000}\), (21), (22), (H1) and that \(J_0\) is large, so it holds with the new \(J_n\). The quotient of the weights is at most \(2^{m_n/5}\), at most \(1\) for \(l=0\), and at most \(2^{-(a-2)m_n/5}\) for \(a\ge3\). The number of classes is at most \(J_{n+1}+1\) for \(a\le2\) and \((3J_{n+1})^a\) in general. The step for the measure needs \(0.305-2+0.04<-1\), which is true. I derived Lemma C.2 (a)–(d), (C.6) and (C.7) of [C] again. They concern only the weights \(\beta_{n,j}\); the new factor \(g_n\ge1\) can be dropped there.

**Lemma 9 and the tori.** \(r\ge2\ell=739357\), \(\frac M2-2\ell\ge260643\), \(\mathsf B\ge630321\), and \(\mathsf B\ge\frac M4\). The splitting \(\mathsf u(x)=\mathsf u_1(x^2)+\mathsf u_2(x)\) with \(\mathsf u_1\) concave is right; this is where the concavity in \(j^2\) is used. (47), the new versions of (b), (c), (d), the limit and (39) are correct.

**Losses against gains.** The estimates contain no explicit factor \(1/\kappa_i\). A small \(\kappa_i\) delays the level at which the parameter \(v_i\) can be used: \(i\le J_n\) requires \(\Upsilon(i^2)+\log(1+i)\le c_2m_n\). Until then the \(i\)-th component is measured in the larger unit \(I_i^{1/2}\beta_{n,i}\). Here \(\beta_{0,i}\le e^{\ell(\Upsilon(i^2)+\log(1+i))}\), which is the \(\ell\)-th power of the reciprocal of the lower bound (37), up to a power of \(i\) and a constant. The actions compensate this, because \(I_i^{1/2}\) contains \(e^{-r\Upsilon(i^2)}\) with \(r\ge2\ell\) and \(i^{-M/2}\) with \(\frac M2>2\ell\).

**Is (vi′) sufficient for the claimed conclusions?** Yes. (i)–(v) are derived from Proposition 5 alone, and its proof uses (47), not (vi). In [B] the assertion (vi) is used only for the disjointness in Corollary 2(b); here (36′) and Lemma 7.1(b) of [C] replace it. What is lost is the estimate \(|q_j'|^2=I_j(1+O(|\mu|^{1/15}))\) at every point of the torus. The text says this openly (Section 6.1, "Comparison", and Section 7, item 4).

## 6. Section 6.5

(ND) is used only for (5), and (5) only for (H1). Proposition 4 of [B′] needs only \(\kappa_i>0\) and \(\sum(\kappa_i+\kappa_i')<\infty\). So without (ND):

* **Theorem of Section 1 and Theorem 7, fixed \(\mu\):** true for every \(\eta>0\) and \(0<|\mu|\le\mu_\eta\), with probability at least \(1-\eta-C_\eta|\mu|^{1/100}\). There is no statement for almost every \(v\) at fixed \(\mu\), and no rate in \(\mu\), since \(\mu_\eta\) and \(C_\eta\) come from a compactness argument.
* **Corollary 1:** true for almost every \(v\), with a constant which depends on \(v\).
* **Corollary 2(b):** true for almost every \(v\).
* **Corollary 2(a):** not claimed, correctly.
* **Disjoint tori for different sequences:** true whenever \(v\) lies in both sets; this does not use (ND).

This is what the text says.

## 7. Section 7, sentence by sentence

* *What is proved.* The first three sentences are covered by Theorem 7 and by the Theorem of Section 1 (F2 for the wording). "With a concave function \(\Upsilon\)" is enough here. Since \(\kappa_i\to0\), \(\Upsilon\) must be unbounded, hence nondecreasing. \(\Upsilon(0)=0\) is reached by changing \(c_0\), which changes the actions only by a constant factor. The sentence on the probability needs "at least" (F3). The part on the case without (ND) agrees with Section 6.5.
* *Bourgain 1998.* Both quotations are exact; I compared them with the page image, p. 20. The comparison with [B] and with B2 is fair. "Like a fixed large power of the lower bound" is right up to the factor \(j^{-M}\).
* *Item 1* is right with F2, and the obstacle is described correctly.
* *Item 2* is right. For \(\mathsf h(x)=x^2\) and \(k^2=a^2+b^2-c^2\) the ratio is \(e^{-2\mathfrak rc^2}\), which does not become small for large \(a,b\). For \(\theta>2\) the ratio is unbounded, for instance along \(k^2+1=2a^2\).
* *Item 3* is right ([B′], Section 6, Remark 2). *Item 4* is right. *Item 5*: F9.
* *Sources.* The citations of Treschev, of (4.16), (4.17) in Bourgain 1996, and of Tong and Li are right. The last sentence: F8.

**Relation to the paper of 1996.** What B2 says about it is correct but incomplete (F4). The existence result there, Proposition 6.1.3, is for the wave equation (6.1) with a periodic, even, real analytic potential. The title of Section 6 names the Schrödinger equation too, but the section treats "the model of a wave equation". For the Schrödinger equation the paper proves stability for times \(|t|<\varepsilon^{-M}\) (Proposition 4.18). That such tori were also constructed for the Schrödinger equation is stated in the survey of 1998, which B2 quotes correctly.

## 8. Second derivation of the critical step

The step which I find most critical is the passage from level \(n\) to level \(n+1\) in Theorem 8. A term with one high mode can grow there by the factor \(2^{200m_n}\). One has to see three things: this does not destroy the iteration, the losses do not accumulate, and the starting estimate (Lemma 9) is compatible with the same weights. I follow a single term, instead of the norms.

**Units.** Measure the \(j\)-th component at level \(n\) in the unit \(I_j^{1/2}\beta_{n,j}\). In the equation of the mode \(k\) a term \(G_\mu e_\mu\) has the relative size
\[ I_k^{-1}\beta_{n,k}^{-2}\ \max_{j\in\operatorname{supp}\mu}(I_k/I_j)^{1/2}\ |G_\mu|\ \prod_j\beta_{n,j}^{d_j(\mu)} \]
(I omit \(e^{\sigma_n|\mu|}\) and \(g_n\), which only decrease with \(n\)). From level \(n\) to \(n+1\) it is multiplied by \(\exp(2\mathsf d_n(k)-\sum_jd_j(\mu)\mathsf d_n(j))\). Here \(\mathsf d_n(j)=\min\{\mathsf S_n(j),\bar{\mathsf d}_n\}\) is nondecreasing in \(j\), equal to \(0\) for \(j\le J_{n-1}\) and to \(\bar{\mathsf d}_n\) for \(j\ge J_n\), and \(e^{\bar{\mathsf d}_n}=2^{200m_n}\). Hence:

* there is no loss if \(d_k(\mu)\ge2\) (in particular if \(l=0\)), or if another mode \(j\ge k\) occurs in \(\mu\);
* the loss is at most \(2^{200m_n}\) if \(k\) is the only highest mode and occurs once;
* there is a gain of at least \(2^{200(a-2)m_n}\) if \(a\ge3\) factors lie above \(J_n\).

The change \(y=\rho_ny'\) and the division by \(\rho_n\) multiply the coefficient by \(\rho_n^{|m|-1}\), \(\rho_n=2^{-100m_n}\).

**One step.** The table contains exponents of \(2^{m_n}\) after raising to the power \(s=\frac1{1000}\). Constants are omitted, and so is the factor \(\epsilon_n<1\), which would only help.

| Terms | weights | \(\rho_n^{\lvert m\rvert-1}\) | splitting of the class | before the step | total |
|---|---|---|---|---|---|
| \(l=0\), \(\lvert m\rvert\ge2\) | \(\le0\) | \(\le-0.1\) | \(0\) | \(0\) | \(\le-0.1\) |
| \(l\ne0\), \(a\ge3\) | \(-0.2(a-2)\) | \(\le0.1\) | \(0.004a\) | \(0\) | \(\le-0.088\) |
| \(l\ne0\), \(a\le2\), left after 200 substeps | \(\le0.2\) | \(\le0.1\) | \(0.004\) | \(-1.2\) | \(\le-0.896\) |
| \(l\ne0\), \(a\le2\), bad class (mean value) | \(\le0.2\) | \(\le0.1\) | \(0.004\) | \(-2\) (probability) | \(\le-1.696\) |
| needed: \(\epsilon_{n+1}\) | | | | | \(-0.04\) |

In the fourth row Markov's inequality gives the probability \(C2^{(-1.696+0.04)m_n}\le2^{-m_n}\) for the event that the bound \(\frac14\epsilon_{n+1}\) fails.

**No accumulation.** Suppose that a term of size \(\tau\) (as an \(s\)-th power) is postponed at the levels \(n,\dots,n'-1\). Conditioning successively on \(\mathfrak F_{n'-1},\dots,\mathfrak F_n\), its mean size at level \(n'\) is at most \(\tau\prod_{i=n}^{n'-1}C2^{(0.304-2)m_i}\le\tau\,2^{-1.6m_{n'-1}}=\tau\,2^{-0.4m_{n'}}\). This is far below \(\epsilon_{n'}=2\cdot2^{-0.01m_{n'}}\).

**What remains in the torus.** A term which is removed at level \(n\) contributes to the \(k\)-th component at most a small multiple of \(I_k^{1/2}\beta_{n,k}\le I_k^{1/2}\beta_{0,k}\). This is the floor \(\beta_{0,k}^{-1}\) in \(V_k(l)\) of (b′). If \(\operatorname{supp}(l+\mathbf e_k)\) contains some \(j\ge k\), then \(V_k(l)\ge(I_k/I_j)^{1/2}\ge2^{-1/2}\), and the contribution is small relative to \(I_k^{1/2}\) itself. These are the two estimates in (39). For compositions one writes, with \(i\in\operatorname{supp}\mu\), \(j\in\operatorname{supp}\nu\),
\[ \frac{I_k^{1/2}}{I_j^{1/2}\beta_j}=\frac{I_k^{1/2}}{I_i^{1/2}\beta_i}\cdot\frac{I_i^{1/2}\beta_i}{I_j^{1/2}\beta_j}, \]
and the second factor is at most \(\sqrt2\max\{1,(I_i/I_j)^{1/2}\}\): for \(i\le j\) because \(\beta_i\le\beta_j\), for \(i>j\) by (44). So the floor is preserved.

**The start, for \(\Upsilon(y)=a\sqrt y\), without subadditivity of concave functions.** Let \(n_1\ge n_2\ge\dots\ge n_q\) be the modes of \(\gamma\), \(k\) one of them, \(e\) its energy. From \(n_1^2\le|e|+\sum_{i\ge2}n_i^2\) and \(n_i\le n_2\) one gets \(n_1\le\sqrt{|e|}+n_2+\frac12\sum_{i\ge3}n_i\) (square the right side). So
\[ \sum_{i\ge2}n_i\ \ge\ n_1-\sqrt{|e|}+\tfrac12\sum_{i\ge3}n_i . \]
In \(\mathsf E\) the weights contribute at most \(2\ell a(n_1-k)+2\ell\log\frac{n_1}k+\ell\sum_{i\ge3}(an_i+\log(1+n_i))\), because both \(\mathsf S_0(n_1)-\mathsf S_0(k)\) and \(\mathsf S_0(n_2)-\mathsf S_0(k)\) are at most \(\ell a(n_1-k)+\ell\log\frac{n_1}k\). The exponential part of \(\mathsf E\) is therefore at most
\[ -ra\Bigl(\sum_{i\ge2}n_i-k\Bigr)+2\ell a(n_1-k)+\ell a\sum_{i\ge3}n_i\ \le\ -(r-2\ell)a(n_1-k)-(\tfrac r2-\ell)a\sum_{i\ge3}n_i+ra\sqrt{|e|}\ \le\ ra|e| \]
for \(r\ge2\ell\). The factor \(e^{-\mathsf T|e|/4}\) with \(\mathsf T/4=ra+M\) absorbs it and leaves \(e^{-M|e|}\). The polynomial part, together with \(k^{-3}\prod n_i^{3/2}\), is at most
\[ \Bigl(\frac k{n_1}\Bigr)^{\frac M2-2\ell-3}\Bigl(\frac{n_1}{n_2}\Bigr)^{\frac M2}\prod_{i\ge3}n_i^{-\frac M2+\frac32}(1+n_i)^\ell,\qquad\Bigl(\frac{n_1}{n_2}\Bigr)^{\frac M2}\le(|e|+q)^{\frac M4}\le e^{\frac M4(|e|+q)} . \]
As \((1+n_i)^\ell\le2^\ell n_i^\ell\) and \(2^\ell e^{M/4}\le e^{M/2}\), this gives the estimate of Lemma 9 with the same \(r_0\), the same condition \(r\ge2\ell\) and the same exponents \(\frac M2-2\ell-3\) and \(\mathsf B-\frac32\).

The two derivations agree.

## 9. Quotations

All quotations in Sections 4 to 7 are exact and remain right for the final versions. The hypotheses hold where they are used.

| Quotation | Final version | Remark |
|---|---|---|
| [C] Section 5.1, (4.1), (4.6), Lemmas 4.1–4.5 | same numbers | Lemma 4.5 now assumes that a norm of \(G\) is finite; this is true in the iteration. (4.4) needs \(m_0\ge299\). |
| [C] Sections 4.6–4.9 | same numbers | (4.10), (4.16), (4.20) are replaced in B2 by (22), (25) and the version without \(1/j\); correct |
| [C] Appendix C: Theorem 2′, Lemmas C.1, C.2, (C.5), Sections C.1, C.4 | same numbers | the classes and \(g_n\) differ in B2; the text says where this matters |
| [C] Lemma 7.1, (6.3), (7.1) | same numbers | the final version assumes (i)–(v) only, which is what Theorem 7 needs |
| [C] Section 8, item 3 | same | right |
| [B] Lemma 2.2, Theorem 1, Corollaries 1, 2, Sections 6.1–6.3 and 7 | no change of a statement in the list of corrections | right |
| [B] Section 8 | item 7 changed by item 3 of the list of corrections | F9 |
| [B] Section 9 | sentence on the search changed by item 19 of the list of corrections | F8 |
| [B′] Lemma 2, Section 4, Proposition 4, Theorem B, Remark 2 | same numbers | right; the new remark on \(\eta\) gives F7 |

## 10. Numerical tests

These are attempts to break the statements, not parts of a proof. Only the first item uses interval arithmetic. The programs are in `checks/nls-rapid-decay-audit-b`.

* `n1`: the numerical constants and exponents of Sections 4 to 6 were confirmed.
* `n2`: (17), and the inequalities for \(\mathsf E\) in Lemma 4 (11 functions \(\mathsf h\), 3 values of \(\mathfrak r\), 2 of \(\mathsf b_0\)) and in Lemma 9 (7 concave \(\Upsilon\), 3 values of \(r\), 2 of \(M\)). In each case up to 20000 random monomials of degree 4 to 12, most of them nearly resonant: no violation.
* `n5`: (40), quartic term, random analytic potential plus a step function. The supremum over \(k\) is 36.0, 49.9, 56.9, 56.4 for \(N=12,24,48,72\).
* `n6`: flow with two modes. \((\mathcal N+P)\circ\Xi=\mathcal N+P'\) up to \(6\cdot10^{-10}\), symplectic up to \(3\cdot10^{-11}\); the action integrals before and after \(\Xi\) agree up to \(10^{-12}\). This tests all the signs.
* `n8`: quotients of the weights and (45), about 20000 random cases: no violation. Class counts by enumeration: at most 5 for \(a\le2\) and 34 for \(a=3\), below the bounds. The two claims of Section 7, item 2, on \(\theta=2\) and \(\theta>2\) were confirmed on explicit solutions of \(k^2+c^2=a^2+b^2\).

## 11. Literature

**Result of the search.** I found no earlier result with an explicit rate of decay for tori of full dimension of an equation with a time independent, non-constant multiplicative potential which provides the parameters. This agrees with statements of experts: L. Corsi, G. Gentile, M. Procesi, arXiv:2309.14276v1 (25 September 2023), p. 5, and J. Bernier, M. Procesi, arXiv:2610.26044v1 (19 October 2026), p. 3. It is a statement on a search, not a proof of priority. I used the arXiv interface (about 30 queries), Crossref, the lists of works citing Bourgain 1996, Pöschel 2002 and Bourgain 2005 in OpenAlex, and a web search.

**Read at the cited places**
* J. Bourgain, Geom. Funct. Anal. 6 (1996), 201–230 (scan, Göttingen): pp. 201–202, 211–212, 215, 229–230.
* J. Bourgain, Publ. Math. IHÉS S88 (1998), 11–21 (Numdam scan): pp. 19–20.
* D. Treschev, arXiv:2303.02992v2 (26 June 2023): (1.6), (2.9)–(2.12).
* Z. Tong, Y. Li, arXiv:2610.22072v4 (20 December 2026): Theorem 1.2, p. 4 (\(M>4\), almost every multiplier; the \(v_j\) are independent and uniform on \([-\frac{11}{10},\frac{11}{10}]\)).
* J. Rui, AIP Advances 13 (2023), 035235 (text of the publisher's page): equation (1), display (6), Theorem 1.1. In the text copy the exponents have lost their superscripts; I read the decay as super-exponential, as the paper calls it.
* H. Cong, X. Yuan, arXiv:1905.08398v1 (21 May 2019), introduction: wave equation with Dirichlet conditions, explicit rate \(e^{-2rn^\theta}\), \(0<\theta<1\), but with a Fourier multiplier.
* J. Geng, J. Differential Equations 252 (2012), 1–34 (copy on the author's page): Theorems 1, 2 and Remarks 1–4: constant potential, super-exponential decay.

**Abstract or introduction only**
* J. Wu, J. Geng, Discrete Contin. Dyn. Syst. 31 (2011), 997–1015: potential \(x^2\) on the line, parameters from a Hermite multiplier.
* With a Fourier multiplier or a convolution potential: H. Cong, arXiv:2103.14777v1 (27 March 2021); L. Biasco, J. E. Massetti, M. Procesi, arXiv:1903.07576v2 (8 January 2020) and arXiv:2106.00499v3 (9 December 2022); Y. Wu, arXiv:2512.16283v1 (18 December 2025); H. Cong, S. Li, X. Wu, arXiv:2505.06526v2 (22 August 2026).
* White noise potential, tori of finite dimension: Y. Dong, W. Jian, X. Yuan, arXiv:2609.22808v1 (19 September 2026) and arXiv:2611.26634v1 (12 October 2026).
* J. Pöschel, Ergodic Theory Dynam. Systems 22 (2002), 1537–1549: smoothing nonlinearity, "almost all" potentials, no rate in the abstract. The paper is not openly available.

**Not accessible:** S. Li, P. Wang, X. Wu, SSRN 5554672 (2025), on the wave equation; only the title is known to me. I cannot exclude that it treats a multiplicative potential.

## 12. Limits of this audit

* I read Sections 1 to 3 as context. The proofs of Proposition 1, Theorem 2 and Lemma 2 are not covered by my verdicts.
* Of [B], [B′] and [C] I checked the quoted places. I derived again Lemmas 4.7 and C.2 of [C] and the estimates of Section C.2 which Theorem 8 uses. I did not audit these texts as a whole.
