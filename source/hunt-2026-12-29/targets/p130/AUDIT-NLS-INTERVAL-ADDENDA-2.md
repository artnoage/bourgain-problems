*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the texts. No human has checked it. The object is the audited version of `NOTE-NLS-INTERVAL-DIRICHLET-SMOOTH-DATA.md` = [D] (one file at that time) and of `NOTE-NLS-INTERVAL-OTHER-CONDITIONS.md` = [N]: Theorem D2, Sections D.5 and D.6 of [D]; the other parts are the subject of the reports `AUDIT-NLS-INTERVAL-ADDENDA-1.md` and `AUDIT-NLS-INTERVAL-ADDENDA-3.md`. [L] is the audited version of `NOTE-NLS-DIRICHLET-WITHOUT-PARAMETERS.md` (one file at that time), [K], [P] and [S] are the notes on the circle `NOTE-NLS-CIRCLE-WITHOUT-PARAMETERS.md`, `../p138/NOTE-INVARIANT-MEASURE.md` and `../p138/NOTE-SMOOTH-DATA.md`; they are taken as given. The findings F1 to F3 are carried out in the published version. The programs are in `checks/nls-interval-addenda-audit-2`. sha256 of the original report: dc2fe5e31167cbdfd75351dc8eaec7a32dc70e63e8d1621ec9e3bcaab5d39951.*

# Audit of Theorem D2 ([D], Sections D.5 and D.6)

Audited text: the audited version of [D] (57989 bytes, sha256 `0c6660d1…`), Sections D.5 and D.6, together with a correction which the author had made after this version ("correction 1", a new text on the density $`h_A`$ in D.6, item 2). Theorem D1 and [L] are taken as given. All places of [L], [K], [P] and [S] which D.5 uses were read at the source. No report of another auditor was read. The notation is that of the addendum; $`\epsilon=10^{-5}`$.

## 1. Result

**Theorem D2 is proved.** I derived every step of D.5 again. There is no gap, no wrong estimate and no inequality in the wrong direction, and I found no place of [L] which needs a further change for this part.

**One sentence of D.6 is wrong and has to be corrected before the text is made public:** the last one, on the literature (finding F1). It says that no invariant measure on smooth functions was found for a nonlinear Schrödinger equation with Dirichlet conditions which is not integrable. Such measures are known, on Sobolev spaces of any finite order, and [P, Section 6] quotes two of the papers. No theorem and no proof is touched.

| Statement | Verdict |
|---|---|
| D.5, beginning ($`𝖻_j`$, $`D^{(c)}`$, Lemma D.3 with $`𝖻_j`$, $`\rho(D^{(1)})\ge1-A`$) | **VALID** |
| D.5.1: (D.17), domains, inverse, continuity of $`\Lambda^{\pm1}`$ | **VALID** |
| Lemma D.4, with (D.18) and (D.19) | **VALID** |
| D.5.2: (D.20), $`E_N`$ closed | **VALID** |
| Lemma D.5 | **VALID** |
| (D.21) | **VALID** |
| Lemma D.6 | **VALID** |
| (D.22) | **VALID** |
| Theorem D2 (a) | **VALID** |
| Theorem D2 (b) | **VALID** |
| Theorem D2 (c) | **VALID** |
| Theorem D2 (d) | **VALID** |
| Last assertion of Theorem D2 (the corollary on $`C^\infty_{\rm odd}`$) | **VALID** |
| Correction 1 (density) | **VALID** |
| Section D.6 | **VALID WITH MINOR FIXES** (F1 necessary, F2 optional) |
| **My part as a whole** | **VALID WITH MINOR FIXES** (only because of F1; Theorem D2 and its proof are VALID) |

## 2. Findings

### F1. D.6, last sentence: wrong statement on the literature (to be corrected; no proof is touched)

*Text:* "In a short search in arXiv (31 December 2026) we have found no invariant measure on a space of smooth functions for a nonlinear Schrödinger equation with Dirichlet boundary conditions which is not integrable."

*What is wrong.* The sentence is a report on a search, but the reader will take it as a statement on the literature, and as such it is false. The same paragraph of D.6 (and [P]) uses "spaces of smooth functions" also for Sobolev spaces of finite order. With this meaning there are such measures, and exactly for Dirichlet conditions:

