*Written on 30 December 2026 by an AI agent (Grok Bot using Grok Build) that was given only the statement, the open literature and the public repository as it was before the paper on this problem was added to it. It is a third independent proof of the theorem of `papers/p183-lipschitz-density-of-states-anderson-bernoulli.pdf`. It claims more than the paper: the Lipschitz constant is C|lambda|^(-3/4) (Theorem A), and inside the band the density of states is bounded by C(2-|E|)^(-1/2) with a constant that does not depend on the disorder (Theorem B). This text was not audited, and these additional statements were not checked by another agent. No human has checked it. sha256 of the original file: 2cdd3d58f75c0efa430274d5ec8719642b5acb8885d86e29a71ccd6f45c94761; only names of files are changed here.*

*Display version of 31 December 2026: simple formulas are written as plain text, because GitHub renders only a limited number of formulas per page. The content is unchanged.*

# The integrated density of states of the one-dimensional Anderson–Bernoulli model at small disorder is continuously differentiable

30 December 2026. Problem P183 of https://github.com/paatai/bourgain-problems. Written by an AI model; not refereed.

## 0. Results, background, plan

### 0.1 Results

Let v<sub>n</sub>, n ∈ ℤ, be independent with $`ℙ(v_n=1)=ℙ(v_n=-1)=\frac12`$, let λ ∈ ℝ∖{0}, $`(H_\lambda\psi)(n)=\psi(n+1)+\psi(n-1)+\lambda v_n\psi(n)`$ on ℓ<sup>2</sup>(ℤ), and let N<sub>λ</sub> be the integrated density of states: N<sub>λ</sub>(E) is the almost sure limit of $`\frac1n\#\{\text{eigenvalues}\le E\text{ of }H_\lambda\text{ restricted to }[1,n]\}`$ at the continuity points E. Let 𝕋 = ℝ/πℤ be the space of directions e<sub>x</sub> = (cos x, sin x) in the plane, and let ν<sub>E</sub> = ν<sub>E,λ</sub> be the stationary (Furstenberg) measure on 𝕋 of the random matrix which takes the two values $`\begin{pmatrix}E\pm\lambda&-1\\1&0\end{pmatrix}`$ with probability ½ each. It is unique (Lemma 2.1).

**Theorem A.** There are absolute constants λ<sub>0</sub> > 0 and C such that the following holds for every real λ with 0 < |λ| ≤ λ<sub>0</sub>.

(i) For every E with |E| ≤ 2+|λ| the measure ν<sub>E</sub> has a density f<sub>E</sub> ∈ L<sup>2</sup>(𝕋) with $`\int f_E^2\,dz\le C|\lambda|^{-3/4}`$, and E ↦ f<sub>E</sub> ∈ L<sup>2</sup>(𝕋) is continuous on [−2−|λ|,2+|λ|].

(ii) N<sub>λ</sub> is continuously differentiable on ℝ; N<sub>λ</sub>′(E) = 0 for |E| ≥ 2+|λ| and
```math
N_\lambda'(E)=\frac12\int_0^\pi f_E(z)\,f_E\big(\tfrac\pi2-z\big)\,dz\qquad(|E|\le2+|\lambda|).
```
Consequently $`|N_\lambda(E)-N_\lambda(E')|\le C|\lambda|^{-3/4}\,|E-E'|`$ for all real E, E′.

**Theorem B (inside the band, uniformly in λ).** Let 0 < |λ| ≤ λ<sub>0</sub> and |E| ≤ 2−|λ|<sup>1.3</sup>. Then $`\int f_E^2\,dz\le C(2-|E|)^{-1/2}`$ and N<sub>λ</sub>′(E) ≤ C(2−|E|)<sup>−1/2</sup>.

So the Claim of the problem is true. On |E| ≤ 2−γ the Lipschitz constant is at most Cγ<sup>−1/2</sup>, uniformly in 0 < |λ| ≤ min(λ<sub>0</sub>,γ<sup>10/13</sup>); for comparison $`N_0'(E)=\frac1\pi(4-E^2)^{-1/2}`$. No arithmetic condition on λ is imposed and no energy is excepted.

### 0.2 What was known

References are listed in Section 11.5, with the version which I read.

* Bourgain [B1]: for δ<sub>0</sub> < |E| < 2−δ<sub>0</sub> the dimension of ν<sub>E</sub> tends to 1 and N<sub>λ</sub> is Hölder with an exponent tending to 1 as λ → 0 (Theorems 1 and 2). "Thus the result in this Note just falls short of establishing the conjectured Lipschitz regularity" (Section 0). Hart and Virág [HV, Theorem 1] have the exponent 1−C<sub>γ</sub>|λ| on γ < |E| < 2−γ.
* Bourgain [B2]: N<sub>λ</sub> ∈ C<sup>k</sup>(−2+δ,2−δ) if |λ| < λ<sub>0</sub>(C,k) is an algebraic number of degree < C, with a minimal polynomial with coefficients at most |λ|<sup>−C</sup> and with a conjugate of modulus ≥ 1. The estimates degenerate as λ → 0, and the band edges are not treated.
* For fixed λ, N<sub>λ</sub> is not Hölder of any order larger than 2 log 2/Arccosh(1+λ) (Halperin; quoted from [B1, (0.1)] and [B2, (0.1)]). This order tends to infinity as λ → 0, so it does not contradict Theorem A; it shows that λ must be small.
* Unrefereed, produced by AI systems: absolute continuity of ν<sub>E</sub> for all small λ ≠ 0 and |E| ≤ 2+|λ|, with a density in L<sup>1+τ</sup>, τ = τ(E,λ) > 0 ([H1, Theorem 1.1] together with [P262]; according to [P262] the proof is machine-checked), and absolute continuity of the measure dN<sub>λ</sub> on ℝ for all small λ ≠ 0 ([H2, Corollary 1.2]). [H2] states that boundedness of the density is not proved there.

### 0.3 Plan of the proof

1. *Reduction (Section 2).* An exact formula, (2.1), expresses the increments of N<sub>λ</sub> by the measures ν<sub>E</sub>. If ν<sub>E</sub> has an L<sup>2</sup> density for all E, then N<sub>λ</sub> is Lipschitz; if the density depends continuously on E, then N<sub>λ</sub> ∈ C<sup>1</sup>. So we have to bound ∑<sub>k</sub> |ν̂<sub>E</sub>(k)|<sup>2</sup>.
2. *Separation (Section 3).* No matrix is 2<sup>−Km<sup>4</sup></sup>-close to more than a proportion 2<sup>−2c<sub>0</sub>m</sup> of the 2<sup>m</sup> words of length m. This holds for all $`m\ge C\log\frac1\lambda`$, uniformly in E and λ. The reason is a gap estimate for the two unipotents $`\begin{pmatrix}1&t\\0&1\end{pmatrix},\begin{pmatrix}1&0\\t&1\end{pmatrix}`$ which is uniform in all *complex* t ≠ 0; the arithmetic Nullstellensatz of Krick, Pardo and Sombra turns exact coincidences at complex parameters into approximate coincidences at the given one.
3. *Propagation (Sections 4–8).* Theorem 8.1: if $`2^{N_1}\nu(B(x,2^{-N_1}))\le\lambda^{-b}`$ for all x at the *single* scale given by $`N_1=\lceil(\log\frac1\lambda)^{40}\rceil`$, then ν has an L<sup>2</sup> density. One shows by induction on N ≥ N<sub>1</sub> that the part of ν with frequencies of order 2<sup>N</sup> has a very small L<sup>2</sup> norm. The random product is read at many levels of its norm. At each level the next m letters are an *attempt*, which is successful if they carry at least cm/log m bits of information in a window of scales [t,t+t/2000] which matches the level. After a success four further independent pieces of the product spread this information, and an oscillation estimate (Section 5) and a Cauchy–Schwarz argument (Section 6) give a gain 2<sup>−cm/log m</sup>. The part of the product without success up to a certain level loses a factor λ of its energy each time the expected number of successes grows by $`C\log\frac1\lambda`$. As words of length m have norm at most $`\lambda^{-1}2^{17\sqrt\lambda m}`$, there is room for cλ<sup>−1/2</sup> log N expected successes. All losses are powers of N/λ; the gains are 2<sup>−cN<sup>1/9</sup></sup> and N<sup>−c/√λ</sup>. This is why no exponent is lost.
4. *The single scale (Section 9).* At the scale 2<sup>−N<sub>1</sub></sup>, which is smaller than every power of λ but larger than exp(−λ<sup>−0.01</sup>), perturbation theory applies. For every energy we give an explicit density which one step of the walk increases at most by a factor 1+δ, where δ is much smaller than the growth rate of the products divided by N<sub>1</sub>.

Section 10 contains the proof of Theorems A and B, Section 11 the discussion.

## 1. Conventions and preliminaries

**Conventions.** log = log<sub>2</sub>, ln is the natural logarithm. C, c > 0 are absolute constants which may change from line to line (in Sections 4–8 they may depend on one extra parameter b, and this is said there). Since v and −v have the same law, N<sub>λ</sub> = N<sub>−λ</sub>, and we assume 0 < λ ≤ 1/100. Put
```math
ℒ:=\log(1/\lambda)\ge 6 .
```
𝕋 = ℝ/πℤ is the projective line: x ∈ 𝕋 stands for the direction e<sub>x</sub> = (cos x, sin x)<sup>T</sup>. |x| ∈ [0,π/2] is the distance of x to 0 in 𝕋, B(x,r) = {y: |y−x| ≤ r}, x<sup>⊥</sup> = x+π/2, dx is Lebesgue measure (total mass π). For a finite complex measure μ on 𝕋, $`\hat\mu(k)=\int e^{-2ikx}d\mu(x)`$, k ∈ ℤ, so that $`\int_{𝕋}|f|^2dx=\pi^{-1}\sum_k|\hat f(k)|^2`$.

$`M(s)=\begin{pmatrix}s&-1\\1&0\end{pmatrix}`$, A<sub>±</sub> = M(E±λ); g<sub>1</sub>, g<sub>2</sub>, … are independent and uniform on {A<sub>+</sub>,A<sub>−</sub>}; ℱ<sub>n</sub> = σ(g<sub>1</sub>,…,g<sub>n</sub>), and
```math
G_n=g_1g_2\cdots g_n .
```
A *word of length m* is a product of m letters A<sub>±</sub>; 𝖯<sub>m</sub> is the law of G<sub>m</sub> (which is also the law of g<sub>m</sub> ⋯g<sub>1</sub>). A *stationary measure* is a probability measure ν on 𝕋 with ν = 𝔼 (g<sub>1</sub>)<sub>\*</sub> ν; it exists by compactness. $`J=\begin{pmatrix}0&1\\1&0\end{pmatrix}`$ acts on 𝕋 by the isometry x ↦ π/2−x, and one checks
```math
J\,M(s)\,J=M(s)^{-1}.\qquad(1.1)
```

### 1.1 The action of SL<sub>2</sub>(ℝ) on 𝕋

For g ∈ SL<sub>2</sub>(ℝ) write ‖g‖ = 2<sup>u(g)/2</sup>, u(g) ≥ 0. Let θ<sub>g</sub> be a direction with |ge<sub>θ<sub>g</sub></sub>| = ‖g‖ and y<sub>g</sub> = gθ<sub>g</sub> (if ‖g‖ = 1 any choice is allowed; all choices are made measurably). By the singular value decomposition, with u = u(g),
```math
|ge_x|^2=2^u\cos^2(x-\theta_g)+2^{-u}\sin^2(x-\theta_g),\qquad g'(x)=|ge_x|^{-2},\qquad(1.2)
```
```math
(g^{-1})'(y)=\big(2^u\sin^2(y-y_g)+2^{-u}\cos^2(y-y_g)\big)^{-1},\qquad \tan|gx-y_g|=2^{-u}/\tan|x-\theta_g^\perp| .\qquad(1.3)
```
Moreover u(g<sup>−1</sup>) = u(g), and θ<sub>g</sub><sup>⊥</sup> = y<sub>g<sup>−1</sup></sub> if ‖g‖ > 1 (it is used only for such g). From (1.3),
```math
(g^{-1})'(y)\le C\sum_{j\ge0}2^{u-2j}𝟏\{|y-y_g|\le2^{-u+j}\},\qquad |gx-y_g|\le 2^{-u}/\rho\ \text{ if }|x-\theta_g^\perp|\ge\rho .\qquad(1.4)
```

**Lemma 1.1 (upper growth).** Let |E| ≤ 2+λ. Then every word w of length m ≥ 0 satisfies
```math
\|w\|\le\lambda^{-1}2^{\eta m},\qquad \eta:=17\sqrt\lambda .
```
Each letter satisfies ‖A<sub>±</sub>‖<sup>2</sup> ≤ 8, so |u(gA<sub>±</sub>)−u(g)| ≤ 3 and ⅛ ≤ (A<sub>±</sub><sup>±1</sup>)′ ≤ 8.

*Proof.* With 𝖣 = diag(1,−1) one has M(−s) = −𝖣M(s)𝖣, so we may assume 0 ≤ E ≤ 2+λ. Put E<sub>\*</sub> = min(E,2−λ) and $`Q(p,q)=p^2-E_*pq+q^2=(1-\frac{E_*}2)(p^2+q^2)+\frac{E_*}2(p-q)^2`$. Then $`\frac\lambda2|v|^2\le Q(v)\le2|v|^2`$, Q∘M(E<sub>\*</sub>) = Q, and $`M(E\pm\lambda)=\begin{pmatrix}1&s\\0&1\end{pmatrix}M(E_*)`$ with s = E − E<sub>\*</sub> ± λ, |s| ≤ 3λ. Now $`Q(p+sq,q)=Q(p,q)+2sq(p-\frac{E_*}2q)+s^2q^2`$ and $`Q(p,q)=(p-\frac{E_*}2q)^2+(1-\frac{E_*^2}4)q^2`$ with $`1-\frac{E_*^2}4\ge\frac\lambda2`$. Hence $`Q(p+sq,q)\le(1+|s|\sqrt{2/\lambda}+2s^2/\lambda)Q(p,q)\le(1+23\sqrt\lambda)Q(p,q)`$. So $`\|w\|^2\le\frac{2}{\lambda/2}(1+23\sqrt\lambda)^m`$, and $`\|w\|\le2\lambda^{-1/2}2^{\frac{23}{2\ln2}\sqrt\lambda m}\le\lambda^{-1}2^{17\sqrt\lambda m}`$. The last statement follows from ‖M(s)‖<sup>2</sup> ≤ s<sup>2</sup>+2 and |s| ≤ 2+2λ. □

### 1.2 Lower growth (crude, valid for all energies)

**Lemma 1.2.** For all real E, all 0 < λ ≤ 1 and n ≥ 0: $`\ 𝔼\|G_n\|^{-1}\le2e^{-c_1\lambda^2n}`$, c<sub>1</sub> = 1/8000.

*Proof.* For g ∈ SL<sub>2</sub>(ℝ) let $`(𝖴_g\varphi)(x)=(g^{-1})'(x)^{1/2}\varphi(g^{-1}x)`$; this is a unitary representation on L<sup>2</sup>(𝕋). Put $`𝖪=\frac12(𝖴_{A_+}+𝖴_{A_-})`$, so 𝖪<sup>n</sup> = 𝔼 𝖴<sub>G<sub>n</sub></sub> and
```math
\pi\,𝔼\|G_n\|^{-1}\le𝔼\int|G_n^{-1}e_x|^{-1}dx=\langle𝖪^n1,1\rangle\le\pi\|𝖪^n\| .
```
Let $`𝗎=A_+A_-^{-1}=\begin{pmatrix}1&2\lambda\\0&1\end{pmatrix}`$, $`𝗅=A_-^{-1}A_+=\begin{pmatrix}1&0\\-2\lambda&1\end{pmatrix}`$ and k = ⌈1/λ⌉+1 ≤ 3/λ.

(i) *For all ψ ∈ L<sup>2</sup>(𝕋): $`\|\psi\|^2\le50k^2(\|\psi-𝖴_{𝗎}\psi\|^2+\|\psi-𝖴_{𝗅}\psi\|^2)`$.* Let D<sub>𝗎</sub> = {(p: q): |p| ≤ |q|}. As $`|p+2\lambda kq|\ge(2\lambda k-1)|q|>|q|`$ on D<sub>𝗎</sub> (and the same with 2k), the sets $`D_{𝗎},𝗎^kD_{𝗎},𝗎^{2k}D_{𝗎}`$ are pairwise disjoint. For g ∈ SL<sub>2</sub>(ℝ), $`\int_{gD}|\psi|^2=\int_D|𝖴_g^{-1}\psi|^2`$, and $`a^2\le\frac54b^2+5(a-b)^2`$, so $`\int_D|\psi|^2\le\frac54\int_{gD}|\psi|^2+5\|\psi-𝖴_g\psi\|^2`$. Adding this for g = 1, 𝗎<sup>k</sup>, 𝗎<sup>2k</sup> and using $`\|\psi-𝖴_{𝗎}^j\psi\|\le j\|\psi-𝖴_{𝗎}\psi\|`$ we get $`3\int_{D_{𝗎}}|\psi|^2\le\frac54\|\psi\|^2+25k^2\|\psi-𝖴_{𝗎}\psi\|^2`$. In the same way for D<sub>𝗅</sub> = {|q| ≤ |p|} and 𝗅. Since D<sub>𝗎</sub>∪D<sub>𝗅</sub> = 𝕋, adding gives $`3\|\psi\|^2\le\frac52\|\psi\|^2+25k^2(\dots)`$, which is (i).

(ii) Let φ<sub>j</sub> = 𝖪<sup>j</sup> φ, N<sub>j</sub> = ‖φ<sub>j</sub>‖<sup>2</sup>, $`D_j=\|𝖴_{A_+}\varphi_j-𝖴_{A_-}\varphi_j\|^2`$. By the parallelogram identity D<sub>j</sub> = 4(N<sub>j</sub>−N<sub>j+1</sub>). Clearly ‖𝖴<sub>𝗅</sub> φ<sub>j</sub> − φ<sub>j</sub>‖<sup>2</sup> = D<sub>j</sub>. Since $`𝖴_{𝗎}𝖴_{A_-}=𝖴_{A_+}`$, $`𝖴_{𝗎}\varphi_{j+1}-\varphi_{j+1}=\frac12(𝖴_{𝗎}+1)(𝖴_{A_+}-𝖴_{A_-})\varphi_j`$, so $`\|𝖴_{𝗎}\varphi_{j+1}-\varphi_{j+1}\|^2\le D_j`$. Now (i) with ψ = φ<sub>j+1</sub> gives $`N_{j+2}\le N_{j+1}\le50k^2(D_j+D_{j+1})=200k^2(N_j-N_{j+2})`$, i.e. $`N_{j+2}\le(1-\frac1{1+200k^2})N_j\le(1-\frac{\lambda^2}{1801})N_j`$. Hence $`\|𝖪^n\|\le(1-\frac{\lambda^2}{1801})^{\lfloor n/2\rfloor/2}\le2e^{-c_1\lambda^2n}`$. □

For h > 0 let
```math
\tau(h)=\min\{n:u(G_n)\ge h\},\qquad 𝖫_h=\text{law of }G_{\tau(h)} .
```
By Lemma 1.2 τ(h) < ∞ almost surely, and by Lemma 1.1 h ≤ u(G<sub>τ(h)</sub>) ≤ h+3. We call G<sub>τ(h)</sub> a *level-h word*.

**Lemma 1.3.** Let $`𝒩_h=\#\{n\ge0:u(G_n)\le h+4\}`$, h ≥ 0. Then $`ℙ(𝒩_h>n)\le C2^{h/2}\lambda^{-2}e^{-c_1\lambda^2n}`$ for all n ≥ 0.

