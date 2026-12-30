*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is the first version of `RESULT-KLEIN-GORDON.md` (Sections 0 and 4 to 8). The findings are corrected in the published version. sha256 of the original report: ccebea8497bb25e838a9b88073fa36e85ccbc39f6705e5f81b141e45f078bae7.*

# Audit B of `RESULT-KLEIN-GORDON.md`: Sections 4 to 7, 0 and 8

**Object.** `RESULT-KLEIN-GORDON.md` in its first version, 74084 bytes, sha256 `ea7c35d1af544c450ccb321cc9f1cbc9335b3149b176b88c8e8de8ca7ba5f8cd` (checked). Audit of 30 December 2026.

**Taken as given.** Lemmas 1 and 3 and Proposition 1 (the other auditor checks them). I checked that they are used with the right hypotheses and constants. All verdicts below depend on them. I did not open the reports of other readers.

**Labels.** [DGHH], [M] and so on are the labels in the list of references of the note. [BFG] is explained in finding 2. The letters (a) to (h) number the groups of questions that were examined.

## 1. Verdicts

| Item | Verdict |
|---|---|
| Lemma 4 (the energy current at a good point) | VALID |
| (4.10) (size of the constants) | VALID |
| Section 5, (5.1) to (5.6) | VALID |
| Lemma 5 | VALID |
| Lemma 6 | VALID |
| Theorem 1 | VALID |
| Theorem 2 | VALID |
| Corollary | VALID |
| Sections 0 and 8 | VALID WITH MINOR FIXES |
| **My part as a whole** | **VALID WITH MINOR FIXES** |

- I went through Sections 4 to 7 line by line three times, the last two times after the first draft of this report, and recomputed every constant. I found no error and no gap. No proof has to be changed.
- The fixes are in Sections 0 and 8. One statement on the literature in 8.2 is out of date (finding 1), and a classical theorem on small data is not named there (finding 2). In three other places a recent result or a hypothesis is missing, or a claim of novelty reads too broad (findings 3 to 5). The rest is wording. Findings 7 and 8 concern the wording in Section 6; the statements there are correct as they stand.
- I found no earlier result that contains Theorem 1 or Theorem 2 in any case, except trivial or special ones (Section 6 below).

## 2. Findings

### To be corrected before the note is circulated

