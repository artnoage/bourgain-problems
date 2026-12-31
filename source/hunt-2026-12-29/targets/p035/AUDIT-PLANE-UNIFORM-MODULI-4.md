*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version of `NOTE-REDUCTION-TO-ARCS.md`, and Sections 0 to 4 and 8 of the audited version of `NOTE-PLANE-UNIFORM-MODULI.md`. All findings are carried out in the published versions, 1, 2 and 7 with the text of this report; for 4 the "cleaner" way was taken. Section 6 of this report contains second derivations of Proposition 1.1, of Lemma 4.1 and of the crossing of curves. Theorem 1.2 is taken as given; it is Proposition B of [B], and `AUDIT-PLANE-UNIFORM-MODULI-1.md`, `AUDIT-PLANE-UNIFORM-MODULI-2.md` and `AUDIT-PLANE-UNIFORM-MODULI-3.md` are about [B] and [V]. sha256 of the original report: c266205099c85e11babb50a8f846d2925451cc0811abe1139c1f1dc04586c203.*

# Audit, part 4: `NOTE-REDUCTION-TO-ARCS.md` = [R] (complete) and `NOTE-PLANE-UNIFORM-MODULI.md` = [P], Sections 0 to 4 and 8

31 December 2026. Object: the audited versions of four texts. Their sha256 sums agree with the numbers that were given to me ([V] = `NOTE-FLOWS-ARBITRARY-SLICES.md` 72413a97…, [B] = `NOTE-LAW-IN-A-BOX.md` afe2c815…, [R] 3fa2cb03…, [P] a5f2f6d3…). I did not look at other folders or at reports of other readers.

## 1. Outcome

**The part as a whole: VALID WITH MINOR FIXES.**

* I found no gap, and no circle in the choice of the parameters.
* One intermediate bound in the proof of Theorem P⁺ is not justified as written; it can be wrong by at most $`2\varepsilon`$. One added clause repairs it completely (Finding 1).
* One remark in [R], the sentence on "conflicts" after (5.4), is false as written, because two conditions are missing. No proof uses it (Finding 2).
* The other findings are missing half-sentences and wrong references.
* Everything is conditional on Theorem 1.2 of [P] (the law), which I took as given, as instructed. It is Proposition B of [B] and rests on [V].
* The texts do not claim to decide a case of Bourgain's question, and nothing in my part decides one.

## 2. Verdicts

| Statement | Verdict |
|---|---|
| [R] Section 1 (reduction to finitely supported measures, transport, (1.2)) | VALID |
| [R] Lemma 1 (cutting closed polygons) | VALID |
| [R] Lemma 2 | VALID |
| [R] Lemma 2′ | VALID |
| [R] Section 3: (3.1), (3.2), quantile $`r^*`$, Proposition 3 | VALID |
| [R] Proposition 4 | VALID |
| [R] Lemma 5 with (5.2), (5.3) | VALID |
| [R] Lemma 6, (5.4), estimate of the exceptional set | VALID (the remark on "conflicts" between them is false as written: Finding 2) |
| [R] Lemma 7 | VALID |
| [P] (1.1), (1.2), Proposition 1.1 | VALID |
| [P] Theorem 1.2 | taken as given. It is a faithful quotation of [B], Proposition B, and its hypotheses hold where it is used |
| [P] 1.3 (order of the parameters) | VALID, no circle |
| [P] (2.1), Lemma 2.1, (2.2), (2.3) | VALID |
| [P] (2.4), (2.5), Lemma 2.2, Lemma 2.3 | VALID |
| [P] Lemma 2.4 | VALID |
| [P] Lemma 3.1 (a)–(e), the functions $`D_k`$, $`\sigma_k`$, $`\delta_k`$ | VALID |
| [P] (4.1)–(4.5), one class per square, measurability | VALID |
| [P] Lemma 4.1 | VALID |
| [P] 4.3, 4.4, (4.7), Lemma 4.2 | VALID (half a sentence should be added: Finding 3) |
| [P] Corollary (a), (b), (c) | VALID, given Theorem P |
| [P] Theorem P⁺ | VALID WITH MINOR FIXES, given Sections 5–7 (Finding 1) |
| [P] Corollary P⁺ | VALID, given Theorem P⁺ |
| [P] Theorem P | no verdict from me: its proof is completed in Sections 5–7, which belong to another auditor. What it takes from my part is valid. I went through Sections 5–7 once for the list of inequalities and found no error there |

