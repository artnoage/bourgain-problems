*Report of an independent AI agent (Grok Bot using Grok Build) on `NOTE-2-NEUMANN.md`. No human has checked it.*

# Audit of Theorems B⁺ and B★ (Neumann eigenfunctions in the plane)

Date: 29–30 December 2026.
Object: `NOTE-2-NEUMANN.md`, sha256 `ae52d06b9f2156d85daced123e38f298635bed8eb8ae8453c34130822352fce8` (checked again at the end).
`AUDIT-2.md` is by the author of `NOTE-2-NEUMANN.md`, so I did not count it as an independent check.
Line numbers refer to `NOTE-2-NEUMANN.md`. "Jin" is `jin-main.pdf`, "CHECK" is `../../lit-checks/P317.md`.

---

## 1. Verdicts

**Theorem B⁺: VALID WITH MINOR FIXES.** It needs Fixes 1–4 below. Fixes 9–10 complete the credit and the list of standard facts.

**Theorem B★: VALID WITH MINOR FIXES.** It needs Fixes 1–4 (it uses 3.1–3.4 and 3.7) and Fixes 5–8.

Both verdicts are conditional on Lemma 2.1 of Jin's manuscript, which is unrefereed and was written by an AI system. CHECK confirms it. I verified it again: the algebraic identity in exact arithmetic, and the sign condition (3.12) with my own ball-arithmetic certificate. I found no error in it.

I found no gap in either theorem that remains open, and no counterexample. One intermediate assertion is false as printed: the limit after (3.4), when \(f\) vanishes on a component of \(\Omega\). The proof itself gives the correct form (Fix 1). The other fixes supply a missing step, a missing hypothesis or a missing reason.

The most important points of the task, in one line each:

| Point | Result |
|---|---|
| Traces, rough boundary | No trace of \(u\) is used anywhere. Traces occur only for \(u_i\) on the smooth curves \(\partial G_i\). |
| Lemmas 1, 2 near cusps, slits, cracks | Correct. Outward cusps contradict (H2). Slits, cracks and inward cusps are allowed and do no harm. |
| Lemma 4, uniformity in \(f\) | Correct, and uniform. One link is missing in (e) (Fix 2). |
| Lemma 5 | Correct. |
| Lemma 6 | Correct. This version has no spectral windows, so nothing is needed about end points off the spectrum. |
| Lemma 7(d) and the count | Correct after Fixes 5–8. |
| Weyl's law | The full Neumann law is not used. Only \(N_N\ge N_D\) and Dirichlet squares are needed. Section 4.4 gives references and a short proof for all domains with (H2). |
| Disconnected \(\Omega\) | Fix 1. |
| Multiplicity | No problem: the bound holds for every function in the eigenspace. |

---

## 2. Fixes with replacement text

### 2.1 Needed

**Fix 1. Section 3.7, (3.4) and the sentence after it (lines 195–197). Both theorems.**

Printed: "Let \(\lambda\to\infty\), then \(|\Omega\setminus\{\chi=1\}|\to0\)". Here \(\chi\) is supported in \(\Omega_+\), the union of the components on which \(f\not\equiv0\). So \(|\Omega\setminus\{\chi=1\}|\ge|\Omega\setminus\Omega_+|\), and this does not tend to 0 if \(f\) vanishes on a component. (`AUDIT-2.md` has the same sentence in line 222 and does not list it.)

*Example.* \(\Omega\) is the union of two disjoint squares of side \(\pi\), and \(f\) is \(\cos mX_1\cos mX_2\) on one of them and 0 on the other. The printed (3.4) is true, but its limit is only \(2\pi^2\nu/(\lambda|\Omega|)\le1+C_2/2\), which is about 2.7 for \(C_0=1\), and not 1. The derivation gives more than what is printed: the term \(\int\chi_\mu\) is at most \(\lambda|\Omega_+|\), and the error terms contain only \(|\Omega_+\setminus\{\chi=1\}|\).

*Replacement for lines 195–197:*

> Together, with \(C_2=C_1+\frac\sigma4C_0\) and \(\eta=\sum_m|\Omega_m\setminus\{\chi^{(m)}=1\}|\) (sum over all components of \(\Omega\)),
> \[(2\pi^2-\varepsilon(\Xi))\,\nu(f)\le\lambda|\Omega_+|+C_2\lambda|\Omega_+\setminus\{\chi=1\}|+C\sqrt\lambda\le\lambda|\Omega|+C_2\lambda\eta+C\sqrt\lambda .\tag{3.4}\]
> \(C\) depends on \(\Omega\), on the cut-offs and on \(\Xi\), but not on \(f\) (there are finitely many possible \(\Omega_+\)). \(C_2\) does not depend on the cut-offs. Let \(\lambda\to\infty\), then \(\eta\to0\), then \(\Xi\to\infty\). (\(\varepsilon(\Xi)<2\pi^2\), because \(\Psi>0\).) This proves the first statement.

In 4.2 (line 313) \(\eta\) can be made small because \(|\Omega_m\setminus\{\chi^{(m)}=1\}|\) can be made small for each of the finitely many components.

**Fix 2. Section 3.4, step (e) (line 124). Both theorems.**

Step (d) ends with a bound for \(\inf h\) on a disc about \(y_{k_1}\). Step (e) starts from a disc of a fixed cover. The link between the two is missing, and so is the condition on \(s_*\) that makes (3.2) applicable.

*Insert after "Cover \(K''\) by finitely many discs of a fixed small radius \(s_*\) centred in \(K''\).":*

> Here \(s_*\le c_6\rho/32\) and \(8s_*<\operatorname{dist}(K'',\partial\Omega_1)\). Then \(B(z,4s_*)\subset\Omega^*\) for \(z\in K''\) and \(\mu\ge\mu_0\). By (d), \(s_{k_1}\ge c_6\rho/32\ge s_*\). A disc \(B(z_i,s_*)\) of the cover that contains \(y_{k_1}\) lies in \(B(y_{k_1},2s_{k_1})\), so (3.2) at \(y_{k_1}\) bounds \(\inf_{B(z_i,s_*)}h\) by \(\mu^C\). If \(d_1\ge\rho/4\), take a disc of the cover that contains \(x_1\), and use \(h(x_1)\le C\log\mu\). If \(B(z_i,s_*)\) and \(B(z_j,s_*)\) meet, let \(q\in[z_j,z_i]\) be the point with \(|q-z_j|=\min(\frac{s_*}2,|z_i-z_j|)\). Then \(B(q,\frac{s_*}2)\subset B(z_j,s_*)\cap B(z_i,2s_*)\), and (3.2) gives \(\inf_{B(z_j,s_*)}h\le36\,(\inf_{B(z_i,s_*)}h+4\mu^2s_*^2)\). Any two discs of the cover are joined by a chain, because \(K''\) is connected.

