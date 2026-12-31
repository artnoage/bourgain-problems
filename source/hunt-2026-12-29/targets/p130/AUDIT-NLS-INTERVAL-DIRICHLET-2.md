*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version of `NOTE-NLS-DIRICHLET-WITHOUT-PARAMETERS.md` (one file at that time), Sections 3.6 to 3.8; the other parts are the subject of the reports `AUDIT-NLS-INTERVAL-DIRICHLET-1.md`, `AUDIT-NLS-INTERVAL-DIRICHLET-3.md`, `AUDIT-NLS-INTERVAL-DIRICHLET-4.md`, `AUDIT-NLS-INTERVAL-DIRICHLET-5.md`, `AUDIT-NLS-INTERVAL-DIRICHLET-6.md`, `AUDIT-NLS-INTERVAL-DIRICHLET-7.md`. The findings F1 to F4 are carried out in the published version (F3 is the same as F6 of `AUDIT-NLS-INTERVAL-DIRICHLET-1.md`). Line numbers refer to the audited version. The programs are in `checks/nls-interval-dirichlet-audit-2`. sha256 of the original report: 50a51013c9ba197e5f257442bc737b469c58086da79b4fd07e4d4c7807982584.*

# Audit of Sections 3.6 to 3.8 (the equation on an interval with Dirichlet conditions)

**Object.** The audited version of `NOTE-NLS-DIRICHLET-WITHOUT-PARAMETERS.md` (one file at that time), 268740 bytes, sha256 `6fcefa69a89b778c9c12810d0392d98e17a08640eff043142c1907d95088b5f3` (checked before reading). [K] is `NOTE-NLS-CIRCLE-WITHOUT-PARAMETERS.md` (its audited version; hash checked). My part: Section 3.6 (Lemma 3.8, Proposition 3.9), Section 3.7 (Lemma 3.10), Section 3.8 (Lemmas 3.11, 3.12 and (3.16)–(3.20)).

## 1. Verdict

| Statement | Verdict |
|---|---|
| Lemma 3.8 | VALID |
| Proposition 3.9 | VALID WITH MINOR FIXES (one phrase, finding F1) |
| Lemma 3.10 | VALID (optional addition, F2) |
| (3.16), (3.17) | VALID |
| Lemma 3.11, (3.18) | VALID |
| Lemma 3.12, (3.19), (3.20) and the last statement of Section 3.8 | VALID (optional remark, F4) |
| **Sections 3.6–3.8 as a whole** | **VALID WITH MINOR FIXES** |

I found no mathematical error and no gap. F1 is the only place where a sentence is not literally right; the proof already contains what is needed to correct it.

## 2. Findings

**F1 (minor, wording). Proposition 3.9, Step 1 (3), line 392:** "Lemma 3.1 bounds their part … by $`C\delta_l^{-C}4^{-l}A_l^2`$, as long as $`A_l\le1`$."

*What is wrong.* Lemma 3.1 has to be summed over $`n`$, so one needs $`C_2\delta_l^{-2}D_l^{-1}A_l\le\frac12`$. Here $`\delta_l^{-2}D_l^{-1}=400\,l^4/(2^9\,4^l)`$, which is $`0.78,\ 0.99,\ 0.78`$ for $`l=2,3,4`$. So $`A_l\le1`$ is not enough for the first few $`l`$. The phrase comes from [K] and from Step 2 (3), where it is right because $`N_0`$ is large; in Step 1 there is no such large parameter.

*How serious.* Not serious: the induction gives $`A_l\le2a`$ with $`a`$ as small as we like.

*Corrected text:* "… by $`C\delta_l^{-C}4^{-l}A_l^2`$, as long as $`A_l\le2a`$ ($`a`$ small)." The same applies to $`A_l'`$ in (4).

