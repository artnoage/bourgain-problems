*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version of Part 10B of the note (now `NOTE-PART-10B.md`), Sections 55, 56, 57.1 and 57.2 and the literature. Findings W1 to W14 and W16 are carried out in the published version of the text (W16 is Remark 3 in 55.1), W15 in Parts 6 and 9, and S1 to S7 on the problem sheet, where the texts of Section 10 are used with small changes. When the report was written, nobody had checked the example in its Section 5.2 and the consequences; afterwards the author of the text and the agent that coordinated the work, both AI agents, checked them independently of each other and found them right. The programs are in the folder `checks/part-10B-1`. sha256 of the original report: f425fe42f83dee163edff1038363ed156eff5ff4341bd9eecaf371d0330a58d0.*

# Audit 1 of Part 10B (P136)

31 December 2026. Auditor 1, an AI agent. I had no part in writing the text, and I have not looked at any other report on it.

**Object.** `NOTE-PART-10B.md` (61434 bytes, sha256 5a3f2349520721255ff2cd8541b1eba21f1a2c9368cb4969246f333f467e2fd7) and the proposed text for the problem sheet (3105 bytes, sha256 64e266781064094a65b369f6acfbe7a168add8d89cd5fd4580e95e9eeeda9f15). From `NOTE-PART-10A.md` only Theorem 18 is used; I take it as given. (Part 10A was published at 10:04 UTC today in a newer version; the statement of Theorem 18 there is the same.)

**My part.** Sections 55, 56, 57.1, 57.2, the literature, the sheet text. I read the whole text twice, and 56, 57.1 and 57.2 three times. I read 57.3 to 57.7 as a second reader and recomputed them once.

**Result in short.** I tried to break Theorem 19 and could not. Its proof is complete and correct, and Section 4 below gives a second proof which uses no measures. An example in 5.2 shows that its compactness hypotheses cannot be replaced by boundedness, and that in the generality of Theorems 19 and 20 no rate is possible. Theorem 20 follows correctly from Theorem 19. All my findings concern the wording, the completeness and the credit; no theorem, no proof and no constant has to be changed. The sheet text has to be adapted to the sheet which is public since 10:04 UTC (the new item is (15), not (14)); a text which fits on the eight pages is in Section 10.

---

## 1. Verdicts

| Item | Verdict |
|---|---|
| Lemma 56.1 | VALID |
| Lemma 56.2 (a), (b), (c), (d), (e) | VALID |
| Theorem 19 | VALID |
| Corollary 19.1 | VALID |
| 56.4, remarks 1, 2, 3 | VALID |
| 57.1, (Z1), (Z2), (Z3), as quoted from the sources | VALID |
| Lemma 57.1 | VALID |
| Theorem 20, given Theorem 18 of Part 10A | VALID |
| Lemmas 57.2, 57.3, 57.4, Theorem 21, Corollary 21.1, mean value (57.7) | VALID, as far as a second reader can say; the full check is not my part |
| Introduction, Section 55 (statements, 55.3, comments, literature) and 58 | VALID WITH MINOR FIXES |
| The proposed text for the problem sheet | VALID WITH MINOR FIXES |
| **Part 10B as a whole** | **VALID WITH MINOR FIXES** |

---

## 2. Findings

All of them are MINOR. W1 to W4, W7 and W9 should be carried out before the text is published. The others are small.

**W1. 55.3, last paragraph: the quantifiers.** The text says: "So for the class of all perturbations in (A), and uniformly for solutions which are bounded in $`H^p`$, there is stability a little longer than $`1/\varepsilon`$, but not up to $`\varepsilon^{-1-b}`$, and hence not for exponentially long times as in the finite-dimensional theorem." This can be read as one $`T(\varepsilon)`$ for the whole class, or as a failure for every perturbation of the class. Neither is proved. $`T(\varepsilon)`$ depends on the perturbation and on the ball, and the failure is proved for some perturbations. *Corrected text:*

> So for each perturbation in (A), and uniformly for the solutions which stay in a given ball of $`H^p`$, $`p\ge3`$, there is stability up to a time $`T(\varepsilon)/\varepsilon`$ with $`T(\varepsilon)\to\infty`$; the function $`T(\varepsilon)`$ depends on the perturbation and on the ball. For some of these perturbations, which are even analytic, there is no stability up to $`\varepsilon^{-1-b}`$, for any $`b>0`$, and hence none for exponentially long times as in the finite-dimensional theorem.

**W2. 55.3 (A): the list of the hypotheses is not complete.** The text announces "We state them with their hypotheses". Three hypotheses of Theorem 19 are missing: $`\Omega`$ is of class $`C^1`$, $`ℬ`$ is invariant under the rotations, and (H0). The second one matters: a ball of $`H^p`$ is not invariant, and for this reason the text works with $`ℬ_\rho`$. *Corrected text:*

> Hypotheses: the frequencies are $`\lambda+\Omega(I)`$ with $`\Omega`$ of class $`C^1`$ in the sense of (H1), and $`D\Omega(I)`$ is definite, in the sense of (H2), at all actions which occur; the perturbation is Hamiltonian and continuous in the weak topology, in the sense of (H3); the solutions stay in a set $`ℬ`$ which is compact in the weak topology, invariant under the rotations of the angles, and satisfies (H0).

**W3. 55.4, comment 2: the results of [H].** I compared the sentences with arXiv:2610.34601v3. Three points are missing; Parts 6 (38.3), 7 (41.3) and 9 (Section 47, comment 5) report them, so Part 10B should not say less. (i) In Theorem 2.2 the changes are bounded by $`C(r_0^2+\varepsilon^{2\delta})`$, $`0<\delta<1/4`$, where $`r_0`$ is the distance of the initial value from the torus. So for a fixed $`r_0>0`$ this bound is not $`o(1)`$ as $`\varepsilon\to0`$; this is a difference to Theorem 21, and it is worth a word. (ii) Theorem 2.2 is conditional: Assumption 2.1(2) asks for a strong solution with a uniform bound in a higher norm. Corollary 7.5(3) proves this bound for local densities, smooth data and small $`r_0`$. (iii) Theorem 6.4 and Corollary 6.5 give longer times, $`\varepsilon^{-1-\alpha}`$, under a further assumption. This has to be said, because for these special initial values it is more than $`T(\varepsilon)/\varepsilon`$. *Corrected text* for the two sentences on [H]:

> G. Huang [H] proves for solutions which start at a small distance $`r_0`$ from tori with a fixed finite set of open gaps, and which stay bounded in a higher norm, that the changes of the actions up to the time $`T_0/\varepsilon`$ are at most $`C(r_0^2+\varepsilon^{2\delta})`$, for every $`\delta<1/4`$ (Theorem 2.2); for local perturbations, smooth initial values and small $`r_0`$ he proves the bound in the higher norm (Corollary 7.5). If $`r_0=o(\varepsilon^\delta)`$ uniformly, with a fixed $`0<\delta<1/4`$, he obtains stability up to a time $`S(\varepsilon)/\varepsilon`$ with $`S(\varepsilon)\to\infty`$ (Corollary 7.6). Under a further assumption, a uniform bound in a still higher norm up to the time in question, he gets times $`\varepsilon^{-1-\alpha}`$ with a small $`\alpha>0`$ if $`r_0\le C\varepsilon^{1/4}`$ (Corollary 6.5; see also Theorem 6.4).

