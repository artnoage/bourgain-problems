*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version of Part 10C of the note (now `NOTE-PART-10C.md` and `NOTE-PART-10C-2.md`), Sections 59.1, 59.2, 59.4 (Comments 1 and 2) and 60.1 to 60.3, and the literature on the concavity. Findings F1 to F5 are carried out in the published version: F1 in Comments 1 and 2 of 59.4 and in the references of Part 10A (`NOTE-PART-10A.md`), F2 at the end of 59.2, F3 in the references, F4 in Comment 2 of 59.4, and F5 in 60.1(c). The derivations in Sections 5.2 to 5.4 of this report are named in 60.2 and in Comment 2 of 59.4; the author of the text has checked them, and no other agent has audited them. The programs are in the folder `checks/part-10C-audit-1`. sha256 of the original report: f1cbdaf7511abb421f115b9715f52188245eb63e0f1acaf0942c4c4ea0b0d3fb.*

# Audit of Part 10C (auditor 1: Sections 59.1, 59.2, 59.4 (1) and (2), 60.1, 60.2, 60.3)

31 December 2026.

**Object.** The audited version of Part 10C, 67043 bytes, sha256 `9abc591d58eeb529f84d05f0129c27f2287e3ead733e5cad97526db987d3adde` (checked). I read the whole text twice and my part line by line at least three times. I have not opened any report of another auditor or reader. Line numbers refer to the audited version.

## 1. Result

| Statement | Verdict |
|---|---|
| 59.1: (59.1) and the conclusions drawn from (S1) to (S4) | VALID |
| 59.2: the expansion at $`I=0`$, (59.2), the conclusions after Theorem 22 | VALID (F2: a credit) |
| Theorem 22 (i), (ii) | VALID |
| 59.4, Comments 1 and 2 | VALID WITH MINOR FIXES (F1, F3, F4) |
| 60.1: one zero of $`\Delta'`$ in every gap; (60.1) | VALID |
| 60.1 (a), (b), (d) | VALID |
| 60.1 (c) | VALID (F5: one more line, optional) |
| Lemma 60.1, formula (60.5) | VALID |
| Lemma 60.2, inequality (60.6) | VALID |
| Proposition 60.3, with (60.8) | VALID |
| **My part as a whole** | **VALID WITH MINOR FIXES** |

I found no error and no gap in the mathematics. All fixes concern credits and wording. F1 should be carried out before publication: a paper of R. F. Bikbaev of 1993, which the text does not name, treats exactly this equation and contains the count of zeros and the function $`\Psi`$. It is open, and I have read it. Theorem 22 is not in it.

The verdicts rest on the facts which the text quotes: (S1) to (S4); [GKP], Theorem 1.1, Lemmas 3.1 and 3.2, Proposition 3.3, Section 5, Theorem 13.1, Proposition 18.2; [M1], formula (2) and Theorem 4; and, only for Theorem 22 (ii), [M2], Theorem 18.3 (ii).

The proof of Theorem 22 uses 60.4 to 60.6, which belong to auditor 3. I re-derived these three sections once as well and found nothing wrong. Whether each quotation there is exact belongs to the part of that auditor.

## 2. Findings

### F1. An earlier source for exactly this equation (credit; fix before publication)

*Place.* 59.4, Comment 2, from "The tools for such a formula" to the end (line 86); Comment 1, last sentence (line 85).

*What is wrong.* For the count of zeros and this equation Comment 2 names Kodama (1997), and of Bikbaev only a paper of 1996 which was not read. Two other papers of Bikbaev are open at Math-Net.Ru, and I have read them (Section 7). Both are earlier than Kodama's paper, and the first one treats $`iu_t+u_{xx}-2|u|^2u=0`$, that is (59.1), with finitely many gaps.

* [B93] R. F. Bikbaev, *Algebro-geometric inequalities arising in perturbation theory: The nonlinear Schrödinger equation* (Russian), Algebra i Analiz 5 (1993), no. 4, 67–82, https://www.mathnet.ru/eng/aa398; English translation: St. Petersburg Math. J. 5 (1994), no. 4, 719–732. The function $`s=d\Omega_2/d\Omega_1`$ there is $`2\chi`$. *Theorem 1:* $`s`$ increases on the spectrum, and it has exactly one simple pole in every gap; so $`\rho_k\ne0`$. The proof counts the zeros of $`2𝖰-s𝖯`$ in the gaps, with $`s`$ the value of $`2\chi`$ at a branch point; Step 1 of Lemma 60.2 does this for all real $`s`$. (For the monotonicity it also refers to his paper in Algebra i Analiz 2 (1990), no. 3, 131–143, which I have not read.) The function (35) there is $`\Psi`$ of 60.2. It is used for *Theorem 3*: the map from the branch points to the wave numbers and frequencies is nondegenerate, for an even number of open gaps which lie symmetrically to $`0`$.
* [B96] R. F. Bikbaev, *Nondegeneracy of amplitude-frequency modulation for finite-gap solutions of integrable nonlinear equations* (Russian), Mat. Zametki 59 (1996), no. 1, 53–61, https://www.mathnet.ru/eng/mzm1693; English translation: Math. Notes 59 (1996), 39–44. It treats the focusing equation and complex branch points. (17) there is again the function $`\Psi`$. *Theorem 1:* nondegeneracy almost everywhere, and wherever the two differentials have no common zero.