**F2 (optional). Lemma 3.10.** Section 10 (line 1462) uses $`𝐮=\Xi(𝗊;𝐦(𝗊))`$ for $`𝗊=\Xi^{-1}(𝐮;𝐦(𝐮))`$, that is $`\Xi\circ\Xi^{-1}=\mathrm{id}`$. For the infinite compositions the lemma says this only through the notation. *Addition:* "Moreover $`\Xi\circ\Xi^{-1}=\Xi^{-1}\circ\Xi=\mathrm{id}`$ on $`𝔻_{M',\varpi}`$." *Proof:* it is true for the finite compositions; these and their inverses converge uniformly on $`𝔻_{M',2\varpi}`$, map $`𝔻_{M',\varpi}`$ into $`𝔻_{M',3\varpi/2}`$, and have derivatives bounded by $`2`$. For the composition of the $`7+p`$ maps $`\Xi_0,\dots,\Xi_{6+p}`$ the convergence is needed on a slightly larger set than $`𝔻_{M',2\varpi}`$, for example on $`𝔻_{M',9\varpi/4}`$; the proof gives it with a smaller $`c'`$.

**F3 (optional). Lemma 3.1 is formulated for all trees of $`\mathrm{ad}^n_FG`$, but used for classes of trees** (first alternative, other alternatives). This is covered by its part *Majorants*. One sentence would help: "The same bounds hold for the part of $`\mathrm{ad}^n_FG`$ which comes from a set of trees, if the assumption holds for the trees of this set." Also, in Lemma 3.8(b) the case $`y=\langle i_1\rangle`$ never occurs, because $`\langle i_1\rangle>2^i`$; this is harmless.

**F4 (optional). End of Section 3.8.** The last sentence is about $`𝒵`$ only, and it is correct. But if $`f_2\ne0`$, there are further functions of the actions of degree 6, from monomials with $`k\ne0`$, $`\kappa=0`$ (mirrored pairs). For $`f=f_1y+f_2y^2`$ they are $`-3f_2I_aI_bI_{a+b}`$ $`(a\ne b)`$ and $`-\frac34f_2I_a^2I_{2a}`$. For small $`a`$ they have the same order $`A^2`$ as the main term: for $`(a,b,c,d)=(2,11,5,10)`$ and $`f=y+y^2`$, $`\kappa\cdot\omega`$ is about 7 times the main term. This is no error: Lemma 6.5 (2) treats them and uses that $`a\ge2^{1.08m_0/M}`$ is large. A reference to Lemma 6.5 (2) at this place would avoid a misunderstanding.

## 3. How I checked

* I re-derived every line of 3.6–3.8 in three passes; the third one was made with Section 3 of [K] beside the text. I also re-derived Lemmas 3.1–3.7, because everything rests on them.
* Compared with [K] (also mechanically, by a comparison of the two files), the following is the same: Section 3.1 without *Majorants* and the refined (3.3), Sections 3.2 and 3.3, the $`V_l`$-bound in Step 0, and Step 2 (1)–(4). New, and therefore checked with most care: Sections 3.4 and 3.5, Lemma 3.8, the statements on degree 6 and on $`𝒢`$ in Step 0, all of Step 1, Step 2 (5), the limits (no truncation $`N`$), the convergence and the identity of functions in Lemma 3.10, Lemmas 3.11 and 3.12, (3.19), (3.20).
* I looked for constants which are used before they are chosen: $`C,\varepsilon_1,c`$ depend only on $`p`$; $`c',C'`$ on $`p,M'`$; $`C_0`$ on $`f`$. $`N`$ does not occur in Section 3.
* I read the places which use my part (Lemmas 5.4, 5.5, 6.5, and Sections 9 and 10 where Lemma 3.10 is used). What is used there is what is proved here.

## 4. Seven groups of questions

**(a) Lemma 3.8, all cases. Correct.** From $`2^i\le|\lambda_w|\langle𝔠_3\rangle<2^{i+1}`$ and $`|\lambda_w|\ge4`$ we get $`2^i/|\lambda_w|\le\langle𝔠_3\rangle<2^{i-1}`$, and $`\langle𝔠_1\rangle,\langle𝔠_2\rangle\ge\Gamma4^i`$. In (a) three disjoint branches contain three leaves $`\ge2^i/R^2`$, and at most two of them belong to $`i_1`$. In (b), if $`v_2<y_0=2^i/(2R^2)`$, each branch contains a distinguished leaf, and the error in the momentum is at most $`Ry_0\le\frac12\langle𝔠_\nu\rangle`$.