**W4. Introduction, (a): a reason is missing.** "That the solutions exist and stay in a ball does not follow from the analyticity of $`F`$ on $`H^1`$ alone" is true, but the text gives no reason, and the sentence carries the difference between Theorem 20 and Problem 4.18. *Add:*

> For example let $`F(u)=\int\varphi u\,dx`$ with $`\varphi\in H^{-1}`$, $`\varphi\notin L^2`$. $`F`$ is analytic on $`H^1`$, but for this $`F`$ and $`\varepsilon\ne0`$ the equation (4.1) has no solution in $`H^p`$, $`p\ge3`$, on any interval $`[0,T]`$, $`T>0`$.

*Proof.* Let $`u`$ be such a solution. By Duhamel's formula the function with the Fourier coefficients $`\varepsilon\hat\varphi_n(e^{i(2\pi n)^3t}-1)/(2\pi n)^2`$ is equal to $`u(t)-e^{-t\partial_x^3}u(0)-\int_0^te^{-(t-s)\partial_x^3}\,6uu_x\,ds`$, so it is bounded in $`H^{p-1}\subset H^2`$ for $`0\le t\le T`$. Hence $`\sum|\hat\varphi_n|^2|e^{i(2\pi n)^3t}-1|^2\le C`$ for all these $`t`$. We integrate over $`[0,T]`$ and get $`\sum|\hat\varphi_n|^2<\infty`$, a contradiction. (This does not contradict Theorem 20, where the solution is a hypothesis.)

**W5. 55.1, after (H3): "strictly convex".** The text says: "(H2) says that $`H`$ is strictly convex or strictly concave in the directions $`h`$ which leave the vanishing actions fixed." (H2) says more: the second derivative is definite in these directions. (The function $`x^4`$ is strictly convex in the usual sense, but its second derivative vanishes at $`0`$.) *Corrected text:* "(H2) says that this second derivative is definite in the directions $`h`$ which leave the vanishing actions fixed." *Optional:* the usual strict convexity is also enough, with almost the same proof. One could add to 56.4:

> 4. *Strict convexity in the usual sense.* Let $`\Omega=\nabla H`$ with $`H`$ of class $`C^2`$ on $`W`$, and let $`\langle D\Omega(I)h,h\rangle\ge0`$ for all $`I\in K`$, $`h\in E`$. Then in place of (H2) it is enough that $`\Omega`$ is injective on $`K`$; this is so if $`H`$ is strictly convex on a convex set which contains $`K`$. Indeed (56.4) does not use (H2). By (56.4) and the Cauchy–Schwarz inequality for the form $`\langle D\Omega(J)\cdot,\cdot\rangle`$ we get $`D\Omega(J(\tau))J'(\tau)=0`$, i.e. $`\frac d{d\tau}\Omega_n(J(\tau))=0`$ for all $`n`$ and almost every $`\tau`$. The functions $`\Omega_n\circ J`$ are Lipschitz continuous, so they are constant, and $`J`$ is constant, too.

I checked this remark. With it the words "strictly convex or strictly concave" on the sheet are right also in the usual sense.

**W6. Introduction, last paragraph.** "everything between $`T(\varepsilon)/\varepsilon`$ and exponentially long times remains open". Longer times are open, too. *Corrected text:* "For local perturbations and all initial values in a ball of $`H^p`$ everything beyond the time $`T(\varepsilon)/\varepsilon`$ remains open."

**W7. Credit for the first half of the proof (58.2, "Measures of the kind which are used in 56.2 (Young measures) are a standard tool"; or 55.4, comment 6).** In finite dimension the first half is a known method, and it should be named. *Add:*

> The first half of the proof of Theorem 19 is a known method in finite dimension: the limits of the slow variables are described by invariant measures of the frozen fast flow (Z. Artstein, A. Vigodner, *Singularly perturbed ordinary differential equations with dynamic limits*, Proc. Roy. Soc. Edinburgh Sect. A 126 (1996), 541–569; for fast angles on a torus, where resonances give many invariant measures, G. Grammel, *On the relevance of resonances*, Nonlinearity 18 (2005), 1121–1140). We have not found the second half in the literature, i.e. the step from (55.1) and (H2) to $`J'=0`$, nor the infinite-dimensional compact setting.

I read the abstract of the first paper and the introduction and the part on fast angles of the second one.

**W8. 55.1, remark 2, and 55.4, comment 5: the example, and finite dimension.** The example $`\omega=(2I_1,-2I_2)`$, $`F=\mathrm{Re}(z_1z_2)`$ is a version of the classical one of N. Nekhoroshev (1977), $`h=\frac12(I_1^2-I_2^2)`$ with a perturbation which depends only on $`\theta_1-\theta_2`$; see A. Bounemoura, V. Kaloshin, arXiv:1304.3050v3, 1.1.7, who also name J. Moser (1960). *Add to remark 2:* "(This is a version of a classical example of Nekhoroshev.)" *Add to comment 5:*

> For quasi-convex $`h`$ with $`n`$ degrees of freedom and perturbations which are small in $`C^k`$, $`k\ge3`$, A. Bounemoura (J. Differential Equations 249 (2010), 2905–2920, arXiv:1002.1804v2, Theorem 2.1) proves that the changes are at most $`c\varepsilon^{1/(2n)}`$ up to the time $`c\varepsilon^{-(k-2)/(2n)}`$. This is longer than $`1/\varepsilon`$ only if $`k>2n+2`$.

So already for finitely many degrees of freedom Theorem 19 is not contained in this theorem if the perturbation is only of class $`C^1`$. *Optional,* a sentence which makes the comparison easier:

> By 56.4, remarks 2 and 3, Theorem 19 is uniform for quasi-convex $`h`$ with finitely many degrees of freedom and for all perturbations in a bounded set of $`C^{1,\alpha}`$, $`\alpha>0`$, because such a set is relatively compact in $`C^1`$.

For bounded sets of $`C^1`$ this is false, already for two degrees of freedom (see 5.2). After his Theorem 2.1 Bounemoura writes about Hamiltonians which are only of class $`C^2`$: "we believe that one cannot obtain better estimates", i.e. better ones than the trivial estimate. Theorem 19 gives a little more than the trivial estimate for this class, without a rate.

**W9. 55.4, comment 5: the examples of Bourgain and Kaloshin are missing.** They are quoted in 41.3 of Part 7, but not here, and here they matter more: the time scale is the same as in Theorem 19, and the first author is the author of the question. *Add* (as a comment of its own):

> *Many degrees of freedom.* J. Bourgain and V. Kaloshin (*On diffusion in high-dimensional Hamiltonian systems*, J. Funct. Anal. 229 (2005), 1–61) constructed, for every $`n`$, quasi-convex systems with $`n`$ degrees of freedom and perturbations of the size $`\varepsilon_n\sim e^{-n}`$ for which the actions change by an amount of order one within a time of the order $`1/\varepsilon_n`$ (we know this from the abstract and from the introduction of A. Bounemoura, arXiv:1006.2296v2). This does not contradict Theorem 19, where the system and the compact set $`ℬ`$ are fixed while $`\varepsilon\to0`$ (for quasi-convex systems see 56.4, remark 3). It shows that $`\varepsilon_0`$ in Theorem 19 is not uniform in the number of the degrees of freedom. Conversely, by Theorem 19 such examples cannot be combined to one system which satisfies (H0) to (H3) on one compact set $`ℬ`$, with times of the order $`1/\varepsilon`$. In (B) of 55.3 the times are longer than $`T_0/\varepsilon`$ for every $`T_0`$.

