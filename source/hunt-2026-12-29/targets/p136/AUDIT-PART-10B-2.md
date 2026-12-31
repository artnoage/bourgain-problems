*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version of Part 10B of the note (now `NOTE-PART-10B.md`), Sections 56 and 57. All seven remarks are carried out, 1 to 3 in the published version of the text, and 4 to 7 on the problem sheet. sha256 of the original report: e7ea1083f9216e5c7b7d439607f550f7a590409710a9bee553f4a97f16b953b7.*

# Audit 2 of Part 10B (Theorems 19, 20 and 21)

*31 December 2026. The auditor is an AI agent. I have not read any other report on the text.*

**Object.** `NOTE-PART-10B.md` (61434 bytes, sha256 `5a3f2349520721255ff2cd8541b1eba21f1a2c9368cb4969246f333f467e2fd7`) and the proposed text for the problem sheet (3105 bytes, sha256 `64e266781064094a65b369f6acfbe7a168add8d89cd5fd4580e95e9eeeda9f15`). Theorem 18 of `NOTE-PART-10A.md` (sha256 `9ba6d44cc893ed2af1cda709e02e1109371175bee97f023c1afc1514df8aaf84`) is taken as given.

## 1. Verdict

**The part as a whole: VALID.** I found no error and no gap. Every statement which I had to check is proved as it stands. The seven remarks in Section 2 concern the wording; none of them changes a statement or a proof.

| Item | Verdict |
|---|---|
| Theorem 19 | **VALID** |
| Corollary 19.1 | **VALID** |
| Lemma 56.1 | **VALID** |
| Lemma 56.2, (a) to (e) | **VALID** |
| 56.3, Steps 1 to 3 | **VALID** |
| 56.4, remarks 1 to 3 | **VALID** |
| 57.1, (Z1) to (Z3) compared with the sources | **VALID** (the quotations are right) |
| Lemma 57.1 | **VALID** |
| Theorem 20 (57.2), for KdV with Theorem 18 as given | **VALID** |
| Lemma 57.2 | **VALID** |
| Lemma 57.3, KdV | **VALID** |
| Lemma 57.3, Benjamin–Ono | **VALID** |
| Lemma 57.4, (i) and (ii) | **VALID** |
| Theorem 21 (57.6 and 57.7) | **VALID** |
| Corollary 21.1 | **VALID** |
| Mean value different from 0 (end of 57.7) | **VALID** |

Sections 55 and 58 and the sheet text were read completely, but their detailed check was made by the first auditor. I found no false statement there.

## 2. Findings (all optional, none affects the validity)

*In the text*

1. **57.3, first sentence: "In 57.3 to 57.5 all functions are smooth."** Lemma 57.4(ii) is about two solutions in $`H^3`$, and 57.7 uses it for solutions which are not smooth (uniqueness in $`H^p`$). The proof of (ii) covers this case; only the sentence is too narrow. Suggested text: "In 57.3 to 57.5 all functions are smooth, except the solutions in Lemma 57.4(ii)."
2. **57.7, eigenvalues.** [KMMT], Corollary 5.7, speaks of the spectra as sets. To compare the $`n`$-th eigenvalues one also needs the multiplicities. They agree, because the $`n`$-th gap is closed if and only if $`I_n=0`$ ([HK], Section 3.2). Suggested text: "all $`w\in𝒯(u_0)`$ have the same periodic eigenvalues ([KMMT], Corollary 5.7), with the same multiplicities, because the $`n`$-th gap is closed if and only if $`I_n=0`$; and the $`n`$-th eigenvalues of $`-\partial_x^2+u`$ and $`-\partial_x^2+w`$ differ at most by $`\|u-w\|_{L^\infty}\le C\|u-w\|_{p-1}`$".
3. **57.7, mean value.** For $`c\ne0`$ the function $`𝖦`$ in the proof of Lemma 57.4 contains the additional term $`6cs`$ (KdV) or $`-2cs`$ (Benjamin–Ono). The text mentions only the functions $`f(x,c+s)`$. The term is harmless: it is linear with constant coefficients, so it gives no contribution to the energy estimates. Suggested addition: "In Lemma 57.4 the function $`𝖦`$ gets the additional term $`6cs`$ or $`-2cs`$, which does not contribute to the estimates."

