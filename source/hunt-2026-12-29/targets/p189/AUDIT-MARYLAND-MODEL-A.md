*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is the first version of `NOTE-MARYLAND-MODEL.md` (Section 0 as far as it concerns Theorem 1, Sections 1 to 3, the parts (i) to (iii) of Section 6.6, Section 7.1 and the statements about the linear operator and the small denominators in Section 7). Its findings F1 to F9 are carried out in the published version, F6 and F8 as short remarks. sha256 of the original report: 0bdfa6cfce28dc1280e5bd0b2388dda15ea2e8fd482ef853df1a62a93e7c307b.*

*Display version of 31 December 2026: the formulas are written in the form that GitHub shows without damage. The content is unchanged.*

# Audit, part A (linear part) of "The nonlinear Maryland model on ℤ<sup>D</sup>"

Object: the audited version of `NOTE-MARYLAND-MODEL.md`, 75215 bytes, sha256 `ed15d662dd7e3f057fc52c4f3f0ac44c02a54dc4398fffeab7fd8c501c70c492` (checked at the start and at the end).
Scope: Section 0 (Theorem 1 and the remark on $`\theta=0`$), Sections 1, 2, 3, 6.6 (i)–(iii), 7.1, and in 7.3 the paragraphs on the linear operator and on small denominators.

## 1. Verdict

**Part A as a whole: VALID WITH MINOR FIXES.**

I derived every step of the part twice by hand and found no mathematical error, no constant that is used before it is chosen, and no hidden smallness or genericity. The critical step (Step 2 of the proof of Theorem 1) has a second, independent derivation (Section 4 below). What has to be changed is credit and wording. The three changes that matter:

- **F1.** Uniform decay of the eigenfunctions *for every hopping*, and the function $`h`$ of Lemma 1, are already in Figotin–Pastur 1984 (proof of their Theorem 2′). The note says that it did not find this.
- **F4.** An explicit dependence on the number of terms and on the box is already in [CZ], for the tangent itself.
- **F7.** A paper on the nonlinear Maryland model for $`D=1`$ is missing (J. Math. Phys. 67 (2026) 012701).

| Item | Verdict |
|---|---|
| Theorem 1 (Steps 1–4 and rational independence) | VALID |
| Remark on $`\theta=0`$ (Section 0) | VALID |
| Proposition 1 | VALID |
| Lemma 1 | VALID |
| Lemma 2 | VALID |
| Lemma 3 | VALID |
| Lemma 4 | VALID |
| 6.6 (i), (ii) with (6.4), (iii) with (6.5) | VALID |
| 7.1, formula (7.1) | VALID |
| 7.1, "The hopping" | VALID WITH MINOR FIXES (credit, F2) |
| 7.1, "The coefficient" | VALID |
| 7.1, "The excluded phases" | VALID WITH MINOR FIXES (credit, F3; the proof is complete) |
| 7.1, "Other potentials" | VALID, given the quoted theorem of [BLS]; the quotation is correct |
| 7.3, "The linear operator" | VALID WITH MINOR FIXES (F1) |
| 7.3, "Small denominators" | VALID WITH MINOR FIXES (F4, F7) |

There is no gap, so there was nothing to repair.

## 2. Findings, with corrected text

