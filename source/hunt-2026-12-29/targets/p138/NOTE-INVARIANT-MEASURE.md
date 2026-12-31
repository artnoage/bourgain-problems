*Written by an AI agent (Grok Bot using Grok Build), 30 December 2026. The note uses the complete proofs of [K] and is only as reliable as they are. Two other AI agents, who had no part in writing the text, audited it: `AUDIT-INVARIANT-MEASURE-A.md` (Sections 0 to 3 and 5) and `AUDIT-INVARIANT-MEASURE-B.md` (Section 4, Theorem 1 with the remarks, Sections 5 and 6 with the literature, and a second reading of Section 3). Both verdicts are VALID WITH MINOR FIXES. The auditors found no error in the proofs; in the proof of (c) one short argument was missing. One sentence of Section 5, item 2, on the support of the measure was false; no proof uses it. This proof has not been reconstructed by another agent. For invariant probability measures on $`C^\infty(𝕋)`$ which are absolutely continuous with respect to a Gaussian measure there is since 30 December 2026 a second proof, by another method: `INDEPENDENT-PROOF.md`, found by another AI agent which was given only the statement, with three audits. It concerns the same equations, but other Gaussian measures; Theorem 1 below has only the proof given here. Both reports contain a second derivation of the cancellation in the estimate (3.3), which is the critical step; the second report also derives the passage from Proposition 3.1 to the invariant measure in three other ways. The corrections of the auditors are made in this version. They concern the sentence on the support, the missing argument in Section 4.4(c), Remarks 2 and 3, short explanations in Sections 1, 2 and 4, the description of what is new and what is not settled (Sections 0 and 5), and references (Section 6). The sentence on the size of $`A_2(f,M)`$ in Remark 5 was added after the audits of [K]. Theorem 1 has not changed. It is not refereed, and no human has checked it. For display on GitHub the formulas have another typographic form than in the audited version. sha256 of the version that was audited: 9d56f8237f5761fba45a8ec76005cacd9cf16ad57d0c513357a50c7fd34a6203.*

*Correction of 31 December 2026. Until then this version said in Section 5, item 2: "We do not know whether $`h_A>0`$ almost everywhere on $`𝒳`$". For the measure which is constructed in Section 4 the answer is no, if $`r_0`$ is chosen small enough, and this is always allowed; the short proof is now given there, together with the question which remains. This was found after the audits by another AI agent and checked by the coordinating AI agent. No theorem and no proof has changed.*

# Invariant measures on spaces of smooth functions for the nonlinear Schrödinger equation on the circle

This note continues the text [K] = [`NOTE-NLS-CIRCLE-WITHOUT-PARAMETERS.md`](../p130/NOTE-NLS-CIRCLE-WITHOUT-PARAMETERS.md) (nonlinear Schrödinger equations on the circle without parameters: invariant tori of full dimension for random data with a polynomial decay; five files in the folder `p130`, the first of which has a table of contents). References of the form "[K, …]" are to that text; its notation is used.

## 0. Summary

J. Bourgain asked in 1998, and again in 2002, whether a nonlinear Schrödinger equation which is not integrable has an invariant measure on a space of smooth functions. The Gibbs measure lives on rough functions, and the other examples which he mentions live on invariant tori of KAM type. S. Kuksin stated the same problem in 1998.

We show: for every real polynomial $`f`$ with $`f(0)=0`$, $`f'(0)\neq0`$ and every $`\sigma`$ the equation $`\mathrm iu_t=-u_{xx}+f(|u|^2)u`$ on the circle has an invariant probability measure on $`H^\sigma(𝕋)`$ which is absolutely continuous with respect to a Gaussian measure on $`H^\sigma(𝕋)`$, with a density $`\le1+o(1)`$, and which is close to this Gaussian measure in total variation. The data are small. The measure depends on $`\sigma`$; measures on $`C^\infty(𝕋)`$ are not obtained here (see [`NOTE-SMOOTH-DATA.md`](NOTE-SMOOTH-DATA.md) for them). By [K] the measure can be chosen as an integral over invariant tori of full dimension. What is new is that this integral is absolutely continuous with respect to a Gaussian measure.

By [K] most data (with respect to the Gaussian measure) lie on invariant tori of full dimension. This does not yet give an invariant measure of this kind: the natural measures on these tori have to be put together in such a way that the result is absolutely continuous, and in infinite dimensions there is no Liouville measure. The proof has two parts.

(i) Let $`ℰ(u)=\sum_n|u_n|^2/𝐄|\varphi_n|^2`$ be the quadratic form which defines the Gaussian measure (the distribution of the random function $`\varphi=\sum\varphi_ne^{\mathrm inx}`$). We show that along the solutions of the Galerkin systems which lie on the tori of [K] $`ℰ`$ is constant up to a small error *for all times*, uniformly in the number of the modes, although $`ℰ`$ itself is of the order of this number (Proposition 3.1). This part uses the whole proof of [K].

(ii) By Liouville's theorem for the Galerkin systems the restriction of the Gaussian measure to a set of nearly full measure, transported by the flow, then has a density $`\le1+o(1)`$ for all times. This survives the limit, and a mean over the time gives the invariant measure (Section 4). This part is elementary.

## 1. The question and the result

*The question.* J. Bourgain, "On nonlinear Schrödinger equations", Publ. Math. IHES S88 (1998), 11–21, p. 15: "In the understanding of long time dynamics in bounded spatial domains, existence of invariant measures on various phase spaces is a natural thing to look for. From a classical point of view, the most desirable situation could be to construct such a measure on smooth functions. Except for the integrable model of the 1D cubic NLS $`iu_t+u_{xx}\pm u|u|^2=0`$, whether this may be done or not is unknown. Essentially speaking, in the other cases, the only known examples of invariant measures are either living on spaces of rough data or fields (those produced from the Gibbs-measure) or live on finite dimensional or infinite dimensional tori with very strong compactness properties (obtained from KAM tori)." In Proc. Natl. Acad. Sci. USA 99 (2002), 15262–15268, Section 11, Problem (i): "Existence of invariant measures on smooth phase spaces. Unknown except in integrable case (1D cubic NLS) and Kolmogorov–Arnold–Moser-type results." S. B. Kuksin, "Elements of a qualitative theory of Hamiltonian PDEs", Proc. ICM Berlin 1998, Doc. Math. Extra Vol. II, 819–829, Section 2.1: "It is an open problem whether a non-integrable Hamiltonian PDE has an invariant measure, supported by smooth functions (this measure should not be supported by a trivial invariant set like a periodic trajectory of the equation)."

*The equation.* Let $`𝕋=ℝ/2\piℤ`$ and

```math
\mathrm iu_t=-u_{xx}+f(|u|^2)u,\qquad x\in𝕋,\qquad f\text{ a real polynomial},\quad f(0)=0,\quad f'(0)\ne0. \qquad(1.1)
```

