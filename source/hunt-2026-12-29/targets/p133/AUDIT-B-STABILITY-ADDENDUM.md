*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. It is about version 1 of `NOTE-STABILITY-ADDENDUM.md` (118657 bytes, sha256 `7f5157cc794909886573b8ffb289ef5218483b6badaac161e557e93aab4df69d`), Sections 5 to 7. All its findings are carried out in the published version. The programs and logs of Section 10 are in `checks/stability-addendum-audit-b`. sha256 of the original report: `e872caad52126d019ada94a4b85f6c1e17dd2a79ab36ea05326066d38967a7e7`.*

# Audit B of the stability addendum, version 1: Sections 5, 6 and 7

30 December 2026. Written by an AI agent (a language model, possibly another instance of the model that wrote the text, so our errors need not be independent). No human mathematician has read this report.

**Object.** `STABILITY-ADDENDUM-v1.md`, sha256 7f5157cc794909886573b8ffb289ef5218483b6badaac161e557e93aab4df69d (checked before reading), with the versions of the two stability notes that were current then: [S1] (sha256 2416e186…), [S2] (403d181a…) and the list of the corrections of [S2] (e93eaccf…). I read all four files in full. I did not look for, or read, any other report on this text.

**Method.** Every statement of Section 5 was derived twice, line by line, the critical places three times, with [S1] and [S2] opened again at each place where one of their proofs is used. The transversality step of Theorem F(c) was also proved in a second way (Section 7.2 below). The formulas for the symmetries were checked by exact symbolic computation. The statements on the literature were compared with openable sources. A few floating-point experiments were made; they are not proofs.

---

## 1. Result

**Section 5 is correct.** I found no gap in a proof, no constant that depends on something it should not depend on, and no unstated smallness or genericity assumption. Three sentences outside the proofs should be reworded (findings 1 to 3).

| Item | Verdict |
|---|---|
| Section 5.1: formulas (26), Lemma 4(i) for general \(t_1\) | **VALID** |
| Proposition 6 (i), (ii), (iii), \(d=1\), with the reduction (30) ⇒ (ii) | **VALID** |
| Proposition 6 (i), (ii), (iii), \(d=2\) | **VALID** (given [S2, Sections 1–4] and the Spectral Property, as the text says) |
| Theorem F(a) | **VALID** |
| Theorem F(b) | **VALID** |
| Theorem F(c): Step 1 (transversality), Step 2, Step 3 | **VALID** |
| Corollary 5 | **VALID** |
| Corollary 7 | **VALID** |
| Proposition 8, and the remark after it (codimension \(M+4\)) | **VALID** |
| Section 5.6 (remarks) | **VALID** |
| Section 6 (remarks, literature) | **VALID WITH MINOR FIXES** (wording, findings 1 and 3) |
| Section 7 (checks) | **VALID**, as far as it can be checked from the files |
| **The part as a whole** | **VALID WITH MINOR FIXES** |

The fixes are changes of wording. No theorem, hypothesis or proof has to be changed.

### Short answers to the special questions

* **(a)** Right for every \(t_1<0\). The neighbourhood \(\mathsf P_{t_1}\) depends on \(t_1\), and the text says so. (Section 3)
* **(b)** The factor \(\langle\tau_0\rangle^{-1/2}\) is proved for every nonlinear term, for \(d=1\) and for \(d=2\), and also in (32). The constants do not depend on \(\tau_0\). The fixed point is uniform for \(\|z^*\|_{X_M}<R\). (Section 4)
* **(c)** Existence, uniqueness and the class \(C([t_1,0);X_M)\) are proved for solutions that are only assumed to be of Bourgain–Wang type in \(L^2\). (Section 5)
* **(d)** Regular parts of norm \(<R\) that are far from \(z_0^*\) are not left out of the definition of \(\mathcal A\). It is proved that near \(u(t_1)\) there are none. The reason is that the image of the whole ball \(\mathcal P_M^R\) is one graph with a continuous left inverse. (Sections 4.1 and 6)
* **(e)** The behaviour of the linearised flow is used correctly, all \(2d+3\) directions are treated at once, and the independence is proved modulo the tangent space, which is what Step 2 needs. My second derivation confirms it. (Section 7)
* **(f)** The conditions in Corollary 5, the openness, injectivity and analyticity in Corollary 7, the constant dimension in Proposition 8, Step 3, and the number \(M+1\) are right. (Section 8)
* **(g)** All statements about the sources are right. I found no earlier proof of any part of Theorems C to F. Nothing is claimed too strongly. (Section 9)

---

## 2. Findings

None of them touches a proof. They are ordered by weight.

1. **Section 6, item "\(M=8\)", the sentence "So for \(M=8\) only Theorem C(a) and Theorem D are proved."** This is not exact: Section 5.2 assumes only \(M\ge8\), and Proposition 6 is proved for \(M=8\), too. *Seriousness:* wording (an understatement). *Corrected text:* "So for \(M=8\) we have Theorem C(a), the results of Section 3 (Theorem D) and Proposition 6, but not the characterisations of the data in Theorems C(b), (c), E and F."

2. **First page, item "Theorem F", last sentence: "the codimension is \(11\) in place of \(21\) and \(91\) (Proposition 8)".** These are the numbers for \(M=10\), and this is not said there. *Seriousness:* wording. *Corrected text:* "… the codimension is \(M+1\) in place of \(2M+1\) and \(M(M-1)+1\), that is, \(11\) in place of \(21\) and \(91\) for \(M=10\) (Proposition 8)."