## 3. Findings

None of them affects a later statement.

**1. [P], Section 8, proof of Theorem P⁺ (minor, repair complete).** "The cycles there have the total weighted length $`1+\nu_J\le2+2\varepsilon`$" is not justified. After local reflexivity and approximation one only knows $`\|y_l^\circ\|\le1+2\varepsilon`$. So the length is at most $`1+2\varepsilon+\nu_J\le2+4\varepsilon`$, and $`v_l(𝒟_l)\le1+2\varepsilon`$.

*Corrected text:* after "$`\varepsilon>0`$ as small as we like" add "; we divide $`y_l^\circ`$ by $`1+2\varepsilon`$ and so assume $`\|y_l^\circ\|\le1`$". For small $`\varepsilon`$ one still has $`\langle f_l,y_l^\circ\rangle\ge\frac\delta2`$ and $`𝔼_J\nu_J\le\frac{\delta^\circ}{7A_0}`$. Now $`\nu_J\le1`$, the total length is at most $`1+\nu_J\le2`$, and the three bounds in [R], (3.2), are $`\nu_J+4\varepsilon'`$, $`\frac52`$, $`4\varepsilon'`$. This is better than what is used. (Even without this clause the numbers $`\nu_J+5\varepsilon'`$, $`3`$, $`5\varepsilon'`$ of the text hold for $`\varepsilon\le\frac1{10}`$, so the theorem is not in danger.)

Also say that $`\delta`$ is replaced by $`\delta^\circ`$ everywhere in 1.1 and 1.3 ($`\varkappa`$, $`\beta_0`$), not only in $`\varepsilon'`$.

**2. [R], Section 5, the sentence on "conflicts" after (5.4) (false as written; no proof uses it).** A "conflict" is defined for any two points at which $`J`$ is flat along their strands. The sentence "conflicts at the scale $`R`$ are possible only at places where the strands with the property in Lemma 6 are all parallel up to an angle $`\frac1{10}`$" needs two more conditions, which (5.4) has: the strands of these two points have the property in Lemma 6, and $`J`$ is flat also along the two crossing strands.

*Examples* with $`R=1`$, where five labels of $`J`$ have the function $`f`$ and all other functions are $`0`$:

(i) $`f(y)=\min(\frac1{10},\max(0,\frac15-|y-x'|))`$, $`x'=(\frac13,\frac13)`$, $`x=(-\frac16,-\frac16)`$, long straight strands on the two axes, and straight strands of length $`\le\frac1{20}`$ through $`x`$ and $`x'`$. Then $`J`$ is flat along all four strands, $`|x-x'|=\frac1{\sqrt2}`$, and five labels change by $`\frac1{10}>8C_1\kappa`$ (for the small $`\kappa`$ that [R] uses). But the strands with the property in Lemma 6 are orthogonal.

(ii) $`f(y)=y_2`$, long horizontal strands through $`x=(0,0)`$ and $`x'=(0,\frac7{10})`$, and one long vertical strand, along which $`J`$ is not flat.

*Corrected text:* "We call a strand of $`z`$ *good* at the scale $`R`$ if $`J`$ is flat along it at $`z`$ and it has the property in Lemma 6. A conflict at the scale $`R`$ between two points *with good strands* is possible only at places where all *good* strands are parallel up to an angle $`\frac1{10}`$." This is (5.4). The estimates after the sentence are not affected.

**3. [P], 4.4, proof of Lemma 4.2 (half a sentence).** "$`𝖨_1`$ determines the phase": one should exclude that a piece (last phase) is also an interval of another phase.

*Add:* "a piece has length at most $`2K_A\ell_b=2\beta_1h_1<h_1`$, so it is not an interval of another phase". This uses only $`\beta_1<\frac12`$. Even without it the count would change by a factor of at most 2.