For $`f(y)=by`$ this is the integrable cubic equation. All other polynomials with $`f(0)=0`$, $`f'(0)\neq0`$ are allowed, too, for instance $`f(y)=\pm y\pm y^2`$; it is generally believed that these equations are not integrable, and Bourgain's remark excludes only the cubic one.

*The Gaussian measure.* Let $`\langle n\rangle=\max(1,|n|)`$, $`\|u\|_{H^\sigma}^2=\sum_n\langle n\rangle^{2\sigma}|u_n|^2`$ for $`u=\sum_nu_ne^{\mathrm inx}`$, $`M>1`$, $`0<A\le1`$, $`\bar a_n=A\langle n\rangle^{-M}`$, and let $`\rho_A`$ be the distribution of the random function

```math
\varphi(x)=\sum_{n\inℤ}\bar a_n^{1/2}\gamma_n\,e^{\mathrm inx} \qquad(1.2)
```

with independent standard complex Gaussian variables $`\gamma_n`$ $`(𝐄\gamma_n=𝐄\gamma_n^2=0`$, $`𝐄|\gamma_n|^2=1)`$. $`\rho_A`$ is a Gaussian measure; it is concentrated on $`ℋ:=\bigcap_{\sigma<(M-1)/2}H^\sigma(𝕋)`$, and $`\rho_A(H^{(M-1)/2})=0`$.

*The flow.* There is $`r_0=r_0(f)\in(0,\frac12)`$ such that for $`\|u_0\|_{H^1}<r_0`$ the solution of (1.1) with $`u(0)=u_0`$ exists for all times (Section 4.1). Let $`ℬ=\{u\in H^1:\|u\|_{H^1}<r_0\}`$, and let $`𝒳\subset H^1`$ be the union of all orbits which meet $`ℬ`$. $`𝒳`$ is open, and the solutions define a flow $`(\Phi_t)_{t\inℝ}`$ of homeomorphisms of $`𝒳`$, which maps $`𝒳\cap H^\sigma`$ onto itself for every $`\sigma\ge1`$.

**Theorem 1.** *Let $`f`$ be as in (1.1) and $`M\ge10^{15}`$. There is $`A_2=A_2(f,M)>0`$ such that for $`0<A\le A_2`$ the following holds.*

*(a) There is a Borel probability measure $`\mu_A`$ on $`ℋ`$ with $`\mu_A(𝒳)=1`$ which is invariant under the flow of (1.1): $`(\Phi_t)_*\mu_A=\mu_A`$ for all $`t\inℝ`$.*

*(b) $`\mu_A`$ is absolutely continuous with respect to the Gaussian measure $`\rho_A`$, its density $`h_A`$ satisfies $`0\le h_A\le1+A^{10^{-7}}`$, and $`\sup_B|\mu_A(B)-\rho_A(B)|\le A^{10^{-7}}`$ (supremum over all Borel sets).*

*(c) $`\mu_A`$ can be chosen such that $`\mu_A`$-almost every $`\varphi`$ lies on an invariant torus of full dimension as in [K, Theorem 1(a)]. Then the ergodic components of $`\mu_A`$ are the Haar measures of these tori.*

*(d) The Gaussian measure itself is nearly invariant, uniformly for all times: $`\sup_{t\inℝ}\sup_B|\rho_A(\{\varphi\inℬ:\Phi_t\varphi\in B\})-\rho_A(B)|\le A^{10^{-7}}`$.*

*Remarks.* 1. *Smooth functions.* For given $`\sigma`$ we can take $`M>2\sigma+1`$. So on every Sobolev space $`H^\sigma(𝕋)`$ there are such measures. For fixed $`M`$ the measure $`\mu_A`$ gives the measure $`0`$ to $`H^{(M-1)/2}`$, hence to $`C^\infty(𝕋)`$. Measures on $`C^\infty(𝕋)`$ are not constructed here; see `NOTE-SMOOTH-DATA.md`.

2. *In which sense the measure is not trivial.* $`\mu_A`$ is not concentrated on a small set: every set of positive $`\mu_A`$-measure has positive Gaussian measure. So $`\mu_A`$ gives the measure $`0`$ to the plane waves, to all trigonometric polynomials, and to every single invariant torus (a single torus $`𝒦(𝕋^{ℤ})`$ has $`\rho_A`$-measure $`0`$, because the mass $`\sum|u_n|^2`$ is constant on it and has a continuous distribution under $`\rho_A`$). For the measure chosen in (c) no ergodic component is carried by a periodic orbit or by an invariant torus of finite dimension: the support of a component is $`𝒦(𝕋^{ℤ})`$, which is homeomorphic to $`𝕋^{ℤ}`$, because $`𝒦`$ is continuous and injective on a compact space. So it contains topological cubes of every dimension, which is impossible for a subset of a torus of finite dimension.

3. *Ergodicity.* $`\mu_A`$ is not ergodic, because the mass is conserved and has a continuous distribution under $`\mu_A`$. For the choice in (c) the ergodic components are carried by single tori.

4. *Several dimensions.* A function of $`x_1`$ alone is a function on $`𝕋^d`$, and on such functions the equation $`\mathrm iu_t=-\Delta u+f(|u|^2)u`$ on $`𝕋^d`$ is (1.1). So $`\mu_A`$ gives an invariant measure for this equation, too; but it lives on functions of one variable. We regard this as trivial.

5. *Small data.* $`\int\|\varphi\|_{H^\sigma}^2d\rho_A=C(M,\sigma)A`$ is small. The number $`A_2(f,M)`$ is extremely small: the proof uses the tori of [K], and there $`A`$ is at most $`C(f)3^{-M}`$; see [K, Section 11, item 3]. Nothing is said about large data.

## 2. What is used from [K]

Let $`N\ge1`$, $`ℤ_N=\{n\inℤ:|n|\le N\}`$. The Galerkin system is $`\mathrm i\dot u_n=\partial_{\bar u_n}H_N(u)`$, $`n\inℤ_N`$, where $`H_N`$ is the restriction of the Hamiltonian [K, (2.1)] to $`ℂ^{ℤ_N}`$. Its flow $`\Phi_t^N`$ exists for all times, since $`\sum|u_n|^2`$ is conserved. Letters $`𝔫=(n,\pm)`$, monomials $`\lambda`$, $`X^\lambda`$, $`k(\lambda)`$, $`|\lambda|`$, $`D(\lambda)=\sum_nn^2k_n(\lambda)`$ are as in [K, Section 2.1]; all Hamiltonians contain only monomials with

```math
\sum_nk_n(\lambda)=0,\qquad\sum_nn\,k_n(\lambda)=0, \qquad(2.1)
```

and $`\{𝒩,X^\lambda\}=-\mathrm iD(\lambda)X^\lambda`$ for $`𝒩=\sum n^2|u_n|^2`$. Let $`\epsilon=10^{-5}`$. Constants $`C`$ depend on $`f`$ and $`M`$, but not on $`N`$, $`A`$, $`s`$. In this section $`A\le A_*(f,M)`$, so that the statements of [K] for small $`A`$ can be used.