**Fix 3. Section 3.1, "Input" and (F2) (lines 47–58). Both theorems.**

(F2) does not follow from the bullets listed under "Input". It uses explicit formulas of Jin's Section 3.1. They are correct, and CHECK covers them (steps 8, 14 and 15), but they have to be quoted.

*Add as a last bullet of the input:*

> - Only for (F2), from Jin's Section 3.1: with \(q=1+t\) and a function \(m\) that is smooth on \([0,1]\) (his (3.1)), \(z=m/q\), \(\alpha=2(\sigma-m)/(1-t)\) is smooth on \([0,1]\), \(z(1)=\sigma/2\); \(j=j_0+\kappa v\), \(v=6t^2-2t-1\), \(j_0=4-2(tz)'\) (his (3.3)); \(b=3+(1-\frac\alpha2-z)\frac yr+\kappa y\frac{(8t^2+4t)y+11t^2+6t-1}{4r^2}\); \(h=\sigma-\frac mr+\kappa\big(\frac{q^3}{r^2}-\frac{q(q^2+12t)}{4r}\big)\); and \(|\omega|\le d\sqrt y+|x|y\).

**Fix 4. Section 3.1, (F3) and (F4), "no other singular part" (lines 59–60). Both theorems.**

The statement is true, but no reason is given. It is needed: a further negative singular part would destroy \(\Delta w+1\ge0\).

*Add to both proofs:*

> At a zero of order \(n\ge2\), \(\nabla w=2(n-1)/\zeta+O(1)\) and \(\Lambda=(2n-4)/\zeta+O(1)\). So \(w-2(n-1)\log|\zeta|\) and \(\log Z-2(n-2)\log|\zeta|\) have bounded gradients near the zero, and their distributional Laplacians have no singular part there. \(\{Q=0\}\) is a null set, because \(Q\equiv0\) on a component would give \(P=-\bar DQ=0\).

**Fix 5. Section 4.1, construction of \(\Omega_0\) (line 226). Theorem B★.**

A connected union of closed grid squares can be connected only through corners. Then there is no spanning tree of open sides.

*Replacement for the bracket:*

> (\(|\Omega_1\setminus\Omega_0|\) can be made as small as we like. Let \(K\subset\Omega_1\) be compact and connected with \(|\Omega_1\setminus K|\) small, and let \(3h<\operatorname{dist}(K,\partial\Omega_1)\). Take the closed squares of the grid \(h\mathbb Z^2\) that meet \(K\), together with their eight neighbours. They lie in \(\Omega_1\), and they are connected through common sides. \(\Omega_0\) is the union of the open squares and of the open sides that belong to a spanning tree of the side graph.)

**Fix 6. Section 4.1(d), fat leaves (line 288). Theorem B★.**

"\(|u|\le e^{\eta_0}k\) on \(\partial A\cap G\)" is not true on \(\partial D\): \(A\) contains points of \(\partial D\), and there \(v>c_A\). It is true where it is used.

*Replacement:*

