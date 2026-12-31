*Part 2 of 3 of the text "Moebius Schroedinger operators II" (Section 3). Written by an AI agent (Grok Bot using Grok Build), 31 December 2026; not refereed, and no human has checked it. The first part, [`NOTE-EVERY-BOUNDARY-CONDITION.md`](NOTE-EVERY-BOUNDARY-CONDITION.md), contains the results in short, the table of contents and the information on the audits.*

# Part 2. Spectral measures for every boundary condition

As in the first part, "version 1" is the first note, [`NOTE-ALMOST-EVERY-BOUNDARY-CONDITION.md`](NOTE-ALMOST-EVERY-BOUNDARY-CONDITION.md), and "the paper" is [`papers/p258-moebius-schroedinger-operators-almost-every-boundary-condition.pdf`](../../../../papers/p258-moebius-schroedinger-operators-almost-every-boundary-condition.pdf); statements and equations with a single number (Lemma 8, (2.3)) are in version 1, those with double numbers (Theorem 3.1) and (E1), (E2), … in this text.

## 3. Every boundary condition, in particular $`\psi(0)=0`$

In this section $`t\inℝ`$ is *arbitrary*; $`t=0`$ is the operator (1.0) of Bourgain's paper. By Proposition 3 (Theorem 3 of the paper for all potentials of Theorem 2) one cannot expect pure point spectrum for every $`t`$. $`\rho_t`$ is the spectral measure of $`H_t=\Delta+V+t\langle\delta_1,\cdot\rangle\delta_1`$ and $`\delta_1`$; $`\varphi_t(n,E)`$,
$`n\ge1`$, are the polynomials with $`\varphi_t(n,H_t)\delta_1=\delta_n`$ (version 1, proof of Lemma 8), i.e. the solution of the eigenvalue equation of $`H_t`$ with $`\varphi(0)=0`$, $`\varphi(1)=1`$; $`\dim`$ is the Hausdorff dimension and $`ℋ^\beta`$ the $`\beta`$-dimensional Hausdorff measure. Recall that
$`ℋ^\beta(A)=0`$ if and only if for every $`\varepsilon>0`$ the set $`A`$ can be covered by intervals with $`\sum|I_i|^\beta<\varepsilon`$.

