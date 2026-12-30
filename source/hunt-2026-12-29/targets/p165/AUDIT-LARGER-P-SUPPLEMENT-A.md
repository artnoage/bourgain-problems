*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is a working text that contained `RESULT-LARGER-P-SUPPLEMENT.md` as a part (Theorems J' and K', and what is said about them outside the proofs). F1 to F3 are carried out in the published version; F4 needs no change. sha256 of the original report: cf81444f87d6c551b21fd3a33cbb9d07b21b4fa971d7805e813570e9a749ac37.*

# Audit A of `RESULT-LARGER-P-SUPPLEMENT.md`: Theorems J' and K'

30 December 2026.

Object: version 10 of the working text of 30 December 2026, 217776 bytes, sha256 `c6fba079c6fdf59ae69a0f3880eeaee33b4f4252d347069d737a6ed9bcc56510` (checked). It contained the later files `RESULT-LARGER-P.md` and `RESULT-LARGER-P-SUPPLEMENT.md` in one. Section numbers and line numbers (l. ...) refer to it: Section 0, the end of Section 7, Section 8 and Section 9 are, for Theorems J' and K', now Sections S0, S1, S3 and S4. [V3] = version 3 of `RESULT.md`, sha256 `7397016b...` (agrees with the hash in the object).

My part: Theorems J' and K' (statements and remarks in Section 0, proofs at the end of Section 7, what the header, idea (5), Sections 8 and 9 say about them). Theorems A' to I' are taken as given; I checked only that they are used with the correct hypotheses. I did not open the reports of other auditors.

---

## 1. Verdict

