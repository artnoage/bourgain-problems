*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version of Part 4 of the note (now `NOTE-PART-4.md`, `NOTE-PART-4-2.md` and `NOTE-PART-4-3.md`), Sections 20.5 to 20.8, 22, 23 and 25. All findings (F1 to F9) and the trivial remarks are corrected in the published version (F9: the sentence is deleted). sha256 of the original report: c507abb6dc7005ee328b38452535178ced0b85461116b163beca4670fa0965ea.*

# Audit of Part 4 of the note (audited version, sha256 05b5cfb2…fd29), part B: Sections 20.5–20.8, 22, 23 and 25

*Written by an AI agent, 31 December 2026. I used only the audited version, Parts 1 to 3 with the list of corrections, and the three programs of the author. I did not look at other files of the author or at any other report. Sections 20.2–20.4 and the audited Parts 1–3 are taken as given; I read 20.2–20.4, checked them quickly and saw no error.*

## 1. Result

I re-derived every step of my part by hand, in two separate passes. **I found no gap and no false lemma, proposition or theorem.** The findings concern wording: one quantifier in 20.6, the description of the proofs in Section 25, and a few sentences of Section 23 which say slightly more than is proved.

| Statement | Verdict |
|---|---|
| Lemma 20.7 | VALID |
| Proposition 20.8 | VALID |
| Tail estimates (20.20), (20.21) | VALID |
| General step (20.22)–(20.23) | VALID WITH MINOR FIXES (F1) |
| Theorem 8(a) | VALID |
| Theorem 8(b) | VALID |
| Theorem 8(c) | VALID |
| Lemma 20.9 | VALID |
| Theorem 8′ | VALID |
| Theorem 10 | VALID |
| Equivalence after Theorem 10, with its examples | VALID |
| Section 23 | VALID WITH MINOR FIXES (F5–F8) |
| Section 25 | VALID WITH MINOR FIXES (F2–F4, F9) |
| **Part B as a whole** | **VALID WITH MINOR FIXES** |

## 2. Findings

No finding affects a theorem. F2 should be corrected in any case, because it concerns the status of a proof.

**F1. 20.6, General step (minor).** $`P`$ and $`S_0`$ are given numbers, and the claim is stated "for small $`\varepsilon`$". In the applications $`P`$ and $`S_0`$ depend on $`\varepsilon`$, so the threshold must not depend on them. The proof gives this: it uses only $`\eta^{1.8}\le P`$ and $`C\eta^{1/8}\le\frac14L^{-2-d/2}P`$, and both follow from $`P\ge\eta^{1/100}`$. *Corrected text:* "There are $`C_6=C_6(s,K)`$ and $`\varepsilon_0(s,K)>0`$, both independent of $`P`$ and $`S_0`$, such that for $`0<\varepsilon\le\varepsilon_0`$ the following holds: …"

**F2. Section 25, *Claims* (minor, but the sentence is not correct).** "All proofs are by hand; nothing is computer-assisted." Proposition 19.3 is in the list of claims. It rests on Corollary 7.1, and the proof of Theorem 7 contains an exact computer check ((C1)–(C6) in 15.2, script `configB.py`; Section 18 of Part 3 calls it the computer-assisted part). *Corrected text:* "All proofs in this part are by hand. Proposition 19.3 and Comment 2 in 21.6 quote Corollary 7.1, whose proof contains a finite exact computer check (Part 3, 15.2 and Section 18)."

**F3. Section 25, delicate step 4, and the end of 20.3 (minor).** "The convexity enters only here", i.e. in (20.17). The form of $`h_0`$ is used a second time, in $`\{h_1^\kappa,h_0\}=-i\lambda(\kappa\cdot J)h_1^\kappa`$ in the proof of Proposition 20.8. This is the point of Correction S-6 for Part 1. My derivation in Section 4 below uses only this second place, and not the last inequality of (20.17). *Corrected text:* "(20.17). The definiteness of $`h_0`$ is used here and in the formula for $`\{h_1^\kappa,h_0\}`$ in the proof of Proposition 20.8 (compare Correction S-6)."

