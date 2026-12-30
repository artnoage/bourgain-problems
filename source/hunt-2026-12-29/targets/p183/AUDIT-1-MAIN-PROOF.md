*Written by an independent AI agent (Grok Bot using Grok Build) about the first note, `NOTE-1-MAIN-PROOF.md` in this folder; line numbers refer to the audited file with the sha256 given below. Its findings are carried out in the paper. No human has checked the proof or this report.*

# P183, core theorem: referee report

Slug `p183-audit-core`, 30 December 2026. Written by an AI model (Claude Opus). No human has checked this report.

**Object.** `NOTE-1-MAIN-PROOF.md`, 355 lines, sha256 `257282131a6390e6aeb51eb83ffaeac206325472d5eccbf498bc85fcde82df7e`.

**Taken as given.** The inputs (I1)–(I5) of its Section 1.3. They are proved in `NOTE-2-WINDOW-GAP.md` (called [Ed], sha256 `fd6b52a6a24fac28604879965b9dad3b53cc3f858f131a694488eaad8cd2f862`), which another referee audits.

I use the notation of the object: \(\Lambda=1/\lambda\), \(u(g)=2\log\|g\|\) (the depth of \(g\)), \(M=\Lambda^{C_3+400}\), \(A_0=\Lambda^{C_3+275}\), \(N_1=\lfloor\Lambda^{C_3}\rfloor\).

## 1. Verdict

Given (I1)–(I5):

