*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version of `NOTE-LIPSCHITZ-INTERVAL-CANTOR.md`, Sections 6 to 8, and Section 9 as far as these sections use it. The findings E1, E2 and E3 are carried out in the published version; E4 asks for no change. sha256 of the original report: f97117458624d8410f8a45cabc6dcb214329a342fb8cd6a7a34f1716e4d5c953.*

# Audit B of `NOTE-LIPSCHITZ-INTERVAL-CANTOR.md`: Sections 6, 7 and 8

(30 December 2026)

**A withdrawn conclusion.** The first version of this report, which is not published, drew a wrong conclusion from the numerical tests of the main inequality. It is withdrawn at the end of 4(j), and further tests were added there. The verdicts, the findings E1 to E4 and the second derivation did not change.

**The corrected text.** After my audit I compared the corrected text of the author with the audited version. In Sections 6 to 9 five lines differ. [Added for the publication: these sections are the same in the published version.] E1, E2 and E3 are carried out correctly. In Section 9 the bound for \(\mathrm{err}\) is now \(6\delta/(100C_3B_k)\) instead of \(7\delta/(100C_3B_k)\); this is right, because \(\mathrm{err}\) is at most a sum of six terms, each at most \(\delta/(100C_3B_k)\). In the same section a point \(c_0\) is now called \(\bar c\). So my verdicts hold for this version, too. I did not check the additions to Section 0 (Remarks 6 and 7, the paragraphs on subsets of \(\mathbb R^d\) and on products with Cantor sets). They were made after the audit and do not belong to my part.

**Object.** The audited version of the note, 122057 bytes, sha256 `fa0025269725d9dac07dd6d61938987d471f47ba47ee419818d10734e7ee3bd7` (checked). It quotes [T] = `NOTE-TREES-AND-SCALES.md`, audited second version, sha256 `f3d9f727119afd1f342bf43b3829f18ce2878b37a28876864228ef0e4248e38d` (checked). I use the notation of the text. \(C\) depends only on \(m,R\).

## 1. Outcome

**My part as a whole: VALID.** I derived every statement of Sections 6, 7 and 8 again, line by line, in several separate passes, and checked that the parameters of Section 9 satisfy everything these sections ask for. I found no error, no gap and no circle between the constants. I have four editorial suggestions (Section 3); none of them changes a statement.

Precisely: *if* Lemmas 2.1, 2.2, 4.1, 5.1, 5.2 are correct (I took them as given, they are a subject of `AUDIT-LIPSCHITZ-INTERVAL-CANTOR-A.md`) and the sets \(I_k,\pi_k\) with (2.1) exist, *then* Proposition 3.1 is proved. I did not audit Sections 0, 3 and 10, so I give no verdict on Theorems 1 and 2, on Corollaries 3 and 4 and on Remark 5.

The case \(\alpha=1\) (Bourgain's question) is not decided, and the text says so after Theorem 2, after Corollary 3 and in "What this does not settle". Sections 6 to 8 speak only about the model spaces \(X_{N,N'}\) and contain no sentence that suggests more.

## 2. Verdicts

| Statement | Verdict |
|---|---|
| 6.1: test windows, masses, (6.1) to (6.5) | VALID |
| 6.2: potentials, (6.6) to (6.11) | VALID (wording: E1) |
| Lemma 6.1 | VALID |
| Lemma 6.2, (6.12) to (6.15) | VALID |
| Lemma 6.3 | VALID |
| Lemma 6.4 (i), (ii) | VALID |
| Lemma 6.5 (i), (ii) | VALID (wording: E2) |
| Choice of \(\tau\), (6.18) | VALID |
| Lemma 6.6 (i), (ii) | VALID |
| Lemma 6.7 | VALID |
| 7.1, 7.2: references, weights, (7.1) to (7.7) | VALID |
| 7.3: registers, (7.8) to (7.12) | VALID |
| Lemma 7.1 | VALID |
| 7.5: the functions \(\mathbf F_s\), (7.14) to (7.17) | VALID |
| Lemma 7.2 | VALID |
| Lemma 7.3, (7.18) to (7.20) | VALID |
| Section 8, end of the proof of Proposition 3.1 (Lemmas 2.1, 2.2, 4.1, 5.1, 5.2 given) | VALID |
| Section 9, the parameters as far as Sections 6 to 8 use them | VALID |
| **The part as a whole** | **VALID** |

## 3. Findings (all editorial, no mathematical consequence)

**E1. Place: (6.8).** The parenthesis restricts \(|z(Y)|\le1/\tilde\Lambda\) to windows at nodes and their halves. The bound is also used for the long windows \((I,C_N)\), \(|I|>\Lambda r(C_N)\), in Lemma 6.4(ii) and in Lemma 7.2 ("\(|x(P)|\le\kappa+\Lambda^{-1}\) for quiet \(P\)"). It is true there, because \(|z(Y)|\le r(b)/|I|\) always holds. *Better text:* "\(|z(Y)|\le r(b)/|I|\le1/\tilde\Lambda\) for all \(Y=(I,b)\in\mathcal W^+_{\tilde\Lambda}\) for which \(b\) is not a strand; \(z(Y)=0\) for strands."

