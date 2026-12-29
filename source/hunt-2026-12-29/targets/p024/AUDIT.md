# Audit of the note on sine approximations of the triangular matrix (P024)

Written by an independent AI agent (Grok Bot using Grok Build) for the version before the corrections; findings 1 to 7 are corrected in
`RESULT.md` in this folder. No human has checked it.

29 December 2026. Audited text: `RESULT.md`, sha256 `715e09cf891a2e553ca27013386e9c52137ef6d5cf1eb24e1e24d091f466e992` (same hash before and after the audit; the file was not edited).

## Verdict

**VALID WITH MINOR FIXES.** I re-derived every step of Sections 1–3 and found no error and no gap. Theorems 1 and 2 and Corollaries 3–5 are proved as stated. The fixes concern scope, wording and sources: findings 1–7 should be fixed, 8–10 are optional. The most important one is the title, which claims more than the theorems prove. The order of \(S(d)\) stays open, as RESULT.md says.

Notation is that of RESULT.md: \(T(x)=\sum_{a\in F}c_a\sin(ax)\), \(M=\sup_{\mathbb R}|T|\), \(\mathcal L=\log(2n)\), \(\omega_C(n)=\exp(C\sqrt{\mathcal L}\,[\log(2+\mathcal L)]^{3/2})\).

## 1. Findings, in order of importance

**1. The title and the opening paragraph omit the hypothesis \(|T|\le1\) on the whole line.**

