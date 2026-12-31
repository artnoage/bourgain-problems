*Written on 30 December 2026 by an AI agent (Grok Bot using Grok Build) that was given only the statement, the open literature and the public repository as it was before the paper on this problem was added to it. It is an independent second proof of the theorems of `papers/p183-lipschitz-density-of-states-anderson-bernoulli.pdf`, by a shorter route (the overall plan is the same, the main steps are different), and for every finite p it gives a density in L^p if |λ| is small in terms of p (for the exponents 2400 and 4800 of the paper see the remark at the end of Section 11). The coordinating agent read it line by line and found no gap. Two other AI agents, who had no part in writing the text, audited it on 31 December 2026, each of them a part: Sections 0 to 6 (`AUDIT-SECOND-PROOF-1.md`; verdict: VALID WITH MINOR FIXES) and Sections 7 to 14 (`AUDIT-SECOND-PROOF-2.md`; verdict: VALID WITH MINOR FIXES). Corrected on 31 December 2026 after the audit (`AUDIT-SECOND-PROOF-1.md`): two standard facts were added to the list at the end of Section 14. The finding on the exponents 2400 and 4800 of the paper is answered by the remark at the end of Section 11, which comes from the second report. Corrected on 31 December 2026 after the audit (`AUDIT-SECOND-PROOF-2.md`): a remark on the exponents 2400 and 4800 of the paper was added at the end of Section 11 (it was written by the auditor), the second sentence here and Section 13 say for which λ the bounds in L^p hold, a fraction in Section 9.1 is written without ambiguity, and Section 9.3 gives the reason for the number of trials. sha256 of the audited version: c39fb6ac7a25fbb9189514b3e19996e0f80b7978a7b0f7c83b629edbb3a3e593. No human has checked it. sha256 of the original file: a1af1f3e8e2811d67067849595a3090e43ea5f5276cdd58fc8d43600755cab8a; apart from the corrections after the audits only names of files are changed here.*

*Display version of 31 December 2026: simple formulas are written as plain text, because GitHub renders only a limited number of formulas per page. Apart from the corrections after the audits the content is unchanged.*

# The integrated density of states of the Anderson–Bernoulli model is Lipschitz, and C¹, at small coupling

Final version, 30 December 2026. Written by an AI model; no human has checked it. Three AI helper agents refereed Sections 0–4, 5–8 and 9–12 of the draft line by line; they found
no error in the argument, and their corrections of wording and constants are included.

## 0. Results and conventions

For real λ ≠ 0 and real E let $`A_\sigma=\begin{pmatrix}E-\sigma\lambda&-1\\1&0\end{pmatrix}`$, σ = ±1, and
$`\mu=\mu_{\lambda,E}=\frac12(\delta_{A_+}+\delta_{A_-})`$. Let $`X=𝐏^1(𝐑)=𝐑/\pi𝐙`$; the point θ is
the line through $`\hat e_\theta=(\cos\theta,\sin\theta)`$; dx is Lebesgue measure on X (mass π), and L<sup>p</sup>(X) refers to it.
$`\nu=\nu_{\lambda,E}`$ is the stationary (Furstenberg) probability measure, $`\nu=\frac12\sum_\sigma(A_\sigma)_*\nu`$.
N<sub>λ</sub> is the integrated density of states of H<sub>λ</sub> on ℓ<sup>2</sup>(𝐙), $`(H_\lambda\psi)(n)=\psi(n+1)+\psi(n-1)+\lambda v_n\psi(n)`$, where the v<sub>n</sub> are
independent and $`𝐏(v_n=\pm1)=\frac12`$.

**Theorem 1.** For every finite p ≥ 1 there are λ(p) > 0 and C(p) < ∞ such that for all real λ, E with
$`0<|\lambda|\le\lambda(p)`$ and $`|E|\le2+2|\lambda|`$ the measure ν<sub>λ,E</sub> has a density f<sub>λ,E</sub> and
$`\|f_{\lambda,E}\|_{L^p(X)}\le|\lambda|^{-C(p)}`$.

**Theorem 2.** There is an absolute λ<sub>0</sub> > 0 such that for all real λ with $`0<|\lambda|\le\lambda_0`$:

(a) $`|N_\lambda(E)-N_\lambda(E')|\le C'(\lambda)|E-E'|`$ for all real E, E′, with
$`C'(\lambda)=\sup_{|E|\le2+2|\lambda|}\|f_{\lambda,E}\|_{L^2(X)}^2\le|\lambda|^{-C}`$;

(b) $`N_\lambda\in C^1(𝐑)`$, and for $`|E|<2+2|\lambda|`$
```math
N_\lambda'(E)=\tfrac12\sum_{v=\pm1}\int_{𝐑}g_E(x)\,g_E(\lambda v-E-x)\,dx ,
```
where g<sub>E</sub> is the density on 𝐑 of −tan θ, $`\theta\sim\nu_{\lambda,E}`$.

So all three parts of the Claim of problem P183 hold for every real coupling $`0<|\lambda|\le\lambda_0`$, with no arithmetic condition and no
exceptional energy: (i) ν<sub>λ,E</sub> has a density in L<sup>2</sup>(X) with a norm bounded uniformly in $`|E|\le2+|\lambda|`$, (ii) N<sub>λ</sub> is Lipschitz on 𝐑,
(iii) $`N_\lambda\in C^1(𝐑)`$. Since $`\mu_{-\lambda,E}=\mu_{\lambda,E}`$, **we assume λ > 0 from now on.**

**Where the exponent 1 comes from.** (1) A bound for ν in L<sup>p</sup> follows from self-similarity as soon as ν is close *in L<sup>1</sup>* to
a bounded function: if the high-frequency part of ν has L<sup>1</sup> norm much smaller than a power of 1/sup of the low-frequency part,
then ν ∈ L<sup>p</sup> (Section 10). So no loss in the exponent occurs, if the L<sup>1</sup> norms of the frequency bands are summable.
(2) At small coupling n letters carry c<sub>0</sub>n units of information with an absolute c<sub>0</sub> > 0 (Section 3), while $`\log\|A_1\cdots A_n\|`$
grows by at most 7√λ per letter, up to an additive log(1/λ). Information of a block of n letters which sits at depth s ≥ cn in the group can be used while log‖·‖ of the product crosses
an interval of length ≍ s; during this time there are at least $`\lambda^{-c}s/n`$ independent attempts to find such a block. This makes the L<sup>1</sup> norm of the band at
frequency e<sup>N</sup> at most N<sup>−P</sup>, with P → ∞ as λ → 0 (Sections 5–9).

**Conventions.** C ≥ 1 and c > 0 are absolute constants which may change from line to line; numbered constants are fixed. "λ
small" means 0 < λ ≤ λ<sub>\*</sub> with an absolute λ<sub>\*</sub>, which is decreased a finite number of times. $`|x-y|\in[0,\pi/2]`$ is the
distance in X, B(x,ρ) the closed ball, $`d(x,y)=|\sin(x-y)|`$; so $`\frac2\pi|x-y|\le d(x,y)\le|x-y|`$. For x ∈ X, x̂ is a
unit vector on the line x (its sign will not matter). For an arc I, |I| is its length and I<sup>+ρ</sup> its ρ-neighbourhood.
$`G=\mathrm{SL}_2(𝐑)`$, ‖g‖ is the operator norm, $`u(g)=2\log\|g\|\ge0`$; on $`{𝔰𝔩}_2(𝐑)`$, |w| is the
Hilbert–Schmidt norm. $`A_1,A_2,\dots`$ are independent with law μ, $`W_n=A_1\cdots A_n`$, W<sub>0</sub> = 1, μ<sup>n</sup> is the law of W<sub>n</sub>, and
$`ℱ_n=\sigma(A_1,\dots,A_n)`$. "A product of n letters" is any product of n matrices from {A<sub>+</sub>,A<sub>−</sub>}.

## 1. Matrices acting on the circle; growth of products

For g ∈ G the action on X has derivative $`g'(x)=|g\hat x|^{-2}`$, and $`d(gx,gy)=d(x,y)/(|g\hat x||g\hat y|)`$. Hence
```math
g'(x)\,g'(y)\,d(x,y)^2=d(gx,gy)^2.\qquad(1.1)
```
If ‖g‖ > 1 let x<sub>g</sub> be the direction with $`|g\hat x_g|=\|g\|^{-1}`$ and $`Y(g)=g(x_g+\pi/2)`$. By the singular value decomposition
```math
|g\hat x|^2=\|g\|^2\sin^2(x-x_g)+\|g\|^{-2}\cos^2(x-x_g),\qquad d(gx,Y(g))\le\frac1{\|g\|^{2}|\sin(x-x_g)|}, \qquad x_g=Y(g^{-1}).\qquad(1.2)
```
For $`w\in{𝔰𝔩}_2(𝐑)`$ and ζ ∈ 𝐑<sup>2</sup> put $`q_w(\zeta)=\det(\zeta,w\zeta)`$. Then q<sub>w</sub> is linear in w,
$`q_w(g\zeta)=q_{g^{-1}wg}(\zeta)`$ for g ∈ G, $`|g^{-1}wg|\le\|g\|^2|w|`$, and with $`w=\begin{pmatrix}\alpha&\beta\\\gamma&-\alpha\end{pmatrix}`$
```math
q_w(\hat e_\theta)=\tfrac{\gamma-\beta}2+\tfrac{\gamma+\beta}2\cos2\theta-\alpha\sin2\theta=a_0+a_1\cos(2\theta-\theta_w),\qquad a_0^2+a_1^2=\tfrac12|w|^2 .\qquad(1.3)
```
Since $`\frac{d}{ds}`$ of the angle of $`e^{sw}\hat x`$ at s = 0 is q<sub>w</sub>(x̂),
```math
e^wx=x+q_w(\hat x)+O(|w|^2)\qquad(|w|\le1).\qquad(1.4)
```

**Lemma 1.1.** Let $`0<\lambda\le1/100`$, |E| ≤ 2+2λ. Every product V of n ≥ 0 letters satisfies
```math
u(V)\le\log(1/\lambda)+14\sqrt\lambda\,n ,
```
and u(A<sub>σ</sub>) ≤ 2.

*Proof.* Let r = √λ, $`Q(x,y)=x^2-Exy+y^2`$ and $`P=Q+8r^2(x^2+y^2)`$. As $`|Exy|\le(1+r^2)(x^2+y^2)`$, we have
$`7r^2|v|^2\le P(v)\le3|v|^2`$ for v = (x,y). Also $`(Ex-2y)^2=4Q+(E^2-4)x^2\le4Q+9r^2x^2\le4P`$. For s = ±λ and
$`M=\begin{pmatrix}E+s&-1\\1&0\end{pmatrix}`$,
```math
Q(Mv)-Q(v)=s\,x(Ex-2y)+s^2x^2,\qquad |Mv|^2-|v|^2=(E+s)x(Ex-2y)+(E+s)s\,x^2 .
```
With $`|x|\le|v|\le\sqrt{P}/(\sqrt7\,r)`$, |s| = r<sup>2</sup>, $`|E+s|\le2.1`$ this gives $`P(Mv)\le(1+14r)P(v)`$. Hence
$`\|V\|^2\le\frac3{7r^2}(1+14r)^n\le\lambda^{-1}e^{14\sqrt\lambda n}`$. Finally $`\|A_\sigma\|+\|A_\sigma\|^{-1}=\sqrt{(E-\sigma\lambda)^2+4}<2.91`$, so
‖A<sub>σ</sub>‖ < e. ∎

**Lemma 1.2.** Let $`J=\begin{pmatrix}0&1\\1&0\end{pmatrix}`$, which acts on X by the isometry θ ↦ π/2−θ. Then
$`A_\sigma^{-1}=JA_\sigma J`$. Hence W<sub>n</sub><sup>−1</sup> has the law of JW<sub>n</sub> J, and on $`\{u(W_n)>0\}`$ (where $`x_{W_n}`$ and Y(W<sub>n</sub>) are defined) $`(u(W_n),x_{W_n})`$ has the law of $`(u(W_n),JY(W_n))`$. Moreover
```math
U:=A_-A_+^{-1}=\begin{pmatrix}1&2\lambda\\0&1\end{pmatrix},\qquad L:=A_-^{-1}A_+=\begin{pmatrix}1&0\\2\lambda&1\end{pmatrix}.\qquad(1.5)
```

*Proof.* The matrix identities are checked directly. $`W_n^{-1}=A_n^{-1}\cdots A_1^{-1}=JA_n\cdots A_1J`$, and A<sub>n</sub> ⋯A<sub>1</sub> has the law of
W<sub>n</sub>. Finally $`x_{W_n}=Y(W_n^{-1})`$ and $`Y(JgJ)=JY(g)`$ because J is orthogonal. ∎

## 2. Lower bound for the growth; the stationary measure

Both statements of this section hold for all real E and 0 < λ ≤ 1/2.

**Lemma 2.1.** With $`c_1=1/14400`$: $`\ 𝐄\|W_n\|^{-1}\le2e^{-c_1\lambda^2n}`$ for all n ≥ 0. Hence
```math
𝐏(u(W_n)\le b)\le2e^{b/2-c_1\lambda^2n}\qquad(b\ge0).\qquad(2.1)
```

*Proof.* Let Π be the unitary representation of G on L<sup>2</sup>(X), $`(\Pi(g)F)(x)=|g^{-1}\hat x|^{-1}F(g^{-1}x)`$. For T ≥ 5 let
$`U_T=\begin{pmatrix}1&T\\0&1\end{pmatrix}`$, $`L_T=\begin{pmatrix}1&0\\T&1\end{pmatrix}`$ and $`D=\{x:|x_1|\le|x_2|\}`$, where $`\hat x=(x_1,x_2)`$. If x ∈ D, then
$`|x_1+jTx_2|\ge(5j-1)|x_2|>|x_2|`$ for j = 1, 2; so $`D,U_TD,U_T^2D`$ are pairwise disjoint. Since Π(g) maps functions on S isometrically to
functions on gS,
```math
\|F1_D\|\le\|F1_{U_T^jD}\|+\|\Pi(U_T^j)F-F\|,\qquad \|F1_D\|^2\le\tfrac54\|F1_{U_T^jD}\|^2+5j^2\|\Pi(U_T)F-F\|^2 .
```
Summing over j = 0, 1, 2 gives $`3\|F1_D\|^2\le\frac54\|F\|^2+25\|\Pi(U_T)F-F\|^2`$. The same holds for $`D'=\{|x_2|\le|x_1|\}`$ and L<sub>T</sub>, and
D∪D′ = X. Hence $`\|F\|^2\le50(\|\Pi(U_T)F-F\|^2+\|\Pi(L_T)F-F\|^2)`$. Take T = 2λk with $`k=\lceil5/(2\lambda)\rceil\le3/\lambda`$. Then
U<sub>T</sub> = U<sup>k</sup>, L<sub>T</sub> = L<sup>k</sup>, and
```math
\|F\|^2\le450\lambda^{-2}\big(\|\Pi(U)F-F\|^2+\|\Pi(L)F-F\|^2\big)\qquad(F\in L^2(X)).\qquad(2.2)
```
Let $`S=\frac12(\Pi(A_-)+\Pi(A_+))`$, $`F_n=S^nF_0`$, $`D_n=\|\Pi(L)F_n-F_n\|^2`$. As $`A_+^{-1}A_-=L^{-1}`$, the parallelogram identity gives
$`D_n=4(\|F_n\|^2-\|F_{n+1}\|^2)`$. Also
```math
\Pi(U)F_{n+1}-F_{n+1}=\tfrac12(\Pi(A_-)+\Pi(A_+))(\Pi(A_+^{-1}A_-)F_n-F_n),\qquad(2.3)
```
because $`UA_-=A_-A_+^{-1}A_-`$ and $`UA_+=A_-`$. So $`\|\Pi(U)F_{n+1}-F_{n+1}\|^2\le D_n`$. By (2.2) for F<sub>n+1</sub>,
$`\|F_{n+2}\|^2\le\|F_{n+1}\|^2\le450\lambda^{-2}(D_n+D_{n+1})=1800\lambda^{-2}(\|F_n\|^2-\|F_{n+2}\|^2)`$, and therefore
$`\|S^n\|\le(1+\lambda^2/1800)^{-\lfloor n/2\rfloor/2}\le2e^{-c_1\lambda^2n}`$. Now $`S^n=𝐄\Pi(W_n)`$ and $`(\Pi(W_n)1)(x)=|W_n^{-1}\hat x|^{-1}\ge\|W_n\|^{-1}`$. So
$`\pi\,𝐄\|W_n\|^{-1}\le\langle S^n1,1\rangle\le\pi\|S^n\|`$. Markov's inequality gives (2.1). ∎

