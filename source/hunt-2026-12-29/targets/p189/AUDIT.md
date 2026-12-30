*Written by an independent AI agent (Grok Bot using Grok Build) about the text in `RESULT.md` of this folder (sha256 of the original file below; the published file has an additional heading with the corrections). The programs are in `checks/`. No human has checked the proof or this report.*

# Audit of the note on Problem 189 (random discrete NLS in dimension one)

**Object.** `RESULT.md`, sha256 `1ce744f0bd0b57414ff9488b6833f6d73e7eb8d0f3d8411340e07dccb4e313dc`.
**Date.** 30 December 2026.
**How I worked.** Three complete line-by-line passes, and a fourth reading to check Section 3 of this report. Every estimate was derived again by hand. The exact identities were tested numerically. The literature was read from open sources. Sections 1–10 were written before I opened the author's own notes or any other report on this note. Later changes in them: one correction in F2 (the times of [WZ] are shorter, not longer, than those of Theorem 2) and a few phrases in this header, in Sections 1, F1, F3, F4, F7 and 8 to 10. Section 11 was added afterwards.

## 1. Verdicts

| Statement | Verdict |
|---|---|
| Lemma 1 (almost no norm crosses a good cut) | **VALID** |
| Proposition 3 (integer combinations of eigenvalues) | **VALID** |
| Lemma 2 (localization in finite volume) | **VALID** |
| Lemma 3 (good cuts are frequent) | **VALID** |
| Lemma 4 (choice of the parameters) | **VALID** |
| Theorem 1 | **VALID** |
| Corollary 1 | **VALID** |
| Theorem 2 | **VALID** |
| Corollary 2 | **VALID** |
| The note as a whole | **VALID WITH MINOR FIXES** |

I found no mathematical error, no gap and no hidden hypothesis. No statement and no argument has to be changed. (Two definitions in Section 5 of the note need a half-line addition, see Section 11.1.) The fixes concern credit and the description of what was known. F1 and F2 below must be repaired before the note is shown to anyone outside; F3–F6 are short corrections of wording; F7 is editorial.

## 2. Findings

### F1. Earlier work on the small denominators is not cited

*Place.* "Method, and what is new" (Section 0), Proposition 3, "What is due to others" (Section 7).

*What is wrong.* The note says that Proposition 3 and its proof are new "as far as I could find" and cites only the Minami estimate. The question has been asked in print since 2008, at first because of equation (0.1), and there are partial results.

- Aizenman–Warzel [AW, p. 3] ask for the probability that \(|E-\sum_j m_jE_j|\) "is small for some integer sequences \(\{m_j\}\). Questions of this kind are of relevance for the non-linear extension of the Schrödinger evolution". Their Theorem 3.1 needs eigenfunctions with sufficiently different profiles; after it: "Regrettably, the results presented here do not address the corresponding question for eigenvalues with overlapping eigenfunctions."
- Fishman–Krivolapov–Soffer [FKS-lc, Theorem 7]: for \(f=\sum_{k\le R}c_kE_{i_k}\), \(c_k\in\mathbb Z\), a mean of \(|f|^{-s}\) over a set of realizations of measure \(1-\delta\) is at most \(D_\delta\). The constant does not depend on the volume, but its dependence on \(\delta\) is not given, so no union bound over many \(k\) is possible.
- The same authors in [FKS09]: the bound they need is Conjecture 3 and Corollary 4 (conditional). After Conjecture 3: "It is not known how to prove that for the Anderson model the profiles of the wave functions are distinct and how to quantify this." Section 8(6) asks for a rigorous proof. The review [FKS12, end of Section 3.3] repeats that control "in the probabilistic sense of the linear combinations of the eigenvalues" is missing.
- Klopp [Kl, Lemma 2.4(2)], two eigenvalues, dimension one: if \(\nabla(E_j-E_k)\) is very small, then "the random variables must satisfy at least \(cL^\beta\) distinct conditions", which has small probability. This is the idea of Step 2 for \(q=2\).
- Liu–Wang [LW, Theorems 2.1 and 2.5]: lower bounds for integer combinations that contain finitely many eigenvalues with far separated eigenfunctions, by the Minami estimate and one-site variation. This is the idea of Step 1.
- De Roeck–Huveneers–Prośniak [DHP, Theorem 5]: \(\mathbb P(\min|\sum_k\sigma_k\nu_k|\le\epsilon)\le C_m|I|^m\epsilon^{1/(2m(m+1))}\), where \(\nu_k^2\) are Anderson eigenvalues. On p. 4 they say that the problem "goes beyond Minami estimates" and that their method "would thus not have worked if we had considered the nonlinear Schrödinger equation". (They shift all \(V_x\) by one constant; this does not change \(\sum k_iE_i\) when \(\sum k_i=0\).)

*How serious.* The proofs are not affected. The claim of novelty in its present form is not acceptable. For the value of the note the effect is positive: Proposition 3 is a quantitative answer (with a small power of \(\kappa\), in dimension one) to a question which these authors call open.

*Corrected text* (for Section 7, and in shorter form for Section 0):

