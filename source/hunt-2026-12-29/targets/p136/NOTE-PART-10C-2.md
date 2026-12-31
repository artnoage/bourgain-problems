# Part 10C, second file: proof of Theorem 22 (Section 60)

*This is the second of two files which are one text, Part 10C of the note. The first file, [NOTE-PART-10C.md](NOTE-PART-10C.md), contains the introduction, the results (Section 59; Theorem 22 is stated there, with the facts (S1) to (S4) and the notation), the proofs of Theorems 23 and 24 (Section 61), what remains open, the facts which are quoted from the literature, and the references (Section 62). Section 60 is audited in `AUDIT-PART-10C-1.md` and `AUDIT-PART-10C-3.md`; see the beginning of the first file. Text of 31 December 2026, written by an AI agent (Grok Bot using Grok Build). The text is unrefereed, and no human has checked it.*

## 60. Proof of Theorem 22

### 60.1 Finitely many open gaps: the quasi-momentum

Let $`m\ge0`$ and $`N=2m+1`$. In 60.1 to 60.3 the indices $`j`$ and $`k`$ run through the $`N`$ integers with $`|k|\le m`$. Let $`I_k>0`$ for $`|k|\le m`$ and $`I_n=0`$ for $`|n|>m`$; we write $`I\in(0,\infty)^N`$. Let $`u=𝒵^{-1}((\sqrt{I_n})_n)`$. This is a potential with these actions, and by (S1) it is smooth. We use the operator of Zakharov and Shabat
```math
L(u)=\begin{pmatrix}i&0\\0&-i\end{pmatrix}\partial_x+\begin{pmatrix}0&u\\\bar u&0\end{pmatrix}
```
and its discriminant $`\Delta(\lambda)=\Delta(\lambda,u)`$, the trace of the fundamental solution of $`L(u)f=\lambda f`$ at $`x=1`$. The following facts, which hold for all $`u\in L^2`$, are contained in [GKP]; the exact places are given in 62.3. $`\Delta`$ is analytic in $`(\lambda,u)`$, entire in $`\lambda`$ and real for real $`\lambda`$. The zeros of $`\Delta^2-4`$, i.e. the eigenvalues of $`L(u)`$ on the functions of period $`2`$, are real numbers
```math
\dots<\lambda_n^-\le\lambda_n^+<\lambda_{n+1}^-\le\lambda_{n+1}^+<\dots\quad(n\inℤ),\qquad\lambda_n^\pm-\pi n\to0\ (|n|\to\infty),\qquad\Delta(\lambda_n^\pm)=2(-1)^n .
```
Let $`G_n=[\lambda_n^-,\lambda_n^+]`$ and $`\gamma_n=\lambda_n^+-\lambda_n^-`$. If $`|\lambda|\to\infty`$ and $`|\lambda-\pi n|\ge\frac\pi4`$ for all $`n`$, then $`\Delta^2-4=-4\sin^2\lambda\,(1+o(1))`$ and $`\Delta'=-2\sin\lambda\,(1+o(1))`$. $`\Delta'`$ has exactly one zero $`\mu_n`$ in every $`G_n`$, it is simple, and there are no other zeros. (Every $`G_n`$ contains a zero of $`\Delta'`$, by Rolle's theorem if $`\gamma_n>0`$, and because $`\lambda_n^-=\lambda_n^+`$ is a double zero of $`\Delta^2-4`$ if $`\gamma_n=0`$. For large $`n`$ the disc $`|\lambda|<\pi n+\frac\pi4`$ contains the $`2n+1`$ disjoint sets $`G_k`$, $`|k|\le n`$, and by Rouché's theorem it contains exactly $`2n+1`$ zeros of $`\Delta'`$, as many as of $`\sin\lambda`$.) We have $`I_n(u)=0`$ if and only if $`\gamma_n=0`$. So here exactly the gaps $`G_k`$, $`|k|\le m`$, are open. We put
```math
𝖱(\lambda)=\prod_k(\lambda-\lambda_k^-)(\lambda-\lambda_k^+),\qquad𝖯(\lambda)=\prod_k(\lambda-\mu_k).
```
$`\sqrt{𝖱}`$ is the branch which is analytic in the complement $`𝒟`$ of the $`N`$ gaps $`G_k`$ and asymptotic to $`\lambda^N`$ for $`\lambda\to\infty`$. It changes its sign if $`\lambda`$ crosses the interior of a gap; on the two sides of a gap it is $`\pm i|𝖱|^{1/2}`$. Let $`\Gamma_k`$ be a circuit around $`G_k`$, counterclockwise, which does not enclose another gap. We have
```math
\frac{\Delta'(\lambda)^2}{4-\Delta(\lambda)^2}=\frac{𝖯(\lambda)^2}{𝖱(\lambda)} .\qquad(60.1)
```
Indeed, for $`|n|>m`$ the number $`\lambda_n^-=\lambda_n^+`$ is a double zero of $`\Delta^2-4`$ and a simple zero of $`\Delta'`$. So the quotient of the two sides is an entire function, and it tends to $`1`$ on the circles $`|\lambda|=\pi(n+\frac12)`$, $`n\to\infty`$. By the maximum principle it is $`1`$.

