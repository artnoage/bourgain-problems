*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version of `NOTE-COTYPE-STRIPS.md`, all sections. All findings are carried out in the published version; the remark F5 is Remark (5.4) there, with the proof of Section 4.6. sha256 of the original report: 43de7b6191a820b4090e92fe222261898b132919a101df7ff11ede9730091ea8.*

*Display version of 31 December 2026: the formulas are written in the form that GitHub shows without damage. The content is unchanged.*

# Audit of `NOTE-COTYPE-STRIPS.md` (cotype 2 of the Lipschitz-free space over [0,1]×𝒞)

(written by an AI system; 30 December 2026)

**Result.** The proof is correct. I found no gap and no mathematical error in Theorem H, Corollary (a), (b), (c), Lemma 0, or in any lemma on the way. There are five editorial findings (F1–F5); none of them concerns a proof.

**Object.** The audited version of the note, 55838 bytes, sha256 `9b5f787f7a768af0b8b63fc265b008a27118b81d6c29f6cf60ecfcdae7c852a0` (checked, it agrees). From `NOTE-LIPSCHITZ-INTERVAL-CANTOR.md` ([S], audited version, sha256 `fa0025269725d9dac07dd6d61938987d471f47ba47ee419818d10734e7ee3bd7`) I checked only what is quoted, Lemma 0.3. "l." means a line number of the audited version; the published version has other line numbers.

**Method.** Complete readings with every display recomputed by hand; a second derivation of the critical steps (Section 4); exact rational arithmetic for the identities; linear and convex programming for both sides of (H); the complete test function of Section 3 on nearly extremal examples; a literature search. I did not open any other report on this text.

## 1. Verdicts

| statement | verdict |
|---|---|
| Lemma 0 (Gaussian to Rademacher averages) | VALID |
| Theorem H | VALID |
| Corollary (a) | VALID |
| Corollary (b) | VALID |
| Corollary (c), with the quoted part of [S, Lemma 0.3] | VALID |
| Reductions of Section 0, formula (0.1) | VALID |
| Section 1: (1.1), measurable choice of $`\mu_\xi`$, (1.2)–(1.6) | VALID |
| Lemma 1 (energy) | VALID |
| Lemma 2 (exceptional strands) | VALID |
| Lemma 3 (transitions) | VALID |
| Lemma 4 (variation of the exceptional flux) | VALID |
| Lemma 5 (energy of the truncated densities) | VALID |
| Section 3: (3.1)–(3.4) | VALID |
| Proposition 6, with (4.1)–(4.3) and 4.2 | VALID |
| Sections 5, 6, 7 and the comments in Section 0 (remarks, credits) | VALID WITH MINOR FIXES |
| **The text as a whole** | **VALID WITH MINOR FIXES** |

The verdicts rest on the check by hand. The numerical tests are only a control.

## 2. Findings

**F1 (l. 29; very minor).**

(i) "$`K(D,\alpha)\to\infty`$ for $`\alpha\to1`$" is shown only for the constant that the *proof* gives. For the best constant it is not known: if it stayed bounded for $`Y=ℝ`$ and $`\alpha\to1`$, then (H) would follow for $`ℝ^2`$ (take finitely supported $`y_i`$ in $`[0,1]^2`$, where $`|s|\le|s|^\alpha`$, and let $`\alpha\to1`$), and $`ℱ(ℝ^2)`$ would have cotype 2.

(ii) "An open problem that goes back to Bourgain" should say which problem. According to Andoni–Naor–Neiman (arXiv:1509.08677v1, Section 1.5) Bourgain asked about *finite* cotype. (The introduction of arXiv:2609.31542v1 speaks of "determining the cotype".)

*Corrected text:* "Whether $`ℱ(ℝ^d)`$, $`d\ge2`$, has cotype 2, or any finite cotype at all, is open; the question of finite cotype goes back to Bourgain. It is not decided here: the constant $`K(D,\alpha)`$ given by our proof tends to $`\infty`$ for $`\alpha\to1`$."

**F2 (l. 538–541; credits; minor).** Three references are missing.

(i) arXiv:2612.21110v1 is quoted for Laakso graphs only. Its Theorem 1.3 gives cotype 2, with the same constant, for *all* graphs with two distinguished vertices $`s,t`$ such that every edge is on a simple path from $`s`$ to $`t`$ and all these paths have the same length. This is the nearest known result, so the reader should be told how [0,1]×𝒞 is related to it. I found no reduction of Theorem H to that theorem, and the natural attempt fails (4.7). I do not claim that there is none.

(ii) T. Kania and J. Kąkol, arXiv:2610.36194v1 (26 October 2026), Theorem A: for an uncountable compact $`𝒦`$ the space $`ℱ([0,1]\times𝒦)`$ is isomorphic to no subspace of an $`L_1`$-space. So Theorem H is not a consequence of an embedding into $`L_1`$. [S] quotes this paper, the text does not.

(iii) Lemma 0 is exactly the inequality $`C_2(\mathrm{Id}_E)\le c_0\tilde C_2(\mathrm{Id}_E)(1+\ln\tilde C_2(\mathrm{Id}_E))^{1/2}`$ that M. Defant and M. Junge, arXiv:math/9302207v1 (4 February 1993), proof of Theorem 3, call well known.