> The question how often an integer combination of eigenvalues of the Anderson model is small was raised by Aizenman and Warzel [AW, p. 3] and by Fishman, Krivolapov and Soffer [FKS-lc], in both cases because of equation (0.1). [AW, Theorem 3.1] treats eigenvalues whose eigenfunctions have sufficiently different profiles. [FKS-lc, Theorem 7] bounds a fractional moment of \(1/|\sum c_kE_{i_k}|\) outside a set of probability \(\delta\), with a constant whose dependence on \(\delta\) is not specified. In [FKS09] the bound that is needed is a conjecture (Conjecture 3, Corollary 4) and is named as an open problem. For two eigenvalues the idea of Step 2 (a small gradient forces many independent conditions on the potential) is due to Klopp [Kl, Lemma 2.4(2)]. The Minami estimate together with the variation of one site (Steps 0 and 1) was used by Liu and Wang [LW, Theorems 2.1, 2.5] for combinations of finitely many eigenvalues with far separated eigenfunctions. De Roeck, Huveneers and Prośniak [DHP, Theorem 5] treat integer combinations of the square roots of the eigenvalues, by a method which, as they remark, does not apply to the Schrödinger equation. New in Proposition 3 is that all integer combinations of the eigenvalues themselves are treated, with an explicit dependence on \(m\) and \(n\); new in the proof, as far as I could find, is the recursion (3.3)–(3.4) with its stages, which replaces Klopp's argument for two eigenvalues.

### F2. Theorem 2 is not compared with known long-time results

*Place.* Text after Theorem 2; Section 7.

*What is wrong.* Bounds of the same form are known when the *hopping is small too*. With \(\epsilon\) = hopping + nonlinearity: Wang–Zhang [WZ, Theorem 1.1], times \(\epsilon^{-A}\) for every \(A\) (powers, so shorter than in Theorem 2); Cong–Shi–Zhang [CSZ, Theorem 1.2], times \(\exp(c|\ln\epsilon|^2/\ln|\ln\epsilon|)\) (in higher dimension Cong–Shi–Wu 2024, reported in [MSWZ, p. 2]); Mi–Sun–Wang–Zhao [MSWZ, Theorem 1.1], the same times for the second moment. The times in [CSZ] and [MSWZ] are longer than \(\exp(c(\log\frac1s)^{4/3})\). Wang and Zhang explain [WZ, p. 2] that they need small hopping because of the small denominators: with the basis of eigenfunctions they "would have needed precise information on how the eigenfunctions vary as the potential varies". Proposition 3 supplies, in dimension one, the lower bound for the denominators that was missing there. At *fixed* hopping, [CSZ, p. 3] and [MSWZ, Section 1.3] report for (0.1) only times of order \(\lambda^{-2}\) (Fishman–Krivolapov–Soffer 2008), and [FKS09] is only partly rigorous. For a Klein–Gordon chain with fixed hopping see [DHP].

[MSWZ, Section 1.3] (16 December 2026) calls the case of fixed hopping "a more challenging problem", says that the method of [DHP] "does not directly extend to the nonlinear Schrödinger equation", and announces work on it. Theorem 2 treats exactly this case in dimension one.

*How serious.* No effect on correctness. Without the comparison a reader will think either that the author does not know these papers or that the result is known.

*Corrected text* (after Theorem 2):

> When the hopping tends to 0 together with \(\lambda\), localization for long finite times is known. Let \(\epsilon\) be the sum of both parameters. The times are \(\epsilon^{-A}\) for every \(A\) in [WZ, Theorem 1.1], and \(\exp(c|\ln\epsilon|^2/\ln|\ln\epsilon|)\), which is longer than in Theorem 2, in [CSZ, Theorem 1.2] and, for the second moment, in [MSWZ, Theorem 1.1]. For fixed hopping the rigorous result known to me for (0.1) reaches times of order \(\lambda^{-2}\) (Fishman, Krivolapov and Soffer 2008, quoted here from [CSZ, p. 3] and [MSWZ, Section 1.3]). In [MSWZ, Section 1.3] the case of fixed hopping is named as an open problem. Theorem 2 treats it in dimension one. It controls the norm outside a ball, not the second moment.

### F3. Credit for the perturbative scheme is incomplete

*Place.* "What is due to others", first sentence.

*What is wrong.* The credit to [DGHH] is right: the antisymmetry of Step 4 is [DGHH, Section 4.2, Lemma 3], the two cuts are in [DGHH, Section 6.1]. But [DGHH, Section 4] itself follows Huveneers [Huv] and [DHP]. In [DHP, Sections 4.1–4.2] the scheme and the antisymmetry are used *in the basis of eigenmodes of a chain with fixed linear hopping*, which is the situation of Lemma 1; [Huv, Section 5.1] describes this heuristically.

*How serious.* Minor, but it must be corrected, since "with linear hopping" is the point of the note.

*Corrected text:* after "are taken from [DGHH]" insert

> ; the scheme goes back to [Huv], and it was carried out in the basis of the eigenmodes of a chain with fixed linear hopping (Klein–Gordon, small anharmonicity) in [DHP, Sections 4.1–4.2].

The claim that the *centres of eigenfunctions as position of modes in the current* are new is, as far as I can see, right: the current in [DHP] is defined in real space. (Refined in Section 11.2.)

### F4. Section 7, first item under "Not settled", omits the known case of large data

*Place.* "It is not proved that the maximum stays bounded away from 0".