*In the sheet text*

4. **"For $`\varepsilon\,\partial_x\nabla F(u)`$, $`F\in C^1(H^1)`$, this holds for all solutions bounded in $`H^p`$".** "This" refers to a sentence which includes the existence of the solutions, and existence is not claimed for general $`F`$. Suggested text: "For $`\varepsilon\,\partial_x\nabla F(u)`$, $`F\in C^1(H^1)`$, the same estimate holds for all solutions as long as they stay in a given ball of $`H^p`$".
5. **"The same is true for Benjamin–Ono."** The sentence before it refers to (13), which is about KdV; for Benjamin–Ono the negative statement is (12). The first sentence of the item, on $`\ell^2_+`$ and on the conjecture of Korotyaev and Kuksin, is about KdV only. Suggested text: "The same is true for Benjamin--Ono; there the concavity is elementary, and the negative statement is (12)."
6. **"What remains open": "everything between the time $`T(\varepsilon)/\varepsilon`$ in (14) and exponentially long times is open".** This is right for statements which are uniform for all data in a ball of $`H^p`$. For special initial values more is known, as 55.4, comment 2, of the text says itself. Suggested text: "For such local perturbations of size $`\varepsilon`$ of KdV and of the Benjamin--Ono equation, and uniformly for all data in a ball of $`H^p`$, everything between … is open".
7. **Hypotheses.** The sheet does not say that $`p`$ is an integer, nor that $`u`$ has mean value $`0`$ (or that the $`I_n`$ are the actions of $`u`$ minus its mean value). Suggested text: "$`p\ge3`$ an integer, mean value $`0`$".

## 3. Theorem 19: my own proof, written before I read Section 56

Suppose that the claim is false for some $`T_0,\delta`$.

1. There are $`\varepsilon_j\to0`$ and solutions $`z^j`$ in $`ℬ`$ on $`[0,t_j]`$, $`t_j\le T_0/\varepsilon_j`$, with $`|I(z^j(t_j))-I(z^j(0))|_E>\delta`$. Since $`\frac d{dt}I=\varepsilon g`$, the curves $`I^j(\tau)=I(z^j(\tau/\varepsilon_j))`$ have the Lipschitz constant $`G=\max_{ℬ}|g|_E`$ and values in the compact set $`K`$. For a subsequence $`\varepsilon_jt_j\to\theta\ge\delta/G`$ and $`I^j\to J`$ uniformly, and $`|J(\theta)-J(0)|_E\ge\delta`$. The weighted $`\ell^1`$ space $`E`$ has the Radon–Nikodym property, so the Lipschitz curve $`J`$ is differentiable almost everywhere in the norm of $`E`$.
2. The images of $`d\tau`$ under $`\tau\mapsto(\tau,z^j(\tau/\varepsilon_j))`$ converge weakly, for a subsequence, to a measure $`\int\mu_\tau\,d\tau`$. For almost every $`\tau`$ the probability measure $`\mu_\tau`$ lives on $`Z_\tau=\{I(z)=J(\tau)\}`$.
3. Let $`\psi=\prod z_n^{k_n^+}\bar z_n^{\,k_n^-}`$ with a finitely supported integer vector $`k=k^+-k^-`$. Then $`\frac d{d\tau}\psi(z^j(\tau/\varepsilon_j))=-i\varepsilon_j^{-1}\,k\cdot\omega(I(z^j))\,\psi(z^j)+O(1)`$. Multiply by $`\varepsilon_j\chi(\tau)`$ with a test function $`\chi`$ and integrate by parts. The limit is $`\int\chi(\tau)\,k\cdot\omega(J(\tau))\int\psi\,d\mu_\tau\,d\tau=0`$. So for almost every $`\tau`$ and all $`k`$: if $`k\cdot\omega(J(\tau))\ne0`$, then $`\int\psi\,d\mu_\tau=0`$.
4. From $`I^j(\tau)-I^j(0)=\int_0^\tau g(z^j(s/\varepsilon_j))\,ds`$ we get $`J'(\tau)=\int g\,d\mu_\tau`$ for almost every $`\tau`$.
5. $`q_k(\tau)=k\cdot\omega(J(\tau))`$ is Lipschitz. At almost every point of $`\{q_k=0\}`$ the derivative vanishes, i.e. $`\langle D\Omega(J)J',k\rangle=0`$. In the same way $`J_n'=0`$ at almost every point of $`\{J_n=0\}`$. There are only countably many $`k`$ and $`n`$.
6. Fix such a $`\tau`$ and put $`\xi=D\Omega(J)J'\in E'`$. By 3 and 5 every character of the torus $`Z_\tau`$ has either the $`\mu_\tau`$-mean $`0`$, or it is invariant under $`R^\xi_r`$. The characters span a dense subspace of $`C(Z_\tau)`$. So $`\mu_\tau`$ is invariant under $`R^\xi_r`$ for all $`r`$.
7. (55.1) extends to $`\xi\in E'`$ by truncation, because $`g`$ is continuous with values in $`E`$: $`F(R^\xi_1z)-F(z)=-\int_0^1\langle\xi,g(R^\xi_rz)\rangle\,dr`$. Integration with respect to $`\mu_\tau`$ gives $`0=\langle\xi,J'\rangle=\langle D\Omega(J)J',J'\rangle`$. Now (H2) gives $`J'=0`$ for almost every $`\tau`$, so $`J`$ is constant. This is a contradiction.