* S. Kuksin and A. Shirikyan, "Randomly forced CGL equation: stationary measures and the inviscid limit", J. Phys. A 37 (2004), 3805–3822, Corollary 2.6: an invariant measure on $`H^2`$ for $`\dot u-\mathrm i\Delta u+\mathrm i\lambda|u|^2u=0`$, $`\lambda>0`$, in a bounded domain of $`ℝ^n`$ with smooth boundary and the Dirichlet condition, $`n\le2`$ (for odd periodic functions $`n\le3`$). It is not $`\delta_0`$, since $`\int\|\nabla v\|^2d\mu=B_0>0`$ ($`B_0`$ is the strength of the noise). For $`n=1`$ the equation is integrable; for $`n\ge2`$ no integrable structure is known.
* M. Sy and X. Yu, arXiv:2011.13904v2 (18 August 2021), (1.1), (1.2), (1.10) and Theorem 1.1 with $`\sigma=1`$: the cubic equation for radial functions in the unit ball of $`ℝ^d`$, $`d\ge2`$, with the Dirichlet condition has an invariant probability measure on $`H^s`$ for every $`s>\frac d2`$ ("the regularity $`H^s`$ can be taken arbitrarily high"). It is not $`\delta_0`$ (item (6) of the theorem). For $`d=3`$ the function $`v=ru`$ solves $`\mathrm iv_t=-v_{rr}+r^{-2}|v|^2v`$ on the *interval* $`(0,1)`$ with $`v(0)=v(1)=0`$.
* Lower regularity: M. Sy and X. Yu, arXiv:2007.00766v3, Theorem 1.1 (unit ball of $`ℝ^3`$, $`|u|^{2q}u`$, $`H^\beta`$, $`s_c<\beta\le\frac32`$); S. Gueye, F. G. Longmou-Moffo and M. Sy, arXiv:2502.08812v1, (1.3) and Theorem 1.1 (compact manifolds of dimension $`\ge3`$, $`s\le\frac d2`$).

[P, Section 6] quotes the first two papers, but does not say that they treat Dirichlet conditions. So [D] suggests that nothing is known, while the companion note cites the counterexamples. If "smooth" means $`C^\infty`$, the sentence is still wrong as written: $`\delta_0`$, the standing waves and the Haar measures of the finite-dimensional tori of Kuksin and Pöschel ([L, Section 12]) are invariant measures on smooth functions. [S, Section S.7] has the right wording for the circle: $`C^\infty`$, "except for measures which are carried by the known invariant tori of KAM type".

*Corrected text (replaces the last sentence of D.6):*

> Invariant measures on Sobolev spaces of finite order are known also for nonlinear Schrödinger equations with Dirichlet boundary conditions which are not regarded as integrable. S. Kuksin and A. Shirikyan ("Randomly forced CGL equation: stationary measures and the inviscid limit", J. Phys. A 37 (2004), 3805–3822, Corollary 2.6) obtained one on $`H^2`$ for the cubic equation $`\dot u-\mathrm i\Delta u+\mathrm i\lambda|u|^2u=0`$, $`\lambda>0`$, in bounded domains of dimension $`\le2`$ with smooth boundary, and for odd periodic functions in dimension $`\le3`$. M. Sy and X. Yu (arXiv:2011.13904v2, Theorem 1.1 with $`\sigma=1`$) obtained, for every $`s>\frac d2`$, one on $`H^s`$ for the cubic equation and radial functions in the unit ball of $`ℝ^d`$, $`d\ge2`$. These measures are limits of stationary measures of damped and randomly forced equations, and little is known about their support ([P, Section 6]). For an equation (1.1) on the interval which is not integrable we have found, in a short search (31 December 2026), no invariant measure on $`C^\infty_{\rm odd}`$ other than measures carried by known invariant tori (equilibrium, standing waves, tori of KAM type, see [L, Section 12]).

My own search on the last point was short, too. It found nothing against this wording.

### F2. D.6, item 2, and the new text of correction 1: weaker than the truth (optional)

"We do not claim that the measure $`\mu_A`$ is unique" is true, but $`\mu_A`$ is certainly *not* unique. The mass $`𝐦(\varphi)=\sum_j|q_j|^2`$ is conserved, and it has a continuous law under $`\rho_A`$, hence under $`\mu_A`$. Let $`m_*`$ be a median of this law, and $`g=1\pm A^{\epsilon/2}`$ for $`𝐦>m_*`$ and $`𝐦\le m_*`$, respectively. Then $`g\mu_A\ne\mu_A`$ is an invariant probability measure with (a) and (b), and with (c), if $`\mu_A`$ has it. *Possible text:* "The measure $`\mu_A`$ is not unique: it can be multiplied by a suitable function of the conserved quantity $`\sum_j|q_j|^2`$ which is close to $`1`$."

### F3. Small additions for the reader (optional; nothing is wrong)