**F1. Section 7.3, "The linear operator" (also Lemma 1). No effect on the proofs, but the statement about the literature is wrong and must be corrected.**
*What is wrong.* The note says about the uniformity of the constants in (1.2): "I did not find this statement for every hopping: … [FP, Lemma 3.4] states the decay of each eigenfunction." It is in [FP], in the proof of Theorem 2′, pp. 412–414. There $`\lambda=b(\xi)=-i\frac{1-\xi}{1+\xi}`$; $`\exp[-f_0(b(\xi))]`$ is analytic near $`|\xi|=1`$ and one-to-one on the circle, with an analytic inverse $`a`$; the eigenvalues are $`\lambda_x=b(a(\varkappa\gamma^x))`$, and $`b\circ a`$ is meromorphic in an annulus and real on the circle ((3.49)–(3.53), (3.60)). This is the function $`h`$ of Lemma 1. The normalized eigenfunctions are $`s(\eta,\varkappa\gamma^x)\eta^x`$ with *one* function $`s`$ that is analytic in a polyannulus ((3.55)–(3.59)), and (3.36) gives the decay $`e^{-\rho_1|x|-r_1|k|}`$ of its coefficients. So the constants do not depend on the energy and the phase, for every hopping. [FP] gives this in a few lines ("can be proved in the same way", "is readily shown"), so a complete proof in the note is still useful.
*Corrected text* (in place of "I did not find … is given here"): "For every hopping this is contained in [FP, proof of Theorem 2′, pp. 412–414]: in the notation of [FP], the eigenvalues are $`b(a(\varkappa\gamma^x))`$ with one function $`b\circ a`$ that is meromorphic in an annulus and real on the unit circle [FP, (3.49)–(3.53), (3.60)] (this is the function $`h`$ of Lemma 1), and the normalized eigenfunctions are $`s(\eta,\varkappa\gamma^x)\eta^x`$ with one function $`s`$ that is analytic in a polyannulus [FP, (3.55)–(3.59), (3.36)]. (In [Si, (9) and Remark 1 to Theorem 3] the constants are uniform for energies in a compact set. For small $`|\varepsilon|`$ see also the theorem of Bellissard, Lima and Scoppola in 7.1, and [KPS, Theorem 1.1 and Corollary 1.2] for all Lipschitz monotone potentials.) In [FP] these steps are described in a few lines. The uniformity is essential here, so a complete proof is given."
In Theorem 1 and in the heading of Proposition 1 "essentially known" can become "known".

**F2. Section 7.1, "The hopping". Very minor (credit).** For the linear operator this is the setting of [FP, (1.1), (1.2)]: arbitrary exponentially decaying coefficients, of any size. *Add:* "This is the class of hopping operators of [FP, (1.1), (1.2)]; there the coefficients can be complex. Here they are real and even, because the proof uses real eigenfunctions."

**F3. Sections 7.1, "The excluded phases", and 7.4. Minor (credit).** The result for these phases has been stated before: for small hopping in [BLS, p. 471 after (II.15b): "the results of the next section have an obvious extension to this case"; Remark after Corollary 1; Corollary 2, which is stated for all real phases] and in [KPS, Remark 1.3]; for every hopping, without proof, in [FP, footnote 1 on p. 402]. *Add in 7.1, before "Proof":* "(For small hopping this is stated in [BLS, pp. 471–472, Corollaries 1 and 2] and [KPS, Remark 1.3]. For every hopping [FP, footnote 1, p. 402] says without proof that most of the results remain valid.)" In 7.4 say "the proof for the excluded phases" and not "the limit of Proposition 1 for the excluded phases".

**F4. Section 7.3, "Small denominators", and 7.4. Minor (credit).** The text gives the impression that an explicit dependence on $`m`$ and $`R`$ is new as such. In [CZ v1, Definition 4.1, Remark 4.2, Lemma 4.3 and (71)] it is explicit: for $`\sum_yk_y=0`$, $`|k|_1\le2M+2`$, $`|y|\le N`$ one has $`|\sum_yk_y\tan(\pi(\theta+y\cdot\omega))|\ge(\gamma/N^D)^\sigma`$ outside of a set of phases of measure $`\le C\gamma`$, with $`\sigma\ge28\tau M^3+(68\tau+12)M^2+(52\tau+22)M+20\tau+8`$. So $`\log\frac1\kappa`$ has the order $`M^3\log N`$ there. It is for the tangent itself; for the eigenvalues it is used only if $`\varepsilon\le(\gamma/N^D)^\sigma/(4M+4)`$.
*Corrected text* (after the list of papers): "In [CZ, Lemma 4.3 and (71)] the dependence on the number of terms and on the box is explicit, for the tangent itself ($`\log\frac1\kappa`$ of the order $`m^3\log R`$); for the eigenvalues it is used for hopping below a power of $`1/R`$ that depends on $`m`$ [CZ, Remark 4.2]." *And:* "The proof in Section 2 is different. … It works for the eigenvalues at every hopping, gives $`\log\frac1\kappa`$ of the order $`m^2\log R`$, and gives exceptional sets that consist of few short intervals, which is what Lemma 3 needs."
*In 7.4:* "the lower bound for the small denominators in Theorem 1 (for every hopping, with $`\log\frac1\kappa`$ of the order $`m^2\log R`$ and with exceptional sets that consist of few short intervals)".