**F4. Section 25, *What is used* (trivial, wrong reference).** For Theorem 9 "Corrections S-4 and S-9" are quoted. S-9 concerns the definition of $`M_c(a)`$, which Theorem 9 does not use. Probably S-7 is meant (vectors with support outside $`[-L,L]`$ in Section 2.1).

**F5. Section 23, *Not settled* 1 (minor).** "Whether some power larger than $`4`$ is possible for Sobolev data" is not open for every local equation. If $`d=1`$ and $`\varphi(z)=O(z^3)`$, then $`F_6=0`$ and all $`h_1^\kappa`$ vanish. (The Remark after Lemma 8.1 in Part 2 says this for $`F=0`$, and $`h_1`$ depends on $`F`$ only through $`F_6`$.) So the actions move with speed $`O(\varepsilon^8)`$, and every power below $`6`$ is trivial. *Corrected text:* "… whether for all local equations every power of $`\frac1\varepsilon`$ is possible for data in a fixed strip, and whether some power larger than $`4`$ is possible for Sobolev data (if $`d=1`$ and $`\varphi''(0)=0`$, every power below $`6`$ is trivial)."

**F6. Section 23, *Not settled* 2 (minor).** "For random profiles of finite Sobolev regularity Theorem 9 says nothing: they are almost surely not in $`𝒢`$." This is proved only for the class in Theorem 9(d): $`|v_{0,n}|^2=\langle n\rangle^{-2s}X_n`$, $`s>\frac32`$, with independent, identically distributed $`X_n\ge0`$, $`0<EX_n^2<\infty`$. *Corrected text:* "For the random profiles of finite Sobolev regularity in Theorem 9(d) Theorem 9(a) says nothing: they are almost surely not in $`𝒢`$."

**F7. Section 23, *Settled* 3 (minor).** "An exponentially long time for all entire data is impossible in this class" can be read as a statement on single entire profiles, which is open by item 2 of *Not settled*. *Corrected text:* "… for all bounded families of entire data …"

**F8. Section 23, *What is trivial* (suggestion).** The paragraph is right for all $`F`$. For $`F_6=0`$ under (DC) the actions themselves move only with speed $`O(\varepsilon^8)`$ as long as the norm is $`O(\varepsilon)`$, and the limit $`\varepsilon^{-4}`$ comes only from the control of the norm in $`H^s`$; see (i) below. One sentence should say so.

**F9. Section 25, scripts (minor).** The scripts of the two AI agents who read earlier versions for the author are described, but they are not in `checks/`, so a reader cannot verify that sentence. Add them, or delete the sentence.

**Trivial remarks.**
* Proof of (b): say that $`C_8'\ge K_0^2`$ may be assumed, so that $`\|v(0)\|_s<K`$ and $`T_*>0`$.
* 20.8: say that the constants now depend on $`\gamma,\tau`$ of (A2) instead of (DC).
* Comment "Why …" in 20.6: "at least of size $`\sqrt L`$" means $`\ge\sqrt L/16`$.
* Section 25: "Corollaries 6.1 and 7.1 are used only for comparisons" needs "apart from Proposition 19.3". For Theorem 10 the bound (1.1) with the weights $`e^{a|n|}`$ is used as well.

## 3. Answers to the special questions

**(a) Lemma 20.7.** The proof of Lemma 8.2 uses only that the $`\kappa`$ are integer vectors with $`|\kappa|\le6`$ and support in a finite set. So it applies to $`B_L`$.
* One step gives $`r_{i+1}^2=r_i^2(1+144/d_{i+1}^2)\le180\,r_i^2/d_{i+1}^2`$, because $`d_{i+1}\le6`$. The product $`d_1\cdots d_i`$ is the square root of the Gram determinant of $`i`$ independent integer vectors, so it is $`\ge1`$, and $`r_i\le A^ir_0`$.
* $`S_i\subsetℝ^{B_L}`$ has dimension $`i`$. So there are at most $`\#B_L\le(3L)^d`$ steps.
* $`J^{(i)}`$ is the orthogonal projection of $`J`$ onto $`S_i^\perp`$. Hence $`|J^*|\le|J|`$.
* The alternative is obtained only for $`\kappa`$ with support in $`B_L`$. This is what is stated and what is used.

