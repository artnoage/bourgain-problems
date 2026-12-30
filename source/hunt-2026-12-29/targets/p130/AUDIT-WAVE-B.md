*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is version 9 of `NOTE-WAVE-RANDOM-POTENTIAL.md`; [A] is `RESULT.md`, [B] is `NOTE-NLS-RANDOM-POTENTIAL.md`. The findings are taken into account in the published version; the new proofs that this needed were read again in `AUDIT-WAVE-B-2.md`. sha256 of the original report: e2475749ec5b94583b8ece08cd63e858576b199a1da40b41f2f7c18b53ece30e.*

# Audit of `NOTE-WAVE-RANDOM-POTENTIAL.md`: first and last part

30 December 2026. Object: version 9 of the note, sha256 `6f07fe66bf76d30c435462c8607fdcc119d7fedb5b275a31d69637635a0711dc` (checked).
My part: Sections 0–3, 5.2, 6, 7. Sections 4 and 5.1 were read as interface.

## 1. Result

**No gap and no error was found in a proof of my part.** Two passages of Section 1 need a small change of wording or place (F1, F2). They do not affect any proof. For both I give a complete proof below (Lemma 7.1 and estimate (S)).

| Item | Verdict |
|---|---|
| Section 0, Section 1 (text around the theorems) | VALID WITH MINOR FIXES (F1, F2) |
| Theorem 1 | VALID, given Theorem 2 and Lemma 5.1 as stated |
| Lemma 2.1 | VALID |
| Lemma 2.2 | VALID |
| Proposition 3.1 | VALID |
| Proposition 5.2 | VALID, given Theorem 2 and Lemma 5.1 |
| Lemma 6.1 | VALID |
| Corollary 1 | VALID |
| Corollary 2 | VALID (F3: measurability is correct but terse) |
| Corollary 3 | VALID |
| Last sentence of 1.4 (all tori of different sequences are disjoint) | VALID WITH MINOR FIXES (F1) |
| **My part as a whole** | **VALID WITH MINOR FIXES** |

**What this does not cover.** The proof of Theorem 2 (Section 4) and Lemma 5.1 got one careful reading, not an independent re-derivation. In the appendices I checked only the paragraph "Different sequences give disjoint tori" in C.4 and Remark 1 in C.5. I did not look at reports of other referees.

## 2. Findings

**F1. Section 1.4, last sentence. Minor (place and hypotheses).** The sentence rests on C.4 and Remark 1 in C.5, an appendix which is still being revised, and it omits the hypotheses: \(v\) in the good sets of *both* sequences, \(|\mu|\) small. The statement is true, and for Theorem 1 the proof is shorter than in C.4. Proposed text for Section 7:

> **Lemma 7.1.** *Let \(|\mu|\) be small, let \((I_j)\), \((\check I_j)\) satisfy (1.4), and let \(v\) belong to the sets \(\mathcal G\) of Section 6.1 of both sequences. If the two tori have a common point, then they are equal and \(\check I_j=I_j\) for all \(j\).*
> *Proof.* They are equal, since bounded solutions are determined by their initial values and each torus is the closure of each of its orbits. \(\mathsf w=\mathcal K^{-1}\circ\check{\mathcal K}\) satisfies \(\mathsf w(\theta+t\check\omega)=\mathsf w(\theta)+t\omega\); so \(\mathsf a=\mathsf w-\mathsf w(0)\) is a continuous automorphism of \(\mathbb T^{\mathbb N}\), and \(l\cdot\mathsf a(\theta)=l^*\cdot\theta\) with a bijection \(l\mapsto l^*\). As \(\Xi\) is injective and does not depend on the actions, \(\check{\mathbf q}'_j=\mathbf q'_j\circ\mathsf w\), i.e. \(\check{\mathbf q}'_{j,l^*}=e^{\mathrm il\cdot\mathsf w(0)}\mathbf q'_{j,l}\). By (5.9) and Fatou \(\sum_l|\mathbf q'_{j,l}-I_j^{1/2}\delta_{l,-\mathbf e_j}|\le C|\mu|^{1/15}I_j^{1/2}\), the sum over all \(l\), and the same for \(\check{\mathbf q}'_j,\check I_j\). So each of the two functions has exactly one largest coefficient, the one at \(-\mathbf e_j\). Hence \((-\mathbf e_j)^*=-\mathbf e_j\) for all \(j\), \(\mathsf a=\mathrm{id}\), and (iii) gives \(\check I_j=I_j\). ∎

With it Corollary 2(b) needs no null-set argument: the tori \(\mathcal T_{\mathfrak a}\), \(\mathfrak a\in S_i\), are pairwise disjoint. (The null-set argument in the text is correct as well.)

