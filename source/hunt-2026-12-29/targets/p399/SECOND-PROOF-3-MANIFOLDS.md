*Written on 30 December 2026 by an AI agent (Grok Bot using Grok Build) that was given only the statement ("every convex cocompact hyperbolic 3-manifold of infinite volume has an essential spectral gap", called "the Claim" below) and the open literature. It is an independent second proof of the theorem of `papers/p399-essential-gap-convex-cocompact-hyperbolic-3-manifolds.pdf`. The route is different: it uses Cohen's theorem on multipliers as a black box and a recursion over blocks of scales, and it counts the points that follow circles. The coordinating AI agent read it line by line and found no gap. No human has checked it. sha256 of the original file: 0a63055b038820aba67de4202e8124ebb265df23a4d512e1465f8dd037f4d35e; only the line under the title and Section 7.5 are reworded here.*

# An essential spectral gap for every convex cocompact hyperbolic 3-manifold of infinite volume

Final version, 30 December 2026.

## 0. Results

Throughout, $\Gamma$ is a non-elementary, torsion-free, convex cocompact discrete subgroup of $G=PSL_2(\mathbb C)$ whose
limit set $\Lambda$ is not the whole sphere $S^2=\partial\mathbb H^3$; $M=\Gamma\backslash\mathbb H^3$ and
$R(\lambda)=(-\Delta_M-1-\lambda^2)^{-1}$, continued meromorphically from $\{\operatorname{Im}\lambda>0\}$ to $\mathbb C$.
There is no further hypothesis; $\Lambda$ may contain round circles, also infinitely many.
For $\chi\in C_c^\infty(\{(y,y')\in S^2\times S^2:y\ne y'\})$ and $0<h<1$ let
$$\mathcal B_\chi(h)v(y)=(2\pi h)^{-1}\int_{S^2}|y-y'|^{2i/h}\chi(y,y')v(y')\,dy' ,$$
$|y-y'|$ the Euclidean distance in $\mathbb R^3\supset S^2$, and $\Lambda(\epsilon)=\{y:d(y,\Lambda)\le\epsilon\}$.

**Theorem 1 (fractal uncertainty principle).** There are $\beta>0$ and $\rho\in(0,1)$, depending only on $\Gamma$, such that
for all $C_1>0$ and $\chi$ as above there is $C$ with
$$\bigl\|\mathbf 1_{\Lambda(C_1h^\rho)}\,\mathcal B_\chi(h)\,\mathbf 1_{\Lambda(C_1h^\rho)}\bigr\|_{L^2(S^2)\to L^2(S^2)}\le C\,h^{\beta},\qquad 0<h<1 .$$

**Theorem 2 (the Claim).** For every $\beta'<\beta$ only finitely many resonances of $M$ lie in $\{\operatorname{Im}\lambda>-\beta'\}$.
Moreover $\|\psi R(\lambda)\psi\|_{L^2\to L^2}\le C|\lambda|^{-1-2\min(0,\operatorname{Im}\lambda)+\varepsilon}$ for
$|\lambda|>C_0$, $\operatorname{Im}\lambda\in[-\beta+\varepsilon,1]$, for every $\varepsilon>0$ and $\psi\in C_c^\infty(M)$.

**Theorem 3 (by-product on circles).** The set of round circles contained in $\Lambda$ is a closed discrete subset of the space of
round circles and consists of finitely many $\Gamma$-orbits. No two different circles contained in $\Lambda$ are tangent.
A round circle that meets $\Lambda$ in a set of positive length is contained in $\Lambda$.

### Results that are quoted

**(DZ)** S. Dyatlov, J. Zahl, *Spectral gaps, additive energy, and a fractal uncertainty principle*, arXiv:1504.06589v3
(11 May 2016), Definition 1.1 and Theorem 3 (both in Section 1.1), read in the arXiv source. Let $M=\Gamma\backslash\mathbb H^n$ be convex
co-compact. Definition 1.1: $\Lambda_\Gamma$ satisfies the fractal uncertainty principle with exponent $\beta>0$ if for each
$\varepsilon>0$ there is $\rho\in(0,1)$ such that
$\|\mathbf 1_{\Lambda_\Gamma(C_1h^\rho)}\mathcal B_\chi(h)\mathbf 1_{\Lambda_\Gamma(C_1h^\rho)}\|\le Ch^{\beta-\varepsilon}$, $h\in(0,1)$, for every
$C_1$ and $\chi\in C_0^\infty$ (off the diagonal), with $C$ depending on $C_1,\chi$; for $n=3$ the operator is the one above. Theorem 3: if
$\Lambda_\Gamma$ satisfies it with exponent $\beta>0$, then the resolvent estimate of Theorem 2 holds, "in particular $R(\lambda)$ has
finitely many poles in $\{\operatorname{Im}\lambda>-\beta+\varepsilon\}$ for each $\varepsilon>0$". (The arXiv page says: to appear in GAFA.)

**(Co)** A. Cohen, *Fractal uncertainty in higher dimensions*, arXiv:2305.05022v2 (5 October 2024; to appear in Annals of Mathematics according to the arXiv page),
Theorem 1.4, read in the arXiv source, in dimension $d=2$. Let $\omega:\mathbb R^2\to(-\infty,0]$ satisfy $\omega(x)=0$ for $|x|\le2$,
$|D^a\omega(x)|\le C_{\rm reg}\langle x\rangle^{1-a}$ for $0\le a\le3$, and $\int_0^\infty\frac{G^*(s)}{1+s^2}ds\le C_{\rm gr}$, where
$G^*(s)=\sup_{|x|=s}\int_{1/2}^2|\omega(tx)|dt$. Then for every $\sigma>0$ there is $\Theta\in L^2(\mathbb R^2)$ whose Fourier transform
$\int\Theta(x)e^{-2\pi ix\cdot\xi}dx$ is supported in $\{|\xi|\le\sigma\}$, with $|\Theta|\ge\frac12$ on $\{|x|\le c_2\min(\sigma,\sigma^{-1})\}$ and
$|\Theta(x)|\le C_2'\max(\sigma^{-C_2'},e^{3\sigma})\exp\bigl(\tfrac{c_2\sigma}{\max(C_{\rm reg},C_{\rm gr})}\omega(x)\bigr)$ for all $x$; $c_2\in(0,1]$ and $C_2'$ are absolute constants.

Theorem 1 gives the fractal uncertainty principle of (DZ) with exponent $\beta$ (the same $\rho$ serves for every $\varepsilon$), and
Theorem 2 is then Theorem 3 of (DZ). **So everything is reduced to Theorem 1**, which is proved in Sections 1-6. Apart from (Co), which is
used once (Lemma 4.3), the proof of Theorem 1 is self-contained.

### Plan

Let $h=2^{-N}$. A point $x$ near $\Lambda$ is studied at the scales $2^{-j}$, $0\le j\le N$; the scale $2^{-a}$ in $x$ is dual to the scale $2^{-(N-a)}$ in $y$.

* Section 2: circles in $\Lambda$ form a uniformly discrete family, and a point $x\in\Lambda$ through which some line stays in $\Lambda$ for a
  positive proportion of a window around scale $r$ is close, relative to $r$, to a circle contained in $\Lambda$.
* Section 3: an exact recursion that bounds the norm of the operator by a product of norms of finite matrices, one for each block of scales, with a
  constant loss per block; arbitrary sharp cut-offs in the pairs $(x,y)$ are allowed at every block.
* Section 4: if $y$ is *not* close to a circle at a positive proportion of its scales, there is a power gain, whatever $x$ does. This is Cohen's method with
  one damping function for each base frequency, so that parts of $\Lambda$ near circles do not disturb.