*What is wrong.* For large data it is known, and elementary: Kopidakis–Komineas–Flach–Aubry [KKFA, p. 2] (cubic case; the paper is on the sheet). In the notation of the note, with \(\varepsilon=1\): \(\mathcal H(u)=\langle u,Hu\rangle+\frac{\lambda}{p+1}\sum_x|u(x)|^{2p+2}\) is conserved, so \(\bigl|\mathcal H(u(0))/\nu-\langle u,Hu\rangle/\nu\bigr|\le\frac{|\lambda|}{p+1}M(t)^p\), hence

\[ M(t)^p\ \ge\ \frac{p+1}{|\lambda|}\ \operatorname{dist}\Bigl(\tfrac{\mathcal H(u(0))}{\nu},\,[\inf\sigma(H),\sup\sigma(H)]\Bigr)\qquad\text{for all }t . \]

*How serious.* Minor. But the reader should know that Theorem 1 gives something new exactly for the data for which this distance is 0.

*Corrected text:*

> For data whose energy per norm lies outside the convex hull of the spectrum of \(H\) (for example a single site with a large amplitude) conservation of norm and energy keeps the maximum away from 0 for all times [KKFA]. For all other data this is not proved, and Theorem 1 is a statement about how fast the maximum can decay, if it decays.

### F5. "This is a finite-time answer to question (1.4)"

*Place.* Text after Theorem 2. *Wrong:* question (1.4) asks for one radius for all times and does not assume that \(\lambda\) is small. Section 7 says this correctly; the sentence in Section 0 is stronger than what is proved. *Minor.* *Corrected text:* "This is a finite-time version, for small \(\lambda\) and with a radius that grows like \((\log\frac1{|\lambda|})^{5/3}\), of what question (1.4) of Bourgain and Wang asks."

### F6. Comparison with [DGHH]

*Place.* Section 0 ("a chain without linear hopping") and Section 7, first item.

(a) The model of [DGHH, (2.3)] has random on-site terms and a *quartic nearest-neighbour coupling* \(\frac g4|\psi_x-\psi_{x+1}|^4\). It is not (0.1) with \(\varepsilon=0\), which is trivial (\(|u(x,t)|\) is constant). *Corrected text:* "for a chain in which neighbours are coupled by a quartic term and not by linear hopping". Minor.

(b) [DGHH, Theorem 1] also says that \(t^*\) has finite moments of all orders; the note says that \(t^*\) "is not estimated". For a *deterministic* datum the same holds here with the proof as it stands. In the main step the potential enters only through "\(\mathcal B_j\) does not occur"; all other conditions "\(j\) large" are deterministic, say \(j\ge j_0(u(0),\lambda,p,\varepsilon,\rho)\). So \(t^*=T_J\) with \(J=\max(\{j_0\}\cup\{j+1:\mathcal B_j\text{ occurs}\})\) is admissible (up to the time unit), \(\mathbb P(J>j)\le\sum_{i\ge j}2(2T_i^4+1)2^{-s_i}\) for \(j\ge j_0\), \(\log T_i=O(i^{4/3})\), \(s_i\ge2^i/(50n_i)\), and therefore \(\mathbb E\,(t^*)^q\le T_{j_0}^q+\sum_{j\ge j_0}T_{j+1}^q\,\mathbb P(J>j)<\infty\) for all \(q\). Optional addition.

### F7. Editorial points (none affects correctness)

1. The note refers to a file LIT.md, which is not in the folder that was given to me. The reader cannot check the literature search.
2. Notation is used twice: \(\mathcal B_j\) (boundary terms in Lemma 1; events in Section 5), \(D\) (constant \(2B+3\); functional \(D(u)\)) next to the event \(\mathcal D\), \(\mathcal N_j\) (sets of modes) and \(\mathcal N\) (net), \(x_0\) and \(l\) (Sections 3 and 5).
3. Proof of Theorem 2: two cuts are used, so the probability is at least \(1-2\exp(-c_1(\log\frac1s)^{2/3})\); say that the factor 2 is absorbed by a smaller \(c\).
4. Section 7: potentials with *unbounded support* (for example Gaussian) are not covered either.
5. The title and the last sentence of Theorem 1 ("the maximum decays more slowly than every power of \(t\)") can be read as a statement that it decays. Better: "does not decay as fast as any power".
6. Optional: a remark why Step 1 alone does not prove Proposition 3; Section 5, item 1 below gives an exact example.

## 3. What was verified, step by step

**Lemma 1.** (2.1), (2.2) with the end terms: \(2\,\mathrm{Im}(\bar u(b+R+1)u(b+R))+2\,\mathrm{Im}(\bar u_{\mathsf R}(b+R)u(b+R+1))=2\,\mathrm{Im}(\bar u(b+R+1)u_{\mathsf L}(b+R))\), and \(|\mathcal E_0|\le4n^{1/2}\nu\theta\). The sharp cut in the mode sum is harmless: in \(J\) every term contains one factor with centre \(>b\) and one with centre \(\le b\). The terms \(e_i\) are not small for modes near the ends of the box, but they are used only in \(\mathcal E_0\) and for \(i\in\mathcal N_K\), where \(|b\pm R-x_i|>2r\). (2.3)–(2.5) hold. In (2.6) the true powers are \(n^{p+5/2}\) and \(n^{p+3/2}\), so the stated ones are correct. Only vectors \(\alpha-\beta\) with sum zero and \(|\alpha-\beta|_1\le2q_j\le2pK+2=m\) occur. Swap: \(J_j^*=-J_j\Rightarrow(J_j)_{\alpha\alpha}=0\); \(U_j^*=U_j\) because both the numerator and \(f_{\alpha-\beta}\) change sign; \(J_{j+1}^*=-J_{j+1}\); the truncation to near modes respects the swap. \((-i)(-i)=-1\) gives (2.10); (2.11) telescopes. \(\Gamma A^{2p}=\varpi\); boundary terms \(2\cdot2n^2\mu\varpi\); \(|J_{K+1}|\le2|\lambda|n^{p+3}\mu\varpi^K\); the four error terms add up to at most \(16(p+1)^2(1+|\lambda|)(1+\nu)Kn^{p+3}\theta\).

