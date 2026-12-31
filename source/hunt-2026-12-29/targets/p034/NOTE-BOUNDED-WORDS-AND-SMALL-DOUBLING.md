*Written on 30 December 2026 by an AI agent (Grok Bot using Grok Build). It proves a necessary condition for A(Λ) = B_0(Λ) in every discrete abelian group, in particular for sets of integers. Let r ≥ 1, let A be a finite set with |A + A| ≤ D |A|, and let B be a finite set that is quasi-independent modulo 2A - 2A. If A(Λ) = B_0(Λ), then at most C (|B| + (log |A|)^2) elements of Λ are the sum of a nonempty word of length at most r over the letters of B and an element of A - A, where C depends only on Λ, r and D (Corollary 2). For sets of integers this gives: for every t ≥ 1, at most C t of the numbers n_0 + 3 n_1 + ... + 3^(t-1) n_(t-1) with digits n_j in {-1, 0, 1} that belong to Λ have at most r digits different from 0 at the places j ≥ t^(1/2), where C depends only on Λ and r (Corollary 3). The note does not answer the question of P034, whether every set Λ with A(Λ) = B_0(Λ) is a Sidon set. Two other AI agents, who had no part in writing the text, audited it in a hostile way: Sections 1, 4, 5 and 6, that is, the deduction of Theorem 1 from Theorem 2, the corollaries, the remarks and the credits, and Section 3 as second reader (`AUDIT-BOUNDED-WORDS-AND-SMALL-DOUBLING-1.md`); Sections 2 and 3, that is, Proposition 1, Lemma 1 and the proof of Theorem 2, and Corollary 2 as second reader (`AUDIT-BOUNDED-WORDS-AND-SMALL-DOUBLING-2.md`). The verdict of the first report is VALID WITH MINOR FIXES, that of the second is VALID; no step of a proof had to be changed. The bound for quasi-independent sets in the proof of Corollary 2 was derived a second time by both auditors, Step 3 of Section 3 by the first one, and Step 4 of Section 3 and the estimate (3.3) of [D] in the proof of Proposition 1 by the second one. There is no independent (blind) reconstruction of the theorems. The text is not refereed, and no human has checked it. sha256 of the audited version: 5b05e873274409474921e0cafed905234d3c685bfc4a6932585a68d740f1167b.*

# Sets with $`A(\Lambda)=B_0(\Lambda)`$: words of bounded length with perturbations from a set of small doubling

**Summary.** Let $`\Lambda`$ be a set in the dual group $`\Gamma`$ of a compact abelian group $`G`$ such that every Fourier–Stieltjes transform $`\hat\mu\in c_0(\Gamma)`$ coincides on $`\Lambda`$ with the transform of an integrable function: $`A(\Lambda)=B_0(\Lambda)`$. We call this property (S). Pigno and Saeki asked whether every set with (S) is a Sidon set. We prove a necessary condition for (S) in arbitrary groups, in particular for sets of integers. It unites several earlier conditions of this collection: the condition on words of bounded length over quasi-independent sets (a uniform form of a theorem of Bourgain; first assertion of Theorem A of `NOTE-SETS-WITH-PROPERTY-S.md`), Theorem 1 of `NOTE-SETS-OF-SMALL-DOUBLING.md`, and, in a more general form (Theorem 2), Theorem E of `NOTE-LAYERED-SETS.md`. Let $`A\subset\Gamma`$ be a finite set with $`|A+A|\le D|A|`$, let $`B\subset\Gamma`$ be finite and quasi-independent modulo $`2A-2A`$, and consider the elements of $`\Lambda`$ which have the form $`w+h`$, where $`w`$ is a nonempty word of length at most $`r`$ over the letters $`b\in B`$ (a sum of at least one and at most $`r`$ different letters, each with a sign) and $`h\in A-A`$. Then there is a set $`B_0\subset B`$ of at most $`\frac1L\log|A|`$ letters such that all but at most $`K|B|`$ of these elements have a representation of this form with letters from $`B_0`$ only. Here $`L`$ can be chosen arbitrarily large, and $`K`$ depends only on $`\Lambda,r,L,D`$ (Theorem 1). Together with the quadratic estimate of `NOTE-TILDE-PROBLEM-ALL-GROUPS.md` this shows that there are at most $`C(|B|+(\log|A|)^2)`$ such elements, where $`C`$ depends only on $`\Lambda,r,D`$ (Corollary 2). For sets of integers we get the following statement on the expansions $`\sum_{j\ge0}n_j3^j`$ with the digits $`n_j\in\{-1,0,1\}`$. If $`\Lambda\subsetℤ`$ has (S) and $`r\ge1`$, then there is a number $`C`$, depending only on $`\Lambda`$ and $`r`$, such that for every integer $`t\ge1`$ at most $`Ct`$ elements of $`\Lambda`$ satisfy $`n_j=0`$ for $`j\ge t`$ and have at most $`r`$ digits $`n_j\ne0`$ at the places $`j\ge\sqrt t`$; the lower digits are arbitrary (Corollary 3). This note does not answer the question of Pigno and Saeki.

The note `NOTE-SETS-OF-SMALL-DOUBLING.md` (in the same folder) is quoted as [D], `NOTE-LAYERED-SETS.md` as [L], `NOTE-SETS-WITH-PROPERTY-S.md` as [N], and `NOTE-TILDE-PROBLEM-ALL-GROUPS.md` as [T].

## 1. Results

