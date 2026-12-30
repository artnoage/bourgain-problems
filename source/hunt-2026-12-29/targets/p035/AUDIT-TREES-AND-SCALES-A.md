*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is the first version of `NOTE-TREES-AND-SCALES.md`: Part I with an introduction (Section 0) and two final sections, 9 (what this settles) and 10 (what is due to others). In the present version these are Sections 0, 12 and 13; Sections 1 to 8 have kept their numbers, and Parts II and III and Appendix A were added later. All findings are carried out, except for the pages in F6 (iii): the paper of Bourgain has the pages 245 to 253; its first page has no printed number, and the record of the publisher says 246 to 253. sha256 of the original report: a3ea6294308e302ddbedf6c3c765ee40453cca009b416341c025b848dcfbf214.*

# Audit A of `NOTE-TREES-AND-SCALES.md`: the first version (Part I)

30 December 2026. Object: the first version of the note, 65715 bytes, sha256 `633b6ce0e49711231a763da808af59802e8c9196d34b152106b40d14227e6373` (checked). [P] = `papers/p035-betting-dunford-pettis.tex`, "A betting argument for the Dunford–Pettis property". The audited text was written by an AI system. This report was also written by an AI system and has not been checked by a human. I did not look at other audit reports.

## 1. Verdict

**Whole text: VALID WITH MINOR FIXES.** I read the text completely five times and re-derived every formula of Sections 2–8. I found no error and no gap in a proof. The fixes concern attribution and background only: two parts of the corollaries are already known or follow from a known result, which the text does not say (F1, F2), and one background equivalence is quoted without proof and without its status (F3; a proof is given below).

| Item | Verdict | Remark |
|---|---|---|
| Section 0, equivalence \(C^{(1)}(\mathbb T^d)^{**}\) / \(W^{1,\infty}(\mathbb T^d)\) | VALID WITH MINOR FIXES | true, but unproved in the text; not used later (F3) |
| Section 1, two remarks on the necessity of bounds for \(m\) and \(h\) | VALID | |
| Proposition 2.1 (i)–(iv) | VALID | |
| Lemma 2.2, Lemma 2.3 | VALID | |
| (3.10) superadditivity | VALID | |
| Lemma 3.2 (main step) | VALID | second derivation in Section 5 |
| Lemma 3.1 (chasing lemma) | VALID | independent proof for \(h=1\) in Section 6 |
| (4.3), (4.5), (4.9)–(4.11), "Prop. 4.1 implies Theorem 1" | VALID | |
| Proposition 4.1 | VALID | |
| Lemma 5.1, Lemma 5.2 | VALID | |
| Lemma 6.1, Lemma 6.2 | VALID | |
| Section 7 (choice of the parameters) | VALID | no circularity |
| Theorem 1 | VALID | |
| Corollary 2 | VALID | |
| Corollary 3 | VALID | the part on the predual is not new (F2) |
| Corollary 4, (a)–(d), (8.1), final note | VALID | the part on \(\mathcal F(K)\) is not new (F1) |
| Sections 9 and 10 | VALID WITH MINOR FIXES | attributions (F1, F2, F4) |

## 2. Findings