* *One distinguished leaf in $`T_{𝔠_3}`$:* $`\frac12\langle𝔠_3\rangle\le y\le\frac32\langle𝔠_3\rangle<2^i`$ and $`2^i\le R\langle𝔠_3\rangle\le2Ry`$.
* *Two distinguished leaves in $`T_{𝔠_3}`$:* they are not conjugate, otherwise $`\langle𝔠_3\rangle\le\frac12\langle𝔠_3\rangle`$. So their modes are $`i_1`$ and $`i_2`$. The other two distinguished leaves are then also one of mode $`i_1`$ and one of mode $`i_2`$, alone in $`T_{𝔠_1},T_{𝔠_2}`$, hence $`|i_1|,|i_2|\ge\frac12\Gamma4^i>2^{i+1}`$. Since $`|\pm i_1\pm i_2|\le\frac32\langle𝔠_3\rangle<2^i`$, this number is $`||i_1|-|i_2||`$, and it is $`\ge\frac12\langle𝔠_3\rangle>0`$ (so $`i_2=-i_1`$ is excluded automatically).
* Three distinguished leaves in $`T_{𝔠_3}`$ are impossible, because $`T_{𝔠_1},T_{𝔠_2}`$ need one each.

**(b) Step 0. Yes**, the $`k=0`$ monomials of degree 6 come only from $`P`$ and $`\frac12\{P_{(4)},F_{(1)}\}`$. The degree 6 part of $`\Delta`$ is $`\{P_{4,0}+P_{(4)}-\frac12P_{(4)},F_{(1)}\}`$. $`\{P_{4,0},X^\lambda\}`$ is $`X^\lambda`$ times a function of the $`|u_n|^2`$, and all $`\lambda`$ in $`F_{(1)}`$ have $`k\ne0`$. Later steps create only degrees $`\ge8`$ and remove only monomials with $`k\ne0`$. The bounds for $`V_1,V_2`$ and for $`\|P^0\|_{𝒢}`$ are correct. In particular $`P_{\lambda'}(h)`$ is constant for $`|h|>2𝗊`$, with the same constant for both signs of $`h`$, by the renaming property.

**(c) Step 1. Correct.**

* *(1)* $`\sum3\delta_i<\frac12`$, and $`\sum_l\delta_l^{-C}4^{-l}<\infty`$. The constant $`C_1`$ of Lemma 3.7(a) does not accumulate, because (3.12) contains each truncation only once. The coefficients $`c_k`$ of the limit exist by boundedness and uniqueness.
* *(2)* The order increases by exactly the stated mechanism. $`c_k(P^{(\infty)},\lambda')=\sum_{l\ge s}c_k(\Delta_l,\lambda')`$, and for $`l\ge s`$ all letters off the path are $`\le(r-2)v(\lambda')<2^{l+1}<\Gamma4^l`$. So each vertex of $`F_l`$ lies on the path, and its factor has a zero of order $`\ge\mu+1`$. A scheme without a path vertex of $`F_l`$ does not contribute for $`l\ge s`$. For $`l<s`$ such schemes do contribute, but these contributions are removed by the later step $`s`$. The claim concerns the limit function, not each $`P^{(i)}`$, and the text says so. For diagonal $`\lambda'`$ nothing is claimed here, and nothing is needed: $`c_2,c_4`$ may be non-zero, and $`c_0=0`$ follows from $`V_2`$.
* *(3), (4)* The factor $`2^{-l}`$ comes from Lemma 3.8(a), or from $`v_2\ge2^l/(2R^2)`$. For $`v_2<2^l/(2R^2)`$ and one vertex of $`F_l`$ there is no decay in $`l`$, but by Lemma 3.8(b) only $`\le C|\lambda|`$ values of $`l`$ occur for a given $`\lambda`$, and the sum over $`l`$ is taken before the supremum. For $`n\ge2`$ there is a factor $`D_l^{-1}`$. The radii $`e^{-1}\rho_i`$ and $`e^{-2}\rho_i\le e^{-1/2}e^{-1}\rho_\infty`$ leave room for the factor $`|\lambda|^C`$.

