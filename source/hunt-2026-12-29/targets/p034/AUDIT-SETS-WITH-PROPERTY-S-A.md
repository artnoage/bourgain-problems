*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version of `NOTE-SETS-WITH-PROPERTY-S.md`, Sections 0, 3 and 4 and the deduction of Theorem A. The findings F1 to F5 are corrected in the published version; for F5 the heading of Lemma 1 now says "cf.", as the report recommends. sha256 of the original report: c6c1eef2587c7a7dab3bd7d152fb99d5c289f95985fd472709f34ac3cd2919eb.*

# Audit A of `NOTE-SETS-WITH-PROPERTY-S.md`: Sections 0, 3 and 4

(Lemma 1, Proposition 2, Lemmas 3 to 6, deduction of Theorem A.) 30 December 2026.

**Object.** The audited version of the note, 44836 bytes, sha256 3a8c78e98a78f30a7fa981a98008afbfea730db0edca312fdacb5fa2470c70a9 (checked before reading).

**Independence.** I read no other report on this text. The author's own list of corrections was opened only after my verdict on the audited version was written down. The comparison is in Section 7.

## 1. Verdicts

| Item | Verdict | Note |
|---|---|---|
| Section 0: (0.1), (0.2), second sentence of Theorem A | VALID | wording F4 |
| Lemma 1 | VALID WITH MINOR FIXES | F1 |
| Deduction of Theorem A from Lemma 1 and Proposition 2 | VALID WITH MINOR FIXES | F2 |
| Section 4.1, sunflower lemma, (4.1) | VALID | |
| Lemma 3 and tail bound (4.2) | VALID | |
| Lemma 4 | VALID | |
| Section 4.3: (4.6), (a), (b) | VALID | |
| Lemma 5 | VALID | second, independent proof in Section 4; wording F3 |
| Lemma 6 | VALID | |
| Proposition 2 | VALID | |
| Theorem A | VALID | |
| **Part A as a whole** | **VALID WITH MINOR FIXES** | |

There is no gap. Every fix is one line of wording or convention. No estimate, constant or logical step changes.

## 2. Findings

**F1. Lemma 1, definition of $`\delta_{J+1}`$; cosmetic.** For $`J=0`$ the maximum over $`i\le J`$ is over the empty set, because there is no $`p_0`$. Corrected text: add "(for $`J=0`$ the maximum is replaced by $`1`$)". The proof also assumes $`c\in(0,1)`$. Add: "for $`c\ge1`$ there is nothing to prove, because $`N_\delta(F)\le1`$".

**F2. Deduction of Theorem A; cosmetic.** Lemma 1 gives some $`\delta>0`$, but Proposition 2 is stated for $`\delta\in(0,1)`$. Add: "we may take $`\delta<1`$, since $`N_\delta(F)`$ is nondecreasing in $`\delta`$". The number $`c_*`$ uses $`c(1,\rho)`$, which is not defined for the void case $`j=1`$. Add: "put $`c(1,\rho)=1`$ and $`D(1,\rho,C,\delta)=1`$".

**F3. Lemma 5, "any system as in Lemma 4"; cosmetic.** The sets $`c_x`$ enter the definition of $`\sigma`$ but do not occur in Lemma 4. Corrected text: "built from a nonempty $`X'`$, an integer $`d'\ge d_1`$, sets $`P'_x`$ of $`d'`$ pairwise disjoint nonempty subsets of $`Y`$ with at most $`j-1`$ elements, unimodular $`\varepsilon_{xp}`$ with (4.3), and arbitrary sets $`c_x\subset Y`$". The proof uses nothing else. In particular it does not use (4.4) or $`|Y|\le(j-1)|X|`$.

**F4. Section 0, "$`B`$ is quasi-independent if and only if $`W_\rho(B)=1`$"; cosmetic.** Quasi-independence is defined for sets, $`W_\rho`$ for families. For a family it has to mean: $`\langle n\rangle=0`$ only for $`n=0`$. This excludes repetitions, the element $`0`$, and pairs $`b,-b`$.

**F5. Heading of Lemma 1, "equivalent to Lemma 6 of Bourgain's preprint"; attribution, not checked.** Section 9 says "a version of his Lemma 6", which is a different claim. I could not compare: the file in the archive of the IHES could not be opened. The proofs do not depend on this. "Cf. Lemma 6 of ..." would be safe.