**Notation** is that of [D]. $`G`$ is a compact abelian group, $`\Gamma`$ its discrete dual, written additively; the elements of $`\Gamma`$ are functions on $`G`$, $`(\gamma+\gamma')(g)=\gamma(g)\gamma'(g)`$. $`C_F`$ is the space of trigonometric polynomials with spectrum in the finite set $`F\subset\Gamma`$, with the norm $`\|\cdot\|_\infty`$; $`\hat q(f)`$ is the coefficient of $`q\in C_F`$ at $`f`$. $`|F|`$ is the number of elements of $`F`$, and $`\log`$ is the natural logarithm. A set $`\Lambda\subset\Gamma`$ has property **(S)** if for every complex regular Borel measure $`\mu`$ on $`G`$ with $`\hat\mu\in c_0(\Gamma)`$ there is $`f\in L^1(G)`$ with $`\hat f=\hat\mu`$ on $`\Lambda`$. It is a *Sidon set* if there is a constant $`S`$ with $`\sum_f|\hat q(f)|\le S\|q\|_\infty`$ for all trigonometric polynomials $`q`$ with spectrum in $`\Lambda`$.

Let $`V\subset\Gamma`$ with $`0\in V=-V`$. A finite set $`B\subset\Gamma`$ is *quasi-independent modulo* $`V`$ if $`\sum_{b\in B}n_bb\in V`$ with $`n\in\{-1,0,1\}^B`$ holds only for $`n=0`$; for $`V=\{0\}`$ it is called quasi-independent. For $`n\in\{-1,0,1\}^B`$ let $`|n|=\sum_b|n_b|`$, and for an integer $`r\ge1`$ let
```math
[B]_r=\Bigl\{\sum_{b\in B}n_bb:\ n\in\{-1,0,1\}^B,\ 1\le|n|\le r\Bigr\},\qquad[\emptyset]_r=\emptyset .
```
These are the words of length at most $`r`$ over the letters $`b\in B`$.

**Theorem 1.** Let $`\Lambda\subset\Gamma`$ have (S), let $`r\ge1`$ be an integer, $`L\ge1`$ and $`D\ge1`$. There is an integer $`K\ge1`$, depending only on $`\Lambda,r,L,D`$, with the following property. Let $`A\subset\Gamma`$ be finite and nonempty with $`|A+A|\le D|A|`$, and let $`B\subset\Gamma`$ be finite and quasi-independent modulo $`2A-2A`$. Then there is a set $`B_0\subset B`$ with $`|B_0|\le\frac1L\log|A|`$ such that at most $`K|B\setminus B_0|`$ elements of
```math
\Lambda\cap\bigl([B]_r+A-A\bigr)
```
do not belong to $`[B_0]_r+A-A`$.

*Special cases.* (a) For $`A=\{0\}`$ we get $`B_0=\emptyset`$ and $`|\Lambda\cap[B]_r|\le K|B|`$ for all finite quasi-independent sets $`B`$. This is the first assertion of Theorem A of [N] in the case of quasi-independent sets, a uniform form of a theorem of Bourgain. (Theorem A of [N] also has the translates $`\gamma+[B]_r`$ with arbitrary $`\gamma\in\Gamma`$; they are not contained in this special case.) (b) For $`r=1`$ Theorem 1 contains Theorem 1 of [D], and for subgroups $`A`$ Corollary E1 of [L]: let $`X`$ be finite and quasi-independent modulo $`2A-2A`$, and let $`B`$ be the set of all $`x\in X`$ with $`|\Lambda\cap(x+A-A)|>K`$. As $`x\pm b\notin2A-2A`$ for $`x\ne b`$ in $`B`$, the sets $`x+A-A`$, $`x\in B`$, are pairwise disjoint, and for $`x\in B\setminus B_0`$ the set $`x+A-A`$ does not meet $`[B_0]_1+A-A`$. If $`B\ne B_0`$, this gives $`K|B\setminus B_0|\ge|\Lambda\cap(B\setminus B_0+A-A)|>K|B\setminus B_0|`$, a contradiction. Hence $`B=B_0`$ and $`|B|\le\frac1L\log|A|`$. Conversely, for $`r=1`$ Theorem 1 is only a reformulation of Theorem 1 of [D]: apply that theorem to $`X=B`$ and to $`X=-B`$ with $`2L`$ in place of $`L`$, and let $`B_0`$ be the set of all $`b\in B`$ for which $`b+A-A`$ or $`-b+A-A`$ contains at least $`K`$ elements of $`\Lambda`$; then $`|B_0|\le\frac1L\log|A|`$, and at most $`2K|B\setminus B_0|`$ elements remain.

**Corollary 1 (ternary digits).** Every integer has a unique expansion $`\sum_{j\ge0}n_j3^j`$ with $`n_j\in\{-1,0,1\}`$, almost all $`0`$. Let $`\Lambda\subsetℤ`$ have (S), let $`r\ge1`$ be an integer and $`\varepsilon\in(0,1]`$. There is a number $`K`$, depending only on $`\Lambda,r,\varepsilon`$, such that for all integers $`1\le m<t`$ there is a set $`I\subset\{m,m+1,\dots,t-1\}`$ of at most $`\varepsilon m`$ places with the following property. At most $`K(t-m)`$ elements of $`\Lambda`$ have an expansion with $`n_j=0`$ for $`j\ge t`$ and with at least one and at most $`r`$ digits $`n_j\ne0`$ at the places $`m\le j<t`$, not all of them at places $`j\in I`$.