**F5. Section 7.1, "Other potentials", and the references. Very minor.** [BLS] is openly available (Project Euclid). I read pp. 469–473: the quotation from [GZ] is correct, and for real data $`\hat V`$ is real and $`u`$ unitary (Theorem 1). It can be cited directly. [BLS, (III.1)] asks for the exponent $`\sigma>\nu`$ in the Diophantine condition; this is harmless, because (0.1) with $`\tau`$ implies (0.1) with every larger exponent.

**F6. Section 7.1, "Other potentials". Optional addition.** For *every* hopping there is one more class: $`g\tan(\pi(\theta+x\cdot\omega))+\delta_1W(\theta+x\cdot\omega)`$ with $`W`$ real analytic of period 1 and $`|\delta_1|`$ small, depending on all other data [FP, Theorem 2′, pp. 413–415]. (It follows from [BLS, Theorem 1], applied to $`h`$ and to the conjugated perturbation.)

**F7. Section 7.3 and 7.4. Minor (missing reference).** H. Cong, Z. Cui, Y. Shi, Z. Zhang, *Long-time localization for the discrete nonlinear Schrödinger equation with a quasi-periodic potential*, J. Math. Phys. 67 (2026) 012701, doi:10.1063/5.0238889. Abstract: "In this paper we prove the long-time localization for the 1-dimensional Maryland model under the nonlinear perturbation." It is not openly available and I found no arXiv version, so I could read only the abstract. By [CZ v1, pp. 2–5] (reference [16] there) it uses a normal form in a ball with small divisor conditions for the tangent potential. *Add it* to "Long finite times" ($`D=1`$), and *in 7.4 write:* "(I could not check the papers of Cong, Cui, Shi and Zhang and of Cong, Sun, Zhang and Zhao, which may contain lower bounds for small denominators of fixed order)".

**F8. Section 7.3. Optional additions.** (i) For the cosine potential Y. Sun, arXiv:2611.34827v1 (25 November 2026), Lemma 5.2, has a bound for sums of growing order by the Turán–Nazarov inequality three weeks before [MSWZ] (coefficients in $`\{-1,0,1\}`$, measure in $`\omega`$). (ii) A classical source for the counting in Lemma 3 is Bourgain and Goldstein, Ann. of Math. 152 (2000) 835–879 (arXiv:math-ph/0011053v1), proof of Lemma 6.1, pp. 849–850: few short intervals and an arithmetic condition, so "each interval … contains at most one point".

**F9. Cosmetic.** In (3.1) the symbol $`ℤ^{(ℤ^D)}`$ is not explained; write "for all integer vectors $`k`$ with finite support". The paper of Grempel, Fishman and Prange is named in 7.3 but is not in the list of references: Phys. Rev. Lett. 49 (1982) 833–836 (as quoted in [JL], [KPS], [FP]).

## 3. The proof, point by point