Two remarks that need no action:

* In Lemma 4, Case B, $`|X'|=k`$ would suffice in place of $`jk`$.
* For $`b'\neq0`$ the bound in Lemma 5 has a two-line proof with constant $`d'^{-1/2}`$ and without (4.3); see (A) in Section 4.

## 3. Line by line

### 3.1 Section 0

* $`1+\rho\,\mathrm{Re}\,b=\sum_{n\in\{-1,0,1\}}(\rho/2)^{|n|}(nb)`$, also if $`b=0`$ or $`2b=0`$. Multiplying out over the index set gives $`\sum_n(\rho/2)^{|n|}\langle n\rangle`$.
* The coefficient at $`\chi`$ is the sum over all $`n`$ with $`\langle n\rangle=\chi`$. The product is nonnegative because $`\rho\le1`$, so every coefficient is at most the integral $`W_\rho(B)`$. This is (0.1). It does not use that the $`b_i`$ are different or nonzero.
* (0.2): split $`n'=(n,m)`$. The value $`m=1`$ needs $`\langle n\rangle=-\gamma`$, and $`m=-1`$ needs $`\langle n\rangle=\gamma`$.
* Examples: $`W_\rho((0))=1+\rho`$; $`W_\rho((b,b))=W_\rho((b,-b))=1+\rho^2/2`$ if $`2b\ne0`$.
* Second sentence of Theorem A: $`\gamma+\langle n\rangle`$ is a word of length $`|n|+1`$ of $`(B,\gamma)`$, $`W_1(B,\gamma)\le2`$, and $`|B|+1\le2|B|`$. So $`K_r=2K(\Lambda,r+1,1,2)`$ works.

### 3.2 Lemma 1

* **Quantifiers.** The negation is: for every pair $`(\delta,\Phi)`$ there is a bad finite $`F\subset\Lambda\setminus\Phi`$. The construction uses it in this form, with $`\delta_{J+1}`$ and $`\Phi_{J+1}`$ fixed together.
* **Convolution.** $`\int p\,d(\nu*k)=\sum_\gamma\hat p(\gamma)\hat\nu(-\gamma)\hat k(-\gamma)`$, so $`-F`$ is the right finite set (closeness relative to $`\|\hat p\|_{\ell^1}`$). Since $`k\ge0`$ and $`\int k=1`$, we have $`|\hat k|\le1`$, and the bound $`\delta`$ off $`0`$ stays true. Such $`k`$ exist on every compact abelian group, because only the finitely generated group generated by $`F`$ matters.
* **Choice of $`t`$.** The mean over $`t`$ of $`\int G_Jp_tg_t`$ is $`\int G_J\cdot\int pg`$, a real number larger than $`c\int G_J`$.
* **Transforms.** The difference formula uses $`\hat g_t(0)=1`$. The differences are at most $`c2^{-J-4}`$, with sum $`c/8`$. So $`\hat G_J(0)\in[1-c/8,1+c/8]`$, and the limit is a uniform limit of finitely supported functions, hence in $`c_0(\Gamma)`$.
* **No metrizability.** $`M(G)=C(G)^*`$ and the masses are bounded, so there is a weak* limit point. Its transform is the uniform limit.
* **Lower bound.** $`\mathrm{Re}\int p_jG_j\ge c\int G_{j-1}\ge c/2`$. The later changes add up to at most $`c/16`$, because $`\delta_{J+1}`$ contains $`\|\hat p_i\|_{\ell^1}`$ for all $`i\le J`$.
* **Use of (S).** It is applied to $`\tilde\mu\ge0`$, whose transform is $`\hat\mu(-\gamma)\in c_0(\Gamma)`$. Then $`\int p_jd\mu=\int f(x)p_j(-x)dx`$. The $`F_j`$ are pairwise disjoint because $`\Phi_{J+1}\supset F_1\cup\dots\cup F_J`$. For large $`j`$ this gives at most $`c/8`$, against more than $`c/4`$.
* $`\Phi`$ is finite and contained in $`\Lambda`$. If $`0\in\Lambda`$ and $`c<1`$, then automatically $`0\in\Phi`$, since $`N_\delta(\{0\})=1`$.

