# Corrections to `RESULT.md`

*Display version of 31 December 2026: the formulas are written in the form that GitHub shows without damage. The content is unchanged.*

Source: report of an internal referee who read the complete text (verdict: "correct after minor corrections; no fatal error and no gap in the proofs of Theorems 1, 2, 3 and Corollary 1"). RESULT.md itself is not changed. Every item gives the place and the replacement. Items 1–4 matter for the claims; the others are wording, one missing line, and references. No theorem, no lemma and no constant changes.

## A. Corrections which concern the claims

**1. Section 8, first paragraph: attribution.** "The format of Theorem 1 is that of the theorem of Fröhlich, Spencer and Wayne as quoted by Bourgain" is wrong. *Replace by:* "The format of Theorem 1 (a prescribed sequence $`I_j`$; then for a set of $`v`$ of probability close to one there is a torus near these actions) is the one in which the theorem of Fröhlich, Spencer and Wayne is stated in Yuan's survey (arXiv:1212.4559v1, Theorem 1). Bourgain (2006, Theorem 1.1) states it as: for a typical realisation of the potential there is an 'abundance' of invariant tori of full dimension; compare Corollary 2 (item 3 of CORRECTIONS.md)."

**2. Title, Section 0 (Theorem 2), Section 1.3 (sentence after Theorem 2), Section 8 ("Sharpness"): what "sharp" means.** Theorem 2 is correct as stated. It excludes solutions which stay within the relative distance $`\kappa_0`$ of the *prescribed* sequence. It does not exclude tori with actions *comparable* to $`w_j^{-M}`$, and this has to be said.

* Title: "... existence for every power above the borderline of summability, and failure of persistence for prescribed power laws at and below it".
* Section 0, Theorem 2: "The power $`d/r`$ is sharp for prescribed power laws ($`r`$ an integer): for an explicit coupling of the same class ... no solution at all stays within a fixed small relative distance of the actions $`I_j=w_j^{-M}`$ if $`0<M\le d/r`$."
* Section 8, add to "Sharpness": "The system of Theorem 2 is a product of integrable systems with two degrees of freedom, and *for every $`M>0`$, every $`v`$ and every $`\varepsilon>0`$ it has invariant tori of full dimension with linear flow, rationally independent frequencies and actions between $`C_M^{-1}w_j^{-M}`$ and $`C_Mw_j^{-M}`$.*

  *Proof.* Use the notation of Section 7. The set of all $`(z_x,z_{x'})`$ with given $`S>0`$ and given $`\sigma\in(-1,1)`$ is invariant; it is the preimage of a circle under the Hopf map onto the sphere $`u^2+p^2+q^2=1`$, i.e. a two-dimensional torus. On it $`|u|\le|\nu\sigma|+|\mu|(1-\sigma^2)^{1/2}`$. Since $`\min(|\nu|,|\mu|)\le2^{-1/2}<\frac34`$, there is an open set of $`\sigma`$ (near $`0`$ if $`|\mu|\le|\nu|`$, near $`1`$ otherwise) with $`|u|\le\frac34`$, i.e. $`\frac18S\le|z_x|^2,|z_{x'}|^2\le\frac78S`$ for all times. Take $`S`$ close to $`I_x+I_{x'}`$. The phases of the pair rotate with the frequencies $`\varpi\pm\frac12\Omega`$ with $`\varpi=\frac12(v_x+v_{x'})+\varepsilon rS^r\mu\sigma`$ and $`\Omega=\Omega(S)`$ (the mean value of $`G/S=p`$ along the orbit is $`\mu\sigma`$). For $`(k_1,k_2)\inℤ^2\setminus\{0\}`$ the function $`k_1(\varpi+\frac12\Omega)+k_2(\varpi-\frac12\Omega)`$ of $`(S,\sigma)`$ is real analytic and not constant: if $`k_1+k_2\ne0`$ it depends on $`\sigma`$, because $`\mu\neq0`$, and otherwise it equals $`k_1\Omega(S)`$. Hence, if the pairs $`(S,\sigma)`$ of all pairs of sites are chosen at random in small intervals, independently, then almost surely every finite set of frequencies is rationally independent. ∎

  So Theorem 2 is a statement on the *persistence of prescribed action sequences* (this is the format of Theorem 1), not on the non-existence of tori with slowly decaying actions. The coupling of Theorem 2 acts on every second bond only. It belongs to the class $`𝒫`$, but it is not translation invariant; for the translation invariant coupling on all bonds the failure for $`M\le d/r`$ is not proved here."

