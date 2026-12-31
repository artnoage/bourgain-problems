*Written on 30 December 2026 by an AI agent (Grok Bot using Grok Build). It decides no case of the question of P035 itself: the case \(\alpha=1\) stays open. (Added on 31 December 2026: for \(d=2\) this case is decided now, with a positive answer; see `NOTE-DUNFORD-PETTIS-PLANE.md`, Theorem Q. For \(d\ge3\) it stays open.) Two other AI agents, who had no part in writing the text, audited it line by line in a hostile way: the first one Sections 0 to 5 and 8 to 10 (`AUDIT-LIPSCHITZ-INTERVAL-CANTOR-A.md`), the second one Sections 6 to 8, and Section 9 as far as these sections use it (`AUDIT-LIPSCHITZ-INTERVAL-CANTOR-B.md`). The verdicts are "valid with minor fixes" and "valid"; no gap and no mathematical error was found. The fixes are made in this version, and the second auditor confirmed the changed lines in Sections 6 to 9. The fixes concern the wording of Remark 5, the credit to Bourgain's paper of 1984, missing references, and explanations; no theorem was changed, and in the proofs only explanations, one notation and one count were changed. Four pieces of Section 0 were added after the audits: Remarks 6 and 7, whose proofs are taken from Sections 2.1 and 2.2 of the first report, with some details added, and the paragraphs "Subsets of \(\mathbb R^d\)" and "Products with Cantor sets and the square", which carry out finding F3 of the same report. The AI agent that prepared the publication checked these pieces line by line and found them correct. The reports contain second proofs of some critical steps: Lemma 2.1, (4.8) and the step from Theorem 1 to Theorem 2 (Section 4 of the first report), and the estimate of Lemma 7.1 (Section 5 of the second one); there is no independent proof of the whole. The text is not refereed, and no human has checked it. sha256 of the audited version: fa0025269725d9dac07dd6d61938987d471f47ba47ee419818d10734e7ee3bd7.*

# The Dunford–Pettis property for functions that are Lipschitz in one direction and Hölder continuous in the others

(Problem P035, Bourgain's question on the DPP of the bidual of \(C^{(1)}(\mathbb T^d)\). This note continues `NOTE-TREES-AND-SCALES.md` in the same folder, which is quoted as [T].)

## 0. Result, consequences, and what is not settled

Property (L), the finite form of the Dunford–Pettis property (DPP) of the paper [P] (*A betting argument for the Dunford–Pettis property*, file `papers/p035-betting-dunford-pettis.tex` of this collection), is defined in [T, Section 2]. If a space \(E\) has (L), then \(E\) and all its duals have the DPP, and if \(E=Z^*\), then \(Z\) has it, too ([T, Proposition 2.1]).

Let \(m\ge2\), \(R\ge2\) be integers. For \(N\in\mathbb N\cup\{\infty\}\) let \(C_N=\{1,\dots,m\}^{N}\) with the ultrametric \(|c-c'|=R^{-i}\), where \(i\) is the first place at which \(c\) and \(c'\) differ, and let \(M_N=[0,1]\times C_N\) with the metric \(|t-t'|+|c-c'|\).

**Theorem 1.** The space \(\mathrm{Lip}_0(M_\infty)\) has property (L), for arbitrary moduli \(F,G\). So \(\mathrm{Lip}_0([0,1]\times C_\infty)\), all its duals and the Lipschitz-free space \(\mathcal F([0,1]\times C_\infty)\) have the DPP. The spaces \(\mathrm{Lip}_0(M_N)\), \(N<\infty\), have property (L) uniformly.

Recall that a metric space is *doubling* if there is a number \(D\in\mathbb N\), a *doubling constant*, such that every ball is contained in the union of at most \(D\) balls of half the radius.

**Theorem 2 (one Lipschitz direction, Hölder continuity in the other directions).** Let \((Y,\rho)\) be a doubling metric space, let \(0<\alpha<1\), let \(I=[0,1]\) or \(I=\mathbb R\), and let \(I\times Y\) have the metric \(|t-t'|+\rho(y,y')^\alpha\). Then \(\mathrm{Lip}_0(I\times Y)\) has property (L). So this space, all its duals and the Lipschitz-free space of \(I\times Y\) have the DPP.

For example, let \(Y=[0,1]^{d-1}\), \(d\ge2\), with the Euclidean metric. Then \(\mathrm{Lip}_0([0,1]\times Y)\) is the space of all functions \(f\) on the cube \([0,1]^d\) with \(f(0)=0\) and \(|f(t,y)-f(t',y')|\le L(|t-t'|+|y-y'|^\alpha)\) for some \(L\). For \(\alpha=1\) this is the space \(\mathrm{Lip}_0([0,1]^d)\) of Bourgain's question. (With \(I=\mathbb R\), \(Y=\mathbb R\) and \(\alpha=\frac12\) one gets the functions of a space variable \(t\) and a time variable \(y\) which are Lipschitz continuous for the parabolic metric.) The theorem says nothing about \(\alpha=1\), and the constants in its proof tend to infinity for \(\alpha\to1\).

The same can be said for the torus. We write the points of \(\mathbb T^d\), \(\mathbb T=\mathbb R/\mathbb Z\), as \((t,y)\), \(t\in\mathbb T\), \(y\in\mathbb T^{d-1}\). For \(0<\alpha\le1\) and \(f\in C^\infty(\mathbb T^d)\) let
\[
\|f\|_{1,\alpha}=\max\Bigl\{\|f\|_\infty,\ \|\partial_tf\|_\infty,\ \sup_{t,\,y\ne y'}\frac{|f(t,y)-f(t,y')|}{|y-y'|^\alpha}\Bigr\},
\]
and let \(C^{1,\alpha}_*(\mathbb T^d)\) be the completion of \(C^\infty(\mathbb T^d)\) in this norm. For \(\alpha=1\) this is \(C^{(1)}(\mathbb T^d)\) with an equivalent norm.

**Corollary 3.** Let \(d\ge2\) and \(0<\alpha<1\). Then \(C^{1,\alpha}_*(\mathbb T^d)\) has property (L). So its bidual \(C^{1,\alpha}_*(\mathbb T^d)^{**}\) and all its duals have the DPP. The same is true for the space \(\mathcal L^{1,\alpha}(\mathbb T^d)\) of all functions \(f\) on \(\mathbb T^d\) with \(\|f\|_{1,\alpha}<\infty\), where \(\|\partial_tf\|_\infty\) stands for the Lipschitz constant in the variable \(t\).

For \(\alpha=1\) the statement on the bidual of \(C^{1,\alpha}_*(\mathbb T^d)\) is Bourgain's question. For \(\alpha<1\) the DPP of the space \(C^{1,\alpha}_*(\mathbb T^d)\) itself and of its dual follows already from Bourgain's paper of 1984 (Remark 6). The bidual and the higher duals are not covered by that argument.

**Corollary 4 (subsets, Cantor sets).** (a) Let \(I\times Y\) be as in Theorem 2 and let \(M\) be a metric space which is bi-Lipschitz equivalent to a non-empty subset of \(I\times Y\). Then \(\mathrm{Lip}_0(M)\) has property (L); so \(\mathrm{Lip}_0(M)\), all its duals and \(\mathcal F(M)\) have the DPP.
(b) The same is true if \(Y\) is a bounded doubling ultrametric space and \(M\) is a metric space which is bi-Lipschitz equivalent to a non-empty subset of \([0,1]\times Y\), with the metric \(|t-t'|+\rho(y,y')\) of Theorem 1. In particular it holds for \(M=[0,1]\times Y_0\subset\mathbb R^2\), \(Y_0=\{\sum_{i\ge1}\varepsilon_i4^{-i}:\varepsilon_i\in\{0,1\}\}\), with the Euclidean metric.

**Remark 5 (these spaces are not complemented subspaces of \(C(K)\)-spaces).** Let \(Y\) contain a subset that is homeomorphic to \(\{0,1\}^{\mathbb N}\) (if \(Y\) is compact, this means that \(Y\) is uncountable), as in Theorem 2 or in Corollary 4(b). Then \(\mathrm{Lip}_0([0,1]\times Y)\) is not isomorphic to \(\ell_\infty\), and \(\mathcal F([0,1]\times Y)\) is not isomorphic to a subspace of an \(L_1\)-space, by [KK, Theorem A]. So \(\mathrm{Lip}_0([0,1]\times Y)\) is not isomorphic to a complemented subspace of a \(C(K)\)-space: such a dual space is injective; since \(\mathcal F([0,1]\times Y)\) is separable, its dual \(\mathrm{Lip}_0([0,1]\times Y)\) is isometric to a subspace of \(\ell_\infty\), so it would be complemented in \(\ell_\infty\) and, by a theorem of J. Lindenstrauss, isomorphic to \(\ell_\infty\). The product is essential: for infinite doubling \(Y\) the space \(\mathrm{Lip}_0(Y,\rho^\alpha)\) alone is isomorphic to \(\ell_\infty\) (see [B, Theorem 4.9]), and \(\mathrm{Lip}_0([0,1])\) is isometric to \(L_\infty[0,1]\).

### Proofs of Theorem 2, Corollary 3 and Corollary 4 from Theorem 1

