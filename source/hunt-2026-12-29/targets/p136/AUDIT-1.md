*Written by an independent AI agent (Grok Bot using Grok Build) about `NOTE.md`: Sections 0 to 3, 4.1 to 4.5, 4.11, 4.12, 5 and 6. No human has checked the proof or this report. sha256 of the original report: 72eb9c026043a171fe08b8a7a842c5cd0ffef1a62bb4d265b911aea99f57eac0; only names of files and the way in which the formulas are written are changed here.*

# Audit of p136, version 1, part A

**Object.** `NOTE.md`, "Actions of small solutions of perturbed cubic NLS on the circle: stability for all entire data, instability for data in a fixed strip", sha256 `1bde2bbd61562f0625e8d7171fa010f4d72efde262a2d5375d86897c72cface4` (checked at the beginning and at the end).
**My part.** Sections 0 to 3, 4.1 to 4.5, 4.11, 4.12, 5, 6. Section 4.11 rests on 4.6 to 4.10, so I also read those sections and re-derived their inequalities. The other referee has the weight there.
**Independence.** I did not open the author's folder or any other report.
**Date.** 30 December 2026.

---

## 1. Verdict

| Item | Verdict |
|---|---|
| Lemma 1.1, and 1.3 (scaling, (1.5) to (1.9)) | VALID |
| Lemma 2.1 | VALID |
| Lemma 2.2, with 2.2 (classes $`ℱ(d,q)`$) | VALID |
| Theorem 1 (2.4, 2.5) | VALID |
| Corollary 1.1 | VALID |
| Corollary 1.2 | VALID |
| Corollary 1.3 | VALID WITH MINOR FIXES (F1; the repair is complete) |
| Theorem 2, with the remark after its proof | VALID |
| 4.1 ($`F`$ is in the class) and 4.2 (slow system) | VALID |
| Lemma 4.1 | VALID |
| 4.4 (parameters) and 4.5 (reduction, truncation, (W1) to (W4)) | VALID |
| Theorem 3 (4.11), given 4.6 to 4.10 | VALID |
| Corollary 4.9 | VALID |
| Statement (0.6) | VALID |
| Sections 5 and 6 (scope, sources, novelty) | VALID WITH MINOR FIXES (F2 to F6) |
| **My part as a whole** | **VALID WITH MINOR FIXES** |

I found no gap and no false theorem. One proof sentence is not right as written and has a short, complete repair (F1). The other findings concern credit, missing references, scope and presentation. The credit points (F2 to F5) should be corrected before the note is shown to others. In 4.6 to 4.10 I also found no gap.

---

## 2. Findings

### F1. Proof of Corollary 1.3, last lines of 2.6. MINOR, repair complete.

*Text:* "as $`|J|^2_{\ell^2(ℤ)}=2|J|^2_{\ell^2(ℕ)}`$, the rest of the proof is unchanged."

*What is wrong.* Lemma 2.1 is applied in $`\ell^2(ℕ)`$, so in the norm of $`\ell^2(ℤ)`$ one only has $`|J(0)-J^*|\le\sqrt2\,r`$. With $`𝒰`$ and 2.4 as written this gives $`|J(t)-J^*|^2\le2r^2+\frac14r^2+\frac14r^2=\frac52r^2`$. That is not smaller than $`\frac94r^2`$, so the continuity argument does not close. If all norms are read in $`\ell^2(ℕ)`$, then (2.7) is fine, but (2.1) holds only for symmetric $`J(v)`$, while the brackets are computed on an open subset of $`H^1`$.

*Corrected text.* "Extend $`J^*`$ symmetrically to $`ℤ`$ with $`J_0^*=0`$. Then $`k\cdot J^*=k^s\cdot J^*`$ and $`|J(0)-J^*|_{\ell^2(ℤ)}\le\sqrt2\,r`$. Since $`\sum k_n=0`$, we have $`|k|_{\ell^2}\le|k|_1/\sqrt2\le K/\sqrt2`$. So we may replace the condition $`|J(v)-J^*|<\frac32r`$ in the definition of $`𝒰`$ by $`|J(v)-J^*|<\frac3{\sqrt2}r`$: (2.1) still holds, because $`2Kr-\frac K{\sqrt2}\cdot\frac3{\sqrt2}r=\frac12Kr`$. In 2.4 we get $`|J(t)-J^*|^2\le2r^2+\frac12r^2<\frac92r^2`$, and the rest is unchanged up to constants."

