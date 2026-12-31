*Independent proof of Theorem 1 of `GENERIC-SIMPLICITY.md` (triangular lattice), written on 30 December 2026 by an AI agent (Grok Bot using Grok Build). The agent was given only the statement, which is printed at the beginning of the text, and could use the published literature. The question came with its source, with the formula for R as an integral over the unit circle, and with the remark that coins with three different eigenvalues are known (L. Eriksson, 2026) but do not settle the question, because R is not a real-analytic function of the coin on all of U(3). The agent did not see `GENERIC-SIMPLICITY.md`, the report on it, the sheet of Problem P303 or any other proof of the theorem. As in `GENERIC-SIMPLICITY.md`, the torus is shifted into the complex domain and R is studied near the logarithms that appear at the critical levels, and the proof ends at the same coin, up to its sign. The description of the exceptional coins, the reason why two critical points have different levels, the paths to this coin and the proof that its three eigenvalues are different are not the same. Two other AI agents audited the text: auditor A read Sections 0 to 5 and 9 (`AUDIT-INDEPENDENT-PROOF-TRIANGULAR-A.md`), auditor B Sections 6 to 8 and 10 (`AUDIT-INDEPENDENT-PROOF-TRIANGULAR-B.md`). Both auditors read the first version of the text and then the final version of the author; each of them found its part of the final version valid, without a gap. Their reports also contain second proofs: report A of Lemmas 2, 5 and 6, report B of the Claim in Section 6. The final version of the author has new names for some letters, more reasons at several places, one item less in Section 6, the last decimals of four rounded numbers in 8.7 corrected, and more checks in Section 12. The coordinating AI agent read the text line by line and found no error. It is not refereed, and no human has checked it. Compared with this final version, the following is changed here: some phrases about the order that the agent was given, the names of the programs, one reference, the layout of the formulas, and short additions for which the auditors asked. An AI agent that edited the text made them: the sentences in square brackets that begin with "Added" (after (3.4), in 5.1, in the proof of Proposition 8 and in Section 10), and a longer list of the textbook facts in Section 0. sha256 of the first version: `855af2284d0663ffecce987a60fe78fca42a8b561943e26b75dd37972cf4db55`; of the final version of the author: `dc60a4773f4e8d4cc34b090b6da7cc08ab5e60dfae665a44a269c5c451e24ae3`.*

# The return operator of the three-direction coined walk on the plane has three different eigenvalues for almost every coin

## 0. Statement

Setting. On $`\ell^2(ℤ^2)\otimes ℂ^3`$ (channels 0,1,2, steps $`v_1=e_1,\ v_2=e_2,\ v_0=-e_1-e_2`$) let $`U=S(1\otimes C)`$, $`C\in U(3)`$, $`P`$ the projection on site 0, $`Q=1-P`$, $`a_n=PU(QU)^{n-1}P`$ and $`R(C)=\sum_{n\ge1}a_n^*a_n`$, a $`3\times3`$ matrix with $`0\le R\le1`$.

**Theorem 1.** For almost every $`C\in U(3)`$ (Haar measure) $`R(C)`$ has three different eigenvalues. More precisely, there is a closed null set $`𝒩\subset U(3)`$, described explicitly in Section 4, such that $`R`$ is real-analytic on the open set $`\Omega=U(3)\setminus 𝒩`$ and the discriminant of the characteristic polynomial of $`R(C)`$ does not vanish identically on any connected component of $`\Omega`$. Consequently the coins for which $`R(C)`$ does not have three different eigenvalues are contained in a closed null set; the good coins contain an open dense subset of $`U(3)`$ of full measure.

**Theorem 2.** Let
```math
C_*=\tfrac13\begin{pmatrix}-1&-2&-2\\-2&2&-1\\-2&-1&2\end{pmatrix}.
```
Then $`R(C_*)`$ has three different eigenvalues $`\mu_1<\mu_2<\mu_3`$, with $`\mu_1<0.185`$, $`0.197<\mu_2<0.315`$, $`\mu_3>0.362`$.

Plan. Sections 1–5: $`R`$ is real-analytic outside $`𝒩`$. Section 6: from every coin outside $`𝒩`$ one can move, inside its component of $`\Omega`$, to coins arbitrarily near a coin equivalent to $`C_*`$. Section 7: $`R`$ is continuous at $`C_*`$. Section 8: Theorem 2. Section 9: end of the proof.

Only textbook facts are used (among them Stokes, identity theorem, implicit function theorem, existence theorem for ordinary differential equations, Fubini, dominated convergence, Parseval, additivity of Newton polygons, linear algebra, boundary values of bounded holomorphic functions); everything else is proved here. Some letters are used with different meanings in different sections; each meaning is introduced where it is used.

## 1. An integral for R; symmetries

Let $`𝕋=\{D=\mathrm{diag}(d_0,d_1,d_2):|d_j|=1,\ d_0d_1d_2=1\}`$ with normalised Haar measure $`dD`$. In Fourier space ($`\hat\psi(k)=\sum_x\psi(x)e^{ik\cdot x}`$) $`U`$ is multiplication by $`D(k)C`$, $`D(k)=\mathrm{diag}(e^{-i(k_1+k_2)},e^{ik_1},e^{ik_2})`$. So for $`|z|<1`$
```math
M(z)=M_C(z):=\sum_{n\ge0}z^nPU^nP=\int_{𝕋}(1-zDC)^{-1}dD.\qquad(1.1)
```
With $`X=zDC`$, $`X^*X=|z|^2`$, one has $`(1-X)^{-1}+(1-X)^{-1*}-1=(1-|z|^2)(1-X)^{-1*}(1-X)^{-1}\ge0`$. Hence
```math
M(z)+M(z)^*\ge1,\qquad M(z)\text{ is invertible},\qquad \|M(z)^{-1}\|\le2.\qquad(1.2)
```
Splitting at the first return, $`U^nP=\sum_{m=1}^nU^{n-m}\,PU(QU)^{m-1}P+(QU)^nP`$; so $`M=1+MA`$ with $`A(z)=\sum_{n\ge1}a_nz^n`$, i.e. $`A=1-M^{-1}`$. $`A`$ is bounded and holomorphic in the disc and $`M(0)=1`$. By Parseval, with boundary values on $`|z|=1`$ and normalised arc length $`dm`$ (note $`\int M^{-1}dm=M(0)^{-1}=1`$),
```math
R(C)=\int A^*A\,dm=\int (M^{-1})^*M^{-1}\,dm-1.\qquad(1.3)
```
For diagonal unitary $`E,F`$ and a permutation matrix $`\pi`$:
```math
R(ECF)=F^*R(C)F,\qquad R(\pi C\pi^*)=\pi R(C)\pi^*,\qquad R(\bar C)=\overline{R(C)}.\qquad(1.4)
```
Indeed $`1-zDECF=F^*(1-zFDE\,C)F`$, and $`FDE=\zeta D'`$ with a constant $`\zeta`$, $`\zeta^3=\det(EF)`$, and $`D'\in 𝕋`$ a translate of $`D`$; so $`M_{ECF}(z)=F^*M_C(\zeta z)F`$. The maps $`D\mapsto\pi^*D\pi`$ and $`D\mapsto\bar D`$ preserve $`dD`$, so $`M_{\pi C\pi^*}=\pi M_C\pi^*`$, $`M_{\bar C}(z)=\overline{M_C(\bar z)}`$. Insert this in (1.3).

## 2. Invariants of a coin; lifting of paths

For $`C\in U(3)`$ let $`\delta=\det C`$, $`c_j=C_{jj}`$, $`r_j=|c_j|`$, $`e_1=\sum r_j^2`$, $`e_2=r_0^2r_1^2+r_1^2r_2^2+r_2^2r_0^2`$, $`g=r_0r_1r_2`$, and, if $`g>0`$, $`\beta=\arg(\delta\,\overline{c_0c_1c_2})\in ℝ/2\pi ℤ`$. As rows and columns have norm 1,
```math
|C_{01}|^2-|C_{10}|^2=|C_{12}|^2-|C_{21}|^2=|C_{20}|^2-|C_{02}|^2=:2s(C),
```
and with $`q_j=\frac12(1+r_j^2-r_k^2-r_l^2)`$, $`\{j,k,l\}=\{0,1,2\}`$,
```math
|C_{01}|^2,|C_{12}|^2,|C_{20}|^2=q_2+s,\ q_0+s,\ q_1+s;\qquad |C_{10}|^2,|C_{21}|^2,|C_{02}|^2=q_2-s,\ q_0-s,\ q_1-s.\qquad(2.1)
```
By Cramer's rule $`C_{01}C_{10}=c_0c_1-\delta\bar c_2`$, so $`q_2^2-s^2=r_0^2r_1^2+r_2^2-2g\cos\beta`$, that is
```math
4s^2=S(r,\beta):=(1-e_1)^2-4e_2+8g\cos\beta .\qquad(2.2)
```
Moreover
```math
\begin{aligned}S(r,0)&=(1+r_0+r_1+r_2)(1+r_0-r_1-r_2)(1-r_0+r_1-r_2)(1-r_0-r_1+r_2),\\ S(r,\pi)&=(1-r_0-r_1-r_2)(1-r_0+r_1+r_2)(1+r_0-r_1+r_2)(1+r_0+r_1-r_2).\end{aligned}\qquad(2.3)
```
$`S=(1-e_1)^2-4e_2+8\,\mathrm{Re}(\bar\delta c_0c_1c_2)`$ is also a function of $`(c,\delta)\in ℂ^3\times S^1`$.

**Lemma 1.** Let $`\Pi:U(3)\to ℂ^3\times S^1`$, $`\Pi(C)=(c_0,c_1,c_2,\delta)`$.
(a) $`\Pi`$ is a submersion at every $`C`$ with $`s(C)\ne0`$.
(b) Let $`s(C)\neq0`$ and let $`\gamma:[0,1]\to ℂ^3\times S^1`$ be a piecewise $`C^1`$ path with $`\gamma(0)=\Pi(C)`$ and $`S>0`$ along $`\gamma`$. Then there is a continuous path $`C(t)`$ in $`U(3)`$ with $`C(0)=C`$, $`\Pi(C(t))=\gamma(t)`$; in particular $`s(C(t))\ne0`$.

*Proof.* (a) Tangent vectors at $`C`$ are $`iHC`$, $`H=H^*`$. If $`d\Pi`$ is not onto, there are $`w\in ℂ^3`$, $`\mu\in ℝ`$, not all zero, with $`\mathrm{Re}\sum_jw_j(iHC)_{jj}+\mu\,\mathrm{tr}H=0`$ for all $`H`$. With $`W=\mathrm{diag}(w)`$ this says $`i(CW-(CW)^*)+2\mu=0`$, so $`C_{ij}w_j=\overline{C_{ji}w_i}`$ for $`i\ne j`$. If $`w=0`$ then $`\mu=0`$, excluded. If all $`w_j\ne0`$, multiplying three of these equations gives $`|C_{01}C_{12}C_{20}|=|C_{10}C_{21}C_{02}|`$, i.e. $`\prod(q_j+s)=\prod(q_j-s)`$ by (2.1); all factors are $`\ge0`$, so this is impossible for $`s\ne0`$. If $`w_i=0\neq w_j`$ then $`C_{ij}=0`$. So if exactly one $`w_i`$ vanishes, row $`i`$ has only its diagonal entry; if exactly two vanish, the column $`j`$ with $`w_j\neq0`$ has only its diagonal entry. In both cases that entry has modulus 1, the corresponding column and row are both trivial, and $`s=0`$ by the definition of $`s`$.

