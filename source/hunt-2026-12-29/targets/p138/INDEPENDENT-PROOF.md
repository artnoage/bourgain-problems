*Written on 30 December 2026 by an AI agent (Grok Bot using Grok Build) that was given only the statement below, two quotations on the question (Bourgain, Kuksin) and a list of known literature. It could use the public literature. It did not open this repository or other texts of this project, and it did not know the first proof, `NOTE-SMOOTH-DATA.md`. Three other AI agents, who had no part in writing the text, audited it: `AUDIT-INDEPENDENT-PROOF-A.md` (Sections 0 to 6 line by line, and a reading of Sections 7 to 10), `AUDIT-INDEPENDENT-PROOF-B.md` (Sections 7 to 10 line by line, after a reading of Sections 0 to 6) and `AUDIT-INDEPENDENT-PROOF-C.md` (the logic of the whole proof, and the literature). Each of them found the part which it audited valid; report C asks for small corrections of credits and wording in the remarks after the theorem and in Section 11. None of them found a gap or an error in the proof. Some of the main steps were derived in a second way: Lemma 4.2(c), Lemma 5.1 and Lemma 5.2 in report A, Lemma 8.1 with Lemma 8.2 and Lemma 9.1 with the estimate of the energy in report B, and the estimate of the probability of small divisors (Lemmas 8.1 and 8.2) by another argument in report C. The author improved the text once while the audits were running (version 2); the verdicts are for this version. The published text is the author's final version, that is version 2 with the small corrections which the reports ask for (added reasons, definitions and names) and a few changes of wording; three places in Section 11 were changed after that, as report C asks: two additions on earlier work in the paragraph "Sources", and the sentence which says where $`f'(0)\ne0`$ is used. No theorem, no estimate and no exponent has changed. Two side remarks of the final version were not in the audited one: the second of the three weaker statements in Section 0 is now restricted to $`s\ge1`$, and Section 11 has a rough count of the size of $`\lambda_0`$ for a slightly different proof of Lemma 4.2(d). The statement, the paragraph on the relation to the first proof and the table of contents were added for the publication. The author had written the formulas in plain text; for display on GitHub they are typeset, and the text is divided into two files. It is not refereed, and no human has checked it. sha256 of the version that was audited (version 2): 2ccf74f18181b5e5546b86e7fa07addba00b65f54cf949badfdec93538480c13; of the final version: 7429200ce9f1b7f53bb27f71a60ef3f24f6b3819413ea02f823dd1dd6dddfa56.*

# A second proof for P138: invariant measures absolutely continuous with respect to a Gaussian measure on $`C^\infty(𝕋)`$ for NLS on the circle

**The statement that the author was given.** On the circle $`𝕋=ℝ/2\piℤ`$ consider

```math
iu_t=-u_{xx}+f(|u|^2)u,\qquad(1)
```

where $`f`$ is a real polynomial with $`f(0)=0`$ and $`f'(0)\ne0`$ (for instance $`f(y)=y+y^2`$, for which the equation is not one of the known integrable ones). There is no external parameter and no potential in the equation.

*Claim.* For every such $`f`$ there are positive numbers $`a_n`$ ($`n\inℤ`$) and a probability measure $`\mu`$ on the Borel sets of $`C^\infty(𝕋)`$ such that

(i) if $`\gamma_n`$ ($`n\inℤ`$) are independent standard complex Gaussian variables, the series $`u=\sum_na_n^{1/2}\gamma_ne^{inx}`$ converges in $`C^\infty(𝕋)`$ almost surely; let $`\rho`$ be the distribution of $`u`$ (since all $`a_n`$ are positive, the support of the Gaussian measure $`\rho`$ is the whole space $`C^\infty(𝕋)`$);

(ii) $`\mu`$ is absolutely continuous with respect to $`\rho`$;

(iii) for $`\mu`$-almost every $`u_0`$ the equation (1) has a global solution $`u\in C(ℝ;C^\infty(𝕋))`$ with $`u(0)=u_0`$ (it is unique), and $`\mu`$ is invariant under the maps $`u_0\mapsto u(t)`$, $`t\inℝ`$.

The numbers $`a_n`$ could be chosen freely. Three weaker statements were named, too; they are listed in Section 0 after the theorem, the second one there only for $`s\ge1`$.

*Relation to the first proof* (added for the publication). The first proof is `NOTE-SMOOTH-DATA.md` (Theorem S2) with the notes which it uses. These are two proofs of the claim, that is, of the statement that there is an invariant probability measure on $`C^\infty(𝕋)`$ which is absolutely continuous with respect to a Gaussian measure. They are not two proofs of literally the same theorem: the variances, the invariant measures and the bounds for the density differ, and only the first proof gives invariant tori. There $`a_n=A\exp(-ℒ(\log\max(1,|n|)))`$ with a convex function $`ℒ`$ whose slope tends to infinity, but not faster than a power $`t^\alpha`$ with $`\alpha<1`$. Here $`a_n=\exp(-2\lambda_0-2|n|^\theta)`$, $`0<\theta\le1/100`$. No sequence belongs to both classes. In both proofs the data have to be extremely small. In the first proof the density of the measure is at most $`1+A^{10^{-7}}`$ (in the second one at most $`8e`$), the measure is close to the Gaussian measure in total variation, and it can be chosen as an integral over invariant tori of full dimension. The proof below says nothing on tori. It is self-contained and uses nothing from the other texts of this collection.

**Contents.**

| Section | File |
|---|---|
| 0. Result | this file |
| 1. Reduction to a statement on truncated systems | this file |
| 2. Hamiltonian, frozen mass | this file |
| 3. Scales | this file |
| 4. Arithmetic | this file |
| 5. Majorants, Poisson brackets, Lie series | this file |
| 6. Functions of the actions | this file |
| 7. The iteration | [`INDEPENDENT-PROOF-2.md`](INDEPENDENT-PROOF-2.md) |
| 8. The nonresonant set has large measure | [`INDEPENDENT-PROOF-2.md`](INDEPENDENT-PROOF-2.md) |
| 9. Typical points: displacement and variation of $`E`$ | [`INDEPENDENT-PROOF-2.md`](INDEPENDENT-PROOF-2.md) |
| 10. Proof of Proposition 1 | [`INDEPENDENT-PROOF-2.md`](INDEPENDENT-PROOF-2.md) |
| 11. Comments | [`INDEPENDENT-PROOF-2.md`](INDEPENDENT-PROOF-2.md) |
| Supplements: A. Details for the delicate steps, B. Order of the constants and uniformity (not part of the proof) | [`INDEPENDENT-PROOF-DETAILS.md`](INDEPENDENT-PROOF-DETAILS.md) |

## 0. Result

$`𝕋=ℝ/2\piℤ`$. The equation is (1) $`iu_t=-u_{xx}+f(|u|^2)u`$. **Claim.** For every real polynomial $`f`$ with $`f(0)=0`$, $`f'(0)\ne0`$ there are $`a_n>0`$ $`(n\inℤ)`$ and a probability measure $`\mu`$ on the Borel sets of $`C^\infty(𝕋)`$ such that (i) $`u=\sum a_n^{1/2}\gamma_ne^{inx}`$, $`\gamma_n`$ independent standard complex Gaussian, converges in $`C^\infty`$ a.s.; $`\rho`$ is the law of $`u`$; (ii) $`\mu\ll\rho`$; (iii) for $`\mu`$-a.e. $`u_0`$ (1) has a unique global solution $`u\in C(ℝ;C^\infty)`$, $`u(0)=u_0`$, and $`\mu`$ is invariant under $`u_0\to u(t)`$, $`t\inℝ`$.