**4. [P], Section 3 and 4.1, the finite exceptional sets (clarity).** The square $`P_k(x)`$ does not exist where $`D_k(x)=0`$. "Up to null sets" is a delicate phrase here, because $`o(p)`$ and the witnesses in Section 5 are single points. No harm arises: where $`o`$ is used with a square, $`x(o)\in P`$ is derived first.

*Cleaner:* all these sets lie in the finite set $`ℰ`$ of common points of two non-parallel straight segments of arcs of $`𝒜`$. $`ℰ`$ depends only on $`𝒜`$, not on $`k`$, $`\varphi`$ or the $`B_j`$. So one can remove from $`𝒯`$ at the start the finitely many $`s`$ with $`A(s)\inℰ`$.

**5. [P], 1.1.** "the arc of $`T_J`$ through $`z`$": there can be several. It should be "an arc of $`T_J`$ through $`z`$, chosen with probability proportional to its weight $`w_J`$", as in [R], Section 3.

**6. [P], Section 0, "Idea".** "([R], Section 1.1)" does not exist. Read "([R], Proposition 4, and Section 1.1 below)".

**7. [P], 2.2.** The condition that no segment of an arc is orthogonal to an axis is never used and can be deleted.

**8. References.** [R] cites another text (Section 4, Remark 4.1(b)), which is not in the package; 4(a) and 4(h) below can replace it. In [R] the symbol "[P]" means a different paper. [B] cites [V] by the checksum of an earlier version. The items that [B] uses (Lemma 15, (13.1), (13.5), Proposition 23, (17.1), 18.1–18.5) exist in the audited version under the same numbers; I did not compare the two versions.

## 4. What I re-derived

**(a) [R], Section 1.** Let $`Y=ℱ(ℝ^2)`$, so $`Y^{**}=\mathrm{Lip}_0(ℝ^2)^*`$. Local reflexivity gives $`T:\mathrm{span}(y_l)\to Y`$, $`\|T\|\le1+e`$, with $`\langle f_l,Ty_l\rangle=\langle f_l,y_l\rangle`$. For $`\mathrm{Lip}(g)\le1`$ the functional $`y\mapsto\langle g,Ty\rangle/(1+e)`$ has norm $`\le1`$ on a finite-dimensional subspace of $`Y^{**}`$. By Hahn–Banach and Goldstine it is there a limit of elements of the unit ball of $`\mathrm{Lip}_0`$. The conditions $`|\cdot|>1/r`$ are open, so the *same* $`M_G`$ holds. The number $`r_1`$ exists because finitely many hyperplanes do not cover the ball. For $`r\le r_1`$ an error $`\le\frac3{4r_1}`$ turns $`\frac1r`$ into at least $`\frac1{4r}`$. For $`r>r_1`$ nothing is needed, since $`M_G(4r)\ge N`$. For finitely supported measures the transport formula is linear programming duality together with McShane's extension.

**(b) [R], Lemmas 1, 2, 2′, Section 3.**
* *Lemma 1.* The set of admissible pairs is compact, so a minimal pair exists. $`\ell\le L_j/2`$ gives $`d_j=|u-u'|`$ on the arc. For $`\ell=h_0`$ the condition is empty. $`L_{j+1}\le L_j-(1-\varepsilon')h_0`$ gives termination. $`\sum g_j\le\varepsilon'L/(1-\varepsilon')\le\frac87\varepsilon'L`$. The orientation is kept.
* *Lemma 2.* The constant $`4j2^j\tau^{-2}`$ and the stopping times with $`c/2`$ are right.
* *Lemma 2′.* The second grid is nested, because consecutive shifts differ by $`\pm2^{-i-1}`$. $`24\tau\rho=R/100`$, $`|m_I|\ge\varepsilon'-24\tau`$, $`t\le\rho/2`$. Each $`I`$ belongs to one dyadic $`R`$. Four intervals of length in $`[6\ell,12\ell)`$ give $`48C(\tau)\ell`$.
* *Section 3.* The total length of the cycles is $`\le1+\varepsilon_n\le\frac32`$. This gives the three bounds $`\varepsilon_n+3\varepsilon'`$, $`\frac32+\frac38<2`$ and $`3\varepsilon'`$. $`F_z`$ is a nonincreasing left-continuous step function with $`F_z(0)=1`$, and it is constant in $`z`$ on finitely many intervals. So $`r^*`$ exists and is measurable. Proposition 3: $`\frac nN\cdot\frac1n\cdot\eta=\frac\eta N`$.