**(a) Proposition 1.** Correct for every $`\varepsilon\ne0`$, every admissible phase, all energies.
- *Signs in (1.3).* With $`z=e^{2\pi is}`$, $`-g\cot\pi s=-ig\frac{z+1}{z-1}`$; multiplication by $`e^{2\pi ix\cdot\omega}`$ is $`\hat u(\xi)\to\hat u(\xi-\omega)`$; $`\frac{w-ig}{w+ig}=-e^{2i\arctan(w/g)}`$. This gives (1.3) with $`N(E_y)\equiv\vartheta+y\cdot\omega`$. Test: $`\|Hu-E_yu\|\le7\cdot10^{-14}(1+|E_y|)`$ for the $`u`$ of part (c), $`D=1,2`$.
- *Strip for arctan.* $`\mathrm{Re}(g\pm iw)\ge\frac g2`$ for $`|\mathrm{Im}\,w|\le\frac g2`$; so $`|\arctan\frac wg|\le\frac\pi2+\frac12\log5<2.4`$, and $`|\beta_E|\le2`$ for all real $`E`$.
- *$`n_E`$ and large energies.* $`n_E^{-2}`$ is a mean of $`|E-c+ig|^{-2}`$, so $`n_E\le|E-c(\xi_0)+ig|`$. The quotient $`n_E/|E-c(\xi)+ig|\le1+4c_1/g`$ does not contain $`E`$. So $`C_1,g_1`$ do not depend on $`E`$ and $`\theta`$, and (1.4) holds for eigenvalues of any size.
- *Simplicity.* $`|f|=n_E>0`$ everywhere on $`𝕋^D`$. So $`f`$ cannot vanish, $`\tilde f/f`$ is a measurable invariant function, and it is constant by ergodicity.
- *Completeness for every admissible phase.* $`S=1`$ almost everywhere; $`S`$ is a uniformly convergent series of functions that are continuous on the set of admissible phases, which has full measure and is dense. So $`S=1`$ at each of its points.

**(b) Lemma 1.** In $`w=1/E`$, $`N\equiv-\frac g\pi w+O(w^2)`$, so the derivative at $`\infty`$ is $`-\frac g\pi\ne0`$; at finite $`E`$, $`N'>0`$. So $`N`$ is a real analytic bijection of circles with a real analytic inverse. By compactness there is a strip, and after making $`\delta`$ smaller the only pole modulo 1 is 0. $`|h_0|`$ has period 1 and $`h_0`$ is analytic in $`|\mathrm{Im}\,\vartheta|<2\delta`$, so it is bounded for $`|\mathrm{Im}\,\vartheta|\le\delta`$. $`\delta`$ depends only on $`D,g,\varepsilon`$.

**(c) Lemma 2.** $`\chi(i\eta)=x_0+\frac{4\delta}\pi i\arctan\eta`$, so $`|\zeta_0|\le\tan\frac\pi8<\frac12`$; $`\chi([-r_0,r_0])`$ covers the interval of length 1. $`|B|\le A_0`$, (2.1), Harnack (twice, constant $`C'`$), the factor $`2^{-n}`$, Hölder with $`n`$ factors $`|x-\zeta_l|^{-1/(2n)}`$ and the integral $`\le4`$ are correct. The boundary points of $`\{|\tilde G|\le\kappa\}`$ are zeros of $`\tilde G\pm\kappa`$, which are not identically zero because $`\kappa\le a_0/2`$; isolated points are allowed. The condition $`\kappa\le(a_0/A_0)^{C_\delta}`$ with $`C_\delta\ge\max\{2,2C'\}`$ gives both $`\kappa\le(a_0/A_0)^{2C'}`$ and $`\kappa\le\frac{a_0}2`$; the exponent needs $`C_\delta\ge4/\log\frac1{r_2}`$. **$`C_\delta`$ depends only on $`\delta`$**, not on $`G,A_0,a_0,z_0`$. The form of the bound is sharp: $`G(z)=\tanh^n\frac{\pi z}{4\delta}`$ attains $`\kappa^{c/\log(1/a_0)}`$.