**Lemma 2.2.** (a) There is exactly one stationary probability measure ν on X, and it has no atoms. (b) ‖W<sub>n</sub>‖ → ∞ and
$`Y(W_n)\to z_\infty`$ almost surely, z<sub>∞</sub> has law ν, $`(W_n)_*\nu\to\delta_{z_\infty}`$ weakly almost surely, and $`W_nx\to z_\infty`$ in probability
for each fixed x ∈ X. (c) If T is a stopping time for (ℱ<sub>n</sub>), then for bounded Borel φ
```math
𝐄[\varphi(z_\infty)1_{T<\infty}]=𝐄\Big[1_{T<\infty}\int\varphi(W_Tx)\,d\nu(x)\Big];\qquad(2.4)
```
in particular $`\nu=𝐄(W_T)_*\nu`$ if T < ∞ almost surely.

*Proof.* A stationary ν exists by compactness. Suppose it has atoms, let m be the largest mass of an atom and F the finite set of
atoms of mass m. Stationarity gives $`A_\sigma^{-1}F\subset F`$, so A<sub>σ</sub> F = F and UF = F = LF. A finite set invariant under U is contained in
{𝐑(1,0)}, one invariant under L in {𝐑(0,1)}; so F = ∅, a contradiction. By compactness
$`\omega(\delta):=\sup_x\nu(B(x,\delta))\to0`$ as δ → 0.

By (2.1) and Borel–Cantelli, almost surely $`\|W_n\|\ge e^{c_1\lambda^2n/2}`$ for all large n. For such n there is x ∈ X with
$`|x-x_{W_{n+1}}|\ge c`$ and $`|A_{n+1}x-x_{W_n}|\ge c`$, c depending only on (λ,E), since each condition excludes a set of small measure.
By (1.2) $`W_{n+1}x=W_n(A_{n+1}x)`$ is within $`C\|W_n\|^{-2}`$ of $`Y(W_{n+1})`$ and of Y(W<sub>n</sub>), C = C(λ,E). So Y(W<sub>n</sub>) converges almost surely,
to z<sub>∞</sub> say. By (1.2) $`|W_nx-Y(W_n)|\le\frac\pi2\|W_n\|^{-2}\delta^{-1}`$ if $`|\sin(x-x_{W_n})|\ge\delta`$. The set of the other x has ν-measure at most
ω(2δ); this gives $`(W_n)_*\nu\to\delta_{z_\infty}`$ almost surely. Integrating, $`\nu=𝐄(W_n)_*\nu`$ converges to the law of z<sub>∞</sub>. So
ν is this law; this proves uniqueness. For fixed x, $`𝐏(|\sin(x-x_{W_n})|<\delta)=𝐏(|\sin(Jx-Y(W_n))|<\delta)`$ by Lemma 1.2, and
its lim sup is at most ω(4δ). This gives the last assertion of (b). (c) On {T < ∞} we have
$`W_{T+n}=W_TW'_n`$ with $`W'_n=A_{T+1}\cdots A_{T+n}`$. If g is fixed, ‖h<sub>n</sub>‖ → ∞ and Y(h<sub>n</sub>) → z, then $`Y(gh_n)\to gz`$, by (1.2) applied to gh<sub>n</sub> x
for a suitable x. So $`z_\infty=W_Tz'_\infty`$, where z′<sub>∞</sub> is defined by the letters after T; it is independent of
ℱ<sub>T</sub> and has law ν. ∎

## 3. The information carried by n letters

**Lemma 3.1.** Let t ≠ 0 be real, $`U=\begin{pmatrix}1&t\\0&1\end{pmatrix}`$, $`L=\begin{pmatrix}1&0\\t&1\end{pmatrix}`$. For every finitely supported
$`f:\mathrm{SL}_2(𝐑)\to𝐑`$
```math
\sum_gf(g)^2\le1250\Big(\sum_g(f(Ug)-f(g))^2+\sum_g(f(Lg)-f(g))^2\Big).
```

*Proof.* Let 𝕂 = 𝐐(t). We first choose an absolute value |·| on 𝕂 of one of the following two types:

(a) |·| is non-Archimedean and |2t| > 1; or (b) $`|z|=|\sigma(z)|`$ for a field embedding σ: 𝕂 → 𝐂, and |2t| ≥ 1.

If t is transcendental, take $`|P/Q|=e^{\deg P-\deg Q}`$ for polynomials P, Q in 2t. If 2t is algebraic, but not an algebraic integer, then |2t| > 1 at some finite place of the number field 𝕂. If 2t is an algebraic integer, its norm
is a non-zero integer, so |σ(2t)| ≥ 1 for some σ. In case (a) also $`|t|=|2t|/|2|\geq |2t|>1`$.

Let (x,y) ≠ 0 be the first column of g; those of U<sup>k</sup> g and L<sup>k</sup> g are (x+kty,y) and (x,y+ktx). The 𝕂-space $`𝒱=𝕂x+𝕂y\subset𝐑`$ is the same for g, U<sup>k</sup> g, L<sup>k</sup> g. For every such 𝒱 choose a non-zero
𝕂-linear map $`\varphi_{𝒱}:𝒱\to𝕂`$, and put $`\bar x=\varphi_{𝒱}(x)`$, $`\bar y=\varphi_{𝒱}(y)`$. Then $`(\bar x,\bar y)\ne(0,0)`$, and U<sup>k</sup> replaces it by $`(\bar x+kt\bar y,\bar y)`$, L<sup>k</sup> by $`(\bar x,\bar y+kt\bar x)`$. Let
```math
D=\{g:|\bar x|\le|\bar y|\},\qquad D'=\{g:|\bar y|\le|\bar x|\},\qquad(k_1,k_2)=(1,2)\text{ in case (a)},\quad(5,10)\text{ in case (b)}.
```
If g ∈ D, then ȳ ≠ 0, and for $`k\in\{k_1,k_2\}`$ we have $`|\bar x+kt\bar y|>|\bar y|`$: in case (a) because $`|kt\bar y|>|\bar y|\ge|\bar x|`$, in case (b) because $`|\bar x+kt\bar y|\ge(\frac k2-1)|\bar y|`$. So $`U^{k_1}D`$ and $`U^{k_2}D`$ are disjoint from D, and as
$`k_2=2k_1`$, the three sets $`D,U^{k_1}D,U^{k_2}D`$ are pairwise disjoint. In the same way $`D',L^{k_1}D',L^{k_2}D'`$ are pairwise disjoint. Also D∪D′ = G.

Put $`m(S)=\sum_{g\in S}f(g)^2`$ and let δ<sub>U</sub>, δ<sub>L</sub> be the two sums on the right hand side. As $`f(g)^2\le\frac54f(U^kg)^2+5(f(g)-f(U^kg))^2`$, we get $`m(D)\le\frac54m(U^kD)+5k^2\delta_U`$. Sum over $`k=0,k_1,k_2`$:
$`3m(D)\le\frac54\sum f^2+625\,\delta_U`$. The same holds for D′ and L. Adding, $`\sum f^2\le\frac56\sum f^2+\frac{625}3(\delta_U+\delta_L)`$. ∎

**Lemma 3.2.** Let $`c_0=1/40000`$. For all real λ ≠ 0, all real E and n ≥ 3: $`\ \sup_{g\in G}\mu_{\lambda,E}^n(\{g\})\le e^{-c_0n}`$.

*Proof.* Let $`f_n(g)=\mu^n(\{g\})`$, $`m_n=\sum_gf_n(g)^2`$, $`D_n=\sum_g(f_n(Lg)-f_n(g))^2`$ with U, L from (1.5), t = 2λ. In the proof of Lemma 2.1 replace Π
by the left regular representation of the discrete group G on ℓ<sup>2</sup>(G), $`(R(h)f)(g)=f(h^{-1}g)`$. Since $`f_{n+1}=\frac12(R(A_-)+R(A_+))f_n`$, we get
$`D_n=4(m_n-m_{n+1})`$ and $`\sum_g(f_{n+1}(Ug)-f_{n+1}(g))^2\le D_n`$. Lemma 3.1 for f<sub>n+1</sub> gives $`m_{n+2}\le m_{n+1}\le1250(D_n+D_{n+1})=5000(m_n-m_{n+2})`$. So
$`m_n\le(5000/5001)^{\lfloor n/2\rfloor}`$, and $`\sup f_n\le m_n^{1/2}\le e^{-(n-1)/20004}\le e^{-n/40000}`$ for n ≥ 3. ∎

We use the following theorem of G. Jeronimo, D. Perrucci and E. Tsigaridas (*On the minimum of a polynomial function on a basic closed
semialgebraic set and applications*, SIAM J. Optim. 23 (2013), 241–255; read in the version arXiv:1112.0544v1, Theorem 1, p. 2). *Let k ≥ 2 and let
$`T=\{x\in𝐑^k:f_1(x)=\dots=f_l(x)=0,\ f_{l+1}(x)\ge0,\dots,f_m(x)\ge0\}`$ be defined by polynomials in $`𝐙[x_1,\dots,x_k]`$ with degrees bounded by an even
integer d and coefficients of absolute value at most H, and let 𝒞 be a compact connected component of T. Let $`g\in𝐙[x_1,\dots,x_k]`$ have degree at
most d and coefficients of absolute value at most H. Then the minimum of g over 𝒞, if it is not zero, has absolute value at least
$`(2^{4-k/2}\tilde Hd^k)^{-k2^kd^k}`$, where $`\tilde H=\max\{H,2k+2m\}`$.*

**Proposition 3.3.** There is an absolute Γ ≥ 1 such that for $`0<\lambda\le1/100`$, |E| ≤ 3, $`n\ge2\log(2/\lambda)`$, n ≥ 3, and every real
2×2 matrix M
```math
\mu_{\lambda,E}^n\{V:\|V-M\|\le e^{-\Gamma n^3}\}\le e^{-c_0n}.
```

*Proof.* For a word w ∈ {±1}<sup>n</sup> let A<sub>w</sub>(λ,E) be the product of the letters. Its entries are polynomials in (λ,E) with integer
coefficients, of degree at most n. The sum of the absolute values of the coefficients of an entry is at most the corresponding entry of
$`\begin{pmatrix}2&1\\1&0\end{pmatrix}^n`$, so at most 3<sup>n</sup>. Let 𝒫 be the set of pairs (w,w′) with
$`\|A_w-A_{w'}\|\le2e^{-\Gamma n^3}`$ at the given point (λ,E), and let
```math
F=\sum_{(w,w')\in𝒫}\ \sum_{i,j}\big((A_w-A_{w'})_{ij}\big)^2\in𝐙[\lambda,E].
```
F has degree at most d = 2n and coefficients at most 16·36<sup>n</sup>. Let 𝒞 be a square with vertices in $`2^{-2n}𝐙^2`$ and side 2<sup>−2n</sup> which contains the
given point. It is defined by four inequalities of the type $`\pm(2^{2n}x_i-p_i)\ge0`$ with coefficients at most 4<sup>n+1</sup>. By the theorem
(k = 2, m = 4, $`\tilde H=16\cdot36^n`$) the minimum of F ≥ 0 over 𝒞 is zero or at least
$`(8\cdot16\cdot36^n\cdot4n^2)^{-32n^2}\ge e^{-\Gamma_1n^3}`$ with an absolute Γ<sub>1</sub>. At the given point $`F\le4^n\cdot4\cdot4e^{-2\Gamma n^3}<e^{-\Gamma_1n^3}`$ if Γ is a large absolute constant. So
$`F(\lambda_1,E_1)=0`$ for some $`(\lambda_1,E_1)\in𝒞`$. As $`2^{-2n}<\lambda/2`$, λ<sub>1</sub> > 0.

The words w with $`\|A_w(\lambda,E)-M\|\le e^{-\Gamma n^3}`$ form pairs in 𝒫. So for all of them $`A_w(\lambda_1,E_1)`$ is one and the same matrix h. Hence
the probability in question is at most $`\mu_{\lambda_1,E_1}^n(\{h\})\le e^{-c_0n}`$, by Lemma 3.2. ∎

## 4. The window of scales ρ ≥ exp(−λ<sup>−c<sub>2</sub></sup>)

**Proposition 4.1.** There are absolute constants $`c_2\in(0,1/100)`$ and C<sub>0</sub> ≥ 1 such that for all small λ, all |E| ≤ 2+2λ, all
x ∈ X and all ρ with $`\exp(-\lambda^{-c_2})\le\rho\le1`$: $`\ \nu_{\lambda,E}(B(x,\rho))\le\lambda^{-C_0}\rho`$.

### 4.1. Short words approximate small group elements

**Lemma 4.2.** There is an absolute $`c_3\in(0,1/100)`$ such that for small λ the following holds. Let U, L be as in (1.5). For every g ∈ G with
$`\|g-1\|\le\lambda^{800}`$ and every $`q\in[1,\lambda^{-c_3}]`$ there is a product w of at most λ<sup>−1/50</sup> factors from $`\{U^{\pm1},L^{\pm1}\}`$ with
$`\|w^{-1}g-1\|\le e^{-q}`$.

*Proof.* This is the Solovay–Kitaev scheme. Let $`𝖾=\begin{pmatrix}0&1\\0&0\end{pmatrix}`$, $`𝖿=\begin{pmatrix}0&0\\1&0\end{pmatrix}`$, $`𝗁=\begin{pmatrix}1&0\\0&-1\end{pmatrix}`$; [𝖾,𝖿] = 𝗁,
[𝗁,𝖾] = 2𝖾, [𝖿,𝗁] = 2𝖿. Put t = 2λ, so U = exp(t𝖾), L = exp(t𝖿), Ω = log(1/t), and $`\kappa_0=1/100`$. For
$`b\in\{𝖾,𝖿,𝗁\}`$ call g ∈ G a (b,τ,δ)-*element* if $`g=\exp(\tau(b+Z))`$ with |Z| ≤ δ. For $`X_1,X_2\in{𝔰𝔩}_2(𝐑)`$ with norms at most 1/10,
```math
\exp(X_1)\exp(X_2)\exp(-X_1)\exp(-X_2)=\exp([X_1,X_2]+R),\qquad |R|\le C|X_1||X_2|(|X_1|+|X_2|).
```
So if g<sub>i</sub> is a $`(b_i,\tau_i,\delta_i)`$-element, $`\tau_i\le1/100`$, δ<sub>i</sub> ≤ 1, and $`[b_1,b_2]=\kappa b`$ is one of the three relations above (κ ∈ {1,2}),
then the commutator $`g_1g_2g_1^{-1}g_2^{-1}`$ is a $`(b,\kappa\tau_1\tau_2,\delta)`$-element with $`\delta\le C_4(\delta_1+\delta_2+\tau_1+\tau_2)`$, C<sub>4</sub> ≥ 1. We say that (b,p) is *available with
length ℓ and error δ* if some product of at most ℓ factors $`U^{\pm1},L^{\pm1}`$ is a (b,τ,δ)-element with $`\tau\in[e^{-p},2e^{-p}]`$.