*Text to add in Section 7:* "By Theorem 1.3 of arXiv:2612.21110v1 the same holds for all graphs with two distinguished vertices $`s,t`$ such that every edge is on a simple path from $`s`$ to $`t`$ and all these paths have the same length; we know no reduction of Theorem H to this theorem. For uncountable compact $`𝒞`$ the space $`ℱ([0,1]\times𝒞)`$ is not isomorphic to a subspace of an $`L_1`$-space (T. Kania, J. Kąkol, arXiv:2610.36194v1, Theorem A). Lemma 0 is Theorem 3.9 in G. Pisier, *Factorization of linear operators and geometry of Banach spaces*, CBMS 60 (1986), as quoted by M. Defant and M. Junge, arXiv:math/9302207v1, proof of Theorem 3."

**F3 (l. 359; clarification; very minor).** "The slopes of $`U_\xi`$ are not bounded": on a given finite space they are bounded for fixed $`\xi`$; what fails is a bound $`CA`$.

*Corrected text:* "(There is no bound $`CA`$ for $`\partial_tU_\xi`$: already for $`k_1=1`$ the slopes can be of the order $`Ar_1/\tau`$ for large $`|\xi|`$. This is not needed: only (3.1), $`|Z_c|\le2A`$ and $`\langle U_\xi,T_\xi\rangle=0`$ are used.)"

**F4 (trivial conventions).**

* l. 27 and 69: define the doubling constant (every ball of radius $`r`$ is covered by $`D`$ balls of radius $`r/2`$); with this definition $`D^2`$ for subsets is right.
* l. 117: "otherwise there is nothing to prove" for $`M>\Pi`$ uses $`K\ge1`$.
* l. 437: put $`a_{b'}=1`$ if $`𝖣Y_{b'}=0`$.
* l. 527: "The only place where …", and then several places are named; write "The only places".

**F5 (optional remark, not an error).** The text does not say what (H) means. $`\Pi`$ is the nuclear norm of the operator $`u:\ell_2^n\toℱ`$, $`ue_i=y_i`$, and (H) says that it is at most $`K\,𝔼\|\sum\xi_iue_i\|`$. This is equivalent to the statement that $`ℱ([0,1]\times𝒞)`$ is a *GT space of cotype 2*, with absolute constants (GT: every bounded operator to a Hilbert space is 1-summing; P. Lefèvre, D. Li, Colloq. Math. 89 (2001), Definition 1.3). So more than cotype 2 is proved; the proof is in 4.6. Also (b) holds in a stronger form with the same proof: $`VJ`$ is a Hilbert–Schmidt operator with $`\|VJ\|_{HS}\le2K\|V\|\|J\|`$ (use $`\alpha_iy_i`$ in place of $`y_i`$ and take the supremum over $`|\alpha|\le1`$).

## 3. Record of the check, in ten groups of questions

### (a) Lemma 0

Correct, also for large $`K`$.

* *Step 1.* The hypothesis is applied to $`\Sigma_1,\dots,\Sigma_q`$ for fixed labels and signs. Then $`\sum_j\xi'_j\Sigma_j=\sum_i\xi'_{\mathrm{label}(i)}\varsigma_iy_i`$, and the contraction principle is applied for fixed $`\xi'`$ and fixed labels. The random coefficients are independent of the signs $`\varsigma_i`$; this is all that is needed.
* *Step 2.* For $`\vartheta\le\frac12`$ and $`q=\lfloor1/\vartheta\rfloor\ge2`$ we have $`q\ge1/\vartheta-1\ge1/(2\vartheta)`$, so $`\vartheta\le1/q\le2\vartheta`$.
* *Step 3.* $`𝒜_l`$ depends only on the $`|\xi_i|`$, hence it is independent of the signs. $`2\exp(-4^ls^2/2)\le2e^{-2}<\frac12`$ for $`s\ge2`$. The derivative of $`\vartheta(1+\log(1/\vartheta))`$ is $`\log(1/\vartheta)\ge0`$. The sum over $`l`$ is at most $`C\exp(-s^2/8)`$. For $`s=4(1+\log K)^{1/2}`$ we have $`K\exp(-s^2/8)=e^{-2}/K`$.
* *The order* $`CK(1+\log K)^{1/2}`$ is right and cannot be improved in general: $`\ell_\infty^N`$ has a Gaussian cotype 2 constant $`\le C(N/\log N)^{1/2}`$ and a Rademacher constant $`\ge N^{1/2}`$ (unit vectors).
* *Comparison.* It is Pisier's inequality, see F2 (iii). For operators from $`C(L)`$ the Rademacher constant is equivalent to the Gaussian constant plus the (2,1)-summing norm, without a logarithm (M. Talagrand, arXiv:math/9406216v1, Theorem 1.5; earlier S. J. Montgomery-Smith, M. Talagrand, arXiv:math/9201207v2). For operators between general spaces this fails by a factor $`(\log n)^{1/2}`$ (X. Wu, arXiv:2609.19731v1, Theorem 1.1). None of this contradicts Lemma 0, which is about identity maps: Step 1 uses the hypothesis for the sums $`\Sigma_j`$ in the *same* space. The books of N. Tomczak-Jaegermann and G. Pisier are not openly available; I did not read them.

