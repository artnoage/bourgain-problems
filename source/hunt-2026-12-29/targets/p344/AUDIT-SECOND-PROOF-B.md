*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is the first version of `SECOND-PROOF-ALL-DIMENSIONS.md` (Sections 6 and 7). Findings 1 to 5 are carried out in the published version; for finding 3 the letters are kept, and a sentence in 7.1 lists their second meanings. sha256 of the original report: 288d58ed71ca11019d447d9bd4a39114aed0c44efa4f5cafa8648c2362ce6612.*

*Display version of 31 December 2026: the formulas are written in the form that GitHub shows without damage. The content is unchanged.*

# Audit B of `SECOND-PROOF-ALL-DIMENSIONS.md`: Sections 6 and 7

**Object.** `SECOND-PROOF-ALL-DIMENSIONS.md` in its first version, 126604 bytes, sha256 `79b8388501a432e5447449f42267b692971a96ed89801d9c9459791aff41ac32`. In this version Section 6 is lines 488-627, Section 7 is lines 628-853. Audit of 30 December 2026. I did not open `NOTE-ALL-DIMENSIONS.md` or any other report.

## 1. Result

**Sections 6 and 7 as a whole: VALID WITH MINOR FIXES.**

I went through every line of both sections twice and derived each step again. I found no gap and no circular choice of constants, and no inequality is used outside its range. The text needs two small corrections:

- the definition of a system must allow the labels to depend on the wave (finding 1);
- one smallness condition on $`\delta`$ must be stated (finding 2).

No argument changes. So, if the statements of Sections 2-5 are true, Proposition 2.3 and Theorem 2.4 are proved, and with them Theorem 1 for $`n\ge3`$, $`2\le p<\frac{2(n-1)}{n-2}`$.

## 2. Verdicts

| Item | Verdict | Remark |
|---|---|---|
| Proposition 2.3(a) (6.1) | VALID | |
| 6.2, reduction to (6.1) | VALID | |
| 6.3, (6.4)-(6.6), and (6.1) from Lemma 6.1 | VALID | |
| Lemma 6.1 (6.4, 6.5) | VALID WITH MINOR FIXES | finding 1 |
| Proposition 2.3(b) | VALID WITH MINOR FIXES | only through finding 1 |
| Theorem 2.4 from Theorem 7.1 | VALID | |
| 7.1, choice of the parameters | VALID WITH MINOR FIXES | finding 2 |
| 7.2, (7.2), (7.3), number of blocks | VALID | |
| Lemma 7.2 | VALID | |
| 7.3, (7.4)-(7.8) | VALID | |
| Lemma 7.3 | VALID | |
| Lemma 7.4 | VALID | |
| Lemma 7.5 | VALID | |
| Lemma 7.6 | VALID WITH MINOR FIXES | finding 2 |
| (7.12) | VALID | |
| Proposition 7.7 | VALID | |
| Lemma 7.8 | VALID | |
| Lemma 7.9 | VALID | |
| Lemma 7.10 | VALID | |
| Theorem 7.1 (7.6) | VALID WITH MINOR FIXES | only through finding 2 |
| Theorem 2.4 | VALID WITH MINOR FIXES | only through finding 2 |
| **Sections 6 and 7 as a whole** | **VALID WITH MINOR FIXES** | |

## 3. Findings

**Finding 1 (minor). Section 2.3, definition of a system; used in 6.5, (W2).** The definition says what the waves share ($`\Theta,s,B,T`$) and what may differ ($`\Omega_i,\Theta_{F_i},\gamma_i^\omega,c_i^\omega,\zeta_i^\omega`$). The labels are in neither list, and the notation $`g_\theta`$ without an index $`i`$, also in (S3), suggests that all waves share them. They must be allowed to differ. In 6.5 the new label of a cap $`\theta`$ in the wave $`\iota`$ is $`𝖯^T(g_\theta-g_\iota)/R^2`$. If $`\theta`$ occurs in two families $`i`$ and $`k`$ of the given system with the same label, its two new labels differ by $`𝖯^T(g_i-g_k)/R^2`$. With common labels the new functions would then not form a system.

