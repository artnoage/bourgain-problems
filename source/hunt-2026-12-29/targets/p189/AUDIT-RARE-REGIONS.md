*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the note. No human has checked it. The report is about the first version of `RESULT-RARE-REGIONS.md`; the corrections F1 to F9 are made in the present version, so the line numbers belong to the older file. The programs are in `checks/rare-audit`. sha256 of the original report: e074a194af7e2b793ac246564bf9c50706b24909cbf667d4c652e66f4a7a8768.*

# Audit of "Rare regions as barriers"

Object: the first version of `RESULT-RARE-REGIONS.md`, 430 lines, sha256 `5a82d7c08ed59d755f14499e630bf09f064fdfb81fbc2cb0d4c4c029fe6cac83` (checked). Part: the whole note, line by line. Line numbers below refer to this file. The notes [G], [M], [O] were used only to check the comparisons with them. I did not look at the reports of other readers.

## 1. Verdict

**The part as a whole: VALID WITH MINOR FIXES.** The lemmas, the theorem, the corollaries and their proofs (Sections 0 to 4) are correct as they stand. I found no gap, no wrong constant, no constant that is used before it is chosen, and no hidden dependence. All fixes concern explanatory text: the description of earlier work, one remark in 5.1, one missing reference, and three loosely worded sentences. No proof has to be changed.

| Item | Verdict |
|---|---|
| (1.1), (1.2), conservation of \(\nu\) | VALID |
| (N1), (N2) | VALID |
| Lemma 1, with Claims 1, 2, 3 and (1.4)–(1.9) | VALID |
| Lemma 2 (barrier count, \(C_V\)) | VALID |
| Lemma 3, (2.5), (2.6) | VALID |
| Theorem 1(a) | VALID |
| Theorem 1(b) | VALID |
| Lemma 4 | VALID |
| Corollary 1 (both inequalities) | VALID |
| Corollary 2 | VALID |
| The sentence after Corollary 2 (line 61), a summary in words | VALID WITH MINOR FIXES (F8) |
| Elementary bound (4.4) | VALID |
| Corollary 3: (0.8), (a), (b) | VALID |
| Section 5.1, scope, and remark (i) (coefficients that depend on the site); cosmetic: F7 | VALID |
| Remark (ii) in 5.1 (unbounded support) | VALID WITH MINOR FIXES (F2) |
| Sections 5.2 and 5.3 (what was known, credits) | VALID WITH MINOR FIXES (F1, F3, F4; optional or cosmetic: F5, F6, F9) |

## 2. Findings

None of them affects a lemma, the theorem, a corollary or a proof. F1 to F4 and F8 should be fixed; F5, F6, F7 and F9 are optional or cosmetic.

**F1 (line 400; minor, needed for fairness).** The description of the results for finite times is not exact.

- For Wang–Zhang, [CSZ] and [CSW] it is not said that the results hold only with a certain probability; this is said only for [MSWZ]. The note stresses that its own theorem holds for almost every \(V\), so the reader must know this. In [CSZ, Theorem 1.2] the probability is at least \(1-\epsilon^{\alpha/2}\) with a fixed \(\alpha<\frac1{100}\). In Wang–Zhang it is \(1-\exp\bigl(-\frac{j_0}Ne^{-2N\epsilon^{1/(CA)}}\bigr)\), which is close to 1 only if the radius \(j_0\) is large compared with \(N\). In [CSW, Theorem 1.1] \(V\) is outside a set of small measure.
- In both \(\ell^2\) theorems the datum (and with it the ball) is fixed first. So "for all data in \(\ell^2\)" should be "for each datum in \(\ell^2\)". Only [MSWZ] is uniform in the data; there the note is right.
- \(\delta\) is a bound for \(\sum|u_x(0)|^2\) outside the ball, and the time of Wang and Zhang is \((\delta/C)\epsilon^{-A}\).
- Wang–Zhang is quoted from [CSZ], but it is openly available (arXiv:0805.3520v1), and [G] cites it directly.