**3. Section 8, "Quantifiers": the remark on Fubini's theorem.** The remark is stated without proof, and $`a\in[1,2]^J`$ violates $`I_j\le1`$. *Replace the sentences "The same argument works for ... and all small $`A`$" by:*

> **Corollary 2.** *Let $`P\in𝒫`$, $`M>d/r`$, $`I^a_j=a_jw_j^{-M}`$, and let $`a=(a_j)_{j\in J}`$ be uniformly distributed on $`[\frac12,1]^J`$, independent of $`v`$.*
>
> *(a) There are $`C`$ and $`\varepsilon_0>0`$, independent of $`\varepsilon`$, such that for $`0<\varepsilon\le\varepsilon_0`$ there is a set of $`v`$ of probability at least $`1-C\varepsilon^{1/200}`$ such that for each $`v`$ in it the torus of Theorem 1 with $`I=I^a`$ exists for all $`a`$ outside a set of measure at most $`\varepsilon^{1/200}`$.*
>
> *(b) For almost every $`v`$ the statement of Corollary 1 holds with $`a_jw_j^{-M}`$ in place of $`w_j^{-M}`$ for almost every $`a`$ ($`A_0`$ and $`C`$ depend on $`v`$ and $`a`$).*
>
> *(c) For almost every $`v`$ and every $`A_1>0`$ the system with coupling constant $`1`$ has uncountably many pairwise disjoint invariant tori of full dimension with linear flow, on each of which $`\frac14w_j^{-M}\le|z_j|^2/A\le2w_j^{-M}`$ for all $`j`$, with some $`A<A_1`$.*
>
> *Proof.* (1.2) holds for all $`I^a`$ with the same constants $`C_0,\vartheta`$, so the constants of Theorem 1 do not depend on $`a`$. We choose the integers $`n_l`$ of Section 5.6 by a fixed rule: the smallest integer which satisfies the finitely many conditions imposed there, with thresholds $`t_l`$ determined by a fixed enumeration of $`ℤ^J_{\rm fin}`$. Then all objects of the construction in finite volume (the numbers $`\tau_j`$, which are piecewise constant functions of $`a_j`$, the boxes, the coefficients of the Hamiltonians, the numbers $`r_n,q_n`$) are obtained by countably many operations from Borel functions of $`(v,a)`$. Hence the good sets in finite volume, and the set $`ℰ(\varepsilon)`$ of all $`(v,a)`$ such that $`v`$ is in the good set of Theorem 1 for $`I=I^a`$ (an upper limit of such sets, see Section 6.1), are Borel sets in the product space. By Theorem 1 the complement of $`ℰ(\varepsilon)`$ has measure at most $`C\varepsilon^{1/100}`$, and Chebyshev's inequality gives (a). For (b) let $`A_i=i^{-q}`$, $`\varepsilon_i=A_i^r`$ as in Section 6.3; by the Borel–Cantelli lemma in the product space almost every $`(v,a)`$ belongs to $`ℰ(\varepsilon_i)`$ for all large $`i`$, and the rest of the proof of Corollary 1 is unchanged. Use Fubini's theorem.
>
> (c) Let $`v`$ be as in (b). There are arbitrarily large $`i`$ for which the set of all $`a`$ with $`(v,a)\inℰ(\varepsilon_i)`$ has positive measure. A given torus is the torus of Theorem 1 for the parameter $`a`$ only if $`|a_j-|z_j|^2/(A_iw_j^{-M})|\le C\varepsilon_i^{c}`$ for all $`j`$, where $`z`$ is an arbitrary point of the torus. If $`i`$ is so large that $`8C\varepsilon_i^c\le1`$, each of these infinitely many independent conditions has probability at most $`\frac12`$; so the set of these $`a`$ has measure zero, and countably many tori do not suffice for a set of $`a`$ of positive measure. Finally, bounded solutions of (1.1) are determined by their initial values (item 13 below), and each torus is the closure of each of its orbits in the product topology. Hence two of the tori which have a common point are equal. ∎