(That the compactness cannot be replaced by boundedness is seen already in blocks of two degrees of freedom, see 5.2.)

**W10. (Optional.) 55.4, comment 4.** [HK], Section 4.6, just before Problem 4.18, says that the convexity "suggests that an Nekhoroshev type stability may hold for perturbed KdV under hamiltonian perturbations (see equation (4.1)), at least for initial data in a neighborhood of the origin, where the strict convexity should hold. But at the moment of writing no exact statement is available." This is the idea behind Theorem 20, and it could be quoted next to [KK].

**W11. 55.1, after (H3): "(55.1) says that the perturbation is Hamiltonian".** (55.1) is weaker. It concerns only the changes of the actions and says nothing about $`\mathrm{Im}(\bar z_nX_n)`$. *Corrected text:* "(55.1) is the only part of the Hamiltonian structure which is used: it holds if $`X_n=-i\,\partial F/\partial\bar z_n`$, and it says nothing about $`\mathrm{Im}(\bar z_nX_n)`$."

**W12. 55.2, after Theorem 21, negative times.** The argument needs that $`x\mapsto-x`$ does not change the actions. This is true: they are determined by the spectrum of $`-\partial_x^2+u`$, and of $`L_u`$, and these spectra are the same for $`u(x)`$ and $`u(-x)`$. *Add:* "and does not change the actions".

**W13. 55.3 (A), last sentence.** "for local perturbations with smooth $`f`$ and small $`\varepsilon`$ they do, in a larger ball (Theorem 21)". The larger ball depends on $`T_0`$, as the text says after Corollary 21.1. *Corrected text:* "for local perturbations with smooth $`f`$ they do up to the time $`T_0/\varepsilon`$, for every $`T_0`$ and small $`\varepsilon`$, in a larger ball which depends on $`T_0`$ (Theorem 21); the conclusion holds for them, too (Corollary 21.1)".

**W14. Trifles.** References: "Part 10A: the Theorem 18 of this series" should be "Part 10A: Theorem 18 of this series". 58.2, "roughly like $`\sqrt\varepsilon`$": say "for this sample"; in my own simulation (Section 9) the median behaves like this, the largest value less regularly.

**W15. Pointers in the other parts.** Part 6 (33.3, comment 3(i), "For the times $`T_0/\varepsilon`$ the question stays open"; 38.2, item 5) and Part 9 (51.7, "Not settled") say that the times $`T_0/\varepsilon`$ are open. A pointer to Part 10B should be added there.

**W16. (Optional, but I recommend it.) The missing rate and the compactness.** The text says several times that there is no rate, and every reader will ask whether this is a weakness of the proof. In the generality of Theorems 19 and 20 it is not; for Theorem 21 the question stays open. *Add to 55.1 as remark 3:*

> 3. *No rate is possible in this generality.* Let $`h=\frac12(I_1^2+I_2^2)`$, with two degrees of freedom. For every function $`\eta(\varepsilon)\to0`$ there are a perturbation $`F`$ of class $`C^1`$ and numbers $`\varepsilon_m\to0`$ such that for $`\varepsilon=\varepsilon_m`$ some solution satisfies $`|I(z(1/\varepsilon_m))-I(z(0))|\ge\eta(\varepsilon_m)`$. The same is true for Theorem 20, with $`F\in C^1(H^1)`$ which depends only on $`z_1(u)`$, $`z_2(u)`$, and with two-gap solutions. Moreover, Theorem 19 is false if in (H0) and (H3) the maps $`I`$ and $`g`$ are only bounded in $`E`$ and continuous in each coordinate.

In 55.3 (A), after "There is no estimate for $`o(1)`$ and for $`T(\varepsilon)`$", one can then add: "for perturbations which are only of class $`C^1`$ there cannot be one (remark 3 in 55.1)". The proofs are in 5.2 below. They are short, but somebody else has to check them before the text uses them.

The findings S1 to S7 on the sheet are in Section 10.

---

## 3. Section 56, step by step

I name for each step what could go wrong and what I found.

* **(56.1).** The union of the segments is the image of the compact set $`K\times K\times[0,1]`$, it is contained in $`W`$, and $`D\Omega`$ is continuous, so it is bounded there. Correct.
* **(56.2).** $`\omega_n`$ is real, so it drops out. $`t\mapsto z(t)`$ is continuous into $`ℬ`$, and $`g:ℬ\to E`$ is continuous, so the integral exists in $`E`$. Correct.
* **Lemma 56.1.** $`\lambda_n`$ cancels in $`\omega_n(I(z(t)))-\omega_n(I(z(t+r)))`$. So the unbounded part of the frequencies causes no trouble. The bound is $`a_nLG\varepsilon r\sup_{ℬ}|z_n|+\varepsilon\sup_{ℬ}|X_n|`$. Correct.
* **Negation of the theorem.** The solution is restricted to $`[0,t_j]`$, where $`t_j`$ is a time at which the change is larger than $`\delta`$. Then $`\varepsilon_jt_j\in[\delta/G,T_0]`$. The curves $`I^j`$ have values in the compact set $`K\subset E`$, so Arzelà–Ascoli can be used in $`E`$. $`\theta_1<\theta`$ guarantees that $`z^j(\tau/\varepsilon_j+r)`$ is defined for large $`j`$. Correct.
* **The measures.** $`[0,\theta_1]\timesℬ`$ is compact and metrizable; the first marginal is the Lebesgue measure; the disintegration exists and is measurable. Correct.
* **Lemma 56.2(a).** The test function $`|I(z)-J(\tau)|_E`$ is continuous by (H0). Correct.
* **(b).** The shift by $`\varepsilon_jr`$ is harmless, because $`\chi`$ has compact support in $`(0,\theta_1)`$ and is uniformly continuous. $`\varphi\circ S_r\in C(ℬ)`$, because $`\omega_n\circ I`$ is continuous on $`ℬ`$. One null set serves all rational $`r\ge0`$ and a countable dense set of $`\varphi`$; then all $`r`$ by continuity. Correct.
* **(c).** The function $`1_{[0,\tau]}(s)g_n(z)`$ is discontinuous only on a $`\nu`$-null set. $`s\mapsto\int g\,d\mu_s`$ is measurable into the separable space $`E`$ and bounded, so Lebesgue's theorem for Bochner integrals gives the derivative in the norm of $`E`$. This is needed in (e) and for $`\xi\in E'`$. Correct.
* **(d).** The minimum is at an interior point. Correct.
* **(e).** A zero of $`q`$ with $`q'\ne0`$ is an isolated zero; a subset of $`ℝ`$ has at most countably many isolated points; there are countably many $`k`$. No uniformity in $`k`$ is needed. Correct. This is the step that treats all resonances at once.
* **56.3, Step 1.** On $`Z`$ we have $`|z_n|^2=J_n`$, so $`S_r`$ acts there by the fixed frequencies $`\omega(J)`$. The characters $`e_k`$ with support in $`𝖲`$ separate the points of $`Z`$, because the other coordinates vanish on $`Z`$. $`\bar e_k=e_{-k}`$ on $`Z`$. Correct also for infinite $`𝖲`$, because each $`e_k`$ uses finitely many coordinates.
* **Step 2.** Truncation of $`\xi\in E'`$: $`R^{\xi^N}_rz\to R^\xi_rz`$ in $`ℬ`$ for each $`r`$; both parts of the estimate tend to $`0`$; bound $`2G|\xi|_{E'}`$. Correct. It is necessary to do this for each $`z`$ and to integrate over $`\mu`$ afterwards, as the text does (56.4, remark 1).
* **Step 3.** Fubini for a continuous integrand; $`\langle\xi,\cdot\rangle`$ commutes with the integral in $`E`$. Correct.
* **The use of (H2).** It is used at one point $`J(\tau)`$ with one vector $`h=J'(\tau)\in E`$. No uniform lower bound for the quadratic form is needed, although in infinite dimension it does not follow from (H2). No symmetry of $`D\Omega`$ is used.
* **End.** $`J`$ is the integral of $`J'`$, so $`J(\theta_1)=J(0)`$, against (56.3). Correct.