**(d) Step 2. Yes**, all constants depend only on $`p`$ for $`p=4\cdot10^8`$ and are independent of $`N`$. $`p`$ enters through $`R^{2p}`$ in Lemma 3.3 and through $`N_0(p)`$; each of the $`p`$ sweeps loses a fixed factor. In (2), $`\sum_l(2N_l)^{1/2}N_l^{-1}<\infty`$. In (3) and (4), $`\sum_l\langle i\rangle N_l^{-1}𝟏_{\{\langle i\rangle<4N_l\}}\le C`$. In (5) the order 6 is preserved by Lemma 3.6. Sharp cut-offs in $`w_1`$ do not destroy the class $`𝒢`$: for non-diagonal $`\lambda'`$ the function is already $`O((𝗊^2/|h|)^6)`$; for diagonal $`\lambda'`$ the conditions and the divisor do not depend on $`h`$ for $`|h|\ge v(\lambda')`$. This is why Step 1 must come before Step 2.

**(e) Lemma 3.10. Correct.** (A) and (B) are right for all three kinds of generating functions; for the symbolic sweeps the disjointness of the $`𝒮_i`$ replaces the factor $`N_j^{-1}`$. Complex times $`|t|\le2`$ justify the Lie series. The displacement $`\le\frac14\varpi`$ for $`|t|\le1`$ gives derivatives $`\le1+1=2`$ on $`𝔻_{M',9\varpi/4}`$ by Cauchy's estimate, and then $`\sum\eta_F<\infty`$ gives uniform convergence. The inverse compositions converge even without the derivative bound. Odd points and real points are preserved, because the generating functions are $`𝖲`$-invariant and real. The brackets contain no derivative in $`m`$, so $`m`$ is a parameter and nothing is lost in $`m`$ for the maps; only for $`\theta_*`$ one goes from $`|m|<1`$ to $`|m|\le\frac12`$. Only constant factors in the radius are lost, and the displacement gains $`\langle𝔫\rangle^{-1}`$. The bounds $`CA^{3/2}\langle𝔫\rangle^{-M/2-1}`$ and $`CA^2`$, which Section 9 uses with $`\varpi=2A^{1/2}`$, follow.

**(f) (3.19), (3.20), Lemma 3.11. Correct; no multiple of the mass is hidden.** My own program works directly with the Hamiltonian in the variables $`q_j`$. It uses only the integrals of products of sines, not the variables $`u_n`$ and not the conservation of momentum. The arithmetic is exact, for $`f=y,\ y^2,\ y+y^2`$ and $`-\frac32y+\frac27y^2`$. It gives $`bm^2-\frac b4\sum I_j^2`$ in degree 4 (with $`b=f_1`$, $`m=\sum I_j`$), and in degree 6

```math
2f_2m^3-\tfrac32f_2\,m\sum_jI_j^2+\tfrac13f_2\sum_jI_j^3+𝒵(I)-3f_2\sum_{a< b}I_aI_bI_{a+b}-\tfrac34f_2\sum_aI_a^2I_{2a}
```

with $`𝒵`$ exactly as in (3.19), for all 295 coefficients which I compared. In the basis of monomials the coefficient of $`I_l^2I_j`$ also contains the constant $`\frac92f_2`$. It comes from the terms with $`m`$ above, and it does not depend on $`j`$. The terms with $`m`$ belong to $`e_0(m)`$ and $`-\frac14\beta(m)\sum I_j^2`$ in the text. In $`\kappa\cdot\omega`$ they drop out because $`\sum\kappa_j=0`$, or they carry a factor $`I_j`$, $`j\in\,\mathrm{supp}\,\kappa`$. For (3.20): $`G_l(t)=\sum_{k\ge0}2(2k+1)l^{2k}t^{-k-1}`$, all coefficients are positive, and all $`\sum_j\kappa_jj^{-2k}`$ are positive by Lemma 3.11(a). In Lemma 3.11(a), $`\frac{2a+1}{(a+1)^2}\ge\frac3{4a}`$ is $`(5a+3)(a-1)\ge0`$. The enumeration of all 2,478,615 quadruples with $`b\le2500`$ gives $`\min a^4\,\kappa\cdot z=0.9327`$, at $`(a,b,c,d)=(1,8,4,7)`$.