*What is not there:* a formula like (60.5), a statement on the sign of the second derivative of $`H_S`$, and a bound which does not depend on the number of the gaps. So Theorem 22 is not in these papers. But with $`\rho_k\ne0`$ and the function $`\Psi`$ a short argument gives that $`D^2H_S^*(I)`$ is negative definite on $`ℝ^N`$ for each single $`I\in(0,\infty)^N`$, without a uniform bound (5.4 below). For the KdV equation Part 10A, Section 52, Comment 1, says this openly. Part 10C should do the same.

*Corrected text*, Comment 2, instead of everything after the second sentence:

> The tools for such a formula and the count of zeros which gives the sign are known; for the credits see Part 10A, Section 52. For the equation (59.1) they are in R. F. Bikbaev, *Algebro-geometric inequalities arising in perturbation theory: The nonlinear Schrödinger equation*, Algebra i Analiz 5 (1993), no. 4, 67–82 (St. Petersburg Math. J. 5 (1994), no. 4, 719–732). By Theorem 1 there the function $`2\chi`$ increases on the bands and has exactly one simple pole in every gap; the proof counts zeros as in Lemma 60.2. The function $`\Psi`$ of 60.2 is (35) there. For the Whitham equations the count of zeros is also in Y. Kodama, arXiv:solv-int/9709012v1, Lemma 4.1. With these tools one can show, as for the KdV equation, that $`D^2H_S^*(I)`$ is negative definite on $`ℝ^N`$ for every single $`I\in(0,\infty)^N`$. New, as far as we know, is a bound which does not depend on the number of the gaps. For the nondegeneracy of the frequencies for finitely many gaps see Theorem 3 of the same paper; R. F. Bikbaev, Mat. Zametki 59 (1996), no. 1, 53–61 (Math. Notes 59, 39–44); and, by its title, R. F. Bikbaev, *The frequency map for the integrable nonlinear Schrödinger equation and geometry of zeros of Abelian differentials*, Russ. J. Math. Phys. 4 (1996), no. 1, 3–12, which we have not read.

*Corrected text*, Comment 1, last sentence:

> We have looked for a proof of Theorem 22 in the literature and found none; the search was short and not complete, and one paper which may contain a part of it was not accessible to us (the last paper of Bikbaev in Comment 2).

The author should read the two open papers before using this text. Both are also in the list of unread papers at the end of Part 10A; this list should be corrected as well.

*A remark, if the nondegeneracy is quoted.* In the machine-read text of [B96] which I had, (20) says that $`\Psi`$ vanishes at the two points at infinity if the wave numbers, the frequencies and the constants $`\alpha_1`$, $`\alpha_2`$ in (4) there do not change to first order. I do not see how this follows from the assumption, since $`\Psi(\infty)=-2\dot c_1=\sum h_k`$ (see 60.2), and the assumption does not mention the coefficient $`c_1`$ of $`\lambda^{-1}`$. I may misread the text. (At the corresponding place, (41), [B93] uses a symmetry; this formula is damaged in my copy, so I could not check the proof of Theorem 3 there.) For real branch points the conclusion is true in any case. With $`a_k`$ as in 60.3 we have $`\sum h_k=-2\sum a_k`$, so
```math
D^2H_S(I)(h,h)=16\Big(\sum a_k\Big)^2-\sum\kappa_ka_k^2,\qquad\kappa_k=16|\rho_k|\,𝖯'(\mu_k)^2/|𝖱(\mu_k)| .
```
Let $`s`$ be the value of $`\chi`$ at the last branch point. The residues of $`𝖱/((𝖰-s𝖯)𝖯)`$ have the sum $`1`$. They are $`16/\kappa_k`$ at the $`\mu_k`$, and they are negative at the $`N`$ zeros of $`𝖰-s𝖯`$ inside of the gaps, because $`\chi'>0`$. So $`\sum16/\kappa_k>1`$, and $`D^2H_S(I)`$ has on $`ℝ^N`$ exactly one positive and $`N-1`$ negative eigenvalues (Test 5). The text does not need this.

### F2. The generic nondegeneracy was known (credit; small)

*Place.* 59.2, last sentence (line 54).

*What is wrong.* The text says that the derivative of $`\nabla H_S^*`$ is an isomorphism of $`\ell^2`$ at every $`I\in\ell^1_+`$. That is right. It does not say that this was known for generic $`I`$, although the text cites both sources elsewhere: [M2], Corollary 18.2, page 84 (with $`p=4`$), and arXiv:1603.09252v1, (1.7), page 3 (from Proposition 3.1, page 24, which is quoted there from B. Grébert and T. Kappeler).