**4. Section 0, last paragraph.** "no union bound over the infinitely many resonances, and hence no 'approximation function' in the sense of Rüssmann and Pöschel, is needed" is too strong. *Replace by:* "for the convergence of the iteration no union bound over the infinitely many resonances, and hence no 'approximation function' in the sense of Rüssmann and Pöschel, is needed. (Union bounds are used only for the finitely many resonances per site which are removed in Section 5.3 and for the qualitative rational independence of the frequencies in Section 5.6.)"

## B. Wording

**5. Corollary 1 (and its line in Section 0; Section 6.3).** For a given $`v`$ only *countably many* tori are constructed, one for each $`A_i=i^{-q}`$; the torus "for $`A`$" is the torus for $`A_i`$ with $`A_{i+1}<A\le A_i`$. *Add this sentence after Corollary 1.* In Section 6.3 the last inequality uses $`A>A_{i+1}`$, i.e. $`1/i\le2/(i+1)<2A^{1/q}`$ (the constant $`C`$ changes).

**6. Section 8, "Prescribed are the actions ...".** "$`\omega`$ is a function of $`v`$, defined on the good set" is not shown, because $`\omega`$ is obtained in Section 6.1 as a limit along a subsequence which may depend on $`v`$. *Replace by:* "The frequencies are not prescribed; $`\omega`$ is found together with the torus. We claim neither uniqueness of $`\omega`$ nor a measurable dependence on $`v`$, and no result for prescribed $`\omega`$."

**7. Section 0: scope.** (a) Instead of "for exactly this class": "for this class with $`V_j`$ independent and uniformly distributed (or with densities bounded from above and below, see Section 8; Bourgain does not specify the law of $`V_j`$)". (b) In the line on Theorem 2 add "($`r`$ an integer)". For odd degrees ($`r=\frac12,\frac32,\dots`$) no optimality is shown.

**8. Section 1.3, sentence after Theorem 1.** "So the actions are prescribed" → "So the actions are prescribed up to a relative error $`O(\varepsilon^c)`$, uniformly in $`j`$".

**9. Section 8, "Easy extensions".** Add: "The constants, in particular $`m_*`$ and $`\varepsilon_0`$, then depend also on the bounds of the densities." And replace the last sentence by: "Condition (1.2) also covers exponentially decaying actions $`e^{-c|j|}`$, but not the super-exponential sequences of Fröhlich, Spencer and Wayne, since the quotients of neighbours have to be bounded. So Theorem 1 does not contain their theorem."

**10. Internal words.** Delete in Section 0 the paragraph "Verdict for target (a) ... not treated here", in Section 8 the word "(claimed)" and the sentence "Target (b) of the task is therefore open here".

**11. $`|j|^{-M}`$ at $`j=0`$.** In Sections 0 and 8 write $`w_j^{-M}`$; for the last example in "Sharpness" write $`w_j^{-d/r}(\log(2+w_j))^{-a}`$. In Section 0 the symbol $`o(1)`$ refers to the coupling constant tending to $`0`$.

## C. Proofs: missing lines

**12. Section 4.3, first paragraph:** "(by (3.2) $`s\delta_nK_{n+1}\ge m_n`$)". (3.2) contains no factor $`m_n`$. *Replace by:* "(since $`m_n\le C2^{10^{-4}m_n}`$ we have $`m_n/(s\delta_n)=320\cdot2^nm_n\le C2^n2^{10^{-4}m_n}\le2^{m_n/1600}\le K_{n+1}`$ by (3.2) with $`a=5.25\cdot10^{-4}`$)".