**(g) Degree $`\ge8`$. Yes**, the contribution is bounded by $`CA^3\,\kappa\cdot z`$ uniformly in the quadruple, also for $`c-a\ll a`$. With $`B=C_0^r`$, $`𝗊=𝗊(\lambda')`$ and $`c_0=c_1=c_3=c_5=0`$ after adding $`h=\pm j`$:

* if $`a\ge𝗊^2`$: $`2B𝗊^4\,\kappa\cdot z+6B𝗊^8a^{-2}\,\kappa\cdot z+8B𝗊^{12}a^{-6}\le(8𝗊^4+16𝗊^8)B\,\kappa\cdot z`$, because $`a^{-6}\le2a^{-2}\,\kappa\cdot z`$;
* if $`a<𝗊^2`$: $`8B\le16Ba^4\,\kappa\cdot z\le16B𝗊^8\,\kappa\cdot z`$.

The sum over $`\lambda'`$ is at most $`C\,\kappa\cdot z\sum_{r\ge8}r^{11}C_0^r\bigl(\sum_{𝔠}\langle𝔠\rangle^8|X_{𝔠}|\bigr)^{r-2}\le C(f,M)A^3\,\kappa\cdot z`$. No constant depends on $`c-a`$: in the terms with $`c_2`$ and $`c_4`$ the factor $`\kappa\cdot z`$ comes out exactly, by Lemma 3.11(a), and only the remainder and the case $`a<𝗊^2`$ use the lower bound $`\kappa\cdot z\ge\frac12a^{-4}`$, which is true for all quadruples.

*Exact computations.* For degree 8 (11 choices of the low letters with $`k(\lambda')=0`$, $`a\le480`$, and 6 with $`k(\lambda')\ne0`$, $`a\le10^6`$) and for the full normal form at degree 10 (Step 0, two symbolic sweeps, one sweep in $`w_1`$; $`f=y+y^2`$) I found $`c_0=0`$ and equal $`c_k`$ for $`\pm h`$. The quotient $`\sum_j\kappa_j(P'(j)+P'(-j))/(\kappa\cdot z)`$ tends to $`2c_2`$, for example $`47.000000`$ for $`X^{\lambda'}=|u_1|^4|u_2|^4`$, $`a=10^9`$, $`c-a=3`$.

*A power of $`𝗊`$ is really needed.* At isolated values $`h\approx64r^2w_4^2`$, where the sets of Step 2 begin, only a part of the trees is removed, and $`P'`$ is there only of the size $`1/h`$. The quadruple $`(2303,6914,2306,6913)`$ has the quotient $`-7.6\cdot10^7`$. This is in accordance with the lemma ($`𝗊=20`$, $`𝗊^8=2.6\cdot10^{10}`$) and is paid for by the decay of $`X_{𝔠}`$.

## 5. Second derivation of the critical points

### 5.1 The order increases by one: an invariant for each step

This replaces the sum over $`l\ge s`$ by an induction over the steps. (The bounds of the norms still use (3.12).) Let $`P^{(2)}`$ have the order $`\mu\le5`$.

*Claim.* For $`i\ge2`$, $`P^{(i)}`$ has the order $`\mu`$, and $`c_\mu(P^{(i)},\lambda')=0`$ for all non-diagonal $`\lambda'`$ with $`𝗊(\lambda')<2^i`$.

*Proof.* For $`i=2`$ there is nothing to prove, because $`𝗊\ge4`$. Suppose the claim holds for $`i`$, and let $`\lambda'`$ be non-diagonal with $`𝗊(\lambda')<2^{i+1}`$. We have $`P^{(i+1)}=(P^{(i)}-P^{(i)}_{𝒮_i})+\Delta_i`$.