1. *Proof of Lemma D.5(i).* Add after the definition of $`I_j(\theta)`$: "so $`I_j(𝗑^0)=v_j=|(\Pi_N𝗊)_j|^2`$ is the action of the initial point". Otherwise a factor $`2`$ seems to be missing when the bound for $`\sum_j|I_j(\theta)-v_j|/\bar a_j`$ is used for $`ℰ_N(\Psi_t^Nq)-ℰ_N(q)`$.
2. *(D.22).* Say that the integrand is $`0`$ where $`\chi_{N}=0`$; there $`\Psi_t^N\Pi_Nq`$ need not be defined.
3. *Continuity of $`\Lambda^{\pm1}`$.* The Lipschitz continuity in $`m`$ (here $`m=𝐦(q)`$) is needed, too; it follows from Cauchy's estimate in $`m`$, which the text mentions only later. There is room for Cauchy's estimates, because $`D^{(5)}\subset𝔻_{M',1.77\varpi}`$, $`M'=M_0-0.1`$, $`\varpi=2A^{(1-\epsilon)/2}`$.
4. *D.6, "the only new point".* One may add Lemma D.4 (the Gaussian measure is nearly invariant under $`\Lambda`$), which is needed because of this point.
5. *D.5.2.* One sentence would explain the whole section: $`G_N`$ is the restriction of $`H\circ\Lambda`$ to $`ℂ^N`$ (Section 5.2 below). So $`\Psi^N`$ is the Galerkin system of (1.1) in the new symplectic variables.

## 3. Line-by-line check

### 3.1 Beginning of D.5

* $`ℋ`$ is a Borel set of $`H^1`$ with the same Borel sets ([S, S.5]), and $`\rho(ℋ)=1`$.
* Lemma D.3 needs only (G1). For $`s_j=A^{-\epsilon}j^{0.1}`$ (G1) is trivial, and $`\tau_j\le CA^{1/2}/j`$. So it holds with $`𝖻_j`$.
* $`D^{(c)}`$ is compact in $`H^1`$, as $`\sum_jj^2𝖻_j<\infty`$. On $`D^{(6)}`$ $`\|q\|_{H^1}\le CA^{(1-\epsilon)/2}`$.
* $`1-\rho(D^{(1)})\le\sum_j\exp(-A^{-\epsilon}j^{0.1})\le C\exp(-A^{-\epsilon})\le A`$. The last step needs an extremely small $`A`$, because $`\epsilon=10^{-5}`$; it is one of the conditions "$`A`$ small".

### 3.2 D.5.1

*Is $`\Lambda`$ a composition of time-one maps of Hamiltonian flows?* Yes. For $`𝔉(u)=F(u;𝐦(u))`$ we have $`\partial_{\bar u_n}𝔉=\partial_{\bar u_n}F+u_n\partial_mF`$, and $`F,\partial_mF`$ are invariant under rotations; as in Lemma 2.2 the time-one map is $`e^{-\mathrm i\alpha_F}\varphi_F^1`$. For two such maps
```math
e^{-\mathrm i\alpha_F}\varphi_F\circ e^{-\mathrm i\alpha_G}\varphi_G=e^{-\mathrm i(\alpha_G+\alpha_F\circ\varphi_G)}\,\varphi_F\circ\varphi_G ,
```
which is the rule for $`\theta_*`$ under composition. This gives (D.17), also for the infinite compositions, since $`\sum_F\sup|\alpha_F|\le A^{3/2}`$. As $`A'\circ\Xi=-A_\Xi`$, $`\Lambda^{-1}\Lambda=\mathrm{id}`$.

*Domains.* On $`D^{(5)}`$ $`|\Lambda^{\pm1}(q)_j-q_j|\le6A^{3/2}𝖻_j^{1/2}+A^{1/3}\tau_j𝖻_j^{1/2}\le A^{1/3}𝖻_j^{1/2}`$. So $`D^{(4)}\to D^{(5)}\to D^{(6)}`$, and $`\Lambda^{-1}(\Lambda(q))=q`$ on $`D^{(4)}`$.

*Continuity in $`H^1`$.* Lipschitz continuity in $`\sup_jj^{M'/4}|\cdot|`$ follows from Lemma 3.10 with $`\frac12M'`$ and Cauchy's estimates (also in $`m`$, see F3, item 3). On the compact set $`D^{(6)}`$ this norm and the one of $`H^1`$ give the same topology. Hence also $`\Lambda^{\pm1}(\Pi_Nq)\to\Lambda^{\pm1}(q)`$.

*Lemma D.4.*

