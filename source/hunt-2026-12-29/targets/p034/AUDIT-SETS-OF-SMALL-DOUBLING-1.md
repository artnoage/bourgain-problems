*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version of `NOTE-SETS-OF-SMALL-DOUBLING.md`: Sections 2 and 3, that is, the proof of Theorem 2, and the paragraph after Theorem 2 in Section 1. Its verdict on this part is VALID: no error and no gap. The four findings are editorial: F1 to F3 are carried out in the published version; F4 concerns a sentence in a proposal for the problem sheet, and the sheet does not have this sentence. Section 6 contains a second derivation of Step 5 of the proof of Theorem 2, the transport of the measures, and of the average in Step 6. sha256 of the original report: 1e657fb0b8b53abf941c7730f0d22b1f3854c88ffde5748a0f4c6204e4e71dbc.*

# Audit 1 of `NOTE-SETS-OF-SMALL-DOUBLING.md`: Sections 2 and 3

**Object.** The audited version of `NOTE-SETS-OF-SMALL-DOUBLING.md` (37577 bytes, sha256 `665a5ed32f97a8c79985d34a0b5035631429c81899c4384e6bf32279dc3a7e5f`) and a proposal for the text on the problem sheet. The hashes were checked. My part is Sections 2 and 3 (what is used from [L], proof of Theorem 2) and the paragraph after Theorem 2 in Section 1. I went through it line by line twice, and read the rest of the text once. I opened no report of another agent.

**Result.** The part as a whole is **VALID**. I found no error and no gap. Every constant is chosen before it is used, and *K* depends on $`\Lambda,L,B,\beta`$ only. The new idea, Step 5, is correct; Section 6 below proves it a second time by a different method. There are four editorial remarks (Section 2 below); correctness depends on none of them.

## 1. Verdicts

| Item | Verdict |
|---|---|
| (L1) = [L], Lemma 0.1: quotation and use | VALID |
| (L2) = [L], Lemma 4.3: quotation and use | VALID |
| (L3) = [L], Lemma 2.1: quotation and use | VALID |
| (L4) = [L], Lemma 2.2 (b): quotation and use | VALID |
| (L5) = [L], Lemma 4.1: quotation and use | VALID |
| (L6) = [L], (0.3), with the extension to $`\lvert u_i\rvert\le1`$ | VALID |
| (L4), (L5) for translates of *m*-free sets; ov and translations | VALID |
| Constants of Section 3 and (3.1) | VALID |
| Step 0 (disjoint sets), (3.2) | VALID |
| Step 1 (free subsets) | VALID |
| Step 2 (partners) | VALID |
| Step 3 (random choice), (3.3), (3.4) | VALID |
| Step 4 (measures on $`G\times𝕋^X`$), (3.5) to (3.7) | VALID |
| Step 5 (transport to *G*), (3.8) | VALID |
| Step 6 (conclusion), (3.9) | VALID |
| Theorem 2 | VALID |
| After Theorem 2: the number of letters with large influence | VALID |
| After Theorem 2: Theorem E of [L] is a special case | VALID |
| **Sections 2 and 3 as a whole, with the paragraph after Theorem 2** | **VALID** |

## 2. Findings

All four are editorial.

**F1. Theorem 2, uniformity.** The order of the quantifiers says that *K* depends on $`\Lambda,L,B,\beta`$ only, and the proof gives this. The proof of Theorem 1 needs it, and after Theorem 1 the corresponding sentence is written out. Suggested addition after Theorem 2: "The number *K* depends only on $`\Lambda,L,B,\beta`$, and not on *X*, the kernel, the $`z_x`$ and the $`A_x`$."

**F2. Step 5, formula (3.8).** Two facts that a reader looks for are not said. Suggested addition: "By (3.6) only the finitely many $`n\in\{-1,0,1\}^{X'}`$ contribute. For $`\chi\ne0`$ the term with $`n=0`$ is 0, however large $`a(\chi,0)`$ is, because $`\hat N^t(\chi,0)=\int\overline\chi\,dy=0`$."

**F3. Section 2, notation.** In Section 1, $`sA`$ is the *s*-fold sumset ($`s\ge0`$). In Sections 2 and 3, $`sH'`$, $`sQ`$, $`sA^1_x`$ with $`s=\pm1`$ are sets of multiples. Suggested addition to the definition of ov: "where $`sH'=\{sh:h\in H'\}`$".

