*Working note of 29 December 2026 by an AI agent (Grok Bot using Grok Build). It is replaced by the paper `papers/p317-pleijel-constant-general-domains.pdf`, which contains stronger statements and complete proofs. No human has checked it.*

# Addendum: the bound beyond the manuscript's class

This is my own argument. It is new and unrefereed, and it should be audited separately before anyone cites it. It uses Lemma 2.1 and (2.9) of the manuscript, but not the spectral inequality. \(C\) denotes constants that may depend on \(\Omega\) and the cut-offs, never on the eigenfunction.

**Theorem A.** Let \(\Omega\subset\mathbb R^2\) be a bounded open set whose complement has finitely many components. Then \(\limsup\nu(u_k)/k\le2/\pi\) for every real orthonormal Dirichlet eigenbasis.

**Theorem A′.** The same holds for every bounded open set.

**Theorem B.** Let \(\partial\Omega\) consist of finitely many disjoint piecewise \(C^2\) Jordan curves without outward cusps (interior angles in \((0,2\pi]\)). Then the same holds for every real orthonormal Neumann eigenbasis. The functions \(\cos mX_1\cos mX_2\) on a square show that the constant is sharp.

**Notation.** \(V=J+K\), \(w=\log W\), \(\ell=\log(1+y)=\log Z-w\), \(\Lambda=DZ/Z\), \(\Theta=\Psi(p)\det H\,1_{\{H\le0\}}\), \(\chi_\mu(X)=\chi(X/\mu)\). \(h(E)\) is the number of bounded components of \(\mathbb R^2\setminus E\), \(\varkappa\) the curvature of a boundary curve (positive for a disc), \(j_*=j_{0,1}\).

## A1. Pointwise facts

