*Written by an independent AI agent (Grok Bot using Grok Build) about the text in `NOTE-DIMENSION-3.md` of this folder (the published file has an additional heading with the corrections, so its line numbers are shifted). This report covers Sections 2.1 to 2.3, Section 11, Appendix B and the comparison with the literature. See `AUDIT-1-DIMENSION-3.md` and `AUDIT-2-DIMENSION-3.md` for the rest. The programs are in `checks-dimension-3/audit-3`. No human has checked the proof or this report.*

*Display version of 31 December 2026: the formulas are written in the form that GitHub shows without damage. The content is unchanged.*

# Audit C: loss-free ℓ<sup>2</sup> decoupling for the paraboloid in 𝐑<sup>3</sup>, 2 ≤ p < 4 (P344, n = 3, v1)

Part: Appendix B with Sections 2.1-2.3, Section 11, comparison with the literature. 30 December 2026.
Object: `NOTE-DIMENSION-3.md`, version 1, sha256 `bb865e99fca3f41c3dac240e60213e0bdebab9686028d96d11cbd3a90fa2d890` (checked). "l. N" means line N of that file.

## 1. Verdict

**VALID WITH MINOR FIXES.**

* The mathematics of my part (Sections 2.1-2.3 and Appendix B) is correct, and it is complete as a proof that stands on its own. No statement, no constant and no step has to be changed. I found no hidden power of $`\rho^{-1}`$, no logarithm, no dependence on the number of caps, and no circular choice of constants.
* The fixes concern credits and wording only. F1-F3 below should be made. F4-F8 are optional.
* I also read Sections 3-10 and Appendix A completely, several times, and found no gap there. Their detailed audit belongs to the two other referees, and the theorem as a whole rests on it too.
* I found no earlier and no simultaneous proof of Theorem 1.

I re-derived every displayed formula and every lemma of my part line by line.

## 2. Findings

None of these touches the mathematics.

**F1. Wrong name** (l. 719-720). "X. Du, arXiv:2612.14426v1": the author is Jiahan Du.
*Write:* "J. Du, arXiv:2612.14426v1". Also give a reference for "Guth, Maldague and Wang": arXiv:2009.07953.

**F2. Credit for the restricted inequality** (l. 718). The inequality with masses and energies and Lemma 2.1 are credited to the note and, through it, to Wang and Yang. An inequality with $`\sum\|f_\theta\|_\infty^2`$ and $`\sum\|f_\theta\|_2^2`$ on the right is already in Guth-Maldague-Wang, arXiv:2009.07953v1, Theorem 1.2 ($`n=2`$, $`L^6`$, with a power of a logarithm) and in J. Du, Theorem 1.2 ($`n=2`$, weak type, the same class of caps with $`L,A_0`$). The passage to decoupling by interpolation with weights is Du, Section 5. The project's own paper of 29 December says this in its introduction.
*Write:* "The restricted inequality with a sup-norm mass and an $`L^2`$ energy is the form used for $`n=2`$ by Guth, Maldague and Wang (Theorem 1.2) and J. Du (Theorem 1.2); the reduction Lemma 2.1 follows Du, Section 5. The norm $`\|\cdot\|_*`$ and the recursion in $`𝐑^n`$ with additive masses and energies: the project's note."

**F3. What was known** (Sections 1 and 11). Three facts are missing.

1. K. Yang, arXiv:2612.31158v1, Theorem 1.5: for exponential sums on the square torus $`𝐓^2`$ the estimate without loss holds for all 2 ≤ p < 4. This is the periodic predecessor of the full range. The object cites Yang only for the recursion.
2. The bound for all $`p<\frac{2(n+1)}{n-1}`$ is stated as a conjecture in Guth-Maldague-Wang (Introduction) and in Oliveira-Ramos, arXiv:2612.38022v1, Conjecture 1.1. Oliveira and Ramos also prove the upper bound at $`p=4`$ (Corollary 1.4).
3. The monotonicity under heat flow for products of transversal functions, which is behind Lemmas B.3, 5.2 and 6.1, goes back to Bennett, Carbery and Tao, arXiv:math/0509262v1, Sections 3 and 4. Yang says so; the object does not mention it.

**F4. Theorem 7.1** (l. 509) is attributed to Lai and Xu, Theorem 1.2. Their theorem is for scalar functions; the Hilbert-valued case is proved in A.1. *Write:* "for scalar functions Lai and Xu, Theorem 1.2; for Hilbert-valued functions see A.1". Optional.

**F5. After (B.7)** (l. 888): "for $`r=2`$ this requires that $`b_2`$ is small" is not needed. With $`x=D_1-D_2`$, $`x'=D_1'-D_2'`$ we have $`D\cdot BD'=b\,xx'+D_3D_3'`$ and $`xx'\ge-\frac14(x-x')^2`$. So a small ball $`𝒟`$ is enough for every $`b\le1`$. The condition $`b_2^0\le\frac12`$ is used only for $`\|B\|\le1`$ (B.5). Harmless.

