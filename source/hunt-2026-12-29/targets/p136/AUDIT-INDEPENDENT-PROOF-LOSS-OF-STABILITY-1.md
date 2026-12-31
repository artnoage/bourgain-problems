*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026, that had no part in writing the text. No human has checked it. The object is the original version of the text (now `INDEPENDENT-PROOF-LOSS-OF-STABILITY.md`), Theorem 1 and its corollary (Sections 1 to 5, 7 and 8). All findings are carried out in the published version, except that a list of the conditions "for small $`\varepsilon`$" (the last point of finding 5) was not added. sha256 of the original report: 208f533f1bfbcde13f50a399d96f2a8129916041c2a549d8bde1e5bcaa885665.*

# Audit 1 of the independent proof of the loss of stability (Theorem 1 and the Corollary: Sections 1 to 5, 7 and 8)

31 December 2026. Auditor 1, an AI agent. Object: `INDEPENDENT-PROOF-LOSS-OF-STABILITY.md`, first version (26240 bytes, sha256 eebdecff…c8fd15). I checked the hashes of the text and of its programs `check.py` and `sim2.py`. My part: Sections 1 to 5, 7 and 8, line by line. I read Section 6 as well, but it is not part of my verdict. I did not look for other reports on this text, and I did not open the other text on this subject.

## 1. Verdict

**Claim N is proved. I found no mathematical error and no gap.** The necessary changes concern wording only: one word in Theorem 1 (A), one phrase in Section 7, and the credits in Section 8.

| Item | Verdict |
|---|---|
| Lemma 1 | VALID |
| Lemma 2 | VALID |
| Section 3, definitions and (3.1) to (3.6) | VALID |
| Lemma 3, with (3.8) | VALID |
| (4.1) to (4.3) and Proposition 4 | VALID |
| Theorem 1 | VALID WITH MINOR FIXES (the word "formally" in the sentence on H in (A), finding 1; (H1), (H2), (B), (C) and all proofs stand as written) |
| Corollary (Claim N) | VALID |
| Section 7 | VALID WITH MINOR FIXES (finding 2) |
| Section 8 | VALID WITH MINOR FIXES (finding 3) |
| **My part as a whole** | **VALID WITH MINOR FIXES** |

## 2. Findings

**Finding 1. Theorem 1 (A): "$`\omega=\nabla H`$" is only formal. Minor.**
The sum $`H(I)=\sum\lambda_nI_n+\frac12\sum a_nI_n^2`$ is $`+\infty`$ at some points of $`K`$. Take one index $`n_j\in G_j`$ for each $`j`$, put $`I_{n_j}=c\,2^{-j}n_j^{-2s}`$ with $`0<c\le R^2`$, and $`I_n=0`$ otherwise. Then $`I\in K`$, but $`\lambda_{n_j}I_{n_j}\ge(\varepsilon_j^{-2}-r^2)\,c\,2^{-j}n_j^{-2s}\to\infty`$, because $`n_j\le 2m_j`$ and $`L_j\ge j^2`$. The same happens with the frequencies of Theorem 2. The opening lines and Section 7 use the same formula for $`H`$. Nothing depends on this: the proof uses only $`\omega_n=\lambda_n+a_nI_n`$ and $`A`$, and Claim N does not mention $`H`$.
Corrected text: "Here, formally, $`\omega=\nabla H`$ for $`H(I)=\dots`$ (the first sum converges for finitely supported $`I`$, but not on all of $`K`$; $`H`$ itself is not used), and $`A(I)=\mathrm{diag}(a_n)`$ is positive definite."

**Finding 2. Section 7, first bullet: "even if F is entire on h_s with bounded X". Minor.**
Read literally this is impossible, since a bounded entire map is constant. Proved is boundedness on bounded sets.
Corrected text: "even if $`F`$ and $`X`$ are entire on $`h_s`$ and bounded on bounded sets".