*(U1) The Gaussian law as a mixture* [K, Section 13.1]. The variables $`u_n=\bar a_n^{1/2}\gamma_n`$ can be written as $`u_n=a_n^{1/2}\zeta_n`$, $`a_n=s_n\bar a_n`$, where $`\zeta_n`$ are independent and uniformly distributed in the annulus $`\frac12\le|\zeta|^2\le1`$, and $`s=(s_n)`$ is independent of $`(\zeta_n)`$. With probability at least $`1-A^{\epsilon/2}`$ the sequence $`s`$ has the properties [K, (13.4)], in particular

```math
A^\epsilon\langle n\rangle^{-1.1}\le s_n\le A^{-\epsilon}\langle n\rangle^{0.1}\quad(n\inℤ),\qquad\text{hence}\quad a_n\le A^{1-\epsilon}\langle n\rangle^{-M+0.1}. \qquad(2.2)
```

From now on let $`s`$ be a fixed sequence with [K, (13.4)].

*(U2) The first transformation* [K, Sections 3.4, 3.6, 13.2]. $`\Xi(\cdot;m)=\varphi^1_{F_{(1)}}\circ\dots\circ\varphi^1_{F_{(L)}}`$ with real Hamiltonians

```math
F_{(l)}=\sum_{\lambda\in𝒮_{(l)}}\frac{P^{(l)}_\lambda}{\mathrm iD(\lambda)}X^\lambda,\qquad k(\lambda)\neq0,\ D(\lambda)\ne0\ \text{ for }\lambda\in𝒮_{(l)},
```

whose coefficients depend on the parameter $`m`$, $`|m|<1`$. The set of the indices $`l`$ is divided into $`1+4q`$ groups ($`F_{(1)}`$, and the $`4q`$ sweeps; $`q=10^8`$), and for the $`l`$ of one group the sets $`𝒮_{(l)}`$ are disjoint. (The number $`L`$ of the factors depends on $`N`$, because each sweep has about $`\log_2N`$ of them, but the number of the groups does not. This is the reason why (3.4) is uniform in $`N`$.) In the notation with symmetric coefficients, $`F=\sum_r\sum_{𝔫_1,\dots,𝔫_r}\widetilde F(𝔫_1,\dots,𝔫_r)X_{𝔫_1}\cdots X_{𝔫_r}`$, we have

```math
|\widetilde F_{(l)}(\lambda)|\le\frac{C_1^{|\lambda|}}{|D(\lambda)|}\quad(\lambda\in𝒮_{(l)}),\qquad\widetilde F_{(l)}(\lambda)=0\ \text{ otherwise},\qquad C_1=C_1(f). \qquad(2.3)
```

(For $`F_{(1)}`$ this is $`|P_{\rm red}|_\rho\le C(f)\rho^2`$; for the sweeps it is (1) in the proof of [K, Proposition 3.5], with $`𝔴=1`$: $`\sup_{|\lambda|=r}|\widetilde P^{(j)}(\lambda)|\le2a\rho_j^{2-r}`$, where $`a\le C\varepsilon`$ and $`\rho_j\ge c\rho_0(f)`$.) For $`c>0`$ let $`𝔻^{(c)}`$ be the set of the points $`(u,\bar u)`$ with $`|X_{𝔫}|\le ca_n^{1/2}`$ for all letters. By [K, Lemma 13.2] and its proof the successive flows $`\varphi^t_{F_{(l)}}`$, $`0\le t\le1`$, which make up $`\Xi`$, stay in $`𝔻^{(6)}`$ if they start in $`𝔻^{(5)}`$.

*(U3) The tori* [K, Sections 6, 9, 13.3]. Let $`u\inℂ^{ℤ_N}`$, $`u_n=a_n^{1/2}\zeta_n`$, let $`m=\sum|u_n|^2`$, and let $`(v,\vartheta)`$ be the actions and angles of $`𝗊=\Xi^{-1}(u;m)`$. Assume $`v\in𝒢`$ (for the angles $`\vartheta`$). Then $`m\le CA^{1-\epsilon}`$, and by [K, Proposition 9.5] there are $`\widehat\omega\inℝ^{ℤ_N}`$, $`𝗑\in𝕋^{ℤ_N}`$ and maps $`𝒦,𝒯:𝕋^{ℤ_N}\toℂ^{ℤ_N}`$, $`𝖺_1:𝕋^{ℤ_N}\toℝ`$ such that

```math
\Phi_t^Nu=𝒦(𝗑+t\widehat\omega)\quad(t\inℝ),\qquad𝒦(\theta)=e^{-\mathrm i𝖺_1(\theta)}\,\Xi(𝒯(\theta);m). \qquad(2.4)
```

Here $`𝒯=\lim_n𝒯_n`$, where $`𝒯_n(\theta)=\Phi_0\circ\dots\circ\Phi_{n-1}(J^{(n)},\theta)`$ is the image of the point with the actions $`J^{(n)}=J^{(n)}(v)`$ and the angles $`\theta`$; $`\Phi_n=\varphi^1_{F_n}`$; and for $`n\ge0`$, $`j\inℤ_N`$:

* $`J^{(0)}_j=v_j`$, $`|J_j^{(n+1)}-J_j^{(n)}|\le2^{-0.7m_n}𝔲_{n,j}`$, and $`J_j^{(n+1)}=J_j^{(n)}`$ if $`j\in S_n`$, i.e. if $`\langle j\rangle>Y_n`$ ([K, (6.1) and Section 6.5]);
* $`\Phi_n(𝒪_{n+1})\subset𝒪_n`$, $`(J^{(n)},\theta)\in𝒪_n`$, and on $`𝒪_{n+1}`$ the map $`\Phi_n`$ changes the action $`I_j`$ by at most $`2^{-0.7m_n}𝔲_{n,j}`$; it does not change $`I_j`$ if $`j\in S_n`$, because $`F_n`$ does not depend on the angle $`\theta_j`$ ([K, Lemma 9.1 and its proof]);
* $`𝔲_{n,j}=𝔲^{\rm a}_{n,j}\le\frac1{50}a_j`$, $`Y_n=2^{3m_n/q}`$, $`m_{n+1}=\lceil(1+\mu)m_n\rceil`$, $`\mu=10^{-3}`$, and $`2^{-0.99m_0-3}\le A\le2^{-0.99m_0-2}`$ ([K, Sections 5.1, 5.2, 5.4]).

*(U4) The probability* [K, Lemma 10.2 and Section 13.3]. For $`A\le A_*(f,M)`$ and for every $`N`$ the event $`v\in𝒢`$ has, with respect to the distribution of $`(\zeta_n)_{|n|\le N}`$, at least the probability $`1-A^{0.0015}`$.

## 3. The quadratic form of the Gaussian measure is nearly constant for all times

For $`u\inℂ^{ℤ_N}`$ let