**F6. Lemma 4.2(a)** (l. 340): say which $`r`$ is used, for instance $`r\in2^{𝐙}`$ with $`\frac12\min(R,r_+)<r\le\min(R,r_+)`$. Then $`r\ge s/8`$ and $`C(1+R/r_+)`$ slabs suffice. Cosmetic.

**F7. The letter $`\mu`$** is "absolute" in l. 134 and Lemma 6.1, "depending on $`p`$ only" in Section 3.5, and Appendix B has its own $`\mu(p)`$ in B.2. All uses are correct, and the order of constants in Section 2.3 only needs that $`\mu`$ does not depend on $`\sigma`$. Use one wording, and another letter in Appendix B. Cosmetic.

**F8. Size of the constant** (l. 708): "not explicit (Lemma B.4 is proved by compactness)" is correct. It can be improved: Section 7.1 below replaces the compactness step by a quantitative one, so the constant is effective in principle. Optional.

## 3. Sections 2.1-2.3, line by line

* **$`K(\rho)<\infty`$.** $`\|F\|_\infty^2\le\#\Theta\,m`$ and $`\|F\|_2^2\le\#\Theta\,E`$ give $`K\le(\#\Theta)^q`$. So every absorption of $`\tau K`$ is legitimate at fixed $`\rho`$.
* **Lemma 2.1.** Correct. For $`|u|\le1_A`$ one has $`m\le C\sum a_c^2`$ and $`E\le C\nu(A)`$. The $`L^2`$ bound uses that the enlarged caps overlap $`O(L^2)`$ times. Both bounds are uniform in $`(a_c)`$, so the interpolation constant is too, and $`\sum_ca_c^{2-p}\|f_c\|_p^p=A^p`$. The use of $`(p_0,2L,2A_0)`$ with $`p_0>p`$ is covered by the hypothesis.
* **(2.2).** Exact: $`w-w'=\big(e_i/C_i+g+g'\big)\cdot(z-z')`$.
* **Lemma 2.2** (a), (b), (c): correct, also for $`\|\cdot\|_*`$ (apply (c) for each fixed $`v`$).
* **(2.3).** With $`h^\omega(x)=e(\zeta^\omega\cdot x)f^\omega(T^{𝖳}x)`$ the spectra lie in $`\theta(c_\theta)`$, the mass does not grow, and both $`\int|F|^p`$ and $`E`$ are multiplied by $`|\det T|^{-1}`$.
* **Definition 2.3.** (S2) is consistent with the form of a wave: comparing derivatives gives (first two rows of $`T`$) $`=D_0ℒ^{𝖳}`$.
* **Order of the parameters.** $`b_*(p)\to\kappa(p,b_*)\to\sigma(p,\kappa)\to\varepsilon,\lambda`$. I checked each condition on $`\kappa`$ in l. 133-134. None involves $`\sigma`$: in Lemma 2.6(c) the factor $`\sigma^2`$ cancels, and $`\mu`$ in Lemma 6.1 depends only on the fixed number $`a'`$.
* **Theorem 1 from 2.4 and 2.5.** With $`\tau=\frac14`$, then $`\tau=1/(4C_{1/4}+4)`$, one gets $`K\le C+\frac12K`$. $`K`$, $`M_r`$, $`M^\sharp`$ belong to the same $`\rho`$ and the same $`\Theta`$, so there is no induction on $`\rho`$.
* **Lemma 2.6.** (a) constant $`b_*^{-3}`$; (b) $`|t|(b_*^3-4\kappa)\le|w-w'|+2|y|`$; (c) $`\sigma^2(b_*^4-3\kappa_1b_*^{-2})`$. All correct.
* **"From Theorem 1 to (3)"** (l. 27-32): the tiling by the centres with $`j\equiv N'`$ mod 2, the shear and the limit $`\epsilon\to0`$ are correct.

## 4. Appendix B, line by line

**B.1.** Lemma B.1: (W1)-(W4), (S2) hold with $`D_0=A`$, $`s=\Lambda\rho/(2A)`$. $`\Lambda`$ must be large in terms of $`L,A_0,\varepsilon_1,\lambda_1,A`$, which are fixed. The symbol estimate gives $`\|f_c\|_*\le C\|f_c\|_\infty`$ with an absolute constant. The derivation of Proposition 2.4 from B.1 and B.2 is not circular: the tolerances of rank 2 and then of rank 1 are fixed before any $`\tau`$; then $`\tau_1`$ is chosen, then $`\tau_2`$ depending on $`C_{\tau_1}`$.

**B.2.** (B.2) is (4.2) with $`g_0=0`$, $`C_i=1`$. $`\Phi\le S^q(f_i/S)^\gamma`$ for each $`i`$, (B.3) with the factor $`\nu^{a-\gamma}`$, $`ℰ\le CKE`$, $`\|S(t_*)\|_\infty\le C_\vartheta`$ and the bound of the part $`t\ge t_*`$ are correct.
Lemma B.3: $`(\partial_t-\Delta)\Phi=\Phi\sum_mQ`$ is exact. $`Q>0`$ on $`\{\xi_{i_0}=0\}`$, $`\xi\ne0`$, if and only if $`(r-1)a<1`$. For $`r=1`$ we have $`a=q>1`$ and $`Q=-a(a-1)\xi^2<0`$; this is harmless, because then the bad square $`\xi_{i_0}^2`$ is the only one and is treated in every direction. The choice $`\eta\to(\mu,c_1')`$ works. The error $`s^4t_*KE`$ is at most $`\vartheta KE`$.