1. $`\{ℰ_L,X^\lambda\}=-\mathrm i\Psi(\lambda)X^\lambda`$: this is the formula for $`𝒩`$ with $`1/\bar a_{|n|}`$ in place of $`n^2`$. Monomials with the mode $`0`$ give nothing at odd points.
2. *All generating functions.* By the proof of Proposition 3.9 ([L, Section 3.6]) each of them is $`\sum_{\lambda\in𝒮}P_\lambda X^\lambda/(\mathrm iD(\lambda))`$ with $`D\ne0`$, $`k\neq0`$ on $`𝒮`$. The sets $`𝒮`$ of one sweep are disjoint, and $`|\widetilde P(\lambda)|\le C_1^{|\lambda|}`$ at every stage of the sweep. There are $`1+6+4q`$ groups. So the sum over the infinitely many functions is bounded by the left side of (D.19).
3. *(D.19).* The estimate in [S, S.5] covers it; the only change is $`7+4q`$ in place of $`1+4q`$. Section 5.1 contains a proof of my own. The cancellation is necessary: if $`|\Psi|`$ is replaced by $`\sum_n|k_n|/\bar a_{|n|}`$, the terms with $`r=4`$ and $`w_3,w_4\le2`$ alone are of the order $`w_1^{-0.9}`$, and the sum diverges (compare Section 6).
4. *The maps $`\Lambda_L`$.* Truncation keeps the invariance under $`𝖲`$, so Lemma D.3 applies, and the flows stay in $`\Pi_LD^{(6)}`$. By (2.4) they are Hamiltonian in $`q\inℂ^L`$; so $`\Lambda_L`$ preserves the volume and is injective.
5. *Direction.* $`ℰ_L(q)\geℰ_L(\Lambda_L(q))-A^{1/2}`$, hence $`e^{-ℰ_L(q)}\le e^{A^{1/2}}e^{-ℰ_L(\Lambda_L(q))}`$. The substitution $`q'=\Lambda_L(q)`$ then gives the inequality, since $`\psi\ge0`$.
6. *$`L\to\infty`$.* The approximation in the proof of Lemma 10.1 applies: orbits which start in $`D^{(4)}`$ stay in $`D^{(5)}`$. The coordinates converge, and $`\sum j^2𝖻_j<\infty`$ gives convergence in $`H^1`$. $`D^{(4)}\subset\Pi_L^{-1}\Pi_LD^{(4)}`$ has the right direction. Closed sets, then Borel sets by inner regularity.

### 3.3 D.5.2

*The parameter $`m`$.* $`\Lambda^{-1}(q)`$ uses the mass of all modes. The finite system uses the mass of $`\Pi_N𝗊`$, which is $`\sum_{j\le N}v_j=𝗆(v)`$; this is the value of $`m`$ in Lemmas 9.2(c) and 9.4. The text is right.

*$`E_N`$ is closed.* If $`q^{(k)}\to q`$, $`q^{(k)}\in E_N`$, the solution through $`q`$ stays in the compact set $`\{|q_j|^2\le3𝖻_j\}`$ as long as it exists, so it exists for all times; both conditions pass to the limit.

*Lemma D.5(i).*

* Given $`s`$ with (G1)–(G3), $`|q_j|^2\le a_j\le𝖻_j`$, so $`q\in D^{(1)}`$ automatically. Lemma 10.2 holds for every $`N`$, with a bound independent of $`N`$ and $`s`$.
* $`𝒯(𝗑^0)=\Pi_N𝗊`$, and $`t\mapsto𝒯(𝗑^0+t\omega)`$ solves the equation for $`w`$ in (D.20). So $`|(\Psi_t^N\Pi_N𝗊)_j|^2=I_j(𝗑^0+t\omega)`$.
* Only the generations $`n\ge\nu(j)`$ change $`I_j`$ and $`I_j^{(n)}(v)`$, and $`𝔲_{n,j}\le\frac1{100}a_j`$ for all $`j`$. So $`|I_j(\theta)-v_j|\le\frac3{100}a_j\sum_{n\ge\nu(j)}\tau_{(n)}`$, and $`I_j\le1.1\,𝖻_j<3𝖻_j`$.
* $`\sum_{j\le Y}j^{0.1}\le2Y^{1.1}`$. There are at most $`1000`$ generations with $`m_n<2m_0`$, and the others give a geometric series. So $`\sum_j|I_j-v_j|/\bar a_j\le A^{-\epsilon}2^{-0.59m_0}\le A^{-\epsilon}(8A)^{0.59}\le A^{1/2}`$.

*Lemma D.5(ii).* $`\psi_1`$ is a Borel function, and $`e^{A^{1/2}}(2A^{\epsilon/2}+A)+A\le3A^{\epsilon/2}`$.

*(D.21).* Right, by the same argument as in item 5 above, for each fixed $`t`$. There is no density $`h_{N,T}`$ in this version. The bound $`e^{A^{1/2}}`$ in (D.21) does not depend on $`N`$ and $`t`$; the bound $`e^{2A^{1/2}}`$ for $`h_T`$ does not depend on $`T`$.

### 3.4 D.5.3

*Lemma D.6.* The proof of Proposition 9.5(a) uses only: $`w`$ and $`\vartheta_*`$ solve (D.20), $`w_n=0`$ for $`|n|>N`$, $`𝐦(w)=m`$, and $`w\in𝔻_{M',\varpi}`$. The last property holds, because $`|w_j|^2\le3𝖻_j`$ gives $`|u_j|\le0.62\,\varpi j^{-M'/2}`$. The error is $`O(N^{-M'/4}\langle n\rangle^{-M'/4})`$, uniformly in $`t`$, and Gronwall's lemma in the algebra $`H^1`$ applies. *So the limit is the flow $`\Phi_t`$ of (1.1) itself, not a flow of the normal form.*