### (b) Corollary (b) and Corollary (c)

*(b)* If the spectral projection of $`|VJ|`$ for $`(s,\infty)`$ had rank $`<n`$, then $`a_n(VJ)\le s`$. Its range is contained in the initial space of the partial isometry ($`s\ge0`$), so $`\langle VJ𝐡_i,𝐡_i'\rangle=\langle|VJ|𝐡_i,𝐡_i\rangle\ge s`$. Local reflexivity is used for a finite-dimensional subspace of $`ℱ^{**}`$ and finitely many elements $`J𝐡_l\inℱ^*`$, with the constant $`2>1`$: correct. $`𝔼\|\sum\xi_iy_i\|\le2\|V\|\,𝔼|\xi|\le2\|V\|n^{1/2}`$. Last statement: $`V=J^{-1}P`$, $`\|V\|\|J\|\le K_1K_2`$, $`a_n(\mathrm{id}_{\ell_2^n})=1`$: correct.

*(c)* The direction of every inequality is right.

* Since $`\rho_1^\alpha\le d_\omega`$, a 1-Lipschitz map for $`\mathrm{dist}`$ is 1-Lipschitz for $`\mathrm{dist}_\omega`$; so Theorem H is applied to the *same* $`f`$ for every $`\omega`$.
* Since $`𝔼_\omega d_\omega\le K_1\rho_1^\alpha`$ and $`K_1\ge1`$, we get $`𝔼_\omega\|y\|_\omega\le K_1\|y\|`$, first for the fixed vector $`y=\sum_i\xi_iy_i`$, then in the mean over $`\xi`$.
* Density, the scaling (metric times $`\sigma`$, $`\rho_1=\sigma^{1/\alpha}\rho`$) and the retraction onto $`I_1`$ are correct.
* The constant $`K\cdot K_1(D,\alpha)`$ depends only on $`D`$ (through $`D^2`$) and $`\alpha`$, not on the finite set.
* I recomputed the used part of [S, Lemma 0.3]: separation probability $`\le8D^32^j\rho`$ for one partition and $`\le16D^32^j\rho`$ for the refinement; $`𝔼 d_\omega\le\bigl[(1-2^{-\alpha})^{-1}+32D^32^{1-\alpha}/(2^{1-\alpha}-1)\bigr]\rho^\alpha`$ (with $`D^2`$ for $`D`$ in the application).

### (c) Reductions and (0.1)

All correct.

* *Finite sets:* $`\Pi(𝒳)\le\Pi(𝒳')`$ and $`M(𝒳)=M(𝒳')`$ is the direction that is needed; a Lipschitz extension of $`\ell_2^n`$-valued maps is not used.
* *Dyadic distances:* the factor 2, once.
* *Longer interval:* the retraction $`\min(t,1)`$.
* *Finer grid:* affine interpolation keeps the slopes $`\le1`$ and the horizontal increments $`\le d(c,c')`$ (convex combinations), and dist is the path metric.
* *One point:* $`\Pi=(\pi/2)^{1/2}M`$.
* *(0.1):* the end points of an edge of length $`r_{k_0}`$ are in different cells of $`𝒬_k`$ exactly for $`k\ge k_0`$, and then the edge is in $`\partial b`$ for exactly two cells $`b\in𝒬_k`$; $`\sum_{k\ge k_0}2r_k\le4r_{k_0}`$. The jump of $`N(\cdot,b)`$ at a grid time is the inflow (test with $`𝟏_b`$ times a hat function), also at the times $`0`$ and $`L_0`$.

### (d) Section 1

* *(1.1).* The functional $`f\mapsto\sum\langle f_i,y_i\rangle`$ has the norm $`\Pi`$ on a subspace of $`\ell_\infty(𝒮;\ell_2^n)`$, $`𝒮`$ = intervals and horizontal edges. Its Hahn–Banach extension is an element of $`\ell_1(𝒮;\ell_2^n)`$, that is, a vector current with $`|v|=\Pi`$. The coordinates represent the $`y_i`$ (test with $`f=(0,\dots,h,\dots,0)`$).
* *Measurability.* The minimiser of $`|T|+s|T|_2^2`$ on an affine space that depends linearly on $`\xi`$ is unique and continuous in $`\xi`$; for $`s\downarrow0`$ it converges to the minimiser of $`|T|`$ with the least Euclidean norm. So this one is a Borel function of $`\xi`$.
* *$`T_\xi`$ is closed*, since $`\langle f,\langle\xi,v\rangle\rangle=\sum\xi_i\langle f,y_i\rangle`$.
* *(1.2).* $`\sum_b\beta_b=\sum_{k<k_1}\bigl(\sum_{𝒬_{k+1}}\nu-\sum_{𝒬_k}\nu\bigr)=\sum_c\nu_c-\nu_{𝒞}`$. *(1.3)* is (0.1) under the expectation.
* *Averages and registers.* All weights $`w,W`$ are deterministic, so $`y_b,u_b,z_b`$ are fixed vectors and $`\langle\xi,\cdot\rangle`$ is Gaussian. This is essential, and it holds. (1.4), (1.5), both formulas for $`\eta_b`$, $`|\eta_b|\le8\Delta_b`$ and (1.6) are correct; (1.6) holds with the constant 24.
* *Lemma 1.* Space: $`\sum_{b'}\nu(I,b')|y_{b'}-y_b|^2=\sum_{b'}\nu(I,b')|y_{b'}|^2-S|y_b|^2+2S\,y_b\cdot\eta_b`$ and $`S\ge\nu`$. Time: the same with a defect $`\le9|I|\mathrm{Var}_I\,\nu_b`$. The main terms are $`\sum_{k=0}^{k_1-1}(\Theta'_{k+1}-\Theta_k)+\sum_{k=1}^{k_1}(\Theta_k-\Theta'_k)=\Theta_{k_1}-\Theta_0\le3\Pi`$. The errors are $`\le144\cdot24\,\Pi`$ and $`\le162\cdot2\,\Pi`$. So $`ℰ_1\le3783\,\Pi`$: no factor for the levels, and the children enter only through sums over $`b'`$.