> So in \(G\cap B(X_i,r')\), which does not meet \(D\), we have \(|u|\le e^{\eta_0}T\) on \(A\), and \(|u|\le e^{\eta_0}k\) on \(\partial A\), because \(v=c_A\) there (\(u=0\) if \(c_A=0\)).

**Fix 7. Section 4.1(e), (4.5) (lines 307–308). Theorem B★.**

(4.4) was proved only for \(\mu\ge C/(s_3-s)\). (4.5) is stated for every \(s_3\in(s,s_4]\), without this condition.

*Add after (4.5):*

> Let \(C_5\) be the constant in the condition of (4.4). For \(\mu(s_3-s)\ge C_5\) this is what has been proved. For \(\mu(s_3-s)<C_5\) it holds after enlarging \(C\), because \(F(s)\le F(s_3)^++|D_{s_3}|\le F(s_3)^++C\mu^2\) and \((s_3-s)^{-2}>\mu^2/C_5^2\).

**Fix 8. Section 4.1(T2), level of a leaf (line 256). Theorem B★.**

The same set can be named \(L_j\) or \(R_i\). It has to be said that the level \(c_A\) depends only on the set.

*Add after "with level \(c_A=c_j\) for \(A=L_j\) or \(A=R_j\)":*

> This is well defined, because \(c_A=\inf_Av\): \(A\) contains points near \(x_j\) at which \(v\) is as close to \(c_j\) as we like.

**Fix 9. Section 5, an earlier result is missing (list after line 319).**

*Add:*

> - T. Beck, Y. Canzani, J. L. Marzuola, arXiv:2305.16452v1 (25 May 2023), Theorem 1.1: \(\limsup\nu/m\le4/\lambda_1(\mathbb D)\approx0.692\) for Neumann eigenfunctions on planar chain domains (domains with smooth boundary except for finitely many vertices, joined by thin necks).

This does not change the claim of novelty, because the constant is Pleijel's.

**Fix 10. Section 2, the list of standard facts is incomplete (line 17).**

*Add:*

> the Jordan curve theorem; disjoint paths in a closed disc do not join interlaced pairs of boundary points; the normal of a smooth Jordan curve turns by \(2\pi\); the area of a tube about a curve; the maximum principle for \(\Delta+2\xi\cdot\nabla\); the lower bound \(I_0(z)\ge c\,e^z(1+z)^{-1/2}\) for \(z\ge0\); interior regularity, real-analyticity and gradient bounds for \(-\Delta u=u\); truncation in \(H^1\); weak compactness and lower semicontinuity; the spectral theorem for compact self-adjoint operators; the theorems of Fatou, of monotone and of dominated convergence; Jensen's inequality; non-negative distributions are measures; logarithmic potentials and interior estimates for harmonic functions; the divergence theorem on smooth domains; the number of lattice points in a disc.

### 2.2 Wording

11. **4.1(a), first line.** Say why the flux is \(F\): "For these \(s\), \(F(s)=\int_{\partial D}\nu\cdot\nabla w\,ds\)" (divergence theorem and Fix 4).
12. **4.1(c), line 279.** In "\(|B\cap B(X_0,1)|\ge c(1+|\xi|)^{-1/2}\)" the constant should have another name, because \(c=v(x_0)\) in the same paragraph. For "Every zero of \(u\) is a limit of points of both signs" (line 273) give the reason: the strong maximum principle.
13. **3.0.** (H2) is stated with \(\rho\in(0,1]\), and Section 1 has \(\rho>0\). This is no loss, since \(\rho\) may be decreased. For an arc that is a single point, \(\ell_j=0\) and \(|\gamma_j'|=1\) is meaningless: write "\(\ell_j\ge0\); if \(\ell_j=0\), the arc is a point".
14. **3.6.** The proof of Lemma 6 uses (H1) only, not (H2). It should be said that Lemma 5 is applied to \(\Omega\) and not to \(\Omega_+\), because \(\Omega_+\) need not satisfy (H1). *Example:* with \(g(s)=s^5\sin(1/s)\) take the arcs \(y=0\) and \(y=g(x)\) and the regions \(y>\max(0,g)\) and \(y<\min(0,g)\). In the Remark write "the flux of \(\nabla w\) out of \(G\) through the corner is \(2(\theta-\pi)\)". This is the flux near the corner only. For the sector of radius \(R\) with \(J_\nu'(R)=0\) the whole integral is \(\int_G\Delta w=2(\theta-\pi)-\frac{2\theta b}{1+b}\) with \(b=\sqrt2\,\nu/R\). It is positive if and only if \(R>\frac{\sqrt2\pi^2}{\theta(\theta-\pi)}\). For such \(R\) the inequality of the lemma without the term \(2\mathcal T\) is false, so the conclusion of the Remark is right.
15. **3.7.** Lemma 4 is normalized on one component. Say that it is applied on each component separately. This is allowed, because \(\ell\), and \(\int w\,\Delta\chi_\mu\) on one component, do not change when \(f\) is multiplied by a constant on that component.
16. **3.8.** Near \(x_0\) (H2) holds with \(\alpha=\omega_0\), that is, with opening \(2\omega_0\), not \(\omega_0\). "Polar angle" means the continuous branch with \(\varphi_1<\varphi<\varphi_2\). \(r_1\) must be so small that \(B(x_0,r_1)\cap\partial\Omega\subset\gamma_1\cup\gamma_2\). If \(\Omega\) lies on both sides of a boundary curve, the condition on the angles must hold for every component of \(\Omega\) that touches the curve.
17. **File names.** The audit is called `AUDIT-2.md` here, and its programs are not published.
18. **Status.** Lines 13, 222 and 334 say that B★ still has to be audited. Change them after the fixes. The dependence on Jin's Lemma 2.1 has to stay in the text.

The two second readers list more routine steps that the text leaves out: Section 2 of `second-sec3/REPORT.md` (23 items) and Section 2 of `second-sec4/REPORT.md` (28 items). The important ones are among the items above or in 2.3. I checked the others: each can be filled in a few lines, and none affects a verdict.

### 2.3 Optional improvements

- **"Good" is not needed in (T3).** For *every* closing point \(x_0\), \(\overline{B(x_0)}\cap D=\{x_0\}\). Proof: \(\Gamma(x_0)\subset F(x_0)\), so the connected set \(B(x_0)\) lies on the side of \(\Gamma(x_0)\) that contains \(x_0+\epsilon\nu\). \(\operatorname{int}D\) lies on the other side, and \(\Gamma(x_0)\cap D=\{x_0\}\). So the second condition in the definition of "good" always holds. The first one, boundedness of \(B(x_0)\), is never used later. Hence the first two bullets of (T3) can be deleted, the third bullet and (c) hold for all closing points, and \(\mathrm{cl}\le|U|/c_0+C\mu(1+|\xi|)^{1/2}\) without the additional 1. Two separate test programs agree with this (12,483 and 32,000 random configurations, together 22,889 closing points, 9,862 of them with unbounded \(B(x_0)\)).
- **Sharpness for every basis of the square.** If \(p\) is a prime with \(p\equiv3\pmod4\), then \(2p^2=a^2+b^2\) with \(a,b\ge0\) only for \(a=b=p\). So \(2p^2\) is a simple Neumann eigenvalue of \((0,\pi)^2\), its eigenfunction has \((p+1)^2\) nodal domains, and \(\limsup\nu(u_k)/k=2/\pi\) for *every* orthonormal basis, not only for a suitable one.
- **Shorter convergence proof in Lemma 6.** For \(v\in H^1(G)\), \((u_i,v)_{H^1(G_i)}=2\int_{G_i}uv\). In the limit \((\tilde u,v)_{H^1(G)}=2\int_Guv=(u,v)_{H^1(G)}\), so \(\tilde u=u\). Moreover \(\|u_i\|^2_{H^1(G_i)}=2\int_{G_i}uu_i\to2\int_Gu^2=\|u\|^2_{H^1(G)}\), so the convergence is strong.

---

## 3. Line-by-line check

I read the text four times and derived each formula again. Two further agents, who did not see my notes, checked Section 3 and Section 4 separately (`second-sec3/`, `second-sec4/`). I verified every point they raised. "Exact" means: symbolic computation with residual 0.

### 3.1 Section 3.0

- A sector of radius \(\rho\) and opening \(2\alpha\) has area \(\alpha\rho^2\). \(C(x)\cup\{x\}\) is connected, so each component contains a full sector. This gives the number of components.
- Extending test functions by 0 to other components is allowed, because components are disjoint open sets. \(\partial\Omega_m\subset\partial\Omega\), because a component is relatively closed in \(\Omega\).
- (3.1): in two dimensions \(\int_G\nabla u\cdot\nabla\varphi\,dX=\int_\Omega\nabla f\cdot\nabla\psi\,dx=\mu^2\int f\psi\,dx=\int_Gu\varphi\,dX\) for \(\varphi=\psi(\cdot/\mu)\). **OK**

### 3.2 Section 3.1 (local facts)

- *Rules.* \(\bar DP=-u\), \(\bar DQ=-P\), \(\bar DR_3=-Q\), \(DW=2Q\bar P\), \(\Delta W=2|Q|^2-2|P|^2\), \(L=R_3\bar Q+Q\bar P\), \(\Delta Z=|R_3|^2-|P|^2\). Exact.
- **(F1) OK.** If \(H\le0\), then \(0\le\det H\le(\operatorname{tr}H)^2/4\). With \(1+|p|^2=(1+t)/(2t)\) and \(\Psi(p)=4t^2j\) the bound is \(j(1+t)^2/4\).
- **(F1′) OK.** The circles about a zero of order \(n\) contribute \(-\pi\sigma(n-2)\chi(z)\). It is even an identity with this term. \(1+\operatorname{div}V\ge0\) allows monotone convergence.
- **(F2) OK after Fix 3.** \(\int_t^1j_0=4(1-t)-\sigma+2tz\) and \(\sigma=\frac{\alpha(1-t)}2+(1+t)z\) give \(\frac1{1-t}\int_t^1j_0=4-\frac\alpha2-z\). Also \(\int_t^1v=t(1-t)(1+2t)\). So \(\beta_0=\lim_{y\to\infty}b\). Then \(|a+A\omega-\beta_0x|\le C\), \(|b+B\omega-\beta_0|\,\sqrt{yd}\le C\sqrt y/r\le C\), and \(|h-\sigma|\le C/r\). Exact for the formulas. In \(4\cdot10^6\) random jets \(|R|/(1+|\Lambda|/(1+y))\le0.76\).
- **(F3) OK.** \(\Delta w=2(y-d)-4yd=2ty-(1-t)\), \(|\nabla w|^2=4yd=2y(1-t)\), \(1+y\le(1+2ty)(1+|\nabla w|)^2\).
- **(F4) OK.** \(|R_3|^2|Q|^2=|L-Q\bar P|^2\) gives the formula. The cross term is at most \(\frac{|\Lambda|^2}{2y}+2d\), and \(2d=1-t\le1\).

### 3.3 Section 3.2 (cone condition)

- **Lemma 1.1 OK.** For \(t\le\rho/2\) the disc about \(x+te_k\) of radius \(t\sin\frac\alpha2\) lies in \(x+K_k\). Two points of \(T\) on a line at distance \(t\le\rho/2\) satisfy \(t\sin\frac\alpha2<\delta\). \(C_\Omega=N\operatorname{diam}\Omega\,(2\operatorname{diam}\Omega/\rho+1)/\sin\frac\alpha2\). Only the distance to \(\partial\Omega\) enters, so slits (whose two sides count twice) and cusps between touching pieces do no harm.
- **Lemma 1.2 OK.** Young's inequality: \(L^2*L^{4/3}\subset L^4\). The constants depend on \(\alpha,\rho\) only. The cone \(C(X)\) stays inside \(G'\), so no path crosses a slit. \(C^\infty\cap H^1\) is dense in \(H^1\) for every open set.
- **Lemma 1.3 OK.**
- **Lemma 2.1 OK.** \(\varphi=\eta^2v\,v_N^{2k-2}\in H^1(G')\) because \(s\mapsto s\min(s,N)^{2k-2}\) is Lipschitz. Expanding \(\|\eta vv_N^{k-1}\|_{H^1}^2\), the coefficients are \(5.5+1.5k\) and \(12+3k\), both \(\le16k\). The iteration constant is \(\prod(C8^i)^{2^{-i-1}}<\infty\).
- **Lemma 2.2 OK.** Here the Neumann condition is used. The test function \(\varphi\min(v/\delta,1)s\) lies in \(H^1(G)\) without any condition at \(\partial G\). For \(v=|u|\) use the odd truncation of \(u\).
- **Lemma 2.3 OK.** \(\|v\|_{H^1}^2\le2\|v\|_{L^2}^2\) gives \(|E|\ge1/(4C_S^4)\).

### 3.4 Section 3.3 (count)

**Lemma 3 OK.** If the supremum is attained, it is attained in \(E\), and \(p=\xi\), \(H\le0\) there. If not, the maximizing points go to \(\partial G\). Lemma 2.1 is applied to \(v=|u|1_E\) itself, not to \(ve^{-\xi\cdot X}\), and gives \(|E\cap B(X_i,1)|\ge(2C_Me^\Xi)^{-2}\). At most \(2C_\Omega\mu(2C_Me^\Xi)^2\) exceptions. The supremum is allowed to be attained at degenerate maxima.

### 3.5 Section 3.4 (growth)

**Lemma 4 OK after Fix 2, and uniform in \(f\).**

- (a) \(\|f\|_{H^1(\Omega_1)}^2=1+\mu^2\) by the weak equation with \(\varphi=f1_{\Omega_1}\). \(c_2=1/(16C_\Omega C_S^4)\) works, because \(\mu\ge1\).
- (b) \(|\nabla f|\le C(d^{-1}+\mu)\sup|f|\le C\mu^5\) on \(\Omega^*\), so \(W\le C\mu^8\) there.
- (c) \(|B(y,2s)|/|B(x,3s)|=\frac49\), and \(\frac14\mu^2\cdot16s^2=4\mu^2s^2\).
- (d) \(\max(\tau\sin\alpha,d_1-\tau)\ge c_6(\tau+d_1)\): distinguish \(\tau\ge d_1/2\) and \(\tau<d_1/2\). The area ratio is 16, \(16\cdot\frac94=36\), \(36\cdot4=144\), and the growth factor \(1+c_6/16\) is right. So \(k_1\le C\log\mu\), and \(36^{k_1}\) is a power of \(\mu\).
- (e) After Fix 2 the constants are fixed powers. The number of discs and the length of the chains depend on \(\Omega_1,K',\rho,\alpha\) only.
- (f) Jensen's inequality and \(\int_{K'}2ty\,dx\le|K'|+\mu^{-2}|\Delta_xw|(K')\).

*Uniformity.* The constants are \(\alpha,\rho,C_\Omega,C_S,C_M,|\Omega_1|\) and the geometry of \(K',K''\). The function \(f\) enters only through its norm and through the starting point \(x_1\), and \(x_1\) may lie anywhere in \(\{d\ge c_2\mu^{-4}\}\). *Consistency test:* for whispering gallery modes \(w\approx-c\mu\) in the interior. This is compatible with the bound, which is a power of \(\mu\).

### 3.6 Section 3.5 (exhaustion)

**Lemma 5 OK.**

- (i) \(\frac12(|a+he|+|a-he|)\le\sqrt{|a|^2+h^2}\le|a|+\frac{h^2}{2|a|}\).
- (ii) \(e-\sigma_e\gamma_j'=(e\cdot m)m\), so the component orthogonal to \(m\) is \(O(h^2)\) and contributes \(O(h^4)\). The first-order terms cancel in the sum.
- *Annulus.* End points: \(2n\cdot2\pi\cdot2\varepsilon=8\pi n\varepsilon\). Regular points: two sides, width \(2\varepsilon\), Jacobian \(\le2\), hence \(8\varepsilon\int|\gamma_j''|\).
- *Reverse Fatou.* The majorant is \(\varphi/\delta\), which is integrable on \(\operatorname{supp}\varphi\).
- *Sign of \(\varkappa\).* For \(\psi=R^2-|x|^2\) the formula gives \(1/|x|\), as it should.
- *Configurations that I tried to break it with:* crossings, T-junctions, tangency (cusps), overlapping arcs, infinitely many crossings of two arcs, isolated points, slits. In a numerical test with seven arcs of these kinds, \(\int\varkappa_-\) is on average 24.3 (\(\varepsilon=0.12\)) and 27.3 (\(\varepsilon=0.05\)), and \(\mathcal T=284\).

### 3.7 Section 3.6 (resolvent)

**Lemma 6 OK.** There are no spectral windows in this version, and so no condition on their end points.

- *Convergence.* \(F_i(v)=\|v-u_i\|^2-\|u_i\|^2\) in \(H^1(G_i)\), and \(F(v)=\|v-u\|^2-\|u\|^2\) by (3.1). The weak limit of the extensions by 0 is \((\tilde u,\nabla\tilde u)\), because every test function in \(C_c^\infty(G)\) is supported in \(G_i\) for large \(i\). Jumps across slits are allowed. Here the Neumann condition is used again: \(u\) minimizes \(F\) over *all* of \(H^1(G)\).
- *Perturbed equation.* \(DW=2Q\bar P-2eP\), \(\Delta W=2|Q|^2-2|P|^2+2ue+2e^2-4\nabla u\cdot\nabla e\), and (3.3). Exact for the identities.
- *Boundary.* \(\nabla^2u_i(\tau,\nu)=-\varkappa\partial_su_i\), hence \(\partial_\nu W_i=-4\varkappa(\partial_su_i)^2\), and the quotient is at most \(2\varkappa_-\). Exact.
- *Order of limits.* First \(i\to\infty\) with \(\varepsilon\) fixed: \(\int_{G_i}\rho_i\to0\), because \(\|e_i\|_{H^1(G_i)}\to0\) up to \(\partial G_i\). Then \(\varepsilon\to0\) with the majorant \(|w|+\log(1+W)\).

### 3.8 Sections 3.7 and 3.8

**3.7 OK after Fix 1.** The three error terms are \(\frac\sigma4C_0\lambda|\Omega_+\setminus\{\chi=1\}|+C\mu\), \(C\log\mu\) and \(C\mu\). In the third term (F4), (FL) for \(\tilde\chi\) and Lemma 4 give \(\int\tilde\chi_\mu|\Lambda|^2/y\le C\mu^2\). There is no circular argument. The index step and the sharpness are right.

**3.8 OK** after the wording in item 16. Seen from \(x_0\), the segment moves with an angular velocity of constant sign, because \(|\varphi-\beta|<\pi\).

### 3.9 Section 4.1 (flux inequality from the cone condition)

**Reduction to Lemma 7: OK after Fix 5.** \(\chi_\mu=\int(-\eta')1_{D_s}ds\), \(\int w\Delta\chi_\mu=\int(-\eta')F\,ds\), and \(\int(-\eta')|U_s|ds=\int_G(1-\chi_\mu)\).

**(a) OK.**

- \(\nabla w=2p+\frac{4Hp}{1+2|p|^2}\) and \(Hp=-(1+|p|^2)p-\operatorname{cof}(H)p\) give the stated formula. The remainder has length at most \(1/\sqrt2\).
- \(\nu\cdot\operatorname{cof}(H)p=p\times\partial_sp\). Exact.
- Newton's theorem: \(\int g_0(\xi)\frac{q-\xi}{|q-\xi|^2}d\xi=\frac q{|q|^2}\int_{|\xi|<|q|}g_0=\frac{8\pi q}{1+2|q|^2}\). Exact.
- Fubini: near a zero the inner integral is bounded in both ranges.
- \(n=1-S\): this is the winding number of the continuous field \(\nabla u-u\xi\) along \(\partial D\). In 48,000 random samples there was no mismatch.
- "Almost every \(\xi\)": Sard's theorem, a null set, and curves of equal critical values. OK.

**(b) OK after Fix 8.**

- *(T1).* The partition is non-crossing, and neighbours lie in different classes. So it has at least \(\frac b2+1\) classes. (Also by Kreweras' formula.) Holes and slits of \(G\) do not matter, because only the complement of \(\operatorname{int}D\) in the sphere is used.
- *(T2).* The graph on the leaves is a forest, because an edge that closes a cycle would have \(L_j=R_j\). So non-closing points \(\le\) leaves \(-1\).
- *(T3).* All three bullets are right. By 2.3 they can be shortened.

**(c) OK.**

- *First case.* \(E'\subset B\cap G\subset U\), so \(|E'|\ge c_0\) (Lemma 2.3) and the \(B\)'s are disjoint. No boundedness is needed.
- *Second case.* \(\mathcal L\phi=(1+|\xi|^2)(1-\phi)\). The barrier: \(\mathcal Lq\le\frac12(1+|\xi|^2)\), and the minimum of \(\frac{2(1+r^2)}{1+4r}\) is \(\frac{\sqrt{17}-1}4\approx0.78>\frac12\). The exit density is at most \(\frac{(1+|\xi|\varrho)^{1/2}}{\sqrt{2\pi}\,\varrho}\).

**(d) OK after Fix 6.**

- *Not attained means close to \(\partial G\).* If \(X_i\to X_*\in G\), then \(X_*\) lies in \(E\setminus\operatorname{int}D\), hence in \(C'\), hence in \(A\).
- *Fat leaves.* \(g+r'^2e^{\eta_0}T\) satisfies the hypothesis of Lemma 2.1 with \(r=r'\). \(e^{\eta_0}\le1.3\) suffices for \(\frac9{10}-\frac12e^{\eta_0}\ge\frac14\). The strip has area \(\le C\mu r'\), so \(N_{\rm fat}\le C\mu(1+|\xi|)\). This is integrable against \(g_0\).
- *Thin leaves.* \(m_A\) is Lipschitz and has no local maximum in the interior. So its variation is at most \(2\log2\). At points of differentiability \(\partial_t\log v=m_A'(t)\) at the maximum point, and \(\xi=p(X_t)-a\nu_t\). The Jacobian is \(|\tau\cdot H\tau-a\varkappa_t|\). \(\sup g_0(p-a\nu)/g_0(p)=(2+\sqrt3)^2<14\) for \(|a|\le1\). \(g_0|H|\le C(1+ty)\). \(dX=\mu|\Phi'|\,dt\,d\sigma\). The powers of \(\mu\) and of \(s_3-s\) in (4.4) are right.

**(e) OK after Fix 7.** \(8t^2\cdot\frac14\big(\frac{1+t}{2t}\big)^2=\frac{(1+t)^2}2\). The constant is \(2+4\pi/c_0\). *Bootstrap:* the order of choice is \(s_1,s_2\), then \(s_4\), then \(k_0=k_0(s_4)\) from Lemma 4, then the finitely many intermediate radii. So there is no circular dependence. The exceptional null sets of \(s\) depend on \(f\), but the constants do not.

**4.2 OK.** \(C_0\) depends on \(\alpha,\rho\) only. This is essential, because \(C_2\eta\) has to tend to 0.

---

## 4. Points of special attention

### 4.1 Neumann condition and traces

The Neumann condition is used only in the weak form, with all of \(H^1(\Omega)\) as test space. It enters in three places: Lemma 2.2 (test functions that do not vanish near \(\partial G\)), Lemma 4(a) (\(\int_{\Omega_1}|\nabla f|^2=\mu^2\int_{\Omega_1}f^2\)) and Lemma 6 (\(u\) minimizes \(F\) over \(H^1(G)\)). A trace of \(u\) or a normal at \(\partial\Omega\) never occurs. In Theorem B★ the boundary enters only through Lemmas 1 and 2 and the starting point of Lemma 4.

### 4.2 What (H2) allows

- An outward cusp between two \(C^2\) arcs that touch at \(q\) contradicts (H2). The component of \(\Omega\cap B(q,r)\) at the tip has area \(O(r^3)\). For \(x\) in it, the part of the sector \(C(x)\) in \(B(x,r-|x-q|)\) lies in this component and has area \(\alpha(r-|x-q|)^2\). Let \(x\to q\).
- Slits, cracks, isolated boundary points and inward cusps (cusps of the complement) are allowed. More generally, a wall that is any compact subset of a line segment keeps (H2) in a square. So B★ covers walls with infinitely many holes, for which B⁺ does not apply.
- (H2) implies \(|\partial\Omega|=0\): every boundary point is the vertex of a sector in \(\Omega\), so \(\partial\Omega\) has no density points. This is not needed.

### 4.3 Disconnected \(\Omega\), vanishing on components, multiplicity

Fix 1. The set \(\Omega_+\) depends on \(f\), but there are only finitely many possible \(\Omega_+\), so the constants are uniform. Multiplicity causes no difficulty, because (3.4) holds for every \(f\) in the eigenspace and \(k\ge1+N_N(\lambda_k)\) in every ordering.

### 4.4 From \(\nu(f)/\lambda\) to \(\nu(u_k)/k\)

Only the lower bound \(k\ge(\frac{|\Omega|}{4\pi}-o(1))\lambda_k\) is needed. It follows from \(H^1_0\subset H^1\) and disjoint squares with Dirichlet conditions, for every bounded open set. So Weyl's law for the Neumann problem is not used.

*References for the full law.* Yu. Netrusov, Yu. Safarov, arXiv:math/0310093v1 (7 October 2003): Theorem 1.3 and Corollary 1.6 give it for domains that are locally subgraphs of continuous functions with enough regularity, in particular for all bounded Lipschitz domains. A domain with a crack is not of this form, and it has no \(W^{1,2}\) extension operator either. So this reference does not cover all domains with (H2).

*The full law does hold for all of them.* This remark is mine and is not needed for the theorems. Apply Lemma 1.2 to \(\varphi(\cdot/\mu)\) on \(\mu\Omega\), \(\mu\ge1\), and choose \(\mu^2=\|\varphi\|_{H^1}^2/\|\varphi\|_2^2\). This gives \(\|\varphi\|_4^2\le2C_S^2\|\varphi\|_2\|\varphi\|_{H^1}\). With \(\|\varphi\|_2^3\le\|\varphi\|_1\|\varphi\|_4^2\) one gets Nash's inequality \(\|\varphi\|_2^4\le4C_S^4\|\varphi\|_1^2\|\varphi\|_{H^1(\Omega)}^2\). So the Neumann heat kernel \(k_t\) satisfies \(k_t(x,x)\le C/t\) for \(0<t\le1\) and all \(x\in\Omega\). On compact subsets of \(\Omega\), \(4\pi t\,k_t(x,x)\to1\) uniformly as \(t\to0\). Together, \(\int_\Omega k_t(x,x)\,dx\sim\frac{|\Omega|}{4\pi t}\), and Karamata's theorem gives \(N_N(\lambda)\sim\frac{|\Omega|}{4\pi}\lambda\).

---

## 5. The input from Jin's manuscript

The quotations are correct. Every item is covered by CHECK:

| Item in RESULT.md 3.1 | Place in Jin | CHECK step |
|---|---|---|
| \(\int\Psi=2\pi^2\) | proof of Prop. 2.2 | 5 |
| (2.4), (2.8) | (2.4), (2.8) | 4, 6 |
| \(K\) and \(\operatorname{div}K=\Psi(p)\det H\) | (2.9) | 7 |
| \(j\), \(\int_0^1j=\pi\), \(j_0\), \(z(1)\), \(v\) | (3.1)–(3.3) | 8 |
| \(1+\operatorname{div}J\ge j\omega^2/r\) | Lemma 2.1, (3.5)–(3.12) | 9–12 |
| smoothness on \(\{W>0\}\), size of \(A,B\) | after (3.4) | 14 |
| behaviour at zeros of order \(n\ge2\) | (2.6) | 15 |
| sign of the small circles | proof of Prop. 2.2 | 16 |
| \(b\), \(h\) explicitly (for (F2)) | Section 3.1 | 8, 14, 15; see Fix 3 |

Jin's Section 4 (spectral inequality, nodal length, variation of arguments) is not used. Neither is his bound (2.7).

*My own check of Lemma 2.1.*

- *Identity.* I computed \(1+\operatorname{div}J\) directly from (3.4) and compared it with the completed form. With the normalization \(W=1\) the difference is 0 as a rational function of \(u,P,Q,\bar Q,R_3,\bar R_3,m,\sigma,\kappa\) (symbolic computation), and also at 3000 random rational points. As a control I changed 8 coefficients, one at a time. The identity failed every time.
- *Sign condition (3.12).* I wrote a certificate in ball arithmetic with 512 intervals in \(t\), from integral formulas for \(z,\alpha,\eta\). All final coefficients are at least 0.309. The certificate also gives \(j\ge3.07\) on \([0,1]\).

---

## 6. Attempts to break the statements

No counterexample was found. These tests are not proofs.

### 6.1 Exact families (explicit eigenfunctions, exact counts)

| Domain | \(\max\nu/k\), \(k>400\) | \(\max\nu/k\), \(k>1000\) |
|---|---|---|
| Disc with a radial crack | 0.5050 | 0.4887 |
| Sector of angle \(3\pi/2\) | 0.5012 | 0.4864 |
| Sector of angle \(\pi/2\) | 0.4937 | 0.4821 |
| Sector of angle 1 | 0.4945 | 0.4814 |
| Sector of angle 0.1 | 0.5248 | 0.5000 |

The limit is 0.4613 for the disc (Bobkov), and the same computation gives this value for every sector. All maxima stay below \(2/\pi=0.6366\).

*Square with antinodal slits.* This is the exact test with the largest excess. In \((0,\pi)^2\) cut the slits \(X_1=\pi j/6\), \(0<X_2<\pi/2\), \(j=1,\dots,5\). For \(6\mid m\), \(\cos mX_1\cos mX_2\) is still a Neumann eigenfunction, and the slits cut cells into two. For \(m=12,24,48,96,192\):
\[\frac{2\pi^2\nu}{\lambda|\Omega|}=1.3819,\ 1.1892,\ 1.0942,\ 1.0470,\ 1.0235 .\]
Exactly, \(\nu=m^2+\frac92m+1\), so \((\nu-\frac{\lambda|\Omega|}{2\pi^2})/\sqrt\lambda\to\frac9{2\sqrt2}\approx3.18\). So the slits really do add nodal domains, the term \(C\sqrt\lambda\) in (3.4) cannot be dropped, and the limit 1 is respected. If the walls are replaced by any compact subsets of these segments, for example Cantor sets, \(\cos mX_1\cos mX_2\) is still an eigenfunction and has at most as many nodal domains.

### 6.2 Finite elements

P2 elements, 45,000 to 55,000 triangles, the first 300 Neumann eigenfunctions of each domain. Slits have double nodes, so they are true cracks.

*How I counted.* The plain sign pattern of a numerical eigenfunction gives too few nodal domains where nodal lines cross, because a small error opens the crossing and joins two domains. So I also counted the components of \(\{u>\epsilon\sup|u|\}\) and \(\{u<-\epsilon\sup|u|\}\) for \(\epsilon=0.003,\,0.01,\,0.02,\,0.04\). \(\nu_0\) is the plain count, and \(\nu^+\) is the maximum of all counts. On the rectangle, where the exact values are known, \(\nu^+\) is correct for all 300 eigenfunctions, and \(\nu_0\) is too small for 262 of them. On the other domains \(\nu^+\) is an estimate, not a certified count. The most likely error is that a domain is split at a neck where \(|u|\) is small. Then \(\nu^+\) is too large, which is the safe side for this test. My first runs used \(\nu_0\) only. I discarded them.

| Domain | \(\max\nu_0/k\), \(k>100\) | \(\max\nu^+/k\), \(k>100\) | \(\max\nu^+/k\), \(k>225\) | \(\max(\nu^+-\frac{\lambda\lvert\Omega\rvert}{2\pi^2})/\sqrt\lambda\), \(k>100\) | the same, \(k>225\) |
|---|---|---|---|---|---|
| `rect` | 0.206 | 0.721 | 0.696 | 0.58 | 0.57 |
| `L` | 0.207 | 0.409 | 0.328 | −0.73 | −1.78 |
| `slit` | 0.242 | 0.447 | 0.382 | −0.55 | −0.98 |
| `comb` | 0.300 | 0.533 | 0.533 | −0.08 | −0.12 |
| `saw` | 0.239 | 0.386 | 0.386 | −0.88 | −1.32 |
| `mix` | 0.255 | 0.493 | 0.394 | −0.24 | −1.06 |
| `cantor` | 0.263 | 0.692 | 0.681 | 0.51 | 0.49 |

- `rect`: sides \(2^{1/4}\cdot1.2\) and 1 (control). `L`: L-shape. `slit`: rectangle with one slit from the boundary. `comb`: rectangle with 5 slits from the lower side. `mix`: L-shape with a quadrilateral hole, a crack that starts at the hole, and an interior crack. `saw`: strip between two graphs with teeth on 5 scales (from about 0.7 down to 0.003) and slope up to 3; a truncation of a Lipschitz domain with infinitely many scales. `cantor`: rectangle with a wall on 8 intervals of the third generation of the Cantor set.
- For the rectangle and for `cantor` some values are above \(2/\pi=0.637\). This is no contradiction. The theorem is about the limit, and by (3.4) \(\nu-\frac{\lambda|\Omega|}{2\pi^2}\) may be of order \(\sqrt\lambda\). The last two columns measure exactly this quantity. They do not grow with \(k\). For the rectangle the values are exact, and its limit is \(2/\pi\).
- On all other domains the values are well below \(2/\pi\).

### 6.3 Single steps

- *Flux of \(\nabla w\)*: for 12 random solutions on non-convex domains, the line integral over \(\partial D\) and the area integral of \(\Delta w\) agree up to \(3\cdot10^{-8}\) (adaptive quadrature).
- *\(n=1-S\)* (4.1(a)): 48,000 samples, no mismatch. My first program took the sign of \(\partial_\nu v\) at the nearest grid point and reported 6 mismatches in 18,000 of these samples. These are errors of the program: with the sign taken at the critical point, none remains.
- *Topology of 4.1(b), (c)*: 12,483 samples with arbitrary and with Helmholtz fields, 5452 closing points, both cases of (c). No violation of (T1), (T2), (4.2), (T3), or of the disjointness of the sets \(B(x_0)\). (4.2) is an equality in 7770 samples, so it cannot be improved in general.
- *The same with other programs* (second reader): 66,000 and 32,000 random piecewise linear configurations with holes, no violation.

---

## 7. Credit and literature

**Citations.** I opened the seven arXiv papers in Section 5 at the places cited. Version, date, theorem number and quotation are correct for all of them. Pleijel (1956) I did not read; RESULT.md also says that it is cited at second hand.

**Missing.** Beck–Canzani–Marzuola (Fix 9). Its journal version is J. Geom. Anal. (2024), DOI 10.1007/s12220-024-01710-w.

**Is \(2/\pi\) for a general Neumann class already known?** I found no such claim.

- The best earlier results for general Neumann classes are \(\gamma(2)=4/j_{0,1}^2\approx0.6917\) (Polterovich, Léna, Beck–Canzani–Marzuola, De Ponti–Farinelli–Violo) and \(\gamma(2)-\varepsilon\) with a small \(\varepsilon\) (Bourgain, Hassannezhad–Sher, Gittins–Hassannezhad–Léna–Sher).
- R. Frank, B. Helffer, arXiv:2606.04951v2 (12 July 2026), introduction, say for \(d=2\) that "a candidate for the best constant is suggested in" Polterovich's paper. For Neumann conditions they report that "the same constant \(\gamma(\mathbb R^d)\)" appears. They mention no proof of \(2/\pi\) for either boundary condition.
- Jin's manuscript is in [AIM PR #259](https://github.com/MColbrook/AIM/pull/259), merged on 24 December 2026. The comparison file there says "Only the Dirichlet problem is addressed here."
- Searched on 29 December 2026: arXiv (12 queries; last look at the newest entries on 30 December), Hexagon, Zenodo, Crossref, GitHub code and repositories, the web. OpenAlex could not be used, because its shared daily budget was exhausted. A negative search does not prove novelty.

**Comparison of classes.** The class of B★ and the uniform domains of De Ponti–Farinelli–Violo do not contain each other. A disc with a crack has the cone condition and is not uniform. The interior of the Koch snowflake is uniform and has no cone condition: its inner \(\delta\)-neighbourhood has area of order \(\delta^{2-\log4/\log3}\), against Lemma 1.1. RESULT.md is right that an extension to uniform domains is open.

**Attribution.** It is fair. The local inequality and the count of tilted maxima are Jin's. The question is Polterovich's (Remark 2.5). As far as I can see, new are: the flux estimate for \(\log W\) and \(\log Z\) with Neumann conditions, Lemmas 4–7, and both theorems.

---

## 8. What I repaired

These points were wrong or missing in RESULT.md, and the repair is in Section 2 with replacement text. All repairs are complete, and none changes a statement of a theorem.

1. The limit in (3.4) for \(f\) that vanishes on a component (Fix 1). This is the only false assertion that matters for the conclusion.
2. The link from the boundary chain to the interior chain in Lemma 4 (Fix 2).
3. The formulas that (F2) needs (Fix 3).
4. The reason why \(\Delta w\) and \(\Delta\log Z\) have no other singular part (Fix 4).
5. The simply connected \(\Omega_0\) (Fix 5).
6. The boundary values of a fat leaf (Fix 6).
7. The range of validity of (4.5) (Fix 7).
8. The level of a leaf (Fix 8).

Added by me and not needed for the theorems: the remarks in 2.3, and the Neumann Weyl law for all domains with (H2) in 4.4.

## 9. Limits of this audit

- The standard theorems of Section 2 and Fix 10 are taken as known.
- As far as I know, no human has refereed Jin's Lemma 2.1. My certificate and the one in CHECK use different enclosures, but the same formulas of the manuscript.
- The two second readers are separate AI agents, not human referees.
- The finite element counts are numerical, and near crossings of nodal lines they depend on the threshold (6.2).

## 10. Files

In this folder: `AUDIT.md`; `checks/` (scripts `c01`–`c10`); `logs/` (output); `second-sec3/`, `second-sec4/` (reports, derivations and programs of the second readers). `checks/run_all_exact.sh` runs all scripts except `c06b`–`c06d`, `c07` and `c09`.

| Script | Content |
|---|---|
| `c01_identity_exact.py`, `c02_identity_symbolic.py`, `c02b_controls.py` | Jin's identity, exact, with controls |
| `c03_sign_certificate.py` | condition (3.12) in ball arithmetic |
| `c04_F_facts.py` | formulas for (F1)–(F4) |
| `c05_sections3_4_symbolic.py` | formulas of Sections 3 and 4 |
| `c06_flux_count.py`, `c06b_mismatch.py`, `c06c_mismatch.py`, `c06d_area.py` | flux formula and \(n=1-S\) |
| `c07_topology.py` | (T1)–(T3), (4.2), case (c), first item of 2.3 |
| `c08_exact_families.py` | table 6.1 and slit square |
| `c09_fem.py`, `run_c09.sh`, `c09_table.py` | table 6.2 |
| `c10_disconnected_and_simple.py` | constant in the example of Fix 1, simple eigenvalues \(2p^2\) |