(b) $`𝒪=\{s\ne0\}`$ is open. Identify the tangent spaces of $`ℂ^3\times S^1`$ with $`ℂ^3\times ℝ`$ ($`i\delta t\leftrightarrow t`$). Fix a Riemannian metric on $`U(3)`$; for $`C\in 𝒪`$ let $`h_C(\xi)`$ be the vector orthogonal to $`\ker d\Pi_C`$ with $`d\Pi_C h_C(\xi)=\xi`$; it is smooth in $`C`$. Solve $`C'(t)=h_{C(t)}(\gamma'(t))`$ in $`𝒪`$. The solution satisfies $`\Pi(C(t))=\gamma(t)`$ and stays in $`\Pi^{-1}(\gamma([0,1]))`$, which is a compact subset of $`𝒪`$ because $`4s^2=S>0`$ there. So it exists on $`[0,1]`$. ∎

## 3. Critical zeros

Let $`\Delta(z,D)=\det(1-zDC)`$. For $`|z|=1`$ a *zero for* $`z`$ is a $`D\in 𝕋`$ with $`\Delta(z,D)=0`$, i.e. $`z^{-1}`$ is an eigenvalue of the unitary matrix $`DC`$. It is a *critical zero for* $`z`$ if the differential of $`D\mapsto\Delta(z,D)`$ on $`𝕋`$ vanishes there, and *nondegenerate* if the Hessian there is nondegenerate. If $`z^{-1}`$ is a multiple eigenvalue of $`DC`$, then $`1-zDC`$ has corank $`\ge2`$, and a determinant vanishes to second order at such a matrix:
```math
\text{a multiple eigenvalue } z^{-1}\text{ of }DC\ \Rightarrow\ D\text{ is a critical zero for }z.\qquad(3.1)
```
Let $`g>0`$, $`c_j=r_je^{i\alpha_j}`$, $`z=e^{i\theta}`$, and choose $`\Theta`$ with $`2\Theta\equiv3\theta+\arg\delta`$ (mod $`2\pi`$). For $`D=\mathrm{diag}(e^{ik_j})\in 𝕋`$ put $`\varphi_j=\Theta-\theta-\alpha_j-k_j`$. This is a bijection of $`𝕋`$ onto $`\{\varphi\in(ℝ/2\pi ℤ)^3:\varphi_0+\varphi_1+\varphi_2\equiv\Theta+\beta\}`$, and
```math
\Delta(z,D)=-2ie^{i\Theta}\Bigl(\sin\Theta-\sum_jr_j\sin\varphi_j\Bigr).\qquad(3.2)
```
Indeed the principal $`2\times2`$ minors of $`DC`$ are $`\delta\bar d_j\bar c_j`$, so $`\Delta=1-z\sum d_jc_j+z^2\delta\sum\bar d_j\bar c_j-z^3\delta`$; now $`z^3\delta=e^{2i\Theta}`$, $`z^2\delta=\bar ze^{2i\Theta}`$ and $`e^{-i\Theta}zd_jc_j=r_je^{-i\varphi_j}`$.

Hence the critical zeros for $`z`$ are the solutions of
```math
r_0\cos\varphi_0=r_1\cos\varphi_1=r_2\cos\varphi_2=:\lambda,\qquad \sigma_0+\sigma_1+\sigma_2=\sin\Theta,\quad\sigma_j:=r_j\sin\varphi_j .\qquad(3.3)
```
The Hessian of $`\sum r_j\sin\varphi_j`$ is $`-\sum\sigma_j\xi_j^2`$ on $`\xi_0+\xi_1+\xi_2=0`$, so a critical zero is nondegenerate iff $`\varepsilon_2(\sigma):=\sigma_0\sigma_1+\sigma_1\sigma_2+\sigma_2\sigma_0\ne0`$. The other choice $`\Theta+\pi`$ changes $`(\varphi_j,\lambda,\sigma_j)`$ into $`(\varphi_j+\pi,-\lambda,-\sigma_j)`$.

At every critical zero, with $`K=\cos\Theta`$,
```math
S(r,\beta)=(K-\lambda)^2\bigl[(K-\lambda)(K+3\lambda)+4\varepsilon_2(\sigma)\bigr].\qquad(3.4)
```
[Added: This is an identity for real numbers $`\varphi_j,\Theta`$ that satisfy (3.3), with $`\beta:=\sum\varphi_j-\Theta`$; no coin is needed.]
Proof: put $`V=\sin\Theta=\sum\sigma_j`$, $`\varepsilon_3=\sigma_0\sigma_1\sigma_2`$. As $`r_je^{i\varphi_j}=\lambda+i\sigma_j`$ and $`\beta\equiv\sum\varphi_j-\Theta`$, $`g\cos\beta=\mathrm{Re}[(K-iV)\prod(\lambda+i\sigma_j)]=K(\lambda^3-\lambda\varepsilon_2)+V(\lambda^2V-\varepsilon_3)`$. Also $`e_1=3\lambda^2+V^2-2\varepsilon_2`$, $`e_2=3\lambda^4+2\lambda^2(V^2-2\varepsilon_2)+\varepsilon_2^2-2V\varepsilon_3`$. Insert this in (2.2) and use $`1-V^2=K^2`$: $`S=K^4-6K^2\lambda^2+8K\lambda^3-3\lambda^4+4\varepsilon_2(K-\lambda)^2`$, which is (3.4).

```math
\text{If }s(C)\ne0,\ g>0,\text{ then at every zero }D\text{ for }z\text{ the eigenvalue }z^{-1}\text{ of }DC\text{ is simple.}\qquad(3.5)
```
Otherwise $`D`$ is a critical zero by (3.1) and $`\Delta(\cdot,D)`$ has a multiple zero at $`z`$. Differentiating (3.2) in $`\theta`$ with $`D`$ fixed ($`\Theta'=\frac32,\varphi_j'=\frac12`$) gives $`\frac32K-\frac12\cdot3\lambda=0`$, so $`S=0`$ by (3.4), against (2.2).

**Lemma 2.** Let $`0<r_0<r_1<r_2`$ and suppose that for some $`|z|=1`$ there are two different critical zeros. Then
```math
\frac1{r_0}\le\frac1{r_1}+\frac1{r_2}\quad\text{and}\quad\cos\beta=v_M(r):=\frac{e_2}{2g}.
```

*Proof.* Put $`x_j=e^{i\varphi_j}`$, $`\omega=e^{i(\Theta+\beta)}=x_0x_1x_2`$, $`v=\sin\Theta`$. By (3.2) the critical zeros for $`z`$ are the points with $`|x_1|=|x_2|=1`$ at which
```math
\mathsf F(x_1,x_2)=r_0\Bigl(\frac{\omega}{x_1x_2}-\frac{x_1x_2}\omega\Bigr)+r_1\Bigl(x_1-\frac1{x_1}\Bigr)+r_2\Bigl(x_2-\frac1{x_2}\Bigr)-2iv
```
and both its partial derivatives vanish; they are singular points of the curve $`\mathsf G=0`$, $`\mathsf G:=x_1x_2\mathsf F`$. $`\mathsf G`$ is a polynomial of degree 2 in each variable, $`\mathsf G(0,0)=r_0\omega\ne0`$.

*(i) $`\mathsf G`$ is reducible.* Let $`\mathsf G`$ be irreducible with singular points $`p_1\ne p_2`$ in $`(ℂ\setminus0)^2`$. Take a third zero $`p_3\ne p_1,p_2`$ of $`\mathsf G`$ and $`L=a+bx_1+cx_2+dx_1x_2\neq0`$ vanishing at $`p_1,p_2,p_3`$. $`\mathsf G`$ does not divide $`L`$. If $`L`$ is irreducible and contains $`x_2`$, then $`L=0`$ is the graph $`x_2=-(a+bx_1)/(c+dx_1)`$ (with $`c+dx_1\ne0`$ on it), and $`(c+dx_1)^2\mathsf G(x_1,-\frac{a+bx_1}{c+dx_1})`$ is a polynomial in $`x_1`$ of degree $`\le4`$, not identically 0, with zeros of order $`\ge2,\ge2,\ge1`$ at the three different abscissas: a contradiction. Otherwise $`\{L=0\}`$ is contained in the union of a line $`x_1=\text{const}`$ and a line $`x_2=\text{const}`$; one of them contains two of the $`p_i`$, at least one of them singular; but $`\mathsf G`$ restricted to this line is a polynomial of degree $`\le2`$, not identically 0, and would have zeros of total order $`\ge3`$.

*(ii) The factorisations.* The Newton polygon of $`\mathsf G`$ is the hexagon with vertices $`(0,0),(1,0),(2,1),(2,2),(1,2),(0,1)`$; its edge vectors are $`\pm(1,0),\pm(0,1),\pm(1,1)`$, each without interior lattice points. Let $`\mathsf G=\mathsf G_1\mathsf G_2`$ with non-constant factors; no factor is a monomial since $`\mathsf G(0,0)\neq0`$. For each direction the extreme part of $`\mathsf G`$ is the product of the extreme parts of $`\mathsf G_1,\mathsf G_2`$, so the polygon of $`\mathsf G`$ is the sum of those of $`\mathsf G_1,\mathsf G_2`$ and each of the six edges comes from exactly one factor. The edge vectors belonging to one factor have sum zero. The only possibilities are: one factor has just a pair $`\pm\epsilon`$, or the two factors have the triples $`(1,0),(0,1),(-1,-1)`$ and $`(-1,0),(0,-1),(1,1)`$. The polygon of a factor with a pair is a segment, that of a factor with a triple is a triangle; both contain no lattice points except their vertices.

Pair: that factor is a monomial times $`x^\epsilon-\xi`$, $`\xi\ne0`$, and $`\mathsf F`$ vanishes on $`x^\epsilon=\xi`$. For $`\epsilon=(1,0)`$: $`\mathsf F(\xi,x_2)=(r_2-r_0\xi/\omega)x_2+(r_0\omega/\xi-r_2)/x_2+\text{const}`$, so $`\xi=\omega r_2/r_0=\omega r_0/r_2`$ and $`r_0=r_2`$. In the same way $`\epsilon=(0,1)`$ gives $`r_0=r_1`$, and $`\epsilon=(1,1)`$ gives $`r_1=r_2`$. All this is excluded.