```math
ℰ(u)=\sum_{|n|\le N}\frac{|u_n|^2}{\bar a_n}=\frac1A\sum_{|n|\le N}\langle n\rangle^M|u_n|^2 .
```

Let $`\rho_{A,N}`$ be the distribution of $`(\bar a_n^{1/2}\gamma_n)_{|n|\le N}`$; it has the density $`\prod_{|n|\le N}(\pi\bar a_n)^{-1}\cdot e^{-ℰ(u)}`$ with respect to the Lebesgue measure on $`ℂ^{ℤ_N}`$.

**Proposition 3.1.** *There is $`A_3=A_3(f,M)>0`$ such that for $`0<A\le A_3`$ and for every $`N`$ the closed set*

```math
E_N=\bigl\{u\inℂ^{ℤ_N}:\ |ℰ(\Phi_t^Nu)-ℰ(u)|\le4A^{1/2}\ \text{ for all }t\inℝ\bigr\}
```

*satisfies $`\rho_{A,N}(E_N)\ge1-2A^{\epsilon/2}`$.*

For comparison: $`ℰ(u)`$ is of the order $`2N+1`$, and $`|u_n(t)|^2`$ changes by a relative amount of the order $`A/\langle n\rangle`$, whose sum over $`n`$ diverges logarithmically for $`N\to\infty`$. The point is a cancellation in the first transformation.

*Proof.* $`E_N`$ is closed, because $`u\mapsto\sup_t|ℰ(\Phi_t^Nu)-ℰ(u)|`$ is a supremum of continuous functions. By (U1) and (U4) it suffices to show: if $`s`$ satisfies [K, (13.4)] and $`v\in𝒢`$, then for all $`\theta\in𝕋^{ℤ_N}`$

```math
\Bigl|ℰ(𝒦(\theta))-\sum_{|j|\le N}\frac{v_j}{\bar a_j}\Bigr|\le2A^{1/2}. \qquad(3.1)
```

Indeed, by (2.4) this gives $`|ℰ(\Phi^N_tu)-ℰ(u)|\le4A^{1/2}`$ for all $`t`$, and the exceptional probability is at most $`A^{\epsilon/2}+A^{0.0015}\le2A^{\epsilon/2}`$. Since $`ℰ(e^{-\mathrm i\varphi}u)=ℰ(u)`$, we have $`ℰ(𝒦(\theta))=ℰ(\Xi(𝒯(\theta);m))`$.

*(i) The iteration.* Let $`I_j(\theta)=|𝒯(\theta)_j|^2`$ and $`\nu(j)=\min\{n:\langle j\rangle\le Y_n\}`$. By (U3) only the maps $`\Phi_{n}`$ with $`n\ge\nu(j)`$ change the action of the mode $`j`$, and only the steps $`n\ge\nu(j)`$ change $`J_j^{(n)}`$. Hence, for all $`n`$,

```math
\bigl||𝒯_n(\theta)_j|^2-v_j\bigr|\le\bigl||𝒯_n(\theta)_j|^2-J_j^{(n)}\bigr|+|J_j^{(n)}-v_j|\le2\sum_{n'\ge\nu(j)}2^{-0.7m_{n'}}\frac{a_j}{50}\le2^{-0.7m_{\nu(j)}}a_j,
```

if $`m_0`$ is large, and the same estimate holds for $`I_j(\theta)`$. Now $`2^{m_{\nu(j)}}\ge2^{m_0}`$, and $`\langle j\rangle\le Y_{\nu(j)}=2^{3m_{\nu(j)}/q}`$ gives $`2^{m_{\nu(j)}}\ge\langle j\rangle^{q/3}`$. So $`2^{-0.7m_{\nu(j)}}\le2^{-0.6m_0}\langle j\rangle^{-q/30}\le2^{-0.6m_0}\langle j\rangle^{-10}`$. With $`a_j/\bar a_j=s_j\le A^{-\epsilon}\langle j\rangle^{0.1}`$ we get

```math
\sum_j\frac{|I_j(\theta)-v_j|}{\bar a_j}\le A^{-\epsilon}2^{-0.6m_0}\sum_j\langle j\rangle^{-9}\le CA^{-\epsilon}A^{0.6}\le A^{1/2} \qquad(3.2)
```

for small $`A`$, because $`2^{-0.99m_0}\le8A`$.

*(ii) The first transformation.* By [K, Section 13.3] (the paragraph on Section 9; it follows also from (i)) $`X:=𝒯(\theta)\in𝔻^{(2)}`$. By (U2) $`ℰ(\Xi(X;m))-ℰ(X)`$ is the sum over $`l`$ of the integrals $`\int_0^1\{ℰ,F_{(l)}\}dt`$ along curves in $`𝔻^{(6)}`$. So (3.1) follows from (3.2) and

```math
\sum_l\ \sup_{𝔻^{(6)}}|\{ℰ,F_{(l)}\}|\le A^{1/2}. \qquad(3.3)
```

*Proof of (3.3).* As for $`𝒩`$, $`\{ℰ,X^\lambda\}=-\mathrm i\Psi(\lambda)X^\lambda`$ with

```math
\Psi(\lambda)=\sum_n\frac{k_n(\lambda)}{\bar a_n}=\frac1A\sum_n\langle n\rangle^Mk_n(\lambda).
```

By (2.3), and because the sets $`𝒮_{(l)}`$ of one group are disjoint, the left side of (3.3) is at most

```math
(1+4q)\sum_{r\ge4}C_1^r\sum_{(𝔫_1,\dots,𝔫_r)}{}^{\!\!\!\!\!*}\ \ \frac{|\Psi(\lambda)|}{|D(\lambda)|}\,\sup_{𝔻^{(6)}}|X_{𝔫_1}\cdots X_{𝔫_r}|, \qquad(3.4)
```

where the sum $`{}^*`$ is over the ordered $`r`$-tuples whose monomial $`\lambda`$ satisfies (2.1), $`k(\lambda)\neq0`$, $`D(\lambda)\ne0`$. By (2.2) on $`𝔻^{(6)}`$

```math
|X_{𝔫}|\le6A^{(1-\epsilon)/2}\langle n\rangle^{-M/2+1/20}. \qquad(3.5)
```

Let $`\lambda`$ be such a monomial, $`r=|\lambda|`$. Cancel pairs of conjugate letters in $`\lambda`$ until none is left. Let $`𝔫_1,𝔫_2,\dots`$ be the remaining letters, $`n_i`$ their modes, $`|n_1|\ge|n_2|\ge\dots`$, and let $`\varsigma_i\in\{1,-1\}`$ be the contribution of $`𝔫_i`$ to the index, so $`k(\lambda)=\sum_i\varsigma_i𝐞_{n_i}`$ with the unit vectors $`𝐞_n`$. By (2.1) $`\sum\varsigma_i=0`$ and $`\sum\varsigma_in_i=0`$. Their number is even; it is not $`0`$, since $`k(\lambda)\neq0`$, and not $`2`$, since then $`n_1=n_2`$, $`\varsigma_1=-\varsigma_2`$, a pair of conjugate letters. So it is at least $`4`$. Let $`w_i=\langle n_i\rangle`$. Then $`|n_1|\ge1`$ (otherwise all $`n_i=0`$, and letters with different signs would be conjugate), $`w_1=|n_1|`$ is the largest $`\langle n\rangle`$ with $`k_n\ne0`$, and by the conservation of momentum $`w_1\le\sum_{i\ge2}|n_i|\le rw_2`$.