### 3.3 Theorem A from Proposition 2

* $`(\Lambda\setminus\Phi)\cap[B]_r`$ has more than $`(K-|\Phi|)|B|`$ elements.
* For fixed $`g`$ with $`|n^g|=j`$ the event has probability $`(j!/j^j)\,2^{-j}`$.
* For a surviving $`g`$, $`n^g`$ equals $`s`$ on its support $`e`$. So $`e`$ determines $`g`$, and different $`g`$ give different $`e`$. $`\kappa`$ is injective on $`e`$ and $`|e|=j`$, so $`e`$ is a transversal, and $`\gamma_e=\sum_{i\in e}s_ib_i=g`$.
* $`W_\rho(V)=W_\rho(B)`$ and $`|V|=|I|=|B|`$, also with repetitions.
* There is no circle: $`c(j,\rho)`$ does not depend on $`\delta`$. The order is $`c_*`$, then $`(\delta,\Phi)`$, then $`D_*`$, then $`K`$. So $`K`$ depends on $`\Lambda`$ only through $`\delta`$ and $`|\Phi|`$, and not on $`B`$.
* For $`r=1`$ only $`j=1`$ occurs, and $`|ℋ|>|V|`$ is impossible.

### 3.4 Section 4.1

* Each vertex is removed at most once, together with at most $`D`$ edges. So an edge survives, and every remaining vertex has more than $`D`$ edges.
* Each edge meets each class, so all $`V'\cap V_i`$ are nonempty. The largest one gives $`|Y|\le(j-1)|X|`$.
* The sets $`e\setminus\{x\}`$ are distinct, have $`j-1`$ elements and lie in $`Y`$.
* The proof of the sunflower lemma is complete. The base is $`k=1`$, and the sets stay distinct after the common point is removed.
* Two different sets of equal size are not contained in each other, so no petal is empty.
* $`c_x`$ may be empty (always for $`j=2`$). Then $`c_x(y)=1`$ and nothing changes.

### 3.5 Lemma 3 and (4.2)

* $`|R|`$ is convex in each variable, so the maximum over $`Q^N`$ is attained at the corners. The inradius of $`Q`$ is $`2^{-1/2}`$. $`q^*`$ is a polynomial with $`|q^*|\le2^{j/2}m_*`$ on $`|t|=2^{1/2}`$, and $`q^*(1)=R(\zeta)`$. The constant $`2^{j/2}`$ is right.
* $`𝔼e^{\lambda\mathrm{Re}\zeta}=I_0(\lambda)\le e^{\lambda^2/4}`$, and $`\lambda=2s/n`$ gives $`e^{-s^2/n}`$. If $`|z|\ge s`$, one of $`\pm\mathrm{Re}\,z,\pm\mathrm{Im}\,z`$ is at least $`s/\sqrt2`$. This gives (4.2).

### 3.6 Lemma 4

* **(4.5).** $`R`$ has $`|X_1|+|Y_1|\le j|X_1|`$ variables, so there are at most $`4^{j|X_1|}`$ points. At a fixed point $`R`$ is a sum of $`d_2|X_1|`$ independent uniform terms, and $`s=A\sqrt{d_2}|X_1|`$ gives $`s^2/(2n)=A^2|X_1|/2`$. With the chosen $`A`$ the failure probability is at most $`4\cdot16^{-|X_1|}\le1/4`$. This is the Kahane–Salem–Zygmund inequality in $`j|X_1|`$ variables, which confirms the order of magnitude.
* **Is $`|Y_1|\le(j-1)|X_1|`$?** Yes, in both cases. In Case A, $`Y_1\subset Y`$ and $`X_1=X`$, and $`|Y|\le(j-1)|X|`$ is a hypothesis of the lemma that 4.1 provides. In Case B, $`Y_1`$ is the union of $`k`$ petals, with at most $`(j-1)k`$ points, and $`|X'|=jk\ge k`$.
* **Case A.** Here $`n=|P_x\cap P_{x'}|\le d`$. The products for different $`p`$ use different variables, so they are independent and uniform. At most $`|X|M/2`$ pairs give at most $`2|X|e^{-3\delta_1^2d/8}`$ expected failures. By Markov's inequality both events hold together with probability at least $`1/2`$. Removing one point of each bad pair leaves at least $`\frac34|X|`$ points.
* **Case B.** $`|P_x\cap P_{x_0}|\ge a`$ because it is an integer, and $`a-k+1>\theta d/2`$. The mean over $`Q`$ gives $`M\binom ak/\binom dk\ge M(\theta/2)^k`$, and $`k\le\theta d/2+1`$ gives the stated exponent. The union bound over all pairs in $`X'`$ and (4.5) hold together with probability at least $`1/2`$.
* **Order of choice.** $`\theta`$ depends on $`\delta_1`$ only. With $`k=\lceil\theta d/2\rceil`$ the conditions on $`d`$ are $`2e^{-3\delta_1^2d/8}\le\frac1{16}`$, $`e^{3\delta_1^2d/32-\log(2/\theta)}\ge jk`$, $`2(jk)^2e^{-\delta_1^2k/2}\le\frac14`$, $`k\ge d_1`$ and $`d\ge2`$. All hold for all large $`d`$. $`M`$ is defined from $`d`$. There is no circle, and $`C_j=\frac43C'_j`$ depends on $`j`$ only.