*Another repair.* Keep $`𝒰`$ (note $`\sqrt2<\frac32`$) and choose $`C`$ in $`r_0`$ and $`c`$ so that both error terms in (2.7) are at most $`r^2/16`$. Then $`|J(t)-J^*|^2\le\frac{17}8r^2<\frac94r^2`$.

### F2. The source of the question is not cited; two terms are not defined. MINOR.

* "Bourgain (1997)" in the first line has no entry in the reference list. Add: J. Bourgain, *Quasi-periodic solutions of Hamiltonian evolution equations*, in: Stochastic Processes and Functional Analysis, Lect. Notes Pure Appl. Math. 186 (1997), 17–38; preprint IHES/M/95/79 (August 1995), "Further Comments", pp. 19–20.
* Section 5, "Settled", items 1 and 2: "form (a) of the question" and "form (b) of the question" are never defined. Delete the words or define them.

The sentence that Bourgain asked for a counterpart is fair. He writes: "The question we address is to what extend such result may be formulated for Hamiltonian PDE's", and later "Presently, there do not seem to be satisfactory PDE counterparts …".

### F3. Credit for typical data (Section 6). MINOR for the mathematics, needed for fairness.

The note gives Bernier–Faou–Grébert as the source for generic small data and all power times. The first such result without external parameters is J. Bourgain, *On diffusion in high-dimensional Hamiltonian systems and PDE*, J. Anal. Math. 80 (2000), 1–35, doi:10.1007/BF02791532. Evidence:

* [BFG], arXiv:1812.11414v1, p. 3: "Then Bourgain in [Bou00] used the same idea to prove that for many random small initial data the solution of (NLS) satisfies (1)."
* [BC], arXiv:2402.04122v2, p. 4: "It extends the results [Bou00a, BFG20] in the one-dimensional case".
* Bernier–Procesi, arXiv:2610.26044v1, introduction: "it has been proven in [Bou00, BFG20, BC24] the so called almost global stability of small, smooth and random initial data to (NLS)".
* Review Zbl 0964.35143: typical data stay of size $`C\varepsilon`$ in $`H^s`$ for $`|t|<\varepsilon^{-B}`$. The review adds that at the end the author "exhibits a diffusive Hamiltonian even in a finite-dimensional (though big) space".

### F4. Credit for Bambusi (first paragraph and Section 6). MINOR for the mathematics, needed for fairness.

* The first paragraph says that Pöschel "proved one" for data close to finite dimensional subspaces. That theorem is Bambusi's; Pöschel's own abstract says so. He gave a simpler proof.
* Pöschel's Remark 3 begins: "Condition (4) is satisfied for certain classes of entire functions, as explained by Bambusi [1]." The note leaves this out.
* Bambusi's Corollary 1.4 with Remark 1.5 (preprint mp_arc 98-153, pp. 3–4; local nonlinearities, Dirichlet conditions) already covers *all* small data in spaces with weights $`e^{\beta k^\alpha}`$, $`\alpha>1`$. His times are longer than every power of $`1/\varepsilon`$, so longer than in Corollary 1.2. His bound for the actions is $`C\varepsilon^2\eta(\varepsilon)`$, where $`\eta\to0`$ more slowly than every power of $`\varepsilon`$ (Remark 1.6), so weaker than in Corollary 1.2.
* In Remark 1.8 he announces the extension to weights $`e^{kg(k)}`$ with $`g(k)/\log k\to\infty`$; it "could be proved", and no proof is given. The note says that he "states" it. Write "announces without proof".
* The new part of Corollary 1.2 is the step to all entire data, with power times.
* The paragraph "Search" says that only results for generic data, with external parameters, or near finite dimensional tori were found. Add Bambusi's result for all data in some spaces of entire functions.

### F5. Missing references on the negative side and on the method (Section 6). MINOR.