**Corollary 19.1.** For $`\varepsilon_{k+1}<\varepsilon\le\varepsilon_k`$ Theorem 19 is used with $`T_0=k`$, $`\delta=1/k`$. Correct.

**56.4.** *Remark 1* is right: for $`\omega_1=\omega_2`$ and $`\xi=(1,1)`$ the truncation $`(1,0)`$ destroys the invariance of the measure on $`\{\theta_1=\theta_2+c\}`$. *Remark 2:* the hypotheses are enough; I went through all steps with $`c_j\to c`$. *Remark 3:* for $`\lambda\in E'`$ Step 1 with $`\xi=\omega(J)`$ is (b) itself. For the symmetry $`\eta`$, (56.5) with $`r\eta`$ in the place of $`\xi`$, divided by $`r\to0`$, gives $`\langle\eta,g(z)\rangle=0`$ on $`ℬ`$. Correct.

---

## 4. A second proof of Theorem 19

This proof uses Fourier coefficients in the angles in the place of measures. It needs no disintegration, no theorem of Stone and Weierstrass and no formula (56.5), so it is independent of the critical Steps 1 and 2 of 56.3.

*Notation.* Everything up to (56.3) and Lemma 56.1 is used as in the text, but not the measures. Let $`𝕋^\infty=(ℝ/2\piℤ)^{ℕ}`$ with the Haar measure $`d\eta`$ of mass 1, and $`R^\eta=R^\eta_1`$. The map $`(\eta,z)\mapsto R^\eta z`$ is continuous from $`𝕋^\infty\timesℬ`$ to $`ℬ`$. $`k`$ denotes integer vectors with finitely many $`k_n\ne0`$. For a continuous function $`\varphi`$ on $`ℬ`$ let
```math
\varphi_k(z)=\int\varphi(R^\eta z)\,e^{ik\cdot\eta}\,d\eta .
```
Then $`\varphi_k`$ is continuous, $`|\varphi_k|\le\max|\varphi|`$, and $`\varphi_k(R^\beta z)=e^{-ik\cdot\beta}\varphi_k(z)`$.

*Step 1.* (55.1) for the $`n`$-th unit vector says that $`\partial_{\eta_n}F(R^\eta z)=-g_n(R^\eta z)`$. Integration by parts in $`\eta_n`$ gives $`(g_n)_k=ik_nF_k`$.

*Step 2.* Let $`K_N(\eta)`$ be the product of the Fejér kernels of order $`N`$ in $`\eta_1,\dots,\eta_N`$. Then $`K_N\ge0`$, $`\int K_Nd\eta=1`$, and $`K_N=\sum_kc_{N,k}e^{ik\cdot\eta}`$ is a finite sum. By Step 1
```math
\sigma_Ng(z):=\int g(R^\eta z)K_N(\eta)\,d\eta=\sum_kc_{N,k}\,iF_k(z)\,k .
```
The measures $`K_Nd\eta`$ converge weakly to the unit mass at $`\eta=0`$ (test it with functions of finitely many coordinates, which are dense). The function $`\sup_{z\inℬ}|g(R^\eta z)-g(z)|_E`$ is continuous in $`\eta`$ and vanishes at $`\eta=0`$. So
```math
\kappa_N:=\sup_{ℬ}|g-\sigma_Ng|_E\to0 .
```

*Step 3.* We pass to a subsequence such that for every $`k`$ the functions $`F_k(z^j(\tau/\varepsilon_j))`$ converge weak-$`*`$ in $`L^\infty(0,\theta_1)`$ to a function $`m_k`$. By Lemma 56.1 and $`I^j\to J`$, for every $`r\ge0`$,
```math
F_k(z^j(\tau/\varepsilon_j+r))-e^{-irk\cdot\omega(J(\tau))}F_k(z^j(\tau/\varepsilon_j))\to0\quad\text{uniformly for }\tau\in[0,\theta_1].
```
A shift of $`\tau`$ by $`\varepsilon_jr`$ does not change the weak limit. So $`m_k=e^{-irk\cdot\omega(J)}m_k`$ almost everywhere, for all rational $`r\ge0`$. Hence $`m_k(\tau)=0`$ for almost every $`\tau`$ with $`k\cdot\omega(J(\tau))\ne0`$.

*Step 4.* Let $`p_N(\tau)=\sum_kc_{N,k}\,i\,m_k(\tau)\,k`$. We write $`g=\sigma_Ng+(g-\sigma_Ng)`$ in (56.2) and let $`j\to\infty`$. For $`0\le\tau<\tau'\le\theta_1`$
```math
\Big|J(\tau')-J(\tau)-\int_\tau^{\tau'}p_N(s)\,ds\Big|_E\le\kappa_N\,(\tau'-\tau).
```
At every common Lebesgue point $`\tau`$ of all $`p_N`$ the difference quotients of $`J`$ are therefore a Cauchy family in $`E`$. So $`J`$ is differentiable in $`E`$ at almost every $`\tau`$, and $`|J'(\tau)-p_N(\tau)|_E\le\kappa_N`$ for all $`N`$.

*Step 5.* Let $`\xi=D\Omega(J(\tau))J'(\tau)\in E'`$. For almost every $`\tau`$ and every $`k`$ either $`k\cdot\omega(J(\tau))\ne0`$, and then $`m_k(\tau)=0`$, or $`k\cdot\omega(J(\tau))=0`$, and then $`\langle\xi,k\rangle=\frac d{d\tau}\,k\cdot\omega(J(\tau))=0`$, as in Lemma 56.2(e). So $`m_k\langle\xi,k\rangle=0`$ in all cases, and
```math
\langle\xi,J'(\tau)\rangle=\lim_{N\to\infty}\langle\xi,p_N(\tau)\rangle=\lim_{N\to\infty}\sum_kc_{N,k}\,i\,m_k(\tau)\,\langle\xi,k\rangle=0 .
```
$`J_n(\tau)=0`$ implies $`J_n'(\tau)=0`$. So (H2) gives $`J'(\tau)=0`$ for almost every $`\tau`$. Every $`J_n`$ is Lipschitz continuous, hence constant, in contradiction to (56.3). $`\square`$

*By-product.* $`J'(\tau)`$ belongs to the closed span in $`E`$ of the resonant vectors $`k`$, i.e. of those with $`k\cdot\omega(J(\tau))=0`$, and $`D\Omega(J)J'`$ is orthogonal to all of them. This is the geometry of the convex case of Nekhoroshev's theorem.

---

## 5. Is Theorem 19 really true? (Question (a))

### 5.1 Attempts to break it