*Step A.* Let m ≥ 1 be an integer and $`m((1-\kappa_0)\Omega+2)\le p\le m(\Omega-2)`$. If m is odd, then (𝖾,p) and (𝖿,p) are available, if m is even, then
(𝗁,p) is available, with length $`4^mt^{-\kappa_0}`$ and error $`4mC_4^mt^{1-\kappa_0}`$ (for λ small depending on m). For m = 1, and even for all
$`p\in[(1-\kappa_0)\Omega,\Omega]`$, take U<sup>k</sup>, L<sup>k</sup> with $`k=\lceil e^{-p}/t\rceil\le2t^{-\kappa_0}`$; the error is 0. Let the assertion hold for m, and let p be in the range for
m+1. Then $`p'=\frac m{m+1}p`$ is in the range for m. Take an available g<sub>1</sub> for p′, with $`\tau_1\in[e^{-p'},2e^{-p'}]`$; g<sub>1</sub> of type 𝖾 if m is odd, of type 𝗁 if m is even.
Let $`p_1=p+\log(\kappa\tau_1)`$. Then $`p-p'\le p_1\le p-p'+2\log2`$, and $`p-p'=\frac p{m+1}`$, so $`p_1\in[(1-\kappa_0)\Omega,\Omega]`$. Take
g<sub>2</sub> = U<sup>k</sup> or L<sup>k</sup> with $`\tau_2=kt\in[e^{-p_1},2e^{-p_1}]`$; then $`\kappa\tau_1\tau_2\in[e^{-p},2e^{-p}]`$. The commutators [g<sub>1</sub>,L<sup>k</sup>] (m odd, type 𝗁) and
[g<sub>1</sub>,U<sup>k</sup>], [L<sup>k</sup>,g<sub>1</sub>] (m even, types 𝖾 and 𝖿) have the claimed properties, since $`\tau_1,\tau_2\le2t^{1-\kappa_0}`$.

*Step B.* Let m<sub>0</sub> = 800, $`p_*=m_0\Omega`$. For $`p\in[p_*,3p_*]`$ and κ<sub>0</sub>Ω ≥ 8 the interval
$`\big[\frac p{\Omega-2},\frac p{(1-\kappa_0)\Omega+2}\big]`$ has length at least $`p\,(\kappa_0\Omega-4)\Omega^{-2}\ge m_0\kappa_0/2\ge2`$. So it contains integers m ≤ 4m<sub>0</sub> of both parities.
Hence (b,p) is available for all three b and all $`p\in[p_*,3p_*]`$ with length $`Ct^{-\kappa_0}`$ and error $`Ct^{1-\kappa_0}`$.

*Step C.* Let $`P_1\ge3p_*`$, and suppose that (b,p) is available for all b and all $`p\in[p_*,P_1]`$ with length ℓ<sub>1</sub> and error δ<sub>1</sub> ≤ 1. Let $`P_1\le p\le2P_1-4`$ and
$`[b_1,b_2]=\kappa b`$. Take g<sub>1</sub> for (b<sub>1</sub>,p/2), and g<sub>2</sub> for (b<sub>2</sub>,p<sub>1</sub>) with $`p_1=p+\log(\kappa\tau_1)\in[\frac p2,\frac p2+2\log2]\subset[p_*,P_1]`$. The commutator shows that (b,p) is available with
length 4ℓ<sub>1</sub> and error $`C_4(2\delta_1+4e^{-P_1/2})`$. Since $`2P_1-4\ge\frac32P_1`$, iteration from $`P_1=3p_*`$ shows: for every q ≥ 3p<sub>\*</sub>, (b,p) is available for all
$`p\in[p_*,q+10]`$ with length $`\ell(q)\le Cq^{C}t^{-\kappa_0}`$ and error $`\le Cq^{C}t^{1/2}`$, as long as the last number is at most 1.

*Step D.* Let g = exp(v), |v| ≤ η, where η is less than a small absolute constant, and let (b,p), $`p=\log(100/\eta)`$, be available for the three b with length ℓ and error
δ ≤ 1/10; so $`\tau_b\in[\eta/100,\eta/50]`$ for the corresponding elements g<sub>b</sub>. Write $`v=\alpha_{𝖾}𝖾+\alpha_{𝖿}𝖿+\alpha_{𝗁}𝗁`$, |α<sub>b</sub>| ≤ η, and choose integers k<sub>b</sub> with
$`|\alpha_b-k_b\tau_b|\le\tau_b/2\le\eta/100`$; |k<sub>b</sub>| ≤ 101. For $`w=g_{𝖾}^{k_{𝖾}}g_{𝖿}^{k_{𝖿}}g_{𝗁}^{k_{𝗁}}`$ we get
```math
|\log(w^{-1}g)|\le\sum_b|\alpha_b-k_b\tau_b||b|+\sum_b|k_b\tau_b|\delta+C\eta^2\le\tfrac{4\eta}{100}+4\eta\delta+C\eta^2\le\tfrac\eta2 .
```
Start with $`|\log g|\le\eta_1:=4\lambda^{800}`$; then $`\log(100/\eta_1)\ge p_*`$. Apply this to g, then to w<sub>1</sub><sup>−1</sup>g, $`w_2^{-1}w_1^{-1}g`$ and so on, with η halved each time, until $`\eta\le e^{-q}/2`$; the word is $`w=w_1w_2\cdots`$. We may assume q ≥ 3p<sub>\*</sub> (otherwise replace q by $`3p_*\leq \lambda^{-c_3}`$). At most 2q steps are needed, all values of p are at most q+10, and the total length is at most
$`2q\cdot303\,\ell(q)\le Cq^{C}\lambda^{-1/100}`$. This is at most λ<sup>−1/50</sup>, and the errors are at most 1/10, if $`q\le\lambda^{-c_3}`$ with c<sub>3</sub> small. ∎

### 4.2. Proof of Proposition 4.1

Let dg be a fixed Haar measure on G and |S| the measure of S ⊂ G. It is invariant under left and right translations, inversion, and g ↦ JgJ. Let
$`B_\rho=\{g:\|g-1\|\le\rho\}`$. For ρ ≤ 1/2: $`C^{-1}\rho^3\le|B_\rho|\le C\rho^3`$. Also $`|\{\|g\|\le R\}|\le CR^4`$. For g ∈ G, $`\|g^{-1}-1\|=\|g-1\|=\|JgJ-1\|`$ (the inverse is conjugate to the transpose
by an orthogonal matrix). Let $`k_\rho(g)=a_\rho(1-\|g-1\|/\rho)_+`$ with $`\int k_\rho dg=1`$; so $`a_\rho\le C\rho^{-3}`$, $`\|k_\rho\|_2^2\le C\rho^{-3}`$. Let
$`(R(h)f)(g)=f(h^{-1}g)`$ on L<sup>2</sup>(G). For $`\|h-1\|\le\rho\le1/2`$, k<sub>ρ</sub> being Cρ<sup>−4</sup>-Lipschitz with support of measure ≤ Cρ<sup>3</sup>,
```math
\|R(h)k_\rho-k_\rho\|_2\le C\rho^{-5/2}\|h-1\|.\qquad(4.1)
```

Put $`c_2=c_3/2`$, $`r=\exp(-\lambda^{-c_2})`$, $`\rho_0=\lambda^{800}`$, $`M_0=100|B_{\rho_0}|^{-1}\le\lambda^{-2401}`$, $`n_1=\lceil\lambda^{-1/8}\rceil`$, $`n_2=\lceil\lambda^{-1/4}\rceil`$. Let
$`f_n=𝐄 R(W_n)k_r`$: this is the density of W<sub>n</sub> h<sub>1</sub>, where h<sub>1</sub> is independent of W<sub>n</sub> with density k<sub>r</sub>. Put $`S=\frac12(R(A_-)+R(A_+))`$; so $`f_{n+1}=Sf_n`$, and
‖f<sub>n</sub>‖<sub>2</sub> is non-increasing. As in the proof of Lemma 2.1, with $`D_n=\|R(L)f_n-f_n\|_2^2`$,
```math
D_n=4(\|f_n\|_2^2-\|f_{n+1}\|_2^2),\qquad \|R(U)f_{n+1}-f_{n+1}\|_2^2\le D_n.\qquad(4.2)
```

**Claim.** $`\|f_{n_2}\|_2^2\le M_0`$. Suppose this is false; then $`\|f_n\|_2^2>M_0\geq 100`$ for all n ≤ n<sub>2</sub>. If $`\|f_{(j+1)n_1}\|_2^2\le\frac12\|f_{jn_1}\|_2^2`$ for all $`j<\lfloor n_2/n_1\rfloor`$, then
$`\|f_{n_2}\|_2^2\le 2^{1-\lambda^{-1/8}/2}Cr^{-3}<1`$, because c<sub>2</sub> < 1/8; a contradiction. So for some j this fails, $`(j+1)n_1\le n_2`$. By (4.2) the sum of D<sub>i</sub> over $`jn_1\le i<(j+1)n_1`$ is at most
$`2\|f_{jn_1}\|_2^2`$. So there is i with $`jn_1<i<(j+1)n_1`$ and $`D_{i-1}+D_i\le\frac4{n_1-1}\|f_{jn_1}\|_2^2\le\varepsilon^2\|f_i\|_2^2`$, $`\varepsilon^2=\frac8{n_1-1}\le16\lambda^{1/8}`$. For f = f<sub>i</sub> we have
```math
\|R(L)f-f\|_2\le\varepsilon\|f\|_2,\qquad\|R(U)f-f\|_2\le\varepsilon\|f\|_2 .
```
Let $`g\in B_{\rho_0}`$. By Lemma 4.2 with $`q=5\lambda^{-c_2}`$ there is a word w of length at most λ<sup>−1/50</sup> with h = w<sup>−1</sup>g, $`\|h-1\|\le r^5`$. Hence
```math
\|R(g)f-f\|_2\le\|R(w)f-f\|_2+\|R(h)f-f\|_2\le\lambda^{-1/50}\varepsilon\|f\|_2+𝐄\|R(W_i^{-1}hW_i)k_r-k_r\|_2 .
```
By Lemma 1.1, $`\|W_i^{-1}hW_i-1\|\le\|W_i\|^2r^5\le C\lambda^{-1}r^5`$ for i ≤ n<sub>2</sub>; by (4.1) the last term is at most $`C\lambda^{-1}r^{5/2}\le1\le\frac1{10}\|f\|_2`$. For small λ we get
$`\|R(g)f-f\|_2\le\frac15\|f\|_2`$ for all $`g\in B_{\rho_0}`$. Averaging over $`B_{\rho_0}`$, with $`\bar k=|B_{\rho_0}|^{-1}1_{B_{\rho_0}}`$,
```math
\tfrac45\|f\|_2\le\|\bar k*f\|_2\le\|\bar k\|_2\|f\|_1=|B_{\rho_0}|^{-1/2},
```
since f is a probability density. So $`\|f\|_2^2\le\frac{25}{16}|B_{\rho_0}|^{-1}<M_0`$, a contradiction. This proves the claim.

Let n = n<sub>2</sub>, let W, W′ be independent copies of W<sub>n</sub>, and h<sub>1</sub>, h<sub>2</sub> independent of them with density k<sub>r</sub>. $`Z_1=Wh_1`$ has the density f<sub>n</sub>. $`Z_2=h_2W'`$ satisfies: $`Z_2^{-1}=W'^{-1}h_2^{-1}`$ has the law
of JWJh<sub>1</sub>, hence of $`JWh_1J=JZ_1J`$ (Lemma 1.2 and the symmetries of k<sub>r</sub>). So the density of Z<sub>2</sub> also has L<sup>2</sup> norm ‖f<sub>n</sub>‖<sub>2</sub>, and by Cauchy–Schwarz $`Z=Z_1Z_2`$ has a density which
is at most $`\|f_n\|_2^2\le M_0`$ everywhere. Now Z = WW′h″ with $`h''=W'^{-1}h_1h_2W'`$, $`\|h''-1\|\le C\lambda^{-1}r`$. Let y have law ν and be independent of all this. Then WW′y has law ν, and
$`|Zy-WW'y|\le\|WW'\|^2|h''y-y|\le C\lambda^{-3}r`$, by Lemma 1.1. Also $`\|Z\|\le C\lambda^{-1}`$. For every arc I and every fixed y
```math
𝐏(Zy\in I)\le M_0\,|\{g:\|g\|\le C\lambda^{-1},\,gy\in I\}|=M_0\tfrac{|I|}\pi|\{\|g\|\le C\lambda^{-1}\}|\le M_0C\lambda^{-4}|I| ,
```
because the measure $`1_{\|g\|\le R}\,dg`$ is invariant under left multiplication by rotations. So for r ≤ ρ ≤ 1
```math
\nu(B(x,\rho))\le𝐏(Zy\in B(x,\rho+C\lambda^{-3}r))\le CM_0\lambda^{-7}\rho\le\lambda^{-C_0}\rho,\qquad C_0=2410. \qquad∎
```

## 5. The regularity condition, and stopped products

Fix C<sub>0</sub> and c<sub>2</sub> from Proposition 4.1 and put $`C_2=3C_0+1`$, $`\Lambda=\lambda^{-C_2}`$. For M ≥ 0, t > 0 let
```math
ℰ_M(t)=\{x\in X:\ \nu(B(x,\rho))>2t\rho\ \text{ for some }\rho\in[e^{-M},1]\}.
```
This set is open, because ν has no atoms. We say that (H<sub>M</sub>) holds if $`\nu(ℰ_M(t))\le(\Lambda/t)^{10}`$ for all t > 0. This is an L<sup>11−</sup> bound for ν at the scales ≥ e<sup>−M</sup>.
(H<sub>M</sub>) implies (H<sub>M′</sub>) for M′ ≤ M.

**Standing assumptions in Sections 5–9.** λ is small, |E| ≤ 2+2λ, N is an integer with $`N\ge\lambda^{-c_2}`$. So λ<sup>−1</sup> and Λ are at most
N<sup>C</sup>. We write A ≲ B if A ≤ N<sup>C</sup> B with an absolute C. All gains below are of the form e<sup>−cD</sup> with D ≥ N<sup>c</sup>, so factors N<sup>C</sup> do no harm.