* **Kuksin**, *Fifteen years of KAM for PDE*, Amer. Math. Soc. Transl. (2) 212 (2004), 237–258. I read Sections 6 and 7 in the ETH preprint of 2002, doi:10.3929/ethz-a-004447062. Page 22 has Problem 7.5 ("Prove or disprove" a Nekhoroshev statement for the perturbed KdV equation; he adds that it might be easier for $`u_0`$ analytic in "a fixed complex strip") and Problem 7.6 (diffusion). Theorem 3 answers the analogous statement for small solutions of the cubic NLS with non-local perturbations negatively. Problems 7.5 and 7.6 themselves are not touched, and the note should say so.
* **Failure was expected.** [BC], p. 3, on the preservation of all actions for all small data of (NLS) on flat tori: "we expect (1.2) and (1.3) to be false after some polynomial time scales $`T(\varepsilon)\sim\varepsilon^{-\alpha}`$". Bernier–Camps–Grébert–Wang, arXiv:2310.16476v2, p. 4, ask for a result "valid for any small initial condition". They call the convexity method "very tempting in the case of resonant PDEs", but consider [BK05] "not very optimistic" about it.
* **Bourgain–Kaloshin (2005).** The note says that only the abstract could be read. According to its Crossref record the article is in the publisher's open archive (Elsevier user licence, since 2013). The site refused my tools, so I could not read it either. The author should read at least the introduction and Part I before the novelty claim is final. The paraphrase in the note agrees with the abstract.
* **Bourgain**, *Remarks on stability and diffusion …*, Ergodic Theory Dynam. Systems 24 (2004), 1331–1357, doi:10.1017/S0143385703000750. The abstract announces "Particular emphasis is given on Nekhoroshev stability" and "Some new results". I could read only the abstract. The note should cite the paper and say whether it was readable.
* **Faou–Grébert**, *A Nekhoroshev-type theorem for the nonlinear Schrödinger equation on the torus*, Analysis & PDE 6 (2013), 1243–1262, arXiv:1003.4845v1, Theorem 1.1. With a typical convolution potential, the actions of *all* small data analytic in a strip are stable for times longer than every power of $`1/\varepsilon`$. This is the natural contrast to Theorem 3, where the linear part is completely resonant, and it deserves a sentence.
* **Bounemoura**, arXiv:1006.2296v2: drift in polynomial time for quasi-convex systems whose perturbation is not small with respect to the number of degrees of freedom.
* **Yu–Li**, arXiv:2610.29307v1 (21 October 2026): unstable solutions for two specially constructed non-local Hamiltonian PDE on the circle. Their linear frequencies satisfy arithmetic conditions, and a weighted norm grows. The construction is related, the statement is different.
* **Variational method.** "Standard ideas in finite dimension" needs names. Kaloshin–Levi–Saprykina, *Arnold diffusion in a pendulum lattice*, arXiv:1104.0580v1, build orbits as "geodesics in a Jacobi metric … constructed by concatenating geodesic segments"; for the variational approach they credit Bessi and Mather. For infinite lattices there is also Giuliani–Guardia, arXiv:2204.10602, with a different method (hyperbolic tori and heteroclinic orbits).
* **Bambusi–Gérard**, Math. Z. 307 (2024), arXiv:2312.02833v1: another convexity-based theorem for a PDE, with data near finite gap tori.
* **Publication data.** [BFG]: Annals of PDE 6 (2020), doi:10.1007/s40818-020-00089-5. [BC]: J. Éc. polytech. Math. 12 (2025), 713–800, doi:10.5802/jep.300.

### F6. Scope sentences. MINOR.

* The data in Theorem 3 depend on $`\varepsilon`$: the length of the chain is about $`\log(1/\varepsilon)`$, and the phases change too. The quantifiers in Theorem 3 and in "Answer in short" are right, but Section 5 should say this openly. Add: "The data in Theorem 3 depend on $`\varepsilon`$; they stay in $`\varepsilon`$ times a bounded subset of the analytic class. For one fixed analytic profile $`v_0`$ and $`u(0)=\varepsilon v_0`$, $`\varepsilon\to0`$, we claim nothing."
* Bourgain's formulation has exponentially long times. Add: "The positive results concern power times, not exponentially long times."
* Section 6: "Theorem 3 confirms this for perturbations of the cubic NLS". Write "for non-local perturbations".

### F7. Presentation. VERY MINOR.