| Item | Place in version 10 | Verdict |
|---|---|---|
| Definition of invariant solutions, (0.11), (0.13) | l. 123-125, 137-141 | **VALID** (signs, factors, convergence) |
| Step 1: Galerkin system (7.11), invariance of $m_{L,K}$, (7.12) | l. 665-672 | **VALID** |
| Lemma 11 (for J') | l. 676-688 | **VALID** |
| Proposition 12, (7.15) | l. 692-781 | **VALID** |
| Step 4, (7.23) and its consequence | l. 783-787 | **VALID** |
| Step 5, existence | l. 789-791 | **VALID** |
| (J1) | l. 127, 793-798 | **VALID** |
| (J2), (0.12) | l. 129-131, 800 | **VALID** |
| (J3) | l. 133, 802-804 | **VALID** |
| **Theorem J'** | | **VALID** |
| Galerkin system (7.25), Lemma 11 for K' | l. 806-812 | **VALID** |
| Comparison (7.26) | l. 814-831 | **VALID** |
| (K1) | l. 143, 833 | **VALID** |
| (K2) | l. 145, 835 | **VALID** |
| **Theorem K'** | | **VALID** |
| Sentences on J', K' in the header, idea (5), Sections 0, 8, 9 | l. 3-10, 135, 147, 173, 891-893, 905 | **VALID** (cosmetic remarks F1 to F3, Section 2) |
| **My part as a whole** | | **VALID** |

I found no gap and no error in the mathematics. The remarks of Section 2 are cosmetic; the theorems and proofs do not depend on them. The proofs of J' and K' were read line by line three times; the third reading, after the first version of this report, gave no new finding.

Version: the verdict refers to version 10. See Section 8 for the comparison with a later version.

---

## 2. Findings

None of the following affects a statement or a proof.

**F1 (cosmetic; l. 129 and l. 135).** In (J2) $c$ may depend on $T$. The paragraph after (J3) then uses "$\varkappa(L)\ge L^{-c}$" for limits on the whole time axis, without saying which $T$. This is harmless, because the proof gives a $c$ that does *not* depend on $T$: only $X_0$ and $C$ in Proposition 12 depend on $T$, while $c_1$ can be fixed as $\frac1{100}$ (errors: $X^{-1/20}+3X^{-1/8}+2CX^{-1}+4\mathsf q$; the condition $T\varkappa^{-1}X^{-1/3}\le X^{-1/4}$ holds for $\varkappa\ge X^{-1/100}$, $X\ge X_0(T)$). So $c_2=\frac14c_1\eta$ and $c=\min(c_2,\frac\eta8)$ are independent of $T$.
Suggested text in (J2): "There are $c>0$, depending only on $p,\mathsf k$ and the constants in (0.1), and $C'$, depending also on $T$, such that ...". (In Proposition 12: "There are $c_1\in(0,\frac1{100}]$, depending only on $p,\mathsf k$, and $X_0,C$, depending only on $p,\mathsf k,T$".)

**F2 (cosmetic; l. 7, 10).** The header lists what is used from [V3] outside Section 1, but not the uses in the proof of J': the proof of [V3] Lemma 0 in Step 1, (Q3) in Lemma 11, (Q4) in Step 6. They are cited where they are used. In the same way l. 10 says that I' to L' are independent of Sections 2 to 6, while the example "$2\le p\le6$" in (J3) rests on Theorem F' (Sections 3 to 6). (Both are already corrected in a later version of the working text, see Section 8.)

**F3 (cosmetic; l. 905).** "uniqueness of the Gibbs measure for a damped stochastic wave equation in two dimensions (L. Tolomeo ...)": the abstract claims uniqueness of the invariant measure "which belongs to a fairly large class of probability measures". One could add "in a large class of measures".

**F4 (remark, no change needed; l. 127, 143).** The kernels $\mathsf K^\varkappa_L$, $\mathsf K^\varrho$ are determined only up to null sets of $\mu_L$, $\mu$, and the semigroup is a semigroup on $L^\infty(\mu)$. The statements are formulated so that this causes no problem.

---

## 3. Line-by-line verification

### 3.1 Definition of invariant solutions

* *Normalisation.* In [V3] (l. 14-15) the real and imaginary parts of the coefficients $g_n$ have variance 1. So $g_L$ has the formal density $\exp(-\frac12\int(|\varphi|^2+|\varphi_x|^2))$ and $\mu_L=Z^{-1}e^{-\mathsf F}$ with $\mathsf F(v)=\int(\frac12|v|^2+\frac12|v_x|^2+\frac1{p+1}|v|^{p+1})$. For the real inner product the gradient is $v-v_{xx}+|v|^{p-1}v$ without a factor 2.
* *Factor of the noise.* For a white noise with $\mathrm{Var}\,W_t[g]=t\|g\|^2$ and the real inner product, $dV=-\varkappa\mathsf A\nabla\mathsf F\,dt+\sqrt{2\varkappa}\,\mathsf A^{1/2}dW$ has the generator $\varkappa\,(\mathrm{Tr}\,\mathsf AD^2-\langle\mathsf A\nabla\mathsf F,D\rangle)$, which annihilates $e^{-\mathsf F}dv$. $\mathsf A$ must stand in both terms, and it does.
* *Hamiltonian part.* $iu_{xx}-i|u|^{p-1}u=-i\nabla\mathsf F(u)+iu$; it is divergence free and orthogonal to $\nabla\mathsf F$ (gauge invariance).
* *Weak form (0.11).* $\langle iu_{xx},\psi\rangle=\langle u,-i\psi_{xx}\rangle$, $\langle-i|u|^{p-1}u,\psi\rangle=\langle|u|^{p-1}u,i\psi\rangle$, $\langle-\varkappa\mathsf A(u-u_{xx}+|u|^{p-1}u),\psi\rangle=\langle u,-\varkappa\mathsf A(1-\partial_x^2)\psi\rangle+\langle|u|^{p-1}u,-\varkappa\mathsf A\psi\rangle$, noise $\sqrt{2\varkappa}W_t[\mathsf A^{1/2}\psi]$. Correct. $\psi$ and $i\psi$ together give the complex equation.
* *(0.13).* With $\mathsf B=\varrho\mathsf A\varrho$ in the drift and $\sqrt2\varrho\mathsf A^{1/2}$ in the noise ($\varrho$ real): $\langle\varrho\mathsf A\varrho(1-\partial_x^2)u,\psi\rangle=\langle u,(1-\partial_x^2)\varrho\mathsf A(\varrho\psi)\rangle$. Correct.
* *Convergence.* $\mathsf A\psi$, $\mathsf A_1\psi$, $\mathsf A(\varrho\psi)$ and derivatives decay exponentially, $\mathbb E|u(t,x)|^r\le C_r$; so the integrals converge absolutely, almost surely. The extension to Schwartz functions is correct ($L^1(\mathbb P)$ for the drift, $L^2(\mathbb P)$ for the noise).
* *White noise with respect to a filtration.* Real linearity and "each $W[g]$ is an $(\mathcal F_t)$-Brownian motion with variance $t\|g\|^2$" give, by the conditional characteristic function, that all increments after time $s$ are jointly Gaussian and independent of $\mathcal F_s$. So $W$ is a cylindrical Brownian motion, as Girsanov's theorem requires.

The invariance identity was also tested numerically with drift and noise typed in directly from (7.11) and (7.25): Section 6, test 1.

### 3.2 Step 1

* Drift locally Lipschitz ($p\ge2$; $f_p$ is $C^1$). $\mathscr L\mathsf F\le C_{K,L}(1+\mathsf F)$, because the first term is $\le0$ and $D^2\mathsf F$ is bounded by $C(1+|v|^{p-1})$ on the finite dimensional space. Khasminskii's test gives global solutions. The same for (7.25) with $\mathsf B_K=\Pi\varrho_L\mathsf A\varrho_L\Pi$, which may be degenerate.
* Invariance: for $\mathsf F_j$ the coefficients are smooth with bounded derivatives of order $\ge1$ and the diffusion matrix is constant; so $U(t,v_0)=\mathbb E\Phi(V(t))$ is $C^{1,2}$ with bounded derivatives in $v_0$ by differentiating the flow, *without* ellipticity. (Functions $\mathsf V_j$ as required exist, e.g. smooth functions of $|z|^2$.) Integration by parts is justified by $e^{-\mathsf F_j}\le e^{-\frac12\|v\|^2}$. $\int\langle-i\nabla\mathsf F_j+iv,\nabla U\rangle e^{-\mathsf F_j}=0$ holds, because the field is divergence free and orthogonal to $\nabla\mathsf F_j$, also for the regularised $\mathsf V_j(|z|)$. The passage $j\to\infty$ is dominated convergence plus stability of the flow up to exit times.
* (7.12): for fixed $L$, $\rho_K\to\rho_\infty$ almost surely, $0<\rho_K\le1$, so the densities converge in $L^1(g_L)$. Correct.

### 3.3 Lemma 11

* Moments: $\|P_My(t,x)\|_r+M^{-1}\|\partial_x\cdot\|_r+M^{-2}\|\partial_x^2\cdot\|_r\le CM^{-1/2}$: linear functionals of a measure $e^{-V}\times$Gaussian with $V$ even and convex; the Brascamp-Lieb inequality (BS Lemma 3.9, read) applies to $m_{L,K}$; Fatou and the weak limits give $\mu_L$ and $\mu$.
* Drift: $M^2\cdot M^{-1/2}$ from the dispersion, $O(1)$ from the other terms, so $\le CM^{3/2}$. The operator $\Pi$ in the nonlinear term is not bounded pointwise; the text uses translation invariance of $m_{L,K}$ and M. Riesz' theorem on $\mathbb T_L$, uniformly in $K,L$. Correct (only the one-time law must be translation invariant, so this works for (7.25) as well).
* Noise: variance $CM^{1-2\mathsf k}\le CM^{-1}$.
* (7.14), then Kolmogorov: exponents $\frac14$ in $t$ and $\frac12$ in $x$, loss to $\frac15$; for the $P_M$ bounds interpolation with $\theta=\frac\epsilon8$ gives $\mathbb E\sup|P_My|^r\le CM^{(-\frac12+\frac\epsilon4)r}$, better than what is written.
* Summation: $\sum_j\langle j\rangle^{-r}\le CX$, and $X^{1-\epsilon r}\le X^{-1}$ for $r\ge\frac2\epsilon$. All constants are independent of $\varkappa\le1$, $L$, $K$.
* The continuity of $P_My$ and the equality with the Kolmogorov version follow from the polynomial growth of $y$, which is proved first. Correct order.

### 3.4 Proposition 12

*(a), (b).* $\partial_t\varpi=-\mathsf v|\partial_x\varpi|$: correct sign ($\mathsf f'=-\mathsf v$). (b2), (b3) by inspection of $\chi$ near $z=1,2,3$. (b4): $g^{1/m}$ is Lipschitz with constant $C/\ell$ also at the point where $\chi$ vanishes ($\chi\approx(3-z)^{m+1}$, so $(\chi^{1/m})'\approx(3-z)^{1/m}\to0$). Then $g(x)^{1/2}\le C(g(y)^{1/2}+(|x-y|/\ell)^{m/2})$, Schur for the first part, and $(\lambda\ell)^{-m/2}\le X^{-100}$ for the second one. The hypothesis $|f|\le\mathsf B\langle x\rangle^{m/4}$ is satisfied everywhere it is used, because $m\ge8p$.

*(c) Support and adaptedness of $h$.* $\eta\,\Xi$ is supported in $|x|\le\frac X2+2\ell<X<\pi L$; $h(t)$ is a function of $u(t),\zeta(t),v(t)$ and $1_{\{t<\mathcal T\}}$, hence progressively measurable. Local Lipschitz continuity of $v\mapsto\Pi(\eta\,\Xi)$ needs that $b$ is locally Lipschitz; this is where $p\ge2$ enters ($|z|^{p-3}z^2$ is locally Lipschitz for $p\ge2$).

*$\mathcal T$ is a stopping time.* The conditions are monotone in $t$, so $\{\mathcal T<t\}$ is a countable union of events of $\mathcal F_s$, $s<t$; right-continuity of the filtration gives the claim. The conditions hold at $t=\mathcal T$, because all quantities are suprema over $[0,t]$ of continuous functions; $v^0$ is bounded on $[0,\mathcal T)$, so its life time is $>\mathcal T$. $\mathsf N_t(v^0)$ is continuous in $t$: the only critical part is the Hoelder quotient with exponent $\frac15$ near the diagonal, and $v^0$ is $C^{1/4}$ in $t$ in a finite dimensional space. Correct.

*(7.19).* $Q_M\Pi=Q_M$ for $M\le N_0\ll K$, so the noise cancels exactly in the equation for $Q_Mw$, and $w_M$ is $C^1$ in $t$. $\mathsf e_M$ is negligible on $[-X,X]$. The formula was also tested numerically (Section 6, test 2).

*(d), (7.20).* For $M'\ge16M$: $f_{M'}$ has frequencies $\ge\frac{M'}2$, $P_{\le M'/16}\mathsf c$ has frequencies $\le\frac98\frac{M'}{16}$, and $\frac{M'}2-\frac9{128}M'=\frac{55}{128}M'>\frac9{128}M'\ge\frac98M$. So only $P_{>M'/16}\mathsf c$ contributes, with the gain $M'^{-1/2+\epsilon}$. For the pieces $M'>N_0$, which are *not* controlled by the energy estimate, one has the size $X^{1/2}M'^{-1/2+\epsilon}$ from (7.18) and the second gain $M'^{-1/2+\epsilon}$; total $X^{1/2}N_0^{-1+2\epsilon}\Upsilon\le X^{-1/2+3\varsigma}\le X^{-1/3}$. This is the decisive power counting: the regularity $\frac12-$ of $u,v$ and of $b$ together give almost one power of $N_0\approx X^{1-2\varsigma}$ against $X^{1/2}$. Correct.