3. **Section 6, item "Sets of data": "For two other \(L^2\)-critical equations there are manifolds of codimension one".** This is true, but it reads like a complete list. For the Calogero–Moser derivative NLS, also an \(L^2\)-critical equation with pseudo-conformal symmetry, a codimension one set of smooth data with one blow-up dynamics is known, with a rate that is not the pseudo-conformal one (K. Kim, T. Kim, S. Kwon, arXiv:2404.09603v3, abstract). For the self-dual Chern–Simons–Schrödinger equation with \(m\ge1\) every \(m\)-equivariant \(H^3\) solution that blows up in finite time does so in the pseudo-conformal way (K. Kim, arXiv:2210.05412v2, abstract). *Seriousness:* completeness of credit; nothing about equation (1) is affected. *Suggested text:* "For other \(L^2\)-critical equations manifolds or sets of codimension one are known, for example …", with these two references. (Of these two papers I read only the abstracts.)

4. **Proposition 8, Step 3, the identification of \(\mathsf R(0)\).** Correct as it stands, but it can be shortened, and then it needs neither Theorem C(a) nor (N2) nor the flow from \(-1\) to \(-\delta\). The map \(\mathcal E\) in (30) has no terms of first order in \(z^*\): for \(d=1\) \(\mathcal N\) begins with quadratic terms; for \(d=2\) \(\zeta_r\) is trilinear in \(z\), and \(\mathsf S[g,z,w]\) contains no linear terms. So \(D\mathcal E(0)=0\) and \(\mathsf R(0)=\mathcal C_\delta U(\tau_0)Y_0\). Since \(\mathcal C_\delta U(\tau_0)\) is an isomorphism of \(X_M\) which commutes with \(K\), \(\dim(X_M/\mathsf R(0))^K=\dim(X_M/Y_0)^K\). *Optional.*

5. **First page: "near every solution which Bourgain and Wang constructed, if its regular part is flat enough (Corollary 5)".** Corollary 5 assumes \(B\ge5\) in [BW, Theorem 1′]. *Optional:* add "(with \(B\ge5\) in their theorem)".

6. **Section 7: "There is no numerical test of Theorems C to F."** Section 10 below describes small experiments for Theorem F(a) and for the decay that is used in Step 1 of F(c). They may be mentioned, with the words "no proof". *Optional.*

*Places that look dangerous and are not.*