If $`𝗊(\lambda')\ge2^i`$, then $`c_\mu(P^{(i)}_{𝒮_i},\lambda')=c_\mu(P^{(i)},\lambda')`$ by Lemma 3.7(a). If $`𝗊(\lambda')<2^i`$, then $`c_\mu(P_{𝒮_i}^{(i)},\lambda')=0`$ by Lemma 3.7(a), and $`c_\mu(P^{(i)},\lambda')=0`$ by the induction hypothesis. So in both cases $`c_\mu(P^{(i+1)},\lambda')=c_\mu(\Delta_i,\lambda')`$.

Take a scheme in $`\Delta_i`$ and a vertex $`w`$ of $`F_i`$. If $`w`$ is not on the path, the mode of each of its letters is a sum of modes of leaves of $`\lambda'`$ with signs, hence $`\le(r-2)v(\lambda')<2^{i+1}`$ in absolute value. But each monomial of $`F_i`$ contains two letters $`\ge\Gamma4^i>2^{i+1}`$. So in a contributing scheme $`w`$ is on the path. By Lemma 3.7(b) its factor $`g_w`$ has a zero of order $`\ge\mu+1`$ at $`\zeta=0`$, or vanishes identically if $`\lambda_w'`$ is diagonal. As the product of the factors is holomorphic near $`\zeta=0`$, up to $`O(h^{-6})`$, $`c_\mu(\Delta_i,\lambda')=0`$. The $`c_k`$ with $`k<\mu`$ vanish by Lemmas 3.6 and 3.7. ∎

*Limit.* For fixed $`\lambda'`$ we have $`c_k(P^{(i)},\lambda')=0`$, $`k\le\mu`$, as soon as $`2^i>𝗊(\lambda')`$. If functions with bounded norm $`\|\cdot\|_{𝒢}`$ converge coefficientwise, every limit point of their $`c_k`$ satisfies (3.6) for the limit function; by uniqueness the $`c_k`$ converge to those of the limit. So $`P^{(\infty)}`$ has the order $`\mu+1`$.

The proof shows why the ordering by $`𝗊`$ is needed. If all of $`𝒫`$ is removed in one step, a vertex of $`F`$ can be off the path, and a term of order $`\mu`$ survives. I have confirmed this by an exact computation.

*In the language of operators:* the part of a Hamiltonian which is quadratic in high modes is a form with a symbol $`\sum c_kD^{-k}`$, without $`|D|`$ or $`\mathrm{sgn}\,D`$; this is the meaning of "the same $`c_k`$ for $`\pm h`$". Division by $`D(\lambda)`$ gains one power for $`c'=0`$, $`p'\ne0`$, and two for $`c'=\pm2`$. Only brackets in which the generating function acts on the low letters do not gain, and these do not occur once $`𝗊(\lambda')<\Gamma4^l`$.

### 5.2 $`c_0=0`$ for functions of the actions, without the weight $`V_2`$

Lemma 3.11(b) uses $`c_0(P',\lambda')=0`$ for diagonal $`\lambda'`$ and takes it from $`V_2`$. Here is an independent proof. Say that $`F`$ has the property (Z), if $`c_0(F,\lambda')=0`$ for all diagonal $`\lambda'`$.

1. $`P`$ has (Z), because $`P_{\lambda'}(h)=0`$ for $`|h|>2𝗊`$: $`h`$ would be a simple pair.
2. *A path whose two end leaves are conjugate has no, or at least two, vertices with a non-diagonal $`\lambda'_w`$.* If all vertices on the path except one are diagonal, the letters $`(h,\pm)`$ are passed on from both ends to the remaining vertex. So its two path letters are $`(h,+),(h,-)`$, and it is diagonal, too.
3. Let $`P^{(i)}`$ have (Z), and take a scheme of $`\Delta_i`$ with a diagonal $`\lambda'`$. If all path vertices are diagonal, all factors vanish at $`\zeta=0`$ by (Z). Otherwise there are at least two non-diagonal path vertices. At most one of them is the root, so one belongs to the generating function, and its factor vanishes at $`\zeta=0`$ (Lemma 3.5 for $`F_{(1)}`$, Lemma 3.7(b) for $`F_i`$, the order 6 for $`F_j`$). Hence $`\Delta_i`$ has (Z).
4. The truncations preserve (Z) by Lemma 3.7(a),(c), and limits preserve it as in 5.1. So $`P'`$ has (Z). ∎