**(c) [R], Proposition 4, Lemmas 5, 6, (5.4).** The increments along a cyclic chain add up to at most $`A_0\cdot`$gap. The gaps give $`3A_0\varepsilon'`$, the label $`\mu`$ (with the additional segments) gives $`A_0(\varepsilon_n+3\varepsilon')`$, and the points outside $`G_{𝒞}`$ give $`(A_0+1)\frac\delta{8A_0}\le\frac\delta4`$. The proof gives $`A_0(\varepsilon_n+6\varepsilon')\ge\frac\delta2`$, more than stated. (b) and (c) are used only as means over $`J`$. Lemma 5: weak type $`(1,1)`$ with constant 2, and $`1/\lceil4/\kappa\rceil<\kappa/2`$. Lemma 6: the crossing point has distance at most $`R/\sin\frac1{20}<30R`$ from the midpoints, and the end points have distance at least $`(100-20.01)R\sin\frac1{20}>3R`$ from the other line. For the crossing see 6.3.

**(d) [P], Proposition 1.1.** $`\sum\Lambda(A)`$ over the strands through $`z`$ is $`\frac nN\cdot\frac{\pi_l(\sigma)}n\cdot F_z(r^*(z))\ge\varkappa\pi_l(\sigma)/N`$; this is (1.1). (P1) is applicable in a chain because $`|\zeta|\ge r^*(z)\ge\rho`$. (b): $`\frac{2\beta_0}\varkappa=\frac\delta{32A_0}`$. (c): $`\varkappa+\frac{2\beta_0}\varkappa\le\frac\delta{16A_0}`$. Derivative: only finitely many arcs pass through $`z`$, all run through the same segment in the same direction, and almost every point is a density point of each of the finitely many sets that contain it. So two strands through the same $`z`$ give the same derivative.

**(e)** See Section 5.

**(f) [P], Section 2.**
* *(2.1):* $`2\tau|𝖨^\sharp|\le12\tau K_A|𝖨|`$.
* *Lemma 2.1:* flatness of $`𝖨`$ depends on $`𝖨`$ only, so tops and ends of phases are stopping times, and phases that end at a flat $`S`$ are martingale differences. Each $`𝖨^\sharp`$ comes from at most 3 of the $`𝖨_i(s)`$. There are at most $`2L/h_0`$ cuts with 4 new vertices or end points each. $`C_0`$ does not depend on $`\beta_1`$, because only intervals of length $`\ge h_1=K_Ah_0`$ are counted. The case $`|A|<h_1`$ is covered by $`K_0`$.
* *(2.3):* an interval of the phase with $`\frac h2<|𝖨|\le2h`$ exists in both cases. The total error is $`3\theta_0\varepsilon'/100`$ against $`|m|\ge\varepsilon'`$, so the angle is below $`\theta_0/20`$.
* *(2.4), (2.5):* they use that $`A`$ is parametrized by length.
* *Lemma 2.3:* the slopes give $`|\Delta t|\ge\frac{\varepsilon'}3|\Delta s|`$ with a sign that depends only on the side; the rest is the intermediate value theorem.
* *Lemma 2.4:* $`\frac1\pi-\frac1{50}>\frac1{10}`$, so the end points lie outside the other strip. The curves cross even if they are not graphs, see 6.3.

