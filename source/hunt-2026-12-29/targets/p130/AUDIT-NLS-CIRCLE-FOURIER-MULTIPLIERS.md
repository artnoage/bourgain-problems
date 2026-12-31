*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version of `ADDENDUM-NLS-CIRCLE-FOURIER-MULTIPLIERS.md`. The findings F1 to F6 are carried out in the published version (F6 as a remark in Comment 2 which points to the proof in this report). sha256 of the original report: f3698d42d4748e82ba4b26659f50201d547e96ce089409baeef42ad9a3aeaa58.*

# Audit of `ADDENDUM-NLS-CIRCLE-FOURIER-MULTIPLIERS.md` (fixed bounded Fourier multipliers, dispersion of real order at least two)

Object: the audited version of the addendum (18420 bytes, sha256 9c73086a…caac72), whole text, together with every place of the note `NOTE-NLS-CIRCLE-WITHOUT-PARAMETERS.md` (audited version, one file, 209266 bytes, sha256 f50d5e5f…968c0a) which it changes or uses. The note itself is taken as correct. Reports of earlier readers were not looked at. "Line" means a line of the audited version of the note. Numerical results are evidence, not proof.

## 1. Verdict

**The part as a whole: VALID WITH MINOR FIXES.** I found no gap. The fixes that I ask for (F1–F3) correct a reference, add a sentence, and complete one entry of the list of changes. No argument changes.

| Statement | Verdict |
|---|---|
| Theorem 3, that is Theorem 1, its Corollary and Theorem 2 for (A.2) (the note taken as correct) | VALID WITH MINOR FIXES (F1–F3) |
| Corollary 1, with (A.4) | VALID |
| Corollary 2, with (A.5) | VALID |
| Lemma A.1(a) | VALID |
| Lemma A.1(b) | VALID |
| Lemma A.1(c) | VALID |
| Lemmas 3.3 and 3.4 with the new notions of good and bad | VALID |
| Proposition 3.5 and (3.7) with the new divisors | VALID |
| Lemma 3.6 with the new divisors | VALID |
| Lemma 13.2 with the new divisors | VALID WITH MINOR FIXES (F3) |
| Lemma 5.4, (6.6), (9.1), Proposition 9.5(d), (1.5) with $`𝖫_j`$ | VALID |
| Lemma 5.5(a), (b), $`(𝒮_0)`$, (6.4) with the new weak terms | VALID |
| Lemma 6.3(c), new form; (6.14) | VALID |
| Lemma 8.1 and (8.2) with the new weak terms | VALID |
| Proposition 8.2 with the new strong terms | VALID (the reference to it in A.3 is wrong, F1) |
| Sections 7, 9, 10, 13 for the equation (A.2) | VALID |

Comments 1–4 and the final remark contain no wrong statement; F4–F6 are suggestions.

## 2. Findings

**F1 (A.3, item (iii); wrong reference; minor).** Text: "In Section 8.2 and in the proof of Proposition 8.2 it is used that an index which is strong at $`n`$ can be resonant only if $`\mathrm{supp}\,k\cap𝒜_n\neq\emptyset`$." Section 8.2 (lines 935–945) uses only the monotonicity of "strong" and Lemmas 5.5(b), 8.1. Resonance is used once, in the proof of Proposition 8.2, which is in Section 8.3 (line 959). Corrected text: "(iii) In Section 8.3, in the proof of Proposition 8.2, it is used that …".

**F2 (A.0; one sentence missing; minor).** Theorem 3, Corollary 1 and Comment 1 claim that $`A_0,A_1`$ depend on $`V`$ only through an upper bound of $`\sup|V_n|`$ and a positive lower bound of $`𝖽`$. The proof says only "All constants may depend on $`𝖾`$, $`\|V\|`$ and $`𝖽`$". From this alone the uniformity ("$`A_1`$ is the same for all $`V`$ with $`\sup|V_n|\le v_0<\frac12`$") does not follow. The claim is true; I checked it for each constant, see 8(d). Add: "Fix $`v_0\ge\|V\|`$ and $`0<𝖽_0\le𝖽`$. We use only $`|V_n|\le v_0`$, and $`|D(k)|\ge𝖽_0`$ for $`|k|=4`$. So everywhere below $`\|V\|`$ and $`𝖽`$ can be replaced by $`v_0`$ and $`𝖽_0`$, and all constants depend on $`V`$ only through $`v_0`$ and $`𝖽_0`$."

**F3 (A.2, last sentence; incomplete entry; minor).** Part (A) of the proof of Lemma 13.2 (line 1267) uses "$`|D|^{-1}\le8/\langle n\rangle`$ for $`F_{(1)}`$ and good $`\lambda`$", and tacitly a lower bound of $`|D|`$ for bad $`\lambda`$. The addendum names for Lemma 13.2 only part (B). Add: "In part (A) of the proof of Lemma 13.2 the bound $`8/\langle n\rangle`$ is replaced by $`1/(c_1\langle n\rangle)`$ for good $`\lambda`$, and $`|D|^{-1}\le𝖽^{-1}`$ is used for bad $`\lambda`$."