**Finding 3. Section 8: credits. Minor.**
The credit to Bourgain and Kaloshin is fair, and their result is described correctly as far as I can read it (see (i) below). Two sources should be added, and the parts of the paper of 2005 can be attributed.
- J. Bourgain, *On diffusion in high-dimensional Hamiltonian systems and PDE*, J. Anal. Math. 80 (2000), 1–35. The zbMATH review by B. Kruglikov (read on the MaRDI portal, item Q1580484) says: "At the end of the paper the author exhibits a diffusive Hamiltonian even in a finite-dimensional (though big) space, where a restriction on the $`\ell^2`$-bound comparing to the perturbation size $`\varepsilon`$ is violated." This is earlier than the paper of 2005.
- The coupling lemma of Herman, Marco and Sauzin with its "synchronisation" conditions, Lemma 3.1 in Bounemoura, arXiv:1006.2296v2: a coupling $`f\otimes g`$ acts on the first factor only when the second factor passes a given point. This is a forerunner of the clock and the pulses.
- In the paper of 2005 the first part (explicit examples) is due to Bourgain, the second to Kaloshin.

Optional: Lemma 2 is an inequality of Selberg applied to the vectors $`c_i^{\otimes d}`$ (E. Bombieri, *A note on the large sieve*, Acta Arith. 18 (1971), 401–404, Proposition 1). The text proves it itself, so this is only a courtesy.

**Finding 4. Section 7 does not compare the result with known stability theorems. Suggestion, not an error.**
A reader will ask for this. Possible text: "Theorem 1 does not contradict the known theorems of Nekhoroshev type for infinitely many degrees of freedom. Benettin, Fröhlich and Giorgilli (Comm. Math. Phys. 119 (1988), 95–108) assume independent Gaussian frequencies, a cubic pair interaction which decays rapidly, and small initial data localised near one site. Bambusi and Giorgilli (J. Statist. Phys. 71 (1993)) and Bambusi (see Pöschel, Nonlinearity 12 (1999), 1587–1600, Theorem 1.1) assume that essentially a fixed finite number of frequencies or modes is excited, and the smallness condition depends on them. Perfetti (Commun. Pure Appl. Anal. 5 (2006), 125–146) needs frequencies which grow very fast from each degree of freedom to the next. Here $`z^j`$ excites $`m_j+1`$ modes with clock frequencies in one interval $`[\Lambda_j,2\Lambda_j]`$, coupled by a polynomial of degree $`D_j+1`$, and $`m_j,D_j\to\infty`$."

**Finding 5. Notation. Trivial.**
- $`m`$ is the index in Claim N and also the number of clock modes. $`r`$ is $`R/4`$ and also the integration variable in the proof of (H3).
- In the opening lines, "uniformly convex" holds for the $`\ell^2`$ norm of the actions, not for the norm of $`E`$.
- "No other theorem is used": (B) also uses the standard fact that locally uniform limits of holomorphic maps are holomorphic and that their derivatives converge.
- It would help the reader to list the conditions "for small $`\varepsilon`$" once. By my evaluation all of them hold for $`\sqrt L\ge2\cdot10^4`$.

## 3. The delicate points