Triples: up to monomials $`\mathsf F=(a+bx_1+cx_1x_2)\bigl(a'+\frac{b'}{x_1}+\frac{c'}{x_1x_2}\bigr)`$. Comparing coefficients: $`ba'=r_1,\ ab'=-r_1,\ cb'=r_2,\ bc'=-r_2,\ ca'=-r_0/\omega,\ ac'=r_0\omega`$, $`aa'+bb'+cc'=-2iv`$. So $`A=aa',B=bb',\Gamma=cc'`$ satisfy $`AB=-r_1^2`$, $`B\Gamma=-r_2^2`$, $`A\Gamma=-r_0^2`$, whence $`AB\Gamma=i\kappa g`$, $`\kappa=\pm1`$, and $`A=-i\kappa r_0r_1/r_2`$, $`B=-i\kappa r_1r_2/r_0`$, $`\Gamma=-i\kappa r_0r_2/r_1`$. The sum is $`-2i\kappa v_M`$, so $`v=\kappa v_M`$; and $`ba'\cdot cb'\cdot ac'=AB\Gamma`$ gives $`\omega=i\kappa`$. Hence $`\Theta\equiv\kappa\frac\pi2-\beta`$ and $`\kappa v_M=\sin\Theta=\kappa\cos\beta`$. Finally, a critical zero satisfies $`|x_1|=|x_2|=1`$ and makes one factor vanish, that is, three complex numbers with the moduli $`|a|,|b|,|c|`$ (or $`|a'|,|b'|,|c'|`$) have sum 0; since $`|a|:|b|:|c|=|a'|:|b'|:|c'|=\frac1{r_2}:\frac1{r_0}:\frac1{r_1}`$, this needs $`\frac1{r_0}\le\frac1{r_1}+\frac1{r_2}`$. ∎

**Lemma 3.** Let $`0<r_0<r_1<r_2`$.
(a) If $`\frac1{r_0}>\frac1{r_1}+\frac1{r_2}`$, no critical zero (for any $`z`$) is degenerate.
(b) If $`\frac1{r_0}<\frac1{r_1}+\frac1{r_2}`$, there is exactly one $`\ell=\ell(r)\in(0,r_0)`$ such that $`\tau_0=-\sqrt{r_0^2-\ell^2}`$, $`\tau_1=\sqrt{r_1^2-\ell^2}`$, $`\tau_2=\sqrt{r_2^2-\ell^2}`$ satisfy $`\frac1{\tau_0}+\frac1{\tau_1}+\frac1{\tau_2}=0`$; $`\ell`$ is a real-analytic function of $`r`$. Put
```math
V=\tau_0+\tau_1+\tau_2>0,\quad q=-\tau_0\tau_1\tau_2>0,\quad \gamma=\arctan\frac{\ell^2V+q}{\ell^3}\in(0,\tfrac\pi2).
```
If a degenerate critical zero exists for some $`z`$, then $`V\le1`$ and $`\beta\equiv\pm\beta_1`$ or $`\beta\equiv\pm\beta_3`$ (mod $`2\pi`$), where
```math
\beta_1=\gamma-\arcsin V,\qquad\beta_3=\pi-\gamma-\arcsin V .
```

*Proof.* Let $`\varepsilon_2(\sigma)=0`$ at a critical zero; $`r_j^2=\lambda^2+\sigma_j^2`$, so $`|\sigma_0|<|\sigma_1|<|\sigma_2|`$. If some $`\sigma_i=0`$, another one vanishes too and two $`r`$'s are equal: excluded. So $`\sum1/\sigma_j=0`$; as $`1/|\sigma_0|`$ is the largest term, $`\sigma_1,\sigma_2`$ have the same sign and $`\sigma_0`$ the opposite one, and $`u=\lambda^2`$ is a zero in $`[0,r_0^2)`$ of $`h(u)=(r_0^2-u)^{-1/2}-(r_1^2-u)^{-1/2}-(r_2^2-u)^{-1/2}`$. At a zero of $`h`$, $`2h'=(b+c)^3-b^3-c^3>0`$ with $`b,c>0`$ the last two terms. So $`h`$ crosses zero only upwards, and $`h\to+\infty`$ at $`r_0^2`$: there is no zero if $`h(0)>0`$ and exactly one, $`\ell^2\in(0,r_0^2)`$, if $`h(0)<0`$; it is analytic in $`r`$ as $`h'>0`$. This gives (a) and the first part of (b); $`V=\tau_2+\tau_1^2/(\tau_1+\tau_2)>0`$. Replacing $`\Theta`$ by $`\Theta+\pi`$ if necessary we may assume $`\sigma_0<0<\sigma_1,\sigma_2`$, so $`\sigma=\tau`$, $`\lambda=\pm\ell`$, $`\sin\Theta=V`$. As $`\varepsilon_2(\tau)=0`$, $`\prod(\pm\ell+i\tau_j)=\pm\ell^3+i(\ell^2V+q)`$, so $`\sum\varphi_j\equiv\gamma`$ or $`\pi-\gamma`$; $`\Theta\equiv\arcsin V`$ or $`\pi-\arcsin V`$. The four values of $`\sum\varphi_j-\Theta`$ are $`\beta_1,\beta_3,-\beta_3,-\beta_1`$. ∎

## 4. The exceptional set

For a coin with $`g>0`$ and different $`r_j`$, number the channels so that $`r_0<r_1<r_2`$ and use the functions of Lemmas 2 and 3. Let $`𝒩`$ be the set of $`C\in U(3)`$ with at least one of the properties

- (N1) $`s(C)=0`$;
- (N2) $`r_0r_1r_2(r_0-r_1)(r_1-r_2)(r_2-r_0)=0`$;
- (N3) $`1/r_i=1/r_j+1/r_k`$ for some numbering of the channels;
- (N4) $`1/r_0<1/r_1+1/r_2`$ and $`\cos\beta=v_M(r)`$ (ordered $`r`$);
- (N5) $`1/r_0<1/r_1+1/r_2`$, $`V\le1`$ and $`\beta\equiv\pm\beta_1`$ or $`\pm\beta_3`$ (ordered $`r`$).

**Lemma 4.** $`𝒩`$ is closed and has measure zero. If $`C\notin 𝒩`$, then $`s(C)\ne0`$, $`g>0`$, and for each $`|z|=1`$ there is at most one critical zero, and it is nondegenerate.

*Proof.* Closed: (N1), (N2) are closed conditions. If $`C_n\in 𝒩`$ tends to a $`C`$ without (N1)–(N3), then for large $`n`$ the $`C_n`$ do not have (N1)–(N3) either, their $`r_j`$ are ordered like those of $`C`$, and the sign of $`1/r_0-1/r_1-1/r_2`$ is the same; so they have (N4) or (N5), which pass to the limit by continuity of $`v_M,V,\gamma`$. Null: $`s`$ is a real-analytic function on the connected manifold $`U(3)`$, not identically zero ($`s=\frac12`$ for a cyclic permutation matrix), so (N1) is null (see Section 9 for this standard fact). On $`\{s\neq0\}`$ $`\Pi`$ is a submersion, so preimages of null sets are null; (N2), (N3) are null in $`ℂ^3\times S^1`$, and for fixed $`(c_0,c_1,c_2)`$ (N4) and (N5) allow at most six values of $`\delta`$. The last statement is Lemmas 2 and 3. ∎

Call a coin with the properties in the last sentence of Lemma 4 *regular*.

## 5. R is real-analytic near every regular coin

Fix a coin $`C_0`$, a basis $`H_1,\dots,H_9`$ of the Hermitian matrices, and $`C(p)=C_0\exp(i\sum p_jH_j)`$, $`p\in ℂ^9`$; real $`p`$ near 0 are real-analytic coordinates of $`U(3)`$ near $`C_0`$. Write $`T^2=(ℝ/2\pi ℤ)^2`$, identify $`k\in T^2`$ with $`D(k)\in 𝕋`$, let $`D(k)`$ be defined also for complex $`k`$, and
```math
M(z,p)=\int_{T^2}(1-zD(k)C(p))^{-1}\frac{dk_1\wedge dk_2}{(2\pi)^2},
```
which is holomorphic on $`\{|z|\,\|C(p)\|<1\}`$.

**5.1 Deformation of the torus.** Fix $`z_0=e^{i\theta_0}`$; let $`Z_0\subset T^2`$ be the set of zeros for $`z_0`$ (coin $`C_0`$), and assume
```math
z_0^{-1}\text{ is a simple eigenvalue of }D(k)C_0\text{ for every }k\in Z_0.\qquad(5.1)
```
By the implicit function theorem and compactness there are a neighbourhood $`𝒲`$ of $`Z_0`$ in $`(ℂ/2\pi ℤ)^2`$, a disc $`B_0\ni z_0`$ and a holomorphic $`\vartheta`$ on $`𝒲`$, real on $`𝒲\cap T^2`$, such that for $`z\in B_0,k\in 𝒲`$: $`\det(1-zD(k)C_0)=0`$ iff $`z=e^{i\vartheta(k)}`$. [Added: Take $`𝒲`$ so small that $`e^{i\vartheta(k)}\in B_0`$ for $`k\in 𝒲`$. Then each local function given by the implicit function theorem is the only zero in $`B_0`$, so these functions agree on overlaps.] Differentiating $`\det(1-e^{i\vartheta(k)}D(k)C_0)=0`$ one sees that $`k\in Z_0`$ is a critical zero for $`z_0`$ iff $`\nabla\vartheta(k)=0`$, and a nondegenerate one iff moreover the Hessian of $`\vartheta`$ is nondegenerate.

Let $`\psi:T^2\to[0,1]`$ be smooth with support in $`𝒲`$, $`\psi=1`$ near $`Z_0`$, and for small $`\eta>0`$ let $`\Phi_u(k)=k-i\eta u\,\psi(k)\nabla\vartheta(k)`$, $`0\le u\le1`$. As $`\vartheta`$ is real on $`T^2`$, $`\mathrm{Im}\,\vartheta(k+iy)=\nabla\vartheta(k)\cdot y+O(|y|^3)`$ for real $`y`$; so for small $`\eta`$
```math
\mathrm{Im}\,\vartheta(\Phi_u(k))\le-\tfrac12\eta u\,\psi(k)|\nabla\vartheta(k)|^2\qquad(k\in\mathrm{supp}\,\psi).\qquad(5.2)
```
Consequently
```math
\det(1-zD(\Phi_u(k))C_0)\neq0\quad\text{for }k\in T^2,\ 0\le u\le1,\ z\in B_0,\ |z|<1,\qquad(5.3)
```
```math
\det(1-z_0D(\Phi_1(k))C_0)=0\ \Rightarrow\ k\text{ is a critical zero for }z_0\text{ and }\Phi_1(k)=k.\qquad(5.4)
```
Indeed, if $`\psi(k)=0`$, then $`\Phi_u(k)=k`$ is real, the determinant is $`\ne0`$ for $`|z|<1`$, and also for $`z=z_0`$ as $`k\notin Z_0`$. If $`\psi(k)>0`$, the only possible zero $`z\in B_0`$ is $`e^{i\vartheta(\Phi_u(k))}`$, of modulus $`\ge1`$ by (5.2); it equals $`z_0`$ for $`u=1`$ only if $`\nabla\vartheta(k)=0`$, and then $`\Phi_1(k)=k\in Z_0`$.

By (5.3) and Stokes (the integrand is a holomorphic 2-form in two complex variables, hence closed) $`T^2`$ may be replaced by the cycle $`\Phi_1(T^2)`$ in $`M(z,0)`$, $`z\in B_0,|z|<1`$; by compactness the same holds for $`p`$ near 0, depending on $`z`$:
```math
M(z,p)=\int_{\Phi_1(T^2)}(1-zD(k)C(p))^{-1}\frac{dk_1\wedge dk_2}{(2\pi)^2}\quad\text{in a neighbourhood of }\{(z,0):z\in B_0,|z|<1\}.\qquad(5.5)
```