### 3.7 Section 4.3

* The petals of $`P'_x`$ are nonempty and pairwise disjoint, so the functions $`\varepsilon_{xp}p(y)`$ are independent and uniform on $`𝕋`$. Orthogonality of the monomials gives (4.6).
* In (b) the integration over $`z`$ leaves $`\frac12\overline{c_x\psi(S_x)}`$, with $`|c_x|=1`$ and $`S\overline{\psi(S)}=\min(|S|,|S|^2)`$. The inequality $`\min(s,s^2)\ge s^2-s^4/4`$ is right, and $`1-\frac24=\frac12`$ is right.

### 3.8 Lemma 5, the proof in the text

* **(4.7).** The sign $`-a_x`$ is right. Exponents $`n_v`$ of $`y_v`$ outside $`\{-1,0,1\}`$ only change $`b'`$, and $`|a_x|\ge2`$ gives $`0`$.
* **Reduction to $`|I|<r_0`$.** Each $`z_x`$-integral has modulus at most $`\frac12`$.
* **Step 1.** $`L`$ is holomorphic in $`\mathrm{Re}\,s>-\alpha`$ and $`0`$ is an interior point, so $`L=0`$. The functions $`e^{-kt}`$, $`k\ge1`$, are real, separate points, have no common zero, and their span is an algebra. So $`k\ge1`$ is enough for density in $`C_0[0,\infty)`$. The constant $`\frac43`$ comes from $`2\alpha r_0=\frac14`$.
* **Step 2.** There are at most $`r_0`$ factors with $`L^{r_0}`$-norm at most $`2`$ on a probability space. $`r_0,\eta_0,P`$ depend on $`\delta_2`$ only.
* **Step 3, count.** The first petal of a free component has $`d'`$ choices. Each further petal of the tree contains one of at most $`j-1`$ given points, and a point lies in at most one petal of $`P'_x`$. In a component that is not free, one petal contains a point of $`\mathrm{supp}\,b`$, with at most $`m(j-1)`$ choices. So there are at most $`C(m,j)d'^f`$ tuples.
* **Step 3, $`f=m/2`$.** All components are free pairs, so $`b=0`$, the two petals are equal and the signs are opposite. Dropping the disjointness costs $`C(m,j)d'^{m/2-1}`$ choices. Since $`\alpha_x\ne\beta_x`$, every matching contains a pair with $`x(\tau)\ne x(\tau')`$, both in $`I`$. So (4.3) is used only for $`x\ne x'`$ in $`I`$.

### 3.9 Lemma 6

* $`\widehat{N^t}(\chi)`$ is the sum over all $`n`$ with $`\langle n\rangle=\chi`$. Each integral with $`n\ne0`$ has modulus at most $`\delta_2`$, and the weights add up to at most $`W_\rho(V_0)`$ by (0.1). So the bound is right for several representations, and the relations in $`V_0`$ enter only here.
* The pairing picks $`\langle n\rangle=-\gamma_e`$. After $`n\to-n`$ the mean over $`t`$ is $`1`$ for $`n=𝟏_e`$ and $`0`$ for every other $`n`$, also for those with the same character.