* Theorem 1 should be stated for every $`r_0\ge\max(\kappa_L,C\varepsilon^{2/3})`$. Corollary 1.1 uses it in this form, and the proof gives it without change.
* Corollary 1.2: say that $`\delta,C,\varepsilon_0`$ depend only on $`M`$, $`(K_a)`$, $`\lambda`$, $`C_0`$.
* Proof of Corollary 1.1: "We may assume $`M>4`$" is not used.
* (1.7): the justification is right but very short. Suggested text: "For $`H^3`$ data $`u\in C^1(ℝ;H^1)`$, hence $`v=\varepsilon^{-1}\Phi^{-1}(u)\in C^1(ℝ;H^1)`$, and (1.7) is the chain rule. Its integrated form contains only functions that are continuous on $`H^1`$, so it passes to limits of data in $`H^1`$."
* 2.2: add that the elements of $`ℱ(d,q)`$ are $`C^1`$ on $`𝒰`$, because the series and their derivatives converge locally uniformly.
* Section 5, "for $`F=0`$ … almost constant for all times by integrability": give a reference.
* 4.11: $`e_0`$ denotes both the unit vector $`e(\alpha_0)`$ and the direction $`e_l`$ with $`l=0`$. They differ by $`O(1/(\kappa\ell))`$, which is harmless.
* The list of standard facts at the end should also contain the existence of minimal curves in a complete Finsler metric, weak-$`*`$ compactness, and differentiability almost everywhere of Lipschitz functions.

### Suggested text for Section 6, "Due to others" (covers F2 to F6)

> * *The question.* Bourgain [Bo97, pp. 19–20 of the preprint] asks to what extent the Nekhoroshev theorem ($`|I(t)-I(0)|<\varepsilon^a`$ for $`|t|<\exp(\varepsilon^{-b})`$) can be formulated for Hamiltonian PDE, and says that there do not seem to be satisfactory counterparts under a convexity assumption, "even endowing the phase space with the weak topology". Pöschel formulated the question for general analytic data (Remark 3 in [P]). Kuksin formulated it for the perturbed KdV equation, together with a diffusion problem ([K], Problems 7.5 and 7.6); we do not treat KdV.
> * *Data close to finite dimensional subspaces, and some spaces of entire functions.* Exponentially long stability is due to Bambusi [B], with a simpler proof by Pöschel [P] (following Niederman and Lochak). Bambusi's Corollary 1.4 covers all small data with weights $`e^{\beta k^\alpha}`$, $`\alpha>1`$, for times longer than every power of $`1/\varepsilon`$, with the bound $`C\varepsilon^2\eta(\varepsilon)`$ for the change of the actions, where $`\eta(\varepsilon)\to0`$ more slowly than every power. In Remark 1.8 he announces, without proof, an analog for weights $`e^{kg(k)}`$ with $`g(k)/\log k\to\infty`$. Our Theorem 1 covers all entire data ($`g\to\infty`$ arbitrarily slowly) for power times and, with a finite power, data in fixed wide strips.
> * *External parameters.* With a typical convolution potential the actions of all small data analytic in a strip are stable for times longer than every power of $`1/\varepsilon`$ (Faou–Grébert [FG]). By Theorem 3 this fails for the completely resonant $`\Lambda`$ and general perturbations.
> * *Typical data.* Without external parameters, stability for all power times was first proved by Bourgain [Bo00] (we know this paper only from a review and from [BFG], [BC]), and then with rational normal forms in [BFG]; see also [BC], and [BCGW] for longer times. The rational functions in Section 2.2 are of the same type as in [BFG]; here they are used near an arbitrary, possibly completely resonant, action, and only to construct one approximate integral.
> * *Failure for all data was expected.* Bourgain and Kaloshin [BK] and Bounemoura [Bm] constructed unstable quasi-convex systems with many degrees of freedom. Bernier–Camps [BC, pp. 3–4] and Camps [C] expect that a theorem for all data fails, and Bernier–Camps–Grébert–Wang [BCGW, p. 4] are sceptical. Theorem 3 confirms this for non-local perturbations of the cubic NLS and shows how it depends on the decay of the data. A related construction for other non-local equations and weighted norms is in Yu–Li [YL].
> * *Method.* That convexity and an approximately conserved linear form confine the actions is the classical mechanism of the convex Nekhoroshev theorem, and Lemma 2.1 is a variant of the usual geometry of resonances. The variational approach to Arnold diffusion goes back to Bessi and Mather. Orbits obtained by joining minimal geodesics of the Jacobi metric between sections were used for a pendulum lattice by Kaloshin–Levi–Saprykina [KLS].
>
> *New, to our knowledge:* (unchanged). We could not read [Bo00] and [Bo04] completely [and [BK], unless it is read before], and cannot exclude that they contain related remarks or examples.

