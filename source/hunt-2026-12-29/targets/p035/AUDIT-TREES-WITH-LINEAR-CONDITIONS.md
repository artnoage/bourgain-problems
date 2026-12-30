*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version of `NOTE-TREES-WITH-LINEAR-CONDITIONS.md`, the whole text. The findings 1 to 7 and 9 are carried out in the published version; finding 8, which was optional, is added there at the end of Remark 4. Section 9 is an addition of the auditor; the AI agent that prepared the publication read it line by line and found no error. sha256 of the original report: ae84666756f1c8a139f7e8d67020c8913c4a2f152722d32649d2e6cedc744b04.*

# Audit of `NOTE-TREES-WITH-LINEAR-CONDITIONS.md`

**Object.** The audited version of the note, "Bounded scalar functions on trees with linear constraints on the increments: the predual is a GT space of cotype 2", 40349 bytes, sha256 `85db564b04f7a3623f27ad14c79561c2ae42358b124a24e30f096d1ce82471f9` (checked after copying). Audit of the whole text, 30 December 2026. The auditor is an AI system.

**How it was done.** The text was read completely six times. Every step was derived again by hand before any numerical test was made. No report of another reader was looked for or seen. Computations served only as a search for errors; they are not used in any argument below.

---

## 0. Result

**No mathematical error was found, and I could not break any statement.** Theorem H1, Lemmas 1 to 5, Corollaries 1 to 3 and Remark 4 are proved as stated. The constants are chosen in a correct order and are absolute; nothing depends on the depth of \(T\), on \(|T|\), on \(n\) or on \(\kappa_0\). The most critical step (the estimate of \(I_4\) by Lemma 3(b), (c), Lemma 5(a) and the cancellation (2.2)) is confirmed by a second derivation with explicit constants (Section 4 of this report).

What has to be changed is small: references, credits, and a few words (Section 2 of this report). No mathematical repair is needed.

**Verdict on the whole text: VALID WITH MINOR FIXES.**

---

## 1. Verdicts

| Item | Verdict |
|---|---|
| Section 0: definitions, duality, \(\mathfrak d\) | VALID |
| 1.1 (finite forests), 1.2 (functionals on the leaves) | VALID |
| 1.3: (1.1), (1.2) | VALID |
| 2.1: \(f\), \(v\), (2.1), choice of \(\mu_\xi\) | VALID |
| Lemma 1 | VALID |
| 2.2: \(\nu\), \(\beta\ge0\), (2.3) | VALID |
| Lemma 2 | VALID |
| (3.1), (3.2), (3.3), the functions \(\chi,\varphi,p,H\) | VALID |
| Lemma 3 (a), (b), (c), (d) | VALID |
| Lemma 4 | VALID |
| Lemma 5 (a), (b), (c), with (3.4), (3.5) | VALID |
| 4.1 to 4.6, **Theorem H1** | VALID |
| **Corollary 1** (a), (c) | VALID |
| **Corollary 1** (b), (d) | VALID WITH MINOR FIXES (references; Findings 1, 2, 9) |
| **Corollary 2** | VALID |
| **Corollary 3** (a), (b) | VALID (a credit is missing in (b); Finding 5) |
| **Remark 4** | VALID |
| Section 6 and the sentences on earlier work | VALID WITH MINOR FIXES (Findings 1, 3 to 6) |
| **Whole text** | **VALID WITH MINOR FIXES** |

---

## 2. Findings

All findings are minor. None of them touches a proof.

**1. Corollary 1(b), last sentence in parentheses, and Section 6 (reference to Pisier).** The text cites [Pi, Proposition 1.11] for the equivalence of (H) with "GT and cotype 2". That proposition is stated for a space \(X\) with the property "(i) \(X^*\) is of cotype 2 and verifies Grothendieck's theorem". Here the space with these properties is \(X_*(T,W)\), which need not be a dual space. The form that is needed is the first remark after the proposition ("Proposition 1.11 remains valid if we replace \(X^*\) by \(X\) in (i) and \(X\) by \(X^*\) in (ii) and (iii)"). Also, (H) is not one of the conditions there; it is the dual form of (ii), by [Pi, Remark 1.5]. Condition (ii) for \(X_*(T,W)^*=X(T,W)\) is exactly Corollary 1(c). *Seriousness:* reference only; the sentence is not used.
*Text:* "(That a space is a GT space of cotype 2 if and only if (H) holds for it with some constant is due to Pisier: [Pi, Proposition 1.11 and the first remark after it, together with Remark 1.5]. This is not used here.)"