*Correction:* in 2.3 write "(the $`\Omega_i,\Theta_{F_i},\gamma_i^\omega,c_i^\omega,\zeta_i^\omega`$ and the labels $`g_\theta=g_{i,\theta}`$ may differ)", and in (S3) "$`g_{i,\theta}\perp𝐯`$". The repair is complete: I checked every place where labels occur (5.2-5.6, 6.4, 7.2-7.5, (S3)), and each uses the labels of one wave only. So $`M_r\le K`$ and Section 7 also hold for the larger class of systems.

**Finding 2 (minor). 7.1, item 4; used in the proof of Lemma 7.6.** The proof says that $`|D\cdot g-a|\le2r`$ in a window to which the slab $`\{|D\cdot g-a|\le r_-\}`$ is assigned. The slab contains a label $`g_\theta`$ of the window, and $`|g-g_\theta|\le3\sqrt n\,\delta r`$ in the window. So one gets $`r_-+3\sqrt n(1+\kappa_1)\delta r`$, which is at most $`2r`$ only if $`3\sqrt n(1+\kappa_1)\delta\le1`$. Section 7.1 asks only for $`\delta\le\delta_0`$.

*Correction:* in 7.1, item 4, add "and $`\delta\le1/(4\sqrt n)`$" (enough, as $`\kappa_1\le1/16`$). It depends on $`n`$ only, so the order of the parameters is not affected. One can also replace $`2r`$ by $`C(n)r`$ and enlarge $`C_2`$. The repair is complete.

**Finding 3 (cosmetic). Letters with two meanings.**
- $`C_1`$ is $`4n^2`$ in 7.1 and also the coefficient of wave 1.
- $`c_1`$ is $`\eta^7`$ in 7.1 and also the constant of 3.5; "$`\kappa\le c_1\mu`$" in 7.1, item 4, means the constant of 3.5.
- $`\varepsilon'`$ is $`\eta^3`$ in Section 7 and a tolerance in Section 6.
- $`N_0`$ is an integer in 7.1 and a matrix in 6.4.
- 𝒰 is a set in 7.3 and a matrix in 6.4.

**Finding 4 (cosmetic). 6.1.** "If $`\Lambda`$ is large, then $`s\le\kappa`$": this follows from $`\Lambda\rho\le1`$ and $`A\ge1/(2\kappa)`$, not from the size of $`\Lambda`$. Both are available, so nothing is missing.

**Finding 5 (cosmetic). 6.2 and 7.5.** Section 4 needs $`u_j\not\equiv0`$. If some $`F_j\equiv0`$ there is nothing to prove, and $`G_m\not\equiv0`$ because $`|𝒰_\lambda|>0`$. One sentence is enough.

## 4. The critical points

The letters (a) to (j) number groups of questions.

**(a) 6.1.** With $`z=(-\eta/A^2,\xi/A)`$ one has $`g=(0,\xi/A)`$, $`w=(|\xi|^2-\eta)/A^2`$, $`𝐯=e_1`$, $`b_1=1`$. With $`s=\Lambda\rho/(2A)`$ the conditions on $`\Lambda`$ are:
- $`\Lambda^2\ge4A_0/\varepsilon`$ for (W1);
- $`\Lambda\ge2L/\lambda`$ for (W2);
- $`\Lambda\ge4L`$ for (W3);
- $`\Lambda^2\ge4(L^2+A_0)/\varepsilon`$ for the norm.

The kernel bound gives $`\|f_c\|_*\le C(n)\|f_c\|_\infty`$. $`A`$ depends on $`n,L,A_0,\kappa`$; $`\Lambda_0`$ depends also on $`\varepsilon,\lambda`$. $`K`$ and $`M_1`$ are taken with the same $`\Lambda`$, and the tolerances are fixed before $`\Lambda`$. There is no circle.

**(b) 6.2.** Corollary 4.8 is used with $`N=r`$, $`w=q/r`$, $`\zeta=\frac12`$, $`t_1=0`$, $`t_2=s^{-2}`$; $`(r-1)q/r<1`$ is (1.1). By Lemma 3.5(b) the terms at $`t_2`$ are $`\le CE`$, without $`K`$. The term $`\tau K`$ has these sources only:
- the set where $`\min_jf_j<\nu S`$ (factor $`\nu^{\gamma_1}`$);
- the cheap pairs (parameters $`\omega_*,\alpha_1,Y`$);
- the discarded part (factor $`H_0^{2-p}`$);
- the exceptional part (factor $`H_0^4H_1'^{2-p}`$).

