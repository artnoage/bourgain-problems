*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026, that had no part in writing the paper `papers/p138-invariant-measure-nls-circle-second-proof.tex`. The part of this auditor: the abstract, Sections 1 to 7, 12 and 13, the appendix and the bibliography line by line; it also followed Sections 8 to 11 as a reader. The report is about the version of the paper before the corrections (29 pages, sha256 of the .tex `583d2126f8d5aac95a57329f167e38f20163a1fe1e3f7ae6f004ce92b511bfdc`); line numbers refer to that version. The findings F1 to F8, F10 and F11 are carried out in the published version, partly in other words; because of F9 the first paper was changed. The programs are in `checks/second-paper-audit-1/`. No human has checked the paper or this report. sha256 of the original report: `43466f346c901d8709357a3838c55e2ef3a986ef401555a27cb39d1314ab24d9`.*

# Audit 1 of the paper "An invariant measure on smooth functions for the nonlinear Schrödinger equation on the circle: a proof without invariant tori"

**Object.** `p138-invariant-measure-nls-circle-second-proof.tex`, the version before the corrections, 29 pages, sha256 `583d2126f8d5aac95a57329f167e38f20163a1fe1e3f7ae6f004ce92b511bfdc`. Line numbers are those of the .tex, formula numbers those of the PDF.

**My part.** Abstract, Sections 1–7, Section 12 with Theorem 2, Section 13, Appendix A, Provenance, bibliography, line by line. I also followed every step of Sections 8–11, as a reader. I wrote down my opinion before I opened the public notes and their audits.

## 1. Result

**The paper as a whole: VALID WITH MINOR FIXES.**

- I found no gap and no error in a proof. Theorem 1, Theorem 2, Proposition 2.3 and all lemmas are VALID as stated.
- Theorem 2 and Section 12, which nobody had read before, are correct. The proof of part (b) even gives the bound $`\delta a_n/8`$ and $`\rho(Y)\ge1-\delta/4`$.
- All fixes concern credits or wording (F1–F11). Only F1 should not be left out. Section 1.4 says that it names the results closest to the paper, but the closest finite-time predecessor of Theorem 2(b), by Liu and Xiang (Nonlinearity 2024), is missing.

## 2. Verdict for every statement

The last column says on what the constants, or the lower bound for $`\lambda_0`$, depend. Nothing depends on $`N`$, $`T`$, $`\kappa`$, the step $`i`$ or a mode.

| Statement (line) | Verdict | Depends on |
|---|---|---|
| Abstract (79) | VALID WITH MINOR FIXES (F7, optional) | |
| Theorem 1 (107) | VALID | $`f,\theta`$ |
| Theorem 2 (a), (b) (121) | VALID | $`f,\theta,\delta`$ |
| Remarks (1), (2), (3) (132) | VALID | radius of the ball: $`f`$ |
| Section 1.2 (140) | VALID WITH MINOR FIXES (F8, optional) | |
| Sections 1.3, 1.4 (159, 170) | VALID WITH MINOR FIXES (F1, F2, F3, F11) | |
| Sections 1.1, 1.5, 1.6 (86, 179, 188) | VALID | |
| Lemma 2.1 (a), (b), (c) (217) | VALID | $`\delta_0(f)`$; (c) is a limit for each $`u_0`$ and $`T`$, without a rate |
| Proposition 2.2 (244) | VALID | true for every $`\lambda_0>0`$ |
| Proposition 2.3 (285) | VALID | $`f,\theta`$ |
| Lemma 3.1 (318) | VALID (F4, optional) | $`C(f)`$, then $`\kappa_0(f)`$ |
| Lemma 4.1 (a)–(f) (383) | VALID | absolute; in (f) $`\lambda_0\ge\lambda(\theta)`$ |
| Lemma 5.1 (422) | VALID | absolute |
| Lemma 5.2 (a)–(e) (433) | VALID, each part | $`C_1(\theta)`$, then $`\lambda(\theta)`$ |
| Remark after Lemma 5.2 (513) | VALID | |
| Lemmas 6.1 (559), 6.2 (595), 6.3 (637) | VALID | absolute; for $`\lambda_0`$ as in Lemma 4.1 |
| Lemmas 7.1 (663), 7.2 (699) | VALID | absolute; in 7.2 $`\lambda_0\ge\lambda(\theta)`$ |
| Proposition 8.1 (763) | VALID (as a reader) | $`f,\theta`$ |
| Lemmas 9.1 (942), 9.2 (993) | VALID (as a reader) | $`f,\theta`$ |
| Lemmas 10.1 (1028), 10.2 (1059) | VALID (as a reader) | $`\theta`$; $`f,\theta`$ |
| Section 11, proof of Proposition 2.3 (1097) | VALID (as a reader) | $`J`$ depends on $`N,T`$; no estimate depends on $`J`$ |
| Section 12, proof of Theorem 2 (1161) | VALID | $`f,\theta,\delta`$ |
| Section 13 (1177) | VALID | |
| Appendix A (1196) | VALID, all entries recomputed | |
| Provenance (1254) | VALID WITH MINOR FIXES (F5, F6, F9) | |
| Bibliography (1263) | VALID; one entry to add (F1) | |
| **Paper as a whole** | **VALID WITH MINOR FIXES** | |