*Corrected text:* "The norm outside a ball \(|x|\le j_0\) was controlled, for each datum in \(\ell^2\), by Wang and Zhang up to the time \((\delta/C)\epsilon^{-A}\), with a probability that is close to 1 if \(j_0\) is large [WZ, Theorem 1.1], and by Cong, Shi and Zhang up to \(\delta\exp\bigl(|\ln\epsilon|^2/(200\ln|\ln\epsilon|)\bigr)\), with a shell of the width \(\bigl(\ln\epsilon/(200\ln|\ln\epsilon|)\bigr)^2\) and with probability at least \(1-\epsilon^{\alpha/2}\), where \(\alpha<\frac1{100}\) is fixed [CSZ, Theorem 1.2]. Here \(\delta\) is a bound for \(\sum_{|x|>j_0}|u_x(0)|^2\). The second moment was controlled, for \(V\) outside a set of small probability, by Cong, Shi and Wu, in every dimension, …" (the rest as it is). *Reference:* "[WZ] W.-M. Wang, Z. Zhang, *Long time Anderson localization for nonlinear random Schrödinger equation*, arXiv:0805.3520v1 (22 May 2008); J. Stat. Phys. 134 (2009) 953–968. Theorem 1.1."

**F2 (line 396, remark (ii); minor).** In Theorem 1 the points \(a,b\) are fixed before \(V\), and both the exceptional null set and \(C_V\) depend on them. In the remark \(a,b\) are chosen after \(u\), and \(u\) may depend on \(V\). So the remark does not follow literally. The repair is complete if one uses countably many pairs. *Corrected text:* "(ii) Let the support be unbounded, and fix countably many pairs \((a_j,b_j)\) of points of the support with \(b_j-a_j\to\infty\). For almost every \(V\) Theorem 1 holds for all these pairs, with a number \(C_V\) for each pair. For given \(n,p,\varepsilon,\lambda,u\) one can choose \(j\) such that \(Y\le\frac12\). So Theorem 1 can then be used for every hopping and every datum; …"

**F3 (line 408, "Rare regions"; minor, missing credit).** The closest rigorous precedent that I found for "rare stretches as bottlenecks, without a restriction on the time, with an interaction at every site" is not cited here, nor in [G], [M], [O]: W. De Roeck, L. Giacomin, F. Huveneers, O. Prośniak, *Absence of normal heat conduction in strongly disordered interacting quantum chains*, arXiv:2408.04338v2 (18 July 2025). The authors describe their method in the same words (Section 1.3: localization "in certain rare regions of the chain", from which the result follows "from the presence of these regions"). The model (quantum spins, independent uniform fields) and the statement are different, so the novelty of Theorem 1 is not touched. *Suggested text, after the sentence on [DHO]:* "For quantum spin chains with independent uniform fields and general local terms of a small strength \(\gamma\) De Roeck, Giacomin, Huveneers and Prośniak [DGHP, Theorem 2] prove that the long-time average of the heat current through a chain of length \(L\) between two heat baths is at most \(CL^{-c\log(1/\gamma)}\) with some \(C,c>0\), with a probability that tends to 1 for \(L\to\infty\). They, too, use rare regions: segments of a length of the order \(\log L\) that are free of resonances [DGHP, Sections 1.3 and 3]."

**F4 (line 408; minor, fairness to Basko).** The size \(\exp([C\ln t]^{1/3})\) is quoted correctly, but Basko restricts it himself: the macroscopic equations "lose their applicability as the packet spreads" (end of Section 3), and "strictly speaking, the spreading of a wave packet cannot be described by macroscopic equations"; he expects only the form of the law to persist, with "strong sample-dependent fluctuations" (Appendix B). *Suggested text:* "For a wave packet his equations give the size \(\exp([C\ln t]^{1/3})\); he adds that strictly speaking they are no longer valid when the packet spreads, and that only the form of this law should persist [Bas, end of Section 3 and Appendix B]."

**F5 (line 404; optional).** For systems with infinitely many degrees of freedom and finitely many different frequencies there is also D. Bambusi, A. Giorgilli, *Exponential stability of states close to resonance in infinite-dimensional Hamiltonian systems*, J. Stat. Phys. 71 (1993) 569–606. I could read only the abstract.