**Proposition 3.** The three events exhaust the event in question. *Step 0:* intervals of length \(2\kappa_2\), at most \(2D/\kappa_2+3\) of them, each with probability at most \(2\rho_0^2\kappa_2^2n^2\). *Step 1:* gaps stay \(\ge\kappa_2/2\) on \(|s-s_0|\le\eta\), \(|\partial_s^2f_k|\le4m/\kappa_2\), \(|\partial_sf_k|\ge\kappa_1/2\), \(|Z|\le Cm\kappa^{1/2-1/(16m)}\); the union over \((2n+1)^mn\) choices is paid by \(\log\frac1\kappa\ge C_Wm\log n\). *Vectors with sum zero* are fully covered. In fact \(\sum_x\alpha^{(k)}(x)=\sum_ik_i\), so \(\mathcal H\) contains *only* vectors with sum zero (\(n\kappa_1<1\)); vectors with any other sum are in \(\mathcal D\). Repeated entries (\(|k_i|>1\)) play no role. *\(q=1\)* cannot occur in \(\mathcal H\) and is covered by \(\mathcal D\). *Step 2:* (3.3), (3.4); the induction on \(\{y+j,\dots,y+2q-1-j\}\), which leaves exactly two points for \(j=q-1\); Lagrange coefficients \(\le(D/\kappa_2)^{q-1}\); (3.6); inverse transfer matrices of norm \(\le D\); the contradiction needs \(2nD^{2m+2l}<\kappa^{-1/8}\), which follows from \(\log\frac1\kappa\ge C_W(m^3+\log n)\); \(x_0+l\le n\) from \(n\ge C_Wm^3\), after the reflection if necessary; \(\lfloor l/(2q)\rfloor\ge N_0\). *Step 3:* \(\beta_j^\vartheta(x),\gamma_j^\vartheta(x)\) depend on \(V_{x_0},\dots,V_{x-1}\) only; the net replaces the true \(\vartheta\), which depends on all of \(V\), by finitely many deterministic values, so there is no circularity; \(|\beta'|\ge\kappa_1/(2\kappa_2)\); the constant in (3.7) is \(\frac52B^2+1\le4B^2\); successive conditioning is right because the event at \(z_{s'}\), \(s'<s\), depends on \(V_x\), \(x\le z_{s'}<z_s\); \(\kappa_1^{-3m}\kappa_1^{4m}=\kappa_1^m\) and \(e^{C_3m^4}\kappa_1^{m/2}\le1\).

**Lemma 2.** The coordinates \((E,\xi)\) are defined off a null set and give a bijection (over all \(i\)); \(|\det\mathcal J|=\varphi(c)^{-2}\); order of integration and the numbers of factors \(T_1^{y-c-1}\), \(T_0^{n-y}\), \(T_0^{c-1}\) are right, also for \(c=1\), \(y=n\), \(y=c+1\); \(U\) is unitary; \(\lfloor(d-1)/2\rfloor\ge(d-2)/2\). The source treats \([-L,L]\) and the point 0, as the note says; its Lemma 4.7 is used within its hypotheses.

**Lemma 3.** (L): \(n^2\cdot C_1e^{-gr}n^{1/2}\theta^{-1}\le C_1n^{5/2}\theta\). (N): \(n\ge\frac8gK^5\gg m^3\); \(m^3\le64p^3c_0^3\log\frac1\mu\); \(C_W\) is fixed before \(c_0\), so there is no circularity.

**Lemma 4.** \(\varpi\le\mu^{p-3/8}\); exponents \(\frac{5K}8-\frac K4=\frac{3K}8\) and \(K-\frac K4=\frac{3K}4\); the first term \(\mu^{p+9/16}\) is the largest one. \(\frac12\mu^{p+1/2}\le\frac14\mu\) for \(\mu\le\frac14\).

**Theorem 1.** \(\Omega_0\) is a countable intersection over \(p\) and does not involve \(\lambda\) or \(u(0)\). Shell: \(3L\le X\le T^4\), \(|u|^2\le5\nu/T<\mu^2\). Times: \(M_X\le\mu\) on \([t_1,t_2]\). Cuts: the boxes are disjoint, contained in \([-X,X]\) because \(|x^*|<X-L/2\) and \(l+R\le L/2\), and \(x^*\) lies strictly between them. The formula for \(D(u)\) is right; \(D(u(t_1))\ge\mu\), \(D(u(t_2))\le(2l+2R+1)\mu^2\le\mu/8\), against \(\mu/2\) from Lemma 4. The exponent: \(\log T_j\asymp j^{4/3}\), \(\log\frac1{\mu_j}\asymp j\). Data without finite support are covered by the shell. **Corollary 1** is immediate.

