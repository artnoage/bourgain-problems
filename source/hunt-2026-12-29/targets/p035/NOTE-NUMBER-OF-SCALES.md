*Written on 30 December 2026 by an AI agent (Grok Bot using Grok Build). It decides no case of the question of P035. Another AI agent, who had no part in writing the text, audited all of it in a hostile way (`AUDIT-NUMBER-OF-SCALES.md`). The verdict is "valid with minor fixes": no gap was found in the proof of any theorem, lemma or corollary, but one sentence of the summary was not proved in the text. The fixes are made in this version; no theorem and no corollary was changed. Two pieces are taken from the report, with small additions: Remark 5.4(c), (d), which gives the sentence of the summary a precise form with a proof (finding F1), and the paragraph "The bracket after Theorem 3" in Section 5 (finding F2). Some reasons were added after the audit in the proof of Lemma 1.1 (the cover is locally finite; the extension is linear, as the lemma now says) and in Remark 4.2 (derivatives on the set \(S\) in (a); the diagonal choice in (b)). The AI agent that prepared the publication checked all these pieces line by line and found them correct. The report contains second proofs of Theorem 1', Theorem 3, Corollary 3.1, Remark 4.2(b) and Theorem 4, which use parts of the text; there is no independent proof of the whole. The text is not refereed, and no human has checked it. sha256 of the audited version: 08df2d5da6c044dd89cae096a80f5a9f570f0f4c3047c7486dc09c81e50ad3b9.*

# How many scales does a failure of the Dunford–Pettis property of \(W^{k,\infty}(\mathbb T^d)\) need? Quantitative restrictions for all pairs \((k,d)\)

## 0. What is claimed

A Banach space \(X\) has the Dunford–Pettis property (DPP) if \(\langle x_i,y_i\rangle\to0\) for all weakly null sequences \((x_i)\) in \(X\) and \((y_i)\) in \(X^*\). J. Bourgain proved in 1984 that the duals of the spaces \(C^{(k)}(\mathbb T^d)\) have the DPP. In the introduction of his paper (Studia Math. 77 (1984), 245–253) he writes that the proof "is based on sequence arguments and at this point it is not clear how they can be localized in order to show DPP of the bidual spaces". The question suggested by this sentence, whether \(C^{(k)}(\mathbb T^d)^{**}\) has the DPP for \(d\ge2\), is called *Bourgain's question* in this text. By a reduction which is recorded in the sheet of P035 in this collection, the answer is yes if and only if \(W^{k,\infty}(\mathbb T^d)\) has the DPP. (The sheet says about its own proof of the reduction that it is AI-generated, that it was audited by another AI agent, that it is not refereed and that no human has checked it. For \(k=1\) another proof, also AI-generated and not refereed, is in Appendix A of the note [T], which is described in Section 8. The half which gives the results below their meaning is elementary and is proved in Remark 4.1: \(W^{k,\infty}(\mathbb T^d)\) is isomorphic to a complemented subspace of \(C^{(k)}(\mathbb T^d)^{**}\), so a failure of the DPP for the first space is a failure for the second one. The other half is not used here.)

**No case of this question is decided here.** What is proved are restrictions for possible counterexamples, for all \(k,d\ge1\). They say:
* systems of every length with fixed moduli (definition below), which would give a failure of the DPP (Remark 4.2), need functions with a very large number of dyadic scales (Theorems 1 and 2);
* in every counterexample to the DPP there are a number \(\kappa>0\) and infinitely many functions \(f_i\) such that any finitely many of them have maximal slopes \(f_i^\sharp(x)>\kappa\) at a common point \(x\) (the maximal slope \(f^\sharp\) is defined in Theorem 3); for the slopes at a fixed scale this is impossible (Theorem 3 and Remark 5.4). So for every \(J\) a counterexample has a point at which \(J\) of its functions are active, that is, have slopes above a fixed positive number, at \(J\) different dyadic scales (Remark 5.4(d));
* the pairs \((k,d)\) are partially ordered (Theorem 4).

The paper [P] and the note [T], which are quoted below, are described in Section 8.

Throughout, scalars are real. (For complex scalars one splits functions and functionals into real and imaginary parts. In Theorem 2 this gives real operators with \(b'a'+b''a''=\mathrm{id}\) on \(\mathbb R^{2n}\), so \(\operatorname{tr}(b'a')\ge n\) or \(\operatorname{tr}(b''a'')\ge n\), and the proof in Section 4 uses only a lower bound of this kind for the trace. In the proof one then chooses \(\mu\) with \(C_1(mh)^k\Gamma\le\frac14\), because the error term acts on \(\mathbb R^{2n}\).) By \(\log\) we mean the natural logarithm, and \(\mathbb N=\{1,2,\dots\}\). \(\mathrm{Pol}_m\) is the space of the real trigonometric polynomials on \(\mathbb T^d=\mathbb R^d/\mathbb Z^d\) of degree at most \(m\) in each variable, and \(W^{k,\infty}(\mathbb T^d)\) has the norm \(\|f\|_\infty+\max_{|\beta|=k}\|\partial^\beta f\|_\infty\).

**Uniform moduli and systems.** Let \(M_F,M_G:\mathbb N\to\mathbb N\) be functions and \(0<\delta\le1\). An \((M_F,M_G,\delta)\)-*system of length* \(L\) in a Banach space \(X\) consists of \(x_1,\dots,x_L\in B_X\) and \(y_1,\dots,y_L\in B_{X^*}\) with \(|\langle x_i,y_i\rangle|\ge\delta\) for all \(i\) and
\[
\#\{i:|\langle x_i,u\rangle|>1/r\}\le M_F(r)\ \ (u\in B_{X^*}),\qquad
\#\{i:|\langle g,y_i\rangle|>1/r\}\le M_G(r)\ \ (g\in B_{X}),\qquad r\in\mathbb N .\tag{0.1}
\]
These are the \((F,G,\delta)\)-systems of the paper [P] in the special case where the admissible families are given by bounds for the cardinality. If \(X\) has such systems of every length, for fixed \(M_F,M_G,\delta\), then \(X\) does not have property (L) of [P], and for \(X=W^{k,\infty}(\mathbb T^d)\) it follows that \(X\) does not have the DPP (Remark 4.2). For example, if \(\ell_2^n\), \(n=1,2,\dots\), are uniformly complemented in \(X\), then \(X\) has such systems with \(M_F(r)=M_G(r)=Cr^2\).

**Theorem 1.** Let \(k,d\ge1\), \(M_F,M_G\) and \(\delta\) be given.

(i) For every \(\tau>0\) there is a constant \(C_\tau\), depending only on \(\tau,k,d,\delta,M_F,M_G\), such that every \((M_F,M_G,\delta)\)-system \((x_i),(y_i)\) in \(W^{k,\infty}(\mathbb T^d)\) with \(x_1,\dots,x_L\in\mathrm{Pol}_m\), \(m\ge3\), has length \(L\le C_\tau(\log m)^\tau\).