**(d) Theorem 1.**
- *Step 1.* At $`\vartheta=-y\cdot\omega`$ all terms except that of $`y`$ vanish. Correct.
- *Step 2.* $`\deg a<N_S`$, coefficients $`\le2^{N_S}\sigma`$, (2.3), the choices $`s=\frac\delta2,\frac{3\delta}2`$ for both signs, $`|h_n^--h_n^+|=2g`$ for every $`n`$, and the displayed $`B_2`$ are correct ($`2N2^N\le4^m`$ for $`1\le N\le m`$, $`m\ge2`$). $`B_2`$ does not depend on $`\omega`$, $`R`$, $`m`$. (2.2) is true for arbitrary real points in place of $`y\cdot\omega`$; only $`\sigma>0`$ needs Step 1.
- *Step 3.* $`B_2^m\sigma\ge R^{-B_1m}`$ follows because $`-y\cdot\omega`$ is in the strip. $`B_3\ge B_1+2C_\delta\log_2B_2`$ (and larger for the other two requirements) is enough.
- *Step 4.* $`B`$ is chosen before $`A`$ and does not depend on it; $`C_A\ge B_3(A+B_3)`$ is enough.
- *Rational independence.* $`F_k`$ has poles, so it is not constant and has finitely many zeros on $`𝕋`$; there are countably many $`k`$.
- *Numerics with clusters:* see Section 5.
- *Cross-check of the order $`m^2\log R`$.* For $`\varepsilon=0`$, $`e^{i\pi N\vartheta}G_k`$ ($`N=|S|`$) is a polynomial of degree $`\le N`$ in $`e^{2\pi i\vartheta}`$. Step 1 and the Turán–Nazarov inequality [MSWZ, Lemma 4.1] give $`|\{|F_k|\le\kappa\}|\le C(\kappa R^{B_1m})^{1/N}`$, with at most $`2N`$ components. This is the same order and the same structure by another method. For $`\varepsilon\ne0`$ $`G_k`$ is not such a polynomial, and Step 2 is needed.

**(e) Lemmas 3 and 4.** The order $`B\to A=2B\tau+1\to C_*=C_A\to R_0\ge8^\tau/\gamma`$ is right. The covering intervals are one fixed finite family of at most $`Q`$ intervals; two different bad points of the box cannot lie in the same member. So the map "bad point $`\to`$ a member that contains it" is injective, also when the intervals overlap or are points. Lemma 4(c): every complete piece contains points at the distances $`0,\dots,\ell`$, so at least $`\ell+1`$ different points and at least $`\ell+1-Q`$ good ones; the incomplete last piece is simply not counted; only the index 0 costs 1; $`n=0`$ is trivial. Correct.

**(f) 6.6 (i)–(iii).** $`\log2\le𝔞(n)\le n^b+\log\frac1{c_b}`$; $`C_\psi<\infty`$ by $`b=\frac12`$. With $`C_*=B_3(B_3+2)`$ and $`T\ge𝔞(2R)`$ the length is at most $`e^{B_3𝔞(2R)-(B_3+2)T}\le e^{-2T}`$, which is (6.4). $`T=𝔞(2\ell)`$ is allowed because $`R\le\ell`$, and $`e^{-𝔞(2\ell)}>e^{-2𝔞(2\ell)}`$ is strict; no $`R_0`$ is needed. For (6.5): $`b=\frac1{2C_K}`$ gives $`𝔞(2\ell)\le2L^{1/2}+\log\frac1{c_b}`$ against $`\log\frac1\kappa=\frac L4`$. One $`b`$ for each $`K`$ is enough. The constants $`B,C_*`$ do not depend on $`K`$, so there is no circle.

