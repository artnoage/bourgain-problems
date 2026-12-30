*Report of an independent AI agent (Grok Bot using Grok Build) on the other two theorems of `NOTE-1-DIRICHLET.md`. No human has checked it.*

# P317: audit of the addendum, Theorem B (Neumann) and Theorem A′ (Dirichlet, all bounded open sets)

Audited text: `NOTE-1-DIRICHLET.md`, sha256 `14b7063280b02390efb783cc15119d1f53f75f32cff7e6ed46b9d17aad9b2ae8`. It uses K. Jin, "The sharp planar Pleijel constant for Dirichlet eigenfunctions", `main.pdf`, sha256 `e3c084b7b1224eacdc6a50dae605ee904a0317736cb5b20f7d26ae8afc3d5dd3`, 20 December 2026: Lemma 2.1, (2.8) and (2.9). Date of the audit: 29 December 2026.

## 1. Verdicts

| Statement | Verdict |
|---|---|
| **Theorem B** (A7) | **VALID WITH MINOR FIXES.** Every assertion of A7 is true and no step is false. The exhaustion and the approximating functions were only sketched, disconnected \(\Omega\) was not treated, and the class and the credit should be stated differently. Section 3 is a complete proof. It is independent of A2–A5 and proves a slightly larger class (Theorem B⁺). |
| **Theorem A′** (A8) | **VALID WITH MINOR FIXES.** All steps of Lemma 5 (a)–(e) are correct. Some lines are missing. Section 5 is a complete proof of Lemma 5. The theorem also needs Lemma 4 (A5), which I re-derived and found correct. |
| **A1–A6** | Read and re-derived. **No error found.** The verdict on Theorem A itself belongs to the other referee. |

Both verdicts are conditional on Lemma 2.1 of Jin's manuscript. I checked it again with my own programs (Section 6).

**New in this file: Theorem B★ (Section 4).** The Neumann bound \(2/\pi\) holds for every bounded open set with the interior cone condition, without any regularity of the boundary. This includes all bounded Lipschitz domains. The proof is complete but unrefereed. It is not part of the audited text, and it needs its own audit before anyone cites it.

**Does Theorem B answer Polterovich's question?** His class is "piecewise smooth" with the interior cone condition at the corners. Theorem B as stated covers it only when the boundary consists of disjoint Jordan curves. Theorem B⁺ covers every boundary made of finitely many \(C^2\) arcs, with slits, cracks and touching pieces, as long as the cone condition holds. Theorem B★ needs only the cone condition, so it covers his class under any reading of "piecewise smooth".

## 2. Findings

Severity: *major* = the statement or a step would be false or unproved in an essential way; *minor* = a true step whose proof is incomplete, or a statement to be adjusted; *cosmetic* = wording. There is no major finding.