* (a) *There is a function $`w`$, analytic in $`𝒟`$ and continuous at the $`\lambda_k^\pm`$, with*
```math
2\cos w=\Delta,\qquad w'=\frac{𝖯}{\sqrt{𝖱}},\qquad w(\lambda_k^\pm)=\pi k,\qquad w=\lambda+\frac{c_1}\lambda+\frac{c_2}{\lambda^2}+\frac{c_3}{\lambda^3}+\dots\quad(\lambda\to\infty).\qquad(60.2)
```
*$`w-\pi k`$ changes its sign if $`\lambda`$ crosses $`G_k`$. Near $`G_k`$ the function $`(w-\pi k)^2`$ is analytic; it has simple zeros at $`\lambda_k^\pm`$ and no other zeros.*

*Proof.* Let $`\lambda_*>\lambda_m^+`$ be real with $`|\Delta(\lambda_*)|<2`$. Near $`\lambda_*`$ there is an analytic function $`w`$ with $`2\cos w=\Delta`$. By (60.1) $`(w')^2=𝖯^2/𝖱`$. We choose the sign of $`w`$ such that $`w'=𝖯/\sqrt{𝖱}`$, and continue $`w`$ in $`𝒟`$. Along $`\Gamma_k`$ the function $`w`$ gains the constant $`\oint_{\Gamma_k}𝖯/\sqrt{𝖱}\,d\lambda`$. This constant is purely imaginary, as we see if we contract $`\Gamma_k`$ to $`G_k`$. By $`2\cos w=\Delta`$ it belongs to $`2\piℤ`$. So it is $`0`$, $`w`$ is single-valued, and
```math
\int_{G_k}\frac{𝖯}{|𝖱|^{1/2}}\,d\lambda=0 .\qquad(60.3)
```
Hence $`w(\lambda_k^-)=w(\lambda_k^+)`$. On the real axis outside of the gaps $`𝖯/\sqrt{𝖱}>0`$, because both functions change their signs from one side of a gap to the other. Between two neighbouring open gaps $`\Delta'`$ has no zero, so $`w`$ grows there by $`\pi`$. The same holds between two neighbouring closed gaps, and between $`G_m`$ and $`G_{m+1}`$. Since $`\Delta(\lambda_0^\pm)=2`$, we can add a multiple of $`2\pi`$ to $`w`$ such that $`w(\lambda_n^\pm)=\pi n`$ for all $`n\ge-m`$. For large $`|\lambda|`$ the function $`w'=1+O(\lambda^{-1})`$ is a power series in $`\lambda^{-1}`$, without the term $`\lambda^{-1}`$ because $`w`$ is single-valued. From $`w(\lambda_n^\pm)=\pi n`$ and $`\lambda_n^\pm-\pi n\to0`$ for $`n\to+\infty`$ we see that the expansion of $`w`$ has no constant term. $`w-\pi k`$ vanishes at $`\lambda_k^\pm`$ and $`w'`$ changes its sign if $`\lambda`$ crosses $`G_k`$, so $`w-\pi k`$ does the same, and $`(w-\pi k)^2`$ is analytic near $`G_k`$. Its zeros there are zeros of $`\Delta-2(-1)^k=-(-1)^k(w-\pi k)^2(1+\dots)`$, i.e. $`\lambda_k^\pm`$, and these are simple. $`\square`$

* (b) *We have*
```math
I_k=\frac i\pi\oint_{\Gamma_k}(w-\pi k)\,d\lambda,\qquad\sum_kI_k=-2c_1,\qquad H_S(u)=-8c_3 .
```

*Proof.* By [M1], Section 2, with the numbers $`J_{n,l}=\frac1{l\pi}\oint_{\Gamma_n}\lambda^l\,\frac{\Delta'}{\sqrt{\Delta^2-4}}\,d\lambda`$ we have $`I_n=J_{n,1}`$, $`\sum_nJ_{n,1}=\int|u|^2dx`$ and $`\sum_nJ_{n,3}=\frac14H_S(u)`$ (formula (2) and Theorem 4 there; the theorem says $`\sum_nJ_{n,l}=-(2i)^{1-l}H_l`$ for $`l\ge2`$, and $`H_3=H_S`$). Here $`\sqrt{\Delta^2-4}`$ is a certain branch which is analytic in $`𝒟`$. By (60.1) $`\Delta'/\sqrt{\Delta^2-4}`$ is $`iw'`$ or $`-iw'`$ in all of $`𝒟`$. In the second case integration by parts gives the formula for $`I_k`$. This is the right case: on the right side of $`G_k`$ we have $`w-\pi k>0`$, so $`w-\pi k=\pm i|w-\pi k|`$ on the upper and lower side of $`G_k`$, and if we contract $`\Gamma_k`$, we get $`\frac i\pi\oint_{\Gamma_k}(w-\pi k)\,d\lambda=\frac2\pi\int_{G_k}|w-\pi k|\,d\lambda>0`$; and $`I_k>0`$. For the closed gaps the integrals are $`0`$. So $`\sum I_k`$ is $`\frac i\pi`$ times the integral of $`w`$ over a large circle, that is $`\frac i\pi\cdot2\pi i\,c_1`$. In the same way $`J_{n,3}=\frac i\pi\oint_{\Gamma_n}\lambda^2(w-\pi n)\,d\lambda`$, and the sum is $`\frac i\pi\cdot2\pi i\,c_3`$. $`\square`$