*Corrected text*, at the end of 59.2:

> (For generic $`I`$ similar facts are known. By [M2], Corollary 18.2, with $`p=4`$ there, $`\nabla H_S^*:V^2\to\ell^2`$ is a Fredholm map of index $`0`$ and generically a local diffeomorphism. By arXiv:1603.09252, (1.7), the map from the actions to the frequencies $`\nabla H_S`$ is, for finitely many open gaps, a local diffeomorphism on an open and dense set.)

Remark: Theorem 22 does not say that $`D^2H_S`$ itself is nondegenerate at every $`I`$, and the text does not claim it. For finitely many open gaps, on the directions of these gaps, it is true; see the end of F1.

### F3. The arXiv version does not contain the conjecture (factual addition; small)

*Place.* The entry [M2] in the references (line 382); Comment 1 (line 85).

*What is missing.* The quotation and its attribution are right. But a reader who opens the only open version of Korotyaev's paper, arXiv:0911.5235v1 (27 November 2009, no later version), will not find the conjecture. It contains two-sided bounds of $`-H_S^*`$ by $`\sum I_n^2`$ (Theorem 1.1, page 2), the frequencies for small actions (Theorem 1.2, page 3), and "the Kuksin conjecture" on a polynomial bound (page 2). It says nothing on the concavity of the Hamiltonian. The paper of Korotyaev and Kuksin states the conjecture for the KdV equation (arXiv:1110.4475v1, Remark 5, page 5).

*Corrected text*, end of the entry [M2]:

> of the first paper we have seen only the arXiv version 0911.5235v1, which does not contain the conjecture; the second paper states it for the KdV equation (arXiv:1110.4475v1, Remark 5).

### F4. The lower bound depends on $`C_0`$ (wording; small)

*Place.* Comment 2, second sentence (line 86).

*What is wrong.* "… have a positive lower bound which does not depend on the number of the gaps" can be read as a statement on all finite-gap potentials. Proved is a bound in terms of $`C_0`$ in (60.7).

*Corrected text:* "… have a positive lower bound which depends only on the number $`C_0`$ in (60.7), not on the number of the gaps".

*Remark.* In all my examples these coefficients were at least $`8`$, the value for one gap, also when a band closes (Test 4). So the sentence may be true without (60.7), but the text does not prove it.

### F5. One line on $`ℰ-e_k`$ (optional)

*Place.* 60.1 (c), end of the proof (line 150).

*What is missing.* The statement "$`ℰ-e_k`$ changes its sign if $`\lambda`$ crosses $`G_k`$" is used in 60.1 (d) and in Lemma 60.1, but the proof does not mention it. The reason is the same as in (a).

*Text to add:* "As in (a), $`ℰ'`$ changes its sign if $`\lambda`$ crosses $`G_k`$, and $`ℰ-e_k`$ vanishes at $`\lambda_k^\pm`$; so $`ℰ-e_k`$ changes its sign, too."

## 3. The delicate points

**(a) 60.1, zeros, (60.1), $`w`$.** Right.

* *One zero in every gap.* Rolle gives a zero of $`\Delta'`$ in the interior of every open gap. In a closed gap $`\Delta^2-4`$ has a double zero, so $`2\Delta\Delta'=0`$ with $`\Delta=\pm2`$. The circle $`|\lambda|=\pi n+\frac\pi4`$ has distance $`\ge\frac\pi4`$ from $`\piℤ`$, so the asymptotics hold on it, and Rouché gives $`2n+1`$ zeros for $`2n+1`$ disjoint sets. So all are simple. ([GKP], page 20, says "$`N+1`$ roots in the disc $`B_N`$". This is a slip for $`2N+1`$; it has no effect, because the text proves the right number itself.)
* *(60.1).* For $`|n|>m`$ the double zero of $`\Delta^2-4`$ cancels the double zero of $`(\Delta')^2`$. For $`|k|\le m`$ the zeros of both sides agree. The circles $`|\lambda|=\pi(n+\frac12)`$ have distance $`\ge\frac\pi2`$ from $`\piℤ`$, both sides tend to $`1`$ there, and the maximum principle applies to the entire quotient.
* *$`w`$.* The gain along $`\Gamma_k`$ is imaginary, and it is in $`2\piℤ`$ because $`2\cos(w+C)=2\cos w`$. So it is $`0`$. On the bands $`w'>0`$, $`|\Delta|<2`$ inside and $`w\in\piℤ`$ at the ends, so $`w`$ grows by exactly $`\pi`$. $`\Delta(\lambda_0^\pm)=2`$ fixes the multiple of $`2\pi`$. The constant term is $`\lim(\pi n-\lambda_n^\pm)=0`$ for $`n\to+\infty`$.
* *Left of $`G_{-m}`$.* There $`𝖯/\sqrt{𝖱}>0`$, too, and the same argument gives $`w(\lambda_n^\pm)=\pi n`$ also for $`n<-m`$. The text claims only $`n\ge-m`$ and needs only $`n\to+\infty`$. Nothing is missing.