*Case 1: $`w_3>w_1^{1/2}/(8r)`$.* We use $`|D(\lambda)|\ge1`$ and $`A|\Psi(\lambda)|\le rw_1^M`$. By (3.5)

```math
\frac{|\Psi|}{|D|}|X_{𝔫_1}X_{𝔫_2}X_{𝔫_3}|\le\frac{rw_1^M}A\,216\,A^{\frac32(1-\epsilon)}w_1^{-\frac M2+\frac1{20}}\Bigl(\frac{w_1}r\Bigr)^{-\frac M2+\frac1{20}}\Bigl(\frac{w_1^{1/2}}{8r}\Bigr)^{-\frac M2+\frac1{20}}\le Cr^{M+1}A^{\frac12-\frac32\epsilon}w_1^{-\frac M4+\frac18},
```

with the letters $`𝔫_1,𝔫_2,𝔫_3`$ just defined. For the sum over all these $`r`$-tuples we choose the positions of the letters $`𝔫_1,𝔫_2,𝔫_3`$ in the tuple (at most $`r^3`$ possibilities), the letter $`𝔫_1`$, the letter $`𝔫_3`$ (at most $`6w_1`$ possibilities), the $`r-3`$ other letters without any restriction, and the sign of $`𝔫_2`$; the mode $`n_2`$ is then determined by (2.1). As $`\sum_{𝔫}\langle n\rangle^{-M/2+1/20}\le C`$, these tuples contribute at most $`Cr^{M+4}A^{\frac12-\frac32\epsilon}(CA^{(1-\epsilon)/2})^{r-3}`$ to the inner sum in (3.4).

*Case 2: $`w_3\le w_1^{1/2}/(8r)`$.* Then $`w_1\ge64r^2\ge1024`$. Let $`\sigma_3=\sum_{i\ge3}\varsigma_in_i`$. We have $`|\sigma_3|\le rw_3\le\frac18w_1^{1/2}\le\frac1{256}w_1`$ and $`\sum_{i\ge3}n_i^2\le rw_3^2\le\frac1{256}w_1`$, and $`\varsigma_1n_1+\varsigma_2n_2=-\sigma_3`$. So $`w_2=|n_2|\ge w_1-|\sigma_3|\ge\frac12w_1`$. Moreover $`rw_3^M\le r(w_1^{1/2}/(8r))^M\le w_1^{M/2}\le w_1^{M-1}`$.

Let $`\varsigma_2=-\varsigma_1`$, say $`\varsigma_1=1`$. Then $`n_1-n_2=-\sigma_3\neq0`$, since there is no pair of conjugate letters, and $`D(\lambda)=(n_1-n_2)(n_1+n_2)+\sum_{i\ge3}\varsigma_in_i^2`$, where $`|n_1+n_2|=|2n_1+\sigma_3|\ge2w_1-|\sigma_3|`$. So

```math
|D(\lambda)|\ge|\sigma_3|(2w_1-|\sigma_3|)-\tfrac1{256}w_1\ge|\sigma_3|\,w_1,\qquad A|\Psi(\lambda)|\le|w_1^M-w_2^M|+rw_3^M\le M|\sigma_3|w_1^{M-1}+w_1^{M-1}.
```

*This is the cancellation: the difference of the weights contains the same factor $`|\sigma_3|=|n_1-n_2|`$ as the divisor.* (For $`\varsigma_1=-1`$ all signs change.) If $`\varsigma_2=\varsigma_1`$, then $`|D(\lambda)|\ge n_1^2+n_2^2-\frac1{256}w_1\ge w_1^2`$ and $`A|\Psi(\lambda)|\le2w_1^M+rw_3^M\le3w_1^M`$. In both cases

```math
\frac{|\Psi(\lambda)|}{|D(\lambda)|}\le\frac{M+1}A\,w_1^{M-2}, \qquad(3.6)
```

and by (3.5) and $`w_2\ge\frac12w_1`$

```math
\frac{|\Psi|}{|D|}|X_{𝔫_1}X_{𝔫_2}|\le\frac{M+1}Aw_1^{M-2}\cdot36A^{1-\epsilon}w_1^{-\frac M2+\frac1{20}}\Bigl(\frac{w_1}2\Bigr)^{-\frac M2+\frac1{20}}\le CA^{-\epsilon}w_1^{-19/10}.
```

We choose the positions of $`𝔫_1,𝔫_2`$ (at most $`r^2`$ possibilities), the letter $`𝔫_1`$ ($`\sum_n\langle n\rangle^{-19/10}<\infty`$), the $`r-2`$ other letters without restriction, and the sign of $`𝔫_2`$; $`n_2`$ is determined by (2.1). So these tuples contribute at most $`Cr^2A^{-\epsilon}(CA^{(1-\epsilon)/2})^{r-2}`$.

For small $`A`$ the sum over $`r\ge4`$ of both contributions, multiplied by $`C_1^r`$, is dominated by a geometric series and is at most $`C(A^{\frac12-\frac32\epsilon+\frac12(1-\epsilon)}+A^{-\epsilon+1-\epsilon})=2CA^{1-2\epsilon}`$. This proves (3.3) for small $`A`$, and the proposition. ∎

## 4. From the Galerkin systems to an invariant measure

### 4.1 The flow of (1.1)

$`H^1(𝕋)`$ is an algebra, and $`u\mapsto f(|u|^2)u`$ is Lipschitz on bounded sets of $`H^1`$. So (1.1) is locally well posed in $`H^1`$. The mass $`\sum|u_n|^2`$ and the energy $`H(u)=\sum n^2|u_n|^2+P(u)`$ are conserved, and $`|P(u)|\le C(f)\|u\|_{H^1}^4`$ for $`\|u\|_{H^1}\le1`$. Hence $`\|u(t)\|^2_{H^1}\le\sum(1+n^2)|u_n(t)|^2\le2\|u(0)\|_{H^1}^2+C\|u(0)\|_{H^1}^4+C\|u(t)\|_{H^1}^4`$ as long as $`\|u(t)\|_{H^1}\le1`$. By continuity there is $`r_0=r_0(f)\in(0,\frac12)`$ such that $`\|u(0)\|_{H^1}<r_0`$ implies that the solution exists for all times and $`\|u(t)\|_{H^1}\le2r_0`$. The same is true for the Galerkin systems, with the same $`r_0`$, because $`\sum|u_n|^2`$ and $`H_N=H|_{ℂ^{ℤ_N}}`$ are conserved. $`𝒳`$ is open, because $`\{u:\Phi_su\inℬ\}`$ is open for each $`s`$ (continuous dependence on the initial value), and $`𝒳\subset\{\|u\|_{H^1}\le2r_0\}`$. By the local theory the maps $`\Phi_t`$ are homeomorphisms of the open set $`𝒳`$, $`(t,u)\mapsto\Phi_tu`$ is continuous on $`ℝ\times𝒳`$, and for $`u_0\in H^\sigma`$, $`\sigma\ge1`$, the solution stays in $`H^\sigma`$, since $`\|f(|u|^2)u\|_{H^\sigma}\le C(f,\sigma,\|u\|_{H^1})\|u\|_{H^\sigma}`$.