**F4 (wording; cosmetic).**

* Parenthesis after Corollary 1: the example shows more than "cannot be increased in this argument". For this $`V`$, $`\sup V-\inf V=1`$ and (A.1) is wrong, for every $`𝖾\ge2`$. So the bound $`1`$ in (A.3) is sharp.
* Comment 1: "(A.1) is the only condition" should be "the only condition on $`V`$"; $`f'(0)\ne0`$ and $`M\ge10^{15}`$ are still assumed.
* "Section 2 remains true without any change": $`𝒩`$ and $`D`$ have just been redefined; better "without any other change".
* $`c_1,c_2`$ already denote other constants in Lemmas 4.2 and 4.3 of the note.

**F5 (Comments 1 and 2, comparison with the literature; recommended).** The comparison is fair. Two additions would make it complete.

(i) The known results for most $`V`$ include the quintic equation, where $`f'(0)=0`$, with much smaller $`M`$ (Tong and Li) or with data of Gevrey type (Biasco, Corsi, Gentile and Procesi). Theorem 3 needs $`f'(0)\ne0`$, $`M\ge10^{15}`$ and the data (1.2) or (1.6). So it does not contain these results.

(ii) For the quintic equation $`\mathrm iu_t-u_{xx}+T_vu+\mu|u|^4u=0`$ Tong and Li (arXiv:2610.22072v4, Theorem 1.1, p. 3) construct for every $`\kappa\ge1`$ one fixed real multiplier with $`\|v\|_{\ell^\infty}\le\frac{11}{10}`$ and with a Diophantine condition for all $`\ell\ne0`$, hence without any exact resonance, such that the following holds for $`3<M<4\kappa+\frac12`$, $`A>0`$ and all small $`\mu>0`$: no forward complete trajectory stays in the tube $`\sup_j\bigl||q_j|^2/(A\langle j\rangle^{-M})-1\bigr|\le\frac3{10}`$. The reason is a sequence of blocks of four consecutive modes, whose divisors tend to $`0`$ fast (p. 5, Table 1). So for that equation the absence of exact resonances is not enough, and a condition like $`\inf>0`$ in (A.1) is natural. There is no contradiction with Theorem 3: (A.1) is violated there, and $`f'(0)=0`$.

**F6 (Comment 2, "We do not know what happens in this case"; optional, not an error).** With an exact resonance the assertions (1.4) and (1.7) are false for typical data.

*Claim. Let $`𝖾\ge2`$, $`V`$ bounded, $`a+b=c+d`$, $`\{a,b\}\ne\{c,d\}`$, $`𝖫_a+𝖫_b=𝖫_c+𝖫_d`$. For the data (1.2) or (1.6) the probability that $`\bigl||u_a(t)|^2-|u_a(0)|^2\bigr|\le5A^{1/2}|u_a(0)|^2`$ for all $`t`$ tends to $`0`$ as $`A\to0`$.*

*Proof.* Let $`u_n(0)=A^{1/2}\varphi_n`$, $`u_n(t)=A^{1/2}e^{-\mathrm i𝖫_nt}v_n(At)`$, $`\beta=f'(0)`$. The law of $`\varphi`$ does not depend on $`A`$. In $`H^1`$, on an interval $`[0,\tau_0(\varphi)]`$ and with bounds which do not depend on $`A`$,

```math
\mathrm iv_n'(\tau)=\beta\sum_{n_1-n_2+n_3=n}e^{\mathrm i(𝖫_n-𝖫_{n_1}+𝖫_{n_2}-𝖫_{n_3})\tau/A}\,v_{n_1}\bar v_{n_2}v_{n_3}+O(A).
```

Let $`w`$ solve the equation without $`O(A)`$ and with the resonant terms (phase $`0`$) only, $`w(0)=\varphi`$. Then $`v\to w`$ uniformly on $`[0,\tau_0]`$: the set $`w([0,\tau_0])`$ is compact in $`H^1`$, so up to an error $`\varepsilon`$ finitely many modes suffice; for these the non-zero phases are bounded from below, and one integrates by parts; then one uses Gronwall's lemma. Moreover

```math
\tfrac{d}{d\tau}|w_a|^2(0)=2\beta\,\mathrm{Im}\sum_{\rm res}\varphi_{n_1}\bar\varphi_{n_2}\varphi_{n_3}\bar\varphi_a .
```