*(e) Low piece.* $-ib\bar w_{N_1}+i\eta b_\flat\bar w_{N_1}=-i((1-\eta)b+\eta(b-b_\flat))\bar w_{N_1}$. The first part lives in $|x|-\mathsf f\ge\ell$ and is absorbed by the transport term, since $\varpi\le C\ell|\partial_x\varpi|$ there and $\Upsilon\ell\ll\mathsf v$; the second one has the factor $\Upsilon N_1^{-1/2+\epsilon}$. The friction term is treated in the same way. No term of size $\|b\|_\infty s_{N_1}^2$ remains.

*(f) The rest of $b\bar w$ is not resonant.* For $M\ge2N_1$ the identity (7.21) is correct (derived by hand, tested numerically). The size of the errors: $|\partial_tb_\sharp|\le\Upsilon M^{4/5}$ and $|\partial_xb_\sharp|\le\Upsilon M^{1/2+\epsilon}$, against $\mathsf I\approx M^{-2}$. The terms $\Upsilon\mathsf vM^{-2}q_M^2$ and $\Upsilon M^{-1}q_M^2$ are absorbed. A second derivation is in Section 4.

*Commutators of the cut-offs.* $[Q_M,\eta]$ gives $(M\ell)^{-1}$; $[Q_M,\eta b_\flat]$ is covered by (7.20), also for the function $P_{\le4N_1}w$, which is needed because the control contains $P_{\le4N_1}w$ and not $w$. The control also acts on the pieces $2N_1\le M\le8N_1$; these terms $i\eta b_\flat\bar g_M$ are not small, but not resonant, and are treated together with $b\bar w_M$. Correct.