All these parameters are chosen after $`\delta,\kappa,\varepsilon,\lambda`$. So $`\kappa,\varepsilon,\lambda`$ do not depend on $`\tau`$, and the proof of Theorem 1 needs exactly this.

**(c) 6.3.** (6.4) follows from the negations of (b) and (c) in 6.2. The total power of $`S`$ in (6.6) is $`q-2+(2-𝗉)-(r-1)\frac{𝗉}2=0`$. For a fixed colour and layer, Lemma 5.2(b) bounds the sums of $`m_l`$ and $`E_l`$ over all scales, and only $`C'`$ colours and layers $`\ge\omega_*`$ occur. Hence $`\sum_Ra_R\le C'`$, $`\sum_Re_R\le C'E`$, and $`\sum_R\sqrt{a_Re_RE}\le C'E`$ by Cauchy-Schwarz. There is no logarithm of the number of scales.

**(d) 6.4.** The added direction is the window $`l`$ of the wave $`i`$ with $`C_i=1`$. Its centre is $`g_{r+1}=g_i+RBd_0`$ with $`|(d_0)_V|\ge c`$, which is what the detection in the directions $`V`$ gives. (6.10) is exact. In the window $`l`$ one has only $`|g-g_i|\le CR`$, but $`|z-𝖺|\le C\delta R`$, so still $`|\varsigma|\le C(\delta+\varepsilon)`$. The other $`r-1`$ windows have no such smallness; they are averaged over the translation. Hölder's inequality there needs $`\frac{r-1}{r+1}q\le1`$, which holds for $`2\le r\le n-1`$. The index $`\nu`$ is a coordinate of the Hilbert space, so masses and energies stay bounded.

**(e) 6.5.** All conditions hold for the $`r+1`$ new waves:
- (W1): $`|g_{new}|\le C\delta`$, $`|\Delta Z|\le C(\delta+\varepsilon)`$, $`|w_{new}|\le\varepsilon\beta_0^{-2}s'^2`$ with $`s'=\beta_0s/R`$.
- (W2): the error is $`\le C\lambda s/R=C\lambda\beta_0^{-1}s'`$.
- (W3): $`|\Delta z|\le CR|\Delta Z|`$.
- (W4): $`T_{new}=T𝖯`$ is common to all waves, with the old $`\zeta^\omega`$.
- Norm: it does not increase, because $`\varepsilon\le\varepsilon'\beta_0^2`$.
- (S1): $`C_i^{new}=C_{r+1}^{new}=1`$, $`C_k^{new}=C_kR`$.
- (S2), (S3): $`𝖯𝐯^{new}=R^2𝐯`$ and $`B𝐯=0`$ give $`B_{new}𝐯^{new}=0`$ and the orthogonality of $`𝐯^{new}`$ to all constant terms and all labels.

$`b_{r+1}`$ depends on $`n,p,b_r`$ only. The integral and all energies get the same Jacobian. The exact identities were confirmed by computer algebra for $`(n,r)=(3,1),(3,2),(4,2),(4,3)`$. A second derivation is in Section 6.

**(f) 7.1-7.3.** The choices come in this order: $`w,\eta`$; the constants of Section 4 for $`N=n-1`$; $`H`$; $`c_*`$, the matrices $`A`$, $`\mu_*`$; $`\kappa_1`$; $`L`$; $`\mu`$; the balls $`𝒟`$ and $`\delta`$; $`\kappa,\lambda`$ (with $`\varepsilon=1`$); $`\alpha_0`$. Nothing is used before it is chosen.
- *The delicate constant* is $`C_0`$ in Lemma 3.3(i) for Lemma 7.6. It comes from $`|BD\cdot\nabla|\hat U|^2|\le4\pi C_2r|\hat U|^2`$ with $`C_2=C_2(n,H)`$, so it does not depend on $`\kappa_1,\mu,\delta`$.
- *Blocks.* The intervals $`(r_-,2r_+]`$ of different blocks are disjoint, and for each $`(m,l,\nu)`$ the masses add up to at most 1. So there are at most $`C\alpha^{\varepsilon_I}`$ blocks, for any number of scales.
- *Stopping time.* $`T(x)`$ exists, $`4t_0\le T(x)\le2^{-8}s^{-2}`$, and only finitely many values occur. Its measurability is not needed: the greedy choice uses points, and every $`x\in𝒰\setminus𝒩`$ lies in some $`2B_\lambda`$.
- *Exponents.* The inequalities needed are $`pc_0\ge c_1`$; $`(q-1)\varepsilon_I-pc_0\ge c_1`$; $`qc_8-\varepsilon_I\ge c_1`$; $`2nc_0<c_3`$; $`N_0\varepsilon'\ge C_1c_3`$; $`6(n-1)<4n^2`$; $`2(q_1-q)>Cc_3`$; $`2nc_{10}\le\frac18c_9`$; $`\varepsilon_I\le\frac14c_9`$. All hold for small $`\eta`$. The script `params_explicit.py` finds explicit values, for example $`\eta=2^{-7}`$ for $`n=3`$, $`q=1.5`$.