**Theorem.** Let $`f`$ be a real polynomial, $`f(0)=0`$, $`b:=f'(0)\ne0`$, and let $`0<\theta\le1/100`$. There is $`\lambda_*(f,\theta)`$ such that for every $`\lambda_0\ge\lambda_*`$ the numbers

```math
a_n=\exp(-2\lambda_0-2|n|^\theta),\qquad n\inℤ ,
```

have the properties (i), (ii), (iii) of the claim. Moreover $`\mu=g\cdot\rho`$ with a bounded density, $`0\le g\le8e`$.

So the claim is true for every real polynomial $`f`$ with $`f(0)=0`$, $`f'(0)\ne0`$. (Normalisation $`𝐄|\gamma_n|^2=1`$; another normalisation only changes $`\lambda_0`$.) Three weaker statements follow: 1. the claim for a single $`f`$ for which (1) is not one of the known integrable equations, for instance $`f(y)=y+y^2`$; 2. the claim with $`H^s(𝕋)`$ in place of $`C^\infty(𝕋)`$, for every fixed $`s\ge1`$; 3. for such an $`f`$ there is an invariant probability measure on $`C^\infty(𝕋)`$ which gives measure 0 to every countable union of sets of finite Hausdorff dimension in $`H^1(𝕋)`$ (namely $`\mu=g\cdot\rho`$, with $`g`$ from Section 1, Step 3). For statement 3: a set of finite Hausdorff dimension $`d`$ in $`H^1`$ projects to a Lebesgue-null set on the first $`m`$ modes if $`2m>d`$, so it is $`\rho`$-null, hence $`\mu`$-null.

**Conventions.** $`N\ge1`$ is a truncation, $`\Lambda=\{n\inℤ:|n|\le N\}`$, $`V_N=\mathrm{span}\{e^{inx}:n\in\Lambda\}`$; from Section 2 on all sums over modes $`n,l`$ are over $`\Lambda`$. $`I_n=|u_n|^2`$, $`M=\sum I_n`$, $`\langle n\rangle=1+|n|`$, $`\lambda_n=\lambda_0+|n|^\theta`$, so $`a_n=e^{-2\lambda_n}`$. $`E(u)=\sum_nI_n/a_n`$. $`\rho_N`$ is the law of $`\sum_{n\in\Lambda}a_n^{1/2}\gamma_ne^{inx}`$; its density is $`\mathrm{const}\cdot e^{-E}`$. $`\|u\|^2_{H^1}=\sum(1+n^2)|u_n|^2`$. $`C`$ denotes constants depending only on $`f`$ and $`\theta`$. "$`\lambda_0`$ large" means $`\lambda_0\ge\lambda_*(f,\theta)`$. No bound depends on $`N`$, on the time $`T`$, on $`\kappa`$, on the step $`i`$ or on a mode, unless this is said (coefficients such as $`b_\kappa`$, $`q_k`$, $`c_{k,m}`$ below may depend on $`N`$, their bounds do not). $`\ell_i=(1.01)^i\lambda_0`$ $`(i\ge0)`$, $`\ell_{-1}:=\lambda_0`$. $`𝔭_i`$ denotes any quantity $`\le C\ell_i^C`$. As $`\ell_i\ge\lambda_0`$, for $`\lambda_0`$ large we have $`𝔭_ie^{-\varepsilon\ell_i}\le e^{-\varepsilon'\ell_i}`$ whenever $`\varepsilon'<\varepsilon`$ are among the finitely many numerical constants used below. In Section 7, §7.4 denotes a subsection and (7.4) an equation.

## 1. Reduction to a statement on truncated systems

Truncated equation: $`iu_t=-u_{xx}+\Pi_N(f(|u|^2)u)`$ on $`V_N`$, flow $`\Phi^N_t`$ (global, since $`M`$ is conserved).

**Proposition 1.** For $`\lambda_0`$ large, all $`N\ge1`$ and all $`T>0`$:

```math
\rho_N\{u:\ \sup_{|t|\le T}(E(\Phi^N_tu)-E(u))\le1\}\ge1/4 .\qquad(\star)
```

**Proposition 1 implies the Theorem.** (i) $`\sum\langle n\rangle^sa_n^{1/2}𝐄|\gamma_n|<\infty`$ for all $`s`$, so the series converges in $`C^\infty`$ a.s.

*Step 1.* Let $`𝖿(y)=\int_0^yf`$. $`M`$ and $`H(u)=\sum n^2I_n+(1/2\pi)\int𝖿(|u|^2)dx`$ are conserved by $`\Phi^N`$ and by (1) (for $`H^1`$ solutions of (1): approximate by smooth data), $`\|u\|^2_{H^1}=M+H-(1/2\pi)\int𝖿(|u|^2)`$, $`|𝖿(y)|\le Cy^2`$ for $`0\le y\le1`$, $`\|u\|_\infty\le C\|u\|_{H^1}`$. By continuity in $`t`$ there is $`\delta_0=\delta_0(f)>0`$ such that for all $`\delta\le2\delta_0`$: $`\|u(0)\|_{H^1}\le\delta`$ implies $`\|u(t)\|_{H^1}\le2\delta`$ for all $`t`$, for $`\Phi^N`$ (all $`N`$) and for (1). Consequently (1) has a unique global $`H^1`$ solution $`\Phi_tu_0`$ for $`u_0\in B:=\{\|u\|_{H^1}\le2\delta_0\}`$; by the tame estimate $`\|f(|u|^2)u\|_{H^s}\le C_s(\|u\|_\infty)\|u\|_{H^s}`$ it stays in $`H^s`$, $`s\ge1`$, if $`u_0\in H^s`$, so $`C^\infty`$ data give solutions in $`C(ℝ;C^\infty)`$. For $`u_0\in B`$, $`\Phi^N_t\Pi_Nu_0\to\Phi_tu_0`$ in $`H^1`$, locally uniformly in $`t`$: $`w=\Phi_tu_0-\Phi^N_t\Pi_Nu_0`$ satisfies $`\|w(t)\|\le\|(1-\Pi_N)u_0\|+|\int_0^t\|(1-\Pi_N)𝒩(u(s))\|ds|+C|\int_0^t\|w\|ds|`$, $`𝒩(u)=f(|u|^2)u`$, and $`s\mapsto𝒩(u(s))`$ is continuous into $`H^1`$.

*Step 2.* Let $`E^+(u)=\sup_{t\inℝ}E(\Phi^N_tu)`$ on $`V_N`$; it is finite (mass conservation), lower semicontinuous and $`\Phi^N`$-invariant. The sets in (★) are closed and decrease in $`T`$, so $`\rho_N\{E^+-E\le1\}\ge1/4`$. For $`\lambda_0`$ large $`\rho\{\|u\|_{H^1}>\delta_0\}\le\delta_0^{-2}\sum(1+n^2)a_n\le1/8`$. Let $`S_N=\{u\in V_N:\ \sup_t\|\Phi^N_tu\|_{H^1}\le2\delta_0\}`$ (closed, invariant, contains $`\{\|u\|_{H^1}\le\delta_0\}`$) and $`G_N=1_{S_N}e^{E-E^+}\in[0,1]`$. The measure $`G_N\rho_N=\mathrm{const}\cdot1_{S_N}e^{-E^+}d\mathrm{Leb}`$ is $`\Phi^N`$-invariant (Liouville), with mass $`Z_N\ge e^{-1}(1/4-1/8)=1/(8e)`$.

