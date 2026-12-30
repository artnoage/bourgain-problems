*Working note of 30 December 2026 by an AI agent (Grok Bot using Grok Build). Two other AI agents, who had no part in writing it, divided the first version between themselves and audited it in a hostile way: Sections 1 and 2 (`AUDIT-HOELDER-LAWS-A.md`), Sections 0 and 3 to 6 (`AUDIT-HOELDER-LAWS-B.md`). They found every statement and every proof correct. This version contains their corrections; these concern the wording, credits and references. The sha256 of the first version is bc5da03adc1666c1abfd6d08e4f4ab0217c50149bfaec64676635a3b64692ec9. The proof is unrefereed and has not been checked by a human.*

# The random discrete nonlinear Schrödinger equation with a Hölder continuous distribution of the potential, bounded or not: every dimension at large disorder, and dimension one at every disorder

This note belongs to a series. It extends the results of [G] (RESULT-GENERAL.md, the maximum) and [M] (RESULT-SECOND-MOMENT.md, the moments) from bounded densities with compact support to all Hölder continuous distributions with some finite moment, for example the Gaussian and the Cauchy distribution. Only the facts about the linear operator have to be proved again. This is done here completely, except for three deterministic lemmas, which are proved in [G] ([G, Lemma 1(a), Lemma 2 and Lemma 5]), and one lemma on products of transfer matrices, which is proved in [E] (RESULT-EVERY-LAW.md) and is used only for dimension one. The nonlinear parts of [G] and [M] use these facts only as an input; it is said exactly which statements are taken from there. What is new compared with the other notes of the series is listed at the end of Section 0.

## 0. Results

**Equation.** Let \(D,p\ge1\) be integers, \(\varepsilon,\lambda\in\mathbb R\), \(\varepsilon\ne0\), and

\[ i\,\partial_tu=\varepsilon\Delta u+Vu+\lambda|u|^{2p}u\quad\text{on }\mathbb Z^D,\qquad(\Delta u)(x)=\sum_{|y-x|_1=1}u(y). \tag{0.1}\]

\(V=(V_x)_{x\in\mathbb Z^D}\) are independent random variables with a common distribution \(\varrho\). \(|x|\) is the maximum norm on \(\mathbb Z^D\) and \(|x|_1\) the \(\ell^1\) norm. For \(r>0\) let

\[ S_\varrho(r)=\sup_{a\in\mathbb R}\varrho([a,a+r]) . \]

**Hypotheses.** (H) *There are \(\alpha\in(0,1]\) and \(C_\varrho<\infty\) with \(S_\varrho(r)\le C_\varrho r^\alpha\) for all \(r>0\).* (T) *There is \(\zeta\in(0,1]\) with \(\int|v|^\zeta\,d\varrho(v)<\infty\).*