**(g) 7.4 and 7.5.**
- *Lemmas 7.3, 7.4, 7.6.* The exponents are correct. Lemma 7.6 uses $`n+1`$ functions with the weight $`w_*`$ and gives $`𝖼/w_*\ge X+x_k-\sum_{l\ne k}M_{kl}-O(\eta c_3)`$.
- *Lemma 7.5.* The dimension count is correct, including the case of equality ($`𝐯\in Z`$ and $`Z`$ a coordinate subspace).
- *Flow.* In the coordinates $`y`$, (4.1) holds with $`L\mu\le\mu_0`$ and $`w_0=Ls^2`$. The constants of Section 4 do not depend on $`L`$ or on $`\Theta_0`$, which is a power of $`\alpha`$.
- *Lemma 7.8.* Both cases ($`Y\ge X_l`$ and $`Y<X_l`$) give the same bound.
- *Lemma 7.9.* The iteration converges because $`\zeta=\frac14`$ beats the factor $`2^{k(q-1)}`$ from (7.14).
- *Stopping time.* No boundary term appears there. The flow uses only $`x_\lambda\notin𝒩`$, the numbers $`x_m`$ and the time $`t_-=r_+^{-2}\le T_\lambda`$, which is the same for a whole class. $`T_\lambda`$ enters only through the radii in Vitali's lemma and in Lemma 3.2.

**(h) Lemma 7.10.** The sum over $`l`$ is correct:
```math
\big[(n-1)-q(n-2)\big]X+\big[n-(q-1)(n-2)\big]𝖽\le O(\eta c_3).
```
The second bracket is $`>n-1`$. (7.12) needs $`𝖽\ge-O(\eta c_3)`$ and at most $`n-2`$ far indices; both are proved. The inequalities are used only for $`𝖼<3c_3`$, where they are proved. The linear program ($`n=3,4,5,6`$, every far set of size $`\le n-2`$, every index $`i`$ of (7.5)) is contradictory for all tested $`q<\frac{n-1}{n-2}`$ and solvable for all tested $`q\ge\frac{n-1}{n-2}`$.

**(i) 7.6 and Theorem 2.4.** Small levels are covered by the region $`a_+\le A'`$, at the cost $`A'^{p-2}E`$. The region $`a_-\le a_+^{1-c_0}`$ costs $`A'^{-pc_0/n}KE`$. The dyadic levels $`\alpha=2^\nu A'`$ add up to $`CA'^{-c_1}(K+1)E`$. So $`\tau`$ can be arbitrarily small, and $`C_\tau`$ depends on $`n,p,\tau`$ only. The number of classes, $`\le C\alpha^{\varepsilon_I}(\log\alpha)^{n+1}`$, is beaten by $`\alpha^{-\frac34c_9}`$.