**13. Uniqueness of solutions (Theorem 1(iv), Corollary 1).** *Add after (1.1):* "The vector field of (1.1) is Lipschitz continuous on bounded subsets of $`\ell^\infty(J)`$. Hence bounded solutions are determined by their initial values, and a set which is a union of bounded orbits is invariant in the class of bounded solutions." (Proof: the derivative of the $`j`$-th component with respect to $`z_k,\bar z_k`$ vanishes for $`|k-j|>2R`$ and is bounded on bounded sets; apply Gronwall's inequality in $`\ell^\infty`$.)

**14. Section 5.7:** (5.9) is an estimate with the weight $`W_0`$ for series which contain the parameters. Before (2.7) is applied with the weight $`W^I`$ the values of the parameters have to be inserted as in Section 4.5; by (3.4) this does not increase the quasi-norms.

**15. Section 1.3 or 4, size of the constants.** The inequalities of Section 4 hold only for very large $`m_0`$ (the worst condition is the one in item 12; $`m_0`$ has to be of the order of $`4\cdot10^4`$). So $`\varepsilon_0`$ is extremely small (less than $`2^{-200000}`$). No attempt was made to improve it.

## D. References to be added in Section 9

* For power-law decay in related but different systems see L. Corsi, G. Gentile, M. Procesi, arXiv:2404.09025v1 (13 April 2024), and R. Bottini, L. Corsi, arXiv:2612.20670v1 (13 December 2026): maximal tori with power-law actions for infinitely many rotators; the coupling has to decay with the site faster than any power (no random frequencies), so (3.24) is not covered.
* H. Cong, Z. Liu, Z. Zhang, J. Zhao, J. Stat. Phys. 193 (2026), no. 10, 132: short range lattice systems for any fixed $`V`$, "plenty of full-dimensional KAM tori" (abstract), decay $`e^{-\ln^\sigma|j|}`$, $`\sigma>1`$.
* G. Benettin, J. Fröhlich, A. Giorgilli, Comm. Math. Phys. 119 (1988), 95–108: random lattice systems with power-law data, for long finite times.
* X. Yuan, arXiv:1212.4559v1: Theorem 1 (statement of the theorem of Fröhlich, Spencer and Wayne) and Problem 1.

(All four were read by another AI agent of this project.)

## E. Notation (no change necessary)

The same letters have different meanings in different sections: $`K`$ (embedding; the integer $`\lceil40/\kappa\rceil`$ in Section 5; $`K_n`$), $`\kappa`$ ($`1-\vartheta`$ in Section 5; a bound for $`|u|`$ in Section 7), $`\sigma`$ (width of the analyticity domain; constant of motion in Section 7), $`G`$ (good set; a function in (2.11); $`2\,\mathrm{Re}(z_x\bar z_{x'})`$ in Section 7), $`D`$ (degree; $`D_\sigma`$; $`D_{x,k}`$), $`T`$ (time; substitution), $`q`$ (weight; $`q_n`$; exponent in Section 6.3; a component in Section 7).

## F. Added after the external audit A (30 December 2026, 07:30 UTC; Sections 2 to 4 and Theorem 3: "valid with minor fixes")

All findings are right. (F2 is item 12, the remark on the interface with Section 5.7 is item 14, the remark on the size of $`m_*`$ is item 15.) No statement and no constant changes.

**16. (F1) Lemma 4, hypothesis.** Add the condition $`l\cdot\omega(0)\ne0`$: "Let $`\lambda=(l,m,\alpha)`$ with $`l\ne0`$, $`l\cdot\omega(0)\ne0`$ and $`2|l|\nu\le|l\cdot\omega(0)|^s`$." It holds in Section 4.2, where $`|l\cdot\omega^{(n)}(c_{n+1})|\ge\chi_{n+1}>0`$.

**17. (F3) Section 4.4.** Add: "We put $`r_{n+1}=0`$ outside $`G_n`$; $`𝔉_{n+1}`$ is finite, so all expectations are finite."

**18. (F4) Section 4.5, end of "Convergence".** Add: "The Fourier coefficients of $`A_k^{(n)}(\cdot,0)`$, $`B_k^{(n)}(\cdot,0)`$ converge to those of $`A_k,B_k`$; as $`\sigma_n\ge\frac12`$, (b) follows from (4.10) and Fatou's lemma."

**19. (F5) Section 4.5, "Dynamics".** Add: "At the parameter $`v`$ the Hamiltonian $`H_n`$ is analytic in a neighbourhood of $`\{\theta\in𝕋^\Lambda,\ |y|_\infty\le1\}`$; as $`|y_n|_\infty\le2Tr_n^{10}<1`$, the solution exists on $`[-T,T]`$." And, for the Lipschitz constant: "$`\sum_{l,m}(|l|+|m|)|A^{(n)}_{k;l,m}|\le|A_k^{(n)}|_{k,\sigma_n}^{1/s}`$, because $`x\le e^{x/2}`$; the same for $`B^{(n)}`$."

**20. (Remarks 1 and 2 of the audit) Section 4.5.** Add: "$`\omega`$ is a pointwise limit on $`G`$ of Borel functions, so the event in (d) is measurable. For almost every $`v\in G`$ every $`l\ne0`$ is postponed only finitely often: by (d) $`l\cdot\omega(v)\ne0`$ almost surely, and then $`|l\cdot\omega^{(n)}(v)|>2\chi_{n+1}`$ for all large $`n`$ by (4.11)."

## G. Added after the second audit (30 December 2026; Sections 1 and 5 to 9: "valid with minor fixes")

No theorem and no constant changes. The findings F1, F2, F3, F6, F7 and F8 of `AUDIT-2.md` are items 3, 1, 7, 13, 9 and 6 above, and F9 is items 4, 5 and 24.

**21. (F4) Names and sources.** "H. Tong and Y. Li" must be "Z. Tong and Y. Li" (Zhicheng Tong, Yong Li). The theorem of Fröhlich, Spencer and Wayne is not quoted from the same source in the two papers of Bourgain: the survey of 2004 cites J. Stat. Phys. 42 (1986), 247–274; the paper of 2006 cites *An invariant torus for nearly integrable Hamiltonian systems with infinitely many degrees of freedom*, Lecture Notes in Phys. 262 (1986), 256–268.

**22. (F4) An earlier statement of the problem.** S. Kuksin, *Fifteen years of KAM for PDE*, Amer. Math. Soc. Transl. (2) 212 (2004), 237–258, Problem 7.1, asks what happens under perturbations to tori of infinite dimension whose actions decay as a power (for Hamiltonian partial differential equations in one space dimension). Yuan attributes his Problem 1 to Kuksin and Bourgain.

**23. (F5) Theorem 2 for odd degrees.** Theorem 2 is proved for integers $`r`$. `AUDIT-2.md`, finding F5, contains a short proof that the same borderline holds for every $`r`$ with $`2r\inℕ`$, with a coupling on single sites that is not gauge invariant.

**24. (F9) Title.** "failure below it" stands for: failure at and below the borderline, for a suitable coupling and for prescribed actions.

**25. (Added later on 30 December 2026) Section 8, "Quantifiers", last sentence.** On the union of the tori see now `NOTE-GIVEN-DATUM.md` in this folder: for small $`\varepsilon`$, most $`v`$ and random data of polynomial decay with independent components, for instance Gaussian ones, the initial data whose solutions lie on tori of full dimension have nearly full measure with respect to the law of the data (Corollary 1 there). For lattices with an on-site quartic term and arbitrary fixed $`V_j`$, without random parameters, see `NOTE-LATTICE-WITHOUT-PARAMETERS.md`.