*Step 3.* Let $`g_N=(G_N\circ\Pi_N)/Z_N`$ on $`H^1`$. Then $`0\le g_N\le8e`$, $`\int g_Nd\rho=1`$. $`L^1(\rho)`$ is separable, so a subsequence converges weak-star in $`L^\infty(\rho)`$ to some $`g`$, $`0\le g\le8e`$, $`\int g\,d\rho=1`$. Put $`\mu=g\cdot\rho`$. As $`g_N=0`$ unless $`\|\Pi_Nu\|_{H^1}\le2\delta_0`$, $`\int_{B^c}g_Nd\rho\le8e\cdot\rho\{\|u\|>2\delta_0\ge\|\Pi_Nu\|\}\to0`$, so $`\mu(B)=1`$.

*Step 4.* Let $`\varphi`$ be bounded and continuous on $`H^1`$, $`t\inℝ`$. Invariance of $`G_N\rho_N`$ gives $`\int\varphi(\Phi^N_t\Pi_Nu)g_N(u)d\rho=\int\varphi(\Pi_Nu)g_N(u)d\rho`$. The right side tends to $`\int\varphi d\mu`$ (dominated convergence and weak-star convergence). The left side is $`o(1)+\int_B\varphi(\Phi^N_t\Pi_Nu)g_Nd\rho\to\int_B\varphi(\Phi_tu)d\mu`$ by Step 1. Hence $`(\Phi_t)_*\mu=\mu`$ on Borel sets of $`H^1`$. By (i) and $`\mu\ll\rho`$, $`\mu(C^\infty)=1`$. The set $`X=\{u\in C^\infty:\Phi_tu\in B\ \forall t\inℝ\}`$ is invariant and $`\mu(X)=1`$ (rational $`t`$ and continuity in $`t`$). The Borel sets of the Polish space $`C^\infty`$ are the traces of the Borel sets of $`H^1`$ (Lusin–Souslin, the inclusion being continuous and injective), so $`\mu`$ is an invariant probability measure on $`C^\infty`$, and (iii) holds. ∎

It remains to prove Proposition 1.

## 2. Hamiltonian, frozen mass

$`\{G,F\}:=-i\sum_n(\partial_{u_n}G\,\partial_{\bar u_n}F-\partial_{\bar u_n}G\,\partial_{u_n}F)`$ is the derivative of $`G`$ along the flow $`i\dot u_n=\partial_{\bar u_n}F`$ of $`F`$. $`\Phi^N`$ is the flow of $`H`$. For $`k\inℤ^\Lambda`$ let $`u^{(k)}=\prod_{k_n>0}u_n^{k_n}\prod_{k_n<0}\bar u_n^{|k_n|}`$, $`|k|=\sum|k_n|`$, $`|k|_2`$ the Euclidean norm, and $`𝒦=\{k\inℤ^\Lambda:\sum k_n=0,\ \sum nk_n=0\}`$. For $`k\in𝒦\setminus\{0\}`$, $`|k|`$ is even and $`\ge4`$ ($`|k|=2`$ forces $`k=e_a-e_b`$ with $`a=b`$). $`\{I_n,u^{(k)}\}=ik_nu^{(k)}`$, so $`\{h(I),A(I)u^{(k)}\}=i(k\cdot\partial_Ih)A(I)u^{(k)}`$, and all functions $`\sum_{k\in𝒦}A_k(I)u^{(k)}`$ Poisson-commute with $`M`$.

**Lemma 2.1.** For $`0\le\kappa\le1`$ there is a real function $`𝓗^\kappa`$ on $`V_N`$, polynomial in $`\kappa`$, with $`H(u)=𝓗^{M(u)}(u)`$ and

```math
𝓗^\kappa=c(\kappa)+\sum n^2I_n-(b_\kappa/2)\sum I_n^2+Q+P^\sharp,\qquad Q=\sum_{k\in𝒦,|k|=4}q_ku^{(k)},\qquad P^\sharp=\sum c_{k,m}I^mu^{(k)} ,
```

where the monomials of $`P^\sharp`$ have $`k\in𝒦`$ and degree $`|k|+2|m|\in\{6,8,\dots,2\deg f+2\}`$, $`|q_k|,|c_{k,m}|\le C`$, $`|b_\kappa-b|\le C\kappa`$, and **no monomial of $`\sum I_n^2`$, $`Q`$, $`P^\sharp`$ has $`(k_n,m_n)=(0,1)`$ for some $`n`$** (2.1).

*Proof.* For $`r\ge2`$, $`(1/2\pi)\int|u|^{2r}dx=\sum(r!)^2/(\alpha!\beta!)\cdot u^\alpha\bar u^\beta`$ over $`|\alpha|=|\beta|=r`$, $`\sum n\alpha_n=\sum n\beta_n`$. Put $`k=\alpha-\beta`$, $`m=\min(\alpha,\beta)`$, so $`u^\alpha\bar u^\beta=I^mu^{(k)}`$. Let $`S`$ be the set of $`n`$ with $`(k_n,m_n)=(0,1)`$, $`m^\circ=m-1_S`$, and $`W`$ the support of $`(k,m^\circ)`$. For fixed $`(k,m^\circ)`$ the coefficient does not depend on $`S`$, and $`S`$ runs through all subsets of $`\Lambda\setminus W`$ of the fixed size $`t=r-|k|/2-|m^\circ|`$. So the sum over $`S`$ is the elementary symmetric polynomial $`e_t(I_n:n\in\Lambda\setminus W)`$ (if $`t>|\Lambda\setminus W|`$ this is 0; one may leave it out). By Newton's identities it is a polynomial in the power sums $`s_j=\sum_{n\in\Lambda}I_n^j-\sum_{n\in W}I_n^j`$ $`(2\le j\le t)`$ and $`s_1=M-\sum_{n\in W}I_n`$. Expand. The factors $`I_n^j`$ with $`j\ge2`$ create no $`(0,1)`$, and the factors $`I_n^j`$, $`j\ge1`$, with $`n\in W`$ multiply a monomial with $`(k_n,m^\circ_n)\notin\{(0,0),(0,1)\}`$, hence create no $`(0,1)`$. Each monomial arises in at most $`C(r)`$ ways with coefficients $`\le C(r)`$. Now put $`M=\kappa`$. In degree 2 there is nothing left; in degree 4 only $`I_n^2`$ (with a coefficient independent of $`n`$, since the $`k=0`$ part of the integral is a symmetric function of the $`I_n`$) and $`u^{(k)}`$, $`|k|=4`$. For $`r=2`$ the $`k=0`$ part is $`2M^2-\sum I_n^2`$, which gives $`-(b/2)\sum I_n^2`$; the terms $`r\ge3`$ contribute $`O(\kappa)`$. ∎

On $`\{M=\kappa\}`$ we have $`dH=d𝓗^\kappa+(\partial_\kappa𝓗^\kappa)dM`$. $`M`$ generates the phase rotations, which commute with the flow of $`𝓗^\kappa`$. So for $`M(u)=\kappa`$ the orbit $`\Phi^N_tu`$ is the orbit of $`u`$ under $`𝓗^\kappa`$ multiplied by a time dependent phase $`e^{-i\beta(t)}`$. In particular **$`E(\Phi^N_tu)`$ is the same for $`H`$ and for $`𝓗^\kappa`$ on $`\{M=\kappa\}`$** (2.2).