1. *Indefinite $`D\Omega`$.* In the example of remark 2 the actions grow like $`se^{\varepsilon t}`$. I checked it by hand: $`\{I_1=I_2\}`$ is invariant, $`w'=-i\varepsilon|w|`$ there. (H0), (H1), (H3) hold on a compact piece. The only hypothesis which fails is (H2), at $`h=(1,1)`$. The proof fails exactly at its last step: $`J'\parallel(1,1)`$ and $`\langle D\Omega J',J'\rangle=0`$.
2. *Convex, but not Hamiltonian.* $`z'=-iIz+\varepsilon z`$ has $`I'=2\varepsilon I`$. The only hypothesis which fails is (55.1): $`g=2I`$ has a mean value different from $`0`$ over the angle. A mean value $`0`$ is not enough either: for $`X_n=\frac12z_n\,\mathrm{Re}(z_1\bar z_2)`$, $`n=1,2`$, and $`\omega_n=I_n`$ the mean value of $`g`$ over the angles is $`0`$, but on the invariant set $`\{z_1=z_2\}`$ we get $`I_n'=\varepsilon I_n^2`$. Here the resonant part of $`g`$ is not parallel to the resonant vector $`(1,-1)`$. (55.1) excludes exactly this.
3. *Many resonances, also infinitely many, and an infinite number of active actions.* They are covered by Lemma 56.2(e) for each $`k`$ separately. If $`\omega(J)=0`$ on a set of positive measure, then all $`k`$ are resonant, $`D\Omega(J)J'=0`$ there, and $`J'=0`$.
4. *Vanishing actions.* $`J_n`$ can reach $`0`$ on a complicated set. (d) needs only the differentiability at $`\tau`$. On $`Z`$ the vanishing coordinates carry no angle, and the functions $`e_k`$ avoid them. No problem.
5. *Not uniformly definite.* For BO the form $`2\sum_m(\sum_{n\ge m}h_n)^2`$ has no lower bound $`c|h|_E^2`$. This is harmless, see the end of Section 3.
6. *Fast motion for a short time.* Excluded by $`|I'|_E\le G\varepsilon`$. The curves $`I^j`$ are equicontinuous in $`\tau`$.
7. *Large $`T_0`$.* It plays no role, because $`J'=0`$ almost everywhere, not only near $`\tau=0`$. Of course $`\varepsilon_0`$ depends on it.
8. *Capture in resonance* means in the limit that $`k\cdot\omega(J)=0`$ on an interval. Then $`J'`$ is a combination of such $`k`$, and convexity makes $`J`$ leave the resonant plane at once unless $`J'=0`$. This is the mechanism.
9. *Comparison with known theorems.* For analytic convex systems with finitely many degrees of freedom the theorem is weaker than Nekhoroshev's. For perturbations of class $`C^1`$ I found neither a simple derivation from Nekhoroshev's theorem by approximation nor a counterexample.

### 5.2 An example: the compactness and the missing rate

The example and its consequences are my own, and nobody has checked them. (I tested the example with a small program, `example.py`. For $`\varepsilon=0.1,\,0.05,\,0.02,\,0.01`$ the computed $`F_\varepsilon`$ satisfies $`|F_\varepsilon|\le0.63\,\varepsilon`$, $`|\partial_\theta F_\varepsilon|,|\partial_IF_\varepsilon|\le2.9`$, and the computed solution follows the curve. If the function $`F=F_{0.05}`$ is kept fixed (`fixedF.py`), the largest change up to the time $`\frac\pi6/\varepsilon`$ over 1500 initial values is 0.73, 0.12, 0.07, 0.04 for $`\varepsilon=0.05,\,0.025,\,0.0125,\,0.00625`$, which agrees with Theorem 19.)

**Example.** *Take two degrees of freedom and $`\omega(I)=I`$, i.e. $`h=\frac12(I_1^2+I_2^2)`$. For $`[\varphi_0,\varphi_0+\ell]\subset[\frac\pi6,\frac\pi3]`$ and $`0<\varepsilon\le\frac1{10}`$ there is $`F_\varepsilon\in C^\infty(𝕋^2\timesℝ^2)`$ with*
```math
|F_\varepsilon|\le\varepsilon,\qquad|\partial_\theta F_\varepsilon|+|\partial_IF_\varepsilon|\le C,
```
*where $`C`$ is an absolute constant, such that the system $`\theta'=I+\varepsilon\,\partial_IF_\varepsilon`$, $`I'=-\varepsilon\,\partial_\theta F_\varepsilon`$ has a solution with $`I(s)=(\cos(\varphi_0+\varepsilon s),\sin(\varphi_0+\varepsilon s))`$ for $`0\le s\le\ell/\varepsilon`$.* (With $`z_n=\sqrt{I_n}\,e^{-i\theta_n}`$ this is (55.2) with $`X_n=-i\,\partial F_\varepsilon/\partial\bar z_n`$.)

*Proof.* Let $`e(\varphi)=(\cos\varphi,\sin\varphi)`$, $`\nu=e'`$, $`S=\ell/\varepsilon`$, and for $`-1<s<S+1`$ let $`I^*(s)=e(\varphi_0+\varepsilon s)`$, $`\theta^*(s)=\int_0^sI^*(s')ds'`$. The curve $`\theta^*`$ runs on a circle of radius $`1/\varepsilon`$ in $`ℝ^2`$. So $`(s,y)\mapsto\theta^*(s)+y\,\nu(\varphi_0+\varepsilon s)`$ is a diffeomorphism from $`(-1,S+1)\times(-1,1)`$ onto an open set $`U\subsetℝ^2`$, with $`\partial_s=(1-\varepsilon y)e`$ and $`\partial_y=\nu`$. Let $`\chi\in C^\infty(ℝ)`$, $`0\le\chi\le1`$, $`\chi(q)=1`$ for $`q\le\frac14`$, $`\chi(q)=0`$ for $`q\ge1`$, and let $`\zeta`$ be a smooth function with compact support in $`(-1,S+1)`$, $`0\le\zeta\le1`$, $`\zeta=1`$ on $`[0,S]`$, $`|\zeta'|\le2`$. For $`\theta\in U`$ with the coordinates $`(s,y)`$ let
```math
f(\theta,I)=-y\;\chi\Big(\frac{y^2}{\varepsilon^2}\Big)\,\chi\Big(\frac{|I-I^*(s)|^2}{\varepsilon^2}\Big)\,\zeta(s),
```
and $`f=0`$ for $`\theta\notin U`$. $`f`$ is smooth and $`|f|\le\varepsilon`$. On its support $`|y|\le\varepsilon`$ and $`|I-I^*(s)|\le\varepsilon`$. So $`\partial_yf`$ and $`\partial_If`$ are bounded by an absolute constant, and $`\partial_sf=O(\varepsilon)`$ because $`|\partial_sI^*|=\varepsilon`$. Let $`F_\varepsilon(\theta,I)=\sum_kf(\theta+2\pi k,I)`$, $`k\inℤ^2`$. Different terms have disjoint supports: if $`(\theta+2\pi k,I)`$ and $`(\theta+2\pi k',I)`$ belong to the support of $`f`$, with the parameters $`s`$ and $`s'`$, then $`|I^*(s)-I^*(s')|\le2\varepsilon`$, hence $`|s-s'|\le\pi`$, and $`2\pi|k-k'|\le|\theta^*(s)-\theta^*(s')|+2\varepsilon\le\pi+2\varepsilon<2\pi`$, so $`k=k'`$. Hence the bounds hold for $`F_\varepsilon`$, too. The curve $`(\theta^*(s),I^*(s))`$, $`0\le s\le S`$, belongs to the support of $`f`$, so $`F_\varepsilon=f`$ near it. On the curve we have $`y=0`$, $`\partial_\theta F_\varepsilon=-\nu(\varphi_0+\varepsilon s)`$ and $`\partial_IF_\varepsilon=0`$, so the curve is a solution. $`\square`$