For fixed values of the other modes this is a polynomial in $`\varphi_a,\varphi_b,\varphi_c,\varphi_d`$ and their conjugates. It contains the monomial $`\varphi_c\varphi_d\bar\varphi_b\bar\varphi_a`$ with a non-zero coefficient, since the conjugate sum does not contain it ($`\{a,b\}\cap\{c,d\}=\emptyset`$). So it is $`\ne0`$ almost surely, $`|w_a|^2`$ is not constant, and $`\liminf_{A\to0}\sup_{t\le\tau_0/A}\bigl||u_a(t)|^2/|u_a(0)|^2-1\bigr|>0`$ almost surely. ∎

Together with Theorem 3 and Corollary 2: for $`𝖾>2`$, $`M\ge M_0`$ the condition (A.1) is necessary and sufficient for the bound $`\bigl||u_n(t)|^2-|u_n(0)|^2\bigr|\le5A^{1/2}|u_n(0)|^2`$ for all $`n`$ and $`t`$ to hold with a probability which tends to $`1`$ as $`A\to0`$. By Comment 2 the same is true for $`𝖾=2`$ if $`V_n\to0`$. Whether the solutions in the resonant case lie on tori of another kind stays open.

## 3. Check of the proofs in A.0 and A.1

*(A.4), Corollary 1.* $`x^2-y^2=4(a-c)(a-d)\ne0`$ and equal parity give $`x\ge y+2`$. $`𝖦_s`$ is even and convex. The formula for $`\partial_s𝖦_s'`$ and its sign are right ($`|s+\xi|\ge|s-\xi|`$, $`𝖾\ge2`$). The minimum is $`𝖦_0(2)-𝖦_0(0)=2`$ for even $`s`$ and $`𝖦_1(3)-𝖦_1(1)=2^{𝖾}`$ for odd $`s`$. This holds for every real $`𝖾\ge2`$. $`|V_a+V_b-V_c-V_d|\le2(\sup V-\inf V)`$ gives the bound of $`𝖽`$.

*(A.5), Lemma A.1(b).* Both cases of the lower bound of $`𝖦'`$ are right. On the range of integration $`\xi\ge x/\sqrt2`$, and one can take $`c_2=𝖾\,2^{-𝖾-(𝖾-2)/2}`$ and $`c_1=\min(\frac18,\frac{c_2}{32},\frac{𝖽c_2}{128\|V\|})`$ (without the last number if $`V=0`$). If $`|a-c||a-d|<w_1/16`$, the distances between modes of different pairs are positive integers with the same products, so they are $`<w_1/16`$, and all modes are $`\ge\frac78w_1`$ in absolute value.

*Lemma A.1(a), (c).* (a) is clear. (c): $`r\ge|k|\ge4`$ gives $`w_1\ge1024`$; $`\sum_{i\ge4}|n_i|^{𝖾}\le r(8r)^{-𝖾}w_1^{𝖾/2}\le\frac1{64}w_1^{𝖾/2}`$; the exclusion of $`n_2=\pm n_1`$, respectively $`n_3=\pm n_1`$, is right; $`2(\frac{257}{512})^{𝖾}\le0.504`$; $`(1+|s|)^{𝖾}\le\frac1{16}w_1^{𝖾/2}`$. So $`|D^0|\ge(\frac{15}{16}-\frac1{64})w_1^{𝖾-1}`$, and $`|D|\ge\frac12w_1-\frac18w_1=\frac38w_1`$ for $`w_1\ge\|V\|^2`$.

*Corollary 2.* (A.5) is proved before (A.1) is used, so there is no circle. $`|D|<1`$ implies $`c_2w_1^{𝖾-2}\le c_2|a-c||a-d|w_1^{𝖾-2}<1+4\|V\|`$. For $`𝖾>2`$ this bounds $`w_1`$, so there are finitely many such quadruples, each with $`D\ne0`$.

## 4. Second derivation of (A.4), (A.5) and Lemma A.1

Let $`\phi(t)=|t|^{𝖾}`$ and $`\delta(p)=\phi(p+1)+\phi(p-1)-2\phi(p)=\int_{-1}^1(1-|t|)\phi''(p+t)\,dt`$. $`\phi''`$ is even and nondecreasing in $`|t|`$. So $`\delta(0)=2`$, $`\delta(\pm1)=2^{𝖾}-2\ge2`$, $`\delta`$ is nondecreasing in $`|p|\ge1`$, and $`\delta(p)\ge2`$ for all $`p\inℤ`$.

*Four waves.* Let $`a`$ be the largest and $`b`$ the smallest of the four modes; they form one of the two pairs. Let $`h=a-c\ge1`$, $`g=a-d\ge1`$, so $`a=b+g+h`$. Then

```math
\phi(a)+\phi(b)-\phi(c)-\phi(d)=\sum_{i=0}^{h-1}\sum_{j=0}^{g-1}\delta(b+1+i+j)=\int_0^h\!\!\int_0^g\phi''(a-t-\tau)\,d\tau dt .
```