**(b) The three formulas.** Right, with signs and factors.

* Formula (2) (page 9) and Theorem 4 (page 10) of arXiv:1403.1369v2 are quoted correctly: $`-(2i)^{1-3}H_3=\frac14H_3`$. The branch is confirmed by (4) on page 10 there: $`\Delta'/\sqrt{\Delta^2-4}=-iw'`$, which is the "second case" of the text.
* I derived $`c_1=-\frac12\int|u|^2`$ and $`c_3=-\frac18H_S(u)`$ independently of [M1] (5.1 below).
* $`u=Ae^{2\pi ilx}`$: $`w=-\pi l+\sqrt{(\lambda+\pi l)^2-A^2}`$, so $`c_1=-\frac12A^2`$ and $`c_3=-\frac12A^2(\pi l)^2-\frac18A^4`$. The open gap has the index $`n=-l`$, $`I_{-l}=A^2`$, and $`-8c_3=(2\pi l)^2A^2+A^4=H_S`$.
* Non-trivial example: Test 2 below, agreement to 18 digits.

**(c) $`𝖰`$, and the analyticity in $`I`$.** Right. The coefficient of $`\lambda^N`$ in $`𝖰`$ must be $`-\frac12\sum_k(\lambda_k^-+\lambda_k^+)`$. The remaining $`N`$ equations are uniquely solvable, because a nonzero polynomial of degree $`\le N-1`$ cannot have a zero in each of $`N`$ gaps. At the edge $`\lambda=\lambda_k^++s^2`$ gives $`\sqrt{𝖱}=s\,g(s^2,I)`$ with $`g\ne0`$ analytic, so $`ℰ'd\lambda`$ is analytic in $`(s,I)`$ up to $`s=0`$, and so $`e_k`$ is analytic in $`I`$. Across the gaps Cauchy's formula on a fixed circuit gives the analyticity of $`(w-\pi k)^2`$, of $`(w-\pi k)(ℰ-e_k)`$ and of $`b`$.

**(d) Lemma 60.1.** Right.

* *$`p`$.* $`\sqrt{𝖱}/(w-\pi k)`$ is analytic near $`G_k`$, because $`𝖱`$ and $`(w-\pi k)^2`$ have the same simple zeros. So $`\sqrt{𝖱}\,\dot w`$ is entire, and $`\dot w=O(\lambda^{-1})`$ gives degree $`\le N-1`$ and the leading coefficient $`\dot c_1=-\frac12\sum h_k`$.
* *$`\partial H_S/\partial I_k=4e_k`$.* The coefficient of $`\lambda^{-1}`$ in $`ℰ\dot w`$ is $`\dot c_3`$; the remainder $`O(\lambda^{-1})`$ of $`ℰ`$ gives only $`O(\lambda^{-2})`$. So $`-i\pi\sum e_kh_k=2\pi i\,\dot c_3=-\frac{\pi i}4\dot H_S`$.
* *$`\Psi`$ at infinity.* $`\Psi=-2\dot c_1+O(\lambda^{-1})`$, so $`\Psi\dot w=-2\dot c_1^2\lambda^{-1}+O(\lambda^{-2})`$, and the sum of the integrals is $`-\pi i(\sum h_k)^2`$. This gives the term $`4(\sum h_k)^2`$.
* *Residue at $`\mu_k`$.* It is $`-2\rho_kp(\mu_k)^2/𝖱(\mu_k)`$, and $`𝖱(\mu_k)<0`$ because $`\mu_k`$ is inside the gap. The sign is right.
* *$`\mu_k`$ close to an edge.* (60.5) stays exact. A small $`|𝖱(\mu_k)|`$ makes the negative term larger, which is the good direction. Under (60.7) it cannot happen anyway: $`\mu_k`$ is the centre of mass of $`\sigma_k`$, and $`\frac1C\le\varphi_k\le C`$ gives $`\mu_k-\lambda_k^-\ge\gamma_k/(2C^2)`$ and the same on the right.

**(e) Lemma 60.2.** Right. $`𝖰-s𝖯`$ is real and has a zero in the interior of each of the $`N`$ gaps. Nonreal zeros come in pairs, so the last zero is real. It may lie in one of the gaps (for one gap and $`s=0`$ the zeros are $`\pm\sqrt{I_0/2}`$, both in the gap); this plays no role. It cannot coincide with another zero, because $`\chi'(x)=1+\sum|\rho_k|/(x-\mu_k)^2>0`$; the proof does not need this. $`\mathrm{Im}\,\chi>0`$ in the upper half plane, and $`\chi(\mu_k+iy)=\rho_k/(iy)+O(1)`$ gives $`-\rho_k/y+O(1)>0`$, so $`\rho_k\le0`$. Step 2 uses only $`\rho_j\le0`$, and it gives (60.6) and $`\rho_k<0`$ strictly.