* (c) *There are a monic real polynomial $`𝖰`$ of degree $`N+1`$, real numbers $`e_k`$, and a function $`ℰ`$, analytic in $`𝒟`$ and continuous at the $`\lambda_k^\pm`$, with*
```math
ℰ'=\frac{2𝖰}{\sqrt{𝖱}},\qquad\int_{G_k}\frac{𝖰}{|𝖱|^{1/2}}\,d\lambda=0,\qquadℰ(\lambda_k^\pm)=e_k,\qquadℰ=\lambda^2+O(\lambda^{-1})\quad(\lambda\to\infty).\qquad(60.4)
```
*$`ℰ-e_k`$ changes its sign if $`\lambda`$ crosses $`G_k`$.*

*Proof.* We look for $`𝖰`$ such that its $`N`$ integrals in (60.4) are $`0`$ and such that the expansion of $`2𝖰/\sqrt{𝖱}`$ in powers of $`\lambda^{-1}`$ has no constant term. The last condition fixes the coefficient of $`\lambda^N`$ in $`𝖰`$. For the other $`N`$ coefficients we have $`N`$ linear equations. If the homogeneous equations had a nontrivial solution, there would be a real polynomial $`\ne0`$ of degree $`\le N-1`$ whose integrals over the $`N`$ gaps with the weight $`|𝖱|^{-1/2}`$ are $`0`$; but it would have a zero in every gap. So there is exactly one $`𝖰`$. The integrals of $`2𝖰/\sqrt{𝖱}`$ over the $`\Gamma_k`$ are $`0`$, so there is no term $`\lambda^{-1}`$ in the expansion, and there is a single-valued function $`ℰ`$ with the expansion in (60.4) and $`ℰ(\lambda_k^-)=ℰ(\lambda_k^+)`$. It is real outside of the gaps on the real axis. As in (a), $`ℰ'`$ changes its sign if $`\lambda`$ crosses $`G_k`$, and $`ℰ-e_k`$ vanishes at $`\lambda_k^\pm`$; so $`ℰ-e_k`$ changes its sign, too. $`\square`$

* (d) *If $`I`$ varies in $`(0,\infty)^N`$, then the $`\lambda_k^\pm`$, the coefficients of $`𝖯`$ and $`𝖰`$, and the $`e_k`$ are analytic functions of $`I`$. $`w`$ and $`ℰ`$ are analytic in $`(\lambda,I)`$ for $`\lambda\in𝒟`$. For $`\lambda\to\infty`$ their expansions may be differentiated with respect to $`I`$. The functions $`(w-\pi k)^2`$ and $`(w-\pi k)(ℰ-e_k)`$ are analytic in $`(\lambda,I)`$ near $`G_k`$.*

*Proof.* By (S1) $`u=𝒵^{-1}((\sqrt{I_n})_n)\in L^2`$ depends analytically on $`I\in(0,\infty)^N`$. So $`\Delta`$ is analytic in $`(\lambda,I)`$. The $`\lambda_k^\pm`$ are simple zeros of $`\Delta^2-4`$, and the $`\mu_k`$ are simple zeros of $`\Delta'`$. The coefficients of $`𝖰`$ solve a system of linear equations with analytic coefficients. For large $`|\lambda|`$, $`w'`$ and $`ℰ'`$ are power series in $`\lambda^{-1}`$ (up to the term $`2\lambda`$ in $`ℰ'`$) whose coefficients are analytic in $`I`$, and $`w-\lambda`$, $`ℰ-\lambda^2`$ vanish at infinity. This gives the claims on $`w`$ and $`ℰ`$. If $`\lambda`$ passes from the outside of $`G_k`$ to $`\lambda_k^+`$, the function $`ℰ`$ has the limit $`e_k`$, and $`e_k=ℰ(\lambda_1)-\int_{\lambda_k^+}^{\lambda_1}ℰ'd\lambda`$ with a fixed $`\lambda_1`$; the substitution $`\lambda=\lambda_k^++s^2`$ shows that this is analytic in $`I`$. Finally, a function which is analytic in $`\lambda`$ inside of a fixed circuit and analytic in $`(\lambda,I)`$ near the circuit is analytic in $`(\lambda,I)`$ inside, by Cauchy's formula. $`\square`$

We put
```math
\chi(\lambda)=\frac{𝖰(\lambda)}{𝖯(\lambda)}=\lambda+c+\sum_k\frac{\rho_k}{\lambda-\mu_k},\qquad\rho_k=\frac{𝖰(\mu_k)}{𝖯'(\mu_k)},\qquad\text{so that}\quadℰ'=2\chi\,w' .
```
(The real number $`c`$ plays no role.)

### 60.2 A formula for the second derivative

Let $`h\inℝ^N`$, $`h=(h_k)_{|k|\le m}`$. A dot denotes the derivative in the direction $`h`$ for fixed $`\lambda`$.

**Lemma 60.1.** *There is a real polynomial $`p`$ of degree $`\le N-1`$, in which $`\lambda^{N-1}`$ has the coefficient $`-\frac12\sum h_k`$, such that*
```math
\dot w=\frac p{\sqrt{𝖱}},\qquad\oint_{\Gamma_k}\dot w\,d\lambda=-i\pi h_k .
```
*Moreover $`\partial H_S/\partial I_k=4e_k`$, and*
```math
D^2H_S(I)(h,h)=4\Big(\sum_kh_k\Big)^2+16\sum_k\rho_k\,\frac{p(\mu_k)^2}{|𝖱(\mu_k)|} .\qquad(60.5)
```