Hence $`|D^0|\ge2|a-c||a-d|\ge2`$ for all real $`𝖾\ge2`$. This is (A.4). For (A.5) reflect so that $`a=w_1`$ has the largest modulus. For $`t\le h/4`$, $`\tau\le g/4`$ the argument is $`\ge a-\frac14(a-b)\ge\frac12a`$, so $`|D^0|\ge𝖾(𝖾-1)2^{-𝖾-2}|a-c||a-d|w_1^{𝖾-2}`$.

*(b).* If $`hg\ge w_1/16`$, then $`|D^0|\ge\frac18w_1`$, and $`|D|\ge\frac1{16}w_1`$ for $`w_1\ge64\|V\|`$, while $`|D|\ge𝖽\ge\frac{𝖽}{64\|V\|}w_1`$ otherwise. If $`hg<w_1/16`$, then $`h,g<w_1/16`$, and all distances are $`<w_1/8`$. So $`c_1=\min(\frac1{16},\frac{𝖽}{64\|V\|})`$ is possible, and (A.5) is needed only for Corollary 2.

*(c).* Let $`n_1=w=w_1`$, $`\varsigma_1=+`$, $`s=\sum_{i\ge4}\varsigma_in_i`$. As above $`w\ge1024`$, $`|s|\le\frac18w^{1/2}\le\frac w{256}`$, $`1+|s|\le\frac14w^{1/2}`$. Let $`D^0_4`$ be the expression with four waves in which one letter of mode $`\pm s`$ replaces the letters $`n_i`$, $`i\ge4`$. As $`|s|^{𝖾}`$ and $`\sum_{i\ge4}|n_i|^{𝖾}`$ are both $`\le\frac1{64}w^{𝖾/2}`$, $`|D^0-D^0_4|\le\frac1{32}w^{𝖾/2}`$. In the double sum for $`D^0_4`$ we keep one row (all $`\delta\ge0`$); it telescopes.

* Signs $`(+,-,-)`$: the pairs are $`\{w,s\}`$, $`\{n_2,n_3\}`$, and $`n_2,n_3\le w-1`$. The larger step $`h`$ is $`\ge0.498w`$. The row next to $`s`$ gives $`D^0_4\ge[\phi(s+h+1)-\phi(s+h)]-[\phi(s+1)-\phi(s)]\ge𝖾\bigl(y^{𝖾-1}-(\tfrac14w^{1/2})^{𝖾-1}\bigr)\ge\frac{62}{63}𝖾y^{𝖾-1}`$ with $`y=0.494w`$. Since $`\frac1{32}w^{𝖾/2}\le0.064\,y^{𝖾-1}`$, $`|D^0|\ge1.9\,y^{𝖾-1}\ge0.93w`$.
* Signs $`(+,-,+)`$: the pairs are $`\{w,n_3\}`$, $`\{n_2,-s\}`$, and $`n_2\le w-1`$. The row next to $`w`$ gives $`D^0_4\ge[\phi(w)-\phi(w-1)]-[\phi(s)-\phi(s+1)]\ge w^{𝖾-1}-𝖾(\frac14w^{1/2})^{𝖾-1}\ge\frac{63}{64}w^{𝖾-1}`$, hence $`|D^0|\ge\frac{61}{64}w^{𝖾-1}`$. $`(+,+,-)`$ is the same with $`n_2,n_3`$ interchanged, $`(+,+,+)`$ is trivial.

So $`|D|\ge0.93w-\frac18w^{1/2}\|V\|\ge\frac14w`$ for $`w\ge\|V\|^2`$. ∎

## 5. Check of A.2 (trees, Step 0, sweeps, Lemmas 3.6 and 13.2)