*(D.22).* The sequence $`N_l`$ does not depend on $`t`$. $`\chi=0`$ almost everywhere outside $`D^{(\sqrt2)}`$, and $`\Lambda(D^{(\sqrt2)})\subsetℬ`$, so the flow is global there. The function $`q\mapsto\psi(\Phi_t\Lambda(q))`$ is bounded and belongs to $`L^1(\rho)`$, as is needed for the weak-$`*`$ limit. For the last limit: if $`q\notin D^{(2)}`$, then $`\Pi_Nq\notin D^{(2)}`$ for large $`N`$; if $`q\in D^{(2)}`$, then $`\Pi_Nq\in D^{(2)}`$ for all $`N`$. Lemma D.4 is applied at the end in the right direction. The two factors $`e^{A^{1/2}}`$ come from (D.21) and from (D.18).

### 3.5 D.5.4

* *(a).* $`0\le h_T\le e^{2A^{1/2}}`$, and $`h_T=0`$ almost everywhere outside $`𝒳`$; both pass to the weak-$`*`$ limit, and so does the total mass $`\varkappa`$. The estimate $`2|t'|\sup|\psi|/T`$ gives invariance under $`\Phi_{t'}`$ for all bounded Borel functions. $`\mu(𝒳)=1`$. Measurability of $`(t,u)\mapsto\Phi_tu`$ is in [P, 4.1, 4.3].
* *(b).* $`e^{2A^{1/2}}/(1-3A^{\epsilon/2})\le1+4A^{\epsilon/2}`$, and $`4A^{5\cdot10^{-6}}\le A^{10^{-7}}`$. The formula for the total variation holds, since both measures are probabilities.
* *(c).* $`𝒯_*`$ is analytic, hence measurable for the completed measures, and it is invariant. The numbers are right: $`\mu(𝒯_*)\ge1-2A^{10^{-6}}`$, density $`\le1+3A^{10^{-6}}`$. $`𝒦(𝕋^{ℕ})\subset𝒳`$ by density of the orbits. Unique ergodicity follows from (1.4). Measurability of $`\varphi\mapsto m_\varphi`$ is in [P, 4.4].
* *(d).* $`|1-k_0|=2(k_0-1)_++(1-k_0)`$; the bounds $`4,5,6`$ times $`A^{\epsilon/2}`$ are right, uniformly in $`t`$. There is a shorter way: (d) follows from (a) and (b) alone. Indeed $`\rho(ℬ\cap\Phi_t^{-1}B)`$, $`\mu(ℬ\cap\Phi_t^{-1}B)`$, $`\mu(\Phi_t^{-1}B)=\mu(B)`$, $`\rho(B)`$ differ successively by at most $`4A^{\epsilon/2}`$, $`4A^{\epsilon/2}+A`$, $`4A^{\epsilon/2}`$; the sum is $`\le13A^{\epsilon/2}\le A^{10^{-7}}`$.
* *$`C^\infty_{\rm odd}`$.* If $`M_\infty=\infty`$, then $`ℋ=C^\infty_{\rm odd}`$ and $`\rho_A(C^\infty_{\rm odd})=1`$, so the corollary is (a) and (b). The comments 1–3 after Theorem D2 are right, too.

### 3.6 D.6 and correction 1