**Order of the choices:** $`f,\theta`$ (and $`\delta`$), then $`\delta_0(f)`$ and $`\kappa_0(f)`$, then $`C_1(\theta)`$, then $`\lambda_0`$, then $`N,T,\kappa`$, then $`J`$. There is no circle, since $`K_i`$ is defined without $`p_i`$. No constant is used before it is chosen.

## 3. Findings

None of them touches a proof. I also proposed exact texts for the changes; the file with these changes compiles (30 pages, no undefined reference).

**F1. A credit is missing (line 175, Section 1.4). Should be fixed.** J. Liu and D. Xiang, *Exact global control of small divisors in rational normal form*, Nonlinearity 37 (2024), 075020; read as arXiv:2307.12652v1 (24 July 2023), Theorem 2.1, p. 10. The equation is the same, without parameters, with $`\varphi(0)=0`$, $`\varphi'(0)\ne0`$. For Gaussian data of size $`\varepsilon`$ in a Gevrey space, with probability at least $`1-\varepsilon^{1/8}`$, they bound the change of every action in the unit of its weight, as Theorem 2(b) does, but for finite times. Bernier and Procesi cite the paper on p. 2 of [BP]. Theorem 2(b) stays new, because it holds for all times. Insert after "…are excluded with a small probability.":

> The finite-time result which is closest to Theorem 2(b) is due to Liu and Xiang [LX, Theorem 2.1]. For the same equation and for typical data of the size $`\varepsilon`$ in a Gevrey space with the weights $`e^{\varrho|n|^\theta}`$, $`\varrho>0`$, $`0<\theta<1`$, they proved that every action stays within $`\varepsilon^{5/2}e^{-2\varrho|n|^\theta}`$ of its initial value for the times $`|t|\le\varepsilon^{-|\ln\varepsilon|^\beta}`$, where $`\beta<1`$ is any given number.

**F2. What was known for all times (line 175). Recommended.** Two facts from [BP, p. 2] show what is new in Theorem 2(b):

> For the integrable equation, $`f(y)=by`$, the actions are nearly constant for all times and for all small data (Grébert and Kappeler, as quoted in [BP, p. 2]); otherwise Bernier and Procesi call the problem for all times without a potential open [BP, p. 2].

**F3. The list of common ideas is incomplete (line 168, Section 1.3). Minor, a matter of fairness.** The main device of the reduction is also in both proofs: [I1, p. 9] replaces $`E`$ in the truncated Gaussian density by its infimum on the orbit, and [I1, p. 10] names the weak-∗ limit as common. Add to the list:

> …, and the invariant measure is a weak-∗ limit of invariant measures of truncated systems, in whose Gaussian densities $`E`$ is replaced by an extreme value of $`E`$ on the orbit (the infimum in [I1], the supremum here).