**Theorem 2.** The scaling leaves the coefficient \(\operatorname{sgn}(\lambda)/\varepsilon\), so the constants do not depend on \(|\lambda|\); \(|v|^2\le s=\mu\) holds for all times, so no continuity argument is needed; \(b_+-R=\lfloor X\rfloor+1\), \(b_++R\le X+W\); \(s^{p+1/2}|\lambda|^{-1/p}=s^{p-1/2}\nu_0\); reflection; negative times by complex conjugation. **Corollary 2:** dyadic values \(s_j\) make the good event independent of \(\lambda\); the error is at most \((2\nu)^{p+1/2}|\lambda|^{1-1/(2p)}\to0\).

## 4. Second derivations of the two critical steps

**A. Proposition 3, Steps 2 and 3, with operators.** Let \(P_i\) be the spectral projections, \(A=\sum_ik_iP_i\), \(A_j=H^jA\), \(a_j(x)=\langle\delta_x,A_j\delta_x\rangle\), \(b_j(x)=\langle\delta_x,A_j\delta_{x+1}\rangle\).

(i) The diagonal of \(A_{j+1}=HA_j\) is \(a_{j+1}(x)=b_j(x)+b_j(x-1)+V_xa_j(x)\).

(ii) Insert \(\delta_{x+1}=\psi-V_x\delta_x\), \(\psi=H\delta_x-\delta_{x-1}\), into \(a_j(x+1)\) and use \(AH=HA\):
\[a_j(x+1)=\gamma_j-2V_x\beta_j+V_x^2a_j(x),\quad\beta_j=a_{j+1}(x)-b_j(x-1),\quad\gamma_j=a_{j+2}(x)-2b_{j+1}(x-1)+a_j(x-1).\]
Here \(\beta_j=b_j(x)+V_xa_j(x)\) by (i). So (i) and (ii) are (3.4) and (3.3), and they hold without any formula for eigenvectors.

(iii) If \(|\nabla f_k|\le\kappa_1\), then \(a_0\) is tiny everywhere. Suppose \(|a_j|\le\delta_j\) on a block. By (ii), at each site either \(|\beta_j|>\delta_j/\kappa_2\) and \(V_x=\gamma_j/(2\beta_j)+O(\kappa_2)\) is *predicted* by the past, or \(\beta_j\) is small. If no site of the block is predicted, (i) gives \(|a_{j+1}|\le\delta_{j+1}=O(\delta_j/\kappa_2)\) on the block shortened by one site on each side. A block of \(2q\) sites survives \(q-1\) such steps with two neighbouring sites left. There the diagonals of \(A,HA,\dots,H^{q-1}A\) are at most \(C^m\kappa_1^{3/4}\). With the Lagrange polynomial \(L\), \(L(H)A=k_{i_1}P_{i_1}\), whose coefficients are at most \(D^m\kappa_1^{-1/4}\), one gets \(\varphi_{i_1}^2\le D^{2m}\kappa_1^{1/2}\) at two neighbours. This contradicts the transfer matrix bound \(D^{-2l}/n\).

(iv) Count: \(3q\le3m\) real parameters (energies and two initial values per eigenvector), each needed up to \(e^{-C(m+l)}\kappa_1\), cost \(e^{O(m^4)}\kappa_1^{-3m}\). One predicted site in each of \(N_0=16m^2\) blocks gains \((C\kappa_2)^{N_0}=C^{N_0}\kappa_1^{4m}\). The product is \(e^{O(m^4)}\kappa_1^m\). The choice \(N_0=16m^2\) is what is needed to beat the net, and \(l=2mN_0\sim m^3\) is the reason for the hypothesis \(\log\frac1\kappa\gtrsim m^3\) and so for \(K\sim(\log\frac1\mu)^{1/3}\).

**B. Lemma 1 by time reversal.** Let \(\{F,G\}=-i\sum_i(\partial_{a_i}F\,\partial_{\bar a_i}G-\partial_{\bar a_i}F\,\partial_{a_i}G)\), \(H_0=\sum E_i|a_i|^2\), \(P=\frac\lambda{p+1}\sum_{x\in\Lambda}|u|^{2p+2}\). For the swap, \(\{F,G\}^*=-\{F^*,G^*\}\): the bracket of two even polynomials is odd, the bracket of an odd and an even one is even. \(N_b,H_0,P\) are even, so the current \(\{N_b,H_0+P\}=\{N_b,P\}\) is odd. The only monomials that (N) does not control are \(|a^\alpha|^2\); they are even and cannot occur in an odd polynomial. The solution \(U\) of \(\{U,H_0\}=-J\) divides an odd polynomial by the odd function \(f_{\alpha-\beta}\) and is even; the next current \(\{U,P\}\) is odd again. So there is no obstruction at any order. Each step multiplies the size by \(2q_j|\lambda|n^{p+1}\kappa^{-1}(n\mu)^p\le\varpi\approx\mu^{p-1/4}\), and \(\mu\varpi^K\) times \(T=\mu^{-K/4}\) is \(\mu^{1+K(p-1/2)}\) up to logarithms, which is much smaller than \(\mu\) for \(p\ge1\).

## 5. Attempts to break the theorems