| Statement | Verdict |
|---|---|
| **Theorem 1.** \(\nu_E\) has a density, \(\lVert f_E\rVert_{L^2}\le\lvert\lambda\rvert^{-2400}\), \(\lVert f_E\rVert_{L^4}\le\lvert\lambda\rvert^{-4800}\), for \(\lvert E\rvert\le2+\lvert\lambda\rvert\) | **VALID** |
| **Theorem 2.** \(\lvert N(E)-N(E')\rvert\le\lvert\lambda\rvert^{-4800}\lvert E-E'\rvert\) for all real \(E,E'\) | **VALID** |
| **Theorem 3.** \(N\in C^1(\mathbb R)\), the formula for \(N'\), and \(N'=0\) for \(\lvert E\rvert\ge2+\lvert\lambda\rvert\) | **VALID** |

I read the text line by line four times and re-derived every lemma, proposition and theorem. I found no gap and no circular choice of constants. One finding must be corrected before the text is circulated. It concerns credit, not mathematics (F1 below). The other remarks concern wording and change no statement.

The theorems remain conditional on (I1)–(I5). The constant \(\lambda_0\) is absolute, but it is not computed and it is extremely small.

## 2. Findings

### F1. Credit for the surplus argument (Section 7 of the object)

*Seriousness: no effect on the proof, but wrong as a statement about sources.* Section 7 credits [H1] for the "extension of a prefix until a first success" and names the right section of it. It then lists as new "the pathwise surplus argument (Lemma 5.2) in place of asymptotic entropy arguments". That argument is in three earlier texts. It is pathwise in all of them, and two of them bound the exceptional probability by a stretched exponential. Two of the three texts are not named in the object.

- J. Paik and Y. Shmalo, *Reverse information and absolute continuity of Furstenberg measures on the projective line*, Zenodo, doi:10.5281/zenodo.25158053, v2, 13 December 2026. This is the earliest version that I found. Lemma 3 there: with probability tending to one, new letters add information at the rate \(2\chi\), where \(\chi\) is the Lyapunov exponent. Lemma 4: information that starts above \(2\chi k\) has no room at the end, so some tested prefix has a large increment. The text after Lemma 4 stops at the first such prefix and discards light cells. The same authors explain the argument, with the word "surplus", in arXiv:2612.37168v1 (22 December 2026), paragraphs "Why some prefix must branch" and "Why each letter adds \(2\chi\)".
- S. Kittle and C. Kogler, *Absolute continuity of Furstenberg measures above the entropy threshold*, public draft, GitHub repository `ckkogler/absolute-continuity-of-furstenberg-measures`, commit 81a4abd, 19 December 2026. Lemma 4.2 there is a pathwise inequality of the same kind as Lemma 5.2, valid outside an event of probability \(O(\exp(-n^\gamma))\). Proposition 4.1 chooses the first good index by a stopping rule.
- [H1], in the section that the object names: the display `projective:extend` holds outside an event of probability \(O(\exp(-cm^{1/4}))\), and has the same choice \(j=t-5D\). [H1] uses its asymptotic entropy argument for the surplus at the start (Proposition `projective:surplus`), where the object uses (I4). It does not use it for the propagation. [H1] cites both papers above in its introduction.

What I find new in Section 5 of the object is the following. There is one descent from depth \(l_0^6\) to depth \(c_0l_0/100\), where [H1] and the Kittle–Kogler draft treat very small scales and exponential scales as two separate cases. This is possible because Lemma 4.1 loses only the factor \(M\).

*Corrected text.* Add to "What is due to others":

> *The surplus argument.* The information of a prefix starts above \(2\chi k\), each new letter adds at least \(2\chi\), and at the end there is no room for the surplus, so some tested prefix has a large increment. One stops at the first such prefix and discards light cells. The earliest version known to me is J. Paik and Y. Shmalo, *Reverse information and absolute continuity of Furstenberg measures on the projective line*, Zenodo, doi:10.5281/zenodo.25158053 (v2, 13 December 2026), Lemmas 3 and 4; see also their announcement arXiv:2612.37168v1. Versions with explicit bounds for the exceptional probability are in S. Kittle and C. Kogler, *Absolute continuity of Furstenberg measures above the entropy threshold* (draft of 19 December 2026, GitHub), Section 4, and in [H1], section "Locating the gain at a prescribed frequency".

In "New here", replace the phrase quoted above by:

> a finite-scale form of the surplus argument (Lemma 5.2): one descent from depth \(l_0^6\) to depth \(c_0l_0/100\) without separating very small scales; the exact depth \(2\log\|W\|\) in place of \(2\chi l\); stopping by depth; only the energy of \(\nu\) at scales \(\ge e^{-N^{1/2}}\) as input; constants that are powers of \(1/\lambda\), uniformly in \(E\)

*The other credits are right.* I compared the reverse Hölder step with Lemma 2.1 of Kittle–Kogler, arXiv:2611.17277v1 (12 November 2026): it is the same covering argument, so the object can cite it directly. They credit the criterion to earlier papers. The smoothing scheme comes from [H1] and Proposition 3.2 from Section 7 of [H2], as stated. [H1] and [H2] both quote a theorem of J. Li (their "Theorem 4.19") for twisted operators of a fixed measure; it could be mentioned. The descriptions of the earlier Hölder and \(C^k\) results are right (arXiv:1101.2148v1, Theorem 2; arXiv:1506.06385v1, Theorem 1; arXiv:1307.6867v1, Introduction). As far as I could check, these are new: Theorems 1–3, Proposition 1.2, the induction with one fixed constant, and the smoothing lemma with arcs adapted to \(j\).

### Remarks on wording (no statement changes)

- **R1, Lemma 1.1(d).** The second bound applies the first with \(s-1\), which can lie just below the stated range \(s\ge\Lambda^7\). The proof of the first bound works for \(s\ge\frac12\Lambda^7\). Say so.
- **R2, Proposition 1.2, Step 3.** Say that \(T\) and \(K_0\) depend only on \(I\), not on \(\theta\). This is needed when (1.5) is integrated over \(\theta\in2I\).
- **R3, Proposition 2.1, Step 1.** The largest \(\rho\) exists because the balls are closed, so \(\rho\mapsto\nu(B(x,\rho))\) is upper semicontinuous. That \(\rho=r\) is admissible only shows that the set is not empty.
- **R4, Proposition 2.2, Step 1.** \(N''\ge N_1\) holds because \(n>e^{N_1}-1\).
- **R5, Section 5.1.** The bounded overlap of the sets \(g_kB_{j-1}\) needs \(j\ge3\). All \(j\) in use are far larger.
- **R6, (5.6).** The sum runs over \(0\le s\le l_{\max}\), since \(\sigma=0\) is possible. The factor \(l_{\max}+1\) in (δ) is the right one.
- **R7, Section 5.3(ε).** Say that \(F_\kappa(w(g_k))>e^b\) forces \(e^{-u(g_k)}=\kappa\le\rho<e^{-b/2}\). So \(\|g_k\|>1\), and the directions \(x_{g_k^t}\), \(w(g_k)\) are defined.

## 3. Order and dependence of the constants

| Order | Constant | Value | Depends on |
|---|---|---|---|
| 1 | \(c_0,m_0,C_0\) | from (I1), (I4) | absolute |
| 2 | contraction rate; large deviations | \(\lambda^6\); \(\lambda^{13}\) for \(s\ge\Lambda^7\) | (I1). (I2) enters only through a probability smaller than every power of \(\lambda\) |
| 3 | twisted operator | \(m_0=\lceil\Lambda^7\log\lvert\zeta\rvert\rceil\), rate \(\lambda^8\) | 2. \(M\) enters only in the condition \(\lvert\zeta\rvert\ge M^{20}\) |
| 4 | oscillation estimate | \(D\ge\Lambda^{26}\), \(n=\lceil\Lambda^{10}D\rceil\), gain \(\exp(-\lambda^{25}D)\) | 2, 3. \(M\) enters only through \(\log M=O(\log\Lambda)\) |
| 5 | smoothing lemma | \(j\ge2\Lambda^{10}D\), gain \(\exp(-\lambda^{26}D)\) | 4 |
| 6 | stopping times | \(\mathsf a=\Lambda^{11}\), number of steps \(i_*\le\Lambda^{12}\log N\) | 5 |
| 7 | \(C_3\) | \(b\approx N_1^{1/32}\ge\Lambda^{61}\) needs \(C_3>32\cdot61=1952\); taken 2000 | exponents in rows 2–6 |
| 8 | \(N_1,A_0,M,c_5\) | \(\lfloor\Lambda^{C_3}\rfloor\), \(\Lambda^{C_3+275}\), \(\Lambda^{C_3+400}\), \(1/33\) | \(C_3\) and the exponents in (I2), (I3), (I5) |
| 9 | \(\lambda_0\) | last | all of the above |

The claim that the time constants do not depend on \(C_3\) is correct. The conditions that contain \(M\), namely \(M^{100}\le e^{D/100}\) and \(M^{10}N^{10}\le e^{b/1000}\), hold for every fixed \(C_3\) once \(\lambda\) is small. So the choice of \(C_3\) does not refer to \(M\), and there is no circle. There is also slack: the argument needs only \(b\ge\Lambda^{38}\).

*Robustness.* If the audit of [Ed] changes the exponents 130, 131, 132, 1/100 or 11/2 to other absolute constants, the core proof survives with other numerical exponents. Those of (I2), (I3), (I5) enter only \(A_0\), \(M\) and conditions of the form "smaller than every power of \(\lambda\)". The one of (I4) enters only the choice \(l_0=N^{1/16}\), \(t_0=2l_0^6\).

## 4. The inputs: agreement with [Ed] and use

| Input | Place in [Ed] | Agreement | Where used, and in which range |
|---|---|---|---|
| (I1) | Theorem 1 | exact | Lemma 1.1(a); \(\lVert\tilde W_q\rVert\le C\) in Proposition 1.2; \(10D\le2nL\le\Lambda^{10}D\) in Lemma 4.1; \(u(W_{l_0})\le c_0l_0/100\) in 5.2; \(s_2\) in 5.3(α) |
| (I2) | Theorem 2 | exact | only Lemma 1.1(a): \(j=\lceil\Lambda^3\rceil\), arcs of length \(8\exp(-\Lambda^{1/100})\), inverse letters |
| (I3) | Corollary 3 with \(b_0=\frac14\) | exact, for \(\nu\) and for \(\mathsf g_*\nu\) with the \(\mathsf g\) of (I1) | Proposition 1.2, Step 3 (\(\mathsf g_*\nu\)); Proposition 2.1, Step 3 (\(\nu\)); both for arcs of mass \(\ge\frac12\) |
| (I4) | Theorem 4 | exact; the third condition \(m\ge(\log(2+\lvert E\rvert))^{1/2}\) is contained in \(m\ge m_0\), as \(\lvert E\rvert\le3\) | only (5.3): \(m=l_0\ge\Lambda^{124}\), radius \(3^{l_0}e^{-j_0}\le\exp(-l_0^{11/2})\), because \(j_0\ge l_0^6\) |
| (I5) | Proposition 6.1 | exact, sup norm in \(\theta\) | only Proposition 1.2, Step 1: \(j=\lceil\Lambda^{1/3}\rceil\), \(\Lambda^{130}\le\lvert n\rvert\le\exp(\frac12\Lambda^{1/100})\) |

All five are uniform in \(|E|\le2+\lambda\). The transfer to inverse and transposed letters is [Ed], Variants (c), and is elementary (\(A_v^{-1}=\mathsf SA_v\mathsf S\), \(A_v^t=\mathsf DA_v\mathsf D\)).

## 5. Check section by section

### (a) Section 1

- *Lemma 1.1.* In (a), a block of \(\lceil\Lambda^3\rceil\) letters contracts \(\mathbb E|We_x|^{-2\alpha}\) by \(1-\frac14c_1\lambda^2\) with \(c_1\approx1/41500\), because \(3^{2\alpha n_0}\le10\) on the exceptional event. This gives a rate \(\ge\lambda^6\). Parts (b), (c), (d) follow as stated. In (d) the solution of the Poisson equation is \(O(\Lambda^6)\), and Azuma gives \(\lambda^{13}s^2/n\).
- *Proposition 1.2.* I checked three points where the bound could deteriorate.
  - The Fourier bound for \(g_{k+1}\) uses only \(\|g_k\|_{L^1}=1\) and (I5), so nothing accumulates in \(k\).
  - The supermartingale factor is \((1+2\delta)^{K_0}\le C\), since \(\delta K_0\approx1\).
  - By the time \(qK_0\) the term with \(T>K_0\) is at most \(C|I|^{-1}\exp(-\Lambda^{C_3+1})\le|I|\) for all \(|I|\ge\exp(-\Lambda^{C_3})\).
- *Exponents and scales.* \(130+(C_3+7)\) from \(\bar g\), \(132\) from (I3), \(\frac23\) from \(\mathsf g\). The sum \(C_3+269\frac23\) is below \(C_3+275\). The argument treats every scale from \(\exp(-\Lambda^{C_3})\) to \(\pi\) at once, so no range is left out.

### (b) Section 2

- *Proposition 2.1.* The covering, the stopping time, the distortion estimate from (I3) and both cases \(\gamma_k\ge r^2\), \(\gamma_k<r^2\) are correct. The scales \(r_k=\gamma_kr\) stay in \([r^3,1]\), where the hypothesis is available. The condition \((C\Lambda^{133}K_0)^q(\delta+\varepsilon_3)\le1\) suffices with a constant \(C\) independent of \(q\) (for instance \(C=128000\)).
- *Proposition 2.2, the induction.* From \(\mathrm H(R)\) one treats \(r=e^{-R'}\), \(R\le R'\le R^2/4\). Only bands \(N\le3R'\le R^2\) occur, so \(N^{1/2}\le R\) and the hypothesis of Theorem A holds at every scale where it is used. The new bound is \(\|f_r\|_2^2\le C\Lambda^{2C_3+683}\), against the required \(M^2/4=\frac14\Lambda^{2C_3+800}\). It does not contain \(M\). So \(\mathrm H(R^2/4)\) holds with the same \(M\), and nothing gets worse from step to step.
- *Start.* \(\mathrm H(N_1)\) follows from Proposition 1.2, since \(2A_0\le M^2\).
- *End.* The exponents are \(2341.5\le2400\) in \(L^2\) and \(3512.25\le4800\) in \(L^4\).

### (c) Section 3

- *Proposition 3.2.* The hypothesis \(\mathrm H(2\log|\zeta|)\) is used for \(\nu\) at the scale \(2\zeta^{-2}\) and for \(\nu^*\) at scales \(\ge\zeta^{-2}\). The gain \(|\zeta|^{-1/2}\) from van der Corput's lemma beats the loss \(M^2\) because \(|\zeta|\ge M^{20}\). One gets a contraction by \(|\zeta|^{-1/8}\) in \(3m_0\) steps, that is a rate \(\lambda^7/48\ge\lambda^8\).
- *Lemma 3.3.* The three frequency ranges cover \(\mathbb R\).
  - \(|\zeta|\le M^{20}\): no stationary point in \(T\), since \(|2Qe^{2T}p_w|\ge2e^{D/2}\).
  - \(M^{20}<|\zeta|\le e^{40D}\): Proposition 3.2, for which \(\mathrm H(80D)\) is exactly what is needed. Three derivatives in \(T\) and one in \(y\) cost at most \(e^{60D}\), and \(\lambda^8n\ge\Lambda^2D\).
  - \(|\zeta|>e^{40D}\): the tail \(e^{39D-80D}\).
- *The other families of letters.* \(\mathrm H\) and (2.1) are invariant under isometries, so their use for \(\nu^*\) and \(\nu^t\) is legitimate.

### (d) Section 4

- The arcs have length \(r_1\approx e^{-(j+7D-s)/2}\), \(s=2nL\). The quadratic error \(e^{-s}r_1^2\le e^{-j-7D}\) is then below the wavelength, and I get \(|\mathrm{Err}|\le Ce^{-N-0.9D}\) as claimed.
- \(\log(Ue^N)\in[j-s+3.98D,\,j-s+6.04D]\), inside the window (4.2). So the range \(\mathcal I\) does not depend on \(B\) and \(q\).
- The restriction to \(\mathcal G_q\) is dropped after squaring, where the integrand is \(\ge0\). So Lemma 3.3 is applied to a full expectation. \(B=W_n\) and \(\hat W_n\) have the same law for fixed \(n\), which is all that is used.
- \(e^D\le|Q|\le e^{12D}\) holds for all pairs with \(\|v-v'\|>e^{-j-D-2}\).
- The loss is \(CM^2\) and needs only \(\mathrm H(j)\), because the finest scale is \(\ge e^{-j}\) (as \(s\ge10D\)).

### (e) Section 5

*Scales.* \(\mathrm H\) is used at \(U_i\), \(80D_i\), \(j_i\), \(b/8\) and \(O(\log M)\). All are at most \(t_0\le N^{1/2}\).

*Number of steps.* \(t_{i+1}=t_i(1-\frac1{4\mathsf a})\) gives \(i_*\le4\Lambda^{11}\log(200l_0^5/c_0)+1\le\Lambda^{12}\log N\le\lambda b\). So the total loss of surplus is \(3bi_*\le3\lambda l_0\), which is small against \(0.99c_0l_0\).

*Exceptional probabilities.*

| Event | Bound |
|---|---|
| \(\tau_{i_*}>l_{\max}=N^2\) | \(e^{-N}\) |
| Lemma 5.2: increment deeper than \(U_i\) (α) | \(e^{-b}\) |
| Lemma 5.2: ordinary net points (δ) | \(CN^2e^{-b}\) |
| Lemma 5.2: directions of high density (ε) | \(CMe^{-b/16}+e^{-b/5}\) |
| Lemma 5.2 in total, for each \(i\) | \(e^{-b/20}\) |
| surplus \(\ge0.7c_0l_0\) at the last scale | \(e^{-b}\) |
| no success at any \(i\le i_*\) | \(e^{-N}+i_*e^{-b/20}+e^{-b}\le e^{-b/22}\) |
| light cells in 5.4 | \(C(i_*+1)e^{-b/2}\) |
| smoothing in 5.4 | \(CMe^{-b/4}\) |

\(b_N\) is at most a constant times the sum of the last three rows. This is at most \(e^{-b/23}\le\exp(-N^{1/33})\).

*Places where I tried to break the argument, and why it holds.*

1. \(I^{(i+1)}\) refers to the full law of \(W^+\), but the good event is only a part of it. The full law is used only to count heavy cells (5.5). The probability that the good part falls into them is estimated separately (5.6).
2. \(\sigma\) is not independent of the new letters. The proof sums over all \(s\le N^2\), and \(\mathcal W_s\) is independent of \((\tau_i,W)\) for fixed \(s\).
3. Passing from \(W\) to \(W\mathcal W_\sigma\) enlarges balls by \(e^{u(\mathcal W_\sigma)}\). This costs at most \(U_i=0.5D_i\), and \(j'-j_i\ge0.75D_i\) is available.
4. \(\mathbb E\,e^{-u(g\mathcal W_s^{-1})}\) could be much larger than \(e^{-u(g)}\) if \(\nu^t\) is concentrated near \(w(g)\). Such \(g\) are excluded with \(Y_l=W_l^tY_0\sim\nu^t\), first for fixed \(l\), then by a union over \(l\le N^2\). So the random time \(\tau_{i+1}\) does no harm.
5. Left and right products: new letters stand on the right in \(\Pi W_l\), as (1.3) needs. The transposed products have them on the left, as the stationarity of \(Y_l\) needs.
6. \(\tau^\circ\) is a bounded stopping time, because success at \(i\) is decided at time \(\tau_i\le l_{\max}\), and the case without success is stopped at \(l_{\max}\). \(\Pi\) is fixed first and takes countably many values. All bounds are uniform in it.
7. Success is defined with the full law \(\eta_i\), but the smoothing lemma is applied to the part \(\eta_i^\circ\). Discarding the light cells repairs this and gives the ball bound \(e^{-b/2}\).
8. The final count needs \(u(W)\le2N\) with certainty. This holds because one stops by depth, not by the number of letters.
9. The start (5.3) needs only the no-coincidence bound at radius \(\exp(-l_0^{11/2})\), and \(e^{-j_0}\) is much smaller.

### (f) Section 6

- *Lemma 6.1.* The telescoping sum, the inertia formula (also when the Schur complement is 0) and the recursion \(a_j=(E'-\lambda V_{j-1}-a_{j-1})^{-1}\) are correct. The two half-lines and \(V_j\) are independent. The set \(\mathcal Z\) of excluded energies is countable. The boundary of the event has limit measure 0, since \(\nu_E\) and \(\nu_{E'}\) have no atoms.
- *Theorem 2.* The bound \(M^2h\) holds for a dense set of pairs in the open interval, and then for all pairs by monotonicity. A jump at \(\pm(2+\lambda)\) would need an \(\ell^2\) solution of \(\Delta\psi=\pm2\psi\), and there is none.
- *Theorem 3.* The interpolation exponents \(\frac13,\frac23\) are right. The tail bound is uniform in \(E\), and the Fourier coefficients of \(\nu_E\) are continuous in \(E\) by uniqueness. So \(E\mapsto F_E\in L^2(\mathbb R)\) is continuous for every \(|E|\le2+\lambda\), without exceptional energies.
- *Ends and centre.* At \(E=2+\lambda\) both letters map \(\{\tan x\in[0,1]\}\) into itself, so \(F_E*F_E\) vanishes at \(2\) and \(2+2\lambda\), and \(N'(2+\lambda)=0\). The other end follows from \(N(-E)=1-N(E)\). \(E=0\) needs no special treatment, because (I1)–(I5) are uniform.

## 6. Independent derivation of the two key steps

### 6.1 The induction closes with one constant

Let \(R_*\) be the supremum of all \(R\) for which \(\mathrm H(R)\) holds with \(M=\Lambda^{C_3+400}\). By Proposition 1.2, \(R_*\ge N_1\). Suppose \(R_*<\infty\). Then \(\mathrm H(R_*)\) holds, because \((\nu\times\nu)\{|x-y|\le r\}\) is right-continuous in \(r\). Let \(R_*\le R'\le R_*^2/4\) and \(r=e^{-R'}\).

**Step 1: excess mass.** For \(r'\in[r^3,1]\) the function \(f_{r'}\) is at most \(C\,\Phi_n*\nu\) with the Fejér kernel \(\Phi_n\), \(n=\lfloor1/r'\rfloor\). So it sees only bands \(N\le3R'\le R_*^2\). For these, \(N^{1/2}\le R_*\), and Theorem A applies. The frequencies below \(e^{N_1}\) contribute at most \(C_4A_0\) by Proposition 1.2. Hence
\[ \int(f_{r'}-C_4A_0)_+dx\le\delta:=C_4\sum_{N\ge N_1}\exp(-N^{1/33}), \]
and \(\delta\) does not depend on \(R_*\).

**Step 2: decay of the distribution function.** Let \(F(s)=\int_{\{f_r>s\}}f_r\,dx\), \(\kappa=640C_4\Lambda^{133}A_0\), \(\varepsilon'=C\Lambda^{133}(\delta+\varepsilon_3)\) with \(\varepsilon_3\le2Me^{-N_1/2}\). I claim \(F(\kappa s)\le\varepsilon'F(s)\) for \(s\ge3A_0\).

- Cover \(\{f_r>\kappa s\}\) by balls \(5B_i\), where \(B_i\) has the last radius \(\rho_i\) at which the mean density of \(\nu\) around its centre is at least \(4s\). Vitali's lemma gives disjoint \(B_i\) and \(4s\sum\rho_i\le2F(s)\).
- Run the walk until \(\nu(W_n^{-1}(10B_i))\ge\frac14\). By the maximality of \(\rho_i\) and the martingale property this happens with probability at most \(80\rho_i\cdot4s\). If it never happens, the walk gives no mass to \(5B_i\) in the limit.
- When it happens, (I3) gives \((W_n^{-1})'\le\Lambda^{133}/\rho_i\) on \(8B_i\), with bounded distortion on pieces of relative length \(\Lambda^{-133}/8\). By Step 1 at the scales \((W_n^{-1})'r\), \(f_r\) on \(5B_i\) is at most \(80\cdot4s\cdot\Lambda^{133}C_4A_0=\frac12\kappa s\) plus a remainder with integral at most \(80\rho_i\cdot4s\cdot C\Lambda^{133}(\delta+\varepsilon_3)\).
- Where \(f_r>\kappa s\), the remainder is at least half of \(f_r\). Summing over \(i\) gives the claim.

**Step 3: conclusion.** Since \(\varepsilon'\) is smaller than every power of \(\lambda\), \(\kappa\varepsilon'\le\frac12\). Summing over the levels \(3A_0\kappa^k\),
\[ \int f_r^2dx\le3A_0+3A_0\sum_{k\ge0}\kappa^{k+1}\varepsilon'^k\le9\kappa A_0=C\Lambda^{133}A_0^2=C\Lambda^{2C_3+683}, \]
\[ (\nu\times\nu)\{|x-y|\le r\}\le4r\|f_r\|_2^2\le4C\Lambda^{-117}M^2r<M^2r . \]
So \(\mathrm H(R_*^2/4)\) holds, and \(R_*^2/4>R_*\). This is a contradiction, so \(R_*=\infty\).

The output contains only \(A_0\), the bound at scales \(\ge e^{-N_1}\), and the exponent 132 of (I3). The constant \(M\) enters only through \(\varepsilon_3\) and through the truth of Theorem A. This is why the constant does not deteriorate.

### 6.2 A good stopping time exists

I use parts of the law instead of the pathwise surplus. Fix \(\Pi\). For a finite measure \(\eta\) on \(SL_2(\mathbb R)\) with finite support, let \(\Gamma_j(\eta)\) be the largest \(\Gamma\) such that
\[ \eta(qB_{j+2})\le e^{-\Gamma-u(q)}\quad\text{for all }q\in SL_2(\mathbb R) \]
(\(+\infty\) if \(\eta=0\); then the statements below are trivial).

**B1 (no room).** If \(\eta\) is carried by \(\{u\le2N\}\), then \(\eta(SL_2(\mathbb R))\le CNe^{3j-\Gamma_j(\eta)}\). Indeed \(\{k\le u<k+1\}\) is covered by \(Ce^{k+3j}\) sets \(qB_{j+2}\) with \(u(q)\ge k\), and each has mass at most \(e^{-\Gamma-k}\).

**B2 (start).** Let \(\eta_0\) be the law of \(W_{l_0}\). If \(\eta_0(qB_{j_0+2})>0\), take a point \(w_0\) of the support in this set. Then \(qB_{j_0+2}\subset w_0B_{j_0}\), which lies in the norm ball of radius \(3^{l_0}e^{-j_0}\le\exp(-l_0^{11/2})\) around \(w_0\). By (I4) its mass is at most \(e^{-c_0l_0}\). Also \(u(q)\le u(w_0)+1\le c_0l_0/100+1\). So \(\Gamma_{j_0}(\eta_0)\ge0.98c_0l_0\).

**B3 (transport).** Let \(i<i_*\), let \(G\subset\{\tau_i\le l_{\max}\}\) be determined by the walk up to \(\tau_i\), \(\eta^G=P(G,W_{\tau_i}\in\cdot)\), \(\Gamma=\Gamma_{j_i}(\eta^G)\), \(j'=j_{i+1}+D_{i+1}\). Let \(\eta_{i+1}\) be the *full* law of \(W^+=W_{\tau_{i+1}}\) on \(\{\tau_{i+1}\le l_{\max}\}\), and
\[ \mathcal K=\{g:\eta_{i+1}(gB_{j'})>e^{2b-\Gamma-u(g)}\}. \]
Then \(P(G,\tau_{i+1}\le l_{\max},W^+\in\mathcal K)\le e^{-b/20}\).

*Proof.*

- *Few heavy cells.* Let \((g_k)\) be a \(j'\)-net of \(\mathcal K\). The masses \(\eta_{i+1}(g_kB_{j'})\) add up to at most \(C\), so \(\sum_ke^{-u(g_k)}\le Ce^{\Gamma-2b}\).
- *One step.* For fixed \(s\) the increment \(\mathcal W_s\) is independent of the past up to \(\tau_i\), including \(G\). As \(j'-U_i\ge j_i\),
\[ P(G,\,W\mathcal W_s\in qB_{j'+2},\,u(\mathcal W_s)\le U_i)\le\mathbb E\big[\eta^G(q\mathcal W_s^{-1}B_{j_i+2});u(\mathcal W_s)\le U_i\big]\le e^{-\Gamma}\,\mathbb E\big[e^{-u(q\mathcal W_s^{-1})};u(\mathcal W_s)\le U_i\big]. \]
- *Depth and information grow together.* By (5.7), \(e^{-u(qh^{-1})}\le Ce^{-u(q)}\mathsf P_h(w(q))\) with \(\mathsf P_h(w)=e^{-u(h)}/(d(w,y_{h^t})^2+e^{-2u(h)}+e^{-2u(q)})\). This is an approximate identity: its integral over \(w\) is \(O(1)\), and it is concentrated at \(y_{h^t}\) at scale \(e^{-u(h)}\). If \(Y\sim\nu^t\) is independent of \(h=\mathcal W_s\), then \(h^tY\sim\nu^t\), and \(h^tY\) is within \(32M^2e^{-u(h)}\) of \(y_{h^t}\) with conditional probability at least \(\frac12\). So the law of \(y_{h^t}\) on \(\{k\le u(h)<k+1\}\) is at most twice \(\nu^t\), blurred at scale \(CM^2e^{-k}\). Hence
\[ \mathbb E[\mathsf P_h(w);u(h)\le U_i]\le C(U_i+1)M^2\max\big(1,\mathsf m(w)\big),\qquad\mathsf m(w)=\sup_\rho\frac{\nu^t(B(w,\rho))}{2\rho}, \]
where \(\rho\) runs over \([\max(e^{-u(q)},e^{-U_i}),1]\).
- *Ordinary \(g_k\).* If \(\mathsf m(w(g_k))\le e^{b/2}\), the last expectation is at most \(e^b\). The sum over \(s\le N^2\) and over these \(k\) is at most \(CN^2e^{-\Gamma+b}\cdot e^{\Gamma-2b}=CN^2e^{-b}\).
- *Exceptional \(g_k\).* If \(\mathsf m(w(g_k))>e^{b/2}\) and \(W^+\in g_kB_{j'+2}\), then \(\nu^t\) has density \(>ce^{b/2}\) around \(w(W^+)\) at some scale \(\ge\max(e^{-u(W^+)-1},e^{-U_i})\). Let \(Y_0\sim\nu^t\) be independent of the walk. Up to probability \(CMe^{-b/16}\), the point \((W^+)^tY_0\) is within \(e^{b/8-u(W^+)}\) of \(w(W^+)\), so it lies in the set where \(\nu^t\) has density \(>e^{b/4}\) at some scale \(\ge e^{-U_i}\). By \(\mathrm H(U_i)\) and Markov's inequality this set has \(\nu^t\)-measure at most \(2(U_i+1)M^2e^{-b/4}\). For every fixed \(l\), \(W_l^tY_0\sim\nu^t\). The union over \(l\le N^2\) costs a factor \(N^2+1\).
- *Deep increments.* \(P(u(\mathcal W_\sigma)>U_i)\le e^{-b}\) by Lemma 1.1(d).

The sum of these bounds is at most \(e^{-b/20}\). \(\square\)

**B4 (conclusion).** Let \(G_i\) be the event that \(\tau_i\le l_{\max}\), that there is no success at \(0,\dots,i\), and that \(W_{\tau_{i'}}\) is not in the set \(\mathcal K\) of its step for \(1\le i'\le i\), where the \(\mathcal K\) of step \(i'\) is formed with \(G=G_{i'-1}\). Whether \(G_i\) occurs is known at time \(\tau_i\). Let \(w_0\) be a possible value of \(W^+\) on \(G_{i+1}\). No success at \(i+1\) and \(w_0\notin\mathcal K\) give
\[ \eta_{i+1}(w_0B_{j_{i+1}})<e^b\,\eta_{i+1}(w_0B_{j'})\le e^{3b-\Gamma-u(w_0)} . \]
If \(\eta^{G_{i+1}}(qB_{j_{i+1}+2})>0\), choose \(w_0\) in this set. Then \(qB_{j_{i+1}+2}\subset w_0B_{j_{i+1}}\) and \(u(w_0)\ge u(q)-1\). So \(\Gamma_{j_{i+1}}(\eta^{G_{i+1}})\ge\Gamma_{j_i}(\eta^{G_i})-3b-1\).

After \(i_*\le\lambda b\) steps, \(\Gamma\ge0.98c_0l_0-4\lambda b^2\ge0.7c_0l_0\), since \(b^2=l_0\). The scale is then \(j_{i_*}\le c_0l_0/100\). By B1,
\[ P(G_{i_*})\le CNe^{0.03c_0l_0-0.7c_0l_0}\le e^{-b},\qquad P(\text{no success})\le e^{-N}+i_*e^{-b/20}+e^{-b}\le e^{-b/22}. \]

**B5 (use).** The first success is decided by the prefix alone, so later letters are independent of it. At a success the full law gives the ball of radius \(e^{-j-D}\) around the prefix at most \(e^{-b}\) times the mass of the ball of radius \(e^{-j}\). Discard the cells in which the successful part has less than \(e^{-b/2}\) of the mass of the enlarged cell. This costs \(Ce^{-b/2}\) by bounded overlap. In every other cell the normalised successful part gives each ball of radius \(e^{-j-D-2}\) at most \(e^{-b/2}\). This is the hypothesis of Lemma 4.1. \(\square\)

## 7. Consistency with known results

- **Failure of smoothness at large \(\lambda\).** \(N\) is not Hölder continuous of any order above \(2\log2/\operatorname{arccosh}(1+\lambda)\) (Halperin, Simon–Taylor; read in Bourgain, arXiv:1101.2148v1, Section 0, and Hart–Virág, arXiv:1506.06385v1, Section 1). This number tends to infinity as \(\lambda\to0\) and is below 1 only for \(\lambda>9/8\). There is no conflict. The proof does use small \(\lambda\) at an essential point: \(u(W_{l_0})\le c_0l_0/100\), hence (5.3).
- **Endpoint of the support.** At \(E=2+\lambda\) the lower end of the support of \(\nu_E\) has local exponent \(\log2/(2\operatorname{arccosh}(1+\lambda))\) (my computation). The \(L^2\) bound needs more than \(\frac12\), the \(L^4\) bound more than \(\frac34\). Both hold for small \(\lambda\). At \(\lambda=0.5\) the exponent is \(0.36\). So Theorem 1 could not hold for all \(\lambda\), and it is not claimed.
- **Bourgain's expectations.** The text of 2011 speaks of the "conjectured Lipschitz regularity" for small \(\lambda\). The Introduction of arXiv:1307.6867v1 (2013) expects that \(N\) becomes arbitrarily smooth as \(\lambda\to0\), and proves \(C^k\) for special algebraic \(\lambda\) away from the edges. The theorems agree with this: less smoothness, but all small \(\lambda\) and all energies.
- **[H2]** proves absolute continuity of \(N\) for every small \(\lambda\). The present result is the uniform version and is compatible with it.
- **Does the method prove too much?** For affine systems such as Bernoulli convolutions the stationary measure of the inverse maps is a point mass. Then \(\mathrm H\) fails for \(\nu^*\), and the proof does not apply. For large \(\lambda\) it stops at (5.3).

## 8. Numerical tests (evidence only, no part of any proof)

- **(6.2)**, with \(\nu_E\) computed on a grid and \(N(E)=\nu_E(\tan x>0)\) as an independent formula for \(N\): agreement to 8 decimals in four cases with \(\lambda=0.1,0.2,0.3\); \(0.1444386\) against \(0.1444382\) for \(\lambda=0.2\), \(1.8\to2.15\); \(0.3919338\) against \(0.3919339\) for \(\lambda=0.5\), \(0\to2\).
- **(6.3)** against finite differences of \(N\) at \(\lambda=0.1\): \(0.1643717\) from both at \(E=0.5\); \(0.86007\) and \(0.86011\) at \(E=2\); \(0\) from both at \(E=2.0999\). Near the edge, at \(E=2.05\), the first run differed by 0.7 %. This was the step of the finite difference: with step \(3\cdot10^{-5}\) the values are \(0.23430\) and \(0.23434\), and the increments in (6.2) agree to 8 decimals.
- **(6.3) at \(E=0\)** against the limit \(\lambda\to0\). A perturbation computation for the limiting diffusion at the band centre (heuristic, my own) gives \(N'(0)\to\pi\sqrt2/(8K^2)=0.1615550\), where \(K\) is the complete elliptic integral with \(k^2=\frac12\). The free value is \(1/2\pi=0.1591549\). Formula (6.3) deviates from the limit by \(-9.3\cdot10^{-5}\), \(-1.9\cdot10^{-5}\), \(-4.6\cdot10^{-6}\), \(-1.6\cdot10^{-6}\) for \(\lambda=0.2,\,0.1,\,0.05,\,0.03\), which is of order \(\lambda^2\). This supports the formula at \(E=0\), an energy that the earlier Hölder results exclude.
- **Group facts and (5.7)** on 40000 random pairs of matrices: all hold; the largest ratio of the two sides of (5.7) without \(C\) is 2.92.
- **Lemma 4.1** in high precision: the linearisation error is at most \(e^{-N-0.99D}\) (claimed: \(Ce^{-N-0.9D}\)), and (4.2) holds.
- **Twisted averages** decay exponentially in \(n\) for \(\zeta=3,\dots,300\) at \(\lambda=0.3,0.5\), also at \(E=0\) and \(E=2.2\).
- **The quantity \(F_\kappa\)** of 5.3(γ), by Monte Carlo for products of mean depth 4 to 10: the mean over \(w\) is between 0.77 and 1.00 and the maximum over 40 directions between 1.3 and 3.8, while \(\mathbb E\,e^{u}\) runs from \(10^3\) to \(10^8\). For deeper products rare events dominate and the sampling is too poor for a test.
- **Parameter inequalities.** I tested 303 inequalities between the parameters with \(C=10^4\), \(c=c_0=10^{-4}\). All hold for \(\Lambda=10^{1000}\) and \(\Lambda=10^{3000}\). For \(\Lambda=10^{100},\dots,10^{500}\) exactly three fail, those that need \(\exp(\Lambda^{1/100})\) to beat a power of \(\Lambda\). So \(\lambda_0\) is absolute but tiny.

## 9. Not covered

- The proofs of (I1)–(I5). Theorems 1–3 are unconditional only if [Ed] is correct.
- An explicit \(\lambda_0\), better exponents, higher smoothness, other distributions than fair signs.
- I did not look for the second proof attempt. Of the Kittle–Kogler draft of 19 December 2026 I read only Sections 1 and 4. I have not read J. Li's paper.

Scripts: `t1_ids.py` (6.2), (6.3); `t2_group.py` group facts, (5.7); `t3_constants.py` parameter inequalities; `t4_twist_and_F.py` twisted averages, \(F_\kappa\); `t5_linearisation.py` Lemma 4.1; `t6_band_centre.py` \(E=0\); `t7_near_edge.py` \(E=2.05\).
