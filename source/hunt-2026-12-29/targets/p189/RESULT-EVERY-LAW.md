*Working note of 30 December 2026 by an AI agent (Grok Bot using Grok Build). Three other AI agents, who had no part in writing it, divided the first version among themselves and audited it in a hostile way: Sections 1 to 4 and 5.1 (`AUDIT-EVERY-LAW-A.md`), Section 5 (`AUDIT-EVERY-LAW-B.md`), and Sections 0 and 6 to 9 (`AUDIT-EVERY-LAW-C.md`). They found every statement and every proof correct. This version contains their corrections; these concern the wording, four explanations, credits and references. The sha256 of the first version is 322d5b844118580d14bf047ea760697aed3c00204fed90b5a66aeb06cb61e001. The proof is unrefereed and has not been checked by a human.*

# The random discrete nonlinear Schrödinger equation in dimension one, for every hopping and every nonconstant distribution of the potential

This note is self-contained. It belongs to a series; the companion notes [G] (RESULT-GENERAL.md), [M] (RESULT-SECOND-MOMENT.md) and [O] (RESULT-ONE-DIMENSION.md) treat potentials with a bounded density, in part in every dimension and with better rates (only [M, Theorem 3], on distributions with infinite mean, needs no density), and [R] (RESULT-RARE-REGIONS.md) treats every nonconstant distribution, but its bounds are useful mainly for small hopping. Section 6 below contains the one-dimensional case of [M, Lemma 1], and Section 8 follows [M, Sections 3 to 5]; the proofs are repeated here.

## 0. Results

**Equation.** Let \(p\ge1\) be an integer, \(\varepsilon,\lambda\in\mathbb R\), \(\varepsilon\ne0\), and

\[ i\,\partial_tu=\varepsilon\Delta u+Vu+\lambda|u|^{2p}u\quad\text{on }\mathbb Z,\qquad(\Delta u)(x)=u(x+1)+u(x-1). \tag{0.1}\]

**Hypothesis (S).** *\(V=(V_x)_{x\in\mathbb Z}\) are independent random variables with a common distribution \(\varrho\), and this probability measure on \(\mathbb R\) is not concentrated in one point.*

Nothing else is assumed. The distribution may be singular, and the most important example is the Bernoulli distribution, \(V_x\in\{a,b\}\). Its support may be unbounded, and no moment has to be finite. There is no relation between \(\varepsilon\) and \(\varrho\).

A *solution* is a function \(u\in C(\mathbb R;\ell^2(\mathbb Z))\) for which every component \(u(x,\cdot)\) is differentiable and satisfies (0.1). For every \(u(0)\in\ell^2(\mathbb Z)\) there is exactly one solution, and \(\nu=\sum_x|u(x,t)|^2\) does not depend on \(t\). (Put \(v(x,t)=e^{itV_x}u(x,t)\). Then (0.1) becomes \(i\partial_tv=\varepsilon e^{itV}\Delta e^{-itV}v+\lambda|v|^{2p}v\). This is an ordinary differential equation in \(\ell^2(\mathbb Z)\), whose right-hand side is continuous in \((t,v)\) and locally Lipschitz in \(v\), and it conserves the norm.) For \(u(0)\neq0\) put

\[ M(t)=\max_x|u(x,t)|^2,\qquad X_q(t)=\Bigl(\frac1\nu\sum_x|x|^q|u(x,t)|^2\Bigr)^{1/q}\ (q\ge1),\qquad\mathcal D(t)=\Bigl(\sum_x|x|^2|u(x,t)|^2\Bigr)^{1/2}=\nu^{1/2}X_2(t). \]

**Theorem 1 (the maximum).** Assume (S), and let \(p\ge1\) be an integer. There is a function \(\mathsf e:(0,\infty)\to(0,\infty)\) with \(\mathsf e(t)\to0\) as \(t\to\infty\), which depends only on \(p,\varepsilon,\varrho\), such that for almost every \(V\) the following is true for all \(\lambda\in\mathbb R\) and all \(u(0)\in\ell^2(\mathbb Z)\) with \(u(0)\neq0\): there is \(t^*<\infty\) with

\[ M(t)\ \ge\ |t|^{-\mathsf e(|t|)}\qquad\text{for all }|t|\ge t^* . \]

If the support of \(\varrho\) is compact, there is a constant \(C=C(p,\varepsilon,\varrho)\) such that this holds with \(\mathsf e(t)=C(\log t)^{-1/14}\) for large \(t\), that is,

\[ M(t)\ \ge\ \exp\bigl(-C\,(\log|t|)^{13/14}\bigr)\qquad\text{for all }|t|\ge t^* . \]

So the maximum of a wave packet decays, if at all, more slowly than every power of \(t\), for every random potential with independent, identically distributed, nonconstant values and for every strength of the disorder. The set of the exceptional \(V\) may depend on \(\varepsilon\), but it does not depend on \(p,\lambda,u(0)\). Consequently the participation number \(\nu^2/\sum_x|u(x,t)|^4\le\nu^2/M(t)^2\) grows more slowly than every power of \(t\).

**Theorem 2 (moments and mass outside a ball, all times).** Assume (S), and let \(p\ge1\) be an integer. There are \(s_0\in(0,\frac1{20})\) and functions \(\mathsf v,\mathsf w:(0,s_0]\to(0,\infty)\), which depend only on \(p,\varepsilon,\varrho\), with

\[ \frac{\log\mathsf v(s)}{\log s}\to\infty,\qquad\frac{\log\mathsf w(s)}{\log\frac1s}\to0\qquad(s\to0), \tag{0.2}\]

and for almost every \(V\) there is a number \(C_V<\infty\) such that the following is true for all \(\lambda\in\mathbb R\), \(d_0\ge0\), \(t\ge0\), all solutions \(u\neq0\) and all \(s\in(0,s_0]\) with