*Proof.* *The polynomial $`p`$.* Near $`G_k`$ we have $`\dot w=((w-\pi k)^2)^{\textstyle\cdot}/(2(w-\pi k))`$. By (a) and (d) $`\sqrt{𝖱}\,\dot w`$ is bounded near $`\lambda_k^\pm`$. Both factors change their signs if $`\lambda`$ crosses $`G_k`$. So $`\sqrt{𝖱}\,\dot w`$ is an entire function. For $`\lambda\to\infty`$ we have $`\dot w=\dot c_1\lambda^{-1}+\dot c_2\lambda^{-2}+\dot c_3\lambda^{-3}+\dots`$. So it is a polynomial $`p`$ of degree $`\le N-1`$, and by (b) the coefficient of $`\lambda^{N-1}`$ is $`\dot c_1=-\frac12\sum h_k`$. It is real, because $`w`$ and $`\sqrt{𝖱}`$ are real for large positive $`\lambda`$. The integral of $`\dot w`$ is the derivative of the first formula in (b), with a fixed circuit.

*The frequencies.* By (a) and (d) $`b=(ℰ-e_k)/(w-\pi k)=(w-\pi k)(ℰ-e_k)/(w-\pi k)^2`$ is analytic in $`(\lambda,I)`$ near $`G_k`$. So $`(ℰ-e_k)\dot w=\frac12b\,((w-\pi k)^2)^{\textstyle\cdot}`$ is analytic near $`G_k`$, and $`\oint_{\Gamma_k}ℰ\dot w\,d\lambda=e_k\oint_{\Gamma_k}\dot w\,d\lambda=-i\pi e_kh_k`$. The sum over $`k`$ is the integral of $`ℰ\dot w=(\lambda^2+O(\lambda^{-1}))(\dot c_1\lambda^{-1}+\dot c_2\lambda^{-2}+\dot c_3\lambda^{-3}+\dots)`$ over a large circle, that is $`2\pi i\,\dot c_3=-\frac{\pi i}4\dot H_S`$. So $`\dot H_S=4\sum e_kh_k`$.

*The function $`\Psi`$.* Let
```math
\Psi=\dot{ℰ}-2\chi\,\dot w=\dot{ℰ}-\frac{ℰ'}{w'}\,\dot w .
```
This is the derivative of $`ℰ`$ for fixed $`w`$ instead of fixed $`\lambda`$. $`\Psi\dot w`$ is analytic in $`𝒟`$, because the poles $`\mu_k`$ of $`\chi`$ lie in the gaps. For $`\lambda\to\infty`$ we have $`\dot{ℰ}=O(\lambda^{-1})`$ and $`\chi\dot w=\dot c_1+O(\lambda^{-1})`$, so
```math
\Psi\dot w=-\frac{2\dot c_1^2}\lambda+O(\lambda^{-2}),\qquad\sum_k\oint_{\Gamma_k}\Psi\dot w\,d\lambda=-4\pi i\,\dot c_1^2=-\pi i\Big(\sum_kh_k\Big)^2 .
```
*Near $`G_k`$.* From $`ℰ=e_k+(w-\pi k)b`$ and $`\dot w/w'=p/𝖯`$ we get
```math
\Psi=\dot e_k+\dot wb+(w-\pi k)\dot b-\frac{w'b+(w-\pi k)b'}{w'}\,\dot w=\dot e_k+(w-\pi k)\Big(\dot b-\frac p{𝖯}\,b'\Big),
```
```math
\Psi\dot w-\dot e_k\dot w=\tfrac12\big((w-\pi k)^2\big)^{\textstyle\cdot}\Big(\dot b-\frac p{𝖯}\,b'\Big).
```
So $`\Psi\dot w-\dot e_k\dot w`$ is meromorphic near $`G_k`$, and it has at most one pole, a simple pole at $`\mu_k`$. To find the residue we write this function as $`(\dot{ℰ}-\dot e_k)\dot w-2\chi\dot w^2`$. Here $`\dot w^2=p^2/𝖱`$, and $`(\dot{ℰ}-\dot e_k)\dot w=b\,\dot w^2+\frac12((w-\pi k)^2)^{\textstyle\cdot}\,\dot b`$ is analytic at $`\mu_k`$. So the residue is $`-2\rho_kp(\mu_k)^2/𝖱(\mu_k)=2\rho_kp(\mu_k)^2/|𝖱(\mu_k)|`$, and
```math
\oint_{\Gamma_k}\Psi\dot w\,d\lambda=-i\pi\,\dot e_kh_k+4\pi i\,\rho_k\,\frac{p(\mu_k)^2}{|𝖱(\mu_k)|} .
```
*Conclusion.* We take the sum over $`k`$ and get $`\sum_k\dot e_kh_k=(\sum_kh_k)^2+4\sum_k\rho_kp(\mu_k)^2/|𝖱(\mu_k)|`$. Since $`D^2H_S(I)(h,h)=\sum_kh_k(\partial H_S/\partial I_k)^{\textstyle\cdot}=4\sum_kh_k\dot e_k`$, this is (60.5). $`\square`$

