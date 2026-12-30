*Report of an independent AI agent (Grok Bot using Grok Build) on the first theorem of `NOTE-1-DIRICHLET.md`. No human has checked it.*

# Audit of Theorem A (`NOTE-1-DIRICHLET.md`, Sections A1–A6)

Referee report, 29 December 2026.

Audited: `NOTE-1-DIRICHLET.md` (sha256 14b70632…), A1–A6 only. Theorems B and A′ (A7, A8) were not audited.
Inputs: `jin-main.pdf` (e3c084b7…), cited as [J], and `../../lit-checks/P317.md` (83fdac37…).

**Theorem A.** Let \(\Omega\subset\mathbb R^2\) be a bounded open set whose complement has finitely many components. Then \(\limsup_{k\to\infty}\nu(u_k)/k\le 2/\pi\) for every real orthonormal Dirichlet eigenbasis \((u_k)\).

## 1. Verdict

**VALID WITH MINOR FIXES.**

I derived every step of A1–A6 again and found no gap. One step needs a small correction (finding 1). Several steps are only asserted, and I proved all of them. Section 4 is a complete proof that can replace A1–A6 in a paper.

Theorem A rests on Lemma 2.1 of [J], an unrefereed manuscript. I verified that lemma independently. Section 4.7 reduces it to two finite computations, which I did with my own programs: an exact identity of rational functions and a sign condition in ball arithmetic.

The hypothesis can be weakened at no cost: it is enough that every component of \(\Omega\) has finitely many holes.

## 2. Findings

**Correction needed**

1. *Minor. A2, reverse Fatou lemma.* The text does not say in which variable it is applied. In \(X\) it is not enough: the integrals run over the sets \(\mu_iE_i\), which need not lie in \(\mu E\), and \(\partial E\) may have positive area, so the limsup of the integrands may charge \(\mu\,\partial E\). In \(x=X/\mu_i\in E\) it works. See 4.2(d).

**Steps that are only asserted (all true, proofs supplied)**