**F4. Proposal for the problem sheet, paragraph "Method"** (part of report 2; I only mention it). "The number of points which are needed to norm the polynomials with spectrum in $`A'`$" has no factor. With the factor 1 this number can be infinite (for example for $`A'=\{1,2\}\subsetℤ`$), and the sentence would say nothing. Also *y* and *w* are not explained. Suggested text: "... needed to norm, up to the factor 2, the polynomials with spectrum in $`A'`$" and "... by the law of $`y+s-s'`$, where $`(y,w)`$ has one of these laws on $`G\times𝕋^X`$, *W* is uniformly distributed on $`𝕋^X`$ and independent of $`(y,w)`$, and *s*, $`s'`$ have the laws $`T_{wW}`$, $`T_W`$".

## 3. What is used from [L]

* **(L1).** The same quantifiers as Lemma 0.1: $`\delta`$ and $`\Phi`$ depend on $`\Lambda`$ and *c* only. The measure must satisfy $`|\hat\nu|\le\delta`$ on all of $`\Gamma\setminus\{0\}`$, and (S) is defined with $`\hat\mu\in c_0(\Gamma)`$ on the whole dual group. "Regular Borel" is what [L] means.
* **(L2).** The same as Lemma 4.3; $`N_1`$ depends on $`\Lambda`$ only.
* **(L3).** [L] gives $`v\in H`$, the note only $`v\in\Gamma`$. This is weaker and enough.
* **(L4).** The same hypotheses as in Lemma 2.2.
* **(L5).** The same as Lemma 4.1; $`m,\theta,d_0`$ depend on $`\delta`$ only.
* **(L6) for $`|u_i|\le1`$.** The remark proves it: $`𝔼e^{\lambda\mathrm{Re}(u\zeta)}=\sum_k(\lambda|u|/2)^{2k}/(k!)^2\le e^{\lambda^2|u|^2/4}\le e^{\lambda^2/4}`$. With $`\lambda=\sqrt2\,s/n`$ each of the four directions $`\mathrm i^l`$ has probability at most $`e^{-s^2/n+s^2/(2n)}`$.
* **Translates.** $`\psi(S_x)^{(\sigma_x)}`$ is $`\psi(S^\circ_x)^{(\sigma_x)}`$ times the character $`\sigma_xv_x`$. So in (L5) $`\chi`$ becomes $`\chi+\sum_x\sigma_xv_x`$, and (L5) holds for all characters. ov is invariant under translation of each of the two sets.
* **Definitions.** $`\psi`$, ov, *m*-free and $`n_2(F)=n(F)`$ agree with [L].

The statements of [L] were taken as given. I also re-read the proofs of Lemmas 4.1, 4.2 and 4.3 there, on which (L2) and (L5) rest, and found no error.

## 4. Proof of Theorem 2, step by step

**Constants.** The order is

```math
N_1(\Lambda);\quad P(B,L),\ c_*(\beta,P);\quad\delta,\Phi\ (\Lambda,c_*);\quad m,\theta,d_0\ (\delta);\quad\theta_1,M\ (\theta,N_1);\quad d\ (d_0,\theta,N_1,M);\quad d_1\ (d,\theta);\quad K\ (\beta,m,d_1,\Phi).
```

Nothing depends on *X*, $`(T_w)`$, $`A_x`$ or $`z_x`$. Both conditions in (3.1) hold for all large *d*, because $`\theta`$ and *M* are fixed before. $`d_1\le8d/\theta+1\le9d/\theta`$.

**Step 0.** $`a(\chi,n)`$ is the Fourier coefficient at $`-n`$ of a function bounded by 1. If *b* belongs to *r* of the sets $`A_x`$, then $`r\beta^2\le\sum_x|a(b,e_x)|^2\le1`$. Counting with multiplicity, $`|\bigcup_{X_1}A_x|\ge\beta^2\sum_{X_1}|A_x|\ge\beta^2\lceil\beta^{-2}\rceil(K_0+|\Phi|)|X_1|`$. A set of copies with projection $`X_1`$ has at most $`(K_0+|\Phi|)|X_1|`$ elements, so Hall's condition holds. The summand $`|\Phi|`$ is needed because $`\Phi`$ is removed afterwards.

**Step 1.** (L3) is applied to $`A^0_x\setminus\Phi`$, with the *m* of (L5) and with $`d_1`$.