* *Definitions.* A vertex may be good and bad at the same time; this does no harm in Lemma 3.4. Of the divisors its proof uses only that a bad vertex has no pair of conjugate letters (lines 230, 232), which is Lemma A.1(b).
* *Step 0.* Vertices of $`F_{(1)}`$ have $`|\lambda|=4`$, $`k\ne0`$, hence $`|k|=4`$ and $`|D|\ge𝖽`$. All vertices have $`V_1=V_2=1`$ (no simple pairs). Lemma 3.4 gives $`V_l(\lambda(T))\le8R^4`$, or $`\le2c_1^{-1}|D(\lambda_v)|`$, or $`\le4c_1^{-1}|D(\lambda_{v'})|`$ for one vertex of $`F_{(1)}`$. All factors $`|D|/𝖽`$ are $`\ge1`$, so the product bound with $`C=\max(8,4𝖽/c_1)`$ follows. $`𝔴_1=\max(1,|D|/𝖽)`$ satisfies the hypothesis $`𝔴_1\ge1`$ of Lemma 3.1, and $`|F_{(1)}|_{𝔴_1,\rho}\le\varepsilon/𝖽`$. For $`𝖾>2`$ the numbers $`|D|`$ may be huge; this is harmless, since the coefficient contains $`1/|D|`$.
* *Sweeps.* $`N_j\ge N_0\ge N_*`$, so Lemma A.1(c) applies on every shell. $`|F_j|\le8a/N_j`$ instead of $`4a/N_j`$. All vertices are good, because $`c_1\le\frac18<\frac14`$. Steps (3) and (4) use only $`N_j\le w_1<2N_j`$.
* *Lemma 3.6.* (A) The gain is as stated; for bad $`\lambda`$ three letters $`\ge\frac12\langle n\rangle`$ gain $`\langle n\rangle^{-6}`$, more than needed ($`M'\ge8`$). (B) $`k_n(\lambda)=0`$ does not occur in $`F_{(1)}`$, by Lemma A.1(b). The bound of the contribution to $`\theta_*`$ is unchanged, since $`D`$ does not depend on $`m`$. *Lemma 13.2:* the same, see F3.
* *Order of the choices:* $`c_2\to c_1,N_*\to N_0\to\varepsilon_1\to\rho_0,C_0\to c',C'\to m_*`$. No constant is used before it is chosen.

## 6. Check of A.3, with a second derivation of the critical step

*What changes in substance.* In the note an index with $`|k|\ge6`$, $`D(k)\ne0`$ and no active mode is strong and is removed at once, because $`D(k)`$ is a non-zero integer. In the addendum it is weak and is kept until one of its modes becomes active. So three things must be checked: the bounds of the weak terms hold for the enlarged class; nothing else used that these terms had been removed; and the terms with $`|k|=4`$ are harmless.

*Monotonicity.* $`𝒜_n`$ and $`\Lambda_n`$ increase with $`n`$, and $`|k|=4`$ does not depend on $`n`$. So strong at $`n`$ implies strong at $`n+1`$, $`|k|=4`$ is always strong, and weak implies $`|k|\ge6`$ by parity. Hence the formulas for $`W_n,W_{n+1}`$ in Section 8.2 stay true, and the $`𝖯_0`$-parts of $`W_{n+1}`$ and of $`[W_n]_{\text{strong at }n+1}`$ are partial sums of $`𝖯_{0,n+1}`$.

*Second derivation of the bound of the weak terms (Lemma 5.5(b), Lemma 8.1).* This is the step on which everything depends. Let $`x=m_n`$, $`x^-=m_{n-1}`$, and let $`k`$ be weak at $`n-1`$. A monomial of index $`k`$ contains at least $`|k|\ge6`$ letters with modes in $`\mathrm{supp}\,k`$. For these modes $`a_j<2^{-0.99x^-}`$, so each such letter has an amplitude $`\lesssim2^{-0.495x^-}`$. The norm divides by the unit $`𝔲_h`$ of one mode $`h`$ of the monomial.

1. Suppose that $`h\notin\,\mathrm{supp}\,k`$; or that $`h`$ is far and $`|k_h|\ge2`$; or that $`h`$ is far, $`|k_h|=1`$, and the second mode $`j'`$ with $`\langle j'\rangle\ge\langle h\rangle/r`$, which exists by $`\sum jk_j=0`$, is far. Then two letters pay for the unit, and at least four of the six remain: $`2^{-1.98x^-}`$.
2. Otherwise the unit costs at most $`2^{1.2003x}`$, and we get $`2^{-2.97x^-+1.2003x}\lesssim2^{-1.7667x}`$. The $`s`$-th power, $`s=\frac1{10}`$, is below $`2^{-0.1752x}`$.
3. For pieces of an older generation $`x'`$ the exponents are $`-2.385x'-4G`$ and $`-3.585x'-6G`$ with $`G=\max(0,0.495x^--0.6x')`$. Their maxima are at $`x'=0.825x^-`$ and are $`\le-1.9676x^-`$ and $`\le-2.9576x^-`$. This gives $`2^{-1.75383x+3}`$, as in the note (line 933).

Only $`|k|\ge6`$, the momentum and the absence of active modes are used, not the value of $`D(k)`$. With $`|k|=4`$ case 2 would give only $`2^{-1.98x^-+1.2x}\approx2^{-0.78x}`$, with the $`s`$-th power $`2^{-0.078x}`$, which is not enough. So $`|k|=4`$ is exactly the place where a lower bound of the divisors is needed.