From now on $`\kappa\in(0,\kappa_0]`$ is fixed, $`\kappa_0=\kappa_0(f)\le1`$ with $`|b_\kappa-b|\le|b|/10`$, and $`𝓗=𝓗^\kappa`$. All bounds are uniform in $`\kappa`$.

## 3. Scales

$`\sigma_*=10^{-5}`$, $`\sigma_i=\sigma_*(2-1/(i+1))`$, $`\varphi(x)=\min\{0.4x,\ 11/30+x/30,\ 0.55\}`$ (the breaks are at $`x=1`$ and $`x=5.5`$; $`\varphi(4.6)=0.52`$). For $`i\ge0`$:

- $`\eta_i(n)=\ell_i\varphi(\lambda_n/\ell_i)+\sigma_i\min(\lambda_n,5.5\ell_i)`$, $`R_n^{(i)}=e^{-2\eta_i(n)}`$;
- $`\mathrm{In}_i=\{n:\lambda_n\le4.6\ell_i\}`$ ("inner" modes), the others are "outer"; $`\#_i=\#\{n\inℤ:\lambda_n\le4.6\ell_i\}`$, so $`\langle n\rangle\le\#_i`$ for $`n\in\mathrm{In}_i`$;
- $`\tau_n^{(i)}=1.06\ell_i-2\eta_i(n)`$ for inner $`n`$, $`\tau_n^{(i)}=0`$ for outer $`n`$; $`\upsilon_i(n)=\tau_n^{(i)}+2\eta_i(n)`$; $`\hat X_n^{(i)}=e^{-2\upsilon_i(n)}=e^{-2\tau_n^{(i)}}(R_n^{(i)})^2`$.

For $`i=-1`$: $`\mathrm{In}_{-1}=\emptyset`$, $`R_n^{(-1)}=R_*:=2e^{-0.8\lambda_0}`$, $`\tau^{(-1)}=0`$, $`\hat X_n^{(-1)}=e^{-1.6\lambda_0}=(R_*/2)^2`$.

Facts (elementary; $`i\ge0`$):

(3.1) $`\eta_i\le0.40002\lambda_n`$, $`\eta_i\le0.5502\ell_i`$, $`\eta_0\ge0.4\lambda_0`$; $`\eta_i(n)`$ is nondecreasing in $`i`$. $`[\ell\varphi(\lambda/\ell)=\min\{0.4\lambda,(11/30)\ell+\lambda/30,0.55\ell\}.]`$

(3.2) For inner $`n`$: $`\tau_n^{(i)}\ge0.0198\ell_i`$, so $`e^{-2\tau_n}\le1/4`$; and $`\tau_n^{(i+1)}\ge\tau_n^{(i)}`$ $`[2(\eta_{i+1}-\eta_i)(n)\le(22/30)(\ell_{i+1}-\ell_i)+\sigma_*\lambda_n\le0.74(\ell_{i+1}-\ell_i)]`$.