**2. Corollary 1(b) (Maurey's theorem without a reference).** *Text:* "by a theorem of Maurey [Pi, Theorem 1.10] …, and by Pietsch's theorem, applied on the compact space \(\{1,\dots,N\}\), there are \(\lambda_j\ge0\) …". The hypotheses are satisfied: \(\ell_\infty^N=C(\{1,\dots,N\})\), and cotype 2 is part (a). *Seriousness:* reference only.

**3. The remark on [DKOS] after Corollary 2.** In [DKOS] the functions \(z_j=P_wx_j\) depend on an auxiliary number \(\eta>0\) in the weight \(w\), and the inequality proved there is \(\int(\sum_j|z_j|^2)^{1/2}\le K_{1/2}B\sqrt{\mathcal A(\mathcal A+\eta)}\) with \(\mathcal A=\mathbb E\|\sum_j\varepsilon_jx_j+Y\|\). So the sentence in the text is correct after a choice of \(\eta\). *Text:* "(the functions \(z_j\) in the proof of Theorem 2 there, with \(\eta=\mathbb E\|\sum_j\varepsilon_jx_j+Y\|\) if this number is not \(0\), lie in \(x_j+Y\) and satisfy …)". *Seriousness:* a comment, not used in any proof.

**4. After Corollary 3: "it can also be derived from the proofs in [DKOS] and [DJKOS]".** This is true, but a reason is needed. In [DJKOS] the space \(\mathcal F(G)\) is embedded into a quotient \(L_1^N/Y\), and the GT property does not pass to subspaces. It passes to complemented subspaces, and \(\mathcal F(G)\) is \(1\)-complemented in \(L_1^N/Y\): with the notation of the proof of [DJKOS, Theorem 1.3], \(\mathbb E_G(Y)\subset U(Z(G))\subset Y\), so \(z+Y\mapsto\mathbb E_Gz+U(Z(G))\) is a well defined projection of norm 1. For general lengths one approximates as there. *Text:* "…; it can also be derived from the proofs in [DKOS] and [DJKOS], because in the proof of [DJKOS, Theorem 1.3] \(\mathcal F(G)\) is \(1\)-complemented in a quotient of \(L_1\) by Haar functions (up to an approximation of the lengths)". The note in the list of references ("read: introduction, Lemma 3.2 with its proof") must then include the proof of Theorem 1.3. *Seriousness:* a comment, not used in any proof.

**5. Corollary 3(b) (missing credit).** The graphs \(H_k\) are known as recursive families of graphs. The composition \(H\oslash G\) is due to J. R. Lee and P. Raghavendra, *Coarse differentiation and multi-flows in planar graphs*, Discrete Comput. Geom. 43 (2010), 346–362. The transportation cost spaces of such families were studied by S. J. Dilworth, D. Kutzarova and M. I. Ostrovskii, *Lipschitz-free spaces on finite metric spaces*, Canad. J. Math. 72 (2020), 774–804 (arXiv:1807.03814, Definitions 1.4 and 1.6, Section 4.1 and Theorem 4.2), under conditions which include "Each path joining the top and the bottom is geodesic". These authors prove lower bounds for the distance to \(\ell_1^d\), nothing on cotype or GT. *Text (add after the definition of \(H_{k+1}\)):* "These are the recursive families of graphs of Lee and Raghavendra; their transportation cost spaces were studied by Dilworth, Kutzarova and Ostrovskii, Canad. J. Math. 72 (2020)." (I read the arXiv version of the second paper at the places given; the first one is cited from there.) *Seriousness:* a missing credit; the proof is not concerned.

**6. Section 6, "What is due to others" (history of quotients of \(L_1\)).** The text should say that quotients of \(L_1\) which are GT spaces of cotype 2 have a long history. The introduction of [DKOS] itself names Kislyakov (1976), Pisier (1978), Bourgain (1984) and Bourgain–Davis (1986). There is also a general criterion: Q. Xu, *Some properties of the quotient space \(L^1(\mathbf T^d)/H^1(D^d)\)*, Illinois J. Math. 37 (1993), 437–454, Proposition 11: if \(X\subset L_1(\mu)\) is closed and the couple \((X(\ell_1),X(\ell_p))\) is \(K\)-closed in \((L_1(\ell_1),L_1(\ell_p))\) for some \(p\in(1,\infty)\), then \(L_1(\mu)/X\) is a GT space of cotype 2. See Section 5 of this report for more. *Text (add):* "Quotients \(L_1/Y\) that are GT spaces of cotype 2 have been studied since Kislyakov (1976) and Pisier (1978) (reflexive \(Y\)) and Bourgain (1984) (\(L_1/H^1\)); a general criterion in terms of \(K\)-closedness is [Xu, Proposition 11]. I did not find the case of general martingale difference conditions there." *Seriousness:* missing history; the proof is not concerned.

**7. The sentence after Theorem H1.** "The constant depends neither on the depth of \(T\) nor on the spaces \(W_Q\)." The constant in (H) is \(C_0\sqrt{\mathfrak d}\), and \(\mathfrak d\) contains \(\dim W_Q\). *Text:* "\(C_0\) is absolute. So the constant in (H) depends on \((T,W)\) only through \(\mathfrak d\), and not on the depth of \(T\)." *Seriousness:* wording.

**8. Remark 4, Gaussian case (optional).** (i) The detour over the proof of Corollary 1(d) is not needed. With \(f_i=Re_i\) and the functionals \(y_i(x)=\langle Sx,e_i\rangle\) one has \(\langle f_i,y_i\rangle=1\) and \(\|\sum_i\xi_iy_i\|=\sup_{\|x\|\le1}\langle\xi,Sx\rangle\le4|\xi|\). So (H) gives \(n\le4K\,\mathbb E|\xi|\le4K\sqrt n\), that is \(K\ge\sqrt n/4\). (The text gives \(K\ge\sqrt n/8\), which is correct, too.)
(ii) The last sentence of the remark ("For the Gaussian version of Corollary 1(a) I do not know the right order") can be replaced by an answer: the order is again \(\sqrt{\mathfrak d}\). The unit vectors of \(\ell_\infty^{n+1}\) give only \((\mathfrak d/\log(1+\mathfrak d))^{1/2}\), but the full order is obtained if the \(2^n\) sign vectors of Remark 4 are replaced by about \(e^{k/\log k}\) random sign vectors in \(\{-1,1\}^k\). A short proof is in Section 9 of this report. *Seriousness:* none; this is an addition, not a correction.

**9. Small editorial points.**
(i) Corollary 1(d): write "Let \(0\le s<a_n(SR)\)", and define \(a_n(U)=\inf\{\|U-V\|:\operatorname{rank}V<n\}\).
(ii) The title and Section 6 speak of "the predual(s)". The proof treats the canonical predual \(X_*(T,W)\). The statement is true for every predual \(Z\) (if \(Z^*\cong X(T,W)\), then \(Z^{**}\cong X_*(T,W)^{**}\), and by local reflexivity both properties pass from a space to its bidual and from the bidual to the space). One sentence would help.
(iii) 2.1: for the Borel choice of \(\mu_\xi\) one line can be added: the set of all \((\xi,\mu)\) with \(\mu\) minimal is closed, the smallest Euclidean norm is a lower semicontinuous function of \(\xi\), so the graph of the choice is a Borel set, and a function with a Borel graph is a Borel function.

---

## 3. The proof, step by step

Notation as in the text. Only the points at which something could go wrong are listed; the remaining steps were checked and are routine.

### (a) Section 1

* **Reduction to finite forests.** Both sides of (H) are Lipschitz functions of \((y_i)\) (the left side changes by at most \(\sum\|y_i-y_i'\|\), because \(|f_i|\le1\)), and the finitely supported classes are dense. \(T'\) is finite because every node has finitely many children. A node of \(T'\) at distance \(<g\) from its root has the same children in \(T'\) and in \(T\); the nodes at distance \(g\) are leaves of \(T'\). The extension of \(x'\) by constants above level \(g\) and by \(0\) on the other trees has increments \(0\in W_Q\) at all new places. It keeps \(\sup|x|\), and applied to \(f_1,\dots,f_n\) it keeps the side condition \(\sum|f_i(Q)|^2\le1\). So both sides of (H) agree for \(T\) and \(T'\), and \(\mathfrak d(T')\le\mathfrak d(T)\).
* **The leaf \(Q^*\).** \(1+\log(N+1)\le2(1+\log N)\) for \(N\ge1\), and \(\dim W_Q\) is unchanged. So \(\min\{\cdot,\cdot\}\) at most doubles. This factor is respected in 4.1 (\(\mathfrak d_Q\le2\mathfrak d\le A^2/128\)).
* **(1.1).** For signs \(\mathbb E\langle\xi,a\rangle^4=3|a|^4-2\sum a_i^4\); the tail estimate is Hoeffding's inequality; the last inequality is Cauchy–Schwarz with the fourth moment. **(1.2).** \(\mathbb E\exp(\frac14|P\xi|^2)=\mathbb E_\xi\mathbb E_g\exp(2^{-1/2}\langle Pg,\xi\rangle)\), and \(\mathbb E_\xi e^{\langle\xi,b\rangle}\le e^{|b|^2/2}\) holds for signs, too (\(\cosh t\le e^{t^2/2}\)); then \(\mathbb E_g\exp(\frac14|Pg|^2)=2^{D/2}\) and Markov's inequality.
* **Special nodes.** One child, \(W_Q=\{0\}\), \(W_Q=\mathbb R^{\mathrm{ch}(Q)}\): nothing in the proof changes. Roots: \(N_\xi(R)=0\), so \(n(R)=0\), \(F(R)=0\), and all telescoping sums have no contribution (or one with the good sign) at the roots. A root that is a leaf has \(T_\xi=0\) and \(\nu=\kappa_0\); it cancels in the telescoping sums. If there is no node with children, \(\mathfrak d=1\) by definition, and (H) is trivial.

### (b) Section 2

* **(2.1).** The restriction to \(\mathcal L\) is isometric on \(X^n\) because \(g(Q)=g(Q^*)\). The norm of \(g\mapsto\sum\langle g_i,y_i\rangle\) on \(X^n\) is \(\Pi\) by the definition of \(\Pi\). Hahn–Banach gives \(v\) with \(\sum|v(b)|=\Pi\), and \(\Pi=\sum f(b)\cdot v(b)\le\sum|v(b)|\) forces equality for each \(b\).
* **\(\mu_\xi\).** See Finding 9(iii). The bound \(\sum_b|\mu_\xi(b)|\le C|\xi|\) gives integrability of everything that follows.
* **"We may assume \(M\le\Pi\)".** If \(M>\Pi\), then (H) holds with the constant \(1\le C_0\sqrt{\mathfrak d}\).
* **Lemma 1.** \(\sum_bg(b)T_\xi(b)=0\) for \(g\in X\). The function \(\tilde g\) belongs to \(X\): its increments at \(Q\) are those of \(g\); at the parent of \(Q\) the values are \(0,0\); above \(Q'\) it is constant.
* **(2.3).** \(\sum_{Q\in T^\circ}\beta(Q)=\sum_{\text{leaves}}\nu-\sum_{\text{roots}}\nu\le2\Pi+\kappa_0|\mathcal L|\le3\Pi\).
* **Lemma 2.** (2.2) is used for each coordinate of \(f\). \(\sum_{Q'}\sigma N_\xi(Q')=|N_\xi(Q)|\). In the energy identity \(-S(Q)|f(Q)|^2\le-\nu(Q)|f(Q)|^2\) because \(S\ge\nu\). The sum is at most \(3\Pi+4\cdot3\Pi+4\Pi=19\Pi\); the root terms have the good sign.

### (c) Section 3

* **(3.1) to (3.3).** \(C_1\) depends only on \(\max|\theta'|\), \(\max|\theta''|\). For \(n<0\) use that \(\varphi\) is odd. \(np'-p=\frac{C_1}\lambda(\min(|n|,e^{3\lambda})-e^{\lambda/2})^+\).
* **Lemma 3(b).** \([e^{\lambda-1},e^{2\lambda+1}]\subset[e^{\lambda/2},e^{3\lambda}]\) for \(\lambda\ge2\). The constant is \(2e^3C_1\).
* **Lemma 3(c).** All cases were checked separately: \(xy<0\); \(y=0\) (then \(\lambda_1=\lambda/2\)); \(x=0\) (trivial); \(|x|>e^{3\lambda}\) or \(|y|>e^{3\lambda}\) (then \(\lambda_2=3\lambda\), \(\lambda_2-\lambda_1\ge\lambda\)); both logarithms close to \(\lambda\) or to \(2\lambda\). In the case \(\log|y|<\lambda/2\), \(\log x\le3\lambda\) one has \(\ell=\min(\log x,2\lambda)-\lambda\le\log x-\lambda/2\). The third case needs \(\frac\lambda2-1\ge\max(1,\frac\lambda4)\), which is exactly \(\lambda\ge4\), and this is assumed.
* **Lemma 3(d).** The four cases are complete; one constant for all of them is \(\max(2C_1^2,2)\).
* **Lemma 4.** In the second case \(a>0\) automatically, and \(\nu(b)\ge\frac a{\sqrt3}-\frac a4\ge\frac a4\). The bound for one leaf is \(\max(5m_b,\,2m_b+16e^{-\lambda/2}a)\).
* **Lemma 5.** (3.4) is an identity, also if \(N_\xi(Q)=0\) (then \(\hat n(Q)=0\) and the \(s\)-derivative term vanishes for \(q(0)=0\)). (3.5): \(\nu\log\frac S\nu\le S-\nu\), and \(\mathbb E|N_\xi(Q)|\le\nu(Q)\) by the definition of \(\nu\). In (b) the first order term of Lemma 3(a) vanishes because \(\hat n(Q)\) is the \(\nu\)-mean of the \(n(Q')\). In (c), \(\mathbb E\sum_b\nu(b)H(n(b))\le L\,\mathbb E\sum|T_\xi(b)|\le2L\Pi\).

### (d) Section 4

* **\(\psi\).** For the example in the text \(|\eta'|\le\frac32\) and \(|\psi|\le\frac32A\), so all requirements hold.
* **4.1.** The rows \((f_i(Q')-f_i(Q))_{Q'}\) lie in \(W_Q\) because \(f_i\in X\); so the rank is at most \(\dim W_Q\). Both bounds, \(2|\mathrm{ch}(Q)|e^{-A^2/32}\) and \(2^{\dim W_Q/2}e^{-A^2/64}\), are at most \(2e^{\mathfrak d_Q}e^{-A^2/64}\) if \(\mathfrak d_Q\) is the term of the minimum that is used. This is the only place where \(\mathfrak d\) enters.
* **4.2.** \(\mathbb E\,g_\xi(b)\langle\xi,v(b)\rangle=f(b)\cdot v(b)\). The truncation error is at most \(3^{1/4}\varepsilon\sum|v(b)|\le2\varepsilon\Pi\). The summation by parts is exact because \(F(R)=0\).
* **4.3.** Correct.
* **4.4.** \(|Z(Q')-Z(Q)|\le|G(Q')|\); \(|\vartheta|\le\frac12\cdot\frac2AG^2\). \(\sum_Q|\sum_{Q'}\nu a|\le2\cdot3\Pi+2\Pi=8\Pi\) by (2.4), (2.3).
* **4.5.** The cancellation holds for every fixed \(\xi\) because \(g_\xi=\sum\xi_if_i\in X\); the factor \(\chi(\hat n(Q))\) does not depend on \(Q'\). Children with \(N_\xi(Q')=0\) contribute \(0\). Small steps: \(s^2+\sqrt6\,e^{2\lambda+1}e^{-s^2/4}=8\lambda+4+\sqrt6\le12\lambda\) for \(\lambda\ge1.62\).
* **4.6, order of the constants.** \(\theta\to C_1\to\) the constants in Lemmas 3 to 5 \(\to C_2\to C_3\) (with \(\lambda=C_3A\)) \(\to C_4\) (with \(A=C_4\sqrt{\mathfrak d}\)). \(C_3\) is chosen before \(A\) and works for all \(A\ge1\). For \(C_4\ge512C_3\) the exponent \(2C_3A-A^2/512\) is decreasing for \(A\ge C_4\), so one absolute \(C_4\) works for all \(\mathfrak d\ge1\). \(\lambda\ge4\) and \(A^2\ge256\,\mathfrak d\) hold. \(\Pi\le\sum\|y_i\|<\infty\), so the absorption is allowed. The result is \(\Pi\le2(C_2C_4\sqrt{\mathfrak d}+C_2^2)M\).

### (e) Section 5

* **Corollary 1(a).** The norm of \(y_i\) is attained on the unit ball of the dual space \(X(T,W)\).
* **Corollary 1(b).** \(\|\sum c_jz_j\|\le\max|c_j|\) by the assumption on the finite system. Maurey: an operator from \(\ell_\infty^N=C(\{1,\dots,N\})\) into a space of cotype 2 is 2-summing with \(\pi_2\le K''\); Pietsch: a probability on \(\{1,\dots,N\}\). \((\sum|f_i(Q)|^2)^{1/2}\le\|u\|\) because the evaluation at \(Q\) has norm at most \(1\). \(\sum_i\xi_iy_i=\sum_j\langle\xi,b_j\rangle z_j\), and \(\mathbb E(\sum_j\lambda_j\langle\xi,b_j\rangle^2)^{1/2}\le1\). The constant \(KK''\) does not depend on \(N\) and \(n\), so \(\pi_1(u)\le KK''\|u\|\).
* **Corollary 1(c).** For finite \(\Omega\), \(L_1(\Omega;X_*)^*=L_\infty(\Omega;X)\) isometrically.
* **Corollary 1(d).** If \(0\le s<a_n(SR)\), then the spectral projection of \(|SR|\) for \((s,\infty)\) has rank at least \(n\); take \(e_i\) in its range and \(h_i=Ue_i\) with the polar decomposition \(SR=U|SR|\). Local reflexivity is applied to \(\operatorname{span}\{S^*h_i\}\subset X(T,W)^*=X_*(T,W)^{**}\) and to the finite set \(\{Re_l\}\subset X(T,W)=X_*(T,W)^*\), with constant 2. This is the correct form of the principle.
* **Corollary 2.** A function \(g\ne0\) of the given form belongs to exactly one pair \((k,Q)\) (on an atom of a finer level it would be constant with mean \(0\)). \(\phi\mapsto x_\phi\) is the restriction of the adjoint of \(j:\ell_1(T)\to L_1\), \(\delta_{(k,Q)}\mapsto\mathbf 1_Q/\mathbb P(Q)\). Since it maps \(Y^\perp\) onto \(X(T,W)\) isometrically, \(j\) maps \(X(T,W)_\perp\) into \(Y\) and induces an isometry of \(X_*(T,W)\) onto \(L_1/Y\). (The sentence on the weak* continuity of the inverse is correct but not needed.) "The union generates the \(\sigma\)-algebra" is used for \(\|\phi\|_\infty=\sup_k\|\mathbb E(\phi|\mathcal F_k)\|_\infty\) and for the surjectivity. Atoms that do not split give nodes with one child and \(W=\{0\}\). No regularity of the measures of the atoms is used.
* **Corollary 3(a).** \(\mathrm{Lip}(\phi)=\max\) of the slopes over the edges holds in every connected graph with positive lengths and the path metric (also if an edge is longer than the distance of its ends). The quoted Lemma 3.2 of [DJKOS] admits multiple edges and arbitrary lengths, as needed; I also proved it independently. Every vertex \(\ne s,t\) is created by exactly one series node. The conditions on the increments of \(x\) give \(x=x_\phi\) by induction from the root. The space \(\{(p,q):L_up+L_wq=0\}\) is the condition of a martingale with weights \(L_u/L_v,L_w/L_v\).
* **Corollary 3(b).** (i) Every vertex of \(H\) lies on an edge and so on a directed walk from \(s\) to \(t\); so \(H\) and all \(H_k\) are connected, and \(\mathrm{Lip}(\phi)\) is the maximum of the slopes over the edges of \(H_k\). (ii) \(\rho\) is well defined: if \(w\) and \(w'\) are walks from \(s\) to \(z\) and \(w_2\) is a walk from \(z\) to \(t\), then \(|w|+|w_2|=\ell=|w'|+|w_2|\). So \(\rho(s)=0\), \(\rho(t)=\ell\), and \(\rho\) increases by \(1\) along every edge. In particular there are no loops and no directed cycles, and no walk passes \(t\) before its end. (iii) Telescoping along a walk gives \(x_\phi(e)=\) mean of \(x_\phi(e')\) over its \(\ell\) edges, so \(|x_\phi(e)|\le\max|x_\phi(e')|\). (iv) \(\ell^{j+1}(\phi(e'^+)-\phi(e'^-))=x_\phi(e)+\gamma(e'^+)-\gamma(e'^-)\). (v) Gluing: the inner vertices of the copies at different edges of \(H_j\) are different, and \(\gamma(s)=\gamma(t)=0\), so the functions on the copies can be prescribed independently and agree at the common vertices; by induction the map is onto. (vi) \(\dim W\le|V(H)|-2\). Multiple edges and \(\ell=1\) (then \(W=\{0\}\)) are harmless. The unit of length does not matter for the isometry class.

### (f) Remark 4

Every sentence is correct.
* \(\max_\varepsilon|t+\sum\varepsilon_ia_i|=|t|+\sum|a_i|\) for \(n\ge1\); so \(X=\ell_1^{n+1}\) and \(X_*=\ell_\infty^{n+1}\) isometrically.
* For signs \(\mathbb E\|\sum\xi_ie_i\|_\infty=1\), so the cotype 2 constant is at least \(\sqrt{n+1}\), and \(\mathfrak d=1+n\log2\le n+1\). Since (H) implies cotype 2 with the same constant, the order is optimal in (H), in Corollary 1(a) and in Corollary 2 (the Walsh functions of degree \(\ge2\) are \(\mathcal F_1\)-measurable of mean \(0\)). For a general number \(m\) of children one takes \(2^n\le m<2^{n+1}\) and gives the other children the increment \(0\).
* Gaussian case: \(J\) exists if \(5^n\le m\) (inner products with a \(\frac12\)-net of the sphere, the other coordinates \(0\)). \(\|S\|\le2\cdot2=4\). \(\mathfrak d=\min\{1+\log m,1+n\}\) is of the order of \(n\). See Finding 8 for a shorter argument.
* Section 6 says that the constant in (H) and the cotype 2 constant for signs have the best possible order in the number of children or in \(\dim W_Q\). This is what Remark 4 proves.

---

## 4. The most critical step: a second derivation

**Which step.** After the truncation on every level the flux \(F=\chi(n)N_\xi\) is no longer closed. What one has to know is that the sum over *all* levels of the errors is \(O(M+\Pi/\lambda)\), without a factor for the number of levels, and that this is enough to estimate \(I_4\). In the text this is Lemma 3(b), (c), Lemma 5(a) and 4.5. The following derivation does not use Taylor's formula, the derivative in (3.4) or the splitting \(\{|G|>s|a|\}\). It gives an exact identity instead.

**Step 1 (the potential is a mixture of truncations).** For \(s>0\) let \(q_s(r)=(|r|-s)^+\), \(q_s'(y)=\operatorname{sgn}(y)\mathbf 1[|y|>s]\) and \(B_s(x,y)=q_s(x)-q_s(y)-q_s'(y)(x-y)\). From \(p(r)=\int_0^{|r|}(|r|-s)p''(s)\,ds\) and the substitution \(s=e^t\)
\[
p=\frac{C_1}\lambda\int_{\lambda/2}^{3\lambda}q_{e^t}\,dt,\qquad B_p(x,y)=\frac{C_1}\lambda\int_{\lambda/2}^{3\lambda}B_{e^t}(x,y)\,dt .
\]

**Step 2 (table).** Direct computation gives

| | \(\lvert x\rvert\le s\) | \(\lvert x\rvert>s\) |
|---|---|---|
| \(\lvert y\rvert\le s\) | \(0\) | \(\lvert x\rvert-s\) |
| \(\lvert y\rvert>s\), \(xy\ge0\) | \(s-\lvert x\rvert\) | \(0\) |
| \(\lvert y\rvert>s\), \(xy<0\) | \(s+\lvert x\rvert\) | \(2\lvert x\rvert\) |

So always \(B_s(x,y)\ge B_s(|x|,|y|)\ge0\), and \(B_s(x,y)\ge(|x|-s)^+\) if \(xy<0\).

**Step 3 (exact identity).** For every \(\xi\) and every \(s>0\)
\[
\sum_{Q\in T^\circ}\sum_{Q'}\nu(Q')B_s(n(Q'),\hat n(Q))=\sum_b\bigl(|T_\xi(b)|-s\nu(b)\bigr)^++\sum_{Q\in T^\circ}\int_{\nu(Q)}^{S(Q)}s\,\mathbf 1\bigl[|N_\xi(Q)|>su\bigr]\,du .\tag{★}
\]
*Proof.* \(\sum_{Q'}\nu(Q')(n(Q')-\hat n(Q))=0\). So the inner sum on the left is \(\sum_{Q'}(|N_\xi(Q')|-s\nu(Q'))^+-(|N_\xi(Q)|-sS(Q))^+\). Moreover \((|N|-s\nu)^+-(|N|-sS)^+=\int_\nu^Ss\mathbf 1[|N|>su]du\). Now sum over \(Q\); the terms \((|N_\xi(Q)|-s\nu(Q))^+\) telescope, and they vanish at the roots because \(N_\xi(R)=0\). \(\square\)

**Step 4 (Lemma 5(a)).** Put \(s=e^t\), take \(\frac{C_1}\lambda\int_{\lambda/2}^{3\lambda}dt\) and the expectation. Let \(\mathcal B\) be the left side of Lemma 5(a).
*Leaves:* the integrand is at most \(|T_\xi(b)|\mathbf 1[|T_\xi(b)|\ge e^{\lambda/2}\nu(b)]\). By Lemma 4 the contribution is at most \(\frac{5C_1}2(7M+16e^{-\lambda/2}\Pi)\).
*Births:* \(\int_{\mathbb R}e^t\mathbf 1[e^t<|N|/u]dt=|N|/u\), and \(\mathbb E|N_\xi(Q)|\le\nu(Q)\le u\). So the contribution is at most \(\frac{C_1}\lambda\sum_Q\beta(Q)\le\frac{3C_1}\lambda\Pi\). Hence
\[
\mathcal B\le\tfrac{5C_1}2\bigl(7M+16e^{-\lambda/2}\Pi\bigr)+\tfrac{3C_1}\lambda\Pi\le C\bigl(M+\tfrac1\lambda\Pi\bigr).
\]

**Step 5 (Lemma 3(b), (c)).** Let \(\ell=\ell(x,y)>0\), \(x\ne0\), \(\delta=|\log|x|-\log|y||\in(0,\infty]\), and let \(J\) be the interval between \(\log|x|\) and \(\log|y|\). By the table \(B_{e^t}(x,y)\ge||x|-e^t|\) for \(t\in J\).
(i) \(xy>0\), \(\delta\le1\). Then \(J\subset[\lambda-1,2\lambda+1]\subset[\frac\lambda2,3\lambda]\) and \(B_p\ge\frac{C_1}\lambda|x|\int_0^\delta(1-e^{-r})dr\ge\frac3{10}\frac{C_1}\lambda|x|\delta^2\). With (3.2) and \(\ell\le\delta\): \(|x||\chi(x)-\chi(y)|^2\le\frac{10C_1}{3\lambda}B_p\).
(ii) \(\delta>1\), any signs, \(y=0\) allowed. The length \(h\) of \(J\cap[\frac\lambda2,3\lambda]\) is at least \(\max(1,\ell)\): either \(J\subset[\frac\lambda2,3\lambda]\) and \(h=\delta>1\), or \(J\) meets \((\lambda,2\lambda)\) and leaves \([\frac\lambda2,3\lambda]\), and then \(h\ge\frac\lambda2\ge2\). On the half of this interval that is farther from \(\log|x|\) we have \(||x|-e^t|\ge(1-e^{-1/2})|x|\). So \(B_p\ge\frac12(1-e^{-1/2})\frac{C_1}\lambda|x|\max(1,\ell)\), and \(|x||\chi(x)-\chi(y)|\le\frac{C_1}\lambda\ell|x|\le6B_p\).
(iii) \(xy<0\), \(\delta\le1\). Then \(\log|x|\ge\lambda-1\). For \(t\in[\frac\lambda2,\lambda-\frac32]\), an interval of length at least \(\frac\lambda8\) for \(\lambda\ge4\), \(B_{e^t}\ge|x|-e^t\ge(1-e^{-1/2})|x|\). So \(B_p\ge\frac{C_1}8(1-e^{-1/2})|x|\), and \(|x||\chi(x)-\chi(y)|\le|x|\le21B_p\).

**Step 6 (the moment for small steps, by Young's inequality).** Let \(\mathcal E=\mathcal E(Q')\), \(a=a(Q')\ne0\), \(u=|n(Q')|\mathbf 1_{\mathcal E}\le e^{2\lambda+1}\), \(V=G(Q')^2/(4|a|^2)\). For \(u\ge0\) we have \(uV\le u\log u-u+e^V\le2\lambda u+e^V\). Since \(\mathbb Eu\le1\) and \(\mathbb Ee^V\le\sqrt2\) (the proof of (1.2) for the projection onto \(\mathbb Ra\)),
\[
\mathbb E\,G(Q')^2|n(Q')|\mathbf 1_{\mathcal E}=4|a|^2\,\mathbb E\,uV\le(8\lambda+4\sqrt2)|a|^2\le12\lambda|a|^2 .
\]

**Step 7 (\(I_4\)).** On \(\Omega_Q^c\) we have \(|G(Q')|\le A\). By the cancellation (2.2), Step 5, the Cauchy–Schwarz inequality, Step 6 and Lemma 2
\[
|I_4|\le21A\,\mathcal B+\bigl(12\lambda\cdot20\,\Pi\bigr)^{1/2}\Bigl(\tfrac{10C_1}{3\lambda}\,\mathcal B\Bigr)^{1/2}=21A\,\mathcal B+(800\,C_1\Pi\,\mathcal B)^{1/2}\le CA\bigl(M+\tfrac1\lambda\Pi\bigr)+C(\Pi M)^{1/2}+C\lambda^{-1/2}\Pi .
\]
This is the result of 4.5. The factor \(\lambda\) from the moment and the factor \(\frac1\lambda\) from the logarithmic cut-off cancel exactly, and the births enter only through \(\sum\beta\le3\Pi\). So no factor for the depth can appear.

---

## 5. Earlier work

**Result.** I found no source for Theorem H1, for Corollary 2 in this generality, or for Corollary 3(b). A search cannot prove that there is none.

**The description of the two papers of Dilworth and coauthors is correct and fair** (both read completely, in the TeX sources of arXiv:2609.31542v1 and arXiv:2612.21110v1).
* [DKOS, Theorem 1] is the cotype 2 of \(L_1/[h_I:I\in\mathcal A]\) for the Haar system without the constant function, as quoted. (H) for these spaces can be read off from the end of the proof (Finding 3).
* Bourgain's result on Hamming cubes is quoted there as in the text; the passage from one \(N\) to all larger \(N\) is clear, because a cube is an isometric subset of a larger cube.
* [DJKOS, Theorem 1.3] is the cotype 2 for graphs with the equal-path condition, with the constant of the Haar case; Lemma 3.2 is the decomposition that is used. GT is not stated there; see Finding 4.
* In neither paper is there a statement on general filtrations, on several conditions at one node or on conditions without a martingale property. A remark on what is new in Corollary 2: suppose that for every atom \(Q\) of \(\mathcal F_k\) the space \(Y\) is given either all functions of the form in Corollary 2 that belong to \(Q\), or none of them (this is always so if every atom has at most two children). Then Corollary 2, even with absolute constants, can be reduced to [DKOS, Theorem 1] with the averaging argument in the proof of [DJKOS, Theorem 1.3]: for dyadic ratios \(\mathbb P(Q')/\mathbb P(Q)\) one represents the atoms by unions of dyadic intervals, and \(L_1/Y\) becomes a \(1\)-complemented subspace of a quotient by Haar functions; then one approximates. (Theorem H1 gives the same, with a binary refinement of the tree, for which \(\mathfrak d\le1+\log2\).) So Corollary 2 goes beyond these papers when nodes have at least three children and \(Y\) contains some, but not all, functions of this form at a node.
* The method is different. In [DKOS] a weighted orthogonal projection becomes, after a change of measure, a martingale transform with multipliers \(0\) and \(1\); this uses that a node has two children. With three children the projections at the nodes are no longer of weak type \((1,1)\) uniformly in the measure. Example: one step, atoms \(Q_1,Q_2,Q_3\) of measure \(\delta,\frac{1-\delta}2,\frac{1-\delta}2\), \(\delta\le\frac14\), \(g=(1,\sqrt\delta,-\sqrt\delta-\frac{2\delta}{1-\delta})\), \(\int g=0\), \(\|g\|_2^2\le5\delta\). For \(f=\mathbf 1_{Q_1}/\delta\) the projection onto \(\operatorname{span}(g)\) is \(g/\|g\|_2^2\), which is at least \(\frac1{5\sqrt\delta}\) on \(Q_2\), while \(\|f\|_1=1\). So the proof there does not carry over word for word to Corollary 2 with \(m\ge3\). (I do not claim that it cannot be modified.)

**Other work, with what I read.**
* *Read:* G. Pisier, Acta Math. 151 (1983), 181–208, Section 1 (OCR text): Remark 1.5, Theorem 1.10, Proposition 1.11 with the remarks after it (Findings 1, 2).
* *Read:* Q. Xu, Illinois J. Math. 37 (1993), 437–454 (OCR text): Proposition 11 (Finding 6). For regular filtrations and fixed \(m\), \(K\)-closedness is a possible other way to Corollary 2, with constants that depend on \(m\) and on the regularity. I did not find this written down, and I did not verify it. It does not give \(\sqrt{1+\log m}\), and it does not apply to conditions without a martingale property.
* *Read:* S. V. Kislyakov, *Banach spaces and classical harmonic analysis*, preprint ESI 711 (1999), Section 8: a list of translation invariant spaces of continuous functions for which Grothendieck's theorem holds. Theorem 10 there, due to S. Kwapień and A. Pełczyński, Math. Nachr. 94 (1980), 303–340: if \(E\) is a quasi-Marcinkiewicz set, then every *translation invariant* operator \(L^2(G)\to C_E(G)\) has a 1-summing adjoint. One of the examples is the dyadic group with \(E=\) the Walsh functions whose largest index lies in a given set. This is a partial predecessor of the GT property for quotients of \(L_1\) by full Haar levels.
* *Read:* S. J. Dilworth, D. Kutzarova, M. I. Ostrovskii, arXiv:1807.03814, Sections 1.4 and 4.1, Theorem 4.2 (Finding 5). G. Pisier, arXiv:math/9201228 (\(K\)-closedness and Bourgain's theorem on the disc algebra).
* *Read in part, not relevant for the claims:* arXiv:2612.01294v1 (Y. Gao, J. Huang, R. Xu, Y. Zhu, cotype 2 of \(L^1(M)/H^1(M)\)); arXiv:2611.29017v1 (J. Pham, Sobolev martingale spaces \(L^1_W\) on homogeneous trees; these are subspaces of \(L^1\), not quotients); arXiv:2609.16735v2 (T. Speckhofer, even and odd Haar levels, subspaces); the papers of H. Moyart on \(K\)-closedness (arXiv:2407.12335, 2603.16793, 2604.23864); D. V. Rutsky, arXiv:1409.3871; D. S. Anisimov and S. V. Kislyakov, St. Petersburg Math. J. 16 (2005); arXiv:2603.04749v1 (H. Huang and K. Tikhomirov, cotype \(q\) with constants independent of the dimension for the spaces whose unit balls are Gaussian random polytopes in \(\mathbb R^n\) with \(2N\) vertices, \(N/n\) in a fixed interval; such quotients of \(\ell_1^N\) occur already in trees of depth one; no overlap with the statements here).
* *Only abstract or review seen:* J. Bourgain and W. J. Davis, *Martingale transforms and complex uniform convexity*, Trans. Amer. Math. Soc. 294 (1986), 501–515 (abstract and review Zbl 0638.46011: martingale transforms are bounded from \(L_2(L_1)\) to \(L_2(L_q)\), \(0<q<1\); a new proof of the cotype 2 of \(L_1/H_1\); a renorming of \(L_1/Y\) for reflexive \(Y\); the server of the publisher did not give me the paper. The martingale inequality is stated and proved in the last section of [DKOS], which I read); S. V. Kislyakov (1976); J. Bourgain, Israel J. Math. 77 (1992), 165–185; S. V. Kislyakov, *Some more Banach spaces satisfying Grothendieck's theorem*, Algebra i Analiz 7 (1995), no. 1; S. V. Kislyakov and Q. Xu, Algebra i Analiz 8 (1996), no. 4 (\(K\)-closedness for Calderón–Zygmund projections); D. J. H. Garling and S. J. Montgomery-Smith, arXiv:math/9201212 (complemented subspaces of interpolation spaces; not about \(L_1/Y\)); L. Cheng and C. Liu, arXiv:2612.09743v1 (cotype \(q>2/(1-\alpha)\) for Lipschitz-free spaces over \((M,d^\alpha)\); no overlap with Corollary 3); L. C. García-Lirola and G. Grelier, arXiv:2207.06108. The two papers in Algebra i Analiz were not openly available to me. They are the places where I would look first for an overlap in the case of regular filtrations.
* Searches in arXiv (up to 30 December 2026), zbMATH Open, OpenAlex and Crossref for cotype and Lipschitz-free or transportation cost spaces, GT spaces, quotients of \(L_1\), Haar system, martingale differences, \(K\)-closedness gave nothing else.

---

## 6. Numerical tests

**What such tests can and cannot show.** For a tree of depth one Theorem H1 is trivial: with \(x_\xi=\sum\xi_if_i\)
\[
\sum_i\langle f_i,y_i\rangle=\mathbb E\Bigl\langle x_\xi,\sum_j\xi_jy_j\Bigr\rangle\le(\mathbb E\|x_\xi\|^2)^{1/2}\Bigl(\mathbb E\bigl\|\sum_j\xi_jy_j\bigr\|^2\Bigr)^{1/2},\qquad\mathbb E\|x_\xi\|^2\le C\min\{1+\log|\mathcal L|,\dim X\},
\]
and Kahane's inequality. If every node has at most \(m\) children, the same argument gives for depth \(g\) the factor \((g(1+\log m))^{1/2}\). So the content of the theorem is that the depth does not enter, and small trees cannot test this seriously. Moreover, for signs the quotient of the two sides of (H) is at most \(\sqrt n\) for a trivial reason: \(|x_\xi(Q)|\le\sqrt n\) for every node \(Q\), so \(\|x_\xi\|\le\sqrt n\) in the normalization \(\sum_i|f_i(Q)|^2\le1\). For \(n=2,3\) this trivial bound is attained in many examples. So the tests are tests of the single steps and of the examples; only (7) looks at large depth.

**(1) All steps with the exact definitions** (`check_all.py`; 4 seeds with 60 random forests each; depth 1 to 3, 1 or 2 roots, \(n=2,\dots,5\), signs; \(W_Q\) generic, zero, full, of martingale type, containing a strictly positive vector, mixed; \(f,v\) from a convex program, \(\mu_\xi\) from linear programs). The identities (2.1), (2.2), (2.3), (3.4), \(\Pi=I_1-I_2+I_3+I_4+\dots\), and the cancellation in 4.5 hold up to \(10^{-7}\) to \(10^{-13}\); Lemma 2, the rank bound, Lemma 4 and Lemma 5 hold in every case.

**(2) Lemma 5 with an active truncation** (`active_regime.py`). In (1) all \(|n(Q)|\le2^n\), so for \(\lambda\ge4\) nothing is truncated. Therefore Lemma 5, which uses only closed fluxes, was also tested with synthetic fluxes with heavy tails (up to 81 nodes, \(|n|\) up to \(5\cdot10^4\), \(\lambda=4,5,6\)). (a), (b), (c) hold with the constants of the proof, and the identity (★), integrated over \(t\), holds up to \(10^{-15}\).

**(3) Lemma 3** (`lemma3*.py`, 150 to 1500 digits, \(\lambda=4,\dots,400\)): no violation. The suprema found are about \(2.8\) in (b), \(1.5\) in (c), \(2\) in (d), uniformly in \(\lambda\).

**(4) Second derivation** (`second_derivation_exact.py`, `lower_bounds_Bp.py`): the table in 60000 cases and (★) in 9600 cases in exact rational arithmetic, no failure. The lower bounds (i), (ii), (iii) of Step 5 in 18303 random cases with \(\ell>0\) and 700 digits; the smallest quotients of the two sides are \(1.226\), \(1.886\), \(12.3\).

**(5) Both sides of (H)** (`table_H.py`; the same \(W\) at all nodes, or two spaces on even and odd levels; for fixed \((y_i)\) both sides are convex programs; the table gives the largest quotient found in a local search over \((y_i)\), 40 starts (13 for trees with at least 30 nodes), 2 seeds; the Gaussian values are quadratures with an error below 1 %, for the \((y_i)\) found for signs). For \(n=2\) the result is \(1.4142\) (signs) and \(1.2533\) (Gauss) in all cases. For \(n=3\):

| spanning vectors of \(W\) | depth | signs | Gauss |
|---|---|---|---|
| (1,2) | 2, 3 | 1.4142 | 1.25 |
| (1,2) on even, (1,−1) on odd levels | 2, 3 | 1.7321 | 1.43 |
| (1,−1) on even, (1,2) on odd levels | 2; 3 | 1.4142; 1.7321 | 1.25; 1.37 |
| (1,1,−1) | 2, 3 | 1.7321 | 1.31 |
| (1,2,3), (1,−1,1) | 2; 3 | 1.7180; 1.6869 | 1.38; 1.36 |
| (1,1,1), (1,−1,0) | 2, 3 | 1.4142 | 1.25 |
| (1,1,1,1), (1,−1,1,−1), (1,1,−1,−1) | 2 | 1.7321 | 1.31 |

With the exception of (1,1,−1), which is of martingale type for the weights \((\frac14,\frac14,\frac12)\), and of the levels with (1,−1), the space \(W\) contains a vector \(\ge0\), \(\ne0\), so these conditions are not of martingale type for any weights. In the rows 1 and 6 the values at all other children are convex combinations of values on a set of nodes on which \(x\) is free, so \(X_*(T,W)=\ell_1^N\), and (H) is Khintchine's inequality with the best constants \(\sqrt2\) and \(\sqrt{\pi/2}=1.2533\).

**(6) Search for large quotients in (H)**, signs, alternating convex programs from random starts. `maxratio.py`: 6 seeds with 400 s, random trees with at most 40 nodes, depth 1, 2, 3, \(n=3,4\). `deep_max.py`: 3 seeds with 1500 s (19091 runs), regular trees with \((m,\text{depth})=(2,2),\dots,(2,5),(3,2),(3,3)\), \(n=3,4,5\). The largest quotient found, for all types of conditions, all depths and all \(n\), is \(1.7321=\sqrt3\) (the trivial bounds are \(\sqrt3\), \(2\), \(\sqrt5\) for \(n=3,4,5\)). It occurs already for the binary tree of depth 2 with \(W=\{0\}\) at the root and \(W=\mathrm{span}(1,-1)\) at the next level; there \(X(T,W)=\{x\in\ell_\infty^4:x_1+x_2=x_3+x_4\}=\ell_1^3\) and \(X_*(T,W)=\ell_\infty^3\). There is no growth with the depth; for instance, for random \(W_Q\) of dimension 1 on binary trees the maxima for the depths 2, 3, 4, 5 are \(1.7309,1.7311,1.7285,1.7319\). (If all \(W_Q\) consist of all vectors of mean 0 for some weights, or are spanned by one positive vector, then \(X_*(T,W)=\ell_1^N\), and the search gives \(1.4142\), as it must.)

**(7) A test at large depth** (`deep_dp.py`). The example of Remark 4 is repeated on \(g\) levels: \(r^{(k)}_i\) (\(i\le n\), \(k\le g\)) are independent signs, and \(Y^\perp=X(T,W)\) consists of the functions \(t+\sum_{k,i}a^{(k)}_ir^{(k)}_i\), where \(a^{(k)}_i\) depends only on the signs of the levels before \(k\); so \(\mathfrak d=1+n\log2\) for every \(g\). For \(y_0=c_0+Y\) and \(y_{k,i}=c_kr^{(k)}_i+Y\) in \(L_1/Y=X_*(T,W)\) one has \(\|y_0\|=|c_0|\), \(\|y_{k,i}\|=|c_k|\), and by the sign symmetries \(\mathbb E\|\xi_0y_0+\sum\xi_{k,i}y_{k,i}\|=\|y_0+\sum y_{k,i}\|\) for signs. This norm is computed for every depth by dynamic programming in one variable (by concavity and symmetry one can take \(a^{(k)}_i\) independent of \(i\)). For \(c_0=0\), \(c_k=1\) and \(n=8\) the quotient \((\sum\|y_j\|^2)^{1/2}/\mathbb E\|\sum\xi_jy_j\|\) is \(2.83,2.32,1.84,1.60,1.30,1.26\) for \(g=1,2,5,10,100,1000\); for \(g\to\infty\) it tends to \(\sqrt{\pi/2}=1.2533\). The largest quotient found over all \((c_k)\) with \(g\le12\) is \(\sqrt{n+1}\) for \(n=1,2,3,4,6\), the same as for one level. So in this example, where the conditions are active on all levels, the depth does not increase the constant.

**(8) Remark 4.** Signs: the quotient is \(\sqrt{n+1}\) for \(n=1,\dots,5\) (solver accuracy). Gauss (`remark4_gauss.py`): \(n=2\), \(m=8,16,64\): quotients \(1.513,1.575,1.594\) (limit \(n/\mathbb E|\xi|=1.596\)); \(n=3\), \(m=32,128,400\): \(1.757,1.851,1.871\) (limit \(1.880\)). So the quotient grows like \(\sqrt n\).

**(9) Corollaries 2 and 3** (`cor23_check.py`, exact rational arithmetic, 2 seeds). \(H=\{0,1\}^3\) with \(\ell=3\): \(|V(H_1)|=8\), \(|E(H_1)|=12\), \(|V(H_2)|=80\), \(|E(H_2)|=144\), \(\dim W=6\), \(\dim X(T_1,W)=7\), \(\dim X(T_2,W)=79\), as it must be. \(\mathrm{Lip}(\phi)=\max\) of the slopes \(=\|x_\phi\|\), and the increments lie in \(W\). The same for a graph with \(K_{2,2}\) in the middle, for a graph with a double edge, for 60 random series-parallel graphs with rational lengths, and for 60 random filtrations with random sets of functions \(g\) (dimension of \(Y^\perp\), integral formula, norms).

**Attempts to break the statement by hand.** (i) \(W_Q=\mathbb R^{\mathrm{ch}(Q)}\) gives \(\ell_1(T)\); \(W_Q=0\) gives \(\ell_1\)(roots); one child and \(W_Q=\mathbb R\) gives \(\ell_1\); \(W_Q=\mathbb R(1,\dots,1)\) gives \(\ell_1\) of the dimension (number of roots) \(+|T^\circ|\), because all children of a node have the same value and these values are free: consistent. (ii) *The example of Remark 4 repeated on \(g\) levels.* The functions whose coefficients \(a^{(1)},\dots,a^{(g)}\in\mathbb R^n\) do not depend on the node have the norm \(|t|+\sum_{k,i}|a^{(k)}_i|\). So \(X(T,W)\) contains \(\ell_1^{gn+1}\) isometrically, although \(\mathfrak d=1+n\log2\) does not depend on \(g\). This does not contradict Theorem H1, because the copy is badly complemented: by Theorem H1 every projection onto it has norm at least \(c\sqrt g\) (its adjoint would embed \(\ell_\infty^{gn+1}\), with cotype 2 constant \(\sqrt{gn+1}\), into \(X_*(T,W)\)). For \(n=1\) this is the known fact that the Rademacher functions \(r_1,\dots,r_g\) are not better than \(c\sqrt g\)-complemented in \(L_\infty\). (See also test (7).) (iii) Very different measures of the atoms in Corollary 2, and nodes with many children and \(\dim W_Q=1\): the proof uses \(|\mathrm{ch}(Q)|\) only in 4.1, where \(\dim W_Q\) can take its place, and it never uses the measures.

---

## 7. General points

* *Is a constant used before it is chosen?* No. \(\lambda\ge4\) and \(A\) are parameters until 4.6, and \(C_2\) does not depend on them.
* *Does a constant depend on something it must not depend on?* No. \(\mathfrak d\) enters only in 4.1. The depth could enter only through the sums over \(Q\in T^\circ\), and all of them are controlled by \(\sum\beta\le3\Pi\), \(\kappa_0\sum|\mathcal L(Q)|\le\Pi\) or by telescoping.
* *Is a sentence stronger than what is proved?* Only the sentence in Finding 7, if it is read literally.
* *Unstated smallness or genericity assumptions?* None. \(\kappa_0\) small, \(0<\Pi\), \(M\le\Pi\), \(\lambda\ge4\), \(A^2\ge256\,\mathfrak d\) are stated and are satisfied where they are used.
* *Quoted theorems.* Hahn–Banach, martingale convergence, Maurey, Pietsch, local reflexivity, [DJKOS, Lemma 3.2]: the hypotheses hold where they are used. Bourgain's theorem on Hamming cubes is used only for a comment, not for a proof.
* *Comparison with `NOTE-TREES-AND-SCALES.md` and `NOTE-COTYPE-STRIPS.md`.* The sentences in the header and in Section 6 about these texts agree with what the texts state (`NOTE-TREES-AND-SCALES.md`, Theorem 1 and Corollary 2; `NOTE-COTYPE-STRIPS.md`, Section 2). Their proofs are not part of this audit, and nothing in the audited text depends on them.

---

## 8. Files

All programs named above and their outputs are in `checks/trees-with-linear-conditions-audit`.

---

## 9. An additional remark: the Gaussian version of Corollary 1(a)

*This is not part of the audited text. It answers the question in the last sentence of Remark 4. The proof is elementary, but it has not been checked by anybody else.*

**Claim.** There are an absolute constant \(c>0\) and trees \(T\) consisting of one root and finitely many children, with spaces \(W\), such that \(\mathfrak d=\mathfrak d(T,W)\to\infty\) and the best constant in Corollary 1(a) for Gaussian variables is at least \(c\sqrt{\mathfrak d}\).

*Proof.* Let \(k\) be large, \(R=k/\log k\), \(m=\lceil e^R\rceil\), let \(\varepsilon^{(1)},\dots,\varepsilon^{(m)}\) be independent and uniformly distributed on \(\{-1,1\}^k\), let \(\varepsilon\) have the same distribution, and let
\[
|||\theta|||=\sup\{\langle x,\theta\rangle:\ \|x\|_\infty\le1,\ |x|^2\le R\}\qquad(\theta\in\mathbb R^k).
\]
With \(x=(R/k)^{1/2}\,\mathrm{sign}\,\theta\) one gets \(\|\theta\|_1\le(k/R)^{1/2}|||\theta|||\).

(1) *For every \(\theta\): \(\mathbb P(\langle\varepsilon,\theta\rangle\ge\frac1{20}|||\theta|||)\ge\frac3{32}e^{-R/4}\).* If \(|||\theta|||\le10|\theta|\), the inequality of Paley and Zygmund (\(\mathbb E\langle\varepsilon,\theta\rangle^4\le3|\theta|^4\)) and symmetry give \(\mathbb P(\langle\varepsilon,\theta\rangle\ge\frac12|\theta|)\ge\frac12\cdot\frac{(3/4)^2}3=\frac3{32}\). Let \(|||\theta|||>10|\theta|\), let \(x\) attain the supremum, and let \(\mathbb P_x\) be the product measure on \(\{-1,1\}^k\) with \(\mathbb E_x\varepsilon_i=x_i/2\). Under \(\mathbb P_x\) the variable \(\langle\varepsilon,\theta\rangle\) has the mean \(\frac12|||\theta|||\) and a variance \(\le|\theta|^2\le\frac1{100}|||\theta|||^2\). So \(D=\{\langle\varepsilon,\theta\rangle\ge\frac14|||\theta|||\}\) has \(\mathbb P_x(D)\ge1-\frac{16}{100}=0.84\). The relative entropy of \(\mathbb P_x\) with respect to the uniform measure \(\mathbb P\) is \(h\le\log2\sum_i(x_i/2)^2\le\frac{\log2}4R\), because \(\frac{1+s}2\log(1+s)+\frac{1-s}2\log(1-s)\le s^2\log2\) for \(|s|\le1\). From \(h\ge\mathbb P_x(D)\log\frac1{\mathbb P(D)}-\log2\) one gets \(\mathbb P(D)\ge\exp(-(h+\log2)/0.84)\ge0.4\,e^{-R/4}\).

(2) *With positive probability \(\max_j|\langle\varepsilon^{(j)},\theta\rangle|\ge\frac1{40}|||\theta|||\) for all \(\theta\in\mathbb R^k\).* For one \(\theta\) the probability that \(\langle\varepsilon^{(j)},\theta\rangle<\frac1{20}|||\theta|||\) for all \(j\le m\) is at most \((1-\frac3{32}e^{-R/4})^m\le\exp(-\frac3{32}e^{3R/4})\). Let \(\delta=\frac1{40}(R/k)^{1/2}\), and take a \(\delta\)-net with at most \((1+2/\delta)^k\) points in the unit sphere of \(|||\cdot|||\). Since \(k\log(1+80\sqrt{\log k})<\frac3{32}e^{3R/4}\) for large \(k\), with positive probability \(\max_j\langle\varepsilon^{(j)},\theta'\rangle\ge\frac1{20}\) for all \(\theta'\) in the net. If \(|||\theta|||=1\) and \(|||\theta-\theta'|||\le\delta\), then \(|\langle\varepsilon^{(j)},\theta-\theta'\rangle|\le\|\theta-\theta'\|_1\le(k/R)^{1/2}\delta=\frac1{40}\). This gives (2). Now fix such \(\varepsilon^{(j)}\).

(3) Let \(F\) be \(\mathbb R^k\) with the unit ball \(B=\mathrm{conv}\{\pm\varepsilon^{(1)},\dots,\pm\varepsilon^{(m)}\}\). By (2) and duality \(\{\|x\|_\infty\le1,|x|^2\le R\}\subset40B\), and clearly \(B\subset[-1,1]^k\). So \(\|e_i\|_F\ge1\), and for a standard Gaussian vector \(\xi\) in \(\mathbb R^k\)
\[
\mathbb E\Bigl\|\sum_i\xi_ie_i\Bigr\|_F\le40\,\mathbb E\max\{\|\xi\|_\infty,\ R^{-1/2}|\xi|\}\le C\sqrt{\log k},\qquad\Bigl(\sum_i\|e_i\|_F^2\Bigr)^{1/2}\ge\sqrt k=\sqrt R\,\sqrt{\log k}.
\]
So the Gaussian cotype 2 constant of \(F\) is at least \(\sqrt R/C\).

(4) Let \(T\) be one root with \(2m\) children, numbered by the pairs \((j,\pm)\), and \(W=\{(\pm\langle\varepsilon^{(j)},a\rangle)_{(j,\pm)}:a\in\mathbb R^k\}\). The function \(x\) with the value \(t\) at the root and these increments has the norm \(|t|+\max_j|\langle\varepsilon^{(j)},a\rangle|=|t|+\|a\|_{F^*}\). So \(X(T,W)=\mathbb R\oplus_1F^*\) and \(X_*(T,W)=\mathbb R\oplus_\infty F\) contains \(F\) isometrically. Moreover \(\dim W=k\), and \(1+R\le\mathfrak d\le1+\log(2m)\le R+3\). \(\square\)

*Comments.* This is also a case of Corollary 2 (one step, \(2m\) atoms of equal measure). In terms of \(\dim W=k\) alone it gives only \((k/\log k)^{1/2}\). The inclusion in (3) is known for random sign vectors: O. Guédon, A. E. Litvak, K. Tatarko, arXiv:1811.12007v3 (7 February 2019), Theorem 1.1, with the ball \(\{|x|^2\le\log(m/k)\}\), where the authors refer to earlier work of Litvak, Pajor, Rudelson and Tomczak-Jaegermann; with this quotation (1) and (2) can be omitted. Illustration (`gauss_cotype.py`): for \(k=6,\dots,40\) the quotient \(\sqrt k/\mathbb E\|\xi\|_F\) grows from \(1.68\) to \(2.53\), and divided by \((1+\log2m)^{1/2}\) it stays between \(0.66\) and \(0.77\).