**(a) Theorem 1 gives Claim N exactly.**
- (H1): $`\Omega(I)=(a_nI_n)`$ is linear on all of $`E`$, and $`|\Omega(h)|_{E^*}=\sup_n n^{-2s'}a_n|h_n|\le|h|_E`$. So $`\Omega`$ is $`C^1`$ from $`E`$ to $`E^*`$, with constant derivative $`\mathrm{diag}(a_n)`$.
- (H2): $`\langle Ah,h\rangle=\sum a_nh_n^2`$ converges and is positive for every $`h\ne0`$ in $`E`$.
- (H3), continuity: $`F_j`$ and $`X^{(j)}`$ are polynomials in finitely many coordinates. By Lemma 3 the series converge uniformly on $`B`$, for $`X`$ in $`|\cdot|_s\ge|\cdot|_{s'}`$. So $`F`$ and $`X:B\to h_{s'}`$ are $`|\cdot|_{s'}`$-continuous.
- (H3), identity: with $`\partial F_j/\partial\bar z_n=iX^{(j)}_n`$ one gets $`\frac{d}{dr}F_j(R^\xi_rz)=2\,\mathrm{Re}\sum_n iX^{(j)}_n\,i\xi_n\bar z_n=-\sum_n\xi_n\,2\,\mathrm{Re}(\bar z_nX^{(j)}_n)`$. Sign and factor 2 are right. The sum over $`j`$ and the integral may be interchanged because $`\sum_n|\xi_n|\,2|z_n||X^{(j)}_n|\le2|\xi|_{E^*}|z|_{s'}|X^{(j)}|_{s'}`$ is summable in $`j`$, uniformly on $`B`$.
- Analyticity: both series converge uniformly on every ball of $`h_s\times h_s`$. So $`F`$ and $`X`$ are entire and bounded near $`B`$, and $`F`$ is real for $`w=\bar z`$.
- Quantifiers: one $`F`$, one set of frequencies, one sequence $`\varepsilon_j`$, index 1, $`\kappa=7R^2/16`$. Only $`j(b)`$ depends on $`b`$.

**(b) There is no circularity.** The order is: $`\varepsilon`$; then $`L,m,\mu,d,D,\Lambda,\tau,P,T'`$; then $`\nu_n`$; then $`\lambda_n`$ by (3.5), $`\gamma`$ and $`M`$; then the family; last $`F`$. $`\gamma`$ and $`M`$ may depend on the $`\nu_n`$, because (3.6) holds for every choice of $`\nu_n\in[\Lambda,2\Lambda]`$ and gives $`M\tau\le T'`$. $`\varepsilon_*`$ depends only on $`s,R,\lambda_1,a_1`$, since the other $`a_n`$ enter only through $`a_nn^{-2s}\le1`$.
I made my own list of all smallness conditions of Sections 3 and 4 and evaluated it in logarithmic scale for eight choices of $`(s,R,\lambda_1,a_1)`$, on a fine geometric grid up to $`\sqrt L=10^9`$. All hold for $`\sqrt L\ge2\cdot10^4`$. The last one to become true is $`T'\le\varepsilon^{-9/8}`$, at $`\sqrt L`$ between $`1.8\cdot10^4`$ and $`2\cdot10^4`$.

**(c) Lemmas 1 and 2 are correct.** The expectation is $`e^{-3i\Lambda t/2}\sin(\Lambda t/2)/(\Lambda t/2)`$. The variance of a variable in an interval of length 2 is at most 1. With $`x=\mu/8`$ for the real and the imaginary part, the deviation is below $`\sqrt2\mu/8<\mu/4`$ outside an event of probability at most $`4e^{-m\mu^2/128}`$. The number of grid points is at most $`1+8\Lambda T'/\mu`$, and $`2\Lambda\delta=\mu/4`$. Negative $`t`$ follow by conjugation. Lemma 2 is correct as written.

**(d) Lemma 3 is correct.** The function $`\bar q_i=\sum\bar u_nc_{i,n}/r^2`$ extends to $`\langle v,\bar c_i\rangle/r^2`$. So the vectors $`\bar c_i`$ are the right ones for $`v`$, and their Gram matrix is the conjugate one. $`M\le T'/\tau`$ follows from (3.6). The Hölder exponents satisfy $`\frac12+\frac{d-1}{2d}+\frac1{2d}=1`$, and $`\rho\,(2(\rho/r)^D)^{1-1/D}(2r^{-D})^{1/D}=2(\rho/r)^D`$. The weights give $`(2m)^{2s}PD=L^{-D}`$.

**(e) Equations (4.1), (4.2), (4.3) are correct.** I derived them by hand from $`F`$ and (1), and also checked them with 50 digits against numerical derivatives of $`F`$ (largest error $`1.5\cdot10^{-22}`$). The pulses push outwards because $`\varrho'=\frac{\varepsilon P}2\sum_i|q_i|^D\cos(\alpha-\theta_i)`$, and $`|\alpha-\theta_i|\le\Omega\tau`$ while pulse $`i`$ acts.