**F4. Dependence on $`N`$ in Lemma 3.1 (line 323). Optional.** The coefficients may depend on $`N`$. For $`f(y)=by+dy^3`$ the construction gives $`b_\kappa=b-36d\kappa^2`$ for $`N=1`$ and $`b+36d\kappa^2`$ for $`N\ge2`$ (exact computation). This is harmless, because only $`|b_\kappa-b|\le C\kappa`$ is used. The public text said so, and the sentence was lost. Add: "(The numbers $`c(\kappa)`$, $`b_\kappa`$, $`q_k`$ and $`c_{k,m}`$ may depend on $`N`$, but the constants $`C`$ do not.)"

**F5. "all three found the proof valid and no gap" (line 1255). Minor.** Only auditor C gave a verdict on the whole proof. A gave "no formal verdict" on the second half, and B's verdicts are only for that half. Replace by: "Each of them found the part which it checked valid, and none of them found a gap."

**F6. Provenance does not name all changes (line 1257). Minor.** The argument on the Borel sets of $`C^\infty(𝕋)`$ in Section 2, the end of Section 8.3, Step 4 of Section 11, the lower bound of the actions in $`𝒯_i`$ and $`𝒯`$, and several constants also differ from the audited text. I proposed a sentence which says this.

**F7. Abstract (line 79). Optional.** "The invariant measure is then the limit of measures with the density $`\exp(-\sup\dots)`$" omits the restriction to small data and the normalization. Text: "…is then obtained as a limit of normalized measures which have on small data the density $`\mathrm{const}\cdot\exp(-\sup_t\sum_n|u_n(t)|^2/a_n)`$."

**F8. Section 1.2 (line 157). Optional.** "both sums are differences of the values of a smooth function at two points" is imprecise: there are two functions and the same two points. Text: "each of the two sums is, up to small terms, the difference of the values of a smooth function at two points near each other, and the two points are the same for both sums."

**F9. The two papers should agree (line 1257). Optional here.** [I1, Section 1.5, p. 10] says that this second proof gives "no estimate of the actions $`|u_n(t)|^2`$ for given data, and no closeness of the measure to $`\rho`$". This is true for the public notes, but no longer for the present paper. I proposed half a sentence. Better: change the first paper.

**F10. Section 4 (line 366). Optional.** The function $`\phi`$ appears without a reason. One sentence helps: when $`i`$ increases by one, six factors with $`\lambda_n\ge\ell_{i+1}`$, or four with $`\lambda_n\ge5.5\,\ell_{i+1}`$, gain $`6\cdot\frac{11}{30}=4\cdot\frac{11}{20}=2.2`$ times $`\ell_{i+1}-\ell_i`$, and the term with $`\sigma_i`$ does the same for very long monomials.

**F11. Section 1.3 (line 164). Optional.** "we obtain no information on the motion" is slightly too strong the other way: Poincaré's recurrence theorem applies to every invariant probability measure. My text mentions it.

The open place in line 1259, on the audits of the present paper, has to be filled in.

## 4. Record of the check, in seven groups (a) to (g)

**(a) Section 2.** The reduction is complete.
- $`E^+`$ is finite, because $`E\le M\max_na_n^{-1}`$ and $`M`$ is preserved. It is lower semicontinuous and constant on orbits.
- The sets in (2.3) decrease in $`T`$, so their intersection has measure at least $`1-\beta`$. This is the step from finite $`T`$ to all times, for one fixed $`\lambda_0`$.
- $`S_N`$ is closed and invariant and contains the ball of radius $`\delta_0`$. So $`Z_N\ge e^{-\alpha}(1-\beta-\gamma)`$, and $`8e=e/(1-\frac34-\frac18)`$.
- The flows converge in $`H^1`$ for each $`u_0\in B`$, uniformly for $`|t|\le T`$. No uniformity in $`u_0`$ is claimed or needed. The test functions $`1_B\,\varphi\circ\Phi_t`$ are bounded Borel functions, which is enough for the weak-∗ convergence.
- Focusing $`f`$ is allowed. Lemma 2.1 uses only $`|𝖥(y)|\le Cy^2`$ and small data, never a sign.
- $`X`$ is a Borel set, because rational $`t`$ suffice, and $`\Phi_sX=X`$ follows from the group property.
- The new argument on Borel sets is correct: the $`H^s`$ norms are suprema of continuous functions on $`H^1`$, and $`C^\infty(𝕋)`$ is separable.