In words: a perturbation which is only bounded in $`C^1`$, and may depend on $`\varepsilon`$, moves the actions with the full speed $`\varepsilon`$ along the energy level, although $`h`$ is strictly convex.

**Consequence 1: boundedness is not enough.** Let $`\varepsilon_m\to0`$, $`E=\ell^1`$ and $`\omega_n(I)=I_n`$ for all $`n\ge1`$, so $`\langle D\Omega(I)h,h\rangle=\sum h_n^2`$. Let $`ℬ_m`$ be the set of all $`z`$ with $`\frac14\le I_{2m-1},I_{2m}\le\frac32`$ and $`z_n=0`$ for all other $`n`$, and $`ℬ=\{0\}\cup\bigcup_mℬ_m`$. On $`ℬ_m`$ let $`F(z)=F_{\varepsilon_m}(z_{2m-1},z_{2m})`$, with $`[\varphi_0,\varphi_0+\ell]=[\frac\pi6,\frac\pi3]`$, $`F(0)=0`$ and $`X_n=-i\,\partial F/\partial\bar z_n`$. Then $`ℬ`$ is compact and invariant under rotations, $`F`$ and all $`X_n`$ are continuous on $`ℬ`$, (H1), (H2) and (55.1) hold, and $`I`$ and $`g`$ are bounded in $`E`$. Only the continuity of $`I`$ and of $`g`$ as maps from $`ℬ`$ to $`E`$ is missing, and only at the point $`z=0`$. But for $`\varepsilon=\varepsilon_m`$ the actions of a solution in $`ℬ_m`$ change by a fixed amount within the time $`\frac\pi6/\varepsilon_m`$. So Theorem 19 is false if $`I`$ and $`g`$ are only bounded in $`E`$ and continuous in each coordinate.

**Consequence 2: no rate.** *Let $`h=\frac12(I_1^2+I_2^2)`$, and let $`\eta(\varepsilon)\to0`$ as $`\varepsilon\to0`$ be any function. There are a function $`F\in C^1(𝕋^2\timesℝ^2)`$, with a support which is compact in $`\{I_1,I_2>0\}`$, and numbers $`\varepsilon_m\to0`$ such that for $`\varepsilon=\varepsilon_m`$ some solution satisfies $`|I(1/\varepsilon_m)-I(0)|\ge\eta(\varepsilon_m)`$.*

*Proof.* Choose disjoint intervals in $`[\frac\pi6,\frac\pi3]`$ of length $`3\ell_m`$, $`\ell_m\to0`$; let $`[\varphi_m,\varphi_m+\ell_m]`$ be their middle thirds. Let $`F^{(m)}`$ be the function of the example for this interval and a number $`\varepsilon'_m\le\ell_m/4`$. The supports of the $`F^{(m)}`$ are disjoint, because in the variable $`I`$ they have at most the distance $`2\varepsilon'_m\le\ell_m/2`$ from the arcs $`e([\varphi_m,\varphi_m+\ell_m])`$. So $`F=\sum\ell_mF^{(m)}`$ converges in $`C^1`$. For $`\varepsilon=\varepsilon_m:=\varepsilon'_m/\ell_m`$ we have $`\varepsilon F=\varepsilon'_mF^{(m)}`$ near the curve which belongs to $`F^{(m)}`$. So this curve is a solution, and it needs the time $`\ell_m/\varepsilon'_m=1/\varepsilon_m`$ for a change of the size $`2\sin(\ell_m/2)\ge\ell_m/2`$. Now choose $`\varepsilon'_m`$ so small that $`\eta(\varepsilon_m)\le\ell_m/2`$, and $`\varepsilon_m\to0`$. $`\square`$

This $`F`$ satisfies all hypotheses of Theorem 19. So the $`o(1)`$ in Theorem 19 can be arbitrarily slow, and every function $`T(\varepsilon)`$ as in Corollary 19.1 satisfies $`T(\varepsilon_m)\le\max(1,1/\eta(\varepsilon_m))`$.

*The same for Theorem 20.* For KdV and BO take the two-gap potentials, $`z_n(u)=0`$ for $`n>2`$, with small $`I_1,I_2>0`$, and $`F(u)=\Phi(z_1(u),z_2(u))`$ with $`\Phi\in C^1`$ with compact support in $`\{z_1z_2\ne0\}`$. This $`F`$ is of class $`C^1`$ on $`H^0`$, hence on $`H^1`$. In the place of the circle one takes a short arc of a level curve of the unperturbed Hamiltonian $`h(I_1,I_2)`$, parametrised by its arc length, and $`\theta^*{}'=\omega(I^*)`$; the tube gets the radius $`c\,\varepsilon`$ with a small $`c`$. This works because $`\nabla h=\omega\ne0`$ there: in fixed orthonormal coordinates the differential of $`(s,y)\mapsto\theta^*(s)+y\nu`$ is close to the diagonal matrix with the entries $`|\omega|`$ and $`1`$, so this map is injective; and $`|I^*(s)-I^*(s')|\ge\frac12\varepsilon|s-s'|`$, so different terms of the sum over $`k`$ have disjoint supports if $`c`$ is small. The rest of the construction is the same. The solutions are smooth, and they are bounded in every $`H^p`$. So for the class of all $`F\in C^1(H^1)`$ no rate is possible in Theorem 20 either. For analytic $`F`$, and for the local perturbations of Theorem 21, this says nothing.

---

## 6. Sections 57.1 and 57.2 (questions (e) and (f))

**57.1.**
* KdV: [HK], Theorem 3.2. The normalisation is right: $`\|w\|_0^2=4\pi\sum nI_n(w)`$. The sources have $`e_{-n}=\sqrt2\sin(-2\pi nx)`$, and 35.1 of Part 6 takes the reflection into account; with this (Z2) and (Z3) have the signs of the text. The signs play no role in the proofs.
* $`H^*`$: [KMMT], Theorem 1.1: $`H^*`$ is analytic in a complex neighbourhood of $`\ell^2_+`$ in $`\ell^2_{ℂ}`$, and $`\nabla H^*`$ maps it to $`\ell^2_{ℂ}`$. This is exactly what (H1) needs.
* BO: [GKT], Theorem 1.1, for (Z1); [GK], Theorem 1 and Proposition 8.1, and [BG], (2.4) to (2.7), for (Z2), (Z3). $`\|w\|_0^2=2\sum nI_n(w)`$. Right.
* $`(\eta,z)\mapsto R^\eta_1z`$ is continuous on $`𝕋^\infty\times𝔥^r`$. Right.

**Lemma 57.1.** $`\{\|u\|_p\le\rho\}`$ is weakly closed in $`H^p`$ and compact in $`H^{p-1}`$; $`ℬ_\rho`$ is a continuous image of a compact set. The last claim (the same topology) is needed for the word "compact" in Theorem 19, and its proof is right.