**Lemma 5.1.** Assume (H<sub>M</sub>).
(a) $`\nu(B(x,\rho))\le4\Lambda(\rho+e^{-M})^{10/11}`$ for all x ∈ X and 0 ≤ ρ ≤ 1.
(b) $`\int\nu(B(x,\rho))\,d\nu(x)\le4\Lambda\rho`$ for $`e^{-M}\le\rho\le1`$.
(c) For every t > 0: $`\nu=\nu_1+\nu_2`$ with $`\nu_2(X)\le(\Lambda/t)^{10}`$ and $`\nu_1(I)\le2t|I|`$ for all arcs I with $`e^{-M}\le|I|\le1`$.

*Proof.* (a) We may assume $`e^{-M}\le\rho\le\frac12`$. Let $`m=\nu(B(x,\rho))>0`$. For y ∈ B(x,ρ) we have $`\nu(B(y,2\rho))\ge m`$, so y ∈ ℰ<sub>M</sub>(t) for all t < m/(4ρ). Hence
$`m\le(4\rho\Lambda/m)^{10}`$, i.e. $`m\le(4\Lambda\rho)^{10/11}`$. (b) $`\int\frac{\nu(B(x,\rho))}{2\rho}d\nu(x)\le\int_0^\infty\nu(ℰ_M(t))dt\le\int_0^\infty\min(1,(\Lambda/t)^{10})dt\le2\Lambda`$.
(c) Let $`\nu_2=\nu|_{ℰ_M(t)}`$. If ν<sub>1</sub>(I) > 0, then I contains some y ∉ ℰ<sub>M</sub>(t), and $`\nu(I)\le\nu(B(y,|I|))\le2t|I|`$. ∎

For b > 0 let $`T_b=\min\{k\ge1:u(W_k)\ge b\}`$. It is finite almost surely (Lemma 2.2), and $`u(W_{T_b})<b+2`$ if b ≥ 2.

**Lemma 5.2.** There is an absolute C<sub>5</sub> such that the following holds. Assume (H<sub>M</sub>) and $`C_5\log N\le b\le\min(M,N)`$.

(a) If T is an almost surely finite stopping time, then for every arc I: $`\ 𝐏(u(W_T)\ge b,\,Y(W_T)\in I)\le2\nu(I^{+\kappa})`$ with $`\kappa=N^{C_5}e^{-b}`$. In particular
$`𝐏(u(W_T)\ge b,\,|Y(W_T)-x|\le\rho)\lesssim(\rho+e^{-b})^{10/11}`$ for x ∈ X, ρ ≥ 0.

(b) For $`B=W_{T_b}`$, x ∈ X, ρ ≥ 0: $`\ 𝐏(|x_B-x|\le\rho)\lesssim(\rho+e^{-b})^{10/11}`$.

*Proof.* (a) Let y ∼ ν be independent of the letters, and $`\delta=(100\Lambda)^{-2}`$. By Lemma 5.1(a) and $`e^{-M}\le e^{-b}\le\delta`$, $`\nu(B(x,2\delta))\le\frac12`$ for all x. So given g = W<sub>T</sub> with
u(g) ≥ b, with probability at least ½ we have $`|y-x_g|\ge2\delta`$, $`|\sin(y-x_g)|\ge\delta`$ and, by (1.2), $`|gy-Y(g)|\le2e^{-b}/\delta\le\kappa`$. Since W<sub>T</sub> y ∼ ν by (2.4),
$`\frac12𝐏(u(W_T)\ge b,Y(W_T)\in I)\le𝐏(W_Ty\in I^{+\kappa})=\nu(I^{+\kappa})`$. The second statement follows from Lemma 5.1(a), as M ≥ b (it is trivial if
ρ+κ > 1).

(b) Let $`T_0=\lceil N^{4+2/c_2}\rceil`$. By (2.1) and $`\lambda^2\ge N^{-2/c_2}`$, $`𝐏(T_b>T_0)\le𝐏(u(W_{T_0})<b)\le2e^{N/2-c_1N^4}\le e^{-b}`$. By Lemma 1.2 and (a) for the constant time k,
```math
𝐏(T_b\le T_0,|x_B-x|\le\rho)\le\sum_{k\le T_0}𝐏(u(W_k)\ge b,|x_{W_k}-x|\le\rho)=\sum_{k\le T_0}𝐏(u(W_k)\ge b,|Y(W_k)-Jx|\le\rho)\lesssim T_0(\rho+e^{-b})^{10/11}. ∎
```

## 6. A twisted transfer operator

In this section (H<sub>M</sub>) holds, $`2C_5\log N\le b\le\min(M,N)`$, $`B=W_{T_b}`$. For η ∈ 𝐑 and bounded Borel F: X → 𝐂 let
```math
(ℒ_\eta F)(z)=𝐄\big[|B\hat z|^{i\eta}F(Bz)\big].
```
Let $`[F]=\sup_{x\ne y}|F(x)-F(y)|\,d(x,y)^{-1/2}`$ and $`\|F\|_\eta=\max(\|F\|_\infty,|\eta|^{-26}[F])`$.

**Proposition 6.1.** If |η| ≥ 2 and 70 log|η| ≤ b, then $`\|ℒ_\eta F\|_\eta\lesssim\|F\|_\eta`$ and
$`\|ℒ_\eta^2F\|_\eta\lesssim|\eta|^{-2/11}\|F\|_\eta`$.

*Proof.* Let ‖F‖<sub>η</sub> = 1, so ‖F‖<sub>∞</sub> ≤ 1, $`[F]\le|\eta|^{26}`$. We may assume |η| ≥ 10 in the last step below, because $`\|ℒ^2_\eta F\|_\infty\le1`$. We use $`e^{b}\le\|B\|^2\le e^{b+2}`$, $`|B\hat x|\ge\max(\|B\||\sin(x-x_B)|,\|B\|^{-1})`$ and Lemma 5.2(b).
The event $`|\sin(x-x_B)|<e^{-b}`$ has probability $`\lesssim e^{-10b/11}`$, and there we use the bound $`\|B\|\le e^{b/2+1}`$. Summing over dyadic values of $`|\sin(x-x_B)|\ge e^{-b}`$ on the rest we get, uniformly in x ∈ X,
```math
𝐄\min\big(|\sin(x-x_B)|^{-1/2},\|B\|\big)\lesssim1,\qquad 𝐄|B\hat x|^{-1}\le𝐄\min\Big(\|B\|,\frac{1}{\|B\||\sin(x-x_B)|}\Big)\lesssim e^{-b/2}e^{b/11}=e^{-9b/22}.\qquad(6.1)
```

*Hölder seminorm.* Let x ≠ y, d = d(x,y). Choose the signs of x̂, ŷ so that $`|\hat x-\hat y|\le\sqrt2\,d`$. Then $`\big|\log|B\hat x|-\log|B\hat y|\big|\le\sqrt2\,d\,\|B\|/\min(|B\hat x|,|B\hat y|)`$. With $`|e^{is}-1|\le\min(2,|s|)\le\sqrt{2|s|}`$,
```math
𝐄\big||B\hat x|^{i\eta}-|B\hat y|^{i\eta}\big|\le C(|\eta|d)^{1/2}\sum_{z\in\{x,y\}}𝐄\min\big(|\sin(z-x_B)|^{-1/2},\|B\|\big)\lesssim(|\eta|d)^{1/2}.
```
Also $`𝐄|F(Bx)-F(By)|\le[F]\,d^{1/2}\,𝐄(|B\hat x||B\hat y|)^{-1/2}\lesssim[F]d^{1/2}e^{-9b/22}`$. Hence, as $`\frac9{22}b\ge28\log|\eta|`$,
```math
[ℒ_\eta F]\lesssim|\eta|^{1/2}+e^{-9b/22}|\eta|^{26}\lesssim|\eta|^{1/2}.\qquad(6.2)
```
So $`|\eta|^{-26}[ℒ_\eta F]\lesssim|\eta|^{-25}`$. This proves the first assertion. The same estimate for ℒ<sub>η</sub> F in place of F gives $`|\eta|^{-26}[ℒ_\eta^2F]\lesssim|\eta|^{-25}\|ℒ_\eta F\|_\eta\lesssim|\eta|^{-25}`$. So for the second assertion it remains to bound $`\|ℒ_\eta^2F\|_\infty`$.

*An L<sup>2</sup> bound.* Let 𝒢 = ℒ<sub>η</sub> F and let B′ be an independent copy of B. Then
```math
\int_X|𝒢|^2dz=𝐄\int_Xe^{i\eta\beta(z)}F(Bz)\overline{F(B'z)}\,dz,\qquad\beta(z)=\log|B\hat z|-\log|B'\hat z|.\qquad(6.3)
```
Let $`\delta=|\eta|^{-1/2}`$. If $`|x_B-x_{B'}|\le2\delta`$ we bound the inner integral by π; this has probability $`\lesssim(\delta+e^{-b})^{10/11}\lesssim|\eta|^{-5/11}`$. Let $`|x_B-x_{B'}|>2\delta`$. Remove
$`B(x_B,\delta)\cup B(x_{B'},\delta)`$ from X; two arcs I remain. For z, z′ ∈ I, $`d(Bz,Bz')\le(|B\hat z||B\hat z'|)^{-1}\le Ce^{-b}\delta^{-2}`$, so F(Bz) varies on I by at most
$`C|\eta|^{26}e^{-b/2}\delta^{-1}\le C|\eta|^{-1}`$; the same is true for F(B′z). On I, by (1.2),
```math
\beta'(z)=\cot(z-x_B)-\cot(z-x_{B'})+O(e^{-2b}\delta^{-3})=\frac{\sin(x_B-x_{B'})}{\sin(z-x_B)\sin(z-x_{B'})}+O(e^{-2b}\delta^{-3}),
```
so |β′| ≥ δ/2. β′ is a quotient of trigonometric polynomials of bounded degree, so I is a union of boundedly many arcs on which β′ is monotone. By van der Corput's
lemma $`|\int_Ie^{i\eta\beta}dz|\le C/(|\eta|\delta)`$. Altogether
```math
\int_X|𝒢|^2dz\lesssim|\eta|^{-5/11}+\delta+|\eta|^{-1}+\frac1{|\eta|\delta}\lesssim|\eta|^{-5/11}.\qquad(6.4)
```

*From L<sup>2</sup> to the supremum.* $`|(ℒ_\eta^2F)(z_0)|=|𝐄|B\hat z_0|^{i\eta}𝒢(Bz_0)|\le(𝐄|𝒢(Bz_0)|^2)^{1/2}`$: at this point the phase is no longer needed. Let ρ = |η|<sup>−2</sup> and partition X into arcs I of length
between ρ and 2ρ. If $`|z_0-x_B|>|\eta|^{-1}`$, then $`|Bz_0-Y(B)|\le Ce^{-b}|\eta|\le\rho`$ by (1.2). Also $`N^{C_5}e^{-b}\le e^{-b/2}\le\rho`$. So by Lemma 5.2
```math
𝐄|𝒢(Bz_0)|^2\le𝐏(|z_0-x_B|\le|\eta|^{-1})+\sum_I\sup_I|𝒢|^2\,𝐏(Y(B)\in I^{+\rho})\lesssim|\eta|^{-10/11}+\sum_I\sup_I|𝒢|^2\,\nu(I^{+2\rho}).
```
Decompose $`\nu=\nu_1+\nu_2`$ by Lemma 5.1(c) with $`t=|\eta|^{1/11}`$. The sum with ν<sub>2</sub> is at most $`C\nu_2(X)\lesssim|\eta|^{-10/11}`$. Since $`\sup_I|𝒢|^2-\inf_I|𝒢|^2\le2[𝒢](2\rho)^{1/2}\lesssim|\eta|^{-1/2}`$ by (6.2), the
sum with ν<sub>1</sub> is at most $`\sum_I\sup_I|𝒢|^2\cdot 12t\rho\lesssim t\big(\int|𝒢|^2dz+|\eta|^{-1/2}\big)\lesssim|\eta|^{\frac1{11}-\frac5{11}}`$. So $`\|ℒ_\eta^2F\|_\infty^2\lesssim|\eta|^{-4/11}`$. ∎

## 7. An oscillatory average

Let D ≥ 1, b = 1000D, and let $`B_1,\dots,B_{22}`$ be independent copies of $`W_{T_b}`$, $`B^*=B_1B_2\cdots B_{22}`$. Then B<sup>\*</sup> has the law of $`W_{T^*}`$ for a stopping time T<sup>\*</sup> (stop, start
afresh, 22 times), so $`\nu=𝐄(B^*)_*\nu`$, and $`u(B^*)\le22b+44`$.

**Proposition 7.1.** Assume (H<sub>M</sub>), $`N^{1/10}\le D`$ and $`1000D\le\min(M,N)`$. For all $`w\in{𝔰𝔩}_2(𝐑)`$ with |w| = 1, all y ∈ X and all $`Q\in[e^D,e^{12D}]`$
```math
\big|𝐄\exp\big(iQe^{-22b}q_w(B^*\hat y)\big)\big|\lesssim e^{-D/500}.
```
Moreover $`𝐏(2\log|B^*\hat y|<22b-D/10)\lesssim e^{-D/500}`$ for all y ∈ X.

*Proof.* As $`D\ge N^{1/10}`$ and $`N\ge\lambda^{-c_2}`$, for small λ we have $`b\ge2C_5\log N`$, as required in Lemma 5.2 and in Section 6, and D is larger than any absolute constant needed below. Let z<sub>i</sub> be the direction of $`B_{i+1}\cdots B_{22}\hat y`$ (z<sub>22</sub> = y); it is independent of B<sub>i</sub>. Put z = B<sup>\*</sup> y and
```math
𝐭=2\log|B^*\hat y|-22b=\sum_{i=1}^{22}\big(2\log|B_i\hat z_i|-b\big)\le44 .
```
By (1.2) $`|B_i\hat z_i|^2\ge e^b\sin^2(z_i-x_{B_i})`$. If 𝐭 < −D/10, then $`|\sin(z_i-x_{B_i})|<e^{-D/440}`$ for some i. By Lemma 5.2(b) the probability is $`\lesssim e^{-\frac{10}{11}\cdot\frac D{440}}\le e^{-D/500}`$. This is the last statement.

By (1.3) $`\{x:|q_w(\hat x)|\le s\}`$ is contained in two arcs of length at most C√s, for every s > 0. We have $`z=B_1z_1`$, and if $`|z_1-x_{B_1}|\ge e^{-D/20}`$, then z is within $`Ce^{-b+D/20}\leq e^{-D/20}`$ of
Y(B<sub>1</sub>). So by Lemma 5.2
```math
𝐏(|q_w(\hat z)|< e^{-D/10})\lesssim e^{-D/22}.\qquad(7.1)
```