| No. | Place | Severity | Finding | Repair |
|---|---|---|---|---|
| 1 | A7(2), first point | minor | "Inner parallel curves with rounded corners" is a plan, not a proof. It is not shown what happens at corners, at inward cusps, where parallel curves of different arcs meet, or how a \(C^{1,1}\) curve becomes \(C^\infty\) with control of \(\int\varkappa_-\). The claim is true. | Lemma 5: mollify the distance function and choose a level by the coarea formula. This works for any finite union of \(C^2\) arcs. |
| 2 | A7(2), second point | minor | The size of the "small spectral windows" is not specified. If the windows shrink too fast, the projections can tend to 0. A fixed window whose end points are not in the spectrum works. | Lemma 6 uses one resolvent equation, \(-\Delta u_i+u_i=2u\), instead. Then \(L^1_{loc}\) convergence of \(W_i\) is enough. |
| 3 | A7, throughout | minor | \(\Omega\) can be disconnected, and \(f\) can vanish identically on a component. There \(w=-\infty\). | Work on the union \(\Omega_+\) of the components with \(f\not\equiv0\) (Section 3.0). |
| 4 | Statement of Theorem B | minor | "Disjoint piecewise \(C^2\) Jordan curves" excludes slits, cracks and boundary pieces that touch at a point. Such domains can satisfy Polterovich's cone condition. Arcs with \(\int\lvert\varkappa\rvert=\infty\) at an end point (example: \(y=x^3\sin(1/x)\)) are excluded as well. | Theorem B⁺ for the first kind, Theorem B★ for both. |
| 5 | Introduction of the addendum | minor | Earlier Neumann results are not mentioned. | Section 8 lists them with places. I found no earlier Neumann result with the constant \(2/\pi\). |
| 6 | A7(3) | remark | Sobolev instead of Faber–Krahn is correct: \(\varphi=\eta f1_{C'}\in H^1(\Omega)\) has Rayleigh quotient \(\le2\mu^2\), so \(\lvert C'\rvert\ge c/\mu^2\). But the step inherits the long blow-up argument of A5. | Lemma 4 is an elementary proof with the better bound \(C\log\mu\). It uses only \(\Delta w\ge-1\) and the cone condition. |
| 7 | A7(1) | cosmetic | Missing words: \(u\) is bounded; \(\lvert u\rvert1_E\in H^1(G)\) is a subsolution for all non-negative test functions in \(H^1(G)\); the strip along the boundary has area \(O(\mu)\). | Lemmas 1–3. |
| 8 | Theorem B, sharpness | cosmetic | \(2m^2\) can be a multiple eigenvalue. | Choose a basis that contains \(\cos mX_1\cos mX_2\) (Section 3.7). |
| 9 | A8 | minor | Lines missing in (b)–(d): the cyclic count of non-crossing classes; what "generic \(\xi\)" means; Fubini's theorem in (a); why \(M,m\) agree for \(v_i\) and \(v\) near the zeros on \(\partial D\); why the regions \(B(x_0)\) near \(D\) lie in \(E_i\). | Section 5 and 4.1(a)–(c). |
| 10 | A8(d) | cosmetic | The iteration with Bessel functions at distance \(c_D\mu\) is correct but not needed. | A comparison with a quadratic polynomial at distance \(O(1)\), 4.1(c). |

**What I checked in A7, item by item**

1. *Count.* Correct. A tilted maximum that is not attained forces an area \(\ge c(\Xi)\) near the boundary. This gives \(O_\Xi(\mu)\) exceptional nodal domains. The constants depend only on the cone.
2. *Flux.* The inequality \(\Delta w_\varepsilon\ge-1-\rho\) and the sign of the boundary term, \(\partial_\nu w_\varepsilon=-4\varkappa|\partial_su|^2/(W+\varepsilon)\le2\varkappa_-\), are correct. The order of limits (\(i\to\infty\) first, then \(\varepsilon\to0\)) is right and necessary, because \(\rho\) contains \(1/\varepsilon\). The additive constant is really needed: a corner of angle \(\theta>\pi\) can send the flux \(2(\theta-\pi)\) into the domain.
3. *Growth.* Correct, see finding 6.
4. *Index.* Correct. Only the lower bound for the Dirichlet counting function is used. The final bound holds for every function of an eigenspace, so all bases and multiplicities are covered.
5. *Class.* See finding 4 and Lemma 0.

## 3. Theorem B: complete proof

### 3.0 Statement and conventions

\(\Omega\subset\mathbb R^2\) is a bounded open set. Two hypotheses are used.

- **(H1)** \(\partial\Omega\) is the union of finitely many arcs \(\gamma_j\in C^2([0,\ell_j];\mathbb R^2)\), \(1\le j\le n\), with \(|\gamma_j'|=1\). Nothing is assumed about how the arcs meet. An arc may be a single point.
- **(H2)** (interior cone condition) There are \(\alpha\in(0,\pi/2)\) and \(\rho\in(0,1]\) such that every \(x\in\Omega\) has a unit vector \(e(x)\) with \(C(x)=\{x+s\theta:0<s<\rho,\ |\theta|=1,\ \angle(\theta,e(x))<\alpha\}\subset\Omega\).

A real *Neumann eigenfunction* with eigenvalue \(\lambda=\mu^2>0\) is a real \(f\in H^1(\Omega)\), \(f\ne0\), with \(\int_\Omega\nabla f\cdot\nabla\varphi=\mu^2\int_\Omega f\varphi\) for all \(\varphi\in H^1(\Omega)\). \(\nu(f)\) is the number of components of \(\{f\ne0\}\).

**Theorem B⁺.** Let \(\Omega\) satisfy (H1) and (H2). Then
\[\limsup_{\lambda\to\infty}\ \sup_f\frac{\nu(f)}{\lambda}\le\frac{|\Omega|}{2\pi^2},\]
where \(f\) runs through all real Neumann eigenfunctions with eigenvalue \(\lambda\). Consequently \(\limsup_k\nu(u_k)/k\le2/\pi\) for every real orthonormal Neumann eigenbasis, in every ordering \(\lambda_1\le\lambda_2\le\dots\) with multiplicities. The constant is attained for the square.

The class of Theorem B of the addendum satisfies (H1) and (H2); this is Lemma 0 in 3.8. So Theorem B is a special case of Theorem B⁺.

**Conventions.** \(\Omega_+\) is the union of the components of \(\Omega\) on which \(f\not\equiv0\). \(\Omega\) has at most \(|\Omega|/(\alpha\rho^2)\) components, because each contains a sector of area \(\alpha\rho^2\). \(\Omega_+\) and its components satisfy (H2) with the same \(\alpha,\rho\), their boundaries lie in \(\partial\Omega\), and \(f\) is a Neumann eigenfunction on each of them (extend test functions by 0). Put \(G=\mu\Omega_+\) and \(u(X)=f(X/\mu)\). Then
\[\int_G\nabla u\cdot\nabla\varphi=\int_Gu\varphi\qquad(\varphi\in H^1(G)),\tag{3.1}\]
and for \(\mu\ge1\) the set \(G\) satisfies (H2) with the same \(\alpha,\rho\). "Nodal domain" means component of \(\{u\ne0\}\) in \(G\). \(C\) denotes constants that may depend on \(\Omega\), on cut-off functions and on \(\Xi\), but never on \(f\) or \(\mu\). For a function \(\chi\) on \(\Omega\), \(\chi_\mu(X)=\chi(X/\mu)\).

### 3.1 Input from Jin's manuscript and the local facts

**Notation.** A vector \((v_1,v_2)\) is written as \(v_1-iv_2\), \(D=\partial_1-i\partial_2\), \(\bar D=\partial_1+i\partial_2\), \(\operatorname{div}V=\Re(\bar DV)\). Let \(u\) be a real solution of \(-\Delta u=u\) that vanishes identically on no component of \(G\). Put
\[P=Du,\quad Q=D^2u,\quad R_3=D^3u,\quad W=u^2+2|P|^2,\quad Z=W+|Q|^2,\quad L=DZ,\]
\[x=\frac u{\sqrt W},\quad t=x^2,\quad d=\frac{1-t}2=\frac{|P|^2}W,\quad y=\frac{|Q|^2}W,\quad r=1+y=\frac ZW,\quad\omega=\frac{\Re(Q\bar P^2)-u|Q|^2}{W^{3/2}},\]
\(\sigma=4-\pi\), \(\kappa=\frac2{25}\). On \(\{u\ne0\}\) let \(p=\nabla\log|u|\) and \(H=\nabla^2\log|u|\). Then \(\operatorname{tr}H=-1-|p|^2\) and \(t=(1+2|p|^2)^{-1}\). \(\{W=0\}\) is the discrete set of zeros of order \(n\ge2\).

**Input** (Jin, Lemma 2.1, (2.6), (2.8), (2.9), (3.4); real solutions of \(-\Delta u=u\) on a connected open set).

- There are a smooth \(j>0\) on \([0,1]\) with \(\int_0^1j=\pi\) and a smooth vector field \(J\) on \(\{W>0\}\) with \(1+\operatorname{div}J\ge j(t)\omega^2/r\). It has the form \(J=(a+A\omega)\frac P{\sqrt W}+(b+B\omega)\frac{Q\bar P}W+\frac h4\frac LZ\), where \(a,b,h\) are bounded explicit functions of \((x,y)\), \(A=O(1/r)\), \(B=O(1/r^2)\).
- Let \(\Psi(\xi)=4\tau^2j(\tau)\) with \(\tau=(1+2|\xi|^2)^{-1}\). Then \(\int_{\mathbb R^2}\Psi=2\pi^2\) and \(\Psi(p)\det H+\frac{j\omega^2}r=\frac jr(xr+\omega)^2\) on \(\{u\ne0\}\).
- \(K=-\frac{1}{1-t}\int_t^1j\cdot\frac{uP+Q\bar P}W\) is smooth on \(\{W>0\}\), and \(\operatorname{div}K=\Psi(p)\det H\) on \(\{u\ne0\}\).
- At a zero of order \(n\ge2\), with the complex coordinate \(\zeta\) centred there, \(J+K=\frac{\sigma(n-2)}{2\zeta}+O(1)\).

Put \(V=J+K\), \(w=\log W\), \(\ell=\log(1+y)=\log Z-w\), \(\Lambda=L/Z=\nabla\log Z\), \(\Theta=\Psi(p)\det H\,1_{\{H\le0\}}\). Then:

- **(F1)** \(0\le\Theta\le1+\operatorname{div}V\) on \(\{u\ne0\}\), and \(\Theta\le C_1:=\max_{[0,1]}j(t)(1+t)^2/4\). *Proof.* By Jin's Lemma 2.1 and (2.8), \(1+\operatorname{div}V\ge\frac{j\omega^2}r+\Psi(p)\det H=\frac jr(xr+\omega)^2\ge0\), and also \(1+\operatorname{div}V\ge\Psi(p)\det H\). If \(H\le0\), then \(0\le\det H\le(\operatorname{tr}H)^2/4=(1+|p|^2)^2/4\), and \(1+|p|^2=(1+t)/(2t)\), \(\Psi(p)=4t^2j(t)\).
- **(F1′)** \(\int\chi\operatorname{div}V\le-\int\nabla\chi\cdot V\) for \(0\le\chi\in C_c^\infty(G)\). *Proof.* At a zero \(z\) of order \(n\ge2\), \(V=\frac\sigma2(n-2)\frac1\zeta+O(1)\). So the circles around \(z\) contribute \(-\pi\sigma(n-2)\chi(z)\le0\). Since \(\operatorname{div}V\ge-1\), monotone convergence gives the claim.
- **(F2)** \(V=\frac\sigma4\nabla\log Z+R\) with \(|R|\le C\big(1+\frac{|\Lambda|}{1+y}\big)\), \(C\) absolute. *Proof.* In this item \(a,b,A,B,h,z,\alpha,j_0,v\) are the functions of Jin's Section 3.1 (his \(\alpha\) is not the cone angle). With \(\beta_0(t)=\frac1{1-t}\int_t^1j\), (2.9) reads \(K=-\beta_0\,(xP/\sqrt W+Q\bar P/W)\). Hence \(R=(a+A\omega-\beta_0x)\frac P{\sqrt W}+(b+B\omega-\beta_0)\frac{Q\bar P}W+\frac{h-\sigma}4\Lambda\). Here \(|\omega|\le d\sqrt y+|x|y\), \(A=O(1/r)\), \(B=O(1/r^2)\), \(h-\sigma=O(1/r)\), \(|P|/\sqrt W\le1\), \(|Q\bar P|/W=\sqrt{yd}\). From \(j_0=4-2(tz)'\), \(z(1)=\sigma/2\) and \(\int_t^1v=t(1-t)(1+2t)\) one gets \(\beta_0=4-\frac\alpha2-z+\kappa(2t^2+t)\), and this is \(\lim_{y\to\infty}b\). So \(b-\beta_0=O(1/r)\), and the second term is \(O(\sqrt y/r)\).
- **(F3)** \(\Delta w=2ty-(1-t)\ge-1\) almost everywhere, \(|\nabla w|^2=2y(1-t)\), and \(\Delta w\) has the point mass \(4\pi(n-1)\) at a zero of order \(n\ge2\) and no other singular part. So \(\Delta w+1\) is a non-negative measure, \(2ty\le\Delta w+1\) a.e., and \(y=ty+\frac12|\nabla w|^2\) gives \(\ell\le\log(1+2ty)+2\log(1+|\nabla w|)\). *Proof.* \(DW=2Q\bar P\), \(\Delta W=2|Q|^2-2|P|^2\).
- **(F4)** \(\Delta\log Z=\frac{|\Lambda|^2}y-\frac2{yW}\Re(\bar\Lambda Q\bar P)\ge\frac{|\Lambda|^2}{2y}-1\) almost everywhere, plus point masses \(4\pi(n-2)\ge0\). *Proof.* \(\Delta Z=|R_3|^2-|P|^2\) and \(L=R_3\bar Q+Q\bar P\); then use \(|Q\bar P|/(yW)=\sqrt{d/y}\) and \(2d\le1\).

(F3) and (F4) are the statements of A1. (F2) is slightly stronger than in A1, because \(1+y\ge2\sqrt y\).

### 3.2 Consequences of the cone condition

**Lemma 1.** Let \(\Omega\) satisfy (H2).

1. \(|\{x\in\Omega:\operatorname{dist}(x,\partial\Omega)<\delta\}|\le C_\Omega\delta\) for all \(\delta>0\). Hence \(|\{X\in G:\operatorname{dist}(X,\partial G)<\delta\}|\le C_\Omega\mu\delta\).
2. \(\|\varphi\|_{L^4(G')}\le C_S\|\varphi\|_{H^1(G')}\) for every bounded open \(G'\) that satisfies (H2), with \(C_S=C_S(\alpha,\rho)\).
3. \(H^1(\Omega)\to L^2(\Omega)\) is compact. So the Neumann spectrum is discrete.

*Proof.* 1. Choose unit vectors \(e_1,\dots,e_N\) such that every unit vector is within angle \(\alpha/2\) of one of them. Let \(K_k=\{s\theta:0<s<\rho,\angle(\theta,e_k)<\alpha/2\}\) and \(\Omega_k=\{x\in\Omega:x+K_k\subset\Omega\}\). Then \(\Omega=\bigcup\Omega_k\), and \(\Omega_k\) is a \(G_\delta\) set (exhaust \(K_k\) by compact sets). For \(x\in\Omega_k\) and \(0<t\le\rho/2\) the disc about \(x+te_k\) of radius \(t\sin\frac\alpha2\) lies in \(x+K_k\), so \(\operatorname{dist}(x+te_k,\partial\Omega)\ge t\sin\frac\alpha2\). Let \(T=\Omega_k\cap\{\operatorname{dist}(\cdot,\partial\Omega)<\delta\}\). If two points of \(T\) on a line parallel to \(e_k\) have distance \(t\le\rho/2\), then \(t<\delta/\sin\frac\alpha2\). So \(T\) meets the line in length at most \((2\operatorname{diam}\Omega/\rho+1)\,\delta/\sin\frac\alpha2\). Integrate over the lines and sum over \(k\).

2. By density take \(\varphi\in C^\infty(G')\cap H^1(G')\). Average \(|\varphi(X)|\le|\varphi(X+s\theta)|+\int_0^\rho|\nabla\varphi(X+\tau\theta)|d\tau\) over \(C(X)\):
\[|\varphi(X)|\le\frac1{\alpha\rho^2}\int_{G'\cap B(X,\rho)}|\varphi|+\frac1{2\alpha}\int_{G'\cap B(X,\rho)}\frac{|\nabla\varphi(Y)|}{|X-Y|}dY .\]
Young's inequality with \(1+\frac14=\frac12+\frac34\) gives the claim, since \(|\cdot|^{-1}1_{B_\rho}\in L^{4/3}\).

3. On compact subsets use Rellich's theorem, and \(\|\varphi\|_{L^2(\Omega\setminus K)}^2\le|\Omega\setminus K|^{1/2}\|\varphi\|_{L^4(\Omega)}^2\). ∎

**Lemma 2.** Let \(G'\) be a bounded open set with (H2).

1. (Local maximum principle.) Let \(0<r\le1\), \(X_0\in\mathbb R^2\), \(0\le v\in H^1(G'\cap B(X_0,r))\) and \(\int\nabla v\cdot\nabla\varphi\le r^{-2}\int v\varphi\) for all \(0\le\varphi\in H^1(G')\) that vanish outside some \(B(X_0,r')\), \(r'<r\). Then \(\sup_{G'\cap B(X_0,r/2)}v\le C_Mr^{-1}\|v\|_{L^2(G'\cap B(X_0,r))}\) with \(C_M=C_M(\alpha,\rho)\).
2. Let \(u\) satisfy (3.1) and let \(E\) be a nodal domain. Then \(v=|u|1_E\) belongs to \(H^1(G)\) and \(\int\nabla v\cdot\nabla\varphi\le\int v\varphi\) for \(0\le\varphi\in H^1(G)\). The same holds for \(v=|u|\). In particular \(\sup|u|\le C_M\|u\|_{L^2(G)}\).
3. Every nodal domain has area \(|E|\ge c_0:=1/(4C_S^4)\).

*Proof.* 1. By scaling \(r=1\) (the scaled set satisfies (H2) with the same \(\alpha,\rho\)). Let \(\eta\in C_c^\infty(B(X_0,1);[0,1])\), \(k\ge1\), \(v_N=\min(v,N)\), \(\varphi=\eta^2v\,v_N^{2k-2}\). Then
\[\int\eta^2v_N^{2k-2}\big(\tfrac12|\nabla v|^2+(2k-2)|\nabla v_N|^2\big)\le\int(\eta^2+2|\nabla\eta|^2)v^2v_N^{2k-2}.\]
So \(g=\eta v\,v_N^{k-1}\) satisfies \(\|g\|_{H^1}^2\le16k\int(\eta^2+|\nabla\eta|^2)v^2v_N^{2k-2}\). By Lemma 1.2 and \(N\to\infty\), \(\|v\|_{L^{4k}(\{\eta=1\})}^{2k}\le16C_S^2k(1+\sup|\nabla\eta|^2)\|v\|^{2k}_{L^{2k}(\operatorname{supp}\eta)}\). Iterate with \(k=2^i\) and the radii \(\frac12+2^{-i-1}\).

2. \(v\) is continuous in \(G\), locally Lipschitz, and \(|\nabla v|\le|\nabla u|\). So \(v\in H^1(G)\). Let \(0\le\varphi\in H^1(G)\) be bounded and let \(s=\pm1\) be the sign of \(u\) on \(E\). Test (3.1) with \(\varphi\min(v/\delta,1)s\), drop the non-negative term \(\delta^{-1}\int_{\{0<v<\delta\}}\varphi|\nabla v|^2\), and let \(\delta\to0\). For unbounded \(\varphi\) use \(\min(\varphi,m)\to\varphi\) in \(H^1\).

3. Take \(\varphi=v\): \(\|v\|_{L^2}^2\le|E|^{1/2}\|v\|_{L^4}^2\le2C_S^2|E|^{1/2}\|v\|_{L^2}^2\). ∎

### 3.3 The count (A7, item 1)

Let \(\varepsilon(\Xi)=\int_{|\xi|>\Xi}\Psi\). It tends to 0 as \(\Xi\to\infty\), because \(\int\Psi=2\pi^2\).

**Lemma 3.** For every \(\Xi\ge1\), all nodal domains \(E\) of \(u\) with at most \(C(\Omega,\Xi)\,\mu\) exceptions satisfy \(\int_E\Theta\,dX\ge2\pi^2-\varepsilon(\Xi)\).

*Proof.* Suppose first that for every \(|\xi|\le\Xi\) the supremum of \(|u|e^{-\xi\cdot X}\) over \(E\) is attained in \(E\). At that point \(p=\xi\) and \(H\le0\). The area formula for \(p\) on the closed set \(\{H\le0\}\) gives
\[\int_E\Theta=\int\Psi(\xi)\,\#\{X\in E:p=\xi,H\le0\}\,d\xi\ge\int_{|\xi|\le\Xi}\Psi=2\pi^2-\varepsilon(\Xi).\]

Now suppose that for some \(|\xi|\le\Xi\) the supremum \(M\) is not attained. It is finite by Lemma 2.2. Take \(X_i\in E\) with \(|u(X_i)|e^{-\xi\cdot X_i}\to M\) and \(X_i\to X_*\in\bar E\). If \(X_*\in G\), then \(|u(X_*)|e^{-\xi\cdot X_*}=M>0\), so \(X_*\in E\) and the supremum is attained. Hence \(X_*\in\partial G\). Fix \(i\) with \(\operatorname{dist}(X_i,\partial G)<1\) and \(|u(X_i)|\ge\frac12Me^{\xi\cdot X_i}\). The function \(v=|u|1_E\) satisfies \(v\le Me^{\Xi}e^{\xi\cdot X_i}\) on \(G\cap B(X_i,1)\). By Lemma 2,
\[\tfrac12Me^{\xi\cdot X_i}\le v(X_i)\le C_MMe^{\Xi}e^{\xi\cdot X_i}\,|E\cap B(X_i,1)|^{1/2}.\]
So \(|E\cap B(X_i,1)|\ge(2C_Me^\Xi)^{-2}\). These sets are disjoint for different \(E\) and lie in \(\{X\in G:\operatorname{dist}(X,\partial G)<2\}\), which has area at most \(2C_\Omega\mu\) by Lemma 1.1. ∎

### 3.4 Growth (replaces A7, item 3, and does not use A5)

**Lemma 4.** Let \(\Omega_1\) be a component of \(\Omega\), \(K'\subset\Omega_1\) compact, and \(f\not\equiv0\) on \(\Omega_1\). Regard \(w\) as a function of \(x=X/\mu\) and normalize \(\|f\|_{L^2(\Omega_1)}=1\). There are \(C,k_0,\mu_0\) that depend only on \(\Omega,\Omega_1,K'\) such that for \(\mu\ge\mu_0\)
\[\int_{K'}|w|\,dx+|\Delta_xw|(K')+\int_{K'}|\nabla_xw|\,dx\le C\mu^{k_0},\qquad\int_{K'}\ell(\mu x)\,dx\le C\log\mu .\]

*Proof.* The only property of \(w\) that is needed is \(\Delta_xw\ge-\mu^2\), from (F3). Let \(d(x)=\operatorname{dist}(x,\partial\Omega_1)\).

*(a) A good starting point.* By Lemma 1, \(\int_{\{d<\delta\}}f^2\le(C_\Omega\delta)^{1/2}C_S^2(1+\mu^2)\). For \(\delta=c_2\mu^{-4}\) with \(c_2\) small this is at most \(\frac12\). So there is \(x_1\) with \(d_1:=d(x_1)\ge c_2\mu^{-4}\) and \(f(x_1)^2\ge1/(2|\Omega_1|)\). Hence \(w(x_1)\ge-C\).

*(b) Upper bound.* Let \(c_6=\frac13\sin\alpha\), \(c_3=\frac12c_6c_2\) and \(\Omega^*=\{d\ge c_3\mu^{-4}\}\). By Lemma 2.2, \(\sup|f|\le C\mu\), and by interior estimates \(|\nabla f|\le C(d^{-1}+\mu)\sup|f|\). So \(w\le S_0:=C\log\mu\) on \(\Omega^*\). Put \(h=S_0-w\). Then \(h\ge0\) on \(\Omega^*\), \(\Delta_xh\le\mu^2\) and \(h(x_1)\le C\log\mu\).

*(c) One step.* If \(B(y,4s)\subset\Omega^*\), then
\[\frac1{|B(y,2s)|}\int_{B(y,2s)}h\le\frac94\Big(\inf_{B(y,s)}h+4\mu^2s^2\Big).\tag{3.2}\]
Indeed \(h_1=h+\frac14\mu^2(16s^2-|x-y|^2)\) is non-negative and superharmonic on \(B(y,4s)\). For \(x\in B(y,s)\) we have \(B(y,2s)\subset B(x,3s)\subset B(y,4s)\), so \(h_1(x)\) is at least \(\frac49\) of the mean of \(h_1\) over \(B(y,2s)\).

*(d) From the boundary to the interior.* Suppose \(d_1<\rho/4\). Let \(y(\tau)=x_1+\tau e(x_1)\), \(0\le\tau\le\rho/2\). The cone gives \(d(y(\tau))\ge\max(\tau\sin\alpha,d_1-\tau)\ge c_6(\tau+d_1)\). Put \(s(\tau)=\frac18c_6(\tau+d_1)\). Then \(B(y(\tau),4s(\tau))\subset\Omega^*\). Let \(\tau_0=0\), \(\tau_{k+1}=\tau_k+\frac12s(\tau_k)\), \(y_k=y(\tau_k)\), \(s_k=s(\tau_k)\), \(i_k=\inf_{B(y_k,s_k)}h\). Since \(B(y_k,\frac12s_k)\subset B(y_{k+1},s_{k+1})\), (3.2) gives \(i_{k+1}\le16\cdot\frac94(i_k+4\mu^2s_k^2)\le36i_k+144\mu^2\). The quantity \(\tau_k+d_1\) grows by the fixed factor \(1+c_6/16\). So after \(k_1\le C\log\mu\) steps \(\tau_{k_1}\ge\rho/4\), and \(i_{k_1}\le36^{k_1}(C\log\mu+144k_1\mu^2)\le\mu^{C}\). The centre \(y_{k_1}\) lies in the compact set \(K_1=\{d\ge\frac\rho4\sin\alpha\}\). If \(d_1\ge\rho/4\), start directly from \(x_1\in K_1\).

*(e) In the interior.* Let \(K''\subset\Omega_1\) be compact and connected, with \(K'\cup K_1\subset K''\). Cover \(K''\) by finitely many discs of a fixed small radius \(s_*\) centred in \(K''\). Two such discs are joined by a chain of bounded length in which neighbours intersect, and (3.2) passes from one disc to the next with constant factors. So \(\int_{K''_*}h\le C\mu^{k_0}\) on a neighbourhood \(K''_*\) of \(K''\). This bounds \(\int|w|\). If \(\zeta\) is a cut-off function with \(\zeta=1\) near \(K'\), then \(\int\zeta\,(\Delta_xw+\mu^2)=\int w\Delta\zeta+\mu^2\int\zeta\le C\mu^{k_0}\) bounds the mass. Writing \(w\) as the logarithmic potential of \(\Delta_xw\) near \(K'\) plus a harmonic function bounds \(\int|\nabla_xw|\).

*(f) The bound for \(\ell\).* By (F3), \(\ell\le\log(1+2ty)+2\log(1+|\nabla_xw|)\) for \(\mu\ge1\), and \(\int_{K'}2ty\,dx\le|K'|+\mu^{-2}|\Delta_xw|(K')\). Jensen's inequality for the logarithm gives \(\int_{K'}\ell(\mu x)\,dx\le C\log\mu\). ∎

### 3.5 Exhaustion with bounded negative curvature (A7, item 2, first point)

For a \(C^2\) boundary curve, \(\varkappa\) is the curvature with respect to the domain (positive for a disc) and \(\varkappa_-=\max(-\varkappa,0)\).

**Lemma 5.** Let \(\Omega\) satisfy (H1) and put \(\mathcal T=8\pi n+8\sum_j\int_0^{\ell_j}|\gamma_j''|\,ds\). For every compact \(K\subset\Omega\) there is an open \(\Omega'\) with \(K\subset\Omega'\Subset\Omega\) whose boundary is a compact \(C^\infty\) curve with \(\int_{\partial\Omega'}\varkappa_-\,ds\le\mathcal T\).

*Proof.* Let \(\delta(x)=\operatorname{dist}(x,\mathbb R^2\setminus\Omega)\), and for a unit vector \(e\) and \(h>0\) let \(D_h^e\delta(x)=h^{-2}[\delta(x+he)+\delta(x-he)-2\delta(x)]\). Let \(z\) be a point of \(\partial\Omega\) nearest to \(x\in\Omega\).

(i) \(D_h^e\delta(x)\le h^{-2}[|x+he-z|+|x-he-z|-2|x-z|]\le1/\delta(x)\).

(ii) Let \(z=\gamma_j(s)\) with \(0<s<\ell_j\). Then \(x-z\perp\gamma_j'(s)\). Put \(\sigma_e=e\cdot\gamma_j'(s)\) and compare with the points \(\gamma_j(s\pm\sigma_eh)\). With the unit vector \(m=(x-z)/|x-z|\),
\[|x\pm he-\gamma_j(s\pm\sigma_eh)|=\delta(x)\pm h\,(e\cdot m)-\tfrac12\sigma_e^2h^2\,\gamma_j''(s)\cdot m+o(h^2).\]
So \(\limsup_{h\to0}D_h^e\delta(x)\le|\gamma_j''(s)|\).

Let \(g(x)\) be the supremum, over a countable dense set of directions \(e\), of the positive part of \(\limsup_{i\to\infty}D^e_{1/i}\delta(x)\). It is measurable and \(g\le1/\delta\). By (i) the reverse Fatou lemma applies to \(\int\delta\,\partial_e^2\varphi=\lim\int\varphi D^e_{1/i}\delta\) for \(0\le\varphi\in C_c^\infty(\Omega)\). So \(\partial_e^2\delta\le g\) in the sense of distributions, first for the dense directions and then for all \(e\) by continuity.

Let \(\varepsilon>0\) be so small that \(3\varepsilon<\operatorname{dist}(K,\partial\Omega)\) and \(\frac52\varepsilon\max|\gamma_j''|\le1\), and let \(A=\{\frac\varepsilon2<\delta<\frac{5\varepsilon}2\}\). If \(x\in A\) has an end point \(q\) of an arc as a nearest point, then \(g(x)\le1/|x-q|\). These \(x\) contribute at most \(2n\int_{\varepsilon/2<|x-q|<5\varepsilon/2}|x-q|^{-1}dx=8\pi n\varepsilon\) to \(\int_Ag\). Every other \(x\in A\) is \(\gamma_j(s)\pm\tau n_j(s)\) with \(\frac\varepsilon2<\tau<\frac{5\varepsilon}2\), \(n_j\) the unit normal, and \(g(x)\le|\gamma_j''(s)|\). The Jacobian of this parametrization is at most 2, so these \(x\) contribute at most \(8\varepsilon\sum_j\int|\gamma_j''|\). Together \(\int_Ag\le\mathcal T\varepsilon\).

Let \(\psi=\delta*\rho_\eta\) with a standard mollifier and \(\eta\le\varepsilon/4\). Then \(|\psi-\delta|\le\eta\), and on \(\{\varepsilon<\psi<2\varepsilon\}\) the disc \(B(x,\eta)\) lies in \(A\). So \(\partial_e^2\psi\le(g1_A)*\rho_\eta\) there for every \(e\). For a regular value \(c\in(\varepsilon,2\varepsilon)\) the set \(\{\psi>c\}\) contains \(K\), its closure is compact in \(\Omega\), its boundary is the smooth curve \(\{\psi=c\}\) with unit tangent \(\tau\), and \(\varkappa=-\partial_\tau^2\psi/|\nabla\psi|\). By the coarea formula
\[\int_\varepsilon^{2\varepsilon}\Big(\int_{\{\psi=c\}}\varkappa_-\,ds\Big)dc\le\int_{\{\varepsilon<\psi<2\varepsilon\}}(g1_A)*\rho_\eta\,dx\le\int_Ag\le\mathcal T\varepsilon .\]
By Sard's theorem almost every \(c\) is regular. So some regular \(c\) has \(\int_{\{\psi=c\}}\varkappa_-\le\mathcal T\). Take \(\Omega'=\{\psi>c\}\). ∎

*Remark.* Bounded convex sets satisfy the conclusion with \(\mathcal T=0\), because \(\delta\) is concave. (H1) enters the proof of Theorem B⁺ only through this lemma.

### 3.6 The flux of \(\nabla w\) (A7, item 2)

**Lemma 6.** Let \(\Omega\) satisfy (H1) and (H2). Then for every \(\chi\in C_c^\infty(G;[0,1])\)
\[\int_Gw\,\Delta\chi\,dX\le\int_G(1-\chi)\,dX+2\mathcal T .\]

*Proof.* *Approximation.* Exhaust \(\Omega_+\) by compact sets and take the corresponding \(\Omega_i'\) from Lemma 5. \(G_i=\mu(\Omega_i'\cap\Omega_+)\) is a smooth bounded open set, \(G_i\Subset G\), every compact subset of \(G\) lies in \(G_i\) for large \(i\), \(|G\setminus G_i|\to0\), and \(\int_{\partial G_i}\varkappa_-ds\le\mathcal T\), because total curvature does not change under dilation. Let \(u_i\) be the minimizer of
\[F_i(v)=\int_{G_i}|\nabla v|^2+v^2-4uv\qquad(v\in H^1(G_i)).\]
Then \(-\Delta u_i+u_i=2u\) in \(G_i\), \(\partial_\nu u_i=0\), and \(u_i\in C^\infty(\bar G_i)\), because \(u\) is smooth near \(\bar G_i\). Moreover \(F_i(v)=F_i(u_i)+\|v-u_i\|^2_{H^1(G_i)}\). By (3.1), \(u\) itself is the minimizer of \(F(v)=\int_G|\nabla v|^2+v^2-4uv\) on \(H^1(G)\). The extensions of \(u_i\) and \(\nabla u_i\) by 0 are bounded in \(L^2(G)\). A weak limit has the form \((\tilde u,\nabla\tilde u)\) with \(\tilde u\in H^1(G)\), and
\[F(\tilde u)\le\liminf F_i(u_i)\le\limsup F_i(u_i)\le\lim F_i(u|_{G_i})=F(u)\le F(\tilde u).\]
So \(\|u-u_i\|^2_{H^1(G_i)}=F_i(u)-F_i(u_i)\to0\), along the whole sequence. Hence
\[-\Delta u_i=u_i+e_i,\qquad e_i=2(u-u_i),\qquad\|e_i\|_{H^1(G_i)}\to0 .\]

*The perturbed equation.* Let \(-\Delta u=u+e\) with smooth \(e\), and \(W=u^2+2|\nabla u|^2\), \(P=Du\), \(Q=D^2u\). Then \(\bar DP=-u-e\) and \(|\nabla^2u|^2=\frac12((u+e)^2+|Q|^2)\), so
\[DW=2Q\bar P-2eP,\qquad\Delta W=2|Q|^2-2|P|^2+2ue+2e^2-4\nabla u\cdot\nabla e .\]
From \(2|P|^2\le W\) and \((|Q|+|e|)^2\le(1+\frac\varepsilon W)|Q|^2+(1+\frac W\varepsilon)e^2\) we get \(\frac{|DW|^2}{(W+\varepsilon)^2}\le\frac{2|Q|^2}{W+\varepsilon}+\frac{2e^2}\varepsilon\). Therefore
\[\Delta\log(W+\varepsilon)=\frac{\Delta W}{W+\varepsilon}-\frac{|DW|^2}{(W+\varepsilon)^2}\ge-1-\rho_\varepsilon,\qquad\rho_\varepsilon=\frac2\varepsilon\big(e^2+|u||e|+2|\nabla u||\nabla e|\big).\tag{3.3}\]
(Where \(W=0\), also \(P=0\), and (3.3) is obvious.)

*The boundary.* On \(\partial G_i\) let \(\tau\) be the unit tangent, \(\nu\) the outer normal and \(s\) arclength, so \(\partial_s\nu=\varkappa\tau\). Differentiating \(\nabla u_i\cdot\nu=0\) along \(\partial G_i\) gives \(\nabla^2u_i(\tau,\nu)=-\varkappa\,\partial_su_i\). Since \(\nabla u_i=(\partial_su_i)\tau\) there, \(\partial_\nu W_i=4\nabla^2u_i(\nabla u_i,\nu)=-4\varkappa(\partial_su_i)^2\), and
\[\partial_\nu\log(W_i+\varepsilon)=\frac{-4\varkappa\,(\partial_su_i)^2}{u_i^2+2(\partial_su_i)^2+\varepsilon}\le2\varkappa_- .\]
So a convex boundary piece helps, and only the negative part of the curvature costs something.

*Conclusion.* Let \(i\) be so large that \(\operatorname{supp}\chi\subset G_i\), and let \(\rho_i\) be the function \(\rho_\varepsilon\) for \(u_i,e_i\). The function \(\Delta\log(W_i+\varepsilon)+1+\rho_i\) is non-negative on \(G_i\). Hence
\[\int\chi\,\big(\Delta\log(W_i+\varepsilon)+1+\rho_i\big)\le\int_{G_i}\big(\Delta\log(W_i+\varepsilon)+1+\rho_i\big)\le2\mathcal T+|G|+\int_{G_i}\rho_i .\]
Let first \(i\to\infty\) with \(\varepsilon\) fixed. Then \(\int_{G_i}\rho_i\le\frac C\varepsilon(\|u_i\|_{H^1}+\|e_i\|_{H^1})\|e_i\|_{H^1}\to0\). Also \(W_i\to W\) in \(L^1(\operatorname{supp}\chi)\), and \(\log(\cdot+\varepsilon)\) is Lipschitz with constant \(1/\varepsilon\). So \(\int\log(W+\varepsilon)\Delta\chi+\int\chi\le2\mathcal T+|G|\). Then let \(\varepsilon\downarrow0\). Since \(w=\log W\in L^1_{loc}(G)\) and \(w\le\log(W+\varepsilon)\le\log(W+1)\), dominated convergence gives the lemma. ∎

*Remark.* The term \(2\mathcal T\) cannot be omitted. For the sector of angle \(\theta\in(\pi,2\pi]\) and \(u=J_\nu(\varrho)\cos\nu\varphi\), \(\nu=\pi/\theta\), the flux of \(\nabla w\) out of the corner is exactly \(2(\theta-\pi)\), which is \(2\int\varkappa_-\) for the rounded corner.

### 3.7 Proof of Theorem B⁺

Fix \(\Xi\ge1\). For each component \(\Omega_m\) of \(\Omega\) choose \(\chi^{(m)},\tilde\chi^{(m)}\in C_c^\infty(\Omega_m;[0,1])\) with \(\tilde\chi^{(m)}=1\) on \(\operatorname{supp}\chi^{(m)}\), and let \(\chi,\tilde\chi\) be the sums over the components in \(\Omega_+\). We use from 3.6 only the following **flux inequality**: there is \(C_0=C_0(\Omega)\) with
\[\int w\,\Delta\chi_\mu\,dX\le C_0\mu^2|\Omega_+\setminus\{\chi=1\}|+C\mu,\qquad\int w\,\Delta\tilde\chi_\mu\,dX\le C\mu^2.\tag{FL}\]
By Lemma 6 it holds with \(C_0=1\).

By Lemma 3 and (F1),
\[(2\pi^2-\varepsilon(\Xi))(\nu(f)-C\mu)\le\int_G\Theta\,dX\le\int\chi_\mu(1+\operatorname{div}V)+C_1\int_G(1-\chi_\mu).\]
By (F1′) and (F2),
\[\int\chi_\mu\operatorname{div}V\le-\int\nabla\chi_\mu\cdot V=\frac\sigma4\int w\,\Delta\chi_\mu+\frac\sigma4\int\ell\,\Delta\chi_\mu-\int\nabla\chi_\mu\cdot R .\]

- The first term is bounded by (FL).
- The second is \(\frac\sigma4\int\ell(\mu x)\,\Delta\chi(x)\,dx\le C\int_{\operatorname{supp}\chi}\ell(\mu x)\,dx\le C\log\mu\) by Lemma 4.
- For the third, \(\frac1{1+y}\le\frac1{2\sqrt y}\), \(\int|\nabla\chi_\mu|dX=C\mu\) and \(\int|\nabla\chi_\mu|^2dX=C\). So it is at most \(C\mu+C\big(\int\tilde\chi_\mu|\Lambda|^2/y\big)^{1/2}\). By (F4), \(\frac12\int\tilde\chi_\mu|\Lambda|^2/y\le\int\tilde\chi_\mu+\int(w+\ell)\,\Delta\tilde\chi_\mu\le C\mu^2\), by (FL) and Lemma 4. So the third term is \(O(\mu)\).

Together, with \(C_2=C_1+\frac\sigma4C_0\),
\[(2\pi^2-\varepsilon(\Xi))\,\nu(f)\le\lambda|\Omega|+C_2\lambda|\Omega\setminus\{\chi=1\}|+C(\Omega,\chi,\tilde\chi,\Xi)\sqrt\lambda .\tag{3.4}\]
This is uniform over all eigenfunctions with eigenvalue \(\lambda\) (there are finitely many possible \(\Omega_+\)). \(C_2\) does not depend on \(\chi\). Let \(\lambda\to\infty\), then \(|\Omega\setminus\{\chi=1\}|\to0\), then \(\Xi\to\infty\). This proves the first statement.

*Index, bases, multiplicities (A7, item 4).* Let \((u_k)\) be a real orthonormal eigenbasis with \(\lambda_1\le\lambda_2\le\dots\), ordered in any way inside the eigenspaces. Then \(k\ge1+N_N(\lambda_k)\), where \(N_N(\lambda)\) is the number of Neumann eigenvalues \(<\lambda\) with multiplicity. Since \(H^1_0(\Omega)\subset H^1(\Omega)\), the min-max principle gives \(N_N\ge N_D\). Finitely many disjoint squares in \(\Omega\) of total area \(\ge|\Omega|-\varepsilon\) give \(N_D(\lambda)\ge(\frac{|\Omega|-\varepsilon}{4\pi}-o(1))\lambda\). So \(k\ge(\frac{|\Omega|}{4\pi}-o(1))\lambda_k\) (Weyl's law for the Neumann problem is not needed), and
\[\frac{\nu(u_k)}k\le\frac{(\frac{|\Omega|}{2\pi^2}+o(1))\lambda_k}{(\frac{|\Omega|}{4\pi}-o(1))\lambda_k}\longrightarrow\frac2\pi .\]
The bound (3.4) holds for *every* function in the eigenspace. So multiplicities and the choice of the basis play no role.

*Sharpness.* On \((0,\pi)^2\) choose a basis that contains the normalized functions \(\cos mX_1\cos mX_2\). They have \((m+1)^2\) nodal domains and eigenvalue \(2m^2\), and their index is at most the number of eigenvalues \(\le2m^2\), which is \(\frac\pi2m^2(1+o(1))\). So the limsup is at least \(2/\pi\). ∎

### 3.8 The class of the addendum satisfies (H1) and (H2)

**Lemma 0.** Let \(\partial\Omega\) consist of finitely many disjoint piecewise \(C^2\) Jordan curves, with interior angles in \((0,2\pi]\). Then (H1) and (H2) hold.

*Proof.* (H1) is clear. Each component of \(\Omega\) lies on one side of each of its boundary curves, so we may argue for one component. Let \(x_0\in\partial\Omega\), and let \(\gamma_1,\gamma_2\) be the two arcs that start at \(x_0\) (split a smooth arc at \(x_0\)). In polar coordinates \((\varrho,\varphi)\) at \(x_0\) they are \(\varphi=\varphi_i(\varrho)\) with \(\varphi_i\in C^1([0,r_1])\), and near \(x_0\) the domain is \(\{\varphi_1(\varrho)<\varphi<\varphi_2(\varrho)\}\). Rotate so that \(\varphi_1(0)=0\), \(\varphi_2(0)=\theta\in(0,2\pi]\). Put \(\omega_0=\frac18\min(\theta,\pi)\). Choose \(r_0\le r_1\) such that for \(\varrho\le r_0\) both \(|\varphi_i(\varrho)-\varphi_i(0)|\le\omega_0/2\) and \(\gamma_i\) is a graph over its tangent at \(x_0\) with slope at most \(\tan(\omega_0/2)\).

Let \(x=(\varrho,\varphi)\in\Omega\), \(\varrho<r_0/2\), and suppose \(\varphi\le\theta/2\) (the other half is symmetric). Take a direction with angle \(\beta\in(\omega_0,3\omega_0)\) and the segment \(x+s(\cos\beta,\sin\beta)\), \(0<s<r_0/2\). It stays in \(B(x_0,r_0)\), and its polar angle moves monotonically from \(\varphi\) towards \(\beta\).

- If \(\varphi\ge\beta\), the polar angle stays in \([\beta,\varphi]\subset[\omega_0,\theta/2]\). So the segment stays in \(\Omega\).
- If \(\varphi<\beta\), the polar angle stays below \(3\omega_0<\theta-\omega_0/2\), so the segment does not reach \(\gamma_2\). The point \(x\) lies above the graph \(\gamma_1\), and the segment rises with slope at least \(\tan\omega_0>\tan(\omega_0/2)\). So it stays above \(\gamma_1\).

Thus (H2) holds near \(x_0\) with opening \(\omega_0\) and length \(r_0/2\). By compactness finitely many such neighbourhoods cover \(\{x\in\Omega:\operatorname{dist}(x,\partial\Omega)<\delta_0\}\), and for the other \(x\) the disc \(B(x,\delta_0)\) lies in \(\Omega\). ∎

## 4. Extension: the cone condition alone is enough (new, not part of the audited text)

**Theorem B★.** The conclusion of Theorem B⁺ holds for every bounded open set \(\Omega\) that satisfies (H2). No regularity of \(\partial\Omega\) is needed. In particular it holds for all bounded Lipschitz domains.

This is my own argument. It is unrefereed and should be audited separately. It combines the counting idea of A8 with the lemmas of Section 3. In Section 3, hypothesis (H1) was used only for (FL). So it is enough to prove (FL) from (H2) alone.

### 4.1 The flux inequality from the cone condition

In this section \(\sigma\) and \(s\) denote arclength or radii, \(n\) a distance or an integer, and \(m\), \(M\) numbers of critical points. Fix a component \(\Omega_1\) of \(\Omega\) with \(f\not\equiv0\) on it, and put \(G=\mu\Omega_1\). Let \(\Phi\) be a conformal map of the unit disc onto a simply connected open \(\Omega_0\subset\Omega_1\). (\(|\Omega_1\setminus\Omega_0|\) can be made as small as we like: take a large connected union of grid squares and join their interiors through open sides along a spanning tree.) For \(0<s<1\) let
\[D_s=\mu\,\Phi(\{|\zeta|\le s\}),\qquad U_s=G\setminus D_s,\qquad F(s)=(\Delta w)(D_s),\]
point masses included. \(F(s)+|D_s|\) is non-decreasing, because \(\Delta w\ge-1\).

**Lemma 7.** Let \(0<s_1<s_2<1\), and let \(c_0=c_0(\alpha,\rho)\) be the constant of Lemma 2.3. There are \(C,\mu_0\), independent of \(f\) and \(s\), such that for \(\mu\ge\mu_0\) and almost every \(s\in[s_1,s_2]\)
\[F(s)\le\Big(2+\frac{4\pi}{c_0}\Big)|U_s|+C\mu .\]

*Lemma 7 implies (FL).* Let \(\eta\in C^\infty([0,1])\) be non-increasing, \(\eta=1\) on \([0,s_1]\), \(\eta=0\) near \([s_2,1]\), and \(\chi=\eta(|\Phi^{-1}|)\), extended by 0. Then \(\chi_\mu=\int_0^1(-\eta'(s))1_{D_s}ds\), so
\[\int w\,\Delta\chi_\mu=\int_0^1(-\eta'(s))F(s)\,ds\le C_0\int_0^1(-\eta'(s))|U_s|ds+C\mu=C_0\int_G(1-\chi_\mu)+C\mu,\qquad C_0=2+\frac{4\pi}{c_0}.\]
\(\tilde\chi\) is made in the same way with radii closer to 1. ∎

*Proof of Lemma 7.* Fix \(s_4\in(s_2,1)\). First let \(s\in[s_1,s_4)\) be arbitrary; write \(D=D_s\), \(U=U_s\), and let \(\nu\) be the outer normal of \(D\) and \(\tau\) its unit tangent (counterclockwise). \(\partial D\) is an analytic Jordan curve of length at most \(C\mu\). For \(\mu\ge\mu_0\) the set \(\{\operatorname{dist}(\cdot,D)<7\}\) lies in \(G\). By Sard's theorem, for almost every \(s\) the curve \(\partial D\) contains no zero of order \(\ge2\) and crosses \(\{u=0\}\) transversally, at \(b\) points; \(b\) is even.

**(a) The flux as a count.** Let \(g_0(\xi)=8(1+2|\xi|^2)^{-2}\), so \(\int g_0=4\pi\). For \(\xi\in\mathbb R^2\) let \(v=|u|e^{-\xi\cdot X}\), so \(\nabla\log v=p-\xi\). Let \(M\) and \(m\) be the numbers of local maxima and of positive local minima of \(v|_{\partial D}\) at which \(\partial_\nu v<0\), and let \(S=\frac b2-(M-m)\). Then
\[F(s)\le\int g_0(\xi)(S(\xi)-1)\,d\xi+C\mu .\tag{4.1}\]

*Proof.* From \(W=u^2(1+2|p|^2)\) and \(Hp=-\operatorname{cof}(H)p-(1+|p|^2)p\) we get \(\nabla w=-K_0-\frac{2p}{1+2|p|^2}\) with \(K_0=\frac{4\operatorname{cof}(H)p}{1+2|p|^2}\). The last term has length at most 1. Moreover \(\nu\cdot\operatorname{cof}(H)p=p\times\partial_sp\) (\(s\) is arclength here). For the radial function \(g_0\), \(\int g_0(\xi)\frac{q-\xi}{|q-\xi|^2}d\xi=\frac{8\pi q}{1+2|q|^2}\). Hence
\[\int_{\partial D}\nu\cdot K_0\,ds=\int g_0(\xi)\,n(\xi)\,d\xi,\qquad2\pi n(\xi)=\int_{\partial D\setminus\{u=0\}}d\arg(p-\xi).\]
Fubini's theorem is allowed: near a zero of \(u\) on \(\partial D\) we have \(|\partial_sp|\) and \(|p\times\partial_sp|=O(|p|^2)\). Where \(|\xi-p|<|p|/2\) use \(g_0\le C|p|^{-4}\). Elsewhere \(|p-\xi|\ge\max(|p|/2,|\xi|/3)\), and \((1+|\xi|)g_0\) is integrable. So the inner integral is bounded along \(\partial D\).

It remains to see that \(n=1-S\). Let \(\psi\) be the angle from \(\nu\) to \(p-\xi\). The direction \(\nu\) contributes \(2\pi\) to \(2\pi n\). On an arc between consecutive zeros, \(\partial_s\log v=|p-\xi|\sin\psi\) and \(\partial_\nu\log v=|p-\xi|\cos\psi\). Since \(v\to0\) at both ends, \(\psi\) starts in \((0,\pi)\) and ends in \((-\pi,0)+2\pi j\). The integer \(j\) is the number of upward minus the number of downward crossings of \(\pi+2\pi\mathbb Z\), and these are the maxima and the minima with \(\partial_\nu v<0\). At a zero \(p-\xi\) reverses its direction. Adding up the \(b\) arcs, the starting angles telescope, and \(2\pi n=2\pi+2\pi(M-m)-\pi b\). If \(b=0\), this holds as well.

*Generic \(\xi\).* For almost every \(\xi\) the critical points of \(v|_{\partial D}\) are finitely many and non-degenerate (Sard for \((s,a)\mapsto(\partial_s\log|u|)\tau+a\nu\)), \(\partial_\nu v\ne0\) at them (\(p(\partial D)\) is a null set), and the values of \(v\) at them are distinct (the difference of two critical values of \(\log v\) has the \(\xi\)-gradient \(-(X_1-X_2)\ne0\)). We consider only such \(\xi\).

**(b) Topology: a bound for \(S\).** Let \(C'\) run through the components of \(E\setminus\operatorname{int}D\), for all nodal domains \(E\) that meet \(\partial D\). Each \(C'\) meets \(\partial D\), because \(E\) is connected.

*(T1) The number of \(C'\) is at least \(\frac b2+1\) if \(b\ge2\), and it is 1 if \(b=0\).* Each of the \(b\) arcs lies in one \(C'\). Neighbouring arcs have different signs, so they lie in different \(C'\). The partition of the cyclically ordered arcs into classes is non-crossing, because disjoint paths in the closed disc \((\mathbb R^2\cup\{\infty\})\setminus\operatorname{int}D\) cannot join interlaced pairs of boundary points. We claim that such a partition of \(b\ge2\) points has at least \(\frac b2+1\) classes. For \(b=2,3\) this is clear. Let \(b\ge4\). Between two cyclically consecutive elements of one class there is at least one point, and the classes of the points in between stay in between. So a pair with the smallest gap shows that some class is a singleton. Remove it. If its two neighbours are in different classes, \(b-1\) points remain. If they are in the same class, merge them, and \(b-2\) points remain. In both cases induction gives the claim.

*(T2) Leaves.* Fix \(C'\). Let \(x_1,x_2,\dots\in C'\cap\partial D\) be the minima counted by \(m\), and \(c_j=v(x_j)>0\). Near \(x_j\), with \(\sigma\) = arclength from \(x_j\) and \(n\) = distance from \(D\), the set \(\{v>c_j\}\) outside \(D\) is \(\{0\le n<n_*(\sigma)\}\), \(n_*(\sigma)=a_j\sigma^2(1+o(1))\), \(a_j>0\). So it has a left part and a right part. Let \(L_j,R_j\) be the components of \(\{X\in C':v>c_j\}\) that contain them. Call \(x_j\) *closing* if \(L_j=R_j\).

Two components of superlevel sets of \(v|_{C'}\) are nested or disjoint. The minimal elements of the family \(\{L_j,R_j:x_j\text{ not closing}\}\) are called *leaves*, with level \(c_A=c_j\) for \(A=L_j\) or \(A=R_j\). If the family is empty, the only leaf is \(A=C'\), with \(c_A=0\). Leaves are pairwise disjoint, and each leaf meets \(\partial D\).

For every non-closing \(x_j\) join a leaf contained in \(L_j\) to a leaf contained in \(R_j\) by an edge. This graph has no cycle. For add the edges in the order of decreasing \(c_j\). The leaves joined by earlier edges lie in one component of \(\{v>c_j\}\), because \(L_i\cup\{x_i\}\cup R_i\subset\{v\ge c_i\}\) is connected and \(c_i>c_j\). So an edge that closes a cycle would have \(L_j=R_j\). Therefore the number of non-closing points is at most the number of leaves minus 1.

If the supremum of \(v\) over a leaf \(A\) is attained at a point of \(\partial D\), that point is a local maximum of \(v|_{\partial D}\) with \(\partial_\nu v<0\), so it is counted by \(M\). Call it an \(M\)-point of \(A\). Let \(\lambda_{C'}\) be the number of leaves without an \(M\)-point, and \(\mathrm{cl}_{C'}\) the number of closing points. With the obvious notation, \(M_{C'}\ge\#\text{leaves}-\lambda_{C'}\) and \(m_{C'}\le\#\text{leaves}-1+\mathrm{cl}_{C'}\). Sum over \(C'\) and use (T1). With \(\lambda=\sum\lambda_{C'}\) and \(\mathrm{cl}=\sum\mathrm{cl}_{C'}\),
\[S\le-1+\mathrm{cl}+\lambda .\tag{4.2}\]

*(T3) Closing points.* Let \(x_0\in C'\) be closing and \(c=v(x_0)\). There is a Jordan curve \(\Gamma(x_0)\subset\{X\in C':v>c\}\cup\{x_0\}\) that meets \(D\) only at \(x_0\) and is the curve \(n=\frac12n_*(\sigma)\) near \(x_0\). (The set \(L_j\setminus\partial D\) is open and connected.) So \(\operatorname{int}D\) and the points \(x_0+\epsilon\nu\), \(\epsilon>0\) small, are on different sides of \(\Gamma(x_0)\). Let \(F(x_0)\) be the closure of \(D\cup\{X\in C':v\ge c\}\), and let \(B(x_0)\) be the component of \(\mathbb R^2\setminus F(x_0)\) that contains \(x_0+\epsilon\nu\) for small \(\epsilon\). In \(G\), \(F(x_0)\) is just \(D\cup\{X\in C':v\ge c\}\). Call \(x_0\) *good* if \(B(x_0)\) is bounded and \(\partial B(x_0)\cap D\subset\{X\in C':v\ge c\}\).

- *If \(\operatorname{int}D\) lies outside \(\Gamma(x_0)\), then \(x_0\) is good.* For \(B(x_0)\) lies inside \(\Gamma(x_0)\), and \(D\) meets the closed inside only in \(x_0\).
- *Among the closing points with \(\operatorname{int}D\) inside \(\Gamma\), at most one is not good.* Let \(x_0,x_1\) be two such points. If they belong to different \(C',C''\), then \(\Gamma(x_0)\) and \(\Gamma(x_1)\) are disjoint. Since \(x_1\in D\setminus\{x_0\}\) is inside \(\Gamma(x_0)\), so is \(\Gamma(x_1)\); and vice versa. This is impossible. So both are in the same \(C'\). Let \(v(x_0)>v(x_1)\). Then \(F(x_1)\supset\Gamma(x_0)\), so \(B(x_1)\) lies inside \(\Gamma(x_0)\) and is bounded. It also lies outside \(\Gamma(x_1)\), while \(D\setminus\{x_1\}\) is inside. So \(\partial B(x_1)\cap D=\{x_1\}\), and \(x_1\) is good. Hence only the one with the largest value can fail to be good.
- *The sets \(B(x_0)\) of good points are pairwise disjoint.* Suppose \(B(x_0)\cap B(x_1)\ne\emptyset\). If both points are in the same \(C'\) and \(v(x_0)>v(x_1)\), then \(F(x_0)\subset F(x_1)\), so \(B(x_1)\subset B(x_0)\) and \(x_1\in\partial B(x_0)\cap D\). Since \(x_0\) is good, \(v(x_1)\ge v(x_0)\), a contradiction. If \(x_0\in C'\), \(x_1\in C''\ne C'\): \(C''\) does not meet \(\partial B(x_0)\), because \(x_0\) is good, and it contains points of \(D\), which are not in \(B(x_0)\). So \(C''\cap B(x_0)=\emptyset\), and likewise \(C'\cap B(x_1)=\emptyset\). Then the open set \(B(x_1)\) does not meet \(D\cup C'\), so it does not meet \(\partial B(x_0)\). By symmetry \(B(x_0)=B(x_1)\). Then \(x_0\in\partial B(x_1)\cap D\subset C''\), a contradiction.

So \(\mathrm{cl}\le1+\#\{\text{good points}\}\).

**(c) The number of good points is at most \(|U|/c_0+C\mu(1+|\xi|)^{1/2}\).** Let \(x_0\in C'\subset E\) be good, \(c=v(x_0)\), \(B=B(x_0)\). Then \(\partial B\cap G\subset\{X\in C':v\ge c\}\subset E\) and \(B\cap D=\emptyset\).

*First case: \(B\cap G\not\subset E\).* Every zero of \(u\) is a limit of points of both signs. So \(B\) contains a point of a nodal domain \(E'\ne E\). \(E'\) does not meet \(\partial B\), so \(E'\subset B\cap G\subset U\). As the sets \(B\) are disjoint and \(|E'|\ge c_0\), there are at most \(|U|/c_0\) such \(x_0\).

*Second case: \(B\cap G\subset E\).* As in the last item of (T3), no component of \(E\setminus\operatorname{int}D\) other than \(C'\) meets \(B\). So \(B\cap G\subset C'\), \(0<v<c\) on \(B\cap G\), and \(v=c\) on \(\partial B\cap G\). On \(\{\operatorname{dist}(\cdot,D)<7\}\) let \(\phi=1-v/c\) in \(B\) and \(\phi=0\) elsewhere. \(\phi\) is continuous, \(0<\phi<1\) in \(B\), and there
\[\mathcal L\phi:=\Delta\phi+2\xi\cdot\nabla\phi=(1+|\xi|^2)(1-\phi)\ge0 .\]

- *There is \(X_0\in B\) with \(\operatorname{dist}(X_0,D)<5\) and \(\phi(X_0)\ge\frac12\).* Otherwise take \(Y_0\in B\) with \(|Y_0-x_0|<1\) and compare \(\phi\) on \(B\cap B(Y_0,4)\) with \(q=\kappa_0|X-Y_0|^2\), \(\kappa_0=\frac{1+|\xi|^2}{8(1+4|\xi|)}\). Here \(\mathcal Lq\le4\kappa_0(1+4|\xi|)=\frac12(1+|\xi|^2)\le\mathcal L\phi\). On \(\partial B\) we have \(\phi=0\le q\). On \(\partial B(Y_0,4)\) we have \(q=16\kappa_0=\frac{2(1+|\xi|^2)}{1+4|\xi|}\ge\frac{\sqrt{17}-1}4>\frac12\ge\phi\). By the maximum principle \(\phi(Y_0)\le q(Y_0)=0\), a contradiction.
- *\(|B\cap B(X_0,1)|\ge c\,(1+|\xi|)^{-1/2}\).* The exit distribution of \(\mathcal L\) from the centre of a disc of radius \(\varrho\) has the density \(\frac{e^{\xi\cdot(X-X_0)}}{2\pi\varrho I_0(|\xi|\varrho)}\le C\frac{(1+|\xi|\varrho)^{1/2}}\varrho\), because \(\mathcal Lh=0\) means \(\Delta(e^{\xi\cdot X}h)=|\xi|^2e^{\xi\cdot X}h\). Since \(\phi\) is a subsolution and \(\phi\le1_B\), \(\frac12\le C(1+|\xi|)^{1/2}\varrho^{-1}\mathcal H^1(\partial B(X_0,\varrho)\cap B)\) for \(0<\varrho\le1\). Integrate over \(\varrho\).

These sets are disjoint and lie in \(\{\operatorname{dist}(\cdot,D)<6\}\setminus D\), which has area at most \(C\mu\). This proves (c).

**(d) Leaves without an \(M\)-point.** For a leaf \(A\) let \(M_A=\sup_Av\). It is finite. We show
\[\lambda\le\#\{X\in U:p=\xi,\,H\le0\}+N_{\rm fat}+N_{\rm thin}\tag{4.3}\]
and bound the two last terms. If \(A\setminus\partial D\) contains a point with \(p=\xi\) and \(H\le0\), charge \(A\) to this point; leaves are disjoint. Let \(A\) be one of the other leaves without an \(M\)-point. If \(M_A\) were attained in \(A\), it would be attained at an \(M\)-point or at an interior maximum, where \(p=\xi\), \(H\le0\). So \(M_A\) is not attained. As in the proof of Lemma 3, \(v(X_i)\to M_A\) with \(X_i\in A\) forces \(\operatorname{dist}(X_i,\partial G)\to0\). Call \(A\) *fat* if \(M_A\ge2c_A\) (this includes \(c_A=0\)) and *thin* if \(c_A<M_A<2c_A\).

*Fat leaves: \(N_{\rm fat}\le C\mu(1+|\xi|)\).* Let \(r'=\eta_0/(1+|\xi|)\) with a small \(\eta_0=\eta_0(\alpha,\rho)\in(0,1]\). Choose \(X_i\in A\) with \(\operatorname{dist}(X_i,\partial G)<r'\) and \(v(X_i)\ge\frac9{10}M_A\). The disc \(B(X_i,r')\) does not meet \(D\), because \(\operatorname{dist}(D,\partial G)\ge7\). Put \(T=M_Ae^{\xi\cdot X_i}\) and \(k=c_Ae^{\xi\cdot X_i}\le T/2\). In \(B(X_i,r')\) the factor \(e^{\xi\cdot(X-X_i)}\) lies between \(e^{-\eta_0}\) and \(e^{\eta_0}\). So \(|u|\le e^{\eta_0}T\) on \(A\), and \(|u|\le e^{\eta_0}k\) on \(\partial A\cap G\). Hence \(g=(|u|-e^{\eta_0}k)^+1_A\) is continuous on \(G\cap B(X_i,r')\) and vanishes on \(\partial A\). As in Lemma 2.2, \(\int\nabla g\cdot\nabla\varphi\le e^{\eta_0}T\int\varphi\) for \(0\le\varphi\in H^1(G)\) that vanish outside a smaller disc. So \(g+r'^2e^{\eta_0}T\) satisfies the hypothesis of Lemma 2.1 with \(r=r'\), and
\[g(X_i)\le C_M\Big(r'^{-1}\|g\|_{L^2(G\cap B(X_i,r'))}+\sqrt\pi\,r'^2e^{\eta_0}T\Big)\le C_Me^{\eta_0}T\Big(r'^{-1}|A\cap B(X_i,r')|^{1/2}+\sqrt\pi\,\eta_0^2\Big).\]
For small \(\eta_0\), \(g(X_i)\ge\frac9{10}T-\frac12e^{\eta_0}T\ge\frac14T\). So \(|A\cap B(X_i,r')|\ge cr'^2\). These sets are disjoint and lie in \(\{X\in G:\operatorname{dist}(X,\partial G)<2r'\}\), which has area at most \(C\mu r'\) by Lemma 1.1. So \(N_{\rm fat}\le C\mu/r'\).

*Thin leaves.* Let \(s<s_3\le s_4\). We show
\[\int g_0N_{\rm thin}\,d\xi\le\frac C{(s_3-s)^2}\Big(1+\frac{F(s_3)^+}{\mu^2}\Big)\qquad\Big(\mu\ge\frac C{s_3-s}\Big).\tag{4.4}\]
Let \(A\) be thin, \(c=c_A\). \(A\) is connected, meets \(\partial D_s\) and comes arbitrarily close to \(\partial G\). So it meets \(\partial D_t\) for all \(t\in[s,s_3]\). Let \(m_A(t)=\max_{\bar A\cap\partial D_t}\log v\). Since \(v=c\) on \(\partial A\cap(G\setminus D)\), the maximum is attained in \(A\), and \(\log c<m_A(t)<\log2c\). \(m_A\) is Lipschitz on \([s,s_3]\), because it is the maximum over the angle of the locally Lipschitz function \(\max(\log v,\log c)1_A+\log c\,1_{A^c}\). It has no local maximum in \((s,s_3)\), because a point of \(A\) where such a maximum is attained would be an interior local maximum of \(v\), with \(p=\xi\), \(H\le0\). So \(m_A\) is monotone, or decreasing and then increasing. Hence \(\int_s^{s_3}|m_A'|dt\le2\log2\).

For almost every \(t\) let \(X_t\in A\cap\partial D_t\) be a point where the maximum is attained. The tangential derivative of \(\log v\) vanishes at \(X_t\), and its derivative along the ray \(t\mapsto\mu\Phi(te^{i\theta})\) equals \(m_A'(t)\). As \(\Phi\) is conformal, this means
\[\xi=p(X_t)-a\,\nu_t(X_t),\qquad a=\frac{m_A'(t)}{\mu|\Phi'|},\]
where \(\nu_t\) is the outer normal of \(D_t\). By Chebyshev's inequality \(|m_A'(t)|\le\frac{4\log2}{s_3-s}\) for a set of \(t\) of measure at least \(\frac{s_3-s}2\). For these \(t\), \(|a|\le a_0:=\frac C{\mu(s_3-s)}\le1\). For given \(t\), different leaves give different points \(X_t\). So, with \(n_t(\xi)\) the number of pairs \((X,a)\) with \(X\in\partial D_t\setminus\{u=0\}\), \(|a|\le a_0\), \(p(X)-a\nu_t(X)=\xi\),
\[\frac{s_3-s}2N_{\rm thin}(\xi)\le\int_s^{s_3}n_t(\xi)\,dt .\]
The map \((\sigma,a)\mapsto p-a\nu_t\) has the Jacobian \(|\tau\cdot H\tau-a\varkappa_t|\), where \(\varkappa_t=O(1/\mu)\) is the curvature of \(\partial D_t\). For \(|a|\le1\), \(g_0(p-a\nu_t)\le25g_0(p)\). From \(g_0(p)=8t^2\), \(|p|^2=\frac{1-t}{2t}\) (here \(t=u^2/W\)) and \(|H|\le1+|p|^2+|Q|/|u|\) we get \(g_0(p)|H|\le C(1+ty)\). The area formula and \(dt\,d\sigma=\frac{dX}{\mu|\Phi'|}\) give
\[\int g_0N_{\rm thin}\,d\xi\le\frac2{s_3-s}\cdot2a_0\cdot\frac C\mu\int_{D_{s_3}}(1+ty)\,dX,\]
and \(\int_{D_{s_3}}2ty\le F(s_3)+|D_{s_3}|\) by (F3). This is (4.4).

**(e) Conclusion.** By (4.2), (T3), (c) and (4.3),
\[S-1\le-1+\frac{|U|}{c_0}+C\mu(1+|\xi|)+\#\{X\in U:p=\xi,H\le0\}+N_{\rm thin}.\]
(For the integration replace \(N_{\rm thin}\) by its measurable majorant \(\frac2{s_3-s}\int n_tdt\).) By the area formula and \(\det H\le(1+|p|^2)^2/4\) for \(H\le0\),
\[\int g_0\,\#\{X\in U:p=\xi,H\le0\}\,d\xi=\int_Ug_0(p)\det H\,1_{\{H\le0\}}dX=\int_U8t^2\det H\,1_{\{H\le0\}}\le\int_U\frac{(1+t)^2}2\le2|U| .\]
With (4.1) and \(\int g_0(1+|\xi|)d\xi<\infty\) we obtain, for almost every \(s\in[s_1,s_4)\) and every \(s_3\in(s,s_4]\),
\[F(s)\le\Big(2+\frac{4\pi}{c_0}\Big)|U_s|+C\mu+\frac C{(s_3-s)^2}\Big(1+\frac{F(s_3)^+}{\mu^2}\Big).\tag{4.5}\]
By Lemma 4 with \(K'=\Phi(\{|\zeta|\le s_4\})\), \(F\le C\mu^{k_0}\) on \([0,s_4]\). If \(F\le C\mu^a\) on \([0,s']\) with \(a>2\), then (4.5) with \(s_3=s'\) and the monotonicity of \(F+|D_s|\) give \(F\le C\mu^{\max(2,a-2)}\) on \([0,s'']\) for every \(s''<s'\). After finitely many steps with fixed radii \(F\le C\mu^2\) on \([0,s_5]\) for some \(s_5>s_2\). Now (4.5) with \(s_3=s_5\) and \(s\in[s_1,s_2]\) is the claim. ∎

### 4.2 Proof of Theorem B★

Sections 3.1–3.4 use only (H2). Section 3.7 uses (H2) and (FL). Lemma 7 gives (FL) with \(C_0=2+4\pi/c_0(\alpha,\rho)\), which does not depend on \(\chi\), and \(|\Omega_1\setminus\{\chi=1\}|\) can be made arbitrarily small. ∎

## 5. Theorem A′: Lemma 5 of A8 written out

Here \(\Omega\) is a bounded domain (one component), \(f\in H^1_0(\Omega)\), \(-\Delta f=\mu^2f\), \(f\ne0\), \(G=\mu\Omega\). \(\Phi,\Omega_0,D_s,U_s,F(s)\) are as in 4.1.

**Lemma 8 (= Lemma 5 of the addendum).** For \(0<s_1<s_2<1\) there are \(C,\mu_0\), independent of \(f\) and \(s\), such that for \(\mu\ge\mu_0\) and almost every \(s\in[s_1,s_2]\)
\[F(s)\le\Big(2+\frac4{j_*^2}\Big)|U_s|+C\mu .\]

*Proof.* Part (a) of the proof of Lemma 7 is purely interior and gives (4.1). (T1)–(T3) use only that the sets \(E\) are disjoint, open and connected, that neighbouring arcs lie in different \(E\), and that \(v\) is positive and smooth on \(E\). In the Dirichlet case we apply them to approximating domains on which all suprema are attained.

**(b1) Approximating domains.** Let \(E\) run through the finitely many nodal domains that meet \(\partial D\), and let \(z_1,\dots,z_b\) be the zeros of \(u\) on \(\partial D\). They are regular zeros. Let \(d_E\in C^\infty(E)\) be a regularized distance to \(\partial E\), \(\zeta\) a cut-off function that is 1 near the points \(z_l\) and is supported near them, and \(h=\zeta|u|+(1-\zeta)d_E\). Then \(h>0\) is smooth in \(E\) and tends to 0 at \(\partial E\). For regular values \(\varepsilon_i\downarrow0\) let \(E_i\) be the component of \(\{h>\varepsilon_i\}\) that contains a fixed point of \(E\). Then \(E_i\) is smooth, connected, \(\bar E_i\subset E\) is compact, \(E_i\uparrow E\), \(\{X\in E:\operatorname{dist}(X,\partial E)\ge\delta_i\}\subset E_i\) for some \(\delta_i\to0\), and near each \(z_l\in\partial E\) the set \(E_i\) is \(\{|u|>\varepsilon_i\}\cap E\).

Let \(u_i>0\) be the ground state of \(E_i\) with \(\|u_i\|_{L^2}=\|u\|_{L^2(E)}\), \(-\Delta u_i=\theta_iu_i\), extended by 0. By A2, \(|u|1_E\in H^1_0(E)\) is the ground state of \(E\), with eigenvalue 1. So \(\theta_i\downarrow1\), and \(u_i\to|u|1_E\) in \(H^1_0(E)\), because a weak limit is a normalized minimizer and the norms converge. Moreover:

- \(u_i\to|u|\) in \(C^2\) on compact subsets of \(E\), by interior estimates.
- Near \(z_l\) use \(|u|\) as a coordinate. Then \(\partial E_i\) is the line \(\{|u|=\varepsilon_i\}\), and Schauder estimates up to the boundary are uniform in \(i\). So \(u_i\to|u|\) in \(C^2\) up to the boundary, after the shift of the coordinate by \(\varepsilon_i\).
- \(u_i1_{E_i}\to|u|1_E\) locally uniformly in \(G\). Near a point of \(\partial E\cap G\) this follows from the local maximum principle: \(u_i1_{E_i}\) is a subsolution of \(-\Delta v\le\theta_iv\) in \(\mathbb R^2\), so \(\sup_{B(X,r/2)}u_i\le Cr^{-1}\|u_i\|_{L^2(B(X,r))}\le Cr+o(1)r^{-1}\).

Fix a generic \(\xi\) and put \(v_i=u_ie^{-\xi\cdot X}\), \(p_i=\nabla\log u_i\), \(H_i=\nabla^2\log u_i\). For \(i\ge i_0(\xi)\) the set \(E_i\cap\partial D\) consists of one sub-arc of each arc of \(E\cap\partial D\) (or it is \(\partial D\) if \(b=0\)). On compact parts of the arcs the critical points of \(v|_{\partial D}\) are non-degenerate and persist, with the same sign of \(\partial_\nu\) and distinct values. Near \(z_l\) there are none, because \(|\partial_su_i|\ge c\) and \(u_i\) is small there, so \(|\partial_s\log v_i|\) is large. So \(M\) and \(m\) are the same for \(v_i\) and for \(v\), and the levels of the counted minima stay above a constant \(c_*(\xi)>0\).

**(b2) Leaves.** Apply (T1)–(T3) to the \(E_i\) and \(v_i\). Since \(v_i=0\) on \(\partial E_i\), the supremum of \(v_i\) over every leaf is attained in the leaf. So a leaf without an \(M\)-point contains an interior maximum. With
\[N_i(\xi)=\#\{X\in\textstyle\bigcup_EE_i\setminus D:\ p_i(X)=\xi,\ H_i(X)\le0\}\]
we get \(\lambda\le N_i(\xi)\), and (4.2) and (T3) give \(S\le N_i(\xi)+\#\{\text{good points}\}\).

**(c) Good points.** Let \(x_0\in C'\subset E_i\setminus\operatorname{int}D\) be good, \(c=v_i(x_0)\ge c_*\), \(B=B(x_0)\). Now \(F(x_0)=D\cup\{X\in C':v_i\ge c\}\) is compact, and \(\partial B\subset\{X\in C':v_i\ge c\}\subset E_i\).

*First case: \(B\cap G\not\subset E\).* As in 4.1(c), \(B\) contains a nodal domain of \(u\) that lies in \(U\). By Faber–Krahn its area is at least \(\pi j_*^2\). So there are at most \(|U|/(\pi j_*^2)\) such \(x_0\).

*Second case: \(B\cap G\subset E\).* Let \(\mu_0\) be so large that \(\{\operatorname{dist}(\cdot,D)\le8\}\) is a compact subset of \(G\). We claim that \(B\cap\{\operatorname{dist}(\cdot,D)<7\}\subset C'\) for \(i\ge i_1(\xi)\). Let \(Y\) be in the left side and suppose \(Y\notin E_i\). Then \(Y\in E\) and \(\operatorname{dist}(Y,\partial E)<\delta_i\). Let \(Z\in\partial E\) be a nearest point. On the segment \([Y,Z]\subset G\) we have \(|u|\le C\delta_i\), so by the uniform convergence \(v_i1_{E_i}<c_*\le c\) there. So the segment does not meet \(\partial B\), and \(Z\in B\cap G\setminus E\), a contradiction. So \(Y\in E_i\setminus D\). No component \(C''\ne C'\) of \(E_i\setminus\operatorname{int}D\) meets \(B\), because \(C''\cap\partial B=\emptyset\) and \(C''\) contains points of \(D\). So \(Y\in C'\).

Hence \(\phi=1-v_i/c\) in \(B\), \(\phi=0\) outside \(B\), is continuous on \(\{\operatorname{dist}(\cdot,D)<7\}\), \(0<\phi<1\) in \(B\), and \(\mathcal L\phi=(\theta_i+|\xi|^2)(1-\phi)\ge(1+|\xi|^2)(1-\phi)\) there. The two items of 4.1(c) apply without change. They give at most \(C\mu(1+|\xi|)^{1/2}\) such \(x_0\).

**(e) Conclusion.** For almost every \(\xi\) and \(i\ge i_1(\xi)\)
\[S-1\le\frac{|U|}{\pi j_*^2}+C\mu(1+|\xi|)^{1/2}+N_i(\xi).\]
So the same holds with \(\liminf_iN_i(\xi)\). For \(H_i\le0\), \(\det H_i\le\frac14(\theta_i+|p_i|^2)^2\le\frac14\theta_i^2(1+2|p_i|^2)^2\). By the area formula
\[\int g_0N_i\,d\xi=\sum_E\int_{E_i\setminus D}g_0(p_i)\det H_i\,1_{\{H_i\le0\}}dX\le2\theta_i^2|U| .\]
Fatou's lemma, \(\int g_0=4\pi\) and (4.1) give the claim. ∎

**Proof of Theorem A′.** Integration over the level sets of \(\chi=\eta(|\Phi^{-1}|)\) as in 4.1 gives
\[\int w\,\Delta\chi_\mu\,dX\le\Big(2+\frac4{j_*^2}\Big)\int_G(1-\chi_\mu)\,dX+C\mu .\]
Lemma 8 with a larger \(s_2\) and \(|\Delta w|\le\Delta w+2\) give \(|\Delta w|(\mu U')\le C\mu^2\) for \(U'=\Phi(\{|\zeta|<s_2\})\). This is the hypothesis of Lemma 4 of the addendum (A5). So \(\int_{K'}\ell(\mu x)dx\le C\sqrt\mu\) for compact \(K'\subset U'\). Then A6 applies word for word, with the constant \(1\) in front of \(\int(1-\chi_\mu)\) replaced by \(2+4/j_*^2\): finitely many components of total area \(\ge|\Omega|-\varepsilon\), and Faber–Krahn for the others. ∎

*Remarks.* 1. Only an \(O(1)\)-neighbourhood of \(D\) is used in (c). The addendum works at distance \(\rho_0=c_D\mu\) with an iteration of Bessel functions. That is also correct, but not needed. 2. Lemma 4 of Section 3 does not replace A5 here, because its first step uses the cone condition at the boundary.

## 6. A1–A6 and the input from Jin's manuscript

I read A1–A6 and re-derived every step that Theorems B and A′ use. I found no error.

- **Input.** I evaluated the identity behind Lemma 2.1 (the quadratic form after (3.7)–(3.11)), starting from the definition (3.4), in exact rational arithmetic at 60 random points: no mismatch. This is a test of a rational identity, not a formal proof; the project's earlier check reports the symbolic proof. The sign condition (3.12) I proved again with my own ball arithmetic: with \(y=s^2\), \(\Phi\ge0.33\,s^2\) for \(s\le1\) and \(\Phi\ge1.07\,s^{10}\) for \(s\ge1\), uniformly in \(t\in[0,1]\), and \(j\ge3.06\).
- **A1.** (F1)–(F5) are correct. (F3), (F4) and (2.4) were also verified symbolically (residual 0). Over \(4\cdot10^6\) random jets \(|R|\le0.76\,(1+|\Lambda|/(1+y))\), in agreement with (F2) of Section 3.1.
- **A2, A3, A4.** Correct. In A2 the global boundedness of \(f\) is not needed. In A3 the finiteness of the number of nodal domains comes from Faber–Krahn, as stated.
- **A5.** Correct. I checked in particular: the choice of \(s\) in step 1 (the sum \(\sum c_1(\log a(0)+i)^{-2}\le C/\log a(0)\) is small); the averaging in step 2 (\(|m|(B)\le Ca^{-1}\log^8a\) uses \(\mu^2\le\log^4a\)); the error of the affine approximation on \(B(x_1,4\mathcal L)\), which is \(O(a^{-1}\log^{14}a)\); the identification \(DF=ce^{-i\zeta/2}\), \(|c|=1\), of the limit (\(DF\) is holomorphic with \(\log|DF|=\zeta_2/2\)); and the Rayleigh quotient in step 6, where the exponential gain \(e^{a_1\mathcal L}\), \(a_1\mathcal L\ge0.8\log^5a\), beats all powers of \(a\). Faber–Krahn is applied to a function in \(H^1(\mathbb R^2)\) that vanishes outside \(C'\), which is all that is needed. The contradiction \(\log^5a\le C\mu^2\le C\log^4a\) is uniform in \(f\).
- **A6.** Correct. The components on which \(f\equiv0\) contribute nothing.

## 7. Attempts to break the statements

All of this is numerical evidence, not proof. The scripts are in `checks/`. I found no counterexample.

- **Rectangles** \((0,a)\times(0,b)\), exact: \(\cos\frac{m\pi X_1}a\cos\frac{n\pi X_2}b\) has \((m+1)(n+1)\) nodal domains, and \(\frac{|\Omega|\lambda}{2\pi^2}=\frac{ab}2\big(\frac{m^2}{a^2}+\frac{n^2}{b^2}\big)\ge mn\). So \(\nu\le\frac{|\Omega|\lambda}{2\pi^2}+m+n+1\), and the main terms agree only when \(m/a=n/b\).
- **Square.** 23 eigenvalues \(\lambda\le2210\), six Neumann eigenfunctions each, five or six of them random combinations in the eigenspace. \(\nu-\lambda/2\le1.56\sqrt\lambda\), with the maximum for \(\cos mX_1\cos mX_2\), where it is exactly \(2m+1\). Random combinations are far below. The number of nodal domains with a boundary supremum for some \(|\xi|\le1\) stays below \(2.9\sqrt\lambda\), as Lemma 3 predicts.
- **Sectors** of angle \(\theta/\pi\) between 0.3 and 2, with \(u=J_\nu(\varrho)\cos\nu\varphi\), \(\nu=m\pi/\theta\). The flux out of the corner is \(2\theta-2\pi m\) for \(m\ge1\) and 0 for \(m=0\). The total mass of \(\Delta w\) is at most \(2(\theta-\pi)_+\) in every case, up to rounding, and this is attained for \(m=1\). So the bound \(2\int\varkappa_-\) of Lemma 6 is sharp, also for \(\theta\to2\pi\). \(\nu(u)-|G|/(2\pi^2)\) is \(O(R)\).
- **Disc.** For the Neumann eigenfunctions of order 50 the largest value of (number of nodal domains)/(\(\lambda/4\)) is 0.481. It decreases towards Bobkov's limit 0.4613 (his Remark 2.2) and stays below \(2/\pi\).
- **Counting step of Lemma 7** for Neumann eigenfunctions of the square, 288 triples (eigenfunction, disc \(D\), \(\xi\)): (T1), the inequality in (T2) and (4.2) hold in all cases.
- **Closing points.** (T2) and (T3) on 1198 random positive fields around a disc, with 2437 closing points. In every case at most one closing point is not good, and the regions \(B(x_0)\) of the good ones are disjoint. The inequality of (T2) failed twice on the first grid. In both cases a neck of a superlevel set was narrower than one pixel, and on a finer grid the inequality holds.
- **Constants in Lemma 4 and Lemma 7(c).** Inequality (3.2) held on 1000 random solutions of \(-\Delta u=u\), some with exponential growth. The supremum over \(z\ge0\) of \(e^z(1+z)^{-1/2}/(2\pi I_0(z))\) is 0.399.

## 8. Earlier results for the Neumann problem (credit)

Read at the places given; versions and dates are those of the files.

- Å. Pleijel (1956), Section 7: the square with Neumann conditions. I know this only through Polterovich and Léna, who report it.
- I. Polterovich, arXiv:0805.1553v1 (11 May 2008). Introduction: the boundary is "sufficiently regular (say, piecewise smooth)", and in the Neumann case "the internal cone condition … is satisfied at the corners". Theorem 1.2: constant \(4/j_*^2\) for piecewise real analytic domains. Remark 2.5: the suggestion \(\limsup n_k/k\le2/\pi\) "for any regular bounded planar domain with either Dirichlet or Neumann boundary conditions".
- J. Bourgain, arXiv:1308.4422v1 (20 August 2013), Introduction: "a similar improvement in Pleijel's constant" for "piecewise analytic domains with Neumann boundary condition", without details.
- C. Léna, arXiv:1609.02331v2 (14 December 2016), Theorem 1.4: Pleijel's constant for \(C^{1,1}\) boundary in all dimensions.
- V. Bobkov, arXiv:1802.04357v1 (12 February 2018), Theorem 1.3 and Remark 2.2: the exact constant 0.4613019… for the disc, also with Neumann conditions.
- A. Hassannezhad, D. Sher, arXiv:2303.08094v1 (14 March 2023), Theorem 1.1: \(\gamma(d)-\epsilon(d)\) for Robin and Neumann conditions, \(C^{1,1}\) boundary. The introduction states Polterovich's conjecture for "all planar domains with regular boundary (e.g. Lipschitz)".
- N. De Ponti, S. Farinelli, I. Y. Violo, arXiv:2307.13983v2 (26 September 2023), Corollary 1.3: Pleijel's constant for Neumann eigenfunctions on uniform domains.
- K. Gittins, A. Hassannezhad, C. Léna, D. Sher, arXiv:2411.11427v2 (4 April 2025), Theorem 3.3: \(\gamma(n)-\varepsilon(n)\) for bounded Lipschitz domains, Robin and Neumann.

Here \(\gamma(2)=4/j_*^2=0.6917\). For the plane, all these results except those for the square and the disc have constants close to \(\gamma(2)\). I found no earlier claim of \(2/\pi\) for a general class of Neumann problems (searches on 29 December 2026: arXiv, GitHub, web). A negative search is not a proof of novelty.

**What is new and what is due to others.** The local inequality (Lemma 2.1, (2.8), (2.9)) and the idea of counting tilted maxima are Jin's. The use of \(\Delta\log W\) and \(\Delta\log Z\) for the flux, the Neumann boundary term and the counting argument of A8 are from the addendum. New in this audit: Lemmas 4 and 5, the resolvent proof of Lemma 6, the shorter form of A8(d), Theorem B⁺ and Theorem B★ with Lemma 7(d).

## 9. What this does and does not settle

*It settles*, if Jin's Lemma 2.1 is accepted (it was checked in this project, but it is unrefereed): \(\limsup\nu(u_k)/k\le2/\pi\) for every real orthonormal Neumann eigenbasis on every bounded open set with the interior cone condition whose boundary is a finite union of \(C^2\) arcs. The same holds for Dirichlet conditions on every bounded open set; this part also uses A2, A5 and A6, which the other referee audits. The constant is sharp. If Theorem B★ passes its own audit, no regularity beyond the cone condition is needed in the Neumann case.

*It does not settle:* Neumann domains without the cone condition (outward cusps, rooms and corridors); Robin or mixed conditions; surfaces; higher dimensions; the exact Pleijel constant of a given domain; any rate of convergence.

*Not claimed:* the proof of Theorem B★ uses (H2) only through Lemma 1, Lemma 2 and the chain of discs in Lemma 4. It may extend to uniform domains, the class of De Ponti–Farinelli–Violo. I did not check this.

## 10. Recommendation

1. Replace A7 by Section 3. State the theorem as Theorem B⁺, and give the credit of Section 8.
2. Keep Theorem B★ separate until it has been audited. If it is confirmed, one counting lemma (4.1 (a)–(c)) serves both the Neumann case and Theorem A′, and A7(2) becomes a short alternative proof for piecewise \(C^2\) boundaries.
3. In A8, add the lines of Section 5.