**(b) Sections 3 and 4.**
- $`ℋ^\kappa`$ is a polynomial on all of $`V_N`$, equal to $`H`$ only on $`\{M=\kappa\}`$. There $`dH=dℋ^\kappa+(\partial_\kappaℋ^\kappa)\,dM`$, and with the gauge invariance this gives (3.6). The signs in (3.1), (3.2) are right.
- Lemma 3.1 was recomputed exactly for $`N\le4`$ and $`|u|^4,|u|^6,|u|^8`$: identity on $`\{M=\kappa\}`$, no pair $`(0,1)`$, equal coefficients of all $`I_n^2`$. The example after the lemma ($`b_\kappa=b+6c\kappa`$) is right.
- All exponents of Lemma 4.1 (a)–(f) were derived again.

**(c) Section 5.** The case distinction is complete.
- Legs are counted with multiplicity, so repeated letters are covered. Zero or one far leg is impossible because of $`X\ge12q^2Q^2`$.
- Opposite modes $`n,-n`$ need no extra case. In Case 1 the squares add. In Case 2 $`f_1=-f_2`$ is excluded by $`|f_1-f_2|\le qQ<X`$. In Case 3 opposite modes may occur, for instance $`g_3=-g_2`$ with $`D_1=2|g_2|`$, and (5.2) covers them. Always $`D_1,D_2\ge1`$, because $`g_3`$ has the other sign and $`k`$ contains no mode with both signs.
- Exact resonances $`k\cdot n^2=0`$ in $`K_i`$ have only modes with $`\langle n\rangle\le p_i`$. They are controlled by the actions in Section 9.
- In (e), $`n_0\le|k|+1`$, and $`n_0\in\Lambda`$, since otherwise $`s=0`$. Because of $`k_{n_0}=0`$ we get $`k\cdot𝖽=|k_{\rm low}|_2^2`$.
- The count in (d) is right. For $`\theta=1/100`$ it needs $`\lambda_0\approx10^{1500}`$, as Section 13 says.

**(d) Sections 6 and 7.**
- My program for Lemma 6.1 tested 7009 brackets and 7009 products: no failure in the order of $`z`$, but 3150 failures in the order of $`y`$. The warnings in lines 557 and 1193 are justified.
- In Lemma 6.2, $`r^r\le e^rr!`$ is used correctly. The constant terms, which $`𝐃_i`$ does not see, are controlled by (6.7).
- In Lemma 7.2 the condition $`\nu\ne l`$ is necessary, and it holds where the lemma is used.

**(e) Theorem 2 and Section 12.**
- $`\varepsilon_1,\varepsilon_2,\varepsilon_3`$ in (11.1) and $`\sum_n(1+n^2)a_n`$ depend only on $`\lambda_0,\theta`$ and tend to 0. The slowest is $`\varepsilon_3\approx2.3/\lambda_0`$, so $`\lambda_0`$ must be at least about $`18/\delta`$.
- With $`\delta'=\delta/8`$, (11.6) and (12.1) give $`A_{N,T}\subset A'_{N,T}`$. These sets are closed and decrease in $`T`$, so $`\rho_N(A'_N)\ge1-\delta'`$ for all times.
- $`\alpha=\beta=\gamma=\delta'`$ gives $`g\le e^{\delta'}/(1-2\delta')\le1+8\delta'=1+\delta`$, because $`1+x+x^2\le(1+8x)(1-2x)`$ is the same as $`17x^2\le5x`$.
- $`|\mu(A)-\rho(A)|\le\delta`$ follows from $`g-1\le\delta`$, used for $`A`$ and for its complement.
- (b) is correct: $`\rho(Y_N)\ge1-2\delta'`$ for each $`N`$ gives the same bound for the limsup. For fixed $`(n,t)`$ infinitely many $`N`$ are available, and Lemma 2.1(c) gives the inequality for the full equation.
- There is no contradiction to exact resonances or to small denominators. The excluded set of measure at most $`\delta`$ contains the neighbourhoods of the resonances with indices in the sets $`K_i`$; see Section 7.