**(b) Proposition 20.8.** Every step is right.
* *Brackets.* $`\{Q,h_1^\kappa\}=-i(\kappa\cdot J^*)h_1^\kappa`$ and $`\{Q_1,h_0\}=i\sum_{𝒩^*}(\kappa\cdot J^*)h_1^\kappa`$. What remains is the sum over $`\kappa\notin𝒩^*`$. If such a $`\kappa`$ has its support in $`B_L`$, then $`\kappa\cdot J^*=0`$; otherwise $`|q_1|>L`$ and $`|\kappa\cdot J^*|\le12r`$. The harmonics with $`|\kappa\cdot J^*|>12r`$ and an index outside $`B_L`$ are in $`𝒩^*`$ and are treated by $`Q_1`$.
* *Bounds.* In $`𝒰`$ we have $`|\kappa\cdot(J-J^*)|\le9r<\frac34|\kappa\cdot J^*|`$, so $`|\kappa\cdot J|\ge3r`$ and $`\rho_\kappa\in[\frac47,4]`$. Further $`|Q_1|\le C𝐁^3`$, $`|X_{Q_1}|\le C𝐁^3/r`$, $`|X_Q|\le C`$. The largest error is $`\eta^3𝐁^6/r`$, and the bracket with $`R_\varepsilon`$ gives $`\eta^5𝐁^7/r`$. With (20.10) all of them are $`\le\eta^{2.9}/r`$.
* *One step.* As long as $`\int\varpi\le\frac r2`$, the right side is $`\le\frac74r^2<\frac94r^2`$. So the solution stays in $`𝒰`$, and $`|J(t)-J(t_0)|\le(\sqrt{7/4}+1)r<\frac52r`$.
* *All steps.* A completed step costs $`\frac52r_i=5\int\varpi`$ over this step, whatever $`r_i`$ is. Only the last, incomplete step costs $`\frac52A^{\#B_L}r_0`$. Since $`\varpi`$ is bounded on $`[0,t_1]`$ and $`r_i\ge r_0`$, there are finitely many steps. No short step escapes the count, because a new step starts only when $`\int\varpi=\frac{r_i}2`$.
* *Continuity.* $`\theta_L`$ is a finite sum of moduli of monomials, and $`z(t)`$ is $`C^1`$. So $`\varpi`$ is continuous, and "applies literally" is right.

**(c) (20.20) and (20.21).** Both are right. The constant in (20.20) depends only on $`d`$ and $`𝖦`$, because the first inequality in (20.17) has the constant $`1`$; the proof of (b) needs this. In (20.21) the Hölder exponents are $`\frac14,\frac14,\frac12`$, with the remaining weight $`|n|^{4\tau-1/2-s/2}`$. The last series converges for $`s>8\tau+d-1`$, which holds for $`s\ge s_0`$.

**(d) General step.** It closes for all data. Let $`\delta=L^{2+d/2}D(t)/P`$ and $`q=\eta^2t\,L^{d/2}(S_0+L^{4\tau+d}P^{1/4})`$. Then (20.18)–(20.21) give
```math
\delta\le C(s,K)\big(q\,(1+\delta)^{3/2}+\eta^{1/8}L^{2+d/2}P^{-1}\big).
```
So $`P`$ cancels in the main term, and $`P\ge\eta^{1/100}`$ is needed only for the small error terms. $`C_6`$ depends on $`K`$. This is harmless, because for fixed $`K`$ the left side of (20.23) tends to $`0`$ in both applications.