*(g) No exponential loss up to a fixed $T$.* All terms on the right side are $C\mathcal S+X^{-1/2}$ with $C=C(p,\mathsf k)$. The sum over the $\approx\log X$ pieces is paid by $\Upsilon N_1^{-1/5}\log X\le1$. So $\mathcal S\le e^{CT}\cdot CX^{-1/2}$ for every fixed $T$, for every $p\ge2$. The dependence on $p$ is only in $\Upsilon=X^{C_0\epsilon}$, with $\epsilon$ chosen after $C_0$. So there is no factor $\exp(\int|b|)$, and the claim "$X^{-1/4}$ up to time $T$ for every $p\ge2$" is right. Bound of $v-u$: $M^{1/2}s_M\le X^{\frac1{16}-\frac14}$ for $M\le X^{1/8}$ and $X^{-\frac1{16}+}$ from (7.18) above; both are $\ll X^{-1/20}$.

*Size of $h$.* $\|h\|_{L^2}^2\le\frac C\varkappa\sum_{j\le\mathsf k}\|\partial_x^j(\eta\,\Xi)\|^2\le\varkappa^{-1}\Upsilon X^{2\mathsf k\varsigma-\frac12}$ with $2\mathsf k\varsigma=\frac1{100}$. The bound holds almost surely for all $t<\mathcal T$ by construction, so there is no circularity: $h$ is small as long as it is switched on.

*(h) Girsanov.* $\int_0^T\|h\|^2dt\le X^{-1/4}$ is a deterministic bound, so the density is a martingale. $\widetilde W=W_L+\int h$ is a white noise under $\mathbb Q$ with respect to $(\mathcal F_t)$, hence independent of $\mathcal F_0\ni(Y,\varphi_L)$, and $\mathbb Q=\mathbb P$ on $\mathcal F_0$. The relative entropy is $H(\mathbb P|\mathbb Q)=\mathbb E_{\mathbb P}\log\frac{d\mathbb P}{d\mathbb Q}=\frac12\mathbb E_{\mathbb P}\int\|h\|^2$ (right direction, right measure); Pinsker: $\|\mathbb P-\mathbb Q\|_{TV}\le\frac12X^{-1/8}$ for the normalisation $\sup_G|\cdot|$.

*Return from the changed measure.* The bound for $\mathsf N_T(v)$ is proved under $\mathbb Q$ by Lemma 11 (ii) (under $\mathbb Q$ $v$ is the uncontrolled Galerkin solution with an initial law close to $m_{L,K}$) and carried to $\mathbb P$ by the total variation bound. The strict inequality $\mathsf N_T(v)\le\frac12X^\epsilon$ and the continuity of $\mathsf N_t$ exclude $\mathcal T<T$. Correct. Total: $X^{-1/20}+3X^{-1/8}+2CX^{-1}+4\mathsf q$.

### 3.5 Steps 4 to 7