(3.3) $`1.04\ell_i\le\upsilon_i(n)\le1.1004\ell_i`$; so $`e^{2\tau_n}R_n^{-2}=e^{2\upsilon_i(n)}\le e^{2.201\ell_i}`$. For $`i<i'`$: $`\upsilon_{i'}(n)-\upsilon_i(n)\ge0.007\ell_i`$, and also $`\hat X_n^{(i')}\le e^{-0.4\lambda_0}\hat X_n^{(-1)}`$. [$`i<i'`$, both inner: $`1.06(\ell_{i'}-\ell_i)`$. Both outer: $`\lambda_n\ge\ell_{i'}`$ and $`\ell\mapsto\min\{(11/30)\ell+\lambda/30,0.55\ell\}`$ has slope $`\ge11/30`$. Outer at $`i`$, inner at $`i'`$: $`2\eta_i(n)\le(22/30)\ell_i+(9.2/30)\ell_{i'}+0.0003\ell_i`$ and $`1.06\ell_{i'}=(22/30)\ell_{i'}+(9.8/30)\ell_{i'}.]`$

(3.4) $`\beta_i(n):=\lambda_n-2\eta_i(n)`$ $`(i\ge0)`$, $`\beta_{-1}(n):=\lambda_n-0.8\lambda_0`$, is a function of $`\lambda_n\ge\lambda_0`$ with $`\beta_i(n)\ge0.1999\lambda_n`$, and for $`\lambda_n\ge\lambda_l`$: $`0.1999(\lambda_n-\lambda_l)\le\beta_i(n)-\beta_i(l)\le\lambda_n-\lambda_l`$.

Let $`\zeta_n=(40\langle n\rangle\lambda_na_n)^{1/2}`$. By (3.4) $`\zeta_n/R_n^{(i)}\le(40\langle n\rangle\lambda_n)^{1/2}e^{-0.1999\lambda_n}`$, so for $`\lambda_0`$ large and all $`i\ge-1`$

```math
(3.5)\qquad \sum_n\zeta_n/R_n^{(i)}\le1/100,\qquad \sum_n(\zeta_n/R_n^{(i)})^{1/2}\le1/100 .
```

*Meaning.* $`R_n^{(i)}`$ is the radius for $`u_n`$ at step $`i`$, much larger than the typical size $`e^{-\lambda_n}`$. At step $`i`$ the actions of inner modes are expanded about a value $`\xi_n`$ with radius $`\hat X_n^{(i)}=e^{-2.12\ell_i}`$. The perturbation will be $`\lesssim e^{-4.4\ell_i}`$, the divisors $`\ge e^{-2.06\ell_i}`$, and $`-4.4+2.06+2.201<0`$.

## 4. Arithmetic

For $`k\in𝒦\setminus\{0\}`$ let $`n_1(k)`$ be a mode in $`\mathrm{supp}\,k`$ with maximal $`|n|`$ (if $`n`$ and $`-n`$ are both maximal, fix one choice; then each $`k`$ is counted for exactly one $`f`$ in Lemma 9.2), and $`k\cdot n^2:=\sum k_nn^2`$. Let $`B_i=2200(i+1)(i+2)`$ and

```math
K_i=\{k\in𝒦\setminus\{0\}:\ \sum_{\lambda_n\ge\ell_{i+1}}|k_n|\le5,\ \sum_{\lambda_n\ge5.5\ell_{i+1}}|k_n|\le3,\ \sum_n|k_n|\min(\lambda_n,5.5\ell_i)\le B_i\ell_i\}\quad (i\ge0) ,
```

```math
K_{-1}=\{k\in𝒦:|k|=4,\ \sum_{\lambda_n\ge5.5\lambda_0}|k_n|\le3\} .
```

**Lemma 4.1.** If $`i\ge0`$, $`k\in𝒦\setminus\{0\}`$, $`k\notin K_i`$, then $`\sum_n|k_n|(\eta_{i+1}(n)-\eta_i(n))\ge2.2(\ell_{i+1}-\ell_i)`$.

*Proof.* Let $`\Delta=\ell_{i+1}-\ell_i=\ell_i/100`$. For $`\lambda_n\ge\ell_{i+1}`$ the $`\varphi`$-part of $`\eta`$ increases by the increment of $`\min\{(11/30)\ell+\lambda_n/30,0.55\ell\}`$, which is $`\ge(11/30)\Delta`$; for $`\lambda_n\ge5.5\ell_{i+1}`$ it increases by $`0.55\Delta`$. So six legs of the first kind, or four of the second, give $`2.2\Delta`$. The $`\sigma`$-part increases by at least $`(\sigma_{i+1}-\sigma_i)\min(\lambda_n,5.5\ell_i)=\sigma_*\min(\lambda_n,5.5\ell_i)/((i+1)(i+2))`$; if the third condition fails this gives $`\ge\sigma_*B_i\ell_i/((i+1)(i+2))=0.022\ell_i=2.2\Delta`$. ∎

**Lemma 4.2.** There is $`C_1=C_1(\theta)`$ (chosen in the proof, before $`\lambda_0`$) such that with $`p_i:=\ell_i^{C_1}`$ $`(i\ge0)`$, $`p_{-1}:=p_0`$, for $`\lambda_0`$ large and $`i\ge-1`$:

(a) $`|k|\le p_i`$ for $`k\in K_i`$, and $`\#_i\le p_i`$ $`(i\ge0)`$.

(b) If $`k\in K_i`$ then $`\langle n_1(k)\rangle\le p_i`$ or $`|k\cdot n^2|\ge|n_1(k)|`$. If $`k\in𝒦`$, $`|k|=4`$, then $`|k\cdot n^2|\ge2`$.

(c) If $`k\in K_i`$ and $`\langle n_1(k)\rangle>p_i`$, then $`|\sum_nk_n/a_n|\le p_i\langle n_1(k)\rangle^{\theta-2}|k\cdot n^2|/a_{n_1(k)}`$.

(d) $`\#\{k\in K_i:\langle n_1(k)\rangle\le p_i\}\le e^{0.006\ell_i}`$ $`(i\ge0)`$.

(e) Let $`i\ge0`$, $`k\in K_i`$, $`|k|\ge6`$, and let $`k_{\mathrm{low}}`$ be the restriction of $`k`$ to $`\{\lambda_n<\ell_{i+1}\}`$. Then $`k_{\mathrm{low}}\ne0`$, and there is $`e\inℤ^\Lambda`$ supported in $`\{\lambda_n<\ell_{i+1}\}`$ with $`\sum e_n=0`$, $`|e|\le p_i`$, $`k\cdot e=|k_{\mathrm{low}}|_2^2`$, $`|k|_2\le6|k_{\mathrm{low}}|_2`$, $`|e|_2\le6|k_{\mathrm{low}}|_2`$.

*Proof.* (a) $`\min(\lambda_n,5.5\ell_i)\ge\lambda_0`$, so $`|k|\le B_i\ell_i/\lambda_0\le C(1+i)^2(1.01)^i=𝔭_i`$. $`\#_i\le1+2(4.6\ell_i)^{1/\theta}`$.

(b) Let $`Q=(5.5\ell_{i+1}-\lambda_0)^{1/\theta}`$ ($`Q=(4.5\lambda_0)^{1/\theta}`$ if $`i=-1`$), $`q=|k|`$, $`X=|n_1(k)|`$. Legs are modes counted with multiplicity $`|k_n|`$ and sign $`s=\mathrm{sgn}\,k_n`$. At most three legs are far $`(|n|\ge Q)`$. Let $`R_1`$, $`R_2`$ be the sums of $`s\cdot n`$, $`s\cdot n^2`$ over the near legs, $`|R_1|\le qQ`$, $`|R_2|\le qQ^2`$. By (a) and the definition of $`Q`$, $`q`$ and $`Q`$ are at most powers of $`\ell_i`$ with exponents depending only on $`\theta`$, so we can choose $`C_1`$ with $`p_i\ge C(q^2Q^2+1)`$, $`C`$ as large as needed here, in (c) and in (e); then $`\langle n_1(k)\rangle>p_i`$ implies $`X\ge12q^2Q^2`$. We show $`|k\cdot n^2|\ge X`$ if $`X\ge12q^2Q^2`$. No far leg: $`X<Q`$. One far leg: $`X=|R_1|\le qQ`$. So there are 2 or 3 far legs. *Equal signs:* $`|k\cdot n^2|\ge X^2-qQ^2\ge X^2/2\ge X`$. *Two far legs $`f_1,f_2`$ of opposite sign, $`|f_1|=X`$:* $`r=f_1-f_2`$ satisfies $`|r|=|R_1|\le qQ`$ and $`r\ne0`$ (no cancellation in $`k`$), $`|f_1^2-f_2^2|=|r||2f_1-r|\ge2X-1`$, so $`|k\cdot n^2|\ge2X-1-qQ^2\ge X`$. *Three far legs, up to a global sign $`g_1,g_2`$ with $`+`$, $`g_3`$ with $`-`$:* $`g_3=g_1+g_2+R_1`$, and with $`A=|g_1+R_1|=|g_3-g_2|\ge1`$, $`B=|g_2+R_1|=|g_3-g_1|\ge1`$

```math
(4.1)\qquad k\cdot n^2=-2(g_1+R_1)(g_2+R_1)+R_1^2+R_2,\qquad |k\cdot n^2|\ge2AB-2q^2Q^2 ,
```

$`X\le A+B+qQ`$ and $`2AB\ge2(A+B)-2`$, so $`|k\cdot n^2|\ge2X-2qQ-2-2q^2Q^2\ge X`$. If $`|k|=4`$, $`k=e_a+e_b-e_c-e_d`$, $`a+b=c+d`$, then $`k\cdot n^2=-2(c-a)(c-b)`$, and $`c\notin\{a,b\}`$.

(c) Let $`G(x)=e^{2\lambda_0+2|x|^\theta}`$, so $`1/a_n=G(n)\le G(X)`$ on $`\mathrm{supp}\,k`$. For $`\lambda_0`$ large, $`e^{(1-2^{-\theta})x^\theta}\ge x^3`$ for $`x\ge p_i/4`$. By (b) the right side of (c) is $`\ge Y:=\tfrac14p_iX^{\theta-2}|k\cdot n^2|G(X)\ge\tfrac14p_iX^{\theta-1}G(X)`$. *Near legs:* $`X\ge Q^2`$, $`Q^\theta\ge4`$ give $`X^\theta\ge4Q^\theta`$, so $`qG(Q)\le qe^{-X^\theta}G(X)\le qX^{-3}G(X)\le Y/8`$. *Far legs, equal signs:* $`|k\cdot n^2|\ge X^2/2`$, and $`3G(X)\le Y/8`$. *Two far legs of opposite sign:* both lie on the same side of 0 at distance $`\ge X/2`$ from 0, $`|G'(x)|=2\theta|x|^{\theta-1}G(x)`$, so $`|G(f_1)-G(f_2)|\le4\theta qQX^{\theta-1}G(X)\le Y/8`$. *Three far legs as above, $`|g_1|\ge|g_2|`$:* if $`|g_2|\le|g_1|/2`$, then $`|g_1|\ge X/2`$, $`G(g_2)\le e^{-2(1-2^{-\theta})|g_1|^\theta}G(X)\le X^{-2}G(X)\le Y/8`$; $`|g_3-g_1|=B\le\tfrac34|g_1|`$, so $`g_1,g_3`$ lie on the same side at distance $`\ge X/8`$ and $`|G(g_3)-G(g_1)|\le16\theta BX^{\theta-1}G(X)`$; $`A\ge X/4`$, so $`|k\cdot n^2|\ge XB/2-2q^2Q^2\ge XB/4`$ and $`Y\ge p_iBX^{\theta-1}G(X)/16`$. If $`|g_2|>|g_1|/2`$, then $`|g_2|\ge X/4`$, $`A,B\ge X/8`$, $`|k\cdot n^2|\ge X^2/64`$ and $`3G(X)\le Y/8`$.

(d) Let $`\varepsilon=0.005/B_i`$, $`w(n)=\min(\lambda_n,5.5\ell_i)`$. The number is $`\le\sum_ke^{\varepsilon(B_i\ell_i-\sum|k_n|w(n))}=e^{0.005\ell_i}\prod_{\langle n\rangle\le p_i}(1+2/(e^{\varepsilon w(n)}-1))`$. The logarithm of the product is $`\le2(1+1/(\varepsilon\lambda_0))\sum_{\langle n\rangle\le p_i}e^{-\varepsilon w(n)}`$, and $`\sum e^{-\varepsilon w(n)}\le\sum_{n\inℤ}e^{-\varepsilon|n|^\theta}+2p_ie^{-5.5\varepsilon\ell_i}\le C(1+i)^{2/\theta}+2p_ie^{-0.0275\ell_i/B_i}`$. As $`\ell_i/B_i\ge c(\lambda_0\ell_i)^{1/2}`$, the last term is $`\le1`$ for $`\lambda_0`$ large. So the logarithm is $`\le C(1+i)^C\le0.001\ell_i`$ for $`\lambda_0`$ large.

(e) At most five legs have $`\lambda_n\ge\ell_{i+1}`$, so $`k_{\mathrm{low}}\ne0`$, and $`s:=\sum_n(k_{\mathrm{low}})_n`$ satisfies $`|s|\le5`$. If $`s=0`$ take $`e=k_{\mathrm{low}}`$. Otherwise let $`n_0`$ be the smallest positive integer not in $`\mathrm{supp}\,k`$. Then $`n_0\le|k|+1`$ and $`n_0^\theta\le(C(1+i)^2(1.01)^i)^\theta<\ell_{i+1}-\lambda_0`$ for $`\lambda_0`$ large, so $`\lambda_{n_0}<\ell_{i+1}`$. If $`n_0>N`$, all modes of $`\Lambda`$ have $`\lambda_n<\ell_{i+1}`$, $`k=k_{\mathrm{low}}`$ and $`s=0`$. So $`n_0\in\Lambda`$, and $`e=k_{\mathrm{low}}-s\cdot e_{n_0}`$ has the properties, since $`k_{n_0}=0`$ and $`|k|_2,|e|_2\le|k_{\mathrm{low}}|_2+5`$. ∎

## 5. Majorants, Poisson brackets, Lie series

Fix $`i\ge-1`$ and a *centre* $`\xi=(\xi_n)_{n\in\mathrm{In}_i\cap\Lambda}`$, $`0\le\xi_n\le10\lambda_na_n`$. Write $`R_n,\tau_n`$ for $`R_n^{(i)},\tau_n^{(i)}`$, $`J_n=I_n-\xi_n`$ for inner $`n`$, $`J_n=I_n`$ for outer $`n`$. A *series in the frame* $`(i,\xi)`$ is $`P=\sum P_{k,m}J^mu^{(k)}`$, $`k\in𝒦`$, $`m\inℕ_0^\Lambda`$; $`S_n:=|k_n|+2m_n`$. For $`\nu\in\Lambda`$ define weights

$`t_\nu(k,m)=\langle\nu\rangle`$ if $`(k_\nu,m_\nu)=(0,1)`$, else 1; $`\tilde t_\nu(k,m)=\langle\nu\rangle`$ if $`k_\nu\ne0`$ or $`(k_\nu,m_\nu)=(0,1)`$, else 1.

$`[P]^\nu(y)=\sum|P_{k,m}|t_\nu(k,m)\prod_ne^{-2\tau_nm_n}y_n^{S_n}`$ for $`y\in[0,\infty)^\Lambda`$; $`[P]^{\nu\sim}`$ is defined with $`\tilde t_\nu`$ and $`[P]`$ with weight 1. Let

$`𝒴_i^\delta=\{y:\sum y_n/R_n\le1-\delta,\ y_n\ge\zeta_n\text{ for inner }n\}`$, $`𝒴_i=𝒴_i^0`$, $`𝐃_i=\sum_nR_n\partial_{y_n}`$, $`\|P\|_{i,\delta}=\max_\nu\sup_{𝒴_i^\delta}𝐃_i[P]^\nu`$, $`\|P\|_i=\|P\|_{i,0}`$; $`\|P\|^\sim`$ is defined with $`[P]^{\nu\sim}`$.

(The operator $`𝐃_i`$ leaves one leg free; by momentum conservation this gives bounds uniform in $`N`$. The weight $`t_\nu`$ records that terms linear in $`J_\nu`$ without $`u_\nu`$ carry a factor $`1/\langle\nu\rangle`$; this is needed for the twist.) Since $`R_n\partial_{y_n}y^S=S_n(R_n/y_n)y^S\ge S_ny^S`$ on $`𝒴_i`$,

(5.1) $`[P]^\nu\le𝐃_i[P]^\nu`$ on $`𝒴_i`$ if $`P`$ has no constant term.

*Order $`\ll`$.* Write $`y_n=\zeta_n+z_n`$ for inner $`n`$, $`y_n=z_n`$ for outer $`n`$. $`A\ll B`$ means that every coefficient of $`A`$ as a power series in $`z`$ is $`\le`$ that of $`B`$. For series with nonnegative coefficients $`\ll`$ is preserved by sums, products, $`\partial_{y_n}`$; it implies $`A\le B`$ on $`𝒴_i`$. Since $`\langle n\rangle\xi_n\le\zeta_n^2/4`$ and $`e^{-2\tau_n}\le1/4`$,

(5.2) $`\langle n\rangle\xi_n+e^{-2\tau_n}y_n^2\ll y_n^2`$ for inner $`n`$.

**Lemma 5.1.** $`[PP']^\nu\ll[P]^\nu[P']^{\nu\sim}`$ and $`[\{P,F\}]^\nu\ll\sum_ne^{2\tau_n}\partial_{y_n}[P]^\nu\cdot\partial_{y_n}[F]^{\nu\sim}`$.

*Proof.* It suffices to consider monomials, which are products over $`n`$ of one-mode monomials $`v=J^mu^{(\kappa)}`$, $`v'=J^{m'}u^{(\kappa')}`$, and $`\{\prod P_n,\prod F_n\}=\sum_n\{P_n,F_n\}\prod_{l\ne n}P_lF_l`$. *Unweighted, products:* with $`c=(|\kappa|+|\kappa'|-|\kappa+\kappa'|)/2`$, $`vv'=J^{m+m'}I^cu^{(\kappa+\kappa')}`$. For outer $`n`$ the majorants agree. For inner $`n`$, $`I^c=(\xi+J)^c`$ has majorant $`(\xi+e^{-2\tau}y^2)^c\ll y^{2c}`$. *Brackets, outer $`n`$:* $`\{u^\alpha\bar u^\beta,u^{\alpha'}\bar u^{\beta'}\}=-i(\alpha\beta'-\beta\alpha')u^{\alpha+\alpha'-1}\bar u^{\beta+\beta'-1}`$ and $`|\alpha\beta'-\beta\alpha'|\le(\alpha+\beta)(\alpha'+\beta')`$. *Brackets, inner $`n`$:* $`\{v,v'\}=i(m\kappa'-m'\kappa)J^{m+m'-1}u^{(\kappa)}u^{(\kappa')}+J^{m+m'}\{u^{(\kappa)},u^{(\kappa')}\}`$; the last bracket is 0 if $`\kappa\kappa'\ge0`$ and equals $`\pm i\kappa\kappa'I^{c-1}u^{(\kappa+\kappa')}`$ if $`\kappa\kappa'<0`$. By the product case the majorant is $`\ll[e^{2\tau}|m\kappa'-m'\kappa|+|\kappa\kappa'|]e^{-2\tau(m+m')}y^{S+S'-2}`$, and the bracket $`[\cdot]`$ is $`\le e^{2\tau}(|\kappa|+2m)(|\kappa'|+2m')=e^{2\tau}SS'`$. *Weights:* we need $`t_\nu(v'')\le t_\nu(v)\tilde t_\nu(v')`$ for each one-mode monomial $`v''`$ at $`\nu`$ occurring in $`vv'`$ or $`\{v,v'\}`$. This is clear unless $`v''=J_\nu`$. Then $`\kappa'=-\kappa`$. If $`\kappa'\ne0`$, $`\tilde t_\nu(v')=\langle\nu\rangle`$. If $`\kappa=\kappa'=0`$, then $`\{v,v'\}=0`$, and in $`vv'=J^{m+m'}`$ one of $`m,m'`$ is 1 and the other 0. ∎

**Lemma 5.2 (Lie series).** Let $`F`$, $`G`$ be series in the frame $`(i,\xi)`$, $`\delta>0`$, $`\delta'\ge0`$, $`\delta+\delta'\le1/2`$, $`\|G\|_{i,\delta'}<\infty`$ and $`\chi:=\max_n(e^{2\tau_n}R_n^{-2})\|F\|^\sim_{i,\delta'}\le\delta/4`$. Then $`\|\{G,F\}\|_{i,\delta'+\delta}\le(2\chi/\delta)\|G\|_{i,\delta'}`$, and for $`|t|\le1`$ the series $`G_t=\sum_r(t^r/r!)\mathrm{ad}_F^rG`$, $`\mathrm{ad}_FG=\{G,F\}`$, converges and $`\|G_t\|_{i,\delta'+\delta}\le(1+4\chi/\delta)\|G\|_{i,\delta'}`$.

*Proof.* Fix $`\nu`$; $`V_n=e^{2\tau_n}\partial_{y_n}[F]^{\nu\sim}`$, $`g=[G]^\nu`$, $`\psi=𝐃_i[F]^{\nu\sim}`$. These are power series in $`z`$ with nonnegative coefficients, hence nondecreasing, and convex along lines with nonnegative direction. On $`𝒴_i^{\delta'}`$

```math
(5.3)\qquad \sum V_n/R_n\le\max_n(e^{2\tau_n}R_n^{-2})\psi\le\chi .
```

If $`y\in𝒴_i^{\delta'+\delta''}`$, then $`y+sR_ne_n\in𝒴_i^{\delta'}`$ for $`s\le\delta''`$, and convexity gives

```math
(5.4)\qquad \partial_{y_n}\psi(y)\le\|F\|^\sim_{i,\delta'}/(\delta''R_n),\quad\text{so}\quad 𝐃_iV_n=e^{2\tau_n}\partial_{y_n}\psi\le\chi R_n/\delta'' .
```

*Bracket.* $`𝐃_i(\sum V_n\partial_ng)=\sum V_n\partial_n(𝐃_ig)+\sum(𝐃_iV_n)\partial_ng`$. For $`y\in𝒴_i^{\delta'+\delta}`$ the first sum is the derivative of $`𝐃_ig`$ in direction $`V`$, and $`y+sV\in𝒴_i^{\delta'}`$ for $`s\le\delta/\chi`$, so it is $`\le(\chi/\delta)\|G\|_{i,\delta'}`$ by convexity. The second is $`\le(\chi/\delta)𝐃_ig`$. Use Lemma 5.1.

*Lie series.* By Lemma 5.1 and induction $`[\mathrm{ad}_F^rG]^\nu\ll(V\cdot\nabla)^rg`$. Let $`y\in𝒴_i^{\delta'+\delta}`$ and $`dY/ds=V(Y)`$, $`Y(0)=y`$. By (5.3), $`Y(s)\in𝒴_i^{\delta'+3\delta/4}`$ for $`0\le s\le1`$. If $`y^\circ\in𝒴_i^{\delta'+3\delta/4}`$, then $`y^\circ+\varepsilon(R_n)_n\in𝒴_i^{\delta'}`$ for small $`\varepsilon>0`$ ($`\Lambda`$ is finite), so $`g`$ and $`V`$, series in $`z`$ with nonnegative coefficients, converge there and are analytic near $`y^\circ`$. Hence $`s\mapsto g(Y(s))`$ is real analytic on a neighbourhood of $`[0,1]`$, with Taylor coefficients $`(V\cdot\nabla)^rg(y)/r!\ge0`$ at 0. By Pringsheim's theorem its Taylor series at 0 has radius of convergence $`>1`$. So $`[G_t]^\nu(y)\le g(Y(|t|,y))`$, and likewise after applying $`𝐃_i`$ ($`g(Y(s,y))=\sum_rs^r(V\cdot\nabla)^rg(y)/r!`$ is a series in $`z`$ with nonnegative coefficients, which may be differentiated term by term: the same argument applies to $`y+\varepsilon(R_n)_n`$ for small $`\varepsilon>0`$, so $`y`$ is an interior point of the domain of convergence). $`W_n:=\sum_lR_l\partial_{y_l}Y_n`$ satisfies $`W_n(0)=R_n`$, $`dW_n/ds=\sum_l(\partial_lV_n)(Y)W_l`$. As long as $`W_l\le2R_l`$ for all $`l`$, $`dW_n/ds\le2(𝐃_iV_n)(Y)\le4\chi R_n/\delta`$ by (5.4) with $`\delta''=3\delta/4`$. So $`W_n\le R_n(1+4\chi/\delta)\le2R_n`$ on $`[0,1]`$, and $`𝐃_i[G_t]^\nu\le\sum W_n\partial_ng(Y)\le(1+4\chi/\delta)(𝐃_ig)(Y)`$. ∎

**Lemma 5.3 (change of frame).** Let $`\xi'`$ be a centre for $`i+1`$ extending $`\xi`$. Then $`𝒴_{i+1}\subset𝒴_i`$, since $`R_n^{(i+1)}\le R_n^{(i)}`$. Let $`P`$ be a series in the frame $`(i,\xi)`$ with $`[P]^\nu_i<\infty`$ on $`𝒴_{i+1}`$. Re-expanded in the frame $`(i+1,\xi')`$, $`P`$ satisfies $`[P]^\nu_{i+1}\ll[P]^\nu_i`$ for all $`\nu`$ (order $`\ll`$ of the frame $`i+1`$), so $`𝐃_{i+1}[P]^\nu_{i+1}\le𝐃_{i+1}[P]^\nu_i`$ on $`𝒴_{i+1}`$. Moreover

```math
(5.5)\qquad 𝐃_{i+1}y^S=\prod_n(R_n^{(i+1)}/R_n^{(i)})^{S_n}\cdot(𝐃_iy^S)(y'),\qquad y'_n=y_nR_n^{(i)}/R_n^{(i+1)} .
```

*Proof.* For $`n\in\mathrm{In}_i`$ only the factor $`e^{-2\tau_n}`$ changes, and it does not increase by (3.2). Let $`n\in\mathrm{In}_{i+1}\setminus\mathrm{In}_i`$ and $`x=e^{-2\tau_n^{(i+1)}}y_n^2`$. $`I_n^mu_n^{(\kappa)}=(\xi_n+J_n)^mu_n^{(\kappa)}`$ has unweighted majorant $`(\xi_n+x)^my_n^{|\kappa|}\ll y_n^{2m+|\kappa|}`$ by (5.2). For $`\nu=n`$: if $`\kappa\ne0`$ all weights are 1. If $`\kappa=0`$, $`m=1`$: $`\xi_n+\langle n\rangle x\ll\langle n\rangle y_n^2`$. If $`\kappa=0`$, $`m\ge2`$: the weighted majorant $`\xi_n^m+m\langle n\rangle\xi_n^{m-1}x+\sum_{j\ge2}C(m,j)\xi_n^{m-j}x^j`$ is coefficientwise $`\le(\langle n\rangle\xi_n+x)^m\ll y_n^{2m}`$. (5.5) is immediate. ∎

## 6. Functions of the actions

Let $`f=\sum f_mJ^m`$ be a function of the actions in a frame $`(i',\xi)`$. Put $`\hat f^\nu(X)=\sum_{m\ne0}|f_m|t_\nu(m)X^m`$, where $`t_\nu(m)=\langle\nu\rangle`$ if $`m_\nu=1`$, else 1. Then $`[f]^\nu(y)=|f_0|+\hat f^\nu(X)`$ with $`X_n=e^{-2\tau_n}y_n^2`$, and for $`i'\ge0`$ $`(X_n/\hat X_n^{(i')})^{1/2}=y_n/R_n^{(i')}`$.

**Lemma 6.1.** Let $`\hat X=\hat X^{(i')}`$ and $`\hat f^\nu\le\epsilon`$ on $`\{X\ge0:\sum(X_n/\hat X_n)^{1/2}\le3/4\}`$ for all $`\nu`$.

(a) If $`X\ge0`$ and $`\sum(X_n/\hat X_n)^{1/2}\le1/8`$, then $`\partial_{X_l}\partial_{X_n}\hat f^\nu(X)\le2^9\epsilon/(\hat X_l\hat X_n)`$ for all $`l,n,\nu`$.

(b) If $`X^*\inℝ^\Lambda`$, $`\langle n\rangle|X^*_n|\le w_n\hat X_n`$, $`w_n\le1/64`$, $`\sum w_n^{1/2}\le1/8`$, then

```math
(6.1)\qquad |\partial_{J_l}f(X^*)|\le2^7\epsilon/(\langle l\rangle\hat X_l) ,
```

```math
(6.2)\qquad |\partial_{J_l}\partial_{J_n}f(X^*)|\le2^9\epsilon/(\hat X_l\hat X_n\max(\langle l\rangle,\langle n\rangle))\quad\text{for}\quad l\ne n,\qquad |\partial^2_{J_l}f(X^*)|\le2^9\epsilon/\hat X_l^2 .
```

*Proof.* (a) $`X'=X+\hat X_le_l/16+\hat X_ne_n/16`$ lies in the domain; by Taylor's formula $`\hat f^\nu(X')\ge2^{-9}\hat X_l\hat X_n\partial_l\partial_n\hat f^\nu(X)`$. (b) Let $`x_n=|X^*_n|`$. The left sides are $`\le\sum|f_m|\cdot(\text{derivative of }x^m)`$. *(6.1):* $`X'=x+\hat X_le_l/4`$ lies in the domain. Terms with $`m_l=1`$: $`\epsilon\ge\hat f^l(X')\ge\langle l\rangle(\hat X_l/4)\sum_{m_l=1}|f_m|x^{m-e_l}`$. Terms with $`m_l\ge2`$: with $`r=x_l/X'_l\le4w_l/\langle l\rangle\le1/2`$, $`m_lr^{m_l-1}\le2r`$, so they sum to at most $`2r\cdot\hat f(X')/X'_l\le\epsilon/(\langle l\rangle\hat X_l)`$. *(6.2), $`l\ne n`$:* by symmetry it suffices to gain $`1/\langle l\rangle`$. Take $`X'`$ as in (a) with $`X=x`$; $`m_nx_n^{m_n-1}(\hat X_n/16)\le X'^{m_n}_n`$. Terms with $`m_l=1`$ are $`\le2^8\hat f^l(X')/(\langle l\rangle\hat X_l\hat X_n)`$; for $`m_l\ge2`$ use $`m_lx_l^{m_l-1}\le2(x_l/X'_l)X'^{m_l-1}_l`$ and $`x_l/X'_l\le16w_l/\langle l\rangle\le1/(4\langle l\rangle)`$, giving $`\le2^7\epsilon/(\langle l\rangle\hat X_l\hat X_n)`$. $`l=n`$: (a). ∎

**Lemma 6.2.** Let $`-1\le i'<i`$, $`\xi`$ a centre for $`i`$, $`f`$ a function in the frame $`(i',\xi|_{\mathrm{In}_{i'}})`$ as in Lemma 6.1. Re-expand $`\partial_{I_l}f`$ in the frame $`(i,\xi)`$. Then on $`𝒴_i`$, for every $`\nu\ne l`$ (and also without weight),

```math
𝐃_i[\partial_{I_l}f]_i^\nu\le2^{10}e^{-2.08\ell_i}\epsilon\max_n1/(\hat X_l^{(i')}\hat X_n^{(i')}) .
```

*Proof.* The old variables are $`X^\circ_n+J_n`$, $`J_n`$ the new ones, $`X^\circ_n=\xi_n`$ for $`n\in\mathrm{In}_i\setminus\mathrm{In}_{i'}`$ and $`X^\circ_n=0`$ otherwise. As in the proof of Lemma 5.3, $`[\partial_{I_l}f]_i^\nu(y)`$ is, coefficientwise in $`X`$, at most $`\partial_{X_l}\hat f^\nu(X^\sharp+X)`$, $`X_n=e^{-2\tau_n^{(i)}}y_n^2`$, $`X^\sharp_n=X^\circ_n`$ for $`n\ne\nu`$, $`X^\sharp_\nu=\langle\nu\rangle X^\circ_\nu`$ ($`\partial_{X_l}`$ does not change $`m_\nu`$ since $`l\ne\nu`$). Now $`𝐃_ih(X)=\sum2R_ne^{-2\tau_n}y_n\partial_{X_n}h\le2\max_n\hat X_n^{(i)}\cdot(\sum y_n/R_n)\cdot\max_n\partial_{X_n}h`$, and $`\hat X_n^{(i)}\le e^{-2.08\ell_i}`$. The point $`X^\sharp+X`$ satisfies $`\sum((X^\sharp+X)_n/\hat X_n^{(i')})^{1/2}\le2\sum\zeta_n/R_n^{(i')}+\max_n(\hat X_n^{(i)}/\hat X_n^{(i')})^{1/2}\le1/50+e^{-0.007\lambda_0}\le1/8`$ by (3.3), (3.5). Apply Lemma 6.1(a). ∎

---

Next part: [`INDEPENDENT-PROOF-2.md`](INDEPENDENT-PROOF-2.md) (Sections 7 to 11).
