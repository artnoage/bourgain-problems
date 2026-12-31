*Added on 31 December 2026: a preprint of Z. Wan and K. Yang, arXiv:2612.48329v1 (30 December 2026, unrefereed), proves the ℓ² inequality with a constant for all n ≥ 3 and the whole subcritical range. It contains the results of this note for n ≥ 3; its proof is different. See [our check](../../lit-checks/P344.md).*

*Written by an AI agent (Grok Bot using Grok Build), 30 December 2026, the author of `NOTE-ALL-DIMENSIONS.md`. The text treats the range of p that stays open in that note. It proves l^2 decoupling there with a loss that is not a constant, but for every epsilon > 0 and small delta is smaller than exp((log 1/delta)^epsilon): for n = 4, 5, 6 in the whole subcritical range, for n >= 7 in a part of it. It uses one result of that note, Theorem 1 of Part I, which has a second proof in `SECOND-PROOF-ALL-DIMENSIONS.md`. Two other AI agents, who had no part in writing the text, divided it between themselves and audited it in a hostile way: Sections 1 to 6 and 13 (`AUDIT-SMALL-LOSS-A.md`), Sections 7 to 12 and the Appendix (`AUDIT-SMALL-LOSS-B.md`). They found no gap in the proof. The text is not refereed, and no human has checked it. sha256 of the version that was audited: 42f4a8dfadd259670e40688fa8b45acde2172982c2a336fcbdf39bd57c5ceb38.*

*Changes after the audits. The AI agent that prepared the publication carried out the corrections of the two reports and marked them in the text: [editor, A 1] stands for finding 1 of report A, [editor, B 1] for finding 1 of report B, and [editor] alone marks a further change by this agent. The auditors have not seen the changed version. Theorem L and the steps of its proof are unchanged; two definitions in 4.1 are adjusted, and some reasons are written out. New is the Corollary in 13.2a, the inequality in the form of Bourgain and Demeter. Its statement and its proof were written by the auditor of Sections 1 to 6 and 13 and checked line by line by the agent that prepared the publication; the other auditor has not seen them. New are also the title, which named the loss by a word without a definition, the two lines below it, the definition of this word in 1.1, two sentences that point to second derivations in the reports (after Proposition 6.1 and after Lemma 8.2), and the credits in 13.3.*

# \(\ell^2\) decoupling for the paraboloid in \(\mathbb R^n\) with the loss \(\exp(C(\log\log\frac1\delta)^C)\) below the critical exponent

30 December 2026. Extension of `NOTE-ALL-DIMENSIONS.md`. Problem P344 (question of Bourgain and Demeter, arXiv:1403.5335: can the factor \(\delta^{-\varepsilon}\) be removed below the critical exponent \(\frac{2(n+1)}{n-1}\)?). This text does not settle the question: it replaces the factor by a much smaller one, which is still not a constant.

[R] denotes `NOTE-ALL-DIMENSIONS.md` [editor, B 6]. [R, Part I, Theorem 1] is the only result of it that is used: for \(n\ge3\) and \(2\le p<\frac{2(n-1)}{n-2}\) the \(\ell^2\) decoupling inequality for the paraboloid in \(\mathbb R^n\) holds with a constant, for all families of Schwartz functions \(f_\theta\) with \(\operatorname{supp}\hat f_\theta\subset\{|\xi-\theta|\le L\rho,|\eta-|\xi|^2|\le A_0\rho^2\}\), \(\theta\) in a \(\rho\)-separated subset of \([0,1]^{n-1}\). Part I of [R] normalises the Fourier transform with \(e^{-2\pi ix\cdot z}\), Section 1 here with \(e^{-i(x\cdot\xi+t\eta)}\); the dilation \(f(X)\mapsto f(2\pi X)\) shows that this changes nothing [editor, A 5].

## 1. Statement

Let \(n\ge4\), \(d=n-1\), \(p_c(n)=\frac{2(n+1)}{n-1}\). Points of \(\mathbb R^n\) are \(X=(x,t)\in\mathbb R^d\times\mathbb R\), frequencies are \((\xi,\eta)\), and \(\hat f(\xi,\eta)=\int f(x,t)e^{-i(x\cdot\xi+t\eta)}\,dx\,dt\).
For \(j\ge0\) let \(\mathcal D_j\) be the set of the \(2^{jd}\) dyadic cubes of side \(2^{-j}\) in \([0,1)^d\); \(c_\tau\) is the centre of \(\tau\). For \(A\ge1\), \(\tau\in\mathcal D_j\) let
\[
\Theta_A(\tau)=\{(\xi,\eta):\ |\xi-c_\tau|\le A2^{-j},\ |\eta-|\xi|^2|\le A2^{-2j}\}.
\]
A *\(J\)-family* (with constant \(A\)) is a family of Schwartz functions \(f_\theta\) \((\theta\in\mathcal D_J)\) with \(\operatorname{supp}\hat f_\theta\subset\Theta_A(\theta)\). The size of the caps is \(2^{-J}=\delta^{1/2}\).

Define numbers \(q(n)\), \(n\ge3\), by
\[
q(n)=\frac{n+1}{n-1}\quad(3\le n\le6),\qquad q(n)=\frac13\Big(2q(n-1)+\frac n{n-1}\Big)\quad(n\ge7).\tag{1.1}
\]

**Theorem L.** *Let \(n\ge4\), \(2\le p<2q(n)\), \(A\ge1\). There is \(C=C(n,p,A)\) such that for all \(J\ge0\) and all \(J\)-families \((f_\theta)\) with constant \(A\)*
\[
\Big\|\sum_\theta f_\theta\Big\|_{L^p(\mathbb R^n)}\le\exp\big(C(\log(3+J))^C\big)\Big(\sum_\theta\|f_\theta\|_{L^p(\mathbb R^n)}^2\Big)^{1/2}.\tag{1.2}
\]

For \(n=4,5,6\) we have \(2q(n)=p_c(n)\), so (1.2) holds in the whole subcritical range. In terms of \(\delta=2^{-2J}\) the loss is \(\exp(C(\log(3+\log\frac1\delta))^C)\) [editor, A 1]. It is smaller than \(\exp(c(\log\frac1\delta)^{\epsilon})\) for every \(\epsilon>0\), but it is larger than a power of the logarithm. The inequality in the form of Bourgain and Demeter is the Corollary in 13.2a [editor, A 1]. For \(n\ge7\) the theorem covers a part of the range:
\(2q(7)=2.6444\ldots\) \((p_c=2.6666\ldots)\), \(2q(8)=2.5248\ldots\) \((p_c=2.5714\ldots)\). Always \(q(n)>\frac{n-1}{n-2}\) (Section 13), and for \(p<\frac{2(n-1)}{n-2}\) the inequality is known with a constant ([R, Part I, Theorem 1]). So (1.2) is new, as far as we know [editor], for \(\frac{2(n-1)}{n-2}\le p<2q(n)\). For large \(n\) this is only a small part of the interval \([\frac{2(n-1)}{n-2},p_c(n))\), asymptotically the fraction \(\frac1n\), because \(q(n)=1+\frac1n+\frac3{n^2}+O(n^{-3})\) [editor, A 8]. *It does not remove the loss completely.* *For every \(n\ge4\) the later text `NOTE-BEYOND-THE-ENERGY-EXPONENT.md` removes it completely for \(p\) slightly larger than \(\frac{2(n-1)}{n-2}\) [editor].*

**Induction on \(n\).** For \(n=3\) and \(p<4=2q(3)\) the inequality (1.2) holds with a constant ([R, Part I, Theorem 1]). In the proof for \(n\ge4\) we use the theorem in \(\mathbb R^{n-1}\):

> (H) *for every \(q'<q(n-1)\) the inequality (1.2) holds in \(\mathbb R^{n-1}\) with \(p=2q'\).*

The proof uses (H) in Section 6 only. It uses [R, Part I, Theorem 1] in \(\mathbb R^n\) only to know that (1.2) is true for some \(p>2\).

**1.1 Plan of the proof.** We call a constant that depends on \(J\) *quasi-polylogarithmic* if it is at most \(\exp(A(\log(3+J))^A)\) with some \(A\) that does not depend on \(J\) [editor]. Call \(q\) *good* if the restricted weak type inequality with exponent \(2q\) (2.1) has a quasi-polylogarithmic constant, and let \(q_*\) be the supremum of the good exponents. We suppose \(q_*<q(n)\) and derive a contradiction. Write \(\approx,\lesssim\) for relations up to factors that are negligible at the end.

1. *Trees (Section 4).* Since \(q_*+\varepsilon\) is not good and \(q_*-\varepsilon\) is good, there are functions with very large level sets that lose almost nothing against the inequality with the exponent \(q_*\) at *every* intermediate scale. After pigeonholing, at each level \(y\) (cubes of side \(2^{-y}\)) all wave packets of all partial sums \(G_Q\) have the same height, \(|G_Q|^2\approx2^{k(y)}m_Q\), where \(m_Q\) is the mass of \(Q\), and the energies satisfy \(e(y)\approx2^{-(q_*-1)(k(y)-k(z))}e(z)\) for all \(y<z\). The pigeonholing is done on \(O(\log J)\) or \((\log J)^{O(1)}\) levels only; Section 4.5 shows how to choose the levels such that the heights do not collapse within a cell.
2. *Joint typicality (Section 5).* Refined decoupling for exponents \(<q_*\) shows that on most wave packets of \(G_P\) all square functions \(S_z^2(P;\cdot)\) of the finer levels have almost the maximal value \(2^{k(z)}m_P\).
3. *Slabs (Section 6).* The theorem in dimension \(n-1\) shows that the mass in slabs of width \(2^{-z}\) is at most \(2^{-\kappa(k(y)-k(z))}m_P\) with an explicit \(\kappa>0\).
4. *Count (Sections 7, 10.3).* \(L^2\) orthogonality, with the slab masses as overlap, gives an upper bound for the number of balls of radius \(2^{a-y}\) (in the coordinates of a cube \(P\) of level \(y\)) that meet the set \(\mathsf Y\) where \(G_P\) is large: \(|\mathsf Y_a|\lesssim2^{(q_*-\kappa)\Delta}|\mathsf Y|\), \(\Delta=k(y)-k(a)\).
5. *Chain (Sections 8, 11).* A multilinear Kakeya inequality, applied at the scales \(a,2a,4a,\dots\), gives the lower bound \(|\mathsf Y_a|\gtrsim2^{\frac n{n-1}\Delta}|\mathsf Y|\). No part of the mass is close to a hyperplane, by step 3.
6. *Conclusion (Section 12).* \(q_*-\kappa\ge\frac n{n-1}\). With the value of \(\kappa\) this is \(q_*\ge q(n)\), a contradiction.

**Constants.** \(C,c\) are positive constants which may change from line to line. They depend on \(n\) and, from Section 4 on, on the exponents that are fixed there; never on \(J\), on the functions, on the number of levels, or on the point.

**Letters with more than one meaning** [editor, B 7]. \(T\) is a plank, but in 8.3 and 11.2 the radius of a ball. \(P\) is a cube, but \(P_\rho\) (7.1) and \(P'_\varsigma\) (8.2) are operators. \(a\) is a level, and \(\mathsf a\) is an exponent (8.2). \(\kappa\) is a cube in 2.7 and in 13.2a, and otherwise a number, as are \(\kappa'\) (Section 6) and \(\kappa''\) (10.5); \(\kappa_j\) and \(\bar\kappa\) are weights (Section 7). \(\varkappa\) is a number in Section 5 and a small cube in 8.3.

## 2. Tools

**2.1 Fast functions.** A function \(\varphi\) on \(\mathbb R^m\) is called *fast* if for every \(K\) there is \(C_K\) with \(|\varphi(X)|+|\nabla\varphi(X)|\le C_Ke^{-K|X|^{1/2}}\).

**Lemma 2.1.** *(a) There is a fast even function \(\varphi_0\ge0\) on \(\mathbb R\) with \(\operatorname{supp}\hat\varphi_0\subset(-2\pi,2\pi)\) and \(\sum_{k\in\mathbb Z}\varphi_0(s-k)=1\) for all \(s\). (b) For every \(R\ge1\) and \(m\ge1\) there is a fast function \(\varphi\) on \(\mathbb R^m\) with \(\hat\varphi=1\) on \(\{|\zeta|\le R\}\) and \(\hat\varphi\in C_c^\infty\). (c) There is a fast function \(\psi\) on \(\mathbb R^m\) with \(|\psi|\ge1\) on \([-\frac12,\frac12]^m\) and \(\operatorname{supp}\hat\psi\subset B(0,1)\).*

*Proof.* Let \(a_k=a k^{-3/2}\) with a small \(a>0\), \(\sigma=\sum a_k\), and \(g(z)=\prod_{k\ge1}\frac{\sin a_kz}{a_kz}\), an entire function. Since \(|\sin z|\le e^{|\operatorname{Im}z|}\) and \(|\frac{\sin z}z|\le e^{|\operatorname{Im}z|}\), \(|g(z)|\le e^{\sigma|\operatorname{Im}z|}\prod_{k\le N}(a_k|z|)^{-1}\) for every \(N\). If we take for \(N\) the largest number with \(a_N|z|\ge e\), then \(N\ge c|z|^{2/3}-1\), so
\(|g(z)|\le C e^{\sigma|\operatorname{Im}z|-c|z|^{2/3}}\). By Cauchy's formula \(g'\) satisfies the same bound on \(\mathbb R\), so \(g\) is fast. \(\hat g\) is an infinite convolution of normalised indicator functions of \([-a_k,a_k]\), so it is supported in \([-\sigma,\sigma]\), and it is smooth because \(g\) is fast. (a) \(\varphi_0=g^2/\int g^2\) with \(\sigma<\pi\). By Poisson's formula \(\sum_k\varphi_0(s-k)=\sum_l\hat\varphi_0(2\pi l)e^{2\pi ils}=\hat\varphi_0(0)=1\). (b) Let \(G(X)=\prod_{i\le m}g(x_i)\) with \(\sigma\) so small that \(\operatorname{supp}\hat G\subset B(0,1)\), and
\(\hat\varphi=c\,1_{B(0,R+1)}*\hat G\) with the normalisation \(c\int\hat G=1\); \(\int\hat G=(2\pi)^mG(0)\ne0\). Then \(\varphi\) is a product of \(G\) and a bounded function with bounded gradient. (c) \(G(\epsilon X)\) times a constant with a small \(\epsilon\), since \(G(0)=1\). \(\square\)

**2.2 Parabolic rescaling.** Let \(\tau=a+[0,s)^d\in\mathcal D_i\), \(s=2^{-i}\), \(\mathcal A_\tau(x,t)=(s(x+2ta),s^2t)\). Given \(H\), define \(\tilde H\) by \(H(X)=e^{i(a\cdot x+|a|^2t)}\tilde H(\mathcal A_\tau X)\). A frequency \((\tilde\xi,\tilde\eta)\) of \(\tilde H\) corresponds to the frequency \(\xi=a+s\tilde\xi\), \(\eta=|a|^2+2sa\cdot\tilde\xi+s^2\tilde\eta\) of \(H\), and
\(\eta-|\xi|^2=s^2(\tilde\eta-|\tilde\xi|^2)\). Hence for \(\theta\subset\tau\), \(\theta\in\mathcal D_J\), and \(\tilde\theta=s^{-1}(\theta-a)\in\mathcal D_{J-i}\) we have \(\operatorname{supp}\hat H\subset\Theta_A(\theta)\) if and only if \(\operatorname{supp}\hat{\tilde H}\subset\Theta_A(\tilde\theta)\). \(\mathcal A_\tau\) is linear with determinant \(s^{d+2}\). The same holds for \(s=1\) and every \(a\in\mathbb R^d\) (Galilean transformations).

**2.3 Weights.** For \(\tau\in\mathcal D_j\) let
\[
|X|_\tau=2^{-j}|x+2tc_\tau|+2^{-2j}|t|,\qquad w_\tau(X)=2^{-j(d+2)}e^{-|X|_\tau^{1/2}} .
\]
\(|\cdot|_\tau\) is even and subadditive, hence \(|X+Z|_\tau^{1/2}\le|X|_\tau^{1/2}+|Z|_\tau^{1/2}\). We have:

(i) \(\int w_\tau=C\), and \(w_\tau(X+Z)\le e^{|Z|_\tau^{1/2}}w_\tau(X)\).