**(g) 7.1.**
- *(7.1)*: derived again, equivalent to [JL, (4)–(6)]; the zeros of $`g^2+4\varepsilon^2\sin^2\pi\vartheta`$ are at $`|\mathrm{Im}\,\vartheta|=2\delta`$, so $`\delta`$ is allowed. Finite boxes agree with it, see Section 5.
- *Hopping, coefficient*: I read Section 4 for this. It uses the operator only through the eigenbasis, reality and (1.2), and $`\lambda_x`$ only as a real number, bounded by $`|\lambda|`$ and constant in time. Correct.
- *Excluded phases*: (i) choice of signs, convergence in $`\ell^2`$, and $`\varphi_y(x_0)=0`$ from the bound for $`V^{(n)}_{x_0}\varphi^{(n)}_y(x_0)`$; (ii) exactly one eigenfunction is lost, $`\varphi^{(n)}_{x_0}\to\pm\delta_{x_0}`$, and this is the direction that is removed from the space, so Parseval survives by dominated convergence; (iii) strong convergence of the groups, uniform for bounded $`t`$; (iv) compactness of $`\{|u|^{2p}u(s)\}`$, Gronwall, Fatou. All correct, and the constants are the same because they do not depend on $`n`$.
- *Other potentials*: it is clear which part is quoted (the theorem of [BLS]) and which is the author's (the text in brackets, which is correct).

**(h) Is anything in Theorem 1 already known?**
- *First sentence* (eigenbasis, simplicity, decay uniform in energy and phase): **known**, [FP] for every hopping (F1); [BLS], [KPS] for small hopping.
- *Lower bound for the small denominators:* known are bounds for the tangent itself and for small hopping: four eigenvalues, $`D=1`$ [GZ]; $`b+2`$ terms with fixed $`b`$ [LSZ, Theorem 2.4]; [WZ]; explicit in $`m`$ and $`R`$ [CZ]; perhaps also in the two papers in F7. For $`\varepsilon=0`$ it follows quickly from known tools (cross-check in (d)). I found **no** earlier source for the eigenvalues at every hopping, and none for a fixed small hopping with all $`m`$ and $`R`$.
- *Rational independence outside of a countable set:* easy from the poles; I did not find it stated.

**(i) Second derivation of the critical step:** Section 4.

*Boundary cases tried by hand:* one term ($`|S|=1`$, so also $`k=\pm\delta_y`$, a single small eigenvalue), $`n=0`$ in Lemma 2, $`m=R=2`$, $`y=z`$ and $`|y-z|\le\ell`$ in Lemma 4, clusters with $`\sigma\to0`$, phases next to a pole. All statements hold there.

*Remark on $`\theta=0`$.* $`N(-E)=1-N(E)`$, so $`h`$ is odd and $`E_{-y}=-E_y`$, $`E_0=0`$. The phase is admissible by (0.1), since $`x\cdot\omega\in\frac12+ℤ`$ would give $`2x\cdot\omega\inℤ`$. It lies in the exceptional set of Theorem 1 for all $`m,R\ge2`$. Lemma 3 still holds there: in the test exactly the $`2R+1`$ points $`|b|\le R`$ are bad.

## 4. Second derivation of (2.2), without the coefficients h<sub>n</sub><sup>±</sup>

Let $`N=|S|\le m`$, $`z_y=e^{2\pi iy\cdot\omega}`$, numbered $`z_1,\dots,z_N`$, $`p(n)=\sum_yk_yz_y^n`$, $`\sigma=\max_{0\le n<N}|p(n)|`$, $`q=e^{-\pi\delta}`$.

*A. Growth of $`p`$.* Newton interpolation at the points $`z_y`$: $`w^n=\sum_{i<N}[z_1,\dots,z_{i+1}]w^n\cdot P_i(w)`$ for $`w\in\{z_1,\dots,z_N\}`$, with $`P_i(w)=\prod_{j\le i}(w-z_j)`$. The divided difference is the complete homogeneous symmetric polynomial of degree $`n-i`$ in $`i+1`$ variables of modulus 1, so its modulus is at most $`\binom ni`$. The coefficients of $`P_i`$ have the sum of moduli at most $`2^i`$. Hence $`|p(n)|\le\sigma\sum_{i<N}\binom ni2^i`$ for $`n\ge0`$, $`|p(-n)|=|p(n)|`$, and
```math
\sum_{n\ge0}|p(n)|q^n\le\sigma\sum_{i< N}\frac{(2q)^i}{(1-q)^{i+1}}\le N2^{N-1}(1-q)^{-N}\sigma .
```