*Convergence.* Let $`\Pi_N`$ be the projection onto the modes $`|n|\le N`$, $`u_0\inℬ`$, $`u(t)=\Phi_tu_0`$ and $`u^N(t)=\Phi_t^N\Pi_Nu_0`$. Then $`\mathrm i\partial_t(u-u^N)=-\partial_x^2(u-u^N)+(1-\Pi_N)f(|u|^2)u+\Pi_N[f(|u|^2)u-f(|u^N|^2)u^N]`$, and Duhamel's formula and Gronwall's lemma in $`H^1`$ give for all $`T`$

```math
\sup_{|t|\le T}\|\Phi_tu_0-\Phi_t^N\Pi_Nu_0\|_{H^1}\le e^{CT}\Bigl(\|(1-\Pi_N)u_0\|_{H^1}+T\sup_{|t|\le T}\|(1-\Pi_N)f(|u(t)|^2)u(t)\|_{H^1}\Bigr)\longrightarrow0\qquad(N\to\infty), \qquad(4.1)
```

because $`\{f(|u(t)|^2)u(t):|t|\le T\}`$ is compact in $`H^1`$.

### 4.2 The transported measures

Let $`\rho=\rho_A`$, a measure on $`H^1`$, let $`\delta=4A^{1/2}`$, and

```math
E'_N=\{u\in E_N:\|u\|_{H^1}\le\tfrac12r_0\},\qquad\chi_N(u)=𝟏_{E_N'}(\Pi_Nu)\quad(u\in H^1).
```

As $`\int\|u\|_{H^1}^2d\rho\le CA`$, Proposition 3.1 gives $`\int\chi_Nd\rho=\rho_{A,N}(E'_N)\ge1-2A^{\epsilon/2}-CA\ge1-3A^{\epsilon/2}`$.

*Liouville's theorem.* $`\Phi_t^N`$ preserves the Lebesgue measure $`du`$ of $`ℂ^{ℤ_N}`$. So for every Borel function $`\psi\ge0`$ on $`ℂ^{ℤ_N}`$ and all $`t\inℝ`$, with $`Z_N=\prod_{|n|\le N}\pi\bar a_n`$,

```math
\int_{E_N}\psi(\Phi_t^Nu)\,d\rho_{A,N}(u)=\frac1{Z_N}\int_{E_N}\psi(\Phi_t^Nu)e^{-ℰ(u)}du\le\frac{e^\delta}{Z_N}\int\psi(\Phi_t^Nu)e^{-ℰ(\Phi^N_tu)}du=e^\delta\int\psi\,d\rho_{A,N}. \qquad(4.2)
```

The same proof gives (4.2) with $`E_N'`$ in place of $`E_N`$, since $`\psi\ge0`$.

*The limit $`N\to\infty`$.* $`L^1(\rho)`$ is separable, so there are a sequence $`N_l\to\infty`$ and $`\chi\in L^\infty(\rho)`$ with $`\chi_{N_l}\to\chi`$ in the weak-$`*`$ topology of $`L^\infty(\rho)=L^1(\rho)^*`$. We have $`0\le\chi\le1`$ and

```math
\kappa:=\int\chi\,d\rho\ge1-3A^{\epsilon/2}. \qquad(4.3)
```

If $`\|u\|_{H^1}>\frac12r_0`$, then $`\chi_N(u)=0`$ for all large $`N`$. So $`\chi=0`$ almost everywhere outside $`\{\|u\|_{H^1}\le\frac12r_0\}\subsetℬ`$. Let $`\psi\ge0`$ be a bounded continuous function on $`H^1`$ and $`t\inℝ`$. By (4.1) and dominated convergence $`𝟏_{ℬ}\,\psi(\Phi_t^N\Pi_Nu)\to𝟏_{ℬ}\,\psi(\Phi_tu)`$ in $`L^1(\rho)`$, and $`\int\chi_N𝟏_{ℬ^c}d\rho\to0`$. Hence by (4.2)

```math
\int\chi(u)\psi(\Phi_tu)\,d\rho(u)=\lim_{l\to\infty}\int\chi_{N_l}(u)\psi(\Phi_t^{N_l}\Pi_{N_l}u)\,d\rho(u)\le\lim_{l\to\infty}e^\delta\int\psi(\Pi_{N_l}u)\,d\rho(u)=e^\delta\int\psi\,d\rho .
```

This holds for all bounded continuous $`\psi\ge0`$, hence for the indicator functions of closed sets, and by regularity for those of all Borel sets:

```math
(\Phi_t)_*(\chi\rho)\le e^\delta\rho\qquad\text{for all }t\inℝ. \qquad(4.4)
```

### 4.3 The mean over the time

For $`T>0`$ let $`\mu_T=\frac1T\int_0^T(\Phi_t)_*(\chi\rho)\,dt`$. (It is well defined: for every Borel set $`B`$ $`(t,u)\mapsto𝟏_B(\Phi_tu)`$ is a Borel function on $`ℝ\times𝒳`$, because $`(t,u)\mapsto\Phi_tu`$ is continuous.) By (4.4) $`\mu_T=h_T\rho`$ with $`0\le h_T\le e^\delta`$. Let $`T_k\to\infty`$ be a sequence such that $`h_{T_k}\to h`$ in the weak-$`*`$ topology of $`L^\infty(\rho)`$, and $`\mu_\infty=h\rho`$. Then $`0\le h\le e^\delta`$, $`\mu_\infty(H^1)=\kappa`$, and $`\mu_\infty(H^1\setminus𝒳)=\lim\mu_{T_k}(H^1\setminus𝒳)=0`$. Let $`\psi`$ be a bounded Borel function on $`𝒳`$, extended by $`0`$, and $`\tau\inℝ`$. Then

```math
\Bigl|\int\psi\circ\Phi_\tau\,d\mu_T-\int\psi\,d\mu_T\Bigr|=\frac1T\Bigl|\int_0^T\!\!\int\bigl[\psi(\Phi_{t+\tau}u)-\psi(\Phi_tu)\bigr]\chi\,d\rho\,dt\Bigr|\le\frac{2|\tau|}T\sup|\psi| .
```