**F2. Section 1.3, item 1. Minor (wording).** "We take the basis for which (ii) and (iv) hold" suggests that (ii) and (iv) determine the basis of the cycles. This is not proved (C.4 has the argument in the coordinates \(\mathbf q'\)). It does not follow from (iv) as stated: for large \(j\) we have \(a_j\ll|\mu|^{1/15}\), and then the maximum norm estimate says nothing about the other coefficients of \(\langle\psi_j,\mathcal Y\rangle\). Either write "the basis given by the angles \(\theta_j\) of \(\mathcal K\)", or add to (iv) the following estimate, which does determine the basis:

\[ \sum_{l:\ \operatorname{supp}l\not\subset\{1,\dots,j-1\}}\bigl|\mathbf q_{j,l}-I_j^{1/2}\delta_{l,-\mathbf e_j}\bigr|\le C|\mu|^{1/15}I_j^{1/2}\qquad(j\ge1). \tag{S}\]

*Proof of (S).* Let \(|f|_{\langle j\rangle}\) be the sum of \(|f_l|\) over these \(l\). If \(l+l'\) is such a vector, so is \(l\) or \(l'\); hence \(|fh|_{\langle j\rangle}\le|f|_{\langle j\rangle}|h|_1+|f|_1|h|_{\langle j\rangle}\). For \(k<j\), (5.9) with an \(i\ge j\) in \(\operatorname{supp}l\) and \(I_i\le2I_j\) gives \(|\mathbf q'_k|_{\langle j\rangle}=I_k^{1/2}|g_k|_{\langle j\rangle}\le C|\mu|^{1/15}I_j^{1/2}\). For \(k\ge j\), \(|\mathbf q'_k|_{\langle j\rangle}\le2I_k^{1/2}\) and \(I_k\le2I_j\). So \(|\mathbf q'_k|_{\langle j\rangle}\le3\min\{I_k^{1/2},I_j^{1/2}\}\) for all \(k\), and the proof of (5.11) applies word by word (\(6\le R\)): \(|\xi_j(\mathbf q',\overline{\mathbf q'})|_{\langle j\rangle}\le C|\mu|I_j^{1/2}\). For \(\mathbf q'_j\) itself (5.9) suffices. The limit \(N\to\infty\) by Fatou. ∎

*(S) determines the basis.* Two angle coordinates of the same torus with (S) differ by a translation and an automorphism \(l\mapsto l^*\). If \(\mathbf e_i^*=\mathbf e_i\) for \(i<j\), then \(l\mapsto l^*\) maps the set of the \(l\) in (S) onto itself, and \(-\mathbf e_j\) is the place of the unique largest coefficient in it on both sides; so \(\mathbf e_j^*=\mathbf e_j\). (S) also makes item 3 precise: up to \(C|\mu|^{1/15}I_j^{1/2}\) the forced response depends on \(\theta_1,\dots,\theta_{j-1}\) only.

**F3. Section 7, Corollary 2, measurability. Cosmetic.** The claim is correct. Proposed addition: "For fixed \(N\) only finitely many vectors \(l\) and finitely many boxes occur at each level, so there are finitely many patterns of decisions (good or bad class); each is given by inequalities for functions which are Borel in \(\mathfrak a\). On the set of one pattern all coefficients are \(C^1\) in \(v\) and, with their \(v\)-derivatives, Borel in \(\mathfrak a\), hence jointly Borel. A supremum over a box is a supremum over its rational points."

**F4. Section 1.3, item 3. Cosmetic.** The formula for \(\langle\psi_j,\psi_1^3\rangle\) is right as the leading term. The error is at most \((24+o(1))\max|v_i|/(\pi j^3)\), so for \(j\lesssim20\) it is a poor approximation. One may add "up to \(O(j^{-3}\max_i|v_i|)\)".

**F5. Section 1.1. Cosmetic.** \(\tau_*\in(0,\frac18]\) must be read exactly as the text says, as a constant for which Lemma 2.1 holds. For \(\tau_*=\frac18\) part (a) seems to fail: with a step function \(V_1\) and \(K=1.05\) I find the sum \(0.067>\frac1{16}\) (numerical observation).

**F6. Corollary 1 and Lemma 6.1. Cosmetic.** In Corollary 1 the domain of \(\Xi\) and the bound for \(\mathbf q'\) also scale with \(A_i^{1/2}\). In Lemma 6.1 the injectivity needs \(|\mu|\) small; this is said in the proof only.

## 3. Is Section 1.3 honest and complete?

Yes. It says that \(j^{-M}\) is the order of the symplectic actions, of the components with frequency \(\omega_j\), and of the coordinates \(q'\), and *not* of the full coefficients, for which only \(Cj^{-3}\) is proved. It says that the forced response is typically much larger than \(a_j\), and that this is a first-order computation and not a proof. The dependence of \(\mathcal G\) on \((I_j)\) is stated in 1.6.

The action integral is the usual one. For \(y=a\cos\lambda t\) and \(\theta\) increasing along the flow, \(\frac1{2\pi}\oint z\,dy=\frac12\lambda a^2=|q|^2>0\).

## 4. What was re-derived

Every line of my part was checked once. Sections 5.2, 6, 7 were then checked line by line a second time; in Sections 2 and 3 the second pass covered the delicate places only, and (3.3) has a second, different derivation (part 5). The main points:

* **Lemma 2.1.** (2.3), (2.4) with \(\|s_{\cdot j}\|_{\ell^2}\le\tau_*(1+2\tau_*)\); all majorants are independent of \(v\), so the suprema are inside the sums over \(i\), and nothing depends on \(N\). In (b) for \(a\ne j\): the term \(b=a\), the splitting \(\max(c,d)\le\max(c,b)+\max(d,j)\), partial fractions. Sign convention \(U_{jj}>0\Leftrightarrow\psi_j'(0)>0\). With \(\tau_*=\frac1{150}\) the sum in (a) is at most \(0.058<\frac1{16}\).
* **Lemma 2.2.** The three sums (2.5); \(i=0\); \(i=1\) with the derivative on \(\psi_k\) or on another factor, and the large index at \(a_2\) or at \(a_l\), \(l\ge3\).
* **Proposition 3.1.** Signs in (3.5), (3.6); (3.1); (3.7) in both norms, with the derivative of \(e^{-\tau|D_\gamma|}\); submultiplicativity of \(w_\gamma\); the factor \(d_l(\gamma')d_l(\gamma'')\); \(l^3\) against \(l^{4-i}\); \(u_r\le\varepsilon+2u_{r-2}^2\); (3.9), contraction, \(\Xi\) symplectic and real, \((\mathcal N+P)\circ\Xi=\mathcal N+P'\). \(\varepsilon_1\) is absolute.
* **Proposition 5.2.** (5.6)–(5.10); \(\gamma_i\) independent of \(N\); (c) in both cases \(n_1(\gamma)\ge j\) and \(<j\) (one even gains a factor \(j^{-1}\) in (5.11)); (d) with \(\varpi=\alpha\), and exactness on the convex set of real points of the polydisc.
* **Section 6.** \(\mathbb P(\limsup\mathcal G_N)\ge\limsup\mathbb P(\mathcal G_N)\); finitely many \(l\) with \(\mathfrak w(l)\le X\); (6.2), (6.3); the limit in the integrated equations with \(\lambda_j^{(N)},\psi_j^{(N)}\); regularity; \(|l^{(i)}\cdot\omega|\ge\gamma_i>0\); (iii) by dominated sums; injectivity (Gronwall, Kronecker for each finite set of frequencies, coefficient at \(-\mathbf e_j\)); Lemma 6.1 and (vi). In Lemma 6.1 the tail over \(l>J\) is even \(O(J^{-4})\); the text needs \(O(J^{-1})\).
* **Section 7.** Scaling identity; \(\sum_iA_i^{1/100}=\sum_ii^{-2}\); Chebyshev; joint measurability; uncountably many tori; all places where the potential is used for Corollary 3 (\(K=0\), \(c_0=\tau\), \(|j/\lambda_j-1|\le0.052\)).

**Interface with Theorem 2.** It is used exactly as stated: \(c'\le\frac1{1000}\); (4.9) from \(c'(K+1)\le\frac12\) and \(m_0\) large; (H1) is Lemma 2.1(a) in the parameters \(\tilde v_i\); (H2) is Lemma 5.1 with (5.5), \(Q_0=0\); the bracket is (4.1) with \(\varsigma_0\); (a)–(e) are used with their constants. \([A]\) and \([B]\) are quoted in my part only for comparison; nothing is missing.

## 5. Second derivation of the critical step (3.3)

Let \(x_\gamma(t)=w_\gamma(t)\|P_\gamma(t)\|_{(i)}\). Duhamel's formula on \([t,t+h]\), \(h\downarrow0\), gives for the upper Dini derivative

\[ D^+x_\gamma\le-\tfrac{31}{16}|\gamma|\,x_\gamma+\sum_l\sum_{\gamma',\gamma''}d_l(\gamma')d_l(\gamma'')x_{\gamma'}x_{\gamma''}. \]

Indeed \(-6(|\gamma|-2)\le-3|\gamma|\). If \(\gamma\) is not fast, one adds \(\frac14|p|\le\frac1{16}|\gamma|\). If \(\gamma\) is fast, one adds \(\frac14|p|-\frac12|p|+\frac{17}{16}|\gamma|\), the last term from the parameter derivatives (\(i=1\)). For fixed \(r\) let

\[ U_k=k^{4-i}\sum_{|\gamma|\le r}d_k(\gamma)\Pi(\gamma)^{-3/2}x_\gamma,\qquad V_k=k^{4-i}\sum_{|\gamma|\le r}|\gamma|\,d_k(\gamma)\Pi(\gamma)^{-3/2}x_\gamma,\qquad U=\max_kU_k. \]

With \(\Pi(\gamma)^{-3/2}=l^3\Pi(\gamma')^{-3/2}\Pi(\gamma'')^{-3/2}\), \(l^{3-(4-i)}\le1\) and \(\sum_ld_l(\gamma')=|\gamma'|\) the quadratic term contributes at most \(2UV_k\). So \(D^+U_k\le-(\frac{31}{16}-2U)V_k\le0\) as long as \(U<\frac{31}{32}\). Since \(U(0)\le\varepsilon\), \(U\) does not increase, and \(U(t)\le\varepsilon\) for all \(t\in[0,1]\). For \(r\to\infty\) this is (3.3), even with \(\varepsilon\) in place of \(2\varepsilon\). It uses no induction on the degree and no supremum over \(t\) inside the sum.

## 6. Attempts to break the statements by computation

Floating point, small systems; evidence, not proof. Suprema over \(v\) are maxima over samples, i.e. lower bounds.

| Test | Outcome |
|---|---|
| Lemma 2.1, \(\tau=\frac1{150}\), \(K=1.05,1.5,4\), \(V_1\) a random Fourier series or a step function | sum in (a) \(\le0.0036\); \(\lvert a-j\rvert\,\lVert U_{aj}\rVert_{(1)}\le1.99\) |
| Lemma 2.2, \(p=2\) only, \(k\le48\) | \(k^2S_0(k)\) and \(kS_1(k)\) bounded; exponents sharp |
| Prop. 3.1, 2–4 modes, \(\psi_j=\varphi_j\); 2 and 3 modes, generic complex coefficients | defect of \((\mathcal N+P)\circ\Xi=\mathcal N+P'\) of the order (truncation degree)+2, as it must be; with the wrong sign of \(F\) it fails at order 4 |
| (3.3), 2 and 3 modes, both norms, \(\varepsilon=0.12\) and \(0.9\) | constant \(\le1.01\) instead of \(2\); \(U(t)\) not increasing |
| Lemma 6.1, three coefficients of degree 6 | contribution of the index \(l\) about \(l^{-8}\); differences in \(N\) at rounding level from \(N=12\) on |
| Tori with 1–3 modes: (iii), (iv); with 3 modes: (S) | action independent of the other angles, equal to \(\frac12\lambda a^2(1+O(\mu))\); left side of (S) \(=O(\mu)I_j^{1/2}\), while the forced part reaches \(1400\,I_j^{1/2}\) |
| 1.3 item 3 | response coefficients confirmed; formula confirmed as leading term |

Two tests looked bad at first:

* *Tori.* The first run (\(\tau=0.1\); \(\mu=0.05\) and \(0.005\)) did not converge for 2 and 3 modes. A scan shows convergence for 3 modes for \(\mu\le10^{-3}\) at \(\tau=0.1\) and for \(\mu\le5\cdot10^{-3}\) at \(\tau=0.9\). The smallest divisors are \(4\cdot10^{-3}\) and \(4\cdot10^{-2}\), so this fits a \(\mu\) that is too large for a plain iteration. The table contains only runs that converged.
* *Formula in 1.3 item 3.* At small \(j\) the ratio of the numerical value to the formula was between \(-32\) and \(4.5\) instead of near \(1\). The cause is the replacement of \((j\pm2)^2-1\) by \(j^2\) (F4). The exact first-order expression agrees to \(6\cdot10^{-5}\) for \(j\le101\).

## 7. Sources read

* D. Treschev, *Normalization flow*, arXiv:2303.02992v2, (1.6), (2.8)–(2.12). With \(z=\bar q\), \(\bar z=q\) his bracket is minus the bracket of the text and \(\xi H=-F\); so (3.5) and (3.6) agree with him, signs included.
* J. Bourgain, *Construction of approximative and almost periodic solutions …*, preprint IHES/M/95/80 (August 1995), Section 6. I had only the extracted text, which is damaged in (6.4)–(6.8); the PDF led to an access page, and I did not see the published version. What is legible agrees with 1.3 item 2: the coefficient at \((j,\pm\mathbf e_j)\) is \(\frac12a_j\), the weighted sum of the others is small.

## 8. Files

The scripts `check_*.py` are in `checks/wave-audit-b`.