**Step 2.**

* $`\theta_1d_1\le\frac{\theta^2}9\cdot\frac{9d}\theta=\theta d\le|Q_i|`$, and $`|Q_i|-N_1\ge\frac12|Q_i|`$ by (3.1).
* The average over all $`N_1`$-element subsets *Q* of the number of *i* with $`Q\subset Q_i`$ is the sum of the proportions, so at least $`l(\theta_1/2)^{N_1}`$.
* For $`b\in Q`$: $`b+v'_i\in sA^1_{x_i}`$ if and only if $`sb+sv'_i\in A^1_{x_i}`$, for both signs, as $`s^2=1`$.
* If $`sv'_i=sv'_{i'}`$ with $`i\ne i'`$, the nonempty set $`sv'_i+sQ`$ would lie in two disjoint sets. (In [L] this came from quasi-independence modulo $`\Gamma_1`$; here it comes from Step 0.)
* (L2) is applied to $`\{sv'_i:i\in R\}`$ and $`sQ`$, which has $`N_1`$ elements. So $`|R|<N_1`$ and $`l<M`$.

**Step 3.**

* *Weights.* $`u_b`$ is well defined because the $`A^1_x`$ are disjoint, and $`0<u_b\le1`$. It is not random.
* *Overlaps.* For fixed $`(v,s)`$ and $`A''_{x'}`$ we have $`|(A''_x+v)\cap sA''_{x'}|=|A''_x\cap R'|`$, $`|R'|\le d`$, and $`A''_x`$ is independent of $`A''_{x'}`$. $`\binom dj(d/d_1)^j\le(\mathrm e/8)^j\le\mathrm e^{-j}\le\mathrm e^{-\theta d}`$. The union is over at most $`2d_1^2`$ pairs $`(v,s)`$; for all others the intersection is empty. The expected number of bad pairs is at most $`\frac12M|X|\cdot2d_1^2\mathrm e^{-\theta d}\le\frac1{16}|X|`$.
* *Norm.* For fixed sets $`A''_x`$ the variables $`S^u_x(g)`$, $`x\in X`$, depend on disjoint groups of the $`\varepsilon_b`$. (L6) with $`n=d`$ gives $`4\mathrm e^{-s^2/2}`$, and $`1+\int_0^\infty2s\,\mathrm e^{-s^2/4}ds=5`$. The union over at most $`\mathrm e^{L|X|}`$ points costs $`\mathrm e^{(\log5-4)|X|}\le0.092`$.
* *Factor $`z_x`$, supremum over $`\eta`$.* $`\overline{z_x}S^u_x`$ has its spectrum in $`A_x-z_x`$. So the sum is in $`C_F`$ for the set *F* of the hypothesis (union over all $`x\in X`$). As $`|z_x(g)|=1`$, the supremum over $`\eta`$ is $`\sum_x|S^u_x(g)|`$. This is why the $`z_x`$ may be arbitrary.
* *Both events.* The first depends on the sets $`A''_x`$ only. The second has conditional probability at least $`\frac34`$ for every choice of these sets. So both occur with probability at least $`\frac12`$. One letter is removed for each of at most $`\frac14|X|`$ pairs, which gives (3.4).

**Step 4.** Every factor of $`N^t`$ is at least $`\frac12`$. (3.5) and (3.6) follow from $`1+\frac12\mathrm{Re}\,z=1+\frac14z+\frac14\bar z`$. (3.7) covers all $`(\chi,n)\ne(0,0)`$:

* $`n=0`$, $`\chi\ne0`$: the value is 0.
* $`n\in\{-1,0,1\}^{X'}`$, $`n\ne0`$ (also with one nonzero entry), $`\chi`$ arbitrary (also 0): at most $`4^{-|n|}2^{|n|}\delta`$ by (L5) with $`I_0=\{x:n_x\ne0\}`$. The hypotheses hold: $`A''_x-v_x`$ is *m*-free as a subset of $`A^1_x-v_x`$, $`|A''_x|=d\ge d_0`$, (3.4), and $`N^t`$ contains the unweighted sums $`S_x`$ with $`\varepsilon_b\in𝕋`$.
* All other *n*: the value is 0.

**Step 5.**