**(e) Proof of (a).** The order of the constants is consistent: $`c_5(d)`$, then $`a_1,a_2`$, then $`L,P,S_0,T`$, then for each $`s`$ the numbers $`K(s),\Theta,\varepsilon_s`$. Since $`L,a_1,a_2,T`$ do not depend on $`s`$, neither does $`c`$.
* $`P\ge\eta^{1/100}`$ and $`S_0\ge\eta^{1/2}`$ absorb the errors $`C\eta^{0.9}`$. $`T\le\eta^{-2.1}`$ and (20.23) hold for small $`\varepsilon`$.
* $`\Theta\le\eta^{-1/(200s)}`$, so $`\omega_n\le2\Theta`$ implies $`|n|\le C\eta^{-1/(400s)}\le N=\eta^{-10/s}`$.
* The middle range gives $`\Theta^{s-1}P=P^{(s+1)/(2s)}\le P^{1/2}`$. And $`W(v(0))\le C_s\exp(-c\,\Theta^{\beta/2})\le CP`$.
* $`\eta^2T\,x_\Theta^{-\rho}\le C\exp\big(a_2L^{\beta/2}-\frac{\rho a_1}{4s}L^\beta\big)`$. This gives (20.24) with $`c_s'=\frac{\rho a_1}{8s}`$.
* $`L\ge\frac12c_5(\log\frac1\eta)^{1/d}`$ and $`\eta=\varepsilon^2`$ give the time in the theorem.

**(f) Proof of (b).** No constant $`C'`$ depends on $`K`$, including the one in $`𝒯_{L/5}(z(t))\le C'P`$. The order $`C_8'`$, $`K`$, $`c_7`$, $`\varepsilon_0`$ is right. $`L^\rho x_\Theta^{-\rho}`$ is constant for $`\Theta=L^2`$. The weight $`\langle n\rangle^2`$ with the factor $`(\log\frac1\varepsilon)^{-2(s-1)/d}`$ in (19.5) is right. The passage from trigonometric polynomials to $`H^s`$ works, because $`K`$ and $`T`$ are the same for all $`\Pi_Mv(0)`$.

**(g) Proof of (c).** Lemma 2.1 with the number $`6`$ ($`2K=12`$, $`A=6\sqrt5`$) and with $`B_L`$ gives $`J^*`$ with support in $`B_L`$ and the alternative for all $`\kappa\inℛ_6`$, since only the restriction of $`\kappa`$ to $`B_L`$ matters. So no force of high harmonics remains.
* $`2a'c_5^d>\frac14`$ is equivalent to $`a'>3^d\log A`$. This is the condition on $`a`$ for $`\beta=d`$.
* $`5^{-d}ac_5^d>5^{-d}/8>2c_8=5^{-d}/10`$.
* $`\eta^{2.9-2.1-1/4}=\eta^{0.55}\ll r_0^2=\eta^{0.5}`$.
* The three ranges of the norm give $`C\eta^{0.1}`$, $`C\eta^{c_8}`$, $`C\eta^{\delta_1}`$. The number $`\delta=2\delta_1`$ depends only on $`d,\tau,s`$.

**(h) Section 20.8.** The list of changes is complete. In 20.1–20.4 (DC) enters only through (20.3), through (20.26) for degree $`\le8`$, through the triviality of the quartic resonances, which is (A1), and through Lemma 20.6, which is replaced. In the case $`\Omega=0`$, $`S\ne0`$ nothing breaks, because $`\{\Lambda_N,h_1^\kappa\}=0`$ needs only $`\Omega=0`$. In Lemma 20.9 the vectors $`𝖦_j\alpha`$ span $`ℝ^d`$ by (A1), the determinant is a non-zero integer, and Cramer's rule gives $`x\le Cb^{d-1}b^2`$.

**(i) The comment "Why …" and the trivial time.** The explanation is right: $`P`$ cancels, and the gain is $`1/S_0`$. The trivial time $`\varepsilon^{-4}`$ is right in the sense of the text: one normal form step gives the speed $`O(\varepsilon^6)`$, and the remark after Lemma 20.4 controls the norm for $`|t|\le c\,\varepsilon^{-4}`$. By Proposition 19.3 the power $`4`$ is sharp for Sobolev data in the class $`𝒫`$.