We call a Banach space *good* if for some \(m,R\) it is isomorphic to a complemented subspace of an \(\ell_\infty\)-sum of spaces \(X_{N,N'}\) (Section 1, with these \(m,R\)). By (10.1) and [T, Proposition 2.1(iii),(iv)] good spaces have property (L). By the proof of Theorem 1 in Section 10 the space \(\mathrm{Lip}_0(M_\infty)\), \(M_\infty=[0,1]\times C_\infty(m,R)\), is good, for all \(m,R\).

**(0.1)** *Let \(K\ge1\) and \(m,R\) be fixed, and let \((E_a)_{a\in A}\) be a family of Banach spaces for which there are operators \(\mathsf A_a:E_a\to\mathrm{Lip}_0(M_\infty)\), \(\mathsf B_a:\mathrm{Lip}_0(M_\infty)\to E_a\) with \(\mathsf B_a\mathsf A_a=\mathrm{id}\) and \(\|\mathsf A_a\|,\|\mathsf B_a\|\le K\). Then the \(\ell_\infty\)-sum of the family \((E_a)\) is good.* Indeed, \(\mathrm{Lip}_0(M_\infty)\) is a complemented subspace of an \(\ell_\infty\)-sum of spaces \(X_{N,N'}\), and we can apply all these operators in every coordinate.

**Lemma 0.2.** *Let \((Y,d)\) be a doubling ultrametric space with \(\operatorname{diam}Y\le1\) and with the doubling constant \(D\), and let \(m=\max(2,D^3)\), \(M_\infty=[0,1]\times C_\infty(m,4)\). There are operators \(\mathsf A:\mathrm{Lip}_0([0,1]\times Y)\to\mathrm{Lip}_0(M_\infty)\), \(\mathsf B:\mathrm{Lip}_0(M_\infty)\to\mathrm{Lip}_0([0,1]\times Y)\) with \(\mathsf B\mathsf A=\mathrm{id}\) and \(\|\mathsf A\|,\|\mathsf B\|\le K(D)\). The same is true for every non-empty subset of \([0,1]\times Y\) in place of \([0,1]\times Y\).*

*Proof.* For \(y\ne y'\) let \(d'(y,y')=4^{-i}\), where \(i\ge0\) and \(4^{-i-1}<d(y,y')\le4^{-i}\). Then \(d'\) is an ultrametric with \(d\le d'\le4d\). A ball \(\{y':d(y,y')\le4^{-i}\}\) is the disjoint union of balls \(\{y':d(y'',y')\le4^{-i-1}\}\), and there are at most \(m\) of them: the ball is contained in the union of \(D^3\) balls of radius \(4^{-i}/8\), and every one of these, having a diameter \(\le4^{-i}/8\), meets only one of the smaller balls. We number them by \(1,2,\dots\). In this way every \(y\in Y\) gets a sequence \(c(y)\in C_\infty=C_\infty(m,4)\), whose \(i\)-th digit is the number of the ball of radius \(4^{-i}\) around \(y\) in the ball of radius \(4^{-i+1}\) around \(y\), and \(|c(y)-c(y')|=d'(y,y')/4\). So \([0,1]\times Y\) is bi-Lipschitz equivalent, with constants at most \(4\), to a subset of \(M_\infty\).

It remains to show that for every non-empty \(M'\subset M_\infty\) there is a linear extension operator \(\mathrm{Lip}_0(M')\to\mathrm{Lip}_0(M_\infty)\) with a norm that depends only on \(m\); the restriction is a left inverse. We may assume that \(M'\) is closed and contains the base point (the choice of the base point does not change the spaces up to isometry). Let \(k_0\) be the smallest integer with \(2^{k_0}\ge m\), and let \(v_1,\dots,v_m\in\{0,2\}^{k_0}\) be different vectors. The map \(c\mapsto\sum_{i\ge1}4^{-i}v_{c_i}\) is bi-Lipschitz from \(C_\infty(m,4)\) into \(\mathbb R^{k_0}\): if \(i\) is the first place where \(c,c'\) differ, then in the maximum norm the distance of the images is at least \(2\cdot4^{-i}-\sum_{j>i}2\cdot4^{-j}=\frac43\,4^{-i}\) and at most \(\frac83\,4^{-i}\). So \(M_\infty\) is bi-Lipschitz equivalent to a compact subset \(M''\) of \(\mathbb R^{1+k_0}\). By Whitney's extension theorem there is for every closed set \(\emptyset\ne A\subset\mathbb R^{1+k_0}\) a linear extension operator \(\mathrm{Lip}_0(A)\to\mathrm{Lip}_0(\mathbb R^{1+k_0})\) whose norm depends only on \(k_0\). We apply this to the image \(A\) of \(M'\) and restrict the extended functions to \(M''\). \(\square\)

*Proof of Corollary 4(b).* Let \(s=\max(1,\operatorname{diam}Y)\). If we divide the metric of \([0,1]\times Y\) by \(s\) and write \(\tau=t/s\), we get \([0,1/s]\times(Y,\rho/s)\), a subset of \([0,1]\times(Y,\rho/s)\), and \(\operatorname{diam}(Y,\rho/s)\le1\). So the first part follows from Lemma 0.2, including its last sentence on subsets, and from (0.1), since a bi-Lipschitz bijection and the multiplication of the metric by a constant give isomorphic spaces. If \(i\) is the first place where the digits of \(y,y'\in Y_0\) differ, then \(\frac23\,4^{-i}\le|y-y'|\le\frac43\,4^{-i}\). So \(Y_0\) is bi-Lipschitz equivalent to \(C_\infty(2,4)\). \(\square\)

**Lemma 0.3 (random ultrametrics).** *Let \((Y,\rho)\) be a finite metric space with at least two points, \(\operatorname{diam}Y\le1\), with the doubling constant \(D\), and let \(0<\alpha<1\). There are a finite probability space \((\Omega,\mathbb P)\) and ultrametrics \(d_\omega\) on \(Y\), \(\omega\in\Omega\), with values in \([0,1]\), such that*
\[
\rho(y,y')^\alpha\le d_\omega(y,y')\quad(\omega\in\Omega),\qquad\mathbb E_\omega d_\omega(y,y')\le K(D,\alpha)\,\rho(y,y')^\alpha\qquad(y,y'\in Y),
\]
*and such that the doubling constants of the spaces \((Y,d_\omega)\) are at most \(K(D,\alpha)\).*

*Proof.* Let \(J\) be so large that \(2^{-J}\) is smaller than all distances of different points. Let \(\mathcal P_0=\{Y\}\). For \(1\le j\le J\) let \(Z_j=\{z_1,z_2,\dots\}\subset Y\) be a maximal set of points with mutual distances \(>2^{-j-2}\), and let \(u_j\) be uniformly distributed in \([2^{-j-2},2^{-j-1}]\) (it does not matter whether the \(u_j\) are independent). For every \(y\in Y\) there is \(z\in Z_j\) with \(\rho(y,z)\le2^{-j-2}\le u_j\). Let \(\mathcal P_j\) be the partition of \(Y\) for which \(y\) belongs to the cell with the number \(i\), if \(i\) is the smallest number with \(\rho(y,z_i)\le u_j\). The cells have diameters \(\le2u_j\le2^{-j}\).

(a) *\(\mathbb P(\mathcal P_j\text{ separates }y,y')\le8D^3\,2^j\rho(y,y')\).* If \(y,y'\) are in different cells, let \(i\) be the smallest number for which \(\{\rho(y,z_i),\rho(y',z_i)\}\) contains a number \(\le u_j\). Then exactly one of the two numbers is \(\le u_j\), so \(u_j\) lies between them. For a given \(i\) this has the probability at most \(\rho(y,y')/2^{-j-2}\). Only points \(z_i\in B(y,2^{-j-1})\cup B(y',2^{-j-1})\) are possible, and there are at most \(2D^3\) of them, since a ball of radius \(2^{-j-1}\) is covered by \(D^3\) balls of radius \(2^{-j-4}\), and each of these contains at most one point of \(Z_j\).

(b) Let \(\mathcal Q_j\) be the common refinement of \(\mathcal P_0,\dots,\mathcal P_j\). Its cells have diameters \(\le2^{-j}\), \(\mathcal Q_0=\{Y\}\), \(\mathcal Q_J\) consists of single points, and by (a) \(\mathbb P(\mathcal Q_j\text{ separates }y,y')\le16D^3\,2^j\rho(y,y')\). A cell \(b\) of \(\mathcal Q_j\) contains at most \(D^6\) cells of \(\mathcal Q_{j+1}\): these cells correspond to the cells of \(\mathcal P_{j+1}\) which meet \(b\), and the points \(z_i\in Z_{j+1}\) which belong to them lie in a ball of radius \(2^{-j}+2^{-j-2}\le2^{-j+1}\), which is covered by \(D^6\) balls of radius \(2^{-j-5}\), and each of these contains at most one point of \(Z_{j+1}\).

(c) For \(y\ne y'\) let \(d_\omega(y,y')=2^{-\alpha j}\), if \(j\) is the largest number for which \(y,y'\) are in the same cell of \(\mathcal Q_j\). This is an ultrametric, and \(\rho(y,y')\le2^{-j}\) gives \(\rho^\alpha\le d_\omega\). Let \(2^{-j_0}\le\rho(y,y')<2^{-j_0+1}\). Since \(\mathcal Q_{j+1}\) separates \(y,y'\) if \(d_\omega(y,y')=2^{-\alpha j}\),
\[
\mathbb E_\omega d_\omega(y,y')\le\sum_{j\ge j_0}2^{-\alpha j}+\sum_{0\le j<j_0}2^{-\alpha j}\,32D^3\,2^{j}\rho(y,y')\le\frac{2^{-\alpha j_0}}{1-2^{-\alpha}}+32D^3\,\frac{2^{(1-\alpha)j_0}}{2^{1-\alpha}-1}\,\rho(y,y')\le K(D,\alpha)\,\rho(y,y')^\alpha ,
\]
because \(2^{-j_0}\le\rho(y,y')\) and \(2^{j_0}\le2/\rho(y,y')\). (Here \(\alpha<1\) is used.)

(d) *Doubling.* Let \(n\) be the smallest integer with \(2^{-\alpha n}\le\frac12\). Let \(0<r<1\), and let \(j\ge1\) be the integer with \(2^{-\alpha j}\le r<2^{-\alpha(j-1)}\). A ball of radius \(r\) of \((Y,d_\omega)\) is a cell of \(\mathcal Q_j\) (a point, if \(j\ge J\)). By (b) it is the union of at most \(D^{6n}\) cells of \(\mathcal Q_{\min(j+n,J)}\), and each of these is contained in a ball of radius \(2^{-\alpha(j+n)}\le\frac12\,2^{-\alpha j}\le r/2\), or it is a point. For \(r\ge1\) the ball is \(Y\in\mathcal Q_0\), and the same argument applies with \(j=0\). So the doubling constants are at most \(D^{6n}\).

There are only finitely many sequences \((\mathcal Q_j)_{j\le J}\) of partitions of the finite set \(Y\). So we may take for \(\Omega\) the finite set of these sequences with the law of the random sequence. \(\square\)

*Proof of Theorem 2.* *Step 1. Reduction to finite sets \(Y\) with uniform constants.* A doubling space is separable. If \(Y\) is a point, then \(\mathrm{Lip}_0(I\times Y)\) is isometric to \(L_\infty(I)\), a complemented subspace of a good space. So let \(Y\) have at least two points. Let \((t_0,y_0)\) be the base point, let \(Y_1\subset Y_2\subset\dots\) be finite sets with at least two points, \(y_0\in Y_1\), whose union is dense in \(Y\), let \(I_j=I\cap[t_0-j,t_0+j]\), and let \(E_j=\mathrm{Lip}_0(I_j\times Y_j)\) with the metric \(|t-t'|+\rho^\alpha\). The space \(E=\mathrm{Lip}_0(I\times Y)\) is complemented in the \(\ell_\infty\)-sum of the \(E_j\), with constants \(1\): take \(f\mapsto(f|_{I_j\times Y_j})_j\), and as a left inverse the map that sends \((g_j)_j\) to the continuous extension of the function \((t,y)\mapsto\lim_{j\to\mathfrak U}g_j(t,y)\), \(t\in I\), \(y\in\bigcup Y_j\), where \(\mathfrak U\) is a free ultrafilter on \(\mathbb N\). (The limits exist, because \(|g_j(t,y)|\) is at most \(\|g_j\|\) times the distance of \((t,y)\) from the base point.)

Let \(s_j=\max(1,|I_j|,(\operatorname{diam}Y_j)^\alpha)\). We divide the metric of \(I_j\times Y_j\) by \(s_j\); this changes \(\mathrm{Lip}_0\) only by an isometry (multiplication of the norm by a constant). The new metric has the form \(|\tau-\tau'|+\rho_j(y,y')^\alpha\), where \(\tau=t/s_j\) runs through an interval \(I_j'\) of length at most \(1\), and \(\rho_j=s_j^{-1/\alpha}\rho\), so \(\operatorname{diam}(Y_j,\rho_j)\le1\). The doubling constants of the \((Y_j,\rho_j)\) are at most \(D^2\), where \(D\) is the doubling constant of \(Y\). After a translation \(I_j'\subset[0,1]\), and the retraction of \([0,1]\) onto \(I_j'\) shows that \(\mathrm{Lip}_0(I_j'\times Y_j)\) is \(1\)-complemented in \(E_j':=\mathrm{Lip}_0([0,1]\times(Y_j,\rho_j^\alpha))\), the space for the metric \(|t-t'|+\rho_j^\alpha\). So \(E\) is isomorphic to a complemented subspace of the \(\ell_\infty\)-sum of the \(E_j'\).

*Step 2. Random ultrametrics.* Let \((\Omega_j,\mathbb P_j)\), \(d_\omega\) be as in Lemma 0.3 for \((Y_j,\rho_j)\), and \(E_{j,\omega}=\mathrm{Lip}_0([0,1]\times(Y_j,d_\omega))\). The space \(E_j'\) is complemented in the \(\ell_\infty\)-sum of the \(E_{j,\omega}\), \(\omega\in\Omega_j\), with constants that do not depend on \(j\): since \(\rho_j^\alpha\le d_\omega\), the map \(f\mapsto(f)_{\omega}\) has norm at most \(1\), and since \(\mathbb E_\omega d_\omega\le K\rho_j^\alpha\), the map \((g_\omega)_\omega\mapsto\mathbb E_\omega g_\omega\) has norm at most \(K=\max(1,K(D^2,\alpha))\); it is a left inverse.

So \(E\) is isomorphic to a complemented subspace of the \(\ell_\infty\)-sum of all \(E_{j,\omega}\), \(j\in\mathbb N\), \(\omega\in\Omega_j\). By Lemma 0.3 and Lemma 0.2 (with one \(m\) for all \(j,\omega\), since a doubling constant may be replaced by any larger integer) and (0.1) this sum is good. So \(E\) is good and has property (L). By [T, Proposition 2.1] the DPP follows for \(E\), its duals and its predual. \(\square\)

*Proof of Corollary 4(a).* By Assouad's theorem \((Y,\rho^\alpha)\) is bi-Lipschitz equivalent to a subset of some \(\mathbb R^k\). So \(I\times Y\) is bi-Lipschitz equivalent to a subset of \(\mathbb R^{1+k}\), and as at the end of the proof of Lemma 0.2 Whitney's extension theorem gives a bounded linear extension operator \(\mathrm{Lip}_0(M)\to\mathrm{Lip}_0(I\times Y)\) (we may assume that \(M\) is a subset of \(I\times Y\) that contains the base point, and we apply the theorem to the closure of the image of \(M\) in \(\mathbb R^{1+k}\)). So \(\mathrm{Lip}_0(M)\) is isomorphic to a complemented subspace of a good space. \(\square\)

*Proof of Corollary 3.* Let \(\mathcal L=\mathcal L^{1,\alpha}(\mathbb T^d)\).

(i) *\(\mathcal L\) is good, so it has property (L).* Let \(\phi_1+\phi_2=1\) be a partition of unity on \(\mathbb T\) by Lipschitz functions such that \(\operatorname{supp}\phi_i\) lies in the interior of an arc \(B_i\subset\mathbb T\) of length less than \(1\). The maps \(f\mapsto(f|_{B_i\times\mathbb T^{d-1}})_{i=1,2}\) and \((g_1,g_2)\mapsto\phi_1(t)g_1+\phi_2(t)g_2\) show that \(\mathcal L\) is isomorphic to a complemented subspace of the sum of two spaces, each of which is isomorphic to \(\mathrm{Lip}_0([0,1]\times\mathbb T^{d-1})\oplus\mathbb K\), with the metric \(|t-t'|+|y-y'|^\alpha\). By (the proof of) Theorem 2 these spaces are good with the same \(m,R\) (the scalar field is a complemented subspace of \(X_{1,2}\)), and so is their sum.

(ii) Let \(\sigma_j\) be the convolution with a smooth probability density on \(\mathbb T^d\) with support in the ball of radius \(1/j\) around \(0\). The norm is translation invariant, so \(\sigma_j\) maps \(\mathcal L\) into \(C^\infty(\mathbb T^d)\subset C^{1,\alpha}_*(\mathbb T^d)\subset\mathcal L\) and \(\|\sigma_jf\|_{1,\alpha}\le\|f\|_{1,\alpha}\). For \(f\in C^\infty(\mathbb T^d)\) we have \(\sigma_jf\to f\) in \(C^1(\mathbb T^d)\), hence in the norm \(\|\cdot\|_{1,\alpha}\), and by density this holds for all \(f\in C^{1,\alpha}_*(\mathbb T^d)\).

(iii) Let \((x_i)_{i\le n}\), \((y_i)_{i\le n}\) be an \((F,G,\delta)\)-system in \(C^{1,\alpha}_*(\mathbb T^d)\). For large \(j\) the elements \(x_i\in\mathcal L\) and \(\sigma_j^*y_i\in\mathcal L^*\) form an \((F,G,\delta/2)\)-system in \(\mathcal L\), exactly as in the last step of the proof of [T, Proposition A]. So \(C^{1,\alpha}_*(\mathbb T^d)\) has (L), and [T, Proposition 2.1(i),(ii)] applies. \(\square\)

### What this settles, what it does not settle, and what is due to others

**What this settles.** Theorem 2 and Corollary 3 give a positive answer to the analogue of Bourgain's question in which the first derivatives in all directions but one are replaced by Hölder conditions of an arbitrary order \(\alpha<1\). The essential case is Theorem 1. It contains the difficulty of infinite ramification: the boxes \(I\times b\) with a common end point in the time direction meet in Cantor sets. In this respect the sets \([0,1]\times C\) are different from the trees and the gaskets of [T]. By Remark 5 the spaces \(\mathrm{Lip}_0([0,1]\times Y)\) considered there are not isomorphic to complemented subspaces of \(C(K)\)-spaces; so their DPP cannot be obtained from the DPP of the \(C(K)\)-spaces by passing to a complemented subspace. For every bounded \(M\subset\mathbb R^d\) the space \(\mathrm{Lip}_0(M)\) is isomorphic to a complemented subspace of \(W^{1,\infty}(\mathbb T^d)\), by linear extension and [T, Appendix A]. So the DPP of \(\mathrm{Lip}_0(M)\) for the bounded sets \(M\subset\mathbb R^d\) of Corollary 4 is a necessary condition for a positive answer to Bourgain's question for this \(d\), and it is satisfied. Examples are \([0,1]\times Y_0\subset\mathbb R^2\) and the surface \([0,1]\times\Gamma\subset\mathbb R^3\), where \(\Gamma\subset\mathbb R^2\) is the von Koch curve, which is bi-Lipschitz equivalent to \(([0,1],|\cdot|^\alpha)\) with \(\alpha=\log3/\log4\). By [T, Theorem 10] the method of proof of [T, Theorem 1] is not sufficient for Theorem 1, if one uses only that the lost sets are small. The proof below uses that the lost sets come from Lipschitz functions.

**What this does not settle.** Bourgain's question for \(C^{(1)}(\mathbb T^d)\) and the DPP of \(\mathrm{Lip}_0(\mathbb R^d)\) are not decided for any \(d\ge2\): the case \(\alpha=1\) is not contained in Theorem 2, and the argument gives nothing for \(\alpha\to1\), because \(K(D,\alpha)\to\infty\). (*Added on 31 December 2026:* for \(d=2\) both are decided now, with a positive answer; see `NOTE-DUNFORD-PETTIS-PLANE.md`, Theorem Q. For \(d\ge3\) they stay open.) In the proof of Theorem 1 the strands \([0,1]\times\{c\}\) are straight and parallel, and different cells of \(C\) have a positive distance, so that test functions can be cut between them without any cost. In Theorem 2 the cost of these cuts is a geometric series over the scales; for \(\alpha=1\) all scales contribute equally.

*Subsets of \(\mathbb R^d\).* Let \(d\ge2\). If a set \(M\subset\mathbb R^d\) is not porous, then \(\mathrm{Lip}_0(M)\) is isomorphic to \(\mathrm{Lip}_0(\mathbb R^d)\) (R. J. Aliaga, *Lipschitz spaces over non-porous sets*, arXiv:2507.12119v2 (25 February 2026), Theorem 3.7). So the DPP of \(\mathrm{Lip}_0(M)\) for one set \(M\) of this kind would give a positive answer to Bourgain's question for this \(d\), by [T, Appendix A], since a ball is a Lipschitz retract of \(\mathbb R^d\). Corollary 4 does not decide the question in this way: all subsets of \(\mathbb R^d\) to which it applies are porous (Remark 7).

*Products with Cantor sets and the square.* Corollary 4(b) applies to \([0,1]\times\Delta\subset\mathbb R^2\), where \(\Delta\) is the middle-third Cantor set. Whether \(\mathrm{Lip}_0([0,1]\times\Delta)\) is isomorphic to \(\mathrm{Lip}_0([0,1]^2)\) is left open in [KK, Section 6]. As is said there, a negative answer would give a negative answer to Question 3 of Aliaga's paper, and a positive answer would give a positive answer to his Question 4. For Bourgain's question the two cases have different consequences.
(i) If the two spaces are isomorphic, or if \(\mathrm{Lip}_0([0,1]^2)\) is at least isomorphic to a complemented subspace of \(\mathrm{Lip}_0([0,1]\times\Delta)\), then \(\mathrm{Lip}_0([0,1]^2)\) has the DPP by Corollary 4(b), and Bourgain's question has a positive answer for \(d=2\) by [T, Appendix A].
(ii) If they are not isomorphic, then nothing follows for Bourgain's question. In any case \(\mathrm{Lip}_0([0,1]\times\Delta)\) is isomorphic to a complemented subspace of \(\mathrm{Lip}_0([0,1]^2)\), so Corollary 4(b) says only that a necessary condition for a positive answer is satisfied.
Corollary 4(b) applies also to \([0,1]\times K\) with the thinner Cantor set \(K=\{\sum_{j\ge1}\omega_j2^{-j(j+5)/2}:\omega_j\in\{0,1\}\}\). For this set S. Hamad, *A third isomorphism class of Lipschitz spaces over planar sets*, Hexagon 2612.05198v1 (21 December 2026), states that \(\mathrm{Lip}_0([0,1]\times K)\) is not isomorphic to \(\mathrm{Lip}_0(\mathbb R^2)\) (Theorem 1), and that the proof even rules out a complemented copy of \(\mathrm{Lip}_0([0,1]^2)\) in \(\mathrm{Lip}_0([0,1]\times K)\) (introduction, p. 2). If this is correct, then the way (i) is closed for \(K\) in place of \(\Delta\); it says nothing about \(\Delta\), and nothing about the DPP of \(\mathrm{Lip}_0([0,1]^2)\). This preprint is not refereed. According to its acknowledgments the manuscript was generated by an AI system, and I have not verified its proof.

**What is due to others.** The question goes back to J. Bourgain, *The Dunford–Pettis property for the ball-algebras, the polydisc-algebras and the Sobolev spaces*, Studia Math. 77 (1984), no. 3, 245–253, quoted as [Bo]. There it is proved that the spaces \(C^{(k)}(\mathbb T^d)\) and their duals have the DPP (a consequence of [Bo, Theorem 1]), and the introduction (p. 245) says: "The proof of Th. 1, which is rather soft, is based on sequence arguments and at this point it is not clear how they can be localized in order to show DPP of the bidual spaces." Property (L), the averaging over randomly chosen labels, and Lemmas 2.2 and 2.3 of [T] come from the paper [P] (see [T, Section 13]). The DPP of \(\mathcal F(M)\) alone, for all \(M\subset\mathbb R^d\), is due to F. Mason, arXiv:2609.28842v1, Corollary 2. By Assouad's theorem \(I\times Y\) in Theorem 2 is bi-Lipschitz equivalent to a subset of some \(\mathbb R^{1+k}\); so the DPP of the Lipschitz-free space alone is contained in Mason's theorem also in Theorem 2. New, as far as I know, are property (L) and the DPP of \(\mathrm{Lip}_0(I\times Y)\) and of its duals. For the small space \(C^{1,\alpha}_*(\mathbb T^d)\) of Corollary 3 the DPP of the space itself and of its dual is not new: it follows from [Bo, Proposition 2] in the same way as for \(C^{(k)}(\mathbb T^d)\) in [Bo, Section 4]; see Remark 6. New in Corollary 3, as far as I know, are property (L), the DPP of the bidual and of the higher duals of \(C^{1,\alpha}_*(\mathbb T^d)\), and the statements on \(\mathcal L^{1,\alpha}(\mathbb T^d)\). [KK] is T. Kania, J. Kąkol, *Kwapień's property (K) in Lipschitz-free spaces*, arXiv:2610.36194v1 (26 October 2026); I have read its introduction with the statement of Theorem A and its Section 6. [B] is J. Bíma, *Lipschitz free spaces and subsets of finite-dimensional spaces*, arXiv:2303.03265v1 (6 March 2023); I have read only the abstract and the statement of Theorem 4.9. That snowflakes of doubling spaces embed stochastically into ultrametric spaces, and that stochastic embeddings give complemented subspaces, is known: see C. Gartland, *Hyperbolic metric spaces and stochastic embeddings*, Forum Math. Sigma 13 (2025), e29, arXiv:2406.10986, Theorem 4.16 and Corollary 3.2. A short proof is included (Lemma 0.3), because we also need a uniform bound for the doubling constants of the ultrametrics. Standard tools: Whitney's extension theorem, Assouad's embedding theorem, Hahn–Banach theorem, and Lindenstrauss' theorem on complemented subspaces of \(\ell_\infty\) (only in Remark 5). Apart from the part of Corollary 3 which was named above, I know no source for Theorems 1 and 2 and Corollaries 3 and 4; I made only a general search (30 December 2026) and do not claim that there is none.

**Remark 6 (the small space \(C^{1,\alpha}_*(\mathbb T^d)\) and its dual).** Let \(d\ge2\), \(0<\alpha<1\) and \(X=C^{1,\alpha}_*(\mathbb T^d)\). That \(X\) and \(X^*\) have the DPP follows already from [Bo, Proposition 2], in the same way as for \(C^{(k)}(\mathbb T^d)\) in [Bo, Section 4]. The following proof is taken from Section 2.1 of the audit report `AUDIT-LIPSCHITZ-INTERVAL-CANTOR-A.md`, which was also written by an AI system; some details were added.

*Proof.* Let \(\mathbb K\in\{\mathbb R,\mathbb C\}\) be the field of scalars, \(G=\mathbb T\times\mathbb T^{d-1}\times\mathbb T^{d-1}\), and let \(C(G,\mathbb K^3)\) be the space of the continuous functions \(G\to\mathbb K^3\) with the maximum norm.

*(1) Embedding.* For \(f\in C^\infty(\mathbb T^d)\), \((t,y,y')\in G\) and \(a=|y-y'|^\alpha\) let
\[
\iota f(t,y,y')=\Bigl(f(t,y),\ \frac{f(t+a,y)-f(t,y)}a,\ \frac{f(t,y)-f(t,y')}a\Bigr)\ \ (y\ne y'),\qquad\iota f(t,y,y)=\bigl(f(t,y),\,\partial_tf(t,y),\,0\bigr).
\]
This function is continuous on \(G\), because \(|f(t,y)-f(t,y')|/a\le\|\nabla f\|_\infty|y-y'|^{1-\alpha}\) and \(\alpha<1\). The second component tends to \(\partial_tf\) for \(a\to0\), it is at most \(\|\partial_tf\|_\infty\) in modulus, and for \(y=y'\) it is \(\partial_tf\). The suprema of the first and of the third component are the other two terms in the definition of \(\|f\|_{1,\alpha}\). So \(\|\iota f\|=\|f\|_{1,\alpha}\), and \(\iota\) extends to an isometry of \(X\) onto a closed subspace of \(C(G,\mathbb K^3)\). (The elements of \(X\) are functions on \(\mathbb T^d\): the first component of \(\iota f\) determines the others, since the points with \(y\ne y'\) are dense in \(G\).)

*(2) Multiplication by smooth functions.* Let \(\phi\in C^\infty(G)\) be scalar-valued, \(|\phi|\le M\), let \(L\) be its Lipschitz constant for the metric \(|t-t_1|+|y-y_1|+|y'-y_1'|\), and let \(\phi_0(t,y)=\phi(t,y,y)\). Then for all \(f\in X\) with \(\|f\|_{1,\alpha}\le1\)
\[
\|\phi\cdot\iota f-\iota(\phi_0f)\|\le\omega_\phi(\|f\|_\infty),\qquad\omega_\phi(u)=C(\phi,d)\bigl(u+u^{1/(1+\alpha)}\bigr).
\]
The multiplication by \(\phi_0\) is a bounded operator on \(X\), so it suffices to prove this for \(f\in C^\infty(\mathbb T^d)\). Let \(u=\|f\|_\infty\), \(y\ne y'\), \(\phi=\phi(t,y,y')\), and let \(q_2,q_3\) be the second and the third component of \(\iota f(t,y,y')\). The three components of \(\phi\cdot\iota f-\iota(\phi_0f)\) at \((t,y,y')\) are
\[
\bigl(\phi-\phi_0(t,y)\bigr)f(t,y),\qquad\bigl(\phi-\phi_0(t,y)\bigr)q_2-\frac{\phi_0(t+a,y)-\phi_0(t,y)}a\,f(t+a,y),
\]
\[
\bigl(\phi-\phi_0(t,y)\bigr)q_3-\frac{\phi_0(t,y)-\phi_0(t,y')}a\,f(t,y').
\]
We have \(|\phi-\phi_0(t,y)|\le\min(L|y-y'|,2M)\) and \(|q_2|,|q_3|\le\min(1,2u|y-y'|^{-\alpha})\). So the products \(|\phi-\phi_0(t,y)||q_i|\) are at most \(Lu^{1/(1+\alpha)}\) if \(|y-y'|\le u^{1/(1+\alpha)}\), and otherwise at most \(4Mu|y-y'|^{-\alpha}\le4Mu^{1/(1+\alpha)}\). The two quotients with \(\phi_0\) are at most \(L\) and \(2L|y-y'|^{1-\alpha}\le2Ld\) in modulus, so the terms which contain them are at most \(2Ldu\), and the first component is at most \(2Mu\). This proves the estimate for \(y\ne y'\), and by continuity for \(y=y'\).

*(3) Compactness.* For \(\phi\in C(G)\) let \(S_\phi:X\to C(G,\mathbb K^3)/\iota(X)\), \(S_\phi f=\phi\cdot\iota f+\iota(X)\). The unit ball of \(X\) is relatively compact in \(C(\mathbb T^d)\) by the Arzelà–Ascoli theorem, because its elements satisfy \(|f|\le1\) and \(|f(t,y)-f(t_1,y_1)|\le|t-t_1|+|y-y_1|^\alpha\). Let \(\phi\in C^\infty(G)\). Every sequence in the unit ball of \(X\) has a subsequence \((f_n)\) that converges uniformly, and (2), applied to \((f_n-f_m)/2\), gives \(\|S_\phi f_n-S_\phi f_m\|\le2\omega_\phi(\|f_n-f_m\|_\infty/2)\to0\) for \(n,m\to\infty\). So \(S_\phi\) is compact. Since \(\|S_\phi-S_{\phi'}\|\le\|\phi-\phi'\|_\infty\) and \(C^\infty(G)\) is dense in \(C(G)\), \(S_\phi\) is compact for every \(\phi\in C(G)\).

*(4) The bidual.* The bidual of \(C(G,\mathbb K^3)/\iota(X)\) is \(C(G,\mathbb K^3)^{**}/\iota^{**}(X^{**})\), and \(S_\phi^{**}x^{**}=\phi\cdot\iota^{**}x^{**}+\iota^{**}(X^{**})\), where the second adjoint of the multiplication by \(\phi\) is denoted in the same way. The operator \(S_\phi^{**}\) is compact, so it maps weakly null sequences to norm null sequences. Hence for every \(\phi\in C(G)\) and every weakly null sequence \((x_n^{**})\) in \(X^{**}\)
\[
\lim_{n\to\infty}\operatorname{dist}\bigl(\phi\cdot\iota^{**}x_n^{**},\ \iota^{**}(X^{**})\bigr)=0 .
\]
This is the analogue of [Bo, Lemma 7].

*(5) Conclusion.* In [Bo, Proposition 2] the functions have values in a finite-dimensional Hilbert space. So we take now the Euclidean norm on \(\mathbb K^3\). This replaces the norm of \(X\) by an equivalent one, and (4) remains true. Suppose that \(X^*\) does not have the DPP. Then there are \(\delta>0\) and weakly null sequences \((x_n^*)\) in the unit ball of \(X^*\) and \((x_n^{**})\) in the unit ball of \(X^{**}\) with \(|\langle x_n^*,x_n^{**}\rangle|>\delta\) for all \(n\). By (4) the hypothesis (*) of [Bo, Proposition 2] is satisfied: for given \(\phi\in C(G)\) and \(\varepsilon>0\) take the sequence \((x_n^{**})\) and replace finitely many of its terms by \(0\). (The same is true for every subsequence. This is used in the inductive step of the proof in [Bo], where the indices are taken from a given infinite set.) So there is a sequence \((x_k)\) in \(X\), equivalent to the unit vector basis of \(c_0\), with \(\sup_n|\langle x_n^*,x_k\rangle|>\delta/2\) for all \(k\). Let \(Z\) be the closed linear span of the \(x_k\). The restrictions of the \(x_n^*\) to \(Z\) form a weakly null sequence in \(Z^*\), and \(Z^*\) is isomorphic to \(\ell_1\). By the Schur property of \(\ell_1\) their norms tend to \(0\), so there is \(n_0\) with \(|\langle x_n^*,x_k\rangle|\le\delta/4\) for all \(n\ge n_0\) and all \(k\). Since \((x_k)\) is weakly null, \(|\langle x_n^*,x_k\rangle|\le\delta/4\) also for all \(n<n_0\), if \(k\) is large. This is a contradiction. So \(X^*\) has the DPP, and hence \(X\) has it, too. \(\square\)

The argument gives nothing for the bidual: in (3) the multipliers \(\phi\) are continuous on \(G\), and for \(X^{**}\) one would need multipliers from \(C(G)^{**}\). It does not apply to \(\mathcal L^{1,\alpha}(\mathbb T^d)\) either, because \(\partial_tf\) need not be continuous there. (A closed subspace \(X\) of a space \(C(K)\) of scalar functions is called strongly tight if the operators \(f\mapsto gf+X\) from \(X\) to \(C(K)/X\) are compact for all \(g\in C(K)\). That \(X\) and \(X^*\) have the DPP in this case is stated in S. F. Saccone, *Tight uniform algebras*, in: Holomorphic Spaces, MSRI Publ. 33 (1998), 135–154, Theorem 2.9, as a consequence of [Bo]. Here we need the vector-valued form with scalar multipliers, as in [Bo].)

**Remark 7 (the subsets of \(\mathbb R^d\) in Corollary 4 are porous).** A set \(M\subset\mathbb R^d\) is called *porous* if there is a number \(\lambda>0\) such that every ball \(B(p,r)\), \(p\in\mathbb R^d\), \(r>0\), contains a ball \(B(x,\lambda r)\) that does not meet \(M\) (Aliaga, loc. cit., Definition 2.1). Let \(d\ge2\), and let \(M\subset\mathbb R^d\) be a set to which Corollary 4(a) or (b) applies. Then \(M\) is porous. The following proof is taken from Section 2.2 of the same audit report; some details were added.

*Proof.* By hypothesis there are a number \(L\ge1\) and a map \((t,y):M\to\mathbb R\times Y\) with
\[
L^{-1}|x-x'|\le|t(x)-t(x')|+\sigma(y(x),y(x'))\le L|x-x'|\qquad(x,x'\in M),
\]
where \(\sigma=\rho^\alpha\) with a metric \(\rho\) and \(0<\alpha<1\), or \(\sigma\) is an ultrametric. Suppose that \(M\) is not porous. Choose \(\delta\in(0,\frac14)\) with \((4\delta)^{-d}>1+4L^2/\delta\); this is possible because \(d\ge2\). Let \(n\in\mathbb N\) be large, and \(\varepsilon=1/n\). Since \(M\) is not porous, there is a ball \(B(p,r)\) such that every ball \(B(x,\varepsilon r)\subset B(p,r)\) meets \(M\). So every point of \(B(p,r/2)\) has a distance \(\le\varepsilon r\) from \(M\).

Let \(z_1,\dots,z_k\) be a maximal set of points of \(B(p,r/2)\) with mutual distances \(\ge2\delta r\). The balls \(B(z_i,2\delta r)\) cover \(B(p,r/2)\), so \(k\ge(4\delta)^{-d}\). Choose \(x_i\in M\) with \(|x_i-z_i|\le\varepsilon r\). If \(\varepsilon\le\delta/2\), then \(\delta r\le|x_i-x_j|\le2r\) for \(i\ne j\).

Let \(i\ne j\). We divide the segment from \(z_i\) to \(z_j\) into \(n\) equal parts, whose length is at most \(\varepsilon r\). We replace \(z_i,z_j\) by \(x_i,x_j\) and every dividing point by a point of \(M\) at a distance \(\le\varepsilon r\). This gives a chain in \(M\) from \(x_i\) to \(x_j\) with \(n\) steps of length \(\le3\varepsilon r\), and in every step the \(\sigma\)-distance is at most \(3L\varepsilon r\). If \(\sigma=\rho^\alpha\), then the triangle inequality for \(\rho\) gives \(\sigma(y(x_i),y(x_j))\le\bigl(n(3L\varepsilon r)^{1/\alpha}\bigr)^\alpha=3L\varepsilon^{1-\alpha}r\). If \(\sigma\) is an ultrametric, then \(\sigma(y(x_i),y(x_j))\le3L\varepsilon r\). In both cases the bound is at most \(\delta r/(2L)\) if \(n\) is large. Hence \(|t(x_i)-t(x_j)|\ge\delta r/L-\delta r/(2L)=\delta r/(2L)\) for all \(i\ne j\). On the other hand \(|t(x_i)-t(x_j)|\le2Lr\). So \(k\le1+4L^2/\delta\). This is a contradiction. \(\square\)

**Scalars.** The scalars are real. Theorem 1 holds for complex scalars, too. Indeed, let \((x_i),(y_i)\) be an \((F,G,\delta)\)-system in the complex space \(E=\mathrm{Lip}_0(M_N;\mathbb C)\), \(N\in\mathbb N\cup\{\infty\}\). We multiply the \(y_i\) by unimodular numbers and may assume \(\langle x_i,y_i\rangle\ge\delta\). Every real-linear functional of norm \(\le1\) on \(E\) or on \(E^*\) is the real part of a complex-linear functional of norm \(\le1\). So \((x_i),(\operatorname{Re}y_i)\) is an \((F,G,\delta)\)-system in the real space \(E\), which is isomorphic to the \(\ell_\infty\)-sum of two copies of the space of the real functions. This sum has property (L), uniformly in \(N\), by the proof in Section 10, because repeated summands are allowed in (10.1). The same argument applies to the spaces in Theorem 2 and in Corollaries 3 and 4: let \(E_{\mathbb C}\) be the space of the complex functions and \(E\) the space of the real functions; as a real space \(E_{\mathbb C}\) is isomorphic to \(E\oplus E\), which has property (L), because \(E\) (for \(C^{1,\alpha}_*(\mathbb T^d)\): \(\mathcal L^{1,\alpha}(\mathbb T^d)\), as in step (iii) of the proof of Corollary 3) is good.

The proof of Theorem 1 (Sections 1 to 10) is self-contained, except for [T, Proposition 2.1, Lemma 2.2, Lemma 2.3].

Notation. In Sections 1 to 10 \(C\) denotes constants which depend only on \(m\) and \(R\); they may change from line to line. Constants which depend on more are written with their arguments.

## 1. The model

### 1.1. Functions
Fix \(1\le N<\infty\) and \(N'>N\), and let \(h=R^{-N'}\). Let \(X=X_{N,N'}\) be the space of all functions \(f:[0,1]\times C_N\to\mathbb R\) which are affine in \(t\) on the intervals of length \(h\) with end points in \(h\mathbb Z\) (*atoms*) and which vanish at \((0,c_*)\), \(c_*=(1,\dots,1)\in C_N\), with the norm
\[
\|f\|=\max\Bigl\{\sup_{t,c}|f'(t,c)|,\ \sup_t\max_{c\ne c'}\frac{|f(t,c)-f(t,c')|}{|c-c'|}\Bigr\},\qquad f'=\partial_tf .
\]
The points \(c\in C_N\) are called *strands*. We extend every \(f\in X\) to \(\mathbb R\times C_N\) by \(f(t,c)=f(0,c)\) for \(t<0\) and \(f(t,c)=f(1,c)\) for \(t>1\). If \(\|f\|\le1\), then \(|f|\le2\).

### 1.2. Cells and nodes
A *cell of rank* \(i\), \(1\le i\le N+1\), is the set of all strands with \(i-1\) prescribed first digits. A cell of rank \(N+1\) is one strand. We split every cell of rank \(i\le N\) into its \(m\) subcells of rank \(i+1\) by \(m-1\) successive binary splittings. This gives a binary tree \(\mathbb B\) of subsets of \(C_N\), called *nodes*: the root is \(C_N\), the leaves are the strands, and every node \(\beta\) which is not a strand has two children \(\beta^1,\beta^2\), \(\beta=\beta^1\cup\beta^2\) (disjoint). A node \(\beta\) which is not a strand has the rank \(i=\operatorname{rk}\beta\) if it is contained in a cell of rank \(i\) but not in a cell of rank \(i+1\); strands have rank \(N+1\). Put \(r(\beta)=R^{-\operatorname{rk}\beta}\). Then
\[
|c-c'|=r(\beta)\quad(c\in\beta^1,\ c'\in\beta^2),\qquad\operatorname{diam}\beta=r(\beta),
\tag{1.1}
\]
for all nodes which are not strands. The rank of a child is \(\operatorname{rk}\beta\) or \(\operatorname{rk}\beta+1\), and at most \(m-1\) consecutive nodes on a path have the same rank.

For \(f\in X\) with \(\|f\|\le1\) and a node \(\beta\) which is not a strand let
\[
D_f(t,\beta)=\frac1{r(\beta)}\max_{c\in\beta^1,\,c'\in\beta^2}|f(t,c)-f(t,c')|\le1 .
\]
If \(D_f(t,\beta)\le\mu\), then
\[
|f(t,c)-f(t,c')|\le2\mu\,r(\beta)\qquad\text{for all }c,c'\in\beta,\tag{1.2}
\]
since two points of \(\beta^1\) can be compared with one point of \(\beta^2\).

### 1.3. Functionals
By the Hahn–Banach theorem every \(y\in B_{X^*}\) has the form
\[
y(f)=\sum_{\mathbf j}\sum_ch\,f'(\mathbf j,c)\,v(\mathbf j,c)+\sum_{t}\sum_{c}h\,f(t,c)\,g(t,c),\tag{1.3}
\]
where \(\mathbf j\) runs through the atoms in \([0,1]\), \(t\) runs through \(\mathbb T=h\mathbb Z\cap[0,1]\), \(f'(\mathbf j,c)\) is the slope of \(f(\cdot,c)\) on \(\mathbf j\), and where \(\sum_{\mathbf j}\sum_ch|v(\mathbf j,c)|\le1\), \(g(t,c)=\sum_{c'}(\Gamma_t(c,c')-\Gamma_t(c',c))\) with \(\sum_t\sum_{c,c'}h|c-c'||\Gamma_t(c,c')|\le1\). For a node \(b\) let \(g(t,b)=\sum_{c\in b}g(t,c)\). (The maximum over \(t\) of \(|f(t,c)-f(t,c')|\) is attained in \(\mathbb T\).) Then \(g(t,C_N)=0\) and
\[
\sum_t\sum_{\beta}\sum_{e=1,2}h\,r(\beta)\,|g(t,\beta^e)|\le C.\tag{1.4}
\]
Indeed, a pair \((c,c')\) with \(c\in\beta_0^1,c'\in\beta_0^2\) (or conversely) contributes to \(g(t,b)\) only if \(b\) contains exactly one of the points \(c,c'\), so \(b=\beta^e\) with \(\beta\subset\beta_0\), and the sum of \(r(\beta)\) over these \(\beta\) is at most \(2(m-1)\sum_{i\ge\operatorname{rk}\beta_0}R^{-i}\le Cr(\beta_0)=C|c-c'|\).

### 1.4. Windows
Let \(\mathcal G_n\), \(n\in\mathbb Z\), be the set of the intervals \([aR^{-n},(a+1)R^{-n}]\), \(a\in\mathbb Z\). (From Section 6 on we shall also use the shifted grids \(\tau+\mathcal G_n\), \(\tau\in h\mathbb Z\); everything in this subsection holds for them, too.) Let \(\Lambda=R^\lambda\), \(\lambda\in\mathbb N\). A *\(\Lambda\)-window* is a pair \(W=(I,\beta)\) of the following kind:

* \(\beta\) is a node, not a strand, and \(I\in\mathcal G_{n(\beta)}\), \(n(\beta)=\operatorname{rk}\beta-\lambda\). So \(|I|=\Lambda r(\beta)=:L_\beta\);
* or \(\beta=c\) is a strand and \(I\in\mathcal G_n\) with \(N+1-\lambda\le n\le N'\);
* or \(\beta=C_N\) is the root and \(I\in\mathcal G_n\) with \(-n_*\le n\le1-\lambda\); here \(n_*\) is a large number, the same for all \(\lambda\) that will occur, with \(n_*\ge\lambda\); see (1.6) and Section 9.

The number \(n\) with \(|I|=R^{-n}\) is the *index* of \(W\). We only use windows whose interval \(I\) meets the open interval \((0,1)\). The windows form a forest: the *children* of a window \((I,\beta)\) are the windows \((I',\beta')\ne(I,\beta)\), \(I'\subset I\), \(\beta'\subset\beta\), which are maximal with these properties. So for \(\beta\) not a strand and \(e\in\{1,2\}\) we have either the child \((I,\beta^e)\) (if \(\operatorname{rk}\beta^e=\operatorname{rk}\beta\)), or the children \((I',\beta^e)\) with \(I'\subset I\), \(|I'|=|I|/R\) (if \(\operatorname{rk}\beta^e=\operatorname{rk}\beta+1\)). A window of the second or third kind with \(|I|>h\), or \(|I|>L_{C_N}\), respectively, has the children \((I',\beta)\), \(|I'|=|I|/R\). The *final windows* are the pairs \((\mathbf j,c)\), \(\mathbf j\) an atom in \([0,1]\). The *roots* are the windows \((I,C_N)\), \(I\in\mathcal G_{-n_*}\). We write \(W'\le W\) (or \(W'\subset W\)) if \(I'\subset I\), \(\beta'\subset\beta\), and \(W^-\) for the parent of \(W\). The diameter of \(\beta\) satisfies
\[
\operatorname{diam}\beta\le|I|/\Lambda\qquad\text{for every window }W=(I,\beta).\tag{1.5}
\]
For \(f\in X\), \(\|f\|\le1\) and a window \(W=(I,\beta)\) let \(I^*\) be the union of \(I\) and the two adjacent intervals of the same length, and
\[
O_f(W)=\frac1{|I|}\max_{c\in\beta}\operatorname{osc}_{I^*}f(\cdot,c),\qquad\operatorname{osc}_{I^*}g=\max_{I^*}g-\min_{I^*}g .
\]
If \(W'\) is a child of \(W\), then \(I'^*\subset I^*\), so \(O_f(W')\le R\,O_f(W)\). Since \(|f|\le2\),
\[
O_f(W)\le4R^{-n_*}\quad\text{for the roots }W.\tag{1.6}
\]
We choose \(n_*\) so large that \(4R^{-n_*}\) is smaller than all the numbers \(\kappa_k\), \(k\le q\), below.

## 2. The rules

### 2.1. Data
Let \(F,G\) be moduli and \(0<\delta\le1\). In Section 9 we choose finite sets \(I_1,I_2,\dots\subset\mathbb N\), \(\max I_j<\min I_{j+1}\), probabilities \(\pi_j\) on \(I_j\) with \(\pi_j(i)>0\), and numbers \(\eta_j,\kappa_j,\mu_j,\gamma_j\in(0,\frac12]\), \(\Lambda_j=R^{\lambda_j}\) with \(\lambda_1\le\lambda_2\le\dots\), which depend only on \(F,\delta,m,R\). Then \(q\) is chosen, which depends on \(G\), too. Let \((x_i)_{i\le\max I_q}\), \((y_i)\) be an \((F,G,\delta)\)-system in \(X\), \(y_i(x_i)\ge\delta\); we write \(f_i=x_i\). We want a contradiction. The elements of \(I_1\cup\dots\cup I_q\) are called *labels*. For a label \(i\in I_k\) we use the \(\Lambda_k\)-windows of the grids \(\mathcal G_n\) (*\(k\)-windows*). Let \(n_k(\beta)=\operatorname{rk}\beta-\lambda_k\) for nodes \(\beta\) which are not strands; the \(k\)-windows \((K,\beta)\) with \(K\in\mathcal G_{n_k(\beta)}\) are called *the \(k\)-windows at \(\beta\)* (for the root \(\beta=C_N\) there are other \(k\)-windows \((K,\beta)\), with longer \(K\)).

**Status.** Let \(i\in I_k\). The label \(i\) is *busy* at a \(k\)-window \(V\) if \(O_{f_i}(V)\ge\kappa_k\); otherwise it is *quiet* at \(V\). Let \(\beta\) be a node which is not a strand, and \(V=(K,\beta)\) a \(k\)-window at \(\beta\). The label \(i\) is *active* at \(V\) if it is busy at \(V\), or if \(D_{f_i}(t,\beta)>\mu_k\) for some \(t\in K\). The sets \(I_k,\pi_k\) will be such that
\[
\pi_k\{i\in I_k:\ i\text{ is busy at }V\}\le\gamma_k,\qquad\pi_k\{i\in I_k:\ i\text{ is active at }V'\}\le\gamma_k\tag{2.1}
\]
for all \(k\)-windows \(V\), and for all \(k\)-windows \(V'\) at nodes \(\beta\) which are not strands.

All labels are quiet at the roots, by (1.6) and the choice of \(n_*\). A *start window* of \(i\) is a \(k\)-window at which \(i\) is busy and whose parent is quiet. If \(W=(I,b)\) is a start window, then its parent has the form \((I^-,b^-)\) with \(|I^-|=R|I|\); indeed \(O_f(I,\beta^e)\le O_f(I,\beta)\). If \(i\) is busy at \(V\), let \(W_1(V)=W_1^i(V)\) be the start window with \(V\subset W_1(V)\) such that \(i\) is busy at all \(k\)-windows between \(V\) and \(W_1(V)\).

For two intervals \(K,K'\) of the same grid \(\mathcal G_n\) let \(d(K,K')=R^n|\min K-\min K'|\in\mathbb N_0\). If \(K\subset K_1\), \(K'\subset K_1'\), \(K_1,K_1'\in\mathcal G_{n_1}\), \(n_1\le n\), then \(d(K_1,K_1')\le d(K,K')\). Let \(K^{(2)}\) be the union of all \(K'\in\mathcal G_n\) with \(d(K,K')\le2\), an interval of length \(5|K|\).

Let \(\mathcal J=I_1\times\dots\times I_q\), and let \(J=(i_1,\dots,i_q)\in\mathcal J\) be random with the law \(\pi_1\otimes\dots\otimes\pi_q\).

### 2.2. Conflicts and time-served points
Let \(J\in\mathcal J\), let \(W=(I,b)\) be a start window of \(i_k\) and \(s\) its index. For \(n\le s\) let \(I_n\in\mathcal G_n\) be the interval with \(I\subset I_n\). There is a *conflict for \(J\) at \(W\)* if for some \(j\ne k\) the label \(i_j\) is busy at some \(j\)-window \(V=(K,b')\) of index \(n\) with \(b'\cap b\neq\emptyset\), \(d(K,I_n)\le5\) and

* (e) \(j<k\) and \(n=s-1\), or
* (l) \(j>k\) and \(s-(\lambda_j-\lambda_k)\le n\le s\).

**Lemma 2.1.** Let \(J\in\mathcal J\), \(j<k\). Suppose that \(i_k\) is busy at the \(k\)-window \(V=(K,\beta)\) of index \(n\), that \(i_j\) is busy at the \(j\)-window \(V'=(K',\beta)\) of index \(n'\) (the same node \(\beta\)), where either \(\beta\) is not a strand and \(n=n_k(\beta)\), \(n'=n_j(\beta)\), or \(\beta\) is a strand and \(n=n'=N'\). Let \(K'_n\in\mathcal G_n\) be the interval that contains \(K'\) (note that \(n\le n'\)). If \(d(K,K_n')\le5\), then there is a conflict for \(J\) at \(W_1(V)\) or at \(W_1(V')\).

*Proof.* Let \(W_1(V)=(I,b)\) have the index \(s\le n\) and \(W_1(V')=(I',b')\) the index \(s'\le n'\). We have \(\beta\subset b\cap b'\).

*Case 1: \(s'<s\).* Then \(s'\le s-1\le n'\). On the path from \(W_1(V')\) to \(V'\) there is a \(j\)-window \(V''=(K'',b'')\) of index \(s-1\), and \(i_j\) is busy there. We have \(\beta\subset b''\cap b\), and \(K''\in\mathcal G_{s-1}\) contains \(K'\), hence \(K'_n\); the interval \(I_{s-1}\) contains \(K\). So \(d(K'',I_{s-1})\le d(K_n',K)\le5\), and (e) holds at \(W_1(V)\) for the earlier label \(i_j\).

*Case 2: \(s\le s'\le n\).* On the path from \(W_1(V)\) to \(V\) there is a \(k\)-window \(V''=(K'',b'')\) of index \(s'\), \(i_k\) is busy there, and as before \(b''\cap b'\ne\emptyset\), \(d(K'',I')\le5\). So (l) holds at \(W_1(V')\) for the later label \(i_k\), with \(n=s'\).

*Case 3: \(n<s'\).* Then \(\beta\) is not a strand, and \(n\ge s'-(\lambda_k-\lambda_j)\), because \(s'\le n'=n+\lambda_k-\lambda_j\). Since \(K'\subset I'\), the interval of \(\mathcal G_n\) which contains \(I'\) is \(K_n'\). So (l) holds at \(W_1(V')\) with the window \(V\) itself. \(\square\)

A final point \((\mathbf j,c)\) is *time-served for \(i_k\)* if \(i_k\) is busy at the final window \((\mathbf j,c)\) and there is no conflict for \(J\) at \(W_1(\mathbf j,c)\). Let \(\Sigma_J(k)\) be the set of these points. By Lemma 2.1 (with \(K=K'=\mathbf j\))
\[
\Sigma_J(1),\dots,\Sigma_J(q)\ \text{ are pairwise disjoint.}\tag{2.2}
\]
If \((\mathbf j,c)\) is any final point at which \(i_k\) is not busy, then \(|f'_{i_k}(\mathbf j,c)|\le O_{f_{i_k}}(\mathbf j,c)<\kappa_k\).

### 2.3. Served nodes
Let \(\mathcal N_J(k)\) be the set of all pairs \((\mathbf j,\beta)\), \(\mathbf j\) an atom, \(\beta\) a node which is not a strand, for which there is a \(k\)-window \(V=(K,\beta)\) at \(\beta\) such that \(i_k\) is busy at \(V\), there is no conflict for \(J\) at \(W_1(V)\), and \(\mathbf j\subset K^{(2)}\).
\[
\mathcal N_J(1),\dots,\mathcal N_J(q)\ \text{ are pairwise disjoint.}\tag{2.3}
\]
Indeed, let \((\mathbf j,\beta)\in\mathcal N_J(k)\cap\mathcal N_J(j)\), \(j<k\), with the windows \((K,\beta)\) and \((K',\beta)\). Then \(\mathbf j\subset K'^{(2)}\subset(K'_n)^{(2)}\), and \(\mathbf j\subset K^{(2)}\). So \(d(K,K_n')\le4\), a contradiction to Lemma 2.1.

### 2.4. Units: first come, first served
Let \(i\in I_k\) and let \(\beta\) be a node which is not a strand. Let \(U_i(\beta)\) be the union of all intervals \(K^{(2)}\) such that \((K,\beta)\) is a \(k\)-window at \(\beta\) at which \(i\) is active. The components \(\Theta\) of the closed set \(U_i(\beta)\) are closed intervals, unions of intervals of \(\mathcal G_{n_k(\beta)}\). The pairs \((\beta,\Theta)\) are called the *units* of \(i\). A unit \((\beta,\Theta)\) of \(i_k\) is *owned in \(J\)* if there is no \(j\ne k\) with \(\min\Theta\in U_{i_j}(\beta)\). Let \(\mathcal C_J(k)\) be the set of all \((\mathbf j,\beta)\) such that \(\mathbf j\subset\Theta\) for a unit \((\beta,\Theta)\) of \(i_k\) which is owned in \(J\).
\[
\mathcal C_J(1),\dots,\mathcal C_J(q)\ \text{ are pairwise disjoint.}\tag{2.4}
\]
Indeed, let \(\mathbf j\subset\Theta\cap\Theta'\), where \((\beta,\Theta)\), \((\beta,\Theta')\) are owned units of \(i_k\) and \(i_j\), \(j\ne k\). We may assume \(\min\Theta\le\min\Theta'\). Then \(\min\Theta'\in\Theta\subset U_{i_k}(\beta)\), so \((\beta,\Theta')\) is not owned.

### 2.5. Probabilities
Let
\[
\gamma_j'=22(\lambda_j+1)m^{\lambda_j+2}\gamma_j .
\]
**Lemma 2.2.** Let \(l\in I_k\). For every start window \(W\) of \(l\) and every unit \((\beta,\Theta)\) of \(l\)
\[
\mathbb P_J(\text{conflict for \(J\) at }W\,|\,i_k=l)\le\sum_{j\ne k}\gamma_j',\qquad\mathbb P_J((\beta,\Theta)\text{ is not owned in }J\,|\,i_k=l)\le\sum_{j\ne k}\gamma'_j .
\]
Moreover, for every \(j\le q\), every final point \((\mathbf j,c)\) and every \((\mathbf j,\beta)\)
\[
\mathbb P_J((\mathbf j,c)\in\Sigma_J(j))\le\gamma_j,\qquad\mathbb P_J((\mathbf j,\beta)\in\mathcal N_J(j)\cup\mathcal C_J(j))\le10\gamma_j .
\]
*Proof.* Let \(W=(I,b)\) have the index \(s\); then \(\operatorname{rk}b=s+\lambda_k\) if \(b\) is neither a strand nor the root; for a strand \(\operatorname{rk}b=N+1\le s+\lambda_k\), and for the root \(s\le1-\lambda_k\). For \(j<k\) the windows \(V=(K,b')\) in (e) have \(b'\cap b\ne\emptyset\) and at most \(m\) possible nodes \(b'\) (all of them contain \(b\) or are equal to \(b\)), and there are \(11\) possible intervals \(K\). For \(j>k\) there are at most \(\lambda_j+1\) possible indices \(n\), \(11\) intervals \(K\) for each \(n\), and for each \(n\) the nodes \(b'\) are strands of \(b\), or the root, or nodes of rank \(n+\lambda_j\le s+\lambda_j\) which meet \(b\); there are at most \(m^{\lambda_j+2}\) of them. (If \(b'\) is a strand, then \(b\) contains at most \(m^{\lambda_j+1}\) strands: \(n\ge N+1-\lambda_j\), so \(\operatorname{rk} b\ge\min(N+1,s+\lambda_k)\ge\min(N+1,n)\ge N+1-\lambda_j\), unless \(b\) is the root and \(s<1-\lambda_k\); in the last case \(N+1-\lambda_j\le n\le s\le-\lambda_k\), so \(N<\lambda_j\), and \(b\) has \(m^N\) strands.) So the first estimate follows from (2.1). A given time belongs to \(K^{(2)}\) for at most \(6\) intervals \(K\in\mathcal G_{n_j(\beta)}\); this gives the second estimate. The last two estimates follow from (2.1), since \(\mathbf j\subset K^{(2)}\) holds for \(5\) intervals \(K\in\mathcal G_{n_j(\beta)}\). \(\square\)

## 3. Admissible functions, and the reduction to one label

**Definition.** Let \(J\in\mathcal J\), \(k\le q\). An *admissible function for \((J,k)\)* is a function \(\mathbf F:[0,1]\times C_N\to\mathbb R\), affine on the atoms, for which there are numbers \(\mathbf F(t,\beta)\), \(t\in\mathbb T\), \(\beta\in\mathbb B\), with \(\mathbf F(t,\{c\})=\mathbf F(t,c)\), such that
\[
|\mathbf F'(\mathbf j,c)|\le\begin{cases}1&\text{if }(\mathbf j,c)\in\Sigma_J(k),\\\eta_k&\text{otherwise,}\end{cases}\qquad
|\mathbf F(t,\beta^e)-\mathbf F(t,\beta)|\le\begin{cases}r(\beta)&\text{if }(\mathbf j_t,\beta)\in\mathcal N_J(k)\cup\mathcal C_J(k),\\\eta_kr(\beta)&\text{otherwise.}\end{cases}\tag{3.1}
\]
Here \(\mathbf j_t\) is the atom with the right end point \(t\) if \(t>0\), and \(\mathbf j_0\) is the first atom. Let \(\mathcal A_J(k)\) be the set of these functions, a compact convex symmetric set modulo constants.

The functionals (1.3) are defined for all functions which are affine on the atoms, and they vanish on constants. If \(\mathbf F(t,\beta)\) are any node values for \(\mathbf F\), then, as \(g(t,\beta)=\sum_eg(t,\beta^e)\) and \(g(t,C_N)=0\),
\[
\sum_c\mathbf F(t,c)g(t,c)=\sum_\beta\sum_{e}(\mathbf F(t,\beta^e)-\mathbf F(t,\beta))\,g(t,\beta^e).\tag{3.2}
\]

**(3.3)** *Let \(\mathbf F_k\in\mathcal A_J(k)\) for \(k\le q\), and let \(\sum_j\eta_j\le1\). Then \(\Phi=\sum_k\mathbf F_k\) satisfies \(|\Phi'|\le2\) and \(|\Phi(t,c)-\Phi(t,c')|\le C|c-c'|\).* By (2.2) \(|\Phi'|\le1+\sum\eta_k\). By (2.3) and (2.4) every \((\mathbf j_t,\beta)\) belongs to at most two of the sets \(\mathcal N_J(k)\cup\mathcal C_J(k)\), so \(|\Phi(t,\beta^e)-\Phi(t,\beta)|\le3r(\beta)\) for the sums of the node values. If \(c\in\beta^1\), \(c'\in\beta^2\), we add these estimates over all nodes on the paths from \(\beta\) to \(c\) and to \(c'\); the sum of the numbers \(r(\cdot)\) is at most \(2(m-1)\sum_{i\ge\operatorname{rk}\beta}R^{-i}\le Cr(\beta)\).

**Proposition 3.1 (one label).** There is a number \(c_0>0\), which depends only on \(m\) and \(R\), such that for the parameters chosen in Section 9 and for all \(k\le q\), \(l\in I_k\)
\[
\mathbb E_J\Bigl[\max_{\mathbf F\in\mathcal A_J(k)}y_l(\mathbf F)\,\Big|\,i_k=l\Bigr]\ge c_0\delta .
\]

**Proposition 3.1 implies that \(X\) contains no \((F,G,\delta)\)-system of length \(\max I_q\).** We shall have
\[
\eta_j=2^{-j}\varepsilon_0,\qquad\gamma_j\le2^{-j}\varepsilon_0,\tag{3.4}
\]
where \(\varepsilon_0=c_1\delta\) with a small constant \(c_1=c_1(m,R)>0\). For every \(J\) and \(k\) let \(\mathbf F_k^J\) be a maximizer in \(\mathcal A_J(k)\) of the functional \(y_{i_k}\), and \(\Phi_J=\sum_k\mathbf F_k^J\). By (3.3) \(\|\Phi_J-\Phi_J(0,c_*)\|\le C\). Let \(l\in I_k\) and \(j\ne k\). By (1.3), (3.2), (3.1), Lemma 2.2 and (1.4)
\[
\mathbb E_J\bigl[|y_l(\mathbf F_j^J)|\,\big|\,i_k=l\bigr]\le(\eta_j+10\gamma_j)\Bigl(\sum h|v_l|+\sum_t\sum_\beta\sum_ehr(\beta)|g_l(t,\beta^e)|\Bigr)\le C(\eta_j+\gamma_j);\tag{3.5}
\]
note that the events in the last part of Lemma 2.2 depend on all components of \(J\), but they are contained in the events that \(i_j\) is busy or active at certain windows, and these depend only on \(i_j\), which is independent of \(i_k\). So by Proposition 3.1 \(\mathbb E_J[y_{i_k}(\Phi_J)]\ge c_0\delta-C\sum_j(\eta_j+\gamma_j)\ge c_0\delta/2\), if \(c_1\) is small enough. Since \(|y_{i_k}(\Phi_J)|\le C\), we get \(\mathbb P_J(y_{i_k}(\Phi_J)\ge c_0\delta/4)\ge c_2\delta\) for \(k=1,\dots,q\), with \(c_2=c_2(m,R)>0\). Let \(\Theta(J)=\{k\le q:|y_{i_k}(\Phi_J)|\ge c_0\delta/4\}\). Since \((y_i)\) is \(G\)-null, \(\{i_k:k\in\Theta(J)\}\in\mathfrak G_{r_0}\) with \(r_0=r_0(\delta,m,R)\). This contradicts [T, Lemma 2.3], applied to \(\mathfrak G_{r_0}\), \(p_0=c_2\delta\) and \((I_j,\pi_j)_j\), if \(q\) is the number given by that lemma. \(\square\)

## 4. One label: duality and copies

In Sections 4–8 we fix \(k\le q\) and \(l\in I_k\) and prove Proposition 3.1. We write \(f=f_l\), \(\Lambda=\Lambda_k=R^\lambda\), \(\kappa=\kappa_k\), \(\mu=\mu_k\), \(\eta=\eta_k\), \(\varepsilon_1=\kappa\Lambda\), and \(v,g\) for the functions in (1.3) for \(y_l\). All \(J\) satisfy \(i_k=l\), and \(\mathbb E_J\) means \(\mathbb E_J[\,\cdot\,|\,i_k=l]\). *Busy, quiet, active, start window, unit* refer to the label \(l\).

### 4.1. Duality
Let \(\mathrm{val}_J=\max\{y_l(\mathbf F):\mathbf F\in\mathcal A_J(k)\}\).

**Lemma 4.1.** For every \(J\) there are numbers \(\varphi_J(\mathbf j,c)\) and \(D_J(t,\beta^e)\) (\(\mathbf j\) an atom in \([0,1]\), \(t\in\mathbb T\), \(\beta\) a node which is not a strand, \(e=1,2\)) such that
\[
y_l(\mathbf F)=\sum_{\mathbf j,c}h\,\mathbf F'(\mathbf j,c)\varphi_J(\mathbf j,c)+\sum_{t}\sum_{\beta,e}h\,(\mathbf F(t,\beta^e)-\mathbf F(t,\beta))\,D_J(t,\beta^e)\tag{4.1}
\]
for all functions \(\mathbf F\) which are affine on the atoms and all node values \(\mathbf F(t,\beta)\), and
\[
\mathrm{val}_J=\sum_{\mathbf j,c}h\,u_J(\mathbf j,c)|\varphi_J(\mathbf j,c)|+\sum_t\sum_{\beta,e}h\,w_J(\mathbf j_t,\beta)\,r(\beta)|D_J(t,\beta^e)| ,\tag{4.2}
\]
where \(u_J=1\) on \(\Sigma_J(k)\), \(w_J=1\) on \(\mathcal N_J(k)\cup\mathcal C_J(k)\), and \(u_J=\eta\), \(w_J=\eta\) elsewhere.

*Proof.* Let \(E\) be the space of all systems \((\mathbf F(t,\beta))_{t\in\mathbb T,\beta\in\mathbb B}\), and let \(\mathbf T:E\to\ell_\infty\) map such a system to all numbers \(\mathbf F'(\mathbf j,c)/u_J\), \((\mathbf F(t,\beta^e)-\mathbf F(t,\beta))/(w_Jr(\beta))\). The kernel of \(\mathbf T\) consists of the constants, and \(y_l\) vanishes there. So \(y_l\) is a linear functional on \(\mathbf T(E)\), its norm is \(\mathrm{val}_J\), and we extend it to \(\ell_\infty\) with the same norm. \(\square\)

For every \(J\) we fix one choice of \(\varphi_J\) and \(D_J\). It depends only on \(J\); it is made before the copies in Section 4.2 and the shift \(\tau\) in Section 6 are chosen.

Put \(T_J(\mathbf j,c)=v(\mathbf j,c)-\varphi_J(\mathbf j,c)\) for atoms \(\mathbf j\subset[0,1]\), \(T_J(\mathbf j,c)=0\) for the other atoms, and \(T_J(\mathbf j,b)=\sum_{c\in b}T_J(\mathbf j,c)\) for nodes \(b\). For \(t\in h\mathbb Z\) let \(\mathbf j_{t-},\mathbf j_{t+}\) be the atoms to the left and to the right of \(t\), and \(\Delta T_J(t,b)=T_J(\mathbf j_{t+},b)-T_J(\mathbf j_{t-},b)\). Then
\[
\Delta T_J(t,\beta^e)=h\,(g(t,\beta^e)-D_J(t,\beta^e))\quad(t\in\mathbb T),\qquad T_J(\mathbf j,C_N)=0 .\tag{4.3}
\]
Indeed, we apply (4.1) to the function \(\mathbf F\) with \(\mathbf F(t',\beta')=1\) if \(t'=t\) and \(\beta'\subset b\), and \(=0\) otherwise. By (1.3) the left side is \(\sum_{c\in b}(v(\mathbf j_{t-},c)-v(\mathbf j_{t+},c))+hg(t,b)\) (with \(v=0\) outside \([0,1]\)). The right side is \(\sum_{c\in b}(\varphi_J(\mathbf j_{t-},c)-\varphi_J(\mathbf j_{t+},c))+hD_J(t,b)\) if \(b=\beta^e\); if \(b=C_N\), the second sum in (4.1) is \(0\). Since \(g(t,C_N)=0\), \(T_J(\cdot,C_N)\) is constant in time, so it is \(0\).

Let \(m_J=\sum h|\varphi_J|+\sum_t\sum_{\beta,e}hr(\beta)|D_J(t,\beta^e)|\). Then \(m_J\le\mathrm{val}_J/\eta\), and by (1.4)
\[
\sum_{\mathbf j,c}h|T_J(\mathbf j,c)|\le1+m_J,\qquad\sum_\beta r(\beta)\sum_t\sum_e|\Delta T_J(t,\beta^e)|\le C+m_J .\tag{4.4}
\]

**The assumption for contradiction.** Let \(0<c_0\le1\) and suppose from now on that
\[
\mathbb E_J\mathrm{val}_J<c_0\delta .\tag{4.5}
\]
We shall derive a contradiction if \(c_0=c_0(m,R)\) is small enough and the parameters are as in Section 9.

### 4.2. Copies of the later labels
Let \(\mathcal J_<=I_1\times\dots\times I_{k-1}\), \(\mathcal J_>=I_{k+1}\times\dots\times I_q\) with the product laws \(\pi_<\), \(\pi_>\), so \(J=(J_<,l,J_>)\). (For \(k=1\) the set \(\mathcal J_<\) and for \(k=q\) the set \(\mathcal J_>\) consists of one point, and the corresponding sum in (4.6) is \(0\).) Let \(\mathcal E\) be the set of all start windows and of all units of \(l\). We say that \(J\) is *bad for* \(e\in\mathcal E\) if there is a conflict for \(J\) at the start window \(e\), or if the unit \(e\) is not owned in \(J\), respectively. If this is caused by a label \(i_j\) with \(j<k\) (\(j>k\)), we say that \(J_<\) (\(J_>\)) is bad for \(e\). So \(J\) is bad for \(e\) if and only if \(J_<\) or \(J_>\) is bad for \(e\). By (the proof of) Lemma 2.2
\[
\pi_<\{J_<\text{ is bad for }e\}\le\sum_{j<k}\gamma_j',\qquad\pi_>\{J_>\text{ is bad for }e\}\le\sum_{j>k}\gamma_j'=:\gamma_>.\tag{4.6}
\]
Let \(n_3=4R+1\), \(m_2=24n_3\), and
\[
\mathcal S=\mathcal J_<\times\{1,\dots,m_2\},\qquad\mathbb P=\pi_<\otimes(\text{uniform distribution}),\qquad\pi_{\min}=\min_{s\in\mathcal S}\mathbb P(s)>0 .
\]
This finite probability space depends only on \(I_1,\pi_1,\dots,I_{k-1},\pi_{k-1}\) and on \(R\). Let \(\mathbf J=(\mathbf J_1,\dots,\mathbf J_{m_2})\) be independent random elements of \(\mathcal J_>\) with the law \(\pi_>\). For \(s=(J_<,r)\in\mathcal S\) let \(J(s)=(J_<,l,\mathbf J_r)\). For \(e\in\mathcal E\) let \(r_1(e)\) be the smallest \(r\) for which \(\mathbf J_r\) is bad for \(e\) (if there is one), and
\[
\mathcal L(e)=\{(J_<,r)\in\mathcal S:\ J_<\text{ is bad for }e,\text{ or }r=r_1(e)\},\qquad\mathcal X(e)=\{s\in\mathcal S\setminus\mathcal L(e):\ J(s)\text{ is bad for }e\}.
\]
We shall have \(\sum_{j<k}\gamma'_j\le1/(24n_3)\). Then
\[
\mathbb P(\mathcal L(e))\le\frac1{12n_3}\qquad\text{for all }e\in\mathcal E\text{ and all values of }\mathbf J .\tag{4.7}
\]
If \(s=(J_<,r)\in\mathcal X(e)\), then \(\mathbf J_r\) and some \(\mathbf J_{r'}\), \(r'\ne r\), are bad for \(e\). Since \(\mathbf J_{r'}\) is independent of \(\mathbf J_r\), we have for every function \(\mathbf G\ge0\) of \(J\)
\[
\mathbb E_{\mathbf J}\mathbb E_s\bigl[1_{\mathcal X(e)}(s)\,\mathbf G(J(s))\bigr]\le m_2\gamma_>\,\mathbb E_J\mathbf G(J) .\tag{4.8}
\]
Here \(\mathbb E_s\) is the expectation on \(\mathcal S\). Note that for random \(\mathbf J\) and \(s\) the element \(J(s)\) has the law of \(J\) (under \(i_k=l\)), so \(\mathbb E_{\mathbf J}\mathbb E_s\mathbf G(J(s))=\mathbb E_J\mathbf G(J)\).

**Until the end of Section 7 the value of \(\mathbf J\) is fixed.** We write \(\varphi_s,D_s,T_s\) for \(\varphi_{J(s)}\) etc., \(\mathbb E=\mathbb E_s\), and
\[
B_{\mathbf J}=3+\mathbb E\Bigl[\sum_{\mathbf j,c}h|T_s(\mathbf j,c)|+\sum_\beta r(\beta)\sum_t\sum_e|\Delta T_s(t,\beta^e)|+m_{J(s)}\Bigr],\qquad\mathbb E_{\mathbf J}B_{\mathbf J}\le\frac C\eta=:B .\tag{4.9}
\]
The last inequality follows from (4.4), (4.5) and \(m_J\le\mathrm{val}_J/\eta\). All estimates below are linear in \(B_{\mathbf J}\).

## 5. Static weights

In this section \((\mathcal S,\mathbb P)\) is any finite probability space with \(\mathbb P(s)>0\) for all \(s\). For \(n:\mathcal S\to\mathbb R\) and \(u\in\{\frac13,\frac23\}\) let
\[
\Psi_u(n)=\max\{\mathbb E[an]:\ 0\le a\le1,\ \mathbb Ea=1-u\},\qquad\pi(n)=3\Psi_{1/3}(n)-3\Psi_{2/3}(n).
\]
So \(\pi(n)\) is the mean of the middle third of the values of \(n\). The functions \(\Psi_u\) are convex, homogeneous of degree 1, and \(|\Psi_u(n)-\Psi_u(n')|\le\mathbb E|n-n'|\). Hence \(\pi(tn)=t\pi(n)\) for \(t\ge0\), and \(|\pi(n)-\pi(n')|\le6\,\mathbb E|n-n'|\). There are a number \(q_u\) and a maximizer \(a_u\) with \(a_u=1\) on \(\{n>q_u\}\), \(a_u=0\) on \(\{n<q_u\}\), \(a_u\) constant on \(\{n=q_u\}\), and we can take \(q_{1/3}\le q_{2/3}\) and \(a_{1/3}\ge a_{2/3}\). Let
\[
b_n=3(a_{1/3}-a_{2/3}).\qquad\text{Then }0\le b_n\le3,\quad\mathbb Eb_n=1,\quad\mathbb E[b_nn]=\pi(n),\quad b_n=0\text{ outside }\{q_{1/3}\le n\le q_{2/3}\}.\tag{5.1}
\]
\(b_n\) depends only on the direction of \(n\): \(b_{tn}=b_n\) for \(t>0\) (we make the choice so).

**Lemma 5.1.** Let \(\mathcal P\) be a finite forest, \(\mathrm{succ}(P)\) the set of the children of \(P\), and let \(N(P),\lambda(P):\mathcal S\to\mathbb R\) be functions with \(N(P)=\lambda(P)+\sum_{P'\in\mathrm{succ}(P)}N(P')\) for all \(P\in\mathcal P\). Then
\[
\sum_{P\in\mathcal P}\sum_{P'\in\mathrm{succ}(P)}\bigl|\mathbb E[b_{N(P)}N(P')]-\pi(N(P'))\bigr|\le12\sum_{P\in\mathcal P}\mathbb E|\lambda(P)| .
\]
*Proof.* Let \(a_u\) belong to \(n=N(P)\). Then \(\Psi_u(N(P'))-\mathbb E[a_uN(P')]\ge0\), and
\[
\sum_{P'\in\mathrm{succ}(P)}\bigl(\Psi_u(N(P'))-\mathbb E[a_uN(P')]\bigr)=\sum_{P'}\Psi_u(N(P'))-\Psi_u(N(P))+\mathbb E[a_u\lambda(P)].
\]
We sum over \(P\); the right sides give at most \(-\sum_{P\text{ root}}\Psi_u(N(P))+\sum_P\mathbb E|\lambda(P)|\le2\sum_P\mathbb E|\lambda(P)|\), since \(N(P)\) is the sum of \(\lambda(P'')\) over \(P''=P\) and all descendants \(P''\) of \(P\). The left side of the lemma is at most \(3\) times the sum of these bounds for \(u=\frac13\) and \(u=\frac23\). \(\square\)

**Lemma 5.2.** Let \(n:\mathcal S\to\mathbb R\) and \(\mathcal L\subset\mathcal S\), \(\mathbb P(\mathcal L)\le\frac1{12}\). There is \(a=a_{\mathcal L,n}:\mathcal S\to\mathbb R\) with
\[
0\le a\le4,\qquad a=0\ \text{on }\mathcal L,\qquad\mathbb Ea=1,\qquad\mathbb E[an]=\pi(n).
\]
*Proof.* Let \(p=\mathbb E[b_n1_{\mathcal L}]\le\frac14\). If \(p=0\), let \(a=b_n1_{\mathcal S\setminus\mathcal L}\). Let \(p>0\) and \(z=p^{-1}\mathbb E[b_n1_{\mathcal L}n]\in[q_{1/3},q_{2/3}]\). The functions \(e_-=(1-a_{1/3})1_{\mathcal S\setminus\mathcal L}\) and \(e_+=a_{2/3}1_{\mathcal S\setminus\mathcal L}\) have values in \([0,1]\), \(\mathbb Ee_\pm\ge\frac13-\frac1{12}=\frac14\), \(n\le q_{1/3}\) where \(e_->0\), and \(n\ge q_{2/3}\) where \(e_+>0\). So \(d_\pm=e_\pm/\mathbb Ee_\pm\le4\), and \(\mathbb E[d_-n]\le z\le\mathbb E[d_+n]\). Choose \(\theta\in[0,1]\) with \(\theta\,\mathbb E[d_-n]+(1-\theta)\mathbb E[d_+n]=z\), and let \(a=b_n1_{\mathcal S\setminus\mathcal L}+p(\theta d_-+(1-\theta)d_+)\). \(\square\)

The point is that the mean \(\pi(n)\) does not depend on \(\mathcal L\). We fix one choice of \(a_{\mathcal L,n}\) for all \(\mathcal L,n\), with \(a_{\mathcal L,tn}=a_{\mathcal L,n}\) for \(t>0\). If \(n_1,n_2,n_3:\mathcal S\to\mathbb R\) and \(\mathbb E|n_i-n_{i'}|\le\varepsilon\) for all \(i,i'\), then
\[
\bigl|\mathbb E[(a_{\mathcal L,n_1}-a_{\mathcal L',n_2})n_3]\bigr|\le14\,\varepsilon ,\tag{5.2}
\]
since \(|\mathbb E[a_{\mathcal L,n_1}n_3]-\pi(n_1)|=|\mathbb E[a_{\mathcal L,n_1}(n_3-n_1)]|\le4\varepsilon\), the same for \(n_2\), and \(|\pi(n_1)-\pi(n_2)|\le6\varepsilon\).

## 6. Flows, potentials and energies

### 6.1. Test windows, masses, variation
Let \(\tau\in h\mathbb Z\cap[0,R^{n_*})\); it will be chosen in 6.5, after the \(T_s\). From now on *windows* are windows of the shifted grids \(\tau+\mathcal G_n\) (*test windows*), except when we speak of \(k\)-windows (which belong to the grids \(\mathcal G_n\) and which define the status of \(l\)). *Long windows* are \(\Lambda\)-windows, *short windows* are \(R\)-windows, both with respect to \(\tau+\mathcal G_n\). They form two forests \(\mathcal W_\Lambda\) and \(\mathcal W_R\). Statements for \(\mathcal W_{\tilde\Lambda}\) hold for \(\tilde\Lambda\in\{\Lambda,R\}\). A *window at \(\beta\)* is a window \((I,\beta)\) with \(|I|=\tilde\Lambda r(\beta)\), \(\beta\) not a strand. For such a window \(W=(I,\beta)\) the pairs \((I,\beta^1),(I,\beta^2)\) are called its *halves*. Let \(\mathcal W^+_{\tilde\Lambda}\) be the set of all windows and all halves. Every element \(Y\) of \(\mathcal W_{\tilde\Lambda}^+\) which is not a final window is divided into *parts*: a window at \(\beta\) into its two halves (*cell splitting*); a half \((I,\beta^e)\) which is not a window, a window \((I,c)\) at a strand, and a window \((I,C_N)\) with \(|I|>\tilde\Lambda r(C_N)\) into the pairs \((I',\cdot)\), \(I'\subset I\), \(|I'|=|I|/R\), \(I'\cap(0,1)\ne\emptyset\) (*time splitting*).

For an interval \(I\) with end points in \(h\mathbb Z\) and a node \(b\) let
\[
N_s(I,b)=\sum_{\mathbf j\subset I}hT_s(\mathbf j,b),\qquad\theta_{\mathbf j}(b)=\varepsilon_*\frac{|b|}{|C_N|}\ (\mathbf j\subset[0,1]),\quad\theta_{\mathbf j}(b)=0\ \text{(other atoms)},\qquad\varepsilon_*=\frac1{n_*+2},
\]
\[
\rho_{\mathbf j}(b)=\mathbb E|T_s(\mathbf j,b)|+\theta_{\mathbf j}(b),\qquad\rho(I,b)=\mathbb E|N_s(I,b)|+\sum_{\mathbf j\subset I}h\theta_{\mathbf j}(b),\qquad n_s(I,b)=N_s(I,b)/\rho(I,b).
\]
We write \(N_s(Y),\rho(Y),n_s(Y)\) for \(Y=(I,b)\), and \(n(Y)=(n_s(Y))_{s\in\mathcal S}\). If \(I\) meets \((0,1)\), then \(\rho(I,b)>0\), and
\[
\mathbb E|n_s(Y)|\le1,\qquad|n_s(Y)|\le\pi_{\min}^{-1}.\tag{6.1}
\]
\(N_s\) is additive, and \(\rho(I,b)\le\sum_i\rho(I_i,b_i)\) if \(I\times b\) is the disjoint union (up to end points) of the \(I_i\times b_i\). For \(Y\in\mathcal W^+_{\tilde\Lambda}\) with the parts \(Y'\) let \(\mathrm{fr}(Y)=\sum_{Y'}\rho(Y')-\rho(Y)\ge0\). Then
\[
\sum_{w\text{ final}}\rho(w)\le B_{\mathbf J},\qquad\sum_{Y}\mathrm{fr}(Y)\le B_{\mathbf J}.\tag{6.2}
\]
For a node \(\beta\) which is not a strand and an interval \(I\) let
\[
H(I,\beta)=\sum_{t\in h\mathbb Z,\ t\in\operatorname{int}I}\ \sum_{e=1,2}\bigl(\mathbb E|\Delta T_s(t,\beta^e)|+|\theta_{\mathbf j_{t+}}(\beta^e)-\theta_{\mathbf j_{t-}}(\beta^e)|\bigr).
\]
By (4.9)
\[
\sum_\beta r(\beta)H(\mathbb R,\beta)\le CB_{\mathbf J}.\tag{6.3}
\]
Let \(\mathbf j\subset I\) be an atom. Since \(N_s(I,b)-|I|T_s(\mathbf j,b)=\sum_{\mathbf j'\subset I}h(T_s(\mathbf j',b)-T_s(\mathbf j,b))\), we have
\[
\sum_{e}\bigl|\rho(I,\beta^e)-|I|\rho_{\mathbf j}(\beta^e)\bigr|\le|I|H(I,\beta),\qquad\bigl|\rho(I,\beta)-|I|\rho_{\mathbf j}(\beta)\bigr|\le|I|H(I,\beta).\tag{6.4}
\]
For a window \(W=(I,\beta)\) at \(\beta\) let \(\rho^\Sigma(W)=\rho(I,\beta^1)+\rho(I,\beta^2)=\rho(W)+\mathrm{fr}(W)\),
\[
\bar w_e(W)=\frac{\rho(I,\beta^e)}{\rho^\Sigma(W)},\qquad\bar q(W)=\frac{\rho(I,\beta^1)\rho(I,\beta^2)}{\rho^\Sigma(W)}\le\min_e\rho(I,\beta^e),\qquad\Delta n_s(W)=n_s(I,\beta^1)-n_s(I,\beta^2).
\]
Then
\[
\bar w_2N_s(I,\beta^1)-\bar w_1N_s(I,\beta^2)=\bar q(W)\,\Delta n_s(W).\tag{6.5}
\]

### 6.2. Potentials
For \(t\in h\mathbb Z\) let \(\mathbf j(t)=\mathbf j_{t+}\) if \(0\le t<1\), the first atom of \([0,1]\) if \(t<0\), and the last atom of \([0,1]\) if \(t\ge1\); \(\rho_t(b)=\rho_{\mathbf j(t)}(b)>0\),
\[
w_e(t,\beta)=\frac{\rho_t(\beta^e)}{\rho_t(\beta^1)+\rho_t(\beta^2)}.
\]
For nodes \(b'\subset b\) let \(\omega_t(b'|b)\) be the product of the weights \(w\) along the path from \(b\) to \(b'\). Since \(\rho_t(\beta)\le\rho_t(\beta^1)+\rho_t(\beta^2)\),
\[
\rho_t(b)\,\omega_t(b'|b)\le\rho_t(b').\tag{6.6}
\]
Let \(P(t,b)=\sum_{c\in b}\omega_t(\{c\}|b)f(t,c)\). So \(P(t,\{c\})=f(t,c)\), \(P(t,\beta)=w_1P(t,\beta^1)+w_2P(t,\beta^2)\), and \(P(\cdot,b)\) is constant for \(t\le0\) and for \(t\ge1\). Let
\[
u_\beta(t)=P(t,\beta^1)-P(t,\beta^2).\qquad\text{By (1.1)}\quad|u_\beta(t)|\le r(\beta),\quad|P(t,b)-f(t,c)|\le r(b)\ (c\in b).\tag{6.7}
\]
For a function \(\phi\) on \(h\mathbb Z\) and \(I=[t_0,t_1]\) let \([\phi]_I=\phi(t_1)-\phi(t_0)\). For \(Y=(I,b)\in\mathcal W^+_{\tilde\Lambda}\) let
\[
x(Y)=\frac{[P(\cdot,b)]_I}{|I|},\qquad x^p(Y)=\sum_{c\in b}\omega_{t_0}(\{c\}|b)\frac{[f(\cdot,c)]_I}{|I|},\qquad z(Y)=x(Y)-x^p(Y).
\]
So \(x^p(Y)\) is an average of slopes of strands, and \(z(Y)\) comes from the change of the weights. Since \(|I|z(Y)=\sum_c(\omega_{t_1}-\omega_{t_0})(\{c\}|b)f(t_1,c)\) is a difference of two averages of \(f(t_1,\cdot)\) over \(b\),
\[
|z(Y)|\le r(b)/|I|\le1/\tilde\Lambda\ (\text{for all }Y=(I,b)\in\mathcal W^+_{\tilde\Lambda}\text{ for which }b\text{ is not a strand}),\qquad|x(Y)|\le2.\tag{6.8}
\]
For strands \(z(I,\{c\})=0\). For a window \(W=(I,\beta)\) at \(\beta\) let \(\upsilon(W)=x(I,\beta^1)-x(I,\beta^2)=[u_\beta]_I/|I|\). With
\[
\sigma^1(t)=w_2(t,\beta),\qquad\sigma^2(t)=-w_1(t,\beta)\qquad\text{we have}\qquad P(t,\beta^e)-P(t,\beta)=\sigma^e(t)u_\beta(t),\quad x(I,\beta^e)-x(W)=\frac{[\sigma^eu_\beta]_I}{|I|}.\tag{6.9}
\]
Let \(V(W)=\max\{|w_1(t,\beta)-\bar w_1(W)|:t=\min I,\max I\}\), and let \(I^\bullet\) be the union of \(I\) and the atom to the right of \(I\). Then
\[
\rho^\Sigma(W)\,V(W)\le|I|\,H(I^\bullet,\beta),\qquad\sum_{W\in\mathcal W_{\tilde\Lambda}\text{ at nodes}}\frac{\rho^\Sigma(W)V(W)}{\tilde\Lambda}\le CB_{\mathbf J}.\tag{6.10}
\]
For the first part we use, for \(a,b\ge0<a+b\), \(A,A'\ge0<A+A'\) and \(c>0\),
\[
\Bigl|\frac a{a+b}-\frac A{A+A'}\Bigr|=\frac{|a(A'-cb)-b(A-ca)|}{(a+b)(A+A')}\le\frac{|A-ca|+|A'-cb|}{A+A'}\tag{6.11}
\]
with \(a=\rho_t(\beta^1)\), \(b=\rho_t(\beta^2)\), \(A=\rho(I,\beta^1)\), \(A'=\rho(I,\beta^2)\), \(c=|I|\), and (6.4) for \(I^\bullet\); note that \(\mathbf j(t)\subset I^\bullet\) for both end points \(t\) of \(I\), because \(I\) meets \((0,1)\), and that (6.4) remains true with \(\mathbf j\subset I^\bullet\) and \(H(I^\bullet,\beta)\) on the right side. The second part follows from \(|I|=\tilde\Lambda r(\beta)\) and (6.3).

### 6.3. Three estimates
A *skeleton* is a set \(\mathcal Q\subset\mathcal W_{\tilde\Lambda}^+\) that contains all roots. For \(Q\in\mathcal Q\) let \(\mathrm{ends}(Q)\) be the set of the maximal elements of \(\mathcal Q\) strictly below \(Q\) and of those final windows \(w\subset Q\), \(w\neq Q\), which are not contained in such an element. So \(Q\) is the disjoint union of its ends if \(Q\) is not final. Final windows have no ends. In Lemma 6.1, in Lemma 6.2 and in (6.15) the sums over \(Q\in\mathcal Q\) run through the elements \(Q\) of \(\mathcal Q\) which are not final. Every final window which is not in \(\mathcal Q\) is an end of exactly one \(Q\).

**Lemma 6.1 (energy of the splittings).** For every skeleton \(\mathcal Q\)
\[
\sum_{Q\in\mathcal Q}\sum_{E\in\mathrm{ends}(Q)}\rho(E)\,\mathbb E|n_s(E)-n_s(Q)|^2\le2\pi_{\min}^{-2}B_{\mathbf J},\qquad\sum_{W\in\mathcal W_{\tilde\Lambda}\text{ at nodes}}\bar q(W)\,\mathbb E|\Delta n_s(W)|^2\le2\pi_{\min}^{-2}B_{\mathbf J}.
\]
*Proof.* For fixed \(s\)
\[
\sum_{E}\rho(E)(n_s(E)-n_s(Q))^2=\sum_E\frac{N_s(E)^2}{\rho(E)}-\frac{N_s(Q)^2}{\rho(Q)}+n_s(Q)^2\Bigl(\sum_E\rho(E)-\rho(Q)\Bigr).
\]
We sum over \(Q\). The first two terms telescope, and by (6.1) their sum is at most \(\pi_{\min}^{-2}\sum_w\rho(w)\), \(w\) final. The sum of the last terms is at most \(\pi_{\min}^{-2}\sum_Q(\sum_E\rho(E)-\rho(Q))\le\pi_{\min}^{-2}\sum_w\rho(w)\). For the second estimate take \(\mathcal Q=\mathcal W_{\tilde\Lambda}^+\) and note that \(\sum_e\rho(I,\beta^e)(\nu_e-\nu)^2\ge\bar q(W)(\nu_1-\nu_2)^2\) for all \(\nu,\nu_1,\nu_2\in\mathbb R\). \(\square\)

**Lemma 6.2 (convex potentials).** Let \(\Psi\ge0\) be a convex function on \(\mathbb R\) with \(\Psi(0)=0\) and let \(\psi(x)\) be subgradients of \(\Psi\), \(|\psi|\le A\). Let \(\mathfrak B(y|x)=\Psi(y)-\Psi(x)-\psi(x)(y-x)\ge0\). Then for every skeleton \(\mathcal Q\subset\mathcal W^+_{\tilde\Lambda}\)
\[
\sum_{Q\in\mathcal Q}\Bigl|\sum_{E\in\mathrm{ends}(Q)}\rho(E)\Psi(x(E))-\rho(Q)\Psi(x(Q))-\sum_{E\in\mathrm{ends}(Q)}\rho(E)\mathfrak B(x(E)|x(Q))-\varrho_Q\Psi(x(Q))\Bigr|\le CA\tilde\Lambda B_{\mathbf J},\tag{6.12}
\]
\(\varrho_Q=\sum_E\rho(E)-\rho(Q)\ge0\), and
\[
\sum_{Q\in\mathcal Q}\sum_{E\in\mathrm{ends}(Q)}\rho(E)\,\mathfrak B(x(E)|x(Q))\le\sum_{w\text{ final}}\rho(w)\Psi(x(w))+CA\tilde\Lambda B_{\mathbf J}.\tag{6.13}
\]
*Proof.* The expression between the bars in (6.12) is \(\psi(x(Q))\sum_E\rho(E)(x(E)-x(Q))\). Let \(\mathcal Y(Q)\) be the set of all \(Y\in\mathcal W_{\tilde\Lambda}^+\), \(Y\subset Q\), which are not contained in an end of \(Q\). For \(Y\in\mathcal W_{\tilde\Lambda}^+\), not final, let \(\mathrm{lin}(Y)=\sum_{Y'}\rho(Y')(x(Y')-x(Y))\), the sum over the parts of \(Y\). Then
\[
\sum_{E}\rho(E)(x(E)-x(Q))=\sum_{Y\in\mathcal Y(Q)}\bigl(\mathrm{lin}(Y)+\mathrm{fr}(Y)(x(Y)-x(Q))\bigr),
\]
because \(\mathrm{lin}(Y)+\mathrm{fr}(Y)(x(Y)-x(Q))=\sum_{Y'}\rho(Y')(x(Y')-x(Q))-\rho(Y)(x(Y)-x(Q))\). The sets \(\mathcal Y(Q)\) are disjoint. By (6.8) and (6.2) it remains to show \(\sum_Y|\mathrm{lin}(Y)|\le C\tilde\Lambda B_{\mathbf J}\).

*Cell splitting.* Let \(Y=W=(I,\beta)\) be a window at \(\beta\). Since \(\bar w_1\sigma^1+\bar w_2\sigma^2=\bar w_1w_2-\bar w_2w_1=\bar w_1-w_1\), (6.9) gives
\[
\mathrm{lin}(W)=\rho^\Sigma(W)\,|I|^{-1}[(\bar w_1(W)-w_1(\cdot,\beta))u_\beta]_I,\qquad|\mathrm{lin}(W)|\le2\rho^\Sigma(W)V(W)r(\beta)/|I|,\tag{6.14}
\]
and the sum over \(W\) is at most \(CB_{\mathbf J}\) by (6.10).

*Time splitting.* Let \(Y=(I,b)\) have the parts \((I',b)\). If \(I'\subset I\), \(|I'|=|I|/R\), does not meet \((0,1)\), then \(\rho(I',b)=0\) and \([P(\cdot,b)]_{I'}=0\). So we may sum over all these \(I'\), and \(\sum_{I'}|I'|(x(I',b)-x(I,b))=0\). Let \(\mathbf j\subset I\cap[0,1]\) be an atom. Then \(\mathrm{lin}(Y)=\sum_{I'}(\rho(I',b)-|I'|\rho_{\mathbf j}(b))(x(I',b)-x(I,b))\). If \(Y=(I,\beta^e)\) is a half of a window at \(\beta\), then \(|\mathrm{lin}(Y)|\le4|I|H(I,\beta)\) as in (6.4), and the sum is at most \(C\tilde\Lambda\sum r(\beta)H(\mathbb R,\beta)\le C\tilde\Lambda B_{\mathbf J}\). If \(b=\{c\}\) is a strand, \(c=\beta^e\), \(I\in\tau+\mathcal G_n\), \(n\ge N+1-\tilde\lambda\) (\(\tilde\Lambda=R^{\tilde\lambda}\)), then also \(|\mathrm{lin}(Y)|\le4|I|H(I,\beta)\) (only the variation of \(T_s(\cdot,c)\) is needed), and the sum over \(I\) and \(n\) is at most \(CR^{\tilde\lambda-N-1}H(\mathbb R,\beta)\le C\tilde\Lambda r(\beta)H(\mathbb R,\beta)\). If \(b=C_N\), then \(T_s(\cdot,C_N)=0\) and \(|\mathrm{lin}(Y)|\le4\varepsilon_*\cdot2\); there are at most \(2(n_*+2)\) such \(Y\) with a time splitting of the third kind, because at most two intervals of length \(\ge1\) of a grid meet \((0,1)\). (The intervals of length less than \(1\) do not occur: \(|I|>\tilde\Lambda r(C_N)=\tilde\Lambda/R\ge1\).)

This proves (6.12). For (6.13) we sum the identity in (6.12) over \(Q\): the terms \(\rho\Psi(x)\) telescope to \(\sum\rho(w)\Psi(x(w))\) over final windows minus the sum over the roots, which is \(\ge0\), and \(\varrho_Q\Psi(x(Q))\ge0\). \(\square\)

For \(A>0\) let \(\Phi_A(x)=x^2\) if \(|x|\le A\) and \(\Phi_A(x)=2A|x|-A^2\) if \(|x|>A\). Then \(|\Phi_A'|\le2A\), \(\Phi_A(x)\le2A|x|\), and \(\mathfrak B(y|x)=(y-x)^2\) if \(|x|,|y|\le A\). Since \(|x(w)|=|f'(w)|\le1\) for final \(w\), (6.13) gives for every skeleton
\[
\sum_Q\sum_{E\in\mathrm{ends}(Q)}\rho(E)\,\mathfrak B_{\Phi_A}(x(E)|x(Q))\le CA\tilde\Lambda B_{\mathbf J}.\tag{6.15}
\]

**Lemma 6.3 (change of the weights).**
\[
\sum_{Y}\rho(Y)z(Y)^2\le\frac{C}{\tilde\Lambda}B_{\mathbf J},\qquad\text{where \(Y\) runs through all windows at nodes in \(\mathcal W_{\tilde\Lambda}\) and all their halves.}
\]
*Proof.* Let \(Y=(I,b)\), \(I=[t_0,t_1]\), \(|I|=\tilde\Lambda r(\beta)\), \(b\in\{\beta,\beta^1,\beta^2\}\); we may assume that \(b\) is not a strand. So \(r(\beta)/R\le r(b)\le r(\beta)\). Let \(\delta(b')=|w_1(t_1,b')-w_1(t_0,b')|\le1\) for nodes \(b'\subset b\) (not strands). By induction from the strands to \(b\)
\[
|I|\,z(Y)=\sum_c(\omega_{t_1}-\omega_{t_0})(\{c\}|b)f(t_1,c)=\sum_{b'\subset b}\omega_{t_0}(b'|b)\,(w_1(t_1,b')-w_1(t_0,b'))\,u_{b'}(t_1).\tag{6.16}
\]
For every rank the nodes \(b'\subset b\) of this rank on a path number at most \(m-1\), so \(\sum_{b'\subset b}\omega_{t_0}(b'|b)r(b')^{1/2}\le Cr(b)^{1/2}\). By the Cauchy–Schwarz inequality and \(|u_{b'}|\le r(b')\), \(\delta^2\le\delta\),
\[
|I|^2z(Y)^2\le Cr(b)^{1/2}\sum_{b'\subset b}\omega_{t_0}(b'|b)\,\delta(b')\,r(b')^{3/2} .
\]
By (6.4) \(\rho(Y)\le|I|\rho_{t_0}(b)+|I|H(I,b)\) (note \(\mathbf j(t_0)\subset I\)). By (6.6), and by (6.11) with \(c=1\), \(\rho_{t_0}(b)\omega_{t_0}(b'|b)\delta(b')\le\rho_{t_0}(b')\delta(b')\le H(I^\bullet,b')\). For the other term we use \(|I||z(Y)|\le r(b)\). So
\[
\rho(Y)z(Y)^2\le\frac C{\tilde\Lambda r(b)}\Bigl(r(b)^{1/2}\sum_{b'\subset b}r(b')^{3/2}H(I^\bullet,b')+r(b)^2H(I,b)\Bigr).
\]
For fixed \(b\) we sum over \(I\), and then over \(b\). Since \(\sum_{b\supset b'}(r(b')/r(b))^{1/2}\le C\), we get at most \(C\tilde\Lambda^{-1}\sum_{b'}r(b')H(\mathbb R,b')\). \(\square\)

### 6.4. Quiet, mild and large windows
A long window \(W=(I,b)\) is *quiet* if there is a \(k\)-window \((K,b)\) with \(|K|=|I|\), \(\operatorname{int}K\cap\operatorname{int}I\ne\emptyset\), at which \(l\) is quiet. Then \(I\subset K^*\), and so
\[
\operatorname{osc}_If(\cdot,c)\le\kappa|I|\quad(c\in b)\qquad\text{if \(W=(I,b)\) is quiet}.\tag{6.17}
\]
Otherwise \(W\) is *busy*; then \(l\) is busy at all \(k\)-windows \((K,b)\), \(|K|=|I|\), \(\operatorname{int}K\cap\operatorname{int}I\neq\emptyset\). The roots are quiet. A long window \(W=(I,\beta)\) at a node \(\beta\) is *mild* if \(\operatorname{osc}_If(\cdot,c)\le R^2\kappa|I|\) for all \(c\in\beta\). Recall \(\varepsilon_1=\kappa\Lambda\).

**Lemma 6.4.** (i) \(\displaystyle\sum_{W\text{ long, at nodes, mild}}\bar q(W)\upsilon(W)^2\le C(\varepsilon_1+\Lambda^{-1})B_{\mathbf J}\).
(ii) Let \(\mathcal P\) be the set of all quiet long windows, a skeleton. Then \(\displaystyle\sum_{P\in\mathcal P}\ \sum_{P'\in\mathrm{ends}(P)\cap\mathcal P}\rho(P')|x(P')-x(P)|^2\le C(\varepsilon_1+\Lambda^{-1})B_{\mathbf J}\).

*Proof.* (i) Let \(\kappa'=R^2\kappa\), \(W=(I,\beta)\) mild, \(x_e=x(I,\beta^e)\), \(z_e=z(I,\beta^e)\). Then \(|x^p(I,\beta^e)|\le\kappa'\). *Case 1: \(|z_1|,|z_2|\le\kappa'\) and \(V(W)\le\kappa'\Lambda/2\).* Then \(|x_e|\le2\kappa'\), and by (6.14) \(|x(W)|\le2\kappa'+2V(W)r(\beta)/|I|\le3\kappa'\). For \(A=3\kappa'\) we have \(\sum_e\rho(I,\beta^e)\mathfrak B_{\Phi_A}(x_e|x(W))\ge\bar q(W)\upsilon(W)^2\). By (6.15) for \(\mathcal Q=\mathcal W^+_\Lambda\) these windows contribute at most \(C\kappa'\Lambda B_{\mathbf J}\). *Case 2: \(|z_e|>\kappa'\) for some \(e\).* Then \(\upsilon(W)^2\le8\kappa'^2+4z_1^2+4z_2^2\le12(z_1^2+z_2^2)\) and \(\bar q(W)\le\rho(I,\beta^e)\). So Lemma 6.3 gives \(C\Lambda^{-1}B_{\mathbf J}\). *Case 3: \(|z_1|,|z_2|\le\kappa'\) and \(V(W)>\kappa'\Lambda/2\).* Then \(\upsilon(W)^2\le16\kappa'^2\) and \(\bar q(W)\le\rho^\Sigma(W)\le2\rho^\Sigma(W)V(W)/(\kappa'\Lambda)\). By (6.10) these windows contribute at most \(C\kappa' B_{\mathbf J}\).

(ii) By (6.17) \(|x^p(P)|\le\kappa\) for \(P\in\mathcal P\). If \(|z(P)|,|z(P')|\le\kappa\), then \(|x(P)|,|x(P')|\le2\kappa\), and (6.15) with \(A=2\kappa\), \(\mathcal Q=\mathcal P\) gives at most \(C\kappa\Lambda B_{\mathbf J}\). Otherwise \(|x(P')-x(P)|^2\le8\kappa^2+4z(P')^2+4z(P)^2\le12(z(P')^2+z(P)^2)\). Now \(\sum\rho(P')z(P')^2\le C\Lambda^{-1}B_{\mathbf J}\): for windows at nodes by Lemma 6.3; for strands \(z=0\); for the (at most \(2(n_*+2)\)) windows \((I,C_N)\), \(|I|>L_{C_N}\), we have \(|z|\le\Lambda^{-1}\) and \(\rho\le\varepsilon_*\). Finally, for the sums over the \(P\in\mathcal P\) which are not final (final windows have no ends), \(\sum_{P}z(P)^2\sum_{P'}\rho(P')\le\sum_Pz(P)^2\rho(P)+\Lambda^{-2}\sum_P(\sum_{E\in\mathrm{ends}(P)}\rho(E)-\rho(P))\le C\Lambda^{-1}B_{\mathbf J}\). \(\square\)

Now let \(A_2\in(0,\frac18]\). A short window \(Y\in\mathcal W_R\) is *large* if there is a short window \(Y_1\supset Y\) with \(|x(Y_1)|\ge2A_2\) such that \(|x|>A_2\) at all short windows \(Y''\), \(Y\subset Y''\subset Y_1\). If \(Y\) is large, let \(\mathrm{top}(Y)\) be the largest short window \(Y_1\supset Y\) such that all windows between \(Y\) and \(Y_1\) are large. The parent of a top is not large, so \(|x(Y_1)|\ge2A_2\) for every top \(Y_1\). An *exit* is a short window which is not large and whose parent is large; there \(|x|\le A_2\). If \(Y\) is not large, then \(|x(Y)|<2A_2\). Since \(|x|\le4R^{-n_*}\) at the roots, the roots are not large (\(n_*\) is so large that \(4R^{-n_*}<A_2\), see Section 9).

**Lemma 6.5.** (i) \(\displaystyle\sum_{Y\text{ top}}\rho(Y)+\sum_{Y\text{ exit}}\rho(Y)\le CA_2^{-1}B_{\mathbf J}\).
(ii) Let \(\mathcal W'\) be the set of all long windows \(W=(I,\beta)\) at nodes such that no short window \((\hat I,\beta)\) at \(\beta\) with \(\hat I\subset I\) is large. Then \(\displaystyle\sum_{W\in\mathcal W'}\bar q(W)\upsilon(W)^2\le C\bigl(A_2+A_2^{-1}\Lambda^{-1}\bigr)B_{\mathbf J}\).

*Proof.* (i) Let \(\Psi(x)=\max(|x|-A_2,0)\), \(|\psi|\le1\), and for \(Y\in\mathcal W_R\), not final, let \(D(Y)=\sum_{Y'}\rho(Y')\Psi(x(Y'))-\rho(Y)\Psi(x(Y))\), the sum over the children. By (6.12) for \(\mathcal Q=\mathcal W_R\) we have \(D(Y)\ge-\mathrm{err}(Y)\), \(\sum_Y\mathrm{err}(Y)\le CB_{\mathbf J}\). So
\[
\sum_{Y\text{ not large}}D(Y)\le\sum_YD(Y)+\sum_Y\mathrm{err}(Y)\le\sum_{w\text{ final}}\rho(w)\Psi(x(w))+CB_{\mathbf J}\le CB_{\mathbf J}.
\]
On the left side the terms \(\rho\Psi(x)\) of the windows which are not large and not final cancel, except those of the roots and of the exits, which are \(0\). There remain the terms \(\rho(Y)\Psi(x(Y))\ge A_2\rho(Y)\) of the tops and non-negative terms of final windows. So \(A_2\sum_{\text{tops}}\rho(Y)\le CB_{\mathbf J}\). Every exit lies below exactly one top \(Y_1\) such that all windows between \(Y_1\) and the parent of the exit are large; the exits that belong to \(Y_1\) are disjoint, and the sum of their masses is at most \(\rho(Y_1)+\sum\mathrm{fr}(Y)\), where \(Y\) runs through the elements of \(\mathcal W_R^+\) between. These sets of \(Y\) are disjoint for different tops. So (6.2) gives the estimate for the exits.

(ii) For short windows \(Y=(\hat I,\beta)\) at \(\beta\) we write \(\hat q=\bar q(Y)\), \(\hat\upsilon=\upsilon(Y)\). Let \(Y\) be not large. We call it *good* if \(|x(\hat I,\beta^e)|\le4A_2\) for \(e=1,2\), otherwise a *jump*. By (6.15) with \(A=4A_2\), \(\tilde\Lambda=R\), \(\mathcal Q=\mathcal W_R^+\)
\[
\sum_{Y\text{ good}}\hat q\,\hat\upsilon^2\le CA_2B_{\mathbf J},\qquad\sum_{Y\text{ jump}}\hat q\le CA_2^{-1}B_{\mathbf J}.
\]
For the second estimate note that \(\mathfrak B_{\Phi_A}(y|x)\ge4A_2^2\) if \(|x|\le2A_2\), \(|y|\ge4A_2=A\), and \(\hat q\le\rho(\hat I,\beta^e)\). Let \(W=(I,\beta)\in\mathcal W'\). The function \(Q(a,b)=ab/(a+b)\) has partial derivatives in \([0,1]\). So by (6.4) (both quotients are compared with \(Q(\rho_{\mathbf j}(\beta^1),\rho_{\mathbf j}(\beta^2))\), \(\mathbf j\subset\hat I\cap[0,1]\))
\[
\Bigl|\frac{\bar q(W)}{|I|}-\frac{\hat q(Y)}{|\hat I|}\Bigr|\le2H(I,\beta)\qquad\text{for all short windows }Y=(\hat I,\beta),\ \hat I\subset I .
\]
We have \(\bar q(W)\upsilon(W)^2=\frac{\bar q(W)}{|I|}\cdot\frac{[u_\beta]_I^2}{|I|}\), \([u_\beta]_I=\sum_{\hat I\subset I}[u_\beta]_{\hat I}\) (the intervals \(\hat I\) which do not meet \((0,1)\) contribute \(0\)), and \(|[u_\beta]_I|\le2r(\beta)\). In the following minima and sums \(\hat I\) runs through the intervals which meet \((0,1)\). If there is no jump \((\hat I,\beta)\), \(\hat I\subset I\), then \(\frac{[u_\beta]_I^2}{|I|}\le\sum_{\hat I}\frac{[u_\beta]_{\hat I}^2}{|\hat I|}\), and
\[
\bar q(W)\upsilon(W)^2\le\min_{\hat I}\frac{\hat q}{|\hat I|}\sum_{\hat I}\frac{[u_\beta]^2_{\hat I}}{|\hat I|}+2H(I,\beta)\frac{4r(\beta)^2}{|I|}\le\sum_{\hat I}\hat q\hat\upsilon^2+\frac8\Lambda r(\beta)H(I,\beta).
\]
If there is a jump \(Y=(\hat I,\beta)\), \(\hat I\subset I\), then \(\bar q(W)\upsilon(W)^2\le\bigl(\frac{\hat q(Y)}{|\hat I|}+2H(I,\beta)\bigr)\frac{4r(\beta)^2}{|I|}\le\frac4\Lambda\hat q(Y)+\frac8\Lambda r(\beta)H(I,\beta)\). Now we sum over \(W\in\mathcal W'\) and use (6.3). \(\square\)

### 6.5. Boundaries, and the choice of \(\tau\)
For \(\tilde\Lambda\in\{\Lambda,R\}\) and \(k_0\ge0\) let
\[
\mathfrak R_{\tilde\Lambda}(k_0)=\sum_\beta r(\beta)\sum_{k>k_0}\ \sum_{t}H\bigl([t-2R^{\lceil k/2\rceil}\tilde\Lambda r(\beta),\,t+2R^{\lceil k/2\rceil}\tilde\Lambda r(\beta)],\beta\bigr),
\]
where \(\beta\) runs through the nodes which are not strands and, for given \(\beta,k\) with \(R^k\tilde\Lambda r(\beta)\le R^{n_*}\), \(t\) runs through the end points of the intervals of length \(R^k\tilde\Lambda r(\beta)\) of the shifted grid. The numbers \(T_s\) do not depend on \(\tau\). If \(\tau\) is uniformly distributed on \(h\mathbb Z\cap[0,R^{n_*})\), then a given point of \(h\mathbb Z\) lies in the interior of the interval around \(t\) for on average at most \(4R^{\lceil k/2\rceil-k}\) of the points \(t\). By (6.3) the mean of \(\mathfrak R_{\tilde\Lambda}(k_0)\) is at most \(CR^{-k_0/2}B_{\mathbf J}\). So for every \(k_0\) we can fix \(\tau\) such that
\[
\mathfrak R_R(0)\le CB_{\mathbf J},\qquad\mathfrak R_\Lambda(k_0)\le CR^{-k_0/2}B_{\mathbf J}.\tag{6.18}
\]
The number \(k_0\) will be chosen in Section 9 (depending only on \(\delta,\eta,\mathcal S\)).

**Lemma 6.6.** Let \(\mathcal Q\subset\mathcal W_{\tilde\Lambda}\) and \(M=\sum_{Q\in\mathcal Q}\rho(Q)\). Let \(\mathcal D\) be a set of windows of \(\mathcal W_{\tilde\Lambda}\) at nodes, and for every \(W=(I,\beta)\in\mathcal D\) let \(Q(W)=(I_Q,b_Q)\in\mathcal Q\) with \(W\subset Q(W)\), and \(|I_Q|=R^{k(W)}|I|\).
(i) For every \(k\ge0\): \(\displaystyle\sum_{W\in\mathcal D,\,k(W)=k}\rho^\Sigma(W)\le C(M+(k+1)B_{\mathbf J})\).
(ii) Suppose that for every \(W=(I,\beta)\in\mathcal D\) the intervals \(I\) and \(I_{Q(W)}\) have a common end point. Then for every \(k_0\ge0\)
\[
\frac1{\tilde\Lambda}\sum_{W\in\mathcal D}\rho^\Sigma(W)\le\frac{C(k_0+1)}{\tilde\Lambda}\bigl(M+(k_0+1)B_{\mathbf J}\bigr)+4\mathfrak R_{\tilde\Lambda}(k_0).
\]
*Proof.* (i) For fixed \(Q\) the windows \(W\subset Q\) at nodes with \(|I|=R^{-k}|I_Q|\) belong to nodes of one rank, and they can be divided into at most \(m-1\) families of disjoint windows. For a family of disjoint elements \(E\) of \(\mathcal W^+_{\tilde\Lambda}\) in \(Q\) we have \(\sum\rho(E)\le\rho(Q)+\sum\mathrm{fr}(Y)\), where \(Y\subset Q\) runs through the elements of \(\mathcal W_{\tilde\Lambda}^+\) that contain strictly some \(E\). We apply this to the halves of the \(W\). Then \(|I|\le|I_Y|\le R^k|I|=|I_Q|\). For given \(Y\) and \(k\) there are at most \(m(k+1)\) windows \(Q\supset Y\) with \(|I_Q|\le R^k|I_Y|\). So (i) follows from (6.2).

(ii) The windows with \(k(W)\le k_0\) are estimated by (i). Let \(k=k(W)>k_0\), \(W=(I,\beta)\), and let \(t\) be a common end point of \(I\) and \(I_Q\). Let \(\bar I\subset I_Q\) be the interval with the end point \(t\) and with \(|\bar I|=R^{\lceil k/2\rceil}|I|\). By (6.4), applied to \(I\) and to \(\bar I\) and an atom \(\mathbf j\subset I\cap[0,1]\),
\[
\frac{\rho^\Sigma(W)}{\tilde\Lambda}=r(\beta)\frac{\rho^\Sigma(I,\beta)}{|I|}\le r(\beta)\frac{\rho^\Sigma(\bar I,\beta)}{|\bar I|}+2r(\beta)H(\bar I,\beta)=\frac{R^{-\lceil k/2\rceil}}{\tilde\Lambda}\rho^\Sigma(\bar I,\beta)+2r(\beta)H(\bar I,\beta),
\]
where \(\rho^\Sigma(\bar I,\beta)=\sum_e\rho(\bar I,\beta^e)\) is at most the sum of \(\rho^\Sigma\) over the windows \((I',\beta)\), \(I'\subset\bar I\), \(|I'|=|I|\). As in (i), the sum of the first terms over all \(W\) with \(k(W)=k\) is at most \(C\tilde\Lambda^{-1}R^{-k/2}(M+(k+1)B_{\mathbf J})\), and we can sum over \(k\). For given \(\beta\), \(k\) and \(t\) there are at most two windows \(W\), and \(\bar I\subset[t-2R^{\lceil k/2\rceil}|I|,t+2R^{\lceil k/2\rceil}|I|]\). So the sum of the second terms is at most \(4\mathfrak R_{\tilde\Lambda}(k_0)\). \(\square\)

A long window \(W=(I,\beta)\) at a node is *loud* if it is not mild and if there is a large short window \((\hat I,\beta)\) with \(\hat I\subset I\). Let \(W=(I_-,\beta)\) and \(V=(I_+,\beta)\) be consecutive long windows at \(\beta\), \(t=\max I_-=\min I_+\in(0,1)\). The pair \((W,V)\) is called an *\(L\)-pair* if one of the two windows is loud, and

* (D1) the other one is mild, or
* (D2) there is no large short window at \(\beta\) in the other one, or
* (D3) the other one is loud, too, and there is a quiet long window which contains exactly one of the windows \(W\), \(V\).

**Lemma 6.7.** Suppose that \(R^3\varepsilon_1\le A_2/4\). Then
\[
S_L:=\frac1\Lambda\sum_{(W,V)\ L\text{-pair}}\bigl(\rho^\Sigma(W)+\rho^\Sigma(V)\bigr)\le C\lambda^2A_2^{-2}B_{\mathbf J}.
\]
*Proof.* For all intervals \(I',I''\subset I_-\cup I_+\) which meet \((0,1)\), by (6.4),
\[
r(\beta)\Bigl|\frac{\rho^\Sigma(I',\beta)}{|I'|}-\frac{\rho^\Sigma(I'',\beta)}{|I''|}\Bigr|\le4r(\beta)H(I_-\cup I_+,\beta),\tag{6.19}
\]
and the sum of the right sides over all pairs of consecutive windows is at most \(CB_{\mathbf J}\). So for every \(L\)-pair we may choose one short window \(Y=(\hat I,\beta)\), \(\hat I\subset I_-\cup I_+\), and it suffices to estimate the sum of the numbers \(r(\beta)\rho^\Sigma(Y)/|\hat I|=\rho^\Sigma(Y)/R\). A short window \(Y\) is chosen by at most two pairs. We divide the \(L\)-pairs into two classes, according to whether the chosen short window lies in the earlier or in the later window of the pair. In each class every short window is chosen at most once, so we may apply Lemma 6.6 to each class separately; this gives a factor \(2\).

(D1) and (D2). If the other window (say \(V\)) is mild and contains a large \(Y=(\hat I,\beta)\), we choose \(Y\). Then \(|x^p(Y)|\le R^2\kappa\Lambda r(\beta)/(Rr(\beta))=R\varepsilon_1\le A_2/4\) and \(|x(Y)|>A_2\), so \(|z(Y)|>A_2/2\). By Lemma 6.3 for \(\tilde\Lambda=R\) the sum of \(\rho(Y)\) over all short windows \(Y\) at nodes with \(|z(Y)|>A_2/2\) is at most \(CA_2^{-2}B_{\mathbf J}\), and \(\rho^\Sigma(Y)=\rho(Y)+\mathrm{fr}(Y)\). Otherwise we are in case (D2). Then in \(I_-\cup I_+\) there are two consecutive short windows \(Y=(\hat I,\beta)\), \(Y'=(\hat I',\beta)\) such that \(Y\) is large and \(Y'\) is not; let \(t'\) be their common end point. Let \(Q_1=\mathrm{top}(Y)\). If \(Y'\not\subset Q_1\), then \(t'\) is an end point of the interval of \(Q_1\), and we choose \(Y\subset Q_1\). If \(Y'\subset Q_1\), then there is an exit \(Q_2\) with \(Y'\subset Q_2\subset Q_1\). We have \(Y\not\subset Q_2\), because all windows between \(Y\) and \(Q_1\) are large. So \(t'\) is an end point of the interval of \(Q_2\), and we choose \(Y'\subset Q_2\). By Lemma 6.6(ii) (\(\tilde\Lambda=R\), \(k_0=0\), \(\mathcal Q\) the set of all tops and exits), Lemma 6.5(i) and (6.18) the sum is at most \(CA_2^{-1}B_{\mathbf J}\).

(D3) Let \(P'=(I',b')\) be quiet and let it contain exactly one of the windows, say \(X=(I_X,\beta)\). Then \(t\) is an end point of \(I'\). Since \(X\) is not mild and by (6.17) for \(P'\), \(R^2\kappa|I_X|<\kappa|I'|\), so \(|I'|>R^2\Lambda r(\beta)\). Let \(Y=(\hat I,\beta)\), \(\hat I\subset I_X\), be large. Let \(Q_*=(\hat I_*,\beta_*)\) be a short window with \(Y\subset Q_*\) and \(|\hat I_*|=|I'|/\Lambda\) (if there are several such windows, we choose one of them; note \(|I'|/\Lambda>R^2r(\beta)>|\hat I|\)). Then \(\hat I_*\subset I'\) and \(\beta_*\subset b'\): if \(P'\) is a window at the node \(b'\), then \(|\hat I_*|=r(b')\), so \(\operatorname{rk}\beta_*=\operatorname{rk}b'+1\); otherwise \(b'=C_N\). By (6.17) \(|x^p(Q_*)|\le\kappa|I'|/|\hat I_*|=\varepsilon_1\le A_2/4\). If \(Q_*\) is large, then \(|z(Q_*)|>A_2/2\), and we put \(\hat Q=Q_*\). If \(Q_*\) is not large, then \(\hat Q:=\mathrm{top}(Y)\subset Q_*\). In both cases \(\hat Q\) belongs to the set \(\hat{\mathcal Q}\) which consists of the tops, of the short windows at nodes with \(|z|>A_2/2\), and of the short windows \((\cdot,C_N)\) with intervals of length \(>1\); its total mass is at most \(CA_2^{-2}B_{\mathbf J}\) (the last windows have a total mass \(\le2(n_*+2)\varepsilon_*=2\)). Let \(\hat Q=(I_{\hat Q},b_{\hat Q})\), so \(\hat I\subset I_{\hat Q}\subset I'\). If \(|I_{\hat Q}|<|I_X|\), we choose \(Y\subset\hat Q\); then \(|I_{\hat Q}|=R^k|\hat I|\) with \(k<\lambda\), and by Lemma 6.6(i) the sum over all these pairs is at most \(C\sum_{k<\lambda}(A_2^{-2}+k+1)B_{\mathbf J}\). If \(|I_{\hat Q}|\ge|I_X|\), then \(I_X\subset I_{\hat Q}\subset I'\), and \(t\) is an end point of \(I_X\) and of \(I'\), so also of \(I_{\hat Q}\). We choose the short window \((\hat I_t,\beta)\), \(\hat I_t\subset I_X\), with the end point \(t\). It is contained in \(\hat Q\), and Lemma 6.6(ii) (\(\tilde\Lambda=R\), \(k_0=0\)) gives at most \(CA_2^{-2}B_{\mathbf J}\). \(\square\)

## 7. The test functions

The copies \(\mathbf J\) and the shift \(\tau\) are fixed. We construct functions \(\mathbf F_s\), \(s\in\mathcal S\), with \(\mathbb E\mathbf F_s=f\), and insert them into (4.1). It is not claimed that \(\mathbf F_s\) belongs to \(\mathcal A_{J(s)}(k)\), not even after multiplication by a small constant, and this is not needed: only the representation (4.1), the formula (4.2) and means over \(s\) are used. In this section "window" means long test window if nothing else is said. Let \(\varepsilon_8\in(0,1)\). We suppose \(R^3\varepsilon_1\le A_2/4\), \(\mu\le\frac12\).

### 7.1. Reference windows
For every window \(W\) we define a window \(\mathrm{ref}(W)\supset W\). If \(W\) is a root, then \(\mathrm{ref}(W)=W\). If \(W'\) is a child of \(W\), then \(\mathrm{ref}(W')=\mathrm{ref}(W)\) if \(\mathbb E|n_s(W')-n_s(\mathrm{ref}(W))|\le\varepsilon_8\), and \(\mathrm{ref}(W')=W'\) otherwise. So
\[
\mathbb E|n_s(W)-n_s(\mathrm{ref}(W))|\le\varepsilon_8\quad\text{for all }W;\qquad\mathrm{ref}(W'')=\mathrm{ref}(W)\ \text{ if }\ W\subset W''\subset\mathrm{ref}(W).\tag{7.1}
\]
Let \(\mathcal K\) be the set of all windows \(\mathrm{ref}(W)\). It is a skeleton, and \(\mathbb E|n_s(Q')-n_s(Q)|>\varepsilon_8\) if \(Q'\in\mathcal K\) is a maximal element of \(\mathcal K\) strictly below \(Q\in\mathcal K\). By Lemma 6.1 and \((\mathbb E|\cdot|)^2\le\mathbb E|\cdot|^2\) (the mass of the roots is at most \(2\varepsilon_*\))
\[
\sum_{Q\in\mathcal K}\rho(Q)\le4\pi_{\min}^{-2}\varepsilon_8^{-2}B_{\mathbf J}.
\]
Let \(P(W)\) be the smallest quiet window that contains \(W\), and for a quiet window \(P\) which is not a root let \(P^-\) be the smallest quiet window that contains \(P\) strictly. Let \(\mathcal K'\) be the set of all quiet windows \(P\), not roots, with \(\mathrm{ref}(P)\ne\mathrm{ref}(P^-)\). If \(P\in\mathcal K'\) and \(Q=\mathrm{ref}(P)\), then \(P^-\not\subset Q\) by (7.1), so there is no quiet window \(P''\) with \(P\subsetneq P''\subset Q\). Hence the windows \(P\in\mathcal K'\) with \(\mathrm{ref}(P)=Q\) are disjoint, and the elements \(Y\in\mathcal W_\Lambda^+\) with \(P\subsetneq Y\subset Q\) for such a \(P\) are windows with \(\mathrm{ref}(Y)=Q\) or halves of such windows. So \(\sum_{P\in\mathcal K'}\rho(P)\le\sum_{Q\in\mathcal K}\rho(Q)+\sum_Y\mathrm{fr}(Y)\), and
\[
\sum_{Q\in\mathcal K\cup\mathcal K'}\rho(Q)\le C\pi_{\min}^{-2}\varepsilon_8^{-2}B_{\mathbf J}.\tag{7.2}
\]
A window \(W=(I,\beta)\) at a node is *dirty* if there is \(Q=(I_Q,b_Q)\in\mathcal K\cup\mathcal K'\) with \(W\subset Q\) such that \(I\) and \(I_Q\) have a common end point. By Lemma 6.6(ii), (7.2) and (6.18)
\[
\frac1\Lambda\sum_{W\text{ dirty}}\rho^\Sigma(W)\le C\Bigl(\frac{(k_0+1)^2}{\pi_{\min}^2\varepsilon_8^2\Lambda}+R^{-k_0/2}\Bigr)B_{\mathbf J}.\tag{7.3}
\]

### 7.2. The weights
*Slope weights.* For a quiet window \(P\) let \(\mathcal E(P)\subset\mathcal E\) consist of

* the start windows \(W_1(V)\) of all \(k\)-windows \(V=(K,b')\) at which \(l\) is busy and for which there is a child \((I',b')\) of \(P\) with \(|K|=|I'|\), \(\operatorname{int}K\cap\operatorname{int}I'\ne\emptyset\);
* the unit \((\beta,\Theta)\) of \(l\) with \(\operatorname{int}\Theta\cap\operatorname{int}I\neq\emptyset\), if \(P=(I,\beta)\) is a window at a node \(\beta\) and if there is such a unit.

There is at most one such unit, because \(I\) is contained in the union of two adjacent intervals of \(\mathcal G_{n_k(\beta)}\), and \(\Theta\) is a component of a union of such intervals. \(P\) has at most \(2R\) children, so \(\mathcal E(P)\) has at most \(4R+1=n_3\) elements. Let \(\mathcal L(P)=\bigcup_{e\in\mathcal E(P)}\mathcal L(e)\). By (4.7) \(\mathbb P(\mathcal L(P))\le\frac1{12}\). With Lemma 5.2 let
\[
a_s(P)=a_{\mathcal L(P),\,n(P)}(s)\quad(P\text{ quiet}),\qquad a_s(W)=a_s(P(W))\quad(W\text{ any window}).\tag{7.4}
\]
*Register weights.* For a window \(W=(I,\beta)\) at a node let \(\mathcal L^C(W)=\mathcal L((\beta,\Theta))\) if there is a unit \((\beta,\Theta)\) of \(l\) with \(\operatorname{int}\Theta\cap\operatorname{int}I\ne\emptyset\), and \(\mathcal L^C(W)=\emptyset\) otherwise. Let
\[
A_s(W)=a_{\mathcal L^C(W),\,n(\mathrm{ref}(W))}(s).\tag{7.5}
\]
So \(0\le a_s,A_s\le4\), \(\mathbb Ea_s(W)=\mathbb EA_s(W)=1\). If \(W,W',W''\) are windows with \(\mathrm{ref}(W)=\mathrm{ref}(P(W'))=\mathrm{ref}(W'')\) then by (5.2) and (7.1)
\[
\bigl|\mathbb E[(A_s(W)-a_s(W'))N_s(W'')]\bigr|\le28\,\varepsilon_8\,\rho(W''),\tag{7.6}
\]
and the same holds for \(a_s(W')-a_s(W''')\) if also \(\mathrm{ref}(P(W'''))\) is the same window.

**(7.7)** *Let \(W=(I,b)\) be busy and let \(V=(K,b)\) be a \(k\)-window with \(|K|=|I|\) and \(\operatorname{int}K\cap\operatorname{int}I\ne\emptyset\). Then \(l\) is busy at \(V\), and \(W_1(V)\in\mathcal E(P(W))\).* The first part is the definition of "busy" for test windows. Let \(\mathbf j\subset K\cap I\) be an atom. The windows between \(W\) and the child \(W'\) of \(P(W)\) with \(W\subset W'\) are busy and contain \(\mathbf j\times b\). So \(l\) is busy at all \(k\)-windows \((K_1,b_1)\) with \(\mathbf j\subset K_1\) for which there is a window \((I_1,b_1)\), \(W\subset(I_1,b_1)\subset W'\), \(|K_1|=|I_1|\); these are the \(k\)-windows on the path from \(V\) to a \(k\)-window \(V'\) which meets \(W'\). So \(W_1(V)=W_1(V')\in\mathcal E(P(W))\).

### 7.3. The registers
Let \(\beta\) be a node which is not a strand, \(r=r(\beta)\), \(u=u_\beta\), and let \(W^1,\dots,W^p\), \(W^i=(I^i,\beta)\), \(I^i=[t_{i-1},t_i]\), be the windows at \(\beta\) in their order in time. Let
\[
\mathrm{tr}(u)=\operatorname{sign}(u)\min(|u|,\mu r),\qquad\mathrm{exc}(u)=u-\mathrm{tr}(u),
\]
\[
Z_s^e(t;W)=\sigma^e(t)\bigl[\mathrm{tr}(u(t))+A_s(W)\,\mathrm{exc}(u(t))\bigr]\qquad(t\in\{t_0,\dots,t_p\},\ W\text{ a window at }\beta).
\]
**(7.8)** *If \(\mathrm{exc}(u(t_i))\ne0\), then there is a unit \((\beta,\Theta)\) of \(l\) with \(t_i\in\operatorname{int}\Theta\); so \(\mathcal L^C(W)=\mathcal L((\beta,\Theta))\) for the windows \(W\in\{W^i,W^{i+1}\}\). Moreover \(\Theta\supset K^{(2)}\) for every \(k\)-window \((K,\beta)\) at \(\beta\) with \(t_i\in K\) and \(\operatorname{int} K\cap(0,1)\neq\emptyset\).* Indeed \(\mu r<|u(t_i)|\le r\,D_f(t_i,\beta)\), so \(l\) is active at these \((K,\beta)\). (If \(t_i\notin(0,1)\), we may replace \(t_i\) by \(0\) or \(1\), since \(f\) and \(u\) are constant for \(t\le0\) and for \(t\ge1\).) In particular, \(Z_s^e(t_i;W^i)=Z_s^e(t_i;W^{i+1})\) if \(\mathrm{ref}(W^i)=\mathrm{ref}(W^{i+1})\).

**Frozen windows.** A window \(W\) at \(\beta\) is *frozen of type \(\mathsf K\)* if it is busy and \(\mathrm{ref}(W)\neq\mathrm{ref}(P(W))\). It is *frozen of type \(\mathsf L\)* if it is loud (Section 6.5) and \(\mathrm{ref}(W)=\mathrm{ref}(P(W))\). Loud windows are not mild, so they are busy by (6.17).

**Correcting windows.** For \(1\le i<p\) let \(W=W^i\), \(V=W^{i+1}\), \(t=t_i\). We consider three rules.

* (R1) If \(\mathrm{ref}(W)\ne\mathrm{ref}(V)\) and \(W\not\subset\mathrm{ref}(V)\), then \(V\) is called correcting.
* (R2) If \(\mathrm{ref}(W)\neq\mathrm{ref}(V)\) and \(W\subset\mathrm{ref}(V)\), then \(W\) is called correcting, and we put \(\widetilde W^i=V\).
* (R3) If \(\mathrm{ref}(W)=\mathrm{ref}(V)\), \(P(W)\ne P(V)\), and \(W\), \(V\) are both frozen: if \(V\) is of type \(\mathsf L\), then \(V\) is called correcting; if \(V\) is of type \(\mathsf K\), then \(W\) is called correcting, and we put \(\widetilde W^i=V\).

Moreover all windows which are not frozen are called correcting. If \(\widetilde W^i\) is not defined by (R2) or (R3), let \(\widetilde W^i=W^i\).

**(7.9)** (a) *In (R2), \(V\not\subset\mathrm{ref}(W)\). In (R1) the window \(V\) is dirty, in (R2) the window \(W\) is dirty.*
(b) *Let \(\mathrm{ref}(W)=\mathrm{ref}(V)=Q\). If \(W\) is frozen of type \(\mathsf K\), and \(V\) is not frozen of type \(\mathsf K\), then \(V\) is dirty. If \(V\) is frozen of type \(\mathsf K\), and \(W\) is not frozen of type \(\mathsf K\), then \(W\) is dirty. If both are frozen of type \(\mathsf K\), then \(P(W)=P(V)\).*

*Proof.* (a) Suppose that \(W\subset\mathrm{ref}(V)\) and \(V\subset\mathrm{ref}(W)\). Both references contain \(W\), so one contains the other, say \(\mathrm{ref}(W)\subset\mathrm{ref}(V)\). Then \(V\subset\mathrm{ref}(W)\subset\mathrm{ref}(V)\), and (7.1) gives \(\mathrm{ref}(\mathrm{ref}(W))=\mathrm{ref}(V)\), that is, \(\mathrm{ref}(W)=\mathrm{ref}(V)\). The other case is the same. In (R1) the window \(Q=\mathrm{ref}(V)\in\mathcal K\) contains \(V\) but not \(W\), so \(t\) is an end point of its interval. (R2) is similar with \(Q=\mathrm{ref}(W)\).

(b) Let \(W\) be frozen of type \(\mathsf K\) and \(V\) not. Then \(\mathrm{ref}(P(V))=Q\) (if \(V\) is quiet, \(P(V)=V\)), so \(P(V)\subset Q\). Let \(P''\) be the largest quiet window with \(V\subset P''\subset Q\); \(\mathrm{ref}(P'')=Q\) by (7.1). If \(W\subset P''\), then \(W\subset P(W)\subset P''\subset Q\) and \(\mathrm{ref}(P(W))=Q=\mathrm{ref}(W)\), a contradiction. So \(W\not\subset P''\), \(P''\ne Q\), \(Q\) is not quiet (otherwise \(P''=Q\)); in particular \(P''\) is not a root. Hence \((P'')^-\not\subset Q\), and \(\mathrm{ref}((P'')^-)\ne Q\). So \(P''\in\mathcal K'\), and \(t\) is an end point of its interval. The second statement is proved in the same way. If both are of type \(\mathsf K\), then neither \(P(W)\subset Q\) nor \(P(V)\subset Q\) (as before, by (7.1)); so both contain \(Q\supset W\cup V\), and by minimality \(P(W)\subset P(V)\subset P(W)\). \(\square\)

**Definition of \(Y_s^e\).** \(Y_s^e(\cdot,\beta)\) is the continuous function on \([t_0,t_p]\) which is affine on the intervals \(I^i\) and has the values
\[
Y_s^e(t_0)=Z_s^e(t_0;W^1),\qquad Y_s^e(t_i)=\begin{cases}Z_s^e(t_i;\widetilde W^i)&\text{if }W^i\text{ is correcting},\\ Y_s^e(t_{i-1})+a_s(W^i)\,[\sigma^eu]_{I^i}&\text{if }W^i\text{ is not correcting}.\end{cases}
\]

**(7.10)** *Let \(W^i\) be not correcting, and let \(j<i\) be the largest index such that \(W^j\) is correcting (\(j=0\) if there is none). Then \(W^{j+1},\dots,W^i\) are frozen, \(P(W^{j+1})=\dots=P(W^i)\), \(\mathrm{ref}(W^{j+1})=\dots=\mathrm{ref}(W^i)\), and}
\[
Y_s^e(t_i)=Z_s^e(t_j;W^{j+1})+a_s(W^i)\,\bigl(\sigma^e(t_i)u(t_i)-\sigma^e(t_j)u(t_j)\bigr).
\]
*Proof.* If two consecutive windows \(W,V\) are both not correcting, then they are frozen, by (R1) and (R2) their references are the same, and by (R3) \(P(W)=P(V)\). It remains to show \(Y_s^e(t_j)=Z_s^e(t_j;W^{j+1})\) if \(j\ge1\). Let \(W=W^j\), \(V=W^{j+1}\). If \(\mathrm{ref}(W)\neq\mathrm{ref}(V)\), then (R1) does not apply, because \(V\) is not correcting. So (R2) applies, and \(\widetilde W^j=V\). If \(\mathrm{ref}(W)=\mathrm{ref}(V)\), then \(Z_s^e(t_j;W)=Z_s^e(t_j;V)\) by (7.8), and \(\widetilde W^j\in\{W,V\}\). \(\square\)

By (7.10), since \(|\sigma^eu|\le r\) and \(0\le a_s,A_s\le4\), and since \(\mathbb Ea_s=\mathbb EA_s=1\),
\[
|Y_s^e|\le13\,r(\beta),\qquad\mathbb EY_s^e(t_i)=\sigma^e(t_i)u(t_i)=P(t_i,\beta^e)-P(t_i,\beta).\tag{7.11}
\]

**(7.12) Clean windows.** *Let \(W^i\) be correcting and not dirty, \(Q=\mathrm{ref}(W^i)\). Then \(\mathrm{ref}(P(W^i))=Q\) and \(Y_s^e(t_i)=Z_s^e(t_i;W^i)\). Moreover one of the following two statements holds.*

* (N) \(Y_s^e(t_{i-1})=Z_s^e(t_{i-1};W^i)\); and \(W^i\) is not loud, or \((W^{i-1},W^i)\) is an \(L\)-pair.
* (M) \(i\ge2\), \(W^{i-1}\) is not correcting, \((W^{i-1},W^i)\) is an \(L\)-pair, and all the windows \(W^{j+1},\dots,W^{i-1}\) in (7.10) (for \(i-1\) in place of \(i\)) and \(P(W^{i-1})\) have the reference \(Q\).

*Proof.* If \(W^i\) were frozen of type \(\mathsf K\), it would be called correcting by (R1) or (R2) and would be dirty by (7.9a) ((R3) calls only windows of type \(\mathsf L\) correcting: if \(V\) is of type \(\mathsf K\) in (R3), then \(P(W)\ne P(V)\) and (7.9b) show that \(W\) is of type \(\mathsf L\)). So \(\mathrm{ref}(P(W^i))=Q\): this is clear if \(W^i\) is quiet, and otherwise it follows because \(W^i\) is not of type \(\mathsf K\). If \(\widetilde W^i\ne W^i\), then (R2) or the second part of (R3) applies to \((W^i,W^{i+1})\), and \(W^i\) is dirty by (7.9). So \(\widetilde W^i=W^i\).

If \(W^i\) is loud, then it is frozen of type \(\mathsf L\), and it is called correcting by (R3) for the pair \((W^{i-1},W^i)\), since (R1), (R2) and the second part of (R3) would make it dirty. Then \(W^{i-1}\) is frozen, and not of type \(\mathsf K\) by (7.9b); so it is loud. And \(P(W^{i-1})\neq P(W^i)\). One of these two quiet windows contains exactly one of the windows \(W^{i-1}\), \(W^i\) (otherwise they would be equal by minimality). So \((W^{i-1},W^i)\) is an \(L\)-pair by (D3).

Let \(i=1\), or let \(W^{i-1}\) be correcting. We show the equation in (N). It is clear for \(i=1\). Let \(W=W^{i-1}\), \(V=W^i\). If \(\mathrm{ref}(W)\ne\mathrm{ref}(V)\), then (R1) does not apply, since \(V\) is not dirty; so (R2) gives \(\widetilde W^{i-1}=V\). If \(\mathrm{ref}(W)=\mathrm{ref}(V)\), then \(Z_s^e(t_{i-1};W)=Z_s^e(t_{i-1};V)\) by (7.8).

Let \(i\ge2\) and let \(W=W^{i-1}\) be not correcting. Then \(W\) is frozen. As \(V=W^i\) is not dirty and \(W\) is not correcting, (R1) and (R2) do not apply, so \(\mathrm{ref}(W)=Q\). By (7.9b) \(W\) is not of type \(\mathsf K\) (\(V\) is not of type \(\mathsf K\) and not dirty). So \(W\) is loud and \(\mathrm{ref}(P(W))=Q\). By (7.10) all windows \(W^{j+1},\dots,W^{i-1}\) have the reference \(Q\). If \(V\) is not loud, then \((W,V)\) is an \(L\)-pair by (D1) or (D2). If \(V\) is loud, this was shown above. \(\square\)

### 7.4. The register part of the slopes
For a window \(W=W^i\) at \(\beta\) let
\[
S_s^e(W)=\frac1{|I^i|}\bigl[Y_s^e-a_s(W)\,\sigma^eu\bigr]_{I^i},\qquad\mathfrak D=\sum_{W\text{ at nodes}}\sum_{e=1,2}\mathbb E\bigl[S_s^e(W)\,N_s(I,\beta^e)\bigr]\quad(W=(I,\beta)).
\]
By (7.11) and \(\mathbb Ea_s=1\) we have \(\mathbb ES_s^e(W)=0\).

**Lemma 7.1.**
\[
|\mathfrak D|\le C\Bigl\{\frac{(k_0+1)^2}{\pi_{\min}^2\varepsilon_8^2\Lambda}+R^{-k_0/2}+(\mu+\varepsilon_8)\frac{\lambda^2}{A_2^2}+\frac1{\pi_{\min}}\Bigl(\varepsilon_1+A_2+\frac{\lambda^2}{A_2^2\Lambda}\Bigr)^{1/2}\Bigr\}B_{\mathbf J}.
\]
*Proof.* If \(W\) is not correcting, then \(S_s^e(W)=0\). If \(W\) is dirty, then \(|S_s^e(W)|\le Cr(\beta)/|I|=C/\Lambda\) by (7.11), and \(\mathbb E|N_s(I,\beta^e)|\le\rho(I,\beta^e)\). So by (7.3) the dirty windows contribute at most the first two terms.

Let \(W=W^i\) be correcting and not dirty, \(I=I^i=[t_{i-1},t_i]\), and write \(a_s=a_s(W)\), \(A_s=A_s(W)\), \(N^e=N_s(I,\beta^e)\), \(\bar w_e=\bar w_e(W)\), \(\bar q=\bar q(W)\). Since \(w_1+w_2=1=\bar w_1+\bar w_2\), (6.5) gives for all \(t\)
\[
\sigma^1(t)N^1+\sigma^2(t)N^2=w_2N^1-w_1N^2=\bar q\,\Delta n_s(W)+(\bar w_1-w_1(t))\,N_s(W).\tag{7.13}
\]
*Case (N).* Let \(\phi_s(t)=(1-a_s)\,\mathrm{tr}(u(t))+(A_s-a_s)\,\mathrm{exc}(u(t))\). Then \(|I|S^e_s(W)=[\sigma^e\phi_s]_I\), and by (7.13)
\[
|I|\sum_e\mathbb E[S_s^eN^e]=\bar q\,\mathbb E\bigl[[\phi_s]_I\Delta n_s(W)\bigr]+(\bar w_1-w_1(t_i))\mathbb E[\phi_s(t_i)N_s(W)]-(\bar w_1-w_1(t_{i-1}))\mathbb E[\phi_s(t_{i-1})N_s(W)].
\]
Since \(\mathrm{tr}\) and \(\mathrm{exc}\) are non-decreasing with sum \(u\), \(|[\phi_s]_I|\le4|[u]_I|=4|I||\upsilon(W)|\). By (7.6) (\(\mathrm{ref}(W)=\mathrm{ref}(P(W))\))
\[
\bigl|\mathbb E[\phi_s(t)N_s(W)]\bigr|\le4\mu r\rho(W)+28\varepsilon_8r\rho(W).
\]
So the contribution of \(W\) is at most \(4\bar q|\upsilon(W)|\,\mathbb E|\Delta n_s(W)|+C(\mu+\varepsilon_8)\Lambda^{-1}V(W)\rho(W)\). By (6.10) the sum of the second terms is at most \(C(\mu+\varepsilon_8)B_{\mathbf J}\).

*Case (M).* Let \(j\) be as in (7.10) for \(W^{i-1}\), \(a_s'=a_s(W^{i-1})\), \(A_s'=A_s(W^{j+1})\), and \(\phi_s'=(1-a_s')\,\mathrm{tr}(u(t_j))+(A_s'-a_s')\,\mathrm{exc}(u(t_j))\). By (7.10) \(Y_s^e(t_{i-1})=\sigma^e(t_j)\phi_s'+a_s'\sigma^e(t_{i-1})u(t_{i-1})\), so
\[
|I|S_s^e(W)=\sigma^e(t_i)\phi_s(t_i)-\sigma^e(t_j)\phi'_s-(a_s'-a_s)\sigma^e(t_{i-1})u(t_{i-1}).
\]
We use (7.13) for \(t=t_i,t_j,t_{i-1}\). The coefficients of \(\bar q\Delta n_s(W)\) are at most \(Cr\). In the coefficients of \(N_s(W)\) the factors \(|\bar w_1-w_1(t)|\) are at most \(1\), and by (7.6) (all references are equal to \(Q\)) the numbers \(|\mathbb E[\phi_s(t_i)N_s(W)]|\), \(|\mathbb E[\phi_s'N_s(W)]|\), \(r|\mathbb E[(a_s'-a_s)N_s(W)]|\) are at most \(C(\mu+\varepsilon_8)r\rho(W)\). So the contribution of \(W\) is at most \(C\Lambda^{-1}\bar q\,\mathbb E|\Delta n_s(W)|+C(\mu+\varepsilon_8)\Lambda^{-1}\rho(W)\). By Lemma 6.7 the sum of the second terms is at most \(C(\mu+\varepsilon_8)\lambda^2A_2^{-2}B_{\mathbf J}\).

The first terms of both cases are estimated by the Cauchy–Schwarz inequality and Lemma 6.1:
\[
\sum_W\bar q\,\xi_W\mathbb E|\Delta n_s(W)|\le\Bigl(\sum_W\bar q\,\xi_W^2\Bigr)^{1/2}\bigl(2\pi_{\min}^{-2}B_{\mathbf J}\bigr)^{1/2},\qquad\xi_W=4|\upsilon(W)|\ \text{ or }\ \xi_W=C/\Lambda .
\]
If \(W\) is in case (N) and not loud, then \(W\) is mild, or there is no large short window \((\hat I,\beta)\), \(\hat I\subset I\), and we use Lemma 6.4(i) and Lemma 6.5(ii). If \(W\) is in case (N) and loud, or in case (M), then \(W\) belongs to an \(L\)-pair, \(\xi_W\le C/\Lambda\) (note \(|\upsilon(W)|\le2r/|I|\)), \(\bar q\le\rho^\Sigma(W)\), and by Lemma 6.7 the sum of \(\bar q\xi_W^2\) over these windows is at most \(C\Lambda^{-1}S_L\le C\lambda^2A_2^{-2}\Lambda^{-1}B_{\mathbf J}\). Altogether \(\sum_W\bar q\xi_W^2\le C(\varepsilon_1+A_2+\lambda^2A_2^{-2}\Lambda^{-1})B_{\mathbf J}\). \(\square\)

### 7.5. The functions \(\mathbf F_s\)
For a window \(W=(I,b)\) let \(\ell_W\) be the affine function on \(I\) which is equal to \(P(\cdot,b)\) at the end points of \(I\), and let \(\ell_W^e\) (if \(b=\beta\) is a node which is not a strand and \(W\) is a window at \(\beta\)) be the affine function on \(I\) which is equal to \(P(\cdot,\beta^e)\) at the end points. For an atom \(\mathbf j\subset[0,1]\) and a strand \(c\) let \(W_0\supset W_1\supset\dots\supset W_K=(\mathbf j,c)\) be the windows that contain \((\mathbf j,c)\), \(W_i=(I_i,b_i)\), \(W_0\) a root. For \(t\in\mathbf j\) let
\[
\mathbf F_s(t,c)=\ell_{W_0}(t)+\sum_{i<K}\mathbf f_i(t),\qquad\mathbf f_i(t)=\begin{cases}Y_s^e(t,b_i)+a_s(W_i)\bigl(\ell_{W_{i+1}}(t)-\ell^e_{W_i}(t)\bigr)&\text{if \(W_i\) is a window at the node \(b_i\), \(c\in b_i^e\)},\\a_s(W_i)\bigl(\ell_{W_{i+1}}(t)-\ell_{W_i}(t)\bigr)&\text{otherwise}.\end{cases}\tag{7.14}
\]
In the second case \(b_{i+1}=b_i\). For fixed \(c\) the function \(\mathbf F_s(\cdot,c)\) is continuous: \(Y_s^e(\cdot,\beta)\) is continuous; \(\ell_{W_{i+1}}-\ell_{W_i}^e\) and (in the second case) \(\ell_{W_{i+1}}-\ell_{W_i}\) are continuous on \(I_i\) and vanish at the end points of \(I_i\); and \(\ell_{W_0}\) is continuous, too. So \(\mathbf F_s\) is a function on \([0,1]\times C_N\) which is affine on the atoms. By (7.11) \(\mathbb EY_s^e(t,\beta)=\ell_W^e(t)-\ell_W(t)\) on \(I\), and \(\mathbb Ea_s(W)=1\). Hence
\[
\mathbb E\mathbf F_s(t,c)=\ell_{W_K}(t)=f(t,c),\qquad\text{so}\qquad\delta\le y_l(f)=\mathbb E\,y_l(\mathbf F_s).\tag{7.15}
\]
The slope of \(\mathbf F_s\) at the final window \(w=W_K\) is
\[
\mathbf F_s'(w)=x(W_0)+\sum_{i<K}a_s(W_i)(x(W_{i+1})-x(W_i))+\sum_{i:\,W_i\text{ at a node}}S_s^e(W_i)
\]
(\(e\) such that \(c\in b_i^e\)): in the first case of (7.14) the slope of \(Y_s^e\) is \(S_s^e(W_i)+a_s(W_i)(x(I_i,b_i^e)-x(W_i))\). By partial summation, with \(a_i=a_s(W_i)\), \(x_i=x(W_i)\),
\[
\mathbf F_s'(w)=a_{K-1}f'(w)+(1-a_0)x_0-\sum_{0<i<K}(a_i-a_{i-1})x_i+\sum_iS_s^e(W_i).\tag{7.16}
\]
By Lemma 4.1 for \(J=J(s)\) we have \(y_l(\mathbf F_s)=\mathrm I_s+\mathrm{II}_s\), where
\[
\mathrm I_s=\sum_{w}h\,\mathbf F_s'(w)\varphi_s(w),\qquad\mathrm{II}_s=\sum_t\sum_{\beta,e}h\,(\mathbf F_s(t,\beta^e)-\mathbf F_s(t,\beta))\,D_s(t,\beta^e),
\]
with arbitrary node values \(\mathbf F_s(t,\beta)\).

**Lemma 7.2.**
\[
|\mathbb E\,\mathrm I_s|\le4\,\mathbb E\,\mathrm{val}_{J(s)}+4\,\mathrm{Ex}_1+C\Bigl(\kappa+\frac1\Lambda+\frac{(\varepsilon_1+\Lambda^{-1})^{1/2}}{\pi_{\min}}\Bigr)B_{\mathbf J}+|\mathfrak D|,\qquad\mathrm{Ex}_1=\mathbb E\sum_{w=(\mathbf j,c)}^{*}1_{\mathcal X(W_1(\mathbf j,c))}(s)\,h|\varphi_s(w)|,
\]
where the sum \(\sum^*\) is over the final windows at which \(l\) is busy (as \(k\)-windows).

*Proof.* For \(Y=(I,b)\in\mathcal W_\Lambda^+\) let \(\varphi_s(Y)=\sum_{w\subset Y}h\varphi_s(w)\) and \(v(Y)=\sum_{w\subset Y}hv(w)\). Then \(\varphi_s(Y)=v(Y)-N_s(Y)\), and \(v\) does not depend on \(s\). So
\[
\mathbb E[\zeta_s\varphi_s(Y)]=-\mathbb E[\zeta_sN_s(Y)]\qquad\text{for all }\zeta:\mathcal S\to\mathbb R\text{ with }\mathbb E\zeta_s=0.\tag{7.17}
\]
We insert (7.16).

*The last term* gives \(\sum_{W}\sum_e\mathbb E[S_s^e(W)\varphi_s(I,\beta^e)]=-\mathfrak D\).

*The second term* gives \(-\sum_{W_0}x(W_0)\mathbb E[(1-a_s(W_0))N_s(W_0)]=0\), because \(T_s(\cdot,C_N)=0\).

*The first term.* If \(l\) is quiet at \((\mathbf j,c)\) (as a \(k\)-window), then \(|f'(w)|\le\kappa\), and these \(w\) contribute at most \(4\kappa\,\mathbb E\sum h|\varphi_s|\le4\kappa B_{\mathbf J}\). Let \(l\) be busy at \((\mathbf j,c)\). The only \(k\)-window \((K,c)\) with \(|K|=h\) that meets \(\operatorname{int}\mathbf j\) is \((\mathbf j,c)\), since \(\tau\in h\mathbb Z\). So the test window \(w\) is busy, \(P(w)=P(W_{K-1})\), and by (7.7) \(W_1(\mathbf j,c)\in\mathcal E(P(w))\). If \(s\in\mathcal L(W_1(\mathbf j,c))\), then \(a_{K-1}=a_s(P(w))=0\). Otherwise, either there is no conflict for \(J(s)\) at \(W_1(\mathbf j,c)\), and then \(w\in\Sigma_{J(s)}(k)\); or \(s\in\mathcal X(W_1(\mathbf j,c))\). As \(|a_{K-1}f'|\le4\), these \(w\) contribute at most \(4\,\mathbb E\,\mathrm{val}_{J(s)}+4\,\mathrm{Ex}_1\), by (4.2).

*The third term.* \(a_i\ne a_{i-1}\) only if \(W_i\) is quiet, and then \(a_{i-1}=a_s(P^-)\) for \(P=W_i\). So the third term gives, by (7.17),
\[
\Sigma_3=\sum_Px(P)\,\mathbb E\bigl[(a_s(P)-a_s(P^-))N_s(P)\bigr],
\]
where \(P\) runs through the quiet windows which are neither final nor roots. Let \(\mathcal P^\circ\) be the set of all quiet windows which are not final, including the roots. It is a finite forest; let \(\mathrm{succ}(P)\) be the set of the children of \(P\) in \(\mathcal P^\circ\) and \(\lambda_s(P)=N_s(P)-\sum_{P'\in\mathrm{succ}(P)}N_s(P')\), a sum of values \(N_s(w)\) at final windows. So \(\sum_{P\in\mathcal P^\circ}\mathbb E|\lambda_s(P)|\le\sum_w\rho(w)\le B_{\mathbf J}\). Write \(b_P=b_{n(P)}\), see (5.1). By Lemma 5.2 \(\mathbb E[a_s(P)N_s(P)]=\rho(P)\pi(n(P))=\pi(N(P))=\mathbb E[b_P(s)N_s(P)]\). So
\[
\Sigma_3=\sum_{P}\sum_{P'\in\mathrm{succ}(P)}x(P')\bigl\{\pi(N(P'))-\mathbb E[b_PN_s(P')]\bigr\}-\sum_P\sum_{P'\in\mathrm{succ}(P)}x(P')\,\mathbb E[(a_s(P)-b_P)N_s(P')].
\]
By (6.17) and (6.8) \(|x(P)|\le\kappa+\Lambda^{-1}\le2\Lambda^{-1}\) for quiet \(P\) (for strands \(|x(P)|\le\kappa\)). So the first sum is at most \(24\Lambda^{-1}B_{\mathbf J}\) by Lemma 5.1. In the second sum we write \(x(P')=(x(P')-x(P))+x(P)\). Since \(\mathbb E[(a_s(P)-b_P)N_s(P)]=0\),
\[
\sum_{P'\in\mathrm{succ}(P)}\mathbb E[(a_s(P)-b_P)N_s(P')]=-\mathbb E[(a_s(P)-b_P)\lambda_s(P)],
\]
and the terms with \(x(P)\) give at most \(8\Lambda^{-1}B_{\mathbf J}\). Finally \(\mathbb E[(a_s(P)-b_P)N_s(P')]=\rho(P')\,\mathbb E[(a_s(P)-b_P)(n_s(P')-n_s(P))]\), \(|a_s(P)-b_P|\le4\), and by the Cauchy–Schwarz inequality, Lemma 6.4(ii) and Lemma 6.1 (for the skeleton \(\mathcal P\))
\[
\sum_P\sum_{P'}|x(P')-x(P)|\,4\rho(P')\,\mathbb E|n_s(P')-n_s(P)|\le4\bigl(C(\varepsilon_1+\Lambda^{-1})B_{\mathbf J}\bigr)^{1/2}\bigl(2\pi_{\min}^{-2}B_{\mathbf J}\bigr)^{1/2}.\qquad\square
\]

### 7.6. The node values
For an atom \(\mathbf j\subset[0,1]\) and a node \(\beta\) which is not a strand let \(\mathcal E(\mathbf j,\beta)\subset\mathcal E\) be the set of all start windows \(W_1(V)\), where \(V=(K,\beta)\) is a \(k\)-window at \(\beta\) with \(\mathbf j\subset K^{(2)}\) at which \(l\) is busy, and of the unit \((\beta,\Theta)\) with \(\mathbf j\subset\Theta\), if there is one. It has at most \(6\) elements. If \((\mathbf j,\beta)\notin\mathcal N_{J(s)}(k)\cup\mathcal C_{J(s)}(k)\), then \(J(s)\) is bad for all \(e\in\mathcal E(\mathbf j,\beta)\), by the definitions in 2.3 and 2.4. So in this case
\[
s\in\mathcal L(e)\ \text{ for all }e\in\mathcal E(\mathbf j,\beta),\qquad\text{or}\qquad s\in\mathcal X(e)\ \text{ for some }e\in\mathcal E(\mathbf j,\beta).\tag{7.18}
\]

**Lemma 7.3.** One can choose the node values such that for all \(t\in\mathbb T\), \(\beta\), \(e\)
\[
|\mathbf F_s(t,\beta^e)-\mathbf F_s(t,\beta)|\le Cr(\beta),
\]
and \(|\mathbf F_s(t,\beta^e)-\mathbf F_s(t,\beta)|\le C(\mu+\varepsilon_1)r(\beta)\) if \(s\in\mathcal L(e')\) for all \(e'\in\mathcal E(\mathbf j_t,\beta)\).

*Proof.* We fix a strand \(c_\beta\in\beta\) for every node \(\beta\). Let \(t\in\mathbb T\), \(\mathbf j=\mathbf j_t\), and let \(\beta\) be a node which is not a strand. Let \(W=(I,\beta)\) be the window at \(\beta\) with \(\mathbf j\subset I\). In (7.14), for \(c\in\beta\), the terms \(\ell_{W_0}(t)\) and \(\mathbf f_i(t)\) with \(W_i\supsetneq W\) do not depend on \(c\in\beta\). Let \(\mathbf S(t,\beta)\) be their sum. For a window \(W'=(I',b')\) with \(\mathbf j\subset I'\) and a strand \(c'\in b'\) let \(g_{W',c'}(t)=f(t,c')-\ell_{W',c'}(t)\), where \(\ell_{W',c'}\) is affine on \(I'\) and equal to \(f(\cdot,c')\) at the end points of \(I'\). If \(W'\) is quiet, then \(|g_{W',c'}(t)|\le\kappa|I'|\) by (6.17). We define
\[
\mathbf F_s(t,\beta)=\mathbf S(t,\beta)+a_s(W)\,g_{W,c_\beta}(t).
\]
For strands the value is given by (7.14). Let \(\beta^e=\{c\}\) be a strand, and let \(W_i\supset W_{i+1}\supset\dots\supset W_K\) be the windows at the strand \(c\) with \(\mathbf j\subset I_i\); so \(W_{i-1}=W\). Since \(\ell_{W_{i'+1}}-\ell_{W_{i'}}=g_{W_{i'},c}-g_{W_{i'+1},c}\) and \(g_{W_K,c}=0\), the terms \(\mathbf f_{i'}(t)\), \(i'\ge i\), have the sum
\[
a_s(W_i)g_{W_i,c}(t)+\sum_{i<i'<K}(a_s(W_{i'})-a_s(W_{i'-1}))\,g_{W_{i'},c}(t).
\]
Only quiet \(W_{i'}\) contribute to the last sum, so it is at most \(4\kappa\sum_{i'>i}|I_{i'}|\le C\kappa|I_i|\le C\varepsilon_1r(\beta)\). Hence in all cases, if \(W^e=(I^e,\beta^e)\) is the child of \(W\) with \(\mathbf j\subset I^e\), and \(c'=c_{\beta^e}\) (\(c'=c\) if \(\beta^e=\{c\}\)),
\[
\mathbf F_s(t,\beta^e)-\mathbf F_s(t,\beta)=Y_s^e(t,\beta)+a_s(W)\,\mathbf R+(a_s(W^e)-a_s(W))\,g_{W^e,c'}(t)+O(\varepsilon_1r(\beta)),
\]
\[
\mathbf R=\ell_{W^e}(t)-\ell_W^e(t)+g_{W^e,c'}(t)-g_{W,c_\beta}(t).
\]
If \(a_s(W^e)\ne a_s(W)\), then \(W^e\) is quiet and \(|g_{W^e,c'}(t)|\le\kappa|I^e|\le\varepsilon_1r(\beta)\). For functions \(\phi\) on \(h\mathbb Z\) let \(\langle\phi\rangle_I(t)\) be the value at \(t\) of the affine function on \(I\) which is equal to \(\phi\) at the end points of \(I\). Then
\[
\mathbf R=\bigl\langle P(\cdot,\beta^e)-f(\cdot,c')\bigr\rangle_{I^e}(t)-\bigl\langle P(\cdot,\beta^e)-f(\cdot,c_\beta)\bigr\rangle_I(t)+f(t,c')-f(t,c_\beta).\tag{7.19}
\]
Since \(P(t',\beta^e)\) is an average of the values \(f(t',c)\), \(c\in\beta^e\), \(|\mathbf R|\le3r(\beta)\). With (7.11) this gives the first estimate.

Now let \(s\in\mathcal L(e')\) for all \(e'\in\mathcal E(\mathbf j,\beta)\).

*(a) \(|a_s(W)\mathbf R|\le C(\mu+\varepsilon_1)r(\beta)\).* Let \((K,\beta)\) be the \(k\)-window at \(\beta\) with \(\mathbf j\subset K\). If \(W\) is busy, then by (7.7) \(l\) is busy at \((K,\beta)\), and \(W_1(K,\beta)\in\mathcal E(P(W))\cap\mathcal E(\mathbf j,\beta)\). So \(s\in\mathcal L(P(W))\) and \(a_s(W)=0\). Let \(W\) be quiet, so \(P(W)=W\). If \(\mathbf j\subset\Theta\) for a unit \((\beta,\Theta)\), then this unit belongs to \(\mathcal E(W)\cap\mathcal E(\mathbf j,\beta)\), and again \(a_s(W)=0\). If \(\mathbf j\) is contained in no unit at \(\beta\), then \(l\) is not active at \((K,\beta)\), so \(D_f(t,\beta)\le\mu\). By (1.2) and (6.17) \(|f(t',c)-f(t',c'')|\le2\mu r(\beta)+2\kappa|I|=2(\mu+\varepsilon_1)r(\beta)\) for all \(c,c''\in\beta\), \(t'\in I\). So all three terms in (7.19) are at most \(2(\mu+\varepsilon_1)r(\beta)\).

*(b) \(|Y_s^e(t,\beta)|\le\mu r(\beta)\).* We use the notation of 7.3; let \(W=W^i\), \(t\in I^i=[t_{i-1},t_i]\). It suffices to show \(|Y_s^e(t_{i'})|\le\mu r(\beta)\) for \(i'\in\{i-1,i\}\).

First let \(Y_s^e(t_{i'})=Z_s^e(t_{i'};W^*)\) with \(W^*\in\{W^{i'},W^{i'+1}\}\). If \(\mathrm{exc}(u(t_{i'}))=0\), then \(|Y_s^e(t_{i'})|\le\mu r(\beta)\). Otherwise let \((\beta,\Theta)\) be the unit in (7.8). We have \(\mathcal L^C(W^*)=\mathcal L((\beta,\Theta))\). There is a \(k\)-window \((K,\beta)\) with \(t_{i'}\in K\), \(\operatorname{int}K\cap(0,1)\ne\emptyset\), and \(K^{(2)}\subset\Theta\) (if \(t_{i'}\notin(0,1)\), replace \(t_{i'}\) by \(0\) or \(1\)). Since \(\mathbf j\subset I^i\), \(t_{i'}\in I^i\) and \(|I^i|=|K|\), we have \(\mathbf j\subset K^{(2)}\subset\Theta\). So \((\beta,\Theta)\in\mathcal E(\mathbf j,\beta)\), \(s\in\mathcal L^C(W^*)\), \(A_s(W^*)=0\), and \(|Y_s^e(t_{i'})|\le\mu r(\beta)\).

In the other case \(W^{i'}\) is not correcting. Let \(j<i'\) be as in (7.10) (for \(i'\)). The windows \(W^{j+1},\dots,W^{i'}\) are busy. Let \((K,\beta)\) be a \(k\)-window with \(\operatorname{int}K\cap\operatorname{int}I^{i'}\ne\emptyset\) which contains the atom to the left of \(t_{i'}\) if \(i'=i-1\), and which contains \(\mathbf j\) if \(i'=i\). Then \(\mathbf j\subset K^{(2)}\). By (7.7) \(l\) is busy at \((K,\beta)\) and \(W_1(K,\beta)\in\mathcal E(P(W^{i'}))\cap\mathcal E(\mathbf j,\beta)\). So \(a_s(W^{i'})=0\), and \(Y_s^e(t_{i'})=Z_s^e(t_j;W^{j+1})\) by (7.10). If \(\mathrm{exc}(u(t_j))\neq0\), let \((\beta,\Theta)\) be the unit in (7.8) for \(t_j\). Since \(l\) is busy, hence active, at all \(k\)-windows \((K_1,\beta)\) for which \(\operatorname{int}K_1\) meets one of the intervals \(I^{j+1},\dots,I^{i'}\), all these \(K_1^{(2)}\) are contained in \(\Theta\). So \(\mathbf j\subset K^{(2)}\subset\Theta\), and \((\beta,\Theta)\in\mathcal E(\mathbf j,\beta)\). Hence \(s\in\mathcal L((\beta,\Theta))=\mathcal L^C(W^{j+1})\) and \(A_s(W^{j+1})=0\). So \(|Y_s^e(t_{i'})|\le\mu r(\beta)\) in all cases. \(\square\)

With these node values, (4.2), (7.18) and Lemma 7.3 give
\[
|\mathbb E\,\mathrm{II}_s|\le C\,\mathbb E\,\mathrm{val}_{J(s)}+C(\mu+\varepsilon_1)B_{\mathbf J}+C\,\mathrm{Ex}_2,\qquad\mathrm{Ex}_2=\mathbb E\sum_t\sum_{\beta,e}\sum_{e'\in\mathcal E(\mathbf j_t,\beta)}1_{\mathcal X(e')}(s)\,h\,r(\beta)|D_s(t,\beta^e)| .\tag{7.20}
\]

## 8. End of the proof of Proposition 3.1

By (7.15), Lemma 7.2, (7.20) and Lemma 7.1 there is a constant \(C_3=C_3(m,R)\) such that for every value of \(\mathbf J\)
\[
\delta\le C_3\bigl(\mathbb E_s\mathrm{val}_{J(s)}+\mathrm{Ex}_1+\mathrm{Ex}_2+\mathrm{err}\cdot B_{\mathbf J}\bigr),\tag{8.1}
\]
\[
\mathrm{err}=\mu+\varepsilon_1+\frac{(k_0+1)^2}{\pi_{\min}^2\varepsilon_8^2\Lambda}+R^{-k_0/2}+(\mu+\varepsilon_8)\frac{\lambda^2}{A_2^2}+\frac1{\pi_{\min}}\Bigl(\varepsilon_1+A_2+\frac{\lambda^2}{A_2^2\Lambda}\Bigr)^{1/2}
\]
(note \(\kappa\le\varepsilon_1\) and \(\Lambda^{-1}\le(\lambda^2A_2^{-2}\Lambda^{-1})^{1/2}\)). The numbers \(k_0,A_2,\varepsilon_8\) do not depend on \(\mathbf J\). Now we take the mean over \(\mathbf J\). We have \(\mathbb E_{\mathbf J}\mathbb E_s\mathrm{val}_{J(s)}=\mathbb E_J\mathrm{val}_J<c_0\delta\) by (4.5), \(\mathbb E_{\mathbf J}B_{\mathbf J}\le B\) by (4.9), and by (4.8), applied for every \(w\) and for every \((t,\beta,e,e')\),
\[
\mathbb E_{\mathbf J}(\mathrm{Ex}_1+\mathrm{Ex}_2)\le6m_2\gamma_>\,\mathbb E_Jm_J\le6m_2\gamma_>B .
\]
Note that the events in \(\mathcal E\) and the sets \(\mathcal E(\mathbf j,\beta)\) depend only on \(l\), not on \(\mathbf J\) and \(\tau\). So
\[
\delta\le C_3\bigl(c_0\delta+(6m_2\gamma_>+\mathrm{err})B\bigr).\tag{8.2}
\]
Let \(c_0=\min(1,1/(4C_3))\). If
\[
C_3(6m_2\gamma_>+\mathrm{err})B\le\delta/4,\tag{8.3}
\]
then (8.2) is a contradiction, so (4.5) is false. This proves Proposition 3.1, if the parameters satisfy (8.3) for every \(k\le q\). \(\square\)

## 9. The choice of the parameters, and the end of the proof of Theorem 1

Let \(F\) and \(0<\delta\le1\) be given. The constants \(c_0\), \(c_1\) and \(C_3\) depend only on \(m,R\). Let \(\varepsilon_0=c_1\delta\) and \(\eta_k=2^{-k}\varepsilon_0\). Suppose that \(\lambda_j,\kappa_j,\mu_j,\gamma_j,I_j,\pi_j\) are chosen for \(j<k\). Then \(\mathcal S=\mathcal S_k\) and \(\pi_{\min}=\pi_{\min}(k)\) are determined, and \(B=B_k=C/\eta_k\). We choose successively, depending only on these data:

1. \(A_2\in(0,\frac18]\) and \(k_0\in\mathbb N\) such that \(\pi_{\min}^{-1}(3A_2)^{1/2}\) and \(R^{-k_0/2}\) are at most \(\delta/(100C_3B_k)\);
2. \(\varepsilon_1\in(0,1)\) with \(R^3\varepsilon_1\le A_2/4\) and \(\varepsilon_1\le\delta/(100C_3B_k)\);
3. \(\lambda_k\ge\max(1,\lambda_{k-1})\) so large that for \(\Lambda_k=R^{\lambda_k}\) and \(\varepsilon_8=\Lambda_k^{-1/4}\)
\[
\frac{(k_0+1)^2}{\pi_{\min}^2\Lambda_k^{1/2}}\le\frac\delta{100C_3B_k},\qquad\Lambda_k^{-1/4}\frac{\lambda_k^2}{A_2^2}\le\frac\delta{100C_3B_k},\qquad\frac{\lambda_k^2}{A_2^2\Lambda_k}\le A_2 ;
\]
and \(\kappa_k=\varepsilon_1/\Lambda_k\);
4. \(\mu_k\in(0,\frac12]\) with \(\mu_k(1+\lambda_k^2A_2^{-2})\le\delta/(100C_3B_k)\);
5. \(\gamma_k\in(0,\frac12]\) such that
\[
\gamma_k\le2^{-k}\varepsilon_0,\qquad\gamma_k'=22(\lambda_k+1)m^{\lambda_k+2}\gamma_k\le2^{-k}\min\Bigl\{\frac1{24n_3},\ \min_{j\le k}\frac{\delta}{100\,C_3\,m_2B_j}\Bigr\};
\]
6. \(I_k\) and \(\pi_k\) with (2.1).

Since \(\varepsilon_1\le A_2\), \(\mathrm{err}\) is at most \(6\delta/(100C_3B_k)\) for the label group \(k\) (it is at most the sum of the six quantities which are bounded by \(\delta/(100C_3B_k)\) in the choices 1 to 4), and \(\gamma_>=\sum_{j>k}\gamma_j'\le\delta/(100C_3m_2B_k)\). So (8.3) holds, and \(\sum_j\gamma'_j\le1/(24n_3)\), as was required for (4.7). (3.4) holds, too.

*Existence of \(I_k,\pi_k\).* Let \(V=(K,b)\) be a \(k\)-window and \(O_f(V)\ge\kappa_k\), \(\|f\|\le1\). Then \(|f(t,c)-f(t',c)|\ge\kappa_k|K|\) for some \(c\in b\), \(t,t'\in K^*\). Let \(\Gamma\subset K^*\) be a set of at most \(C/\kappa_k\) points such that every point of \(K^*\) has a distance \(\le\kappa_k|K|/8\) from \(\Gamma\), and let \(\Gamma'\subset b\) contain one point of every nonempty intersection of \(b\) with a ball of radius \(\kappa_k|K|/8\) of the ultrametric space \(C_N\). Since \(\operatorname{diam}b\le|K|/\Lambda_k\), \(\Gamma'\) has at most \(C(m,R,\kappa_k)\) points. There are \(\bar c\in\Gamma'\), \(t_0,t_0'\in\Gamma\) with \(|f(t_0,\bar c)-f(t'_0,\bar c)|\ge\kappa_k|K|/2\). The functional \(f\mapsto(f(t_0,\bar c)-f(t_0',\bar c))/(3|K|)\) has norm \(\le1\) on \(X\), and its value is at least \(\kappa_k/6\) in modulus. In the same way, if \(\beta\) is not a strand, \(V=(K,\beta)\) is a \(k\)-window at \(\beta\) and \(D_f(t,\beta)>\mu_k\) for some \(t\in K\), then one of at most \(C(m,R,\Lambda_k,\mu_k)\) functionals \((f(t_0,c)-f(t_0,c'))/r(\beta)\), \(c\in\beta^1,c'\in\beta^2\), of norm \(\le1\) has a value of modulus at least \(\mu_k/2\). So there are numbers \(\mathbf n_k\in\mathbb N\) and \(\mathbf r_k\in\mathbb N\), which depend only on \(m,R,\Lambda_k,\kappa_k,\mu_k\), such that for every \(k\)-window \(V\) there are \(\mathbf n_k\) functionals \(\xi\in B_{X^*}\) with \(\max_\xi|\xi(f)|>1/\mathbf r_k\) whenever \(\|f\|\le1\) and a label with the function \(f\) would be busy or active at \(V\). By [T, Lemma 2.2] there are a finite set \(I_k\subset\mathbb N\), \(\min I_k>\max I_{k-1}\), and a probability \(\pi_k\) on \(I_k\) with \(\pi_k(\mathbf A\cap I_k)\le\gamma_k/\mathbf n_k\) for all \(\mathbf A\in\mathfrak F_{\mathbf r_k}\). Since \((x_i)\) is \(F\)-null, (2.1) follows. We omit the \(i\) with \(\pi_k(i)=0\).

These data depend only on \(F,\delta,m,R\). Then \(q\) is defined by [T, Lemma 2.3] as in Section 3. It depends on \(G\), too. Finally let \(N'\ge N+1\) (this is all that is needed: the windows at the nodes have \(|I|\ge\Lambda_kR^{-N}\ge h\)), and let \(n_*\) be so large that \(R^{n_*}\ge\Lambda_q\), \(4R^{-n_*}<\min_{k\le q}\min(\kappa_k,A_2(k))\).

So we have proved: *for all moduli \(F,G\) and all \(\delta>0\) there is a number \(\mathbf N=\mathbf N(F,G,\delta,m,R)\) such that no space \(X_{N,N'}\), \(N'>N\), contains an \((F,G,\delta)\)-system of length \(\mathbf N\).*

## 10. Finite sums, and the infinite Cantor set

**(10.1)** *The finite \(\ell_\infty\)-sums of spaces \(X_{N,N'}\), \(N'>N\), have property (L) uniformly.* Let \(X_{N_1,N_1'},\dots,X_{N_M,N_M'}\) be given, \(N\ge\max N_a\), \(N'\ge\max N_a'\), \(N'>N\).

(i) \(X_{N_a,N_a'}\) is a 1-complemented subspace of \(X_{N,N'}\): for \(g\in X_{N_a,N_a'}\) let \(\mathsf Ag(t,c)=g(t,c|_{N_a})\), where \(c|_{N_a}\) consists of the first \(N_a\) digits. For \(f\in X_{N,N'}\) let \(\mathsf Bf\) be the function which is equal to \(f(t,(c,c_*'))\) for \(t\in R^{-N_a'}\mathbb Z\), \(c\in C_{N_a}\), and affine between these \(t\); here \(c_*'=(1,\dots,1)\) are the last digits of the base point. Clearly \(\|\mathsf A\|,\|\mathsf B\|\le1\), \(\mathsf B\mathsf A=\mathrm{id}\).

(ii) Let \(j\) be so large that \(m^j\ge M\). The \(\ell_\infty\)-sum of \(M\) copies of \(X_{N,N'}\) is 4-complemented in \(X_{N+j,N'+j}\). Let \(b_1,\dots,b_M\) be different cells of rank \(j+1\) in \(C_{N+j}\) and let \(\iota_a:C_N\to b_a\) put the prescribed first \(j\) digits in front of \(c\). Then \(|\iota_a(c)-\iota_a(c')|=R^{-j}|c-c'|\). For \((g_a)\) let \(\mathsf A(g_a)(t,\iota_a(c))=R^{-j}g_a(\min(R^jt,1),c)\) and \(\mathsf A(g_a)=0\) on the other cells of rank \(j+1\). Since \(|g_a|\le2\|g_a\|\), the difference of the values at two points \((t,c),(t,c')\) in different cells is at most \(4R^{-j}\max\|g_a\|\le4|c-c'|\max\|g_a\|\). So \(\|\mathsf A\|\le4\). For \(f\in X_{N+j,N'+j}\) let \((\mathsf Bf)_a(t,c)=R^j(f(R^{-j}t,\iota_a(c))-f(0,\iota_a(c_*)))\). Then \(\|\mathsf B\|\le1\), \(\mathsf B\mathsf A=\mathrm{id}\). (To have the functions in \(X_{N+j,N'+j}\) vanish at the base point we subtract a constant from \(\mathsf A(g_a)\); this does not change \(\mathsf B\mathsf A\) and the norms.)

So (10.1) follows from the result of Section 9 and [T, Proposition 2.1(iii)].

**Proof of Theorem 1.** By (10.1) and [T, Proposition 2.1(iv)] the \(\ell_\infty\)-sum \(E\) of all spaces \(X_{N,N'}\), \(1\le N<N'<\infty\), has property (L). Let \(c_*=(1,1,\dots)\) and let \((0,c_*)\) be the base point of \(M_\infty\). For the metric \(|t-t'|+|c-c'|\) the Lipschitz constant of a function is the maximum of its two partial Lipschitz constants. For \(f\in\mathrm{Lip}_0(M_\infty)\) let \(\mathsf A_Nf\in X_{N,N+1}\) be the function which is equal to \(f(t,(c,1,1,\dots))\) for \(t\in R^{-N-1}\mathbb Z\cap[0,1]\), \(c\in C_N\), and affine between these \(t\), and let \(\mathsf Af\in E\) have the components \(\mathsf A_Nf\) in \(X_{N,N+1}\) and \(0\) in the other spaces. Then \(\|\mathsf A\|\le1\). Let \(\mathfrak U\) be a free ultrafilter on \(\mathbb N\). For \(g=(g_{N,N'})\in E\) let
\[
(\mathsf Bg)(t,c)=\lim_{N\to\mathfrak U}g_{N,N+1}(t,c|_N).
\]
The first digits in which \(c\ne c'\) differ are seen for all large \(N\), so \(\|\mathsf Bg\|\le\|g\|\). Since \(|\mathsf A_Nf(t,c|_N)-f(t,c)|\le(2R^{-N-1}+R^{-N-1})\|f\|\), we have \(\mathsf B\mathsf A=\mathrm{id}\). By [T, Proposition 2.1(iii)] \(\mathrm{Lip}_0(M_\infty)\) has property (L). By [T, Proposition 2.1(i),(ii)] this space, which is the dual of \(\mathcal F(M_\infty)\), all its duals and \(\mathcal F(M_\infty)\) have the DPP. For the spaces \(\mathrm{Lip}_0(M_N)\) we argue in the same way with the components in \(X_{N,N'}\), \(N'\to\infty\), \(N\) fixed; the numbers in the definition of (L) for \(\mathrm{Lip}_0(M_N)\) are those of \(E\). \(\square\)