**(j) The example of Section 8.** Here $`T_\lambda=\alpha^{2c_3/(n-1)}`$, $`x_m=c_3`$, $`𝖼=\frac n{n-1}c_3`$, $`M_{ml}=\frac{c_3}{n-1}`$, $`𝖽=0`$, and $`E`$ is about $`\alpha^{2(n+1)/(n-1)}`$. I inserted this in (7.5), (7.7), Lemmas 7.3, 7.4, 7.6, (7.12), (7.13), Lemmas 7.8, 7.9, Proposition 7.7, Theorem 7.1 and Lemma 7.10, with exact exponents for $`n=3,\dots,8`$. All are true.
- There is equality in 7.3(a), in $`𝖽\ge c_3-x_i`$, in Lemma 7.4 and in (7.12).
- If some $`C_k`$ are fixed small constants, the numbers do not change, and Lemma 7.6 holds with equality too.
- (7.13) holds exactly when $`q(n-2)\le(n-1)-(n-1)c_9/c_3`$.
- In Lemma 7.8 the critical quantity, at the focus, is constant for $`t\le T_\lambda`$ and decreases afterwards.
- The remarks of Section 8 on this example are correct.

## 5. Use of Sections 2-5

| Place | Statement used | Why its hypotheses hold |
|---|---|---|
| 6.2 | Lemma 3.4, (4.1) | $`\kappa\le c_1\mu_0`$, $`w_0=s^2`$ |
| 6.2 | Corollary 4.8, (4.4), Lemmas 3.1, 3.5(b) | $`(r-1)\frac qr<1`$, $`q_1=q\le2`$, $`H_1s^2\le1`$, masses $`\le C`$ |
| 6.2, 6.3 | Lemmas 5.2-5.4, (5.7), (5.8) with $`\beta=1`$ | (6.2) gives (5.1); $`\delta\le\delta_0`$, $`\lambda\le\delta`$; $`\Sigma_R=S+W_R*u_i`$ |
| 6.4 | Lemma 2.2(b), (c) | after a cutoff the symbols are bounded in $`C_c^\infty`$ |
| 7.4 | Lemma 2.5(a), (b) | labels and $`\gamma`$ are orthogonal to $`𝐯`$; $`\lvert g\rvert\le1`$ |
| 7.4 | Lemma 3.3 with $`A=1`$ | (7.1), $`s^2\le r`$, $`(n-1)w_*<1`$ |
| 7.4 | Lemmas 3.6 and 3.3 with $`A`$ from Lemma 7.5 | (3.3) on a compact set; $`\max(\mu,\kappa_1/b)`$ small |
| 7.5 | Section 4 with $`N=n-1`$, weight $`w`$ | $`(n-2)w<1`$, $`q<q_1=(n-1)w\le2`$, $`L^2H_1s^2\le1`$ |
| 7.5 | Proposition 5.1 for $`G_m`$ at scale $`2^kr_+`$ | Lemma 2.5(c) gives (5.1); (7.14) gives lightness |
| 7.5 | Lemma 3.2 | (4.4) bounds the integrals; dyadic radii; $`8\rho_\lambda^2\in[t_-,t_*]`$ |

## 6. Second derivation of 6.5, without the matrices 𝒰 and Γ

*Setting.* A system of rank $`r`$ with constant $`b`$, $`C_i=1`$, centres $`g_\iota\perp𝐯`$ $`(\iota\le r)`$, $`g_{r+1}=g_i+RBd_0`$, $`|d_0|\le C`$, $`|(d_0)_V|\ge c`$. Put $`a_\iota=e_\iota/C_\iota+2g_\iota`$ for $`\iota\le r`$ and $`a_{r+1}=e_i+2g_{r+1}=a_i+2RBd_0`$. These are the gradients of the functions $`w`$ at the centres of the $`r+1`$ windows. Let $`C_i^{new}=C_{r+1}^{new}=1`$, $`C_k^{new}=C_kR`$.

*Step 1.* $`𝐯_\iota=C_\iota`$, $`g_\iota\perp𝐯`$ and $`B𝐯=0`$ give $`a_\iota\cdot𝐯=1`$ for all $`\iota\le r+1`$.

*Step 2 (coordinates).* The $`a_\iota`$ are independent, because $`C_\iota a_\iota=e_\iota+O(\kappa)`$ for $`\iota\le r`$ and $`(Bd_0)_V=(d_0)_V\ne0`$. Let $`𝒦`$ be their common kernel, of dimension $`n-r-1`$. No multiple of $`𝐯`$ except 0 lies in $`𝒦`$, so $`B`$ is positive definite on $`𝒦`$. Let $`\omega_\iota`$ $`(\iota>r+1)`$ be a $`B`$-orthonormal basis of $`𝒦`$. Define $`z=𝖯Z`$ by
```math
Z_\iota=\frac{C_\iota^{new}}{R^2}\,a_\iota\cdot z\quad(\iota\le r+1),\qquad Z_\iota=\frac1R\,\omega_\iota\cdot Bz\quad(\iota>r+1).
```
This is the $`𝖯`$ of (6.14), with $`\omega_\iota=𝒰\gamma_\iota`$.