**1. Section 8.2, "for random \(V\) and harmonic coupling I found no complete proof" (quasi-periodic solutions).**
*What is wrong.* This is no longer up to date. J. Geng, Y. Sun and W.-M. Wang, *Quasi-periodic solutions to nonlinear random wave equations at fixed potential realizations*, Math. Z. 313 (2026) 13, published 7 May 2026, [doi:10.1007/s00209-026-04031-6](https://doi.org/10.1007/s00209-026-04031-6), treat \(u_{tt}-(\varepsilon\Delta-V)u+\delta|u|^{2p}u=0\) on \(\mathbb Z^d\), \(0<\varepsilon,\delta\ll1\), with a random potential. From the abstract: "We fix the random potential V in a good set, then we use the small amplitudes as parameters to construct quasi-periodic solutions".
*How serious.* Minor. It does not touch any theorem: for such solutions \(M(t)\) does not tend to 0, which agrees with Theorem 1. The full text is closed and I found no open copy, so I know only the abstract.
*Corrected text.* "Quasi-periodic localized solutions are known for a quasi-periodic potential [SW]. For random \(V\) in a good set and small \(\varepsilon,\delta\), Geng, Sun and Wang construct quasi-periodic solutions of \(u_{tt}-(\varepsilon\Delta-V)u+\delta|u|^{2p}u=0\) on \(\mathbb Z^d\), with the small amplitudes as parameters (Math. Z. 313 (2026) 13; I could read only the abstract). Before that I found only the remark in [SW, Section 1.1] that results similar to those for the DNLS 'could be proven', and a statement with a very short derivation in a survey of Yuan [Yua, Corollary 1]."

**2. Section 8.2: the theorems for small data and long finite times in lattices of oscillators are missing.**
*What is wrong.* The note says only: "Most other rigorous results are about lattices without harmonic coupling, or about transport at positive temperature; see [DHP, Section 1] for a survey." Two theorems on single small solutions of such lattices are not named, and [DHP] does not cite them either.
- G. Benettin, J. Fröhlich, A. Giorgilli, *A Nekhoroshev-type theorem for Hamiltonian systems with infinitely many degrees of freedom*, Comm. Math. Phys. 119 (1988) 95–108, [doi:10.1007/BF01218262](https://doi.org/10.1007/BF01218262) ([BFG]). Oscillators on \(\mathbb Z^d\) with independent Gaussian frequencies, no harmonic coupling, and a cubic coupling of pairs that decays quickly with the distance. For data of size \(\epsilon\) that decay like \((1+|x|)^{-d-1}\), and outside of a set of frequencies of small probability, every action changes by at most a constant times \(\epsilon^3\) during times of order \(\exp(c(\log\epsilon^{-1})^2/\log\log\epsilon^{-1})\) (Theorem in Section 1; Section 5). Section 2 shows that there are no resonant terms, because of the parity in \(p\) (taken there from Diana, Galgani, Giorgilli and Scotti, 1975). In Section 4 the order of the approximate integrals grows when \(\epsilon\to0\).
- H. Cong, Y. Shi, Z. Zhang, *Localization for random coupled harmonic oscillators on \(\mathbb Z^d\)*, [arXiv:2303.01077v1](https://arxiv.org/abs/2303.01077v1) (2 March 2023), Lett. Math. Phys. 116 (2026) 26, Theorem 1.2. No harmonic coupling, an on-site term \(\frac12|q_j|^4\) in complex coordinates (so it depends only on the action), and short-range terms of degree six; every potential with values in \([0,1]\), most small data, the same kind of time.

*How serious.* Minor for the mathematics: the times are finite and there is no harmonic coupling, so 8.3 stays true. As a credit it should not be missing. [BFG] is the first theorem of this kind (Cong, Shi and Zhang say so in their Section 1), [DGHH, Section 1] names it among the results that "hold only for long transient times", and it already has two ideas for which 8.2 names only later papers: the parity argument, and an order that grows when the data become smaller. The companion note gives this credit [G, Section 9.3], and 8.2 refers to that section "for other sources". But [BFG] is about lattices of oscillators, the subject of the present note and not of [G].
*Text to add, after the sentence quoted above.* "For small data and long finite times there are theorems for oscillators without harmonic coupling. For independent Gaussian frequencies Benettin, Fröhlich and Giorgilli prove that the energies of the single oscillators change very little for times that are longer than every power of the inverse of the size of the data [BFG]; the order of their approximate integrals grows when the data become smaller, and the resonant terms vanish by the parity in \(p\). Cong, Shi and Zhang prove a similar theorem for every potential with values in \([0,1]\) and most small data, with an on-site term that depends only on the action and short-range terms of degree six (arXiv:2303.01077, Theorem 1.2)."
*Remark.* The list of references in [G] says that [BFG] is not open on the page of the journal. The full text can be read at Project Euclid.

### Small corrections of credits and quotations

**3. Section 8.2, *Other results*: a recent result is missing.**
W.-M. Wang and Z. Zhang, *Long-time stability for the nonlinear quasi-periodic wave equation on \(\mathbb Z^d\)*, J. Stat. Phys. 193 (2026) 77, 18 June 2026, [doi:10.1007/s10955-026-03643-w](https://doi.org/10.1007/s10955-026-03643-w). The abstract says that solutions of small amplitude "remain localized for polynomially long times" although "the perturbation lacks gauge invariance", and that the data "need not be finitely supported".
*How serious.* Minor. The potential is quasi-periodic and the times are finite, so there is no conflict with 8.3. But it is the closest result on general small data for a wave equation of this kind.
*Text to add.* "For a quasi-periodic potential Wang and Zhang prove that solutions of small amplitude 'remain localized for polynomially long times', although the equation has no gauge invariance (J. Stat. Phys. 193 (2026) 77; I could read only the abstract)."

**4. Section 8.2, [DHP, Theorem 5]: two hypotheses are missing.**
The theorem is stated there for an even integer \(m\) and integers with \(1\le|\sigma_k|\le m\). The note says only "for fixed integers \(\sigma_k\ne0\)", with a constant \(C_m\) that depends on \(m\) alone.
*How serious.* Minor.
*Corrected text.* "bounds, for even \(m\) and fixed integers \(\sigma_k\) with \(1\le|\sigma_k|\le m\), the probability that …"

**5. Section 0, "What is new in the proof", item (2): "The difference is that (0.2) has no gauge invariance".**
The sentence before it names [G], [M], [Huv], [DHP] and [DGHH]. The difference exists only in comparison with [G] and [M]. The oscillator lattices in [Huv], [DGHH] and [DHP] have no gauge invariance either, and [DHP, Theorem 5] covers combinations with \(\sum_k\sigma_k\ne0\).
*How serious.* Minor (a claim of novelty that reads too broad).
*Corrected text.* "The difference from [G] and [M] is that (0.2), like the oscillator lattices in [Huv], [DGHH] and [DHP], has no gauge invariance: …"

### Wording and optional additions; no effect on any proof

**6. Section 8.1, first item: "the lattices considered here have no second conserved quantity of this kind".** This is an assertion without proof, and \(G=0\) is allowed, where every mode energy is conserved. Better: "here the norm is not conserved, and for \(G\ne0\) no substitute is known".

**7. Lemma 6: "… on \(\nu\) and on the data …, but not on \(V\)".** \(\nu\) itself may depend on \(V\). Better: "and on \(V\) only through \(\nu\)". The proof and its use are right (see (e) below).

**8. Section 6.2: \(j_0(P)\) is not defined.** Add: "\(j_0(P)\), which depends also on \(D,\varrho\), is so large that for \(j\ge j_0(P)\) we have \(K_j\ge1\), \(K_j\) does not decrease, and (5.2) holds."

**9. Section 0, item (4): "a maximum of size \(\mu\) can only decrease by a factor \((\log\frac1\mu)^C\) …".** Lemma 5 needs that \(X_*(z)\) is not large. Section 6.1 says so, Section 0 does not. Add "near a point \(z\) for which \(X_*(z)\) is not large".

**10. Section 8.3: "found no lower bound for the maximum".** The periodic solutions of [AF1, AF2], quoted in 8.2, trivially have one. Better: "no lower bound for the maximum that holds for general data".

**11. Section 8.2, first paragraph, [DHP] "in the Gibbs state at positive temperature".** The second statement (bounded energy through a bond) is also proved for other initial measures whose local moments stay bounded for all times [DHP, Section 2.5, Theorem 4]. This can be added in half a sentence. It is not a missing credit for wave packets: for one packet of finite energy and \(\lambda\ge0\) the bound is trivial, because the local energies are nonnegative there and so the energy that crosses a bond is at most the total energy.

**12. Optional credits.**
- [Huv, Section 5.1, Remark] says, for a chain with random pinning, harmonic coupling and weak quartic terms, and under the assumption that the spreading follows a heat equation with the Green–Kubo conductivity: "our results predict in fact a subdiffusive spreading of energy slower than any power law". This heuristic prediction is older than the one quoted from [DHP].
- [AF2, Theorem 2]: for every \(\lambda>0\) and almost every \(V\) there are infinitely many periodic solutions. The authors say that they do not present details of the proof.
- [DGHH, Section 1] says about the second moment: "obtaining interesting bounds on q2(t) remains probably out of reach with current methods". This could be quoted next to Theorem 2. There is no conflict: Theorem 2 gives a linear bound with a small coefficient for \(\mathcal D(t)\), and Section 8.1 says clearly that \(\mathcal D(t)=o(t)\) is open.
- The paper of Fröhlich, Spencer and Wayne (1986), which "is quoted in two ways" (8.2). Two more sources help. J. Pöschel, *Small divisors with spatial structure in infinite dimensional Hamiltonian systems*, Comm. Math. Phys. 127 (1990) 351–393, Section 3, describes its theorem: independent frequencies, neighbours coupled "through some unharmonic force", and tori with "a very strong localization condition". [BFG, Section 1] writes that it has been shown in that paper "that rather realistic models of classical, anharmonic disordered crystals can be cast in this form", that is, as uncoupled modes with an anharmonic coupling that decays quickly. This fits both ways of quoting; I could not check it in the paper itself.

**13. Notation.** \(c_1\) is the constant in (3.1) and another one in the corollary. The letters \(a\) (exponent in \(\gamma_0\)), \(a_i\) (amplitudes), \(\mathsf a\) (radius) and \(a\) (size, in the corollary) are close to each other, and so are \(e_x\) (energy density), \(e_i\) (boundary terms) and \(e_j(v)\) (Section 2). I found no place where this leads to an error.

## 3. What was checked, following the list (a) to (g)

### (a) Lemma 4

- **(4.1).** The two ordered pairs of a bond in (1.3) add up to \((F_b-F_x)j_{x\to b}\), and \(j_{b\to x}=-j_{x\to b}\).
- **(4.2), (4.6), signs.** From \(\dot Q_i=P_i\) and \(\dot P_i=-\omega_i^2Q_i-h_i-e_i\) one gets \(i\dot a_i=\omega_ia_i+(2\omega_i)^{-1/2}(h_i+e_i)\), and with the conjugate equation (4.6). The linear part of \(\frac d{dt}U_j\) is \((-i)(-i)J_j=-J_j\), as Step 5 needs.
- **(4.3).** Only \(\varphi_i(y)\) with \(|y-b|\ge R-1\) and \(q_{y'}\) with \(|y'-b|\le R+2\) occur, and \(R-1-2Kr=6Kr+8r-1\ge r\), so (G0) applies.
- **No resonant monomials.** Every term of \(j_{x\to b}\) has exactly one factor \(p\), and the truncation to \(J_1\) looks only at the set of modes of a monomial, so \(J_1\) is odd under the swap. If \(J_j\) is odd, then \(U_j\) is even because \(f_{-k}=-f_k\), \(\partial_{a_i}U_j-\partial_{\bar a_i}U_j\) is odd, \(h_i^\bullet\) is even, and \(J_{j+1}\) is odd. An odd polynomial has no monomial with \(\alpha=\beta\).
- **All other monomials.** For \(\alpha\ne\beta\) the vector \(k=\alpha-\beta\) is not zero, \(|k|_1\le P+(K-1)(P-2)=PK-2(K-1)\le m\), and its modes satisfy \(|x_i-b|<2Kr\le4(K+1)r=\frac R2\). So (G2) gives \(|f_k|\ge\kappa\), however close the frequencies are, and also if \(\sum_ik_i\ne0\). There is no third kind of monomial.
- **Quadratic part.** The bracket \(\varphi_i(b)\varphi_l(x)-\varphi_i(x)\varphi_l(b)\) is antisymmetric in \(i,l\), so \(i=l\) is absent, also after the truncation. By (G1) and \(\omega_i\ge c_0^{1/2}\) the denominators are at least \(c\gamma_0\).
- **Supports.** \(|x_{i'}-b|<2r+2jr\) for the modes that are added in step \(j+1\).
- **Norms.** (4.4) needs degree at least 2, and this holds wherever it is used. (4.5), (4.7), (4.8), the bounds for \(\|U_1\|\), \(\|J_{j+1}\|\), \(\|U_{j+1}\|\), and \(\|J_{K+1}\|\le\varpi\kappa\|U_K\|\) are right. \(\mathsf a^2/(n_1\mu)=C_\omega\) turns \(\|U_j\|\) into a multiple of \(m_b\).
- **\(\mathcal F_j,\mathcal R_j\).** The factors \(n^3\) and \(n^2\) are right. The first uses \(\mathsf a\le1\). In the second, (4.3) may be used because \(U_j\) contains only modes with \(|x_i-b|<2Kr\).
- **Reality.** The coefficients of \(j_{x\to b}\) are purely imaginary (one factor \(P_i\)), so those of \(J_j\) are imaginary and those of \(U_j\) real. With \(U_j^*=U_j\) the values of \(U_j\) are real.

### (b) (4.10)

- \(\varpi\le C_GKn_1^2s^{3/8}\le s^{1/4}\). \(\delta\le s^{K/5}\), because \(C_GKn_1^{3+a}s^{K/20}\to0\) (\(K\ge1\), and \(n_1\) is at most a power of \(\log\frac1s\)).
- Lemma 4 is always used with \(\mu=s\): \(s=\mu\) in Lemma 5, \(\mu=s\) in 7.1 to 7.3, \(\mu=s_i\) in 7.4. No version for \(\mu<s\) is needed. It would be true as well, because \(\varpi\) and \(\delta\) increase with \(\mu\).
- \(G\) enters only through \(C_G\) and through how small \(s\) must be.

### (c) Section 5

- **[M, Lemma 2].** I checked its proof again. It uses only that \((6R+3)^Dp_0\) is small, that "\(b\) is bad" depends on \(V\) in \(\Lambda_R(b)\), and translation invariance. Lemma 3 gives the first. So (5.2) holds for every centre \(z\). The lemma does not see the radius of the current.
- **Radius \(R+2\) in place of \(R+1\).** Here an active point has \(|b|\ge d_0+R+2\) ([M]: \(d_0+R+1\)), and (5.3) is changed accordingly. This is the right change, since \(m_b\) contains the points with \(|y-b|\le R+2\).
- **(5.3).** Take the last point \(y\) with \(|y|<d_0+R+2\) on an optimal path. All good points after it are active, and a straight path from 0 to \(y\) costs at most \(D|y|\).
- **(5.4).** Both cases of the proof are right.
- **(5.5).** It is an identity that is linear in \(e_x\), so the signs of \(e_x\) play no role. A bond contributes only if \(\mathsf T\) differs at its ends, and then by (5.1) the end with the larger value is active. So only currents into good points occur.

### (d) Lemma 5

- **Where the bound \(\mu\) is used.** Lemma 4 at an active \(b\) (\(|b-z|\le Z\)) needs it for \(|y-b|\le R+2\), so for \(|y-z|\le Z+R+2\): this is the hypothesis. Lemma 1 outside of \(\mathsf B\) needs it for \(|y-z|\le Z\). Beyond \(|y-z|=Z+R+2\) nothing is known about the amplitude, and nothing is needed: for \(|x-z|\ge Z\) the point \(x\) belongs to \(\mathsf B\), and \(W_x\le w_\infty\), because (5.4) and \(X_*(z)\le\frac Z2\) give \(\mathsf T(x)\ge Z/(4\cdot5^D)\).
- **Constants.** \(\sum_{\mathcal P}|W_b-W_x|m_b\le2\eta\cdot2\cdot2Dn_1Y=8Dn_1\eta Y\). As \(\delta T\le1\le C_U\), \(8Dn_1\eta(2C_U+\delta T)\le24Dn_1\eta C_U=\frac{24}{192}c_2=\frac{c_2}8\). Then \(\frac{3c_2}8Y_*\le S(t_1)+\mathcal E\), \(S(t_2)\ge\frac23S(t_1)-\mathcal E\ge\frac{c_2}3\mu-2\mathcal E\), and \(\frac13-\frac3{100}\ge\frac14\).
- **\(\mathcal E\).** \(\eta Z\ge\eta T\ge\mu^{-K/20}\) for small \(\mu\). Here \(\mu_1\) depends on \(\nu_*\), but \(C_G\) does not.
- **The point \(z\).** The lemma is deterministic, with the hypothesis \(X_*(z)\le\frac Z2\). The point \(z\) depends on the solution and on \(V\). This is harmless, because the event in 6.2 gives the hypothesis for all \(|z|\le T^4\) at once.

### (e) Section 6.2 and Lemma 6

- **6.2.** With \(k=\lceil L^{5/2}\rceil\), \((k+3)(2R+1)\le L^5\) for large \(j\). The number of points is at most \(e^{CL^{3/2}}\), which is far below \(e^{L^{5/2}}\).
- **Quiet shell.** Each point lies in at most two of the \(\lceil T\rceil\) shells, so one shell has mass at most \(2\nu/T\), and \(X\le T^4\). The auxiliary solution is in case (B), so (1.2) bounds it for all times.
- **Finite speed.** The right-hand side at \(x\) depends on the values within \(\ell^1\)-distance 2, so \(|\mathsf h'|\le C_\nu\mathsf h\). \(\mathsf h(0)\le\nu e^{-L_0/2}\), because the data agree on the shell. \(\mu^2T=\mu^{2-K/10}\to\infty\), since \(K\to\infty\).
- **Last time and point \(z\).** \(\mathsf M\) is continuous with \(\mathsf M(0)\ge\mu>\mathsf M(t_2)\), so \(t_1\) exists and \(\mathsf M\le\mu\) on \([t_1,t_2]\). By (6.2), \(|z|<X-\frac{L_0}2\), so the ball of radius \(Z+R+2\le\frac{L_0}2\) around \(z\) lies in \(\{|x|\le X\}\).
- **Order of the choices.** First \(\Omega_0\), which depends on \(V\) only (all \(P\) together). Then \(V\in\Omega_0\), \(G\) and the solution, hence \(\nu\) and the data. Then \(j_1\). Then \(j_2\), which depends on \(V\), and \(t^*=T_{j_2}\). Nothing is circular. That \(\nu\) may depend on \(V\) does not matter, because it is a fixed number when \(j_1\) is chosen, and \(\Omega_0\) was fixed before.

### (f) Section 6.3

- Case (I): \(\log T_j\) is of the order \(j^{3/2}(\log j)^{-1/2}\), so \(j\le C(\log t)^{2/3}(\log\log t)^{1/3}\).
- Case (II): \(\log T_j\) is of the order \(j^{1+1/13}=j^{14/13}\), so \(j\le C(\log t)^{13/14}\).
- \(M(t)\ge2^{-2j}\) gives the claim. \(C\) does not depend on \(G\) or \(\nu\).
- Negative times: \((q(-t),-p(-t))\) solves (0.2) with the same \(G\), \(V\) and \(\nu\).
- The remark on the moments of \(t^*\) is right.

### (g) Section 7

- **7.1.** \(\mathsf T=0\) on \(\mathsf B\), and the neighbours of \(x\notin\mathsf B\) satisfy \(|y|\ge d_0\), so (0.3) can be used there.
- **7.2.** \(|W_x^2-W_y^2|\le\frac3{a_R}W_y^2\), \(W_b\le\frac32W_y\), \(A_3=6Dn_1\), the quadratic inequality for \(Y_*\), the limit \(N\to\infty\) and (7.1) are right. \(CA_3\delta\le s^{K/6}\le v_c(s)\).
- **7.3.** \(g_\tau(b)\le eF'(\zeta_y)\) and \(|\partial_\tau g_\tau(b)|\le v\eta\,eF'(\zeta_y)\) for \(|y-b|\le R+2\), so the constant is \(2eDn_1\le A_3\). The integration by parts gives the boundary terms \(C_UA_3(\Psi(0)+\Psi(t))\) and the term \(C_Uv\eta A_3\int\Psi\). The coefficient of \(\int\Psi\) is at most \(-\frac{c_2v}2+\frac{c_2v}8+\frac{c_2v}4<0\). Then \(\frac34S(t)\le\frac54S(0)+\frac32\mathsf E\), which gives \(S(t)\le\frac53S(0)+2\mathsf E\) and (7.2).
- **7.4.** \(C_V=\sup_i(X_*^{(i)}-i^5)_+\) is finite almost surely, and depends on \(V\) and \(P\), not on \(G\), \(s\) or the solution. The smallness of \(s\) does not depend on \(\nu\).
- **Scaling back.** With \(\tilde s=\max\{1,|\varepsilon|^{-1}\}s\) and \(\tilde t=|\varepsilon|^{1/2}t\), both parts of Theorem 2 follow for general \(\varepsilon\).
- **Corollary.** The orbit on \([0,t]\) is compact in \(\ell^2\times\ell^2\), so \(\mathsf d_s(t)<\infty\). \(C_V\) and \(C_{G,\nu}\) do not depend on \(d_0\) or \(t\), so (a) may be used with \(d_0=\mathsf d_s(t)+1\) for every \(t\). \(t_k\to\infty\) because \(\mathsf d_s\) is bounded on bounded intervals.

### Constants: chosen where, dependent on what

| Constant | Chosen in | Depends on | Must not depend on |
|---|---|---|---|
| \(c_1\) in (3.1) | Lemma 3 | \(P,D,\varrho\) | \(G\), solution: correct |
| \(C_G\) | Lemmas 4, 5 | \(G,P,D,\varrho\) | \(\nu,V,s\): correct |
| \(\mu_1\) | Lemma 5 | \(G,P,D,\varrho,\nu_*\) | \(V,z,Z\): correct |
| \(\Omega_0\) | 6.2 | \(V\) | \(G\), solution: correct |
| \(j_1\) | Lemma 6 | \(P,D,\varrho,G,\nu\), data | \(V\), except through \(\nu\): correct |
| \(C\) in Theorem 1 | 6.3 | \(P,D,\varepsilon,\varrho\) | \(G,\nu,V\): correct |
| \(c,C_0\) in Theorem 2 | 7.2 to 7.4 | \(P,D,\varepsilon,\varrho\) | \(G,\nu,V\): correct |
| \(s_G',C_G\) in Theorem 2 | 7.4 | \(G,P,D,\varepsilon,\varrho\) | \(\nu,V\): correct |
| \(C_V\) | 7.4 | \(V\) and \(P,D,\varepsilon,\varrho\) | \(G,s\), solution: correct |

### Attempts to break the statements

- \(G=0\): allowed, and Theorem 1 is trivial there (localization of \(H\)).
- \(G=-z_0^4\) with large data: solutions can blow up. So \(\nu<\infty\) is really needed, and it is assumed.
- \(d_0=0\): then \(\mathsf B=\{0\}\), and \(\mathsf T(0)=0\), so nothing goes wrong.
- A packet that carries a fixed amplitude over a distance of order \(t\): not excluded by the theorems, and the corollary says so.

## 4. Second derivation of the critical steps

The two steps on which everything rests are the absence of resonances in Lemma 4 and the estimate of \(S\) in Lemma 5.

### 4.1 Lemma 4 without coefficients

Let \(\mathcal L_0=\sum_i(P_i\partial_{Q_i}-\omega_i^2Q_i\partial_{P_i})\) and \(\mathcal L_1=-\sum_ih_i\partial_{P_i}\). Let \(\Theta F(Q,P)=F(Q,-P)\); this is the swap.

1. \(h_i\) does not contain \(P\). So \(\mathcal L_0\Theta=-\Theta\mathcal L_0\) and \(\mathcal L_1\Theta=-\Theta\mathcal L_1\): both operators exchange even and odd polynomials.
2. On the space \(\mathcal V\) of polynomials of degree at most \(m\) in the modes with \(|x_i-b|\le\frac R2\), \(\mathcal L_0\) is diagonal in the monomials \(a^\alpha\bar a^\beta\), with eigenvalues \(-if_{\alpha-\beta}\). By (G2) its kernel in \(\mathcal V\) is spanned by the \(a^\alpha\bar a^\alpha\). These are polynomials in the actions \(\frac12(\omega_iQ_i^2+\omega_i^{-1}P_i^2)\), so they are even.
3. As \(\mathcal L_0\) is diagonal, \(\mathcal V\) is the direct sum of its kernel and its image, and \(\Theta\) preserves both. So every odd \(J\in\mathcal V\) lies in the image, and there is exactly one \(U\) in the image with \(\mathcal L_0U=-J\). Uniqueness gives \(\Theta U=U\), and \(U\) is real if \(J\) is real. In coefficients this is (4.9). The norm of the inverse is at most \(\kappa^{-1}\).
4. \(\mathcal L_1U\) is odd again, and so is its truncated version, because the truncation commutes with \(\Theta\). So the step can be repeated as long as the degree stays at most \(m\) and the modes stay in \(|x_i-b|\le\frac R2\). This is what \(m=PK\) and \(R=8(K+1)r\) guarantee. Along the solution \(\frac d{dt}U=-J+\mathcal L_1U\) plus the terms with \(e_i\); the errors of the truncations and of \(e_i\) are \(j_{x\to b}-J_1\), \(\mathcal F_j\) and \(\mathcal R_j\), as in the note.

So the resonant monomials are exactly the ones that oddness forbids, and every other monomial is covered by (G2).

### 4.2 Lemma 5 with a corrected energy

Put \(A=S+\mathcal E\) and \(\hat S=S+\sum_{(x,b)\in\mathcal P}(W_b-W_x)U_{x,b}\).

1. By (6.1), \(A\ge\frac{c_2}2Y\).
2. By (5.5), \(\hat S'=\sum_{\mathcal P}(W_b-W_x)\bigl(j_{x\to b}+\tfrac d{dt}U_{x,b}\bigr)\), so \(|\hat S'|\le8Dn_1\eta\,\delta\,Y\).
3. \(|\hat S-S|\le8Dn_1\eta\,C_UY=\frac{c_2}{24}Y\le\frac A{12}\). So \(\frac{11}{12}A\le\hat S+\mathcal E\le\frac{13}{12}A\).
4. Hence \(|(\hat S+\mathcal E)'|\le\frac{\delta}{12C_U}A\le\frac{\delta}{11C_U}(\hat S+\mathcal E)\).
5. By Gronwall's lemma and \(\delta T\le1\le C_U\), \(\hat S+\mathcal E\) changes on \([t_1,t_2]\) at most by the factor \(e^{-1/11}\ge\frac{10}{11}\) from below.
6. So \(A(t_2)\ge\frac{12}{13}\cdot\frac{10}{11}\cdot\frac{11}{12}A(t_1)=\frac{10}{13}A(t_1)\ge\frac5{13}c_2\,\mu\).

This gives \(S(t_2)\ge\frac5{13}c_2\mu-\mathcal E\), which confirms the bound \(\frac{c_2}3\mu-2\mathcal E\) of the note. The maximum \(Y_*\) is not needed in this version.

## 5. Numerical tests (evidence, not proof)

All programs are my own, written from the statements. They are in `checks/klein-gordon-audit-b`.

**Lemma 4 (`lemma4_test.py`).** Exact identity \(j+\frac d{dt}U=(j-J_1)+J_{K+1}+\sum_j(\mathcal F_j+\mathcal R_j)\) at a random phase point. \(G\) contains all monomials of degree 3 to \(P\) with random coefficients. \(\frac d{dt}U\) is computed from the vector field of the full lattice.

| \(D\) | \(R\) | \(r\) | \(K\) | \(P\) | \(\varepsilon\) | modes | error | largest term |
|---|---|---|---|---|---|---|---|---|
| 1 | 8 | 1 | 3 | 3 | +1 | 17 | 4.4e-18 | 2.4e-3 |
| 1 | 8 | 1 | 2 | 4 | -1 | 17 | 3.5e-18 | 3.7e-3 |
| 1 | 6 | 1 | 1 | 5 | +1 | 13 | 4.1e-18 | 5.1e-3 |
| 1 | 9 | 2 | 1 | 4 | +1 | 19 | 4.1e-17 | 4.2e-2 |
| 2 | 3 | 1 | 1 | 3 | +1 | 49 | 1.6e-17 | 4.6e-3 |

- (4.2) holds up to 9e-16.
- \(J_j^*=-J_j\) and \(U_j^*=U_j\) hold up to 1.5e-14 (relative). The coefficients with \(\alpha=\beta\) are at most 2e-16 (relative). \(U\) is real.
- The bounds for the degrees and the supports hold in all cases.

**(4.1)** for \(D=1,2,3\) with random \(F\): differences of about 1e-9 (finite differences).

**Section 5 (`distance_test.py`).** (5.3) and (5.4) for random bad sets, \(D=1,2,3\): no violation in 5,353,578 checks.

**(5.5), Lemma 1, finite speed (`misc_test.py`).**
- (5.5) with the moving weights of 7.3, integrated over time: the two sides agree up to 2e-14. In this test 18 % (\(D=1\)) and 7 % (\(D=2\)) of the energy densities \(e_x\) are negative.
- Lemma 1 with a set \(\mathsf B\): 4000 random cases, no violation. This is a weak test, because the right side was always more than 5 times the left side.
- Finite speed as in Lemma 6(a): \(\mathsf h'/\mathsf h\le3.8\) in the example.

**Counting inequalities (`weights_test.py`)** in Lemma 5, 7.2 and 7.3: 400 random cases, the left side is at most 0.2 times the right side.

## 6. Sections 0 and 8: the literature (h)

### Is Theorem 1 known in any case?

I found nothing that contains it. What is known, or trivial:
- \(G=0\): localization of the linear equation.
- Special solutions with \(\varepsilon\ne0\), for which \(M(t)\) does not decay: periodic [AF1, AF2], and quasi-periodic (finding 1, abstract only).
- \(\varepsilon=0\), \(D=1\), smooth densities, data of compact support: [DGHH, Theorem 1]. This is not a case of Theorem 1, where \(\varepsilon\ne0\).
- \(\varepsilon=0\), small data, finite times: [BFG] and Cong–Shi–Zhang (finding 2).
- Finite times, in the Gibbs state or for locally bounded ensembles: [DHP].

The sentence that the expectation of [DHP] "is Theorem 1 for \(D=1\), if spreading is measured by the maximum" is fair. In [DHP, Section 1.3] spreading is measured by the width, and the note's condition says exactly this.

### Statements that I compared with the sources

| Source | Place | Result |
|---|---|---|
| [DGHH] arXiv:2502.02344v1 | Theorem 1, Sections 3.2, 4, 6, quotation, moments of \(t^*\) | correct |
| [DHP] arXiv:2308.11243v2 | Theorems 1, 2, 5, Sections 1.3, 1.4, 4.1, 4.2, two quotations | correct, except findings 4, 5, 11 |
| [Huv] arXiv:1203.3587v5 | Sections 4.1, 5.1 | correct |
| [MSWZ] arXiv:2612.26818v1 | Theorem 1.1, Section 1.3 | correct |
| [Aub] arXiv:2212.05771v1 | Section 3.1; Section 4.2, Conjecture 1 | correct |
| [KKFA] arXiv:0710.2621 | proof for the DNLS with large amplitude | correct |
| [FKS] arXiv:0805.4693v3, [SKKF] arXiv:0901.4418v3 | laws \(t^{1/3}\), \(t^{1/6}\) | correct; they are computed for the energies of the normal modes, and the wording of the note allows for this |
| [SW] arXiv:2306.00513v2 | Theorem 1.1, Section 1.1 | correct |
| [Yua] arXiv:1212.4559v1 | Section 1, Corollary 1 | correct |
| [BG] arXiv:math-ph/0411011v1 | Theorem 3.12, Lemma 5.1 | correct |
| [AF1] | (0.13), Theorem NL3, Remarks (2), (3) | correct |
| [AF2] | Section 1, Theorem 1 | correct |
| [G], [H], [E], [M], RESULT-ONE-DIMENSION | places used in my part | correct, hypotheses satisfied |

Versions, dates and journal data in the list of references are right. In Section 0 the signs and conditions in Example (1), the bound for the participation number, the remark on the trivial bound, and "the energy is between two constant multiples of \(\nu\)" (for small \(\nu\)) are right.

### Search for other results, up to 30 December 2026

- arXiv: about 40 queries by topic and author. OpenAlex: 14 topic queries and citation lists, also those of [BFG] and of the paper of Fröhlich, Spencer and Wayne (1986). Semantic Scholar: the lists of papers that cite [DGHH], [DHP], arXiv:2308.10572, [SW], [Aub], [KKFA].
- Closest papers, none of which contains Theorem 1 or 2:
  - arXiv:2308.10572v2 (companion of [DHP], Phys. Rev. E 109 (2024) 044207): its theorem is about the decorrelation time in equilibrium.
  - The papers in findings 1 to 3.
- A search cannot prove that a result is new.

## 7. What I could not check

- Geng–Sun–Wang, Wang–Zhang, and Fröhlich–Spencer–Wayne (1986) are not openly available. I read only the abstracts on the publishers' pages. The abstract of the 1986 paper does not say whether harmonic coupling is allowed, so the caution of the note is appropriate (see also finding 12).
- [AF1], [AF2], [BFG] and the paper of Pöschel I read as machine-made text of the scans at Project Euclid, not as page images. In this text of [BFG] some formulas are damaged, among them the time in the theorem. I took it from the words in Section 5 of [BFG] and from Section 1 of Cong–Shi–Zhang.
- The remarks in 8.2 and 8.3 on an earlier version of the note and on the work of other AI agents: I cannot confirm them.