- Place: title; first paragraph ("for approximants that are sine sums with nonnegative coefficients … the exponent is exactly 3").
- Problem: Theorem 2 needs \(|T|\le1\) on all of \(\mathbb R\), and Corollary 5 needs frequencies at most \(N'/4\). A matrix sees \(T\) only at the points \(hs\), and there \(-\sin(ahs)=\sin((2\pi/h-a)hs)\). So on a grid every signed sine sum is also a sine sum with nonnegative coefficients and no more frequencies. Read literally, the title claims the bound for all signed sine approximants. Up to a factor \((\log n)^{o(1)}\) this contains the conjecture of Kashin, Malykhin and Ryutin, which Section 5 (items 2 and 3) rightly lists as open. Theorem 1 itself fails if \(M\) is replaced by the maximum over the grid: \(\sin x+\sin((2\pi-1)x)\) vanishes on \(\mathbb Z\).
- Effect: the title and the opening claim are not proved. No theorem is affected.
- Fix: add "bounded by 1 on the whole line" in both places.

**2. The condition \(\Sigma^-\le c_*\Sigma^+\) in Theorem 1 is superfluous, and what the theorem gives for negative coefficients is overstated.**

- Place: opening paragraph ("a controlled amount of negative coefficients"); Theorem 1; Section 4.
- Problem: if \(\Sigma^->c_*\Sigma^+\), then (2.1) alone gives \((\Sigma^+)^3\le2nM^2\Sigma^+\le\frac{2}{c_*}nM^2(M+\Sigma^-)\). This is the claim as soon as \(\omega_C(1)\ge2/c_*\), so the inequality holds for all real coefficients. For the same reason it says nothing new when \(\Sigma^-\) is a fixed fraction of \(\Sigma^+\): it beats the trivial \((\Sigma^+)^2\le2nM^2\) only if \(M+\Sigma^-<2\Sigma^+/\omega_C(n)\). For \(\Sigma^-=n^{-\eta}\Sigma^+\) it gives \(\Sigma^+\le n^{\max(1/3,(1-\eta)/2)+o(1)}M\), so the exponent \(1/3\) needs \(\eta\ge1/3\). Section 4 says the theorem assumes the condition because negative coefficients could cancel the main term. That explains step (2.10) of the proof, not the statement. No corollary uses \(\Sigma^->0\).
- Effect: the inequality is true, the factor \(M+\Sigma^-\) is right, and \(c_*=c_0/144\) is absolute. Only the description is misleading.
- Fix: drop the condition, or state the dyadic form A2 below, where the proof really uses it. Reword the opening paragraph and Section 4.

**3. The signed problem left open in Sections 4 and 5 is a known problem of Harald Bohr (1951), and the file does not say so.**

- Place: Section 4, last sentence; Section 5, item 2.
- Problem: Bohr asked for the order of \(\varphi(N)\), the largest partial coefficient sum \(|a_1+\dots+a_m|\) of an \(N\)-term exponential polynomial with sup norm at most 1. Hu v3, Part I, p. 3, describes the problem with the bounds \(N^{1/3}\ll\varphi(N)\le\sqrt N\), the lower one due to Bourgain (1983). Up to constants this is the question of how large \(|\sum c_a|/\sup|T|\) can be for real \(c_a\) (proof in A9).
- Effect: none on the proofs. The reader is not told that the remaining step is a named problem posed in 1951.
- Fix: name the problem and cite Hu's account.

**4. Proposition 5 of Kashin–Malykhin–Ryutin is quoted without its hypotheses.**

- Place: paragraph after Corollary 3 ("independent random coefficients of mean 1 cannot do better in expectation").
- Problem: the proposition (pp. 146–147) also assumes \(\mathbb E\eta_k^4\le C\delta_k^{-3}\), where \(\delta_k=P(\eta_k\ne0)\). Its conclusion is: either \(\sum\delta_k\ge c\log^3N\), or the expected sup-norm error is at least a small unspecified constant \(c\). An earlier limit for random selection, Theorem 2 of Bourgain (1983), is quoted in Hu v3, pp. 3–4, and is not mentioned.
- Effect: none on the proofs.
- Fix: state the hypothesis and add the earlier result.

**5. The reduction used in Section 5 is cited from a file that is not public.**

- Place: Section 6, last item; used in Section 5.
- Problem: the file is not in the public repository. Neither is the 15-page paper named on the problem sheet.
- Effect: the statements about \(S(d)\) rest on a source that cannot be checked. I re-derived the direction that is used, and it is correct. If \(\operatorname{rank}A\le d-1\) and \(|A_{ij}-\mathbf 1_{i\le j}|\le\varepsilon\), the rows of \((2A-1)/(1+2\varepsilon)\) lie in the unit ball of a subspace of \(\ell_\infty^n\) of dimension at most \(d\). Coordinate \(j\) separates the first \(j\) rows from the others by \(2(1-2\varepsilon)/(1+2\varepsilon)\).
- Fix: include this short proof, and cite the problem sheet for \(T(d-1)\le S(d)\le4T(d+1)\).

**6. "Equivalently" in Theorem 2 is proved in one direction only.** The text derives the lower bound for \(n\) from the upper bound for \(S_+(d)\), but not the converse. The converse is true (A8). Fix: add that line, or write "Consequently".

**7. Two remarks about \(\varepsilon\) go beyond what is shown.** Place: after Theorem 2 ("in this class the answer does not depend on how \(\varepsilon\) relates to \(1/2\)"); Section 5 ("\(O(\log^3n)\) is attained for a fixed \(\varepsilon<\frac12\)"). Section 3 gives the construction only for \(\mu=0.07\), that is \(\varepsilon=0.465\). For smaller fixed \(\varepsilon\) nothing is proved inside the class (0.1), although it is true (A6). Theorem 2 is not affected, because \(S_+\) is a supremum over \(\mu\).

**8. Condition (0.1) asks for more than the matrix does.** The approximant \(A_{ij}=\frac12(1+T(h(2j+1-2i)))\) uses only odd multiples of \(h\), but (0.1) requires \(T(hs)\ge\mu\) for every \(s\le N\). So Theorem 2 as stated does not cover all approximants of this form. The same proof does (A4). Also, \(N\ge2n-1\) suffices instead of \(N\ge2n+1\).

**9. Section 4 does not say which \(g\) is meant.** The measure with the small norm \(2C_1\mathcal L B_n\) represents the version of \(g\) built with \(\tilde\Phi\), not the \(g\) of Section 2.5, which is built with \(\Phi\). Also, "most \(a\in F^+\)" means most of the mass \(\Sigma^+\), not most frequencies.

**10. Notation.** Several letters have two or more meanings: \(n\) (number of frequencies, matrix size), \(R\) (scale, \(64\mathcal L\)), \(D\) (dyadic mass, Fejér degree), \(N'\) (Lemma 1, Corollary 5), \(m\) (a function, the number of scales), \(V\) (three uses), and \(T_k\) for Chebyshev polynomials next to \(T\). No error results from this.

## 2. What I checked and how

I re-derived everything by hand, line by line. The numbers follow the task's list.

1. **Proof of Theorem 1: correct.**
   - Sections 1 and 2.0: (1.1), (1.2) and (2.1)–(2.3) hold, with \(\|\mathcal T\|=2M\). Lemma 1 (real to integer frequencies) also covers the case where the Dirichlet denominators stay bounded.
   - Section 2.1: (2.4)–(2.6) hold, and the variation of \(\tilde g'\) in Lemma 2.1 is exactly 4.
   - Section 2.2: Lemmas 2.2 and 2.3 hold for every finitely supported law on \(\mathbb Z\) and for shifts of either sign. The telescoping sum and the variances \(\frac14+\sum_{k\le j}\sigma_{R_k}^2=R_j^2\) are right.
   - Section 2.3: \(\beta,c_1,b_0,k_1,\varepsilon_0,c_0,C_0\) depend only on the function \(m(t)=e^{-3/8}\sin(3t/4)\).
   - Section 2.4: the polynomial has degree about \(\sqrt{\mathcal L\log\mathcal L}\), and each factor costs a fixed power of \(\mathcal L\). So the cost is \(\exp(C\sqrt{\mathcal L}(\log\mathcal L)^{3/2})\), and the power \(3/2\) is right.
   - Section 2.5: the signs in \(I=\sum c_ag(a)\), the contribution of \(F^-\), pairs leaving \(E\), and the part outside the ball are treated correctly.
   - Section 2.6: \(p\in[n^{-2},\frac12]\), the final loss is \(C\mathcal L^3B_n^2\), and small \(n\) follow from (2.1). Only \(p\) depends on \(n\), \(M\) and the \(c_a\); no constant does.
   - The constants are extreme. The smallest admissible \(\beta\) is about 575; this gives \(c_0\approx e^{-199}\) and \(n_0>\exp(10^{27})\). This is not an error, but the theorem is purely asymptotic.
2. **Negative coefficients:** \(D\le\frac52(M+\frac12\Sigma^-)\) and the bound \(18\sqrt p\,\Sigma^-\) are right; see finding 2 for what follows.
3. **Theorem 2: correct.** In the construction, Bernstein's inequality on \(26K^2\) points and \(|V'|\le K^2\) give \(\sup|V|\le\frac14+\frac{\pi}{26}<\frac12\) on the whole circle. So \(|T_1|\le6\) on all of \(\mathbb R\), not only on a grid. The upper bound follows from Theorem 1 and (1.1), uniformly in \(\mu\).
4. **Corollaries 3–5: correct.** Corollary 3 passes to the odd part of \(Q\); for small \(K\) it uses \(D_K(1)>\frac12\), which I certified. Corollary 4 is strict separation from a compact convex set. In Corollary 5 the kernel \(V\) reproduces \(T_0\) because every alias has \(|k+lN'|>N'/4\), and the mean of \(|V|\) over the grid is at most 2. So \(\sup|T_0|\le2\max_s|T(s)|\) holds, even for all real coefficients. The restriction to frequencies at most \(N'/4\) is what makes the grid sufficient.
5. **Section 5:** the statements about what is settled match what is proved, apart from findings 5, 7 and 8.
6. **Comparison with the sources:** Section 5 of this audit.
7. **Numerical tests:** own code in `audit_checks/`. The first script uses ball arithmetic, the others floating point (or 50 digits). The verdict does not rest on them.

| Script | What it tests | Result |
|---|---|---|
| `a1` | inequalities between explicit constants | all certified |
| `a2` | Lemma 2.1, exact Fourier coefficients, \(n\le10^6\) | never above the claimed bounds |
| `a3` | Lemmas 2.2, 2.3 on 1500 random laws and extreme families | largest ratios 0.120 and 0.999 (must be ≤ 1) |
| `a4` | identities and tail bounds in Lemma 2.5 | errors below \(10^{-12}\), bounds hold |
| `a5` | Sections 2.0, 2.1, 2.5 on 59 random sums, 45 of them with negative coefficients | \(I=\sum c_ag(a)\) up to rounding, all bounds hold |
| `a6` | random construction, \(K=2^{17},2^{20},2^{22}\) | \(\sup\lvert V\rvert\le0.034\), \(\sup\lvert T_1\rvert\le2.02\), minimum on \([8\pi/K,1]\) at least 1.04 |
| `a7` | Corollary 5, extremal ratio by linear programming, \(N'\le64\) | largest value found 1.30 (claim: at most 2); rank \(2\lvert F\rvert\) in 200 of 200 cases |
| `a8`–`a10` | examples in findings 1–3 and additions A2–A4, A6, A7, A9, A10 | consistent |

The two scripts supplied with RESULT.md reproduce their recorded outputs.

## 3. What I did not check

- Bourgain (Publ. Math. Orsay 83-01, 1983) and Bohr (1951) are not in the folder and I did not read them. I cite them only through Hu v3.
- For Kashin–Malykhin–Ryutin (2018) I had only a text extraction with lost symbols.
- The project's own reduction file and paper, the constants \(\frac1{10},\pi,5\), and the inequality \(S(d)\le4T(d+1)\).
- Hu's Part I as such. I compared it lemma by lemma; RESULT.md does not depend on it.
- Explicit constants, beyond confirming that they are absolute.
- Novelty beyond the sources in `refs/` and searches of arXiv and Hexagon on 29 December 2026.
- There is no machine-checked proof. The tests reach only small parameters, far below the range where Theorem 1 is stronger than the trivial bound.

## 4. Statements I consider proved

\(c,C>0\) and \(c_*\in(0,1)\) are absolute. For \(Y>0\) put \(\Lambda=\log(2+Y)\) and \(G(Y)=c\,Y^3\exp(-C\sqrt\Lambda\,[\log(2+\Lambda)]^{3/2})\).

- **Theorem 1.** Let \(F\subset(0,\infty)\), \(|F|=n\ge1\), \(c_a\in\mathbb R\), \(M=\sup_{\mathbb R}|T|\), and let \(\Sigma^+,\Sigma^-\) be the sums of the positive and of the absolute negative coefficients. If \(\Sigma^-\le c_*\Sigma^+\), then \((\Sigma^+)^3\le nM^2(M+\Sigma^-)\,\omega_C(n)\). In particular \(\sum c_a\le n^{1/3}\omega_C(n)\sup_{\mathbb R}|T|\) if all \(c_a\ge0\).
- **Theorem 2.** Let \(S_+(d)\) be the supremum of \(\mu\log N\) over \(N\ge2\), \(\mu\in(0,1]\), \(h>0\) and \(T\) with at most \(d\) frequencies, \(c_a\ge0\), \(|T|\le1\) on all of \(\mathbb R\), and \(T(hs)\ge\mu\) for \(s=1,\dots,N\). Then \(c\,d^{1/3}\le S_+(d)\le d^{1/3}\omega_C(d)\) for every \(d\ge1\). Every such \(T\) has \(|F|\ge G(\mu\log N)\), uniformly in \(\mu\).
- **Corollary 3.** Let \(K\ge2\) and \(Q(x)=\alpha_0+\sum_{a\in F}(\alpha_a\cos ax+\beta_a\sin ax)\) with \(F\subset\mathbb N\) and \(\beta_a\ge0\). If \(\sup_{\mathbb R}|Q-D_K|\le\frac12\), where \(D_K(x)=\sum_{k\le K}\frac{\sin kx}k\), then \(|F|\ge G(\log K)\).
- **Corollary 4.** For every \(F\subset\mathbb N\) with \(|F|=n\) there is a real measure \(\nu\) on \([0,1]\) with \(\|\nu\|\le n^{1/3}\omega_C(n)\) and \(\int\sin(2\pi at)\,d\nu(t)\ge1\) for all \(a\in F\).
- **Corollary 5.** Let \(N'\ge8\), \(\mu\in(0,1]\), \(F\subset\{1,\dots,\lfloor N'/4\rfloor\}\), \(c_a>0\), \(T(s)=\sum_{a\in F}c_a\sin(2\pi as/N')\) and \(B=(T(j-i))_{i,j\in\mathbb Z/N'}\). If \(|B_{ij}|\le1\) for all \(i,j\) and \(T(s)\ge\mu\) for \(1\le s\le N'/4\), then \(\operatorname{rank}B=2|F|\ge G(\mu\log N')\).
- **Consequence for \(S(d)\).** Insert an approximant as in Theorem 2 with \(O(d)\) frequencies into the reduction \(\operatorname{rank}_\varepsilon(\Delta_n)\le d-1\Rightarrow S(d)\ge2\frac{1-2\varepsilon}{1+2\varepsilon}\log n\). The lower bound for \(S(d)\) obtained in this way is at most \(d^{1/3+o(1)}\).

Not proved: the order of \(S(d)\); anything new when negative coefficients carry a fixed fraction of the mass; sums bounded only on the finite range the matrix sees, or on a grid with unrestricted frequencies; bounds in terms of the rank instead of the number of frequencies, outside Corollary 5.

## 5. Comparison with the sources

- **Hu, arXiv:2612.02554v3 (23 December 2026), Part I.** Theorem 1 for \(c_a=1\), \(F\subset\mathbb N\) is his Theorem I.1.1; the dyadic form is Theorem I.1.2; (2.2) is his (I.1.7). His Lemmas I.2.2, I.4.1, I.4.2, I.5.1 and I.6.1 correspond to Lemmas 2.1–2.5. RESULT.md proves each of them in full, and I found no silent use of an unproved lemma. Versions 1–3 contain no weights and no real frequencies.
- **Lower bound in Theorem 2.** Known, as RESULT.md says: random selectors in Section 5 of Kashin–Malykhin–Ryutin (2018), on the whole circle, and Theorem 1 of Bourgain (1983) as quoted in Hu v3, p. 3.
- **Grid against circle in Corollary 5.** This is a standard fact; Kashin–Malykhin–Ryutin, Section 5, cite Zygmund, Vol. 2, Ch. X, §7, for it. RESULT.md gives its own proof with the constant 2.
- **Fishelson–Mohri, arXiv:2610.07740v2 (13 November 2026).** The problem sheet lists this preprint, but RESULT.md does not cite it. Theorem E.5 (p. 58) uses the ratio \(n/\sup|S|\) for a sine sum \(S\) with \(n\) frequencies and coefficients 1 to bound a discrete Hilbert constant from below. It has no upper bound for this ratio, so it contains no part of the claim. Theorem 1 does apply to it (A10).
- **No part of the claim** is contained in Malykhin, arXiv:2412.09302 (identity matrix), Malykhin, arXiv:2502.06716 (\(d_n(W_1^1,L_q)\) for \(2<q<\infty\)), Milo, arXiv:2612.14876, Theorem 1.2 (perturbed triangular matrices), or Alon–Lee–Shraibman–Vempala (2013).
- **Not found elsewhere:** Theorem 1 with weights, the upper bound in Theorem 2, and Corollaries 3–5. The passage to real frequencies (Lemma 1) is routine.

## 6. My own additions (nobody else has checked them; not part of RESULT.md)

- **A1 (finding 2).** Theorem 1 holds for all real coefficients, without a condition on \(\Sigma^-\). The proof is in finding 2.
- **A2 (finding 2), dyadic form.** Let \(F\subset\mathbb N\) and \(D=\sup_{u>0}\sum_{a\in F^+\cap[u,2u]}c_a\). If \(\Sigma^-\le c_*\Sigma^+\), then \((\Sigma^+)^3\le nDM^2\,\omega_C(n)\). Moreover \(D\le\frac52(M+D^-)\) with \(D^-=\sup_{u>0}\sum_{a\in F^-}|c_a|\frac{au}{a^2+u^2}\le\frac12\Sigma^-\). *Proof.* Take \(p=c_3\Sigma^+/(Dn\mathcal L)\) in Section 2.6. Since \(\Sigma^+/n\le D\le\Sigma^+\), \(p\) lies in \([n^{-2},\frac12]\) for small \(c_3\) and large \(n\), and \(19C_0D\,H(P)\le57C_0c_3\Sigma^+\). The rest is unchanged. For bounded \(n\) use \((\Sigma^+)^3\le2nM^2\Sigma^+\le2n^2M^2D\). The bound for \(D\) is the Poisson average in (2.2).
- **A3, sampling at arbitrary points.** Let \(n\ge8\), let \(x_i,y_j\) (\(1\le i,j\le n\)) be arbitrary reals, \(c_a\ge0\), \(|T|\le1\) on \(\mathbb R\), \(T(y_j-x_i)\ge\mu\) for \(i<j\) and \(\le-\mu\) for \(i>j\). Then \(|F|\ge G(\mu\log n)\). *Proof.* Let \(K_{ij}=\frac1{j-i}\) for \(i\ne j\) and \(K_{ii}=0\); then \(\|K\|\le\pi\) by Hilbert's inequality. Hence \(2\mu n(\log n-1)\le\sum_{i,j}K_{ij}T(y_j-x_i)\le\pi n\sum c_a\), the last step by expanding each sine and Cauchy–Schwarz. Apply Theorem 1. So in Section 5 "not Toeplitz" is a way out only for matrices that are not of the form \(T(y_j-x_i)\) either.
- **A4 (finding 8), odd multiples only.** The upper bound in Theorem 2 holds if \(T(hs)\ge\mu\) is required only for odd \(s\le N\). Indeed \(\sum_{s\le N,\ s\text{ odd}}\frac1s\ge\frac12\log N\), and \(\big|\sum_{s\le N,\ s\text{ odd}}\frac{\sin s\theta}s\big|=\big|D_N(\theta)-\frac12D_{\lfloor N/2\rfloor}(2\theta)\big|<7.5\).
- **A5.** A constant and cosine terms are harmless in Theorem 2 if also \(T(-hs)\le-\mu\): pass to the odd part.
- **A6 (finding 7), every fixed \(\varepsilon\in(0,\frac12)\).** \(O_\varepsilon(\log^3n)\) frequencies suffice inside the class (0.1). Apply the selectors of Section 3 to the Fejér mean \(\frac4\pi\sum_{k<K,\ k\text{ odd}}(1-\frac kK)\frac{\sin kx}k\) of the square wave. It is bounded by 1 and at least \(1-\eta\) on \([\frac C{\eta K},\pi-\frac C{\eta K}]\). With \(k_0=C_\eta(1+\log K)^2\) the random error is at most \(\eta\), and dividing by \(1+\eta\) gives the margin \(\frac{1-2\eta}{1+\eta}\).
- **A7.** Corollary 5 holds with frequencies up to \(\theta N'\) for any fixed \(\theta<\frac12\). Take \(D_1=\theta N'\) and \(D_2=(1-\theta)N'\); the constant 2 becomes \(\frac1{1-2\theta}\), and \(c,C\) then depend on \(\theta\).
- **A8 (finding 6), converse.** If \(n\ge G(Y)\), then \(Y^3\le C'n(2+Y)\), so \(\Lambda\le C''\mathcal L(n)\). Inserting this gives \(Y\le n^{1/3}\omega_{C'''}(n)\).
- **A9 (finding 3), Bohr's problem.** Let \(\psi(n)\) be the supremum of \(|\sum c_a|\) over real \(c_a\), \(|F|\le n\), \(\sup|T|\le1\). Bohr's frequencies are positive integers; real ones give the same \(\varphi\), by a shift and the argument of Lemma 1. Then \(\frac12\psi(n)\le\varphi(2n)\) and \(2\varphi(N)-1\le\psi(N)\). For the first, the coefficients of \(T\) at the frequencies \(-a\) are \(\frac i2c_a\), and they form a partial sum. For the second, let \(P\) be admissible for \(\varphi(N)\), let \(A_m\) with \(m<N\) be a partial sum (for \(m=N\), \(|A_N|=|P(0)|\le1\)), and let \(\lambda_m<\lambda<\lambda_{m+1}\). The odd part of \(e^{-i\lambda t}P(t)\) is a sine sum with at most \(N\) frequencies, sup norm at most 1 and coefficient sum \(P(0)-2A_m\). Multiply by a unimodular constant and take real parts. So statement (S) of NOTE.md is equivalent to \(\varphi(N)\le N^{1/3+o(1)}\).
- **A10, the discrete Hilbert constant.** For a sine sum \(S\) with \(n\) frequencies and coefficients 1, Fishelson and Mohri (Theorem E.5) construct a norm ball \(L\) in dimension \(2n\) with \(\gamma(L,L)\ge\frac\pi2\,n/\sup|S|\). Their computation is linear in the coefficients, so it gives \(\gamma(L,L)\ge\frac\pi2\,|\sum c_a|/\sup|T|\) for all real \(c_a\). By Theorem 1, nonnegative coefficients cannot give more than \(d^{1/3+o(1)}\) by this route. By A9, a better lower bound for Bohr's \(\varphi\) would improve the known lower bound \(c\,d^{1/3}\) for the largest \(\gamma(L,L)\) in dimension \(d\).