*Step 3 (algebra).* Let $`𝐯^{new}:=R^2𝖯^{-1}𝐯`$ and $`B_{new}=𝖯^TB𝖯/R^2`$.
- The components of $`𝐯^{new}`$ are $`C_\iota^{new}(a_\iota\cdot𝐯)=C_\iota^{new}`$ for $`\iota\le r+1`$ and $`R\,\omega_\iota\cdot B𝐯=0`$ for $`\iota>r+1`$.
- $`B_{new}𝐯^{new}=𝖯^TB𝐯=0`$.
- For every $`a\perp𝐯`$: $`(𝖯^Ta/R^2)\cdot𝐯^{new}=a\cdot𝐯=0`$. With $`a=\gamma^\omega-g_\iota`$ and $`a=g_\theta-g_\iota`$ this is (S3), for all labels.
- $`\nabla w_{new}=𝖯^Ta_\iota/R^2+2g_{new}`$, and $`𝖯^Ta_\iota/R^2`$ represents the linear form $`a_\iota\cdot z/R^2=Z_\iota/C_\iota^{new}`$. So it equals $`e_\iota/C_\iota^{new}`$, as a wave of index $`\iota`$ requires.
- For $`\iota>r+1`$, $`𝖯e_\iota=R\omega_\iota`$, so $`Z\cdot B_{new}e_\iota=z\cdot B\omega_\iota/R=Z_\iota`$. Hence $`B_{new}e_\iota=e_\iota`$.

*Step 4 (lower bound).* Let $`Z\perp𝐯^{new}`$, $`𝖯Z=Re+\tau𝐯`$, $`e\perp𝐯`$. Then $`Z\cdot B_{new}Z=e\cdot Be\ge b|e|^2`$. As $`𝖯^{-1}𝐯`$ is parallel to $`𝐯^{new}`$, we have $`|Z|\le|𝖯^{-1}(Re+\tau'𝐯)|`$ for every $`\tau'`$. Take $`\tau'=-R\,a_i\cdot e`$. The components on the right are
- $`0`$ for $`\iota=i`$, and $`2Bd_0\cdot e`$ for $`\iota=r+1`$;
- $`C_k(a_k-a_i)\cdot e`$ for $`\iota=k`$;
- $`\omega_\iota\cdot Be`$ for $`\iota>r+1`$, with sum of squares $`\le e\cdot Be\le b^{-1}|e|^2`$ (Bessel).

So $`|Z|^2\le C|e|^2`$ with $`C=4|Bd_0|^2+\sum_k|C_k(a_k-a_i)|^2+b^{-1}`$, and $`B_{new}\ge b/C`$ on $`(𝐯^{new})^\perp`$. Nothing here degenerates as $`R\to0`$ or $`C_k\to0`$.

*Step 5 (upper bounds).* Let $`𝖯Z=Rx`$. Then $`C_ka_k\cdot x=Z_k`$, $`a_i\cdot x=RZ_i`$, $`2Bd_0\cdot x=Z_{r+1}-Z_i`$, $`\omega_\iota\cdot Bx=Z_\iota`$. The first $`r+1`$ equations have a solution $`x_0`$ with $`|x_0|\le C|Z|`$, and $`x=x_0+\sum_{\iota>r+1}(Z_\iota-\omega_\iota\cdot Bx_0)\omega_\iota`$. So $`Z\cdot B_{new}Z=x\cdot Bx\le C|Z|^2`$. For $`y\in𝒦`$, $`a_i\cdot y=0`$ and $`a_i\cdot𝐯=1`$ give $`|y|\le C(y\cdot By)^{1/2}`$. Hence $`|x|\le C|Z|`$, that is $`\|𝖯\|\le CR`$.