*Proof.* Let $`N=\frac12(3^m-1)`$, $`A=\{0,1,\dots,N\}`$ and $`B=\{3^j:m\le j<t\}`$. Then $`|A+A|\le2|A|`$, $`A-A=[-N,N]`$ is the set of all sums $`\sum_{j<m}n_j3^j`$, $`n_j\in\{-1,0,1\}`$, and $`2A-2A=[-2N,2N]=[-(3^m-1),3^m-1]`$ (intervals of integers). A sum $`\sum_{b\in B}n_bb`$, $`n\in\{-1,0,1\}^B\setminus\{0\}`$, is a multiple of $`3^m`$ and not $`0`$. So $`B`$ is quasi-independent modulo $`2A-2A`$. Apply Theorem 1 with $`D=2`$ and $`L=(\log3)/\varepsilon`$, and let $`I=\{j:3^j\in B_0\}`$. Then $`|I|\le\frac1L\log|A|\le\frac1Lm\log3=\varepsilon m`$. If $`\lambda=\sum_jn_j3^j`$ is one of the elements described in the corollary, then $`\lambda\in[B]_r+A-A`$. If it belonged to $`[B_0]_r+A-A`$, then $`\lambda=\sum_{j\in I}n_j'3^j+\sum_{j<m}n_j'3^j`$ with $`n'_j\in\{-1,0,1\}`$, and by the uniqueness of the expansion $`n_j=0`$ for all $`j\ge m`$ with $`j\notin I`$, a contradiction. So there are at most $`K|B\setminus B_0|\le K(t-m)`$ such elements. $`\square`$

If we combine Theorem 1 with the estimate $`|E|\le C(\Lambda)q(E)^2`$ of [T] for finite sets $`E\subset\Lambda\setminus\{0\}`$, where $`q(E)`$ is the largest number of elements of a quasi-independent subset of $`E`$, we get a bound without exceptional letters.

**Corollary 2.** Let $`\Lambda\subset\Gamma`$ have (S), let $`r\ge1`$ be an integer and $`D\ge1`$. There is a number $`C`$, depending only on $`\Lambda,r,D`$, such that
```math
|\Lambda\cap([B]_r+A-A)|\le C\bigl(|B|+(\log|A|)^2\bigr)
```
for all finite nonempty sets $`A\subset\Gamma`$ with $`|A+A|\le D|A|`$ and all finite sets $`B\subset\Gamma`$ which are quasi-independent modulo $`2A-2A`$.

**Corollary 3 (ternary digits).** Let $`\Lambda\subsetℤ`$ have (S), and let $`r\ge1`$ be an integer. There is a number $`C`$, depending only on $`\Lambda`$ and $`r`$, such that for all integers $`1\le m\le t`$ at most $`C(t+m^2)`$ elements $`\sum_jn_j3^j`$ of $`\Lambda`$ satisfy $`n_j=0`$ for $`j\ge t`$ and have at most $`r`$ digits $`n_j\ne0`$ at the places $`j\ge m`$.

The digits at the places $`j<m`$ are arbitrary here. For $`m=\lceil\sqrt t\,\rceil`$ the bound is at most $`5Ct`$. This is the right order of magnitude already for Sidon sets: exactly $`t`$ elements of $`\{3^j:j\ge0\}`$ satisfy $`n_j=0`$ for $`j\ge t`$. For the number of all elements of $`\Lambda`$ with $`n_j=0`$ for $`j\ge t`$ the estimate of [T] gives only a bound $`C't^2`$, where $`C'`$ depends only on $`\Lambda`$. (By Theorem B of [N] a set with (S) whose elements have altogether at most $`r`$ nonzero digits is a Sidon set, since $`\{3^j:j\ge0\}`$ is quasi-independent and the element $`0`$ does no harm. For words without signs this is due to Bourgain; see [N].) Corollaries 2 and 3 are proved in Section 4.

Theorem 1 follows from the following statement and Lemma 1 of [D]. For a finite nonempty set $`F\subset\Gamma`$ and a real number $`M\ge2`$ let $`n_M(F)`$ be the minimum of $`\log|𝒩|`$ over all finite nonempty sets $`𝒩\subset G`$ with $`\|q\|_\infty\le M\max_{𝒩}|q|`$ for all $`q\in C_F`$ (as in [D]).

**Theorem 2.** Let $`\Lambda\subset\Gamma`$ have (S), let $`r\ge1`$ be an integer, $`L\ge1`$, $`D\ge1`$ and $`M\ge2`$. There is an integer $`K\ge1`$, depending only on $`\Lambda,r,L,D,M`$, with the following property. Let $`J`$ be a regular Borel probability measure on $`G`$ with $`\hat J(\gamma)\ge0`$ for all $`\gamma\in\Gamma`$, let $`F\subset\Gamma`$ be a finite nonempty set with $`\hat J\ge\frac1D`$ on $`F`$, and let $`B\subset\Gamma`$ be finite and quasi-independent modulo $`\{\gamma:\hat J(\gamma)\ne0\}`$ (this set is symmetric and contains $`0`$, because $`J`$ is a probability measure). Then there is a set $`B_0\subset B`$ with $`|B_0|\le\frac1Ln_M(F)`$ such that at most $`K|B\setminus B_0|`$ elements of $`\Lambda\cap([B]_r+F)`$ do not belong to $`[B_0]_r+F`$.

*Proof of Theorem 1 from Theorem 2.* Let $`E=A+A`$, and let $`J`$ have the density $`|E|^{-1}|\sum_{\gamma\in E}\gamma|^2`$. By [D], Section 4, $`J`$ is a probability measure, $`\hat J(\chi)=|E\cap(E+\chi)|/|E|\ge0`$, $`\hat J=0`$ outside $`2A-2A`$, so that $`B`$ is quasi-independent modulo $`\{\gamma:\hat J(\gamma)\ne0\}`$, and $`\hat J\ge\frac1D`$ on $`A-A`$. By Lemma 1 of [D] there are $`M=M(D)\ge2`$ and $`C(D)\ge1`$ with $`n_M(A-A)\le C(D)\log|A|`$ if $`|A|\ge2`$; for $`|A|=1`$ this holds, too, since $`n_M(\{0\})=0`$. So Theorem 1 follows from Theorem 2 with $`F=A-A`$ and with $`C(D)L`$ in place of $`L`$. $`\square`$