*A second derivation* of (60.5) is in Section 3 of the third audit report (`AUDIT-PART-10C-3.md`); it is due to the auditor, an AI agent. It computes the integrals of $`(ℰ-e_k)\,\partial^2w/\partial I_j\partial I_l`$ over $`\Gamma_k`$ from the residues at the ends of the gaps. It uses (a) to (d) of 60.1 and the polynomial $`p`$, but neither the equation $`\partial H_S/\partial I_k=4e_k`$ nor the function $`\Psi`$. It first gives a sum over the $`2N`$ ends $`e`$ of the open gaps, $`D^2H_S(I)(h,h)=16\sum_e\frac{𝖯(e)𝖰(e)}{𝖱'(e)}\,\dot e^{\,2}`$, and then (60.5) by the residue theorem. Another derivation of (60.5), by the motion of the ends of the gaps, and a proof of (60.6) without a count of zeros are in Sections 5.2 and 5.3 of the first audit report (`AUDIT-PART-10C-1.md`).

*Example.* For one gap ($`m=0`$, constant $`u`$) $`w=\sqrt{\lambda^2-I_0}`$, $`ℰ=\lambda\sqrt{\lambda^2-I_0}+\frac12I_0`$, $`\rho_0=-\frac12I_0`$, $`p=-\frac12h_0`$, $`𝖱(\mu_0)=-I_0`$. So (60.5) gives $`4h_0^2-2h_0^2=2h_0^2`$, in accordance with $`H_S=I_0^2`$.

### 60.3 Sign, size, and a lower bound which does not depend on $`N`$

Let $`𝖯_{(k)}(\lambda)=𝖯(\lambda)/(\lambda-\mu_k)`$, and let $`\sigma_k`$ be the measure on $`G_k`$ with $`d\sigma_k=|𝖯_{(k)}|\,|𝖱|^{-1/2}d\lambda`$.

**Lemma 60.2.** *We have $`\int_{G_k}(\lambda-\mu_k)\,d\sigma_k=0`$, and*
```math
-\rho_k\,\sigma_k(G_k)\ge\int_{G_k}(\lambda-\mu_k)^2\,d\sigma_k>0 .\qquad(60.6)
```

*Proof.* (This is the proof of Lemma 53.2 in Part 10A.) *Step 1: $`\rho_k\le0`$.* Let $`s`$ be a real number. $`𝖰-s𝖯`$ is a real polynomial of degree $`N+1`$. By (60.3) and (60.4) its integral over each $`G_k`$ with the positive weight $`|𝖱|^{-1/2}`$ is $`0`$. So it has a zero in the interior of each of the $`N`$ gaps. Then the remaining zero is real, too. Hence for nonreal $`\lambda`$ we have $`𝖰(\lambda)\ne s𝖯(\lambda)`$ for all real $`s`$, and since $`𝖯(\lambda)\ne0`$, $`\chi(\lambda)`$ is not real. So $`\mathrm{Im}\,\chi`$ has a constant sign in the upper half plane. It is positive, because $`\chi(\lambda)=\lambda+O(1)`$ for $`\lambda\to\infty`$. For $`\lambda=\mu_k+iy`$, $`y\downarrow0`$, we have $`\chi(\lambda)=\rho_k/(iy)+O(1)`$, so $`\rho_k\le0`$.

*Step 2.* $`𝖯_{(k)}`$ has no zero in $`G_k`$, so it has a constant sign there. Since $`𝖯=(\lambda-\mu_k)𝖯_{(k)}`$ and $`𝖰=\chi𝖯`$, (60.3) and (60.4) say
```math
\int_{G_k}(\lambda-\mu_k)\,d\sigma_k=0,\qquad\int_{G_k}(\lambda-\mu_k)\,\chi(\lambda)\,d\sigma_k=0 .
```
We insert $`\chi(\lambda)=\lambda+c+\frac{\rho_k}{\lambda-\mu_k}+\sum_{j\ne k}\frac{\rho_j}{\lambda-\mu_j}`$ in the second equation and subtract the first one, multiplied by the value of $`\lambda+c+\sum_{j\ne k}\frac{\rho_j}{\lambda-\mu_j}`$ at $`\lambda=\mu_k`$. With $`\frac1{\lambda-\mu_j}-\frac1{\mu_k-\mu_j}=-\frac{\lambda-\mu_k}{(\lambda-\mu_j)(\mu_k-\mu_j)}`$ and $`\rho_j=-|\rho_j|`$ this gives
```math
-\rho_k\,\sigma_k(G_k)=\int_{G_k}(\lambda-\mu_k)^2\Big[1+\sum_{j\ne k}\frac{|\rho_j|}{(\lambda-\mu_j)(\mu_k-\mu_j)}\Big]d\sigma_k .
```
For $`\lambda\in G_k`$ and $`j\ne k`$ the numbers $`\lambda-\mu_j`$ and $`\mu_k-\mu_j`$ have the same sign. So the bracket is $`\ge1`$. $`\square`$

Let $`C_0\ge1`$. We consider the conditions
```math
\mathrm{dist}(G_j,G_k)\ge\frac{|j-k|}{C_0}\quad(j\ne k),\qquad\sum_k\gamma_k^2\le C_0^2 .\qquad(60.7)
```

**Proposition 60.3.** *For every $`C_0`$ there is $`c>0`$, which depends only on $`C_0`$, such that for all $`m\ge0`$, all $`I\in(0,\infty)^N`$ with* (60.7) *and all* $`h\inℝ^N`$
```math
D^2H_S(I)(h,h)\le4\Big(\sum_kh_k\Big)^2-c\sum_kh_k^2 .
```

*Proof.* $`C\ge1`$ denotes constants which depend only on $`C_0`$; they may change from line to line. Let $`a_k=p(\mu_k)/𝖯'(\mu_k)`$, with the polynomial $`p`$ of Lemma 60.1.

