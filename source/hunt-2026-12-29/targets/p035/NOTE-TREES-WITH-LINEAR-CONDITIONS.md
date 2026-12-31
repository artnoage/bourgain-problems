*Written on 30 December 2026 by an AI agent (Grok Bot using Grok Build). It decides no case of the question of P035, and it says nothing about the cotype of the Lipschitz-free space over \(\mathbb R^d\) for \(d\ge2\). Another AI agent, who had no part in writing the text, audited all of it in a hostile way (`AUDIT-TREES-WITH-LINEAR-CONDITIONS.md`). The verdict is "valid with minor fixes"; no mathematical error was found. The fixes are made in this version. They concern references, credits and wording; no theorem was changed, and in the proofs only references, a definition and explanations were added. The following was added after the audit: from the report, the paragraph on arbitrary preduals after Corollary 1, the addition to Remark 4 and the sentences in Section 6 on the part of Corollary 2 that can be reduced to earlier papers; by the AI agent that prepared the publication, two credits, after Corollary 3 to [DJKOS], for a part of (b), and in Section 6 to an older paper of this collection. This agent also read the whole text, these pieces and Section 9 of the report line by line and found no mathematical problem. The report contains a second derivation of the most critical step, the estimate of \(I_4\) in 4.5; there is no independent proof of the whole. The text is not refereed, and no human has checked it. sha256 of the audited version: 85db564b04f7a3623f27ad14c79561c2ae42358b124a24e30f096d1ce82471f9.*

# Bounded scalar functions on trees with linear constraints on the increments: the predual is a GT space of cotype 2