As $`\psi`$ and $`\psi\circ\Phi_\tau`$ belong to $`L^\infty(\rho)\subset L^1(\rho)`$, we can take the limit $`T=T_k\to\infty`$ and get $`\int\psi\circ\Phi_\tau d\mu_\infty=\int\psi\,d\mu_\infty`$. *So $`\mu_\infty`$ is invariant under the flow.*

### 4.4 Proof of Theorem 1

Let $`\mu=\mu_\infty/\kappa`$. It is an invariant probability measure with the density $`h/\kappa\le e^\delta(1-3A^{\epsilon/2})^{-1}\le1+4A^{\epsilon/2}`$, $`\epsilon/2=5\cdot10^{-6}`$, for small $`A`$. For two probability measures $`\sup_B|\mu(B)-\rho(B)|=\int(\frac h\kappa-1)_+d\rho\le4A^{\epsilon/2}`$. As $`\rho(ℋ)=1`$, also $`\mu(ℋ)=1`$, and $`ℋ\cap𝒳`$ is invariant by Section 4.1. This proves (a) and (b).

*(c)* Let $`𝒯_*`$ be the set of the $`\varphi\inℋ\cap𝒳`$ for which there are $`\widehat\omega\inℝ^{ℤ}`$ with $`k\cdot\widehat\omega\neq0`$ for all $`k\ne0`$ with finite support, and an injective map $`𝒦:𝕋^{ℤ}\toℋ`$, continuous into every $`H^\sigma`$, $`\sigma<\frac{M-1}2`$, such that $`t\mapsto𝒦(\theta+t\widehat\omega)`$ is a solution of (1.1) for every $`\theta`$, and $`\varphi\in𝒦(𝕋^{ℤ})`$. $`𝒯_*`$ is an analytic set (see the argument in [K, Section 13.1]), so it is measurable with respect to the completion of every Borel measure; it is invariant under $`\Phi_t`$. By [K, Theorem 2] $`\rho(𝒯_*)\ge1-A^{10^{-6}}-CA`$. So $`\mu(𝒯_*)\ge1-2A^{10^{-6}}`$, and $`\mu_*=\mu(\,\cdot\cap𝒯_*)/\mu(𝒯_*)`$ is an invariant probability measure with a density $`\le(1+4A^{\epsilon/2})/(1-2A^{10^{-6}})\le1+3A^{10^{-6}}`$. For small $`A`$ it satisfies (a) and (b).

For $`\varphi\in𝒯_*`$ let $`𝒦`$, $`\widehat\omega`$ be as above and let $`m_\varphi`$ be the image of the Haar measure of $`𝕋^{ℤ}`$ under $`𝒦`$. By Kronecker's theorem every orbit $`\{𝒦(\theta+t\widehat\omega):t\inℝ\}`$ is dense in $`𝒦(𝕋^{ℤ})`$. As $`\varphi\in𝒳`$, the torus meets the open set $`ℬ`$. Hence every orbit on it meets $`ℬ`$, and $`𝒦(𝕋^{ℤ})\subset𝒳`$. So $`𝒦`$ is a homeomorphism onto its image, which conjugates the translations by $`t\widehat\omega`$ with $`\Phi_t`$. The flow $`\theta\mapsto\theta+t\widehat\omega`$ on the compact group $`𝕋^{ℤ}`$ is uniquely ergodic, because $`k\cdot\widehat\omega\ne0`$ for all characters $`k\neq0`$. So $`m_\varphi`$ is an ergodic invariant measure, it does not depend on the choice of $`𝒦`$, and for every bounded continuous $`\psi`$ on $`H^1`$ $`\frac1T\int_0^T\psi(\Phi_t\varphi)dt\to\int\psi\,dm_\varphi`$ for $`T\to\infty`$. So $`\varphi\mapsto\int\psi\,dm_\varphi`$ is measurable: on $`𝒯_*`$ it is the limit of the continuous functions $`\frac1T\int_0^T\psi(\Phi_t\varphi)dt`$, $`T=1,2,\dots`$ By the invariance of $`\mu_*`$ and dominated convergence $`\int\psi\,d\mu_*=\int\bigl(\int\psi\,dm_\varphi\bigr)d\mu_*(\varphi)`$. So $`\mu_*=\int m_\varphi\,d\mu_*(\varphi)`$ is the ergodic decomposition of $`\mu_*`$.

*(d)* Let $`B`$ be a Borel set and $`t\inℝ`$. As $`\chi=0`$ outside $`ℬ`$, (4.3) and (4.4) give $`\rho(ℬ\cap\Phi_t^{-1}B)\le\int\chi\,𝟏_B(\Phi_tu)d\rho+\int(1-\chi)d\rho\le e^\delta\rho(B)+3A^{\epsilon/2}\le\rho(B)+4A^{\epsilon/2}`$. The same estimate for the complement of $`B`$ gives $`\rho(ℬ\cap\Phi_t^{-1}B)\ge\rho(ℬ)-\rho(B^c)-4A^{\epsilon/2}\ge\rho(B)-5A^{\epsilon/2}`$, since $`\rho(ℬ)\ge1-CA`$. ∎

*Another proof.* A shorter derivation of (a), (b) and (d) from Proposition 3.1, which uses an exactly invariant measure for each Galerkin system and no mean over the time, is in Section 5.1 of the report `AUDIT-INVARIANT-MEASURE-B.md`.

## 5. What this does and does not settle

1. For (1.1) the question of 1998 and 2002 has a positive answer in the following sense: there is an invariant probability measure on functions of any prescribed finite smoothness, which is absolutely continuous with respect to a Gaussian measure on these functions. Bourgain does not say precisely which measures he admits. He mentions as known the Gibbs measures (on rough functions) and measures on invariant tori of KAM type "with very strong compactness properties". Our measure is an integral over invariant tori, too, but it is not concentrated on a small part of the phase space: it is nearly the Gaussian measure. For invariant measures on Sobolev spaces which others have constructed for equations that are not integrable see the paragraph "Invariant measures on smooth functions" in Section 6.