**(g) [P], Sections 3 and 4.**
* *Lemma 3.1:* (d) follows from (c) for the level $`k-1`$. (e) works because $`D`$ is $`0`$ or $`\ge\frac{h_1}2`$. Termination: the largest remaining $`T`$ decreases by the factor $`\epsilon`$ per level, and $`T\ge\ell_b`$.
* *(4.1):* $`\sigma\le(2+\frac{2\sqrt2}{20})\ell<3\ell`$. *(4.2):* two scales, each with probability $`\le4u`$.
* *One class per square:* otherwise $`D_k\le\sqrt2\,\ell`$ at a point of $`P`$, but $`D_k\ge100K_2\ell`$ on $`P`$. *(4.4):* the window has size $`5.73\,\ell<10\,\ell`$.
* *Measurability:* only countably many data occur. The set of grid positions for which a given pair $`(A,𝖨)`$ is active is a union of translates of a half-open square, and such a union is always Lebesgue measurable. So "completed measure" is the right wording.
* *Lemma 4.1:* $`|x(p_1)-x(p_2)|\le2\epsilon\max_is_{k_i}(x(p_i))\le2T`$. Levels with $`k_2\ge k_1+2`$ would give $`T<\epsilon^2(T/\epsilon+2T)<T`$. There are at most two sizes because $`\frac{151}{49}<4`$. The bound does not depend on the number of levels; this is essential, because that number depends on $`h_0`$.
* *Lemma 4.2:* the maximal function, the factor $`\frac54\Delta`$, the covering by intervals $`\pm2D_i`$, and Chebyshev's inequality are right.

**(h) Corollary, Theorem P⁺, Corollary P⁺.**
* *Corollary (a).* Multiplication by $`\chi_j`$, $`\tilde\chi_j`$ maps the unit balls into fixed multiples of unit balls in both variables, so the moduli are kept. For $`Z^{**}`$, $`Z=C^{(1)}(𝕋^2)`$: local reflexivity for $`(Z^*)^{**}`$ moves the $`y_l`$ into $`Z^*`$ with fixed $`\langle x_l,y_l\rangle`$; local reflexivity for $`Z^{**}`$ moves the $`x_l`$ into $`Z`$; composition with the contractions $`\sigma_m`$ gives functionals on $`W^{1,\infty}(𝕋^2)`$.
* *Corollary (b), (c).* (b) is the uniform boundedness principle and passage to finite pieces. (c) $`M(r)=r^2`$.
* *Theorem P⁺.* With Finding 1 repaired, $`\frac{\delta^\circ}2\le A_0(𝔼_J\nu_J+10\varepsilon')\le(\frac17+\frac1{10})\delta^\circ<\frac{\delta^\circ}4`$, a contradiction. Only the mean of $`\nu_J`$ enters, because Proposition 4 is an inequality for means.
* *Corollary P⁺.* Nontrivial type passes to $`Z^*`$; one choice of signs is good in the mean over $`J`$. Cotype is not needed.

## 5. The inequalities for the parameters

Each row uses only parameters of the rows above it. The numbers in brackets are places in [P].

