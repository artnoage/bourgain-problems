*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version of `NOTE-NLS-DIRICHLET-WITHOUT-PARAMETERS.md` (one file at that time), Sections 0, 1, 10, 11 and 12, with the literature; the other parts are the subject of the reports `AUDIT-NLS-INTERVAL-DIRICHLET-1.md`, `AUDIT-NLS-INTERVAL-DIRICHLET-2.md`, `AUDIT-NLS-INTERVAL-DIRICHLET-3.md`, `AUDIT-NLS-INTERVAL-DIRICHLET-4.md`, `AUDIT-NLS-INTERVAL-DIRICHLET-5.md`, `AUDIT-NLS-INTERVAL-DIRICHLET-7.md`. Findings 1 to 9 are carried out in the published version, and finding 10 in the note on the circle, by dated additions. The programs are in `checks/nls-interval-dirichlet-audit-6`. sha256 of the original report: 9db18a0494b5950042fdb34ab896faa5c6406f6dbb79d4928e2cfc0a828e96f4.*

# Audit 6: Sections 0, 1, 10, 11 and 12 (NLS on an interval with Dirichlet conditions, typical data)

**Object.** The audited version of `NOTE-NLS-DIRICHLET-WITHOUT-PARAMETERS.md` (one file at that time, 268740 bytes, sha256 `6fcefa69…88b5f3`, checked). Line numbers refer to this file. [K] is `NOTE-NLS-CIRCLE-WITHOUT-PARAMETERS.md` (its audited version).

**Result.** I found no gap and no error in the mathematics of my part. Theorem 1 and the Corollary follow from the statements of Sections 2–9, which the other auditors check. The part as a whole is **VALID WITH MINOR FIXES**. No proof has to be changed. The fixes concern the credits in Section 12 and a few sentences. Three of them should be made before publication:

1. J. Geng (2012) states a theorem on tori of full dimension for exactly this Dirichlet problem, under an additional assumption on the frequencies. Section 12 says that nothing of this kind was found.
2. J. Bernier, E. Faou and B. Grébert (2018) computed the terms of degree 6 on which the new lower bound rests, and used them for the same purpose: divisors of high modes are controlled by low modes. Section 12 cites their paper only for its result on long times.
3. The existence of almost periodic solutions for exactly this equation was named as an open problem by J. Pöschel (1998, 2002). Section 12 names only the remark of Bourgain, which is about long times.

I found nothing that affects the novelty of Theorem 1.

## 1. Verdicts

| Item | Verdict |
|---|---|
| Section 1.1, Theorem 1 (a), (b), (c): statement, and proof in Section 10.3 from Sections 2–9 and Lemmas 10.1, 10.2 | VALID |
| Section 1.1, Corollary | VALID |
| Section 10, introduction, (10.1) | VALID |
| Lemma 10.1 | VALID (cosmetic remarks, finding 7) |
| Section 10.2, Lemma 10.2 | VALID |
| Section 10.3 | VALID |
| Section 0 | VALID WITH MINOR FIXES (finding 6) |
| Section 1.2 | VALID WITH MINOR FIXES (comment 5, finding 5) |
| Sections 1.3, 1.4 | VALID (explanation only; nothing in it is used) |
| Section 11 | VALID WITH MINOR FIXES (add the question of Pöschel and the reference to Bourgain 2000, finding 3) |
| Section 12 | VALID WITH MINOR FIXES (findings 1–4) |
| **The part as a whole** | **VALID WITH MINOR FIXES** |

## 2. Findings

### 2.1 Credits, to be corrected before publication

**1. Geng 2012 is missing (Section 12, lines 1582 and 1584).** J. Geng, *Invariant tori of full dimension for a nonlinear Schrödinger equation*, J. Differential Equations 252 (2012), 1–34 (open: `http://maths.nju.edu.cn/~jgeng/gengJDE2012.pdf`), considers $`\mathrm iu_t-u_{xx}+mu+f(|u|^2)u=0`$ with a constant $`m`$, $`f`$ real analytic, $`f(0)=0`$, $`f'(0)\ne0`$. Theorem 1 (p. 3) is for periodic, Theorem 2 (p. 3–4) for Dirichlet boundary conditions. Both state solutions with all frequencies for a set of actions of positive measure in $`\prod[\varepsilon e^{-2^{|n|}},2\varepsilon e^{-2^{|n|}}]`$ (Remark 3). But both contain the hypothesis "when the frequencies, as a function of ξ, can be regarded as the independent parameters", and Remark 4 (p. 4) says: "Without the above assumption, in this paper, we do not know how to prove the above theorems." So the result is conditional. S. Xue, Sci. Sin. Math. 56 (2026), 1–24 (in Chinese), p. 2, describes it with the same limitation.

*Consequences.* The sentence "We have searched arXiv … and have found none" is true, because the paper is not on arXiv, but it misleads the reader. "Obtained the first tori of full dimension for the equation on the circle" needs a qualification. The omission is easy to understand: the papers of Bernier, Grébert, Robert and Procesi (arXiv:2412.11845v2, 2505.10051v1, 2610.26044v1) do not cite Geng's paper either. *Serious as a credit, without influence on the mathematics.* Text for line 1584:

> J. Geng, *Invariant tori of full dimension for a nonlinear Schrödinger equation*, J. Differential Equations 252 (2012), 1–34, states the existence of tori of full dimension for (1.1), with a real analytic $`f`$ and a constant potential, for periodic (Theorem 1) and for Dirichlet boundary conditions (Theorem 2), with actions which decrease faster than exponentially, under the additional assumption that "the frequencies, as a function of ξ, can be regarded as the independent parameters"; he writes that he does not know how to prove the theorems without this assumption (Remark 4).

For Bernier and Procesi: "obtained the first tori of full dimension for the equation on the circle without such an assumption". At the end: "Apart from the conditional result of Geng we have found none."

**2. The terms of degree 6 (Section 12, line 1580; also Lemma 3.12, (3.19) and Sections 0, 1.3).** J. Bernier, E. Faou and B. Grébert, arXiv:1812.11414v1, (37) on p. 14, give the terms $`Z_6`$ of degree 6 on the circle which depend only on the actions. The part with $`f'(0)^2`$ is $`-\frac12f'(0)^2\sum_{a\ne h}(a-h)^{-2}I_a^2I_h`$. This is Lemma 3.12 for $`m=0`$, and with $`I_{\pm j}=\frac12|q_j|^2`$ it is exactly (3.19). They use it for the purpose for which L uses it:

* They include $`Z_6`$ in the homological equation (p. 9), because its structure "ressembles" that of the Schrödinger–Poisson equation, for which the frequencies "are essentially dominated by low modes" (p. 8), and because it "is much less resonant than Z4, and has frequencies that satisfy generic non resonance conditions with loss of derivatives independent of s" (p. 10).
* The divisor $`\widetilde\Omega_j`$ (p. 15) contains the sum $`-\frac12f'(0)^2\sum_\alpha\delta_\alpha\sum_hI_h^2(a_\alpha-h)^{-2}`$, and the generic lower bound (45) on p. 16 contains the term $`\varepsilon^4`$, which does not depend on the actions of the high modes. This is the analogue of the bound $`A^2a^{-4}`$ in Section 1.3.

Line 1580 presents "the lower bound in Lemma 6.5" as new, and line 1588 cites the paper only for the result on long times. *Serious as a credit, without influence on the mathematics.* Text for line 1580:

> The terms of degree 6 which depend only on the actions were computed on the circle by J. Bernier, E. Faou and B. Grébert (arXiv:1812.11414v1, (37), p. 14); for $`m=0`$ Lemma 3.12 is the part of their formula with $`f'(0)^2`$, and (3.19) is its value at the odd points. They use these terms to obtain, for generic small data and long times, lower bounds for the divisors which do not contain the very small actions of the high modes ((45), p. 16; the idea is explained on p. 8–10). New here are the sign of these terms for all quadruples (Lemma 3.11 and (3.20)), which gives a lower bound without exceptional data for the quadruples of high modes, the comparison of all other contributions with $`\kappa\cdot z`$, and the use in an iteration for all times.

**3. The question (Section 12, line 1578; Section 11, line 1570).** Bourgain's remark is about long times. The question which Theorem 1 answers was asked explicitly by others:

* J. Pöschel, *Nonlinear partial differential equations, Birkhoff normal forms, and KAM theory*, Progr. Math. 169 (1998), 167–186 (dated 1996), author's version p. 10, after the discussion of (1.1) with a constant potential and of nonlinear wave equations, all with Dirichlet conditions: "Nothing is known, however, about the existence of almost-periodic solutions."
* J. Pöschel, Ergodic Theory Dynam. Systems 22 (2002), 1537–1549, author's version p. 16, Remark 3: "Nothing is known, however, about the existence of almost-periodic solutions for a nonlinear Schrödinger equation such as $`\mathrm iu_t=u_{xx}-mu-f(|u|^2)u`$ with Dirichlet boundary conditions on $`[0,\pi]`$, although for example a complete, nondegenerate Birkhoff normal form up to order four is available [KP]."
* S. Kuksin, *Fifteen years of KAM for PDE*, Amer. Math. Soc. Transl. (2) 212 (2004), 237–258, preprint of 2002 (open: DOI 10.3929/ethz-a-004447062), p. 21, Problem 7.1, called there "the main open problem" of the KAM theory in one space dimension: "What happens under perturbations to infinite-dimensional tori (3.5) with $`n=\infty`$, where the actions $`I_j>0`$ decays as $`j^{-M}`$ for some $`M>0`$?" Equation (6.3) on p. 20 of the same text is this equation, in the space of the odd $`2\pi`$-periodic functions.
* Already Kuksin and Pöschel, Ann. of Math. 143 (1996), author's version p. 7: "There is no genuine infinite dimensional KAM theory yet to establish the persistence of infinite dimensional rotational tori for hamiltonians of the type above."

The abstract of Z. Tong and Y. Li, arXiv:2610.22072v4 (20 December 2026; quintic equation on the circle with a random multiplier, cited in [K]), also names Problem 7.1 as the source of the question about polynomially decaying actions.

Bourgain carried out the programme of his remark for long times himself, on the circle: *On diffusion in high-dimensional Hamiltonian systems and PDE*, J. Anal. Math. 80 (2000), 1–35 (not open; review Zbl 0964.35143: torus $`𝕋^1`$, typical data, times $`\varepsilon^{-B}`$). Line 1588 mentions "J. Bourgain (2000)" without the reference. *Minor, but in the interest of the author.* Text for Sections 11 and 12:

> The existence of almost periodic solutions for this equation was named as an open problem by J. Pöschel (1998, 2002; exact quotations). Theorem 1 gives such solutions if $`f`$ is a polynomial; the constant potential $`m`$ is removed by a change of the phase. It also gives an answer in a case of Problem 7.1 of S. Kuksin (2004), namely for most data of the form (1.3), for this equation without parameters and for $`M\ge10^{15}`$.

### 2.2 Minor points

**4. "used for the first time the cubic term as the source of the parameters" (line 1582).** Kuksin and Pöschel themselves write (author's version, p. 9) that the use of a nondegenerate Birkhoff normal form was "in this context introduced in [11]", i.e. by J. Pöschel, *On elliptic lower dimensional tori in Hamiltonian systems*, Math. Z. 202 (1989), 559–608, and they compare their theorem with an earlier one of Bobenko and Kuksin for a wave equation (p. 6). So "for the first time" is too strong. *Minor.* Text: "and used the cubic term as the source of the parameters, by the method which J. Pöschel had introduced (Math. Z. 202 (1989), 559–608)". The paper need not be quoted through others: it is open (`https://webusers.imj-prg.fr/~sergei.kuksin/p/96_Annals.pdf`). Theorem 1 (p. 5) gives linearly stable tori of every finite dimension for all constants $`m`$. Author's versions of Pöschel 1999 and 2002, of which only the summary and the review were read (line 1582), are in the Internet Archive (`http://www.poschel.de/pbl/nek-nls-1.pdf`, `almost-1.pdf`, copies of 2015).

**5. Comment 5 in Section 1.2 (line 92).** "It is used only to simplify the notation" can be read as "a lower bound is not needed". It is needed, for example in Lemma 6.5 ($`I_1\ge0.45A`$) and in the definition of the close modes. *Minor.* Text: "the special value $`\frac12`$ is used only to simplify the notation; the constants and $`A_0`$ then depend on $`\alpha_0`$".

**6. Section 0, line 26: "This is much larger than the actions $`Aa^{-M}`$ of the four modes".** This is true if and only if $`a^{M-4}\gg1/A`$, i.e. for $`a`$ above about $`2^{m_0/M}`$, and this number is at least $`2^M`$. For small $`a`$ it is wrong, and there the actions of the quadruple itself are used. *Minor.* Text: "If $`a^{M-4}`$ is much larger than $`1/A`$, this is much larger than …; for the other quadruples a change of the actions of these modes is sufficient."

**7. Lemma 10.1, wording (cosmetic).** (i) The first generating function $`F_{(1)}`$ of $`\Xi`$ should be named in the definition of $`ℱ_L`$. (ii) "In particular $`|\Theta_L(u)_j|^2\in(a_j^-,a_j^+)`$" follows from the bound of $`G_{𝔫}`$ before (10.2), not from (10.2). (iii) The norm of $`𝔻_{M/2,\varpi}`$ has the factor $`\varpi^{-1}`$ here, but not in Section 3.7.

**8. Quotation of Bourgain (line 1578, cosmetic).** The quotation is correct word for word. (5.19) is printed as $`\mathrm iu_t+u_{xx}+cu+f(|u|^2)=0`$, $`f'(0)\ne0`$, with a term $`cu`$ and without the factor $`u`$ at $`f`$. Text: "(his (5.17)–(5.19); in (5.19) the factor $`u`$ is missing, and there is an additional term $`cu`$, which is removed by a change of the phase)".

**9. The space $`H^\sigma`$ in (1.2) (optional).** For $`\sigma>\frac52`$ this space is smaller than $`H^\sigma(0,\pi)\cap H^1_0`$, since the even derivatives up to the corresponding order have to vanish at the ends. Text: "for $`\sigma>\frac52`$ this includes the conditions $`\partial_x^{2k}u(0)=\partial_x^{2k}u(\pi)=0`$, $`2k<\sigma-\frac12`$".

**10. The circle text [K] (information).** The addition on Geng (periodic case, Theorem 1) is also advisable in [K], Section 12. [K], Section 11, says: "For Dirichlet boundary conditions the question remains open, as far as we know." This needs a pointer to the new text.

General questions. I found no constant that is used before it is chosen, and no constant in Section 10 that depends on $`N`$ or $`\zeta`$. The quoted theorems (Fatou, outer regularity, Jacobi's identity, Arzelà–Ascoli, Kronecker, Fejér, Borel–Cantelli, Fubini) are used where their hypotheses hold. I found no unstated genericity or smallness assumption.

## 3. Second derivations

### 3.1 The step which I find most critical: the density of the parameters (Lemma 10.1)

The following proof works directly with infinitely many variables. It uses neither the approximation $`\Xi_L`$, nor the preservation of the volume, nor Jacobi's identity, nor Fatou's lemma.

*Step 1.* Let $`\Theta(q)=\Xi^{-1}(q;𝐦(q))`$ in the $`q`$-coordinates, $`G=\Theta-\mathrm{id}`$. By Lemma 3.10 with $`\varpi=2A^{1/2}`$ the components $`G_{𝔫}`$ are holomorphic in all letters and bounded by $`C(f,M)A^{3/2}\langle𝔫\rangle^{-M/2-1}`$ for $`|X_{𝔠}|\le2\varpi\langle𝔠\rangle^{-M/2}`$; here $`|𝐦|\le CA<1`$. Cauchy's estimate in the finitely many letters of modes $`\le Y`$ gives, for $`|q_j|^2\le2a_j`$,
```math
\sum_{𝔠:\,\langle𝔠\rangle\le Y}a_{𝔠}^{1/2}\lvert\partial_{X_{𝔠}}G_{𝔫}\rvert\le t_{𝔫}a_{𝔫}^{1/2},\qquad t_{𝔫}=\frac{C(f,M)A}{\langle𝔫\rangle}.
```

*Step 2.* Fix $`𝐪_2=(𝐪_j)_{j>Y}`$ with $`\frac12a_j\le|𝐪_j|^2\le a_j`$, and let $`S(q_1)=(\Theta(q_1,𝐪_2)_j)_{j\le Y}`$ on the convex set $`\{|q_j|^2\le2a_j,\ j\le Y\}`$. By Step 1 $`S-\mathrm{id}`$ has a Lipschitz constant $`\le CA<1`$ for the norm $`\max_ja_j^{-1/2}|\cdot|`$. So $`S`$ is injective.

*Step 3.* The Jacobian determinant of $`S`$ is $`\det(1+T)`$ with row sums $`\sum_{𝔠}|T_{𝔫𝔠}|\le t_{𝔫}`$. By diagonal dominance it is at least $`\prod_{j\le Y}(1-CA/j)^2\ge(eY)^{-C'A}`$.

*Step 4.* The coordinates are independent. So, given $`𝐪_2`$, the vector $`𝐪_1`$ has the density $`\prod_{j\le Y}\frac2{\pi a_j}`$ on a product of annuli, and $`(𝗊_j)_{j\le Y}=S(𝐪_1)`$ has a conditional density $`\le(eY)^{C'A}\prod_{j\le Y}\frac2{\pi a_j}`$, which vanishes unless $`a_j^-<|𝗊_j|^2<a_j^+`$ for all $`j\le Y`$. The bound does not depend on $`𝐪_2`$. Fubini's theorem gives the same bound for the law of $`(𝗊_j)_{j\le Y}`$. ($`\Theta`$ is continuous on $`𝒰`$: there the product topology is the topology of the norm of $`𝔻_{M/2,1}`$, and Lemma 3.10 holds with $`M'=\frac M2`$.)

*Step 5.* $`ℙ_{\rm unif}`$ has in these coordinates the density $`\prod_{j\le Y}\bigl[\frac{\pi a_j}2(1+3A^{1/2}/j)\bigr]^{-1}`$. The quotient is at most $`(eY)^{C'A+3A^{1/2}}\le(eY)^{A^{1/3}}`$. ∎

The author could use this shorter proof. The proof in the text is also correct.

### 3.2 The limit $`N\to\infty`$ without the theorem of Arzelà and Ascoli

Let $`N_r`$ be the good numbers for $`\zeta\inℰ`$, $`y^{(r)}(t)=𝒦^{(r)}(𝗑^{(r)}+t\widehat\omega^{(r)})`$, and let $`u`$ be the solution with the initial value (1.3), which exists for all times and is bounded in $`H^1`$ for small data.

*The orbit.* For $`w=y^{(r)}-u`$ Proposition 9.5(a), (b) give $`\frac d{dt}\|w\|_{L^2}^2\le C\|w\|^2_{L^2}+2N_r^{-M/8}\sum_n|w_n|`$, and $`\sum_n|w_n|`$ is bounded. As $`y^{(r)}(0)\to u(0)`$, Gronwall's lemma gives $`y^{(r)}\to u`$ locally uniformly in $`t`$, for the whole sequence $`N_r`$. By domination with $`3a_j^{1/2}`$ this holds in $`H^\sigma`$ for all $`\sigma<\frac{M-1}2`$. Proposition 9.5(b) then gives $`\bigl||q_j(t)|^2-|q_j(0)|^2\bigr|\le5A^{1/2}|q_j(0)|^2`$ for all $`j`$ and $`t`$.

*The frequencies.* The continuous argument of $`𝒦_j^{(r)}`$ along the orbit differs from $`-(𝗑_j^{(r)}+t\widehat\omega_j^{(r)})`$ by at most $`2A^{1/2}`$. A comparison of the phase advances on $`[0,T]`$ gives $`\limsup_{r,r'}|\widehat\omega_j^{(r)}-\widehat\omega_j^{(r')}|\le8A^{1/2}/T`$ for every $`T`$. So $`\widehat\omega_j^{(r)}`$ converges for the whole sequence, and $`-\widehat\omega_j`$ is the mean rate of the phase of $`q_j(t)`$. (10.3) and Lemma 9.6 give (1.4) in the limit.

*The torus.* Let $`\widetilde{𝒦}^{(r)}(\theta)=𝒦^{(r)}(𝗑^{(r)}+\theta)`$. By Proposition 9.5(b), (c) the components of these maps are equicontinuous in the product topology. As $`\widehat\omega^{(r)}\to\widehat\omega`$ in every coordinate, $`\widetilde{𝒦}^{(r)}(t\widehat\omega)\to u(t)`$ for every $`t`$. By Kronecker's theorem the points $`t\widehat\omega`$ are dense in $`𝕋^{ℕ}`$. So $`\widetilde{𝒦}^{(r)}`$ converges uniformly on $`𝕋^{ℕ}`$, for the whole sequence $`N_r`$, to a continuous map $`\widetilde{𝒦}`$ with $`\widetilde{𝒦}(t\widehat\omega)=u(t)`$. The Lipschitz estimate in Proposition 9.5(b) holds in the limit for all pairs $`\theta,\theta'`$, and injectivity follows as in the text. (It does not follow from the orbit alone, because $`\mathrm{dist}_\infty`$ is not continuous in the product topology.) The other orbits on the torus are limits of time translates of $`u`$, so they are solutions. ∎

*Additional information.* No subsequence of $`(N_r)`$ is needed in Section 10.3. The torus is the closure of the orbit of the initial value, and its parametrization of the form given in (b), with $`\widetilde{𝒦}(0)=u(0)`$, is unique, because $`\widehat\omega`$ is determined by the orbit.

## 4. Seven groups of questions

**(a) Sections 10.1 and 10.2.** I re-derived every step.

* *Two laws.* $`𝐪\mapsto(v,\vartheta)`$ is $`\Theta`$. $`\Xi(\cdot;m)^{\pm1}`$ preserve $`𝐦`$ and the odd points, so $`𝐮=\Xi(𝗊;𝐦(𝗊))`$. The displacement $`C(f,M)A^{3/2}j^{-M/2-1}`$ gives (10.1).
* *Infinitely many variables.* No infinite determinant occurs. The approximation $`\Xi_L`$ is new compared with [K]; it is needed because $`\Xi`$ does not preserve the modes $`\le N`$. The claim $`\Theta_L(𝐮^{(L)})_j\to𝗊_j`$ is right: an omitted monomial contains, besides the letter of the derivative, a letter of a mode $`\ge L/r`$, which gives $`L^{-M/4}`$ in the weaker norm; finite compositions are Lipschitz with constant 2, and the tails are summable.
* *Volume.* $`D\Theta_L`$ is a symplectic matrix plus a matrix of rank one, and $`\det D\Theta_L=1+d𝐦(𝗊)𝖻=1`$. Jacobi's identity is applied with equal row and column sets, so there is no sign.
* *Uniformity.* All constants depend only on $`f,M`$, and $`Y`$ enters only through $`(eY)^{A^{1/3}}`$. Neither $`L`$ nor $`N`$ enters.
* *Why a large set of parameters is large for the initial values.* For general sets this would be false, since two infinite product measures can be singular. The text needs it only for the sets $`𝔅_n`$ and $`ℭ_\iota`$, which depend on the coordinates $`j\le Y_n`$ (respectively $`Y_{n+1}`$). The loss $`(eY_n)^{A^{1/3}}`$, $`Y_n=2^{3m_n/q}`$, is negligible against $`2^{-0.005m_n}`$. There is one trap: the number $`m=\sum_jv_j`$ depends on all coordinates. It does no harm, because the resonant set of a box is defined by the value at the centre, and $`r_n`$ is a supremum over the box. The boxes are determined by the $`v_j`$ with $`j\le2^{m_n/M}`$. So Lemma 8.3 is right.
* *Good event.* $`n_\iota`$ does not depend on $`N`$. Lemma 7.2 is applied with $`2\chi_{n+1}`$ and the active mode $`i'=L_\iota`$, which is not in $`\mathrm{supp}\,k`$. Both sums are $`\le\frac12A^{0.0015}`$.
* *Measurability.* $`𝔅_n,ℭ_\iota`$ are Borel sets up to null sets, and the law of $`(v_j,\vartheta_j)_{j\le Y}`$ is absolutely continuous by Lemma 10.1. So $`ℰ`$ is measurable for the completion of $`𝐏`$. $`ℰ`$ does not depend on choices, and the event in Theorem 1 contains it up to a null set.

**(b) Section 10.3.**

* $`𝐏(\limsup)\ge\limsup𝐏\ge1-A^{0.0015}\ge1-A^{1/1000}`$. The subsequence may depend on $`\zeta`$.
* For finite $`N`$ the functions are only approximate solutions of (1.1), with the error $`N^{-M/8}`$. This differs from [K]. I re-derived the error formula in Proposition 9.5(a), including the term from $`\theta_*`$. The error tends to 0 for each $`n`$, uniformly in $`t`$, and this is enough for the integral equation.
* Proposition 9.5(b), (c) give equicontinuity in the *product* topology with a modulus which does not depend on $`N`$. This is the essential point.
* *(a)* Injectivity: $`\mathrm{dist}_\infty\le\pi A^{1/2}\mathrm{dist}_\infty`$. A continuous injective map of a compact space is a homeomorphism onto its image. (1.4): $`|k^{(\iota)}\cdot\widehat\omega^{(r)}|\ge\frac12\chi_{n_\iota+1}`$ for all large $`r`$, also for $`\sum k_j\ne0`$. This is why (10.3) contains $`\Omega_*`$ and does not assume $`\sum k_j=0`$.
* *(b)* $`\bigl(\frac{1+x}{1-x}\bigr)^2-1\le5x`$ for small $`x=A^{1/2}`$. *(c)* is the limit of 9.5(d) with $`\gamma=\frac1{25}`$.
* *All $`\sigma<\frac{M-1}2`$.* $`|𝒦^{(r)}_j|\le3a_j^{1/2}`$ and $`\sum j^{2\sigma}a_j<\infty`$ give convergence and continuity in $`H^\sigma`$ by domination. The exponent is optimal, because the data are never in $`H^{(M-1)/2}`$.
* *Corollary.* $`\sum_l2^{-l/1000}<\infty`$; Borel–Cantelli for the events $`ℰ`$ with $`A=2^{-l}`$.

**(c) From the circle to the interval.** Correct. If $`u`$ is odd, $`f(|u|^2)u`$ is odd. The odd extension of a solution with $`u(0)=u(\pi)=0`$ has no jumps in $`u`$ and $`u_x`$, and the equation gives $`u_{xx}=0`$ at the ends, so it is a solution on the circle. Conversely an odd $`2\pi`$-periodic continuous function vanishes at $`0`$ and $`\pi`$. The solution stays in the space (1.2) of the data for all $`\sigma<\frac{M-1}2`$. (2.4) follows from $`\partial_{\bar q_j}=\frac{\mathrm i}{\sqrt2}(\partial_{\bar u_j}-\partial_{\bar u_{-j}})`$.

**(d) Section 1.3.** Nothing in it is used in Sections 2–10 (I looked for every reference). It is true.

* For $`b=3a+5`$, $`c=a+3`$, $`d=3a+4`$: $`a^2+b^2=c^2+d^2=10a^2+30a+25`$, $`a+b-c-d=-2`$, $`a<c\le d<b`$, and the monomial has momentum $`0`$.
* The coefficient of $`|q_1|^2q_aq_b\bar q_c\bar q_d`$ is $`-3f_2`$ for $`a\ge2`$ and $`-\frac32f_2`$ for $`a=1`$ (computed exactly for $`a\le30`$). The $`b^2`$-part vanishes, for these and for all 253 resonant monomials of degree 6 with $`k\ne0`$ and modes $`\le13`$ (165 of them have a non-zero $`f_2`$-part).
* The expansion $`\frac2{j^2}+\frac{6l^2}{j^4}+\dots`$, its positivity, and the size $`A^2a^{-4}`$ are right. The minimum of $`a^4\,\kappa\cdot z`$ for $`a<300`$ is $`0.93`$, at $`(1,8,4,7)`$.
* *Remark on "this is the main term of $`\kappa\cdot\omega`$".* It is true for high modes, which is what is meant. For small $`a`$ the neutral terms of $`f_2`$ have the same order: the exact value for $`(2,11,5,10)`$ is $`-(0.1271\,b^2+\frac34f_2)I_1^2`$, and this vanishes for $`f_2\approx-0.17\,b^2`$. I confirmed this by the linearization at the standing wave. It does not contradict Lemma 6.5, where $`a\ge2^{1.08m_0/M}`$ is larger than every constant $`C(f,M)`$. The "Two checks" of Section 11 use $`f_2=0`$ and do not see this term.

**(e) Sections 0, 1.2, 11.** I compared every sentence with what is proved. Except for findings 5 and 6 they are exact, and the limits are named (exceptional data, other data, size of $`M_0`$ and $`A_0`$, no stability, no prescribed actions, polynomial $`f`$, $`f'(0)\ne0`$, other boundary conditions). In particular:

* *Item 3 (size of $`A_0`$).* Correct. The mode 1 forces the mode 3 with the amplitude $`\frac b{16}|q_1|^2q_1`$. So (1.5) fails for all data if $`C(f)3^{-M}<A<c(f)3^{-M/2}`$, and every version of Theorem 1 has $`A_0\le C(f)3^{-M}`$.
* *Item 7.* The induction is right.
* *Two checks.* Both are confirmed by my own programs: all 165 coefficients of $`I_iI_jI_l`$, $`i\le j\le l\le9`$, agree with (3.19) in exact arithmetic; the numbers $`-0.1268`$, $`-0.1275`$ and $`-0.1271`$ are right, and nine other quadruples agree in the same way.

**(f) Section 12.**

* *Bourgain 1996.* I read the scan of the journal version (p. 201, 202, 214–216). The quotation is exact, and the description of p. 201–202 is right.
* *Is his question answered?* The remark is an expectation ("It is likely however that one may prove longtime stability results", "We believe however that in certain cases …"), not a precise problem. For the data (1.3) with $`M\ge10^{15}`$ Theorem 1 confirms it in a stronger form (all times, the example (5.19) with Dirichlet conditions). For less regular data and other laws it says nothing. Lines 16 and 1570 say this correctly. The question of Pöschel is answered (for polynomials $`f`$), and Kuksin's Problem 7.1 is answered in one case (most data, not every torus; see Section 11, item 4). This should be added (finding 3).
* *Other credits.* I checked all other citations at the places given: Bernier–Procesi (p. 2, 7, 11, 12), Bernier–Grébert–Robert, Biasco–Corsi–Gentile–Procesi (Theorem 2.3), Corsi–Gentile–Procesi (Theorem 2.6), Wu (p. 2), Liu–Xiang, Bambusi 1997 and 1999, the review and the summary for Pöschel. They are correct.
* *Search 1996–2026* (arXiv, OpenAlex, Crossref, zbMATH Open, web; also the works which cite Kuksin–Pöschel 1996, Bourgain 1996, 2000 and 2005, Pöschel 2002, Geng 2012). Besides Geng I found no theorem on almost periodic solutions or tori of full dimension for a partial differential equation with Dirichlet conditions and without external parameters, and no result for all times for typical data. The papers on long times with Dirichlet conditions use a random potential: Bernier–Grébert–Robert, arXiv:2305.05236v3, Theorem 1.7; Bernier–Grébert, J. Éc. polytech. Math. (2022), DOI 10.5802/jep.193, Theorem 1.10. They may be mentioned.
* *Novelty.* No claim is too strong, except for the points in findings 1, 2 and 4.

**(g) Attempt to refute Theorem 1 numerically.** See Section 5. I found no contradiction and no obstruction for all times.

## 5. The resonant quadruples (group (g))

*Theory.* With $`I_a,I_b\mapsto+x`$ and $`I_c,I_d\mapsto-x`$ the reduced Hamiltonian of a quadruple is $`\int_0^x\Delta(I+\kappa s)\,ds+2CI_1(I_aI_bI_cI_d)^{1/2}\cos\varphi`$, $`\Delta=\kappa\cdot\omega`$.

* *$`(1,8,4,7)`$.* The large action $`I_1`$ belongs to the quadruple, and $`\Delta\approx-\frac b2I_1`$. The relative change of $`I_8`$ is at most about $`8|C/b|(I_1I_4I_7/I_8)^{1/2}\approx12|f_2/b|A\,3.5^{-M/2}`$. There is no exchange of energy.
* *$`a\ge2`$.* The twist $`-\frac b2(I_a+I_b-I_c-I_d)`$ competes with the shift by the low modes, which is $`\le-\frac{b^2}4(\sum_{l<a}I_l^2)\,\kappa\cdot z`$ up to the neutral terms. If $`a`$ is high, the shift dominates, and $`\Delta`$ cannot vanish. If $`a`$ is small, the twist dominates. In between, for $`Aa^{-M}\approx A^2\,\kappa\cdot z`$, $`\Delta`$ can vanish. For a given $`a`$ this requires $`A\approx a^{-M}/\kappa\cdot z`$ up to a constant, and also $`b<0`$ if $`I_a`$ dominates the twist. These zones have the relative width $`(C^MA)^{1/2}`$ in the actions and belong to the exceptional set.

*Experiment 1* (`dyn.c`: symplectic splitting scheme of generalized order (8,4), modes $`\le10`$, $`T=20000`$, random data (1.3), $`b=1`$, $`f_2=1`$ and $`10`$, $`M=2,3,4,6`$, $`A=0.1,0.03,0.01`$; relative energy error below $`10^{-8}`$). For $`f_2=1`$ there is no exchange in $`(1,8,4,7)`$. The slow variation of the actions (windows of length $`2\pi`$) agrees with first order averaging over all 37 resonant indices with modes $`\le10`$:

| $`f_2=1`$, variation of $`I_8`$, observed / predicted | $`A=0.1`$ | $`A=0.03`$ | $`A=0.01`$ |
|---|---|---|---|
| $`M=2`$ | 0.20 / 0.35 | 0.095 / 0.15 | 0.043 / 0.074 |
| $`M=4`$ | 0.052 / 0.055 | 0.023 / 0.025 | 0.0071 / 0.0082 |
| $`M=6`$ | 0.015 / 0.015 | 0.0050 / 0.0050 | 0.0015 / 0.0015 |

The prediction is a sum of amplitudes, so it is an upper estimate. The variation decreases with $`A`$, for $`M=6`$ proportionally to $`A`$.

*Experiment 2* (a resonance zone; the large action $`I_1`$ lies outside the quadruple). Quadruple $`(3,11,7,9)`$, modes $`\le12`$, $`f_2=0.1`$, $`I_1=0.1`$, $`I_7=I_9=I_{11}=10^{-4}`$, all other actions $`10^{-10}`$, initial phases $`0`$, $`T=10^5`$, relative energy error below $`10^{-8}`$; $`I_3`$ is varied. The prediction uses the reduced Hamiltonian above. Its divisor $`\Delta_0`$ at the initial point is the exact divisor at the standing wave of the mode 1 *for the simulated system*, plus the terms of (3.19) and of $`f_2`$ with the other actions. (The truncation matters here: with 12 modes the divisor at the standing wave is $`-0.8\cdot10^{-4}`$ for $`b=-1`$, with 13 to 48 modes it is $`-2.9\cdot10^{-4}`$, because the mode 13 takes part in the interaction of the modes 11 and 1.)

| $`b`$ | $`I_3`$ | $`\Delta_0`$ | $`(\max I_{11}-\min I_{11})/I_{11}(0)`$, observed / predicted |
|---|---|---|---|
| $`-1`$ | $`1.0\cdot10^{-4}`$ | $`-0.59\cdot10^{-4}`$ | 0.56 / 0.58 |
| $`-1`$ | $`2.25\cdot10^{-4}`$ | $`+0.08\cdot10^{-4}`$ | 0.12 / 0.12 |
| $`-1`$ | $`3.0\cdot10^{-4}`$ | $`+0.47\cdot10^{-4}`$ | 0.50 / 0.50 |
| $`-1`$ | $`4.0\cdot10^{-4}`$ | $`+0.98\cdot10^{-4}`$ | 0.95 / 0.96 |
| $`-1`$ | $`4.5\cdot10^{-4}`$ | $`+1.24\cdot10^{-4}`$ | 0.35 / 0.30 |
| $`-1`$ | $`7.5\cdot10^{-4}`$ | $`+2.74\cdot10^{-4}`$ | 0.16 / 0.14 |
| $`-1`$ | $`22.5\cdot10^{-4}`$ | $`+10.0\cdot10^{-4}`$ | 0.068 / 0.060 |
| $`+1`$ | $`2.25\cdot10^{-4}`$ | $`-1.78\cdot10^{-4}`$ | 0.091 / 0.083 |
| $`+1`$ | $`3.5\cdot10^{-4}`$ | $`-2.37\cdot10^{-4}`$ | 0.089 / 0.081 |
| $`+1`$ | $`22.5\cdot10^{-4}`$ | $`-12.0\cdot10^{-4}`$ | 0.050 / 0.045 |

For $`b=-1`$ the twist of the action $`I_3`$ cancels the shift by the mode 1. There is a resonance zone, in which $`I_{11}`$ varies by up to 95% of its initial value. (With initial phases $`0`$ the motion starts near an elliptic point if $`\Delta_0\approx0`$; so the exchange is small there and large beside it.) The values for $`I_3=1.0,\,3.0,\,4.0`$ (in units of $`10^{-4}`$) were predicted before the runs. The largest deviation is 0.48 / 0.38 at $`I_3=4.2\cdot10^{-4}`$, immediately beside the separatrix. For $`b=+1`$ twist and shift have the same sign, and there is no such zone. I also measured the divisor from the phases, for $`b=-1`$ and $`I_7=I_9=I_{11}=10^{-9}`$: it is $`-4.03,\,-1.23,\,+4.03,\,+9.20,\,+19.4,\,+44.1`$ (in units of $`10^{-5}`$) for $`I_3=0.5,\,1,\,2,\,3,\,5,\,10`$ (in units of $`10^{-4}`$); predicted are $`-4.01,\,-1.17,\,+4.20,\,+9.40,\,+19.6,\,+44.3`$. So it vanishes for $`I_3\approx1.2\cdot10^{-4}`$. With 14 modes, where the divisor at the standing wave has its final value, the zone lies at larger $`I_3`$, as predicted before the runs: for $`b=-1`$ the variation of $`I_{11}`$ is 0.78 / 0.79 at $`I_3=4.5\cdot10^{-4}`$, 0.85 / 0.87 at $`8\cdot10^{-4}`$ and 0.18 / 0.17 at $`12\cdot10^{-4}`$ (observed / predicted), and for $`b=+1`$ it is 0.047 / 0.045 at $`8\cdot10^{-4}`$.

*What this means.* The resonances which Theorem 1 has to exclude are real, and the numbers agree with the mechanism of the proof. The theorem needs $`M\ge10^{15}`$ and an extremely small $`A`$; a computation with $`M\le6`$ can neither confirm nor refute it.

## 6. Programs and data

In `checks/nls-interval-dirichlet-audit-6`:

* `normalform.py/.txt`: exact normal form of second order; `standing.py/.txt`, `standing2.py`: frequencies at the standing wave of the mode 1; `coupling3.py`: exact coefficient of degree 8.
* `dyn.c`, `dynq.c`: integrators; `run_dyn.py`, `run_E3.py`, `run_E4.py`, `phase.py`: runs; `E1.txt`, `E2b.txt`, `E3.txt`, `E4.txt`, `phase.txt`: data.
* `post_E1.py`, `post_E2.py`, `corrK.py`, `phase_compare.py`: predictions; `corrK.txt`, `phase_compare.txt`: comparison with the data. (`corr.py` is an earlier version of `corrK.py`.)

## 7. Limits of this audit

* My verdicts take the statements of Sections 2–9 as given. I read these sections completely. I re-derived what enters my part: Lemmas 3.10–3.12, 5.4(a), (c), 6.5, Proposition 9.5, Lemma 9.6, and the use of Lemmas 7.1, 7.2, 8.3 and Proposition 8.2. The full audit of these sections belongs to the other auditors.
* I did not look for the internal reports which the author had received.
* Not open: Bourgain, J. Anal. Math. 80 (2000); I used the review and two papers which quote it. Bourgain, J. Funct. Anal. 229 (2005), was read only through the papers which quote it.
* I read Pöschel 1998, 1999 and 2002 and Kuksin–Pöschel 1996 in the author's versions. Page numbers refer to these versions. The wording in print may differ slightly.
* OpenAlex and the arXiv search find titles with "Schrödinger" only incompletely. A theorem which I did not find may exist, in particular in a journal which is not indexed there.
* Numerical evidence is not proof. The computations in Section 5 are not used for any verdict.