### 3.10 End of the proof of Proposition 2

* $`W_\rho(V_0)\le W_\rho(V)`$ since all terms are nonnegative. The normalisation gives $`(\delta/2)/(1/2)=\delta`$.
* The norm bound holds for every $`t`$, and the lower bound for some $`t`$. So $`c=(\rho/2)^j/(6C_j)`$, which does not depend on $`C`$ or $`\delta`$.
* Several $`e`$ with the same $`\gamma_e`$ do no harm. Their coefficients in $`p^t`$ are added, the spectrum stays in $`F`$, the norm is bounded on the torus, and (b) is a statement on the torus.

### 3.11 General points

* Chain of constants: $`c_*(r,\rho)\to(\delta,\Phi)\to\delta_2=\delta/(2C)\to r_0,\eta_0,P\to(\delta_1,d_1)\to\theta\to d\to D\to K`$. No constant is used before it is chosen. None of those in Section 4 depends on $`|V|`$, $`G`$ or $`t`$.
* I found no unstated smallness or genericity assumption and no sentence in Sections 3 and 4 that is stronger than its proof, apart from the attribution in F5.
* The quoted theorems (Erdős–Rado, Hahn–Banach, Stone–Weierstrass, maximum principle) are used with their hypotheses.

## 4. The critical step: a second proof of Lemma 5

This proof uses neither moments nor polynomial approximation. Let $`I`$ be the set in (4.7), $`k=|I|\ge1`$, $`𝔼`$ the mean over $`y\in𝕋^Y`$, $`\sigma_x=-a_x`$ and $`c_{xx'}=\frac1{d'}\sum_{p\in P'_x\cap P'_{x'}}\varepsilon_{xp}\overline{\varepsilon_{x'p}}`$. So $`c_{xx}=1`$ and $`|c_{xx'}|\le\delta_1`$ for $`x\ne x'`$.

**(A) Bounded differences.** Let $`|\Phi(s)-\Phi(s')|\le L\sum_{x\in I}|s_x-s'_x|`$ on $`ℂ^I`$, and let $`b\inℤ^Y`$, $`b\ne0`$. Then $`|𝔼\,y^b\Phi(S)|\le2kL\,d'^{-1/2}`$.

*Proof.* Take $`v`$ with $`b_v\ne0`$, and let $`𝔼_v`$ be the mean over $`y_v`$. Then $`𝔼\,y^b\,𝔼_v\Phi(S)=0`$. If only $`y_v`$ changes, then in $`S_x`$ at most one term changes, namely the petal of $`P'_x`$ that contains $`v`$. So $`S_x`$ moves by at most $`2d'^{-1/2}`$, and $`|\Phi(S)-𝔼_v\Phi(S)|\le2kL\,d'^{-1/2}`$. $`\square`$

**Case $`b'\ne0`$.** $`\psi`$ is the metric projection of $`ℂ`$ onto the closed unit disc, so it is $`1`$-Lipschitz, and $`|\psi|\le1`$. Hence $`\prod_{x\in I}\psi(s_x)^{(\sigma_x)}`$ satisfies the hypothesis with $`L=1`$. So (4.7) is at most $`2^{-k}\cdot2k\,d'^{-1/2}\le d'^{-1/2}`$, for every $`I`$, and (4.3) is not needed.

**Case $`b'=0`$, $`k=1`$.** Choose one point in every petal of $`P'_x`$ and multiply these coordinates by $`\zeta\in𝕋`$. This maps $`S_x`$ to $`\zeta S_x`$, so $`𝔼\,\psi(S_x)=0`$.

**Case $`b'=0`$, $`2\le k<r_0`$.** For $`\eta\in(0,1)`$ let $`\omega_\eta`$ be smooth with values in $`(0,1]`$, equal to $`\omega`$ outside $`(1-\eta,1+\eta)`$, and $`|\omega_\eta-\omega|\le\eta`$. Put $`\psi_\eta(s)=s\,\omega_\eta(|s|^2)`$; then $`|\psi-\psi_\eta|\le2\eta`$ and $`|\psi_\eta|\le2`$. Put
```math
u(t)=\int_0^\infty\omega_\eta(t+\tau)e^{-\tau}d\tau,\qquad U(s)=u(|s|^2).
```
Integration by parts gives $`u'=u-\omega_\eta`$. With $`\bar\partial=\partial/\partial\bar s`$ this means $`\bar\partial U=s\,u'(|s|^2)=sU-\psi_\eta`$. Since $`\omega_\eta^{(i)}(t)=O((1+t)^{-1/2-i})`$ for $`i\le2`$, $`U`$ is bounded, and $`U,\psi_\eta`$ have bounded first and second derivatives.