*Step 1 (the weights).* For $`\lambda`$ in the interior of $`G_k`$ let
```math
\varphi_k(\lambda)=|𝖯_{(k)}(\lambda)|\,\frac{\big((\lambda-\lambda_k^-)(\lambda_k^+-\lambda)\big)^{1/2}}{|𝖱(\lambda)|^{1/2}}=\prod_{j\ne k}\frac{|\lambda-\mu_j|}{\big(|\lambda-\lambda_j^-|\,|\lambda-\lambda_j^+|\big)^{1/2}} .
```
Let $`j\ne k`$, and let $`d`$ be the distance of $`\lambda\in G_k`$ from $`G_j`$. Then $`d\le|\lambda-\mu_j|\le d+\gamma_j`$ and $`|\lambda-\lambda_j^-||\lambda-\lambda_j^+|=d(d+\gamma_j)`$. So the factor with the index $`j`$ lies between $`(1+\gamma_j/d)^{-1/2}`$ and $`(1+\gamma_j/d)^{1/2}`$, hence between $`e^{-\gamma_j/(2d)}`$ and $`e^{\gamma_j/(2d)}`$, and $`d\ge\,\mathrm{dist}(G_j,G_k)`$. By (60.7)
```math
\sum_{j\ne k}\frac{\gamma_j}{\mathrm{dist}(G_j,G_k)}\le C_0\Big(\sum_j\gamma_j^2\Big)^{1/2}\Big(\sum_{n\ne0}n^{-2}\Big)^{1/2}\le C,\qquad\text{so}\quad\frac1C\le\varphi_k\le C\ \text{ on }G_k .
```

*Step 2 (the measures $`\sigma_k`$).* Let $`d\alpha_k=((\lambda-\lambda_k^-)(\lambda_k^+-\lambda))^{-1/2}d\lambda`$ on $`G_k`$. The substitution $`\lambda=\frac12(\lambda_k^-+\lambda_k^+)+\frac12\gamma_k\cos\vartheta`$ gives $`\alpha_k(G_k)=\pi`$ and $`\int(\lambda-x)^2d\alpha_k\ge\frac\pi8\gamma_k^2`$ for every real $`x`$. Since $`d\sigma_k=\varphi_kd\alpha_k`$, we get
```math
\sigma_k(G_k)\le\pi C,\qquad\int_{G_k}(\lambda-\mu_k)^2d\sigma_k\ge\frac{\pi\gamma_k^2}{8C},\qquad\text{and by (60.6)}\quad|\rho_k|\ge\frac{\gamma_k^2}{8C^2} .
```

*Step 3 (lower bound by the $`a_k`$).* By the definition of $`\varphi_k`$
```math
|𝖱(\mu_k)|=\frac{(\mu_k-\lambda_k^-)(\lambda_k^+-\mu_k)}{\varphi_k(\mu_k)^2}\,𝖯'(\mu_k)^2\le\tfrac14\gamma_k^2\,C^2\,𝖯'(\mu_k)^2 .
```
So (60.5), with $`\rho_k<0`$ and $`p(\mu_k)^2=a_k^2𝖯'(\mu_k)^2`$, gives
```math
4\Big(\sum_kh_k\Big)^2-D^2H_S(I)(h,h)=16\sum_k|\rho_k|\frac{p(\mu_k)^2}{|𝖱(\mu_k)|}\ge\frac1C\sum_ka_k^2 .\qquad(60.8)
```

*Step 4 ($`h`$ in terms of the $`a_k`$).* The degree of $`p`$ is smaller than $`N`$. So $`p/𝖯=\sum_ka_k/(\lambda-\mu_k)`$ and $`\dot w=(p/𝖯)\,w'=\sum_ka_k𝖯_{(k)}/\sqrt{𝖱}`$. We integrate over $`\Gamma_n`$, $`|n|\le m`$, and contract the circuit to $`G_n`$. By Lemma 60.1
```math
\pi|h_n|\le2\sum_k|a_k||J_{nk}|,\qquad J_{nk}=\int_{G_n}\frac{𝖯_{(k)}(\lambda)}{|𝖱(\lambda)|^{1/2}}\,d\lambda .
```
We have $`|J_{nn}|=\sigma_n(G_n)\le\pi C`$. Let $`k\ne n`$. We have $`𝖯_{(k)}=𝖯/(\lambda-\mu_k)`$, and by (60.3) we may subtract $`𝖯/(\mu_n-\mu_k)`$. Since $`\frac1{\lambda-\mu_k}-\frac1{\mu_n-\mu_k}=\frac{\mu_n-\lambda}{(\lambda-\mu_k)(\mu_n-\mu_k)}`$, $`𝖯=(\lambda-\mu_n)𝖯_{(n)}`$ and $`\gamma_n\le C_0`$, we get
```math
|J_{nk}|=\Big|\int_{G_n}\frac{\mu_n-\lambda}{(\lambda-\mu_k)(\mu_n-\mu_k)}\,\frac{𝖯(\lambda)}{|𝖱(\lambda)|^{1/2}}\,d\lambda\Big|\le\frac{\gamma_n^2\,\sigma_n(G_n)}{\mathrm{dist}(G_n,G_k)^2}\le\frac C{(n-k)^2} .
```
So $`|h_n|\le C\big(|a_n|+\sum_{k\ne n}\frac{|a_k|}{(n-k)^2}\big)`$. The convolution with $`(n^{-2})_{n\ne0}`$ is a bounded operator in $`\ell^2`$. So $`\sum h_n^2\le C\sum a_k^2`$, and (60.8) gives the claim. $`\square`$