* *Measurability.* $`(w,W)\mapsto\hat T_{wW}(\chi)`$ is Borel, because $`(w,W)\mapsto wW`$ is continuous. By (3.5) the integrand is a finite sum of products of a continuous function of *y* and a bounded Borel function of $`(w,W)`$. So there is no difficulty for non-metrizable *G*.
* *Existence.* $`I^t(1)=1`$ and $`|I^t(f)|\le\|f\|_\infty`$, because the bracket is an average of values of *f*. By density and Riesz' theorem $`I^t`$ is a measure with $`\|\nu^t\|\le1=\nu^t(G)`$, hence positive.
* *(3.8).* For every *w*, the function $`W\mapsto\hat T_{wW}(\chi)`$ has the expansion $`\sum_na(\chi,n)w^{-n}W^{-n}`$ in $`L^2`$. Parseval's formula gives $`\sum_n|a(\chi,n)|^2w^{-n}`$, which converges uniformly in *w* by (3.2). In (3.8) only finitely many *n* contribute.
* *Bound.* For $`\chi\ne0`$ all pairs $`(\chi,n)`$ are covered by (3.7), so $`|\hat\nu^t(\chi)|\le\delta\sum_n|a(\chi,n)|^2\le\delta`$. The number $`a(\chi,0)`$ may be as large as 1, for example if all $`T_w`$ live on a proper closed subgroup. This does no harm: its factor is $`\hat N^t(\chi,0)=0`$, because *y* is uniformly distributed on *G*.
* *(L1)* is therefore applied to a regular Borel probability measure with small coefficients on all of $`\Gamma\setminus\{0\}`$, as it must be.

**Step 6.**

* The spectrum of $`p^t`$ is in $`\bigcup A''_x\subset\Lambda\setminus\Phi`$, and $`c_*\cdot\frac43P=\frac{\beta^2}{24}`$.
* $`\int b\,d\nu^t=\hat\nu^t(-b)`$. $`\hat N^t(-b,n)`$ is a multiple of $`t^n`$, so the average against $`t_x`$ selects $`n=-e_x`$, with the value $`\frac14\int b\,\overline{\psi(S_x)}\,dy`$.
* $`T_w`$ is a positive measure, so $`\hat T_w(-b)=\overline{\hat T_w(b)}`$ and $`a(-b,-e_x)=\overline{a(b,e_x)}`$. Hence $`u_b|a(-b,-e_x)|^2=\beta^2`$ for $`b\in A''_x`$, with the same *x* as in the definition of $`u_b`$.
* $`\sum_b\varepsilon_bb=\sqrt d\,S_x`$ and $`S\,\overline{\psi(S)}=\min(|S|,|S|^2)`$. (L4) for the translates gives at least $`\frac{\beta^2\sqrt d}4\cdot\frac14|X'|`$. As $`\frac1{16}>\frac1{24}`$ and $`|X'|>0`$, this contradicts (3.9).

## 5. The paragraph after Theorem 2

**Number of letters.** Let $`A_x=\{b\in A:|a(b,x)|\ge\beta\}`$ for $`x\in X_1`$. For fixed *v* the function $`v'\mapsto\hat T_{(v,v')}(\chi)`$ is Borel, and its integral is a Borel function of *v* (Fubini). $`f\mapsto\int\int f\,dT_{(v,v')}dv'`$ is linear, maps 1 to 1 and is bounded by $`\|f\|_\infty`$; so $`T^1_v`$ exists and is a probability measure. By Fubini the influences of the letters in $`X_1`$ do not change. Theorem 2 and monotonicity give $`L|X_1|<n_B(\bigcup A_x)\le n_B(A)`$.

**Theorem E.** The Haar measure of $`\Gamma_1^\perp`$ has the coefficient 1 on $`\Gamma_1`$ and 0 elsewhere. So $`\hat T_w(\chi)=\sum2^{-|n|}w^{-n}`$, summed over the *n* with $`\chi-\sum n_xx\in\Gamma_1`$. For $`\chi=0`$ only $`n=0`$ remains, because *X* is quasi-independent modulo $`\Gamma_1`$; so $`T_w`$ is a probability measure. For $`b=x+h`$, $`h\in\Gamma_1`$, the coefficient of $`w^{-e_x}`$ is $`\frac12`$. With $`A_x-z_x=H_x`$, $`\beta=\frac12`$, $`B=2`$ the conclusion is that of Theorem E.

## 6. Second derivation of Step 5, and of the average in Step 6