(Problem P035, Bourgain's question on the Dunford–Pettis property of the bidual of \(C^{(1)}(\mathbb T^d)\). This text is self-contained up to the quoted theorems (Maurey, Pietsch, local reflexivity, and [DJKOS, Lemma 3.2] for Corollary 3(a)). The spaces \(X(T,W)\) are the spaces of `NOTE-TREES-AND-SCALES.md`, Part I, in the case of scalar functions; there property (L), and so the Dunford–Pettis property of \(X(T,W)\) and of its duals, is proved for trees with a bounded number of children. Here the geometry of the predual is studied. The soft truncation of the flux in Section 3 is essentially the same as in `NOTE-COTYPE-STRIPS.md`, Section 2.)

## 0. Statement

All scalars are real. Let \(T\) be a forest, finite or infinite, in which every node \(Q\) has a finite set \(\mathrm{ch}(Q)\) of children. A node without children is a leaf. We write \(Q\le P\) if \(Q\) lies on the path from a root to \(P\). For every node \(Q\) that is not a leaf let \(W_Q\) be an arbitrary linear subspace of \(\mathbb R^{\mathrm{ch}(Q)}\). Let \(X(T,W)\) be the space of all bounded functions \(x:T\to\mathbb R\) with
\[
(x(Q')-x(Q))_{Q'\in\mathrm{ch}(Q)}\in W_Q\qquad\text{for all nodes }Q\text{ that are not leaves},\qquad\|x\|=\sup_{Q\in T}|x(Q)| .
\]
It is a weak* closed subspace of \(\ell_\infty(T)=\ell_1(T)^*\), so it is the dual of \(X_*(T,W):=\ell_1(T)/X(T,W)_\perp\). Let
\[
\mathfrak d=\mathfrak d(T,W)=\sup_Q\ \min\{1+\log|\mathrm{ch}(Q)|,\ 1+\dim W_Q\},
\]
where \(Q\) runs through the nodes that are not leaves (\(\mathfrak d=1\) if there are none). If every node has at most \(m\) children, then \(\mathfrak d\le1+\log m\).

Let \(\xi=(\xi_1,\dots,\xi_n)\) be either a sequence of independent standard Gaussian variables or a sequence of independent symmetric signs.

**Theorem H1.** There is an absolute constant \(C_0\) such that for all \(T,W\) as above with \(\mathfrak d<\infty\), all \(n\) and all \(y_1,\dots,y_n\in X_*(T,W)\)
\[
\sup\Bigl\{\sum_{i=1}^n\langle f_i,y_i\rangle:\ f_i\in X(T,W),\ \sum_{i=1}^n|f_i(Q)|^2\le1\ \ \forall Q\in T\Bigr\}\ \le\ C_0\sqrt{\mathfrak d}\ \ \mathbb E\Bigl\|\sum_{i=1}^n\xi_iy_i\Bigr\| .\tag{H}
\]

\(C_0\) is absolute. So the constant in (H) depends on \((T,W)\) only through \(\mathfrak d\), and not on the depth of \(T\). No martingale property of the elements of \(X(T,W)\) is assumed.

**Corollary 1.** Let \(\mathfrak d<\infty\) and \(K=C_0\sqrt{\mathfrak d}\).
(a) \(X_*(T,W)\) has cotype 2 with constant \(K\): \((\sum\|y_i\|^2)^{1/2}\le K\,\mathbb E\|\sum\xi_iy_i\|\), for signs and for Gaussian variables.
(b) \(X_*(T,W)\) is a GT space: every bounded operator \(u:X_*(T,W)\to\ell_2\) is \(1\)-summing, \(\pi_1(u)\le K'\|u\|\), where \(K'\) depends only on \(\mathfrak d\).
(c) (Random functions with prescribed correlations.) If \(f_1,\dots,f_n\in X(T,W)\) and \(\sum_i|f_i(Q)|^2\le1\) for all \(Q\), then there are functions \(x_\xi\in X(T,W)\), \(\xi\in\{-1,1\}^n\), with \(\|x_\xi\|\le K\) and \(2^{-n}\sum_\xi\xi_ix_\xi=f_i\) for all \(i\).
(d) If \(R:\ell_2\to X(T,W)\) and \(S:X(T,W)\to\ell_2\) are bounded operators, then the approximation numbers of \(SR\) satisfy \(a_n(SR)\le2K\|S\|\|R\|n^{-1/2}\). So \(SR\) is compact, and if \(\ell_2^n\) is \(\lambda\)-isomorphic to a \(\mu\)-complemented subspace of \(X(T,W)\), then \(n\le(2K\lambda\mu)^2\).

By (a) and (b) every predual of \(X(T,W)\), and not only \(X_*(T,W)\), is a GT space of cotype 2. Indeed, if \(Z^*\) is isomorphic to \(X(T,W)\), then \(Z^{**}\) is isomorphic to \(X_*(T,W)^{**}\), and by local reflexivity both properties pass from a space to its bidual and from the bidual to the space.

**Corollary 2 (martingales; quotients of \(L_1\)).** Let \((\mathcal F_k)_{k\ge0}\) be an increasing sequence of finite \(\sigma\)-algebras on a probability space, \(\mathcal F_0\) trivial, whose union generates the \(\sigma\)-algebra of the space, let all atoms have positive measure, and let every atom of \(\mathcal F_k\) contain at most \(m\) atoms of \(\mathcal F_{k+1}\). Let \(Y\) be a closed subspace of \(L_1\) which is spanned by a set of functions \(g\), each of which has the following form: \(g\) is \(\mathcal F_{k+1}\)-measurable, \(g=0\) outside of an atom \(Q\) of \(\mathcal F_k\), and \(\int g=0\) (\(k\) and \(Q\) depend on \(g\)). Then \(L_1/Y\) is a GT space of cotype 2 with constants that depend only on \(m\); the cotype 2 constant is at most \(C_0\sqrt{1+\log m}\).

For the dyadic \(\sigma\)-algebras on \([0,1]\) and a set \(\mathcal A\) of Haar functions \(h_I=\mathbf 1_{I^+}-\mathbf 1_{I^-}\) (without the constant function) the statement on cotype 2 is the theorem of Dilworth, Kutzarova, Ostrovskii and Speckhofer [DKOS, Theorem 1]. The inequality (H), and so the GT property, is not stated in [DKOS], but for these spaces it can also be read off from the end of the proof there (the functions \(z_j\) in the proof of Theorem 2 there, with \(\eta=\mathbb E\|\sum_j\varepsilon_jx_j+Y\|\) if this number is not \(0\), lie in \(x_j+Y\) and satisfy \(\int(\sum_j|z_j|^2)^{1/2}\le C\,\mathbb E\|\sum_j\varepsilon_jx_j+Y\|\)).

**Corollary 3 (transportation cost spaces).** (a) Let \(G\) be a finite connected graph (multiple edges are allowed) with edges of arbitrary positive lengths and with two vertices \(s\ne t\) such that every edge lies on a simple path from \(s\) to \(t\) and all simple paths from \(s\) to \(t\) have the same length. Then the transportation cost space \(\mathcal F(G)\) with respect to the path metric is a GT space of cotype 2 with absolute constants.

(b) Let \(H\) be a finite graph without isolated vertices, with two distinguished vertices \(s\ne t\) and with oriented edges, such that all directed walks from \(s\) to \(t\) (vertices may be repeated) have the same number \(\ell\ge1\) of edges and every edge lies on such a walk. Let \(H_0\) be a single edge, and let \(H_{k+1}\) arise from \(H_k\) if every edge is replaced by a copy of \(H\) (\(s\) and \(t\) are put at the beginning and at the end of the edge). (These are the recursive families of graphs of Lee and Raghavendra [LR]; their transportation cost spaces were studied by Dilworth, Kutzarova and Ostrovskii [DKO].) Then the spaces \(\mathcal F(H_k)\) with respect to the path metric are GT spaces of cotype 2 with constants that do not depend on \(k\); the cotype 2 constant is at most \(C_0\,\min\{1+\log|E(H)|,\,|V(H)|-1\}^{1/2}\).

The cotype 2 of the spaces in (a), with an absolute constant, is Theorem 1.3 of [DJKOS]. The GT property is not stated there, but it can also be derived from the proofs in [DKOS] and [DJKOS], because in the proof of [DJKOS, Theorem 1.3] \(\mathcal F(G)\) is \(1\)-complemented in a quotient of \(L_1\) by Haar functions (up to an approximation of the lengths); the proof here is different. The diamond graphs with arbitrary branching and the Laakso graphs belong to (a). So do the graphs \(H_k\) in (b), if all simple paths from \(s\) to \(t\) in \(H\), whether they follow the orientation or not, have \(\ell\) edges. For these \(H\) the cotype 2 in (b), with an absolute constant, is contained in [DJKOS, Theorem 1.3], too (see the remark after that theorem on the recursive graphs of [DKO, Section 4.1]). In (b) the graph \(H\) need not be series-parallel; an example is the Hamming cube \(\{0,1\}^N\), \(N\ge3\), oriented upwards, with \(\ell=N\). For such \(H\) some dependence of the constants on \(H\) is necessary, because for every \(d\) and \(\delta>0\) the space \(\mathcal F(\{0,1\}^N)\) contains a \((1+\delta)\)-isometric copy of \(\ell_\infty^d\) if \(N\ge N(d,\delta)\) (Bourgain; quoted from the introduction of [DKOS]).

**Remark 4 (the order \(\sqrt{\mathfrak d}\) is right).** Let \(T\) consist of one root with \(m=2^n\) children, which are numbered by the signs \(\varepsilon\in\{-1,1\}^n\), and let \(W=\{(\sum_i\varepsilon_ia_i)_\varepsilon:a\in\mathbb R^n\}\). The function \(x\) with the value \(t\) at the root and the increments \(\sum_i\varepsilon_ia_i\) has the norm \(\max_\varepsilon|t+\sum_i\varepsilon_ia_i|=|t|+\sum_i|a_i|\) (the maximum over the children is at least \(|t|\)). So \(X(T,W)=\ell_1^{n+1}\) and \(X_*(T,W)=\ell_\infty^{n+1}\) isometrically. The unit vectors show that the cotype 2 constant of this space is at least \(\sqrt{n+1}\), and \(n+1=1+\dim W=1+\log_2m\). So for signs the order \(\sqrt{\mathfrak d}\), or \(\sqrt{1+\log m}\), cannot be improved in Theorem H1, in Corollary 1(a) and in Corollary 2 (here with one step, \(2^n\) atoms of equal measure and \(Y\) spanned by the Walsh functions of degree at least 2). For Gaussian variables the order \(\sqrt{\mathfrak d}\) in (H) is right, too. Let \(c>0\) be a small absolute constant, \(n=[c\log m]\ge1\), let \(J:\ell_2^n\to\ell_\infty^m\) be a linear map with \(\frac12|a|\le\|Ja\|\le|a|\), and let \(T\) be one root with \(m\) children and \(W=J(\ell_2^n)\). For \(a\in\ell_2^n\) let \(Ra\in X(T,W)\) be \(0\) at the root and \(Ja\) on the children, and for \(x\in X(T,W)\) let \(Sx=J^{-1}\bigl((x(Q')-x(\mathrm{root}))_{Q'}\bigr)\). Then \(SR=\mathrm{id}\), \(\|R\|\le1\), \(\|S\|\le4\), and the proof of Corollary 1(d) gives \(1\le8Kn^{-1/2}\) for every constant \(K\) with (H); here \(\dim W=n\). For the Gaussian version of Corollary 1(a) I do not know the right order.

*Addition to Remark 4, from finding 8 and Section 9 of the audit report.* (i) The bound for Gaussian variables has a shorter proof, with a better constant. For the functions \(f_i=Re_i\) and the functionals \(y_i(x)=\langle Sx,e_i\rangle\), \(i\le n\), we have \(\sum_i|f_i(Q)|^2\le\|R\|^2\le1\) for all \(Q\), \(\langle f_i,y_i\rangle=1\) and \(\|\sum_i\xi_iy_i\|=\sup_{\|x\|\le1}\langle\xi,Sx\rangle\le4|\xi|\). So (H) gives \(n\le4K\,\mathbb E|\xi|\le4K\sqrt n\), that is \(K\ge\frac14\sqrt n\). (ii) The question in the last sentence of the remark has an answer: the order is again \(\sqrt{\mathfrak d}\). There are trees that consist of one root and finitely many children, with spaces \(W\), such that \(\mathfrak d\to\infty\) and the best constant in the Gaussian version of Corollary 1(a) is at least \(c\sqrt{\mathfrak d}\) with an absolute constant \(c>0\). In place of all sign vectors one uses about \(e^{k/\log k}\) random sign vectors in \(\{-1,1\}^k\). The proof is in Section 9 of the report.

Notation: \(C\) denotes absolute positive constants, which may change from line to line; \(C_0,C_1,\dots\) are fixed.

## 1. Reductions

**1.1 Finite forests.** Both sides of (H) are continuous functions of \((y_i)\in X_*(T,W)^n\), and the classes of the finitely supported elements of \(\ell_1(T)\) are dense in \(X_*(T,W)\). So let every \(y_i\) be represented by a finitely supported function. There are finitely many roots and a number \(g\) such that all these functions are supported by the finite set \(T'\) of the nodes that have distance at most \(g\) from one of these roots. If \(x\in X(T,W)\), then \(x|_{T'}\in X(T',W)\). Conversely, \(x'\in X(T',W)\) has an extension \(x\in X(T,W)\) with the same norm: if \(P\in T\setminus T'\) lies above a node \(Q\in T'\) of distance \(g\) from its root, let \(x(P)=x'(Q)\), and let \(x=0\) on the other trees; the new increments vanish. So the norms of \(\sum\xi_iy_i\) and the left sides of (H) are the same for \(T\) and for \(T'\). We may assume that \(T\) is finite.

**1.2 Functionals on the leaves.** To every node \(Q\) that is not a leaf we add one more child \(Q^*\), which is a leaf, and we replace \(W_Q\) by \(\{(w,0):w\in W_Q\}\) (the coordinate of \(Q^*\) is \(0\)). The extension \(x(Q^*)=x(Q)\) defines an isometry between the old and the new space \(X(T,W)\). \(\dim W_Q\) does not change, \(1+\log(|\mathrm{ch}(Q)|+1)\le2(1+\log|\mathrm{ch}(Q)|)\), so \(\mathfrak d\) becomes at most \(2\mathfrak d\). A functional \(x\mapsto\sum_{Q}y(Q)x(Q)\) can be written with the leaves only. So we may assume from now on:

> \(T\) is finite; every node \(Q\) that is not a leaf has a child \(Q^*\) that is a leaf, and \(x(Q^*)=x(Q)\) for all \(x\in X:=X(T,W)\).

In particular \(\|x\|=\max_{b\in\mathcal L}|x(b)|\), where \(\mathcal L\) is the set of the leaves. Let \(T^\circ=T\setminus\mathcal L\), and \(\mathcal L(Q)=\{b\in\mathcal L:b\ge Q\}\). The letter \(b\) always denotes a leaf, and \(Q'\) a child of \(Q\); \(\sum_{Q'}\) is the sum over \(Q'\in\mathrm{ch}(Q)\).

**1.3 Facts on \(\xi\).** For \(a\in\mathbb R^n\) and every event \(\Omega\)
\[
\mathbb E\langle\xi,a\rangle^2=|a|^2,\quad\mathbb E\langle\xi,a\rangle^4\le3|a|^4,\quad\mathbb E|\langle\xi,a\rangle|\ge\tfrac1{\sqrt3}|a|,\quad\mathbb P(|\langle\xi,a\rangle|>s|a|)\le2e^{-s^2/2},\quad\mathbb E\langle\xi,a\rangle^2\mathbf 1_\Omega\le\sqrt3\,|a|^2\,\mathbb P(\Omega)^{1/2}.\tag{1.1}
\]
(The third one follows from the first two by Hölder's inequality, \(\mathbb EX^2\le(\mathbb E|X|)^{2/3}(\mathbb EX^4)^{1/3}\), the last one by the Cauchy–Schwarz inequality.) If \(P\) is an orthogonal projection of rank \(D\) in \(\mathbb R^n\), then
\[
\mathbb P(|P\xi|>s)\le2^{D/2}e^{-s^2/4}.\tag{1.2}
\]
Indeed, let \(g\) be a standard Gaussian vector independent of \(\xi\). Then \(\mathbb E\exp(\frac14|P\xi|^2)=\mathbb E_\xi\mathbb E_g\exp(2^{-1/2}\langle Pg,\xi\rangle)\le\mathbb E_g\exp(\frac14|Pg|^2)=2^{D/2}\).

## 2. The setting

**2.1 Representing functions.** Let \(\Pi\) be the left side of (H). By compactness there is \(f=(f_1,\dots,f_n)\in X^n\) with \(|f(Q)|\le1\) for all \(Q\in T\) (Euclidean norm in \(\mathbb R^n\)) and \(\sum_i\langle f_i,y_i\rangle=\Pi\). By 1.2 the restriction to \(\mathcal L\) is an isometric embedding of \(X^n\), with the norm \(\max_Q|g(Q)|\), into \(\ell_\infty(\mathcal L;\mathbb R^n)\). By the Hahn–Banach theorem there is \(v:\mathcal L\to\mathbb R^n\) with \(\sum_b|v(b)|=\Pi\) and \(\sum_i\langle g_i,y_i\rangle=\sum_bg(b)\cdot v(b)\) for all \(g\in X^n\). So the \(i\)-th coordinate of \(v\) represents \(y_i\), and
\[
f(b)\cdot v(b)=|v(b)|\quad(b\in\mathcal L),\qquad\sum_b|v(b)|=\Pi .\tag{2.1}
\]
For every \(\xi\in\mathbb R^n\) let \(\mu_\xi:\mathcal L\to\mathbb R\) be a function that represents \(\sum_i\xi_iy_i\), that is \(\sum_bg(b)\mu_\xi(b)=\sum_i\xi_i\langle g,y_i\rangle\) for \(g\in X\), with \(\sum_b|\mu_\xi(b)|=\|\sum\xi_iy_i\|\). It can be chosen as a Borel function of \(\xi\): among all minimal representing functions take the one with the smallest Euclidean norm. (The set of all \((\xi,\mu)\) with \(\mu\) minimal is closed, and the smallest Euclidean norm is a lower semicontinuous function of \(\xi\). So the graph of this choice is a Borel set, and a function with a Borel graph is a Borel function.) Let
\[
M=\mathbb E\sum_b|\mu_\xi(b)|=\mathbb E\Bigl\|\sum_i\xi_iy_i\Bigr\|,\qquad T_\xi(b)=\langle\xi,v(b)\rangle-\mu_\xi(b),\qquad N_\xi(Q)=\sum_{b\in\mathcal L(Q)}T_\xi(b)\quad(Q\in T).
\]
We may assume \(0<\Pi\) and \(M\le\Pi\). Then \(\mathbb E\sum_b|T_\xi(b)|\le\Pi+M\le2\Pi\).

**Lemma 1 (closedness).** For every \(\xi\): \(N_\xi(R)=0\) for every root \(R\), \(N_\xi(Q)=\sum_{Q'}N_\xi(Q')\) for \(Q\in T^\circ\), and
\[
\sum_{Q'\in\mathrm{ch}(Q)}(g(Q')-g(Q))\,N_\xi(Q')=0\qquad\text{for all }g\in X,\ Q\in T^\circ .\tag{2.2}
\]

*Proof.* \(\sum_bg(b)T_\xi(b)=0\) for all \(g\in X\). The function that is \(1\) on the tree with root \(R\) and \(0\) on the other trees belongs to \(X\); this gives \(N_\xi(R)=0\). The second statement is clear. For (2.2) let \(\tilde g(P)=g(Q')-g(Q)\) if \(P\ge Q'\in\mathrm{ch}(Q)\), and \(\tilde g(P)=0\) if \(P\) lies above no child of \(Q\). The increments of \(\tilde g\) at \(Q\) are those of \(g\), and its other increments vanish. So \(\tilde g\in X\), and \(0=\sum_b\tilde g(b)T_\xi(b)\) is (2.2). \(\square\)

**2.2 The reference measure.** Let \(\kappa_0>0\) be so small that \(\kappa_0\sum_{Q\in T}|\mathcal L(Q)|\le\Pi\), and let
\[
\nu(Q)=\mathbb E|N_\xi(Q)|+\kappa_0|\mathcal L(Q)|>0\ \ (Q\in T),\qquad S(Q)=\sum_{Q'}\nu(Q'),\quad\beta(Q)=S(Q)-\nu(Q)\ \ (Q\in T^\circ).
\]
Since \(|\mathcal L(Q)|=\sum_{Q'}|\mathcal L(Q')|\), we have \(\beta(Q)=\mathbb E[\sum_{Q'}|N_\xi(Q')|-|N_\xi(Q)|]\ge0\) ("births"). The sum of the \(\beta(Q)\) telescopes:
\[
\sum_{Q\in T^\circ}\beta(Q)\le\sum_b\nu(b)\le\mathbb E\sum_b|T_\xi(b)|+\kappa_0|\mathcal L|\le3\Pi .\tag{2.3}
\]

**Lemma 2 (energy of \(f\)).** Let \(a(Q')=f(Q')-f(Q)\in\mathbb R^n\) for \(Q\in T^\circ\), \(Q'\in\mathrm{ch}(Q)\). Then \(|a(Q')|\le2\),
\[
\Bigl|\sum_{Q'}\nu(Q')a(Q')\Bigr|\le2\beta(Q)+2\kappa_0|\mathcal L(Q)|,\qquad\sum_{Q\in T^\circ}\sum_{Q'}\nu(Q')|a(Q')|^2\le20\,\Pi .\tag{2.4}
\]

*Proof.* Let \(\sigma=\pm1\) be the sign of \(N_\xi(Q)\) (\(\sigma=1\) if \(N_\xi(Q)=0\)). By (2.2) \(\sum_{Q'}N_\xi(Q')a(Q')=0\). So
\[
\Bigl|\sum_{Q'}|N_\xi(Q')|a(Q')\Bigr|=\Bigl|\sum_{Q'}(|N_\xi(Q')|-\sigma N_\xi(Q'))a(Q')\Bigr|\le2\sum_{Q'}(|N_\xi(Q')|-\sigma N_\xi(Q'))=2\Bigl(\sum_{Q'}|N_\xi(Q')|-|N_\xi(Q)|\Bigr).
\]
The expectation of this, and \(\sum_{Q'}\kappa_0|\mathcal L(Q')||a(Q')|\le2\kappa_0|\mathcal L(Q)|\), give the first inequality. Next \(|a(Q')|^2=|f(Q')|^2-|f(Q)|^2-2f(Q)\cdot a(Q')\), hence
\[
\sum_{Q'}\nu(Q')|a(Q')|^2=\sum_{Q'}\nu(Q')|f(Q')|^2-S(Q)|f(Q)|^2-2f(Q)\cdot\sum_{Q'}\nu(Q')a(Q')\le\sum_{Q'}\nu(Q')|f(Q')|^2-\nu(Q)|f(Q)|^2+4\beta(Q)+4\kappa_0|\mathcal L(Q)| .
\]
The sum over \(Q\in T^\circ\) telescopes; it is at most \(\sum_b\nu(b)|f(b)|^2+12\Pi+4\Pi\le19\Pi\). \(\square\)

## 3. Truncation of the flux

Let \(\lambda\ge4\) be a parameter. Let \(\theta:\mathbb R\to[0,1]\) be a fixed decreasing \(C^2\)-function with \(\theta=1\) on \((-\infty,0]\) and \(\theta=0\) on \([1,\infty)\), and let
\[
\chi(n)=\theta\bigl(\lambda^{-1}\log|n|-1\bigr)\ (n\ne0),\quad\chi(0)=1,\qquad\varphi(n)=n\chi(n).
\]
So \(\chi(n)=1\) for \(|n|\le e^\lambda\) and \(\chi(n)=0\) for \(|n|\ge e^{2\lambda}\). For \(n>0\) we have \(\varphi'=\chi+\lambda^{-1}\theta'\), \(\varphi''=(\lambda^{-1}\theta'+\lambda^{-2}\theta'')/n\), with \(\theta',\theta''\) taken at \(\lambda^{-1}\log n-1\). So there is an absolute constant \(C_1\ge1\) with
\[
|\varphi|\le e^{2\lambda},\quad|\varphi'|\le C_1,\quad|\varphi(n)-n\varphi'(n)|\le\tfrac{C_1}\lambda|n|,\quad|\varphi''(n)|\le\tfrac{C_1}{\lambda|n|}\mathbf 1[e^\lambda\le|n|\le e^{2\lambda}],\tag{3.1}
\]
\[
|\chi(x)-\chi(y)|\le\tfrac{C_1}\lambda\,\ell(x,y),\qquad\ell(x,y)=\text{length of }[\log|x|,\log|y|]\cap[\lambda,2\lambda]\tag{3.2}
\]
(the interval between the two logarithms in any order; \(\log0=-\infty\)). Let \(p\) be the even convex \(C^1\)-function on \(\mathbb R\) with
\[
p=0\text{ on }[-e^{\lambda/2},e^{\lambda/2}],\qquad p''(s)=\frac{C_1}{\lambda|s|}\text{ for }e^{\lambda/2}<|s|<e^{3\lambda},\qquad p''(s)=0\text{ for }|s|>e^{3\lambda}.
\]
Then \(|p'|\le\frac{C_1}\lambda\cdot\frac{5\lambda}2\le3C_1\), and
\[
0\le p(n)\le3C_1|n|\,\mathbf 1[|n|\ge e^{\lambda/2}],\qquad0\le np'(n)-p(n)=\int_0^{|n|}sp''(s)ds\le\tfrac{C_1}\lambda|n| .\tag{3.3}
\]
Let \(L=2e^{2\lambda}\), \(H(n)=\frac12n^2\) for \(|n|\le L\) and \(H(n)=L|n|-\frac12L^2\) for \(|n|\ge L\). \(H\) is convex and \(C^1\), \(H(n)\le L|n|\), and \(0\le nH'(n)-H(n)\le\frac12L^2\). For a convex \(C^1\)-function \(q\) let \(B_q(x,y)=q(x)-q(y)-q'(y)(x-y)\ge0\).

**Lemma 3.** For all \(x,y\in\mathbb R\)
(a) \(|\varphi(x)-\varphi(y)-\varphi'(y)(x-y)|\le B_p(x,y)\);
(b) \(|x|\,|\chi(x)-\chi(y)|^2\le\frac C\lambda B_p(x,y)\) if \(xy>0\) and \(e^{-1}\le|x|/|y|\le e\);
(c) \(|x|\,|\chi(x)-\chi(y)|\le C\,B_p(x,y)\) in all other cases;
(d) \(|\varphi(x)-\varphi(y)|^2\le CB_H(x,y)\).

*Proof.* (a) By (3.1) \(|\varphi''|\le p''\), so \(p\pm\varphi\) are convex.

For (b) and (c) let \(\ell=\ell(x,y)>0\); otherwise \(\chi(x)=\chi(y)\). Then \(\max(|x|,|y|)>e^\lambda\), \(\min(|x|,|y|)<e^{2\lambda}\), and \(\ell\le\lambda\). By Taylor's formula \(B_p(x,y)=\int_y^x(x-s)p''(s)ds\).

(b) \(|x|\) and \(|y|\) lie in \([e^{\lambda-1},e^{2\lambda+1}]\subset[e^{\lambda/2},e^{3\lambda}]\), and \(|s|\le e|x|\) between \(x\) and \(y\). So \(B_p(x,y)\ge\frac{C_1}{e\lambda|x|}\cdot\frac12(x-y)^2\). On the other hand \(\ell\le|\log|x|-\log|y||\le e|x-y|/|x|\), so by (3.2) \(|x||\chi(x)-\chi(y)|^2\le C\lambda^{-2}|x-y|^2/|x|\le C\lambda^{-1}B_p(x,y)\).

(c) *First case: \(|x|>e|y|\).* We may assume \(x>0\). Then \([|y|,x]\subset[y,x]\), and with \(s=e^l\)
\[
B_p(x,y)\ge\int_{|y|}^x(x-s)p''(s)ds=\frac{C_1}\lambda\int_{\lambda_1}^{\lambda_2}(x-e^l)dl,\qquad\lambda_1=\max(\log|y|,\tfrac\lambda2),\quad\lambda_2=\min(\log x,3\lambda).
\]
We claim \(\lambda_2-\lambda_1\ge\max(1,\ell)\). We have \(\log x>\lambda\) and \(\log|y|<2\lambda\). If \(\log x>3\lambda\), then \(\lambda_2-\lambda_1\ge\lambda\). If \(\log x\le3\lambda\) and \(\log|y|\ge\frac\lambda2\), then \(\lambda_2-\lambda_1=\log x-\log|y|\). If \(\log x\le3\lambda\) and \(\log|y|<\frac\lambda2\), then \(\lambda_2-\lambda_1=\log x-\frac\lambda2\ge\frac\lambda2\ge1\) and \(\log x-\frac\lambda2\ge\min(\log x,2\lambda)-\lambda\ge\ell\). This proves the claim. For \(l\le\frac12(\lambda_1+\lambda_2)\) we have \(e^l\le e^{-1/2}x\). So \(B_p(x,y)\ge\frac{C_1}\lambda\cdot\frac{\lambda_2-\lambda_1}2(1-e^{-1/2})x\ge c\,x\,\ell/\lambda\), and (c) follows from (3.2).
*Second case: \(|x|<|y|/e\).* We may assume \(y>0\). Then \(B_p(x,y)=\int_x^y(s-x)p''(s)ds\ge\int_{|x|}^y(s-|x|)p''(s)ds=\frac{C_1}\lambda\int_{\lambda_1}^{\lambda_2}(e^l-|x|)dl\) with \(\lambda_1=\max(\log|x|,\frac\lambda2)\), \(\lambda_2=\min(\log y,3\lambda)\), and again \(\lambda_2-\lambda_1\ge\max(1,\ell)\). For \(l\ge\frac12(\lambda_1+\lambda_2)\) we have \(e^l\ge e^{1/2}|x|\). So \(B_p(x,y)\ge c|x|\ell/\lambda\).
*Third case: \(xy<0\) and \(e^{-1}\le|x|/|y|\le e\).* We may assume \(x>0\). Then \(x\ge e^{\lambda-1}\), and \(B_p(x,y)\ge\int_0^x(x-s)p''(s)ds=\frac{C_1}\lambda\int_{\lambda/2}^{\lambda_2}(x-e^l)dl\) with \(\lambda_2=\min(\log x,3\lambda)\), \(\lambda_2-\frac\lambda2\ge\frac\lambda2-1\ge\max(1,\frac\lambda4)\). As in the first case \(B_p(x,y)\ge cx\ge c|x||\chi(x)-\chi(y)|\).

(d) If \(|x|,|y|\le L\), then \(B_H(x,y)=\frac12(x-y)^2\) and \(|\varphi(x)-\varphi(y)|\le C_1|x-y|\). If \(|y|\le\frac L2\) and \(|x|>L\), then \(B_H(\cdot,y)\) is convex with minimum at \(y\), so \(B_H(x,y)\ge B_H(\pm L,y)\ge\frac18L^2\), and \(|\varphi(x)-\varphi(y)|=|\varphi(y)|\le e^{2\lambda}=\frac L2\). If \(|x|\le\frac L2\) and \(|y|>L\), then \(B_H(x,y)=\frac12(L\mp x)^2\ge\frac18L^2\) and \(|\varphi(x)-\varphi(y)|\le\frac L2\). In all other cases \(|x|,|y|\ge\frac L2=e^{2\lambda}\) and \(\varphi(x)=\varphi(y)=0\). \(\square\)

**Lemma 4 (exceptional leaves).** \(\displaystyle\mathbb E\sum_b|T_\xi(b)|\,\mathbf 1\bigl[|T_\xi(b)|\ge e^{\lambda/2}\nu(b)\bigr]\le7M+16e^{-\lambda/2}\,\Pi .\)

*Proof.* Fix \(b\), \(a=|v(b)|\), \(m_b=\mathbb E|\mu_\xi(b)|\). If \(m_b\ge\frac a4\), then \(\mathbb E|T_\xi(b)|\le a+m_b\le5m_b\). Let \(m_b<\frac a4\). By (1.1) \(\nu(b)\ge\mathbb E|\langle\xi,v(b)\rangle|-m_b\ge\frac a4\). If \(|T_\xi(b)|\ge e^{\lambda/2}\nu(b)\), then either \(|\langle\xi,v(b)\rangle|\le|\mu_\xi(b)|\) and \(|T_\xi(b)|\le2|\mu_\xi(b)|\), or \(|T_\xi(b)|\le2|\langle\xi,v(b)\rangle|\) and \(|\langle\xi,v(b)\rangle|\ge\frac18e^{\lambda/2}a\). Since \(\mathbb E|X|\mathbf 1[|X|\ge s]\le\mathbb EX^2/s\), the expectation is at most \(2m_b+16e^{-\lambda/2}a\). Sum over \(b\). \(\square\)

Let
\[
n(Q)=\frac{N_\xi(Q)}{\nu(Q)}\ (Q\in T),\qquad\hat n(Q)=\frac{N_\xi(Q)}{S(Q)}=\sum_{Q'}\frac{\nu(Q')}{S(Q)}\,n(Q')\ (Q\in T^\circ),
\]
\[
F(Q)=\chi(n(Q))N_\xi(Q)=\nu(Q)\varphi(n(Q)),\qquad\tau(Q)=F(Q)-\sum_{Q'}F(Q')\ (Q\in T^\circ).
\]
These are functions of \(\xi\), and \(\mathbb E|n(Q)|\le1\).

**Lemma 5.** With absolute constants \(C\)
(a) \(\displaystyle\mathbb E\sum_{Q\in T^\circ}\sum_{Q'}\nu(Q')B_p(n(Q'),\hat n(Q))\le C\bigl(M+\tfrac1\lambda\Pi\bigr)\);
(b) \(\displaystyle\mathbb E\sum_{Q\in T^\circ}|\tau(Q)|\le C\bigl(M+\tfrac1\lambda\Pi\bigr)\);
(c) \(\displaystyle\mathbb E\sum_{Q\in T^\circ}\sum_{Q'}\nu(Q')\,|\varphi(n(Q'))-\varphi(\hat n(Q))|^2\le Ce^{4\lambda}\,\Pi .\)

*Proof.* Let \(q\) be a convex \(C^1\)-function, \(q\ge0\). Since \(\sum_{Q'}\nu(Q')(n(Q')-\hat n(Q))=0\),
\[
\sum_{Q'}\nu(Q')B_q(n(Q'),\hat n(Q))=\sum_{Q'}\nu(Q')q(n(Q'))-S(Q)q(\hat n(Q)),\qquad\frac{d}{ds}\Bigl[s\,q\bigl(\tfrac Ns\bigr)\Bigr]=q(n)-nq'(n),\ \ n=\tfrac Ns .\tag{3.4}
\]
(a) Let \(q=p\). By (3.3), with \(N=N_\xi(Q)\), \(S(Q)p(\hat n(Q))\ge\nu(Q)p(n(Q))-\int_{\nu(Q)}^{S(Q)}\frac{C_1}\lambda\frac{|N|}sds\), and
\[
\mathbb E\int_{\nu(Q)}^{S(Q)}\frac{|N_\xi(Q)|}sds\le\nu(Q)\log\frac{S(Q)}{\nu(Q)}\le S(Q)-\nu(Q)=\beta(Q).\tag{3.5}
\]
So the expectation of the left side of (3.4) is at most \(\mathbb E[\sum_{Q'}\nu(Q')p(n(Q'))-\nu(Q)p(n(Q))]+\frac{C_1}\lambda\beta(Q)\). The sum over \(Q\in T^\circ\) telescopes. By (3.3), Lemma 4 and (2.3) it is at most
\(3C_1\mathbb E\sum_b|T_\xi(b)|\mathbf 1[|n(b)|\ge e^{\lambda/2}]+\frac{3C_1}\lambda\Pi\le C(M+e^{-\lambda/2}\Pi+\frac1\lambda\Pi)\).

(b) By Lemma 3(a) and \(\sum_{Q'}\nu(Q')(n(Q')-\hat n(Q))=0\) we have \(|S(Q)\varphi(\hat n(Q))-\sum_{Q'}\nu(Q')\varphi(n(Q'))|\le\sum_{Q'}\nu(Q')B_p(n(Q'),\hat n(Q))\). By (3.1) and the formula for the derivative in (3.4), applied to \(\varphi\), \(|S(Q)\varphi(\hat n(Q))-\nu(Q)\varphi(n(Q))|\le\int_{\nu(Q)}^{S(Q)}\frac{C_1}\lambda\frac{|N_\xi(Q)|}sds\), whose expectation is at most \(\frac{C_1}\lambda\beta(Q)\) by (3.5). Now use (a) and (2.3).

(c) By Lemma 3(d) it is enough to estimate the sum with \(B_H(n(Q'),\hat n(Q))\). Let \(q=H\) in (3.4); then \(S(Q)H(\hat n(Q))\ge\nu(Q)H(n(Q))-\frac12L^2\beta(Q)\). The telescoping sum is at most \(\mathbb E\sum_b\nu(b)H(n(b))+\frac12L^2\cdot3\Pi\le L\,\mathbb E\sum_b|T_\xi(b)|+\frac32L^2\Pi\le CL^2\Pi\). \(\square\)

## 4. Proof of Theorem H1

Let \(A\ge1\) be a second parameter with \(A^2\ge256\,\mathfrak d\). (Here \(\mathfrak d\) is the number of the original forest; for the forest after 1.2 it is at most \(2\mathfrak d\).) Let \(\psi\) be an odd \(C^2\)-function on \(\mathbb R\) with
\[
\psi(s)=s\ \text{ for }|s|\le A,\qquad0\le\psi'\le1,\qquad|\psi''|\le\tfrac2A,\qquad|\psi|\le2A .
\]
(For example \(\psi(s)=\int_0^s\eta(t/A)dt\), \(\eta\) even, \(\eta=1\) on \([0,1]\), \(\eta(1+u)=1-3u^2+2u^3\) for \(0\le u\le1\), \(\eta=0\) on \([2,\infty)\).) Put
\[
g_\xi(Q)=\langle\xi,f(Q)\rangle,\qquad Z(Q)=\psi(g_\xi(Q)),\qquad G(Q')=\langle\xi,a(Q')\rangle=g_\xi(Q')-g_\xi(Q).
\]
For every \(\xi\) the function \(g_\xi=\sum\xi_if_i\) belongs to \(X\). For \(Q\in T^\circ\) let \(\Omega_Q\) be the event that \(|g_\xi(Q)|>\frac A2\) or \(|G(Q')|>\frac A2\) for some \(Q'\in\mathrm{ch}(Q)\).

**4.1 The probability of \(\Omega_Q\).** *We have \(\mathbb P(\Omega_Q)\le4e^{-A^2/128}=:\varepsilon^4\).* First \(\mathbb P(|g_\xi(Q)|>\frac A2)\le2e^{-A^2/8}\), since \(|f(Q)|\le1\). Since \(|a(Q')|\le2\), \(\mathbb P(\max_{Q'}|G(Q')|>\frac A2)\le2|\mathrm{ch}(Q)|e^{-A^2/32}\). Let \(P_Q\) be the orthogonal projection of \(\mathbb R^n\) onto the span of the vectors \(a(Q')\), \(Q'\in\mathrm{ch}(Q)\). The rows \((a_i(Q'))_{Q'}\), \(i\le n\), of the matrix formed by these vectors belong to \(W_Q\), so its rank is at most \(\dim W_Q\). As \(|G(Q')|=|\langle P_Q\xi,a(Q')\rangle|\le2|P_Q\xi|\), (1.2) gives \(\mathbb P(\max_{Q'}|G(Q')|>\frac A2)\le2^{\dim W_Q/2}e^{-A^2/64}\). So with \(\mathfrak d_Q=\min\{1+\log|\mathrm{ch}(Q)|,1+\dim W_Q\}\le2\mathfrak d\le A^2/128\)
\[
\mathbb P(\Omega_Q)\le2e^{-A^2/8}+2e^{\mathfrak d_Q}e^{-A^2/64}\le4e^{-A^2/128}.
\]

**4.2 The main identity.** By (2.1), \(\Pi=\sum_bf(b)\cdot v(b)=\mathbb E\sum_bg_\xi(b)\langle\xi,v(b)\rangle\). Since \(|s-\psi(s)|\le|s|\mathbf 1[|s|>A]\) and \(\mathbb P(|g_\xi(b)|>A)\le2e^{-A^2/2}\le\varepsilon^4\), (1.1) gives \(\mathbb E|g_\xi(b)-Z(b)|^2\le\sqrt3\varepsilon^2\), so
\[
\Pi\le2\varepsilon\Pi+\mathbb E\sum_bZ(b)\langle\xi,v(b)\rangle\le2\varepsilon\Pi+2AM+\mathbb E\sum_bZ(b)T_\xi(b),\tag{4.1}
\]
because \(\langle\xi,v\rangle=T_\xi+\mu_\xi\) and \(|Z|\le2A\). We write \(T_\xi(b)=(1-\chi(n(b)))T_\xi(b)+F(b)\). Since \(F(R)=0\) for the roots,
\[
\sum_bZ(b)F(b)=\sum_{Q\in T^\circ}\Bigl[\sum_{Q'}Z(Q')F(Q')-Z(Q)F(Q)\Bigr]=\sum_{Q\in T^\circ}\Bigl[\sum_{Q'}(Z(Q')-Z(Q))F(Q')-Z(Q)\tau(Q)\Bigr].
\]
If \(\Omega_Q\) does not happen, then \(|g_\xi(Q)|\le A\) and \(|g_\xi(Q')|\le A\) for all \(Q'\), so \(Z(Q')-Z(Q)=G(Q')\). Therefore \(\mathbb E\sum_bZ(b)T_\xi(b)=I_1-I_2+I_3+I_4\) with
\[
I_1=\mathbb E\sum_bZ(b)(1-\chi(n(b)))T_\xi(b),\qquad I_2=\mathbb E\sum_{Q\in T^\circ}Z(Q)\tau(Q),
\]
\[
I_3=\mathbb E\sum_{Q\in T^\circ}\mathbf 1_{\Omega_Q}\sum_{Q'}(Z(Q')-Z(Q))F(Q'),\qquad I_4=\mathbb E\sum_{Q\in T^\circ}\mathbf 1_{\Omega_Q^c}\sum_{Q'}G(Q')F(Q').
\]

**4.3 \(I_1\) and \(I_2\).** \(1-\chi(n(b))=0\) unless \(|n(b)|\ge e^\lambda\). By Lemma 4 and Lemma 5(b), \(|I_1|+|I_2|\le CA(M+\frac1\lambda\Pi)\).

**4.4 \(I_3\).** Let \(d(Q')=\mathbf 1_{\Omega_Q}(Z(Q')-Z(Q))\). Then \(|d(Q')|\le\mathbf 1_{\Omega_Q}|G(Q')|\), so \(\mathbb E|d(Q')|^2\le\sqrt3\varepsilon^2|a(Q')|^2\) by (1.1). With \(F(Q')=\nu(Q')\varphi(n(Q'))\) we write
\[
\sum_{Q'}d(Q')F(Q')=\sum_{Q'}\nu(Q')d(Q')\bigl[\varphi(n(Q'))-\varphi(\hat n(Q))\bigr]+\varphi(\hat n(Q))\sum_{Q'}\nu(Q')d(Q').
\]
By the Cauchy–Schwarz inequality, Lemma 2 and Lemma 5(c), the first terms contribute to \(I_3\) at most \((\sqrt3\varepsilon^2\cdot20\Pi)^{1/2}(Ce^{4\lambda}\Pi)^{1/2}=C\varepsilon e^{2\lambda}\Pi\). For the second terms we use \(|\varphi|\le e^{2\lambda}\) and Taylor's formula \(Z(Q')-Z(Q)=\psi'(g_\xi(Q))G(Q')+\vartheta(Q')\), \(|\vartheta(Q')|\le\frac1AG(Q')^2\le G(Q')^2\):
\[
\mathbb E\Bigl|\sum_{Q'}\nu(Q')d(Q')\Bigr|\le\mathbb E\,\mathbf 1_{\Omega_Q}\Bigl|\Bigl\langle\xi,\sum_{Q'}\nu(Q')a(Q')\Bigr\rangle\Bigr|+\sum_{Q'}\nu(Q')\,\mathbb E\,\mathbf 1_{\Omega_Q}G(Q')^2\le\varepsilon^2\Bigl|\sum_{Q'}\nu(Q')a(Q')\Bigr|+\sqrt3\varepsilon^2\sum_{Q'}\nu(Q')|a(Q')|^2 .
\]
By (2.4) and (2.3) the sum over \(Q\in T^\circ\) is at most \(C\varepsilon^2\Pi\). So \(|I_3|\le C\varepsilon e^{2\lambda}\Pi\) (\(\varepsilon\le2\)).

**4.5 \(I_4\).** By (2.2), applied to \(g_\xi\in X\), \(\sum_{Q'}G(Q')N_\xi(Q')=0\). Hence, for every \(\xi\) and \(Q\),
\[
\sum_{Q'}G(Q')F(Q')=\sum_{Q'}G(Q')\chi(n(Q'))N_\xi(Q')=\sum_{Q'}G(Q')\bigl[\chi(n(Q'))-\chi(\hat n(Q))\bigr]N_\xi(Q').
\]
If \(\Omega_Q\) does not happen, then \(|G(Q')|\le A\). Recall \(|N_\xi(Q')|=\nu(Q')|n(Q')|\).

*Large steps.* The children \(Q'\) for which \(x=n(Q')\), \(y=\hat n(Q)\) do not satisfy the condition in Lemma 3(b) contribute at most
\[
A\,\mathbb E\sum_{Q\in T^\circ}\sum_{Q'}\nu(Q')\,C\,B_p(n(Q'),\hat n(Q))\le CA\bigl(M+\tfrac1\lambda\Pi\bigr),
\]
by Lemma 3(c) and Lemma 5(a).

*Small steps.* Let \(\mathcal E(Q')\) be the event that \(n(Q'),\hat n(Q)\) satisfy the condition in Lemma 3(b) and \(\chi(n(Q'))\ne\chi(\hat n(Q))\). On \(\mathcal E(Q')\) we have \(|n(Q')|\le e^{2\lambda+1}\). Let \(s^2=4(2\lambda+1)\). By (1.1) and \(\mathbb E|n(Q')|\le1\)
\[
\mathbb E\,G(Q')^2|n(Q')|\mathbf 1_{\mathcal E(Q')}\le s^2|a(Q')|^2+e^{2\lambda+1}\,\mathbb E\,G(Q')^2\mathbf 1[|G(Q')|>s|a(Q')|]\le\bigl(s^2+\sqrt6\,e^{2\lambda+1}e^{-s^2/4}\bigr)|a(Q')|^2\le12\lambda|a(Q')|^2 .
\]
By the Cauchy–Schwarz inequality, Lemma 2, Lemma 3(b) and Lemma 5(a), these children contribute at most
\[
\Bigl(\sum_{Q\in T^\circ}\sum_{Q'}12\lambda\,\nu(Q')|a(Q')|^2\Bigr)^{1/2}\Bigl(\mathbb E\sum_{Q\in T^\circ}\sum_{Q'}\nu(Q')\tfrac C\lambda B_p(n(Q'),\hat n(Q))\Bigr)^{1/2}\le(C\lambda\Pi)^{1/2}\bigl(\tfrac C\lambda(M+\tfrac1\lambda\Pi)\bigr)^{1/2}\le C(\Pi M)^{1/2}+C\lambda^{-1/2}\Pi .
\]

**4.6 End of the proof.** By (4.1) and 4.3–4.5 there is an absolute constant \(C_2\ge1\) with
\[
\Pi\le C_2\Bigl[AM+\frac A\lambda\Pi+\lambda^{-1/2}\Pi+\varepsilon e^{2\lambda}\Pi+(\Pi M)^{1/2}\Bigr],\qquad\varepsilon=\sqrt2\,e^{-A^2/512}.
\]
Let \(\lambda=C_3A\) with \(C_3\ge4\) so large that \(C_2(A/\lambda+\lambda^{-1/2})\le\frac18\) for all \(A\ge1\). Then let \(A=C_4\sqrt{\mathfrak d}\) with an absolute constant \(C_4\ge16\) so large that \(C_2\sqrt2\exp(2C_3A-A^2/512)\le\frac18\). Finally \(C_2(\Pi M)^{1/2}\le\frac14\Pi+C_2^2M\). So \(\Pi\le\frac12\Pi+(C_2A+C_2^2)M\), and \(\Pi\le C\sqrt{\mathfrak d}\,M\). \(\square\)

## 5. Proofs of the corollaries

**Corollary 1.** (a) Let \(g_i\in X(T,W)\), \(\|g_i\|\le1\), \(\langle g_i,y_i\rangle=\|y_i\|\), and \(\sum c_i^2=1\). The functions \(f_i=c_ig_i\) satisfy \(\sum_i|f_i(Q)|^2\le1\). So (H) gives \(\sum c_i\|y_i\|\le K\,\mathbb E\|\sum\xi_iy_i\|\). Take the supremum over \((c_i)\).

(b) Let \(Z=X_*(T,W)\), \(u:Z\to\ell_2\), and let \(z_1,\dots,z_N\in Z\) with \(\sum_j|\langle x,z_j\rangle|\le1\) for all \(x\) in the unit ball of \(Z^*=X(T,W)\). The operator \(\ell_\infty^N\to Z\), \(c\mapsto\sum c_jz_j\), has norm at most \(1\). By (a), by a theorem of Maurey [Pi, Theorem 1.10] (operators from a \(C(K)\)-space into a space of cotype 2 are 2-summing, with a constant that depends only on the norm of the operator and on the cotype 2 constant) and by Pietsch's theorem, applied on the compact space \(\{1,\dots,N\}\), there are \(\lambda_j\ge0\), \(\sum\lambda_j=1\), with \(\|\sum_jc_jz_j\|\le K''(\sum_j\lambda_jc_j^2)^{1/2}\) for all \(c\in\mathbb R^N\), where \(K''\) depends only on \(K\). Let \(e_1,\dots,e_n\) be an orthonormal basis of the span of the \(u(z_j)\), let \(b_j=u(z_j)/|u(z_j)|\) (\(b_j=0\) if \(u(z_j)=0\)), \(y_i=\sum_j\langle b_j,e_i\rangle z_j\) and \(f_i=u^*(e_i)\in X(T,W)\). For \(Q\in T\) we have \((\sum_i|f_i(Q)|^2)^{1/2}=\sup_{|c|\le1}|u^*(\sum c_ie_i)(Q)|\le\|u\|\). So by (H)
\[
\sum_j|u(z_j)|=\sum_j\langle u(z_j),b_j\rangle=\sum_i\langle f_i,y_i\rangle\le K\|u\|\,\mathbb E\Bigl\|\sum_j\langle\xi,b_j\rangle z_j\Bigr\|\le K\|u\|K''\Bigl(\sum_j\lambda_j\mathbb E\langle\xi,b_j\rangle^2\Bigr)^{1/2}\le KK''\|u\|,
\]
where \(b_j\) is identified with \((\langle b_j,e_i\rangle)_i\in\mathbb R^n\). (That a space is a GT space of cotype 2 if and only if (H) holds for it with some constant is due to Pisier: [Pi, Proposition 1.11 and the first remark after it, together with Remark 1.5]. This is not used here.)

(c) Let \(\Omega=\{-1,1\}^n\) with the uniform probability. By (H) the linear functional \(\sum\xi_iy_i\mapsto\sum\langle f_i,y_i\rangle\) on the subspace \(\{\sum\xi_iy_i:y_i\in X_*(T,W)\}\) of \(L_1(\Omega;X_*(T,W))\) has norm at most \(K\). (It is well defined, as \(y_i=\mathbb E\,\xi_i\sum_j\xi_jy_j\).) As \(\Omega\) is finite and \(X_*(T,W)^*=X(T,W)\), a Hahn–Banach extension is given by an element \((x_\xi)\) of \(L_\infty(\Omega;X(T,W))\) of norm at most \(K\).

(d) Let \(a_n(U)=\inf\{\|U-V\|:\operatorname{rank}V<n\}\) for an operator \(U\), and let \(0\le s<a_n(SR)\). By the spectral theorem for \(|SR|\) there are orthonormal systems \((e_i)_{i\le n}\), \((h_i)_{i\le n}\) in \(\ell_2\) with \(\langle SRe_i,h_i\rangle\ge s\). By the principle of local reflexivity there are \(y_i\in X_*(T,W)\) with \(\langle Re_l,y_i\rangle=\langle Re_l,S^*h_i\rangle\) for \(i,l\le n\) and \(\|\sum c_iy_i\|\le2\|S\||c|\) for \(c\in\mathbb R^n\). The functions \(f_i=Re_i\) satisfy \((\sum_i|f_i(Q)|^2)^{1/2}\le\|R\|\). So \(ns\le\sum_i\langle Re_i,y_i\rangle\le K\|R\|\,\mathbb E\|\sum\xi_iy_i\|\le2K\|R\|\|S\|\sqrt n\). If \(\ell_2^n\) is \(\lambda\)-isomorphic to a \(\mu\)-complemented subspace, there are \(R,S\) with \(SR=\mathrm{id}_{\ell_2^n}\) and \(\|R\|\|S\|\le\lambda\mu\), and \(a_n(\mathrm{id}_{\ell_2^n})=1\). \(\square\)

**Corollary 2.** Let \(T\) be the tree of all pairs \((k,Q)\), \(Q\) an atom of \(\mathcal F_k\), with the obvious order, and for \(\phi\in L_\infty\) let \(x_\phi(k,Q)\) be the mean value of \(\phi\) on \(Q\). By the martingale convergence theorem \(\phi\mapsto x_\phi\) is an isometry of \(L_\infty\) onto the space of all bounded functions \(x\) on \(T\) with \(\sum_{Q'}\mathbb P(Q')(x(Q')-x(Q))=0\) for all \(Q\). Let \(\mathcal G\) be the given set of functions that spans \(Y\). A function \(g\in\mathcal G\) that belongs to the atom \(Q\) of \(\mathcal F_k\) is constant on the children \(Q'\) of \((k,Q)\), with values \(g(Q')\), and \(\int\phi g=\sum_{Q'}\mathbb P(Q')g(Q')(x_\phi(Q')-x_\phi(Q))\). So \(\phi\in Y^\perp\) if and only if for all \((k,Q)\) the increments \(w=(x_\phi(Q')-x_\phi(Q))_{Q'}\) lie in the space \(W_{(k,Q)}\) of all \(w\) with \(\sum\mathbb P(Q')w(Q')=0\) and \(\sum_{Q'}\mathbb P(Q')g(Q')w(Q')=0\) for all \(g\in\mathcal G\) that belong to \((k,Q)\). Hence \(\phi\mapsto x_\phi\) is an isometry of \(Y^\perp=(L_1/Y)^*\) onto \(X(T,W)\). It is continuous for the weak* topologies, because it is the restriction of the adjoint of \(\ell_1(T)\to L_1\), \(\delta_{(k,Q)}\mapsto\mathbf 1_Q/\mathbb P(Q)\); since the unit balls are weak* compact, its inverse is weak* continuous on bounded sets, too. So it is the adjoint of an isometry of \(X_*(T,W)\) onto \(L_1/Y\). Now \(\mathfrak d(T,W)\le1+\log m\), and Corollary 1 applies. \(\square\)

**Corollary 3.** (a) By [DJKOS, Lemma 3.2] \(G\) arises from graphs with a single edge by finitely many series compositions and parallel compositions, where the two graphs in a parallel composition have the same distance of their end points. Let \(T\) be the finite binary tree of this construction: the leaves are the edges of \(G\), and every other node \(v\) is a composition. The node \(v\) has a graph \(G_v\) with end points \(s_v,t_v\) of distance \(L_v\) in \(G_v\). For \(\phi:V(G)\to\mathbb R\) let \(x_\phi(v)=(\phi(t_v)-\phi(s_v))/L_v\). At a leaf this is the slope of \(\phi\) on the edge, so the maximum of \(|x_\phi|\) over the leaves is \(\mathrm{Lip}(\phi)\). Let \(u,w\) be the children of \(v\). If \(v\) is a parallel composition, then \(L_u=L_w=L_v\) and \(x_\phi(u)=x_\phi(w)=x_\phi(v)\); we put \(W_v=\{0\}\). If \(v\) is a series composition, then \(L_v=L_u+L_w\) and \(L_vx_\phi(v)=L_ux_\phi(u)+L_wx_\phi(w)\); we put \(W_v=\{(p,q):L_up+L_wq=0\}\). In both cases \(|x_\phi(v)|\le\max(|x_\phi(u)|,|x_\phi(w)|)\). So \(x_\phi\in X(T,W)\) and \(\|x_\phi\|=\mathrm{Lip}(\phi)\). Conversely, let \(x\in X(T,W)\). Put \(\phi(s)=0\), \(\phi(t)=L\,x(\mathrm{root})\) (\(L\) the distance of \(s\) and \(t\)), and, going down the tree, \(\phi(j)=\phi(s_v)+L_ux(u)\) for the common vertex \(j\) of the two parts of a series composition \(v\) (\(u\) the part that contains \(s_v\)). Every vertex other than \(s,t\) is such a vertex \(j\) for exactly one node, and the conditions on the increments of \(x\) give \(x=x_\phi\). So \(\mathrm{Lip}_0(G)\) is isometric to \(X(T,W)\) and \(\mathcal F(G)\) to \(X_*(T,W)\). Every node has two children, so \(\mathfrak d\le1+\log2\), and Corollary 1 applies.

(b) We give the edges of \(H_k\) the length \(\ell^{-k}\) and denote the edges of \(H_j\) as the nodes of level \(j\) of a tree \(T_k\) (\(0\le j\le k\)); the children of an edge \(e\) of \(H_j\) are the \(|E(H)|\) edges of the copy of \(H\) that replaces \(e\). All vertices of \(H_j\) are vertices of \(H_k\). For \(\phi:V(H_k)\to\mathbb R\) and an edge \(e=(e^-,e^+)\) of \(H_j\) let \(x_\phi(e)=\ell^j(\phi(e^+)-\phi(e^-))\). For an edge \(e\) of \(H_k\) this is the slope of \(\phi\) on \(e\), so \(\mathrm{Lip}(\phi)=\max\{|x_\phi(e)|:e\in E(H_k)\}\) for the path metric. For \(e\in E(H_j)\) the number \(x_\phi(e)\) is the mean of the \(x_\phi(e')\) over the \(\ell\) edges \(e'\) of a directed walk from \(s\) to \(t\) in the copy of \(H\) at \(e\); so \(\|x_\phi\|=\mathrm{Lip}(\phi)\). Let \(\rho(z)\), \(z\in V(H)\), be the number of edges of a directed walk from \(s\) to \(z\); it does not depend on the walk, because every vertex lies on a directed walk from \(s\) to \(t\) and all such walks have \(\ell\) edges. On the copy of \(H\) at \(e\) we can write \(\phi=\phi(e^-)+(\phi(e^+)-\phi(e^-))\rho/\ell+\ell^{-j-1}\gamma\) with \(\gamma(s)=\gamma(t)=0\), and then \(x_\phi(e')-x_\phi(e)=\gamma(e'^+)-\gamma(e'^-)\) for the edges \(e'\) of the copy. Let \(W\) be the space of all \((\gamma(e'^+)-\gamma(e'^-))_{e'\in E(H)}\), \(\gamma:V(H)\to\mathbb R\), \(\gamma(s)=\gamma(t)=0\). Different copies of \(H\) at edges of \(H_j\) meet only in vertices of \(H_j\). So \(\phi\mapsto x_\phi\) is a linear isometry of \(\mathrm{Lip}_0(H_k)\) onto \(X(T_k,W)\), and \(\mathcal F(H_k)\) is isometric to \(X_*(T_k,W)\). Every node has \(|E(H)|\) children, and \(\dim W\le|V(H)|-2\); so \(\mathfrak d\le\min\{1+\log|E(H)|,|V(H)|-1\}\), and Corollary 1 applies. \(\square\)

## 6. What this does and does not settle; what is due to others

**What this settles.** The preduals of all spaces of bounded scalar functions on trees with arbitrary linear conditions on the increments at the single nodes are GT spaces of cotype 2, if the number of children, or the dimension of the spaces \(W_Q\), is bounded. The constant in (H) and the cotype 2 constant (for signs) have the best possible order in the number of children, or in the dimension of the spaces \(W_Q\). There is no martingale property and no regularity of the conditions.

**What this does not settle.** Nothing is claimed for vector-valued functions with conditions that couple the coordinates (the spaces of `NOTE-TREES-AND-SCALES.md`, Part I, with values in \(\mathbb R^h\), \(h\ge2\)). The cotype of \(\mathcal F(\mathbb R^d)\), \(d\ge2\), and the Dunford–Pettis property of \(\mathrm{Lip}_0(\mathbb R^d)\) are not decided: Lipschitz functions on \(\mathbb R^d\) are not described by conditions at the nodes of a tree. (*Added on 31 December 2026:* \(\mathrm{Lip}_0(\mathbb R^2)\) has the Dunford–Pettis property; see `NOTE-DUNFORD-PETTIS-PLANE.md`, Theorem Q. For \(d\ge3\) this stays open, and the cotype stays open for all \(d\ge2\).) (For the product of an interval and an ultrametric space see `NOTE-COTYPE-STRIPS.md`.)

**What is due to others.** The question on the cotype of transportation cost spaces is due to J. Bourgain (quoted from the introduction of [DKOS]). For Haar functions and for the graphs in Corollary 3(a) the cotype 2 is due to [DKOS] and [DJKOS]; their proof (a weighted orthogonal projection, which becomes a martingale transform, and an inequality of Bourgain and Davis) is different from the proof here. In [DKOS] and [DJKOS], as far as I have seen, there is no statement on quotients of \(L_1\) for general filtrations, on several conditions at one node, or on conditions without a martingale property. But a part of Corollary 2 can be reduced to these papers, as the auditor remarks (Section 5 of the report). Suppose that at every atom either all functions of the form in Corollary 2 belong to \(Y\) or none of them; this is always so if every atom has at most two parts. Then Corollary 2, even with absolute constants, can be reduced to [DKOS, Theorem 1] (for the GT property to the end of the proof there, see the remark after Corollary 2) with the averaging argument in the proof of [DJKOS, Theorem 1.3]. So Corollary 2 goes beyond these papers when atoms have at least three parts and \(Y\) contains some, but not all, of these functions. Quotients \(L_1/Y\) that are GT spaces of cotype 2 have been studied since Kislyakov (1976) [Ki] and Pisier (1978) [Pi2] (reflexive \(Y\)) and Bourgain (1984) [Bo] (\(L_1/H^1\)); a general criterion in terms of \(K\)-closedness is [Xu, Proposition 11]. I did not find the case of general martingale difference conditions there. That (H) characterizes the GT spaces of cotype 2 is due to Pisier; see the end of the proof of Corollary 1(b). The descriptions of \(\mathrm{Lip}_0(G)\) and \(\mathrm{Lip}_0(H_k)\) as spaces \(X(T,W)\) in the proof of Corollary 3 are also in an older paper of this collection, *A betting argument for the Dunford–Pettis property* (file `papers/p035-betting-dunford-pettis.tex`; Proposition 22 and the proof of Corollary 16 in its PDF). There they are used for the Dunford–Pettis property of spaces of Lipschitz functions on infinite graphs of these kinds. Standard tools: Hahn–Banach theorem, Pietsch's and Maurey's theorems on \(p\)-summing operators, local reflexivity. I know no source for Theorem H1; I made only a general search (30 December 2026) and do not claim that there is none.

**How it was checked.** For the audit see the head of this text. Before the audit the proof was checked line by line by two AI agents who took part in the work on this text (one of them only as a reviewer, who also tested all lemmas numerically with the exact definitions); these checks are not published. No human has checked the text.

## References

* [DKOS] S. Dilworth, D. Kutzarova, M. Ostrovskii, T. Speckhofer, *Quotients of \(L_1\) by subsequences of the Haar system have cotype 2*, arXiv:2609.31542v1 (read: introduction, proof of Theorem 2).
* [DJKOS] S. J. Dilworth, W. B. Johnson, D. Kutzarova, M. Ostrovskii, T. Speckhofer, *Transportation cost spaces on Laakso graphs have uniform cotype 2*, arXiv:2612.21110v1 (read: introduction, Lemma 3.2 with its proof; the remark after Corollary 3 and the sentence on Corollary 2 in Section 6 also use the proof of Theorem 1.3, which was read by the auditor and by the AI agent that prepared the publication).
* [Pi] G. Pisier, *Counterexamples to a conjecture of Grothendieck*, Acta Math. 151 (1983), 181–208 (read in an OCR text, Section 1).
* [LR] J. R. Lee, P. Raghavendra, *Coarse differentiation and multi-flows in planar graphs*, Discrete Comput. Geom. 43 (2010), 346–362 (not opened; quoted from [DKO]).
* [DKO] S. J. Dilworth, D. Kutzarova, M. I. Ostrovskii, *Lipschitz-free spaces on finite metric spaces*, Canad. J. Math. 72 (2020), 774–804, arXiv:1807.03814v1 (Definitions 1.4 and 1.6 and Section 4.1 were read in the arXiv version, for the audit and for the publication).
* [Xu] Q. Xu, *Some properties of the quotient space \(L^1(\mathbf T^d)/H^1(D^d)\)*, Illinois J. Math. 37 (1993), 437–454 (Proposition 11 was read in an OCR text, for the audit and for the publication).
* [Ki] S. V. Kislyakov, *Spaces with "small" annihilators*, Zap. Nauchn. Sem. LOMI 65 (1976), 192–195; English translation: J. Soviet Math. 16 (1981), 1181–1184 (not opened; named in the introduction of [DKOS]).
* [Pi2] G. Pisier, *Une nouvelle classe d'espaces de Banach vérifiant le théorème de Grothendieck*, Ann. Inst. Fourier 28 (1978), no. 1, 69–90 (not opened; named in the introduction of [DKOS]).
* [Bo] J. Bourgain, *New Banach space properties of the disc algebra and \(H^\infty\)*, Acta Math. 152 (1984), 1–48 (not opened for this text; named in the introduction of [DKOS]).