Let $`\chi_1\in C_c^\infty(𝐑)`$, 0 ≤ χ<sub>1</sub> ≤ 1, χ<sub>1</sub> = 1 on [−D/10,44], $`\mathrm{supp}\,\chi_1\subset[-D/5,50]`$, with derivatives bounded independently of D, and let $`\chi_2(x)=\chi(e^{D/10}q_w(\hat x))`$ with
χ ∈ C<sup>∞</sup>(𝐑), 0 ≤ χ ≤ 1, χ(s) = 1 for |s| ≥ 1, χ(s) = 0 for |s| ≤ ½. Put
```math
g(t,x)=\chi_1(t)\chi_2(x)\exp(iQe^tq_w(\hat x)),\qquad\hat g(\eta,x)=\int_{𝐑}g(t,x)e^{-i\eta t}dt .
```
Since $`q_w(B^*\hat y)=|B^*\hat y|^2q_w(\hat z)=e^{22b+𝐭}q_w(\hat z)`$, the expectation in the proposition equals 𝐄 g(𝐭,z) up to an error $`\lesssim e^{-D/500}`$. By Fourier inversion, and since
$`e^{i\eta𝐭}=e^{-22ib\eta}|B^*\hat y|^{2i\eta}`$,
```math
𝐄\,g(𝐭,z)=\frac1{2\pi}\int_{𝐑}e^{-22ib\eta}\,𝐄\big[|B^*\hat y|^{2i\eta}\,\hat g(\eta,B^*y)\big]d\eta=\frac1{2\pi}\int_{𝐑}e^{-22ib\eta}\,\big(ℒ_{2\eta}^{22}\,\hat g(\eta,\cdot)\big)(y)\,d\eta .\qquad(7.2)
```
We use three estimates for ĝ. Let $`|\eta|\le e^{D/2}`$ and χ<sub>2</sub>(x) ≠ 0. The phase $`\Upsilon(t)=Qe^tq-\eta t`$, $`q=q_w(\hat x)`$, satisfies on supp χ<sub>1</sub>: $`Qe^t|q|\ge\frac12e^{D-D/5-D/10}`$, so $`|\Upsilon'|\ge\frac14e^{0.7D}`$
and $`|\Upsilon''|,|\Upsilon'''|\le2|\Upsilon'|`$. Two integrations by parts give $`|\hat g(\eta,x)|\le CDe^{-1.4D}`$. Next, $`|\partial_t^jg|\le C_je^{12jD}`$, so $`|\hat g(\eta,x)|\le C_jD(e^{12D}/|\eta|)^j`$ for j ≥ 0. Finally
$`|\partial_xg|\le Ce^{12D}`$, and therefore $`[\hat g(\eta,\cdot)]\le CDe^{12D}`$.

In (7.2) the part $`|\eta|\le e^{D/2}`$ contributes at most $`e^{D/2}CDe^{-1.4D}`$, because $`\|ℒ_{2\eta}\|_{L^\infty\to L^\infty}\le1`$. The part $`|\eta|\ge e^{14D}`$ contributes at most
$`C_jD\int_{|\eta|\geq e^{14D}}(e^{12D}/|\eta|)^jd\eta\le CDe^{-D}`$ with j = 8. For $`e^{D/2}\le|\eta|\le e^{14D}`$ we have $`\|\hat g(\eta,\cdot)\|_{2\eta}\le CD`$, since $`|2\eta|^{26}\ge e^{13D}`$, and $`70\log|2\eta|\le980D+50\le b`$. So Proposition 6.1, used 11
times, gives $`|ℒ_{2\eta}^{22}\hat g(\eta,\cdot)|\lesssim D|\eta|^{-2}`$, and this part contributes $`\lesssim De^{-D/2}`$. ∎

## 8. A small random displacement removes a frequency band

Fix an even $`K\in C_c^\infty((-1,1))`$, K ≥ 0, ∫K = 1, and for real n ≥ 1 let $`K_n(x)=e^nK(e^nx)`$, $`\kappa_n=K_n-K_{n-1}`$, as functions on X (they are supported near 0). Then
$`\|\kappa_n\|_1\le2`$, $`\kappa_n=\tilde\kappa_n'`$ with $`\mathrm{supp}\,\tilde\kappa_n\subset[-e^{1-n},e^{1-n}]`$, $`\|\tilde\kappa_n\|_1\le Ce^{-n}`$, $`\|\kappa_n'\|_1\le Ce^n`$. For a measure m on G or a point g ∈ G,
$`m*\nu=\int g_*\nu\,dm(g)`$, δ<sub>P</sub>\*m is the image of m under g ↦ Pg.

**Proposition 8.1.** Let C<sub>6</sub> be an absolute constant. Assume (H<sub>M</sub>), $`D\ge N^{1/10}`$, 1000D ≤ M, 30000D ≤ N, and put s = 22020D. Let V<sub>0</sub>, P ∈ G and let ω be a probability measure on
$`{𝔰𝔩}_2(𝐑)`$ with
```math
|v|\le C_6e^{-s}\ \ (\omega\text{-a.e.}),\qquad \sup_{v_0}\omega\{v:|v-v_0|\le C_6^{-1}e^{-s-D}\}\le C_6e^{-q},\qquad\big|N-u(PV_0)-s-5D\big|\le\tfrac D2 .
```
Let ω′ be the law of V<sub>0</sub>e<sup>v</sup>, v ∼ ω. Then
```math
\|\kappa_N*(\delta_P*\omega'*\nu)\|_{L^1(X)}\lesssim e^{-q/2}+e^{-D/1000}.
```

*Proof.* Let ψ be measurable, |ψ| ≤ 1, φ = κ<sub>N</sub>\*ψ. Since κ<sub>N</sub> is even, we must bound $`𝐄\varphi(PV_0e^vx)`$ with v ∼ ω and x ∼ ν independent. We have |φ| ≤ 2, $`\mathrm{Lip}\,\varphi\le Ce^N`$, and
φ = Φ′, $`\Phi=\tilde\kappa_N*\psi`$, $`|\Phi|\le Ce^{-N}`$. Let b = 1000D, let B<sup>\*</sup> be as in Section 7 and y ∼ ν, all independent. Then x may be replaced by B<sup>\*</sup> y. Put $`G_0=PV_0`$ and
```math
\Theta=G_0B^*,\qquad v_B=(B^*)^{-1}vB^*,\qquad G_0e^vB^*y=\Theta(e^{v_B}y),\qquad|v_B|\le\|B^*\|^2|v|\le Ce^{22b-s}=Ce^{-20D}.\qquad(8.1)
```

**The good set.** $`u(G_0)\ge N-s-5.5D>1`$. Consider the conditions

(g1) $`u(B^*)\ge22b-D/10`$; (g2) $`|Y(B^*)-x_{G_0}|\ge e^{-D/10}`$; (g3) $`|y-x_{B^*}|\ge e^{-D/10}`$.

(g1) fails with probability $`\lesssim e^{-D/500}`$ by Proposition 7.1, since $`\|B^*\|\ge|B^*\hat y_0|`$ for any fixed y<sub>0</sub> ∈ X. (g1) implies u(B<sup>\*</sup>) ≥ b; so (g1) holds and (g2) fails with probability $`\lesssim e^{-D/11}`$, by Lemma 5.2(a) for T<sup>\*</sup> and the level b. Given B<sup>\*</sup>, (g3) fails with probability
$`\lesssim e^{-D/11}`$ by Lemma 5.1(a). Partition X into at most Ce<sup>20D</sup> arcs J with $`|J|\leq e^{-20D}`$ and centres y<sub>J</sub>. Call (B<sup>\*</sup>,J) good if (g1), (g2) hold and (g3) holds for some y ∈ J. So (B<sup>\*</sup>,J) is good for the arc J ∋ y with
probability $`\ge1-N^Ce^{-D/500}`$. Let J<sup>\*</sup> be the arc with centre y<sub>J</sub> and length $`C_{10}e^{-20D}`$, where C<sub>10</sub> is an absolute constant, large in terms of C<sub>6</sub>. We claim that for good (B<sup>\*</sup>,J) and y′ ∈ J<sup>\*</sup>
```math
e^{24D}\le e^N\Theta'(y')\le e^{27D},\qquad |(1/\Theta')'(y')|\le Ce^{D/5}/\Theta'(y').\qquad(8.2)
```
Indeed $`|y'-x_{B^*}|\ge\frac12e^{-D/10}`$. So $`|B^*\hat y'|^2\ge ce^{u(B^*)-D/5}`$, and B<sup>\*</sup> y′ is within $`Ce^{-u(B^*)+D/10}`$ of Y(B<sup>\*</sup>); so $`|B^*y'-x_{G_0}|\ge\frac12e^{-D/10}`$ and
$`1/\Theta'(y')=|\Theta\hat y'|^2\ge ce^{u(G_0)+u(B^*)-2D/5}\geq ce^{u(G_0)+22b-D/2}`$. On the other hand $`1/\Theta'\le\|\Theta\|^2\le e^{u(G_0)+22b+44}`$. Since $`N-u(G_0)-22b\in[24.5D,25.5D]`$, the first part of (8.2) follows. By (1.2),
$`|(1/\Theta')'(y')|=|\frac d{dy'}|\Theta\hat y'|^2|\le2\|\Theta\|^2|\sin(y'-x_\Theta)|\le2\|\Theta\||\Theta\hat y'|\le Ce^{D/5}|\Theta\hat y'|^2`$, because $`\|\Theta\|^2\leq e^{u(G_0)+u(B^*)}\le Ce^{2D/5}|\Theta\hat y'|^2`$.

**Reduction to a convolution.** Fix a good (B<sup>\*</sup>,J). For y ∈ J, by (1.4) and (8.1), $`e^{v_B}y=y+q_{v_B}(\hat y)+O(e^{-40D})=y+\tau_v+O(e^{-40D})`$ with
```math
\tau_v=q_{v_B}(\hat y_J)=q_v(B^*\hat y_J),\qquad|\tau_v|\le Ce^{-20D}.
```
Both $`e^{v_B}y`$ and y+τ<sub>v</sub> are in J<sup>\*</sup>. By (8.2) and $`\mathrm{Lip}\,\varphi\le Ce^N`$ the replacement of $`e^{v_B}y`$ by y+τ<sub>v</sub> changes φ(Θ(·)) by at most $`Ce^{27D-40D}`$. Let χ<sub>J</sub> be a smooth cutoff with support in J<sup>\*</sup>, equal to 1 at all points y+τ<sub>v</sub>+ξ with y ∈ J,
$`|\xi|\le e^{-28D}`$, $`|\chi_J'|\le Ce^{20D}`$, and let $`\tilde\varphi=\chi_J\cdot(\varphi\circ\Theta)`$, a function on 𝐑 supported in an interval of length $`\leq Ce^{-20D}`$, with |φ̃| ≤ 2, $`\mathrm{Lip}\,\tilde\varphi\le Ce^{27D}`$. Let
$`\nu_J=(\nu|_J)*K_{28D}`$ (on 𝐑). Then
```math
\int_J\int\varphi(\Theta(e^{v_B}y))\,d\omega(v)d\nu(y)=ℐ_{B^*,J}+O(e^{-D}\nu(J)),\qquadℐ_{B^*,J}=\int\int\tilde\varphi(y+\tau_v)\,d\nu_J(y)\,d\omega(v).\qquad(8.3)
```
With $`\hat F(\xi)=\int F(y)e^{-i\xi y}dy`$ and $`\hat\omega_{B^*,J}(\xi)=\int e^{-i\xi\tau_v}d\omega(v)`$,
```math
ℐ_{B^*,J}=\frac1{2\pi}\int_{𝐑}\hat{\tilde\varphi}(-\xi)\,\hat\nu_J(\xi)\,\hat\omega_{B^*,J}(\xi)\,d\xi .\qquad(8.4)
```
We shall use
```math
\#\{J\}\le Ce^{20D},\qquad\|\tilde\varphi\|_2\le Ce^{-10D},\qquad\sum_J\|\nu_J\|_2^2\le Ce^{28D}\int\nu(B(y,2e^{-28D}))d\nu(y)\le C\Lambda\lesssim1.\qquad(8.5)
```
The last bound is Lemma 5.1(b).

*Low frequencies $`|\xi|\le e^{23D}`$.* As $`\varphi\circ\Theta=(\Phi\circ\Theta)'/\Theta'`$, $`\tilde\varphi=(\chi_J\,\Phi\circ\Theta/\Theta')'-(\chi_J/\Theta')'\,\Phi\circ\Theta`$. By (8.2) and $`|\Phi|\le Ce^{-N}`$ the L<sup>2</sup> norm of $`\chi_J\Phi\circ\Theta/\Theta'`$ is at most $`Ce^{-24D-10D}`$, and
that of $`(\chi_J/\Theta')'\Phi\circ\Theta`$ is at most $`Ce^{20D-24D-10D}`$. So $`\big(\int_{|\xi|\le e^{23D}}|\hat{\tilde\varphi}|^2\big)^{1/2}\le Ce^{-11D}`$. By (8.5) and Cauchy–Schwarz these frequencies contribute at most
$`Ce^{-11D}\sum_J\|\nu_J\|_2\le Ce^{-11D}(\#\{J\})^{1/2}(\sum_J\|\nu_J\|_2^2)^{1/2}\lesssim e^{-D}`$ to $`\sum_J|ℐ_{B^*,J}|`$.

*High frequencies $`|\xi|\ge e^{29D}`$.* $`|\hat\nu_J(\xi)|\le C\nu(J)(|\xi|e^{-28D})^{-12}`$ and $`|\hat{\tilde\varphi}|\le Ce^{-20D}`$. The contribution to $`ℐ_{B^*,J}`$ is at most $`C\nu(J)e^{-20D}e^{29D-12D}=Ce^{-3D}\nu(J)`$.

*Middle frequencies $`e^{23D}\le|\xi|\le e^{29D}`$.* By Cauchy–Schwarz in ξ, then in J and in the expectation, and (8.5), their contribution to $`𝐄\sum_{J:(B^*,J)\text{ good}}|ℐ_{B^*,J}|`$ is at most
```math
C e^{-10D}(Ce^{20D})^{1/2}\Big(\sum_J\int|\hat\nu_J(\xi)|^2\,𝐄|\hat\omega_{B^*,J}(\xi)|^2d\xi\Big)^{1/2}\lesssim\Big(\sup_{J,\ e^{23D}\le|\xi|\le e^{29D}}𝐄|\hat\omega_{B^*,J}(\xi)|^2\Big)^{1/2};
```
here the restriction to good pairs was dropped after the integrand had become non-negative. Since τ<sub>v</sub> is linear in v,
```math
𝐄|\hat\omega_{B^*,J}(\xi)|^2=\iint𝐄\exp\big(-i\xi q_{v-v'}(B^*\hat y_J)\big)d\omega(v)d\omega(v').
```
The pairs with $`|v-v'|\le C_6^{-1}e^{-s-D}`$ contribute at most $`C_6e^{-q}`$. For the others put $`w=(v-v')/|v-v'|`$ and $`Q=|\xi||v-v'|e^{22b}`$. As $`22b-s=-20D`$,
```math
ce^{23D-D-20D}\le Q\le Ce^{29D-20D},
```
so $`Q\in[e^D,e^{12D}]`$ and Proposition 7.1 bounds the inner expectation by $`N^Ce^{-D/500}`$.

Collecting the errors (the bad set, (8.3), the three ranges) we get $`|𝐄\varphi(PV_0e^vx)|\lesssim e^{-D/500}+e^{-D}+(e^{-q}+e^{-D/500})^{1/2}`$. ∎

## 9. One frequency band

**Proposition 9.1.** For every P<sub>0</sub> ≥ 1 there is $`\lambda_1(P_0)>0`$ such that for $`0<\lambda\le\lambda_1(P_0)`$, |E| ≤ 2+2λ and every integer $`N\ge\lambda^{-c_2}`$: if (H<sub>N/2</sub>) holds, then
$`\|\kappa_N*\nu\|_{L^1(X)}\le N^{-P_0}`$.

The idea: we build a random product letter by letter and stop when the last n letters form a word whose information sits at a depth s which fits the remaining distance $`N-u(\text{product})`$. Here
n and s depend on the remaining distance through a deterministic schedule.

### 9.1. Cells and information increments

