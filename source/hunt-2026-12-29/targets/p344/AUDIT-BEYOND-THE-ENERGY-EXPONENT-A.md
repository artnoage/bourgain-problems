*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version of `NOTE-BEYOND-THE-ENERGY-EXPONENT.md` (one file of 693 lines), Sections 1, 2, 3 and 5; line numbers refer to that file. The published version is divided into three files, and the numbers of the sections are the same. "Part B" is Sections 7 and 8 and once more 2.2 and 2.3 (`AUDIT-BEYOND-THE-ENERGY-EXPONENT-B.md`), "part C" is Sections 4 and 6 and the order of the constants (`AUDIT-BEYOND-THE-ENERGY-EXPONENT-C.md`). All findings (1 to 7) are carried out in the published version; for the letters of finding 7 (iv) one letter is changed, and a sentence in the last part of Section 1 names the others. sha256 of the original report: ed98ecd499c5ca657dd04b99a098c61f33b0f8f62ea6f5fae70042926db9359f.*

# Audit A of `NOTE-BEYOND-THE-ENERGY-EXPONENT.md`: Sections 1, 2, 3 and 5

**Object.** `NOTE-BEYOND-THE-ENERGY-EXPONENT.md` in the version that was audited, 108736 bytes, sha256 `fb70f96a95a70913e7ab37876f137ca3f30d1c3a4e736cd5666323499df49e1e`. [N] is `SECOND-PROOF-ALL-DIMENSIONS.md` in the version before its own audits, sha256 `79b8388501a432e5447449f42267b692971a96ed89801d9c9459791aff41ac32`. I checked both hashes. Line numbers refer to the audited file unless [N] is named. I did not look for other reports. Audit of 31 December 2026.

## 1. Verdict

**Part A as a whole: VALID WITH MINOR FIXES.**

* **No gap.** I derived the formulas of Sections 2, 3 and 5 again and found no gap. There are seven findings: a constant whose place in the order of choice is not stated, a missing hypothesis that holds wherever the statement is used, a quotation of [N] in its uncorrected form, and wording. All repairs are complete, and no result changes.
* **Theorem 2** follows from Theorem 4.1, [N] and Section 2. Theorem 4.1 also needs Sections 4, 6 and 7, whose verdict belongs to parts B and C. So Theorem 2 depends on their verdicts and on [N].
* **Second derivation.** Section 5 of this report proves Lemma 5.2 without the heat flow. This proof can replace the one in the text. Then Case 2 of Proposition 3.3 is not needed for Theorem 2. Section 6 derives the absorption in Case 1 a second time, as one pointwise inequality.

| Statement | Lines | Verdict | Finding |
|---|---|---|---|
| Section 1: exponents, comparison with Bourgain–Demeter, overview | 10–28 | VALID WITH MINOR FIXES | 6, 7 (v) |
| **Theorem 2**, as a consequence of Theorem 4.1, [N] and Section 2 (proof in 2.4) | 13–14, 85–92 | VALID | |
| Lemma 2.1; "(H) replaces (2.3) of [N]" | 36–48 | VALID | |
| Proposition 2.2 | 54–66 | VALID WITH MINOR FIXES | 5 |
| (2.1), Proposition 2.3 | 70–83 | VALID | 7 (iii) |
| 3.1 with (3.1)–(3.5) | 99–124 | VALID | 7 (ii) |
| Proposition 3.1 | 128–149 | VALID WITH MINOR FIXES | 1, 2 |
| Lemma 3.2 | 153–168 | VALID WITH MINOR FIXES | 3 |
| **Proposition 3.3**, Cases 1 and 2 | 170–199 | VALID WITH MINOR FIXES | 1 |
| (3.12), Lemma 3.4, (3.13) | 201–215 | VALID | |
| Windows, (5.2) | 353–355 | VALID WITH MINOR FIXES | 4 |
| **Lemma 5.2** | 361–389 | VALID | 7 (i) |
| Proposition 5.1 | 346–347, 391–401 | VALID | |
| **Part A as a whole** | | **VALID WITH MINOR FIXES** | |

## 2. Findings

"Minor": a hypothesis or a dependence is missing in the text. "Cosmetic": wording or notation.

**Finding 1 (minor; repair complete): when is $`c_\zeta`$ fixed?**
*Place:* Section 3.4 (lines 172 and 188) and the list of parameters in 4.1 (line 235).
*What is wrong:* Proposition 3.1 holds for every $`0<c_\zeta\le\bar c`$ with a constant $`C`$ that depends on $`c_\zeta`$. Proposition 3.3 uses $`t_b=c_\zeta T_b`$, but neither 3.4 nor 4.1 says that $`c_\zeta`$ is fixed, or when. It is made smaller later at three places: in Lemma 5.2 for the open directions (line 379; depending on $`n,b,ℒ`$), in Lemma 6.5 (lines 495, 500; depending on $`\delta`$), and in Proposition 7.3 (line 648; $`c_\zeta\le c_{ℒ}^2`$). Only Section 8 (line 676) lists it, correctly after $`\delta`$.
*Corrected text.* In the proof of Proposition 3.3, after the choice of $`H_a`$: "Fix $`c_\zeta\in(0,\bar c]`$. It may be chosen smaller later (Lemma 5.2, Lemma 6.5, Proposition 7.3). The constants $`C`$ and $`\alpha_0`$ depend on it; $`H_a,\zeta`$ and $`C_5`$ do not." In 4.1, after "then $`\delta`$": "then $`c_\zeta\le\bar c`$, small depending on $`n,b,\delta`$ and $`ℒ`$".
*Why this suffices:* $`H_a,\zeta,ℒ,G_0,N_1,H,L,\mu,\delta,\bar c`$ are chosen without $`c_\zeta`$, and $`\alpha_0`$ is chosen last. There is no circle.