The idea is that of the text. Steps 1, 3 and 5 are done in a different way (Radon–Nikodym property, integration by parts instead of the shift in $`\tau`$, density points instead of isolated zeros). I then checked Section 56 line by line; every step is right.

## 4. The special questions for both auditors

**(a) Is Theorem 19 true?** Yes. My attempts to break it:

* *$`\omega=(2I_1,-2I_2)`$, $`F=\mathrm{Re}(z_1z_2)`$.* (H0), (H1) and (H3) hold on $`\{|z_1|^2+|z_2|^2\le R^2,\ z_n=0\text{ for }n>2\}`$. Only (H2) excludes the example: the form $`2h_1^2-2h_2^2`$ vanishes for $`h=(1,1)`$. The drift $`J'`$ is parallel to the resonant vector $`k=(1,1)`$ and stays in the resonance $`I_1=I_2`$. If the form is definite, the drift leaves the resonance.
* *Convex $`\omega`$, perturbation not Hamiltonian.* $`X_n=z_n`$ gives $`I_n(t)=e^{2\varepsilon t}I_n(0)`$. Only (55.1) fails.
* *Many resonances.* Each $`k`$ excludes a set of times of measure $`0`$, and there are countably many $`k`$.
* *Vanishing actions.* Only vectors $`h=J'(\tau)`$ with $`h_n=0`$ where $`J_n=0`$ occur, by Lemma 56.2(d).
* *$`D\Omega`$ definite but not uniformly.* (H2) is used at one point $`J(\tau)`$ and for one vector. The symmetry of $`D\Omega`$ is not needed either.
* *Large $`T_0`$; fast motion for a short time.* $`T_0`$ is only the length of a compact interval, and $`|\frac d{dt}I|_E\le G\varepsilon`$ at all times.
* *Known results.* For analytic systems of finite dimension with a convex Hamiltonian Nekhoroshev's theorem gives more. The unstable solutions in Parts 7 to 9 need times $`T_\varepsilon`$ with $`\varepsilon T_\varepsilon\to\infty`$. So there is no conflict.
* *A numerical attempt* with four degrees of freedom and exact simple and double resonances is described in Section 6.