*Indices with $`|k|=4`$.* By (6.6) $`|k\cdot\Omega^{(n)}(v)-D(k)|\le4A^\kappa\le\frac12𝖽`$ on $`B_n`$, also if $`\mathrm{supp}\,k`$ contains low modes. For large $`m_0`$ ($`m_0\ge4M`$, $`\frac12𝖽>\chi_1`$) such $`k`$ satisfy $`|k|\le K_{n+1}`$ and $`|k\cdot\Omega^{(n)}(c)|\ge\chi_{n+1}`$. So all of them belong to $`𝒩(B_{n+1})`$, they are removed in every step, and they are never resonant. The terms with $`|k|=4`$ which are produced anew in $`E'_n`$ and $`𝖵_{n+1}`$ go into $`R_{n+1}`$ with the bounds $`2^{-0.2m_{n+1}}`$ and $`2^{-0.2385m_{n+1}}`$, which are contained in (8.2).

*$`(𝒮_0)`$.* $`𝒜_0=\emptyset`$ (also with $`\bar a_j`$ in Section 13). $`R_0`$ and $`W_0`$ are the parts of $`𝖯_0`$ with $`|k|=4`$ and $`|k|\ge6`$, both $`\le2^{-0.1769m_0}`$ by Lemma 5.5(a), whose proof does not use $`D`$.

*Proposition 8.2.* A resonant strong index has $`|k|\ne4`$, hence an active mode, and Lemma 7.1 applies. The recursion for $`𝔼[r_{n+1}|B_n]`$ is unchanged. Lemmas 7.1, 7.2 and 8.3 contain neither $`D`$ nor $`n^2`$; they use derivatives of the frequencies only.

*Sections 9, 10, 13.* For $`n\ge n_N`$ all modes are active, so there are no weak indices. $`𝖫_j`$ enters only in (9.1), in Proposition 9.5(d), and in the integral equation, which passes to the limit for each fixed $`n`$. The rational independence (1.3) follows from Lemma 7.2, (10.2) and Lemma 9.6; integrality is not used. Uniqueness in $`H^1`$ holds because $`e^{-\mathrm it𝖫}`$ is unitary on every $`H^\sigma`$ and $`u\mapsto f(|u|^2)u`$ is locally Lipschitz. The Corollary of Theorem 1 follows as before from the lemma of Borel and Cantelli.

## 7. All places of the note which use $`D(k)`$, $`n^2`$ or $`j^2`$, integrality, "strong" or "weak"

| Lines | Place | Treated in the addendum |
|---|---|---|
| 110, 118, 122, 140 | definitions of $`𝒩`$, $`D`$, $`K`$; bracket with $`𝒩`$ | A.0 |
| 186–196 | Lemma 3.2 and the remark after it | Lemma A.1 (the statement on $`w_4`$ in the remark is never used later) |
| 208, 230, 232 | good and bad; Lemma 3.4 | A.2 |
| 236–250 | Proposition 3.5: homological equation, Step 0, sweeps | A.2 |
| 286, 292, 294 | Lemma 3.6 (A), (B) | A.2 |
| 310–330 | Section 3.7 ("not used later") | superseded |
| 611, 615, 637 | $`h_0`$; Lemma 5.4 | A.3 |
| 645, 651 | Lemma 5.5(b) | A.3 |
| 679, 697, 709 | strong and weak; $`(𝒮_n)`$, $`(𝒮_0)`$ | A.3 |
| 725 | (6.6) | A.3 |
| 753, 767 | Lemma 6.3(c), the only use of integrality | A.3 |
| 769, 805, 811 | set $`𝒩(B_{n+1})`$; (6.14) | A.3 (i) |
| 901–933 | Lemma 8.1 | A.3 (ii) |
| 937–945 | Section 8.2, only monotonicity | A.3 (i); F1 |
| 955–959 | proof of Proposition 8.2 | A.3 (iii); F1 |
| 1025, 1029, 1053 | (9.1); $`n_N`$; Proposition 9.5(d) | A.3 |
| 66, 1145 | (1.5); integral equation | A.3 |
| 1267 | proof of Lemma 13.2(A) | only implicitly; **F3** |
| 11, 20–26, 98, 102, 152, 1177–1181, 1197, 1203 | text only | no proof; in Section 11, item 7 (line 1181), $`H^{\sigma-2k}`$ would become $`H^{\sigma-𝖾k}`$, which is not claimed |

I searched the whole note for these symbols. In all other lines the letter $`D`$ denotes a domain, a derivative or the constant of Lemma 4.4(b), and the squares are not frequencies. Apart from line 1267 nothing is missing in the list of changes.

## 8. Answers to seven groups of questions, (a) to (g)

**(a)** Lemma A.1 is correct. For all real $`𝖾\ge2`$ the minimum in (A.4) is exactly $`2`$. Integrality of $`D(k)`$ is used in the note only in Lemma 6.3(c), and the replacement is complete.

**(b)** See 5. Everything is correct with $`|D|\ge𝖽`$, $`c_1`$ and $`N_*`$.