**Lemma 5.** If there is no critical zero for $`z_0`$ (coin $`C_0`$), there are balls $`B\ni z_0`$, $`B'\ni0`$ and a holomorphic $`\widetilde M`$ on $`B\times B'`$ with $`\widetilde M=M`$ for $`|z|<1`$, $`p`$ real; $`\widetilde M`$ is invertible if $`B,B'`$ are small.

*Proof.* (5.1) holds by (3.1). By (5.4) and compactness the right side of (5.5) is holomorphic on some $`B\times B'`$; call it $`\widetilde M`$. For small $`B'`$ the set $`\{(z,p)\in B\times B':|z|\|C(p)\|<1\}`$ is connected (its slices $`p=\mathrm{const}`$ are intersections of two discs and contain a common point), and it contains all $`(z,p)`$ with $`|z|<1`$, $`p`$ real. So $`\widetilde M=M`$ there by the identity theorem. $`\widetilde M(z_0,0)`$ is invertible by (1.2). ∎

**Lemma 6.** Let $`s(C_0)\ne0`$, $`g(C_0)>0`$, and let $`k_c`$ be the only critical zero for $`z_0=e^{i\theta_0}`$, and nondegenerate. Then there are $`\rho,\rho'>0`$, a holomorphic function $`\theta_c(p)`$ on $`|p|<\rho'`$, real for real $`p`$, $`\theta_c(0)=\theta_0`$, and holomorphic matrix functions $`a,b`$ on $`\{|w|<\rho,|p|<\rho'\}`$ with
```math
M(e^{i(\theta_c(p)+w)},p)=a(w,p)+b(w,p)\,\mathrm{Log}(-iw)\qquad(p\text{ real},\ |p|<\rho',\ |w|<\rho,\ \mathrm{Im}\,w>0),\qquad(5.6)
```
$`b(0,p)=\varpi(p)\mathsf P(p)`$, $`\varpi`$ holomorphic without zeros, $`\mathsf P(p)`$ holomorphic, idempotent, of rank one, $`\mathsf P(0)`$ an orthogonal projection.

*Proof.* (5.1) holds by (3.5).

*Local form.* Near $`(k_c,0)`$ $`D(k)C(p)`$ has a simple eigenvalue $`e^{-i\vartheta(k,p)}`$ near $`z_0^{-1}`$ with spectral projection $`\mathsf P(k,p)`$, both holomorphic, $`\vartheta(k,0)=\vartheta(k)`$, $`\vartheta`$ real for real arguments, and
```math
(1-zD(k)C(p))^{-1}=\frac{\mathsf P(k,p)}{1-ze^{-i\vartheta(k,p)}}+\text{(holomorphic near }(z_0,k_c,0)).\qquad(5.7)
```
By the implicit function theorem $`\vartheta(\cdot,p)`$ has near $`k_c`$ one critical point $`k_c(p)`$, holomorphic in $`p`$, real for real $`p`$. Put $`\theta_c(p)=\vartheta(k_c(p),p)`$, $`\mathsf P(p)=\mathsf P(k_c(p),p)`$.

*Morse coordinates.* There are signs $`\epsilon_1,\epsilon_2`$ and a holomorphic $`Y(k,p)\in ℂ^2`$, real for real arguments, $`Y(k_c(p),p)=0`$, $`\det\partial_kY>0`$ for real arguments, with $`\vartheta(k,p)=\theta_c(p)+\mathsf Q(Y(k,p))`$, $`\mathsf Q(y)=\epsilon_1y_1^2+\epsilon_2y_2^2`$. Namely $`\vartheta(k_c(p)+\xi,p)-\theta_c(p)=\xi^TH(\xi,p)\xi`$ with $`H=\int_0^1(1-u)\partial_k^2\vartheta(k_c(p)+u\xi,p)du`$; $`H_0=H(0,0)`$ is real, symmetric, invertible. $`\mathsf B=(H_0^{-1}H)^{1/2}`$ (binomial series near the identity) satisfies $`H_0\mathsf B=\mathsf B^TH_0`$, so $`\mathsf B^TH_0\mathsf B=H_0\mathsf B^2=H`$. With a real $`\mathsf N`$, $`\det\mathsf N>0`$, such that $`\mathsf N^TH_0\mathsf N=\epsilon:=\mathrm{diag}(\epsilon_1,\epsilon_2)`$ put $`Y=\mathsf N^{-1}\mathsf B\xi`$. Let $`y\mapsto\mathsf k(y,p)`$ be the inverse of $`k\mapsto Y(k,p)`$. For some small $`\rho_0<1`$ it is holomorphic for $`|y|<2\rho_0`$, $`|p|<\rho_0`$, (5.7) holds for $`k=\mathsf k(y,p)`$, and $`\psi=1`$ on $`\mathsf D=\{\mathsf k(\mathsf s,0):\mathsf s\in ℝ^2,|\mathsf s|\le\rho_0\}`$. ($`\rho_0`$ is chosen before $`\eta`$.)

*Splitting.* By (5.4) the part of (5.5) over $`\Phi_1(T^2\setminus\mathsf D)`$ is holomorphic near $`(z_0,0)`$. In the part over $`\Phi_1(\mathsf D)`$ use (5.7) and $`k=\mathsf k(y,p)`$. With $`z=e^{i(\theta_c(p)+w)}`$ and $`J(y,p)=(2\pi)^{-2}\mathsf P(\mathsf k(y,p),p)\det\partial_y\mathsf k(y,p)`$ it is, up to a function holomorphic near $`(w,p)=(0,0)`$,
```math
\int_{\chi_0}\frac{J(y,p)}{1-e^{i(w-\mathsf Q(y))}}\,dy_1\wedge dy_2,\qquad\chi_0(\mathsf s;p)=Y(\Phi_1(\mathsf k(\mathsf s,0)),p),\ |\mathsf s|\le\rho_0.\qquad(5.8)
```

*Rotation.* Let $`\iota=\mathrm{diag}(e^{-i\pi\epsilon_1/4},e^{-i\pi\epsilon_2/4})`$, so $`\mathsf Q(\iota\mathsf s)=-i|\mathsf s|^2`$, and $`\chi_u=(1-u)\chi_0+u\,\iota\mathsf s`$. For small fixed $`\eta`$ there is $`c>0`$ with
```math
\mathrm{Im}\,\mathsf Q(\chi_u(\mathsf s;p))\le-c|\mathsf s|^2+c^{-1}|p|^2\qquad(|\mathsf s|\le\rho_0,\ 0\le u\le1,\ |p|\text{ small}).\qquad(5.9)
```
For $`p=0`$: $`\nabla\vartheta(\mathsf k(\mathsf s,0))=2(\partial_kY)^T\epsilon\mathsf s`$, so $`\chi_0=\mathsf s-2i\eta\mathsf G\epsilon\mathsf s+O(\eta^2|\mathsf s|^2)`$ with $`\mathsf G=\partial_kY(\partial_kY)^T\ge g_0>0`$. With $`\mathsf Q(a,b)=\sum\epsilon_ja_jb_j`$ this gives $`\mathrm{Im}\,\mathsf Q(\chi_0)\le-4\eta g_0|\mathsf s|^2+O(\eta^2|\mathsf s|^2)`$, $`\mathrm{Im}\,\mathsf Q(\chi_0,\iota\mathsf s)=-|\mathsf s|^2/\sqrt2+O(\eta|\mathsf s|^2)`$, $`\mathrm{Im}\,\mathsf Q(\iota\mathsf s)=-|\mathsf s|^2`$, and $`\mathsf Q(\chi_u)=(1-u)^2\mathsf Q(\chi_0)+2u(1-u)\mathsf Q(\chi_0,\iota\mathsf s)+u^2\mathsf Q(\iota\mathsf s)`$. For $`p\ne0`$ $`\chi_u`$ changes by $`O(|p|)`$ and $`\mathsf Q(\chi_u)`$ by $`O(|p||\mathsf s|+|p|^2)`$. This proves (5.9).

So if $`\mathrm{Im}\,w>c^{-1}|p|^2`$, then $`\mathrm{Im}(w-\mathsf Q)>0`$ on all $`\chi_u`$, the integrand in (5.8) is holomorphic near $`\bigcup_u\chi_u`$, and by Stokes (5.8) equals the integral over $`\mathsf s\mapsto\iota\mathsf s`$ plus an integral over the lateral surface $`\{\chi_u(\mathsf s):|\mathsf s|=\rho_0\}`$. There $`\mathrm{Im}\,\mathsf Q\le-\frac12c\rho_0^2`$ for small $`p`$, so the lateral integral is holomorphic near $`(w,p)=(0,0)`$.

*Polar coordinates.* The integral over $`\mathsf s\mapsto\iota\mathsf s`$ is $`\int_{|\mathsf s|\le\rho_0}J_1(\mathsf s,p)(1-e^{i(w+i|\mathsf s|^2)})^{-1}d\mathsf s`$, $`J_1(\mathsf s,p)=J(\iota\mathsf s,p)\det\iota`$. The function $`\bar J(t,p)=\int_0^{2\pi}J_1(\sqrt t\cos\varphi,\sqrt t\sin\varphi,p)d\varphi`$ is holomorphic in $`t`$ for $`|t|<4\rho_0^2`$: in the expansion of $`J_1(\cdot,p)`$ into homogeneous polynomials those of odd degree have mean 0 over circles, those of degree $`2m`$ have mean const·$`t^m`$. As $`(1-e^{i\zeta})^{-1}=i/\zeta+`$ holomorphic for $`|\zeta|<2\pi`$, the integral is, up to holomorphic functions,
```math
\frac12\int_0^{\rho_0^2}\frac{i\bar J(t,p)}{w+it}dt=\frac12\int_0^{\rho_0^2}\frac{\bar J(t,p)-\bar J(iw,p)}{t-iw}dt+\frac12\bar J(iw,p)\bigl[\mathrm{Log}(\rho_0^2-iw)-\mathrm{Log}(-iw)\bigr],
```
and the first term on the right is holomorphic near $`(0,0)`$. So (5.6) holds near the points $`(w,p)=(i\varepsilon,0)`$ with small $`\varepsilon>0`$, with $`b(w,p)=-\frac12\bar J(iw,p)`$, $`b(0,p)=-\pi J(0,p)\det\iota=\varpi(p)\mathsf P(p)`$.

*End.* Both sides of (5.6) are holomorphic on $`\{|w|<\rho,|p|<\rho',\mathrm{Im}\,w>0,|e^{i(\theta_c(p)+w)}|\|C(p)\|<1\}`$. For small $`\rho'`$ this set is connected (its slices $`p=\mathrm{const}`$ are convex and contain $`i\rho/2`$), and it contains all $`(w,p)`$ with $`p`$ real, $`\mathrm{Im}\,w>0`$. The identity theorem gives (5.6). ∎

**Lemma 7.** In Lemma 6, after decreasing $`\rho,\rho'`$, the matrix $`a(w,p)+b(w,p)\mathrm{Log}(-iw)`$ is invertible for all real $`w`$, $`0<|w|<\rho`$, and all complex $`p`$, $`|p|<\rho'`$, and its inverse $`ℳ(w,p)`$ is uniformly bounded.