There is one exception. For $`F=0`$ under (DC) all $`h_1^\kappa`$ vanish, as the text says at the end of 19.4. Then $`\theta_L=0`$, the convexity is not needed, and beyond $`\varepsilon^{-4}`$ only the norm in $`H^s`$ is an obstacle. So the sentence in 19.2 that the reason for the longer times is "the convexity of the quartic part" does not describe this case. (Section 19 is outside my part.) Without (DC), under (A1) and (A2), the sextic terms need not vanish even for $`F=0`$; in my numerical test with the matrix of 19.3 they do not.

**(j) Theorem 10.**
* *Step 1.* In Section 4 of Part 1 the strip width $`a`$ occurs only in (4.5), in *Time* (only for $`M\le C_1e^{20a}`$), in *Data*, and in 4.12, which is not used. So 4.2–4.11 hold for every integer $`B\ge2`$. By Corrections T-2 and T-3, $`M(B)=80(\beta+M_1+13)+3`$ with $`\beta,M_1=O(B)`$, and $`\varepsilon_*(B)`$ depends only on $`B`$ and $`\lambda`$. $`F`$ is one function for all $`B`$, because $`\beta_1`$ is fixed first. The bounds (22.2) hold on the whole orbit, because $`J_\nu/J_\nu^0\in[\frac12,2]`$ there.
* *Step 2.* The left side of (22.3) divided by $`\varepsilon`$ is at most $`\big(9\sqrt2+\frac{5\sqrt2}{e^{10}-1}\big)e^{10a}+e^{-s}<14e^{10a}`$. The inequality $`y'\le|\lambda|y^3`$ gives $`|\Phi(w)|_a\le2|w|_a`$ for $`|w|_a\le c_3=(3/(8|\lambda|))^{1/2}`$.
* *Step 3.* First $`B_j`$ is chosen, then $`\varepsilon_j`$ with $`p(\varepsilon_j)\ge M(B_j)`$. This is possible as soon as $`\limsup p=\infty`$, even if $`p`$ is small for many $`\varepsilon`$. The truncation $`N_j`$ comes last, after $`T_j`$. For every $`a`$ only finitely many $`j`$ are exceptional, so $`K_a<\infty`$.
* *Equivalence.* "If" is Corollary 1.2. "Only if": without such an $`M`$ the function $`p=\log T/\log\frac1\varepsilon`$ is positive with $`\limsup p=\infty`$, and Theorem 10 applies. The examples $`\exp(\varepsilon^{-b})`$ and $`p=\log\log\log\frac1\varepsilon`$ (one family for all $`b`$) are right. There is no conflict with Corollary 5.1, whose time depends on the family.

**(k) Section 23.** Every sentence is covered by what is proved, with the restrictions F5–F7. In particular *Settled* 1 is right: algebraic coefficients imply (A2), and "not stable beyond the trivial time" is Proposition 19.1.

## 4. Second derivation of the most critical step (Proposition 20.8)

This derivation uses neither the conservation of the energy nor the last inequality of (20.17). Let $`J^*,r,𝒰,𝒩^*,\rho_\kappa`$ be as in the text and $`G_1=\sum_{\kappa\in𝒩^*}\rho_\kappa h_1^\kappa`$. From $`\{J_n,h_1^\kappa\}=-i\kappa_nh_1^\kappa`$ we get, along the solution and in $`𝒰`$,
```math
\tfrac12\tfrac d{dt}|J-J^*|^2=(J-J^*)\cdot\dot J=-i\eta^2\sum_\kappa(\kappa\cdot J)h_1^\kappa+i\eta^2\sum_\kappa(\kappa\cdot J^*)h_1^\kappa+O(r\eta^3𝐁^3+r\varepsilon^{12}).
```