**B.3.** Lemma B.4, Steps 1-4: correct. I checked the comparison of $`\sqrt{P_\tau G_0^2}`$ with $`G_0`$, Duhamel's formula ($`e_0`$ is bounded on $`[t,4t]`$), the two cases $`\Phi(4t)>4\Phi(t)`$ and $`\le`$, the $`O(\log 2R_1)`$ doublings with the Chebyshev weights, the growth bound, the weak limits $`H_i^\infty`$ with spectrum in $`\{\xi_j=0\}`$, and both cases $`D_\infty=0`$ and $`D_\infty>0`$. The lemma is about arbitrary bounded, integrable, smooth functions $`u_i\ge0`$, so its constants depend on $`p,\zeta_0,c_1'`$ only.

**B.4.** The passage to (B.6), the use of $`S^{q-2}`$, (B.7) (see F5) and (B.8) are correct.

**B.5.** $`U_h^\sharp`$ is a wave of mass $`\le Cm_h`$ and energy $`\le CE_h`$. (B.10) needs $`H-3>2G`$, which holds. With $`\delta\le c_{𝒟}/(100C_{𝒟})`$, $`L_0\ge16C_{𝒟}`$, $`L_1\le c_{𝒟}/(32C_{𝒟})`$, $`20\delta<L_1`$ the tree works; the two children of a parent are separated by $`D\cdot(y-y')\ge\frac14c_{𝒟}R`$. (B.11): the powers of $`𝔪(A)`$ match, since $`1-q=-(q-1)/q'-(q-1)/q`$. The costs in (a), (b), (c) are right.

**B.6.** (B.12), (B.13), the discarded part, the set Exc and the kept part are correct. The total power of $`S`$ is $`q-2+2-𝗉-(r-1)𝗉/2=0`$. The final sum is $`\sum_R(\sqrt{a_Re_RE}+a_RE)\le C'E`$.

**B.7.** (B.14), (B.15), (B.16) are exact consequences of (2.2). The suprema over $`v`$ (one-dimensional Sobolev inequality) and the functions $`\varphi_\nu`$ as coordinates of the Hilbert space keep mass and energy additive. (B.17)-(B.19) and the constants $`C^{new}=1,1,R`$ are exact. (W1) needs $`\delta\le c\kappa_{r+1}\sigma_r^2`$ and $`\varepsilon_r\le\min(\delta,\varepsilon_{r+1}\beta_0^2\sigma_r^2)`$; (W2) needs $`\lambda_r\le c\beta_0\sigma_r\lambda_{r+1}`$; (W3) needs $`\beta_0`$ small. All conditions go in one direction.

**B.8.** Both matrices are correct; see (d) below and Section 7.3.

I also compared Appendix B with the project's note and with `AUDIT_OF_NOTE.md`. All corrections which concern the ranks 1 and 2 are incorporated.

## 5. The points which needed the most care

**(a) Energy inequality.** (B.1) holds for $`r=1`$ always and for $`r=2`$ exactly if p < 4. At the end time the loss is $`\int S(t_*)^q\le C_\vartheta E`$, without $`K`$, because (W3) makes $`S(t_*)`$ bounded. The other losses are $`C\vartheta KE`$ and $`C\nu^{a-\gamma}KE`$. Nothing depends on $`\rho`$ or on the number of scales between $`s`$ and 1.

**(b) Detection.** A frequency $`\zeta=z-z'`$ with $`|\zeta|\sim R`$ is used only if $`\zeta/R\in𝒟`$, so $`|\zeta_V|\ge cR`$. Then $`|g-g'|\le C_{𝒟}R`$ and $`D\cdot(g-g')\ge c_{𝒟}R`$. So a pair of labels at distance $`\varrho`$ is used only at scales $`R`$ comparable to $`\varrho`$, that is, at $`O(1)`$ dyadic scales. Pairs with small $`\zeta_V`$ are never used; Lemma B.3 takes care of these directions.

**(c) Windows, layers, compactness, constants.** The time integral in $`ℰ`$ is bounded by $`\int S(0)^q`$. Apart from it two sums over all scales occur: $`\sum_A(x_A𝔢(A_+))^{1/q'}𝔢(A_-)^{1/q}`$ in one layer, and $`\sum_Ra_R`$. Both are bounded by the tree lemma, not by the number of scales (Section 7.2). The class used in the compactness argument is weakly compact: after rescaling to $`t=1`$, $`x=0`$ the functions have the uniform bound $`C(1+|y|)^C`$ and the uniform bounds (B.5), and $`|\partial_jL_i(0)|\ge c_1'`$ survives in the limit because the convergence is locally uniform with derivatives. Nothing in this class refers to $`\rho`$, caps, $`K`$ or tolerances. The tolerances do not depend on $`\tau,\vartheta,\nu,\omega_*,\alpha_1,Y,H_0,H_1`$. This is essential; see the remark in Section 7.4.

**(d) Matrices.** Rank $`1\to2`$: $`ℒ_{new}`$ has the rows $`-b^{1/2}\hat e`$, $`b^{1/2}\hat e`$, $`\hat e^\perp`$ with $`b=\sigma_1^2/(4|d_0'|^2)`$, and $`c\le|d_0'|\le C`$ gives $`c(p)b_2\le b\le b_2`$. Rank $`2\to3`$: the minors $`\{i,k\}`$ and $`\{k,3\}`$ of $`ℒ_1`$ are $`\pm b^{1/2}/𝗁_3+O(\kappa_2)`$, the third one is $`O(\kappa_2)`$. So $`b_*`$ depends on $`b_1`$ and $`p`$, hence on $`p`$ only, and $`\sigma=\sigma_2\le b_*\kappa^{1/2}`$ depends on $`p,\kappa`$ only. (S1) and (S2) hold for the numbering $`i\to1`$, $`k\to2`$, new $`\to3`$. The condition used is $`(r-1)p/r<2`$ for $`r=1,2`$, that is p < 4.

**(e) Final inequality.** For each rank $`M_r\le C_\vartheta+(C\vartheta+C\nu^{a-\gamma}+C_\nu\tau')K+C_{\nu,\tau'}M_{r+1}`$. One chooses $`\vartheta`$, $`\nu`$, $`\tau'`$, then $`\omega_*`$, $`(\alpha_1,Y)`$, $`H_0`$, $`H_1`$. All these numbers depend on $`p`$, $`\tau`$ and the fixed tolerances. So $`C_\tau`$ does not depend on $`\rho`$, $`\Lambda`$, $`\#\Theta`$ or $`K`$.

## 6. Attempts to break the theorem or the proof

$`N`$ is the number of caps in one direction, $`\rho=1/N`$.

| Example | What happens |
|---|---|
| Full lattice, constant coefficients, all in phase | $`\int\lvert F\rvert^p\sim m^{q-1}E`$ for p < 4: extremal up to a constant, no growth with $`N`$. At $`p=4`$ exactly one factor $`\log N`$ (numbers in Section 8) |
| One bush: a wave packet from each of the $`N^2`$ caps through one point | $`\int\lvert F\rvert^p/(m^{q-1}E)\sim N^{-\min(p-2,\,4-p)}`$, times $`\log N`$ at $`p=3`$: tends to 0 |
| Caps on a line | After a shear this is the parabola; no loss for all $`p<6`$ by Du's theorem |
| Caps on a parabola-like curve or a circle | Cut it into $`O(1)`$ arcs with almost parallel chords. If $`z_1+z_2=z_3+z_4`$ and the four points belong to caps with the same sum of heights up to $`O(\rho^2)`$, then $`(z_1-z_3)\cdot(z_1-z_4)=O(\rho^2)`$. An arc contains no such near-rectangle except trivial ones, so $`L^4`$ orthogonality has bounded overlap: no loss for $`p\le4`$ |
| Random signs | Square function and Minkowski's inequality: no loss |
| Hilbert values, different phases in each component | Theorem 1 for scalar functions implies the Hilbert-valued one with the same constant by Gaussian randomisation, so there is no new obstruction. In the proof all bounds are uniform in $`\omega`$ |
| Many scales active at one place | Mass halved at every scale: after $`n`$ scales the layer is $`2^{-n}`$ and gains $`2^{-n(q-1)}`$. A small part $`x_A`$ split off at many scales: $`\sum x_A\le1.2`$ in each layer. No logarithm in either case |
| Would the proof show something false? | At $`p=4`$ three steps fail at the same time: (B.1) for $`r=2`$, the gain $`\alpha^{-c_{\rm cut}(4-p)}`$, and $`q<2`$. For the hyperbolic paraboloid $`B`$ is indefinite and (B.7), Lemma 2.6(c) and Appendix A fail; the statement is false there |

## 7. Second derivations

### 7.1 The detection lemma without compactness

This replaces Step 4 of Lemma B.4 for $`r=1,2`$. Keep Steps 1-3. Take a point $`(t,x)\inℬ_j`$ with $`D>0`$ which remains after them. Scale so that $`t=1`$, $`x=0`$, $`f_i(1,0)=1`$. Put $`k_i=f_i(\frac12,\cdot)`$, $`\ell_i=f_i(1,\cdot)=P_{1/2}k_i`$. With constants $`C_1`$ and $`G'=2G+3`$ depending on $`p,\zeta_0,c_1'`$ only, Steps 1-3 and (B.5) give:

1. $`k_i(y),\ell_i(y)\le C_1(1+|y|)^{G'}`$, $`D\le C_1`$, and $`|\partial_j\ell_i(0)|\ge c_1'D`$ for every $`i`$;
2. for dyadic $`R_1\ge1`$ the averages of $`\min(1,|\log k_i(y)|^2)`$ over $`|y|\le R_1`$ and of $`\min(1,|\log\ell_i(\upsilon e_j)|^2)`$ over $`|\upsilon|\le R_1`$ are $`\le C_1D^2\log^4(2R_1)`$;
3. the average of $`|\prod_i\ell_i(\upsilon e_j)^{a/2}-1|^2`$ over $`|\upsilon|\le R_1`$ is $`\le C_1D^2\log^4(2R_1)`$.

Let $`\chi\in C_c^\infty((-2,2))`$ be even, $`\chi=1`$ on $`[-1,1]`$. For $`N\ge1`$ write $`\ell_i=\ell_i^{low}+\ell_i^{mid}+\ell_i^{high}`$ with the multipliers $`\chi(N\xi_j)`$, $`(1-\chi(N\xi_j))\chi(|\xi|/N)`$, $`(1-\chi(N\xi_j))(1-\chi(|\xi|/N))`$.

* *Middle part.* $`\ell_i^{mid}(\upsilon e_j)`$ and $`\partial_j\ell_i^{mid}(0)`$ have the form $`M_t*u_i(x)/f_i(t,x)`$ with $`\hat M\in C_c^\infty(\{\xi_j\ne0\})`$. By 1, 2 and $`\int\tilde M=0`$, $`|\partial_\upsilon\ell_i^{mid}(\upsilon e_j)|\le C_ND`$ for $`|\upsilon|\le N`$. So finitely many $`\upsilon`$ suffice below.
* *High part.* Its kernel acts on $`k_i`$, has integral 0 and is $`O(e^{-N^2}(1+|y|)^{-G'-5})`$ with its derivatives. So $`|\partial_j\ell_i^{high}(0)|\le Ce^{-N^2}D`$ and $`|\ell_i^{high}(\upsilon e_j)|\le Ce^{-N^2}(1+|\upsilon|)^{G'}`$.
* *Low part.* $`\ell_i^{low}(\upsilon e_j)`$ is the convolution of $`\ell_i(\cdot\,e_j)`$ with $`N^{-1}\check\chi(\cdot/N)`$.

*Case $`D\le D_0`$.* By 1 and 2, separately where $`|\log\ell_i|\le1`$ and where $`|\log\ell_i|>1`$,
```math
|\partial_j\ell_i^{low}(0)|\le CN^{-2}\int\Big(1+\frac{|\upsilon|}N\Big)^{-G'-5}|\ell_i(\upsilon e_j)-1|\,d\upsilon\le C_2\big(N^{-1}\log^2(2N)+N^{G'-1}\log^4(2N)D\big)D .
```
Choose $`N=N_0`$ and then $`D_0`$ so that the low and the high part together are $`\le\frac12c_1'D`$. Then $`|\partial_j\ell_i^{mid}(0)|\ge\frac12c_1'D`$, even for every $`i`$. This is (B.4) with one explicit $`M`$.

*Case $`D_0<D\le C_1`$.* Let $`m_0=\lceil G'\rceil+1`$, let $`N`$ be dyadic (chosen below) and split with $`N_2\ge N`$ in place of $`N`$. Suppose $`|\ell_i^{mid}(\upsilon e_j)|\le\eta`$ for $`|\upsilon|\le N`$ and $`|\partial_j\ell_i^{mid}(0)|\le\eta`$ for all $`i`$. The $`m_0`$-th derivative of the low part is $`O(N_2^{G'-m_0})=O(N_2^{-1})`$ on $`|\upsilon|\le N`$. So there are polynomials $`P_i`$ of degree $`<m_0`$ with
```math
|\ell_i(\upsilon e_j)-P_i(\upsilon)|\le\epsilon_1:=\eta+Ce^{-N_2^2}N^{G'}+CN^{m_0}N_2^{-1}\quad(|\upsilon|\le N),\qquad|P_i'(0)|\ge c_1'D_0-\eta-Ce^{-N_2^2}.
```
Let $`N_2`$ be large and $`\eta`$ small, so that $`\epsilon_1\le1`$ and $`|P_i'(0)|\ge\frac12c_1'D_0`$. By Bernstein's inequality $`\max_{[-N,N]}|P_i|\ge cD_0N`$, and by Remez' inequality $`|P_i|\ge c_5D_0N`$ on $`\frac78`$ of $`[-N,N]`$. If $`c_5D_0N\ge4`$, then $`\ell_i\ge0`$ excludes the negative sign, and $`\ell_i\ge\frac12c_5D_0N`$ there. For $`r\le2`$ this holds for all $`i`$ at once on $`\frac34`$ of $`[-N,N]`$. So the average in 3 with $`R_1=N`$ is at least $`\frac34\big((\frac12c_5D_0N)^{q/2}-1\big)^2`$, while 3 bounds it by $`C_1^3\log^4(2N)`$. This is false for some $`N=N(D_0)`$. Fix this $`N`$, then $`N_2`$ and $`\eta`$. So some $`|\ell_i^{mid}(\upsilon e_j)|`$ or $`|\partial_j\ell_i^{mid}(0)|`$ is larger than $`\eta\ge(\eta/C_1)D`$, which is (B.4). $`\square`$

All constants can be computed from $`p,\zeta_0,c_1'`$. This confirms Lemma B.4 independently, and it makes the constant of Theorem 1 effective in principle.

### 7.2 Why the sum over all scales has no logarithm

Fix a colour, a layer and a label $`g`$. Let $`A^{(1)}\supsetneq A^{(2)}\supsetneq\dots`$ be the parents which contain $`g`$ and carry a group, and let $`\varphi=-\log Q`$. Along the chain $`\varphi`$ does not decrease. If $`g\in A_+`$, it grows by $`-\log(1-x_A)\ge x_A`$. If $`g\in A_-`$, it grows by $`-\log x_A\ge\log2`$. Inside one layer $`\varphi`$ varies by less than $`\log2`$. So in one layer $`g\in A_-`$ happens at most once, and $`\sum x_A\le\log2+\frac12`$ over the $`A`$ with $`g\in A_+`$. Integration against $`𝔪`$ and $`𝔢`$ gives, for one layer and all scales together,
```math
\sum_A𝔪(A_-)\le m,\qquad\sum_A𝔢(A_-)\le E,\qquad\sum_Ax_A𝔢(A_+)\le\tfrac65E .
```
With Hölder's inequality the pairs of one layer cost $`CK\omega^{q-1}E`$; the factor $`\omega^{q-1}`$ comes from $`𝔪(A)\le\omega\tilde{𝔪}(A)`$ and transversality. The sum over $`\omega=1,\frac12,\frac14,\dots`$ is geometric because $`q>1`$.

### 7.3 Raising the rank: the matrices of B.7 and B.8 again

A wave of index $`\iota`$ is determined by the quadratic polynomial $`w`$: its Hessian is $`2B`$, and its gradient at a point with label $`g_\iota`$ is $`e_\iota/C_\iota+2g_\iota`$. So the new coordinates $`Z`$ must turn the gradients at the three windows into multiples of the coordinate vectors. This determines them.

*Rank $`2\to3`$.* The three gradients are $`𝐧_i`$, $`𝐧_k`$, $`𝐧_{new}=𝐧_i+2RBd_0`$. Take
```math
Z_i=\frac{𝐧_i\cdot z}{R^2\sigma^2},\qquad Z_k=\frac{𝐧_k\cdot z}{R\sigma^2},\qquad Z_3=\frac{𝐧_{new}\cdot z}{R^2\sigma^2},\qquad w_{new}=\frac w{R^2\sigma^2}.
```
The constants $`C^{new}=1,R,1`$ are then immediate, and so is (W1): on one component $`|𝐧_i\cdot\Delta z|\le C(\delta+\varepsilon)R^2`$, $`|\Delta z|\le C\delta R`$ and $`𝐧_{new}\cdot\Delta z=𝐧_i\cdot\Delta z+2RBd_0\cdot\Delta z`$. For labels 0 and $`\beta=Bd_0`$, solving for $`z`$ and inserting gives
```math
\frac{z^{𝖳}Bz}{R^2\sigma^2}=\sigma^2\Big[\,bZ_k^2+\Big(\frac{Z_3-Z_i}{2\beta_3}-\frac{\beta_k}{\beta_3}Z_k\Big)^2\Big]+O(R).
```
The two linear forms $`b^{1/2}Z_k`$ and $`\frac{Z_3-Z_i}{2\beta_3}-\frac{\beta_k}{\beta_3}Z_k`$ give the two columns of $`ℒ_1`$ (in the basis $`\hat e,\hat e^\perp`$). Their minors for $`\{i,k\}`$ and $`\{k,3\}`$ are $`\pm b^{1/2}/(2\beta_3)`$, the one for $`\{i,3\}`$ is 0. This is (S1).

*Rank $`1\to2`$.* Take $`Z_1=\frac{𝐧_1\cdot z}{R^2\sigma_1^2}`$, $`Z_2=\frac{𝐧_{new}\cdot z}{R^2\sigma_1^2}`$, $`Z_3=\frac{\hat e^\perp\cdot(z_2,z_3)}{R\sigma_1}`$. Since $`𝐧_{new}-𝐧_1=2R(0,d_0')`$, exactly
```math
\frac{z^{𝖳}Bz}{R^2\sigma_1^2}=\frac{\sigma_1^2}{4|d_0'|^2}(Z_1-Z_2)^2+Z_3^2 .
```
These coordinates are the same as those of the text (checked symbolically, for all labels).

### 7.4 Rank 1 without the detection lemma

For $`r=1`$ and $`F`$ itself, $`u=|F|^2`$, $`f=P_tu`$, one has exactly
```math
\int u^q=\int f(t_*)^q+q(q-1)\int_0^{t_*}\!\!\int f^{q-2}|\nabla f|^2dx\,dt .
```
By (2.2) every frequency $`\zeta`$ of $`u`$ with $`|\zeta|\ge s`$ satisfies $`|\zeta_1|\le2(\kappa_1+\varepsilon_1)|\zeta|`$, so $`|\zeta_V|\ge\frac12|\zeta|`$ without any detection. The points where $`f(4^mt)>\nu^{-1}2^{m/10}f(t)`$ for some $`m\ge1`$ cost at most $`C\nu KE`$ by (H3) and Lemma 3.1(iii). Let $`\tilde f(T,x)=\sup_yf(T,x+y)(1+|y|/\sqrt T)^{-10}`$. At the other points $`f(t)^{q-2}\le C\nu^{-1}\max(\tau^{-1/20},\tau^{3/2})\tilde f(T)^{q-2}`$ with $`T=R^{-2}`$, $`\tau=t/T`$. A Littlewood-Paley decomposition of $`u`$ and the Cauchy-Schwarz inequality with the weights $`\min(\tau,1/\tau)^{1/10}`$ give
```math
\int|F|^p\le C_\nu E+C\nu KE+C_\nu\sum_{R\ge s}\int\tilde f(R^{-2})^{q-2}|M_R*u|^2dx .
```
This is the input of B.5-B.6 with $`\tilde f(R^{-2})`$ in place of $`S`$. So Proposition B.2(a) follows without Lemmas B.3 and B.4.

*Remark (test for circularity).* For $`r=2`$ one could try to replace detection by the stretched coordinates of Section 5. Then the tolerance $`\kappa_2`$ would have to be small depending on $`\nu`$, hence on $`\tau_2`$. But $`\tau_2`$ has to be small depending on $`C_{\tau_1}`$, and $`C_{\tau_1}`$ depends on $`\kappa_2`$ through $`\delta`$. That is circular. The text avoids this, because the constants of Lemma B.4 depend on $`p`$ only. So this lemma is really needed for rank 2, and its uniformity is the point to check. It holds.

### 7.5 The range p < 4 in a model case

Let $`F(x_1,x_2,t)=G_1(x_1,t)G_2(x_2,t)`$ with $`G_i=\sum_\xi a_i(\xi)e(\xi x_i+\xi^2t)`$ and arbitrary $`\rho`$-separated frequencies. The Cauchy-Schwarz inequality in $`t`$, and $`\int|G|^p\le(\int|G|^2)^{1/2}(\int|G|^{2(p-1)})^{1/2}`$ in $`x_i`$, give for the means
```math
\langle|F|^p\rangle\le\prod_{i=1,2}\big(\|a_i\|_2^2\,\langle|G_i|^{2(p-1)}\rangle\big)^{1/2}.
```
By Du's theorem for the parabola this is $`\le C\prod\|a_i\|_2^p`$ if $`2(p-1)<6`$, that is p < 4. So for product sums the range of Theorem 1 comes out by a completely different argument.

## 8. Checks by computer

The scripts are in `checks-dimension-3/audit-3`. They support the reading; they are not proofs.

* `check_identities.py` (exact): (2.2), (B.14), (B.17)-(B.19), the constants $`C^{new}`$, the identity in Lemma 4.3, the power of $`S`$ in B.6.
* `check_forms.py` (exact): the formulas of Section 7.3.
* `check_chain.py` (260 digits, $`\rho=10^{-30}`$): an explicit chain caps $`\to`$ rank 1 $`\to`$ rank 2 $`\to`$ special system; (W1)-(W3), (S1), (S2) hold at each step.
* `check_minors.py`, `check_Q.py`, `check_exponents.py`: the minors in B.8; $`Q>0`$ on $`\{\xi_{i_0}=0\}`$ iff $`(r-1)a<1`$; (8.1)-(8.3) for all $`p\in(2,4)`$ with the margin $`4c_1`$.
* `check_tree_lemma.py`, `check_tree_lemma_a.py`: the sums of Lemma 4.2 for many mass distributions, depth up to 20: no growth.
* `bush.py` (floating point): the exponent of the bush in Section 6.
* `lattice_num.py` (floating point, $`N\le12`$): numerically optimised coefficients exceed constant coefficients by at most 1.2 percent in the norm; Cantor-type sets of frequencies do not exceed the lattice with the same number of frequencies.
* `lattice_product.py` (floating point): full $`N\times N`$ lattice, constant coefficients, $`\langle|F|^p\rangle/N^p`$:

| $`N`$ | $`p=3`$ | $`p=3.5`$ | $`p=3.8`$ | $`p=4`$ |
|---|---|---|---|---|
| 16 | 1.787 | 2.846 | 4.052 | 5.308 |
| 64 | 1.831 | 3.144 | 4.984 | 7.299 |
| 256 | 1.842 | 3.293 | 5.690 | 9.291 |
| quotient of the last two increments | 0.53 | 0.71 | 0.87 | 1.00 |
| expected: $`2^{-(4-p)}`$ | 0.50 | 0.71 | 0.87 | 1 |

So the sums converge for p < 4 and grow like $`\log N`$ at $`p=4`$, as they should.

## 9. The rest of the text and the interfaces

* (S1) enters through Lemma 2.6 and (S2) through Proposition 7.2(a). Appendix B delivers exactly these properties, with $`C_1=C_3=1`$, $`C_2=R\le1`$. Sections 3-9 allow every $`C_i\in(0,1]`$, with constants independent of $`C_i`$.
* Sections 3-10 and Appendix A: I followed all proofs, in particular Lemma 4.1, (5.2)-(5.10), Lemma 6.1, Proposition 7.2, (8.4)-(8.6), Lemma 8.1, cases I and II of Theorem 9.1 with the classes (A1), (A2), (B), and A.1-A.5. I found no gap. All logarithms there are logarithms of the level $`\alpha`$ and are beaten by a power of $`\alpha`$.

## 10. Comparison with the literature, and Section 11

**Bourgain-Demeter.** Inequality (3) of arXiv:1403.5335v3 is $`\|f\|_p\lesssim_\epsilon\delta^{-\epsilon}(\sum_\theta\|f_\theta\|_p^2)^{1/2}`$ for $`2\le p<\frac{2(n+1)}{n-1}`$. They hope that $`\delta^{-\epsilon}`$ can be replaced by a constant and call this "in general an extremely difficult question". Theorem 1 answers it for the paraboloid in 𝐑<sup>3</sup> in the whole range.

**The project's theorem.** The paper of 29 December has $`2\le p<\frac{2n}{n-1}+\varepsilon_n`$ for every $`n\ge3`$, with the same class of caps. For n = 3 this is $`p<3+\varepsilon_3`$ and is contained in Theorem 1; new is $`3+\varepsilon_3\le p<4`$. For $`n\ge4`$ the earlier theorem is not superseded. The new part is the top rank (Theorem 2.5); ranks 1 and 2 already worked for all p < 4.

**Other results** (preprints of December 2026).

| Source | Result | Relation to Theorem 1 |
|---|---|---|
| Lai-Xu, arXiv:2612.26385v1, Theorem 1.1 | $`p=4`$ on the grid: constant $`\asymp(1+\log N)^{1/4}`$ | shows that p < 4 is optimal |
| Oliveira-Ramos, arXiv:2612.38022v1 | $`p=4`$, upper bound (Corollary 1.4); Conjecture 1.1 for all $`p`$ | the subcritical part of the conjecture for 𝐑<sup>3</sup> is Theorem 1 |
| Du, arXiv:2612.14426v1, Theorem 1.1 | parabola, all $`p<6`$ | $`n=2`$ only |
| Yang, arXiv:2612.31158v1, Theorems 1.5, 1.7 | square torus $`𝐓^2`$, all p < 4; rational forms on $`𝐓^d`$, slightly beyond $`2+\frac2d`$ | exponential sums only |
| Z. Wang, Hexagon 2612.09439v2 | all flat tori $`𝐓^d`$, $`2<p<2+\frac2d`$ | exponential sums only |
| Wei, arXiv:2612.43362v1 | torus: one subcritical exponent without loss gives the sharp endpoint | exponential sums only |

**Earlier or simultaneous proof.** I searched arXiv (search page, API, listings of math.CA, math.AP, math.NT up to 29 December 2026, the latest ones online on 30 December, 05:15 UTC), Hexagon and Zenodo. Apart from the project's own note and paper I found no decoupling inequality without loss for the paraboloid in $`𝐑^n`$, $`n\ge3`$, for any $`p>2`$.

**Optional consequence.** Apply Theorem 1 to $`f_k=a_ke(\xi_k\cdot x'+|\xi_k|^2x_3)\varphi(\rho^2x)`$ with $`\xi_k=Sk/(2\|S\|N)+(\frac12,\frac12)`$, where $`S^{𝖳}S`$ is the matrix of the quadratic form. This gives Strichartz estimates without loss, local in time, on every flat torus $`𝐓^2`$ for all p < 4. In the literature above this is known for $`p<3`$ on all tori, slightly beyond 3 for rational forms, and in the full range only on the square torus. It may deserve a remark.

**Section 11.**

* "Settled" and "Not settled" are correct and fair. For $`n\ge4`$ indeed $`\frac{2(n-1)}{n-2}<\frac{2(n+1)}{n-1}`$, with equality for n = 3. The constant must tend to infinity as $`p\to4`$, because for fixed $`N`$ the norms are continuous in $`p`$.
* "Why no scale is lost" (a)-(d) is a correct and complete list. One may add that the sums over $`k`$ and $`R_1`$ in Lemma B.4 run over ratios of scales and converge.
* "New here" (i)-(vi) is correct as far as I can see. The credits need F1-F3.

## 11. Limits of this audit

* Standard facts (Vitali's lemma, maximal theorems, interpolation, interior estimates, the inequalities of Bernstein and Remez) were taken as known.
* The cited sources were read at the places cited, in their open versions. Only open sources were searched. A proof that is not public, or was posted after 05:15 UTC on 30 December 2026, would not have been found.
* The computations of Section 8 are illustrations or checks of algebra, not proofs.
* The detailed audit of Sections 1-10 and Appendix A, except 2.1-2.3, belongs to the two other referees.