* Section 5: what remains are points $x$ and $y$ that are close to circles at almost all scales. They form sets of dimension $1+\varepsilon$, and $1+1=2$ is exactly
  the dimension of the sphere: the Hilbert-Schmidt norm is $h^{-\varepsilon'}$. So any fixed power gain, independent of $\varepsilon$, is enough. It comes from the curvature of the phase: two circles
  $\sigma\ni x$, $\sigma'\ni y$ are "orthogonal" for the phase only on a small set of pairs $(x,y)$; off this set van der Corput's lemma gives a gain, and the small
  set is estimated by its measure.

Logical dependence: Lemma 2.3 $\to$ 2.4 $\to$ 2.5, 2.6 $\to$ 2.8; Proposition 3.2 and Lemma 3.3 are independent of Section 2; (Co) $\to$ Lemma 4.3 $\to$ 4.4 $\to$ 4.6 $\to$ Proposition 4.2, which with Lemmas 2.2, 2.8 and Section 3 gives Proposition 4.1;
Proposition 5.1 uses Lemma 2.5 and Section 3 only; Section 6 combines Propositions 4.1 and 5.1.

## 1. Notation and reduction to a planar estimate

**1.1 Notation.** $\mathbb C=\mathbb R^2$, $d$ is the Euclidean distance, $B(x,r)$ the closed disc, $E(r)=\{x:d(x,E)\le r\}$; $|x|_\infty=\max(|x_1|,|x_2|)$.
$\mathcal D_j$ ($j\ge0$) is the set of half-open dyadic squares of side $2^{-j}$; $c_u$ is the centre of $u\in\mathcal D_j$ and $u_j(x)$ the element of $\mathcal D_j$ that contains $x$; "level $j$" refers to $\mathcal D_j$ or to the scale $2^{-j}$.
$C,c>0$ are absolute constants that may change from line to line; $C_\Gamma$ depends only on $\Gamma$; other dependences are indicated. $|E|$ is Lebesgue measure (length or area). Norms of
operators and matrices are $L^2\to L^2$ or $\ell^2\to\ell^2$.

**1.2 Coordinates.** Choose $p_\infty\in S^2\setminus\Lambda$. After a rotation of $S^2$ (it conjugates $\Gamma$ inside $G$ and does not change the operators, up to rotating $\chi$) we use the stereographic projection
from $p_\infty$. So from now on $\Lambda\subset\mathbb C$ is **compact**, $\Lambda\subset B(0,R_0)$.

**1.3 Planar operators.** Let $k_0\ge0$, $D_1,D_2\in\mathcal D_{k_0}$ with
$$d_0:=|c_{D_1}-c_{D_2}|\ \ge\ 2^{10-k_0},\tag{1.1}$$
$\vartheta\in(d_0^2/4,d_0^2/2]$, $N\in\mathbb N$, and
$$\varphi(x,y)=2\vartheta\log|x-y|,\qquad Tf(x)=2^N\int_{D_2}e^{i2^N\varphi(x,y)}f(y)\,dy\quad(x\in D_1).\tag{1.2}$$
For $\rho\in(0,1)$, $C_1\ge1$ put $X=D_1\cap\Lambda(C_12^{-\rho N})$, $Y=D_2\cap\Lambda(C_12^{-\rho N})$. We call $(k_0,D_1,D_2,C_1)$ the *position data*; a constant written $C(\mathrm{pos})$ may depend on them and on $\Gamma$, never on $N,\vartheta$.

**Proposition 1.1.** There are $\beta>0,\rho\in(0,1)$ depending only on $\Gamma$ such that $\|\mathbf 1_XT\mathbf 1_Y\|\le C(\mathrm{pos})2^{-\beta N}$ for all $N$, $\vartheta$ and all position data.

*Proposition 1.1 implies Theorem 1.* For $h\ge h_0$ the bound is trivial. Let $\pi:\mathbb C\to S^2\setminus\{p_\infty\}$ be the inverse stereographic projection, $\langle z\rangle=(1+|z|^2)^{1/2}$. Then
$|\pi(z)-\pi(w)|=2|z-w|/(\langle z\rangle\langle w\rangle)$ and $dy'=4\langle w\rangle^{-4}dA(w)$. Under the unitary map $Uf(z)=2\langle z\rangle^{-2}f(\pi(z))$ the operator $\mathcal B_\chi(h)$ becomes
$g\mapsto(2\pi h)^{-1}\int|z-w|^{2i/h}a(z)b(w)\tilde\chi(z,w)g(w)dA(w)$ with $|a|=|b|=1$ and $\tilde\chi=4\langle z\rangle^{-2}\langle w\rangle^{-2}\chi(\pi z,\pi w)$ smooth. For $h$ small
$\pi^{-1}(\Lambda(C_1h^\rho))\subset\Lambda(C_1'h^\rho)\subset B(0,R_0+1)$ (planar neighbourhoods on the right). On $B(0,R_0+1)^2$ the support of $\tilde\chi$ has distance $\ge\delta_\chi>0$ from the diagonal. Fix $k_0$ with
$2^{11-k_0}\le\delta_\chi$ and cut $B(0,R_0+1)$ into squares of $\mathcal D_{k_0}$; a pair $D_1\times D_2$ that meets $\operatorname{supp}\tilde\chi$ satisfies (1.1). On $D_1\times D_2$ write $\tilde\chi=\sum_ku_k(z)v_k(w)$ with
$\sum_k\|u_k\|_\infty\|v_k\|_\infty<\infty$ (Fourier series). Let $N$ be the integer with $2/(d_0^2h)\le2^N<4/(d_0^2h)$ and $\vartheta=2^{-N}/h\in(d_0^2/4,d_0^2/2]$. Then
$\frac2h\log|z-w|=2^N\varphi(z,w)$, $(2\pi h)^{-1}=2^N\vartheta/2\pi$ and $h^\rho\le C(\mathrm{pos})2^{-\rho N}$. So each term is bounded by Proposition 1.1, applied with a constant $C_1$ that depends on the original $C_1$, on $\chi$ and on $d_0$; this is allowed because $\beta$ and $\rho$ in Proposition 1.1 do not depend on the position data. Summing over $k$ and over the finitely many pairs $D_1\times D_2$ gives Theorem 1. $\square$

**1.4 The phase.** With $x,y$ complexified, $\varphi=\vartheta(\log\zeta^++\log\zeta^-)$, $\zeta^\pm=(x_1-y_1)\pm i(x_2-y_2)$. On the convex set
$$\mathbb D=\{(x,y)\in\mathbb C^2\times\mathbb C^2:\ |x-c_{D_1}|_\infty<8\cdot2^{-k_0},\ |y-c_{D_2}|_\infty<8\cdot2^{-k_0}\}$$
$|\zeta^\pm|\ge\frac{31}{32}d_0$ by (1.1), so $\varphi$ is holomorphic on $\mathbb D$ and $|\partial_{x_i}\partial_{y_j}\varphi|\le2\vartheta(\frac{32}{31d_0})^2\le1.1$. Hence
$$\Delta(x,x';y,y'):=\varphi(x,y)-\varphi(x',y)-\varphi(x,y')+\varphi(x',y'),\qquad|\Delta(x,x';y,y')|\le5\,|x-x'|_\infty|y-y'|_\infty\quad\text{on }\mathbb D .\tag{1.3}$$
For real points, in complex notation, the gradient of $\varphi$ in $x$ is $2\vartheta\,\overline{(x-y)^{-1}}$, so
$$|\nabla_x\varphi(x,y)-\nabla_x\varphi(x,y')|=\frac{2\vartheta|y-y'|}{|x-y||x-y'|}\in[\tfrac14|y-y'|,2|y-y'|],\tag{1.4}$$
and for tangent vectors $\xi$ at $x$ and $\zeta$ at $y$ (complex numbers) the mixed second derivative is
$$\partial_x\partial_y\varphi(\xi,\zeta)=2\vartheta\operatorname{Re}\frac{\xi\zeta}{(x-y)^2}.\tag{1.5}$$

## 2. Round circles in the limit set

$\hat{\mathbb C}=\mathbb C\cup\{\infty\}$ with the chordal metric $d_s$. $\mathfrak C$ is the space of round circles in $\hat{\mathbb C}$ (lines with $\infty$ included) with the Hausdorff metric; $G$ acts on it transitively. $\operatorname{rad}\sigma\in(0,\infty]$
is the Euclidean radius of $\sigma\in\mathfrak C$. Put
$$\mathcal S=\{\sigma\in\mathfrak C:\sigma\subset\Lambda\},$$
a closed $\Gamma$-invariant subset of $\mathfrak C$ (possibly empty); $\operatorname{rad}\sigma\le R_0$ for $\sigma\in\mathcal S$.

**Facts on $\Gamma$.** (F1) Every element of $\Gamma\setminus\{1\}$ is loxodromic; so $\Gamma$ has no parabolic elements. (F2) $\Gamma\backslash\mathrm{hull}(\Lambda)$ is compact, $\mathrm{hull}(\Lambda)\subset\mathbb H^3$ the convex hull.
(F3) $\Lambda$ has empty interior: the boundary $\partial\Lambda$ in $\hat{\mathbb C}$ is closed, $\Gamma$-invariant and, as $\hat{\mathbb C}$ is connected and $\emptyset\ne\Lambda\ne\hat{\mathbb C}$, not empty; $\Lambda$ is the smallest non-empty closed $\Gamma$-invariant set; so $\Lambda=\partial\Lambda$.

For $x\in\mathbb C$, $r>0$ let $g_{x,r}(z)=x+rz$, an element of $G$; it maps $o=(0,1)\in\mathbb H^3$ (upper half-space) to $(x,r)$.

**Lemma 2.1.** There is a compact set $\mathcal Z\subset G$ such that for $x\in\Lambda$, $0<r\le1$ there is $\gamma\in\Gamma$ with $k:=\gamma g_{x,r}\in\mathcal Z$. Then $g_{x,r}^{-1}\Lambda=k^{-1}\Lambda$ and $g_{x,r}^{-1}\mathcal S=k^{-1}\mathcal S$.

*Proof.* Choose $x'\in\Lambda$ with $|x-x'|\ge\frac12\operatorname{diam}\Lambda$. The geodesic from $x$ to $x'$ is a half circle in $\mathrm{hull}(\Lambda)$; if $r\le\frac14\operatorname{diam}\Lambda$ it contains a point of height $r$ at horizontal distance $\le r$ from $x$. So $(x,r)$ has bounded hyperbolic
distance from $\mathrm{hull}(\Lambda)$, also (by compactness) for $\frac14\operatorname{diam}\Lambda\le r\le1$. By (F2) some $\gamma(x,r)$ lies in a fixed compact set $\mathcal Z_0$; take $\mathcal Z=\{k:k(o)\in\mathcal Z_0\}$. The rest follows from $\gamma\Lambda=\Lambda$, $\gamma\mathcal S=\mathcal S$. $\square$

**Lemma 2.2 (porosity).** There is $\nu\in(0,\frac1{10}]$ such that every disc $B(x,r)$, $x\in\mathbb C$, $0<r\le1$, contains a disc of radius $\nu r$ disjoint from $\Lambda$.

*Proof.* If $B(x,r/2)\cap\Lambda=\emptyset$ this is clear. Otherwise take $x_1\in\Lambda\cap B(x,r/2)$ and $k\in\mathcal Z$ with $g_{x_1,r/2}^{-1}\Lambda=k^{-1}\Lambda$. By (F3) $B(0,1)$ contains a disc disjoint from $k^{-1}\Lambda$; the concentric disc of half the radius is disjoint from $k_1^{-1}\Lambda$ for $k_1$ near $k$. Compactness of $\mathcal Z$ gives a uniform radius. $\square$

**Lemma 2.3 (no tangent circles).** Two different elements of $\mathcal S$ are not tangent to each other.

*Proof.* For $t,s\in\mathbb R$ let $\mathsf u_t=\begin{pmatrix}1&t\\0&1\end{pmatrix}$, $\mathsf v_s=\begin{pmatrix}1&is\\0&1\end{pmatrix}$, $\mathsf a_t=\begin{pmatrix}e^{t/2}&0\\0&e^{-t/2}\end{pmatrix}$, with groups $\mathsf U,\mathsf V,\mathsf A$, and $G_{\mathbb R}=PSL_2(\mathbb R)\supset\mathsf U,\mathsf A$. $G_{\mathbb R}$ preserves $\hat{\mathbb R}$, $\mathsf v_s(\hat{\mathbb R})=\hat{\mathbb R}+is$, $\mathsf U$ and $\mathsf V$ commute, and
$\mathsf a_t\mathsf v_s\mathsf a_{-t}=\mathsf v_{e^ts}$. Let
$$\mathcal K=\{\Gamma g\in\Gamma\backslash G:\ g(\hat{\mathbb R})\subset\Lambda\}.$$
$\mathcal K$ is invariant under right multiplication by $G_{\mathbb R}$, and compact: it is closed, and if $g(\hat{\mathbb R})\subset\Lambda$ then $g(o)$ lies in the plane spanned by $g(\hat{\mathbb R})$, hence in $\mathrm{hull}(\Lambda)$; use (F2).

Suppose two different circles of $\mathcal S$ are tangent at $q$. Take $g$ with $g(\infty)=q$ and $g(\hat{\mathbb R})$ the first circle; the second one is $g(\hat{\mathbb R}+is)$ for some real $s\ne0$. So $\Gamma g\in\mathcal K_s:=\mathcal K\cap\mathcal K\mathsf v_{-s}$. This set is compact, not empty and
$\mathsf U$-invariant. Let $\mathsf Y\subset\mathcal K_s$ be a minimal non-empty closed $\mathsf U$-invariant subset.

*Step 1: there are $x\in\mathsf Y$ and $g_n\to e$ in $G$ with $g_n\notin\mathsf U$, $xg_n\in\mathsf Y$.* Let $x\in\mathsf Y$. The map $t\mapsto x\mathsf u_t$ is injective, because $\Gamma$ has no parabolic elements. The $\omega$-limit set of $x$ for $t\to+\infty$ is non-empty, closed and
$\mathsf U$-invariant, so it is $\mathsf Y\ni x$: there are $t_n\to+\infty$ with $x\mathsf u_{t_n}\to x$, that is $x\mathsf u_{t_n}=xg_n$, $g_n\to e$. If $g_n=\mathsf u_{\tau_n}$, then $\tau_n\to0$ and $x\mathsf u_{t_n-\tau_n}=x$, which contradicts injectivity for large $n$.

*Step 2.* Let $N_G(\mathsf U)=\{\begin{pmatrix}a&b\\0&a^{-1}\end{pmatrix}:a^2\in\mathbb R,\ b\in\mathbb C\}$ be the normaliser of $\mathsf U$ and $S=\{g\in N_G(\mathsf U):\mathsf Yg=\mathsf Y\}$, a closed group containing $\mathsf U$. If $g\in N_G(\mathsf U)$ and $\mathsf Yg\cap\mathsf Y\ne\emptyset$, then $g\in S$, since $\mathsf Yg$ is also a minimal closed
$\mathsf U$-invariant set.

*Step 3: $S\cap\mathsf A\mathsf V$ contains a one-parameter group.* It is a closed subgroup of the Lie group $\mathsf A\mathsf V$, so it is enough to find elements $\ne e$ of it that converge to $e$.
(i) Suppose $g_n\in N_G(\mathsf U)$ for infinitely many $n$. Then $g_n\in S$, $g_n=\begin{pmatrix}a_n&b_n\\0&a_n^{-1}\end{pmatrix}$ with $a_n>0$, $a_n\to1$, and $g_n\mathsf u_{t}$ with $t=-\operatorname{Re}b_n/a_n$ is an element of $S\cap\mathsf A\mathsf V$, tends to $e$, and is not $e$ because $g_n\notin\mathsf U$.
(ii) Otherwise we may assume $g_n=\begin{pmatrix}\alpha_n&\beta_n\\\gamma_n&\delta_n\end{pmatrix}\notin N_G(\mathsf U)$ for all $n$. For real $t,s$
$$\mathsf u_{-t}g_n\mathsf u_s=\begin{pmatrix}\alpha_n-t\gamma_n&\beta_n-t\delta_n+s(\alpha_n-t\gamma_n)\\ \gamma_n&\delta_n+s\gamma_n\end{pmatrix}.$$
When $|t\gamma_n|\le\frac14$ choose $s=s_n(t)=-\operatorname{Re}\frac{\beta_n-t\delta_n}{\alpha_n-t\gamma_n}$; the upper right entry becomes $i(\alpha_n-t\gamma_n)\,\frac{P_n(t)}{|\alpha_n-t\gamma_n|^2}$ with the real polynomial
$$P_n(t)=\operatorname{Im}\bigl[(\beta_n-t\delta_n)\overline{(\alpha_n-t\gamma_n)}\bigr]=\operatorname{Im}(\beta_n\bar\alpha_n)-t\operatorname{Im}(\beta_n\bar\gamma_n+\delta_n\bar\alpha_n)+t^2\operatorname{Im}(\delta_n\bar\gamma_n).$$
The pair $(t\gamma_n,P_n(t))$ is not constant in $t$: otherwise $\gamma_n=0$, $\delta_n=\alpha_n^{-1}$ and $\operatorname{Im}(\bar\alpha_n/\alpha_n)=0$, i.e. $\alpha_n^2\in\mathbb R$ (for $n$ large) and $g_n\in N_G(\mathsf U)$. Let $T_n$ be the largest $T$ such that $|t\gamma_n|\le\frac14$ and $|P_n(t)-P_n(0)|\le\frac14$ for $0\le t\le T$.
Then $0<T_n<\infty$, one of the two inequalities is an equality for $t=T_n$, and $T_n\to\infty$ because all non-constant coefficients tend to $0$. Pass to a subsequence such that $T_n\gamma_n\to\gamma_\infty$ and $P_n(T_n\tau)\to P_\infty(\tau)$ uniformly for $\tau\in[0,1]$ (polynomials of degree $\le2$), $P_\infty(0)=0$. Since
$T_n^2|\operatorname{Im}(\delta_n\bar\gamma_n)|$ is bounded and $T_n\to\infty$, $\operatorname{Im}(\bar\gamma_\infty)=\lim T_n\operatorname{Im}(\delta_n\bar\gamma_n)=0$, so $\gamma_\infty$ is real, $|\gamma_\infty|\le\frac14$, and $(\gamma_\infty\tau,P_\infty(\tau))$ is not constant. Hence for $t=T_n\tau$
$$\mathsf u_{-t}g_n\mathsf u_{s_n(t)}\longrightarrow h(\tau)=\begin{pmatrix}1-\tau\gamma_\infty&\ iP_\infty(\tau)/(1-\tau\gamma_\infty)\\0&(1-\tau\gamma_\infty)^{-1}\end{pmatrix}\in\mathsf A\mathsf V$$
(the lower right entry follows from $\det=1$). Now $x_n:=x\mathsf u_t\in\mathsf Y$ and $x_n\cdot\mathsf u_{-t}g_n\mathsf u_{s_n(t)}=xg_n\mathsf u_{s_n(t)}\in\mathsf Y$. For a limit point $x_\infty$ of $x_n$ we get $x_\infty\in\mathsf Y$, $x_\infty h(\tau)\in\mathsf Y$, so $h(\tau)\in S$ by Step 2. The curve $h$ is real-analytic, not constant and
$h(0)=e$; so $h(\tau)\to e$, $h(\tau)\ne e$ as $\tau\downarrow0$.

*Step 4: contradiction.* The one-parameter subgroups of $\mathsf A\mathsf V$ are $\mathsf V$ and the groups $\mathsf v_c\mathsf A\mathsf v_{-c}$, $c\in\mathbb R$.
If $\mathsf V\subset S$ and $\Gamma g_1\in\mathsf Y$, then $\Gamma g_1\mathsf v_\tau\in\mathsf Y\subset\mathcal K$, i.e. $g_1(\hat{\mathbb R}+i\tau)\subset\Lambda$ for all $\tau\in\mathbb R$, so $\Lambda=\hat{\mathbb C}$: impossible.
If $\mathsf v_c\mathsf A\mathsf v_{-c}\subset S$, put $\mathsf Y'=\mathsf Y\mathsf v_c$; then $\mathsf Y'\mathsf A=\mathsf Y'$, $\mathsf Y'\mathsf v_{-c}=\mathsf Y\subset\mathcal K$ and $\mathsf Y'\mathsf v_{s-c}=\mathsf Y\mathsf v_s\subset\mathcal K$. One of the numbers $-c,s-c$ is not $0$; call it $c'$. For $t\in\mathbb R$,
$\mathsf Y'\mathsf v_{e^tc'}=\mathsf Y'\mathsf a_t\mathsf v_{c'}\mathsf a_{-t}=\mathsf Y'\mathsf v_{c'}\mathsf a_{-t}\subset\mathcal K$, because $\mathsf A\subset G_{\mathbb R}$. So for $\Gamma g_1\in\mathsf Y'$ the set $\Lambda$ contains $g_1(\hat{\mathbb R}+ie^tc')$ for all $t$, hence an open disc. This contradicts (F3). $\square$

**Lemma 2.4 (discreteness).** $\mathcal S$ has no accumulation point in $\mathfrak C$. So $\mathcal S\cap\mathcal Q$ is finite for compact $\mathcal Q\subset\mathfrak C$, $\mathcal S$ is countable, and $\Gamma\backslash\mathcal S$ is finite.

*Proof.* Suppose $\sigma_n\in\mathcal S$, $\sigma_n\to\sigma\in\mathfrak C$, $\sigma_n\ne\sigma$. Then $\sigma\in\mathcal S$. Write $\sigma=g(\hat{\mathbb R})$. Since $\mathfrak{sl}_2(\mathbb C)=\mathfrak{sl}_2(\mathbb R)\oplus i\,\mathfrak{sl}_2(\mathbb R)$ and $\mathfrak{sl}_2(\mathbb R)$ is the Lie algebra of the stabiliser of $\hat{\mathbb R}$, for large $n$
$\sigma_n=g\exp(iZ_n)(\hat{\mathbb R})$ with $0\ne Z_n\in\mathfrak{sl}_2(\mathbb R)$, $Z_n\to0$. The orbit of $Z_n$ under $\operatorname{Ad}(G_{\mathbb R})$ is connected and unbounded, so there is $h_n\in G_{\mathbb R}$ with $\|\operatorname{Ad}(h_n^{-1})Z_n\|=1$. Pass to a subsequence with $\operatorname{Ad}(h_n^{-1})Z_n\to Z$, $\|Z\|=1$. As
$\det(\operatorname{Ad}(h_n^{-1})Z_n)=\det Z_n\to0$, $\det Z=0$: $Z$ is nilpotent. The points $\Gamma gh_n$ and $\Gamma g\exp(iZ_n)h_n=\Gamma gh_n\exp(i\operatorname{Ad}(h_n^{-1})Z_n)$ lie in the compact set $\mathcal K$. In the limit we get $\Gamma g'\in\mathcal K$ and $\Gamma g'\exp(iZ)\in\mathcal K$.
Write $Z=\operatorname{Ad}(h)\begin{pmatrix}0&c\\0&0\end{pmatrix}$ with $h\in G_{\mathbb R}$, $c\ne0$. Then $\Gamma g'h$ and $\Gamma g'\exp(iZ)h=\Gamma g'h\mathsf v_c$ lie in $\mathcal K$, so $\Lambda$ contains the tangent circles $g'h(\hat{\mathbb R})$, $g'h(\hat{\mathbb R}+ic)$, against Lemma 2.3.
For the last statement: the plane spanned by $\sigma\in\mathcal S$ lies in $\mathrm{hull}(\Lambda)$, so by (F2) a $\Gamma$-translate of it meets a fixed compact set, and circles whose planes meet a compact set form a compact subset of $\mathfrak C$. $\square$