Fix $`x_0\in I`$. By complex conjugation we may assume $`\sigma_{x_0}=1`$. Put $`H(s)=U(s_{x_0})\prod_{x\in I,\,x\ne x_0}\psi_\eta(s_x)^{(\sigma_x)}`$. This function and its derivatives of order at most $`2`$ are bounded by some $`A=A(\eta,k)`$, and
```math
\prod_{x\in I}\psi_\eta(s_x)^{(\sigma_x)}=s_{x_0}H(s)-\bar\partial_{x_0}H(s).\qquad(1)
```

Let $`p\in P'_{x_0}`$. For $`x\in I`$ let $`r_x`$ be the part of $`S_x`$ that comes from the petals $`q\in P'_x`$ with $`q\cap p\ne\emptyset`$. There are at most $`j-1`$ of them, so $`|r_x|\le(j-1)d'^{-1/2}`$. The vector $`S-r`$ does not depend on the coordinates $`y_v`$, $`v\in p`$, so $`𝔼\,p(y)H(S-r)=0`$. Taylor's formula gives
```math
𝔼\,p\,H(S)=\frac1{\sqrt{d'}}\sum_{x\in I}\ \sum_{q\in P'_x,\,q\cap p\ne\emptyset}\Bigl(\varepsilon_{xq}\,𝔼\,p\,q\,\partial_xH(S)+\overline{\varepsilon_{xq}}\,𝔼\,p\,\bar q\,\bar\partial_xH(S)\Bigr)+O\Bigl(\frac{C(k,j)A}{d'}\Bigr).
```
The monomial $`p\,q`$ is never constant, and $`p\,\bar q`$ is constant only for $`q=p`$. By (A), applied to the Lipschitz functions $`\partial_xH`$ and $`\bar\partial_xH`$, all terms with a nonconstant monomial are $`O(C(k,j)A/d')`$ together. So
```math
𝔼\,p\,H(S)=\frac1{\sqrt{d'}}\sum_{x\in I:\,p\in P'_x}\overline{\varepsilon_{xp}}\;𝔼\,\bar\partial_xH(S)+O\Bigl(\frac{C(k,j)A}{d'}\Bigr).
```
Multiply by $`d'^{-1/2}\varepsilon_{x_0p}`$ and add over the $`d'`$ petals $`p\in P'_{x_0}`$:
```math
𝔼\,S_{x_0}H(S)=\sum_{x\in I}c_{x_0x}\,𝔼\,\bar\partial_xH(S)+O\bigl(C(k,j)A\,d'^{-1/2}\bigr).\qquad(2)
```
The term $`x=x_0`$ has coefficient $`1`$ and cancels in (1). By (4.3), $`|𝔼\prod_x\psi_\eta(S_x)^{(\sigma_x)}|\le kA\delta_1+C(k,j)A\,d'^{-1/2}`$. Replacing $`\psi_\eta`$ by $`\psi`$ costs at most $`k2^k\eta`$.

Choose $`\eta`$ with $`r_02^{r_0}\eta\le\delta_2/2`$, then $`\delta_1`$ small and $`d_1`$ large. This proves Lemma 5 with the same dependence of the constants. $`\square`$

Both proofs use the same facts: petals are nonempty, the petals of one $`x`$ are disjoint and have at most $`j-1`$ points, and (4.3) holds for $`x\ne x'`$.

## 5. Numerical tests

These are evidence, not proof. The programs are in `checks/audit-a`. No test contradicted the text.