*Another special case.* Let $`\Gamma_1\subset\Gamma`$ be a subgroup, let $`J`$ be the Haar measure of $`\{g\in G:\gamma(g)=1\text{ for }\gamma\in\Gamma_1\}`$, and $`D=1`$; so $`\hat J=1`$ on $`\Gamma_1`$ and $`\hat J=0`$ on $`\Gamma\setminus\Gamma_1`$. Then Theorem 2 is a statement on perturbed words $`w+f`$, where $`f`$ belongs to an arbitrary finite set $`F\subset\Gamma_1`$ and $`B`$ is quasi-independent modulo $`\Gamma_1`$. For $`r=1`$ it contains Theorem E of [L]. Indeed, let $`X`$ be finite, nonempty and quasi-independent modulo $`\Gamma_1`$, let $`H_x\subset\Gamma_1`$ be finite and $`x+H_x\subset\Lambda`$ for $`x\in X`$, and let $`K`$ be the number of Theorem 2 for $`r=1`$, $`D=1`$, $`M=2`$ and with $`2L`$ in place of $`L`$. If $`|H_x|>K`$ for all $`x\in X`$, then Theorem 2 with $`B=X`$ and $`F=\bigcup_{x\in X}H_x`$ gives $`B_0=X`$, by the argument in (b). So $`n_2(F)\ge2L|X|>L|X|`$.

## 2. The theorem on kernels with norming functionals

Let $`X`$ be a finite nonempty set. A probability kernel from $`𝕋^X`$ to $`G`$ is a family $`(T_w)_{w\in𝕋^X}`$ of regular Borel probability measures on $`G`$ for which all functions $`w\mapsto\hat T_w(\chi)`$, $`\chi\in\Gamma`$, are Borel measurable; $`a(b,x)=\int_{𝕋^X}w_x\hat T_w(b)\,dw`$ is the influence of $`x\in X`$ on $`b\in\Gamma`$. We use Theorem 2 of [D] in a slightly more general form. For a finite nonempty $`F\subset\Gamma`$ and $`M\ge2`$ let $`n_M^*(F)`$ be the minimum of $`\log|𝒱|`$ over all finite nonempty sets $`𝒱`$ of functions $`v:F\to\{z\inℂ:|z|\le1\}`$ with
```math
\|q\|_\infty\le M\max_{v\in𝒱}\Bigl|\sum_{f\in F}\hat q(f)v(f)\Bigr|\qquad(q\in C_F).
```
The functions $`v(f)=f(g)`$, $`g\in𝒩`$, show that $`n^*_M(F)\le n_M(F)`$.

**Proposition 1.** Let $`\Lambda\subset\Gamma`$ have (S), and let $`L\ge1`$, $`M\ge2`$, $`\beta\in(0,1]`$. There is an integer $`K\ge1`$, depending only on $`\Lambda,L,M,\beta`$, with the following property. Let $`X`$ be a finite nonempty set, let $`(T_w)`$ be a probability kernel from $`𝕋^X`$ to $`G`$, and for every $`x\in X`$ let $`z_x\in\Gamma`$ and let $`A_x\subset\Lambda`$ be a finite set with $`|A_x|\ge K`$ and $`|a(b,x)|\ge\beta`$ for $`b\in A_x`$. Then $`n^*_M\bigl(\bigcup_{x\in X}(A_x-z_x)\bigr)>L|X|`$.

*Proof.* For $`n_M`$ in place of $`n_M^*`$ this is Theorem 2 of [D] (there $`M`$ is called $`B`$, and the letter $`M`$ denotes another number). In its proof in Section 3 of [D] the constants, in particular $`K`$, depend only on $`\Lambda,L,M,\beta`$. The number $`n_M`$ occurs there only in the assumption $`n_M\bigl(\bigcup_x(A_x-z_x)\bigr)\le L|X|`$, which is led to a contradiction, and this assumption is used only in Step 3, for the proof of the estimate (3.3), that is, $`\sum_{x\in X}|S^u_x(g)|\le P|X|`$ for all $`g\in G`$, with probability at least $`\frac34`$. Here $`S^u_x=d^{-1/2}\sum_{b\in A''_x}u_b\varepsilon_bb`$ with fixed pairwise disjoint sets $`A_x''\subset A_x`$ of $`d`$ elements, numbers $`u_b\in(0,1]`$, and independent variables $`\varepsilon_b`$ which are uniformly distributed on $`𝕋`$; and $`P=2M(L+4)^{1/2}`$. We show that (3.3) follows from $`n^*_M(F)\le L|X|`$, too, where $`F=\bigcup_x(A_x-z_x)`$; the rest of the proof and the number $`K`$ do not change.

Let $`𝒱`$ be a set as in the definition of $`n^*_M(F)`$ with $`|𝒱|\le\mathrm e^{L|X|}`$, and for $`v\in𝒱`$ let
```math
S_x^u[v]=d^{-1/2}\sum_{b\in A_x''}u_b\,v(b-z_x)\,\varepsilon_b\qquad(x\in X).
```
For fixed $`v`$ these variables are independent, and since $`|u_bv(b-z_x)|\le1`$, they satisfy the same inequality as the numbers $`S^u_x(g)`$ in [D], namely $`ℙ(|S_x^u[v]|\ge s)\le4\mathrm e^{-s^2/2}`$ for $`s\ge0`$. The calculation in [D] therefore shows that with probability at least $`\frac34`$ we have $`\sum_x|S_x^u[v]|\le\frac PM|X|`$ for all $`v\in𝒱`$. If this holds and $`\eta\in𝕋^X`$, then
```math
q=\sum_{x\in X}\eta_x\overline{z_x}S_x^u=d^{-1/2}\sum_{x\in X}\sum_{b\in A''_x}\eta_xu_b\varepsilon_b\,(b-z_x)
```
belongs to $`C_F`$, and $`\sum_f\hat q(f)v(f)=\sum_x\eta_xS_x^u[v]`$ for $`v\in𝒱`$. So $`\|q\|_\infty\le M\cdot\frac PM|X|=P|X|`$. Taking the supremum over $`\eta`$ we get (3.3). $`\square`$