* *Step 4.* $\tilde w=v-\Pi u_L$ satisfies an equation without noise; the Gronwall constant depends on $B$, $T$, not on $K$; $\sup_t\|(1-\Pi_K)u_L(t)\|_{L^2}\to0$ by compactness of the path; interpolation with $C^{1/4}$. So (7.23) and pathwise uniqueness for fixed $L$. $\mathsf g_K$ is one fixed function on $C(\mathbb T_L)$; its $L^1(\mu_L)$-limit is the conditional expectation for every invariant solution.
* *Step 5.* Tightness from Lemma 11 (Morrey in $x$ from the $P_M$ bounds, $\frac15$ in $t$, growth $\langle x\rangle$). The noise is carried along as a pair of Brownian sheets, so that the limit is again a white noise; independence of the increments of $\mathsf W_n$ after $t$ from the past of $(v_n,\mathsf W_n)$ passes to the limit; the augmentation is harmless. Nonlinear term: locally uniform convergence on $|x|\le r$, uniform tails $Ce^{-cr}$ in $L^1(\mathbb P)$. $\Pi_{K_n}$ is moved to the test function with the error $L_n^{1/2}K_n^{-2}\to0$. Noise term: isometry plus convergence for step functions. $\mathrm{Law}(u(t))=\mu_L$ from (7.12) and $\mu_{L_n}\to\mu$. Correct.
* *Step 6.* With $\eta\le1$ (allowed: (0.1) becomes weaker for smaller $\eta$), $X=L^{\eta/4}$, $K\ge L^2$: $L\ge X^2$, $L^{-\eta}+L^{-1}\le X^{-2}$, $\mathsf q\le CL^{-\eta}+2L^{-1}$. $\varphi_L$ is added as a function of $u(0)$ and an independent variable; so $W$ remains a white noise. The functions $\mathsf g_L$ depend on $L$, $K(L)$ and the coupling kernel, not on the solution. Testing with $Y=Y'(u(0))$ gives the law of $(u(0),u)$; testing with all $\mathcal F_0$-measurable $Y$ gives $\mathbb E[\Phi_2(u)|\mathcal F_0]=\mathbb E[\Phi_2(u)|u(0)]$. The regular conditional law on the Polish space $C([0,\infty)\times\mathbb R)$ is the kernel. Applied to $u(t_0+\cdot)$ with $\mathcal F_{t_0}$ this gives stationarity and the Markov property with respect to $(\mathcal F_t)$.
* *(J2).* The conditional law of $u$ given $(u(0),\varphi_L)$ is $\mathsf K^\varkappa_\infty(u(0),\cdot)$, because $\varphi_L$ belongs to the enlarged $\mathcal F_0$ and (J1) holds for the enlarged filtration. On the torus side $\varphi'$ is conditionally independent of $(u_L,W')$ given $u_L(0)$. The limit $K\to\infty$ is taken for fixed $L$, and (7.24) is uniform in $K$. $\varkappa\ge L^{-c_2}$ is exactly $\varkappa\ge X^{-c_1}$. $\Phi$ is only Borel in the first two variables; this is covered, since $Y$ may take values in any Polish space. Correct; the constant is uniform in $\varkappa$.
* *(J3).* $D$ is continuous on $C(\mathbb R\times\mathbb R)$ and has the right signs; $\mathbb E|D(\hat u_n)|\le C(\varkappa_n+\varkappa_n^{1/2})$ by (0.11) and stationarity. The bounds of Lemma 11 are uniform in $\varkappa\le1$, so the laws of the stationary extensions are tight. The convergence in probability is the argument of the last step ("Convergence") in the proof of Corollary G'; it needs only that every limit of $(u_{n_k},u_{m_k},\varphi)$ is concentrated on $y=\tilde y=\Psi(\varphi^*)|_{t\ge0}$, which holds by the definition of "the invariant dynamics is unique for $p$". Theorem F' is used only for the example $2\le p\le6$, within its hypotheses.

### 3.6 Theorem K'

* *Galerkin system.* The covariance of $\sqrt2\,\Pi\varrho_L\mathsf A^{1/2}dW$ is $2\mathsf B_K$, $\mathsf B_K=\Pi\varrho_L\mathsf A\varrho_L\Pi$, and the drift is $-\mathsf B_K\nabla_K\mathsf F$, because $\nabla_K\mathsf F(V)\in\mathcal F$. $\mathsf B_K$ does not depend on $V$, so there is no Ito correction. $m_{L,K}$ is invariant also where $\varrho=0$.
* *Lemma 11.* (i) Multiplication by $\varrho_L$ is bounded on $H^{-\mathsf k}$, uniformly in $L$. (ii) For $\frac K2<M<2K$ the kernel of $P_M\Pi$ has $L^1$ norm $\le C\log(2+KL)$, and $K\ge L^2$ gives $\le C\log(2+M)$. This condition is imposed everywhere in the proof of K'. $P_M\Pi=0$ for $M\ge2K$, $P_M\Pi=P_M$ for $M\le\frac K2$: correct with the given symbols.
* *Identity (2) for $\mathsf L=\varrho\mathsf A\varrho(1-\partial_x^2)$.* Derived by hand and tested: $\mathsf L$ is of order $\le0$ and involves no derivative of the function to which it is applied.
* *Control.* $\sqrt2\varrho\mathsf A^{1/2}h=\eta\varrho P_{\le4N_1}\mathsf A(\varrho G)+i\theta_0\eta b_\flat\overline{P_{\le4N_1}w}$. The friction part contains the factor $\varrho$ itself, so no lower bound of $\varrho$ is needed for it. In the second part one divides by $\varrho$ only on $\mathrm{supp}(\theta_0\eta)\subset\{R_0\le|x|\le X\}$, where $\varrho\ge c_*X^{-1/(40\mathsf k)}$. This "inverse of $\varrho\mathsf A^{1/2}$" is exact: first divide by $\varrho$, then apply $\mathsf A^{-1/2}$ to a smooth function with compact support.
* *New error terms.* $\mathsf e_M$ contains three new contributions: $Q_M\mathsf L\zeta$; $(\varrho\mathsf A\varrho-\varrho_L\mathsf A\varrho_L)$ applied to $v-v_{xx}+f_p(v)$ (kernel at distance $\ge L-2X$, derivatives removed by (2), hence uniform in $K$); $Q_M\varrho_L\mathsf A\varrho_L(1-\Pi)f_p(v)$ (move $J$ derivatives, $M\le X\le K^{1/4}$). All negligible. I re-derived the equation for $w_M$ and confirmed that nothing is missing.
* *Commutator $[Q_M,\mathsf L]$.* $O(M^{-1})$. For the pieces $M'>N_0$ and $M\ge N_0^{1/2}$: $M^{-1}X^{1/2}N_0^{-1/2}\le X^{-1/2+2\varsigma+}$; for $M<N_0^{1/2}$ rapid decay in $M'/M$. Correct.
* *Growth.* The term $(1-\theta_0)\eta b_\flat\bar w_{N_1}$ is not cancelled; it lives in $|x|\le2R_0$, where $|b_\flat|\le C(\log X)^{\frac{p-1}{2p}}\le C(\log X)^{1/2}$ up to $\mathcal T$. So $\mathcal S\le e^{CT(\log X)^{1/2}}X^{-1/2}$. For $M\ge2N_1$ nothing changes, since these terms are not resonant whether they are controlled or not.
* *Cost.* $|\partial_x^j\varrho^{-1}|\le C\varrho^{-1-j}\le CX^{(1+\mathsf k)/(40\mathsf k)}\le CX^{1/20}$ for $j\le\mathsf k$; $\frac1{10}+\frac1{100}+\frac1{100}-\frac12=-0.38<-\frac13$. Correct for every $\mathsf k\ge1$.
* *Probability of the new event.* Lemma 11 with $\log X$ in place of $X$: $|y|\le2(\log X)^\epsilon\le\frac12(\log X)^{1/(2p)}$ on $|x|\le3R_0\le\log X$, with probability $1-C(\log X)^{-1}$. For $v$ first under $\mathbb Q$, then under $\mathbb P$. So (7.26) holds with a logarithmic error; (K1) claims no rate, which is consistent.
* *Girsanov* for the cylindrical noise $W_L$ and an $L^2(\mathbb T_L)$-valued adapted $h$ with a deterministic bound: standard, and the text says that $h$ is no longer $\mathcal F$-valued.
* *(K1).* Existence as in Step 5; $\Pi$ occurs twice in $\Pi\varrho_L\mathsf A(\varrho_L\Pi\psi_n)$, and the stated $H^4$ bounds for $\psi_n$ and $\varrho_L\mathsf A(\varrho_L\psi_n)$ suffice. $\varrho_{L_n}=\varrho$ on the support of $\psi$ for large $n$. Uniqueness: the right side of (7.26) tends to 0 for $X=L^{\eta/4}\to\infty$; $X_1$ may depend on $c_*,R_0$. The last statement (convergence of the periodic systems) follows from tightness and uniqueness of the limit.
* *(K2).* Lemma 11 does not involve $c_*,R_0$, so it is uniform in $n$. $\varrho_n\psi\to0$ in every $H^j$ by interpolation between $\|\varrho_n\|_{C^0(\mathrm{supp}\,\psi)}\to0$ and the uniform bounds of the derivatives. Then Step 7.