**(b) 56.2.** The space $`[0,\theta_1]\timesℬ`$ is compact and metrizable, so the limit $`\nu`$ and the disintegration exist. Lemma 56.2(b): the error $`C_n\varepsilon_j(r+r^2)`$ tends to $`0`$ uniformly in $`\tau`$. The shift by $`\varepsilon_jr`$ is harmless, because $`\chi`$ has compact support in $`(0,\theta_1)`$ and because $`\theta_1<\theta`$ leaves room at the end. Rational $`r`$ and a countable dense set of functions suffice. Lemma 56.2(c): the function $`1_{[0,\tau]}(s)g_n(z)`$ is discontinuous only on a $`\nu`$-null set; the measurability follows from the separability of $`E`$; Lebesgue's theorem for Bochner integrals gives the derivative in the norm of $`E`$. Lemma 56.2(d): $`\tau`$ is an interior minimum of $`J_n`$. Lemma 56.2(e): a zero of $`q`$ with $`q'\ne0`$ is isolated, a set of real numbers has at most countably many isolated points, and there are countably many $`k`$. So the claim holds for almost every $`\tau`$ and all $`k`$ at once.

**(c) 56.3.** The characters $`e_k`$ use only finitely many coordinates with $`J_n>0`$. They form an algebra with constants, closed under conjugation, which separates the points of $`Z`$, also for infinitely many open coordinates. $`k\cdot\xi=0`$ is exactly Lemma 56.2(e). In (56.5) the truncation converges because $`g(R^{\xi^N}_rz)\to g(R^\xi_rz)`$ in $`E`$ and $`\xi\in E'`$; the bound $`2G|\xi|_{E'}`$ allows dominated convergence. The functional $`\xi`$ may be interchanged with the integral of $`g`$, because $`g`$ is continuous and bounded with values in $`E`$. (H2) is used exactly for $`h=J'(\tau)`$ with $`h_n=0`$ where $`J_n=0`$.

**(d) Corollary 19.1 and 56.4.** The function $`T(\varepsilon)`$ is the same for all solutions in $`ℬ`$. Remark 2 is right: $`G`$, $`L`$ and $`C_n`$ are maxima over $`ℬ\times𝒫`$; for $`c_j\to c`$ the maps $`S_r`$ and the functions $`g`$ converge uniformly; (55.1) is used only for the limit $`c`$, so $`F`$ need not even be continuous in $`c`$. Remarks 1 and 3 are right.

**(e) 57.1, comparison with the sources.**

* *KdV, (Z1) and (Z2):* [HK], Theorem 3.2 (i) (all $`p\in[-1,\infty)`$), (iii), (iv) and (3.7). The basis in [HK], (1.2), has $`\sqrt2\sin(-2\pi nx)`$ for the index $`-n`$; 35.1 of Part 6 composes with a reflection. With this convention $`\int(\partial_x^{-1}a)b\,dx=\sum_n\frac{a_nb_{-n}-a_{-n}b_n}{2\pi n}=2\sum\,\mathrm{Im}(\bar x_ny_n)`$ at $`u=0`$, and $`z_n'=-i(2\pi n)^3z_n`$ for the linear equation. So the signs in (Z2) and (Z3) are right.
* *KdV, $`\Omega=\nabla H^*`$:* [KMMT], Theorem 1.1, says that $`H^*`$ has an analytic extension to a complex neighbourhood of $`\ell^2_+`$ in the complex $`\ell^2`$ and that $`\omega^*=\partial_IH^*`$ has values in $`\ell^2`$ there, with $`\omega^*_n=\omega_n-8\pi^3n^3`$. This is what the text uses. The normalisation of the actions is the same as in [HK] (linear part $`(2\pi n)^3I_n`$).
* *Benjamin–Ono:* [GKT], Theorem 1.1 (all $`s>-\frac12`$); [GK], Theorem 1 and Proposition 8.1 with (8.3) to (8.5): $`\omega_n=n^2-2\sum_k\min(k,n)\gamma_k`$ and $`\zeta_n(t)=\zeta_n(0)e^{i\omega_nt}`$, so $`z_n=\bar\zeta_n`$ satisfies (Z3); [BG], (2.4) to (2.7).