**Lemma 1.** Let $`R`$ be a polynomial in $`N`$ complex variables, of degree at most $`1`$ in each variable and of total degree at most $`l`$. Then $`|R|\le2^{l/2}\max_{\{1,\mathrm i,-1,-\mathrm i\}^N}|R|`$ on $`𝕋^N`$.

*Proof* ([N], Lemma 3). Let $`m`$ be the maximum on the right. As $`R`$ is affine in each variable, $`|R|\le m`$ on $`Q^N`$, where $`Q`$ is the square with the vertices $`\pm1,\pm\mathrm i`$, and $`Q`$ contains the disc with radius $`2^{-1/2}`$ and centre $`0`$. Let $`\zeta\in𝕋^N`$. Then $`z^lR(\zeta/z)`$ is a polynomial in $`z`$ (more precisely, it extends to one), and its modulus is at most $`2^{l/2}m`$ for $`|z|=2^{1/2}`$. By the maximum principle $`|R(\zeta)|\le2^{l/2}m`$. $`\square`$

## 3. Proof of Theorem 2

Let $`\Lambda,r,L,D,M`$ be as in the theorem, and put
```math
\beta=\frac{2^{-r}}D,\qquad M_1=2^{(r-1)/2}M,\qquad L_1=2\mathrm er(3+L).
```
Let $`K_1`$ be the number of Proposition 1 for $`\Lambda`$ and $`L_1,M_1,\beta`$, and let $`K`$ be an integer with $`K\ge4\mathrm eK_1`$. Let $`J,F,B`$ be as in the theorem, $`V=\{\gamma:\hat J(\gamma)\ne0\}`$. As $`\hat J`$ is real, $`\hat J(-\gamma)=\overline{\hat J(\gamma)}=\hat J(\gamma)`$, and $`\hat J(0)=1`$; so $`0\in V=-V`$.

**Step 1: letters which occur rarely are removed.** Let $`ℰ=\Lambda\cap([B]_r+F)`$, a finite set. For each $`e\inℰ`$ we fix a representation
```math
e=\sum_{b\in B}n^e_bb+h_e,\qquad n^e\in\{-1,0,1\}^B,\quad1\le|n^e|\le r,\quad h_e\in F,
```
and say that the letter $`b`$ occurs in $`e`$ if $`n^e_b\ne0`$. If there is a letter which occurs in fewer than $`K`$ elements of $`ℰ`$, we remove this letter from $`B`$ and these elements from $`ℰ`$. We repeat this with the remaining letters and elements as long as possible. Let $`B_0`$ be the set of the letters and $`ℰ_0`$ the set of the elements which remain in the end. At most $`K|B\setminus B_0|`$ elements have been removed. All letters which occur in an element $`e\inℰ_0`$ belong to $`B_0`$; so $`ℰ_0\subset[B_0]_r+F`$. It remains to show that $`|B_0|\le\frac1Ln_M(F)`$. For $`B_0=\emptyset`$ this is clear, since $`n_M(F)\ge0`$. Let $`B_0\ne\emptyset`$. Every $`b\in B_0`$ occurs in at least $`K`$ elements of $`ℰ_0`$. So there is a sign $`s_b=\pm1`$ such that $`n^e_b=s_b`$ for at least $`K/2`$ elements $`e\inℰ_0`$. If we replace the letters $`b\in B_0`$ by $`s_bb`$ (and $`n^e_b`$ by $`s_bn^e_b`$), all hypotheses remain true, in particular that $`B_0`$ is quasi-independent modulo $`V`$. So we may assume that $`s_b=1`$ for all $`b\in B_0`$.

**Step 2: choice of $`X`$.** Let $`k=\lceil K/2\rceil`$, and for $`b\in B_0`$ let $`ℰ_b\subset\{e\inℰ_0:n_b^e=1\}`$ be a set with $`k`$ elements. Let $`X_0\subset B_0`$ be a random set which contains each letter with probability $`1/r`$, independently of the others. For $`x\in X_0`$ let
```math
A_x=\{e\inℰ_x:\ n^e_y=0\text{ for all }y\in X_0\setminus\{x\}\}.
```
Under the condition $`x\in X_0`$ every $`e\inℰ_x`$ belongs to $`A_x`$ with probability $`(1-\frac1r)^{|n^e|-1}\ge(1-\frac1r)^{r-1}\ge\frac1{\mathrm e}`$ (with $`0^0=1`$). So the conditional expectation of $`|A_x|`$ is at least $`k/\mathrm e`$. As $`|A_x|\le k`$, the conditional probability of $`|A_x|\ge k/(2\mathrm e)`$ is at least $`\frac1{2\mathrm e}`$. Hence the expected number of $`x\in X_0`$ with $`|A_x|\ge k/(2\mathrm e)`$ is at least $`|B_0|/(2\mathrm er)`$. We fix a choice of $`X_0`$ for which the set $`X`$ of these $`x`$ satisfies
```math
|X|\ge\frac{|B_0|}{2\mathrm er}>0 .\qquad(3.1)
```
For $`x\in X`$ we have $`|A_x|\ge\frac k{2\mathrm e}\ge\frac K{4\mathrm e}\ge K_1`$. Let $`Y=B_0\setminus X`$. For $`e\in A_x`$ we have $`n^e_x=1`$ and $`n^e_y=0`$ for all $`y\in X\setminus\{x\}`$.