| Parameter | Conditions and where they are used |
|---|---|
| $`A_*,A_0`$ | $`48\bar A+151\le A_*-1`$ (5.2) |
| $`n,\varepsilon',\varkappa,\beta_0`$ | $`A_0(\varepsilon_n+6\varepsilon')<\frac\delta4`$; $`\frac{2\beta_0}\varkappa\le\frac\delta4`$; $`\varkappa+\frac{2\beta_0}\varkappa\le\frac\delta{8A_0}`$ (1.1) |
| $`\theta_0,H,\beta_5,\beta`$ | $`\tan(\frac\pi8+\theta_0)<\frac12`$ (2.2); $`n\beta_5\le1`$ (2.2, 5.2); $`\frac{24}\pi\theta_0H+1\le9\theta_0H`$, $`36c_0<1`$ (6.3) |
| $`K_A`$ | $`\ge16`$ (Lemma 2.2); $`\ge\frac{128}{\varepsilon'}`$ (Lemma 2.3); $`\ge\frac C\beta`$ (Lemma 2.1) |
| $`\tau`$ | $`12\tau K_A\le\frac{\theta_0\varepsilon'\beta_5}{800}`$ (2.1) |
| $`C_0`$ | Lemma 2.1, from $`K_A,\tau,\beta,\theta_0,\varepsilon'`$; not from $`\beta_1`$ |
| $`\beta_1`$ | $`\le\frac{c\beta}{K_A}`$ (Lemma 2.1); $`HC_0\beta_1^{1/2}\le c\beta_0`$ (7); $`<\frac12`$ (Finding 3) |
| $`K_0,K_2,c_D`$ | $`K_0=2^{C_0+2}K_A/\beta_1`$ (Lemma 2.1); $`\beta_1K_2=\frac{100}{\varepsilon'}`$ ((4.3), (4.7)); $`K_2\ge2`$ (4.2, Lemma 4.1); $`\frac1{c_D}>2`$ (one class per square) |
| $`\theta;K_3,K_4,K_6`$ | $`HC_0\theta\le c\beta_0`$ (7); $`\frac{\theta K_3}{60}>1`$, $`\theta K_4>1`$, $`\theta K_6=100K_3`$, $`100K_6\ge\max(64,32K_3)`$ (5.2) |
| $`\epsilon_2`$ | $`\frac1{\epsilon_2}\ge\frac{2400K_4}{c_D\theta_0\varepsilon'}`$ (5.2, I.2); $`\frac1{\epsilon_2}\ge600K_2K_6(\frac{400}{\theta_0\varepsilon'}+2\epsilon)`$ (5.2, II.2); $`\frac1{2K_2\epsilon_2}\ge10K_6`$ (5.2, before Case II) |
| $`m_0;K_7,K_8`$ | $`m_0=m_0(C_0,K_0,\epsilon_2)`$ (6.1); $`K_8\ge100K_7`$ and the inequality with the number (6.2) (Lemma 6.1, 7) |
| $`\epsilon,c_\sigma`$ | $`\epsilon\le\frac1{50}`$ (3; Lemma 4.1: $`\epsilon+2\epsilon^2<1`$); $`c_\sigma(K_3+1)\le1`$, $`\epsilon\epsilon_2\le\frac\theta{600K_3}`$ (5.2); $`\frac1{8K_0\epsilon}-1\ge\frac1{10K_0\epsilon}\ge10K_7`$, $`2c_\sigma K_7\le1`$, and again (6.2) (Lemma 6.1, 7) |
| $`K_9`$ | $`c_\sigma K_9>3K_4`$; $`\epsilon(K_9-\frac{12K_4}{c_D})\ge\frac{2400K_4}{c_D\theta_0\varepsilon'}`$ (5.2, I.2) |
| $`\kappa`$ | $`4n\kappa\le\varepsilon'`$ (Lemma 2.3); $`2n\kappa\max(K_9,K_3+1)\le1`$; $`C'\kappa`$ small (5.2, 6.3) |
| $`\eta`$ | $`C'\eta`$ small (5.2, 6) |
| $`N`$ | $`C''N^{-1/4}\le\beta`$ (2.1); $`C''N^{-1}`$, $`C'N^{-5}`$, $`\frac{2(n-1)}{N-1}(M_F(r)+\frac Nr)`$ small (7) |
| $`h_0`$ | $`\le\frac1{V_0}`$, $`V_0`$ from the given system only (Lemma 2.1) |

**There is no circle.** The only later parameter in an earlier row is $`\epsilon`$ in the condition (II.2) for $`\epsilon_2`$, and only $`\epsilon\le1`$ is used there. No constant depends on $`h_0`$, on the arcs or on $`\Lambda`$.

## 6. Second derivations

I consider two steps of my part as the most critical: the passage from $`J`$-dependent closed curves to strands that do not depend on $`J`$ (Proposition 1.1), and the count in Lemma 4.1.

**6.1. Proposition 1.1 without the condition $`\varpi_z(𝖦_J)\ge\frac12`$.** Divide the finitely many segments into finitely many open intervals on which the finite set of arcs through $`z`$ and the number $`r^*(z)`$ are constant. For each interval choose at random *one* strand through it, with the law $`\varpi_z`$, independently of $`J`$. Let $`\zeta(z)`$ be its point above $`z`$. For a chain $`𝒞\in𝒞_J`$ let $`G_{𝒞}`$ be the set of its points with $`\lambda_A(s)\ne\mu`$, $`|A|\le r^*(z)`$, $`\zeta(z)\in𝖦_J`$, and let $`\Psi_{𝒞}=𝖴_J(\zeta(z))`$.