**(f) 57.2.** I recomputed (57.2), (57.3) and (57.4). $`V_n=\partial_x\nabla I_n`$, so (57.4) is the antisymmetry of the Poisson bracket. $`ℬ_\rho`$ is a continuous image of a product of two compact sets, and a continuous bijection from a compact space to a Hausdorff space is a homeomorphism; so both topologies agree on $`ℬ_\rho`$. The tail of $`\sum n|g_n|`$ is bounded by $`C_\rho(\sum_{n>m_0}n^5|z_n|^2)^{1/2}`$. This uses only (Z1) with $`m=1`$ and that $`dF`$ is bounded on the compact set $`𝒯_\rho`$; $`5\le2p-1`$ is the condition $`p\ge3`$. A solution in $`H^p`$ is of class $`C^1`$ in time with values in $`H^{-2}`$, and $`Z_n(u)\in H^p`$ depends continuously on $`u\in H^{p-1}`$; so $`z_n`$ is of class $`C^1`$. (Z3) extends from smooth functions to $`H^{p-1}`$ by continuity. For Benjamin–Ono $`\langle D\Omega h,h\rangle=-2\sum_m(\sum_{n\ge m}h_n)^2`$, with absolute convergence because $`\min(n,l)\le nl`$. The final compactness argument gives both estimates in (55.5). *Test with a functional which is defined on $`H^1`$ but not on $`H^0`$:* for KdV and $`F(u)=\frac12\int a(x)u_x^2dx`$ the perturbation $`-\varepsilon\,\partial_x^2(au_x)`$ is of the third order. At the lowest order in $`u`$ one has $`g_n=4\pi n\,\mathrm{Re}\,\big(\overline{\hat u_n}\,(au_x)\hat{\ }_n\big)`$, so $`\sum_{n>m_0}n|g_n|\le C\|au_x\|_0(\sum_{n>m_0}n^4|\hat u_n|^2)^{1/2}`$. This is the bound of the text. It is uniformly small on compact subsets of $`H^2`$, and this is why $`p-1\ge2`$ is needed.

## 5. My part: 57.3 to 57.7

**(g) Lemma 57.2.** The coefficient of $`\partial_x^pu`$ in $`\partial_x^{p+1}f(x,u)`$ is $`p(f_u)_x+f_{xu}+f_{uu}u_x=(p+1)(f_u)_x`$, and integration by parts gives $`p+\frac12`$. For $`p=3`$ the only product with two factors of order $`p-1=2`$ is $`3f_{uu}u_{xx}^2`$; its $`L^2`$ norm is at most $`𝒞\|u\|_3`$, so it is linear in $`\|u\|_p`$, as it has to be. For $`p\ge4`$ there is no such product. The exact expansion by a program for $`p=3,\dots,8`$ agrees. $`(f_u)_x`$ is bounded by $`𝒞`$ because $`p-1\ge2`$. No growth condition on $`f`$ is needed, because only the values with $`|s|\le\|u\|_{L^\infty}`$ enter.

**(h) Lemma 57.3, KdV.** If $`u(t,x)`$ is a solution, so is $`k^2u(k^3t,kx)`$. So the part of each weight of an integral is an integral (Vandermonde determinant). The weight $`2p+4`$ is less than $`3(p+1)`$, so a monomial of $`P`$ has at most two factors $`\partial_x^{p-1}u`$, and its derivative with respect to $`\partial_x^{p-1}u`$ has at most one. With $`L^1`$ and $`L^\infty`$ for $`j\le p-2`$ and $`L^2`$ and $`L^2`$ for $`j=p-1`$ all terms except the main term (57.5) are at most $`𝒞(1+\|u\|_p)`$. (57.6) and (57.7) follow. [HK], Remark 3.3, has exactly the form of the integrals which is used. *Own check of the cubic term:* the unperturbed equation gives $`\frac d{dt}\frac12\|u\|_p^2=(6p+3)\int u_x(\partial_x^pu)^2dx+\dots`$ and $`\frac d{dt}\int u(\partial_x^{p-1}u)^2dx=-3\int u_x(\partial_x^pu)^2dx+\dots`$. So the first correction in $`J_p`$ must be $`(2p+1)\int u(\partial_x^{p-1}u)^2dx`$. The exact integrals have $`5`$ for $`p=2`$ and $`7`$ for $`p=3`$.

**(h) Lemma 57.3, Benjamin–Ono.** $`L_u1=-u_+`$; $`B_u1=2iDu_+-2iDu_+=0`$; $`B_u-iL_u^2=i(T_{|\partial_x|u}-T_u^2)`$, so $`B_u`$ is skew-adjoint. Hence $`\langle L_u^k1|1\rangle`$ is constant for every $`k`$, and $`J_p`$ is the case $`k=2p+2`$. Both inductions in (57.8) are right; for $`j=0`$ the second one needs the product estimate for $`\|uu_+\|_{H^p}`$, which the text uses. The induction for $`\dot r_j`$ and the three terms of $`dJ_p`$ are right.