*Proof.* Let $`\Lambda=\mathrm{Log}(-iw)`$; $`|\Lambda|\to\infty`$ and $`w\Lambda\to0`$ as $`w\to0`$. $`\Upsilon(p)=\mathsf P(p)\mathsf P(0)+(1-\mathsf P(p))(1-\mathsf P(0))`$ satisfies $`\Upsilon(0)=1`$, $`\mathsf P(p)\Upsilon(p)=\Upsilon(p)\mathsf P(0)`$. In an orthonormal basis whose first vector spans the range of $`\mathsf P(0)`$, the matrix $`\Upsilon(p)^{-1}(a+b\Lambda)\Upsilon(p)=\varpi(p)\Lambda\mathsf P(0)+O(1)`$ has the blocks $`m_{11}=\varpi(p)\Lambda+O(1)`$, $`m_{12},m_{21}=O(1)`$, and $`m_{22}\to a(0,0)_{22}`$ as $`(w,p)\to0`$. For $`p=0`$, (1.2) holds for the boundary values, hence $`m_{22}+m_{22}^*\ge1`$ and in the limit $`a(0,0)_{22}+a(0,0)_{22}^*\ge1`$; so $`a(0,0)_{22}`$ is invertible, $`m_{22}^{-1}`$ is bounded near $`(0,0)`$, and the Schur complement $`m_{11}-m_{12}m_{22}^{-1}m_{21}=\varpi(p)\Lambda+O(1)`$ tends to $`\infty`$. So the inverse is bounded. ∎

**Proposition 8.** $`R`$ is real-analytic in a neighbourhood of every regular coin. In particular $`R`$ is real-analytic on $`\Omega`$.

*Proof.* Let $`C_0`$ be regular. The set of pairs $`(z,k)`$, $`|z|=1`$, $`k`$ a critical zero for $`z`$, is compact, and its points are isolated: near such a pair the zeros are given by $`z=e^{i\vartheta(k)}`$ (by (3.5)) and nondegenerate critical points of $`\vartheta`$ are isolated. So there are finitely many $`z_j=e^{i\theta_j}`$ with a critical zero. (If there were none, Lemma 5 alone would give the result.) Apply Lemmas 6 and 7 to each of them; this gives $`\theta_{c,j}(p)`$, $`ℳ_j(w,p)`$, with common $`\rho,\rho'`$, the arcs $`|\theta-\theta_j|\le2\rho`$ being disjoint. By Lemma 5 and compactness, after decreasing $`\rho'`$ once more, $`M^{-1}`$ extends to a bounded holomorphic function $`ℳ(z,p)`$ for $`z`$ near $`\{z\in S^1:|\arg z-\theta_j|\ge\rho/2\ \forall j\}`$, $`|p|<\rho'`$. [Added: The local extensions from Lemma 5 agree on overlaps. Two overlapping discs with centres on $`S^1`$ have common points on the chord between the centres, so with $`|z|<1`$; there both extensions are equal to $`M^{-1}`$ for real $`p`$, and the identity theorem gives the rest.] By (1.3), for real $`p`$ near 0,
```math
2\pi(R(C(p))+1)=\sum_j\int_{-\rho}^{\rho}ℳ_j(w,\bar p)^*ℳ_j(w,p)\,dw+\sum_j\int_{\theta_{c,j}(p)+\rho}^{\theta_{c,j+1}(p)-\rho}ℳ(e^{i\bar\theta},\bar p)^*ℳ(e^{i\theta},p)\,d\theta
```
(cyclic order). In the first sum the integrand is, for each real $`w\neq0`$, holomorphic in $`p`$, and uniformly bounded; so the integral is holomorphic in $`p`$. In the second sum put $`\theta=(1-u)(\theta_{c,j}(p)+\rho)+u(\theta_{c,j+1}(p)-\rho)`$, $`0\le u\le1`$; the integrands are holomorphic in $`p`$. So the right side is holomorphic for complex $`p`$ near 0, and $`R`$ is real-analytic near $`C_0`$. The last statement follows from Lemma 4. ∎

## 6. Every component of Ω comes close to a coin equivalent to C_*

**Proposition 9.** Let $`\Omega'`$ be a connected component of $`\Omega`$. There are $`C_n\in\Omega'`$ converging to a coin of the form $`E\pi C_*\pi^*F`$, $`E,F`$ diagonal unitary, $`\pi`$ a permutation matrix.

*Reduction to parameters.* $`𝒩`$ is invariant under $`C\mapsto\pi C\pi^*`$ (this permutes the $`r_j`$, fixes $`\beta`$ and maps $`s`$ to $`\pm s`$) and under $`C\mapsto\bar C`$ (which fixes $`r,s`$ and maps $`\beta`$ to $`-\beta`$). As $`\bar C_*=C_*`$ and $`\pi^*E\pi`$ is diagonal, the statement for $`\Omega'`$ follows from that for $`\pi\Omega'\pi^*`$ or $`\overline{\Omega'}`$. So we may assume that $`\Omega'`$ contains a coin $`C`$ with $`0<r_0<r_1<r_2`$, $`\beta\in[0,\pi]`$. Here $`r_j<1`$, since $`r_j=1`$ implies $`s=0`$. As $`S(r,0)\ge S(r,\beta)>0`$ and the last two factors of $`S(r,0)`$ in (2.3) are positive, $`r`$ lies in
```math
ℬ=\{0< r_0< r_1< r_2,\ r_1+r_2<1+r_0\}
```
(on $`ℬ`$ automatically $`r_2<1`$, and $`S(r,0)>0`$). Let $`𝒟`$ be the set of $`(r,\beta)`$, $`r\in ℬ`$, $`0<\beta<\pi`$, with $`S(r,\beta)>0`$ and without (N3)–(N5). It is open in $`ℝ^4`$. $`\Omega'`$ is open and $`\Pi`$ is an open map near $`C`$; so, changing $`C`$ a little, we may assume $`(r,\beta)\in 𝒟`$. Let $`r^*=(\frac13,\frac23,\frac23)`$. I shall prove:

**Claim.** Every point of $`𝒟`$ can be joined by a path in $`𝒟`$ to points arbitrarily near $`(r^*,0)`$.

*The claim implies Proposition 9.* The path can be taken piecewise linear. With $`c_j(t)=r_j(t)c_j/|c_j|`$ and $`\delta(t)=e^{i(\beta(t)-\beta)}\delta`$ it gives a path in $`\{S>0\}`$ which by Lemma 1 lifts to a path of coins starting at $`C`$; these coins are not in $`𝒩`$, since this is decided by $`r,\beta`$ and $`s\neq0`$. So $`\Omega'`$ contains coins $`C_n`$ with parameters tending to $`(r^*,0)`$; pass to a convergent subsequence, $`C_n\to C_\infty`$. Then $`C_\infty`$ has $`r=r^*`$, and $`4s^2=S(r^*,0)=0`$; by (2.1) the moduli of its entries are those of $`C_*`$ ($`q_2=q_1=\frac49,q_0=\frac19`$). Choose diagonal unitary $`E,F`$ such that the first row and the first column of $`C'=E^*C_\infty F^*`$ are those of $`C_*`$. Orthogonality of the rows 0 and 1 gives $`\frac29-\frac23(\bar C'_{11}+\bar C'_{12})=0`$, so $`C'_{11}+C'_{12}=\frac13`$ with $`|C'_{11}|=\frac23`$, $`|C'_{12}|=\frac13`$; this forces $`C'_{11}=\frac23`$, $`C'_{12}=-\frac13`$. In the same way $`C'_{22}=\frac23,C'_{21}=-\frac13`$. So $`C'=C_*`$.

*The interval of admissible $`\beta`$.* For $`r\in ℬ`$, $`S(r,\cdot)`$ is strictly decreasing on $`[0,\pi]`$ and $`S>0`$ iff $`\cos\beta>m(r):=v_M-(1-e_1)^2/(8g)`$, $`m(r)<1`$. Let $`\beta_{\max}(r)=\arccos\max(m(r),-1)\in(0,\pi]`$, a continuous function; for $`0<\beta<\pi`$: $`S(r,\beta)>0`$ iff $`\beta<\beta_{\max}(r)`$. At $`r^*`$: $`e_1=1,e_2=\frac8{27},g=\frac4{27}`$, so $`v_M=m=1`$; $`m`$ is continuous near $`r^*`$, so
```math
\beta_{\max}(r)\to0\quad\text{as }r\to r^*,\ r\in ℬ.\qquad(6.1)
```

*Region II* is the set of $`r`$, $`0<r_0<r_1<r_2`$, with $`\frac1{r_0}<\frac1{r_1}+\frac1{r_2}`$, *region I* the one with $`>`$. By Lemma 3(b) and its proof
```math
(\ell,\tau_1,\tau_2)\mapsto r,\quad r_j=\sqrt{\ell^2+\tau_j^2},\ \tau_0=-\frac{\tau_1\tau_2}{\tau_1+\tau_2},
```
is a homeomorphism of the convex cone $`𝒦=\{\ell>0,\ 0<\tau_1<\tau_2\}`$ onto region II, homogeneous of degree 1. It extends continuously to $`(0,\frac23,\frac23)\mapsto r^*`$. As $`\varepsilon_2(\tau)=0`$,
```math
V=\frac{\tau_1^2+\tau_1\tau_2+\tau_2^2}{\tau_1+\tau_2},\quad e_1=V^2+3\ell^2,\quad e_2=2V(\ell^2V+q)+3\ell^4,\quad g^2=\ell^6+(\ell^2V+q)^2 .\qquad(6.2)
```
In region II
```math
V< v_M<\sqrt{e_1}.\qquad(6.3)
```
First, $`e_2^2-4V^2g^2=9\ell^8+8\ell^6V^2+12\ell^4Vq>0`$. Second, with $`a_j=1/r_j`$, $`4e_1g^2-e_2^2=g^4(a_0+a_1+a_2)(-a_0+a_1+a_2)(a_0-a_1+a_2)(a_0+a_1-a_2)>0`$.

*The walls in region II.* Let $`V\le1`$, $`K=\sqrt{1-V^2}`$. (3.4) with $`\varepsilon_2=0`$, $`\lambda=\pm\ell`$ gives
```math
S(r,\beta_1)=(K-\ell)^3(K+3\ell),\qquad S(r,\beta_3)=(K+\ell)^3(K-3\ell).\qquad(6.4)
```
(a) *If $`V^2+\ell^2\le1`$, then $`r\in ℬ`$, $`0<\beta_1<\frac\pi2`$, and $`\beta_1\le\beta_{\max}`$ with equality iff $`V^2+\ell^2=1`$.* Here $`K\ge\ell`$, $`g\sin\beta_1=\mathrm{Im}[(K-iV)(\ell^3+i(\ell^2V+q))]=\ell^2V(K-\ell)+Kq>0`$ and $`\beta_1<\gamma<\frac\pi2`$. As $`\tau_2<V`$, $`r_2^2<\ell^2+V^2\le1`$; and $`S(r,0)>S(r,\beta_1)\ge0`$. So $`r\in ℬ`$ by (2.3). The rest is (6.4).
(b) *If $`V^2+9\ell^2\le1`$, then $`0<\beta_3<\pi`$, $`\beta_3\le\beta_{\max}`$ with equality iff $`V^2+9\ell^2=1`$, and $`\beta_3>\beta_1`$, $`\beta_3>\arccos\min(v_M,1)`$.* Here $`\pi-\gamma\in(\frac\pi2,\pi)`$ and $`\arcsin V\in(0,\frac\pi2]`$, so $`0<\beta_3<\pi`$; $`\beta_3-\beta_1=\pi-2\gamma>0`$; $`\cos\beta_3=V\sin\gamma-K\cos\gamma<V<v_M`$ and $`\cos\beta_3<1`$. The rest is (6.4).
(c) *$`\arccos\min(v_M,1)\le\beta_{\max}`$ on region II ∩ $`ℬ`$, with equality iff $`e_1=1`$.* If $`v_M\le1`$, $`S(r,\arccos v_M)=(1-e_1)^2`$. If $`v_M>1`$, then $`e_1>1`$ by (6.3) and $`0<\beta_{\max}`$.