**(f) Proposition 60.3.** Right. Nothing but $`C_0`$ enters. To show this I write all constants out (I do not claim that they are good). Let $`C_1=\exp\big(\frac12C_0^2(\pi^2/3)^{1/2}\big)`$. Then

* $`C_1^{-1}\le\varphi_k\le C_1`$ on $`G_k`$, $`\sigma_k(G_k)\le\pi C_1`$, $`|\rho_k|\ge\gamma_k^2/(8C_1^2)`$;
* $`16|\rho_k|p(\mu_k)^2/|𝖱(\mu_k)|\ge8C_1^{-4}a_k^2`$, which is (60.8);
* $`|J_{nn}|\le\pi C_1`$, and for $`k\ne n`$ the subtraction gives $`|J_{nk}|\le\pi C_1C_0^4(n-k)^{-2}`$;
* the norm of the convolution with $`(n^{-2})_{n\ne0}`$ is at most $`\pi^2/3`$, so $`|h|\le2C_1(1+C_0^4\pi^2/3)\,|a|`$.

So $`c=2C_1^{-6}(1+C_0^4\pi^2/3)^{-2}`$ is possible. The subtraction is allowed by (60.3).

**(g) 59.2 and Comment 1.**

* *Neither concave nor convex.* Right. $`D^2H_S(0)`$ is $`2`$ on $`𝟏_0`$ and $`-4`$ on $`𝟏_1-𝟏_{-1}`$. Also exactly: $`H_S(t𝟏_0)=t^2`$ for $`t\ge0`$ is strictly convex, and by Theorem 22 $`H_S`$ is strictly concave on the segments with $`\sum I_n=a>0`$.
* *Strict concavity on $`\{\sum I_n=a\}`$.* Right: $`H_S-H_S^*=\sum(2\pi n)^2I_n+2a^2`$ is affine there.
* *Injectivity of $`\nabla H_S^*`$.* Right: $`\langle\nabla H_S^*(J)-\nabla H_S^*(I),J-I\rangle\le-c|J-I|^2`$ with $`c=c(𝒦)`$ for the segment $`𝒦=[I,J]\subset\ell^1_+`$, which is compact. The use of Lax and Milgram is right as well.
* *Meaning of $`D^2H_S`$ on $`\ell^{1,2}_+`$.* This set has no interior points. The second derivative still does not depend on the choice of the extension: points with all $`I_n>0`$ are dense, and for $`h`$ with finite support $`I+th`$ stays in the set. So (59.3) has a clear meaning.
* *The quotation* is right word for word ([M2], page 12, with the two numbers left out), and so is the account of the Remark after Theorem 0.2. $`V^2`$ contains $`\ell^1_+`$ by page 84 there. About Korotyaev's conjecture see F3.
* *Earlier proofs.* I found none (Section 7). For each single $`I`$ with finitely many open gaps, and without a uniform bound, the negative definiteness follows from known tools (F1 and 5.4). One paper of Bikbaev could not be read.

**(h) Own program.** `fg.py` with `test1_hessian.py`: two and three gaps, (60.5) agrees with second differences of $`H_S`$, with errors below $`10^{-23}`$ (Section 6).

## 4. General points

* *Order and dependence of the constants.* $`C_0`$ is fixed first, and every other constant is a function of $`C_0`$ (see (f)). None depends on $`m`$, on $`h`$ or on single gaps.
* *Sentences that are stronger than the proof.* In my part only the one in F4.
* *Hidden genericity or smallness.* None. All $`I\in(0,\infty)^N`$ are allowed, and nothing is excluded for $`\mu_k`$ or for the last zero of $`𝖰`$. The passage from $`I_k>0`$ to $`I_k\ge0`$ is made in 60.5 by density.
* *Quoted theorems.* The hypotheses are satisfied where they are used: $`u`$ is smooth in 60.1, and [M1], Theorem 4 needs only $`u\in H^2`$ for $`k=3`$.
* *Attempts to break the statements.* One gap, exactly; $`u=Ae^{2\pi ilx}`$; large actions with bands of length 0.41 and 1.30 and one gap of length 0.076; two gaps which nearly touch; 25 gaps; 13 gaps, some of length about $`10^{-6}`$. No statement failed.

## 5. Second derivations

### 5.1 The formulas in 60.1 (b), by the Riccati equation