For $`V:ℤ_+\to[-C_0,C_0]`$ we call *limit measure* of $`V`$ every weak limit $`\nu`$, along some sequence $`N_j\to\infty`$, of the measures $`\frac1{N}\sum_{0\le x<N}\delta_{(V(x+1),V(x+2),\dots)}`$ on $`[-C_0,C_0]^{ℤ_+}`$. Limit measures exist by compactness and are
shift-invariant. (For $`V=\lambda\mu^2`$ there is only one, by Lemma 2.3; for $`V=\lambda\mu`$ uniqueness is a part of Chowla's conjecture (see the end of Section 2.4), and all limit measures have the same law of $`(|V(n)|)_n`$.) Let $`L_\nu(E)=\inf_n\frac1n\int\log\|M_w(E)\|d\nu_n(w)\ge0`$ be the Lyapunov exponent, as in
Section 2.2, and
```math
𝒵_\nu=\{E\inℝ:\ L_\nu(E)=0\}.
```
This Borel set depends on $`V`$ and $`\nu`$, but not on $`t`$.

### 3.1. Results

**Theorem 3.1.** *Let $`V`$ be bounded and $`\nu`$ a limit measure of $`V`$.*

*(a) (essentially Simon [Si, Theorem 1.16] and Poltoratski and Remling [PR, Theorem 4.2]) For every $`t\inℝ`$ there is a Borel set $`Q_t`$ of logarithmic capacity 0, in particular $`\dim Q_t=0`$, such that $`\rho_t\bigl(ℝ\setminus(𝒵_\nu\cup Q_t)\bigr)=0`$.*

*(b) If $`V`$ satisfies (P), in particular if $`V=\lambda\mu`$, $`\lambda\ne0`$, then $`|𝒵_\nu|=0`$.*

So for every $`\lambda\neq0`$ the spectral measure of Bourgain's operator (1.0) is carried by the union of a set of dimension 0 and of the Lebesgue null set $`𝒵_\nu`$, which does not depend on the boundary condition. For large $`|\lambda|`$ the set $`𝒵_\nu`$ is small in a stronger sense:

**Theorem 3.2.** *There are absolute constants $`\lambda_0,C`$ such that for $`|\lambda|\ge\lambda_0`$, $`V=\lambda\mu`$ or $`V=\lambda\mu^2`$, every limit measure $`\nu`$ of $`V`$ and every $`\alpha\in(0,1]`$ the set $`𝒵_\nu`$ can be covered by intervals $`I_1,I_2,\dots`$ with
$`\sum_i|I_i|^\alpha\le\frac C\alpha|\lambda|^{-\alpha/2}`$.*

For $`\lambda\mu^2`$, $`\lambda\ne0`$ arbitrary, we can show much more. $`𝒵_\nu`$ has dimension 0, so *every* boundary condition has a zero-dimensional spectral measure, and "almost every $`t`$" in version 1 can be replaced by "every $`t`$ outside a set of dimension 0":

**Theorem 3.3.** *Let $`\lambda\ne0`$, $`V=\lambda\mu^2`$, $`L=L_\nu`$ the Lyapunov exponent of the limit measure $`\nu`$ of $`V`$ (the image of the Mirsky measure under multiplication by $`\lambda`$, Lemma 2.3), and $`𝒵=\{E\inℝ:L(E)=0\}`$.*

*(a) $`\dim𝒵=0`$.*

*(b) For every $`t\inℝ`$, in particular for $`t=0`$, the spectral measure $`\rho_t`$ of $`H_t`$ is carried by a set of Hausdorff dimension 0.*

*(c) There is a set $`𝒯_{\mathrm{exc}}\subsetℝ`$ with $`\dim𝒯_{\mathrm{exc}}=0`$ such that for every $`t\inℝ\setminus𝒯_{\mathrm{exc}}`$ the operator $`H_t`$ has pure point spectrum, and every eigenfunction $`u`$ of $`H_t`$, with eigenvalue $`E`$, decays exactly with the Lyapunov exponent:*
```math
\lim_{n\to\infty}\frac1n\log\bigl(u(n)^2+u(n+1)^2\bigr)^{1/2}=-L(E)<0 .
```

For the eigenfunctions (c) is stronger than Theorem 2.4, where the exceptional set of $`t`$ is only a Lebesgue null set. (The eigenvalues are dense in $`[-2,2]`$, because $`[-2,2]\subset\sigma(H_t)`$ for every $`t`$, see the proof of Theorem 2 in version 1.) For the solution $`\psi_E`$ with $`\psi_E(0)=0`$, $`\psi_E(1)=1`$ the proof gives $`\lim\frac1n\log R_E(n)=L(E)>0`$ for all $`E`$ outside of a set of dimension 0. We do not know whether $`0\in𝒯_{\mathrm{exc}}`$, and we do not know whether $`𝒵`$ is empty. By Theorem 3 of the paper (Proposition 3 for all potentials of Theorem 2) the set $`𝒯_{\mathrm{exc}}`$ is not empty; it even contains a dense $`G_\delta`$ set (see also Corollary 3.15).
For $`V=\lambda\mu`$ the same method shows: *if Chowla's conjecture is true (in the form of Section 2.4), then $`𝒵_\nu`$ is empty for every $`\lambda\ne0`$, and $`\rho_t`$ is carried by a set of capacity 0 for every* $`t`$, in particular for the operator (1.0); and the quantitative form (Ch) of the conjecture in Section 2.4 implies the assertions of (c) for $`\lambda\mu`$ (Proposition 3.12).

### 3.2. Proof of Theorem 3.1

**Lemma 3.4 (Thouless formula for limit measures).** *Let $`\nu`$ be the limit measure of $`V`$ along $`(N_j)`$, $`t\inℝ`$. The normalised eigenvalue counting measures $`\sigma^t_N=\frac1N\sum_{i=1}^N\delta_{E_i}`$ of the restriction $`H_{t,[1,N]}`$ of $`H_t`$ to $`\{1,\dots,N\}`$ converge weakly along $`(N_j)`$ to a probability
measure $`k_\nu`$ on $`[-2-C_0,2+C_0]`$, which does not depend on $`t`$, and $`L_\nu(z)=\int\log|z-x|\,dk_\nu(x)`$ for every $`z\inℂ`$, in particular for every real energy. Here $`L_\nu(z)=\inf_n\frac1n\int\log\|M_w(z)\|d\nu_n(w)`$.*

*Proof* (after [CrS, Theorem 4.2] and its proof). For $`m\ge0`$, $`\int x^md\sigma^t_N=\frac1N\,\mathrm{tr}\,H_{t,[1,N]}^m`$, and $`(H_{t,[1,N]}^m)_{xx}`$ is a fixed polynomial in $`V(x-m),\dots,V(x+m)`$ for $`m+1<x\le N-m`$. So the moments converge along $`(N_j)`$, to limits which do not depend on $`t`$, and the weak convergence follows,
since all $`\sigma_N^t`$ live on a fixed compact interval; $`k_\nu`$ is supported by $`[-2-C_0,2+C_0]`$, as one sees with $`t=0`$.
Let $`z\inℂ`$, $`\mathrm{Im}\,z\ne0`$, and let $`M_n(x,z)`$ be the transfer matrix for the complex energy $`z`$. For an interval $`J\subsetℤ_+`$ let $`D(J)=\det(z-H_J)`$, $`H_J`$ = restriction of $`\Delta+V`$ to $`J`$, $`D(\emptyset)=1`$. The entries of $`M_n(x,z)`$ are, up to signs,
$`D(J)`$, $`J=[x+1,x+n]`$, the two determinants $`D(J')`$ where $`J'`$ is $`J`$ without one of its end points, and $`D(J'')`$ where $`J''`$ is $`J`$ without both end points (0 if $`n=1`$). The ratios $`D(J')/D(J)`$, $`D(J'')/D(J)`$ are entries, respectively a $`2\times2`$ minor, of $`(z-H_J)^{-1}`$, so they are $`O_z(1)`$, and
$`\log\|M_n(x,z)\|=\log|D(J)|+O_z(1)`$ uniformly in $`x,n`$. If an interval $`J`$ is the disjoint union of two intervals $`J_1,J_2`$, then $`z-H_J`$ and $`z-H_{J_1}\oplus H_{J_2}`$ differ by an operator of rank 2 and norm 1, and both have inverses of norm $`\le1/|\mathrm{Im}\,z|`$; so
$`\log|D(J)|=\log|D(J_1)|+\log|D(J_2)|+O_z(1)`$. Also $`\log|D(J)|=O_z(|J|)`$. Cutting $`[1,N]`$ into blocks of length $`n`$ (and at most two shorter blocks at the ends) and averaging over the $`n`$ positions of the blocks we get
```math
\frac1N\log|D([1,N])|=\frac1{nN}\sum_{0\le x\le N-n}\log\|M_n(x,z)\|+O_z\Bigl(\frac1n\Bigr)+O_z\Bigl(\frac nN\Bigr).
```
Let $`N=N_j\to\infty`$ and then $`n\to\infty`$: $`\int\log|z-x|dk_\nu(x)=L_\nu(z)`$ for $`\mathrm{Im}\,z\ne0`$. The left side is a subharmonic function of $`z\inℂ`$, and so is $`L_\nu`$, as the limit of the decreasing sequence of
the subharmonic functions $`2^{-k}\int\log\|M_w(z)\|d\nu_{2^k}(w)`$, which are $`\ge0`$ because $`|\det M_w(z)|=1`$. Subharmonic functions which are equal almost everywhere in $`ℂ`$ are equal everywhere. $`\square`$

*Proof of Theorem 3.1(a)* (this is Simon's argument, [Si, p. 40]; he considers ergodic families and full sequences and remarks that only the convergence of the counting measures is used; for one half-line Jacobi matrix and a sequence $`(N_j)`$ see [PR, Proposition 4.1 and Theorem 4.2]). $`\varphi_t(N+1,E)=\det(E-H_{t,[1,N]})`$, so $`\frac1N\log|\varphi_t(N+1,E)|=\int\log|E-x|d\sigma_N^t(x)`$. By the upper envelope theorem
[Si, Theorem A.7] and Lemma 3.4 there is a Borel set $`Q_t`$ of capacity 0 with
```math
\limsup_{j\to\infty}\frac1{N_j}\log|\varphi_t(N_j+1,E)|=\int\log|E-x|dk_\nu(x)=L_\nu(E)\qquad\text{for all }E\notin Q_t.
```
On the other hand $`\sup_n|\varphi_t(n,E)|/n<\infty`$ for $`\rho_t`$-almost every $`E`$ (version 1, proof of Lemma 8). So $`\rho_t`$-almost every $`E\notin Q_t`$ has $`L_\nu(E)\le0`$, i.e. $`E\in𝒵_\nu`$. A Borel set of positive dimension contains, by Frostman's lemma, a compact set which carries a measure $`\tau\neq0`$ with
$`\tau([x-r,x+r])\le r^\alpha`$ for some $`\alpha>0`$; this measure has finite logarithmic energy, so the capacity of the set is positive. Hence $`\dim Q_t=0`$. $`\square`$

*Proof of Theorem 3.1(b)* (as in remark (ii) in Section 6 of the paper). Let $`I\subsetℝ\setminus\{-2,2\}`$ be a compact interval and $`\varepsilon>0`$. By Theorem 2.1(a) there is $`c_1>0`$ with $`|\{E\in I:\log R_E(N)<c_1N\}|\le\varepsilon`$ for all large $`N`$. Step 1 of the proof of Theorem 2.2, for the sequence $`(N_j)`$, gives
$`\limsup_j\frac1{N_j}\log R_E(N_j)\le L_\nu(E)`$ for every $`E`$ (it uses only the weak convergence, and the continuity of $`w\mapsto\log\|M_w(E)\|`$). So every $`E\in I`$ with $`L_\nu(E)=0`$ lies in $`\{E\in I:\log R_E(N_j)<c_1N_j\}`$ for all large $`j`$, and $`|𝒵_\nu\cap I|\le\varepsilon`$ by Fatou's lemma. $`\square`$

### 3.3. A covering lemma, and the proof of Theorem 3.2

The following lemma is an estimate of Cartan type for logarithmic potentials (the classical argument with "normal points").

**Lemma 3.5 (heavy points).** *Let $`\sigma`$ be a probability measure on $`ℝ`$, $`r>0`$, $`s>0`$, $`\alpha\in(0,1]`$. The set of all $`E\inℝ`$ with $`\int\log^+\frac r{|E-x|}\,d\sigma(x)\ge s`$ can be covered by intervals $`I_i`$ with $`\sum_i|I_i|^\alpha\le\dfrac{10\,r^\alpha}{\alpha s}`$.*

*Proof.* We have $`\int\log^+\frac r{|E-x|}d\sigma(x)=\int_0^r\sigma([E-\rho,E+\rho])\frac{d\rho}\rho`$. If $`\sigma([E-\rho,E+\rho])<\alpha s(\rho/r)^\alpha`$ for all $`\rho\in(0,r)`$, this is $`<s`$. So for each $`E`$ of the set there is $`\rho_E\in(0,r)`$ with $`\sigma([E-\rho_E,E+\rho_E])\ge\alpha s(\rho_E/r)^\alpha`$. By Vitali's
covering lemma there are countably many disjoint intervals $`[E_i-\rho_i,E_i+\rho_i]`$ among these whose 5-fold enlargements cover the set, and $`\sum_i(10\rho_i)^\alpha\le10\frac{r^\alpha}{\alpha s}\sum_i\sigma([E_i-\rho_i,E_i+\rho_i])\le\frac{10r^\alpha}{\alpha s}`$. $`\square`$

*Proof of Theorem 3.2.* Let $`\ell=|\lambda|`$ be large and $`a=6/\pi^2=0.6079\dots`$. $`H_{[1,N]}`$ is the sum of $`V`$ and of $`\Delta_{[1,N]}`$, $`\|\Delta_{[1,N]}\|\le2`$, and $`V`$ takes the value 0 at the non-squarefree integers and values $`\pm\ell`$ at the squarefree ones. By Weyl's inequalities all eigenvalues of $`H_{[1,N]}`$ lie in the
three intervals $`J_0=[-2,2]`$, $`J_\pm=\pm\ell+[-2,2]`$, and their numbers in these intervals are the numbers of $`n\le N`$ with $`V(n)=0`$, respectively $`V(n)=\pm\ell`$. So $`k_\nu`$ is carried by $`J_0\cup J_+\cup J_-`$, $`k_\nu(J_0)=1-a`$, $`k_\nu(J_+\cup J_-)=a`$. If the distance of $`E`$ to all three intervals is $`>1`$, then
$`\log|E-x|>0`$ on the support of $`k_\nu`$ and $`L_\nu(E)>0`$. Let $`E\in𝒵_\nu`$. Then the distance of $`E`$ to one of the three intervals, $`J`$ say, is at most 1; $`q:=k_\nu(J)\le\max(a,1-a)=a`$, and the distance of $`E`$ to the other two intervals is at least $`\ell-5`$. With $`r=\ell^{-1/2}`$ and
$`\log|E-x|\ge\log r-\log^+\frac r{|E-x|}`$ we get
```math
0=L_\nu(E)\ \ge\ (1-q)\log(\ell-5)-\frac q2\log\ell-\int\log^+\frac r{|E-x|}\,dk_\nu(x).
```
Since $`1-q-\frac q2\ge1-\frac32a>0.08`$, the integral on the right is $`\ge0.08\log\ell\ge0.08`$ for $`\ell\ge\lambda_0`$, and Lemma 3.5 gives the assertion. $`\square`$

### 3.4. Energies with Lyapunov exponent 0; proof of Theorem 3.3(a)

For a limit measure $`\nu`$ let $`\ell_n(z)=\int\log\|M_w(z)\|d\nu_n(w)`$, $`z\inℂ`$, so that $`L_\nu(z)=\lim\frac1n\ell_n(z)=\inf_n\frac1n\ell_n(z)`$.

**Proposition 3.6.** *Let $`V`$ be bounded and let $`\nu`$ be a limit measure of $`V`$.*

*(a) Let $`\alpha\in(0,1]`$. For all $`E\inℝ`$ with $`L_\nu(E)=0`$ outside of a set of $`ℋ^\alpha`$-measure 0 there is a constant $`C_E`$ with $`\ell_n(E)\le C_E+\frac5\alpha\log n`$ for all $`n\ge1`$.*

*(b) The set of all $`E\inℝ`$ with $`L_\nu(E)=0`$ and $`\limsup_{n\to\infty}\ell_n(E)/\log n=\infty`$ has Hausdorff dimension 0.*

*Proof.* (b) follows from (a). For (a) we first show
```math
L_\nu(E+ir)\ \ge\ \frac1n\Bigl(\ell_n(E)-5\log\frac2r\Bigr)\qquad\text{for all }E\inℝ,\ 0< r\le1,\ n\ge1. \qquad(E3)
```
Let $`z=E+ir`$. For a word $`w=(w_1,\dots,w_n)`$ let $`H_w`$ be the $`n\times n`$ Jacobi matrix with the diagonal $`w`$ and off-diagonal entries 1, and $`D_w(z)=\det(z-H_w)`$ ($`=1`$ for the empty word). Up to signs the entries of $`M_w(z)`$ are $`D_w(z)`$ and the determinants $`D_{w'}(z)`$, where $`w'`$ is $`w`$ without the first letter,
without the last letter, or without both (the last entry is 0 if $`n=1`$). Each of these determinants is a product $`\prod_i(z-x_i)`$ with real $`x_i`$, so its modulus at $`z=E+ir`$ is not smaller than at $`E`$. With the Hilbert-Schmidt norm we get
$`\|M_w(z)\|\ge2^{-1/2}\|M_w(z)\|_{HS}\ge2^{-1/2}\|M_w(E)\|`$. The quotients $`D_{w'}(z)/D_w(z)`$ are two entries and a $`2\times2`$ minor of $`(z-H_w)^{-1}`$, a matrix of norm $`\le\frac1r`$; so
```math
|D_w(z)|\ \le\ \|M_w(z)\|\ \le\ |D_w(z)|\,(1+2r^{-2}+4r^{-4})^{1/2}\ \le\ 3r^{-2}|D_w(z)|.
```
If $`w`$ is the concatenation of $`w^1`$ and $`w^2`$, then $`H_w=H_{w^1}\oplus H_{w^2}+K`$, where $`K`$ exchanges two basis vectors and annihilates the others, and $`D_{w^1}(z)D_{w^2}(z)/D_w(z)=\det\bigl(1+(z-H_w)^{-1}K\bigr)=(1+g_{12})(1+g_{21})-g_{11}g_{22}`$ with four entries $`g_{ij}`$ of $`(z-H_w)^{-1}`$; so
$`|D_w(z)|\ge\frac{r^2}5|D_{w^1}(z)||D_{w^2}(z)|`$. Let $`f_n=\int\log|D_w(z)|d\nu_n(w)`$. Then $`0\le\ell_n(z)-f_n\le\log(3r^{-2})`$, and by the shift invariance of $`\nu`$ $`f_{n+m}\ge f_n+f_m-\log(5r^{-2})`$. Hence
```math
L_\nu(z)=\lim_{m\to\infty}\frac{f_m}m\ \ge\ \frac{f_n-\log(5r^{-2})}n\ \ge\ \frac{\ell_n(z)-\log(15r^{-4})}n\ \ge\ \frac{\ell_n(E)-\log(22r^{-4})}n.
```
This implies (E3).

Let $`S_\alpha`$ be the set of all $`E\inℝ`$ for which $`k_\nu([E-\rho,E+\rho])\rho^{-\alpha}`$, $`0<\rho\le1`$, is unbounded. For every $`K>0`$ each $`E\in S_\alpha`$ has a $`\rho_E\in(0,1]`$ with $`k_\nu([E-\rho_E,E+\rho_E])\ge K\rho_E^\alpha`$, and Vitali's covering lemma gives, as in the proof of Lemma 3.5, a covering of $`S_\alpha`$ by intervals with
$`\sum|I_i|^\alpha\le\frac{10}K`$. So $`ℋ^\alpha(S_\alpha)=0`$. Let $`L_\nu(E)=0`$ and $`E\notin S_\alpha`$. There is $`K_E\ge1`$ with $`k_\nu([E-\rho,E+\rho])\le K_E\rho^\alpha`$ for all $`\rho>0`$. By Lemma 3.4
```math
L_\nu(E+ir)=L_\nu(E+ir)-L_\nu(E)=\frac12\int\log\Bigl(1+\frac{r^2}{(E-x)^2}\Bigr)dk_\nu(x)=\int_0^\infty k_\nu([E-\rho,E+\rho])\,\frac{r^2}{\rho(\rho^2+r^2)}\,d\rho\ \le\ K_Er^\alpha\int_0^\infty\frac{u^{\alpha-1}}{1+u^2}\,du\ \le\ \frac{2K_E}\alpha r^\alpha .
```
With $`r=n^{-1/\alpha}`$ (E3) gives $`\ell_n(E)\le nL_\nu(E+ir)+5\log\frac2r\le\frac{2K_E}\alpha+5\log2+\frac5\alpha\log n`$. $`\square`$

So the energies with $`L_\nu(E)=0`$ for which the transfer matrices grow, in the mean, faster than every power of the length form a set of dimension 0. For $`\mu^2`$ such a growth can be proved for *every* energy. The reason is that the squares of the primes $`p\approx\sqrt n`$ produce about $`\sqrt n/\log n`$ zeros at independent random places of a random window of length $`n`$.
The tool is the unitary representation of $`SL(2,ℝ)`$ on $`L^2`$ of the projective line. This method is known for products of independent random matrices: it is due to Virtser (see [Go, Section 4.2]); for matrices which need not be identically distributed see Goldsheid [Go, Section 4], for quantitative bounds Shubin, Vakilian and Wolff [SVW, Theorem 4.5].

**Lemma 3.7 (a spectral gap).** *Let $`\sigma`$ be the rotation invariant probability measure on the projective line $`P^1`$ of $`ℝ^2`$, and for $`g\in SL(2,ℝ)`$, $`f\in L^2(P^1,\sigma)`$ let $`(\pi(g)f)([v])=|g^{-1}v|^{-1}f([g^{-1}v])`$, $`|v|=1`$. The operators $`\pi(g)`$ are unitary, $`\pi(gh)=\pi(g)\pi(h)`$, and
$`\Xi(g):=\langle\pi(g)1,1\rangle\ge\|g\|^{-1}`$. For $`\lambda\ne0`$ and*
```math
N=\begin{pmatrix}1&0\\-\lambda&1\end{pmatrix},\qquad N'=\begin{pmatrix}1&\lambda\\0&1\end{pmatrix}
```
*there is $`\kappa=\kappa(\lambda)>0`$ with $`\|1+\pi(N)+\pi(N')\|\le3(1-\kappa)`$.* (In Section 3.4 the letters $`N,N'`$ denote these matrices, not lengths.)

*Proof.* The map $`[v]\mapsto[g^{-1}v]`$ has the derivative $`|g^{-1}v|^{-2}`$ with respect to the angle; this gives unitarity, and the product rule is immediate. $`\Xi(g)=\int|g^{-1}v|^{-1}d\sigma\ge\|g^{-1}\|^{-1}=\|g\|^{-1}`$. Suppose that the last assertion is false. Then there are unit vectors $`f_k`$ with
$`\|f_k+\pi(N)f_k+\pi(N')f_k\|\to3`$. As $`\|a+b+c\|^2=9-\|a-b\|^2-\|b-c\|^2-\|c-a\|^2`$ for unit vectors, $`\|\pi(N)f_k-f_k\|\to0`$ and $`\|\pi(N')f_k-f_k\|\to0`$. Let $`m`$ be a weak limit of a subsequence of the probability measures $`|f_k|^2d\sigma`$. The image of $`|f_k|^2d\sigma`$ under $`g`$ is $`|\pi(g)f_k|^2d\sigma`$, and
$`\int\bigl||\pi(g)f_k|^2-|f_k|^2\bigr|d\sigma\le2\|\pi(g)f_k-f_k\|`$. So $`m`$ is invariant under $`N`$ and under $`N'`$. Let $`e_1,e_2`$ be the standard basis. For every $`x\in P^1`$ we have $`N^jx\to[e_2]`$ and $`N'^jx\to[e_1]`$ as $`j\to\infty`$. So $`m=\delta_{[e_2]}`$ and $`m=\delta_{[e_1]}`$, a contradiction. $`\square`$

**Proposition 3.8 (growth for every energy).** *Let $`\lambda\ne0`$ and let $`\nu`$ be the measure of Lemma 2.3 for $`V=\lambda\mu^2`$. There are $`c=c(\lambda)>0`$ and an absolute constant $`n_0`$ such that*
```math
\ell_n(E)\ \ge\ c\,\frac{\sqrt n}{\log n}\qquad\text{for all }n\ge n_0\text{ and all }E\inℝ.
```

*Proof.* *The random model.* Let $`\xi_p`$, $`p`$ prime, be independent random variables, $`\xi_p`$ uniformly distributed on $`ℤ/p^2ℤ`$. Let $`\eta(j)=0`$ if $`j\equiv\xi_p`$ mod $`p^2`$ for at least one $`p`$ ("$`p`$ causes a zero at $`j`$"), and $`\eta(j)=1`$ otherwise. By the Chinese remainder theorem and the proof of Lemma 2.3 (where
$`P^y_n`$ is the law of the words if only the primes $`p\le y`$ are used) $`\nu`$ is the law of $`(\lambda\eta(j))_{j\ge1}`$. Let $`E\inℝ`$,
```math
A(v)=\begin{pmatrix}E-v&-1\\1&0\end{pmatrix},\qquad M_n=A(\lambda\eta(n))\cdots A(\lambda\eta(1)),\qquad \ell_n(E)=𝔼\log\|M_n\|.
```

*Chosen primes.* Let $`𝒫`$ be the set of the primes $`p`$ with $`\sqrt n<p\le2\sqrt n`$, $`H=\#𝒫`$, $`G=\lfloor H/8\rfloor`$, $`b=\lfloor n/G\rfloor`$, and let $`B_1,\dots,B_G`$ be consecutive disjoint intervals of length $`b`$ in $`[1,n]`$. By Chebyshev's theorem $`G\ge c_1\sqrt n/\log n`$; and $`b\ge\frac n{2G}\ge\frac{4n}H\ge2\sqrt n`$.
Here and below $`n\ge n_0`$, where $`n_0`$ is so large that $`H\ge8`$ and $`b\ge40`$; then also $`2\notin𝒫`$.
For $`p\in𝒫`$ let $`X_p\in\{1,\dots,p^2\}`$ be the representative of $`\xi_p`$. As $`n<p^2\le4n`$, $`p`$ causes at most one zero in $`[1,n]`$, namely at $`X_p`$, if $`X_p\le n`$. Let $`\beta(p)=i`$ if $`X_p\in B_i`$, and $`\beta(p)=\infty`$ if $`X_p`$ is in none of the $`B_i`$. We call $`i`$ *occupied* if $`\beta(p)=i`$ for at least one $`p\in𝒫`$; then let $`p(i)`$ be the smallest such $`p`$ and
$`Y_i=X_{p(i)}`$. Let $`𝒢`$ be the $`\sigma`$-algebra generated by all $`\xi_p`$, $`p\notin𝒫`$, all $`\beta(p)`$, $`p\in𝒫`$, and all those $`X_p`$, $`p\in𝒫`$, for which $`p`$ is not one of the chosen primes $`p(i)`$. Conditionally on $`𝒢`$ *the $`Y_i`$, $`i`$ occupied, are independent, and $`Y_i`$ is uniformly distributed on* $`B_i`$. Let $`\eta^\circ(j)`$, $`1\le j\le n`$, be defined as $`\eta(j)`$, but
without the zeros caused by the chosen primes $`p(i)`$. Then $`\eta^\circ`$ is $`𝒢`$-measurable, and $`\eta(j)=\eta^\circ(j)`$ for $`j\in[1,n]`$, except that $`\eta(Y_i)=0`$ for all occupied $`i`$.

*One interval.* Let $`i`$ be occupied, let $`M(i)`$ be the product of the matrices $`A(\lambda\eta(j))`$, $`j\in B_i`$, in the order of $`M_n`$, and for $`Y\in B_i`$ let $`M(i,Y)`$ be the product which one gets if $`\eta(j)`$ is replaced by $`\eta^\circ(j)`$ for $`j\ne Y`$ and by 0 for $`j=Y`$. So $`M(i)=M(i,Y_i)`$, and the $`M(i,Y)`$ are $`𝒢`$-measurable.
Suppose that $`j-1,j,j+1\in B_i`$, $`\eta^\circ(j-1)=0`$, $`\eta^\circ(j)=\eta^\circ(j+1)=1`$. Let $`P`$ be the product of the matrices $`A(\lambda\eta^\circ(l))`$, $`l\in B_i`$, $`l\le j-1`$, and $`Q`$ the product of those with $`l\ge j+2`$. Then
```math
M(i,j-1)=QA(\lambda)A(\lambda)P,\qquad M(i,j)=QA(\lambda)A(0)P,\qquad M(i,j+1)=QA(0)A(\lambda)P.
```
For every $`E`$ we have $`A(0)=N'A(\lambda)=A(\lambda)N`$. So the second product is $`QA(\lambda)\,N'\,A(\lambda)P`$, the third one is $`QA(\lambda)\,N\,A(\lambda)P`$, and by Lemma 3.7
```math
\|\pi(M(i,j-1))+\pi(M(i,j))+\pi(M(i,j+1))\|=\|\pi(QA(\lambda))\,(1+\pi(N')+\pi(N))\,\pi(A(\lambda)P)\|\le3(1-\kappa),
```
*whatever $`E`$ and the other values of $`\eta^\circ`$ are.* We call such a triple $`j-1,j,j+1`$ *good* if in addition $`j\equiv\xi_2+1`$ mod 4; note that then $`\eta^\circ(j-1)=0`$ is automatically true, because $`2\notin𝒫`$ causes a zero at $`j-1`$. Good triples are pairwise disjoint. We call $`i`$ good if $`B_i`$ contains at least $`b/50`$ good triples; this depends only on
$`\eta^\circ`$ and $`\xi_2`$, so it is $`𝒢`$-measurable. For every $`i`$ which is occupied and good we get
```math
\bigl\|𝔼(\pi(M(i))\,|\,𝒢)\bigr\|=\Bigl\|\frac1b\sum_{Y\in B_i}\pi(M(i,Y))\Bigr\|\le1-\frac{3\kappa}{50}.
```

*Conclusion.* Let $`S_n`$ be the number of the $`i`$ which are occupied and good. By the conditional independence $`𝔼(\pi(M_n)|𝒢)`$ is a product of unitary operators and of the operators $`𝔼(\pi(M(i))|𝒢)`$, $`i`$ occupied. So $`𝔼(\Xi(M_n)|𝒢)\le(1-\frac{3\kappa}{50})^{S_n}\le e^{-\kappa S_n/20}`$, and by $`\|M_n\|^{-1}\le\Xi(M_n)`$ and Jensen's inequality
```math
𝔼(\log\|M_n\|\,|\,𝒢)\ge𝔼(-\log\Xi(M_n)\,|\,𝒢)\ge-\log𝔼(\Xi(M_n)\,|\,𝒢)\ge\tfrac\kappa{20}S_n,\qquad \ell_n(E)\ge\tfrac\kappa{20}\,𝔼S_n.
```
Finally we show $`𝔼S_n\ge0.17\,G`$. First, $`i`$ is occupied with the probability $`1-\prod_{p\in𝒫}(1-\frac b{p^2})\ge1-\exp(-\frac{Hb}{4n})\ge1-e^{-1}>0.63`$. Secondly, given $`\xi_2`$, for $`j\equiv\xi_2+1`$ mod 4 the probability of $`\eta(j)=\eta(j+1)=1`$ is at least $`1-2\sum_{p\ge3}p^{-2}>0.59`$, because $`\sum_pp^{-2}<0.453`$;
and $`\eta^\circ\ge\eta`$. So among the triples $`j-1,j,j+1\in B_i`$ with $`j\equiv\xi_2+1`$ mod 4, whose number is at least $`\frac b4-2`$, the expected proportion of good ones is $`>0.59`$, and the proportion is $`\ge0.1`$ with a probability of at least $`(0.59-0.1)/0.9>0.54`$. As $`0.1(\frac b4-2)\ge\frac b{50}`$ for $`b\ge40`$, $`i`$ is good with a probability $`>0.54`$.
So $`i`$ is occupied and good with a probability of at least $`0.63+0.54-1=0.17`$. $`\square`$

*Proof of Theorem 3.3(a).* By Lemma 2.3 $`\nu`$ is the only limit measure of $`V=\lambda\mu^2`$. By Proposition 3.8 $`\ell_n(E)/\log n\to\infty`$ for every $`E\inℝ`$, and Proposition 3.6(b) gives $`\dim𝒵=0`$. $`\square`$

### 3.5. Proof of Theorem 3.3(b), (c)

**Lemma 3.9 (small sets of energies and small sets of boundary conditions).** *Let $`V`$ be bounded, $`\beta\in(0,1]`$, and let $`A\subsetℝ`$ be a Borel set with $`ℋ^\beta(A)=0`$. Then $`ℋ^\beta(\{t\inℝ:\rho_t(A)>0\})=0`$.*

(For $`\beta=1`$ this follows from the spectral averaging formula used in version 1. The proof is that of [DJLS, Theorem 5.2], see Lemmas 5.3 and 5.4 there; in that theorem it is shown that the set of $`t`$ for which $`H_t`$ has some continuous spectrum has at most the dimension of $`\{E:\int(x-E)^{-2}d\rho_0(x)=\infty\}`$, if $`\rho_0`$ is singular.)

*Proof.* For a continuous function $`f`$ with compact support $`\int fd\rho_t`$ is continuous in $`t`$; hence $`t\mapsto\rho_t(A)`$ is a Borel function, and $`S=\{t:\rho_t(A)>0\}`$ is a Borel set. Suppose $`ℋ^\beta(S)>0`$. By Frostman's lemma there is a measure $`\tau\ne0`$ on a compact subset of $`S`$ with
$`\tau([s-r,s+r])\le r^\beta`$ for all $`s\inℝ`$, $`r>0`$. We claim that
```math
\int\rho_t([E-\varepsilon,E+\varepsilon])\,d\tau(t)\le10\,\varepsilon^\beta\qquad\text{for all }E\inℝ,\ \varepsilon>0. \qquad(E4)
```
Then $`\int\rho_t(A)d\tau(t)\le10\sum_i|I_i|^\beta`$ for every covering of $`A`$ by compact intervals $`I_i`$ of positive length, so $`\int\rho_t(A)d\tau(t)=0`$, in contradiction to $`\rho_t(A)>0`$ on $`S`$.
To prove (E4) let $`F_t(z)=\int\frac{d\rho_t(x)}{x-z}=\langle\delta_1,(H_t-z)^{-1}\delta_1\rangle`$ and $`z=E+i\varepsilon`$. By the resolvent equation $`F_t=F_0/(1+tF_0)=1/(t+1/F_0)`$, and by the Schur complement formula $`-1/F_0(z)=z-V(1)+\langle\delta_2,(H^{(1)}-z)^{-1}\delta_2\rangle`$, where $`H^{(1)}`$ is the restriction of
$`\Delta+V`$ to $`\{2,3,\dots\}`$. So $`-1/F_0(z)=p+iq`$ with $`q\ge\varepsilon`$, and $`\mathrm{Im}\,F_t(z)=q/((t-p)^2+q^2)`$. As $`\varepsilon/((x-E)^2+\varepsilon^2)\ge1/(2\varepsilon)`$ for $`|x-E|\le\varepsilon`$, $`\rho_t([E-\varepsilon,E+\varepsilon])\le2\varepsilon\,\mathrm{Im}\,F_t(z)`$. Finally
```math
\int\frac{q\,d\tau(t)}{(t-p)^2+q^2}\le\frac{\tau([p-q,p+q])}q+\sum_{j\ge0}\frac{\tau([p-2^{j+1}q,p+2^{j+1}q])}{4^jq}\le q^{\beta-1}\Bigl(1+\sum_{j\ge0}2^{j+1}4^{-j}\Bigr)=5q^{\beta-1}\le5\varepsilon^{\beta-1}. \qquad\square
```

The next lemma is known (it is the deterministic part of the proof of Oseledec's theorem; for the first assertion see Last and Simon [LS99, Theorem 8.3]); we include the short proof.

**Lemma 3.10.** *Let $`A_n\in SL(2,ℝ)`$, $`\sup_n\|A_n\|<\infty`$, $`M_n=A_n\cdots A_1`$, and suppose that $`\lim\frac1n\log\|M_n\|=\Lambda>0`$. There is a unit vector $`s`$ with $`\lim\frac1n\log|M_ns|=-\Lambda`$, and $`\lim\frac1n\log|M_nv|=\Lambda`$ for every $`v\inℝ^2`$ which is not a multiple of $`s`$.*

*Proof.* Let $`\varkappa=\sup\|A_n\|\ge1`$ and let $`n`$ be so large that $`\|M_n\|>1`$. There are orthonormal vectors $`s_n,s_n'`$ with orthogonal images $`M_ns_n,M_ns_n'`$, $`|M_ns_n|=\|M_n\|^{-1}`$, $`|M_ns_n'|=\|M_n\|`$. Write $`s_n=as_{n+1}+bs_{n+1}'`$. Then $`|b|\,\|M_{n+1}\|\le|M_{n+1}s_n|\le\varkappa\|M_n\|^{-1}`$, and $`\|M_{n+1}\|\ge\|M_n\|/\varkappa`$; so $`|b|\le\varkappa^2\|M_n\|^{-2}`$.
With a suitable choice of the signs of the $`s_n`$, $`|s_n-s_{n+1}|\le2\varkappa^2\|M_n\|^{-2}`$. Let $`0<\varepsilon<\Lambda`$. As $`e^{(\Lambda-\varepsilon)n}\le\|M_n\|\le e^{(\Lambda+\varepsilon)n}`$ for large $`n`$, the limit $`s=\lim s_n`$ exists, $`|s-s_n|\le C_\varepsilon e^{-2(\Lambda-\varepsilon)n}`$, and
$`|M_ns|\le|M_ns_n|+\|M_n\||s-s_n|\le C_\varepsilon'e^{-(\Lambda-3\varepsilon)n}`$. On the other hand $`|M_ns|\ge\|M_n\|^{-1}\ge e^{-(\Lambda+\varepsilon)n}`$. This is the first assertion. If $`v`$ is not a multiple of $`s`$, then $`0\ne\det(v,s)=\det(M_nv,M_ns)`$, so $`|M_nv|\ge|\det(v,s)|/|M_ns|`$, and $`|M_nv|\le\|M_n\||v|`$. $`\square`$

**Lemma 3.11 (exact growth outside of a set of dimension 0).** *Let $`V`$ have finitely many values, and let $`\nu`$ be a shift-invariant measure with the following property, which is (F) with a rate:*

**(F')** *for every $`C>0`$: $`\ \log\log N\cdot d_{TV}(P_{N,n},\nu_n)\to0`$ as $`N\to\infty`$, with $`n=\lceil C\log\log N\rceil`$.*

*(By Lemma 2.3 this is true for $`V=\lambda\mu^2`$.) Then*
```math
\lim_{n\to\infty}\frac1n\log\|M_n(0,E)\|=L_\nu(E)
```
*for all $`E\inℝ`$ outside of a set of Hausdorff dimension 0.*

*Proof.* $`\nu`$ is the only limit measure of $`V`$. For every $`E`$ we have $`\limsup\frac1N\log\|M_N(0,E)\|\le L_\nu(E)`$ by Step 1 of the proof of Theorem 2.2. For the lower bound let $`\sigma_N=\sigma_N^0`$ and $`k_\nu`$ be as in Lemma 3.4 ($`t=0`$).

*Step 1 (discrepancy).* We show that
```math
D_N\log\log N\to0\quad(N\to\infty),\qquad D_N:=\sup_J|\sigma_N(J)-k_\nu(J)|, \qquad(E5)
```
where $`J`$ runs through all intervals. For a word $`w`$ of length $`n`$ let $`c_w(J)\in[0,n]`$ be the number of eigenvalues in $`J`$ of the $`n\times n`$ Jacobi matrix $`H_w`$ with the diagonal $`w`$ and off-diagonal entries 1. Let $`1\le n\le N`$, $`0\le s<n`$, and cut $`\{1,\dots,N\}`$ into the intervals $`[s+jn+1,s+(j+1)n]`$, $`j\ge0`$, and at most two shorter intervals at the ends. The direct sum of the
restrictions of $`\Delta+V`$ to these intervals differs from $`H_{[1,N]}`$ by an operator of rank $`\le2(\frac Nn+1)`$, so by Weyl's inequalities the numbers of eigenvalues in $`J`$ differ by at most $`4(\frac Nn+1)`$; the shorter intervals contribute at most $`2n`$ eigenvalues. The average over $`s`$ gives
```math
\Bigl|\sigma_N(J)-\frac1n\int c_w(J)\,dP_{N,n}(w)\Bigr|\le\frac4n+\frac{7n}N .
```
Since $`0\le c_w(J)/n\le1`$, we can replace $`P_{N,n}`$ by $`\nu_n`$ with an additional error $`d_{TV}(P_{N,n},\nu_n)`$. For fixed $`n`$ and $`N\to\infty`$ we get $`|k_\nu(J)-\frac1n\int c_w(J)d\nu_n|\le\frac4n`$, because $`\sigma_N(J)\to k_\nu(J)`$: $`k_\nu`$ has no atoms, since $`\int\log|E-x|dk_\nu(x)=L_\nu(E)>-\infty`$ for every $`E\inℝ`$. Together
```math
D_N\le\frac8n+\frac{7n}N+d_{TV}(P_{N,n},\nu_n)\qquad(1\le n\le N).
```
(Up to the constants this is a special case of a theorem of Lenz, Müller and Veselić [LMV, Theorem 2]. For $`\lambda\mu^2`$ a similar estimate, for the Wasserstein distance of $`\sigma_N`$ and $`k_\nu`$, is (9.2) of the paper.) With $`n=\lceil C\log\log N\rceil`$ and (F') we get $`\limsup D_N\log\log N\le\frac8C`$. As $`C`$ is arbitrary, (E5) follows.

*Step 2 (lower bound).* Let $`I`$ be a compact interval and $`R\ge1`$ such that $`|E-x|\le R`$ for $`E\in I`$, $`|x|\le2+\sup|V|`$. For $`E\in I`$ and $`0<r<R`$, by $`\log|E-x|=\log R-\int_{|E-x|}^R\frac{d\rho}\rho`$,
```math
\int\log|E-x|d\sigma_N-\int\log|E-x|dk_\nu=\int_0^R(k_\nu-\sigma_N)([E-\rho,E+\rho])\frac{d\rho}\rho\ \ge\ -D_N\log\frac Rr-\int\log^+\frac r{|E-x|}\,d\sigma_N(x).
```
As $`\|M_N(0,E)\|\ge|\psi_E(N+1)|=|\det(E-H_{[1,N]})|`$, Lemma 3.4 gives
```math
\frac1N\log\|M_N(0,E)\|\ \ge\ L_\nu(E)-D_N\log\frac Rr-\int\log^+\frac r{|E-x|}\,d\sigma_N(x)\qquad(E\in I,\ 0< r< R).
```
Let $`\varepsilon,\alpha\in(0,1]`$, $`r_N=(\log N)^{-2/\alpha}`$, $`N_k=\lceil(1+\varepsilon)^k\rceil`$. By (E5) $`D_N\log\frac R{r_N}=D_N(\log R+\frac2\alpha\log\log N)\to0`$. By Lemma 3.5 the set of $`E\in I`$ for which the last integral with $`N=N_k`$, $`r=r_{N_k}`$ is $`\ge\varepsilon`$ can be covered by intervals with $`\sum|I_i|^\alpha\le\frac{10}{\alpha\varepsilon}(\log N_k)^{-2}`$.
The sum over $`k`$ converges. So for all $`E\in I`$ outside of a set of $`ℋ^\alpha`$-measure 0 we have $`\frac1{N_k}\log\|M_{N_k}(0,E)\|\ge L_\nu(E)-2\varepsilon`$ for all large $`k`$. For $`N_k\le n<N_{k+1}`$ we have $`n-N_k\le2\varepsilon N_k`$ ($`k`$ large) and
$`\log\|M_n(0,E)\|\ge\log\|M_{N_k}(0,E)\|-(n-N_k)\log M_E`$; so $`\liminf\frac1n\log\|M_n(0,E)\|\ge\frac{L_\nu(E)}{1+2\varepsilon}-(2+2\log M_E)\varepsilon`$. Let $`\varepsilon`$ run through $`1,\frac12,\frac13,\dots`$ and $`I`$ through a sequence of intervals with union $`ℝ`$: for every $`\alpha\in(0,1]`$ the set of all $`E`$ with $`\liminf\frac1n\log\|M_n(0,E)\|<L_\nu(E)`$ has $`ℋ^\alpha`$-measure 0. $`\square`$

*Proof of Theorem 3.3(b), (c).* Let $`𝒳`$ be the set of all $`E\inℝ`$ for which $`\lim\frac1n\log\|M_n(0,E)\|=L(E)>0`$ is *not* true. $`𝒳`$ is a Borel set, because $`\|M_n(0,E)\|`$ is continuous in $`E`$ and $`L`$ is an infimum of continuous functions; $`𝒳`$ does not depend on $`t`$; and $`\dim𝒳=0`$ by (a) and Lemma 3.11.
By Lemma 3.10 every $`E\notin𝒳`$ has the following property:

(D) *(2.1) has a solution $`u_E\not\equiv0`$ with $`\lim\frac1n\log(u_E(n)^2+u_E(n+1)^2)^{1/2}=-L(E)<0`$, and $`\lim\frac1n\log(u(n)^2+u(n+1)^2)^{1/2}=L(E)`$ for all solutions $`u`$ which are not multiples of $`u_E`$.*

Let $`t\inℝ`$. For $`\rho_t`$-almost every $`E`$ we have $`\sup_n|\varphi_t(n,E)|/n<\infty`$; with the value at 0 redefined as $`t`$, $`\varphi_t(\cdot,E)`$ is a solution of (2.1) (version 1, proof of Lemma 8). So for $`\rho_t`$-almost every $`E\notin𝒳`$, $`\varphi_t(\cdot,E)`$ is a multiple of $`u_E`$, and $`E`$ is an eigenvalue of $`H_t`$. Since $`H_t`$ has only
countably many eigenvalues, $`\rho_t`$ is carried by the union of $`𝒳`$ and a countable set. This proves (b).

Let $`𝒯_{\mathrm{exc}}=\{t\inℝ:\rho_t(𝒳)>0\}`$. By Lemma 3.9 $`ℋ^\beta(𝒯_{\mathrm{exc}})=0`$ for every $`\beta\in(0,1]`$, so $`\dim𝒯_{\mathrm{exc}}=0`$. If $`t\notin𝒯_{\mathrm{exc}}`$, then $`\rho_t`$ is carried by a countable set, and since $`\delta_1`$ is cyclic, $`H_t`$ has pure point spectrum. If $`E`$ is an eigenvalue of $`H_t`$, then $`\rho_t(\{E\})>0`$, so $`E\notin𝒳`$, and the
eigenfunction is, with the value at 0 redefined, a multiple of $`u_E`$. This proves (c). If $`E\notin𝒳`$ is not an eigenvalue of $`H_0`$, then $`\psi_E`$ is not a multiple of $`u_E`$, and (D) gives $`\lim\frac1n\log R_E(n)=L(E)`$. $`\square`$

**Remark.** The proof of (b) and (c) uses of $`\mu^2`$ only the hypothesis of Lemma 3.11 and $`\dim𝒵=0`$. In the same way one gets: *if $`V`$ and $`\nu`$ satisfy the hypothesis of Lemma 3.11, then for all $`t`$ outside of a set of dimension 0 the restriction of $`\rho_t`$ to $`ℝ\setminus𝒵_\nu`$ is pure point, and every eigenfunction of $`H_t`$ with an eigenvalue
$`E\notin𝒵_\nu`$ decays exactly with the exponent $`L_\nu(E)`$.* For $`\lambda\mu`$ and the Chowla measure see Proposition 3.12(b).
For random potentials the statement that the energies without exact exponential growth form a set of dimension 0 is due to Gorodetski and Kleptsyn ([GK21, Theorem 1.6] for identically distributed, [GK, Theorem 1.12] for non-stationary potentials); a sharper form with gauge functions is due to Goldsheid and Sodin [GS, Theorem 4].

### 3.6. The potential $`\lambda\mu`$ and Chowla's conjecture

**Proposition 3.12 (conditional).** *Let $`\lambda\ne0`$, $`V=\lambda\mu`$, and let $`\nu`$ be the Chowla measure of Section 2.4.*

*(a) Suppose that $`\nu`$ is a limit measure of $`V`$; this is so if Chowla's conjecture is true (see the end of Section 2.4). Then there is $`c=c(\lambda)>0`$ with $`L_\nu(E)\ge c`$ for every $`E\inℝ`$. So for every $`t\inℝ`$, in particular for the operator (1.0), $`\rho_t`$ is carried by a set of logarithmic capacity 0.*

*(b) Suppose that the quantitative form (Ch) of Chowla's conjecture in Section 2.4 is true. Then for all $`t`$ outside of a set of Hausdorff dimension 0 $`H_t`$ has pure point spectrum, and $`\lim\frac1n\log(u(n)^2+u(n+1)^2)^{1/2}=-L_\nu(E)\le-c`$ for every eigenfunction $`u`$ of $`H_t`$ with eigenvalue $`E`$.*

*Proof.* (b) follows from (a) and the remark at the end of Section 3.5, because (Ch) implies (F') for $`\lambda\mu`$ and $`\nu`$, see the end of the remark in Section 2.4. The second assertion of (a) follows from the first one and Theorem 3.1(a). To prove the first one let $`U_v=\begin{pmatrix}1&-v\\0&1\end{pmatrix}`$ and $`R=\begin{pmatrix}0&-1\\1&0\end{pmatrix}`$. The one-step matrix for the energy $`E`$ and the value $`v`$ of the potential is $`A(v)=U_vA(0)`$, $`A(0)=U_{-E}R`$. Let $`\pi`$ be as in Lemma 3.7 and
$`B=\frac12(\pi(U_\lambda)+\pi(U_{-\lambda}))`$. Let $`(\eta_j\epsilon_j\lambda)`$ be a random sequence with the law $`\nu`$. If $`\eta_j=\eta_{j+1}=1`$, then the mean of $`\pi(A(\lambda\epsilon_{j+1})A(\lambda\epsilon_j))`$ over the two independent signs is $`B\pi(A(0))B\pi(A(0))`$. Since $`B`$ commutes with $`\pi(U_{-E})`$, the norm of this operator is
```math
\|B\pi(U_{-E})\pi(R)B\|=\|B\pi(R)B\|=:q,
```
which does not depend on $`E`$. *We have $`q<1`$.* Otherwise there are unit vectors $`f_k`$ with $`\|B\pi(R)Bf_k\|\to1`$. Let $`g_k=\pi(R)Bf_k`$. Then $`\|Bf_k\|\to1`$, $`\|g_k\|\to1`$, $`\|Bg_k\|\to1`$. From $`\|\frac12(a+b)\|^2=\frac12\|a\|^2+\frac12\|b\|^2-\frac14\|a-b\|^2`$ we get $`\|\pi(U_\lambda)f_k-\pi(U_{-\lambda})f_k\|\to0`$, i.e.
$`\|\pi(U_{2\lambda})f_k-f_k\|\to0`$, and $`\|Bf_k-\pi(U_\lambda)f_k\|\to0`$. As in the proof of Lemma 3.7 every weak limit of the measures $`|f_k|^2d\sigma`$ is invariant under $`U_{2\lambda}`$, and since $`U_{2\lambda}^jx\to[e_1]`$ for every $`x\in P^1`$, it is $`\delta_{[e_1]}`$. So $`|f_k|^2d\sigma\to\delta_{[e_1]}`$; since $`[e_1]`$ is a fixed point of $`U_\lambda`$,
also $`|\pi(U_\lambda)f_k|^2d\sigma\to\delta_{[e_1]}`$ and $`|Bf_k|^2d\sigma\to\delta_{[e_1]}`$; hence $`|g_k|^2d\sigma\to\delta_{[Re_1]}=\delta_{[e_2]}`$. But the same argument for $`g_k`$ instead of $`f_k`$ gives $`|g_k|^2d\sigma\to\delta_{[e_1]}`$, a contradiction.

Let $`S_n`$ be the number of $`i\le n/2`$ with $`\eta_{2i-1}=\eta_{2i}=1`$. Given $`(\eta_j)`$ the signs are independent, so $`\|𝔼(\pi(M_n)|\eta)\|\le q^{S_n}`$, and as in the proof of Proposition 3.8 $`𝔼(\log\|M_n\|\,|\,\eta)\ge S_n\log\frac1q`$. Finally $`𝔼S_n=\lfloor\frac n2\rfloor\prod_p(1-\frac2{p^2})`$, so
$`L_\nu(E)=\lim\frac1n𝔼\log\|M_n\|\ge\frac12\prod_p(1-\frac2{p^2})\log\frac1q>0`$. $`\square`$

Without any hypothesis we know for $`V=\lambda\mu`$ only Theorems 3.1 and 3.2. By Proposition 3.6 the set $`𝒵_\nu`$ consists, up to a set of dimension 0, of energies $`E`$ with $`\ell_n(E)=O(\log n)`$, i.e., if $`\nu`$ belongs to the sequence $`(N_j)`$: for every large $`n`$ most transfer matrices of length $`n`$ in $`[1,N_j]`$, $`j\ge j_0(n)`$, have at the energy $`E`$ a norm which is at most polynomial in $`n`$. The proof
of Proposition 3.8 does not work, because for a limit measure of $`\lambda\mu`$ we cannot exclude a dependence between the signs and the positions of the zeros caused by large primes.

### 3.7. Obstacles for $`t=0`$

By Theorem 3.3 pure point spectrum for $`\lambda\mu^2`$ and the condition $`\psi(0)=0`$ would follow if 0 did not belong to the set $`𝒯_{\mathrm{exc}}`$ of dimension 0. The following facts show what a proof has to overcome.

**Proposition 3.13 (the position of the zeros of $`\mu`$ and bounds for $`|V|`$ are not enough).** *Let $`\lambda\ne0`$, $`\varepsilon>0`$. There is $`V_1:ℤ_+\toℝ`$ with $`V_1(n)=\lambda\mu(n)`$ for $`n\ge2`$ and $`|V_1(1)-\lambda|<\varepsilon`$, such that $`\Delta+V_1`$ with $`\psi(0)=0`$ has purely singular continuous spectrum in $`(-2,2)`$, and
$`(-2,2)`$ is contained in the spectrum.*

*Proof.* $`H_t`$ is the operator $`\Delta+V_1`$ with $`\psi(0)=0`$ and $`V_1(1)=\lambda+t`$, $`V_1(n)=\lambda\mu(n)`$ for $`n\ge2`$. Take a small $`t`$ from the dense set of Proposition 3. $`\square`$

For $`\varepsilon<|\lambda|`$ such a $`V_1`$ belongs to the class of Theorem 2. So a proof of pure point spectrum for $`t=0`$ must use the exact value of $`V(1)`$ in relation to the other values. None of the arguments for pure point spectrum in version 1 and in this text distinguishes $`V_1`$ from $`\lambda\mu`$: the conditions (P), (F), (NP), the limit measures, the sets $`𝒵_\nu`$ and the sets of energies without exact exponential growth of $`\|M_n(0,E)\|`$ do not
change if $`V`$ is changed at one place. The place 1 is not essential:

**Remark (one free value at any place).** *Let $`V`$ satisfy (P), $`n_0\ge1`$. For almost every $`s\inℝ`$ the operator $`H^s=\Delta+V+s\langle\delta_{n_0},\cdot\rangle\delta_{n_0}`$ with the condition $`\psi(0)=0`$ has pure point spectrum, and all its eigenfunctions with at most $`n_0-1`$ exceptions decay as in Theorem 4.* Indeed, let $`\rho^s`$ and
$`\rho^{s,n_0}`$ be the spectral measures of $`\delta_1`$ and $`\delta_{n_0}`$ for $`H^s`$, and $`\psi^s_E`$ the solution of the eigenvalue equation of $`H^s`$ with $`\psi(0)=0`$, $`\psi(1)=1`$. Then $`\delta_{n_0}=\psi^s_{H^s}(n_0)\delta_1`$, and $`\psi^s_E(n_0)`$ is a polynomial $`q(E)`$ of degree $`n_0-1`$ which does not depend on $`s`$; so $`\rho^{s,n_0}=q^2\rho^s`$. Let $`𝒩`$ be the
null set of Section 4 of version 1 for $`V`$; outside of it the hypotheses of Lemma 7 and (1.3) hold. By spectral averaging for $`\delta_{n_0}`$ we have $`\rho^{s,n_0}(𝒩)=0`$, i.e. $`\rho^s(𝒩\setminus q^{-1}(0))=0`$, for a.e. $`s`$. For $`\rho^s`$-almost every $`E\notin q^{-1}(0)`$ the solution $`\psi^s_E`$ is $`O(n)`$ and coincides for $`n\ge n_0`$ with a solution of (2.1); so by Lemma 7 it coincides there
with a multiple of $`u_E`$, and $`E`$ is an eigenvalue. As $`q^{-1}(0)`$ has at most $`n_0-1`$ elements, $`\rho^s`$ is carried by a countable set. So a change of one value of $`\lambda\mu`$, at an arbitrary place, by $`s`$ gives pure point spectrum for the condition $`\psi(0)=0`$ for Lebesgue almost every $`s`$, hence for arbitrarily small $`s`$; for other arbitrarily small $`s`$ (at the place 1) it does not.

If one wants a statement for *almost every* $`\lambda`$, the usual proofs exclude, for most $`\lambda`$, that an eigenvalue of a box $`[1,r]`$ is extremely close to an eigenvalue of a distant box ("double resonance"). For random or quasi-periodic operators this is done by the independence, or by the different dependence on the parameters, of the two boxes. For
$`\mu^2`$ there are boxes for which this is impossible:

**Proposition 3.14 (persistent resonances).** *For $`z\ge2`$ let $`r(z)`$ be the largest $`r\in\{0,\dots,z-1\}`$ such that $`\mu^2(z+n)=\mu^2(z-n)=\mu^2(n)`$ for $`1\le n\le r`$.*

*(a) For every $`r\ge1`$ the set of all $`z`$ with $`4\mid z`$ and $`r(z)\ge r`$ has a natural density, which is at least $`e^{-9\sqrt r}`$.*

*(b) $`r(z)\le C(\log z)^4`$ for all $`z\ge2`$, with an absolute constant $`C`$.*

*(c) Let $`V=\lambda\mu^2`$. If $`r(z)\ge r`$, then for every $`\lambda\inℝ`$ every eigenvalue of $`H_{[1,r]}`$ is an eigenvalue of $`H_{[z-r,z+r]}`$.*

*Proof.* (c) If $`H_{[1,r]}u=Eu`$, put $`u'(z\pm n)=\pm u(n)`$ for $`1\le n\le r`$, $`u'(z)=0`$. Then $`H_{[z-r,z+r]}u'=Eu'`$; at the point $`z`$ this is $`u(1)-u(1)=0`$.

(a) $`4\mid z`$ and $`r(z)\ge r`$ (for $`z>r`$) is a condition on the word $`(\mu^2(z-r),\dots,\mu^2(z+r))`$ and on $`z`$ mod 4. As in the proof of Lemma 2.3 its density exists and is equal to the probability of the event $`\eta(\pm n)=\mu^2(n)`$, $`1\le n\le r`$, $`\xi_2=0`$, in the random model of the proof of Proposition 3.8 (with $`j\inℤ`$, $`\xi_p=-z`$ mod $`p^2`$). This event occurs if
$`\xi_p=0`$ for all $`p\le2\sqrt r`$ and $`\xi_p\not\equiv\pm n`$ mod $`p^2`$ for all $`p>2\sqrt r`$ and $`1\le n\le r`$: if $`n`$ is not squarefree, then $`p^2\mid n`$ for some $`p\le\sqrt r`$, and $`\eta(\pm n)=0`$; if $`n`$ is squarefree, no prime causes a zero at $`\pm n`$. By independence the probability is at least
```math
\prod_{p\le2\sqrt r}p^{-2}\prod_{p>2\sqrt r}\Bigl(1-\frac{2r}{p^2}\Bigr)\ \ge\ 4^{-4\sqrt r}\exp\Bigl(-\sum_{n>2\sqrt r}\frac{3r}{n^2}\Bigr)\ \ge\ e^{-9\sqrt r},
```
because $`\prod_{p\le y}p\le4^y`$, $`1-x\ge e^{-3x/2}`$ for $`0\le x\le\frac12`$, and $`\sum_{n>2\sqrt r}n^{-2}\le\frac1{\sqrt r}`$.

(b) Let $`r(z)\ge r`$ and let $`p`$ be a prime with $`p^2\nmid z`$. For all $`n\in[1,r]`$ with $`n\equiv-z`$ mod $`p^2`$ we have $`p^2\mid z+n`$, so $`\mu^2(n)=\mu^2(z+n)=0`$. There are at least $`r/p^2-1`$ such $`n`$. None of them is divisible by $`p^2`$, so each of them is divisible by $`q^2`$ for a prime $`q\ne p`$, $`q\le\sqrt r`$; by the Chinese remainder theorem
their number is at most $`\sum_{q\le\sqrt r}(\frac r{p^2q^2}+1)\le0.46\frac r{p^2}+\sqrt r`$ (as $`\sum_qq^{-2}<0.46`$). So $`0.54\,r/p^2\le1+\sqrt r\le2\sqrt r`$, i.e. $`r\le14p^4`$. Hence $`p^2\mid z`$ for all primes $`p<(r/14)^{1/4}`$, and $`z\ge\prod_{p<(r/14)^{1/4}}p^2\ge\exp(cr^{1/4})`$ for large $`r`$ by Chebyshev's estimate. $`\square`$

**Corollary 3.15 (for $`\lambda\mu^2`$ the condition $`\psi(0)=0`$ is exactly resonant).** *Let $`\lambda\inℝ`$ and $`V=\lambda\mu^2`$.*

*(a) $`\sigma(H_0)=\sigma_{ess}(H_0)=\sigma_{ess}(H_t)`$ for every $`t\inℝ`$. So $`H_0`$ has no isolated eigenvalue: every eigenvalue of $`H_0`$, if there is one, is an accumulation point of the spectrum of every $`H_t`$.*

*(b) There is a dense $`G_\delta`$ set of $`t\inℝ`$ for which $`H_t`$ has no eigenvalue in $`\sigma(H_0)`$. For $`\lambda\ne0`$ this set is contained in $`𝒯_{\mathrm{exc}}`$.*

*If the Chowla measure is a limit measure of $`\lambda\mu`$, then (a) is also true for $`V=\lambda\mu`$.*

*Proof.* (a) By Weyl's theorem $`\sigma_{ess}(H_t)=\sigma_{ess}(H_0)`$. Let $`E\in\sigma(H_0)`$ and $`k\ge1`$. There is a unit vector $`\phi`$ with support in some $`[1,r-1]`$ and $`\|(H_0-E)\phi\|\le\frac1k`$. By Proposition 3.14(a) there are infinitely many $`z>r+1`$ with $`r(z)\ge r`$. For such a $`z`$ let $`\phi^z(z\pm n)=\pm\frac1{\sqrt2}\phi(n)`$ for $`1\le n<r`$ and
$`\phi^z=0`$ elsewhere. As $`V(z\pm n)=V(n)`$ for $`1\le n\le r`$ and $`\phi^z(z+1)+\phi^z(z-1)=0`$, we have $`\|(H_t-E)\phi^z\|=\|(H_0-E)\phi\|\le\frac1k`$. Choosing for each $`k`$ a suitable $`z=z_k`$ we get unit vectors with disjoint supports, i.e. a Weyl sequence for $`H_t`$ and $`E`$; so $`E\in\sigma_{ess}(H_t)`$.
(b) The first assertion is a theorem of Gordon and of del Rio, Makarov and Simon [DMS, Theorem 3]. As $`\mu^2`$ vanishes on arbitrarily long intervals, $`[-2,2]\subset\sigma_{ess}(H_t)=\sigma(H_0)`$. So for $`t`$ in this set the spectrum of $`H_t`$ in $`(-2,2)`$ is not empty and contains no eigenvalue, and $`t\in𝒯_{\mathrm{exc}}`$.
For $`\lambda\mu`$: by Proposition 3.14(a) the set of all $`z`$ with $`\mu^2(z)=0`$ and $`\mu^2(z\pm n)=\mu^2(n)`$, $`1\le n\le r`$, has a positive density; so the Chowla measure of the set of all sequences which begin with $`(V(r),\dots,V(1),0,V(1),\dots,V(r))`$, $`V=\lambda\mu`$, is positive, and this word occurs infinitely often in $`\lambda\mu`$.
The rest of the proof is the same. $`\square`$

The next proposition shows that for $`\lambda\mu^2`$ the condition $`\psi(0)=0`$ is, for *every* $`\lambda\ne0`$, really different from almost all other boundary conditions. Let $`k=k_\nu`$ be the density of states measure of $`\lambda\mu^2`$ (Lemma 3.4), and let $`𝒟`$ be the set of all $`E\inℝ`$ at which $`k`$ is Hölder continuous: there are $`\alpha,K>0`$, depending on $`E`$, with
$`k([E-\rho,E+\rho])\le K\rho^\alpha`$ for all $`\rho>0`$. Let $`𝒳`$ be the set of dimension 0 from the proof of Theorem 3.3(b), (c), i.e. the set of all $`E`$ for which $`\lim\frac1n\log\|M_n(0,E)\|=L(E)>0`$ is not true. The two sets $`𝒟`$ and $`𝒳`$ do not depend on a boundary condition.

**Proposition 3.16 ($`t=0`$ is an exceptional boundary condition).** *Let $`\lambda\ne0`$ and $`V=\lambda\mu^2`$.*

*(a) $`\dim(ℝ\setminus𝒟)=0`$. For all $`t\inℝ`$ outside of a set of Hausdorff dimension 0 the measure $`\rho_t`$ is carried by $`𝒟\setminus𝒳`$; so $`H_t`$ has pure point spectrum, its eigenfunctions decay exponentially, and all its eigenvalues belong to $`𝒟`$.*

*(b) $`\rho_0(𝒟\setminus𝒳)=0`$. More precisely: $`\rho_0`$-almost every $`E\notin𝒳`$ is an eigenvalue of $`H_0`$ with an exponentially decaying eigenfunction, and for every such eigenvalue there is $`C_E`$ with*
```math
k([E-\rho,E+\rho])\ \ge\ \exp\bigl(-C_E(\log\tfrac1\rho)^{1/2}\bigr)\qquad\text{for all small }\rho>0 .
```

*Proof.* (a) With the sets $`S_\alpha`$ of the proof of Proposition 3.6 we have $`S_\alpha\subset S_{\alpha'}`$ for $`\alpha<\alpha'`$ and $`ℝ\setminus𝒟=\bigcap_{m\ge1}S_{1/m}`$. This is a Borel set, because $`E\mapsto k([E-\rho,E+\rho])`$ is upper semicontinuous and in the definition of $`S_\alpha`$ rational $`\rho`$ are sufficient. Since $`ℋ^\alpha(S_\alpha)=0`$, $`\dim(ℝ\setminus𝒟)=0`$.
By Lemma 3.9 the set of all $`t`$ with $`\rho_t(ℝ\setminus𝒟)>0`$ has dimension 0; for $`t`$ outside of this set and of $`𝒯_{\mathrm{exc}}`$ the assertion is true.

(b) The first half of the second sentence was shown in the proof of Theorem 3.3(b). So let $`E`$ be an eigenvalue of $`H_0`$, $`u`$ a normalised eigenfunction, $`|u(n)|\le Ce^{-cn}`$, $`r\ge2`$, and $`\phi=u1_{[1,r-1]}`$. For large $`r`$ we have $`\|\phi\|\ge\frac12`$ and $`\|(H_0-E)\phi\|\le C'e^{-cr}`$. For $`z>r+1`$ with $`r(z)\ge r`$ let $`\phi^z`$ be as in the proof of Corollary 3.15; $`\|\phi^z\|=\|\phi\|`$, $`\|(H_0-E)\phi^z\|\le C'e^{-cr}`$, and $`(H_0-E)\phi^z`$ is supported in $`[z-r,z+r]`$. By Proposition 3.14(a) for large $`N`$
there are at least $`\frac{N}{2(2r+2)}e^{-9\sqrt r}`$ such $`z\le N-r`$ with mutual distances $`>2r+1`$. For all $`\chi`$ in the span $`F`$ of the corresponding $`\phi^z`$ we have $`\|(H_{[1,N]}-E)\chi\|\le2C'e^{-cr}\|\chi\|`$, because the supports of the $`\phi^z`$, and those of the $`(H_0-E)\phi^z`$, are disjoint. So $`H_{[1,N]}`$ has at least $`\dim F`$ eigenvalues in $`[E-\rho,E+\rho]`$, $`\rho=2C'e^{-cr}`$
(otherwise some $`\chi\in F`$, $`\chi\ne0`$, would be orthogonal to the corresponding eigenvectors). With $`N\to\infty`$ we get $`k([E-\rho,E+\rho])\ge\frac1{4r+4}e^{-9\sqrt r}`$, and $`r`$ is of the order $`\log\frac1\rho`$. This is the lower bound of (b), first for the values $`\rho=2C'e^{-cr}`$, $`r=r_0,r_0+1,\dots`$, and then, with a larger constant $`C_E`$, for all small $`\rho`$. It is not compatible with $`k([E-\rho,E+\rho])\le K\rho^\alpha`$, so $`E\notin𝒟`$, and $`\rho_0(𝒟\setminus𝒳)=0`$ follows. $`\square`$

So the set $`𝒟\setminus𝒳`$, which is defined by the density of states measure and the norms $`\|M_n(0,E)\|`$ alone and has a complement of dimension 0, carries the spectral measure of $`H_t`$ for all $`t`$ outside of a set of dimension 0, but it is a null set for the spectral measure of $`H_0`$. An argument which discards both kinds of energies, those where the density of states measure is not Hölder continuous and those where the transfer matrices do not grow exactly exponentially, discards $`\rho_0`$-almost *every* energy, and so it cannot decide whether the spectral measure of $`H_0`$ is pure point or singular continuous.
This is caused by the resonances of Proposition 3.14: the box $`[1,r]`$ and the boxes $`[z-r,z+r]`$, $`r(z)\ge r`$, have common eigenvalues *for all $`\lambda`$ at once*, and no exclusion of parameters $`\lambda`$ can remove these resonances.

In other words: the set $`𝒯'`$ of all $`t`$ with $`\rho_t(ℝ\setminus(𝒟\setminus𝒳))>0`$ has dimension 0 and contains 0. This is a property of $`t=0`$, because $`𝒟`$ and $`𝒳`$ are defined without a boundary condition. (For any single $`t_0`$ for which $`H_{t_0}`$ has pure point spectrum there is trivially a set which is a null set for $`\rho_{t_0}`$ and carries $`\rho_t`$ for all $`t\ne t_0`$, the complement of the set of the eigenvalues of $`H_{t_0}`$.) The proposition does not say that 0 belongs to the smaller set $`𝒯_{\mathrm{exc}}=\{t:\rho_t(𝒳)>0\}`$.

*Reflection symmetries* around centres $`z_j\to\infty`$ are a known reason for the absence of eigenvalues. An operator on the whole line has no eigenvalue if its potential is symmetric around such centres up to an error $`e^{-Bz_j}`$, with a sufficiently large $`B`$ (Jitomirskaya and Simon [JS, Theorem 2.2]), or, for potentials with finitely many values, if there are symmetric pieces with centres $`z_j`$ whose length divided by $`e^{Bz_j}`$ tends to $`\infty`$ (Hof, Knill and Simon [HKS, Theorem 5.1]). An eigenfunction of $`H_0`$, continued as an odd function, would be an eigenfunction of the operator with the potential $`\lambda\mu^2(|n|)`$ on the whole line; but these theorems do not apply to this potential:
*let $`2z\ge4`$ be an integer and $`0<l<z`$; if $`\mu^2(x)=\mu^2(2z-x)`$ for all integers $`x\in(z,z+l]`$, then* $`l=O(\sqrt z\,(\log z)^2)`$ (so for large $`z`$ the potential is not symmetric around $`z`$ up to a distance $`\ge z`$, which both theorems would require). Indeed, let $`p`$ be the smallest prime with $`p^2\nmid2z`$; by Chebyshev's estimate $`p=O(\log z)`$. There are at least $`l/p^2-1`$ integers $`x\in(z,z+l]`$ with $`p^2\mid x`$. For these $`\mu^2(2z-x)=\mu^2(x)=0`$, and $`p^2\nmid2z-x`$; so $`2z-x\in[z-l,z)`$ is divisible by $`q^2`$ for a prime $`q\ne p`$, $`q\le\sqrt z`$, and as in the proof of Proposition 3.14(b) $`0.54\,l/p^2\le1+\sqrt z`$. (This remark is from the third report, [`AUDIT-EVERY-BOUNDARY-CONDITION-3.md`](AUDIT-EVERY-BOUNDARY-CONDITION-3.md), which states it for integers $`z`$; the proof is the same.) We do not know whether $`H_0`$ has eigenvalues.

*Numerical illustration (not a proof, and not used).* Let $`\lambda=3`$, $`N=2\cdot10^7`$, and let $`E`$ be the eigenvalue of $`H_{t,[1,400]}`$ whose eigenvector has the largest weight on $`\{1,2,3\}`$. For $`t=0`$ ($`E\approx1.6285`$) the proportion of the eigenvalues of $`H_{[1,N]}`$ in $`[E-\rho,E+\rho]`$ is $`0.0075,\,0.0044,\,0.0021,\,0.0013,\,0.0011`$ for $`\rho=10^{-2},10^{-3},\dots,10^{-6}`$; for $`t=0.37`$ ($`E\approx4.6155`$) it is $`0.0070`$ for $`\rho=10^{-2}`$ and 0 for the four smaller values of $`\rho`$.

The rest of this subsection is heuristic. By (b) of Proposition 3.14 the coincidence of the potentials around $`0`$ and $`z`$ ends at a distance $`O((\log z)^4)`$ from the two centres, and one expects that this splits the eigenvalues by at least $`\exp(-(\log z)^C)`$, which is much larger than the interaction $`e^{-cz}`$ between the two places and would make the resonance harmless. What seems to be missing for a theorem for almost every $`\lambda`$ is a proof of such a lower bound:
*for most $`\lambda`$, the distance of the eigenvalues belonging to two localization centres at distance $`z`$ is at least $`\exp(-z^{o(1)})`$, unless the two centres are mirror images or translates of each other up to distance* $`z^{c}`$. (The resultant of the characteristic polynomials of two given boxes of length $`l`$ is a polynomial in $`\lambda`$ with integer coefficients of degree $`O(l^2)`$, and so it is at least $`e^{-Cl^2}`$ for most $`\lambda`$, if it does not vanish identically; for all pairs of boxes up to distance $`z`$ together one loses a factor of the order $`\log z`$ in the exponent.
This is not enough, because the eigenvalues of the boxes are defined only up to errors $`e^{-cl}`$.) A second open point is whether two such eigenvalues, for boxes with *different* potentials, can coincide for all $`\lambda`$.

---

Next part: [`NOTE-EVERY-BOUNDARY-CONDITION-3.md`](NOTE-EVERY-BOUNDARY-CONDITION-3.md) (Sections 4 to 8).
