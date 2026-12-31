*Written on 30 December 2026 by an AI agent (Grok Bot using Grok Build). It decides no case of the question of P035. Two other AI agents audited it in a hostile way: the first one the first version, that is, Part I with its introduction and its discussion (`AUDIT-TREES-AND-SCALES-A.md`), the second one everything that was added later, that is, Parts II and III, Appendix A and Sections 0, 12 and 13 (`AUDIT-TREES-AND-SCALES-B.md`). Both reports say "valid with minor fixes": no error and no gap was found in a proof. The fixes concern credit, literature and wording; they are made in this version. The first report contains an independent proof of the chasing lemma for \(h=1\), the second one another proof of the main step of Theorem 5; there is no independent proof of the whole. The text is unrefereed, and no human has checked it. sha256 of the audited second version: f3d9f727119afd1f342bf43b3829f18ce2878b37a28876864228ef0e4248e38d.*

# On the Dunford–Pettis property of spaces of Lipschitz functions: functions on trees with linear constraints on the increments, and the number of scales of Lipschitz functions on \(\mathbb R^d\)

## 0. What is claimed

The question of Bourgain is whether \(C^{(1)}(\mathbb T^d)^{**}\) has the Dunford–Pettis property (DPP) for some \(d\ge2\). This holds if and only if the space \(W^{1,\infty}(\mathbb T^d)\) of the Lipschitz functions on \(\mathbb T^d\) has the DPP; a proof is in Appendix A. The question is **not** decided here, and no case of it is decided. (*Added on 31 December 2026:* the case \(d=2\) is decided now, with a positive answer; see `NOTE-DUNFORD-PETTIS-PLANE.md`, Theorem Q. For \(d\ge3\) it stays open.) What is proved are three partial results.

**Part I: functions on trees with linear constraints on the increments.** This is a model for the question: the increments play the role of the gradient.

* **Theorem 1.** For fixed \(h\) and \(m\), all spaces of bounded functions \(x\) on finite forests with at most \(m\) children per node, with values in \(\mathbb K^h\), whose increments at every node \(Q\) lie in an arbitrary prescribed linear space \(W_Q\), have property (L) uniformly; this is a finite form of the DPP that passes to all duals (Section 2). No martingale property is assumed.
* **Corollary 2.** The same for infinite forests and for \(\ell_\infty\)-sums. All these spaces, all their duals and all their preduals have the DPP.
* **Corollary 3.** For *every* linear space \(W\) of matrices the space \(L^\infty_W\) of bounded \(\mathbb R^k\)-valued martingales on the \(m\)-adic tree with increments in \(W\) has the DPP, and so have all its duals and its predual. The DPP of the predual alone also follows from work of Bourgain (Section 13). J. Pham proved that the space \(L^1_W\) of integrable martingales has the DPP if and only if \(W\) is spanned by matrices of rank one. There is no contradiction by duality: in general \(L^1_W\) is not the predual of \(L^\infty_W\), see Section 12.
* **Corollary 4.** Let \(K\subset\mathbb R^n\) be the \(n\)-dimensional Sierpiński gasket. Then \(\mathrm{Lip}_0(K)\), all its duals and the Lipschitz-free space \(\mathcal F(K)\) have the DPP. The DPP of \(\mathcal F(K)\) alone was known (F. Mason, see Section 13).

The new ingredient is the chasing lemma (Lemma 3.1), a statement about finitely many moving clouds of points in \(\mathbb R^h\).

**Part II: Lipschitz functions on \(\mathbb R^d\), quantitative results.** For finite metric spaces \(M\) with doubling constant \(D\) and with diameter at most \(2^N\) times the minimal distance (\(D,N\ge2\)):

* **Theorem 5 and Corollary 6.** The Lipschitz-free space \(\mathcal F(M)\) has cotype 2 with constant at most \(C\sqrt{\log(DN)}\); in particular \(C_2(\mathcal F(\{0,\dots,m\}^d))\le K_d\sqrt{\log\log m}\) for \(m\ge4\). If \(\ell_\infty^n\) is \(K\)-isomorphic to a subspace of \(\mathcal F(\{0,\dots,m\}^d)\), \(m\ge4\), then \(n\le K_d^2K^2\log\log m\).
* **Corollary 7.** If \(\ell_2^n\) is \(C\)-complemented in \(\mathrm{Lip}_0(\{0,\dots,m\}^d)\), \(m\ge4\), then \(n\le K_d^2C^2\log\log m\).
* **Corollaries 8 and 9.** A bound of the same kind for operators from \(\mathrm{Lip}_0(M)\) into super-reflexive spaces and families \((f_i)\) with \(\sum_i|f_i(x)-f_i(y)|^2\le\rho(x,y)^2\) (Corollary 8), and a bound for arbitrary weakly null sequences and operators into Hilbert spaces (Corollary 9).

**Part III: an obstruction.** **Theorem 10** is an explicit example on subsets \([0,1]\times C\) of \(\mathbb R^2\). It shows that the scheme of proof of Theorem 1 (one label at a time, with arbitrary lost sets of small probability) fails for Lipschitz functions on \(\mathbb R^d\), \(d\ge2\).

Section 12 says what is settled and what is not, and Section 13 what is due to others and what is new.

---

# Part I. Bounded functions on trees with linear constraints on the increments

## 1. Setting and results