$`L(u)f=\lambda f`$ means $`f_1'=-i\lambda f_1+iuf_2`$, $`f_2'=i\lambda f_2-i\bar uf_1`$. For $`r=f_1/f_2`$ we get $`r'=-2i\lambda r+iu+i\bar ur^2`$, that is
```math
r=\frac u{2\lambda}+\frac i{2\lambda}r'+\frac{\bar ur^2}{2\lambda},\qquad r\sim\frac{r_1}\lambda+\frac{r_2}{\lambda^2}+\dots,\quad r_1=\frac u2,\quad r_2=\frac i4u_x,\quad r_3=-\frac{u_{xx}}8+\frac{|u|^2u}8 .
```
The multiplier of $`f_2`$ is $`\exp\big(i(\lambda-\int\bar ur\,dx)\big)`$, so $`w=\lambda-\int\bar ur\,dx`$ and
```math
c_1=-\frac12\int|u|^2dx,\qquad c_2=-\frac i4\int\bar uu_x\,dx,\qquad c_3=-\frac18\int(|u_x|^2+|u|^4)\,dx=-\frac18H_S(u).
```
With (S3) this gives $`\sum I_k=-2c_1`$ and $`H_S=-8c_3`$ without [M1].

### 5.2 Formula (60.5), by the motion of the branch points (the step that I find most critical)

This derivation does not use $`\Psi`$. Let $`\beta`$ run through the $`2N`$ numbers $`\lambda_k^\pm`$, and let $`p_k`$ be the polynomial $`p`$ for $`h=𝟏_k`$, so that $`p=\sum h_kp_k`$.

1. Near $`\beta`$ we have $`w-\pi k=2𝖯(\beta)\sqrt{\lambda-\beta}/\sqrt{𝖱'(\beta)}+\dots`$ Comparison of the singular terms in $`\dot w=p/\sqrt{𝖱}`$ gives $`\dot\beta=-p(\beta)/𝖯(\beta)`$.
2. Let $`\partial_\betaℰ`$ be the derivative with respect to one branch point, the others being fixed. Near $`\beta`$ its singular part is $`-2𝖰(\beta)/\big(\sqrt{𝖱'(\beta)}\sqrt{\lambda-\beta}\big)`$. We have $`\partial_\betaℰ\cdot p_k/\sqrt{𝖱}=O(\lambda^{-2})`$, so the sum of its integrals over all $`\Gamma_j`$ is $`0`$. In $`G_j`$ the function $`(\partial_\betaℰ-\partial_\beta e_j)\,p_k/\sqrt{𝖱}`$ is single-valued, and its only pole is $`\beta`$, with the residue $`-2𝖰(\beta)p_k(\beta)/𝖱'(\beta)`$. Hence $`-i\pi\,\partial_\beta e_k-4\pi i\,𝖰(\beta)p_k(\beta)/𝖱'(\beta)=0`$, that is $`\partial_\beta e_k=-4𝖰(\beta)p_k(\beta)/𝖱'(\beta)`$.
3. So $`\sum_kh_k\dot e_k=4\sum_\beta\dfrac{𝖰(\beta)\,p(\beta)^2}{𝖯(\beta)\,𝖱'(\beta)}`$.
4. $`𝖰p^2/(𝖯𝖱)`$ is $`\frac14(\sum h_k)^2\lambda^{-1}+O(\lambda^{-2})`$ at infinity. The sum of its residues at all $`\beta`$ and all $`\mu_k`$ is therefore
```math
\sum_\beta\frac{𝖰p^2}{𝖯𝖱'}(\beta)+\sum_k\rho_k\frac{p(\mu_k)^2}{𝖱(\mu_k)}=\frac14\Big(\sum h_k\Big)^2 .
```
5. With $`𝖱(\mu_k)=-|𝖱(\mu_k)|`$ and $`D^2H_S(h,h)=4\sum h_k\dot e_k`$ this is (60.5).

### 5.3 Inequality (60.6), without a count of zeros

Put $`x_k=-\rho_k`$. The two integral conditions in Step 2 of Lemma 60.2, without any knowledge of signs, say $`x=b+Kx`$ with
```math
b_k=\frac1{\sigma_k(G_k)}\int_{G_k}(\lambda-\mu_k)^2d\sigma_k>0,\qquad K_{kj}=\frac1{\sigma_k(G_k)}\int_{G_k}\frac{(\lambda-\mu_k)^2}{(\lambda-\mu_j)(\mu_k-\mu_j)}d\sigma_k>0\ (j\ne k),\qquad K_{kk}=0 .
```
For $`N=1`$ this is $`x=b`$. For $`N\ge2`$ let $`r`$ be the spectral radius of $`K`$ and $`y>0`$ its left Perron vector. Then $`(1-r)\,y\cdot x=y\cdot b>0`$, so $`r\ne1`$. This holds for all real branch points $`\beta_1<\dots<\beta_{2N}`$. They form a connected set, $`r`$ is continuous on it, and $`r\to0`$ if all gaps shrink to different points. So $`r<1`$ everywhere and $`x=\sum_nK^nb\ge b`$, which is (60.6).

### 5.4 Definiteness for each single $`I`$, without residues of $`\Psi\dot w`$