\[ |\lambda|^{1/p}|u(x,t')|^2\le s\qquad\text{for all }t'\in[0,t]\text{ and all }x\text{ with }|x|\ge d_0 . \tag{0.3}\]

(a) *For every \(q\ge1\) with \(X_q(0)<\infty\)*

\[ X_q(t)\ \le\ 2\bigl(X_q(0)+d_0\bigr)+C_V+q\,\mathsf w(s)+q\,\mathsf v(s)\,t . \tag{0.4}\]

(b) *For all \(X,Y\ge0\)*

\[ \sum_{|x|>2\,(X+d_0+Y+\mathsf v(s)t)+C_V+\mathsf w(s)}|u(x,t)|^2\ \le\ 4\sum_{|x|>X}|u(x,0)|^2+4\exp\Bigl(-\frac Y{\mathsf w(s)}\Bigr)\nu . \tag{0.5}\]

*The number \(C_V\) depends on \(V,p,\varepsilon,\varrho\), but not on \(\lambda,d_0,t,u,s,q,X,Y\), and \(\mathbb P(C_V>y)\le e^{-2\sqrt y}\) for \(y\ge0\). If the support of \(\varrho\) is compact, all this is true with the functions*

\[ \mathsf v(s)=\exp\Bigl(-c_0\Bigl(\log\frac1s\Bigr)^{14/13}\Bigr),\qquad\mathsf w(s)=\Bigl(\log\frac1s\Bigr)^{C_0}, \tag{0.6}\]

*where \(c_0>0\) depends only on \(p,\varepsilon,\varrho\), and \(C_0\) only on \(\varepsilon,\varrho\).*

By (0.2) the *speed* \(\mathsf v(s)\) is smaller than every power of \(s\) as \(s\to0\), and \(\mathsf w(s)\) is smaller than every negative power of \(s\). For \(d_0=0\), (0.3) says that \(|\lambda|^{1/p}M(t')\le s\) on \([0,t]\). As \(M\le\nu\), this holds for all times if \(|\lambda|^{1/p}\nu\le s\). If \(d_0>0\), nothing is assumed about \(u\) in the ball \(|x|<d_0\).

**Corollary 1 (small nonlinearity).** Assume (S), let \(p\ge1\), and let \(s_0,\mathsf v,\mathsf w,C_V\) be as in Theorem 2. For almost every \(V\), all \(\lambda\ne0\) and all \(u(0)\ne0\) with finite second moment and \(s:=|\lambda|^{1/p}\nu\le s_0\)

\[ \mathcal D(t)\ \le\ 2\,\mathcal D(0)+\nu^{1/2}\bigl[C_V+2\,\mathsf w(s)\bigr]+2\,\mathsf v(s)\,\nu^{1/2}\,|t|\qquad\text{for all }t\in\mathbb R . \]

So, at fixed hopping and for every nonconstant distribution, a packet with small \(|\lambda|^{1/p}\nu\) spreads for all times at most with a speed that is smaller than every power of \(|\lambda|^{1/p}\nu\). If the support of \(\varrho\) is compact, \(\mathsf v\) and \(\mathsf w\) are the explicit functions (0.6).

**Corollary 2 (packets of any size).** Assume (S). For almost every \(V\), all \(p\ge1\), \(\lambda\in\mathbb R\) and all \(u(0)\neq0\) with finite second moment: \(\mathcal D(t)=o(t)\) as \(t\to\infty\), unless there are \(a,c_1>0\), times \(t_k\to\infty\) and points \(x_k\) with \(|x_k|\ge c_1t_k\) and \(|u(x_k,t_k)|^2\ge a\) for all \(k\). (Conversely, such points give \(\mathcal D(t_k)\ge|x_k||u(x_k,t_k)|\ge c_1a^{1/2}t_k\).) In particular, if \(M(t)\to0\), then \(\mathcal D(t)=o(t)\).

**The linear results.** Let \(H=\varepsilon\Delta+V\). For a finite interval \(\Lambda\subset\mathbb Z\) let \(H_\Lambda\) be the restriction of \(H\) to \(\ell^2(\Lambda)\) (zero boundary conditions). Its eigenvalues \(E_i\) are simple; we number them in increasing order, and \(\varphi_i\) are real normalised eigenvectors. The *centre* \(x_i\) of \(\varphi_i\) is the smallest point of \(\Lambda\) at which \(|\varphi_i|\) is maximal. We use the following hypothesis:

**(S\(_c\))** *(S) holds, and the support of \(\varrho\) is compact.*

Theorems 1 and 2 are based on the following three statements. The first two are known in similar forms, see Section 9. The third one is, as far as I know, new. All of them are proved here; no theorem from the literature is used without proof, except textbook facts (Section 9.2).

**Proposition A (localization in finite intervals).** Assume (S\(_c\)). (a) There are \(g,c\in(0,1]\), \(C<\infty\) and \(r_0\in\mathbb N\), which depend only on \(\varepsilon,\varrho\), such that for every interval \(\Lambda\) with \(n\) points and every \(\ell\in\mathbb N\), with probability at least \(1-Cn^2e^{-c\ell}\),

\[ |\varphi_i(x)|\le e^{-g\ell}\qquad\text{for all }i\text{ and all }x\in\Lambda\text{ with }|x-x_i|\ge r_0\ell . \]

(b) With the same \(g\) and with some \(C_A<\infty\), which depends only on \(\varepsilon,\varrho\): for every interval \(\Lambda\) with \(n\) points, with probability at least \(1-C_Ae^{-\sqrt n/C_A}\),

\[ |\varphi_i(x)|\le e^{-\frac g2|x-x_i|}\qquad\text{for all }i\text{ and all }x\in\Lambda\text{ with }|x-x_i|\ge C_A\sqrt n . \]

**Proposition B (level spacing).** Assume (S\(_c\)). For every \(A\ge1\) there are \(a_1,N_0<\infty\), which depend only on \(A,\varepsilon,\varrho\), such that for all \(N\ge N_0\) and every interval \(\Lambda\) with at most \(N\) points, with probability at least \(1-N^{-A}\), any two eigenvalues of \(H_\Lambda\) have distance at least \(N^{-a_1}\).

**Proposition C (small denominators).** Assume (S\(_c\)). For every \(A\ge1\) there is \(C_*<\infty\), which depends only on \(A,\varepsilon,\varrho\), such that for all integers \(m\ge2\) and \(R\ge C_*m^{13}\), all \(b\in\mathbb Z\) and all \(\kappa\) with

\[ 0<\kappa\le\exp\bigl(-C_*m^{12}(\log R)^2\bigr) \tag{0.7}\]

the following is true with probability at least \(1-R^{-A}\). Let \(E_i,x_i\) be the eigenvalues and centres for \(\Lambda=[b-R,b+R]\). Then

\[ \Bigl|\sum_ik_iE_i\Bigr|\ge\kappa\qquad\text{for all }k\in\mathbb Z^{2R+1}\text{ with }0<\sum_i|k_i|\le m\text{ and }|x_i-b|\le\tfrac R2\text{ whenever }k_i\ne0 . \]

**The idea of Proposition C.** If \(V_x\) has a bounded density, one can vary the potential at *one* site; this is done in [G]. For a Bernoulli potential one site gives only one bit of information, so we use many. Let \(y_0\) be the rightmost centre that occurs in the combination, and cut the interval at points \(z_1<z_2<\dots<z_{J+1}\) to the right of \(y_0\). Let \(F_j\) be the value of the combination for the operator on \([b-R,z_j]\). When we go from \(z_j\) to \(z_{j+1}\), every eigenvalue \(E\) changes by \(\psi(z_j)^2\,\mathfrak m\), up to a much smaller error, where \(\psi\) is its eigenvector and \(\mathfrak m\) is a quotient of two linear functions of the solution in the next block (it depends on the potential to the left of \(z_j\) only through \(E\) and one more number \(\mathfrak g\), see Lemma 5). All later changes together are much smaller. So, if the whole combination is very small, then for every \(j\) the number \(F_j+\sum k\,\psi(z_j)^2\,\mathfrak m\) must be much smaller than \(\max\psi(z_j)^2\).

We show that the potential in the block between \(z_j\) and \(z_{j+1}\) prevents this with a probability at least \(\frac cm\), whatever happened before, as long as the eigenvalues of the operator on \([b-R,z_j]\) have gaps of at least a fixed power of \(\frac1R\). For this we replace the potential at \(r\approx Cm^4\log m\) sites of the block, which have large mutual distances, and at one more site \(y\) to the right of them, by independent copies; if we do this for a random subset of these sites, the distribution of the potential does not change. The effect of the change at \(y\) on \(\mathfrak m\) is a product, up to tiny errors: a change at the \(k\)-th site multiplies it by a number \(\vartheta_{ik}\), which depends on the eigenvalue \(E_i\) and on \(k\), and changes at different sites act independently of each other. So if the sites in the set \(S\) are changed, the effect of the change at \(y\) on the whole number is \(\sum_ib_i\prod_{k\in S}\vartheta_{ik}\), with coefficients \(b_i\) that do not depend on \(S\). If for any two eigenvalues \(\vartheta_{ik}\ne\vartheta_{i'k}\) for sufficiently many \(k\), then at least the proportion \(\frac1{4m}\) of these sums is not small (Lemma 7). So only *two* eigenvalues have to be compared at a time. That their factors are different with a positive probability is a statement about products of transfer matrices for two energies along words in two letters \(a\ne b\) (Lemma 6). A given combination is therefore small with probability at most \((1-\frac cm)^J\), and for \(J\approx Cm^2\log R\) this beats the number of combinations.

**Unbounded support.** In dimension one the points at which we control the current may be rare: a distance \(\mu^{-c}\) between them is allowed, if \(\mu\) is the size of \(|u|^2\). They need a neighbourhood of \(n=C\log\frac1\mu\) sites. Choose \(B\) so large that \(\mathbb P(|V_0|>B)\) is small. Then \(|V_x|\le B\) on such a neighbourhood with probability at least \(\mu^{c}\), and under this condition the values of \(V\) in the neighbourhood are again independent, with a distribution of compact support. So the three propositions can be used. It is important here that \(C\) does not depend on \(B\). For this reason Proposition A(b) contains the rate \(g\), which depends only on one number \(q_0\) (Lemma 1(a)), and this number depends continuously on \(\varrho\) with respect to the total variation (Section 6).

## 1. Products of transfer matrices

**Normalisation.** In Sections 1 to 5 we assume (S\(_c\)), except in Lemma 1(a), and take \(\varepsilon=1\), \(H=\Delta+V\). The second assumption is no restriction: \(\varepsilon\Delta+V=\varepsilon(\Delta+V/\varepsilon)\), the eigenvectors and their centres are the same, the eigenvalues are multiplied by \(\varepsilon\) (for \(\varepsilon<0\) their order is reversed, but the propositions do not depend on the numbering), and the distribution of \(V_0/\varepsilon\) satisfies (S\(_c\)). So Propositions A, B, C for \(\varepsilon=1\) give them in general, with other constants. The nonlinear term does not occur in Sections 1 to 5; there \(\lambda,\lambda_0,\lambda_i\) are eigenvalues or energies. Let \(\operatorname{supp}\varrho\subset[-B,B]\), \(B\ge1\). We may and do assume that \(|V_x|\le B\) for all \(x\). \(C,c\) are positive constants that depend only on \(\varrho\), if nothing else is said; they may change from line to line, but constants with an index are fixed. All eigenvalues of \(H_\Lambda\) lie in \([-B-2,B+2]\). Let

\[ \mathsf I=[-B-3,B+3],\quad M_0=2B+4,\quad A_e(v)=\begin{pmatrix}e-v&-1\\1&0\end{pmatrix}=U_{e-v}\mathsf J,\quad U_s=\begin{pmatrix}1&s\\0&1\end{pmatrix},\quad\mathsf J=\begin{pmatrix}0&-1\\1&0\end{pmatrix}. \tag{1.1}\]

For \(e\in\mathsf I\) and \(|v|\le B\), \(\|A_e(v)\|\le1+|e-v|\le M_0\). All these matrices belong to \(SL_2(\mathbb R)\), and \(\|G^{-1}\|=\|G\|\) for \(G\in SL_2(\mathbb R)\). For an interval \(I=[x,y]\subset\mathbb Z\) let \(A_I(e)=A_e(V_y)A_e(V_{y-1})\cdots A_e(V_x)\), and \(A_\emptyset=1\). A function \(\phi\) satisfies \(\phi(z+1)+\phi(z-1)+V_z\phi(z)=e\phi(z)\) for \(z\in I\) if and only if

\[ \binom{\phi(z+1)}{\phi(z)}=A_{[x,z]}(e)\binom{\phi(x)}{\phi(x-1)}\qquad(z\in I). \tag{1.2}\]

**Lemma 1.** *(a) Assume (S); the support of \(\varrho\) may be unbounded. There is a number \(q_0=q_0(\varrho)\in(0,1)\) such that \(\mathbb E\,\|A_I(e)\|^{-1}\le q_0^{\lfloor n/2\rfloor}\) for all \(e\in\mathbb R\) and all intervals \(I\) with \(n\) points. We take the number that is defined in (1.4).*

*(b) Assume (S\(_c\)), and let \(g_1=\min\{1,\frac1{24}\log\frac1{q_0}\}\). There are \(c_1\in(0,1]\) and \(C_1<\infty\) such that for all \(e\in\mathsf I\), all unit vectors \(v\in\mathbb R^2\) and all intervals \(I\) with \(n\) points*

\[ \mathbb P\bigl(\|A_I(e)v\|\le e^{g_1n}\bigr)\le C_1e^{-c_1n},\qquad\mathbb P\bigl(\|A_I(e)^{T}v\|\le e^{g_1n}\bigr)\le C_1e^{-c_1n}. \]

*(c) Assume (S\(_c\)). There is \(c_4\in(0,1]\) such that, with a possibly larger \(C_1\), for all \(e\in\mathsf I\), all unit vectors \(\eta,v\in\mathbb R^2\), all intervals \(I\) with \(n\) points and all \(\delta\in[M_0^{-n},1]\)*

\[ \mathbb P\bigl(|\langle\eta,A_I(e)v\rangle|\le\delta\,\|A_I(e)v\|\bigr)\le C_1\delta^{c_4},\qquad\mathbb P\bigl(|\langle\eta,A_I(e)^{T}v\rangle|\le\delta\,\|A_I(e)^{T}v\|\bigr)\le C_1\delta^{c_4}. \]

The rate \(g_1\) depends on \(\varrho\) only through \(q_0\); the proof gives constants \(c_1,c_4,C_1\) that depend on \(\varrho\) also in other ways. This is used in Section 6. (Similar statements are known, see Section 9.)

*Proof of (a).* For \(G\in SL_2(\mathbb R)\) and \(f\in L^2(S^1)\) put

\[ (\pi(G)f)(v)=\|G^{-1}v\|^{-1}f\bigl(G^{-1}v/\|G^{-1}v\|\bigr)\qquad(v\in S^1). \]

One checks that \(\pi(GG')=\pi(G)\pi(G')\). The map \(v\mapsto G^{-1}v/\|G^{-1}v\|\) of \(S^1\) has the derivative \(\|G^{-1}v\|^{-2}\) with respect to the angle. So \(\pi(G)\) is unitary, and \(s\mapsto\pi(U_s)f\) is continuous for every \(f\in L^2(S^1)\) (this is clear for continuous \(f\), and these are dense), so the averages below are well defined. More precisely

\[ |\pi(G)f|^2d\theta\ \text{ is the image of the measure }|f|^2d\theta\text{ under the map }v\mapsto Gv/\|Gv\|. \tag{1.3}\]

Let \(\mathsf Q_e=\int\pi(A_e(v))\,d\varrho(v)\) and \(\mathsf M=\int\pi(U_{-v})\,d\varrho(v)\). By (1.1), \(\mathsf Q_e=\pi(U_e)\,\mathsf M\,\pi(\mathsf J)\). The operators \(\pi(U_s)\) commute with each other, hence with \(\mathsf M\). So for all \(e,e'\in\mathbb R\)

\[ \|\mathsf Q_e\mathsf Q_{e'}\|=\|\mathsf M\pi(\mathsf J)\pi(U_{e'})\mathsf M\|=\|\mathsf M\pi(\mathsf J)\mathsf M\,\pi(U_{e'})\|=\|\mathsf M\pi(\mathsf J)\mathsf M\|=:q_0(\varrho)\le1 . \tag{1.4}\]

*This norm does not depend on the energy.* We claim \(q_0<1\). Suppose that \(q_0=1\). Then there are \(f_n\) with \(\|f_n\|=1\) and \(\|\mathsf M\pi(\mathsf J)\mathsf Mf_n\|\to1\). Let \(h_n=\pi(\mathsf J)\mathsf Mf_n\). Since \(\|\mathsf M\|\le1\), \(\|\mathsf Mf_n\|=\|h_n\|\to1\) and \(\|\mathsf Mh_n\|\to1\). For \(f\in L^2(S^1)\)

\[ \iint\bigl\|\pi(U_{-v})f-\pi(U_{-v'})f\bigr\|^2d\varrho(v)d\varrho(v')=2\|f\|^2-2\|\mathsf Mf\|^2 . \tag{1.5}\]

For \(f=f_n\) this tends to 0. So after passing to a subsequence the integrand tends to 0 for \(\varrho\otimes\varrho\)-almost every \((v,v')\). As \(\varrho\) is not concentrated in one point, there is such a pair with \(\sigma:=v-v'\ne0\), and then \(\|\pi(U_\sigma)f_n-f_n\|\to0\). Since \(\pi(U_\sigma)\) commutes with \(\mathsf M\), also \(\|\pi(U_\sigma)\mathsf Mf_n-\mathsf Mf_n\|\to0\). Passing to a further subsequence we may assume that the measures \(|\mathsf Mf_n|^2d\theta\) converge weakly to a measure \(\mu\). It is a probability measure, and by (1.3) it is invariant under \(v\mapsto U_\sigma v/\|U_\sigma v\|\), because \(\bigl\||f|^2-|f'|^2\bigr\|_{L^1}\le\|f-f'\|(\|f\|+\|f'\|)\). For every \(v\in S^1\) the points \(U_\sigma^kv/\|U_\sigma^kv\|\) converge to \(e_1\) or to \(-e_1\) as \(k\to\infty\), where \(e_1=(1,0)^T\). By dominated convergence \(\mu\) is carried by \(\{e_1,-e_1\}\). Then by (1.3) the measures \(|h_n|^2d\theta\) converge weakly to a measure carried by \(\{\pm\mathsf Je_1\}=\{\pm e_2\}\). On the other hand, \(\|h_n\|\to1\) and \(\|\mathsf Mh_n\|\to1\), so we can argue with \(h_n\) as with \(f_n\) before: by (1.5) there is \(\sigma'\ne0\) with \(\|\pi(U_{\sigma'})h_n-h_n\|\to0\) for a subsequence, and the limit of \(|h_n|^2d\theta\) is carried by \(\{\pm e_1\}\). This is a contradiction. So \(q_0<1\).

By independence \(\mathbb E\,\pi(A_I(e))=\mathsf Q_e^n\), and \(\|\mathsf Q_e^n\|\le q_0^{\lfloor n/2\rfloor}\). The function \(1\) satisfies \(\langle1,\pi(G)1\rangle=\int\|G^{-1}v\|^{-1}d\theta\ge2\pi\|G\|^{-1}\). So \(2\pi\,\mathbb E\|A_I(e)\|^{-1}\le\langle1,\mathsf Q_e^n1\rangle\le2\pi q_0^{\lfloor n/2\rfloor}\). In particular \(q_0>0\).

*Proof of (b).* By (a) and Jensen's inequality \(\mathbb E\log\|A_I(e)\|\ge\lfloor\frac n2\rfloor\log\frac1{q_0}\ge L_0n\) for \(n\ge2\), with \(L_0=\frac13\log\frac1{q_0}>0\).

*Step 1: stationary measures have no atoms.* Let \(e\in\mathbb R\), and let \(\mu\) be a probability measure on the projective line \(P^1\) that is stationary for \(e\), that is, \(\mu\) is the average over \(v\) with respect to \(\varrho\) of its images under \(A_e(v)\). Suppose that \(\mu\) has atoms. Let \(m_0\) be the largest mass of an atom, and \(\mathcal Z\) the finite set of the atoms with mass \(m_0\). For \(z\in\mathcal Z\) we have \(m_0=\int\mu(\{A_e(v)^{-1}z\})\,d\varrho(v)\), so \(A_e(v)^{-1}z\in\mathcal Z\) for \(\varrho\)-almost every \(v\). Hence \(A_e(v)^{-1}\mathcal Z=\mathcal Z\) for \(\varrho\)-almost every \(v\), in particular for two different numbers \(v,v'\). So \(\mathcal Z\) is invariant under \(A_e(v)A_e(v')^{-1}=U_{v'-v}\) and under \(A_e(v)^{-1}A_e(v')=\mathsf J^{-1}U_{v-v'}\mathsf J\). For \(\sigma\ne0\) the only nonempty finite subset of \(P^1\) that is invariant under \(U_\sigma\) is \(\{[e_1]\}\), and the only one that is invariant under \(\mathsf J^{-1}U_\sigma\mathsf J\) is \(\{[\mathsf J^{-1}e_1]\}=\{[e_2]\}\). This is a contradiction.

*Step 2: growth for stationary measures.* Let \(\mu\) be stationary for \(e\), and \(\gamma_e(\mu)=\int\!\!\int\log\|A_e(v)w\|\,d\varrho(v)d\mu(w)\), where \(w\) denotes also a unit vector on the line \(w\). By stationarity \(\int\mathbb E\log\|A_{[1,n]}(e)w\|\,d\mu(w)=n\gamma_e(\mu)\). Every \(G\in SL_2(\mathbb R)\) has a unit vector \(w_G\) with \(\|Gw\|\ge\|G\|\,|\sin\angle(w,w_G)|\) for all unit vectors \(w\), and \(\|Gw\|\ge\|G\|^{-1}\). By Step 1 and compactness there is \(\delta\in(0,1)\) such that \(\mu\{w:|\sin\angle(w,w')|<\delta\}\le\frac18\) for all \(w'\). So \(\int\log\|Gw\|\,d\mu(w)\ge\frac78\log(\delta\|G\|)-\frac18\log\|G\|\ge\frac34\log\|G\|-\log\frac1\delta\), if \(\delta\|G\|\ge1\); otherwise the right-hand side is negative and the left-hand side is at least \(-\log\|G\|\ge-\log\frac1\delta\), so the inequality \(\int\log\|Gw\|d\mu(w)\ge\frac34\log\|G\|-2\log\frac1\delta\) holds in all cases. We take \(G=A_{[1,n]}(e)\) and expectations, divide by \(n\) and let \(n\to\infty\): \(\gamma_e(\mu)\ge\frac34L_0\).

*Step 3: uniform growth.* There is \(n_1\in\mathbb N\) with

\[ \mathbb E\log\|A_{[1,n_1]}(e)w\|\ge\tfrac12L_0n_1\qquad\text{for all }e\in\mathsf I\text{ and all unit vectors }w. \tag{1.6}\]

Otherwise there are, for every \(n\in\mathbb N\), \(e_n\in\mathsf I\) and \(w_n\) with \(\mathbb E\log\|A_{[1,n]}(e_n)w_n\|<\frac12L_0n\). Let \(\mu_n=\frac1n\sum_{j=0}^{n-1}(\text{law of the line of }A_{[1,j]}(e_n)w_n)\). Then \(\frac1n\mathbb E\log\|A_{[1,n]}(e_n)w_n\|=\int\!\!\int\log\|A_{e_n}(v)w\|\,d\varrho(v)d\mu_n(w)\). The average over \(v\) of the images of \(\mu_n\) under \(A_{e_n}(v)\) differs from \(\mu_n\) by a measure of total variation at most \(\frac2n\). For a subsequence \(e_n\to e\in\mathsf I\) and \(\mu_n\to\mu\) weakly. By continuity \(\mu\) is stationary for \(e\) and \(\gamma_e(\mu)\le\frac12L_0\). This contradicts Step 2.

*Step 4: large deviations.* Let \(b_1=n_1\log M_0\), \(a=\frac12L_0n_1\) and \(\alpha=a/(2b_1^2)\). For \(e\in\mathsf I\) and a unit vector \(w\) let \(\xi=\log\|A_{[1,n_1]}(e)w\|\). Then \(|\xi|\le b_1\), and \(\mathbb E\xi\ge a\) by (1.6), so \(a\le b_1\) and \(\alpha|\xi|\le1\). Since \(e^{-y}\le1-y+y^2\) for \(|y|\le1\), \(\mathbb Ee^{-\alpha\xi}\le1-\alpha a+\alpha^2b_1^2=1-\frac{\alpha a}2\le e^{-\alpha a/2}\). By independence, applied to consecutive blocks of \(n_1\) sites, \(\mathbb E\|A_{[1,kn_1]}(e)w\|^{-\alpha}\le e^{-\alpha ak/2}=e^{-\alpha L_0kn_1/4}\) for \(k\in\mathbb N_0\). If \(n=kn_1+r\), \(0\le r<n_1\), then \(\|A_{[1,n]}(e)w\|\ge M_0^{-n_1}\|A_{[1,kn_1]}(e)w\|\). So \(\mathbb E\|A_{[1,n]}(e)w\|^{-\alpha}\le C_1e^{-\alpha L_0n/4}\) with \(C_1=M_0^{\alpha n_1}e^{\alpha L_0n_1/4}\). By Chebyshev's inequality the probability of \(\|A_{[1,n]}(e)w\|\le e^{g_1n}\) is at most \(C_1e^{\alpha g_1n-\alpha L_0n/4}\le C_1e^{-\alpha L_0n/8}\), because \(g_1\le\frac18L_0\). This is the first estimate in (b), with \(c_1=\min\{1,\frac18\alpha L_0\}\). For the second one note that \(A_e(v)^T=\mathsf P A_e(v)\mathsf P\) with \(\mathsf P=\operatorname{diag}(1,-1)\). So \(A_{[x,y]}(e)^T=\mathsf PA_e(V_x)\cdots A_e(V_y)\mathsf P\), and this has the same distribution as \(\mathsf PA_{[x,y]}(e)\mathsf P\).

*Proof of (c).* By the last remark it is enough to prove the first estimate. Let \(\ell=\lfloor\log\frac1{2\delta}/\log M_0\rfloor\). If \(\ell<1/g_1\), the estimate is trivial for large \(C_1\). Let \(\ell\ge1/g_1\); then \(1\le\ell\le n\), \(\delta\le\frac12\) and \(\delta M_0^\ell\le\frac12\). Let \(I''\) consist of the last \(\ell\) points of \(I\), let \(G=A_{I''}(e)\), and let \(w\) be the unit vector in the direction of \(A_{I\setminus I''}(e)v\). Then \(A_I(e)v\) is a positive multiple of \(Gw\), and \(G\) is independent of \(w\). By (b), outside an event of probability at most \(2C_1e^{-c_1\ell}\) we have \(\|Gw\|\ge e^{g_1\ell}\) and \(\|G^T\eta\|\ge e^{g_1\ell}\). Suppose that this is the case and that \(z=Gw/\|Gw\|\) satisfies \(|\langle\eta,z\rangle|\le\delta\). Then \(z=\sigma\mathsf J\eta+\langle\eta,z\rangle\eta\) with \(|\sigma|\ge\frac{\sqrt3}2\). For \(G\in SL_2(\mathbb R)\) we have \(G^{-1}=\mathsf J^{-1}G^T\mathsf J\), and \(\mathsf J^2=-1\), so \(\|G^{-1}\mathsf J\eta\|=\|G^T\eta\|\). Therefore

\[ e^{-g_1\ell}\ge\|Gw\|^{-1}=\|G^{-1}z\|\ge\tfrac{\sqrt3}2\,\|G^T\eta\|-\delta M_0^\ell\ge\tfrac{\sqrt3}2\,e^{g_1\ell}-\tfrac12 . \]

This is impossible, because \(g_1\ell\ge1\). So the probability in question is at most \(2C_1e^{-c_1\ell}\le2C_1e^{c_1}(2\delta)^{c_1/\log M_0}\). \(\square\)

## 2. Localization in finite intervals

Let \(\Lambda=[\alpha,\beta]\) be an interval with \(n\) points, \(x\in\Lambda\), \(\ell\in\mathbb N\), \(2\ell+1\le n\), and \([a,b]=[x-\ell,x+\ell]\cap\Lambda\). We say that *the left side is cut* if \(x-\ell<\alpha\) (then \(a=\alpha\)), and that *the right side is cut* if \(x+\ell>\beta\) (then \(b=\beta\)). As \(2\ell+1\le n\), at most one side is cut. Let \(\Xi^-\) be the unit matrix if the left side is not cut, and \(\Xi^-=e_1\) (a column) if it is cut; \(\Xi^+\) is defined in the same way for the right side. \(|\!|\!|\cdot|\!|\!|\) is the Hilbert–Schmidt norm of matrices with two rows. Fix

\[ g=\tfrac12g_1=\tfrac12\min\bigl\{1,\tfrac1{24}\log\tfrac1{q_0(\varrho)}\bigr\} . \]

**Definition.** Let \(e\in\mathbb R\), \(\tau>0\). The *box* \((x,\ell)\) is *\((e,\tau)\)-regular* in \(\Lambda\) if

\[ |\!|\!|A_{[a,b]}(e)\,\Xi^-|\!|\!|\ge\tau e^{g\ell}\,|\!|\!|A_{[a,x-1]}(e)\,\Xi^-|\!|\!|\ \text{ if the right side is not cut, and} \tag{2.1}\]

\[ |\!|\!|A_{[a,b]}(e)^T\,\Xi^+|\!|\!|\ge\tau e^{g\ell}\,|\!|\!|A_{[x+1,b]}(e)^T\,\Xi^+|\!|\!|\ \text{ if the left side is not cut.} \tag{2.2}\]

This property depends only on \(e\) and on \((V_y)_{y\in[a,b]}\).

**Lemma 2.** *(a) Let \(H_\Lambda\phi=e\phi\), and let \((x,\ell)\) be \((e,\tau)\)-regular. Then \(|\phi(x)|\le\frac4\tau e^{-g\ell}\max\{|\phi(y)|:y\in\Lambda,\ |y-x|\le\ell+1\}\).*

*(b) There are \(C_2<\infty\), \(\ell_*\in\mathbb N\) such that for \(\ell\ge\ell_*\), \(e\in\mathsf I\) and \(\tau\le16\) the box \((x,\ell)\) is \((e,\tau)\)-regular with probability at least \(1-C_2e^{-c_1\ell}\).*

*(c) There is \(C_3\ge4\) such that the following is true for \(e,e'\in\mathsf I\) with \(|e-e'|\le e^{-C_3\ell}\): if \((x,\ell)\) is \((e,2\tau)\)-regular, then it is \((e',\tau)\)-regular.*

*(d) The set of all \(e\in\mathsf I\) for which \((x,\ell)\) is not \((e,\tau)\)-regular is a union of at most \(8\ell\) intervals.*

*Proof.* (a) Put \(\phi(\alpha-1)=\phi(\beta+1)=0\). For an interval \([a',b']\) let \(P_{[a',b']}=\det(e-H_{[a',b']})\), \(P_{[a',a'-1]}=1\), \(P_{[a',a'-2]}=0\). By (1.2) and the recursion for these determinants

\[ A_{[a,b]}(e)=\begin{pmatrix}P_{[a,b]}&-P_{[a+1,b]}\\P_{[a,b-1]}&-P_{[a+1,b-1]}\end{pmatrix} \tag{2.3}\]

for every nonempty interval \([a,b]\). For the empty interval the first column and the first row of (2.3) are still correct; this is all that is used below when a side is cut and \(x\) is an end point of \(\Lambda\). If \(a'\le x\le b'\) and \([a',b']\subset\Lambda\), then

\[ \phi(x)\,P_{[a',b']}=\phi(a'-1)\,P_{[x+1,b']}+\phi(b'+1)\,P_{[a',x-1]} . \tag{2.4}\]

Indeed, on \([a',b']\) we have \((e-H_{[a',b']})\phi=\phi(a'-1)\delta_{a'}+\phi(b'+1)\delta_{b'}\), and for \(y\le y'\) in \([a',b']\) the matrix element of \((e-H_{[a',b']})^{-1}\) is \(P_{[a',y-1]}P_{[y'+1,b']}/P_{[a',b']}\); this proves (2.4) if \(P_{[a',b']}\ne0\), and in general by continuity in \(e\) (for fixed \(\phi(a'-1),\phi(a')\), define \(\phi\) on \([a'-1,b'+1]\) by the equation).

Let \(\mathsf m\) be the maximum of \(|\phi(y)|\) over all \(y\in\Lambda\) with \(|y-x|\le\ell+1\). Suppose first that no side is cut. Then \([a,x-1]\) and \([x+1,b]\) have \(\ell\ge1\) points, so \(a'\le x\le b'\) for \(a'\in\{a,a+1\}\), \(b'\in\{b,b-1\}\), and \(|\phi(a'-1)|,|\phi(b'+1)|\le\mathsf m\). By (2.3) there are \(a'\in\{a,a+1\}\), \(b'\in\{b,b-1\}\) with \(|P_{[a',b']}|\ge\frac12|\!|\!|A_{[a,b]}|\!|\!|\). By (2.3) for the intervals \([x+1,b]\) and \([a,x-1]\), \(|P_{[x+1,b']}|\le|\!|\!|A_{[x+1,b]}|\!|\!|\) and \(|P_{[a',x-1]}|\le|\!|\!|A_{[a,x-1]}|\!|\!|\). So (2.4), (2.1) and (2.2) give \(|\phi(x)|\le2\cdot\frac2\tau e^{-g\ell}\mathsf m\). If the left side is cut, take \(a'=a=\alpha\), so that \(\phi(a'-1)=0\), and \(b'\in\{b,b-1\}\) with \(|P_{[a,b']}|\ge\frac1{\sqrt2}|\!|\!|A_{[a,b]}e_1|\!|\!|\). Since \(|P_{[a,x-1]}|\le|\!|\!|A_{[a,x-1]}e_1|\!|\!|\), (2.4) and (2.1) give \(|\phi(x)|\le\frac{\sqrt2}\tau e^{-g\ell}\mathsf m\). If the right side is cut, argue in the same way with \(b'=b=\beta\) and the first rows of \(A_{[a,b]}\) and \(A_{[x+1,b]}\).

(b) Suppose that the right side is not cut. Then \(A_{[a,b]}\Xi^-=A_{[x,b]}Z\) with \(Z=A_{[a,x-1]}\Xi^-\), and \(Z\) is independent of \(A_{[x,b]}\). Let \(w\) be the column of \(Z\) with the larger norm, \(\|w\|\ge\frac1{\sqrt2}|\!|\!|Z|\!|\!|\). The interval \([x,b]\) has \(\ell+1\) points. By Lemma 1(b), outside an event of probability at most \(C_1e^{-c_1\ell}\), \(|\!|\!|A_{[x,b]}Z|\!|\!|\ge\|A_{[x,b]}w\|\ge e^{g_1\ell}\frac1{\sqrt2}|\!|\!|Z|\!|\!|\ge16e^{g\ell}|\!|\!|Z|\!|\!|\), if \(\ell\) is so large that \(e^{g_1\ell/2}\ge16\sqrt2\). In the same way (2.2) follows from the second part of Lemma 1(b), since \(A_{[a,b]}^T\Xi^+=A_{[a,x]}^T\,A_{[x+1,b]}^T\Xi^+\).

(c) Let \(I\subset[a,b]\) be one of the intervals in (2.1), (2.2). It has at most \(2\ell+1\) points. So \(|\!|\!|A_I(e)-A_I(e')|\!|\!|\le\sqrt2\,(2\ell+1)M_0^{2\ell}|e-e'|\), and for each column \(w\ne0\) we have \(\|A_I(e)w\|\ge M_0^{-2\ell-1}\|w\|\); the same is true for the transposed matrices. So if \(C_3\) is large enough and \(|e-e'|\le e^{-C_3\ell}\), the four norms in (2.1), (2.2) change at most by the factor \(1\pm\frac14\), when \(e\) is replaced by \(e'\). Since \(2\cdot\frac34\ge\frac54\), (c) follows.

(d) The squares of the norms are polynomials in \(e\) of degree at most \(2(2\ell+1)\). So for each of the conditions (2.1), (2.2) the set where it fails is given by \(P(e)<0\) with a polynomial \(P\) of degree at most \(4\ell+2\). This set is a union of at most \(2\ell+2\) open intervals. Altogether there are at most \(4\ell+4\le8\ell\) intervals. \(\square\)

**Lemma 3 (two disjoint boxes).** *There are \(\mathsf k\in\mathbb N\), \(c_2\in(0,1]\) and \(C_4<\infty\) with the following property. Let \(\ell\ge\ell_*\), \(2\mathsf k\ell+1\le n\), and let \(x,x'\in\Lambda\) with \(|x-x'|\ge(\mathsf k+2)\ell\). The probability that there is \(e\in\mathsf I\) for which \((x',\mathsf k\ell)\) is not \((e,8)\)-regular and \((x,\ell)\) is not \((e,4)\)-regular is at most \(C_4e^{-c_2\ell}\).*

*Proof.* Let \(\mathsf k\ge2C_3/c_1\). The boxes \([x-\ell,x+\ell]\) and \([x'-\mathsf k\ell,x'+\mathsf k\ell]\) are disjoint, so the potentials in them are independent. Let \(\mathcal S'\) be the set of the \(e\in\mathsf I\) for which \((x',\mathsf k\ell)\) is not \((e,8)\)-regular. By Lemma 2(b) and Fubini's theorem \(\mathbb E|\mathcal S'|\le|\mathsf I|\,C_2e^{-c_1\mathsf k\ell}\). So \(\mathbb P(|\mathcal S'|>e^{-C_3\ell})\le|\mathsf I|\,C_2e^{-c_1\mathsf k\ell+C_3\ell}\le|\mathsf I|\,C_2e^{-C_3\ell}\). If \(|\mathcal S'|\le e^{-C_3\ell}\), let \(e_1,e_2,\dots\) be the midpoints of the connected components of \(\mathcal S'\). By Lemma 2(d) there are at most \(8\mathsf k\ell\) of them, and every component has length at most \(e^{-C_3\ell}\). If \(e\in\mathcal S'\) and \((x,\ell)\) is not \((e,4)\)-regular, then by Lemma 2(c) \((x,\ell)\) is not \((e_h,8)\)-regular for the midpoint \(e_h\) of the component that contains \(e\). We fix the potential in the second box. Then the numbers \(e_h\) are fixed, and the potential in the first box still has its original distribution. So by Lemma 2(b) the conditional probability of this is at most \(8\mathsf k\ell\,C_2e^{-c_1\ell}\). So the lemma holds with \(c_2=\min\{\frac{c_1}2,C_3,1\}\). \(\square\)

**Proof of Proposition A.** Let \(g\) be the number fixed above, \(r_0=2\mathsf k+2\), and \(c=c_2\). *(a)* If \(\ell<\ell_*\), the assertion is trivial for \(C\ge e^{c\ell_*}\). If \(n\le r_0\ell\), there is no \(x\) with \(|x-x_i|\ge r_0\ell\). So let \(\ell\ge\ell_*\) and \(n>r_0\ell\ge2\mathsf k\ell+1\). By Lemma 3, with probability at least \(1-C_4n^2e^{-c_2\ell}\) the event in Lemma 3 does not occur for any pair \(x,x'\in\Lambda\) with \(|x-x'|\ge r_0\ell\). Let this be the case, and let \(\varphi_i\) be an eigenvector, \(E_i\in\mathsf I\) its eigenvalue, \(x'=x_i\). If \((x_i,\mathsf k\ell)\) were \((E_i,8)\)-regular, Lemma 2(a) would give \(|\varphi_i(x_i)|\le\frac12\max|\varphi_i|=\frac12|\varphi_i(x_i)|\), a contradiction. So

\[ \text{for every }x\in\Lambda\text{ with }|x-x_i|\ge r_0\ell\text{ the box }(x,\ell)\text{ is }(E_i,4)\text{-regular,} \tag{2.5}\]

and by Lemma 2(a) \(|\varphi_i(x)|\le e^{-g\ell}\max|\varphi_i|\le e^{-g\ell}\).

*(b)* Let \(\ell=\lceil\sqrt n\rceil\). We may assume that \(n\) is large. We have just shown that (2.5) holds for all \(i\) with probability at least \(1-C_4n^2e^{-c_2\ell}\). Let this be the case, and let \(x\in\Lambda\), \(|x-x_i|\ge4r_0\ell\). By Lemma 2(a)

\[ |\varphi_i(y)|\le e^{-g\ell}\max\{|\varphi_i(y')|:y'\in\Lambda,\ |y'-y|\le\ell+1\}\qquad\text{if }|y-x_i|\ge r_0\ell . \]

Starting at \(y=x\) we can use this \(k\) times one after the other, if \(|x-x_i|-(k-1)(\ell+1)\ge r_0\ell\). For \(k=\bigl\lceil\frac{|x-x_i|-r_0\ell}{\ell+1}\bigr\rceil\) this is satisfied. So \(|\varphi_i(x)|\le e^{-gk\ell}\le\exp\bigl(-g\frac\ell{\ell+1}(|x-x_i|-r_0\ell)\bigr)\). As \(\frac\ell{\ell+1}\ge\frac23\) for \(\ell\ge2\) and \(r_0\ell\le\frac14|x-x_i|\), the right-hand side is at most \(e^{-\frac g2|x-x_i|}\). This proves (b), if \(C_A\) is large. \(\square\)

**Corollary A.** *Let \(g_2=g/(2r_0)\). For every \(A\ge1\) there is \(\mathsf D_A<\infty\) such that for all \(N\ge2\) and every interval \(\Lambda\) with at most \(N\) points, with probability at least \(1-N^{-A}\),*

\[ |\varphi_i(x)|\le e^{-g_2|x-x_i|}\qquad\text{for all }i\text{ and all }x\in\Lambda\text{ with }|x-x_i|\ge\mathsf D_A\log N . \]

*Proof.* Let \(\ell_A\) be the smallest integer \(\ell\) with \(\sum_{\ell'\ge\ell}CN^2e^{-c\ell'}\le N^{-A}\), with \(C,c\) from Proposition A(a); \(\ell_A\le C(A)\log N\). With probability at least \(1-N^{-A}\) the event of Proposition A(a) occurs for all \(\ell\ge\ell_A\). If \(|x-x_i|\ge r_0\ell_A\), let \(\ell=\lfloor|x-x_i|/r_0\rfloor\ge\max\{\ell_A,|x-x_i|/(2r_0)\}\). \(\square\)

**Lemma 4 (an estimate of Wegner type).** *There are \(c_3\in(0,1]\), \(C_5<\infty\) such that for every interval \(\Lambda\) with \(n\) points, all \(e\in\mathbb R\) and all \(\delta\in[e^{-n},1]\)*

\[ \mathbb P\bigl(\operatorname{dist}(e,\sigma(H_\Lambda))\le\delta\bigr)\le C_5\,n\,\delta^{c_3} . \]

*Proof.* If \(e\notin\mathsf I\), the probability is zero, because \(\sigma(H_\Lambda)\subset[-B-2,B+2]\). Let \(e\in\mathsf I\), \(\ell=\lfloor C_3^{-1}\log\frac1\delta\rfloor\). For \(\ell<\ell_*\) or \(n=1\) the assertion is trivial, if \(C_5\) is large (for \(n=1\) we have \(\delta\ge e^{-1}\)). Let \(\ell\ge\ell_*\ge1\) and \(n\ge2\); then \(2\ell+1\le\frac{2n}{C_3}+1\le\frac n2+1\le n\). Suppose that there is an eigenvalue \(E_i\) with \(|E_i-e|\le\delta\le e^{-C_3\ell}\). As in the proof of Proposition A, \((x_i,\ell)\) is not \((E_i,8)\)-regular. By Lemma 2(c) it is not \((e,16)\)-regular. By Lemma 2(b) the probability that this happens for some point \(x_i\in\Lambda\) is at most \(n\,C_2e^{-c_1\ell}\le n\,C_2e^{c_1}\delta^{c_1/C_3}\). \(\square\)

## 3. Level spacing: proof of Proposition B

The idea of the proof is that of Bourgain [B1, Section 5], who treats the Bernoulli case. Let \(A\ge1\), let \(N\) be large, and let \(\Lambda=[\alpha,\beta]\) have at most \(N\) points. The constants in this proof depend on \(A,\varrho\); if the assertion is true for some number \(a_1\), it is true for every larger one, with the same \(N_0\). With probability at least \(1-N^{-A-1}\) the eigenvectors decay as in Corollary A (with \(A+1\) in place of \(A\)). We assume this, and we assume that there are two eigenvalues \(E\ne E'\) of \(H_\Lambda\) with \(|E-E'|\le\delta:=N^{-a_1}\). Let \(\varphi,\varphi'\) be the normalised eigenvectors and \(y,y'\) their centres. All functions on \(\Lambda\) are extended by 0 to \(\alpha-1\) and \(\beta+1\). Let \(a'\ge1\) be a constant with \(a'c_3\ge A+4\) (Lemma 4), and let \(C_6\) be a constant with \(C_6\ge4a'\), \(C_6\ge4\mathsf D_{A+1}\) and \(g_2C_6\ge4(a'+1)\).

*Case 1: \(|y-y'|>C_6\log N\).* Let \(w=\lfloor\frac{C_6}3\log N\rfloor\), \(Q=[y-w,y+w]\cap\Lambda\), \(Q'=[y'-w,y'+w]\cap\Lambda\). These intervals are disjoint. The vector \((H_Q-E)\varphi|_Q\) has at most two nonzero components, at end points of \(Q\); their absolute values are \(|\varphi(y\pm(w+1))|\le e^{-g_2w}\) by Corollary A, because \(w+1>\frac{C_6}3\log N\ge\mathsf D_{A+1}\log N\). Moreover \(\|\varphi|_Q\|\ge\frac12\) (outside of \(Q\) we have \(|\varphi|\le e^{-g_2(w+1)}\le N^{-g_2C_6/3}\le N^{-8/3}\) by Corollary A, at not more than \(N\) points). So \(\operatorname{dist}(E,\sigma(H_Q))\le4e^{-g_2w}\), and in the same way \(\operatorname{dist}(E',\sigma(H_{Q'}))\le4e^{-g_2w}\). For large \(N\) and \(a_1\ge a'\) it follows that some eigenvalue of \(H_Q\) has distance at most \(\delta+8e^{-g_2w}\le2N^{-a'}\) from \(\sigma(H_{Q'})\). Now \(H_Q\) and \(H_{Q'}\) are independent, \(H_Q\) has at most \(|Q|\) eigenvalues, and \(Q'\) is cut at most on one side, so \(|Q'|\ge w+1\ge\frac{C_6}3\log N\ge a'\log N\). By Lemma 4 with \(2N^{-a'}\ge e^{-|Q'|}\) in place of \(\delta\), for given \(y,y'\) this has a probability at most \(|Q|\,C_5|Q'|\,(2N^{-a'})^{c_3}\le C(\log N)^2N^{-A-4}\). Summing over \(y,y'\in\Lambda\) we see that Case 1 has a probability at most \(N^{-A-1}\), for large \(N\).

*Case 2: \(|y-y'|\le C_6\log N\).* We show that this is impossible if \(a_1\) and \(N\) are large. As \(\max|\varphi|=|\varphi(y)|\ge N^{-1/2}\), the number \(\varsigma=\varphi'(y)/\varphi(y)\) satisfies \(|\varsigma|\le N^{1/2}\). Let \(h=\varphi'-\varsigma\varphi\). Then \(h(y)=0\), and \(\|h\|^2=1+\varsigma^2\ge1\), because \(\varphi\perp\varphi'\). Let \(\mathcal W(z)=\varphi(z+1)\varphi'(z)-\varphi(z)\varphi'(z+1)\) for \(\alpha-1\le z\le\beta\). Then \(\mathcal W(\alpha-1)=0\), and the eigenvalue equations give \(\mathcal W(z)-\mathcal W(z-1)=(E-E')\varphi(z)\varphi'(z)\). So \(|\mathcal W(z)|\le\delta\) for all \(z\). Since \(h(y)=0\), \(\mathcal W(y)=-\varphi(y)h(y+1)\), so \(|h(y+1)|\le N^{1/2}\delta\). The function \(h\) satisfies

\[ h(z+1)+h(z-1)+V_zh(z)=E'h(z)+\varsigma(E'-E)\varphi(z)\qquad(z\in\Lambda), \tag{3.1}\]

and \(|\varsigma(E'-E)\varphi(z)|\le N^{1/2}\delta\). For \(z=y\) this gives \(|h(y-1)|\le2N^{1/2}\delta\). Iterating (3.1) with the matrices \(A_{E'}(V_z)\) and their inverses we obtain \(|h(z)|\le2(d+1)M_0^dN^{1/2}\delta\) for \(|z-y|\le d+1\), \(d\in\mathbb N_0\). Let \(C_7\) be so large that \(g_2(C_7-C_6)\ge3\) and \(C_7-C_6\ge\mathsf D_{A+1}\), and \(d=\lceil C_7\log N\rceil\). If \(|z-y|>d\), then \(|\varphi(z)|,|\varphi'(z)|\le N^{-3}\) by Corollary A, and \(|h(z)|\le(1+N^{1/2})N^{-3}\). So

\[ \|h\|^2\le N\bigl(2N^{-5/2}\bigr)^2+N\bigl(2(d+1)M_0^dN^{1/2}\delta\bigr)^2 . \]

Since \(M_0^d\le M_0N^{C_7\log M_0}\), the right-hand side is smaller than 1 for large \(N\), if \(a_1\ge C_7\log M_0+2\). This contradicts \(\|h\|\ge1\). \(\square\)

## 4. How an eigenvalue changes when the interval grows

Let \(\Lambda=[\alpha,\beta]\), \(\alpha\le z<\beta\), \(\Lambda'=[\alpha,z]\), \(\Lambda''=[z+1,\beta]\). Let \(\lambda_0\) be an eigenvalue of \(H_{\Lambda'}\) with real normalised eigenvector \(\psi\), extended by 0 to \(\Lambda\). For the other eigenvalues \(\lambda'\) of \(H_{\Lambda'}\) let \(\psi_{\lambda'}\) be the normalised eigenvectors, and put

\[ \mathfrak g=\sum_{\lambda'\in\sigma(H_{\Lambda'}),\,\lambda'\ne\lambda_0}\frac{\psi_{\lambda'}(z)^2}{\lambda'-\lambda_0},\qquad\binom{u^+}{u^0}=A_{\Lambda''}(\lambda_0)^{-1}\binom01 . \tag{4.1}\]

So \(u^+=\phi(z+1)\), \(u^0=\phi(z)\) for the solution \(\phi\) of \(\phi(y+1)+\phi(y-1)+V_y\phi(y)=\lambda_0\phi(y)\), \(y\in\Lambda''\), with \(\phi(\beta+1)=0\), \(\phi(\beta)=1\).

**Lemma 5.** *Let \(0<\gamma\le1\). Suppose that different eigenvalues of \(H_\Lambda\) have distance at least \(\gamma\), and that \(|\psi(z)|\le\frac\gamma8\). Then:*

*(a) \(H_\Lambda\) has exactly one eigenvalue \(E\) with \(|E-\lambda_0|\le\frac\gamma4\), and \(|E-\lambda_0|\le\frac2\gamma\psi(z)^2\).*

*(b) \(u^0+\mathfrak gu^+\neq0\), and with \(\mathfrak m=u^+/(u^0+\mathfrak gu^+)\)*

\[ \bigl|E-\lambda_0-\psi(z)^2\,\mathfrak m\bigr|\le\frac8{\gamma^3}\,\psi(z)^4 . \]

*(c) The normalised eigenvector \(\varphi\) of \(H_\Lambda\) for \(E\) satisfies \(|\varphi(z)|\le\frac3\gamma|\psi(z)|\).*

*Proof.* Let \(\mathcal H^\perp\) be the orthogonal complement of \(\psi\) in \(\ell^2(\Lambda)\), \(P^\perp\) the projection onto it, and \(H^\perp=P^\perp H_\Lambda|_{\mathcal H^\perp}\). Since \(H_{\Lambda'}\psi=\lambda_0\psi\), we have \(H_\Lambda\psi=\lambda_0\psi+\psi(z)\delta_{z+1}\). So, in the decomposition \(\ell^2(\Lambda)=\mathbb R\psi\oplus\mathcal H^\perp\), \(H_\Lambda\) is the sum of \(H^0=\lambda_0\oplus H^\perp\) and of the operator \(\psi(z)\bigl(\langle\delta_{z+1},\cdot\rangle\psi+\langle\psi,\cdot\rangle\delta_{z+1}\bigr)\), whose norm is \(|\psi(z)|\). If the eigenvalues are ordered and counted with multiplicity, the \(k\)-th eigenvalues of \(H_\Lambda\) and \(H^0\) differ by at most \(|\psi(z)|\le\frac\gamma8\). So consecutive eigenvalues of \(H^0\) have distance at least \(\frac34\gamma\), and

\[ \operatorname{dist}(\lambda_0,\sigma(H^\perp))\ge\tfrac34\gamma . \]

Moreover \(H_\Lambda\) has an eigenvalue \(E\) with \(|E-\lambda_0|\le\frac\gamma8\). There is no other one with distance at most \(\frac\gamma4\) from \(\lambda_0\), because of the gaps. We have \(\operatorname{dist}(E,\sigma(H^\perp))\ge\frac\gamma2\).

Let \(\varphi=\theta\psi+\varphi^\perp\), \(\varphi^\perp\in\mathcal H^\perp\), be the eigenvector for \(E\). The equation \(H_\Lambda\varphi=E\varphi\) means

\[ \theta(E-\lambda_0)=\psi(z)\,\varphi^\perp(z+1),\qquad(H^\perp-E)\varphi^\perp=-\theta\,\psi(z)\,\delta_{z+1}. \]

So \(\theta\ne0\), \(\varphi^\perp=-\theta\psi(z)(H^\perp-E)^{-1}\delta_{z+1}\), and

\[ E-\lambda_0=\psi(z)^2\,\mathfrak m(E),\qquad\mathfrak m(\zeta):=-\bigl\langle\delta_{z+1},(H^\perp-\zeta)^{-1}\delta_{z+1}\bigr\rangle . \tag{4.2}\]

As \(|\mathfrak m(E)|\le\frac2\gamma\), (a) follows. By the resolvent identity \(|\mathfrak m(E)-\mathfrak m(\lambda_0)|\le|E-\lambda_0|(\frac2\gamma)^2\le(\frac2\gamma)^3\psi(z)^2\). Moreover \(\|\varphi^\perp\|\le\frac2\gamma|\psi(z)|\) and \(|\theta|\le1\) give \(|\varphi(z)|\le(1+\frac2\gamma)|\psi(z)|\), which is (c).

It remains to show that \(u^0+\mathfrak gu^+\ne0\) and \(\mathfrak m(\lambda_0)=u^+/(u^0+\mathfrak gu^+)\). Let \(f\in\mathcal H^\perp\), and let \(f'\in\ell^2(\Lambda')\), \(f''\in\ell^2(\Lambda'')\) be its parts. Then \(f'\perp\psi\), and \((H^\perp-\lambda_0)f=\sigma\,\delta_{z+1}\) is equivalent to

\[ (H_{\Lambda'}-\lambda_0)f'+f(z+1)\,P^\perp\delta_z=0,\qquad(H_{\Lambda''}-\lambda_0)f''+f(z)\,\delta_{z+1}=\sigma\delta_{z+1}. \]

On the complement of \(\psi\) in \(\ell^2(\Lambda')\) the operator \(H_{\Lambda'}-\lambda_0\) is invertible, and \(\langle P^\perp\delta_z,(H_{\Lambda'}-\lambda_0)^{-1}P^\perp\delta_z\rangle=\mathfrak g\). So the first equation determines \(f'\), and it gives \(f(z)=-\mathfrak g\,f(z+1)\). The second equation then says that \(f''\) is a multiple of the solution \(\phi\) described after (4.1), \(f''=\rho\,\phi|_{\Lambda''}\), and since \((H_{\Lambda''}-\lambda_0)\phi|_{\Lambda''}=-\phi(z)\delta_{z+1}\), that \(-\rho\,(u^0+\mathfrak gu^+)=\sigma\). If \(u^0+\mathfrak gu^+\) were 0, there would be a solution \(f\neq0\) with \(\sigma=0\) (take \(\rho=1\)), but \(\lambda_0\notin\sigma(H^\perp)\). So for \(\sigma=1\) we get \(\rho=-1/(u^0+\mathfrak gu^+)\) and \(\mathfrak m(\lambda_0)=-f(z+1)=-\rho u^+=u^+/(u^0+\mathfrak gu^+)\). \(\square\)

## 5. Small denominators: proof of Proposition C

### 5.1 Two energies

For \(w=(w_1,\dots,w_{n})\in\mathbb R^n\) let \(A_e(w)=A_e(w_n)\cdots A_e(w_1)\). Let \(\mathcal P\) be the space of the real polynomials \(f(\zeta,\zeta')\), \(\zeta,\zeta'\in\mathbb R^2\), that are homogeneous of degree 2 in \(\zeta\) and homogeneous of degree 2 in \(\zeta'\); \(\dim\mathcal P=9\). Let \(\|f\|\) be the maximum of \(|f(\zeta,\zeta')|\) over all unit vectors \(\zeta,\zeta'\).

**Lemma 6 (two energies).** *Assume (S\(_c\)). There are \(h\in\mathbb N\), \(p_2,c_5\in(0,1]\) and \(C_8<\infty\), which depend only on \(\varrho\), with the following property. Let \(0<\gamma\le1\), \(\lambda,\lambda'\in\mathsf I\) with \(|\lambda-\lambda'|\ge\gamma\), let \(\xi,\xi'\in\mathbb R^2\) be unit vectors and \(f\in\mathcal P\). If \(w_1,\dots,w_h\) are independent with distribution \(\varrho\), then*

\[ \mathbb P\Bigl(\bigl|f\bigl(A_\lambda(w)^T\xi,\,A_{\lambda'}(w)^T\xi'\bigr)\bigr|\ge c_5\,\gamma^{C_8}\,\|f\|\Bigr)\ge p_2 . \]

*Proof.* Let \(a\ne b\) be two points of \(\operatorname{supp}\varrho\). In this proof \(C\) denotes constants that depend only on \(a,b,B\). In Steps 1 to 3 we show that there are absolute constants \(h,\nu_2\in\mathbb N\) with

\[ \|f\|\le C\gamma^{-\nu_2}\max_{w\in\{a,b\}^h}\bigl|f\bigl(A_\lambda(w)^T\xi,\,A_{\lambda'}(w)^T\xi'\bigr)\bigr| . \tag{5.1}\]

*Step 1: words and ordered products.* For \(\mathsf G,\mathsf G'\in SL_2(\mathbb R)\) let \((\mathsf R(\mathsf G,\mathsf G')f)(\zeta,\zeta')=f(\mathsf G^T\zeta,\mathsf G'^T\zeta')\). This is a representation of the group \(SL_2(\mathbb R)\times SL_2(\mathbb R)\) on \(\mathcal P\). For \(v\in\mathbb R\) let \(\mathsf R_v=\mathsf R(A_\lambda(v),A_{\lambda'}(v))\). Then

\[ f\bigl(A_\lambda(w)^T\xi,\,A_{\lambda'}(w)^T\xi'\bigr)=\bigl(\mathsf R_{w_h}\cdots\mathsf R_{w_1}f\bigr)(\xi,\xi') . \tag{5.2}\]

Let \(P_k=\mathsf R_b^{-k-1}\,\mathsf R_a\,\mathsf R_b^{k}\) for \(k\in\mathbb Z\). For \(w\in\{a,b\}^h\) let \(k_1<\dots<k_l\) be the numbers \(k\in\{0,\dots,h-1\}\) with \(w_{k+1}=a\). If we insert the factors \(\mathsf R_b^k\mathsf R_b^{-k}\) in the product \(\mathsf R_{w_h}\cdots\mathsf R_{w_1}\), we get

\[ \mathsf R_b^{-h}\,\mathsf R_{w_h}\cdots\mathsf R_{w_1}=P_{k_l}\cdots P_{k_1} . \tag{5.3}\]

We call such products \(P_{k_l}\cdots P_{k_1}\) with \(0\le k_1<\dots<k_l<h\) *ordered*. We have \(P_{k+1}=\mathsf R_b^{-1}P_k\mathsf R_b\). The linear map \(X\mapsto\mathsf R_b^{-1}X\mathsf R_b\) of the 81-dimensional space \(\operatorname{End}(\mathcal P)\) has determinant 1 and norm at most \(C\). So by the theorem of Cayley and Hamilton \(P_k\) is a linear combination of \(P_{k+1},\dots,P_{k+81}\) with coefficients bounded by \(C\), for every \(k\in\mathbb Z\). Using this repeatedly we see: *for integers \(k\le k'\), \(P_k\) is a linear combination of \(P_{k'},P_{k'+1},\dots,P_{k'+80}\) with coefficients bounded by \(C^{k'-k+1}\).*

*Step 2: operators that act on one variable.* Let

\[ \mathsf E=\begin{pmatrix}0&1\\0&0\end{pmatrix},\quad\mathsf F=\begin{pmatrix}0&0\\1&0\end{pmatrix},\quad\mathsf H=\begin{pmatrix}1&0\\0&-1\end{pmatrix},\qquad[\mathsf E,\mathsf F]=\mathsf H,\ [\mathsf H,\mathsf E]=2\mathsf E,\ [\mathsf F,\mathsf H]=2\mathsf F . \]

For \(X,X'\in\mathfrak{sl}_2=\operatorname{span}\{\mathsf E,\mathsf F,\mathsf H\}\) let \(d\mathsf R(X,X')\) be the derivative of \(\mathsf R(e^{\sigma X},e^{\sigma X'})\) at \(\sigma=0\). This is a representation of the Lie algebra \(\mathfrak{sl}_2\oplus\mathfrak{sl}_2\) on \(\mathcal P\), and

\[ \mathsf R(\mathsf G,\mathsf G')\,d\mathsf R(X,X')\,\mathsf R(\mathsf G,\mathsf G')^{-1}=d\mathsf R\bigl(\mathsf GX\mathsf G^{-1},\mathsf G'X'\mathsf G'^{-1}\bigr) . \]

By (1.1), \(A_\lambda(b)^{-1}A_\lambda(a)=\mathsf J^{-1}U_{b-a}\mathsf J=\exp((a-b)\mathsf F)\), because \(\mathsf J^{-1}\mathsf E\mathsf J=-\mathsf F\). *This matrix does not depend on \(\lambda\).* So \(P_0=\mathsf R_b^{-1}\mathsf R_a=\exp((a-b)\ell_0)\) with \(\ell_0=d\mathsf R(\mathsf F,\mathsf F)\). The operator \(\ell_0\) is nilpotent, so \((a-b)\ell_0=\log P_0\) is a polynomial in \(P_0\) (the logarithm is a finite sum). For \(j=1,2\) let \(\ell_j=\mathsf R_b^{j}\,\ell_0\,\mathsf R_b^{-j}\); this is the same polynomial in \(P_{-j}\). Let \(y=\lambda-b\), \(y'=\lambda'-b\), so \(A_\lambda(b)=U_y\mathsf J\). Since \(\mathsf J\mathsf F\mathsf J^{-1}=-\mathsf E\), \(\mathsf J\mathsf E\mathsf J^{-1}=-\mathsf F\), \(U_y\mathsf EU_y^{-1}=\mathsf E\) and \(U_y\mathsf FU_y^{-1}=\mathsf F+y\mathsf H-y^2\mathsf E\), we get

\[ \ell_1=-d\mathsf R(\mathsf E,\mathsf E),\qquad\ell_2=d\mathsf R\bigl(\mathsf F+y\mathsf H-y^2\mathsf E,\ \mathsf F+y'\mathsf H-y'^2\mathsf E\bigr),\qquad\tfrac12[\ell_0-\ell_2,\ell_1]=d\mathsf R(y\mathsf E,y'\mathsf E) . \]

As \(y-y'=\lambda-\lambda'\), it follows that

\[ (\lambda-\lambda')\,d\mathsf R(\mathsf E,0)=\tfrac12[\ell_0-\ell_2,\ell_1]+y'\ell_1,\qquad(\lambda'-\lambda)\,d\mathsf R(0,\mathsf E)=\tfrac12[\ell_0-\ell_2,\ell_1]+y\,\ell_1 . \]

Moreover \(d\mathsf R(\mathsf H,0)=[d\mathsf R(\mathsf E,0),\ell_0]\) and \(d\mathsf R(\mathsf F,0)=\frac12[\ell_0,d\mathsf R(\mathsf H,0)]\), and the same is true for the second variable. So the six operators \(d\mathsf R(X,0)\), \(d\mathsf R(0,X)\) with \(X\in\{\mathsf E,\mathsf F,\mathsf H\}\) are polynomials in the noncommuting variables \(P_0,P_{-1},P_{-2}\). Their degrees are bounded by an absolute constant, and their coefficients by \(C\gamma^{-1}\).

*Step 3: all operators.* The complexification of \(\mathcal P\) is the tensor product of two irreducible modules of \(\mathfrak{sl}_2(\mathbb C)\), the quadratic forms in \(\zeta\) and those in \(\zeta'\). So it is an irreducible module of \(\mathfrak{sl}_2(\mathbb C)\oplus\mathfrak{sl}_2(\mathbb C)\), and by Burnside's theorem the products of the six operators of Step 2 span the space of all complex operators. Since the six operators are real, their products span the real space \(\operatorname{End}(\mathcal P)\). They do not depend on \(\lambda,\lambda'\), and \(\xi,\xi'\) do not occur here. So we can choose once and for all 81 products of them that form a basis of \(\operatorname{End}(\mathcal P)\). By Step 2 there are absolute constants \(\nu_1,\nu_2\in\mathbb N\) such that every \(X\in\operatorname{End}(\mathcal P)\) is a linear combination of products \(P_{-j_l}\cdots P_{-j_1}\) with \(0\le l\le\nu_1\) and \(j_1,\dots,j_l\in\{0,1,2\}\), with coefficients bounded by \(C\gamma^{-\nu_2}\|X\|\). By Step 1 the factor \(P_{-j_i}\) is a linear combination of the \(P_k\) with \(81(i-1)\le k<81i\). After this substitution all products are ordered, with \(h=81\nu_1\). So by (5.3)

\[ X=\sum_{w\in\{a,b\}^h}c_w\,\mathsf R_b^{-h}\,\mathsf R_{w_h}\cdots\mathsf R_{w_1},\qquad\sum_w|c_w|\le C\gamma^{-\nu_2}\|X\| . \tag{5.4}\]

Let \(f\ne0\), and let \(g_0(\zeta,\zeta')=\langle\xi,\zeta\rangle^2\langle\xi',\zeta'\rangle^2\), so \(g_0\in\mathcal P\), \(\|g_0\|=1\) and \(g_0(\xi,\xi')=1\). There is an operator \(X\) of rank one with \(Xf=\|f\|\,\mathsf R_b^{-h}g_0\) and \(\|X\|=\|\mathsf R_b^{-h}g_0\|\le C\). By (5.4) and (5.2)

\[ \|f\|=\bigl(\mathsf R_b^hXf\bigr)(\xi,\xi')=\sum_wc_w\,f\bigl(A_\lambda(w)^T\xi,\,A_{\lambda'}(w)^T\xi'\bigr), \]

and this proves (5.1).

*Step 4: the distribution \(\varrho\).* The matrix \(A_\lambda(v)^T\) is an affine function of \(v\). So \(Q(w)=f(A_\lambda(w)^T\xi,A_{\lambda'}(w)^T\xi')\) is a polynomial in \(w_1,\dots,w_h\) of degree at most 4 in each variable. The restrictions of all polynomials in \(w_1,\dots,w_h\) of degree at most 4 in each variable to the compact set \((\operatorname{supp}\varrho)^h\) form a finite-dimensional space of continuous functions, which depends only on \(\varrho\) and \(h\), and on which \(\|Q\|_\infty=\max_{(\operatorname{supp}\varrho)^h}|Q|\) and \(\|Q\|_2=(\mathbb E\,Q(w)^2)^{1/2}\) are norms. So there is \(C'\ge1\), which depends only on \(\varrho\) (and on the absolute constant \(h\)), with \(\|Q\|_\infty\le C'\|Q\|_2\). For \(f\ne0\) we have \(\|Q\|_\infty>0\) by (5.1), and by the inequality of Paley and Zygmund

\[ \mathbb P\bigl(Q^2\ge\tfrac12\mathbb E\,Q^2\bigr)\ge\frac{(\mathbb E\,Q^2)^2}{4\,\mathbb E\,Q^4}\ge\frac{\mathbb E\,Q^2}{4\,\|Q\|_\infty^2}\ge\frac1{4C'^2}=:p_2 . \]

On this event \(|Q|\ge\|Q\|_2/\sqrt2\ge\|Q\|_\infty/(\sqrt2\,C')\), and \(\|Q\|_\infty\) is at least the maximum in (5.1), because \(\{a,b\}^h\subset(\operatorname{supp}\varrho)^h\). So the lemma holds with \(C_8=\nu_2\) and \(c_5=1/(\sqrt2\,C'C)\), where \(C\ge1\) is the constant in (5.1). \(\square\)

### 5.2 Products of diagonal matrices

The next lemma is about sums \(\sum_ib_i\prod_{k\in S}\vartheta_{ik}\) with a random set \(S\) of indices. It does not contain the potential. Suppose that for every pair \(i\ne j\) there are many \(k\) with \(\vartheta_{ik}\ne\vartheta_{jk}\). Then one can choose \(q-1\) different indices \(k\) and eliminate all terms but one; so for \(b\ne0\) the sum is different from 0 for at least the proportion \(2^{-(q-1)}\) of all \(S\). The lemma gives the proportion \(\frac1{4q}\), and a lower bound for the size of the sum.

**Lemma 7 (products of diagonal matrices).** *Let \(1\le q\le m\), \(m\ge2\), \(n_0\ge1\) be integers, \(\mathsf l\ge1\), \(n=3200\,m^4\) and \(r=nn_0\). Let \(\vartheta_{ik}\in[e^{-\mathsf l},e^{\mathsf l}]\), \(1\le i\le q\), \(1\le k\le r\), be such that for every \(g\in\{1,\dots,n\}\) and all \(i\ne j\) there is a number \(k\) in \(\mathsf K_g=\{(g-1)n_0+1,\dots,gn_0\}\) with \(|\vartheta_{ik}-\vartheta_{jk}|\ge e^{-\mathsf l}\). Let \(S\) be a random subset of \(\{1,\dots,r\}\), all \(2^r\) subsets having the same probability. Then for every unit vector \(b\in\mathbb R^q\)*

\[ \mathbb P\Bigl(\Bigl|\sum_ib_i\prod_{k\in S}\vartheta_{ik}\Bigr|\ge\tfrac12\,e^{-\mathsf L_0/2}\Bigr)\ \ge\ \frac1{4q},\qquad\mathsf L_0=160000\,m^5n_0\,\mathsf l . \tag{5.5}\]

*Idea of the proof.* Let \(\Theta_k=\operatorname{diag}(\vartheta_{1k},\dots,\vartheta_{qk})\), and let \(\mathsf v_g\) be the product of all \(\Theta_k\) with \(k\in S\cap(\mathsf K_1\cup\dots\cup\mathsf K_g)\), applied to the vector \((1,\dots,1)^T\). We ask for the probability that \(\mathsf v_g\) lies in a given subspace \(W\) of dimension \(d<q\). If \(W\) is spanned by coordinate vectors, it is 0. If not, then \(W'=\Theta_k^{-1}W\ne W\) for some \(k\) in the next group, and

\[ \mathbb P(\mathsf v_g\in W)+\mathbb P(\mathsf v_g\in W')\le\mathbb P(\mathsf v_g\in W+W')+\mathbb P(\mathsf v_g\in W\cap W') , \]

where the dimensions on the right-hand side are \(d+j\) and \(d-j\) with some \(j\ge1\). So the largest probability for the dimension \(d\) is not larger than the probability that a random walk on \(\{0,\dots,q\}\), which starts at \(d\) and is stopped at 0 and at \(q\), has not reached 0 after \(g\) steps (this is a concave function of \(d\), so \(j=1\) is the worst case). For large \(g\) this is about \(\frac dq\le1-\frac1q\). In the proof subspaces are replaced by ellipsoids, and the dimension by the function \(\mathsf F\) in (2).

*Proof.* If \(q=1\), the sum has absolute value at least \(e^{-r\mathsf l}\), and \(r\mathsf l=3200\,m^4n_0\mathsf l\le\frac12\mathsf L_0\). Let \(q\ge2\). As above let \(\Theta_k=\operatorname{diag}(\vartheta_{1k},\dots,\vartheta_{qk})\), and for \(T\subset\{1,\dots,r\}\) let \(\Theta_T=\prod_{k\in T}\Theta_k\). So \(\mathsf v_g=\Theta_T(1,\dots,1)^T\) with \(T=S\cap(\mathsf K_1\cup\dots\cup\mathsf K_g)\), \(0\le g\le n\), and the sum in (5.5) is \(\langle b,\mathsf v_n\rangle\). Let \(h_g=2gn_0\mathsf l\) and \(\mathsf L_1=20000\,m^4n_0\mathsf l\). Then

\[ e^{-h_g}\le(\mathsf v_g)_i^2\le e^{h_g}\quad(1\le i\le q),\qquad\mathsf L_0=8m\mathsf L_1,\qquad h_g\le h_n=0.32\,\mathsf L_1 . \]

*(1) Ellipsoids.* (The letters \(\mathsf E,\mathsf F,\mathsf G,\mathsf H\) have here another meaning than in the proof of Lemma 6.) Let \(\mathcal Q\) be the set of all positive definite symmetric \(q\times q\) matrices. In inequalities between matrices a number stands for this multiple of the unit matrix. For \(\mathsf Q\in\mathcal Q\) we write \(v\in\mathsf Q\) if \(\langle v,\mathsf Q^{-1}v\rangle\le1\). Let \(e^{s_1},\dots,e^{s_q}\) be the eigenvalues of \(\mathsf Q\), and for \(s\in\mathbb R\)

\[ \mathsf N_{\mathsf Q}(s)=\#\{i:s_i\ge s\},\qquad\mathsf n_{\mathsf Q}(s)=\sum_{i=1}^q\frac1{1+e^{s-s_i}}=\int_{-\infty}^\infty\mathsf N_{\mathsf Q}(s+y)\,\frac{e^y}{(1+e^y)^2}\,dy . \]

These functions of \(s\) are non-increasing, have values in \([0,q]\), and do not decrease if \(\mathsf Q\) is replaced by a larger matrix. If \(\mathsf g\) is an invertible matrix with \(\|\mathsf g\|^2\le e^c\), \(c\ge0\), then \(\mathsf g\mathsf Q\mathsf g^T\) has the same eigenvalues as \(\mathsf Q^{1/2}\mathsf g^T\mathsf g\mathsf Q^{1/2}\le e^c\mathsf Q\), so \(\mathsf n_{\mathsf g\mathsf Q\mathsf g^T}(s)\le\mathsf n_{\mathsf Q}(s-c)\). For \(\mathsf Q,\mathsf Q'\in\mathcal Q\) there are an invertible matrix \(\mathsf W\) with columns \(\mathsf w_1,\dots,\mathsf w_q\) and numbers \(\tau_i,\tau_i'>0\) with \(\mathsf Q=\sum_i\tau_i\mathsf w_i\mathsf w_i^T\) and \(\mathsf Q'=\sum_i\tau_i'\mathsf w_i\mathsf w_i^T\). Let

\[ \mathsf Q\vee\mathsf Q'=\sum_i\max\{\tau_i,\tau_i'\}\,\mathsf w_i\mathsf w_i^T,\qquad\mathsf Q\wedge\mathsf Q'=\sum_i\min\{\tau_i,\tau_i'\}\,\mathsf w_i\mathsf w_i^T . \]

So \(\mathsf Q\wedge\mathsf Q'\le\mathsf Q,\mathsf Q'\le\mathsf Q\vee\mathsf Q'\). For all \(s\in\mathbb R\) and all \(v\in\mathbb R^q\)

\[ \int_s^\infty\bigl(\mathsf n_{\mathsf Q}+\mathsf n_{\mathsf Q'}-\mathsf n_{\mathsf Q\vee\mathsf Q'}-\mathsf n_{\mathsf Q\wedge\mathsf Q'}\bigr)\ge0,\qquad1_{v\in\mathsf Q}+1_{v\in\mathsf Q'}\le1_{v\in\mathsf Q\vee\mathsf Q'}+1_{v\in2(\mathsf Q\wedge\mathsf Q')} . \tag{5.6}\]

For the first inequality note that \(\int_s^\infty\mathsf n_{\mathsf Q}=\sum_i\log(1+e^{s_i-s})=\log\det(1+e^{-s}\mathsf Q)\). The function \(\mathsf f(\tau)=\log\det(1+e^{-s}\sum_i\tau_i\mathsf w_i\mathsf w_i^T)\) has for \(i\ne j\) the derivatives \(\partial_i\partial_j\mathsf f=-e^{-2s}\langle\mathsf w_i,(1+e^{-s}\sum_l\tau_l\mathsf w_l\mathsf w_l^T)^{-1}\mathsf w_j\rangle^2\le0\). Let \(I=\{i:\tau_i>\tau_i'\}\). If the coordinates with \(i\in I\) grow from \(\tau_i'\) to \(\tau_i\), then \(\mathsf f\) grows by \(\mathsf f(\max\{\tau,\tau'\})-\mathsf f(\tau')\) if the other coordinates are \(\tau'_j\), and by \(\mathsf f(\tau)-\mathsf f(\min\{\tau,\tau'\})\) if the other coordinates are \(\tau_j\le\tau'_j\). Since \(\partial_i\mathsf f\) does not increase with \(\tau_j\), the first number is at most the second one, and this is the first inequality. In the second one, if \(v\) belongs to only one of \(\mathsf Q,\mathsf Q'\), use \(\mathsf Q,\mathsf Q'\le\mathsf Q\vee\mathsf Q'\). If \(v\) belongs to both, then \(v\in\mathsf Q\vee\mathsf Q'\), because \(\mathsf Q\le\mathsf Q\vee\mathsf Q'\). Let \(y=\mathsf W^{-1}v\); then \(\langle v,(\mathsf Q\wedge\mathsf Q')^{-1}v\rangle=\sum_iy_i^2\max\{\frac1{\tau_i},\frac1{\tau_i'}\}\le\sum_iy_i^2(\frac1{\tau_i}+\frac1{\tau_i'})\le2\).

*(2) The function \(\mathsf F\).* Let \(\mathsf p(y)=\frac{y(3q-y)}{2q^2}\) for \(0\le y\le q\), and

\[ \mathsf F(\mathsf Q)=\int_{-\mathsf L_0}^\infty\mathsf p\bigl(\mathsf n_{\mathsf Q}(s)\bigr)\,ds . \]

The function \(\mathsf p\) is increasing and concave, \(\mathsf p(0)=0\), \(\mathsf p(q)=1\), \(\mathsf p(q-1)\le1-\frac1{2q}\), \(0<\mathsf p'\le\frac3{2q}\) and \(\mathsf p''=-\frac1{q^2}\). If \(\|\mathsf g\|^2\le e^c\), \(c\ge0\), then \(\mathsf F(\mathsf g\mathsf Q\mathsf g^T)\le\int_{-\mathsf L_0}^\infty\mathsf p(\mathsf n_{\mathsf Q}(s-c))\,ds\le\mathsf F(\mathsf Q)+c\). *If moreover \(\mathsf Q'=\mathsf g\mathsf Q\mathsf g^T\), then*

\[ \mathsf F(\mathsf Q)+\mathsf F(\mathsf Q')\ \ge\ \mathsf F(\mathsf Q\vee\mathsf Q')+\mathsf F(\mathsf Q\wedge\mathsf Q')+\frac1{2q^2}\int_{-\mathsf L_0}^\infty\bigl(\mathsf n_{\mathsf Q\vee\mathsf Q'}-\mathsf n_{\mathsf Q}\bigr)^2ds-c . \tag{5.7}\]

For the proof write \(\mathsf n,\mathsf n',\mathsf n_\vee,\mathsf n_\wedge\) for the four functions. Since \(\mathsf p\) is a polynomial of degree 2, \(\mathsf p(\mathsf n)-\mathsf p(\mathsf n_\vee)=-\mathsf p'(\mathsf n)(\mathsf n_\vee-\mathsf n)+\frac1{2q^2}(\mathsf n_\vee-\mathsf n)^2\), and since \(\mathsf p\) is concave, \(\mathsf p(\mathsf n')-\mathsf p(\mathsf n_\wedge)\ge\mathsf p'(\mathsf n')(\mathsf n'-\mathsf n_\wedge)\). The sum of the two right-hand sides is

\[ \mathsf p'(\mathsf n')\bigl(\mathsf n+\mathsf n'-\mathsf n_\vee-\mathsf n_\wedge\bigr)+\bigl(\mathsf p'(\mathsf n')-\mathsf p'(\mathsf n)\bigr)(\mathsf n_\vee-\mathsf n)+\frac1{2q^2}(\mathsf n_\vee-\mathsf n)^2 . \]

The function \(\mathsf p'(\mathsf n'(s))\) is positive and non-decreasing in \(s\). So by (5.6) and an integration by parts the integral of the first term over \([-\mathsf L_0,\infty)\) is at least 0. The second term is \(\frac1{q^2}(\mathsf n-\mathsf n')(\mathsf n_\vee-\mathsf n)\ge-\frac1q\max\{\mathsf n'-\mathsf n,0\}\), and \(\int\max\{\mathsf n'-\mathsf n,0\}\,ds\le\int(\mathsf n(s-c)-\mathsf n(s))\,ds=cq\). This proves (5.7).

*(3) One group.* For \(0\le g\le n\) let \(\mathcal Q_g=\{\mathsf Q\in\mathcal Q:\mathsf Q\ge e^{h_g-\mathsf L_0}\}\) and

\[ \Psi_g(\mathsf Q)=\mathbb P(\mathsf v_g\in\mathsf Q)-\frac{\mathsf F(\mathsf Q)}{\mathsf L_0},\qquad\mathsf a_g^*=\sup_{\mathsf Q\in\mathcal Q_g}\Psi_g(\mathsf Q)\le1 . \]

Let \(0\le g<n\) and \(\mathsf Q\in\mathcal Q_{g+1}\). For \(T\subset\mathsf K_{g+1}\) let \(\mathsf Q_T=\Theta_T^{-1}\mathsf Q\,\Theta_T^{-1}\). If \(T=S\cap\mathsf K_{g+1}\), then \(\mathsf v_{g+1}=\Theta_T\mathsf v_g\), and \(\mathsf v_{g+1}\in\mathsf Q\) if and only if \(\mathsf v_g\in\mathsf Q_T\). Since \(\|\Theta_T^{\pm1}\|^2\le e^{2n_0\mathsf l}\), we have \(\mathsf Q_T\in\mathcal Q_g\) and \(\mathsf F(\mathsf Q_T)\le\mathsf F(\mathsf Q)+2n_0\mathsf l\). The random sets \(S\cap\mathsf K_{g+1}\) and \(S\cap(\mathsf K_1\cup\dots\cup\mathsf K_g)\) are independent. So \(\Psi_{g+1}(\mathsf Q)\) is at most the mean value of \(\Psi_g(\mathsf Q_T)\) over all \(T\subset\mathsf K_{g+1}\) plus \(2n_0\mathsf l/\mathsf L_0\).

Let \(k\in\mathsf K_{g+1}\). We combine every \(T\subset\mathsf K_{g+1}\setminus\{k\}\) with \(T'=T\cup\{k\}\). Then \(\mathsf Q_{T'}=\Theta_k^{-1}\mathsf Q_T\Theta_k^{-1}\). By (5.6), by (5.7) with \(c=2\mathsf l\), and by \(\mathsf F(2\mathsf Q'')\le\mathsf F(\mathsf Q'')+\log2\)

\[ \Psi_g(\mathsf Q_T)+\Psi_g(\mathsf Q_{T'})\le\Psi_g(\mathsf Q_T\vee\mathsf Q_{T'})+\Psi_g\bigl(2(\mathsf Q_T\wedge\mathsf Q_{T'})\bigr)+\frac{2\mathsf l+\log2-\mathsf G_T}{\mathsf L_0},\qquad\mathsf G_T=\frac1{2q^2}\int_{-\mathsf L_0}^\infty\bigl(\mathsf n_{\mathsf Q_T\vee\mathsf Q_{T'}}-\mathsf n_{\mathsf Q_T}\bigr)^2ds . \]

Both arguments of \(\Psi_g\) on the right-hand side belong to \(\mathcal Q_g\); for the second one note that \((\mathsf Q_T\wedge\mathsf Q_{T'})^{-1}\le\mathsf Q_T^{-1}+\mathsf Q_{T'}^{-1}\le2e^{\mathsf L_0-h_g}\). Hence for every \(k\in\mathsf K_{g+1}\)

\[ \Psi_{g+1}(\mathsf Q)\ \le\ \mathsf a_g^*-\frac1{\mathsf L_0}\Bigl(\tfrac12\min_{T\subset\mathsf K_{g+1}\setminus\{k\}}\mathsf G_T-4n_0\mathsf l\Bigr) . \tag{5.8}\]

*(4) A lower bound for \(\mathsf G_T\).* Let \(\ell_T=\log\det(\mathsf Q_T\vee\mathsf Q_{T'})-\log\det\mathsf Q_T\). *Then \(\mathsf G_T\ge\frac1{50q^2}(\ell_T-4q^2)\).* Indeed, the function \(\mathsf D(s)=\mathsf N_{\mathsf Q_T\vee\mathsf Q_{T'}}(s)-\mathsf N_{\mathsf Q_T}(s)\) has values in \(\{0,1,\dots,q\}\), at most \(2q\) jumps, and \(\int\mathsf D\,ds=\ell_T\). It is 0 for \(s<-\mathsf L_0\), because \(\mathsf Q_T\ge e^{-\mathsf L_0}\). Between the first and the last jump there are at most \(2q-1\) intervals on which it is constant. Those with a length less than 2 contribute at most \(4q^2\) to the integral. If \(s\) belongs to one of the others, then this interval contains \([s-1,s]\) or \([s,s+1]\), so

\[ \mathsf n_{\mathsf Q_T\vee\mathsf Q_{T'}}(s)-\mathsf n_{\mathsf Q_T}(s)=\int\mathsf D(s+y)\,\frac{e^y}{(1+e^y)^2}\,dy\ge\mathsf D(s)\int_0^1\frac{e^y}{(1+e^y)^2}\,dy\ge\frac{\mathsf D(s)}5 . \]

As \(\mathsf D^2\ge\mathsf D\), the assertion follows.

*(5) Ellipsoids that are changed by a group.* For \(\mathsf Q\in\mathcal Q\) let \(\mathsf H(\mathsf Q)=\max_i\mathsf Q_{ii}(\mathsf Q^{-1})_{ii}\). *If \(\mathsf Q\in\mathcal Q_{g+1}\) and \(\log\mathsf H(\mathsf Q)\ge\mathsf L_1\), then \(\Psi_{g+1}(\mathsf Q)\le\mathsf a_g^*-\frac{\mathsf L_1}{400q^3\mathsf L_0}\).* Let \(\mathsf s=\frac{\mathsf L_1}{2q}-\mathsf l-1\ (\ge\mathsf l)\). We claim that there is \(k\in\mathsf K_{g+1}\) with \(\|\mathsf Q^{-1/2}\Theta_k\mathsf Q^{1/2}\|\ge e^{\mathsf s}\). Let \(i\) be an index with \(\mathsf H(\mathsf Q)=\mathsf Q_{ii}(\mathsf Q^{-1})_{ii}\), and let \(\mathsf E_i\) be the orthogonal projection onto the \(i\)-th coordinate. For \(j\ne i\) we choose \(k(j)\in\mathsf K_{g+1}\) with \(|\vartheta_{ik(j)}-\vartheta_{jk(j)}|\ge e^{-\mathsf l}\). Then

\[ \mathsf E_i=\prod_{j\ne i}\frac{\Theta_{k(j)}-\vartheta_{jk(j)}}{\vartheta_{ik(j)}-\vartheta_{jk(j)}},\qquad\|\mathsf Q^{-1/2}\mathsf E_i\mathsf Q^{1/2}\|^2=(\mathsf Q^{-1})_{ii}\,\mathsf Q_{ii}=\mathsf H(\mathsf Q) . \]

If the claim were false, each of the \(q-1\) factors, conjugated with \(\mathsf Q^{1/2}\), would have a norm less than \(e^{\mathsf l}(e^{\mathsf s}+e^{\mathsf l})\le2e^{\mathsf s+\mathsf l}\), and therefore \(\log\mathsf H(\mathsf Q)<2(q-1)(\mathsf s+\mathsf l+1)<\mathsf L_1\), a contradiction. We use (5.8) with this \(k\). Let \(T\subset\mathsf K_{g+1}\setminus\{k\}\), \(T'=T\cup\{k\}\), and let \(\mathsf Q_T=\sum_i\tau_i\mathsf w_i\mathsf w_i^T\), \(\mathsf Q_{T'}=\sum_i\tau'_i\mathsf w_i\mathsf w_i^T\) as in (1), and \(\rho_i=\tau_i'/\tau_i\). Then \(\ell_T=\sum_i\max\{\log\rho_i,0\}\), and the \(\rho_i\) are the eigenvalues of \(\mathsf Q_T^{-1}\mathsf Q_{T'}\). As diagonal matrices commute,

\[ \mathsf Q_T^{-1}\mathsf Q_{T'}=\Theta_T\bigl(\mathsf Q^{-1}\Theta_k^{-1}\mathsf Q\,\Theta_k^{-1}\bigr)\Theta_T^{-1} . \]

So the \(\rho_i\) do not depend on \(T\); they are the eigenvalues of \(\mathsf M\mathsf M^T\) with \(\mathsf M=\mathsf Q^{-1/2}\Theta_k^{-1}\mathsf Q^{1/2}=(\mathsf Q^{-1/2}\Theta_k\mathsf Q^{1/2})^{-1}\). Hence \(\min_i\rho_i\le e^{-2\mathsf s}\), and \(\sum_i\log\rho_i=-2\sum_i\log\vartheta_{ik}\ge-2q\mathsf l\). It follows that

\[ \ell_T=\sum_i\log\rho_i+\sum_i\max\{-\log\rho_i,0\}\ge2\mathsf s-2q\mathsf l\ge\frac{\mathsf L_1}q-4q\mathsf l , \]

and by (4) \(\mathsf G_T\ge\frac1{50q^2}\bigl(\frac{\mathsf L_1}q-8q^2\mathsf l\bigr)\ge\frac{\mathsf L_1}{100q^3}\). Now the assertion follows from (5.8), because \(\mathsf L_1\ge1600\,q^3n_0\mathsf l\).

*(6) The other ellipsoids.* *If \(\mathsf Q\in\mathcal Q_{g+1}\) and \(\log\mathsf H(\mathsf Q)<\mathsf L_1\), then \(\Psi_{g+1}(\mathsf Q)\le\frac1{\mathsf L_0}(\mathsf L_1+h_{g+1}+\log2q)\).* If \(\mathsf Q_{ii}<e^{-h_{g+1}}\) for some \(i\), then \((\mathsf v_{g+1})_i^2\le\mathsf Q_{ii}\langle\mathsf v_{g+1},\mathsf Q^{-1}\mathsf v_{g+1}\rangle\), by the inequality of Cauchy and Schwarz, and so \(\mathsf v_{g+1}\notin\mathsf Q\) for all \(S\); hence \(\Psi_{g+1}(\mathsf Q)\le0\). Otherwise \((\mathsf Q^{-1})_{ii}\le\mathsf H(\mathsf Q)/\mathsf Q_{ii}\le e^{\mathsf L_1+h_{g+1}}\) for all \(i\). So \(\|\mathsf Q^{-1}\|\le\operatorname{tr}\mathsf Q^{-1}\le e^{-s_-}\) with \(s_-=-(\mathsf L_1+h_{g+1}+\log q)>-\mathsf L_0\), all eigenvalues of \(\mathsf Q\) are at least \(e^{s_-}\), and \(\mathsf n_{\mathsf Q}(s)\ge q(1+e^{s-s_-})^{-1}\). As \(\mathsf p\) is concave with \(\mathsf p(0)=0\), \(\mathsf p(q)=1\),

\[ \mathsf F(\mathsf Q)\ge\int_{-\mathsf L_0}^{s_-}\frac{ds}{1+e^{s-s_-}}\ge\mathsf L_0+s_--\log2 , \]

and \(\Psi_{g+1}(\mathsf Q)\le1-\frac{\mathsf F(\mathsf Q)}{\mathsf L_0}\le\frac1{\mathsf L_0}(\mathsf L_1+h_{g+1}+\log2q)\).

*(7) End of the proof.* By (5) and (6) \(\mathsf a^*_{g+1}\le\max\bigl\{\mathsf a^*_g-\frac{\mathsf L_1}{400q^3\mathsf L_0},\ \frac1{\mathsf L_0}(\mathsf L_1+h_{g+1}+\log2q)\bigr\}\). Since \(\mathsf a^*_0\le1\) and \(n\,\frac{\mathsf L_1}{400q^3\mathsf L_0}=\frac{3200\,m^4}{400\,q^3\cdot8m}\ge1\), we get \(\mathsf a_n^*\le\frac1{\mathsf L_0}(\mathsf L_1+h_n+\log2q)\). Let \(b\) be a unit vector and

\[ \mathsf Q=e^{h_n-\mathsf L_0}\,bb^T+2q\,e^{h_n}(1-bb^T)\in\mathcal Q_n . \]

If \(\mathsf v_n\notin\mathsf Q\), then \(1<e^{\mathsf L_0-h_n}\langle b,\mathsf v_n\rangle^2+\frac1{2q}e^{-h_n}\|\mathsf v_n\|^2\le e^{\mathsf L_0}\langle b,\mathsf v_n\rangle^2+\frac12\), so \(|\langle b,\mathsf v_n\rangle|>\frac12e^{-\mathsf L_0/2}\). We have \(\mathsf n_{\mathsf Q}(s)=(1+e^{s+\mathsf L_0-h_n})^{-1}+(q-1)(1+e^{s-h_n-\log2q})^{-1}\). For \(s\le h_n+\log2q\) we use \(\mathsf p(q-1+y)\le\mathsf p(q-1)+\frac{3y}{2q}\), and for larger \(s\) we use \(\mathsf p(y)\le\frac{3y}{2q}\). This gives

\[ \mathsf F(\mathsf Q)\le\mathsf p(q-1)\,(\mathsf L_0+h_n+\log2q)+\frac3{2q}\bigl[h_n+\log2+(q-1)\log2\bigr]\le\Bigl(1-\frac1{2q}\Bigr)\mathsf L_0+2h_n+\log2q+2 . \]

Therefore

\[ \mathbb P(\mathsf v_n\in\mathsf Q)=\Psi_n(\mathsf Q)+\frac{\mathsf F(\mathsf Q)}{\mathsf L_0}\le1-\frac1{2q}+\frac{\mathsf L_1+3h_n+2\log2q+2}{\mathsf L_0}\le1-\frac1{2q}+\frac{2\mathsf L_1}{8m\mathsf L_1}\le1-\frac1{4q} . \]

This proves (5.5). \(\square\)

### 5.3 Many energies

Let \(e_1=(1,0)^T\), \(e_2=(0,1)^T\).

**Lemma 8 (many energies).** *Assume (S\(_c\)). There is \(c_{10}\in(0,1]\), which depends only on \(\varrho\), and for every \(\mathsf a\ge1\) there is \(C_{11}<\infty\), which depends only on \(\mathsf a,\varrho\), with the following property. Let \(q,m,G\) be integers and \(N\) a real number with*

\[ 1\le q\le m,\qquad m\ge2,\qquad N\ge C_{11}m^3,\qquad G\ge C_{11}m^{10}\log N . \]

*Let \(\lambda_1,\dots,\lambda_q\in\mathsf I\) with \(|\lambda_i-\lambda_j|\ge N^{-\mathsf a}\) for \(i\ne j\), let \(\mathfrak g_1,\dots,\mathfrak g_q\in[-N^{\mathsf a},N^{\mathsf a}]\), \(\mathcal L\in\mathbb R\), \(\beta_1,\dots,\beta_q\in\mathbb R\) and \(\omega=\max_i|\beta_i|>0\). Let \(w=(w_1,\dots,w_G)\) be independent with distribution \(\varrho\), and*

\[ \binom{u_i^+}{u_i^0}=A_{\lambda_i}(w)^{-1}\binom01,\qquad X=\mathcal L+\sum_{i=1}^q\frac{\beta_i\,u_i^+}{u_i^0+\mathfrak g_iu_i^+} , \]

*where \(X=\infty\) if one of the denominators is 0. Then \(\ \mathbb P\bigl(|X|\ge N^{-C_{11}m^{10}}\,\omega\bigr)\ge\frac{c_{10}}m\).*

*Proof.* In this proof \(C\) denotes constants that depend only on \(\varrho\), and \(C(\mathsf a)\) constants that depend only on \(\mathsf a,\varrho\). By choosing \(C_{11}\) large we may assume that \(N\) and \(N/m^3\) are as large as we want, depending on \(\mathsf a\) and \(\varrho\).

*Parameters.* As \(\varrho\) is not concentrated in one point, there are \(d_0,c_0\in(0,1]\), which depend only on \(\varrho\) and are used only in this proof (they are not the numbers \(d_0\) in (0.3) and \(c_0\) in (0.6)), such that \(\mathbb P(|v-v'|\ge d_0)\ge c_0\) if \(v,v'\) are independent with distribution \(\varrho\). Let \(h,p_2,c_5,C_8\) be as in Lemma 6, \(p_3=c_0p_2\), and

\[ \mathsf a_0=\frac2{c_4},\quad\delta_0=N^{-\mathsf a_0},\quad\mathsf a_0'=\mathsf aC_8+4\mathsf a_0+1,\quad\delta_1=N^{-\mathsf a_0'},\quad\Theta_*=\frac{M_0^2}{\delta_0^2},\quad\mathsf l=\max\Bigl\{1,\log\Theta_*,\log\frac1{\delta_1}\Bigr\}, \]

\[ n=3200\,m^4,\quad n_0=\Bigl\lceil\frac1{p_3}\log\frac{12800\,m^6}{c_0}\Bigr\rceil,\quad r=nn_0,\quad\mathsf L_0=160000\,m^5n_0\mathsf l,\quad d=\lceil\mathsf a_0''\,m^5\log(2m)\log N\rceil . \]

Here \(c_4\) is the number in Lemma 1(c), and \(\mathsf a_0''=\mathsf a_0''(\mathsf a,\varrho)\) is so large that \(d\ge h+1\), \(d\ge\mathsf a_0\log N\), \(c_1d\ge2\log N\), and that with \(\varepsilon_1=(2M_0/\delta_0)^re^{-2g_1d}\)

\[ \frac{3\,\varepsilon_1}{\delta_0}\,m\,\Theta_*^{\,r}\le\tfrac14\,e^{-\mathsf L_0/2} . \tag{5.9}\]

This is possible, because \(\log\frac1{\delta_0}\), \(\log\frac1{\delta_1}\), \(\log\Theta_*\) and \(\mathsf l\) are at most \(C(\mathsf a)\log N\), and \(n_0\le C\log(2m)\); so \(r\log\frac{2M_0}{\delta_0}\), \(r\log\Theta_*\) and \(\mathsf L_0\) are at most \(C(\mathsf a)m^5\log(2m)\log N\). In particular \(\frac{\varepsilon_1}{\delta_0}\le\frac1{12}\). Let \(\mathsf x_k=k(d+1)\) for \(0\le k\le r+1\), and \(y=\mathsf x_{r+1}\). Between these sites there are the segments \(I_k=[\mathsf x_{k-1}+1,\mathsf x_k-1]\), \(1\le k\le r+1\), with \(d\) points each. We have \(y=(r+1)(d+1)\le C(\mathsf a)m^9(\log2m)^2\log N\le C(\mathsf a)m^{10}\log N\), so \(G-y\ge\mathsf a_0\log N\) if \(C_{11}\) is large.

*Step 1: resampling.* Let \(w'_{\mathsf x_1},\dots,w'_{\mathsf x_{r+1}}\) be independent with distribution \(\varrho\), and independent of \(w\). For \(S\subset\{1,\dots,r+1\}\) let \(w^S\) arise from \(w\) if \(w_{\mathsf x_k}\) is replaced by \(w'_{\mathsf x_k}\) for all \(k\in S\), and let \(X^S\) be the number \(X\) for \(w^S\). Each \(w^S\) has the same distribution as \(w\). So if \(\tilde S\) is a random subset of \(\{1,\dots,r+1\}\) that is independent of \(w,w'\) and has each of the \(2^{r+1}\) values with the same probability, then

\[ \mathbb P(|X|\ge\delta)=\mathbb P(|X^{\tilde S}|\ge\delta)\qquad\text{for every }\delta>0 . \tag{5.10}\]

*Step 2: a change at the site \(y\).* Let \(\phi_i^S\) be the solution of \(\phi(z+1)+\phi(z-1)+w^S_z\phi(z)=\lambda_i\phi(z)\), \(1\le z\le G\), with \(\phi_i^S(G+1)=0\), \(\phi_i^S(G)=1\). By (1.2) \(u_i^+=\phi_i^S(1)\) and \(u_i^0=\phi_i^S(0)\), if \(w^S\) takes the place of \(w\). For \(z\ge y\) the numbers \(\phi_i^S(z)\) do not depend on \(S\); we write \(\phi_i(z)\). Let

\[ \mathcal U_i^S=\phi_i^S(0)+\mathfrak g_i\,\phi_i^S(1),\qquad\mathbf c_i=\binom1{-\mathfrak g_i},\qquad\eta_i(v)=\binom{(\lambda_i-v)\phi_i(y)-\phi_i(y+1)}{-\phi_i(y)} . \]

Let \(\chi\) be the solution of the same equation as \(\phi_i^S\) with \((\chi(1),\chi(0))^T=\mathbf c_i\). The Wronskian \(\chi(z+1)\phi_i^S(z)-\chi(z)\phi_i^S(z+1)\) is constant. For \(z=0\) it is \(\mathcal U_i^S\). For \(z=y-1\) it is \(\chi(y)\phi_i^S(y-1)-\chi(y-1)\phi_i(y)\), and \(\phi_i^S(y-1)=(\lambda_i-w^S_y)\phi_i(y)-\phi_i(y+1)\). So

\[ \mathcal U_i^S=\bigl\langle A_{\lambda_i}(w_1^S,\dots,w^S_{y-1})\,\mathbf c_i,\ \eta_i(w^S_y)\bigr\rangle . \tag{5.11}\]

Now let \(S\subset\{1,\dots,r\}\) and \(S'=S\cup\{r+1\}\), and suppose that no \(\mathcal U_i^S,\mathcal U_i^{S'}\) is 0. We have

\[ \frac{\phi_i^{S'}(1)}{\mathcal U_i^{S'}}-\frac{\phi_i^S(1)}{\mathcal U_i^S}=\frac{\phi_i^{S'}(1)\,\phi_i^S(0)-\phi_i^S(1)\,\phi_i^{S'}(0)}{\mathcal U_i^S\,\mathcal U_i^{S'}} . \]

The numerator is a Wronskian, too. It is constant on \([0,y-1]\), and its value at \(y-1\) is \(\phi_i(y)\bigl(\phi_i^S(y-1)-\phi_i^{S'}(y-1)\bigr)=(w'_y-w_y)\,\phi_i(y)^2\). So

\[ X^{S'}-X^S=(w'_y-w_y)\sum_i\frac{\beta_i\,\phi_i(y)^2}{\mathcal U_i^S\,\mathcal U_i^{S'}} . \tag{5.12}\]

*Step 3: the good event.* Let \(D_{ik}\) be the product of the matrices \(A_{\lambda_i}(w_z)\), \(z\in I_k\) (as always, the matrix for the smallest \(z\) stands on the right). Let \(a_{ik}\) be the unit vector in the direction of \(D_{ik}e_1\) for \(k\ge2\), and in the direction of \(D_{i1}\mathbf c_i\) for \(k=1\). Let \(a^*_{ik}\) be the unit vector in the direction of \(D_{ik}^Te_1\). For \(1\le k\le r\) and \(v\in\mathbb R\) let \(\tau_{ik}(v)=\langle a^*_{i,k+1},A_{\lambda_i}(v)a_{ik}\rangle\), and

\[ \vartheta_{ik}=\frac{\tau_{ik}(w_{\mathsf x_k})^2}{\tau_{ik}(w'_{\mathsf x_k})^2} . \]

Let \(\mathcal G\) be the event that the following is true for all \(i\).

(G1) \(\|D_{ik}e_1\|\ge e^{g_1d}\) and \(\|D_{ik}^Te_1\|\ge e^{g_1d}\) for \(2\le k\le r+1\).

(G2) \(|\langle e_1,a_{ik}\rangle|\ge\delta_0\) for \(1\le k\le r+1\).

(G3) \(|\tau_{ik}(w_{\mathsf x_k})|\ge\delta_0\) and \(|\tau_{ik}(w'_{\mathsf x_k})|\ge\delta_0\) for \(1\le k\le r\).

(G4) \(|\phi_i(y)|\ge\delta_0\,\|(\phi_i(y+1),\phi_i(y))\|\), and \(|\langle a_{i,r+1},\eta_i(v)\rangle|\ge\delta_0\|\eta_i(v)\|\) for \(v=w_y\) and \(v=w'_y\).

(G5) \(|w_y-w'_y|\ge d_0\).

(G6) For every \(j\ne i\) and every \(g\in\{1,\dots,n\}\) there is \(k\in\mathsf K_g=\{(g-1)n_0+1,\dots,gn_0\}\) with \(|\vartheta_{ik}-\vartheta_{jk}|\ge\delta_1\).

*Claim: \(\mathbb P(\mathcal G)\ge\frac{c_0}2\).* By Lemma 1(b) condition (G1) fails with probability at most \(2qrC_1e^{-c_1d}\le CmrN^{-2}\). By Lemma 1(c) with \(\delta=\delta_0\), \(\delta_0^{c_4}=N^{-2}\), (G2) fails with probability at most \(CmrN^{-2}\); here and in the following we use that the intervals have at least \(\mathsf a_0\log N\) points. For (G3) we fix \(a_{ik}\) and \(v=w_{\mathsf x_k}\) or \(v=w'_{\mathsf x_k}\). The vector \(A_{\lambda_i}(v)a_{ik}\) has a norm at least \(M_0^{-1}\), and \(a^*_{i,k+1}\) is independent of it. So by Lemma 1(c) with \(\delta=M_0\delta_0\) (G3) fails with probability at most \(CmrN^{-2}\). For (G4) let \(D\) be the product of the \(A_{\lambda_i}(w_z)\), \(y<z\le G\). Then \((\phi_i(y+1),\phi_i(y))^T=D^{-1}e_2=\mathsf J^{-1}D^T\mathsf Je_2=-\mathsf J^{-1}D^Te_1\). So \(\phi_i(y)=\langle e_1,D^Te_1\rangle\) and \(\|(\phi_i(y+1),\phi_i(y))\|=\|D^Te_1\|\), and Lemma 1(c) can be applied. The vectors \(\eta_i(w_y),\eta_i(w'_y)\) are different from 0 and depend only on \(w_z\), \(z\ge y\), and \(w'_y\). So \(a_{i,r+1}\) is independent of them, and again Lemma 1(c) can be applied. (G4) fails with probability at most \(CmN^{-2}\). (G5) is true with probability at least \(c_0\).

It remains to consider (G6). Fix \(i\ne j\). For \(1\le k\le r\) let \(\mathsf z_i=A_{\lambda_i}(w_{\mathsf x_k})a_{ik}\), \(\mathsf z_i'=A_{\lambda_i}(w'_{\mathsf x_k})a_{ik}\), and in the same way \(\mathsf z_j,\mathsf z_j'\), and let

\[ f(\zeta,\zeta')=\langle\zeta,\mathsf z_i\rangle^2\langle\zeta',\mathsf z'_j\rangle^2-\langle\zeta,\mathsf z'_i\rangle^2\langle\zeta',\mathsf z_j\rangle^2 . \]

This is an element of \(\mathcal P\). If (G3) is true, then \(\vartheta_{ik}-\vartheta_{jk}=f(a^*_{i,k+1},a^*_{j,k+1})\,\tau_{ik}(w'_{\mathsf x_k})^{-2}\tau_{jk}(w'_{\mathsf x_k})^{-2}\), and hence

\[ |\vartheta_{ik}-\vartheta_{jk}|\ge M_0^{-4}\,\bigl|f(a^*_{i,k+1},a^*_{j,k+1})\bigr| . \]

Let \(\mathcal D_k\) be the event that the right-hand side is at least \(\delta_1\), and let \(\mathfrak A_k\) be the \(\sigma\)-algebra generated by all \(w_z\) with \(z<\mathsf x_k\) and all \(w'_{\mathsf x_l}\) with \(l<k\). Then \(\mathcal D_k\in\mathfrak A_{k+1}\). We show that

\[ \mathbb P(\mathcal D_k\mid\mathfrak A_k)\ge p_3\qquad\text{if }|\langle e_1,a_{ik}\rangle|\ge\delta_0 . \tag{5.13}\]

The vectors \(a_{ik},a_{jk}\) are determined by \(\mathfrak A_k\). With probability at least \(c_0\) we have \(|w_{\mathsf x_k}-w'_{\mathsf x_k}|\ge d_0\). We fix these two numbers. For \(a_{ik}=(\alpha,\alpha')^T\) and \(v,v'\in\mathbb R\) the vectors \(A_{\lambda_i}(v)a_{ik}=((\lambda_i-v)\alpha-\alpha',\alpha)^T\) and \(A_{\lambda_i}(v')a_{ik}\) have the determinant \((v'-v)\alpha^2\). So \(|\det(\mathsf z_i,\mathsf z_i')|\ge d_0\delta_0^2\). If \(\zeta\) is a unit vector orthogonal to \(\mathsf z_i'\), then \(|\langle\zeta,\mathsf z_i\rangle|=|\det(\mathsf z_i,\mathsf z_i')|/\|\mathsf z_i'\|\ge d_0\delta_0^2/M_0\), and with \(\zeta'=\mathsf z_j'/\|\mathsf z_j'\|\) we get

\[ \|f\|\ge|f(\zeta,\zeta')|=\langle\zeta,\mathsf z_i\rangle^2\|\mathsf z_j'\|^2\ge d_0^2\delta_0^4M_0^{-4} . \]

Let \(\tilde w\) be the vector of the first \(h\) of the numbers \(w_z\), \(z\in I_{k+1}\). We also fix the other \(w_z\), \(z\in I_{k+1}\). Then \(D_{i,k+1}^Te_1\) is a positive multiple of \(A_{\lambda_i}(\tilde w)^T\xi_i\) with a fixed unit vector \(\xi_i\), and \(\|A_{\lambda_i}(\tilde w)^T\xi_i\|\le M_0^h\); the same is true for \(j\). By Lemma 6 with \(\gamma=N^{-\mathsf a}\), with probability at least \(p_2\) with respect to \(\tilde w\)

\[ \bigl|f(a^*_{i,k+1},a^*_{j,k+1})\bigr|\ge M_0^{-4h}\bigl|f\bigl(A_{\lambda_i}(\tilde w)^T\xi_i,A_{\lambda_j}(\tilde w)^T\xi_j\bigr)\bigr|\ge M_0^{-4h}c_5N^{-\mathsf aC_8}\|f\|\ge M_0^4\,\delta_1 , \]

if \(N\) is large. This proves (5.13).

Let \(\mathcal D_k'=\mathcal D_k\cup\{|\langle e_1,a_{ik}\rangle|<\delta_0\}\in\mathfrak A_{k+1}\). By (5.13) \(\mathbb P(\mathcal D_k'\mid\mathfrak A_k)\ge p_3\) for all \(k\). So for one \(g\) the probability that none of the \(n_0\) events \(\mathcal D_k'\), \(k\in\mathsf K_g\), occurs is at most \((1-p_3)^{n_0}\le e^{-p_3n_0}\le\frac{c_0}{12800\,m^6}\). There are at most \(\frac{m^2}2\) pairs \(\{i,j\}\) and \(n=3200\,m^4\) numbers \(g\). So with probability at least \(1-\frac{c_0}8\), for every pair and every \(g\) at least one of these events occurs, and if (G2) and (G3) are also true, then (G6) is true. Altogether \(\mathbb P(\mathcal G)\ge c_0-CmrN^{-2}-\frac{c_0}8\ge\frac{c_0}2\), because \(mr\le Cm^6\) and \(N/m^3\) is large. This proves the claim.

*Step 4: a product formula.* Let \(\mathcal G\) occur. For a matrix \(T\in SL_2(\mathbb R)\) with \(t=\langle e_1,Te_1\rangle\ne0\)

\[ T=\frac1t\Bigl((Te_1)(T^Te_1)^T+e_2e_2^T\Bigr) , \]

because \(\det T=1\). For \(T=D_{ik}\), \(k\ge2\), we have \(t\ne0\) by (G2), and with (G1) we get \(D_{ik}=\rho_{ik}\bigl(a_{ik}(a^*_{ik})^T+\mathsf E_{ik}\bigr)\) with \(\rho_{ik}\ne0\) and \(\|\mathsf E_{ik}\|\le e^{-2g_1d}\). Let \(S\subset\{1,\dots,r+1\}\), and \(v_k=w^S_{\mathsf x_k}\) for \(k\le r\). Let \(\mathsf u_1=a_{i1}\) and \(\mathsf u_{k+1}=\bigl(a_{i,k+1}(a^*_{i,k+1})^T+\mathsf E_{i,k+1}\bigr)A_{\lambda_i}(v_k)\mathsf u_k\) for \(1\le k\le r\). We claim that for \(1\le k\le r+1\)

\[ \mathsf u_{k}=\Bigl(\prod_{l<k}\tau_{il}(v_l)\Bigr)(a_{ik}+\mathsf h_{k}),\qquad\|\mathsf h_{k}\|\le\Bigl(\Bigl(\frac{2M_0}{\delta_0}\Bigr)^{k-1}-1\Bigr)e^{-2g_1d} . \]

This is true for \(k=1\) with \(\mathsf h_1=0\). If it is true for some \(k\le r\), then the first formula holds for \(k+1\) with

\[ \mathsf h_{k+1}=\tau_{ik}(v_k)^{-1}\Bigl(\bigl\langle a^*_{i,k+1},A_{\lambda_i}(v_k)\mathsf h_k\bigr\rangle\,a_{i,k+1}+\mathsf E_{i,k+1}A_{\lambda_i}(v_k)(a_{ik}+\mathsf h_k)\Bigr), \]

and by (G3) \(\|\mathsf h_{k+1}\|\le\frac{M_0}{\delta_0}\bigl(2\|\mathsf h_k\|+e^{-2g_1d}\bigr)\le\bigl((\frac{2M_0}{\delta_0})^k-\frac{M_0}{\delta_0}\bigr)e^{-2g_1d}\). This proves the claim. In particular \(\|\mathsf h_{r+1}\|\le\varepsilon_1\). As \(A_{\lambda_i}(w_1^S,\dots,w_{y-1}^S)\mathbf c_i=Z_i\,\mathsf u_{r+1}\) with \(Z_i=\|D_{i1}\mathbf c_i\|\prod_{k=2}^{r+1}\rho_{ik}\ne0\), which does not depend on \(S\), (5.11) and (G4) give

\[ \mathcal U_i^S=Z_i\Bigl(\prod_{k=1}^r\tau_{ik}(w^S_{\mathsf x_k})\Bigr)\bigl\langle a_{i,r+1},\eta_i(w^S_y)\bigr\rangle\,(1+\theta_i^S),\qquad|\theta_i^S|\le\frac{\varepsilon_1}{\delta_0}\le\frac1{12} . \tag{5.14}\]

In particular \(\mathcal U_i^S\ne0\) for all \(i\) and \(S\). Let

\[ b_i=\frac{\beta_i\,\phi_i(y)^2}{Z_i^2\,\prod_{k=1}^r\tau_{ik}(w_{\mathsf x_k})^2\;\langle a_{i,r+1},\eta_i(w_y)\rangle\,\langle a_{i,r+1},\eta_i(w'_y)\rangle} . \]

Inserting (5.14) in (5.12) we get for all \(S\subset\{1,\dots,r\}\), with \(S'=S\cup\{r+1\}\),

\[ X^{S'}-X^S=(w_y'-w_y)\sum_i b_i\,(1+\tilde\theta_i^S)\prod_{k\in S}\vartheta_{ik},\qquad|\tilde\theta_i^S|\le\frac{3\varepsilon_1}{\delta_0} . \tag{5.15}\]

*Step 5: use of Lemma 7.* Let \(w,w'\) be fixed such that \(\mathcal G\) occurs. By (G3) \(\Theta_*^{-1}\le\vartheta_{ik}\le\Theta_*\), so \(\vartheta_{ik}\in[e^{-\mathsf l},e^{\mathsf l}]\), and by (G6), since \(\delta_1\ge e^{-\mathsf l}\), these numbers satisfy the hypotheses of Lemma 7. Let \(i_0\) be an index with \(|b_{i_0}|=\max_i|b_i|\); we have \(b_{i_0}\ne0\), because \(\omega>0\) and \(\phi_i(y)\ne0\) by (G4). We apply Lemma 7 to the vector \((b_1,\dots,b_q)\), whose norm is at least \(|b_{i_0}|\), and to the random set \(S=\tilde S\setminus\{r+1\}\). With probability at least \(\frac1{4q}\ge\frac1{4m}\) with respect to \(\tilde S\) we have \(|\sum_ib_i\prod_{k\in S}\vartheta_{ik}|\ge\frac12e^{-\mathsf L_0/2}|b_{i_0}|\), and then by (5.15), (G5) and (5.9)

\[ \bigl|X^{S\cup\{r+1\}}-X^S\bigr|\ge d_0\Bigl(\tfrac12e^{-\mathsf L_0/2}-\frac{3\varepsilon_1}{\delta_0}\,m\,\Theta_*^{\,r}\Bigr)|b_{i_0}|\ge\frac{d_0}4\,e^{-\mathsf L_0/2}\,|b_{i_0}| . \tag{5.16}\]

*Step 6: conclusion.* Let \(i\) be an index with \(|\beta_i|=\omega\). By (5.14) for \(S=\emptyset\) and \(S=\{r+1\}\) the absolute value of the denominator of \(b_i\) is at most \(2|\mathcal U_i^\emptyset\,\mathcal U_i^{\{r+1\}}|\). By (5.11) \(|\mathcal U_i^S|\le M_0^{y-1}\|\mathbf c_i\|\,\|\eta_i(w_y^S)\|\), where \(\|\mathbf c_i\|\le2N^{\mathsf a}\). Since \((\phi_i(y+1),\phi_i(y))^T=A_{\lambda_i}(v)\,(\phi_i(y),(\lambda_i-v)\phi_i(y)-\phi_i(y+1))^T\), we have \(\|\eta_i(v)\|\le M_0\|(\phi_i(y+1),\phi_i(y))\|\) for \(|v|\le B\). With (G4) it follows that

\[ |b_{i_0}|\ge|b_i|\ge\frac{\omega\,\phi_i(y)^2}{2\bigl(2N^{\mathsf a}M_0^{y}\,\|(\phi_i(y+1),\phi_i(y))\|\bigr)^2}\ge\frac{\omega\,\delta_0^2}{8N^{2\mathsf a}M_0^{2y}} . \]

As \(\mathsf L_0\) and \(y\) are at most \(C(\mathsf a)m^{10}\log N\), the right-hand side of (5.16) is at least \(2N^{-C_{11}m^{10}}\omega\), if \(C_{11}\) is large. So one of the numbers \(|X^S|\), \(|X^{S\cup\{r+1\}}|\) is at least \(N^{-C_{11}m^{10}}\omega\). For given \(S\), \(\tilde S\) is each of the sets \(S\), \(S\cup\{r+1\}\) with probability \(\frac12\). By (5.10) and the claim in Step 3

\[ \mathbb P\bigl(|X|\ge N^{-C_{11}m^{10}}\omega\bigr)\ge\mathbb P(\mathcal G)\cdot\frac1{4m}\cdot\frac12\ge\frac{c_0}{16m} . \]

This proves the lemma with \(c_{10}=\frac{c_0}{16}\). \(\square\)

### 5.4 Parameters and typical potentials

Let \(A\ge1\), \(m\ge2\) and \(R\ge C_*m^{13}\), where \(C_*=C_*(A,\varrho)\) will be large. We may assume \(b=0\). Let \(N=2R+1\), \(\Lambda=[-R,R]\). In the rest of this section \(C\) and all constants with an index may depend on \(A,\varrho\), but not on \(m,R\); only \(\mathsf a_2\) and \(\mathsf a_3\) depend also on \(m\), in the way that is written below. By choosing \(C_*\) large we may assume that \(N\) and \(N/m^{13}\) are larger than any given constant. (Proposition B and Corollary A are used for several intervals, always with this number \(N\).) We choose, in this order:

- \(\mathsf a_1\ge1\) so large that Proposition B holds with \(A+4\) in place of \(A\) and \(\mathsf a_1\) in place of \(a_1\), and that \(\mathsf a_1c_3\ge A+5\) (Lemma 4). Let \(\gamma=N^{-\mathsf a_1}\).
- \(c_{10}\) and \(C_{11}=C_{11}(\mathsf a_1,\varrho)\) as in Lemma 8. Let \(\mathsf a_2=C_{11}m^{10}\) and \(\mathsf a_3=\mathsf a_2+\mathsf a_1+2\).
- \(\mathsf a_4\ge C_{11}+\mathsf a_1\) so large that with \(G=\lceil\mathsf a_4m^{10}\log N\rceil\) and \(\eta=e^{-g_2G}\) we have \(\frac{G-1}2\ge\mathsf D_{A+4}\log N\) (Corollary A) and

\[ \eta\le N^{-1}\gamma^2,\qquad\frac{300\,m\,\eta^2}{\gamma^5}\le N^{-\mathsf a_2-1},\qquad\frac{6G}{\gamma^2}e^{-g_2(G-1)/2}\le N^{-\mathsf a_3}. \tag{5.17}\]

  This is possible with a constant \(\mathsf a_4\), because \(\mathsf a_2,\mathsf a_3\le Cm^{10}\), \(\eta\le N^{-g_2\mathsf a_4m^{10}}\) and \(300m\le N\), and because \(6G\le N\), if \(C_*\) is large enough, depending on \(\mathsf a_4\).
- \(J=\bigl\lceil(A+2m+3)\,\frac m{c_{10}}\log N\bigr\rceil\). Then \((1-\frac{c_{10}}m)^J\le N^{-A-2m-3}\).
- \(C_*\) so large that

\[ (J+1)G+1\le\tfrac R2-1,\qquad\exp\bigl(-C_*m^{12}(\log R)^2\bigr)\le\tfrac14N^{-\mathsf a_2-2}M_0^{-2(J+1)G} . \tag{5.18}\]

  This is possible, because \((J+1)G\le Cm^{12}(\log R)^2\). (For \(R\ge C_*m^{13}\) this is at most \(CC_*^{-12/13}R^{12/13}(\log R)^2\le C'C_*^{-12/13}R\).)

For an integer \(y_0\in[-\frac R2,\frac R2]\) let

\[ z_j=y_0+jG,\quad\Lambda_j=[-R,z_j]\quad(1\le j\le J+1),\qquad\Lambda_j^+=[z_j+1,z_{j+1}]\quad(1\le j\le J). \]

All these intervals are contained in \([-R,R-1]\). For \(\lambda\in\sigma(H_{\Lambda_j})\) let \(\psi^{(j)}_\lambda\) be the normalised eigenvector. *Typical* potentials are those for which the following holds for all \(y_0\) and all \(j\):

(T1) for each of the operators \(H_\Lambda\) and \(H_{\Lambda_j}\), \(1\le j\le J+1\), any two different eigenvalues of this operator have distance at least \(\gamma\);

(T2) the eigenvectors of \(H_\Lambda\) and of \(H_{\Lambda_j^+}\), \(1\le j\le J\), satisfy the estimate of Corollary A for \(A+4\) (with this \(N\));

(T3) \(\operatorname{dist}(\sigma(H_{\Lambda_j}),\sigma(H_{\Lambda_j^+}))\ge\gamma\) for \(1\le j\le J\).

*The potential is typical with probability at least \(1-N^{-A-1}\).* Indeed, there are at most \(N(J+1)\) pairs \((y_0,j)\). So (T1) or (T2) fails with probability at most \((1+2N(J+1))\,2N^{-A-4}\). For one pair \((y_0,j)\), \(H_{\Lambda_j}\) and \(H_{\Lambda_j^+}\) are independent, \(H_{\Lambda_j}\) has at most \(N\) eigenvalues, and \(\Lambda_j^+\) has \(G\ge\mathsf a_1\log N\) points. By Lemma 4 with \(\delta=\gamma\ge e^{-G}\) (T3) fails for this pair with probability at most \(N\,C_5G\,\gamma^{c_3}\le C_5G\,N^{-A-4}\). Since \((J+1)G\le N\), the sum of all these numbers is at most \(CN^{-A-2}\le N^{-A-1}\).

### 5.5 Following a combination from cut to cut

Let the potential be typical. Let \(k\in\mathbb Z^N\), \(0<|k|_1\le m\), \(|x_i|\le\frac R2\) for all \(i\in\operatorname{supp}k=\{i:k_i\ne0\}\), and let \(y_0=\max\{x_i:i\in\operatorname{supp}k\}\). We use the intervals \(\Lambda_j,\Lambda_j^+\) for this \(y_0\). The following statements (i) to (v) hold.

(i) *For \(i\in\operatorname{supp}k\) and \(1\le j\le J+1\) there is exactly one eigenvalue \(\lambda_i^{(j)}\) of \(H_{\Lambda_j}\) with \(|\lambda_i^{(j)}-E_i|\le2\eta\). For fixed \(j\) these numbers are different for different \(i\). For \(\psi=\psi^{(j)}_\lambda\), \(\lambda=\lambda_i^{(j)}\), we have \(|\psi(z_j)|\le\frac{6\eta}\gamma\le\frac\gamma8\).*

*Proof.* As \(z_j-x_i\ge G\ge \mathsf D_{A+4}\log N\), (T2) gives \(|\varphi_i(x)|\le\eta\) for \(x\ge z_j\). Let \(f\) be the restriction of \(\varphi_i\) to \(\Lambda_j\). Then \(\|f\|^2\ge1-N\eta^2\ge\frac12\), and \((H_{\Lambda_j}-E_i)f=-\varphi_i(z_j+1)\delta_{z_j}\) has norm at most \(\eta\). So there is an eigenvalue \(\lambda\) with \(|\lambda-E_i|\le2\eta\). By (5.17) \(2\eta\le\frac\gamma8\), so by (T1) it is unique, and the other eigenvalues have distance at least \(\frac\gamma2\) from \(E_i\). Therefore \(f=\langle\psi,f\rangle\psi+f^\perp\) with \(\|f^\perp\|\le\frac{2\eta}\gamma\), and \(\langle\psi,f\rangle^2\ge\frac12-\frac{4\eta^2}{\gamma^2}\ge\frac14\). So \(|\psi(z_j)|\le2(|f(z_j)|+\|f^\perp\|)\le2(\eta+\frac{2\eta}\gamma)\le\frac{6\eta}\gamma\). If \(i\ne i'\), then \(|E_i-E_{i'}|\ge\gamma>4\eta\), so \(\lambda_i^{(j)}\ne\lambda_{i'}^{(j)}\).

(ii) *For \(1\le j\le J\), \(\lambda_i^{(j+1)}\) is the only eigenvalue of \(H_{\Lambda_{j+1}}\) with distance at most \(\frac\gamma4\) from \(\lambda_i^{(j)}\).* Indeed \(|\lambda_i^{(j+1)}-\lambda_i^{(j)}|\le4\eta\le\frac\gamma4\), and the eigenvalues of \(H_{\Lambda_{j+1}}\) have distances at least \(\gamma\).

Let

\[ \omega_j=\max_{i\in\operatorname{supp}k}\bigl|\psi^{(j)}_{\lambda_i^{(j)}}(z_j)\bigr|^2,\qquad F_j=\sum_ik_i\lambda_i^{(j)}\quad(1\le j\le J+1),\qquad F_\infty=\sum_ik_iE_i . \]

(iii) *\(\omega_{j+1}\le N^{-2\mathsf a_3}\omega_j\) for \(1\le j\le J\).*

*Proof.* We apply Lemma 5 with \(\Lambda_{j+1},\Lambda_j,\Lambda_j^+,z_j\) in place of \(\Lambda,\Lambda',\Lambda'',z\) and with \(\lambda_0=\lambda_i^{(j)}\); this is possible by (T1) and (i). By (ii) the eigenvalue \(E\) in Lemma 5 is \(\lambda_i^{(j+1)}\). Let \(\psi,\varphi\) be the eigenvectors for \(\lambda_i^{(j)},\lambda_i^{(j+1)}\). By Lemma 5(c) \(|\varphi(z_j)|\le\frac3\gamma|\psi(z_j)|\). On \(\Lambda_j^+\) we have \((H_{\Lambda_j^+}-E)\varphi=-\varphi(z_j)\delta_{z_j+1}\), and by (T3) and (ii) \(\operatorname{dist}(E,\sigma(H_{\Lambda_j^+}))\ge\frac\gamma2\). Let \(\chi_l\) be the normalised eigenvectors of \(H_{\Lambda_j^+}\). For each \(l\) one of the points \(z_j+1\), \(z_{j+1}\) has distance at least \(\frac{G-1}2\ge \mathsf D_{A+4}\log N\) from the centre of \(\chi_l\). So

\[ |\varphi(z_{j+1})|\le|\varphi(z_j)|\,\frac2\gamma\sum_l|\chi_l(z_{j+1})\chi_l(z_j+1)|\le\frac3\gamma|\psi(z_j)|\cdot\frac2\gamma\,G\,e^{-g_2(G-1)/2}\le N^{-\mathsf a_3}|\psi(z_j)|. \]

(iv) *\(\omega_j\ge\frac14N^{-1}M_0^{-2(J+1)G}\) for \(1\le j\le J+1\).*

*Proof.* Let \(i\in\operatorname{supp}k\) with \(x_i=y_0\); then \(|\varphi_i(y_0)|\ge N^{-1/2}\). In the notation of the proof of (i), \(\varphi_i(y_0)=\langle\psi,f\rangle\psi(y_0)+f^\perp(y_0)\), so \(|\psi(y_0)|\ge N^{-1/2}-\frac{2\eta}\gamma\ge\frac12N^{-1/2}\). By (1.2) and \(\psi(z_j+1)=0\), \((\psi(y_0+1),\psi(y_0))^T=A_{[y_0+1,z_j]}(\lambda)^{-1}(0,\psi(z_j))^T\). So \(|\psi(y_0)|\le M_0^{jG}|\psi(z_j)|\).

(v) *\(|F_j-F_\infty|\le\frac{2m}\gamma\,\omega_j\) for \(1\le j\le J+1\).* This follows from Lemma 5(a) with \(\Lambda_j\), \([z_j+1,R]\) and \(z_j\) in place of \(\Lambda',\Lambda'',z\), because \(E_i\) is an eigenvalue of \(H_\Lambda\) with \(|E_i-\lambda_i^{(j)}|\le2\eta\le\frac\gamma4\).

### 5.6 A small combination is unlikely

Fix \(y_0\). Let \(\mathfrak F_j\) be the \(\sigma\)-algebra generated by \((V_x)_{x\le z_j}\). A *combination* on \(\Lambda_j\) is a function \(\mathbf k:\sigma(H_{\Lambda_j})\to\mathbb Z\) with \(0<\sum_\lambda|\mathbf k(\lambda)|\le m\). Let \(\mathbf k^{(1)}\) be a combination on \(\Lambda_1\) that is given by a fixed integer vector, if the eigenvalues of \(H_{\Lambda_1}\) are numbered in increasing order. We define \(\mathbf k^{(j)}\) for \(j\ge2\) recursively. Suppose that \(\mathbf k^{(j)}\) is defined, that for every \(\lambda\in\operatorname{supp}\mathbf k^{(j)}\) there is exactly one eigenvalue \(\tau(\lambda)\) of \(H_{\Lambda_{j+1}}\) with \(|\tau(\lambda)-\lambda|\le\frac\gamma4\), and that \(\tau\) is injective on \(\operatorname{supp}\mathbf k^{(j)}\). Then \(\mathbf k^{(j+1)}(\tau(\lambda))=\mathbf k^{(j)}(\lambda)\) for these \(\lambda\), and \(\mathbf k^{(j+1)}=0\) elsewhere. Otherwise \(\mathbf k^{(j+1)}\) and all later combinations are not defined. So \(\mathbf k^{(j)}\), written as an integer vector with respect to the increasing order of the eigenvalues of \(H_{\Lambda_j}\), and the event that it is defined are determined by \((V_x)_{x\le z_j}\). They are \(\mathfrak F_j\)-measurable, because the ordered eigenvalues are continuous functions of the potential.

Let \(\mathcal E_j\in\mathfrak F_j\) be the event that \(\mathbf k^{(j)}\) is defined and that different eigenvalues of \(H_{\Lambda_j}\) have distance at least \(\gamma\). On \(\mathcal E_j\), \(1\le j\le J\), let \(\mathcal S=\operatorname{supp}\mathbf k^{(j)}\), so \(\#\mathcal S\le m\), and for \(\lambda\in\mathcal S\)

\[ \psi_\lambda=\psi^{(j)}_\lambda,\qquad\mathfrak g_\lambda=\sum_{\lambda'\ne\lambda}\frac{\psi_{\lambda'}(z_j)^2}{\lambda'-\lambda},\qquad\binom{u_\lambda^+}{u_\lambda^0}=A_{\Lambda_j^+}(\lambda)^{-1}\binom01 , \]

where \(\lambda'\) runs through all eigenvalues of \(H_{\Lambda_j}\) different from \(\lambda\), and \(\psi_{\lambda'}=\psi^{(j)}_{\lambda'}\). Let

\[ \omega=\max_{\lambda\in\mathcal S}\psi_\lambda(z_j)^2,\qquad\mathcal L=\sum_{\lambda\in\mathcal S}\mathbf k^{(j)}(\lambda)\,\lambda,\qquad X_j=\mathcal L+\sum_{\lambda\in\mathcal S}\frac{\mathbf k^{(j)}(\lambda)\,\psi_\lambda(z_j)^2\,u_\lambda^+}{u_\lambda^0+\mathfrak g_\lambda u_\lambda^+} , \tag{5.19}\]

with \(X_j=\infty\) if a denominator is 0, and let \(\mathcal B_j\) be the event that \(\mathcal E_j\) occurs and \(|X_j|<N^{-\mathsf a_2}\,\omega\). Then \(\mathcal B_j\in\mathfrak F_{j+1}\): with the notation in the proof of Lemma 2, \(\psi_\lambda(z_j)^2=P_{[-R,z_j-1]}(\lambda)/P_{[-R,z_j]}'(\lambda)\) (derivative with respect to \(e\)), the eigenvalues, in increasing order, are continuous functions of the potential, and the numbers \(\mathfrak g_\lambda\) are given by these quantities.

*Claim 1.* \(\mathbb P(\mathcal B_j\mid\mathfrak F_j)\le1-\frac{c_{10}}m\) *for \(1\le j\le J\).*

*Proof.* We may assume that \(\mathcal E_j\) occurs. If \((V_x)_{x\le z_j}\) is fixed, then \(\mathcal S\), \(\mathcal L\), \(\mathfrak g_\lambda\) and \(\beta_\lambda=\mathbf k^{(j)}(\lambda)\psi_\lambda(z_j)^2\) are fixed. The numbers \(\lambda\in\mathcal S\) belong to \(\mathsf I\) and have mutual distances at least \(\gamma=N^{-\mathsf a_1}\). We have \(|\mathfrak g_\lambda|\le\frac1\gamma=N^{\mathsf a_1}\), because \(\sum_{\lambda'}\psi_{\lambda'}(z_j)^2=1\) and the gaps are at least \(\gamma\). Moreover \(\max_\lambda|\beta_\lambda|\ge\omega>0\), because \(|\mathbf k^{(j)}(\lambda)|\ge1\) on \(\mathcal S\), and because an eigenvector of \(H_{\Lambda_j}\) cannot vanish at the end point \(z_j\). The \(G\) numbers \(V_x\), \(x\in\Lambda_j^+\), are independent of \(\mathfrak F_j\). The inequality \(|X_j|<N^{-\mathsf a_2}\omega\) implies \(|X_j|<N^{-\mathsf a_2}\max_\lambda|\beta_\lambda|\). So Lemma 8 with \(\mathsf a=\mathsf a_1\) gives the claim; recall that \(\mathsf a_2=C_{11}m^{10}\), \(G\ge C_{11}m^{10}\log N\) and that \(N/m^3\) is large.

*Claim 2.* *Let \(0<\kappa\le\exp(-C_*m^{12}(\log R)^2)\), let the potential be typical, and let \(k\) be as in 5.5 with \(|\sum_ik_iE_i|<\kappa\). Let \(y_0=\max\{x_i:i\in\operatorname{supp}k\}\), and let \(\mathbf k^{(1)}\) be the combination on \(\Lambda_1\) with \(\mathbf k^{(1)}(\lambda_i^{(1)})=k_i\) for \(i\in\operatorname{supp}k\) and \(\mathbf k^{(1)}=0\) elsewhere. Then \(\mathcal B_j\) occurs for all \(1\le j\le J\).*

*Proof.* By (i) and (ii) in 5.5, \(\mathbf k^{(j)}\) is defined for \(1\le j\le J+1\), and \(\mathbf k^{(j)}(\lambda_i^{(j)})=k_i\). So \(\mathcal E_j\) occurs, \(\omega=\omega_j\) and \(\mathcal L=F_j\). As in the proof of (iii) we apply Lemma 5 to \(\Lambda_{j+1},\Lambda_j,\Lambda_j^+,z_j\). It shows that the denominators in (5.19) are not 0, and that

\[ \Bigl|\lambda_i^{(j+1)}-\lambda_i^{(j)}-\psi_\lambda(z_j)^2\frac{u_\lambda^+}{u_\lambda^0+\mathfrak g_\lambda u_\lambda^+}\Bigr|\le\frac8{\gamma^3}\,\omega_j^2\qquad(\lambda=\lambda_i^{(j)}). \]

Multiplying by \(k_i\) and summing over \(i\), we get \(|F_{j+1}-X_j|\le\frac{8m}{\gamma^3}\omega_j^2\). By (v) and (iii), \(|F_{j+1}|\le|F_\infty|+|F_{j+1}-F_\infty|\le\kappa+\frac{2m}\gamma\omega_{j+1}\le\kappa+\frac{2m}\gamma N^{-2\mathsf a_3}\omega_j\). By (iv) and (5.18) \(\kappa\le N^{-\mathsf a_2-1}\omega_j\). By (i) and (5.17) \(\frac{8m}{\gamma^3}\omega_j\le\frac{8m\cdot36\,\eta^2}{\gamma^5}\le N^{-\mathsf a_2-1}\). By the definition of \(\mathsf a_3\) also \(\frac{2m}\gamma N^{-2\mathsf a_3}\le N^{-\mathsf a_2-1}\). Altogether

\[ |X_j|\le3N^{-\mathsf a_2-1}\omega_j<N^{-\mathsf a_2}\omega_j . \]

*End of the proof of Proposition C.* For fixed \(y_0\) and \(\mathbf k^{(1)}\) we have \(\mathcal B_j\in\mathfrak F_{j+1}\subset\mathfrak F_J\) for \(j<J\). So Claim 1 gives \(\mathbb P(\mathcal B_1\cap\dots\cap\mathcal B_J)\le(1-\frac{c_{10}}m)\,\mathbb P(\mathcal B_1\cap\dots\cap\mathcal B_{J-1})\le\dots\le(1-\frac{c_{10}}m)^J\le N^{-A-2m-3}\). There are at most \(N\) numbers \(y_0\), and for each of them at most \((2N+1)^m\) combinations \(\mathbf k^{(1)}\), because an integer vector with \(|\cdot|_1\le m\) is a sum of \(m\) vectors, each of which is 0 or, up to the sign, a unit coordinate vector. In Claim 2 the pair \((y_0,\mathbf k^{(1)})\) depends on the potential, but it is always one of these fixed pairs. By Claim 2 the probability that there is \(k\) with \(0<|k|_1\le m\), \(|x_i|\le\frac R2\) on \(\operatorname{supp}k\) and \(|\sum_ik_iE_i|<\kappa\) is at most

\[ N^{-A-1}+N(2N+1)^mN^{-A-2m-3}\le N^{-A-1}+N^{-A-2}\le2N^{-A-1}\le R^{-A} , \]

because \(2N+1\le N^2\). \(\square\)

*Remarks.* (1) For \(|\operatorname{supp}k|=1\) the statement contains a lower bound for single eigenvalues \(|E_i|\), and for \(k\) with one entry \(1\) and one entry \(-1\) a weak form of Proposition B. (2) The proof uses only that \(x_i\le b+\frac R2\) on \(\operatorname{supp}k\) (in 5.4 let \(y_0\) run through the integers of \([-R,\frac R2]\); there are at most \(N\) of them); by reflection the condition \(x_i\ge b-\frac R2\) on \(\operatorname{supp}k\) is also sufficient (as centre one can take any point at which \(|\varphi_i|\) is maximal). (3) Let \(E\) be a random variable that depends only on the \(V_x\) with \(x\notin\Lambda\), for example a constant. The proposition is also true for \(\sum_ik_iE_i-E\) in place of \(\sum_ik_iE_i\), with the same \(C_*\), which does not depend on \(E\). Indeed, we can condition on these \(V_x\) and replace \(F_j,F_\infty,\mathcal L\) by \(F_j-E,F_\infty-E,\mathcal L-E\): Claim 1 holds for every number \(\mathcal L\), and in Claim 2 only differences and \(|F_\infty|<\kappa\) are used.

## 6. The current through a bond at a good point

From now on we study the nonlinear equation, and we assume only (S). In Sections 6 to 8

\[ i\,\partial_tu=Hu+\lambda|u|^{2p}u,\qquad H=\Delta+V. \tag{6.1}\]

*Reduction to this case.* If \(\varepsilon<0\), replace \(u(x,t)\) by \((-1)^xu(x,t)\); this changes the sign of \(\varepsilon\) and nothing else. If \(\varepsilon>0\), then \(w(x,t)=u(x,t/\varepsilon)\) solves (0.1) with \(1,V/\varepsilon,\lambda/\varepsilon\) in place of \(\varepsilon,V,\lambda\). (S) remains true. The effect on the theorems is discussed at the end of Sections 7 and 8.

**Restriction to bounded values.** For \(B>0\) with \(\varrho([-B,B])>0\) let \(\varrho_B\) be the conditional distribution \(\varrho_B(\cdot)=\varrho(\cdot\cap[-B,B])/\varrho([-B,B])\), and let \(\tau_B=1-\varrho([-B,B])\); \(\tau_B\to0\) as \(B\to\infty\). The numbers \(q_0(\varrho)\) and \(q_0(\varrho_B)\) are defined by (1.4) with the operators \(\mathsf M\) for \(\varrho\) and \(\varrho_B\). These two operators have norms at most 1, and their difference has norm at most \(2\tau_B\), because this is the total variation of \(\varrho-\varrho_B\). So \(|q_0(\varrho_B)-q_0(\varrho)|\le4\tau_B\). By Lemma 1(a) \(q_0(\varrho)<1\). Hence there is \(B_0\ge1\), which depends only on \(\varrho\), such that for all \(B\ge B_0\) we have \(\tau_B\le\frac12\) and \(q_0(\varrho_B)\le\bar q:=\frac12(1+q_0(\varrho))<1\). Then \(\varrho_B\) satisfies (S\(_c\)), because for a point mass \(\mathsf M\) is unitary and the number (1.4) is 1. Let

\[ \bar g=\tfrac12\min\bigl\{1,\tfrac1{24}\log\tfrac1{\bar q}\bigr\}\in(0,\tfrac12]. \]

By the definition of \(g\) in Section 2, *for all \(B\ge B_0\) Proposition A(b) holds for the distribution \(\varrho_B\) with \(\bar g\) in place of \(g\).* The number \(\bar g\) does not depend on \(B\); all other constants may depend on \(B\).

**Good points.** Let \(p,K\ge1\) be integers, \(m=2pK+2\), and let \(B\ge B_0\). For \(s\in(0,\frac12)\) put

\[ \kappa=s^{1/4},\quad\theta=s^{K+2},\quad r=\bigl\lceil\tfrac2{\bar g}\log\tfrac1\theta\bigr\rceil,\quad R=(4K+2)\,r,\quad n=2R+1,\quad\gamma_0=n^{-a_1}, \tag{6.2}\]

where \(a_1\ge1\) is the constant of Proposition B for \(A=4\) and the distribution \(\varrho_B\); so \(a_1\) depends only on \(\varrho\) and \(B\). For \(b\in\mathbb Z\) let \(E_i,\varphi_i,x_i\), \(1\le i\le n\), be the eigenvalues, eigenvectors and centres for the interval \([b-R,b+R]\). The point \(b\) is *good* if

- (V) \(|V_x|\le B\) for all \(x\) with \(|x-b|\le R\);
- (L) \(|\varphi_i(y)|\le\theta\) for all \(i\) and all \(y\in[b-R,b+R]\) with \(|y-x_i|\ge r\);
- (G) \(|E_i-E_l|\ge\gamma_0\) for all \(i\neq l\);
- (N) \(\bigl|\sum_ik_iE_i\bigr|\ge\kappa\) for all \(k\in\mathbb Z^n\) with \(0<|k|_1\le m\) and \(|x_i-b|\le(2K+1)r\) for all \(i\) with \(k_i\ne0\).

This depends only on \((V_x)_{|x-b|\le R}\). So the events "\(b\) is good" for points \(b\) with mutual distances at least \(n\) are independent, and they have the same probability.

**Lemma 9.** *Assume (S), and let \(p\ge1\).*

*(a) For every integer \(K\ge1\) and every \(\zeta\in(0,1]\) there are \(B\ge B_0\) and \(s_*\in(0,\frac12)\), which depend only on \(p,K,\zeta,\varrho\), such that \(\mathbb P(b\text{ is good})\ge s^\zeta\) for \(0<s\le s_*\).*

*(b) Let \(\operatorname{supp}\varrho\subset[-B_1,B_1]\), and take \(B=\max\{B_0,B_1\}\) for all \(K\). There are \(c_6\in(0,1]\) and \(s_*\in(0,\frac12)\), which depend only on \(p,\varrho,B_1\), such that*

\[ \mathbb P(b\text{ is good})\ge\tfrac12\qquad\text{for }0<s\le s_*\text{ and all integers }K\text{ with }1\le K\le c_6\bigl(\log\tfrac1s\bigr)^{1/13} . \]

*Always \(\log\frac1s\le R<n\), and we can choose \(s_*\) such that \(n\le(\log\frac1s)^2\) for all \(s,K\) in (a) and (b).*

*Proof.* Since \(\bar g\le\frac12\), we have \(R\ge r\ge\log\frac1s\). Moreover \(\log\frac1s>\frac23\), so \(8(K+2)\le12(K+2)^2\log\frac1s\) and

\[ n\le(8K+4)\Bigl(\frac{2(K+2)}{\bar g}\log\frac1s+1\Bigr)+1\le\frac{16(K+2)^2}{\bar g}\log\frac1s+8(K+2)\le\frac{30(K+2)^2}{\bar g}\,\log\frac1s . \tag{6.3}\]

This gives the last assertion. Let first \(B\ge B_0\) be arbitrary. Under the condition (V) the random variables \(V_x\), \(|x-b|\le R\), are independent with the distribution \(\varrho_B\). Let \(C_A,N_0,C_*\) be the constants of Proposition A(b), of Proposition B for \(A=4\), and of Proposition C for \(A=4\), all for the distribution \(\varrho_B\). For given \(B\) they do not depend on \(K,s\). Suppose that

\[ C_A(8K+5)\le\Bigl(\log\frac1s\Bigr)^{1/2},\qquad N_0\le\log\frac1s,\qquad C_*m^{13}\le\log\frac1s,\qquad C_*m^{12}(\log R)^2\le\frac14\log\frac1s . \tag{6.4}\]

Then the conditional probability of (L), (G) and (N) is at least \(1-C_Ae^{-\sqrt n/C_A}-n^{-4}-R^{-4}\). Indeed, \(n\le(8K+5)r\), so by (6.4) \(C_A\sqrt n\le\sqrt n\,(\log\frac1s)^{1/2}/(8K+5)\le n/(8K+5)\le r\). As \(e^{-\bar gr/2}\le\theta\), Proposition A(b) gives (L). Proposition B gives (G). Since \((2K+1)r=\frac R2\), \(R\ge\log\frac1s\ge C_*m^{13}\) and \(\kappa=\exp(-\frac14\log\frac1s)\), Proposition C gives (N).

*(b)* Now (V) has probability 1. We have \(m=2pK+2\le4pK\). Let \(c_6=(4p)^{-1}C_*^{-1/13}\), where we may assume \(C_*\ge1\). For \(K\le c_6(\log\frac1s)^{1/13}\) we get \(C_*m^{13}\le\log\frac1s\) and \(C_*m^{12}\le C_*^{1/13}(\log\frac1s)^{12/13}\), and \(\log R\le2\log\log\frac1s\) by the last assertion. So for small \(s\) (6.4) is true for all these \(K\), and the claim follows.

*(a)* Choose \(B\ge B_0\) such that \(\tau_B\le\frac{\zeta\,\bar g}{120(K+2)^2}\). Since \(1-\tau\ge e^{-2\tau}\) for \(0\le\tau\le\frac12\), (6.3) gives \(\mathbb P(\text{(V)})=(1-\tau_B)^n\ge e^{-2\tau_Bn}\ge s^{\zeta/2}\). For fixed \(K,B\) (6.4) is true for small \(s\). So for small \(s\) we have \(\mathbb P(b\text{ is good})\ge\frac12s^{\zeta/2}\ge s^\zeta\). \(\square\)

For \(b\in\mathbb Z\), \(x\in\{b-1,b+1\}\) and \(u\in\ell^2(\mathbb Z)\) let

\[ m_b(u)=\sum_{|y-b|\le R+1}|u(y)|^2,\qquad j_{x\to b}(u)=2\,\mathrm{Im}\bigl(\bar u(b)u(x)\bigr),\qquad n_1=2R+3 . \]

So \(j_{x\to b}\) is the current of the norm from \(x\) to \(b\): by (6.1)

\[ \frac d{dt}|u(b)|^2=j_{b-1\to b}(u)+j_{b+1\to b}(u),\qquad j_{x\to b}=-j_{b\to x}. \tag{6.5}\]

**Lemma 10.** *Let \(b\) be good, \(x\in\{b-1,b+1\}\). Let \(u\) solve (6.1) and let \(|u(y,t)|^2\le\mu\) for \(|y-b|\le R+1\) and \(t\) in a time interval \(I\). Assume*

\[ \Gamma:=2(pK+1)\,n^{p+1}\,|\lambda|\,(n_1\mu)^p/\kappa\ \le\ \tfrac12 . \tag{6.6}\]

*There is a polynomial \(U_{x,b}\) in the variables \(u(y),\bar u(y)\), \(|y-b|\le R\), which depends on \(V,\lambda,p,K,s\), but not on \(u,\mu,I\), such that for \(t\in I\)*

\[ |U_{x,b}(u(t))|\le C_U\,m_b(u(t)),\qquad\Bigl|j_{x\to b}(u(t))+\frac d{dt}U_{x,b}(u(t))\Bigr|\le\delta\,m_b(u(t)), \tag{6.7}\]

\[ C_U=\frac{4n}{\gamma_0},\qquad\delta=\frac{2n}{\gamma_0}\,\Gamma^{K+1}+C_9\,\frac{Kn^{3/2}}{\gamma_0}\,\theta,\qquad C_9=C_9(p). \]

*Proof.* Let \(\Lambda=[b-R,b+R]\). The time \(t\) is always in \(I\), and \(m_b=m_b(u(t))\).

*Step 1: equations of motion.* Put \(a_i=\sum_{y\in\Lambda}\varphi_i(y)u(y)\). Then \(u(y)=\sum_ia_i\varphi_i(y)\) on \(\Lambda\), \(\sum_i|a_i|^2=\sum_{y\in\Lambda}|u(y)|^2\le m_b\), and

\[ i\,\dot a_i=E_ia_i+\lambda h_i+e_i,\qquad h_i=\sum_{y\in\Lambda}\varphi_i(y)|u(y)|^{2p}u(y),\qquad e_i=\varphi_i(b-R)u(b-R-1)+\varphi_i(b+R)u(b+R+1). \tag{6.8}\]

If \(|x_i-b|\le(2K+1)r\), then \(R-|x_i-b|\ge r\), and (L) gives

\[ |e_i|\le2\theta\,m_b^{1/2}\qquad\text{if }|x_i-b|\le(2K+1)r. \tag{6.9}\]

*Step 2: polynomials.* We use polynomials \(F=\sum F_{\alpha\beta}a^\alpha\bar a^\beta\), \(\alpha,\beta\in\mathbb N_0^n\), in \(2n\) independent variables \(a_i,\bar a_i\), which are afterwards evaluated at \(a_i(t)\) and \(\overline{a_i(t)}\). \(F\) has bidegree \((q,q')\) if \(|\alpha|_1=q\), \(|\beta|_1=q'\) for all its monomials. Put \(\|F\|=\sum|F_{\alpha\beta}|\). Then \(\|FG\|\le\|F\|\|G\|\), \(\sum_i\|\partial_{a_i}F\|\le q\|F\|\), \(\sum_i\|\partial_{\bar a_i}F\|\le q'\|F\|\). As \(|a_i|\le m_b^{1/2}\) and \(m_b\le n_1\mu\), the value of \(F\) satisfies

\[ |F|\le\|F\|\,m_b^{(q+q')/2}\le\|F\|\,m_b\,(n_1\mu)^{\frac{q+q'}2-1}\qquad(q+q'\ge2). \tag{6.10}\]

We have \(\sum_i|\varphi_i(y)|\le n^{1/2}\) for each \(y\), and \(\sum_y|\varphi_i(y)|\le n^{1/2}\) for each \(i\). So \(\|h_i\|\le\sum_y|\varphi_i(y)|\,(n^{1/2})^{2p+1}\le n^{p+1}\). The *swap* \(F\mapsto F^*\) exchanges \(a_i\) and \(\bar a_i\) for all \(i\), that is \((F^*)_{\alpha\beta}=F_{\beta\alpha}\). The \(\varphi_i\) are real, so \(h_i\) has real coefficients and \(\bar h_i=h_i^*\). With \(f_k=\sum_ik_iE_i\), (6.8) gives along the solution

\[ \frac d{dt}F=-i\sum_{\alpha,\beta}f_{\alpha-\beta}F_{\alpha\beta}\,a^\alpha\bar a^\beta-i\sum_i\bigl[\partial_{a_i}F\,(\lambda h_i+e_i)-\partial_{\bar a_i}F\,(\lambda\bar h_i+\bar e_i)\bigr]. \tag{6.11}\]

*Step 3: near modes.* For \(j\ge0\) let \(\mathcal N_j=\{i:|x_i-b|\le(2j+1)r\}\). Since \(2\,\mathrm{Im}\,z=-i(z-\bar z)\),

\[ j_{x\to b}=-i\sum_{i,l}\bigl[\varphi_i(b)\varphi_l(x)-\varphi_l(b)\varphi_i(x)\bigr]\,\bar a_ia_l . \tag{6.12}\]

Let \(J_0\) be the part of this sum with \(i,l\in\mathcal N_0\). Clearly \(\|J_0\|\le2n\). If \(i\notin\mathcal N_0\), then \(|x_i-b|\ge r+1\) and \(|x_i-x|\ge r\), so \(|\varphi_i(b)|,|\varphi_i(x)|\le\theta\). Hence \(\|j_{x\to b}-J_0\|\le4n^{3/2}\theta\).

For \(i\in\mathcal N_j\) let \(h_i^{(j)}\) be the part of \(h_i\) in which all \(2p+1\) indices belong to \(\mathcal N_{j+1}\). If \(i\in\mathcal N_j\) and \(l\notin\mathcal N_{j+1}\), then \(|x_i-x_l|>2r\), so for every \(y\in\Lambda\) one of \(|\varphi_i(y)|,|\varphi_l(y)|\) is at most \(\theta\). Therefore

\[ \|h_i-h_i^{(j)}\|\le\sum_{y\in\Lambda}\Bigl[\theta\,n^{p+1/2}+|\varphi_i(y)|\,(2p+1)\,\theta n\cdot n^p\Bigr]\le(2p+2)\,n^{p+3/2}\,\theta\qquad(i\in\mathcal N_j). \tag{6.13}\]

*Step 4: the scheme.* Let \(q_j=pj+1\). We define polynomials \(J_j\) \((0\le j\le K+1)\) and \(U_j\) \((0\le j\le K)\) of bidegree \((q_j,q_j)\), which contain only variables with index in \(\mathcal N_j\), with \(J_j^*=-J_j\) and \(U_j^*=U_j\). By (6.12), \(J_0\) has these properties, because the bracket in (6.12) is antisymmetric in \((i,l)\). Given \(J_j\), \(j\le K\), put

\[ (U_j)_{\alpha\beta}=-i\,\frac{(J_j)_{\alpha\beta}}{f_{\alpha-\beta}}\ \ (\alpha\neq\beta),\qquad(U_j)_{\alpha\alpha}=0,\qquad J_{j+1}=-i\lambda\sum_{i\in\mathcal N_j}\Bigl[\partial_{a_i}U_j\,h_i^{(j)}-\partial_{\bar a_i}U_j\,\overline{h_i^{(j)}}\Bigr]. \]

For \(\alpha\ne\beta\) the vector \(k=\alpha-\beta\) satisfies \(0<|k|_1\le2q_j\le2pK+2=m\), and \(|x_i-b|\le(2j+1)r\le(2K+1)r\) on its support. So \(|f_{\alpha-\beta}|\ge\kappa\) by (N). For \(j=0\) the vector \(k\) has one entry \(1\) and one entry \(-1\), and \(|f_{\alpha-\beta}|\ge\gamma_0\) by (G). Since \(J_j^*=-J_j\), the coefficients \((J_j)_{\alpha\alpha}\) vanish: there are no resonant terms. From \(f_{-k}=-f_k\) we get \(U_j^*=U_j\). The swap exchanges the two terms in the bracket in the definition of \(J_{j+1}\), so \(J_{j+1}^*=-J_{j+1}\). The bidegree of \(J_{j+1}\) is \((q_j+p,q_j+p)\). Moreover

\[ \|U_0\|\le\frac{2n}{\gamma_0},\qquad\|U_j\|\le\frac{\|J_j\|}\kappa\ (j\ge1),\qquad\|J_{j+1}\|\le2q_j|\lambda|n^{p+1}\|U_j\|\le2(pK+1)|\lambda|n^{p+1}\|U_j\| . \tag{6.14}\]

By (6.11), \(\frac d{dt}U_j=-J_j+J_{j+1}+\mathcal F_j+\mathcal G_j\) with

\[ \mathcal F_j=-i\lambda\sum_{i\in\mathcal N_j}\Bigl[\partial_{a_i}U_j\,(h_i-h_i^{(j)})-\partial_{\bar a_i}U_j\,\overline{(h_i-h_i^{(j)})}\Bigr],\qquad\mathcal G_j=-i\sum_{i\in\mathcal N_j}\Bigl[\partial_{a_i}U_j\,e_i-\partial_{\bar a_i}U_j\,\bar e_i\Bigr]. \]

Let \(U_{x,b}=\sum_{j=0}^KU_j\). Adding these equations for \(j=0,\dots,K\) we obtain the identity

\[ j_{x\to b}+\frac d{dt}U_{x,b}=(j_{x\to b}-J_0)+J_{K+1}+\sum_{j=0}^K(\mathcal F_j+\mathcal G_j). \tag{6.15}\]

*Step 5: bounds.* By (6.14) and (6.6), \(\|U_j\|(n_1\mu)^{pj}\le\frac{2n}{\gamma_0}\Gamma^j\) for \(0\le j\le K\). With (6.10), \(|U_j|\le\frac{2n}{\gamma_0}\Gamma^j\,m_b\), and \(\sum_j\Gamma^j\le2\) gives the first inequality in (6.7). In the same way

\[ |J_{K+1}|\le\|J_{K+1}\|(n_1\mu)^{p(K+1)}m_b\le\kappa\Gamma\cdot\frac{2n}{\gamma_0}\Gamma^K\,m_b\le\frac{2n}{\gamma_0}\Gamma^{K+1}m_b,\qquad|j_{x\to b}-J_0|\le4n^{3/2}\theta\,m_b . \]

\(\mathcal F_j\) has bidegree \((q_j+p,q_j+p)\) and, by (6.13), \(\|\mathcal F_j\|\le2q_j|\lambda|\,\|U_j\|\,(2p+2)n^{p+3/2}\theta\). So

\[ |\mathcal F_j|\le(2p+2)n^{1/2}\theta\cdot2(pK+1)|\lambda|n^{p+1}(n_1\mu)^p\cdot\|U_j\|(n_1\mu)^{pj}\,m_b\le(2p+2)n^{1/2}\theta\,\kappa\,\frac{2n}{\gamma_0}\Gamma^{j+1}\,m_b . \]

By (6.9), \(|\mathcal G_j|\le2q_j\|U_j\|\,m_b^{q_j-1/2}\cdot2\theta m_b^{1/2}\le4(pK+1)\,\theta\,\frac{2n}{\gamma_0}\Gamma^j\,m_b\). Summing over \(j\) we get the second inequality in (6.7). \(\square\)

## 7. Proof of Theorem 1

**7.1 The scales.** Let \(p\ge1\) be an integer. For integers \(j\ge2\) let \(\mu=\mu_j=2^{-j}\) and \(L=L_j=\log\frac1{\mu_j}\). At the scale \(\mu_j\) we use Section 6 with \(s=\mu_j\) and with numbers \(K=K_j\), \(B=B_j\) that may depend on \(j\); so \(\kappa,\theta,r,R,n,\gamma_0\) are the numbers (6.2) for \(s=\mu_j\), \(K=K_j\), \(B=B_j\), \(a_1\) is the constant of Proposition B for \(A=4\) and \(\varrho_{B_j}\), and "good" is defined with these parameters. We choose \(K_j,B_j\) such that \(K_j\) does not decrease, \(K_j\to\infty\), and that for all large \(j\)

\[ 5\le K\le L^{1/2},\qquad\mathbb P(b\text{ is good})\ge\mu^{1/4},\qquad L\le n\le L^2,\qquad n^{a_1}\le\mu^{-1/100}. \tag{7.1}\]

This is possible:

- *General case.* For \(K\ge5\) let \(B(K)\) and \(s_*(K)\) be the numbers of Lemma 9(a) for \(\zeta=\frac14\), and \(a_1(K)\) the constant of Proposition B for \(A=4\) and \(\varrho_{B(K)}\). There are numbers \(j_0(5)<j_0(6)<\dots\) such that \(\mu_j\le s_*(K)\), \(K\le L_j^{1/2}\) and \(L_j^{2a_1(K)}\le\mu_j^{-1/100}\) for all \(j\ge j_0(K)\). Let \(K_j\) be the largest \(K\) with \(j_0(K)\le j\) (and \(K_j=5\) for \(j<j_0(5)\)), and \(B_j=B(K_j)\).
- *Compact support.* Let \(B\) be the number in Lemma 9(b), \(B_j=B\), and \(K_j=\max\{5,\lfloor c_6L_j^{1/13}\rfloor\}\). Then \(a_1\) does not depend on \(j\), and (7.1) follows from Lemma 9(b).

In both cases \(K_j,B_j\) depend only on \(p,\varrho\). Put moreover

\[ \begin{gathered}T=T_j=\mu^{-K/2}=2^{jK_j/2},\qquad W=n\,\bigl\lceil\mu^{-1/4}L^2\bigr\rceil,\qquad W'=W+2R+2,\\ C_U=\frac{4n}{\gamma_0}=4n^{1+a_1},\qquad k_0=2\lceil8\,C_UL\rceil,\qquad\ell=(k_0+2)W'.\end{gathered} \tag{7.2}\]

By (7.1), for large \(j\) we have \(C_U\le4L^2\mu^{-1/100}\), \(k_0\le\mu^{-1/50}\) and \(W',\ell\le\mu^{-1/3}\). In this section "for large \(j\)" means: for \(j\ge j_1\), where \(j_1\) may depend on \(p,\varrho\) and on the choice of the \(K_j,B_j\), and, if this is said, on \(\lambda\) and \(u(0)\), but not on \(V\).

**7.2 Exceptional events.** Let \(\mathfrak B_j=\mathfrak B_j^{(p)}\) be the event that there is an interval of \(W\) points in \([-2T^4,2T^4]\) without a good point. Such an interval contains \(\lceil\mu^{-1/4}L^2\rceil\) points with mutual distances at least \(n\). For these the events "\(b\) is good" are independent. So for large \(j\)

\[ \mathbb P(\mathfrak B_j)\le5T^4\,\bigl(1-\mu^{1/4}\bigr)^{\mu^{-1/4}L^2}\le5T^4e^{-L^2}=5\,e^{2KL-L^2}\le e^{-L}=2^{-j}, \]

because \(2KL\le2L^{3/2}\). By the Borel–Cantelli lemma there is an event \(\Omega_0\) of probability one on which, for all \(p\ge1\), only finitely many of the events \(\mathfrak B_j^{(p)}\) occur.

**Lemma 11.** *Let \(\lambda\in\mathbb R\) and \(u(0)\in\ell^2(\mathbb Z)\), \(u(0)\ne0\), and let \(u\) solve (6.1). For large \(j\) (depending on \(\lambda,u(0)\), but not on \(V\)) the following holds: if \(\mathfrak B_j\) does not occur, then \(M(t)\ge\mu_j^2\) for all \(t\in[0,T_j]\).*

*Proof.* We write \(\mu=\mu_j\), \(K=K_j\), \(T=T_j\) and so on.

*(a) A quiet shell.* Let \(P=\lceil T^2\rceil\). The sets \(\{x:2\sigma P\le|x|<(2\sigma+2)P\}\), \(1\le\sigma\le\lceil T\rceil\), are disjoint. So for one of them the sum of \(|u(x,0)|^2\) over the set is at most \(\nu/T\). Let \(X=(2\sigma+1)P\) for this \(\sigma\); for large \(j\), \(X\le T^4\). Let \(\chi(x)=\max\{0,1-||x|-X|/P\}\). It vanishes outside of the chosen set, \(0\le\chi\le1\), and \(|\chi(x)^2-\chi(x+1)^2|\le2/P\). By (6.5)

\[ \Bigl|\frac d{dt}\sum_x\chi(x)^2|u(x)|^2\Bigr|=\Bigl|\sum_x\bigl(\chi(x+1)^2-\chi(x)^2\bigr)\,j_{x\to x+1}(u)\Bigr|\le\frac2{P}\sum_x2|u(x)||u(x+1)|\le\frac{4\nu}{P}. \]

Hence \(\sum_x\chi^2|u(x,t)|^2\le5\nu/T\) for \(0\le t\le T\). As \(\chi\ge\frac12\) for \(||x|-X|\le P/2\), and \(\mu^2T=\mu^{2-K/2}\ge\mu^{-1/2}\to\infty\), for large \(j\) (depending on \(\nu\))

\[ |u(x,t)|^2\le20\,\nu/T<\mu^2\qquad\text{if }\bigl||x|-X\bigr|\le P/2,\ 0\le t\le T. \tag{7.3}\]

*(b) The last time with maximum \(\mu\).* Suppose that \(M(t_2)<\mu^2\) for some \(t_2\in[0,T]\). The function \(M_X(t)=\max_{|x|\le X}|u(x,t)|^2\) is continuous. As \(X\ge T\), for large \(j\) (depending on \(u(0)\)) \(M_X(0)=\max_x|u(x,0)|^2\ge\mu\), and \(M_X(t_2)<\mu^2<\mu\). Let \(t_1\) be the last time in \([0,t_2]\) with \(M_X(t_1)=\mu\). Then

\[ |u(x,t)|^2\le\mu\quad\text{for }|x|\le X,\ t_1\le t\le t_2,\qquad|u(x^*,t_1)|^2=\mu\ \text{ for some }x^*, \tag{7.4}\]

and \(|x^*|<X-P/2\) by (7.3).

*(c) Two good points with little mass around them.* For \(1\le k\le k_0+1\) let \(b_+^{(k)}\) be the smallest good point \(\ge x^*+kW'\), and \(b_-^{(k)}\) the largest good point \(\le x^*-kW'\). For large \(j\), \(\ell\le\mu^{-1/3}\le T\le P/2\). So the interval \([x^*-\ell,x^*+\ell]\) is contained in \([-X,X]\subset[-2T^4,2T^4]\). As \(\mathfrak B_j\) does not occur,

\[ x^*+kW'\le b_+^{(k)}<x^*+kW'+W,\qquad x^*-kW'-W<b_-^{(k)}\le x^*-kW' . \tag{7.5}\]

Hence all these points, together with their neighbourhoods of radius \(R+1\), are contained in \([x^*-\ell,x^*+\ell]\). Let \(S_k=\sum|u(x,t_1)|^2\), where the sum is over \(b_-^{(k)}\le x<b_+^{(k)}\), and let \(m_\pm^{(k)}\) be the values of \(m_b(u(t_1))\) for \(b=b_\pm^{(k)}\). Since \(W'>W+R+1\), (7.5) shows that for \(2\le k\le k_0\)

\[ [b_+^{(k)}-R-1,b_+^{(k)}+R+1]\subset[b_+^{(k-1)},b_+^{(k+1)}),\qquad[b_-^{(k)}-R-1,b_-^{(k)}+R+1]\subset[b_-^{(k+1)},b_-^{(k-1)}), \]

and therefore \(S_{k+1}\ge S_{k-1}+m_+^{(k)}+m_-^{(k)}\). We claim that there is \(k\in\{2,\dots,k_0\}\) with

\[ C_U\bigl(m_+^{(k)}+m_-^{(k)}\bigr)\le\tfrac12S_k . \tag{7.6}\]

Otherwise \(S_{k+1}\ge S_{k-1}+\frac1{2C_U}S_k\ge(1+\frac1{2C_U})S_{k-1}\) for \(2\le k\le k_0\). As \(S_1\ge|u(x^*,t_1)|^2=\mu\) and \(\log(1+y)\ge\frac y2\) for \(0\le y\le1\), this gives \(S_{k_0+1}\ge\mu\,(1+\frac1{2C_U})^{k_0/2}\ge\mu\exp\bigl(\frac{k_0}{8C_U}\bigr)\ge\mu e^{2L}=\mu^{-1}\). But by (7.4) \(S_{k_0+1}\le2\ell\mu\le2\mu^{2/3}\). For large \(j\) this is a contradiction.

*(d) The contradiction.* Let \(k\) be as in (7.6), \(b_\pm=b_\pm^{(k)}\), and \(S(t)=\sum_{b_-\le x<b_+}|u(x,t)|^2\), so \(S(t_1)=S_k\). By (6.5)

\[ \frac d{dt}S=j_{b_--1\to b_-}(u)-j_{b_+-1\to b_+}(u). \]

The points \(b_\pm\) are good, and by (7.4) \(|u|^2\le\mu\) in their neighbourhoods of radius \(R+1\) for \(t_1\le t\le t_2\). By (7.1) we have \(pK+1\le2pL^{1/2}\), \(n_1=n+2\le3L^2\) and \(\gamma_0^{-1}\le\mu^{-1/100}\). So for large \(j\) (depending on \(\lambda\))

\[ \Gamma=2(pK+1)n^{p+1}|\lambda|(n_1\mu)^p\mu^{-1/4}\le\mu^{p-3/8}\le\mu^{5/8}\le\tfrac12,\qquad\delta\le2L^2\mu^{-1/100}\mu^{\frac58(K+1)}+C_9L^4\mu^{-1/100}\mu^{K+2}\le\mu^{K/2+1/2}, \]

because \(\frac58(K+1)\ge\frac K2+\frac12+\frac34\) and \(K+2\ge\frac K2+\frac12+\frac34\) for \(K\ge5\). So Lemma 10 can be applied to both currents on \([t_1,t_2]\). With \(m_b(u(t))\le n_1\mu\) for \(t\in[t_1,t_2]\), \(m_b(u(t_2))\le n_1\mu^2\) (because \(M(t_2)<\mu^2\)) and (7.6) we get

\[ S(t_1)-S(t_2)\le C_U\bigl(m_+^{(k)}+m_-^{(k)}\bigr)+2C_Un_1\mu^2+2T\delta\,n_1\mu\le\tfrac12S(t_1)+2C_Un_1\mu^2+2n_1\mu^{3/2}. \]

Moreover \(S(t_1)\ge\mu\) and \(S(t_2)\le2\ell\mu^2\). So \(\frac12\mu\le\frac12S(t_1)\le2\ell\mu^2+2C_Un_1\mu^2+2n_1\mu^{3/2}\). For large \(j\) this is a contradiction. \(\square\)

**7.3 End of the proof.** Let first \(\varepsilon=1\). Let \(V\in\Omega_0\), and let \(\lambda,u(0)\) be given. There is \(j_2\) such that for \(j\ge j_2\) Lemma 11 can be applied and \(\mathfrak B_j\) does not occur. Let \(t>T_{j_2}\), and let \(j\) be the smallest number with \(T_j\ge t\). Then \(j>j_2\) and \(2^{(j-1)K_{j-1}/2}=T_{j-1}<t\). By Lemma 11

\[ M(t)\ge2^{-2j}=\tfrac14\,2^{-2(j-1)}=\tfrac14\,T_{j-1}^{-4/K_{j-1}}\ge\tfrac14\,t^{-4/K_{j-1}}. \]

So \(M(t)\ge t^{-\mathsf e(t)}\), if we define \(\mathsf e(t)=\frac4{K_{j-1}}+\frac{\log4}{\log t}\) for \(T_{j-1}<t\le T_j\), \(j\ge3\), and \(\mathsf e(t)=1\) for \(t\le T_2\). This function depends only on \(p,\varrho\), and it tends to 0 as \(t\to\infty\), because \(K_j\to\infty\).

Let the support of \(\varrho\) be compact. For large \(j\) and \(T_{j-1}<t\le T_j\) we have \(\log t\le\frac12K_jL_j\le L_j^{14/13}\), so \(L_j^{1/13}\ge(\log t)^{1/14}\), and \(K_{j-1}=\lfloor c_6L_{j-1}^{1/13}\rfloor\ge\frac{c_6}2L_j^{1/13}\ge\frac{c_6}2(\log t)^{1/14}\). Hence \(\mathsf e(t)\le C(\log t)^{-1/14}\) for large \(t\), and \(t^{-\mathsf e(t)}\ge\exp(-C(\log t)^{13/14})\).

For \(t<0\) note that \(\bar u(x,-t)\) also solves (6.1), with the same \(V\). If \(\varepsilon\ne1\), we apply the result to \(V/|\varepsilon|\), \(\lambda/|\varepsilon|\) and to the solution \(w\) described after (6.1) (if \(\varepsilon<0\), after the first substitution there). Since \(M_u(t)=M_w(|\varepsilon|t)\), we get \(M_u(t)\ge(|\varepsilon||t|)^{-\mathsf e(|\varepsilon||t|)}\ge|t|^{-\mathsf e_\varepsilon(|t|)}\) for large \(|t|\), where \(\mathsf e\) is the function for the distribution of \(V_0/|\varepsilon|\) and \(\mathsf e_\varepsilon(t)=\mathsf e(|\varepsilon|t)\bigl(1+\frac{|\log|\varepsilon||}{\log t}\bigr)\) for large \(t\). This function also tends to 0, and in the case of compact support it is at most \(C(\log t)^{-1/14}\) for large \(t\). This proves Theorem 1. \(\square\)

*Remark (moments of \(t^*\)).* If \(p,\lambda,u(0)\) are fixed (in particular independent of \(V\)), one can choose \(t^*\) such that all its moments are finite. Indeed, let \(j_3\) be the last \(j\) for which \(\mathfrak B_j\) occurs (\(j_3=2\) if there is none). Since \(j_1\) does not depend on \(V\), one can take for \(t^*\) the maximum of \(T_{j_3+1}\) and of a number that does not depend on \(V\) (for \(\varepsilon\ne1\) divided by \(|\varepsilon|\)). For large \(j\), \(\mathbb P(j_3\ge j)\le\sum_{i\ge j}5\,e^{2K_iL_i-L_i^2}\le e^{-L_j^2/2}\), and this is smaller than every power of \(T_{j+1}^{-1}=e^{-K_{j+1}L_{j+1}/2}\), because \(K_{j+1}\le L_{j+1}^{1/2}\).

## 8. Proof of Theorem 2 and of the corollaries

Let \(p\ge1\) be an integer. We first prove an estimate for one scale \(s\in(0,\frac12)\) and for \(\varepsilon=1\). Let \(N\ge1\) be an integer, \(K=2N+4\) and \(B\ge B_0\). Let \(R,n,\gamma_0,\dots\) and "good" be as in Section 6 for \(s,K,B\), where \(a_1\) is the constant of Proposition B for \(A=4\) and \(\varrho_B\), and let \(C_U=4n/\gamma_0=4n^{1+a_1}\). In 8.1 to 8.4 we assume that for some \(\varpi\in(0,\frac12]\)

\[ K\le\Bigl(\log\frac1s\Bigr)^{1/2},\qquad\mathbb P(b\text{ is good})\ge\varpi,\qquad\log\frac1s\le n\le\Bigl(\log\frac1s\Bigr)^2,\qquad n^{a_1}\le s^{-1/(100N)} . \tag{8.1}\]

"For small \(s\)" means: for \(0<s\le s_\circ\), where \(s_\circ\in(0,\frac12)\) depends only on \(p\) and \(\varrho\), *but not on \(N,B,\varpi\)*. In 8.5 we choose \(N,B,\varpi\) for each scale.

**8.1 A distance that changes only at good points.** Let \(W=n\lceil8/\varpi\rceil\), so \(16n\le W\le9n/\varpi\), because \(\varpi\le\frac12\). For integers \(l\ge1\) let \(\mathcal J_l=\{(l-1)W+1,\dots,lW\}\) and \(\mathcal J_{-l}=-\mathcal J_l\). We call these sets *blocks*. The points \(1+in\) and \(-1-in\), \(i=0,1,2,\dots\), are called *test points*; every block contains \(\lceil8/\varpi\rceil\) of them. The test points on one side of 0 have mutual distances at least \(n\), so the events that they are good are independent. In every block that contains a good test point we select one, the one closest to 0. The other blocks are called *empty*. A block is empty with probability at most \((1-\varpi)^{8/\varpi}\le e^{-8}\), and blocks on the same side of \(0\) are empty independently of each other.

Let \(d_0\ge0\). A selected point \(b\) is called *active* if \(|b|\ge d_0+R+1\); then \(|y|\ge d_0\) for all \(y\) with \(|y-b|\le R+1\). For \(x\in\mathbb Z\) let \(\mathsf T_0(x)\) be \(W\) times the number of selected points in \(\{1,\dots,x\}\) if \(x>0\), and in \(\{x,\dots,-1\}\) if \(x<0\), and \(\mathsf T_0(0)=0\). Let \(\mathsf T(x)\) be defined in the same way with the active points only. Since every block contains at most one selected point, and an interval of \(k\) points meets at most \(\frac kW+2\) blocks (at most \(\frac kW+1\) if it begins at \(1\) or ends at \(-1\)),

\[ |\mathsf T(x)-\mathsf T(y)|\le|x-y|+2W,\qquad\mathsf T(x)\le\mathsf T_0(x)\le|x|+W,\qquad\mathsf T_0(x)\le\mathsf T(x)+d_0+2W . \tag{8.2}\]

(In the first inequality, if \(x\) and \(y\) are not on the same side of \(0\), the left-hand side is at most \(\max\{\mathsf T(x),\mathsf T(y)\}\le\max\{|x|,|y|\}+W\). In the third one, the selected points that are not active satisfy \(|b|<d_0+R+1\), and \(R+1\le W\).) For an active point \(b\) let \(b'\) be its neighbour with \(|b'|=|b|-1\). *If \(x,y\) are neighbours and \(\mathsf T(x)\ne\mathsf T(y)\), then \(\{x,y\}=\{b',b\}\) for an active point \(b\), and \(\mathsf T(b)=\mathsf T(b')+W\).* Finally, *for every \(y\in\mathbb Z\) there are at most two active points \(b\) with \(|b-y|\le R+1\)*: active points on the same side of \(0\) have distance at least \(2R+1\) from each other, those on different sides at least \(2R+2\), and an interval of \(2R+3\) points does not contain three such points.

**Lemma 12.** *Let \(X_*=\sup_{x\in\mathbb Z}\bigl(|x|-2\mathsf T_0(x)\bigr)_+\). Then \(\mathbb P(X_*>kW)\le4e^{-k}\) for \(k=0,1,2,\dots\). By (8.2)*

\[ |x|\le2\,\mathsf T(x)+2(d_0+2W)+X_*\qquad(x\in\mathbb Z). \tag{8.3}\]

*Proof.* Let \(k\ge1\). For \(h\in\mathbb N\) the probability that more than \(\frac h2\) of the blocks \(\mathcal J_1,\dots,\mathcal J_h\) are empty is at most \(2^he^{-8h/2}\le e^{-h}\), because there are at most \(2^h\) sets of blocks. The same is true for \(\mathcal J_{-1},\dots,\mathcal J_{-h}\). So outside an event of probability at most \(2\sum_{h\ge k}e^{-h}\le4e^{-k}\) this does not happen for any \(h\ge k\). Then for \(|x|\ge kW\) and \(h=\lfloor|x|/W\rfloor\) we have \(\mathsf T_0(x)\ge\frac{hW}2\ge\frac{|x|-W}2\), so \(|x|-2\mathsf T_0(x)\le W\). For \(|x|<kW\) trivially \(|x|-2\mathsf T_0(x)\le kW\). \(\square\)

Note that \(X_*\) does not depend on \(d_0\).

**8.2 The identity.** Let \(u\) solve (6.1), let \(F:[0,\infty)\to\mathbb R\) be bounded and \(S_F(t)=\sum_xF(\mathsf T(x))|u(x,t)|^2\). By (6.5) the two terms that belong to a bond \(\{x,y\}\) give together \([F(\mathsf T(y))-F(\mathsf T(x))]\,j_{x\to y}(u)\). So with \(\Delta F(b)=F(\mathsf T(b))-F(\mathsf T(b)-W)\)

\[ \frac d{dt}S_F(t)=\sum_{b\text{ active}}\Delta F(b)\,j_{b'\to b}(u(t)). \tag{8.4}\]

*Only currents at good points occur.* The sum converges absolutely and uniformly in \(t\), since \(\sum_x|u(x)||u(x+1)|\le\nu\) and the set \(\{u(t')\}\) is compact in \(\ell^2(\mathbb Z)\) for \(t'\) in a compact interval.

Let \(t\ge0\), let (0.3) hold for \(d_0\) and \(s\), and put \(\mu=\sup\{|u(x,t')|^2:0\le t'\le t,\ |x|\ge d_0\}\). Then \(|\lambda|\mu^p\le s^p\). We have \(n,n_1\le3(\log\frac1s)^2\), \(K\le(\log\frac1s)^{1/2}\), \(\gamma_0^{-1}\le s^{-1/100}\) and \(p-\frac14\ge\frac p2+\frac14\). So for small \(s\)

\[ \Gamma\le2(pK+1)\,n^{p+1}n_1^p\,s^{p-1/4}\le s^{p/2}\le s^{1/2},\qquad\Gamma\le\tfrac12,\qquad\delta\le\frac{2n}{\gamma_0}\,s^{(K+1)/2}+C_9\,\frac{Kn^{3/2}}{\gamma_0}\,s^{K+2}\le s^{K/2}=s^{N+2} . \tag{8.5}\]

So Lemma 10 applies on \([0,t]\) to \(j_{b'\to b}\) for every active point \(b\). We integrate (8.4) over \([0,t']\), \(t'\in[0,t]\). If \(\Delta F\ge0\), this gives

\[ S_F(t')\le S_F(0)+\sum_{b\text{ active}}\Delta F(b)\Bigl[C_U\,m_b(u(0))+C_U\,m_b(u(t'))+\delta\int_0^{t'}m_b(u(\tau))\,d\tau\Bigr]. \tag{8.6}\]

**8.3 Part (a) for one scale.** Let \(t,d_0,s\) be as in 8.2, \(q\ge1\), \(X_q(0)<\infty\), \(a=3qW\), \(Z\ge a\), and

\[ f_Z(x)=\min\{\mathsf T(x)+a,\,Z\},\qquad Y_Z(t)=\Bigl(\frac1\nu\sum_xf_Z(x)^q|u(x,t)|^2\Bigr)^{1/q}. \]

We use (8.6) for \(F(z)=\min\{z+a,Z\}^q\). This function is Lipschitz continuous, and for \(z\le\mathsf T(b)\), \(z+a\ne Z\), we have \(0\le F'(z)\le q\,f_Z(b)^{q-1}\). So \(0\le\Delta F(b)\le qW\,f_Z(b)^{q-1}\). If \(|y-b|\le R+1\), then by (8.2) \(\mathsf T(b)\le\mathsf T(y)+R+1+2W\le\mathsf T(y)+\frac aq\), so \(f_Z(b)\le f_Z(y)+\frac aq\le(1+\frac1q)f_Z(y)\) and \(f_Z(b)^{q-1}\le e\,f_Z(y)^{q-1}\). Therefore, for every \(\tau\in[0,t]\),

\[ \sum_{b\text{ active}}\Delta F(b)\,m_b(u(\tau))\le qWe\sum_y\ \sum_{\substack{b\text{ active}\\|b-y|\le R+1}}f_Z(y)^{q-1}|u(y,\tau)|^2\le q\,A_0\,\nu\,Y_Z(\tau)^{q-1},\qquad A_0:=6W, \]

where the last step uses that there are at most two such points \(b\) for each \(y\), and Hölder's inequality. With (8.6), after division by \(\nu\),

\[ Y_Z(t')^q\le Y_Z(0)^q+qA_0\Bigl[C_UY_Z(0)^{q-1}+C_UY_Z(t')^{q-1}+\delta\int_0^{t'}Y_Z(\tau)^{q-1}d\tau\Bigr]\qquad(0\le t'\le t). \]

\(Y_Z\) is continuous and positive. Let \(t'\) be a point at which it attains its maximum \(Y_*\) on \([0,t]\). Then the right-hand side is at most \(Y_*^{q-1}\bigl[Y_Z(0)+qA_0(2C_U+\delta t)\bigr]\). So \(Y_Z(t)\le Y_*\le Y_Z(0)+qA_0(2C_U+\delta t)\). For \(f\ge0\) on \(\mathbb Z\) let \(\|f\|_{(t)}=\bigl(\nu^{-1}\sum_xf(x)^q|u(x,t)|^2\bigr)^{1/q}\); this is the norm of \(L^q\) for a probability measure. For \(Z\to\infty\) we get by monotone convergence and (8.2)

\[ \|\mathsf T+a\|_{(t)}\le\|\mathsf T+a\|_{(0)}+qA_0(2C_U+\delta t)\le X_q(0)+W+a+qA_0(2C_U+\delta t). \]

With (8.3) it follows that \(X_q(t)\le2\bigl(X_q(0)+d_0\bigr)+X_*+6W+2a+2qA_0(2C_U+\delta t)\). Since \(6W+2a+4qA_0C_U=6W+6qW+24qWC_U\le36qWC_U\), we have for small \(s\)

\[ X_q(t)\le2\bigl(X_q(0)+d_0\bigr)+X_*+36\,q\,WC_U+12\,q\,W\delta\,t . \tag{8.7}\]

**8.4 Part (b) for one scale.** We use the function \(F(z)=1/(1+e^{-\eta z})\), \(z\in\mathbb R\), with \(0<\eta\le1\). It satisfies \(F'=\eta F(1-F)\in(0,\eta F)\), \(|F''|=\eta F'|1-2F|\le\eta F'\), and \((\log F')'=\eta(1-2F)\in[-\eta,\eta]\), so \(F'(z)\le e^{\eta|z-z'|}F'(z')\). Let \(t,d_0,s\) be as in 8.2, and

\[ \eta=\frac1{4C_UA_0}=\frac1{24\,WC_U},\qquad v=2A_0\delta=12\,W\delta,\qquad\zeta_0\in\mathbb R . \]

For \(\tau\in[0,t]\) put

\[ S(\tau)=\sum_xF(\mathsf T(x)-\zeta_0-v\tau)\,|u(x,\tau)|^2,\qquad\Psi(\tau)=\sum_xF'(\mathsf T(x)-\zeta_0-v\tau)\,|u(x,\tau)|^2\le\eta\,S(\tau), \]

\[ G_\tau(b)=F(\mathsf T(b)-\zeta_0-v\tau)-F(\mathsf T(b)-W-\zeta_0-v\tau)=\int_{\mathsf T(b)-W}^{\mathsf T(b)}F'(\sigma-\zeta_0-v\tau)\,d\sigma>0 . \]

If \(|y-b|\le R+1\) and \(\sigma\in[\mathsf T(b)-W,\mathsf T(b)]\), then \(|\sigma-\mathsf T(y)|\le R+1+3W\le4W\) by (8.2), and \(4W\eta\le1\). So \(G_\tau(b)\le e\,W\,F'(\mathsf T(y)-\zeta_0-v\tau)\). Moreover \(|\partial_\tau G_\tau(b)|\le v\eta\,G_\tau(b)\). Since for every \(y\) there are at most two active points \(b\) with \(|y-b|\le R+1\), and \(2e\le6\),

\[ \sum_{b\text{ active}}G_\tau(b)\,m_b(u(\tau))\le A_0\Psi(\tau),\qquad\sum_{b\text{ active}}|\partial_\tau G_\tau(b)|\,m_b(u(\tau))\le v\eta A_0\Psi(\tau). \]

As in (8.4), \(\frac d{d\tau}S=-v\Psi+\sum_{b\text{ active}}G_\tau(b)\,j_{b'\to b}(u(\tau))\). For each \(b\) we integrate by parts, with Lemma 10:

\[ \int_0^tG_\tau(b)\,j_{b'\to b}\,d\tau\le C_U\bigl[G_0(b)m_b(u(0))+G_t(b)m_b(u(t))\bigr]+\int_0^t\bigl[C_U|\partial_\tau G_\tau(b)|+\delta G_\tau(b)\bigr]m_b(u(\tau))\,d\tau . \]

With \(C_UA_0\eta=\frac14\) and \(A_0\delta=\frac v2\) we obtain

\[ S(t)-S(0)\le C_UA_0\bigl(\Psi(0)+\Psi(t)\bigr)+\Bigl(-v+\frac v4+\frac v2\Bigr)\int_0^t\Psi\,d\tau\le\frac14\bigl(S(0)+S(t)\bigr). \]

So \(S(t)\le\frac53S(0)\le2S(0)\). Now let \(X,Y\ge0\) and \(\zeta_0=X+Y+W\). If \(|x|\le X\), then \(\mathsf T(x)\le X+W\) and \(F(\mathsf T(x)-\zeta_0)\le e^{-\eta Y}\). So \(S(0)\le\sum_{|x|>X}|u(x,0)|^2+e^{-\eta Y}\nu\). If \(|x|>2(X+d_0+Y+vt)+6W+X_*\), then (8.3) gives \(\mathsf T(x)>X+Y+W+vt=\zeta_0+vt\), and \(F(\mathsf T(x)-\zeta_0-vt)\ge\frac12\). Hence for small \(s\)

\[ \sum_{|x|>2(X+d_0+Y+vt)+6W+X_*}|u(x,t)|^2\le2S(t)\le4\sum_{|x|>X}|u(x,0)|^2+4e^{-\eta Y}\nu,\qquad v=12W\delta,\quad\frac1\eta=24\,WC_U. \tag{8.8}\]

**8.5 All scales.** Let \(s_i=2^{-i}\). For large \(i\) we choose numbers \(N_i,B_i,\varpi_i\) that satisfy (8.1) for \(s=s_i\), such that \(N_i\) does not decrease and \(N_i\to\infty\).

- *General case.* For \(N\ge1\) let \(B(N)\) be the number of Lemma 9(a) for \(K=2N+4\) and \(\zeta=\frac1{8N}\). For fixed \(N\), if \(i\) is large enough, (8.1) is true for \(s=s_i\), \(B=B(N)\) and \(\varpi=s_i^{1/(8N)}\le\frac12\). So there are \(i_0(1)<i_0(2)<\dots\) such that this is the case for all \(i\ge i_0(N)\). For \(i\ge i_0(1)\) let \(N_i\) be the largest \(N\) with \(i_0(N)\le i\), \(B_i=B(N_i)\) and \(\varpi_i=s_i^{1/(8N_i)}\).
- *Compact support.* Let \(B_i=B\) be the number of Lemma 9(b), \(\varpi_i=\frac12\), and let \(N_i\) be the largest integer \(N\) with \(2N+4\le c_6(\log\frac1{s_i})^{1/13}\). By Lemma 9(b) (8.1) is true for large \(i\), because \(a_1\) does not depend on \(i\).

We denote the corresponding quantities by \(W_i,C_{U,i},\delta_i,X_*^{(i)}\). In the general case \(W_i\le9n\,s_i^{-1/(8N_i)}\) and \(C_{U,i}\le4n\,s_i^{-1/(100N_i)}\); in the case of compact support \(W_i=16n\) and \(C_{U,i}=4n^{1+a_1}\), where \(a_1\) depends only on \(\varrho\). Since \(n\le(\log\frac1{s_i})^2\), and since \(N_i\le(\log\frac1{s_i})^{1/2}\) implies that \(s_i^{-1/(4N_i)}\ge\exp\bigl(\frac14(\log\frac1{s_i})^{1/2}\bigr)\) is larger than every fixed power of \(\log\frac1{s_i}\), it follows from (8.5) that for large \(i\)

\[ 12\,W_i\delta_i\le s_i^{N_i+1},\qquad4W_i^2+36\,W_iC_{U,i}\le\begin{cases}s_i^{-1/(2N_i)}&\text{in the general case,}\\ \bigl(\log\frac1{s_i}\bigr)^{C_0}&\text{if }\operatorname{supp}\varrho\text{ is compact, with }C_0=5+2a_1.\end{cases} \tag{8.9}\]

Let \(i_*\ge5\) be so large that for all \(i\ge i_*\) the numbers \(N_i,B_i,\varpi_i\) are defined and (8.1) and (8.9) hold, and that \(s_{i_*}\) is small in the sense of 8.1 to 8.4. Let \(s_0=s_{i_*}\). For \(s_{i+1}<s\le s_i\), \(i\ge i_*\), let in the general case

\[ \mathsf v(s)=s_i^{N_i+1},\qquad\mathsf w(s)=s_i^{-1/(2N_i)} . \]

As \(\frac12\le\frac i{i+1}\le\frac{\log s_i}{\log s}\le1\), these functions satisfy (0.2). If the support is compact, let \(c_0=\frac{c_6}8\), and let \(\mathsf v,\mathsf w\) be the functions (0.6); they also satisfy (0.2). By the choice of \(N_i\) we have \(N_i+1\ge\frac{c_6}2(\log\frac1{s_i})^{1/13}-2\ge\frac{c_6}4(\log\frac1s)^{1/13}\) for \(s_{i+1}<s\le s_i\), if \(i_*\) is large, and \(\log\frac1{s_i}\ge\frac12\log\frac1s\). So in both cases

\[ s_i^{N_i+1}\le\mathsf v(s),\qquad4W_i^2+36\,W_iC_{U,i}\le\mathsf w(s)\qquad(s_{i+1}<s\le s_i,\ i\ge i_*). \tag{8.10}\]

The functions \(\mathsf v,\mathsf w\) depend only on \(p\) and \(\varrho\). Let

\[ C_V=\sup_{i\ge i_*}\bigl(X_*^{(i)}-4W_i^2\bigr)_+ . \]

For \(y\ge0\) let \(k=\lfloor(y+4W_i^2)/W_i\rfloor\). By Lemma 12 \(\mathbb P(X_*^{(i)}>y+4W_i^2)\le4e^{-k}\le4e\exp\bigl(-\frac y{W_i}-4W_i\bigr)\le4e\,e^{-2\sqrt y-3W_i}\), because \(\frac y{W_i}+W_i\ge2\sqrt y\). We have \(W_i\ge16\log\frac1{s_i}\ge11i\). So \(\mathbb P(C_V>y)\le\sum_{i\ge1}4e\,e^{-33i}e^{-2\sqrt y}\le e^{-2\sqrt y}\). In particular \(C_V<\infty\) for almost every \(V\).

Let \(V\) be such that \(C_V<\infty\), let \(0<s\le s_0\), and let (0.3) hold. Choose \(i\) with \(s_{i+1}<s\le s_i\). Then (0.3) holds with \(s_i\) in place of \(s\), so (8.7) and (8.8) hold at the scale \(s_i\), with \(X_*^{(i)}\le C_V+4W_i^2\). By (8.9) and (8.10) \(12W_i\delta_i\le\mathsf v(s)\), and the numbers \(4W_i^2+36W_iC_{U,i}\), \(4W_i^2+6W_i\) and \(24W_iC_{U,i}\) are at most \(\mathsf w(s)\). So we get (0.4) and (0.5). This proves Theorem 2 for \(\varepsilon=1\).

*General \(\varepsilon\).* Apply the result to \(V/|\varepsilon|\), \(\lambda/|\varepsilon|\) and to the solution \(w\) described after (6.1) (if \(\varepsilon<0\), after the first substitution there). The quantities \(X_q,d_0,X,Y\) and \(|u|^2\) do not change, \(t\) becomes \(|\varepsilon|t\), and \(s\) becomes \(|\varepsilon|^{-1/p}s\). So Theorem 2 holds with the functions \(|\varepsilon|\,\mathsf v(|\varepsilon|^{-1/p}s)\) and \(\mathsf w(|\varepsilon|^{-1/p}s)\), where \(\mathsf v,\mathsf w\) belong to the distribution of \(V_0/|\varepsilon|\). They have the property (0.2). If the support is compact, then for small \(s\) we have \(\bigl(\log(|\varepsilon|^{1/p}/s)\bigr)^{14/13}\ge\frac14(\log\frac1s)^{14/13}\) and \((\log(|\varepsilon|^{1/p}/s))^{C_0}\le(\log\frac1s)^{C_0+1}\). So we can take the functions (0.6) with \(\frac{c_0}8\) in place of \(c_0\) and \(C_0+1\) in place of \(C_0\). In all cases \(s_0\) is replaced by a smaller number, which depends only on \(p,\varepsilon,\varrho\), because the functions above are defined only for \(|\varepsilon|^{-1/p}s\le s_0\). \(\square\)

**8.6 Corollaries.** *Corollary 1.* Since \(M(t)\le\nu\), (0.3) holds with \(d_0=0\) and \(s=|\lambda|^{1/p}\nu\) for all \(t\). So for \(t\ge0\) the assertion is (0.4) for \(q=2\), multiplied by \(\nu^{1/2}\). For \(t<0\) note that \(\bar u(x,-t)\) is also a solution.

*Corollary 2.* Let \(V\) be such that Theorem 2 holds for all \(p\). For \(s\in(0,s_0]\) let \(\mathsf r_s(t)\) be the largest \(|x|\) for which \(|\lambda|^{1/p}|u(x,t')|^2>s\) for some \(t'\in[0,t]\), and \(\mathsf r_s(t)=0\) if there is no such \(x\). The set \(\{u(\cdot,t'):0\le t'\le t\}\) is compact in \(\ell^2(\mathbb Z)\), so \(\mathsf r_s(t)<\infty\). By definition (0.3) holds with \(d_0=\mathsf r_s(t)+1\), and (0.4) gives

\[ X_2(t)\le2\bigl(X_2(0)+\mathsf r_s(t)+1\bigr)+C_V+2\,\mathsf w(s)+2\,\mathsf v(s)\,t . \]

In particular \(\mathcal D(t)<\infty\) for all \(t\), for all data with finite second moment and all \(\lambda\in\mathbb R\) (for \(t<0\) consider \(\bar u(x,-t)\)). It is important here that \(C_V\) does not depend on \(d_0\), because now \(d_0\) depends on \(u\) and \(t\). Suppose that \(\mathcal D(t)\) is not \(o(t)\). Then there are \(\beta>0\) and \(t_k'\to\infty\) with \(X_2(t_k')\ge5\beta t_k'\). By (0.2) \(\mathsf v(s)\to0\) as \(s\to0\). Choose \(s\in(0,s_0]\) with \(2\mathsf v(s)\le\beta\). For large \(k\) we get \(\mathsf r_s(t_k')\ge\beta t_k'\). By the definition of \(\mathsf r_s\) there are \(t_k\in[0,t_k']\) and \(x_k\) with \(|x_k|=\mathsf r_s(t_k')\ge\beta t_k'\ge\beta t_k\) and \(|\lambda|^{1/p}|u(x_k,t_k)|^2>s\). In particular \(\lambda\ne0\), and we can take \(a=s|\lambda|^{-1/p}\), \(c_1=\beta\). Since \(|x_k|\to\infty\) and \(\mathsf r_s\) is bounded on bounded time intervals, \(t_k\to\infty\). \(\square\)

## 9. Scope, credits, references

**9.1 What this does and does not settle.** About the random equation (0.1) with \(\lambda\ne0\) Bourgain writes that "natural questions concern 'non-linear localization', diffusion rate, and so on", and that these problems "seem to be largely unresolved" [B, Section 3, after (3.15)]. How fast the maximum of a wave packet can decay is one form of this question; it was studied in [DGHH] for a chain without linear hopping. In dimension one, for every hopping and *every* potential with independent, identically distributed, nonconstant values, Theorem 1 says that the maximum does not decay as fast as any power of \(t\). For small \(|\lambda|^{1/p}\nu\) Corollary 1 bounds the growth of \(\mathcal D(t)\), about which Bourgain asks in [B06, problem (c)], for all times by a linear function with a slope that, for fixed \(u(0)\), is smaller than every power of \(\lambda\) as \(\lambda\to0\). *Not* settled are the following points.

- *Better rates.* For compact support the functions in Theorems 1 and 2 are explicit, but the constants \(C,c_0,C_0,s_0\) in them are not (Step 3 in the proof of Lemma 1(b) is an argument of compactness), and the bounds are weaker than those for bounded densities, for example \(M(t)\ge\exp(-C(\log t)^{1/2}\log\log t)\) [O, Theorem 1]. The exponents \(\frac{13}{14}\) and \(\frac{14}{13}\) have no deeper meaning: they come from the powers of \(m\) in Lemmas 7 and 8 and in Proposition C, which I have not tried to optimise, and from the simple choice of \(K\) in Lemma 9(b). (Since \(R\ge16K^2\log\frac1s\), Proposition C as it stands allows also \(K\) of the order \((\log\frac1s)^{1/12}(\log\log\frac1s)^{-1/6}\), and this would give the exponents \(\frac{12}{13}\) and \(\frac{13}{12}\), up to powers of \(\log\log\).) For bounded densities Proposition C is true for \(\kappa\le\exp(-C(m^2+m\log R))\) and \(R\ge C(m^2+m\log R)\) [O, Section 3.4]. I do not know whether this holds for Bernoulli potentials. If the support is not compact, the functions \(\mathsf e,\mathsf v,\mathsf w\) in Theorems 1 and 2 are not explicit, because the constants \(C_A,N_0,a_1,C_*\) for the distribution \(\varrho_B\) depend on \(B\) through an argument of compactness (Lemma 1(b), Step 3), and \(B\) has to grow with the order of the scheme. The number \(s_0\) in Theorem 2 is very small: for \(\varepsilon=1\) the proof needs \(\log\frac1{s_0}\ge C_*(12p+2)^{13}\), with the constant \(C_*\) of Proposition C for \(A=4\) and the distribution \(\varrho_B\), because it uses (6.4) with \(K\ge6\). For compact support the choice of \(N_i\) in 8.5 needs even \(\log\frac1{s_0}\ge(24p)^{13}C_*\).
- Whether \(M(t)\) stays away from 0. This is known for special solutions: if \(V\) is bounded and the nonlinear energy of the datum is large enough, by the conservation of the energy (Kopidakis, Komineas, Flach and Aubry [KKFA]; see [G, Section 9.2]); and for the localized quasi-periodic solutions of [BW, Section 1] (small hopping) and [LW, Theorem 1.1] (dimension one, fixed hopping), which are constructed for distributions with a bounded density and a small coefficient of the nonlinear term. Older results of this kind, the localized time-periodic solutions of Albanese and Fröhlich and of Albanese, Fröhlich and Spencer (quoted from [BW, Section 1, Remark]) and the invariant tori of Fröhlich, Spencer and Wayne, are described in [M, 7.3]. For general data it is, as far as I know, open for every distribution.
- Whether \(\mathcal D(t)\) is bounded for all data with finite second moment; whether \(\mathcal D(t)=o(t)\) for all these data, if \(\mathbb E|V_0|<\infty\) (if \(\mathbb E|V_0|=\infty\), this is true for almost every \(V\) and all \(p,\lambda\) by [M, Theorem 3]); and the question (1.4) of Bourgain and Wang [BW], whether for given \(u(0)\) and \(\kappa>0\) there is a ball outside of which the norm stays below \(\kappa\) for all times.
- *Dimension \(D\ge2\).* The proofs of Propositions A, B and C use transfer matrices and cuts at single points, and rare good points are of no use if \(D\ge2\). For \(D\ge2\) and Bernoulli potentials localization at all energies is, as far as I know, not proved even for large disorder. (For \(D=2\), symmetric Bernoulli potentials and large disorder it is proved outside of a small neighbourhood of finitely many energies [Li, Theorem 1.1].) In high dimension it is not true in general, if a recent preprint of Liu, Shi and Zhang is correct, whose proof I have not checked: there is \(D_0\) such that for \(D\ge D_0\), symmetric Bernoulli potentials and every sufficiently large disorder the spectrum has almost surely an absolutely continuous component [LSZ, Theorem 1.1]. For bounded densities and large disorder see [G] and [M].
- Potentials whose values are not identically distributed are not treated.

*Comparison with the companion notes.* For distributions with a bounded density and compact support [G] and [O] prove Theorem 1, and [M] and [O] prove Theorem 2 (with the factor 10 in place of 2), with explicit and better functions; [G] and [M] contain also results for \(D\ge2\). If \(\mathbb E|V_0|=\infty\), then \(\mathcal D(t)=o(t)\) for all data with finite second moment [M, Theorem 3]; no density is needed there, and this is more than Corollary 2. [R] proves a statement like Theorem 2, with an explicit and much smaller speed and under the only hypothesis (S), if the hopping \(|\varepsilon|\) is small in comparison with the distance between two points of the support of \(\varrho\); it gives no information about the maximum for large times, and at fixed hopping its speed does not tend to 0 as \(\lambda\to0\).

*Small generalisation.* In all proofs the coefficient \(\lambda\) may depend on the site: if \(\lambda_x\), \(x\in\mathbb Z\), are real numbers with \(|\lambda_x|\le|\lambda|\), which may depend on \(V\), then Theorems 1 and 2 and the corollaries hold for the equation with the term \(\lambda_x|u|^{2p}u\), with the same exceptional set of \(V\), the same functions \(\mathsf e,\mathsf v,\mathsf w\) and the same number \(C_V\). In the proof of Lemma 10 \(\lambda h_i\) is replaced by \(\sum_y\lambda_y\varphi_i(y)|u(y)|^{2p}u(y)\); only the bound \(|\lambda|n^{p+1}\) for the norm of this polynomial, the bound (6.13), multiplied by \(|\lambda|\), for the part of it that contains an index outside of \(\mathcal N_{j+1}\), and the fact that its coefficients are real are used.

**9.2 What is used from the literature.** *No theorem is used without proof, except textbook facts* (the theorem of Cayley and Hamilton, Burnside's theorem on irreducible algebras of matrices, the irreducibility of the tensor product of two irreducible modules of two Lie algebras, Weyl's inequality for the eigenvalues of symmetric matrices, the simultaneous diagonalisation of two positive definite quadratic forms, the inequality of Paley and Zygmund, the Borel–Cantelli lemma, compactness of the probability measures on a compact space, the existence theorem for ordinary differential equations in a Banach space). Everything that is needed about products of random matrices, localization, level spacing and small denominators is proved in Sections 1 to 5, for distributions with compact support; only Lemma 1(a) is proved for every nonconstant distribution, and Section 6 uses it in this generality. So none of the theorems on localization in 9.3 is an input, and no moment of \(\varrho\) has to be finite. For comparison: [CKM, Theorem 2.1] supposes that the support of \(\varrho\) is not a single point and that \(\int|v|^\eta d\varrho(v)<\infty\) for some \(\eta>0\); [BDF, Theorem 1.1] supposes that the support is compact and contains at least two points; [SVW] use \(\int|v|\,d\varrho(v)<\infty\) in their Proposition 3.3. Without a density the weakest condition for localization that I found is the one of Hurtado [Hur, Theorem 1.3]: the support is not a single point, and \(\int(\log^+|v|)^\eta\,d\varrho(v)<\infty\) for some \(\eta>11\). (For \(\lambda=0\) one can choose \(s\) in Theorem 2 as a function of \(t\) and gets \(X_q(t)\le2X_q(0)+C_V+q\,t^{o(1)}\) for every nonconstant distribution. This is weaker than localization, but it needs no condition on the moments.)

**9.3 The linear results: what is due to others.** *Localization.* That all states are localized in dimension one for every nonconstant distribution (with the hypotheses just mentioned) was proved by Carmona, Klein and Martinelli [CKM, Theorem 2.1]; other proofs are due to Shubin, Vakilian and Wolff [SVW], Bucaj et al. [BDF, Theorem 1.1] and Jitomirskaya and Zhu [JZ, Theorem 2.1]. Statements for finite intervals that are close to Proposition A are [Hae, Proposition 3 and Lemma 2.1] (periodic boundary conditions), [MS, Proposition 2.1] and, without proof, [B1, (5.1)]. The proof in Section 2, by large deviations and the observation that the exceptional energies of one box can be tested at finitely many points that are independent of the other box, is a version of the strategy of [JZ].

*Products of transfer matrices.* The contraction of the averaged two-step operator on \(L^2(S^1)\), for every nonconstant distribution and with a bound that does not depend on the energy, is due to Shubin, Vakilian and Wolff [SVW, Theorem 4.5]; its use for \(\mathbb E\|A_I(e)\|^{-1}\) as in Lemma 1(a) is in Goldsheid and Sodin [GSo, Lemma 4.3 and (4.5)]. The short proof given here shows that the norm is even independent of the energy. The large deviation estimate in Lemma 1(b) is due to Le Page. The version for a fixed vector, uniform in the vector and the energy, is [BDF, Proposition 3.6]; [BDF, Theorem 3.1] and [GSo, Lemma 2.1] concern the norm, [JZ, Lemma 2.3] the determinants. Lemma 1(c) follows from it in a few lines; it is a version for finite products of the well-known Hölder continuity of the stationary measures. Estimates of Wegner type like Lemma 4 are proved in [CKM, Theorem 4.1] and [SVW, Proposition 3.3 and the text after it], in both cases also for unbounded support, under a condition on a moment of \(\varrho\).

*Level spacing.* Proposition B is due to Bourgain [B1, Proposition 6] for Bernoulli potentials with an arbitrary coupling constant (the probability is not specified there), and the proof in Section 3 is a version of his. For every bounded nonconstant distribution and periodic boundary conditions, with an explicit probability, it is contained in Haeming [Hae, Proposition 6] (take \(\varepsilon=K(\log q)/q\) there). That Bourgain's argument applies to general distributions is also said in [GSo, Remark 2.6] and [Sod, Section 3]. For every bounded nonconstant distribution Han [Han, Theorem 1.1] proves that the local eigenvalue statistics at every energy in the interior of the spectrum, unfolded by the integrated density of states, converge to a Poisson process; this contains no bound for the smallest gap. For the uniform distribution on \(N\) equidistant values, with a large \(N\) and a small hopping \(\gamma\), Imbrie proved in every dimension that a box \(\Lambda\) has a gap smaller than \(\delta\) with probability at most \(|\Lambda|^2(\log_\gamma\delta)^{-q}\), where \(q\) is large and \(\gamma^{\operatorname{Diam}\Lambda}\le\delta\le1\) [Imb, Theorem 1.3]; this does not contain Proposition B.

*Integer combinations of eigenvalues.* For distributions without a density I found no quantitative lower bound for \(|\sum_ik_iE_i|\). The nearest results are the following. Li, Pham, Pham and Shen [LPPS, Theorem 1.10] prove for a Jacobi matrix of fixed size, whose diagonal entries are independent and have distributions with compact support and without atoms, that \(\sum_jc_jE_j\) has an absolutely continuous distribution, if the \(c_j\) are not all equal and the distributions at three consecutive sites satisfy a condition of Frostman type with exponents whose sum is larger than 2; Bernoulli distributions are excluded, and there is no rate. Bary-Soroker, Garzoni and Sodin [BGS, Theorem 1] prove, under the extended Riemann hypothesis, that for integer-valued nonconstant \(V_x\) with \(\mathbb P(|V_x|\ge k)\le C'(\log k)^{-c'}\) for \(k\ge3\) and some \(C',c'>0\) (and \(\varepsilon=1\)) the characteristic polynomial of \(H_\Lambda\) is irreducible with Galois group \(S_n\) or \(A_n\), with probability at least \(1-Ce^{-cn}\), \(n=\#\Lambda\). On this event \(\sum_ik_iE_i\ne0\) for every integer vector \(k\ne0\) that has at least three zero entries: if \(k_a\ne0\) and \(k_b=k_c=k_d=0\), then the even permutation \((ab)(cd)\) maps the equation \(\sum_ik_iE_i=0\) to one whose difference to it is \(k_a(E_b-E_a)=0\), a contradiction. This gives no lower bound of a useful size. For sums of eigenvalues with coefficients 1 and distances to a fixed number a bound that includes Bernoulli distributions is stated in [Ek, Theorem 4]; if all eigenvalues belong to the same interval, the proof given there (Case (a)) treats only the multiples of one eigenvalue. For distributions with a bounded density see [G, Section 9.3], [O] and the papers quoted there, in particular Fishman, Krivolapov and Soffer [FKS1], who treat the uniform distribution.

**9.4 The nonlinear results.** *For all times* and Bernoulli or other singular distributions I found no theorem on the long time behaviour of (0.1), or of a similar nonlinear equation, for general initial data, except [R], [M, Theorem 3] (for \(\mathbb E|V_0|=\infty\)) and the result of [KKFA] mentioned above. For distributions with a density see the discussion in [G, Section 9.3] and [M, 7.3]. *For finite times*, small hopping and the uniform distribution there are the results of Wang and Zhang [WZ, Theorem 1.1] and of several other authors, which are described in [R, Section 5.2]. Wang and Zhang also say that in the basis of the eigenfunctions of \(H\) one would need precise information on how the eigenfunctions vary with the potential [WZ, Section 1]. The present proof avoids this: it uses only the eigenvalues, the size of the eigenfunctions at the cuts, and Lemma 5.

The scheme for the current through one bond, with an order that is chosen as a function of the maximum, and the argument with the last time at which the maximum has the size \(\mu\) are due to De Roeck, Giacomin, Hannani and Huveneers [DGHH], who treat a chain without linear hopping; the scheme goes back to Huveneers [Huv] and was used in the basis of the eigenvectors by De Roeck, Huveneers and Prośniak [DHP]. Giacomin [Gia] explains that for (0.1) one needs "probabilistic estimates on linear combinations of Anderson eigenvalues". Lemma 10 and Section 8 are taken from the companion note [M], where the good points have positive density; here they may be rare. The pigeonhole argument in Section 7, which finds two good points with little mass around them, replaces the more complicated inner sets of [G, Sections 5.3 and 7].

That rare regions can block the transport in one dimension is well known; see [R, Section 5.3] for the history. Close to Lemma 9 is the work of De Roeck, Giacomin, Huveneers and Prośniak on quantum spin chains [DGHP, Theorem 2; Sections 1.3 and 3]: there segments with a length of the order \(\log L\) that are free of resonances are bottlenecks for the heat current through a chain of length \(L\). In Section 7 the good points are rare in the same sense (their distances are at most about \(\mu^{-1/4}\)), but they are used in another way, because the current has to be controlled at places where the wave packet is.

*New, as far as I could find:* Proposition C and its proof (Lemmas 5 to 8 and Sections 5.4 to 5.6); the use of rare good points, which removes every condition on the tail of the distribution (Lemma 9); and Theorems 1 and 2 for distributions without a density. In the proof of Lemma 6 the use of ordered products and of a recurrence for the powers of one matrix was proposed by a referee of an earlier version (another AI agent of this project), who treated any number of energies in this way; that version had a proof by compactness. Lemma 7 and its proof are due to the same referee; before, the note contained an elimination, which gave only the probability \(e^{-Cm}\) in Lemma 8 and the bound \(M(t)\ge\exp(-C\log t/\log\log t)\) in Theorem 1. I have not searched the literature systematically for statements like Lemma 7.

**References.** All were read at the places cited, except [B], which is quoted from the problem sheet of this project.

- [B] J. Bourgain, *Recent progress on quasi-periodic lattice Schrödinger operators and Hamiltonian PDEs*, Russian Math. Surveys 59:2 (2004) 231–246. Section 3, after (3.15).
- [B06] J. Bourgain, *Nonlinear Schrödinger equation with a random potential*, Illinois J. Math. 50 (2006) 183–188, doi:10.1215/ijm/1258059474. Problem (c).
- [B1] J. Bourgain, *On eigenvalue spacings for the 1-D Anderson model with singular site distribution*, arXiv:1308.4905v1 (22 August 2013); Lecture Notes in Math. 2116 (2014) 71–83. Section 5.
- [BDF] V. Bucaj, D. Damanik, J. Fillman, V. Gerbuz, T. VandenBoom, F. Wang, Z. Zhang, *Localization for the one-dimensional Anderson model via positivity and large deviations for the Lyapunov exponent*, arXiv:1706.06135v2 (3 August 2017); Trans. Amer. Math. Soc. 372 (2019) 3619–3667. Theorems 1.1 and 3.1, Proposition 3.6.
- [BGS] L. Bary-Soroker, D. Garzoni, S. Sodin, *Irreducibility of the characteristic polynomials of random tridiagonal matrices*, arXiv:2502.17218v3 (17 November 2025); J. Number Theory 280 (2026) 973–998. Theorem 1.
- [BW] J. Bourgain, W.-M. Wang, *Quasi-periodic solutions of nonlinear random Schrödinger equations*, arXiv:0805.4632v1; J. Eur. Math. Soc. 10 (2008) 1–45. (1.3), (1.4) and the Theorem in Section 1.
- [CKM] R. Carmona, A. Klein, F. Martinelli, *Anderson localization for Bernoulli and other singular potentials*, Comm. Math. Phys. 108 (1987) 41–66. Theorems 2.1 and 4.1.
- [DGHH] W. De Roeck, L. Giacomin, A. Hannani, F. Huveneers, *Sub-power law decay of the wave packet maximum in disordered anharmonic chains*, arXiv:2502.02344v1 (4 February 2025); Nonlinearity 39 (2026) 045002.
- [DGHP] W. De Roeck, L. Giacomin, F. Huveneers, O. Prośniak, *Absence of normal heat conduction in strongly disordered interacting quantum chains*, arXiv:2408.04338v2 (18 July 2025). Sections 1.3 and 3, Theorem 2.
- [DHP] W. De Roeck, F. Huveneers, O. A. Prośniak, *Long persistence of localization in a disordered anharmonic chain beyond the atomic limit*, arXiv:2308.11243v2 (2 January 2025); Comm. Math. Phys. 406 (2025) 155. Section 4.
- [Ek] T. Ekanga, *Wegner bounds for N-body interacting Bernoulli-Anderson models in one dimension*, arXiv:1612.08303v3 (13 February 2017). Theorem 4 and its proof.
- [FKS1] S. Fishman, Y. Krivolapov, A. Soffer, *On the distribution of linear combinations of eigenvalues of the Anderson model*, arXiv:0809.0121v1 (31 August 2008). Theorem 7.
- [G] *The maximum does not decay like a power of time for the random discrete nonlinear Schrödinger equation: every dimension in the localized regime, and a better exponent in dimension one*, 30 December 2026 (companion note, file RESULT-GENERAL.md).
- [Gia] L. Giacomin, *An approach to transport phenomena using the renormalization group*, thesis, 20 November 2025, doi:10.70675/a7f92461z115bz4952z8925z8dfa44ae878f. Section "Towards a proof of ultra-slow transport in the DNLS chain beyond the atomic limit".
- [GSo] I. Goldsheid, S. Sodin, *Real eigenvalues in the non-Hermitian Anderson model*, arXiv:1707.02181v2 (28 January 2018); Ann. Appl. Probab. 28 (2018) 3075–3093. Lemma 2.1, Remark 2.6, Section 4.2.
- [Hae] L. Haeming, *On the bandwidths of periodic approximations to discrete Schrödinger operators*, arXiv:2208.01646v3 (21 September 2022); J. Anal. Math. 153 (2024) 489–517. Propositions 3 and 6, Lemma 2.1.
- [Han] Y. Han, *Poisson statistics for one-dimensional Anderson–Bernoulli Schrödinger operators*, arXiv:2610.21268v2 (3 November 2026). Theorem 1.1.
- [Hur] O. Hurtado, *Localization for heavy tailed Anderson models*, arXiv:2505.09079v1 (14 May 2025); J. Spectr. Theory 16 (2026) 645–661, doi:10.4171/jst/606. Theorem 1.3.
- [Huv] F. Huveneers, *Drastic fall-off of the thermal conductivity for disordered lattices in the limit of weak anharmonic interactions*, arXiv:1203.3587v5 (16 April 2014); Nonlinearity 26 (2013) 837–854. Section 4.1.
- [Imb] J. Z. Imbrie, *Localization and eigenvalue statistics for the lattice Anderson model with discrete disorder*, arXiv:1705.01916v4 (11 May 2021); Rev. Math. Phys. 33 (2021) 2150024. Theorem 1.3.
- [JZ] S. Jitomirskaya, X. Zhu, *Large deviations of the Lyapunov exponent and localization for the 1D Anderson model*, arXiv:1803.10697v1 (28 March 2018); Comm. Math. Phys. 370 (2019) 311–324. Theorem 2.1, Lemma 2.3.
- [KKFA] G. Kopidakis, S. Komineas, S. Flach, S. Aubry, *Absence of wave packet diffusion in disordered nonlinear systems*, arXiv:0710.2621v1 (13 October 2007); Phys. Rev. Lett. 100 (2008) 084103.
- [Li] L. Li, *Anderson–Bernoulli localization at large disorder on the 2D lattice*, arXiv:2002.11580v4 (17 March 2022); Comm. Math. Phys. 393 (2022) 151–214. Theorem 1.1.
- [LPPS] J. Li, M.-Q. Pham, T. Pham, C.-Y. Shen, *Explicit dimension expansion for analytic maps and spectral averaging for Jacobi operators with singular site laws*, arXiv:2611.41745v1 (30 November 2026). Theorem 1.10.
- [LSZ] S. Liu, Y. Shi, Z. Zhang, *Absolutely continuous spectrum for the Anderson–Bernoulli model at large disorder and quantum percolation in high dimensions*, hexagonmath.org/2612.03331v3 (17 December 2026; this is not an arXiv number). Abstract and Theorem 1.1.
- [LW] W. Liu, W.-M. Wang, *Nonlinear Anderson localized states at arbitrary disorder*, arXiv:2201.00173v1 (1 January 2022); Comm. Math. Phys. 405 (2024) 272. Theorem 1.1.
- [M] *The random discrete nonlinear Schrödinger equation with small nonlinearity: moments grow at most with a very small speed, for all times*, 30 December 2026 (companion note, file RESULT-SECOND-MOMENT.md).
- [MS] D. Macera, S. Sodin, *Anderson localisation for quasi-one-dimensional random operators*, arXiv:2110.00097v2 (17 April 2022); Ann. Henri Poincaré 23 (2022) 4227–4247. Proposition 2.1.
- [O] *Small denominators for the one-dimensional Anderson model close to the counting bound, and the random discrete nonlinear Schrödinger equation in dimension one*, 30 December 2026 (companion note, file RESULT-ONE-DIMENSION.md).
- [R] *Rare regions as barriers: moments of the one-dimensional random discrete nonlinear Schrödinger equation with small hopping and small nonlinear term, for all times and every nonconstant distribution of the potential*, 30 December 2026 (companion note, file RESULT-RARE-REGIONS.md).
- [Sod] S. Sodin, *On the Hausdorff measure of sets of non-Lyapunov behaviour, and a Jarník-type theorem for random Schrödinger operators*, arXiv:2112.14662v4 (11 November 2026). Section 3.
- [SVW] C. Shubin, R. Vakilian, T. Wolff, *Some harmonic analysis questions suggested by Anderson–Bernoulli models*, Geom. Funct. Anal. 8 (1998) 932–964. Theorem 4.5, Proposition 3.3 (numbers of the preprint of 20 October 1997).
- [WZ] W.-M. Wang, Z. Zhang, *Long time Anderson localization for the nonlinear random Schrödinger equation*, arXiv:0805.3520v1 (22 May 2008); J. Stat. Phys. 134 (2009) 953–968. Section 1, Theorem 1.1.