**Finding 2 (cosmetic): dependence of the list $`ℒ`$.**
*Place:* Proposition 3.1 (line 128).
*What is wrong:* the statement lets $`ℒ`$ depend on $`H_a,H`$. In 4.1 and in Section 8, $`ℒ`$ is chosen before $`N_1,H`$.
*Corrected text:* "… a finite list $`ℒ`$, depending on $`n,N,w,q,\zeta`$ only; $`\mu_1`$ depends also on $`L`$, and $`\bar c`$ also on $`L,H_a,H`$."
*Why this is true:* by part (a) of the proof the weight $`h_B`$ and the scaling $`𝖫`$ do not change $`C_0=C_0(n)`$. Everything that depends on $`H_a`$ and $`L`$ goes into $`w_0=C_Lr_b`$ and into $`L\mu`$. So $`ℒ`$ is the list of [N, Corollary 4.8] for $`C_0(n)`$ and $`\zeta`$.

**Finding 3 (cosmetic): $`\varepsilon_w(n)`$ is not specified.**
*Place:* Lemma 3.2 (line 153), Case 1 (line 180), (7.6) (line 617).
*What is needed:* $`\varepsilon_w<\frac1{n-1}`$, so that $`q_1=q_0(1-\varepsilon_w)>1`$ in [N, (4.4)]; $`\varepsilon_w<\frac2n`$, so that $`\varepsilon_b<1`$; $`\varepsilon_w\le\frac{n+2}{n^2}`$, so that $`w'\ge\frac1{2n}`$.
*Corrected text:* "with $`\varepsilon_w(n)=\frac1{2(n-1)}`$". This number satisfies all three conditions.

**Finding 4 (minor; repair complete): missing hypothesis for the windows.**
*Place:* 5.1, "Windows" (line 353).
*What is wrong:* [N, Lemma 2.5(b)] assumes $`|g|,|g'|\le1`$. The text applies it to every $`f`$ with spectrum in $`\{|w^\omega|\le Cr^2\}`$. Without a bound for $`g`$ the radius $`Cr`$ of the ball becomes $`C(1+\sup|g|)r`$.
*Corrected text:* "Let $`f`$ be a function whose component $`f^\omega`$ has its spectrum in $`\{|w^\omega|\le Cr^2,\ |g^\omega|\le1\}`$".
*Why this suffices:* $`|g|\le\kappa`$ on the spectra of $`G_i`$ and $`U(G_i)`$ by (W1), and $`|g|\le2\kappa`$ on the spectrum of $`G^\flat`$ (line 485). (5.2) is used for no other functions (lines 371, 436, 452, 491).

**Finding 5 (minor; repair complete; it concerns the version of [N] before its audits): two constants in Proposition 2.2.**
*Place:* lines 61 and 63.
*What is wrong:* the proof quotes $`H_*(\zeta)`$ of [N, Lemma 4.5] and $`\mu_0`$ of [N, Lemma 4.1]. In the published version of [N] both are corrected: the lemma has $`H_*(\zeta,𝖢)`$, where $`𝖢`$ is the constant in (4.8), and $`\mu_0`$ is the minimum of the thresholds of Lemma 4.1 and of Lemma 3.3.
*Corrected text:* line 61: "$`\mu_0`$ (the minimum of the thresholds of Lemma 4.1 and of Lemma 3.3), $`c_1',c_2,\eta,C_3`$ depend on …"; line 63: "… so $`C_*`$ and $`H_*(\zeta,𝖢)`$ are uniform, where $`𝖢`$ is the constant of (4.8) in part (a) of the proof of Proposition 4.7".
*Why this suffices:* $`𝖢`$ is uniform in $`q\in I_n`$ by the bullet on Lemma 4.3. The threshold of Lemma 3.3 depends on $`a_0=1`$, $`C_0`$, $`N`$, $`n`$ and the constants of [N, (4.6)] only. The other corrections in the published version do not matter for part A.

**Finding 6 (wording): a reversed sentence in the overview.**
*Place:* line 20.
*What is wrong:* "This gives lower bounds for the density of the level set at the scale $`\sqrt{T_b}`$". (3.11) bounds the exponent $`𝖼^b`$ from below, that is, the density $`\alpha^{-𝖼^b}`$ from above. The sentence is not used in a proof.
*Corrected text:* "This gives upper bounds for the density of the level set at the scale $`\sqrt{T_b}`$ (lower bounds for the exponent $`𝖼`$)".

**Finding 7 (cosmetic).**

* (i) *Line 369.* $`\tilde G`$ has mass $`\le C`$, but "light" and [N, Proposition 5.1] are stated for $`m\le1`$. Divide $`\tilde G`$ by a constant.
* (ii) *Line 122.* (3.4) uses [N, (3.1)] with the exponent $`n+2G_0+1`$, which may be smaller than the $`n+10`$ required in [N, 3.1]. The proof of (3.1) needs only an exponent $`>n`$. Say so.
* (iii) *Lines 80–81.* The proof of Proposition 2.3 needs $`c_A<1`$. This is true ($`c_A=\eta^4`$), but Theorem 4.1 says only $`c_A>0`$. Write $`c_A\in(0,1)`$.
* (iv) *Notation used twice:* $`C_6`$ (lines 197 and 346), $`C_\zeta`$ of [N] beside $`c_\zeta`$, $`q`$ as an exponent and as a window in 6.2, $`\lambda`$ as a tolerance beside $`\lambda_m`$.
* (v) *Line 16.* "They ask whether it is true" is an acceptable paraphrase, but the exact words are better. Bourgain and Demeter, arXiv:1403.5335v3 (26 July 2015), page 2: "It is reasonable to hope that in the subcritical regime (3) one may be able to replace $`\delta^{-\epsilon}`$ by a constant $`C_{p,n}`$ independent of $`\delta`$. This is indeed known when $`n=2`$ and $`p\le4`$, but seems to be in general an extremely difficult question."