*Step 6 ((W1)-(W3)).* $`|g_{new}|=|𝖯^T(g-g_\iota)|/R^2\le C\delta`$, and the label error is $`\le\|𝖯\|\lambda s/R^2\le C\lambda s/R`$. For two frequencies of one component, (6.11) gives $`|\Delta z|\le C\delta R`$ and $`|a_i\cdot\Delta z|\le C(\delta+\varepsilon)R^2`$. So $`\Delta Z_i=a_i\cdot\Delta z/R^2`$, $`\Delta Z_{r+1}-\Delta Z_i=2Bd_0\cdot\Delta z/R`$, $`\Delta Z_k=C_ka_k\cdot\Delta z/R`$ and $`\Delta Z_\iota=\omega_\iota\cdot B\Delta z/R`$ are all $`O(\delta+\varepsilon)`$. Finally $`|\Delta Z|\ge|\Delta z|/(CR)`$. The rest is as in the text. $`\square`$

## 7. Lemma 7.10 a second time

Let $`A_l=(q-1)\sum_{m\ne l}M_{ml}-qX_l+(n-1)𝖼`$. Then (7.13) says $`A_l\ge(n-1)c_9`$. By (7.12) and $`(n-1)𝖼=X+𝖽`$,
```math
\frac1n\sum_lA_l\ \ge\ \frac1n\Big\{\big[(n-1)-q(n-2)\big]X+\big[n-(q-1)(n-2)\big]𝖽\Big\}-O(\eta c_3).
```
By Lemma 7.3(a), (c) and (7.8) this is $`\ge c(n,p)c_3-O(\eta c_3)`$, with $`c(n,p)>0`$ for $`q<\frac{n-1}{n-2}`$. As $`c_9=\eta c_3`$, some $`l`$ satisfies (7.13) if $`\eta`$ is small. The linear program indicates that no other combination of these inequalities gives a larger range of $`q`$.

## 8. Computations

The scripts are in `checks-second-proof/audit-b`; their output is in `output.txt` and `output_slow.txt` there. They are tests, not parts of a proof.

| Script | What | Result |
|---|---|---|
| `sec65_symbolic.py` | exact identities of 6.5 (sympy): $`(n,r)=(3,1),(3,2)`$ fully symbolic; $`(4,2),(4,3)`$ with symbolic $`R,C_k`$ and random rational $`B`$, labels, $`d_0`$ | all true |
| `sec65_second.py` | Section 6 above, 600 random systems, $`n\le6`$, $`R`$ down to $`10^{-20}`$ | identities to $`10^{-101}`$; lower bound holds; $`\Vert 𝖯\Vert \le12R`$ |
| `sec65_chain.py` | chains from rank 1 to rank $`n`$, $`n=3,\dots,6`$ | smallest non-zero eigenvalue of $`B`$ is $`\ge0.08`$ |
| `chain_points.py` | the same with sampled frequency points, $`n=3,4,5`$, 420 digits: (W1), (W3), (S1)-(S3) | all hold with small constants |
| `lemma75_lattice.py` | dimension claim in Lemma 7.5, exact, 406435 subspaces | never violated; equality occurs |
| `lemma75_sdp.py` | existence of the matrix $`A`$ in Lemma 7.5, $`n=3,4,5`$ | found in all cases |
| `box_examples.py` | Lemmas 7.3(a), 7.4, 7.6, (7.12), 7.10 for 650 random coherent examples with far indices, $`n=3,4`$ | smallest slack $`-0.017`$; the error allowed for $`\kappa_1=10^{-3}`$ is $`0.05`$ |
| `lp78.py` | Lemma 7.8 as a linear program | true and sharp |
| `lp710.py` | Lemma 7.10 as a linear program, $`n=3,\dots,6`$ | contradictory for all tested $`q`$ below the critical value, solvable from there on |
| `params_explicit.py` | an explicit $`\eta`$ with all error terms $`(\alpha\to\infty)`$ | exists in all 16 tested cases |
| `example_sec8.py`, `example_far.py` | point (j) | all inequalities true |

## 9. Scope

- The verdicts cover Sections 6 and 7 and their use of Sections 2-5. The proofs of Sections 1-5 belong to the other auditor. I also read the proofs of Sections 2-5 and found no error, but this is not part of the verdict.
- I did not check the statements on literature and priority in Section 8.