### (e) Section 2

$`F`$ is positively 1-homogeneous in $`(N,\nu)`$, but it is *not* convex, and the text does not say that it is. Convexity is used only for $`\Psi\pm F`$, the perspective functions of $`p\pm\mathrm{fl}`$. These are convex because $`p''\ge|\mathrm{fl}''|`$, and so they are subadditive.

Children with very small $`\nu_{b'}`$ do no harm: $`\nu_{b'}>0`$ by $`\varepsilon_0`$, $`𝔼|N_\xi(b')|\le\nu_{b'}`$, and every estimate has the weight $`\nu_{b'}`$ or $`|N_\xi(b')|`$. With explicit constants the proofs give

* Lemma 2: $`\le7M+8e^{-\lambda}\Pi`$;
* Lemma 3: $`\le C_0(7M+8e^{-\lambda}\Pi)+3(2+C_0)\Pi/\lambda`$;
* Lemma 4: $`\le12M+(16/\lambda+12\sqrt2\,e^{-\lambda/2})\Pi`$;
* Lemma 5: $`\le80\,e^{4\lambda}\Pi`$.

In Lemma 4 the order of the two changes (first $`\nu`$ or first $`N`$) is chosen correctly: $`\nu^+\log(\nu^-/\nu^+)\le\nu^--\nu^+`$ needs the value $`N^+`$, the other case needs $`N^-`$. In Lemma 5 the four cases of the claim are complete.

### (f) Section 3

*Is $`U_\xi`$ Lipschitz with a constant $`CA`$ for every $`\xi`$?* Between different strands yes, for every $`\xi`$, with $`24A`$: this is (3.1). In the time direction no, see F3, and it is not needed. The vertical part of $`\mu_\xi`$ is paired with $`Z_c`$, $`|Z_c|\le2A`$, and *not* with $`\partial_tU_\xi`$. The slopes $`\partial_tU_\xi`$ are never estimated: they occur in $`\langle U_\xi,T_\xi\rangle=0`$, and in (3.3) they are either integrated by parts (third term) or compared with differences of the $`Z_b`$ (the $`\delta_b,\delta_b'`$). So (3.2) is correct.

*Main identity.* (3.3) is an exact identity; it holds for arbitrary numbers $`\chi_b`$ if $`F_{𝒞}=0`$. No term is kept, all four are estimated: the first three by $`CAM+(CA/\lambda)\Pi`$ (Lemmas 2, 3, 4), the fourth by Proposition 6. In the third term the step function vanishes outside $`[0,L_0]`$, so the jumps at $`0`$ and $`L_0`$ count, and Lemma 4 indeed bounds the variation on $`ℝ`$.

### (g) Section 4

* (4.1) is correct. For (4.2) one needs $`𝔼|\sum w\sigma|^2\le\sum w\,𝔼|\sigma|^2`$ and $`\Delta_b^2\le4\Delta_b`$.
* In (ii) $`\sigma_{b'}`$ and its mean cancel, and the linear Taylor term is $`-\kappa'(Y_b)\langle\xi,\eta_b\rangle`$, which has the factor $`\Delta_b`$. This gives (4.3).
* In (iii) the Cauchy–Schwarz inequality is applied once, to the sum over *all* levels; (4.2) and Lemma 5 are both bounds for the sum over all levels.
* In 4.2 the linear term vanishes at $`t^+`$ because $`Y_b(I)`$ is the mean of the $`Y_b(I')`$ with *equal* weights. The jumps of $`F_b`$ are weighted by $`|G_b|`$, with $`\|G_b(t)\|_{L^2}\le C\varepsilon r_k`$ for the part of $`v`$ and $`|G_b|\le3Ar_k`$ for the part of $`\mu_\xi`$; then (0.1) and (1.3) finish the proof.
* *Choice of the constants.* $`C_1`$ depends only on $`g_0`$ and $`\psi_0`$. Then $`\lambda=4C_1A`$, and $`C_1\exp(8C_1A-A^2/1000)\le\frac14`$ for large $`A`$. No constant is used before it is chosen.

### (h) Dependence of the constants