1. **Potentials for which one-site variation fails.** Let \(V\equiv v\) and \(15\mid n+1\). With \(\varphi_i(x)=\sqrt{2/(n+1)}\sin(\pi ix/(n+1))\), \(E_i=v+2\cos(\pi i/(n+1))\), \(i'=n+1-i\), we have \(\varphi_{i'}^2=\varphi_i^2\). For \(a=\frac{n+1}5\), \(b=\frac{2(n+1)}5\), \(c=\frac{n+1}3\) and \(k=(e_a-e_{a'})-(e_b-e_{b'})-(e_c-e_{c'})\): \(|k|_1=6\), \(\sum k_i=0\), \(f_k=4(\cos\frac\pi5-\cos\frac{2\pi}5-\cos\frac\pi3)=0\) and \(\nabla f_k=\alpha^{(k)}\equiv0\). So a small denominator can vanish to second order, Step 1 cannot be enough, and \(\mathcal H\) is not empty. The mechanism of Step 2 works there: about half of the sites are determined at stage 0 (checked numerically).
2. **Double-humped states**, named as the danger in [FKS09]: \(\varphi_\pm\approx(\psi_1\pm\psi_2)/\sqrt2\) with \(\psi_1,\psi_2\) far apart. If the splitting is \(<\kappa_2\), the potential is in \(\mathcal G^c\). If it is larger, one expects a gradient \(\approx2|\psi_1\psi_2|\) comparable with the splitting, hence \(\gg\kappa_1\), and the pair is in \(\mathcal D\). This is only a heuristic remark. In 6500 random boxes, 3500 of them mirror symmetric, the ratio (largest component of the gradient)/(splitting) was at least 0.003 for all pairs, with splittings down to \(10^{-9}\) (`doublehump.py`). The proof does not use it: a \(k\) with a small gradient is treated by Step 2, whatever the eigenfunctions look like. (For constant \(V\) the pair \(i,i'\) of item 1 has gradient 0, but its gap is at least of order \(1/n\).)
3. **Exact resonances** \(E_i+E_{i'}-E_j-E_{j'}=0\) for constant \(V\): condition (N) fails, as it must; such \(V\) have probability zero and are excluded only by probability, never "for all \(V\)".
4. **Hopping \(\varepsilon\to0\) or \(\varepsilon\to\infty\).** \(V/\varepsilon\) has density \(\le\varepsilon\rho_0\) and support in \([-B/\varepsilon,B/\varepsilon]\). The constants degenerate at both ends; the note claims no uniformity.
5. **Large \(|\lambda|\), large \(\nu\), large \(p\).** Only \(t^*\) and \(C(p)\) are affected. \(p\ge1\) is used in \(\varpi\le\mu^{5/8}\) and in Lemma 4.
6. **Data at the edge of the hypotheses.** Slowly decaying \(\ell^2\) tails: the quiet shell needs only \(\nu<\infty\). Very small \(M(0)\): \(j\) must be large enough that \(\mu_j<M(0)\); \(t^*\) depends on \(u(0)\). Mass that arrives from outside \([-X,X]\): excluded on \([0,T]\) by the shell.
7. **\(\lambda=0\).** \(J=0\); the statements reduce to known localization of the linear equation.
8. **Special solutions.** Time-periodic localized solutions have constant \(M\); no conflict.

No attempt succeeded.

## 6. Quoted theorems

- [CGK, Corollary 2.4, (2.14)]: independent \(V_x\), not necessarily identically distributed, bounded densities. Quoted correctly; the hypotheses of Proposition 3 are covered.
- Kunz–Souillard through [Dam, Section 4.1; Theorem 4.1, Lemmas 4.6, 4.7]: correct. The note rightly does not claim that the source contains all \(x,y\) and gives the proof.
- [DGHH, Theorem 1, Remark 2]: correct; see F6.

## 7. Comparison with the literature

| Source | Content | Relation to the note |
|---|---|---|
| [DGHH] arXiv:2502.02344v1 | \(M(t)\ge e^{-2(\ln t)^{3/4}}\), quartic coupling, no linear hopping | model for the plan of Theorem 1; small denominators there are combinations of independent variables. They announce extensions "for future work" |
| [DHP] arXiv:2308.11243v2 | Klein–Gordon chain, fixed hopping, small anharmonicity, positive temperature | same scheme in eigenmodes; denominators with square roots of eigenvalues; not cited (F1–F3) |
| [MSWZ] arXiv:2612.26818v1 | second moment up to \(\exp(c\lvert\ln\epsilon\rvert^2/\ln\lvert\ln\epsilon\rvert)\), small hopping | Theorem 2 is not contained in it; fixed hopping is named there as open (F2) |
| [WZ], [CSZ] | long times, small hopping | same form as Theorem 2, other regime (F2) |
| [FKS-lc], [FKS09], [FKS12], [AW] | the question behind Proposition 3, partial and conditional results | not cited (F1) |
| [Kl], [LW] | two eigenvalues; eigenvalues with separated eigenfunctions | special cases of the ideas of Steps 2 and 1 (F1) |
| [KKFA] arXiv:0710.2621v1 | large data: maximum does not tend to 0 | not mentioned (F4) |
| Johansson–Kopidakis–Aubry arXiv:1007.1912v1 | numerical and empirical arguments for almost periodic solutions with positive probability at small norm | no conflict, no overlap |
| Basko arXiv:1005.5033v3 | heuristic theory; by (3.8) the size of a packet grows like \(\exp([C\ln t]^{1/3})\), "slower than any power law", against the power laws seen in simulations | agrees with Corollary 1, which proves "slower than every power" for the participation number; worth a citation |
| Cong–Shi arXiv:2008.10171 | power bound for diffusion | **withdrawn** by the authors (v2, 6 March 2023) |
| Dong–Jian–Yuan arXiv:2609.22808v1 | white noise on \((0,\pi)\): almost surely no non-trivial integer combination of eigenvalues vanishes | qualitative, other operator |

**Is a result of the note already known?** I found neither Theorem 1, nor Theorem 2 at fixed hopping, nor Proposition 3 in the literature. **Is the credit fair?** To [DGHH], [Dam], [CGK]: yes. To the works in F1–F3: no, they are missing. **Is a sentence stronger than what is proved?** The one in F5; F4 and F6(a) are inaccurate in the other direction.

## 8. Numerical checks (evidence, not proof)

- `lemma1.py`: 20 random boxes, \((p,K,r)\in\{(1,1,1),(1,2,1),(2,1,1),(1,1,2)\}\). (2.1), (2.2), (2.11) hold up to \(10^{-15}\), (2.10) up to \(3\cdot10^{-12}\) (relative); no resonant monomials; all norm bounds hold with large margins. In two boxes \(J_1=0\), so 18 are informative. The boxes are far too small for the smallness conditions; only identities and norm bounds are tested.
- `prop3.py`: 300 random boxes. (3.3), (3.4), the Lagrange identity, the operator identities of Section 4A, "function of the past" and \(\sum_x\alpha^{(k)}=\sum k_i\) up to rounding; (3.2) up to the error of finite differences.
- `lemma2.py`: \(\bigl||\det\mathcal J|\varphi(c)^2-1\bigr|\le3\cdot10^{-15}\); the integral formula agrees with direct simulation in 8 cases \((n,c,y)\), including \(c=1\), \(y=n\), \(y=c+1\), within two standard errors.
- `smalldiv.py`: \(\mathbb P(\min_k|f_k|\le\kappa)\) is roughly linear in \(\kappa\) for \(n\le8\), \(m\le4\), in agreement with Proposition 3 (whose power \(1/(16m)\) is certainly not optimal).
- `degenerate.py`: the example of Section 5, item 1, for \(n=14,29,59\). `doublehump.py`: Section 5, item 2. `t1norm.py`: the formula \(T_1=S_EPCU\) of Section 11.1 at test points.

## 9. Further remarks

1. **P199.** In my clone of the repository, P199 ("Diffusion bound for the nonlinear Anderson model") is listed as solved, and the only evidence is Cong–Shi arXiv:2008.10171. The authors withdrew this paper on 6 March 2023; their comment says that "the derivatives estimates on page 19 can not be obtained without any prior estimates". The status of P199 and the entry on sheet P189 should be revised.
2. Theorem 2 answers, in dimension one and for the norm outside a ball (not for the second moment), the problem that [MSWZ, Section 1.3] names on 16 December 2026 and announces as future work; [DGHH] announce extensions as well. Overlap with work in progress of these groups is possible. Searches on arXiv up to 30 December 2026 gave nothing with the same results.
3. LIT.md should be supplied together with the note.

## 10. Sources

Read at the places cited: [DGHH] De Roeck, Giacomin, Hannani, Huveneers, arXiv:2502.02344v1 (4 Feb 2025), Nonlinearity 39 (2026) 045002, whole paper. [DHP] De Roeck, Huveneers, Prośniak, arXiv:2308.11243v2 (2 Jan 2025), Comm. Math. Phys. 406 (2025) 155: Sections 1, 4.1, 4.2, 5, 6.1 and (2.11). [Huv] Huveneers, arXiv:1203.3587v5 (16 Apr 2014), Nonlinearity 26 (2013) 837–854: Sections 4.1, 5.1. [Dam] Damanik, arXiv:1107.1094v1 (6 Jul 2011): Section 4.1. [CGK] Combes, Germinet, Klein, arXiv:0804.3202v3 (19 Mar 2009): Section 2. [AW] Aizenman, Warzel, arXiv:0804.4231v2 (4 Nov 2008), J. Phys. A 42 (2009) 045201: Sections 1, 3. [FKS-lc] Fishman, Krivolapov, Soffer, *On the distribution of linear combinations of eigenvalues of the Anderson model*, arXiv:0809.0121v1 (31 Aug 2008): Theorem 7. [FKS09] same authors, arXiv:0901.4951v2 (7 Sep 2009), Nonlinearity 22 (2009) 2861–2887: Sections 5, 8. [FKS12] same authors, arXiv:1108.2956v1 (15 Aug 2011), Nonlinearity 25 (2012) R53–R72: Section 3.3. [Kl] Klopp, arXiv:1004.1261v2 (5 Sep 2010), Comm. Math. Phys. 303 (2011) 233–260: Lemma 2.4 and its proof. [LW] Liu, Wang, arXiv:2201.00173v1 (1 Jan 2022), Comm. Math. Phys. 405 (2024) 272: Section 2. [WZ] Wang, Zhang, arXiv:0805.3520v1 (22 May 2008), J. Stat. Phys. 134 (2009) 953–968: Section 1. [CSZ] Cong, Shi, Zhang, arXiv:2006.04332v2 (19 Nov 2020), J. Stat. Phys. 182 (2021) 10: Section 1. [MSWZ] Mi, Sun, Wang, Zhao, arXiv:2612.26818v1 (16 Dec 2026): Section 1. [KKFA] Kopidakis, Komineas, Flach, Aubry, arXiv:0710.2621v1 (13 Oct 2007), Phys. Rev. Lett. 100 (2008) 084103. Johansson, Kopidakis, Aubry, arXiv:1007.1912v1 (12 Jul 2010). Cong, Shi, arXiv:2008.10171v1 (24 Aug 2020) and the withdrawal notice. Dong, Jian, Yuan, arXiv:2609.22808v1 (19 Sep 2026): abstract and introduction. Basko, arXiv:1005.5033v3 (22 Sep 2011), Ann. Phys. 326 (2011) 1577–1655: introduction and the text around (3.8); the rest only searched.

Not openly available, so not read: Fishman, Krivolapov, Soffer, J. Stat. Phys. 131 (2008) 843–865 (used only through [CSZ] and [MSWZ]); Cong, Shi, Wu, *Long-time Anderson localization for the nonlinear random Schrödinger equation on \(\mathbb Z^d\)*, J. Stat. Phys. 191 (2024) 116 (known to me only through [MSWZ, p. 2]); W.-M. Wang, Canad. Math. Bull. (published online 9 Nov 2026), of which I read only the abstract (special quasi-periodic solutions; no overlap visible).

## 11. Addendum: comparison with the author's corrections and with the other referee's report

After Sections 1–10 were finished I read `CORRECTIONS.md`, `NOTES.md` and `referee/REPORT_v1_ref1.md` in the author's folder. The other referee worked independently of me and comes to the same result: everything is proved, no gap. The verdicts of Section 1 stand.

### 11.1 Points that I had not listed

I checked the 17 points of `CORRECTIONS.md`. All are right, and none changes a verdict. New for me, or only in my working notes, were:

- *Corrections 1 and 2.* \(\Omega_0\) must contain the condition \(|V_x|\le B\) for all \(x\) (otherwise \(H\) need not be bounded); the events \(\mathcal B_j\) make sense only for \(j\ge j_0\) with \(K_j\ge1\) and \(l_j>R_j\). These are the only two places where a definition is not right as written. They concern a null set and finitely many \(j\).
- *Corrections 3 and 4.* "Good cut" depends on \(p\); the truncated polynomials consist of some of the terms, so \(\|J_1\|\) and \(\|g_i^{(j)}\|\) have the bounds (2.4).
- *Corrections 5 to 7.* The list of conditions on \(C_W\) is complete, except for the trivial one that \(C_W\) is at least the constant in the final sum, and each condition follows from the hypotheses of Proposition 3. The Lipschitz constant is right. The set \(S\) need not be counted.
- *Correction 8.* Two triangular blocks; the images of the \(n\) coordinate maps fill the whole space; \(\|T_1^2\|\) does not depend on \(E\). The last claim is stated there without proof. Proof: let \(Cg=\rho*g\), \(\tilde Cg=\tilde\rho*g\) with \(\tilde\rho(x)=\rho(-x)\), \(Pg(x)=g(-x)\), \(S_Eg(x)=g(x-E)\). Then \(T_1=S_EPCU\), \(PC=\tilde CP\), and \(\tilde C\) commutes with \(S_E\). So \(T_1^2=S_EP\,(CU\tilde C)\,S_EPU\), and \(\|T_1^2\|=\|CU\tilde C\|\), because \(S_E,P,U\) are unitary.
- *Correction 10* (from \(\log\frac1{s_j}\) to \(\log\frac1{|\lambda|}\)) and *Corrections 11 to 15 and 17* (wording): I agree.

### 11.2 A point of mine that has to be refined

F3, last paragraph. The other referee (B18) is right that centres of modes are used already in [DHP]: Section 6.1 there, for estimating the expansion. The current [DHP, (2.11)] is defined in real space. So the claim of novelty should be restricted to the definition (1.2) of \(N_b\), in which the norm to the right of \(b\) is counted by the centres of the modes.

### 11.3 Points of my report that are not in `CORRECTIONS.md`

- F1: Klopp [Kl] and Liu–Wang [LW], who have the ideas of Steps 2 and 1 in special cases; the conjectures and the open problem in [FKS09].
- F2: the known time \(\lambda^{-2}\) at fixed hopping; [MSWZ, Section 1.3], who name fixed hopping as an open problem and announce work on it.
- F3: [Huv], and the fact that [DGHH] itself follows [Huv] and [DHP].
- F4: large data [KKFA]. F5: the sentence on question (1.4). F7(4): unbounded support.
- F6(b): finite moments of \(t^*\) (also proposed by the other referee, D6).

I looked at the scope section of the draft of a general version (`gen_draft/09_scope.md`) only for the credit. It cites [DHP], [FKS-lc], [FKS09], [AW], [WZ], [CSZ], [MSWZ], but not [Kl], [LW], [KKFA] and not the result of 2008 at fixed hopping. So F1, F2 and F4 apply there too. I did not check the proofs of that draft.

### 11.4 One more suggestion

[DGHH, p. 2] describes a "clear tension" between simulations, which report that packets spread like a power of \(t\), and theory. Corollary 1 says, for (0.1) with every fixed hopping and every \(\lambda\), that the participation number does not grow like a power of \(t\) as \(t\to\infty\). One sentence about this would show the reader what Corollary 1 means. It must not claim anything about the second moment.