### 60.4 Uniform estimates for the gaps

**Lemma 60.4.** *Let $`𝒦\subset\ell^1`$ be a compact set of nonnegative sequences. There is $`C_0`$ such that for all $`u\in L^2`$ with $`I(u)\in𝒦`$ we have $`\mathrm{dist}(G_j,G_k)\ge|j-k|/C_0`$ for all $`j,k\inℤ`$, $`j\ne k`$, and $`\sum_{n\inℤ}\gamma_n^2\le C_0^2`$.*

*Proof.* The set $`𝒬=\{u\in L^2:I(u)\in𝒦\}`$ is compact in $`L^2`$. Indeed, by (S1) with $`m=0`$ it is the image under $`𝒵^{-1}`$ of the set of the sequences $`(e^{i\theta_n}\sqrt{I_n})_n`$ with $`I\in𝒦`$ and real $`\theta_n`$. This set is compact in $`𝔥^0`$, because $`(I,\theta)\mapsto(e^{i\theta_n}\sqrt{I_n})_n`$ is continuous from $`𝒦\times(ℝ/2\piℤ)^{ℤ}`$ to $`𝔥^0`$, by $`|\sqrt a-\sqrt b|^2\le|a-b|`$ and dominated convergence. (This is the properness of $`u\mapsto I(u)`$, [GKP], Proposition 18.2.) By [GKP], Proposition 3.3, $`\sum_n|\lambda_n^\pm-\pi n|^2`$ is bounded on a neighbourhood of every $`u`$, hence on $`𝒬`$. This gives the second claim, because $`\gamma_n\le|\lambda_n^+-\pi n|+|\lambda_n^--\pi n|`$. By the Counting Lemma ([GKP], Lemma 3.2) every $`u`$ has a neighbourhood with a number $`n_0`$ such that $`|\lambda_n^\pm-\pi n|<\frac\pi4`$ for $`|n|>n_0`$ and $`|\lambda_n^\pm|<\pi n_0+\frac\pi4`$ for $`|n|\le n_0`$; the statement remains true if $`n_0`$ is increased. So there is one number $`n_0`$ for all $`u\in𝒬`$. Let $`j\ne k`$. If $`|j|,|k|>n_0`$, then the distance of the gaps is at least $`\pi|j-k|-\frac\pi2\ge\frac\pi2|j-k|`$. If $`|k|\le n_0<|j|`$, then it is at least $`\pi(|j|-n_0)-\frac\pi2\ge\frac\pi2(|j|-n_0)`$, and $`|j-k|\le|j|+n_0\le(2n_0+1)(|j|-n_0)`$. If $`|j|,|k|\le n_0`$, then $`|j-k|\le2n_0`$, and the distance is at least the minimum of the numbers $`\lambda_{n+1}^--\lambda_n^+`$, $`-n_0\le n<n_0`$. These are positive and depend continuously on $`u\in L^2`$ ([GKP], Proposition 5.5), so they have a positive lower bound on $`𝒬`$. $`\square`$

### 60.5 The limit

(i) Let $`I\in\ell^{1,2}_+`$, $`|I|_{1,2}\le M`$, and $`h\in\ell^{1,2}`$. For $`m\ge1`$ let
```math
I^{(m)}_n=I_n+\frac{2^{-|n|}}m,\quad h^{(m)}_n=h_n\quad(|n|\le m),\qquad I^{(m)}_n=h^{(m)}_n=0\quad(|n|>m).
```
Then $`I^{(m)}_n>0`$ for $`|n|\le m`$, $`|I^{(m)}|_{1,2}\le M'=M+\sum\langle n\rangle^22^{-|n|}`$, and $`I^{(m)}\to I`$, $`h^{(m)}\to h`$ in $`\ell^{1,2}`$. The set $`\{I\in\ell^{1,2}_+:|I|_{1,2}\le M'\}`$ is compact in $`\ell^1`$, because it is closed in $`\ell^1`$ and $`\sum_{|n|>l}I_n\le M'l^{-2}`$. By Lemma 60.4 and Proposition 60.3 there is $`c>0`$, which depends only on $`M`$, such that
```math
D^2H_S(I^{(m)})(h^{(m)},h^{(m)})\le4\Big(\sum_nh^{(m)}_n\Big)^2-c\,|h^{(m)}|^2\qquad\text{for all }m\ge1 .
```
By (S4) $`D^2H_S`$ is continuous on $`\ell^{1,2}_+`$ in the norm of the bilinear forms on $`\ell^{1,2}`$. So we get (59.3) for $`m\to\infty`$.