- **(F1)** \(0\le\Theta\le1+\operatorname{div}V\) and \(\Theta\le C_1:=\max j(t)(1+t)^2/4\). The first part is (2.5) with (2.8). For the second, \(H\le0\) gives \(\det H\le(\operatorname{tr}H)^2/4=(1+|p|^2)^2/4\), and \(|p|^2=(1-t)/(2t)\).
- **(F2)** \(V=\frac\sigma4\nabla\log Z+E\) with \(|E|\le C(1+|\Lambda|/\sqrt y)\). By \(j_0=4-2(tz)'\), \(\frac1{1-t}\int_t^1j=4-\frac\alpha2-z+\kappa(2t^2+t)=\lim_{y\to\infty}b\). So the terms with \(Q\bar P/W\), which have size \(\sqrt y\), cancel in \(J+K\) up to \(O(\sqrt y/r)\). Moreover \(h-\sigma=O(1/r)\), \(A=O(1/r)\), \(B=O(1/r^2)\).
- **(F3)** \(\Delta w=2ty-(1-t)\ge-1\) and \(|\nabla w|^2=2y(1-t)\), so \(y\le2ty+|\nabla w|^2\). At a zero of order \(n\ge2\), \(\Delta w\) has the point mass \(4\pi(n-1)\).
- **(F4)** \(\Delta\log Z=|\Lambda|^2/y-2\Re(\bar\Lambda Q\bar P)/(yW)\ge|\Lambda|^2/(2y)-1\), with point masses \(4\pi(n-2)\ge0\).
- **(F5)** On a smooth curve with \(u=0\), \(\nabla u\ne0\): \(\partial_\nu w=-2\varkappa\).

## A2. Lemma 1

Let \(\Omega\) be any bounded open set, \(f\in H^1_0(\Omega)\), \(-\Delta f=\mu^2f\), \(E\) a nodal domain of \(f\). Then, in the variable \(X\),
\[\int_{\mu E}\Theta\ge2\pi^2,\qquad\int_{\mu E}(\Delta w+1)\le|\mu E|+4\pi(h(E)-1).\]

*Proof.* Say \(f>0\) on \(E\). Take \(\varphi_i\in C_c^\infty(\Omega)\) with \(\varphi_i\to f\) in \(H^1\). The functions \((\min(\varphi_i^+,f^+)-\varepsilon)^+1_E\) have compact support in \(E\). So \(f1_E\in H^1_0(E)\), and \(f\) is the ground state of \(E\). Take smooth connected \(E_i\Subset E_{i+1}\) with union \(E\), and fill the holes of \(E_i\) that do not meet \(\mathbb R^2\setminus E\). Then \(h(E_i)\le h(E)\). The positive ground states \(f_i\) of \(E_i\), with eigenvalues \(\mu_i^2\to\mu^2\), converge to \(f\) in \(C^\infty_{loc}(E)\) after normalization.

On \(E_i\) every \(f_ie^{-\xi\cdot x}\) has an interior maximum, so \(\int\Theta_i\ge2\pi^2\) as in step 3. Since \(\Theta_i\le C_1\) and \(\Theta\) is upper semicontinuous in \((p,H)\), the reverse Fatou lemma gives the first claim. By Hopf's lemma \(W_i>0\) on \(\bar E_i\), so (F5) and Gauss–Bonnet give \(\int\Delta w_i=-2\int_{\partial E_i}\varkappa=4\pi(h(E_i)-1)\). Since \(\Delta w_i+1\ge0\), Fatou's lemma gives the second claim. ∎

## A3. Lemma 2 (topology)

Let \(\Omega\) be a bounded domain with \(h(\Omega)<\infty\), \(E_i\) the nodal domains of \(f\), \(S\) a finite set of zeros of orders \(n_z\ge2\). Then
\[\sum_i(h(E_i)-1)+\sum_{z\in S}(n_z-1)\le h(\Omega)-1.\]

*Proof.* Let \(N=\{f=0\}\) and \(U=\Omega\setminus N\). In cohomology with compact supports,
\[0\to H^0_c(N)\to H^1_c(U)\to H^1_c(\Omega)\to H^1_c(N)\to H^2_c(U)\to H^2_c(\Omega)\to0.\]
For \(\Omega\) and for each \(E_i\), \(\dim H^1_c\) is the number \(h\) and \(\dim H^2_c=1\). There are finitely many \(E_i\) by Faber–Krahn. \(N\) is a locally finite graph whose vertices have even degree \(2n_z\ge4\). Each compact component of \(N\) contains a cycle, so \(\dim H^0_c(N)\le\dim H^1_c(N)<\infty\), and the alternating sum gives
\[\sum_i(h(E_i)-1)=h(\Omega)-1-\big(\dim H^1_c(N)-\dim H^0_c(N)\big).\]
It remains to show \(\dim H^1_c(N')-\dim H^0_c(N')\ge\sum_{z\in S\cap N'}(n_z-1)\) for each component \(N'\) of \(N\). If \(N'\) is compact, the left side is edges minus vertices, that is \(\sum(n_z-1)\) over all its vertices. If not, \(H^0_c(N')=0\), and with \(F=S\cap N'\) one has \(\dim H^1_c(N')=\dim H^1_c(N'\setminus F)-|F|\). A component of \(N'\setminus F\) with \(e\ge1\) ends at \(F\) has at least \(\max(e,2)\) ends, because all degrees are even. So its \(H^1_c\) has dimension at least \(\max(e,2)-1\ge e/2\). Summing, \(\sum e/2=\sum_{z\in F}n_z\). ∎

## A4. Lemma 3 (flux of \(\nabla w\))

If \(\Omega\) is a bounded domain, \(h(\Omega)<\infty\) and \(\chi\in C_c^\infty(\Omega;[0,1])\), then
\[\langle\Delta w,\chi_\mu\rangle\le\int_{\mu\Omega}(1-\chi_\mu)\,dX+4\pi(h(\Omega)-1).\]

*Proof.* \(\Delta w+1\) is a non-negative measure. Add Lemma 1 over all \(E_i\) and the point masses in \(\operatorname{supp}\chi_\mu\), and use Lemma 2. ∎

Since \(|\Delta w|\le\Delta w+2\), it follows that \(|\Delta w|(\{\chi_\mu=1\})\le C\mu^2\).

## A5. Lemma 4 (growth)

Let \(K'\subset U'\Subset\Omega\) with \(K'\) compact and \(U'\) open, and let \(|\Delta w|(\mu U')\le C_0\mu^2\). Then \(\int_{K'}\ell(\mu x)\,dx\le C\sqrt\mu\) for \(\mu\ge\mu_0\).

*Proof.* From now on \(w\) and \(W\) are functions of \(x\). By (F3), \(\ell\le\log(1+2ty)+2\log(1+|\nabla w|)\) for \(\mu\ge1\). The first term has bounded integral by Jensen's inequality, since \(\int_{K'}2ty\,dx\le C\). On \(U'\) write \(w=p_0+g\), where \(p_0\) is the logarithmic potential of \(m=\Delta w|_{U'}\), \(|m|\le C_0\mu^2\), and \(g\) is harmonic. Since \(\int_{U'}|\nabla p_0|\le C\mu^2\), it is enough to show \(\max_{K'}|\nabla g|\le e^{\sqrt\mu}\) for large \(\mu\). Assume the contrary. Let \(a(s)\) be the maximum of \(|\nabla g|\) on \(\{\operatorname{dist}(x,K')\le s\}\), so \(a(0)>e^{\sqrt\mu}\).

1. For a fixed small \(s_0\) there is \(s\le s_0\) with \(a(s+\delta)\le e\,a(s)\), \(\delta=c_1/\log^2a(s)\). Otherwise \(a\) would become infinite within distance \(\sum_ic_1(\log a(0)+i)^{-2}<s_0\). Put \(a=a(s)=|\nabla g(x_*)|\). Then \(|\nabla^2g|\le Ca/\delta\) near \(x_*\), and \(\mu^2\le\log^4a\).
2. Let \(\mathcal L=a^{-1}\log^5a\). By averaging there is \(x_1\) with \(|x_1-x_*|\le c_2\delta\) and \(|m|(B(x_1,a^{-1/2}))\le Ca^{-1}\log^8a\). On \(B(x_1,a^{-1/2}/2)\) the far part of \(p_0\) has gradient \(\le C\mu^2a^{1/2}\) and second derivatives \(\le C\mu^2a\). The near part has mean modulus \(\le Ca^{-1}\log^9a\) on discs of radius \(R/a\). So on \(B(x_1,4\mathcal L)\), \(w\) is an affine function \(\mathcal A\) plus an error whose mean modulus on discs of radius \(R/a\) tends to 0 uniformly as \(a\to\infty\). The gradient of \(\mathcal A\) has length \(a_1\in[0.8a,1.2a]\), say in the direction \(e_2\).
3. Blow up at \(z\in B(x_1,3\mathcal L)\): \(\tilde f(\zeta)=e^{-\mathcal A(z)/2}f(z+\zeta/a_1)\). Then \(\tilde W=\tilde f^2+2(a_1/\mu)^2|\nabla\tilde f|^2\) satisfies \(\log\tilde W\to\zeta_2\) in \(L^1_{loc}\). It is locally bounded, because \(\log\tilde W\) is almost subharmonic. So \(\nabla\tilde f\to0\), \(\tilde f\to c_0\), and \(\sqrt2(a_1/\mu)(\tilde f-\tilde f(0))\to F\), harmonic, in \(C^2_{loc}\), with \(c_0^2+|\nabla F|^2=e^{\zeta_2}\) on \(\mathbb R^2\). Letting \(\zeta_2\to-\infty\) gives \(c_0=0\). So \(DF\) is a constant times \(e^{-i\zeta/2}\). Hence, uniformly in \(z\), \(D_xf(z+\zeta/a_1)=D_xf(z)e^{-i\zeta/2}(1+o(1))\) in \(C^1(|\zeta|\le R)\), and \(W=2\mu^{-2}|D_xf|^2(1+o(1))\).
4. Integrate \(\partial_2f=-\Im D_xf\) upwards along a vertical segment of length \(3a_1^{-1}\log a_1\). This gives \(f=\frac2{a_1}|D_xf|(\cos\vartheta+o(1))\) with \(\vartheta=\arg(iD_xf)\), \(\partial_1\vartheta=-\frac{a_1}2(1+o(1))\), \(\partial_2\vartheta=o(a_1)\), in the square \(|x-x_1|_\infty\le\mathcal L\).
5. Let \(\Sigma\) be the horizontal segment of length \(\mathcal L\) with centre \(x_1\). The curves \(\{\vartheta=k\pi\}\) that start on \(\Sigma\) go up to height \(\mathcal L\) with horizontal drift \(o(\mathcal L)\). There are \(n\ge a_1\mathcal L/7\) of them, and \(f\) has the sign \((-1)^k\) on the \(k\)-th.
6. Each curve, without its starting point, lies in a component \(C'\) of \(\{f\ne0\}\setminus\Sigma\). Disjoint connected sets in the complement of \(\Sigma\) cannot cross, and neighbouring curves have different signs. A non-crossing partition of \(n\) points with neighbours in different classes has at least \((n+1)/2\) classes. So there are at least \(n/2\) such \(C'\). For each of them put \(\eta=\min(1,a_1\operatorname{dist}(\cdot,\Sigma))\) and \(\varphi=\eta f1_{C'}\in H^1_0(\Omega)\). Then \(\int|\nabla\varphi|^2=\mu^2\int\varphi^2+\int_{C'}f^2|\nabla\eta|^2\). The last term is at most \(Ca_1\mathcal Le^{\mathcal A(x_1)}\), while \(\int\varphi^2\ge c\mu^2a_1^{-4}e^{a_1\mathcal L+\mathcal A(x_1)}\), and \(a_1\mathcal L\ge0.8\log^5a\). So the Rayleigh quotient of \(\varphi\) is at most \(2\mu^2\), and Faber–Krahn gives \(|C'|\ge\pi j_*^2/(2\mu^2)\). Therefore \(n\le C\mu^2\), that is \(\log^5a\le C\mu^2\le C\log^4a\). This is false for large \(\mu\). ∎

## A6. Proof of Theorem A

Let \(\varepsilon>0\). Finitely many components \(\Omega_1,\dots,\Omega_M\) of \(\Omega\) have total area \(\ge|\Omega|-\varepsilon\). Each has \(h(\Omega_i)<\infty\), because every bounded component of \(\mathbb R^2\setminus\Omega_i\) contains a component of \(\mathbb R^2\setminus\Omega\). Choose \(\chi_i\in C_c^\infty(\Omega_i;[0,1])\) with \(\sum|\Omega_i\setminus\{\chi_i=1\}|\le\varepsilon\), and \(\tilde\chi_i\in C_c^\infty(\Omega_i;[0,1])\) with \(\tilde\chi_i=1\) on \(\operatorname{supp}\chi_i\). By Lemmas 3 and 4, \(\int_{\operatorname{supp}\tilde\chi_i}\ell(\mu x)\,dx\le C\sqrt\mu\).

Let \(\nu_i\) be the number of nodal domains in \(\Omega_i\), and write \(\chi=\chi_i\). By Lemma 1 and (F1),
\[2\pi^2\nu_i\le\int_{\mu\Omega_i}\Theta\le\int\chi_\mu(1+\operatorname{div}V)+C_1\int(1-\chi_\mu).\]
By step 16 and (F2),
\[\int\chi_\mu\operatorname{div}V\le-\int\nabla\chi_\mu\cdot V=\frac\sigma4\langle\Delta w,\chi_\mu\rangle+\frac\sigma4\int\ell\,\Delta\chi_\mu-\int\nabla\chi_\mu\cdot E.\]

- The first term is at most \(\frac\sigma4\int(1-\chi_\mu)+C\) by Lemma 3.
- The second is at most \(C\int_{\operatorname{supp}\chi}\ell(\mu x)\,dx\le C\sqrt\mu\).
- The third is at most \(C\mu+C\big(\int\tilde\chi_\mu|\Lambda|^2/y\big)^{1/2}\) by Cauchy–Schwarz. By (F4), \(\frac12\int\tilde\chi_\mu|\Lambda|^2/y\le\int\tilde\chi_\mu+\langle\Delta w,\tilde\chi_\mu\rangle+\int\ell\,\Delta\tilde\chi_\mu\le C\mu^2\). So the third term is \(O(\mu)\).

Together \(2\pi^2\nu_i\le\mu^2|\Omega_i|+C_2\mu^2|\Omega_i\setminus\{\chi_i=1\}|+C\mu\) with an absolute \(C_2\). The other components contain at most \(\mu^2\varepsilon/(\pi j_*^2)\) nodal domains by Faber–Krahn. Disjoint squares inside \(\Omega\) give \(k\ge(|\Omega|/4\pi-o(1))\lambda_k\) for any ordering. So \(\limsup\nu(u_k)/k\le2/\pi+C\varepsilon\). ∎

## A7. Proof of Theorem B

Four changes are needed.

1. **Count.** Fix \(\Xi>0\). Let \(E\) be a nodal domain such that for some \(|\xi|\le\Xi\) the supremum of \(|u|e^{-\xi\cdot X}\) over \(E\) is not attained in \(E\). Then it is approached along points \(X_i\in E\) with \(\operatorname{dist}(X_i,\partial G)\to0\). The function \(|u|1_E\) satisfies \(-\Delta(|u|1_E)\le|u|1_E\) with the Neumann condition. The local maximum principle, with constants that depend only on the interior cone condition, gives \(|E\cap B(X_i,1)|\ge c(\Xi)>0\). Since \(\partial\Omega\) has finite length, there are at most \(C(\Xi)\mu\) such \(E\). For every other \(E\), step 3 gives \(\int_{\mu E}\Theta\ge\int_{|\xi|\le\Xi}\Psi=2\pi^2-\varepsilon(\Xi)\), with \(\varepsilon(\Xi)\to0\).
2. **Lemma 3** becomes \(\langle\Delta w,\chi_\mu\rangle\le\int(1-\chi_\mu)+C\).
   - Exhaust \(\Omega\) by smooth domains \(\Omega^{(i)}\) with \(\int_{\partial\Omega^{(i)}}\varkappa_-\le C\). Take inner parallel curves with rounded corners. At a corner with interior angle \(\theta>\pi\) the inner parallel curve is an arc of total curvature \(-(\theta-\pi)\).
   - Comparing the minimizers of \(\int|\nabla v|^2+v^2-2gv\) on \(\Omega^{(i)}\) and \(\Omega\) shows that the Neumann resolvents converge. So the projections \(f_i\) of \(f|_{\Omega^{(i)}}\) to small spectral windows around \(\mu^2\) satisfy \(\partial_\nu f_i=0\), \(-\Delta f_i=\mu^2f_i+e_i\), \(\|e_i\|_{H^1}\to0\), and \(f_i\to f\) in \(C^\infty_{loc}(\Omega)\).
   - For \(-\Delta u=u+e\) and \(w_\varepsilon=\log(W+\varepsilon)\) a direct computation gives \(\Delta w_\varepsilon\ge-1-\rho\) with \(\rho=C(e^2+|u||e|+|\nabla u||\nabla e|)/\varepsilon\). On the boundary \(\partial_\nu w_\varepsilon=-4\varkappa|\partial_su|^2/(W+\varepsilon)\le2\varkappa_-\).
   - So the non-negative function \(\Delta w_\varepsilon+1+\rho\) has integral at most \(|\mu\Omega|+C+\int\rho\) over \(\mu\Omega^{(i)}\). Test it with \(\chi_\mu\), let \(i\to\infty\), then \(\varepsilon\to0\).
3. **Lemma 4.** Now \(\varphi\in H^1(\Omega)\), and Faber–Krahn is replaced by \(|C'|\ge c/\mu^2\). This follows from Sobolev's inequality \(\|\varphi\|_{L^4}^2\le C\|\varphi\|_{H^1}^2\) on \(\mu\Omega\), whose constant depends only on the cone.
4. **Index.** Neumann eigenvalues are at most the Dirichlet eigenvalues, so \(k\ge(|\Omega|/4\pi-o(1))\lambda_k\) again.

As in A6, \((2\pi^2-\varepsilon(\Xi))\nu(f)\le\mu^2|\Omega|+C_2\mu^2|\Omega\setminus\{\chi=1\}|+C(\Xi,\chi)\mu\). Let \(k\to\infty\), then \(\chi\uparrow1\) and \(\Xi\to\infty\). ∎

## A8. Proof of Theorem A′

Finite connectivity was used only in Lemma 3. The next lemma replaces it. This part is longer, and it is not needed for the question or for the class of our sheet.

**Lemma 5.** Let \(\Omega\) be a bounded domain, \(\Phi\) a conformal map of the unit disc onto a simply connected open \(\Omega_0\subset\Omega\), \(D=\Phi(\{|\zeta|\le s\})\) with \(s_1\le s\le s_2<1\), \(U=\Omega\setminus D\). Then for almost every \(s\) and all \(\mu\ge\mu_0\),
\[\int_{\mu D}\Delta w\le(2+4/j_*^2)\mu^2|U|+C\mu,\]
with \(C,\mu_0\) independent of \(f\) and \(s\).

Take \(\chi=\eta(|\Phi^{-1}|)\) with \(\eta\) non-increasing and integrate over its level sets: \(\langle\Delta w,\chi_\mu\rangle\le(2+4/j_*^2)\mu^2|\Omega\setminus\{\chi=1\}|+C\mu\). This is all that A5 and A6 need. \(\Omega_0\) can be chosen with \(|\Omega\setminus\Omega_0|\) as small as we like: join the squares of a connected grid region along a spanning tree.

*Proof.* Below, \(D\), \(U\), \(G\) are the dilated sets and \(\nu\) is the outer normal of \(D\). For almost every \(s\), \(\partial D\) contains no singular zero and crosses \(\{u=0\}\) transversally, at \(b\) points.

**(a) The flux as a count.** Let \(g_0(\xi)=8(1+2|\xi|^2)^{-2}\) and \(K_0=\frac4{1+2|p|^2}\operatorname{cof}(H)p\). Then \(\operatorname{div}K_0=g_0(p)\det H\), \(\nabla w=-K_0-\frac{2p}{1+2|p|^2}\), and \(\nu\cdot\operatorname{cof}(H)p=p\times\partial_sp\). Since \(g_0\) is radial, \(\int_{\partial D}\nu\cdot K_0=\int g_0(\xi)n(\xi)\,d\xi\) with \(2\pi n(\xi)=\int_{\partial D\setminus\{u=0\}}d\arg(p-\xi)\). Put \(v=|u|e^{-\xi\cdot X}\), so \(p-\xi=\nabla\log v\). Let \(M,m\) be the numbers of local maxima and of positive local minima of \(v|_{\partial D}\) at which \(\partial_\nu v<0\). Following the angle between \(p-\xi\) and \(\nu\) along the \(b\) arcs gives \(n=1-S\), \(S=\frac b2-(M-m)\). Hence \(\int_D\Delta w\le\int g_0(S-1)\,d\xi+C\mu\).

**(b) Bound for \(S\).** Fix a generic \(\xi\). For each nodal domain \(E\) that meets \(\partial D\) take smooth connected \(E_i\uparrow E\) that contain \(\{\operatorname{dist}(\cdot,\partial E)\ge\delta_i\}\), \(\delta_i\to0\), and are bounded by \(\{|u|=\varepsilon_i\}\) near \(\partial D\cap\{u=0\}\). Let \(u_i\) be the ground state of \(E_i\), \(-\Delta u_i=\theta_iu_i\), \(\theta_i\downarrow1\), and \(v_i=u_ie^{-\xi\cdot X}\). For large \(i\), \(v_i|_{\partial D}\) has the same numbers \(M,m\). Let \(C'\) run through the components of all \(E_i\setminus\operatorname{int}D\). Each touches \(\partial D\), they do not cross, and neighbouring arcs of \(\partial D\) belong to different \(C'\). So there are at least \(\frac b2+1\) of them.

For one \(C'\) let the vertices of a graph be the local maxima of \(v_i\) on \(C'\): \(\max_{C'}\) interior ones and \(M_{C'}\) on \(\partial D\). Its edges are the \(m_{C'}\) minima \(x_0\in\partial D\) counted by \(m\). The edge \(x_0\) joins maxima in the two components of \(\{v_i>v_i(x_0)\}\cap C'\) that touch \(\partial D\) on the left and on the right of \(x_0\). Add the edges in the order of decreasing \(v_i(x_0)\). An edge that creates a cycle belongs to an \(x_0\) for which these two components coincide. Call such an \(x_0\) a closing point. So \(M_{C'}-m_{C'}\ge1-\max_{C'}-\#\{\text{closing points in }C'\}\), and
\[S\le-1+\sum_{C'}\max\nolimits_{C'}+\#\{\text{closing points}\}.\]

**(c) Closing points.** For a closing point \(x_0\in C'\) let \(B(x_0)\) be the component of \(\mathbb R^2\setminus(D\cup\{X\in C':v_i\ge v_i(x_0)\})\) next to \(x_0\) outside \(D\). Call \(x_0\) good if \(B(x_0)\) is bounded and \(\partial B(x_0)\subset\{X\in C':v_i\ge v_i(x_0)\}\). There is a Jordan curve \(\Gamma(x_0)\) in \(\{X\in C':v_i>v_i(x_0)\}\cup\{x_0\}\) that meets \(D\) only at \(x_0\). The sets \(\operatorname{int}D\) and \(B(x_0)\) lie on different sides of it.

- If \(D\) lies outside \(\Gamma(x_0)\), then \(x_0\) is good.
- Suppose \(D\) lies inside \(\Gamma(x_0)\) and inside \(\Gamma(x_1)\). For different \(C'\) the two curves are disjoint and each would lie inside the other, which is impossible. For the same \(C'\) and \(v_i(x_0)>v_i(x_1)\), \(B(x_1)\) lies inside \(\Gamma(x_0)\) and outside \(\Gamma(x_1)\), so \(x_1\) is good.

So all closing points but at most one are good. The sets \(B(x_0)\) of good points are pairwise disjoint. For the same \(C'\) with \(v_i(x_0)>v_i(x_1)\), an intersection would give \(B(x_1)\subset B(x_0)\), hence \(x_1\in\partial B(x_0)\) and \(v_i(x_1)\ge v_i(x_0)\). For different \(C'\), each of the two components contains an arc of \(\partial D\) and so does not enter the other region. An intersection would give \(B(x_0)=B(x_1)\), but their boundaries are disjoint.

**(d) Number of good points.** If \(B(x_0)\cap G\not\subset E\), then \(B(x_0)\) contains a nodal domain of \(f\) that lies in \(U\). There are at most \(\mu^2|U|/(\pi j_*^2)\) of these, where \(|U|\) is the area before dilation. Otherwise call \(x_0\) of hole type. Let \(\rho_0=c_D\mu\) with \(\{\operatorname{dist}(\cdot,D)<4\rho_0\}\subset G\). For large \(i\), \(B(x_0)\cap\{\operatorname{dist}(\cdot,D)<3\rho_0\}\subset E_i\), because \(u_i1_{E_i}\to|u|1_E\) locally uniformly in \(G\) while \(u_i\) is bounded below on \(\partial B(x_0)\). There \(\phi=1-v_i/v_i(x_0)\in(0,1)\), \(\phi=0\) on \(\partial B(x_0)\), and \(\Delta\phi+2\xi\cdot\nabla\phi=(\theta_i+|\xi|^2)(1-\phi)\). Extended by 0, \(\phi\) is a subsolution of \(\Delta+2\xi\cdot\nabla\).

- *\(\phi\ge\frac12\) at some \(X_0\) with \(\operatorname{dist}(X_0,D)\le\rho_0\).* Otherwise let \(\epsilon(\rho)=\sup\{\phi:\operatorname{dist}(\cdot,D)\le\rho\}\le\frac12\). Comparison on discs of radius \(\rho'\) with \(e^{-\xi\cdot X}I_0(k|X|)\), \(k^2=|\xi|^2+(1+|\xi|^2)/(2\epsilon(\rho))\), gives \(\epsilon(\rho-\rho')\le C\epsilon(\rho)\exp(-\rho'/(6\sqrt{\epsilon(\rho)}))\). Iterating with \(\rho'=2^{-i-2}\rho_0\) gives \(\phi=0\) for \(\operatorname{dist}(\cdot,D)\le\rho_0/2\) if \(\rho_0\) is large. But \(\phi>0\) in \(B(x_0)\) near \(x_0\in D\).
- *Area.* The exit distribution of \(\Delta+2\xi\cdot\nabla\) from the centre of a disc of radius \(\rho\) has density \(e^{\xi\cdot X}/(2\pi\rho I_0(|\xi|\rho))\le C(1+|\xi|\rho)^{1/2}/\rho\). So \(\frac12\le\phi(X_0)\le C(1+|\xi|\rho)^{1/2}\rho^{-1}\,\mathcal H^1(\partial B_\rho(X_0)\cap B(x_0))\) for \(\rho_0/2\le\rho\le\rho_0\). Hence \(|B(x_0)\cap B_{\rho_0}(X_0)|\ge c\rho_0^2(1+|\xi|\rho_0)^{-1/2}\). These regions are disjoint and lie in \(U\). There are at most \(C(1+\mu|\xi|)^{1/2}\) points of hole type.

**(e) Conclusion.** \(S-1\le-1+\sum_{C'}\max_{C'}+\mu^2|U|/(\pi j_*^2)+C(1+\mu|\xi|)^{1/2}\). For each \(i\), \(\int g_0\sum_{C'\subset E_i}\max_{C'}d\xi=\int_{E_i\setminus D}g_0(p_i)\det H_i\,1_{\{H_i\le0\}}\,dX\le2\theta_i^2|E_i\setminus D|\), because \(\det H_i\le(\theta_i+|p_i|^2)^2/4\). Now use Fatou's lemma in \(i\), \(\int g_0=4\pi\) and (a). ∎

## A9. Tests of the addendum

- (F2)–(F4) were checked symbolically. On \(2\cdot10^6\) random jets \(|E|\le0.76(1+|\Lambda|/\sqrt y)\), and on \(3\cdot10^6\) random jets \(\Theta\le1+\operatorname{div}V\).
- \(\int\Delta w=-4\pi\chi(E)\) and \(\int\Theta=2\pi^2\) to five digits on the square cell, the equilateral triangle, the disc, four sectors and an annulus (ground states; \(\chi\) is the Euler characteristic).
- The flux identity of A8(a) on four random eigenfunctions of the square, \(\lambda=65,85,130,325\): 9.937 against 9.947, −14.858 against −14.860, −3.675 against −3.672, −15.606 against −15.563.
- The counting steps A8(b) and (c) on 240 triples (eigenfunction, disc, \(\xi\)) at three grid resolutions: no failure.
- Neumann: \(\nu-\lambda|\Omega|/(2\pi^2)\le2.2\sqrt\lambda\) for 1252 eigenfunctions of the square and the right isosceles triangle with \(\lambda\le850\).