**E2. Place: the last sentence before Lemma 6.5.** "Since \(|x|\le4R^{-n_*}\) at the roots, the roots are not large" needs \(4R^{-n_*}\le A_2\). (The proof of Lemma 6.5(i) uses this, too: \(\Psi(x)=0\) at the roots.) It is arranged only in the last paragraph of Section 9. *Add:* "(\(n_*\) is so large that \(4R^{-n_*}<A_2\), see Section 9)".

**E3. Place: beginning of Section 7.** Say that \(\mathbf F_s\) is not claimed to belong to \(\mathcal A_{J(s)}(k)\), not even after multiplication by a small constant, and that this is not needed: only the representation (4.1), the formula (4.2) and means over \(s\) are used. After the definition in Section 3 a reader expects admissible functions. See (g) below.

**E4. Place: (7.12)(N).** The alternative "\(W^i\) is loud and \((W^{i-1},W^i)\) is an \(L\)-pair" cannot occur in case (N). If it did, \(t_{i-1}\) and \(t_{i-2}\) would both be end points of intervals of the grid of length at least \(R|I^i|\) (intervals of \(Q\), or of quiet windows that contain a loud window, and loud windows are not mild). But \(t_{i-1}-t_{i-2}=|I^i|\). The text is correct as it stands; nothing has to be changed.

## 4. Record of the check, in ten groups of questions

### (a) Section 6.1: windows, masses, variation