**F6 (line 398; optional).** The nearest bound for all times is in another model: De Roeck, Huveneers and Prośniak (arXiv:2308.11243v2, Theorem 2) show, in equilibrium and in mean square, that the energy that passes through one bond up to time \(t\) is at most a random constant times \(1+\lambda^nt\), for every \(n\). This is discussed in [M, 7.3], to which the note refers. As the form "constant plus small speed times \(t\)" is the same, one sentence here would help. Also, [DH] appeared in Comm. Pure Appl. Math. 68 (2015) 1532–1568 and [BEGG] in PRX Quantum 4 (2023) 020349.

**F7 (line 389; cosmetic).** "\(1/\theta_n\) grows like \(n^{2\gamma n}\)" is only an upper bound under (0.7), up to a factor \(C^n\), and "the longest useful length" means: for this proof. Write "can grow like" and "the longest length that is useful in this proof".

**F8 (line 61; minor, a sentence that is too strong).** The sentence after Corollary 2 says that after the time \(\Delta|t|=1/\omega(\eta)\) the packet grows at most with the speed \(\omega(\eta)\Delta\). This does not follow from the displayed inequality: the term \((\Delta|t|)^\kappa\) is the larger one until \(\Delta|t|=\omega(\eta)^{-1/(1-\kappa)}\). (The proof gives the sentence for \(\gamma=0\), and for \(\gamma>0\) after the time \(\exp(\eta^{-c'})\) with any \(c'>c\) below the limit.) Write "and afterwards at most with the speed \(2\,\omega(\eta)^{1-\kappa}\Delta\)". The displayed inequality is correct.

**F9 (line 408; cosmetic).** "the norm of \(u\) in the stretch is assumed to be small compared with \(\Delta\)" should be "\(|\varepsilon|\) and \(|\lambda|\) times the \(p\)-th power of the norm of \(u\) in the stretch are assumed to be small compared with \(\Delta\)".

## 3. What was checked

I re-derived every displayed formula by hand.

### (a) Section 1

*1.1.* The signs are right: \(\partial_tu_x=-i\partial_{\bar u_x}H\) gives (0.1), \(\frac d{dt}F=\{F,H\}\), and (1.1) holds as stated. (1.2) is proved for solutions that are only in \(C(\mathbb R;\ell^2)\): the term at the left end is at most \(|\varepsilon|\sum_x|u_x(t)|^2\), which is bounded on bounded time intervals, and it tends to 0 for every \(t\), so dominated convergence applies. The existence statement is correct for unbounded \(V\), because \(\delta_x\) is in the domain of the operator.

*1.2.* (N1) and (N2) are correct. The assumption that all monomials have degree \(\ge2\) is used in both, and brackets preserve it.

*Frequencies.* \(|f_k|\ge\frac\Delta2\) uses only \(|k|_1\le2s\le2n\), \(\sum_xk_x=0\), and sites in \(J_n\).

- Repeated sites do no harm: \((\bar u_yu_{y+1})^m\) has \(f_k\approx-m\Delta\).
- The term of degree \(2p+2\) has \(k=0\). It changes only the degree, so \(p\) enters only through (N1).
- The bound is attained for \(n=1\) (deviations \(\Delta/4\) inwards).

*Terms with zero transport.* Monomials with charge 0 are put into \(Z_s\), and their frequency is never used. They commute with \(N\), so they do no harm in (1.8). This is the reason why no small denominators occur, and it is correct.

*Locality.* I checked the induction, also for \(Z_1\), whose monomials are not restricted to \(J_1\): only brackets with some \(\Gamma_j\) occur, and \(j+1\le s\) in the innermost bracket.

*Claim 2 and (1.8).* Correct, including the re-ordering of the double sum in (ii). A different derivation is in Section 4.

*\(V\) outside the stretch.* \(U\) depends only on \(J_n\), and all neighbours of \(J_n\) lie in \(I_n(y)\), so \(\{U,H\}=\{U,H_0+P\}\). \(V\) at the two end sites, which (1.3) does not control, occurs in no \(f_k\) and drops out of \(\{U,H_0\}\). So unbounded \(V\) is harmless.

*Constants.* \(2p(n+1)+2\le6pn\); \(48e=130.5\le\frac{5000}{32}=156.25\); \(\sum_j\frac1{j^2(s-j)^2}\le\frac{2\pi^2}3\frac1{s^2}<\frac7{s^2}\); \(\frac4{32}+\frac7{16}\le1\); \(\frac1{32}(1+\frac7{16})\le\frac1{16}\); \(\frac1{16}\frac{\pi^2}6\le\frac18\). In every bracket that is estimated the sum of the orders is at most \(n+1\). Lemma 1 itself needs only \(Y\le1\); \(Y\le\frac12\) is used in Section 3 to absorb the terms with \(U\).

*Local norm.* (1.5) is proportional to \(m_y(u)\) by (N2). This is what makes the sum over infinitely many barriers finite. \(\rho\) enters only the estimates, not \(U\) and \(\mathcal R\).

*Differentiability.* \(U\) is a polynomial in finitely many components, each of which is differentiable.

### (b) Section 2

- *Independence.* The event for \(y\) depends on \(V\) in \(J_n(y)\subset I_n(y)\), and these sets are disjoint for \(y\in(2n+2)\mathbb Z\).
- *(2.3).* The number of places is \(\lceil x/(2n+2)\rceil\) or \(\lfloor|x|/(2n+2)\rfloor\), so the error 1 is at most \(\frac1{20}\) of the main term. Deviations \(\frac17\) and \(\frac3{19}\) give \(e^{-\mathsf m/147}\) and \(e^{-9\mathsf m/722}\), both at most \(e^{-\theta|x|/160}\). The sum over \(x\) gives a constant of at most 641, and 2400 is claimed.
- *One constant for all \(n\).* The union bound gives \(\theta_n^2/(2400^2n^3)\), which is summable without any information on the decay of \(\theta_n\). I get \(\mathbb P(C_V\neq0)\le8.2\cdot10^{-10}\), \(\mathbb P(C_V>y)\le1/(24.5\,y^2)\) and \(\mathbb E\,C_V\le1.3\cdot10^{-5}\).
- *Order of the choices.* \(C_V\) is built from \(\mathsf T^0\), that is, from \(V,a,b\) and the distribution only. It is fixed before \(n,p,\varepsilon,\lambda,d_0,t,u\). \(A_n\) is explicit.

### (c) Section 3

- *Lemma 3.* A barrier \(y\ge0\) that is not admissible satisfies \(0\le y<z\), and one with \(y<0\) satisfies \(-z\le y<0\), with \(z=\lceil d_0\rceil+n\). The count is right for every real \(d_0\ge0\). (2.5) and (2.6) hold also for a barrier at \(y=0\), whose interval contains points on both sides of the origin: there \(\mathsf T\le1\).
- *(0.3).* Every interval \(I_n(y)\) of an admissible barrier is one of the intervals in (0.3), so \(m_y(u(t'))\le\rho^2\) for all \(t'\in[0,t]\). The cases \(\lambda=0\) and \(s=0\) are treated correctly.
- *(3.3), (3.4).* The identity and the use of (2.6) are right. Each site is counted at most once, because the intervals are disjoint.
- *Part (a).* \(\delta_k\le e\,q\,w_j^{(q-1)/q}\) holds for all real \(q\ge1\), because \(\min\{j+q,N\}\ge q\). The maximum \(G\) is attained, because \(W_N\) is bounded and \(u\in C(\mathbb R;\ell^2)\). The division by \(G^{q-1}\) is allowed, as \(G\ge q\). The final constants are right: \(\frac{5e}4<7\) and \(1800+1+2\le2000\).
- *Part (b).* \(|\delta_k'|\le(e-1)vF'\) and \(-1+\frac12+\frac{e-1}{16}<0\) are right; \(\frac{1+e/16}{1-e/16}=1.41\le\frac32\); \(\frac{5e}2=6.8<7\).
- *Cross-check.* Take (0.6) with \(X=\frac\varrho3\), \(L=\frac\varrho{2A_n}\), multiply by \(q\varrho^{q-1}\) and integrate over \(\varrho>0\). This gives \(X_q(t)\le\frac32d_0+C_V+A_n+v_nt+3^{1/q}\bigl(3X_q(0)+2qA_n\bigr)\). So part (b) implies part (a) with other constants, without the argument in 3.2.

### (d) Section 4 and the statements in Section 0

- *Lemma 4.* Correct. The maximal dyadic intervals exist because \(|Q|\le1\). Almost every point has the exponent 1, and an atom together with a different point of exponent 1 gives \(\gamma=\frac12\). The examples (uniform on \([0,1]\) with 0 and 1; Cantor distribution) are right.
- *Corollary 1.* With \(n=\lfloor(\beta/\eta)^\alpha\rfloor\) one gets \(2v_n\le\Delta e^{-(n+1)}\), and the condition \(5000pn\eta\le\frac12\) is satisfied. The constants depend only on \(p,\gamma,c_0\).
- *Corollary 2.* The order of the choices is right (\(c'\), then \(n_1\), then \(\eta_*\)); \(\frac{2\gamma c'}{1-c'}<\kappa\) is equivalent to \(c'<\frac\kappa{2\gamma+\kappa}\). All \(t\) are covered, also \(\Delta t<1\) (then \(n=1\)) and \(\Delta t>\tau_0\).
- *(4.4).* Correct for all \(V\) and all solutions with \(X_2(0)<\infty\).
- *Corollary 3.* \(\varrho_\sigma(t)<\infty\) by compactness of \(\{u(t'):0\le t'\le t\}\), and \(s\le\sigma\) for \(d_0=\varrho_\sigma(t)+1\). It is essential, and true, that \(C_V\) does not depend on \(d_0\). In (a) the times \(t_k\) tend to infinity because \(\varrho_\sigma\) is bounded on bounded time intervals. (b) and its last assertion follow.
- *The text of Section 0.* The comparison with [M] and [O] agrees with these notes. I found nothing stronger than what is proved, except F8.

### (e) Section 5, literature

*Is a theorem already known?* In part, for bounded times. For \(p=1\), \(V\) uniform on \([0,1]\), and times up to \(\exp\bigl(c|\ln\epsilon|^2/\ln|\ln\epsilon|\bigr)\), [CSZ] and [MSWZ] give better bounds, with a probability close to 1, because these contain no large additive constant. The note says so. For longer times, for all times, and for other distributions (in particular singular ones) I found no earlier version of Theorem 1 or of a corollary. I searched for all-time and exponentially long bounds, for Bernoulli and singular distributions, and for rare regions in nonlinear chains. This is not a proof of novelty, but the sentence "New, as far as I could find" is fair. What is new is the choice of the barriers: rare, explicit, and without small denominators. The scheme of Lemma 1 and the distance that counts barriers are credited correctly.

*Is the credit fair?* Yes, after F1, F3 and F4. These quotations were checked at the place and are correct: [ADHH] Theorems 3.1, 3.2; [Bas] Sections 3, 4.3, 4.4, 9.1 and Appendix B (see F4); [BGG] Sections 1, 2, 6 (the proof is in Section 11); [GS] Section 2.1 ("without proof"); [Huv] Section 4.1; [DH] Theorem 1; [DGHH] Sections 1, 4; [DHO] Section 1.2 and Theorem 1; [CSZ] Theorem 1.2 and [CSW] Theorem 1.1 (see F1); [MSWZ] Theorem 1.1; the abstracts of [BEGG] and [Bal]; the withdrawal of arXiv:2008.10171. The exponents \(\frac1{100}\) and \(\frac1{3000}\) in the comparison are right. The bibliographic data agree with Crossref.

*Is a sentence too strong?* Only those in F2 and F8. The list "Not settled" in 5.1 is correct: the note does not claim boundedness, \(o(t)\), a small speed at fixed hopping, a lower bound for the maximum, or anything in dimension \(\ge2\).

### (f) Attempts to break Theorem 1

- *\(\varepsilon=0\).* Then \(U=\mathcal R=0\) and all \(|u_x|\) are constant. Consistent.
- *\(\lambda=0\).* Then \(s=0\), and the theorem is weaker than dynamical localization of the linear operator. No contradiction. The order \(n+1\) in Lemma 1 is optimal: if \(V_{y-n}\), which (1.3) leaves free, is in resonance with a level of the right half, then almost the whole norm (more than 99.8 %) crosses the barrier in the time \(\pi/g\) with \(g\approx c_n|\varepsilon|^{n+1}/\Delta^n\), where \(c_n=2.0,\,1.5,\,1.4,\,1.3,\,1.2\) for \(n=1,\dots,5\) (computed on the sites of \(I_n(y)\) for \(\varepsilon=0.02\Delta\)). As \(U\) is small, (1.5) with a higher power of \(Y\) in the bound for \(\mathcal R\) would be false.
- *Bernoulli \(V\) with one very rare value (probability \(q\)).* A linear packet can move freely over distances of the order \(1/q\), but \(A_1\ge8000/q\).
- *\(p\) large.* The gradient of \(|u|^{2p+2}/(p+1)\) has a norm that does not grow with \(p\); only the degree in (N1) grows, linearly. This is the factor \(p\) in \(Y\).
- *A single site inside a barrier.* (1.5) allows it, because it is proportional to the local norm. Tested numerically for \(u(0)=\delta_y\) and \(\delta_{y+1}\).
- *Very long tail.* If \(X_q(0)=\infty\), only (b) applies. Its proof uses only \(u(0)\in\ell^2\).
- *Large norm inside \(|x|<d_0\), barrier at the origin, barriers that meet the ball.* Covered by admissibility and by Lemma 3.

## 4. Second derivation of the critical step (Lemma 1)

*Identity.* Let \(\Gamma(\mu)=\sum_{j=1}^n\mu^j\Gamma_j\), and let \(E(\mu)=\sum_s\mu^sE_s\) be the formal solution of \(\frac d{d\mu}E(\mu)F=\{E(\mu)F,\Gamma'(\mu)\}\), \(E(0)=\mathrm{Id}\). Comparing coefficients gives the \(E_s\) of the note. By the Jacobi identity \(E(\mu)\{F,G\}\) and \(\{E(\mu)F,E(\mu)G\}\) solve the same linear equation with the same initial value, so they are equal. Now choose \(\Gamma_s,Z_s\), \(s\le n\), such that with \(Z(\mu)=\sum_{s=1}^n\mu^sZ_s\)

\[ E(\mu)\bigl(H_0+Z(\mu)\bigr)=H_0+\mu P+O(\mu^{n+1}),\qquad\{N,Z_s\}=0 . \]

The coefficient of \(\mu^s\) is \(\{H_0,\Gamma_s\}+Z_s=\Psi_s\), where \(\Psi_s\) contains only \(\Gamma_j,Z_j\) with \(j<s\). It is solved by putting the monomials with charge 0 into \(Z_s\) and dividing the others by \(if_k\). (If one inserts the equations of lower order, \(\Psi_s\) takes the form (1.6).) As \(\{N,H_0\}=\{N,Z_s\}=0\),

\[ \{E(\mu)N,H_0+\mu P\}=E(\mu)\{N,H_0+Z(\mu)\}+O(\mu^{n+1})=O(\mu^{n+1}) . \]

Replace \(E(\mu)N\) by \(\sum_{m\le n}\mu^mE_mN\). The bracket with \(H_0+\mu P\) is then a polynomial of degree \(n+1\) in \(\mu\) that is \(O(\mu^{n+1})\), so it is equal to \(\mu^{n+1}\{E_nN,P\}\). For \(\mu=1\) this is (1.8).

*Locality and frequencies.* Up to factors \(1/(if_k)\), every monomial of \(\Psi_s\) with charge \(\ne0\) comes from a nested bracket of \(s\) monomials of \(P\). At least one of them is \(\varepsilon\bar u_yu_{y+1}\) or its conjugate, because charges add. Brackets without a common site vanish. So the sites of the \(s\) factors form an interval that contains the bond \((y,y+1)\) and at most \(s\) bonds, and it lies in \(J_s\). Each factor changes \(k\) by a difference of two unit vectors or by 0, so \(|k|_1\le2s\) and \(\sum k_x=0\). Hence \(|f_k-\Delta\chi|\le2n\cdot\frac\Delta{4n}\) and \(|f_k|\ge\frac\Delta2\).

*Estimates, with generating functions instead of the weights \(1/s^2\).* Let \(\mathsf b=6epn\) and \(G=2\mathsf b\mathsf g/\Delta\le\frac Y{32}\). Put \(a_s=\frac{2\mathsf b}\Delta\|\Psi_s\|\), so \(\mathsf b\|\Gamma_s\|\le a_s\). By (N1), \(\|E_sF\|\le e_s\|F\|\) with \(\sum_se_sw^s=\exp\bigl(\sum_ja_jw^j\bigr)\), and

\[ a_1\le G,\qquad a_s\le\tfrac{s-1}s\,G\,a_{s-1}+\sum_{i=1}^{s-1}\tfrac is\,e_{s-i}\,a_i . \]

So \(a_s\le\mathsf A_sG^s\), where \(\mathsf A(w)=\sum\mathsf A_sw^s\) satisfies \((2-e^{\mathsf A}-w)\,\mathsf A'=1\), \(\mathsf A(0)=0\), that is, \(w=2-\frac12e^{\mathsf A}-\frac32e^{-\mathsf A}\). This function of \(\mathsf A\) increases up to \(w_*=2-\sqrt3\), where \(e^{\mathsf A}=\sqrt3\). As all coefficients are \(\ge0\), \(e_s\le\sqrt3\,(G/w_*)^s\) with \(1/w_*=2+\sqrt3<3.74\). This gives

\[ \|U_m\|\le2\sqrt3\,(3.74\,G)^m,\qquad\|\mathcal R\|\le\mathsf b\mathsf g\,\|U_n\|\le\tfrac12\Delta\,(3.74\,G)^{n+1}\le\tfrac12\Delta\,(0.12\,Y)^{n+1}, \]

\[ |U(u)|\le\tfrac12\sum_{m\ge1}\|U_m\|\,m_y(u)\le\bigl(e^{\mathsf A(G)}-1\bigr)m_y(u)\le1.03\,G\,m_y(u)\le0.04\,Y\,m_y(u) . \]

By (N2) also \(|\mathcal R(u)|\le\frac14\Delta(0.12\,Y)^{n+1}m_y(u)\). So (1.5) holds with room to spare, and Lemma 1 is confirmed by a different computation.

## 5. Numerical evidence (not a proof)

All programs are my own; they are in `checks/rare-audit/`, with the output in `all.log`.

- `lemma1.py`, exact rational arithmetic, for \((n,p)=(1,1..4),(2,1..3),(3,1..2)\) and four kinds of \(V\) in the stretch, with very large random \(V\) at the end sites. Orders, reality, sites in \(J_s\), \(|f_k|\ge\frac\Delta2\), (1.8) and \(\{N,H_0+P\}=2\varepsilon\,\mathrm{Im}(\bar u_yu_{y+1})\) hold exactly.
- `dynamics.py`, (1.4) along solutions for \(n,p\in\{1,2,3\}\): the defect is below \(3\cdot10^{-12}\). When \(\varepsilon,\lambda\) are halved, \(\max|\mathcal R|\) falls by about \(2^{n+1}\) or more, also for a single site inside the barrier.
- `norms.py`, for \((n,p)=(1..5,1),(1..4,2),(1..3,3),(1..2,5)\): the ratios to the bounds in Claim 3 are at most 0.70 for \(\Psi_s\) and 0.0032 for \(U_m\). The effective constant in place of 5000 is about 0.1 to 1.5.
- `n1_random.py`: (N1) and (N2) for 300 random pairs of polynomials; the ratios are at most 0.36 and 1.
- `majorant.py`: the recursion of Claim 3 with equality signs, and the closed form in Section 4.
- `section23.py`: (2.5), (2.6) and the count in Lemma 3 by brute force (300 samples of \(V\), 182 of them with a barrier at 0, seven values of \(d_0\)): no violation. (2.3) for Bernoulli \(V\): no violation. (3.3) and the monotonicity of \(\widetilde S\) along a solution: confirmed.
- `sharp.py`: the optimal order \(n+1\) for \(\lambda=0\), see 3(f).

The computer check that the note mentions after Lemma 1 (line 217) is not used in the proof. I did not repeat it; `lemma1.py` covers some of the same cases independently.

## 6. Sources

Read at the places cited: the arXiv versions of all papers in the list of references that have one; [BGG] on the web page of one of its authors; [CSW] on the page of the journal; arXiv:0805.3520v1, arXiv:2308.11243v2 (Theorems 1, 2) and arXiv:2408.04338v2 (Theorems 1, 2, Sections 1.3, 2, 3 and 18.3).

Not fully accessible: Project Euclid is closed for this machine (bot check, not circumvented), so I read the introduction and Theorem 3.1 of [B06] only in the text that a search tool delivered; it agrees with the note. Of Bambusi–Giorgilli (F5) I read only the abstract. Nothing in the verdicts on Sections 0 to 4 depends on these sources.