No constant depends on $`n`$, on $`k_1`$, on the number of children, on $`|𝒞|`$, on $`\tau`$, on $`L_0`$ or on $`\varepsilon_0`$. I checked this display by display. The dependence on $`\lambda`$ and $`A`$ is written out everywhere.

There is no unstated genericity or smallness assumption ($`\varepsilon_0`$ and $`\tau<r_{k_1}/16`$ are chosen explicitly in 1.2 and Section 0). The quoted theorems (Hahn–Banach, McShane, local reflexivity, contraction principle) are used with their hypotheses satisfied.

### (i) Sections 5, 6, 7

* (5.1) is a heuristic comment, and it is right: for the closed current of a circle in $`ℝ^2`$, $`r\|\nabla(T*\omega_r)\|_1`$ is of order 1 for every small $`r`$, so the sum over the scales grows like their number.
* (5.2): see F4. (5.3): correct.
* Section 6: every sentence is correct. (The set $`\{\sum\varepsilon_i4^{-i}\}`$ is bi-Lipschitz equivalent to the ultrametric $`4^{-i}`$, $`i`$ the first different digit, with the constants $`\frac23,\frac43`$.)
* Section 7: all citations are correct at the place that is cited; see F2 for what is missing.
* *The cotype of $`ℱ(ℝ^2)`$ is open, as said.* See Section 6.
* *Theorem H and Corollary (a)–(c): not found in the literature.* See Section 6.

### (j) Numerical tests

See Section 5.

## 4. Second derivations

I consider the treatment of the *large densities* as the most critical point: Lemmas 3, 4, 5 must hold with sums over all levels, the first two with a small factor in front of $`\Pi`$. Here is a proof without the potential $`\Psi`$ and without the function $`ℋ`$.

**4.1. Layer cake.** For $`s>0`$, $`\nu>0`$ let $`a^\pm_s(N,\nu)=(\pm N-s\nu)_+`$, $`\sigma_s=a_s^+-a_s^-`$, $`E_s=a_s^++a_s^-=(|N|-s\nu)_+`$. As $`\mathrm{fl}`$ is odd, $`\mathrm{fl}(0)=0`$, $`\mathrm{fl}'(0)=1`$,
```math
F(N,\nu)=N+\int_{\exp(\lambda)}^{\exp(2\lambda)}\,\mathrm{fl}''(s)\,\sigma_s(N,\nu)\,ds,\qquad|\mathrm{fl}''(s)|\le\frac{C_0}{\lambda s},\qquad\int_{\exp(\lambda)}^{\exp(2\lambda)}\frac{ds}{\lambda s}=1.
```
So the soft truncation is a mean of hard truncations over the height $`s`$.

**4.2. Lemma 3.** Write $`N_b`$ for $`N_\xi(b)`$. The linear part cancels, so $`\gamma_b=\int\mathrm{fl}''(s)\,d_s(b)\,ds`$ with $`d_s(b)=\sigma_s(N_b,\nu_b)-\sum_{b'}\sigma_s(N_{b'},\nu_{b'})`$. The functions $`a_s^\pm`$ are maxima of two linear functions, hence subadditive, and $`0\le a_s^\pm(N_b,\nu_b)-a_s^\pm(N_b,S_b)\le s\beta_b𝟏[\pm N_b>s\nu_b]`$. Therefore
```math
|d_s(b)|\le\sum_{b'\in\mathrm{ch}(b)}E_s(N_{b'},\nu_{b'})-E_s(N_b,\nu_b)+2s\beta_b\,𝟏\bigl[|N_b|>s\nu_b\bigr].
```
The sum over all $`b`$ telescopes. Multiply by $`C_0/(\lambda s)`$, integrate over $`s`$, take the expectation, and use $`\int_0^\inftyℙ(|N_b|>s\nu_b)\,ds=𝔼|N_b|/\nu_b\le1`$:
```math
𝔼\sum_b|\gamma_b|\le C_0\,𝔼\sum_c|\varphi_c^\xi|\,𝟏\bigl[|\varphi^\xi_c|\ge\exp(\lambda)\nu_c\bigr]+\frac{2C_0}\lambda\sum_b\beta_b .
```
With Lemma 2 and (1.2) this is Lemma 3. The derivation shows why the truncation must be soft: a hard truncation at one height $`s`$ can cost up to $`2\beta_b`$ at a birth, in total $`6\Pi`$, without a small factor; the mean over $`s`$ gives the factor $`1/\lambda`$.

**4.3. Lemma 4.** $`F^{\mathrm{ex}}=-\int\mathrm{fl}''(s)\sigma_s\,ds`$. For one jump $`(N^-,\nu^-)\to(N^+,\nu^+)`$ and $`\nu_*=\max(\nu^-,\nu^+)`$
```math
|\sigma_s(N^+,\nu^+)-\sigma_s(N^-,\nu^-)|\le\sum_\pm s(\nu_*-\nu^\pm)𝟏\bigl[|N^\pm|>s\nu^\pm\bigr]+|N^+-N^-|\,𝟏\bigl[\max|N^\pm|>s\nu_*\bigr].
```
Integration over $`s`$ and the expectation give $`(C_0/\lambda)|\nu^+-\nu^-|`$ for the first sum and $`C_0\,𝔼|N^+-N^-|𝟏[\Omega]`$ for the last term. The rest is as in the text.

