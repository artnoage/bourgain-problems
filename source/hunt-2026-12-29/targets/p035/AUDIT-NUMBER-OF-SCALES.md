*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version of `NOTE-NUMBER-OF-SCALES.md`, all sections. The findings F1 to F4 and F6 and the first two points of F5 are carried out in the published version; the third point of F5, a longer list of references, was optional and is not carried out. Bourgain's paper has the pages 245 to 253, and the sentence that is quoted from it is on p. 245, a page without a printed number (the report follows the record of the publisher and says 246 to 253). sha256 of the original report: 343a1c5ab5ea8df4fc2a0f57da802ceedc26df4a55072b18dc69ca6cc2ddd48f.*

# Audit of `NOTE-NUMBER-OF-SCALES.md`: "How many scales does a failure of the Dunford–Pettis property of \(W^{k,\infty}(\mathbb T^d)\) need?"

**Object.** The audited version of the note, 60242 bytes, sha256 `08df2d5da6c044dd89cae096a80f5a9f570f0f4c3047c7486dc09c81e50ad3b9` (checked). It is called "the text" below, and its notation is used. It quotes `papers/p035-betting-dunford-pettis.tex` ([P]) and `NOTE-TREES-AND-SCALES.md` ([T]); I compared both with the quotations.

**Date and auditor.** 30 December 2026; an AI agent. I did not use the reports of the AI agent who had checked drafts of the text for the author, and I did not open any other report on it.

**Method.** Five complete readings, with my own derivation of every formula. Second proofs of the critical steps (Section 4). Literature search (Section 5). Exact and numerical tests (Section 6); they are evidence, not proof, and no verdict rests on them.

## 1. Verdicts

**The whole text: VALID WITH MINOR FIXES.** I found no gap in the proof of any theorem, lemma or corollary. No constant is used before it is chosen, and no dependence of a constant is wrong. One sentence of the summary does not follow from what the text proves; it is true, and Finding F1 gives a complete proof. The other findings are smaller.

| Item | Verdict | See |
|---|---|---|
| (1.1)–(1.5) | VALID | |
| Lemma 1.1 | VALID WITH MINOR FIXES | F3 |
| Theorem 1' | VALID | |
| Theorem 2' | VALID | |
| Corollary 3.1 | VALID | |
| (4.1)–(4.4) | VALID | |
| Theorem 1 | VALID | |
| Theorem 2 (real scalars, as stated) | VALID | F6 concerns only the bracket on complex scalars |
| Remarks 4.1 and 4.2 | VALID | |
| Lemma 5.1 | VALID | |
| Theorem 3 | VALID WITH MINOR FIXES (main statement proved; the bracket is true but has no proof) | F2 |
| Remarks 5.2 and 5.3 | VALID | F4 |
| Remark 5.4 | VALID WITH MINOR FIXES ((a) and (b) are proved; the sentence drawn from them needs more) | F1 |
| Theorem 4 | VALID | |
| Sections 0, 7, 8 (summary, attributions) | VALID WITH MINOR FIXES | F1, F4, F5, F6 |
| **Whole text** | **VALID WITH MINOR FIXES** | |

## 2. Findings

### F1. "Each at other scales" does not follow from Remark 5.4

*Place.* Section 0, second bullet, last sentence ("So a counterexample must have points at which many functions are active, each at other scales"); Section 7, "All counterexamples".

*What is wrong.* Remark 5.4(a) is proved for one fixed \(R\). It does not exclude the following: for every finite \(D\subset\Lambda\) all functions \(f_i\), \(i\in D\), are active at \(x_D\) at one common scale \(R_D\), and \(R_D\) changes with \(D\). So the sentence is not proved.

*How serious.* Minor. No theorem uses the sentence. The repair is complete.

*Corrected text.* Add to Remark 5.4:

(c) *If \((f_i)\) is weakly null in \(W^{k,\infty}(\mathbb T^d)\), then the functions \((x,R)\mapsto\varphi_i(x,R)\) tend weakly to \(0\) in \(\ell_\infty(\mathbb R^d\times(0,\infty))\).* We may assume \(f_i^\sharp\le1\); then \(\varphi_i\le1\). Let \(0<\kappa\le1\), and let \(V\subset B(0,1)\setminus\{0\}\) be a finite set such that every point of \(B(0,1)\) has distance less than \(\kappa/(2c_3)\) from \(V\cup\{0\}\). For \(0<|x-y|<R\) choose \(v\in V\cup\{0\}\) with \(|(y-x)/R-v|<\kappa/(2c_3)\) and use (1.2) with \(y'=x+Rv\). This gives
\[
\varphi_i(x,R)\le\frac\kappa2+\sum_{v\in V,\alpha}|w_{f_i}(x,x+Rv,\alpha)|\qquad(x\in\mathbb R^d,\ R>0).
\]
For fixed \(v,\alpha\) the map \(f\mapsto(w_f(x,x+Rv,\alpha))_{(x,R)}\) is a bounded operator from \(W^{k,\infty}(\mathbb T^d)\) to \(\ell_\infty(\mathbb R^d\times(0,\infty))\). So \(\limsup_i\varphi_i(p)\le\kappa/2\) at every point \(p\) of the Stone–Čech compactification of the discrete set \(\mathbb R^d\times(0,\infty)\), for every \(\kappa\).

(d) *Let \((f_i)\), \(\Lambda\), \(\kappa\) be as in (b). For every \(J\in\mathbb N\) there are a point \(x\in\mathbb R^d\), labels \(l_1,\dots,l_J\in\Lambda\) and pairwise different integers \(s_1,\dots,s_J\) with \(\varphi_{l_t}(x,2^{s_t})\ge2^{-k}\kappa\) for all \(t\) and \(\varphi_{l_u}(x,2^{s_t})<2^{-k}\kappa\) for \(t<u\).* Let \(\mathfrak F\) be the family of all finite \(D\subset\mathbb N\) for which there is \((x,R)\) with \(\varphi_i(x,R)\ge2^{-k}\kappa\) for all \(i\in D\). By (c) and compactness \(\mathfrak F\) is admissible. Let \(\mathfrak F_J\) be the family of the unions of at most \(J\) members of \(\mathfrak F\). It is admissible too. Indeed, suppose that all finite subsets of an infinite set \(D_\infty\) are in \(\mathfrak F_J\). Colour the set of the first \(n\) elements of \(D_\infty\) with \(J\) colours such that the colour classes are in \(\mathfrak F\). By a diagonal argument there is a colouring of \(D_\infty\) with \(J\) colours such that every finite subset of a colour class is in \(\mathfrak F\). One colour class is infinite, which contradicts the admissibility of \(\mathfrak F\). So there is a finite set \(D\subset\Lambda\) with \(D\notin\mathfrak F_J\). By (b) there is \(x\) with \(f_i^\sharp(x)>\kappa\) for all \(i\in D\). For \(i\in D\) there are \(y,\alpha\) with \(|w_{f_i}(x,y,\alpha)|>\kappa\), and if \(2^{s-1}\le|x-y|<2^s\), then \(\varphi_i(x,2^s)>2^{-k}\kappa\). So \(D\) is the union of the sets \(D_s=\{i\in D:\varphi_i(x,2^s)\ge2^{-k}\kappa\}\in\mathfrak F\), \(s\in\mathbb Z\), and no \(J\) of these sets cover \(D\). Choose \(s_1\) and \(l_1\in D_{s_1}\), then \(l_{t+1}\in D\setminus(D_{s_1}\cup\dots\cup D_{s_t})\) and \(s_{t+1}\) with \(l_{t+1}\in D_{s_{t+1}}\).

Section 0, last sentence of the second bullet: "So for every \(J\) a counterexample has a point at which \(J\) of its functions are active at \(J\) different dyadic scales (Remark 5.4(d))."

Section 7, "All counterexamples", from the second sentence on: "Weak convergence of \((f_i)\) gives a control of this kind only for one scale at a time, but uniformly in the scale (Remark 5.4(c)). So every counterexample has, for every \(J\), points at which \(J\) of the functions \(f_i\) are active at \(J\) different dyadic scales (Remark 5.4(d)). This is the obstacle to a proof by the present method. Remark 5.2 shows that it also occurs for weakly null sequences which do not give a counterexample."

### F2. The bracket after Theorem 3 is true, but it has no proof

*Place.* Section 0, last bracket of Theorem 3: the hypothesis on \(f_i^\sharp\) implies \(f_i-\int f_i\to0\) weakly.

*How serious.* Minor. The proof of the theorem does not use it.

*Text to add.* "Suppose that there are \(u\in(X_0,\|\cdot\|_*)^*\), \(\|u\|\le1\), \(\eta>0\), an infinite set \(\Lambda\) and signs \(\varepsilon_i\) with \(\varepsilon_i\langle f_i-\int f_i,u\rangle>\eta\) for \(i\in\Lambda\). By Mazur's theorem there are finitely many \(\lambda_i\ge0\), \(i\in\Lambda\), with \(\sum\lambda_i=1\) and \(\sup_x\sum\lambda_if_i^\sharp(x)<\eta\). Let \(g=\sum\lambda_i\varepsilon_i(f_i-\int f_i)\). Since \(g^\sharp\le\sum\lambda_if_i^\sharp\), we have \(\|g\|_*<\eta\). But \(\langle g,u\rangle>\eta\), a contradiction."

### F3. Lemma 1.1, periodic case: linearity is used, but it is not in the statement

*Place.* Last sentence of Lemma 1.1. Remark 4.2(a) ("is a projection") and Section 6 use a linear periodic extension operator.

*How serious.* Minor. The proof gives the linearity, because \(\mathcal W_S\) and the invariant mean are linear.

*Corrected text.* "… then there is a periodic function \(f\) with these two properties, and \(f\) can be chosen so that it depends linearly on \(P\)."

### F4. Wording (all minor)

1. Section 0, first bullet: one finite system does not give a failure of the DPP. Better: "systems of every length with fixed moduli (definition below), which would give a failure of the DPP, need functions with a very large number of dyadic scales".
2. Section 0, second bullet: "large maximal slopes" means \(f_i^\sharp(x)>\kappa\) with a fixed \(\kappa>0\). Say so.
3. Sections 0 and 8, "Bourgain's question": his paper does not state a question on the biduals. It says that the proof "is based on sequence arguments and at this point it is not clear how they can be localized in order to show DPP of the bidual spaces" (Studia Math. 77 (1984), Introduction). [P] quotes this sentence; the text should do the same once.
4. Lemma 1.1, proof: add that the cover is locally finite in \(O\) (same comparison of volumes), so \(f\) is \(C^\infty\) on \(O\).
5. Remark 5.3: assume \(m_i\ge1\). For \(m_i=0\) the function is constant, which is excluded for large \(i\).
6. Say once that \(\log\) is the natural logarithm and \(\mathbb N=\{1,2,\dots\}\).

### F5. References that could be added in Section 8 (optional)

* The cotype of the dual of \(\mathrm{Lip}([0,1]^2)\) is an open problem in the literature (Mendel–Naor 2008; Dilworth et al. 2026, see Section 5). This is a good context for Theorem 2' and Corollary 3.1.
* For \(k=1\) Remark 4.2(a) has an analogue for \(\mathrm{Lip}_0(\mathbb R^d)\) (Kaufmann; Candido–Cúth–Doucha).
* The other items of Section 5, if a longer list is wanted.

### F6. Complex scalars in Theorem 2

*Place.* Section 0, bracket "For complex scalars …".

*What is wrong.* On \(\mathbb R^{2n}\) one gets \(\operatorname{tr}(b_ja_j)\ge n\) for one \(j\), as the text says. But the error operator in the proof of Theorem 2 has norm at most \(\frac12\) on \(\mathbb R^{2n}\), so its trace can be as large as \(n\), and only a trace \(\ge0\) remains.

*How serious.* Trivial; the theorem is stated for real scalars.

*Corrected text.* Add: "In the proof one then chooses \(\mu\) with \(C_1(mh)^k\Gamma\le\frac14\), because the error term acts on \(\mathbb R^{2n}\)." Then the trace is at least \(n-\frac n2=\frac n2\).

## 3. Record of the check, in nine groups of questions

**(a) Lemma 1.1, (1.2), (1.3), (1.5).** Correct.
* (1.2): with \(s=k-|\alpha|-|\beta|\in[1,k]\) each summand is at most \(\frac{|y-y'|}R2^{s-1}R^{k-|\alpha|}/\beta!\), and \(\sum1/\beta!\le e^d\).
* Cover: if the two small balls meet, the values of \(\varrho\) differ by a factor of at most \(\frac{101}{99}<\frac{11}{10}\), and \(|z-z_j|<0.41\,\varrho(z_j)\). On \(B(z_j,2\varrho(z_j))\) the factor is at most \(\frac{10}9\).
* In (a) the exponents of \(\varrho(z)\) add up to \(0\). In (b) \(|x-x'|\le2|z-x'|\).
* The last Taylor estimate holds for all \(z\in\mathbb R^d\) and all \(x'\in S\). So isolated points, accumulation points and interior points of \(S\) are all covered, and also \(S=\mathbb R^d\) and \(S=\mathbb R^d\times\mathbb Z\) (Section 6). The constant depends only on \(k,d\).
* Periodic case: the mean is taken over functions that are uniformly bounded on balls. One even has \(|\tilde f|_k\le|f|_k\). The jets on \(S\) are kept, because \(\tilde f\in C^{k-1}\) and \(\tilde f(z)-P_x(z)=O(|z-x|^k)\).
* (1.3) is well defined modulo constant fields, because \(\mathcal W_S(P+p)=\mathcal W_SP+p\). (1.5) is right; both indicators are needed.

**(b) Theorem 1'.** Correct.
* (2.1): \(y'\ne x\), because the difference at \(y'\) is not \(0\); \(\frac\kappa2\ge1/\lceil2/\kappa\rceil\); \(q_\kappa\le C\kappa^{-d}\).
* (2.2): \(\prod_{j<a}\frac{n-1-j}{L-1-j}\le(\frac{n-1}{L-1})^a\le(\frac nL)^a\); the union is over at most \(M_1^a\) sets of \(a\) labels and \(N+1\) scales; \(\kappa=\frac1n\) gives \(\lceil2/\kappa\rceil=2n\).
* The second and the third summand of the pairing together cost at most \(\frac{3\delta}8\). (2.4) uses \(\mathbb P(i\in\mathbf J)=\frac nL\). (2.5) gives at most \(\frac\delta4\).
* The order of choice is \(a\to A\to r\to n\to r_1,M_1\to L_0\). The numbers \(A,r,n\) do not depend on \(L\), \(N\) or \(M_F\). There is no circle.
* Exponents in (ii): \(A\le2^{k+1}a\), \(r\le Ca\), \(n\le Ca^{p'+1}\), \(M_1\le Cn^{d+p}\), so \(nM_1\le Ca^{(p'+1)(p+d+1)}\).

**(c) Theorem 2' and Corollary 3.1.** Correct, for signs and for Gaussian variables.
* Step 1: \(\#Y_j\le(3\cdot2^j)^d\), at most \((18\cdot4^j)^d\) pairs, and \(\sum_j2e^{-j-1-t^2}\le2e^{-t^2}\).
* Step 3: Hölder with exponents \(4,4,2\). The bound does not depend on \(n\) and tends to \(0\) for \(\sigma\to\infty\), uniformly in \(N\ge1\).
* Step 4: the same \(A\) is used in every step, and the sum telescopes.

**(d) Section 4.** Correct.
* (4.1)–(4.4): \(h\le\frac12\), so \(N\ge1\); the Fourier coefficient of \(v_m\) at \(|j|=m\) is \(1\); \(\|v_m\|_{L^1}\le3\).
* Theorems 1 and 2: the number of scales is at most \(\log_2m+C(1+\log\frac1\delta)\) and \(\log_2m+C(1+\log\Gamma)\), respectively. The cases \(m=1,2\) of Theorem 2 are fine. The inequalities of Section 7 (\(\log m\ge c_AL^A\), \(\ge\exp(cL^{1/e})\), \(\ge\exp(cn)\)) follow, since \(\log m>1\) for \(m\ge3\).
* Remark 4.1(a), (b): correct. Local reflexivity is used first for \(Z^*\) and then for \(Z\), in the right order. The constants are \(\frac\delta2,\frac\delta4,\frac\delta8\).
* Remark 4.2(a): correct. \(S\ne\emptyset\), and \(\partial^\beta f=0\) almost everywhere on \(S\) for \(f\in X_S\), \(|\beta|=k\). (The decomposition method is not needed for the main statement: \(\ell_\infty(X)\) is isomorphic to a complemented subspace of \(\ell_\infty(W_0^M)\cong\ell_\infty(W_0)\cong X_S\), and \(X_S\) is complemented in \(X\).)
* Remark 4.2(b), checked with particular care: correct.
  * *Diagonal choice.* For each \(t\) only finitely many triples \((D,\varepsilon,r)\) have \(\max(r,\max D)\le t\), and the coefficients lie in compact simplices. So one can have \(\sum_i|\lambda_i^{L_t}-\lambda_i|\le\frac1r\) for all these triples, which gives \(\frac2r\). Also \(L_t\ge t\), so \(x_i^{L_t}\) exists for \(i\le t\).
  * *Coordinate \(t\) with \(\min D_b\le t<\max D_b\).* Only a part of the convex combination is present; its norm is at most \(1\). The intervals \([\min D_b,\max D_b)\) are disjoint, so this happens for at most one \(b\). For \(t\ge\max D_b\) we have \(t\ge r\), so the bound \(\frac2r\) applies. Hence \(\|x\|\le\frac1r(r\cdot\frac2r+1)=\frac3r<\frac4r\).
  * *Last sentence on \((y_i)\).* The coefficients converge along \(\mathcal U\) in a compact simplex, the functionals converge weak*, and the norm is weak* lower semicontinuous. So the sentence is right.

**(e) Lemma 5.1, Theorem 3 and the bracket.** Correct.
* Lemma 5.1: the sets are open and closed, because every \(I_j\) is finite; \(\kappa\mapsto i_\kappa\) is injective, because the \(I_j\) are disjoint.
* Theorem 3: \(\varepsilon(4c_2+3)=\frac\delta2\). \(G_{\mathbf i}^\sharp\) is lower semicontinuous, so \(S_{\mathbf i}\) is closed. The points \(x\) and \(y\) are estimated separately, which gives the factor \(2\varepsilon\). The expectation is a finite sum, so it can be interchanged with a finitely additive measure. \(\frac\delta2\le2c_2\mathbb P+\frac\delta4\) gives \(p_0=\delta/(8c_2)\).
* The bracket is correct; proof in F2.

**(f) Remarks 5.2, 5.3, 5.4.**
* 5.2: correct. \(|\theta-\theta'|\ge\frac23 4^{-j}\), the tail is at most \(\frac43 4^{-j}\), and the slope is exactly \(1\) when one digit is changed. A simpler example for the first sentence (optional): \(f_i(x)=r_i^k\psi((x-2^{-i}e_1)/r_i)\), \(i\ge1\), \(r_i=2^{-i}/10\), \(\psi=1\) near \(0\), \(\operatorname{supp}\psi\subset B(0,2)\). The supports are disjoint, so \((f_i)\) is weakly null, but \(f_i^\sharp(0)\ge10^{-k}\) for all \(i\).
* 5.3: correct, with \(m_i\ge1\).
* 5.4: (a) and (b) are correct. The conclusion in Sections 0 and 7 needs F1.

**(g) Theorem 4.** Correct.
* Same layer: only \(l=\lambda\), \(|\gamma|\le j-1\) gives a term, and \(j-|\gamma|=k-|\gamma|-\lambda\).
* Different layers: \(D\ge1\), the two terms are at most \(C\) and \(CD^{k-1-|\gamma|-l}\).
* \(j=k\) (\(\lambda=0\)) is included. \(j\ge1\) is needed, so that \(\lambda\le k-1\) and the jets determine \(\partial_s^\lambda f\) on \(S\).
* DPP: \((1,2)\to(k,3)\) with \(j=1\), then \((k,d)\to(k,d+1)\) with \(j=k\). The relation of Theorem 4 generates a partial order on the pairs.

**(h) Literature.** See Section 5.

**(i) Simple cases and attempts to find a counterexample.** Nothing contradicts the theorems.
* \(d=1\): \(W^{k,\infty}(\mathbb T)\cong\ell_\infty\), and there \(n\le C\Gamma^2\) by Grothendieck's theorem (the 2-summing norm of \(\mathrm{id}_{\ell_2^n}\) is \(\sqrt n\)). Theorem 2 is weaker, so there is no conflict.
* \(n=1\) in Theorem 2 only needs \(K\ge1/\log2\). For \(m=1\) we have \(n\le\dim\mathrm{Pol}_1=3^d\).
* \(L=1\), \(M_F(r)=0\), \(M_G(r)=0\), \(p=p'=0\): the formulas stay correct.
* *The condition on \(M_F\) cannot be dropped in Theorem 1'(i).* Take \(d=k=1\), \(x_i\) the primitive of the Rademacher function \(r_i\) and \(\langle f,y_i\rangle=\int f'r_i\), \(i\le L\). Then \(\langle x_i,y_i\rangle=1\) and \(M_G(r)=r^2\), and about \(L\) scales are enough. The function \(x_i\) has slopes \(\pm1\) at all scales finer than \(2^{-i}\). So at the fine scales all labels are active, and (2.1) fails, as it must.
* *The condition on \(M_G\) cannot be dropped.* Take \(L\approx2^{Nd}\) disjoint bumps at the scale \(2^{-N}\) with norming functionals. Then \(M_F(r)=Cr\), but \(N\approx\frac1d\log_2L\).
* The constants must grow with \(d\): \(\mathrm{Lip}(\mathbb R^d)\) contains a 1-complemented copy of \(\ell_2^d\) (linear functions; means of the gradient). The text claims constants that depend on \(k,d\), so there is no conflict.

## 4. Second derivations

### 4.1 Theorem 1' (the most critical step), with independent labels and without (1.4), (1.5)

Let \((P^i),(y_i)\) be a system with \(\langle P^i,y_i\rangle\ge\delta\), and let \(a\), \(A=2^k(a+1)\), \(r,n\) as in (2.5), \(M_1,r_1\) be as in the text. Let \(i_1,\dots,i_n\) be independent and uniformly distributed on \(\{1,\dots,L\}\); repetitions are allowed. Let \(G=\sum_{\kappa\le n}P^{i_\kappa}\) and \(H=G^{(A)}\). Fix \(\kappa\) and a label \(l\), and condition on \(i_\kappa=l\).

*Bad points.* If \(x\notin S_A(G)\), then for some \(s\) at least \(a+1\) indices \(\kappa'\) satisfy \(\varphi_{i_{\kappa'}}(x,s)>\frac1n\) (otherwise \(|\partial^\alpha(G_x-G_y)(x)|\le(a+n\cdot\frac1n)R_s^{k-|\alpha|}\) in the shell \(s\), for all \(s\)). So at least \(a\) indices \(\kappa'\ne\kappa\) do. By (2.1) and independence
\[
\mathbb P(x\notin S_A(G)\,|\,i_\kappa=l)\le(N+1)\binom{n-1}a\Bigl(\frac{M_1}L\Bigr)^a\le(N+1)\Bigl(\frac{nM_1}L\Bigr)^a=\wp .
\]

*The conditional mean of \(H\) is close to \(P^l\) in norm.* Let \(\omega=(x,x',\alpha)\in\Omega_E\). The functional \(P\mapsto w_P(\omega)\) is in \(B_{\mathcal J(E)^*}\), so by (0.1) \(\frac1L\sum_i|w_{P^i}(\omega)|\le\frac1{r_1}+\frac{M_F(r_1)}L\). And \(w_H(\omega)=w_G(\omega)\) if \(x,x'\in S_A(G)\), while always \(|w_H(\omega)-w_G(\omega)|\le c_2A+n\). So
\[
\bigl|\mathbb E[w_H(\omega)\,|\,i_\kappa=l]-w_{P^l}(\omega)\bigr|\le(n-1)\Bigl(\frac1{r_1}+\frac{M_F(r_1)}L\Bigr)+2(c_2A+n)\wp\qquad\text{for every }\omega .
\]
This is a bound for \(\|\mathbb E[H|i_\kappa=l]-P^l\|_E\). It is at most \(\frac{3\delta}8\) if \(L\ge8nM_F(r_1)/\delta\) and \(2(c_2A+n)\wp\le\frac\delta8\). Then \(\mathbb E\langle H,y_{i_\kappa}\rangle\ge\frac{5\delta}8\) for all \(\kappa\le n\).

*Upper bound.* Let \(\varrho_0=n-\#\{i_1,\dots,i_n\}\) be the number of repetitions; \(\mathbb E\varrho_0\le\binom n2\frac1L\le\frac{n^2}{2L}\). For every outcome (0.1) gives \(\frac1n\sum_\kappa|\langle H,y_{i_\kappa}\rangle|\le c_2A\bigl(\frac1r+\frac{M_G(r)}n+\frac{\varrho_0}n\bigr)\). The mean is at most \(\frac\delta4+\frac{c_2An}{2L}\le\frac{3\delta}8\) if \(L\ge4c_2An/\delta\). This is a contradiction.

*Conclusion.* For \(L\ge\max(8nM_F(r_1)/\delta,\,4c_2An/\delta)\) we have \(\wp>\delta/(16(c_2A+n))\), which is (2.6). Part (i) follows. For (ii) the only new condition is \(L\ge4c_2An/\delta\), and \(An\le Ca^{p'+2}\le Ca^e\), because \(e\ge2(p'+1)\ge p'+2\). So the exponent \(e=(p'+1)(p+d+1)\) is confirmed. \(\square\)

### 4.2 Theorem 3 without Lemma 5.1 and without finitely additive measures

Start from the reductions and from (5.1), with \(\varepsilon=\delta/(2(4c_2+3))\).

*Choice of \(q\).* Let \(K=B_{X_0^{**}}\times\prod_jI_j\) (weak* topology, finite discrete sets); this space is compact. Let \(Y_\kappa(g,(i_j))=|\langle g,y_{i_\kappa}\rangle|\). These functions are continuous on \(K\) and at most \(1\). At every point of \(K\) they tend to \(0\), because \(i_\kappa\to\infty\) and \((y_i)\) is weakly null. So \(Y_\kappa\to0\) weakly in \(C(K)\). By Mazur's theorem there are \(q\) and \(\lambda_\kappa\ge0\), \(\sum_{\kappa\le q}\lambda_\kappa=1\), with \(\sum_{\kappa\le q}\lambda_\kappa Y_\kappa\le\delta/(8c_2)\) on \(K\).

*Lower bound.* Let \(\mathbf i\) and \(F_{\mathbf i}\) be as in the text, for this \(q\). For \(\kappa\le q\), \(l\in I_\kappa\) and every \(\omega=(x,y,\alpha)\in\Omega\) the estimates of the text give \(\mathbb E[|w_{F_{\mathbf i}}-w_{f_l}|(\omega)\,|\,i_\kappa=l]\le\varepsilon+(2c_2+1)2\varepsilon=\frac\delta2\). The conditional mean of \(F_{\mathbf i}\) is a finite average, so it belongs to \(X_0\), and \(\|\mathbb E[F_{\mathbf i}|i_\kappa=l]-f_l\|_*\le\frac\delta2\). Hence \(\mathbb E\langle F_{\mathbf i},y_{i_\kappa}\rangle\ge\frac\delta2\) for all \(\kappa\le q\), and \(\mathbb E\sum_\kappa\lambda_\kappa\langle F_{\mathbf i},y_{i_\kappa}\rangle\ge\frac\delta2\).

*Upper bound.* For every \(\mathbf i\), with \(g=F_{\mathbf i}/(2c_2)\in B_{X_0}\), \(\sum_\kappa\lambda_\kappa\langle F_{\mathbf i},y_{i_\kappa}\rangle\le2c_2\cdot\frac\delta{8c_2}=\frac\delta4\). This is a contradiction. \(\square\)

### 4.3 Corollary 3.1 by duality, without the iteration of Step 4

Let \(y_1,\dots,y_n\in\mathcal J(E)^*\) and \(T=\sup\{\sum_i\langle P^i,y_i\rangle:|||\mathbf P|||\le1\}\); then \(T\le\sum_i\|y_i\|<\infty\). Steps 1–3 give for every such \(\mathbf P\)
\[
\sum_i\langle P^i,y_i\rangle=\mathbb E\Bigl\langle F'_\xi,\sum_i\xi_iy_i\Bigr\rangle+\sum_i\langle P^i-h^i,y_i\rangle\le c_2A\,\mathbb E\Bigl\|\sum_i\xi_iy_i\Bigr\|+\tfrac12T .
\]
So \(T\le2c_2A\,\mathbb E\|\sum\xi_iy_i\|\). With \(P^i=c_iQ^i\) this is (i), and with \(P^i=a(e_i)\), \(y_i=b^*(e_i)\) it is (ii). \(\square\)

### 4.4 Remark 4.2(b) without a diagonal choice

For moduli given by cardinalities equal weights are enough. For \(D\subset\{1,\dots,L\}\) and signs \(\varepsilon_i\) summation of (0.1) gives, for all \(r\),
\[
\Bigl\|\frac1{\#D}\sum_{i\in D}\varepsilon_ix_i^L\Bigr\|\le\frac1r+\frac{M_F(r)}{\#D},\qquad\Bigl\|\frac1{\#D}\sum_{i\in D}\varepsilon_iy_i^L\Bigr\|\le\frac1r+\frac{M_G(r)}{\#D}.
\]
Let \(V=\ell_\infty(X)\) with the coordinates \(L=1,2,\dots\). Let \(x_i\in B_V\) have the coordinates \(x_i^L\) for \(L\ge i\) and \(0\) for \(L<i\), and let \(y_i=w^*\text{-}\lim_{L\to\mathcal U}y_i^L\circ p_L\). For finite \(D\subset\mathbb N\) the coordinate \(L\) of \(\frac1{\#D}\sum_{i\in D}\varepsilon_ix_i\) is \(\frac1{\#D}\sum_{i\in D,\,i\le L}\varepsilon_ix_i^L\), and its norm is at most \(\frac1r+\frac{M_F(r)}{\#D}\) again. The same bound with \(M_G\) holds for \((y_i)\), by weak* lower semicontinuity. So \(\#\{i:|\langle x_i,u\rangle|>\frac2r\}\le rM_F(r)\) for \(u\in B_{V^*}\), and \(\#\{i:|\langle u'',y_i\rangle|>\frac2r\}\le rM_G(r)\) for \(u''\in B_{V^{**}}\). Both sequences are weakly null, and \(\langle x_i,y_i\rangle=\lim_{\mathcal U}\langle x_i^L,y_i^L\rangle\ge\delta\). \(\square\)

### 4.5 Theorem 4 with an explicit operator, without Whitney's theorem and invariant means

Let \(\varrho\in C_c^\infty(\mathbb R^d)\), \(\int\varrho=1\), \(u(x,s)=\int g(x-sy)\varrho(y)\,dy\), let \(\eta\in C_c^\infty((-\frac12,\frac12))\) with \(\eta=1\) near \(0\), and
\[
\mathcal Eg(x,s)=\sum_{\nu\in\mathbb Z}\eta(s-\nu)\frac{(s-\nu)^\lambda}{\lambda!}\,u(x,s-\nu),\qquad\lambda=k-j .
\]
*Estimate.* If at most \(j\) derivatives fall on \(u\), they can be put on \(g\). After \(j\) derivatives \(u\) is a finite sum of terms \(\int\partial^\beta g(z)|s|^{-d}\varrho_\beta(\frac{x-z}s)dz\), \(|\beta|=j\), \(\varrho_\beta\in C_c^\infty\), and each further derivative costs a factor \(|s|^{-1}\). So \(|\partial_x^\gamma\partial_s^bu(x,s)|\le C|s|^{-(|\gamma|+b-j)_+}\|g\|\) for \(0<|s|\le1\). By periodicity it is enough to look at a neighbourhood of \(s=0\).

*Order \(k\).* Let \(|\gamma|+l=k\). Near \(s=0\) the terms of \(\partial_x^\gamma\partial_s^l(s^\lambda u)\) are multiples of \(s^{\lambda-i}\partial_x^\gamma\partial_s^{l-i}u\), \(i\le\min(l,\lambda)\). They are at most \(C|s|^{\lambda-i-(k-i-j)}\|g\|=C\|g\|\).

*Order \(m=|\gamma|+l\le k-1\).* If \(m-i\le j-1\), the term is continuous on \(\mathbb R^{d+1}\). If \(m-i\ge j\), it is at most \(C|s|^{\lambda-i-(m-i-j)}\|g\|=C|s|^{k-m}\|g\|\to0\). So all derivatives of order at most \(k-1\) extend continuously across \(s=0\), and \(\mathcal Eg\in W^{k,\infty}(\mathbb T^{d+1})\) with norm at most \(C\|g\|\).

*Trace.* \(\partial_s^\lambda\mathcal Eg(x,0)=u(x,0)=g(x)\), because the terms with \(i<\lambda\) are at most \(C|s|^{\min(\lambda-i,j)}\|g\|\to0\) (\(j\ge1\)). \(\square\) For \(j=k\) one can simply take \(\mathcal Eg(x,s)=g(x)\).

## 5. Literature (point (h))

I searched arXiv, Hexagon, Zenodo, open journal pages and the web on 30 December 2026. Such a search cannot prove that a result is new. I read the items below at the place cited. The arXiv and Hexagon items of 2026 are not refereed.

**Is a theorem of the text known?**
* *Theorems 1, 1' and 3:* I found nothing like them.
* *Theorems 2, 2' and Corollary 3.1:* for \(k=1\) they are in `NOTE-TREES-AND-SCALES.md`, as the text says. Elsewhere I found no bound of the type \(\sqrt{\log\log}\) for the cotype 2 constant, and no estimate for the number of scales of complemented copies of \(\ell_2^n\).
* *The DPP of \(W^{k,\infty}(\mathbb T^d)\), \(d\ge2\):* I found no paper that decides it, for any \(k\ge1\).
* *Theorem 4:* I did not find it stated. It is a direct corollary of the classical linear Whitney theorem for \(p=\infty\) (one hyperplane, one normal derivative). The sentence of the text, "a routine application of known extension techniques", is fair.

**Related results.** None of them contradicts the text.
* *Source of the question.* J. Bourgain, Studia Math. 77 (1984), 246–253. The DPP of the duals of \(A(B_d)\), \(A(\mathbb D^d)\), \(C^{(k)}(\mathbb T^d)\) is derived from Theorem 1 there. The Introduction has the sentence on the biduals (F4). Section 5, Remark 2, announces that the dual of \(C^{(k)}(\mathbb T^d)\) is the sum of a separable space and an \(L^1(\mu)\)-space.
* *Preduals.* F. Mason, arXiv:2609.28842v1 (23 September 2026), Theorem 1 and Corollary 2: \(\mathcal F(M)\) has the DPP for \(M\subset\mathbb R^d\). S. Hamad, hexagon:2612.05193v1 (21 December 2026), Theorems 1–3: positive and negative results on the DPP of \(\mathcal F(X)\) for infinite-dimensional \(X\). In general the DPP does not pass from a space to its dual, so these results do not decide the question for \(\mathrm{Lip}_0(\mathbb R^d)=\mathcal F(\mathbb R^d)^*\).
* *Grothendieck property.* S. Hamad, hexagon:2612.02454v1 (15 December 2026), Abstract: \(\mathrm{Lip}_0(X)\) has the quotient \(c_0\) if \(\dim X\ge2\). This says nothing on the DPP.
* *The endpoint \(p=1\).* J. Pham, arXiv:2612.15855v1 (9 December 2026), Theorem 1.1: \(W^{k,1}(\mathbb T^n)\) has a complemented \(\ell_2\) if and only if \(n\ge4\). His Introduction reports an announcement of F. Nazarov (joint work with K. Kazaniecki and M. Wojciechowski): the homogeneous space \(\dot W^{1,1}(\Omega)\) fails the DPP for \(n\ge2\). For \(k=1\) see also S. Hamad, hexagon:2612.01084v2, Theorem 1.1.
* *Isomorphic classification.* A. M. Skvortsov, hexagon:2612.01236v1 (11 December 2026), Theorem 2.1, Proposition 2.5: necessary conditions for surjections \(C^k([0,1]^n)\to C^u([0,1]^m)\), and for weak*-continuous surjections of the spaces \(W^{k,\infty}\). These are only obstructions. Theorem 4 satisfies them, since \(\binom{d+k}k>\binom{d+j-1}j\).
* *Traces.* P. Shvartsman, arXiv:1607.01660v2, (1.2), quotes the Whitney–Glaeser theorem for jets on arbitrary closed sets, \(p=\infty\).
* *Remark 4.2(a) for \(k=1\).* L. Candido, M. Cúth, M. Doucha, J. Funct. Anal. 277 (2019), 2697–2727, arXiv:1809.09957v2, Theorem 0.2 (quoted there from P. L. Kaufmann) and Theorem 1.13: \(\mathrm{Lip}_0(X)\) is isomorphic to its \(\ell_\infty\)-sum, for Banach spaces \(X\).
* *Cotype 2 of the dual.* J. Bourgain, Acta Math. 152 (1984), Section 6, remark (4), names spaces of continuously differentiable functions as natural candidates for extensions of his results on the disc algebra. M. Mendel, A. Naor, Ann. of Math. 168 (2008), 247–298, Introduction: it is "an intriguing open problem" whether \(\mathrm{Lip}([0,1]^2)^*\) has cotype 2. S. Dilworth, D. Kutzarova, M. Ostrovskii, T. Speckhofer, arXiv:2609.31542v1 (25 September 2026), Introduction: the problem of the cotype of \(\mathrm{TC}(\mathbb R^2)\) "remains open". S. Hamad, hexagon:2612.01241v2, after Corollary 6.2: the proof "leaves open whether \(\mathcal F(\mathbb R^2)\) has finite cotype". C. Gartland, M. Ostrovskii, arXiv:2602.14852v1 (16 February 2026), Theorem 1.1: the \(L_1\)-distortion of \(\mathrm{TC}(\{0,\dots,n\}^2)\) is \(\Theta(\log n)\); this is compatible with Corollary 3.1.
* *Weak compactness in \(W^{k,\infty}(\Omega)\).* C. Chen, S. S. Zhang, Mathematics 14(5) (2026), 918, Theorem 11. No statement on the DPP; compatible with Remark 5.4.

**Quotations in the text.** Exact, and used with the right hypotheses: from [P] the title, the date, systems, property (L) and Lemma 8 (with \(\frac34\)); from `NOTE-TREES-AND-SCALES.md` Theorem 5, Corollaries 6 and 7 and Lemma 2.3. The sentence on the status of the reduction agrees with the sheet of P035. The description of `NOTE-LIPSCHITZ-INTERVAL-CANTOR.md` and `NOTE-COTYPE-STRIPS.md` agrees with their introductions, which is all that I read of these two files.

## 6. Tests (evidence, not proof)

The programs are in `checks/number-of-scales-audit`.
* `hyper.py`, `hyper24.py`: (2.2) in 128040 exact hypergeometric cases, no violation (largest ratio to the bound 0.58); (2.4) by complete enumeration.
* `s2_check.py`: the counting steps of 4.1 by complete enumeration for small \(L,n\), no violation.
* `c3.py`: (1.2) with extreme jets, ratio to the bound at most 0.58.
* `whitney1d.py`: the literal operator of Lemma 1.1 for \(d=1\), \(k=1,2,3\), with 40 digits. The ratio \(|f|_k/\|P\|_S\) does not grow when \(S\) has clusters at the scales \(2^{-3},\dots,2^{-29}\).
* `t2prime.py`: Theorem 2' for \(k=d=1\) with all \(2^n\) signs, \(n=4,9,12\). The iteration gives \(\mathbb E[\xi_iF_\xi]=P^i\) up to \(3\cdot10^{-14}\).
* `t4_jets.py`, `t4_mollifier.py`: the jet field of Theorem 4 with exact rational numbers (\(d=1\), \(1\le j\le k\le5\)); an operator as in 4.5, with a Gaussian kernel, symbolically for \(k\le4\). All normalised quantities stay bounded, and the trace is right.
* `r52.py`: Remark 5.2 exactly; the largest quotient is \(1.988<2\).
* `f1_example.py`: the simple example in (f), exactly. `f1d_check.py`: the choice of the labels and scales in F1(d), on 4755 random small families of sets, no violation.

## 7. Limits of this audit

The auditor is an AI agent; this report does not replace a refereeing by a human expert. The literature search is limited to open sources and to the queries that I tried. I did not check the half of the reduction from \(C^{(k)}(\mathbb T^d)^{**}\) to \(W^{k,\infty}(\mathbb T^d)\) which the text does not use, and I did not check the proofs in [P] and [T] beyond the quoted statements. The heuristic remarks in Section 7 of the text are marked there as not proved, and I give no verdict on them.