Condition (a) holds since $`|\zeta(z)|\ge r^*(z)\ge\rho`$. On each interval $`\Psi_{𝒞}`$ *is* the function $`𝖴_J`$ along one strand, so nothing has to be said about derivatives at density points. The proof of [R], Proposition 4, gives for every choice
```math
\delta\le A_0(\varepsilon_n+6\varepsilon')+\mathrm b+(A_0+1)\mathrm c,
```
where $`\mathrm b,\mathrm c`$ are the left sides of (b), (c). The right side is linear in $`\mathrm b,\mathrm c`$, so take the mean over the choice. By (1.2) the means are at most $`\frac{\beta_0}\varkappa`$ and $`\varkappa+\frac{\beta_0}\varkappa`$. With $`\frac{\beta_0}\varkappa=\frac\delta{64A_0}`$ and $`\varkappa\le\frac\delta{32A_0}`$ this gives $`A_0(\varepsilon_n+6\varepsilon')\ge\delta(1-\frac1{64}-\frac6{64})=\frac{57}{64}\delta`$, against $`<\frac\delta4`$.

**6.2. Lemma 4.1: one phase lies in two consecutive levels.** Let $`p_1\in F_{k_1}`$, $`p_2\in F_{k_2}`$, $`k_2\ge k_1+2`$. Since $`p_2\in\mathrm{Rem}_{k_1+2}`$, Lemma 3.1(a) alone gives
```math
T(p_2)\le T^*_{k_1+2}(x(p_2))\le\epsilon^2s_{k_1}(x(p_2))\le\epsilon^2\Bigl(\frac{T(p_1)}\epsilon+|x(p_1)-x(p_2)|\Bigr),
```
that is $`|x(p_1)-x(p_2)|\ge\epsilon^{-2}T(p_2)-\epsilon^{-1}T(p_1)`$. Two points of the same phase (same $`A`$, same $`𝖨^{top}`$) have the same $`T`$ and a distance $`\le T`$, and $`\epsilon^{-2}-\epsilon^{-1}>1`$. So *all* strand points of one phase lie in two consecutive levels, not only those that charge the same $`s'`$.

Now count by phases. Fix a phase and one of its levels. By (4.1) and the slow variation of $`\sigma_k`$ a point $`s'`$ lies in at most two different intervals $`𝖨'`$. At least half of each $`𝖨'`$ consists of points $`s'`$ with $`(A,s')\in𝒯_1`$, and these $`s'`$ have the same phase. Each $`𝖨'`$ belongs to at most $`C`$ squares, and for each of them $`𝖨(p)\supset𝖨'`$ is determined. So the phase contributes at most $`C\Lambda(A)\,|\{s':(A,s')\in𝒯_1\text{ has this phase}\}|`$. Every $`(A,s')\in𝒯_1`$ has at most $`C_0`$ phases, and $`\sum_A\Lambda(A)|A|\le2`$. (Last phases: apply the inequality above to two points that charge the same $`s'`$; then $`|x(p_1)-x(p_2)|\le2T`$ with $`T=\ell_b`$, and $`\epsilon^{-2}-\epsilon^{-1}>2`$.)

**6.3. Crossing of curves that are not graphs ([R] Lemma 6, [P] Lemma 2.4).** Let $`u,v`$ be the signed distances from the axes of the strips of $`\gamma_{q'}`$ and $`\gamma_q`$. The axes are not parallel, so $`(u,v)`$ are affine coordinates. Let $`w,w'`$ be the half-widths of the strips of $`\gamma_q,\gamma_{q'}`$. On $`\gamma_q`$ we have $`|v|\le w`$, and $`u`$ goes from below $`-w'`$ to above $`w'`$ (or conversely). For $`\gamma_{q'}`$ the roles are exchanged. Apply the Poincaré–Miranda theorem to
```math
(a,b)\mapsto\bigl(u(\gamma_q(a))-u(\gamma_{q'}(b)),\ v(\gamma_{q'}(b))-v(\gamma_q(a))\bigr).
```
It has a zero, that is $`\gamma_q(a)=\gamma_{q'}(b)`$. Only continuity is used; loops and back-tracking are allowed.

