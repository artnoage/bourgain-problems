*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version of `NOTE-GIVEN-DATUM.md`, Sections 1.4, 2 and 5. The findings F1 to F4 and F6 are carried out in the published version; F5 is a remark which needs no change. The programs are in `checks/given-datum-audit-a`. sha256 of the original report: 6875e349d58622444b4458f1dce0c012f2dea8acec34ced2bd1151e0e777cf23.*

# Audit A of `NOTE-GIVEN-DATUM.md`: Section 2 (Lemma 2.1, Theorem 3), Section 5 (Theorem 2, Corollary 2), statements in Section 1.4

30 December 2026.

**Object.** The audited version of `NOTE-GIVEN-DATUM.md`, 97094 bytes, sha256 `c8d4eb3019274bd119eeab5fe74fbc34185a724e0270d40d37e5d0623ee15906` (checked). [B] is `NOTE-NLS-RANDOM-POTENTIAL.md`; I read its first version together with the list of corrections, which are made in the public version. Numbers (2.x), (D.x) are those of the object, numbers (4.x), (5.x), (6.x) those of [B].

**How it was done.** Two complete passes through 1.4, 2 and 5 with my own derivation of every line, and a third reading of the same sections at the end; new proofs of the facts taken from [B], Sections 4.1–4.4; a check of [B], Sections 5–7, wherever Section 5 leans on them; all conditions "\(m_0\) large" with explicit constants; numerical tests; a second derivation of the step which I consider most critical (Section 3). There are two earlier reports on this text, which its author had asked for and which are not published. I looked into them (verdicts and lists of corrections) only after my opinion was fixed in writing. They do not contradict it; their corrections to my part are already carried out in the audited version.

## 1. Verdicts

| Item | Verdict |
|---|---|
| Facts (2.4)–(2.9), quoted from [B], 4.1–4.4 | VALID |
| Lemma 2.1 (shift) | VALID |
| Theorem 3, (a)–(e) | VALID |
| Theorem 2 (Schrödinger equation) | VALID (given [B], Sections 2, 3, 5, 6) |
| Corollary 2, (a) and (b) | VALID (same basis) |
| **Sections 1.4, 2 and 5 as a whole** | **VALID** |

I found no error and no gap. No finding of Section 5 below is needed for correctness. One of them, F1, I recommend strongly: Theorem 2 should itself say that its initial function \(u^0\) depends on the potential.

## 2. Results of the check, in six groups of questions

### (a) The facts quoted from [B]

| Here | In [B] | Result of the comparison |
|---|---|---|
| numbers, boxes, \(\mathbf g_n\), \(W_k\), (2.2), (2.3) | 4.1, 4.3, 4.7 | identical (\(\vartheta=2^{-m_n}\) in (4.1); \(\mathbf g=p\) for \(\lvert\cdot\rvert^\circ\)) |
| (2.4) | (4.12) | identical |
| (2.5) and \(D_\sigma\to D_{\sigma+\delta}\) | (4.8), Lemma 4.2 | same hypotheses \(0<\delta\le1\), \(\sigma\ge0\), \(\sigma+3\delta\le1\), \([\![F]\!]\le c_2\delta^2\); the inclusion follows from Lemma 4.2, because \(\lvert X_F\rvert_{\sigma+2\delta}\le\frac4\delta[\![F]\!]_{\sigma+3\delta}\le c_1\delta\) |
| (2.6) | (4.7), second part | \(C=2c_s/s\); "\(Cu\le\delta\)" is exactly "\(c_su\le\frac12s\delta\)" |
| (2.7), (2.8) | Lemma 4.4(a), (b) | identical |
| (2.9) | (4.13) | identical |