**4.4. Lemma 5.** With $`\sum_{b'}\nu_{b'}\,\mathrm{fl}(\rho_{b'})=\sum_{b'}F_{b'}`$ and $`S_b\,\mathrm{fl}(\hat\rho_b)=F(N_b,S_b)`$
```math
\sum_{b'}\nu_{b'}|\mathrm{fl}(\rho_{b'})-\mathrm{fl}(\hat\rho_b)|^2=\Bigl[\sum_{b'}\nu_{b'}\,\mathrm{fl}(\rho_{b'})^2-S_b\,\mathrm{fl}(\hat\rho_b)^2\Bigr]-2\,\mathrm{fl}(\hat\rho_b)\Bigl[\sum_{b'}F_{b'}-F(N_b,S_b)\Bigr].
```
*First bracket.* $`|\partial_s[s\,\mathrm{fl}(N/s)^2]|=\rho^2g|g+2g'|\le2\exp(4\lambda)`$ with $`\rho=N/s`$. So it is at most $`\sum_{b'}\nu_{b'}\,\mathrm{fl}(\rho_{b'})^2-\nu_b\,\mathrm{fl}(\rho_b)^2+2\exp(4\lambda)\beta_b`$, and the sum telescopes to at most $`\exp(2\lambda)\sum_c|\varphi_c^\xi|+2\exp(4\lambda)\sum_b\beta_b`$.

*Second bracket.* It is at most $`|\gamma_b|+(2/\lambda)|N_b|\log(S_b/\nu_b)`$, with the expectation $`\le𝔼|\gamma_b|+(2/\lambda)\beta_b`$, and $`|\mathrm{fl}|\le\exp(2\lambda)`$.

By Lemma 3 and (1.2) the total is $`\le C\exp(4\lambda)\Pi`$ (as $`M\le\Pi`$).

**4.5. (4.1)–(4.3) and the time part.** Let $`E_{b'}=X_{b'}-R_{b'}`$. At the times of $`𝒢_{k+1}`$ we have $`E_{b'}=\kappa_{k+1}(X_{b'})-\sum_{b''}W_{b''}\kappa_{k+1}(X_{b''})`$, so $`\|E_{b'}\|_{L^2}\le C\varepsilon r_{k+1}`$ and $`\sum_{b'}W_{b'}E_{b'}=0`$. As $`\partial_tX_{b'}=Y_{b'}-Y_b`$,
```math
\delta_{b'}=-\partial_tE_{b'}+\kappa(Y_{b'})-\kappa(Y_b).
```
Hence only the tails $`\kappa`$ occur. Moreover
```math
\sum_{b'}w_{b'}(I)\,\partial_tE_{b'}=|I|^{-1}\Bigl[\sum_{b'}(w_{b'}(I)-W_{b'}(t^+))E_{b'}(t^+)-\sum_{b'}(w_{b'}(I)-W_{b'}(t^-))E_{b'}(t^-)\Bigr]
```
has an $`L^2`$-norm $`\le C\varepsilon\Delta_b(I)`$. With the Taylor formula for $`\kappa(Y_{b'})-\kappa(Y_b)`$ this is (4.3); and $`\|\partial_tE_{b'}\|_{L^2}\le C\varepsilon\bigl(|𝖣y_{b'}|+(\sum_{b''} w_{b''}|𝖣y_{b''}|^2)^{1/2}+\Delta_b\bigr)`$ gives (4.2). In the time part $`\delta'_b=-\partial_t(\zeta_b-\hat z_b)+\kappa(Y_b(I'))-\kappa(Y_b(I))`$, and $`\zeta_b-\hat z_b=0`$ on $`𝒢_k`$. This gives the formula for $`G_b`$ at once.

**4.6. (H) $`\Leftrightarrow`$ GT space of cotype 2** (for F5). For $`u:\ell_2^n\toℱ`$ let $`\ell(u)=𝔼\|\sum\xi_iue_i\|`$ and $`\nu(u)=\Pi=\sup\{|\mathrm{tr}(wu)|:\|w:ℱ\to\ell_2^n\|\le1\}`$.

*From (H):* let $`w:ℱ\to\ell_2`$, $`v:\ell_2^m\toℱ`$, $`\|v\|\le1`$, $`\|h\|_{HS}\le1`$. Then $`|\mathrm{tr}(hwv)|=|\mathrm{tr}(w\,vh)|\le\|w\|\,\nu(vh)\le K\|w\|\,\ell(vh)\le K\|w\|`$. So $`\pi_2(w)\le K\|w\|`$, and on a space of cotype 2 a 2-summing operator is 1-summing (Maurey).

*Conversely* $`|\mathrm{tr}(wu)|\le\pi_2(w)\pi_2(u)`$ and $`\pi_2(u)\le C_2(ℱ)\,\ell(u)`$.

**4.7. The natural reduction to equal-path graphs fails** (for F2 (i)). For random shifts $`x_k`$ identify, at the times $`x_k+r_kℤ`$, all points of each cell of $`𝒬_{k-1}`$, for all $`k`$, and everything at the two ends. For almost all $`x`$ this gives 1-Lipschitz maps $`\Phi_x`$ of $`[0,L_0]\times𝒞`$ onto graphs as in Theorem 1.3 of arXiv:2612.21110v1. If $`𝔼_x\|\Phi_xy\|\ge c\|y\|`$ held for all $`y`$ with an absolute $`c>0`$, Corollary (a) would follow. But there is no such $`c`$.