This is the method of Krichever and Bikbaev, applied to $`H_S^*`$. Let $`I\in(0,\infty)^N`$, and let $`h\inℝ^N`$ satisfy $`D^2H_S^*(I)(h,g)=0`$ for all $`g\inℝ^N`$. This means $`\dot e_k=\eta`$ for all $`k`$, with $`\eta=\sum h_j`$. By the formula for $`\Psi`$ near $`G_k`$ in 60.2, $`\Psi-\eta=(w-\pi k)\big(\dot b-\frac p{𝖯}b'\big)`$ there. So $`(\Psi-\eta)𝖯/\sqrt{𝖱}`$ is entire. It tends to $`0`$ at infinity, because $`\Psi\to-2\dot c_1=\eta`$. So $`\Psi=\eta`$, that is $`(\dot{ℰ}-\dot e_k)\sqrt{𝖱}=2𝖰p/𝖯`$. The left side is analytic at $`\mu_k`$, and $`𝖰(\mu_k)\ne0`$. Hence $`p(\mu_k)=0`$ for all $`k`$, so $`p=0`$ and $`h=0`$.

So $`D^2H_S^*(I)`$ is nondegenerate on $`ℝ^N`$ for all $`I\in(0,\infty)^N`$. It is continuous in $`I`$, and for $`I\to0`$ it tends to $`-2\,\mathrm{Id}`$. So it is negative definite. This confirms the sign in (60.5) once more. It gives no bound which is uniform in $`N`$; that is what (60.6) and 60.3 add.

## 6. Numerical tests (own programs; they prove nothing)

Before I wrote `fg.py`, I had seen the first 40 lines of the author's `hess_nls.py`. I took nothing from them. The author compares (60.5) with difference quotients of $`4\sum h_ke_k`$ along a curve. I use second differences of $`H_S=-8c_3`$ at prescribed actions, and in Test 2 an explicit potential.

**Test 1** (45 digits). The branch points are found by Newton's method from $`w(G_k)=\pi n_k`$ and given $`I_k`$.

| open gaps $`n`$ | actions | $`h`$ | $`D^2H_S(h,h)`$ | difference to (60.5) |
|---|---|---|---|---|
| 0, 1 | 0.8, 1.3 | (1, 0) | 1.89002006029138 | 4e-25 |
| 0, 1 | 0.8, 1.3 | (1, −1) | −3.80011318102471 | 3e-25 |
| 0, 1 | 0.8, 1.3 | (0.7, −1.9) | −2.22935495520212 | 4e-25 |
| −1, 0, 2 | 0.6, 1.1, 0.9 | (0.4, −1.3, 0.8) | −4.84415456689397 | 6e-24 |
| −1, 0, 2 | 0.6, 1.1, 0.9 | (1, 1, −2) | −12.3503629706117 | 6e-24 |
| 0, 1, 2 | 4, 7.5, 0.002 | (0, 0, 1) | 1.33783760847439 | 2e-25 |
| 0, 1, 2 | 4, 7.5, 0.002 | (1, −1, 0.3) | −2.83141394481145 | 1e-24 |

In all cases $`\sum I_k+2c_1`$, $`4\sum J_{k,3}+8c_3`$, the difference between $`dH_S`$ and $`4\sum e_kh_k`$, and the leading coefficient of $`p`$ plus $`\frac12\sum h_k`$ were $`0`$ up to $`10^{-30}`$ or better.

**Test 2** (40 digits, end to end). $`u_s=(0.9+0.3s)+(0.7-0.2s+0.35is)e^{2\pi ix}+(0.3+0.2i+0.5is)e^{-4\pi ix}`$ near $`s=0`$. The spectrum comes from a Fourier matrix, and 21 gaps are kept.

* $`\sum I_n=1.43=\int|u|^2`$; $`\sum nI_n=-0.23=-\sum j|u_j|^2`$; $`H_S(u)=-8c_3=4\sum J_{n,3}=43.0499017804010088`$.
* $`dH_S/ds=\sum4e_nI_n'=22.5075771542658659`$.
* $`d^2H_S/ds^2=\sum4e_nI_n''+[\text{(60.5) with }h=I']=96.8222209301310352`$, where (60.5) alone is $`0.0395353383166`$. All digits shown agree.

**Test 3** (30 digits). The smallest eigenvalue of $`h\mapsto4(\sum h_k)^2-D^2H_S(h,h)`$ does not fall with the number of the gaps. For gaps of length $`1/(1+|n|)`$ it is 1.9752 (3 gaps), 1.9777 (9), 1.9778 (25). For gaps of length $`2.4/(1+|n|)^{0.6}`$ it is 1.8259, 1.8619, 1.8655 for the same numbers of gaps. If two gaps of length 2 come close, it falls: 1.854, 1.466, 1.128, 0.998 at the distances 1, 0.1, 0.01, 0.003. So in these examples the constant in Proposition 60.3 really gets worse when a band closes.