**Lemma 2.5 (uniform finiteness and transversality).** There are $n_0\in\mathbb N$ and $C_0\ge1$, depending only on $\Gamma$, such that for $x\in\Lambda$, $0<r\le1$: (i) at most $n_0$ circles $\sigma\in\mathcal S$ with $\operatorname{rad}\sigma\ge r$ meet $B(x,16r)$; (ii) if $\sigma\ne\sigma'$ are two such circles and
$0<\epsilon\le1$, then $\{z\in B(x,16r):d(z,\sigma)\le\epsilon r,\ d(z,\sigma')\le\epsilon r\}$ is contained in the union of two discs of radius $C_0\epsilon r$.

*Proof.* Let $\mathcal Q\subset\mathfrak C$ be the compact set of circles of radius $\ge1$ that meet $B(0,16)$, and $k=\gamma g_{x,r}\in\mathcal Z$. If $\sigma$ is as in (i), then $\gamma\sigma=k(g_{x,r}^{-1}\sigma)\in\mathcal F:=\mathcal S\cap\mathcal Z\mathcal Q$, a finite set by Lemma 2.4. This gives (i) with $n_0=\max(1,\#\mathcal F)$. Two different circles in $\mathcal F$ are
disjoint or meet transversally in two points (Lemma 2.3). So there is $c_\Gamma>0$ with $d_s(z,\sigma_1)+d_s(z,\sigma_2)\ge c_\Gamma\min(1,d_s(z,\sigma_1\cap\sigma_2))$ for $z\in\hat{\mathbb C}$ and all pairs $\sigma_1\ne\sigma_2$ in $\mathcal F$ (with the convention $d_s(z,\emptyset)=1$). The elements of $\mathcal Z^{\pm1}$ are bi-Lipschitz for $d_s$ with a uniform constant, and on bounded sets $d_s$
is comparable to the Euclidean distance. Applying this with $\sigma_1=\gamma\sigma$, $\sigma_2=\gamma\sigma'$ to the point $\gamma z=kg_{x,r}^{-1}z$ gives (ii) for $\epsilon\le\epsilon_\Gamma$; for $\epsilon>\epsilon_\Gamma$ (ii) is trivial if $C_0\ge16/\epsilon_\Gamma$. $\square$

**Lemma 2.6 (positive length).** If $\sigma\in\mathfrak C$ and $\sigma\cap\Lambda$ has positive length, then $\sigma\subset\Lambda$.

*Proof.* Let $E=\sigma\cap\Lambda$ and let $p\in E$ be a density point of $E$ in $\sigma$; let $\ell\ni0$ be the line parallel to the tangent of $\sigma$ at $p$ and $\hat\ell=\ell\cup\{\infty\}\in\mathfrak C$. For $0<r\le1$ let $k_r\in\mathcal Z$ be as in Lemma 2.1 for $(p,r)$, so $g_{p,r}^{-1}\mathcal S=k_r^{-1}\mathcal S$.
*(a) The distance of $\hat\ell$ from $g_{p,r}^{-1}\mathcal S$ tends to $0$ as $r\to0$.* Otherwise there are $r_n\to0$ along which it stays $\ge c>0$, and we may assume $k_{r_n}\to k$. As $p$ is a density point, every point of $\ell$ is a limit of points of $g_{p,r_n}^{-1}E\subset k_{r_n}^{-1}\Lambda$. So $\hat\ell\subset k^{-1}\Lambda$, $k\hat\ell\in\mathcal S$, and
$k_{r_n}^{-1}k\hat\ell\in k_{r_n}^{-1}\mathcal S=g_{p,r_n}^{-1}\mathcal S$ converges to $\hat\ell$, a contradiction.
*(b)* Let $\mathcal N$ be a compact neighbourhood of $\hat\ell$ in $\mathfrak C$. Since $\mathcal S\cap\mathcal Z\mathcal N$ is finite and $\mathcal Z$ is compact, two different elements of $k_r^{-1}\mathcal S\cap\mathcal N$ have distance $\ge\delta_1>0$ with $\delta_1$ independent of $r$. So for small $r$ there is a unique $\sigma_r\in g_{p,r}^{-1}\mathcal S$ with distance $\le\delta_1/4$ from $\hat\ell$, and
$\sigma_r\to\hat\ell$ as $r\to0$. For $r'\in[r/2,r]$ the circle $\frac r{r'}\sigma_r=g_{p,r'}^{-1}g_{p,r}\sigma_r$ belongs to $g_{p,r'}^{-1}\mathcal S$ and is close to $\frac r{r'}\hat\ell=\hat\ell$; so it is $\sigma_{r'}$. Hence $\sigma^{(p)}:=g_{p,r}\sigma_r\in\mathcal S$ does not depend on $r$ for $0<r\le r_1(p)$. From $g_{p,r}^{-1}\sigma^{(p)}\to\hat\ell$ we see that $\sigma^{(p)}$ passes through $p$ with the same
tangent as $\sigma$.
*(c)* Suppose $\sigma\notin\mathcal S$. Then $\sigma^{(p)}\ne\sigma$ is tangent to $\sigma$ at $p$. A circle different from $\sigma$ is tangent to $\sigma$ in at most one point, and $\mathcal S$ is countable; so $E$ has only countably many density points. But almost every point of $E$ is a density point and $|E|>0$. $\square$

**Definition 2.7.** Let $H\ge8$, $\mu,\varsigma\in(0,1)$, $\Sigma\subset\mathbb R^2$ closed. A point $x$ is *$(H,\mu,\varsigma)$-good at scale $r$ with respect to $\Sigma$* if for every unit vector $v$ and every $t_0\in[\frac18,H]$
$$\bigl|\{t\in[t_0/2,2t_0]:\ d(x+trv,\Sigma)\le\varsigma r\}\bigr|<\mu t_0 .$$
A point $x\in\mathbb C$ is *$L$-near (a circle) at level $j$* if there is $\sigma\in\mathcal S$ with $\operatorname{rad}\sigma\ge2^{-j}$ and $d(x,\sigma)\le L^{-1}2^{-j}$.

**Lemma 2.8 (good or near).** For all $H\ge8$, $\mu\in(0,1)$, $L\ge1$ there is $\varsigma=\varsigma(\Gamma,H,\mu,L)\in(0,1)$ such that every $x\in\Lambda$ that is not $L$-near at level $j\ge0$ is $(H,\mu,\varsigma)$-good at scale $2^{-j}$ with respect to $\Lambda$.

*Proof.* Otherwise there are $\varsigma_n\to0$, $x_n\in\Lambda$, $r_n=2^{-j_n}$, unit vectors $v_n\to v$ and $t_n\in[\frac18,H]$ such that $x_n$ is not $L$-near at level $j_n$ and $E_n=\{t\in[t_n/2,2t_n]:d(x_n+tr_nv_n,\Lambda)\le\varsigma_nr_n\}$ has $|E_n|\ge\mu t_n\ge\mu/8$. Let $k_n=\gamma_ng_{x_n,r_n}\in\mathcal Z$, $k_n\to k$. The set $\limsup E_n\subset[\frac1{16},2H]$ has measure $\ge\mu/8$, and for $t$ in it
$d(tv_n,k_n^{-1}\Lambda)\le\varsigma_n$ for infinitely many $n$, so $tv\in k^{-1}\Lambda$. Hence the line $\mathbb Rv$ meets $k^{-1}\Lambda$ in positive length, and $k(\mathbb Rv\cup\{\infty\})\in\mathcal S$ by Lemma 2.6. The circles $\sigma_n':=k_n^{-1}k(\mathbb Rv\cup\{\infty\})\in k_n^{-1}\mathcal S=g_{x_n,r_n}^{-1}\mathcal S$ converge to $\mathbb Rv\cup\{\infty\}$. For large $n$ the circle
$g_{x_n,r_n}\sigma_n'\in\mathcal S$ has radius $\ge r_n$ and distance $\le r_n/L$ from $x_n$: $x_n$ is $L$-near at level $j_n$, a contradiction. $\square$

Lemmas 2.3, 2.4, 2.6 prove Theorem 3.

## 3. A recursion over blocks of scales

In this section $\mathsf X\subset D_1$, $\mathsf Y\subset D_2$ are arbitrary measurable sets. For $j\ge0$ let $\mathcal X_j$ be the set of $u\in\mathcal D_j$ with $u\cap\mathsf X\ne\emptyset$ and $\mathcal Y_j$ the set of $w\in\mathcal D_j$ with $w\cap\mathsf Y\neq\emptyset$.

A *block* is an interval $[a,b]$ with integers $k_0\le a<b\le N-k_0$; its *length* is $m=b-a$. A *multiplier* on it is a function $\mathsf m:\mathcal X_b\times\mathcal Y_{N-a}\to[-1,1]$. For $u\in\mathcal X_a$, $w'\in\mathcal Y_{N-b}$ let
$$M_{u,w'}[\mathsf m]=\bigl(\mathsf m(u',w)\,e^{i2^N\varphi(c_{u'},c_w)}\bigr)_{u'\in\mathcal X_b,u'\subset u;\ w\in\mathcal Y_{N-a},w\subset w'},\qquad \|\mathsf m\|_{[a,b]}:=2^{-m}\max_{u,w'}\|M_{u,w'}[\mathsf m]\|_{\ell^2\to\ell^2}.$$

**Lemma 3.1.** Let $(M_{\alpha\beta})$ be a finite matrix, $q^0\in\mathbb C^2$, $\epsilon>0$, $q_\beta\in\mathbb C^2$ with $|q_\beta-q^0|_\infty\le\epsilon/2$, and for each $\alpha$ let $\Psi_\alpha$ be holomorphic with $|\Psi_\alpha|\le B$ on $\{|q-q^0|_\infty<\epsilon\}$. Then $\|(\Psi_\alpha(q_\beta)M_{\alpha\beta})\|\le4B\|(M_{\alpha\beta})\|$. The same holds with rows and columns exchanged, and (with $2B$) for one complex variable.

*Proof.* By Cauchy's estimates $\Psi_\alpha(q)=\sum_{\kappa\in\mathbb N^2}b_{\alpha,\kappa}((q-q^0)/\epsilon)^\kappa$, $|b_{\alpha,\kappa}|\le B$. So the matrix is $\sum_\kappa\operatorname{diag}(b_{\alpha,\kappa})M\operatorname{diag}(((q_\beta-q^0)/\epsilon)^\kappa)$, with norms $\le B2^{-|\kappa|}\|M\|$, and $\sum_\kappa2^{-|\kappa|}=4$. $\square$

**Proposition 3.2.** There is an absolute constant $C_*$ with the following property. Let $N>2k_0$, $k_0=a_0<a_1<\dots<a_n=N-k_0$ and let $\mathsf m_s$ be a multiplier on $[a_{s-1},a_s]$. For $f\in L^2(\mathsf Y)$, $x\in\mathsf X$ put
$$T_{\mathsf m}f(x)=2^N\int_{\mathsf Y}e^{i2^N\varphi(x,y)}\prod_{s=1}^n\mathsf m_s\bigl(u_{a_s}(x),u_{N-a_{s-1}}(y)\bigr)f(y)\,dy .$$
Then $\|T_{\mathsf m}\|_{L^2(\mathsf Y)\to L^2(\mathsf X)}\le C(k_0)\prod_{s=1}^n\bigl(C_*\|\mathsf m_s\|_{[a_{s-1},a_s]}\bigr)$, and the Hilbert-Schmidt norm of $T_{\mathsf m}$ is
$2^N\bigl(\int_{\mathsf X\times\mathsf Y}\prod_s\mathsf m_s^2\,dx\,dy\bigr)^{1/2}$.

*Proof.* The second statement is clear. For $u\in\mathcal D_a$ let $u^{\mathbb C}=\{x\in\mathbb C^2:|x-c_u|_\infty<2^{-a}\}$. If $u'\subset u$ has level $b>a$, then $|c_{u'}-c_u|_\infty\le2^{-a-1}-2^{-b-1}$, so
$$|x-c_u|_\infty\le\tfrac34\,2^{-a}\quad\text{for }x\in(u')^{\mathbb C}.\tag{3.1}$$
For $u\in\mathcal X_{a_s}$, $w\in\mathcal Y_{N-a_s}$, $x\in u^{\mathbb C}$ define
$$F_s(u,w;x)=\int_{w\cap\mathsf Y}e^{i2^N[\varphi(x,y)-\varphi(x,c_w)]}\prod_{l\le s}\mathsf m_l\bigl(u_{a_l}(u),u_{N-a_{l-1}}(y)\bigr)f(y)\,dy,$$
where $u_{a_l}(u)$ is the square of level $a_l\le a_s$ that contains $u$. It is holomorphic in $x$. Put $\|F_s\|^2=\sum_{u,w}\sup_{x\in u^{\mathbb C}}|F_s(u,w;x)|^2$.

*Start.* For $s=0$: $u=D_1$, and by (1.3) $|e^{i2^N[\varphi(x,y)-\varphi(x,c_w)]}|=|e^{i2^N\Delta(x,c_{D_1};y,c_w)}|\le e^{5}$. So $\|F_0\|^2\le e^{10}\sum_w|w|\,\|f\|^2_{L^2(w)}\le C(k_0)2^{-2N}\|f\|^2$.
*End.* For $s=n$: $w=D_2$, and $T_{\mathsf m}f(x)=2^Ne^{i2^N\varphi(x,c_{D_2})}F_n(u,D_2;x)$ for $x\in u\in\mathcal X_{N-k_0}$. So $\|T_{\mathsf m}f\|^2\le2^{2N}2^{-2(N-k_0)}\|F_n\|^2=C(k_0)\|F_n\|^2$. (The factors $2^{-N}$ of the start and the normalisation $2^{-m}$ in $\|\mathsf m_s\|$, $\sum m_s=N-2k_0$, will cancel; in fact all powers of $2^{k_0}$ cancel as well and $C(k_0)$ can be taken absolute, but this is not needed.)

*Step from $a=a_{s-1}$ to $b=a_s$.* Let $u'\in\mathcal X_b$, $u'\subset u\in\mathcal X_a$, $w'\in\mathcal Y_{N-b}$, $x\in(u')^{\mathbb C}$. From the definition
$$F_s(u',w';x)=\sum_{w\in\mathcal Y_{N-a},\,w\subset w'}\mathsf m_s(u',w)\,e^{i2^N[\varphi(x,c_w)-\varphi(x,c_{w'})]}F_{s-1}(u,w;x).$$
Expand $F_{s-1}(u,w;x)=\sum_\kappa A_{w,\kappa}((x-c_u)2^a)^\kappa$ with $|A_{w,\kappa}|\le S_w:=\sup_{u^{\mathbb C}}|F_{s-1}(u,w;\cdot)|$, and by (3.1) the monomial is $\le(\frac34)^{|\kappa|}$. Next
$$2^N[\varphi(x,c_w)-\varphi(x,c_{w'})]=2^N[\varphi(c_{u'},c_w)-\varphi(c_{u'},c_{w'})]+2^N\Delta(x,c_{u'};c_w,c_{w'}),$$
and $y\mapsto e^{i2^N\Delta(x,c_{u'};y,c_{w'})}$ is holomorphic on $(w')^{\mathbb C}$ and bounded there by $\exp(2^N\cdot5\cdot2^{-b}2^{-(N-b)})=e^5$. Expand it in powers of $(y-c_{w'})2^{N-b}$; the coefficients are $\le e^5$ and at $y=c_w$ the monomials are $\le2^{-|\kappa'|}$. Hence
$$\sup_{x\in(u')^{\mathbb C}}|F_s(u',w';x)|\le e^5\sum_{\kappa,\kappa'}(\tfrac34)^{|\kappa|}\Bigl|\sum_wM_{u,w'}[\mathsf m_s]_{u'w}\,((c_w-c_{w'})2^{N-b})^{\kappa'}A_{w,\kappa}\Bigr|.$$
Taking $\ell^2$ norms over $u'\subset u$ and using Minkowski's inequality, $\bigl(\sum_{u'\subset u}\sup|F_s(u',w';\cdot)|^2\bigr)^{1/2}\le64e^5\,\|M_{u,w'}[\mathsf m_s]\|\bigl(\sum_{w\subset w'}S_w^2\bigr)^{1/2}$. Square and sum over $(u,w')$: $\|F_s\|\le64e^5\,2^{m_s}\|\mathsf m_s\|\,\|F_{s-1}\|$. $\square$

**Lemma 3.3 (trivial bounds).** Let $\mathsf m$ be a multiplier on a block of length $m$. (i) If $\mathsf m(u',w)=\mathsf m_1(u')\mathsf m_2(w)$ with $|\mathsf m_1|,|\mathsf m_2|\le1$, then $\|\mathsf m\|\le C_*$. (ii) If for all $u\in\mathcal X_a$, $w'\in\mathcal Y_{N-b}$ there are at most $B2^m$ squares $u'\in\mathcal X_b$, $u'\subset u$, and at most $B2^m$ squares $w\in\mathcal Y_{N-a}$, $w\subset w'$, then $\|\mathsf m\|\le B$.

*Proof.* (ii) The Hilbert-Schmidt norm of $M_{u,w'}[\mathsf m]$ is $\le B2^m$. (i) We may assume $\mathsf m\equiv1$ and that all $u'\subset u$, $w\subset w'$ occur. For $x\in u'$ (real)
$$2^N\varphi(c_{u'},c_w)=2^N\varphi(x,c_w)+2^N[\varphi(c_{u'},c_{w'})-\varphi(x,c_{w'})]+2^N\Delta(c_{u'},x;c_w,c_{w'}).$$
Expanding the exponential of the last term as in the last proof, we get for $z=(z_w)$ and every $x\in u'$
$$\bigl|(Mz)_{u'}\bigr|\le e^5\sum_\kappa2^{-|\kappa|}\Bigl|\sum_we^{i2^N\varphi(x,c_w)}z^{(\kappa)}_w\Bigr|,\qquad|z_w^{(\kappa)}|\le|z_w|.$$
Square, use Cauchy-Schwarz in $\kappa$, average over $x\in u'$ and sum over $u'$: $\|Mz\|^2\le C\sup_\kappa2^{2b}\int_u|\sum_we^{i2^N\varphi(x,c_w)}z_w^{(\kappa)}|^2dx$. Insert a cut-off $\chi((x-c_u)2^a)\ge\mathbf 1_u$, $\chi\in C_c^\infty((-1,1)^2)$, and expand the square. By (1.4) the phase
$t\mapsto2^N[\varphi(c_u+2^{-a}t,c_w)-\varphi(c_u+2^{-a}t,c_{\tilde w})]$ has gradient of size comparable to $\Omega=2^{N-a}|c_w-c_{\tilde w}|$ and higher derivatives $\le C\Omega$. So
$\int\chi e^{i\dots}dx\le C2^{-2a}(1+\Omega)^{-3}$. The points $2^{N-a}c_w$ are points of a unit lattice (shifted); Schur's test gives $\int\le C2^{-2a}\|z\|^2$. Altogether $\|M\|^2\le C2^{2(b-a)}$. $\square$

In particular $\|\mathbf 1_{\mathsf X}T\mathbf 1_{\mathsf Y}\|\le C(k_0)$ for all $N$; so in Proposition 1.1 we may always assume that $N$ is large, depending on $\Gamma$ and the position data. We enlarge $C_*$ so that it serves in 3.2 and 3.3.

## 4. Points that are far from circles at a positive proportion of scales

Let $N_\rho:=\lfloor\rho N\rfloor-\lceil\log_2C_1\rceil-3$. Then $C_12^{-\rho N}\le2^{-j-3}$ for $j\le N_\rho$, so
$$\text{every point of }X\cup Y\text{ has distance}\le2^{-j-3}\text{ from }\Lambda,\qquad0\le j\le N_\rho.\tag{4.1}$$
For $L\ge1$, $\alpha\in(0,1)$ let $Y^{\rm far}=Y^{\rm far}(\alpha,L)$ be the set of $y\in Y$ that fail to be $L$-near (Definition 2.7) at at least $\alpha N$ levels $j\in[0,N_\rho]$, and define $X^{\rm far}\subset X$ in the same way.

**Proposition 4.1.** For $\alpha\in(0,1)$, $L\ge1$ there is $\beta_1=\beta_1(\Gamma,\alpha,L)>0$ such that for $1-\frac\alpha{32}\le\rho<1$
$$\|\mathbf 1_XT\mathbf 1_{Y^{\rm far}}\|+\|\mathbf 1_{X^{\rm far}}T\mathbf 1_Y\|\le C(\mathrm{pos},\alpha,L,\rho)\,2^{-\beta_1N}.$$

The transpose of $T$ is an operator of the same form with $D_1,D_2$ exchanged. So it suffices to treat the first norm.

*Order of the constants in this section.* $r=\nu/8$ and $\alpha_1=\alpha/4$, $\alpha'=\alpha_1/32$ are given by $\Gamma$ and $\alpha$; the constants $C_1(r)$ of (4.5), $C_6(r)$ of Lemma 4.6 and $C_7(r)$ of Section 4.6 depend on $r$ only; then come $D_0,A_0,\epsilon_0$ (Lemma 4.6), then $\mu$ and $H=\mu^{-1}$ (Lemma 4.3); only now $L$ enters, through $\varsigma$ (Lemma 2.8); then $J,K$ (Lemma 4.3), $R_*$ (Lemma 4.6), $n',R^*,c_1,\beta_2$ (Section 4.6), and at the end the block length $m$ and $\beta_1$ (Section 4.2).
None of them depends on $N$, $\vartheta$ or the position data. The letter $\sigma$ in Section 4 is a real parameter, not a circle.

### 4.1 A statement for the Fourier transform

$\hat f(\xi)=\int f(x)e^{-ix\cdot\xi}dx$ on $\mathbb R^2$; for a bounded function $q$, $q(D)f$ is defined by $\widehat{q(D)f}=q\hat f$. Let $Q_k=k+[-\frac12,\frac12)^2$, $k\in\mathbb Z^2$.

**Proposition 4.2.** Let $r\in(0,\frac1{16}]$ and $\alpha_1\in(0,1)$. There are $H\ge8$ and $\mu\in(0,\frac18]$, depending only on $(r,\alpha_1)$, such that for every $\varsigma\in(0,1)$ there is $\beta_2=\beta_2(r,\alpha_1,\varsigma)>0$ with the following property.
Let $m\ge1$, $0\le m_1\le m$ be integers, $s_1\in[\frac14,4]$, $F\subset\mathbb R^2$ closed and not empty, $\Sigma\subset\mathbb R^2$ closed, $\mathcal W\subset\Sigma$ finite. Assume

* (H1) for $0\le i\le m-m_1$ and $k\in\mathbb Z^2$ the square $2^{-i}Q_k$ contains a disc of radius $2r2^{-i}$ disjoint from $F$;
* (H2) for every $\eta\in\mathcal W$ there are at least $\alpha_1m$ integers $j\in[0,m]$ such that $\eta$ is $(H,\mu,\varsigma)$-good at scale $s_12^j$ with respect to $\Sigma$.

Then $\|\mathbf 1_Ff\|\le C(r,\alpha_1,\varsigma,m_1)2^{-\beta_2m}\|f\|$ for all $f\in L^2(\mathbb R^2)$ with $\operatorname{supp}\hat f\subset\bigcup_{\eta\in\mathcal W}B(\eta,2)$.

If all $\eta$ are good at all scales, this is essentially Cohen's theorem in dimension 2; the point is that nothing is assumed at the other scales, and that the set of good scales may depend on $\eta$.

### 4.2 Proposition 4.2 implies Proposition 4.1

Put $r=\nu/8$ ($\nu$ from Lemma 2.2), $\alpha_1=\alpha/4$, take $H,\mu$ from Proposition 4.2, $\varsigma=\varsigma(\Gamma,H,\mu,2L)$ from Lemma 2.8, and $\beta_2=\beta_2(r,\alpha_1,\varsigma)$. Let $m$ be a large integer, to be chosen depending on $\Gamma,\alpha,L$. We apply Section 3 with $\mathsf X=X$, $\mathsf Y=Y$.
Divide $[k_0,N-k_0]$ into blocks of length $m$ and one last block of length $\le m$. A block $[a,b]$ with $b=a+m$ is *usable* if
$$a\ge k_0+m,\quad N-b\ge k_0+m,\quad b\le N_\rho,\quad N-a\le N_\rho .$$
Let $[a,b]$ be usable. By (4.1) we can choose for $w\in\mathcal Y_{N-a}$ a point $y_w\in\Lambda$ with $d(y_w,w)\le2^{-(N-a)-3}$. Let $\mathsf g(w)=1$ if $y_w$ fails to be $2L$-near at at least $\frac\alpha4m$ levels $j\in[N-b,N-a]$, and $\mathsf g(w)=0$ otherwise.

**(i) Many good blocks.** *Let $m\ge m(\alpha,L)\ge2$ and $N$ large. For $y\in Y^{\rm far}$ there are at least $\frac{\alpha N}{4m}$ usable blocks with $\mathsf g(u_{N-a}(y))=1$.* The intervals $[N-b,N-a]$ of the usable blocks cover $[0,N_\rho]$ up to at most $(1-\rho)N+C(\mathrm{pos},m)\le\frac{\alpha N}{16}$ levels. So at least $\frac{15}{16}\alpha N$ levels at which
$y$ is not $L$-near lie in these intervals. If $Z$ is the number of usable blocks whose interval contains at least $\frac\alpha2m$ such levels, then $\frac{15}{16}\alpha N\le Z(m+1)+\frac Nm\frac\alpha2m$, so $Z\ge\frac{7\alpha N}{16(m+1)}\ge\frac{\alpha N}{4m}$. Consider such a block and $w=u_{N-a}(y)$. Then $|y-y_w|\le2\cdot2^{-(N-a)}$. If $j\le N-a-\log_2(4L)$ and $y_w$
is $2L$-near at level $j$, then $y$ has distance $\le\frac1{2L}2^{-j}+2\cdot2^{-(N-a)}\le L^{-1}2^{-j}$ from the same circle and is $L$-near at level $j$. So $y_w$ fails to be $2L$-near at at least $\frac\alpha2m-\log_2(4L)-2\ge\frac\alpha4m$ levels of $[N-b,N-a]$.

**(ii) Gain in a good block.** *For a usable block $\|\mathsf g\|_{[a,b]}\le C(\Gamma,\alpha,L)2^{-\beta_2m}$ (the constant does not depend on $m$).* Fix $u\in\mathcal X_a$, $w'\in\mathcal Y_{N-b}$. Let $\mathsf B$ be the $2\times2$ matrix with $\xi\cdot\mathsf B\zeta=\partial_x\partial_y\varphi(\xi,\zeta)$ at $(c_u,c_{w'})$. By (1.5) $\mathsf B\zeta=2\vartheta\,\overline{(c_u-c_{w'})^{-2}\zeta}$: a similarity with ratio
$s_1=2\vartheta/|c_u-c_{w'}|^2\in[\frac14,\frac{9}{8}]$ by (1.1). Write $x=c_u+2^{-a}\tilde x$ and $\eta(y)=2^{N-a}\mathsf B(y-c_{w'})$. Since the entries of $\partial_x\partial_y\varphi$ have gradient $\le C/d_0$ on $\mathbb D$,
$$2^N\Delta(x,c_u;y,c_{w'})=\tilde x\cdot\eta(y)+\mathcal R(x,y),\qquad|\mathcal R|\le C2^N2^{-a}2^{-(N-b)}\frac{2^{-a}+2^{-(N-b)}}{d_0}\le C$$
for $x\in u^{\mathbb C}$, $y\in(w')^{\mathbb C}$, because $2^{-a},2^{-(N-b)}\le2^{-k_0-m}\le d_02^{-m}$. The other three terms in $\Delta$ depend on $x$ alone, on $y$ alone, or are constant. By Lemma 3.1 (applied to $\Psi_{u'}(y)=e^{i\mathcal R(c_{u'},y)}$) $\|M_{u,w'}[\mathsf g]\|\le C\|M'\|$, $M'=(\mathsf g(w)e^{i\tilde x_{u'}\cdot\eta_w})_{u',w}$ with
$\tilde x_{u'}=2^a(c_{u'}-c_u)\in\overline{Q_0}$, $\eta_w=\eta(c_w)$, $|\eta_w|_\infty\le2^m$. Let $\tilde u'=2^a(u'-c_u)$, a square of side $2^{-m}$. For $\tilde x\in\tilde u'$ we expand the exponential in $e^{i\tilde x_{u'}\cdot\eta_w}=e^{i\tilde x\cdot\eta_w}e^{i(\tilde x_{u'}-\tilde x)\cdot\eta_w}$ in powers of $2^{-m}\eta_w$; $\eta\mapsto e^{i(\tilde x_{u'}-\tilde x)\cdot\eta}$ is bounded by $C$ on
$|\eta|_\infty<2\cdot2^m$. As in the proof of Lemma 3.3 this gives for $z=(z_w)$, supported where $\mathsf g(w)=1$,
$$\|M'z\|^2\le C2^{2m}\sup_{|z'_w|\le|z_w|}\int_{X^*}\Bigl|\sum_wz'_we^{i\tilde x\cdot\eta_w}\Bigr|^2d\tilde x,\qquad X^*=\bigcup_{u'}\tilde u'\subset\overline{Q_0}.$$
Take $\phi\in\mathcal S(\mathbb R^2)$ with $\operatorname{supp}\hat\phi\subset B(0,1)$, $|\phi|\ge1$ on $\overline{Q_0}$, and $f=\phi\sum_wz_w'e^{i\tilde x\cdot\eta_w}$. Then $\operatorname{supp}\hat f\subset\bigcup_{\mathsf g(w)=1}B(\eta_w,1)$, and $\|f\|^2\le C\|z\|^2$ because the points $\eta_w$ are $\frac14$-separated. So
$$2^{-m}\|M_{u,w'}[\mathsf g]\|\le C\sup_f\|\mathbf 1_{X^*}f\|/\|f\|.$$
We check the hypotheses of Proposition 4.2 for $F=\overline{X^*}$, $\Sigma=\eta(\Lambda)$, $\mathcal W=\{\eta(y_w):w\subset w',\mathsf g(w)=1\}$. We have $|\eta_w-\eta(y_w)|\le\frac98(\frac1{\sqrt2}+\frac18)\le1$, so $\operatorname{supp}\hat f\subset\bigcup_{\mathcal W}B(\eta,2)$.
(H1): $F$ lies in the $2\cdot2^{-m}$-neighbourhood of $2^a(\Lambda-c_u)$, by (4.1) and $b\le N_\rho$. A square of side $2^{-i}$ contains a disc of radius $\frac12\nu2^{-i}$ disjoint from $2^a(\Lambda-c_u)$ (Lemma 2.2), hence a disc of radius $\frac12\nu2^{-i}-2\cdot2^{-m}\ge\frac14\nu2^{-i}=2r2^{-i}$ disjoint from $F$, if $i\le m-m_1$ with $m_1=\lceil\log_2(8/\nu)\rceil$.
(H2): if $y_w$ is not $2L$-near at level $j\in[N-b,N-a]$, then by Lemma 2.8 it is $(H,\mu,\varsigma)$-good at scale $2^{-j}$ with respect to $\Lambda$; the similarity $\eta(\cdot)$ has ratio $s_12^{N-a}$, so $\eta(y_w)$ is good at scale $s_12^{N-a-j}$ with respect to $\Sigma$, and $N-a-j\in[0,m]$. So (H2) holds with $\alpha_1=\frac\alpha4$. Proposition 4.2 gives (ii).

**(iii) Conclusion.** For a set $\mathfrak G$ of usable blocks let $\mathsf m_{\mathfrak G}$ be the family of multipliers $\mathsf g$ on the blocks of $\mathfrak G$, $1-\mathsf g$ on the other usable blocks and $1$ on the remaining blocks. By (i), $\mathbf 1_XT\mathbf 1_{Y^{\rm far}}=\sum_{\mathfrak G}T_{\mathsf m_{\mathfrak G}}\mathbf 1_{Y^{\rm far}}$, the sum over the sets with
$\#\mathfrak G\ge\frac{\alpha N}{4m}$. By Proposition 3.2, Lemma 3.3(i) and (ii) above
$$\|\mathbf 1_XT\mathbf 1_{Y^{\rm far}}\|\le C(k_0)\,2^{N/m}\,C(\Gamma,\alpha,L)^{N/m+2}\;2^{-\beta_2m\cdot\frac{\alpha N}{4m}} .$$
Fix $m=m(\Gamma,\alpha,L)$ so large that the product is $\le C2^{-\beta_2\alpha N/8}$. This proves Proposition 4.1 with $\beta_1=\beta_2\alpha/8$.

### 4.3 Damping functions

**Lemma 4.3.** For $r\in(0,\frac1{16}]$ and $D_0\ge1$ there are $\mu\in(0,\frac18]$, $H=\mu^{-1}$, $r_\circ\in(0,1)$ and $C_r$ ($r_\circ$ and $C_r$ depend only on $r$) such that for every $\varsigma\in(0,1)$ there are $J\in\mathbb N$ and $K\in(0,r]$ with $JK\ge32(D_0+1)$ and the following property. Let $\Sigma'\subset\mathbb R^2$ be closed, let $4\le R_1<\dots<R_J$, $R_{s+1}\ge4HR_s$, and assume that
$0$ is $(H,\mu,\varsigma/2)$-good at the scales $R_1,\dots,R_J$ with respect to $\Sigma'$. Then there is a continuous function $\psi$ on $\mathbb R^2$ with $\operatorname{supp}\psi\subset B(0,r/2)$ and

* (a) $|\hat\psi(\xi)|\le C_r(1+|\xi|)^{-4}$ for all $\xi$, and $|\hat\psi(\xi)|\ge\frac14$ for $|\xi|\le r_\circ$;
* (b) $|\hat\psi(\xi)|\le C_re^{-KR_s}(1+|\xi|)^{-4}$ whenever $1\le s\le J$, $|\xi|\ge R_s$ and $d(\xi,\Sigma')\le\frac\varsigma8R_s$.

*Proof.* Put $\sigma=r/(8\pi)$ and, with $c_2$ from (Co), $\mu=\min\bigl(\frac18,\frac{c_2\sigma}{320(D_0+1)}\bigr)$, $H=1/\mu$. Let
$$U_s=\{|\xi|\ge R_s,\ d(\xi,\Sigma')\le\tfrac\varsigma8R_s\}\cup\{|\xi|\ge HR_s\},\qquad\omega=-\sum_{s=1}^JR_s\Phi_s,$$
where $0\le\Phi_s\le1$ is smooth, $\Phi_s=1$ on $U_s$, $\operatorname{supp}\Phi_s\subset U_s(\frac\varsigma8R_s)$ and $|D^a\Phi_s|\le C(\varsigma R_s)^{-a}$ for $a\le3$ (mollify an indicator function). So
$$\Phi_s(\xi)\ne0\ \Longrightarrow\ |\xi|\ge\tfrac12R_s\ \text{ and }\ \bigl(d(\xi,\Sigma')\le\tfrac\varsigma4R_s\ \text{ or }\ |\xi|\ge\tfrac12HR_s\bigr).\tag{4.2}$$
*Regularity.* On $\operatorname{supp}\Phi_s$ we have $|\xi|\ge(1-\frac\varsigma8)R_s\ge3.5$, so $\omega=0$ for $|\xi|\le2$. $|\omega(\xi)|\le\sum_{R_s\le2|\xi|}R_s\le4|\xi|$. For $1\le a\le3$, $D^a\Phi_s(\xi)\ne0$ only if $\frac12R_s\le|\xi|\le HR_s$; since $R_{s+1}\ge4HR_s$ this happens for at most one $s$, and then $|D^a\omega(\xi)|\le CR_s(\varsigma R_s)^{-a}\le C\varsigma^{-3}(|\xi|/H)^{1-a}\le C\varsigma^{-3}H^2\langle\xi\rangle^{1-a}$.
So the regularity condition of (Co) holds with $C_{\rm reg}=C\varsigma^{-3}H^2\ge1$.
*Growth.* Let $|\xi|=\tau$, $v=\xi/\tau$. If $\int_{1/2}^2\Phi_s(t\xi)dt\neq0$, then $\tau\ge R_s/4$. If $R_s/4\le\tau\le HR_s/4$, put $t_0=\tau/R_s\in[\frac14,\frac H4]$; by (4.2) and goodness
$$\int_{1/2}^2\Phi_s(t\xi)dt=\frac1{t_0}\int_{t_0/2}^{2t_0}\Phi_s(t'R_sv)\,dt'\le\frac1{t_0}\bigl|\{t'\in[\tfrac{t_0}2,2t_0]:d(t'R_sv,\Sigma')\le\tfrac\varsigma2R_s\}\bigr|<\mu .$$
If $\tau>HR_s/4$ the integral is $\le\frac32$. Hence
$$\int_0^\infty\frac{G^*(\tau)}{1+\tau^2}d\tau\le\sum_{s=1}^JR_s\Bigl(\mu\int_{R_s/4}^\infty\frac{d\tau}{\tau^2}+\frac32\int_{HR_s/4}^\infty\frac{d\tau}{\tau^2}\Bigr)=J\Bigl(4\mu+\frac6H\Bigr)=10J\mu.$$
Choose $J=\lceil C_{\rm reg}/(10\mu)\rceil$. Then $\max(C_{\rm reg},10J\mu)=10J\mu$; put $K=c_2\sigma/(10J\mu)$. We have $K\le c_2\sigma/C_{\rm reg}\le r$ and $JK=c_2\sigma/(10\mu)\ge32(D_0+1)$. (Co) gives $\Theta$ with $|\Theta|\ge\frac12$ on $B(0,c_2\sigma)$, $|\Theta|\le C_re^{K\omega}$, so $|\Theta|\le C_r$ everywhere and $|\Theta|\le C_re^{-KR_s}$ on $U_s$, and the
inverse Fourier transform $(2\pi)^{-2}\int\Theta(\xi)e^{ix\cdot\xi}d\xi$ is supported in $|x|\le2\pi\sigma=r/4$. Let $\psi_0\in C_c^\infty(B(0,r/4))$ be a fixed function with $\int\psi_0=1$ and define $\psi$ by $\hat\psi=\Theta\hat\psi_0$. Then $\operatorname{supp}\psi\subset B(0,r/2)$, and (a), (b) hold with $r_\circ\le c_2\sigma$ so small that $|\hat\psi_0|\ge\frac12$ on $B(0,r_\circ)$. $\square$

It is essential that $H,\mu$ depend only on $(r,D_0)$, not on $\varsigma$.

**Lemma 4.4 (propagation of smallness).** Let $r,D_0,\varsigma,J,K$ be as in Lemma 4.3 and $\epsilon_0\in(0,1)$. There is $R_*^0=R_*^0(r,K,\epsilon_0)$ such that the following holds if, in Lemma 4.3, also $R_1\ge R_*^0$. Let $G\in L^2(\mathbb R^2)$ with $\hat G$ compactly supported in $\{\xi:d(\xi,\Sigma')\le\frac\varsigma8R_1\}$, $g=G*\psi$ and $\Xi=\int(1+|\xi|)^{-4}|\hat G(\xi)|d\xi$. Then
$\sup_{\mathbb R^2}|g|\le C_r\Xi$, and for every $x_0\in\mathbb R^2$
$$\sup_{B(x_0,D_0)}|g|\le C_re^{KR_J}\sup_{B(x_0,r/2)}|g|+\epsilon_0\Xi .\tag{4.3}$$

*Proof.* $\hat g=\hat\psi\hat G$, so $\int|\hat g|\le C_r\Xi$ and by (b) $\int_{|\xi|\ge R_s}|\hat g|\le C_re^{-KR_s}\Xi$ for $1\le s\le J$. We may assume $\Xi=1$. If $\sup_{B(x_0,r/2)}|g|\ge e^{-KR_J}$, (4.3) is clear. Assume the opposite. Put $b_s=\frac r2+(J-s)\frac K{32}$ for $0\le s\le J$; $b_0\ge D_0$. We show by descending induction for $s=J,\dots,1$:
$$\sup_{B(x_0,b_{s-1})}|g|\le C_r'e^{-KR_s/2}.\tag{4.4}$$
First, $\sup_{B(x_0,b_s)}|g|\le e^{-KR_s}$: for $s=J$ this is our assumption, and for $s<J$ it follows from (4.4) for $s+1$, since $R_{s+1}\ge4R_s$ and $C_r'\le e^{KR_1}$ if $R_*^0$ is large. Let $v$ be a unit vector and
$$g_s(z)=(2\pi)^{-2}\int_{|\xi|<R_s}\hat g(\xi)e^{i(x_0+zv)\cdot\xi}d\xi\quad(z\in\mathbb C),$$
an entire function with $|g_s(z)|\le C_re^{R_s|\operatorname{Im}z|}$ and $|g_s(t)-g(x_0+tv)|\le C_re^{-KR_s}$ for real $t$. So $|g_s(t)|\le2C_re^{-KR_s}$ for $|t|\le b_s$, and $|g_s|\le C_re^{KR_s}$ for $|\operatorname{Im}z|\le K$. Consider the disc $\{|z-b_s|<K\}$ and its slit $(b_s-K,b_s]\subset[-b_s,b_s]$ ($K\le r\le2b_s$). The function
$$\mathfrak h(z)=\tfrac4\pi\operatorname{Re}\arctan\sqrt{(z-b_s)/K}$$
is harmonic in the slit disc, has boundary values $0$ on the slit and $1$ on the circle: with $\zeta=\sqrt{(z-b_s)/K}$ in the half disc $\{|\zeta|<1,\operatorname{Re}\zeta>0\}$, $\operatorname{Re}\arctan(iy)=0$ for $|y|<1$ and $\operatorname{Re}\arctan e^{i\theta}=\frac\pi4$ for $|\theta|<\frac\pi2$. As $\log|g_s|$ is subharmonic and bounded above, the maximum principle gives (the boundary point where the slit meets the circle does not matter, since the functions are bounded above) for $0\le\delta\le\frac K{32}$
$$\log|g_s(b_s+\delta)|\le\log(2C_r)-KR_s+2KR_s\,\mathfrak h(b_s+\delta),\qquad\mathfrak h(b_s+\delta)\le\tfrac4\pi\sqrt{\tfrac1{32}}<\tfrac14 .$$
So $|g_s(t)|\le2C_re^{-KR_s/2}$ and $|g(x_0+tv)|\le3C_re^{-KR_s/2}$ for $0\le t\le b_{s-1}$. This is (4.4) with $C_r'=3C_r$. For $s=1$ we get $\sup_{B(x_0,D_0)}|g|\le C_r'e^{-KR_1/2}\le\epsilon_0$ if $R_*^0$ is large. $\square$

### 4.4 Commutators and weights

Let $\varpi\in C_c^\infty((-1,1)^2)$, $\varpi\ge0$, $\varpi_j=\varpi(\cdot-j)$, $\sum_{j\in\mathbb Z^2}\varpi_j=1$. For $a\in C^\infty(\mathbb R^2)$ put $|a|_j=\max_{|\kappa|\le6}\sup_{|x-j|\le8}|\partial^\kappa a(x)|$.

**Lemma 4.5.** Let $A\ge1$, $p\in C_c^\infty(\mathbb R^2)$, $|\partial^\kappa p|\le C_\kappa A^{-|\kappa|}$ for all $\kappa$. For $a\in C^\infty(\mathbb R^2)$ and $j,l\in\mathbb Z^2$
$$\|\varpi_j[a,p(D)]\varpi_l\|_{L^2\to L^2}\le C\,A^{-1}(1+|j-l|)^{-20}(|a|_j+|a|_l),$$
where $C$ depends only on the constants $C_\kappa$, not on the size of $\operatorname{supp}p$.

(The convolution kernel of $p(D)$ need not have a bounded $L^1$ norm, because $\operatorname{supp}p$ may be large and irregular. So the proof has to use $L^2$ bounds.)

*Proof.* For a bounded function $q$ with compact support let $k_q(z)=(2\pi)^{-2}\int q(\xi)e^{iz\cdot\xi}d\xi$. Let $b\in C_c^\infty(\mathbb R^2\times\mathbb R^2)$ be supported in a product of two squares of side $2$. Write $b(x,y)=\iint\hat b(\zeta,\zeta')e^{i(x\cdot\zeta+y\cdot\zeta')}d\zeta d\zeta'$; then $\iint|\hat b|\le C\|b\|_{C^5}$. The operator with kernel
$b(x,y)k_q(x-y)$ is $\iint\hat b(\zeta,\zeta')\,e^{ix\cdot\zeta}q(D)e^{iy\cdot\zeta'}d\zeta d\zeta'$, so its norm is $\le C\|q\|_\infty\|b\|_{C^5}$.
The kernel of $\varpi_j[a,p(D)]\varpi_l$ is $\varpi_j(x)(a(x)-a(y))\varpi_l(y)k_p(x-y)$. If $|j-l|\ge4$, then $|x-y|\ge\frac14|j-l|$ on its support; since $|z|^{20}k_p(z)=k_q(z)$ with $q=(-\Delta)^{10}p$, we can take $b=\varpi_j(x)(a(x)-a(y))\varpi_l(y)|x-y|^{-20}$, $\|b\|_{C^5}\le C|j-l|^{-20}(|a|_j+|a|_l)$, $\|q\|_\infty\le CA^{-20}$.
If $|j-l|<4$, write $a(x)-a(y)=\sum_{\iota=1,2}(x-y)_\iota a_\iota(x,y)$, $a_\iota(x,y)=\int_0^1(\partial_\iota a)(y+t(x-y))dt$. As $z_\iota k_p(z)=k_q(z)$ with $q=i\partial_\iota p$, $\|q\|_\infty\le CA^{-1}$, and $b=\varpi_j(x)a_\iota(x,y)\varpi_l(y)$ has $\|b\|_{C^5}\le C|a|_j$, the claim follows. $\square$

Let $r\in(0,\frac1{16}]$ be fixed. A positive smooth function $W$ on $\mathbb R^2$ is called *admissible* if
$$|\partial^\kappa(W^{1/2})|\le C_1(r)\,W^{1/2}\ (|\kappa|\le6),\qquad W(x)\le C_1(r)(1+|x-y|)W(y),\tag{4.5}$$
where $C_1(r)$ is the constant that comes out in (4.12) below; it depends only on $r$ and on a bump function $\mathsf h$ that is fixed once and for all. If $W$ is admissible and $p$ is as in Lemma 4.5, then
$$\|[W^{1/2},p(D)]f\|\le C(r)A^{-1}\|W^{1/2}f\| .\tag{4.6}$$
Indeed let $\mathsf w=W^{1/2}$, $Q_l^*=l+[-1,1]^2$. Then $|\mathsf w|_j\le C(r)\mathsf w(j)$, $\mathsf w(j)\le C(r)(1+|j-l|)\mathsf w(l)$, and, as $f=\sum_l\varpi_lf$ and $\|g\|^2\le C\sum_j\|\varpi_jg\|^2$,
$$\|[\mathsf w,p(D)]f\|^2\le C\sum_j\Bigl(\sum_l\|\varpi_j[\mathsf w,p(D)]\varpi_l\|\,\|f\|_{L^2(Q_l^*)}\Bigr)^2\le\frac{C(r)}{A^2}\sum_j\Bigl(\sum_l(1+|j-l|)^{-19}\mathsf w(l)\|f\|_{L^2(Q_l^*)}\Bigr)^2\le\frac{C(r)}{A^2}\|\mathsf wf\|^2 .$$

### 4.5 One step

**Lemma 4.6.** Let $r\in(0,\frac1{16}]$, $\alpha'\in(0,1)$. There are $D_0\ge2$ and $A_0\ge2$ depending only on $(r,\alpha')$, where $A_0$ may be replaced by any larger number depending only on $(r,\alpha')$, such that with $H,\mu$ from Lemma 4.3 for $(r,D_0)$ the following holds. For $\varsigma\in(0,1)$ let $J,K$ be as in Lemma 4.3. There is $R_*=R_*(r,\alpha',\varsigma)$, and for every $R^*\ge R_*$ there is
$c_1=c_1(r,\alpha',\varsigma,R^*)\in(0,\frac14]$ with the following property. Let $W$ be admissible; let $x_k\in\mathbb R^2$ with $B(x_k,2r)\subset Q_k$ ($k\in\mathbb Z^2$) and $\mathcal U=\bigcup_kB(x_k,r)$;
let $\Sigma$ be closed, $\mathcal E\subset\mathbb R^2$ a finite set such that for every $\eta'\in\mathcal E$ there are scales $R_*\le R_1<\dots<R_J\le R^*$, $R_{s+1}\ge4HR_s$, at which $\eta'$ is $(H,\mu,\varsigma)$-good with respect to $\Sigma$; let $p\in C^\infty(\mathbb R^2)$, $0\le p\le1$, $\operatorname{supp}p\subset\mathcal E(2A_0)$,
$|\partial^\kappa p|\le C_\kappa A_0^{-|\kappa|}$ (with fixed absolute constants $C_\kappa$). Then for every $f\in L^2(\mathbb R^2)$ with $\operatorname{supp}\hat f$ compact and contained in $\Sigma(2)$
$$\frac12\int_{\mathcal U}W|f|^2\ \ge\ c_1\Bigl(\int W|p(D)f|^2-\alpha'\int W|f|^2\Bigr).\tag{4.7}$$

*Proof.* Constants $C(r)$ depend on $r$ only. Let $w_k=\sup_{Q_k}W$. Fix $\phi\in\mathcal S(\mathbb R^2)$ with $\operatorname{supp}\hat\phi\subset B(0,1)$ and $|\phi|\ge1$ on $Q_0$; $\phi_k=\phi(\cdot-k)$, $G_k=\phi_kf$; $\operatorname{supp}\hat G_k\subset\Sigma(3)$. By (4.5) and the decay of $\phi$
$$\sum_kw_k|\phi_k|^2\le C(r)W,\qquad w_k\le C(r)W\ \text{on }Q_k .\tag{4.8}$$
Write $P=p(D)$.

*(1) Localisation.* $\int_{Q_k}|Pf|^2\le\int_{Q_k}|\phi_kPf|^2\le2\int_{Q_k}|PG_k|^2+2\|[\phi_k,P]f\|^2$. By Lemma 4.5 with $|\phi_k|_j\le C(1+|j-k|)^{-30}$ and $1+|l-k|\le(1+|l-j|)(1+|j-k|)$ we get, as in the proof of (4.6),
$$\|[\phi_k,P]f\|^2\le\frac C{A_0^2}\sum_j\Bigl(\sum_l(1+|j-l|)^{-10}(1+|l-k|)^{-10}\|f\|_{L^2(Q_l^*)}\Bigr)^2\le\frac C{A_0^2}\sum_l(1+|l-k|)^{-20}\|f\|^2_{L^2(Q_l^*)} .$$
Multiply by $w_k$ and sum over $k$, using (4.5):
$$\int W|Pf|^2\le2\sum_kw_k\int_{Q_k}|PG_k|^2+C(r)A_0^{-2}\int W|f|^2.\tag{4.9}$$

*(2) Base frequencies.* Let $\eta_l=r_\circ\,l$, $l\in\mathbb Z^2$, and $\chi_l(\xi)=\chi(\xi/r_\circ-l)$ with $\chi\in C_c^\infty(B(0,1))$, $\sum_l\chi(\cdot-l)=1$. Let $\mathcal L$ be the set of $l$ with $B(\eta_l,r_\circ)\cap\operatorname{supp}p\ne\emptyset$. For $l\in\mathcal L$ there is $\eta'\in\mathcal E$ with $|\eta_l-\eta'|\le3A_0$. If $R_*\ge6A_0/\varsigma$, then $0$ is
$(H,\mu,\varsigma/2)$-good with respect to $\Sigma-\eta_l$ at the scales $R_1,\dots,R_J$ of $\eta'$. Let $\psi_l$ be the function of Lemma 4.3 for $\Sigma'=\Sigma-\eta_l$. For fixed $k$ put
$$g_l=(e^{-i\eta_l\cdot x}G_k)*\psi_l,\qquad\hat g_l(\xi)=\hat\psi_l(\xi)\hat G_k(\xi+\eta_l),\qquad\Xi_l=\int(1+|\xi|)^{-4}|\hat G_k(\xi+\eta_l)|d\xi .$$
If $R_*\ge24/\varsigma$, then $\hat G_k(\cdot+\eta_l)$ is supported in $\{d(\xi,\Sigma')\le3\le\frac\varsigma8R_1\}$ and Lemma 4.4 applies to $g_l$ (for $R_*\ge R_*^0$). By Cauchy-Schwarz and $\sum_l(1+|\xi-\eta_l|)^{-4}\le C(r)$
$$\sum_l\Xi_l^2\le C(r)\|G_k\|^2.\tag{4.10}$$
*Locality.* As $\operatorname{supp}\psi_l\subset B(0,r/2)$, $g_l$ on $B(x_k,r/2)$ depends only on $G_k^\flat=\mathbf 1_{B(x_k,r)}G_k$; so $\sup_{B(x_k,r/2)}|g_l|\le C(r)\int(1+|\xi|)^{-4}|\widehat{G_k^\flat}(\xi+\eta_l)|d\xi$ by (a) of Lemma 4.3, and as in (4.10)
$$\sum_l\sup_{B(x_k,r/2)}|g_l|^2\le C(r)\int_{B(x_k,r)}|G_k|^2.\tag{4.11}$$

*(3) Reconstruction.* $PG_k=\sum_{l\in\mathcal L}u_l$, $u_l=P\chi_l(D)G_k=e^{i\eta_l\cdot x}\,q_l(D)g_l$ with $q_l(\xi)=p(\xi+\eta_l)\chi(\xi/r_\circ)/\hat\psi_l(\xi)$. By (a) of Lemma 4.3 and since $\psi_l$ is bounded by $C(r)$ and supported in the unit disc, $q_l$ is smooth, supported in $B(0,r_\circ)$, with derivatives bounded by constants $C_\kappa(r)$; so its kernel is $\le C(r)(1+|x|)^{-20}$ and
$|q_l(D)g_l|^2(x)\le C(r)\int(1+|x-y|)^{-20}|g_l(y)|^2dy$. Take $\phi^\flat\in\mathcal S$ with $|\phi^\flat|\ge1$ on $Q_0$, $\operatorname{supp}\widehat{\phi^\flat}\subset B(0,1)$; the functions $\phi^\flat(\cdot-k)u_l$ have Fourier supports in $B(\eta_l,2)$, which overlap at most $C(r)$ times. Hence
$$\int_{Q_k}|PG_k|^2\le C(r)\sum_{l\in\mathcal L}\int|\phi^\flat(x-k)|^2|q_l(D)g_l|^2dx\le C(r)\sum_{l\in\mathcal L}\int(1+|y-k|)^{-10}|g_l(y)|^2dy$$
$$\le C(r)\sum_{l\in\mathcal L}\Bigl(\sup_{B(x_k,D_0)}|g_l|^2+D_0^{-1}\Xi_l^2\Bigr)$$
(for $|y-x_k|\ge D_0\ge2$ use $|g_l|\le C(r)\Xi_l$). With (4.3), $R_J\le R^*$, (4.10), (4.11)
$$\int_{Q_k}|PG_k|^2\le C(r)e^{2KR^*}\int_{B(x_k,r)}|\phi_kf|^2+C(r)(\epsilon_0^2+D_0^{-1})\int|\phi_kf|^2 .$$

*(4) End.* Multiply by $w_k$, sum over $k$, use (4.8), (4.9): with a constant $C_6=C_6(r)$
$$\int W|Pf|^2\le C_6e^{2KR^*}\int_{\mathcal U}W|f|^2+C_6(\epsilon_0^2+D_0^{-1}+A_0^{-2})\int W|f|^2 .$$
$C_6$ does not depend on $D_0,A_0,\epsilon_0,\varsigma,J,K$, because $C_r$ and $r_\circ$ in Lemma 4.3 depend on $r$ only. Choose $D_0,A_0,\epsilon_0$ depending on $(r,\alpha')$ such that the last factor $C_6(\dots)$ is $\le\alpha'$, and $R_*=\max(R_*^0,6A_0/\varsigma,24/\varsigma)$. Then (4.7) holds with $c_1=\min(\frac14,\frac1{2C_6}e^{-2KR^*})$ (if the bracket in (4.7) is negative there is nothing to prove). $\square$

The important feature of (4.7) is that the error term carries the same small factor $c_1$ as the gain.

### 4.6 Iteration: proof of Proposition 4.2

Let $r,\alpha_1$ be given. Put $\alpha'=\alpha_1/32$, take $D_0,A_0$ from Lemma 4.6 and $H,\mu$ from Lemma 4.3; they depend only on $(r,\alpha_1)$. We take $A_0\ge C_7(r)/\alpha'$, where the constant $C_7(r)$ is fixed in the proof of (4.14). Let $\varsigma$ be given; we get $J,K,R_*$. Let $\ell_2=\lceil\log_2(4H)\rceil$, $j_*=\lceil\log_2(4R_*)\rceil$, $n'=\lceil8J\ell_2/\alpha_1\rceil$, $R^*=2^{j_*+n'+2}$ and $c_1$ from Lemma 4.6.
Let $m,m_1,s_1,F,\Sigma,\mathcal W,f$ be as in Proposition 4.2.

*Weights.* By (H1) there are for $0\le i\le m-m_1$ and $k\in\mathbb Z^2$ points $x_{i,k}$ with $B(x_{i,k},2r2^{-i})\subset2^{-i}Q_k$, $B(x_{i,k},2r2^{-i})\cap F=\emptyset$. Let $\mathsf h\in C_c^\infty(B(0,2))$, $0\le\mathsf h\le1$, $\mathsf h=1$ on $B(0,1)$, and
$$h_i(x)=\sum_k\mathsf h\bigl(2^i(x-x_{i,k})/r\bigr),\qquad W_0=1,\quad W_{i+1}=(1-\tfrac12h_i)W_i,\qquad E_i(f)=\int W_i|f|^2 .$$
Then $0<W_{i+1}\le W_i\le1$, $W_i=1$ on $F$, and **$W_i(2^{-i}\,\cdot)$ is admissible**:
$$|\partial^\kappa(W_i^{1/2})|\le C_1(r)2^{i|\kappa|}W_i^{1/2}\ (|\kappa|\le6),\qquad W_i(x)\le C_1(r)(1+2^i|x-y|)W_i(y).\tag{4.12}$$
Indeed $\log W_i=\sum_{i'<i}\log(1-\frac12h_{i'})$, and the derivatives of order $\kappa\neq0$ of the summands are $\le C_\kappa(2^{i'}/r)^{|\kappa|}$; summing over $i'<i$ gives the first statement. For the second one let $\tau=|x-y|$: the summands with $2^{i'}\tau\le1$ change by at most $C2^{i'}\tau/r$ between $x$ and $y$, in total by at most $C/r$; there are at most $1+\log_2(1+2^i\tau)$ indices $i'<i$ with $2^{i'}\tau>1$, and each
factor $1-\frac12h_{i'}$ changes at most by a factor $2$.

*Effective steps.* For $0\le i\le m-m_1$ let $\mathcal E_i$ be the set of $\eta\in\mathcal W$ that are good at at least $J\ell_2$ of the scales $s_12^j$, $j\in[i+j_*,i+j_*+n')\cap[0,m]$. Taking every $\ell_2$-th of them we find $J$ scales $R_1<\dots<R_J$ in $[2^iR_*,2^iR^*]$ with $R_{s+1}\ge4HR_s$ at which $\eta$ is good.
*Every $\eta\in\mathcal W$ lies in $\mathcal E_i$ for at least $\frac{\alpha_1}2m-C(r,\alpha_1,\varsigma,m_1)$ values of $i$.* Indeed let $\mathcal J\subset[0,m]$ be the set of $j$ in (H2). An element $j\in\mathcal J$ with $j_*+n'\le j\le m-m_1$ lies in exactly $n'$ of the windows. So $n'(\#\mathcal J-j_*-n'-m_1-2)\le n'\#\{i:\eta\in\mathcal E_i\}+J\ell_2(m+1)$, and $J\ell_2/n'\le\alpha_1/8$.

*One step.* Let $p_i\in C^\infty(\mathbb R^2)$, $0\le p_i\le1$, $p_i=1$ on $\mathcal E_i(2^iA_0)$, $\operatorname{supp}p_i\subset\mathcal E_i(2^{i+1}A_0)$, $|\partial^\kappa p_i|\le C_\kappa(2^iA_0)^{-|\kappa|}$ ($p_i=0$ if $\mathcal E_i=\emptyset$), $P_i=p_i(D)$. We apply Lemma 4.6 to $f(2^{-i}\,\cdot)$, $W_i(2^{-i}\,\cdot)$, $x_k=2^ix_{i,k}$, $2^{-i}\Sigma$, $2^{-i}\mathcal E_i$, $p_i(2^i\,\cdot)$; note that
$\operatorname{supp}\hat f\subset\Sigma(2)$ becomes a subset of $(2^{-i}\Sigma)(2)$. Since $W_i-W_{i+1}=\frac12h_iW_i\ge\frac12W_i$ on $\bigcup_kB(x_{i,k},r2^{-i})$, the result is, for $0\le i\le m-m_1$ and **every** $f$ with $\operatorname{supp}\hat f\subset\bigcup_{\mathcal W}B(\eta,2)$,
$$E_{i+1}(f)\le E_i(f)-c_1\bigl(E_i(P_if)-\alpha'E_i(f)\bigr).\tag{4.13}$$

*Reformulation with commuting multipliers.* Let $q_i=(1-c_1p_i^2)^{1/2}$, $Q_i=q_i(D)$. We claim
$$E_{i+1}(f)\le(1+4c_1\alpha')\,E_i(Q_if).\tag{4.14}$$
Put $\mathsf w=W_i^{1/2}$ (multiplication operator), $q_i=1-c_1\tau$, i.e. $\tau=p_i^2/(1+q_i)$; then $0\le\tau\le1$, $2\tau-c_1\tau^2=p_i^2$, and $\tau$ satisfies derivative bounds of the same form as $p_i$. Let $S$ be $P_i$ or $\tau(D)$. By (4.6), rescaled, $\|\mathsf wSf-S\mathsf wf\|\le C(r)A_0^{-1}\|\mathsf wf\|$. Below $O(A_0^{-1})$ denotes numbers bounded by $C(r)A_0^{-1}$. Since $\|S\|\le1$,
$$\|\mathsf wQ_if\|^2=\|\mathsf wf\|^2-2c_1\operatorname{Re}\langle\mathsf wf,\mathsf w\tau(D)f\rangle+c_1^2\|\mathsf w\tau(D)f\|^2$$
$$=\|\mathsf wf\|^2-c_1\langle(2\tau-c_1\tau^2)(D)\mathsf wf,\mathsf wf\rangle+c_1O(A_0^{-1})\|\mathsf wf\|^2=\|\mathsf wf\|^2-c_1\|P_i\mathsf wf\|^2+c_1O(A_0^{-1})\|\mathsf wf\|^2$$
$$=\|\mathsf wf\|^2-c_1\|\mathsf wP_if\|^2+c_1O(A_0^{-1})\|\mathsf wf\|^2 .$$
That is $E_i(f)-c_1E_i(P_if)\le E_i(Q_if)+c_1\alpha'E_i(f)$ and (from the last expression in the second line) $E_i(Q_if)\ge(1-c_1-c_1\alpha')E_i(f)\ge\frac12E_i(f)$, if $C_7(r)$ is large. With (4.13): $E_{i+1}(f)\le E_i(Q_if)+2c_1\alpha'E_i(f)\le(1+4c_1\alpha')E_i(Q_if)$.

*Iteration.* $Q_if$ has Fourier support in $\operatorname{supp}\hat f$, so (4.14) can be applied to it again with $i-1$. The operators $Q_i$ commute. With $m'=m-m_1-1$ (if $m'<0$ there is nothing to prove), since $W_{m'+1}=1$ on $F$ and $W_0=1$,
$$\|\mathbf 1_Ff\|^2\le E_{m'+1}(f)\le(1+4c_1\alpha')^{m}\,E_0\bigl(Q_0Q_1\cdots Q_{m'}f\bigr)\le e^{4c_1\alpha'm}(2\pi)^{-2}\int\prod_{i=0}^{m'}\bigl(1-c_1p_i(\xi)^2\bigr)|\hat f(\xi)|^2d\xi .$$
If $\xi\in B(\eta,2)$, $\eta\in\mathcal W$, then $p_i(\xi)=1$ for all $i$ with $\eta\in\mathcal E_i$ (as $A_0\ge2$). So the product is $\le(1-c_1)^{\alpha_1m/2-C}\le Ce^{-c_1\alpha_1m/2}$, and
$\|\mathbf 1_Ff\|^2\le C\exp\bigl(c_1\alpha_1m(\frac18-\frac12)\bigr)\|f\|^2$. This is Proposition 4.2 with $\beta_2=c_1\alpha_1/8$. $\square$

## 5. Points that are near circles at almost all scales

Let $L\ge2^{10}$, $0<\alpha\le\frac1{32}$, $\frac{31}{32}\le\rho<1$ and
$$X_0=X\setminus X^{\rm far}(\alpha,L),\qquad Y_0=Y\setminus Y^{\rm far}(\alpha,L):$$
a point of $X_0$ is $L$-near at all levels of $[0,N_\rho]$ except fewer than $\alpha N$. Put $\varepsilon(L)=\frac{\log_2\log_2L}{\log_2L}$ and
$$\varkappa=\varepsilon(L)+\alpha+(1-\rho).$$
$\mathfrak e$ denotes a factor of the form $C(\mathrm{pos},L)2^{C_\Gamma\varkappa N}$, where $C_\Gamma$ depends only on $\Gamma$ (not on $L,\alpha,\rho$, the position data or $N$). It may change from line to line; this happens a bounded number of times, and products of boundedly many such factors are again of this form.

**Proposition 5.1.** There is $L_0=L_0(\Gamma)$ such that for $L\ge L_0$ we have $\|\mathbf 1_{X_0}T\mathbf 1_{Y_0}\|\le\mathfrak e\,2^{-N/7680}$.

We may assume that $\mathcal S\ne\emptyset$ (otherwise no point is near a circle and $X_0=\emptyset$) and that $N$ is large in terms of $\Gamma,L,\mathrm{pos}$.

### 5.1 Types

Let $x\in X_0$ and let $\mathcal L(x)\subset[0,N_\rho]$ be the set of levels at which $x$ is $L$-near; it is not empty, because fewer than $\alpha N<N_\rho$ levels are missing. Let $a_1=\min\mathcal L(x)$. Among the circles $\sigma\in\mathcal S$ with $\operatorname{rad}\sigma\ge2^{-a_1}$ choose $\sigma_1$ with $d(x,\sigma_1)$ minimal (only finitely many of them have distance $\le2^{-a_1}$ from $x$, by (4.1) and Lemma 2.5(i); ties are decided by a fixed enumeration of $\mathcal S$).
Let $b_1$ be the largest $j\le N_\rho$ with $d(x,\sigma_1)\le L^{-1}2^{-j}$; $b_1\ge a_1$. Let $a_2=\min\{j\in\mathcal L(x):j>b_1\}$ and continue. This gives $0\le a_1\le b_1<a_2\le b_2<\dots<a_k\le b_k\le N_\rho$ and $\sigma_1,\dots,\sigma_k\in\mathcal S$ with
$$\mathcal L(x)\subset\bigcup_i[a_i,b_i],\qquad\operatorname{rad}\sigma_i\ge2^{-a_i},\qquad d(x,\sigma_i)\le L^{-1}2^{-b_i}.\tag{5.1}$$

*(a)* **$\sigma_1,\dots,\sigma_k$ are different, and $\operatorname{rad}\sigma_i<2^{-a_{i-1}}$ for $i\ge2$.** By the choice of $b_{i-1}$, $d(x,\sigma_i)\le L^{-1}2^{-a_i}\le L^{-1}2^{-b_{i-1}-1}<d(x,\sigma_{i-1})$: the distances decrease strictly. If $\operatorname{rad}\sigma_i\ge2^{-a_{i-1}}$, then $\sigma_i$ would have been preferred to $\sigma_{i-1}$.

*(b)* **$k\le k_{\max}:=(n_0+1)(\frac N{\log_2L}+1)$.** If $a_{p+n_0}-a_p\le\log_2L$, then with $r=2^{-a_{p+n_0}}$ the $n_0+1$ different circles $\sigma_p,\dots,\sigma_{p+n_0}$ have radius $\ge r$ and distance $\le L^{-1}2^{-a_p}\le r$ from $x$. By (4.1) there is $x^*\in\Lambda$ with $|x-x^*|\le r/8$, so all these circles meet $B(x^*,2r)$, against Lemma 2.5(i). So $a_{p+n_0}-a_p>\log_2L$ whenever $1\le p\le k-n_0$.

*(c)* Let $b_0=0$, $a_{k+1}=N$, $g_i=a_{i+1}-b_i$ ($0\le i\le k$). The levels strictly between $b_i$ and $a_{i+1}$ and those below $a_1$ are not in $\mathcal L(x)$. So **the total gap satisfies $\sum_{i=0}^kg_i\le\alpha N+k+(N-N_\rho)\le C_\Gamma\varkappa N+C(\mathrm{pos},L)$.**

*(d)* Let $q_i=\lfloor a_i+\log_2\operatorname{rad}\sigma_i\rfloor$, so $2^{q_i-a_i}\le\operatorname{rad}\sigma_i<2^{q_i-a_i+1}$. By (5.1) and (a)
$$q_i\ge0,\qquad q_i\le a_i-a_{i-1}\ (i\ge2),\qquad q_1\le a_1+C_\Gamma .\tag{5.2}$$

*(e)* For $u\in\mathcal D_j$, $0\le j\le N_\rho$, that meets $X$ let $\mathcal S(u)$ be the set of $\sigma\in\mathcal S$ with $\operatorname{rad}\sigma\ge2^{-j}$ that meet $B(c_u,4\cdot2^{-j})$. By (4.1) and Lemma 2.5(i), $\#\mathcal S(u)\le n_0$. Fix a numbering of each $\mathcal S(u)$. By (5.1) $\sigma_i\in\mathcal S(u_{a_i}(x))$; let $e_i\le n_0$ be its number.

The *type* of $x$ is $\mathbf t=(k;(a_i,b_i,q_i,e_i)_{i\le k})$. **For given $\mathbf t$ the circle $\sigma_i$ depends only on the square $u_{a_i}(x)$.**

*(f)* **The number of types is $\le\mathfrak e$.** The numbers $a_1,b_1-a_1,a_2-b_1,\dots,b_k-a_k,q_1,\dots,q_k$ are $3k$ non-negative integers with sum $\le2N+C_\Gamma$. There are $\binom{n+M}n\le(e(n+M)/n)^n$ tuples of $n$ non-negative integers with sum $\le M$, and this bound increases with $n$. As $N/k_{\max}\le\log_2L$, the number of types is
$\le(k_{\max}+1)(C_\Gamma\log_2L)^{3k_{\max}}n_0^{k_{\max}}\le\mathfrak e$.

Let $X_{\mathbf t}\subset X_0$ be the (measurable) set of points of type $\mathbf t$. For $y\in Y_0$ we use the same construction and write $a_i',b_i',q_i',\sigma_i',k',\mathbf t',Y_{\mathbf t'}$.

*(g)* **If $u\in\mathcal D_j$, $0\le j\le N$, then $X_{\mathbf t}\cap u$ meets at most $\mathfrak e\,2^{N-j}$ squares of $\mathcal D_N$.** We pass from level $j$ to level $N$ through the levels $b_i$ and $a_{i+1}$. In a gap a square is divided into $4^{\rm length}$ squares. If $a_i\le j'\le b_i$ and $\tilde u\in\mathcal D_{j'}$, then $\sigma_i$ is fixed on $X_{\mathbf t}\cap\tilde u$, and the points of $X_{\mathbf t}\cap\tilde u$ have distance
$\le2^{-b_i}$ from $\sigma_i$, a circle of radius $\ge2^{-j'}$; so they meet $\le C2^{b_i-j'}$ squares of $\mathcal D_{b_i}$. Altogether we get $\le C^{k+1}2^{N-j}2^{\sum g_i}\le\mathfrak e2^{N-j}$.

### 5.2 Circle blocks

Fix $\mathbf t,\mathbf t'$ and use Section 3 with $\mathsf X=X_{\mathbf t}$, $\mathsf Y=Y_{\mathbf t'}$. Let $I_i=[a_i,b_i]$ and $I'_{i'}=[N-b'_{i'},N-a'_{i'}]$. The endpoints of all these intervals that lie in $[k_0,N-k_0]$, together with $k_0,N-k_0$, divide $[k_0,N-k_0]$ into at most $4k_{\max}+1$ blocks. A block $J$ is a *circle block* if it is contained in $I_i\cap I'_{i'}$ for some $i,i'$; these are unique,
we write $i(J),i'(J)$, and $J=I_{i(J)}\cap I'_{i'(J)}\cap[k_0,N-k_0]$. The other blocks are *free*; by (c) their total length is $\le2\alpha N+2k_{\max}+2(N-N_\rho)$.

Let $J=[a,b]$ be a circle block, $m=b-a$, $u\in\mathcal X_a$, $w'\in\mathcal Y_{N-b}$. Since $a_i\le a$ and $a'_{i'}\le N-b$, the circle $\sigma=\sigma_{i(J)}$ is the same for all points of $X_{\mathbf t}\cap u$ and $\sigma'=\sigma'_{i'(J)}$ the same for all points of $Y_{\mathbf t'}\cap w'$. $\operatorname{rad}\sigma\ge2^{-a}$, $\operatorname{rad}\sigma'\ge2^{-(N-b)}$, and
by (5.1)
$$d(c_{u'},\sigma)\le2^{-b}\ (u'\in\mathcal X_b,u'\subset u),\qquad d(c_w,\sigma')\le2^{-(N-a)}\ (w\in\mathcal Y_{N-a},w\subset w').\tag{5.3}$$
So there are at most $C2^m$ such squares $u'$ and $C2^m$ such squares $w$; by Lemma 3.3(ii) **every multiplier on a circle block has norm $\le C_*$** (we enlarge $C_*$).

*Parametrisation.* Let $x(s)=z_\sigma+\operatorname{rad}(\sigma)\exp(i2^{-a}s/\operatorname{rad}\sigma)$ and $y(t)=z_{\sigma'}+\operatorname{rad}(\sigma')\exp(i2^{-(N-b)}t/\operatorname{rad}\sigma')$; $|x'|=2^{-a}$, $|y'|=2^{-(N-b)}$. The set $\sigma\cap B(c_u,2\cdot2^{-a})$ is an arc $x(I_u)$ with an interval $I_u$ of length $\le C$; $I_{w'}$ is defined in the same way.
Choose $s_{u'}\in I_u$ with $|x(s_{u'})-c_{u'}|\le2^{-b}$ and $t_w\in I_{w'}$ with $|y(t_w)-c_w|\le2^{-(N-a)}$. An interval of length $2^{-m}$ contains at most $C$ of the numbers $s_{u'}$ and at most $C$ of the numbers $t_w$. Put $\Phi(s,t)=2^{N-m}\varphi(x(s),y(t))$ and
$$\mathsf w(s,t)=\partial_s\partial_t\Phi=2\vartheta\operatorname{Re}\frac{e_\sigma(s)e_{\sigma'}(t)}{(x(s)-y(t))^2},\qquad e_\sigma=2^ax',\ e_{\sigma'}=2^{N-b}y'\ \text{unit tangent vectors}\tag{5.4}$$
(by (1.5) and $2^{N-m}2^{-a}2^{-(N-b)}=1$). As $\operatorname{rad}\sigma\ge2^{-a}$, $\operatorname{rad}\sigma'\ge2^{-(N-b)}$ and $2^{-a},2^{-(N-b)}\le d_0$, $\mathsf w$ and its first derivatives are bounded by $C$ for $s,t$ at distance $\le3$ from $I_u,I_{w'}$.

*Multipliers.* Let $\epsilon_1=\frac1{32}$, $I_p=[p,p+1)\cdot2^{-2\epsilon_1m}$ ($p\in\mathbb Z$), $3I_p$ the concentric interval of triple length. The pair $(p,q)$ is *bad* if $|\mathsf w(s,t)|\le2^{-\epsilon_1m}$ for some $(s,t)\in3I_p\times3I_q$, otherwise *good*. Let $\mathsf b_J(u',w)=1$ if $s_{u'}\in I_p$, $t_w\in I_q$ with $(p,q)$ bad, $\mathsf b_J(u',w)=0$ otherwise, and
$\mathsf g_J=1-\mathsf b_J$. Since $\mathsf w$ is Lipschitz,
$$\mathsf b_J(u',w)=1\ \Longrightarrow\ |\mathsf w(s_{u'},t_w)|\le C2^{-\epsilon_1m}.\tag{5.5}$$

**Lemma 5.2.** $\|\mathsf g_J\|_J\le C2^{-m/4}$ for every circle block $J$ of length $m$.

*Proof.* Fix $u,w'$ and let $M=(\mathsf g_J(u',w)e^{i2^N\varphi(c_{u'},c_w)})$. First we replace $\varphi(c_{u'},c_w)$ by $\varphi(x(s_{u'}),y(t_w))$. We have
$$\varphi(c_{u'},c_w)-\varphi(x(s_{u'}),y(t_w))=f_1(u')+f_2(w)+\Delta(c_{u'},x(s_{u'});c_w,c_{w'})+\Delta(x(s_{u'}),c_u;c_w,y(t_w)),$$
and by (1.3) $2^N\Delta(c_{u'},x(s_{u'});\cdot,c_{w'})$ is bounded by $5$ on $(w')^{\mathbb C}$, while $2^N\Delta(\cdot,c_u;c_w,y(t_w))$ is bounded by $20$ on $\{|x-c_u|_\infty<4\cdot2^{-a}\}$. Two applications of Lemma 3.1 (in the variable $y$ at the points $c_w$, and in the variable $x$ at the points $x(s_{u'})$, $|x(s_{u'})-c_u|_\infty\le2\cdot2^{-a}$) give $\|M\|\le C\|M^\sharp\|$,
$M^\sharp=(\mathsf g_J(u',w)e^{i2^m\Phi(s_{u'},t_w)})$.
Let $M^\sharp_{pq}$ be the part with $s_{u'}\in I_p$, $t_w\in I_q$, $(p,q)$ good. At most $C2^{2\epsilon_1m}$ values of $p$ and of $q$ occur, so $\|M^\sharp\|\le C2^{2\epsilon_1m}\max\|M^\sharp_{pq}\|$. Let $(p,q)$ be good, $t_q$ the centre of $I_q$, $z=(z_w)_{t_w\in I_q}$. For $|s-s_{u'}|\le2^{-m}$
$$2^m\Phi(s_{u'},t)=2^m\Phi(s,t)+f_3(u',s)+2^N\Delta(x(s_{u'}),x(s);y(t),y(t_q)),$$
and the last term is holomorphic and bounded by $C$ for complex $t$, $|t-t_q|<1$; $|t_w-t_q|\le\frac12$. Expanding its exponential in powers of $t-t_q$, squaring, averaging over $s$ and summing over $u'$ (the intervals $|s-s_{u'}|\le2^{-m}$ overlap at most $C$ times) we get
$$\|M^\sharp_{pq}z\|^2\le C2^m\sup_{|z_w'|\le|z_w|}\int\chi_p(s)\Bigl|\sum_we^{i2^m\Phi(s,t_w)}z_w'\Bigr|^2ds,$$
with $\chi_p\in C_c^\infty(3I_p)$, $0\le\chi_p\le1$, $\chi_p=1$ on the $2^{-m}$-neighbourhood of $I_p$ if $2^{-m}\le|I_p|$ (always true), $|\chi_p'|\le C2^{2\epsilon_1m}$. Expand the square; the coefficient of $z'_w\bar z'_{\tilde w}$ is
$\mathsf K=\int\chi_pe^{i2^mh}ds$ with $h(s)=\Phi(s,t_w)-\Phi(s,t_{\tilde w})$, $h'(s)=\int_{t_{\tilde w}}^{t_w}\mathsf w(s,t)dt$. As $(p,q)$ is good, $\mathsf w$ is continuous, has no zero on the connected set $3I_p\times3I_q$ and $|\mathsf w|>2^{-\epsilon_1m}$ there; so $|h'|\ge2^{-\epsilon_1m}|t_w-t_{\tilde w}|$ on $3I_p$, and $|h''|\le C|t_w-t_{\tilde w}|$. One integration by parts gives
$$|\mathsf K|\le2^{-m}\int\Bigl|\Bigl(\frac{\chi_p}{h'}\Bigr)'\Bigr|ds\le\frac{C2^{-m}}{|t_w-t_{\tilde w}|}\bigl(2^{3\epsilon_1m}+2^{2\epsilon_1m}\bigr)|3I_p|\le\frac{C2^{\epsilon_1m-m}}{|t_w-t_{\tilde w}|},\qquad|\mathsf K|\le C .$$
As every interval of length $2^{-m}$ contains at most $C$ of the $t_w$, $\sum_{\tilde w}|\mathsf K|\le C+C2^{\epsilon_1m}(1+m)$. Schur's test: $\|M^\sharp_{pq}\|^2\le C2^{m}2^{\epsilon_1m}(1+m)$. So $2^{-m}\|M\|\le C2^{2\epsilon_1m}2^{-m/2+\epsilon_1m/2}(1+m)^{1/2}\le C2^{-m/4}$, because $\frac52\epsilon_1<\frac1{10}$. $\square$

### 5.3 The measure of the bad set

**Lemma 5.3.** Let $\mathfrak B$ be a set of circle blocks (for the fixed types $\mathbf t,\mathbf t'$) of total length $\ge N/2$. Then
$$\bigl|\{(x,y)\in X_{\mathbf t}\times Y_{\mathbf t'}:\ \mathsf b_J(u_b(x),u_{N-a}(y))=1\text{ for all }J=[a,b]\in\mathfrak B\}\bigr|\le\mathfrak e\,2^{-2N}\,2^{-N/3840}.$$

By (g) (with $j=0$) $|X_{\mathbf t}|,|Y_{\mathbf t'}|\le\mathfrak e2^{-N}$; so the point is the gain $2^{-N/3840}$. We prepare the proof.

*One circle and one direction.* Let $\sigma$ be a circle, $\hat y\notin\sigma$, $e$ a unit vector, $\lambda\in(0,1)$, and $\operatorname{pow}=|\hat y-z_\sigma|^2-\operatorname{rad}(\sigma)^2$. Then
$$\Bigl\{\hat x\in\sigma:\ |\hat x-\hat y|\le2d_0,\ \Bigl|2\vartheta\operatorname{Re}\frac{e_\sigma(\hat x)e}{(\hat x-\hat y)^2}\Bigr|\le\lambda\Bigr\}\ \text{ lies in at most 4 arcs of }\sigma\text{ of total length}\le C\lambda\,\frac{d_0^2\operatorname{rad}\sigma}{|\operatorname{pow}|}.\tag{5.6}$$
Indeed $\hat x\mapsto v=(\hat x-\hat y)^{-1}$ maps $\sigma$ onto a circle $\tilde\sigma$ of radius $\operatorname{rad}(\sigma)/|\operatorname{pow}|$ and the tangent vector $e_\sigma(\hat x)$ to $-e_\sigma(\hat x)(\hat x-\hat y)^{-2}$, of length $|\hat x-\hat y|^{-2}$. So the condition says that the angle between the tangent of $\tilde\sigma$ at $v$ and a fixed direction has $|\cos|\le\lambda|\hat x-\hat y|^2/2\vartheta\le8\lambda$. Hence $v$ lies in two arcs of
$\tilde\sigma$ of total length $\le C\lambda\operatorname{rad}(\tilde\sigma)$. Go back to $\sigma$ with $|d\hat x|=|\hat x-\hat y|^2|dv|\le4d_0^2|dv|$; $\sigma\cap B(\hat y,2d_0)$ is an arc.
If $\operatorname{rad}\sigma\le d_0$, (5.6) also holds for $\lambda\ge1$: if the set is not empty, then $|\operatorname{pow}|\le2d_0(2\operatorname{rad}\sigma+2d_0)\le8d_0^2$, so the right side is at least the length of $\sigma$ (for a suitable absolute $C$).

*Big and small circles.* Call $i$ *big* (for $\mathbf t$) if $q_i-a_i\ge\log_2d_0-6$, else *small*. This depends only on $\mathbf t$. If $i$ is big, $\operatorname{rad}\sigma_i\ge d_0/64$; if $i$ is small, $\operatorname{rad}\sigma_i<d_0/32$. Let $j_0=\max(1,\lceil\log_2(64/d_0)\rceil)$, a constant $C(\mathrm{pos})$. If $i\ge2$ is big, then $a_{i-1}<j_0$ by (a). So if $i_b$ is the largest big index, then
$b_i<j_0$ for all $i\le i_b-2$: *apart from the circle blocks contained in $[0,j_0]$, $i(J)$ takes at most two big values.* In the same way, apart from the circle blocks contained in $[N-j_0,N]$, $i'(J)$ takes at most two big values.

*Proof of Lemma 5.3.* Let $\mathfrak B_{bb}$ be the set of $J\in\mathfrak B$ with $i(J)$ and $i'(J)$ big, and $\mathfrak B'=\mathfrak B\setminus\mathfrak B_{bb}$. $m_J$ is the length of $J$.

**Case A: $\sum_{\mathfrak B_{bb}}m_J\ge N/4$.** Since $(i(J),i'(J))$ determines $J$, all but at most 4 blocks of $\mathfrak B_{bb}$ lie in $[0,j_0]\cup[N-j_0,N]$. So (for large $N$) there is $J=[a,b]\in\mathfrak B_{bb}$ with $m=m_J\ge N/17$. Let $\sigma=\sigma_{i(J)}(x)$, $\sigma'=\sigma'_{i'(J)}(y)$. These circles have radius $\ge d_0/64$, so there are at most $C(\mathrm{pos})$ possibilities for
$(\sigma,\sigma')$ (Lemma 2.4); fix them. Let $\lambda=2^{-\epsilon_1m}$ and, for $\hat x\in\sigma,\hat y\in\sigma'$, $\mathsf W(\hat x,\hat y)=2\vartheta|\operatorname{Re}(e_\sigma(\hat x)e_{\sigma'}(\hat y)(\hat x-\hat y)^{-2})|$. By (5.5) the points $\hat x=x(s_{u'})$, $\hat y=y(t_w)$ belonging to $u'=u_b(x)$, $w=u_{N-a}(y)$ satisfy $\mathsf W(\hat x,\hat y)\le C\lambda$.
If $\sigma=\sigma'$, then $\mathsf W(\hat x,\hat y)=2\vartheta|\hat x-\hat y|^{-2}\ge\frac14$ (for the unit circle, $\hat x=e^{i\theta_1},\hat y=e^{i\theta_2}$, $e_\sigma e_{\sigma'}(\hat x-\hat y)^{-2}=\frac1{4\sin^2((\theta_1-\theta_2)/2)}=|\hat x-\hat y|^{-2}$ up to sign), impossible for large $N$. Let $\sigma\ne\sigma'$. On $\{\frac12d_0\le|\hat x-\hat y|\le2d_0\}$ $\mathsf W$ is Lipschitz with constant $C(\mathrm{pos})$, and
$2^{-b},2^{-(N-a)}\le2^{-m}\le\lambda$. So the product of the arc of length $2^{-b}$ around $\hat x$ and the arc of length $2^{-(N-a)}$ around $\hat y$ lies in $\{\mathsf W\le C(\mathrm{pos})\lambda\}$. These products have bounded overlap. Therefore the number of pairs $(u',w)$ that occur is
$$\le C(\mathrm{pos})2^{b+N-a}\,\bigl|\{(\hat x,\hat y)\in\sigma\times\sigma':\tfrac{d_0}3\le|\hat x-\hat y|\le2d_0,\ \mathsf W\le C(\mathrm{pos})\lambda\}\bigr|\le C(\mathrm{pos})2^{b+N-a}\int_{\sigma'}\min\Bigl(1,\frac\lambda{|\operatorname{pow}(\hat y)|}\Bigr)|d\hat y|$$
by (5.6). On $\sigma'$, with a suitable angle $\theta$ as parameter, $\operatorname{pow}(\hat y)=|\hat y-z_\sigma|^2-\operatorname{rad}(\sigma)^2=A+B\cos\theta$ with $(A,B)\ne(0,0)$ because $\sigma'\ne\sigma$. So $|\{|\operatorname{pow}|\le\tau\}|\le C(\sigma,\sigma')\tau^{1/2}$ and the integral is $\int_0^1|\{|\operatorname{pow}|<\lambda/\tau\}|d\tau\le C(\sigma,\sigma')\lambda^{1/2}$. By (g),
applied to $x$ in $u'$ and to $y$ in $w$, each pair $(u',w)$ contributes at most $\mathfrak e2^{N-b}2^a$ pairs of squares of $\mathcal D_N$. The measure in question is therefore $\le2^{-4N}\cdot\mathfrak e2^{b+N-a}\lambda^{1/2}2^{N-b+a}=\mathfrak e2^{-2N}2^{-m/64}$, and $m/64\ge N/1088$.

**Case B: $\sum_{\mathfrak B'}m_J>N/4$.** For small $i$ let $m_i^*=\max\{m_J:J\in\mathfrak B',i(J)=i\}$ ($0$ if there is no such $J$), and $m_i^*=0$ for big $i$; define $m'^*_{i'}$ in the same way with $i'(J)$. We claim
$$\sum_{J\in\mathfrak B'}m_J\le5\Bigl(\sum_im_i^*+\sum_{i'}m'^*_{i'}\Bigr)+2j_0 .\tag{5.7}$$
Consider the circle blocks $J$ with a fixed value of $i(J)$, ordered from left to right. If $J$ is neither the first nor the last of them, then $I'_{i'(J)}\subset I_{i(J)}$ and $J$ is the only circle block with its value of $i'(J)$. The same is true with $i,i'$ exchanged. Let $J\in\mathfrak B'$.
— $i(J)$ small, $J$ first or last for $i(J)$: total length $\le2\sum m_i^*$.
— $i(J)$ small, $J$ not first or last, $i'(J)$ small: $m_J=m'^*_{i'(J)}$, total $\le\sum m'^*_{i'}$.
— $i(J)$ small, $J$ not first or last, $i'(J)$ big: each value of $i'(J)$ occurs once; so apart from blocks in $[N-j_0,N]$ there are at most two such $J$, each of length $\le m^*_{i(J)}$: total $\le2\sum m_i^*+j_0$.
— $i(J)$ big: then $i'(J)$ is small, and by symmetry the total is $\le2\sum m'^*_{i'}+2\sum m'^*_{i'}+j_0$.
This proves (5.7). So for large $N$ one of the two sums is $\ge N/60$. By symmetry (exchange $x$ and $y$) we may assume $\sum_im_i^*\ge N/60$. For each $i$ with $m_i^*>0$ fix $J_i\in\mathfrak B'$ with $i(J_i)=i$, $m_{J_i}=m_i^*$. Fix $y\in Y_{\mathbf t'}$. We claim:
$$\text{the set }X_{\mathbf t}^y=\{x\in X_{\mathbf t}:\mathsf b_{J_i}(u_b(x),u_{N-a}(y))=1\ \forall i\text{ with }m_i^*>0,\ J_i=[a,b]\}\text{ meets at most }\mathfrak e2^{N-\frac12\epsilon_1\sum_im_i^*}\text{ squares of }\mathcal D_N.\tag{5.8}$$
Since $|Y_{\mathbf t'}|\le\mathfrak e2^{-N}$, (5.8) and Fubini bound the measure in the lemma by $\mathfrak e2^{-N}2^{-2N}2^{N-\frac12\epsilon_1N/60}=\mathfrak e2^{-2N-N/3840}$.

*Proof of (5.8).* Define for $i<k$
$$\ell_i=\max\bigl(a_i,\min(b_i,a_{i+1}-q_{i+1})\bigr),\qquad\ell_k=b_k,\qquad\Lambda_i=\ell_i-a_i .$$
We bound the number $\mathsf N_i$ of squares of $\mathcal D_{a_{i+1}}$ ($a_{k+1}=N$) that meet $X^y_{\mathbf t}\cap u$ for a square $u\in\mathcal D_{a_i}$. On $X_{\mathbf t}\cap u$ the circle $\sigma_i$ is fixed.

*From $a_i$ to $\ell_i$.* The points $x\in X_{\mathbf t}\cap u$ have distance $\le2^{-b_i}\le2^{-\ell_i}$ from $\sigma_i$ and $\operatorname{rad}\sigma_i\ge2^{-a_i}$, so they meet at most $C2^{\Lambda_i}$ squares of $\mathcal D_{\ell_i}$. If $m_i^*>0$ and $J_i=[a,b]$, we get more. Let $\hat y=y(t_w)$, $w=u_{N-a}(y)$, and let $e$ be the unit tangent vector of $\sigma'_{i'(J_i)}$ at $\hat y$; they are determined by $y$. Let $\hat x$ be a point of $\sigma_i$
nearest to $x\in X_{\mathbf t}^y\cap u$. Then $|\hat x-x(s_{u'})|\le C2^{-b}$ for $u'=u_b(x)$, and moving along $\sigma_i$ by $C2^{-b}$ changes $2\vartheta\operatorname{Re}(e_{\sigma_i}e(\cdot-\hat y)^{-2})$ by at most $C2^{-b}(\operatorname{rad}(\sigma_i)^{-1}+d_0^{-1})\le C2^{-b+a}=C2^{-m_i^*}$. With (5.5) $\bigl|2\vartheta\operatorname{Re}(e_{\sigma_i}(\hat x)e(\hat x-\hat y)^{-2})\bigr|\le C2^{-\epsilon_1m_i^*}$. As $i$ is small, $\operatorname{rad}\sigma_i<d_0/32$, and $\sigma_i$ passes at distance
$\le2^{-b}\le2^{-10}d_0$ from $D_1$; so $d(\hat y,\sigma_i)\ge\frac12d_0$ and $\operatorname{pow}\ge\frac14d_0^2$. By (5.6) $\hat x$ lies in at most 4 arcs of $\sigma_i$ of total length $\le C2^{-\epsilon_1m_i^*}\operatorname{rad}\sigma_i\le C2^{-\epsilon_1m_i^*+q_i-a_i}$. So $X_{\mathbf t}^y\cap u$ meets at most $C(1+2^{\Lambda_i+q_i-\epsilon_1m_i^*})$ squares of $\mathcal D_{\ell_i}$.

*From $\ell_i$ to $b_i$.* If $\ell_i<b_i$ (so $i<k$), then $\ell_i\ge a_{i+1}-q_{i+1}$ and $\operatorname{rad}\sigma_{i+1}\ge2^{q_{i+1}-a_{i+1}}\ge2^{-\ell_i}$. Let $\tilde u\in\mathcal D_{\ell_i}$, $\tilde u\subset u$. For $x\in X_{\mathbf t}\cap\tilde u$ we have $\sigma_{i+1}\in\mathcal S(\tilde u)$: at most $n_0$ possibilities. $\sigma_{i+1}\ne\sigma_i$, both have radius $\ge2^{-\ell_i}$, and $x$ has distance $\le2^{-b_i}$ from both. Fix one point $x^*\in\Lambda$ for the square $\tilde u$ with $\tilde u\subset B(x^*,2\cdot2^{-\ell_i})$; it exists by (4.1). By Lemma 2.5(ii)
(with centre $x^*$, $r=2^{-\ell_i}$, $\epsilon=2^{\ell_i-b_i}$), applied to $\sigma_i$ and each of the possible circles $\sigma_{i+1}$, the set $X_{\mathbf t}\cap\tilde u$ lies in the union of $2n_0$ fixed discs of radius $C_02^{-b_i}$. So $X_{\mathbf t}\cap\tilde u$ meets at most $C_\Gamma$ squares of $\mathcal D_{b_i}$.

*From $b_i$ to $a_{i+1}$.* A factor $4^{g_i}$.

Altogether $\mathsf N_i\le C_\Gamma4^{g_i}2^{E_i}$ with
$$E_i=\min\bigl(\Lambda_i,\ \max(0,\Lambda_i+q_i-\epsilon_1m_i^*)\bigr).$$
With $q_{k+1}:=0$ and $n_i=b_i-a_i$ we claim
$$E_i\le n_i+g_i-\tfrac12q_{i+1}+\tfrac12q_i-\tfrac12\epsilon_1m_i^*.\tag{5.9}$$
We have $n_i+g_i=a_{i+1}-a_i$. For $i<k$, $q_{i+1}\le n_i+g_i$ by (5.2), hence $\Lambda_i\le\max(0,a_{i+1}-q_{i+1}-a_i)=n_i+g_i-q_{i+1}$; for $i=k$ this is trivial. If $\Lambda_i+q_i-\epsilon_1m_i^*\ge0$, then $E_i\le\frac12\Lambda_i+\frac12(\Lambda_i+q_i-\epsilon_1m_i^*)$ and (5.9) follows. If $\Lambda_i+q_i-\epsilon_1m_i^*<0$, then $E_i=0$, and the
right side of (5.9) is $\ge(n_i+g_i)-\frac12(n_i+g_i)-\frac12n_i\ge0$ since $\epsilon_1m_i^*\le m_i^*\le n_i$.
Now sum: $\sum_{i=1}^k(n_i+g_i)=N-a_1$, $\sum_{i=1}^k(\frac12q_i-\frac12q_{i+1})=\frac12q_1\le\frac12a_1+C_\Gamma$. The number of squares of $\mathcal D_{a_1}$ that meet $D_1$ is $\le4^{a_1}$. So $X_{\mathbf t}^y$ meets at most
$$4^{a_1}\prod_{i=1}^k\mathsf N_i\le C_\Gamma^{k+1}\,2^{2a_1+2\sum_{i\ge1}g_i+N-a_1+\frac12a_1-\frac12\epsilon_1\sum m_i^*}\le\mathfrak e\,2^{N-\frac12\epsilon_1\sum m_i^*}$$
squares of $\mathcal D_N$, by (b) and (c) ($a_1=g_0$). This is (5.8). $\square$

### 5.4 Proof of Proposition 5.1

Fix types $\mathbf t,\mathbf t'$ and let $\mathfrak J$ be the set of circle blocks. For $\mathfrak G\subset\mathfrak J$ let $T_{\mathfrak G}$ be the operator $T_{\mathsf m}$ of Proposition 3.2 with $\mathsf g_J$ on the blocks $J\in\mathfrak G$, $\mathsf b_J$ on $J\in\mathfrak J\setminus\mathfrak G$, and $1$ on the free blocks. Then $\mathbf 1_{X_{\mathbf t}}T\mathbf 1_{Y_{\mathbf t'}}=\sum_{\mathfrak G}T_{\mathfrak G}$, a sum of at most $2^{4k_{\max}+1}\le\mathfrak e$ terms.

If $\sum_{\mathfrak G}m_J\ge N/4$, then by Proposition 3.2, Lemma 3.3, Section 5.2 and Lemma 5.2 $\|T_{\mathfrak G}\|\le C(k_0)C^{4k_{\max}+1}2^{-N/16}\le\mathfrak e2^{-N/16}$.

If $\sum_{\mathfrak G}m_J<N/4$, then the total length of $\mathfrak J\setminus\mathfrak G$ is at least $N-2k_0-2\alpha N-2k_{\max}-2(N-N_\rho)-\frac N4\ge\frac N2$, for $L\ge L_0(\Gamma)$ and large $N$ (recall $\alpha,1-\rho\le\frac1{32}$). By Proposition 3.2 and Lemma 5.3 with $\mathfrak B=\mathfrak J\setminus\mathfrak G$
$$\|T_{\mathfrak G}\|\le\|T_{\mathfrak G}\|_{HS}\le2^N\bigl(\mathfrak e2^{-2N}2^{-N/3840}\bigr)^{1/2}\le\mathfrak e2^{-N/7680}.$$
Summing over $\mathfrak G$ and over the at most $\mathfrak e^2$ pairs of types (5.1(f)) gives Proposition 5.1. $\square$

## 6. End of the proof of Proposition 1.1

Let $C_\Gamma$ be the constant in the exponent of $\mathfrak e$ in Proposition 5.1. Choose, in this order and depending only on $\Gamma$: $L\ge\max(L_0(\Gamma),2^{10})$ with $C_\Gamma\varepsilon(L)\le2^{-16}$; $\alpha\le\frac1{32}$ with $C_\Gamma\alpha\le2^{-16}$; $\rho<1$ with $1-\rho\le\frac\alpha{32}$ and $C_\Gamma(1-\rho)\le2^{-16}$. Then $C_\Gamma\varkappa\le3\cdot2^{-16}$. We have
$$\mathbf 1_XT\mathbf 1_Y=\mathbf 1_XT\mathbf 1_{Y^{\rm far}}+\mathbf 1_{X^{\rm far}}T\mathbf 1_{Y_0}+\mathbf 1_{X_0}T\mathbf 1_{Y_0}.$$
The first two terms are $\le C(\mathrm{pos})2^{-\beta_1N}$ with $\beta_1=\beta_1(\Gamma,\alpha,L)$ (Proposition 4.1), the third is $\le C(\mathrm{pos})2^{-N/7680+3\cdot2^{-16}N}\le C(\mathrm{pos})2^{-2^{-14}N}$. So Proposition 1.1 holds with $\beta=\min(\beta_1,2^{-14})$ and this $\rho$; both depend only on $\Gamma$. By 1.3 Theorem 1 is proved, and with (DZ) Theorem 2. $\square$

## 7. Remarks

**7.1 The critical examples.** (1) $\Lambda$ a round circle (cocompact Fuchsian $\Gamma$, $\delta=1$): every point of $X\cup Y$ is $L$-near at all levels $j\le N_\rho-\log_2L$ with $2^{-j}\le\operatorname{rad}\Lambda$, so $X^{\rm far}=Y^{\rm far}=\emptyset$ for large $N$, and there is essentially one circle block; $\mathsf w=2\vartheta|x-y|^{-2}$ has no zero and Lemma 5.2 alone gives the gain. (The true gap is $\frac12$ here.)
(2) Convex core with totally geodesic boundary: $\mathcal S$ contains the boundary circles of the components of the complement of $\Lambda$; Lemmas 2.4, 2.5 give the uniform separation that is used. (3) Two circles $\sigma,\sigma'\subset\Lambda$ that cross at right angles at $p$ and $p'$: for $x\in\sigma$ near $p$, $y\in\sigma'$ near $p'$ the mixed derivative of the phase along $\sigma\times\sigma'$ is small, and no local
argument at one pair of dual scales gives a gain (locally this is the pair of orthogonal lines for which the Fourier uncertainty principle fails). In coordinates with $p=0$, $p'=\infty$, $x=s\in\mathbb R$, $y=1/(it)$ the phase is $\log(1+s^2t^2)$ up to functions of $s$ or $t$ alone; the bad set $\{|st|\lesssim2^{-\epsilon_1m}\}$ is small. This is Case A. (4) Points near different circles at different scales: these are the types; the number of
types is $2^{o(N)}$ as $L\to\infty$, and the gain is collected block by block (Case B), where the blocks have the lengths dictated by $x$ and $y$, not a fixed length.

**7.2 Steps that I regard as delicate.**
* Lemma 2.3 (no tangent circles, hence discreteness of $\mathcal S$). It is a case of the classical argument of Margulis and Dani-Margulis with minimal sets of unipotent flows; it uses that $\Gamma$ has no parabolic elements and that $\Lambda$ has no interior. (Ratner's classification of measures invariant under unipotent groups should give a shorter proof; it is not used here.) Without discreteness the counting in Section 5 would fail.
* The order of the constants in Section 4: $H,\mu$ (the range and the proportion in "good") depend on the porosity constant $r$ and on $\alpha$ only; $L$ enters afterwards through $\varsigma$ (Lemma 2.8, by compactness, hence not effective), then $J,K,R_*,n',R^*,c_1,m$.
* Estimate (4.7): the error is $c_1\alpha'$, not merely small. This is why the damping functions are attached to base frequencies and are compactly supported in $x$; a smooth cut-off to the good frequencies has tails that are much larger than $c_1$.
* The constants $C_*$ in Proposition 3.2 are absolute; the number of blocks is $N/m$ in Section 4 and $\le C_\Gamma N/\log_2L$ in Section 5; so the loss is $2^{o(N)}$ as $m\to\infty$, $L\to\infty$, while the gains per unit of scale do not depend on $m$, and in Section 5 not on $L$.
* Section 5 uses that the dimension is $1+1=2$: sets of points near circles at almost all scales have dimension $\le1+o(1)$. In $\mathbb H^{d+1}$, $d\ge3$, this borderline situation does not occur and the argument does not apply as it stands.

**7.3 What this settles.** The Claim, for every non-elementary torsion-free convex cocompact $\Gamma\subset PSL_2(\mathbb C)$ with $\Lambda\ne S^2$, with the resolvent bound of Dyatlov and Zahl; in particular for convex cores with totally geodesic boundary and for all $\delta\in(0,2)$. In the collection it settles the case of hyperbolic 3-manifolds in P399 and item (2) under "What remains" in P402 for $d=2$.
**What it does not settle.** $\beta$ is not explicit (compactness in Lemmas 2.5, 2.8; the constant $c_1$ is extremely small) and no dependence of $\beta$ on $\delta$ alone is claimed. Nothing is claimed for hyperbolic manifolds of dimension $\ge4$ whose limit sets contain round circles, for variable curvature in dimension $\ge3$, or for groups with parabolic elements.

**7.4 What is due to others.** The reduction of the gap to the fractal uncertainty principle: Dyatlov-Zahl. The use of damping functions with a base frequency, the iteration over scales: Bourgain-Dyatlov (Ann. of Math. 187 (2018), arXiv:1612.09040), Han-Schlag, Cohen; the multiplier theorem (Co): Cohen. The argument for Lemma 2.3 follows the method of Margulis and Dani-Margulis for minimal sets of unipotent flows. The idea to iterate with weights that change while the function $f$ stays fixed is taken from V. Badalucco, L. Franchi, *A simple proof of the fractal uncertainty principle over $\mathbb R^d$*,
arXiv:2612.35433v1 (unrefereed; they use $\int|f|^2/(1+2^id(x,F))$); none of their statements is used. That a limit set which is not line porous contains a round circle is proved by a compactness argument in Z. Tao, arXiv:2403.19550v2, Appendix A; Lemma 2.8 is a stronger statement in the same spirit. New here, as far as I know: the use of discreteness of the circles in $\Lambda$ (Theorem 3 in this generality I have not found stated, but it is close to known applications of unipotent dynamics), the recursion with sharp cut-offs in Section 3, the uncertainty principle
Proposition 4.2 under a condition on a positive proportion of scales at each frequency separately, and the treatment of near-circle points by types, variable blocks and the Hilbert-Schmidt norm in Section 5.

**7.5 Statement on sources and checks.** I was given only the statement. The proof was found and written without notes of other agents. A first draft contained one wrong estimate (it used that the convolution kernels of the multipliers $p_i(D)$ have uniformly bounded $L^1$ norms); it was replaced by Lemma 4.5 and the smooth weights (4.12).
The text was then read line by line by two fresh agents that saw only the manuscript and the arXiv sources of the quoted papers (one for Sections 0-4, one for Sections 1, 3, 5, 6). They found no gap; their minor remarks are incorporated. This does not replace an independent referee.