* **t0, exact.** 700 random families in 7 groups, with repetitions, $`0`$ and pairs $`b,-b`$: (0.1), (0.2), $`W(V)=W(B)`$ and $`\gamma+[B]_r\subset[(B,\gamma)]_{r+1}`$. In 104 small cases of the deduction of Theorem A the average over all $`(\kappa,s)`$ is exactly $`j!/(2j)^j`$, and the supports are distinct transversals.
* **t1.** Lemma 3: worst ratios found 1.06 to 1.13, allowed 1.41 to 2.83. Also (4.2), (4.6) (exact for $`k\le8`$) and the inequality in (b).
* **t2.** Section 4.1 executed literally on 345 random and 188 structured hypergraphs, $`j=2,3,4`$, with empty and with nonempty kernels.
* **t3, exact.** (4.9) for $`m\le6`$ and petals with 1 to 3 points. The quotient of the largest coefficient and $`\delta_1+d'^{-1/2}`$ stays below 2.
* **t4, Monte Carlo.** Coefficients of $`\sigma`$ for $`d'=4,16,64`$ and $`|I|\le3`$. For $`b\ne0`$ they are below $`2|I|d'^{-1/2}`$; for $`b=0`$ they have the size of the correlation.
* **t5, Monte Carlo.** The identity $`\psi=sU-\bar\partial U`$ up to $`10^{-16}`$, and formulas (1) and (2) combined for $`|I|=2,4`$: the error decreases as $`d'`$ grows.
* **t6, Lemma 6.** 75 families with relations and repetitions in $`ℤ_9`$, $`ℤ_2^4`$, $`ℤ_4\timesℤ_3`$: the averaged identity holds up to $`2\cdot10^{-16}`$, and all coefficient bounds hold.
* **t6, Proposition 2 for $`j=2`$.** Walsh functions, complete and random bipartite graphs, all $`2^{|X|+|Y|}`$ coefficients. From $`(|X|,|Y|,\deg)=(3,4,4)`$ to $`(8,12,12)`$ the largest coefficient off $`0`$ falls from 0.099 to 0.056. The ratio $`|\int p^tN^t|/\|p^t\|_\infty`$ stays between 0.09 and 0.15; the text claims 0.0047.
* **t7.** Petals of different $`x`$ that overlap only partially. Proposition 2 for $`j=3`$ with Walsh functions, with and without kernels: the ratio is between 0.047 and 0.069; the text claims 0.0015.

## 6. Not checked

* Sections 1, 2 and 5 to 9, except the second sentence of Theorem A and, for item 11 below, the proof of Corollary C.
* The comparison of Lemma 1 with Lemma 6 of the IHES preprint, and all statements about what is due to Bourgain (the source was not available to me). The definition of (S) in the text agrees with the quotation from the preprint in the file `problems/p034-pigno-saeki-problem-b0-forces-sidon/problem.tex` of this collection.

## 7. Comparison with the author's own list of corrections, items 7 to 12

(The list is not published. These items are carried out in the published version.)

* **Item 7** (maximum replaced by $`1`$ for $`J=0`$): right, same as F1. Missing only the trivial remark that $`c\ge1`$ needs no proof.
* **Item 8** ($`\delta<1`$ by monotonicity; $`c(1,\rho)=D(1,\rho,C,\delta)=1`$): right, same as F2. Nothing missing.
* **Item 9** (arbitrary sets $`c_x\subset Y`$): right, since $`c_x(y)`$ is a monomial and is absorbed in $`y^{b'}`$. Better to list also what "as in Lemma 4" means, see F3.
* **Item 10** (quasi-independent families): right, for every $`\rho\in(0,1]`$; the words $`(1,-1)`$ and $`(1,1)`$ exclude $`b_i=\pm b_k`$. Nothing missing.
* **Item 11** ($`K=K(\Lambda,2,1,1)`$, $`\eta\le1`$, value of $`N`$): right; I re-derived (i) and (ii) of Section 5. For $`\eta\le1`$ the maximum is always the second number, $`q(2/\eta)^q`$. Nothing missing.
* **Item 12** ($`K_r=2K(\Lambda,r+1,1,2)`$): right; it uses that $`B`$ is not empty and that $`W_1(B,\gamma)\le2`$. Nothing missing.

All my findings on part A are in the author's list, except the remark on $`c\ge1`$ and the explicit list in F3. F5 is treated in item 3 there; I cannot confirm that new wording without the source.