## 7. Numerical tests (evidence, not proof)

| Test | Size | Result | Script |
|---|---|---|---|
| Lemma 3.1(a),(c),(d),(e), termination, (4.1), one class per square, $`𝖨(p)`$ in the phase, Lemma 4.1; random families in the plane, exact integer coordinates | 600 families, 544 871 strand points | no violation | `t_levels2.py` |
| The same with counters, to see that the assertions have content | 60 families, 58 334 points | no violation; for 24 902 points there are older base points within $`T/\epsilon`$, all of level $`k-1`$; $`D_k`$ decides the scale 24 083 times | `t_levels3.py` |
| 6.2 for whole phases, in the plane | 60 families, 3344 phases with several points | no violation, but each of these phases lies in one level | `t_levels4.py` |
| Lemma 3.1(c),(d), (4.1), Lemma 4.1; adversarial families on a line, points at the thresholds $`T=\epsilon s_k`$ | 60 000 families, 19.2 million points | no violation; two levels occur 14 036 times, two sizes 10 942 times | `t_adv.py` |
| Inequality in 6.2 for pairs with $`k_2\ge k_1+2`$ | 12 000 further families, 11.8 million pairs | no violation; the lower bound is positive for 351 pairs | `t_adv2.py` |
| Negative control: base points used one level too late | 4000 families | Lemma 3.1(d) fails in 683 of them, so the test is sensitive | `t_control.py` |
| Deterministic family for Lemma 4.1 | 1 family, 10 random choices of the grids | two levels and two sizes do occur, so both factors 2 are needed | `t_two3.py` |
| Crossing, polygons with loops and back-tracking, angle $`\ge\frac1{20}`$ | 750 pairs, 711 with back-tracking | they always cross | `t_cross.py` |
| (2.4), (2.5), Lemmas 2.2, 2.3 | 600 curves, 303 with back-tracking in $`t`$; 114 instances of Lemma 2.3 | no violation | `t_strand2.py` |
| [R] Lemma 1 (on a mesh, up to one mesh width), (3.1), (3.2), $`r^*`$, inequality of Proposition 4; [P] (1.1), (1.2) | 120 systems, all $`J`$ | no violation; equality in (1.1) is attained | `t_reduction.py` |
| Proposition 1.1 and 6.1, with $`𝖴_J`$ Lipschitz only in the restricted sense of (P1) | 160 systems, 88 894 arcs | no violation | `t_prop11.py` |
| Parameters chosen one after the other as in 1.3 | 55 inequalities of Sections 1–7 | all satisfied | `t_params.py` |
| The two examples in Finding 2 | exact rational numbers | they are as stated | `t_conflict.py` |
| [R] Lemma 2, shifted grid of Lemma 2′, [P] (4.2) | 60 curves, 20 000 intervals, 20 points | no violation | `t_lemma2.py` |

Two of my first test versions reported failures, and both were errors of the tests: double precision at squares of side $`2^{-58}`$, and curves that were not parametrized by length. The second one shows that (2.5) really needs this parametrization.

## 8. Limits of this audit

* This audit, too, was made by an AI system. It does not replace a check by a human expert.
* I did not check [V] or the proof of [B]. I read [B] only to compare its Proposition B with Theorem 1.2 of [P].
* I used these standard theorems from memory and did not look them up: local reflexivity, Goldstine, Kantorovich–Rubinstein, McShane, the weak type maximal inequality, Vitali, Poincaré–Miranda, self-duality of nontrivial type (Pisier). In each case I checked that the hypotheses hold where the theorem is used.
* I did not search the literature for Corollary (c). The author says in Section 8 that he has not done so either.

Scripts and logs are in `checks/plane-uniform-moduli-audit-4`; the commands are in the file `RUN.txt` there.