*Second derivation (the step which I consider most critical).* Let $`w_j=L_u^ju_+`$. Since the derivative of $`L_u`$ in the direction $`\psi`$ is $`-T_\psi`$,
```math
\dot w_p=L_u^p\psi_+-\sum_{j=0}^{p-1}L_u^{p-1-j}T_\psi w_j,\qquad L_u^p-D^p=-\sum_{i=0}^{p-1}L_u^{p-1-i}T_uD^i .
```
For $`0\le s\le p-1`$ the operators $`T_u`$ and $`T_\psi`$ are bounded on $`H^s`$ by $`C\|u\|_{H^{p-1}}`$ and $`C\|\psi\|_{H^{p-1}}`$, and $`L_u`$ is bounded from $`H^{s+1}`$ to $`H^s`$ by $`𝒞`$. So $`L_u^p-D^p`$ is bounded from $`H^{p-1}`$ to $`L^2`$ by $`𝒞`$, and $`\dot w_p=D^p\psi_++O(𝒞\|\psi\|_{H^{p-1}})`$ in $`L^2`$. In the same way $`w_p=D^pu_++r_p`$ with $`\|r_p\|\le𝒞`$ and $`\|r_p\|_{H^1}\le𝒞(1+\|u\|_p)`$; in the second bound the term with $`i=0`$ needs $`\|uu_+\|_{H^p}\le𝒞(1+\|u\|_p)`$. With $`\|\psi\|_{H^{p-1}}\le𝒞(1+\|u\|_p)`$ we get
```math
dJ_p(u)[\psi]=2\mathrm{Re}\,\langle D^p\psi_+|D^pu_+\rangle+2\mathrm{Re}\,\langle D^{p-1}\psi_+|Dr_p\rangle+O\big(𝒞(1+\|u\|_p)^2\big).
```
The second term is $`O(𝒞(1+\|u\|_p)^2)`$, and the first one is the integral in (57.5). This is (57.7). Another exact formula is $`dJ_p(u)[\psi]=-\sum_{j=0}^{2p+1}\int\psi\,(L_u^j1)\,\overline{L_u^{2p+1-j}1}\,dx`$; it agrees with the formula of the text in exact arithmetic.

**(i) Lemma 57.4.** (ii): the difference $`w`$ of two solutions in $`H^3`$ is Lipschitz in time with values in $`L^2`$, so $`\frac d{dt}\|w\|_0^2=\int A_xw^2dx`$ holds for almost every $`t`$; $`A_x`$ is bounded by the $`H^2`$ norms. (i): the projection $`𝖯_N`$ disappears from the energy identity, so (57.5) applies with $`q`$ and with $`𝖦=N+\varepsilon f`$, uniformly in $`N`$ and in $`\varepsilon\in[0,1]`$. The case $`q=3`$ gives a time $`t_1`$ which depends only on $`f`$ and $`\|u_0\|_3`$; the other $`q`$ follow by induction on the same interval, because the inequality is linear in $`\|u^N\|_q^2`$. So a solution can be continued as long as $`\|u\|_3`$ is bounded.

**(j) 57.6.** The constants are chosen in the order $`R`$, $`M`$ (depends on $`p,R`$), $`𝒞_M`$ (on $`p,f,M`$), $`R'`$ (on these and $`T_0`$), $`\varepsilon_0`$ (on $`p,f,R',T_0,\delta`$). There is no circle: the bound $`M`$ for $`\|u\|_{p-1}`$ is recovered from Theorem 20, not from the energy estimate. $`Y\ge\frac14(1+\|u\|_p^2)`$ and $`Y'\le4\varepsilon𝒞_MY`$ are right. The case $`t_1=T^*`$ is excluded by $`\|u\|_3\le\|u\|_p\le R'`$ and Lemma 57.4; the case $`t_1<T_0/\varepsilon`$ is excluded by $`\|u(t_1)\|_{p-1}\le M-\frac12`$. The identity $`dJ_p(u)[ℒu+\partial_xN(u)]=0`$ for all smooth $`u`$ needs local solutions for $`\varepsilon=0`$; Lemma 57.4 includes this case. $`R'`$ depends on $`T_0`$. This is compatible with Corollary 21.1, where $`T_0=k`$ and $`\delta=1/k`$: the corollary claims the existence of the solutions and (55.5), but no uniform bound in $`H^p`$, and the text says so.