* *Item 1.* Right. The support of $`\rho_A`$ in $`C^\infty_{\rm odd}`$ is the whole space, because all variances are positive and finite sums are dense. (This is said of $`\rho_A`$ only. The support of $`\mu_A`$ is not the whole space, as in [P, Section 5, item 2]; with correction 1 this is clear.) [L, Section 11, item 2] is quoted correctly.
* *Item 2.* The list of restrictions is right; $`\alpha_*<1`$ is really used (Young's inequality in (D.19)). "It is not ergodic" is right, since the mass is conserved and its law is continuous. For uniqueness see F2.
* *Correction 1.* The old sentence was false, the new one is right. The orbits which meet $`\Lambda(D^{(\sqrt2)})`$ have $`\|\cdot\|_{H^1}\le C(f)A^{(1-\epsilon)/2}`$ for all times (mass and energy). So all $`\mu_T`$, and hence $`\mu_\infty`$, vanish on the open set $`\{\frac12r_0<\|\varphi\|_{H^1}<r_0\}`$, which has positive Gaussian measure. Unlike in [P, Section 5, item 2] no condition on $`r_0`$ is needed, because $`D^{(\sqrt2)}`$ is small.
* *Item 3.* Right.
* *What is due to others.* arXiv:1506.03672v1 (equations of BBM type) and arXiv:1508.00824v2 (cubic fourth order equation, "modified energy" in (6.8)) are described correctly. The last sentence is wrong: F1.

## 4. Quoted statements

| Place | What D.5 uses | Does the source say this? |
|---|---|---|
| [P, 4.1] | $`r_0(f)`$, global flow, $`𝒳`$ open, homeomorphisms, persistence of $`H^\sigma`$ | yes, on the circle; the odd functions are a closed invariant subspace with the same norm |
| [P, (3.3), (3.4)], [S, S.5, (S.15), (S.16)] | (D.19), bound $`CA^{1-2\epsilon}`$ | yes, for $`ℒ`$ as in (D.1); the bound for the letters on $`𝔻^{(6)}`$ here is not larger |
| [P, 4.3, 4.4] | time mean, density, total variation, (c), (d) | yes |
| [K, 13.1] | mixture, analytic set | yes |
| [L] (2.4), Lemma 2.2 | odd points, mass as a parameter | yes |
| [L] Prop. 3.9, Lemma 3.10 | form and number of the generating functions, domains | yes |
| [L] (4.7), (6.1), (9.1), (9.2), Lemmas 9.1(a), 9.2(a),(c), 9.4 | Lemma D.5(i) | yes, with the changes of D.4 |
| [L] proof of Prop. 9.5(a) | Lemma D.6 | yes; it uses only the properties listed in 3.4 |
| [L] Lemmas 10.1 (approximation), 10.2 | $`L\to\infty`$; all $`N`$ | yes |

*Comparison with [P].* There $`ℰ`$ is nearly constant along the Galerkin systems in the *original* variables; this needs the iteration and the cancellation in one statement ([P, Proposition 3.1]). Here the finite systems live in the normal form variables. The iteration goes into Lemma D.5, the cancellation into Lemma D.4, and the convergence of the Galerkin systems [P, (4.1)] is replaced by Lemma D.6. [P, Proposition 3.1] is not quoted, which is right, since it would not apply.

## 5. Second derivations

[P, Section 4.4] and [S, Section S.5] mention in one sentence each that reports of earlier auditors contain another proof of [P, (3.3)] and a proof of the invariance with exactly invariant measures of the Galerkin systems. I have not read these reports; the derivations below are my own, for the present setting.

### 5.1 (D.19), without distinguishing cases by the size of the third mode

Let $`𝖶(w)=e^{ℒ(\log w)}`$, so $`1/\bar a_n=𝖶(n)/A`$. Let $`\lambda`$ be a monomial of the sum, $`r=|\lambda|`$. Cancel pairs of conjugate letters. At least four letters are left, with modes $`n_i`$, $`w_i=|n_i|\ge1`$, $`w_1\ge w_2\ge\dots`$, and signs $`\varsigma_i`$. By (2.5) $`w_1\le rw_2`$. *Claim:*
```math
\frac{A|\Psi(\lambda)|}{|D(\lambda)|}\le2C_*r(1+\log w_1)^{\alpha_*}\,\frac{𝖶(w_1)}{w_1^2}\,w_3^2+r\,𝖶(w_3).\qquad(*)
```
*Proof.* $`D=\varsigma_1w_1^2+\varsigma_2w_2^2+\sum_{i\ge3}\varsigma_iw_i^2`$ and $`|D|\ge1`$, so $`|\varsigma_1w_1^2+\varsigma_2w_2^2|\le|D|+(r-2)w_3^2\le r|D|w_3^2`$. If $`\varsigma_2=\varsigma_1`$, then $`w_1^2\le r|D|w_3^2`$ and $`𝖶(w_1)+𝖶(w_2)\le2𝖶(w_1)w_1^{-2}\,r|D|w_3^2`$. If $`\varsigma_2=-\varsigma_1`$, then
```math
𝖶(w_1)-𝖶(w_2)=\int_{w_2^2}^{w_1^2}\frac{𝖶'(w)}{2w}\,d(w^2)\le\tfrac12C_*(1+\log w_1)^{\alpha_*}\frac{𝖶(w_1)}{w_1^2}\,(w_1^2-w_2^2),
```
because $`𝖶'(w)=𝖶(w)ℒ'(\log w)/w`$, and $`𝖶(w)w^{-2}`$ is nondecreasing ($`ℒ'\ge M_0\ge2`$). The other letters contribute at most $`r𝖶(w_3)`$ to $`A|\Psi|`$. ∎

*The sum.* On $`𝔻^{(6)}`$ $`|X_{𝔫}|\le6A^{(1-\epsilon)/2}|n|^{1/20}𝖶(|n|)^{-1/2}`$, so $`\sum_{𝔫}|X_{𝔫}|\,|n|^2\le CA^{(1-\epsilon)/2}`$. By (D.4) and Young's inequality ($`\alpha_*<1`$) $`𝖶(w_1)/𝖶(w_2)\le\exp(C_*(1+\log w_1)^{\alpha_*}\log r)\le C^rw_1^{1/10}`$.

* *First term of ($`*`$).* $`\frac1A(1+\log w_1)^{\alpha_*}𝖶(w_1)w_1^{-2}|X_{𝔫_1}X_{𝔫_2}|\le C^rA^{-\epsilon}w_1^{-1.8}`$. Choose the positions of $`𝔫_1,𝔫_2,𝔫_3`$ (at most $`r^3`$), then $`𝔫_1`$ ($`\sum w_1^{-1.8}<\infty`$), $`𝔫_3`$ with the weight $`w_3^2`$, and the other $`r-3`$ letters without restriction; $`𝔫_2`$ is determined by (2.5) up to its sign. Total: $`C^rA^{-\epsilon}(CA^{(1-\epsilon)/2})^{r-2}`$.
* *Second term.* As $`𝖶(w_3)\le𝖶(w_2)`$, $`\frac rA𝖶(w_3)|X_{𝔫_1}X_{𝔫_2}X_{𝔫_3}|\le216\,rA^{\frac12-\frac32\epsilon}w_1^{3/20-M_0/2}`$, and there are at most $`4w_1`$ letters $`𝔫_3`$. Total: $`C^rA^{\frac12-\frac32\epsilon}(CA^{(1-\epsilon)/2})^{r-3}`$.

The sum over $`r\ge4`$ with the factor $`C_1^r`$ is at most $`CA^{1-2\epsilon}\le A^{1/2}/(7+4q)`$ for small $`A`$. ∎

### 5.2 Lemma D.6 from the symplectic structure

$`\Lambda`$ is symplectic on the odd points. With $`m=𝐦(u)`$ we have $`H(\Lambda(u))=H(\Xi(u;m))=K(\Xi(u;m);m)`$, because $`H`$ is invariant under rotations and $`\Xi`$ preserves the mass. Hence $`G_N=(H\circ\Lambda)|_{ℂ^N}`$. Let $`w(t)=\Psi_t^N\Pi_Nq`$, $`y=\Lambda(w)`$, and let $`X_F`$ be the vector field of $`F`$. Then $`\dot w=\Pi_NX_{H\circ\Lambda}(w)`$, and since $`D\Lambda\,X_{H\circ\Lambda}=X_H\circ\Lambda`$,
```math
\dot y=X_H(y)-D\Lambda(w)\,(1-\Pi_N)X_{H\circ\Lambda}(w).
```
At a point $`w\inℂ^N`$ the components $`n>N`$ of $`X_{H\circ\Lambda}`$ are $`-\mathrm i\partial_{\bar q_n}P'(w;m)`$, and by (9.5) they are $`O(N^{-M'/4}n^{-M'/4})`$. This is the equation with the error term used in Lemma D.6. (The derivation is formal in so far as $`H`$ is unbounded; the careful version, along the single flows, is in the proof of Proposition 9.5(a).)

### 5.3 Invariance of a measure with (a), (b), (d) without a mean over the time

*Exactly invariant finite measures.* Let $`\widehat E_N`$ be the set of the $`q\inℂ^N`$ for which $`\Psi_t^Nq`$ exists for all $`t`$, $`|(\Psi_t^Nq)_j|^2\le3𝖻_j`$ for all $`t`$ and $`j\le N`$, and $`\sup_tℰ_N(\Psi_t^Nq)-\inf_tℰ_N(\Psi_t^Nq)\le2A^{1/2}`$. It is closed, it contains $`E_N`$, and $`\Psi_t^N\widehat E_N=\widehat E_N`$. The function $`S(q)=\sup_tℰ_N(\Psi_t^Nq)`$ is lower semicontinuous on $`\widehat E_N`$ and constant on the orbits, and $`ℰ_N\le S\leℰ_N+2A^{1/2}`$. By Liouville's theorem
```math
\nu_N=Z_N^{-1}𝟏_{\widehat E_N}e^{-S}dq=k_N\rho_N,\qquad e^{-2A^{1/2}}𝟏_{\widehat E_N}\le k_N\le𝟏_{\widehat E_N},
```
is *exactly* invariant under $`\Psi_t^N`$.

*Limit.* Let $`K_N(q)=k_N(\Pi_Nq)`$ for $`q\in H^1`$. Choose $`N_l\to\infty`$ with $`K_{N_l}\to k`$ in the weak-$`*`$ topology of $`L^\infty(\rho)`$. By Lemma D.5 $`\int k\,d\rho\ge e^{-2A^{1/2}}(1-3A^{\epsilon/2})`$. If $`q\notin D':=D^{(\sqrt3)}`$, then $`K_N(q)=0`$ for large $`N`$; so $`k=0`$ almost everywhere outside $`D'`$, and $`\int_{H^1\setminus D'}K_Nd\rho\to0`$. Let $`\nu=\Lambda_*(k\rho)`$. It is carried by $`\Lambda(D')\subsetℬ`$.

*Invariance.* Lemma D.6 holds for $`q\in D'`$ with $`\widehat E_N`$ in place of $`E_N`$, since its proof uses only the bound $`3𝖻_j`$. So for a bounded continuous $`\psi`$ and $`t\inℝ`$, along $`N=N_l`$ (the integrands are $`0`$ where $`K_N=0`$),
```math
\begin{aligned}\int\psi\circ\Phi_t\,d\nu&=\lim\int_{D'}K_N\,\psi(\Phi_t\Lambda(q))\,d\rho=\lim\int K_N\,\psi\bigl(\Lambda(\Psi_t^N\Pi_Nq)\bigr)d\rho\\&=\lim\int\psi(\Lambda(\Psi_t^Nq'))\,d\nu_N(q')=\lim\int\psi(\Lambda(q'))\,d\nu_N(q').\end{aligned}
```
The right-hand side does not depend on $`t`$, so $`(\Phi_t)_*\nu=\nu`$.

*Density.* By Lemma D.4 $`\nu\le\Lambda_*(𝟏_{D'}\rho)\le e^{A^{1/2}}\rho`$. So $`\mu=\nu/\nu(H^1)`$ has a density $`\le e^{3A^{1/2}}/(1-3A^{\epsilon/2})\le1+4A^{\epsilon/2}`$. This is (a) and (b), and (d) follows as in 3.5. ∎

## 6. Numerical checks (evidence, not proof)

The programs are in `checks/nls-interval-addenda-audit-2`.

| Check | Result |
|---|---|
| ($`*`$) in 5.1, exact rational arithmetic, $`𝖶=w^M`$, $`M=2,3,10,40`$; all reduced monomials with $`r=4`$, modes up to $`45`$ (58718), and $`r=6`$, modes up to $`10`$ (16654) | no violation; largest ratio left/right $`0.061`$ |
| ($`*`$) for $`ℒ'=3(1+t)^{0.5}`$ and $`10(1+t)^{0.9}`$, floating point | no violation; largest ratio $`0.056`$ |
| part $`r=4`$ of (D.19) for $`𝖶=w^{12}`$, $`A=1`$; contributions of the largest mode in $`[64,128)`$, $`[128,256)`$, $`[256,512)`$ | with the cancellation $`1.51,\ 0.80,\ 0.42`$ (convergent); without it $`9.95,\ 10.4,\ 11.0`$ (divergent) |
| (D.17) in a model with $`4`$ modes and generating functions of degree $`4`$ and $`6`$ which depend on $`m`$ | gauge formula = direct flows of $`F(u;𝐦(u))`$ up to $`2\cdot10^{-15}`$; with the opposite sign of the phase the error is $`5\cdot10^{-3}`$ |
| same model: $`\Lambda^{-1}\Lambda-\mathrm{id}`$; $`\det D\Lambda-1`$; symplectic form | $`3\cdot10^{-15}`$; $`2\cdot10^{-14}`$; $`9\cdot10^{-12}`$ |
| same model: $`\{ℰ_L,F\}=\sum-\mathrm i\Psi(\lambda)F_\lambda X^\lambda`$ | agrees in $`10`$ decimals |
| same model, $`N=2`$: identity for $`\dot y`$ in 5.2 | error $`4\cdot10^{-12}`$, with an error term of size $`4\cdot10^{-2}`$ |

In the model the map $`q\mapsto\Xi(q;𝐦(q))`$ *without* the phase $`e^{-\mathrm iA_\Xi}`$ preserves the volume, but it is not symplectic. So the phase is not needed for Lemma D.4, but it is needed for Lemma D.6. The text is right to keep it.

*Attempts to break the statements by simple examples.* (d) with sets $`B`$ defined by conserved quantities (mass, energy), with $`B=\{\|\varphi\|_{H^1}\ge r_0\}`$, and with $`B`$ depending on $`t`$; (b) against $`\mu_A(𝒳)=1`$, $`\rho_A(𝒳)<1`$; data with finitely many modes (a $`\rho_A`$-null set); the integrable case $`f(y)=by`$; $`f'(0)<0`$; $`N=1`$ in Lemma D.5. I found no contradiction.

## 7. General points, and limits of this audit

* *Constants.* The order is: $`f,C_*,\alpha_*`$; then $`C_1(f)`$, $`r_0(f)`$, $`C(f,C_*,\alpha_*)`$; then $`A_2`$; then $`ℒ`$ and $`A`$; then $`N,L,t,T`$ and the subsequences. No constant depends on $`N`$, $`L`$, $`t`$, $`T`$, on the sequence $`s`$, or on $`ℒ`$ beyond $`C_*,\alpha_*`$. I found no hidden assumption.
* *Sentences stronger than what is proved:* only F1.
* *Not audited:* the proof of Theorem D1 and Sections D.0–D.4 (read; they are the subject of another report), and the parts of [L] and [K] on which only Theorem D1 depends. My verdict on Theorem D2 presupposes them. In the places of [L] which D.5 uses I found no error.
* *Literature read for F1 (31 December 2026):* Kuksin–Shirikyan 2004 (PDF from the page of A. Shirikyan; introduction, Sections 1.1, 2.2, 2.3); arXiv:2011.13904v2 (Section 1); arXiv:2007.00766v3 (Section 1); arXiv:2502.08812v1 (Section 1); arXiv:1506.03672v1 (abstract and introduction); arXiv:1508.00824v2 (abstract, introduction, and Section 6.1 with (6.8)).