* For \(M=8\), \(d=2\) three inequalities in Steps 2 and 3 of Proposition 6 are equalities: \(\kappa_1\ge\kappa+\frac12\), \(\kappa_1+\frac M2\ge M+1\), \(\kappa_1+\kappa\ge M+\frac32\). This is enough, because the gain \(T^{-1/2}\) is already contained in the right sides. Theorem F uses \(M\ge10\).
* [S2, Lemma 5.4] is used in (32) for other times than in [S2]. The "claim" in its proof is proved there for all \(-\lambda\le t'\le0\) and all propagation times of modulus \(\le\lambda\), and this is what (32) needs.
* \(\tau_0=\frac1\delta-1\) is chosen last. The constants \(C(R)\), \(K(R)\), \(K_1(R)\) do not depend on it.
* The averages over \(K=O(d)\) need an invariant norm on \(X_n\). The norm of Section 1.1 is defined with \(|\nabla^bf|\) and is invariant.

---

## 3. Section 5.1 (question (a)): VALID

Equation (1) is autonomous, and the three transformations in the proof of Lemma 4 act on functions of \(s=t-t_1\). The value \(-1\) enters there only through \(|t'|=-t'\). With \(L=|t_1|\), \(g=1+4\beta s\) and \(t'=t_1+\mu^2s/g\)

\[ \frac{dt'}{dt}=\frac{\mu^2}{g^2}=\mu(t)^2,\qquad|t'|=\frac{L-(\mu^2-4\beta L)s}g=\frac{(\mu^2-4\beta L)(T-t)}g,\qquad\lambda(t)=\frac{|t'|g}\mu=\frac{T-t}\nu,\qquad x_0=x(T),\qquad g|_{t=T}=\frac{\mu^2}{\mu^2-4\beta L}. \]

\(g\) is affine in \(t\) and \(g=1\) at \(t_1\). So \(g\ge\frac12\) on \([t_1,T]\) if \(\mu\) and \(\mu^2-4\beta L\) are close to \(1\), which is the condition named in the text. The statement for solutions in the class of Section 1.1 (through (23)), the statement on values in \(X_n\), and \(p(T)\to p_0\) for \(p\to p_0\) follow as for \(t_1=-1\).

I checked these identities, and that \(\mathsf G_{p(t)}u(t')\) solves (1) whenever \(u\) does, by exact symbolic computation for \(d=1\) and \(d=2\) with general \(t_1,\theta,\mu,a,w,\beta\).

---

## 4. Proposition 6 (question (b)): VALID

### 4.1 The reduction of (ii) to (30)

\(D_R=\mathfrak f(\mathcal P_M^R)\) is convex, because \(\mathfrak f\) is linear. With \(\|D(\pi\mathcal E_1)\|\le\frac12\) on \(D_R\) this gives \(\|\beta(f)-\beta(f')-(f-f')\|\le\frac12\|f-f'\|\) for all \(f,f'\in D_R\). So \(\beta\) is injective on all of \(D_R\), and it is an analytic diffeomorphism onto an open set \(U_R\). The image of the *whole* ball \(\mathcal P_M^R\) is therefore one graph over \(U_R\), that is, the zero set of \(\Lambda_1\) in the one open set \(V_1\). \(D\Lambda_1\) is onto. Its kernel is the range of \(D\Theta_\delta\), because \(\pi(1+D\mathcal E_1(f))=D\beta(f)\) is an isomorphism of \(Y_0\). \(\mathsf Z_1\) maps \(V_1\) into \(\mathcal P_M^R\) and is a left inverse of \(\Theta_\delta\). \(\mathcal C_\delta\) and \(U(\tau_0)\) are isomorphisms of \(X_M\).

*A consequence, used below as a cross-check of Theorem F(b).* Since \(\|\mathfrak fh\|\ge c_0\|h\|\), and \(\|\mathcal E(z_1)-\mathcal E(z_2)\|\le\frac{c_0}2\|z_1-z_2\|\) for small \(\delta\) by (30),

\[ \|\Theta_\delta(z_1)-\Theta_\delta(z_2)\|_{X_M}\ge c(R,\delta)\,\|z_1-z_2\|_{X_M},\qquad z_1,z_2\in\mathcal P_M^R,\quad c(R,\delta)>0 . \tag{R1}\]

### 4.2 \(d=1\)

* *(31).* In [S1, (4.1)] the integrals run over \([\tau,\infty)\), and [S1, (3.2), (3.3)] hold for all \(\tau\ge0\) with fixed constants. So \(h\) gains \(\int_\tau^\infty\langle s\rangle^{-3/2}ds\le C\langle\tau\rangle^{-1/2}\), and \(|n(\tau)|\) is bounded by \(\int_\tau^\infty\langle s-\tau\rangle^3\langle s\rangle^{-2\kappa}ds\le C\langle\tau\rangle^{4-2\kappa}\). In the norm this is \(\langle\tau\rangle^{4-\kappa}\), and \(4-\kappa\le-\frac34\). No constant depends on \(\tau_0\).
* *Order of the choices.* First \(K(R)\), from [S1, (B2)]; then \(\delta\). \(\mathcal N\) is a polynomial, so \(\mathcal N(\mathsf x)\) and \(D\mathcal N(\mathsf x)\) are \(O(C(K)\langle\tau_0\rangle^{-1/2})\) in the ball of radius \(2K\). Existence, uniqueness in this ball, analyticity and the bound for \(D\mathsf x[z^*]\) follow, uniformly for \(\|z^*\|_{X_M}<R\).
* *(i).* [S1, Lemma 4.3(a)] needs no smallness and holds on \([\tau_0,\infty)\). (29) is [S1, Proposition 2.9(a), (d)]. The part of [S1, Section 5] that is quoted uses only \(\sup_\tau|\mathsf x(\tau)|_\tau<\infty\) and \(h(\tau)\to h_\infty\) in \(X_M\).
* *(ii).* The two terms of \(\mathcal E\) are \(O(\langle\tau_0\rangle^{-1/2})\), by (31), and \(O(\langle\tau_0\rangle^{7-2\kappa})\), \(2\kappa\ge\frac{19}2\). The derivative in \(z^*\) is estimated by the same multilinear bounds.
* *(iii).* \(P_0V^\sharp=n'=O(\langle\tau\rangle^{-\kappa})\).

### 4.3 \(d=2\)

*Step 1.* The integral in \(z_r\) has a length \(\le\delta\), so \(z_r\) and its trilinear form gain the factor \(\delta\). The extension \(z(t):=z(-\delta)\) for \(t<-\delta\) does not increase the norm, because \(\|\cdot\|_{[s]}\) decreases in \(s\). So [S2, Lemmas 5.3 and 5.4], which concern one time \(\tau\) and use only \(z\) on \([-\lambda,0]\), apply.

*Step 2.* \(\kappa_1=M-3\ge\kappa+\frac12\) if and only if \(M\ge8\). All integrals in the proof of [S2, Lemma 6.1] run over subsets of \([\tau,\infty)\). The part in \(N_0\) gives \(\int_\tau^\infty\langle s-\tau\rangle^3\langle s\rangle^{-M-1}ds\le CT^{3-M}\), and the uniqueness needs \(\kappa_1>3\).

*Step 3: the factor \(T_0^{-1/2}\) for every term.* The table gives the powers of \(1/T\) that are needed (those of [S2, (6.5)] plus \(\frac12\)) and those that are proved, for each type of term that contains \(w\). (\(\varpi\), \(\zeta\), \(w_c\), \(n\) as in the text; complex conjugates are allowed.)

| Term | Class, norm | \(H^M\): needed | proved | weight \(\lvert y\rvert^M\): needed \(\frac52\), proved | \(P_0\): needed \(M+\frac32\), proved |
|---|---|---|---|---|---|
| \(Qa_1a_2\), \(a_1\in\{w_c,n\}\) | \(\mathsf S_a\), \(L^2\) in time | \(M+1\) | \(\kappa_1+\frac M2=\frac{3M}2-3\) | \(\frac{3M}2-\frac52\) | \(\frac{3M}2-\frac52\) |
| \(nu_1u_2\) | \(\mathsf S_a\), \(L^2\) in time | \(M+1\) | \(\kappa_1+M-\frac12=2M-\frac72\) | \(2M-3\) | \(2M-3\) |
| \(w_cu_1u_2\), one \(u_i\in\{\varpi,w_c\}\) | \(\mathsf S_b\), pointwise | \(M+2\) | \(\frac{3M}2+\frac12\) | \(\frac52\) | \(2M+\frac12\) |
| \(w_c\zeta\zeta\) | \(\mathsf S_b\), pointwise | \(M+2\) | \(M+\frac52\) | \(\frac52\) | \(2M+\frac12\) |

For \(w_c\zeta\zeta\) I derived the case \(b_2\ge M-1\) again, where [S2, (5.5)] has the factor \(\langle\lambda y\rangle^2\) and the remainder \(R_b\). The interpolation \(\||y|^pw_c\|_{L^2}\le\|w\|T^{p-M-1/2}\), the inequality for \(\||y|^2\nabla w_c\|_{L^2}\) and the result \(T^{-M-5/2}\) are right. The terms without \(w\) need only be bounded, by \(K_1(R)\), and they are: the steps (1), (2), (5), (6), (7) in the proof of [S2, Lemma 6.2] are homogeneous. The order of the choices is \(R\), \(K_1(R)\), the ball of radius \(3K_1\), \(\delta\). So the fixed point is uniform for \(\|z^*\|_{X_M}<R\).

*(i).* The estimates (i)–(iv) in [S2, Section 7.2] are linear in \((\varpi,w)\) and hold for \(\lambda\le\frac12\). I checked the exponents again; they give \(\|u-S-z\|_{X_q}\le C(R)|t|\).

*(32), first estimate.* With \(a:=T_0^{-1/2}\|w\|\), [S2, (6.8)] with \(G=0\) gives \(M_1\le Ca+CM_1^{1-1/M}a^{1/M}\), because \(T_0\,(T_0^{-M-1/2})^{1/M}=(T_0^{-1/2})^{1/M}\). So \(M_1\le Ca\). The \(N_0\)-part is \(O(T_0^{3-\kappa_1})\), and \(3-\kappa_1\le-2\).

*(32), second estimate.* \(\vartheta(s)=U_0(s-\tau_0)\zeta_r(\tau_0)\) is \(\zeta[Z]\) with \(Z(-\lambda)=i\int_0^{-\delta}e^{i(-\lambda-t')\Delta}G(t')dt'\). For \(s\ge1\) the points \(t'\in[-\delta,0]\) satisfy \(-\lambda\le t'\le0\) and \(|\lambda+t'|\le\lambda\), so the claim in the proof of [S2, Lemma 5.4] applies. I derived this claim again, in the near part and in the far part. It gives the local decay \(\delta\langle s\rangle^{-M}\), hence \(\|v(\sigma)\|_{H^M}\le C\delta\langle\sigma\rangle^{-M+1/2}\) by [S2, (2.8)], and \(\int_0^{\tau_0}\langle s\rangle^{-1+\frac1{2M}}ds\le CT_0^{\frac1{2M}}\) leads to \(M_1\le C\delta T_0^{1/2}\le CT_0^{-1/2}\).

*(iii).* \(P_0\) commutes with \(U\) and vanishes on \(Y_0\); the other two terms are \(O(T^{-M-1})\) and \(O(T^{-\kappa_1})\).

---

## 5. Theorem F(a) (question (c)): VALID

*Existence and (27).* This is Proposition 6(i) with Lemma 1; \(K\) and \(a\) depend only on \(R\). Lemma 1 needs the local bound for \(\eta=(u-S)^\sharp\), and not for \(z^\sharp\); (29) gives it. \(b=\kappa-1>4\) if and only if \(M\ge10\).

*Uniqueness for solutions which are only in the class of Section 1.1 and satisfy (9).* I went through Steps 1 to 4 of the proof of Theorem C(b) with a large \(z^*\). They use large \(\tau\), (N4), the two bounds (29) for \(\eta_1\), (27) for \(u\) and (9) for \(\tilde u\) (so that \(\mathsf m(\tau)<\infty\) for large \(\tau\)), and the Duhamel formula in \(L^2\). They use neither the smallness of \(z^*\) nor a derivative of \(\tilde u\). The constants may depend on both solutions; this is harmless, because \(\tau\to\infty\). The bracket \(\tau^{-1}+\tau^{4-\kappa}+\mathsf m(\tau)\tau^{4-b'}\) tends to \(0\), since \(\kappa>4\) and \(b'>4\).

*The class \(C([t_1,0);X_M)\).* Near \(t=0\) the solution is the one of Proposition 6, so it has values in \(X_M\) there. Persistence of regularity (Section 1.1), backwards in time, gives the rest.

---

## 6. Theorem F(b) (question (d)): VALID

*The map from \(t_1\) to \(-\delta\).* \(\Phi\) is the flow map on a compact time interval on which \(u\) exists. The nonlinearity is a polynomial in \(u,\bar u\), so \(\Phi\) and the backward flow map are real-analytic. So \(\Phi\) is an analytic diffeomorphism of a small ball \(\mathcal V_M\) onto a neighbourhood of \(u(-\delta)\).

*Which data are on the submanifold.* For \(k\in\mathcal V_M\) the solution is of Bourgain–Wang type with a regular part \(z^*\in\mathcal P_M^R\) if and only if \(\Phi(k)=\Theta_\delta(z^*)\). "Only if" is (a): \(u[z^*]\) exists on \([-\delta,0)\), because \(\delta\) was chosen for \(R\) and not for \(z_0^*\), and it agrees there with the given solution. "If" is the continuation at \(t=-\delta\).

*Regular parts of norm \(<R\) that are not close to \(z_0^*\).* The definition of \(\mathcal A\) includes them. That near \(u(t_1)\) there are none is a result: \(\Theta_\delta(\mathcal P_M^R)=\{\Lambda_1=0\}\) describes the image of the whole ball inside one open set \(V_1\), and \(\mathsf Z_1\) is a continuous left inverse on \(V_1\). So if \(k_n\to u(t_1)\) are data in \(\mathcal A\) with the regular parts \(z_n^*\), then \(z_n^*=\mathsf Z_1(\Phi(k_n))\to z_0^*\). The estimate (R1) says the same without \(\mathsf Z_1\). The price is that \(\delta\), and so \(\mathcal V\), depends on \(R\); the theorem says this. Regular parts with \(\|z^*\|_{X_M}\ge R\) are not treated, and the text says this, too (end of 5.4, and 5.6).

*Submanifold and coordinate.* \(\Lambda_2=\Lambda_1\circ\Phi\) is analytic, and its derivative is onto at every point of \(\mathcal V_M\). \(D\Lambda_2(k)X_N\) is dense in the finite-dimensional space \(Z_0\), so it is \(Z_0\), and the codimension in \(X_N\) is \(c\) for every \(N\ge M\). \(k\mapsto z^*\) is the restriction of the analytic map \(\mathsf Z_1\circ\Phi\).

---

## 7. Theorem F(c) (question (e)): VALID

### 7.1 The author's Step 1

* \(V(-\delta)\in\ker D\Lambda_1(u(-\delta))\) by the chain rule, so \(V(-\delta)=D\Theta_\delta(z_0^*)h\) by "kernel = range", and \(V(t)=D_{z^*}u[z_0^*](t)h\) for \(-\delta\le t<0\). (34) is then Proposition 6(iii).
* (35): the coefficients \(\gamma_i(t)\) and \(\sigma(t)\) are right (symbolic check). The limits in \(X_M\) need \(u(t_1)\in X_{M+2}\), and this is contained in \(N\ge M+2j\).
* The part of \(S\): the five types of functions \((\mathsf D_iS(t_1))^\sharp\) are right (symbolic check), they are linearly independent, and \(U(\tau-\tau_1)e\) is a polynomial in \(\tau\).
* The part of \(f\): in (36) every derivative of \(m_t\) costs at most \(|t|^{-1}\), and \(|x|^{a'}=|t|^{a'}|y|^{a'}\). With \(\partial_tf=i\Delta f+O(|t|^{-2}|f|)\) the pairing is \(O(|t|^{-2}\langle\tau\rangle^{-\kappa})\to0\).
* A polynomial that tends to \(0\) is \(0\); so \(e=0\) and \(\gamma=0\).

*Is this what is needed?* The hypothesis is \(D\Lambda_2(u(t_1))\sum_i\gamma_i\mathsf D_iu(t_1)=0\), and \(\ker D\Lambda_2(u(t_1))\) is the tangent space of \(\mathcal A_M\). So the \(2d+3\) directions are shown to be linearly independent modulo this tangent space. Step 2 needs exactly this.

### 7.2 A second derivation

It uses the norm of \(L^2(B)\), \(B:=\{|y|<1\}\), in place of \(P_0\), of the pairing \(\omega\) and of Proposition 6(iii). Let \(f=u-S\), \(\eta=f^\sharp\), \(\phi=\sum_i\gamma_i\mathsf D_iu(t_1)\), \(D\Lambda_2(u(t_1))\phi=0\), and let \(V\) be the solution of the equation linearised at \(u\) with \(V(t_1)=\phi\). *Claim: \(\gamma=0\).*

**(1) A change of the regular part does not change \(u\) at the scale \(|t|\).** As in 7.1, \(V(t)=D_{z^*}u[z_0^*](t)h\) with some \(h\in\mathcal P_M\) for \(-\delta\le t<0\). Then \(\|V^\sharp(\tau)\|_{L^2(B)}=O(\langle\tau\rangle^{-\kappa})\). For \(d=1\) \(V^\sharp(\tau)=\eta_\tau[\mathsf x'(\tau)]\) with \(\sup_\tau|\mathsf x'(\tau)|_\tau<\infty\), and [S1, Proposition 2.9(a)] holds for every element of \(\mathbb H\times N_0\) at a fixed time. For \(d=2\) \(V^\sharp=U(\tau)\mathcal Wg'+\zeta_r'+w'\) with \(g'=\mathfrak T^{-1}h\), and the three terms are bounded near \(y=0\) by [S2, (3.7)], [S2, Lemma 5.4] and the norm of \(\mathbb W_{\tau_0}\).

**(2) The same function from the symmetries.** With \(s=t-t_1\) the operators

\[ i,\qquad\tfrac d2+x\cdot\nabla+2s\,\partial_t,\qquad-\partial_l,\qquad ix_l-2s\,\partial_l,\qquad i|x|^2-4s\big(\tfrac d2+x\cdot\nabla\big)-4s^2\partial_t \]

are the generators of the phase rotations, scalings, translations, Galilei transformations and pseudo-conformal transformations of (1), centred at the time \(t_1\). Each of them maps a regular solution \(u\) of (1) to a solution of the equation linearised at \(u\), and at \(s=0\) they are the operators \(\mathsf D_i\). So by uniqueness \(V(t)=\mathsf L_tu(t)\), where \(\mathsf L_t\) is their combination with the coefficients \(\gamma_i\). Collecting the terms one gets \(\mathsf L_t=\sum_i\gamma_i(t)\mathsf D_i+\sigma(t)\partial_t\) with the coefficients of (35), without differentiating \(p_\epsilon(t)\).

**(3) The part of \(S\).** In the same way \(\mathsf L_tS\) solves the equation linearised at \(S\), so \((\mathsf L_tS)^\sharp(\tau)=U(\tau-\tau_1)e\) with \(e=\sum_i\gamma_i(\mathsf D_iS(t_1))^\sharp\) in the span \(E\) of the \(2d+3\) functions (8). \(A\) maps \(E\) into itself:

\[ iQ\mapsto0,\qquad\partial_lQ\mapsto0,\qquad iy_lQ\mapsto-2\partial_lQ,\qquad Q_1\mapsto2iQ,\qquad i|y|^2Q\mapsto-4Q_1 . \]

So \((\mathsf L_tS)^\sharp\) is a polynomial in \(\tau\) of degree \(\le2\) with values in \(E\).

**(4) The part of \(f\).** From \(f(t,x)=e^{i+i\tau}|t|^{-d/2}\eta(\tau,x/|t|)e^{-i|x|^2/(4|t|)}\) one gets

\[ (\partial_lf)^\sharp=|t|^{-1}\partial_l\eta-\tfrac i2y_l\eta,\qquad(x_lf)^\sharp=|t|y_l\eta,\qquad(x\cdot\nabla f)^\sharp=y\cdot\nabla\eta-\tfrac i2|t||y|^2\eta, \]
\[ (\Delta f)^\sharp=|t|^{-2}\Big[\Delta\eta-i|t|\big(y\cdot\nabla\eta+\tfrac d2\eta\big)-\tfrac14|t|^2|y|^2\eta\Big],\qquad\Big|\big(|u|^{4/d}u-|S|^{4/d}S\big)^\sharp\Big|\le C(R)|t|^{-2}|\eta| . \]

With \(\partial_tf=i\Delta f+i(|u|^{4/d}u-|S|^{4/d}S)\) and the bounded coefficients of \(\mathsf L_t\)

\[ \|(\mathsf L_tf)^\sharp\|_{L^2(B)}\le C(R)|t|^{-2}\|\eta(\tau)\|_{H^2(B)}\le C(R)|t|^{-2}\langle\tau\rangle^{-\kappa}\to0 , \]

because the local bounds quoted in (1) hold for \(\eta\), too, with at least two derivatives (\(d=1\): in \(H^M\) on both half-lines; \(d=2\): in \(H^{M-2}\) by [S2, (6.10)]), and \(\kappa>2\).

**(5) Conclusion.** \(U(\tau-\tau_1)e=V^\sharp-(\mathsf L_tf)^\sharp\to0\) in \(L^2(B)\). The norm of \(L^2(B)\) is a norm on \(E\): let a real combination of the functions (8) vanish on \(B\). Its imaginary part is \((c_0+c\cdot y+c_2|y|^2)Q\), and \(Q>0\), so \(c_0\), \(c\), \(c_2\) are \(0\). Its real part is \(b\cdot\nabla Q+b_0Q_1\). Apply \(L_+=-\Delta+1-(1+\frac4d)Q^{4/d}\); as \(L_+\partial_lQ=0\) and \(L_+Q_1=-2Q\), we get \(b_0=0\), and then \(b=0\), because \(Q\) is strictly decreasing in \(|y|\). A polynomial with values in a finite-dimensional normed space that tends to \(0\) is \(0\). So \(e=0\). The functions \((\mathsf D_iS(t_1))^\sharp\) are linearly independent, so \(\gamma=0\). \(\square\)

In words: a symmetry direction changes the bubble itself, at the scale \(|t|\) and by an amount that does not tend to \(0\), and a change of the regular part does not do this. No smallness of \(z_0^*\) enters.

### 7.3 Steps 2 and 3

*Step 2.* \(H(p,k)=\Lambda_2(\mathsf G_p^{-1}k)\) is \(C^j\) near \((p_0,u(t_1))\) in \(\mathbb R^{2d+3}\times X_N\) by Lemma 3 with \(n=M\), since \(N\ge M+2j\). The elimination of \(p\) in the proof of Theorem D uses only the independence from Step 1 and \(D\Lambda_2(u(t_1))X_N=Z_0\). The derivative of the remaining map at \(u(t_1)\) is \(\pi''D\Lambda_2(u(t_1))\), which is onto \(Z'\), and \(\dim Z'=c-(2d+3)\), that is, \(2M+1\) or \(M(M-1)+1\).

*Step 3.* The order of the choices is \(R\); then \(C_{\mathsf G}\) (depends on \(t_1\) and \(M\) only), \(R'=C_{\mathsf G}R\), \(\delta\) and \(\mathcal V_M\) for \(R'\); then \(P\); then \(\varepsilon\); then \(\mathcal V\). The text keeps to this order. In one direction \(\|\mathsf G_{p(T)}^{-1}\tilde z^*\|_{X_M}<R'\) puts \(\mathsf G_p^{-1}k\) into \(\mathcal A_M\), and then \(p=\mathsf p(k)\). In the other direction \((p,k)\mapsto\mathsf G_p^{-1}k\) is jointly continuous, so (b) gives \(\tilde z^*\to z_0^*\), and \(\|\tilde z^*\|_{X_M}<R\) for small \(\mathcal V\). (28) follows from (27) with \(\varrho=b\), because \(T-t\) and \(|t'|\) are comparable and \(\mathsf G_{p(t)}\) is unitary in \(L^2\).

---

## 8. Corollary 5, Corollary 7, Proposition 8, Section 5.6 (question (f)): VALID

**Corollary 5.** (a) with \(M'\) in place of \(M\) gives \(u(t_1)\in X_{M'}\subset X_N\). [BW, Theorem 1′] gives \(\|w(t)\|_{X_B}\le|t|^B\) for \(|t|\to0\), so (9) holds with \(\varrho=5\) if \(B\ge5\). \(\mathcal P_{B_1}\subset\mathcal P_{M'}\) because \(B_1\ge M'\), and if \(B_1\) belongs to \(B\), so does every larger integer. \(M=10\), \(N=M'=12\), \(j=1\) satisfies \(N\ge M+2j\). The constant phase between the profile of [BW] and \(S\) is treated in the proof of Theorem C(d). The description of [MRS, Theorem 1.2] after the corollary is right.

**Corollary 7.** *Openness:* \(\Phi(\mathcal V_M)\) is a neighbourhood of \(\Theta_\delta(z_0^*)\), and \(\Theta_\delta\) is continuous on \(\mathcal P_M^R\). *Analyticity:* \(\Theta=\Phi^{-1}\circ\Theta_\delta\) near \(z_0^*\). *Injectivity:* \(u\) determines \(z^*\). *The image of \(\mathcal D_R\):* (b) with \(N=M\) at every point of \(\Theta(\mathcal D_R)\). It is right that nothing is claimed for the union over \(R\), since \(\delta(R)\) may tend to \(0\).

**Proposition 8.**

* *Step 1.* The averages exist as strong integrals and give projections that commute with \(K\). \(g\) is equivariant, because the graph is unique. So the radial part of the graph is the graph of \(g\) over \(T^K\) with values in \(C_T^K\).
* *Step 2.* Taking invariants is exact on finite-dimensional quotients. \(\dim E_u^K=3\): \(K\) acts on the span of the \(\partial_lk_0\), and on the span of the \(ix_lk_0\), without fixed vectors except \(0\).
* *Step 3, the constant dimension.* \(\Pi_{z^*}\) is a projection onto \(\mathsf R(z^*)\), since \(\pi(1+D\mathcal E_1)=D\beta\), and it is norm-continuous in \(z^*\). \(K\) acts only strongly continuously, but the averages are norm-continuous in \(r\), because \(\|\overline\Pi_r-\overline\Pi_{r'}\|\le\|\Pi_{rz_0^*}-\Pi_{r'z_0^*}\|\). So the restrictions of \(1-\overline\Pi_r\) to \(X_M^K\) are a norm-continuous family of projections of finite rank, and the rank is constant. All \(r\in[0,1]\) are allowed, because Proposition 6 covers the whole ball in which \(z_0^*\) lies, with one \(\delta\).
* *Step 4.* \(N_0\) contains the four radial basis elements \(iQ\), \(Q_1\), \(i|y|^2Q\), \(\rho\). The flatness consists of \(\frac M2\) complex conditions, for the orders \(0,2,\dots,M-2\), in both dimensions. So \(\dim(X_M/Y_0)^K=M+4\), and \(M+4-3=M+1\).
* The remark for fixed parameters (codimension \(M+4\)) follows in the same way.

**Section 5.6.** \(S(t)=\mathsf G_{\mathsf q(t)}S(t_1)\) with the given \(\mathsf q(t)\) is right (symbolic check). The local invariance follows as in Theorem E, because the conditions \(|p-p_0|<\varepsilon\), \(\|\tilde z^*\|_{X_M}<R\) and \(k\in\mathcal V\) are open. The item "What is not claimed" is accurate.

---

## 9. Sections 6 and 7 (question (g))

### 9.1 Sources that I opened, and the places

* [BW], scan at numdam of Ann. Scuola Norm. Sup. Pisa 25 (1997), 197–215 (page images): Theorem 1′, (1.17)–(1.19), (1.23)–(1.25), the quotation on p. 201, the sign in (1.8), which has to be changed as the addendum says, and the remark with (3.47).
* [MRS] arXiv:1010.5168v1: Theorems 1.1 and 1.2, Proposition 4.3.
* [RSZ] arXiv:2110.04107v1: Theorem 1.4, Remark 1.3(iv) with the quotation. [CSZ] arXiv:2105.14554v1: Theorem 1.3.
* [MMRS] arXiv:1412.2375v1: Section 2.7, first question. [MMNR] arXiv:1502.04594v1: Theorem 1.5 and p. 4.
* [KK] arXiv:2009.02943v2: Theorem 1.3. [KS], journal version (open page of the publisher) and arXiv:math/0508576v1: Theorem 1.3, abstract, p. 3.
* [D1] arXiv:2104.11690v1: Theorem 5. [D2] arXiv:2106.02723v2: Theorems 3 and 4. Y. Martel, I. Naumkin, arXiv:2212.00064v1: Theorem 1.
* [P1]: Proposition 9.1, Corollary 9.2, Section 9.2. The cross references to [S1, Sections 6.1–6.5] and [S2, Sections 0.5, 8.1–8.4] fit.
* The journal data in the list of references agree with Crossref (for [RSZ] Crossref has the DOI, but no volume and pages).

The statements in Section 6 about these sources are right, and the hypotheses are quoted with them. I derived the argument "for \(z^*=0\) no rate is needed" again; it is right.

### 9.2 Is any of Theorems C to F known?

I searched the arXiv API (about a hundred queries; 1663 different entries were filtered locally; submissions up to 30 December 2026), zbMATH Open (about 25 queries), Crossref and the web, and I went through the titles of the 52 papers which cite [MRS] or [KS] according to OpenCitations. I found no earlier result on the set of the data of solutions with pseudo-conformal blow-up for (1), and no uniqueness theorem without a rate for \(z^*\ne0\).

The nearest papers concern other equations or other questions. I read only their abstracts:

* Chern–Simons–Schrödinger: arXiv:1909.01055v4, 2210.05412v2, 2409.13274v2.
* Calogero–Moser derivative NLS: arXiv:2404.09603v3, 2601.07410v1.
* Half-wave equation, analogue of [BW] and [MRS]: arXiv:2508.07787v2.
* Mass decomposition for all finite-time blow-up solutions of (1) in \(H^1\): Lei Zhang, arXiv:2612.14629v2. It says nothing about sets of data.
* Also arXiv:2602.21968v2 and 2504.01674v2.

A list of open problems on the web (MathDB, August 2026) still has the codimension one conjecture as open. So the words "as far as we know" are justified, for the novelty and for "Without the flatness the question is open".

### 9.3 Is anything claimed too strongly?

No. The text says that Perelman's conjecture is not proved, that the codimension depends on the required flatness, that the statements are local and depend on \(R\) and \(\varepsilon\), and that the additional condition is shown to be one equation only for flat regular parts. The phrase "give a local answer", to the question in [MMRS, Section 2.7], is acceptable, because its restrictions follow in the same item. Finding 1 is an understatement, and finding 3 concerns completeness.

### 9.4 Section 7

What it says about the audits of [S1] agrees with the header of [S1], and its list of delicate places is the right one. Who derived what again cannot be checked from the files.

---

## 10. Attempts to break the statements

### 10.1 By hand

* *\(u=S\), \(z_0^*=0\).* F(c) must give Theorems D and E. The numbers agree: \((2M+6)-5=2M+1\) and \((M(M-1)+8)-7=M(M-1)+1\).
* *Conservation of mass.* On \(\mathcal B_u\) one has \(\|k\|_{L^2}^2=\|Q\|_{L^2}^2+\|\tilde z^*\|_{L^2}^2\). At \(u\ne S\) the right side is not constant to first order. So there the one condition besides the flatness is not a condition on the mass alone. The text makes the first-order statement only at \(S(-1)\) (end of Section 3.3). No contradiction.
* *A second sheet.* Could regular parts \(z_n^*\) with norms \(<R\) that stay away from \(z_0^*\) have data that converge to \(u(t_1)\) in \(X_M\)? No, by (R1).
* *Too little flatness.* \(\mathfrak f\) is an isomorphism of \(\mathcal P_M\) only; without the flatness (30) fails already for the linear part. So the hypothesis is used.
* *Is it necessary that \(\delta\) depends on \(R\)?* Yes, already because of \(z\). Let \(\varphi\in C_c^\infty(\mathbb R^d\setminus\{0\})\) have negative energy, and let \(\varphi_\lambda=\lambda^{d/2}\varphi(\lambda\,\cdot)\); this function is in \(\mathcal P_M\) for every \(M\). By the virial identity \(z[\varphi]\) blows up at some time \(-t_\varphi<0\), so \(z[\varphi_\lambda]\) blows up at the time \(-t_\varphi/\lambda^2\). Hence (27) cannot hold with one \(\delta\) for all \(z^*\in\mathcal P_M\), and the theorem does not claim it. (In the experiments of 10.2 the backward solution is lost near \(\tau=10.5\) for the regular part without symmetry, which has negative energy; there \(z\) itself becomes large at \(x\approx2.3\). For the even one with \(A=0.05\), \(d=1\), \(z\) exists for all times, since its mass is less than that of \(Q\), but \(u-S\) becomes large near \(\tau=1.3\); a finer step and grid give the same. With \(A=0.005\) the solution reaches \(\tau=0\).)

### 10.2 Experiments (floating point; no proof)

Regular part \(z^*=A|x|^{10}e^{-|x|^2}\); its derivatives of order \(\le9\) vanish at \(0\), so \(M=10\). The equation (5) for \(\eta\) was integrated backwards from \(\tau_1\) with \(\eta(\tau_1)=\zeta-P_0\zeta\), and \(z\) was computed with the full equation (1). \(|\eta|\) beats with the period \(\pi\) in \(\tau\), so the exponents are least-squares fits through the local maxima in the given windows of \(\tau\).

Exponents in \(|t|\), for \(A=0.05\) and \(\tau_1=60\) (\(\int|z^*|^2\) is \(0.72\) times the mass of \(Q\) for \(d=1\) and \(1.19\) times for \(d=2\), radial data):

| Quantity | \(d=1\): \([12,24]\), \([16,32]\), \([24,48]\) | theorem | \(d=2\): the same windows | theorem |
|---|---|---|---|---|
| \(\lVert u-S-z\rVert_{L^2}\) | 5.27, 5.43, 5.65 | \(\ge b=4.75\) | 5.22, 5.60, 5.82 | \(\ge b=4.5\) |
| \(\lVert e^{-\lvert y\rvert/4}\eta\rVert_{L^\infty}\) | 5.37, 5.65, 5.97 | \(\ge\kappa=5.75\) | 5.64, 5.85, 6.19 | \(\ge\kappa=5.5\) |

* In the earlier window \([8,16]\) the exponents are lower (4.7 to 5.3), and they grow with \(\tau\). The first windows are not yet asymptotic. This is no contradiction, since the theorem has a constant \(C(R)\).
* Later windows, from longer runs with \(A=0.005\): for \(d=1\), \(\tau_1=120\), in \([32,64]\) and \([48,90]\) the exponents are 5.73 and 5.69 for \(\|u-S-z\|_{L^2}\), 6.11 and 6.17 for the local norm of \(\eta\); for \(d=2\), \(\tau_1=100\), in \([32,64]\) they are 5.91 and 6.33.
* With \(A\) ten times smaller the exponents in the three windows are the same up to 0.02, so the size of \(z^*\) plays no role for the rate. This is what Theorem F says.
* A regular part without symmetry, \(d=1\), \(z^*=0.05\,x^{10}e^{-x^2}(1+0.4x+0.5\,i\sin x)\), \(\int|z^*|^2=1.43\int Q^2\), \(\tau_1=60\), the three windows of the table: 5.07, 5.46, 5.65 and 5.23, 5.68, 5.97.
* Control: the runs that start at \(\tau_1=40\) and at \(\tau_1=60\) agree for \(\|u-S-z\|_{L^2}\) up to 0.8 % for \(\tau\le30\), and up to 0.1 % for \(\tau\le20\).
* *Step 1 of F(c), \(d=1\), \(t_1=-0.2\), all five directions.* Values of \(\|(\mathsf L_tf)^\sharp\|_{L^2(|y|<1)}\) at \(\tau=5\) and at \(\tau=50\) for the even \(u\) with \(A=0.05\): \(0.73\) and \(0.0031\) (scaling), \(0.86\) and \(8.1\cdot10^{-5}\) (translation), \(0.058\) and \(2.9\cdot10^{-5}\) (Galilei), \(0.049\) and \(5.7\cdot10^{-7}\) (phase), \(0.050\) and \(0.0011\) (\(i|x|^2\), with the maximum \(0.12\) at \(\tau=8\)). The decrease is not monotone, because of the beats. For the regular part without symmetry the values at \(\tau=50\) are \(0.0031\), \(8.5\cdot10^{-5}\), \(3.1\cdot10^{-5}\), \(6.2\cdot10^{-7}\), \(0.0011\). The coefficients of the computed \((\mathsf L_tS)^\sharp\) in the basis of \(N_0\) are the polynomials of Section 7; for the scaling direction, for example, \(2s+0.4s^2\) for \(iQ\) and \(1+0.4s\) for \(Q_1\), \(s=\tau-\tau_1\), \(\tau_1=4\). This is the mechanism of 7.1 and 7.2.

---

## 11. Limits of this audit

* Sections 1 to 4 were used as they stand. I read them, checked that they are used as stated, and went through the proofs of Lemma 1, Lemma 4 and Theorem C(b), because Section 5 uses these proofs. I give no verdict on Sections 1 to 4.
* [S1] and [S2] were checked only where Section 5 uses them (in detail [S1, Sections 2.4–2.7, 4, 5] and [S2, Sections 5, 6, 7.2]). The Spectral Property and [S2, Sections 1–4] were taken as given.
* Zenodo (HTTP 403) and OpenAlex (HTTP 429) refused the search, and MathSciNet is not open; so these were not searched. [BW] has no DOI, so I had no list of the papers that cite it from OpenCitations; zbMATH Open gave five.
* The papers that are named only in Section 9.2 or in finding 3 were read in abstract only.