*Second derivation by contradiction.* Suppose that for $`\varepsilon_j\to0`$ there are smooth solutions $`u_j`$ with $`\|u_j(0)\|_p\le R`$ and first times $`t_j\le T_0/\varepsilon_j`$ with $`\|u_j(t_j)\|_{p-1}=M`$. Up to $`t_j`$ the energy estimate gives $`\|u_j\|_p\le R'`$. So Theorem 20 gives $`\mathrm{dist}(u_j(t_j),𝒯(u_j(0)))\to0`$ in $`H^{p-1}`$ and $`\|u_j(t_j)\|_{p-1}\le M-1+o(1)`$, a contradiction. So $`\|u\|_{p-1}<M`$ up to $`T_0/\varepsilon`$ for small $`\varepsilon`$. Then $`\|u\|_p\le R'`$, and there is no blow-up.

**(k) 57.7.** *Data in $`H^p`$:* the smooth solutions form a Cauchy sequence by Lemma 57.4(ii) and interpolation, with a constant that is uniform because of the bound $`R'`$. (55.5) passes to the limit for fixed $`t`$, because the angles $`\eta_k`$ have a convergent subsequence and $`(\eta,z)\mapsto R^\eta_1z`$ is continuous. *Corollary 21.1:* $`𝒥_l`$, $`l\le p-1`$, is continuous on $`H^{p-1}`$ and constant on the tori, so it is uniformly continuous near the compact set $`𝒯_R`$. The eigenvalues are controlled by the maximum norm, uniformly in the index (see remark 2 in Section 2). *Mean value:* $`6cw_x`$ and $`-2cw_x`$ are right; $`\|w\|_0^2=4\pi\sum nI_n`$ for KdV and $`2\sum nI_n`$ for Benjamin–Ono; so $`\lambda_n`$ changes by $`12\pi cn`$ and $`-2cn`$, also with the right sign relative to (Z3). $`J_p`$ is invariant under translations, $`\Omega`$ does not depend on $`c`$, and the uniformity for $`|c|\le R`$ follows from 56.4, remark 2.

## 6. Programs

These are tests, not parts of a proof. The files are in the folder `checks/part-10B-2`.

*Exact arithmetic*

* `coeff_check.py`: the expansion of $`\partial_x^pf(x,u)`$ and $`\partial_x^{p+1}f(x,u)`$ for $`p=3,\dots,8`$ agrees with the proof of Lemma 57.2.
* `kdv_jp.py`: $`J_1,\dots,J_5`$ for KdV have the weight $`2p+4`$, order at most $`p-1`$ in $`P`$, at most two factors $`\partial_x^{p-1}u`$, and they are integrals. For example $`J_3=\int(\frac12u_{xxx}^2+7uu_{xx}^2+35u^2u_x^2+7u^5)dx`$.
* `bo_jp.py`: $`L_u1=-u_+`$, $`B_u1=0`$, the formula for $`B_u-iL_u^2`$, and $`dJ_p(u)[\text{Benjamin–Ono field}]=0`$ for $`p=1,\dots,5`$, for random trigonometric polynomials; both formulas for $`dJ_p`$ agree.

*Functions with high frequencies.* $`f(x,s)`$ contained $`\sin3s`$, $`s^4`$ and $`e^s`$, the first two with $`x`$-dependent coefficients; three random functions each, highest frequency $`N`$ up to $`2048`$, $`\|u\|_{p-1}`$ bounded, $`\|u\|_p\to\infty`$. The table shows the quotient $`|dJ_p(u)[\partial_xf(x,u)]|/(1+\|u\|_p^2)`$ for $`N=2048`$.

| | $`p=3`$ | $`p=4`$ | product of the norms without the cancellation |
|---|---|---|---|
| KdV | 4.1, 12.7, 10.2 | 10.7, 16.9, 12.0 | about $`6\cdot10^4`$ to $`8\cdot10^4`$ |
| Benjamin–Ono | 0.88, 1.39, 0.80 | 1.14, 1.81, 1.03 | about $`10^4`$ |