**(f) Section 1.** Every sentence was compared with the proofs. Remarks (1)–(3) are correct. The questions of Bourgain (1998, p. 15; 2002, Section 11) and Kuksin (1998, Section 2.1) are quoted correctly. "An answer, for this equation and for small data" is not too strong, and Remark (1) says in which sense the measure is not trivial. The novelty claim in line 173 is properly limited ("Apart from [I1] we have not found…"). I searched again and found nothing against it, but the search was not exhaustive.

**(g) Attempts to refute the theorems.** See Section 7.

## 5. Second derivations

I regard Lemma 6.2 (uniformity in $`N`$) and Lemma 5.2(c) (the reason why $`E`$ stays bounded) as the most critical steps. Theorem 2 is added because it is new.

### (A) Lemmas 6.1 and 6.2

*One mode.* Treat $`J,u,\bar u`$ as independent and use the chain rule for $`J=u\bar u-\xi`$. The terms with $`\partial_J`$ of both factors cancel, and one gets exactly

- $`\{J^mu^\kappa,J^{m'}\bar u^{\kappa'}\}=-i\bigl[\kappa\kappa'J^{m+m'}u^{\kappa-1}\bar u^{\kappa'-1}+(\kappa m'+m\kappa')J^{m+m'-1}u^\kappa\bar u^{\kappa'}\bigr]`$,
- $`\{J^mu^\kappa,J^{m'}u^{\kappa'}\}=-i(\kappa m'-m\kappa')J^{m+m'-1}u^{\kappa+\kappa'}`$.

By (6.3), replacing $`u\bar u`$ by $`\xi+J`$ does not increase the majorant in the order of $`z`$. So the majorant of the bracket is at most $`e^{2\tau}(\kappa\kappa'+\kappa m'+m\kappa')e^{-2\tau(m+m')}y^{S+S'-2}`$, and this is at most $`e^{2\tau}\partial_y[v]\,\partial_y[v']`$, since $`SS'=(2m+\kappa)(2m'+\kappa')`$. The weights are treated as in the paper. (Checked symbolically in 512 cases.)

*Lie series.* Let $`V_n=e^{2\tau_n}\partial_{y_n}[F]^{\tilde\nu}`$, $`g=[G]^\nu`$, $`L=\sum V_n\partial_{y_n}`$. By Lemma 6.1 and induction $`[\mathrm{ad}_F^rG]^\nu`$ is at most $`L^rg`$, coefficientwise in $`z`$. Let $`\dot y=V(y)`$, $`y(0)\in𝒴^{\delta'+\delta}`$.

1. We have $`V\ge0`$ and $`\sum V_n/R_n\le\chi`$. So $`y(t)\in𝒴^{\delta'+\delta/2}`$ for $`0\le t\le T`$, if $`\chi T\le\delta/2`$. There $`V`$ and $`g`$ are analytic, because $`\Lambda`$ is finite and the series converge at points with larger coordinates.
2. Taylor's formula for $`t\mapsto g(y(t))`$ has a nonnegative remainder, because $`L^mg`$ has nonnegative coefficients. So every partial sum of $`\sum_r\frac{T^r}{r!}(L^rg)(y(0))`$ is at most $`g(y(T))`$.
3. Apply $`𝐃_i`$ with respect to $`y(0)`$. The vector $`w=𝐃_iy(t)`$ solves $`\dot w_n=\sum_m(\partial_mV_n)w_m`$, $`w(0)=R`$, with $`\partial_mV_n\ge0`$. So $`w\ge0`$, and the remainder stays nonnegative. Since $`𝐃_iV_n\le\frac{2\chi}\delta R_n`$ on $`𝒴^{\delta'+\delta/2}`$, comparison gives $`w_n\le e^{2\chi t/\delta}R_n`$.
4. Hence $`\sum_r\frac{T^r}{r!}𝐃_i[\mathrm{ad}_F^rG]^\nu\le e^{2\chi T/\delta}\|G\|_{i,\delta'}`$ on $`𝒴^{\delta'+\delta}`$.