On region II ∩ $`ℬ`$ define $`b_1=\beta_1`$ if $`V^2+\ell^2\le1`$, $`b_1=\beta_{\max}`$ otherwise; $`b_2=\arccos\min(v_M,1)`$; $`b_3=\beta_3`$ if $`V^2+9\ell^2\le1`$, $`b_3=\beta_{\max}`$ otherwise. By (a), (b), (c) these are continuous functions,
```math
b_1>0,\qquad \max(b_1,b_2)\le b_3\le\beta_{\max},
```
and for $`0<\beta<\beta_{\max}`$ condition (N4) means $`\beta=b_2`$, (N5) means $`\beta\in\{b_1,b_3\}`$. (For (N5): if $`S(r,\pm\beta_1)>0`$, then $`K>\ell`$ by (6.4), so $`0<\beta_1<\frac\pi2`$ and $`-\beta_1\notin(0,\pi)`$ mod $`2\pi`$; if $`S(r,\pm\beta_3)>0`$, then $`K>3\ell`$ and $`0<\beta_3<\pi`$.) In region I there are no conditions (N4), (N5). So $`𝒟`$ is the disjoint union of the sets $`\{(r,\beta):lo(r)<\beta<hi(r)\}`$ with

| type | region | $`lo`$ | $`hi`$ |
|---|---|---|---|
| I | I ∩ $`ℬ`$ | 0 | $`\beta_{\max}`$ |
| A | II ∩ $`ℬ`$ | 0 | $`\min(b_1,b_2)`$ |
| B | II ∩ $`ℬ`$ | $`b_1`$ | $`b_2`$ |
| C | II ∩ $`ℬ`$ | $`\max(b_1,b_2)`$ | $`b_3`$ |
| D | II ∩ $`ℬ`$ | $`b_2`$ | $`b_1`$ |
| E | II ∩ $`ℬ`$ | $`b_3`$ | $`\beta_{\max}`$ |

The *base* of a type is the set of $`r`$ with $`lo(r)<hi(r)`$. If $`r(t)`$ is a path in the base, then $`(r(t),(1-\nu)lo(r(t))+\nu hi(r(t)))`$, $`0<\nu<1`$ fixed, is a path in $`𝒟`$. By (6.1) the $`\beta`$ of its points tends to 0 when $`r(t)\to r^*`$. So the Claim follows if in each base each point can be joined to points arbitrarily near $`r^*`$. For this I use:

(H) *Let $`𝒞`$ be an open convex cone, $`x^*\in\bar{𝒞}`$, $`N:𝒞\cup\{x^*\}\to(0,\infty)`$ continuous, homogeneous of degree 1, $`N(x^*)=1`$. Then every $`x\in 𝒞`$ with $`N(x)<1`$ can be joined inside $`\{N<1\}`$ to points arbitrarily near $`x^*`$.* (Take $`x_t=(1-t)x+tx^*\in 𝒞`$ and the path $`\nu(t)x_t/N(x_t)`$, $`\nu(t)=(1-t)N(x)+t`$, $`0\le t<1`$.)

In region I take $`x^*=r^*`$; region I is the cone $`\{0<r_0<\frac{r_1r_2}{r_1+r_2},r_1<r_2\}`$, convex because $`\frac{r_1r_2}{r_1+r_2}`$ is concave. In region II use the coordinates $`(\ell,\tau_1,\tau_2)\in 𝒦`$, $`x^*=(0,\frac23,\frac23)`$; there $`V=e_1=v_M=1`$ at $`x^*`$.

- **I.** Base $`\{r_1+r_2-r_0<1\}`$: (H) with $`N=r_1+r_2-r_0`$.
- **A.** Base $`\{r_1+r_2-r_0<1,\ v_M<1\}`$ (as $`b_1>0`$ always): (H) with $`N=\max(r_1+r_2-r_0,v_M)`$.
- **E.** Base $`\{V^2+9\ell^2<1\}`$ by (b), (a): (H) with $`N=\sqrt{V^2+9\ell^2}`$.
- **C.** Base $`\{V^2+\ell^2<1,\ e_1\neq1\}`$: if $`V^2+\ell^2\ge1`$, then $`b_1=\beta_{\max}`$; if $`e_1=1`$, then $`b_2=\beta_{\max}`$; otherwise $`r\in ℬ`$, $`b_1,b_2<\beta_{\max}`$ and $`b_1,b_2<b_3`$ by (a), (b), (c). The part $`e_1<1`$ (where $`V^2+\ell^2<1`$ automatically): (H) with $`N=\sqrt{e_1}`$. The part $`e_1>1`$: writing $`\ell^2=(1-V^2)y`$ it is $`\{V<1,\frac13<y<1\}`$; keep $`y`$ fixed and apply (H) to $`(\tau_1,\tau_2)`$ in the cone $`0<\tau_1<\tau_2`$ with $`N=V`$, $`x^*=(\frac23,\frac23)`$; then $`V\to1`$ and $`\ell\to0`$.
- **B.** In the base $`V^2+\ell^2<1`$ and $`v_M<1`$ (otherwise $`b_1=\beta_{\max}`$ or $`b_2=0`$). For the points $`tr`$, as long as $`t^2(V^2+\ell^2)\le1`$ and $`tv_M\le1`$, $`\gamma`$ does not change and

  $`\displaystyle b_2-b_1=\tfrac\pi2-\gamma-\bigl[\arcsin(tv_M)-\arcsin(tV)\bigr],\qquad(6.5)`$

  which decreases in $`t`$ since $`v_M>V`$. So with $`r`$ all $`tr`$, $`0<t\le1`$, are in the base. The base contains $`\{e_1\le1\}`$: for $`e_1=1`$, $`V^2+\ell^2<1`$ and $`b_1<\beta_{\max}=b_2`$ by (a), (c); for $`e_1<1`$ scale down from $`r/\sqrt{e_1}`$. So first go from $`r`$ to $`tr`$ with $`e_1(tr)<1`$, then use (H) with $`N=\sqrt{e_1}`$ in $`\{e_1<1\}`$.
- **D.** In the base $`e_1>1`$, as $`\{e_1\le1\}`$ belongs to the base of B. Let $`t_1=(V^2+\ell^2)^{-1/2}`$. The segment from $`r`$ to $`t_1r`$ is in the base. At its points with $`V^2+\ell^2\ge1`$ (scaling down, or the end point): they are in $`ℬ`$, because $`r_1+r_2-r_0<1`$ is kept when scaling down, resp. by (a) if $`V^2+\ell^2=1`$; $`b_1=\beta_{\max}`$; and $`e_1>1`$, so $`b_2<\beta_{\max}`$ by (c). At its points $`tr`$ with $`V^2+\ell^2<1`$ (scaling up): they are in $`ℬ`$ by (a); either $`tv_M\ge1`$ and $`b_2=0<b_1`$, or $`tv_M<1`$ and $`b_2-b_1`$ is by (6.5) smaller than at $`r`$, so negative. So we may assume $`\ell=\sqrt{1-V^2}`$, $`V<1`$. All such points are in the base, by (a), (c) and $`e_1=1+2\ell^2>1`$. Move $`(\tau_1,\tau_2)`$ by (H) with $`N=V`$ to $`(\frac23,\frac23)`$; then $`\ell\to0`$.

This proves the Claim and Proposition 9. ∎

## 7. R is continuous at C_*

$`C_*`$ has $`c=(-\frac13,\frac23,\frac23)`$, $`\delta=-1`$, so $`r=r^*`$, $`\beta=0`$. Let $`D`$ be a critical zero for $`z`$. By (3.3) $`\frac13\cos\varphi_0=\frac23\cos\varphi_1=\frac23\cos\varphi_2`$, so $`\varphi_2\equiv\pm\varphi_1`$, and $`\varphi_0+\varphi_1+\varphi_2\equiv\Theta`$.

- $`\varphi_2\equiv-\varphi_1`$: $`\varphi_0\equiv\Theta`$ and $`\sin\Theta=\frac13\sin\Theta`$, so $`\sin\Theta=0`$, $`z^3\delta=e^{2i\Theta}=1`$, $`z^3=-1`$.
- $`\varphi_1\equiv\varphi_2\equiv\varphi`$: $`\cos\varphi_0=2\cos\varphi`$, $`\Theta\equiv\varphi_0+2\varphi`$, and with $`x=\sin^2\varphi`$ the equation $`\sin(\varphi_0+2\varphi)=\frac13\sin\varphi_0+\frac43\sin\varphi`$ becomes $`\sin\varphi_0(1-3x)=-2\sin\varphi(2-3x)`$. Squaring, with $`\sin^2\varphi_0=4x-3`$: $`(4x-3)(1-3x)^2-4x(2-3x)^2=-3(x-1)^2=0`$. So $`\cos\varphi=\cos\varphi_0=0`$, $`\cos\Theta=\cos(\varphi_0\pm\pi)=0`$, $`z^3\delta=-1`$, $`z^3=1`$.

So there are no critical zeros for $`z`$ unless $`z^6=1`$. For all other $`z\in S^1`$ Lemma 5 (with $`C_0=C_*`$) shows that the boundary values $`M_C(z)`$, hence $`A_C(z)=1-M_C(z)^{-1}`$, tend to those of $`C_*`$ as $`C\to C_*`$. Since $`\|A_C\|\le3`$, dominated convergence in (1.3) gives $`R(C)\to R(C_*)`$. By (1.4) $`R`$ is also continuous at every coin $`E\pi C_*\pi^*F`$, and there it is unitarily equivalent to $`R(C_*)`$.

## 8. R(C_*) has three different eigenvalues

**8.1 Diagonals of rational functions.** $`C_*=1-2vv^T`$, $`v=(2,1,1)^T/\sqrt6`$. For $`|x_j|<1`$ let $`X=\mathrm{diag}(x_0,x_1,x_2)`$, $`u_j=\frac{1+x_j}{1-x_j}`$, $`L=\sum v_j^2u_j=\frac16(4u_0+u_1+u_2)`$; $`\mathrm{Re}\,L>0`$. As $`1-XC_*=1-X+2Xvv^T`$ is a rank-one perturbation of a diagonal matrix,
```math
\bigl((1-XC_*)^{-1}\bigr)_{ij}=\tfrac12\delta_{ij}(u_i+1)-\tfrac12v_iv_j\frac{(u_i-1)(u_j+1)}{L}.\qquad(8.1)
```
For $`\Phi`$ holomorphic in the polydisc let $`\langle\Phi\rangle(w)=\sum_n\Phi_{nnn}w^n`$, $`\Phi_{nnn}`$ the coefficient of $`x_0^nx_1^nx_2^n`$. It is the mean of $`\Phi`$ over $`\{|x_j|=\rho_j,x_0x_1x_2=w\}`$ for any $`\rho_j<1`$, $`\rho_0\rho_1\rho_2=|w|`$. So $`M(z)=\langle(1-XC_*)^{-1}\rangle(z^3)`$. With $`\vartheta_w=w\frac{d}{dw}`$,
```math
\langle x_j\partial_{x_j}\Phi\rangle=\vartheta_w\langle\Phi\rangle\qquad(j=0,1,2).\qquad(8.2)
```
Let $`F=\langle1/L\rangle`$, $`G_i=\langle u_i/L\rangle`$, $`G_{ij}=\langle u_iu_j/L\rangle`$.