The quotients stay bounded as $`N`$ grows, while the last column grows like $`N`$. The quantities in (57.6) and (57.8) stay bounded as well.

*Other numerical tests*

* `gradient_check.py` (Benjamin–Ono): (57.4) agrees with difference quotients of the gaps up to $`2\cdot10^{-6}`$ (largest $`|g_n|`$: 10.3), and the tail bound for $`\sum n|g_n|`$ holds with the constant 3.
* `finite_dim_test.py`: four degrees of freedom, 240 random initial values, many of them moved to exact simple or double resonances, times up to $`6/\varepsilon`$. The table shows the largest value of $`\sum n|I_n(t)-I_n(0)|`$. Solutions which left the region $`\max I_n<25`$ are not counted (at most 22 of the 240, and only in the second line of the table).

| $`\varepsilon`$ | 0.1 | 0.05 | 0.025 | 0.0125 | 0.00625 |
|---|---|---|---|---|---|
| hypotheses of Theorem 19 satisfied | 4.70 | 2.79 | 2.01 | 1.33 | 0.76 |
| indefinite $`D\Omega`$, (H2) violated | 69 | 73 | 72 | 67 | 65 |
| not Hamiltonian, (55.1) violated | 28.5 | 26.1 | 26.0 | 25.9 | 25.7 |

* `sim.py`: the two equations with a local perturbation, 24 initial values through the resonance $`\omega_1=0`$, times up to $`2/\varepsilon`$. The table shows the largest change (Benjamin–Ono: $`\sum_{n\le12}n|I_n(t)-I_n(0)|`$; KdV: maximum over the first 25 eigenvalues of $`-\partial_x^2+u`$ on functions of the double period).

| $`\varepsilon`$ | 0.08 | 0.04 | 0.02 | 0.01 | 0.005 |
|---|---|---|---|---|---|
| Benjamin–Ono | 0.96 | 0.43 | 0.30 | 0.29 | 0.22 |
| KdV | 0.47 | 0.34 | 0.22 | 0.17 | 0.10 |

A first run of the KdV simulation with time step 0.002 was numerically unstable, also for $`\varepsilon=0`$. The values above are from runs with the time steps 0.0008 (KdV) and 0.001 (Benjamin–Ono), in which the same quantities are constant up to $`4\cdot10^{-6}`$ for $`\varepsilon=0`$ up to time 100.

## 7. Sources, and what I did not check

*Read, at the places which are used:*

* [HK] G. Huang, S. Kuksin, arXiv:1309.1597v2: (1.2), Sections 3.2 and 3.3 with Theorem 3.2 and Remark 3.3, Problems 4.11, 4.12 and 4.18.
* [KMMT] T. Kappeler, A. Maspero, J.-C. Molnar, P. Topalov, arXiv:1502.05857v1: Section 1 with Theorem 1.1, Corollary 5.7.
* [GK] P. Gérard, T. Kappeler, arXiv:1905.01849v2: (1.2), Theorem 1, (2.1), (2.2), Remark 2.1, Corollary 5.1, Proposition 8.1 and (8.3) to (8.5).
* [GKT] P. Gérard, T. Kappeler, P. Topalov, arXiv:2109.08988v1: Theorem 1.1.
* [BG] D. Bambusi, P. Gérard, arXiv:2312.02833v1: (2.4) to (2.7).
* [H] G. Huang, arXiv:2610.34601v3: Section 1.3, Corollaries 7.5 and 7.6.
* [K] S. Kuksin, preprint, ETH Zürich 2002, doi 10.3929/ethz-a-004447062: (4.8), Problems 7.5 and 7.6.
* [KK] E. Korotyaev, S. Kuksin, arXiv:1110.4475v1: Remark 5 and the end of Section 1.
* Parts 6 to 9 of the series: 35.1, 39.1, 51.7 and the statements of Theorems 14 to 17. The statement (B) in 55.3 agrees with them.

*Not checked:*

* Theorem 18 (taken as given). Theorems 20 and 21 for KdV depend on it; Theorem 19 and the results for Benjamin–Ono do not.
* The proofs in the quoted papers.
* The bibliographic data.
* Priority. A short search for a statement like Theorem 19 or Theorem 21 gave nothing relevant, but it was too short to conclude anything.