---

## 3. Answers to the special points

**(a) Lemma 2.1.** Correct.
* The set $`ℛ_K`$ is infinite, but only restrictions $`k'`$ to $`[-L,L]`$ occur, because $`J^{(i)}`$ and $`J^*`$ are supported there. So vectors that reach outside need no separate treatment: $`k\cdot J^*=k'\cdot J^*`$. The tail of $`J(v)`$ is included in $`|J(v)-J^*|`$ in (2.1).
* If the alternative fails, then $`k'\cdot J^{(i)}\ne0`$, hence $`k'\notin S_i`$. The product $`d_1\cdots d_i`$ is the square root of the Gram determinant of $`i`$ linearly independent integer vectors, so it is at least 1.
* After $`2L+1`$ steps $`S_i`$ is the whole space, $`J^{(i)}=0`$ and the alternative is trivial. So there are at most $`2L+1`$ steps, and this number is attained in examples.

**(b) Section 2.3.** Correct.
* The contracted index is determined by momentum, so the denominators are functions of the new multi-index. The resonance relation is preserved, and terms with both derivatives on denominators cancel.
* The degree and denominator counts in (2.5) are right. The sums converge in $`H^1`$, because a derivative of a denominator gives $`k_lv_l`$ with $`|k_l|\le K`$.
* (1.7) is justified for data that are only in $`H^1`$: prove it for $`H^3`$ data and pass to the limit in the integrated form (F7).

**(c) Section 2.4.** Correct.
* Convexity enters only through (1.9). The proof uses $`|\lambda|`$ in (1.9) and $`1/\lambda`$ in $`\chi_j`$, so the sign of $`\lambda`$ is irrelevant.
* The continuity argument is complete. $`\|v(t)\|_1\le3<4`$ holds for all times by conservation of $`ℳ`$ and $`H`$, so $`v(t)`$ can leave $`𝒰`$ only through $`|J-J^*|=\frac32r`$. This is excluded by $`|J(t)-J^*|^2\le\frac32r^2`$.

**(d) Section 3.** Correct.
* In Step 3 the factor $`\kappa\cdot x^j`$ converges uniformly and the other factor weakly-$`*`$, so the limit of the product is the product of the limits.
* "For almost every $`\sigma`$, for all $`\kappa`$ at once" is right, because there are countably many $`\kappa`$.
* The result is uniform over all data of size $`\varepsilon`$ in $`H^1`$: the contradiction starts from arbitrary sequences of data and times.

**(e) Sections 4.1 to 4.5.** All answers are yes.
* *$`F`$ in the class.* A monomial of $`P`$ determines $`(B,m)`$ (through the unique odd frequency $`\ge9`$) and its term in (4.2). So all coefficients of $`P`$ are at most $`|\lambda|`$. The bound $`\frac1{k!}\prod_{i<k}4(j+i)|\chi|\le2^j(8|\chi|)^k`$ gives $`F\in𝒫(C_0(\lambda))`$. $`F`$ starts at degree 6 and is real, gauge and translation invariant, and analytic near 0 in $`H^1`$.
* *One $`F`$ for all $`a`$.* Yes: $`\beta_1`$ is absolute, and $`a`$ only selects which $`B`$ is used.
* *Invariance for the full system.* The mode space is invariant, since all other terms of $`P`$ vanish there to second order. $`J^0+ℍ`$ is invariant for (4.7) without truncation, since all vectors in (4.7) lie in $`ℍ`$ and $`J^0\perpℍ`$. I also confirmed this numerically (Section 6, t5).
* *Data.* $`J_\nu^0\le B\cdot B^{-\nu/10}`$ and $`g=B^{-s/10}`$ give $`|w_\nu(0)|\le2\sqrt B\,\varepsilon e^{-a'\nu}`$ with $`a'>a`$, uniformly in $`m`$ and $`\varepsilon`$.

**(f) Section 4.11.** All answers are yes.
* *Truncation.* $`J_\nu/J_\nu^0=1+y_c+O(\kappa^5)`$ on the chain with $`|y_c|\le\frac1{16}`$, and in $`[0.7,1.3]`$ on the pendulum. So the truncation is inactive on the whole orbit.
* *Time.* $`M=80(\beta+M_1+13)+3`$, where $`\beta`$ and $`M_1`$ are at most an absolute constant times $`B`$. So $`M`$ depends only on $`a`$, and $`M\le C_1e^{20a}`$.
* *Size of the change.* $`2R\cdot0.68=0.085`$ gives $`\ge0.08\,\varepsilon^2`$ for $`w`$. The map $`\Phi`$ changes $`|u_4|^2`$ by at most $`C(a)\varepsilon^4`$, so $`\varepsilon^2/20`$ remains.