* *Forest.* If two elements of \(\mathcal W^+_{\tilde\Lambda}\) overlap, one contains the other, because an element at a smaller node never has a longer interval. Every element that is not a root is a part of exactly one element.
* *Strands.* The parent node of a strand \(c\) has rank \(N\). The half \((I,\{c\})\) has \(|I|=\tilde\Lambda R^{-N}\), is not a window, and is split in time into strand windows of index \(N+1-\tilde\lambda\). From there one goes down to the atoms. All lengths are \(\ge h\) because \(N'\ge N+1\).
* *Root.* The windows \((I,C_N)\) longer than \(\tilde\Lambda r(C_N)\) are split in time, the one of length \(\tilde\Lambda r(C_N)\) is split into its halves.
* *Boundary of \([0,1]\).* \(T_s\) and \(\theta\) vanish outside \([0,1]\), so parts which do not meet \((0,1)\) have mass \(0\) and may be added or omitted. The jumps of \(T_s\) at \(t=0,1\) are contained in (4.9). The jumps of \(\theta\) (only at \(0,1\)) contribute at most \(2\varepsilon_*(m-1)\sum_{i\ge1}R^{-i}\) to (6.3).
* (6.1): \(\mathbb P(s)|N_s|\le\mathbb E|N_s|\le\rho\). (6.2): the first sum is \(\mathbb E\sum h|T_s|+\varepsilon_*\); the second telescopes to \(\sum_w\rho(w)-\sum_{\text{roots}}\rho\). (6.4), (6.5) are direct computations.
* *Which families are disjoint, and where this is used:* the final windows; the ends of one \(Q\); the sets \(\mathcal Y(Q)\) for different \(Q\) (Lemma 6.2); the interiors of the intervals \(I\) at a fixed node (6.10); the elements between a top and its exits, for different tops (Lemma 6.5); the windows below one \(Q\) with one length, after division into \(m-1\) families (Lemma 6.6). Windows at different nodes of one path are not disjoint. Where such windows are summed, the text always has one of the factors \(\mathrm{fr}\), \(r(\beta)H\), \(z^2\) (Lemma 6.3), or it uses Lemma 6.6.

### (b) Section 6.2: potentials

* *Monotonicity.* \(\rho_t(\beta)w_e(t,\beta)=\rho_t(\beta)\rho_t(\beta^e)/(\rho_t(\beta^1)+\rho_t(\beta^2))\le\rho_t(\beta^e)\), because \(\rho_t\) is subadditive. Iteration gives (6.6). From a window to its parts the total mass can only grow, and all this growth together is \(\sum\mathrm{fr}\le B_{\mathbf J}\).
* *Time average.* \(P\) uses the weights at single times; \(N_s,\rho,\bar w\) are means over \(I\). If the flow does not depend on time, then \(V=0\), \(z=0\) and \(x(W)=\sum_e\bar w_ex(I,\beta^e)\). In general three things are lost: \(V(W)\) by (6.10), \(z(Y)\) by Lemma 6.3, and the terms of the time splitting in Lemma 6.2. All three are bounded by a multiple of \(\sum_\beta r(\beta)H(\mathbb R,\beta)\le CB_{\mathbf J}\).
* (6.10) uses \(\mathbf j(t)\subset I^\bullet\) for both end points. This is right also for \(\min I<0\) and \(\max I\ge1\), since \(I\) meets \((0,1)\) and has end points in \(h\mathbb Z\). (6.11) is an identity followed by a trivial estimate.

### (c) Lemmas 6.1, 6.2, 6.3

* *Lemma 6.1.* I recomputed the three terms; the first two telescope, the last is \(\le\pi_{\min}^{-2}\sum_Q\varrho_Q\). The constant \(2\pi_{\min}^{-2}\) is right. The second estimate is the minimum over \(\nu\) of \(\sum_e\rho(I,\beta^e)(\nu_e-\nu)^2\). Variation in time does not enter.
* *Lemma 6.2.* The expression in (6.12) equals \(\psi(x(Q))\sum_E\rho(E)(x(E)-x(Q))\), and this sum is \(\sum_{Y\in\mathcal Y(Q)}(\mathrm{lin}(Y)+\mathrm{fr}(Y)(x(Y)-x(Q)))\). The variation in time enters as follows.

| splitting | bound for \(\lvert\mathrm{lin}\rvert\) | factor of the length |
|---|---|---|
| cells | \(2\rho^\Sigma V r(\beta)/\lvert I\rvert\le2r(\beta)H(I^\bullet,\beta)\) | \(\lvert I\rvert\) cancels |
| time, half of a window at \(\beta\) | \(4\lvert I\rvert H(I,\beta)=4\tilde\Lambda r(\beta)H(I,\beta)\) | \(\lvert I\rvert\); this is the origin of \(\tilde\Lambda\) in \(CA\tilde\Lambda B_{\mathbf J}\) |
| time, strands | \(4\lvert I\rvert H(I,\beta)\), geometric series over the lengths | at most \(\tilde\Lambda r(\beta)\) |
| time, \((I,C_N)\) | \(8\varepsilon_*\) each, at most \(2(n_*+2)\) windows | none, total \(\le16\) |

* (6.13) and (6.15) follow by telescoping; the sum over the roots has the good sign.
* *Lemma 6.3.* (6.16) is correct (induction from the strands). Cauchy–Schwarz with the weights \(r(b')^{1/2}\), then \(\rho_{t_0}(b)\omega_{t_0}(b'|b)\delta(b')\le H(I^\bullet,b')\) by (6.6) and (6.11), gives
\[
\rho(Y)z(Y)^2\le\frac C{|I|}\Bigl(r(b)^{1/2}\sum_{b'\subset b}r(b')^{3/2}H(I^\bullet,b')+r(b)^2H(I,b)\Bigr).
\]
Here the length enters as \(1/|I|\le1/(\tilde\Lambda r(b))\), which gives \(C/\tilde\Lambda\). The sum over \(b\supset b'\) is a geometric series.
* All constants depend only on \(m,R\); \(\pi_{\min}\) occurs only in Lemma 6.1.

### (d) Lemmas 6.4 and 6.5: the powers

* *6.4(i), \(\kappa'=R^2\kappa\).* Case 1: (6.15) with \(A=3\kappa'\) gives \(C\kappa\Lambda=C\varepsilon_1\). Case 2: \(\upsilon^2\le12(z_1^2+z_2^2)\) and \(\bar q\le\min_e\rho(I,\beta^e)\) give \(C/\Lambda\) by Lemma 6.3. Case 3: \(16\kappa'^2\cdot2\rho^\Sigma V/(\kappa'\Lambda)\) gives \(C\kappa'\le C\varepsilon_1\) by (6.10).
* *6.4(ii).* (6.15) with \(A=2\kappa\); the other pairs by Lemma 6.3; the windows \((I,C_N)\) contribute at most \(2(n_*+2)\varepsilon_*\Lambda^{-2}\).
* *6.5(i).* With \(\Psi=(|x|-A_2)^+\) and \(\tilde\Lambda=R\) every top contributes at least \(A_2\rho(Y)\), so the power \(A_2^{-1}\) is right. The exits are controlled by the tops and \(\mathrm{fr}\). Tops which are final windows are included correctly.
* *6.5(ii).* Good windows: (6.15) with \(A=4A_2\), \(\tilde\Lambda=R\), gives \(CA_2\). For a jump \(\mathfrak B\ge4A_2^2\), so \(\sum\hat q\le CA_2^{-1}B_{\mathbf J}\); it enters a long window with the factor \(4r^2/(|\hat I||I|)=4/(R\Lambda)\), which gives \(A_2^{-1}\Lambda^{-1}\). The comparison of \(\bar q(W)/|I|\) with \(\hat q/|\hat I|\) costs \(\frac8\Lambda r(\beta)H(I,\beta)\).

### (e) The shift \(\tau\) and Lemma 6.6

* For uniform \(\tau\) a point of \(h\mathbb Z\) lies in the interior of on average at most \(4R^{\lceil k/2\rceil-k}\) of the intervals around the points \(t\) (the grid length \(R^k\tilde\Lambda r(\beta)\) divides \(R^{n_*}\) and is a multiple of \(h\)). So the mean of \(\mathfrak R_{\tilde\Lambda}(k_0)\) is at most \(CR^{-k_0/2}B_{\mathbf J}\).
* *One \(\tau\) for everything:* only two quantities restrict the choice of \(\tau\), \(\mathfrak R_R(0)\) and \(\mathfrak R_\Lambda(k_0)\). Both are non-negative, so by Markov's inequality each exceeds three times its mean with probability at most \(1/3\), and one \(\tau\) is good for both. All other estimates of Section 6 hold for every \(\tau\).
* *Dependence:* \(\tau\) depends on \(\mathbf J\) (through \(T_s\)) and on \(k_0\). It does not depend on \(s\), because \(H\) already contains the mean over \(s\). The dependence on \(\mathbf J\) is harmless: \(\varphi_J,D_J,T_s\), the set \(\mathcal E\), the sets \(\mathcal L(e),\mathcal X(e)\) and the numbers \(\mathrm{val},\mathrm{Ex}_1,\mathrm{Ex}_2\) do not involve \(\tau\), and (8.1) contains no \(\tau\). So the mean over \(\mathbf J\) in Section 8 is allowed.
* *Lemma 6.6.* (i) For given \(Y\) and \(k\) there are at most \(m(k+1)\) windows \(Q\supset Y\) with \(|I_Q|\le R^k|I_Y|\). (ii) For given \(\beta,k,t\) there are at most two windows \(W\), so \(4\mathfrak R_{\tilde\Lambda}(k_0)\) is right. For \(k=1\) one interval \(\bar I=I_Q\) can belong to two windows \(W\); this only changes the constant \(C\) in the first sum.

### (f) Lemma 6.7

* (6.19) is true, even with a smaller constant.
* The hypothesis \(R^3\varepsilon_1\le A_2/4\) is stronger than needed. (D1) uses \(|x^p(Y)|\le R^2\kappa\Lambda/R=R\varepsilon_1\le A_2/4\). (D3) uses \(|x^p(Q_*)|\le\kappa|I'|/|\hat I_*|=\varepsilon_1\le A_2/4\). (D2) uses no smallness. Section 9, step 2, satisfies the hypothesis.
* (D2): the common end point \(t'\) of \(Y,Y'\) is an end point of the interval of a top or of an exit; I checked both alternatives.
* (D3): \(Q_*\) exists, because all ranks between \(1\) and \(\operatorname{rk}\beta\) occur on the path to \(\beta\), and because \(|I'|>R^2\Lambda r(\beta)\). The inclusions \(\hat I_*\subset I'\), \(\beta_*\subset b'\) are right. If \(|I_{\hat Q}|<|I_X|\), one has \(k<\lambda\), and the sum over \(k\) gives \(\lambda A_2^{-2}+\lambda^2\), so \(C\lambda^2A_2^{-2}\) is right. Otherwise \(t\) is an end point of \(I_{\hat Q}\).
* A short window is chosen by at most two pairs, and the division into two classes is correct.

### (g) Section 7: weights, registers, admissibility, node values

* *References.* (7.1) follows from the recursion, the estimate for \(\mathcal K\) from Lemma 6.1; the windows of \(\mathcal K'\) with the same reference are disjoint, which gives (7.2). (7.3) is Lemma 6.6(ii).
* *Weights.* \(|\mathcal E(P)|\le2\cdot2R+1=n_3\), so \(\mathbb P(\mathcal L(P))\le1/12\), as Lemma 5.2 requires; the same holds for \(\mathcal L^C(W)\). (7.6) is (5.2) with \(\varepsilon=2\varepsilon_8\). (7.7): the \(k\)-windows \((K_1,b_1)\) in the proof contain \(K\), so they meet \((0,1)\) and are genuine \(k\)-windows.
* *Rules.* (R1), (R2), (R3) are consistent: \(\widetilde W^i\) is defined at most once. I checked (7.8), also for \(t_0<0\) and \(t_p>1\), and (7.9)(a),(b), (7.10), (7.12) in every combination of rules and types, including the statements which the text proves "in the same way" (exchange of \(W\) and \(V\); all definitions are symmetric in time).
* *Continuity.* \(Y_s^e(\cdot,\beta)\) is continuous by construction: one value for every \(t_i\), affine in between. \(\mathbf F_s(\cdot,c)\) is continuous, because the differences \(\ell_{W_{i+1}}-\ell^e_{W_i}\) and \(\ell_{W_{i+1}}-\ell_{W_i}\) vanish at the end points of \(I_i\).
* **Is \(\mathbf F_s\) admissible for \((J(s),k)\) for every \(s\)? No, and the text does not claim it.** The slope (7.16) contains the sums \(\sum_i(a_i-a_{i-1})x_i\) and \(\sum_iS_s^e(W_i)\) over all generations. For a single \(s\) one only knows that every term is \(O(1/\Lambda)\), and \(N\) is not bounded in terms of \(\Lambda\). In small random models (\(m=R=2\), \(N=5\), \(\Lambda=2\), \(\kappa=\mu=0.02\)) I found slopes up to \(2.4\) at points which are lost or quiet, and up to \(6.9\) at served points.
* What the proof uses instead is the duality (4.1), (4.2). At a busy final point \(w\) with \(s\in\mathcal L(W_1(w))\) the coefficient \(a_{K-1}\) of \(f'(w)\) is exactly \(0\). The remaining terms are small only after the mean over \(s\) against \(\varphi_s=v-T_s\). A conflict with \(s\notin\mathcal L(W_1(w))\) means \(s\in\mathcal X(W_1(w))\), and this is paid by \(\mathrm{Ex}_1\) (at nodes by \(\mathrm{Ex}_2\)). So the points with conflicts are treated completely.
* *Node values, Lemma 7.3.* (7.18) covers both cases of (3.1), served nodes and owned units: if \((\mathbf j,\beta)\) belongs to neither set, \(J(s)\) is bad for all (at most 6) elements of \(\mathcal E(\mathbf j,\beta)\). If all of them are lost, then \(a_s(W)=0\) or \(\mathbf R\) is small, and the values of \(Y_s^e\) at both ends of the window reduce to their truncated parts. I get \(|\mathbf F_s(t,\beta^e)-\mathbf F_s(t,\beta)|\le(24+8\varepsilon_1)r(\beta)\) in general and \(\le32(\mu+\varepsilon_1)r(\beta)\) in the lost case. The case \(\mathcal E(\mathbf j,\beta)=\emptyset\) is included.

### (h) Lemmas 7.1 and 7.2: every discarded term

*Lemma 7.1* (\(\mathfrak D\) is a sum over the long windows \(W\) at nodes):

| term | bound | paid by |
|---|---|---|
| \(W\) not correcting | exactly \(0\) | |
| \(W\) dirty | \(\frac C\Lambda\rho^\Sigma(W)\) | (7.3) |
| (N), coefficient of \(N_s(W)\) | \(C(\mu+\varepsilon_8)\Lambda^{-1}V(W)\rho(W)\) | (6.10) |
| (M), coefficient of \(N_s(W)\) | \(C(\mu+\varepsilon_8)\Lambda^{-1}\rho(W)\) | \(S_L\), Lemma 6.7 |
| (N), \(W\) not loud, coefficient of \(\bar q\Delta n_s\) | \(4\bar q\lvert\upsilon\rvert\,\mathbb E\lvert\Delta n_s\rvert\) | Lemma 6.1 with 6.4(i) (mild) or 6.5(ii) (no large short window) |
| (M), or (N) and loud, coefficient of \(\bar q\Delta n_s\) | \(C\Lambda^{-1}\bar q\,\mathbb E\lvert\Delta n_s\rvert\) | Lemma 6.1 with \(\Lambda^{-1}S_L\) |

These cases are exhaustive by (7.12), and each \(W\) is the second window of at most one \(L\)-pair.

*Lemma 7.2* (the four terms of (7.16)):

* *First term.* Quiet points: \(4\kappa B_{\mathbf J}\). Busy points: \(0\) on \(\mathcal L\), \(4\,\mathrm{val}\) without conflict, \(4\,\mathrm{Ex}_1\) on \(\mathcal X\).
* *Second term.* It is \(0\), since \(T_s(\cdot,C_N)=0\) and \(\mathbb E(1-a_s)=0\).
* *Third term.* Only quiet windows contribute, and the step to \(\Sigma_3\) is right. Lemma 5.1 is applied to the forest \(\mathcal P^\circ\) with \(N=N_s(P)\), \(\lambda=\lambda_s(P)\); its hypothesis holds by definition, and \(\sum_P\mathbb E|\lambda_s(P)|\le\sum_w\rho(w)\), because every final \(w\) is counted for exactly one \(P\). This gives \(24\Lambda^{-1}+8\Lambda^{-1}\) and the Cauchy–Schwarz term from Lemmas 6.4(ii) and 6.1.
* *Fourth term.* It is exactly \(-\mathfrak D\).
* (7.17) needs that \(v\) does not depend on \(s\). This is true, \(v\) belongs to \(y_l\).

*(7.20):* served nodes give \(C\,\mathrm{val}\), exceptional ones \(C\,\mathrm{Ex}_2\), completely lost ones \(C(\mu+\varepsilon_1)\mathbb E\,m_{J(s)}\).

### (i) Section 8: the main term, \(c_0\), and the search for a circle

* *Where \(c_0\delta\) comes from.* The only lower bound is \(y_l(f)\ge\delta\). All weights have mean one, so \(\mathbb E\mathbf F_s=f\) exactly and \(\delta\le\mathbb E\,y_l(\mathbf F_s)\). The terms that are not small are at most \(C_3\,\mathbb E\,\mathrm{val}_{J(s)}\). So \(\delta\le C_3\,\mathbb E\,\mathrm{val}\) up to errors which are at most \(\delta/4\).
* *Is the main term lost by weights with mean value zero? No.* Mean zero have only the differences \(1-a_s\), \(a_s-a_s'\), \(A_s-a_s\) and \(S_s^e\). They are paired with \(\varphi_s=v-T_s\), the part \(v\) drops out exactly, and only the pairing with \(N_s\) remains. The main term is \(a_{K-1}f'(w)\varphi_s(w)\) at served points; it is not discarded but bounded by \(\mathrm{val}\).
* *Error terms.* After the mean over \(\mathbf J\): \(\delta\le C_3(c_0\delta+(6m_2\gamma_>+\mathrm{err})B)\). (4.8) is used for each \(w\) and each \((t,\beta,e,e')\) with a function of \(J\) only, as required.
* With Section 9, \(\mathrm{err}\le7\delta/(100C_3B_k)\) (six terms of this size, so 7 is safe), and \(6m_2\gamma_>\le6\delta/(100C_3B_k)\). The total is at most \(13\delta/100<\delta/4\), so (8.3) holds.
* *No circle.* \(C_3=C_3(m,R)\). \(B=C/\eta\) uses only \(c_0\le1\). Then \(c_0=\min(1,1/(4C_3))\), then \(c_1\), then \(\eta_j\). For each \(k\) in turn: \(\pi_{\min}(k)\) from the earlier groups, \(A_2,k_0\), \(\varepsilon_1\), \(\lambda_k\), \(\varepsilon_8=\Lambda_k^{-1/4}\), \(\kappa_k\), \(\mu_k\), \(\gamma_k\), \(I_k,\pi_k\). At the end \(q\), \(N'\), \(n_*\). The later groups enter group \(k\) only through \(\gamma_>\), which step 5 makes small for all earlier \(k\) in advance. Nothing depends on \(N,N',h,n_*\) or on the system.

### (j) Tests by computer

I wrote an independent implementation of the model, the flows, all windows, statuses, potentials, references, weights, registers, \(\mathbf F_s\) and the node values. This is evidence, not proof (floating point).

| test | instances | result |
|---|---|---|
| Section 6, \(m,R\in\{2,3\}\), \(N\le5\), \(N'\le11\), \(\lambda\le4\) | 770 | all identities hold; largest quotient of the left side and the right side with \(C=1\): (6.12) 0.11, (6.15) 0.30, Lemma 6.1 0.02, Lemma 6.3 0.008, Lemma 6.4 0.02, Lemma 6.5 0.07, Lemma 6.7 0.001; no growth in \(N,N',\lambda,n_*\) |
| Section 7, random and structured data, \(N\le7\), \(N'\le10\), \(\lambda\le3\) | 1680 | (7.1), (7.6) to (7.12), both formulas in Lemma 7.1, \(\mathbb E\mathbf F_s=f\), continuity, (7.16), the decomposition in Lemma 7.2, (7.18), Lemma 7.3 and an explicit form of (8.1) hold in all cases; all rules R1, R2, R3 and both frozen types occur |
| Section 7 with extremal functionals \(y\) from a linear program | 102 | the same assertions hold; \(y(f)\le0.04\cdot\)(explicit right side of (8.1)) |

*The main inequality itself.* For given \(f\), \(\|f\|\le1\), and given lost sets a linear program finds the largest \(c\) for which there are functions \(\mathbf F_s\) with (3.1) and with \(\mathbb E\mathbf F_s=cf\) up to a small error. At served places I allowed a constant \(K\ge1\) in place of \(1\); this can only make \(c\) larger. Every start window and every unit loses exactly one label, so \(\mathbb P(\mathcal L(e))=1/|\mathcal S|\). This is much more than the text allows: (4.7) says \(\mathbb P(\mathcal L(e))\le1/(12n_3)\). One busy point with \(|f'|=1\) already forces \(c\le c_{\mathrm{pt}}:=(K(|\mathcal S|-1)+\eta)/|\mathcal S|+\text{error}\).

* *Random search.* Random \(f\) and random lost labels with \(|\mathcal S|=2\), then a local or alternating search for a smaller \(c\); \(N\le6\), 328 runs. The number \(c\) never fell below the bound that one point or one node gives.
* *A structured example.* \(N=1\), two strands with \(f(\cdot,c')=-f(\cdot,c)\), one to three generations of start windows. Label \(0\) is lost where \(f(\cdot,c)\) increases, label \(1\) where it decreases. For \(|\mathcal S|=2\), \(K=2\) and two generations I got \(c=0.405,\ 0.203,\ 0.101\) for \(\eta=0.1,\ 0.05,\ 0.025\) (error \(\eta/5\)), while \(c_{\mathrm{pt}}\) is about \(1\). So \(c\) is proportional to \(\eta\). In all series every additional generation made \(c\) smaller.
* *The same example with a third label* (\(|\mathcal S|=3\), \(K=3\)), which is not lost at the start of the search: \(c=2.21,\ 2.18,\ 2.16\), exactly the bound from one point (the maximal slope is \(0.93\)). In all tests with \(|\mathcal S|=3\) the number \(c\) was at least \(0.78\), and no additional generation made it smaller.

The loss with two labels can be seen by hand. \(\mathbf F_0\) can follow only the decreasing parts of \(f(\cdot,c)\) and the increasing parts of \(f(\cdot,c')\). So its values on the two strands drift apart, and the bound at the node in (3.1) allows this only for \(c\le C(f)(\eta+\text{error})\). This needs \(\mathbb P(\mathcal L)=\frac12\). If \(\mathbb P(\mathcal L)<\frac12\), there is always a weight that vanishes on \(\mathcal L\), has mean one and gives the median of \(n\), whatever \(\mathcal L\) is; this is the idea of Lemma 5.2. So the example does not contradict the text. It shows that this way of proof needs a bound for \(\mathbb P(\mathcal L(e))\) below \(\frac12\), and the text has one in (4.7).

*What I withdraw.* The first version of this report said here that more scales cost nothing beyond the trivial loss, and that the experiment sees the structure which the proof uses. At that time I had only the random search. The first statement is false for \(|\mathcal S|=2\), and the tests do not support the second one. All these tests are weak evidence for the main inequality: the models are small, the search is local, and the parameters are far from Section 9 (there \(\kappa\) and \(\mu\) are much smaller than \(\eta\); in the structured example \(\kappa\approx\frac18>\eta\)).

## 5. Second derivation of the most critical step

The most critical step is the bound for \(\mathfrak D\) (Lemma 7.1). Only there quantities of full size \(r(\beta)\) are summed over all generations, and only cancellation and energy make the sum small. I derived it again in another order, with a different proof of the energy estimate.

**Step 1 (exact algebra).** For \(W=(I,\beta)\) let \(N=N_s(W)\), \(N^e=N_s(I,\beta^e)\), \(d=\bar q(W)\Delta n_s(W)\). From (6.5) and \(N^1+N^2=N\) we get \(N^1=\bar w_1N+d\), \(N^2=\bar w_2N-d\). Hence
\[
\sum_eS^e_sN^e=(\bar w_1S_s^1+\bar w_2S_s^2)\,N+(S_s^1-S_s^2)\,d .
\]
Since \(\sigma^1-\sigma^2=1\) and \(\bar w_1\sigma^1+\bar w_2\sigma^2=\bar w_1-w_1\), a clean correcting window satisfies:

* case (N): \(|I|(S^1_s-S^2_s)=[\phi_s]_I\) and \(|I|(\bar w_1S_s^1+\bar w_2S_s^2)=[(\bar w_1-w_1)\phi_s]_I\);
* case (M): \(|I|(S_s^1-S_s^2)=\phi_s(t_i)-\phi_s'-(a_s'-a_s)u(t_{i-1})\), and \(|I|(\bar w_1S^1_s+\bar w_2S^2_s)\) is the same combination with the additional factors \(\bar w_1-w_1(t_i)\), \(\bar w_1-w_1(t_j)\), \(\bar w_1-w_1(t_{i-1})\).

So the flow through the whole node sees the registers only through the change of the weights in time, and the difference of the two flows sees the scalar register \(Y_s^1-Y_s^2\).

**Step 2 (first part).** \(\phi_s,\phi_s',a_s'-a_s\) are combinations of mean-zero differences of weights which all belong to the reference \(Q\). By (5.2) and \(|\mathrm{tr}(u)|\le\mu r\) their pairing with \(N\) is at most \((4\mu+28\varepsilon_8)r\rho(W)\). The remaining factor is \(V(W)\) in case (N), summable by (6.10), and \(1\) in case (M), where \(W\) belongs to an \(L\)-pair.

**Step 3 (second part).** Lemma 6.1 gives \(\sum\bar q\,\mathbb E|\Delta n_s|^2\le2\pi_{\min}^{-2}B_{\mathbf J}\). By Cauchy–Schwarz it suffices that \(\sum\bar q\xi_W^2\) is small, where \(\xi_W=4|\upsilon(W)|\) or \(C/\Lambda\). (I also tried summation by parts in time over the windows at one node. It gives only \(O(B_{\mathbf J})\) without a small factor, so it does not replace the energy.)

**Step 4 (energy by stopping times instead of the functions \(\Phi_A\)).** Let \(\mathcal Q\) be a skeleton with \(|x|\le A\) at the roots, and let \(\overline{\mathcal Q}\) be the union of \(\mathcal Q\) and the set of final windows. For \(Q\in\mathcal Q\), not final, let \(\mathrm{lin}(Q)=\sum_{E\in\mathrm{ends}(Q)}\rho(E)(x(E)-x(Q))\). The computation in Lemma 6.2 gives \(\sum_Q|\mathrm{lin}(Q)|\le C\tilde\Lambda B_{\mathbf J}\).

Call \(E\in\overline{\mathcal Q}\) *high* if there is \(Q_1\in\overline{\mathcal Q}\), \(Q_1\supset E\), with \(|x(Q_1)|\ge2A\) and \(|x|>A\) at all elements of \(\overline{\mathcal Q}\) from \(E\) up to \(Q_1\). A *top* is a high element whose predecessor is not high; then \(|x|\ge2A\) at the top. An *exit* is an element that is not high and has a high predecessor; there \(|x|\le A\). Elements that are not high have \(|x|<2A\). Let \(\Psi=(|x|-A)^+\). By convexity \(\sum_E\rho(E)\Psi(x(E))-\rho(Q)\Psi(x(Q))\ge-|\mathrm{lin}(Q)|\) for every \(Q\). I sum over all \(Q\) and subtract the high ones; \(\Psi=0\) at roots and exits, so
\[
\sum_{E\text{ top}}\rho(E)\Psi(x(E))\le\sum_w\rho(w)\Psi(x(w))+\sum_Q|\mathrm{lin}(Q)|\le C\tilde\Lambda B_{\mathbf J}.\tag{S1}
\]
As \(\Psi\ge\frac12|x|\ge A\) at the tops, \(\sum_{\text{tops}}\rho(E)|x(E)|\) and \(A\sum_{\text{tops}}\rho(E)\) are at most \(C\tilde\Lambda B_{\mathbf J}\).

Now let \(Q\) be not high and not final. I expand \((x(E)-x(Q))^2=x(E)^2-x(Q)^2-2x(Q)(x(E)-x(Q))\) for the ends \(E\) that are not high, and use \(\sum_{E\text{ not high}}\rho(E)(x(E)-x(Q))=\mathrm{lin}(Q)-\sum_{E\text{ top}}\rho(E)(x(E)-x(Q))\) and \(\sum_{E\text{ not high}}\rho(E)\ge\rho(Q)-\sum_{E\text{ top}}\rho(E)\). The squares telescope (roots and exits have the good sign; at final windows that are not high \(x^2\le2A\)), and
\[
\sum_{Q\text{ not high}}\ \sum_{E\text{ not high}}\rho(E)(x(E)-x(Q))^2\le2A\sum_w\rho(w)+4A\sum_Q|\mathrm{lin}(Q)|+\sum_{E\text{ top}}\rho(E)\bigl(4A|x(E)|+12A^2\bigr)\le CA\tilde\Lambda B_{\mathbf J}.\tag{S2}
\]
Every pair with \(|x(Q)|,|x(E)|\le A\) is contained in the left side. So (S2) replaces (6.15) in Lemma 6.4 (\(A=3R^2\kappa\) and \(A=2\kappa\), \(\tilde\Lambda=\Lambda\)) and for the good windows of Lemma 6.5(ii) (\(A=4A_2\), \(\tilde\Lambda=R\)). (S1) with \(2A_2\) in place of \(A\) gives the bound \(CA_2^{-1}B_{\mathbf J}\) for the jumps. The condition at the roots holds by the choice of \(n_*\) in Section 9. The powers of \(\varepsilon_1,A_2,\Lambda\) are the same as in the text.

**Step 5.** With Lemma 6.7 for the pairs with a loud window, \(\sum\bar q\xi_W^2\le C(\varepsilon_1+A_2+\lambda^2A_2^{-2}\Lambda^{-1})B_{\mathbf J}\), and Lemma 7.1 follows as stated. (I also checked (S1) and (S2), with the explicit constants in front of the sums, on 1397 numerical examples.)

## 6. General points

* *Constant used before it is chosen, forbidden dependence:* none found; the order is in (i).
* *Unstated smallness:* only E2. The conditions \(R^3\varepsilon_1\le A_2/4\), \(\mu\le\frac12\), \(n_*\ge\lambda\), \(N'\ge N+1\) are stated in the text.
* *Sentences stronger than the proof:* none in Sections 6 to 8.
* *Quoted results:* Sections 6 to 8 quote nothing from [T]. Section 9 quotes [T, Lemmas 2.2 and 2.3]; the quotations agree with [T].
* *Lemmas from the part of the other auditor:* Sections 6 to 8 use (1.1), (1.2), (1.6), the definitions in 2.1 to 2.4, (4.1), (4.2), \(T_J(\cdot,C_N)=0\) from (4.3), (4.7), (4.8), (4.9), (5.1), (5.2) and Lemmas 5.1 and 5.2, always with the stated hypotheses: see (g), (h), (i). Lemma 4.1 is applied to \(J=J(s)\) with arbitrary node values, as it allows.
* *Notation:* \(P\) (potential and quiet window), \(Q\) (window and the function \(ab/(a+b)\)), \(V\) (window and variation of the weights), \(\lambda\) and \(\lambda_s(P)\) have two meanings each. This is a burden for the reader but nowhere ambiguous.

## 7. Limits of this audit

I checked by hand, not with a proof assistant. The numerical tests use floating point and small models, and cannot reach the parameter range of Section 9. I did not look for or read any report of other AI agents who had checked drafts of the text for the author. The programs (`model.py`, `gen.py`, `test6.py`, `test7*.py`, `lp.py`, `testlp.py`, `explore*.py`, `adv.py`, `drift.py`, `drift3.py`, `second.py`, `adm.py`, `adm2.py`) are in `checks/lipschitz-interval-cantor-audit-b`.