**(f) Steps 1 and 2 are correct.**
- Step 1: $`\varrho\le0.755R+1.01\gamma\le0.76R`$ in all boxes. The box sizes are controlled by $`\varepsilon\tau T'\le8\varepsilon^{15/8}m^{1/4}`$ and $`\varepsilon\tau T'^2\le8\varepsilon^{3/4}m^{1/4}`$. Every $`𝒜(x)`$ is admissible.
- Continuation: all estimates are used only where (4.5) is known. They give strictly more than (4.5), namely $`\varepsilon^{1/2}/8`$ against $`\varepsilon^{1/2}/4`$, and $`0.76R+2\varepsilon\tau<0.77R`$.
- (b): for $`i'\ne i`$ the time difference lies between $`\tau/2`$ and $`M\tau\le T'`$, so (3.4) applies.
- (c): $`\alpha-\theta_i`$ equals $`(\lambda_1+a_1\varrho_i^2)(t-t_i)`$ plus an integral of size $`O(\varepsilon\tau)`$, so it is at most $`\Omega\tau`$.
- (d), (e): the constants $`C_1=3R\Omega/r^2`$, $`4C_1`$ and $`2C_1(1+2r^2T')`$ are right.
- Final error: by (3.6), $`\frac{\varepsilon P}2\tau\le4\sqrt D\,\gamma/\mu`$, so the error is at most $`28D^{3/2}\varepsilon^{1/2}\mu^{-1}\gamma\le\gamma/100`$.

**(g) Step 3 is correct.** $`\Phi`$ maps $`𝒦`$ into itself by Step 2. It is continuous, because the solutions stay in a compact part of $`\{\varrho>0,J_n>0\}`$ and $`𝒜(x)`$ is continuous in $`x`$. At any fixed point, induction over $`i`$ shows that the solution for the single family $`𝒜(x)`$ passes through all $`x_i`$. Uniqueness of the fixed point is not used.

**(h) Section 5 is correct.** On the orbit of block $`j`$ the clock variables of every other block vanish. $`F_{j'}`$ has degree $`D_{j'}\ge2`$ in them, so all its first derivatives vanish there, including the one with respect to $`\bar z_1`$. The sums converge on every bounded set, since $`\rho/(rL_j)\le\frac12`$ for large $`j`$ and $`D_j\ge120j`$. The values are right: $`(R/4)^2=R^2/16`$, $`0.745^2=0.555\ge\frac12`$, $`|z|_s^2\le0.656R^2`$, and $`T_j=M_j\tau_j\le T'_j`$.

**(i) There is no contradiction to a known theorem.** What I read (all on 31 December 2026), and which hypothesis fails here:

| Theorem | Hypothesis that fails |
|---|---|
| Benettin–Fröhlich–Giorgilli, Comm. Math. Phys. 119 (1988), Theorem, with (1.3), (1.5), (1.10) | Small data localised near one site, cubic pair interaction with rapid decay, independent Gaussian frequencies. Here the clock carries $`\sum n^{2s}I_n=R^2/16`$ at sites $`m_j,\dots,2m_j-1\to\infty`$, and the degree tends to infinity |
| Bambusi–Giorgilli, J. Statist. Phys. 71 (1993) (version on Giorgilli's page) | Finite number of frequencies. The authors call the complete extension of Nekhoroshev's theorem to infinite systems "still an open problem" |
| Bambusi, in Pöschel, Nonlinearity 12 (1999), Theorem 1.1 | Fixed finite set of $`n`$ excited modes, smallness depending on this set, exponent $`1/(2n)`$. Here $`n=m_j+1\approx e^{\sqrt{L_j}}`$, so $`\varepsilon_j^{1/(2n)}\to1`$ and such an estimate is empty |
| Perfetti, Commun. Pure Appl. Anal. 5 (2006), Introduction | Each frequency has size about $`\exp(O(\omega^{1/2}))`$, where $`\omega`$ is the preceding one. Here $`m_j`$ frequencies lie in one interval $`[\Lambda_j,2\Lambda_j]`$ |
| Nekhoroshev's theorem in dimension $`n`$ | Needs $`\varepsilon\ll e^{-n}`$ at least (Bounemoura, Introduction). Here $`n\gg\log1/\varepsilon_j`$ |

The result also agrees with stability on times $`M/\varepsilon`$ with fixed $`M`$, because $`\varepsilon_jT_j\ge R/P_j\to\infty`$. The same bound shows that "the time is $`\varepsilon^{-1-b_j}`$" in Section 7 is a fair statement and not only an upper bound.
In Sections 7 and 8 only the phrase in finding 2 is stronger than what is proved. The abstract of Bourgain–Kaloshin (ISTA record 8516) and items 1 to 3 of Bounemoura's Introduction confirm the description in Section 8: size $`\varepsilon_n\sim e^{-n}`$, time $`\varepsilon_n^{-1}`$, and $`\varepsilon_n^{-1-c}`$ for every $`c>0`$ for the analytic example of the first part.

**(j) My own program confirms the growth $`M\gamma`$.** It integrates (1) in the original variables $`z_n`$, with the weights $`n^s`$, all pulses present and one fixed family, from $`|z_1|=R/4`$ to about $`0.75R`$ ($`R=1`$, $`a_1=1`$). The parameters are far from the range $`\sqrt L\ge2\cdot10^4`$ of the proof. So the runs test the equations and the mechanism, not the estimates, and numerical evidence is not proof.

| s, λ₁, Λ | m, D, M | aₙ | final $`\lvert z_1\rvert`$ | R/4+Mγ | growth/(Mγ) | clock actions, relative change | final $`\lvert z_1\rvert`$ with random θᵢ |
|---|---|---|---|---|---|---|---|
| 0.05, 0.3, 100 | 80, 20, 150 | 1 | 0.747409 | 0.751672 | 0.9915 | −0.35 to 0.57 | 0.251 |
| 0.05, 0.3, 5000 | 80, 20, 150 | 1 | 0.751581 | 0.751672 | 0.99982 | within 0.0093 | 0.233 |
| 0.3, 2, 2·10⁵ | 80, 20, 600 | n^0.5 | 0.750397 | 0.750417 | 0.99996 | within 0.0102 | 0.244 |
| 0.05, 20, 2·10⁴ | 80, 20, 2000 | 1 | 0.751828 | 0.750125 | 1.0034 | −0.078 to 0.063 | 0.257 |
| 1, 1, 10⁸ | 100, 24, 400 | n^1.5 | 0.750197 | 0.750626 | 0.99914 | within 0.0223 | 0.250 |

In all runs $`|\varrho(i\tau)-R/4-i\gamma|\le0.0086\,i\gamma`$ (the text allows 0.01), and the autonomous orbit meets the points $`x_i`$ up to $`5\cdot10^{-14}`$. In the fourth run $`z_1`$ turns by about 32 radians, so the phases $`\theta_i`$ really matter. The two scripts of the author reproduce the numbers of Section 9.

**General points.** No constant is used before it is chosen, and none depends on something it must not depend on. I found no unstated smallness or genericity assumption. The quoted theorems (Hoeffding, Brouwer, dependence of solutions on parameters) are used with their hypotheses satisfied. I also tried to break the statements by computation. Lemma 1 at the smallest admissible $`m`$: 120 random choices, no failure. Lemma 2: 20000 random and adversarial cases, largest ratio 1 (equality for a single vector). Lemma 3 with independent $`w`$ and maximisation: at most 0.51 of the bounds. Step 2 at random points of the boxes, not only at the fixed point: the increment of $`\varrho`$ is $`\gamma(1+O(D\delta))`$, where $`\delta`$ is the size of the boxes.

## 4. Second derivation of the most critical step

The most critical step is that one fixed perturbation must contain centres which lie on the orbit that it generates (Steps 2 and 3 of Proposition 4). I checked it in two independent ways.

**4.1 The energy balance of one pulse connects (4.1) with (4.2).** Put $`x=t-t_i`$, $`\omega_0=\lambda_1+a_1\varrho^2`$, and take the unperturbed clock, so that $`q_i=K(x)`$ and $`\mathrm{Im}[e^{i\theta_i}y]\approx-\varrho\omega_0x`$.
- By (4.1) the energy of mode 1 grows during the pulse by $`2\omega_0\varrho\gamma`$.
- By (4.2), $`n^{-2s}J_n'=-\frac{\varepsilon PD}m\,\varrho\omega_0\,x\,|K|^{D-2}\,\mathrm{Im}(Ke^{i\nu_nx})`$. Moreover $`\sum_n\mathrm{Im}(Ke^{i\nu_nx})=0`$ and $`\sum_n\nu_n\mathrm{Im}(Ke^{i\nu_nx})=-\frac m2(|K|^2)'`$.
- So the energy of the clock changes by $`\varepsilon P\omega_0\varrho\int x\,(|K|^D)'\,dx=-2\omega_0\varrho\gamma`$, up to a boundary term with the factor $`\mu^D`$.

So the two equations agree in sign and in the factor $`D`$. The clock can pay with relative changes $`O(m^{2s}/\Lambda)`$ of its actions, because its frequencies are spread over $`[\Lambda,2\Lambda]`$. For the full autonomous system $`H+\varepsilon F`$ and $`\sum_{n\in G}|z_n|^2`$ are exact first integrals. In the second run above their relative drift is below $`10^{-9}`$, and mode 1 gains 0.3082999 while the clock loses 0.3083001.

**4.2 The fixed point follows without Brouwer's theorem, by contraction.** For $`x'\in𝒦`$ define $`W=\Psi(x')`$ by $`W_0=x_0`$ and the following rule. $`W_{i+1}`$ is the position at time $`(i+1)\tau`$ of the solution of (4.3) which is at $`W_i`$ at time $`i\tau`$, for the family given by (4.4) with $`W_i`$ in place $`i`$ and $`x'_{i'}`$ in the places $`i'\ne i`$. Step 2 applies literally to this family. So $`\Psi:𝒦\to𝒦`$, and $`\Psi(x)=x`$ holds exactly when $`\Phi(x)=x`$.

*Main point.* Use the relative variables $`\bar\alpha=\alpha-\alpha_i`$ and $`\bar\varphi_n=\varphi_n-\varphi_n^{(i)}`$, taken from $`W_i`$. Then pulse $`i`$ depends only on $`(\varrho,\bar\alpha,J,\bar\varphi)`$ and on $`(\varrho_i,J^{(i)})`$. The absolute phases enter only through the other pulses. These and their first derivatives are at most $`C\varepsilon^9`$, by (3.2).

*Notation.* Compare $`x'`$ and $`x''`$ at distance $`\Delta`$, measured by the maximum over $`i`$ of $`|\delta\varrho_i|/R+\max_n|\delta J_n^{(i)}|/\sigma_0^2+|\delta\alpha_i|+\max_n|\delta\varphi_n^{(i)}|`$. For the $`i`$-th points of $`\Psi(x')`$ and $`\Psi(x'')`$ let $`\mathrm{act}_i`$ be the part of this expression with $`\varrho,J`$, and $`\mathrm{ph}_i`$ the part with $`\alpha,\varphi`$. $`C`$ depends only on $`s,R,\lambda_1,a_1`$.

*Estimates in segment $`i`$.* Let $`e(t)`$ be the difference of the two solutions in the relative variables, measured in the same way. So $`e(i\tau)=\mathrm{act}_i`$.
- $`|\delta\varrho'|\le C\varepsilon PD\,|q_i|^{D-1}(e+\mathrm{act}_i)+C\varepsilon^9(e+\mathrm{act}_i+\mathrm{ph}_i+\Delta)`$.
- $`\max_n|\delta J_n'|/\sigma_0^2\le C\varepsilon D\,[\tau(e+\mathrm{act}_i)+|\delta\bar\alpha|]+C\varepsilon^9(e+\mathrm{act}_i+\mathrm{ph}_i+\Delta)`$.
- $`|\delta\bar\alpha'|+\max_n|\delta\bar\varphi_n'|\le C(e+\mathrm{act}_i)+C\varepsilon^9(e+\mathrm{act}_i+\mathrm{ph}_i+\Delta)`$.

By Hölder's inequality and (3.6), $`\int|K|^{D-1}\le(4\sqrt D/\mu)^{1/D}\int|K|^D\le2\int|K|^D`$. Here $`|q_i|`$ is the larger of the two values. It satisfies $`|q_i|^{D-1}\le|K|^{D-1}+6D\varepsilon^{1/2}`$, and the second term is negligible by (3.6). So the coefficient in the first line has integral at most $`CD\gamma`$. It follows that $`e\le2\,\mathrm{act}_i+\varepsilon^9(\mathrm{ph}_i+\Delta)`$ and $`|\delta\bar\alpha|+\max_n|\delta\bar\varphi_n|\le C\tau\,(\mathrm{act}_i+\varepsilon^9(\mathrm{ph}_i+\Delta))`$.

*Recursion.* With $`\kappa_1=C(D\gamma+\varepsilon D\tau^2+\varepsilon^9\tau)`$,
```math
\mathrm{act}_{i+1}\le(1+\kappa_1)\,\mathrm{act}_i+C(\tau+\kappa_1)\,\varepsilon^9(\mathrm{ph}_i+\Delta),\qquad \mathrm{ph}_{i+1}\le\mathrm{ph}_i+C\tau\,(\mathrm{act}_i+\varepsilon^9(\mathrm{ph}_i+\Delta)),\qquad \mathrm{act}_0=\mathrm{ph}_0=0.
```
Since $`M\gamma\le R`$ and $`M\tau\le T'`$, we have $`M\kappa_1\le C'D`$, and $`e^{C'D}\le\varepsilon^{-1/8}`$ because $`D\sim120\sqrt L`$. Hence $`\max_i\mathrm{act}_i\le\varepsilon^{7.5}(\max_i\mathrm{ph}_i+\Delta)`$ and $`\max_i\mathrm{ph}_i\le\varepsilon^6(\max_i\mathrm{ph}_i+\Delta)`$.

*Conclusion.* $`\Psi`$ is a contraction with constant at most $`4\varepsilon^6`$. By Banach's theorem it has a fixed point, which is even unique. This gives Step 3 independently of Brouwer's theorem. In the numerical example with 120 pulses, a change of the whole family by $`\delta`$ changes $`\Psi`$ by about $`2`$ to $`3\cdot10^{-9}\,\delta`$.

## 5. What I did not check

- I could read neither Bourgain–Kaloshin (2005) nor Bourgain (2000) in full, only the abstract, the review and Bounemoura's description. Benettin–Fröhlich–Giorgilli I read in a scanned text with recognition errors.
- Section 6 (Theorem 2): I followed the argument once, including the interpolation (6.2), (6.3), the bound of $`\chi`$, the claim (d'), the boxes and the disjointness of the blocks, and saw no error. This is not a verdict.
- I made no systematic search for priority.

## 6. Files

In the folder `checks/loss-of-stability-audit-1`: `signs.py` (signs, 50 digits); `consts.py` (smallness conditions); `lemmas.py` (tests of Lemmas 1 to 3); `block.cpp` and `block.py` with `run0.txt` to `run4.txt` (simulations); `segment.py` (Step 2 at arbitrary points of the boxes); `contraction.py`, `perpulse.py`, `integrals.py` (Section 4), and their outputs.