**(g) Consistency of Theorems 1 and 3.** They do not contradict each other.
* *What Theorem 1 sees.* It uses only harmonics with $`|\kappa|_1\le6N`$, and $`6N<e^a/\sqrt5`$. The locks have harmonics $`2k_i`$ with $`|2k_i|_1=16(B+1)>16e^{20a}`$. If $`N`$ is so large that the locks are seen, then $`A=6\sqrt5N\ge16\sqrt5(B+1)`$. So $`\log A>\log B=20a'>a`$, and the hypothesis $`a>\log A`$ of Corollary 1.1 fails.
* *Simple version without locks.* Then $`p`$ stays in $`\mathrm{span}(k_P,Y_1,Y_2)`$. The vectors $`Y_a`$ live in the last block, where $`J^0=\kappa`$, and their entries sum to zero. Since $`J\ge0`$, the chain actions move by at most $`C\kappa`$ in total, which (0.4) allows.
* *Any version of the example.* The component of $`p`$ in $`V\oplus U`$ orthogonal to $`\mathrm{span}(Y_1,Y_2)`$ is driven only by the locks, with force at most $`C_Bmg\,\varepsilon^{16B+14}`$. By positivity of $`J`$ the component in $`\mathrm{span}(Y_1,Y_2)`$ is at most $`C(\kappa+|p_\perp|)`$, where $`p_\perp`$ is the first component. So for every choice of $`b`$ and $`m`$ the chain actions need a time of at least $`c_B\,\varepsilon^{-16B-16}/(mg)`$ to move by a fixed amount. This exponent, larger than $`16e^{20a}`$, is far above the exponent of about $`0.15\,e^a`$ that Theorem 1 gives.

**(h) The question and the literature.**
* *New?* Yes, as far as I could find. No paper that I found decides the question for all analytic data. Limits of the search are in Section 7.
* *Credit fair?* Not yet: F2 to F5.
* *Sentences stronger than the proofs?* None among the mathematical claims. Only the wording in F6 needs a change. The note says clearly that Theorem 3 is for non-local perturbations and that Pöschel's own local equation remains open.
* *Quotations.* Pöschel's Remark 3 is quoted correctly up to the missing first sentence (F4). The paraphrases of [BC] and [C] are right.

---

## 4. Record of the line-by-line check

"Re-derived" means that I did the computation myself, not only read it.

**0.1 to 0.3.** Signs of the equations and of $`\{\cdot,\cdot\}`$ re-derived. (0.3) lies in the class, with coefficients $`\varphi_{j-1}/j`$. The trivial time $`\varepsilon^{-4}`$ is right. The condition in Corollary 1.2 describes exactly $`\varepsilon`$ times the bounded sets of entire functions. For (0.6): the lower bound follows from Corollary 1.1 with the largest $`N`$ such that $`6\sqrt5N<e^a`$; the upper bound follows from Theorem 3 after replacing $`C\varepsilon`$ by $`\varepsilon`$.

**1.1, 1.2.** (1.1) to (1.4) re-derived, including the constant $`2dd'`$. Lemma 1.1: $`\chi_j`$ is real, $`\{\Lambda,\chi_j\}=Z_{2j}-P_{2j}`$, and the resonant part of the quartic term is $`\frac\lambda2(2ℳ^2-\sum|w_n|^4)`$. The vector field of $`H\circ\Phi-\Lambda`$ is analytic from $`H^1`$ to $`H^1`$, because $`\Lambda\circ\Phi_j-\Lambda`$ is an integral of functions with bounded vector field.

**1.3.** $`\|u(t)\|_1\le2\varepsilon`$ and $`\|v(t)\|_1\le3`$ for all $`t`$. $`n_0=N+3`$ gives exactly $`h_1,\dots,h_{N+1}`$ and the remainder $`\eta^{N+3}R_\varepsilon`$. (1.6), (1.8) and (1.9) re-derived.