*B. Upper bound.* By Lemma 1, $`r=h+g\cot(\pi\,\cdot)`$ is analytic for $`|\mathrm{Im}\,\vartheta|<2\delta`$, so $`|\hat r(n)|\le r_{\max}e^{-3\pi\delta|n|}`$, with $`r_{\max}=\max|r|`$ on $`|\mathrm{Im}\,\vartheta|=\frac{3\delta}2`$. For $`\mathrm{Im}\,\vartheta=\delta`$, $`-g\cot\pi\vartheta=ig\bigl(1+2\sum_{n\ge1}e^{2\pi in\vartheta}\bigr)`$. So on this line, and by reflection on $`\mathrm{Im}\,\vartheta=-\delta`$,
```math
|F_k|\le(2g+2r_{\max})\,N2^{N-1}(1-q)^{-N}\sigma .
```
Multiply by $`\prod|\sin|\le e^{\pi\delta N}`$ and use the maximum principle for $`G_k`$.

*C. Lower bound.* The poles of $`F_k(\vartheta)e^{-2\pi in\vartheta}`$ between $`\mathrm{Im}\,\vartheta=\mp\frac\delta2`$ in one period are $`-y\cdot\omega`$, with residues $`-\frac g\pi k_yz_y^n`$. By the residue theorem, for *every* $`n`$,
```math
2g\,|p(n)|\le2\cosh(\pi n\delta)\,\sup_{|\mathrm{Im}\,\vartheta|=\delta/2}|F_k| .
```
Take $`0\le n<N`$ with $`|p(n)|=\sigma`$, and use $`\prod|\sin|\ge(\sinh\frac{\pi\delta}2)^N`$ on these lines.

This is (2.2) with $`B_2'=\max\{1,2g+2r_{\max},\frac1g\}\cdot4e^{\pi\delta}/\min\{1-q,\sinh\frac{\pi\delta}2\}`$. $`\square`$

## 5. Numerical tests (tests, not proofs; floating point or multiprecision, not interval arithmetic)

The programs and their outputs are in `checks/maryland-model-a`.

- `num1`: finite boxes, $`D=1`$ (601 and 1201 sites, $`\varepsilon=1,3,-1`$) and $`D=2`$ ($`41^2`$, $`45^2`$): relative error of the eigenvalues at most $`10^{-12}`$ for $`D=1`$, $`10^{-9}`$ with $`\theta`$ at distance $`10^{-7}`$ from a pole ($`|E|`$ up to $`3\cdot10^6`$), at most $`1.5\cdot10^{-8}`$ for $`D=2`$; excluded phases $`1.2\cdot10^{-13}`$.
- `num7`: the functions $`v_E`$ of Proposition 1 (c) satisfy the equation up to $`7\cdot10^{-14}`$; $`\sum_y|\varphi_y(0)|^2\to1`$, for $`D=2`$ too (0.99986 and 0.99999 for $`|y|\le24`$); $`v_E\to\pm\delta_0`$ for $`E\to\pm\infty`$.
- `num2` (160 digits): (2.2), (2.3) and $`|h_n^--h_n^+|=2g`$ for clusters of points $`y\cdot\omega`$ with distances down to $`1.1\cdot10^{-13}`$ and $`\sigma`$ down to $`6\cdot10^{-47}`$. The quotient of the two suprema stays between 1.0 and 6.6. (The identity $`|h_n^--h_n^+|=2g`$ is confirmed up to the quadrature error: below $`10^{-25}`$ for three pairs $`(g,\varepsilon)`$, but only $`3\cdot10^{-5}`$ for $`(0.2,5)`$, where $`\delta=0.003`$.)
- `num3` (120 digits, 40 vectors $`k`$, 4 pairs $`(g,\varepsilon)`$): all three parts of the second derivation. Sets $`\{|F_k|\le\kappa\}`$ for clusters at distance $`10^{-6}`$: 2 or 3 components (1 for five generic points); length $`1.3\cdot10^{-9}`$ (second difference) and $`6.4\cdot10^{-5}`$ (third difference) at $`\kappa=10^{-20}`$, and proportional to $`\kappa`$ for smaller $`\kappa`$.
- `num4`: (2.2) for $`D=2`$, with $`h`$ computed by inversion of $`N`$ in the complex domain, 12 vectors $`k`$ (the same identity up to $`3\cdot10^{-8}`$).
- `num5`: Lemma 4(c) for random bad sets with at most $`Q`$ bad points in every box ($`D=1,2`$, $`Q=2,3`$).
- `num6`: bad points along orbits of 40001 points, $`D=1`$, $`(m,R)=(3,4),(4,3),(4,5)`$. For $`\theta=0`$ and $`\kappa=10^{-8}`$ the bad points are exactly $`|b|\le R`$. For two other phases there are none, or two (next to an almost exact resonance).