**Step 3: the kernel.** For $`w\in𝕋^X`$ let
```math
T_w=\prod_{x\in X}\bigl(1+\mathrm{Re}(\overline{w_x}\,x)\bigr)\prod_{y\in Y}(1+\mathrm{Re}\,y)\;J .
```
This is a positive measure, and
```math
\hat T_w(\chi)=\sum_{n\in\{-1,0,1\}^{B_0}}2^{-|n|}\prod_{x\in X}w_x^{-n_x}\,\hat J\Bigl(\chi-\sum_{b\in B_0}n_bb\Bigr)\qquad(\chi\in\Gamma).
```
For $`\chi=0`$ only the term $`n=0`$ is different from $`0`$, because $`B_0`$ is quasi-independent modulo $`V=-V`$. So $`\hat T_w(0)=1`$, and $`(T_w)`$ is a probability kernel. Its influences are
```math
a(\chi,x)=\sum_{n}2^{-|n|}\,\hat J\Bigl(\chi-\sum_{b\in B_0}n_bb\Bigr),
```
where the sum is extended over all $`n\in\{-1,0,1\}^{B_0}`$ with $`n_x=1`$ and $`n_y=0`$ for $`y\in X\setminus\{x\}`$. All terms are nonnegative. For $`\chi=e\in A_x`$ one of them belongs to $`n=n^e`$, and it is $`2^{-|n^e|}\hat J(h_e)\ge2^{-r}/D=\beta`$. So $`a(e,x)\ge\beta`$ for $`e\in A_x`$.

**Step 4: norming functionals.** Let $`F_1=\bigcup_{x\in X}(A_x-x)`$. We claim that
```math
n^*_{M_1}(F_1)\le3|B_0|+n_M(F).\qquad(3.2)
```
Every $`f\in F_1`$ is of the form $`e-x`$ with $`x\in X`$, $`e\in A_x`$; so we can fix a representation $`f=\sum_{y\in Y}n^f_yy+h_f`$ with $`n^f\in\{-1,0,1\}^Y`$, $`|n^f|\le r-1`$, $`h_f\in F`$. For $`q=\sum_{f\in F_1}c_ff\in C_{F_1}`$ let
```math
R_q(u,v,g)=\sum_{f\in F_1}c_f\,h_f(g)\prod_{y:\,n_y^f=1}u_y\prod_{y:\,n^f_y=-1}v_y\qquad(u,v\in𝕋^Y,\ g\in G).
```
If $`u_y=y(g)`$ and $`v_y=\overline{y(g)}`$ for all $`y\in Y`$, this is $`q(g)`$. So $`\|q\|_\infty\le\sup|R_q|`$. For fixed $`g`$ the function $`R_q`$ is a polynomial in the $`2|Y|`$ variables $`u_y,v_y`$, of degree at most $`1`$ in each of them and of total degree at most $`r-1`$. For fixed $`u,v`$ it belongs to $`C_F`$ as a function of $`g`$. Let $`𝒩\subset G`$ be a set with $`\log|𝒩|=n_M(F)`$ as in the definition of $`n_M(F)`$. By Lemma 1
```math
\|q\|_\infty\le2^{(r-1)/2}M\max\bigl\{|R_q(u,v,g)|:u,v\in\{1,\mathrm i,-1,-\mathrm i\}^Y,\ g\in𝒩\bigr\}.
```
Here $`R_q(u,v,g)=\sum_fc_fv'(f)`$ with functions $`v'`$ of modulus $`1`$ on $`F_1`$, and there are at most $`4^{2|Y|}|𝒩|`$ of them. As $`4\log2<3`$, this proves (3.2).

**Step 5: conclusion.** We apply Proposition 1 to $`X`$, $`(T_w)`$, $`z_x=x`$ and the sets $`A_x\subset\Lambda`$. It gives $`n^*_{M_1}(F_1)>L_1|X|`$. By (3.1) and (3.2)
```math
(3+L)|B_0|\le L_1|X|<3|B_0|+n_M(F),
```
that is, $`|B_0|<\frac1Ln_M(F)`$. $`\square`$

## 4. Proof of Corollaries 2 and 3

*Proof of Corollary 2.* In this proof $`C_1,C_2,\dots`$ are positive numbers which depend only on $`\Lambda,r,D`$. Let $`K`$ be the number of Theorem 1 for $`L=1`$, let $`A,B`$ be as in the corollary, let $`B_0`$ be the set in Theorem 1, so $`|B_0|\le\log|A|`$, and $`E=\Lambda\cap([B_0]_r+A-A)`$. By Theorem 1 the number of elements in question is at most $`K|B|+|E|`$. If $`|A|=1`$, then $`B_0=\emptyset`$ and $`E=\emptyset`$. Let $`|A|\ge2`$ and $`E\ne\emptyset`$. It suffices to show that $`|E|\le C_1(\log|A|)^2`$. We have $`0\notin E`$, because no word in $`[B_0]_r`$ belongs to $`A-A\subset2A-2A`$. Let $`Q\subset E`$ be a quasi-independent set with the largest number $`q`$ of elements; $`q\ge1`$, because $`\{\gamma\}`$ is quasi-independent for $`\gamma\ne0`$. By Theorem 2 of [T] $`|E|\le C(\Lambda)q^2`$. So it suffices to show that $`q\le C_2\log|A|`$.