**2.1 to 2.3.** Lemma 2.1: see (a). (2.1) to (2.5) re-derived. In Lemma 2.2 the harmonics satisfy $`|\kappa|_1\le6j\le6N=K`$. The homological equation and the counts for $`𝔉_j,𝔛_j`$ are right. In $`\{\widetilde Q,h\}`$ the orders $`1,\dots,N`$ vanish, and the orders $`N+1,\dots,2N+1`$ are bounded by $`C\eta^{N+1}r^{-2N}`$ if $`\eta\le r^2`$ and $`r\le1`$. $`\|X_{\eta^jQ_j}\|_1\le C(\eta/r^2)^j`$.

**2.4 to 2.6.** (2.7), the choice of constants and the weighted sum re-derived. Corollary 1.1: $`\delta=\frac\vartheta2(1-\log A/a)`$ works. Corollary 1.3: see F1; the condition $`a>\frac12\log(6\sqrt5N)`$ is right.

**3.** (3.1) by Young's inequality. (3.2) with $`g_\kappa=-ih_1^\kappa`$. The tails are at most $`C/B`$ uniformly in $`j`$, and the same bound holds for the weak limits $`\xi_\kappa`$. (3.4) and Step 4 are right: $`\kappa\cdot x'=0`$ almost everywhere on $`\{\kappa\cdot x=0\}`$. The function $`S(\varepsilon)`$ and the remark for $`s=2`$ on compact sets are right.

**4.1.** Degrees 18, 34 and $`16B+18`$. The switch frequencies are odd, at least 9 and pairwise distinct. $`|k_i|_1=8(B+1)`$. All vectors lie in $`ℛ`$.

**4.2.** With $`\sigma=-\lambda\varepsilon^2t`$ the system (4.6) and all factors in (4.7) are right for both signs of $`\lambda`$.

**4.3.** (a) The recurrence has order 8; the dimensions $`5m-3`$, $`2`$, $`6`$ add up to $`5m+5`$. (b) $`\log(8(B+1))/\log B\le4.585`$ for $`B\ge2`$, so $`\kappa^{46}`$ is a correct lower bound. (c) Eigenvalues 5 and 35.

**4.4, 4.5.** A power $`m=2^i`$ exists in the required interval, because the ratio of its ends is 2. The bounds for $`\mu`$, $`\epsilon_0`$ and (4.8), and (W1) to (W4), re-derived. In (W4), $`D_*`$ depends only on $`B`$. $`A_a(Re)\in[0.596,1.625]`$.

**4.11.** The inequality $`\frac14\int|p-\hat p|^2\leℰ_{e_l}(\gamma_l)-S(-4)\le C\kappa^{20}`$ is right. The cube root argument gives (4.20), since $`20/3>6`$. $`|\varpi|\le C\sqrt\mu`$. $`y_1^*=|y^*|^2=22/35`$. $`|x'|\ge R/4`$. The time and the data bounds are right. For $`\lambda>0`$ one starts at the other end of the orbit.

**4.12.** The scaling $`\epsilon=\varepsilon^2`$, $`z=w/\varepsilon`$ and the time $`\epsilon t`$ are right. Assumptions A and B hold. $`X_{ℱ}=O(\epsilon^6)`$.

**5, 6.** "Not settled" 2 is right: take $`a=\frac1{20}\log2`$ in Theorem 3; then $`M_0=2C_1`$ works. For the rest see F2 to F6.

---

## 5. Order and dependence of the constants

No constant is used before it is chosen, and none depends on $`\varepsilon`$, $`m`$ or the step where it must not.

* *Theorem 1.* $`N,\lambda,C_0`$, then $`C',C''`$, then $`C`$ in $`r_0`$, then $`c`$. The number of operations depends only on $`N`$. The dependence on $`r`$ is always explicit.
* *Theorem 3.* $`B`$ (from $`a`$), then $`D_*`$, then $`\beta_1`$ (absolute), then $`c_4`$, $`c_6`$ and $`C_3`$ (absolute), then $`M_1`$, then $`m_0(B,\lambda)`$, then $`\varepsilon_0(a,\lambda)`$. $`D_*`$ comes from (4.11), which does not contain $`\beta`$, so there is no circle. The crossings $`l=0,\dots,N_0`$ do not accumulate errors, because the bounds of 4.11 hold for each $`l`$ separately.

---

## 6. Tests