## 6. Sources (read by me at the places named)

[FP] Comm. Math. Phys. 95 (1984) 401–425 (Web Archive copy of Project Euclid): p. 402, Section 3. [BLS] Comm. Math. Phys. 88 (1983) 465–477 (same way): pp. 469–473. [Si] Ann. Physics 159 (1985) 157–183 (author's page): (8), (9), (2.23), Theorem 3, Remark 1. [JL] arXiv:1611.10027v1 (30 November 2016): (2)–(6), Theorem 1.1, Remarks 1.3, 1.4. [KPS] arXiv:2408.05650v2 (23 September 2025): Theorem 1.1, Corollary 1.2, Remark 1.3. [GZ] SIAM J. Math. Anal. 45 (2013) 3651–3689 (author's page): Lemma 3.1, Appendix A. [LSZ] arXiv:2502.16397v1 (23 February 2025): Sections 1.3 and 2, Theorem 2.4, Remark 2.4. [CZ] arXiv:2605.16624v1 (15 May 2026; withdrawn in v2, 19 May 2026): Introduction, Section 4.1, Appendix B. [MSWZ] arXiv:2612.26818v1 (16 December 2026): Section 1.1, Theorem 1.2, Lemmas 4.1, 4.2. [WZ] Discrete Contin. Dyn. Syst. 56 (2026) 476–500: introduction and Theorem 1.1 only. Sun, arXiv:2611.34827v1 (25 November 2026): Section 5.2. Bourgain–Goldstein, arXiv:math-ph/0011053v1 (1 November 2000): Sections 6, 7.
The quotations from [FP], [Si], [JL], [KPS], [GZ], [LSZ], [WZ], [CZ], [MSWZ] in the two paragraphs of 7.3 are correct, except for F1.

Not openly available: Cong–Cui–Shi–Zhang (J. Math. Phys. 2026, abstract only); Cong–Sun–Zhang–Zhao (J. Differential Equations 490 (2027) 114957); the proofs of [WZ]. Not opened: Grempel–Fishman–Prange (1982).
Searches for earlier versions of Theorem 1 (arXiv, OpenAlex, Crossref, web; 31 December 2026, UTC) found nothing beyond the papers above. This is not a proof of novelty.

## 7. Not checked

Sections 4, 5, 6.1–6.5, 6.6 (iv)–(vi) and the nonlinear literature belong to the other auditor. I read Section 4 only as far as the remarks in 7.1 need it, and I used (5.1), (5.2) as they are stated. I did not look at other reports or at the author's working notes.