**(c)** See 6 and 7. The new notion is monotone, $`|k|=4`$ is always strong, and all uses of "weak" need only $`|k|\ge6`$, the momentum and the absence of active modes. A small divisor with $`|k|=4`$ does not occur.

**(d)** With $`v_0\ge\|V\|`$, $`0<𝖽_0\le𝖽`$ the constants are, in the order of their choice: $`c_2(𝖾)`$; $`c_1=\min(\frac18,\frac{c_2}{32},\frac{𝖽_0c_2}{128v_0})`$; $`N_*=\max(1,v_0^2)`$; $`N_0(p,N_*)`$; in Step 0 $`C=\max(8,4𝖽_0/c_1)`$ and $`𝔴_1=\max(1,|D|/𝖽_0)`$; then $`\varepsilon_1,\rho_0,C_0,c',C'`$; finally $`m_*`$, with $`4A^\kappa\le\frac12𝖽_0`$, $`\chi_1<\frac12𝖽_0`$, $`K_1\ge4`$. Nothing else about $`V`$ is used. For $`\sup|V_n|\le v_0<\frac12`$ one can take $`𝖽_0=2-4v_0`$. So $`A_1`$ is the same for all these $`V`$; the text should say why (F2).

**(e)** $`|n|^{𝖾}`$ is expanded only in Section 3.7, which is not used. $`𝒩`$ is linear in the actions; no norm of it occurs, and it is used only in the Galerkin truncations. The equation is well posed in $`H^\sigma`$, $`\sigma>\frac12`$, in the sense of Duhamel's formula, also if $`𝖾>\sigma`$.

**(f)** Corollary 2 is correct, and all statements in Comment 2 are correct. $`l<1`$: (A.3) holds for every sample. $`l\ge1`$, $`𝖾=2`$: $`\pm D=-2+2V_a-V_{a-1}-V_{a+1}`$ for the quadruples named there; $`2V_a-V_{a-1}-V_{a+1}`$ takes values in every left neighbourhood of $`2`$ with positive probability, independently for $`a\in3ℤ`$, so the infimum is $`0`$ almost surely, while exact resonances have probability $`0`$. $`𝖾>2`$: Corollary 2. $`V_n\to0`$, $`𝖾=2`$: $`|D^0|=2|a-c||a-d|`$ leaves only bounded distances, hence finitely many quadruples with $`|D|<1`$. Comments 1, 3, 4 and the final remark are correct.

**(g)** The comparison with the literature is fair; see F5 and Section 10.

*Attempts to break the statements.* I tried, among others: $`𝖾=2`$ and $`𝖾`$ slightly above $`2`$; alternating $`V=\pm v`$; $`w_1`$ at the threshold of (c) with $`\|V\|=w_1^{1/2}`$; coinciding modes $`a=b`$ or $`c=d`$; a vertex which is good and bad; $`|k|=4`$ with $`|\lambda|\ge6`$ in $`𝖯_0`$; an index which changes from weak to strong; $`|D|`$ near $`𝖽`$ for modes of arbitrary size; $`𝖾>M`$. None succeeded.

## 9. Numerical tests (evidence only; scripts and logs in `checks/nls-circle-fourier-multipliers-audit`)

* `t1`, (A.4), (A.5): 20 real exponents in $`[2,20]`$, all 61,755 quadruples with $`|n|\le45`$ for each, integer arithmetic with rigorous error bounds. The minimum of $`|D^0|`$ is $`2`$ (even $`s`$) and $`2^{𝖾}`$ (odd $`s`$); $`|D^0|\ge2|a-c||a-d|`$; (A.5) holds with the constants of Sections 3 and 4.
* `t2`, Lemma A.1(b): worst case $`\max(𝖽,|D^0|-4\|V\|)`$ in place of $`|D|`$, $`|n|\le70`$, 9 exponents, $`\|V\|`$ from $`0`$ to $`1000`$, $`𝖽`$ from $`2`$ to $`10^{-6}`$, 76,230,720 checks. The smallest quotient by $`c_1w_1`$ is $`25.6`$ (needed: $`1`$). For concrete random and alternating $`V`$ it is $`41.8`$. For $`V_n=\pm0.499`$ alternating, $`𝖾=2`$, one finds $`𝖽=0.004=2-2(\sup V-\inf V)`$, so the bound in Corollary 1 is attained.
* `t3`, Lemma A.1(c): worst case $`|D^0|-|k|w_1^{1/2}`$; $`r=4`$ with all $`n_2,n_3`$ for nine values of $`w_1`$ between $`1024`$ and $`1100`$; $`r=6,8`$ near the threshold; 67,985 random monomials with $`r\le20`$. The smallest quotient by $`\frac14w_1`$ is $`7.465`$ (needed: $`1`$).
* `t4`, Section 4: all intermediate inequalities in about 183,000 random cases with 60 digits, no violation.
* `t5`, Lemma 3.4 with the new notions and the product inequality of Step 0: 4 million random trees, 2.4 million of them with modes up to $`10^9`$, no violation; the non-trivial alternatives of the lemma occurred.
* `t6`, Comment 2: independent uniform $`V_n`$, $`|n|\le10^6`$, $`𝖾=2`$. The minimum of $`|D|`$ is $`1.01`$ ($`l=0.5`$), $`0.22`$ ($`l=0.9`$), $`0.014`$ ($`l=1`$), $`9\cdot10^{-7}`$ ($`l=1.2`$).
* `t8`, illustration of F6: cubic equation, $`𝖾=2`$, 32 modes, $`M=6`$ (far outside the range of Theorem 3), 40 Gaussian data. Median of the largest relative change of the actions of the modes $`|n|\le3`$ for $`A=10^{-2}`$ and $`A=10^{-3}`$: $`0.25`$ and $`0.024`$ for $`V=0`$; $`0.43`$ and $`0.045`$ for $`V_0=0.45`$, $`V_{\pm1}=-0.45`$; but $`3.2`$ and $`3.2`$ for the exact resonance $`V_0=\frac12`$, $`V_{\pm1}=-\frac12`$.