For $`\chi\le\delta/(8e)`$ and $`T=1`$ this is at most $`(1+8\chi/\delta)\|G\|_{i,\delta'}`$, and the series converges for $`T\le4e`$. This confirms Lemma 6.2(b). As I saw afterwards, the public text has the same one-mode formula and the same flow, but Pringsheim's theorem in place of step 2. The paper iterates the bracket estimate. Both ways are correct.

### (B) Lemma 5.2(c), with the variable $`s=n^2`$

We have $`1/a_n=g(n^2)`$ with $`g(s)=\exp(2\lambda_0+2s^{\theta/2})`$. So $`\sum k_n/a_n`$ and $`k\cdot n^2`$ are the same linear functional, applied to $`g(s)`$ and to $`s`$. Let $`T=|k\cdot n^2|\ge X`$ and $`G=g(X^2)`$. On $`[X^2/4,X^2]`$ we have $`g'(s)=\theta s^{\theta/2-1}g(s)\le4\theta X^{\theta-2}G`$.

1. Legs with $`|n|^\theta\le\frac12X^\theta`$ contribute at most $`qe^{-X^\theta}G\le X^{\theta-2}TG`$, because $`q\le X+1`$ and $`X`$ is large.
2. If $`T\ge\frac12X^{2-\theta}`$, the other legs are at most three far ones, and they contribute at most $`3G\le6X^{\theta-2}TG`$.
3. If $`T<\frac12X^{2-\theta}`$, the far legs do not all have the same sign, since otherwise $`T\ge\frac12X^2`$.
   - Two far legs: $`|f_1^2-f_2^2|\le T+qQ^2\le2T`$.
   - Three far legs: (5.3) gives $`D_2\le2T/X<X^{1-\theta}`$. So $`g_2`$ is a small leg, $`g_2^2\le2D_2^2+2q^2Q^2\le\frac12T`$, and $`|g_1^2-g_3^2|\le2T`$.
   - In both cases the two squares lie in $`[X^2/4,X^2]`$, and the mean value theorem gives at most $`8\theta X^{\theta-2}TG`$.

Together $`|\sum k_n/a_n|\le7X^{\theta-2}TG`$, which is (5.4). For two large legs next to each other the mean value theorem gives a quotient close to $`\theta`$, and this is the worst case in my program.

### (C) Theorem 2 in another way

*Total variation without the upper bound of $`g`$.* $`Z_N\le1`$, and $`G_N\ge e^{-\delta'}`$ on $`\{\Pi_Nu\in A'_N,\ \|\Pi_Nu\|_{H^1}\le\delta_0\}`$, a set of measure at least $`1-2\delta'`$. So $`\int_Ag_N\,d\rho\ge e^{-\delta'}(\rho(A)-2\delta')\ge\rho(A)-3\delta'`$. In the limit $`\mu(A)\ge\rho(A)-3\delta'`$ for every Borel set $`A`$, and with the complement $`|\mu(A)-\rho(A)|\le3\delta/8`$.

*Part (b) for the largest possible set.* Let $`Y^*`$ be the set of all $`u\in C^\infty(𝕋)`$ with $`\|u\|_{H^1}\le2\delta_0`$ and $`\bigl||u_n(t)|^2-|u_n(0)|^2\bigr|\le\delta'a_n`$ for all $`n,t`$. It is a Borel set, since rational $`t`$ suffice. For a finite set $`S`$ of pairs $`(n,t)`$ let $`Y^*_S`$ be defined with these pairs only. If $`\|u\|_{H^1}\le2\delta_0`$ and $`u`$ violates one of these inequalities, then by Lemma 2.1(c) so does $`\Phi^N_t\Pi_Nu`$ for all large $`N`$, i.e. $`\Pi_Nu\notin A'_N`$. So the indicator function of $`Y^*_S`$ is at least the limsup of those of $`Y_N`$, and the reversed Fatou lemma gives $`\rho(Y^*_S)\ge1-2\delta'`$. Let $`S`$ increase to $`ℤ\timesℚ`$: $`\rho(Y^*)\ge1-\delta/4`$.