2. *A5, step 6, "cannot cross".* For arbitrary disjoint connected sets in the complement of \(\Sigma\) this is false. It is true here because all curves leave \(\Sigma\) on the same side. Step 5 says that they go up, but step 6 does not use it. Proof with the Jordan curve theorem: 4.5, step 6(a).
3. *A5, step 6, "at least \((n+1)/2\) classes".* Proof: 4.5, step 6(b).
4. *A5, step 3, "uniformly in \(z\)".* This needs a compactness argument by contradiction: 4.5, step 3.
5. *A5, step 6, test function.* \(\eta f1_{C'}\in H^1_0(\Omega)\) is asserted, and the energy identity also uses \(\eta^2f1_{C'}\) as a test function. Proof: Lemma 0 in 4.2.
6. *A5, statement.* The hypothesis on \(f\) and the dependence of the constants are missing. One has \(C=C(|K'|,C_0)\) and \(\mu_0=\mu_0(|\Omega|,\operatorname{dist}(K',\partial U'),C_0)\). The part of \(\mu_0\) that comes from step 3 is not explicit. See Section 5.
7. *A3, finiteness.* \(N\) might have infinitely many edges and vertices near a rough boundary. The text states \(\dim H^1_c(N)<\infty\) without a reason. In fact \(\dim H^1_c(N)\le h(\Omega)+\nu(f)\), and \(f\) has only finitely many singular zeros in all of \(\Omega\). The facts about \(H^*_c\) and ends have to be listed. The proof is shorter if one treats \(N\setminus S\) at once. See 4.3.
8. *A2, filling holes.* One has to check that \(E_i\Subset E_{i+1}\) and \(h(E_i)\le h(E)\) hold after filling. Both do: 4.2(b). If \(h(E)=\infty\), the second inequality of Lemma 1 is void. This case is never used, by Lemma 2.
9. *A6.* Lemma 4 on \(\operatorname{supp}\tilde\chi_i\) needs a third cut-off that is 1 near \(\operatorname{supp}\tilde\chi_i\). The statement \(h(\Omega_i)<\infty\) needs the remark that a bounded component of \(\mathbb R^2\setminus\Omega_i\) is never contained in \(\Omega\). See 4.6.
10. *A2 and A6, "step 3", "step 16".* These refer to the separate check file. A paper needs the statements themselves.

**Credit**

11. *(F3).* The inequality \(\Delta\log W\ge-1\) with point masses \(4\pi(n-1)\) is Theorem 3.3 of R.-T. Dong (1992) in the flat case. It must be cited.
12. *Lemma 2.* This is Euler's formula for nodal sets, here without boundary regularity. The regular case is known and must be cited. See Section 7.
13. *Pleijel's bound \(4/j_{0,1}^2\) for rough domains* is known (van den Berg–Gittins 2016; De Ponti–Farinelli–Violo 2023) and should be mentioned.

**Remarks**

14. *(F3).* Exactly \(2y=2ty+|\nabla w|^2\), so \(y\le2ty+|\nabla w|^2\) has room.
15. *Scope.* The hypothesis on \(\mathbb R^2\setminus\Omega\) enters only through \(h(\Omega_i)<\infty\) for the components \(\Omega_i\) of \(\Omega\). So the theorem holds for every bounded open set all of whose components have finitely many holes, even if there are infinitely many components.

## 3. Short answers to the eight points

1. **Use of [J].** Correct. (2.5), (2.8) and (2.9) are used with the right signs. At a zero of order \(n\ge2\) the outward flux of \(V=J+K\) is \(\pi\sigma(n-2)\ge0\), and it enters with the favourable sign.
2. **A1.** (F1)–(F5) are correct, with the stated point masses. The terms of size \(\sqrt y\) cancel because \(k(t)=\lim_{y\to\infty}b\) exactly.
3. **Lemma 1.** Correct after finding 1.
4. **Lemma 2.** Correct.
5. **Lemmas 3 and 4.** Correct. The bound of Lemma 4 holds for all \(\mu\ge\mu_0\), with constants as in finding 6.
6. **A6.** Correct. All eigenbases, orderings and multiplicities are covered, because the estimate is uniform over all real eigenfunctions with eigenvalue \(\mu^2\).
7. **Breaking it.** No counterexample. The bound is attained in the limit on many rough sets (Section 6).
8. **Novelty.** I found no earlier result with \(2/\pi\) for rough domains (Section 7).

## 4. Complete proof of Theorem A

### 4.0 Conventions and input

Throughout, \(\Omega\subset\mathbb R^2\) is a bounded open set, \(f\in H^1_0(\Omega)\) is real, \(-\Delta f=\mu^2f\), and \(f\) does not vanish identically on any component of \(\Omega\). On \(\mu\Omega\) put \(u(X)=f(X/\mu)\). Then \(-\Delta u=u\), and \(u\) is real analytic. A nodal domain is a component of \(\{f\ne0\}\), and \(\nu(f)\) is their number.

We identify a vector \((v_1,v_2)\) with \(v_1-iv_2\). Let \(D=\partial_1-i\partial_2\), \(\bar D=\partial_1+i\partial_2\). For real \(g\) the gradient is \(Dg\). Moreover \(\operatorname{div}V=\Re\bar DV\), \(v\cdot v'=\Re(\bar vv')\), \(\Delta=\bar DD\). Put \(P=Du\), \(Q=D^2u\), \(R=D^3u\). Then \(\bar DP=-u\), \(\bar DQ=-P\), \(\bar DR=-Q\), \(\bar D\bar P=\bar Q\), \(\bar D\bar Q=\bar R\). Let
\[W=u^2+2|P|^2,\quad Z=W+|Q|^2,\quad \varsigma=\frac u{\sqrt W},\quad t=\varsigma^2,\quad y=\frac{|Q|^2}W,\quad r=1+y=\frac ZW,\quad \omega=\frac{\Re(Q\bar P^2)-u|Q|^2}{W^{3/2}},\]
\[w=\log W,\quad \ell=\log(1+y)=\log Z-w,\quad \Lambda=D\log Z,\quad \sigma=4-\pi .\]
Then
\[|P|^2/W=(1-t)/2,\qquad 2\sqrt y\le r,\qquad |\omega|\le\sqrt y+y\le2r. \tag{1}\]
Where \(u\ne0\) put \(p=\nabla\log|u|\), \(H=\nabla^2\log|u|\).

**Zeros.** Let \(u\) vanish to order \(n\ge1\) at a point, let \(\zeta\) be the centred complex coordinate and \(\rho=|\zeta|\). The lowest Taylor polynomial is harmonic, so for some \(C\ne0\)
\[u=\Re(C\zeta^n)+O(\rho^{n+1}),\quad P=nC\zeta^{n-1}+O(\rho^n),\quad Q=2n(n-1)C\zeta^{n-2}+O(\rho^{n-1}). \tag{2}\]
The zeros of order \(n\ge2\) are the points with \(W=0\). They are isolated and are called singular. At a singular zero
\[Dw=\frac{2n-2}\zeta+O(1),\qquad \Lambda=\frac{2n-4}\zeta+O(1),\qquad y=\frac{2(n-1)^2}{\rho^2}(1+O(\rho)),\qquad t=O(\rho^2). \tag{3}\]
The function \(1/\zeta\) is the vector field \((\zeta_1,\zeta_2)/\rho^2\). Its flux through \(|\zeta|=\rho\) is \(2\pi\).

**The fields of [J].** Let \(q=1+t\), \(\kappa=2/25\), and
\[m=4q^2\int_0^1\frac{s^2(1-s^2)}{(1+s^2)^2(1+ts^2)}ds,\quad z=\frac mq,\quad \alpha=\frac{2(\sigma-m)}{1-t},\quad \eta=\frac{\alpha+3z-2}t,\quad j=2+\alpha+\frac{(1-3t)z}q+\kappa(6t^2-2t-1),\]
\[a=\varsigma\Big(1+\big(1-\tfrac\alpha2\big)\tfrac yr\Big)+\kappa\,\frac{\varsigma yq((4t+2)y+3t-3)}{4r^2},\qquad b=3+\big(1-\tfrac\alpha2-z\big)\tfrac yr+\kappa\,\frac{y((8t^2+4t)y+11t^2+6t-1)}{4r^2},\]
\[A=-\frac{\alpha+(2-z)y}{r^2}-\kappa\,\frac{(2t^2-t-1)y^2-(t^2+9t+6)y+3-3t^2}{2r^3},\qquad B=-\frac{\varsigma\eta}{r^2}+\kappa\,\frac{\varsigma((7t+1)y+15t+9)}{2r^3},\]
\[h_*=\sigma-\frac mr+\kappa\Big(\frac{q^3}{r^2}-\frac{q(q^2+12t)}{4r}\Big),\qquad k(t)=\frac1{1-t}\int_t^1j ,\]
\[J=(a+A\omega)\frac P{\sqrt W}+(b+B\omega)\frac{Q\bar P}W+\frac{h_*}4\Lambda,\qquad K=-k(t)\frac{uP+Q\bar P}W,\qquad V=J+K .\]
The functions \(z,\alpha,\eta,j,k\) are smooth on \([0,1]\), \(j>0\) and \(\int_0^1j=\pi\). So \(J,K\) are smooth on \(\{W>0\}\). We use three facts, proved in 4.7:

- **(J1)** \(1+\operatorname{div}J\ge j\omega^2/(1+y)\) on \(\{W>0\}\) ([J, Lemma 2.1]).
- **(J2)** On \(\{u\ne0\}\), \(\operatorname{div}K=\Psi(p)\det H\) with \(\Psi(\xi)=4\tau^2j(\tau)\), \(\tau=(1+2|\xi|^2)^{-1}\), and \(\int_{\mathbb R^2}\Psi=2\pi^2\) ([J, (2.9)]).
- **(J3)** On \(\{u\ne0\}\), \(t=(1+2|p|^2)^{-1}\) and \(4t^2\det H=t(1+y)+2\varsigma\omega\) ([J, (2.4)]).

Put \(\Theta=\Psi(p)\det H\) where \(u\ne0\) and \(H\le0\), and \(\Theta=0\) elsewhere. For a bounded connected open \(E\) let \(h(E)\in\{0,1,\dots,\infty\}\) be the number of bounded components of \(\mathbb R^2\setminus E\). Let \(j_*=j_{0,1}\). The Faber–Krahn inequality says \(\lambda_1(O)\ge\pi j_*^2/|O|\) for bounded open \(O\).

### 4.1 Pointwise facts

- **(F1)** \(1+\operatorname{div}V\ge0\) and \(0\le\Theta\le1+\operatorname{div}V\) a.e., and \(\Theta\le C_1:=\max_{[0,1]}j(t)(1+t)^2/4\).
- **(F2)** \(V=\frac\sigma4\Lambda+\mathcal E\) with \(|\mathcal E|\le C(1+|\Lambda|/\sqrt y)\), \(C\) absolute.
- **(F3)** On \(\{W>0\}\), \(\Delta w=2ty-(1-t)\ge-1\) and \(|\nabla w|^2=2y(1-t)\), so \(2y=2ty+|\nabla w|^2\). As a distribution on \(\mu\Omega\), \(\Delta w\) is this function plus \(\sum4\pi(n_z-1)\delta_z\) over the singular zeros \(z\).
- **(F4)** Almost everywhere \(\Delta\log Z\ge|\Lambda|^2/(2y)-1\), and \(|\Lambda|^2/y\) is locally bounded. As a distribution, \(\Delta\log Z\) is the pointwise function plus \(\sum4\pi(n_z-2)\delta_z\ge0\).
- **(F5)** Let \(u=0\), \(\nabla u\ne0\) on a smooth curve with unit normal \(\nu\) and curvature \(\varkappa\) (positive for a circle with outer normal). Then \(\partial_\nu w=-2\varkappa\).

*Proof of (F1).* By (J3), \(\Psi(p)\det H+\frac{j\omega^2}r=j\big(\varsigma^2r+2\varsigma\omega+\frac{\omega^2}r\big)=\frac jr(\varsigma r+\omega)^2\ge0\). By (J1), (J2), \(1+\operatorname{div}V\ge\frac{j\omega^2}r+\Psi(p)\det H\). The right side is \(\ge0\) and \(\ge\Psi(p)\det H\). If \(H\le0\), then \(0\le\det H\le(\operatorname{tr}H)^2/4=(1+|p|^2)^2/4\), since \(\operatorname{tr}H=-1-|p|^2\). As \(|p|^2=(1-t)/(2t)\), we get \(\Theta\le4t^2j\cdot\frac{(1+t)^2}{16t^2}\).

*Proof of (F2).* First,
\[k(t)=4-\tfrac\alpha2-z+\kappa(2t^2+t)=\lim_{y\to\infty}b. \tag{4}\]
Indeed \(j=4-2(tz)'+\kappa(6t^2-2t-1)\) and \(z(1)=\sigma/2\) by 4.7. So \(\int_t^1j=4(1-t)-\sigma+2tz+\kappa t(1-t)(1+2t)\). On the other side \((1-t)(4-\frac\alpha2-z)=4(1-t)-(\sigma-m)-(1-t)z=4(1-t)-\sigma+2tz\), because \(m=(1+t)z\). From the formulas,
\[b-k=-\frac{1-\frac\alpha2-z}r+\frac\kappa4\cdot\frac{(11t^2+6t-1)y-(8t^2+4t)(1+2y)}{r^2}=O(1/r),\]
\(h_*-\sigma=O(1/r)\), \(A=O(1/r)\), \(B=O(1/r^2)\), and \(a,k\) are bounded. All constants are absolute. Now
\[V-\frac\sigma4\Lambda=(a+A\omega-k\varsigma)\frac P{\sqrt W}+(b-k+B\omega)\frac{Q\bar P}W+\frac{h_*-\sigma}4\Lambda .\]
By (1) the first term is \(O(1)\), the second is \(O(\sqrt y/r)=O(1)\), and the third is \(O(|\Lambda|/r)=O(|\Lambda|/\sqrt y)\).

*Proof of (F3).* \(DW=2uP+2(Q\bar P-uP)=2Q\bar P\), and \(\bar D(2Q\bar P)=2(|Q|^2-|P|^2)\). So \(\Delta w=2y-(1-t)-4|Q|^2|P|^2/W^2=2y-(1-t)-2y(1-t)\) and \(|\nabla w|^2=4|Q|^2|P|^2/W^2=2y(1-t)\). Near a singular zero this function \(\Delta w\) is bounded by (3), and the flux of \(\nabla w\) through small circles tends to \(2\pi(2n-2)\).

*Proof of (F4).* \(DZ=R\bar Q+Q\bar P\) and \(\Delta Z=|R|^2-|P|^2\). Where \(Q\ne0\), insert \(R=(DZ-Q\bar P)/\bar Q\). This gives \(\Delta Z=(|DZ|^2-2\Re(\overline{DZ}\,Q\bar P))/|Q|^2\) and
\[\Delta\log Z=\frac{|\Lambda|^2}y-\frac{2\Re(\bar\Lambda Q\bar P)}{yW}.\]
The last term is at most \(\sqrt2|\Lambda|/\sqrt y\le|\Lambda|^2/(2y)+1\) in modulus. The set \(\{Q=0\}\) is null: \(Q\) is real analytic, and \(Q\equiv0\) on a component would give \(P=-\bar DQ=0\) and \(u=-\bar DP=0\) there. Where \(W>0\), \(|\Lambda|^2/y=|R\bar Q+Q\bar P|^2W/(Z^2|Q|^2)\le(|R|+|P|)^2W/Z^2\). Near a singular zero use (3). The point masses follow from \(\Lambda=(2n-4)/\zeta+O(1)\).

*Proof of (F5).* On the curve \(\nabla u=u_\nu\nu\) and \(0=\Delta u=u_{\nu\nu}+\varkappa u_\nu\). So \(\partial_\nu W=4u_\nu u_{\nu\nu}=-4\varkappa u_\nu^2\), while \(W=2u_\nu^2\). ∎

**Flux of \(V\).** At a singular zero \(|\Lambda|/\sqrt y\) is bounded by (3), so (F2) gives
\[V=\frac{\sigma(n-2)}{2\zeta}+O(1). \tag{5}\]

### 4.2 Lemmas 0 and 1

**Lemma 0.** Let \(\Sigma\subset\Omega\) be relatively closed, \(\theta:\mathbb R^2\to[0,1]\) Lipschitz with \(\theta=0\) on \(\Sigma\), and \(O\) a component of \(\{f\ne0\}\setminus\Sigma\). Then \(\theta f1_O\) and \(\theta^2f1_O\) lie in \(H^1_0(O)\), with gradients \(1_O\nabla(\theta f)\) and \(1_O\nabla(\theta^2f)\). In particular \(f1_E\in H^1_0(E)\) for every nodal domain \(E\) (take \(\Sigma=\emptyset\), \(\theta=1\)).

*Proof.* Say \(f>0\) on \(O\). Take \(\varphi_i\in C_c^\infty(\Omega)\) with \(\varphi_i\to f\) in \(H^1\), and \(g_i=\min(\varphi_i^+,f^+)\). The lattice operations are continuous in \(H^1\), so \(g_i\to f^+\) in \(H^1(\Omega)\). Let \(\varepsilon>0\). The function \(v=(\theta-\varepsilon)^+(g_i-\varepsilon)^+1_O\) vanishes outside \(\operatorname{supp}\varphi_i\cap\{f\ge\varepsilon\}\cap\{\theta\ge\varepsilon\}\cap\bar O\). This set is a compact subset of \(\Omega\). It does not meet \(\partial O\), because \(\partial O\cap\Omega\subset\{f=0\}\cup\Sigma\). So it is a compact subset of \(O\). On the open set \(\{f>\varepsilon/2,\ \theta>\varepsilon/2\}\) the function \(1_O\) is locally constant. Hence \(v\in H^1_0(O)\), with gradient \(1_O\nabla((\theta-\varepsilon)^+(g_i-\varepsilon)^+)\). Let \(i\to\infty\), then \(\varepsilon\to0\). This gives the claim for \(\theta f1_O\). Multiply by \(\theta\) for the other one. ∎

**Lemma 1.** Let \(E\) be a nodal domain of \(f\). Then \(\mu^2=\lambda_1(E)\), hence \(|E|\ge\pi j_*^2/\mu^2\), and
\[\int_{\mu E}\Theta\,dX\ge2\pi^2,\qquad \int_{\mu E}(\Delta w+1)\,dX\le|\mu E|+4\pi(h(E)-1).\]

*Proof.* Let \(f>0\) on \(E\).

**(a) Ground state.** By Lemma 0, \(f1_E\) is a positive weak solution of \(-\Delta v=\mu^2v\) in \(H^1_0(E)\). So it is not orthogonal to the positive first eigenfunction of the connected set \(E\). Hence \(\mu^2=\lambda_1(E)\), and this eigenvalue is simple. Consequently \(\nu(f)\le|\Omega|\mu^2/(\pi j_*^2)<\infty\).

**(b) Exhaustion.** There are connected open sets \(E_i\) with smooth boundary, \(\bar E_i\subset E_{i+1}\), \(\bigcup E_i=E\) and \(h(E_i)\le h(E)\). To see this, take a smooth proper function \(\psi:E\to[0,\infty)\), a point \(x_0\in E\), and regular values \(t_i\uparrow\infty\) with \(t_1>\psi(x_0)\). Let \(E_i'\) be the component of \(\{\psi<t_i\}\) that contains \(x_0\). It has smooth boundary, \(\bar E_i'\subset E_{i+1}'\), and \(\bigcup E_i'=E\), because every point of \(E\) is joined to \(x_0\) by a compact path in \(E\). Let \(E_i\) be the union of \(E_i'\) and of the finitely many bounded components of \(\mathbb R^2\setminus E_i'\) that are contained in \(E\). Then \(E_i\) is connected and open and has smooth boundary.

- *\(\bar E_i\subset E_{i+1}\).* Let \(B\) be one of the added components. Since \(\partial B\subset\bar E_i'\subset E_{i+1}'\), every component of \(\mathbb R^2\setminus E_{i+1}'\) that meets \(B\) is contained in \(B\subset E\), so it was added to \(E_{i+1}'\). Hence \(B\subset E_{i+1}\).
- *\(h(E_i)\le h(E)\).* Every bounded component of \(\mathbb R^2\setminus E_i\) contains a point of \(\mathbb R^2\setminus E\), hence a whole component of \(\mathbb R^2\setminus E\). Different ones contain different ones.

**(c) Convergence.** Let \(f_i>0\) be the ground state of \(E_i\) and \(\mu_i^2=\lambda_1(E_i)\). Every function in \(C_c^\infty(E)\) lies in \(C_c^\infty(E_i)\) for large \(i\), so \(\mu_i\downarrow\mu\). Hence \((f_i)\), normalized in \(L^2\), is a minimizing sequence for \(\lambda_1(E)\) and converges in \(L^2\) to the normalized \(f1_E\). By interior regularity it converges in \(C^\infty\) on compact subsets of \(E\). \(\Theta\) and \(\Delta w\) do not change if \(f\) is multiplied by a constant, so we may assume \(f_i\to f\).

**(d) First inequality.** Let \(u_i(X)=f_i(X/\mu_i)\) on \(\mu_iE_i\), and let \(p_i,H_i,W_i,w_i,\Theta_i\) belong to \(u_i\). For \(\xi\in\mathbb R^2\) the function \(u_ie^{-\xi\cdot X}\) is positive in \(\mu_iE_i\) and zero on the boundary. It has an interior maximum, and there \(p_i=\xi\), \(H_i\le0\). So \(p_i\) maps \(\{H_i\le0\}\) onto \(\mathbb R^2\). Since \(\det H_i\ge0\) on this set, the area formula gives \(\int_{\mu_iE_i}\Theta_i\ge\int_{\mathbb R^2}\Psi=2\pi^2\). In the variable \(x=X/\mu_i\), and with (F1) for \(u_i\),
\[2\pi^2\le\int_E\Phi_i\,dx,\qquad \Phi_i(x)=\mu_i^2\,1_{E_i}(x)\,\Theta_i(\mu_ix)\le\mu_1^2C_1 .\]
Since \(|E|<\infty\), the reverse Fatou lemma gives \(2\pi^2\le\int_E\limsup_i\Phi_i\). The function \((p,H)\mapsto\Psi(p)\det H\,1_{\{H\le0\}}\) is upper semicontinuous, because \(\{H\le0\}\) is closed and the function is continuous and \(\ge0\) on it. By (c), \(\limsup_i\Phi_i(x)\le\mu^2\Theta(\mu x)\) for \(x\in E\). This is the first claim.

**(e) Second inequality.** We may assume \(h(E)<\infty\). By Hopf's lemma \(\partial_\nu f_i<0\) on \(\partial E_i\). So \(W_i>0\) on the closure of \(\mu_iE_i\), and \(w_i\) is smooth there. The boundary consists of \(h(E_i)+1\) closed curves with total curvature \(2\pi(1-h(E_i))\) with respect to the outer normal. By the divergence theorem and (F5), \(\int_{\mu_iE_i}\Delta w_i=-2\oint\varkappa=4\pi(h(E_i)-1)\). In the variable \(x\),
\[\int_{E_i}\mu_i^2(\Delta w_i+1)(\mu_ix)\,dx=\mu_i^2|E_i|+4\pi(h(E_i)-1)\le\mu_i^2|E|+4\pi(h(E)-1).\]
The integrands are \(\ge0\) by (F3) and converge pointwise on \(E\). Fatou's lemma gives the claim. ∎

### 4.3 Lemma 2

**Lemma 2.** Let \(\Omega\) be connected with \(h(\Omega)<\infty\), and let \(E_1,\dots,E_\nu\) be the nodal domains of \(f\). Then all \(h(E_i)\) are finite, \(f\) has only finitely many singular zeros in \(\Omega\), and for every finite set \(F\) of singular zeros, with orders \(n_z\),
\[\sum_{i=1}^\nu(h(E_i)-1)+\sum_{z\in F}(n_z-1)\le h(\Omega)-1 .\]

*Facts used.* \(H_c^*\) is cohomology with compact supports and real coefficients of locally compact Hausdorff spaces.

- **(C1)** For closed \(A\subset X\) there is an exact sequence \(\dots\to H^k_c(X\setminus A)\to H^k_c(X)\to H^k_c(A)\to H^{k+1}_c(X\setminus A)\to\dots\)
- **(C2)** If \(X\) is a disjoint union of open sets \(X_\lambda\), then \(H^k_c(X)=\bigoplus H^k_c(X_\lambda)\).
- **(C3)** \(H^0_c(X)\) is the space of locally constant functions with compact support. For connected \(X\) it is \(\mathbb R\) if \(X\) is compact and \(0\) otherwise.
- **(C4)** For a connected bounded open \(O\subset\mathbb R^2\): \(H^0_c(O)=0\), \(\dim H^1_c(O)=h(O)\), \(\dim H^2_c(O)=1\). For the second, apply (C1) to \(O\subset S^2\) and \(A=S^2\setminus O\): \(0\to H^0(S^2)\to H^0(A)\to H^1_c(O)\to H^1(S^2)=0\). The components of \(A\) are the bounded components of \(\mathbb R^2\setminus O\) and the unbounded one together with \(\infty\).
- **(C5)** \(H^k_c=0\) for \(k\ge1\) on a finite set and for \(k\ge2\) on a locally finite graph. For a finite connected graph \(\dim H^1-\dim H^0=\#\text{edges}-\#\text{vertices}\). For a circle this difference is 0.
- **(C6)** Let \(X\) be connected and locally connected, \(C\subset X\) compact, and let \(X\setminus C\) have at least \(e\) components that are not relatively compact in \(X\). Then \(\dim H^1_c(X)\ge e-1\). For this use the exact sequence \(H^0(X)\to H^0_\infty(X)\to H^1_c(X)\) with \(H^0_\infty(X)=\varinjlim H^0(X\setminus C')\), \(C'\) compact. The indicator functions of the \(e\) components are linearly independent in \(H^0_\infty(X)\), because no compact \(C'\) contains one of them, and \(H^0(X)=\mathbb R\).

*Proof of Lemma 2.* Let \(N=\{f=0\}\subset\Omega\) and \(U=\Omega\setminus N=\bigcup E_i\). Near a zero of order \(n\) write \(f=\rho^nG(\rho,\theta)\) with \(G\) analytic. By (2), \(G(0,\cdot)\) is a multiple of \(\cos(n\theta+c)\), with \(2n\) simple zeros. By the implicit function theorem \(N\) consists there of \(2n\) arcs that start at the zero and are otherwise disjoint. So \(N\) is closed in \(\Omega\) and is a locally finite graph without isolated points. Its vertices are the singular zeros \(z\), of degree \(2n_z\ge4\). It may contain circles without vertices, and arcs that run to \(\partial\Omega\) (add vertices of degree 2 on them to get a graph in the usual sense). A priori there may be infinitely many edges and vertices near \(\partial\Omega\). By (C1), (C4), (C5),
\[0\to H^0_c(N)\to H^1_c(U)\to H^1_c(\Omega)\to H^1_c(N)\to H^2_c(U)\to H^2_c(\Omega)\to0. \tag{6}\]
Let \(d_k=\dim H^k_c(N)\). Then \(d_1\le h(\Omega)+\nu<\infty\).

Let \(F\) be a finite, possibly empty, set of singular zeros. By (C1),
\[0\to H^0_c(N\setminus F)\to H^0_c(N)\to\mathbb R^{|F|}\to H^1_c(N\setminus F)\to H^1_c(N)\to0. \tag{7}\]
For a component \(A\) of \(N\setminus F\) let \(e_A\) be the number of arcs of \(N\) at points of \(F\) that lie in \(A\). So \(\sum_Ae_A=\sum_{z\in F}2n_z\).

**Claim.** \(\dim H^1_c(A)-\dim H^0_c(A)\ge e_A/2\).

- *\(A\) compact.* Then \(e_A=0\). \(A\) is a circle or a finite connected graph with all degrees \(\ge4\), so it has at least as many edges as vertices. Use (C5).
- *\(A\) not compact, \(e_A=0\).* Then \(H^0_c(A)=0\), and there is nothing to prove.
- *\(e_A\ge1\).* Then \(A\) is not compact and \(H^0_c(A)=0\). Take disjoint small closed discs \(B_z\subset\Omega\), \(z\in F\), such that \(N\cap B_z\) consists of \(2n_z\) arcs from \(z\) to \(\partial B_z\) that cross \(\partial B_z\) transversally. Exactly \(e_A\) of these arcs, without \(z\), lie in \(A\). Let \(C\subset A\) be the set of their \(e_A\) endpoints on the circles, and \(A_0=A\setminus\bigcup\operatorname{int}B_z\). The \(e_A\) open arcs inside the discs are components of \(A\setminus C\) that are not relatively compact in \(A\).
  - If \(A_0\) is compact, it is a finite graph. The points of \(C\) have degree 1 in it, and all other vertices have even degree. The sum of the degrees is even, so \(e_A\) is even and \(e_A\ge2\).
  - If \(A_0\) is not compact, \(A_0\setminus C\) has at most \(e_A\) components: \(A\) is connected, so each of them has a point of \(C\) in its closure, and only one arc of \(A_0\) starts at each point of \(C\). Their closures and \(C\) cover \(A_0\), so one of them is not relatively compact. Together there are at least \(e_A+1\ge2\) such components.

  In both cases (C6) gives \(\dim H^1_c(A)\ge\max(e_A,2)-1\ge e_A/2\).

*Conclusion.* The claim with \(F=\emptyset\) and (C2) give \(d_0\le d_1<\infty\). By (6) \(\sum h(E_i)=\dim H^1_c(U)<\infty\), and the alternating sum is \(\sum_i(h(E_i)-1)=h(\Omega)-1-(d_1-d_0)\). For general \(F\) all spaces in (7) are finite dimensional, and
\[d_1-d_0=\sum_A\big(\dim H^1_c(A)-\dim H^0_c(A)\big)-|F|\ge\sum_{z\in F}n_z-|F|=\sum_{z\in F}(n_z-1).\]
This is the inequality. It implies \(\sum_{z\in F}(n_z-1)\le h(\Omega)-1+\nu\) for every finite \(F\), so there are finitely many singular zeros. ∎

### 4.4 Lemma 3

**Lemma 3.** Let \(\Omega\) be connected, \(h(\Omega)<\infty\), \(\chi\in C_c^\infty(\Omega;[0,1])\), \(\chi_\mu(X)=\chi(X/\mu)\). Then
\[\langle\Delta w,\chi_\mu\rangle\le\int_{\mu\Omega}(1-\chi_\mu)\,dX+4\pi(h(\Omega)-1),\qquad |\Delta w|(\{\chi_\mu=1\})\le3|\mu\Omega|+4\pi h(\Omega).\]

*Proof.* By (F3), \(\Delta w+1\) is a non-negative measure. On the nodal set, which is null, it has only the point masses \(4\pi(n_z-1)\). The set \(S\) of singular zeros in \(\operatorname{supp}\chi_\mu\) is finite. By Lemmas 1 and 2,
\[\langle\Delta w+1,\chi_\mu\rangle\le\sum_i\int_{\mu E_i}(\Delta w+1)+4\pi\sum_{z\in S}(n_z-1)\le|\mu\Omega|+4\pi\Big(\sum_i(h(E_i)-1)+\sum_{z\in S}(n_z-1)\Big)\le|\mu\Omega|+4\pi(h(\Omega)-1).\]
Subtract \(\int\chi_\mu\). For the second claim, \(|\Delta w|\le\Delta w+2\), so \(|\Delta w|(\{\chi_\mu=1\})\le\langle\Delta w,\chi_\mu\rangle+2|\mu\Omega|\). ∎

### 4.5 Lemma 4

**Lemma 4.** Let \(K'\subset U'\Subset\Omega\), \(K'\) compact, \(U'\) open, \(d_0=\operatorname{dist}(K',\mathbb R^2\setminus U')\), \(C_0\ge1\). There are \(C=C(|K'|,C_0)\) and \(\mu_0=\mu_0(|\Omega|,d_0,C_0)\) such that, if \(\mu\ge\mu_0\) and \(|\Delta w|(\mu U')\le C_0\mu^2\), then \(\int_{K'}\ell(\mu x)\,dx\le C\sqrt\mu\).

*Proof.* From now on \(W\) and \(w\) are functions of \(x\in\Omega\): \(W=f^2+2\mu^{-2}|Df|^2\), \(w=\log W\), and \(D,\nabla,\Delta\) act in \(x\). By (F3), \(\Delta w\ge-\mu^2\). Let \(\mathfrak m=\Delta w|_{U'}\). By scaling \(|\mathfrak m|(U')\le C_0\mu^2\).

**Step 0. Reduction.** On \(U'\) write \(w=p_0+g\), \(p_0(x)=\frac1{2\pi}\int\log|x-x'|\,d\mathfrak m(x')\), \(g\) harmonic. By (F3), \(1+y\le1+2ty+\mu^{-2}|\nabla w|^2\), so for \(\mu\ge1\)
\[\ell\le\log(1+2ty)+2\log(1+|\nabla p_0|)+2\log(1+|\nabla g|).\]
Since \(2ty\le\mu^{-2}\Delta w+1\) off the singular zeros, \(\int_{K'}\log(1+2ty)\le\int_{K'}2ty\le C_0+|K'|\). Since \(\int_{K'}|x-x'|^{-1}dx\le2\sqrt{\pi|K'|}\), we have \(\int_{K'}|\nabla p_0|\le C_0\mu^2\sqrt{|K'|/\pi}\), and by Jensen's inequality \(\int_{K'}\log(1+|\nabla p_0|)\le C(1+\log\mu)\). So it is enough to show
\[\max_{K'}|\nabla g|\le e^{\sqrt\mu}\qquad\text{for }\mu\ge\mu_0. \tag{8}\]
Suppose that (8) is false. Below, \(c,C\) depend only on \(C_0\), and "\(a\) large" means \(a\ge A\) with \(A\) depending only on \(C_0\) (and on \(R,\varepsilon\) where they occur).

**Step 1. A point where \(\nabla g\) does not grow fast.** For \(0\le s<d_0\) let \(a(s)=\max\{|\nabla g(x)|:\operatorname{dist}(x,K')\le s\}\). Then \(a(0)>e^{\sqrt\mu}\). Put \(s_0=0\) and \(s_{i+1}=s_i+(\log a(s_i))^{-2}\), and stop at the first \(i\) with \(a(s_{i+1})\le e\,a(s_i)\). Until then \(\log a(s_i)\ge\sqrt\mu+i\), so every \(s_i\) is at most \(\sum_{l\ge0}(\sqrt\mu+l)^{-2}\le2/\sqrt\mu\le d_0/4\), if \(\sqrt\mu\ge\max(1,8/d_0)\). Since \(a(d_0/4)<\infty\), the process stops. So there is \(s\le d_0/4\) such that, with
\[a:=a(s)=|\nabla g(x_*)|,\qquad \delta:=(\log a)^{-2},\]
we have \(|\nabla g|\le ea\) on \(B(x_*,\delta)\subset U'\). Also \(\mu^2\le\log^4a\). Since \(\nabla g\) is harmonic, \(|\nabla^2g|\le C_ha/\delta\) on \(B(x_*,\delta/2)\), \(C_h\) absolute.

**Step 2. \(w\) is almost affine near a suitable point.** Let \(\mathcal L=a^{-1}\log^5a\) and \(c_2=\min(\frac14,\frac1{20C_h})\). By Fubini the mean of \(|\mathfrak m|(B(x,a^{-1/2}))\) over \(x\in B(x_*,c_2\delta)\) is at most \(\pi a^{-1}|\mathfrak m|(U')/(\pi c_2^2\delta^2)\le Ca^{-1}\log^8a\). So there is \(x_1\in B(x_*,c_2\delta)\) with
\[|\mathfrak m|(B(x_1,a^{-1/2}))\le Ca^{-1}\log^8a .\]
Split \(p_0=p'+p''\), where \(p'\) is the potential of \(\mathfrak m|_{B(x_1,a^{-1/2})}\). On \(B(x_1,a^{-1/2}/2)\) we have \(|\nabla p''|\le Ca^{1/2}\log^4a\) and \(|\nabla^2p''|\le Ca\log^4a\). Let \(\mathcal A\) be the first order Taylor polynomial of \(g+p''\) at \(x_1\), and \(a_1=|\nabla\mathcal A|\). For large \(a\):

- \(B(x_1,8\mathcal L)\subset B(x_*,\delta/2)\cap B(x_1,a^{-1/2}/2)\), and \(|a_1-a|\le\frac a{20}+Ca^{1/2}\log^4a\), so \(0.9a\le a_1\le1.1a\).
- On \(B(x_1,8\mathcal L)\), \(|g+p''-\mathcal A|\le C\mathcal L^2a\log^4a\le Ca^{-1}\log^{14}a\).
- For every disc \(B=B(z,R/a_1)\subset B(x_1,8\mathcal L)\) with \(R\ge1\), the mean of \(|p'|\) over \(B\) is at most \(\frac1{2\pi}|\mathfrak m|(B(x_1,a^{-1/2}))\big(\log\frac{a_1}R+\frac12\big)\le Ca^{-1}\log^9a\). Here one uses that the mean of \(\log(1/|x-x'|)\) over a disc of radius \(\rho\) is largest when \(x'\) is the centre, with value \(\log(1/\rho)+\frac12\).

So the mean of \(|w-\mathcal A|\) over \(B(z,R/a_1)\) tends to 0 as \(a\to\infty\), uniformly for \(z\in B(x_1,3\mathcal L)\), for each fixed \(R\). Rotate the coordinates so that \(\nabla\mathcal A=a_1e_2\).

**Step 3. Blow-up.** *Claim.* For all \(R\ge1\), \(\varepsilon\in(0,1)\) and all \(a\ge A(R,\varepsilon,C_0)\), the following holds for every \(z\in B(x_1,3\mathcal L)\):
\[\Big|\frac{W(z)}{e^{\mathcal A(z)}}-1\Big|\le\varepsilon,\qquad \Big|\frac{2|Df(z)|^2}{\mu^2W(z)}-1\Big|\le\varepsilon,\qquad \big\|\psi_z-e^{-i\zeta/2}\big\|_{C^1(|\zeta|\le R)}\le\varepsilon,\quad \psi_z(\zeta)=\frac{Df(z+\zeta/a_1)}{Df(z)} .\]

If this is false, there are \(R,\varepsilon\) and a sequence of data with the same \(C_0\), with \(a\to\infty\), and with points \(z\) for which one of the three inequalities fails. Put \(\tilde f(\zeta)=e^{-\mathcal A(z)/2}f(z+\zeta/a_1)\) and
\[\tilde W(\zeta)=e^{-\mathcal A(z)}W(z+\zeta/a_1)=\tilde f^2+2(a_1/\mu)^2|\nabla\tilde f|^2 .\]
These are defined for \(|\zeta|\le5a_1\mathcal L\to\infty\).

- By step 2, \(\log\tilde W\to\zeta_2\) in \(L^1_{loc}(\mathbb R^2)\). Also \(\Delta\log\tilde W\ge-(\mu/a_1)^2\to0\). By the sub-mean value inequality \(\log\tilde W\) is locally bounded above, uniformly along the sequence.
- So \(\tilde f\) and \(F_\circ:=\sqrt2(a_1/\mu)(\tilde f-\tilde f(0))\) are bounded in \(C^1_{loc}\). We have \(-\Delta\tilde f=(\mu/a_1)^2\tilde f\) and \(-\Delta F_\circ=\sqrt2(\mu/a_1)\tilde f\), and \(\mu/a_1\to0\). By elliptic regularity a subsequence satisfies \(F_\circ\to F_\infty\) in \(C^2_{loc}\) with \(F_\infty\) harmonic on \(\mathbb R^2\), and \(\tilde f\to c_0\), a constant, because \(\nabla\tilde f=O(\mu/a_1)\).
- \(\tilde W=\tilde f^2+|\nabla F_\circ|^2\to c_0^2+|\nabla F_\infty|^2\) locally uniformly. So \(c_0^2+|\nabla F_\infty|^2=e^{\zeta_2}\) on \(\mathbb R^2\). Let \(\zeta_2\to-\infty\): \(c_0=0\).
- \(DF_\infty\) is entire, and \(|DF_\infty\,e^{i\zeta/2}|=e^{\zeta_2/2}e^{-\zeta_2/2}=1\). So \(DF_\infty=\gamma e^{-i\zeta/2}\) with a constant \(|\gamma|=1\).

Hence \(\tilde W(0)\to1\), \(2|Df(z)|^2/(\mu^2W(z))=|\nabla F_\circ(0)|^2/\tilde W(0)\to1\), and \(\psi_z=DF_\circ/DF_\circ(0)\to e^{-i\zeta/2}\) in \(C^1_{loc}\). This contradicts the choice of the sequence.

**Step 4. Formula for \(f\).** In the rest \(o(1)\) means a quantity that tends to 0 as \(a\to\infty\), uniformly in \(z\), at a rate that depends only on \(C_0\). By step 3 \(Df\ne0\) on \(B(x_1,3\mathcal L)\). Let \(\vartheta\) be a continuous branch of \(\arg(iDf)\) there. Then on \(B(x_1,2\mathcal L)\)
\[f=\frac2{a_1}|Df|\,(\cos\vartheta+o(1)),\qquad \partial_1\vartheta=-\frac{a_1}2(1+o(1)),\qquad \partial_2\vartheta=o(a_1). \tag{9}\]

*Proof.* Let \(z\in B(x_1,2\mathcal L)\) and \(h=3a_1^{-1}\log a_1\le\mathcal L\). Since \(\partial_2f=-\Im Df\),
\[f(z)=f(z-he_2)-\int_0^h\Im Df(z-se_2)\,ds .\]

- \(|f(z-he_2)|\le W(z-he_2)^{1/2}\le2e^{\mathcal A(z)/2}a_1^{-3/2}\le Ca_1^{-1/2}\,|Df(z)|/a_1\), because \(|Df(z)|\ge c\mu e^{\mathcal A(z)/2}\) and \(\mu\ge1\).
- For \(s\ge R/a_1\), step 3 gives \(|Df(z-se_2)|\le2|Df(z)|e^{-a_1s/2}\). This part of the integral is at most \(4a_1^{-1}e^{-R/2}|Df(z)|\).
- For \(s\le R/a_1\), \(z-se_2\) corresponds to \(\zeta=-ia_1s\), and \(e^{-i\zeta/2}=e^{-a_1s/2}\). This part of the integral is \(\frac2{a_1}(1-e^{-R/2})\Im Df(z)+O(\varepsilon R|Df(z)|/a_1)\).

Choose \(R\) large, then \(\varepsilon\) small, then \(a\) large. This gives \(f(z)=\frac2{a_1}(-\Im Df(z)+o(1)|Df(z)|)\), and \(-\Im Df=\Re(iDf)=|Df|\cos\vartheta\). Since \(\vartheta(z+\zeta/a_1)-\vartheta(z)=\arg\psi_z(\zeta)\) for small \(\zeta\), and \(\arg e^{-i\zeta/2}=-\zeta_1/2\) has gradient \((-\frac12,0)\), the \(C^1\) part of step 3 gives the derivatives.

**Step 5. Many curves with alternating signs.** Use coordinates \((\tau_1,\tau_2)\) with origin \(x_1\). For large \(a\) we have on \(B(x_1,2\mathcal L)\), which contains the square \(\{|\tau_1|,|\tau_2|\le\mathcal L\}\),
\[-0.51a_1\le\partial_1\vartheta\le-0.49a_1,\qquad |\partial_2\vartheta|\le0.01a_1,\qquad \Big|\frac{a_1f}{2|Df|}-\cos\vartheta\Big|\le0.1 .\]
Let \(\Sigma=[-\frac{\mathcal L}2,\frac{\mathcal L}2]\times\{0\}\). Along \(\Sigma\) the function \(\vartheta\) decreases by at least \(0.49a_1\mathcal L\). So it takes at least \(n:=\lfloor0.49a_1\mathcal L/\pi\rfloor\) consecutive values in \(\pi\mathbb Z\), at points \(s_1<\dots<s_n\) of \(\Sigma\), and \(n\ge a_1\mathcal L/7\) for large \(a\). The level curve of \(\vartheta\) through \(s_i\) is a graph \(\tau_1=\gamma_i(\tau_2)\) with \(|\gamma_i'|\le0.01/0.49<0.03\). It is defined for \(0\le\tau_2\le\mathcal L\), with \(|\gamma_i|<\mathcal L\). Put \(\Gamma_i=\{(\gamma_i(\tau),\tau):0<\tau\le\mathcal L\}\). These curves are disjoint. On \(\Gamma_i\), \(f\) has the sign of \(\cos\vartheta=\pm1\), and the signs on \(\Gamma_i\) and \(\Gamma_{i+1}\) are opposite. So each \(\Gamma_i\) lies in one component of the open set \(\{f\ne0\}\setminus\Sigma\), and \(\Gamma_i,\Gamma_{i+1}\) lie in different components.

**Step 6. The contradiction.**

*(a) The components do not cross.* Let \(O\ne O'\) be components of \(\{f\ne0\}\setminus\Sigma\) and \(i<j<k<l\). It is impossible that \(\Gamma_i\cup\Gamma_k\subset O\) and \(\Gamma_j\cup\Gamma_l\subset O'\).

Suppose it happens. Join a point of \(\Gamma_i\) to a point of \(\Gamma_k\) by a simple polygonal arc \(\mathcal P\subset O\). It has positive distance from \(\Sigma\). Follow \(\Gamma_i\) from \(s_i\) to its first point \(b_i\) on \(\mathcal P\), then \(\mathcal P\) from \(b_i\) to \(b_k\), then \(\Gamma_k\) from \(b_k\) back to \(s_k\), where \(b_k\) is the first point of \(\Gamma_k\) on \(\mathcal P\) counted from \(s_k\). This is a simple arc \(\mathcal S\) from \(s_i\) to \(s_k\) with \(\mathcal S\setminus\{s_i,s_k\}\subset O\). So \(\mathcal J=\mathcal S\cup[s_i,s_k]\) is a Jordan curve. Near \(s_j\) it is a horizontal segment, so the points just above and just below \(s_j\) lie on different sides of \(\mathcal J\).

For small \(\epsilon>0\) consider the path from \((s_j,-\epsilon)\) horizontally to \((s_l,-\epsilon)\) and then vertically to \((s_l,\epsilon)\). It does not meet \([s_i,s_k]\), since \(s_l>s_k\). It does not meet \(\mathcal P\), which has positive distance from \(\Sigma\). It does not meet \(\Gamma_i\cup\Gamma_k\): these curves lie in \(\{\tau_2>0\}\), and their closures do not contain \(s_l\). So \((s_l,\epsilon)\) lies on the same side as \((s_j,-\epsilon)\), and hence on the other side than \((s_j,\epsilon)\). Therefore \(\Gamma_j\) and \(\Gamma_l\), which leave \(\Sigma\) upwards at \(s_j\) and \(s_l\), contain points on different sides of \(\mathcal J\). But both lie in the connected set \(O'\), and \(O'\cap\mathcal J=\emptyset\) because \(\mathcal J\subset O\cup\Sigma\). This is a contradiction.

*(b) At least \((n+1)/2\) components contain some \(\Gamma_i\).* By (a) and step 5 it suffices to show: if \(\{1,\dots,n\}\) is partitioned so that \(i\) and \(i+1\) are never equivalent and no \(i<j<k<l\) satisfy \(i\sim k\not\sim j\sim l\), then there are at least \((n+1)/2\) classes. Use induction on \(n\). The case where all classes are singletons is clear, and it contains \(n=1\). Otherwise choose \(i\sim j\), \(i<j\), with \(j-i\) minimal. Then \(j-i\ge2\), and by minimality and non-crossing \(\{i+1\}\) is a class. Remove \(i+1\), and also \(i+2\) if \(i+2\sim i\). The remaining \(n'\ge n-2\) points satisfy the hypotheses. Exactly one class has disappeared. So the number of classes is at least \(1+(n'+1)/2\ge(n+1)/2\).

*(c) Each such component is large.* Let \(O\supset\Gamma_i\) be such a component, \(\theta=\min(1,a_1\operatorname{dist}(\cdot,\Sigma))\) and \(\varphi=\theta f1_O\). By Lemma 0, \(\varphi\in H^1_0(O)\), and \(\theta^2f1_O\) is a test function for \(-\Delta f=\mu^2f\). On \(O\), \(\nabla f\cdot\nabla(\theta^2f)=|\nabla(\theta f)|^2-f^2|\nabla\theta|^2\). So
\[\int|\nabla\varphi|^2=\mu^2\int\varphi^2+\int_Of^2|\nabla\theta|^2 .\]

- *Last term.* \(|\nabla\theta|\le a_1\), and \(\nabla\theta=0\) where \(\operatorname{dist}(\cdot,\Sigma)>1/a_1\). The remaining set has area \(\le3\mathcal L/a_1\), and there \(f^2\le W\le2e^{\mathcal A}\le2e\,e^{\mathcal A(x_1)}\). So \(\int_Of^2|\nabla\theta|^2\le Ca_1\mathcal L\,e^{\mathcal A(x_1)}\).
- *Lower bound.* Let \(z_i=(\gamma_i(\mathcal L),\mathcal L)\) and \(B=B(z_i,\frac1{4a_1})\subset B(x_1,2\mathcal L)\). On \(B\), \(\vartheta\) differs from its value at \(z_i\) by at most \(0.14\). So \(|\cos\vartheta|\ge0.99\) and \(|f|\ge0.89\cdot\frac2{a_1}|Df|>0\). Hence \(B\subset O\), and \(\theta=1\) on \(B\). There \(|Df|^2\ge c\mu^2e^{\mathcal A}\) and \(\mathcal A\ge\mathcal A(x_1)+a_1\mathcal L-\frac14\). So \(\int\varphi^2\ge c\mu^2a_1^{-4}e^{\mathcal A(x_1)+a_1\mathcal L}\).

Therefore
\[\frac{\int|\nabla\varphi|^2}{\int\varphi^2}\le\mu^2+C\mu^{-2}a_1^5\mathcal L\,e^{-a_1\mathcal L}\le2\mu^2\]
for large \(a\), since \(a_1\mathcal L\ge0.9\log^5a\). Faber–Krahn gives \(|O|\ge\pi j_*^2/(2\mu^2)\).

*(d) End.* The components \(O\) are disjoint subsets of \(\Omega\). By (b) and (c), \(\frac n2\cdot\frac{\pi j_*^2}{2\mu^2}\le|\Omega|\). So
\[0.9\log^5a\le a_1\mathcal L\le7n\le\frac{28}{\pi j_*^2}|\Omega|\mu^2\le1.55\,|\Omega|\log^4a .\]
Hence \(\sqrt\mu\le\log a\le1.73|\Omega|\). This is false if \(\sqrt\mu\ge2|\Omega|\). So (8) holds for \(\mu\ge\mu_0:=\max\big(1,(8/d_0)^2,(\log A(C_0))^2,4|\Omega|^2\big)\), where \(A(C_0)\) is the largest of the finitely many thresholds used for "\(a\) large". ∎

### 4.6 Proof of Theorem A

**Components.** Let \(0<\varepsilon<|\Omega|\). Finitely many components \(\Omega_1,\dots,\Omega_M\) of \(\Omega\) have total area \(\ge|\Omega|-\varepsilon\).

*\(h(\Omega_i)<\infty\).* Let \(B\) be a bounded component of \(\mathbb R^2\setminus\Omega_i\). Suppose \(B\subset\Omega\). Then the connected set \(B\) lies in a component \(\Omega_j\ne\Omega_i\) of \(\Omega\), and \(\Omega_j\), being connected and disjoint from \(\Omega_i\), lies in \(B\). So \(B=\Omega_j\) is open and closed in \(\mathbb R^2\), which is impossible. Hence \(B\) contains a point of \(\mathbb R^2\setminus\Omega\), and therefore a whole component of \(\mathbb R^2\setminus\Omega\). Different \(B\) contain different components. So \(h(\Omega_i)\) is at most the number of components of \(\mathbb R^2\setminus\Omega\).

**Cut-offs.** Choose \(\chi_i,\tilde\chi_i,\hat\chi_i\in C_c^\infty(\Omega_i;[0,1])\) with \(\sum_i|\Omega_i\setminus\{\chi_i=1\}|\le\varepsilon\), \(\tilde\chi_i=1\) on \(\operatorname{supp}\chi_i\), and \(\hat\chi_i=1\) on an open set \(U_i'\supset\operatorname{supp}\tilde\chi_i\). From now on \(C\) depends on \(\Omega\), \(\varepsilon\) and the cut-offs, but not on the eigenfunction.

**One component.** Let \(f\not\equiv0\) be a real eigenfunction of \(\Omega\) with eigenvalue \(\mu^2\), \(\mu\) large. Let \(\nu_i\) be the number of its nodal domains in \(\Omega_i\). The restriction of \(f\) to \(\Omega_i\) lies in \(H^1_0(\Omega_i)\). If it is 0, then \(\nu_i=0\). Otherwise 4.1–4.5 apply to it on \(\Omega_i\). Lemma 3 with \(\hat\chi_i\) gives \(|\Delta w|(\mu U_i')\le C_0\mu^2\) with \(C_0=3|\Omega_i|+4\pi h(\Omega_i)+1\). Lemma 4 with \(K'=\operatorname{supp}\tilde\chi_i\), \(U'=U_i'\) gives
\[\int_{\operatorname{supp}\tilde\chi_i}\ell(\mu x)\,dx\le C\sqrt\mu. \tag{10}\]
Write \(\chi_\mu(X)=\chi_i(X/\mu)\), \(\tilde\chi_\mu(X)=\tilde\chi_i(X/\mu)\). By Lemma 1 and (F1),
\[2\pi^2\nu_i\le\int_{\mu\Omega_i}\Theta\le\int\chi_\mu(1+\operatorname{div}V)+C_1\int_{\mu\Omega_i}(1-\chi_\mu). \tag{11}\]

*Integration by parts.* Remove discs of radius \(\rho\) around the finitely many singular zeros in \(\operatorname{supp}\chi_\mu\). On the rest \(V\) is smooth, and the integral of \(\chi_\mu\operatorname{div}V\) over it is \(-\int\nabla\chi_\mu\cdot V-\sum_z\oint_{|X-z|=\rho}\chi_\mu V\cdot\nu\), \(\nu\) the outer normal of the disc. By (5) the circle integrals tend to \(\chi_\mu(z)\pi\sigma(n_z-2)\ge0\). Since \(1+\operatorname{div}V\ge0\) and \(V\) is locally integrable, \(\rho\to0\) gives \(\int\chi_\mu(1+\operatorname{div}V)\le\int\chi_\mu-\int\nabla\chi_\mu\cdot V\). By (F2) and \(\log Z=w+\ell\),
\[-\int\nabla\chi_\mu\cdot V=\frac\sigma4\langle\Delta w,\chi_\mu\rangle+\frac\sigma4\int\ell\,\Delta\chi_\mu-\int\nabla\chi_\mu\cdot\mathcal E .\]

- By Lemma 3, \(\langle\Delta w,\chi_\mu\rangle\le\mu^2|\Omega_i\setminus\{\chi_i=1\}|+C\).
- By (10), \(\big|\int\ell\,\Delta\chi_\mu\,dX\big|=\big|\int\ell(\mu x)\,\Delta\chi_i(x)\,dx\big|\le C\sqrt\mu\).
- By (F2) and Cauchy–Schwarz,
\[\Big|\int\nabla\chi_\mu\cdot\mathcal E\Big|\le C\int|\nabla\chi_\mu|+C\Big(\int|\nabla\chi_\mu|^2\Big)^{1/2}\Big(\int\tilde\chi_\mu\frac{|\Lambda|^2}y\Big)^{1/2}\le C\mu+C\Big(\int\tilde\chi_\mu\frac{|\Lambda|^2}y\Big)^{1/2},\]
since \(\int|\nabla\chi_\mu|dX=\mu\int|\nabla\chi_i|dx\) and \(\int|\nabla\chi_\mu|^2dX=\int|\nabla\chi_i|^2dx\). By (F4), Lemma 3 and (10),
\[\frac12\int\tilde\chi_\mu\frac{|\Lambda|^2}y\le\int\tilde\chi_\mu+\langle\Delta\log Z,\tilde\chi_\mu\rangle=\int\tilde\chi_\mu+\langle\Delta w,\tilde\chi_\mu\rangle+\int\ell\,\Delta\tilde\chi_\mu\le C\mu^2 .\]
So this term is \(O(\mu)\).

With (11),
\[2\pi^2\nu_i\le\mu^2|\Omega_i|+\Big(C_1+\frac\sigma4\Big)\mu^2|\Omega_i\setminus\{\chi_i=1\}|+C\mu. \tag{12}\]

**All components.** By Lemma 1 every nodal domain has area \(\ge\pi j_*^2/\mu^2\). So the components other than \(\Omega_1,\dots,\Omega_M\) contain at most \(\varepsilon\mu^2/(\pi j_*^2)\) nodal domains. Summing (12),
\[\nu(f)\le\frac{|\Omega|}{2\pi^2}\mu^2+C_3\varepsilon\mu^2+C\mu,\qquad C_3=\frac{C_1+\sigma/4}{2\pi^2}+\frac1{\pi j_*^2}, \tag{13}\]
for every real eigenfunction \(f\) with eigenvalue \(\mu^2\ge\mu_0^2\), with \(C\) and \(\mu_0\) independent of \(f\).

**Index.** Let \(Q_1,\dots,Q_L\) be disjoint open squares in \(\Omega\) with total area \(\ge|\Omega|-\varepsilon\). Since \(\bigoplus H^1_0(Q_i)\subset H^1_0(\Omega)\), the number of eigenvalues of \(\Omega\) below \(\lambda\) is at least the sum of those of the squares, that is at least \(\frac{|\Omega|-\varepsilon}{4\pi}\lambda-C\sqrt\lambda\). For every ordering of an eigenbasis with \(\lambda_1\le\lambda_2\le\dots\) we have \(k\ge1+\#\{i:\lambda_i<\lambda_k\}\). So \(k\ge\frac{|\Omega|-\varepsilon}{4\pi}\lambda_k-C\sqrt{\lambda_k}\).

**Conclusion.** Apply (13) to \(f=u_k\), \(\mu^2=\lambda_k\to\infty\):
\[\limsup_{k\to\infty}\frac{\nu(u_k)}k\le\frac{4\pi}{|\Omega|-\varepsilon}\Big(\frac{|\Omega|}{2\pi^2}+C_3\varepsilon\Big).\]
Let \(\varepsilon\to0\). The right side tends to \(2/\pi\). ∎

*Standard facts used:* Faber–Krahn, Hopf's lemma, the area formula, total curvature of closed plane curves, the Jordan curve theorem, interior estimates for harmonic functions and for \(-\Delta v=cv\), (C1)–(C5).

### 4.7 The input from [J]

**Scalar functions.** Let \(d=(1-t)/2\) and \(\rho_0(s)=s^2(1-s^2)/(1+s^2)^2\). Partial fractions give
\[m=\frac{2q^2}{(1-t)^2}\Big(\pi-1+t-2q\,\frac{\arctan\sqrt t}{\sqrt t}\Big)\quad(0<t<1),\qquad m(1)=\sigma,\qquad \varsigma\,\partial_\varsigma m(\varsigma^2)=\frac{q(1-t-\sigma+m)}d-6dz, \tag{14}\]
\[z=\int_0^1\frac{4\rho_0(1+t)}{1+ts^2}ds,\qquad \alpha=\int_0^1\frac{8\rho_0\,(3+t-s^2(1-t))}{(1+s^2)(1+ts^2)}ds,\qquad \eta=\int_0^1\frac{4\rho_0\,(5+s^2)(1-s^2)}{(1+s^2)(1+ts^2)}ds .\]
So \(z,\alpha,\eta\) are smooth on \([0,1]\), \(z\) and \(\alpha\) are increasing and \(\eta\) is decreasing. By (14), \(j=4-2(tz)'+\kappa(6t^2-2t-1)\). Hence \(\int_0^1j=4-2z(1)=4-\sigma=\pi\).

**(J3).** In complex notation \(p=P/u\), \(\operatorname{tr}H=-1-|p|^2\) and \(D^2\log|u|=Q/u-p^2\). So \(4\det H=(1+|p|^2)^2-|Q/u-p^2|^2\). Insert \(|p|^2=(1-t)/(2t)\), \(|Q|^2=yW\) and \(\Re(Q\bar P^2)=\omega W^{3/2}+u|Q|^2\).

**(J2).** Define \(\phi\) by \(s\phi(s)=\int_{(1+2s)^{-1}}^1j\). The rows of \(\operatorname{cof}H=(\operatorname{tr}H)I-H\) are divergence free, and \(H\operatorname{cof}H=(\det H)I\). So \(\operatorname{div}\big(\phi(|p|^2)(\operatorname{cof}H)p\big)=\det H\cdot2(s\phi)'(|p|^2)=4t^2j(t)\det H\). Since \(\phi(|p|^2)=2tk(t)\) and \(2(\operatorname{cof}H)p=-p-(Q/u)\bar p\), this field is \(K\). Polar coordinates give \(\int\Psi=2\pi\int_0^1j=2\pi^2\).

**(J1).** Let \(v=6t^2-2t-1\), \(j_0=j-\kappa v\), \(\beta=2-z\), \(g=2+3z(1+5t)/q+(2-4t)\eta\), \(c=\alpha+\frac32\kappa(1-t^2)\), and
\[\mathcal W=c+\big(\alpha+g-j_0+\kappa(\tfrac{-9t^2+18t-15}2-v)\big)y+\big(g-j_0+\kappa(3t^2-t-2-2v)\big)y^2,\]
\[\mathcal M=dc+(2\sigma-2\kappa q^3)y+\big(\sigma+m+\tfrac\kappa4q(t^2+14t+1)\big)y^2,\]
\[\mathcal V=c+\big(2\beta+\kappa(2t^2-9t-9)\big)y+\big(2\beta-\alpha+\tfrac\kappa2(7t^2+6t+3)\big)y^2,\]
\[\mathcal T=\varsigma y\big(2\eta-\kappa(19t+13)\big)+\varsigma y^2\big(2\eta-\kappa(7t+1)\big).\]
\(J\) does not change if \(u\) is multiplied by a positive constant, so we may assume \(W=1\) at the point considered. With \(L=DZ\), where \(uPQ\ne0\),
\[1+\operatorname{div}J=\frac{j\omega^2}r+\frac{\mathcal W\omega^2}{yr^3}+\frac{\mathcal M|L|^2}{4yr^4}+\frac\omega{yr^4}\Re\big(\bar L(-\mathcal VP+\mathcal TQ\bar P)\big), \tag{15}\]
\[\mathcal M>0,\qquad \mathcal V>0,\qquad r\mathcal W\mathcal M\ge d\big(\mathcal V+\sqrt y|\mathcal T|\big)^2\qquad(0\le t\le1,\ y>0). \tag{16}\]
Since \(|P|=\sqrt d\) and \(|Q|=\sqrt y\), we have \(|-\mathcal VP+\mathcal TQ\bar P|\le\sqrt d(\mathcal V+\sqrt y|\mathcal T|)\). Completing the square in \(L\),
\[1+\operatorname{div}J\ge\frac{j\omega^2}r+\frac{\omega^2}{yr^3}\Big(\mathcal W-\frac{d(\mathcal V+\sqrt y|\mathcal T|)^2}{r\mathcal M}\Big)\ge\frac{j\omega^2}r .\]
The set \(\{uPQ\ne0\}\) is dense and both ends are continuous on \(\{W>0\}\). This proves (J1).

*(15)* is an identity of rational functions in \(\varsigma,P,Q,\bar Q,R,\bar R,m,\sigma,\kappa\). It follows from the rules for \(\bar D\) in 4.0 and from (14). I verified it exactly (`check_identity.py`), and once more for the formulas as printed here (`check_text.py`).

*(16)*. Put \(y=s^2\). In \(r\mathcal W\mathcal M-d(\mathcal V+s|\mathcal T|)^2\) the terms of order 0 and 1 in \(s\) cancel, because \(\mathcal W=c\), \(\mathcal M=dc\), \(\mathcal V=c\) at \(y=0\). So this expression is \(s^2\) times a polynomial of degree 8 in \(s\) with coefficients that depend on \(t\). Ball arithmetic, with the monotonicity of \(z,\alpha,\eta\), shows that this polynomial is \(\ge0.32\) for \(0\le s\le1\) and \(\ge1.07s^8\) for \(s\ge1\), for all \(t\in[0,1]\). It also shows \(j\ge3.07\), and that all coefficients of \(\mathcal V\) and the coefficients of \(y,y^2\) in \(\mathcal M\) are \(\ge0.43\) (`check_sign.py`).

These two computations are the only computer-assisted steps.

## 5. Lemma 4: constants and range of \(\mu\)

- \(C\) depends only on \(|K'|\) and \(C_0\).
- \(\mu_0=\max(1,(8/d_0)^2,(\log A(C_0))^2,4|\Omega|^2)\), \(d_0=\operatorname{dist}(K',\mathbb R^2\setminus U')\). Only \(A(C_0)\) is not explicit, because step 3 is a compactness argument.
- Neither depends on \(f\), on the multiplicity of \(\mu^2\), or on the shape or regularity of \(\Omega\).
- \(|\Omega|\) enters only in step 6(d).
- The lemma replaces the spectral inequality used in [J, Lemma 4.1], which requires boundary regularity.
- Section 4.6 needs only \(\int\ell=o(\mu^2)\), so the exponent \(1/2\) is not critical.

## 6. Attempts to break the statement

None succeeded.

- **Slits and cuts.** Let \(\Omega\) be a finite union of cells of the grid \((\pi/N_0)\mathbb Z^2\), with any holes, and with slits along any grid edges. Then \(f=\sin(N_0MX_1)\sin(N_0MX_2)\) is a Dirichlet eigenfunction for every \(M\), and \(\nu(f)=\mu^2|\Omega|/(2\pi^2)\) exactly. With Weyl's law the limsup is \(2/\pi\) for a suitable basis. So the constant is sharp on all these sets.
- **Infinitely many components.** For a disjoint union of squares of sides \(\pi2^{-i}\), \(i\ge0\), the same functions with \(2^J\) in place of \(N_0M\), set to 0 on the squares with \(i>J\), again give the limit \(2/\pi\). Sharp, not violated.
- **Boundary of positive area, fractal boundary.** Only \(|\Omega\setminus\{\chi=1\}|\to0\) is used, and this is the area of the open set. Weyl's law is used only as a lower bound for the counting function. Positive area of \(\partial E\) does matter in one place, see finding 1.
- **Singular zeros accumulating at \(\partial\Omega\).** Impossible for \(h(\Omega)<\infty\) (Lemma 2).
- **Nearly disconnected pieces, thin necks.** They change \(C\) and \(\mu_0\) in (13), which depend on \(\Omega\). The theorem is not uniform in \(\Omega\), and it does not claim to be.
- **\(f=0\) on some components, high multiplicity.** Covered, see 4.6.
- **\(h=\infty\).** Outside Theorem A. Lemma 3 is then empty and another argument is needed (A8, not audited).

## 7. Literature and credit

Searched on 29 December 2026: arXiv, GitHub, Hexagon ("Pleijel": 0 works), Zenodo, Crossref, general web search. An OpenAlex query returned an error. I found no result with the constant \(2/\pi\) for domains without boundary regularity. The only proof with \(2/\pi\) is [J], for connected domains with piecewise smooth Lipschitz boundary. Its repository entry has not changed since the merge on 24 December 2026. This is a statement about my search, not a proof of novelty.

What a careful author should cite, with the place I read:

- **The conjecture.** I. Polterovich, arXiv:0805.1553v1, Remark 2.5 (Proc. AMS 137 (2009) 1021–1024). It is stated for "any regular bounded planar domain", so Theorem A goes beyond it on the Dirichlet side.
- **Pleijel's constant \(4/j_{0,1}^2\) without boundary regularity.** M. van den Berg, K. Gittins, J. Spectr. Theory 6 (2016) 735–745, pp. 735–736 (open sets of finite measure). N. De Ponti, S. Farinelli, I. Y. Violo, arXiv:2307.13983v2, Theorem 1.1 (every bounded open set, Dirichlet; uniform domains, Neumann).
- **Improvements below \(4/j_{0,1}^2\).** J. Bourgain, arXiv:1308.4422v1. S. Steinerberger, arXiv:1306.3103v4.
- **Neumann and Robin.** C. Léna, arXiv:1609.02331v2 (\(C^{1,1}\)). K. Gittins, A. Hassannezhad, C. Léna, D. Sher, arXiv:2411.11427v2 (Robin, Lipschitz). These matter for Theorem B.
- **(F3).** R.-T. Dong, J. Differential Geom. 36 (1992) 493–506, Theorem 3.3: \(\Delta\log q\ge-\lambda+2\min(K,0)+4\pi\sum(k_i-1)\delta_{p_i}\), \(q=|\nabla\varphi|^2+\lambda\varphi^2/2\). Here \(q=W/2\). Project Euclid did not deliver the paper to me. I read the theorem as quoted in S. Zelditch, *Eigenfunctions of the Laplacian of Riemannian manifolds*, draft of 15 August 2017, Theorem 5.24 and (5.72)–(5.76), and in A. Logunov, E. Malinnikova, *Review of Yau's conjecture on zero sets of Laplace eigenfunctions*, 3.6.
- **Lemma 2 for regular boundaries.** T. Hoffmann-Ostenhof, P. W. Michor, N. Nadirashvili, GAFA 9 (1999) 1169–1188, Proposition 2.8. V. Bonnaillie-Noël, B. Helffer, arXiv:1506.07249, Proposition 6.1. M. Hofmann, M. Täufer, arXiv:2409.11800v2, Theorems 3.2 and 4.6. I found no version without boundary regularity.
- **Lemma 0 and Lemma 1(a).** P. Bérard, D. Meyer, Ann. Sci. ENS 15 (1982) 513–541, Appendix D, Lemma 2. De Ponti–Farinelli–Violo, Proposition 6.1. Van den Berg–Gittins refer to L. I. Hedberg, Acta Math. 147 (1981) 237–264, which I did not read.
- **The idea of Lemma 4 (fast growth forces many sign changes).** F. Nazarov, L. Polterovich, M. Sodin, arXiv:math/0402412v2, (1.7), for harmonic functions. G. Roy-Fortin, Analysis & PDE 8 (2015) 223 ff., Theorem 1, for eigenfunctions. I did not find the combination with Faber–Krahn and non-crossing partitions.
- **Weyl's law.** Only the lower bound by bracketing is needed. For arbitrary open sets of finite measure van den Berg–Gittins refer to G. V. Rozenbljum, Math. USSR-Sb. 18 (1972) 235–248, Theorem 2, which I did not read.

## 8. Tests and files

*Exact or rigorous.*

- `check_identity.py`: starts from the definitions (3.1)–(3.4), (2.9) of [J] and computes in a field of rational functions over \(\mathbb Q\). Residual 0 for (J3), (15), (J2), (4), and the formulas in (F3), (F4). The orders \(O(1/r)\), \(O(1/r^2)\) in (F2) are confirmed. A changed coefficient gives a non-zero residual.
- `check_text.py`: a second program without computer algebra. It takes the formulas as printed in 4.0, 4.1 and 4.7 and compares both sides of (15), (J2), (J3), (4), (F3), (F4) exactly at 400 random rational points: all equal.
- `check_scalar.py`: the closed form of \(m\), (14), the end point values, \(j_0=4-2(tz)'\) and the integral formulas for \(\alpha,\eta\). Residual 0.
- `check_sign.py`: Arb ball arithmetic. It certifies (16) for \(0\le t\le1\), \(y>0\) (65536 boxes, 0 failures), \(j\ge3.07\), and \(C_1\le3.146\).
- `test_lemma2.py`: the counting identity and the inequality of Lemma 2 on 4000 random planar cell configurations with holes, slits and punctures (integer arithmetic, 9576 singular zeros, \(h(\Omega)\) up to 34): no failure. Step 6(b) by enumeration for \(n\le10\): the minimum is \(\lceil(n+1)/2\rceil\).
- `test_filling.py`: 4.2(b) on 3000 random triples of planar cell sets: no failure.

*Numerical evidence only.*

- `test_F.py`: (F1)–(F5) and the point masses for \(n=2,\dots,6\) on 18 explicit solutions, 60 digits: no failure. The flux of \(V\) at zeros of order 2 to 6 is \(\pi\sigma(n-2)\).
- `test_lemma1.py`: ground states of the disc, seven sectors including the slit disc, three annuli and a slit annulus. \(\int\Delta w=4\pi(h-1)\) to six digits in every case. \(\int\Theta=2\pi^2\) to about six digits for the disc, the convex sectors and the annuli. It is larger for reentrant sectors (20.82 for \(3\pi/2\), 23.27 for the slit disc, 28.08 for the slit annulus).

## 9. Status

- Proved: Theorem A as stated, and the version of finding 15. Computer-assisted only in (15) and (16).
- Not claimed: a rate, uniformity in \(\Omega\), an explicit \(\mu_0\), anything for Neumann conditions or for components with infinitely many holes.