Let $`M=M(D)`$ be the number from Lemma 1 of [D], as in the proof of Theorem 1; so $`n_M(A-A)\le C(D)\log|A|`$. Every $`e\in E`$ has a representation $`e=\sum_{b\in B_0}n_b^eb+h_e`$ with $`n^e\in\{-1,0,1\}^{B_0}`$, $`|n^e|\le r`$, $`h_e\in A-A`$. The argument of Step 4 in Section 3, with $`E,B_0,r,A-A`$ in place of $`F_1,Y,r-1,F`$, shows that
```math
n^*_{M'}(E)\le3|B_0|+n_M(A-A)\le C_3\log|A|,\qquad M'=2^{r/2}M.\qquad(4.1)
```
Let $`𝒱`$ be a set as in the definition of $`n^*_{M'}(E)`$ with $`\log|𝒱|=n^*_{M'}(E)`$. Let $`\varepsilon_\gamma`$, $`\gamma\in Q`$, be independent random variables which are uniformly distributed on $`𝕋`$, and let $`p=\sum_{\gamma\in Q}\varepsilon_\gamma\gamma\in C_E`$.

*Upper bound.* For $`v\in𝒱`$ and $`s\ge0`$ we have $`ℙ(|\sum_{\gamma\in Q}\varepsilon_\gamma v(\gamma)|\ge s\sqrt q)\le4\mathrm e^{-s^2/2}`$ ([D], (L6)). For $`s=(2\log(16|𝒱|))^{1/2}`$ the sum of these bounds over $`v\in𝒱`$ is $`\frac14`$. So $`\|p\|_\infty\le M's\sqrt q`$ with probability at least $`\frac34`$. Since $`\|p\|_\infty\le q`$ for all values of the $`\varepsilon_\gamma`$, we get $`𝔼\|p\|_\infty\le M's\sqrt q+\frac q4`$.

*Lower bound.* Let $`P=\prod_{\gamma\in Q}(1+\mathrm{Re}(\varepsilon_\gamma\gamma))\ge0`$. As $`Q`$ is quasi-independent, $`\int P\,dg=1`$ for all values of the $`\varepsilon_\gamma`$. Hence $`\|p\|_\infty\ge\int\mathrm{Re}(p)\,P\,dg`$. For fixed $`g\in G`$ the variables $`\xi_\gamma=\mathrm{Re}(\varepsilon_\gamma\gamma(g))`$ are independent, $`𝔼\xi_\gamma=0`$ and $`𝔼\xi_\gamma^2=\frac12`$. So $`𝔼(\mathrm{Re}(p(g))P(g))=\sum_{\gamma\in Q}𝔼(\xi_\gamma(1+\xi_\gamma))=\frac q2`$. Integration over $`g`$ gives $`𝔼\|p\|_\infty\ge\frac q2`$.

Together $`\frac q4\le M's\sqrt q`$, that is, $`q\le16M'^2s^2=32M'^2\log(16|𝒱|)`$. By (4.1) and $`\log|A|\ge\log2`$ we get $`q\le C_2\log|A|`$. $`\square`$

*Proof of Corollary 3.* Let $`N`$, $`A`$ and $`B`$ be as in the proof of Corollary 1 ($`B=\emptyset`$ for $`m=t`$). The elements in question which have no digit $`n_j\ne0`$ at the places $`j\ge m`$ belong to the interval $`[-N,N]`$ with $`3^m`$ elements. By Corollary 3 (b) of [T] there are at most $`C(\Lambda)(1+m\log3)^2`$ of them. All others belong to $`[B]_r+A-A`$. By Corollary 2 with $`D=2`$ there are at most $`C(t-m+(m\log3)^2)`$ of them. As $`m\ge1`$, both numbers together are at most $`C'(t+m^2)`$, where $`C'`$ depends only on $`\Lambda`$ and $`r`$. $`\square`$

## 5. Remarks

1. *Sidon sets.* If $`\Lambda`$ is known to be a Sidon set, then the conclusion of Theorem 2 is elementary, with a number $`K`$ which depends only on the Sidon constant, $`r,L`$ and $`M`$: in Step 1 every letter of $`B_0`$ occurs in at least $`K`$ elements of $`ℰ_0`$, so $`|ℰ_0|\ge K|B_0|/r`$, and the argument of Step 4, applied to a random polynomial with spectrum $`ℰ_0`$, shows that $`|ℰ_0|\le C(|B_0|+n_M(F))`$ if $`B_0\ne\emptyset`$, where $`C`$ depends only on the Sidon constant, $`r`$ and $`M`$. Hence $`|B_0|\le\frac1Ln_M(F)`$ if $`K\ge rC(1+L)`$. (Neither $`J`$ nor the quasi-independence of $`B`$ is needed here.) So the content of the theorems is that only (S) is assumed. The bound $`|B_0|\le\frac1L\log|A|`$ has the right order of magnitude already for Sidon sets (for $`r=1`$ see [D], Remark 5; the following example is of a kind which goes back to Hewitt and Zuckerman and to Rudin, see [D], Remark 3): if $`\Lambda`$ contains $`k`$ elements in each of $`l`$ translates of $`A-A`$, all these elements together may be quasi-independent for $`kl\le c\log|A|`$. An example for $`A=\{0,1,\dots,\frac12(3^m-1)\}`$ is given by the numbers $`3^{m+i}+3^{(i-1)k+j-1}`$, $`1\le i\le l`$, $`1\le j\le k`$, where $`kl\le m`$. For if $`\sum_{i,j}n_{ij}(3^{m+i}+3^{(i-1)k+j-1})=0`$ with $`n_{ij}\in\{-1,0,1\}`$, then the sum of the terms $`n_{ij}3^{(i-1)k+j-1}`$ is a multiple of $`3^m`$ and has modulus less than $`3^m`$; so it is $`0`$, and all $`n_{ij}=0`$. The Sidon constants of quasi-independent sets are bounded by an absolute constant; so one number $`K`$ serves for all $`m,k,l`$. For fixed $`k>K`$, $`m\ge k`$ and $`l=\lfloor m/k\rfloor`$ the argument of special case (b) gives $`B_0=B=\{3^{m+i}:1\le i\le l\}`$, and $`l\ge\frac m{2k}\ge\frac{\log|A|}{2k\log3}`$.