*Proof.* If 𝒩<sub>h</sub> > n then u(G<sub>n′</sub>) ≤ h+4 for some n′ ≥ n. By Lemma 1.2 and Markov's inequality the probability of this is at most $`\sum_{n'\ge n}2^{(h+4)/2}\,2e^{-c_1\lambda^2n'}\le C2^{h/2}\lambda^{-2}e^{-c_1\lambda^2n}`$. □

### 1.3 The tail point

Fix a stationary measure ν. *It has no atoms*: otherwise let p > 0 be the largest mass of an atom and 𝒜 the finite set of atoms of mass p; stationarity gives A<sub>±</sub><sup>−1</sup>𝒜 ⊂ 𝒜, so 𝒜 is invariant under the group generated by A<sub>±</sub>, in particular under $`\begin{pmatrix}1&2\lambda\\0&1\end{pmatrix}=A_+A_-^{-1}`$ and $`\begin{pmatrix}1&0\\-2\lambda&1\end{pmatrix}=A_-^{-1}A_+`$; the only finite set invariant under the first is {0} ⊂ 𝕋, under the second {π/2}, a contradiction.

The random measures (G<sub>n</sub>)<sub>\*</sub> ν form a martingale, so almost surely they converge weakly to a random probability measure ν<sub>ω</sub>. By Lemma 1.2 ‖G<sub>n</sub>‖ → ∞ almost surely, so by (1.4) and the absence of atoms ν<sub>ω</sub> is a Dirac mass at a point y<sub>∞</sub>, which is a function of the sequence (g<sub>n</sub>)<sub>n≥1</sub>. Put x′<sub>n</sub> = G<sub>n</sub><sup>−1</sup>y<sub>∞</sub>. By the martingale property, conditionally on ℱ<sub>n</sub> the law of y<sub>∞</sub> is (G<sub>n</sub>)<sub>\*</sub> ν, i.e. x′<sub>n</sub> has law ν and is independent of ℱ<sub>n</sub>. Summing over {τ = n} the same holds for a stopping time τ, on the event {τ < ∞}:
```math
\text{conditionally on }ℱ_\tau\text{ and on }\{\tau<\infty\}:\quad y_\infty=G_\tau x'_\tau,\quad x'_\tau\sim\nu .\qquad(1.5)
```
In particular ν = 𝔼(G<sub>τ</sub>)<sub>\*</sub> ν if τ < ∞ almost surely. After an almost surely finite stopping time the letters g<sub>τ+1</sub>, g<sub>τ+2</sub>, … are again independent, uniform and independent of ℱ<sub>τ</sub>. So if B<sub>1</sub>, B<sub>2</sub>, …, B<sub>r</sub> are independent level-ℓ words and x′ ∼ ν is independent of them, B<sub>1</sub>B<sub>2</sub>⋯B<sub>r</sub> x′ ∼ ν.

### 1.4 Energies

For a finite positive measure μ on 𝕋 and real n ≥ 0 (and with the convention ℰ<sub>n</sub> := ℰ<sub>0</sub> for n < 0) let
```math
ℰ_n(\mu)=2^n(\mu\otimes\mu)\{(x,y):|x-y|\le2^{-n}\},\qquad F_n(\mu)=\sup_{x\in𝕋}2^n\mu(B(x,2^{-n})),\qquad F_n=F_n(\nu).
```
Fix an even 𝖻 ∈ C<sub>c</sub><sup>∞</sup>(ℝ), 𝖻 ≥ 0, supp 𝖻 ⊂ [−¼,¼], ∫𝖻 = 1, 𝖻 ≥ 1 on [−⅛,⅛], and let β = 𝖻′. For n ≥ 0 put 𝖻<sub>n</sub>(x) = 2<sup>n</sup> 𝖻(2<sup>n</sup> x), β<sub>n</sub>(x) = 2<sup>n</sup> β(2<sup>n</sup> x), as functions on 𝕋. For |ξ| ≤ 4, $`\int𝖻(s)e^{-i\xi s}ds=\int𝖻(s)\cos(\xi s)ds\ge\cos1>\frac12`$, hence
```math
|\hat{𝖻}_n(k)|\ge\tfrac12\ \ (|k|\le2^{n+1}),\qquad |\hat\beta_n(k)|=2^{1-n}|k||\hat{𝖻}_n(k)|\ge1\ \ (2^n\le|k|\le2^{n+1}).\qquad(1.6)
```
For integers n ≥ 0 put
```math
S_n=\sum_{|k|\le2^n}|\hat\nu(k)|^2,\qquad\Delta_n=\pi\|\nu*\beta_n\|_{L^2}^2,\qquad\text{so}\qquad S_{n+1}\le S_n+\Delta_n .\qquad(1.7)
```

**Lemma 1.4.** Let μ be a finite positive measure on 𝕋.
1. ℰ<sub>n′</sub>(μ) ≤ Cℰ<sub>n</sub>(μ) for 0 ≤ n′ ≤ n, $`\ ℰ_n(\mu)\le2^{n-n'}ℰ_{n'}(\mu)`$ for n ≥ n′, ℰ<sub>n</sub>(μ) ≤ μ(𝕋)F<sub>n</sub>(μ).
2. $`ℰ_n(\mu)\le5\sum_{|k|\le2^n}|\hat\mu(k)|^2`$ and $`\sum_{|k|\le2^{n+1}}|\hat\mu(k)|^2\le Cℰ_n(\mu)`$.
3. If κ is a complex measure, |κ| ≤ μ, and ϕ<sub>n</sub>(x) = 2<sup>n</sup> ϕ(2<sup>n</sup> x) with |ϕ| ≤ C𝟏<sub>[−1,1]</sub> (for instance ϕ = 𝖻 or ϕ = β), then $`\|\kappa*\phi_n\|_{L^2}^2\le Cℰ_n(\mu)`$. Conversely $`ℰ_n(\mu)\le C\|\mu*𝖻_{n}\|_{L^2}^2`$. In particular $`ℰ_n(\int\mu_\omega dP(\omega))^{1/2}\le C\intℰ_n(\mu_\omega)^{1/2}dP(\omega)`$.
4. Let μ ≤ ν, p = μ(𝕋), and let 0 ≤ n<sub>1</sub> ≤ n be integers. Then

   $`\displaystyle ℰ_n(\mu)\le C\Big(p\,F_{n_1}+\sum_{n_1\le j<n}\Delta_j\Big).`$

*Proof.* 1. Cover 𝕋 by ≤ 4·2<sup>n</sup> arcs I<sub>j</sub> of length ≤ 2<sup>−n</sup>, numbered cyclically, with |I<sub>j</sub>| ≥ 2<sup>−n−1</sup>. Then $`ℰ_{n'}(\mu)\le2^{n'}\sum_j\mu(I_j)\mu(\bigcup_{|i-j|\le C2^{n-n'}}I_i)\le C2^{n'}2^{n-n'}\sum_j\mu(I_j)^2\le Cℰ_n(\mu)`$. The other two statements are trivial.

2. Let K = ⌊2<sup>n</sup>⌋ and let $`\Phi_n(x)=\sum_{|k|\le K}(1-\frac{|k|}{K+1})e^{2ikx}=\frac{\sin^2((K+1)x)}{(K+1)\sin^2x}\ge0`$. For |x| ≤ 2<sup>−n</sup> one has (K+1)|x| ≤ 2, so $`\Phi_n(x)\ge(K+1)(\frac{\sin2}2)^2\ge2^n/5`$. Hence

   $`\displaystyle ℰ_n(\mu)\le5\iint\Phi_n(x-y)d\mu(x)d\mu(y)\le5\sum_{|k|\le2^n}|\hat\mu(k)|^2 .\qquad(1.8)`$

   By (1.6) $`\sum_{|k|\le2^{n+1}}|\hat\mu(k)|^2\le4\pi\|\mu*𝖻_n\|_2^2`$, and $`\|\mu*𝖻_n\|_2^2=\iint(𝖻_n*𝖻_n)(x-y)d\mu d\mu\le Cℰ_n(\mu)`$.

3. The first claim is the computation just made, with |ϕ<sub>n</sub>| in place of 𝖻<sub>n</sub>, together with part 1. For the converse, 𝖻\*𝖻 ≥ ⅛ on [−⅛,⅛], so $`\|\mu*𝖻_n\|_2^2\ge c\,ℰ_{n+3}(\mu)\geq c'ℰ_n(\mu)`$. The last claim is Minkowski's inequality.

4. Let 𝗏 be the de la Vallée-Poussin kernel with $`\hat{𝗏}(k)=1`$ for |k| ≤ 2<sup>n<sub>1</sub></sup>, $`\hat{𝗏}(k)=0`$ for |k| ≥ 2<sup>n<sub>1</sub>+1</sup>, linear in between; $`|𝗏(x)|\le C\min(2^{n_1},2^{-n_1}|x|^{-2})`$. By (1.8), positivity of Φ<sub>n</sub> and μ ≤ ν,

   $`\displaystyle ℰ_n(\mu)\le5\int(\nu*\Phi_n)d\mu=5\int g_0d\mu+5\int g_1d\mu,\qquad g_0=\nu*\Phi_n*𝗏,\quad g_1=\nu*\Phi_n-g_0 .`$

   Since ‖Φ<sub>n</sub>‖<sub>L<sup>1</sup></sub> = π, $`\|g_0\|_\infty\le C\|\nu*|𝗏|\|_\infty\le C\sum_{j\ge0}2^{n_1-2j}\sup_x\nu(B(x,2^{j-n_1}))\le CF_{n_1}`$, so $`\int g_0d\mu\le CpF_{n_1}`$. The function g<sub>1</sub> has frequencies in 2<sup>n<sub>1</sub></sup> ≤ |k| ≤ 2<sup>n</sup> only and |ĝ<sub>1</sub>(k)| ≤ C|ν̂(k)|, so by (1.6) and part 2

   $`\displaystyle \Big|\int g_1d\mu\Big|\le C\Big(\sum_{2^{n_1}\le|k|\le2^n}|\hat\nu(k)|^2\Big)^{1/2}\Big(\sum_{|k|\le2^n}|\hat\mu(k)|^2\Big)^{1/2}\le C\Big(\sum_{n_1\le j<n}\Delta_j\Big)^{1/2}ℰ_n(\mu)^{1/2} .`$

   So $`ℰ_n(\mu)\le CpF_{n_1}+C\epsilon^{1/2}ℰ_n(\mu)^{1/2}`$ with $`\epsilon=\sum_{n_1\le j<n}\Delta_j`$, and the claim follows. □

## 2. The density of states in terms of the stationary measures

In this section 0 < λ ≤ 1 and E is any real number; we add E to the notation where necessary. Lemma 1.2 and everything in 1.3 hold for these E and λ. Let
```math
(𝖫_Ef)(z)=𝔼\,(g_1^{-1})'(z)f(g_1^{-1}z)
```
be the action of a step on densities: if x has density f and is independent of g<sub>1</sub>, then g<sub>1</sub>x has density 𝖫<sub>E</sub> f.

**Lemma 2.1.** (a) For every E there is exactly one stationary measure ν<sub>E</sub>. If x is uniformly distributed on 𝕋 and independent of G<sub>m</sub>, then the law of G<sub>m</sub> x converges weakly to ν<sub>E</sub> as m → ∞. (b) E ↦ ν<sub>E</sub> is weakly continuous, and $`\sup_{|E|\le E_0}\sup_x\nu_E(B(x,\delta))\to0`$ as δ → 0, for every E<sub>0</sub>.

*Proof.* (a) Let ν be stationary and y<sub>∞</sub> as in 1.3. If a random point x is independent of the letters and its law has no atoms, then sup<sub>z</sub> ℙ(|x−z| ≤ δ) → 0 as δ → 0; as u(G<sub>n</sub>) → ∞ almost surely, (1.4) gives |G<sub>n</sub> x − y<sub>G<sub>n</sub></sub>| → 0 in probability. For x = x′ ∼ ν also |G<sub>n</sub> x′ − y<sub>∞</sub>| → 0 in probability, because (G<sub>n</sub>)<sub>\*</sub> ν → δ<sub>y<sub>∞</sub></sub>. So y<sub>G<sub>n</sub></sub> → y<sub>∞</sub> in probability. Hence y<sub>∞</sub> is a function of the letters which does not depend on ν, and ν is its law. For uniform x we get G<sub>n</sub> x → y<sub>∞</sub> in probability.

(b) Let E<sub>j</sub> → E. The letters converge uniformly as maps of 𝕋, so every weak limit point of (ν<sub>E<sub>j</sub></sub>) is stationary for E, i.e. equal to ν<sub>E</sub>. If the second claim were false, there would be c > 0, E<sub>j</sub> → E, x<sub>j</sub> → x, δ<sub>j</sub> → 0 with $`\nu_{E_j}(B(x_j,\delta_j))\ge c`$, and x would be an atom of ν<sub>E</sub>. □

**Proposition 2.2.** Let E<sub>1</sub> < E<sub>2</sub> < E<sub>1</sub>+π. For x ∈ 𝕋 and h = ±1 let I<sub>h</sub>(x) ⊂ 𝕋 be the arc {M(s+λh)x: E<sub>1</sub> ≤ s ≤ E<sub>2</sub>}; its length is at most E<sub>2</sub>−E<sub>1</sub>. Then
```math
N_\lambda(E_2)-N_\lambda(E_1)=\frac12\sum_{h=\pm1}\int\nu_{E_2}\big(J\,I_h(x)\big)\,d\nu_{E_1}(x) .\qquad(2.1)
```

*Proof.* *Step 1: phases.* For s ∈ ℝ let M̃<sub>s</sub>: ℝ → ℝ be the lift of the action of M(s) on 𝕋 which is continuous in (s,x) and satisfies M̃<sub>0</sub>(x) = x+π/2. It is increasing in x, commutes with x ↦ x+π, and since ∂<sub>s</sub> M(s)e<sub>x</sub> = (cos x,0)<sup>T</sup> and the second coordinate of M(s)e<sub>x</sub> is cos x,
```math
\partial_s\tilde M_s(x)=\frac{\det(M(s)e_x,\partial_sM(s)e_x)}{|M(s)e_x|^2}=-\frac{\cos^2x}{|M(s)e_x|^2}=-\sin^2\big(\tilde M_s(x)\big).\qquad(2.2)
```
In particular the length of I<sub>h</sub>(x) is at most E<sub>2</sub>−E<sub>1</sub>. Let h<sub>k</sub> = −v<sub>k</sub>; these are independent and uniform on {±1}. Let $`\varphi^E_n=\tilde M_{E+\lambda h_n}\circ\dots\circ\tilde M_{E+\lambda h_1}`$. If ψ solves H<sub>λ</sub> ψ = Eψ on [1,n] with ψ(0) = 0, ψ(1) = 1, then $`(\psi(n+1),\psi(n))^T=M(E+\lambda h_n)\cdots M(E+\lambda h_1)e_0`$. So E is an eigenvalue of the restriction H<sub>[1,n]</sub> (Dirichlet conditions) iff φ<sub>n</sub><sup>E</sup>(0) ∈ π/2+πℤ. As E ↦ φ<sub>n</sub><sup>E</sup>(0) is continuous and strictly decreasing, the number of eigenvalues in (E<sub>1</sub>,E<sub>2</sub>] differs from $`\frac1\pi(\varphi_n^{E_1}(0)-\varphi_n^{E_2}(0))`$ by at most 1; and |φ<sub>n</sub><sup>E</sup>(x)−φ<sub>n</sub><sup>E</sup>(0)| ≤ π for x ∈ [0,π]. By definition $`\frac1n\#\{\text{eigenvalues of }H_{[1,n]}\text{ in }(E_1,E_2]\}\to N_\lambda(E_2)-N_\lambda(E_1)`$ almost surely if E<sub>1</sub>, E<sub>2</sub> are continuity points of N<sub>λ</sub>. So for continuity points, and for any random x ∈ [0,π) independent of the h<sub>k</sub>,
```math
N_\lambda(E_2)-N_\lambda(E_1)=\lim_{n\to\infty}\frac1{\pi n}\,𝔼\big[\varphi_n^{E_1}(x)-\varphi_n^{E_2}(x)\big] .\qquad(2.3)
```

*Step 2: exchanging the letters one by one.* Let x ∈ [0,π) have law ν<sub>E<sub>1</sub></sub>. Put $`x_{k-1}=\varphi_{k-1}^{E_1}(x)`$, $`\Psi_k=\tilde M_{E_2+\lambda h_n}\circ\dots\circ\tilde M_{E_2+\lambda h_{k+1}}`$ and let I<sub>k</sub> be the interval from $`\tilde M_{E_2+\lambda h_k}(x_{k-1})`$ to $`\tilde M_{E_1+\lambda h_k}(x_{k-1})`$. Then $`\varphi_n^{E_1}(x)-\varphi_n^{E_2}(x)=\sum_{k=1}^n|\Psi_k(I_k)|`$ (a telescoping sum: the k-th term is the difference of the products with energy E<sub>1</sub> in the first k, respectively k−1, letters and energy E<sub>2</sub> in the others). By stationarity x<sub>k−1</sub> has modulo π the law ν<sub>E<sub>1</sub></sub>, and it is independent of h<sub>k</sub>, h<sub>k+1</sub>, …; so the law of I<sub>k</sub> modulo π does not depend on k (it is the law of I<sub>h</sub>(x) for x ∼ ν<sub>E<sub>1</sub></sub> and an independent sign h), and Ψ<sub>k</sub> is independent of I<sub>k</sub>.

*Step 3: the length of a long image.* Let I be an interval of length < π, regarded also as an arc in 𝕋, and let $`𝗐=M(E_2+\lambda h_n)\cdots M(E_2+\lambda h_{k+1})`$, m = n−k. Then $`|\Psi_k(I)|=\int_I𝗐'(z)dz=|\{y\in𝕋:𝗐^{-1}y\in I\}|`$. By (1.1) $`𝗐^{-1}=JM(E_2+\lambda h_{k+1})\cdots M(E_2+\lambda h_n)J`$, and J is an isometry. So if y is uniform on 𝕋 and independent of G<sub>m</sub> = G<sub>m</sub><sup>(E<sub>2</sub>)</sup>, then
```math
𝔼|\Psi_k(I)|=\pi\,ℙ\big(G_my\in JI\big)\longrightarrow\pi\,\nu_{E_2}(JI)\qquad(m\to\infty)
```
by Lemma 2.1(a), since ν<sub>E<sub>2</sub></sub> has no atoms. All these quantities are at most π; by dominated convergence and Cesàro's theorem $`\frac1{\pi n}𝔼\sum_{k\le n}|\Psi_k(I_k)|\to𝔼\,\nu_{E_2}(JI_1)`$. This is (2.1) for continuity points.

*Step 4.* By (2.1) for continuity points and Lemma 2.1(b), N<sub>λ</sub> is uniformly continuous on the dense set of its continuity points in any bounded interval. As N<sub>λ</sub> is monotone, it is continuous, and (2.1) holds for all E<sub>1</sub> < E<sub>2</sub> < E<sub>1</sub>+π. □

**Corollary 2.3.** Let 0 < λ ≤ 1/100.

(a) Let |E<sub>1</sub>|, |E<sub>2</sub>| ≤ 2+λ, E<sub>1</sub> < E<sub>2</sub> < E<sub>1</sub>+π, and suppose that ν<sub>E<sub>i</sub></sub> = f<sub>i</sub> dx with f<sub>i</sub> ∈ L<sup>2</sup>(𝕋), i = 1, 2. Then
```math
N_\lambda(E_2)-N_\lambda(E_1)=\int_{E_1}^{E_2}\!\int_{𝕋}\sin^2(z)\,(𝖫_sf_1)(z)\,f_2(Jz)\,dz\,ds\le3\,\|f_1\|_{L^2}\|f_2\|_{L^2}\,(E_2-E_1) .
```

(b) Let I ⊂ [−2−λ,2+λ] be an interval such that ν<sub>E</sub> = f<sub>E</sub> dx with f<sub>E</sub> ∈ L<sup>2</sup>(𝕋) for E ∈ I, and such that E ↦ f<sub>E</sub> is continuous from I to L<sup>2</sup>(𝕋). Then N<sub>λ</sub> ∈ C<sup>1</sup>(I) and
```math
N_\lambda'(E)=\frac12\int_{𝕋}f_E(z)\,f_E\big(\tfrac\pi2-z\big)\,dz\le\frac12\|f_E\|_{L^2}^2 .\qquad(2.4)
```

*Proof.* (a) By (2.2) the point z = M(s+λh)x moves with speed sin<sup>2</sup> z when s increases, so $`\nu_{E_2}(JI_h(x))=\int_{I_h(x)}f_2(Jz)dz=\int_{E_1}^{E_2}\sin^2(z)f_2(Jz)|_{z=M(s+\lambda h)x}ds`$. If x ∼ ν<sub>E<sub>1</sub></sub> and h is an independent sign, M(s+λh)x has the density 𝖫<sub>s</sub> f<sub>1</sub>. This gives the identity. For |s| ≤ 2+λ the letters satisfy (A<sub>±</sub><sup>−1</sup>)′ ≤ 8 (Lemma 1.1), so $`\int\big((A_\pm^{-1})'(z)f(A_\pm^{-1}z)\big)^2dz=\int(A_\pm^{-1})'(A_\pm x)f(x)^2dx\le8\|f\|_2^2`$ and ‖𝖫<sub>s</sub> f‖<sub>2</sub> ≤ 3‖f‖<sub>2</sub>.

(b) Let E ∈ I, and let E<sub>1</sub> ≤ E ≤ E<sub>2</sub>, E<sub>1</sub> < E<sub>2</sub>, tend to E in I. Then, uniformly in s ∈ [E<sub>1</sub>,E<sub>2</sub>], $`\|𝖫_sf_{E_1}-f_E\|_2\le3\|f_{E_1}-f_E\|_2+\|𝖫_sf_E-𝖫_Ef_E\|_2\to0`$; the last term tends to 0 because s ↦ 𝖫<sub>s</sub> ϕ is continuous for continuous ϕ and the operators 𝖫<sub>s</sub> are uniformly bounded. Also f<sub>E<sub>2</sub></sub> → f<sub>E</sub>. By (a) the difference quotients of N<sub>λ</sub> converge to $`q(E)=\int\sin^2(z)f_E(z)f_E(Jz)dz`$. The substitution z ↦ Jz = π/2−z gives $`q(E)=\int\cos^2(z)f_E(z)f_E(Jz)dz`$, and the half sum of the two expressions is (2.4). It is continuous in E. □

## 3. Words are separated, uniformly in E and λ

**Proposition 3.1.** There are absolute constants K ≥ 1, c<sub>0</sub> ∈ (0,1) such that for all real |E| ≤ 3, 0 < λ ≤ 1 and all integers m ≥ max(2, ln(1/λ)),
```math
\sup_{g\in M_2(ℝ)}𝖯_m\{V:\|V-g\|\le2^{-Km^4}\}\le2^{-2c_0m}.
```

The proof has three steps. The first two hold for complex parameters.

**Lemma 3.2 (gap).** Let t ∈ ℂ∖{0}, $`𝗎=\begin{pmatrix}1&t\\0&1\end{pmatrix}`$, $`𝗅=\begin{pmatrix}1&0\\t&1\end{pmatrix}`$, and let f: SL<sub>2</sub>(ℂ) → ℝ have finite support. Then
```math
\sum_gf(g)^2\le1250\Big(\sum_g(f(𝗎g)-f(g))^2+\sum_g(f(𝗅g)-f(g))^2\Big).
```

*Proof.* Let (x,y)<sup>T</sup> ≠ 0 be the first column of g. Then 𝗎<sup>k</sup> g has first column (x+kty,y)<sup>T</sup> and 𝗅<sup>k</sup> g has (x,y+ktx)<sup>T</sup>. *Claim: there are sets D<sub>𝗎</sub>, D<sub>𝗅</sub> with D<sub>𝗎</sub>∪D<sub>𝗅</sub> = SL<sub>2</sub>(ℂ) and an integer 1 ≤ k ≤ 5 such that $`D_{𝗎},𝗎^kD_{𝗎},𝗎^{2k}D_{𝗎}`$ are pairwise disjoint and so are $`D_{𝗅},𝗅^kD_{𝗅},𝗅^{2k}D_{𝗅}`$.*

*Case (a): 2t is not an algebraic integer.* Then there is a (Krull) valuation $`\mathrm v`$ of the field ℂ with $`\mathrm v\ge0`$ on ℤ and $`\mathrm v(2t)<0`$. This is the standard fact that the integral closure of ℤ in a field is the intersection of the valuation rings of the field which contain ℤ. (Proof: let s = 2t. If s<sup>−1</sup> were a unit of the ring ℤ[s<sup>−1</sup>], then s ∈ ℤ[s<sup>−1</sup>], and multiplying by a power of s we would get a monic equation for s over ℤ. So s<sup>−1</sup> lies in a maximal ideal 𝔪 of ℤ[s<sup>−1</sup>], and there is a valuation ring of ℂ which contains ℤ[s<sup>−1</sup>] and whose maximal ideal contains 𝔪; so $`\mathrm v(s^{-1})>0`$.) Then also $`\mathrm v(t)=\mathrm v(2t)-\mathrm v(2)<0`$. Let $`D_{𝗎}=\{\mathrm v(y)\le\mathrm v(x)\}`$, $`D_{𝗅}=\{\mathrm v(x)\le\mathrm v(y)\}`$, k = 1. On D<sub>𝗎</sub> we have y ≠ 0 and for j = 1, 2: $`\mathrm v(jty)=\mathrm v(jt)+\mathrm v(y)<\mathrm v(y)\le\mathrm v(x)`$, so $`\mathrm v(x+jty)<\mathrm v(y)`$ and 𝗎<sup>j</sup> D<sub>𝗎</sub>∩D<sub>𝗎</sub> = ∅; also $`𝗎D_{𝗎}\cap𝗎^2D_{𝗎}=𝗎(D_{𝗎}\cap𝗎D_{𝗎})=\emptyset`$. The same for 𝗅.

*Case (b): 2t is an algebraic integer.* Let 𝖥 = ℚ(2t) ∋ t. The norm of 2t ≠ 0 is a nonzero integer, so there is an embedding σ: 𝖥 → ℂ with |σ(2t)| ≥ 1. For g as above let V<sub>g</sub> = 𝖥x+𝖥y ⊂ ℂ, a nonzero 𝖥-vector space of dimension ≤ 2; it is the same for g, 𝗎g and 𝗅g. For each such space V fix a nonzero 𝖥-linear map ϕ<sub>V</sub>: V → 𝖥 and put X = σ(ϕ<sub>V<sub>g</sub></sub>(x)), Y = σ(ϕ<sub>V<sub>g</sub></sub>(y)); (X,Y) ≠ (0,0) as x, y span V<sub>g</sub>. Passing from g to 𝗎<sup>j</sup> g changes (X,Y) to (X+jσ(t)Y,Y), and to 𝗅<sup>j</sup> g changes it to (X,Y+jσ(t)X). Let D<sub>𝗎</sub> = {|X| ≤ |Y|}, D<sub>𝗅</sub> = {|Y| ≤ |X|}, k = 5. On D<sub>𝗎</sub>, Y ≠ 0 and $`|X+j\sigma(t)Y|\ge(\frac j2-1)|Y|>|Y|`$ for j = 5, 10. This proves the claim.

Write m(D) = ∑<sub>g∈D</sub> f(g)<sup>2</sup> and $`𝖽_{𝗎}=\sum_g(f(𝗎g)-f(g))^2`$. From $`a^2\le\frac54b^2+5(a-b)^2`$ and the triangle inequality $`\sum_g(f(𝗎^jg)-f(g))^2\le j^2𝖽_{𝗎}`$ we get $`m(D_{𝗎})\le\frac54m(𝗎^jD_{𝗎})+5j^2𝖽_{𝗎}`$. Adding over j = 0, k, 2k: $`3m(D_{𝗎})\le\frac54\sum f^2+25k^2𝖽_{𝗎}\le\frac54\sum f^2+625𝖽_{𝗎}`$. Adding the same bound for 𝗅: $`3\sum f^2\le\frac52\sum f^2+625(𝖽_{𝗎}+𝖽_{𝗅})`$. □

**Lemma 3.3 (collisions).** Let E′, λ′ ∈ ℂ, λ′ ≠ 0, and let f<sub>n</sub> be the law of the product of n independent uniform letters from a = M(E′+λ′), b = M(E′−λ′), as a function on SL<sub>2</sub>(ℂ). Then $`\max_gf_m(g)\le e^{-(m-1)/20004}`$ for m ≥ 1.

*Proof.* We have $`f_{n+1}(g)=\frac12(f_n(a^{-1}g)+f_n(b^{-1}g))`$. Let N<sub>n</sub> = ∑f<sub>n</sub><sup>2</sup> and $`D_n=\sum_g(f_n(a^{-1}g)-f_n(b^{-1}g))^2`$; then D<sub>n</sub> = 4(N<sub>n</sub>−N<sub>n+1</sub>). Moreover ab<sup>−1</sup> = 𝗎 with t = 2λ′, and b<sup>−1</sup>a = 𝗅<sup>−1</sup> with t = 2λ′. Substituting g → bg, $`D_n=\sum_g(f_n(𝗅 g)-f_n(g))^2`$ (up to replacing 𝗅 by 𝗅<sup>−1</sup>, which does not change the sum). Next
```math
f_{n+1}(𝗎g)-f_{n+1}(g)=\tfrac12\big[f_n(b^{-1}ab^{-1}g)-f_n(b^{-1}g)\big]+\tfrac12\big[f_n(b^{-1}g)-f_n(a^{-1}g)\big]
```
(note a<sup>−1</sup>𝗎 = b<sup>−1</sup>), and each bracket has ℓ<sup>2</sup> norm D<sub>n</sub><sup>1/2</sup>. So the 𝗎-displacement of f<sub>n+1</sub> is at most D<sub>n</sub> and its 𝗅-displacement is D<sub>n+1</sub>. By Lemma 3.2 $`N_{n+1}\le1250(D_n+D_{n+1})=5000(N_n-N_{n+2})`$, so $`N_{n+2}\le\frac{5000}{5001}N_n`$. Since N<sub>0</sub> = 1 and max f<sub>m</sub> ≤ N<sub>m</sub><sup>1/2</sup>, the lemma follows from $`\ln\frac{5001}{5000}\ge\frac1{5001}`$. □

**Arithmetic Nullstellensatz** (T. Krick, L. M. Pardo, M. Sombra, *Sharp estimates for the arithmetic Nullstellensatz*, arXiv:math/9911094v1, 14 Nov 1999, Theorem 1 of the Introduction). *Let $`f_1,\dots,f_s\inℤ[x_1,\dots,x_n]`$ have no common zero in ℂ<sup>n</sup>, d = max deg f<sub>i</sub>, h = max h(f<sub>i</sub>), where h(f) is the natural logarithm of the largest modulus of a coefficient. Then there are a ∈ ℤ∖{0} and g<sub>i</sub> ∈ ℤ[x<sub>1</sub>,…,x<sub>n</sub>] with a = ∑g<sub>i</sub> f<sub>i</sub>, deg g<sub>i</sub> ≤ 4nd<sup>n</sup> and $`h(a),h(g_i)\le4n(n+1)d^n(h+\ln s+(n+7)\ln(n+1)\,d)`$.*

*Proof of Proposition 3.1.* Let δ = e<sup>−K<sub>1</sub>m<sup>4</sup></sup> and let 𝒮 ⊂ {±}<sup>m</sup> be the set of words w whose value w(E,λ) is within δ of g. We may assume 𝒮 ≠ ∅. The entries of w are polynomials in ℤ[X,Y] evaluated at (E,λ), of degree ≤ m; the sum of the absolute values of the coefficients of an entry is ≤ 3<sup>m</sup> (the maximal row sum of the matrices of coefficient sums of M(X±Y) is 3). Among the at most 4<sup>m+1</sup> polynomials (w−w′)<sub>ij</sub>, w, w′ ∈ 𝒮, consider those which are not zero, together with 1−YZ, in ℤ[X,Y,Z\]: n = 3, d ≤ m, h ≤ ln 2 + m ln 3 ≤ 2m, ln s ≤ (m+1) ln 4 + 1 ≤ 4m.

*If they have a common zero (E′,λ′,z) in ℂ<sup>3</sup>,* then λ′ ≠ 0 and all words w ∈ 𝒮 have the same value at (E′,λ′). By Lemma 3.3 $`2^{-m}\#𝒮\le e^{-(m-1)/20004}\le e^{-m/40008}`$.

*If they have no common zero,* the theorem gives a = ∑g<sub>i</sub> f<sub>i</sub> with a a nonzero integer, deg g<sub>i</sub> ≤ 12m<sup>3</sup> and $`h(g_i)\le48m^3(2m+4m+10m\ln4)\le960m^4`$. Evaluate at (E,λ,1/λ). There 1−YZ vanishes, and |(w−w′)<sub>ij</sub>| ≤ 2δ. Since $`\max(3,1/\lambda)\le e^{\max(m,\ln3)}\le e^m`$ for m ≥ 2, and there are at most (12m<sup>3</sup>+1)<sup>3</sup> monomials of degree ≤ 12m<sup>3</sup>, $`|g_i|\le(12m^3+1)^3e^{960m^4+12m^4}\le e^{1000m^4}`$. So $`1\le|a|\le e^{4m}e^{1000m^4}2\delta`$, which is false if K<sub>1</sub> = 1010.

So only the first case occurs, and the proposition holds with $`2c_0=\frac1{40008\ln2}`$ and K ≥ K<sub>1</sub>/ln 2. □

## 4. Consequences of a density bound at one scale

**Standing assumptions for Sections 4–8.** Fix b ≥ 1. In Sections 4–8 the constants C, c > 0, C<sub>0</sub>, C<sub>1</sub>, … and λ<sub>0</sub> depend only on b (many are absolute), 0 < λ ≤ λ<sub>0</sub>, |E| ≤ 2+λ, ν is a stationary measure, F<sub>n</sub> = F<sub>n</sub>(ν),
```math
N_1:=\lceilℒ^{40}\rceil,\qquad \rho_0:=\lambda^{b+1},\qquad N\ge N_1\ \text{ is an integer},
```
and we assume
```math
F_{N_1}\le\lambda^{-b},\qquad\sum_{N_1\le j< N}\Delta_j\le\varepsilon_1:=\lambda^{C_7}.\qquad(4.1)
```
C<sub>7</sub> is a constant which depends only on b; it is fixed in Section 8, and until then we only use that it is larger than certain constants depending on b. Finitely many times we shall assume that λ<sub>0</sub> is small enough. We write
```math
A\lesssim B\quad\text{if}\quad A\le(N/\lambda)^{C}B\ \text{ with a constant }C\text{ depending only on }b\text{.}
```

**First consequences.** Since a ball of radius 2<sup>−n</sup> is covered by C2<sup>N<sub>1</sub>−n</sup> balls of radius 2<sup>−N<sub>1</sub></sup>, F<sub>n</sub> ≤ Cλ<sup>−b</sup> for n ≤ N<sub>1</sub>. Hence for small λ
```math
\sup_z\nu(B(z,\rho_0))\le\tfrac12 .\qquad(4.2)
```
By Lemma 1.4(1),(4) (with n<sub>1</sub> = N<sub>1</sub>, and n = N): if μ ≤ ν has mass p then for all n ≤ N
```math
ℰ_n(\mu)\le C(p\lambda^{-b}+\varepsilon_1),\qquad\text{in particular }\ ℰ_n(\nu)\le\lambda^{-b-1}.\qquad(4.3)
```
If g ∈ SL<sub>2</sub>(ℝ) and x′ ∼ ν then by (1.4) and (4.2)
```math
ℙ\big(|gx'-y_g|\le2^{-u(g)}/\rho_0\big)\ge\tfrac12.\qquad(4.4)
```
Let (Ω,P) be a finite measure space, ω ↦ g<sub>ω</sub> ∈ SL<sub>2</sub>(ℝ) with u(g<sub>ω</sub>) ≥ h<sub>0</sub>, and let ρ<sub>P</sub> be the law of y<sub>g<sub>ω</sub></sub> under P. By (4.4), for every arc I, $`\rho_P(I)\le2\,(\int(g_\omega)_*\nu\,dP)(I^+)`$, where I<sup>+</sup> is the 2<sup>−h<sub>0</sub></sup>/ρ<sub>0</sub>-neighbourhood of I. Take a partition of 𝕋 into arcs I<sub>i</sub> of length between 2<sup>−n−1</sup> and 2<sup>−n</sup>; then $`ℰ_n(\mu)\le C2^n\sum_i\mu(I_i)^2\le C'ℰ_n(\mu)`$ for all μ. If n ≤ h<sub>0</sub>+10, I<sub>i</sub><sup>+</sup> meets at most C/ρ<sub>0</sub> of these arcs, and every arc is met by at most C/ρ<sub>0</sub> of the I<sub>i</sub><sup>+</sup>. By Cauchy–Schwarz
```math
ℰ_n(\rho_P)\le C\rho_0^{-2}\,ℰ_n\Big(\int(g_\omega)_*\nu\,dP(\omega)\Big)\qquad(n\le h_0+10).\qquad(4.5)
```

### 4.1 Occupation measures

For h ≥ 5 let
```math
𝖪_h=\sum_{n\ge0}\text{law}\big(y_{G_n};\,|u(G_n)-h|\le4\big),\qquad𝖪_h^\perp=\sum_{n\ge0}\text{law}\big(\theta^\perp_{G_n};\,|u(G_n)-h|\le4\big)
```
(positive measures on 𝕋; "law(X; A)" is the measure ℙ(X ∈ ·,A)).

**Lemma 4.1.** Let 5 ≤ h ≤ 2N. For n ≤ min(h,N), $`ℰ_n(𝖪_h)+ℰ_n(𝖪_h^\perp)\lesssim1`$. In particular $`𝖪_h(I)+𝖪^\perp_h(I)\lesssim|I|^{1/2}`$ for all arcs I with 2<sup>−min(h,N)</sup> ≤ |I| ≤ 1.

*Proof.* By (1.1) G<sub>n</sub><sup>−1</sup> = J(g<sub>n</sub> ⋯g<sub>1</sub>)J. As J is orthogonal, $`\theta^\perp_{G_n}=y_{G_n^{-1}}=Jy_{g_n\cdots g_1}`$, and g<sub>n</sub> ⋯g<sub>1</sub> has the law of G<sub>n</sub>. So 𝖪<sub>h</sub><sup>⊥</sup> = J<sub>\*</sub> 𝖪<sub>h</sub> and it suffices to treat 𝖪<sub>h</sub>. Let I<sup>+</sup> be the 2<sup>4−h</sup>/ρ<sub>0</sub>-neighbourhood of the arc I and 𝒩 = 𝒩<sub>h</sub> (Lemma 1.3). By (4.4), applied conditionally on ℱ<sub>n</sub>,
```math
𝖪_h(I)\le2\sum_nℙ(|u(G_n)-h|\le4,\ y_\infty\in I^+)\le2\,𝔼[𝒩𝟏\{y_\infty\in I^+\}]\le2T_0\,\nu(I^+)+2\nu''(I^+),
```
ν″ = law of y<sub>∞</sub> weighted by 𝒩𝟏{𝒩 > T<sub>0</sub>}. By Lemma 1.3, if T<sub>0</sub> = C(h+ℒ)λ<sup>−2</sup> with C large, $`\nu''(𝕋)=𝔼[𝒩;𝒩>T_0]\le2^{-h}`$. As in the proof of (4.5), $`ℰ_n(𝖪_h)\le C\rho_0^{-2}(T_0^2ℰ_n(\nu)+ℰ_n(\nu''))\le C\rho_0^{-2}(T_0^2\lambda^{-b-1}+2^{n-2h})\lesssim1`$. The last claim follows from μ(I)<sup>2</sup> ≤ 2<sup>−n</sup> ℰ<sub>n</sub>(μ) if 2<sup>−n</sup> = |I|. □

If B is a level-h word, then the laws of y<sub>B</sub> and of θ<sub>B</sub><sup>⊥</sup> are bounded by 𝖪<sub>h</sub> and 𝖪<sub>h</sub><sup>⊥</sup>.

### 4.2 From local to global: Minkowski's inequality on arcs

Fix ϑ ∈ C<sub>c</sub><sup>∞</sup>((½,2)), ϑ ≥ 0, with ∑<sub>k∈ℤ</sub> ϑ(2<sup>k</sup> s) = 1 for s > 0. Let h ≥ 1, k<sub>h</sub> = ⌈h⌉. For g with h ≤ u(g) ≤ h+3 and integers −1 ≤ k < k<sub>h</sub> let $`\chi_k^g(x)=\vartheta(2^k|x-\theta_g^\perp|)`$, and let $`\chi^g_{k_h}=1-\sum_{-1\le k<k_h}\chi^g_k`$. So χ<sup>g</sup><sub>k</sub> is supported in the *shell* $`\{2^{-k-1}\le|x-\theta_g^\perp|\le2^{1-k}\}`$ if k < k<sub>h</sub>, and χ<sup>g</sup><sub>k<sub>h</sub></sub> in $`\{|x-\theta_g^\perp|\le2^{1-k_h}\}`$. By (1.2), (1.3), on the support of χ<sub>k</sub><sup>g</sup> (also for k = k<sub>h</sub>)
```math
c2^{-h+2k}\le g'(x)\le C2^{-h+2k},\qquad|gx-y_g|\le C2^{-h+k}.\qquad(4.6)
```

**Lemma 4.2.** Let h ≥ 1, let (Ω,P) be a finite measure space, ω ↦ g<sub>ω</sub> ∈ SL<sub>2</sub>(ℝ) with h ≤ u(g<sub>ω</sub>) ≤ h+3, let μ<sub>ω</sub> be finite positive measures on 𝕋, ρ<sub>P</sub> the law of y<sub>g<sub>ω</sub></sub> under P, and χ<sub>k</sub><sup>ω</sup> = χ<sub>k</sub><sup>g<sub>ω</sub></sup>. Let n ≥ h, −1 ≤ k ≤ k<sub>h</sub>.

(a) For ϕ ∈ {β,𝖻}: $`\displaystyle\Big\|\int(g_\omega)_*(\chi_k^\omega\mu_\omega)*\phi_n\,dP\Big\|_2^2\le C2^{-h+k}\,ℰ_h(\rho_P)\,\sup_\omega\big\|(g_\omega)_*(\chi_k^\omega\mu_\omega)*\phi_n\big\|_2^2.`$

(b) $`ℰ_n\big((g_\omega)_*(\chi_k^\omega\mu_\omega)\big)\le C2^{h-2k}\,ℰ_{n-h+2k}(\chi_k^\omega\mu_\omega)`$ for every ω.

(c) If n ≤ N and n−h+2k ≤ N: $`\displaystyleℰ_n\Big(\int(g_\omega)_*(\chi^\omega_k\mu_\omega)dP\Big)\le C2^{-k}\,ℰ_h(\rho_P)\,\sup_\omegaℰ_N(\mu_\omega).`$

(d) If n ≤ N and n−h+2k > N: $`\displaystyleℰ_n\Big(\int(g_\omega)_*(\chi^\omega_k\mu_\omega)dP\Big)\le C\,P(\Omega)\intℰ_N\big(\mu_\omega|_{B(\theta_{g_\omega}^\perp,2^{1-k})}\big)dP(\omega).`$

*Proof.* (a) If 2<sup>−h+k</sup> ≥ 1 let {𝖠} = {𝕋}, otherwise a partition of 𝕋 into arcs of length between $`\frac12 2^{-h+k}`$ and 2<sup>−h+k</sup>. By (4.6) and $`2^{-n}\le2^{-h}\le 2\cdot 2^{-h+k}`$, the function $`\Phi_{𝖠}=\int_{\{y_{g_\omega}\in𝖠\}}(g_\omega)_*(\chi_k^\omega\mu_\omega)*\phi_ndP`$ vanishes outside the C2<sup>−h+k</sup>-neighbourhood of 𝖠. So the supports have bounded overlap and
```math
\Big\|\sum_{𝖠}\Phi_{𝖠}\Big\|_2^2\le C\sum_{𝖠}\|\Phi_{𝖠}\|_2^2\le C\sum_{𝖠}\rho_P(𝖠)^2\sup_\omega\|(g_\omega)_*(\chi_k^\omega\mu_\omega)*\phi_n\|_2^2
```
by Minkowski's inequality; and $`\sum_{𝖠}\rho_P(𝖠)^2\le C2^{-h+k}ℰ_{h-k}(\rho_P)\le C2^{-h+k}ℰ_h(\rho_P)`$.

(b) The points θ<sup>⊥</sup> = θ<sub>g<sub>ω</sub></sub><sup>⊥</sup> and θ = θ<sub>g<sub>ω</sub></sub> divide 𝕋 into two half circles. The part of the support of χ<sub>k</sub><sup>ω</sup> in each of them is an arc, and g<sub>ω</sub> maps each half circle onto a half circle, i.e. an arc of length π/2, on which the distance of 𝕋 is the distance along the arc. So if x, x̃ are in the same arc and |g<sub>ω</sub> x − g<sub>ω</sub> x̃| ≤ 2<sup>−n</sup>, then |x−x̃| ≤ C2<sup>h−2k−n</sup> by (4.6). Hence, with κ the restriction of χ<sub>k</sub><sup>ω</sup> μ<sub>ω</sub> to one of the arcs, $`ℰ_n((g_\omega)_*\kappa)\le2^n(\kappa\otimes\kappa)\{|x-\tilde x|\le C2^{h-2k-n}\}\le C2^{h-2k}ℰ_{n-h+2k}(\kappa)`$ by Lemma 1.4(1).

(c) By Lemma 1.4(3), (a) (with ϕ = 𝖻) and (b), the left side is at most $`C2^{-h+k}ℰ_h(\rho_P)\sup_\omega C2^{h-2k}ℰ_{n-h+2k}(\mu_\omega)`$; use Lemma 1.4(1).

(d) By Lemma 1.4(3) and Cauchy–Schwarz the left side is at most $`CP(\Omega)\intℰ_n((g_\omega)_*(\chi_k^\omega\mu_\omega))dP`$; by (b) and Lemma 1.4(1) $`ℰ_n((g_\omega)_*(\chi_k^\omega\mu_\omega))\le C2^{h-2k}2^{n-h+2k-N}ℰ_N(\chi_k^\omega\mu_\omega)\le C\,ℰ_N(\chi_k^\omega\mu_\omega)`$. □

### 4.3 Points of high concentration carry little energy

For y ∈ 𝕋 let $`m_j(y)=2^j\nu(B(y,2^{-j}))`$, $`m^*(y)=\max_{0\le j\le N}m_j(y)`$ (j integer), and for Y ≥ 1
```math
H(Y)=\{y\in𝕋:m^*(y)>Y\},\qquad e(Y)=ℰ_N(\nu|_{H(Y)}).
```

**Lemma 4.3.** There is a constant C<sub>6</sub> = C<sub>6</sub>(b) such that, if C<sub>7</sub> ≥ C<sub>6</sub> in (4.1), then e(Y) ≤ λ<sup>−C</sup> Y<sup>−1/4</sup> for all Y ≥ 1.

*Proof.* *Step 1: first scales.* Let Y ≥ 2. For y ∈ H(Y) let j(y) be the least j with m<sub>j</sub>(y) > Y. As m<sub>j</sub> ≤ 2<sup>j</sup>, 2<sup>j(y)</sup> > Y. For r ≥ 2<sup>1−j(y)</sup> we have
```math
\nu(B(y,r))\le2Yr\qquad(4.7)
```
(for r ≤ 1 by the definition of j(y), for r ≥ 1 trivially). Let B<sub>y</sub> = B(y,2<sup>−j(y)</sup>), so ν(B<sub>y</sub>) > Y2<sup>−j(y)</sup>. For y′ ∈ B<sub>y</sub>, B(y′,2<sup>1−j(y)</sup>) ⊃ B<sub>y</sub>, so m<sub>j(y)−1</sub>(y′) > Y/2; hence B<sub>y</sub> ⊂ H(Y/2). Finally, by Lemma 1.4(1),
```math
ℰ_N(\nu|_{B_y})\ge c\,ℰ_{j(y)-1}(\nu|_{B_y})\ge c'2^{j(y)}\nu(B_y)^2\ge c'Y\nu(B_y)\ge c'Y^22^{-j(y)} .\qquad(4.8)
```

*Step 2: two covering estimates.* Let 𝒴 ⊂ H(Y) be any subset. By the Vitali covering argument (the radii 2<sup>−j(y)</sup> take finitely many values) there are finitely many y<sub>i</sub> ∈ 𝒴 with pairwise disjoint B<sub>y<sub>i</sub></sub> such that $`\bigcup_{y\in𝒴}B_y\subset\bigcup_iB(y_i,3\cdot2^{-j(y_i)})`$. For positive measures with disjoint supports $`\sumℰ_N(\mu_i)\leℰ_N(\sum\mu_i)`$; so by (4.8) and (4.7)
```math
\nu(H(Y))\le C\sum_iY2^{-j(y_i)}\le\frac CY\,e(Y/2),\qquad\Big|\bigcup_{y\in𝒴}B_y\Big|\le C\sum_i2^{-j(y_i)}\le\frac C{Y^2}\,e(Y/2).\qquad(4.9)
```

*Step 3: stopping arcs.* Let Y ≥ Y<sub>1</sub> := 16/ρ<sub>0</sub> and Y<sub>\*</sub> ≥ 2. Dyadic arcs of generation i are the 2<sup>i</sup> arcs [πl2<sup>−i</sup>,π(l+1)2<sup>−i</sup>). For y ∈ H(Y) let I(y) be the dyadic arc of generation j(y)+2 which contains y, and let ℐ be the set of maximal elements of {I(y): y ∈ H(Y)}: disjoint arcs which cover H(Y). For I ∈ ℐ choose y<sub>I</sub> ∈ H(Y) with I = I(y<sub>I</sub>), put j<sub>I</sub> = j(y<sub>I</sub>) and $`\hat I=B(y_I,2^{1-j_I})`$. Then $`|I|=\frac\pi42^{-j_I}`$, I ⊂ B<sub>y<sub>I</sub></sub>, the distance of I to the end points of Î is at least 2<sup>−j<sub>I</sub></sup> = |Î|/4, and |Î| < 4/Y ≤ ρ<sub>0</sub>/4. Define the stopping time
```math
\sigma=\sigma_I=\min\{n:|G_n^{-1}\hat I|\ge\rho_0\}\in[1,\infty],\qquad\text{so }\rho_0\le|G_\sigma^{-1}\hat I|\le8\rho_0\le1\ \text{ if }\sigma<\infty .
```

*(i) {y<sub>∞</sub> ∈ I} ⊂ {σ<sub>I</sub> < ∞} up to a null set.* $`ℙ(y_\infty\in\hat I|ℱ_n)=\nu(G_n^{-1}\hat I)\to𝟏\{y_\infty\in\hat I\}`$ almost surely, while ν(G<sub>n</sub><sup>−1</sup>Î) ≤ ½ for all n if σ<sub>I</sub> = ∞, by (4.2).

*(ii) ℙ(σ<sub>I</sub> < ∞) ≤ λ<sup>−C</sup> Y|I|.* If σ < ∞, let g = G<sub>σ</sub>, u = u(g). There is z ∈ Î with (g<sup>−1</sup>)′(z) ≥ ρ<sub>0</sub>/|Î|. By (1.3) 2<sup>u</sup> ≥ ρ<sub>0</sub>/|Î| and $`2^u\sin^2(z-y_g)\le|\hat I|/\rho_0`$, so $`|z-y_g|\le2(2^{-u}|\hat I|/\rho_0)^{1/2}\le2|\hat I|/\rho_0`$. By (4.4) and (1.5), with conditional probability at least ½, $`|y_\infty-y_g|\le2^{-u}/\rho_0\le|\hat I|\rho_0^{-2}`$, and then $`|y_\infty-y_I|\le4|\hat I|\rho_0^{-2}`$. So $`ℙ(\sigma<\infty)\le2\nu(B(y_I,4|\hat I|\rho_0^{-2}))\le C\rho_0^{-2}Y|\hat I|`$ by (4.7).

*(iii) If σ < ∞, g = G<sub>σ</sub>, then (g<sup>−1</sup>)′ ≤ Cρ<sub>0</sub>/|I| on I.* From $`\det(ge_x,ge_y)=\det(e_x,e_y)`$ and (1.2), $`|\sin(gx-gy)|=|\sin(x-y)|(g'(x)g'(y))^{1/2}`$ for all g. Let p, q be the end points of Î, z ∈ I, and let primes denote images under g<sup>−1</sup>. Three applications of this formula to g<sup>−1</sup> give
```math
(g^{-1})'(z)=\frac{|\sin(z'-p')||\sin(z'-q')|}{|\sin(p'-q')|}\cdot\frac{|\sin(p-q)|}{|\sin(z-p)||\sin(z-q)|} .
```
The first factor is ≤ C|g<sup>−1</sup>Î| ≤ Cρ<sub>0</sub>, the second is ≤ C|Î|/|Î|<sup>2</sup>.

*Step 4: recursion.* Let S = I∩H(Y<sub>\*</sub> Y). By (i) and (1.5), $`\nu|_S=𝔼\big[𝟏_{\sigma<\infty}(G_\sigma)_*(\nu|_{G_\sigma^{-1}S})\big]`$. By (iii), if G<sub>σ</sub> x, G<sub>σ</sub> x̃ ∈ I are at distance ≤ 2<sup>−N</sup>, then $`|x-\tilde x|\le C(\rho_0/|I|)2^{-N}`$; as ρ<sub>0</sub>/|I| ≥ 1, Lemma 1.4(1) gives $`ℰ_N((G_\sigma)_*(\nu|_{G_\sigma^{-1}S}))\le C\frac{\rho_0}{|I|}ℰ_N(\nu|_{G_\sigma^{-1}S})\le\frac C{|I|}(\lambda^{-b}\nu(G_\sigma^{-1}S)+\varepsilon_1)`$, using (4.3). By Lemma 1.4(3), Cauchy–Schwarz, $`𝔼[𝟏_{\sigma<\infty}\nu(G_\sigma^{-1}S)]=\nu(S)`$ and (ii),
```math
ℰ_N(\nu|_S)\le\frac C{|I|}\Big(ℙ(\sigma<\infty)\lambda^{-b}\nu(S)+ℙ(\sigma<\infty)^2\varepsilon_1\Big)\le\lambda^{-C}\big(Y\nu(S)+\varepsilon_1Y^2|I|\big).
```
The arcs in ℐ are disjoint and of length $`\ge\frac\pi42^{-N}`$, so each is at distance ≤ 2<sup>−N</sup> from at most C others, and therefore $`ℰ_N(\nu|_{H(Y_*Y)})\le C\sum_{I\inℐ}ℰ_N(\nu|_{I\cap H(Y_*Y)})`$. (For positive measures μ, μ′, $`2^N\mu\otimes\mu'\{|x-y|\le2^{-N}\}\le Cℰ_N(\mu)^{1/2}ℰ_N(\mu')^{1/2}`$.) Summing, and using (4.9) for ν(H(Y<sub>\*</sub> Y)) and for $`\sum|I|=|\bigcup I|\le|\bigcup B_{y_I}|`$,
```math
e(Y_*Y)\le\lambda^{-C}\Big(Y\cdot\frac{e(Y_*Y/2)}{Y_*Y}+\varepsilon_1e(Y/2)\Big)\le\lambda^{-C_8}\big(Y_*^{-1}+\varepsilon_1\big)e(Y/2),
```
with some C<sub>8</sub> ≥ 1 depending only on b. Choose Y<sub>\*</sub> = λ<sup>−2C<sub>8</sub>−1</sup> and C<sub>6</sub> = 2C<sub>8</sub>+1. Then ε<sub>1</sub> ≤ λ<sup>2C<sub>8</sub>+1</sup> and $`e(Y_*Y)\le2\lambda^{C_8+1}e(Y/2)\le\lambda^{C_8}e(Y/2)`$ for Y ≥ Y<sub>1</sub>. Iterating,
```math
e(Y)\le\lambda^{C_8\left(\frac{\log(Y/Y_1)}{\log(2Y_*)}-1\right)}e(Y_1/2)\qquad(Y\ge Y_1).
```
Since $`\log(2Y_*)=1+(2C_8+1)ℒ\le4C_8ℒ`$, the first factor is at most $`\lambda^{-C_8}(Y/Y_1)^{-1/4}`$; and $`e(Y_1/2)\leℰ_N(\nu)\le\lambda^{-b-1}`$. For 1 ≤ Y ≤ Y<sub>1</sub> the claim is trivial. □

**Lemma 4.4.** Let 5 ≤ ℓ ≤ N/8 be an integer, let B = B<sub>1</sub>B<sub>2</sub>B<sub>3</sub>B<sub>4</sub> be a product of four independent level-ℓ words, and W(z) = 𝔼(B<sup>−1</sup>)′(z). Then $`W(z)\le\lambda^{-C}\ell\,\max(1,m^*(z))`$ for all z ∈ 𝕋. Consequently $`ℰ_N(\nu|_{\{W>Y\}})\lesssim Y^{-1/4}`$ for all Y ≥ 1 if C<sub>7</sub> ≥ C<sub>6</sub>. Moreover |(ln W)′| ≤ 2<sup>4ℓ+12</sup>.

*Proof.* Let u = u(B) ∈ [0,4ℓ+12]. By (1.4) $`(B^{-1})'(z)\le C\sum_{j\ge0}2^{u-2j}𝟏\{|z-y_B|\le2^{j-u}\}`$. Let x′ ∼ ν be independent of B; then Bx′ ∼ ν, and by (4.4) $`𝟏\{|z-y_B|\le2^{j-u}\}\le2\,ℙ(|z-Bx'|\le r_{j,u}\,|\,B)`$ with $`r_{j,u}=2^{j-u}+2^{-u}/\rho_0`$. Summing over the integer parts i of u, $`W(z)\le C\sum_{0\le i\le4\ell+12}\sum_{j\ge0}2^{i-2j}\nu(B(z,r_{j,i}))`$, and ν(B(z,r)) ≤ 2r max(1,m<sup>\*</sup>(z)) for r ≥ 2<sup>−N</sup>. Since $`2^{i-2j}r_{j,i}\le2^{1-j}/\rho_0`$, this gives $`W(z)\le C\ell\rho_0^{-1}\max(1,m^*(z))`$. The second statement follows from Lemma 4.3 (it is trivial if Y ≤ ℓλ<sup>−C</sup>). For the last one, (1.2) gives $`|(\ln g')'(x)|\le\frac{(2^u-2^{-u})|\sin2s|}{2^u\sin^2s+2^{-u}\cos^2s}\le2^{u(g)}`$ (s = x−θ<sub>g</sub><sup>⊥</sup>) for every g; apply this to B<sup>−1</sup> and average. □

## 5. An oscillation estimate for products of independent level words

For a real 2×2 matrix w and y ∈ 𝕋 put p<sub>w</sub>(y) = det(e<sub>y</sub>,w e<sub>y</sub>). It does not depend on the trace of w. For 0 < ρ ≤ ⅒ let κ = κ<sub>ρ</sub>: ℝ → [0,1] be an even smooth function, κ = 0 on [−ρ,ρ], κ = 1 outside (−2ρ,2ρ), nondecreasing on [0,∞), |κ′| ≤ C/ρ. For independent level-ℓ words B<sub>1</sub>, …, B<sub>4</sub> write y<sub>i</sub> = y<sub>B<sub>i</sub></sub>, θ<sub>i</sub> = θ<sub>B<sub>i</sub></sub>, u<sub>i</sub> = u(B<sub>i</sub>) ∈ [ℓ,ℓ+3], B = B<sub>1</sub>B<sub>2</sub>B<sub>3</sub>B<sub>4</sub> and for x ∈ 𝕋
```math
\Xi(B,x)=\kappa(\cos(\theta_1-y_2))\,\kappa(\cos(\theta_2-y_3))\,\kappa(\cos(\theta_3-y_4))\,\kappa(\cos(\theta_4-x)).\qquad(5.1)
```

**Lemma 5.1.** Let 5 ≤ ℓ ≤ N, ρ ≥ 2<sup>−ℓ/500</sup>, ℓ ≥ C, x ∈ 𝕋, and suppose |cos(θ<sub>i</sub>−y<sub>i+1</sub>)| ≥ ρ/2 for i = 1, 2, 3 and |cos(θ<sub>4</sub>−x)| ≥ ρ/2. Put y<sub>5</sub> := x. Then
```math
|Be_x|^2=2^{u_1+\dots+u_4}\prod_{i=1}^4\cos^2(\theta_i-y_{i+1})\,(1+O(2^{-\ell}\rho^{-3})),\qquad |Bx-y_1|\le C2^{-\ell}/\rho .
```
In particular $`2^{4\ell}(\rho/4)^8\le|Be_x|^2\le2^{4\ell+12}`$.

*Proof.* Let x<sub>4</sub> = x, x<sub>i−1</sub> = B<sub>i</sub> x<sub>i</sub>, so x<sub>0</sub> = Bx. Since $`|\cos(\theta_4-x_4)|=|\sin(x_4-\theta_4^\perp)|\ge\rho/2`$, (1.4) gives |x<sub>3</sub>−y<sub>4</sub>| ≤ 2·2<sup>−ℓ</sup>/ρ. Hence $`|\cos(\theta_3-x_3)|\ge\rho/2-2\cdot2^{-\ell}/\rho\ge\rho/4`$, so |x<sub>2</sub>−y<sub>3</sub>| ≤ 4·2<sup>−ℓ</sup>/ρ, and in the same way $`|x_{i-1}-y_i|\le4\cdot2^{-\ell}/\rho`$ for all i. By (1.2) $`|B_ie_{x_i}|^2=2^{u_i}\cos^2(\theta_i-x_i)+2^{-u_i}\sin^2(\theta_i-x_i)=2^{u_i}\cos^2(\theta_i-y_{i+1})(1+O(2^{-\ell}\rho^{-3}))`$, and $`|Be_x|^2=\prod_i|B_ie_{x_i}|^2`$. □

**Proposition 5.2.** Let ℓ ≤ N and let B<sub>1</sub>, …, B<sub>4</sub> be independent level-ℓ words. Let w be a real traceless matrix with ‖w‖ = 1, x ∈ 𝕋, Z ∈ ℝ∖{0}, S = log|Z|+4ℓ. If C ≤ S ≤ ℓ/10 and 2<sup>−S/100</sup> ≤ ρ ≤ ⅒, then
```math
\Big|𝔼\big[\Xi(B,x)^2e^{iZ|Be_x|^2p_w(Bx)}\big]\Big|\lesssim\rho^{1/4}.
```

*Proof.* *Step 1: reduction to a product phase.* Note |p<sub>w</sub>| ≤ 1, |p<sub>w</sub>′| ≤ 2. By Lemma 5.1, on {Ξ(B,x) ≠ 0}
```math
Z|Be_x|^2p_w(Bx)=X+O\big(|Z|2^{4\ell+12}2^{-\ell}\rho^{-3}\big),\qquad X:=Z\,2^{u_1+\dots+u_4}\prod_{i=1}^4\cos^2(\theta_i-y_{i+1})\,p_w(y_1),\quad y_5:=x,
```
and the error is $`\le C2^{S-\ell+3S/100}\le C2^{-\ell/2}\le C\rho`$. Next, p<sub>w</sub>(y) = c<sub>0</sub> + A cos(2y−φ) with $`c_0^2+A^2=\frac12\|w\|_{HS}^2\ge\frac12`$. If |A| ≤ ¼ then |p<sub>w</sub>| > ⅖; if |A| > ¼ then {|p<sub>w</sub>| ≤ 2ρ} is contained in two arcs of length C√ρ. So by Lemma 4.1 $`ℙ(|p_w(y_1)|\le2\rho)\lesssim\rho^{1/4}`$. Therefore it suffices to bound, for both choices of the sign,
```math
𝖳_\pm=𝔼\big[\Xi(B,x)^2\kappa(p_w(y_1))𝟏\{\pm p_w(y_1)>0\}e^{iX}\big].
```
On the support, X has a constant sign σ ∈ {1,−1} and $`2^{0.91S}\le2^S\rho^9\le|X|\le2^{S+12}`$.

*Step 2: Mellin transform.* Let a = 0.9S ln 2, b<sub>\*</sub> = (S+13) ln 2, and let χ ∈ C<sub>c</sub><sup>∞</sup>((a,b<sub>\*</sub>)), 0 ≤ χ ≤ 1, χ = 1 on [0.91S ln 2,(S+12) ln 2], χ monotone on both sides, |χ′|+|χ″| ≤ C. Put 𝗀(s) = e<sup>iσe<sup>s</sup></sup> χ(s), $`\hat{𝗀}(\omega)=\int𝗀(s)e^{-i\omega s}ds`$. Then e<sup>iX</sup> = 𝗀(ln|X|) on the support, so
```math
𝖳_\pm=\frac1{2\pi}\int_{ℝ}\hat{𝗀}(\omega)𝖳_\pm(\omega)d\omega,\qquad𝖳_\pm(\omega)=𝔼\big[\Xi(B,x)^2\kappa(p_w(y_1))𝟏\{\pm p_w(y_1)>0\}|X|^{i\omega}\big].
```
The phase φ(s) = σe<sup>s</sup>−ωs of $`\hat{𝗀}(\omega)`$ has φ′ = σe<sup>s</sup>−ω, |φ″| = |φ‴| = e<sup>s</sup>. We have
```math
|\hat{𝗀}(\omega)|\le\begin{cases}Ce^{-a/2}&\text{for all }\omega,\\ Ce^{-a}&\text{if }|\omega|\le\frac12e^a,\\ CS\,\omega^{-2}&\text{if }|\omega|\ge2e^{b_*}.\end{cases}\qquad(5.2)
```
The first line is van der Corput's second derivative test (|φ″| ≥ e<sup>a</sup>). In the second case |φ′| ≥ ½e<sup>s</sup>, and one integration by parts gives $`|\hat{𝗀}|\le\int|(\chi/\varphi')'|ds\le\int(2|\chi'|e^{-s}+4\chi e^{-s})ds\le Ce^{-a}`$. In the third case |φ′| ≥ ½|ω| ≥ e<sup>s</sup>, and two integrations by parts give C(b<sub>\*</sub> − a)ω<sup>−2</sup>, since every derivative which falls on 1/φ′ costs at most a constant factor.

*Step 3: |𝖳<sub>±</sub>(ω)| ≲ |ω|<sup>−1</sup> for 1 ≤ |ω| ≤ 2<sup>ℓ/2</sup>.* Let $`k_\omega(s)=\kappa(\cos s)^2|\cos s|^{2i\omega}`$, a smooth function on 𝕋. Its Fourier coefficients are $`\int_{-\pi/2}^{\pi/2}\kappa(\cos s)^2e^{i(2\omega\ln\cos s-2ks)}ds`$; the second derivative of the phase is −2ω/cos<sup>2</sup> s, of modulus ≥ 2|ω|, and the amplitude is bounded by 1 and has total variation 2. By van der Corput's test
```math
\sup_{k\inℤ}|\hat k_\omega(k)|\le C|\omega|^{-1/2} .\qquad(5.3)
```
Let κ<sub>1</sub>, κ<sub>2</sub> be complex measures on 𝕋 dominated in modulus by δ law(θ<sub>B<sub>1</sub></sub>) and law(y<sub>B<sub>1</sub></sub>), δ ≤ 1. We claim that for 1 ≤ |ω| ≤ 2<sup>ℓ/2</sup>
```math
\Big|\iint k_\omega(\theta-y)d\kappa_1(\theta)d\kappa_2(y)\Big|\lesssim\delta|\omega|^{-1/2}.\qquad(5.4)
```
Indeed, as |k<sub>ω</sub>′| ≤ C(1+|ω|)/ρ, replacing κ<sub>i</sub> by κ<sub>i</sub>\*𝖻<sub>ℓ</sub> changes the integral by at most $`C\delta(1+|\omega|)2^{-\ell}/\rho\le C\delta2^{-\ell/2}/\rho\le C\delta|\omega|^{-1/2}\,2^{-\ell/4}/\rho\leq C\delta|\omega|^{-1/2}`$, and by Plancherel and (5.3) the new integral is at most $`\sup_k|\hat k_\omega(k)|\,\|\kappa_1*𝖻_\ell\|_2\|\kappa_2*𝖻_\ell\|_2`$, where $`\|\kappa_1*𝖻_\ell\|_2^2\le C\delta^2ℰ_\ell(\text{law}(\theta_{B_1}))\lesssim\delta^2`$ and ‖κ<sub>2</sub>\*𝖻<sub>ℓ</sub>‖<sub>2</sub><sup>2</sup> ≲ 1 by Lemma 1.4(3) and Lemma 4.1.

Now write
```math
𝖳_\pm(\omega)=𝔼\big[\phi_1(B_1)k_\omega(\theta_1-y_2)\phi_2(B_2)k_\omega(\theta_2-y_3)\phi_3(B_3)k_\omega(\theta_3-y_4)\phi_4(B_4)\big],\qquad|\phi_i|\le1,
```
with $`\phi_1(B_1)=|Z|^{i\omega}2^{i\omega u_1}\kappa(p_w(y_1))𝟏\{\pm p_w(y_1)>0\}|p_w(y_1)|^{i\omega}`$, ϕ<sub>2</sub> = 2<sup>iωu<sub>2</sub></sup>, ϕ<sub>3</sub> = 2<sup>iωu<sub>3</sub></sup>, $`\phi_4=2^{i\omega u_4}k_\omega(\theta_4-x)`$. Fix B<sub>3</sub>, B<sub>4</sub> and integrate over B<sub>1</sub>, B<sub>2</sub>: this is an integral as in (5.4), where κ<sub>1</sub> is the law of θ<sub>1</sub> weighted by ϕ<sub>1</sub>(B<sub>1</sub>), κ<sub>2</sub> is the law of y<sub>2</sub> weighted by ϕ<sub>2</sub>(B<sub>2</sub>)k<sub>ω</sub>(θ<sub>2</sub>−y<sub>3</sub>), and δ = 1. So the partial expectation is a function Θ(y<sub>3</sub>) with sup|Θ| ≲ |ω|<sup>−1/2</sup>. Then $`𝖳_\pm(\omega)=𝔼[\Theta(y_3)\phi_3(B_3)k_\omega(\theta_3-y_4)\phi_4(B_4)]`$ is again of the form (5.4) with δ = sup|Θ| (if sup|Θ| ≤ 1; note |Θ| ≤ 1 always). Hence |𝖳<sub>±</sub>(ω)| ≲ |ω|<sup>−1</sup>.

*Step 4: conclusion.* |𝖳<sub>±</sub>(ω)| ≤ 1 for all ω, and $`2e^{b_*}=2^{S+14}\le2^{\ell/2}`$. By (5.2) and Step 3
```math
|𝖳_\pm|\lesssim\int_{|\omega|\le1}e^{-a}d\omega+\int_{1\le|\omega|\le\frac12e^a}\frac{e^{-a}}{|\omega|}d\omega+\int_{\frac12e^a\le|\omega|\le2e^{b_*}}\frac{e^{-a/2}}{|\omega|}d\omega+\int_{|\omega|\ge2e^{b_*}}\frac S{\omega^2}d\omega\lesssim S\,2^{-0.45S}\lesssim\rho .\qquad\square
```

## 6. Local smoothing

Let C<sub>2</sub> := 2000. For an integer t ≥ 1 put D = ⌈t/C<sub>2</sub>⌉ and ℓ = ⌊t/8⌋.

**Proposition 6.1.** Assume C<sub>7</sub> ≥ C<sub>6</sub> in (4.1). Let t be an integer with C ≤ t ≤ N/2, and let R ≥ 1, Λ ≥ 0, log R ≤ D/1000. Let h<sub>1</sub> be such that h<sub>1</sub> ≥ D and N−h<sub>1</sub> ∈ [t+1.9D, t+2.6D], and let g ∈ SL<sub>2</sub>(ℝ), h<sub>1</sub> ≤ u(g) ≤ h<sub>1</sub>+3. Let Δ, B, x′ be independent, where x′ ∼ ν, B = B<sub>1</sub>B<sub>2</sub>B<sub>3</sub>B<sub>4</sub> is a product of four independent level-ℓ words and Δ is a random real 2×2 matrix with
```math
\det(1+\Delta)=1,\qquad\|\Delta\|\le2R2^{-t},\qquad\sup_{\Delta_0}ℙ\big(\|\Delta-\Delta_0\|\le2^{-t-D}/R\big)\le2^{8-\Lambda} .\qquad(6.1)
```
Let μ be the law of (1+Δ)Bx′. Then for all integers −1 ≤ k ≤ D/40
```math
\big\|g_*(\chi_k^g\mu)*\beta_N\big\|_2^2\lesssim2^{h_1-2k}\,2^{-c\min(\Lambda,D)} .
```

The rest of this section is the proof. "t ≥ C" allows us to assume D ≥ C. We fix ρ := 2<sup>−D/1000</sup> in (5.1), write θ<sup>⊥</sup> = θ<sub>g</sub><sup>⊥</sup>, χ = χ<sub>k</sub><sup>g</sup>, $`𝖠=\{2^{-k-1}\le|x-\theta^\perp|\le2^{1-k}\}`$ and $`𝖠^+=\{2^{-k-2}\le|x-\theta^\perp|\leq 2^{2-k}\}`$. On 𝖠<sup>+</sup>
```math
c2^{-h_1+2k}\le g'\le C2^{-h_1+2k},\qquad|(\ln g')'|\le C2^k .\qquad(6.2)
```
For ‖Δ‖ as in (6.1) and z ∈ 𝕋, $`|(1+\Delta)z-z|\le4\|\Delta\|\le2^{-t+D/400}`$, much less than 2<sup>−k</sup>. If κ ≥ 0 is a measure supported in 𝖠, then, for each fixed Δ,
```math
ℰ_N\big((g(1+\Delta))_*\kappa\big)\le C2^{h_1-2k}ℰ_{N-h_1+2k}(\kappa),\qquad N-h_1+2k\le t+2.7D\le\tfrac34N .\qquad(6.3)
```
This is proved as Lemma 4.2(b): 1+Δ maps 𝖠 into 𝖠<sup>+</sup> and changes distances at most by a constant factor. If k ≥ 2, the two arcs of 𝖠<sup>+</sup> lie in different half circles bounded by θ<sup>⊥</sup> and θ<sub>g</sub>, and each of them is treated separately. If k ≤ 1, then g′ ≥ c2<sup>−h<sub>1</sub></sup> on the whole arc $`\{|x-\theta^\perp|\ge2^{-k-2}\}\supset𝖠^+`$, which g maps onto an arc of length ≤ C2<sup>−h<sub>1</sub></sup> < π/2 (recall h<sub>1</sub> ≥ D ≥ C), so no splitting is necessary.

### 6.1 Decomposition

With z = Bx′, z ∼ ν is independent of Δ. Let W be as in Lemma 4.4, let Ψ ∈ C<sup>∞</sup>([0,∞)), Ψ = 1 on [0,1], Ψ = 0 on [2,∞), 0 ≤ Ψ ≤ 1, and let Y ≥ 1 be a parameter. Write
```math
\chi((1+\Delta)z)=\underbrace{\chi((1+\Delta)z)-\chi(z)}_{\text{(o)}}+\underbrace{\chi(z)\big(1-\Psi(\tfrac{W(z)}Y)\big)}_{\text{(irr)}}+\underbrace{\chi(z)\Psi(\tfrac{W(z)}Y)(1-\Xi(B,x'))}_{\text{(bad)}}+\underbrace{\chi(z)\Psi(\tfrac{W(z)}Y)\Xi(B,x')}_{\text{(main)}}
```
and let $`\varpi_{o},\varpi_{irr},\varpi_{bad},\varpi_{main}`$ be the corresponding parts of g<sub>\*</sub>(χμ), i.e. the laws of g(1+Δ)z with these weights.

**(o)** The weight is at most $`C2^k2^{-t+D/400}\le2^{-t/2}`$ in modulus and vanishes unless z ∈ 𝖠<sup>+</sup>. By Lemma 1.4(3), (6.3) for 𝖠<sup>+</sup> in place of 𝖠 (same proof, with the shell $`\{2^{-k-3}\le|x-\theta^\perp|\le2^{3-k}\}`$ in place of 𝖠<sup>+</sup> and the cases k ≥ 3, k ≤ 2) and (4.3), $`\|\varpi_o*\beta_N\|_2^2\lesssim2^{-t}2^{h_1-2k}`$.

**(irr)** ϖ<sub>irr</sub> is dominated by the law of g(1+Δ)z restricted to {z ∈ 𝖠,W(z) > Y}. By Lemma 1.4(3), (6.3), Lemma 1.4(1) and Lemma 4.4, $`\|\varpi_{irr}*\beta_N\|_2^2\lesssim2^{h_1-2k}Y^{-1/4}`$.

**(bad)** We claim $`\|\varpi_{bad}*\beta_N\|_2^2\lesssim2^{h_1-2k}\rho`$. By (6.3) this follows from

**Lemma 6.2.** Let bad = {Ξ(B,x′) < 1}. If n+6ℓ ≤ N, then ℰ<sub>n</sub>(law(Bx′; bad)) ≲ ρ.

(Here n = N−h<sub>1</sub>+2k ≤ t+2.7D and 6ℓ ≤ ¾t, so n+6ℓ ≤ 2t ≤ N.)

*Proof.* We first note two consequences of Lemma 4.2(c), applied to g<sub>ω</sub> = a level-ℓ word B<sub>\*</sub>, h = ℓ: then ℰ<sub>ℓ</sub>(ρ<sub>P</sub>) ≲ 1 by Lemma 4.1. Let μ<sub>B<sub>\*</sub></sub> be measures depending on B<sub>\*</sub> with ℰ<sub>n″</sub>(μ<sub>B<sub>\*</sub></sub>) ≤ M, n″ = max(n′,ℓ)+ℓ ≤ N. All shells k ≤ k<sub>ℓ</sub> = ℓ satisfy max(n′,ℓ)−ℓ+2k ≤ n″. Summing the square roots of the bounds in Lemma 4.2(c) over k (its proof gives the statement with n″ in place of N on the right side),
```math
ℰ_{n'}\Big(𝔼\,(B_*)_*\mu_{B_*}\Big)\lesssim M,\qquad\text{and}\qquadℰ_{n'}\Big(𝔼\,(B_*)_*\mu_{B_*}\Big)\lesssim rM\ \text{ if }\,\mathrm{supp}\,\mu_{B_*}\subset B(\theta_{B_*}^\perp,r)\ \text{for all }B_*,\qquad(6.4)
```
for r ≥ 2<sup>−ℓ</sup>, because then only the shells with 2<sup>−k</sup> ≤ Cr occur.

The event bad is contained in the union of $`\mathrm{bad}_i=\{|\cos(\theta_i-y_{i+1})|<2\rho\}`$, i = 1, 2, 3, and bad<sub>4</sub> = {|cos(θ<sub>4</sub>−x′)| < 2ρ}. On bad<sub>4</sub>, |x′−θ<sub>4</sub><sup>⊥</sup>| ≤ 4ρ. By the second part of (6.4) for B<sub>\*</sub> = B<sub>4</sub>, and then by the first part for B<sub>\*</sub> = B<sub>3</sub>, B<sub>2</sub>, B<sub>1</sub>, $`ℰ_n(\text{law}(Bx';\mathrm{bad}_4))\lesssim\rho\,ℰ_N(\nu)\lesssim\rho`$. Let i ≤ 3, let x″ = B<sub>i+2</sub> ⋯B<sub>4</sub>x′ ∼ ν (x″ = x′ if i = 3), z′ = B<sub>i+1</sub> x″ ∼ ν and $`𝖱=\{|x''-\theta_{i+1}^\perp|\le2^{-\ell}/\rho\}`$. Outside 𝖱, |z′−y<sub>i+1</sub>| ≤ ρ by (1.4), so on bad<sub>i</sub>∖𝖱 we have |z′−θ<sub>i</sub><sup>⊥</sup>| ≤ 5ρ; since z′ ∼ ν is independent of B<sub>i</sub>, (6.4) for B<sub>\*</sub> = B<sub>i</sub> gives $`ℰ(\text{law}(B_iz';\mathrm{bad}_i\setminus𝖱))\lesssim\rho`$. On 𝖱, the second part of (6.4) for B<sub>\*</sub> = B<sub>i+1</sub> gives ℰ(law(z′; 𝖱)) ≲ 2<sup>−ℓ</sup>/ρ, and the first part for B<sub>i</sub> gives the same for B<sub>i</sub> z′. Applying the first part of (6.4) for B<sub>i−1</sub>, …, B<sub>1</sub>, and since 2<sup>−ℓ</sup>/ρ ≤ ρ, we get the claim. At most five steps are made, and each raises the scale from n′ to max(n′,ℓ)+ℓ. □

### 6.2 The main part: Cauchy–Schwarz

Let Q = gB, Γ = Γ<sub>Δ,B</sub> = B<sup>−1</sup>(1+Δ)B, so g(1+Δ)Bx′ = QΓx′, and
```math
\omega_B(x')=\chi(Bx')\Psi(W(Bx')/Y)\,\Xi(B,x'),\qquad U_B(x)=Q'(x)\,𝔼_\Delta\int\omega_B(x')\beta_N(Qx-Q\Gamma x')d\nu(x') .
```
Then $`(\varpi_{main}*\beta_N)(y)=𝔼_B\big[(Q^{-1})'(y)\,U_B(Q^{-1}y)\big]`$, and by the Cauchy–Schwarz inequality
```math
\|\varpi_{main}*\beta_N\|_2^2\le\sup_{y}\big\{𝔼_B(Q^{-1})'(y):U_{B}(Q^{-1}y)\ne0\text{ for some }B\big\}\cdot𝔼_B\int|U_B|^2dx .\qquad(6.5)
```

*The supremum.* Let U<sub>B</sub>(Q<sup>−1</sup>y) ≠ 0. Then there are Δ and z′ = Bx′ ∈ 𝖠 with W(z′) ≤ 2Y and |y−g(1+Δ)z′| ≤ 2<sup>−N</sup>. Let z = g<sup>−1</sup>y. By (6.2), and since $`2^{-N}\le2^{-t-1.9D-h_1}`$ is much less than 2<sup>−h<sub>1</sub>+k</sup>, $`|z-(1+\Delta)z'|\le C2^{-N+h_1-2k}\le2^{-t}`$; so |z−z′| ≤ 2<sup>−t+D/200</sup> and by Lemma 4.4 $`W(z)\le W(z')\exp(2^{4\ell+12}2^{-t+D/200})\le4Y`$. Since $`𝔼_B(Q^{-1})'(y)=(g^{-1})'(y)W(z)`$, the supremum in (6.5) is at most C2<sup>h<sub>1</sub>−2k</sup> Y.

### 6.3 The main part: linearisation

Let 𝒥 be a partition of 𝕋 into arcs J of length between $`\frac122^{-4D}`$ and 2<sup>−4D</sup>, x<sub>J</sub> ∈ J, and J<sup>\*</sup> the 2<sup>−4D</sup>-neighbourhood of J; 𝒥 and the points x<sub>J</sub> do not depend on B. Now fix B and let 𝒥<sub>B</sub> = {J: ω<sub>B</sub> ≢ 0 on J}. Let J ∈ 𝒥<sub>B</sub>.

*(i) Derivatives.* For x ∈ J<sup>\*</sup> we have |cos(θ<sub>4</sub>−x)| ≥ ρ/2, so Lemma 5.1 gives $`2^{4\ell-D/100}\le|Be_x|^2\le2^{4\ell+12}`$. Hence $`2^{-4\ell-12}\le B'\le2^{-4\ell+D/100}`$ and $`|(\ln B')'|\le2\|B\|/|Be_x|\le2^{D/90}`$ on J<sup>\*</sup>. Also Bx ∈ 𝖠<sup>+</sup> for x ∈ J<sup>\*</sup>, and by (6.2)
```math
c2^{-h_1+2k-4\ell-12}\le Q'\le C2^{-h_1+2k-4\ell+D/100},\qquad|(\ln Q')'|\le2^{D/80}\qquad\text{on }J^* .
```
Put r<sub>J</sub> = 2<sup>−N</sup>/Q′(x<sub>J</sub>) and $`r_*=2^{-(N-h_1)-2k+4\ell}`$. So $`c2^{-D/100}r_*\le r_J\le Cr_*`$, and r<sub>\*</sub> ≤ 2<sup>−t/2</sup>.

*(ii) Displacements.* Let a(x′) = a<sub>Δ,B</sub>(x′) = Γx′−x′. One has $`(1+\Delta)z-z=p_\Delta(z)+O(\|\Delta\|^2)`$ and, by Taylor's formula and $`|(B^{-1})''|\le2^{u(B)}(B^{-1})'\le2^{2(4\ell+12)}`$, for all x′
```math
a(x')=|Be_{x'}|^2\,p_\Delta(Bx')+O\big(2^{8\ell}\|\Delta\|^2\big)=|Be_{x'}|^2p_\Delta(Bx')+O(R^22^{-t}),\qquad|a(x')|\le2^{-t/2+D/400},\qquad(6.6)
```
because 8ℓ ≤ t. Moreover $`\ln\Gamma'(x')=\ln(1+\Delta)'(Bx')+\ln(B^{-1})'((1+\Delta)Bx')-\ln(B^{-1})'(Bx')`$, so $`|a'|=|\Gamma'-1|\le C2^{4\ell}\|\Delta\|\le C2^{4\ell-t}R`$.

*(iii) Freezing at x<sub>J</sub>.* Let x′ ∈ J with ω<sub>B</sub>(x′) ≠ 0. If |Qx−QΓx′| ≤ 2<sup>−N</sup> or |x−x′−a(x<sub>J</sub>)| ≤ r<sub>J</sub>, then x ∈ J<sup>\*</sup> by (i) and (ii), and by the mean value theorem $`2^N(Qx-Q\Gamma x')=(1+O(2^{-3.9D}))\,(x-x'-a(x'))/r_J`$. Further
```math
\frac{|a(x')-a(x_J)|}{r_J}\le C2^{-4D}2^{4\ell-t}R\cdot2^{D/100}2^{(N-h_1)+2k-4\ell}\le C2^{-4D+2.6D+D/20+D/100+D/1000}\le2^{-1.3D} .
```
On J also $`Q'=Q'(x_J)(1+O(2^{-3.9D}))`$ and $`\omega_B(x')=\omega_B(x_J)+O(2^{-3.9D})`$: the derivatives of χ(Bx′), Ψ(W(Bx′)/Y), κ(cos(θ<sub>4</sub>−x′)) are at most C2<sup>k−4ℓ+D/100</sup>, $`C2^{4\ell+12}\cdot2^{-4\ell+D/100}`$ (Lemma 4.4) and C/ρ. Since 2<sup>N</sup> Q′(x<sub>J</sub>) = 1/r<sub>J</sub>, we get for the part U<sub>B,J</sub> of U<sub>B</sub> which comes from x′ ∈ J
```math
U_{B,J}(x)=\omega_B(x_J)\,𝔼_\Delta\int_J\frac1{r_J}\beta\Big(\frac{x-x'-a_{\Delta,B}(x_J)}{r_J}\Big)d\nu(x')+O\Big(2^{-1.2D}\,𝔼_\Delta\int_J\frac1{r_J}𝟏\{|x-x'-a_{\Delta,B}(x_J)|\le r_J\}d\nu(x')\Big),
```
and U<sub>B,J</sub> is supported in J<sup>\*</sup>. By Minkowski's inequality (in Δ), translation invariance and Lemma 1.4(3), the square of the L<sup>2</sup> norm of the error term is $`\le C2^{-2.4D}ℰ_{\log(1/r_J)}(\nu|_J)\le C2^{-2.4D}ℰ_N(\nu|_J)`$, as log(1/r<sub>J</sub>) ≤ t+2.7D+C ≤ N. The sum over J is at most $`C2^{-2.4D}ℰ_N(\nu)\lesssim2^{-2.4D}`$. Since the arcs J<sup>\*</sup> have bounded overlap, Plancherel's formula on ℝ gives, with $`\hat\nu_J(\zeta)=\int_Je^{-i\zeta x}d\nu(x)`$ and $`\hat\beta(\xi)=\int\beta(s)e^{-i\xi s}ds`$,
```math
𝔼_B\int|U_B|^2dx\lesssim2^{-2.4D}+𝔼_B\sum_{J\in𝒥_B}\omega_B(x_J)^2\int_{ℝ}|\hat\beta(r_J\zeta)|^2\,\big|𝔼_\Delta e^{-i\zeta a_{\Delta,B}(x_J)}\big|^2\,|\hat\nu_J(\zeta)|^2d\zeta .\qquad(6.7)
```

### 6.4 The main part: frequencies

By (1.6) (in its form on ℝ) $`𝟏\{|\zeta|\le Z_0\}\le4|\hat{𝖻}(\zeta/Z_0)|^2`$; so for Z<sub>0</sub> ≥ 1
```math
\sum_J\int_{|\zeta|\le Z_0}|\hat\nu_J(\zeta)|^2d\zeta\le C\sum_Jℰ_{\log Z_0}(\nu|_J)\le Cℰ_{\log Z_0}(\nu)\lesssim\max(1,Z_02^{-N}) .\qquad(6.8)
```
Moreover $`|\hat\beta(\xi)|\le C\min(|\xi|,|\xi|^{-2})`$. Let Z<sub>±</sub> = r<sub>\*</sub><sup>−1</sup> 2<sup>±D/5</sup>. Then $`\log Z_+=(N-h_1)+2k-4\ell+\frac D5\leq N`$.

*Low frequencies |ζ| ≤ Z<sub>−</sub>:* $`|\hat\beta(r_J\zeta)|^2\le C(r_*Z_-)^2=C2^{-2D/5}`$, contribution ≲ 2<sup>−2D/5</sup>. *High frequencies:* for $`2^iZ_+\le|\zeta|\le2^{i+1}Z_+`$, i ≥ 0, $`|\hat\beta(r_J\zeta)|^2\le C(2^{-D/100}2^{D/5+i})^{-4}`$; by (6.8) the sum over i is ≲ 2<sup>−D/2</sup>. *Middle frequencies Z<sub>−</sub> ≤ |ζ| ≤ Z<sub>+</sub>:* as ω<sub>B</sub>(x<sub>J</sub>)<sup>2</sup> ≤ Ξ(B,x<sub>J</sub>)<sup>2</sup>, the contribution is
```math
\lesssim𝖲:=\sup_{x\in𝕋,\ Z_-\le|\zeta|\le Z_+}𝔼_B\Big[\Xi(B,x)^2\big|𝔼_\Delta e^{-i\zeta a_{\Delta,B}(x)}\big|^2\Big] .
```
Let Δ′ be an independent copy of Δ and w = Δ−Δ′. By (6.6) $`a_{\Delta,B}(x)-a_{\Delta',B}(x)=|Be_x|^2p_w(Bx)+O(R^22^{-t})`$ and $`Z_+R^22^{-t}\le2^{-t/4}`$. Hence
```math
𝖲\le\sup_{x,\zeta}𝔼_{\Delta,\Delta'}\Big|𝔼_B\big[\Xi(B,x)^2e^{-i\zeta|Be_x|^2p_w(Bx)}\big]\Big|+C2^{-t/4} .
```
By (6.1) ‖w‖ ≤ 2<sup>−t−D</sup>/R has probability at most 2<sup>8−Λ</sup>. Suppose ‖w‖ > 2<sup>−t−D</sup>/R. From det(1+Δ) = 1 we get |tr Δ| = |det Δ| ≤ ‖Δ‖<sup>2</sup>, so $`|\mathrm{tr}\,w|\le8R^22^{-2t}\le\frac14\|w\|`$, and w<sub>0</sub> = w−½(tr w)1 satisfies ½‖w‖ ≤ ‖w<sub>0</sub>‖ ≤ 2‖w‖ and p<sub>w</sub> = p<sub>w<sub>0</sub></sub>. We apply Proposition 5.2 with w<sub>0</sub>/‖w<sub>0</sub>‖ and Z = −ζ‖w<sub>0</sub>‖. Here S = log|ζ|+log‖w<sub>0</sub>‖+4ℓ, and
```math
S\ge(N-h_1)+2k-\tfrac D5-t-D-\log R-1\ge0.6D,\qquad S\le(N-h_1)+2k+\tfrac D5-t+\log R+4\le3D ;
```
since D ≤ t/2000+1, 3D ≤ ℓ/10, and $`\rho=2^{-D/1000}\ge2^{-S/100}`$. So the inner expectation is ≲ ρ<sup>1/4</sup>. Altogether 𝖲 ≲ 2<sup>−Λ</sup>+2<sup>−D/4000</sup>, and
```math
𝔼_B\int|U_B|^2dx\lesssim2^{-\min(\Lambda,D)/4000},\qquad\|\varpi_{main}*\beta_N\|_2^2\lesssim2^{h_1-2k}\,Y\,2^{-\min(\Lambda,D)/4000}.
```
With Y = 2<sup>min(Λ,D)/8000</sup> and the bounds for the parts (o), (irr), (bad), Proposition 6.1 follows with c = 1/32000. □

## 7. Windows in which words carry information, and repeated attempts

In this section c<sub>0</sub>, K are the constants of Proposition 3.1, η = 17√λ (Lemma 1.1), C<sub>2</sub> = 2000, and all constants are absolute.

### 7.1 Good blocks

For j ∈ ℤ let 𝒟<sub>j</sub> be the partition of ℝ<sup>2×2</sup> = ℝ<sup>4</sup> into half-open cubes of side 2<sup>−j</sup> (nested partitions), 𝒟<sub>j</sub>(V) the cube containing V. For a word V of length m let I<sub>j</sub>(V) = −log 𝖯<sub>m</sub>(𝒟<sub>j</sub>(V)), a nondecreasing function of j. Let 𝖱<sub>m</sub> = λ<sup>−1</sup> 2<sup>ηm</sup>, so ‖V‖ ≤ 𝖱<sub>m</sub> for words of length m. Let c<sub>2</sub> = c<sub>0</sub>/32, let K′ ≥ K+1 be an integer, and j<sub>m</sub> = ⌈c<sub>2</sub>m⌉, T<sub>m</sub> = K′m<sup>4</sup>.

There is an absolute constant C<sub>4</sub> such that if η ≤ 1/C<sub>4</sub> and m ≥ C<sub>4</sub>ℒ, then:

* I<sub>T<sub>m</sub></sub>(V) ≥ 2c<sub>0</sub>m for all words V of length m (Proposition 3.1: a cube of side 2<sup>−T<sub>m</sub></sup> lies in a ball of radius 2<sup>−Km<sup>4</sup></sup>);
* $`𝖯_m\{I_{j_m}\ge c_0m\}\le2^{-c_0m/2}`$, because the ball of radius 𝖱<sub>m</sub> is met by at most $`(4𝖱_m2^{j_m}+2)^4\le2^{4(c_2m+\eta m+ℒ+4)}\le2^{c_0m/2}`$ cubes of 𝒟<sub>j<sub>m</sub></sub>, and those with 𝖯<sub>m</sub> ≤ 2<sup>−c<sub>0</sub>m</sup> have total mass at most 2<sup>c<sub>0</sub>m/2−c<sub>0</sub>m</sup>.

*Windows.* Let t<sub>0</sub> = 1, D<sub>a</sub> = ⌈t<sub>a</sub>/C<sub>2</sub>⌉, t<sub>a+1</sub> = t<sub>a</sub>+D<sub>a</sub> (a ≥ 0). For m ≥ C<sub>4</sub>ℒ let 𝒜<sub>m</sub> be the set of a with $`[t_a,t_{a+1}]\cap[j_m,T_m]\ne\emptyset`$ and t<sub>a</sub> < T<sub>m</sub>. The windows with a ∈ 𝒜<sub>m</sub> cover [j<sub>m</sub>,T<sub>m</sub>]; since $`t_{a+1}\ge(1+\frac1{C_2})t_a`$ and T<sub>m</sub>/j<sub>m</sub> ≤ Cm<sup>3</sup>, |𝒜<sub>m</sub>| ≤ C<sub>3</sub> log m; and for a ∈ 𝒜<sub>m</sub>
```math
\tfrac12c_2m\le t_a\le K'm^4 .\qquad(7.1)
```
Put
```math
\Lambda_m=\frac{c_0m}{2C_3\log m},\qquad𝒢_{m,a}=\{V:I_{t_a+D_a}(V)-I_{t_a}(V)\ge2\Lambda_m\},
```
```math
\mathrm{Succ}_{m,a}=\{V\in𝒢_{m,a}:\ 𝖯_m(𝒢_{m,a}|𝒟_{t_a}(V))\ge2^{-\Lambda_m}\},\qquad\pi_{m,a}=𝖯_m(\mathrm{Succ}_{m,a}).
```

**Lemma 7.1.** Let η ≤ 1/C<sub>4</sub>, m ≥ C<sub>4</sub>ℒ, m ≥ C<sub>4</sub>. (a) $`\sum_{a\in𝒜_m}\pi_{m,a}\ge\frac12`$. (b) Let 𝖢 ∈ 𝒟<sub>t<sub>a</sub></sub> with 𝖯<sub>m</sub>(𝖢∩Succ<sub>m,a</sub>) > 0. Then 𝖢∩Succ<sub>m,a</sub> = 𝖢∩𝒢<sub>m,a</sub> and $`𝖯_m(𝗊\,|\,𝖢\cap\mathrm{Succ}_{m,a})\le2^{-\Lambda_m}`$ for all 𝗊 ∈ 𝒟<sub>t<sub>a</sub>+D<sub>a</sub></sub>.

*Proof.* (a) If I<sub>j<sub>m</sub></sub>(V) < c<sub>0</sub>m, then $`\sum_{a\in𝒜_m}(I_{t_{a+1}}(V)-I_{t_a}(V))\ge I_{T_m}(V)-I_{j_m}(V)>c_0m`$, so V ∈ 𝒢<sub>m,a</sub> for some a ∈ 𝒜<sub>m</sub>. Moreover $`𝖯_m(𝒢_{m,a}\setminus\mathrm{Succ}_{m,a})\le2^{-\Lambda_m}`$. So $`\sum_a\pi_{m,a}\ge1-2^{-c_0m/2}-C_3(\log m)2^{-\Lambda_m}\ge\frac12`$ for m ≥ C<sub>4</sub>. (b) The first claim is clear. If 𝗊 ⊂ 𝖢 contains a word of 𝒢<sub>m,a</sub>, then $`𝖯_m(𝗊)\le2^{-2\Lambda_m}𝖯_m(𝖢)`$, while $`𝖯_m(𝖢\cap𝒢_{m,a})\ge2^{-\Lambda_m}𝖯_m(𝖢)`$. □

### 7.2 The attempts

Let N ≥ N<sub>1</sub> = ⌈ℒ<sup>40</sup>⌉. Let l<sub>+</sub> be the largest integer with 3K′2<sup>4l<sub>+</sub></sup> ≤ N and l<sub>−</sub> = ⌈l<sub>+</sub> / 2⌉. We use block lengths m ∈ ℳ = {2<sup>l</sup>: l<sub>−</sub> ≤ l ≤ l<sub>+</sub>}; so m ≥ cN<sup>1/8</sup> ≥ cℒ<sup>5</sup>, and for small λ Lemma 7.1 applies to all m ∈ ℳ. By (7.1), if m ∈ ℳ and a ∈ 𝒜<sub>m</sub>,
```math
t_a\le N/3,\qquad t_a+2.5D_a\le N/2,\qquad D_a\ge t_a/C_2\ge\frac{c_2m}{2C_2} .\qquad(7.2)
```
Let cost(m) = 2ηm+2ℒ+10. For small λ (as η → 0 and m ≥ cℒ<sup>5</sup>)
```math
\mathrm{cost}(m)\le10^{-5}D_a\qquad(m\inℳ,\ a\in𝒜_m).\qquad(7.3)
```
For every a ∈ ⋃<sub>m∈ℳ</sub> 𝒜<sub>m</sub> choose m(a) ∈ ℳ with a ∈ 𝒜<sub>m(a)</sub> which maximises π<sub>m,a</sub>/cost(m). The intervals
```math
𝖧_a=[N-t_a-2.5D_a,\,N-t_a-2D_a]\subset[N/2,N]
```
are pairwise disjoint, because $`t_{a+1}+2D_{a+1}\ge t_a+3D_a`$. In 𝖧<sub>a</sub> we place q<sub>a</sub> = ⌊½D<sub>a</sub>/cost(m(a))⌋ consecutive intervals [h,h+cost(m(a))]. Let h<sub>1</sub> < h<sub>2</sub> < … < h<sub>𝖰</sub> be the left end points of all these intervals for all a, a<sub>i</sub> the index of the window to which h<sub>i</sub> belongs, m<sub>i</sub> = m(a<sub>i</sub>), and h<sub>𝖰+1</sub> = h<sub>𝖰</sub>+cost(m<sub>𝖰</sub>). Then 𝖰 ≤ N, h<sub>i+1</sub> ≥ h<sub>i</sub>+cost(m<sub>i</sub>) and all h<sub>i</sub> ∈ [N/2,N].

*The i-th attempt* uses the block $`V_i=g_{\tau(h_i)+1}\cdots g_{\tau(h_i)+m_i}`$; it is *successful* if V<sub>i</sub> ∈ Succ<sub>m<sub>i</sub>,a<sub>i</sub></sub>. By Lemma 1.1, for every initial piece V′ of V<sub>i</sub>, $`u(G_{\tau(h_i)}V')\le h_i+3+2\log𝖱_{m_i}<h_i+\mathrm{cost}(m_i)\le h_{i+1}`$. Hence
```math
\tau(h_{i+1})>\tau(h_i)+m_i\quad\text{surely,}\qquad(7.4)
```
the success of the i-th attempt is an event in ℱ<sub>τ(h<sub>i+1</sub>)</sub>, and conditionally on ℱ<sub>τ(h<sub>i</sub>)</sub> it has probability π<sub>i</sub> := π<sub>m<sub>i</sub>,a<sub>i</sub></sub>.

**Lemma 7.2.** $`\displaystyle\sum_{i=1}^{𝖰}\pi_i\ge c\,\min\Big(\frac{\log N}\eta,\ \frac{N^{3/16}}{ℒ}\Big).`$

*Proof.* By (7.3) q<sub>a</sub> ≥ ¼D<sub>a</sub>/cost(m(a)). Let c<sub>4</sub> = c<sub>2</sub>/(4C<sub>2</sub>) and w<sub>m</sub>(a) = c<sub>4</sub>m/D<sub>a</sub> if m ∈ ℳ, a ∈ 𝒜<sub>m</sub>, and w<sub>m</sub>(a) = 0 otherwise. By (7.2) m ≤ 2C<sub>2</sub>D<sub>a</sub>/c<sub>2</sub> if a ∈ 𝒜<sub>m</sub>, and since the elements of ℳ are different powers of 2, ∑<sub>m</sub> w<sub>m</sub>(a) ≤ 1. Therefore, by the choice of m(a) and Lemma 7.1(a),
```math
\sum_i\pi_i=\sum_aq_a\pi_{m(a),a}\ge\sum_a\frac{D_a}4\sum_{m}w_m(a)\frac{\pi_{m,a}}{\mathrm{cost}(m)}=\frac{c_4}4\sum_{m\inℳ}\frac m{\mathrm{cost}(m)}\sum_{a\in𝒜_m}\pi_{m,a}\ge\frac{c_4}8\sum_{m\inℳ}\frac m{\mathrm{cost}(m)} .
```
Since cost(m) ≤ 2ηm+4ℒ, $`m/\mathrm{cost}(m)\ge\min(\frac1{4\eta},\frac m{8ℒ})`$. Let $`m_*=2^{\lceil3l_+/4\rceil}\ge cN^{3/16}`$. If m<sub>\*</sub> / (8ℒ) ≥ 1/(4η) then the at least l<sub>+</sub> / 4 − 1 ≥ c log N values m ≥ m<sub>\*</sub> in ℳ contribute ≥ c log N/η. Otherwise m<sub>\*</sub> alone contributes ≥ m<sub>\*</sub> / (8ℒ). □

## 8. The propagation theorem

**Theorem 8.1.** For every b ≥ 1 there is λ<sub>0</sub>(b) > 0 such that the following holds. Let 0 < λ ≤ λ<sub>0</sub>(b), |E| ≤ 2+λ, N<sub>1</sub> = ⌈(log(1/λ))<sup>40</sup>⌉, and let ν be a stationary measure with
```math
F_{N_1}(\nu)=\sup_x2^{N_1}\nu\big(B(x,2^{-N_1})\big)\le\lambda^{-b}.
```
Then ν has a density f ∈ L<sup>2</sup>(𝕋), $`\|f\|_2^2\le C(F_{N_1}(\nu)+1)`$ with an absolute constant C, and
```math
\sum_{|k|>2^n}|\hat\nu(k)|^2\le\frac2n\qquad\text{for all integers }n\ge N_1 .
```

*Proof.* We show by induction that
```math
\Delta_N\le\varepsilon_1N^{-2}\qquad\text{for all integers }N\ge N_1,\qquad\varepsilon_1=\lambda^{C_7}.\qquad(8.1)
```
Let N ≥ N<sub>1</sub> and suppose that Δ<sub>j</sub> ≤ ε<sub>1</sub>j<sup>−2</sup> for N<sub>1</sub> ≤ j < N. Then (4.1) holds, and with it all results of Sections 4–6, provided C<sub>7</sub> ≥ C<sub>6</sub>. We use the attempts of Section 7.2. Let ν<sub>i</sub> be the law of y<sub>∞</sub> restricted to the event that the i-th attempt is successful and no earlier attempt is, and ν<sub>fail</sub> the law of y<sub>∞</sub> restricted to the event that no attempt is successful. So $`\nu=\sum_{i\le𝖰}\nu_i+\nu_{fail}`$.

### 8.1 The successful part

Fix i and write h = h<sub>i</sub>, t = t<sub>a<sub>i</sub></sub>, D = D<sub>a<sub>i</sub></sub>, m = m<sub>i</sub>, Λ = Λ<sub>m</sub>, R = 𝖱<sub>m</sub>, Succ = Succ<sub>m,a<sub>i</sub></sub>, ℓ = ⌊t/8⌋. Then N−h ∈ [t+2D,t+2.5D] and by (7.3) 2 log R + 10 ≤ 10<sup>−4</sup>D. Put P = G<sub>τ(h)</sub> and V = V<sub>i</sub>. After the time τ(h)+m we read four consecutive level-ℓ words B<sub>1</sub>, …, B<sub>4</sub>. By the strong Markov property and (1.5)
```math
y_\infty=P\,V\,B\,x',\qquad B=B_1B_2B_3B_4,
```
where P, V, B<sub>1</sub>, …, B<sub>4</sub>, x′ are independent, V ∼ 𝖯<sub>m</sub>, x′ ∼ ν; and by (7.4) the event that no attempt before the i-th is successful depends on ℱ<sub>τ(h)</sub> only. Let P′ be the law of P restricted to this event.

For each cube 𝖢 ∈ 𝒟<sub>t</sub> which meets Succ fix a word V<sub>𝖢</sub> ∈ 𝖢∩Succ, let p<sub>𝖢</sub> = 𝖯<sub>m</sub>(𝖢∩Succ), and for V ∈ 𝖢∩Succ let V = V<sub>𝖢</sub>(1+Δ<sub>V</sub>). Let Ω be the set of pairs ω = (P,𝖢) with the measure P′⊗p, g<sub>ω</sub> = PV<sub>𝖢</sub>, and let μ<sub>ω</sub> = μ<sub>𝖢</sub> be the law of (1+Δ<sub>V</sub>)Bx′, where V ∼ 𝖯<sub>m</sub>(·|𝖢∩Succ), B, x′ are independent. Then
```math
\nu_i=\int_\Omega(g_\omega)_*\mu_\omega\,d(P'\otimes p)(\omega).
```
*Condition (6.1) holds for Δ<sub>V</sub>:* det(1+Δ<sub>V</sub>) = 1; $`\|\Delta_V\|\le\|V_{𝖢}^{-1}\|\|V-V_{𝖢}\|\le2R2^{-t}`$; and if ‖Δ<sub>V</sub>−Δ<sub>0</sub>‖ ≤ 2<sup>−t−D</sup>/R then $`\|V-V_{𝖢}(1+\Delta_0)\|\le2^{-t-D}`$, so V lies in one of at most 3<sup>4</sup> cubes of 𝒟<sub>t+D</sub>, and Lemma 7.1(b) applies.

Since |u(PV<sub>𝖢</sub>)−u(P)| ≤ 2 log R, ⌊u(g<sub>ω</sub>)⌋ takes at most N values. Fix one of them and call it h<sub>1</sub> (up to (8.4) this letter has the meaning of Proposition 6.1, not that of Section 7.2), and let Ω<sub>1</sub> = {ω: ⌊u(g<sub>ω</sub>)⌋ = h<sub>1</sub>}. Then |h<sub>1</sub>−h| ≤ D/100, hence N−h<sub>1</sub> ∈ [t+1.9D,t+2.6D] and h<sub>1</sub> ≥ N/3.

*Comparison of PV and PV<sub>𝖢</sub>.* Let g = PV<sub>𝖢</sub>, 𝖬 = 1+Δ<sub>V</sub>, so PV = g𝖬, ‖𝖬<sup>±1</sup>‖ ≤ 2, and |u(PV)−u(g)| ≤ 2. Let x = θ<sub>g𝖬</sub>. Then $`|ge_{𝖬x}|\ge\|g𝖬\|/2\ge\|g\|/4`$, so by (1.2) and (1.4) |𝖬x−θ<sub>g</sub><sup>⊥</sup>| ≥ c and $`|y_{PV}-y_g|=|g(𝖬x)-y_g|\le C2^{-h_1}`$. The same argument for the inverse matrices, (PV)<sup>−1</sup> = 𝖬<sup>−1</sup>g<sup>−1</sup>, gives
```math
|y_{PV}-y_{PV_{𝖢}}|\le C2^{-h_1},\qquad|\theta_{PV}^\perp-𝖬^{-1}\theta_{PV_{𝖢}}^\perp|\le C2^{-h_1}.\qquad(8.2)
```

*The law ρ<sub>1</sub> of y<sub>g<sub>ω</sub></sub> on Ω<sub>1</sub> satisfies ℰ<sub>h<sub>1</sub></sub>(ρ<sub>1</sub>) ≤ λ<sup>−C</sup>.* By (8.2), $`ℰ_{h_1}(\rho_1)\le Cℰ_{h_1}(\rho_1')`$, where ρ<sub>1</sub>′ is the law of y<sub>PV</sub> for (P,V) ∼ P′⊗𝖯<sub>m</sub>|<sub>Succ</sub>, restricted to ⌊u(PV<sub>𝖢</sub>)⌋ = h<sub>1</sub>. As u(PV) ≥ h<sub>1</sub>−2, (4.5) gives $`ℰ_{h_1}(\rho'_1)\le C\rho_0^{-2}ℰ_{h_1}(\int(PV)_*\nu)\le C\rho_0^{-2}ℰ_{h_1}(\nu)\le\lambda^{-C}`$, because $`\int(PV)_*\nu\,d(P'\otimes𝖯_m)\le𝔼(G_{\tau(h)+m})_*\nu=\nu`$.

Now decompose $`\int_{\Omega_1}(g_\omega)_*\mu_\omega=\sum_{k=-1}^{k_{h_1}}\nu_i^{(k)}`$ according to the shells of g<sub>ω</sub>, as in Section 4.2 (with h<sub>1</sub> for h).

*Shells k ≤ D/40.* By Lemma 4.2(a) with ϕ = β, n = N, and Proposition 6.1 (its hypotheses hold: D/1000 ≥ log R, C ≤ t ≤ N/3, h<sub>1</sub> ≥ N/3 ≥ D),
```math
\|\nu_i^{(k)}*\beta_N\|_2^2\lesssim2^{-h_1+k}\cdot2^{h_1-2k}2^{-c\min(\Lambda,D)}\le2\cdot2^{-c\min(\Lambda,D)} .
```
*Shells D/40 < k ≤ h<sub>1</sub>/2.* By Lemma 1.4(3), Lemma 4.2(c) (with n = N) and ℰ<sub>N</sub>(μ<sub>ω</sub>) ≤ Cℰ<sub>N</sub>(ν) we get $`\|\nu_i^{(k)}*\beta_N\|_2^2\lesssim2^{-k}\le2^{-D/40}`$.

*Shells h<sub>1</sub>/2 < k ≤ k<sub>h<sub>1</sub></sub>.* Let r = 2<sup>1−k</sup>, so r ≥ 2<sup>−h<sub>1</sub></sup>. By Lemma 4.2(d), $`ℰ_N(\nu_i^{(k)})\le C\int_{\Omega_1}ℰ_N(\mu_\omega|_{B(\theta_{g_\omega}^\perp,r)})`$. Here μ<sub>ω</sub> is an average of the measures (𝖬<sub>V</sub>)<sub>\*</sub> ν, 𝖬<sub>V</sub> = 1+Δ<sub>V</sub>, and $`𝖬_V^{-1}B(\theta_{g_\omega}^\perp,r)\subset B(\theta_{PV}^\perp,Cr)`$ by (8.2). So by Lemma 1.4(3), since $`\text{law}(\theta^\perp_{PV};|u(PV)-h_1|\le4)\le𝖪^\perp_{h_1}`$ (PV = G<sub>τ(h)+m</sub>), and by Lemma 4.1,
```math
ℰ_N(\nu_i^{(k)})\le C\intℰ_N\big(\nu|_{B(\theta,Cr)}\big)d𝖪_{h_1}^\perp(\theta)\le C2^N\iint_{|x-\tilde x|\le2^{-N}}𝖪_{h_1}^\perp(B(x,Cr))\,d\nu(x)d\nu(\tilde x)\lesssim r^{1/2}\,ℰ_N(\nu)\lesssim2^{-N/12}.\qquad(8.3)
```

We have D ≥ cm, Λ ≥ cm/log m, m ≥ cN<sup>1/8</sup>, so min(Λ,D) ≥ cN<sup>1/9</sup> (for small λ, as N ≥ N<sub>1</sub>). Summing over the at most N+3 values of k, over h<sub>1</sub> and over i ≤ 𝖰 ≤ N, by Minkowski's inequality
```math
\Big\|\sum_i\nu_i*\beta_N\Big\|_2^2\lesssim2^{-cN^{1/9}} .\qquad(8.4)
```

### 8.2 The part without success

Let C<sub>5</sub> = 3b+4. We divide the attempts, in their order, into consecutive groups Γ<sub>1</sub>, Γ<sub>2</sub>, …: Γ<sub>s</sub> is the shortest block of attempts following Γ<sub>s−1</sub> with $`\sum_{i\in\Gamma_s}\pi_i\ge C_5ℒ`$. Let s<sub>\*</sub> be the number of complete groups. As π<sub>i</sub> ≤ 1, each group has ∑π<sub>i</sub> ≤ C<sub>5</sub>ℒ+1, so by Lemma 7.2
```math
s_*\ge\frac{\sum_i\pi_i}{C_5ℒ+1}-1\ge c\min\Big(\frac{\log N}{\etaℒ},\frac{N^{3/16}}{ℒ^2}\Big)-1 .\qquad(8.5)
```
Let h<sup>(s)</sup> be the level h<sub>i</sub> of the first attempt of Γ<sub>s</sub> (s ≤ s<sub>\*</sub>), and h<sup>(s<sub>\*</sub>+1)</sup> = h<sub>i+1</sub>, where i is the last attempt of Γ<sub>s<sub>\*</sub></sub>. All these levels lie in [N/2,N]. Let 𝖹<sub>s</sub> be the event that all attempts in Γ<sub>1</sub>, …, Γ<sub>s−1</sub> fail; by (7.4) 𝖹<sub>s</sub> ∈ ℱ<sub>τ(h<sup>(s)</sup>)</sub>. Let P<sub>s</sub> be the law of G<sub>τ(h<sup>(s)</sup>)</sub> restricted to 𝖹<sub>s</sub> and
```math
\Theta_s=ℰ_{h^{(s)}}\big(\text{law of }y_g\text{ under }P_s(dg)\big).
```
The success of the attempts in Γ<sub>s</sub> is determined by g = G<sub>τ(h<sup>(s)</sup>)</sub> and by the letters after τ(h<sup>(s)</sup>). Let μ<sub>g</sub><sup>(s)</sup> be the law of x′<sub>τ(h<sup>(s)</sup>)</sub> restricted to the event that all attempts in Γ<sub>s</sub> fail, conditionally on G<sub>τ(h<sup>(s)</sup>)</sub> = g. By (1.5) μ<sup>(s)</sup><sub>g</sub> ≤ ν, and its mass is $`\prod_{i\in\Gamma_s}(1-\pi_i)\le e^{-C_5ℒ}\le\lambda^{C_5}`$. So by (4.3) $`ℰ_n(\mu_g^{(s)})\le C(\lambda^{C_5-b}+\varepsilon_1)`$ for n ≤ N. Moreover
```math
\text{law}(y_\infty;𝖹_{s+1})=\int g_*\mu_g^{(s)}dP_s(g)=\int g_*\nu\,dP_{s+1}(g) .\qquad(8.6)
```

*Claim.* Let h = h<sup>(s)</sup>, h ≤ n ≤ N, and let μ<sub>g</sub> ≤ ν be measures with ℰ<sub>N</sub>(μ<sub>g</sub>) ≤ M. Then
```math
ℰ_n\Big(\int g_*\mu_g\,dP_s(g)\Big)\le C\,\Theta_sM+(N/\lambda)^C2^{-N/8} .\qquad(8.7)
```
Indeed, decompose into shells. For n−h+2k ≤ N Lemma 4.2(c) gives C2<sup>−k</sup> Θ<sub>s</sub> M. If n−h+2k > N then k > h/2 ≥ N/4, and Lemma 4.2(d) and P<sub>s</sub> ≤ law(G<sub>τ(h)</sub>) give, as in (8.3), a bound ≲ 2<sup>−k/2</sup> ≤ 2<sup>−N/8</sup>. Sum the square roots over k.

By (4.5) (with h<sub>0</sub> = n = h<sup>(s+1)</sup>), (8.6) and (8.7) with μ<sub>g</sub> = μ<sub>g</sub><sup>(s)</sup>,
```math
\Theta_{s+1}\le C\rho_0^{-2}\,ℰ_{h^{(s+1)}}\big(\text{law}(y_\infty;𝖹_{s+1})\big)\le C\lambda^{-2b-2}\big(\lambda^{C_5-b}+\lambda^{C_7}\big)\Theta_s+(N/\lambda)^C2^{-N/8} .
```
If C<sub>7</sub> ≥ 2b+4, the factor of Θ<sub>s</sub> is at most 2Cλ<sup>2</sup> ≤ λ. In the same way $`\Theta_1\le C\rho_0^{-2}ℰ_{h^{(1)}}(\nu)\le\lambda^{-C}`$. Hence $`\Theta_{s_*+1}\le\lambda^{s_*-C}+(N/\lambda)^C2^{-N/8}`$ (for s<sub>\*</sub> ≥ 0; in fact s<sub>\*</sub> is large by (8.5)). Since $`\nu_{fail}\le\text{law}(y_\infty;𝖹_{s_*+1})=\int g_*\nu\,dP_{s_*+1}(g)`$, (8.7) with s = s<sub>\*</sub> + 1, n = N, μ<sub>g</sub> = ν and Lemma 1.4(3) give
```math
\|\nu_{fail}*\beta_N\|_2^2\le Cℰ_N(\nu_{fail})\le\lambda^{s_*-C}+(N/\lambda)^C2^{-N/8} .\qquad(8.8)
```

### 8.3 End of the proof

We fix C<sub>7</sub> = max(C<sub>6</sub>,2b+4); the constants in (8.4), (8.5), (8.8) depend only on b. By (8.5) $`\lambda^{s_*}\le\lambda^{-1}\big(N^{-c/\eta}+2^{-cN^{3/16}/ℒ}\big)`$. So
```math
\Delta_N=\pi\|\nu*\beta_N\|_2^2\le(N/\lambda)^C\big(2^{-cN^{1/9}}+2^{-N/8}\big)+\lambda^{-C}\big(N^{-c/\eta}+2^{-cN^{3/16}/ℒ}\big).\qquad(8.9)
```
Recall N ≥ N<sub>1</sub> ≥ ℒ<sup>40</sup> and η = 17√λ. The right side is at most λ<sup>C<sub>7</sub></sup> N<sup>−2</sup> if λ ≤ λ<sub>0</sub>(b): indeed N<sup>1/9</sup> ≥ ℒ<sup>4</sup> and N<sup>3/16</sup>/ℒ ≥ N<sup>1/9</sup> dominate C(log N + ℒ), and $`N^{-c/\eta}\le N^{-2}2^{-(c/\eta-2)}`$, where c/η = c2<sup>ℒ/2</sup>/17 dominates Cℒ. This proves (8.1).

By (1.7) and (8.1), $`\sum_{|k|>2^n}|\hat\nu(k)|^2\le\sum_{j\ge n}\Delta_j\le\varepsilon_1\sum_{j\ge n}j^{-2}\le\frac2n`$ for n ≥ N<sub>1</sub>, and $`S_n\le S_{N_1}+1\le Cℰ_{N_1}(\nu)+1\le CF_{N_1}(\nu)+1`$ for all n (Lemma 1.4(1),(2)). So ∑<sub>k</sub> |ν̂(k)|<sup>2</sup> < ∞, ν has a density f ∈ L<sup>2</sup> and $`\|f\|_2^2=\pi^{-1}\sum_k|\hat\nu(k)|^2`$. □

**Remark 8.2.** The hypothesis concerns the single scale $`2^{-N_1}=\exp(-c(\log\frac1\lambda)^{40})`$. This is smaller than every power of λ, but large enough for perturbation theory: the next section verifies the hypothesis by comparing ν with an explicit density over at most λ<sup>−C</sup> steps of the walk.

## 9. The density bound at the scale 2<sup>−N<sub>1</sub></sup>

In this section all constants are absolute, N<sub>1</sub> = ⌈ℒ<sup>40</sup>⌉ and 0 < λ ≤ λ<sub>0</sub> with an absolute, sufficiently small λ<sub>0</sub>. Notation is local to this section where it differs from Sections 1–8 (for instance 𝖻, β<sub>x</sub>, ϑ, σ).

**Proposition 9.1.** Let 0 < λ ≤ λ<sub>0</sub> and |E| ≤ 2+λ. The stationary measure ν satisfies $`F_{N_1}(\nu)\le C\lambda^{-3/4}`$. If moreover |E| ≤ 2−λ<sup>1.3</sup>, then $`F_{N_1}(\nu)\le C(2-|E|)^{-1/2}`$.

Since M(−s) = −𝖣M(s)𝖣 with 𝖣 = diag(1,−1), the letters for −E are conjugate to the letters for E by an isometry of 𝕋. So we may assume E ≥ 0. Let 𝖫 = 𝖫<sub>E</sub> be the operator on densities of Section 2 and
```math
(𝖫_{1/2}f)(x)=𝔼\,\big((g_1^{-1})'(x)\big)^{1/2}f(g_1^{-1}x) .
```
If x<sub>0</sub> has density f and is independent of G<sub>n</sub>, then G<sub>n</sub> x<sub>0</sub> has density 𝖫<sup>n</sup> f. The operator 𝖫 is defined on densities; the function 𝖫f/f does not depend on the coordinate on the circle 𝕋 in which the density is expressed. 𝖫 and 𝖫<sub>1/2</sub> preserve positivity.

**Lemma 9.2 (reduction).** Let n<sub>1</sub> ≥ 1, W = G<sub>n<sub>1</sub></sub>, and let x<sub>0</sub> be independent of W with a density f<sub>0</sub> ≤ M<sub>0</sub> on 𝕋, where M<sub>0</sub> ≥ 1, 4M<sub>0</sub> ≤ 2<sup>N<sub>1</sub></sup>. Suppose that
```math
ℙ(Wx_0\in I)\le3M_0|I|+2^{-N_1}\ \text{ for all arcs }I,\qquadℙ(u(W)\le2N_1)\le2^{-N_1}.\qquad(9.1)
```
Then F<sub>N<sub>1</sub></sub>(ν) ≤ CM<sub>0</sub>. The first condition holds if 𝖫<sup>n<sub>1</sub></sup> f<sub>0</sub> ≤ 3M<sub>0</sub>.

*Proof.* Let 𝖤 = {u(W) > 2N<sub>1</sub>}, I<sub>k</sub> = B(z,k2<sup>−N<sub>1</sub></sup>). Given W with u(W) > 2N<sub>1</sub>, the conditional probability of |x<sub>0</sub>−θ<sub>W</sub><sup>⊥</sup>| < 1/(4M<sub>0</sub>) is at most ½; otherwise $`|Wx_0-y_W|\le4M_02^{-u(W)}\le2^{-N_1}`$ by (1.4). Hence
```math
ℙ(𝖤,\,y_W\in I_2)\le2\,ℙ(Wx_0\in I_3)\le CM_02^{-N_1}.\qquad(9.2)
```
As in the proof of Lemma 4.1, (θ<sub>W</sub><sup>⊥</sup>,u(W)) has the law of (Jy<sub>W</sub>,u(W)), so (9.2) also gives $`\sup_xℙ(𝖤,|x-\theta_W^\perp|\le2^{-N_1})\le CM_02^{-N_1}`$. Let x′ ∼ ν be independent of W, so Wx′ ∼ ν. If 𝖤 holds, $`|x'-\theta_W^\perp|>2^{-N_1}`$ and Wx′ ∈ I<sub>1</sub>, then $`|Wx'-y_W|\le2^{N_1-u(W)}\le2^{-N_1}`$ and y<sub>W</sub> ∈ I<sub>2</sub>. So $`\nu(I_1)=ℙ(Wx'\in I_1)\leℙ(𝖤^c)+CM_02^{-N_1}+CM_02^{-N_1}`$. □

### 9.1 Energies with sin θ<sub>0</sub> ≥ λ<sup>0.66</sup> and E ≥ λ<sup>1.9</sup>

Let 0 ≤ E < 2, E = 2 cos θ<sub>0</sub>, θ<sub>0</sub> ∈ (0,π/2], ς = sin θ<sub>0</sub>, and
```math
𝖲=\varsigma^{-1/2}\begin{pmatrix}\cos\frac{\theta_0}2&-\sin\frac{\theta_0}2\\\cos\frac{\theta_0}2&\sin\frac{\theta_0}2\end{pmatrix}\in SL_2(ℝ),\qquad𝖲e_\varphi=\varsigma^{-1/2}\Big(\cos(\varphi+\tfrac{\theta_0}2),\cos(\varphi-\tfrac{\theta_0}2)\Big)^T .
```
Then $`M(E)𝖲e_\varphi=𝖲e_{\varphi+\theta_0}`$ and ‖𝖲‖<sup>2</sup> ≤ 2/ς. We use the coordinate φ on 𝕋 (e<sub>x</sub> ∥ 𝖲e<sub>φ</sub>). Moreover M(E±λ) = exp(±λ𝖾)M(E), $`𝖾=\begin{pmatrix}0&1\\0&0\end{pmatrix}`$, and since $`\det(𝖲e_\varphi,𝖾\,𝖲e_\varphi)=-w(\varphi)/\varsigma`$ with $`w(\varphi)=\cos^2(\varphi-\frac{\theta_0}2)`$, exp(t𝖾) acts in the coordinate φ as the flow of the vector field $`-\frac w\varsigma\partial_\varphi`$. So in this coordinate, with s = 1 for 𝖫 and s = ½ for 𝖫<sub>1/2</sub> (write 𝖫<sub>1</sub> = 𝖫; the energy E is fixed here, and the index of 𝖫 is the exponent of the derivative),
```math
𝖫_s=\cosh(\lambda𝒳_s)ℛ,\qquad𝒳_sf=\varsigma^{-1}(wf'+s\,w'f),\qquad(ℛf)(\varphi)=f(\varphi-\theta_0).\qquad(9.3)
```
As |w′| ≤ 1, $`\|e^{t𝒳_s}f\|_\infty\le e^{|t|/\varsigma}\|f\|_\infty`$. For λ ≤ ς Taylor's formula $`\cosh(\lambda𝒳)f-f-\frac{\lambda^2}2𝒳^2f=\int_0^\lambda\frac{(\lambda-t)^3}6\cosh(t𝒳)𝒳^4f\,dt`$ gives
```math
\Big\|\cosh(\lambda𝒳_s)f-f-\frac{\lambda^2}2𝒳_s^2f\Big\|_\infty\le C\lambda^4\varsigma^{-4}\|f\|_{C^4}.\qquad(9.4)
```

Assume ς ≥ λ<sup>0.66</sup> and E ≥ λ<sup>1.9</sup>. Then
```math
\lambda^2\varsigma^{-3}E^{-1}\le C\lambda^{0.02}\qquad(9.5)
```
(if E < 1 then ς ≥ ½). With ψ = φ−θ<sub>0</sub>/2, w = cos<sup>2</sup> ψ, a computation gives
```math
𝒳_s^21=\frac s{\varsigma^2}(ww''+sw'^2)=\frac s{\varsigma^2}\Big(-\frac{1-s}2-\cos2\psi-\frac{1+s}2\cos4\psi\Big).
```
On e<sup>2ikψ</sup> the operator 1−ℛ is multiplication by 1−e<sup>−2ikθ<sub>0</sub></sup>, and |1−e<sup>−2iθ<sub>0</sub></sup>| = 2ς, $`|1-e^{-4i\theta_0}|=2\sin2\theta_0=2\varsigma E`$. So there is a trigonometric polynomial 𝗁<sub>s</sub> (frequencies ±2, ±4 in ψ) with
```math
𝗁_s-ℛ𝗁_s=\frac12𝒳_s^21+\frac{s(1-s)}{4\varsigma^2},\qquad\|𝗁_s\|_{C^4}\le C\varsigma^{-3}E^{-1} .
```
Let f<sub>s</sub> = 1+λ<sup>2</sup>𝗁<sub>s</sub>; by (9.5) f<sub>s</sub> ∈ [½,3/2]. By (9.3), (9.4), (9.5)
```math
𝖫_sf_s=1+\lambda^2ℛ𝗁_s+\frac{\lambda^2}2𝒳_s^21+O\big(\lambda^4\varsigma^{-2}\|𝗁_s\|_{C^2}+\lambda^4\varsigma^{-4}\big)=f_s-\frac{s(1-s)\lambda^2}{4\varsigma^2}+O\big(\lambda^4\varsigma^{-5}E^{-1}\big),
```
and the last error is O(λ<sup>2.02</sup> ς<sup>−2</sup>). For small λ this gives
```math
𝖫f_1\le(1+\delta)f_1,\quad\delta=C\lambda^{2.02}\varsigma^{-2},\qquad\qquad𝖫_{1/2}f_{1/2}\le\Big(1-\frac{\lambda^2}{32\varsigma^2}\Big)f_{1/2} .
```
*Growth.* Let G̃<sub>n</sub> = 𝖲<sup>−1</sup>G<sub>n</sub> 𝖲. Then $`\pi\,𝔼\|\tilde G_n\|^{-1}\le\int𝔼|\tilde G_n^{-1}e_\varphi|^{-1}d\varphi=\int𝖫_{1/2}^n1\,d\varphi\le2\int𝖫_{1/2}^nf_{1/2}\,d\varphi\le3\pi e^{-n\lambda^2/(32\varsigma^2)}`$ and ‖G̃<sub>n</sub>‖ ≤ ‖𝖲‖<sup>2</sup>‖G<sub>n</sub>‖. So $`𝔼\|G_n\|^{-1}\le\frac6\varsigma e^{-n\lambda^2/(32\varsigma^2)}`$. Let $`n_1=\lfloor1/\delta\rfloor\ge c\varsigma^2\lambda^{-2.02}`$. By Markov's inequality $`ℙ(u(G_{n_1})\le2N_1)\le2^{N_1}\frac6\varsigma\exp(-c\lambda^{-0.02})\le2^{-N_1}`$ for small λ. *Density.* Let $`f_0(x)=(𝖲^{-1})'(x)f_1(𝖲^{-1}x)/\int f_1d\varphi`$, a probability density in the original coordinate; f<sub>0</sub> ≤ M<sub>0</sub> := C/ς and $`𝖫^{n_1}f_0\le(1+\delta)^{n_1}f_0\le3M_0`$. Lemma 9.2 gives
```math
F_{N_1}(\nu)\le C/\varsigma .\qquad(9.6)
```

### 9.2 Energies 0 ≤ E ≤ λ<sup>1.9</sup>

We keep the notation of 9.1 with s = 1, 𝒳 = 𝒳<sub>1</sub>, 𝒳f = ς<sup>−1</sup>(wf)′. Now ς ≥ ½, $`\vartheta:=2\theta_0-\pi\in[-C\lambda^{1.9},0]`$, and ℛ<sup>2</sup> is the translation by ϑ on 𝕋 = ℝ/πℤ. So
```math
𝖫^2=\cosh(\lambda𝒳)\cosh(\lambda𝒳')\,e^{-\vartheta\partial},\qquad𝒳'f=ℛ𝒳ℛ^{-1}f=\varsigma^{-1}(w_1f)',\quad w_1(\varphi)=w(\varphi-\theta_0).
```
Let $`𝖺=w^2+w_1^2=\cos^4\psi+\sin^4(\psi-\frac\vartheta2)\in[\frac14,2]`$ and ϵ = ϑς<sup>2</sup>/λ<sup>2</sup>, |ϵ| ≤ Cλ<sup>−0.1</sup>. If ϵ ≠ 0 let 𝗄 be the unique π-periodic solution of
```math
𝗄'=\frac{2\epsilon}{𝖺}𝗄-\frac{2\epsilon}{\sqrt{𝖺}} ;
```
if ϵ = 0 let 𝗄 = 1. Where 𝗄 is maximal or minimal, 𝗄 = √𝖺; hence ½ ≤ 𝗄 ≤ √2, and by the equation |𝗄<sup>(j)</sup>| ≤ C(1+|ϵ|)<sup>j</sup>, j ≤ 4. Put f = 𝗄/√𝖺. Then c ≤ f ≤ C, ‖f‖<sub>C<sup>4</sup></sub> ≤ Cλ<sup>−0.4</sup> and
```math
w(wf)'+w_1(w_1f)'=𝖺f'+\tfrac12𝖺'f=\sqrt{𝖺}(\sqrt{𝖺}f)'=\sqrt{𝖺}\,𝗄'=2\epsilon f-2\epsilon .
```
Differentiating, $`\frac{\lambda^2}2(𝒳^2+𝒳'^2)f=\vartheta f'`$. The operators e<sup>t𝒳</sup>, e<sup>t𝒳′</sup>, |t| ≤ λ, are bounded on C(𝕋). By Taylor's formula
```math
𝖫^2f=f-\vartheta f'+\frac{\lambda^2}2(𝒳^2+𝒳'^2)f+O\big((\lambda^4+\vartheta^2+\lambda^2|\vartheta|)\|f\|_{C^4}\big)=f+O(\lambda^{3.4})\le(1+\lambda^3)f
```
for small λ. Let n<sub>1</sub> = 2⌊λ<sup>−3</sup>⌋. Then 𝖫<sup>n<sub>1</sub></sup> f ≤ ef, and by Lemma 1.2 and Markov's inequality $`ℙ(u(G_{n_1})\le2N_1)\le2^{N_1+1}e^{-c_1\lambda^2n_1}\le2^{-N_1}`$. Lemma 9.2 (with the density f/∫f, transported to the coordinate x) gives F<sub>N<sub>1</sub></sub>(ν) ≤ C.

### 9.3 The window |E−2| ≤ λ<sup>1.3</sup>

**Lemma 9.3 (growth near the edge).** There are absolute constants c<sub>5</sub> > 0, λ<sub>5</sub> > 0 such that $`𝔼\|G_n\|^{-1}\le2e^{-c_5\lambda n}`$ for 0 < λ ≤ λ<sub>5</sub>, |E−2| ≤ λ, n ≥ 0.

*Proof.* We use the notation of the proof of Lemma 1.2: 𝖴, 𝖪, φ<sub>j</sub> = 𝖪<sup>j</sup> φ, N<sub>j</sub> = ‖φ<sub>j</sub>‖<sup>2</sup>, D<sub>j</sub> = 4(N<sub>j</sub>−N<sub>j+1</sub>). Since $`\|𝖴_{A_\pm}\varphi_j-\varphi_{j+1}\|=\frac12\sqrt{D_j}`$ and 𝖴 is unitary, for a word 𝗐 of length n we get inductively $`\|𝖴_{𝗐}\varphi_j-\varphi_{j+n}\|\le\frac12\sum_{i<n}\sqrt{D_{j+i}}`$. So for two words 𝗐, 𝗐′ of the same length n
```math
\|𝖴_{𝗐^{-1}𝗐'}\varphi_j-\varphi_j\|\le\sum_{i< n}\sqrt{D_{j+i}}\le2\big(n(N_j-N_{j+n})\big)^{1/2} .\qquad(9.7)
```
Let ε = √λ, E = 2+ξλ, ξ ∈ [−1,1], σ<sub>±</sub> = ξ±1. In the coordinates (P,q) = ((p−q)/ε,q) of ℝ<sup>2</sup> ∋ (p,q) the letters are $`A_\pm=1+\varepsilon\begin{pmatrix}\varepsilon\sigma_\pm&\sigma_\pm\\1&0\end{pmatrix}`$. Hence, for n ≤ C′/ε, $`A_\pm^n=\exp(n\varepsilon X_{\sigma_\pm})+O_{C'}(\varepsilon)`$ with $`X_\sigma=\begin{pmatrix}0&\sigma\\1&0\end{pmatrix}`$, uniformly in ξ. We use the projective coordinate ζ = P/q. Let τ ∈ (0,1), n<sub>a</sub> = ⌊τ/ε⌋, n<sub>b</sub> = ⌊1/ε⌋, let k be an integer and
```math
𝗀_1=\big(A_-^{-n_a}A_+^{n_a}\big)^k,\qquad𝗀_2=A_-^{-n_b}\,𝗀_1\,A_-^{n_b}=\Big(\big(A_-^{n_a}A_-^{n_b}\big)^{-1}\big(A_+^{n_a}A_-^{n_b}\big)\Big)^k .
```
As ε → 0, $`𝗀_1\to(\exp(-\tau X_{\sigma_-})\exp(\tau X_{\sigma_+}))^k=\big(\exp(2\tau𝖾+O(\tau^2))\big)^k=\exp(2k\tau𝖾+O(k\tau^2))`$. Let K<sub>3</sub> ≥ 1 and kτ = 2K<sub>3</sub>. If τ is small depending on K<sub>3</sub> and then ε is small depending on τ, K<sub>3</sub>, 𝗀<sub>1</sub> is as close as we wish to the translation ζ ↦ ζ+4K<sub>3</sub>, uniformly in ξ. Let D<sub>1</sub> = {|ζ| ≤ K<sub>3</sub>}, D<sub>2</sub> = A<sub>−</sub><sup>−n<sub>b</sub></sup> D<sub>1</sub>. Then $`D_1,𝗀_1D_1,𝗀_1^2D_1`$ are pairwise disjoint, and so are $`D_2,𝗀_2D_2,𝗀_2^2D_2`$, being the images of the former under A<sub>−</sub><sup>−n<sub>b</sub></sup>. For small ε the complement of D<sub>2</sub> is contained in a neighbourhood of exp(−X<sub>σ<sub>−</sub></sub>)(∞) of size C/K<sub>3</sub>, and with y = |σ<sub>−</sub>|<sup>1/2</sup> ∈ [0,√2], $`\exp(-X_{\sigma_-})(\infty)=-\cos y\,(y/\sin y)`$, a number of modulus ≤ 2. So if K<sub>3</sub> is a large absolute constant, D<sub>1</sub>∪D<sub>2</sub> = 𝕋. Fix K<sub>3</sub>, then τ and k. As in step (i) of the proof of Lemma 1.2 we get $`\|\psi\|^2\le50\sum_{i=1,2}\|\psi-𝖴_{𝗀_i}\psi\|^2`$ for all ψ ∈ L<sup>2</sup>(𝕋) if λ ≤ λ<sub>5</sub>. For ψ = φ<sub>j</sub>, (9.7) with n = n<sub>a</sub>+n<sub>b</sub> ≤ 2/ε gives $`\|\varphi_j-𝖴_{𝗀_i}\varphi_j\|\le2k(n(N_j-N_{j+n}))^{1/2}`$. So $`N_j\le400k^2n(N_j-N_{j+n})`$, i.e. N<sub>j+n</sub> ≤ (1−cε)N<sub>j</sub> with n ≤ 2/ε. Hence $`\|𝖪^l\|\le2e^{-c_5\varepsilon^2l}`$, and 𝔼‖G<sub>l</sub>‖<sup>−1</sup> ≤ ‖𝖪<sup>l</sup>‖ as in Lemma 1.2. □

**The coordinate r.** Let E = 2+x, |x| ≤ λ<sup>1.3</sup>. For a direction (p: q) let ρ = p/q−1. The letters act by
```math
\rho\mapsto T(\rho)\pm\lambda,\qquad T(\rho)=x+\frac\rho{1+\rho} .
```
Let x̂ = x+x<sup>2</sup>/4 and r = ρ−x/2. M(E) is the time-one map of the one-parameter group generated by β<sub>x</sub> (M(E)−E/2), where β<sub>x</sub> is an analytic function of x near 0 with β<sub>x</sub> = 1+O(|x|) (β<sub>x</sub> = η/sinh η if cosh η = 1+x/2). In the coordinate ρ this is the flow of β<sub>x</sub>(x+xρ−ρ<sup>2</sup>)∂<sub>ρ</sub>; so T, in the coordinate r, is the time-one map of the flow T<sub>t</sub> of
```math
\dot r=𝖻(r),\qquad𝖻(r)=\beta_x(\hat x-r^2) .
```
Let 𝒟f = −(𝖻f)′, 𝒯<sub>t</sub> = e<sup>t𝒟</sup>, i.e. $`(𝒯_tf)(r)=S_t'(r)f(S_t(r))`$ with S<sub>t</sub> = T<sub>t</sub><sup>−1</sup>. In the coordinate r
```math
(𝖫f)(r)=\tfrac12\sum_\pm(𝒯_1f)(r\mp\lambda) .\qquad(9.8)
```

**The density.** For X, z ∈ ℝ let
```math
m_X(z)=2\int_0^\infty q_s(z)ds,\qquad q_s(z)=\exp\big(-2s(z^2-X)+2s^2z-\tfrac23s^3\big).
```
Then $`\frac12\partial_zq_s-(X-z^2)q_s=((z-s)^2-X)q_s=-\frac12\partial_sq_s`$, and integration over s gives
```math
\tfrac12m_X'-(X-z^2)m_X=1 .\qquad(9.9)
```

**Lemma 9.4.** Let ⟨X⟩ = 1+|X|. For all X, z ∈ ℝ and 0 ≤ j ≤ 4: (i) m<sub>X</sub>(z) ≥ c/(⟨X⟩+z<sup>2</sup>); (ii) if z<sup>2</sup> ≥ 8⟨X⟩, then $`|m_X^{(j)}(z)|\le C|z|^{-j-2}\le C'|z|^{-j}m_X(z)`$; (iii) if z<sup>2</sup> ≤ 8⟨X⟩, then $`|m_X^{(j)}(z)|\le C\langle X\rangle^jm_X(z)`$. In all cases $`|m_X^{(j)}(z)|\le C\langle X\rangle^{2j}(1+|z|)^{-j}m_X(z)`$.

*Proof.* (i) For 0 ≤ s ≤ (⟨X⟩+z<sup>2</sup>)<sup>−1</sup> the exponent of q<sub>s</sub> is ≥ −5. (ii) As |X| ≤ z<sup>2</sup>/8, the exponent is at most $`-s(\frac74z^2-2s|z|+\frac23s^2)\le-c\,s(z^2+s^2)`$, because $`\frac74\cdot\frac23>1`$. The j-th derivative of q<sub>s</sub> in z is a sum of terms $`C(-4sz+2s^2)^{j-2i}(-4s)^iq_s`$, 0 ≤ i ≤ j/2; since $`s(|z|+s)\le C|z|^{-1}s(z^2+s^2)`$ and s ≤ z<sup>−2</sup>s(z<sup>2</sup>+s<sup>2</sup>), each of them is bounded by $`C|z|^{-j}(s(z^2+s^2))^{j-i}e^{-cs(z^2+s^2)}\le C'|z|^{-j}e^{-c'sz^2}`$. Integrate over s, and use (i). (iii) By (i) 1 ≤ C⟨X⟩m<sub>X</sub>; so $`|m_X'|=|2+2(X-z^2)m_X|\le C\langle X\rangle m_X`$, and the bounds for j ≥ 2 follow by differentiating (9.9). □

Let a = (λ<sup>2</sup>/β<sub>x</sub>)<sup>1/3</sup>, X = x̂/a<sup>2</sup> and m(r) = m<sub>X</sub>(r/a). Then cλ<sup>2/3</sup> ≤ a ≤ Cλ<sup>2/3</sup>, ⟨X⟩ ≤ Cλ<sup>−1/30</sup>, and since λ<sup>2</sup>/a = β<sub>x</sub> a<sup>2</sup>, (9.9) becomes
```math
\frac{\lambda^2}2m'-𝖻m=𝗃:=\beta_xa^2,\qquad\text{so}\qquad\frac{\lambda^2}2m''+𝒟m=0 .\qquad(9.10)
```

**Lemma 9.5.** For small λ, 𝖫m ≤ (1+λ<sup>1.05</sup>)m on the whole circle ℝ∪{∞}.

*Proof.* *(I) |r| ≤ ¼.* For 0 ≤ t ≤ 1 let $`\Phi_t=\frac12\sum_\pm𝗀_t(\cdot\pm\sqrt t\lambda)`$, 𝗀<sub>t</sub> = 𝒯<sub>t</sub> m. So Φ<sub>0</sub> = m, Φ<sub>1</sub> = 𝖫m. The derivative of $`\frac12\sum_\pm𝗀(r\pm\sqrt t\lambda)`$ with respect to t at fixed 𝗀 is λ<sup>2</sup>/2 times the average of 𝗀″ over $`[r-\sqrt t\lambda,r+\sqrt t\lambda]`$, which differs from $`\frac{\lambda^2}2\cdot\frac12\sum_\pm𝗀''(r\pm\sqrt t\lambda)`$ by at most $`C\lambda^4\sup_{|v|\le\lambda}|𝗀''''(r+v)|`$. Hence
```math
\partial_t\Phi_t=\frac12\sum_\pm\Big(\frac{\lambda^2}2𝗀_t''+𝒟𝗀_t\Big)(\cdot\pm\sqrt t\lambda)+O\Big(\lambda^4\sup_{|v|\le\lambda}|𝗀_t''''(\cdot+v)|\Big),
```
and by (9.10) $`\frac{\lambda^2}2𝗀_t''+𝒟𝗀_t=\frac{\lambda^2}2\big((𝒯_tm)''-𝒯_t(m'')\big)`$. For |r| ≤ ⅓ and t ≤ 1 the Möbius maps S<sub>t</sub> satisfy |S<sub>t</sub>(r)−r| ≤ C(r<sup>2</sup>+|x|), |S<sub>t</sub>′−1| ≤ C(|r|+|x|), and their derivatives up to order 5 are bounded. With r<sub>1</sub> = S<sub>t</sub>(r),
```math
(𝒯_tm)''-𝒯_t(m'')=S_t'''m(r_1)+3S_t'S_t''m'(r_1)+S_t'(S_t'^2-1)m''(r_1),\qquad|(𝒯_tm)''''|\le C\sum_{j\le4}|m^{(j)}(r_1)| .
```
By Lemma 9.4 $`|m^{(j)}(r_1)|\le Ca^{-j}\langle X\rangle^{2j}(1+|r_1|/a)^{-j}m(r_1)`$. Since $`(|r_1|+|x|)a^{-2}(1+|r_1|/a)^{-2}\le a^{-1}+C\langle X\rangle`$, both error terms together are at most
```math
C\big(\lambda^2a^{-1}\langle X\rangle^5+\lambda^4a^{-4}\langle X\rangle^8\big)m(r_1)\le C\lambda^{4/3}\langle X\rangle^8m(r_1) .
```
Finally m(r<sub>1</sub>) ≤ Cm(r) if |r| ≤ ¼, |v| ≤ λ, r<sub>1</sub> = S<sub>t</sub>(r+v): the distance of r and r<sub>1</sub> is at most C(λ+r<sup>2</sup>+|x|). If r<sup>2</sup> ≥ 32a<sup>2</sup>⟨X⟩, then all points r<sub>2</sub> between them satisfy r<sub>2</sub><sup>2</sup> ≥ 8a<sup>2</sup>⟨X⟩ and |r<sub>2</sub>| ≥ c|r|, so |(ln m)′| ≤ C/|r| there by Lemma 9.4(ii), and (λ+r<sup>2</sup>+|x|)/|r| ≤ C. If r<sup>2</sup> ≤ 32a<sup>2</sup>⟨X⟩, then |(ln m)′| ≤ Ca<sup>−1</sup>⟨X⟩, the distance is ≤ C(λ+a<sup>2</sup>⟨X⟩), and the product is ≤ 1 for small λ. Altogether $`|𝖫m-m|\le C\lambda^{4/3}\langle X\rangle^8m\le C\lambda^{4/3-8/30}m\le\lambda^{1.05}m`$ for |r| ≤ ¼.

*(II) |r| ≥ ¼ (including r = ∞).* For |r| ≥ ⅙ we have r<sup>2</sup> ≥ 8a<sup>2</sup>⟨X⟩ and 𝖻(r) < 0, and by (9.10) $`m=-\frac{𝗃}{𝖻}(1+𝗊)`$, $`𝗊=-\frac{\lambda^2}{2𝗃}m'`$; by Lemma 9.4(ii) $`|𝗊|\le C\lambda^2a^{-2}\cdot a^{-1}(|r|/a)^{-3}\le C\lambda^2`$. Since S<sub>1</sub> commutes with the flow, 𝖻(S<sub>1</sub>(r)) = S<sub>1</sub>′(r)𝖻(r), i.e. 𝒯<sub>1</sub>(1/𝖻) = 1/𝖻. If |r| ≥ ¼ then |S<sub>1</sub>(r∓λ)| ≥ ⅙ (S<sub>1</sub> is a small perturbation of $`r\mapsto\frac r{1-r}`$). So (9.8) gives
```math
(𝖫m)(r)=\frac12\sum_\pm\frac{𝗃}{\beta_x((r\mp\lambda)^2-\hat x)}\big(1+O(\lambda^2)\big)=\frac{𝗃}{\beta_x(r^2-\hat x)}(1+O(\lambda^2))=(1+O(\lambda^2))m(r) .\qquad\square
```

**Conclusion for the window.** Let n<sub>1</sub> = ⌊λ<sup>−1.05</sup>⌋ and let f<sub>0</sub> be the density of m dr/∫m dr in the coordinate x ∈ 𝕋 (the angle of (p,q); here cot(angle) = 1+ρ, so $`|dr/d(\text{angle})|=1+(1+\rho)^2\le C(1+r^2)`$). By Lemma 9.4 |(ln m)′| ≤ Ca<sup>−1</sup>⟨X⟩<sup>2</sup>, so ∫m dr ≥ ca⟨X⟩<sup>−2</sup> sup m. For |r| ≥ 1, $`r^2m(r)\le C𝗃\le Ca^2\le C\sup m`$, since sup m ≥ m(0) ≥ c/⟨X⟩. Hence $`f_0\le M_0:=Ca^{-1}\langle X\rangle^2\le C\lambda^{-\frac23-\frac1{15}}\le\lambda^{-3/4}`$, and $`𝖫^{n_1}f_0\le3f_0\le3M_0`$ by Lemma 9.5. By Lemma 9.3 $`ℙ(u(G_{n_1})\le2N_1)\le2^{N_1+1}e^{-c_5\lambda n_1}\le2^{-N_1}`$. So Lemma 9.2 gives $`F_{N_1}(\nu)\le C\lambda^{-3/4}`$.

### 9.4 Energies 2+λ<sup>1.31</sup> ≤ E ≤ 2+λ

Let E = 2+x and let ρ, T be as in 9.3. T has the fixed point $`\rho_*=\frac x2+(x+\frac{x^2}4)^{1/2}\in[\sqrt x,2\sqrt x]`$. With y = ρ−ρ<sub>\*</sub> and μ = (1+ρ<sub>\*</sub>)<sup>−2</sup> the letters act by $`y\mapsto\frac{\mu y}{1+\sqrt\mu\,y}\pm\lambda`$. The inverse of $`y\mapsto\frac{\mu y}{1+\sqrt\mu y}`$ is $`𝗌(v)=\frac v{\mu-\sqrt\mu\,v}`$; so in the coordinate y, $`(𝖫f)(y)=\frac12\sum_\pm𝗌'(y\mp\lambda)f(𝗌(y\mp\lambda))`$. Put
```math
\sigma^2=\frac{\lambda^2}{\mu^2(1-\mu^2)},\qquad𝗀(y)=e^{-y^2/(2\sigma^2)},\qquad𝖶=\{|y|\le Y_0\},\quad Y_0=\sigmaℒ^{30} .
```
As 1−μ<sup>2</sup> lies between 2√x and 8√x, $`c\lambda x^{-1/4}\le\sigma\le C\lambda x^{-1/4}`$; so λ ≤ σ and $`Y_0/\rho_*\le C\lambda x^{-3/4}ℒ^{30}\le C\lambda^{0.0175}ℒ^{30}\le\frac1{10}`$.

*Supersolution.* Let |y| ≤ Y<sub>0</sub>, v = y∓λ, so |v| ≤ 2Y<sub>0</sub>. Then 𝗌′(v) = μ<sup>−1</sup>(1+O(|v|)), $`𝗌(v)^2=v^2\mu^{-2}(1+O(|v|))`$, hence $`𝗀(𝗌(v))=\exp(-\frac{v^2}{2\mu^2\sigma^2})(1+O(|v|^3\sigma^{-2}))`$. Using cosh t ≤ e<sup>t<sup>2</sup>/2</sup>,
```math
\frac12\sum_\pm e^{-\frac{(y\mp\lambda)^2}{2\mu^2\sigma^2}}\le\exp\Big(-\frac{\lambda^2}{2\mu^2\sigma^2}-\frac{y^2}2\Big[\frac1{\mu^2\sigma^2}-\frac{\lambda^2}{\mu^4\sigma^4}\Big]\Big)=e^{-(1-\mu^2)/2}\,𝗀(y),
```
because $`\frac{\lambda^2}{\mu^2\sigma^2}=1-\mu^2`$. Moreover $`-\ln\mu-\frac{1-\mu^2}2\le C(1-\mu)^2\le Cx`$. Therefore
```math
𝖫𝗀\le(1+\delta)𝗀\quad\text{on }𝖶,\qquad\delta=C(x+\sigmaℒ^{90}) .\qquad(9.11)
```

*The walk stays in 𝖶.* Let n<sub>1</sub> = ⌊1/δ⌋ ≤ λ<sup>−2</sup> and let x<sub>0</sub> have the density 𝗀𝟏<sub>𝖶</sub>/Z, Z = ∫<sub>𝖶</sub> 𝗀 ≥ cσ, in the coordinate y. Let y<sub>0</sub> = x<sub>0</sub> and $`y_k=g_{n_1-k+1}y_{k-1}`$, so y<sub>n<sub>1</sub></sub> = Wx<sub>0</sub>, W = G<sub>n<sub>1</sub></sub>. By (9.11) and positivity, for k ≤ n<sub>1</sub> the law of y<sub>k</sub> on the event {y<sub>0</sub>,…,y<sub>k</sub> ∈ 𝖶} has a density ≤ (1+δ)<sup>k</sup> 𝗀/Z ≤ 3𝗀/Z. If |y<sub>k</sub>| ≤ Y<sub>0</sub>/2 then |y<sub>k+1</sub>| ≤ Y<sub>0</sub>. So the probability that some y<sub>k</sub>, k ≤ n<sub>1</sub>, is outside 𝖶 is at most
```math
n_1\int_{Y_0/2\le|y|\le Y_0}\frac{3𝗀}Zdy\le\lambda^{-2}\,Cℒ^{30}e^{-ℒ^{60}/8}\le2^{-2N_1} .
```
Consequently $`ℙ(Wx_0\in I)\le3M_0|I|+2^{-2N_1}`$ for all arcs I, where $`M_0=C/\sigma\le C\lambda^{-1}x^{1/4}\le C\lambda^{-3/4}`$ (on 𝖶, |ρ| ≤ 1 and the change to the angular coordinate has bounded derivative).

*Growth.* If all y<sub>k</sub> ∈ 𝖶, then ρ<sub>k</sub> = ρ<sub>\*</sub> + y<sub>k</sub> ≥ ρ<sub>\*</sub> / 2 and the vector with initial direction x<sub>0</sub> satisfies $`q_{k+1}=p_k=(1+\rho_k)q_k`$; so $`\|W\|\ge c(1+\frac{\rho_*}2)^{n_1}\ge ce^{\sqrt x\,n_1/4}`$. Here $`\sqrt xn_1\ge c\min(x^{-1/2},\sqrt x\,\sigma^{-1}ℒ^{-90})\ge c\lambda^{-0.0175}ℒ^{-90}`$, which exceeds CN<sub>1</sub> for small λ. So u(W) > 2N<sub>1</sub> on this event, and $`ℙ(u(W)\le2N_1)\le2^{-2N_1}`$. Lemma 9.2 gives $`F_{N_1}(\nu)\le C\lambda^{-3/4}`$.

### 9.5 End of the proof of Proposition 9.1

Let 0 ≤ E ≤ 2+λ. If E < 2 then $`\varsigma^2=1-\frac{E^2}4=\frac{2-E}2\cdot\frac{2+E}2\ge\frac{2-E}2`$. So if 2−E ≥ λ<sup>1.3</sup> then $`\varsigma\ge2^{-1/2}\lambda^{0.65}\ge\lambda^{0.66}`$ and 9.1 or 9.2 applies: $`F_{N_1}(\nu)\le C/\varsigma\le C(2-E)^{-1/2}\le C\lambda^{-0.65}`$. The remaining energies are covered by 9.3 and 9.4. □

## 10. Proof of Theorems A and B

The two values of the letters are the same for λ and −λ, and N<sub>λ</sub> = N<sub>−λ</sub>; so let 0 < λ ≤ λ<sub>0</sub>, where λ<sub>0</sub> ≤ 1/100 is so small that Proposition 9.1 and Theorem 8.1 with b = 1 hold and that Cλ<sup>−3/4</sup> ≤ λ<sup>−1</sup> for the constant C of Proposition 9.1. Let |E| ≤ 2+λ. By Proposition 9.1 $`F_{N_1}(\nu_E)\le C\lambda^{-3/4}\le\lambda^{-1}`$. By Theorem 8.1 ν<sub>E</sub> = f<sub>E</sub> dz, $`\|f_E\|_2^2\le C(F_{N_1}(\nu_E)+1)`$, and Proposition 9.1 gives the bounds for ‖f<sub>E</sub>‖<sub>2</sub><sup>2</sup> in Theorems A and B.

*Continuity of E ↦ f<sub>E</sub>.* Let |E|, |E′| ≤ 2+λ and n ≥ N<sub>1</sub>. By the last statement of Theorem 8.1
```math
\|f_E-f_{E'}\|_2^2=\frac1\pi\sum_{k\inℤ}|\hat\nu_E(k)-\hat\nu_{E'}(k)|^2\le\frac1\pi\sum_{|k|\le2^n}|\hat\nu_E(k)-\hat\nu_{E'}(k)|^2+\frac8{\pi n} .
```
For fixed n the sum on the right tends to 0 as E′ → E, by Lemma 2.1(b). Since n is arbitrary, f<sub>E′</sub> → f<sub>E</sub> in L<sup>2</sup>.

*The density of states.* By Corollary 2.3(b) N<sub>λ</sub> is C<sup>1</sup> on [−2−λ,2+λ] (one-sided derivatives at the end points) with derivative (2.4), which is at most ½‖f<sub>E</sub>‖<sub>2</sub><sup>2</sup>. Since ‖Δ‖ ≤ 2, the spectrum of H<sub>λ</sub> is contained in [−2−λ,2+λ], and N<sub>λ</sub> is constant on the two components of the complement. It remains to see that (2.4) vanishes at E = ±(2+λ). Let E = 2+λ. The letters are M(s) with s ∈ {2,2+2λ}. If p ≥ q ≥ 0, (p,q) ≠ 0, then M(s)(p,q)<sup>T</sup> = (sp−q,p)<sup>T</sup> and sp−q ≥ p ≥ 0. So both letters map the arc [0,π/4] ⊂ 𝕋 into itself. Hence there is a stationary measure on this arc, and by uniqueness it is ν<sub>E</sub>. Then f<sub>E</sub>(z)f<sub>E</sub>(π/2−z) = 0 for almost every z, and (2.4) is 0. For E = −2−λ use M(−s) = −𝖣M(s)𝖣, 𝖣 = diag(1,−1): it gives f<sub>−E</sub>(z) = f<sub>E</sub>(−z), and (2.4) is even in E. So N<sub>λ</sub> ∈ C<sup>1</sup>(ℝ). The bounds for N<sub>λ</sub>′ follow from (2.4). □

## 11. Discussion

### 11.1 What this does and does not settle

* It proves the Claim of the problem (Problem P183) for every real λ with 0 < |λ| ≤ λ<sub>0</sub> and on the whole line, including the centre and the edges of the band. It gives more: N<sub>λ</sub> ∈ C<sup>1</sup>(ℝ), the bound C|λ|<sup>−3/4</sup> for the density of states, and a bound independent of λ inside the band. It also gives an L<sup>2</sup> density of the Furstenberg measure for all |E| ≤ 2+|λ|.
* λ<sub>0</sub> is absolute, but it is not computed. It is extremely small: Section 9.4 uses $`\lambda^{-0.0175}\ge C(\log\frac1\lambda)^{130}`$, and already with C = 1 this forces λ < 2<sup>−10<sup>5</sup></sup>.
* Nothing is proved for larger λ. For large λ the statement is false by Halperin's bound.
* No higher smoothness is proved, and no modulus of continuity of N<sub>λ</sub>′ is stated. The energy of ν<sub>E</sub> in the frequencies 2<sup>N</sup> ≤ |k| ≤ 2<sup>N+1</sup> is bounded only by (8.9), a negative power of N and not of 2<sup>N</sup>. Whether N<sub>λ</sub> ∈ C<sup>k</sup> for |λ| ≤ λ<sub>0</sub>(k) without arithmetic conditions remains open here. It is also not proved that f<sub>E</sub> is bounded or continuous.
* The power |λ|<sup>−3/4</sup> in Theorem A(ii) is not claimed to be optimal.
* Only the fair two-valued potential is treated. The symmetry is used in Lemmas 1.2, 3.3 and 9.3 (parallelogram identity), in (1.1) and in Section 9; the integrality of the entries as polynomials in E, λ is used in Section 3.

### 11.2 What is new and what is due to others

*Due to others.* The question, the expectation that the answer is positive, and the use of L<sup>2</sup> methods for the projective action are Bourgain's [B1, B2]. The ping-pong estimates with two unipotents (Lemmas 1.2, 3.2, 9.3) belong to a known circle of ideas: [B2, (0.13)] quotes an estimate of this type for the letters from Shubin, Vakilian and Wolff, and [B2] uses a Galois conjugate of modulus ≥ 1. Lemmas 3.2 and 3.3 were proved for real parameters in the note [P262] of the public repository of the problem; I took the proof from there and extended it to complex parameters. The arithmetic Nullstellensatz is due to Krick, Pardo and Sombra [KPS]. Separation or entropy at depths polynomial in m, obtained from algebraic approximation, occurs in [H1] and, according to [H1], in a draft of Kittle and Kogler. The scheme "one increment which carries information, independent of the tail of the product, and about log N repeated attempts" is in Paik and Shmalo [PS]; [H1] uses a related scheme (information summed over disjoint intervals of scales, first success). I had read [H1] in full before I found the proof above, and its strategy influenced Sections 3, 7 and 8. These recent texts are not refereed. No step of the proof above rests on them; what is used is proved here in full.

*New, as far as I know.* (After this text was complete I was told that another independent proof exists in the project; I have not seen it.) Theorems A and B; the separation estimate uniform in E and λ (Proposition 3.1); the propagation theorem (Theorem 8.1) with its L<sup>2</sup> energy estimates (Lemma 1.4(4), Lemmas 4.2 and 4.3), the oscillation estimate (Proposition 5.2) and the local smoothing estimate (Proposition 6.1); the density bounds at the scale 2<sup>−N<sub>1</sub></sup> for all energies (Section 9). I did not find formula (2.1) in the sources which I read, but formulas of this kind are natural and may be known.

### 11.3 Steps which I regard as delicate

1. Lemma 1.4(4) and (4.3): a part of ν of small mass has small energy at *all* scales up to 2<sup>−N</sup>. This uses that the kernel Φ<sub>n</sub> is positive and band limited, and it is the reason why the induction hypothesis (4.1) needs the small number ε<sub>1</sub>.
2. Lemma 4.3 (points of high concentration): the stopping times σ<sub>I</sub>, and the recursion in which only the constant λ<sup>−C<sub>8</sub></sup> is lost.
3. Section 6: the choice of the cut-offs (k ≤ D/40, ρ = 2<sup>−D/1000</sup>, J of length 2<sup>−4D</sup>, Y) and the freezing of the phase in 6.3.
4. Section 8.1: the joint law of P and of the cell 𝖢, the independence of Δ<sub>V</sub>, B, x′, and the comparison (8.2) of PV with PV<sub>𝖢</sub>. In 8.2: conditioning on ℱ<sub>τ(h<sup>(s)</sup>)</sub>, and a constant without powers of N in the main term of (8.7).
5. The order of the choices: C<sub>2</sub> = 2000; b; C<sub>6</sub>(b); C<sub>7</sub> = max(C<sub>6</sub>,2b+4); λ<sub>0</sub>(b).
6. Section 9.3 (the transition window at the band edge: Lemmas 9.3–9.5) and Section 9.4.
7. Section 3 rests on one deep theorem from the literature, the arithmetic Nullstellensatz with polynomial dependence on the degree for a fixed number of variables.

### 11.4 Numerical observations (not used in the proof)

I made checks in floating point arithmetic. (a) Formulas (2.1) and (2.4) for λ ∈ {0.15,0.3} and E ∈ {0.5,1.3,1.9}, with ν<sub>E</sub> computed from a discretised transfer operator with 2<sup>14</sup> cells: (2.1) agrees with the increments of N<sub>λ</sub> in all printed digits (4 significant digits); (2.4) agrees with difference quotients in 4 digits or better, except for a deviation of 1% at λ = 0.3, E = 1.9, where the density is rough. (b) The orders of the one-step errors in 9.1–9.4 for several small λ; for 9.1 and 9.2 also in multi-precision arithmetic, down to λ = 10<sup>−24</sup> and λ = 10<sup>−12</sup> respectively. The orders are as claimed. The final inequality for 𝖫<sub>1/2</sub> in 9.1 is not yet true for λ = 10<sup>−24</sup>, ς = λ<sup>0.66</sup>; this is expected, since there the error is smaller than the main term only by the factor Cλ<sup>0.02</sup>. For λ = 0 formula (2.4) gives $`\frac1{2\pi\sin\theta_0}`$, E = 2 cos θ<sub>0</sub>, which is the exact value.

### 11.5 References

* [B1] J. Bourgain, *On the Furstenberg measure and density of states for the Anderson–Bernoulli model at small disorder*, J. Anal. Math. 117 (2012), 273–295; read: arXiv:1101.2148v1, 11 January 2011.
* [B2] J. Bourgain, *An application of group expansion to the Anderson–Bernoulli model*, Geom. Funct. Anal. 24 (2014), 49–62; read: arXiv:1307.6867v1, 25 July 2013.
* [HV] E. Hart, B. Virág, *Hölder continuity of the integrated density of states in the one-dimensional Anderson model*, Comm. Math. Phys. 355 (2017), 839–863; read: arXiv:1506.06385v1, 21 June 2015.
* [KPS] T. Krick, L. M. Pardo, M. Sombra, *Sharp estimates for the arithmetic Nullstellensatz*, read: arXiv:math/9911094v1, 14 November 1999, Theorem 1. (Journal version: Duke Math. J. 109 (2001); not seen, journal data from memory.)
* [PS] J. Paik, Y. Shmalo, *Absolute continuity of Furstenberg measures and barycentric subdivision*, arXiv:2612.37168v1, 22 December 2026 (announcement, unrefereed).
* [H1] S. Hokanson, *An entropy criterion for absolute continuity on the real projective line*, and [H2] S. Hokanson, *Site entropy and the regularity of the density of states in the one-dimensional Anderson model*: https://github.com/shok-ing/maths-2026, folders `papers/projective-line-criterion` and `papers/density-of-states-1d`, commit 1c5569b72d8e908de0c614c833179226c501b7ca, 23 December 2026 (UTC); unrefereed, produced by AI systems. [H1] was read in full, of [H2] the introduction and the last section.
* [KK] S. Kittle, C. Kogler, *On L<sup>p</sup> density of self similar measures and Bernoulli Convolutions*, arXiv:2611.17277v1, 12 November 2026 (introduction and Lemma 2.1 read; not used).
* [P262] File `source/hunt-2026-12-29/lit-checks/P262.md` of https://github.com/paatai/bourgain-problems, 29 December 2026 (written by an AI model).

### 11.6 Sources used, files opened, state of checking

*Used in the proof.* [KPS, Theorem 1], quoted with its hypotheses; I read the statement, not its proof. [P262, Section 5]: the proof of Lemmas 3.2 and 3.3 for real parameters; the version for complex parameters is proved in full above. Otherwise only textbook facts (van der Corput's test, Vitali's covering argument, martingale convergence, the strong Markov property, existence of valuation rings, Plancherel's formula).

*Read for background and ideas.* [B1] (Section 0, Theorems 1 and 2), [B2] (Section 0 and the comments in Section 4), [HV] (Theorem 1), [PS], [KK], [H1], [H2]. In the public repository of the problem: the sheets of P183, P263 and P311, the README of P262, and [P262]; besides these only single lines which text searches returned (README, bibliographies). The names of the files in the folders of P319 and P322 there were listed; none of these files was opened.

*Other files.* Of the project's working files, which are not public, the author opened only its instructions and the general rules, and compared this statement with the log of its session.

*State of checking.* I reread every part line by line, and then the assembled text once more. Four proof-reading sub-agents (the same AI model as the author; they worked on a local copy, were told not to open the store, and their logs show no access to it) made a first reading of all sections; they were stopped before a second pass. They reported no mathematical error, and the inaccuracies which they listed are corrected. No human and no other system has checked this text.