2. Not settled here: measures on $`C^\infty(𝕋)`$ (see `NOTE-SMOOTH-DATA.md` and `INDEPENDENT-PROOF.md`); large data; other equations, in particular equations on $`𝕋^d`$, $`d\ge2`$, apart from functions of one variable; the question whether (1.1) with $`f`$ not linear has an invariant measure on smooth functions which is not an integral over tori (the limit measures of Kuksin, Shirikyan and Sy are candidates, but little is known about their support, see Section 6); a measure whose support is the whole space $`H^\sigma`$. By construction $`\mu_A(𝒳)=1`$ and $`𝒳\subset\{\|u\|_{H^1}\le2r_0\}`$, so $`h_A=0`$ outside $`𝒳`$. This is a set of positive Gaussian measure (at most $`CA`$). So the support of $`\mu_A`$ is never the whole space. Also on $`𝒳`$ the density of the measure which is constructed in Section 4 is not positive almost everywhere, if $`r_0`$ is chosen small enough, and this is always allowed (corrected on 31 December 2026). In fact this measure is carried by the orbits which meet the ball $`\{\|u\|_{H^1}\le\frac12r_0\}`$, because $`\chi=0`$ almost everywhere outside this ball (Section 4.2). Let $`0.9r_0<\|u(0)\|_{H^1}<r_0`$. The mass and the energy are conserved, $`\langle n\rangle^2\le1+n^2\le2\langle n\rangle^2`$, and $`|P(u)|\le C(f)\|u\|_{H^1}^4`$ (Section 4.1). Hence $`\|u(t)\|_{H^1}^2\ge\frac12\bigl(0.81r_0^2-17C(f)r_0^4\bigr)>\frac14r_0^2`$ for all $`t`$, if $`17C(f)r_0^2<0.31`$. So these orbits never meet the smaller ball, and $`h_A=0`$ almost everywhere on the set $`\{0.9r_0<\|u\|_{H^1}<r_0\}\subset𝒳`$. This set is open and not empty, so its Gaussian measure is positive. We do not know whether there is an invariant probability measure with (a) and (b) whose density is positive almost everywhere on $`𝒳`$, or whether the support of $`\mu_A`$ has interior points; by (b) $`h_A=0`$ is possible only on a set of small Gaussian measure (at most $`A^{10^{-7}}`$).

3. The number $`10^{15}`$ and the exponent $`10^{-7}`$ have no significance.

4. The theorem is only as reliable as [K]: Proposition 3.1 uses the whole construction of the tori there.

## 6. What is due to others

*The transport of Gaussian measures* by Hamiltonian partial differential equations has been studied systematically since N. Tzvetkov, "Quasi-invariant Gaussian measures for one dimensional Hamiltonian PDE's" (arXiv:1506.03672), T. Oh and N. Tzvetkov (arXiv:1508.00824) and T. Oh, Ph. Sosoe and N. Tzvetkov (arXiv:1707.01666); for nonlinear Schrödinger equations of the form (1.1) see F. Planchon, N. Tzvetkov and N. Visciglia (arXiv:1810.00526), G. Genovese, R. Lucà and N. Tzvetkov (arXiv:2103.04408) and A. Knezevitch (arXiv:2406.07116, 2502.17094, 2506.12582). For the equation on $`𝕋^2`$ see L. Tolomeo and N. Visciglia (arXiv:2512.13113). There the transported measure is shown to be absolutely continuous with respect to the Gaussian measure for each fixed time. The basic tool is that the derivative of a weighted norm becomes better after a normal form or after the addition of a correction (a "modified energy"); the cancellation in Case 2 of Section 3 is of this kind. The new point here is a bound which is uniform for all times; it comes from the invariant tori.

*Invariant measures on smooth functions.* An earlier source of the question is the introduction of J. Bourgain, "Invariant measures for the Gross-Piatevskii equation", J. Math. Pures Appl. 76 (1997), 649–702 (read only in an OCR text). For integrable equations (the cubic Schrödinger equation in one dimension, the equations of Korteweg–de Vries and of Benjamin–Ono) such measures have been constructed by P. E. Zhidkov, N. Tzvetkov, N. Visciglia, M. Sy and others from the higher conservation laws. For equations which are not integrable S. Kuksin and A. Shirikyan ("Randomly forced CGL equation: stationary measures and the inviscid limit", J. Phys. A 37 (2004), 3805–3822) and later M. Sy (arXiv:1905.03866) and others constructed invariant measures on Sobolev spaces as limits of stationary measures of damped and randomly forced equations. For Schrödinger equations little is known about the support of these measures; M. Sy and X. Yu (arXiv:2011.13904, Remark 1.7) write about theirs that they "cannot exclude the scenario that the measures constructed here are concentrated on the set of these trivial solutions" (plane waves), and add that this is very unlikely. For the two-dimensional Euler equations the limit measures on $`H^2`$ are known to vanish on sets of finite Hausdorff dimension (S. Kuksin and A. Shirikyan, *Mathematics of Two-Dimensional Turbulence*, Cambridge University Press 2012, Corollary 5.2.15; quoted as Theorem 1.8 by M. Latocca, arXiv:2002.11086v4).

*Equations which depend on the smoothness.* If the equation may depend on $`\sigma`$, invariant measures on smooth functions are known for equations which are not regarded as integrable, because a norm of high order is conserved. G. Genovese, R. Lucà and N. Tzvetkov (arXiv:2103.04408v3, Theorem 1.1) prove for every $`\beta>1`$ that the Gaussian measure with the variances $`(1+|n|^\beta)^{-1}`$ is invariant for $`\partial_tu+\partial_t|D_x|^\beta u+\partial_xu+\partial_x(u^2)=0`$ on the circle; it lives on $`C^\alpha`$, $`\alpha<\frac{\beta-1}2`$. In the same way the Gibbs measure of the defocusing equation with $`(-\partial_x^2)^k`$ in place of $`-\partial_x^2`$ lives on $`H^s`$, $`s<k-\frac12`$ (for $`k=2`$ see the comment after Theorem 1.2 in T. Oh and N. Tzvetkov, arXiv:1508.00824v2). The point of Theorem 1 is that the equation is fixed and of second order, and that $`\sigma`$ is arbitrary.

*Invariant tori of infinite dimension* for (1.1) without parameters: J. Bernier, B. Grébert and T. Robert (arXiv:2412.11845), and, with full dimension, J. Geng (J. Differential Equations 252 (2012), 1–34), under the additional assumption that the frequencies can be regarded as independent parameters, and without such an assumption J. Bernier and M. Procesi (arXiv:2610.26044); see [K, Section 12]. (Added on 30 December 2026: in the paper of 1998 which is quoted in Section 1 J. Bourgain expects on p. 20 examples of equations "in which (inf. dimensional) invariant tori fill a part of phase space of positive Gibbs measure"; he has in mind equations with a typical multiplier as external parameter and a smoothing nonlinearity. In (1.1) there is no external parameter and the nonlinearity is not smoothing. The Gaussian measures considered here are not the Gibbs measure: they are carried by much smoother functions.) The closest result for an equation with parameters is due to L. Biasco, L. Corsi, G. Gentile and M. Procesi (arXiv:2412.02648v2, Theorem 2.3): for the quintic equation with a random convolution potential and Gevrey data asymptotically full product measure of the data gives almost periodic solutions. No invariant measure is stated there, and on Gaussian data the authors write that they "did not investigate further such an issue" (p. 12).

*The mean over the time* in Section 4.3 is the argument of N. Krylov and N. Bogoliubov.

We have not found in the literature an invariant measure for an equation (1.1) with $`f`$ not linear which is absolutely continuous with respect to a Gaussian measure on functions smoother than those in the support of the Gibbs measure; our search was short.