## 6. Numerical tests

All computations are exact (integers or rational numbers), except where stated.

| Test | Range | Result |
|---|---|---|
| Lemmas 3.3, 3.4, 3.8 on random trees | 335 million trees with 2–4 vertices; 14.5 million for Lemma 3.8, 718,000 of them with $`v_2<2^i/(2R^2)`$, 188,000 where only $`y=\lvert\lvert i_1\rvert-\lvert i_2\rvert\rvert`$ works | no violation; all alternatives occur |
| Lemma 3.12 | $`\lvert a\rvert\le4,\lvert h\rvert\le6`$, three polynomials $`f`$ | exact agreement |
| (3.19) from the Hamiltonian in the $`q_j`$ | 295 coefficients, four polynomials $`f`$ | exact agreement |
| Lemma 3.11(a), (3.20) | 2,478,615 quadruples ($`b\le2500`$) for $`\kappa\cdot z`$; 150,745 ($`b\le700`$) for the sums with $`j^{-2k}`$, $`k\le6`$ | all sums positive; $`a^2\sum\kappa_jj^{-4}/\kappa\cdot z\le2.70`$ (text: 3); quotient in (3.20) $`\ge2.00004`$ (text: 2) |
| Symbolic sweeps, degrees 8 and 10 | 40 random non-diagonal $`\lambda'`$ and 6 cases with a second large scale | order $`\ge1`$ after one sweep, $`\ge2`$ after two; same $`c_k`$ for $`\pm h`$; the steps $`l<s`$ alone give $`c_0\ne0`$, the limit has $`c_0=0`$ |
| Weight $`V_2`$ | two high pairs up to $`10^9`$; and the worst $`h`$ where the sets begin, low letters $`a,a,b,b`$, $`b\le6`$ | $`V_2\lvert P'\rvert\le21.2`$; the maximum decreases for $`b=2,\dots,6`$ |
| Question (g), all degrees at once (50 digits) | only mode 1 excited, five polynomials $`f`$, quadruples $`(a,3a+5,a+3,3a+4)`$, $`a\le1000`$ | $`(\kappa\cdot\omega-\text{main term})/(I_1^3\,\kappa\cdot z)`$ stays bounded and converges for $`a\to\infty`$ and for $`I_1\to0`$ (exception $`a=2`$, $`f_2\ne0`$, see F4) |
| The author's check in Section 11 | $`(2,11,5,10)`$, $`f=\pm y`$, $`I_1=0.01`$ | reproduced: $`-0.12683`$, $`-0.12746`$; (3.19) gives $`-0.12715`$ |

Numerical evidence is not proof; the verdict rests on the derivations.

## 7. Outside my part

I found no error in what I read there. In Lemmas 5.4(c), 5.5 and 6.5 I re-checked the use of my part: the cases of true and mirrored pairs, $`|k'|\ge6`$ and hence $`r\ge8`$ in (3) of Lemma 6.5, the constant $`\frac{0.45^2}4>\frac1{22}`$, and the terms which are called negligible. All of this is right, if (5.8) and (5.11) are given.

## 8. Limits of this audit

* Lemma 2.1 and Sections 4–12 are not audited here; I read only what is needed to judge the use of Sections 3.6–3.8.
* I did not optimize constants, and I did not check numbers which do not matter for the argument.
* I did not look at reports of other auditors.

## 9. Files

The programs and their outputs are in `checks/nls-interval-dirichlet-audit-2`. The main programs are `trees.cpp`, `bnf6.py`, `step0.py`, `quadruples.py`, `deg8.py`, `sweeps.py` with `run_sweeps*.py`, `full.py`, `mirrored.py`, `v2test.py`, `wtest.py`, `jump*.py`, `standing.py`, `check1552.py`.