**Step 5 by convolution and restriction.** Let $`ℋ=G\times𝕋^X`$, with dual $`\Gamma\timesℤ^X`$. No law of $`y+s-s'`$ and no Parseval formula in *W* is used.

1. The functional $`F\mapsto\int_{𝕋^X}\int_GF(s,w)\,dT_w(s)\,dw`$ on the trigonometric polynomials on $`ℋ`$ is linear, maps 1 to 1 and is bounded by $`\|F\|_\infty`$. So it is given by a probability measure $`\tau`$ on $`ℋ`$, and $`\hat\tau(\chi,n)=\int w^{-n}\hat T_w(\chi)\,dw=a(\chi,-n)`$.
2. Let $`\varrho`$ be the image of $`\tau\otimes\tau`$ under the continuous map $`((s,w),(s',w'))\mapsto(s-s',\,w^{-1}w')`$. This is a probability measure on $`ℋ`$, and

```math
\hat\varrho(\chi,n)=\int\overline{\chi(s)}\,w^n\,d\tau(s,w)\cdot\int\chi(s')\,w'^{-n}\,d\tau(s',w')=\hat\tau(\chi,-n)\,\overline{\hat\tau(\chi,-n)}=|a(\chi,n)|^2 .
```

3. Let $`h^t=N^t*\varrho`$, that is $`h^t(y,w)=\int N^t(y-r,w\omega^{-1})\,d\varrho(r,\omega)\ge0`$. By (3.5) $`N^t(y,w)=\sum_nc_n(y)w^n`$ with finitely many continuous $`c_n`$. So $`h^t(y,w)=\sum_nh_n(y)w^n`$ with the continuous functions $`h_n(y)=\int c_n(y-r)\omega^{-n}d\varrho(r,\omega)`$, and $`\hat h_n(\chi)=|a(\chi,n)|^2\hat N^t(\chi,n)`$.
4. Put $`w=1`$. The function $`h^t(\cdot,1)=\sum_nh_n`$ is continuous and $`\ge0`$ on *G*. Its coefficient at $`\chi`$ is $`\sum_n|a(\chi,n)|^2\hat N^t(\chi,n)`$. Its integral is $`\sum_n|a(0,n)|^2\hat N^t(0,n)=\hat N^t(0,0)=1`$, because $`a(0,n)=\int w^ndw`$.

So $`h^t(y,1)\,dy`$ is a probability measure with (3.8). It is the measure $`\nu^t`$ of the note, because the coefficients agree. (In particular $`\nu^t`$ has a continuous density.) The bound $`|\hat\nu^t(\chi)|\le\delta`$ for $`\chi\ne0`$ follows from (3.7) and (3.2) as before. □

**The average in Step 6 without Fourier series.** Let $`x\in X'`$, $`b\in\Gamma`$. We have $`\int_{𝕋}t\,(1+\frac12\mathrm{Re}(tz))\,dt=\frac14\bar z`$, and the other factors of $`N^t`$ have mean 1 with respect to *t*. So $`\int t_xN^t(y,w)\,dt=\frac14\overline{w_x\psi(S_x(y))}`$, and

```math
\int t_x\int b\,d\nu^t\,dt=\frac14\int_Gb\,\overline{\psi(S_x)}\,dy\cdot\int\!\!\int\overline{w_x}\;\overline{\hat T_{wW}(b)}\;\hat T_W(b)\,dw\,dW .
```

With $`w'=wW`$ and $`\overline{w_x}=\overline{w'_x}\,W_x`$ the double integral is $`\overline{a(b,x)}\,a(b,x)=|a(b,x)|^2`$. This is the value found in the note. □

## 7. Attempts to break the statements, computer tests

**The statement of Theorem 2.**

* *One letter.* If $`𝒩`$ norms $`C_F`$, then $`|𝒩|\ge|F|`$. So for $`|X|=1`$ every $`K>\mathrm e^L`$ is enough, for every $`\Lambda`$.
* *Sidon sets cannot contradict it.* Let $`\Lambda`$ have the Sidon constant *S*. Step 0 gives disjoint sets $`A^0_x`$ with $`k=\lfloor\beta^2K\rfloor`$ elements. If $`n_B(F)\le L|X|`$, then (3.3), without weights and for suitable $`\varepsilon_b`$, gives $`P|X|\ge\sup_\eta\|\sum_x\eta_xS_x\|_\infty\ge S^{-1}\sqrt k\,|X|`$. So $`k\le S^2P^2`$, and $`K\ge\beta^{-2}(S^2P^2+2)`$ is impossible.
* *An example by hand.* $`G=𝕋`$, one letter, $`T_w`$ the unit mass at *w*, $`b(g)=g`$, $`d=1`$, $`\beta=1`$. Then $`a(\chi,n)=1`$ for $`n=\chi`$ and 0 otherwise, and $`\nu^t=(1+\frac12\mathrm{Re}(t\varepsilon g))\,dg`$. Both sides of (3.8) at $`\chi=1`$ are $`\frac14t\varepsilon`$, and $`\int p^td\nu^t=\frac14`$, as Step 6 says. All signs and conjugations agree.