**(H0), (H1), (H2).** $`\ell^1`$ with the weights $`n`$ is contained in $`\ell^2`$, and $`\ell^2\subset E'`$. $`K`$ consists of nonnegative sequences, so the segments are in $`W`$. For BO $`\sum\min(n,l)h_nh_l=\sum_m(\sum_{n\ge m}h_n)^2`$, with absolute convergence for $`h\in E`$. For KdV Theorem 18 is used only pointwise, for $`h\in E\subset\ell^2`$.

**(57.2) to (57.4)**, computed again. From (Z2), $`2\mathrm{Im}\,y_n=\int(\partial_x^{-1}W_n)b`$ and $`-2\mathrm{Re}\,y_n=\int(\partial_x^{-1}W_n^*)b`$. So $`y_n=\frac12\int\partial_x^{-1}(iW_n-W_n^*)\,b`$. $`V_n=\beta W_n-\alpha W_n^*=\mathrm{Re}(\bar z_n(iW_n-W_n^*))`$, and $`g_n=-dF[V_n]`$. Right.

**The tail.** $`|\sum n z_ne_n|_{3/2}^2=\sum n^5|z_n|^2`$, and $`5\le2p-1`$ means $`p\ge3`$. $`d𝒵(u)^{-1}:𝔥^{3/2}\to H^1`$ is bounded uniformly on the compact set $`𝒯_\rho`$ by (Z1) with $`m=1`$. The choice of the signs $`\sigma_n`$ for a fixed $`z`$ is allowed. So $`g:ℬ_\rho\to E`$ is continuous. Right.

**(55.1).** The curve $`r\mapsto z(r)`$ is $`C^1`$ in $`𝔥^{p-1/2}`$ if finitely many $`\xi_n\ne0`$. $`u'=\sum\xi_nV_n`$. Right.

**The solutions.** $`ℒu\in H^{p-4}\subset H^{-1}`$, $`\partial_xN(u)\in H^{p-2}`$, $`\partial_x\nabla F(u)\in H^{-2}`$, all continuous in $`t`$. $`Z_n(u)\in H^p\subset H^2`$ depends continuously on $`u\in H^{p-1}`$. So the difference quotient converges. The formula from (Z3) extends from smooth $`u`$ to $`H^{p-1}`$ by continuity, because $`Z_n(u)\in H^p`$ and $`ℒu\in H^{p-4}`$, and $`p\ge2`$ is enough for the pairing. Right.

**The last step** (from $`E`$ to the stronger norm and to the distance). $`u_j(0)`$ and $`u_j(t_j)`$ have limits in $`H^{p-1}`$ with the same actions; $`w_j=𝒵^{-1}(R^\eta_1𝒵(u_j(0)))`$ is in $`𝒯(u_j(0))`$ and converges to the same limit as $`u_j(t_j)`$. Right.

---

## 7. Sections 57.3 to 57.7 (as a second reader)

I recomputed the following points and have no objection. The coefficient $`p+\frac12`$ in (57.5), and $`p=3`$ as the only case with two factors of order $`p-1`$ in $`\varrho`$. The weights: $`2p+4<3(p+1)`$, so at most two factors $`\partial_x^{p-1}u`$. For BO: $`L_u1=-u_+`$, $`B_u1=0`$, the recursions for $`r_j`$ and $`\dot r_j`$, (57.8). $`Y\ge\frac14(1+\|u\|_p^2)`$ and (57.9). The order of the constants $`R`$, $`M`$, $`R'`$, $`\varepsilon_0`$: $`M`$ comes from the compact set $`𝒯_R`$ and depends neither on $`T_0`$ nor on $`f`$, so there is no circle. The continuation argument with $`t_1`$. The limit from smooth data to data in $`H^p`$. The shifts $`12\pi cn`$ and $`-2cn`$ of the frequencies.

---

## 8. Section 55: what I confirmed (question (g))

* The quotations from [HK] ((4.1), Problems 4.11, 4.12, 4.18, "Stability on time-intervals of order $`\epsilon^{-2}`$ …"), [KK] and Bourgain are exact. Problems 7.5 and 7.6 of [K] are reported correctly, and the change of variables between Problem 7.5 and Theorem 21 exists. What the text says about [HK], Theorem 4.7, about [KMo], about J. Bernier and B. Grébert and about [BG] is right. ([KMo]: name the version, arXiv:2009.02721v2.)
* (A) and (B) do not contradict each other. The functionals of Theorems 12, 14, 16 and 17 are analytic on $`H^0`$ (for BO on a larger space), so they are $`C^1`$ on $`H^1`$, and Theorem 20 applies to them. The conclusion $`T(\varepsilon)<(\log\frac1\varepsilon)^{C(p)}`$ is right. So is "This was left open in 51.7 of Part 9".
* Theorems 14, 15, 16, 17 are quoted correctly, with the dependence of the initial values on $`\varepsilon`$.
* "the exponent $`q=1`$ is optimal in this sense" is right with the definition of stability which the text gives before.
* *Is it said what is not answered?* Yes, clearly: no rate, nothing about $`\varepsilon^a`$ and $`\varepsilon^{-1-b}`$, Problems 7.5 and 7.6 not decided, Problem 4.18 for general $`F`$ only under a bound in $`H^p`$, nothing about typical or fixed initial values. The text does not claim a Nekhoroshev theorem for these equations. With W1 to W4 this part is accurate.

**The literature (question (h)).** I searched the web, arXiv, Crossref, OpenAlex and zbMATH Open; the search was short. I found no theorem like Theorem 19 as a whole and nothing like Theorem 21. The nearest results are these.

* *Singular perturbations and invariant measures:* Artstein–Vigodner 1996 and Grammel 2005 (see W7); Z. Artstein, J. Differential Equations 152 (1999), 289–307; Z. Artstein, I. Kevrekidis, M. Slemrod, E. Titi, Nonlinearity 20 (2007), 2463–2481. All are finite-dimensional. None of what I could read uses a Hamiltonian structure or convexity.
* *Many degrees of freedom:* Bourgain–Kaloshin 2005 (see W9), the most important comparison. A. Bounemoura, arXiv:1006.2296v2, writes in his introduction that this result indicates that in infinite dimension "fast diffusion" should prevail. Theorem 19 says that on a fixed compact set, for a fixed convex system, there is no diffusion on the time scale $`1/\varepsilon`$.
* *Finite differentiability:* Bounemoura 2010 (see W8). For perturbations of class $`C^1`$ his theorem says nothing. Theorem 19, with remarks 2 and 3 of 56.4, gives for quasi-convex $`h`$ and perturbations in a compact set of $`C^1`$, for instance in a bounded set of $`C^{1,\alpha}`$, the change $`o(1)`$ up to $`T(\varepsilon)/\varepsilon`$. I found this nowhere stated, but I cannot exclude that it is known to specialists.
* *Perturbed KdV:* [H] (see W3), [HK], [KMo]. None of them treats all data of a ball of $`H^p`$.
* *Other settings:* P. Lochak, Nonlinearity 6 (1993), 885–904 (analytic, finite dimension; not read, quoted by the others); G. Benettin, J. Fröhlich, A. Giorgilli 1988 and D. Bambusi, A. Giorgilli 1993 (abstracts only); P. Perfetti, Comm. Pure Appl. Anal. 5 (2006) (abstract only); arXiv:0812.4912 on the Toda lattice (abstract only).

---

## 9. A numerical test (no proof)