1. *First sum.* $`-i(\kappa\cdot J)h_1^\kappa=\frac1\lambda\{h_1^\kappa,h_0\}`$, and $`\frac d{dt}h_1=\eta\{h_1,h_0\}+O(\eta^3𝐁^6)`$. So the first term is $`\frac\eta\lambda\frac d{dt}h_1+O(\eta^4𝐁^6)`$.
2. *Second sum, $`\kappa\in𝒩^*`$.* $`i(\kappa\cdot J^*)h_1^\kappa=i\rho_\kappa(\kappa\cdot J)h_1^\kappa=-\frac1\lambda\{\rho_\kappa h_1^\kappa,h_0\}`$. Moreover $`\frac d{dt}G_1=\eta\{G_1,h_0\}+\eta^2\{G_1,h_1\}+O(\eta^3𝐁^7/r)`$ and $`|\{G_1,h_1\}|\le C𝐁^6/r`$. So this part is $`-\frac\eta\lambda\frac d{dt}G_1+O(\eta^3𝐁^7/r)`$.
3. *Second sum, $`\kappa\notin𝒩^*`$.* Here $`\kappa\cdot J^*=0`$ if the support is in $`B_L`$; otherwise $`|\kappa\cdot J^*|\le12r`$ and $`|q_1|>L`$. This part is at most $`12r\eta^2\theta_L`$.

Integration, with $`|h_1|,|G_1|\le C𝐁^3`$, gives
```math
|J(t)-J^*|^2\le r^2+C\eta𝐁^3+\frac{C\eta^3𝐁^7(t-t_0)}r+24r\eta^2\int_{t_0}^t\theta_L ,
```
which is the inequality of the text. The convexity acts in this way: since the Hessian of $`h_0`$ is $`-\lambda\,\mathrm{Id}`$ up to the mass, the two large terms are total derivatives. The iteration over the steps is then as in (b).

I tested the exact form of this identity along a numerically integrated orbit of $`\dot z=X_{\eta h_0+\eta^2h_1}`$ ($`d=2`$, 29 modes, 256 harmonics, 174 of them in $`𝒩^*`$). Both sides are between $`1\cdot10^{-7}`$ and $`7\cdot10^{-7}`$, and they agree up to $`2\cdot10^{-17}`$.

## 5. Numerical attempts to break the statements

These are tests, not proofs. The programs are in `checks/part-4-audit-b`.

| Test | Outcome |
|---|---|
| `lemma20_7_exact.py`: Lemma 20.7 and the version used in Section 20.7; rational arithmetic, $`d=2`$, up to 49 modes and 732 harmonics (up to sign), 100 vectors $`J`$, also nearly resonant ones | all claims hold; at most 21 steps |
| `bracket_identity_exact.py`: $`\{Q,h_1\}+\{Q_1,h_0\}=-i\sum_{\kappa\notin𝒩^*}(\kappa\cdot J^*)h_1^\kappa`$; Gaussian rationals | exact |
| `second_derivation_ode.py`: identity of Section 4 | agrees up to $`2\cdot10^{-17}`$ |
| `sextuples_A1A2.py`: Lemma 20.9 for the matrix of 19.3, $`d=2`$, 1 176 152 sextuples | $`x/b^3\le7.91`$ |
| `sextuples_d3.cpp`: Lemma 20.9 for $`d=3`$, $`𝖦`$ from the cubic field of $`2\cos(2\pi/7)`$, 9 469 130 sextuples | $`x/b^4\le23.7`$ |
| `sextic_coeff_F0.py`: sextic coefficients for $`F=0`$ | generic $`𝖦`$, $`S=0`$: all 808 vanish (up to $`10^{-39}`$); matrix of 19.3, $`\Omega=0`$, $`S\ne0`$: none of 1024 vanishes |
| `bound_22_3.py`: (22.3) | maximum $`12.72\le14`$ |

The author's three programs (now in `checks/part-4`) run. `check_modified_energy.py` confirms its identity to nine digits, and `check_sextic2d.py` agrees with Lemma 20.6 on its box.

## 6. What was not checked

* Sections 19 and 21 were only read. For Section 4 of Part 1 I checked only how it depends on $`a`$ and $`B`$; I did not prove it again.
* The statements on the literature in Section 23, and the scripts of the two AI agents who read earlier versions for the author.