**Tests.** This is evidence, not proof; no verdict depends on it. The programs are in the folder `checks/sets-of-small-doubling-1/`.

| Test | Range | Outcome |
|---|---|---|
| Step 5 in exact arithmetic (`test_step5_exact.py`) | $`ℤ_4`$, $`ℤ_4\timesℤ_2`$, $`ℤ_2^2`$; 34 random polynomial kernels, one or two letters, also $`X'\ne X`$ | (3.2), (3.6), (3.8), $`\nu^t\ge0`$, the bound, the second derivation and the average of Step 6 hold exactly |
| (3.8) on cyclic groups (`test_step5_step_kernels.py`, part 1) | $`ℤ_7,ℤ_9,ℤ_{12},ℤ_{15},ℤ_{16},ℤ_{35}`$; 24 kernels that are discontinuous in *w*, influences up to 0.935 | largest error $`4\cdot10^{-15}`$; $`\nu^t\ge0`$ and the bound hold |
| Steps 4 to 6 with $`\psi(S_x)`$ and weights (same script, part 2) | $`ℤ_q^{2d}`$, $`q=2,\dots,5`$, $`d=2,\dots,5`$, two letters, $`\min u_b`$ between 0.10 and 0.71 | (3.8) and the average of Step 6 up to $`2\cdot10^{-15}`$ |
| Large $`a(\chi,0)`$ (`test_subgroup_kernel.py`) | $`ℤ_{12}`$, kernel on a proper subgroup | $`a(4,0)=1`$ and $`\hat\nu^t(4)=0`$ |
| Step 0 (`test_steps_0_to_3.py`) | 60 kernels with 1 to 5 letters; 400 set systems for Hall's theorem | multiplicity times $`\beta^2`$ is never above 1; disjoint sets always exist |
| Step 2 (same script) | 600 instances in five groups, 261 with $`s=-1`$ | every claim holds |
| Step 3 and (3.1) (same script) | exact hypergeometric tail in 401 cases; (L6) by simulation | every inequality holds |
| Paragraph after Theorem 2 (same script) | 50 kernels with one letter integrated out; Theorem E in four finite groups | influences unchanged; mass 1, influence $`\frac12`$ |
| Rest of the text (`test_rest.py`) | (4.1), (4.2), (5.1), (5.2), Remarks 2, 3, 4 | every claim holds |

In a first version of the test of (5.1) my script used a quasi-independent set that was not maximal, and the inclusion failed. With maximal sets, as the text requires, it holds in all 400 instances.

## 8. The rest of the text

I read Sections 1 and 4 to 7 and the proposed text for the sheet once and found no error. In particular:

* *Theorem 1* uses Theorem 2 under its hypotheses: $`C(D)L\ge1`$, $`B\ge2`$, $`\beta=\frac1{2D}\in(0,1]`$. $`(T_w)`$ is a probability kernel because $`\hat J`$ vanishes outside $`2A-2A`$ and $`X_0`$ is quasi-independent modulo $`2A-2A`$. $`\bigcup(A_x-x)\subset A-A`$, so Lemma 1 applies.
* *Lemma 1:* $`\hat V=1`$ on $`A-A`$, the bounds for $`\|V\|_1`$, $`\|V\|_\infty`$ and the choice of random points are correct; *B* and $`C(D)`$ depend on *D* only.
* *Corollaries 1 to 3 and Remarks 1 to 5:* I followed all steps. Theorem 2 of [T], the paragraph after it and Corollary 3 there are quoted correctly.

## 9. Limits

Sections 1 and 4 to 7 and the proposed text for the sheet were not checked line by line; they are the part of report 2. The statements of [L] and [T] were taken as given. I did not look up literature.