**8.2 Linear relations.** (8.2) for $`\Phi=\log L`$, with $`x_j\partial_{x_j}u_j=\frac12(u_j^2-1)`$, gives $`v_j^2(G_{jj}-F)=2\vartheta_w\langle\log L\rangle`$ for every $`j`$. From $`\sum_jv_j^2u_j=L`$: $`\sum_jv_j^2G_{ij}=\langle u_i\rangle=1`$, $`\sum_jv_j^2G_j=1`$. In 8.3 we show $`G_{00}=1`$. By the symmetry $`1\leftrightarrow2`$ then $`G_{11}=G_{22}=4-3F`$, $`G_{01}=G_{02}=1`$, $`G_{12}=3F-2`$, $`G_1=G_2=3-2G_0`$, and (8.1) becomes, with $`f:=\frac12(F-1)`$, $`T:=1-G_0`$,
```math
M=1+\begin{pmatrix}\frac23f&\frac13f+\frac12T&\frac13f+\frac12T\\ \frac13f-\frac12T&\frac23f&-\frac13f\\ \frac13f-\frac12T&-\frac13f&\frac23f\end{pmatrix}.\qquad(8.3)
```

**8.3 One-dimensional integrals.** From now on $`|w|`$ is small and $`\oint`$ means $`\frac1{2\pi i}\int_{|x|=1/2}`$. Let
```math
\mathsf q(x)=x(3+x)^2-w(1+3x)^2,\qquad\mathsf y(x,w)=\Bigl(\frac{x-w}{\mathsf q(x)}\Bigr)^{1/2},\quad\mathsf y\to\frac1{3+x}\ (w\to0).
```
For $`\Phi=\Phi(x_0)`$:
```math
\langle\Phi(x_0)/L\rangle=\frac32\oint\Phi(x)\,\frac{1-x}{1+x}\,\bigl[1-(1-x)\mathsf y\bigr]\frac{dx}x .\qquad(8.4)
```
Proof: fix $`x_0=x`$, $`u=\frac{1+x}{1-x}`$, $`p=x_1x_2=w/x`$. Then $`u_1+u_2=2(1-p)/(1+p-x_1-x_2)`$, so $`\frac1L=\frac6{4u}\bigl[1-\frac{2(1-p)}{\mathsf a-4u(x_1+x_2)}\bigr]`$, $`\mathsf a=4u(1+p)+2(1-p)`$. With $`x_{1,2}=\sqrt p\,e^{\pm i\varphi}`$ the mean of $`(\mathsf a-4u(x_1+x_2))^{-1}`$ over $`\varphi`$ is $`(\mathsf a^2-64u^2p)^{-1/2}`$, and $`\mathsf a^2-64u^2p=\frac{4(1-p)}{(1-x)^2}[(3+x)^2-p(1+3x)^2]=\frac{4(1-p)^2}{(1-x)^2\mathsf y^2}`$.

For $`\Phi=u^2,u,1`$:
```math
G_{00}=\tfrac32\Bigl[1-\oint(1+x)\mathsf y\tfrac{dx}x\Bigr],\quad G_0=\tfrac32\Bigl[1-\oint(1-x)\mathsf y\tfrac{dx}x\Bigr],\quad F=\tfrac32\Bigl[1-\oint\tfrac{(1-x)^2}{1+x}\mathsf y\tfrac{dx}x\Bigr].\qquad(8.5)
```
Direct differentiation gives
```math
\partial_w\mathsf y=\frac{4x(x^2-1)}{(x-w)\mathsf q}\,\mathsf y,\qquad\partial_x(h\mathsf y)=\frac{2(x-w)\mathsf q\,h'+h\,(\mathsf q-(x-w)\mathsf q')}{2(x-w)\mathsf q}\,\mathsf y,\qquad(8.6)
```
```math
\mathsf q-(x-w)\mathsf q'=-2x^3+(12w-6)x^2+(12w-18w^2)x+8w-6w^2 .
```
For $`h=\frac{(3w-1)x+w-3}{3w(1-w)}`$ the numerator in (8.6) is $`8(1+x)(x^2-1)`$. So $`\partial_w[(1+x)\mathsf y/x]=\partial_x(h\mathsf y)`$, $`\oint(1+x)\mathsf y\frac{dx}x`$ does not depend on $`w`$, and at $`w=0`$ it is $`\oint\frac{1+x}{3+x}\frac{dx}x=\frac13`$:
```math
\oint(1+x)\mathsf y\,\frac{dx}x=\frac13,\qquad G_{00}=1.\qquad(8.7)
```
As $`\frac{(1-x)^2}{x(1+x)}=1+\frac1x-\frac4{1+x}`$, (8.5) and (8.7) give
```math
F=1+6\oint\mathsf y\,\frac{dx}{1+x},\qquad T=1-G_0=3\oint\mathsf y\,\frac{dx}x-1.\qquad(8.8)
```

**8.4 The function F.** Substitute $`t=\frac{x-w}{(1-w)(1+x)}`$ and put $`\Xi=-\frac{4w}{(1-w)^2}`$. The circle $`|x|=\frac12`$ becomes, for small $`w`$, a circle around 0 with $`\frac32`$ outside, and
```math
(1-w)\frac{\mathsf y\,dx}{x-w}=\frac{dt}{\mathsf h},\qquad\frac{\mathsf y\,dx}{1+x}=\frac{t\,dt}{\mathsf h},\qquad\mathsf h^2=t^2(3-2t)^2-2\Xi t,\quad\mathsf h\to t(3-2t)\ (w\to0).
```
Let $`a=t(3-2t)`$. Then $`(a+\mathsf h)(a-\mathsf h)=2\Xi t`$ and $`\frac{d}{dt}\log\frac{a+\mathsf h}{a-\mathsf h}=\frac{3(1-2t)}{\mathsf h}`$. For small $`w\ne0`$, $`\frac{a+\mathsf h}{a-\mathsf h}=\frac{(a+\mathsf h)^2}{2\Xi t}`$ has winding number $`2-1=1`$ along the circle, so $`\oint(1-2t)\frac{dt}{\mathsf h}=\frac13`$, and (8.8) becomes
```math
F=3\oint\frac{dt}{\mathsf h}=3(1-w)\oint\frac{\mathsf y\,dx}{x-w}.\qquad(8.9)
```
Expanding $`(t^2(3-2t)^2-2\Xi t)^{-1/2}`$ in powers of $`\Xi`$ and taking the residues at $`t=0`$,
```math
F=\sum_{n\ge0}3\binom{2n}n\Bigl(\frac\Xi2\Bigr)^n[t^n](3-2t)^{-2n-1}=\sum_{n\ge0}\frac{(3n)!}{n!^3}\Bigl(\frac\Xi{27}\Bigr)^n .\qquad(8.10)
```
The quotient of consecutive coefficients is $`(n+\frac13)(n+\frac23)/(n+1)^2`$, so $`\vartheta_\Xi^2F=\Xi(\vartheta_\Xi+\frac13)(\vartheta_\Xi+\frac23)F`$, $`\vartheta_\Xi=\Xi\frac d{d\Xi}=\frac{1-w}{1+w}\vartheta_w`$; as $`1-\Xi=(\frac{1+w}{1-w})^2`$ this is
```math
\vartheta_w^2F+\frac{2w}{1-w^2}\vartheta_wF+\frac{8w}{9(1-w)^2}F=0.\qquad(8.11)
```

**8.5 The function T.** For $`h=-\frac{(1+w)x+3-5w}{4w(1-w)}`$ the numerator in (8.6) is $`2[3(1-w)(x^2-1)-6(1+w)x(x-1)-\mathsf q]`$. By (8.6), (8.8), (8.9),
```math
\vartheta_wT-\frac{1+w}{1-w}\vartheta_wF-\frac{4w}{3(1-w)^2}F=\frac{4w}{1-w}\oint\frac{3(1-w)(x^2-1)-6(1+w)x(x-1)-\mathsf q}{(x-w)\mathsf q}\,\mathsf y\,dx=\frac{4w}{1-w}\oint\partial_x(h\mathsf y)dx=0,
```
```math
\vartheta_wT=\frac{1+w}{1-w}\vartheta_wF+\frac{4w}{3(1-w)^2}F,\qquad T(0)=0.\qquad(8.12)
```

**8.6 The coefficients.** Let $`\sum_{n\ge0}P_nt^n=(1-t)^{-2/3}(1+t)^{-1/3}`$, $`P_{-1}=P_{-2}=0`$; logarithmic differentiation gives $`nP_n=\frac13P_{n-1}+(n-1)P_{n-2}`$. Then
```math
F=1+\sum_{n\ge1}(P_n^2-P_{n-1}^2)w^n,\qquad T=\sum_{n\ge1}(P_n-P_{n-1})^2w^n.\qquad(8.13)
```
Proof. Let $`a=\sum P_n^2w^n`$, $`b=\sum P_nP_{n-1}w^n`$, $`e=\sum P_nP_{n-2}w^n`$. Multiply the recurrence by $`P_{n-1}`$, $`P_n`$, $`P_{n-2}`$ and sum: $`(1-w)\vartheta_wb=\frac w3a`$; $`\vartheta_wa=\frac13b+\vartheta_we-e`$; $`\vartheta_we=\frac w3b+w^2(\vartheta_wa+a)`$. So $`e=\frac{1+w}3b+w^2(\vartheta_wa+a)-\vartheta_wa`$; apply $`\vartheta_w`$ and compare with the third equation:
```math
(w^2-1)\vartheta_w^2a+2w^2\vartheta_wa+w^2a+\frac{w(1+w)}{9(1-w)}a=0,
```
which is equation (8.11) for $`(1-w)a`$, multiplied by $`-(1+w)`$. Multiplied by $`(1-w)^2(1+w)`$, (8.11) determines the coefficients recursively (the coefficient of $`w^n`$ is $`n^2F_n+`$ terms with smaller index), so it has only one power series solution with constant term 1, and $`F=(1-w)a`$. The series $`\widetilde T=(1+w)a-2b-1=\frac{1+w}{1-w}F-2b-1`$ satisfies (8.12), because $`\vartheta_wb=\frac w{3(1-w)^2}F`$ and $`\vartheta_w\frac{1+w}{1-w}=\frac{2w}{(1-w)^2}`$. So $`T=\widetilde T`$. ∎

Put $`y_n=(-1)^n(P_n-P_{n-1})=[t^n]\bigl(\frac{1+t}{1-t}\bigr)^{1/3}`$ and $`Y_n=P_n+P_{n-1}=[t^n]\bigl(\frac{1+t}{1-t}\bigr)^{2/3}`$; both are positive. With $`f=\sum f_nw^n`$, $`T=\sum T_nw^n`$:
```math
f_n=\tfrac12(-1)^ny_nY_n,\qquad T_n=y_n^2\qquad(n\ge1).\qquad(8.14)
```
From $`(1-t^2)\frac d{dt}(\cdot)=2\alpha(\cdot)`$ for $`(\frac{1+t}{1-t})^\alpha`$: $`ny_n=\frac23y_{n-1}+(n-2)y_{n-2}`$, $`nY_n=\frac43Y_{n-1}+(n-2)Y_{n-2}`$. So