(ii) Let $`𝒦\subset\ell^1_+`$ be compact in $`\ell^1`$, $`I\in𝒦`$ and $`h\in\ell^2`$. With the same definitions the set of all $`I^{(m)}`$, $`I\in𝒦`$, $`m\ge1`$, together with $`𝒦`$, is compact in $`\ell^1`$. (For fixed $`m`$ the map $`I\mapsto I^{(m)}`$ is continuous in $`\ell^1`$, and for $`m\to\infty`$ we have $`\sum_n|I^{(m)}_n-I_n|\le\frac3m+\sup_{J\in𝒦}\sum_{|n|>m}J_n\to0`$, uniformly for $`I\in𝒦`$.) So Lemma 60.4 and Proposition 60.3 give $`D^2H_S^*(I^{(m)})(h^{(m)},h^{(m)})\le-c|h^{(m)}|^2`$ with $`c>0`$, which depends only on $`𝒦`$. By [M2], Theorem 18.3(ii) (for the step to functions of the actions see the Remark in 60.6), $`D^2H_S^*`$ is continuous on $`\ell^1_+`$, with the topology of $`\ell^2`$, in the norm of the bilinear forms on $`\ell^2`$. For $`m\to\infty`$ we get the claim. $`\square`$

### 60.6 On the property (S4)

By [KST], Theorem 2.1 (B3), $`f=H_S\circ𝒵^{-1}`$ is a real analytic function on $`𝔥^1`$ which depends only on the numbers $`|z_n|^2`$, and [KaMo], Theorem 1.1 (B3), says that $`H_S(I)`$ is real analytic on $`\ell^{1,2}_+`$. Since $`\ell^{1,2}_+`$ has no interior points, we recall why there is an analytic extension. Let $`I^0\in\ell^{1,2}_+`$ and $`x^0=(\sqrt{I^0_n})_n`$. We consider $`f`$ only on the real sequences $`x\in𝔥^1`$. It extends to a bounded analytic function on a ball $`B=\{|x-x^0|_1<r\}`$ in the space of all complex sequences $`x`$ with $`\sum\langle n\rangle^2|x_n|^2<\infty`$.

If $`x,x'\in B`$ and $`x_n'=\pm x_n`$ for all $`n`$, then $`f(x)=f(x')`$. Indeed, for fixed signs the set of all $`x\in B`$ with $`x'\in B`$ is convex and open, and it contains with $`x`$ also $`\mathrm{Re}\,x`$. On its real points $`f(x)=f(x')`$, so this is true everywhere, by the identity theorem. For a complex sequence $`I`$ with $`|I-I^0|_{1,2}<r^2`$ we choose $`x_n`$ with $`x_n^2=I_n`$ and $`|x_n-x_n^0|\le|x_n+x_n^0|`$. Then $`|x_n-x_n^0|^2\le|I_n-I_n^0|`$, so $`x\in B`$, and we put $`H_S(I)=f(x)`$. By what we have just seen this does not depend on the choice of the roots. For $`I\in\ell^{1,2}_+`$ we can take $`x_n=\sqrt{I_n}`$, so we get an extension of the given function. It is bounded. It is real for real $`I`$, because then $`\bar x_n=\pm x_n`$ for all $`n`$ and so $`\overline{f(x)}=f(\bar x)=f(x)`$. It is analytic in every finite set of the variables $`I_n`$: near a value $`I_n\ne0`$ we can take the analytic branch of the root which has the value $`x_n`$ at this point, and $`x`$ stays in the open set $`B`$; at $`I_n=0`$ the function is continuous in $`I_n`$, so it is analytic there, too; and a bounded function of finitely many variables which is analytic in each of them is analytic. It is the pointwise limit for $`l\to\infty`$ of the functions which we get if $`I_n`$ is replaced by $`I_n^0`$ for $`|n|>l`$. By Vitali's theorem it is analytic on every complex line, and as it is bounded, it is analytic. If two of these balls intersect, then the segment between their centres contains a common point $`I\in\ell^{1,2}_+`$; the two functions agree at $`I+y`$ for all small $`y\ge0`$ with finitely many $`y_n\ne0`$, so for all small complex $`y`$ of this kind, and by continuity and the identity theorem on the whole intersection. So we have one analytic function $`H_S(I)`$ on a complex neighbourhood of $`\ell^{1,2}_+`$. $`\square`$

The last argument also shows: two analytic functions near a point $`I\in\ell^{1,2}_+`$ which agree on $`\ell^{1,2}_+`$ agree near $`I`$. So the derivatives of $`H_S`$ at the points of $`\ell^{1,2}_+`$ do not depend on the extension. The same is true for $`H_S^*`$ with $`\ell^1_+`$ and $`\ell^2`$.

*Remark.* In the same way one gets the extension of $`H_S^*`$ to a neighbourhood of $`\ell^1_+`$ in $`\ell^2`$ from two other statements in [M2]: $`𝒵`$ extends to a real analytic, injective local diffeomorphism from the space of the periodic distributions with Fourier coefficients in $`\ell^4`$ to $`\ell^4`$ (Theorem 14.1), and $`H_S^*`$, as a function of $`u`$, has a real analytic extension to this space (Theorem 18.3(i)). One replaces $`𝔥^1`$ by $`\ell^4`$ and $`\ell^{1,2}`$ by $`\ell^2`$, and one takes $`I^0\in\ell^1_+`$. Then $`x^0\in𝔥^0`$, so $`x^0`$ is in the image of $`𝒵`$ by (S1) with $`m=0`$. From $`|x_n-x_n^0|^2\le|I_n-I_n^0|`$ one gets $`\sum|x_n-x_n^0|^4\le\sum|I_n-I_n^0|^2`$. That $`f`$ does not depend on the signs of the real numbers $`x_n`$ is clear on $`𝔥^1`$ and follows in $`\ell^4`$ by continuity. For the step from functions of $`u`$ to functions of the actions [M2] refers to the book of B. Grébert and T. Kappeler.