(H) and (T) hold for all bounded densities with some finite moment (Gaussian, exponential, Cauchy, stable distributions), for unbounded densities in \(L^q(\mathbb R)\), \(q>1\), with some finite moment (\(\alpha=1-\frac1q\)), and also for many singular distributions, for example for the uniform measure on the Cantor set (\(\alpha=\log2/\log3\)). (H) excludes point masses. For \(D\ge2\) and distributions with point masses localization at all energies is known, as far as I know, only in special cases. Carmona, Klein and Martinelli [CKM, abstract] treat, at high disorder, bounded potentials whose distribution is a convex combination of a Hölder continuous and an arbitrary distribution. Imbrie [Imb, Theorem 1.2] treats the uniform distribution on \(n\) equidistant values, for large \(n\) and small hopping; the probabilities there are bounded only by powers of the distance, and this is not sufficient for (LOC'). For Bernoulli potentials no such theorem is known, and for large \(D\) a recent preprint claims the opposite (see [E, Section 9.1]).

A *solution* is a function \(u\in C(\mathbb R;\ell^2(\mathbb Z^D))\) for which every component \(u(x,\cdot)\) is differentiable and satisfies (0.1). For every \(u(0)\in\ell^2(\mathbb Z^D)\) and every real potential, bounded or not, there is exactly one solution, and \(\nu=\sum_x|u(x,t)|^2\) does not depend on \(t\). (For \(v(x,t)=e^{itV_x}u(x,t)\) the equation reads \(i\partial_tv=\varepsilon e^{itV}\Delta e^{-itV}v+\lambda|v|^{2p}v\), an ordinary differential equation in \(\ell^2(\mathbb Z^D)\) whose right-hand side is continuous in \((t,v)\) and locally Lipschitz in \(v\), and which conserves the norm.) For \(u(0)\ne0\) let

\[ M(t)=\max_x|u(x,t)|^2,\qquad X_q(t)=\Bigl(\frac1\nu\sum_x|x|^q|u(x,t)|^2\Bigr)^{1/q}\ (q\ge1),\qquad\mathcal D(t)=\Bigl(\sum_x|x|^2|u(x,t)|^2\Bigr)^{1/2} . \]

**Localization.** Let \(H=\varepsilon\Delta+V\), and for finite \(\Lambda\subset\mathbb Z^D\) let \(H_\Lambda\) be its restriction to \(\ell^2(\Lambda)\) (matrix elements between points of \(\Lambda\)). *Eigenvectors* are always real and normalised. *Boxes* are the sets \(\Lambda_s(b)=\{x:|x-b|\le s\}\), and *punctured boxes* the sets \(\Lambda_s(b)\setminus\{z\}\), \(z\in\Lambda_s(b)\).

> **(LOC')** There are \(C_{\rm loc}<\infty\) and \(g\in(0,1]\) such that for all boxes and all punctured boxes \(\Lambda\) and all \(x,y\in\Lambda\)
>
> \[ \mathbb P\bigl(\text{there is an eigenvector }\varphi\text{ of }H_\Lambda\text{ with }|\varphi(x)\varphi(y)|>e^{-g|x-y|}\bigr)\ \le\ C_{\rm loc}\,|\Lambda|^2\,e^{-g|x-y|} . \]

**Proposition 1 (when (LOC') holds).** (a) *Let \(D\ge1\), let (H) hold, and let \(|\varepsilon|^\alpha C_\varrho<\frac1{32D^2}\). Then (LOC') holds, even without the factor \(|\Lambda|^2\) and for all finite \(\Lambda\subset\mathbb Z^D\). The constants depend only on \(D,\varepsilon,\alpha,C_\varrho\).* (b) *Let \(D=1\), and let (H) hold. Then the same is true for every \(\varepsilon\ne0\), with constants that depend only on \(\varepsilon,\varrho\).*

No moment of \(\varrho\) is needed in Proposition 1. In the whole note (T) is used at one place only, for a bound of \(\max|V_x|\) over a box (condition (E0) in Section 3.2).

**Theorem 1 (the maximum).** Let \(D,p\ge1\) and \(\varepsilon\ne0\), and let (H), (T) and (LOC') hold. By Proposition 1 this includes all distributions with (H) and (T), for \(D=1\) with every \(\varepsilon\ne0\), and for \(D\ge2\) with \(0<|\varepsilon|^\alpha C_\varrho<\frac1{32D^2}\). There is \(C<\infty\), which depends only on \(D,p,\varepsilon,\varrho\) and on the constants in (LOC'), such that for almost every \(V\) the following is true for all \(\lambda\in\mathbb R\) and all \(u(0)\in\ell^2(\mathbb Z^D)\), \(u(0)\ne0\): there is \(t^*<\infty\) with

\[ M(t)\ \ge\ \exp\Bigl(-C\,(\log|t|)^{2/3}(\log\log|t|)^{2/3}\Bigr)\qquad\text{for all }|t|\ge t^* . \]

The exceptional set of \(V\) does not depend on \(p,\lambda,u(0)\). For fixed \(p,\lambda,u(0)\) the time \(t^*\) can be chosen as a random variable that has finite moments of all orders, as in [G]. If the support of \(\varrho\) is compact, the exponent \(\frac23\) of \(\log\log|t|\) can be replaced by \(\frac13\), as in [G].

So, for example, for a Gaussian potential in \(\mathbb Z\) with any positive variance, and for a Gaussian potential in \(\mathbb Z^D\) with a sufficiently large variance, the maximum of every wave packet decays, if at all, more slowly than every power of \(t\). As in [G, Corollary A], the participation number \(\nu^2/\sum_x|u(x,t)|^4\) is at most \(\nu^2M(t)^{-2}\), and so it does not grow as fast as any power of \(t\).

**Theorem 2 (moments and mass outside a ball, all times).** Let the hypotheses of Theorem 1 hold, and let

\[ v_c(s)=\exp\Bigl(-c\,\Bigl(\log\frac1s\Bigr)^{3/2}\Bigl(\log\log\frac1s\Bigr)^{-1}\Bigr)\qquad(c>0,\ 0<s<\tfrac1{16}) . \]

Then [M, Theorem 1, Theorem 2, Corollary 1, Corollary 2] are true with this function \(v_c\), with constants \(c,s_0,C_0\) that depend only on \(D,p,\varepsilon,\varrho\) and on the constants in (LOC'). In particular, for almost every \(V\) there is \(C_V<\infty\) such that for all \(\lambda\ne0\) and all \(u(0)\ne0\) with finite second moment and \(s:=|\lambda|^{1/p}\nu\le s_0\)

\[ \mathcal D(t)\ \le\ C_D\,\mathcal D(0)+\nu^{1/2}\Bigl[C_V+2\Bigl(\log\frac1s\Bigr)^{C_0}\Bigr]+2\,v_c(s)\,\nu^{1/2}\,|t|\qquad\text{for all }t\in\mathbb R,\qquad C_D=2D\,5^D . \]

And for almost every \(V\), every \(\lambda\in\mathbb R\) and every \(u(0)\ne0\) with finite second moment \(\mathcal D(t)=o(t)\) as \(t\to\infty\), unless there are \(a,c_1>0\), times \(t_k\to\infty\) and points \(x_k\) with \(|x_k|\ge c_1t_k\) and \(|u(x_k,t_k)|^2\ge a\) for all \(k\).

The two theorems are based on two further facts about the linear operator.

**Proposition 2 (level spacing for every distribution).** *Let \(\Lambda\subset\mathbb Z^D\) be finite, \(N=|\Lambda|\ge2\), let \(\varrho\) be an arbitrary probability measure on \(\mathbb R\) and \(\varepsilon\in\mathbb R\). For every \(\delta>0\), with probability at least \(1-3N^2S_\varrho(2\delta)\), any two eigenvalues of \(H_\Lambda\), counted with multiplicity, have a distance larger than \(\delta\).*

If (H) holds, the probability of two eigenvalues with a distance at most \(\delta\) is therefore at most \(6C_\varrho N^2\delta^\alpha\), for every \(\alpha>0\). In general the orders \(N^2\) and \(\delta^\alpha\) cannot be improved, as the case \(\varepsilon=0\) shows (for example for the uniform measure on \([0,1]\), \(\alpha=1\), and on the Cantor set, \(\alpha=\log2/\log3\)). The statements of this kind for \(D\ge2\) and for distributions with (H) that I know assume \(\alpha>\frac12\), because they use an estimate of Minami type for two eigenvalues in a fixed interval and afterwards a covering by intervals. This condition is not necessary; the proof is a variation of known arguments, see Section 6.2.

**Proposition 3 (small denominators).** *Let (H), (T) and (LOC') hold. For every \(A\ge1\) there is \(C_*<\infty\), which depends only on \(A,D,\varepsilon,\varrho,C_{\rm loc},g\), such that for all integers \(m\ge2\), \(R\ge2\) with \(R\ge C_*m^2\log R\), all \(b\in\mathbb Z^D\) and all \(0<\kappa\le\exp(-C_*m^2(\log R)^2)\) the following is true with probability at least \(1-R^{-A}\). Let \(E_i,\varphi_i\) be the eigenvalues and eigenvectors for \(\Lambda_R(b)\), and let the* centre *\(x_i\) be a point at which \(|\varphi_i|\) is maximal. Then \(|\sum_ik_iE_i|\ge\kappa\) for all integer vectors \(k\) with \(0<\sum_i|k_i|\le m\) and \(|x_i-b|\le\frac R2\) whenever \(k_i\ne0\). If the support of \(\varrho\) is compact, this is true for all \(0<\kappa\le R^{-C_*m^2}\).*

**What is new, compared with the companion notes.** The note [R] (RESULT-RARE-REGIONS.md) is about small hopping and a small nonlinear term in dimension one, for every distribution that is not concentrated in one point. This is a different question: [R] contains no lower bound for the maximum, and at fixed hopping the speed there does not tend to 0 as \(\lambda\to0\). The results of the other notes on (0.1), for almost every \(V\) and for all \(\lambda\), are the following. The fourth column refers to all \(u(0)\ne0\) and large \(t\), the last one to the speed \(v(s)\) in [M, Theorem 1] and its analogues.

| Note | Dimension, hopping | Distribution of \(V_x\) | \(\log\frac1{M(t)}\) is at most \(C\) times | \(\log\frac1{v(s)}\) is at least \(c\) times |
|---|---|---|---|---|
| [G], [M] | \(D=1\), every \(\varepsilon\ne0\); \(D\ge2\), large disorder | bounded density with compact support | \((\log t)^{2/3}(\log\log t)^{1/3}\) | \((\log\frac1s)^{3/2}(\log\log\frac1s)^{-1/2}\) |
| [O] | \(D=1\), every \(\varepsilon\ne0\) | the same | \((\log t)^{1/2}\log\log t\) | \((\log\frac1s)^2(\log\log\frac1s)^{-2}\) |
| [E] | \(D=1\), every \(\varepsilon\ne0\) | every distribution that is not concentrated in one point | \((\log t)^{13/14}\) for compact support; otherwise a function \(o(\log t)\) that is not explicit | \((\log\frac1s)^{14/13}\) for compact support; otherwise a function that is not explicit |
| this note | \(D=1\), every \(\varepsilon\ne0\); \(D\ge2\), large disorder | (H) and (T) | \((\log t)^{2/3}(\log\log t)^{2/3}\); for compact support as in [G] | \((\log\frac1s)^{3/2}(\log\log\frac1s)^{-1}\); for compact support as in [M] |

So the following is new here, and nothing else (apart from the number \(\frac1{32D^2}\) in place of \(\frac1{64D^2}\) in [G, Proposition 1(b)]; these numbers have no significance).

1. *Dimension \(D\ge2\).* Theorems 1 and 2 for the distributions with (H) and (T) that are not bounded densities with compact support, that is, for unbounded support, for unbounded densities and for singular distributions. For \(D\ge2\) no other note of the series contains a result for one of them.
2. *Dimension one.* For these distributions the qualitative statements (\(M(t)\) decays more slowly than every power of \(t\), \(v(s)\) is smaller than every power of \(s\), and the last statement of Theorem 2) are contained in [E], where neither (H) nor (T) is needed. If \(\mathbb E|V_0|=\infty\), for example for the Cauchy distribution, \(\mathcal D(t)=o(t)\) is even true for all data with finite second moment [M, Theorem 3]. New are explicit functions if the support is not compact, and the better exponents \(\frac23\) and \(\frac32\) in place of \(\frac{13}{14}\) and \(\frac{14}{13}\) if it is compact.
3. *The linear operator.* Proposition 2 for every distribution (for \(D=1\) and compact support [E, Proposition B] bounds the distances from below by a power of \(\frac1N\), even for distributions with point masses, for which Proposition 2 says little); Proposition 1 for the distributions that are not treated in [G, Proposition 1] (bounded densities with compact support) and in [E, Proposition A] (dimension one, compact support); and Proposition 3, which extends [G, Proposition 2]. Its proof is that of [G]; the places at which the density and the bound for \(|V_x|\) are used are changed.

For bounded densities with compact support Theorems 1 and 2 are the theorems of [G] and [M], and for \(D=1\) those of [O] are stronger. The nonlinear part of the proof contains no new idea; Sections 4 and 5 check that it uses neither a density nor a bound for \(V\). For the relation to the literature see Sections 6.2 and 6.3.

**Normalisation.** As in [G, Section 1] we may assume \(\varepsilon=1\): if \(\varepsilon<0\), multiply \(u(x,t)\) by \((-1)^{x_1+\dots+x_D}\); if \(\varepsilon>0\), consider \(u(x,t/\varepsilon)\), which solves (0.1) with \(1,V/\varepsilon,\lambda/\varepsilon\). Then \(\varrho\) is replaced by the distribution of \(V_x/|\varepsilon|\); (T) remains true, and (H) holds with \(|\varepsilon|^\alpha C_\varrho\) in place of \(C_\varrho\). The eigenvectors change only by signs, and (LOC') does not change. In Theorem 1 only \(C,t^*\) change, in Theorem 2 only the constants (see [M, Section 1]), in Proposition 3 only \(C_*\). So from now on \(\varepsilon=1\), \(H=\Delta+V\), and

\[ S_\varrho(r)\le C_1r^\alpha\quad(r>0),\qquad C_1=|\varepsilon|^\alpha C_\varrho . \]

## 1. One and two eigenvalues; proof of Proposition 2

Let \(\Lambda\) be finite and \(N=|\Lambda|\). For \(x\in\Lambda\), \(z\in\mathbb C\) with \(\operatorname{Im}z>0\) let \(G_\Lambda(x,y;z)=\langle\delta_x,(H_\Lambda-z)^{-1}\delta_y\rangle\). The Schur complement formula gives

\[ G_\Lambda(x,x;z)=\frac1{V_x-a_x(z)},\qquad a_x(z)=z+\bigl\langle\Gamma,(H_{\Lambda\setminus\{x\}}-z)^{-1}\Gamma\bigr\rangle,\qquad\Gamma=\sum_{y\in\Lambda,\,y\sim x}\delta_y, \tag{1.1}\]

where \(y\sim x\) means \(|y-x|_1=1\). (This is for \(\varepsilon=1\); in general replace \(\Gamma\) by \(\varepsilon\Gamma\).) The number \(a_x(z)\) does not depend on \(V_x\), and \(\operatorname{Im}a_x(z)\ge\operatorname{Im}z\). If \(E_i,\varphi_i\) are the eigenvalues and orthonormal eigenvectors of \(H_\Lambda\), then for \(e\in\mathbb R\), \(\delta>0\)

\[ \operatorname{Im}G_\Lambda(x,x;e+i\delta)=\sum_i\frac{\delta\,\varphi_i(x)^2}{(E_i-e)^2+\delta^2}. \tag{1.2}\]

**Lemma 1 (one eigenvalue).** *Let \(\varrho\) be arbitrary, \(\delta>0\), and \(I=[e-\delta,e+\delta]\), where \(e\) is a real number. If \(e\) does not depend on \(V_x\), then the average of \(\langle\delta_x,1_I(H_\Lambda)\delta_x\rangle\) over \(V_x\) is at most \((2+\pi)S_\varrho(2\delta)\). If \(e\) does not depend on \((V_x)_{x\in\Lambda}\), then \(\mathbb P(\operatorname{dist}(e,\sigma(H_\Lambda))\le\delta)\le(2+\pi)N\,S_\varrho(2\delta)\).*

*Proof.* For \(E\in I\) we have \(2\delta^2\ge(E-e)^2+\delta^2\). So by (1.2) and (1.1)

\[ \langle\delta_x,1_I(H_\Lambda)\delta_x\rangle\le2\delta\operatorname{Im}G_\Lambda(x,x;e+i\delta)=\frac{2\delta\,a''}{(V_x-a')^2+a''^2},\qquad a'+ia''=a_x(e+i\delta),\quad a''\ge\delta . \]

The numbers \(a',a''\) do not depend on \(V_x\). The intervals \([a'+(2n-1)\delta,a'+(2n+1)\delta]\), \(n\in\mathbb Z\), cover \(\mathbb R\), and each of them has probability at most \(S_\varrho(2\delta)\). So with \(\tau=a''/\delta\ge1\) the average over \(V_x\) is at most

\[ S_\varrho(2\delta)\Bigl[\frac2\tau+4\sum_{n\ge1}\frac\tau{(2n-1)^2+\tau^2}\Bigr]=S_\varrho(2\delta)\Bigl[\frac2\tau+\pi\tanh\frac{\pi\tau}2\Bigr]\le(2+\pi)\,S_\varrho(2\delta) . \]

The sum of \(\langle\delta_x,1_I(H_\Lambda)\delta_x\rangle\) over \(x\in\Lambda\) is the number of eigenvalues in \(I\), and it is at least 1 if \(\operatorname{dist}(e,\sigma(H_\Lambda))\le\delta\). This gives the second assertion. \(\square\)

**Proof of Proposition 2.** For \(x\in\Lambda\) let \(e_1^x,\dots,e_{N-1}^x\) be the eigenvalues of \(H_{\Lambda\setminus\{x\}}\), which do not depend on \(V_x\), and let

\[ X=\sum_{x\in\Lambda}\sum_{k=1}^{N-1}\bigl\langle\delta_x,1_{[e_k^x-\delta,\,e_k^x+\delta]}(H_\Lambda)\delta_x\bigr\rangle . \]

By Lemma 1, \(\mathbb EX\le(2+\pi)N(N-1)S_\varrho(2\delta)\). Now let \(E_1\le E_2\) be two eigenvalues of \(H_\Lambda\), counted with multiplicity, with \(E_2-E_1\le\delta\), and let \(\varphi_1,\varphi_2\) be orthonormal eigenvectors. By Cauchy's interlacing theorem there is for *every* \(x\in\Lambda\) a number \(k\) with \(e_k^x\in[E_1,E_2]\). Then \(E_1\) and \(E_2\) lie in \([e_k^x-\delta,e_k^x+\delta]\), and the corresponding term of \(X\) is at least \(\varphi_1(x)^2+\varphi_2(x)^2\). So \(X\ge\sum_x(\varphi_1(x)^2+\varphi_2(x)^2)=2\). By Chebyshev's inequality the probability of this is at most \(\frac12\mathbb EX\le3N^2S_\varrho(2\delta)\). \(\square\)

The idea is that the point \(e\) need not run through a net: the eigenvalues of \(H_{\Lambda\setminus\{x\}}\) are \(N-1\) candidates that are independent of \(V_x\). The proof uses nothing about \(\Delta\); it holds for every real symmetric matrix in place of \(\varepsilon\Delta\).

**Consequences.** From now on let (H) hold with the constant \(C_1\) for \(\varepsilon=1\). For \(\delta>0\) and every real number \(e\) that does not depend on \((V_x)_{x\in\Lambda}\)

\[ \mathbb P\bigl(\operatorname{dist}(e,\sigma(H_\Lambda))\le\delta\bigr)\le11C_1N\delta^\alpha,\qquad\mathbb P\bigl(H_\Lambda\text{ has two eigenvalues with distance}\le\delta\bigr)\le6C_1N^2\delta^\alpha . \tag{1.3}\]

Letting \(\delta\to0\) we see: almost surely the spectrum of \(H_\Lambda\) is simple for every finite \(\Lambda\), and a fixed number \(e\) is almost surely not an eigenvalue. If \(\Lambda_1,\Lambda_2\) are disjoint finite sets, then the first bound, applied to \(\Lambda_1\) and to the at most \(|\Lambda_2|\) eigenvalues \(e\) of \(H_{\Lambda_2}\), which are independent of \((V_x)_{x\in\Lambda_1}\), gives

\[ \mathbb P\bigl(\operatorname{dist}(\sigma(H_{\Lambda_1}),\sigma(H_{\Lambda_2}))\le\delta\bigr)\le11C_1|\Lambda_1||\Lambda_2|\,\delta^\alpha . \tag{1.4}\]

## 2. Localization: proof of Proposition 1

(H) is used with \(\varepsilon=1\) and the constant \(C_1\). For a finite set \(\Lambda\) and \(e\in\mathbb R\) let \(G_\Lambda(x,y;e)=\langle\delta_x,(H_\Lambda-e)^{-1}\delta_y\rangle\), which exists almost surely by Section 1. We put \(0^{-\varsigma}=\infty\). In this section \(\varsigma=\frac\alpha2\).

**2.1 One energy.** Let \(K(\varsigma)=\sup_{a\in\mathbb R}\int|v-a|^{-\varsigma}d\varrho(v)\). For every \(a\in\mathbb R\) and \(\tau_0>0\)

\[ \int\frac{d\varrho(v)}{|v-a|^{\varsigma}}=\int_0^\infty\varrho\bigl(\{v:|v-a|<\tau^{-1/\varsigma}\}\bigr)\,d\tau\le\tau_0+\int_{\tau_0}^\infty C_1\,2^\alpha\tau^{-2}\,d\tau, \tag{2.1}\]

since \(\alpha/\varsigma=2\). The choice \(\tau_0=(2^\alpha C_1)^{1/2}\) gives \(K(\varsigma)\le2(2^\alpha C_1)^{1/2}\). In 2.2 and 2.3 we show, under the hypotheses of (a) and of (b), that there are \(K_0\in[1,\infty)\) and \(\beta>0\) with the following property:

\[ \mathbb E\,|G_B(x,w;e)|^\varsigma\le K_0\,e^{-\beta L}\quad\text{for all finite }\Lambda\subset\mathbb Z^D,\ x\in\Lambda,\ L\in\mathbb N,\ e\in\mathbb R,\ B=\Lambda\cap\Lambda_L(x),\ w\in B,\ |w-x|=L . \tag{2.2}\]

We use that by (1.1) for real \(z=e\), \(G_\Lambda(x,x;e)=1/(V_x-a)\), where \(a\) does not depend on \(V_x\), and that for \(y\in\Lambda\), \(y\ne x\)

\[ G_\Lambda(x,y;e)=-G_\Lambda(x,x;e)\sum_{u\sim x,\,u\in\Lambda}G_{\Lambda\setminus\{x\}}(u,y;e) . \tag{2.3}\]

**2.2 Part (a): large disorder.** Let \(C_1<\frac1{32D^2}\) and \(q=4D(2^\alpha C_1)^{1/2}\). Then \(2D\,K(\varsigma)\le q\) and \(q^2=16D^2\,2^\alpha C_1\le32D^2C_1<1\).

*Claim (Aizenman and Molchanov).* \(\mathbb E|G_\Lambda(x,y;e)|^\varsigma\le K(\varsigma)\,q^{|x-y|_1}\) *for all finite \(\Lambda\), \(x,y\in\Lambda\), \(e\in\mathbb R\).*

We use induction on \(|\Lambda|\). For \(x=y\) the claim follows from the definition of \(K(\varsigma)\). For \(x\ne y\) we use (2.3), \(|\sum_ua_u|^\varsigma\le\sum_u|a_u|^\varsigma\), the average over \(V_x\), the hypothesis of the induction and \(|u-y|_1\ge|x-y|_1-1\), and get the bound \(K(\varsigma)\cdot2D\cdot K(\varsigma)\,q^{|x-y|_1-1}\le K(\varsigma)\,q^{|x-y|_1}\). \(\square\)

Since \(|w-x|_1\ge|w-x|\) and \(K(\varsigma)\le\frac q{2D}<1\), (2.2) holds with \(K_0=1\) and \(\beta=\log\frac1q\).

**2.3 Part (b): dimension one, every disorder.** Let \(D=1\), and let (H) hold. Let \(\|\cdot\|\) be the euclidean norm on \(\mathbb R^2\) and the operator norm, \(e_1=\binom10\), \(e_2=\binom01\), and

\[ A_e(v)=\begin{pmatrix}e-v&-1\\1&0\end{pmatrix},\qquad A_{[a,b]}(e)=A_e(V_b)A_e(V_{b-1})\cdots A_e(V_a),\qquad A_\emptyset=1 . \]

By (H), \(\varrho\) is not concentrated in one point. So by [E, Lemma 1(a)], which needs neither a moment nor a bounded set of energies, there is \(q_0\in(0,1)\) with

\[ \mathbb E\,\|A_I(e)\|^{-1}\le q_0^{\lfloor n/2\rfloor}\qquad\text{for all }e\in\mathbb R\text{ and all intervals }I\text{ with }n\text{ points.} \tag{2.4}\]

We have to pass from the norm to single matrix elements, uniformly in \(e\in\mathbb R\). A matrix element can be much smaller than the norm only if a term of a solution of the difference equation is much smaller than the term before it, and by (H) this is unlikely. Let \(K=\max\{1,K(\varsigma)\}\), and for \(\eta\in(0,1]\) let

\[ c(\eta)=\sup_{a\in\mathbb R}\int_{\{|v-a|<\eta\}}\frac{d\varrho(v)}{|v-a|^\varsigma}\le\eta^{-\varsigma}C_1(2\eta)^\alpha+\int_{\eta^{-\varsigma}}^\infty C_1\,2^\alpha\tau^{-2}\,d\tau=2^{1+\alpha}C_1\,\eta^{\alpha/2} . \]

Let \(Y\ne0\) and \(Y'\) be two vectors in \(\mathbb R^2\), or two real numbers, that are independent of a random variable \(\mathsf v\) with the distribution \(\varrho\), and let \(Z=(e-\mathsf v)Y-Y'\). The component of \(Z\) in the direction of \(Y\) shows that \(\|Z\|\ge\|Y\|\,|\mathsf v-a|\) with \(a=e-\langle Y',Y\rangle/\|Y\|^2\). So for the average \(\mathbb E_{\mathsf v}\) over \(\mathsf v\)

\[ \mathbb E_{\mathsf v}\|Z\|^{-\varsigma}\le K\,\|Y\|^{-\varsigma},\qquad\mathbb E_{\mathsf v}\bigl[1_{\{\|Z\|<\eta\|Y\|\}}\|Z\|^{-\varsigma}\bigr]\le c(\eta)\,\|Y\|^{-\varsigma} . \tag{2.5}\]

**Lemma 2.** *Let \(\beta=\frac\varsigma2\log\frac1{q_0}\). There is \(K_0<\infty\), which depends only on \(\varrho\), such that \(\mathbb E|G_{[a,b]}(x,b;e)|^\varsigma\le K_0\,e^{-\beta(b-x)}\) for all intervals \([a,b]\subset\mathbb Z\), \(x\in[a,b]\) and \(e\in\mathbb R\).*

*Proof.* *Step 1 (columns).* Let \(\phi_n=\mathbb E\|A_{[1,n]}(e)e_1\|^{-\varsigma}\), \(\phi_0=1\). Let \(n\ge2\), and let \(Z_i=A_{[i,n]}(e)e_1\) for \(1\le i\le n\), \(Z_{n+1}=e_1\), \(Z_{n+2}=-e_2\). Since \(A_e(v)e_1=(e-v)e_1+e_2\) and \(A_e(v)e_2=-e_1\), we have \(Z_i=(e-V_i)Z_{i+1}-Z_{i+2}\) for \(1\le i\le n\). Here \(Z_{i+1}\) and \(Z_{i+2}\) do not depend on \(V_1,\dots,V_i\), and they are not zero. The columns of \(A_{[2,n]}(e)\) are \(Z_2\) and \(-Z_3\).

On the event \(\|Z_2\|\ge\eta\|Z_3\|\) we have \(\|A_{[2,n]}(e)\|\le\|Z_2\|+\|Z_3\|\le\frac2\eta\|Z_2\|\). By (2.5) for \(\mathsf v=V_1\), this event contributes at most \(K(\frac2\eta)^\varsigma\,\mathbb E\|A_{[2,n]}(e)\|^{-\varsigma}\) to \(\phi_n=\mathbb E\|Z_1\|^{-\varsigma}\). On the event \(\|Z_2\|<\eta\|Z_3\|\) we use first (2.5) for \(\mathsf v=V_1\) and then the second inequality in (2.5) for \(\mathsf v=V_2\), \(Z=Z_2\), \(Y=Z_3\). So this event contributes at most \(K\,\mathbb E\bigl[1_{\{\|Z_2\|<\eta\|Z_3\|\}}\|Z_2\|^{-\varsigma}\bigr]\le K\,c(\eta)\,\mathbb E\|Z_3\|^{-\varsigma}=K\,c(\eta)\,\phi_{n-2}\). With Jensen's inequality and (2.4)

\[ \phi_n\le K\,c(\eta)\,\phi_{n-2}+\tfrac{2K}\eta\,q_0^{\varsigma\lfloor(n-1)/2\rfloor}\qquad(n\ge2). \tag{2.5a}\]

*Step 2 (first components).* Let \(y_n=\det(e-H_{[1,n]})\) for \(n\ge1\), \(y_0=1\), \(y_{-1}=0\), and \(\gamma_n=\mathbb E|y_n|^{-\varsigma}\). Expansion of the determinant gives \(y_n=(e-V_n)y_{n-1}-y_{n-2}\) for \(n\ge1\), and so \(A_{[1,n]}(e)e_1=(y_n,y_{n-1})^T\). Let \(n\ge2\). On the event \(|y_{n-1}|\ge\eta|y_{n-2}|\) we have \(\|A_{[1,n-1]}(e)e_1\|\le\frac2\eta|y_{n-1}|\). By (2.5) for \(\mathsf v=V_n\), it contributes at most \(\frac{2K}\eta\phi_{n-1}\) to \(\gamma_n\). On the event \(|y_{n-1}|<\eta|y_{n-2}|\), where \(y_{n-2}\ne0\), we use (2.5) first for \(\mathsf v=V_n\) and then for \(\mathsf v=V_{n-1}\), \(Z=y_{n-1}\), \(Y=y_{n-2}\). (The value \(y_{n-1}=0\) has probability 0 by (H).) So

\[ \gamma_n\le K\,c(\eta)\,\gamma_{n-2}+\tfrac{2K}\eta\,\phi_{n-1}\qquad(n\ge2). \tag{2.5b}\]

*Step 3 (end).* Fix \(\eta\in(0,1]\) with \(K\,c(\eta)\le\frac12q_0^\varsigma\). Let \(C=\frac{4K}\eta q_0^{-\varsigma}\) and \(C'=\frac{4K}\eta C\,q_0^{-\varsigma/2}\). As \(\lfloor\frac{n-1}2\rfloor\ge\frac{n-2}2\) and \(\phi_0=\gamma_0=1\), \(\phi_1,\gamma_1\le K\), induction with (2.5a) gives \(\phi_n\le C\,q_0^{\varsigma n/2}\) for all \(n\ge0\), and then induction with (2.5b) gives \(\gamma_n\le C'q_0^{\varsigma n/2}=C'e^{-\beta n}\) for all \(n\ge0\).

For \(x=b\) the assertion of the lemma follows from (1.1) and the definition of \(K(\varsigma)\), if \(K_0\ge K\). Let \(x<b\). In (2.3) with \(\Lambda=[a,b]\), \(y=b\) only \(u=x+1\) contributes, and \(G_{\Lambda\setminus\{x\}}(x+1,b;e)=G_{[x+1,b]}(x+1,b;e)\) does not depend on \(V_x\). By Cramer's rule the modulus of this number is \(1/|\det(e-H_{[x+1,b]})|\). We take the average over \(V_x\) and get \(\mathbb E|G_{[a,b]}(x,b;e)|^\varsigma\le K\gamma_{b-x}\). So \(K_0=KC'\) is sufficient. \(\square\)

*Proof of (2.2) for \(D=1\).* By reflection Lemma 2 is also true for \(G_{[a,b]}(x,a;e)\) and \(x-a\) in place of \(G_{[a,b]}(x,b;e)\) and \(b-x\). Let \(\Lambda\subset\mathbb Z\) be finite, \(B=\Lambda\cap\Lambda_L(x)\), \(w\in B\), \(|w-x|=L\), and let \([a,b]\) be the largest interval in \(B\) that contains \(x\). Since \(H_B\) is a direct sum over such intervals, \(G_B(x,w;e)=0\) for \(w\notin[a,b]\), and \(G_B(x,w;e)=G_{[a,b]}(x,w;e)\) for \(w\in[a,b]\); in the second case \(w\in\{a,b\}\). This proves (2.2). \(\square\)

From here on the two parts are treated together: we use only (H) and (2.2), with \(\varsigma=\frac\alpha2\le\frac12\).

**2.4 The exceptional energies of a box.** Let \(\Lambda\) be finite, \(x\in\Lambda\), \(L\in\mathbb N\), \(B=\Lambda\cap\Lambda_L(x)\), \(N_L=(2L+1)^D\), and let

\[ \mathsf S_B=\bigl\{e\in\mathbb R:\ e\in\sigma(H_B),\ \text{or}\ |G_B(x,w;e)|>e^{-\beta L/12}\text{ for some }w\in B\text{ with }|w-x|=L\bigr\} . \]

This set depends only on \((V_z)_{z\in B}\). (The events whose probabilities are estimated in Sections 1 to 3, and the one in (LOC'), are semialgebraic sets in the space of finitely many variables \(V_z\), by the theorem of Tarski and Seidenberg; so they are measurable.) The set \(\mathsf S_B\) has the following properties.

(i) *If \(\varphi\) is an eigenvector of \(H_\Lambda\) for \(e\) and \(e\notin\mathsf S_B\), then \(|\varphi(x)|\le2DN_L\,e^{-\beta L/12}\).* Indeed \((H_B-e)(\varphi|_B)=-(\Delta(\varphi1_{\Lambda\setminus B}))|_B\), so \(\varphi(x)=-\sum G_B(x,w;e)\,\varphi(w')\), where the sum is over the pairs \(w\in B\), \(w'\in\Lambda\setminus B\), \(w\sim w'\). For such a pair \(|w-x|=L\). There are at most \(2DN_L\) pairs, and \(|\varphi(w')|\le1\).

(ii) *\(\mathsf S_B\) is a union of at most \(2N_L^2\) intervals (points are intervals, too).* By Cramer's rule \(G_B(x,w;e)=P_w(e)/P(e)\) with \(P(e)=\det(H_B-e)\) and a polynomial \(P_w\) of degree at most \(|B|-1\). So for each \(w\) the set \(\{e:|G_B(x,w;e)|>e^{-\beta L/12}\}\) is contained in \(\{P_w^2-e^{-\beta L/6}P^2>0\}\), and the two sets differ only by points of \(\sigma(H_B)\subset\mathsf S_B\). The polynomial \(P_w^2-e^{-\beta L/6}P^2\) has degree \(2|B|\) and a negative leading coefficient; so it is positive on at most \(|B|\) intervals. Hence \(\mathsf S_B\) is a union of at most \(|B|^2+|B|\le2N_L^2\) intervals.

(iii) *With \(C_3=4De^{\beta/12}\), every \(e\in\mathsf S_B\) satisfies \(\operatorname{dist}(e,\sigma(H_B))<C_3\).* This is the estimate of Combes and Thomas: let \(\eta=\frac\beta{12}\), and let \(\mathsf M\) be the multiplication with \(e^{\eta|w-x|}\). Then \(\mathsf MH_B\mathsf M^{-1}=H_B+\mathsf R\), and the entries of \(\mathsf R\) are \(e^{\eta(|w-x|-|w'-x|)}-1\) for \(w\sim w'\) and \(0\) otherwise; so \(\|\mathsf R\|\le2D(e^\eta-1)\le\frac{C_3}2\). If \(\operatorname{dist}(e,\sigma(H_B))\ge C_3\), then \(\|(H_B+\mathsf R-e)^{-1}\|\le\frac2{C_3}\le1\), and so \(|G_B(w,x;e)|=e^{-\eta|w-x|}|\langle\delta_w,(H_B+\mathsf R-e)^{-1}\delta_x\rangle|\le e^{-\beta L/12}\) for \(|w-x|=L\).

**2.5 Two boxes.** Let \(x,y\in\Lambda\), \(|x-y|\ge3\), \(L=\lfloor\frac{|x-y|-1}2\rfloor\ge1\), \(B=\Lambda\cap\Lambda_L(x)\), \(B'=\Lambda\cap\Lambda_L(y)\). These sets are disjoint. By (i), and because the values of a normalised vector are at most 1 in modulus,

\[ \text{if there is an eigenvector }\varphi\text{ of }H_\Lambda\text{ with }|\varphi(x)\varphi(y)|>2DN_Le^{-\beta L/12},\ \text{then}\ \mathsf S_B\cap\mathsf S_{B'}\ne\emptyset . \tag{2.6}\]

*Claim.* \(\mathbb P(\mathsf S_B\cap\mathsf S_{B'}\cap[j,j+1]\ne\emptyset)\le\delta_L:=C_4N_L^3\,e^{-\alpha\beta L/16}\) *for every \(j\in\mathbb Z\), with \(C_4=5K_0+44C_1\).*

*Proof.* Let \(\kappa_L=e^{-\beta L/4}\). By Fubini's theorem, Chebyshev's inequality and (2.2)

\[ \mathbb E\bigl|\mathsf S_B\cap[j,j+1]\bigr|\le\sum_{|w-x|=L}\int_j^{j+1}\mathbb P\bigl(|G_B(x,w;e)|>e^{-\beta L/12}\bigr)de\le N_LK_0e^{-\beta L}e^{\beta L/24} . \]

So with probability at least \(1-N_LK_0e^{-\frac{17}{24}\beta L}\) the set \(\mathsf S_B\cap[j,j+1]\) has measure at most \(\kappa_L\), and by (ii) it is a union of at most \(2N_L^2\) intervals of length at most \(\kappa_L\). Fix such values of \((V_z)_{z\in B}\), let \(J\) be one of these intervals and \(e_0\) its centre. The variables in \(B'\) are independent of \(J\). Suppose that

\[ \operatorname{dist}(e_0,\sigma(H_{B'}))>2\kappa_L^{1/4}\quad\text{and}\quad|G_{B'}(y,w;e_0)|\le\tfrac12e^{-\beta L/12}\ \text{for all }w\in B'\text{ with }|w-y|=L . \tag{2.7}\]

For \(e\in J\) we have \(|e-e_0|\le\kappa_L\le\kappa_L^{1/4}\), so \(\operatorname{dist}(e,\sigma(H_{B'}))\ge\kappa_L^{1/4}\), and by the resolvent identity

\[ |G_{B'}(y,w;e)-G_{B'}(y,w;e_0)|\le\frac{|e-e_0|}{\kappa_L^{1/4}\cdot2\kappa_L^{1/4}}\le\tfrac12\kappa_L^{1/2}=\tfrac12e^{-\beta L/8}\le\tfrac12e^{-\beta L/12} . \]

So \(e\notin\mathsf S_{B'}\), and \(J\cap\mathsf S_{B'}=\emptyset\). By (1.3) and (2.2) the probability that (2.7) fails is at most

\[ 11C_1N_L\,2^\alpha\kappa_L^{\alpha/4}+N_L\cdot2^{\varsigma}e^{\varsigma\beta L/12}K_0e^{-\beta L}\le22C_1N_Le^{-\alpha\beta L/16}+2K_0N_Le^{-\frac{23}{24}\beta L} . \]

Multiply by the number \(2N_L^2\) of the intervals \(J\) and add the probability from the first step. The sum is at most \((K_0+44C_1+4K_0)\,N_L^3e^{-\alpha\beta L/16}\). \(\square\)

**2.6 All energies.** Let \(h_j=\mathbb P(\mathsf S_B\cap[j,j+1]\ne\emptyset)\), \(h_j'=\mathbb P(\mathsf S_{B'}\cap[j,j+1]\ne\emptyset)\). By (iii) every \(e\in\mathsf S_B\) lies in one of the at most \(N_L\) intervals \((E-C_3,E+C_3)\), \(E\in\sigma(H_B)\), and each of them meets at most \(2C_3+2\) of the intervals \([j,j+1]\), \(j\in\mathbb Z\). So \(\sum_jh_j\le(2C_3+2)N_L\), and the same is true for \(h_j'\). By independence and the claim in 2.5

\[ \mathbb P(\mathsf S_B\cap\mathsf S_{B'}\ne\emptyset)\le\sum_{j\in\mathbb Z}\min\{h_jh_j',\delta_L\}\le\delta_L^{1/2}\sum_j(h_jh_j')^{1/2}\le\delta_L^{1/2}\sum_j\tfrac12(h_j+h_j')\le(2C_3+2)N_L\,\delta_L^{1/2} . \tag{2.8}\]

With (2.6): for \(|x-y|\ge3\) the probability that some eigenvector of \(H_\Lambda\) satisfies \(|\varphi(x)\varphi(y)|>2DN_Le^{-\beta L/12}\) is at most \((2C_3+2)\,C_4^{1/2}N_L^{5/2}e^{-\alpha\beta L/32}\). Here \(L\ge\frac{|x-y|}2-1\) and \(N_L\le|x-y|^D\). Let \(g=\min\{1,\frac{\alpha\beta}{70}\}\). As \(\frac\beta{24}>g\) and \(\frac{\alpha\beta}{64}>g\), there is \(d_*\), which depends only on \(D,\alpha,\beta,K_0,C_1\), such that for \(|x-y|\ge d_*\) the bound \(2DN_Le^{-\beta L/12}\) is at most \(e^{-g|x-y|}\) and the probability is at most \(e^{-g|x-y|}\). For \(|x-y|<d_*\) the assertion of (LOC') is trivial if \(C_{\rm loc}\ge e^{gd_*}\). This proves (LOC') for all finite sets \(\Lambda\), without the factor \(|\Lambda|^2\), and so Proposition 1. No moment of \(\varrho\) was used. \(\square\)

## 3. Small denominators: proof of Proposition 3

The proof is that of [G, Section 4]. The density of \(\varrho\) and the bound for \(|V_x|\) are used there in the conditions (E1), (E2), (E3), in the constants \(\mathcal L,L_1,D_0\) and in the last step. These places are changed here, and the localization hypothesis of [G] is replaced by (LOC') in (E4) and (E5). The two deterministic lemmas [G, Lemma 2] and [G, Lemma 5] are used as they stand, only with \(B_N\) in place of \(B\) in \(L_1\) and \(D_0\).

**3.1 Polynomials.** (H) is used with the constant \(C_1\).

**Lemma 3.** *Let \(I\) be a bounded interval of positive length.* (a) *Let \(P\not\equiv0\) be a real polynomial of degree at most \(q\), \(q\ge1\), and \(s>0\). Then \(\varrho(\{v\in I:|P(v)|\le s\})\le q\,C_1(6|I|)^\alpha\,(s/\sup_I|P|)^{\alpha/q}\).*

(b) *Let \(P\) be a real polynomial in \(n_0\) variables, of degree at most 2 in each variable, let \(v^*\in I^{n_0}\) and \(|P(v^*)|\ge a>0\), and let \(v_1,\dots,v_{n_0}\) be independent with the distribution \(\varrho\). Then for \(0<s\le a\)*

\[ \mathbb P\bigl(v\in I^{n_0},\ |P(v)|\le s\bigr)\le2n_0C_1(6|I|)^\alpha\,(s/a)^{\alpha/(2n_0)} . \]

*Proof.* (a) If \(P\) is constant, the left-hand side is \(0\) for \(s<|P|\), and for \(s\ge|P|\) the set is contained in \(I\) and \(\varrho(I)\le C_1|I|^\alpha\). Otherwise \(s^2-P^2\) has an even degree, at most \(2q\), and a negative leading coefficient. So \(\{v\in I:|P(v)|\le s\}\) is a union of at most \(q\) intervals. By [G, Lemma 1(a)] (an inequality of Remez type) the total length of this set is at most \(6|I|(s/\sup_I|P|)^{1/q}\). Now use (H) for each of the intervals.

(b) Let \(\vartheta=(s/a)^{1/n_0}\) and \(P_i(v_1,\dots,v_i)=P(v_1,\dots,v_i,v^*_{i+1},\dots,v^*_{n_0})\). If \(|P_{i-1}(v_1,\dots,v_{i-1})|\ge a\vartheta^{i-1}\), then \(v\mapsto P_i(v_1,\dots,v_{i-1},v)\) has degree at most 2 and modulus at least \(a\vartheta^{i-1}\) at \(v_i^*\in I\). By (a) the conditional probability that \(v_i\in I\) and \(|P_i|\le a\vartheta^i\) is at most \(2C_1(6|I|)^\alpha\vartheta^{\alpha/2}\). Sum over \(i=1,\dots,n_0\). If none of these events occurs and \(v\in I^{n_0}\), then \(|P(v)|>a\vartheta^{n_0}=s\). \(\square\)

**3.2 Parameters.** Let \(A\ge1\), \(m\ge2\), \(R\) be as in Proposition 3. We may take \(b=0\). Let \(\Lambda=\Lambda_R(0)\), \(N=|\Lambda|=(2R+1)^D\), and

\[ B_N=N^{a_0},\quad\gamma=N^{-a_1},\quad\sigma=N^{-a_2},\quad\sigma_1=\frac\sigma{2\sqrt m},\quad\eta=N^{-a_3m^2},\quad d=\lceil a_4m^2\log N\rceil,\quad\kappa\le\exp\bigl(-a_5m^2(\log N)^2\bigr). \tag{3.1}\]

If the support of \(\varrho\) is contained in \([-B,B]\), \(B\ge1\), we take instead \(B_N=B\), \(a_0=0\), and only \(\kappa\le N^{-a_5m^2}\). The numbers \(a_0,\dots,a_5\) are chosen in this order; each of them depends only on \(A,D,\varrho,C_{\rm loc},g\) and on the previous ones, not on \(m\) and \(R\). At the end \(C_*\) is taken large with respect to all of them. Since \(R\ge C_*m^2\log R\), we have \(m\le R^{1/2}\le N^{1/2}\), \(R\le N\le R^{2D}\), \(R\ge8d+6\), and "for large \(N\)" is no restriction. \(C\) denotes constants that depend only on the same quantities as \(a_5\).

Let \(\Lambda^0=\{z\in\Lambda:\Lambda_{d+1}(z)\subset\Lambda\}\). For \(z\in\Lambda^0\) let \(Y_z=\{y:y\sim z\}\), \(\mathcal B_z=\Lambda_d(z)\), \(\mathcal B_z'=\mathcal B_z\setminus\{z\}\), \(\mathcal B_z''=\mathcal B_z'\setminus Y_z\), \(\Gamma_z=\sum_{y\in Y_z}\delta_y\) and \(\Phi_z(E)=E-\langle\Gamma_z,(E-H_{\mathcal B_z'})^{-1}\Gamma_z\rangle\). For a finite set \(\Lambda_1\) with orthonormal eigenvectors \(\varphi_i\) let \(Q_{\Lambda_1}(x,y)=\sum_i|\varphi_i(x)\varphi_i(y)|\). Let \(\mathcal A\) be the event that the following is true for all \(z\in\Lambda^0\):

- (E0) \(|V_x|\le B_N\) for all \(x\in\Lambda\);
- (E1) any two eigenvalues of \(H_\Lambda\) have distance at least \(\gamma\), and the same holds for \(H_{\Lambda\setminus\{z\}}\);
- (E2) \(\sigma(H_{\Lambda\setminus\mathcal B_z})\) has distance at least \(\gamma\) from \(\sigma(H_{\mathcal B_z'})\) and from \(\sigma(H_{\mathcal B_z''})\);
- (E3) \(|\Phi_z(E)-\Phi_z(E')|\ge2\sigma\) for all \(E,E'\in\sigma(H_{\Lambda\setminus\mathcal B_z})\) with \(|E-E'|\ge\gamma/2\);
- (E4) \(|\varphi_i(x)|\le\eta\) for all eigenvectors \(\varphi_i\) of \(H_\Lambda\) with centre \(x_i\) and all \(x\in\Lambda\) with \(|x-x_i|\ge d\);
- (E5) \(Q_{\mathcal B_z'}(y,w)\le\eta\) for all \(y\in Y_z\) and all \(w\) with \(|w-z|=d\).

(E1) to (E5) are the conditions in [G, Section 4.3].

**Lemma 4.** *One can choose \(a_0,a_1,a_2\) and, for every choice of \(a_3\), \(a_4\) depending on \(a_3\), such that \(\mathbb P(\mathcal A^c)\le N^{-A-1}\) for large \(N\).*

*Proof.* *(E0)* fails with probability at most \(N\cdot N^{-a_0\zeta}\int|v|^\zeta d\varrho\le CN^{-A-2}\), if \(a_0=(A+3)/\zeta\). *(E1)* fails with probability at most \((N+1)\,6C_1N^2\gamma^\alpha\) by (1.3). By (1.4) *(E2)* fails with probability at most \(N\cdot2\cdot11C_1N^2\gamma^\alpha\). Both numbers are at most \(CN^{-A-2}\), if \(a_1=(A+5)/\alpha\).

*(E4), (E5).* By (LOC'), outside an event of probability at most \(N^2\cdot C_{\rm loc}N^2e^{-gd}\) we have \(|\varphi_i(x)\varphi_i(y)|\le e^{-gd}\) for all \(i\) and all \(x,y\in\Lambda\) with \(|x-y|\ge d\). With \(y=x_i\) and \(|\varphi_i(x_i)|\ge N^{-1/2}\) this gives \(|\varphi_i(x)|\le N^{1/2}e^{-gd}\le N^{1/2-ga_4m^2}\). For (E5) note that \(\mathcal B_z'\) is a punctured box and that \(|y-w|\ge d-1\). So \(Q_{\mathcal B_z'}(y,w)\le Ne^{-g(d-1)}\) for all these \(z,y,w\), outside an event of probability at most \(2DN^2\cdot C_{\rm loc}N^2e^{-g(d-1)}\). If \(a_4=(a_3+A+8)/g\), then both bounds are at most \(\eta\) and both probabilities at most \(CN^{-A-2}\) for large \(N\).

*(E3).* Fix \(z\) and all variables except \((V_y)_{y\in Y_z}\) and \(V_z\), such that \(|V_x|\le B_N\) for the fixed variables and that the second part of (E2) holds, and let \(E,E'\in\sigma(H_{\Lambda\setminus\mathcal B_z})\) with \(|E-E'|\ge\gamma/2\). These are fixed numbers with \(|E|,|E'|\le B_N+2D\). Let \(\mathsf T:\ell^2(Y_z)\to\ell^2(\mathcal B_z'')\) be the corresponding block of \(\Delta\), \(\|\mathsf T\|\le2D\), and \(\Sigma(E)=\mathsf T^{t}(E-H_{\mathcal B_z''})^{-1}\mathsf T\), a real symmetric matrix of size \(2D\) with \(\|\Sigma(E)\|\le4D^2/\gamma\), which does not depend on \(V_Y:=\operatorname{diag}(V_y)_{y\in Y_z}\). As no two points of \(Y_z\) are neighbours, the Schur complement formula gives

\[ \bigl\langle\Gamma_z,(E-H_{\mathcal B_z'})^{-1}\Gamma_z\bigr\rangle=\frac{\mathcal P_E}{\mathcal D_E},\quad\mathcal D_E=\det(E-V_Y-\Sigma(E)),\quad\mathcal P_E=\langle\Gamma_z,\operatorname{adj}(E-V_Y-\Sigma(E))\Gamma_z\rangle . \]

\(\mathcal D_E\) and \(\mathcal P_E\) are polynomials in the \(2D\) variables \(V_y\), of degree at most 1 in each of them. So

\[ \mathcal N:=\mathcal D_E\mathcal D_{E'}\bigl(\Phi_z(E)-\Phi_z(E')\bigr)=(E-E')\mathcal D_E\mathcal D_{E'}-\mathcal P_E\mathcal D_{E'}+\mathcal P_{E'}\mathcal D_E \]

is a polynomial of degree at most 2 in each of these variables. Let \(\mathcal L=\max\{32D/\gamma,\,2(B_N+2D+4D^2/\gamma)\}\le CN^{a_0+a_1}\). At the point \(V_y=\mathcal L\) for all \(y\in Y_z\) all eigenvalues of \(E-V_Y-\Sigma(E)\) are at most \(-\frac{\mathcal L}2\). So \(|\mathcal D_E|,|\mathcal D_{E'}|\ge(\mathcal L/2)^{2D}\ge1\), \(|\mathcal P_E/\mathcal D_E|,|\mathcal P_{E'}/\mathcal D_{E'}|\le4D/\mathcal L\), and \(|\mathcal N|\ge\frac\gamma2-\frac{8D}{\mathcal L}\ge\frac\gamma4\) there. On the other hand, for \(|V_y|\le B_N\), \(y\in Y_z\), we have \(\|E-V_Y-\Sigma(E)\|\le\mathcal L\), so \(|\mathcal D_E|,|\mathcal D_{E'}|\le\mathcal L^{2D}\). Hence \(|\Phi_z(E)-\Phi_z(E')|<2\sigma\) implies \(|\mathcal N|\le2\sigma\mathcal L^{4D}\). By Lemma 3(b) with \(n_0=2D\), \(I=[-\mathcal L,\mathcal L]\), \(a=\gamma/4\), the conditional probability that this happens and that \(|V_y|\le B_N\) for all \(y\in Y_z\) is at most

\[ 4DC_1(12\mathcal L)^\alpha\bigl(8\sigma\mathcal L^{4D}/\gamma\bigr)^{\alpha/(4D)}\le C\mathcal L^2\gamma^{-1}\sigma^{\alpha/(4D)}\le CN^{2a_0+3a_1}\,\sigma^{\alpha/(4D)}, \]

provided \(2\sigma\mathcal L^{4D}\le\frac\gamma4\). There are at most \(N\) points \(z\) and \(N^2\) pairs \(E,E'\). With \(a_2=4D(A+5+2a_0+3a_1)/\alpha\) the condition holds for large \(N\), and the probability that (E0) and (E2) hold and (E3) fails is at most \(CN^{3+2a_0+3a_1}\sigma^{\alpha/(4D)}=CN^{-A-2}\). Adding up, \(\mathbb P(\mathcal A^c)\le CN^{-A-2}\le N^{-A-1}\) for large \(N\). \(\square\)

**3.3 The deterministic part.** For \(z\in\Lambda^0\) let \(H'=H_{\Lambda\setminus\{z\}}\), with eigenvalues \(\lambda_l\), numbered in increasing order, and eigenvectors \(\psi_l\), \(c_l=\langle\Gamma_z,\psi_l\rangle^2\), so \(\sum_lc_l\le2D\), and

\[ v_j=\lambda_j-\sum_{l\ne j}\frac{c_l}{\lambda_j-\lambda_l},\qquad|v_j|\le L_1:=B_N+2D+\frac{2D}\gamma, \]

if (E0) and (E1) hold. In [G, Lemma 2] a function \(e_j(v)\) is defined for \(|v-v_j|\ge\sigma_1\), if \(c_j\le\sigma_1^2\gamma^2/(40D)\) and all other eigenvalues of \(H'\) have distance at least \(\gamma\) from \(\lambda_j\); it satisfies

\[ \Bigl|e_j(v)-\frac{c_j}{v_j-v}\Bigr|\le\frac{9D\,c_j^2}{\gamma^2|v-v_j|^3} \tag{3.2}\]

and depends only on \(v\) and on \((V_y)_{y\ne z}\).

**Lemma 5 ([G, Lemma 5]).** *For every sufficiently large \(a_3\) (the bound depends on \(D,a_1,a_2\)) and all large \(N\) the following holds. Let \(V\in\mathcal A\), let \(0<|k|_1\le m\), \(S=\operatorname{supp}k\), and \(|x_i|\le R/2\) for all \(i\in S\). Then there are \(z\in\Lambda^0\), an injective map \(i\mapsto j(i)\) from \(S\) to the indices of the eigenvalues of \(H'=H_{\Lambda\setminus\{z\}}\), and \(i_1\in S\), such that, with \(\vartheta:=12D\eta/\gamma\) and \(D_0:=2B_N+4D\),*

- (a) \(c_{j(i)}\le\vartheta^2\le\sigma_1^2\gamma^2/(40D)\), \(|V_z-v_{j(i)}|\ge\sigma_1\) *and* \(E_i=\lambda_{j(i)}+e_{j(i)}(V_z)\) *for all \(i\in S\);*
- (b) \(|v_{j(i)}-v_{j(i')}|\ge\sigma\) *for \(i\neq i'\) in \(S\);*
- (c) \(c_{j(i_1)}\ge\xi:=\sigma_1^2D_0^{-6d}/(2N)\).

The proof in [G, Section 4.4] uses only (E1) to (E5), \(R\ge8d+6\), the inequality \(\sigma_1\le\frac\gamma8\), which holds for large \(N\) because \(a_2>a_1\), the inequality \(C(D)N^{1/2}\eta\le\sigma_1^2\gamma^4\), which holds for large \(N\) if \(a_3\) is large, and the bound \(|E_i|+|V_y|+2D-1\le D_0\) for \(y\in\Lambda\), which follows here from (E0). \(\square\)

**3.4 End of the proof.** Let \(V\in\mathcal A\), and suppose that there is \(k\) with \(0<|k|_1\le m\), \(|x_i|\le R/2\) for \(i\in S=\operatorname{supp}k\), and \(|\sum_ik_iE_i|\le\kappa\). Take \(z\) and \(i\mapsto j(i)\) from Lemma 5, and let \(k'_{j(i)}=k_i\), and \(k'_j=0\) for \(j\notin J:=j(S)\). Then \(0<|k'|_1\le m\), and the following two statements are true.

(i) \((V_y)_{y\ne z}\) has the property: \(|V_y|\le B_N\) for \(y\in\Lambda\setminus\{z\}\), all gaps of \(H'\) are at least \(\gamma\), \(c_j\le\vartheta^2\) for \(j\in J\), \(c_*:=\max_{j\in J}c_j\ge\xi\), and \(|v_i-v_j|\ge\sigma\) for \(i\ne j\) in \(J\).

(ii) \(V_z\) lies in the set \(\mathcal E\) of all \(v\in[-B_N,B_N]\) with \(|v-v_j|\ge\sigma_1\) for all \(j\in J\) and \(|F(v)|\le\kappa\), where \(F(v)=\sum_{j\in J}k_j'(\lambda_j+e_j(v))\).

So the assertion of Proposition 3 can fail only on \(\mathcal A^c\) and on the union of the events \(F_{z,k'}\) defined by (i) and (ii), over all \(z\in\Lambda^0\) and all \(k'\in\mathbb Z^{N-1}\) with \(0<|k'|_1\le m\), \(J=\operatorname{supp}k'\). We fix \(z\), \(k'\) and \((V_y)_{y\ne z}\) with (i), and estimate \(\varrho(\mathcal E)\). Let \(q=|J|\le m\), \(a_0'=\sum_{j\in J}k_j'\lambda_j\), \(\mathsf r(v)=\sum_{j\in J}\frac{k'_jc_j}{v_j-v}\), \(P(v)=(a_0'+\mathsf r(v))\prod_{j\in J}(v_j-v)\), a polynomial of degree at most \(q\). By (3.2), \(|F-a_0'-\mathsf r|\le9mDc_*^2\gamma^{-2}\sigma_1^{-3}\) on \(\mathcal E\). As \(|v|,|v_j|\le L_1\), for \(v\in\mathcal E\)

\[ |P(v)|\le\Bigl(\kappa+\frac{9mDc_*^2}{\gamma^2\sigma_1^3}\Bigr)(2L_1)^q=\frac{c_*}{2\sigma_1}\,\omega\,(2L_1)^q,\qquad\omega=\frac{2\sigma_1\kappa}{c_*}+\frac{18mD\,c_*}{\gamma^2\sigma_1^2} . \]

Let \(c_{j_0}=c_*\) and \(v_\pm=v_{j_0}\pm\sigma_1\). For \(j\in J\), \(j\ne j_0\), let \(b_j=v_j-v_{j_0}\); then \(|b_j|\ge\sigma\ge2\sigma_1\), and

\[ \mathsf r(v_-)-\mathsf r(v_+)=\frac{2k'_{j_0}c_*}{\sigma_1}-\sum_{j\ne j_0}k'_jc_j\frac{2\sigma_1}{b_j^2-\sigma_1^2},\qquad\Bigl|\sum_{j\ne j_0}\dots\Bigr|\le mc_*\cdot\frac{8\sigma_1}{3\sigma^2}=\frac{2c_*}{3\sigma_1}, \]

because \(\sigma^2=4m\sigma_1^2\). So \(|a_0'+\mathsf r|\ge\frac{c_*}{2\sigma_1}\) at one of the two points \(v_\pm\), and there \(|P|\ge\frac{c_*}{2\sigma_1}\sigma_1^q\), because \(|v_j-v_\pm|\ge\sigma_1\) for all \(j\in J\). With \(I=[-L_1-1,L_1+1]\), \(|I|\le4L_1\), Lemma 3(a) gives, if \(\omega\le1\),

\[ \varrho(\mathcal E)\le q\,C_1(24L_1)^\alpha\Bigl(\frac{(2L_1)^q\,\omega}{\sigma_1^q}\Bigr)^{\alpha/q}\le m\,C_1\Bigl(\frac{48L_1^2}{\sigma_1}\Bigr)^\alpha\omega^{\alpha/m} . \]

Since \(\xi\le c_*\le\vartheta^2\), \(\omega\le\omega_0:=\frac{2\sigma_1\kappa}\xi+\frac{18mD\,\vartheta^2}{\gamma^2\sigma_1^2}\). There are at most \(N\) points \(z\) and at most \((2N-1)^m\le N^{2m}\) vectors \(k'\) (each is a sum of \(m\) vectors from \(\{0,\pm\delta_1,\dots,\pm\delta_{N-1}\}\)). With \(m\le N\), \(L_1\le CN^{a_0+a_1}\) and \(\sigma_1^{-1}=2\sqrt m\,N^{a_2}\le2N^{a_2+1}\) we get, if \(\omega_0\le1\),

\[ \mathbb P\bigl(\text{the assertion of Proposition 3 fails}\bigr)\le\mathbb P(\mathcal A^c)+C\,N^{2m+3+2a_0+2a_1+a_2}\,\omega_0^{\alpha/m} . \]

Let \(\mathsf b=A+5+2a_0+2a_1+a_2\). If \(\omega_0\le N^{-(2+\mathsf b)m^2/\alpha}\), then \(\omega_0^{\alpha/m}\le N^{-(2+\mathsf b)m}\le N^{-2m-\mathsf b}\), and the last term is at most \(CN^{-A-2}\). This condition holds for large \(N\):

- \(\dfrac{18mD\,\vartheta^2}{\gamma^2\sigma_1^2}\le Cm^2N^{4a_1+2a_2}\eta^2\le CN^{4a_1+2a_2+1-2a_3m^2}\le\frac12N^{-(2+\mathsf b)m^2/\alpha}\), if \(a_3\) is large (this and the condition in Lemma 5 are the two conditions on \(a_3\));
- \(\dfrac{2\sigma_1\kappa}\xi=\dfrac{4N\,D_0^{6d}\kappa}{\sigma_1}\le CN^{a_2+2}D_0^{6d}\,\kappa\), and \(\log D_0^{6d}\le6(a_4m^2\log N+1)(a_0\log N+C)\le Cm^2(\log N)^2\). So this is at most \(\frac12N^{-(2+\mathsf b)m^2/\alpha}\), if \(a_5\) in (3.1) is large. If the support is compact, \(D_0\) is a constant, \(D_0^{6d}\le N^{Cm^2}\), and \(\kappa\le N^{-a_5m^2}\) is sufficient.

So for large \(N\) the assertion fails with probability at most \(N^{-A-1}+CN^{-A-2}\le N^{-A}\le R^{-A}\). Since \(\log N\le2D\log R\), the conditions on \(\kappa\) in Proposition 3 imply those in (3.1), if \(C_*\) is large. \(\square\)

## 4. The maximum: proof of Theorem 1

We use [G, Sections 5 to 7]. There the potential enters only through the following facts, and we show that they are still true. Let \(p\ge1\), \(L=\log\frac1\mu\), and let \(C_*\) be the constant of Proposition 3 for \(A=5D\). In place of [G, (7.1)] let

\[ \begin{gathered} K=\Bigl\lfloor\frac{c_0L^{1/2}}{\log L}\Bigr\rfloor,\quad m=2pK+2,\quad\kappa=\mu^{1/4},\quad\theta=\mu^{K\lceil\log L\rceil},\quad r=\Bigl\lceil\frac2g\log\frac1\theta\Bigr\rceil,\\ R=8(K+1)r,\quad\gamma_0=R^{-10D/\alpha},\quad\ell=40R\lceil L^2\rceil,\quad T=\tfrac18\mu^{-K/4},\qquad c_0^2=\min\Bigl\{\frac1{256p^2C_*},\frac g{200}\Bigr\} . \end{gathered} \tag{4.1}\]

If the support of \(\varrho\) is compact, we take \(K=\lfloor c_0(L/\log L)^{1/2}\rfloor\) as in [G]. In both cases \(K\to\infty\) as \(\mu\to0\), \(K\) does not decrease if \(\mu\) decreases, and \(K^2\lceil\log L\rceil\le(1+o(1))c_0^2L\). So for small \(\mu\)

\[ \tfrac L4\le R\le\tfrac1{10}L^2,\qquad\log R\le2\log L,\qquad\frac\ell8+2r+R+2\le L^4,\qquad C_*m^2(\log R)^2\le64\,C_*p^2K^2(\log L)^2\le\tfrac L4, \tag{4.2}\]

where the last one holds for the first choice of \(K\); for compact support \(C_*m^2\log R\le\frac L4\), as in [G, (7.2)].

*Good points.* A point \(b\) is *good* if (G1) any two eigenvalues of \(H_{\Lambda_R(b)}\) have distance at least \(\gamma_0\), and (G2) \(|\sum_ik_iE_i|\ge\kappa\) for all \(k\) with \(0<|k|_1\le m\) and \(|x_i-b|\le\frac R2\) on \(\operatorname{supp}k\). By (1.3), (G1) fails with probability at most \(6C_1(2R+1)^{2D}R^{-10D}\le R^{-5D}\). By (4.2), \(\kappa=e^{-L/4}\le\exp(-C_*m^2(\log R)^2)\) and \(R\ge\frac L4\ge C_*m^2\log R\) (for compact support \(\kappa\le R^{-C_*m^2}\)), so (G2) fails with probability at most \(R^{-5D}\) by Proposition 3. Hence \(p_0=\mathbb P(b\text{ is bad})\le2R^{-5D}\). This is [G, Lemma 9(i)], and [G, Lemma 9(ii)] follows from it as in [G].

*Localized boxes.* A box \(\Lambda\) with \(n\) points is *localized* if \(|\varphi_i(x)|\le\theta\) for all \(i\) and all \(x\in\Lambda\) with \(|x-x_i|\ge r\). By (LOC'), outside an event of probability at most \(C_{\rm loc}n^4e^{-gr}\le C_{\rm loc}n^4\theta^2\) we have \(|\varphi_i(x)\varphi_i(y)|\le e^{-gr}\le\theta^2\) for all \(i\) and all \(x,y\in\Lambda\) with \(|x-y|\ge r\), so \(|\varphi_i(x)|\le n^{1/2}\theta^2\) for \(|x-x_i|\ge r\). So

\[ \mathbb P(\Lambda\text{ is not localized})\le C_{\rm loc}\,n^4\theta^2\qquad\text{if }n^{1/2}\theta\le1 . \tag{4.3}\]

This replaces [G, Lemma 9(iii)].

*The rest of the proof* is that of [G, Theorem A], with these changes.

(1) [G, Lemmas 6, 7, 8] are statements about good points, localized boxes and solutions of (0.1) for a given potential; no bound for \(|V_x|\) and no density is used, and \(\gamma_0,\kappa,\theta\) are arbitrary numbers there. In [G, Lemma 8] the solution is considered in a finite box. For an unbounded potential \(u(x,\cdot)\) is continuously differentiable for every \(x\), and this is sufficient, because the coefficients \(a_i=\sum_{x\in\Lambda}\varphi_i(x)u(x)\) are finite sums.

(2) In the proof of [G, Lemma 10] the inequality \(\gamma_0\ge L^{-20D}\) becomes \(\gamma_0\ge L^{-20D/\alpha}\). It is used only for \(12Dmn\theta\le\min\{\kappa,\gamma_0\}\), which is still true for small \(\mu\), since \(\theta\le\mu^K\) with \(K\ge9\). The other inequalities there are true for small \(\mu\) and both choices of \(K\), since \(K\to\infty\) and \(pK+1\le L\); in the last one \(K\lceil\log L\rceil-\frac K4-\frac1{16}>p+\frac12\) is needed.

(3) In [G, Section 7.2] the scales are \(\mu_j=2^{-j}\), and \(\mathfrak B_j\) is the event that a box \(\Lambda_{\ell_j}(x^*)\), \(|x^*|\le T_j^4\), is not localized, or that a bad point \(y_0\), \(|y_0|\le2T_j^4\), has a cluster of bad points that is not contained in \(\Lambda_{\lfloor\ell_j/8\rfloor}(y_0)\). By (4.3) and [G, Lemma 9(ii)], \(\mathbb P(\mathfrak B_j)\le CT_j^{4D}\bigl(\ell_j^{4D}\theta_j^2+e^{-L_j^2}\bigr)\), where \(\log T_j\le\frac14K_jL_j\le CL_j^{3/2}\), \(\log\frac1{\theta_j}\ge4\lceil\log L_j\rceil\log T_j\) and \(\ell_j\le8L_j^4\). So \(\mathbb P(\mathfrak B_j)\le2^{-j}\) for large \(j\), and by the Borel–Cantelli lemma, for almost every \(V\) and every \(p\), only finitely many \(\mathfrak B_j\) occur. These events do not depend on \(\lambda\) and \(u(0)\).

(4) In [G, Lemma 11] only finite sums over \(x\) are differentiated (the function \(\chi\) has finite support), \(\mathsf M(t)=\max_{|x|\le X}|u(x,t)|^2\) is continuous, and the property "regular" means now that \(H_\Lambda\) has simple spectrum for every finite \(\Lambda\), which is almost surely true by Section 1. The proof does not change. It gives: for almost every \(V\), all \(p,\lambda,u(0)\ne0\) and all \(j\ge j_2(V,p,\lambda,u(0))\)

\[ M(t)\ge\mu_j^2=2^{-2j}\qquad\text{for all }t\in[0,T_j] . \]

*End of the proof.* Let \(t\ge T_{j_2}\), and let \(j\ge j_2\) be the smallest number with \(T_j\ge t\). Then \(\log t\ge\log T_{j-1}\ge c\,K_{j-1}L_{j-1}\ge c'j^{3/2}/\log j\) (the case \(j=j_2\) is even better). If \(j_2\) is large, the right-hand side is at least \(j\), so \(\log j\le\log\log t\) and \(j^{3/2}\le C\log t\,\log\log t\), that is \(j\le C(\log t)^{2/3}(\log\log t)^{2/3}\). For compact support \(\log t\ge c'j^{3/2}(\log j)^{-1/2}\) and \(j\le C(\log t)^{2/3}(\log\log t)^{1/3}\). With \(M(t)\ge2^{-2j}\) this is the assertion for \(t>0\). For \(t<0\) note that \(\bar u(x,-t)\) is also a solution of (0.1).

*Moments of \(t^*\).* Let \(p,\lambda,u(0)\) be fixed. In (4) one can take for \(j_2\) the smallest number such that \(j_2\ge j_1\) and none of the events \(\mathfrak B_j\), \(j\ge j_2\), occurs; here \(j_1\) is the number in [G, Lemma 11], which is not random; we take it so large that the end of the proof above works for every \(j_2\ge j_1\). Let \(t^*=T_{j_2}\). By (3), \(\theta_j^2\le T_j^{-8\lceil\log L_j\rceil}\), \(\ell_j\le8L_j^4\) and \(L_j^2/\log T_j\to\infty\), and so \(\mathbb P(\mathfrak B_j)\le T_j^{-q}\) for every \(q\ge1\) and all \(j\ge j(q,p)\). Since \(2T_j\le T_{j+1}\le T_j^2\) for large \(j\), the computation at the end of [G, Section 7.4] gives \(\mathbb E(t^*)^a<\infty\) for every \(a\ge1\). \(\square\)

## 5. Moments: proof of Theorem 2

In [M] the potential enters only through [M, Proposition 1]. It says that for small \(s\) there are \(K,r,R\in\mathbb N\) and \(\theta,\kappa,\gamma_0\in(0,1]\) with

\[ \kappa=s^{1/4},\quad\gamma_0=n^{-a},\quad\theta=s^{K+2},\quad R\ge(2K+2)r,\quad R\le(\log\tfrac1s)^2,\quad p_0\le R^{-3D/2},\quad K\log\tfrac1s\ge c\,\Theta(s) \tag{5.1}\]

and \(K,R\to\infty\) as \(s\to0\), where \(n=(2R+1)^D\), \(a=4\), \(v_c(s)=e^{-c\Theta(s)}\), and \(p_0\) is the probability that a point \(b\) is not good in the sense of [M, Section 1]: (L) \(|\varphi_i(y)|\le\theta\) for all eigenvectors \(\varphi_i\) of \(H_{\Lambda_R(b)}\) and \(|y-x_i|\ge r\); (G) the eigenvalues have mutual distances at least \(\gamma_0\); (N) \(|\sum_ik_iE_i|\ge\kappa\) for \(0<|k|_1\le m=2pK+2\) and \(|x_i-b|\le(2K+1)r\) on \(\operatorname{supp}k\).

(Here \(a\) is this exponent, as in [M, Section 1]; the letter \(a\) in [M, Section 4.2] is another number. In this section \(v=e^{itV}u\), as in Section 0, while in [M, Section 5] \(v\) is the speed.) *We verify (5.1) with \(a=\frac5\alpha\) and \(\Theta(s)=(\log\frac1s)^{3/2}(\log\log\frac1s)^{-1}\).* Let \(L=\log\frac1s\), let \(C_*\) be the constant of Proposition 3 for \(A=2D\), \(c_0^2=\min\{\frac1{256p^2C_*},\frac g{200}\}\), \(K=\lfloor c_0L^{1/2}/\log L\rfloor\), \(r=\lceil\frac2g\log\frac1\theta\rceil\), \(R=8(K+1)r\). For small \(s\), \(K\ge3\), \(R\le\frac{40}gK^2L\le L^2\), \(R\ge L\), \(\log R\le2\log L\) and \(m\le4pK\). So \(C_*m^2(\log R)^2\le64C_*p^2K^2(\log L)^2\le\frac L4=\log\frac1\kappa\) and \(R\ge C_*m^2\log R\), and (N) holds, even for \(|x_i-b|\le\frac R2\), outside an event of probability at most \(R^{-2D}\). By (1.3), (G) fails with probability at most \(6C_1n^2\gamma_0^\alpha=6C_1n^{-3}\le CR^{-2D}\). By (LOC'), as in (4.3), (L) fails with probability at most \(C_{\rm loc}n^4\theta^2\le R^{-2D}\). Together \(p_0\le CR^{-2D}\le R^{-3D/2}\) for small \(s\). \(\square\)

*The rest of [M] does not change.* [M, Lemma 1] and [M, Lemma 2] use nothing about \(V\) except (L), (G), (N), the independence of the \(V_x\) and the bound for \(p_0\). The exponent \(a\) enters only through \(C_U=4n/\gamma_0=4n^{1+a}\) and through the number \(\delta\) of [M, Lemma 1], which contain the factor \(\gamma_0^{-1}\). In [M, (4.2)] one has now \(\delta\le2n^{1+a}s^{(K+1)/2}+C_2Kn^{\frac32+a}s^{K+2}\), and in [M, (4.6)] and in [M, Section 5] the power \((\log\frac1s)^{13D}\) is replaced by \((\log\frac1s)^{(2a+5)D}\), because \(R\le(\log\frac1s)^2\) and \(A_3C_U\le CR^{(2+a)D}\). So only \(C_0\) changes. For an unbounded potential the identity [M, (4.1)] for \(\frac d{dt}S_F(t)\) and the one for \(\frac d{d\tau}S(\tau)\) in [M, Section 5] are still true: by Section 0 the function \(v(x,t)=e^{itV_x}u(x,t)\) belongs to \(C^1(\mathbb R;\ell^2(\mathbb Z^D))\), and \(|v|=|u|\). So for every bounded weight \(F\) the sum \(\sum_xF(x)|u(x,t)|^2=\langle v,Fv\rangle\) is continuously differentiable in \(t\), and its derivative \(2\,\mathrm{Re}\langle v,F\partial_tv\rangle=\sum_xF(x)\sum_{y\sim x}2\,\mathrm{Im}(\bar u(x)u(y))\) does not contain \(V\). The weights in [M, Section 5] depend also on \(\tau\), but they are bounded and have a bounded and continuous derivative in \(\tau\), uniformly in \(x\). In [M, Section 4.4] the inequality \(\Theta(s_i)\ge\frac13\Theta(s)\) is used for \(\frac12\log\frac1s\le\log\frac1{s_i}\le\log\frac1s\); it is true for the new function \(\Theta\), because \(2^{-3/2}>\frac13\). The trivial bound [M, Section 4.5] and the corollaries [M, Sections 4.6 and 4.7] follow as there. The reduction of a general \(\varepsilon\ne0\) to \(\varepsilon=1\) in [M, Section 1] changes only \(c,s_0,C_0\).

For compact support one can use \(K=\lfloor c_0(L/\log L)^{1/2}\rfloor\) and gets the function \(\Theta\) of [M], case (B). \(\square\)

## 6. Scope and credits

**6.1 What this does and does not settle.** *Settled*, for almost every \(V\), all \(\lambda\) and all data \(u(0)\in\ell^2(\mathbb Z^D)\), \(u(0)\ne0\): for all Hölder continuous distributions with some finite moment, bounded or not, the maximum does not decay as fast as any power of \(t\), in dimension one for every hopping and in dimension \(D\ge2\) for large disorder, \(|\varepsilon|^\alpha C_\varrho<\frac1{32D^2}\) (Theorem 1). Under the same hypotheses, for data with finite second moment and small \(|\lambda|^{1/p}\nu\), the square root \(\mathcal D(t)\) of the second moment grows at most linearly, for all times, with a speed that is smaller than every power of \(|\lambda|^{1/p}\nu\) (Theorem 2). So the restriction to bounded densities with compact support is not necessary in [G, Theorem A and Corollary A] and in [M, Theorems 1 and 2, Corollaries 1 and 2]; [G, Theorem B and Corollary B], on long finite times, are not treated here.

*Not settled:*

- Whether \(M(t)\) stays away from 0, and whether \(\mathcal D(t)=o(t)\) for all data with finite second moment (for \(D=1\) and \(\mathbb E|V_0|=\infty\) this is true, [M, Theorem 3]). The question of Bourgain and Wang quoted in [G, Section 9.2] and the first two points of the list in [M, Section 7.1] stay open also for the potentials treated here, as far as [M, Theorem 3] does not answer them. For data of finite support with large nonlinear energy, conservation of energy keeps \(M(t)\) away from 0 (the argument of [KKFA], see [G, Section 9.2]), if \(V\) is bounded from above and \(\lambda>0\), or bounded from below and \(\lambda<0\). For the Gaussian and the Cauchy distribution this argument gives no bound for all times.
- A question of Albanese and Fröhlich [AF, Remark (3) in the introduction]. For an equation like (0.1) with strong disorder, for example with Gaussian \(V_x\) of large variance, and for data with compact support they name it an open problem to show that the second moment \(\mathcal D(t)^2\) grows less than linearly in \(t\), or at most linearly with a coefficient that tends to 0 rapidly as the disorder increases. Theorem 2 contains a linear bound with a very small slope for \(\mathcal D(t)\), and not for its square. This is weaker.
- Distributions with point masses in dimension \(D\ge2\), for example Bernoulli potentials. The proofs of Propositions 1 and 3 use (H), and Proposition 2 says nothing for large \(N\) if there is a point mass. For \(D=1\) see [E].
- Hölder continuous distributions without any finite moment in dimension \(D\ge2\). Propositions 1 and 2 hold for them; (T) is used only for the bound \(|V_x|\le N^{a_0}\) in a box with \(N\) points, which enters the size of the small denominators in Proposition 3. It seems that a finite moment of sufficiently high order of \(\log(2+|V_0|)\) is enough for a decay that is slower than every power of \(t\), but I have not written this out. In dimension one no moment is needed for the qualitative statements, see [E].
- Small disorder in dimension \(D\ge2\). Theorems 1 and 2 hold whenever (H), (T) and (LOC') are true, but for \(D\ge2\) it is proved here only at large disorder.
- The exponents are those of [G] and [M], up to powers of \(\log\log\); I do not know whether they can be improved. For \(D=1\) and bounded densities with compact support better exponents are proved in [O]; that proof uses the density. (For \(D=1\) and all distributions with (H) see now `NOTE-SHARP-DENOMINATORS.md`.) (For \(D\ge2\) see now `NOTE-HIGHER-DIMENSIONS.md`.)

**6.2 What is due to others.** *Nonlinear part.* The method for the maximum is that of De Roeck, Giacomin, Hannani and Huveneers [DGHH]; for its history and for the credits of the nonlinear part see [G, Section 9.3] and [M, Sections 7.3 and 7.4].

*Localization.* The method of fractional moments is due to Aizenman and Molchanov [AM]. That the Green functions of all finite sets satisfy (2.2) at large disorder, for every Hölder continuous distribution, without a moment condition and with constants that do not depend on the energy, is contained in the theorem of Aizenman, Schenker, Friedrich and Hundertmark [ASFH, Theorem 1.1 and its Corollary; for the a priori bound see Lemmas 2.1 and B.1]. Localization at high disorder for Hölder continuous distributions in \(D\ge2\) is also in [CKM, abstract]. The short proof in 2.2, with (2.3) and without a decoupling lemma, is the one of Schenker [Sch, (3.4)–(3.8)]; for a proof with a decoupling lemma, for bounded densities with compact support, see [Stolz, Section 4]. For the step from the Green function at one energy to all eigenvectors with energies in a bounded interval see [ESS, Theorem 4.2]; there only the bound for the Green functions is used, and nothing else about the common distribution, and by [ESS, Theorem 1.1] a finite moment gives an additional decay in the energy. The proof in 2.4 to 2.6, with two disjoint boxes and the observation that the exceptional energies of a box form a small number of short intervals, is another variant of the well-known arguments of multiscale analysis; for bounded intervals of energies see also [ETV, Proposition 7.1] and [Chu, Theorems 6.1 and 6.2]; that the exceptional energies of a box form a small number of short intervals is [Chu, Theorem 7.1(A)]. That for unbounded potentials the sum over all energies converges, even without a moment, is shown by the elementary inequality (2.8). Localization in dimension one, for every distribution that is not concentrated in one point and has some finite moment, is due to Carmona, Klein and Martinelli; see [E, Section 9.3] for this, for other proofs, and for the origin of (2.4). For intervals and for bounded densities with compact support the bound (2.2) in dimension one, for every hopping and uniformly in the energy, is due to Minami [Min, Appendix] (quoted from [HSS]); another proof, which also passes from the norm of transfer matrices to the Green function by averages over single sites, is in Hamza, Sims and Stolz [HSS, Theorem 4.1]. In 2.3 this passage is carried out for all Hölder continuous distributions. My first version of it needed (T); the present proof of Lemma 2, without a moment, was found by another AI agent of this project, who refereed that version.

*One and two eigenvalues.* Lemma 1 is known, with other constants: the average over one site is the estimate of Combes, Hislop and Klopp for arbitrary distributions, and the second part is the resulting estimate of Wegner type, see [CGK, (2.2), (2.4) and Appendix A] (for \(\alpha<1\) the average over one site is older: it is [CKM, Theorem 6.2], with a factor \(C(1-\alpha)^{-1}\), according to [CGK, text after (2.2)]); the proof given here is the simple one of [CGK, (A.9) to (A.11)]. For Proposition 2 the situation is as follows. For bounded densities, and for Hölder continuous distributions with \(\alpha>\frac12\), lower bounds for the level spacing are known. They follow from an estimate of Minami type for two eigenvalues in a fixed interval and a covering by intervals: Klein and Molchanov [KM, Lemma 2] and Elgart and Klein [EK1, Lemma B.1]. In the same way Combes, Germinet and Klein proved that in the localized regime the multiplicity of the eigenvalues is at most \(1/\alpha\) [CGK, Theorem 3.1]. In dimension one Bourgain [B13, Corollary 2] has an estimate for two eigenvalues in an interval, with the exponent \(1+\alpha\), for every \(\alpha>0\) (for bounded potentials, and for intervals that are not exponentially small in the length of the box), from which a bound for the spacing follows with the same covering. For the uniform distribution on \(n\) equidistant values, \(n\) large, and small hopping see [Imb, Theorem 1.3]. In [EK2, p. 2] the condition \(\alpha>\frac12\) for the level spacing is mentioned as a restriction of a method for the proof of localization, and level spacing is avoided. That for distributions without point masses the eigenvalues are simple (without a rate) was shown by Aizenman and Warzel, for finite sets in [AW1, Lemma B.1] and for the point spectrum on infinite graphs, without any assumption of localization, in [AW2, Theorem B.1]. I have not found Proposition 2 for \(\alpha\le\frac12\) in dimension \(D\ge2\), but it is close to known results: inequality (4.3) in the proof of [CGK, Theorem 2.1] gives the same bound for every distribution, with another constant, if one takes the sum over the covering before the last step of that proof. (This was pointed out to me by another AI agent of this project, who searched the literature for this note, together with a variant of that proof that uses the eigenvalues of \(H_{\Lambda\setminus\{x\}}\).) My first version had \(S_\varrho(2N\delta)\) in place of \(S_\varrho(2\delta)\); two other AI agents of this project, who refereed that version, found independently of each other that the proof becomes better if one adds over all \(x\) instead of choosing one point \(x\). The idea to use the eigenvalues of a minor as candidates that are independent of the remaining randomness is also in the paper of Nguyen, Tao and Vu on random matrices [NTV, Section 4]; there the remaining randomness is that of a whole column and not of one diagonal element.

For the literature on integer combinations of eigenvalues (Proposition 3) see [G, Section 9.3] and, for distributions without a density, [E, Section 9.3].

**6.3 New, as far as I could find:** Theorems 1 and 2 for the distributions treated here, and Proposition 3 for them. For the Gaussian distribution, \(p=1\), every \(D\) and every \(\lambda>0\), Albanese, Fröhlich and Spencer [AF, Theorem NL2], [AFS, Theorem NL2] constructed, for almost every \(V\), infinitely many solutions of (0.1) of the form \(e^{-iEt}w(x)\) with \(w\in\ell^2(\mathbb Z^D)\); for these special solutions \(M(t)\) is constant. For general data I found, apart from the companion notes [E], [R] and [M, Theorem 3], which are about dimension one, only the following on (0.1) with linear hopping for an unbounded random potential or for a singular Hölder continuous distribution. For data of finite support with large nonlinear energy, conservation of energy keeps \(M(t)\) away from 0 for all times, if the potential is bounded from above and \(\lambda>0\), or bounded from below and \(\lambda<0\) (the argument of [KKFA]). For \(D=1\), regular tails \(\sim v^{-a}\) with \(a<1\) and data of finite support, \(\mathcal D(t)\le t^{a+o(1)}\) follows, as far as I can see, from a theorem of Baldwin, see [M, Section 7.3]. For the Gaussian distribution and general data I found nothing else. (For special data see also the invariant tori of Fröhlich, Spencer and Wayne quoted in [M, Section 7.3].) I regard Propositions 1 and 2 as variants of known results; I needed them in exactly this form.

**References.**

- [AF] C. Albanese, J. Fröhlich, *Periodic solutions of some infinite-dimensional Hamiltonian systems associated with non-linear partial difference equations I*, Comm. Math. Phys. 116 (1988) 475–502 (scan at Project Euclid). (0.1)–(0.6), Theorem NL2, Remark (3) on pp. 481–482.
- [AFS] C. Albanese, J. Fröhlich, T. Spencer, *Periodic solutions of some infinite-dimensional Hamiltonian systems associated with non-linear partial difference equations II*, Comm. Math. Phys. 119 (1988) 677–699 (scan at Project Euclid). Theorem NL2.
- [AM] M. Aizenman, S. Molchanov, *Localization at large disorder and at extreme energies: an elementary derivation*, Comm. Math. Phys. 157 (1993) 245–278. Quoted from [Stolz] and [ASFH].
- [ASFH] M. Aizenman, J. H. Schenker, R. M. Friedrich, D. Hundertmark, *Finite-volume fractional-moment criteria for Anderson localization*, arXiv:math-ph/9910022v3 (6 April 2000); Comm. Math. Phys. 224 (2001) 219–253. Theorem 1.1 and its Corollary, Lemmas 2.1 and B.1.
- [AW1] M. Aizenman, S. Warzel, *On the joint distribution of energy levels of random Schrödinger operators*, arXiv:0804.4231v2 (4 November 2008); J. Phys. A 42 (2009) 045201. Lemma B.1.
- [AW2] M. Aizenman, S. Warzel, *Boosted Simon–Wolff spectral criterion and resonant delocalization*, arXiv:1412.3681v2 (8 December 2015); Comm. Pure Appl. Math. 69 (2016) 2195–2218. Theorem B.1.
- [B13] J. Bourgain, *On eigenvalue spacings for the 1-D Anderson model with singular site distribution*, arXiv:1308.4905v1 (22 August 2013); Lecture Notes in Math. 2116 (2014) 71–83. Corollary 2.
- [CGK] J.-M. Combes, F. Germinet, A. Klein, *Generalized eigenvalue-counting estimates for the Anderson model*, arXiv:0804.3202v3 (19 March 2009); J. Stat. Phys. 135 (2009) 201–216. (2.2), (2.4), Theorem 2.1 with (4.3), Theorem 3.1, Appendix A.
- [Chu] V. Chulaevsky, *From fixed-energy MSA to dynamical localization: a continuing quest for elementary proofs*, arXiv:1205.5763v1 (25 May 2012). Theorems 6.1, 6.2 and 7.1. (The paper in J. Stat. Phys. 154 (2014) 1391–1429 has the title *From fixed-energy localization analysis to dynamical localization: an elementary path*; I quote the preprint.)
- [CKM] R. Carmona, A. Klein, F. Martinelli, *Anderson localization for Bernoulli and other singular potentials*, Comm. Math. Phys. 108 (1987) 41–66. Abstract; Theorem 6.2 is quoted from [CGK].
- [DGHH] W. De Roeck, L. Giacomin, A. Hannani, F. Huveneers, *Sub-power law decay of the wave packet maximum in disordered anharmonic chains*, arXiv:2502.02344v1 (4 February 2025); Nonlinearity 39 (2026) 045002.
- [E] RESULT-EVERY-LAW.md, companion note (dimension one, every distribution that is not concentrated in one point).
- [EK1] A. Elgart, A. Klein, *An eigensystem approach to Anderson localization*, arXiv:1509.08521v2 (7 September 2016); J. Funct. Anal. 271 (2016) 3465–3512. Lemma B.1.
- [EK2] A. Elgart, A. Klein, *Eigensystem multiscale analysis for the Anderson model via the Wegner estimate*, arXiv:1910.14430v2 (9 May 2020); Ann. Henri Poincaré 21 (2020) 2301–2326. Introduction, p. 2.
- [ESS] A. Elgart, M. Shamis, S. Sodin, *Localisation for non-monotone Schrödinger operators*, arXiv:1201.2211v4 (15 October 2012); J. Eur. Math. Soc. 16 (2014) 909–924. Theorems 1.1 and 4.2.
- [ETV] A. Elgart, M. Tautenhahn, I. Veselić, *Localization via fractional moments for models on \(\mathbb Z\) with single-site potentials of finite support*, arXiv:0903.0492v3 (17 September 2010); J. Phys. A 43 (2010) 474021. Proposition 7.1.
- [G] RESULT-GENERAL.md, companion note (the maximum in every dimension, bounded densities with compact support).
- [HSS] E. Hamza, R. Sims, G. Stolz, *A note on fractional moments for the one-dimensional continuum Anderson model*, arXiv:0907.4771v1 (27 July 2009); J. Math. Anal. Appl. 365 (2010) 435–446. Theorem 4.1.
- [Imb] J. Z. Imbrie, *Localization and eigenvalue statistics for the lattice Anderson model with discrete disorder*, arXiv:1705.01916v4 (11 May 2021); Rev. Math. Phys. 33 (2021) 2150024. Theorems 1.2 and 1.3.
- [KKFA] G. Kopidakis, S. Komineas, S. Flach, S. Aubry, *Absence of wave packet diffusion in disordered nonlinear systems*, arXiv:0710.2621v1 (13 October 2007); Phys. Rev. Lett. 100 (2008) 084103.
- [KM] A. Klein, S. Molchanov, *Simplicity of eigenvalues in the Anderson model*, arXiv:math-ph/0503061v2 (13 September 2005); J. Stat. Phys. 122 (2006) 95–99. Lemma 2.
- [M] RESULT-SECOND-MOMENT.md, companion note (moments).
- [Min] N. Minami, *Local fluctuation of the spectrum of a multidimensional Anderson tight binding model*, Comm. Math. Phys. 177 (1996) 709–725. Appendix, quoted from [HSS].
- [NTV] H. Nguyen, T. Tao, V. Vu, *Random matrices: tail bounds for gaps between eigenvalues*, arXiv:1504.00396v3 (2 May 2015). Theorem 2.6, Section 4.
- [O] RESULT-ONE-DIMENSION.md, companion note (dimension one, bounded densities with compact support, better exponents).
- [R] RESULT-RARE-REGIONS.md, companion note (dimension one, small hopping and small nonlinear term).
- [Sch] J. Schenker, *How large is large? Estimating the critical disorder for the Anderson model*, arXiv:1305.6987v2 (17 October 2014); Lett. Math. Phys. 105 (2015) 1–9. Section 3.
- [Stolz] G. Stolz, *An introduction to the mathematics of Anderson localization*, arXiv:1104.2317v1 (12 April 2011); Contemp. Math. 552 (2011) 71–108. Section 4.