The corrections to [B] (the items are those of its author's list; they are made in the public version of [B]) are respected: item 9 (quasi-norms of functions of \(t\)) in the sentence after (2.5), item 10 (\(2\chi_{n+1}\) in place of \(\chi\)) in Section 2.5, item 5 (sign of \(\psi_j\)) in Section 1.4, item 1 (\(C_2\) does not depend on \(m_0\)) in Section 5.

I proved all these facts again. The places where a hidden dependence on \(\Lambda\) or on \(l\) could enter are in order: in Lemma 4.1 the site of each inserted factor lies in the support of the monomial, so (4.2) may be used once per factor; in Lemma 4.4(b) the number of faces \(\#\operatorname{supp}l\) is cancelled by the lower bound \(\frac12|l|\) of the derivative along \(\operatorname{sgn}l\); the supremum over \(k\) stands inside the sum over \(l\), so expectations can be taken term by term.

### (b) Lemma 2.1 and the iteration with the moving centre

*Lemma 2.1.* For \(|m|=q\): \(q=0\) gives \(\rho^{-s}\); \(q=1\) gives \(\rho^{-s}\varkappa^s+e^{s\sigma}\le2\rho^{-s}e^{s\sigma}\); for \(q\ge2\) the terms \(m'=0\), \(|m'|=1\), \(|m'|\ge2\) give at most \(\rho^{-s}\varkappa^{2s}\), \(q\varkappa^{(q-1)s}e^{s\sigma}\le2\varkappa^se^{s\sigma q}\), \(2^q4^{-(q-2)}\rho^se^{s\sigma q}\le4\rho^se^{s\sigma q}\). \(\|c^{m-m'}f_{l,m}\|_n\le\varkappa^{|m-m'|}\|f_{l,m}\|_n\) holds in the parameter norm, because this is a Banach algebra norm; so the dependence of \(c\) on \(v\) costs nothing. The last assertion uses \(\varkappa^s+\rho^se^{s\sigma}\le\frac14+\frac14e^{0.1}<1\).

*Derivatives in \(v\).* The danger is that \(\mathsf x_n(v)\) moves by an amount of order one over \(B_0\), so that \(\partial_ve^{\mathrm il\cdot\mathsf x_n}\) is of size \(|l|/\tau_j\). (2.10) says that in the norm of generation \(n\) this costs exactly the factor \(g_{n,j}\), and this factor is contained in the weight \(\mathbf g_{n+1}(l)\) of the quasi-norm (\(g_{n+1}(l)^s\le\mathbf g_{n+1}(l)\)). The induction \(2^{m_n-m_{n+1}}g_{n,j}\le g_{n+1,j}\) is right, also at the generation in which \(g_{n,j}\) passes from \(>1\) to \(1\). So (2.14) holds with \(\varkappa_n=f_n^{1/s}\).

*Measurability.* On a box \(B_n\subset\mathbf G_{n-1}\) all of \(H_n\), \(\mathsf x_n\), \(\omega^{(n)}\) (as functions on the box) and the numbers \(r_n\), \(q_n\), \(x_l\), \(\mathbf 1_{\mathbf G_n}\) are determined by the box, i.e. known given \(\mathfrak F_n\). Given \(\mathfrak F_n\), \(v\) is uniformly distributed in \(B_n\). The only random decision in step \(n\) is the set \(\mathcal B(B_{n+1}(v))\), and this depends only on the function \(\omega^{(n)}\), which is fixed on \(B_n\), and on the centre of \(B_{n+1}(v)\), not on \(\mathsf x_n\). The shift \((\mathsf x_{n+1},c^{(n)})\) is computed after this decision, enters only \(H_{n+1}\), and is estimated by suprema over \(B_{n+1}\). So \(\mathbb P(l\in\mathcal B\mid\mathfrak F_n)\) is bounded by (2.7), (2.8) as in [B]. No independence and no martingale property is used besides this, and the shifts destroy nothing. What the shifts add to \(r_{n+1}\) is bounded for every \(v\in\mathbf G_n\), not only in the mean.

*Linear terms and frequencies.* \(N_n+Z\) is reproduced by \(\mathcal D_n\) up to a constant; this gives (2.11). The linear terms created by the shift of \(Q_n\), including those with \(l=0\), i.e. a change of the frequencies \(I_j^{-1}\sum_kc_k^{(n)}\partial_{y_j}\partial_{y_k}Q_n+\dots\), stay in \(R_{n+1}\) (second bracket in (2.15)) and enter \(\omega^{(n+2)}\) through \(\eta^{(n+1)}\). They are measured by \(r_{n+1}\), so (2.12) covers them, also their derivatives. Nothing is lost and nothing is counted twice.

*Convergence of the centres.* \(\sum_n\varkappa_n\le2^{-2.6m_0}\), \(z=\sum_nP_nc^{(n)}\), \(P_n\le1\).

### (c) Measure of the good set; the torus through the point

*Order of the quantifiers.* \(\theta^*(\cdot)\) is an input of the construction. The set \(\mathbf G\) is built afterwards and depends on it (already \(\omega^{(2)}\) depends on \(c^{(0)}\)). So the theorem says "for every datum there is a good set of \(v\)", and this is what is claimed and used. In Section 3 of the object \(\theta^*\) depends on \(v\), but as a function which is fixed in advance and satisfies (H4).

*Section 2.5* is correct: \(\mathbb P(l\in\mathcal B\mid\mathfrak F_n)\le8\cdot2^{m_n}\chi_{n+1}g_n(l)\); with (2.9) \(\mathbb E([\![X_1]\!]\mid\mathfrak F_n)\le8\cdot2^{-0.2375m_n}r_n\); then \(\mathbb E(r_{n+1}\mid\mathfrak F_n)\le2^{-0.11m_n}r_n+2^{-0.64m_n}\) on \(\mathbf G_n\), \(\epsilon_n\le2^{-0.43m_n-0.07m_0}\), and \(\mathbb P(\mathbf G)\ge1-2^{-0.07m_0}\). \(q_n\) never violates its condition, and \(\mathbf G_0=B_0\).

*Section 2.6.* (2.17) is an identity for every \(n\), not an approximation; with the uniform convergence of \(\mathbf K_n\) and \(\mathsf x_n\to\mathsf x^*\) it gives (b). The domains fit (\(\mathcal D_n(D_{\sigma_{n+1}})\subset D_{\sigma_{n+1}}\), \(\Phi_n(D_{\sigma_{n+1}})\subset D_{\sigma_n}\)). (2.18), the convergence of \(A^{(n)}(\cdot,0)\), \(B^{(n)}(\cdot,0)\) (a substitution with the deviations \((a(\theta,c),c+b(\theta,c))\), quasi-norm \(\le2f_n\)), the dynamics, (d), and the exactness \(\Psi_n^*\alpha_0=P_n\alpha_0+\beta_{z_n}+dS^{(n)}\) are correct. Invariance follows from (a). Injectivity is *not* asserted in Theorem 3; in Section 5 it comes from [B], 6.3 (rational independence of \(\omega\) and \(\mathbf q_{j,-\mathbf e_j}\ne0\)), and that argument does not use \(z=0\).

### (d) Constants

The order is: \(s,c_s,c_1,c_2,C\) → \(m_*\) → \(\Lambda,I,p\), \(m_0\ge m_*\) → \(\tau,v^0\) → \(H_0,\theta^*\) → \(\mathbf G\). Nothing is used before it is chosen. With the constants which the proofs in [B] give (\(c_s=6.643\), \(c_2=4.70\cdot10^{-4}\), \(C=2c_s/s=132.9\) in (2.6), \(C=7913\) in (2.5)) I checked every condition for all \(n\). They hold from the following \(m_0\) on:

| Condition | \(m_0\ge\) |
|---|---|
| \([\![X_2]\!]\le e^{-s\delta_nK_{n+1}}r_n\le2^{-0.27m_n}r_n\) | 33497 |
| \([\![E]\!]\le2^{-0.27m_n}r_n\) | 4762 |
| \(\frac8{\delta_n}2^{-0.27m_n}\le f_n\); factor of \(r_n\) in the conditional expectation | 1601 |
| (2.7) | 351 |
| \(2^{-0.64m_n}\)-term; induction for \(\epsilon_n\); \(q_{n+1}\) | 159; 150; 117 |
| all others | \(<80\) |

So \(m_*\) is absolute, and the number 33497 in Section 6, item 8, is confirmed. In Section 5 the order is \(K,c_0,p_{\max},M\) → \(R,\varsigma,C_2\) → \(\mu_0\) → \(\mu\) → \(m_0\) → boxes, \(n_i,\gamma_i\), \(\Xi\) → \(q'^0\) → \(\mathcal G(q'^0)\); \(N\) enters no constant. Exponents: \(2^{-0.07m_0}\le C|\mu|^{0.014}\) (so \(\frac1{100}\)); \((C2^{-0.2m_0})^{1/s}\le C2^{-2m_0}\le C|\mu|^{2/5}\); \(2^{-2.6m_0}\le C|\mu|^{0.52}\) (so \(\frac12\)); \(3\cdot2^{-5m_0}\le C|\mu|\).

### (e) Section 5

*Is Theorem 2 an honest statement on "initial data"?* It is a correct and precise statement, but on data which are prescribed in coordinates that depend on the equation. What is fixed before \(v\) is drawn is the sequence \(q'^0\). The function \(u^0=\sum_j\Xi_j(q'^0)\psi_j\) changes with \(v\) and \(\mu\), because \(\Xi\) and \(\psi_j\) do. For a function \(u^0\) which is fixed independently of \(V\) the theorem says nothing: its coordinates \(q'\) would depend on \(V\) and need not satisfy (1.5). The functions \(u^0\) of the theorem are prepared data: for large \(j\) their coefficient \(\langle\psi_j,u^0\rangle=q_j'^0+\xi_j(q'^0)\) is, by the first-order computation in [B], Section 1.3, item 3, typically dominated by the forced part \(\xi_j\). The text says this: Section 0 ("if the initial datum is given in the normal form coordinates"), Section 1.4 before the theorem ("depends on \(V,\mu,g,M\) only") and after Corollary 2 ("this law depends on \(V\) and \(\mu\)"), and in clear words Section 6, item 6 ("the initial function \(u^0\) is not independent of \(v\)", and that there is no theorem for given Fourier coefficients of \(u^0\)). But a reader of Theorem 2 alone does not find it in the theorem or directly after it. See F1.

*The proof.*

* (H1)–(H3) are those of [B], 5.1, with \(\mathsf e_j=j^2\), \(p_j=j\); (5.2) at \(y=0\) is \(I_j^{1/2}e^{-\mathrm i\theta_j}\), so the datum is \((\theta^0,0)\) in every box; \(\theta^*=\theta^0\) is constant, (H4) is trivial. The datum enters only through \(I_j\) and \(\theta^0\); \(\Xi^{(N)}\), \(m_0\), boxes, \(n_i,\gamma_i\) do not depend on it.
* (D.1), (D.2) are correct. \(|z|^\circ_{1/2}\le2^{-0.26m_0}\) gives (5.10) for the new \(g\).
* I went through the proof of Proposition 5.2 of [B]. (a)–(d) use only (5.10), the assertions on \(\mathbf K\), \(\omega\) contained in Theorem 3, and \(|z_j+B_j|\le1\); nowhere is \(z=0\) used. In (e) one gets \(2\pi(\varsigma I_jz_j+I_j)=2\pi\hat I_j\).
* Limit \(N\to\infty\): \(\hat I_j^{(N)}\) and \(\mathsf x^{*(N)}\) lie in compact sets, so a further subsequence converges; \(\mathbf q'^{(N)}\to\mathbf q'\) uniformly; hence \(\mathbf q'(\mathsf x)=q'^0\), and \(\mathbf q=\Xi(\mathbf q')\) at \(\mathsf x\) gives \(\mathcal K(\mathsf x)=u^0\). Lemma 6.1 of [B] is used correctly: it holds for every \(v\) and for the whole sequence of the \(N\), so \(\Xi\), and with it \(u^0\), is defined before one knows whether \(v\) is good.
* Uniqueness: Gronwall in \(L^2\) for the Duhamel formula, with the \(L^\infty\) bounds of both solutions. Correct; the class should be named more exactly (F3).
* Corollary 2: \(\mathcal Y_\mu\) is a Borel set. The decisions depend on \(q'^0\) through Borel functions, the numbers \(r_n,q_n\) are suprema over a box of functions which are continuous in \(v\) (so a countable dense set of \(v\) is sufficient), and there are finitely many boxes in every generation for given \(N\). Fubini and Markov give \(C|\mu|^{1/100-1/200}\). \(\mathbf m\) and \(\mathbb P\) are independent as required.
* Corollary 2(b): \(u=A^{1/2}w\) and \(g'(A|w|^2)=A\,\tilde g'(|w|^2)\) with the coefficients \(A^{p-2}g_p\), of modulus \(\le1\). The polynomial changes with \(i\); this is harmless, because \(C\) and \(\mu_0\) do not depend on \(g\), as Corollary 2(a) now says. \(\sum_iA_i^{1/200}<\infty\).

### (f) Numerical tests

See Section 4. In all tests the torus which the iteration constructs passes through the given point and carries the true solution.

## 3. Second derivation of the most critical step

The most critical step is the choice of the new centre and its influence on the estimate of the measure: (2.13), (2.14), the second bracket in (2.15), and the recursion for \(\epsilon_n\). In the text the centre is defined by the inverse flow, and its contribution appears as an inhomogeneous term \(2^{-0.64m_n}\). Here is a different argument. It uses only \(\Phi_n\), and shows that the contribution of the shift is quadratic, like \(E\).

Let \(B_{n+1}\subset B_n\subset\mathbf G_n\), \((a,b)=\Phi_n-\mathrm{id}\) on \(B_{n+1}\), and
\[ u_n=\tfrac8{\delta_n}[\![F_n]\!]_{n+1,\sigma_n}\le\tfrac8{\delta_n}3^s\chi_{n+1}^{-s}r_n\le f_n,\qquad\kappa_n=u_n^{1/s}\le\varkappa_n . \]
By (2.5) \(|(a,b)|_{n+1,\sigma_n-2\delta_n}\le u_n\). If \(u_n=0\), then \(F_n=0\) and \(c^{(n)}=0\); let \(u_n>0\).

**Claim A.** *There is exactly one pair \((\xi,c)\) of real families in \(C^1(B_{n+1})\) with \(\|\xi_j\|_{n+1},\|c_j\|_{n+1}\le\frac18\) for all \(j\) and \(\Phi_n(\mathsf x_n+\xi,c)=(\mathsf x_n,0)\). It satisfies \(\|\xi_j\|_{n+1},\|c_j\|_{n+1}\le\kappa_n\).*

*Proof.* The equation is \((\xi,c)=\mathcal T(\xi,c)\) with \(\mathcal T(\xi,c)=-(a,b)(\mathsf x_n+\xi,c)\). \(C^1(B_{n+1})\) with \(\|\cdot\|_{n+1}\) is a Banach algebra. By (2.10), as in the text, \(\|e^{\mathrm il\cdot\mathsf x_n}\|_{n+1}\le g_{n+1}(l)e^{|l|/8}\). Further \(\|e^{\mathrm il\cdot\xi}\|_{n+1}\le e^{|l|/8}\) and \(\|c^m\|_{n+1}\le1\). Let \(w\) be a component of \((a,b)\). Then
\[ \|w(\mathsf x_n+\xi,c)\|_{n+1}\le\sum_{l,m}\|w_{l,m}\|_{n+1}\,g_{n+1}(l)\,e^{|l|/4}\le\bigl(|(a,b)|_{n+1,1/4}\bigr)^{1/s}\le\kappa_n\le\tfrac18, \]
because \(\sum x_i\le(\sum x_i^s)^{1/s}\) and \(\frac14\le\sigma_n-2\delta_n\). So \(\mathcal T\) maps the ball of radius \(\frac18\) into the ball of radius \(\kappa_n\), and real pairs to real pairs. For two pairs of the ball with the distance \(d\)
\[ \|e^{\mathrm il\cdot\xi}c^m-e^{\mathrm il\cdot\xi'}c'^m\|_{n+1}\le\bigl(|l|+|m|8^{-(|m|-1)}\bigr)e^{|l|/8}d\le(|l|+1)e^{|l|/8}d\le2e^{3|l|/8}d, \]
since \(x+1\le2e^{x/4}\). Hence the distance of the images is at most \(2\bigl(|(a,b)|_{n+1,1/2}\bigr)^{1/s}d\le2\kappa_nd\le\frac12d\), as \(\frac12\le\sigma_n-2\delta_n\). The contraction principle proves the claim. ∎

The pair \((\mathsf x_{n+1}-\mathsf x_n,c^{(n)})\) of (2.13) is a solution in this ball by (2.14), so it is this pair. This confirms (2.13), (2.14) without the inverse flow, and it gives the bound \(\|c_j^{(n)}\|_{n+1}^s\le u_n\), which is homogeneous in \(r_n\).

**Claim B.** *For \(m_0\) large, on \(\mathbf G_n\)*
\[ r_{n+1}\le2\rho_n^{-s}\bigl([\![X]\!]_{n+1,\sigma_{n+1}}+2\cdot2^{-0.27m_n}r_n\bigr). \]

*Proof.* Apply Lemma 2.1 with \(\varkappa=\kappa_n\le\varkappa_n\le\rho_n\). As \(\rho_n^{-s}\kappa_n^s\le\rho_n^{-s}\varkappa_n^s\le2^{0.5-0.14m_n}\le1\), the factor \(2\kappa_n^s+\rho_n^{-s}\kappa_n^{2s}\) is at most \(3u_n\). So the terms of degree \(\le1\) which the shift creates from the part of degree \(\ge2\) of \(Q_n+E\) are at most
\[ 3u_n\bigl(q_n+2^{-0.27m_n}r_n\bigr)\le6\cdot2^{-0.4m_n}\cdot\tfrac8{\delta_n}3^s2^{0.12375m_n+0.1}\,r_n\le2^{-0.27m_n}r_n . \]
The rest is the first bracket of (2.15), and \(2\rho_n^{-s}\ge1\). ∎

*Consequence.* This is (4.19) of [B] up to factors 2. With \([\![X_2]\!]\le2^{-0.27m_n}r_n\) and the bound for \(\mathbb E([\![X_1]\!]\mid\mathfrak F_n)\)
\[ \mathbb E(r_{n+1}\mid\mathfrak F_n)\le2\rho_n^{-s}\bigl(8\cdot2^{-0.2375m_n}+3\cdot2^{-0.27m_n}\bigr)r_n\le2^{-0.11m_n}r_n\quad\text{on }\mathbf G_n, \]
so \(\epsilon_{n+1}\le2^{-0.11m_n}\epsilon_n\), and \(\epsilon_n\le2^{-0.43m_n-0.07m_0}\) follows as in [B], 4.6, without an inhomogeneous term. The new conditions hold for \(m_0\ge1800\) (script c7). So the moving centre costs no measure: the exceptional set is estimated by the same number as for prescribed actions, and the proof in Section 2.5 is confirmed by an independent route.

## 4. Numerical tests

They are no proof. The thresholds \(\rho_n,\chi_n\) were replaced by practical ones; the algebra is literally that of (2.10)–(2.18). \(\mathbf K(\mathsf x^*+t\omega)\) was compared with a direct integration of the equations (2.1) of \(H_0\) from \((\theta^*,0)\).

| Test | Result |
|---|---|
| Lemma 2.1, (2.6), (2.14), random series | quotients left/right at most 0.50, 0.89, 0.25, 1.00 (the four parts of Lemma 2.1); 0.0007; 1.00. No violation |
| One site, \(H_0/I=\omega y+\frac a2y^2+\varepsilon\cos\theta+\varepsilon by\cos(2\theta+1)\), five cases, exactly solvable | \(z\) equals the action \(\frac1{2\pi}\oint y\,d\theta\) of the level curve through \((\theta^*,0)\) and \(\omega\) its exact frequency, both up to \(3\cdot10^{-14}\) or better |
| Three sites, degree 3 in \(y\), \(\varepsilon=10^{-3}\), \(I=(1,0.4,0.15)\), three cases, \(t\le2000\) | error in \(\theta\) at most \(3.1\cdot10^{-11}\), in \(y\) at most \(3.9\cdot10^{-13}\); \(\lvert z\rvert=1.0\cdot10^{-3}\), \(7.6\cdot10^{-3}\), \(6.2\cdot10^{-4}\) |
| Three sites, near resonance \(\omega_1-\omega_2=0.004\), \(\varepsilon=10^{-5}\), terms postponed in up to 7 steps, two cases, \(t\le4000\) | error in \(\theta\) at most \(9.2\cdot10^{-12}\), in \(y\) at most \(1.6\cdot10^{-12}\); \(\lvert z\rvert=2.0\cdot10^{-5}\), \(1.7\cdot10^{-5}\) |
| Four sites, degree 2 in \(y\), \(\varepsilon=2\cdot10^{-4}\), two cases, \(t\le2000\) | error in \(\theta\) at most \(5.9\cdot10^{-12}\), in \(y\) at most \(2.1\cdot10^{-13}\); \(\lvert z\rvert=2.8\cdot10^{-4}\), \(2.8\cdot10^{-3}\) |
| Six sites, degree 2 in \(y\), \(\varepsilon=10^{-5}\), \(t\le1000\) | error in \(\theta\) \(1.8\cdot10^{-12}\), in \(y\) \(6.8\cdot10^{-17}\); \(\lvert z\rvert=2.9\cdot10^{-5}\) |
| Claim A of Section 3: three sites, degree 2 in \(y\), \(\varepsilon=10^{-3}\), three cases, steps \(n=0,1,2\) | the iterates of the contraction \(\mathcal T\) converge to the pair of (2.13) up to \(2\cdot10^{-15}\); the terms of degree \(\le1\) which the shift creates from \(Q_n\) are smaller than those of \(E\) in all nine steps |
| Three sites, one fixed perturbation and point, 120 random \(v\in[0,1]^3\), \(\varepsilon=10^{-5}\) | torus through the point found in 120 of 120 cases (error \(<10^{-7}\), \(t\le1000\)); \(\lvert z\rvert\) between \(4\cdot10^{-6}\) and \(6\cdot10^{-3}\) |
| Schrödinger equation truncated to 4 modes, \(\mu=10^{-3}\), coordinates (5.2) (here \(\Xi^{(N)}=\mathrm{id}\)) | \(\lvert\mathbf q'(\mathsf x^*)-q'^0\rvert\le5\cdot10^{-16}\); relative error of the orbit for \(t\le600\): \(1.7\cdot10^{-5}\), \(4\cdot10^{-9}\), \(1.4\cdot10^{-10}\) if the terms up to degree 1, 2, 3 in \(y\) are kept; action integrals \(=\hat I_j\) of (D.1) up to \(2\cdot10^{-16}\) (relative) |

In the runs with 3, 4 and 6 sites \(\mathbf K(\mathsf x^*)=(\theta^*,0)\) holds up to \(2\cdot10^{-15}\) in \(\theta\) and \(3\cdot10^{-17}\) in \(y\), and the action integrals over the basic cycles agree with \(2\pi I_jz_j\) (assertion (e)) up to \(10^{-17}\).

*Control.* With \(c^{(n)}=0\) (the scheme of [B], prescribed actions) the torus misses the given point, in each of the seven runs with 3 and 4 sites, by \(|z|\) up to a relative difference of about \(10^{-3}\), as it must.

*Attempts to break the statements by hand.* \(H_0\) independent of \(\theta\) (then \(z=0\)); \(R_0=\varepsilon Iy\cos\theta\) (then \(\{y=0\}\) is invariant and \(z=0\)); \(R_0=\varepsilon I\cos\theta\), \(Q_0=0\) (then \(z=\frac\varepsilon\omega\cos\theta^*\); the bound \(|z|\le2^{-2.6m_0}\) fails only where \(|\omega|\lesssim2^{-2.4m_0}\), a set of probability about \(2^{-1.4m_0}\ll2^{-0.07m_0}\)); very small \(\tau_j\) with large \(\partial_{v_j}\theta_j^*\); equal frequencies \(\mathsf e_j=\mathsf e_k\). All are consistent with Theorem 3.

## 5. Findings

None of them is an error. "Serious" would mean that a statement or a proof is affected; no finding is of this kind.

**F1. Section 1.4, after Theorem 2 (clarity, strongly recommended).** The theorem speaks of "the solution with the initial value \(u^0\)" for all \(v\) in a good set. That \(u^0\) is a different function for different \(v\) follows from the lines before the theorem, but it is said in clear words only in Section 6, item 6. Add directly after Theorem 2 (or write \(u^0_v\) in the theorem and add the first two sentences):

> "What is fixed before \(v\) is drawn is the sequence \(q'^0\), not the function \(u^0\). The map \(\Xi\) and the functions \(\psi_j\) depend on \(V=V_v\) and on \(\mu\), hence so does \(u^0=\sum_j\Xi_j(q'^0)\psi_j\). The theorem is no statement on a function \(u^0\) which is given independently of the potential; see Section 6, item 6. The numbers \(\hat I_j\) depend on \(v\), \(\mu\) and \(q'^0\)."

In Section 0, first paragraph, "Here we prescribe *the initial datum* and not the actions." should become "Here we prescribe *the initial datum* (for the Schrödinger equation: its normal form coordinates) and not the actions."

**F2. Section 2.1, (2.6) (cosmetic).** \(w\) is not introduced. New: "… then for every family \(w\) of series with numerical coefficients (Lemma 4.1)".

**F3. Section 1.4, sentence after Theorem 2, and Section 5, end of "The limit \(N\to\infty\)" (clarity).** "Solution" is not defined for the comparison functions. New: "Here "the solution" is the only one in the class of all \(u\in C(\mathbb R;L^2(0,\pi))\) which are bounded on \([-T,T]\times(0,\pi)\) for every \(T\) and satisfy (1.3) in the integrated form \(u(t)=e^{-\mathrm itL}u^0-\mathrm i\mu\int_0^te^{-\mathrm i(t-t')L}g'(|u|^2)u\,dt'\), \(L=-\partial_x^2+V\) with Dirichlet conditions." The proof by Gronwall's lemma is valid in this class.

**F4. Section 2.3, Remark 2, last sentence (cosmetic).** "may vary by an amount of order \(1\)": under (H4) the variation of \(\theta_j^*\) over \(B_0\) is at most \(\max_i\tau_i/(8\tau_j)\). It is at most of order 1 if the \(\tau_i\) are comparable, but it can be larger if \(\tau_j\) is much smaller than other \(\tau_i\). The proof allows this. New: "… may vary by an amount of order \(1\), and by more if \(\tau_j\) is much smaller than other \(\tau_i\), when \(v\) varies in \(B_0\)."

**F5. Section 2.5 (remark, no change needed).** The inhomogeneous term \(2^{-0.64m_n}\) is correct but not necessary, see Section 3 above. If the authors want to shorten the text, they can use \(\|c_j^{(n)}\|_{n+1}^s\le\frac8{\delta_n}[\![F_n]\!]_{n+1,\sigma_n}\) in place of \(\varkappa_n^s\) and then quote [B], 4.6.

**F6. Section 2.3, (e) (optional remark).** (e) with \(\gamma=\gamma_j\) shows \(z_j=(2\pi I_j)^{-1}\oint_{\gamma_j}\mathbf K^*\alpha_0\). So \(z\) is determined by the torus, although \(B\) is not normalised to mean value zero. One sentence would help the reader of (D.1).

## 6. What I did not check

* Sections 3, 4, 6 and 7 of the object were only read (Section 6, items 6 and 8, were compared with my part). No opinion on them is implied.
* From [B] I proved again Sections 4.1–4.4 and followed 5.1, 5.2, 6.1–6.4 and 7 as far as they are used. The normal form (Proposition 3.3) and Section 2 of [B] were taken as stated. [A] is not used in my part.
* The literature and the claims of novelty.
* The numerical tests are far from the regime \(m_0\ge33497\) of the theorem. They test the algebra, not the estimates.

## 7. Programs

In `checks/given-datum-audit-a`: c1 (constants), c2 (random tests of the lemmas), c3, c3b (iteration, 3 to 6 sites; outputs `final_c3b_*.txt`), c4 (truncated Schrödinger equation), c5, c7 (second derivation), c6, c6b (random \(v\)), c8 (exactly solvable case).