Put $`\beta_0=1+\frac1{22020}`$ and
```math
𝒩=\{2^j:\ N^{1/6}\le2^j\le(N/(50\Gamma))^{1/3}\},
```
with Γ from Proposition 3.3. For n ∈ 𝒩 let S<sub>n</sub> be the (finite) support of μ<sup>n</sup> and $`R_n=\max_{V\in S_n}\|V\|`$; by Lemma 1.1, $`R_n^2\le\lambda^{-1}e^{14\sqrt\lambda n}`$. Let
```math
s_i=s_i(n)=\tfrac{c_0n}{20}\beta_0^i,\quad D_i=\tfrac{s_i}{22020}=s_{i+1}-s_i,\qquad I_n=\min\{i:s_i\ge2\Gamma n^3\}.
```
So $`I_n\le C\log n`$ and $`s_{I_n}\le2.1\Gamma n^3\le N/20`$.

For g, g′ ∈ G let $`\delta(g,g')=\|g^{-1}g'-1\|=\delta(g',g)`$. For 0 ≤ i ≤ I<sub>n</sub> choose a maximal set $`\{g_1,g_2,\dots\}\subset S_n`$ with mutual δ-distances $`>e^{-s_i}`$, and let the *cell* Q<sub>j</sub> consist of
the V ∈ S<sub>n</sub> for which j is the smallest index with $`\delta(g_j,V)\le e^{-s_i}`$. These cells form a partition of S<sub>n</sub> ("cells of depth s<sub>i</sub>"); g<sub>j</sub> ∈ Q<sub>j</sub> is the centre of Q<sub>j</sub>. Properties:

(c1) $`V=g_je^v`$ with $`|v|\le Ce^{-s_i}`$ for V ∈ Q<sub>j</sub>.
(c2) For each g ∈ G the set $`\{V\in S_n:\delta(g,V)\le e^{-s_i}\}`$ meets at most C cells. (The matrices g<sup>−1</sup>g<sub>j</sub> for these cells are in a ball of radius $`3e^{-s_i}`$ about 1 and are $`ce^{-s_i}`$-separated.)
(c3) There are at most $`CR_n^8e^{4s_i}`$ cells. (The g<sub>j</sub> are matrices of norm at most R<sub>n</sub>, and $`\|g_j-g_k\|\ge e^{-s_i}/R_n`$.)
(c4) A cell of depth $`s_{I_n}`$ has μ<sup>n</sup>-measure at most $`e^{-c_0n}`$. (It lies in $`\{V:\|V-g_j\|\le R_ne^{-2\Gamma n^3}\}`$ and $`R_ne^{-2\Gamma n^3}\le e^{-\Gamma n^3}`$; use Proposition 3.3.)

For V ∈ S<sub>n</sub> let $`\phi_i(V)=-\log\mu^n(Q)`$, where Q ∋ V is the cell of depth s<sub>i</sub>. By (c4) $`\phi_{I_n}\ge c_0n`$. By (c3)
```math
\mu^n\{\phi_0>c_0n/2\}\le CR_n^8e^{4c_0n/20}e^{-c_0n/2}\le C\lambda^{-4}e^{56\sqrt\lambda n-0.3c_0n}\le e^{-0.2c_0n}
```
for small λ, since $`n\ge N^{1/6}`$ and $`\log(1/\lambda)\le C\log N`$. Let $`q_n=c_0n/(4I_n)`$, so $`q_n\ge cn/\log n`$. If $`\phi_0(V)\le c_0n/2`$, then $`\sum_{i<I_n}(\phi_{i+1}(V)-\phi_i(V))\ge c_0n/2`$, and so
$`V\in𝒢_{n,i}:=\{V:\phi_{i+1}(V)-\phi_i(V)\ge2q_n\}`$ for some i < I<sub>n</sub>.

Call a cell Q of depth s<sub>i</sub> *rich* if $`\mu^n(𝒢_{n,i}\cap Q)\ge e^{-q_n}\mu^n(Q)`$, let 𝒢′<sub>n,i</sub> be the union of $`𝒢_{n,i}\cap Q`$ over the rich Q, and $`p_{n,i}=\mu^n(𝒢'_{n,i})`$. As
$`\mu^n(𝒢_{n,i}\setminus𝒢'_{n,i})\le e^{-q_n}`$,
```math
\sum_{i< I_n}p_{n,i}\ge1-e^{-0.2c_0n}-I_ne^{-q_n}\ge\tfrac12.\qquad(9.1)
```
For a rich Q let ω<sub>Q</sub> be the normalized restriction of μ<sup>n</sup> to $`𝒢_{n,i}\cap Q`$. If a cell Q′ of depth s<sub>i+1</sub> contains a point V of $`𝒢_{n,i}\cap Q`$, then
$`\mu^n(Q')=e^{-\phi_{i+1}(V)}\le e^{-2q_n}\mu^n(Q)`$, hence $`\omega_Q(Q')\le e^{-2q_n}\mu^n(Q)/\mu^n(𝒢_{n,i}\cap Q)\le e^{-q_n}`$. Let s = s<sub>i</sub>, D = D<sub>i</sub> (so $`s+D=s_{i+1}`$), let V<sub>0</sub> be the centre of Q and $`V=V_0e^v`$. By (c1), and by (c2) at depth s<sub>i+1</sub>, *the law ω of v under
ω<sub>Q</sub> satisfies the first two conditions of Proposition 8.1 with q = q<sub>n</sub> and an absolute C<sub>6</sub>; ω<sub>Q</sub> is the measure ω′ there.*

### 9.2. The schedule

For ℓ ∈ 𝐙 let 𝒫<sub>ℓ</sub> be the set of pairs (n,i), n ∈ 𝒩, 0 ≤ i < I<sub>n</sub>, with $`e^\ell\le s_i(n)<e^{\ell+1}`$, and $`w_\ell=\max_{𝒫_\ell}p_{n,i}\,s_i(n)/n`$ (w<sub>ℓ</sub> = 0 if 𝒫<sub>ℓ</sub> = ∅). For given
n there are at most $`1+1/\log\beta_0\le C`$ indices i with $`(n,i)\in𝒫_\ell`$, and then $`\frac{c_0n}{20}\le e^{\ell+1}`$. As the n ∈ 𝒩 are powers of 2,
```math
\sum_{(n,i)\in𝒫_\ell}p_{n,i}\le w_\ell\sum_{(n,i)\in𝒫_\ell}\frac n{s_i(n)}\le w_\ell\,Ce^{-\ell}\sum_{n\in𝒩,\ n\le20e^{\ell+1}/c_0}n\le Cw_\ell .
```
Summing over ℓ and using (9.1): $`\sum_\ell w_\ell\ge c\,\#𝒩\ge c\log N`$. So for ℓ in one of the two parity classes we still have $`\sum w_\ell\ge c\log N`$. Let $`\ell_1>\ell_2>\dots>\ell_m`$ be the elements of this class
with w<sub>ℓ</sub> > 0, and for each ℓ = ℓ<sub>k</sub> let $`(n_k,i_k)\in𝒫_{\ell_k}`$ attain the maximum. Write $`s^{(k)},D^{(k)},p^{(k)}`$ for the corresponding $`s_i,D_i,p_{n,i}`$. Then
```math
\sum_{k=1}^mp^{(k)}\,\frac{s^{(k)}}{n_k}\ge c\log N.\qquad(9.2)
```
Let $`ℐ_k=[s^{(k)}+4.9D^{(k)},\,s^{(k)}+5.1D^{(k)}]`$. Since $`s^{(k)}\in[e^{\ell_k},e^{\ell_k+1})`$ and $`\ell_{k+1}\le\ell_k-2`$, the interval ℐ<sub>k+1</sub> lies below s<sup>(k)</sup>. All ℐ<sub>k</sub> are contained in
[0,N/10].

### 9.3. The stopping time

For n ∈ 𝒩 put $`\varepsilon_n=\log(1/\lambda)+14\sqrt\lambda\,n`$. By Lemma 1.1 u(V) ≤ ε<sub>n</sub> for *all* V ∈ S<sub>n</sub>, so $`|u(PV)-u(P)|\le\varepsilon_n`$ for all P ∈ G. As $`n\ge N^{1/6}\ge\lambda^{-c_2/6}`$,
```math
\varepsilon_n\le\lambda^{c_2/12}n,\qquad\varepsilon_n\le10^{-3}D_i(n)\quad(0\le i< I_n)\qquad(9.3)
```
for small λ, because $`D_i(n)\ge cn`$.

*The procedure.* We read the letters $`A_1,A_2,\dots`$; P denotes the product of the letters read so far and t = N−u(P); at the start P = 1, t = N. There are phases k = 1, …, m. In phase k:
- if t > max ℐ<sub>k</sub>, read one more letter;
- if t ∈ ℐ<sub>k</sub>, make a *trial*: read n<sub>k</sub> more letters, let V be their product. If $`V\in𝒢'_{n_k,i_k}`$, the procedure ends with *success*. Otherwise continue with phase k (and the new P);
- if t < min ℐ<sub>k</sub>, go to phase k+1. If k = m, the procedure ends with *failure*.

Let T be the number of letters read at the end. T is a stopping time and it is finite almost surely, because u(W<sub>n</sub>) → ∞ almost surely.

*Failure is unlikely.* A single letter changes t by at most $`2<0.2D^{(k)}`$, so it cannot jump over ℐ<sub>k</sub>; a trial changes t by at most $`\varepsilon_{n_k}\le10^{-3}D^{(k)}`$. Phase k−1 ends with $`t\ge\minℐ_{k-1}-\varepsilon_{n_{k-1}}>s^{(k-1)}>\maxℐ_k`$; so phase k begins above ℐ<sub>k</sub> (also for k = 1). To pass from
above ℐ<sub>k</sub> to below ℐ<sub>k</sub>, t must decrease through an interval of length at least $`0.2D^{(k)}-2`$ by trials alone (after the last moment at which t is above ℐ<sub>k</sub>, one letter lowers t by at most 2, and then only trials follow). So without success at least
```math
m_k=\Big\lfloor\frac{0.2D^{(k)}-2}{\varepsilon_{n_k}}\Big\rfloor\ge\frac{0.1D^{(k)}}{\varepsilon_{n_k}}\ge c\,\lambda^{-c_2/12}\,\frac{s^{(k)}}{n_k}
```
trials are made in phase k. When a trial begins, its word V is independent of everything before, with law $`\mu^{n_k}`$. Conditioning successively at the beginning of the first m<sub>k</sub> trials, we see that the probability of no success in phase k, given the past, is at most $`(1-p^{(k)})^{m_k}\le e^{-p^{(k)}m_k}`$.
By (9.2)
```math
𝐏(\text{failure})\le\exp\Big(-c\lambda^{-c_2/12}\sum_kp^{(k)}\frac{s^{(k)}}{n_k}\Big)\le N^{-c\lambda^{-c_2/12}} .\qquad(9.4)
```

*Conclusion.* By (2.4) $`\nu=𝐄(W_T)_*\nu`$. Decompose according to failure, or success in the j-th trial of phase k with V in the rich cell Q. Whether the j-th trial of phase k takes place, and the product P before it, is determined by
the letters before this trial; V is independent of them. Hence
```math
\nu=\sum_{k,j,Q}𝐄\big[1_{\{\text{trial }(k,j)\text{ takes place}\}}\,\mu^{n_k}(𝒢_{n_k,i_k}\cap Q)\ \delta_P*\omega_Q*\nu\big]+𝐄[1_{\text{failure}}(W_T)_*\nu].\qquad(9.5)
```
In the terms of the sum $`N-u(P)\inℐ_k`$, and for the centre $`V_0\in S_{n_k}`$ of Q we have $`|u(PV_0)-u(P)|\le10^{-3}D^{(k)}`$; so $`|N-u(PV_0)-s^{(k)}-5D^{(k)}|\le\frac12D^{(k)}`$. Moreover $`D^{(k)}\ge cn_k\geq N^{1/10}`$, $`30000D^{(k)}\le2s^{(k)}\le N/10`$, and $`1000D^{(k)}\le N/2=:M`$. By Proposition 8.1
```math
\|\kappa_N*(\delta_P*\omega_Q*\nu)\|_1\le N^C\big(e^{-q_{n_k}/2}+e^{-D^{(k)}/1000}\big)\le\exp(-N^{1/8})
```
for small λ, since $`q_n\ge cn/\log n`$ and $`n_k\ge N^{1/6}`$. The coefficients in the sum in (9.5) add up to $`𝐏(\text{success})\le1`$. So $`\|\kappa_N*\nu\|_1\le e^{-N^{1/8}}+2N^{-c\lambda^{-c_2/12}}`$, which is at most $`N^{-P_0}`$ if λ is small
depending on P<sub>0</sub>. ∎

## 10. From closeness in L<sup>1</sup> to a bound in L<sup>p</sup>

Here λ is small, |E| ≤ 2+2λ, $`\Lambda_0:=\lambda^{-C_0}`$, $`N_0:=\lfloor\lambda^{-c_2}\rfloor`$. By Proposition 4.1
```math
\nu(B(x,\rho))\le\Lambda_0\rho\quad(e^{-N_0}\le\rho\le1),\qquad f_0:=\nu*K_{N_0}\ \text{ satisfies }\ 0\le f_0\le C_7\Lambda_0 .\qquad(10.1)
```
For a finite signed measure η on X and M ≥ 0 let
```math
|\eta|_M=\sup\Big\{\int\psi\,d\eta:\ |\psi|\le1,\ \mathrm{Lip}(\psi)\le e^M\Big\}.
```

**Proposition 10.1.** There is an absolute C<sub>8</sub> such that with $`s=C_8\Lambda_0^2`$ the following holds. Let $`e^{-N_0/2}\le\varepsilon\le1`$, M<sub>1</sub> ≥ 0 and suppose $`|\nu-f_0dx|_{M_1}\le\varepsilon`$. Let $`0\le M\le M_1-\log(440\Lambda_0^3/\varepsilon)`$. Then
```math
\nu(ℰ_M(3st))\le2000\,\varepsilon\,\nu(ℰ_M(t))\qquad\text{for all }t\ge\Lambda_0 .
```

*Proof.* Write t′ = 3t. For x ∈ X and a level τ ≥ Λ<sub>0</sub> let $`\rho_\tau(x)=\max\{\rho\in[e^{-M},1]:\nu(B(x,\rho))\ge2\tau\rho\}`$ if this set is not empty; the maximum exists, since the balls are closed. Then $`\nu(B(x,\rho))<2\tau\rho`$ for
ρ > ρ<sub>τ</sub>(x) (for ρ > 1 trivially). By (10.1) $`\rho_\tau(x)<e^{-N_0}`$.