These are evidence for the formulas, not proofs. The scripts are in the folder `checks` (names that begin with `audit1-`).

* **t1** (exact): (1.3), (2.4), the homological equation, reality of $`\chi_1`$, vanishing of the first order of $`\{\widetilde Q,h\}`$.
* **t2**: the algorithm of Lemma 2.1 with vectors reaching outside $`[-L,L]`$. The number $`2L+1`$ of steps is attained; $`\log_A(r/r_0)`$ was at most $`0.97(2L+1)`$.
* **t3** (exact, except the eigenvalues of the Gram matrix, which are numerical), $`B=2,3,5`$, $`m=4,5,6`$: Lemma 4.1, the values $`22/35`$ and $`0.6866`$, the range of $`A_a`$, distinct switch frequencies.
* **t4**: $`P/(\lambda\varepsilon^4)`$ agrees with (4.7) to about 40 digits for both signs of $`\lambda`$.
* **t5**: the full equation $`i\dot w=\partial H/\partial\bar w`$ for $`\Lambda+Z_4+P`$ (one block, no truncation) against the slow system (4.6). $`J(t)`$ agrees to $`6\cdot10^{-10}`$ while it moves by up to $`0.3`$. $`J(T)-J(0)\inℍ`$ up to $`1.3\cdot10^{-10}`$.
* **t6**: the remark in Section 8.

---

## 7. Literature

**Read, at the places cited.**
* Pöschel 1999 (complete text).
* Bambusi, preprint mp_arc 98-153 (pp. 1–5).
* Bourgain, IHES/M/95/79 (pp. 19–20).
* Kuksin, ETH preprint 2002 (Sections 6 and 7).
* [BFG] arXiv:1812.11414v1 (29 December 2018), [BCGW] arXiv:2310.16476v2 (9 November 2023), Bambusi–Gérard arXiv:2312.02833v1 (5 December 2023), [BC] arXiv:2402.04122v2 (24 June 2025): introductions and statements.
* Yu–Li arXiv:2512.16299v3, 2512.16332v2 (8 July 2026) and 2610.29307v1 (21 October 2026); Bernier–Procesi arXiv:2610.26044v1 (19 October 2026); Bounemoura arXiv:1006.2296v2 (8 November 2010); Kaloshin–Levi–Saprykina arXiv:1104.0580v1 (4 April 2011); Giuliani–Guardia arXiv:2204.10602; Faou–Grébert arXiv:1003.4845v1 (25 March 2010); Camps, Journées EDP 2024: introductions and statements.
* The sheet p136 and the P191 papers of the repository.

**Not read completely.** Bourgain 2000 (closed access; I read the review Zbl 0964.35143), Bourgain 2004 (closed access; abstract), Bourgain–Kaloshin 2005 (in the open archive of the journal, but the site refused my tools with error 403; abstract). So I cannot exclude that these papers contain related remarks or examples.

**Limits of the search.** On 30 December 2026 the interfaces of arXiv, OpenAlex and CORE refused my queries (error 429). I used zbMATH Open, Crossref and a web search instead. zbMATH Open gave 16 entries for Nekhoroshev and Schrödinger since 2015, and 13 for Nekhoroshev in class 35Q55. None decides the question.

---

## 8. Optional remark (not needed for the verdict)

**Dirichlet conditions.** Bambusi and Pöschel work with Dirichlet conditions on $`[0,\pi]`$; Theorem 3 is stated on the circle, with a perturbation that is not even. It also holds for an even perturbation and odd data. Let $`w^-_n=w_{-n}`$ and replace $`P(w)`$ by $`P(w)+P(w^-)`$ in (4.4). The new $`F`$ is even and lies in $`𝒫(C_0)`$. For odd $`w`$ one has $`P(w^-)=P(-w)=P(w)`$, because all degrees are even. So the equations for $`w_n`$, $`n\ge1`$, are those of the Hamiltonian
```math
\sum_{n\ge1}n^2I_n+2\lambda\Big(\sum_{n\ge1}I_n\Big)^2-\frac\lambda2\sum_{n\ge1}I_n^2+P(w_+),\qquad w_+=(w_n)_{n\ge1}.
```
Only the mass term differs from 4.2, and it drops out of (4.6). The rest of Section 4 applies without change. I checked the identity of the vector fields numerically (t6). With this remark Theorem 3 matches the setting of Pöschel's question except for the non-locality of $`F`$.