**F1. The DPP of \(\mathcal F(K)\) is known (Sections 0, 1, 9, 10; Corollary 4).** [F. Mason, arXiv:2609.28842v1](https://arxiv.org/abs/2609.28842) (23 September 2026), Corollary 2: "Let \(d\in\mathbb N\) and \(M\) be a nonempty subset of \(\mathbb R^d\). Then \(\mathcal F(M)\) has the Dunford–Pettis property." This contains the statement on \(\mathcal F(K)\). [P, Section 1.4] quotes this paper; the text does not. *Severity:* no effect on correctness. The text claims no novelty (last item of its Section 10), so this is an omission, not a false claim; it should be fixed before anything is circulated. *Text for Section 10:* "The DPP of \(\mathcal F(K)\) in Corollary 4 is a special case of F. Mason, arXiv:2609.28842v1, Corollary 2. We know no source for property (L) and the DPP of \(\mathrm{Lip}_0(K)\) and its duals."

**F2. The DPP of the predual in Corollary 3 follows from Bourgain's paper of 1984 (Sections 0, 9, 10).** The DPP of \(L^1(\Omega;\mathbb R^k)/(L^\infty_W)_\perp\) follows from Proposition 2 of J. Bourgain, Studia Math. 77 (1984), 246–253, which is stated for subspaces of \(C(G;E)\), \(\dim E<\infty\). The argument is in Section 7 below. For \(h=1\) and Haar functions [P, Section 1.4] already makes this remark. The method does not reach \(L^\infty_W\) itself. *Severity:* as F1. *Text for Section 10:* "The DPP of the predual \(L^1(\Omega;\mathbb R^k)/(L^\infty_W)_\perp\) alone also follows from J. Bourgain, Studia Math. 77 (1984), 246–253, Proposition 2. We know no source for \(L^\infty_W\) and its duals."

**F3. The equivalence in Section 0.** "\(C^{(1)}(\mathbb T^d)^{**}\) has the DPP if and only if \(W^{1,\infty}(\mathbb T^d)\) has it" is quoted from the sheet of P035. The sheet says that its proof is AI-generated and not refereed; the text does not say so. That proof uses a decomposition of the dual that Bourgain announced (Studia Math. 77 (1984), Section 5, Remark 2). The statement is true; Section 8 below has a complete and self-contained proof, so the repair is complete. *Severity:* minor, since nothing in Sections 1–8 uses it. *Text:* add "(the proof there is AI-generated and unrefereed)" or the proof of Section 8.

**F4. An omission in Section 9.** Theorem 1 with \(h=1\), \(m=2\) also contains [P, Theorem 21] (simple binary trees, for which there is no common overshoot constant). *Text:* "For \(h=1\), \(m=2\) it also contains [P, Theorem 21]." *Severity:* minor.

**F5. A sentence on Pham's theorem would help the reader (Section 0 or 9).** A reader may suspect a contradiction by duality with "\(L^1_W\) has the DPP iff \(W\) is spanned by rank-one matrices". There is none; see 3(e). *Text:* "In general \(L^1_W\) is not the predual of \(L^\infty_W\). The predual is \(L^1/L^1_{W^\perp,0}\), and \((L^1_W)^*=L^\infty/L^\infty_{W^\perp,0}\), where \(W^\perp\) is the orthogonal complement in \(V_m\otimes\mathbb R^k\) and the index \(0\) means mean zero. The classical analogue is \(H^1\), which fails the DPP, and \(H^\infty\), \(L^1/H^1_0\), which have it." *Severity:* optional.

**F6. Cosmetic.** (i) The title says that martingales "have the DPP"; it should say "Spaces of bounded vector-valued functions on trees with linear constraints on the increments", since no martingale property is assumed. (ii) The text does not say why Corollary 4 is not trivial, that is, why \(\mathrm{Lip}_0(K)\not\simeq\ell_\infty\). I have only numerical evidence for this (Section 9). (iii) Not in the text: the bibliography of [P] gives the pages 245–253 for Bourgain's paper; it is 246–253.

I found no constant that is used before it is chosen, no wrong dependence, no unstated smallness or genericity assumption, and no sentence in Sections 1–8 that is stronger than what is proved. The quoted theorems (minimax for finite games and for functions that are affine in each variable, Helly, local reflexivity, Fatou, Hahn–Banach, martingale convergence) are used only where their hypotheses hold.

## 3. The points of special care

**(a) Section 2.** The DPP is used in the sequential form: \(x_i\to0\) weakly in \(E\) and \(y_i\to0\) weakly in \(E^*\) imply \(\langle x_i,y_i\rangle\to0\). This is the definition in Bourgain's paper and in [P].

* *Proposition 2.1.* (i) If \(M\) is infinite and all its finite subsets are in \(\mathfrak F_r\), a weak* cluster point \(u\) of the functionals for \(M\cap[1,n]\) has \(|\langle z_i,u\rangle|\ge1/r\) for all \(i\in M\), a contradiction. For \(y_i\) one uses \(B_{E^{**}}\) in the weak* topology. (ii) Local reflexivity for \(E^*\) moves \(y_i\in E^{***}\) to \(E^*\), then the one for \(E\) moves \(x_i\in E^{**}\) to \(E\). Test functionals are pulled back and extended by Hahn–Banach, so \(F\)- and \(G\)-nullity are kept with the same families. The loss is \((1+\epsilon)^{-2}\ge\frac14\). Hence \(E,E^{**},E^{(4)},\dots\) have (L), and each space whose dual has the DPP has it. (iii) is correct; only the products \(\|A\|\|B\|\) enter. (iv) For finite-dimensional \(E_a\) the \(\ell_\infty\)-sum is the bidual of the \(c_0\)-sum; restriction to a large finite \(B\) costs \(\delta/2\). Uncountable families are allowed. Stability under ultraproducts is neither stated nor used; the ultrafilters in Section 8 only define the operators \(B\) with \(BA=\mathrm{id}\).
* *Lemma 2.2* is the minimax theorem for a finite game, plus heredity, plus Fatou. *Lemma 2.3* works for every \(p_0>0\).
* *Application.* Lemma 2.3 is applied to \(\mathfrak G_{r_0}\), \(r_0>96/\delta\), \(p_0=\delta/96\), and to the infinite sequence \((I_j,\pi_j)\), which does not depend on \(q\) or \(G\). So \(q\) is chosen last and nothing is circular.

**(b) Section 3.** Complete re-derivation in Section 4 (first \(h=1\), then general \(h\)), second derivation of the main step in Section 5, independent proof for \(h=1\) in Section 6.

* *Constants.* The recursion (3.9) can be solved: \(K_1=864\,h(h+1)^2/(\pi_{\min}\tau^2)\), \(K_k=K_1\prod_{i<k}(1+K_1|\mathfrak A_i|)\), \(K=(h/\pi_{\min})^{1/2}\bigl(\prod_{i=1}^h(1+K_1|\mathfrak A_i|)-1\bigr)\). So \(K\) depends only on \(\mathcal S,\mathbb P,\tau,h\), and \(\gamma_0=\frac12(h+1)^{-h}\) only on \(h\). Since \(|\mathfrak A_i|\) can be exponentially large in \(|\mathcal S|\), \(K\) is huge; the proof needs only that it is finite and chosen in time.
* *The smallness of \(\mathbb P(L)\) is needed.* If \(\mathbb P(L(P))\le1/(h+1)\) is allowed and \(\tau<1\), the lemma is false for every \(h\). Take \(\mathcal S=\{0,\dots,h\}\) with the uniform probability, a path \(P_0,\dots,P_n\), \(N(P_i)(s)=n_s\) the vertices of a fixed simplex, \(\lambda(P_i)=0\) for \(i<n\), and \(L(P_i)=\{i\bmod(h+1)\}\). If \(\mathbb Eb=0\), then \(|\mathbb E[bN]|\ge c\|b\|_\infty\). In \(h+1\) consecutive nodes every \(|a_s|\) is once at most \(\tau\) and the mean of \(a\) is \(1\), so \(a\) moves by at least \(1-\tau\). The left side of (3.3) is at least \(c'n\), the right side is constant. The text uses \(\gamma_0<1/(h+1)\), so it does not run into this.
* *Search for a counterexample, \(h=2\).* With the allowed value \(\gamma_0=1/18\) none was found; with forbidden values the same search finds linear growth of \(K\) (Section 9).

**(c) Section 5.** All sets are finite (finite forest, finite \(\mathcal J\)), so there is no question of measurability. The class of strategies is the box (4.6), a product of compact intervals, and it contains the control \(1\) for every \(J\). Lemma 5.2 uses the minimax theorem for a function that is affine in each variable on compact convex sets. Formula (5.6) and the two maxima that give the weights \(A_J\) are correct. The cost \(\mathfrak B=144/(\delta\eta)\) enters in two places: it makes the stopped mass small in Lemma 5.1, and it is beaten by \(\kappa\) in (7.3). The errors in Lemma 5.1 add up to \(3\delta/32<\delta/8\). The bound \(m\) on the number of children is used only in (4.3), as a union bound over the children for "critical". The overshoot condition of [P] is not needed, because \(\mathbf F_\psi\) follows \(x_l\) with a factor \(1-\psi(P)\in[-\tau,1+\tau]\) that is common to all children of a node; increments are never cut.

*The weights \(a_J\) (Section 6).* They are averages of densities on the finite space \(\mathcal S_k=\mathcal J_<\times\{1,\dots,m_2\}\) over \(m_2\) independent copies of the later labels. (6.9) is an identity for every function \(f\) of \(J\), so (6.3) holds with the same \(K_k^*\), which does not see the later labels. If \(J_>\) is bad at \(P\), the copy \(\mathbf J_r=J_>\) is itself bad; so either \(r=r_1\), or a second copy is bad, which has probability at most \(m_2\beta\). This is correct.

**(d) Theorem 1.** The number \(N=\max I_q\) depends only on \(F,G,\delta,h,m,\mathbb K\): by (7.1)–(7.3) the data of step \(k\) depend on \(I_1,\dots,I_{k-1}\), and \(K_k^*\) is independent of the forest \(\mathcal P_l\), of \(N_J\) and of the sets \(L(P)\). The spaces \(W_Q\) enter only in "\(\mathbf F_\psi\in X\)". A martingale property is never used: (1) the norm is the supremum over all nodes and is turned into a maximum over leaves by the added leaves \(Q^\sharp\); (2) (4.2) needs only that \(x\mapsto x(Q)_\rho\) has norm at most \(1\) for every node \(Q\); (3) functionals are represented by functions \(v\) on the leaves; (4) all expectations are over labels, never over the tree. For \(\mathbb K=\mathbb C\) the factor \(1-\psi\) is real, so complex subspaces \(W_Q\) cause no problem, and \(h'=2h\) is used consistently.

*Attempts to break Theorem 1 by simple examples.* Unbounded \(m\) or \(h\) gives \(\ell_2^n\) (Section 1 of the text), so both bounds are needed. For \(m=1\), \(h=2\), \(W_{n-1}=\mathbb R\,w_n\), \(w_n=(\cos n\epsilon,\sin n\epsilon)\), put \(a_n=\langle x_n,w_n\rangle\), \(b_n=\langle x_n,w_n^\perp\rangle\). The constraint is \(b_n=\cos\epsilon\,b_{n-1}-\sin\epsilon\,a_{n-1}\). So the space is isomorphic, uniformly in \(\epsilon\in(0,1]\) and in the length, to \(\mathbb R\oplus\{b:|b|\le C,\ |b_n-b_{n-1}|\le C\epsilon\}\), a space of Lipschitz functions on a subset of the line, hence to an \(\ell_\infty\)-space. If the directions alternate between \(e_1\) and \(e_2\) on a binary tree, one gets a sum of two scalar spaces of [P]. No contradiction.

**(e) Corollaries 2 and 3, and Pham's theorem.**

* *Corollary 2.* Truncated trees are finite forests with at most \(m\) children per node; finite \(\ell_\infty\)-sums are disjoint unions; \(BA=\mathrm{id}\), and the limit along \(\mathfrak U\) keeps the increments in the finite-dimensional spaces \(W_Q\). Infinitely many roots are allowed.
* *Corollary 3.* \(f\mapsto x_f\) is an isometry onto \(X(T,W)\) by martingale convergence. \(L^\infty_W\) is weak* closed, because it is defined by weak* continuous functionals \(f\mapsto\sum_i\langle\varphi_i,\mathbb E[f|Q_i]-\mathbb E[f|Q]\rangle\), \(\varphi\in W^\perp\). So it is the dual of \(L^1/(L^\infty_W)_\perp\).
* *No contradiction with Pham* ([arXiv:2611.29017v1](https://arxiv.org/abs/2611.29017), 21 November 2026, Theorem 5.2; quoted correctly in the text). By orthogonality of the increments \((L^\infty_W)_\perp=L^1_{W^\perp,0}\) and \((L^1_W)^*=L^\infty/L^\infty_{W^\perp,0}\). If \(L^1_W\) fails the DPP, then \((L^1_W)^*\) fails it. This is a quotient of \(L^\infty\), not the space \(L^\infty_W\), and the DPP does not pass to quotients. A direct check: let \(0\ne w\in W\) and \(v_n(\omega)=w_{\omega_n}\). If \(W\) contains no rank-one matrix, then \(\|\sum c_nv_n\|_{(L^1_W)^*}\le C(\sum|c_n|^2)^{1/2}\) by Janson's theorem (Pham's inequality (1)). So \(v_n\to0\) weakly in \(L^1_W\) and in \((L^1_W)^*\), but \(\int|v_n|^2\) is constant; this is the failure of the DPP. In \(L^\infty_W\) the same functions are equivalent to the unit vector basis of \(\ell_1\), because they are independent and take values of both signs in some coordinate. So they are not weakly null there, and Corollary 3 is not contradicted.

**(f) Corollary 4.** (a) is correct (barycentric coordinates). (b): \(D\) is injective, the increment formula \(x_f(wi)-x_f(w)=D_i(g_w)\) is correct, and the extension from \(V_j\) to \(V_{j+1}\) is unique and consistent by (a); I also checked (a) and (b) with exact rational arithmetic for \(n=2\), \(k=3,4\) and \(n=3\), \(k=2,3\). (c): in the chain \(p_{k-j},\dots,p_0,p'\) any two consecutive points are vertices of a common cell, which gives \(2M\varrho2^{-j}\); the lower bound \(|p-p'|\ge c2^{-j}\) follows from the lattice \(\Gamma\), with a constant that depends only on \(V_0\). (d): \(\mathrm{Lip}_0(K)\) is the range of a norm-one projection in the \(\ell_\infty\)-sum of the \(\mathrm{Lip}_0(V_k)\), which is isomorphic to one space \(X(T,W)\) with \(h=n\), \(m=n+1\); the constants of (8.1) do not depend on \(k\), and Proposition 2.1(iii) applies. The final note (the elements are not martingales for \(n\ge2\)) is correct, also if some of the \(p_Q(Q')\) vanish.

**(g) Literature.** I found no source for Theorem 1, for the DPP of \(L^\infty_W\) and its duals, or for \(\mathrm{Lip}_0(K)\). Known are the two parts in F1 and F2. Details in Section 10.

## 4. Re-derivation of the chasing lemma

**The case \(h=1\).** Let \(x\) be a non-constant cloud in \(\mathbb R\), \(\sigma^2=\operatorname{Var}x\), \(z=(x-\bar x)/\sigma\), \(p=\bar x+\sigma\omega\). For \(\mathbb P(A)\le\frac14\) let \(I_A=\{\mathbb E[bz]:b\in\mathcal A^{(1)}_A\}\), a compact interval. Then \(U_A(p,x)=-\sigma(1-\varepsilon\operatorname{dist}(\omega,I_A)^2)^{1/2}\).

* *Common point.* \(\mathbb P(A_1\cup A_2)\le\frac12\), so \(\emptyset\ne I_{A_1\cup A_2}\subset I_{A_1}\cap I_{A_2}\), and all \(I_A\) have a common point \(y_0\).
* *Main step.* Let \(p\) minimize \(K_1\sum_AU_A+|\cdot-p'|\) and let \(\rho=\operatorname{dist}(\omega,I_{A_0})>0\). If \(p\) moves towards \(\bar x+\sigma y_0\) with speed \(1\), no \(U_A\) grows, \(U_{A_0}\) has a derivative at most \(-\varepsilon\rho\), and \(|\cdot-p'|\) at most \(1\). So \(K_1\varepsilon\rho\le1\), and \(\rho\le\varsigma^2/12<\varsigma\). Since \(b+gz\in\mathcal A_A^{(2)}\) for \(b\in\mathcal A_A^{(1)}\), \(|g|\le\varsigma\), there is for every \(A\) an \(a\in\mathcal A_A^{(2)}\) with \(xa=p\); the point \(p\) is the same for all \(A\).
* *Superadditivity.* For \(a,b\in\mathcal D\), \(c=b-a\): \(\Theta_a(xb,x)=-(\operatorname{Var}x-\varepsilon(\mathbb E[cx])^2)^{1/2}=-\|(I-\varepsilon c\otimes c)^{1/2}\tilde x\|_{L^2}\) is minus a seminorm of \(x\), because \(\varepsilon\|c\|^2\le\frac12\).
* *Sum over the forest.* The move at \(P\) costs at most \(\mathcal U(N(P)a(P^-),N(P))-\mathcal U(N(P)a(P),N(P))\). By superadditivity the first terms for the children of \(P\) sum to at most the second term at \(P\) plus \(K\mathbb E|\lambda(P)|\). The sum telescopes, and \(\mathcal U\le0\) at the roots.

**General \(h\).** The scheme is the same. I checked the following points separately.

* (3.4)–(3.8): \(T_x(I-\varepsilon c\otimes c)T_x^*\ge\frac12C(x)\), and \(-\Theta_a(xb,x)\) is the trace norm of \(T_x(I-\varepsilon c\otimes c)^{1/2}\), a seminorm in \(x\). (3.8) uses \(\mathbb E|x|^2\le\max|x|\,\mathbb E|x|\le(\mathbb E|x|)^2/\pi_{\min}\).
* Levels: \(h+1\) sets of \(\mathfrak A_{i+1}\) have their union in \(\mathfrak A_i\); \(h+1\) sets of \(\mathfrak A_1\) have a union of probability at most \(\frac12\), so \(\mathcal A_A^{(1)}\ne\emptyset\) for it.
* (3.15): \(\mathbb E[z\langle g,z\rangle]=g\) and \(|\langle g,z\rangle|\le\varsigma z_{\max}=\tau/(h+1)\).
* (3.16), (3.17) and (3.18): correct, including the restriction to \(H=\operatorname{ran}C(x)\) and the bound \(M_t^{-1}\le2C(x)^{-1}\) for all \(t\).
* Induction: for \(i\ge k\) and \(A\in\mathfrak A_i\subset\mathfrak A_k\) one has \(y\in\mathcal Z_A^{(k)}\subset\mathcal Z_A^{(i)}\), so these terms have a good sign and all but one can be dropped. For \(i<k\) the crude bound (3.17) is absorbed by the choice of \(K_k\). The factor \(|S(y-\omega)|\le6s_k\) cancels against \(s_l\ge s_k\), \(l\le k\), so the result does not depend on how degenerate the cloud is. This is the decisive point.
* Helly is applied in \(\mathbb R^d\), \(d\le h\), and in affine subspaces of dimension at most \(h\), to finite families of compact convex sets. The induction ends at \(k=d\) with level \(d+1\le h+1\).

## 5. Second derivation of Lemma 3.2 by first-order conditions

This replaces the finite differences (3.16)–(3.18). Notation as in the text; all matrices are taken on \(H=\operatorname{ran}C(x)\).

The map \(w\mapsto-\operatorname{tr}(C-\varepsilon ww^T)^{1/2}\) is convex, since \(w\mapsto C-\varepsilon ww^T\) is concave and \(\operatorname{tr}M^{1/2}\) is increasing and concave. Its gradient is \(G=\varepsilon D^{-1}w\), \(D=(C-\varepsilon ww^T)^{1/2}\). So \(\Theta_a(p,x)\) is jointly convex in \((a,p)\), and \(\mathcal U(\cdot,x)\) is convex. Let \(a_A=a_A^{(i)}\) be a minimizer for \(U_A^{(i)}(p,x)\), \(w=p-xa_A=Su_A\).

1. Minimality of \(a_A\): \(\langle G,x(a'-a_A)\rangle\le0\) for \(a'\in\mathcal A_A^{(i)}\).
2. The upper derivative of \(U_A^{(i)}(\cdot,x)\) at \(p\) in a direction \(v\) is at most \(\langle G,v\rangle\) (competitor \(a_A\)).
3. Let \(v=S(y-\omega)\) with \(y=za'\), \(a'\in\mathcal A_A^{(i)}\). Then \(v=x(a'-a_A)-w\), so \(\langle G,v\rangle\le-\varepsilon\langle D^{-1}w,w\rangle\le-\varepsilon\langle S^{-1}w,w\rangle=-\varepsilon\sum_ls_lu_{A,l}^2\), because \(D^2\le S^2\) implies \(D\le S\).
4. In every case \(|\langle G,v\rangle|\le\varepsilon(2|u_A|^2)^{1/2}|v|\le\varepsilon\sqrt{72}\,|v|\le|v|\).
5. Optimality of \(p\): \(0\le\sum_iK_i\sum_{A\in\mathfrak A_i}\langle G_A^{(i)},v\rangle+|v|\).

Take \(y\) from \((E_k)\), so \(|v|\le6s_k\). Then for every \(A\in\mathfrak A_k\)
\[
\varepsilon K_ks_k\sum_{l\le k}\bigl(u_{A,l}^{(k)}\bigr)^2\le\Bigl(1+\sum_{i<k}K_i|\mathfrak A_i|\Bigr)6s_k,\qquad\text{so}\quad\sum_{l\le k}\bigl(u_{A,l}^{(k)}\bigr)^2\le\varsigma^2/2 .
\]
The tolerance (3.15) and Helly's theorem finish the induction as in the text. The result agrees with the text (with a factor \(2\) to spare).

## 6. An equivalent statement, and an independent proof for \(h=1\)

**Equivalent form.** The chasing lemma holds with the constant \(K\) if and only if: *for every finite forest \(\mathcal P\), all \(x:\mathcal P\to\mathbb R^h\) with \(|x|\le1\) and all sets \(L(P)\) there are densities \(a(P)\) with (3.2) and*
\[
\Bigl|\sum_{\text{root}<P_1\le P}\bigl(a_s(P_1)-a_s(P_1^-)\bigr)x(P_1)\Bigr|\le K\qquad\text{for all }P\in\mathcal P,\ s\in\mathcal S .
\]
Indeed, let \(V_{a,x}(P)(s)\) be the vector on the left. The left side of (3.3) is \(\max_{|x|\le1}\sum_P\mathbb E\langle V_{a,x}(P),\lambda(P)\rangle\). This is affine in \(a\) and linear in \(x\) and in \(\lambda\), so by two applications of the minimax theorem \(\max_\lambda\min_a\max_x=\max_x\min_a\max_\lambda\), where \(\sum_P\mathbb E|\lambda(P)|\le1\). By Abel summation the statement says: *labels \(s\) bet \(a_s\) on the increments of a bounded path; the average bet is \(1\); the labels in \(L(P)\) bet almost nothing; and all gains stay bounded* (the sum above and the gain differ by at most \(6\)).

**Proof for \(h=1\), \(\mathbb P(L)\le\frac14\), by another potential.** Along a path let \(c=a-1\), and let \(D\) be the vector of the gains minus the average gain: \(D'=D+c\,dx\), \(\mathbb ED=0\), \(D=0\) at the root. We may choose \(c\) in \(\mathcal C_L^{(\tau)}=\{\mathbb Ec=0,\ |c|\le1+\tau,\ |c+1|\le\tau\text{ on }L\}\), knowing \(D,x,L\) but not \(dx\). We show that \(\|D\|_{L^2}\) stays bounded.

* The intervals \(J_L(D)=\{\mathbb E[cD]:c\in\mathcal C_L^{(0)}\}\) meet pairwise, since \(\mathbb P(L_1\cup L_2)\le\frac12\). Let \(M_0(D)\) be the midpoint of their intersection; it is Lipschitz and positively homogeneous of degree \(1\).
* Replacing \(c\) by \(c+\theta\tau D/\|D\|_\infty\), \(|\theta|\le1\), we see that \(\{\mathbb E[cD]:c\in\mathcal C_L^{(\tau)}\}\supset M_0(D)+[-c_\tau\|D\|,c_\tau\|D\|]\) with \(c_\tau=\tau\sqrt{\pi_{\min}}\).
* Let \(M\) be smooth on \(D\ne0\), positively homogeneous of degree \(1\), \(|M-M_0|\le\frac{c_\tau}2\|D\|\). Then \(\nabla M\) is bounded and \(|\nabla^2M|\le C/\|D\|\). Choose \(\kappa\) large depending on \(M\), then \(R\) large. For \(\|D\|\ge R\) there is \(c\in\mathcal C_L^{(\tau)}\) with \(\mathbb E[cD]-x\langle\nabla M(D),c\rangle=M(D)+\kappa^2x\).
* Let \(\Psi=\|D\|^2-2xM(D)-\kappa^2x^2\). For this \(c\) the terms of first order in \(dx\) cancel, and \(\Psi'-\Psi\le dx^2\bigl(\|c\|^2-2\langle\nabla M,c\rangle-\kappa^2+O(1/R)\bigr)\le0\). For \(\|D\|<R\) take any \(c\in\mathcal C_L^{(\tau)}\). Since \(\Psi=\|D\|^2+O(\|D\|+1)\), \(D\) stays bounded by a constant that depends only on \(\mathcal S,\mathbb P,\tau\). \(\square\)

This proof shares no estimate with Section 3 of the text. I did not carry it over to \(h\ge2\). There it meets a difficulty if one singular value of \(D\) is much smaller than another, because the slack in the small direction is then too small. This is, heuristically, why the text needs \(h\) levels and the weights \(K_1\ll\dots\ll K_h\).

## 7. The predual in Corollary 3 from Bourgain's Proposition 2 (for F2)

*Proposition 2 of Bourgain (1984).* Let \(X\subset C(G;E)\), \(\dim E<\infty\), \((x_n^*)\subset X^*\) bounded, \(\delta>0\). Suppose that for all \(\varphi\in C(G)\), \(\epsilon>0\) there is a weakly null sequence \((x_n^{**})\) in \(B_{X^{**}}\) with \(\limsup|\langle x_n^*,x_n^{**}\rangle|>\delta\) and \(\operatorname{dist}(\varphi x_n^{**},X^{**})<\epsilon\) for all \(n\). Then \(X\) contains a sequence \((x_k)\) equivalent to the basis of \(c_0\) with \(\sup_n|\langle x_n^*,x_k\rangle|>\delta/2\) for all \(k\).

Let \(C_W=C(\Omega;\mathbb R^k)\cap L^\infty_W\), and let \(E_j\) be the conditional expectation for \(\mathcal F_j\).

1. *\((C_W)^*\) has the DPP.* Suppose that \(x_n^*\to0\) weakly in \((C_W)^*\), \(x_n^{**}\to0\) weakly in \((C_W)^{**}\), \(\|x_n^{**}\|\le1\) and \(|\langle x_n^*,x_n^{**}\rangle|>\delta'>\delta\). If \(\varphi_j\) is \(\mathcal F_j\)-measurable and \(x\in C_W\), then \(\varphi_j(x-E_jx)\in C_W\): its increments vanish up to level \(j\), and later they are the increments of \(x\) times a constant. Hence \(\operatorname{dist}(\varphi x_n^{**},C_W^{**})\le\|\varphi-\varphi_j\|_\infty+\|\varphi_j\|_\infty\|E_j^{**}x_n^{**}\|\). As \(E_j|_{C_W}\) has finite rank, the last norm tends to \(0\). So the hypothesis holds (replace finitely many \(x_n^{**}\) by \(0\)). We get a \(c_0\)-sequence \((x_k)\). But the restrictions of \(x_n^*\) to its span are weakly null in \(\ell_1\), so they tend to \(0\) in norm (Schur). So \(\sup_k|\langle x_n^*,x_k\rangle|\le\delta/4\) for \(n\ge n_0\), and for each \(n<n_0\) \(\langle x_n^*,x_k\rangle\to0\) as \(k\to\infty\). This contradicts \(\sup_n|\langle x_n^*,x_k\rangle|>\delta/2\).
2. *The predual \(P_W=L^1/(L^\infty_W)_\perp\) has the DPP.* Let \(J:P_W\to(C_W)^*\), \((Jf)(x)=\int\langle f,x\rangle\), and \(\mathcal T:L^\infty_W\to(C_W)^{**}\), \(\mathcal Tz=\text{w*-}\lim_{j\to\mathfrak U}E_jz\). Both are bounded and linear, and \(\langle\mathcal Tz,Jf\rangle=\lim_j\int\langle f,E_jz\rangle=\int\langle f,z\rangle\). If \(f_n\to0\) weakly in \(P_W\) and \(z_n\to0\) weakly in \(P_W^*=L^\infty_W\), then \(\int\langle f_n,z_n\rangle=\langle\mathcal Tz_n,Jf_n\rangle\to0\) by 1. \(\square\)

This gives nothing for \(L^\infty_W\). By 2. \(J^*\mathcal T=\mathrm{id}\), so \(L^\infty_W\) is complemented in \((C_W)^{**}\), and the DPP of this bidual would suffice; but the method does not reach biduals. Bourgain himself writes on p. 246 that it is "not clear how they can be localized in order to show DPP of the bidual spaces".

## 8. Proof of the equivalence in Section 0 (for F3)

Let \(X=W^{1,\infty}(\mathbb T^d)\), and let \(\sigma_j\) be convolution operators with \(\|\sigma_j\|\le1\), \(\sigma_j:X\to C^{(1)}\), \(\sigma_jx\to x\) in \(C^{(1)}\) for \(x\in C^{(1)}(\mathbb T^d)\), and weak* in \(X\) for \(x\in X\).

* *If \(C^{(1)}(\mathbb T^d)^{**}\) has the DPP, then \(X\) has it.* \(X\) is a dual space. So \(x\mapsto\text{w*-}\lim_{\mathfrak U}\sigma_jx\in C^{(1)**}\) and the canonical map \(C^{(1)**}\to X\) show that \(X\) is complemented in \(C^{(1)**}\).
* *Conversely let \(X\) have the DPP.*
  1. *\(\ell_\infty(X)\) has the DPP.* Let \(B\) be the unit ball of \(\mathbb R^d\). Put scaled copies of functions \(g_j\in\mathrm{Lip}_0(B)\) into disjoint balls of \(\mathbb T^d\), each continued by \(\min(1,2-|z|)^+g_j(z/\max(1,|z|))\). With the restrictions as left inverse this shows that \(\ell_\infty(\mathrm{Lip}_0(B))\) is complemented in \(X\). By a finite Lipschitz partition of unity \(X\) is complemented in \((\mathrm{Lip}_0(B)\oplus\mathbb K)^M\). So \(\ell_\infty(X)\) is complemented in \((\ell_\infty(\mathrm{Lip}_0(B))\oplus\ell_\infty)^M\), hence in \((X\oplus\ell_\infty)^M\), which has the DPP.
  2. *So \(X\) has (L).* Suppose that there are \((F,G,\delta)\)-systems \((x_i^N,y_i^N)_{i\le N}\) for all \(N\). Let \(x_i=(x_i^N)_N\in\ell_\infty(X)\), with \(x_i^N=0\) for \(i>N\), and \(\langle(z^N)_N,y_i\rangle=\lim_{N\to\mathfrak U}\langle z^N,y_i^N\rangle\). Regard \(\ell_\infty(X)\) as a subspace of \(C(\mathcal K)\), \(\mathcal K\) the Stone–Čech compactification of the discrete set \(\mathbb N\times B_{X^*}\). For each \(t\in\mathcal K\) the finite subsets of \(\{i:|x_i(t)|>1/r\}\) belong to \(\mathfrak F_r\). So \(x_i\to0\) pointwise on \(\mathcal K\), hence weakly. By Goldstine's theorem the finite subsets of \(\{i:|\langle v,y_i\rangle|>1/r\}\) belong to \(\mathfrak G_r\) for \(v\in B_{\ell_\infty(X)^{**}}\). So \(y_i\to0\) weakly. But \(|\langle x_i,y_i\rangle|\ge\delta\), a contradiction.
  3. *So \(C^{(1)}\) has (L).* If \((x_i,y_i)_{i\le N}\) is an \((F,G,\delta)\)-system in \(C^{(1)}\), then for large \(j\) \((x_i,\sigma_j^*y_i)_{i\le N}\) is an \((F,G,\delta/2)\)-system in \(X\). By Proposition 2.1(ii) \(C^{(1)**}\) has the DPP. \(\square\)

## 9. Numerical experiments (evidence and tests of formulas; not part of any proof)

The scripts are in `checks/trees-and-scales-audit-a`.

* *Formulas of Section 3.* (3.5), (3.7), (3.8), (3.16), (3.17): 20000 random tests in double precision (`test_sec3.py`), no violation beyond rounding (relative size \(10^{-7}\)). (3.17), joint convexity of \(\Theta\), \(\langle D^{-1}w,w\rangle\ge\langle S^{-1}w,w\rangle\): 600 tests with 50 digits (`test_317.py`), no violation.
* *Lemma 3.2 with the constants of the text.* \(h=1\), 60 digits: 400 random clouds, no violation (`lemma32_h1.py`). \(h=2\), quadruple precision, 8 labels (six of probability \(1/18\), two of \(1/3\)), clouds with \(s_2/s_1\) down to \(10^{-8}\): 2400 clouds, no violation (`lemma32_h2.cpp`). \(h=2\), 18 labels of probability \(1/18\), 988 sets in \(\mathfrak A_1\): 120 clouds, no violation (`lemma32_h2_18.cpp`). There is also no violation if \(K_2\) is replaced by the smaller \(K_1\) (1200 clouds with 8 labels, 120 with 18 labels). With the much too small constants \(K_1=K_2=100\) violations occur (68, 56 and 67 in three runs of 400 clouds with 8 labels, 2 of 60 with 18 labels), so the test is not empty.
* *Search for a counterexample to the chasing lemma* in the form of Section 6, by linear programming and random changes of \(x\) and \(L\), \(\tau=0.1\) (`chase_lp.py`, `run_h2*.py`). The table shows the largest lower bounds for \(K\) that were found (a bound for a path also holds for longer paths).

| \(h\) | bound for \(\mathbb P(L)\) | forest | lower bound for \(K\) |
|---|---|---|---|
| 1 | 1/2 (forbidden) | paths of length 5, 10, 20, 40 | 7.2, 10.8, 21.6, 50.4 |
| 1 | 1/4 (allowed) | same | 1.2 to 1.3 |
| 2 | 1/3 (forbidden) | same | 2.7, 5.7, 9.7, 9.7 |
| 2 | 1/4 (not covered by the lemma) | same | 1.2, 1.7, 2.0, 2.3 |
| 2 | 1/18 (allowed) | paths up to length 80, binary trees with 31, 63 and 127 nodes (the last: one search) | at most 0.73 |

* *Sections 4–6* (`steps_check.py`, `avg62.py`, `dual52.py`). 2300 random trees with three groups of labels, exact rational arithmetic, statuses computed literally from the definitions: the partition into steps, (4.4), (4.5), (4.8), (5.1), (5.6), the maximum over the controls, (6.1) and the identity for \(\Sigma\) in Lemma 6.1 always hold; (4.9) holds in floating point. (6.9) and (6.2): 3458 exact random instances. Lemma 5.2 on 12 random trees: agreement up to \(10^{-8}\).
* *Corollary 4.* (a), (b): exact, see 3(f). The path metric of \(V_k\) is at most twice the Euclidean metric for \(n=2,3,4\), without growth in \(k\) (`gasket_metric.py`). The absolute projection constant of \(\mathrm{Lip}(V_k)\), path metric, \(n=2\), is 1.333, 1.667, 2.083, 2.529, 2.957 for \(k=0,\dots,4\) (`projconst.py`). This growth suggests that \(\mathrm{Lip}_0(K)\not\simeq\ell_\infty\), that is, that Corollary 4 is not trivial; it is not a proof.

## 10. Literature

Searches on 30 December 2026: arXiv API ("Dunford–Pettis", "Lipschitz-free", Lipschitz functions with "fractal" and "Sierpinski", "Sobolev martingale"), Hexagon, zbMATH Open, Crossref, general web search. **No source was found for Theorem 1, for the DPP of \(L^\infty_W\) and its duals, or for \(\mathrm{Lip}_0\) of a gasket.**

* J. Bourgain, *The Dunford–Pettis property for the ball-algebras, the polydisc-algebras and the Sobolev spaces*, Studia Math. 77 (1984), 246–253 ([DOI](https://doi.org/10.4064/sm-77-3-246-253)); read completely in an OCR text. Theorem 1 and Proposition 2 give the DPP of the duals of \(A(B_d)\), \(A(\mathbb D^d)\), \(C^{(k)}(\mathbb T^d)\); the biduals are left open (p. 246).
* J. Bourgain, *New Banach space properties of the disc algebra and \(H^\infty\)*, Acta Math. 152 (1984), 1–48; introduction and Section 5 in an OCR text. Corollary 5.4: \(H^\infty\) and all its duals have the DPP. The method (ultraproducts, liftings of minimal norm) is special for \(H^\infty\).
* J. Bourgain, *On the Dunford–Pettis property*, Proc. Amer. Math. Soc. 81 (1981), 265–272; statements in an OCR text. \(\ell_\infty\)-sums of \(L^1\)-spaces and spaces with a local \(\ell_\infty(\ell_1)\)-structure. I see no way to get \(X(T,W)\) from it.
* S. F. Saccone, *Tight uniform algebras*, MSRI Publ. 33 (1998), 135–154, Theorems 2.7–2.9: the form of Bourgain's method for subspaces of \(C(K)\).
* F. Mason, [arXiv:2609.28842v1](https://arxiv.org/abs/2609.28842) (23 September 2026), Theorem 1, Corollary 2: see F1.
* J. Pham, [arXiv:2611.29017v1](https://arxiv.org/abs/2611.29017) (21 November 2026), Theorem 5.2, and [arXiv:2612.15855v1](https://arxiv.org/abs/2612.15855) (9 December 2026): \(L^1\)-type spaces only.
* K. Kazaniecki, R. Lechner, [arXiv:2610.01628v1](https://arxiv.org/abs/2610.01628) (1 October 2026): the spaces of martingales with constrained increments, factorization of operators; no statement on the DPP.
* S. Hamad, [hexagon:2612.05193v1](https://hexagonmath.org/abs/2612.05193) (21 December 2026): DPP of \(\mathcal F(X)\) for Banach spaces \(X\); [hexagon:2612.02454v1](https://hexagonmath.org/abs/2612.02454) (15 December 2026): Grothendieck property of \(\mathrm{Lip}_0(X)\). Nothing on the DPP of \(\mathrm{Lip}_0\).
* T. Kania, J. Kąkol, [arXiv:2610.36194v1](https://arxiv.org/abs/2610.36194) (26 October 2026): uses Mason's theorem.
* R. J. Aliaga, [arXiv:2612.39652v1](https://arxiv.org/abs/2612.39652) (23 December 2026) and [arXiv:2606.02918v2](https://arxiv.org/abs/2606.02918) (1 September 2026); R. J. Aliaga, R. Medina, [arXiv:2611.15672v2](https://arxiv.org/abs/2611.15672) (13 November 2026); M. Jung, C. Petitjean, A. Procházka, A. Quilis, [arXiv:2606.11723v1](https://arxiv.org/abs/2606.11723) (10 June 2026); Z. Silber, [arXiv:2612.20229v1](https://arxiv.org/abs/2612.20229) (12 December 2026); R. J. Smith, [arXiv:2612.45124v1](https://arxiv.org/abs/2612.45124) (28 December 2026); C. Gartland, M. Ostrovskii, Y. Rabani, R. Young, [arXiv:2602.19434v2](https://arxiv.org/abs/2602.19434) (29 November 2026): searched for the DPP, for \(\mathrm{Lip}_0\) and for gaskets; nothing that contains or contradicts the results.

## 11. Limits of this audit

* Of [P] I checked only what the text uses: Lemmas 5, 7, 8, Proposition 6, Remark 17, and the statements of Theorems 12 and 21.
* The three papers of Bourgain were read in OCR texts that a web search returned. The OCR may contain misprints in formulas. I checked the proof of Proposition 2 in it.
* S. V. Kislyakov, Dokl. Akad. Nauk SSSR 225:6 (1975), 1252–1255, was not opened; I saw only the bibliographic page.
* A literature search cannot exclude a source that uses other words.
* There is no formal verification. The numerical tests are no proof.