(ii) If \(M_F(r)\le Br^p\) and \(M_G(r)\le Br^{p'}\) for all \(r\), with \(B\ge1\) and \(p,p'\ge0\), then \(L\le C\,(\log\log m)^e\) for \(m\ge16\), where \(e=(p'+1)(p+d+1)\) and \(C\) depends only on \(k,d,\delta,B,p,p'\).

There is no condition on the functionals \(y_i\in W^{k,\infty}(\mathbb T^d)^*\). The condition \(x_i\in\mathrm{Pol}_m\) is only a normalisation: if there is a system of length \(L\), then there is one with trigonometric polynomials, the same moduli and \(\delta/8\) in place of \(\delta\) (Remark 4.1). What is estimated is the degree \(m\).

**Theorem 2.** For all \(k,d\ge1\) there is a constant \(K=K(k,d)\) with the following property. Let \(a:\ell_2^n\to W^{k,\infty}(\mathbb T^d)\) and \(b:W^{k,\infty}(\mathbb T^d)\to\ell_2^n\) be linear maps with \(ba=\mathrm{id}\) and \(a(\ell_2^n)\subset\mathrm{Pol}_m\), \(m\ge1\), and let \(\Gamma=\|a\|\,\|b\|\). Then
\[
n\le K\,\Gamma^2\,\log(2+\log m+\log\Gamma).
\]

So for complemented copies of \(\ell_2^n\) with a fixed constant \(\Gamma\) and \(m\ge3\) we have \(\log m\ge\exp(cn)\), \(c=c(k,d,\Gamma)>0\). For \(k=1\) this is due to [T] (see Section 8); new here is the case \(k\ge2\).

**Theorem 3.** For a function \(f\) on \(\mathbb R^d\) with bounded derivatives of order \(k\) let \(J_xf\) be its Taylor polynomial of degree \(k-1\) at \(x\) and
\[
f^\sharp(x)=\sup\Bigl\{\frac{|\partial^\alpha(J_xf-J_yf)(x)|}{|x-y|^{k-|\alpha|}}:\ y\in\mathbb R^d\setminus\{x\},\ |\alpha|\le k-1\Bigr\}.
\]
(For \(k=1\) this is \(\sup_{y\ne x}|f(x)-f(y)|/|x-y|\).) Let \((f_i)\) be a bounded sequence in \(W^{k,\infty}(\mathbb T^d)\); we consider the \(f_i\) as periodic functions on \(\mathbb R^d\). If the sequence \((f_i^\sharp)\) converges to \(0\) weakly in the space \(\ell_\infty(\mathbb R^d)\) of all bounded functions on \(\mathbb R^d\), then \(\langle f_i,y_i\rangle\to0\) for every weakly null sequence \((y_i)\) in \(W^{k,\infty}(\mathbb T^d)^*\). (The weak convergence \(f_i\to0\) is not needed as a hypothesis; the hypothesis on \(f_i^\sharp\) implies \(f_i-\int f_i\to0\) weakly. This is proved in Section 5, after the proof of the theorem.)

**Theorem 4.** Let \(d\ge1\) and \(1\le j\le k\). Then \(W^{j,\infty}(\mathbb T^d)\) is isomorphic to a complemented subspace of \(W^{k,\infty}(\mathbb T^{d+1})\). So if \(W^{k,\infty}(\mathbb T^{d+1})\) has the DPP, then \(W^{j,\infty}(\mathbb T^d)\) has it for all \(j\le k\). In particular a failure of the DPP for the pair \((1,2)\) would give a failure for all pairs \((k,d)\) with \(k\ge1\), \(d\ge3\).

Theorems 1 and 2 are proved for spaces of Whitney jets on finite sets first (Theorems 1' and 2' below); there the natural parameter is the number \(N\) of dyadic scales of the set. Section 7 says what is settled and what is not.

## 1. Jets and Whitney extension

Fix \(k,d\ge1\). In what follows \(\alpha,\beta,\gamma\) are multi-indices in \(\mathbb N_0^d\); \(\alpha\) always has \(|\alpha|\le k-1\). \(\mathcal P\) is the space of the real polynomials on \(\mathbb R^d\) of degree at most \(k-1\). The letters \(C,c,c_1,c_2,\dots\) denote positive constants that depend only on \(k\) and \(d\).

Let \(E\subset\mathbb R^d\) be a nonempty set. A *jet field* on \(E\) is a family \(P=(P_x)_{x\in E}\) with \(P_x\in\mathcal P\). For \(x\ne y\) in \(E\) let
\[
w_P(x,y,\alpha)=\frac{\partial^\alpha(P_x-P_y)(x)}{|x-y|^{k-|\alpha|}},\qquad
P^\sharp(x)=\sup_{y\in E\setminus\{x\},\,\alpha}|w_P(x,y,\alpha)|,\qquad\|P\|_E=\sup_{x\in E}P^\sharp(x)
\]
(and \(P^\sharp=0\) if \(E\) has only one point). Let \(\mathcal J(E)=\mathcal J^k(E)\) be the space of all jet fields with \(\|P\|_E<\infty\), modulo the fields that are constant (\(P_x=p\) for all \(x\)). These are exactly the fields with \(\|P\|_E=0\), so \(\mathcal J(E)\) is a normed space. All formulas below contain only differences \(P_x-P_y\).

For a function \(f\) on \(\mathbb R^d\) with bounded weak derivatives of order \(k\) let \(|f|_k=\max_{|\beta|=k}\|\partial^\beta f\|_\infty\). Such an \(f\) is of class \(C^{k-1}\), its derivatives of order \(k-1\) are Lipschitz, and we write \(J_xf(z)=\sum_{|\alpha|\le k-1}\partial^\alpha f(x)(z-x)^\alpha/\alpha!\) and \(J_Ef=(J_xf)_{x\in E}\). By Taylor's formula
\[
\|J_Ef\|_E\le c_0|f|_k .\tag{1.1}
\]
In this notation \(f^\sharp=(J_{\mathbb R^d}f)^\sharp\).

For \(P\in\mathcal J(E)\) with \(\|P\|_E\le1\), points \(x,y,y'\in E\) and \(R>0\) with \(|x-y|\le R\), \(0<|y-y'|\le2R\), we have
\[
|\partial^\alpha(P_y-P_{y'})(x)|\le c_3\,\frac{|y-y'|}R\,R^{k-|\alpha|},\qquad c_3=2^{k-1}e^d .\tag{1.2}
\]
Indeed, by Taylor's formula for polynomials the left side is \(\bigl|\sum_{|\beta|\le k-1-|\alpha|}\partial^{\alpha+\beta}(P_y-P_{y'})(y)(x-y)^\beta/\beta!\bigr|\le\sum_\beta|y-y'|^{k-|\alpha|-|\beta|}R^{|\beta|}/\beta!\), and \(|y-y'|^{s}\le|y-y'|(2R)^{s-1}\) for \(s=k-|\alpha|-|\beta|\ge1\).

**Lemma 1.1 (Whitney).** There is a constant \(c_1\) such that for every nonempty closed set \(S\subset\mathbb R^d\) there is a linear map \(\mathcal W_S\) which assigns to every jet field \(P\) on \(S\) with \(\|P\|_S<\infty\) a function \(f=\mathcal W_SP\) on \(\mathbb R^d\) with \(J_xf=P_x\) for all \(x\in S\) and \(|f|_k\le c_1\|P\|_S\). If \(S\) and \(P\) are periodic, that is, \(S+\nu=S\) and \(P_{x+\nu}(z+\nu)=P_x(z)\) for \(\nu\in\mathbb Z^d\), then there is a periodic function \(f\) with these two properties, and \(f\) can be chosen so that it depends linearly on \(P\).

*Proof.* This is Whitney's classical theorem in a homogeneous form; here is the proof. If \(S=\mathbb R^d\), then \(O=\emptyset\) below, and only the last part of the proof is needed. Let \(\varrho(z)=\frac1{20}\operatorname{dist}(z,S)\) and \(O=\mathbb R^d\setminus S\). Choose a maximal family of points \(z_j\in O\) such that the balls \(B(z_j,\varrho(z_j)/5)\) are disjoint. If \(z\in O\), then \(B(z,\varrho(z)/5)\) meets some \(B(z_j,\varrho(z_j)/5)\); since \(\varrho\) is \(\frac1{20}\)-Lipschitz, \(\varrho(z)\) and \(\varrho(z_j)\) differ by a factor of at most \(\frac{11}{10}\) and \(|z-z_j|<\varrho(z_j)\). So the balls \(B(z_j,\varrho(z_j))\) cover \(O\). If \(z\in B(z_j,2\varrho(z_j))\), then \(\varrho(z)\) and \(\varrho(z_j)\) also differ by a factor of at most \(\frac{10}9\), and by comparison of volumes the number of such \(j\) is at most \(C\). In the same way the ball \(B(z,\varrho(z))\) meets at most \(C\) of the balls \(B(z_j,2\varrho(z_j))\). So this cover is locally finite in \(O\), and the functions \(\varphi_j\) and \(f\), which are defined now, are of class \(C^\infty\) on \(O\). Let \(\psi\in C_c^\infty(\mathbb R^d)\), \(0\le\psi\le1\), \(\psi=1\) on \(B(0,1)\), \(\psi=0\) off \(B(0,2)\), \(\psi_j(z)=\psi((z-z_j)/\varrho(z_j))\) and \(\varphi_j=\psi_j/\sum_i\psi_i\) on \(O\). Then \(\sum_j\varphi_j=1\) on \(O\), \(\varphi_j(z)\ne0\) implies \(|z-z_j|\le2\varrho(z_j)\), and \(|\partial^\gamma\varphi_j(z)|\le C\varrho(z)^{-|\gamma|}\) for \(|\gamma|\le k\). Let \(x_j\in S\) be a point with \(|z_j-x_j|=\operatorname{dist}(z_j,S)\), and
\[
f(z)=\sum_j\varphi_j(z)P_{x_j}(z)\ \ (z\in O),\qquad f(z)=P_z(z)\ \ (z\in S).
\]
Let \(\|P\|_S\le1\). Let \(z\in O\), \(x\in S\), and let \(\varphi_j(z)\ne0\). Then \(|x_j-z|\le C\varrho(z)\le C|z-x|\) and \(|x_j-x|\le C|z-x|\), so \(|\partial^\alpha(P_{x_j}-P_x)(z)|\le C|z-x|^{k-|\alpha|}\) for all \(|\alpha|\le k-1\), by Taylor's formula at \(x\). For all \(\gamma\) with \(|\gamma|\le k\)
\[
\partial^\gamma(f-P_x)(z)=\sum_{\gamma'\le\gamma}\binom\gamma{\gamma'}\sum_j\partial^{\gamma'}\varphi_j(z)\,\partial^{\gamma-\gamma'}(P_{x_j}-P_x)(z).
\]
(a) If \(|z-x|=\operatorname{dist}(z,S)=20\varrho(z)\) and \(|\gamma|=k\), then the term with \(\gamma'=0\) vanishes and the others are at most \(C\varrho(z)^{-|\gamma'|}\varrho(z)^{k-|\gamma-\gamma'|}=C\). So \(|\partial^\gamma f(z)|\le C\) for \(|\gamma|=k\), \(z\in O\).
(b) If \(|\gamma|\le k-1\) and \(x\) is as in (a), we get \(|\partial^\gamma(f-P_x)(z)|\le C\varrho(z)^{k-|\gamma|}\). For an arbitrary \(x'\in S\) we compare \(P_x\) with \(P_{x'}\), where \(|x-x'|\le2|z-x'|\), and get \(|\partial^\gamma(f-P_{x'})(z)|\le C|z-x'|^{k-|\gamma|}\) for all \(z\in O\), \(x'\in S\), \(|\gamma|\le k-1\).
For \(|\gamma|\le k-1\) let \(f_\gamma=\partial^\gamma f\) on \(O\) and \(f_\gamma(z)=\partial^\gamma P_z(z)\) for \(z\in S\). By (b) and by \(\|P\|_S\le1\) (if \(z\in S\))
\[
\Bigl|f_\gamma(z)-\sum_{|\beta|\le k-1-|\gamma|}f_{\gamma+\beta}(x')\frac{(z-x')^\beta}{\beta!}\Bigr|\le C|z-x'|^{k-|\gamma|}\qquad(z\in\mathbb R^d,\ x'\in S).
\]
So by induction on \(|\gamma|\) the function \(f\) is of class \(C^{k-1}\) with \(\partial^\gamma f=f_\gamma\), and \(J_{x'}f=P_{x'}\) for \(x'\in S\). The derivatives of order \(k-1\) are Lipschitz with a constant \(C\): for two points whose segment does not meet \(S\) this follows from (a), and otherwise one inserts a point of \(S\) on the segment and uses (b). Therefore \(|f|_k\le C\). The map \(P\mapsto f\) is linear.

*Periodic case.* Let \(f=\mathcal W_SP\) with periodic \(S,P\). For \(z\in\mathbb R^d\), \(x\in S\), \(\nu\in\mathbb Z^d\) we have \(|f(z+\nu)-P_x(z)|=|f(z+\nu)-P_{x+\nu}(z+\nu)|\le C|z-x|^k\|P\|_S\). So on every ball the functions \(z\mapsto f(z+\nu)\), \(\nu\in\mathbb Z^d\), are uniformly bounded, and since \(|f(\cdot+\nu)|_k=|f|_k\), they are also uniformly Lipschitz there. Let \(\tilde f(z)=\mathfrak m_\nu f(z+\nu)\), where \(\mathfrak m\) is an invariant mean on \(\ell_\infty(\mathbb Z^d)\). Then \(\tilde f\) is continuous and periodic. The differences of order \(k\) of \(\tilde f\) are means of those of \(f(\cdot+\nu)\), so \(|\tilde f|_k\le C|f|_k\). Finally \(|\tilde f(z)-P_x(z)|\le C|z-x|^k\|P\|_S\), so \(J_x\tilde f=P_x\) for \(x\in S\). The map \(P\mapsto\tilde f\) is linear, because \(\mathcal W_S\) and the mean are linear. \(\square\)

**Good points and replacement.** Let \(E\) be finite, \(P\in\mathcal J(E)\), \(A>0\), and
\[
S_A(P)=\{x\in E:\ P^\sharp(x)\le A\}.
\]
Then \(\|P|_{S_A(P)}\|_{S_A(P)}\le A\). Let \(P^{(A)}=J_E\,\mathcal W_{S_A(P)}(P|_{S_A(P)})\) if \(S_A(P)\ne\emptyset\) and \(P^{(A)}=0\) otherwise. By Lemma 1.1 and (1.1), with \(c_2=\max(1,c_0c_1)\),
\[
\|P^{(A)}\|_E\le c_2A,\qquad P^{(A)}_x=P_x\ \text{ for }x\in S_A(P).\tag{1.3}
\]

*Functionals.* Let \(E\) be finite with at least two points and let \(\Omega_E\) be the finite set of all \((x,y,\alpha)\), \(x\ne y\) in \(E\). The map \(P\mapsto w_P\) is an isometric embedding of \(\mathcal J(E)\) into \(\ell_\infty(\Omega_E)\). So by the Hahn–Banach theorem every \(y\in B_{\mathcal J(E)^*}\) has the form
\[
\langle P,y\rangle=\sum_{\omega\in\Omega_E}c_\omega\,w_P(\omega),\qquad\sum_\omega|c_\omega|\le1 .\tag{1.4}
\]
If \(\omega=(x,x',\alpha)\) and \(x,x'\in S_A(P)\), then \(w_{P^{(A)}}(\omega)=w_P(\omega)\). So for \(y\) as in (1.4)
\[
|\langle P^{(A)}-P,y\rangle|\le(c_2A+\|P\|_E)\sum_{\omega=(x,x',\alpha)}|c_\omega|\,\bigl(\mathbf 1[x\notin S_A(P)]+\mathbf 1[x'\notin S_A(P)]\bigr).\tag{1.5}
\]

**Scales.** Let \(E\) be finite with at least two points, \(s_0=\min_{x\ne y}|x-y|\). We say that \(E\) *has at most \(N\) scales*, \(N\ge1\), if \(\operatorname{diam}E\le2^Ns_0\). Then for every \(x\in E\) the set \(E\setminus\{x\}\) is the union of the sets \(\{y\in E:2^ss_0\le|x-y|<2^{s+1}s_0\}\), \(s=0,\dots,N\). Let \(R_s=2^{s+1}s_0\).

## 2. Systems with uniform moduli on finite sets

**Theorem 1'.** Let \(E\subset\mathbb R^d\) be a finite set with at least two points and at most \(N\) scales, and suppose that \(\mathcal J^k(E)\) contains an \((M_F,M_G,\delta)\)-system of length \(L\).

(i) For every \(a\in\mathbb N\) we have \(N\ge c\,L^a\) with a constant \(c>0\) that depends only on \(a,k,d,\delta,M_F,M_G\).

(ii) If \(M_F(r)\le Br^p\) and \(M_G(r)\le Br^{p'}\), then \(L\le C(1+\log N)^e\), \(e=(p'+1)(p+d+1)\), where \(C\) depends only on \(k,d,\delta,B,p,p'\).

*Proof.* Let \((P^i)_{i\le L}\), \((y_i)_{i\le L}\) be the system. Replacing \(y_i\) by \(-y_i\), if necessary, we may assume \(\langle P^i,y_i\rangle\ge\delta\).

*Active labels.* For \(x\in E\), \(0\le s\le N\) and \(i\le L\) let
\[
\varphi_i(x,s)=\max\bigl\{|\partial^\alpha(P^i_x-P^i_y)(x)|\,R_s^{|\alpha|-k}:\ y\in E,\ |x-y|<R_s,\ |\alpha|\le k-1\bigr\}\le1 .
\]

**(2.1)** *For \(0<\kappa\le1\) and all \(x,s\) the number of \(i\) with \(\varphi_i(x,s)>\kappa\) is at most \(q_\kappa M_F(\lceil2/\kappa\rceil)\), where \(q_\kappa\le C\kappa^{-d}\).*

Let \(\varsigma=\kappa/(2c_3)\le1\) and let \(Y\) be a maximal \(\varsigma R_s\)-separated subset of \(E\cap\{y:|x-y|<R_s\}\) with \(x\in Y\). By comparison of volumes \(\#Y\le(1+2/\varsigma)^d\). If \(\varphi_i(x,s)>\kappa\), there are \(y,\alpha\) with \(|x-y|<R_s\) and \(|\partial^\alpha(P^i_x-P^i_y)(x)|>\kappa R_s^{k-|\alpha|}\). Choose \(y'\in Y\) with \(|y-y'|<\varsigma R_s\). By (1.2) \(|\partial^\alpha(P^i_x-P^i_{y'})(x)|>\frac\kappa2R_s^{k-|\alpha|}\). So \(y'\ne x\) and \(|w_{P^i}(x,y',\alpha)|>\frac\kappa2\ge1/\lceil2/\kappa\rceil\). The functional \(P\mapsto w_P(x,y',\alpha)\) belongs to \(B_{\mathcal J(E)^*}\). By (0.1) for each of the at most \(C\,\#Y\) pairs \((y',\alpha)\) there are at most \(M_F(\lceil2/\kappa\rceil)\) such labels \(i\). This proves (2.1).

*The random set of labels.* Let \(a,n\in\mathbb N\), \(2n\le L\), and let \(\mathbf J\) be a random subset of \(\{1,\dots,L\}\) with \(n\) elements, with the uniform distribution. Put
\[
G=\sum_{i\in\mathbf J}P^i,\qquad A=2^k(a+1),\qquad H=G^{(A)},\qquad M_1=q_{1/n}M_F(2n).
\]
So \(\|G\|_E\le n\) and \(\|H\|_E\le c_2A\).

Let \(x\in E\), and suppose that for all \(s\in\{0,\dots,N\}\) at most \(a\) labels \(i\in\mathbf J\) satisfy \(\varphi_i(x,s)>1/n\). Let \(y\in E\setminus\{x\}\) and let \(s\) be the number with \(\frac12R_s\le|x-y|<R_s\). Then \(|\partial^\alpha(G_x-G_y)(x)|\le\sum_{i\in\mathbf J}\varphi_i(x,s)R_s^{k-|\alpha|}\le(a+n\cdot\frac1n)R_s^{k-|\alpha|}\le2^k(a+1)|x-y|^{k-|\alpha|}\). So \(x\in S_A(G)\).

Fix \(i_0\le L\). Under the condition \(i_0\in\mathbf J\) the set \(\mathbf J\setminus\{i_0\}\) is a random \((n-1)\)-subset of the other \(L-1\) labels, and \(a\) given labels belong to it with probability at most \((\frac{n-1}{L-1})^a\le(n/L)^a\). If more than \(a\) labels of \(\mathbf J\) belong to the set \(\{i:\varphi_i(x,s)>1/n\}\), which has at most \(M_1\) elements by (2.1), then at least \(a\) labels of \(\mathbf J\setminus\{i_0\}\) belong to it. Hence
\[
\mathbb P(x\notin S_A(G)\,|\,i_0\in\mathbf J)\le(N+1)\,\Bigl(\frac{nM_1}L\Bigr)^a=:\wp\qquad(x\in E,\ i_0\le L).\tag{2.2}
\]

*Pairing with \(y_{i_0}\).* We have
\[
\langle H,y_{i_0}\rangle=\langle P^{i_0},y_{i_0}\rangle+\sum_{i\in\mathbf J,\,i\ne i_0}\langle P^i,y_{i_0}\rangle+\langle H-G,y_{i_0}\rangle\qquad\text{if }i_0\in\mathbf J.
\]
Let \(r_1=\lceil8n/\delta\rceil\). By (0.1) with \(u=y_{i_0}\) all but at most \(M_F(r_1)\) of the numbers \(|\langle P^i,y_{i_0}\rangle|\), \(i\ne i_0\), are at most \(1/r_1\), and all are at most \(1\). So under the condition \(i_0\in\mathbf J\) the mean of the modulus of the second summand is at most \((n-1)(\frac1{r_1}+\frac{M_F(r_1)}{L-1})\le\frac\delta8+\frac{nM_F(r_1)}{L-1}\). By (1.5) and (2.2) the mean of the modulus of the third summand is at most \(2(c_2A+n)\wp\). Suppose now that
\[
L\ge2n,\qquad L-1\ge\frac{8nM_F(r_1)}\delta,\qquad 2(c_2A+n)\,\wp\le\frac\delta8 .\tag{2.3}
\]
Then \(\mathbb E[\langle H,y_{i_0}\rangle\,|\,i_0\in\mathbf J]\ge\frac58\delta\) for all \(i_0\le L\), and so
\[
\mathbb E\Bigl[\frac1n\sum_{i\in\mathbf J}\langle H,y_i\rangle\Bigr]=\frac1n\sum_{i\le L}\frac nL\,\mathbb E[\langle H,y_i\rangle\,|\,i\in\mathbf J]\ge\tfrac58\delta .\tag{2.4}
\]
On the other hand, \(H/(c_2A)\in B_{\mathcal J(E)}\). So by (0.1), for every value of \(\mathbf J\) and every \(r\in\mathbb N\), \(\frac1n\sum_{i\in\mathbf J}|\langle H,y_i\rangle|\le c_2A\bigl(\frac1r+\frac{M_G(r)}n\bigr)\). With
\[
r=\Bigl\lceil\frac{8c_2A}\delta\Bigr\rceil,\qquad n=\max\Bigl(1,\Bigl\lceil\frac{8c_2A\,M_G(r)}\delta\Bigr\rceil\Bigr)\tag{2.5}
\]
this is at most \(\frac\delta4\), a contradiction to (2.4). Therefore (2.3) is false for these numbers \(A,r,n\), which depend only on \(a,k,d,\delta,M_G\).

*(i)* Let \(L_0\) be a number, depending only on \(a,k,d,\delta,M_F,M_G\), such that the first two conditions in (2.3) hold for \(L\ge L_0\). For \(L\ge L_0\) the third one is false, so \(\wp>0\), \(M_1\ge1\) and
\[
2N\ge N+1>\frac\delta{16(c_2A+n)}\Bigl(\frac L{nM_1}\Bigr)^a .\tag{2.6}
\]
For \(L<L_0\) we have \(N\ge1\ge L_0^{-a}L^a\). This proves (i).

*(ii)* In this part \(C,C',c,c',\dots\) may depend also on \(\delta,B,p,p'\). We have \(A\le2^{k+1}a\), \(r\le Ca\), \(n\le Ca^{p'+1}\), \(M_1\le Cn^{d+p}\), so \(nM_1\le C'a^{e}\), and \(2n+1+8nM_F(r_1)/\delta\le C'n^{p+1}\le C''a^{e}\). Let \(C_*\) be larger than \(C''\) and than \(C'\) times the base of the natural logarithm. If \(L\ge C_*a^e\), then the first two conditions in (2.3) hold and \(L/(nM_1)\ge\exp(1)\). By (2.6) \(2N\ge c\,a^{-p'-1}\exp(a)\ge c'\exp(a/2)\). If \(L\ge C_*\), we take \(a=\lfloor(L/C_*)^{1/e}\rfloor\ge1\) and get \((L/C_*)^{1/e}\le a+1\le C(1+\log N)\). If \(L<C_*\), there is nothing to prove. \(\square\)

## 3. Gaussian and Rademacher sums of jets

Let \(\xi=(\xi_1,\dots,\xi_n)\) be a sequence of independent symmetric signs or of independent standard Gaussian variables. For \(c\in\mathbb R^n\), \(\langle\xi,c\rangle=\sum\xi_ic_i\), and \(|c|\) is the Euclidean norm. We use
\[
\mathbb P(|\langle\xi,c\rangle|>\lambda|c|)\le2e^{-\lambda^2/2}\ (\lambda\ge0),\qquad\mathbb E\langle\xi,c\rangle^4\le3|c|^4 .\tag{3.1}
\]

**Theorem 2'.** There is a constant \(K_0=K_0(k,d)\) with the following property. Let \(E\) be a finite set with at least two points and at most \(N\) scales, and let \(P^1,\dots,P^n\in\mathcal J^k(E)\) with \(\|\sum_ic_iP^i\|_E\le1\) for all \(c\in\mathbb R^n\) with \(|c|\le1\). Then there are \(F_\xi\in\mathcal J^k(E)\), depending measurably on \(\xi\), with
\[
\|F_\xi\|_E\le K_0\sqrt{\log(N+2)}\ \text{ for all }\xi,\qquad\mathbb E[\xi_iF_\xi]=P^i\quad(i=1,\dots,n).
\]

*Proof.* For a vector \(\mathbf P=(P^1,\dots,P^n)\) of jet fields and \(\omega\in\Omega_E\) let \(\mathbf w_{\mathbf P}(\omega)=(w_{P^i}(\omega))_{i\le n}\in\mathbb R^n\) and \(|||\mathbf P|||=\max_\omega|\mathbf w_{\mathbf P}(\omega)|=\max_{|c|\le1}\|\sum c_iP^i\|_E\). So \(|||\mathbf P|||\le1\). Let \(G_\xi=\sum_i\xi_iP^i\).

*Step 1. One scale.* Let \(x\in E\), \(0\le s\le N\), \(R=R_s\), \(|\alpha|\le k-1\) and \(D=\{y\in E:|x-y|<R\}\). For \(y\in D\) let \(\mathbf z_y=(\partial^\alpha(P^i_x-P^i_y)(x)R^{|\alpha|-k})_{i\le n}\in\mathbb R^n\). So \(\mathbf z_x=0\), and by (1.2), applied to \(\sum c_iP^i\) with \(|c|\le1\), \(|\mathbf z_y-\mathbf z_{y'}|\le c_3|y-y'|/R\) for \(y,y'\in D\). We claim that for \(t\ge0\)
\[
\mathbb P\bigl(\max_{y\in D}|\langle\xi,\mathbf z_y\rangle|>K_1(1+t)\bigr)\le2e^{-t^2},\qquad K_1=K_1(k,d).\tag{3.2}
\]
For \(j\ge0\) let \(Y_j\) be a maximal \(2^{-j}R\)-separated subset of \(D\) that contains \(x\); so \(Y_0=\{x\}\) and \(\#Y_j\le(2^{j+1}+1)^d\le(3\cdot2^j)^d\). For \(y\in D\) let \(\pi_j(y)\in Y_j\) with \(|y-\pi_j(y)|<2^{-j}R\). Then \(\pi_j(y)=y\) for large \(j\), and \(|\pi_j(y)-\pi_{j+1}(y)|<\frac322^{-j}R\). The number of pairs in \(Y_j\times Y_{j+1}\) is at most \((18\cdot4^j)^d\). Let \(\lambda_j^2=2(d\log(18\cdot4^j)+j+1+t^2)\). By (3.1) the probability that \(|\langle\xi,\mathbf z_u-\mathbf z_v\rangle|>\lambda_jc_3\frac322^{-j}\) for some \(j\ge0\) and some \((u,v)\in Y_j\times Y_{j+1}\) with \(|u-v|<\frac322^{-j}R\) is at most \(\sum_{j\ge0}2(18\cdot4^j)^de^{-\lambda_j^2/2}=\sum_{j\ge0}2e^{-j-1-t^2}\le2e^{-t^2}\). Otherwise \(|\langle\xi,\mathbf z_y\rangle|\le\sum_j\lambda_jc_3\frac322^{-j}\le K_1(1+t)\) for all \(y\in D\). This proves (3.2).

*Step 2. Good points.* Let \(\sigma\ge1\) be a constant, to be chosen depending on \(k,d\) only, \(t=\sqrt{\sigma\log(N+2)}\) and \(A=2^kK_1(1+t)\). If \(x\in E\) and the event in (3.2) does not happen for any \(s\in\{0,\dots,N\}\) and any \(\alpha\), then for \(y\in E\) with \(\frac12R_s\le|x-y|<R_s\) we have \(|\partial^\alpha((G_\xi)_x-(G_\xi)_y)(x)|\le K_1(1+t)R_s^{k-|\alpha|}\le A|x-y|^{k-|\alpha|}\), so \(x\in S_A(G_\xi)\). Therefore
\[
\mathbb P(x\notin S_A(G_\xi))\le C(N+1)e^{-t^2}\le C(N+2)^{1-\sigma}\qquad(x\in E).\tag{3.3}
\]
Let \(F'_\xi=(G_\xi)^{(A)}\). It depends measurably on \(\xi\), because \(S_A(G_\xi)\) takes finitely many values and \(\mathcal W_S\) is linear for each \(S\). By (1.3) \(\|F'_\xi\|_E\le c_2A\). Let \(\mathbf h=(h^1,\dots,h^n)\), \(h^i=\mathbb E[\xi_iF'_\xi]\).

*Step 3.* *If \(\sigma\) is large enough, then \(|||\mathbf P-\mathbf h|||\le\frac12\).* Since \(\mathbb E[\xi_iG_\xi]=P^i\), for \(\omega=(x,y,\alpha)\in\Omega_E\) and \(|c|\le1\) we have \(\sum_ic_i(w_{h^i}-w_{P^i})(\omega)=\mathbb E[\langle\xi,c\rangle\Delta]\) with \(\Delta=w_{F'_\xi}(\omega)-w_{G_\xi}(\omega)\). By (1.3) \(\Delta=0\) if \(x,y\in S_A(G_\xi)\). Always \(|\Delta|\le c_2A+|\langle\xi,\mathbf w_{\mathbf P}(\omega)\rangle|\). By Hölder's inequality, (3.1) and (3.3)
\[
|\mathbb E[\langle\xi,c\rangle\Delta]|\le3^{1/4}\,(c_2A+3^{1/4})\,\bigl(2C(N+2)^{1-\sigma}\bigr)^{1/2}.
\]
Here \(A\le C\sqrt{\sigma\log(N+2)}\), so the right side is at most \(\frac12\) for all \(N\ge1\) if \(\sigma\) is large enough. Fix such a \(\sigma\).

*Step 4. Iteration.* Let \(\mathbf P^{(0)}=\mathbf P\). If \(\mathbf P^{(j)}\) with \(|||\mathbf P^{(j)}|||\le1\) is given, let \(F_\xi^{(j)}\) and \(\mathbf h^{(j)}\) be the fields \(F'_\xi\) and \(\mathbf h\) constructed above for \(\mathbf P^{(j)}\), and \(\mathbf P^{(j+1)}=2(\mathbf P^{(j)}-\mathbf h^{(j)})\). By Step 3 \(|||\mathbf P^{(j+1)}|||\le1\). Then \(\sum_{j=0}^m2^{-j}\mathbf h^{(j)}=\mathbf P-2^{-m-1}\mathbf P^{(m+1)}\to\mathbf P\). So \(F_\xi=\sum_{j\ge0}2^{-j}F_\xi^{(j)}\) has the required properties, with \(\|F_\xi\|_E\le2c_2A\le K_0\sqrt{\log(N+2)}\). \(\square\)

**Corollary 3.1.** Let \(E\) and \(N\) be as in Theorem 2'.

(i) For \(y_1,\dots,y_n\in\mathcal J^k(E)^*\) we have \(\bigl(\sum_i\|y_i\|^2\bigr)^{1/2}\le K_0\sqrt{\log(N+2)}\;\mathbb E\bigl\|\sum_i\xi_iy_i\bigr\|\). So the cotype 2 constant of \(\mathcal J^k(E)^*\) is at most \(K_0\sqrt{\log(N+2)}\).

(ii) If \(a:\ell_2^n\to\mathcal J^k(E)\) and \(b:\mathcal J^k(E)\to\ell_2^n\) are linear, then \(|\operatorname{tr}(ba)|\le K_0\sqrt{n\log(N+2)}\,\|a\|\,\|b\|\).

*Proof.* (i) Let \(Q^i\in B_{\mathcal J(E)}\) with \(\langle Q^i,y_i\rangle=\|y_i\|\), \(c_i\ge0\), \(\sum c_i^2=1\), and \(P^i=c_iQ^i\). For \(|b|\le1\) we have \(\|\sum b_iP^i\|\le\sum|b_i|c_i\le1\). With \(F_\xi\) from Theorem 2' we get \(\sum c_i\|y_i\|=\sum_i\mathbb E\langle\xi_iF_\xi,y_i\rangle=\mathbb E\langle F_\xi,\sum\xi_iy_i\rangle\le K_0\sqrt{\log(N+2)}\,\mathbb E\|\sum\xi_iy_i\|\). Take the supremum over \(c\). (ii) We may assume \(\|a\|=1\). Let \(e_i\) be the unit vectors, \(P^i=a(e_i)\), \(y_i=b^*(e_i)\). Then \(\|\sum c_iP^i\|\le|c|\) and \(\operatorname{tr}(ba)=\sum_i\langle P^i,y_i\rangle=\mathbb E\langle F_\xi,b^*\xi\rangle\), and \(\mathbb E\|b^*\xi\|\le\|b\|\,\mathbb E|\xi|\le\|b\|\sqrt n\). \(\square\)

## 4. Transference to \(W^{k,\infty}(\mathbb T^d)\); proofs of Theorems 1 and 2

Let \(X=W^{k,\infty}(\mathbb T^d)\). For \(f\in X\) and \(|\beta|\le k\) we have \(\|\partial^\beta f\|_\infty\le C\|f\|_X\): on a ball of radius \(1\) with centre \(x\) the polynomial \(J_xf\) differs from \(f\) by at most \(C|f|_k\), so it is bounded by \(C\|f\|_X\) on this ball, and its coefficients are bounded by \(C\|f\|_X\).

**The operators.** Let \(\chi_1,\dots,\chi_M\in C^\infty(\mathbb T^d)\), \(M=M(d)\), be a partition of unity, \(\sum_j\chi_j=1\), such that the support of \(\chi_j\) is contained in \(z_j+(-\frac18,\frac18)^d\) for a point \(z_j\in\mathbb T^d\), and let \(\eta_j\in C^\infty(\mathbb T^d)\) with \(\eta_j=1\) on the support of \(\chi_j\) and \(\eta_j=0\) off \(z_j+(-\frac14,\frac14)^d\). We identify \(z_j+(-\frac12,\frac12)^d\) with the cube \((-\frac12,\frac12)^d\subset\mathbb R^d\). For \(f\in X\) let \(T_jf\) be the function on \(\mathbb R^d\) with \(T_jf(z)=(\chi_jf)(z_j+z)\) for \(z\in(-\frac12,\frac12)^d\) and \(T_jf=0\) elsewhere. For a function \(g\) on \([-\frac12,\frac12]^d\) let \(R_jg\) be the function on \(\mathbb T^d\) with \(R_jg(z_j+z)=\eta_j(z_j+z)g(z)\) for \(z\in(-\frac12,\frac12)^d\), and \(R_jg=0\) elsewhere. Then
\[
|T_jf|_k\le C\|f\|_X,\qquad\sum_{j=1}^MR_jT_jf=f .\tag{4.1}
\]
Let \(h=1/(2\mu)\), \(\mu\in\mathbb N\), and \(E=h\mathbb Z^d\cap[-\frac12,\frac12]^d\). The set \(E\) has at most \(N=\lceil\log_2(\sqrt d/h)\rceil\) scales. Let \(e_0=(-\frac12,\dots,-\frac12)\in E\). Every class in \(\mathcal J(E)\) has a unique representative \(P\) with \(P_{e_0}=0\), and we let \(WP=\mathcal W_EP\) for this representative. Then \(|WP|_k\le C\|P\|_E\) and \(J_{e_0}WP=0\). So by Taylor's formula all derivatives of \(WP\) of order at most \(k\) are bounded by \(C\|P\|_E\) on \([-\frac12,\frac12]^d\), and
\[
\|R_jWP\|_X\le C\|P\|_E\qquad(P\in\mathcal J(E)).\tag{4.2}
\]
For \(f\in X\) the jet field \(J_ET_jf\) vanishes at \(e_0\), and \(\|J_ET_jf\|_E\le C\|f\|_X\) by (1.1), (4.1). The function \(g_j=T_jf-WJ_ET_jf\) satisfies \(|g_j|_k\le C\|f\|_X\) and \(J_xg_j=0\) for all \(x\in E\). Every point of \([-\frac12,\frac12]^d\) has distance at most \(\sqrt d\,h\) from \(E\). Hence
\[
|g_j|\le Ch^k\|f\|_X\quad\text{on }[-\tfrac12,\tfrac12]^d,\qquad g_j=T_jf-WJ_ET_jf.\tag{4.3}
\]
Finally, let \(m\in\mathbb N\) and let \(V_m\) be the convolution on \(\mathbb T^d\) with \(\prod_{l=1}^dv_m(x_l)\), where \(v_m=2\Phi_{2m}-\Phi_m\) and \(\Phi_m(x)=\sum_{|j|<m}(1-\frac{|j|}m)e^{2\pi ijx}\ge0\) is Fejér's kernel. The Fourier coefficients of \(v_m\) are \(1\) for \(|j|\le m\) and \(0\) for \(|j|\ge2m\), and \(\|v_m\|_{L^1}\le3\). So \(V_mf=f\) for \(f\in\mathrm{Pol}_m\), \(\|V_mf\|_X\le3^d\|f\|_X\), and by Bernstein's inequality
\[
\|V_mg\|_X\le Cm^k\|g\|_\infty\qquad(g\in L^\infty(\mathbb T^d)).\tag{4.4}
\]

**Proof of Theorem 1.** Let \((x_i)_{i\le L}\), \((y_i)_{i\le L}\) be an \((M_F,M_G,\delta)\)-system in \(X\) with \(x_i\in\mathrm{Pol}_m\). For \(j\le M\) let \(P^{i,j}=J_ET_jx_i\in\mathcal J(E)\) and let \(y_{i,j}\in\mathcal J(E)^*\) be the functional \(\langle P,y_{i,j}\rangle=\langle V_mR_jWP,y_i\rangle\). By (4.1), (4.3) and (4.4)
\[
\sum_{j=1}^M\langle P^{i,j},y_{i,j}\rangle=\Bigl\langle V_m\sum_jR_j(T_jx_i-g_{i,j}),y_i\Bigr\rangle=\langle x_i,y_i\rangle-\sum_j\langle V_mR_jg_{i,j},y_i\rangle,
\]
where \(g_{i,j}\) is the function \(g_j\) for \(f=x_i\), and the last sum is at most \(C_1(mh)^k\) in absolute value. We choose \(\mu\) as the smallest integer with \(C_1(mh)^k\le\delta/2\). Then for every \(i\) there is \(j\le M\) with \(|\langle P^{i,j},y_{i,j}\rangle|\ge\delta/(2M)\). So there are \(j\) and a set \(\Lambda\subset\{1,\dots,L\}\) with at least \(L/M\) elements such that this holds for all \(i\in\Lambda\) with the same \(j\). Let \(C_2\ge1\) be a constant such that \(\|J_ET_jf\|_E\le C_2\|f\|_X\) and \(\|V_mR_jWP\|_X\le C_2\|P\|_E\). For \(u\in B_{\mathcal J(E)^*}\) we have \(\langle C_2^{-1}P^{i,j},u\rangle=\langle x_i,u'\rangle\) with \(u'\in B_{X^*}\), and for \(Q\in B_{\mathcal J(E)}\) we have \(\langle Q,C_2^{-1}y_{i,j}\rangle=\langle g,y_i\rangle\) with \(g\in B_X\). So \((C_2^{-1}P^{i,j})_{i\in\Lambda}\), \((C_2^{-1}y_{i,j})_{i\in\Lambda}\) is an \((M_F,M_G,\delta')\)-system in \(\mathcal J(E)\) of length at least \(L/M\), with \(\delta'=\delta/(2MC_2^2)\). The number of scales of \(E\) is at most \(\log_2m+C(1+\log\frac1\delta)\). Now Theorem 1'(i) with \(a\ge1/\tau\) gives (i), and Theorem 1'(ii) gives (ii). \(\square\)

**Proof of Theorem 2.** Let \(a_j=J_ET_ja:\ell_2^n\to\mathcal J(E)\) and \(b_j=bV_mR_jW:\mathcal J(E)\to\ell_2^n\). Then \(\|a_j\|\le C\|a\|\) and \(\|b_j\|\le C\|b\|\). As in the last proof, for \(c\in\mathbb R^n\), \(f=a(c)\) and the functions \(g_j\) in (4.3),
\[
\sum_{j=1}^Mb_ja_jc=bV_ma(c)-\sum_jbV_mR_jg_j=c-\sum_jbV_mR_jg_j,\qquad\Bigl|\sum_jbV_mR_jg_j\Bigr|\le C_1(mh)^k\Gamma|c| .
\]
We choose \(\mu\) as the smallest integer with \(C_1(mh)^k\Gamma\le\frac12\). Note that \(\Gamma\ge1\). Then \(\|\mathrm{id}-\sum_jb_ja_j\|\le\frac12\), so \(\operatorname{tr}\sum_jb_ja_j\ge\frac n2\), and there is \(j\) with \(\operatorname{tr}(b_ja_j)\ge\frac n{2M}\). By Corollary 3.1(ii) \(\frac n{2M}\le C\sqrt{n\log(N+2)}\,\Gamma\), where \(N\le\log_2m+C(1+\log\Gamma)\). This gives the claim. \(\square\)

**Remark 4.1 (the bidual, and why polynomials are enough).** Let \(X=W^{k,\infty}(\mathbb T^d)\) and let \(Z=C^{(k)}(\mathbb T^d)\subset X\) with the same norm. Let \(\sigma_n\) be the convolution with \(\prod_{l\le d}\Phi_n(x_l)\). It is a contraction from \(X\) to \(Z\) with range in \(\mathrm{Pol}_n\), and \(\sigma_nz\to z\) in \(Z\) for \(z\in Z\).

(a) *\(X\) is isomorphic to a complemented subspace of \(Z^{**}\).* Let \(\mathcal U\) be a free ultrafilter on \(\mathbb N\) and \(\mathsf jf=w^*\text{-}\lim_{n\to\mathcal U}\sigma_nf\in Z^{**}\) for \(f\in X\). For \(\varphi\in Z^{**}\) let \(\pi(\varphi)\in L^\infty(\mathbb T^d)\) be defined by \(\int\pi(\varphi)g=\varphi(h\mapsto\int hg)\), \(g\in L^1(\mathbb T^d)\). Then \(\|\mathsf j\|\le1\) and \(\|\pi(\varphi)\|_\infty\le\|\varphi\|\). For \(g\in C^\infty(\mathbb T^d)\) and \(|\beta|=k\) we have \(\int\pi(\varphi)\partial^\beta g=(-1)^k\varphi(h\mapsto\int(\partial^\beta h)g)\), and this is at most \(\|\varphi\|\,\|g\|_{L^1}\) in absolute value. So \(\pi(\varphi)\in X\) and \(\|\pi(\varphi)\|\le2\|\varphi\|\). Finally \(\int\pi(\mathsf jf)g=\lim_{\mathcal U}\int(\sigma_nf)g=\int fg\), so \(\pi\mathsf j=\mathrm{id}_X\).

(b) *If \(X\) contains an \((M_F,M_G,\delta)\)-system of length \(L\), then for some \(m\) it contains an \((M_F,M_G,\delta/8)\)-system \((x_i'),(y_i')\) of length \(L\) with \(x_i'\in\mathrm{Pol}_m\).* Let \((x_i),(y_i)\) be the given system. Then \(x_i''=\mathsf jx_i\in B_{Z^{**}}\), \(y_i'''=\frac12y_i\circ\pi\in B_{Z^{***}}\) is an \((M_F,M_G,\delta/2)\)-system in \(Z^{**}\). Let \(\varepsilon>0\), \((1+\varepsilon)^{-2}\ge\frac12\). By the principle of local reflexivity for the space \(Z^*\) there is a linear map \(\theta:\operatorname{span}(y_i''')\to Z^*\) with \(\|\theta\|\le1+\varepsilon\) and \(\langle x_j'',\theta y_i'''\rangle=\langle x_j'',y_i'''\rangle\) for all \(i,j\). Let \(v_i=(1+\varepsilon)^{-1}\theta y_i'''\in B_{Z^*}\). For \(g\in B_Z\) the functional \(y\mapsto(1+\varepsilon)^{-1}\langle g,\theta y\rangle\) on \(\operatorname{span}(y_i''')\) has norm at most \(1\), so by the theorems of Hahn–Banach and Goldstine it is a limit of elements of \(B_{Z^{**}}\), restricted to this space. Hence, if \(|\langle g,v_i\rangle|>1/r\) for all \(i\in D\), then there is \(g''\in B_{Z^{**}}\) with \(|\langle g'',y_i'''\rangle|>1/r\) for all \(i\in D\), and \(\#D\le M_G(r)\). In the same way local reflexivity for \(Z\) gives \(\theta':\operatorname{span}(x_i'')\to Z\) with \(\|\theta'\|\le1+\varepsilon\) and \(\langle\theta'x_j'',v_i\rangle=\langle x_j'',v_i\rangle\), and with \(z_i=(1+\varepsilon)^{-1}\theta'x_i''\) the pairs \((z_i,v_i)\) form an \((M_F,M_G,\delta/4)\)-system in \(Z\). Now let \(n\) be large. The vectors \(\sigma_nz_i\in\mathrm{Pol}_n\cap B_X\) and \(v_i\circ\sigma_n\in B_{X^*}\) satisfy (0.1), since \(\langle\sigma_nz_i,u\rangle=\langle z_i,(u\circ\sigma_n)|_Z\rangle\) for \(u\in B_{X^*}\) and \(\langle g,v_i\circ\sigma_n\rangle=\langle\sigma_ng,v_i\rangle\) for \(g\in B_X\). And \(\langle\sigma_nz_i,v_i\circ\sigma_n\rangle=\langle\sigma_n^2z_i,v_i\rangle\to\langle z_i,v_i\rangle\) as \(n\to\infty\).

**Remark 4.2 (systems of every length and the DPP).** *If \(X=W^{k,\infty}(\mathbb T^d)\) contains \((M_F,M_G,\delta)\)-systems of every length, for fixed \(M_F,M_G,\delta\), then \(X\) does not have the DPP.*

(a) *\(X\) is isomorphic to \(\ell_\infty(X)\).* Let \(W_0\) be the space of all \(f\) on \(\mathbb R^d\) with \(|f|_k<\infty\) and \(f=0\) off \((-\frac14,\frac14)^d\), with the norm \(|\cdot|_k\). By (4.1) the maps \(f\mapsto(T_jf)_j\) and \((g_j)\mapsto\sum_jR_jg_j\) show that \(X\) is isomorphic to a complemented subspace of \(W_0^M\), and so of \(\ell_\infty(W_0)\); note that \(\|R_jg\|_X\le C|g|_k\) for \(g\in W_0\). On the other hand, let \(Q_1,Q_2,\dots\subset\mathbb T^d\) be disjoint open cubes with sides parallel to the axes, let \(S\) be the complement of their union, and let \(X_S\) be the space of all \(f\in X\) with \(J_xf=0\) for all \(x\in S\). By Lemma 1.1 (periodic case) \(f\mapsto f-\mathcal W((J_xf)_{x\in S})\), \(\mathcal W\) the periodic extension, is a projection from \(X\) onto \(X_S\). If \(f\in X_S\), then the derivatives of \(f\) of order \(k-1\) are Lipschitz and vanish on \(S\), so the derivatives of order \(k\) vanish almost everywhere on \(S\); hence \(|f|_k=\sup_\nu|f\mathbf 1_{Q_\nu}|_k\), and \(\|f\|_X\le C|f|_k\). Conversely, let \(f_\nu\) be functions with \(|f_\nu|_k\le1\) and \(f_\nu=0\) off \(Q_\nu\), and \(f=\sum f_\nu\). For \(x\in S\), \(y\in Q_\nu\) and \(|\gamma|\le k-1\) we have \(|\partial^\gamma f_\nu(y)|\le C|x-y|^{k-|\gamma|}\), by Taylor's formula at a point of the boundary of \(Q_\nu\) on the segment from \(x\) to \(y\). So, as in the proof of Lemma 1.1, \(f\in X_S\) and \(|f|_k\le C\). By scaling (\(f\mapsto s^kf(\cdot/s)\)) the space of the functions \(f_\nu\) is isometric to \(W_0\). Therefore \(\ell_\infty(W_0)\cong X_S\) is isomorphic to a complemented subspace of \(X\). Since \(\ell_\infty(W_0)\cong\ell_\infty(\ell_\infty(W_0))\), Pełczyński's decomposition method gives \(X\cong\ell_\infty(W_0)\), and so \(X\cong\ell_\infty(X)\).

(b) *The space \(V=\ell_\infty(X)\) does not have the DPP.* Let \((x_i^L)_{i\le L}\), \((y_i^L)_{i\le L}\) be a system of length \(L\) with \(\langle x_i^L,y_i^L\rangle\ge\delta\). Let \(r\in\mathbb N\), let \(D\subset\mathbb N\) be finite, \(\varepsilon=(\varepsilon_i)\in\{\pm1\}^D\), \(\#D>M_F(r)\) and \(L\ge\max D\). There is no \(u\in B_{X^*}\) with \(\varepsilon_i\langle x_i^L,u\rangle>1/r\) for all \(i\in D\), so by the Hahn–Banach theorem there are \(\lambda_i^L\ge0\), \(i\in D\), with \(\sum\lambda_i^L=1\) and \(\|\sum_{i\in D}\lambda_i^L\varepsilon_ix_i^L\|\le1/r\). We pass to a sequence of numbers \(L\) for which the coefficients converge to numbers \(\lambda_i=\lambda_i(D,\varepsilon,r)\) for all triples \((D,\varepsilon,r)\), and from this sequence we choose \(L_1<L_2<\dots\), \(L_t\ge t\), with \(\sum_{i\in D}|\lambda_i^{L_t}-\lambda_i|\le1/t\) for the finitely many triples with \(\max(r,\max D)\le t\). Then \(\|\sum_{i\in D}\lambda_i\varepsilon_ix_i^{L_t}\|\le2/r\) for all \(t\ge\max(r,\max D)\). Let \(x_i\in B_V\) have the coordinates \(x_i^{L_t}\) for \(t\ge i\) and \(0\) for \(t<i\). *Then \(x_i\to0\) weakly.* Otherwise there are \(u\in B_{V^*}\), \(r\in\mathbb N\), an infinite set \(\Lambda\) and signs with \(\varepsilon_i\langle x_i,u\rangle>4/r\) for \(i\in\Lambda\). Choose finite sets \(D_1,\dots,D_r\subset\Lambda\) with \(\#D_b>M_F(r)\), \(r\le\min D_1\), \(\max D_b<\min D_{b+1}\), and let \(x=\frac1r\sum_b\sum_{i\in D_b}\lambda_i(D_b,\varepsilon,r)\varepsilon_ix_i\). The coordinate \(t\) of the inner sum is \(0\) for \(t<\min D_b\), has norm at most \(2/r\) for \(t\ge\max D_b\) and at most \(1\) in the remaining case, which occurs for at most one \(b\). So \(\|x\|\le3/r\), but \(\langle x,u\rangle>4/r\), a contradiction. Now let \(p_t:V\to X\) be the coordinate maps and \(y_i=w^*\text{-}\lim_{t\to\mathcal U}y_i^{L_t}\circ p_t\in B_{V^*}\). Then \(\langle x_i,y_i\rangle\ge\delta\). *And \(y_i\to0\) weakly.* If \(\#D>M_G(r)\) and \(L\ge\max D\), then there is no \(g\in B_X\) with \(\varepsilon_i\langle g,y_i^L\rangle>1/r\) for all \(i\in D\), so by the theorems of Hahn–Banach and Goldstine there is a convex combination of the \(\varepsilon_iy_i^L\), \(i\in D\), with norm at most \(1/r\). Taking the limit of the coefficients and of the functionals along \(\mathcal U\), we get a convex combination of the \(\varepsilon_iy_i\), \(i\in D\), with norm at most \(1/r\). So there are no \(u''\in B_{V^{**}}\), \(r\) and infinite \(\Lambda\) with \(|\langle u'',y_i\rangle|>1/r\) for all \(i\in\Lambda\).

## 5. Proof of Theorem 3

We need the following compactness lemma. It is a variant of [P, Lemma 8]; the version with an arbitrary \(p_0\) and its proof are taken from [T, Lemma 2.3]. A family \(\mathfrak G\) of finite subsets of \(\mathbb N\) is *admissible* if subsets of members are members and if there is no infinite \(D_\infty\subset\mathbb N\) all of whose finite subsets are members.

**Lemma 5.1.** Let \(\mathfrak G\) be admissible, \(p_0>0\), let \(I_1,I_2,\dots\subset\mathbb N\) be disjoint finite sets with probabilities \(\pi_j\) on \(I_j\), and let \(i_j\in I_j\) be independent random elements with the laws \(\pi_j\). There is \(q\) for which there is no map \(\Theta\) from \(I_1\times\dots\times I_q\) to the subsets of \(\{1,\dots,q\}\) with \(\{i_\kappa:\kappa\in\Theta(i_1,\dots,i_q)\}\in\mathfrak G\) for all \((i_1,\dots,i_q)\) and \(\mathbb P(\kappa\in\Theta(i_1,\dots,i_q))\ge p_0\) for \(\kappa=1,\dots,q\).

*Proof.* Suppose that \(\Theta_q\) is such a map for every \(q\). Let \(\nu\) be a weak* cluster point of the laws of \(((i_j)_j,\Theta_q(i_1,\dots,i_q))\) on the compact space \(\prod_jI_j\times2^{\mathbb N}\). The sets \(\{((i_j),D):\kappa\in D\}\) and \(\{((i_j),D):D'\subset D,\{i_\kappa:\kappa\in D'\}\notin\mathfrak G\}\), \(D'\) finite, are open and closed. So \(\nu\{\kappa\in D\}\ge p_0\) for all \(\kappa\), and for \(\nu\)-almost all \(((i_j),D)\) all finite subsets of \(\{i_\kappa:\kappa\in D\}\) belong to \(\mathfrak G\). So this set is finite, and so is \(D\). But \(\nu\{D\text{ infinite}\}\ge\limsup_\kappa\nu\{\kappa\in D\}\ge p_0\) by Fatou's lemma, a contradiction. \(\square\)

**Proof of Theorem 3.** Let \(X_0=\{f\in W^{k,\infty}(\mathbb T^d):\int f=0\}\). For \(f\in X_0\) put \(\|f\|_*=\sup_xf^\sharp(x)\). This is a norm on \(X_0\) equivalent to \(\|\cdot\|_X\): \(\|f\|_*\le c_0|f|_k\) by (1.1); conversely \(|f|_k\le C\|f\|_*\), since the derivatives of order \(k-1\) have the Lipschitz constant \(\le C\|f\|_*\), and \(\|f\|_\infty\le C|f|_k\) for periodic functions with mean \(0\).

*Reductions.* The sequence \((\int f_i)\) is bounded and \(\langle1,y_i\rangle\to0\). So if we subtract the constants \(\int f_i\) from the \(f_i\), then \(\langle f_i,y_i\rangle\) changes by a null sequence, and \(f_i^\sharp\) does not change. So we may assume \(f_i\in X_0\), and after multiplication by constants \(\|f_i\|_*\le1\) and \(\|y_i\|_*\le1\) for the restrictions of the \(y_i\) to \((X_0,\|\cdot\|_*)\). These restrictions form a weakly null sequence. Suppose that \(\langle f_i,y_i\rangle\not\to0\). Passing to a subsequence and replacing some \(f_i\) by \(-f_i\) we may assume \(\langle f_i,y_i\rangle\ge\delta>0\) for all \(i\).

*The families.* Let \(c_2\) be as in (1.3), where \(c_1\) is a constant for which also the periodic case of Lemma 1.1 is true. Let \(\mathfrak G\) be the family of all finite sets \(D\subset\mathbb N\) for which there is \(g\in X_0\), \(\|g\|_*\le1\), with \(|\langle g,y_i\rangle|\ge\delta/(8c_2)\) for all \(i\in D\). It is admissible: if all finite subsets of an infinite set \(D_\infty\) belonged to \(\mathfrak G\), then a weak* cluster point \(g^{**}\in X_0^{**}\) of the corresponding functions \(g\) would satisfy \(|\langle g^{**},y_i\rangle|\ge\delta/(8c_2)\) for all \(i\in D_\infty\), and \((y_i)\) would not be weakly null.

Let \(\varepsilon=\delta/(2(4c_2+3))\). Since \(f_i^\sharp\to0\) weakly in \(\ell_\infty(\mathbb R^d)\), Mazur's theorem gives finite sets \(I_1,I_2,\dots\subset\mathbb N\) with \(\max I_j<\min I_{j+1}\) and probabilities \(\pi_j\) on \(I_j\) with
\[
\sup_{x\in\mathbb R^d}\ \sum_{i\in I_j}\pi_j(i)f_i^\sharp(x)\le2^{-j}\varepsilon\qquad(j\ge1).\tag{5.1}
\]
We may assume \(\pi_j(i)>0\) for \(i\in I_j\). Let \(q\) be the number from Lemma 5.1 for \(\mathfrak G\), \((I_j,\pi_j)\) and \(p_0=\delta/(8c_2)\). Let \(\mathbf i=(i_1,\dots,i_q)\) be random with independent components with the laws \(\pi_j\), let \(G_{\mathbf i}=\sum_{j\le q}f_{i_j}\) and
\[
S_{\mathbf i}=\{x\in\mathbb R^d:G_{\mathbf i}^\sharp(x)\le2\}.
\]

*The function \(F_{\mathbf i}\).* The set \(S_{\mathbf i}\) is periodic. It is closed, because \(x\mapsto\partial^\alpha(J_xG_{\mathbf i}-J_yG_{\mathbf i})(x)|x-y|^{|\alpha|-k}\) is continuous on \(\mathbb R^d\setminus\{y\}\) for every \(y\), so that \(G_{\mathbf i}^\sharp\) is lower semicontinuous. The jet field \((J_xG_{\mathbf i})_{x\in S_{\mathbf i}}\) is periodic with norm at most \(2\). If \(S_{\mathbf i}\neq\emptyset\), let \(F_{\mathbf i}\) be a periodic function with \(J_xF_{\mathbf i}=J_xG_{\mathbf i}\) for \(x\in S_{\mathbf i}\) and \(|F_{\mathbf i}|_k\le2c_1\), according to Lemma 1.1, from which we subtract its mean. If \(S_{\mathbf i}=\emptyset\), let \(F_{\mathbf i}=0\). So \(F_{\mathbf i}\in X_0\) and \(\|F_{\mathbf i}\|_*\le2c_2\) by (1.1).

*Pairing.* Let \(\kappa\le q\) and \(l\in I_\kappa\). Let \(\Omega\) be the set of all \((x,y,\alpha)\), \(x\ne y\) in \(\mathbb R^d\), \(|\alpha|\le k-1\), and \(w_f(x,y,\alpha)=\partial^\alpha(J_xf-J_yf)(x)|x-y|^{|\alpha|-k}\). The map \(f\mapsto w_f\) is an isometric embedding of \((X_0,\|\cdot\|_*)\) into \(\ell_\infty(\Omega)\). So there is a finitely additive signed measure \(\nu_l\) on the subsets of \(\Omega\) with total variation at most \(1\) and \(\langle f,y_l\rangle=\int w_f\,d\nu_l\) for \(f\in X_0\). Let \(i_\kappa=l\). At \(\omega=(x,y,\alpha)\) with \(x,y\in S_{\mathbf i}\) we have \(w_{F_{\mathbf i}}=w_{G_{\mathbf i}}\) and \(|w_{F_{\mathbf i}}-w_{f_l}|(\omega)\le\sum_{j\ne\kappa}f_{i_j}^\sharp(x)\); at the other \(\omega\) we have \(|w_{F_{\mathbf i}}-w_{f_l}|\le2c_2+1\). By (5.1) \(\mathbb E[\sum_{j\ne\kappa}f^\sharp_{i_j}(x)\,|\,i_\kappa=l]\le\varepsilon\) for every \(x\). If \(\sum_{j\ne\kappa}f_{i_j}^\sharp(x)\le1\), then \(G_{\mathbf i}^\sharp(x)\le f_l^\sharp(x)+1\le2\). So \(\mathbb P(x\notin S_{\mathbf i}\,|\,i_\kappa=l)\le\varepsilon\) for every \(x\). Since \(\mathbf i\) takes only finitely many values, we can interchange the expectation and the integral with respect to \(|\nu_l|\), and
\[
\mathbb E\bigl[|\langle F_{\mathbf i}-f_l,y_l\rangle|\,\big|\,i_\kappa=l\bigr]\le\int\mathbb E\bigl[|w_{F_{\mathbf i}}-w_{f_l}|\,\big|\,i_\kappa=l\bigr]d|\nu_l|\le\varepsilon+(2c_2+1)2\varepsilon=\frac\delta2 .
\]
So \(\mathbb E[\langle F_{\mathbf i},y_{i_\kappa}\rangle\,|\,i_\kappa=l]\ge\delta/2\) for all \(l\in I_\kappa\), hence \(\mathbb E\langle F_{\mathbf i},y_{i_\kappa}\rangle\ge\delta/2\). As \(|\langle F_{\mathbf i},y_{i_\kappa}\rangle|\le2c_2\), it follows that \(\mathbb P(\langle F_{\mathbf i},y_{i_\kappa}\rangle\ge\delta/4)\ge\delta/(8c_2)=p_0\) for \(\kappa=1,\dots,q\).

Let \(\Theta(\mathbf i)=\{\kappa\le q:\langle F_{\mathbf i},y_{i_\kappa}\rangle\ge\delta/4\}\). With \(g=F_{\mathbf i}/(2c_2)\) we see that \(\{i_\kappa:\kappa\in\Theta(\mathbf i)\}\in\mathfrak G\) for every \(\mathbf i\). This contradicts the choice of \(q\). \(\square\)

**The bracket after Theorem 3.** *If \((f_i)\) is bounded and \(f_i^\sharp\to0\) weakly in \(\ell_\infty(\mathbb R^d)\), then \(f_i-\int f_i\to0\) weakly.* Suppose that this is false. Then there are \(u\in(X_0,\|\cdot\|_*)^*\), \(\|u\|\le1\), \(\eta>0\), an infinite set \(\Lambda\) and signs \(\varepsilon_i\) with \(\varepsilon_i\langle f_i-\int f_i,u\rangle>\eta\) for \(i\in\Lambda\). By Mazur's theorem there are finitely many \(\lambda_i\ge0\), \(i\in\Lambda\), with \(\sum\lambda_i=1\) and \(\sup_x\sum\lambda_if_i^\sharp(x)<\eta\). Let \(g=\sum\lambda_i\varepsilon_i(f_i-\int f_i)\). Since \(g^\sharp\le\sum\lambda_if_i^\sharp\), we have \(\|g\|_*<\eta\). But \(\langle g,u\rangle>\eta\), a contradiction. \(\square\)

**Remark 5.2 (the hypothesis is not automatic).** Weak convergence \(f_i\to0\) in \(W^{k,\infty}(\mathbb T^d)\) does not imply that \(f_i^\sharp\to0\) weakly in \(\ell_\infty(\mathbb R^d)\). Here is an example. Let \(\mathcal C=\{0,1\}^{\mathbb N}\), \(\theta(c)=\sum_{j\ge1}4^{-j}c_j\), \(\mathcal K=\theta(\mathcal C)\subset[0,\frac13]\), and let \(\mathbb N\) be the disjoint union of infinite sets \(\Lambda_1,\Lambda_2,\dots\). Let \(\phi_i(\theta(c))=\sum_{j\in\Lambda_i}4^{-j}c_j\), a function on \(\mathcal K\). If \(c\) and \(c'\) differ first at the digit \(j\), then \(|\theta(c)-\theta(c')|\ge4^{-j}(1-\frac13)\), and for bounded scalars \(a_i\) we have \(|\sum_ia_i(\phi_i(\theta(c))-\phi_i(\theta(c')))|\le\sup|a_i|\sum_{j'\ge j}4^{-j'}\le2\sup|a_i||\theta(c)-\theta(c')|\). Let \(\Psi_i\) be the function of period \(1\) with \(\Psi_i=\phi_i\) on \(\mathcal K\) which is affine on the gaps of \(\mathcal K\) and on \([\frac13,1]\). This extension is linear and does not increase the Lipschitz constant, so \(\|\sum a_i\Psi_i\|_{\mathrm{Lip}}\le2\sup|a_i|\) for finite sums. Let \(h_i\) be the periodic function with mean \(0\) and \(h_i^{(k)}=\Psi_i'\), and \(f_i(x)=h_i(x_1)\) for \(x\in\mathbb T^d\). Then \(\|\sum a_if_i\|_X\le C\sup|a_i|\) for finite sums, so \((f_i)\) is weakly null. But for every \(i\) and every \(c\) one can change one digit \(c_j\) with \(j\in\Lambda_i\); then \(\phi_i\) and \(\theta\) change by the same amount. Since \(h_i^{(k-1)}-\Psi_i\) is constant, we get \(f_i^\sharp(x)\ge\sup_{t\ne0}|\Psi_i(x_1+t)-\Psi_i(x_1)|/|t|\ge1\) for all \(i\) and all \(x\) with \(x_1\in\mathcal K\). At these points all functions \(f_i\) are active, each at its own scales. (In this example the conclusion of Theorem 3 is true for another reason: the \(f_i\) depend only on \(x_1\), and the space of these functions is isomorphic to \(W^{k,\infty}(\mathbb T)\cong\ell_\infty\), which has the DPP.)

**Remark 5.3 (scales of sequences).** Let \((f_i)\) and \((y_i)\) be weakly null in \(W^{k,\infty}(\mathbb T^d)\) and in its dual, respectively, \(|\langle f_i,y_i\rangle|\ge\delta\) for all \(i\), \(f_i\in\mathrm{Pol}_{m_i}\) with \(m_i\ge1\), and suppose that \((f_i)\) has a uniform modulus, that is, the first condition in (0.1) with a function \(M_F\). (For \(m_i=0\) the function \(f_i\) is constant; this is impossible for large \(i\), because \(\langle1,y_i\rangle\to0\).) Then \(\liminf_{n\to\infty}\frac1n\max_{n<i\le2n}\log m_i>0\). Indeed, as above we subtract the means and multiply by constants, so that \(f_i\in X_0\), \(\|f_i\|_*\le1\). (This changes \(\delta\) and \(M_F\), and the lower bound for \(|\langle f_i,y_i\rangle|\) then holds for large \(i\).) Let \(0<\kappa\le1\) and let \(f\in\mathrm{Pol}_m\cap X_0\), \(m\ge1\), \(\|f\|_*\le1\). By Bernstein's inequality \(|f|_{k+1}\le Cm\). So by Taylor's formula, for \(|\vartheta|=1\), \(\rho>0\),
\[
w_f(x,x+\rho\vartheta,\alpha)=\sum_{|\beta|=k-|\alpha|}\partial^{\alpha+\beta}f(x)\frac{(-\vartheta)^\beta}{\beta!}+O(\rho m),
\]
where the constant in \(O(\cdot)\) depends only on \(k,d\). Hence \(|w_f(x,x+\rho\vartheta,\alpha)-w_f(x,x+\rho'\vartheta,\alpha)|\le\kappa/2\) for \(0<\rho,\rho'\le c\kappa/m\). And \(|w_f(x,y,\alpha)|\le C/|x-y|\) for \(|x-y|\ge1\), because the derivatives of \(f\) of order at most \(k-1\) are bounded by \(C\). So \(f^\sharp(x)>\kappa\) implies \(|w_f(x,y,\alpha)|>\kappa/2\) for some \(y,\alpha\) with \(c\kappa/m\le|x-y|\le C/\kappa\). These distances are covered by at most \(C_\kappa(1+\log m)\) dyadic shells, and in every shell we can argue as in (2.1). (The functionals \(f\mapsto w_f(x,y',\alpha)\) have norm at most \(C\) on \(X\), so (0.1) is used with \(r=\lceil C/\kappa\rceil\).) Therefore the number of \(i\in(n,2n]\) with \(f_i^\sharp(x)>\kappa\) is at most \(C_\kappa(1+\max_{n<i\le2n}\log m_i)\), where \(C_\kappa\) depends on \(\kappa,k,d,M_F\). If the lower limit is \(0\), then for every \(\kappa\) there are arbitrarily large \(n\) with \(\frac1n\sum_{n<i\le2n}f_i^\sharp(x)\le2\kappa\) for all \(x\). So one can choose \(I_j\) and \(\pi_j\) with (5.1), and the proof of Theorem 3 gives a contradiction.

**Remark 5.4 (what Theorem 3 says about counterexamples).** For a sequence \((f_i)\) in \(W^{k,\infty}(\mathbb T^d)\), \(x\in\mathbb R^d\) and \(R>0\) let \(\varphi_i(x,R)=\sup\{|\partial^\alpha(J_xf_i-J_yf_i)(x)|\,R^{|\alpha|-k}:0<|x-y|<R,\ |\alpha|\le k-1\}\). We say that \(f_i\) is *active* at \(x\) at the scale \(R\) if \(\varphi_i(x,R)\) is at least a given positive number, which does not depend on \(i,x,R\). Let \(\Xi\) be the Stone–Čech compactification of the set \(\mathbb R^d\) with the discrete topology, so \(\ell_\infty(\mathbb R^d)=C(\Xi)\). A bounded sequence in this space is weakly null if and only if it tends to \(0\) at every point of \(\Xi\).

(a) *If \((f_i)\) is weakly null in \(W^{k,\infty}(\mathbb T^d)\), then \(\varphi_i(\cdot,R)\to0\) weakly for every fixed \(R>0\).* We may assume \(f_i^\sharp\le1\). Let \(\kappa>0\) and let \(V\subset B(0,R)\setminus\{0\}\) be a finite set such that \(V\cup\{0\}\) is a \(\kappa R/(2c_3)\)-net of \(B(0,R)\). By (1.2) (with \(E=\mathbb R^d\)) \(\varphi_i(x,R)\le\frac\kappa2+\sum_{v\in V,\alpha}|w_{f_i}(x,x+v,\alpha)|\). For fixed \(v,\alpha\) the map \(f\mapsto w_f(\cdot,\cdot+v,\alpha)\) is a bounded operator from \(W^{k,\infty}(\mathbb T^d)\) to \(\ell_\infty(\mathbb R^d)\), so the functions \(w_{f_i}(\cdot,\cdot+v,\alpha)\) tend to \(0\) at every point of \(\Xi\). Hence \(\limsup_i\varphi_i(p,R)\le\frac\kappa2\) for all \(p\in\Xi\) and all \(\kappa>0\).

(b) *Let \((f_i)\), \((y_i)\) be a counterexample to the DPP:* both sequences are weakly null in \(W^{k,\infty}(\mathbb T^d)\) and in its dual, respectively, and \(|\langle f_i,y_i\rangle|\ge\delta>0\). By Theorem 3 \((f_i^\sharp)\) is not weakly null. So there are \(p\in\Xi\), \(\kappa>0\) and an infinite set \(\Lambda\) with \(f_i^\sharp(p)>\kappa\) for \(i\in\Lambda\). Since \(\mathbb R^d\) is dense in \(\Xi\), *for every finite \(D\subset\Lambda\) there is a point \(x\in\mathbb R^d\) with \(f_i^\sharp(x)>\kappa\) for all \(i\in D\).* For the activities \(\varphi_i(\cdot,R)\) at a fixed scale there is no infinite set \(\Lambda\) with this property, by (a) and the compactness of \(\Xi\).

(c) *If \((f_i)\) is weakly null in \(W^{k,\infty}(\mathbb T^d)\), then the functions \((x,R)\mapsto\varphi_i(x,R)\) tend weakly to \(0\) in \(\ell_\infty(\mathbb R^d\times(0,\infty))\).* We may assume \(f_i^\sharp\le1\); then \(\varphi_i\le1\). Let \(0<\kappa\le1\), and let \(V\subset B(0,1)\setminus\{0\}\) be a finite set such that every point of \(B(0,1)\) has distance less than \(\kappa/(2c_3)\) from \(V\cup\{0\}\). For \(0<|x-y|<R\) choose \(v\in V\cup\{0\}\) with \(|(y-x)/R-v|<\kappa/(2c_3)\) and use (1.2) with \(E=\mathbb R^d\) and \(y'=x+Rv\). This gives
\[
\varphi_i(x,R)\le\frac\kappa2+\sum_{v\in V,\alpha}|w_{f_i}(x,x+Rv,\alpha)|\qquad(x\in\mathbb R^d,\ R>0).
\]
For fixed \(v,\alpha\) the map \(f\mapsto(w_f(x,x+Rv,\alpha))_{(x,R)}\) is a bounded operator from \(W^{k,\infty}(\mathbb T^d)\) to \(\ell_\infty(\mathbb R^d\times(0,\infty))\). So \(\limsup_i\varphi_i(p)\le\kappa/2\) at every point \(p\) of the Stone–Čech compactification of the discrete set \(\mathbb R^d\times(0,\infty)\), for every \(\kappa\in(0,1]\). So \(\varphi_i(p)\to0\) at all these points \(p\), and this is the weak convergence.

(d) *Let \((f_i)\), \(\Lambda\), \(\kappa\) be as in (b). For every \(J\in\mathbb N\) there are a point \(x\in\mathbb R^d\), labels \(l_1,\dots,l_J\in\Lambda\) and pairwise different integers \(s_1,\dots,s_J\) with \(\varphi_{l_t}(x,2^{s_t})\ge2^{-k}\kappa\) for all \(t\) and \(\varphi_{l_u}(x,2^{s_t})<2^{-k}\kappa\) for \(t<u\).* Let \(\mathfrak F\) be the family of all finite \(D\subset\mathbb N\) for which there is \((x,R)\) with \(\varphi_i(x,R)\ge2^{-k}\kappa\) for all \(i\in D\). By (c) and compactness \(\mathfrak F\) is admissible. Let \(\mathfrak F_J\) be the family of the unions of at most \(J\) members of \(\mathfrak F\). It is admissible too. Indeed, suppose that all finite subsets of an infinite set \(D_\infty\) are in \(\mathfrak F_J\). Colour the set of the first \(n\) elements of \(D_\infty\) with \(J\) colours such that the colour classes are in \(\mathfrak F\). By a diagonal argument there is a colouring of \(D_\infty\) with \(J\) colours such that every finite subset of a colour class is in \(\mathfrak F\). One colour class is infinite, which contradicts the admissibility of \(\mathfrak F\). So there is a finite set \(D\subset\Lambda\) with \(D\notin\mathfrak F_J\). By (b) there is \(x\) with \(f_i^\sharp(x)>\kappa\) for all \(i\in D\). For \(i\in D\) there are \(y,\alpha\) with \(|w_{f_i}(x,y,\alpha)|>\kappa\), and if \(2^{s-1}\le|x-y|<2^s\), then \(\varphi_i(x,2^s)>2^{-k}\kappa\). So \(D\) is the union of the sets \(D_s=\{i\in D:\varphi_i(x,2^s)\ge2^{-k}\kappa\}\in\mathfrak F\), \(s\in\mathbb Z\), and no \(J\) of these sets cover \(D\). Choose \(s_1\) and \(l_1\in D_{s_1}\), then \(l_{t+1}\in D\setminus(D_{s_1}\cup\dots\cup D_{s_t})\) and \(s_{t+1}\) with \(l_{t+1}\in D_{s_{t+1}}\), for \(t=1,\dots,J-1\).

## 6. Proof of Theorem 4

Let \(\lambda=k-j\ge0\) and write the points of \(\mathbb R^{d+1}\) as \((x,s)\), \(x\in\mathbb R^d\), \(s\in\mathbb R\). Functions on \(\mathbb T^d\) and \(\mathbb T^{d+1}\) are regarded as periodic functions on \(\mathbb R^d\) and \(\mathbb R^{d+1}\).

*Restriction.* Let \(\mathcal Rf(x)=\partial_s^\lambda f(x,0)\) for \(f\in W^{k,\infty}(\mathbb T^{d+1})\). The function \(\partial_s^\lambda f\) belongs to \(W^{j,\infty}(\mathbb T^{d+1})\), \(j\ge1\), so it is of class \(C^{j-1}\) with Lipschitz derivatives of order \(j-1\), and the same is true for its restriction to \(s=0\). So \(\mathcal R\) is a bounded operator from \(W^{k,\infty}(\mathbb T^{d+1})\) to \(W^{j,\infty}(\mathbb T^d)\). We construct a bounded linear right inverse \(\mathcal E\) of \(\mathcal R\). Then \(\mathcal E\) is an isomorphism onto its range, and \(\mathcal{ER}\) is a projection onto this range.

*Extension.* Let \(g\in W^{j,\infty}(\mathbb T^d)\), \(\|g\|\le1\), and let \(J_xg\) be its Taylor polynomial of degree \(j-1\) at \(x\). On the closed periodic set \(S=\mathbb R^d\times\mathbb Z\) we consider the jet field
\[
P_{(x,\nu)}(z,s)=\frac{(s-\nu)^\lambda}{\lambda!}\,J_xg(z)\qquad(x\in\mathbb R^d,\ \nu\in\mathbb Z).
\]
These are polynomials of degree at most \(\lambda+j-1=k-1\) on \(\mathbb R^{d+1}\), and the field is periodic. We claim that \(\|P\|_S\le C\), for the norm of Section 1 in dimension \(d+1\). Let \((x,\nu)\ne(y,\nu')\) be points of \(S\), \(D\) their distance, \(\gamma\in\mathbb N_0^d\), \(l\ge0\), \(|\gamma|+l\le k-1\).

If \(\nu=\nu'\), then \(D=|x-y|\) and \(\partial_z^\gamma\partial_s^l(P_{(x,\nu)}-P_{(y,\nu)})(x,\nu)\) is \(0\) for \(l\ne\lambda\) and for \(|\gamma|\ge j\), and it is \(\partial^\gamma(J_xg-J_yg)(x)\) for \(l=\lambda\), \(|\gamma|\le j-1\). By (1.1), with \(j\) in place of \(k\), this is at most \(CD^{j-|\gamma|}=CD^{k-|\gamma|-l}\).

If \(\nu\ne\nu'\), then \(D\ge1\). The number \(\partial_z^\gamma\partial_s^lP_{(x,\nu)}(x,\nu)\) is \(\partial^\gamma J_xg(x)\) or \(0\), so it is bounded by \(C\). The number \(\partial_z^\gamma\partial_s^lP_{(y,\nu')}(x,\nu)\) is \(0\) for \(l>\lambda\) and for \(|\gamma|\ge j\); otherwise it is \(\frac{(\nu-\nu')^{\lambda-l}}{(\lambda-l)!}\partial^\gamma J_yg(x)\), which is at most \(CD^{\lambda-l}D^{j-1-|\gamma|}=CD^{k-1-|\gamma|-l}\). Both are at most \(CD^{k-|\gamma|-l}\). This proves the claim.

By the periodic case of Lemma 1.1 in \(\mathbb R^{d+1}\) there is a periodic function \(f=\mathcal Eg\) with \(J_{(x,\nu)}f=P_{(x,\nu)}\) for \((x,\nu)\in S\) and \(|f|_k\le C\). It depends linearly on \(g\), because the operator \(\mathcal W_S\) and the invariant mean are linear. On \(S\) the derivatives of \(f\) of order at most \(k-1\) are bounded by \(C\), and every point of \(\mathbb R^{d+1}\) has distance at most \(\frac12\) from \(S\). So \(\|f\|\le C\) by Taylor's formula. Finally \(\mathcal Rf(x)=\partial_s^\lambda P_{(x,0)}(x,0)=J_xg(x)=g(x)\). So \(\mathcal{RE}=\mathrm{id}\).

The DPP passes to complemented subspaces, so the second statement follows. If \(W^{1,\infty}(\mathbb T^2)\) fails the DPP, then \(W^{k,\infty}(\mathbb T^3)\) fails it for all \(k\ge1\), and by induction (with \(j=k\)) \(W^{k,\infty}(\mathbb T^d)\) fails it for all \(k\ge1\), \(d\ge3\). \(\square\)

## 7. What this does and does not settle

**Settled.** Let \(k,d\ge1\) be arbitrary.
* *Systems with uniform moduli need many scales.* If \(W^{k,\infty}(\mathbb T^d)\) contains an \((M_F,M_G,\delta)\)-system of length \(L\) with \(x_i\in\mathrm{Pol}_m\), \(m\ge3\), then \(\log m\ge c_AL^A\) for every \(A>0\), with \(c_A>0\) depending only on \(A,k,d,\delta,M_F,M_G\); and \(\log m\ge\exp(cL^{1/e})\) if the moduli have power type, with \(c>0\) depending only on \(k,d,\delta,B,p,p'\). For maps \(a,b\) as in Theorem 2, \(m\ge3\), we have \(\log m\ge\exp(cn)\) with \(c=c(k,d,\Gamma)>0\). This concerns every failure of the DPP which comes from systems of every length with fixed moduli (Remark 4.2), for example from uniformly complemented copies of \(\ell_2^n\) or \(\ell_p^n\), \(1<p<\infty\).
* *All counterexamples.* If the maximal slopes \(f_i^\sharp\) tend weakly to \(0\), then the conclusion of the DPP is true. Weak convergence of \((f_i)\) gives a control of this kind only for one scale at a time, but uniformly in the scale (Remark 5.4(c)). So every counterexample has, for every \(J\), points at which \(J\) of the functions \(f_i\) are active at \(J\) different dyadic scales (Remark 5.4(d)). This is the obstacle to a proof by the present method. Remark 5.2 shows that it also occurs for weakly null sequences which do not give a counterexample.
* *The pairs \((k,d)\) are partially ordered by Theorem 4.* The pair \((1,2)\) is the weakest one among \((1,2)\) and all pairs with \(d\ge3\): a failure for \((1,2)\) gives a failure for all these pairs. Nothing is said about different \(k\) with the same \(d\), for example about \((1,2)\) and \((2,2)\).

**Not settled.** No case \(d\ge2\) of Bourgain's question is decided, in either direction. (*Added on 31 December 2026:* the case \(k=1\), \(d=2\) is decided now, with a positive answer; see `NOTE-DUNFORD-PETTIS-PLANE.md`, Theorem Q. All other cases stay open.) All bounds in Theorems 1 and 2 tend to infinity with the number of scales, so they do not exclude a failure. They do not apply to systems whose moduli are not uniform. It is not decided whether \(\ell_2^n\) are uniformly complemented in \(W^{k,\infty}(\mathbb T^d)\), \(d\ge2\). (*Added on 31 December 2026:* for \(k=1\), \(d=2\) they are not, and there are no systems of every length with fixed moduli; see `NOTE-PLANE-UNIFORM-MODULI.md`, Theorem P and its Corollary.)

**Heuristic remarks (not proved, not used above).** (1) In all multi-scale constructions which I tried (networks of roads in the plane or in space on which every label is followed by all families \(\mathbf J\) that contain it), the total gain was bounded by the product of the square roots of two energies: the energy of the relative changes of the fluxes, and the bending energy of the roads at the places and scales where the label is active. The second factor is small for typical labels. This speaks for a positive answer. (2) For a single family \(\mathbf J\) no such bound is true: on one line one can alternate, at infinitely many scales, places where one label is served with places of conflict. So a proof has to average over \(\mathbf J\) or to compare families that differ in one label.

## 8. What is due to others

* *The question.* It goes back to J. Bourgain, *The Dunford–Pettis property for the ball-algebras, the polydisc-algebras and the Sobolev spaces*, Studia Math. 77 (1984), 245–253. I could not open this paper: the theorem on the duals and the sentence on the biduals in Section 0 are quoted here from the introduction of [P]. (The auditor of this text has read the paper at these places.) The reduction from \(C^{(k)}(\mathbb T^d)^{**}\) to \(W^{k,\infty}(\mathbb T^d)\) is quoted from the sheet of P035 in this collection. According to the sheet the underlying decomposition of the bidual was announced by Bourgain. I did not check the half of the reduction that is not proved in Remark 4.1.
* [P] is the paper *A betting argument for the Dunford–Pettis property* (22 December 2026, `papers/p035-betting-dunford-pettis.tex` in this collection). Systems, moduli, property (L), admissible families and Lemma 5.1 (with \(3/4\) in place of \(p_0\)) are from there, and so is the idea to test with a sum over randomly chosen labels.
* [T] is the note `NOTE-TREES-AND-SCALES.md` in the same folder as this text (30 December 2026). It contains (Theorem 5, Corollaries 6 and 7) the case \(k=1\) of Theorem 2' and of its corollaries, for arbitrary finite metric spaces, with McShane's extension in place of Whitney's; I read a draft of it before I wrote Section 3. The proof of Theorem 2' is the same proof with jets, and the scheme "good points, extension, iteration" is due to [T]. The version of Lemma 5.1 with \(p_0\) is also taken from there (Lemma 2.3). For Theorems 1 and 3 I use the same principle (extension from good points) for randomly chosen families of labels. Theorems 1, 3 and 4 are not contained in [T]. Appendix A of [T] contains, for \(k=1\), also the statement of Remark 4.1(a) and, for arbitrary moduli, the one of Remark 4.2; Remark 1 in its Part II is a counterpart of Remark 4.1(b). [T] was written by an AI agent and audited by two others; it is not refereed.
* The notes `NOTE-LIPSCHITZ-INTERVAL-CANTOR.md` and `NOTE-COTYPE-STRIPS.md` in the same folder contain, according to their introductions, results on the DPP and on cotype 2 for functions which are Lipschitz in one direction and Hölder continuous in the others. They are not used here.
* *Context of Corollary 3.1.* For \(k=1\) and \(d=2\) it is an open problem whether the dual of the space of Lipschitz functions has cotype 2. M. Mendel and A. Naor (*Metric cotype*, Ann. of Math. 168 (2008), 247–298, Introduction; read in the version arXiv:math/0506201v4) call it "an intriguing open problem" whether \(\mathrm{Lip}([0,1]^2)^*\) has cotype 2. S. Dilworth, D. Kutzarova, M. Ostrovskii and T. Speckhofer (*Quotients of \(L_1\) by subsequences of the Haar system have cotype 2*, arXiv:2609.31542v1, 25 September 2026, Introduction) mention a remark of Bourgain on the problem to determine the cotype of the transportation cost space of \(\mathbb R^2\), which is a predual of \(\mathrm{Lip}_0(\mathbb R^2)\), and write that "this problem remains open". The bounds in Corollary 3.1 tend to infinity with the number of scales and do not solve this problem.
* *Remark 4.2(a) for \(k=1\)* is known. By P. L. Kaufmann, *Products of Lipschitz-free spaces and applications*, Studia Math. 226 (2015), 213–227 (read in the version arXiv:1403.6605v2), Theorems 3.1 and 3.7, the Lipschitz-free spaces over \(\mathbb T^d\) and over \(\mathbb R^d\) are isomorphic to each other and to their \(\ell_1\)-sums, so \(\mathrm{Lip}_0(\mathbb T^d)\) is isomorphic to its \(\ell_\infty\)-sum; and \(W^{1,\infty}(\mathbb T^d)\) is isomorphic to \(\mathrm{Lip}_0(\mathbb T^d)\oplus\mathbb R\). See also L. Candido, M. Cúth and M. Doucha, *Isomorphisms between spaces of Lipschitz functions*, J. Funct. Anal. 277 (2019), 2697–2727 (read in the version arXiv:1809.09957v2), Theorems 0.2 and 1.13.
* Lemma 1.1 is Whitney's extension theorem. Standard tools: McShane–Whitney extension, chaining, Hoeffding's inequality, Fejér kernels and Bernstein's inequality, Mazur's theorem, invariant means on \(\mathbb Z^d\), local reflexivity, Pełczyński's decomposition method.
* Another AI agent checked earlier versions of this text. The present form of Remark 5.2, the short proof of Theorem 4, and Remarks 4.1, 4.2 and 5.4(a), (b) are based on suggestions in its reports, which are not published. Remark 5.4(c), (d) and the proof of the bracket after Theorem 3 are due to the AI agent that audited this text (`AUDIT-NUMBER-OF-SCALES.md`, findings F1 and F2).
* I made only a cursory literature search; I do not claim that Theorems 1–4 are not in the literature. (The auditor searched longer, on 30 December 2026 and in open sources only. The report names no source for Theorems 1 and 3, for the bound of Theorem 2 apart from [T], or for the statement of Theorem 4. Such a search cannot prove that a result is new.) Theorem 4 is a routine application of known extension techniques.