Let $`𝒞=\{-1,1\}^{k_1}`$, $`r_k=2^{-k}`$, $`T_k=\frac\pi2k_1r_k`$, $`m_k(t)=\frac12\sin(2\pi t/T_k)`$, and let $`p_t`$, $`q_t`$ be the product measures on $`𝒞`$ with the means $`m_k(t)`$, $`-m_k(t)`$. Let $`L_0`$ be a multiple of $`T_1`$ and $`y`$ the element represented by the vertical current $`(p_t-q_t)\,dt`$.

* The function $`f(t,c)=-\frac14\sum_kr_k\cos(2\pi t/T_k)c_k`$ is 1-Lipschitz, because $`\partial_tf=\frac1{k_1}\sum_k\sin(2\pi t/T_k)c_k`$ and $`|f(t,c)-f(t,c')|\le\frac12\sum_{k\ge k_0}r_k\le r_{k_0}`$ for $`d(c,c')=r_{k_0}`$. Moreover $`\langle f,y\rangle=L_0/2`$. So $`\|y\|\ge L_0/2`$.
* Freeze every $`m_k`$ between two gluing times of level $`k`$. The new product measures $`p'_t,q'_t`$ give a current $`p'_t-q'_t`$ that is closed after the gluing. The means change by at most $`2/k_1`$, so $`\|p_t-p'_t\|_1\le Ck_1^{-1/2}`$ by Pinsker's inequality.

So $`\|\Phi_xy\|\le Ck_1^{-1/2}L_0`$ for every $`x`$. (Control: `gluing_remark.py`.)

## 5. Numerical tests (j)

Numerical evidence is not proof. Item 1 and the inequalities of item 2 are exact, the rest is floating point. The programs are in `checks/cotype-strips-audit`.

1. **Identities, exact rational arithmetic** (`exact_identities.py`, `exact_identities_rand.py`). Finite probability spaces, random trees with up to 3 levels and single-child cells, random closed currents, small $`A`$ (so that the clipping is active). 52 examples, no failure. Checked: $`N(t,𝒞)=0`$; jump = inflow; (0.1); (1.2)–(1.6); Lemma 1 with the constants above; the formula for $`X_b-R_b`$; (3.1); $`\langle U_\xi,T_\xi\rangle=0`$; (3.3) for arbitrary $`\chi_b`$; (4.1); (ii); all formulas of 4.2.
2. **Second derivation** (`second_derivation.py`). The inequalities for $`d_s(b)`$ in 4.2 and for one jump in 4.3: 200000 random rational cases, no failure.
3. **Lemmas 2–5** (`lemmas_sec2.py`, `cascade_levels.py`, `levels_test.py`). Heavy-tailed random data and multiplicative cascades with up to **1000 levels**, with and without births ($`\Pi`$ of order 1): the sum in Lemma 3 stays below 3.6 and the sum in Lemma 5 below $`0.03\,e^{4\lambda}`$, both within the bounds. The same energy *without* truncation reaches more than $`10^{80}`$. So the truncation is necessary, and it works uniformly in the levels.
4. **Both sides of (H)** (`hh.py`, `ratio_max.py`). $`\Pi`$ by second-order cone programming, $`M`$ by linear programming and quadrature, alternating maximisation of $`\Pi/M`$ over the $`y_i`$; binary $`𝒞`$, $`r_k=2^{-k}`$. Largest values found (for $`n\ge4`$ with a Monte Carlo error of about 2%):

| $`n`$ | 1 level | 2 levels | 3 levels | 4 levels | trivial bound $`n/𝔼\lvert\xi\rvert`$ |
|---|---|---|---|---|---|
| 2 | 1.45 | 1.48 | 1.50 | 1.51 | 1.60 |
| 3 | 1.46 | 1.55 | 1.61 | 1.60 (coarser grid) | 1.88 |
| 4 | 1.50 | 1.58 | 1.64 | – | 2.13 |
| 6 | – | 1.56 | 1.64 | – | 2.55 |
| 8 | – | 1.61 | – | – | 2.92 |

   For $`L_1`$ the value is $`(\pi/2)^{1/2}=1.25`$. For $`n\ge3`$ the values do not follow the trivial bound. But tests with small $`n`$ cannot refute Theorem H, because always $`\Pi\le(n/𝔼|\xi|)\,M`$: the maps $`g_\xi=(n/𝔼|\xi|)\langle\xi/|\xi|,f\rangle`$ are $`n/𝔼|\xi|`$-Lipschitz and $`𝔼\,\xi_ig_\xi=f_i`$. They test the formulas, not the uniformity in $`n`$.

5. **The complete construction of Sections 1–4** on the examples of item 4 (`section3_test.py`): optimal $`f`$, $`v`$, $`\mu_\xi`$ and all objects up to (4.3), normalised to $`\Pi=1`$, 1–4 levels, $`n=2,3`$, small $`A`$ and $`\lambda`$ so that clipping and truncation act. In all 20 runs the identities hold up to $`1.2\cdot10^{-6}`$ (accuracy of the solver), and all 15 tested inequalities hold with explicit constants. Examples:

| levels, $`n`$ | $`A,\lambda`$ | first term of (3.2) | $`\mu_\xi`$-part | clipping error | $`\max\lvert[U_\xi](e)\rvert/(A\,\mathrm{len}\,e)`$, bound 24 | $`\max\lvert\partial_tU_\xi\rvert/A`$ |
|---|---|---|---|---|---|---|
| 2, 2 | 0.5, 2 | 0.0043 | 0.800 | 0.196 | 5.2 | 16.5 |
| 3, 2 | 0.5, 2 | 0.0009 | 0.854 | 0.145 | 6.2 | 26.8 |
| 4, 2 | 0.5, 2 | −0.0018 | 0.852 | 0.149 | 7.6 | 35.9 |
| 4, 2 | 1, 2 | 0.0004 | 0.971 | 0.028 | 6.7 | 23.6 |
| 2, 3 | 1, 2 | 0.0002 | 0.979 | 0.021 | 6.3 | 13.0 |
| 3, 3 | 1, 2 | 0.0025 | 0.971 | 0.026 | 6.2 | 14.2 |
| 3, 3 | 2, 2 | 0.0002 | 0.999 | 0.001 | 4.8 | 7.8 |

   The three parts add up to $`\Pi`$. The first term, the one that the rest of the proof is about, is always very small. The last column illustrates F3.

## 6. Literature (open sources only; searches up to 30 December 2026)

**Read, at the place cited:**

* A. Naor, arXiv:1809.02376v1, Question 7; A. Andoni, A. Naor, O. Neiman, arXiv:1509.08677v1, Section 1.5.
* S. Dilworth, D. Kutzarova, M. Ostrovskii, T. Speckhofer, arXiv:2609.31542v1 (25 September 2026), introduction; the same authors and W. B. Johnson, arXiv:2612.21110v1 (13 December 2026), Theorems 1.1 and 1.3.
* L. Cheng, C. Liu, arXiv:2612.09743v1 (6 December 2026), Proposition 2.1.
* C. Gartland, Forum Math. Sigma 13 (2025), e29 (arXiv:2406.10986v2), Theorem B and Theorem 4.16.
* T. Kania, J. Kąkol, arXiv:2610.36194v1 (26 October 2026), Theorem A.
* L. García-Lirola, G. Grelier, arXiv:2207.06108v2, Section 5; F. Mason, arXiv:2609.28842v1; R. Aliaga, R. Medina, arXiv:2611.15672v2.
* S. V. Kislyakov, *Banach spaces and classical harmonic analysis*, preprint ESI 711 (1999).
* On Lemma 0: M. Defant, M. Junge, arXiv:math/9302207v1; M. Talagrand, arXiv:math/9406216v1, Theorem 1.5; S. J. Montgomery-Smith, M. Talagrand, arXiv:math/9201207v2; X. Wu, arXiv:2609.19731v1 (17 September 2026), Theorem 1.1.
* P. Lefèvre, D. Li, Colloq. Math. 89 (2001), Definition 1.3 and Remark 1.4.

**Is the cotype of $`ℱ(ℝ^2)`$ open?** Yes. arXiv:2609.31542v1 says about the cotype of $`\mathrm{TC}(ℝ^2)`$ "this problem remains open"; arXiv:2207.06108v2 calls it a long-standing open problem; I found no later result. Kislyakov's survey has for $`C^{(k)}(𝕋^l)`$ only a translation-invariant form of Grothendieck's theorem and nothing on the cotype of the dual.

**Is Theorem H known?** I searched arXiv (cotype with Lipschitz-free, transportation cost, Wasserstein, Arens–Eells; "cotype 2"; Lipschitz-free with ultrametric, snowflake, product, interval, Cantor, GT, Grothendieck; absolutely summing with Lipschitz; the newest listings of December 2026) and the web. I found neither Theorem H nor (a), (b), (c). What is near:

* Free spaces over snowflakes of infinite compact doubling spaces are isomorphic to $`\ell_1`$ (N. Weaver, *Lipschitz algebras*, Theorem 8.49, as quoted by Gartland; for finite Nagata dimension Gartland, Theorem B). So it is the factor $`[0,1]`$ that makes the problem non-trivial.
* Diamond graphs, Laakso graphs, all equal-path graphs: see F2 (i) and 4.7.

This is a search, not a proof of novelty.

**Not openly available, not read:** the books of G. Pisier (CBMS 60) and N. Tomczak-Jaegermann; J. Bourgain, Israel J. Math. 56 (1986) and 77 (1992).

## 7. What is proved and what is not

* *Proved* (checked line by line): (H) with an absolute constant for all [0,1]×𝒞, $`𝒞`$ ultrametric, without a bound on the number of points, children or scales; Corollary (a), (b), (c); Lemma 0.
* *Not proved, and not claimed by the text:* any statement on the cotype of $`ℱ(ℝ^d)`$, $`d\ge2`$, or on Bourgain's question about $`C^{(1)}(𝕋^d)^{**}`$.
* *Only numerical:* Section 5, items 3–5, of this report.