**Test 4** (30 digits). The coefficients $`16|\rho_k|𝖯'(\mu_k)^2/|𝖱(\mu_k)|`$ of $`a_k^2`$ in (60.8) are $`8`$ for one gap. For the two gaps of Test 3 they grow from 9.5 to 13.9 when the band closes, and in 40 random examples with 2 to 6 gaps they were at least 8.0. So the loss in Test 3 comes from Step 4 ($`h`$ in terms of the $`a_k`$).

**Test 5** (30 digits). In 30 random examples with 2 to 6 gaps the two sides of the residue identity at the end of F1 agree up to $`10^{-25}`$, $`\sum16/\kappa_k\ge2.5`$, and the matrix of $`D^2H_S(I)`$ on $`ℝ^N`$ has exactly one positive eigenvalue.

A second run of the Tests 1 and 3, and of Test 2 with 13 gaps, gave the same output.

## 7. Literature

*Searched on 31 December 2026.* arXiv (about 30 API queries with combinations of: defocusing NLS, Zakharov–Shabat, Birkhoff coordinates, action variables, frequency map, concave, convex, Nekhoroshev, twist condition, finite gap; authors Molnar, Kappeler, Korotyaev, Vaninsky, Bikbaev, Huang, Levermore); OpenAlex (about ten phrase searches, and the titles of the works citing Korotyaev's IMRN paper, both works of Molnar, Korotyaev–Kuksin, Kappeler–Maspero–Molnar–Topalov, Bikbaev–Kuksin, Henrici–Kappeler on the Toda lattice, and the book of Grébert and Kappeler); zbMATH Open (Bikbaev, Korotyaev, phrases); Crossref; a general web search. I found no proof of the strict concavity for the defocusing NLS at all actions.

*Read at the cited places:*

* [M2] J. C. Molnar, dissertation, Zürich 2016, pages 11 to 15, 83 to 85, 96 to 98. The server of the University did not answer; I used the copy on the author's page, https://janbernloehr.de/Download/fs16/diss.pdf (145 pages, sha256 `e8f94463e6f27d5356d4615c6ba980d18411eeede98a430885dea6797f48ee86`).
* [M1] arXiv:1403.1369v2 (6 October 2015), pages 8 to 10 and 36. [GKP] arXiv:0907.3938v1 (22 July 2009), pages 16 to 20, 25 to 28, 73, 77, 100. [KST] arXiv:1505.07394v1 (27 May 2015), pages 2, 3, 6. [KaMo] arXiv:1607.04454v1 (15 July 2016), pages 2, 3. The quotations in my part agree with them.
* E. Korotyaev, arXiv:0911.5235v1 (27 November 2009). E. Korotyaev, S. Kuksin, arXiv:1110.4475v1 (20 October 2011), pages 4, 5.
* M. Berti, T. Kappeler, R. Montalto, arXiv:1603.09252v1 (30 March 2016), pages 3, 23, 24.
* Y. Kodama, arXiv:solv-int/9709012v1 (30 September 1997), Lemma 4.1, page 21: the count of zeros for the same quotient, as Comment 2 says.
* T. Kappeler, A. Maspero, J.-C. Molnar, P. Topalov, arXiv:1502.05857v1 (20 February 2015): KdV only.
* K. L. Vaninsky, *A convexity theorem in the scattering theory for the Dirac operator*, arXiv:solv-int/9607004v1 (16 July 1996): the image of the momentum map on the line is a convex cone; nothing on the Hamiltonian as a concave function.
* [B93] and [B96] (F1), both complete, in Russian, from Math-Net.Ru. I had them as machine-read text. Some formulas are damaged there; the statements and formulas which I quote are readable. In [B93] I cannot see all page numbers, so I quote theorems and formulas.

*Not openly available as far as I can see, so not read:* R. F. Bikbaev, Russ. J. Math. Phys. 4 (1996), no. 1, 3–12 (Zbl 0912.35142; key words "frequency map", "nonlinear Schrödinger equation", "degeneracy problem"); the printed version of Korotyaev's paper (https://doi.org/10.1093/imrn/rns110); the book of Grébert and Kappeler.

## 8. What I did not check

* The proofs of the quoted facts (S1), (S2), (S3), of the statements quoted from [GKP], and of [M2], Theorem 18.3. I compared only the statements. The same holds for the proofs in [B93] and [B96], apart from the step named in F1.
* 59.3, 59.4 (3) to (5), 59.5, 61 and 62 line by line. I read them twice, and no error struck me.
* That the actions in [KST] and [KaMo] are the ones defined by the integrals in [GKP]. The text says openly in 62.3, item 4, that it uses this.

In the folder `checks/part-10C-audit-1`: `fg.py`, `test1_hessian.py`, `test2_potential.py`, `test3_constant.py`, `test4_coefficients.py`, `test5_signature.py` and their outputs `test*-output.txt`.