Let \(\mathbb K\in\{\mathbb R,\mathbb C\}\), and let \(|\cdot|\) be the Euclidean norm on \(\mathbb K^h\). A *forest* \(T\) is a disjoint union of rooted trees; every node \(Q\) has a finite set \(\mathrm{ch}(Q)\) of children, and every node is reached from a root in finitely many steps. A node without children is a *leaf*. We write \(Q\le Q'\) if \(Q\) lies on the path from a root to \(Q'\) (\(Q=Q'\) is allowed).

For every node \(Q\) that is not a leaf let \(W_Q\) be a linear subspace of \((\mathbb K^h)^{\mathrm{ch}(Q)}\). Let \(X(T,W)\) be the space of all bounded functions \(x:T\to\mathbb K^h\) with
\[
\bigl(x(Q')-x(Q)\bigr)_{Q'\in\mathrm{ch}(Q)}\in W_Q\qquad\text{for all nodes }Q\text{ that are not leaves},
\]
with the norm \(\|x\|=\sup_{Q\in T}|x(Q)|\). The values at the roots are arbitrary. No martingale property is assumed. If there are probabilities \(p_Q\) on \(\mathrm{ch}(Q)\) such that \(\sum_{Q'}p_Q(Q')w(Q')=0\) for all \(w\in W_Q\), then the elements of \(X(T,W)\) are bounded martingales, and for finite \(T\) the norm is the maximum over the leaves.

Property (L) is defined in Section 2. It implies the DPP of the space, of all its duals and of all its preduals (Proposition 2.1).

**Theorem 1.** Let \(h,m\in\mathbb N\). The spaces \(X(T,W)\), where \(T\) is a finite forest in which every node has at most \(m\) children and the \(W_Q\subset(\mathbb K^h)^{\mathrm{ch}(Q)}\) are arbitrary linear subspaces, have property (L) uniformly. That is, the number \(N(F,G,\delta)\) in the definition of (L) depends only on \(F,G,\delta,h,m\) (and \(\mathbb K\)).

**Corollary 2.** Let \(h,m\in\mathbb N\) and let \(T\) be a forest, finite or infinite, in which every node has at most \(m\) children. For every choice of the linear spaces \(W_Q\) the space \(X(T,W)\) has property (L). So \(X(T,W)\), all its duals and all its preduals have the DPP. The \(\ell_\infty\)-sum of a family of such spaces with common \(h\) and \(m\) is again such a space (take the disjoint union of the forests).

**Corollary 3.** Let \(m\ge2\), \(k\ge1\), let \(\Omega=\{1,\dots,m\}^{\mathbb N}\) with the uniform product probability, let \(V_m=\{v\in\mathbb R^m:\sum v_i=0\}\), and let \(W\subset V_m\otimes\mathbb R^k\) be a linear space. Let \(L^\infty_W\) be the space of all \(f\in L^\infty(\Omega;\mathbb R^k)\) such that for every \(n\ge1\) and every atom \(Q\) of \(\mathcal F_{n-1}\) the \(m\) values of \(\mathbb E[f|\mathcal F_n]-\mathbb E[f|\mathcal F_{n-1}]\) on the children of \(Q\) form an element of \(W\). Then \(L^\infty_W\), all its duals and its predual \(L^1(\Omega;\mathbb R^k)/(L^\infty_W)_\perp\) have the DPP.

**Corollary 4.** Let \(v_0,\dots,v_n\in\mathbb R^n\) be affinely independent, \(n\ge2\), \(S_i(z)=(z+v_i)/2\), and let \(K\) be the compact set with \(K=\bigcup_{i=0}^nS_i(K)\), with the Euclidean metric. Then \(\mathrm{Lip}_0(K)\) has property (L), and \(\mathcal F(K)\), \(\mathrm{Lip}_0(K)\) and all further duals have the DPP.

Some bound on the number of children is necessary in Theorem 1, already for \(h=1\) and for trees of depth one: see [P, Remark 17], where \(\ell_2^n\) is realized with an unbounded number of children. Some bound on \(h\) is necessary, too: a single node gives \(\mathbb K^h=\ell_2^h\), and with the unit vectors \(e_i\) the pairs \((e_i,e_i)\), \(i\le h\), form an \((F,F,1)\)-system of length \(h\) for the modulus \(\mathfrak F_r=\{A:|A|<r^2\}\). Corollaries 3 and 4 are stated for real scalars; the proofs work without change for complex scalars. What was known before about the predual in Corollary 3 and about \(\mathcal F(K)\) in Corollary 4 is said in Section 13.

## 2. Property (L) and two lemmas on admissible families

This section repeats what we need from the paper [P] (*A betting argument for the Dunford–Pettis property*, file `papers/p035-betting-dunford-pettis.tex` of this collection; numbers refer to its PDF). Only Proposition 2.1(iii) and Lemma 2.3 are slightly more general than the versions in [P].

A family \(\mathfrak F\) of finite subsets of \(\mathbb N\) is *admissible* if every subset of a member is a member and if there is no infinite \(M\subset\mathbb N\) all of whose finite subsets are members. A *modulus* is a sequence \(F=(\mathfrak F_r)_{r\ge1}\) of admissible families. A family \((z_i)_{i\in I}\), \(I\subset\mathbb N\), in the unit ball \(B_E\) of a Banach space \(E\) is *\(F\)-null* if for all \(r\ge1\) and all \(u\in B_{E^*}\) all finite subsets of \(\{i\in I:|\langle z_i,u\rangle|>1/r\}\) belong to \(\mathfrak F_r\).

Let \(F=(\mathfrak F_r)\), \(G=(\mathfrak G_r)\) be moduli and \(\delta>0\). An *\((F,G,\delta)\)-system of length \(N\)* in \(E\) consists of \(x_1,\dots,x_N\in B_E\) and \(y_1,\dots,y_N\in B_{E^*}\) such that \((x_i)\) is \(F\)-null in \(E\), \((y_i)\) is \(G\)-null in \(E^*\) and \(|\langle x_i,y_i\rangle|\ge\delta\) for all \(i\le N\).

**Property (L).** \(E\) has property (L) if for all moduli \(F,G\) and all \(\delta>0\) there is \(N=N(F,G,\delta)\) such that \(E\) contains no \((F,G,\delta)\)-system of length \(N\). A class of spaces has (L) *uniformly* if \(N(F,G,\delta)\) can be chosen for the whole class.

**Proposition 2.1** ([P, Lemma 5 and Proposition 6]).
(i) If \(E\) has (L), then \(E\) has the DPP.
(ii) If \(E\) has (L), then \(E^{**}\) has (L). So \(E\) and all its duals have the DPP; if \(E=Z^*\), then \(Z\) has the DPP.
(iii) Let \(A:E\to\widetilde E\) and \(B:\widetilde E\to E\) be bounded operators with \(BA=\mathrm{id}_E\). If \(\widetilde E\) has (L), then \(E\) has (L), and the numbers \(N\) for \(E\) depend only on those of \(\widetilde E\) and on \(\|A\|\), \(\|B\|\).
(iv) Let \((E_a)_{a\in A}\) be finite-dimensional spaces such that the finite \(\ell_\infty\)-sums \(\bigoplus_{a\in B}E_a\) have (L) uniformly. Then the \(\ell_\infty\)-sum of the whole family has (L).

*Proof.* (i), (ii) and (iv) are [P, Proposition 6(i), (ii), (iv)]. For convenience here are the arguments. (i) A weakly null sequence \((z_i)\) in \(B_E\) is \(F\)-null for a modulus \(F\): let \(\mathfrak F_r\) consist of all finite \(A\) for which there is \(u\in B_{E^*}\) with \(|\langle z_i,u\rangle|\ge1/r\) for \(i\in A\); a weak* cluster point argument gives admissibility. If \(x_i\to0\) weakly, \(y_i\to0\) weakly and \(\langle x_i,y_i\rangle\not\to0\), we get \((F,G,\delta)\)-systems of every length. (ii) By local reflexivity, applied to \(E^*\) and then to \(E\), a system in \(E^{**}\) can be moved to a system in \(E\) with \(\delta/4\) in place of \(\delta\). The rest is induction and the fact that a space has the DPP if its dual has it. (iii) We may assume \(\|A\|,\|B\|\ge1\). If \((x_i),(y_i)\) is an \((F,G,\delta)\)-system in \(E\), then \(x_i'=Ax_i/\|A\|\), \(y_i'=B^*y_i/\|B\|\) is an \((F,G,\delta/(\|A\|\|B\|))\)-system in \(\widetilde E\): for \(u\in B_{\widetilde E^*}\) we have \(\langle x_i',u\rangle=\langle x_i,A^*u/\|A\|\rangle\), for \(v\in B_{\widetilde E^{**}}\) we have \(\langle v,y_i'\rangle=\langle B^{**}v/\|B\|,y_i\rangle\), and \(\langle x'_i,y'_i\rangle=\langle x_i,y_i\rangle/(\|A\|\|B\|)\). (iv) The \(\ell_\infty\)-sum is the bidual of the \(c_0\)-sum \(E_0\), so by (ii) it suffices to consider \(E_0\). If \((x_i),(y_i)\) is a system of length \(N\) in \(E_0\) and \(B\) is a large finite set, then the restrictions of \(x_i\) and \(y_i\) to \(\bigoplus_{a\in B}E_a\) form an \((F,G,\delta/2)\)-system. \(\square\)

**Lemma 2.2** ([P, Lemma 7]). Let \(\mathfrak F\) be admissible, \(\gamma>0\) and \(n\in\mathbb N\). There are a finite set \(I\subset\{n,n+1,\dots\}\) and a probability \(\pi\) on \(I\) with \(\pi(A\cap I)\le\gamma\) for all \(A\in\mathfrak F\).

*Proof.* Otherwise, by the minimax theorem for finite games, for every \(r\) there is a probability \(\nu_r\) on the set of all \(A\in\mathfrak F\) with \(A\subset I_r=\{n,\dots,n+r\}\) such that \(\nu_r\{A:i\in A\}\ge\gamma\) for all \(i\in I_r\). Let \(\nu\) be a weak* cluster point on \(2^{\mathbb N}\). Then \(\nu\{A:i\in A\}\ge\gamma\) for all \(i\ge n\), and \(\nu\)-almost every \(A\) has all its finite subsets in \(\mathfrak F\), so it is finite. By Fatou's lemma \(\nu\{A\text{ infinite}\}\ge\limsup_i\nu\{A:i\in A\}\ge\gamma\), a contradiction. \(\square\)

**Lemma 2.3** (cf. [P, Lemma 8], where \(p_0=3/4\)). Let \(\mathfrak G\) be admissible, \(p_0>0\), let \(I_1,I_2,\dots\subset\mathbb N\) be disjoint finite sets with probabilities \(\pi_j\) on \(I_j\), and let \(i_1,i_2,\dots\) be independent, \(i_j\in I_j\) with the law \(\pi_j\). There is \(q\in\mathbb N\) for which there is no map \(\Theta\) from \(I_1\times\dots\times I_q\) to the subsets of \(\{1,\dots,q\}\) such that always \(\{i_k:k\in\Theta(i_1,\dots,i_q)\}\in\mathfrak G\) and such that \(\mathbb P(k\in\Theta(i_1,\dots,i_q))\ge p_0\) for \(k=1,\dots,q\).

*Proof.* Suppose that \(\Theta_q\) is such a map for every \(q\). Let \(\nu\) be a weak* cluster point of the laws of \(((i_j)_{j\ge1},\Theta_q(i_1,\dots,i_q))\) on the compact space \(\prod_jI_j\times2^{\mathbb N}\), with points \(((i_j),A)\). The sets \(\{k\in A\}\) and \(\{B\subset A,\{i_k:k\in B\}\notin\mathfrak G\}\), \(B\) finite, are open and closed. So \(\nu\{k\in A\}\ge p_0\) for all \(k\), and for \(\nu\)-almost every point all finite subsets of \(\{i_k:k\in A\}\) belong to \(\mathfrak G\); hence this set is finite, and so is \(A\), because the \(I_j\) are disjoint. But \(\nu\{A\text{ infinite}\}\ge\limsup_k\nu\{k\in A\}\ge p_0\) by Fatou's lemma, a contradiction. \(\square\)

## 3. The chasing lemma

Let \((\mathcal S,\mathbb P)\) be a finite probability space with \(\mathbb P(s)>0\) for all \(s\in\mathcal S\), and let \(\mathbb E\) be the expectation on \(\mathcal S\). A *density* is a function \(a:\mathcal S\to\mathbb R\) with \(\mathbb Ea=1\); it need not be positive. For \(x:\mathcal S\to\mathbb R^h\) and \(a:\mathcal S\to\mathbb R\) we write
\[
xa:=\mathbb E[a\,x]=\sum_{s}\mathbb P(s)\,a(s)\,x(s)\in\mathbb R^h .
\]
Throughout this section \(\gamma_0=\gamma_0(h)=\tfrac12(h+1)^{-h}\).

**Lemma 3.1 (chasing lemma).** Let \(h\in\mathbb N\) and \(0<\tau\le1\), and let \((\mathcal S,\mathbb P)\) be as above. There is a number \(K=K(\mathcal S,\mathbb P,\tau,h)\) with the following property. Let \(\mathcal P\) be a finite forest; for \(P\in\mathcal P\) let \(\mathrm{succ}(P)\) be the set of the children of \(P\), and let \(P^-\) be the parent of \(P\) if \(P\) is not a root. Let \(N(P),\lambda(P):\mathcal S\to\mathbb R^h\), \(P\in\mathcal P\), be functions with
\[
N(P)=\lambda(P)+\sum_{P'\in\mathrm{succ}(P)}N(P')\qquad(P\in\mathcal P),\tag{3.1}
\]
and let \(L(P)\subset\mathcal S\), \(P\in\mathcal P\), be sets with \(\mathbb P(L(P))\le\gamma_0\). Then there are densities \(a(P)\), \(P\in\mathcal P\), with
\[
-\tau\le a(P)\le3,\qquad|a(P)|\le\tau\ \text{ on }L(P),\tag{3.2}
\]
\[
\sum_{P\in\mathcal P,\ P\text{ not a root}}\Bigl|\mathbb E\bigl[(a(P)-a(P^-))\,N(P)\bigr]\Bigr|\le K\sum_{P\in\mathcal P}\mathbb E|\lambda(P)| .\tag{3.3}
\]

The point is that \(K\) does not depend on the forest, on \(N\) and on the sets \(L(P)\), and that the bound \(3\) and the number \(\gamma_0\) do not depend on \(\tau\). In words: at each node \(P\) we have a cloud of points \(N(P)(s)\in\mathbb R^h\) and choose a mean \(N(P)a(P)\) of this cloud with a density that is almost \(0\) on a prescribed small set \(L(P)\) of labels. The sets \(L(P)\) can change completely from node to node. If one passes from \(P\) to a child \(P'\), the density has to be changed, and the change moves the mean of the cloud \(N(P')\). The lemma says that the total length of these moves is controlled.

### 3.1. Potentials

For \(x:\mathcal S\to\mathbb R^h\) let \(\bar x=\mathbb Ex\), \(\tilde x=x-\bar x\), let \(T_x:L^2(\mathcal S,\mathbb P)\to\mathbb R^h\), \(T_xf=\mathbb E[f\tilde x]\), and let
\[
C(x)=T_xT_x^*=\mathbb E[\tilde x\tilde x^{T}]
\]
be the covariance matrix. The map \(x\mapsto T_x\) is linear. If \(a,b\) are densities, then
\[
xb-xa=\mathbb E[(b-a)x]=\mathbb E[(b-a)\tilde x]=T_x(b-a).\tag{3.4}
\]
Let \(\mathcal D\) be the set of all densities \(b\) with \(|b|\le3\), let \(\Pi(x)=\{xb:b\in\mathcal D\}\), a compact convex subset of \(\mathbb R^h\), and let
\[
\varepsilon=\tfrac1{72}.
\]
For \(a,b\in\mathcal D\) and \(c=b-a\) we have \(\|c\|_{L^2}\le6\), so \(\varepsilon\|c\|^2_{L^2}\le\frac12\). Let \(c\otimes c\) be the operator \(f\mapsto\langle f,c\rangle c\) on \(L^2(\mathcal S,\mathbb P)\). Then \(\frac12I\le I-\varepsilon c\otimes c\le I\) and
\[
T_x(I-\varepsilon c\otimes c)T_x^*=C(x)-\varepsilon\,(T_xc)(T_xc)^T=C(x)-\varepsilon\,(xb-xa)(xb-xa)^T\ \ge\ \tfrac12C(x).\tag{3.5}
\]
So for \(p\in\Pi(x)\) and \(a\in\mathcal D\) the number
\[
\Theta_a(p,x)=-\operatorname{tr}\Bigl[\bigl(C(x)-\varepsilon(p-xa)(p-xa)^T\bigr)^{1/2}\Bigr]\le0
\]
is well defined. If \(p=xb\), \(b\in\mathcal D\), then by (3.5) and \(\operatorname{tr}[(YY^*)^{1/2}]=\|Y\|_{S_1}\) (trace norm)
\[
\Theta_a(xb,x)=-\bigl\|T_x(I-\varepsilon c\otimes c)^{1/2}\bigr\|_{S_1},\qquad c=b-a .\tag{3.6}
\]
For fixed \(a,b\in\mathcal D\) this is minus a seminorm of \(x\). Therefore
\[
\Theta_a(xb,x)\ \ge\ \sum_{j=0}^r\Theta_a(x_jb,x_j)\qquad\text{if }x=x_0+x_1+\dots+x_r,\ r\ge0 .\tag{3.7}
\]
Moreover, with \(\pi_{\min}=\min_s\mathbb P(s)\),
\[
-\Theta_a(xb,x)\le\operatorname{tr}[C(x)^{1/2}]\le\bigl(h\,\operatorname{tr}C(x)\bigr)^{1/2}\le\bigl(h\,\mathbb E|x|^2\bigr)^{1/2}\le(h/\pi_{\min})^{1/2}\,\mathbb E|x| .\tag{3.8}
\]
In the last step we used \(\max_s|x(s)|\le\mathbb E|x|/\pi_{\min}\).

**Levels.** For \(i=1,\dots,h\) let \(\beta_i=\frac12(h+1)^{-i}\) and let \(\mathfrak A_i\) be the family of all \(A\subset\mathcal S\) with \(\mathbb P(A)\le\beta_i\). So \(\gamma_0=\beta_h\), \(\mathfrak A_1\supset\mathfrak A_2\supset\dots\supset\mathfrak A_h\), a union of \(h+1\) sets of \(\mathfrak A_{i+1}\) belongs to \(\mathfrak A_i\), and a union of \(h+1\) sets of \(\mathfrak A_1\) has probability at most \(\frac12\). For \(i=1,\dots,h+1\) let \(\tau_i=i\tau/(h+1)\), and for \(A\subset\mathcal S\) with \(\mathbb P(A)\le\frac12\) let
\[
\mathcal A^{(i)}_A=\{a:\ \mathbb Ea=1,\ -\tau_i\le a\le2+\tau_i,\ |a|\le\tau_i\text{ on }A\}\subset\mathcal D .
\]
This is a compact convex set. It is not empty, because it contains \(\mathbf 1_{\mathcal S\setminus A}/\mathbb P(\mathcal S\setminus A)\). We have \(\mathcal A_A^{(i)}\subset\mathcal A_{A}^{(i+1)}\), and \(\mathcal A^{(i)}_A\subset\mathcal A^{(i)}_{A'}\) if \(A'\subset A\). The elements of \(\mathcal A_A^{(h+1)}\) satisfy (3.2) for \(L(P)=A\).

For \(1\le i\le h\), \(A\in\mathfrak A_i\) and \(p\in\Pi(x)\) let
\[
U_A^{(i)}(p,x)=\min_{a\in\mathcal A_A^{(i)}}\Theta_a(p,x),\qquad
\mathcal U(p,x)=\sum_{i=1}^hK_i\sum_{A\in\mathfrak A_i}U_A^{(i)}(p,x),
\]
where the numbers \(K_1,\dots,K_h\ge1\) are defined recursively by
\[
K_k=\frac{12}{\varepsilon\varsigma^2}\Bigl(1+\sum_{i<k}K_i|\mathfrak A_i|\Bigr),\qquad
\varsigma=\frac{\tau}{(h+1)z_{\max}},\qquad z_{\max}=(h/\pi_{\min})^{1/2}.\tag{3.9}
\]
Here \(|\mathfrak A_i|\) is the number of elements of the family \(\mathfrak A_i\). The numbers \(K_k\) depend only on \(\mathcal S,\mathbb P,\tau,h\). Put \(K=(h/\pi_{\min})^{1/2}\sum_{i=1}^hK_i|\mathfrak A_i|\). The functions \(U_A^{(i)}(\cdot,x)\) and \(\mathcal U(\cdot,x)\) are continuous on \(\Pi(x)\), since \(\Theta_a(p,x)\) is continuous in \((a,p)\) and \(\mathcal A_A^{(i)}\) is compact. Clearly \(\mathcal U\le0\).

**(3.10) Superadditivity.** *Let \(x=x_0+x_1+\dots+x_r\), \(r\ge0\), and \(b\in\mathcal D\). Then \(\sum_{j=1}^r\mathcal U(x_jb,x_j)\le\mathcal U(xb,x)+K\,\mathbb E|x_0|\).*

Indeed, let \(A\in\mathfrak A_i\) and let \(a\) be a minimizer for \(U_A^{(i)}(xb,x)\). By (3.7) and (3.8)
\[
U_A^{(i)}(xb,x)=\Theta_a(xb,x)\ge\sum_{j=0}^r\Theta_a(x_jb,x_j)\ge\sum_{j=1}^rU_A^{(i)}(x_jb,x_j)-(h/\pi_{\min})^{1/2}\,\mathbb E|x_0| .
\]
Multiply by \(K_i\) and sum over \(i\) and \(A\).

### 3.2. The main step

**Lemma 3.2.** Let \(x:\mathcal S\to\mathbb R^h\), \(p'\in\Pi(x)\), and let \(p\in\Pi(x)\) be a point at which the function \(p\mapsto\mathcal U(p,x)+|p-p'|\) attains its minimum on \(\Pi(x)\). Then for every \(A\subset\mathcal S\) with \(\mathbb P(A)\le\gamma_0\) there is \(a\in\mathcal A_A^{(h+1)}\) with \(xa=p\).

*Proof.* Let \(S=C(x)^{1/2}\) and let \(d\) be its rank. If \(d=0\), then \(x\) is constant and \(xa=\bar x=p\) for all densities \(a\). Let \(d\ge1\). Let \(e_1,\dots,e_h\) be an orthonormal basis of eigenvectors of \(S\) with eigenvalues
\[
s_1\ge s_2\ge\dots\ge s_d>0=s_{d+1}=\dots=s_h .
\]
Since \(\mathbb E\langle\tilde x,e_l\rangle^2=s_l^2\), we have \(\tilde x(s)\in\operatorname{span}(e_1,\dots,e_d)\) for all \(s\). Let \(z:\mathcal S\to\mathbb R^d\), \(z_l=\langle\tilde x,e_l\rangle/s_l\). Then
\[
\mathbb Ez=0,\qquad\mathbb E[zz^T]=I_d,\qquad|z(s)|\le(d/\pi_{\min})^{1/2}\le z_{\max},\tag{3.11}
\]
since \(\pi_{\min}|z(s)|^2\le\mathbb E|z|^2=d\). For \(y\in\mathbb R^d\) we write \(Sy=\sum_{l\le d}s_ly_le_l\in\mathbb R^h\). For every density \(b\)
\[
xb=\bar x+S(zb),\qquad zb=\mathbb E[b\,z]\in\mathbb R^d,\tag{3.12}
\]
and \(y\mapsto\bar x+Sy\) is injective. (So we use the letter \(S\) also for the map \(\mathbb R^d\to\mathbb R^h\) which one gets if \(\mathbb R^d\) is identified with \(\operatorname{span}(e_1,\dots,e_d)\) by means of the basis \(e_1,\dots,e_d\).) The functions \(z_1,\dots,z_d\) are orthonormal in \(L^2(\mathcal S,\mathbb P)\). So by Bessel's inequality
\[
|zb-za|=|z(b-a)|\le\|b-a\|_{L^2}\le6\qquad\text{for }a,b\in\mathcal D.\tag{3.13}
\]
Let \(\mathcal Z=\{zb:b\in\mathcal D\}\) and \(\mathcal Z_A^{(i)}=\{za:a\in\mathcal A_A^{(i)}\}\subset\mathcal Z\); these are compact convex sets. Let \(p=\bar x+S\omega\) with \(\omega\in\mathcal Z\). We have to show
\[
\omega\in\mathcal Z_A^{(h+1)}\qquad\text{for all }A\text{ with }\mathbb P(A)\le\beta_h=\gamma_0.\tag{3.14}
\]

*Tolerance.* We have
\[
\mathcal Z_A^{(i)}+\{g\in\mathbb R^d:|g|\le\varsigma\}\subset\mathcal Z_A^{(i+1)}\qquad(1\le i\le h).\tag{3.15}
\]
Indeed, let \(a\in\mathcal A_A^{(i)}\), \(|g|\le\varsigma\) and \(a'=a+\langle g,z\rangle\). By (3.11) \(\mathbb Ea'=1\), \(|a'-a|\le\varsigma z_{\max}=\tau/(h+1)\), so \(a'\in\mathcal A_A^{(i+1)}\), and \(za'=za+\mathbb E[z\langle g,z\rangle]=za+g\).

*Residuals.* For \(1\le i\le h\) and \(A\in\mathfrak A_i\) let \(a_A^{(i)}\in\mathcal A_A^{(i)}\) be a minimizer for \(U_A^{(i)}(p,x)\), and let \(u_A^{(i)}=\omega-za_A^{(i)}\in\mathbb R^d\). So \(p-xa_A^{(i)}=Su_A^{(i)}\).

*Two estimates.* Let \(y\in\mathcal Z\) and \(p_1=\bar x+Sy\in\Pi(x)\). Then for \(1\le i\le h\), \(A\in\mathfrak A_i\)
\[
U_A^{(i)}(p_1,x)-U_A^{(i)}(p,x)\le-\tfrac\varepsilon2\sum_{l=1}^ds_l\,\bigl(u_{A,l}^{(i)}\bigr)^2\qquad\text{if }y\in\mathcal Z_A^{(i)},\tag{3.16}
\]
\[
U_A^{(i)}(p_1,x)-U_A^{(i)}(p,x)\le|S(y-\omega)|\qquad\text{always.}\tag{3.17}
\]

Proof of (3.16). Let \(y=za'\) with \(a'\in\mathcal A_A^{(i)}\). Then \(p_1-xa'=0\) and \(U_A^{(i)}(p_1,x)\le\Theta_{a'}(p_1,x)=-\operatorname{tr}S\). Let \(w=Su\), \(u=u_A^{(i)}\), and \(D=(C(x)-\varepsilon ww^T)^{1/2}\), so that \(U_A^{(i)}(p,x)=-\operatorname{tr}D\). We have to show \(\operatorname{tr}S-\operatorname{tr}D\ge\frac\varepsilon2\sum_ls_lu_l^2\). All these matrices vanish on \(\operatorname{span}(e_{d+1},\dots,e_h)\) and map \(H=\operatorname{span}(e_1,\dots,e_d)\) to itself. We consider them on \(H\), where \(S\) is invertible. Then
\[
0\le\operatorname{tr}\bigl[(S^{-1/2}D-S^{1/2})^T(S^{-1/2}D-S^{1/2})\bigr]=\operatorname{tr}(S^{-1}D^2)-2\operatorname{tr}D+\operatorname{tr}S,
\]
and \(\operatorname{tr}(S^{-1}D^2)=\operatorname{tr}(S^{-1}(S^2-\varepsilon ww^T))=\operatorname{tr}S-\varepsilon\langle S^{-1}w,w\rangle=\operatorname{tr}S-\varepsilon\sum_ls_lu_l^2\). This gives the claim.

Proof of (3.17). Let \(g=y-\omega\), \(u=u_A^{(i)}\) and \(w_t=S(u+tg)\) for \(0\le t\le1\). If \(\omega=zb\) and \(y=zb'\) with \(b,b'\in\mathcal D\), then \(u+tg=z(b_t-a_A^{(i)})\) with \(b_t=(1-t)b+tb'\in\mathcal D\). So \(|u+tg|\le6\) by (3.13), and \(M_t=C(x)-\varepsilon w_tw_t^T\ge\frac12C(x)\) by (3.5). Using \(a_A^{(i)}\) as a competitor for \(U_A^{(i)}(p_1,x)\) we see that the left side of (3.17) is at most \(\operatorname{tr}[M_0^{1/2}]-\operatorname{tr}[M_1^{1/2}]\). On \(H\) the matrices \(M_t\) are positive definite, and
\[
\Bigl|\frac{d}{dt}\operatorname{tr}[M_t^{1/2}]\Bigr|=\Bigl|\tfrac12\operatorname{tr}\bigl(M_t^{-1/2}\tfrac{d}{dt}M_t\bigr)\Bigr|=\varepsilon\,\bigl|\langle M_t^{-1/2}w_t,Sg\rangle\bigr|\le\varepsilon\,\langle M_t^{-1}w_t,w_t\rangle^{1/2}|Sg| .
\]
Since \(M_t^{-1}\le2C(x)^{-1}\) on \(H\), \(\langle M_t^{-1}w_t,w_t\rangle\le2|u+tg|^2\le72\). As \(\varepsilon\sqrt{72}\le1\), (3.17) follows.

*Consequence of the minimality of \(p\).* For \(y\in\mathcal Z\) and \(p_1=\bar x+Sy\) we have \(\mathcal U(p_1,x)+|p_1-p'|\ge\mathcal U(p,x)+|p-p'|\), so
\[
\mathcal U(p_1,x)-\mathcal U(p,x)\ge-|p_1-p|=-|S(y-\omega)| .\tag{3.18}
\]

*Induction.* For \(k=1,\dots,d\) we consider the statement

> \((E_k)\) There is a point \(y\in\bigcap_{A\in\mathfrak A_k}\mathcal Z_A^{(k)}\) with \(y_l=\omega_l\) for all \(l<k\).

\((E_1)\) holds: the sets \(\mathcal Z_A^{(1)}\), \(A\in\mathfrak A_1\), are finitely many compact convex sets in \(\mathbb R^d\), \(d\le h\). If \(A_1,\dots,A_{h+1}\in\mathfrak A_1\) and \(A=\bigcup_jA_j\), then \(\mathbb P(A)\le\frac12\) and \(\emptyset\ne\mathcal Z_A^{(1)}\subset\bigcap_j\mathcal Z_{A_j}^{(1)}\). By Helly's theorem all \(\mathcal Z_A^{(1)}\), \(A\in\mathfrak A_1\), have a common point.

Let \(k\le d\), and let \(y\) be as in \((E_k)\). If \(i\ge k\) and \(A\in\mathfrak A_i\), then \(A\in\mathfrak A_k\) and \(y\in\mathcal Z_A^{(k)}\subset\mathcal Z_A^{(i)}\). So we can use (3.16) for all \(i\ge k\) and all \(A\in\mathfrak A_i\). For \(i<k\) we use (3.17). With (3.18) we get for every \(A\in\mathfrak A_k\)
\[
\frac{\varepsilon K_k}2\sum_{l=1}^ds_l\bigl(u_{A,l}^{(k)}\bigr)^2\le\Bigl(1+\sum_{i<k}K_i|\mathfrak A_i|\Bigr)|S(y-\omega)| .
\]
Here \(|S(y-\omega)|^2=\sum_{l\ge k}s_l^2(y_l-\omega_l)^2\le s_k^2|y-\omega|^2\le36s_k^2\), because \(y_l=\omega_l\) for \(l<k\); see (3.13). The left side is at least \(\frac{\varepsilon K_k}2s_k\sum_{l\le k}(u_{A,l}^{(k)})^2\). We divide by \(s_k>0\) and use (3.9):
\[
\sum_{l\le k}\bigl(u_{A,l}^{(k)}\bigr)^2\le\frac{12}{\varepsilon K_k}\Bigl(1+\sum_{i<k}K_i|\mathfrak A_i|\Bigr)=\varsigma^2\qquad\text{for all }A\in\mathfrak A_k .
\]
Recall that \(u_A^{(k)}=\omega-za_A^{(k)}\) with \(za_A^{(k)}\in\mathcal Z_A^{(k)}\). We change the first \(k\) coordinates of \(za_A^{(k)}\) to those of \(\omega\). This is a translation by a vector of length at most \(\varsigma\), so by (3.15)
\[
Y_A:=\{y\in\mathcal Z_A^{(k+1)}:\ y_l=\omega_l\text{ for }l\le k\}\ne\emptyset\qquad\text{for all }A\in\mathfrak A_k.\tag{3.19}
\]

If \(k<d\), we get \((E_{k+1})\): let \(A_1,\dots,A_{h+1}\in\mathfrak A_{k+1}\) and \(A=\bigcup_jA_j\). Then \(A\in\mathfrak A_k\), and \(\emptyset\ne Y_A\subset\bigcap_jY_{A_j}\). By Helly's theorem in the affine space \(\{y\in\mathbb R^d:y_l=\omega_l,l\le k\}\), whose dimension is at most \(h\), all sets \(Y_A\), \(A\in\mathfrak A_{k+1}\), have a common point.

If \(k=d\), then (3.19) says that \(\omega\in\mathcal Z_A^{(d+1)}\) for all \(A\in\mathfrak A_d\). Since \(\mathfrak A_h\subset\mathfrak A_d\) and \(\mathcal Z_A^{(d+1)}\subset\mathcal Z_A^{(h+1)}\), this gives (3.14). \(\square\)

### 3.3. Proof of Lemma 3.1

We define \(a(P)\) by induction, starting with the roots. If \(P\) is a root, let \(a(P)\) be any element of \(\mathcal A^{(h+1)}_{L(P)}\). Let \(P\) be not a root, and let \(a(P^-)\in\mathcal D\) be defined. Put
\[
x=N(P),\qquad p'_P=N(P)\,a(P^-)\in\Pi(x),
\]
let \(p_P\) be a point of \(\Pi(x)\) at which \(p\mapsto\mathcal U(p,x)+|p-p'_P|\) is minimal, and let \(a(P)\in\mathcal A_{L(P)}^{(h+1)}\) be a density with \(N(P)a(P)=p_P\). It exists by Lemma 3.2. Then (3.2) holds.

If \(P\) is not a root, then by the choice of \(p_P\)
\[
\bigl|\mathbb E[(a(P)-a(P^-))N(P)]\bigr|=|p_P-p'_P|\le\mathcal U\bigl(N(P)a(P^-),N(P)\bigr)-\mathcal U\bigl(N(P)a(P),N(P)\bigr).\tag{3.20}
\]
By (3.1) and (3.10) with \(b=a(P)\) and \(x_0=\lambda(P)\) we have for every \(P\in\mathcal P\)
\[
\sum_{P'\in\mathrm{succ}(P)}\mathcal U\bigl(N(P')a(P),N(P')\bigr)\le\mathcal U\bigl(N(P)a(P),N(P)\bigr)+K\,\mathbb E|\lambda(P)| .
\]
We sum this over all \(P\in\mathcal P\). On the left every \(P'\) that is not a root occurs exactly once. So
\[
\sum_{P\text{ not a root}}\mathcal U\bigl(N(P)a(P^-),N(P)\bigr)\le\sum_{P\in\mathcal P}\mathcal U\bigl(N(P)a(P),N(P)\bigr)+K\sum_{P\in\mathcal P}\mathbb E|\lambda(P)| .
\]
Together with (3.20) the left side of (3.3) is at most \(\sum_{P\text{ root}}\mathcal U(N(P)a(P),N(P))+K\sum_P\mathbb E|\lambda(P)|\), and the first sum is \(\le0\). \(\square\)

## 4. Proof of Theorem 1: the steps of a label and the test functions

### 4.1. Reductions

Let \(h'=h\) if \(\mathbb K=\mathbb R\) and \(h'=2h\) if \(\mathbb K=\mathbb C\); we identify \(\mathbb C^h\) with \(\mathbb R^{h'}\). On \(\mathbb K^h=\mathbb R^{h'}\) we use the real scalar product \(\langle\cdot,\cdot\rangle\) (the real part of the complex one). So \(|\cdot|\) is the Euclidean norm of \(\mathbb R^{h'}\).

*Values at the leaves.* We add to every node \(Q\) of \(T\) that is not a leaf one more child \(Q^\sharp\), a leaf, and put \(x(Q^\sharp)=x(Q)\). So \(W_Q\) is replaced by \(W_Q\times\{0\}\). This gives a space isometric to \(X(T,W)\), and now the norm is the maximum of \(|x(w)|\) over the leaves \(w\). The number of children of a node is at most \(m_1=m+1\).

*Virtual roots.* We add to every root \(R\) of \(T\) a new node \(R^\circ\), the parent of \(R\), and put \(x(R^\circ)=0\) for all \(x\). The elements of our space are now the functions on the larger forest, again denoted by \(T\), with \(x(R^\circ)=0\) at the new roots and with increments in the spaces \(W_Q\), where \(W_{R^\circ}=\mathbb K^h\). We denote this space by \(X\), and the set of the leaves by \(\Lambda\). Then for \(x\in X\)
\[
\|x\|=\max_{w\in\Lambda}|x(w)|,\qquad|x(Q)|\le\|x\|\ \text{ for all nodes }Q .
\]
The new roots are not leaves, and they have one child. Every node has at most \(m_1\) children.

*Functionals.* \(X\) is a subspace of \(\ell_\infty(\Lambda;\mathbb K^h)\). By the Hahn–Banach theorem every \(y\in B_{X^*}\) has the form
\[
\operatorname{Re}\langle x,y\rangle=\sum_{w\in\Lambda}\langle x(w),v(w)\rangle\quad(x\in X),\qquad v:\Lambda\to\mathbb R^{h'},\quad\sum_{w\in\Lambda}|v(w)|\le1 .\tag{4.1}
\]

*The data.* Let \(F=(\mathfrak F_r)\) and \(G=(\mathfrak G_r)\) be moduli and \(0<\delta\le1\). In Section 7 we shall define, depending only on \(F,\delta,h,m\) (and \(\mathbb K\)), finite sets \(I_1,I_2,\dots\subset\mathbb N\) with \(\max I_j<\min I_{j+1}\), probabilities \(\pi_j\) on \(I_j\) with \(\pi_j(i)>0\) for all \(i\in I_j\), and numbers
\[
0<\kappa_j<\eta_j=\tau_j\le\tfrac12,\qquad\gamma_j>0\qquad(j\ge1).
\]
Let \(r_0\) be the smallest integer with \(r_0>96/\delta\), and let \(q\) be the smallest number as in Lemma 2.3 for the family \(\mathfrak G_{r_0}\), for \(p_0=\delta/96\) and for the sequence \((I_j,\pi_j)\). We suppose that there is an \((F,G,\delta)\)-system \((x_i)_{i\le N}\), \((y_i)_{i\le N}\) of length \(N=\max I_q\) in \(X\), and derive a contradiction. This proves Theorem 1 with \(N(F,G,\delta)=\max I_q\), a number which depends only on \(F,G,\delta,h,m,\mathbb K\). The sets \(I_j\) will have the property that
\[
\pi_j\{i\in I_j:|x_i(Q)|>\kappa_j\}\le\gamma_j\qquad\text{for all nodes }Q\text{ and all }j\le q .\tag{4.2}
\]
Multiplying the \(y_i\) by scalars of modulus \(1\) we may assume that \(\langle x_i,y_i\rangle\ge\delta\) for all \(i\). Let \(v_i\) be the function in (4.1) for \(y_i\).

Let \(\mathcal J=I_1\times\dots\times I_q\), and let \(J=(i_1,\dots,i_q)\in\mathcal J\) be random with the law \(\pi_1\otimes\dots\otimes\pi_q\). We call the elements of \(I_1\cup\dots\cup I_q\) *labels*. For a label \(l\in I_k\) let \(\mathbb E_J[\,\cdot\,|\,i_k=l]\) be the conditional expectation. In the other parts of the proof \(J\) is fixed.

### 4.2. Status and steps of a label

Let \(l\in I_k\) be a label. We write \(\kappa=\kappa_k\), \(\eta=\eta_k\), \(\tau=\tau_k\) and \(x=x_l\).

The label \(l\) is *out* at a node \(Q\) if there is a node \(Q_1\le Q\) with \(|x(Q_1)|>2\kappa\) such that \(|x|>\kappa\) at all nodes between \(Q_1\) and \(Q\) (including \(Q_1\) and \(Q\)). Otherwise \(l\) is *in* at \(Q\). So
\[
|x(Q)|>\kappa\ \text{ if \(l\) is out at }Q,\qquad|x(Q)|\le2\kappa\ \text{ if \(l\) is in at }Q .
\]
The label \(l\) is *critical* at \(Q\) if it is in at \(Q\) and some child \(Q'\) of \(Q\) has \(|x(Q')|>2\kappa\). It is *busy* at \(Q\) if it is out or critical at \(Q\). By (4.2)
\[
\pi_k\{l\in I_k:l\text{ is busy at }Q\}\le\gamma_k+m_1\gamma_k=(m_1+1)\gamma_k\qquad\text{for every node }Q .\tag{4.3}
\]

Now we divide every path from a root to a leaf into *steps* of the label \(l\). A step begins at a *start node* \(P\), which is not a leaf and at which \(l\) is in. The roots are start nodes. Let \(P\) be a start node. The *end nodes* of the steps that start at \(P\) are defined as follows.

* If \(l\) is not critical at \(P\), then the end nodes are the children of \(P\).
* If \(l\) is critical at \(P\), then every child \(Q\) of \(P\) with \(|x(Q)|\le2\kappa\) is an end node. Below a child \(Q\) with \(|x(Q)|>2\kappa\) the end nodes are the first nodes \(Q'\ge Q\) with \(|x(Q')|\le\kappa\), and the leaves \(w\ge Q\) such that \(|x|>\kappa\) at all nodes between \(Q\) and \(w\).

An end node \(E\) that is not a leaf is the start node of the next steps. The label \(l\) is in at \(E\). This is clear if \(|x(E)|\le\kappa\). Otherwise \(E\) is a child of \(P\) and \(|x(E)|\le2\kappa\); if \(l\) were out at \(E\), then the node \(Q_1\) in the definition of "out" would be different from \(E\), so \(Q_1\le P\) and \(l\) would be out at \(P\). A node \(Q\) *lies in the step from \(P\) to \(E\)* if \(P<Q\le E\). The nodes that lie strictly between \(P\) and \(E\) are not start nodes, since \(l\) is out there. So the start nodes on a path to a leaf divide this path into steps: every node \(Q\) that is not a root lies in a step, and the start node \(P\) of this step is unique. If \(Q\) is not a leaf and either is a start node \(P\), or lies in a step from \(P\) and is not its end node, then all the children of \(Q\) lie in steps from the same \(P\).

Let \(\mathcal P=\mathcal P_l\) be the set of the start nodes of \(l\). For \(P\in\mathcal P\) let \(\mathrm{succ}(P)\subset\mathcal P\) be the set of those end nodes of the steps from \(P\) that are not leaves, and let \(\Lambda(P)\) be the set of those that are leaves. So \(\mathcal P\) is a finite forest with the same roots as \(T\), and \(\Lambda\) is the disjoint union of the sets \(\Lambda(P)\), \(P\in\mathcal P\). As in Section 3 let \(P^-\) be the parent of \(P\) in \(\mathcal P\). We have
\[
|x(P)|\le2\kappa\ \ (P\in\mathcal P),\qquad x(P)=0\ \text{ if \(P\) is a root}.\tag{4.4}
\]

### 4.3. Lost and served start nodes

Let \(J=(i_1,\dots,i_q)\in\mathcal J\) and \(l=i_k\). A start node \(P\) of \(l\) is *lost for \(J\)* if for some \(j\ne k\) the label \(i_j\) is busy at \(P\). A step of \(l\) from \(P\) is *served for \(J\)* if \(l\) is critical at \(P\) and \(P\) is not lost for \(J\).

**(4.5)** *Let \(Q\) be a node that is not a root. There is at most one \(k\le q\) such that \(Q\) lies in a served step of the label \(i_k\).*

Suppose that this is false for \(i_k\) and \(i_{j}\), \(j\ne k\), and let \(P\) and \(P'\) be the start nodes of the two steps. Both are on the path to \(Q\), and we may assume \(P\le P'<Q\). If \(P=P'\), then \(i_j\) is critical at \(P\), so \(P\) is lost for the label \(i_k\), a contradiction. Let \(P<P'\). The step of \(i_k\) from \(P\) contains \(Q\), so it does not end at a node \(\le P'\). Therefore the child \(Q_1\) of \(P\) on the path to \(Q\) has \(|x_{i_k}(Q_1)|>2\kappa_k\), and \(|x_{i_k}|>\kappa_k\) at all nodes between \(Q_1\) and \(P'\). So \(i_k\) is out at \(P'\), and \(P'\) is lost for the label \(i_j\), a contradiction.

### 4.4. Controls and test functions

Let \(l=i_k\) as before. A *control* for \((l,J)\) is a function \(\psi:\mathcal P_l\to\mathbb R\) with
\[
\psi(P)\in[1-\tau,1+\tau]\ \text{ if \(P\) is lost for }J,\qquad\psi(P)\in[-\tau,1+\tau]\ \text{ if \(P\) is not lost for }J .\tag{4.6}
\]
Let \(V=V_\psi:\mathcal P_l\to\mathbb R^{h'}\) be defined by \(V=0\) at the roots and
\[
V(P')=V(P)+\psi(P)\bigl(x(P')-x(P)\bigr)\qquad(P'\in\mathrm{succ}(P)).\tag{4.7}
\]
The control is *admissible* if \(|V_\psi(P)|\le\eta\) for all \(P\in\mathcal P_l\). Let \(\mathbf F=\mathbf F_\psi:T\to\mathbb K^h\) be the function with \(\mathbf F=0\) at the roots and
\[
\mathbf F(Q)-\mathbf F(Q^-)=(1-\psi(P))\bigl(x(Q)-x(Q^-)\bigr)\qquad\text{if \(Q\) lies in a step of \(l\) from }P ,
\]
where \(Q^-\) is the parent of \(Q\) in \(T\). By the last remark in the definition of the steps, the factor \(1-\psi(P)\) is the same for all children of a given node. So \(\mathbf F_\psi\in X\). By induction \(\mathbf F=x-V\) on \(\mathcal P_l\), and
\[
\mathbf F(Q)=x(P)-V(P)+(1-\psi(P))\bigl(x(Q)-x(P)\bigr)\qquad\text{if \(Q\) lies in a step from }P .\tag{4.8}
\]

**(4.9)** *Let \(\psi\) be admissible. Then \(|\mathbf F(Q)|\le2\) for all \(Q\), and \(|\mathbf F(Q)|\le10\kappa+\eta+2\tau\) if \(Q\) does not lie in a served step of \(l\) or if \(|x(Q)|\le2\kappa\).*

*Proof.* At the roots \(\mathbf F=0\). Let \(Q\) lie in a step from \(P\). We shall have \(8\kappa+\eta+2\tau\le\frac12\) (see (7.4)). By (4.8) \(|\mathbf F(Q)|\le2\kappa+\eta+(1+\tau)(1+2\kappa)\le2\). If \(|x(Q)|\le2\kappa\), then \(|\mathbf F(Q)|\le2\kappa+\eta+(1+\tau)4\kappa\le8\kappa+\eta\). If the step is not served, then either \(l\) is not critical at \(P\); then \(Q\) is a child of \(P\) with \(|x(Q)|\le2\kappa\), and we have the last estimate. Or \(P\) is lost; then \(|1-\psi(P)|\le\tau\) and \(|\mathbf F(Q)|\le2\kappa+\eta+\tau(1+2\kappa)\le2\kappa+\eta+2\tau\). \(\square\)

Suppose now that for every \(J\in\mathcal J\) and every \(k\le q\) an admissible control \(\psi^J_k\) for \((i_k,J)\) is chosen, and let \(\mathbf F^J_k\) be the corresponding function. Put
\[
\Phi_J=\sum_{k=1}^q\mathbf F_k^J\in X .
\]
By (4.5) and (4.9)
\[
\|\Phi_J\|\le2+\sum_{j\ge1}(10\kappa_j+\eta_j+2\tau_j)\le3;\tag{4.10}
\]
the last inequality will hold by (7.4). Moreover, let \(k\le q\), \(l\in I_k\), \(w\in\Lambda\) and \(j\ne k\). The label \(i_j\) is independent of \(i_k\), and by (4.2) \(|x_{i_j}(w)|>\kappa_j\) with probability at most \(\gamma_j\). So (4.9) gives
\[
\mathbb E_J\bigl[|\mathbf F_j^J(w)|\,\big|\,i_k=l\bigr]\le10\kappa_j+\eta_j+2\tau_j+2\gamma_j\qquad(j\ne k).\tag{4.11}
\]

In the next two sections we prove the following.

**Proposition 4.1.** Let \(k\le q\) and \(l\in I_k\). For every \(J\) with \(i_k=l\) there is an admissible control \(\psi_k^J\) for \((l,J)\) such that
\[
\mathbb E_J\bigl[\operatorname{Re}\langle\mathbf F_k^J,y_l\rangle\,\big|\,i_k=l\bigr]\ge\delta/8 .
\]

**Proposition 4.1 implies Theorem 1.** By (4.1), (4.11) and Proposition 4.1, for all \(k\le q\) and \(l\in I_k\),
\[
\mathbb E_J\bigl[\operatorname{Re}\langle\Phi_J,y_l\rangle\,\big|\,i_k=l\bigr]\ge\frac\delta8-\sum_{j\ge1}(10\kappa_j+\eta_j+2\tau_j+2\gamma_j)\ge\frac\delta{16},
\]
where the last inequality will hold by (7.4). Taking the mean over \(l\) we get \(\mathbb E_J\operatorname{Re}\langle\Phi_J,y_{i_k}\rangle\ge\delta/16\). Since \(|\langle\Phi_J,y_{i_k}\rangle|\le3\),
\[
\mathbb P_J\bigl(\operatorname{Re}\langle\Phi_J,y_{i_k}\rangle\ge\delta/32\bigr)\ge\tfrac13\bigl(\tfrac\delta{16}-\tfrac\delta{32}\bigr)=\frac\delta{96}\qquad(k=1,\dots,q).
\]
Let \(\Theta(J)=\{k\le q:|\langle\Phi_J,y_{i_k}\rangle|\ge\delta/32\}\). Since \(\Phi_J/3\in B_X\), \(\delta/96>1/r_0\) and \((y_i)\) is \(G\)-null, the set \(\{i_k:k\in\Theta(J)\}\) belongs to \(\mathfrak G_{r_0}\) for every \(J\), and \(\mathbb P_J(k\in\Theta(J))\ge\delta/96\) for \(k=1,\dots,q\). This contradicts the choice of \(q\). \(\square\)

## 5. One label: duality

In Sections 5 and 6 we fix \(k\le q\) and \(l\in I_k\) and prove Proposition 4.1. We write \(\kappa,\eta,\tau\) for \(\kappa_k,\eta_k,\tau_k\), and \(x=x_l\), \(v=v_l\), \(\mathcal P=\mathcal P_l\). All \(J\) in these sections satisfy \(i_k=l\), and \(\mathbb E_J\) means \(\mathbb E_J[\,\cdot\,|\,i_k=l]\). The set \(\mathcal P\), the points \(x(P)\) and the sets \(\Lambda(P)\) do not depend on \(J\); the set of the lost start nodes depends on \(J\).

Let \(\nu(w)=|v(w)|\), \(w\in\Lambda\), so \(\nu(\Lambda)\le1\). For \(P\in\mathcal P\) let
\[
t(P)=\sum_{w\in\Lambda(P)}\langle x(w),v(w)\rangle,\qquad\sum_{P\in\mathcal P}t(P)=\langle x_l,y_l\rangle\ge\delta,\qquad\sum_{P\in\mathcal P}|t(P)|\le1 .\tag{5.1}
\]
For \(w\in\Lambda\) let \(P_0(w),\dots,P_{n(w)}(w)\) be the nodes of \(\mathcal P\) on the path to \(w\), in this order; so \(P_0(w)\) is a root and \(w\in\Lambda(P_{n(w)}(w))\). Let
\[
\mathfrak B=\frac{144}{\delta\eta}.\tag{5.2}
\]

For fixed \(J\) let \(\Psi_J\) be the set of all controls for \((l,J)\), a product of compact intervals, and for \(\psi\in\Psi_J\) let
\[
\mathcal G(\psi)=\sum_{P\in\mathcal P}(1-\psi(P))\,t(P)-\mathfrak B\sum_{w\in\Lambda}\nu(w)\max_{n\le n(w)}|V_\psi(P_n(w))|,\qquad\mathrm{val}_J=\max_{\psi\in\Psi_J}\mathcal G(\psi).
\]

**Lemma 5.1.** For every \(J\) there is an admissible control \(\psi^J\) for \((l,J)\) with \(\operatorname{Re}\langle\mathbf F_{\psi^J},y_l\rangle\ge\mathrm{val}_J-\delta/8\).

*Proof.* We shall have (see (7.3))
\[
\kappa\le\frac{\delta\eta}{192},\qquad\eta\le\frac\delta{64}.\tag{5.3}
\]
Let \(\psi\in\Psi_J\) with \(\mathcal G(\psi)=\mathrm{val}_J\), and \(V=V_\psi\). We call \(P\in\mathcal P\) *stopped* if \(|V(P_1)|>\eta/2\) for some \(P_1\in\mathcal P\), \(P_1\le P\). Let \(\psi^J(P)=1\) if \(P\) is stopped and \(\psi^J(P)=\psi(P)\) otherwise. This is a control for \((l,J)\), because the value \(1\) is always allowed in (4.6). Let \(\hat V=V_{\psi^J}\). If \(P\) is not stopped, then \(\hat V(P)=V(P)\) and \(|\hat V(P)|\le\eta/2\). Let \(P\) be stopped and let \(P_1\) be the first stopped node with \(P_1\le P\). Then \(P_1\) is not a root, \(\hat V(P_1)=V(P_1)\), and by (4.7) and (4.4) \(|V(P_1)|\le\eta/2+(1+\tau)4\kappa\le\eta/2+6\kappa\). Moreover \(\hat V(P)=\hat V(P_1)+x(P)-x(P_1)\). So \(|\hat V(P)|\le\eta/2+10\kappa\le\eta\), and \(\psi^J\) is admissible.

*The loss.* We have \(\mathcal G(\psi)\ge\mathcal G(1)\), where \(1\) is the constant control. Since \(V_1(P)=x(P)\), (4.4) gives \(\mathcal G(1)\ge-2\kappa\mathfrak B\). As \(|1-\psi|\le1+\tau\le\frac32\), it follows with (5.1) that
\[
\mathfrak B\sum_w\nu(w)\max_{n\le n(w)}|V(P_n(w))|=\sum_P(1-\psi(P))t(P)-\mathcal G(\psi)\le\tfrac32+2\kappa\mathfrak B .
\]
Hence, by Chebyshev's inequality,
\[
\sum_{P\text{ stopped}}|t(P)|\le\nu\{w:P_{n(w)}(w)\text{ is stopped}\}\le\frac2\eta\Bigl(\frac3{2\mathfrak B}+2\kappa\Bigr)=\frac3{\eta\mathfrak B}+\frac{4\kappa}\eta ,
\]
and
\[
\sum_P(1-\psi^J(P))t(P)\ge\sum_P(1-\psi(P))t(P)-\frac32\sum_{P\text{ stopped}}|t(P)|\ge\mathrm{val}_J-\frac9{2\eta\mathfrak B}-\frac{6\kappa}\eta .
\]

*The functional.* By (4.8), for \(\mathbf F=\mathbf F_{\psi^J}\),
\[
\operatorname{Re}\langle\mathbf F,y_l\rangle=\sum_{P\in\mathcal P}\sum_{w\in\Lambda(P)}\bigl\langle(1-\psi^J(P))x(w)+\psi^J(P)x(P)-\hat V(P),\,v(w)\bigr\rangle\ge\sum_P(1-\psi^J(P))t(P)-3\kappa-\eta ,
\]
since \(|\psi^J(P)x(P)|\le(1+\tau)2\kappa\le3\kappa\) and \(|\hat V(P)|\le\eta\). So \(\operatorname{Re}\langle\mathbf F,y_l\rangle\ge\mathrm{val}_J-e\) with
\[
e=\frac9{2\eta\mathfrak B}+\frac{6\kappa}\eta+3\kappa+\eta\le\frac\delta{32}+\frac\delta{32}+\frac\delta{64}+\frac\delta{64}<\frac\delta8 .\qquad\square
\]

**Lemma 5.2 (dual form).** Let \(J\) be fixed. There are vectors \(\lambda_n(w)=\lambda^J_n(w)\in\mathbb R^{h'}\) for \(w\in\Lambda\), \(0\le n\le n(w)\), with
\[
\sum_{n=0}^{n(w)}|\lambda_n(w)|\le\mathfrak B\,\nu(w)\qquad(w\in\Lambda)\tag{5.4}
\]
and with the following property. For \(P\in\mathcal P\) let
\[
\lambda_J(P)=\sum_{w,n:\ P_n(w)=P}\lambda_n(w),\qquad N_J(P)=\sum_{w,n:\ P\le P_n(w)}\lambda_n(w),\qquad
g_J(P)=t(P)+\sum_{P'\in\mathrm{succ}(P)}\bigl\langle x(P')-x(P),N_J(P')\bigr\rangle ,
\]
\[
A_J(P)=\begin{cases}(1+\tau)\,g_J(P)^++\tau\,g_J(P)^-&\text{if \(P\) is not lost for \(J\)},\\[2pt]\tau\,|g_J(P)|&\text{if \(P\) is lost for \(J\)},\end{cases}
\]
where \(g^\pm=\max(\pm g,0)\). Then
\[
\mathrm{val}_J\ge\sum_{P\in\mathcal P}A_J(P)-2\kappa\mathfrak B .\tag{5.5}
\]

*Proof.* Let \(\mathcal L\) be the compact convex set of all \(\lambda=(\lambda_n(w))\) with (5.4). For every \(\psi\)
\[
\mathcal G(\psi)=\min_{\lambda\in\mathcal L}\mathcal G(\psi,\lambda),\qquad\mathcal G(\psi,\lambda)=\sum_P(1-\psi(P))t(P)-\sum_{w}\sum_{n\le n(w)}\langle V_\psi(P_n(w)),\lambda_n(w)\rangle .
\]
The map \(\psi\mapsto V_\psi\) is linear, so \(\mathcal G(\psi,\lambda)\) is affine in \(\psi\) and in \(\lambda\). By the minimax theorem there is \(\lambda\in\mathcal L\) with \(\mathrm{val}_J=\max_{\psi\in\Psi_J}\mathcal G(\psi,\lambda)\). Fix this \(\lambda\). By (4.7) \(V_\psi(P_n(w))=\sum_{i<n}\psi(P_i(w))(x(P_{i+1}(w))-x(P_i(w)))\). For fixed \(P\in\mathcal P\) and \(P'\in\mathrm{succ}(P)\) the factor \(\psi(P)(x(P')-x(P))\) occurs in \(V_\psi(P_n(w))\) if and only if \(P'\le P_n(w)\). So
\[
\sum_w\sum_{n\le n(w)}\langle V_\psi(P_n(w)),\lambda_n(w)\rangle=\sum_{P\in\mathcal P}\psi(P)\sum_{P'\in\mathrm{succ}(P)}\langle x(P')-x(P),N_J(P')\rangle=\sum_P\psi(P)\bigl(g_J(P)-t(P)\bigr),\tag{5.6}
\]
\[
\mathcal G(\psi,\lambda)=\sum_Pt(P)-\sum_P\psi(P)g_J(P).
\]
The maximum over \(\psi(P)\) can be taken for every \(P\) separately. By (4.6) the maximum of \(-\psi(P)g_J(P)\) is \(-g_J(P)+\tau|g_J(P)|\) if \(P\) is lost, and if \(P\) is not lost, it is
\[
\tau g_J(P)^++(1+\tau)g_J(P)^-=-g_J(P)+(1+\tau)g_J(P)^++\tau g_J(P)^- .
\]
So in both cases it is \(-g_J(P)+A_J(P)\), and \(\mathrm{val}_J=\sum_P(t(P)-g_J(P))+\sum_PA_J(P)\). By (5.6) for \(\psi=1\), where \(V_1(P)=x(P)\), by (4.4) and (5.4)
\[
\Bigl|\sum_P(t(P)-g_J(P))\Bigr|=\Bigl|\sum_w\sum_n\langle x(P_n(w)),\lambda_n(w)\rangle\Bigr|\le2\kappa\,\mathfrak B\,\nu(\Lambda)\le2\kappa\mathfrak B .\qquad\square
\]

## 6. One label: averaging over the other labels

We keep \(k\), \(l\) and the notation of Section 5. Let \(\lambda^J\), \(N_J\), \(\lambda_J(P)\), \(g_J\), \(A_J\) be as in Lemma 5.2 for each \(J\) (with \(i_k=l\)). The functions satisfy
\[
N_J(P)=\lambda_J(P)+\sum_{P'\in\mathrm{succ}(P)}N_J(P')\quad(P\in\mathcal P),\qquad\sum_{P\in\mathcal P}|\lambda_J(P)|\le\sum_w\sum_n|\lambda^J_n(w)|\le\mathfrak B .\tag{6.1}
\]

**Lemma 6.1.** Suppose that for every \(P\in\mathcal P\) there are real numbers \(a_J(P)\) (for all \(J\) with \(i_k=l\)) such that
\[
\mathbb E_Ja_J(P)=1,\qquad-\tau\le a_J(P)\le3,\qquad|a_J(P)|\le\tau\ \text{ if \(P\) is lost for }J,\tag{6.2}
\]
\[
\sum_{P\in\mathcal P,\ P\text{ not a root}}\bigl|\mathbb E_J\bigl[(a_J(P)-a_J(P^-))N_J(P)\bigr]\bigr|\le K\mathfrak B .\tag{6.3}
\]
Then \(\mathbb E_J\mathrm{val}_J\ge\dfrac\delta3-\kappa\,(K+6)\,\mathfrak B\).

*Proof.* If \(P\) is not lost for \(J\), then \(a_J(P)g_J(P)\le3g_J(P)^++\tau g_J(P)^-\le3A_J(P)\). If \(P\) is lost for \(J\), then \(a_J(P)g_J(P)\le\tau|g_J(P)|=A_J(P)\). So
\[
\sum_P\mathbb E_J[a_J(P)g_J(P)]\le3\,\mathbb E_J\sum_PA_J(P)\le3\,\mathbb E_J\mathrm{val}_J+6\kappa\mathfrak B\tag{6.4}
\]
by (5.5). On the other hand, \(t(P)\) does not depend on \(J\) and \(\mathbb E_Ja_J(P)=1\). So by the definition of \(g_J\)
\[
\sum_P\mathbb E_J[a_J(P)g_J(P)]=\sum_Pt(P)+\Sigma,\qquad\Sigma=\sum_{P\in\mathcal P}\sum_{P'\in\mathrm{succ}(P)}\bigl\langle x(P')-x(P),\,\mathbb E_J[a_J(P)N_J(P')]\bigr\rangle .
\]
We collect the terms with a given vector \(x(P)\) and use (6.1) and \(x(P)=0\) for the roots:
\[
\Sigma=\sum_{P\text{ not a root}}\Bigl\langle x(P),\ \mathbb E_J[a_J(P^-)N_J(P)]-\mathbb E_J\Bigl[a_J(P)\sum_{P'\in\mathrm{succ}(P)}N_J(P')\Bigr]\Bigr\rangle
\]
\[
=\sum_{P\text{ not a root}}\Bigl\langle x(P),\ \mathbb E_J\bigl[(a_J(P^-)-a_J(P))N_J(P)\bigr]+\mathbb E_J[a_J(P)\lambda_J(P)]\Bigr\rangle .
\]
By (4.4), (6.3) and (6.1) \(|\Sigma|\le2\kappa(K\mathfrak B+3\mathfrak B)\). With (5.1) and (6.4) we get \(\delta-2\kappa(K+3)\mathfrak B\le3\,\mathbb E_J\mathrm{val}_J+6\kappa\mathfrak B\), so
\[
\mathbb E_J\mathrm{val}_J\ge\frac\delta3-\frac{2\kappa}3(K+3)\mathfrak B-2\kappa\mathfrak B=\frac\delta3-\frac{2\kappa}3(K+6)\mathfrak B .\qquad\square
\]

It is essential here that the vectors \(x(P)\) do not depend on \(J\), so that in \(\Sigma\) only the mean \(\mathbb E_J[(a_J(P^-)-a_J(P))N_J(P)]\in\mathbb R^{h'}\) occurs, and that this mean is multiplied by the small number \(\kappa\).

Now we find the weights \(a_J(P)\). We cannot apply Lemma 3.1 directly to the label space \(\mathcal J\), because the constant \(K\) must not depend on the later labels \(i_j\), \(j>k\): the sets \(I_j\), \(j>k\), are chosen after \(\kappa_k\). Therefore we first pass to a finite label space that is fixed before \(\kappa_k\) is chosen.

Let \(\gamma_0=\gamma_0(h')=\frac12(h'+1)^{-h'}\) and let \(m_2=2/\gamma_0=4(h'+1)^{h'}\), an integer. Let
\[
\mathcal J_<=I_1\times\dots\times I_{k-1},\quad\pi_<=\pi_1\otimes\dots\otimes\pi_{k-1};\qquad\mathcal J_>=I_{k+1}\times\dots\times I_q,\quad\pi_>=\pi_{k+1}\otimes\dots\otimes\pi_q
\]
(one-point sets for \(k=1\) and \(k=q\), respectively). We write \(J=(J_<,l,J_>)\). Under \(\mathbb E_J=\mathbb E_J[\cdot|i_k=l]\) the variables \(J_<\) and \(J_>\) are independent with the laws \(\pi_<\) and \(\pi_>\). Let
\[
\mathcal S_k=\mathcal J_<\times\{1,\dots,m_2\},\qquad\mathbb P_k=\pi_<\otimes(\text{uniform distribution}).\tag{6.5}
\]
All points of \(\mathcal S_k\) have positive probability. We shall have (see (7.2))
\[
\sum_{j<k}(m_1+1)\gamma_j\le\frac{\gamma_0}2,\qquad3m_2\sum_{j>k}(m_1+1)\gamma_j\le\frac{\tau_k}2 .\tag{6.6}
\]

**Lemma 6.2.** Let \(K_k^*=K(\mathcal S_k,\mathbb P_k,\tau_k/2,h')\) be the number from Lemma 3.1. There are numbers \(a_J(P)\) with (6.2), and with (6.3) for \(K=K_k^*\).

*Proof.* We say that \(J_<\) (or \(J_>\)) is *bad at \(P\)* if one of its components is a label which is busy at \(P\). So \(P\) is lost for \(J=(J_<,l,J_>)\) if and only if \(J_<\) or \(J_>\) is bad at \(P\). By (4.3) and (6.6), for all \(P\in\mathcal P\)
\[
\pi_<\{J_<\text{ is bad at }P\}\le\gamma_0/2,\qquad\pi_>\{J_>\text{ is bad at }P\}\le\beta:=\sum_{j>k}(m_1+1)\gamma_j .\tag{6.7}
\]

Let \(\mathbf J=(\mathbf J_1,\dots,\mathbf J_{m_2})\) be a family of independent random elements of \(\mathcal J_>\) with the law \(\pi_>\). Fix a value of \(\mathbf J\). For \(s=(J_<,r)\in\mathcal S_k\) we write \(J(s)=(J_<,l,\mathbf J_r)\), and we put
\[
N^{\mathbf J}(P)(s)=N_{J(s)}(P),\qquad\lambda^{\mathbf J}(P)(s)=\lambda_{J(s)}(P)\qquad(P\in\mathcal P,\ s\in\mathcal S_k).
\]
By (6.1) these functions satisfy (3.1), and \(\sum_P\mathbb E_{\mathcal S_k}|\lambda^{\mathbf J}(P)|\le\mathfrak B\). Let \(r_1=r_1(P,\mathbf J)\) be the smallest \(r\le m_2\) such that \(\mathbf J_r\) is bad at \(P\), if there is such an \(r\), and let
\[
L^{\mathbf J}(P)=\{(J_<,r)\in\mathcal S_k:\ J_<\text{ is bad at }P\text{ or }r=r_1(P,\mathbf J)\}.
\]
Its probability is at most \(\gamma_0/2+1/m_2\le\gamma_0\). By Lemma 3.1, with \(\tau_k/2\) in place of \(\tau\), there are densities \(a^{\mathbf J}(P)\) on \(\mathcal S_k\), \(P\in\mathcal P\), with
\[
-\tfrac{\tau_k}2\le a^{\mathbf J}(P)\le3,\qquad|a^{\mathbf J}(P)|\le\tfrac{\tau_k}2\text{ on }L^{\mathbf J}(P),\qquad\sum_{P\text{ not a root}}\bigl|\mathbb E_{\mathcal S_k}[(a^{\mathbf J}(P)-a^{\mathbf J}(P^-))N^{\mathbf J}(P)]\bigr|\le K_k^*\mathfrak B .\tag{6.8}
\]
Now let
\[
a_J(P)=\frac1{m_2}\sum_{r=1}^{m_2}\mathbb E_{\mathbf J}\bigl[a^{\mathbf J}(P)(J_<,r)\,\big|\,\mathbf J_r=J_>\bigr]\qquad(J=(J_<,l,J_>)).
\]
Then for every function \(f\) of \(J\) with values in \(\mathbb R\) or \(\mathbb R^{h'}\)
\[
\mathbb E_J[a_J(P)f(J)]=\frac1{m_2}\sum_{r=1}^{m_2}\sum_{J_<}\pi_<(J_<)\,\mathbb E_{\mathbf J}\bigl[a^{\mathbf J}(P)(J_<,r)\,f(J_<,l,\mathbf J_r)\bigr]=\mathbb E_{\mathbf J}\mathbb E_{\mathcal S_k}\bigl[a^{\mathbf J}(P)\,f(J(\cdot))\bigr].\tag{6.9}
\]
For \(f=1\) this gives \(\mathbb E_Ja_J(P)=1\). For \(f(J)=N_J(P)\), and the densities at \(P\) and at \(P^-\), it gives
\[
\mathbb E_J[(a_J(P)-a_J(P^-))N_J(P)]=\mathbb E_{\mathbf J}\mathbb E_{\mathcal S_k}[(a^{\mathbf J}(P)-a^{\mathbf J}(P^-))N^{\mathbf J}(P)],
\]
and (6.3) with \(K=K_k^*\) follows from (6.8) by the triangle inequality. Clearly \(-\tau_k\le a_J(P)\le3\).

Finally let \(P\) be lost for \(J=(J_<,l,J_>)\). If \(J_<\) is bad at \(P\), then \((J_<,r)\in L^{\mathbf J}(P)\) for all \(r\) and \(\mathbf J\), so \(|a_J(P)|\le\tau_k/2\). If \(J_>\) is bad at \(P\), then under the condition \(\mathbf J_r=J_>\) we have either \(r=r_1(P,\mathbf J)\), and then \(|a^{\mathbf J}(P)(J_<,r)|\le\tau_k/2\); or \(\mathbf J_{r'}\) is bad at \(P\) for some \(r'\neq r\), which has conditional probability at most \(m_2\beta\), and then \(|a^{\mathbf J}(P)(J_<,r)|\le3\). So \(|a_J(P)|\le\tau_k/2+3m_2\beta\le\tau_k\) by (6.6). This proves (6.2). \(\square\)

**Proof of Proposition 4.1.** We shall have (see (7.3)) \(\kappa_k(K_k^*+6)\mathfrak B_k\le\delta/12\), where \(\mathfrak B_k=144/(\delta\eta_k)\). By Lemmas 6.2 and 6.1 \(\mathbb E_J[\mathrm{val}_J|i_k=l]\ge\delta/3-\delta/12=\delta/4\). For the admissible controls \(\psi^J\) of Lemma 5.1 we get \(\mathbb E_J[\operatorname{Re}\langle\mathbf F_{\psi^J},y_l\rangle|i_k=l]\ge\delta/4-\delta/8=\delta/8\). \(\square\)

## 7. The choice of the parameters

Let \(F=(\mathfrak F_r)\) and \(0<\delta\le1\) be given. Recall \(m_1=m+1\), \(\gamma_0=\frac12(h'+1)^{-h'}\), \(m_2=2/\gamma_0\). Whenever we use an existence statement below, we fix one choice for the given \(F,\delta,h,m,\mathbb K\). Let
\[
\varepsilon_0=\frac\delta{128},\qquad\eta_k=\tau_k=2^{-k}\varepsilon_0,\qquad\mathfrak B_k=\frac{144}{\delta\eta_k}\qquad(k\ge1).\tag{7.1}
\]
Now we choose for \(k=1,2,\dots\) successively \(\kappa_k\), \(\gamma_k\), \(I_k\), \(\pi_k\). Suppose that \(I_1,\dots,I_{k-1}\) and \(\pi_1,\dots,\pi_{k-1}\) are chosen. Then the finite probability space \((\mathcal S_k,\mathbb P_k)\) in (6.5) and the number \(K_k^*=K(\mathcal S_k,\mathbb P_k,\tau_k/2,h')\) are determined. Let
\[
\gamma_k=2^{-k}\min\Bigl\{\varepsilon_0,\ \frac{\gamma_0}{2(m_1+1)},\ \frac{\tau_k}{6m_2(m_1+1)}\Bigr\},\tag{7.2}
\]
\[
\kappa_k=\min\Bigl\{\frac{\delta\eta_k}{192},\ \frac\delta{12(K_k^*+6)\mathfrak B_k}\Bigr\}.\tag{7.3}
\]
Let \(r_k\) be the smallest integer with \(r_k\ge\sqrt h/\kappa_k\). By Lemma 2.2 there are a finite set \(I_k\subset\mathbb N\) with \(\min I_k>\max I_{k-1}\) and a probability \(\pi_k\) on \(I_k\) with \(\pi_k(A\cap I_k)\le\gamma_k/h\) for all \(A\in\mathfrak F_{r_k}\). We may assume \(\pi_k(i)>0\) for all \(i\in I_k\) (omit the other elements).

These data depend only on \(F,\delta,h,m,\mathbb K\). We check the conditions which were used.

* (4.2): Let \(Q\) be a node and \(1\le\rho\le h\). The functional \(x\mapsto x(Q)_\rho\) (the \(\rho\)-th coordinate in \(\mathbb K^h\)) has norm at most \(1\) on \(X\). Since \((x_i)\) is \(F\)-null, \(\{i\in I_k:|x_i(Q)_\rho|>1/r_k\}\in\mathfrak F_{r_k}\). If \(|x_i(Q)|>\kappa_k\), then \(|x_i(Q)_\rho|>\kappa_k/\sqrt h\ge1/r_k\) for some \(\rho\). So \(\pi_k\{i\in I_k:|x_i(Q)|>\kappa_k\}\le h\cdot\gamma_k/h=\gamma_k\).
* (5.3): \(\kappa_k\le\delta\eta_k/192\) and \(\eta_k\le\varepsilon_0/2\le\delta/64\).
* (6.6): \(\sum_{j}(m_1+1)\gamma_j\le\gamma_0/2\). Since \(\tau_j\le\tau_k\) for \(j>k\), \(3m_2\sum_{j>k}(m_1+1)\gamma_j\le3m_2(m_1+1)\sum_{j>k}2^{-j}\frac{\tau_k}{6m_2(m_1+1)}\le\frac{\tau_k}2\).
* Proof of Proposition 4.1: \(\kappa_k(K_k^*+6)\mathfrak B_k\le\delta/12\).
* The remaining conditions in Section 4: we have \(10\kappa_j\le\eta_j\), so
\[
\sum_{j\ge1}(10\kappa_j+\eta_j+2\tau_j+2\gamma_j)\le\sum_{j\ge1}(4\eta_j+2\gamma_j)\le6\varepsilon_0\le\frac\delta{16}\le1,\tag{7.4}
\]
and in particular \(8\kappa_j+\eta_j+2\tau_j\le\frac12\), \(\kappa_j<\eta_j\) and \(\tau_j\le\frac12\).

This completes the proof of Theorem 1. \(\square\)

## 8. Proofs of the corollaries

**Corollary 2.** Let \(\mathcal R\) be the set of the roots of \(T\). For \(R\in\mathcal R\) and \(g\in\mathbb N\) let \(T_{R,g}\) be the finite tree of all nodes \(Q\ge R\) whose distance from \(R\) in \(T\) is at most \(g\), and let \(E\) be the \(\ell_\infty\)-sum of all spaces \(X(T_{R,g},W)\). A finite \(\ell_\infty\)-sum of these finite-dimensional spaces is \(X(T',W')\) for a finite forest \(T'\) in which every node has at most \(m\) children. So by Theorem 1 the finite sums have (L) uniformly, and \(E\) has (L) by Proposition 2.1(iv). Let \(A:X(T,W)\to E\) be given by the restrictions, and let \(B:E\to X(T,W)\), \(B(\xi_{R,g})(Q)=\lim_{g\to\mathfrak U}\xi_{R,g}(Q)\) for \(Q\ge R\), where \(\mathfrak U\) is a free ultrafilter on \(\mathbb N\) (for fixed \(Q\) the value \(\xi_{R,g}(Q)\) is defined for all large \(g\)). The spaces \(W_Q\) have finite dimension, so the increments of \(B\xi\) belong to \(W_Q\). We have \(\|A\|,\|B\|\le1\) and \(BA=\mathrm{id}\). By Proposition 2.1(iii) \(X(T,W)\) has (L), and the rest follows from Proposition 2.1(i), (ii). (The space \(X(T,W)\) is a dual space: it is a weak* closed subspace of \(\ell_\infty(T;\mathbb K^h)=\ell_1(T;\mathbb K^h)^*\).) \(\square\)

**Corollary 3.** Let \(T\) be the tree of all atoms of the \(\sigma\)-algebras \(\mathcal F_n\), \(n\ge0\), and \(W_Q=W\) for all \(Q\). For \(f\in L^\infty_W\) let \(x_f(Q)\) be the mean of \(f\) on \(Q\). Since \(W\subset V_m\otimes\mathbb R^k\), the elements of \(X(T,W)\) are exactly the bounded \(\mathbb R^k\)-valued martingales with increments in \(W\). By the martingale convergence theorem \(f\mapsto x_f\) is an isometry from \(L_W^\infty\) onto \(X(T,W)\) (\(h=k\)). The space \(L^\infty_W\) is weak* closed in \(L^\infty(\Omega;\mathbb R^k)=L^1(\Omega;\mathbb R^k)^*\), so it is the dual of \(L^1(\Omega;\mathbb R^k)/(L^\infty_W)_\perp\). Now apply Corollary 2. \(\square\)

**Corollary 4.** Let \(V_0=\{v_0,\dots,v_n\}\), \(V_{j+1}=\bigcup_iS_i(V_j)\), and \(\Delta=\operatorname{conv}V_0\). Since \(S_i(v_i)=v_i\), \(V_j\subset V_{j+1}\). The union \(V\) of the \(V_j\) is dense in \(K\). For a word \(w=w_1\dots w_j\) with letters in \(\{0,\dots,n\}\) let \(|w|=j\), \(S_w=S_{w_1}\cdots S_{w_j}\) and \(\Delta_w=S_w(\Delta)\), a simplex with the set of vertices \(S_w(V_0)\subset V_j\). We have \(V_{j+1}=\bigcup_{|w|=j}S_w(V_1)\).

*(a) Finite ramification.* Let \(w\ne w'\) be words of the same length with \(\Delta_w\cap\Delta_{w'}\neq\emptyset\). Then \(\Delta_w\cap\Delta_{w'}\) is one point, and this point is a vertex of both simplices. Indeed, let \(w=ui\dots\), \(w'=ui'\dots\) with \(i\ne i'\). In barycentric coordinates \(S_i(\Delta)=\{\lambda\in\Delta:\lambda_i\ge\frac12\}\), so \(S_i(\Delta)\cap S_{i'}(\Delta)=\{\frac12(v_i+v_{i'})\}\), and \(\Delta_w\cap\Delta_{w'}\) contains at most the point \(S_u(\frac12(v_i+v_{i'}))=S_{ui}(v_{i'})=S_{ui'}(v_i)\). This point is an extreme point of \(\Delta_{ui}\supset\Delta_w\) and of \(\Delta_{ui'}\supset\Delta_{w'}\). So it is an extreme point of \(\Delta_w\) and of \(\Delta_{w'}\).

*(b) The tree.* Let \(T_k\) be the tree of all words of length at most \(k\); the children of \(w\) are \(w0,\dots,wn\). Let \(f:V_k\to\mathbb R\). For \(|w|\le k\) let \(A_{f,w}\) be the affine function on \(\mathbb R^n\) with \(A_{f,w}=f\) on \(S_w(V_0)\), and let \(x_f(w)\in\mathbb R^n\) be its gradient. Let \(\mathcal E\) be the space of all \(g:V_1\to\mathbb R\) with \(g=0\) on \(V_0\), and for \(g\in\mathcal E\) let \(D(g)=(D_0(g),\dots,D_n(g))\in(\mathbb R^n)^{n+1}\), where \(D_i(g)\) is the gradient of the affine function that agrees with \(g\) on \(S_i(V_0)\). The map \(D\) is linear. It is injective: if \(D(g)=0\), then \(g\) is constant on every \(S_i(V_0)\), and \(v_i\in S_i(V_0)\), so \(g=0\). Let \(W=D(\mathcal E)\). We claim that \(f\mapsto x_f\) is a linear bijection from \(\{f:V_k\to\mathbb R,\ f(v_0)=0\}\) onto \(X(T_k,W)\) (that is, \(h=n\) and \(W_w=W\) for all \(w\)).

Let \(|w|=j<k\) and \(g_w=2^j(f-A_{f,w})\circ S_w\in\mathcal E\). The affine function \((A_{f,wi}-A_{f,w})\circ S_w\) agrees with \(2^{-j}g_w\) on \(S_i(V_0)\), and its gradient is \(2^{-j}(x_f(wi)-x_f(w))\). So \(x_f(wi)-x_f(w)=D_i(g_w)\) and \(x_f\in X(T_k,W)\). Conversely, let \(x\in X(T_k,W)\). There is exactly one \(f\) on \(V_0\) with \(f(v_0)=0\) and \(x_f(\emptyset)=x(\emptyset)\). Suppose that \(f\) is defined on \(V_j\), \(j<k\), such that \(x_f(w)=x(w)\) for \(|w|\le j\). By the formula for the increments, an extension to \(V_{j+1}\) has \(x_f(wi)=x(wi)\) for all \(|w|=j\) and all \(i\) if and only if \(f\circ S_w=A_{f,w}\circ S_w+2^{-j}g_w\) on \(V_1\) for all \(|w|=j\), where \(g_w\) is the element of \(\mathcal E\) with \(D(g_w)=(x(wi)-x(w))_i\). This is consistent with the given values on \(S_w(V_0)\). By (a) \(V_j\cap S_w(V_1)=S_w(V_0)\) for \(|w|=j\): a point of \(V_j\) is a vertex of some \(\Delta_{w'}\) with \(|w'|=j\), and if it lies in \(\Delta_w\), \(w\ne w'\), it is a vertex of \(\Delta_w\), too. In the same way, different sets \(S_w(V_1)\), \(|w|=j\), meet only in points of \(V_j\). So there is exactly one such extension. This proves the claim.

*(c) The norms.* There is a constant \(C\), which depends only on \(v_0,\dots,v_n\), such that for all \(k\) and all \(f:V_k\to\mathbb R\)
\[
C^{-1}\max_{|w|\le k}|x_f(w)|\le\mathrm{Lip}(f)\le C\max_{|w|=k}|x_f(w)| .\tag{8.1}
\]
The left inequality is clear, since \(|x_f(w)|\le C2^{|w|}\max_i|f(S_wv_i)-f(S_wv_0)|\). Let \(M=\max_{|w|=k}|x_f(w)|\) and \(\varrho=\operatorname{diam}\Delta\). An *edge of level \(j\)* is a segment \([S_wv_i,S_wv_{i'}]\) with \(|w|=j\), \(i\ne i'\). It is the union of the two edges \([S_{wi}v_i,S_{wi}v_{i'}]\) and \([S_{wi'}v_i,S_{wi'}v_{i'}]\) of level \(j+1\). So every edge of level \(j\le k\) is divided into edges of level \(k\), and
\[
|f(p)-f(p')|\le M|p-p'|\le M\varrho2^{-j}\qquad\text{if }p,p'\text{ are the end points of an edge of level }j\le k.
\]
Let \(|w|=j\le k\), \(p\in V_k\cap\Delta_w\), and let \(p'\) be a vertex of \(\Delta_w\). Then \(|f(p)-f(p')|\le2M\varrho2^{-j}\). To see this, let \(w^{(r)}=wu_1\dots u_r\) be such that \(p\) is a vertex of \(\Delta_{w^{(k-j)}}\). (There is such a word \(u_1\dots u_{k-j}\): \(p\) is a vertex of some \(\Delta_{w'}\), \(|w'|=k\); if \(w'\) does not begin with \(w\), then by (a) \(p\) is a vertex \(S_wv_i\) of \(\Delta_w\), and we take \(u_r=i\) for all \(r\).) Put \(p_{k-j}=p\) and \(p_{r-1}=S_{w^{(r-1)}}(v_{u_r})=S_{w^{(r)}}(v_{u_r})\) for \(1\le r\le k-j\). Then \(p_r\) and \(p_{r-1}\) are vertices of \(\Delta_{w^{(r)}}\), so \(|f(p_r)-f(p_{r-1})|\le M\varrho2^{-j-r}\), and \(p_0\) and \(p'\) are vertices of \(\Delta_w\). The sum of these estimates gives the claim.

Now let \(p\ne p'\) be points of \(V_k\). Let \(j\le k\) be the largest number for which there are words \(w,w'\) of length \(j\) with \(p\in\Delta_w\), \(p'\in\Delta_{w'}\) and \(\Delta_w\cap\Delta_{w'}\ne\emptyset\). By (a) \(\Delta_w\) and \(\Delta_{w'}\) have a common vertex, so \(|f(p)-f(p')|\le4M\varrho2^{-j}\). It remains to show \(|p-p'|\ge c2^{-j}\) with \(c>0\) depending only on \(V_0\). For \(|w|=i\) we have \(S_w(z)=2^{-i}(z+\ell_w)\) with \(\ell_w=\sum_{r\le i}2^{i-r}v_{w_r}\). So for words of the same length \(\ell_w-\ell_{w'}\) belongs to the lattice \(\Gamma\) generated by the vectors \(v_r-v_0\). If \(j=k\), then \(p-p'\in2^{-k}\Gamma\setminus\{0\}\), and the claim is clear. If \(j<k\), then \(p\in\Delta_w\) and \(p'\in\Delta_{w'}\) for some words \(w,w'\) of length \(j+1\), and \(\Delta_w\cap\Delta_{w'}=\emptyset\) by the choice of \(j\). So \(|p-p'|\ge2^{-j-1}\operatorname{dist}(\Delta,\Delta+\ell)\) with some \(\ell\in\Gamma\) for which \(\Delta\cap(\Delta+\ell)=\emptyset\). Only finitely many \(\ell\in\Gamma\) have \(\operatorname{dist}(\Delta,\Delta+\ell)\le1\), so these distances have a positive lower bound. This proves (8.1).

*(d) Conclusion.* We use \(v_0\) as the base point. By (b) and (c) the spaces \(\mathrm{Lip}_0(V_k)\) are isomorphic to \(X(T_k,W)\) with constants that do not depend on \(k\). So the \(\ell_\infty\)-sum \(E\) of the spaces \(\mathrm{Lip}_0(V_k)\), \(k\ge0\), is isomorphic to \(X(T,W)\), where \(T\) is the disjoint union of the \(T_k\), and it has (L) by Corollary 2 and Proposition 2.1(iii). Let \(A:\mathrm{Lip}_0(K)\to E\) be given by the restrictions, and let \(B:E\to\mathrm{Lip}_0(K)\) map \((f_k)\) to the continuous extension of the function \(p\mapsto\lim_{k\to\mathfrak U}f_k(p)\) on \(V\) (\(\mathfrak U\) a free ultrafilter). Then \(\|A\|,\|B\|\le1\) and \(BA=\mathrm{id}\). By Proposition 2.1(iii) \(\mathrm{Lip}_0(K)\) has (L). Since \(\mathrm{Lip}_0(K)=\mathcal F(K)^*\), Proposition 2.1(ii) gives the rest. \(\square\)

Note that the elements of \(X(T_k,W)\) in Corollary 4 are not martingales with respect to any probabilities \(p_Q\) if \(n\ge2\): for \(g\in\mathcal E\) with \(g=1\) at \(\frac12(v_i+v_{i'})\) and \(g=0\) at the other points of \(V_1\) we have \(D_i(g)=2\nabla\lambda_{i'}\), \(D_{i'}(g)=2\nabla\lambda_i\) (\(\lambda_i\) the barycentric coordinates) and \(D_r(g)=0\) for the other \(r\), and \(\nabla\lambda_i\), \(\nabla\lambda_{i'}\) are linearly independent. So it is useful that Theorem 1 does not assume a martingale property.

---

# Part II. The number of scales: cotype of Lipschitz-free spaces over grids

This part is independent of Part I; only Lemma 2.2 is used, in the proof of Corollary 9. It concerns the space \(\mathrm{Lip}_0(\mathbb R^d)\) itself and restricts those failures of the DPP that are of Hilbertian type, in the precise sense of Corollaries 7 and 9.

All scalars are real. For a metric space \((M,\rho)\) with a base point \(0\) let \(\mathrm{Lip}_0(M)\) be the space of the Lipschitz functions \(f\) with \(f(0)=0\), with the norm \(\mathrm{Lip}(f)\), and let \(\mathcal F(M)\) be its canonical predual (Lipschitz-free space, transportation cost space). If \(M\) is finite, then \(\mathcal F(M)^*=\mathrm{Lip}_0(M)\) and \(\mathrm{Lip}_0(M)^*=\mathcal F(M)\).

Let \((M,\rho)\) be a finite metric space with at least two points. Let \(D\ge2\) be a *doubling constant*: every ball \(B(x,r)=\{y\in M:\rho(x,y)\le r\}\) is contained in the union of at most \(D\) balls of radius \(r/2\) with centres in \(M\). Let \(s_0=\min_{x\ne y}\rho(x,y)\), and let \(N\ge2\) be an integer with \(\operatorname{diam}M\le2^Ns_0\). So all distances \(\rho(x,y)\), \(x\ne y\), lie in the \(N+1\) intervals \([2^ks_0,2^{k+1}s_0)\), \(0\le k\le N\); in this sense \(N\) measures the number of dyadic scales of \(M\). Let \(\xi=(\xi_1,\dots,\xi_n)\) be either a sequence of independent symmetric signs or a sequence of independent standard Gaussian variables. On \(\mathbb R^n\) we use the Euclidean norm.

**Theorem 5.** There is an absolute constant \(C_0\) with the following property. Let \(f=(f_1,\dots,f_n):M\to\mathbb R^n\) be \(1\)-Lipschitz with \(f(0)=0\), that is, \(\sum_i|f_i(x)-f_i(y)|^2\le\rho(x,y)^2\) for all \(x,y\in M\). Then there are functions \(F_\xi\in\mathrm{Lip}_0(M)\), depending measurably on \(\xi\), such that
\[
\mathrm{Lip}(F_\xi)\le C_0\sqrt{\log(DN)}\ \text{ for all }\xi,\qquad\mathbb E[\xi_iF_\xi]=f_i\quad(i=1,\dots,n).
\]

The function \(\sum_i\xi_if_i\) has the right correlations, but its Lipschitz constant can be \(\sqrt N\) for all signs \(\xi\): let \(M=\{0,1,\dots,2^n\}\subset\mathbb R\), \(N=n\), and let the increments \(f(t)-f(t-1)\), \(t=1,\dots,2^n\), be the \(2^n\) vectors of \(n^{-1/2}\{-1,1\}^n\).

**Corollary 6 (cotype and copies of \(\ell_\infty^n\)).** (a) For all \(y_1,\dots,y_n\in\mathcal F(M)\)
\[
\Bigl(\sum_{i=1}^n\|y_i\|^2\Bigr)^{1/2}\le C_0\sqrt{\log(DN)}\ \mathbb E\Bigl\|\sum_{i=1}^n\xi_iy_i\Bigr\| .
\]
So the cotype 2 constant of \(\mathcal F(M)\) is at most \(C_0\sqrt{\log(DN)}\).
(b) If there is an isomorphism \(T\) of \(\ell_\infty^n\) onto a subspace of \(\mathcal F(M)\) with \(\|T\|\|T^{-1}\|\le K\), then \(n\le C_0^2K^2\log(DN)\).
(c) In particular, for the grids \(\{0,1,\dots,m\}^d\), \(m\ge4\), with the Euclidean metric
\[
C_2\bigl(\mathcal F(\{0,1,\dots,m\}^d)\bigr)\le K_d\sqrt{\log\log m},
\]
and if \(\ell_\infty^n\) is \(K\)-isomorphic to a subspace of \(\mathcal F(\{0,\dots,m\}^d)\), then \(n\le K_d^2K^2\log\log m\). Here \(K_d\) depends only on \(d\).

**Corollary 7 (complemented Hilbert spaces).** Let \(a:\ell_2^n\to\mathrm{Lip}_0(M)\) and \(b:\mathrm{Lip}_0(M)\to\ell_2^n\) be linear maps with \(ba=\mathrm{id}\). Then \(n\le C_0^2\log(DN)\,\|a\|^2\|b\|^2\). So, if \(\ell_2^n\) is \(C\)-complemented in \(\mathrm{Lip}_0(\{0,\dots,m\}^d)\), that is, if there are such maps with \(\|a\|\|b\|\le C\), and \(m\ge4\), then
\[
n\le K_d^2\,C^2\log\log m .
\]

**Corollary 8 (operators into super-reflexive spaces).** Let \(Y\) be a real Banach space whose dual \(Y^*\) has type \(p\in(1,2]\) with constant \(T_p\), and let \(q=p/(p-1)\). (For a Hilbert space take \(p=q=2\), \(T_2=1\). If \(Y\) is super-reflexive, then so is \(Y^*\), and there is such a \(p>1\).) For all \(M,D,N\) as above, every operator \(u:\mathrm{Lip}_0(M)\to Y\) and all \(f_1,\dots,f_n\in\mathrm{Lip}_0(M)\) with \(\sum_i|f_i(x)-f_i(y)|^2\le\rho(x,y)^2\) for all \(x,y\in M\) we have
\[
\Bigl(\sum_{i=1}^n\|u(f_i)\|^q\Bigr)^{1/q}\le C_0T_p\sqrt{\log(DN)}\,\|u\| .
\]

**Corollary 9 (weakly null sequences and operators into Hilbert spaces).** Let \(F=(\mathfrak F_r)\) be a modulus in the sense of Section 2. For every \(k\in\mathbb N\) there is a number \(n_F(k)\) with the following property. Let \(M,D,N\) be as above, let \(n\ge n_F(k)\), let \((f_i)_{i\le n}\) be an \(F\)-null family in the unit ball of \(\mathrm{Lip}_0(M)\), let \(\delta>0\), and let \(u:\mathrm{Lip}_0(M)\to\ell_2\) be an operator with \(\|u(f_i)\|\ge\delta\) for all \(i\le n\). Then
\[
k\,\delta^2\le C_0^2\log(DN)\,\|u\|^2 .
\]

### Remarks

**Remark 1 (from \(\mathbb R^d\) to finite grids).** Let \(a:\ell_2^n\to\mathrm{Lip}_0(\mathbb R^d)\) and \(b:\mathrm{Lip}_0(\mathbb R^d)\to\ell_2^n\) be operators with \(ba=\mathrm{id}\), and let \(\epsilon>0\). Then \(\ell_2^n\) is \((1+\epsilon)\|a\|\|b\|\)-complemented in \(\mathrm{Lip}_0\) of a finite grid \(\{0,\dots,m\}^d\). To see this, apply the principle of local reflexivity to \(b^*:\ell_2^n\to\mathcal F(\mathbb R^d)^{**}\). For every \(\epsilon'>0\) there is \(\beta:\ell_2^n\to\mathcal F(\mathbb R^d)\) with \(\|\beta\|\le(1+\epsilon')\|b\|\) and \(\langle a(e_i),\beta(e_j)\rangle=\langle a(e_i),b^*(e_j)\rangle=\delta_{ij}\). We approximate the \(\beta(e_j)\) in norm by \(\beta'(e_j)\in\mathcal F(M)\) for a grid \(M=\theta\{-m',\dots,m'\}^d\), \(\theta>0\). The matrix \(\langle a(e_i)|_M,\beta'(e_j)\rangle\) is close to the identity, and one corrects with its inverse. Scaling and the choice of the base point do not change the space \(\mathrm{Lip}_0(M)\) up to isometry. In the same way (first replace \(u\) by \(Pu\), where \(P\) is the orthogonal projection onto the span of the \(u(f_i)\)) an operator \(u:\mathrm{Lip}_0(\mathbb R^d)\to\ell_2\) and functions \(f_1,\dots,f_n\) with \(\|u(f_i)\|\ge\delta\) give an operator \(u'\) on \(\mathrm{Lip}_0\) of a finite grid \(M\) with \(\|u'\|\le(1+\epsilon)\|u\|\) and \(\|u'(f_i|_M)\|\ge(1-\epsilon)\delta\), and \((f_i|_M)\) is \(F\)-null if \((f_i)\) is.

**Remark 2 (meaning for the problem).** If the spaces \(\ell_2^n\), \(n=1,2,\dots\), were uniformly complemented in \(\mathrm{Lip}_0(\mathbb R^d)\), then \(\mathrm{Lip}_0(\mathbb R^d)\) would not have property (L): after normalization the images of the unit vectors form \((F,F,1/C)\)-systems with the modulus \(\mathfrak F_r=\{A:|A|<r^2\}\), as in the example after Corollary 4. By Corollary 7 and Remark 1 such copies of \(\ell_2^n\) need grids whose side length \(m\) satisfies \(\max(m,4)\ge\exp\exp(c_dn/C^2)\) (for \(m<4\) the retraction \(x_i\mapsto\min(x_i,m)\) shows that \(\mathrm{Lip}_0\) of the grid is \(1\)-complemented in \(\mathrm{Lip}_0(\{0,\dots,4\}^d)\)), that is, for large \(n\) at least \(\exp(c_dn/C^2)\) dyadic scales. Corollary 9 says the same about every \(F\)-null sequence \((f_i)\) and every operator \(u\) into a Hilbert space with \(\|u(f_i)\|\ge\delta\): for the first \(n_F(k)\) functions one needs grids with \(N\ge D^{-1}\exp(k\delta^2/(C_0\|u\|)^2)\). These are restrictions for possible counterexamples. They do not exclude a counterexample, because the bounds tend to infinity with \(N\).

**Remark 3 (the trivial bounds).** For the grid the trivial bound is \(C_2(\mathcal F(\{0,\dots,m\}^d))\le K_d\sqrt{\log m}\), \(m\ge2\). It follows from the proof of Corollary 6 with \(G_\xi=\sum_i\xi_if_i\) in place of \(F_\xi\): Lemma 9.1 and a union bound over all points and all \(N+1\) scales give \((\mathbb E\,\mathrm{Lip}(G_\xi)^2)^{1/2}\le K_d\sqrt{\log m}\), and then one uses the Cauchy–Schwarz inequality and Kahane's inequality. The corresponding trivial bound in (b) is \(n\le K_dK^2\log m\). So the gain is one logarithm.

**Remark 4 (GT spaces).** A Banach space \(Z\) is a GT space if every bounded operator \(Z\to\ell_2\) is 1-summing. By [Pi1, Proposition 1.11 and Remark 1.5(i)] (see also the proof of [Pi2, Lemma 3]), \(X^*\) is a GT space of cotype 2 if and only if there is a constant \(C\) such that for all \(x_1,\dots,x_n\in X\) there is \(\Phi\in L_\infty(X)\) (on the probability space of the signs \(\xi\), or on \([0,1]\) with the Rademacher functions) with \(\mathbb E[\xi_i\Phi]=x_i\) and \(\|\Phi\|_\infty\le C\sup\{(\sum_i|\zeta(x_i)|^2)^{1/2}:\zeta\in B_{X^*}\}\). For \(X=\mathrm{Lip}_0(M)\) this is the conclusion of Theorem 5 with \(C=C_0\sqrt{\log(DN)}\). So Theorem 5 is a quantitative form of the statement "\(\mathcal F(M)\) is a GT space of cotype 2". This remark is not used.

**Remark 5 (the dependence on \(D\)).** The factor \(\sqrt{\log D}\) is necessary. Let \(M=\{0,1,\dots,L\}^n\) with the metric of \(\ell_\infty^n\), \(L=4n^2\), let \(U=\{1,\dots,L-1\}^n\), and let \(y_i\) be the mean of \(\delta_{u+e_i}-\delta_u\) over \(u\in U\). The function \(x\mapsto x_i\) shows that \(\|y_i\|=1\). For every sign vector \(\xi\) let \(z_\xi\) be the mean of \(\delta_{u+\xi}-\delta_u\) over \(u\in U\); then \(\|z_\xi\|\le1\). Going from \(u\) to \(u+\xi\) in \(n\) steps one coordinate at a time, we write \(z_\xi\) as the sum over \(i\) of the means of \(\xi_i(\delta_{u+e_i}-\delta_u)\) over translates of \(U\) by vectors with at most \(i\) non-zero coordinates, which are \(\pm1\). Such a translate differs from \(U\) in at most \(i(L-1)^{n-1}\) points on each side, so \(\|z_\xi-\sum_i\xi_iy_i\|\le\sum_i2i/(L-1)=n(n+1)/(L-1)\le1\). Hence \(\|\sum_i\xi_iy_i\|\le2\) for all \(\xi\), and \(C_2(\mathcal F(M))\ge\frac12\sqrt n\). Here \(D\le3^n\) and \(N\le C\log(n+1)\) are admissible (in \(\{0,\dots,L\}\) every ball of radius \(r\) is covered by three balls of radius \(r/2\) with centres in \(\{0,\dots,L\}\)), so \(C_2(\mathcal F(M))\ge c\sqrt{\log(DN)}\) with an absolute constant \(c>0\). The \(y_i\) are a discrete form of the elements used by Godefroy and Kalton (Studia Math. 159 (2003), 121–141, proof of Theorem 3.1) to embed \(X\) into \(\mathcal F(X)\), here for \(X=\ell_\infty^n\); see also S. S. Khan, M. Mim and M. I. Ostrovskii, arXiv:1907.01155v2, Example 3.1, and R. Haller, arXiv:2609.16230v1, who gets isometric copies of \(\ell_\infty^n\) from weighted means of the same kind. Only the explicit value of \(L\) is needed here.

## 9. Proof of Theorem 5

**Lemma 9.1.** There is an absolute constant \(C_1\ge1\) such that for every \(1\)-Lipschitz map \(f:M\to\mathbb R^n\), all \(x\in M\), \(R>0\) and \(t\ge0\)
\[
\mathbb P\Bigl(\max_{y\in B(x,R)}|\langle\xi,f(y)-f(x)\rangle|>C_1(\sqrt{\log D}+t)R\Bigr)\le2e^{-t^2}.
\]

*Proof.* For \(a\in\mathbb R^n\) and \(\lambda\ge0\) we have \(\mathbb P(|\langle\xi,a\rangle|>\lambda|a|)\le2e^{-\lambda^2/2}\), for signs and for Gaussian variables. By the doubling property \(B(x,R)\) is covered by at most \(D^j\) balls of radius \(2^{-j}R\); let \(Z_j\) be the set of their centres, \(Z_0=\{x\}\). For \(y\in B(x,R)\) let \(z_j(y)\in Z_j\) with \(\rho(y,z_j(y))\le2^{-j}R\). Then \(\rho(z_j(y),z_{j+1}(y))\le\frac32\,2^{-j}R\), and \(z_j(y)=y\) as soon as \(2^{-j}R<s_0\). Let \(\lambda_j^2=2\bigl((2j+1)\log D+t^2+j+1\bigr)\). There are at most \(D^{2j+1}\) pairs \((z,z')\in Z_j\times Z_{j+1}\). So the probability that \(|\langle\xi,f(z)-f(z')\rangle|>\lambda_j\frac32\,2^{-j}R\) for some \(j\ge0\) and some pair \((z,z')\in Z_j\times Z_{j+1}\) with \(\rho(z,z')\le\frac32\,2^{-j}R\) is at most \(\sum_{j\ge0}2D^{2j+1}e^{-\lambda_j^2/2}=\sum_{j\ge0}2e^{-t^2-j-1}\le2e^{-t^2}\). If this does not happen, then for all \(y\in B(x,R)\)
\[
|\langle\xi,f(y)-f(x)\rangle|\le\sum_{j\ge0}\tfrac322^{-j}R\,\lambda_j\le\tfrac32\sqrt2\,R\sum_{j\ge0}2^{-j}\bigl(\sqrt{(2j+1)\log D}+t+\sqrt{j+1}\bigr)\le C_1(\sqrt{\log D}+t)R ,
\]
because \(\log D\ge\log2\). \(\square\)

**The good set.** Let \(c_2\ge1\) be an absolute constant, to be chosen below, and let
\[
t=\sqrt{c_2\log(DN)},\qquad A=2C_1(\sqrt{\log D}+t)\le4C_1\sqrt{c_2\log(DN)} .
\]
For a \(1\)-Lipschitz map \(f:M\to\mathbb R^n\) with \(f(0)=0\) let \(G_\xi(x)=\langle\xi,f(x)\rangle\) and
\[
S_\xi=\{x\in M:\ |G_\xi(x)-G_\xi(y)|\le A\,\rho(x,y)\ \text{for all }y\in M\}.
\]
Let \(x\in M\) be fixed. If \(x\notin S_\xi\), then there is \(y\ne x\) with \(|G_\xi(x)-G_\xi(y)|>A\rho(x,y)\). Let \(k\in\{0,\dots,N\}\) with \(2^ks_0\le\rho(x,y)<2^{k+1}s_0\), and \(R=2^{k+1}s_0\). Then \(\max_{B(x,R)}|\langle\xi,f(\cdot)-f(x)\rangle|>\frac A2R=C_1(\sqrt{\log D}+t)R\). By Lemma 9.1, applied to these \(N+1\) radii,
\[
\mathbb P(x\notin S_\xi)\le2(N+1)e^{-t^2}=2(N+1)(DN)^{-c_2}\qquad(x\in M).\tag{9.1}
\]
This is the only point where the number of scales enters.

**First approximation.** On \(S_\xi\) the function \(G_\xi\) is \(A\)-Lipschitz. Let \(F^0_\xi(x)=\min_{z\in S_\xi}(G_\xi(z)+A\rho(x,z))\) be its McShane extension (\(F_\xi^0=0\) if \(S_\xi=\emptyset\)), and \(F'_\xi=F^0_\xi-F^0_\xi(0)\). So \(\mathrm{Lip}(F'_\xi)\le A\), \(F'_\xi(0)=0\), and \(F'_\xi(x)-F'_\xi(y)=G_\xi(x)-G_\xi(y)\) if \(x,y\in S_\xi\). Let \(h(x)=\mathbb E[\xi F'_\xi(x)]\in\mathbb R^n\). We claim that, if \(c_2\) is large enough,
\[
f-h\ \text{ is }\tfrac12\text{-Lipschitz}.\tag{9.2}
\]
Since \(\mathbb E[\xi G_\xi(x)]=f(x)\), we have \((h(x)-h(y))-(f(x)-f(y))=\mathbb E[\xi\Delta]\) with \(\Delta=(F'_\xi(x)-F'_\xi(y))-(G_\xi(x)-G_\xi(y))\), and \(\Delta=0\) outside of the event \(\mathcal E=\{x\notin S_\xi\}\cup\{y\notin S_\xi\}\). We have \((\mathbb E\langle\xi,a\rangle^4)^{1/4}\le3^{1/4}|a|\). So for every unit vector \(e\in\mathbb R^n\), by Hölder's inequality and (9.1),
\[
|\langle e,\mathbb E[\xi\Delta]\rangle|\le(\mathbb E\langle\xi,e\rangle^4)^{1/4}(\mathbb E\Delta^4)^{1/4}\,\mathbb P(\mathcal E)^{1/2}\le3^{1/4}\,(A+3^{1/4})\,\rho(x,y)\,\bigl(4(N+1)(DN)^{-c_2}\bigr)^{1/2}.
\]
Since \(A\le4C_1\sqrt{c_2\log(DN)}\) and \(DN\ge4\), the right side is at most \(\frac12\rho(x,y)\) for a suitable absolute constant \(c_2\).

**Iteration.** Let \(f^{(0)}=f\). Given a \(1\)-Lipschitz map \(f^{(j)}:M\to\mathbb R^n\) with \(f^{(j)}(0)=0\), let \(F_\xi^{(j)}\) and \(h^{(j)}=\mathbb E[\xi F_\xi^{(j)}]\) be the functions \(F'_\xi\) and \(h\) which were constructed above, for \(f^{(j)}\) in place of \(f\) and with the same \(\xi\). Let \(f^{(j+1)}=2(f^{(j)}-h^{(j)})\); by (9.2) this map is again \(1\)-Lipschitz, and it vanishes at \(0\). Then \(\sum_{j=0}^J2^{-j}h^{(j)}=f-2^{-J-1}f^{(J+1)}\to f\). So \(F_\xi=\sum_{j\ge0}2^{-j}F^{(j)}_\xi\) satisfies \(\mathrm{Lip}(F_\xi)\le2A\), \(F_\xi(0)=0\) and \(\mathbb E[\xi_iF_\xi]=f_i\). \(\square\)

## 10. Proofs of Corollaries 6 to 9

**Corollary 6.** (a) Let \(h_i\in\mathrm{Lip}_0(M)\) with \(\mathrm{Lip}(h_i)\le1\) and \(\langle h_i,y_i\rangle=\|y_i\|\), and let \(c_i\ge0\), \(\sum_ic_i^2=1\). The map \(f=(c_ih_i)_i\) is \(1\)-Lipschitz, since \(\sum_ic_i^2|h_i(x)-h_i(y)|^2\le\rho(x,y)^2\). With the functions \(F_\xi\) of Theorem 5
\[
\sum_ic_i\|y_i\|=\sum_i\langle c_ih_i,y_i\rangle=\sum_i\mathbb E\langle\xi_iF_\xi,y_i\rangle=\mathbb E\Bigl\langle F_\xi,\sum_i\xi_iy_i\Bigr\rangle\le C_0\sqrt{\log(DN)}\ \mathbb E\Bigl\|\sum_i\xi_iy_i\Bigr\| .
\]
Take the supremum over \((c_i)\). The cotype 2 constant is defined with \(\mathbb E\|\sum_i\xi_iy_i\|\) or with \((\mathbb E\|\sum_i\xi_iy_i\|^2)^{1/2}\), which is larger; so the statement holds for both definitions.
(b) Let \(y_i=T(e_i)\). Then \(\|y_i\|\ge\|T^{-1}\|^{-1}\), and \(\|\sum_i\xi_iy_i\|\le\|T\|\) for all signs \(\xi\). So (a), for signs, gives \(\sqrt n\,\|T^{-1}\|^{-1}\le C_0\sqrt{\log(DN)}\,\|T\|\).
(c) For \(M=\{0,\dots,m\}^d\) we have \(s_0=1\) and \(\operatorname{diam}M=\sqrt d\,m\), so we can take \(N\le\log_2m+K_d'\), and \(D\) depends only on \(d\). Hence \(C_0\sqrt{\log(DN)}\le K_d\sqrt{\log\log m}\) for \(m\ge4\) with a suitable \(K_d\). \(\square\)

**Corollary 7.** We may assume \(\|a\|=1\). Let \(f_i=a(e_i)\). For \(x,y\in M\) and a unit vector \(c\in\mathbb R^n\) we have \(|\sum_ic_i(f_i(x)-f_i(y))|=|a(c)(x)-a(c)(y)|\le\rho(x,y)\). So \(f=(f_i)_i\) is \(1\)-Lipschitz. Let \(y_i=b^*(e_i)\in\mathcal F(M)\). Then \(\langle f_i,y_i\rangle=1\) and \(\mathbb E\|\sum_i\xi_iy_i\|=\mathbb E\|b^*\xi\|\le\|b\|\,\mathbb E|\xi|\le\|b\|\sqrt n\). As in the last proof \(n=\sum_i\langle f_i,y_i\rangle\le C_0\sqrt{\log(DN)}\,\|b\|\sqrt n\). \(\square\)

**Corollary 8.** Let \(\xi\) be a sequence of signs and let \(F_\xi\) be as in Theorem 5. For \(z_1,\dots,z_n\in Y^*\) we have \(\langle u(f_i),z_i\rangle=\mathbb E[\xi_i\langle u(F_\xi),z_i\rangle]\), so
\[
\sum_i\langle u(f_i),z_i\rangle=\mathbb E\Bigl\langle u(F_\xi),\sum_i\xi_iz_i\Bigr\rangle\le C_0\sqrt{\log(DN)}\,\|u\|\ \mathbb E\Bigl\|\sum_i\xi_iz_i\Bigr\|\le C_0\sqrt{\log(DN)}\,\|u\|\,T_p\Bigl(\sum_i\|z_i\|^p\Bigr)^{1/p}.
\]
Take the supremum over all \((z_i)\) with \(\sum_i\|z_i\|^p\le1\). (If \(Y\) is super-reflexive, then \(Y^*\) is super-reflexive and has type \(p\) for some \(p>1\); this is a well-known theorem of G. Pisier.) \(\square\)

**Corollary 9.** Let \(r\) be the smallest integer with \(r^2\ge2k\). By Lemma 2.2, applied to \(\mathfrak F_r\) and \(\gamma=1/(2k)\), there are a finite set \(I\subset\mathbb N\) and a probability \(\pi\) on \(I\) with \(\pi(A\cap I)\le1/(2k)\) for all \(A\in\mathfrak F_r\). They depend only on \(F\) and \(k\). Let \(n_F(k)=\max I\). Let \(n\ge n_F(k)\) and \((f_i)\), \(u\) be as in the statement. For \(x\ne y\) in \(M\) the functional \(w=(\delta_x-\delta_y)/\rho(x,y)\) has norm \(1\), so \(A=\{i\in I:|\langle f_i,w\rangle|>1/r\}\in\mathfrak F_r\). Since \(|\langle f_i,w\rangle|\le1\), we get
\[
\sum_{i\in I}\pi(i)\frac{|f_i(x)-f_i(y)|^2}{\rho(x,y)^2}\le\frac1{r^2}+\pi(A)\le\frac1{2k}+\frac1{2k}=\frac1k .
\]
So the functions \(\sqrt{k\pi(i)}\,f_i\), \(i\in I\), satisfy the hypothesis of Corollary 8. With \(Y=\ell_2\), \(p=q=2\), \(T_2=1\) this corollary gives \(k\delta^2\le\sum_{i\in I}k\pi(i)\|u(f_i)\|^2\le C_0^2\log(DN)\|u\|^2\). \(\square\)

---

# Part III. Why the proof of Theorem 1 does not carry over to \(\mathbb R^2\)

The proof of Theorem 1 treats one label \(l\) at a time. In the proof of Proposition 4.1, all that is used about the other labels is, at every start node \(P\) of \(x_l\), the set \(L(P)\) of those choices of the other labels for which \(l\) is lost at \(P\), that is, for which the test function must not follow the increments of \(x_l\) in the step that starts at \(P\). Lemma 3.1 allows **arbitrary** sets \(L(P)\) of probability at most \(\gamma_0\), and its constant does not depend on the number of generations of the tree. The following theorem shows that the analogous statement, which is written down as (∗) after Theorem 10, is false for Lipschitz functions on strips \([0,1]\times C\subset\mathbb R^2\) with a finite approximation \(C\) of a Cantor set. It is false even if the function \(f\) that one wants to follow does not depend on \(t\in[0,1]\).

## 11. An example on \([0,1]\times C\)

Let \(S\ge2\), \(L\ge1\), \(R\ge4\) and \(N\ge1\) be integers, and let
\[
r_k=\frac{R^{-k}}{SL}\qquad(k=1,\dots,N).
\]
Let \(C=\{0,1\}^N\) with the ultrametric \(d(c,c')=r_k\), if \(k\) is the smallest index with \(c_k\ne c_k'\), and let \([0,1]\times C\) have the metric \(|t-t'|+d(c,c')\). The map \((t,c)\mapsto(t,\sum_kr_kc_k)\) is a bi-Lipschitz map onto a subset of \(\mathbb R^2\), with constants that do not depend on \(S,L,R,N\). Let \(\mathrm{Lip}(F)\) be the Lipschitz constant of a function \(F\) on \([0,1]\times C\).

A *flow* \(v\) is given by integrable functions \(\varphi(\cdot,c)\) on \([0,1]\), \(c\in C\) (flux along the strand \([0,1]\times\{c\}\)), and by integrable functions \(j(\cdot;c,c')\) on \([0,1]\), \(c\ne c'\) (rate at which mass jumps from \((t,c)\) to \((t,c')\)); all these functions are real and no conservation law is assumed. Let
\[
|v|=\int_0^1\Bigl(\sum_c|\varphi(t,c)|+\sum_{c\ne c'}d(c,c')\,|j(t;c,c')|\Bigr)dt,
\]
\[
\langle F,v\rangle=\int_0^1\Bigl(\sum_c\partial_tF(t,c)\varphi(t,c)+\sum_{c\ne c'}(F(t,c')-F(t,c))\,j(t;c,c')\Bigr)dt
\]
for Lipschitz functions \(F\). So \(|\langle F,v\rangle|\le\mathrm{Lip}(F)\,|v|\).

**Theorem 10.** There are a function \(f:C\to\mathbb R\) with \(\mathrm{Lip}(f)\le1\), a flow \(v\) on \([0,1]\times C\) with \(|v|=1\) and \(\langle f,v\rangle=\frac12\), and sets \(W_k^s\subset[0,1]\), \(k=1,\dots,N\), \(s=1,\dots,S\), which are finite unions of intervals of length \(Lr_k\), such that the following holds.

(i) For every \(k\) the sets \(W_k^1,\dots,W_k^S\) form a partition of \([0,1]\), up to finitely many points. So for the uniform probability \(\mathbb P\) on \(\{1,\dots,S\}\) we have \(\mathbb P\{s:t\in W_k^s\}=1/S\) for almost all \(t\).

(ii) For every \(s\) let \(v_s\) be the part of \(v\) in the windows of \(s\), that is, the flow that consists of those jumps of \(v\) from \((t,c)\) to \((t,c')\) for which \(t\in W_k^s\), where \(k\) is the digit in which \(c\) and \(c'\) differ (in \(v\) there are only jumps that change exactly one digit). Then for every Lipschitz function \(F\) on \([0,1]\times C\)
\[
\bigl|\langle F,v\rangle-S\,\langle F,v_s\rangle\bigr|\le\frac{2SL}{\sqrt N}\,\mathrm{Lip}(F).
\]

(iii) Let \(\tau\ge0\) and \(1\le s\le S\), and let \(F\) be a Lipschitz function on \([0,1]\times C\) with \(|F(t,c)-F(t,c')|\le\tau r_k\) for all \(k\), all \(t\in W_k^s\) and all \(c,c'\in C\) which differ exactly in the digit \(k\). Then \(|\langle F,v\rangle|\le\tau+\dfrac{2SL}{\sqrt N}\,\mathrm{Lip}(F)\).

In words: \(f\) is \(1\)-Lipschitz and is seen by \(v\). At every time and at every scale \(k\) only the fraction \(1/S\) of all labels \(s\) forbids to follow \(f\). But for *every single* \(s\) a function \(F\) that respects the prohibitions of \(s\) up to \(\tau\) and is seen by \(v\) with \(\langle F,v\rangle\ge2\tau\) has \(\mathrm{Lip}(F)\ge\tau\sqrt N/(2SL)\). Here the label space and the probability \(1/S\) are fixed first, and \(N\), the number of scales, tends to infinity.

The statement that is refuted is the following one, with \(\delta=\langle f,v\rangle=\frac12\). It is the conclusion of Proposition 4.1 for strips, with the quantifiers of Part I: first the label space and \(\tau\), then \(\kappa\approx1/L\), then the number of generations.

> (∗) *Let \(S\ge2\) and \(0\le\tau<\frac1{16}\). There are \(\kappa>0\) and \(\Lambda<\infty\) such that for all integers \(L\ge1/\kappa\), \(R\ge\max(4,2L)\) and \(N\ge1\), and for the \(f\), \(v\), \(W_k^s\) of Theorem 10, there are functions \(F_1,\dots,F_S\) on \([0,1]\times C\) with \(\mathrm{Lip}(F_s)\le\Lambda\), with \(|F_s(t,c)-F_s(t,c')|\le\tau r_k\) if \(t\in W_k^s\) and \(c,c'\) differ exactly in the digit \(k\), and with \(\frac1S\sum_s\langle F_s,v\rangle\ge\frac\delta8\).*

By Theorem 10(iii) every single term satisfies \(\langle F_s,v\rangle\le\tau+2SL\Lambda/\sqrt N\), and this is less than \(\frac1{16}\) for \(N>\bigl(2SL\Lambda/(\frac1{16}-\tau)\bigr)^2\). So (∗) is false for all \(S,\tau,\kappa,\Lambda\).

*Proof.* Let \(f(c)=\frac12\sum_kr_kc_k\). If \(c,c'\) differ first in the digit \(k\), then \(|f(c)-f(c')|\le\frac12r_k(1+R^{-1}+R^{-2}+\dots)\le\frac23r_k\). So \(\mathrm{Lip}(f)\le1\).

*The flow \(v\).* For \(c\in C\) with \(c_k=0\) let \(c^{(k)}\) be the sequence \(c\) with the digit \(k\) changed to \(1\); then \(d(c,c^{(k)})=r_k\). Let \(g=2/N\). For all \(k\) and all \(c\) with \(c_k=0\) let \(v\) move mass from \(c\) to \(c^{(k)}\) with the rate \(g2^{-N}/r_k\), for all \(t\in[0,1]\); there is no flux along the strands. Then \(|v|=\sum_k2^{N-1}r_k\,g2^{-N}/r_k=Ng/2=1\), and \(\langle f,v\rangle=\sum_k2^{N-1}\frac{r_k}2\,g2^{-N}/r_k=\frac12\).

*The windows.* We have \(R^{-k}=SLr_k\). Divide \([0,1]\) into \(R^k\) periods of length \(R^{-k}\), and every period into \(S\) intervals of length \(Lr_k\). Let \(W_k^s\) be the union of the \(s\)-th intervals of all periods. This gives (i).

*Proof of (ii).* Fix \(s\). Let \(\zeta_k\) be the function on \([0,1]\) with \(\zeta_k(0)=0\) and \(\zeta_k'=\frac g{r_k}(1-S\mathbf 1_{W_k^s})\). The integral of \(\zeta_k'\) over every period is \(0\). So \(\zeta_k(1)=0\) and \(|\zeta_k|\le\frac g{r_k}R^{-k}=SLg\). Let \(\epsilon_k(c)=1\) if \(c_k=1\) and \(\epsilon_k(c)=-1\) if \(c_k=0\). Let \(\varphi_s(t,c)=2^{-N}\sum_k\epsilon_k(c)\zeta_k(t)\), and denote by \(\varphi_s\) also the flow which has this flux along the strands and no jumps. The jumps of the flow \(v-Sv_s\) bring to \((t,c)\) the net mass
\[
2^{-N}\sum_k\epsilon_k(c)\frac g{r_k}\bigl(1-S\mathbf 1_{W_k^s}(t)\bigr)=\partial_t\varphi_s(t,c)
\]
per unit of time, because \(v\) moves mass away from the points with \(c_k=0\) and to the points with \(c_k=1\). So for every Lipschitz function \(F\)
\[
\langle F,v-Sv_s\rangle+\langle F,\varphi_s\rangle=\int_0^1\sum_c\bigl(F\,\partial_t\varphi_s+\partial_tF\,\varphi_s\bigr)dt=\sum_c\bigl[F(t,c)\varphi_s(t,c)\bigr]_{t=0}^{t=1}=0 .
\]
The functions \(\epsilon_1,\dots,\epsilon_N\) are orthonormal in \(L^2(C)\) with respect to the uniform probability. So \(\sum_c|\varphi_s(t,c)|\le(\sum_k\zeta_k(t)^2)^{1/2}\le SLg\sqrt N=2SL/\sqrt N\) for all \(t\), and
\[
|\langle F,v\rangle-S\langle F,v_s\rangle|=|\langle F,\varphi_s\rangle|\le\mathrm{Lip}(F)\,|\varphi_s|\le\frac{2SL}{\sqrt N}\,\mathrm{Lip}(F).
\]

*Proof of (iii).* The set \(W_k^s\) has measure \(1/S\), so \(\sum_k2^{N-1}r_k\cdot\frac{g2^{-N}}{r_k}\cdot\frac1S=\frac1S\) is the total mass \(|v_s|\), and the assumption on \(F\) gives \(|\langle F,v_s\rangle|\le\tau|v_s|=\tau/S\). Now use (ii). \(\square\)

*Comparison with Part I (explanation, not used).* The parameters \(L\) and \(R\) are only needed for this comparison. Points of \(C\) at a distance less than \(r_k\) have the first \(k\) digits in common, so \(f\) varies by at most \(r_{k+1}\) on them. If two points of \(C\) differ in one of the first \(k\) digits, then the distance of their images \(\sum_jr_jc_j\) in \(\mathbb R\) is at least \(r_k\frac{R-2}{R-1}\ge\frac23r_k\). Hence in squares of \(\mathbb R^2\) of side \(\ell\in[Lr_{k+1},\frac12r_k]\) the function \(f\) varies by at most \(r_{k+1}\le\ell/L\) on the image of \([0,1]\times C\): it is flat there up to the slope \(1/L\), and at the smaller scale \(r_{k+1}\) it has a slope \(\frac12\). If \(R\ge2L\), this happens for every \(k\). So, with squares in place of nodes and \(\kappa\approx1/L\), every place and every \(k\) gives a start node of \(f\) with a side of about \(Lr_{k+1}\), and the windows \(W_{k+1}^s\) are unions of the \(t\)-projections of such squares. The set of the lost labels at such a start node is \(\{s\}\) with \(t\in W^s_{k+1}\); it has the probability \(1/S\).

*Remark (heuristic, not used).* In the problem the lost sets are not arbitrary: they come from Lipschitz functions \(f_j\) of other labels which are active only with a small probability at every place and scale. For such lost sets a configuration as in the example seems to be impossible: at the beginning and at the end of a window the function \(f_j\) has to change along some strands, and this is a slope which is seen by the flux along the strands. So a proof of this type (one label at a time) has to use more about the lost sets than their small probability, for instance that they are generated by functions with small activity.

---

## 12. What this does and does not settle

**Settled.**
* The vector-valued tree problem: for fixed dimension \(h\) of the values and fixed bound \(m\) on the number of children, *every* system of linear constraints on the increments gives a space with property (L), uniformly. For \(h=1\) this contains [P, Theorem 12] for trees with a bounded number of children, and it shows that the overshoot constant which is assumed there is not needed in this case. For \(h=1\), \(m=2\) it also contains [P, Theorem 21] (simple binary trees, for which there is no common overshoot constant). For \(h\ge2\) we found no source.
* Corollary 3 is the bounded counterpart of Pham's theorem on \(L^1_W\), with a different answer: for \(L^\infty_W\) there is no condition on \(W\). The two statements do not contradict each other by duality. Let \(W^\perp\) be the orthogonal complement of \(W\) in \(V_m\otimes\mathbb R^k\), and let the index \(0\) mean mean zero. The predual of \(L^\infty_W\) is \(L^1/L^1_{W^\perp,0}\), and \((L^1_W)^*=L^\infty/L^\infty_{W^\perp,0}\); in general these are not the spaces \(L^1_W\) and \(L^\infty_W\). The classical analogue is \(H^1\), which contains complemented copies of \(\ell_2\) and so fails the DPP, while \(H^\infty\) and its predual \(L^1/H^1_0\) have it (Bourgain; quoted from the introduction of [P]).
* As an example with a geometric meaning, Lipschitz functions on Sierpiński gaskets of any dimension (Corollary 4). There the "gradient" is a vector in \(\mathbb R^n\) and all the constraints of a gradient field are present, but the cells meet only in vertices. I do not know a proof that \(\mathrm{Lip}_0(K)\) is not isomorphic to \(\ell_\infty\). If it were, then the statement on \(\mathrm{Lip}_0(K)\) and its duals would be trivial. (The audit of the first version found numerical evidence against such an isomorphism: the absolute projection constants of the spaces \(\mathrm{Lip}(V_k)\), \(n=2\), with the path metric, which is uniformly equivalent to the Euclidean one, grow from \(1.33\) to \(2.96\) for \(k=0,\dots,4\).)
* For \(\mathrm{Lip}_0(\mathbb R^d)\) itself, restrictions for certain possible counterexamples: \(C\)-complemented copies of \(\ell_2^n\) in \(\mathrm{Lip}_0\) of a grid need at least \(\exp(c_dn/C^2)\) dyadic scales (Corollary 7, Remark 1), and an operator \(u\) into a Hilbert space with \(\|u(f_i)\|\ge\delta\) for the first \(n_F(k)\) members of an \(F\)-null sequence needs \(N\ge D^{-1}\exp(k\delta^2/(C_0\|u\|)^2)\) (Corollary 9). For operators into other super-reflexive spaces only Corollary 8 is proved, under its hypothesis on \((f_i)\). These are restrictions, not a proof that there is no counterexample: all bounds of Part II tend to infinity with the number of scales.
* The proof of Theorem 1 cannot be transferred to \(\mathbb R^2\) by replacing the tree by a grid and keeping only the information that the lost sets have small probability (Theorem 10).

**Not settled.** Bourgain's question for \(C^{(1)}(\mathbb T^d)\), \(d\ge2\), and the DPP of \(\mathrm{Lip}_0(\mathbb R^d)\) or \(\mathrm{Lip}_0(\mathbb Z^d)\), \(d\ge2\), remain open. Nothing in this text decides a case of that question. It is also not decided here whether \(\mathcal F(\mathbb R^2)\) has finite cotype, whether \(\mathrm{Lip}_0(\mathbb R^2)\) contains uniformly complemented copies of \(\ell_2^n\), or whether every operator from \(\mathrm{Lip}_0(\mathbb R^2)\) into \(\ell_2\) is completely continuous. (*Added on 31 December 2026:* \(\mathrm{Lip}_0(\mathbb R^2)\) contains no uniformly complemented copies of \(\ell_2^n\), and every operator from it into \(\ell_2\) maps *uniformly* weakly null sequences to norm null sequences; see `NOTE-PLANE-UNIFORM-MODULI.md`, Theorem P and Corollary P⁺. The other two questions stay open.) (*Second addition, 31 December 2026:* \(C^{(1)}(\mathbb T^2)^{**}\), \(\mathrm{Lip}_0(\mathbb R^2)\) and \(\mathrm{Lip}_0(\mathbb Z^2)\) have the DPP, and so every operator from \(\mathrm{Lip}_0(\mathbb R^2)\) into \(\ell_2\) is completely continuous; see `NOTE-DUNFORD-PETTIS-PLANE.md`, Theorem Q and Corollary Q. The cotype and all cases with \(d\ge3\) stay open.)

## 13. What is due to others, and what is new

**The question and Part I.**
* The question is due to J. Bourgain (1984); it is quoted here from the sheet of P035 in this collection.
* Property (L), Proposition 2.1, Lemma 2.2, Lemma 2.3 (with \(3/4\)), and the idea to test with a transform \(\Phi_J\) of randomly chosen labels, one from each group, are from the paper [P], *A betting argument for the Dunford–Pettis property* (`papers/p035-betting-dunford-pettis.tex` in this collection). The betting strategy of [P] itself is not used here; it is replaced by the duality of Section 5 and the chasing lemma.
* The DPP of \(\mathcal F(K)\) in Corollary 4 is a special case of F. Mason, arXiv:2609.28842v1, Corollary 2: \(\mathcal F(M)\) has the DPP for every non-empty \(M\subset\mathbb R^d\). I know no source for property (L) and the DPP of \(\mathrm{Lip}_0(K)\) and its duals.
* The DPP of the predual \(L^1(\Omega;\mathbb R^k)/(L^\infty_W)_\perp\) alone, in Corollary 3, also follows from J. Bourgain, Studia Math. 77 (1984), 245–253, Proposition 2. This was found by the auditor of the first version; the argument is in Section 7 of `AUDIT-TREES-AND-SCALES-A.md`. (The author of this text has not read Bourgain's paper; the auditor has.) I know no source for \(L^\infty_W\) and its duals.
* The theorem on \(L^1_W\) is due to J. Pham, *The Dunford–Pettis property and complemented Hilbert subspaces of Sobolev martingale spaces*, arXiv:2611.29017v1, Theorem 5.2; the definition of \(L^1_W\) is Definition 2.1 there. I have read this paper. It is only used for comparison.
* The proof in Appendix A is taken from Section 8 of `AUDIT-TREES-AND-SCALES-A.md`.

**Part II: what was known.** The following sources were read at the places that are quoted.
* *The problem.* Whether \(\mathcal F(\mathbb R^2)\) has finite cotype is a problem of Bourgain, and it is open: [N, Question 7], [ANN, Section 1.5], [GG, Section 5], [DKOS, introduction]; [MN, introduction] mentions the question for cotype 2. By the Maurey–Pisier theorem it is the question whether the spaces \(\ell_\infty^n\), \(n\in\mathbb N\), do not embed uniformly into \(\mathcal F(\mathbb R^2)\) (see [ANN, Section 1.5]); it would suffice to treat square grids in the plane [DKOS, introduction].
* *Unbounded cotype constants.* By a theorem of Bourgain (Israel J. Math. 56 (1986), 222–230, Appendix; quoted here from [GORY, Section 1.3] and [DKOS, introduction]) the spaces \(\mathcal F(\{0,1\}^n)\) over the Hamming cubes contain \(\ell_\infty^{d_n}\) uniformly, with \(d_n\to\infty\). So there is no bound for the cotype 2 constant which holds for all finite metric spaces. Remark 5 is a quantitative form in terms of \(D\).
* *Qualitative results.* \(\mathcal F(M)\) is weakly sequentially complete for \(M\subset\mathbb R^d\), so it does not contain \(c_0\) [CDW, Theorem 3]; this gives no information on the spaces \(\ell_\infty^n\).
* *Embeddings into \(L_1\).* By Kislyakov (1975; quoted here from [NS] and [CDW]) and by [NS, Theorem 1.1] \(\mathcal F(\mathbb R^2)\) does not embed into \(L_1\). The \(L_1\)-distortion of \(\mathcal F(\{0,\dots,n\}^2)\) is of the exact order \(\log n\) [GO, Theorem 1.1]. So the bound \(\sqrt{\log\log m}\) cannot be obtained from embeddings into \(L_1\), and it does not give a new bound for the \(L_1\)-distortion.
* *Upper bounds for \(n\) in "\(\ell_\infty^n\subset\mathcal F(M)\)".* If \(\ell_\infty^n\) embeds into \(\mathcal F(M)\) with distortion \(O(1)\), then \(n=O(\log|M|)\) [GORY, Section 1.3]. For the grid \(\{0,\dots,m\}^d\) this is \(n=O(\log m)\).
* *Finite cotype for other metric spaces.* \(\mathcal F(M)\) has cotype 2 with a uniform constant for diamond graphs [DKOS, abstract] and for Laakso graphs [DJKOS, Theorem 1.1]. Laakso graphs are uniformly doubling (a proof with \(D\le180\) is in `AUDIT-TREES-AND-SCALES-B.md`, finding 7) and have arbitrarily many scales, so for them Corollary 6 is not optimal. For all metric spaces \((M,\rho)\) and \(0<\alpha<1\) the space \(\mathcal F(M,\rho^\alpha)\) has cotype \(q\) for \(q>2/(1-\alpha)\) with a constant that depends only on \(\alpha\) and \(q\) [CL, Proposition 2.1]. *Added later on 30 December 2026:* for diamond graphs and Laakso graphs \(\mathcal F(M)\) is even a GT space of cotype 2 with absolute constants, and for further recursive families of graphs it is one with constants that do not depend on the level, see `NOTE-TREES-WITH-LINEAR-CONDITIONS.md`, Corollary 3.
* *Tools.* Chaining, McShane's extension, the characterization of GT spaces of cotype 2 [Pi1, Proposition 1.11], and Pisier's theorem that super-reflexive spaces have type \(p\) for some \(p>1\) (used only for the example in Corollary 8).

**Part II: what is new, as far as I know.** The bound \(C\sqrt{\log(DN)}\) in Theorem 5 and in Corollaries 6 to 9, that is, the dependence on the *logarithm* of the number of scales. For grids: \(\sqrt{\log\log m}\) in place of the trivial \(\sqrt{\log m}\) for the cotype 2 constant, and \(\log\log m\) in place of \(\log m\) for the dimension of copies of \(\ell_\infty^n\) in \(\mathcal F(\{0,\dots,m\}^d)\) and of complemented copies of \(\ell_2^n\) in \(\mathrm{Lip}_0(\{0,\dots,m\}^d)\). I found none of these bounds, and nothing that contradicts them, in a search on 30 December 2026 (arXiv and general web search; free spaces of doubling spaces, of grids and of finite-dimensional spaces, cotype, papers of 2025 and 2026). Such a search cannot exclude that a source exists. The bounds do not answer Bourgain's question.

**Further literature** (named by the second auditor, who read these papers at the quoted places). S. Ostrovska and M. I. Ostrovskii, arXiv:2112.02689v1, Corollary 3.5: the free space of the plane \(n\times n\) grid does not contain \(\ell_\infty^5\) isometrically. S. Hamad, hexagon:2612.01241v3, Theorem 1.3 and Corollary 5.1: \(\ell_\infty^n\) is \((1+\epsilon)\)-complemented in \(\mathcal F(X)\) if \(\dim X\ge2^{n-1}-n+1\); the question for \(\mathcal F(\mathbb R^2)\) stays open. S. Hamad, hexagon:2612.05193v1, Theorems 1 and 3: \(\mathcal F(X)\) has the DPP if \(X\) embeds into an \(\ell_1\)-sum of finite-dimensional spaces, while \(\mathcal F(L_1[0,1])\) and \(\mathcal F(c_0)\) contain complemented copies of \(\ell_2\); so \(\mathrm{Lip}_0(X)\) fails the DPP for \(X=L_1[0,1]\) and \(X=c_0\), and a proof for \(\mathrm{Lip}_0(\mathbb R^d)\) would have to use the finite dimension. T. Kania and J. Kąkol, arXiv:2610.36194v1, Theorem A: \(\mathrm{Lip}_0(M)\) is not isomorphic to \(\ell_\infty\) if the separable space \(M\) contains a bi-Lipschitz copy of \(C\times K'\), where \(C\subset\mathbb R\) is closed with positive measure and \(K'\) contains a Cantor set. J. Pham, arXiv:2612.15855v1, Theorem 1.1: \(W^{1,1}(\mathbb T^n)\) contains a complemented copy of \(\ell_2\) if and only if \(n\ge4\). S. Kwapień and A. Pełczyński, Math. Nachr. 94 (1980), 303–340 (as quoted by S. V. Kislyakov, ESI preprint 711 (1999), Section 9): every translation-invariant operator \(L^2(\mathbb T^l)\to C^{(k)}(\mathbb T^l)\) has a \(1\)-summing adjoint; this is a qualitative relative of Remark 4.

**Part III.** I know no source for Theorem 10. It is only an obstruction for one method.

**Standard tools** used without reference: Helly's theorem, the minimax theorem, the principle of local reflexivity, Goldstine's theorem, Fatou's lemma on \(2^{\mathbb N}\).

**References for Part II.**
* [ANN] A. Andoni, A. Naor, O. Neiman, *Snowflake universality of Wasserstein spaces*, arXiv:1509.08677v1.
* [CDW] M. Cúth, M. Doucha, P. Wojtaszczyk, *On the structure of Lipschitz-free spaces*, Proc. Amer. Math. Soc. 144 (2016), 3833–3846, arXiv:1505.07209v4.
* [CL] L. Cheng, C. Liu, *A coarsely and uniformly universal Banach space with finite cotype*, arXiv:2612.09743v1.
* [DJKOS] S. J. Dilworth, W. B. Johnson, D. Kutzarova, M. Ostrovskii, T. Speckhofer, *Transportation cost spaces on Laakso graphs have uniform cotype 2*, arXiv:2612.21110v1.
* [DKOS] S. Dilworth, D. Kutzarova, M. Ostrovskii, T. Speckhofer, *Quotients of \(L_1\) by subsequences of the Haar system have cotype 2*, arXiv:2609.31542v1.
* [GG] L. C. García-Lirola, G. Grelier, *Lipschitz-free spaces, ultraproducts, and finite representability of metric spaces*, arXiv:2207.06108v2.
* [GO] C. Gartland, M. Ostrovskii, *Lower estimates for \(L_1\)-distortion of transportation cost spaces*, arXiv:2602.14852v1.
* [GORY] C. Gartland, M. Ostrovskii, Y. Rabani, R. Young, *\(L_1\)-distortion of earth mover distances and transportation cost spaces on high dimensional grids*, arXiv:2602.19434v2.
* [MN] M. Mendel, A. Naor, *Metric cotype*, Ann. of Math. 168 (2008), 247–298.
* [N] A. Naor, *Metric dimension reduction: a snapshot of the Ribe program*, arXiv:1809.02376v1.
* [NS] A. Naor, G. Schechtman, *Planar earthmover is not in \(L_1\)*, arXiv:cs/0509074v1.
* [Pi1] G. Pisier, *Counterexamples to a conjecture of Grothendieck*, Acta Math. 151 (1983), 181–208 (read in an OCR text, Section 1).
* [Pi2] G. Pisier, *On a question of Niels Grønbaek*, arXiv:math/9908049v1.

---

## Appendix A. The equivalence in Section 0

The proof below is taken, with small changes, from Section 8 of `AUDIT-TREES-AND-SCALES-A.md`; like this text, that report was written by an AI system. (The sheet of P035 refers to another proof, which uses a decomposition of the dual space that Bourgain announced; it is AI-generated, too, and has not been refereed.) Nothing in Parts I to III depends on this appendix.

Let \(X=W^{1,\infty}(\mathbb T^d)\) be the space of the \(\mathbb K\)-valued Lipschitz functions on \(\mathbb T^d\) with the norm \(\max(\|f\|_\infty,\||\nabla f|\|_\infty)\), and let \(C^{(1)}=C^{(1)}(\mathbb T^d)\) be its closed subspace of continuously differentiable functions.

**Proposition A.** The following are equivalent: (a) \((C^{(1)})^{**}\) has the DPP; (b) \(X\) has the DPP; (c) \(X\) has property (L).

*Proof.* By \(f\mapsto(f,\nabla f)\) the space \(X\) is a weak* closed subspace of \(L^\infty(\mathbb T^d;\mathbb K^{1+d})\) with a suitable norm; so \(X=Z^*\) for a Banach space \(Z\). Let \(\sigma_j\) be the convolution with a smooth probability density with support in the ball of radius \(1/j\) around \(0\). Then \(\sigma_j\) maps \(X\) into \(C^{(1)}\), \(\|\sigma_j\|\le1\), \(\sigma_jf\to f\) in norm for \(f\in C^{(1)}\), and \(\sigma_jf\to f\) weak* for \(f\in X\). We use that the DPP passes to complemented subspaces and to finite direct sums.

(a) implies (b). Let \(\mathfrak U\) be a free ultrafilter on \(\mathbb N\). Let \(\alpha:X\to(C^{(1)})^{**}\), \(\alpha f=\text{w*-}\lim_{j\to\mathfrak U}\sigma_jf\), and let \(\beta:(C^{(1)})^{**}\to X^{**}\to X\) be the bidual of the inclusion, followed by the restriction of functionals on \(X^*\) to \(Z\subset X^*\). Then \(\beta\alpha f=\text{w*-}\lim_{j\to\mathfrak U}\sigma_jf=f\). So \(X\) is isomorphic to a complemented subspace of \((C^{(1)})^{**}\).

(b) implies (c). *Step 1: \(\ell_\infty(X)\) has the DPP.* Let \(B\) be the closed unit ball of \(\mathbb R^d\). For \(g\in\mathrm{Lip}_0(B)\) and \(z\in\mathbb R^d\) let \(Eg(z)=\min(1,(2-|z|)^+)\,g(z/\max(1,|z|))\). Then \(Eg=g\) on \(B\), \(Eg(z)=0\) for \(|z|\ge2\), and \(\mathrm{Lip}(Eg)\le2\,\mathrm{Lip}(g)\), because \(|g|\le\mathrm{Lip}(g)\) on \(B\). Choose points \(x_j\in\mathbb T^d\) and radii \(\varrho_j\in(0,\frac1{10})\), \(j\in\mathbb N\), such that the balls \(B(x_j,2\varrho_j)\) are disjoint (\(\mathbb T^d=\mathbb R^d/\mathbb Z^d\)). Let
\[
A_1:\ell_\infty(\mathrm{Lip}_0(B))\to X,\quad A_1\bigl((g_j)_j\bigr)(x)=\sum_j\varrho_j\,(Eg_j)\bigl((x-x_j)/\varrho_j\bigr);\qquad
B_1:X\to\ell_\infty(\mathrm{Lip}_0(B)),\quad(B_1f)_j(z)=\varrho_j^{-1}\bigl(f(x_j+\varrho_jz)-f(x_j)\bigr).
\]
A function which is a sum of \(\Lambda\)-Lipschitz functions with disjoint supports is \(\Lambda\)-Lipschitz, since a shortest path from one of the disjoint balls to another one leaves the first ball, at a zero of the first function, before it enters the second ball for the last time, at a zero of the second function. So \(A_1\) and \(B_1\) are bounded, and \(B_1A_1=\mathrm{id}\). Next let \((\phi_i)_{i\le M}\) be a Lipschitz partition of unity on \(\mathbb T^d\) such that the support of \(\phi_i\) lies in the interior of a ball \(B_i\) that is isometric to a multiple of \(B\). The maps \(f\mapsto(f|_{B_i})_{i\le M}\) and \((g_i)_{i\le M}\mapsto\sum_i\phi_ig_i\) (with \(\phi_ig_i=0\) outside of \(B_i\)) show that \(X\) is isomorphic to a complemented subspace of \((\mathrm{Lip}_0(B)\oplus\mathbb K)^M\), because \(\mathrm{Lip}(B_i)\) is isomorphic to \(\mathrm{Lip}_0(B)\oplus\mathbb K\) by \(f\mapsto(f-f(z_i),f(z_i))\), \(z_i\) the centre of \(B_i\). We apply these maps in every coordinate: \(\ell_\infty(X)\) is isomorphic to a complemented subspace of \((\ell_\infty(\mathrm{Lip}_0(B))\oplus\ell_\infty)^M\), and hence, by means of \(A_1\) and \(B_1\), of \((X\oplus\ell_\infty)^M\). This space has the DPP.

*Step 2: \(X\) has (L).* Suppose that for some \(F=(\mathfrak F_r)\), \(G=(\mathfrak G_r)\) and \(\delta>0\) there are \((F,G,\delta)\)-systems \((x_i^N)_{i\le N}\), \((y_i^N)_{i\le N}\) in \(X\) for all \(N\). Let \(x_i=(x_i^N)_{N}\in\ell_\infty(X)\) with \(x_i^N=0\) for \(N<i\), and let \(y_i\in\ell_\infty(X)^*\) be the functional \(\langle(z^N)_N,y_i\rangle=\lim_{N\to\mathfrak U}\langle z^N,y_i^N\rangle\) (the terms with \(N<i\) do not matter). These elements lie in the unit balls. We regard \(\ell_\infty(X)\) as a subspace of \(\ell_\infty(\mathbb N\times B_{X^*})=C(\mathcal K)\), where \(\mathcal K\) is the Stone–Čech compactification of the discrete set \(\mathbb N\times B_{X^*}\). Let \(\omega\in\mathcal K\), and let \(A\) be a finite subset of \(\{i:|x_i(\omega)|>1/r\}\). By density there is \((N,u)\) with \(|\langle x_i^N,u\rangle|>1/r\) for all \(i\in A\), so \(A\in\mathfrak F_r\). Since \(\mathfrak F_r\) is admissible, \(\{i:|x_i(\omega)|>1/r\}\) is finite for every \(r\). So \(x_i\to0\) pointwise on \(\mathcal K\), and hence weakly. Let \(w\) be in the unit ball of \(\ell_\infty(X)^{**}\), and let \(A\) be a finite subset of \(\{i:|\langle w,y_i\rangle|>1/r\}\). By Goldstine's theorem there is \(z=(z^N)_N\) in the unit ball of \(\ell_\infty(X)\) with \(|\langle z,y_i\rangle|>1/r\) for \(i\in A\). So there is \(N\ge\max A\) with \(|\langle z^N,y_i^N\rangle|>1/r\) for \(i\in A\), and \(A\in\mathfrak G_r\). As before \(\langle w,y_i\rangle\to0\), so \(y_i\to0\) weakly. But \(|\langle x_i,y_i\rangle|=\lim_{N\to\mathfrak U}|\langle x_i^N,y_i^N\rangle|\ge\delta\) for all \(i\). This contradicts Step 1.

(c) implies (a). Let \((x_i)_{i\le N}\), \((y_i)_{i\le N}\) be an \((F,G,\delta)\)-system in \(C^{(1)}\). For large \(j\) the elements \(x_i\in X\) and \(\sigma_j^*y_i\in X^*\) form an \((F,G,\delta/2)\)-system in \(X\): functionals \(u\in B_{X^*}\) restrict to elements of \(B_{(C^{(1)})^*}\); for \(w\in B_{X^{**}}\) we have \(\langle w,\sigma_j^*y_i\rangle=\langle\sigma_j^{**}w,y_i\rangle\) with \(\sigma_j^{**}w\in B_{(C^{(1)})^{**}}\); and \(\langle x_i,\sigma_j^*y_i\rangle=\langle\sigma_jx_i,y_i\rangle\to\langle x_i,y_i\rangle\). So \(C^{(1)}\) has (L), and \((C^{(1)})^{**}\) has the DPP by Proposition 2.1(ii). \(\square\)