## 10. Literature

*Read at the cited places.*

* L. Biasco, L. Corsi, G. Gentile, M. Procesi, arXiv:2412.02648v2 (25 January 2025): quintic equation, $`\sup_j|V_j|\langle j\rangle^N\le\frac14`$, Gevrey data. Theorem 2.3 (p. 11): a set of $`V`$ of asymptotically full measure, and for each of them a set of data of asymptotically full measure. Theorem 2.9 (p. 12): for a set of $`V`$ of full measure, asymptotically full measure of the good data along a sequence of radii. That for a fixed $`V`$, "say chosen in $`G`$" (their set of good potentials), the set of good data has asymptotically full measure for all small radii is called "a delicate issue which requires a more careful analysis" (p. 12). All $`V`$ in their ball satisfy (A.3), but their equation has $`f'(0)=0`$, and their data are different.
* Z. Tong, Y. Li, arXiv:2610.22072v4 (20 December 2026): quintic equation. Theorem 1.1 (p. 3), see F5. Theorem 1.2 (p. 4–5): for $`M>4`$, almost every $`v\in[-\frac{11}{10},\frac{11}{10}]^{ℤ}`$ and small $`\mu`$ there is a torus of full dimension close to the one with actions $`A\langle j\rangle^{-M}`$. Nothing on typical data for a fixed multiplier.
* J. Bernier, M. Procesi, arXiv:2610.26044v1 (19 October 2026): the earlier results on tori of infinite dimension "all deal with models with external parameters and convolution potentials", with two exceptions with a multiplicative potential (p. 3); "existence of such maximal tori have only be proven for equations with random convolution potentials" (p. 4).
* J. Bernier, B. Grébert, T. Robert, arXiv:2412.11845v2 (12 February 2025), p. 4: a similar survey, $`V`$ is the "external parameter". Y. Wu, arXiv:2512.16283v1 (18 December 2025), Theorem 1.2 (p. 3): quintic equation, prescribed Diophantine frequency and "some appropriate $`V`$", $`V_n\in[-1,1]`$.

*Seen only as abstract or review:* L. Corsi, G. Gentile, M. Procesi, arXiv:2309.14276v1 (25 September 2023): "for most choices of potentials with polynomially decreasing Fourier coefficients". Y. Wu, X. Yuan, J. Appl. Anal. Comput. 10 (2020), 771–794 (Zbl 1455.37061): fractional dispersion of an order between 1 and 2, "appropriate $`V`$", $`V_n\in[-1,1]`$. L. Du, X. Yuan, Dyn. Partial Differ. Equ. 3 (2006), 331–346 (Zbl 1144.37032): a given analytic potential $`V(x)`$, Dirichlet conditions, tori of finite dimension.

*Searches* (arXiv, zbMATH Open, OpenAlex, Hexagon, up to 30 December 2026; OpenAlex refused some requests because of its rate limit): I found no result which covers every small bounded multiplier, or a fixed given multiplier, for typical data. In all results on tori of full dimension with a multiplier which I found, $`V`$ is taken from a set of large or full measure, or is adjusted to a prescribed frequency. A search cannot exclude that something was missed.

## 11. Limits of this audit

The note was not audited; the verdict on Theorem 3 is conditional on it. Its Sections 2–10 and 13 were read completely with the question what changes for $`𝖫_n`$, and the exponents were recomputed where the addendum enlarges the class of terms (Lemmas 5.5(b), 8.1, Sections 8.2, 8.3). The checks in Sections 3 to 6 are ordinary mathematical arguments; the computations only support them.