(ii) If \(\operatorname{supp}\hat H\subset\Theta_A(\tau)\), then \(|H|^2\le C_A|H|^2*w_\tau\). More precisely \(H=H*\Phi_\tau\) with \(|\Phi_\tau(X)|\le C_{A,K}2^{-j(d+2)}e^{-K|X|_\tau^{1/2}}\) for every \(K\), and \(\nabla\Phi_\tau\) satisfies the corresponding bounds after the modulation is removed. Indeed \(\Theta_A(\tau)\) is contained in the set of the points \((c_\tau+\xi',|c_\tau|^2+2c_\tau\cdot\xi'+\eta')\), \(|\xi'|\le A2^{-j}\), \(|\eta'|\le(A+A^2)2^{-2j}\). Take \(\varphi\) from Lemma 2.1(b) with \(R=2A+A^2\) and
\(\Phi_\tau(X)=e^{i(c_\tau\cdot x+|c_\tau|^2t)}2^{-j(d+2)}\varphi(2^{-j}(x+2tc_\tau),2^{-2j}t)\). By Hölder's inequality also \(|H|^{r}\le C|H|^{r}*|\Phi_\tau|\) for \(r\ge1\).

(iii) In the situation of 2.2, \(|X|_\theta=|\mathcal A_\tau X|_{\tilde\theta}\), and so \(|H|^2*w_\theta=(|\tilde H|^2*w_{\tilde\theta})\circ\mathcal A_\tau\).

(iv) If \(\tau'\subset\tau\), \(\tau'\in\mathcal D_{j'}\), then \(|Z|_{\tau'}\le C_d2^{-(j'-j)}|Z|_\tau\), \(C_d=2+2\sqrt d\). In fact \(|t|\le2^{2j}|Z|_\tau\) and \(|c_{\tau'}-c_\tau|\le\sqrt d\,2^{-j}\), so \(2^{-j'}|x+2tc_{\tau'}|\le2^{-j'}(2^j+2\sqrt d\,2^{j})|Z|_\tau\).

(v) \(|Z|_\tau\le C2^{-j}|Z|\), and \(|Z|\le C2^{2j}|Z|_\tau\).

**2.4 The restricted inequality.** For \(q\ge1\) and \(J\ge0\) let \(K_q(J;A)\) be the smallest number \(\ge1\) such that
\[
\alpha^{2q}\Big|\Big\{\Big|\sum_\theta f_\theta\Big|>\alpha\Big\}\Big|\le K_q(J;A)\sum_\theta\|f_\theta\|_2^2\tag{2.1}
\]
for all \(\alpha>0\), all \(J\)-families with constant \(A\) and all numbers \(m_\theta\ge0\) with \(\sum m_\theta\le1\), \(\|f_\theta\|_\infty^2\le m_\theta\). By Plancherel's theorem \(\|\sum f_\theta\|_2^2\le C_A\sum\|f_\theta\|_2^2\), and \(|\sum f_\theta|^2\le2^{Jd}\) by Cauchy-Schwarz, so \(K_q(J;A)\le C_A2^{Jd(q-1)}\).
If \(\sum m_\theta\le\mathsf M\), homogeneity gives
\[
\Big|\Big\{\Big|\sum_\theta f_\theta\Big|^2>\lambda\Big\}\Big|\le K_q(J;A)\,\lambda^{-q}\,\mathsf M^{q-1}\sum_\theta\|f_\theta\|_2^2 .\tag{2.2}
\]

**Lemma 2.2 (change of the constant).** *\(K_q(J;A)\le C_{A,q}K_q(J;\sqrt d)\).*

*Proof.* Let \(\chi_1,\chi_2\) be smooth functions with compact support in \((-1,1)^d\) and \((-1,1)\), whose integer translates form partitions of unity. In the coordinates \(\xi'=2^J(\xi-c_\theta)\), \(\eta'=2^{2J}(\eta-|c_\theta|^2-2c_\theta\cdot(\xi-c_\theta))\) the set \(\Theta_A(\theta)\) is \(\{|\xi'|\le A,|\eta'-|\xi'|^2|\le A\}\). So \(f_\theta=\sum_{k,l}f_\theta^{k,l}\), where \(f_\theta^{k,l}\) has
the additional factor \(\chi_1(\xi'-k)\chi_2(\eta'-|\xi'|^2-l)\) in its Fourier transform, and only \(C_A\) pairs \((k,l)\in\mathbb Z^d\times\mathbb Z\) occur. These factors are \(C_c^\infty\) functions of \((\xi',\eta')\), so \(\|f_\theta^{k,l}\|_\infty^2\le C_Am_\theta\), \(\|f_\theta^{k,l}\|_2\le\|f_\theta\|_2\). On the Fourier support of \(e^{-il2^{-2J}t}f_\theta^{k,l}\) we have \(|\xi-(c_\theta+2^{-J}k)|\le\sqrt d2^{-J}\) and
\(|\eta-|\xi|^2|\le2^{-2J}\), and \(\theta+2^{-J}k\) is a dyadic cube of side \(2^{-J}\) in one of \(C_A\) unit cubes. For fixed \(k,l\) and a fixed unit cube the functions form, after a Galilean transformation, a \(J\)-family with constant \(\sqrt d\). The set \(\{|\sum f_\theta|>\alpha\}\) is contained in the union of \(C_A\) sets \(\{|\sum_\theta f^{k,l}_\theta|>\alpha/C_A\}\), where the sums are restricted to one unit cube. Apply (2.2) to each. \(\square\)

From now on \(A_*=A_*(n)\ge\sqrt d\) is a constant which is fixed in 3.1, "\(J\)-family" means \(J\)-family with constant \(A_*\), and \(K_q(J)=K_q(J;A_*)\). By Lemma 2.2 \(K_q(J;A)\le C_AK_q(J)\) for every \(A\).

**2.5 Planks.** For \(\tau\in\mathcal D_j\) let \(\mathcal P(\tau)\) be the partition of \(\mathbb R^n\) into the sets
\[
T=T_{u,v}=\{(x,t):\ 2^{-j}(x+2tc_\tau)-u\in[-\tfrac12,\tfrac12)^d,\ 2^{-2j}t-v\in[-\tfrac12,\tfrac12)\},\qquad u\in\mathbb Z^d,\ v\in\mathbb Z .
\]
We call them planks. \(|T|=2^{j(d+2)}\); \(X_T\) is the centre. With \(\varphi_0\) from Lemma 2.1(a) let
\[
\eta_T(x,t)=\prod_{i=1}^d\varphi_0\big(2^{-j}(x+2tc_\tau)_i-u_i\big)\ \varphi_0(2^{-2j}t-v).
\]
Then \(\eta_T\ge0\), \(\sum_{T\in\mathcal P(\tau)}\eta_T=1\), and \(\eta_T(X)\le C_Ke^{-K|X-X_T|_\tau^{1/2}}\) for every \(K\). For \(X\in\mathbb R^n\), \(\rho\ge1\)
\[
\#\{T\in\mathcal P(\tau):|X-X_T|_\tau\le\rho\}\le C\rho^n,\qquad\sum_{T\in\mathcal P(\tau)}e^{-|X-X_T|_\tau^{1/2}}\le C .\tag{2.3}
\]
If \(\operatorname{supp}\hat H\subset\Theta_a(\tau)\), then \(\operatorname{supp}\widehat{H\eta_T}\subset\Theta_{a+b+2ab+b^2}(\tau)\) with a constant \(b=b(d)\). In fact the frequencies \((\omega,\sigma)\) of \(\eta_T\) satisfy \(|\omega|\le b2^{-j}\), \(|\sigma-2c_\tau\cdot\omega|\le b2^{-2j}\), and
\((\eta+\sigma)-|\xi+\omega|^2=(\eta-|\xi|^2)+(\sigma-2c_\tau\cdot\omega)-2(\xi-c_\tau)\cdot\omega-|\omega|^2\).

**2.6 From the restricted to the strong inequality.**

**Lemma 2.3.** *Let \(q>1\), \(A\ge1\). For all \(J\ge0\) and all \(J\)-families with constant \(A\)*
\[
\Big\|\sum_\theta f_\theta\Big\|_{2q}^2\le C_{q,A}(1+J)^{C_q}K_q(J)^{1/q}\sum_\theta\|f_\theta\|_{2q}^2 .
\]

*Proof.* Let \(V=2^{J(d+2)}\). Let \(B\) be a cube of side \(2^{2J}\) with centre \(X_B\), \(\zeta_B(X)=(1+2^{-2J}|X-X_B|)^{-n-1}\), \(a_\theta=\|f_\theta\zeta_B\|_{2q}^2\). We claim
\[
\int_B\Big|\sum f_\theta\Big|^{2q}\le C(1+J)^CK_q(J)\Big(\sum_\theta a_\theta\Big)^q.\tag{2.4}
\]
Summing over a tiling by cubes \(B\) and using Minkowski's inequality in \(\ell^q\) and \(\sum_B\zeta_B^{2q}\le C\) we get the lemma. In the proof of (2.4) let \(\sum a_\theta=1\). For \(T\in\mathcal P(\theta)\) let \(h_T=\sup_X|f_\theta(X)|^2e^{-K_1|X-X_T|_\theta^{1/2}}\), with a constant \(K_1\), and \(D_T=1+2^{-2J}|X_T-X_B|\). By 2.3(ii) with \(r=2q\)
\[
h_T^qV\le C\int|f_\theta(Y)|^{2q}e^{-K_1q|Y-X_T|_\theta^{1/2}}dY .
\]
By 2.3(v) \(\zeta_B(Y)^{-1}\le CD_T^{n+1}(1+|Y-X_T|_\theta)^{n+1}\). So, if \(K_1\) is large enough, (2.3) gives for every \(D\ge1\)
\[
\sum_{T:\,D_T\le D}h_T^qV\le C D^{2q(n+1)}a_\theta^q .\tag{2.5}
\]
*Far planks.* Let \(D_0=C_1(1+J)^2\). If \(D_T>D_0\) and \(X\in B\), then \(|X-X_T|_\theta\ge c2^{-2J}|X-X_T|\ge c'D_T\), and \(|f_\theta\eta_T|^2\le h_Te^{K_1|X-X_T|_\theta^{1/2}}\eta_T^2\le C_Kh_Te^{-KD_T^{1/2}}\) on \(B\) for every \(K\). There are at most \(C2^{Jn}D^n\) planks with \(D_T\le D\). Hence on \(B\)
\[
\sum_\theta\sum_{D_T>D_0}|f_\theta\eta_T|\le C\sum_\theta a_\theta^{1/2}V^{-1/2q}\sum_{D=2^i\ge D_0}2^{Jn}D^{n+(n+1)}e^{-\frac K2(D/2)^{1/2}}\le V^{-1/2q}2^{-2nJ}
\]
if \(C_1\) is large (use \(\sum a_\theta^{1/2}\le2^{Jd/2}\) and \(D_0^{1/2}\ge C_1^{1/2}(1+J)\)). The integral of the \(2q\)-th power of this over \(B\) is \(\le|B|V^{-1}2^{-4nqJ}\le1\).

*Near planks.* Put \(\Lambda_0=D_0^{2(n+1)}\). For \(k\ge0\) let \(\mathcal T_\theta^k\) be the set of the \(T\in\mathcal P(\theta)\) with \(D_T\le D_0\) and \(2^{-k-1}<h_TV^{1/q}/(C\Lambda_0a_\theta)\le2^{-k}\). By (2.5) all near planks with \(h_T>0\) are in one of these classes, and \(\#\mathcal T_\theta^k\le C2^{kq}\). Let \(f_\theta^k=\sum_{T\in\mathcal T_\theta^k}f_\theta\eta_T\), \(F^k=\sum_\theta f^k_\theta\). Since \(|f_\theta\eta_T|\le h_T^{1/2}e^{\frac{K_1}2|X-X_T|_\theta^{1/2}}\eta_T\), (2.3) gives
\[
|f_\theta^k|^2\le C2^{-k}\Lambda_0V^{-1/q}a_\theta,\qquad\|f_\theta^k\|_2^2\le C2^{-k}\Lambda_0V^{-1/q}a_\theta\,V2^{kq}.
\]
The \(f_\theta^k\) form a \(J\)-family with constant \(A'(A,n)\). By (2.2) and Lemma 2.2, \(|\{|F^k|>\lambda\}|\le CK_q(J)\Lambda_0^q\lambda^{-2q}\), because \(2^{-k(q-1)}V^{-(q-1)/q}\,2^{-k}V^{-1/q}V2^{kq}=1\). Moreover \(|F^k|\le\lambda_1:=C2^{Jd/2-k/2}\Lambda_0^{1/2}V^{-1/2q}\) by Cauchy-Schwarz. Let \(k_1=C_2(1+J)\). For large \(C_2\) we have
\(\sum_{k\ge k_1}|F^k|\le V^{-1/2q}2^{-2nJ}\), and the integral of its \(2q\)-th power over \(B\) is at most 1. For \(k<k_1\) let \(\lambda_0=V^{-1/2q}2^{-nJ/q}\), so \(\lambda_0^{2q}|B|\le1\). Then
\[
\int_B|F^k|^{2q}\le\lambda_0^{2q}|B|+2q\int_{\lambda_0}^{\lambda_1}\lambda^{2q-1}|\{|F^k|>\lambda\}|\,d\lambda\le1+CK_q(J)\Lambda_0^q(1+J).
\]
There are \(k_1\) such functions; the triangle inequality in \(L^{2q}(B)\) gives (2.4). \(\square\)

**2.7 Refined decoupling.** For functions \(G_\tau\), \(\tau\in\mathcal D_j\), with \(\operatorname{supp}\hat G_\tau\subset\Theta_{A_*}(\tau)\) let \(G=\sum_\tau G_\tau\) and \(S^2=\sum_\tau|G_\tau|^2*w_\tau\). If not all \(G_\tau\) vanish, \(S>0\) everywhere.

**Proposition 2.4.** *Let \(q>1\). For all \(j\ge0\) and all \(G_\tau\) as above*
\[
\int_{\mathbb R^n}|G|^{2q}S^{-(2q-2)}\,dX\le\mathfrak D_q(j)\sum_{\tau\in\mathcal D_j}\|G_\tau\|_2^2,\tag{2.6}
\]
*where \(\mathfrak D_q(0),\mathfrak D_q(1)\le C_q\) and \(\mathfrak D_q(j)\le C_q(1+j)^{C_q}K_q(\lceil j/2\rceil)\,\mathfrak D_q(j-\lceil j/2\rceil)\) for \(j\ge2\).*

This is refined decoupling in a form with the square function as a weight; for the credits see 13.3 [editor, A 4]. The proof is that of [R, Part II, Proposition 3.1]; we repeat it, since the weights are different.

*Proof.* Let \(\mathfrak D(j)\) be the best constant in (2.6). By Cauchy-Schwarz and 2.3(ii) \(|G|^2\le C2^{jd}S^2\), so \(|G|^{2q}S^{-(2q-2)}\le(C2^{jd})^{q-1}|G|^2\); hence \(\mathfrak D(j)<\infty\), and \(\mathfrak D(0),\mathfrak D(1)\le C\). Let \(j\ge2\), \(i=\lceil j/2\rceil\), \(\lambda=2^{2i}\in\{2^j,2^{j+1}\}\).
For \(\kappa\in\mathcal D_i\) put \(G_\kappa=\sum_{\tau\subset\kappa}G_\tau\), \(S_\kappa^2=\sum_{\tau\subset\kappa}|G_\tau|^2*w_\tau\) (sums over \(\tau\in\mathcal D_j\)). We omit the \(\kappa\) for which all \(G_\tau\), \(\tau\subset\kappa\), vanish. Tile \(\mathbb R^n\) by cubes \(B\) of side \(\lambda\) with centres \(X_B\), \(h_B(Y)=\lambda^{-1}|Y-X_B|\). Since \(|Z|_\tau\le C2^{-j}|Z|\le C'\lambda^{-1}|Z|\), 2.3(i) gives
\[
e^{-Ch_B(Y)^{1/2}}S_\kappa(X_B)^2\le S_\kappa(Y)^2\le e^{Ch_B(Y)^{1/2}}S_\kappa(X_B)^2,\tag{2.7}
\]
and the same for \(S\). Let \(\psi_B(X)=\psi(\lambda^{-1}(X-X_B))\) with \(\psi\) from Lemma 2.1(c). The Fourier support of \(G_\kappa\psi_B\) lies in the \(2^{-2i}\)-neighbourhood of \(\Theta_{A_*+\sqrt d}(\kappa)\), so in \(\Theta_{A'}(\kappa)\) with \(A'=A'(n)\). By Lemma 2.3 for \(i\)-families, with \(\mathfrak L=C(1+i)^CK_q(i)\),
\[
\int_B|G|^{2q}\le\mathfrak L\Big(\sum_\kappa a_\kappa^{1/q}\Big)^q,\qquad a_\kappa=\int|G_\kappa\psi_B|^{2q}.
\]
Write \(s_\kappa=S_\kappa(X_B)\), \(a_\kappa=s_\kappa^{2q-2}b_\kappa\). By Hölder's inequality with the exponents \(\frac q{q-1}\) and \(q\), \((\sum_\kappa a_\kappa^{1/q})^q\le(\sum_\kappa s_\kappa^2)^{q-1}\sum_\kappa b_\kappa=S(X_B)^{2q-2}\sum_\kappa b_\kappa\). On \(B\) we have \(S^{-(2q-2)}\le CS(X_B)^{-(2q-2)}\), and by (2.7) and since \(\psi\) is fast
\[
b_\kappa=s_\kappa^{-(2q-2)}\int|G_\kappa\psi_B|^{2q}\le C\int|G_\kappa|^{2q}S_\kappa^{-(2q-2)}e^{-h_B^{1/2}} .
\]
Summation over \(B\) gives \(\int|G|^{2q}S^{-(2q-2)}\le C\mathfrak L\sum_\kappa\int|G_\kappa|^{2q}S_\kappa^{-(2q-2)}\). For fixed \(\kappa\) the transformation 2.2 maps \((G_\tau)_{\tau\subset\kappa}\) to a family of the same type indexed by \(\mathcal D_{j-i}\), and \(S_\kappa\) to the function \(S\) of the new family, by 2.3(iii). Therefore
\(\int|G_\kappa|^{2q}S_\kappa^{-(2q-2)}\le\mathfrak D(j-i)\sum_{\tau\subset\kappa}\|G_\tau\|_2^2\). \(\square\)

**2.8 Good exponents.** We call \(q\ge1\) *good* if there is \(A\) with \(\log K_q(J)\le A(\log(3+J))^A\) for all \(J\ge0\). The exponent 1 is good. If \(q\) is good and \(1\le q'<q\), then \(q'\) is good: for \(\alpha\ge1\) use \(\alpha^{2q'}\le\alpha^{2q}\), and for \(\alpha<1\) use \(\alpha^{2q'}\le\alpha^2\) and Chebyshev's inequality. Let
\[
q_*=\sup\{q:\ q\text{ is good}\}.
\]
If \(1<q<q_*\), then \(\mathfrak D_q(j)\le\exp(C(\log(3+j))^C)\) by Proposition 2.4, because the recursion ends after at most \(1+\log_2j\) steps; and by Lemma 2.3 the inequality (1.2) holds for \(p=2q\). For \(p=2\) it is Plancherel's theorem. So **Theorem L is equivalent to \(q_*\ge q(n)\)** (one direction is all we need).

Conversely, if \(\|\sum f_\theta\|_{2q}\le D(\sum\|f_\theta\|_{2q}^2)^{1/2}\) for all \(J\)-families, then \(K_q(J)\le\max(1,D^{2q})\), because \(\|f_\theta\|_{2q}^2\le(m_\theta^{q-1}\|f_\theta\|_2^2)^{1/q}\) and by Hölder's inequality \((\sum_\theta\|f_\theta\|_{2q}^2)^q\le(\sum m_\theta)^{q-1}\sum\|f_\theta\|_2^2\). So [R, Part I, Theorem 1] gives
\[
q_*\ge\frac{n-1}{n-2}>1 .\tag{2.8}
\]

## 3. Flat pieces of a function

**3.1 The constants \(A_*\) and \(C_0\).** Let \(b=b(d)\) be the constant of 2.5, \(a_0=1+\sqrt d\), \(A_*=a_0+b+2a_0b+b^2\), and let \(C_0\in\mathbb N\) with \(2^{C_0}\ge\max(A_*,16C_d)\), where \(C_d\) is the constant in 2.3(iv). *All levels below are multiples of \(C_0\).* Let \(Q\in\mathcal D_j\), and let \(G_{Q'}\), \(Q'\subset Q\), \(Q'\in\mathcal D_{j'}\), \(j'\ge j+C_0\), have Fourier support in \(\Theta_{A_*}(Q')\). Then
\[
\operatorname{supp}\widehat{\textstyle\sum_{Q'}G_{Q'}}\subset\Theta_{a_0}(Q),\qquad\operatorname{supp}\big(\textstyle\sum_{Q'}G_{Q'}\,\eta_T\big)^{\wedge}\subset\Theta_{A_*}(Q)\quad(T\in\mathcal P(Q)).\tag{3.1}
\]
The first relation holds because \(A_*2^{-j'}+\frac{\sqrt d}2\,2^{-j}\le a_02^{-j}\) and \(A_*2^{-2j'}\le2^{-2j}\); the second is 2.5. So the constant \(A_*\) does not grow when we repeat this step.

**3.2 Flat pieces.** Let \(\tau\in\mathcal D_j\), \(m>0\), and let \(H\) be a Schwartz function with \(\operatorname{supp}\hat H\subset\Theta_{a_0}(\tau)\). For \(T\in\mathcal P(\tau)\) let
\[
h_T(H)=\max_X|H(X)|^2e^{-4|X-X_T|_\tau^{1/2}},\qquad
\mathcal T_k(H)=\{T\in\mathcal P(\tau):2^km\le h_T(H)<2^{k+1}m\}\quad(k\in\mathbb Z).
\]
So \(\mathcal T_k(H)\) depends also on \(m\). If \(H\not\equiv0\) every \(T\) is in one of these sets. For \(\mathcal T\subset\mathcal P(\tau)\) let \(H_{\mathcal T}=\sum_{T\in\mathcal T}H\eta_T\).

**Lemma 3.1.** *Let \(\mathcal T\subset\mathcal T_k(H)\).*

*(a) \(|H_{\mathcal T}|\le|H|\), and for every \(K\): \(|H_{\mathcal T}(X)|^2\le C_K2^km\sum_{T\in\mathcal T}e^{-K|X-X_T|_\tau^{1/2}}\). So \(|H_{\mathcal T}|^2\le C2^km\), \(\|H_{\mathcal T}\|_2^2\le C2^km|T|\,\#\mathcal T\).*

*(b) For \(T\in\mathcal T_k(H)\) there is a point \(Y_T\) such that, with \(r_T=|Y_T-X_T|_\tau\) and \(B_T=\{Y:|Y-Y_T|_\tau\le c_0\}\)*
\[
|H(Y)|^2\ge\tfrac14\,2^km\,e^{4r_T^{1/2}}\qquad(Y\in B_T).
\]
*Here \(c_0=c_0(n)\in(0,1)\), so \(|B_T|=c|T|\). Moreover \(\sum_{T\in\mathcal P(\tau)}e^{-r_T^{1/2}}1_{B_T}\le C\).*

*(c) Let \(q\ge1\), \(R>0\). If \(|\{|H|^2>\lambda m\}|\le R\lambda^{-q}\) for all \(\lambda>0\), then \(|T|\,\#\mathcal T_k(H)\le C_qR2^{-kq}\). In particular \(2^km|T|\,\#\mathcal T_k(H)\le C\|H\|_2^2\).*

*Proof.* (a) The first statement holds because \(0\le\sum_{\mathcal T}\eta_T\le1\). By the definition of \(h_T\), \(|H\eta_T|\le(2^{k+1}m)^{1/2}e^{2|X-X_T|_\tau^{1/2}}\eta_T\). Sum over \(T\), use the Cauchy-Schwarz inequality with the weights \(e^{\mp K|X-X_T|_\tau^{1/2}}\), the decay of \(\eta_T\), and (2.3).

(b) Let \(Y_T\) be a point where the maximum \(h_T\) is attained. Then \(|H(Y_T)|^2=h_Te^{4r_T^{1/2}}\), and by subadditivity \(|H(X)|^2\le h_Te^{4|X-X_T|_\tau^{1/2}}\le|H(Y_T)|^2e^{4|X-Y_T|_\tau^{1/2}}\) for all \(X\). In the coordinates \(y=(2^{-j}(x+2tc_\tau),2^{-2j}t)\) the function \(u=e^{-i(c_\tau\cdot x+|c_\tau|^2t)}H\) satisfies \(u=u*\varphi\) with a fixed fast function \(\varphi\), see 2.3(ii). So \(|\nabla_yu|\le\int|u(y-z)||\nabla\varphi(z)|dz\le C|H(Y_T)|\) at the points with distance \(\le1\) from \(Y_T\), and \(|H|\ge\frac12|H(Y_T)|\) on \(B_T\) if \(c_0\) is small. For the last statement: if \(Y\in B_T\) and \(\rho-1\le r_T\le2\rho\), then \(|Y-X_T|_\tau\le2\rho+1\), and by (2.3) there are at most \(C\rho^n\) such \(T\).

(c) Let \(\mathcal T^i\) be the set of the \(T\in\mathcal T_k(H)\) with \(2^i\le1+r_T<2^{i+1}\), \(i\ge0\). The sets \(B_T\), \(T\in\mathcal T^i\), have overlap \(\le C2^{in}\), and they are contained in \(\{|H|^2\ge\frac14 2^kme^{4(2^i-1)^{1/2}}\}\). So \(|T|\#\mathcal T^i\le C2^{in}R\,2^{-kq}4^q e^{-4q(2^i-1)^{1/2}}\) (up to a factor 2). Sum over \(i\). For the last statement take \(q=1\), \(R=\|H\|_2^2/m\). \(\square\)

## 4. Trees

**4.1 Exponents.** We prove Theorem L by contradiction. Suppose that (H) holds and \(q_*<q(n)\). For \(\varepsilon\in(0,\varepsilon_0)\) let
\[
q_-=q_*-\varepsilon,\qquad q_+=q_*+\varepsilon ,
\]
where \(\varepsilon_0\) is so small that \(q_--1\ge\frac34(q_*-1)\) [editor, A 2] and \(q_-<q_+<2\) (note \(q_*<q(n)\le\frac53\)). *From now on \(C,c\) depend only on \(n\) and \(q_*\), if nothing else is said. In particular they do not depend on \(\varepsilon\).* Constants that depend on \(\varepsilon\) will occur only in the number \(L_0\) below.

The exponent \(q_-\) is good. So there is \(A_\varepsilon\) such that for \(J\ge0\)
\[
L_0(J):=\log_2\Big((3+J)^{C_\sharp}\max_{0\le j\le J}K_{q_-}(j)\cdot\max\big(1,\max_{0\le j\le J}\mathfrak D_{q_-}(j)\big)\cdot\max\big(1,\max_{0\le j\le J}\mathfrak D'_{\mathsf q'}(j)\big)\Big)\le A_\varepsilon(\log(3+J))^{A_\varepsilon}.\tag{4.1}
\]
Here \(C_\sharp\) is a large constant which depends only on \(n,q_*\) and on the parameters that are fixed in Section 12 before \(C_\sharp\) (not on \(\varepsilon\) and \(J\)), and \(\mathfrak D'_{\mathsf q'}\) is the constant in the \((n-1)\)-dimensional inequality (6.1), which is quasi-polylogarithmic by (H). [editor, B 2; new are the two maxima with 1. Now every factor in (4.1) is at least 1, so each of them is at most \(2^{L_0(J)}\), as it is used later.]

The exponent \(q_+\) is not good. Since \(K_{q_+}(J)\) is finite for every \(J\), there are for every \(\nu\ge1\) arbitrarily large \(J\) with \(\log_2K_{q_+}(J)\ge(\log(3+J))^\nu\). We may assume \(J\in C_0\mathbb Z\): if \(J'=C_0\lfloor J/C_0\rfloor\), the sums of the \(f_\theta\) over the \(\theta\) contained in the cubes \(Q\in\mathcal D_{J'}\) form a \(J'\)-family with a constant \(A(n)\), \(\|\sum_{\theta\subset Q}f_\theta\|_\infty^2\le2^{dC_0}m_Q\), and so \(K_{q_+}(J)\le CK_{q_+}(J')\).

*Choice of the family.* For such a \(J\) let \((f_\theta)\), \((m_\theta)\), \(\alpha\) be such that \(\|f_\theta\|_\infty^2\le m_\theta\), \(\sum m_\theta\le1\), \(E:=\sum\|f_\theta\|_2^2>0\), and with \(F=\sum f_\theta\), \(\mathsf X=\{|F|>\alpha\}\)
\[
\alpha^{2q_+}|\mathsf X|\ge\tfrac12K_{q_+}(J)E.\tag{4.2}
\]
Since \(\alpha^2|\mathsf X|\le\|F\|_2^2\le CE\), we get \(\alpha^{2q_+-2}\ge cK_{q_+}(J)\). Put
\[
k_0=2\log_2\alpha .
\]
Then \(k_0\ge c(\log(3+J))^\nu\). Because \(\nu\) is arbitrary, we can (and will) take \(J\) so large that
\[
(\log(3+J))^{6}\,L_0(J)\le\varepsilon^2k_0 ,\qquad k_0\ge\varepsilon^{-2}C_\sharp.\tag{4.3}
\]
So all powers of \(J\) and all quasi-polylogarithmic factors, taken \(C(\log J)^5\) times, are smaller than \(2^{\varepsilon k_0}\). Trivially \(k_0\le dJ\). So the second inequality in (4.3) gives \(J\ge C_\sharp/(d\varepsilon^2)\), and all conditions "\(J\) large, depending on \(n,q_*,\eta,\rho_0,R_1\)" hold if \(C_\sharp\) is large [editor, A 3]. For a cube \(Q\) in some \(\mathcal D_j\), \(j\le J\), let \(m_Q=\sum_{\theta\subset Q}m_\theta\). *Cubes with \(m_Q=0\) are omitted everywhere.*

**4.2 Definition of a tree.** A *level set* is a set \(\mathcal G\) with \(\{0,J\}\subset\mathcal G\subset[0,J]\cap C_0\mathbb Z\). For \(y\in\mathcal G\) let \(y^+\) be the next larger element (if \(y<J\)) and \(y^-\) the next smaller one (if \(y>0\)). A *slab of width \(w\)* is a set \(\mathrm V=\{\xi\in\mathbb R^d:|\xi\cdot e-s|\le w\}\), \(|e|=1\), \(s\in\mathbb R\). We say that a cube lies in a slab if its centre does. Let \(C_s=2\sqrt d\).

A *tree* \(\mathfrak T\) on \(\mathcal G\) consists of numbers \(k(y)\in\mathbb Z\) \((y\in\mathcal G)\) and \(\sigma(y)\in\{0,1,2,\dots\}\) \((0<y\in\mathcal G)\), sets \(\mathcal A_y\subset\mathcal D_y\), sets \(\mathcal T(Q)\subset\mathcal P(Q)\) for \(Q\in\mathcal A_y\), \(y<J\), and functions \(G_Q\) for \(Q\in\mathcal A_y\), such that:

* (T0) \(k(J)=0\), and \(G_\theta=f_\theta\) for \(\theta\in\mathcal A_J\).
* (T1) If \(y<J\), \(Q\in\mathcal A_y\), then \(G_Q=\sum_{T\in\mathcal T(Q)}F_Q\eta_T\), where \(F_Q=\sum_{Q'\in\mathcal A_{y^+},Q'\subset Q}G_{Q'}\), and \(\mathcal T(Q)\) is a non-empty finite subset of \(\mathcal T_{k(y)}(F_Q)\), taken with \(m=m_Q\).
* (T2) Let \(y>0\), \(P\in\mathcal D_{y^-}\). The set \(\{Q\in\mathcal A_y:Q\subset P\}\) is a union of at most \(2^{\sigma(y)+1}\) disjoint sets each of which is contained in a slab of width \(C_s2^{-y}\) and has a mass \(\le2^{-\sigma(y)}m_P\). For every slab \(\mathrm V\) of width \(C_s2^{-y}\): \(\sum\{m_Q:Q\in\mathcal A_y,Q\subset P,Q\text{ in }\mathrm V\}\le2^{-\sigma(y)}m_P\).
* (T3) \(\mathcal A_0=\{[0,1)^d\}\).

The function \(G_{top}=G_{[0,1)^d}\) is called the top function. By (3.1) all \(G_Q\), \(Q\in\mathcal A_y\), have Fourier support in \(\Theta_{A_*}(Q)\), all \(F_Q\) in \(\Theta_{a_0}(Q)\). By (T1) and Lemma 3.1(a), and by \(|f_\theta|^2\le m_\theta\),
\[
|G_Q|^2\le C2^{k(y)}m_Q,\qquad|G_Q|\le|F_Q|\le\sum_{\theta\subset Q}|f_\theta|\le2^{dJ/2}m_Q^{1/2}\qquad(Q\in\mathcal A_y).\tag{4.4}
\]
*Energies:* \(e(\theta)=\|f_\theta\|_2^2\) for \(\theta\in\mathcal A_J\), and
\[
e(Q)=2^{k(y)}m_Q|T|\,\#\mathcal T(Q)\quad(Q\in\mathcal A_y,\ y<J,\ |T|=2^{y(d+2)}),\qquad e(y)=\sum_{Q\in\mathcal A_y}e(Q).
\]
By Lemma 3.1(a) \(\|G_Q\|_2^2\le Ce(Q)\).

**Lemma 4.1 (one step).** *Let \(y\in\mathcal G\), \(y<J\), \(Q\in\mathcal A_y\), \(h=k(y)-k(y^+)\). Then*
\[
e(Q)\le\min\big(CK_{q_-}(y^+-y)\,2^{-h(q_--1)},\ C\big)\sum_{Q'\in\mathcal A_{y^+},\,Q'\subset Q}e(Q').
\]
*Proof.* The transformation 2.2 maps \((G_{Q'})_{Q'\subset Q}\) to a \((y^+-y)\)-family. \(|G_{Q'}|^2\le C2^{k(y^+)}m_{Q'}\), and \(\sum_{Q'\subset Q}m_{Q'}\le m_Q\). By (2.2)
\[
|\{|F_Q|^2>\lambda m_Q\}|\le K_{q_-}(y^+-y)(\lambda m_Q)^{-q_-}(C2^{k(y^+)}m_Q)^{q_--1}\sum_{Q'}\|G_{Q'}\|_2^2 .
\]
Lemma 3.1(c) gives \(|T|\#\mathcal T(Q)\le CK_{q_-}2^{-k(y)q_-+k(y^+)(q_--1)}m_Q^{-1}\sum_{Q'}\|G_{Q'}\|_2^2\). Multiply by \(2^{k(y)}m_Q\). The second bound follows from the last statement of Lemma 3.1(c) and \(\|F_Q\|_2^2\le C\sum\|G_{Q'}\|_2^2\) (Plancherel; the regions \(\Theta_{A_*}(Q')\) have bounded overlap). \(\square\)

**4.3 Construction and refinement.**

**Lemma 4.2.** *There is \(C_1=C_1(n)\) with the following properties. Let \(N\ge1\) with \((C_1J)^{2N}\le2^{J/4}\), \(J\ge C_1\).*

*(I) Let \(\mathcal G\) be a level set with \(\#\mathcal G\le N\), \(\beta\ge1\), and \(X\subset\{|F|>\beta\}\) a measurable set, \(0<|X|<\infty\). There are a tree on \(\mathcal G\) and a measurable set \(X'\subset X\) such that \(|G_{top}|>(C_1J)^{-2N}\beta\) on \(X'\) and \(|X'|\ge(C_1J)^{-2N}|X|\).*

*(II) Let \(\mathfrak T\) be a tree on \(\mathcal G\), \(|G_{top}|>\beta\) on the measurable set \(X\), \(0<|X|<\infty\), \(\beta\ge2^{-J/4}\). Let \(0<z\in\mathcal G\), and let \(\mathcal G'\supset\mathcal G\) be a level set with \(\mathcal G'\setminus\mathcal G\subset(0,z)\), \(\#\mathcal G'\le N\). There are a tree \(\mathfrak T'\) on \(\mathcal G'\) (its data are written with a prime) and a measurable set \(X'\subset X\) with \(|G'_{top}|>(C_1J)^{-2N}\beta\) on \(X'\), \(|X'|\ge(C_1J)^{-2N}|X|\), and*

* *(i) \(k'(y)=k(y)\) for \(y\in\mathcal G\), \(y\ge z\); \(\mathcal A'_y=\mathcal A_y\) for \(y>z\), \(\mathcal A'_z\subset\mathcal A_z\); for these \(y\) and \(Q\in\mathcal A'_y\): \(\mathcal T'(Q)=\mathcal T(Q)\), \(G'_Q=G_Q\);*
* *(ii) \(\mathcal A'_y\subset\mathcal A_y\) and \(\mathcal T'(Q)\subset\mathcal T(Q)\) for \(y\in\mathcal G\), \(y<z\), \(Q\in\mathcal A'_y\).*

*Proof.* We prove both parts at the same time. In part (I) put \(z=J\), \(\mathcal A_J=\{\theta:m_\theta>0\}\), \(\mathcal G'=\mathcal G\), and \(G_{top}=F\). In part (II) we call the levels \(y\in\mathcal G\), \(y<z\) *old*; in part (I) there are no old levels. Let \(z=w_0>w_1>\dots>w_r=0\) be the elements of \(\mathcal G'\) in \([0,z]\). For a family \(H=(H_Q)_{Q\in\mathcal D_w}\) of functions let \((\mathcal C_wH)_Q=H_Q\) if \(w\) is not old, and \((\mathcal C_wH)_Q=1_{\mathcal A_w}(Q)\sum_{T\in\mathcal T(Q)}H_Q\eta_T\) if \(w\) is old.
Let \((\mathcal EH)_Q=\sum_{Q'\subset Q}H_{Q'}\); this maps families on \(\mathcal D_{w_{i-1}}\) to families on \(\mathcal D_{w_i}\). All these maps are linear, and by (T1)
\[
G_{top}=\mathcal C_{w_r}\mathcal E\cdots\mathcal C_{w_1}\mathcal E\,(G_Q)_{Q\in\mathcal A_z} .
\]
(At the new levels nothing is done, so the sums over the intermediate cubes are the sums in the definition of the old tree.) Let \(\mathcal L_i=\mathcal C_{w_r}\mathcal E\cdots\mathcal C_{w_{i+1}}\mathcal E\), a map from families on \(\mathcal D_{w_i}\) to functions, \(\mathcal L_r=\mathrm{id}\). Since \(0\le\sum\eta_T\le1\),
\[
|\mathcal L_iH|\le\sum_{Q\in\mathcal D_{w_i}}|H_Q|.\tag{4.5}
\]
*Step \(i\), \(1\le i\le r\).* Suppose that we have a set \(\mathcal A^{i-1}\subset\mathcal D_{w_{i-1}}\), functions \(G'_Q\), \(Q\in\mathcal A^{i-1}\), a number \(k'(w_{i-1})\), a set \(X^{i-1}\) and \(\beta_{i-1}\ge2^{-J/2}\) such that (4.4) holds for these functions and \(|\mathcal L_{i-1}(G'_Q)|>\beta_{i-1}\) on \(X^{i-1}\). For \(i=1\) these are \(\mathcal A_z,G_Q,k(z),X,\beta\).

*Types.* Let \(P\in\mathcal D_{w_i}\) and \(\mathcal A^{i-1}(P)=\{Q\in\mathcal A^{i-1}:Q\subset P\}\). Choose a slab of width \(C_s2^{-w_{i-1}}\) for which the set \(\mathcal V_1\) of the \(Q\in\mathcal A^{i-1}(P)\) in it has maximal mass; then a slab for which the set \(\mathcal V_2\) of the \(Q\in\mathcal A^{i-1}(P)\setminus\mathcal V_1\) in it has maximal mass, and so on, until all \(Q\) are used. The masses \(\mu_1\ge\mu_2\ge\dots\) of the disjoint sets \(\mathcal V_\nu\) have a sum \(\le m_P\). For \(\sigma\ge0\) let \(\mathcal Q_P^\sigma\) be the union of the \(\mathcal V_\nu\) with
\(2^{-\sigma-1}m_P<\mu_\nu\le2^{-\sigma}m_P\). It is a union of at most \(2^{\sigma+1}\) of them. If \(\nu_0\) is the first index in this class, then \(\mathcal Q_P^\sigma\) is contained in the set that is left before the choice of \(\mathcal V_{\nu_0}\), so every slab of width \(C_s2^{-w_{i-1}}\) contains at most the mass \(\mu_{\nu_0}\le2^{-\sigma}m_P\) of \(\mathcal Q_P^\sigma\). So \(\mathcal Q_P^\sigma\) has the properties in (T2).

*Heights.* Let \(F_P^\sigma=\sum_{Q\in\mathcal Q_P^\sigma}G_Q'\). For \(k\in\mathbb Z\) let \(\mathcal T^{\sigma,k}(P)=\mathcal T_k(F_P^\sigma)\) (with \(m=m_P\)) if \(w_i\) is not old, and \(\mathcal T^{\sigma,k}(P)=\mathcal T_k(F_P^\sigma)\cap\mathcal T(P)\) if \(w_i\) is old, where \(\mathcal T(P)=\emptyset\) for \(P\notin\mathcal A_{w_i}\). (If \(F^\sigma_P=0\) all these sets are empty.) They are finite by Lemma 3.1(c). Let \(G_P^{\sigma,k}=\sum_{T\in\mathcal T^{\sigma,k}(P)}F^\sigma_P\eta_T\). Then
\[
\mathcal L_{i-1}\big((G'_Q)_Q\big)=\sum_{\sigma\ge0}\sum_{k\in\mathbb Z}\mathcal L_i\big((G_P^{\sigma,k})_P\big).
\]
We have \(h_T(F_P^\sigma)\le\sup|F_P^\sigma|^2\le2^{dJ}m_P\) by (4.4), so \(G_P^{\sigma,k}=0\) for \(k>dJ\). Let \(C_2=C_2(n)\) be large. By (4.5) and Lemma 3.1(a) the contribution of the pairs with \(\sigma\le C_2J\), \(k<-C_2J\) is at most \((C_2J+1)\sum_{k<-C_2J}\sum_P(C2^km_P)^{1/2}\le C C_2J2^{dJ/2-C_2J/2}\).
If \(Q\in\mathcal Q_P^\sigma\) with \(\sigma>C_2J\), then \(m_Q\le2^{-C_2J}\), so by (4.5) and (4.4) the contribution of all pairs with \(\sigma>C_2J\) is at most \(\sum_Q2^{dJ/2}2^{-C_2J/2}\le2^{3dJ/2-C_2J/2}\). Both together are at most \(2^{-J}\le\frac14\beta_{i-1}\). At most \(\frac12(C_1J)^2\) pairs remain. So for every \(X\in X^{i-1}\) there is one of them with
\(|\mathcal L_i((G_P^{\sigma,k})_P)(X)|>(C_1J)^{-2}\beta_{i-1}=:\beta_i\), and there is a pair \((\sigma,k)\) for which this holds on a set \(X^i\subset X^{i-1}\) with \(|X^i|\ge(C_1J)^{-2}|X^{i-1}|\). For this pair we put
\[
\sigma'(w_{i-1})=\sigma,\quad\mathcal A'_{w_{i-1}}=\bigcup_P\mathcal Q_P^\sigma,\quad k'(w_i)=k,\quad\mathcal A^i=\{P:\mathcal T^{\sigma,k}(P)\ne\emptyset\},\quad\mathcal T'(P)=\mathcal T^{\sigma,k}(P),\quad G'_P=G_P^{\sigma,k}.
\]
(4.4) holds for the new functions, by Lemma 3.1(a) and since \(|G'_P|\le|F_P^\sigma|\le\sum_{Q\subset P}|G'_Q|\). This ends step \(i\).

After the step \(r\) we have a tree \(\mathfrak T'\) on \(\mathcal G'\), if we take \(\mathcal A'_0=\mathcal A^r\) and keep everything at the levels \(>z\). \(\mathcal A^r\) is not empty, because \(|X^r|>0\). (i), (ii) and the bounds for \(G'_{top}\) and \(X'=X^r\) are clear. \(\square\)

**4.4 Admissible trees.** A tree on \(\mathcal G\) is called *admissible* if \(\#\mathcal G\le(\log(3+J))^3\) and if there is a measurable set \(\mathsf X_0\subset\mathsf X\) with
\[
|G_{top}|>2^{-\varepsilon k_0}\alpha\ \text{ on }\mathsf X_0,\qquad|\mathsf X_0|\ge2^{-\varepsilon k_0}|\mathsf X| .
\]
For \(y\in\mathcal G\), \(y<J\), let \(h(y)=k(y)-k(y^+)\), \(h^\pm=\max(\pm h,0)\), and
\[
\ell(y)=\log_2\frac{e(y^+)}{e(y)}-(q_--1)h(y)^++L_0,\qquad\lambda(y)=\ell(y)+L_0+2h(y)^-+\varepsilon h(y)^+ .\tag{4.6}
\]
By Lemma 4.1 and (4.1) \(\ell(y)\ge0\) (if \(C_\sharp\) is large). \(\lambda(y)\) is called the *loss* of the cell \((y,y^+]\), and \(h(y)^+\) the *drop*. For \(y<z\) in \(\mathcal G\) let
\[
\lambda(y,z]=\sum_{w\in\mathcal G,\,y\le w<z}\lambda(w),\qquad D(y,z]=\sum_{w\in\mathcal G,\,y\le w<z}h(w)^+ .
\]
For \(P\in\mathcal A_y\) and \(z\ge y\) let the *lineage set* \(\mathcal A_z(P)\) be the set of the \(Q\in\mathcal A_z\) with \(Q\subset P\) such that for all \(w\in\mathcal G\cap(y,z)\) the cube of \(\mathcal D_w\) that contains \(Q\) belongs to \(\mathcal A_w\), and \(e_z(P)=\sum_{Q\in\mathcal A_z(P)}e(Q)\).

**Lemma 4.3.** *For every admissible tree, with constants \(C\) depending only on \(n,q_*\):*

*(a) \(|k(0)-k_0|\le C\varepsilon k_0\), and \(e(0)\ge2^{-(q_*-1)k_0-C\varepsilon k_0}E\).*

*(b) \(\sum_{y<J}\lambda(y)\le C\varepsilon k_0\). Moreover \(k(y)\ge k(z)-C\varepsilon k_0\) for \(y<z\) in \(\mathcal G\), and \(-C\varepsilon k_0\le k(y)\le(1+C\varepsilon)k_0\).*

*(c) For \(y<z\) in \(\mathcal G\) and \(P\in\mathcal A_y\): \(\ e(P)\le2^{-(q_*-1)(k(y)-k(z))+\lambda(y,z]}e_z(P)\), and \(e(y)\ge2^{-(q_*-1)(k(y)-k(z))-\lambda(y,z]}e(z)\).*

*(d) \(k(y)\le k(z)+d(z-y)+C\) for \(y<z\) in \(\mathcal G\). If \(P\in\mathcal A_y\), then \(|F_P|\le\sum_{Q\in\mathcal A_z(P)}|G_Q|\).*

*Proof.* (d) The last inequality follows from \(|G_Q|\le|F_Q|\) by induction. So \(|F_P|^2\le C2^{k(z)}\big(\sum_{Q\in\mathcal A_z(P)}m_Q^{1/2}\big)^2\le C2^{k(z)}2^{d(z-y)}m_P\), and \(2^{k(y)}m_P\le h_T(F_P)\le\sup|F_P|^2\) for \(T\in\mathcal T(P)\ne\emptyset\).

(a) On \(\mathsf X_0\), \(2^{-2\varepsilon k_0}\alpha^2<|G_{top}|^2\le C2^{k(0)}\), so \(k(0)\ge(1-3\varepsilon)k_0\). By (4.2) \(e(0)\ge c\|G_{top}\|_2^2\ge c2^{-2\varepsilon k_0}\alpha^2|\mathsf X_0|\ge c2^{-3\varepsilon k_0}\alpha^{2-2q_+}E\ge2^{-(q_*-1)k_0-5\varepsilon k_0}E\). On the other hand
Lemma 4.1 gives \(e(0)\le2^{L_0\#\mathcal G}2^{-(q_--1)(k(0)-k(J))}e(J)\), and \(k(J)=0\), \(e(J)\le E\), \(L_0\#\mathcal G\le\varepsilon k_0\) by (4.3). So \((q_--1)k(0)\le(q_*-1)k_0+6\varepsilon k_0\), hence \(k(0)\le(1+C\varepsilon)k_0\).

(b) \(\sum_yh(y)^+=k(0)+\sum_yh(y)^-\). Therefore
\[
\sum_y\ell(y)=\log_2\frac{e(J)}{e(0)}-(q_--1)\Big(k(0)+\sum_yh(y)^-\Big)+L_0(\#\mathcal G-1)\le C\varepsilon k_0-(q_--1)\sum_yh(y)^-,
\]
by (a). As \(\ell\ge0\), both \(\sum h^-\) and \(\sum\ell\) are \(\le C\varepsilon k_0\); then \(\varepsilon\sum h^+\le C\varepsilon k_0\), and \(L_0\#\mathcal G\le\varepsilon k_0\). The other statements follow from \(k(y)-k(z)\ge-\sum h^-\), \(k(J)=0\) and (a).

(c) By Lemma 4.1 \(e(P)\le2^{L_0-(q_--1)h(y)^+}\sum_{Q\in\mathcal A_{y^+},Q\subset P}e(Q)\). Iterating, \(e(P)\le2^se_z(P)\) with \(s=\sum_{y\le w<z}(L_0-(q_--1)h(w)^+)\). Since \(\sum h^+\ge k(y)-k(z)\) and \((q_*-q_-)(k(y)-k(z))\le\varepsilon\sum h^+\), we have \(s\le-(q_*-1)(k(y)-k(z))+\lambda(y,z]\). For the second statement,
\(\log_2\frac{e(z)}{e(y)}=\sum_w\big(\ell(w)-L_0+(q_--1)h(w)^+\big)\le(q_--1)(k(y)-k(z))+\sum_w\big(\ell(w)+(q_--1)h(w)^-\big)\) and \((q_--1)(k(y)-k(z))\le(q_*-1)(k(y)-k(z))+\varepsilon\sum_wh(w)^-\). \(\square\)

**Lemma 4.4.** *Let \(\mathfrak T,\mathfrak T'\) be admissible trees which are related as in Lemma 4.2(II). Then \(k'(y)\ge k(y)-C\varepsilon k_0\) for all \(y\in\mathcal G\).*

*Proof.* Let \(y<z\). By (ii) \(e'(y)\le2^{k'(y)-k(y)}e(y)\). Lemma 4.3(b),(c) for \(\mathfrak T\) gives \(e(y)\le2^{-(q_*-1)k(y)+C\varepsilon k_0}E\), and for \(\mathfrak T'\) it gives with (a) \(e'(y)\ge2^{(q_*-1)(k'(0)-k'(y))-C\varepsilon k_0}e'(0)\ge2^{-(q_*-1)k'(y)-C\varepsilon k_0}E\). Hence \(q_*(k(y)-k'(y))\le C\varepsilon k_0\). \(\square\)

**4.5 A tree without jumps.** Let \(0<\eta<\frac14\), \(0<\rho_0<\frac14\) be parameters (chosen in Section 12). \(C_\eta\), \(C_{\eta,\rho_0}\) are constants that may depend on them. A *special set* is a finite set \(\mathcal S\subset(0,J]\cap C_0\mathbb Z\) with \(J\in\mathcal S\). For \(p\in\mathcal S\) let \(w_0(p)=p\) and
\[
w_{l+1}(p)=\max\big(0,\ w_l(p)-\max(C_0,\ C_0\lfloor\eta(p-w_l(p))/C_0\rfloor)\big)
\]
until 0 is reached. Let \(\operatorname{seq}(p)=\{w_l(p)\}\), and \(\mathcal G(\mathcal S)=\bigcup_{p\in\mathcal S}\operatorname{seq}(p)\). As long as \(\eta(p-w_l)\ge C_0\), \(p-w_{l+1}\ge(1+\frac\eta2)(p-w_l)\) (or \(w_{l+1}=0\)). So \(\#\operatorname{seq}(p)\le C_\eta\log(3+J)\). Always
\[
w_l(p)-w_{l+1}(p)\le\max(C_0,\eta(p-w_l(p))).\tag{4.7}
\]
For \(y\in[0,J)\) let \(p^+(y)=\min\{p\in\mathcal S:p>y\}\), and let \(z(y)\) be the smallest element of \(\operatorname{seq}(p^+(y))\) which is larger than \(y\).

Let \(\mathfrak T\) be a tree on \(\mathcal G(\mathcal S)\). A *jump* is a pair \((y,z)\), \(y\in\mathcal G(\mathcal S)\), \(y<J\), \(z=z(y)\), with
\[
k(y)>\max(2k(z),\rho_0k_0).
\]

**Proposition 4.5.** *There are a special set \(\mathcal S\) with \(\#\mathcal S\le C_{\eta,\rho_0}\log(3+J)\) and an admissible tree on \(\mathcal G(\mathcal S)\) without jumps, provided that \(\varepsilon\le c\rho_0\) and \(C_\sharp\) is large enough, depending on \(\eta,\rho_0\).*

*Proof.* (1) *A jump of an admissible tree has length \(z-y\ge c\rho_0k_0>C_0\).* If \(k(z)\ge0\), then \(k(y)-k(z)>\frac12\rho_0k_0\), and this is also true for \(k(z)<0\). Use Lemma 4.3(d) and (4.3).

(2) *Construction.* Let \(\mathcal S_1=\{J\}\), and let \(\mathfrak T_1\) be the tree on \(\mathcal G(\mathcal S_1)\) given by Lemma 4.2(I) with \(\beta=\alpha\), \(X=\mathsf X\). Suppose that \(\mathcal S_i\), \(\mathfrak T_i\) are constructed. If \(\mathfrak T_i\) has no jump, we stop. Otherwise let \((y_i,z_i)\) be a jump for which \(z_i\) is as large as possible. Let \(p_i=p^+(y_i)\). Then \(z_i<p_i\), because \(z_i=p_i\) would imply \(y_i=p_i-C_0\) by (4.7) (all levels are multiples of \(C_0\)), against (1). So \(z_i\notin\mathcal S_i\).
Let \(\mathcal S_{i+1}=\mathcal S_i\cup\{z_i\}\). Then \(\mathcal G(\mathcal S_{i+1})\setminus\mathcal G(\mathcal S_i)\subset(0,z_i)\), and \(\mathfrak T_{i+1}\) is the tree which Lemma 4.2(II) gives for \(\mathfrak T=\mathfrak T_i\), \(z=z_i\), \(\mathcal G'=\mathcal G(\mathcal S_{i+1})\), with the set \(X\) obtained in the previous step. We write \(k_i(\cdot)\) for the heights of \(\mathfrak T_i\).

We carry out at most \(M=\lfloor(\log(3+J))^{3/2}\rfloor\) steps [editor, A 3]. Then all level sets have at most \((\log(3+J))^{3}\) elements (for large \(J\)), and the losses in all applications of Lemma 4.2 multiply to at most \((C_1J)^{2(\log(3+J))^{9/2}}\le2^{\varepsilon k_0}\), by (4.3). So all \(\mathfrak T_i\) are admissible, and Lemmas 4.3 and 4.4 hold for them with the same constants. The count in (4) applies to these steps and shows that there are at most \(C_{\eta,\rho_0}\log(3+J)\) of them. For large \(J\) this is smaller than \(M\); so the construction ends because there is no jump [editor, A 3].

(3) *Position of the next jump.* Let \((y,z)\) be a jump of \(\mathfrak T_{i+1}\). If \(y\ge z_i\), then \(y\in\mathcal G(\mathcal S_i)\), \(p^+(y)\) and \(z(y)\) are the same for \(\mathcal S_i\) and \(\mathcal S_{i+1}\), and the heights at \(y,z\) have not changed; so \((y,z)\) is a jump of \(\mathfrak T_i\) with \(z>z_i\), a contradiction. So \(y<z_i\), hence \(p^+(y)\le z_i\) and \(z\le z_i\). If \(z=z_i\), then \(p^+(y)=z_i\) and \(y=z_i-C_0\), against (1). Therefore \(z_{i+1}<z_i\). There are two cases.

(S) \(z_{i+1}>y_i\). Since \(\mathcal S_i\) has no elements in \((y_i,p_i)\), \(z_i\) is the only element of \(\mathcal S_{i+1}\) in \((y_i,z_i]\). Since \(p^+(y_{i+1})\ge z_{i+1}>y_i\), \(p^+(y_{i+1})=z_i\). By (4.7) and (1), \(z_{i+1}-y_{i+1}\le\eta(z_i-z_{i+1})\le\eta(z_i-y_i)\).

(D) \(z_{i+1}\le y_i\). Then by Lemmas 4.3(b) and 4.4
\(k_{i+1}(z_{i+1})\ge k_{i+1}(y_i)-C\varepsilon k_0\ge k_i(y_i)-C\varepsilon k_0\ge\max(2k_i(z_i),\rho_0k_0)-C\varepsilon k_0\).

(4) *Number of steps.* By (1), at most \(1+\log_{1/\eta}J\) consecutive steps are of the type (S). Let \(i_1=1\), and let \(i_2<i_3<\dots\) be the numbers \(i+1\) for the steps \(i\to i+1\) of type (D). Put \(\beta_r=k_{i_r}(z_{i_r})/k_0\). For \(i_r\le i<i_{r+1}\) we have \(z_i\le z_{i_r}\), and \(k_i(z_{i_r})=k_{i_r}(z_{i_r})\), because the heights at levels \(\ge z_{i'}\) do not change in the step \(i'\to i'+1\), and \(z_{i'}\le z_{i_r}\) for \(i'\ge i_r\). So \(k_i(z_i)\ge k_i(z_{i_r})-C\varepsilon k_0=(\beta_r-C\varepsilon)k_0\) by Lemma 4.3(b) for \(\mathfrak T_i\). Take \(i=i_{r+1}-1\) and use (D):
\[
\beta_{r+1}\ge\max(2\beta_r,\rho_0)-C\varepsilon .
\]
If \(C\varepsilon\le\frac14\rho_0\), then \(\beta_r\ge\frac34\rho_0\) for \(r\ge2\) and \(\beta_{r+1}\ge2\beta_r-\frac14\rho_0\ge\frac53\beta_r\). Since \(\beta_r\le1+C\varepsilon\), \(r\le C_{\rho_0}\). So there are at most \(C_{\rho_0}(2+\log_{1/\eta}J)\) steps. \(\square\)

**Lemma 4.6.** *Let \(\mathfrak T\) be the tree of Proposition 4.5. There are \(R_0=R_0(\eta)\) and \(\rho_1=2^{C/\eta}\rho_0\) with the following property. Let \(y\in\mathcal G=\mathcal G(\mathcal S)\), \(y<J\), \(r=p^+(y)-y\ge R_0\) and \(k(y)\ge\rho_1k_0\). Then for \(w\in\mathcal G\cap[y,y+\frac r2]\): \(\ k(w)\ge\frac12\rho_0k_0\) and \(w^+-w\le\eta r\).*

*Proof.* Let \(p=p^+(y)\), \(R_0=4C_0/\eta\). Let \(z_1<z_2<\dots<z_s\) be the elements of \(\operatorname{seq}(p)\) in \((y,y+\frac r2]\) and \(z_{s+1}\le p\) the next one. For \(z_{l}\) with \(p-z_l\ge\frac r2\) we have \(\eta(p-z_l)\ge C_0\); so \(p-z_{l-1}\ge(1+\frac\eta2)(p-z_l)\) for \(2\le l\le s\), hence \(s\le C/\eta\). There are no special points in \((y,p)\), so \(z(y)=z_1\) and \(z(z_l)=z_{l+1}\).
As there are no jumps, \(k(z_{l})\le\max(2k(z_{l+1}),\rho_0k_0)\) for \(0\le l\le s\), \(z_0=y\). If \(k(z_l)<\rho_0k_0\) for some \(l\le s+1\), we get \(k(y)\le2^l\rho_0k_0<2^{s+2}\rho_0k_0\), a contradiction if \(\rho_1=2^{C/\eta}\rho_0\). So \(k(z_l)\ge\rho_0k_0\) for all \(l\le s+1\). For \(w\in\mathcal G\cap[y,y+\frac r2]\) let \(l\) be minimal with \(w\le z_l\); by Lemma 4.3(b) \(k(w)\ge k(z_l)-C\varepsilon k_0\ge\frac12\rho_0k_0\). By (4.7) two neighbours \(w_{l+1}(p)<w_l(p)\) with \(w_l(p)>y\) have a distance \(\le\max(C_0,\eta r)=\eta r\), and \(\mathcal G\supset\operatorname{seq}(p)\). \(\square\)

From now on \(\mathfrak T\) is a tree as in Proposition 4.5 and \(\mathcal G=\mathcal G(\mathcal S)\).

## 5. Joint typicality of the square functions

For \(y<z\) in \(\mathcal G\) and \(P\in\mathcal A_y\) let
\[
S_z^2(P;X)=\sum_{Q\in\mathcal A_z(P)}|G_Q|^2*w_Q(X).
\]
By (4.4), 2.3(i),(iv) and the choice of \(C_0\)
\[
S_z^2(P;X)\le C2^{k(z)}m_P,\qquad S_z^2(P;X+Z)\le e^{\frac14|Z|_P^{1/2}}S_z^2(P;X).\tag{5.1}
\]
If \(y<w<z\), then \(\mathcal A_z(P)\) is the disjoint union of the sets \(\mathcal A_z(Q)\), \(Q\in\mathcal A_w(P)\), so \(S_z^2(P;\cdot)=\sum_{Q\in\mathcal A_w(P)}S_z^2(Q;\cdot)\) and \(e_z(P)=\sum_{Q\in\mathcal A_w(P)}e_z(Q)\).

The first inequality in (5.1) is an equality up to a small loss for most planks:

**Proposition 5.1.** *Let \(\theta_*=\frac14(q_*-1)\). For \(y<z\) in \(\mathcal G\), \(P\in\mathcal A_y\) and \(s\ge0\)*
\[
2^{k(y)}m_P|T|\,\#\{T\in\mathcal T(P):S_z^2(P;X_T)\le2^{-s}2^{k(z)}m_P\}\ \le\ 2^{-\theta_*s}\,2^{-(q_*-1)(k(y)-k(z))+\lambda(y,z]}\,e_z(P).
\]

*Proof.* Let \(q=q_-\), let \(C_3\ge1\) be the constant in the first inequality in (5.1), and \(s_0=-\log_2C_3\le0\). Fix \(z\). For \(y<z\) let \(\mathfrak B(y)\) be the smallest number such that for all \(P\in\mathcal A_y\) and all \(s\ge s_0\) the left-hand side is at most \(\mathfrak B(y)2^{-\theta_*s}e_z(P)\). (For \(s=s_0\) all \(T\in\mathcal T(P)\) are counted.) We prove, with \(b=y^+\),
\[
\mathfrak B(y)\le C\mathfrak D_q(b-y)2^{-(q-1)h(y)}\cdot\begin{cases}1&(b=z),\\ \mathfrak B(b)&(b<z).\end{cases}\tag{5.2}
\]
Iteration gives \(\mathfrak B(y)\le2^{\sum(L_0-(q_--1)h(w))}\) (sum over the \(w\in\mathcal G\) with \(y\le w<z\)), and \(-(q_--1)(k(y)-k(z))\le-(q_*-1)(k(y)-k(z))+\varepsilon\sum h(w)^+\). This is the claim.

*The case \(b=z\).* Here \(S_z^2(P;\cdot)\) is the function \(S^2\) of 2.7 for \(F_P=\sum_{Q\in\mathcal A_z,Q\subset P}G_Q\). After parabolic rescaling, (2.6) gives
\[
\int|F_P|^{2q}S_z(P;\cdot)^{-(2q-2)}\le\mathfrak D_q(z-y)\sum_Q\|G_Q\|_2^2\le C\mathfrak D_q(z-y)e_z(P).
\]
Let \(T\in\mathcal T(P)\), \(S_z^2(P;X_T)\le2^{-s}2^{k(z)}m_P\), and let \(Y_T,r_T,B_T\) be as in Lemma 3.1(b) (for \(H=F_P\)). On \(B_T\) we have \(|F_P|^2\ge\frac142^{k(y)}m_Pe^{4r_T^{1/2}}\) and, by (5.1), \(S_z^2(P;\cdot)\le Ce^{\frac14r_T^{1/2}}2^{-s}2^{k(z)}m_P\). Hence on \(B_T\)
\[
|F_P|^{2q}S_z(P;\cdot)^{-(2q-2)}\ge c\,2^{k(y)}m_P\,2^{(q-1)(k(y)-k(z)+s)}e^{r_T^{1/2}} .
\]
Multiply by \(e^{-r_T^{1/2}}1_{B_T}\), integrate, sum over the \(T\) in question, and use Lemma 3.1(b). We obtain (5.2), since \(\theta_*\le q-1\) and \(s\ge s_0\).

*The case \(b<z\).* Let \(P\in\mathcal A_y\), \(s\ge s_0\), \(I=\max(0,\lceil s\rceil)\). For \(Q\in\mathcal A_b\), \(Q\subset P\), divide \(\mathcal T(Q)\) into the sets
\[
\mathcal T^i(Q)=\{T':C_32^{-i-1}<2^{-k(z)}m_Q^{-1}S_z^2(Q;X_{T'})\le C_32^{-i}\}\ (0\le i<I),\qquad\mathcal T^I(Q)=\{T':2^{-k(z)}m_Q^{-1}S_z^2(Q;X_{T'})\le C_32^{-I}\}.
\]
Let \(G_Q^i=\sum_{T'\in\mathcal T^i(Q)}F_Q\eta_{T'}\), \(F_P^i=\sum_QG_Q^i\), \(S_{(i)}^2=\sum_Q|G_Q^i|^2*w_Q\). So \(F_P=\sum_{i=0}^IF_P^i\).

*Claim:* for \(i<I\)
\[
S_{(i)}^2\le C2^{i+k(b)-k(z)}S_z^2(P;\cdot).\tag{5.3}
\]
By Lemma 3.1(a), \(|G_Q^i|^2*w_Q(Y)\le C2^{k(b)}\sum_{T'\in\mathcal T^i(Q)}m_Qe^{-|Y-X_{T'}|_Q^{1/2}}\), because the convolution of \(e^{-2|\cdot|_Q^{1/2}}\) with \(w_Q\) is \(\le Ce^{-|\cdot|_Q^{1/2}}\). For \(T'\in\mathcal T^i(Q)\) the definition of \(\mathcal T^i(Q)\) and (5.1) for \(Q\) give
\(m_Q\le C2^{i-k(z)}S_z^2(Q;X_{T'})\le C2^{i-k(z)}e^{\frac14|Y-X_{T'}|_Q^{1/2}}S_z^2(Q;Y)\). The sum over \(T'\) of \(e^{-\frac34|Y-X_{T'}|_Q^{1/2}}\) is bounded, so \(|G_Q^i|^2*w_Q\le C2^{i+k(b)-k(z)}S_z^2(Q;\cdot)\). Sum over \(Q\).

Now let \(T\in\mathcal T(P)\) with \(S_z^2(P;X_T)\le2^{-s}2^{k(z)}m_P\). On \(B_T\) we have, by (5.3), (5.1) and \(S_{(i)}^2\le C2^{k(b)}m_P\), for all \(0\le i\le I\)
\[
S_{(i)}^2\le C2^{-(s-i)^+}e^{\frac14r_T^{1/2}}2^{k(b)}m_P .
\]
Let \(\varkappa>0\) be so small that \(q-1-2q\varkappa\ge2\theta_*\); this is possible since \(q-1\ge\frac34(q_*-1)\) by 4.1, for example with \(\varkappa=\frac1{16}(q_*-1)\) [editor, A 2]. As \(\sum_{i\le I}2^{-\varkappa(s-i)^+}\le C\), \(B_T\) is the union of the sets \(B_T^i=\{Y\in B_T:|F_P^i(Y)|\ge c2^{-\varkappa(s-i)^+}|F_P(Y)|\}\). On \(B_T^i\)
\[
|F_P^i|^{2q}S_{(i)}^{-(2q-2)}\ge c2^{(q-1-2q\varkappa)(s-i)^+}2^{k(y)}m_P2^{(q-1)(k(y)-k(b))}e^{r_T^{1/2}} .
\]
By (2.6) (after rescaling), Lemma 3.1(a) and the definition of \(\mathfrak B(b)\), used with \(2^{-s'}=C_32^{-i}\), i.e. \(s'=s_0+i\),
\[
\int|F_P^i|^{2q}S_{(i)}^{-(2q-2)}\le C\mathfrak D_q(b-y)\sum_Q2^{k(b)}m_Q|T'|\#\mathcal T^i(Q)\le C\mathfrak D_q(b-y)\mathfrak B(b)2^{-\theta_*i}e_z(P).
\]
As in the first case, \(2^{k(y)}m_P\sum_T|B_T^i|\le C\mathfrak D_q(b-y)\mathfrak B(b)2^{-(q-1)h(y)}2^{-2\theta_*(s-i)^+-\theta_*i}e_z(P)\). Sum over \(0\le i\le I\); \(\sum_i2^{-2\theta_*(s-i)^+-\theta_*i}\le C2^{-\theta_*s}\). \(\square\)

The second fact is an upper bound for averages. For \(P\in\mathcal D_y\) we call \(\mathcal A_PX\) (see 2.2) the *\(P\)-coordinates* of \(X\).

**Lemma 5.2.** *Let \(y\le a\le b\) in \(\mathcal G\), \(P\in\mathcal A_y\), \(N=\#(\mathcal G\cap[a,b))\). We use \(P\)-coordinates. Let \(B'\subset\mathbb R^d\) be a ball of radius \(\rho\ge2^{b-y}\), and let \(X_Q=(x_Q,t_Q)\in\mathbb R^n\), \(Q\in\mathcal A_a(P)\), be arbitrary. Then*
\[
\frac1{|B'|}\int_{B'}\sum_{Q\in\mathcal A_a(P)}|G_Q(x+x_Q,t_Q)|^2dx\le C^{N+1}2^{k(b)}m_P .\tag{5.4}
\]
*If \(a<b\), this holds also with \(F_Q\) in place of \(G_Q\). Consequently, for every \(t\): \(\ \frac1{|B'|}\int_{B'}S_a^2(P;(x,t))\,dx\le C^{N+1}2^{k(b)}m_P\).*

*Proof.* We may assume \(y=0\) (rescaling). Let \(\zeta(x)=\psi((x-x_{B'})/2\rho)\) with \(\psi\) from Lemma 2.1(c) on \(\mathbb R^d\), so \(|\zeta|\ge1\) on \(B'\). Let \(w\in\mathcal G\), \(a\le w<b\), \(Q_1\in\mathcal A_w(P)\). Then \(|G_{Q_1}|\le|F_{Q_1}|\), \(F_{Q_1}=\sum G_{Q_2}\) with \(Q_2\in\mathcal A_{w^+}\), \(Q_2\subset Q_1\), and for every \((x_0,t_0)\) the functions \(\zeta(x)G_{Q_2}(x+x_0,t_0)\) of \(x\) have Fourier supports in balls of radius \(C2^{-w^+}\) with centres \(c_{Q_2}\), since \(\rho\ge2^b\ge2^{w^+}\). So
\[
\int|\zeta(x)|^2|G_{Q_1}(x+x_0,t_0)|^2dx\le C\sum_{Q_2}\int|\zeta(x)|^2|G_{Q_2}(x+x_0,t_0)|^2dx .
\]
Start with \(Q_1=Q\in\mathcal A_a(P)\), \((x_0,t_0)=X_Q\), and iterate with the same \(X_Q\) up to the level \(b\). (For \(F_Q\) in place of \(G_Q\) omit \(|G_Q|\le|F_Q|\) in the first step.) By (4.4) the left-hand side of (5.4), multiplied by \(|B'|\), is at most \(C^N\sum_{Q}\sum_{Q'\in\mathcal A_b(Q)}\int|\zeta|^2C2^{k(b)}m_{Q'}\le C^{N+1}2^{k(b)}m_P|B'|\).
For the last statement let \(w^0(x',t')=2^{-a(d+2)}e^{-(2^{-a}|x'|+2^{-2a}|t'|)^{1/2}}\). Then \(w_Q(x'-2t'c_Q,t')=w^0(x',t')\), so
\(S_a^2(P;(x,t))=\int w^0(x',t')\sum_Q|G_Q(x-x'+2t'c_Q,t-t')|^2dx'dt'\). Use (5.4) for fixed \((x',t')\). \(\square\)

## 6. Slabs

This is the only section in which the theorem in dimension \(n-1\) is used. Let
\[
1<\mathsf q'<q(n-1),\qquad\kappa'=\max(\mathsf q'-1,\tfrac12),\qquad\kappa=\frac{\mathsf q'-q_*}{\kappa'} .
\]
\(\mathsf q'\) is fixed in Section 12, and \(\mathsf q'>q_*\). Note \(\mathsf q'<2\). By (H) there is a quasi-polylogarithmic function \(\mathfrak D'_{\mathsf q'}(j)\) such that in \(\mathbb R^{n-1}\)
\[
\Big\|\sum g_\theta\Big\|_{2\mathsf q'}^{2\mathsf q'}\le\mathfrak D'_{\mathsf q'}(j)\Big(\sum\|g_\theta\|_{2\mathsf q'}^2\Big)^{\mathsf q'}\tag{6.1}
\]
for all \(j\)-families with the constant \(A(n)\) that occurs in 6.1.

**6.1 The inequality for one slab.** Let \(j\ge0\), let \(\mathcal V\subset\mathcal D_j\) be a set of cubes in a slab \(\{|\xi\cdot e-s|\le C_s2^{-j}\}\), and let \(G_Q\), \(Q\in\mathcal V\), be Schwartz functions with \(\operatorname{supp}\hat G_Q\subset\Theta_{A_*}(Q)\), \(|G_Q|^2\le Hm_Q\). Then
\[
\Big\|\sum_{Q\in\mathcal V}G_Q\Big\|_{2\mathsf q'}^{2\mathsf q'}\le C\mathfrak D'_{\mathsf q'}(j)\Big(H\sum_{Q\in\mathcal V}m_Q\Big)^{\mathsf q'-1}\sum_{Q\in\mathcal V}\|G_Q\|_2^2 .\tag{6.2}
\]
*Proof.* Write \(\xi=\xi_1e+\xi''\), \(\xi''\perp e\), and \(x=x_1e+x''\). On the Fourier support of \(G_Q\) we have \(\xi_1=s+\varrho\) with \(|\varrho|\le C2^{-j}\), and with \(\eta'=\eta-2s\varrho-s^2\)
\[
|\eta'-|\xi''|^2|\le|\eta-|\xi|^2|+\varrho^2\le C2^{-2j},\qquad x\cdot\xi+t\eta=(sx_1+s^2t)+\varrho(x_1+2st)+x''\cdot\xi''+t\eta' .
\]
So for fixed \(z=x_1+2st\) the function \(e^{-i(sx_1+s^2t)}G_Q\) of \((x'',t)\in\mathbb R^{n-1}\) has its Fourier support in \(\{|\xi''-c_Q''|\le C2^{-j},|\eta'-|\xi''|^2|\le C2^{-2j}\}\). (For almost every \(z\), or for every \(z\), since the functions are Schwartz functions.) Every ball of radius \(2^{-j}\) in \(e^\perp\) contains at most \(C\) of the points \(c_Q''\), \(Q\in\mathcal V\), so after a division into \(C\) classes and Galilean transformations (6.1) can be used for every \(z\). Integrate over \(z\) and use Minkowski's inequality:
\(\|\sum G_Q\|_{2\mathsf q'}^{2\mathsf q'}\le C\mathfrak D'_{\mathsf q'}(j)(\sum\|G_Q\|_{2\mathsf q'}^2)^{\mathsf q'}\). Finally \(\|G_Q\|_{2\mathsf q'}^2\le((Hm_Q)^{\mathsf q'-1}\|G_Q\|_2^2)^{1/\mathsf q'}\), and Hölder's inequality gives (6.2). \(\square\) With a loss \(R^\epsilon\) lower-dimensional decoupling for frequencies in a slab is known; see 13.3 [editor, A 4].

**Proposition 6.1.** *Let \(y\in\mathcal G\), \(y<J\), \(b=y^+\), \(P\in\mathcal A_y\). Then*
\[
e(P)\le2^{L_0}\,2^{\kappa'\sigma(b)}\,2^{-(\mathsf q'-1)h(y)}\sum_{Q\in\mathcal A_b,\,Q\subset P}e(Q).
\]
*Proof.* After rescaling let \(P=[0,1)^d\); the cubes \(Q\) then belong to \(\mathcal D_j\), \(j=b-y\). Let \(m=m_P\), \(k=k(b)\), \(\sigma=\sigma(b)\), \(F=F_P=\sum_QG_Q\), \(|G_Q|^2\le C2^km_Q\), \(\mathsf E=\sum_Q\|G_Q\|_2^2\le C\sum e(Q)\). By Lemma 3.1(c) it suffices to show for all \(\lambda>0\)
\[
|\{|F|^2>\lambda m\}|\le CJ^{C}\mathfrak D'_{\mathsf q'}(j)\,2^{\kappa'\sigma}\lambda^{-\mathsf q'}2^{k(\mathsf q'-1)}m^{-1}\mathsf E .\tag{6.3}
\]
By (T2) the set of the \(Q\) is the union of disjoint sets \(\mathcal V_1,\dots,\mathcal V_N\), \(N\le2^{\sigma+1}\), with masses \(m_\nu\le2^{-\sigma}m\le2N^{-1}m\), \(\mathcal V_\nu\) contained in a slab with the normal \(e_\nu\) and width \(C_s2^{-j}\). Let \(\Gamma_\nu=\sum_{Q\in\mathcal V_\nu}G_Q\) and \(\mathsf E_\nu=\sum_{Q\in\mathcal V_\nu}\|G_Q\|_2^2\).

*Majorants.* The frequencies of \(\Gamma_\nu\) satisfy \(|\xi\cdot e_\nu-s_\nu|\le C2^{-j}\). So, with a fast function on \(\mathbb R\), \(|\Gamma_\nu|\le M_\nu\), where
\[
M_\nu(x,t)=C\int_{\mathbb R}|\Gamma_\nu(x-ue_\nu,t)|\,2^{-j}e^{-(2^{-j}|u|)^{1/2}}du .
\]
\(M_\nu(x+ue_\nu,t)\le e^{(2^{-j}|u|)^{1/2}}M_\nu(x,t)\) and \(\|M_\nu\|_{2\mathsf q'}\le C\|\Gamma_\nu\|_{2\mathsf q'}\).

*Orthogonality in the direction \(e_\nu\).* Divide the set of all \(Q\) into sets \(\mathcal V\) according to the interval of length \(2^{-j}\) (of a partition of \(\mathbb R\)) that contains \(c_Q\cdot e_\nu\), and let \(F_{\mathcal V}=\sum_{Q\in\mathcal V}G_Q\). On an interval \(I\) of length \(2^j\) on a line parallel to \(e_\nu\) the function \(M_\nu\) is constant up to a factor \(C\). Multiply \(F\) by \(\psi(2^{-j}(u-u_I))\), \(\psi\) from Lemma 2.1(c) on \(\mathbb R\).
Because of the bounded overlap of the Fourier supports in the direction \(e_\nu\), and as \(\psi\) is fast, summing over the intervals \(I\) and integrating over the lines and \(t\) we get
\[
\int|F|^2M_\nu^{2\mathsf q'-2}\le C\sum_{\mathcal V}\int|F_{\mathcal V}|^2M_\nu^{2\mathsf q'-2}\le C\sum_{\mathcal V}\|F_{\mathcal V}\|_{2\mathsf q'}^2\,\|\Gamma_\nu\|_{2\mathsf q'}^{2\mathsf q'-2}.
\]
By (6.2) for \(\mathcal V\) and Hölder's inequality \(\sum_{\mathcal V}\|F_{\mathcal V}\|_{2\mathsf q'}^2\le(C\mathfrak D')^{1/\mathsf q'}(2^km)^{(\mathsf q'-1)/\mathsf q'}\mathsf E^{1/\mathsf q'}\), \(\mathfrak D'=\mathfrak D'_{\mathsf q'}(j)\).
By (6.2) for \(\mathcal V_\nu\), \(\|\Gamma_\nu\|_{2\mathsf q'}^{2\mathsf q'}\le C\mathfrak D'(2^kN^{-1}m)^{\mathsf q'-1}\mathsf E_\nu\), and \(\sum_\nu\mathsf E_\nu^{(\mathsf q'-1)/\mathsf q'}\le N^{1/\mathsf q'}\mathsf E^{(\mathsf q'-1)/\mathsf q'}\). Since \(\frac1{\mathsf q'}-\frac{(\mathsf q'-1)^2}{\mathsf q'}=2-\mathsf q'\), we obtain
\[
\sum_{\nu=1}^N\int|F|^2M_\nu^{2\mathsf q'-2}\le C\mathfrak D'N^{2-\mathsf q'}(2^km)^{\mathsf q'-1}\mathsf E,\qquad\sum_{\nu=1}^N\int M_\nu^{2\mathsf q'}\le C\mathfrak D'N^{1-\mathsf q'}(2^km)^{\mathsf q'-1}\mathsf E .\tag{6.4}
\]
*Level sets.* Let \(|F(X)|^2>\lambda m\) and \(c'=(2+\log_2N)^{-1}\). There is a power \(N'\) of 2, \(1\le N'\le N\), such that \(M_\nu(X)\ge c'(\lambda m)^{1/2}/N'\) for at least \(N'\) indices \(\nu\). Otherwise, for the decreasing rearrangement \(M_{(1)}\ge M_{(2)}\ge\dots\) we have \(M_{(r)}<c'(\lambda m)^{1/2}2^{-i}\) for \(2^i\le r<2^{i+1}\), and \(|F|\le\sum_rM_{(r)}\le c'(1+\log_2N)(\lambda m)^{1/2}\), a contradiction.
Let \(\mathsf X_{N'}\) be the set of the \(X\) for which \(N'\) is possible. On it \(\sum_\nu M_\nu^{2\mathsf q'-2}\ge c'^{2}N'^{3-2\mathsf q'}(\lambda m)^{\mathsf q'-1}\) and \(\sum_\nu M_\nu^{2\mathsf q'}\ge c'^{4}N'^{1-2\mathsf q'}(\lambda m)^{\mathsf q'}\) (recall \(\mathsf q'<2\)). By (6.4)
\[
(\lambda m)^{\mathsf q'}|\mathsf X_{N'}|\le CJ^4\mathfrak D'\min\big(N'^{2\mathsf q'-3}N^{2-\mathsf q'},\,N'^{2\mathsf q'-1}N^{1-\mathsf q'}\big)(2^km)^{\mathsf q'-1}\mathsf E .
\]
If \(\mathsf q'\ge\frac32\), the first number is at most \(N^{\mathsf q'-1}\). If \(\mathsf q'<\frac32\), use the first number for \(N'\ge N^{1/2}\) and the second one for \(N'\le N^{1/2}\); both are \(\le N^{1/2}\). So the minimum is at most \(N^{\kappa'}\). There are at most \(CJ\) values of \(N'\) (we may assume \(N\le2^{dJ}\)), and \(N\le2^{\sigma+1}\). This proves (6.3). \(\square\)

Section 4 of `AUDIT-SMALL-LOSS-A.md` contains second derivations of this proposition, without level sets and without the factor \(J^C\) in (6.3), and of the number of steps in Proposition 4.5 [editor].

**Corollary 6.2.** *(a) \(\sigma(y^+)\ge\kappa h(y)^+-C\lambda(y)\) for \(y\in\mathcal G\), \(y<J\). (b) Let \(y<z\) in \(\mathcal G\), \(P\in\mathcal A_y\), and let \(\mathrm V\) be a slab of width \(C_s2^{-z}\). Then*
\[
\sum\{m_Q:\ Q\in\mathcal A_z(P),\ Q\text{ in }\mathrm V\}\le2^{-\kappa D(y,z]+C\lambda(y,z]}m_P .\tag{6.5}
\]
*Here \(C\) depends on \(n,q_*,\mathsf q'\).*

*Proof.* (a) Let \(h(y)>0\). Sum Proposition 6.1 over \(P\in\mathcal A_y\) and compare with Lemma 4.3(c): \(-(q_*-1)h(y)-\lambda(y)\le L_0+\kappa'\sigma(y^+)-(\mathsf q'-1)h(y)\). (b) Let \(\mathrm V=\{|\xi\cdot e-s|\le C_s2^{-z}\}\) and \(\mathrm V_w=\{|\xi\cdot e-s|\le C_s2^{-w}\}\). If \(Q'\in\mathcal D_{w^+}\) is in \(\mathrm V_{w^+}\), then the cube of \(\mathcal D_w\) that contains it is in \(\mathrm V_w\), because \(C_s2^{-w^+}+\sqrt d2^{-w}\le C_s2^{-w}\) (\(C_s=2\sqrt d\), \(w^+\ge w+1\)). Let \(\mathsf m_w\) be the mass of the \(Q\in\mathcal A_w(P)\) in \(\mathrm V_w\).
By (T2) \(\mathsf m_{w^+}\le2^{-\sigma(w^+)}\mathsf m_w\) for \(y\le w<z\), \(\mathsf m_y\le m_P\). So \(\mathsf m_z\le2^{-\sum\sigma(w^+)}m_P\), and (a) gives (6.5). \(\square\)

## 7. The number of balls

In this section \(y<a\) are levels of \(\mathcal G\) and \(P\in\mathcal A_y\). For \(b\in\mathcal G\), \(b\ge a\), let
\[
\mu_b(P)=\frac1{m_P}\max_{\mathrm V}\sum\{m_Q:\ Q\in\mathcal A_b(P),\ Q\text{ in }\mathrm V\},
\]
where \(\mathrm V\) runs over the slabs of width \(C_s2^{-b}\). The proof of Corollary 6.2(b) shows that \(\mu_b(P)\) is non-increasing in \(b\).

**Proposition 7.1.** *There is \(C_4=C_4(n,q_*)\) such that the following holds. Let \(z\in\mathcal G\), \(z>a\), \(N=\#(\mathcal G\cap[a,z))\), \(0<\beta\le1\), and \(C_4^{N+1}2^{k(z)}\le\beta2^{k(a)}\). Let \(Y\subset\mathbb R^n\) be a measurable set with \(S_a^2(P;X)\ge\beta2^{k(a)}m_P\) for \(X\in Y\). Then*
\[
|Y|\le2^{L_0+CN}\beta^{-2}\,\frac{\mu_a(P)}{2^{2k(a)}m_P}\max_{b\in\mathcal G,\,a\le b<z}2^{k(b)-(q_--1)h(b)}e_{b^+}(P).
\]

*Proof.* All statements are invariant under the rescaling 2.2 (volumes and energies are multiplied by the same factor). So we assume that \(P=[0,1)^d\) *in this proof*; the cubes \(Q\in\mathcal A_b(P)\) then belong to \(\mathcal D_j\), \(j=b-y\).

**7.1 Notation.** For \(\rho>0\) let \(p_\rho(x)=c_d\rho(\rho^2+|x|^2)^{-(d+1)/2}\) be the Poisson kernel on \(\mathbb R^d\), and let \(P_\rho g(x,t)=\int p_\rho(x-x')g(x',t)dx'\) (only in the variable \(x\)). We use: \(P_\rho P_{\rho'}=P_{\rho+\rho'}\), \(p_{2\rho}\le2p_\rho\), \(|\nabla p_\rho|\le C\rho^{-1}p_\rho\), \(p_\rho(x+z)\le C(1+|z|/\rho)^{d+1}p_\rho(x)\). For \(Q\in\mathcal D_j\) let \(e_Q=(-2c_Q,1)\in\mathbb R^n\),
\[
\mathcal W_Qg(X)=\int_{\mathbb R}\kappa_j(r)\,(P_{2^j}g)(X-re_Q)\,dr,\qquad\kappa_j(r)=2^{-2j}e^{-\frac12(2^{-2j}|r|)^{1/2}}.
\]
Since \((a'+b')^{1/2}\ge\frac1{\sqrt2}(a'^{1/2}+b'^{1/2})\), \(g*w_Q\le C\mathcal W_Qg\) for \(g\ge0\). For \(b\in\mathcal G\), \(b\ge a\) put \(Z_b=\sum_{Q\in\mathcal A_b(P)}\mathcal W_Q|G_Q|^2\). So \(S_a^2(P;\cdot)\le CZ_a\), and by (4.4) \(Z_b\le C2^{k(b)}m_P\).

**Lemma 7.2.** *Let \(b\in\mathcal G\), \(a\le b<J\). There is a function \(\Xi_b\ge0\) with \(Z_b\le\Xi_b+C_5Z_{b^+}\) and*
\[
\|\Xi_b\|_2^2\le2^{L_0}\mu_b(P)\,m_P\,2^{k(b)-(q_--1)h(b)}e_{b^+}(P).
\]
*Proof of Proposition 7.1 from Lemma 7.2.* Iterating, \(S_a^2(P;\cdot)\le C\sum_{a\le b<z}C_5^{N}\Xi_b+C^{N+1}2^{k(z)}m_P\). If \(C_4\) is large, the last term is \(\le\frac12\beta2^{k(a)}m_P\), so on \(Y\) one of the \(N\) functions \(\Xi_b\) is \(\ge C^{-N}\beta2^{k(a)}m_P\). Use Chebyshev's inequality in \(L^2\) and \(\mu_b(P)\le\mu_a(P)\). \(\square\)

**7.2 Free solutions.** Let \(j=b-y\), \(j_+=b^+-y\), \(q=q_-\), and let \(Q\in\mathcal A_b(P)\), \(F_Q=\sum_{Q'}G_{Q'}\) with \(Q'\in\mathcal A_{b^+}\), \(Q'\subset Q\). For \(s\in\mathbb R\) let \(U(s)\) be the operator on functions of \(x\) with the symbol \(e^{is|\xi|^2}\), and for a Schwartz function \(H\) on \(\mathbb R^n\) let
\[
H_{(s)}(\cdot,t)=U(t-s)H(\cdot,s).
\]
For fixed \(s\) this is a solution of \(\partial_tf=-i\Delta f\) that coincides with \(H\) at the time \(s\). Let \(\hat H\) be supported in \(\{|\eta-|\xi|^2|\le C2^{-2j_+}\}\), as it is the case for \(F_Q\) and \(G_{Q'}\). For fixed \((x,t)\) the function
\[
s\mapsto H_{(s)}(x,t)=c\int\hat H(\xi,\eta)e^{i(x\cdot\xi+t|\xi|^2+s(\eta-|\xi|^2))}d\xi d\eta
\]
has its frequencies in \([-C2^{-2j_+},C2^{-2j_+}]\), and its value at \(s=t\) is \(H(x,t)\). So for every \(K\)
\[
|H(x,t)|^2\le C_K\int_{\mathbb R}|H_{(s)}(x,t)|^2\,2^{-2j_+}e^{-K(2^{-2j_+}|t-s|)^{1/2}}ds .\tag{7.1}
\]
Divide \(\mathbb R\) into intervals \(I\) of length \(2^{2j_+}\) with centres \(t_I\), and let \(\chi_I\ge0\) be smooth functions with support in the interval \(2I\) with the same centre and twice the length, \(\sum_I\chi_I=1\), \(|\chi_I'|\le C2^{-2j_+}\). With a large constant \(K\) (fixed below) let \(\bar\kappa(r)=2^{-2j_+}e^{-K(2^{-2j_+}|r|)^{1/2}}\) and
\[
v_Q^I(x,t)=\int_{\mathbb R}|(F_Q)_{(s)}(x,t)|^2\,\bar\kappa(t_I-s)\,ds .
\]
By (7.1), and since \(|t_I-s|^{1/2}\le|t-s|^{1/2}+|t-t_I|^{1/2}\), \(|F_Q|^2\le Cv^I_Q\) for \(t\in2I\).

(a) *Local constancy.* \(P_\rho v_Q^I\ge cv_Q^I\) for \(\rho=2^j\), because for every \(s,t\) the function \((F_Q)_{(s)}(\cdot,t)\) of \(x\) has its frequencies in a ball of radius \(C2^{-j}\).

(b) *Conservation law.* For \(\rho\ge2^j\), with \(D_Q=e_Q\cdot\nabla_{x,t}=\partial_t-2c_Q\cdot\nabla_x\),
\[
|D_QP_\rho v_Q^I|\le C(2^j\rho)^{-1}P_\rho v_Q^I .\tag{7.2}
\]
It suffices to prove this for \(|f|^2\) in place of \(v_Q^I\), \(f=(F_Q)_{(s)}\). As \(\partial_tf=-i\Delta f\), \(\partial_t|f|^2=2\operatorname{div}\operatorname{Im}(\bar f\nabla f)\), hence \(D_Q|f|^2=2\operatorname{div}\operatorname{Im}(\bar f(\nabla-ic_Q)f)\). The frequencies of \(f(\cdot,t)\) are in a ball of radius \(C2^{-j}\) with centre \(c_Q\). So \(|(\nabla-ic_Q)f|\le C2^{-j}p_{2^j}*|f|\), and
\[
|D_QP_\rho|f|^2|\le C\rho^{-1}p_\rho*\big(|f|\,2^{-j}\,p_{2^j}*|f|\big)\le C\rho^{-1}2^{-j}\,p_\rho*\big(|f|^2+p_{2^j}*|f|^2\big)\le C\rho^{-1}2^{-j}P_\rho|f|^2 .
\]
(c) *The next level.* For \(t\in2I\), \(\rho=2^{j_+}\)
\[
P_\rho v_Q^I(x,t)\le C\sum_{Q'}\int_{\mathbb R}2^{-2j_+}e^{-4(2^{-2j_+}|r|)^{1/2}}\big(P_{2\rho}|G_{Q'}|^2\big)\big((x,t)-re_{Q'}\big)dr .\tag{7.3}
\]
*Proof.* For fixed \(s,t\) the functions \(f_{Q'}=(G_{Q'})_{(s)}(\cdot,t)\) have their frequencies in balls of radius \(C2^{-j_+}\) about \(c_{Q'}\), and \(p_\rho\) is constant up to a factor \(C\) on cubes of side \(\rho\) and grows or decays polynomially. Decomposing \(\mathbb R^d\) into cubes of side \(\rho\) and using the functions of Lemma 2.1(c), \(P_\rho|\sum f_{Q'}|^2\le C\sum P_\rho|f_{Q'}|^2\).
On functions with frequencies in the ball of radius \(C2^{-j_+}\) about \(c_{Q'}\) the operator \(U(r)\) is, up to factors of modulus 1, the composition of the translation \(g\mapsto g(\cdot+2rc_{Q'})\) and the convolution with a kernel \(2^{-j_+d}\int\chi(\zeta)e^{i(2^{-j_+}x\cdot\zeta+2^{-2j_+}r|\zeta|^2)}d\zeta\), \(\chi\in C_c^\infty\). Integration by parts shows that it is
\(\le C(1+2^{-2j_+}|r|)^{d+1}p_\rho(x)\) in absolute value. So \(|f_{Q'}(x)|^2\le C(1+2^{-2j_+}|t-s|)^{2d+2}(P_\rho|G_{Q'}|^2)(x+2(t-s)c_{Q'},s)\). Note that \((x+2rc_{Q'},t-r)=(x,t)-re_{Q'}\) with \(r=t-s\). Since \(|t-t_I|\le2^{2j_+}\), the claim follows if \(K\) is large enough. \(\square\)

**7.3 Decomposition.** Let \(H=C2^{k(b)}\), with \(C\) such that \(|G_Q|^2\le Hm_Q\) (see (4.4)), and \(\Psi(\lambda)=\frac{H\lambda}{H+\lambda}\). This is an increasing concave function on \([0,\infty)\) with \(\frac12\min(H,\lambda)\le\Psi(\lambda)\le\min(H,\lambda)\) and \(0\le\lambda\Psi'(\lambda)\le\Psi(\lambda)\). For \(\rho_i=2^{j+i}\), \(0\le i\le i_1=j_+-j\), let
\[
u_{i}=u^I_{i,Q}=\Psi\big(m_Q^{-1}P_{\rho_i}v_Q^I\big),\qquad U_{i,Q}=\sum_I\chi_Iu^I_{i,Q}.
\]
For \(t\in2I\) we have \(m_Q^{-1}|G_Q|^2\le\min(H,m_Q^{-1}|F_Q|^2)\le\min(H,Cm_Q^{-1}P_{\rho_0}v_Q^I)\le Cu_{0,Q}^I\), by (a). So \(m_Q^{-1}|G_Q|^2\le CU_{0,Q}\). Since \(P_{\rho_{i+1}}=P_{\rho_i}P_{\rho_i}\) and \(\Psi\) is concave, Jensen's inequality gives \(P_{\rho_i}u_i\le u_{i+1}\). Hence \(u_i\le u_{i+1}+(1-P_{\rho_i})u_i\), and as \(P_\rho\) commutes with the multiplication by functions of \(t\),
\[
m_Q^{-1}|G_Q|^2\le C\,U_{i_1,Q}+C\sum_{0\le i<i_1}(1-P_{\rho_i})U_{i,Q} .
\]
Apply \(m_Q\mathcal W_Q\) and sum over \(Q\in\mathcal A_b(P)\):
\[
Z_b\le C\sum_Qm_Q\mathcal W_QU_{i_1,Q}+\Xi_b,\qquad\Xi_b=C\Big|\sum_{0\le i<i_1}\sum_Qm_Q\mathcal W_Q(1-P_{\rho_i})U_{i,Q}\Big| .
\]
*The first sum.* \(m_QU_{i_1,Q}\le\sum_I\chi_IP_{\rho}v_Q^I\) with \(\rho=2^{j_+}\); we use (7.3). It remains to see that for \(Q'\subset Q\), \(g\ge0\)
\[
\int\kappa_j(r')\int2^{-2j_+}e^{-4(2^{-2j_+}|r|)^{1/2}}(P_{2^j}P_{2\rho}g)(X-r'e_Q-re_{Q'})\,dr\,dr'\le C\,\mathcal W_{Q'}g(X).
\]
We have \(P_{2^j}P_{2\rho}g\le CP_\rho g\), and \(r'e_Q=r'e_{Q'}+(x',0)\) with \(|x'|\le C2^{-j}|r'|\), so replacing \(e_Q\) by \(e_{Q'}\) costs a factor \(C(1+2^{-j-j_+}|r'|)^{d+1}\le C(1+2^{-2j}|r'|)^{d+1}\). The convolution of \(\kappa_j(r')(1+2^{-2j}|r'|)^{d+1}\) with \(2^{-2j_+}e^{-4(2^{-2j_+}|r|)^{1/2}}\) is at most \(C\kappa_{j_+}\), because \(2^{-2j}\ge4^{C_0}2^{-2j_+}\).
So the first sum is \(\le C_5Z_{b^+}\).

**7.4 The \(L^2\) estimate.** Fix \(i<i_1\) and write \(\rho=\rho_i\), \(U_Q=U_{i,Q}\). By (7.2), \(\lambda\Psi'\le\Psi\), \(|\chi_I'|\le C2^{-2j_+}\) and \(2^j\rho\le2^{2j_+}\)
\[
\int\big(U_Q^2+(2^j\rho|D_QU_Q|)^2\big)dX\le C\sum_I\int_{t\in2I}\Psi\big(m_Q^{-1}P_\rho v_Q^I\big)^2dX=:C\mathsf N_Q .\tag{7.4}
\]
Let \((\omega,\tau)\) be the frequency variables. The operator \(\mathcal W_Q\) has a bounded symbol, \(1-P_\rho\) has the symbol \(1-e^{-\rho|\omega|}\in[0,\min(1,\rho|\omega|)]\), and \(D_Q\) has the symbol \(i(\tau-2c_Q\cdot\omega)\). By Cauchy-Schwarz the square of the Fourier transform of \(\sum_Qm_Q\mathcal W_Q(1-P_\rho)U_Q\) is at most
\[
C\ \Big[\sum_Q\frac{m_Q\min(1,\rho|\omega|)^2}{(1+2^j\rho|\tau-2c_Q\cdot\omega|)^2}\Big]\ \Big[\sum_Qm_Q(1+2^j\rho|\tau-2c_Q\cdot\omega|)^2|\hat U_Q(\omega,\tau)|^2\Big].
\]
Let \(\omega=|\omega|e\ne0\), \(A=\rho|\omega|\), \(s=\tau/2|\omega|\). Then \(2^j\rho|\tau-2c_Q\cdot\omega|=2A\,2^j|c_Q\cdot e-s|\). For \(l=0,1,2,\dots\) the \(Q\) with \(l\le2^j|c_Q\cdot e-s|<l+1\) lie in two slabs of width \(2^{-j}\), so their mass is \(\le2\mu_b(P)m_P\). The first bracket is therefore at most
\[
2\mu_b(P)m_P\min(1,A)^2\sum_{l\ge0}(1+2Al)^{-2}\le C\mu_b(P)m_P\min(1,A)^2(1+A^{-1})\le C\mu_b(P)m_P .
\]
By Plancherel's theorem and (7.4), \(\|\sum_Qm_Q\mathcal W_Q(1-P_\rho)U_Q\|_2^2\le C\mu_b(P)m_P\sum_Qm_Q\mathsf N_Q\).

*The numbers \(\mathsf N_Q\).* Let \(\tilde\chi_I(t)=\psi(2^{-2j_+-1}(t-t_I))\) with \(\psi\) from Lemma 2.1(c) on \(\mathbb R\); \(|\tilde\chi_I|\ge1\) on \(2I\). For every \(s\) the functions \((G_{Q'})_{(s)}\tilde\chi_I\), \(Q'\subset Q\), have Fourier supports in \(\Theta_{A(n)}(Q')\). By the bound for the kernel of \(U(t-s)\) in 7.2(c), and because \(\tilde\chi_I\) is fast,
\(|(G_{Q'})_{(s)}\tilde\chi_I|^2\le C(1+R)^{C}2^{k(b^+)}m_{Q'}\) with \(R=2^{-2j_+}|s-t_I|\). Also \(\|(G_{Q'})_{(s)}\tilde\chi_I\|_2^2\le C2^{2j_+}\|G_{Q'}(\cdot,s)\|_{L^2(\mathbb R^d)}^2\). Rescaling \(Q\) to the unit cube and using (2.2) and Lemma 2.2, we get for the weak norm \(\|g\|_{q,\infty}^q=\sup_\lambda\lambda^q|\{|g|>\lambda\}|\)
\[
\big\||(F_Q)_{(s)}\tilde\chi_I|^2\big\|_{q,\infty}^q\le CK_q(j_+-j)(1+R)^{C}\big(2^{k(b^+)}m_Q\big)^{q-1}2^{2j_+}\sum_{Q'}\|G_{Q'}(\cdot,s)\|_{L^2(\mathbb R^d)}^2 .
\]
For \(q>1\), \(\|\cdot\|_{q,\infty}\) is equivalent to a translation invariant norm. So integration against \(\bar\kappa(t_I-s)ds\), Hölder's inequality and the application of \(P_\rho\) give
\[
\sum_I\big\|1_{\{t\in2I\}}P_\rho v_Q^I\big\|_{q,\infty}^q\le CK_q(j_+-j)\big(2^{k(b^+)}m_Q\big)^{q-1}\sum_{Q'\subset Q}\|G_{Q'}\|_2^2 .
\]
Since \(q<2\), \(\int\min(H,g)^2\le2\int_0^H\lambda|\{g>\lambda\}|d\lambda\le\frac2{2-q}H^{2-q}\|g\|_{q,\infty}^q\). Hence
\[
\sum_{Q\in\mathcal A_b(P)}m_Q\mathsf N_Q\le CK_q(j_+-j)H^{2-q}2^{k(b^+)(q-1)}\sum_{Q'\in\mathcal A_{b^+}(P)}\|G_{Q'}\|_2^2\le CK_q(j_+-j)2^{k(b)-(q-1)h(b)}e_{b^+}(P).
\]
Together with the triangle inequality for the sum over \(i<i_1\le J\) this proves Lemma 7.2, and with it Proposition 7.1. \(\square\)

## 8. Density in balls

**8.1 A lemma on probability measures.** A *parallelepiped* is a set \(\Pi=c_\Pi+L[-1,1]^d\) with \(L\in GL_d(\mathbb R)\), and \(\lambda\Pi=c_\Pi+\lambda L[-1,1]^d\).

**Lemma 8.1.** *There is \(c>0\) depending on \(d\) only such that the following holds. Let \(u\ge1\), and let \(p\) be a probability measure on \([0,1]^d\) with a density \(\le2^{ud}\). There is a parallelepiped \(\Pi\) with \(p(\Pi)\ge\frac14\) and*
\[
p^{\otimes n}\big\{(\xi_1,\dots,\xi_n)\in\Pi^n:\ |\operatorname{conv}(\xi_1,\dots,\xi_n)|\ge c|\Pi|\big\}\ge c(1+u)^{-d}\qquad(n=d+1).
\]
*Proof.* For \(0<\vartheta\le1\) let \(V(\vartheta)=\inf\{|\Pi|:p(\Pi)\ge\vartheta\}\). Then \(V(1)\le1\) and \(V(\vartheta)\ge2^{-ud}\vartheta\). Let \(w=\lceil ud\rceil+2\) and \(\vartheta_i=(1-\frac1w)^i\), \(0\le i\le w\); \(\vartheta_w\ge\frac14\). If \(V(\vartheta_{i+1})<\frac12V(\vartheta_i)\) for all \(0\le i<w\), then \(V(\vartheta_w)<2^{-w}\le2^{-ud-2}\), a contradiction. So there is \(i<w\) with \(V(\vartheta_{i+1})\ge\frac12V(\vartheta_i)\). Let \(\Pi\) be a parallelepiped with \(p(\Pi)\ge\vartheta_i\), \(|\Pi|\le2V(\vartheta_i)\).
We use the affine coordinates in which \(\Pi=[-1,1]^d\). Let \(\mathsf H=\{|\zeta\cdot e-s|\le\delta\}\), \(|e|=1\), be a slab in these coordinates. \(\Pi\cap\mathsf H\) is contained in a parallelepiped \(\Pi'\) with \(|\Pi'|\le C_d\delta|\Pi|\le4C_d\delta V(\vartheta_{i+1})\). If \(4C_d\delta<1\), then \(p(\Pi\cap\mathsf H)\le p(\Pi')<\vartheta_{i+1}\), so
\[
p(\Pi\setminus\mathsf H)\ge\vartheta_i-\vartheta_{i+1}=\vartheta_i/w\ge\frac1{4w}.
\]
Let \(\xi_1,\dots,\xi_l\in\Pi\), \(1\le l\le d\). Their affine hull \(\mathsf E_l\) is contained in a hyperplane, so the measure of the set of the \(\xi_{l+1}\in\Pi\) with \(\operatorname{dist}(\xi_{l+1},\mathsf E_l)>\delta\) (in the affine coordinates) is at least \(\frac1{4w}\). If this holds for \(l=1,\dots,d\), then \(|\operatorname{conv}(\xi_1,\dots,\xi_n)|\ge\delta^d/d!=\frac{\delta^d}{2^dd!}|\Pi|\) in these coordinates. By Fubini's theorem the measure of the set of these \(n\)-tuples is at least \(\frac14(4w)^{-d}\). \(\square\)

**8.2 A local multilinear inequality.** This is [R, Part I, Lemma 6.1] for \(k=n\) and \(\iota(j)=j\). The proof (heat flow) is repeated in the Appendix.

**Lemma 8.2.** *Let \(0<\mathsf a<\frac1{n-1}\), \(C',C''\ge1\). There is \(\mu_0=\mu_0(n,\mathsf a,C',C'')\in(0,1)\) with the following property. Let \(h_1,\dots,h_n\) be a basis of \(\mathbb R^n\) such that the matrix \(\mathsf H\) with the columns \(h_j\) satisfies \(\|\mathsf H\|+\|\mathsf H^{-1}\|\le C''\), and let \(P'_\varsigma=e^{\varsigma\Delta'}\), \(\Delta'=\sum_j(h_j\cdot\nabla)^2\). Let \(v_1,\dots,v_n\ge0\) be bounded, integrable, smooth functions on \(\mathbb R^n\), \(v_j\not\equiv0\), such that for all \(j\)*
\[
h_j\cdot\nabla v_j=\mu\sum_{l=1}^n\partial_lH_{jl}+\varpi J_j,\qquad|H_{jl}|\le C'v_j,\ |J_j|\le C'''v_j,
\]
*with \(0<\mu\le\mu_0\), \(\varpi\ge0\) and bounded smooth functions \(H_{jl},J_j\). Then for all \(\varsigma>0\) and all points*
\[
P'_\varsigma\Big(\prod_{j=1}^nv_j^{\mathsf a}\Big)\le2e^{C\varpi^2\varsigma}\prod_{j=1}^n\big(P'_\varsigma v_j\big)^{\mathsf a},\qquad C=C(n,\mathsf a,C',C'',C''').
\]
(Instead of this lemma one could use the endpoint multilinear Kakeya inequality of L. Guth, arXiv:0811.2251, with \(\mathsf a=\frac1{n-1}\). A version with a loss \(R^\epsilon\) would not be sufficient.) Section 4 of `AUDIT-SMALL-LOSS-B.md` contains a second derivation of Proposition 8.3, with \(\mathsf a=\frac1{n-1}\), which uses the endpoint multilinear Kakeya inequality in the form of A. Carbery and S. I. Valdimarsson, arXiv:1205.6371v1, Theorem 1, in place of Lemma 8.2 [editor].

**8.3 The density of the set where \(S_a^2\) is large.** Let \(0<\mathsf a<\frac1{n-1}\). In this subsection \(C,c\) may depend on \(\mathsf a\).

**Proposition 8.3.** *There are \(C_7\) and \(c_1>0\) such that the following holds. Let \(y<a\le b\) in \(\mathcal G\), \(P\in\mathcal A_y\), \(u=a-y\), \(N=\#(\mathcal G\cap[a,b))\). We use \(P\)-coordinates; the cubes \(Q\in\mathcal A_a(P)\) are then elements of \(\mathcal D_u\). Let \(0<\beta\le1\), \(0<T\le2^{2u}\), \(0<w_1\le u-C_7\), \(2^{b-y}\le c_12^{-w_1}T\). Suppose that for every slab \(\mathrm V\) of width \(2^{-w_1}\)*
\[
\sum\{m_Q:\ Q\in\mathcal A_a(P),\ Q\text{ in }\mathrm V\}\le c_1\beta m_P .\tag{8.1}
\]
*Let \(\mathsf Y\subset\mathbb R^n\) be a measurable set with \(S_a^2(P;X)\ge\beta2^{k(a)}m_P\) for \(X\in\mathsf Y\). Then for every ball \(B\) of radius \(T\)*
\[
|\mathsf Y\cap B|\le C(1+u)^{C}\beta^{-2n}C^N2^{-n\mathsf a(k(a)-k(b))}|B| .
\]

*Proof.* *Step 1 (smooth weights).* Let \(W(x',t')=\exp(-(1+|x'|^2+t'^2)^{1/4})\), \(\tilde w_Q(x,t)=2^{-u(d+2)}W(2^{-u}(x+2tc_Q),2^{-2u}t)\) and \(A_Q=|G_Q|^2*\tilde w_Q\). Since \((1+s^2)^{1/4}\le1+s^{1/2}\), \(w_Q\le C\tilde w_Q\). With \(e_Q=(-2c_Q,1)\) we have \(e_Q\cdot\nabla(x+2tc_Q)=0\), hence
\[
|e_Q\cdot\nabla A_Q|\le C2^{-2u}A_Q,\qquad A_Q\le C2^{k(a)}m_Q .\tag{8.2}
\]
Let \(\mathsf S=\sum_{Q\in\mathcal A_a(P)}A_Q\ge cS_a^2(P;\cdot)\). The last statement of Lemma 5.2 holds also for \(\mathsf S\) in place of \(S_a^2\), with the same proof.

*Step 2 (parallelepipeds).* For \(X\in\mathsf Y\) let \(p_X(Q)=A_Q(X)/\mathsf S(X)\). By (8.2) \(p_X(Q)\le C_3'\beta^{-1}m_Q/m_P\). Let \(\tilde p_X=\sum_Qp_X(Q)|Q|^{-1}1_Q\), a probability density on \([0,1]^d\) with values \(\le2^{ud}\), and \(\mathsf M=\sum_Q\frac{m_Q}{m_P}|Q|^{-1}1_Q\); so \(\int\mathsf M\le1\) and \(\tilde p_X\le C_3'\beta^{-1}\mathsf M\). Lemma 8.1 for \(\tilde p_X\) gives a parallelepiped \(\Pi_X=c_X+L_X[-1,1]^d\).
A simplex \(\operatorname{conv}(\xi_1,\dots,\xi_n)\) with \(\xi_i\in\Pi\) and volume \(\ge c|\Pi|\) (\(c\) from Lemma 8.1) is called *fat in \(\Pi\)*. Let \(\mathsf F_X\subset(\Pi_X\cap[0,1]^d)^n\) be the set of the \(n\)-tuples whose simplex is fat in \(\Pi_X\); \(\tilde p_X^{\otimes n}(\mathsf F_X)\ge c(1+u)^{-d}\).

*Thickness.* For every unit vector \(e\), \(|L_X^Te|_{\ell^1}\ge\frac122^{-w_1}\). Otherwise \(\Pi_X\) is contained in a slab of width \(\frac122^{-w_1}\), and all \(Q\) that meet \(\Pi_X\) lie in the slab of width \(2^{-w_1}\) with the same centre, because \(\sqrt d2^{-u}\le\frac122^{-w_1}\). By (8.1) \(\frac14\le\tilde p_X(\Pi_X)\le C_3'\beta^{-1}c_1\beta\), a contradiction if \(c_1\) is small. So
\[
\|L_X^{-1}\|\le C2^{w_1}.\tag{8.3}
\]
*Comparison.* Let a simplex \(\Delta\) be fat in \(\Pi\). In the affine coordinates in which \(\Pi=[-1,1]^d\), \(\Delta\) contains a ball of radius \(c\). If \(g\) is the barycentre of \(\Delta\) and \(z\) the centre of this ball, then \(g-\frac1d(z-g)\in\Delta\), and so \(\Delta\) contains a ball with centre \(g\) and radius \(c'=\frac c{d+1}\). Hence \(\Pi\subset g+C(\Delta-g)\). If \(\Delta\) is also fat in \(\Pi'\), then \(\Delta\subset\Pi'\), so \(\Pi\subset g+C(\Pi'-g)\subset C_9\Pi'\), and in the same way \(\Pi'\subset C_9\Pi\). We call \(\Pi,\Pi'\) *equivalent* if \(\Pi\subset C_9\Pi'\) and \(\Pi'\subset C_9\Pi\).
Since \(\Pi_X\) contains a fat simplex that lies in \([0,1]^d\), \(\Pi_X\subset g+C(\Delta-g)\) implies \(\|L_X\|\le C\), \(|c_X|\le C\).

*The number of parallelepipeds.* Let \(\mathcal B\subset\{\Pi_X:X\in\mathsf Y\}\) be a set of pairwise not equivalent parallelepipeds. For \(\Pi=\Pi_X\in\mathcal B\), \(\mathsf M^{\otimes n}(\mathsf F_X)\ge(\beta/C_3')^n\tilde p_X^{\otimes n}(\mathsf F_X)\ge c(1+u)^{-d}\beta^n\). The sets \(\mathsf F_X\) that belong to different elements of \(\mathcal B\) are disjoint. So
\[
\#\mathcal B\le C(1+u)^d\beta^{-n}.\tag{8.4}
\]
Hence there is a maximal set \(\mathcal B\) of this kind, and every \(\Pi_X\), \(X\in\mathsf Y\), is equivalent to an element of \(\mathcal B\).

*Step 3 (small cubes).* Let \(X\in\mathsf Y\), and let \(\Pi=c_\Pi+L[-1,1]^d\in\mathcal B\) be equivalent to \(\Pi_X\). In the coordinates \(\zeta=L^{-1}(\xi-c_\Pi)\) we have \(\Pi_X\subset C_9[-1,1]^d\), and the simplices that are fat in \(\Pi_X\) have a volume \(\ge c_2'\) with \(c_2'=c_2'(n)>0\), since \(|\Pi_X|\ge C_9^{-d}|\Pi|\). Divide \(C_9[-1,1]^d\) into cubes \(\varkappa\) of side \(\le\mu_1\), where \(\mu_1=\mu_1(n,\mathsf a)>0\) is a small constant. There is an \(n\)-tuple \((\varkappa_1,\dots,\varkappa_n)\) of these cubes with \(\tilde p_X^{\otimes n}(\mathsf F_X\cap\varkappa_1\times\dots\times\varkappa_n)\ge c(1+u)^{-d}\) (we identify sets in the two coordinate systems). So
\(\tilde p_X(\varkappa_l)\ge c(1+u)^{-d}\) for all \(l\), and there is a simplex of volume \(\ge c_2'\) with vertices \(\in\varkappa_l\). If \(\mu_1\) is small, the simplex whose vertices are the centres \(\zeta_l\) of \(\varkappa_l\) has a volume \(\ge\frac12c_2'\). For \(1\le l\le n\) let
\[
V_l=\sum\{A_Q:\ Q\in\mathcal A_a(P),\ Q\cap\varkappa_l\ne\emptyset\}.
\]
Then \(V_l(X)\ge\tilde p_X(\varkappa_l)\mathsf S(X)\ge\lambda:=c(1+u)^{-d}\beta2^{k(a)}m_P\). So \(\mathsf Y\) is contained in the union of the sets
\[
\mathsf Y_{\Pi,\varkappa}=\{X\in\mathbb R^n:V_l(X)\ge\lambda\ \text{ for }1\le l\le n\},
\]
where \(\Pi\in\mathcal B\) and \(\varkappa\) runs over the \(n\)-tuples of cubes for which the simplex of the centres has a volume \(\ge\frac12c_2'\). There are at most \(C(1+u)^d\beta^{-n}\) of these sets.

*Step 4 (the multilinear inequality).* Fix \(\Pi\) and \(\varkappa\), \(\mathsf Y_{\Pi,\varkappa}\ne\emptyset\). Let \(Z=(z,t)\), \(z=L^{-1}(x+2tc_\Pi)\). In these coordinates the derivation \(e_Q\cdot\nabla_X=\partial_t-2c_Q\cdot\nabla_x\) is \(\mathsf v_Q\cdot\nabla_Z\) with \(\mathsf v_Q=(-2\zeta_Q,1)\), \(\zeta_Q=L^{-1}(c_Q-c_\Pi)\).
Let \(h_l=(-2\zeta_l,1)\). The absolute value of the determinant of \((h_1,\dots,h_n)\) is \(2^dd!\) times the volume of the simplex of the \(\zeta_l\). So \(\|\mathsf H\|+\|\mathsf H^{-1}\|\le C''\) with \(C''=C''(n)\). If \(Q\) occurs in \(V_l\), then by (8.3) \(|\zeta_Q-\zeta_l|\le\sqrt d\mu_1+C2^{w_1-u}\le2\sqrt d\mu_1\), if \(C_7\) is large. Put \(\mu=4\sqrt d\mu_1\). Then
\[
h_l\cdot\nabla_ZV_l=\mu\sum_{i=1}^n\partial_{Z_i}\Big(\sum_Q\frac{(h_l-\mathsf v_Q)_i}\mu A_Q\Big)+2^{-2u}\Big(2^{2u}\sum_Q\mathsf v_Q\cdot\nabla_ZA_Q\Big)
\]
(sums over the \(Q\) in \(V_l\)), and by (8.2) the hypotheses of Lemma 8.2 hold with \(C'=1\), \(\varpi=2^{-2u}\). We choose \(\mu_1\) such that \(\mu\le\mu_0(n,\mathsf a,1,C'')\). Let \(\varsigma=T^2\); then \(\varpi^2\varsigma\le1\). The kernel of \(P'_\varsigma\) is \((4\pi\varsigma)^{-n/2}|\det\mathsf H|^{-1}\exp(-|\mathsf H^{-1}Z|^2/4\varsigma)\).
It is \(\ge cT^{-n}\) for \(|Z|\le T\) and \(\le CT^{-n}e^{-c|Z|^2/T^2}\) everywhere. So for every point \(Z_0\)
\[
cT^{-n}\lambda^{n\mathsf a}|\{Z:|Z-Z_0|\le T\}\cap\mathsf Y_{\Pi,\varkappa}|\le P'_\varsigma\Big(\prod_lV_l^{\mathsf a}\Big)(Z_0)\le C\prod_l\big(P'_\varsigma V_l(Z_0)\big)^{\mathsf a},\tag{8.5}
\]
where the measure is that of the \(Z\)-coordinates.

*Upper bound for the averages.* \(P'_\varsigma V_l(Z_0)\le C\int T^{-1}e^{-c|t-t_0|^2/T^2}\int T^{-d}e^{-c|z-z_0|^2/T^2}\mathsf S\,dz\,dt\). For fixed \(t\) the inner integral is \(\int g(x)\mathsf S(x,t)dx\) with \(g(x)=T^{-d}|\det L|^{-1}e^{-c|L^{-1}(x-x_0)|^2/T^2}\) and some \(x_0=x_0(t)\). Let \(\rho=c2^{-w_1}T\), so that \(|L^{-1}x'|\le T\) for \(|x'|\le\rho\), by (8.3). Then \(g(x)\le Cg_2(x+x')\) for \(|x'|\le\rho\), where \(g_2\) is defined with \(\frac c2\) in place of \(c\) in the exponent. Hence
\(\int g\,\mathsf S(\cdot,t)\le C\sup_{B'}|B'|^{-1}\int_{B'}\mathsf S(x,t)dx\), the supremum being taken over the balls \(B'\subset\mathbb R^d\) of radius \(\rho\). Since \(\rho\ge2^{b-y}\) if \(c_1\) is small, Lemma 5.2 gives \(P'_\varsigma V_l(Z_0)\le C^{N+1}2^{k(b)}m_P\).

*Step 5 (conclusion).* By (8.5) every set \(\mathsf E=\{X:|Z(X)-Z_0|\le T\}\) satisfies
\[
|\mathsf Y_{\Pi,\varkappa}\cap\mathsf E|\le C\Big(\frac{C^{N+1}2^{k(b)}m_P}\lambda\Big)^{n\mathsf a}|\mathsf E|\le C(1+u)^{dn\mathsf a}\beta^{-n\mathsf a}C^{2N}2^{-n\mathsf a(k(a)-k(b))}|\mathsf E| .
\]
These sets are the translates of one ellipsoid of diameter \(\le CT\), because \(\|L\|,|c_\Pi|\le C\). Integrating over all translates that meet \(B\) we get the same bound for \(B\) in place of \(\mathsf E\). Sum over \(\Pi\) and \(\varkappa\). As \(n\mathsf a\le\frac n{n-1}\le n\), the powers of \(\beta^{-1}\) are at most \(2n\). \(\square\)

## 9. The root

In Sections 9 to 11, \(C,c\) depend on \(n,q_*,\mathsf q',\mathsf a\) only (\(\mathsf q'\) from Section 6, \(\mathsf a\) from Section 8). There are further parameters
\[
I\in\mathbb N,\quad\zeta,\delta_5,\delta',\eta,\rho_1,\rho_0,\varepsilon'\in(0,\tfrac14),\quad R_1\ge1,
\]
which are chosen in Section 12 in this order, before \(C_\sharp\), \(\varepsilon\) and \(J\). They do not depend on \(\varepsilon\) and \(J\). \(C_\sharp\) may depend on all of them.

For \(I'\subset[0,J)\) let \(\nu(I')=\sum_{y\in\mathcal G\cap I'}h(y)^+\). So \(\nu([y,w))=D(y,w]\) for \(y<w\) in \(\mathcal G\). Because of \(\sum h^+=k(0)-k(J)+\sum h^-\) and Lemma 4.3(a),(b)
\[
(1-C\varepsilon)k_0\le\nu([0,J))\le(1+C\varepsilon)k_0 .\tag{9.1}
\]
For \(y\in\mathcal G\), \(y<J\) let
\[
t(y)=\tfrac14\big(p^+(y)-y\big),\qquad\Delta_y(u)=\nu([y,y+u))\quad(u\ge0).
\]

**Proposition 9.1.** *Let \(\rho_1\le\frac1{100}\), let \(\varepsilon\le c\varepsilon'\), and let \(J\) be large (depending on all parameters). There is \(y\in\mathcal G\), \(y<J\), with \(h(y)>0\) and, for \(t=t(y)\):*

* *(R0) \(k(y)\ge\rho_1k_0\) and \(p^+(y)-y\ge R_1\);*
* *(R1) \(\lambda(y,w]\le\varepsilon'\nu([y,w))\) for all \(w\in\mathcal G\), \(w>y\);*
* *(R2) \(\Delta_y(\delta t)\ge\frac\delta{100}\Delta_y(t)\) for \(\delta=\frac12\) and for \(\delta=\delta'\);*
* *(R3) \(h(w)^+\le100\,\nu([y,w))\) for all \(w\in\mathcal G\), \(y<w<J\).*

*Proof.* We show that the levels for which one of the properties fails have together a \(\nu\)-mass \(<\frac12k_0\).

(R0) Let \(y_0\) be the smallest level with \(k(y_0)<\rho_1k_0\) (\(k(J)=0\)). All levels with \(k(y)<\rho_1k_0\) are in \([y_0,J)\), and \(\nu([y_0,J))=k(y_0)+\sum_{w\ge y_0}h(w)^-\le(\rho_1+C\varepsilon)k_0\). By Lemma 4.3(d) \(h(w)^+\le d(w^+-w)+C\). So for \(p\in\mathcal S\) the levels in \([p-R_1,p)\) have a mass \(\le CR_1\). All these intervals together have a mass at most \(CR_1\#\mathcal S\le CR_1C_{\eta,\rho_0}\log(3+J)\le\varepsilon k_0\), by (4.3), if \(J\) is large.

(R1) Let \(y_1\) be the smallest level for which (R1) fails, \(\lambda(y_1,w_1]>\varepsilon'\nu([y_1,w_1))\); let \(y_2\) be the smallest level \(\ge w_1\) for which it fails, and so on. The disjoint intervals \([y_i,w_i)\) contain all levels for which (R1) fails. So their mass is at most \(\varepsilon'^{-1}\sum_y\lambda(y)\le C\varepsilon\varepsilon'^{-1}k_0\).

(R2) Fix \(\delta\). Let \(y_1\) be the smallest level for which (R2) fails, \(t_i=t(y_i)\), and let \(y_{i+1}\) be the smallest level \(\ge y_i+\delta t_i\) for which it fails. The exceptional levels are contained in the union of the intervals \([y_i,y_i+\delta t_i)\). Their mass is at most \(\frac\delta{100}\sum_i\nu([y_i,y_i+t_i))\). Let \(x\in[y_i,y_i+t_i)\). Then \(x<p^+(y_i)\), hence \(p^+(x)=p^+(y_i)=:p\), and \(p-y_i=4t_i\), \(p-x\in(3t_i,4t_i]\). So \(t_i\in[\frac14(p-x),\frac13(p-x))\) and \(x-y_i<\frac13(p-x)\) for all \(i\) with this property. Since \(y_{i+1}-y_i\ge\delta t_i\ge\frac\delta4(p-x)\), there are at most \(1+\frac4{3\delta}\le\frac2\delta\) such \(i\). So the mass is at most \(\frac1{50}\nu([0,J))\) for each of the two \(\delta\).

(R3) For fixed \(w\) let \(y_w\) be the smallest level \(y<w\) with \(\nu([y,w))<\frac1{100}h(w)^+\), if there is one. All levels \(y\) for which (R3) fails with this \(w\) are in \([y_w,w)\). So the mass of the union over \(w\) is at most \(\frac1{100}\sum_wh(w)^+=\frac1{100}\nu([0,J))\).

The sum of these numbers is at most \(\big(\rho_1+C\varepsilon+C\frac\varepsilon{\varepsilon'}+(1+C\varepsilon)(\frac1{25}+\frac1{100})\big)k_0<\frac12k_0\) [editor, B 4]. So by (9.1) there is a level \(y\) with \(h(y)>0\) that has all the properties. \(\square\)

**From now on \(y\) is a level as in Proposition 9.1, \(t=t(y)\), \(\Delta=\Delta_y\).** We collect the consequences that will be used. Let \(R_1\ge R_0(\eta)\). By (R0) and Lemma 4.6 (with \(r=4t\))
\[
k(w)\ge\tfrac12\rho_0k_0,\qquad w^+-w\le4\eta t\qquad(w\in\mathcal G\cap[y,y+2t]).\tag{9.2}
\]
For \(w\in\mathcal G\), \(w>y\) we have \(\Delta(w-y)=D(y,w]\), and by (R1), since \(\sum h^-\le\frac12\lambda(y,w]\),
\[
\big|k(y)-k(w)-\Delta(w-y)\big|\le\lambda(y,w]\le\varepsilon'\Delta(w-y).\tag{9.3}
\]
Every cell contributes at least \(L_0\ge C_\sharp\log_2(3+J)\) to \(\lambda\). So for \(N\le\#(\mathcal G\cap[y,w))\)
\[
C^{N}(3+J)^{C}\le2^{\lambda(y,w]}\quad\text{if }C_\sharp\ge C'(C),\qquad\Delta(w-y)\ge L_0/\varepsilon'\ge C_\sharp/\varepsilon' .\tag{9.4}
\]
If \(u\in(0,2t]\) and \(w\) is the smallest level \(\ge y+u\), then \(\Delta(u)=\Delta(w-y)\), and \(w-y\le u+4\eta t\) by (9.2). (Note \(w^-\in[y,y+u)\).)

## 10. A typical cube

**10.1 Choice of \(P\).**

**Lemma 10.1.** *There is \(P\in\mathcal A_y\) with \(e_z(P)\le2^{(q_*-1)(k(y)-k(z))+2\lambda(y,z]}e(P)\) for all \(z\in\mathcal G\), \(z>y\).*

*Proof.* Fix \(z\). By Lemma 4.3(c) \(\sum_{P\in\mathcal A_y}e_z(P)\le e(z)\le2^{(q_*-1)(k(y)-k(z))+\lambda(y,z]}e(y)\). So the \(P\) for which the inequality fails for this \(z\) satisfy \(\sum e(P)\le2^{-\lambda(y,z]}e(y)\le2^{-L_0}e(y)\). There are at most \(J\) levels \(z\), and \(J2^{-L_0}<1\). \(\square\)

**10.2 Typical planks.** We fix such a \(P\) and use \(P\)-coordinates from now on. (All energies \(e(Q),e_z(P)\) are then divided by \(2^{y(d+2)}\), the numbers \(m_Q\), \(k(\cdot)\) do not change, and Lemma 10.1, Propositions 5.1 and 7.1 and Corollary 6.2 keep their form.) The planks \(T\in\mathcal T(P)\) are now disjoint sets of volume 1 and diameter \(\le C\) (unit cubes after the shear \(x'\mapsto x'+t'(1,\dots,1)\) of the \(P\)-coordinates \((x',t')\)) [editor, A 7, B 1]. Let \(C_{10}=4/\theta_*\), and let \(\mathcal T^*(P)\) be the set of the \(T\in\mathcal T(P)\) with
\(S_z^2(P;X_T)>2^{-C_{10}\lambda(y,z]}2^{k(z)}m_P\) for all \(z\in\mathcal G\), \(z>y\). By Proposition 5.1 and Lemma 10.1
\[
2^{k(y)}m_P\,\#(\mathcal T(P)\setminus\mathcal T^*(P))\le\sum_{z>y}2^{(3-\theta_*C_{10})\lambda(y,z]}e(P)\le J2^{-L_0}e(P)\le\tfrac12e(P)=\tfrac122^{k(y)}m_P\,\#\mathcal T(P).
\]
Let \(\mathsf Y=\bigcup_{T\in\mathcal T^*(P)}T\). Then
\[
|\mathsf Y|=\#\mathcal T^*(P)\ge\frac{e(P)}{2\cdot2^{k(y)}m_P}>0 .\tag{10.1}
\]
For \(z\in\mathcal G\), \(z>y\) let \(\mathsf Y_z\) be the set of the points with distance \(\le2^{z-y}\) from \(\mathsf Y\). In \(P\)-coordinates the cubes \(Q\in\mathcal A_z(P)\) are in \(\mathcal D_{z-y}\), so by 2.3(i),(v) \(w_Q(X)\le Cw_Q(X+Z)\) for \(|Z|\le C2^{z-y}\). Hence, with \(C_{11}=C_{10}+1\) (and \(C_\sharp\) large)
\[
S_z^2(P;X)\ge\beta_z2^{k(z)}m_P\quad(X\in\mathsf Y_z),\qquad\beta_z:=2^{-C_{11}\lambda(y,z]} .\tag{10.2}
\]

**10.3 Count.**

**Proposition 10.2.** *Let \(\varepsilon'\le c\) and \(\varepsilon\le c\rho_0\). For \(a\in\mathcal G\), \(y<a\le y+2t\):*
\[
|\mathsf Y_a|\le2^{(q_*-\kappa+C\varepsilon')\Delta(a-y)}\,|\mathsf Y| .
\]

*Proof.* Let \(C_{12}=C_{11}+1\). Let \(z\) be the smallest level \(>a\) with \(k(a)-k(z)\ge C_{12}\lambda(y,z]\). It exists: \(z=J\) has this property, because \(k(a)\ge\frac12\rho_0k_0\), \(k(J)=0\), \(\lambda(y,J]\le C\varepsilon k_0\). Let \(N=\#(\mathcal G\cap[a,z))\). By (9.4) \(C_4^{N+1}\beta_a^{-1}\le2^{C_{12}\lambda(y,z]}\), so \(C_4^{N+1}2^{k(z)}\le\beta_a2^{k(a)}\), and Proposition 7.1 can be used for \(\mathsf Y_a\) with \(\beta=\beta_a\).

*Claim:* \(\lambda(y,b^+]\le C\varepsilon'\Delta(a-y)\) for all \(b\in\mathcal G\), \(a\le b<z\). If \(b>a\), then \(k(a)-k(b)<C_{12}\lambda(y,b]\). By (9.3)
\[
\Delta(b-y)\le k(y)-k(b)+\lambda(y,b]\le k(y)-k(a)+(C_{12}+1)\lambda(y,b]\le\Delta(a-y)+(C_{12}+2)\varepsilon'\Delta(b-y),
\]
so \(\Delta(b-y)\le2\Delta(a-y)\), which is also true for \(b=a\). By (R3) \(\Delta(b^+-y)=\Delta(b-y)+h(b)^+\le202\,\Delta(a-y)\), and (R1) gives the claim.

By Lemma 10.1, for \(a\le b<z\)
\[
2^{k(b)-(q_--1)h(b)}e_{b^+}(P)\le2^{E_b}e(P),\qquad E_b=k(b)-(q_--1)h(b)+(q_*-1)(k(y)-k(b^+))+2\lambda(y,b^+].
\]
Since \(k(b^+)=k(b)-h(b)\) and \((q_*-q_-)h(b)\le\varepsilon h(b)^+\le\lambda(b)\), \(E_b\le(2-q_*)k(b)+(q_*-1)k(y)+3\lambda(y,b^+]\). Because of \(k(b)\le k(a)+\lambda(y,b]\) and \(1<q_*<2\) we get \(E_b\le k(a)+(q_*-1)(k(y)-k(a))+4\lambda(y,b^+]\). Moreover \(\mu_a(P)\le2^{-\kappa\Delta(a-y)+C\lambda(y,a]}\) by (6.5), and \(2^{L_0+CN}\beta_a^{-2}\le2^{C\lambda(y,z]}\). With the claim (for \(b=z^-\) and all other \(b\)), Proposition 7.1 and (10.1)
\[
|\mathsf Y_a|\le2^{C\varepsilon'\Delta(a-y)-\kappa\Delta(a-y)}\,2^{-k(a)+(q_*-1)(k(y)-k(a))}\,m_P^{-1}e(P)\le2^{(C\varepsilon'-\kappa)\Delta(a-y)+q_*(k(y)-k(a))}\,2|\mathsf Y| .
\]
Finally \(k(y)-k(a)\le(1+\varepsilon')\Delta(a-y)\). \(\square\)

**10.4 Density.**

**Proposition 10.3.** *Let \(y<b<a\le y+2t\), \(a,b\in\mathcal G\), \(2(b-y)\le a-y\). For every ball \(B\) of radius \(R=2^{a-y}\)*
\[
|\mathsf Y\cap B|\le2^{-\Delta(a-y)-(q_*-1)\Delta(b-y)+C\varepsilon'\Delta(a-y)}\,|B| .
\]

*Proof.* Let \(X_B\) be the centre of \(B\) and \(\vartheta(X)=\exp(-(\epsilon_nR^{-1}|X-X_B|)^{1/2})\). By 2.3(v) \(|Z|\le C2^{2j}|Z|_Q\) for \(Q\in\mathcal D_j\). We choose \(\epsilon_n>0\) so small that
\[
\vartheta(X+Z)\le e^{|Z|_Q^{1/2}}\vartheta(X)\qquad\text{for }Q\in\mathcal D_j,\ 2^{2j}\le R .\tag{10.3}
\]
For \(w\in\mathcal G\), \(y\le w\le b\), \(Q\in\mathcal A_w(P)\) (\(\mathcal A_y(P)=\{P\}\)) let \(e^\vartheta(Q)=2^{k(w)}m_Q|T|\sum_{T\in\mathcal T(Q)}\vartheta(X_T)\), \(|T|=2^{(w-y)(d+2)}\). For these \(Q\) (10.3) holds. So, with \(Y_T,B_T,r_T\) from Lemma 3.1(b), \(\vartheta(X_T)\le Ce^{r_T^{1/2}}\vartheta(X)\) for \(X\in B_T\).

*One step.* Let \(y\le w<b\), \(Q\in\mathcal A_w(P)\), and let \(Q'\) run over the elements of \(\mathcal A_{w^+}\) in \(Q\). We claim that for \(\lambda>0\)
\[
\int_{\{|F_Q|^2>\lambda m_Q\}}\vartheta\,dX\le CK_{q_-}(w^+-w)\,(\lambda m_Q)^{-q_-}\big(2^{k(w^+)}m_Q\big)^{q_--1}\sum_{Q'}\int|G_{Q'}|^2\vartheta\,dX .\tag{10.4}
\]
Tile \(\mathbb R^n\) by cubes \(B'\) of side \(R\), and let \(\psi_{B'}(X)=\psi(R^{-1}(X-X_{B'}))\) with \(\psi\) from Lemma 2.1(c). Since \(R^{-1}\le2^{-2(w^+-y)}\), the functions \(G_{Q'}\psi_{B'}\) have Fourier supports in \(\Theta_{A(n)}(Q')\), and \(|G_{Q'}\psi_{B'}|^2\le C2^{k(w^+)}m_{Q'}\). As in the proof of Lemma 4.1, (2.2) and Lemma 2.2 give (10.4) with the set \(\{X\in B':|F_Q|^2>\lambda m_Q\}\) and without \(\vartheta\) on the left, and with \(\int|G_{Q'}\psi_{B'}|^2\) on the right. Multiply by \(\sup_{B'}\vartheta\) and sum over \(B'\); as \(\psi\) is fast, \(\sum_{B'}(\sup_{B'}\vartheta)|\psi_{B'}|^2\le C\vartheta\).
On \(B_T\), \(T\in\mathcal T(Q)\), we have \(|F_Q|^2\ge\frac142^{k(w)}m_Qe^{4r_T^{1/2}}\). As in the proof of Lemma 3.1(c), with the sets \(\mathcal T^i\) of the \(T\) with \(2^i\le1+r_T<2^{i+1}\),
\[
|T|\sum_{T\in\mathcal T(Q)}\vartheta(X_T)\le C\sum_{i\ge0}2^{in}e^{2^{(i+1)/2}}\int_{\{|F_Q|^2\ge\frac142^{k(w)}e^{4(2^i-1)^{1/2}}m_Q\}}\vartheta\,dX ,
\]
and (10.4), \(q_->1\), show that this is at most \(C\) times the right-hand side of (10.4) for \(\lambda=2^{k(w)}\). By Lemma 3.1(a) and (10.3) for \(Q'\) (\(w^+\le b\)), \(\int|G_{Q'}|^2\vartheta\le Ce^\vartheta(Q')\). Hence
\[
e^\vartheta(Q)\le2^{L_0-(q_--1)h(w)}\sum_{Q'}e^\vartheta(Q')\qquad(Q\in\mathcal A_w(P),\ y\le w<b).
\]
*The last level.* Iterating, \(e^\vartheta(P)\le2^{\lambda(y,b]-(q_--1)(k(y)-k(b))}\sum_{Q\in\mathcal A_b(P)}e^\vartheta(Q)\). By Lemma 3.1(b) \(e^\vartheta(Q)\le C\int|F_Q|^2\vartheta\) for \(Q\in\mathcal A_b(P)\). For fixed \(t'\), \(\vartheta(\cdot,t')\) is constant up to a factor \(C\) on balls of radius \(R=2^{a-y}\), so by Lemma 5.2 (for the levels \(b<a\) and the functions \(F_Q\))
\[
\sum_{Q\in\mathcal A_b(P)}\int|F_Q|^2\vartheta\,dX\le C^{N+1}2^{k(a)}m_P\int\vartheta\,dX\le C^{N+1}2^{k(a)}m_P|B|,\qquad N=\#(\mathcal G\cap[b,a)).
\]
On the other hand \(e^\vartheta(P)=2^{k(y)}m_P\sum_{T\in\mathcal T(P)}\vartheta(X_T)\ge c2^{k(y)}m_P|\mathsf Y\cap B|\). Therefore
\[
|\mathsf Y\cap B|\le2^{C\lambda(y,a]}\,2^{-(k(y)-k(a))-(q_--1)(k(y)-k(b))}|B| .
\]
By (9.3) \(k(y)-k(a)\ge\Delta(a-y)-\lambda(y,a]\) and \((q_--1)(k(y)-k(b))\ge(q_*-1)\Delta(b-y)-2\lambda(y,b]\) (use \(\varepsilon\Delta(b-y)\le\lambda(y,b]\)). \(\square\)

**10.5 Growth.** Let \(\kappa''=\min\big(\frac12,\frac\kappa{2(q_*-1)}\big)\).

**Corollary 10.4.** *Let \(\varepsilon'\le c\). If \(36\eta t\le u\le2t\), then \(\Delta(u/3)\le(1-\kappa'')\Delta(u)\).*

*Proof.* Let \(a\) be the largest level \(\le y+u\), \(b\) the smallest level \(\ge y+\frac u3\). Then \(\Delta(a-y)\le\Delta(u)\), \(\Delta(b-y)=\Delta(\frac u3)\), and by (9.2) \(2(b-y)\le\frac{2u}3+8\eta t\le u-4\eta t\le a-y\); \(y<b<a\). Let \(X_1,\dots,X_M\) be a maximal set of points of \(\mathsf Y\) with mutual distances \(\ge R=2^{a-y}\). The balls \(B(X_i,\frac R2)\) are disjoint and contained in \(\mathsf Y_a\), the balls \(B(X_i,R)\) cover \(\mathsf Y\). By Propositions 10.3 and 10.2
\[
|\mathsf Y|\le C2^{-\Delta(a-y)-(q_*-1)\Delta(b-y)+C\varepsilon'\Delta(a-y)}|\mathsf Y_a|\le C2^{(q_*-1-\kappa+C\varepsilon')\Delta(a-y)-(q_*-1)\Delta(b-y)}|\mathsf Y| .
\]
Since \(0<|\mathsf Y|<\infty\) and \(\log C\le\varepsilon'\Delta(a-y)\) by (9.4), \((q_*-1)\Delta(b-y)\le(q_*-1-\kappa+C\varepsilon')\Delta(a-y)\le(q_*-1-\frac\kappa2)\Delta(a-y)\). \(\square\)

## 11. The chain

**11.1 The radii.** Let \(t'\in[\frac t2,t]\) be a number which is fixed below, and \(u_i=2^{-i}t'\), \(0\le i\le I\).

**Lemma 11.1.** *Let \(\delta_5=\frac\zeta{4I}\). There is \(t'\in[\frac t2,t]\) such that \(\Delta((1-\delta_5)u_i)\ge\Delta(u_i)-\zeta\Delta(t)\) for \(0\le i<I\).*

*Proof.* Let \(M=\lfloor2I/\zeta\rfloor\), so \((1-\delta_5)^M\ge1-M\delta_5\ge\frac12\). For fixed \(i\) the sum of the numbers \(\Delta(2^{-i}(1-\delta_5)^mt)-\Delta(2^{-i}(1-\delta_5)^{m+1}t)\ge0\) over \(0\le m<M\) is at most \(\Delta(t)\). So fewer than \(\zeta^{-1}\) of them are larger than \(\zeta\Delta(t)\). Since \(M\ge I\zeta^{-1}\), there is \(m<M\) for which none of the inequalities \((0\le i<I)\) fails. Take \(t'=(1-\delta_5)^mt\). \(\square\)

For \(0\le i\le I\) let \(a_i\) be the smallest level \(\ge y+u_i\) and \(a_i'\) the largest level \(\le y+u_i\). We require
\[
\eta\le\tfrac1{1000}\delta_52^{-I} .\tag{11.1}
\]
Then \(4\eta t\le\frac1{100}\delta_5u_i\) for all \(i\le I\), and by (9.2)
\[
u_i\le a_i-y\le\big(1+\tfrac{\delta_5}{100}\big)u_i,\qquad\big(1-\tfrac{\delta_5}{100}\big)u_i\le a_i'-y\le u_i,\qquad\Delta(a_i-y)=\Delta(u_i).\tag{11.2}
\]

**11.2 One link.** *Claim: there is \(C\) such that for \(0\le i<I\)*
\[
|\mathsf Y_{a_{i+1}}|\le2^{-n\mathsf a[\Delta(u_i)-\Delta(u_{i+1})]+(2\zeta+C\varepsilon')\Delta(t)}\,|\mathsf Y_{a_i}| .\tag{11.3}
\]
We use Proposition 8.3 for the set \(\mathsf Y_a\), with
\[
a=a_{i+1},\quad u=a-y,\quad T=2^{a_i'-y},\quad w_1=\tfrac12\delta_5u_i=\delta_5u_{i+1},\quad\beta=\beta_a,
\]
and \(b\) the largest level with \(2^{b-y}\le c_12^{-w_1}T\). We check the hypotheses. If \(R_1\) is large, then \(t\ge\frac14R_1\) is so large that all constants \(C\) (also \(C_7\), \(\log_2\frac1{c_1}\)) are smaller than \(\frac1{100}\delta_5u_{I}\).

* *Sizes.* \(T\le2^{u_i}=2^{2u_{i+1}}\le2^{2u}\). \(u-w_1\ge\frac12u_{i+1}\ge C_7\). Levels with \(2^{b-y}\le c_12^{-w_1}T\) exist: \(y\) is one, because \(a_i'-y-w_1-\log_2\frac1{c_1}\ge(1-\delta_5)u_i>0\). Moreover \(b\le a_i'\le y+t\), so (9.2) gives \(b^+-b\le4\eta t\) [editor, B 3]. By (11.2) and (9.2) \(b-y\ge a_i'-y-w_1-\log_2\frac1{c_1}-4\eta t\ge(1-\delta_5)u_i\). In particular \(b\ge a\), because \(a-y\le\frac12(1+\frac{\delta_5}{100})u_i\); and \(b-y\le u_i\le t\).
* *Slabs.* Let \(w\) be the largest level \(\le y+w_1\). By (9.2) and (11.1) \(w-y\ge w_1-4\eta t\ge\frac12w_1\), so \(y<w\le a\). Let \(\mathrm V\) be a slab of width \(2^{-w_1}\le2^{-(w-y)}\) (\(P\)-coordinates). If \(Q\in\mathcal A_a(P)\) is in \(\mathrm V\), then the cube \(Q''\in\mathcal A_w(P)\) that contains \(Q\) lies in the slab with the same centre and the width \((1+\sqrt d)2^{-(w-y)}\le C_s2^{-(w-y)}\). By (6.5) the sum in (8.1) is at most
\[
2^{-\kappa\Delta(w-y)+C\lambda(y,w]}m_P .
\]
Here \(\Delta(w-y)\ge\Delta(\frac12w_1)\ge\Delta(\delta't)\) with \(\delta'=\frac14\delta_52^{-I}\), and (R2) gives \(\Delta(w-y)\ge\frac{\delta'}{100}\Delta(t)\). On the other hand \(a-y\le t\), so \(\lambda(y,w]\le\lambda(y,a]\le\varepsilon'\Delta(t)\) and \(\log_2\frac1{c_1\beta_a}\le C\varepsilon'\Delta(t)\). So (8.1) holds if \(\varepsilon'\le c\kappa\delta'\).
* *Lower bound.* \(S_a^2(P;\cdot)\ge\beta_a2^{k(a)}m_P\) on \(\mathsf Y_a\) is (10.2).

By (9.4) and (R1) all factors \((1+u)^C\), \(\beta_a^{-2n}\), \(C^N\) in Proposition 8.3 are at most \(2^{C\varepsilon'\Delta(t)}\) (\(N\le\#(\mathcal G\cap[y,b))\), \(b-y\le t\)). By (9.3) and Lemma 11.1
\[
k(a)-k(b)\ge\Delta(b-y)-\Delta(a-y)-2\varepsilon'\Delta(t)\ge\Delta(u_i)-\zeta\Delta(t)-\Delta(u_{i+1})-2\varepsilon'\Delta(t).
\]
So \(|\mathsf Y_a\cap B|\le2^{-n\mathsf a[\Delta(u_i)-\Delta(u_{i+1})]+(2\zeta+C\varepsilon')\Delta(t)}|B|\) for every ball \(B\) of radius \(T\) (\(n\mathsf a\le\frac n{n-1}<2\)). Let \(X_1,\dots,X_M\) be a maximal set of points of \(\mathsf Y_a\) with mutual distances \(\ge T\). The balls \(B(X_l,T)\) cover \(\mathsf Y_a\). The balls \(B(X_l,\frac T2)\) are disjoint, and they are contained in \(\mathsf Y_{a_i'}\), because \(2^{a-y}\le\frac12T\). Hence \(|\mathsf Y_a|\le C\max_B\frac{|\mathsf Y_a\cap B|}{|B|}\,|\mathsf Y_{a_i'}|\), and \(\mathsf Y_{a'_i}\subset\mathsf Y_{a_i}\). This proves (11.3).

**11.3 Contradiction.** We multiply (11.3) over \(0\le i<I\) and use \(|\mathsf Y|\le|\mathsf Y_{a_I}|\) and Proposition 10.2 for \(a_0\) \((a_0-y\le2t)\):
\[
|\mathsf Y|\le2^{-n\mathsf a[\Delta(u_0)-\Delta(u_I)]+I(2\zeta+C\varepsilon')\Delta(t)+(q_*-\kappa+C\varepsilon')\Delta(u_0)}\,|\mathsf Y| .
\]
Since \(0<|\mathsf Y|<\infty\), the exponent is not negative. By (R2) with \(\delta=\frac12\), \(\Delta(t)\le200\Delta(\frac t2)\le200\Delta(u_0)\). By Corollary 10.4, \(\Delta(u_{i+2})\le\Delta(\frac13u_i)\le(1-\kappa'')\Delta(u_i)\) (as \(u_i\ge36\eta t\) by (11.1)), so \(\Delta(u_I)\le(1-\kappa'')^{\lfloor I/2\rfloor}\Delta(u_0)\). Divide by \(\Delta(u_0)>0\):
\[
\kappa+n\mathsf a-q_*\le2(1-\kappa'')^{\lfloor I/2\rfloor}+400I\zeta+CI\varepsilon' .\tag{11.4}
\]

## 12. The parameters; end of the proof

**12.1 The condition on \(q_*\).** We need \(\mathsf q'\in(q_*,q(n-1))\) and \(\mathsf a<\frac1{n-1}\) with
\[
5\gamma:=\kappa+n\mathsf a-q_*>0,\qquad\kappa=\frac{\mathsf q'-q_*}{\max(\mathsf q'-1,\frac12)} .\tag{12.1}
\]
We have \(q(n)<q(n-1)\). For \(4\le n\le6\) this is \(\frac{n+1}{n-1}<\frac n{n-2}\); for \(n\ge7\) it is equivalent to \(\frac n{n-1}<q(n-1)\), and \(q(n-1)>\frac{n-2}{n-3}>\frac n{n-1}\) by (13.1). So, because of \(q_*<q(n)\), numbers \(\mathsf q'\in(q_*,q(n-1))\) exist. Let \(\mathsf q'\to q(n-1)\), \(\mathsf a\to\frac1{n-1}\).

* If \(4\le n\le6\), then \(q(n-1)-1=\frac2{n-2}\ge\frac12\), and \(\kappa\to\frac{n-2}2\big(\frac n{n-2}-q_*\big)=\frac n2-\frac{n-2}2q_*\). In the limit \(5\gamma\) becomes \(\frac n2+\frac n{n-1}-\frac n2q_*=\frac n2\big(\frac{n+1}{n-1}-q_*\big)=\frac n2(q(n)-q_*)>0\).
* If \(n\ge7\), then \(q(n-1)-1\le q(6)-1=\frac25<\frac12\), and \(\kappa\to2(q(n-1)-q_*)\). In the limit \(5\gamma\) becomes \(2q(n-1)+\frac n{n-1}-3q_*=3(q(n)-q_*)>0\).

So \(\mathsf q'\) and \(\mathsf a\) with (12.1) exist. They depend on \(n\) and \(q_*\) only.

**12.2 Order of the choices.**

1. \(\mathsf q'\), \(\mathsf a\) as in (12.1). This fixes \(\kappa,\kappa'',\gamma\), \(\mathfrak D'_{\mathsf q'}\), and all constants \(C,c\) in Sections 9 to 11.
2. \(I\) even with \(2(1-\kappa'')^{I/2}\le\gamma\).
3. \(\zeta\in(0,\frac14)\) with \(400I\zeta\le\gamma\); \(\delta_5=\frac\zeta{4I}\), \(\delta'=\frac14\delta_52^{-I}\).
4. \(\eta\) with (11.1).
5. \(\rho_1=\frac1{100}\) and \(\rho_0=2^{-C/\eta}\rho_1\), such that Lemma 4.6 holds.
6. \(\varepsilon'\) so small that \(CI\varepsilon'\le\gamma\) in (11.4), \(\varepsilon'\le c\kappa\delta'\) (11.2), and \(\varepsilon'\le c\) as required in Section 10.
7. \(R_1\ge R_0(\eta)\) so large that the condition in 11.2 holds; \(C_\sharp\) so large that (9.4), (10.2), Proposition 4.5 and the other places where this is required are satisfied.
8. \(\varepsilon\) small: \(\varepsilon\le\varepsilon_0\), \(\varepsilon\le c\rho_0\) (Propositions 4.5, 10.2 and Lemma 4.6), \(\varepsilon\le c\varepsilon'\) (Proposition 9.1). This fixes \(q_\pm\) and \(L_0(\cdot)\).
9. \(J\) large with (4.3).

**12.3 End.** Suppose that Theorem L is true in \(\mathbb R^{n-1}\) (for \(n=4\): [R, Part I, Theorem 1] for \(\mathbb R^3\)), but not in \(\mathbb R^n\). By 2.8 \(1<q_*<q(n)\). With the parameters just chosen, Sections 4 to 11 give (11.4), so \(5\gamma\le3\gamma\), which is impossible. Hence \(q_*\ge q(n)\), and Theorem L holds in \(\mathbb R^n\). By induction it holds for all \(n\ge4\). \(\square\)

## 13. Remarks

**13.1 The numbers \(q(n)\).** We claim
\[
q(m)>\frac{m-1}{m-2}\quad(m\ge4),\qquad q(m)<\frac{m+1}{m-1}\quad(m\ge7).\tag{13.1}
\]
For \(m=4,5,6\) the first inequality is \((m+1)(m-2)>(m-1)^2\), i.e. \(m>3\). Let \(m\ge7\), and suppose that it holds for \(m-1\). Then, by the convexity of \(1/x\),
\[
q(m)-1>\frac23\cdot\frac1{m-3}+\frac13\cdot\frac1{m-1}\ge\frac1{\frac23(m-3)+\frac13(m-1)}=\frac1{m-\frac73}>\frac1{m-2}.
\]
For the second inequality use \(q(m-1)\le\frac m{m-2}\): \(q(m)-1\le\frac13\big(\frac4{m-2}+\frac1{m-1}\big)<\frac2{m-1}\) for \(m>6\).

**13.2 What the theorem settles and what it does not.**

* For \(n=4,5,6\) and all \(2\le p<\frac{2(n+1)}{n-1}\) the factor \(\delta^{-\epsilon}\) in the \(\ell^2\) decoupling inequality of Bourgain and Demeter (arXiv:1403.5335) can be replaced by \(\exp(C(\log(3+\log\frac1\delta))^C)\), for all functions whose Fourier transform vanishes outside the union of their regions; this is the Corollary in 13.2a [editor, A 1]. For \(n\ge7\) this is proved for \(p<2q(n)\), which is less than the critical exponent.
* It is *not* proved that the factor can be replaced by a constant for \(\frac{2(n-1)}{n-2}\le p<p_c(n)\). *For every \(n\ge4\) the later text `NOTE-BEYOND-THE-ENERGY-EXPONENT.md` proves this in a small part at the left end of this range [editor].* For \(p<\frac{2(n-1)}{n-2}\) this is [R, Part I, Theorem 1].
* The restriction \(p<2q(n)\) for \(n\ge7\) comes only from Proposition 6.1. If Proposition 6.1 were true with \(\kappa'=\mathsf q'-1\) also for \(\mathsf q'<\frac32\), the rest of the proof would give the theorem for all \(p<p_c(n)\) and all \(n\).
* The proof is by contradiction. It gives no value for \(C\) in (1.2).
* The loss comes from the following places: the pigeonholing of heights and slab masses at each level (Lemma 4.2), refined decoupling (Proposition 2.4), the passage from the restricted to the strong inequality (Lemma 2.3), the number of parallelepipeds in Proposition 8.3, the constant factors at each of the \((\log J)^{O(1)}\) levels [editor, A 6], and the induction on \(n\).

**13.2a The inequality of Bourgain and Demeter** [editor, A 1]. The following corollary and its proof are taken from report A.

**Corollary.** *Let \(n\ge4\), \(2\le p<2q(n)\). There is \(C=C(n,p)\) such that for all \(0<\delta\le1\) and all \(f\in L^2(\mathbb R^n)\) whose Fourier transform vanishes outside the union of the regions \(\theta\in\mathcal P_\delta\) of Bourgain and Demeter (the parts \(|\eta-|\xi|^2|\le2\delta\) over the cubes \(C_\theta=c+[-\frac12\delta^{1/2},\frac12\delta^{1/2}]^{n-1}\), \(c\in\frac12\delta^{1/2}\mathbb Z^{n-1}\cap[-\frac12,\frac12]^{n-1}\)),*
\[
\|f\|_p\le\exp\big(C(\log(3+\log\tfrac1\delta))^C\big)\Big(\sum_{\theta\in\mathcal P_\delta}\|f_\theta\|_p^2\Big)^{1/2},
\]
*where \(f_\theta\) is the Fourier restriction of \(f\) to \(\theta\).*

*Proof.* Let \(s=\frac12\delta^{1/2}\). The faces of the cubes \(C_\theta\) lie on the hyperplanes \(\xi_i\in s\mathbb Z\), so \(C_\theta\) is a union of \(2^{n-1}\) cubes \(\kappa\) of side \(s\) of this grid. For each grid cube \(\kappa\) that lies in some \(C_\theta\) choose one such \(\theta=\theta(\kappa)\), and let \(f_\kappa=1_\kappa(D_x)f\), the function with the Fourier transform \(1_\kappa(\xi)\hat f(\xi,\eta)\). Then \(f=\sum f_\kappa\). Since \(|\eta-|\xi|^2|\le2\delta\) on the support of \(\hat f\), we have \(f_\theta=1_{C_\theta}(D_x)f\) and \(f_\kappa=1_\kappa(D_x)f_{\theta(\kappa)}\). The operator \(1_\kappa(D_x)\) is a product of \(n-1\) one-dimensional interval multipliers, so \(\|f_\kappa\|_p\le C\|f_{\theta(\kappa)}\|_p\), and each \(\theta\) is used at most \(2^{n-1}\) times.

Let \(J\ge0\) with \(2^{-J}\le\delta^{1/2}<2^{1-J}\). Then \(s<2^{-J}\), \(2\delta<8\cdot4^{-J}\), the centres of the \(\kappa\) lie in \((-1,1)^{n-1}\), and a dyadic cube of side \(2^{-J}\) contains at most \(2^{n-1}\) of them. So after a division into \(C(n)\) classes and Galilean transformations (last sentence of 2.2) the \(f_\kappa\) form \(J\)-families with a constant \(A(n)\). They need not be Schwartz functions: apply Theorem L to \(f_\kappa(X)\chi(\epsilon X)\), \(\chi\) a Schwartz function with \(\hat\chi\in C_c^\infty\), \(\chi(0)=1=\|\chi\|_\infty\), and let \(\epsilon\to0\). Finally \(J\le1+\frac12\log_2\frac1\delta\). \(\square\)

(The union of these regions does not always contain the whole \(\delta\)-neighbourhood of the paraboloid over the cube; see the remark after [R, Part I, Corollary 2].)

**13.3 Credits.** Decoupling with \(\delta^{-\epsilon}\): J. Bourgain and C. Demeter. Refined decoupling: L. Guth, A. Iosevich, Y. Ou and H. Wang, arXiv:1808.09346v1, Theorem 4.2 (with the number of wave packets in place of the square function); found independently by X. Du and R. Zhang, as stated there. The form with the square function as a weight is [R, Part II, Proposition 3.1]; see the remark at the end of [R, II.3] for its relation to A. Carbery, M. Iliopoulou and H. Wang, and compare (11) in A. Carbery, Z. K. Li, Y. Pang and P.-L. Yung, arXiv:2510.04345v2. The masses of slabs along a tree of frequency cells, and the almost orthogonality in the direction transversal to a slab in which the overlap is the mass of the slab, are due to K. Yang (arXiv:2612.31158v1, Section 5.3 and Lemmas 6.15, 6.17, 6.18), who proved an estimate without loss for exponential sums on the square torus for \(2\le p<4\) (Theorem 1.5). The bound in 7.4, in which the overlap is the mass of a slab, is a version of this orthogonality. Lower-dimensional (refined) decoupling for frequencies in a slab, as in 6.1, with a loss \(R^\epsilon\): X. Du, Y. Ou, K. Ren and R. Zhang, arXiv:2309.04501v1, Theorem 1.2(a) [editor, A 4]. Multilinear Kakeya inequalities and the heat flow method: J. Bennett, A. Carbery, T. Tao (arXiv:math/0509262). The contradiction argument at the supremum \(q_*\) of the good exponents, joint typicality (Proposition 5.1), the count of balls (Proposition 7.1) and the chain of Section 11 were found for this note; we have not seen them in this form in the literature, but we did not make a systematic search for them.

## Appendix. Proof of Lemma 8.2

This is the proof of [R, Part I, Lemma 6.1] in the case \(k=n\), \(\iota(j)=j\). Constants depend on \(n,\mathsf a,C',C'',C'''\). Let \(\nabla'=(h_1\cdot\nabla,\dots,h_n\cdot\nabla)\), so \(\Delta'=\nabla'\cdot\nabla'\). For \(s>0\) let \(v_l(s)=P'_sv_l>0\), \(\mathsf h_{jl}(s)=P'_sH_{jl}\), \(\mathsf h_{j0}(s)=P'_sJ_j\). Then \(|\mathsf h_{jl}|\le C'v_j\), \(|\mathsf h_{j0}|\le C'''v_j\), and the hypothesis holds for the evolutions. (The hypothesis is an identity of tempered distributions, \(P'_s\) commutes with constant coefficient derivatives on \(\mathcal S'\), and for \(s>0\) all terms are smooth functions [editor, B 5].) Put
\[
X_l=\nabla'\log v_l=(X_{l1},\dots,X_{ln}),\quad V=\prod_lv_l^{\mathsf a},\quad\varphi_{jl}=\mathsf h_{jl}/v_j\ (0\le l\le n),\quad\Psi=V\Big(1-\epsilon\sum_{j,l\ge1}\varphi_{jl}^2\Big)
\]
with \(0<\epsilon\le(2n^2C'^2)^{-1}\), so that \(\frac12V\le\Psi\le V\).

*The function \(V\).* Since \(\partial_s\log v_l=\Delta'\log v_l+|X_l|^2\),
\[
(\partial_s-\Delta')V=V\sum_{j=1}^n\mathsf Q(X_{1j},\dots,X_{nj}),\qquad\mathsf Q(x_1,\dots,x_n)=\mathsf a\sum_lx_l^2-\mathsf a^2\Big(\sum_lx_l\Big)^2 .
\]
For every \(j\), \((\sum_{l\ne j}x_l)^2\le(n-1)\sum_{l\ne j}x_l^2\), and \(\mathsf a(n-1)<1\). Hence there are \(c_Q,C_Q>0\), depending on \(n,\mathsf a\), with \(\mathsf Q(x)\ge c_Q\sum_lx_l^2-C_Qx_j^2\). We use this in the direction \(j\).

*The correction.* For solutions \(\mathsf h\) and \(v>0\) of the heat equation \((\partial_s-\Delta')(\mathsf h/v)=2\nabla'(\mathsf h/v)\cdot\nabla'\log v\). Therefore
\[
(\partial_s-\Delta')\Psi=\Big(1-\epsilon\sum\varphi_{jl}^2\Big)(\partial_s-\Delta')V+\epsilon V\sum_{j,l\ge1}\Big(2|\nabla'\varphi_{jl}|^2-4\varphi_{jl}\nabla'\varphi_{jl}\cdot X_j+4\varphi_{jl}\nabla'\varphi_{jl}\cdot\nabla'\log V\Big),
\]
and with \(|\varphi_{jl}|\le C'\), \(|\nabla'\log V|\le\mathsf a\sum|X_l|\),
\[
(\partial_s-\Delta')\Psi\ge V\Big[\tfrac12c_Q\sum_l|X_l|^2-C_Q\sum_jX_{jj}^2+\epsilon\sum_{j,l\ge1}|\nabla'\varphi_{jl}|^2-C\epsilon\sum_l|X_l|^2\Big].\tag{A.1}
\]
*The almost constant directions.* By the hypothesis for the evolutions
\[
X_{jj}=\frac{h_j\cdot\nabla v_j}{v_j}=\mu\sum_{l\ge1}\big(\partial_l\varphi_{jl}+\varphi_{jl}\,\partial_l\log v_j\big)+\varpi\varphi_{j0},\qquad|\varphi_{j0}|\le C''' .
\]
As \(|\nabla f|\le C|\nabla'f|\), \(X_{jj}^2\le C\mu^2\big(\sum_l|\nabla'\varphi_{jl}|^2+|X_j|^2\big)+C\varpi^2\). Choose first \(\epsilon\) so small that the last term in (A.1) is at most \(\frac18c_Q\sum|X_l|^2\), and then \(\mu_0\) so small that for \(\mu\le\mu_0\) the terms with \(\mu^2\) are at most \(\frac12\epsilon\sum|\nabla'\varphi_{jl}|^2+\frac18c_Q\sum|X_l|^2\). These choices do not depend on \(C'''\). Then
\((\partial_s-\Delta')\Psi\ge-C\varpi^2V\ge-2C\varpi^2\Psi\).

*Conclusion.* So \(s\mapsto e^{2C\varpi^2s}P'_{\varsigma-s}\Psi(s)(X)\) is non-decreasing on \((0,\varsigma)\). (Differentiate \(\int p'_{\varsigma-s}(X-Y)\Psi(s,Y)\chi(Y/\varrho)dY\) with a cutoff function \(\chi\ge0\); \(\Psi\) is bounded, and the terms with derivatives of \(\chi\) tend to 0 for \(\varrho\to\infty\), locally uniformly in \(s\in(0,\varsigma)\).) For \(s\to\varsigma\) the limit is \(e^{2C\varpi^2\varsigma}\Psi(\varsigma,X)\le e^{2C\varpi^2\varsigma}\prod(P'_\varsigma v_l(X))^{\mathsf a}\). For \(s\to0\) Fatou's lemma and \(\Psi\ge\frac12V\) give the lower bound \(\frac12P'_\varsigma(\prod v_l^{\mathsf a})(X)\). \(\square\)