### 3.7 What the other sections say about J' and K'

The status line, idea (5), the two paragraphs after the theorems, Section 8 (l. 891, 893) and Section 9 (8) agree with what is proved. In particular the text says explicitly that (i) no pathwise uniqueness is claimed, (ii) nothing is claimed about uniqueness for (NLS) itself with $p>6$, also not inside the interval where $\varrho=0$, (iii) the limits $\varkappa\to0$ and "interval $\to\mathbb R$" need not be unique for $p>6$. I found no sentence that is stronger than what is proved.

---

## 4. Second derivation of the most critical step

The critical step is (f): that the part of $b\bar w$ that is *not* cancelled by the control produces no growth. In the text this is done with the functional $\mathsf R_M$ and (7.21). Independent derivation by a change of the unknown, for both theorems at once ($\theta_0\equiv1$ for J'):

Let $M\in\mathcal N$, $M\ge2N_1$, $\partial_tw_M=i\partial_x^2w_M+r_M$ with
$$r_M=-iaw_M-ib\bar w_M+i\theta_0\eta b_\flat\bar g_M+E_M,\qquad\|E_M\|_\varpi\le C s_M+\Upsilon N_1^{-\frac15}\mathcal S^{\frac12}+CX^{-\frac13}.$$
Let $\mathsf I$ be the multiplier $\xi^{-2}$ on the frequencies $\frac M2\le|\xi|\le\frac98M$. Since $\partial_x^2\mathsf If=-f$ and $\partial_t\bar f=-i\partial_x^2\bar f+\bar r_f$,
$$(\partial_t-i\partial_x^2)\,\mathsf I\bar f=2i\bar f+\mathsf I\bar r_f\qquad(f=w_M,\ g_M). $$
Put $B'=\theta_0\eta b_\sharp$ and
$$z_M=w_M+\tfrac12b_\sharp\,\mathsf I\bar w_M-\tfrac12B'\,\mathsf I\bar g_M .$$
Then
$$(\partial_t-i\partial_x^2)z_M=-iaw_M+i(b_\sharp-b)\bar w_M-i\theta_0\eta(b_\sharp-b_\flat)\bar g_M+E_M+\mathsf d_M,$$
$$\mathsf d_M=\tfrac12b_\sharp\mathsf I\bar r_M-\tfrac12B'\mathsf IP_{\le4N_1}\bar r_M+\tfrac12\big(\partial_tb_\sharp-i\partial_x^2b_\sharp\big)\mathsf I\bar w_M-i\partial_xb_\sharp\,\partial_x\mathsf I\bar w_M-\tfrac12\big(\partial_tB'-i\partial_x^2B'\big)\mathsf I\bar g_M+i\partial_xB'\,\partial_x\mathsf I\bar g_M .$$
Sizes in $\|\cdot\|_\varpi$ (with (b4), (7.17), (d4)):
* $\|b_\sharp\mathsf I\bar r_M\|\le\Upsilon M^{-2}\|r_M\|_\varpi\le\Upsilon M^{-2}\mathcal S^{\frac12}+\Upsilon X^{-\frac13}$;
* $|\partial_tb_\sharp|M^{-2}\le\Upsilon M^{-\frac65}$; $|\partial_x^2b_\sharp|M^{-2}+|\partial_xb_\sharp|M^{-1}\le\Upsilon M^{-\frac12+\epsilon}$; the derivatives of $\theta_0\eta$ of order 1, 2 in $x$ are bounded and give at most $\Upsilon M^{-1}$;
* $\partial_t\eta$ has size $C\mathsf v/\ell$ and lives in $\ell\le|x|-\mathsf f\le2\ell$, where $\varpi/\ell\le C|\partial_x\varpi|$; its contribution to $\frac d{dt}\|z_M\|_\varpi^2$ is $\le\Upsilon\mathsf vM^{-2}q_M^2$;
* $|b_\sharp-b|\le\Upsilon M^{-\frac15}$, and $|b_\sharp-b_\flat|\le\Upsilon M^{-\frac15}$ where $g_M\ne0$ ($M\le8N_1$).

The term $-iaw_M$ gives $2\mathrm{Re}\int\varpi\,\overline{(z_M-w_M)}(-iaw_M)$, which is $\le\Upsilon M^{-2}s_M^2$, because $a$ is real. $\|z_M-w_M\|\le\Upsilon M^{-2}\|w_M\|$ in both norms $\|\cdot\|_\varpi$, $\|\cdot\|_{|\partial_x\varpi|}$, and $\|\partial_xz_M\|_{|\partial_x\varpi|}\le CMq_M$. Hence
$$\tfrac d{dt}\|z_M\|_\varpi^2\le-\big(\mathsf v(1-\Upsilon M^{-2})-CM\big)q_M^2+Cs_M^2+s_M\big(\Upsilon N_1^{-\frac15}\mathcal S^{\frac12}+\Upsilon X^{-\frac13}\big),\qquad\tfrac12s_M\le\|z_M\|_\varpi\le2s_M ,$$
up to negligible terms (as everywhere in this proof). Together with (e) for $M=N_1$ and the sum over $M$ this is again $\mathcal S\le CX^{-1/2}$ on $[0,\mathcal T]$ (for K' with the additional factor $e^{C(\log X)^{1/2}}$ from (e)). It confirms (7.22), with the same exponents, by a different computation.

---

## 5. Attempts to break the theorems

1. *Does the argument prove uniqueness for (NLS) itself?* No. The cost of the control is $\varkappa^{-1}\|w\|^2X^{2\mathsf k\varsigma}$; for $\varkappa=0$ there is no noise that could pay for it. For $\varkappa=\varkappa(X)\to0$ the argument works exactly as long as $\varkappa\ge X^{-c_1}$, as stated; it gives no information about the uniqueness of the limits $\varkappa\to0$. If the dynamics for $\varkappa=0$ had several invariant limits (a kind of spontaneous stochasticity), then all of them would be compatible with J': the law for each $\varkappa>0$ is unique, and the limit points for $\varkappa\to0$ may be many.
2. *Focusing equation.* Step 3 does not see the sign of the nonlinearity. The sign is used for the existence of $\mu$ and for the moment bounds (convexity, Brascamp-Lieb). For the focusing equation these inputs are missing, so nothing false is proved. For an invariant measure with the same moment and regularity bounds the comparison would hold as well; this is plausible, since blow-up or concentration would contradict (7.13).
3. *Finite dimensional systems with non-unique solutions.* The finite dimensional analogue (continuous drift that is not Lipschitz, invariant density, nondegenerate additive noise) is true: uniqueness in law by Girsanov's theorem. With degenerate noise it can fail if the noise misses a direction in which the drift is not Lipschitz. K' is consistent with this: the noise may vanish on $[-R_0,R_0]$, and in $[-2R_0,2R_0]$ the term $b_\flat\bar w$ is not (or not completely) cancelled; there the drift is locally Lipschitz with a *finite* random constant on a fixed compact set, and the noise is required where the constant is unbounded, i.e. near infinity. The factor $e^{C(\log X)^{1/2}}$ is the price for the interior.
4. *Noise in finitely many modes.* The proof needs the control up to the frequency $N_1=X^\varsigma\to\infty$. So it would not work for noise on a fixed finite band; the text assumes noise on all modes with a polynomial lower bound for the strength. Consistent.
5. *Escape through infinity (Tychonoff, Lanford type).* The exact assumption that prevents this is $\mathrm{Law}(u(t))=\mu$ for all $t$; it gives (7.13) for every invariant solution. The influence of $|x|>X$ enters through the weight (absorbed by the speed $\mathsf v$ for $M\le N_0$) and through frequencies $>N_0$ (power counting in 3.4 (d)). If the data had the regularity of white noise instead of $\frac12-$, the power counting would fail; so the argument does not prove too much in this direction either.
6. *Known facts.* For $p\le6$ (J3) agrees with Theorem F'. For $L<\infty$ the statement (J1) is weaker than what holds (pathwise uniqueness), as it should be.
7. *Boundary cases.* $p=2$ ($b$ only Lipschitz: sufficient everywhere); $\mathsf k=1$ ($\mathsf A_1=1$, noise only $C^{1/2-}$ in $x$: covered by $CM^{1-2\mathsf k}=CM^{-1}$); large $\mathsf k$ ($\varsigma=\frac1{200\mathsf k}$ compensates the cost $N_1^{2\mathsf k}$); small $L$ in (J2) (trivial by $C'$); $\varrho$ vanishing also far away on an interval is excluded in (K1) by the lower bound and is not claimed.

I found no counterexample and no contradiction with known results.

---

## 6. Numerical and exact checks (illustrations; not used as proof)

The programs are in `checks/larger-p-supplement-audit-a`.

* `test1_invariance.py`: stationary Fokker-Planck equation for $e^{-\mathsf F}$ at random points of $\mathcal F$, with drift and diffusion built directly from (7.11) and (7.25) for $p\in\{2,3,4.5,7\}$, $\mathsf k\in\{1,2,3\}$, constant $\varkappa$, positive $\varrho$ and $\varrho$ with a zero: relative residuals at most $1.1\cdot10^{-12}$. So signs, the factor $2\varkappa$, the two factors $\mathsf A$, and $\varrho\mathsf A\varrho$ are right. (The formulas for $a,b$ are checked there with one pair $u,v$ for each of $p=2,2.5,3,7$; see `test6_ab_formula.py`.)
* `test2_identities.py`: (7.21); the operator identity (2) of K'; (7.19) and its analogue in K' including the control; the decompositions of $Q_M(\eta\,\Xi)$ in (e), (f); the decomposition of the $b$-terms in K'. All residuals at rounding level ($\le3\cdot10^{-12}$ relative).
* `test3_control.py`: linearised difference equation along a Gibbs-type solution for $p=7$ on a torus ($L=4$, 4096 points), with and without the control $ib_\flat\overline{P_{\le4N_1}w}$. Growth of $\|w\|_{L^2}$ for the amplitude 1.3 up to time 1 ($\int\sup|b|\,dt\approx287$): without control 8.0; with $N_1=16$: 2.2; $N_1=32$: 1.13; $N_1=64$: 1.02. If $N_1$ is too small, the control makes it worse ($N_1=4$: 131; $N_1=8$: 10.8). This is what the proof predicts: the control helps if $N_1$ is large compared with the resonant frequencies, which is guaranteed by $N_1\approx X^\varsigma$. A second run (other data, amplitude 1, up to time 1.5, $\int\sup|b|\,dt\approx149$): without control 2.9; $N_1=4$: 6.3; $8$: 2.1; $16$: 1.13; $32$: 1.02; $64$: 1.004.
* `test4_kprime.py`: the same with the control only outside $[-2R_0,2R_0]$: growth up to time 0.6: without control 2.18, control everywhere 1.04, control only outside 1.07.
* `test5_exponents.py`: all inequalities between powers of $X$ in Proposition 12 and (7.26) in exact rational arithmetic for $\mathsf k=1,\dots,2000$, $\epsilon\to0$: all strict (the bound $\frac{1+\mathsf k}{40\mathsf k}\le\frac1{20}$ is an equality for $\mathsf k=1$, as in the text). The smallest margin is $\varsigma/5=\frac1{1000\mathsf k}$ in $\Upsilon N_1^{-1/5}\log X\le1$; it only makes $\epsilon$ small and $X_0$ large.
* `test6_ab_formula.py`: $f_p(v)-f_p(u)=a(v-u)+b\,\overline{(v-u)}$ for $p\in\{2,2.5,3,4.5,7,9\}$ and 200 random pairs each. With 400 Gauss nodes the relative residual is up to $2.8\cdot10^{-6}$ for $p=2$, if the segment $[u,v]$ passes close to $0$; this is only the quadrature error at the kink of the integrand. For the worst pair of each $p$, with 30 digits and the integral split at the kink, the residual is below $10^{-30}$.

---

## 7. Quoted results

* BS = arXiv:2505.22478v2 (read: the definitions (1.3), (1.4) in Section 1, Lemma 3.9, Proposition 3.12, Lemma 3.15; (1.3) has real and imaginary parts of variance 1): Brascamp-Lieb for even convex perturbations, existence of couplings with (0.1) for all $p>1$, weak limit $\mu$. Used within their hypotheses.
* [V3]: normalisation, Lemma 0 and its proof, (Q3), (Q4). Used within their hypotheses.
* A. Kulik, M. Scheutzow, arXiv:1808.06050 (read: abstract, introduction, Theorem 2.1, Section 3): the attribution of the "control and reimburse" method and of its use for uniqueness in law of delay equations is correct.
* Girsanov's theorem for cylindrical noise, Pinsker's inequality, Kolmogorov, Prokhorov, Skorokhod, M. Riesz, Khasminskii: standard forms, hypotheses checked where used.
* The abstracts of arXiv:2506.10318v2, 2604.05911v1, 2407.15058v1, 2310.02190v1, 2609.08935, 2308.04918 (all read) are described correctly in Section 9 (8), apart from the nuance in F3. These papers are not used in the proofs.

Not checked by me: the proofs of Theorems A' to I' (taken as given), Theorem L' and Lemma 13 (the other auditor), novelty beyond the cited papers.

---

## 8. Version

**The verdict refers to version 10** (sha256 `c6fba079...`).

For information: a later version of the working text (219258 bytes, sha256 `eb4debcefc6ccc929178988051f231e10e9a4e1baa31268a6ad88cdad9a3efb3`) differs from version 10 only in the lines 7, 10, 73, 204, 897-898, 905 and 907. The statements of J' and K' (l. 119-147), idea (5), the proofs (l. 661-835) and l. 886-893 are byte-identical. The changes that concern my part are correct:
* l. 7: the uses of (Q3), (Q4) and of the proof of [V3] Lemma 0 in Step 1, Lemma 11 and Step 6 of the proof of J' are now listed (my F2);
* l. 10: J' "uses facts about the Gibbs measures, [V3] Lemma 0 and the last step of the proof of G'", and the example "$p\le6$" in (J3) rests on Theorem F' (correct);
* l. 905: "for all powers" became "for all powers $p\ge2$" (correct).

So the verdict applies to this later version as well.