## 6. Literature, opened at the cited places

| Citation | Result |
|---|---|
| [Bo98] p. 15; [Bo02] Section 11; [Ku98] Section 2.1 | quotations correct, also the sign ± |
| [BGR] arXiv:2412.11845v2, Lemma 2.11 | correct, also the credit to Deng, Nahmod and Yue |
| [BP] arXiv:2610.26044v1, pp. 11, 12, Lemmas 6.4, 6.5, 6.7 | correct |
| [BFG] arXiv:1812.11414v1 | correct |
| [BCGP] arXiv:2412.02648v2, Theorem 2.3 | correct; the near constancy of the actions for all times is stated on p. 13, after Theorem 2.11 |
| [SY] arXiv:2011.13904v2, Remark 1.7; [Sy18] v2; [Sy19] v7 | correct |
| [I1] Main Theorem, Theorems 1, 2, 4, Section 1.4, Lemma 15.1 | the statements in Section 1.3 are correct |
| Liu–Xiang, arXiv:2307.12652v1, Theorem 2.1 | missing (F1) |

[Bo00], [Zh], [TV] and [KS04] were seen only through the sources which quote them, as the paper says. The same is true for Grébert–Kappeler in F2.

## 7. Attempts to refute Theorems 1 and 2

- **Conservation laws.** Mass, momentum and $`H`$ only show that $`\mu`$ is not ergodic, as the paper says.
- **Plane waves and two modes.** $`E`$ is constant on plane waves, and small ones are linearly stable on the circle, because $`j^2(j^2+2bA^2)>0`$ for integers $`j\ne0`$, also for $`b<0`$. Two modes $`m,n`$ generate the mode $`2n-m`$ with an action of the order $`a_n^2a_m\le e^{-4\lambda_0}a_{2n-m}`$, because $`|\cdot|^\theta`$ is subadditive. Both families have $`\rho`$-measure 0.
- **Exact six-wave resonance** $`k=2e_{-1}+e_2-2e_1-e_{-2}`$, $`k\cdot n^2=0`$. The divisor is $`-b\,k\cdot I`$ to first order, and it changes by $`-10bs`$ when $`I`$ moves to $`I+sk`$. In the reduced system with the one angle of $`k`$ the motion therefore stops at $`s\lesssim I^{3/2}`$ even for $`k\cdot I=0`$, and this is much less than $`a_n\approx I`$. A simulation agrees ($`N=3`$, $`f=y+y^2`$, actions of order $`\varepsilon^2`$, times up to $`12\varepsilon^{-3}`$, $`\varepsilon=0.14,\,0.1,\,0.07`$): the median of $`\sup|s|/\varepsilon^2`$ is 0.121, 0.092, 0.067 for $`k\cdot I=0`$, about proportional to $`\varepsilon`$, and 0.062, 0.033, 0.019 for $`k\cdot I\ne0`$, which decreases faster.
- **Small denominators of typical data.** The proof removes the zones where a divisor is below $`e^{-2.06\ell_i}`$. Their total probability is at most $`\varepsilon_2`$, and Theorem 2(b) says nothing about them. Terms with $`k\notin K_i`$ are not removed at the step $`i`$; they become small in the units of the next step. For given $`N,T`$ finitely many steps are enough.
- **Resonances with a large mode,** for instance $`e_{m^2-m}-e_{m^2-m+1}+e_m+e_{1-m}-2e_0`$. Either $`\langle n_1\rangle\le p_i`$, and the condition in (8.15) applies, or there are four far legs, and $`k\notin K_i`$. This agrees with Lemma 5.2(b).
- **Focusing $`f`$.** Only $`|b|`$ enters. For $`f=-y-y^2`$ and $`\lambda_0=0.5`$, where the data are not small, the simulation shows huge changes of $`E`$ (and is no longer accurate). At $`\lambda_0=2`$ the focusing and the defocusing nonlinearities give nearly the same medians.
- **$`f(y)=by`$.** Consistent with integrability and with the near constancy known there.
- **$`f(y)=cy^2`$, and the torus $`𝕋^2`$.** The proof stops where Section 13 (1), (3) says.
- **Liu–Xiang.** Their finite-time bound has the same form as Theorem 2(b); no conflict.