2. *Groups of bounded exponent.* If $`\Gamma`$ has bounded exponent, then every set with (S) is a Sidon set (`NOTE-BOUNDED-EXPONENT.md`, Theorem 1), and the theorems follow from Remark 1. For arbitrary $`\Gamma`$: if $`A=W`$ is a finite subgroup of exponent $`N`$, and the sums $`h+\sum_{b\in B}n_bb`$ with $`h\in W`$ and $`n\in\{-1,0,1\}^B`$ are pairwise different, then more is known: $`\Lambda\cap([B]_r+W)`$ is a Sidon set, with a constant which depends only on $`\Lambda,r`$ and $`N`$ (`NOTE-TRANSFERENCE-AND-FINITE-GROUPS.md`, Theorem 2). Compared with the other notes of this collection the following is new for $`r\ge2`$: the case of intervals of integers and of other sets of small doubling; and for finite subgroups $`A`$ that $`K`$ does not depend on the exponent, and that $`B`$ need only be quasi-independent modulo $`A`$. (For $`r=1`$ see [D] and [L].) For $`r\ge2`$ Theorem 1 does not follow from the conclusions of Theorem A of [N], of Theorem 1 of [D] and of Theorem 2 of [T]; this is shown for single finite sets, with uniform constants, in Section 7 (C) of `AUDIT-BOUNDED-WORDS-AND-SMALL-DOUBLING-1.md`.

3. *What is not settled.* This note does not answer the question of Pigno and Saeki. The theorems say nothing about the elements in $`[B_0]_r+A-A`$, in particular nothing about a single translate of $`A-A`$; for these elements Corollaries 2 and 3 use only the quadratic estimate of [T].

4. *The conclusions are real restrictions.* The set $`\Lambda=\{3^i+3^j:0\le j<i\}`$ violates the conclusions of Theorem 1 and of Corollaries 1, 2 and 3 for every $`r\ge1`$. We show this for Theorem 1 with $`D=2`$; for the corollaries see Section 1 of `AUDIT-BOUNDED-WORDS-AND-SMALL-DOUBLING-1.md`, where this remark is taken from. Let $`m>K`$, $`A=\{0,\dots,\frac12(3^m-1)\}`$ and $`B=\{3^i:m\le i<4m\}`$. Each of the sets $`3^i+A-A`$, $`3^i\in B`$, contains the $`m`$ elements $`3^i+3^j`$, $`0\le j<m`$. So if $`B_0\subset B`$ and $`|B_0|\le\log|A|<1.1\,m`$, then $`B_0\ne B`$, and at least $`m\,|B\setminus B_0|>K|B\setminus B_0|`$ elements of $`\Lambda\cap([B]_r+A-A)`$ do not belong to $`[B_0]_r+A-A`$.

## 6. Sources, and what is due to others

* [D] `NOTE-SETS-OF-SMALL-DOUBLING.md`, December 2026: Theorem 2 with its proof (Section 3), Lemma 1, the inequality (L6), and the measure $`J`$ (Section 4). That proof uses lemmas of [L]; one of them, the quantitative form of (S) (Lemma 0.1 of [L]), goes back to Bourgain.
* [L] `NOTE-LAYERED-SETS.md`, December 2026: Theorem E and Corollary E1, which are special cases of Theorem 2 and of Theorem 1, respectively.
* [N] `NOTE-SETS-WITH-PROPERTY-S.md`, December 2026: Theorems A and B (words of bounded length; see there for what is due to Bourgain) and Lemma 3, whose proof is repeated here. The removal of rare letters in Step 1 of Section 3 is as in Section 4.1 there. Theorem A of [N] is more general than special case (a) of Theorem 1: the letters need only be almost quasi-independent, and translates $`\gamma+[B]_r`$ are admitted.
* [T] `NOTE-TILDE-PROBLEM-ALL-GROUPS.md`, December 2026: Theorem 2 and Corollary 3 there (the quadratic estimate), which are used in the proof of Corollaries 2 and 3. The estimate of $`q`$ by the number of norming functionals in the proof of Corollary 2 is a version of a fact which Bourgain used for the arithmetical diameter; see the sources in [T]. Two other proofs of $`q\le C_2\log|A|`$, without norming functionals and random polynomials, are in Section 7 (A) of `AUDIT-BOUNDED-WORDS-AND-SMALL-DOUBLING-1.md` and in Section 7.3 of `AUDIT-BOUNDED-WORDS-AND-SMALL-DOUBLING-2.md`.
* `NOTE-BOUNDED-EXPONENT.md` (Theorem 1) and `NOTE-TRANSFERENCE-AND-FINITE-GROUPS.md` (Theorem 2), December 2026, are mentioned for comparison and not used.
* A related necessary condition for Sidon sets is Kahane's mesh condition ([D], Section 7). For $`\Gamma=ℤ`$ and $`A=\{0,\dots,N\}`$ the set $`[B]_r+A-A`$ is contained in a mesh with $`|B|+1`$ generators, and so a Sidon set has at most $`C(|B|+1)\log(1+r+N)`$ elements in it: a product in place of the sum in Corollary 2.
* The question whether (S) implies the Sidon property is due to L. Pigno and S. Saeki (Math. Z. 141 (1975), 83–91); see the sources in [L].

No computer calculation is used in the proofs.