## 3. Line-by-line check

The letters (a) to (i) number groups of questions.

### Section 1

$`\frac{2(n+1)}{n-1}-\frac{2(n-1)}{n-2}=\frac{2(n-3)}{(n-1)(n-2)}`$: zero for $`n=3`$, positive for $`n\ge4`$; for $`n=4`$ the two exponents are $`\frac{10}3`$ and 3. The condition $`(n-2)\frac{p/2}{n-1}<1`$ is $`p<\frac{2(n-1)}{n-2}`$. $`\varepsilon_n`$ depends on $`n`$ only, because $`b_1,\dots,b_{n-1}`$ do.

### (a) Lemma 2.1 and "(H) replaces (2.3)"

* *Change of variables.* $`T`$ in (W4) is common to all caps of a wave. The functions $`e(\zeta^\omega\cdot y)f_c^\omega(T^Ty)`$ have spectrum in $`\theta(c)`$ and the same absolute values. Both sides get the same Jacobian.
* *Cut-off.* The spectrum of $`\varphi(\epsilon x)f_c^\gamma`$ lies in $`\theta(c)+O(\epsilon)`$, which is contained in the cap with $`2L,2A_0`$ for $`\epsilon\le\epsilon(\rho,L,A_0)`$. The product is a Schwartz function, because all derivatives of $`f_c^\gamma`$ are bounded. For $`\epsilon\to0`$ use Fatou on the left and dominated convergence on the right ($`f_c^\gamma\in L^2\cap L^\infty`$). The constant does not depend on $`\epsilon`$.
* *Gaussian variables.* $`𝐄|\sum\gamma_\nu a_\nu|^{2q'}=\Gamma(q'+1)(\sum|a_\nu|^2)^{q'}`$. The left side converges monotonically for $`N\to\infty`$. On the right apply Minkowski's inequality in $`L^{q'}`$ of the probability space to the numbers $`\|f_c^\gamma\|_{2q'}^2`$.
* $`K'`$ is independent of $`\Lambda`$ and $`\rho`$: $`\Lambda\rho`$-separated sets are $`\rho`$-separated because $`\Lambda\ge1`$, and Theorem 1 of [N] is uniform in $`\rho`$. Its exponent $`2q'\in(2,2q_0)`$ is in the allowed range.
* *Section 5 of [N].* I went through it line by line. The exponent enters in (5.2) (from (2.3), now from (H), applied to the wave $`U_h^\sharp`$); in Lemma 5.4 ($`1<q<2`$, for the two integrals in $`v`$); in (5.7) ($`q<2`$ for $`a_A^{q-2}\le|U_h^\sharp|^{2(q-2)}`$, then Hölder and (5.2)); in (5.8) (Hölder with dual exponents); and in the summation over the layers ($`q>1`$). Lemmas 5.2 and 5.3 contain no exponent. So the sentence in line 48 is right.

### (b) Proposition 2.2

*Range.* My own list of the places where [N, Section 6] uses the range of $`q`$: Section 4 and Lemma 3.1 need $`(r-1)\frac qr<1`$ and $`1<q\le2`$; (a)–(c) in 6.2 need $`1<q<2`$ through Section 5; the discarded and exceptional parts in 6.3 need $`p>2`$ and $`\frac p{r+1}\le2`$; part 3 of 6.4 needs $`\frac{r-1}{r+1}q\le1`$; 6.5 uses nothing. The list in the text is complete. For $`r\le n-2`$ and $`q\le q_n^+<\min(2,\frac{n-2}{n-3})`$ we have $`(r-1)\frac qr\le\frac{n-3}{n-2}q_n^+<1`$ and $`\frac{r-1}{r+1}q\le\frac{n-2}{n-1}<1`$.

*Uniformity.* The constants of [N, Section 4] depend on bounds for $`w`$, $`1-(r-1)w`$, $`q-1`$, and on $`C_0,\zeta`$. All are uniform on $`I_n`$. In Proposition 4.7 the exponent may vary along the contradicting sequence: the proof uses (4.8), (4.11), (4.12) with uniform constants, Lemma 4.2(a), which does not contain $`w`$, and Lemma 4.5 with uniform $`C_*,H_*`$. $`b_{r+1}`$ depends on $`n,b_r`$ and the constants in [N, (6.2)] only. So $`b_2,\dots,b_{n-1}`$ do not depend on $`q`$, and the choice of $`\varepsilon_n`$ is not circular.

### (c) Proposition 2.3 and 2.4

* *Three regions.* If $`a_+\le A'`$, the product is $`\le A'^{\,p-2}\sum|F_m|^2`$; this settles small heights. If $`a_+>A'`$ and $`a_-\le a_+^{1-c_A}`$, the factor $`A'^{-pc_A/(n-1)}`$ in front of $`K`$ is small. In the third region (2.1) is applied with $`\alpha=2^\nu A'\ge\alpha_0`$, and $`\sum_\nu(2^\nu A')^{p-2q_0-c_A}`$ converges exactly because $`p<2q_0+c_A`$.
* *Order of choice.* $`n\to b_1,\dots,b_{n-1}\to c_A,𝒬\to\varepsilon_n\to p,L,A_0\to`$ tolerances of the ranks $`n-1,\dots,1\to\Lambda\to K'\to\alpha_0\to\tau`$'s and $`A'`$. The tolerances in Theorem 4.1 do not depend on $`K'`$, and $`K'`$ does not depend on $`\Lambda`$.
* *Absorption.* $`K(\rho)\le(\max\#\Theta)^q<\infty`$ by Cauchy–Schwarz, so $`K\le C+\frac12K`$ gives $`K\le2C`$. If $`\Lambda\rho>1`$, then $`\#\Theta\le C`$.
* *Interpolation.* The proof of [N, Lemma 2.1] needs only $`\sup_\rho K_{n,p_0,2L,2A_0}(\rho)<\infty`$ for one $`p_0>p`$, and the trivial bound for $`p=2`$.

### (d) Section 3.1

* (3.1) is $`1+a'^2\le2(1+a^2)(1+|a-a'|)^2`$ to the power $`N_1`$.
* $`𝗄_t\ge L^{-N}p_t`$ because $`|𝖫^{-1}x|\le|x|`$. The Fourier transform of $`M^{𝖫}`$ is $`\hat M(𝖫\zeta)`$.
* (3.2) for $`|U(G;\mu)|^2`$: [N, Lemma 3.4] has $`s^2J`$, and $`s^2\le s\le r_b`$.
* (3.4): [N, (3.1)] gives the weights $`2^{-(2G_0+1)i}`$, and (4.8) gives the growth $`C_\zeta2^{2G_0i}`$ from $`t`$ to $`4^it`$. The sum is $`\sum2^{-i}`$.
* (3.5): $`R\ge r_b`$ and $`(1+R|z|)^{2N_1}W_R(z)\le R^n(1+R|z|)^{-n-2G_0-1}`$, because $`H-2N_1\ge2N_1+4n+4G_0+10`$.

### (e) Proposition 3.1

* (a) In the coordinates $`y`$, $`\partial_{y_m}(u_mh_B)=L\mu\sum_\ell\partial_{y_\ell}(c_\ell H_\ell h_B)+Lr_bJ'`$ with $`c_\ell\in\{1,L^{-1}\}`$. So (4.1) of [N] holds with $`L\mu`$, $`C_0`$ and $`w_0=C_Lr_b`$, and $`w_0^2H_1t_b=C_L^2H_1c_\zeta\le1`$.
* (b) $`𝒮(t')<\infty`$ by [N, (4.4)]. The factor $`2\zeta`$ comes from adding the bounds for the supremum and for $`ℰ_B(t')`$.
* (c) $`(r_b/R)^2=t/T_b`$ and $`\int_{t'}^{t_b}\frac t{T_b}\frac{dt}t\le c_\zeta`$. $`C_2,C_3`$ contain $`C_\zeta,L,N_1`$ and the list, but not $`c_\zeta`$. So $`c_\zeta`$ can be chosen after them.
* (d) After $`k_1+1`$ steps $`𝒮(t_a)\le X\sum_i(4\zeta)^i+(4\zeta)^{k_1+1}ℰ_B(T_a/4)`$, and $`4\zeta\le\frac12`$. The number of scales between $`T_a`$ and $`T_b`$ does not enter.
* (e) (3.6): the exponents are $`-2N_1+H_a=-H_a-4n`$. The factor from $`𝗄_{t_b}\le C(1+r_b|z|)^{-2N_1}w_{r_b}`$ depends on $`c_\zeta`$. This is harmless, because it goes into $`\alpha_0`$ only.

### (f) Lemma 3.2

* *Exponents.* $`𝗉_m=\frac{\varepsilon_w}2`$ for $`m\ne j`$ and $`𝗉_j=\frac{\varepsilon_w}2+1-\frac{n\varepsilon_w}2`$. All are positive for $`\varepsilon_w<\frac2n`$, and their sum is $`1-\varepsilon_a`$.
* *Consistency.* $`\Phi_B`$ has total weight $`q_1>1`$ and is subcaloric only up to the set $`ℬ`$. $`\Phi_B^{(j)}`$ has total weight $`1-\varepsilon_a<1`$ and is subcaloric everywhere: $`\sum𝗉_m|X_m|^2-|\sum𝗉_mX_m|^2\ge\varepsilon_a\sum𝗉_m|X_m|^2`$.
* *Cancellation.* $`(1-\varepsilon_a)\frac{\varepsilon_b}{n-1}=\frac{\varepsilon_w}2`$, $`(1-\varepsilon_a)(1-\varepsilon_b)=1-\frac{n\varepsilon_w}2`$ and $`(n-2)w'=1-\varepsilon_w-\frac{(n-2)\varepsilon_w}2=1-\frac{n\varepsilon_w}2`$. The difference is exactly 0.
* *Integrability.* $`\Phi_B^{(j)}\le Ch_B^{1/2}`$ for fixed $`t`$ and fixed functions, and $`H_a(1-\varepsilon_a)>n`$ in (3.6).
* (b) needs no upper bound for the $`f_{m,B}`$. The constant $`1/w'`$ in the exponent cannot be improved (test 1).

### (g) Proposition 3.3

* *Lower bound at $`t_a`$.* The terms $`k\ge k_1`$ are $`\le C\alpha^{-10+3}`$, the left side is $`\ge c\alpha^{-1}`$. For $`k<k_1`$, (H1) costs $`2^{n(k_1-1-k)}`$, in total $`C2^{nk_1}\le C\alpha^{n\eta}`$. (H2) is used from the time $`\frac{t_a}4`$ to the time $`\frac{t_a}2`$ with a shift $`<\sqrt{T_a}`$.
* *Scale in (3.8).* The balls have the radius $`\sqrt{T_a}`$, and the first part of (3.8) is used at exactly this scale. The lower bound for $`f_{m,B}`$ at the later time $`t_a`$ holds on these balls. So the difference between $`t_a`$ and $`T_a`$ costs only $`\alpha^{C\eta}`$.
* *Upper bound.* Case 1: $`\sum_B|B|\le C\alpha^{𝖼^b}|𝒰|`$ by the second part of (3.8) at $`x_B\in𝒰'`$. Case 2: $`\chi_B\le(\lambda_m^{-1}w_{r_b}*u_m(x_B))^q`$, because the ratio is $`\le1`$ and $`q<2=q_1`$.
* *The last term.* $`4^{k_1}\ge\alpha^\eta`$ gives $`(4\zeta)^{k_1}\le\alpha^{-\eta\log_4(1/4\zeta)}`$. $`\zeta`$ depends on $`\eta`$ and $`n`$ only. $`𝖠\ge\alpha^{-9-O(n\eta)}|𝒰'|`$.
* *Case 2 with $`x^b<x^a`$.* Then $`\Theta_0<1`$. [N, Section 4] is uniform in $`\Theta_0>0`$, and $`G(z)\ge\frac z2`$ for $`z\le\Theta_0`$ holds for every $`\Theta_0`$. (3.11) stays true, but gives little.
* $`C_5`$ collects exponents only, so it depends on $`n`$ only and not on $`\varepsilon_w`$. Constants are absorbed by $`\alpha_0`$.

### (h) Lemma 3.4 and (3.13)

$`j(t,x,B)`$ is the first index at which one of finitely many measurable functions is minimal, so it is measurable. For $`\gamma_j=q'`$, (3.5) gives $`(\lambda_jf_{j,B})^{q'-2}h_B^2\le Ch_B^{q'}(W_R*u_j)^{q'-2}`$; the exponent $`q'-2`$ is negative, and the direction of the inequality is right. The sum over $`B`$ uses $`\sum_Bh_B\le C`$ and $`h_B\le1`$. In (3.13) a class may depend on $`B`$, because the sum over $`B`$ stays inside the integral.

### (i) Section 5

* *(5.2)* is right with finding 4. For fixed $`\omega`$ and $`𝖺`$ only $`C`$ windows matter, and the multipliers are of the form needed in [N, Lemma 2.2(c)].
* *Pigeonhole.* At most $`d_0`$ numbers $`𝖬_D(r_a)`$ lie in $`d_0+1`$ disjoint intervals, so one interval is free. For open $`D`$ the hypothesis for the level $`K_\nu=K`$ gives $`𝖬_D(r_b)<K`$.
* *Cells and $`\tilde G`$.* $`N_{𝔷}\le\alpha^{d_0(K+\eta)}`$. For each cap only $`C`$ points $`h`$, hence $`C`$ cells, matter. So the mass and the energy stay bounded, and the masses of the caps are $`\le C\|f_\theta\|_*^2`$, which keeps the light condition. $`U`$ commutes with the multipliers $`𝖺_{𝔷}(g(D))`$.
* *(5.3).* First part: Cauchy–Schwarz over the cells. Second part: products $`U_h^\omega\overline{U_{h'}^\omega}`$ with $`|h-h'|\ge C''r_b`$ have no frequency in the support of $`\hat J_{T_b}`$.
* *Hypotheses of Proposition 3.3.* $`|𝒰'\setminus𝒰''|\le C\alpha^{-3q'+2q_0+O(\eta)}|𝒰'|`$ and $`3q'>2q_0`$. $`E\le\alpha^{2q'+\eta}|𝒰''|`$, because $`2q_0-2q'=2\eta^4`$. $`-O(\eta)\le x^a\le1.3`$, and $`-O(\eta)\le x^b\le10`$ by definition.
* *(5.4).* $`|𝐯-e_i|^2=|𝐯|^2-1\le(1-\frac1n)|𝐯|^2`$, because $`1\le|𝐯|^2\le n`$ and $`C_i=1`$. So $`D^\iota\cdot BD^\iota\ge b/n`$.
* *Open directions.* A frequency $`RD`$, $`D\in𝒟_\iota`$, of one component would give $`Cr_b\ge|D'\cdot(g-g')|=R|D'\cdot BD|\ge cR`$. This is false for $`R\ge c_\zeta^{-1/2}r_b`$ if $`c_\zeta`$ is small. So $`(M_\iota)_R*\tilde u=0`$.
* *Closed directions.* By (4.2a), $`\tilde G`$ is $`(𝒟_\iota,C\alpha^{-K^+})`$-light at the scale $`r_a`$. [N, Proposition 5.1] with (H) gives $`\alpha^{-(q'-1)K^++O(\eta)}E`$.
* *Exponents.* (3.10) is equivalent to $`q'x^a-𝖼(r_a)+2(q_0-q')\le(q'-1)K^+-O(\eta)`$. The left side is $`\le C_6c_3+2d_0K+O(\eta)`$. So $`A_6\ge n(2d_0+C_6+1)`$ is enough.
* *Conclusion.* $`(2-q')x^b\le2x^a-𝖼(r_a)+O(\eta)`$. With $`2-q'\ge\frac12`$, $`x^b\le\frac{𝖼(r_a)}{q'}+C_7'c_3<10`$, so $`x^b=𝗑_i(r_b)`$.
* *5.2.* $`\rho_{k+1}<\rho_k`$ by (5.5), so $`\bar\rho_{k+1}\le\rho_k`$. If $`(D,\nu)`$ satisfies (5.6) for $`k`$, then for $`k'>k`$ we have $`\rho_{k'}\le\rho_{k+1}<\bar\rho_{k+1}`$ and $`𝖬_D(\rho_{k'})\ge𝖬_D(\bar\rho_{k+1})\ge K_\nu`$ by (4.6), so (5.6) fails for $`k'`$. Hence $`P_0-1\le d_0(d_0+2)`$, against $`P_0-1=2d_0(d_0+2)+1`$.
* $`d_0`$ is the size of a $`\frac12\kappa_1`$-net, and $`\kappa_1`$ is chosen from (5.4) depending on $`n,b`$ only. So it does not depend on $`c_3`$ or $`\eta`$. The order $`d_0\to P_0,A_6\to C_7\to c_3\to\eta`$ is respected.

## 4. Attempts to break the statements

Let $`R=\alpha^{-\ell}`$, $`r_a=\alpha^{-\ell_a}`$, $`r_b=\alpha^{-\ell_b}`$. *$`k`$-dimensional focusing* means: $`\alpha^2`$ caps with equal coefficients, whose labels fill a $`k`$-dimensional plane, all in phase at one point. For $`0\le\ell\le\frac2k`$ one gets $`𝗑=k\ell`$, $`𝖼=(k+1)\ell`$, $`𝖬_D=\ell`$ (or 0 if $`D`$ is orthogonal to the plane) and $`E=\alpha^e|𝒰|`$ with $`e=\frac{2(k+2)}k`$.

| Example | Result |
|---|---|
| All caps focused at one point, $`k=n-1`$ | $`e-2q_0=\frac{2(n-3)}{(n-1)(n-2)}>0`$. In (3.10), in Case 1 with the exponents of 6.6 and in Case 2, all other terms cancel exactly, and (3.10) fails by exactly $`e-2q_0`$. The conclusion (3.11) is false in Case 1, and in Case 2 for $`\ell_b>\frac{(n-2)^2}{(n-1)(n-3)}\ell_a`$. So the events must be large here, and the text does not claim more than is true. |
| Caps in one hyperplane slab, $`k=n-2`$ | There are no events in the direction orthogonal to the plane, and (3.11), Case 1, holds with equality for $`\varepsilon_w\to0`$. Moreover $`𝖼=q_0𝗑`$ at all scales, so (5.1) holds. This does not contradict Proposition 5.1, because $`e-2q_0=\frac2{n-2}`$ violates (4.5a). |
| $`k\le n-2`$ in general | (3.11), Case 1, says $`(k+1)(n-2)\ge(n-1)k`$, that is $`k\le n-2`$. True. |
| One cap | $`\lvert F\rvert\le1`$ and $`𝗑=2`$ at all scales. The level sets are empty for large $`\alpha`$. |
| Caps in one slab of width $`r_b`$ | The direction is open, and there are no events for $`R\ge c_\zeta^{-1/2}r_b`$, as claimed. |
| $`u_m=\alpha^21_{\{\lvert x_j\rvert\le1,\ j\in𝖭\setminus\{m\}\}}`$ (smoothed, cut off at a much larger scale) | No events. Equality in (3.11), Case 1, for $`w=\frac1{n-2}`$. So the coefficient in (3.11) is the right one. |
| Products of functions of one variable, $`u_m`$ independent of $`x_m`$ | $`\int\Phi`$ factorises. The factors for $`x_k`$, $`k\in𝖭`$, have total weight $`1-\varepsilon_w<1`$ and do not decrease in time. The factor for the direction of $`V`$ has total weight $`q_1>1`$; its decrease is paid for by the events. |
| Multi-scale arithmetic sets of labels | All inequalities of Lemma 4.3(a), Section 5 and the flow hold (Section 8, test 3). |

## 5. Second derivation: Lemma 5.2 without the heat flow

I consider Lemma 5.2 the most critical step of part A: the contradiction in both ranks comes from it, and it uses the flow with a number $`\Theta_0`$ that depends on $`\alpha`$.

*Used:* (4.2a), (4.2b), (4.5a), (4.5c), (4.5d), Lemma 4.3(a), (5.1), (5.3), (5.4) of the text; (2.2), Lemma 2.2 and Proposition 5.1 of [N], the last one with $`q',K'`$; the Littlewood–Paley inequality and the Fefferman–Stein inequality in $`L^{q'}`$, $`1<q'<2`$. *Not used:* Section 3 of the text, Section 4 of [N], and the numbers $`c_\zeta,L,\zeta,\Theta_0`$.

**Claim.** In the situation of Lemma 5.2 let $`K`$, $`K^+=A_6K`$ and the open and closed directions be as in the text, and let $`\kappa\le c(n,b)`$; this is allowed, since 4.1 takes $`\kappa\le c_1\mu`$ with a small $`c_1(n,b)`$. Then
```math
𝗑_i(r_b)\le𝗑_i(r_a)+d_0K+O(\eta).\qquad(D1)
```

This proves the lemma, because Lemma 4.3(a) and (5.1) give
```math
𝖼(r_b)\le q'𝗑_i(r_b)+O(\eta)\le q'𝗑_i(r_a)+2d_0K+O(\eta)\le𝖼(r_a)+C_6c_3+2d_0K_{d_0}+O(\eta).
```

*Proof.* If $`T_b<\alpha^{2\eta}T_a`$, (D1) is clear, as in the text. So let $`T_b\ge\alpha^{2\eta}T_a`$. Let $`\tilde G`$ and $`v=\tilde u=|U(\tilde G)|^2`$ be as in the text (cells at the scale $`r_b`$), and let $`x^a=𝗑_i(r_a)+d_0K+C\eta`$. By (5.3) and (4.5d), on $`𝒰'`$
```math
w_{r_a}*v\ge c\,\alpha^{2-x^a},\qquad w_{r_b}*v\le C\alpha^{2-𝗑_i(r_b)}.\qquad(D2)
```
By (H), $`\int v^{q'}\le CE`$. Suppose that $`𝗑_i(r_b)>x^a+\eta`$.

*Frequencies.* A frequency of $`v`$ is $`\zeta=z-z'`$ with $`z,z'`$ in the spectrum of the same component of one function $`𝖺_{𝔷}(g(D))U(G_i)`$. As $`C_i=1`$, (2.2) of [N] gives $`\zeta_i=-(g+g')\cdot\zeta+w-w'`$. With $`|g|\le\kappa`$, $`|w|\le s^2`$ and $`s\le\kappa`$ this gives
```math
|\zeta_i|\le2\kappa|\zeta|+2s^2\le4\kappa|\zeta|\qquad\text{if }|\zeta|\ge s.\qquad(D3)
```
So all these frequencies have directions close to $`V=e_i^\perp`$. This is why the direction $`e_i`$ needs no flow.

*Pieces.* Let $`\psi\in C_c^\infty(\{\frac12<|\zeta|<2\})`$ with $`\sum_\nu\psi(2^{-\nu}\zeta)=1`$ for $`\zeta\ne0`$, and for a function $`f`$ let $`f_{(R)}`$ be the function with the Fourier transform $`\psi(\zeta/R)\hat f(\zeta)`$. Cover the compact set $`\{\frac12\le|\zeta|\le2,\ |\zeta_i|\le c\kappa_1|\zeta|\}`$ by finitely many small balls $`𝒟_\iota`$ with centres in it, and take $`M_\iota`$ with $`\hat M_\iota\in C_c^\infty(𝒟_\iota)`$ and $`\sum_\iota\hat M_\iota=\psi`$ on this set. The list depends on $`n,b`$ only. For small $`c`$ there are unit vectors $`D^\iota\in V`$ with $`|D/|D_V|-D^\iota|\le\frac12\kappa_1`$ for $`D\in𝒟_\iota`$, as in (3.12), so (5.4) holds. Since $`v\in L^1`$, $`\hat v`$ is a continuous function. By (D3), if $`4\kappa\le c\kappa_1`$, then $`v_{(R)}=\sum_\iota(M_\iota)_R*v`$ for $`R=2^\nu\ge2s`$. As in the text:

* if $`D_\iota`$ is open, then $`(M_\iota)_R*v=0`$ for $`R\ge\Lambda_0r_b`$ with $`\Lambda_0=\Lambda_0(n,b)\ge2`$;
* if $`D_\iota`$ is closed, then $`\tilde G`$ is $`(𝒟_\iota,C\alpha^{-K^+})`$-light at the scale $`Cr_a`$, and by [N, Proposition 5.1]
```math
\sum_{R=2^\nu,\ s\le R\le Cr_a}\int(W_R*v)^{q'-2}|(M_\iota)_R*v|^2dx\le\alpha^{-(q'-1)K^++O(\eta)}E.\qquad(D4)
```

*The function $`h`$.* Let $`J_{T_a}\approx w_{r_a}`$ be the function of [N, 3.1] with the exponent $`H_a`$, whose spectrum lies in $`|\zeta|\le Cr_a`$. Let $`\Psi`$ be a Schwartz function with $`\hat\Psi=1`$ on the unit ball and $`\hat\Psi=0`$ for $`|\zeta|\ge2`$. Let $`R_0=2\Lambda_0r_b`$, $`\Psi_{R_0}(y)=R_0^n\Psi(R_0y)`$ and
```math
h=J_{T_a}*v-\Psi_{R_0}*J_{T_a}*v .
```
Its spectrum lies in $`R_0\le|\zeta|\le Cr_a`$. Let $`x\in𝒰'`$ and $`|x'-x|\le1/r_a`$. Then $`J_{T_a}*v(x')\ge c\,\alpha^{2-x^a}`$. As $`R_0\le r_a`$ for large $`\alpha`$ and $`|x'-x|\le1/r_b`$,
```math
|\Psi_{R_0}*J_{T_a}*v|(x')\le Cw_{R_0}*v(x')\le Cw_{r_b}*v(x)\le C\alpha^{2-𝗑_i(r_b)}\le C\alpha^{-\eta}\alpha^{2-x^a}.
```
So $`|h|\ge c\,\alpha^{2-x^a}`$ on the $`\frac1{r_a}`$-neighbourhood of $`𝒰'`$. By (4.5c) its measure is $`\ge c\,\alpha^{𝖼(r_a)}|𝒰'|`$. Hence
```math
\alpha^{q'(2-x^a)+𝖼(r_a)}|𝒰'|\le C\int|h|^{q'}.\qquad(D5)
```

*Upper bound.* $`h_{(R)}=J_{T_a}*v_{(R)}-\Psi_{R_0}*J_{T_a}*v_{(R)}`$, so $`|h_{(R)}|\le Cℳ(v_{(R)})`$. By the Littlewood–Paley and the Fefferman–Stein inequality
```math
\int|h|^{q'}\le C\int\Big(\sum_{R_0/2\le R\le Cr_a}|v_{(R)}|^2\Big)^{q'/2}.
```
In this range $`R\ge\Lambda_0r_b\ge2s`$, so only the closed pieces are left. Since $`W_R*v\le Cℳv`$ and $`q'<2`$,
```math
|(M_\iota)_R*v|^2\le C(W_R*v)^{q'-2}|(M_\iota)_R*v|^2\,(ℳv)^{2-q'}.
```
Hölder's inequality with the exponents $`\frac2{q'},\frac2{2-q'}`$, the maximal theorem, (H) and (D4) give
```math
\int|h|^{q'}\le C\Big(\sum_{\iota\text{ closed}}\sum_R\int(W_R*v)^{q'-2}|(M_\iota)_R*v|^2\Big)^{q'/2}\Big(\int(ℳv)^{q'}\Big)^{1-q'/2}\le\alpha^{-(q'-1)\frac{q'}2K^++O(\eta)}E.\qquad(D6)
```

*Conclusion.* By (4.5a), $`E\le\alpha^{2q'+O(\eta)}|𝒰'|`$. So (D5), (D6) and (5.1) give
```math
(q'-1)\tfrac{q'}2K^+\le q'x^a-𝖼(r_a)+O(\eta)\le C_6c_3+2d_0K+O(\eta).
```
As $`q'-1\ge\frac1n`$, $`\frac{q'}2\ge\frac12`$, $`K^+=A_6K`$ and $`K\ge A_6c_3`$, this is false if $`A_6\ge2n(C_6+2d_0+2)`$ and $`\eta`$ is small compared with $`c_3`$. $`\square`$

*Remarks.* (1) The number of scales between $`r_b`$ and $`r_a`$ enters no bound, so nothing is lost there. (2) Case 2 of Proposition 3.3 is used only in Lemma 5.2. With this proof Theorem 2 does not depend on it.

## 6. Case 1 a second time: absorption as a pointwise inequality

Let $`\Psi`$ be the function of [N, Lemma 4.1] for the functions $`f_{m,B}`$ in the variables $`y`$, so $`\frac12\Phi_B\le\Psi\le C\Phi_B`$, and let
```math
\Psi_{tot}=\Psi+C'\alpha^{-\varepsilon_6}\sum_{j\in𝖭}\Phi_B^{(j)} .
```
For $`t\le t_b`$ we have $`(\partial_t-\Delta_y)\Psi\ge c_2\Phi_BD_B^2/t-C1_{ℬ}\Phi_BD_B^2/t`$ by [N, Lemma 4.1], and $`(\partial_t-\Delta_y)\Phi_B^{(j)}\ge c\,\Phi_B^{(j)}D_B^2/t\ge0`$ by the proof of Lemma 3.2. On $`𝒴_B`$ we have $`\Phi_B\le\alpha^{-\varepsilon_6}\sum_j\Phi_B^{(j)}`$. So if $`C'c\ge C`$, at every point
```math
(\partial_t-\Delta_y)\Psi_{tot}\ge c_2\Phi_B\frac{D_B^2}t-C1_{ℬ\setminus𝒴_B}\Phi_B\frac{D_B^2}t .
```
Integrate over $`t_1\le t\le t_b`$. By (3.6) the terms at $`t_b`$ are $`\le C|B|`$, and
```math
\int\Phi_B(t_1)dx+\int_{t_1}^{t_b}\!\!\int\Phi_BD_B^2dx\frac{dt}t\le C|B|+C\iint_{ℬ\setminus𝒴_B,\ t_1\le t\le t_b}\Phi_BD_B^2dx\frac{dt}t .
```
This is Proposition 3.1 together with Lemma 3.2(a), before the detection. The set $`𝒴_B`$ never appears on the right side. After this, [N, Proposition 4.7] on $`ℬ\setminus𝒴_B`$, the commutator and the iteration follow as in (b)–(d) of the text.

## 7. Interface

Part A is connected with the other parts at the following places. I compared the wording; there is no mismatch.

| Place | What is used | Check |
|---|---|---|
| 2.3, 2.4 | Theorem 4.1 for $`\bar n=n-1`$ | (2.1) is this statement. $`𝒬`$ and the tolerances depend on $`n,b`$ only. |
| Section 5 | Lemma 4.3(a), Lemma 4.5(a), (4.1), (4.2), (4.5a)–(4.5d), (4.6) | Used as stated. The lower bound in (4.5d) needs $`𝗑_i\le9n^2`$; it is used at $`r_a`$ only, where this follows from (5.1). |
| 6.4 | Proposition 3.3, Case 1, with $`𝒰''`$, $`u_i=u^\flat`$, $`\varepsilon_w=\eta`$; Lemma 3.4 with $`\gamma_i=2`$ | (3.2) holds with $`r_b^2J`$. (3.9) follows from Lemma 6.4: $`u^\flat\le\alpha^{5/2}`$, $`w_{r_b}*u^\flat\le C\alpha^\varpi\Lambda_b`$, $`\int(u^\flat)^{q_1}\le\alpha^{(5/2)(q_1-1)}\int u^\flat`$. The coefficients of the $`\kappa_m`$ are positive, as needed. |
| 6.6 | Proposition 3.3, Case 1, with $`\gamma_m=q'`$ | $`x_m^b=\min(𝗑_m(r),9)`$ and $`𝖼^b\le9+\eta`$ are in the allowed range. (4.8) gives (3.10). |
| 7.2 | Proposition 3.3, Case 1, with $`r_a=r_{max}`$, $`𝖼^a=0`$; (3.13) for classes | $`\varepsilon_w\ge\eta`$ by (7.6). $`C_5`$ does not depend on $`\varepsilon_w`$, which is needed there. The class in case (B) depends on $`B`$ through $`h_B(x)`$; (3.13) allows this. |
| Ends of 6.6 and 7.2 | Proposition 5.1 | $`r_*`$ is a chosen scale, $`𝖼(r_*)\le4c_3`$, $`r_*\ge r_{𝗍}`$, $`C_i=1`$. (5.1) is Lemma 6.6 and Proposition 7.3, respectively. |

## 8. Numerical checks

These are consistency checks, not proofs. Scripts and outputs are in `checks-beyond-energy-exponent/audit-a`.

| Test | What was checked | Result |
|---|---|---|
| 1 (exact identities, random points) | identities and thresholds of Lemma 3.2; (b) at 131994 random points outside $`𝒴_B`$, $`n=4,\dots,9`$ | identities exact; no violation; $`\sup w'\kappa_{max}/\varepsilon_6=0.9999`$ (the bound is 1) |
| 2 (exact rationals) | exponents in (3.10), (3.11) and in Section 5 of this report; $`k`$-dimensional focusing, $`n=4,\dots,8`$ | formulas confirmed; no violation; equality at the critical exponent |
| 3 (exact) | multi-scale arithmetic sets of labels, $`n=4,5,6`$: Lemma 4.3(a), light waves, (D5) with (D6), both cases of the flow | about 18 million checks, no violation; a control statement that ignores the events fails in 2848 cases, as it should |
| 4 (floating point) | the inequality of Section 6 for explicit products of Gaussian mixtures, $`n=4`$, $`\sqrt{t_b/t_a}`$ from 8 to 32768 | Lemma 3.2(a) with the constant of its proof: ratio $`\le0.06`$ (must be $`\le1`$). Constant in the flow inequality: from 1.8 to 2.5, slowly increasing in this range. Without events it grows from 14 to 69; with $`(N-1)w>1`$ from 2.5 to 313. |

## 9. What was not checked

* The proofs in [N] that are used with unchanged hypotheses. I took these statements as audited. I read the proofs that are used with changed hypotheses (Sections 4, 5 and 6.2–6.5 of [N]).
* Sections 4, 6 and 7 for a verdict. For information: I went through their steps for the interface and found no error.
* The credits and the remark on linear programming in Section 8.