**First covering.** Every $`x\inℰ_M(st')`$ lies in ℰ<sub>M</sub>(t′). By Vitali's lemma for the balls $`B(x,2\rho_{t'}(x))`$, x ∈ ℰ<sub>M</sub>(t′), there are countably many x<sub>j</sub>, with $`\rho_j=\rho_{t'}(x_j)`$, such that the $`B(x_j,2\rho_j)`$ are disjoint and
$`ℰ_M(t')\subset\bigcup_jB(x_j,6\rho_j)`$ (choose each ball with radius at least half of the supremum of the radii still available). Fix j and put $`I=B(x_j,10\rho_j)`$, $`2I=B(x_j,20\rho_j)`$, $`\rho_I=10\rho_j`$. Then
```math
\nu(2I)<2t'\cdot20\rho_j=4t'\rho_I,\qquad\nu(2I)\le20\,\nu(B(x_j,\rho_j)),\qquad\nu(2I)\leq 20\Lambda_0e^{-N_0}<\tfrac18 .\qquad(10.2)
```

**Second covering.** Let $`ℰ=ℰ_M(st')\cap B(x_j,6\rho_j)`$ and x ∈ ℰ, $`\rho=\rho_{st'}(x)`$. Then ρ < ρ<sub>j</sub>: otherwise $`B(x,\rho)\subset B(x_j,7\rho)`$, so $`2st'\rho\le\nu(B(x,\rho))<2t'\cdot7\rho`$, which is false for s ≥ 7. Again by Vitali's
lemma there are x<sub>i</sub>′ ∈ ℰ, $`\rho'_i=\rho_{st'}(x_i')<\rho_j`$, with disjoint $`B(x_i',2\rho_i')`$ and $`ℰ\subset\bigcup_iB(x_i',6\rho_i')`$. Let
```math
\psi(x)=\sum_i\big(1-\rho_i'^{-1}\,\mathrm{dist}(x,B(x_i',\rho_i'))\big)_+ .
```
Then 0 ≤ ψ ≤ 1, Lip(ψ) ≤ e<sup>M</sup> (the supports $`B(x_i',2\rho_i')`$ are disjoint and $`\rho_i'\ge e^{-M}`$), ψ = 1 on each $`B(x_i',\rho_i')`$, and $`\mathrm{supp}\,\psi\subset B(x_j,8\rho_j)\subset I`$. By the choice of ρ<sub>i</sub>′,
```math
\nu(ℰ)\le\sum_i\nu(B(x_i',6\rho_i'))\le6\sum_i2st'\rho_i'\le6\sum_i\nu(B(x_i',\rho_i'))\le6\int\psi\,d\nu,\qquad\int\psi\,dx\le\sum_i4\rho_i'\le\frac2{st'}\int\psi\,d\nu.\qquad(10.3)
```

**Stopping at a prescribed conditional mass.** Let $`a_k=\nu(W_k^{-1}(2I))=((W_k)_*\nu)(2I)`$ and $`T=\min\{k\ge0:a_k\ge1/8\}`$. We have $`a_0=\nu(2I)<1/8`$. By stationarity a<sub>k</sub> is the mean of its two possible values at time k+1, so
$`a_{k+1}\le2a_k`$ and $`\frac18\le a_T<\frac14`$ if T < ∞. If z<sub>∞</sub> is in the interior of 2I, then a<sub>k</sub> → 1 by Lemma 2.2(b), and so T < ∞. By (2.4), applied to φ = ψ and to φ = 1<sub>2I</sub>,
```math
\int\psi\,d\nu=𝐄\Big[1_{T<\infty}\int\psi(W_Ty)\,d\nu(y)\Big],\qquad𝐏(T<\infty)\le8\,\nu(2I).\qquad(10.4)
```

**Geometry at the stopping time.** Let T < ∞, g = W<sub>T</sub>, S = g<sup>−1</sup>. The arc S((2I)<sup>c</sup>) has ν-measure at least ¾. So its length is at least 1/Λ<sub>0</sub> by (10.1). Let x ∈ I. By (1.1), and as $`|x-y|\ge\rho_I`$ for y ∉ 2I,
```math
\frac1{\Lambda_0}\le\int_{(2I)^c}S'(y)dy=\int_{(2I)^c}\frac{d(Sx,Sy)^2}{S'(x)d(x,y)^2}dy\le\frac1{S'(x)}\int_{|x-y|\ge\rho_I}\frac{\pi^2}{4|x-y|^2}dy\le\frac5{S'(x)\rho_I};\qquad\text{so}\quad S'\le\frac{5\Lambda_0}{\rho_I}\text{ on }I.\qquad(10.5)
```
Let $`z_0\in(2I)^c`$ be the point for which Sz<sub>0</sub> is the midpoint of S((2I)<sup>c</sup>). For x ∈ I we have $`|Sx-Sz_0|\ge1/(2\Lambda_0)`$, so $`d(Sx,Sz_0)\ge1/(\pi\Lambda_0)`$. For x, x′ ∈ I also
$`|x'-z_0|\le|x-z_0|+2\rho_I\le3|x-z_0|`$. By (1.1)
```math
\frac{S'(x)}{S'(x')}=\frac{d(Sx,Sz_0)^2}{d(Sx',Sz_0)^2}\cdot\frac{d(x',z_0)^2}{d(x,z_0)^2}\le(\pi\Lambda_0)^2\Big(\frac{3\pi}2\Big)^2\le220\Lambda_0^2\qquad(x,x'\in I).\qquad(10.6)
```

*Case 1: $`|S(I)|\le\varepsilon/\Lambda_0`$.* Then $`\int\psi(gy)d\nu(y)\le\nu(S(I))\le\Lambda_0\max(|S(I)|,e^{-N_0})\le\varepsilon`$, as $`\Lambda_0e^{-N_0}\le\varepsilon`$.

*Case 2: $`|S(I)|>\varepsilon/\Lambda_0`$.* Then $`\sup_IS'\ge\varepsilon/(2\rho_I\Lambda_0)`$, and by (10.6) $`\inf_IS'\ge\varepsilon/(440\rho_I\Lambda_0^3)`$. The function ψ∘g vanishes outside the arc S(I) and at its end points, and on S(I) we have
$`g'(y)=1/S'(gy)\le440\rho_I\Lambda_0^3/\varepsilon`$. So $`\mathrm{Lip}(\psi\circ g)\le e^M\cdot440\Lambda_0^3/\varepsilon\le e^{M_1}`$. By hypothesis, (10.1) and (10.5)
```math
\int\psi(gy)\,d\nu(y)\le\varepsilon+\int\psi(gy)f_0(y)\,dy\le\varepsilon+C_7\Lambda_0\int_I\psi(x)S'(x)\,dx\le\varepsilon+\frac{5C_7\Lambda_0^2}{\rho_I}\int\psi\,dx .
```
In both cases the last bound holds. With (10.4), (10.2) and (10.3)
```math
\int\psi\,d\nu\le8\nu(2I)\Big(\varepsilon+\frac{5C_7\Lambda_0^2}{\rho_I}\cdot\frac2{st'}\int\psi\,d\nu\Big)\le8\varepsilon\,\nu(2I)+\frac{320C_7\Lambda_0^2}{s}\int\psi\,d\nu .
```
With $`C_8=640C_7+7`$ and $`s=C_8\Lambda_0^2`$ we get $`\int\psi\,d\nu\le16\varepsilon\,\nu(2I)`$, and by (10.3), (10.2)
```math
\nu\big(ℰ_M(st')\cap B(x_j,6\rho_j)\big)\le96\,\varepsilon\,\nu(2I)\le1920\,\varepsilon\,\nu(B(x_j,\rho_j)).
```
The balls $`B(x_j,\rho_j)`$ are disjoint, and each of their points y is in ℰ<sub>M</sub>(t′/3), because $`\nu(B(y,2\rho_j))\ge\nu(B(x_j,\rho_j))\ge2t'\rho_j>2\frac{t'}3(2\rho_j)`$. Summation over j gives the assertion, as t′ = 3t. ∎

**Corollary 10.2.** Let p ≥ 1 and suppose in Proposition 10.1 that also $`2000\,\varepsilon\le(3s)^{-2p}`$. Then $`\nu(ℰ_M(t))\le(3s\Lambda_0/t)^p`$ for all t > 0.

*Proof.* By induction $`\nu(ℰ_M((3s)^j\Lambda_0))\le(3s)^{-2pj}`$ for j ≥ 0. If $`(3s)^j\Lambda_0\le t<(3s)^{j+1}\Lambda_0`$ with j ≥ 1, then $`\nu(ℰ_M(t))\le(3s)^{-2pj}\le(3s)^{-p(j+1)}\le(\Lambda_0/t)^p`$. For t < 3sΛ<sub>0</sub> the bound is
trivial. ∎

## 11. Proof of Theorem 1

Let p ≥ 10 be given. The constants are chosen in this order. c<sub>2</sub>, C<sub>0</sub> come from Proposition 4.1; $`\Lambda_0=\lambda^{-C_0}`$, $`s=C_8\Lambda_0^2`$, $`3s\Lambda_0\le\Lambda=\lambda^{-C_2}`$ with $`C_2=3C_0+1`$, for small λ. Let
$`\varepsilon=\lambda^{C_9}`$, where $`C_9=C_9(p)`$ is so large that $`2000\,\varepsilon\le(3s)^{-2p}`$ for small λ. Let $`P_0=P_0(p)\ge3`$ be such that $`c_2(P_0-1)\ge C_9+1`$. Finally let λ be small, depending on p; in particular
$`\lambda\le\lambda_1(P_0)`$ from Proposition 9.1, and $`\varepsilon\ge e^{-N_0/2}`$. Fix E with |E| ≤ 2+2λ.

Put $`d_k=\|\kappa_k*\nu\|_{L^1(X)}`$ and $`A=\log(880\Lambda_0^3/\varepsilon^2)\le C(p)\log(1/\lambda)`$, so A ≤ N<sub>0</sub>/8.

**Claim.** $`d_k\le k^{-P_0}`$ for all integers k > N<sub>0</sub>, and for all M ≥ 0
```math
\nu(ℰ_M(t))\le(\Lambda/t)^p\qquad(t>0).\qquad(11.1)
```

*Proof.* Suppose that N<sub>1</sub> ≥ N<sub>0</sub> is an integer and $`d_k\le k^{-P_0}`$ for $`N_0<k\le N_1`$ (for N<sub>1</sub> = N<sub>0</sub> this is no condition). We show (11.1) for M ≤ N<sub>1</sub>−A. Let $`M_1=N_1-\log(2/\varepsilon)`$ and let |ψ| ≤ 1, $`\mathrm{Lip}(\psi)\le e^{M_1}`$. Since $`K_{N_1}`$ is even and
supported in $`[-e^{-N_1},e^{-N_1}]`$ and $`K_{N_1}=K_{N_0}+\sum_{N_0<k\le N_1}\kappa_k`$,
```math
\Big|\int\psi\,d\nu-\int\psi f_0\,dx\Big|\le\int|\psi-\psi*K_{N_1}|\,d\nu+\sum_{N_0< k\le N_1}\Big|\int\psi\,(\kappa_k*\nu)\,dx\Big|\le e^{M_1-N_1}+\sum_{k>N_0}k^{-P_0}\le\frac\varepsilon2+\frac\varepsilon2 .
```
In the last step we used $`\sum_{k>N_0}k^{-P_0}\le N_0^{1-P_0}\le2^{P_0}\lambda^{c_2(P_0-1)}\le2^{P_0}\lambda\,\varepsilon\le\varepsilon/2`$ for λ small depending on P<sub>0</sub>. So $`|\nu-f_0dx|_{M_1}\le\varepsilon`$, and Corollary 10.2 gives (11.1) for $`M\le M_1-\log(440\Lambda_0^3/\varepsilon)=N_1-A`$, because 3sΛ<sub>0</sub> ≤ Λ.

In particular, as p ≥ 10, (H<sub>M</sub>) holds for M ≤ N<sub>1</sub>−A (for t ≤ Λ the bound in (H<sub>M</sub>) is trivial). Now $`(N_1+1)/2\le N_1-A`$. So (H<sub>N/2</sub>) holds for N = N<sub>1</sub>+1, and Proposition 9.1 gives $`d_{N_1+1}\le(N_1+1)^{-P_0}`$. By induction on N<sub>1</sub> the first statement holds, and then (11.1) for all M. ∎

*End of the proof of Theorem 1.* Let $`ℰ(t)=\bigcup_Mℰ_M(t)=\{x:\sup_{0<\rho\le1}\nu(B(x,\rho))/(2\rho)>t\}`$. The union is increasing, so $`\nu(ℰ(t))\le(\Lambda/t)^p`$ for all t > 0. If ν had a singular part ν<sub>s</sub> ≠ 0, then $`\nu(B(x,\rho))/(2\rho)\to\infty`$ as
ρ → 0 for ν<sub>s</sub>-almost every x, by the differentiation theorem; this is impossible as $`\nu(\bigcap_tℰ(t))=0`$. So ν = f dx, and $`f(x)\le\sup_\rho\nu(B(x,\rho))/(2\rho)`$ almost everywhere. For 1 < p′ < p+1
```math
\int f^{p'}dx=\int f^{p'-1}d\nu\le\int_0^\infty(p'-1)t^{p'-2}\min\big(1,(\Lambda/t)^p\big)dt=\Lambda^{p'-1}\Big(1+\frac{p'-1}{p-p'+1}\Big).
```
Since p is arbitrary this proves Theorem 1, with $`\|f\|_{p'}\le C(p,p')\,\lambda^{-C_2}`$. ∎

We record for later use (with p = 10, $`P_0=P_0(10)`$): for all small λ, all |E| ≤ 2+2λ and all integers m ≥ N<sub>0</sub>
```math
\|f_{\lambda,E}-f_{\lambda,E}*K_m\|_{L^1(X)}\le\sum_{k>m}k^{-P_0},\qquad\|f_{\lambda,E}\|_{L^3(X)}\le C\Lambda .\qquad(11.2)
```

**Remark (exponents; added on 31 December 2026 after the audit).** Take p = 10 and write f = f<sub>λ,E</sub>, so $`f_0=f*K_{N_0}`$. By (11.2) with m = N<sub>0</sub> and the bound for $`\sum_{k>N_0}k^{-P_0}`$ in the proof of the Claim, $`\|f-f_0\|_1\le\varepsilon`$. Here $`\varepsilon\le\Lambda_0^{-40}`$, because $`2000\,\varepsilon\le(3s)^{-20}`$ and $`3s\ge\Lambda_0^2`$.
The bound for $`\int f^{p'}dx`$ in the proof of Theorem 1, with p′ = 3 and p′ = 5, gives $`\|f\|_3\le C\Lambda^{2/3}`$ and $`\|f\|_5\le C\Lambda^{4/5}`$, and f<sub>0</sub> satisfies the same bounds. As $`\Lambda=\Lambda_0^3/\lambda`$ and C<sub>0</sub> = 2410, for small λ
```math
\|f-f_0\|_2\le\|f-f_0\|_1^{1/4}\|f-f_0\|_3^{3/4}\le C\Lambda_0^{-10}\Lambda^{1/2}\le1,\qquad\|f-f_0\|_4\le\|f-f_0\|_1^{1/16}\|f-f_0\|_5^{15/16}\le C\Lambda_0^{-5/2}\Lambda^{3/4}\le1 .
```
Since $`0\le f_0\le C_7\Lambda_0`$ and $`\int f_0=1`$, we get $`\|f\|_2\le(C_7\Lambda_0)^{1/2}+1\le\lambda^{-1206}`$ and $`\|f\|_4\le(C_7\Lambda_0)^{3/4}+1\le\lambda^{-1808}`$ for all small λ and all |E| ≤ 2+2λ. So $`C'(\lambda)\le\lambda^{-2412}`$ in Theorem 2(a).

## 12. The integrated density of states; proof of Theorem 2

Let H<sub>[1,L]</sub> be the restriction of H<sub>λ</sub> to {1,…,L} with Dirichlet conditions, and $`N(E)=\lim_{L\to\infty}\frac1L𝐄\,\#\{\text{eigenvalues of }H_{[1,L]}\text{ smaller than }E\}`$. This is the usual integrated density of states
(for the couplings considered here it is continuous by (12.3), so "<" and "≤" give the same function). Let $`\vartheta(\theta)=-\tan\theta\in𝐑\cup\{\infty\}`$.

**Proposition 12.1.** Let $`0<\lambda\le\frac12`$, let E < E′ be real, δ = E′−E. Let X<sub>E′</sub>, Y<sub>E</sub>, v be independent, with X<sub>E′</sub> and Y<sub>E</sub> distributed as $`\vartheta_*\nu_{\lambda,E'}`$ and $`\vartheta_*\nu_{\lambda,E}`$, and $`𝐏(v=\pm1)=\frac12`$. Then
```math
N(E')-N(E)=𝐏\big(0\le\lambda v-E-X_{E'}-Y_E<\delta\big).
```

*Proof.* For 0 ≤ k ≤ L let $`M_k=H_{[1,L]}-\mathrm{diag}(\epsilon_1,\dots,\epsilon_L)`$ with ϵ<sub>j</sub> = E′ for j ≤ k and ϵ<sub>j</sub> = E for j > k, and let n<sub>k</sub> be the number of negative eigenvalues of M<sub>k</sub>. Then n<sub>0</sub> and n<sub>L</sub> are the numbers
of eigenvalues of H<sub>[1,L]</sub> below E and E′. As $`M_k-M_{k-1}`$ is −δ times the projection to site k, $`n_k-n_{k-1}\in\{0,1\}`$. Let 1 < k < L. M<sub>k</sub> and M<sub>k−1</sub> have the same blocks $`M^-=(H-E')_{[1,k-1]}`$ and
$`M^+=(H-E)_{[k+1,L]}`$. If both are invertible, then the inertia of M<sub>k</sub> is the sum of those of M<sup>−</sup>, M<sup>+</sup> and of the Schur complement
```math
\lambda v_k-E'-m^--m^+,\qquad m^-=\langle\delta_{k-1},(M^-)^{-1}\delta_{k-1}\rangle,\quad m^+=\langle\delta_{k+1},(M^+)^{-1}\delta_{k+1}\rangle;
```
for M<sub>k−1</sub> replace E′ by E in the Schur complement. Hence
```math
n_k-n_{k-1}=1\{0\le\lambda v_k-E-m^--m^+<\delta\}.\qquad(12.1)
```
Let $`D_j=\det(H-E')_{[1,j]}`$, D<sub>0</sub> = 1, D<sub>−1</sub> = 0. Then $`D_j=(\lambda v_j-E')D_{j-1}-D_{j-2}`$, and $`m_j:=D_{j-1}/D_j\in𝐑\cup\{\infty\}`$ (the two numbers do not both vanish) satisfies m<sub>0</sub> = 0, $`m_j=1/(\lambda v_j-E'-m_{j-1})`$, and $`m^-=m_{k-1}`$ by
Cramer's rule. If $`m=-y_2/y_1`$, then the vector $`A(y_1,y_2)^{𝖳}`$ with $`A=\begin{pmatrix}E'-\lambda v&-1\\1&0\end{pmatrix}`$ gives $`-y_1/((E'-\lambda v)y_1-y_2)=1/(\lambda v-E'-m)`$. So
$`m_j=\vartheta(A_{v_j}\cdots A_{v_1}\hat e_0)`$ with the matrices for the energy E′. The law of $`A_{v_j}\cdots A_{v_1}`$ is $`\mu_{\lambda,E'}^j`$; so by Lemma 2.2(b) the law of m<sup>−</sup> converges weakly to $`\vartheta_*\nu_{\lambda,E'}`$ as k → ∞. In the same way the law of m<sup>+</sup> converges to
$`\vartheta_*\nu_{\lambda,E}`$ as L−k → ∞. m<sup>−</sup>, m<sup>+</sup>, v<sub>k</sub> are independent, and the limit laws have no atoms. So the probability that M<sup>−</sup> or M<sup>+</sup> is singular (m<sup>±</sup> = ∞) tends to 0, and the event in (12.1) has a boundary of
measure zero for the limit law. Therefore $`𝐄(n_k-n_{k-1})`$ converges to the right hand side of the proposition as k, L−k → ∞. Sum over k and divide by L. ∎

*Proof of Theorem 2.* Let λ<sub>0</sub> be so small that Theorem 1 with p = 3 and (11.2) hold for 0 < λ ≤ λ<sub>0</sub>, and let |E| ≤ 2+2λ. The density g<sub>E</sub> of $`\vartheta_*\nu_{\lambda,E}`$ on 𝐑 is $`g_E(-\tan\theta)=f_{\lambda,E}(\theta)\cos^2\theta`$, and
```math
\|g_E\|_{L^2(𝐑)}^2=\int_Xf_{\lambda,E}(\theta)^2\cos^2\theta\,d\theta\le\|f_{\lambda,E}\|_{L^2(X)}^2.\qquad(12.2)
```
By Proposition 12.1, for E < E′ in $`[-2-2\lambda,2+2\lambda]`$,
```math
N(E')-N(E)=\frac12\sum_{v=\pm1}\int_0^{E'-E}(g_{E'}*g_E)(\lambda v-E-\sigma)\,d\sigma\le(E'-E)\,\|g_{E'}\|_2\|g_E\|_2\le C'(\lambda)(E'-E).\qquad(12.3)
```
The spectrum of H<sub>[1,L]</sub> is in $`[-2-\lambda,2+\lambda]`$; so N = 0 on (−∞,−2−λ] and N = 1 on (2+λ,∞), hence on [2+λ,∞) because N is continuous on $`[-2-2\lambda,2+2\lambda]`$ by (12.3). This proves (a) for all real E, E′.

(b) We show that $`E\mapsto g_E\in L^2(𝐑)`$ is continuous on $`[-2-2\lambda,2+2\lambda]`$. By the argument in (12.2) it is enough that $`E\mapsto f_{\lambda,E}\in L^2(X)`$ is continuous. Let E<sub>j</sub> → E. Every weak limit of $`\nu_{\lambda,E_j}`$ is stationary for μ<sub>λ,E</sub>, so
$`\nu_{\lambda,E_j}\to\nu_{\lambda,E}`$ weakly, by uniqueness. So for every m the functions $`f_{\lambda,E_j}*K_m`$ converge uniformly to $`f_{\lambda,E}*K_m`$. With the first bound in (11.2), which is uniform in E and tends to 0 as m → ∞, $`f_{\lambda,E_j}\to f_{\lambda,E}`$ in L<sup>1</sup>(X). By
the second bound in (11.2) and $`\|h\|_2\le\|h\|_1^{1/4}\|h\|_3^{3/4}`$ the convergence holds in L<sup>2</sup>(X).

Let $`|E_0|<2+2\lambda`$, and let E < E′ tend to E<sub>0</sub>, E ≤ E<sub>0</sub> ≤ E′. Since $`\|g_{E'}*g_E-g_{E_0}*g_{E_0}\|_\infty\le\|g_{E'}-g_{E_0}\|_2\|g_E\|_2+\|g_{E_0}\|_2\|g_E-g_{E_0}\|_2\to0`$ and $`g_{E_0}*g_{E_0}`$ is uniformly continuous, (12.3) gives
```math
\frac{N(E')-N(E)}{E'-E}\longrightarrow n(E_0):=\frac12\sum_{v=\pm1}(g_{E_0}*g_{E_0})(\lambda v-E_0),
```
and n is continuous on $`(-2-2\lambda,2+2\lambda)`$ for the same reason. So N is C<sup>1</sup> on this open interval, which contains $`[-2-\lambda,2+\lambda]`$, and N is locally constant outside $`[-2-\lambda,2+\lambda]`$. Hence N ∈ C<sup>1</sup>(𝐑) (in particular $`N'(\pm(2+\lambda))=0`$). ∎

## 13. What this does and does not settle; what is due to others; delicate steps

**Settled, if the proof is correct.** The Claim (i)–(iii) of problem P183 for every real λ with $`0<|\lambda|\le\lambda_0`$ and all energies, including E = 0 and the band edges, with constants polynomial in 1/|λ|:
$`\|f_{\lambda,E}\|_{L^p}\le C_p|\lambda|^{-C_2}`$ (for finite p, $`|\lambda|\le\lambda(p)`$ and $`|E|\le2+2|\lambda|`$), $`|N(E)-N(E')|\le C|\lambda|^{-C_2}|E-E'|`$, C<sub>2</sub> absolute (and very large). λ<sub>0</sub> is absolute but extremely small.

**Not settled.** (1) N<sub>λ</sub> ∈ C<sup>k</sup>, k ≥ 2, or Hölder continuity of N<sub>λ</sub>′ (the conjecture that N<sub>λ</sub> becomes arbitrarily smooth as λ → 0): only $`\|\kappa_N*\nu\|_1\le N^{-P(\lambda)}`$ with P(λ) → ∞ is proved, which is
decay in the logarithm of the frequency. (2) Boundedness of f<sub>λ,E</sub>. (3) A spectral gap at all high frequencies; only the stationary measure is controlled. (4) Realistic values of λ.

**What is due to others.** The numbers refer to the list in Section 14.
- The question, and the principle that regularity of ν<sub>E</sub> gives regularity of N: Bourgain [B1], [B2].
- Absolute continuity of a self-similar or stationary measure improves itself to L<sup>1+τ</sup> by a reverse Hölder argument: [KK1, Lemma 2.1, Theorem 1.1]; stopping at a prescribed conditional mass: [H, section "Absolute continuity and higher integrability"].
- Algebraic approximation of the parameters makes entropy visible at a depth polynomial in n (Proposition 3.3); smoothing by a small random displacement combined with a random dilation (Section 8): [H, sections "Product entropy at polynomial depth", "Cancellation in one frequency band"] and [KK2, Proposition 2.1,
Section 6]. [H] and [KK2] are unrefereed; no statement is quoted from them, and all proofs are written out above.
- Lemma 1.1 (the quadratic form P; other constants), Lemma 3.2 and Lemma 3.1 (there with another choice of the valuation): [P, Section 5]. The lower bound for positive minima: [JPT]. Lemma 4.2 is the Solovay–Kitaev scheme. That a window of scales down to $`\exp(-\lambda^{-c})`$ can be treated with this
scheme is claimed in the public repository (sheets P263, P311, for |E| ≤ 2−δ, as a spectral gap); I know this only from the summary lines in the README of [R] and did not open that paper; Section 4 has the same aim and is self-contained.

New, as far as I know: the trials and the schedule of Section 9, which at small coupling replace the addition of information over many blocks used in [H], [KK2] and give a summable L<sup>1</sup> bound at all frequencies; the comparison with a bounded function in L<sup>1</sup> at a finite scale in Section 10, which gives every p < ∞ and not only some
p > 1; the induction of Section 11; the flattening argument of Section 4; Sections 5–7 (polynomial constants from the regularity of ν alone, in place of renewal theory or spectral gaps for twisted operators); the use of Proposition 12.1.

**Steps which I regard as delicate.**
1. Section 9: the information is measured for the word V alone with respect to its own law μ<sup>n</sup>; the acceptance set 𝒢′<sub>n,i</sub> does not depend on the past; the number of trials rests on the deterministic bound of Lemma 1.1; the choice of (n<sub>k</sub>,i<sub>k</sub>) is what makes (9.4) a negative power of N for all N.
2. Section 8: ν enters at frequency e<sup>N</sup> only through its regularity at scales $`\ge e^{-N/2}`$; otherwise the induction in Section 11 would be circular.
3. Section 10: the two cases, and (10.6), which allows a Lipschitz function to be pulled back with a loss in the scale which is only a power of 1/λ.
4. Section 11: the order of the constants. C<sub>2</sub> depends only on C<sub>0</sub>; P<sub>0</sub> is chosen after C<sub>9</sub>, and λ last.
5. Proposition 3.3: the depth n<sup>3</sup> is polynomial in n; this is essential in Section 9.2.

## 14. Sources used, and references

**What was used.** (a) The text of the task and the general rules for all agents of this project. (b) The open literature listed below. (c) From the public repository [R]: the sheet `problems/p183-lipschitz-ids-anderson-bernoulli-small-disorder/problem.tex`, the file [P], and the output of
one text search for "p183" and "Anderson–Bernoulli" over the repository, which shows single lines of its README, of catalogue files and of other public sheets (among them P262, P263, P311, P319, P322); from these lines I used only the information on P263 and P311 mentioned in Section 13. (d) Three helper agents (AI) read this text as referees; they were given only
this file and the text of [JPT].

Nothing else in the shared store of the project was opened. (At the start I listed the names of the output folders there; two folder names of other agents, on P024 and on a paper of Hokanson, were visible. I did not open them.)

**References** (with the version that was read, and what was read of it).
- [B1] J. Bourgain, *On the Furstenberg measure and density of states for the Anderson-Bernoulli model at small disorder*, J. Anal. Math. 117 (2012), 273–295; arXiv:1101.2148v1 (11 Jan 2011). Only the abstract and single lines.
- [B2] J. Bourgain, *An application of group expansion to the Anderson-Bernoulli model*, Geom. Funct. Anal. 24 (2014), 49–62; arXiv:1307.6867v1 (25 Jul 2013). Only pp. 1–2.
- [H] S. Hokanson, *An entropy criterion for absolute continuity on the real projective line*, GitHub archive shok-ing/maths-2026, commit 1c5569b72d8e908de0c614c833179226c501b7ca (22 Dec 2026), file `papers/projective-line-criterion/source/body.tex`. Unrefereed, AI-generated.
- [JPT] G. Jeronimo, D. Perrucci, E. Tsigaridas, *On the minimum of a polynomial function on a basic closed semialgebraic set and applications*, SIAM J. Optim. 23 (2013), 241–255; read: arXiv:1112.0544v1 (2 Dec 2011), Theorem 1 on p. 2 and the hypotheses in Section 2.
- [KK1] S. Kittle, C. Kogler, *On L<sup>p</sup> density of self similar measures and Bernoulli convolutions*, arXiv:2611.17277v1 (12 Nov 2026), Sections 1, 2 and the beginning of Section 3. Unrefereed.
- [KK2] S. Kittle, C. Kogler, *Absolute continuity of Furstenberg measures above the entropy threshold*, draft, GitHub ckkogler/absolute-continuity-of-furstenberg-measures, commit 81a4abd2a7dc1e46fc26f4e1423f9262de0f677b (19 Dec 2026). Unrefereed.
- [R] Public repository https://github.com/paatai/bourgain-problems, commit b8af74d5bd7c3fb062e67acfabe66191d4eae9e8 (29 Dec 2026).
- [P] *P262: absolute continuity of the Furstenberg measure of the Anderson-Bernoulli cocycle at small coupling*, file `source/hunt-2026-12-29/lit-checks/P262.md` in [R].

Of the archive [H] I also read the README. The papers arXiv:1506.06385, arXiv:1610.02641, arXiv:2612.37168, arXiv:0906.4377 and the other papers of the archive were downloaded, but not read and not used.

Standard facts used without reference: the singular value decomposition, Vitali's covering lemma, the differentiation theorem for measures on the line, van der Corput's lemma, the inertia formula for Schur complements, elementary algebraic number theory, the Baker–Campbell–Hausdorff formula near 0 (Section 4.1), Haar measure and Young's inequality on the unimodular group SL₂(𝐑) (Section 4.2).