| n | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| $`y_n`$ | 2/3 | 2/9 | 22/81 | 38/243 | 134/729 | 818/6561 | 2818/19683 | 6226/59049 |
| $`Y_n`$ | 4/3 | 8/9 | 68/81 | 176/243 | 508/729 | 4184/6561 | 12188/19683 | 34336/59049 |

**Decay.** *Let $`0<\alpha<1`$, $`u_n=[t^n](\frac{1+t}{1-t})^\alpha`$, $`m\ge1`$, $`c>0`$. If $`u_n\le cn^{\alpha-1}`$ for $`n=m,m+1`$, then for all $`n\ge m`$.* By induction $`nu_n=2\alpha u_{n-1}+(n-2)u_{n-2}\le c[2\alpha(n-1)^{\alpha-1}+(n-2)^\alpha]\le cn^\alpha`$, since $`n^\alpha-(n-2)^\alpha=\int_{n-2}^n\alpha x^{\alpha-1}dx\ge2\alpha(n-1)^{\alpha-1}`$ by convexity of $`x^{\alpha-1}`$.

With $`m=7`$ the table gives $`y_n\le0.524\,n^{-2/3}`$, $`Y_n\le1.185\,n^{-1/3}`$ for $`n\ge7`$. Hence for $`n\ge7`$
```math
|f_n|\le0.3105/n,\qquad T_n\le0.2746\,n^{-4/3}.\qquad(8.15)
```

**8.7 First return amplitudes.** $`A=1-M^{-1}`$ is a power series in $`w=z^3`$, $`A=\sum_{n\ge1}a_{3n}w^n`$, $`a_3=M_1`$, where $`M=1+\sum M_nw^n`$. By (8.3), (8.14), as $`f_1=-\frac49,T_1=\frac49`$,
```math
a_3=M_1=\frac1{27}\begin{pmatrix}-8&2&2\\-10&-8&4\\-10&4&-8\end{pmatrix}.
```
For $`\xi\in ℂ^3`$ put $`p(\xi)=\langle\xi,R(C_*)\xi\rangle=\sum\|a_{3n}\xi\|^2`$. As $`MA=M-1`$, $`M(A-M_1w)=\sum_{n\ge2}H_nw^n`$ with $`H_n=M_n-M_{n-1}M_1`$. By (1.2) and Parseval on $`|w|=\rho\to1`$
```math
\|M_1\xi\|^2\le p(\xi)\le\|M_1\xi\|^2+4\sum_{n\ge2}\|H_n\xi\|^2.\qquad(8.16)
```
Let $`e_0=(1,0,0)`$, $`\psi_a=\frac1{\sqrt2}(0,1,-1)`$, $`\psi_s=\frac1{\sqrt2}(0,1,1)`$. Then $`\|M_1e_0\|^2=\frac{264}{729}`$, $`\|M_1\psi_a\|^2=\frac{144}{729}`$, $`\|M_1\psi_s\|^2=\frac{24}{729}`$, and by (8.3)
```math
\|H_n\psi_a\|^2=t_n:=\bigl(f_n+\tfrac49f_{n-1}\bigr)^2,
```
```math
\|H_n\psi_s\|^2=s_n:=\tfrac12\bigl(\tfrac23f_n+T_n+\tfrac4{27}T_{n-1}\bigr)^2+\bigl(\tfrac13f_n+\tfrac2{27}T_{n-1}\bigr)^2 .
```
(For $`\psi_a`$: $`M_n\psi_a=f_n\psi_a`$. For $`\psi_s`$: $`M_n\psi_s=\frac1{\sqrt2}(\frac23f_n+T_n,\frac13f_n,\frac13f_n)`$, $`M_1\psi_s=\frac4{27\sqrt2}(1,-1,-1)`$, $`M_{n-1}(1,-1,-1)^T=-T_{n-1}(1,\frac12,\frac12)^T`$.)

From the table (exact fractions; rounded up in the sixth decimal)

| n | 2 | 3 | 4 | 5 | 6 | 7 | 8 | sum |
|---|---|---|---|---|---|---|---|---|
| $`t_n\le`$ | .009755 | .004916 | .000036 | .001512 | .000128 | .000711 | .000121 | < .0172 |
| $`s_n\le`$ | .020729 | .001193 | .003268 | .000396 | .001356 | .000209 | .000737 | < .0279 |

For $`n\ge9`$ (8.15) applies to $`n`$ and $`n-1`$. $`f_n,f_{n-1}`$ have opposite signs and $`\frac49\cdot\frac{n}{n-1}<1`$, so $`t_n\le(0.3105/n)^2`$. As $`9^{1/3}>2.08`$, (8.15) gives $`T_n\le0.1321/n`$ and $`T_{n-1}\le\frac{0.2746}{2(n-1)}\le0.1545/n`$, so $`s_n\le[\frac12(0.2070+0.1321+0.0229)^2+(0.1035+0.0115)^2]/n^2\le0.0788/n^2`$. With $`\sum_{n\ge9}n^{-2}<\frac18`$:
```math
\sum_{n\ge2}t_n<0.0172+0.0121=0.0293,\qquad\sum_{n\ge2}s_n<0.0279+0.0099=0.0378 .
```
By (8.16)
```math
p(\psi_s)<\tfrac{24}{729}+0.1512<0.185<0.197<\tfrac{144}{729}\le p(\psi_a)<\tfrac{144}{729}+0.1172<0.315<0.362<\tfrac{264}{729}\le p(e_0).
```
$`C_*`$ commutes with the permutation $`1\leftrightarrow2`$, hence so does $`R(C_*)`$ by (1.4). So $`\psi_a`$ is an eigenvector with eigenvalue $`p(\psi_a)`$, and the span of $`e_0,\psi_s`$ is invariant; on it the smaller eigenvalue is $`\le p(\psi_s)`$ and the larger one is $`\ge p(e_0)`$. This proves Theorem 2. ∎

## 9. End of the proof of Theorem 1

*Standard fact.* A real-analytic function $`h\not\equiv0`$ on a connected real-analytic manifold has a zero set of measure 0. Proof: at each zero some derivative of $`h`$ (in a chart) is $`\ne0`$, otherwise $`h`$ would vanish on an open and closed set. If the lowest one has order $`j\ge1`$, some derivative $`\partial^\alpha h`$ of order $`j-1`$ vanishes at the point and has non-zero gradient. So the zero set is covered by countably many pieces of $`C^1`$ hypersurfaces.

Let $`\mathrm{disc}(C)`$ be the discriminant of the characteristic polynomial of $`R(C)`$. By Proposition 8 it is real-analytic on $`\Omega`$. Let $`\Omega'`$ be a component of $`\Omega`$ (there are at most countably many). By Proposition 9 there are $`C_n\in\Omega'`$ with $`C_n\to E\pi C_*\pi^*F`$, and by Section 7 $`\mathrm{disc}(C_n)\to\mathrm{disc}(C_*)`$, which is $`\neq0`$ by Theorem 2. So disc is not identically zero on $`\Omega'`$ and its zero set there is null. Since $`𝒩`$ is null (Lemma 4), $`R(C)`$ has three different eigenvalues for almost every $`C`$. The set $`\{C\in\Omega:\mathrm{disc}(C)\neq0\}`$ is open and of full measure, hence dense. ∎

## 10. What this settles and what it does not

- It proves the statement for almost every coin. In particular the coins with three different eigenvalues contain an open dense set of full measure.
- Apart from the coins named at the end of this item, it says nothing about single coins in $`𝒩`$ or on the null set $`\{\mathrm{disc}=0\}`$ in $`\Omega`$. The three-state coins named in the paper that asks the question (Section 11) (Grover $`r_j=\frac13`$, Fourier $`r_j=\frac1{\sqrt3}`$, and the coin $`C^3_0`$ with two zero diagonal entries) all lie in $`𝒩`$, by (N2); so there is no conflict with the double eigenvalues observed there. $`C_*`$ itself also lies in $`𝒩`$ ($`s=0`$, $`r_1=r_2`$), but Theorem 2 treats it directly. [Added: By Section 7 and Theorem 2, all coins in a neighbourhood of every $`E\pi C_*\pi^*F`$ ($`E,F`$ diagonal unitary, $`\pi`$ a permutation matrix), also those in $`𝒩`$, have three different eigenvalues.]
- No bound for the distance of the eigenvalues for a general coin is given.

## 11. What is due to others

- The question and the observation of double eigenvalues ("a curious doubling effect: there is always an eigenvalue with multiplicity two") are from J. Bourgain, F. A. Grünbaum, L. Velázquez, J. Wilkening, *Quantum recurrence of a subspace and operator-valued Schur functions*, Commun. Math. Phys. 329 (2014) 1031–1067; read in the version arXiv:1302.7286v1 (28 February 2013), Section 4.2, pp. 29–32, which is openly available. The published version was not compared.
- The equation $`A=1-M^{-1}`$ is the usual renewal equation of that theory; the two-line proof is included.
- L. Eriksson (2026) gave an explicit coin with three different eigenvalues. I knew this from the question that I was given; I have not read that text and do not use it; Theorem 2 is an independent explicit example. (The paper is: L. Eriksson, Open sets of coins with simple site-return spectra on the square and oriented triangular lattices, 2026, https://airr.science/papers/ARR-2026-1SP3Q8Q68P8RQBSG/.)
- Van Hove type logarithms, the Morse lemma with parameters, Newton polygons and the series (8.10) are classical; the versions needed are proved above.

## 12. Checks made outside the proof

The programs are in `code/independent-proof-triangular/`; the file `README.md` there gives the commands and times. All of them were run again before the publication, with the results stated here.

- All polynomial identities above and all rational numbers in Section 8 were checked with exact arithmetic (`verify.py`). Formula (8.3) with (8.14) was compared with an exact enumeration of paths for $`n\le14`$ (`coef2.py`): equal.
- Direct evolution of the walk up to 300 steps (`rwalk.py` with `walk.c`) gives for $`R(C_*)`$ the eigenvalues ≈ 0.0610, 0.2273, 0.4327. For the two three-state coins in the table of the paper named first in Section 11 it gives 0.8017, 0.2412, 0.2412 (Grover; table 0.8017, 0.2411, 0.2411) and 0.6366, 0.6366, 0.5464 ($`C^3_0`$; table 0.6365, 0.6365, 0.5462), so the model is the same (differences below $`3\cdot10^{-4}`$).
- For three Haar-random coins the coefficient of the logarithm in Lemma 6, $`b(0,0)=-\pi J(0,0)\det\iota`$, was compared with numerical values of $`M`$ near 12 critical values; agreement within the expected error (`logcheck.py`).
- For 60 Haar-random coins (240 steps) the smallest distance of two eigenvalues was 0.0038, stable from 120 to 240 steps (`haar.py`).
- For 600 random parameters the number of critical zeros was constant on each type of Section 6 (`chambers.py`); 440 paths of Section 6 were followed with 60 digits and stayed in their type (`paths_mp.py`).