I found no contradiction.

## 8. Programs (evidence, not proof; folder `checks/second-paper-audit-1/`)

- `t_numbers.py`: all numerical inequalities of Appendix A in exact rationals; all true.
- `t_frozen.py`, `t_bkappa.py`: Lemma 3.1, exact. `t_bracket.py`, `t_bracket_formula.py`, `t_lie.py`: Lemmas 6.1, 6.2. `t_sec7_10.py`: Lemma 7.1 and (10.3) on random samples; no violation.
- `t_arith.py`: Lemma 5.2(b), (c) for $`\theta=1/100`$ with modes up to $`2^{20000}`$, and for larger $`\theta`$. No violation: $`|k\cdot n^2|\ge2X`$ in all samples, and the largest quotient in (c) is $`\theta`$ in every run, against 14 in the paper.
- `t_first_order_E.py`: at first order the variation of $`E`$ converges in $`N`$ with the cancellation. Without it, it grows by a constant per doubling of $`N`$, in agreement with the remark after (10.6).
- `t_resonance.py`: the six-wave resonance in Section 7. `t_sim*.py`: truncated flows with $`f=y`$, $`y+y^2`$, $`-y+y^2`$, $`-y-y^2`$.
  - $`f=y+y^2`$, $`\theta=1/2`$, $`\lambda_0=2`$, $`N=8,16,32,64`$, $`T=4`$: the median of $`\max_{n,t}|\Delta I_n|/a_n`$ is 0.039, 0.031, 0.022, 0.034 and that of $`\sup|\Delta E|`$ is 0.042, 0.041, 0.033, 0.046. There is no growth with $`N`$.
  - $`N=3`$, $`\theta=0.3`$, 64 random data, times up to $`10e^{3\lambda_0}`$, which is the time scale of the six-wave resonances. For $`f=y+y^2`$ and $`\lambda_0=1.5,\,2,\,2.5,\,3`$ the median of $`\max_{n,t}|\Delta I_n|/a_n`$ is 0.138, 0.049, 0.020, 0.008, and some action changes by more than $`a_n/4`$ for 15, 2, 1, 1 of the 64 data. In the non-integrable cases the medians still grow slowly with $`t`$, but they decrease fast with $`\lambda_0`$. This is consistent with Theorem 2(b).
  - For small $`\theta`$ the medians still grow with $`N`$ in the range $`N\le32`$: for $`\theta=0.1`$, $`\lambda_0=2`$, $`T=20`$ they are 0.053, 0.088, 0.153 for $`N=8,16,32`$. This is no contradiction, since for such $`n`$ the $`a_n`$ hardly decrease and the size of the data still grows with $`N`$. It shows why $`\lambda_0`$ has to be large depending on $`\theta`$.
  - For $`\theta=1/100`$ no such test is possible.

## 9. Readability

An expert can read the paper from beginning to end without the public notes. Section 1.2, the explanation of the norm in Section 6.1 and the sentence at the end of Section 4 (line 412) say why the exponents fit. "The delicate points" in Section 13 and the table in Appendix A are unusual, but useful for checking. I found no wrong or superfluous passage. The hardest place for a first reader is the definition of the units in Section 4 (F10).

## 10. Limits of this audit

It was made by an AI agent; no human has checked it, and nothing was verified formally. The line-by-line check of Sections 8–11 is the part of the second auditor. The $`\lambda_0`$ that the proof needs is astronomically large, so no simulation reaches the range of the theorems.

The file `README.md` in the folder of the programs says which program belongs to which part of this report.