Own program (`bo.py` and `run_bo2.py`). BO with $`f=\cos x\,(1+\frac u2)+\frac12\sin(2x+1)u^2+\frac3{10}\sin u`$, as in 58.2, but with other data: 48 random initial values with 8 modes, scaled such that $`\omega_1=0`$ exactly. The actions are computed from the matrix of $`L_u`$. Quantity: $`\sum_{n\le12}n|I_n(t)-I_n(0)|`$ for $`0\le t\le2/\varepsilon`$.

| $`\varepsilon`$ | 0.08 | 0.04 | 0.02 | 0.01 | 0.005 | 0.0025 |
|---|---|---|---|---|---|---|
| largest value over data and $`t`$ | 0.608 | 0.451 | 0.456 | 0.210 | 0.163 | 0.087 |
| median over data of the maximum over $`t`$ | 0.430 | 0.283 | 0.188 | 0.127 | 0.087 | 0.060 |

For $`\varepsilon=0`$ and $`t\le400`$ the computed change is at most 0.0015 (numerical error). The solutions have high peaks: the $`H^3`$ norm grows from at most 27 at $`t=0`$ to more than 800, and to about the same size for $`\varepsilon=0`$. So I repeated the runs (`h3check.py`) for $`\varepsilon=0.08`$, $`0.04`$, $`0.02`$, $`0.01`$, $`0.005`$ with twice the number of modes (63), a smaller time step and 100 values of $`t`$. For each initial value the maximum over these $`t`$ of the change differs by at most 0.0005, 0.0012, 0.0028, 0.0102 and 0.0035 from the value with 31 modes; the medians of the two runs agree up to 0.0001. The trivial bound $`C\varepsilon t`$ does not decrease with $`\varepsilon`$ in this test, because $`\varepsilon t`$ goes up to 2. The median decreases about like $`\varepsilon^{0.57}`$. The largest value at $`\varepsilon=0.02`$ comes from one initial value which is near further resonances. The numbers agree with Theorem 21; they say nothing about a rate for all data.

---

## 10. The sheet text (question (i))

**S1. The numbers have changed.** Since 10:04 UTC today (commit 09c1335a1f) the public sheet contains the concavity of $`H^*`$ as item (14). The proposed text was written before. So the new item is (15), its sentences on $`H^*`$ and on the conjecture are already in (14) and should be dropped, "(14)" becomes "(15)" in the two other texts, and the last sentence of the public item (14), "This says nothing about perturbations.", should become "For perturbations see (15)." The sentence which is to be replaced is still on the sheet, word for word and once, and after (15) it is no longer correct.

**S2. Quantifiers in the item.** "this holds for all solutions bounded in $`H^p`$": existence is not claimed for general $`F`$, and the bound has to be uniform. Say "the same holds as long as the solution stays in a given ball of $`H^p`$". "$`T(\varepsilon)`$" depends on $`f`$, $`p`$ and the ball; this has to be said.

**S3. "it is false in this class and in that of Problem 4.18 of Huang and Kuksin, by (13). The same is true for Benjamin–Ono."** It fails for some analytic $`F`$, not for all. For Benjamin–Ono the reference is (12), not (13), and Problem 4.18 concerns only KdV.

**S4. "everything between the time $`T(\varepsilon)/\varepsilon`$ in (14) and exponentially long times is open".** Say "beyond", see W6; the shorter text below avoids the phrase.

**S5. "for some non-local ones it does not give it up to $`\varepsilon^{-1-b}`$".** Hard to read, and it is a repetition: the two sentences before it on the sheet say this already, for (12) and (13).

**S6. Length.** I compiled the sheet. It has 8 pages, and the last one is full. The three texts, with (15) in the place of (14), add 12 lines and need a ninth page. The texts below add 7 lines together with the bookkeeping, and the sheet keeps its 8 pages.

**S7. Bookkeeping.** After both audits these places of the public sheet have to be changed (the count in S6 contains them):

* "(6) to (14) passed a hostile audit": (6) to (15).
* "Statements (7) to (14) are proved in seven texts": (7) to (15), eight texts.
* "(14) in `NOTE-PART-10A.md`.": add "; (15) in `NOTE-PART-10B.md`."
* "The proofs of (11) to (14) do not use a computer": (11) to (15).
* "and the text on (14) by two, each of them as a whole": "the text on (14) by two, each of them as a whole, and the text on (15) by two, each of them for a part".
* "There is no second proof of (7) to (14) as a whole. The reports contain second derivations of some steps of (7), (8) and (10) to (14); those for (13) and (14) were not audited.": (7) to (15), (10) to (15), and "those for (13) to (15) were not audited". (Section 4 of this report is a second proof of Theorem 19; nobody has checked it.)

The paragraph "Where it is proved" at the end of the proposed text is right, but the compact set has to be invariant under the rotations of the angles, and "strictly convex" means that the second derivative is definite (W5).

**Recommended texts.** (The counts are those of a compiled copy of the public sheet.)

Item (15), after item (14), 6 lines:

```latex
\item \emph{KdV and Benjamin--Ono: all bounded data, a little beyond the trivial time.} For \(u_t+u_{xxx}-6uu_x=\varepsilon\,\partial_xf(x,u)\), \(f\) smooth, \(p\ge3\), all solutions which start in a given ball of \(H^p\) exist up to a time \(T(\varepsilon)/\varepsilon\), and \(\sum n^{2p-1}|I_n(t)-I_n(0)|=o(1)\) there, uniformly; \(T(\varepsilon)\to\infty\) depends on \(f\), \(p\) and the ball, and we have no rate. For \(\varepsilon\,\partial_x\nabla F(u)\), \(F\in C^1(H^1)\), the same holds as long as the solution stays in a given ball of \(H^p\); up to \(\varepsilon^{-1-b}\), \(b>0\), it fails for some analytic \(F\), by (13). All this is true for Benjamin--Ono, too, with (12) in place of (13). For KdV the proof uses (14).
```

"What remains open", in the place of the old sentence, no additional line:

```latex
For such local perturbations of KdV and of the Benjamin--Ono equation, and for data of size one, we have no rate in (15), no stability up to a time \(\varepsilon^{-1-b}\), \(b>0\), and no example of instability; for the defocusing cubic NLS we have not proved a statement like (15).
```

"What this means for the question", at the end of the paragraph, 1 line:

```latex
For local perturbations and all bounded data of both equations, strict concavity in the actions gives a little more than the trivial time, by (15).
```

("Both equations" are KdV and Benjamin–Ono; the two sentences before are about them.) The sentence "Kuksin's Problems 7.5 … and 7.6 … stay open" stays correct.

---

## 11. What I did not check

* The proof of Theorem 18 of Part 10A. I take the theorem as given.
* The proofs of the quoted theorems on the Birkhoff coordinates and on $`H^*`$. I compared only the statements.
* Sections 57.3 to 57.7 beyond a second reading and one recomputation.
* Of these works I know only the abstract, or what other authors quote: Artstein–Vigodner 1996, Artstein 1999, Artstein et al. 2007, Bourgain–Kaloshin 2005, Perfetti 2006, Benettin–Fröhlich–Giorgilli 1988, Bambusi–Giorgilli 1993, Lochak 1993, Nekhoroshev 1977, Moser 1960, and the lecture of S. Kuksin of 2008 (quoted in [H]).
* The search of the literature was short and not complete.
* Nobody has checked my own additions: the second proof in Section 4, the example and its consequences in 5.2, the statements in W4 and W5, and the uniform version in W8.
