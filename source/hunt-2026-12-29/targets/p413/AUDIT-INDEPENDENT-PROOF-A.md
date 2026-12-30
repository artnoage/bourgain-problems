*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version of `INDEPENDENT-PROOF.md`, one file of 765 lines (sha256 9fc46ea454f73803c96d90a45c3b8b88ac07bdb5c5fba5832df3bcbe0d94c8fa); "l. n" means line n of that file. The published version is divided into five files and has other line numbers. All 17 findings are corrected in the published version (finding 5 by an explanation of the letters in 0.3 and in the proof of Lemma 4.1). The first item of finding 8 and findings 13 and 14 are corrected by the author in another way than proposed here: in the proof of Lemma 2.3 the iteration is made only for r_1 < r < r_2, so that (2.2) stays, and the N-approximants are defined with P_{2N} for every N. The programs are in `checks/independent-proof-audit-a`. sha256 of the original report: cee863c65f7758a9c5d647f9718c3e3d2078810bb49e9a364bfd1d3c7b22daf0.*

# Audit A of the second proof for P413: Sections 0 to 4 and Section 7

**Object.** The audited version of `INDEPENDENT-PROOF.md`, 167654 bytes, sha256 `9fc46ea454f73803c96d90a45c3b8b88ac07bdb5c5fba5832df3bcbe0d94c8fa` (checked). "l. n" means line n of this file. My verdict refers to this version. "My part" and "Part A" mean Sections 0 to 4 and 7, "Part B" means Sections 5, 6, 8 and 9, the subject of `AUDIT-INDEPENDENT-PROOF-B.md`.

**Verdict for my part as a whole: VALID WITH MINOR FIXES.** I found no gap. There are 17 slips. All are local, each has a short correction below, and none affects Theorem 1. Sections 5, 6 and 8 use the statements of my part as they are proved. One half-sentence of Proposition 5.1(b) is wrong as written, but it is never used (finding 15).

**What I did.** I re-derived every statement of my part line by line and gave a second derivation of Proposition 3.6 (Section 4 below). I checked the exponent inequalities of Sections 2 to 4 in exact arithmetic and tried to break the statements with examples and numerics (Section 5). I opened no other text on this question and no report of another agent.

## 1. Verdicts

VALID means that statement and proof are correct up to misprints. VALID WITH MINOR FIXES means that the statement or the proof needs a local correction, given in Section 2.

| Statement | Verdict | Findings |
|---|---|---|
| Section 0: Theorem 1 as the claim, (0.1), (0.2), constants | VALID WITH MINOR FIXES | 1 to 5 (presentation) |
| Lemma 1.1 | VALID | |
| Lemma 1.2 | VALID | |
| Lemma 1.3 | VALID | |
| Lemma 1.4 | VALID | |
| Lemma 1.5 | VALID WITH MINOR FIXES | 6 |
| Lemma 1.6 | VALID WITH MINOR FIXES | 7, only (d); (a), (b), (c) and (1.2) are correct as stated |
| Lemma 1.7 | VALID | 14 concerns the use of the approximants |
| Lemma 1.8 | VALID | |
| Lemma 1.9 | VALID | |
| Lemma 2.1 | VALID | |
| Proposition 2.2 | VALID | |
| Lemma 2.3 | VALID WITH MINOR FIXES | 8 |
| Remark 2.4 | VALID | |
| Lemma 3.1 | VALID | |
| Lemma 3.2 | VALID WITH MINOR FIXES | 9 |
| Lemma 3.3 | VALID WITH MINOR FIXES | 10 |
| Lemma 3.4 | VALID | |
| Lemma 3.5 | VALID | |
| **Proposition 3.6** | **VALID** | second derivation in Section 4 |
| Lemma 4.1 | VALID | 11 (a better bound should be stated) |
| Lemma 4.2 | VALID | |
| Proposition 4.3 | VALID WITH MINOR FIXES | 12 |
| Lemma 4.4 | VALID | 13 (misprint) |
| Lemma 7.2 | VALID | |
| Estimate (7.2) | VALID | |
| Lemma 7.3 (a) and (b) | VALID | |
| Proposition 7.1 | VALID WITH MINOR FIXES | 12, 14, 16, 17 |
| **Part A as a whole** | **VALID WITH MINOR FIXES** | |

The Cartan step of Section 1 (Lemma 1.4) has no holes; discs with holes occur only in Proposition 6.1, which belongs to Part B.

## 2. Findings

All findings are minor. "Presentation" means that no mathematics is touched.

1. **l. 30, missing list of constants (presentation).** The text refers to "the list in 0.5", but there is no 0.5. *Correction:* insert the ordered list given in 3(a) below.
2. **l. 38, missing reference (presentation).** "Reference in Section 10": there is no Section 10. Nothing is lost, because l. 729 proves what is needed. *Correction:* refer to Section 8.1.
3. **l. 10 and l. 751 (presentation).** "Targets 1, 2, 3" are not defined. *Correction:* delete or define them.
4. **l. 36, wrong pointer (presentation).** In arXiv:1811.09692v2 the facts (sa1) to (sa10) are in Section 4.1, not 4.2.
5. **Clashes of notation (presentation).** The letters $`m`$ (bound for $`f`$; scale), $`\tau`$ (exponent; sign), $`C_1`$ (l. 270 and l. 339), $`r_0`$ (Sections 6 and 7) and $`R`$ (range; operator in 6.1) each have two meanings. The worst place is l. 274: in $`l=[m^{\tau^2}]`$ the letter means the exponent, although $`\tau=\pm1`$ was fixed in l. 265.
6. **Lemma 1.5, l. 74.** The lemma is false if $`O`$ is disconnected, because $`F(\kappa,\cdot)`$ may vanish identically on the component that contains $`J`$. In all uses $`O`$ is a strip. *Correction:* "$`O`$ open and connected".
7. **Lemma 1.6(d), l. 83 to 89.** For $`(s,c,e)\in\mathrm{Sym}_\tau`$ we have $`\epsilon_\tau=0`$, the set is all of $`[-2,3]`$, and the inequality is false. Also, if $`\mathrm{Sym}_\tau`$ has only one point, the condition on $`\epsilon_0`$ in the proof is empty. *Correction:* add "$`(s,c,e)\notin\mathrm{Sym}_\tau`$" and take $`0<\epsilon_0\le\frac14`$; two points of $`\mathrm{Sym}_\tau`$ have distance 2. The lemma is never used with $`\epsilon_\tau=0`$: the uses have $`\epsilon_\tau\ge\lambda^{-1/2}`$, $`\lambda^{-2c_*}`$, $`cN^{-2}`$, $`cm^{-2}`$ or $`\lambda^{-c^\natural/2}`$.
8. **Lemma 2.3, l. 148 to 150.**
   - For $`l=0`$ the iteration leaves $`[r_1,r_2]`$ at $`r_1-1`$, which $`\rho(r_1-l)=\rho(r_1)`$ does not cover. *Correction:* write $`\rho(r_1-l-1)`$ there and in (2.2), and shorten clean intervals by $`l+1`$. The constant $`C`$ in the lemma absorbs this. For $`l\ge L_0`$ the text is right, since $`\lfloor l/2\rfloor+1\le l`$.
   - "$`[l+1,r]\setminus𝔯`$ is a union of at most $`k+1`$ intervals" is true for the complement of the $`k`$ covering intervals, not for the complement of $`𝔯`$.
   - l. 160: for $`l=0`$ the set $`𝔟`$ consists of the bad sites only.
9. **Lemma 3.2(b), l. 184 and 187.** The restriction $`\rho\le\rho_l^+-\kappa_l`$ appears only in a parenthesis of the proof. It belongs in the definition of "admissible", because part (a) counts only the eigenvalues in the window. With the lattice points as written, $`\lfloor5\nu_l/3\rfloor`$ of them remain in the upper interval. This exceeds $`\nu_l`$ for $`\nu_l\ge2`$, which may be assumed. (Or start the lattice at $`\frac34\rho_l^+`$.)
10. **Lemma 3.3, l. 189.** Step 3, Case 2 of Proposition 3.6 (l. 256) needs $`J_{i'}`$ to be clean for $`(Tx_0,\zeta_0-\lambda\epsilon e')`$ as well. This does not follow from "clean for $`(x_0,\zeta_0)`$" alone, because the point $`(x_1,\zeta_1)`$ in that definition may lie at the edge of the tolerance. The proof of Lemma 3.3 gives what is needed. *Correction:* add to the statement "the intervals $`I_{l_0'}(p)`$ near the ends of the $`J_i`$ are good for $`(x_0,\zeta_0)`$ itself".
11. **Lemma 4.1, l. 268.** The bound $`e^{3m^b}`$ is correct but slightly too weak for the convention in l. 333 as applied to boxes without interaction in l. 337, where one passes to approximants and Hilbert–Schmidt norms with the threshold $`\frac12e^{3N^b}`$. The proof gives more. *Correction:* state $`\|(𝒜_m^0)^{-1}\|\le C\lambda m^2e^{2m^{b_1}}\le e^{m^b}`$.
12. **Proposition 4.3(a), l. 293, and 7.2 Step 2, l. 683 to 685.** The interchange of coordinates replaces $`\zeta`$ by $`E-\zeta`$, so the set defined with $`|\zeta|\le C\lambda`$ is not literally invariant. *Correction:* require $`|\zeta|,|E-\zeta|\le C\lambda`$, or add that resonance forces both to be $`\le\lambda+3`$.
13. **Lemma 4.4, l. 307 (misprint).** $`P_m`$ must be $`P_{100m}`$, since $`|p|`$ goes up to $`100m`$.
14. **l. 103 together with l. 679.** In $`(y,\omega)`$ the second phase is $`y+\varphi+(n_2-\kappa)\omega`$ with $`|n_2-\kappa|\le3N+R`$. This is slightly outside the range $`[-3N,3N]`$ on which $`P_N`$ approximates $`v`$. *Correction:* use $`P_{2N}`$ there. Trivial.
15. **Proposition 5.1(b), l. 331 (Part B, interface).** "The same holds in the variables $`(y,\omega,E)`$ for the degree" cannot be true when $`|\kappa|`$ is larger than every fixed power of $`N`$, because $`\omega\mapsto\kappa\omega`$ mod 1 has $`|\kappa|`$ branches. *Correction:* restrict the half-sentence to $`|\kappa|\le2N+R`$. It is used only in 7.2 Step 1, for such $`\kappa`$.
16. **Proposition 7.1, l. 689 and 696.** "$`N`$ large" depends on $`x=\theta_1`$ through $`\|2x+\varphi-c_I\|`$. This is allowed by l. 618 and harmless (see 3(f)). *Correction:* write "for all $`N\ge N_0(\lambda,f,\varphi,x)`$" in the statement.
17. **l. 617 (trivial).** $`K`$ must be an integer. *Correction:* take the integer part in the definition instead of "we may assume" in l. 675.

## 3. Record of the check

### (a) Section 0

**Theorem 1 is the claim.** The order of the quantifiers is $`v,R,m,\eta,\varepsilon\to\lambda_0\to\lambda,\varphi\to\Omega_\varphi\to f\to`$ almost every $`(\omega,\theta_1)`$. $`\Omega_\varphi`$ is explicit. It depends on $`a=\min(\eta,\varepsilon/300)`$ and, for type II, on $`\varphi`$, but not on $`f`$ or $`\lambda`$. Only the null set depends on $`f`$ and $`\lambda`$, which the claim allows.

**Measure.** (0.1) removes at most $`202a`$ and (0.2) at most $`5a`$, so $`207a\le\varepsilon`$. For $`\kappa=0`$, (0.2) is the hypothesis $`\|\varphi-\frac12\|\ge\eta\ge a`$.

**Symmetries.**
- For $`\tau=1`$ the only possible symmetries are $`(1,\frac12,0)`$ (type II) and $`(-1,c_I,0)`$ (type I).
- If both occur, as for the cosine, the first is excluded by (0.2) for every $`\omega\in\Omega_\varphi`$. The second is treated in Section 6 and by a null set of $`\theta_1`$.
- If none occurs, $`\epsilon_1\equiv1`$ and nothing has to be excluded.
- For $`\tau=-1`$ there is always $`(1,0,0)`$, which is controlled by (0.1). There may also be $`(-1,c_e,0)`$. It matters only in Section 6, where $`v`$ is of type I; by Lemma 1.6(c) $`v`$ is then also of type II, and (0.2) controls it.

**Consistency with known extended states.** If $`v`$ is of type II and $`\varphi=\frac12+q\omega`$, then $`\psi(n)=(-1)^{n_1}\delta_{n_1-n_2,q}`$ solves $`H\psi=f(q)\psi`$. If $`v`$ is of type I, $`f=0`$ and $`2\theta_1+\varphi+p\omega\equiv c_I`$, then $`\psi(n)=(-1)^{n_1}\delta_{n_1+n_2,p}`$ solves $`H\psi=0`$. Theorem 1 excludes these cases, by (0.2) and by the null set (8.1).

**Order of the constants, free of circles.**
1. $`\delta=\frac1{100}`$, $`a`$, $`b=.95`$, $`\beta=.9`$, $`b_1=.91`$, $`c_1=\frac14`$.
2. $`c_v`$ from Lemmas 1.5 and 1.6(d); then $`c''=\frac18`$, $`c'=c_vc''/16`$, $`c_*=c'c_v/100`$.
3. $`C_0\ge10`$, absolute. It concerns only subsets of $`ℝ`$ of degree $`\le CL^4`$, so it does not depend on anything later. Then $`\tau=1/(100C_0)`$, $`\tau_2=1/(1000C_0)`$, $`c_2=3\tau_2`$.
4. $`\tau_1,\tau_4`$ small and $`C_1\ge4/\tau_4`$ large, from absolute degree constants; then $`c_3=\min(\frac1{2C_1},\frac{c_2}4,10^{-3})`$, $`c_4=\tau_4c_3/4`$, $`\tau_0=\tau_1c_2c_4/10`$; then the constants of Section 6; then $`\lambda_0`$.
5. Section 7: $`C_M\ge4/c_4`$, $`r_0=30`$, $`\nu=5`$, and $`N`$ large last.

The largeness conditions on $`\lambda`$ are astronomical; for example l. 282 needs $`m^{0.01}\ge6`$ for all $`m\ge(\log\lambda)^3`$. The theorem permits this.

### (b) Section 1

- **Lemma 1.1.** $`G-i\lambda S`$ is injective on a finite-dimensional space, hence invertible. The imaginary part of $`\langle u,g\rangle`$ gives $`\lambda\langle u,Su\rangle\le\kappa`$, so the absorbing term is a source of size $`(3\lambda\kappa)^{1/2}`$. The local inverses are not summed at all: each is used at one point $`p`$, and only $`\|u\|_\infty`$ is estimated. I get $`\|u\|_\infty\le4.95\,M(\lambda\kappa)^{1/2}`$; the text has 7.
- **Lemma 1.2** follows from $`s_{j+k}(X)\le s_j(X_2)+s_{k+1}(X_1)`$ and $`s_{k+1}(X_1)=0`$.
- **Lemmas 1.3 and 1.4.** The constants are right ($`28e<80`$, $`\log\frac73>\frac12`$). The identity $`1/F(z_1)=\det(1-i\lambda1_{𝔅}𝒜(z_1)^{-1})`$ gives the lower bound at $`z_1`$.
- **Lemma 1.6.** Equal smallest periods give $`|s|=1`$, equal means give $`e=0`$. For (d) one divides by $`\epsilon_\tau`$; the family extends continuously to $`\epsilon=0`$ with the value $`\tau v'(s_0x+c_0)(s'x+c')-e'`$, which is never identically zero. So Lemma 1.5 applies to a compact family. Finding 7 is the only defect.
- **Lemma 1.7.** Fourier cut-off at $`C'N^2`$ and Taylor degree $`C''N^3`$ suffice. The size of the coefficients plays no role, because only the degree enters semialgebraic complexity.
- **Lemmas 1.8 and 1.9** are correct as stated.

### (c) Section 2

The estimate holds for all $`\zeta\inℝ`$ and all $`L\ge L_0`$, with no missing range.

- **$`L_0\le L\le\lambda^{c_*}`$ (level 0).** By (0.1) at most $`C`$ sites are bad, so $`U\le C\log\lambda\le CL^{1/3}`$. The Cartan step then gives measure $`\le e^{-cL^{0.61}}\le e^{-L^{1/4}}`$. The good point $`z_1`$ exists because $`\lambda^{c_*-16c'}\ll\lambda^{-2c'}`$.
- **$`L>\lambda^{c_*}`$.** The scales are $`l_0=[L^{\tau^2}]`$ and $`l_1=[L^\tau]`$. The good point exists because $`\tau/4>\tau^2`$. The loss is $`U\le L^{2\tau}\ll L^b`$.
- **Induction.** At each $`L`$ the order is (a), (b), (c), using only smaller scales. The rate $`\gamma_L=\frac12(1+L^{-1/2})\log\lambda`$ decreases, so (c) reproduces itself.
- **Uniformity.** Energies in gaps or at band edges need no separate treatment. $`\omega`$ enters only through $`a`$.

### (d) Section 3

**Are flat resonances really excluded?** Yes, in this form: if all translated distances (3.5) satisfy $`\epsilon_{jk}\ge e^{-m^{1/2}}`$, then the two families cannot agree up to $`e^{-2m^{0.9}}`$ on a set of measure $`\ge\sigma_m`$. Agreement up to $`e^{-m^{1/2}}`$ is not excluded and cannot be. At distance $`\epsilon`$ from a symmetry the families agree up to $`C\lambda\epsilon`$ for all $`x`$, and up to $`\epsilon`$ near critical points of $`v`$, on a set of measure at least about $`1/\lambda\gg\sigma_m`$. So $`e^{-m^{1/2}}`$ is the threshold for the distance to a symmetry, not for the agreement. The text claims only the correct statement, and Lemmas 4.2 and 4.4 use only this.

**The descent.** The step from $`l`$ to $`l'=[l^{1/2}]`$ is correct. It rests on three inequalities:
- $`|X|/(2\nu_l^2)\ge\sigma_{l'}`$, because $`5l^{\tau_2}\le\frac12l^{3\tau_2/2}`$;
- $`w(l')/(200\nu_l^2)\ge4l'^\beta`$, because $`0.998-0.004>0.9`$;
- $`\vartheta_l\ge\vartheta^O_{l'}`$, because $`5l^{\tau_2}\le l'^{1/2}`$.

It ends at a scale in $`[\lambda^{c_*/2}-1,\lambda^{c_*}]`$, which is above $`L_0`$. There Step 1 is a direct computation with the diagonal entries. Nothing accumulates, because each scale has its own fixed thresholds. Nothing is lost at the initial scales, because Step 1 covers every $`l`$ from $`L_0`$ to $`\lambda^{c_*}`$.

**Uniformity.** The statement is uniform in $`\zeta_0,x_0,s,c,e`$. $`\omega`$ enters only through $`a`$: in the number of bad centres, and in $`\|(k-j)\omega\|\ge a(300l)^{-1-\delta}`$.

**Attempts to break it.**
- *$`s=0`$.* Then $`\epsilon_\tau=1`$, and the claim is that one eigenvalue family is not flat. At the bottom this is the sublevel estimate for $`v`$.
- *$`s`$ close to $`\pm1`$.* This is the D-state. Dividing the diagonal factors by $`\epsilon`$ is what makes the estimate uniform as $`\epsilon\to0`$ (see Section 4).
- *Energies in gaps.* There are no eigenvalues in the window, $`ℛ=1`$, and no state exists.
- *$`v`$ close to a function of smaller period.* Only $`C`$, $`c_v`$, and hence $`\lambda_0(v)`$, get worse. The theorem is for fixed $`v`$.
- *Double resonances inside one interval.* The mixed factors in (3.4) are small. This is Case 2, which gives an O-state with $`\hat\tau=-1`$ and $`\epsilon_{jk}\ge l^{-2}`$ by (0.1).

### (e) Section 4

- **Lemma 4.1.** $`𝒵`$ is a union of at most $`4m+3`$ open intervals. On its closure $`T_2-(E-\zeta)`$ has a good inverse by non-resonance; outside $`𝒵`$ the matrix $`T_1-\zeta`$ has one. Since $`\mathrm{Im}\,T_a\le0`$, passing above $`𝒵`$ and below its complement keeps both norms $`\le2M`$. The spectrum of $`T_1`$ is inside $`\Gamma`$ and that of $`E-T_2`$ is outside. The decay follows from Lemma 2.3 with rate $`\frac{19}{10}\gamma`$ and a loss $`m^{0.96}`$, which leaves $`\frac95\gamma`$ for $`|p-q|\ge m/4`$.
- **Lemma 4.2.** The absorbing layers force approximate null vectors to be small near the ends, so they give approximate eigenvectors of clean intervals. The number of data ($`e^{7l_0(m)}`$, or $`\lambda^{1/2}`$ for small $`m`$) is absorbed by passing from $`\varsigma_m`$ to $`\sigma_m`$.
- **Proposition 4.3(a).** The hypotheses of [BK, Theorem 5.1] are satisfied for every $`\omega`$ with (0.1). $`𝒮'`$ is closed and has degree $`\le m^C`$. A segment of length $`\ge4\varsigma_m`$ in $`𝒮'`$ would lie in a tube, because $`3e^{-m^{1/2}}<4e^{-m^{1/2}}`$. Finally $`4\varsigma_m<a(2N)^{-1-\delta}`$ for $`N\le\varsigma_m^{-1/2}`$, because $`\varsigma_m^{0.495}`$ is small compared with $`a`$. Parts (b) and (c) are Lemma 4.2 with $`s=\pm1`$.
- **Lemma 4.4.** $`𝒢^1`$ gives an O-state with $`\tau=-1`$ and $`(s,c,e)=(1,0,0)`$. $`𝒢^2`$ and $`𝒢^3`$ give D-states with $`\epsilon=0`$, $`s'=0`$, $`c'=(1+|\hat e|)^{-1}`$, $`e'=-\hat ec'`$. The eigenvalue separation $`(C\lambda)^{-3n}`$ for Jacobi matrices is correctly proved, so the passage to approximants is allowed.

### (f) Section 7

- **Lemma 7.2.** If the slopes filled an interval of length 1, the difference of two sections would oscillate by at least $`\frac34h^2/B`$, which contradicts $`2\eta_\flat`$. The position argument gives $`|A|\le800/K`$.
- **Lemma 7.3(a).** All sets are semialgebraic, so the selections are $`C^1`$ off a null set. The area formula and Sard's theorem give the upper bound $`B\varsigma'`$. For the lower bound, $`\det(\omega+Dc)`$ is a monic quadratic polynomial in $`\omega`$, so its $`L^1`$ norm on an interval of length $`L`$ is at least $`L^3/16`$.
- **(7.2).** The induction on the dimension is correct.
- **Lemma 7.3(b).**
  - *Step 1:* the oscillation of $`c_e`$ is at least 7.
  - *Step 2:* the layers are complete, because $`d\le\varsigma'`$.
  - *Step 3:* the volume of a cylinder is at least $`\frac14K^{-2\nu-3}t`$, and $`m_1a_0\approx\frac14K^4`$ beats $`2B`$. So two cylinders overlap in volume at least $`K^{-4\nu-8}t`$.
  - *Step 4:* an axis of the first cylinder stays within $`\frac38t`$ of the second cylinder along a segment of length $`K^{-5\nu-12}`$.
  - *Step 5:* the horizontal segment has length at least $`\frac12K^{-(8\nu+22)}\gg\varsigma'`$, which contradicts (7.1).
- **Exceptional pairs.** There are at most $`BK`$.
- **Directions close to the diagonals.** Pairs with $`|k_1\mp k_2|\le P_1`$ outside $`𝒦_0`$, $`𝒫_0`$ cost $`BP_1/K`$. The at most $`B`$ values in $`𝒦_0,𝒫_0`$ cost $`BMe^{-M^{1/2}}`$. I re-derived both congruences, also when the coordinates are interchanged: the errors are at most $`4.5e^{-M^{1/2}}<6e^{-M^{1/2}}`$.
- **Box of size $`M`$.** Freezing the energy and the frequency is allowed, because $`K\ge e^{2M}`$.
- **Sum of the measures.** It is $`\le e^{-(\log N)^2}`$, because $`M^{c_2}\ge\frac12(\log N)^4`$.
- **Is anything lost because $`N`$ large depends on $`\theta_1`$?** No. Fix $`x=\theta_1`$ (for type I with $`2x+\varphi-c_I\notinℤ`$). Then Proposition 7.1 holds for $`N\ge N_0(x)`$, the measures are summable, and Borel–Cantelli gives a null set of $`\omega`$ for this $`x`$. The set $`𝔅`$ is Borel, so Fubini gives a null set in $`(\omega,x)`$. Only the at most two $`x\in[0,1)`$ with $`2x+\varphi-c_I\inℤ`$ are excluded.

## 4. Second derivation of the most critical step (Proposition 3.6)

This derivation goes upwards in the scale and uses lower bounds at one point. It does not use Lemma 3.5, the pigeonhole steps or the argument by contradiction. It uses only Lemmas 1.3, 1.6(d) and 3.1 to 3.4.

**Notation.** $`X_l=[x_0-\varrho_l,x_0+\varrho_l]`$, $`\varrho_l=\frac12r_l`$. *O-data* satisfy (O1), (O2); *D-data* satisfy (D1) with $`0\le\epsilon<\vartheta_l`$. Let
```math
S_O=\{x\in X_l:\min_{a,a'}|E_a(x)+\tau E'_{a'}(sx+c)-\lambda e|\le e^{-2l^\beta}\},\qquad S_D=\{x\in X_l:|ℛ_\epsilon[p_J](x)|\le e^{-l^\beta}\}.
```
Proposition 3.6 says exactly that $`P(l)`$ holds for all $`l\ge L_0`$, where $`P(l)`$ means $`|S_O|<\sigma_l`$ for all O-data and $`|S_D|<\sigma_l`$ for all D-data.

**(A) One-point principle.** Let $`\log|F|\le U`$ for $`|x-x_0|<8\varrho_l`$, $`|F|\le e^{-V}`$ on $`S\subset X_l`$, and $`|F(x_1)|\ge e^{-q_1}`$ for *one* $`x_1\in X_l`$. Lemma 1.3 gives
```math
\log\frac{80\varrho_l}{|S|}\ \ge\ \frac{U+V}{2(U+q_1)}.
```
For O-data let $`F`$ be the product of all factors; then $`V=2l^\beta-U_l\ge l^\beta`$. For D-data let $`F=ℛ_\epsilon[p_J]`$ and $`V=l^\beta`$.

**(B) Scales $`L_0\le l\le\lambda^{c_*}`$.**
- *D-data.* For $`x_1`$ outside a set of measure $`Cl^2\lambda^{(2c_*-1/4)c_v}+Cl\lambda^{-c_v/4}\ll|X_l|=\lambda^{-c_v/32}`$ all factors of $`ℛ_\epsilon[p_J](x_1)`$ are at least 1 in modulus. So $`q_1=0`$ and $`\log(80\varrho_l/|S_D|)\ge cl^\beta/\log\lambda\ge cl^{0.56}`$. Hence $`|S_D|<\sigma_l=e^{-l^{1/2}}`$.
- *O-data with some $`\epsilon_{jk}<\vartheta_l`$.* Step 2a of the text maps $`S_O`$, by a translation, into $`S_D`$ for D-data at the same scale. The factor $`\epsilon^{-\nu_l}\le e^{l^{0.51}}`$ is harmless.
- *O-data with all $`\epsilon_{jk}\ge\vartheta_l=\lambda^{-1/2}`$.* Outside a set of measure $`Cl^2\lambda^{-c_v/2}\ll|X_l|`$ we have $`|\lambda(v(x+j\omega)+\tau v(sx+c+k\omega)-e)|>5`$ for all $`j,k`$. So all factors are at least $`5-2-2=1`$ in modulus, and $`q_1=0`$ again.

**(C) Scales $`l>\lambda^{c_*}`$, with $`P(l')`$ known, $`l'=[l^{1/2}]`$.**
- *D-data.* Take the pieces $`J_i`$ of Lemma 3.3.
  - Apply $`P(l')`$ to each $`J_i`$ as D-data, with the larger polynomial $`p_i^+`$ of Case 1. Apply it to each pair $`i\ne i'`$ as O-data with $`\hat\tau=-1`$, $`\hat s=1+\epsilon s_0s'`$, $`\hat c=\epsilon s_0c'`$, $`\hat e=\epsilon e'`$. For these pairs (0.1) gives $`\epsilon_{jk}\ge l^{-2}`$.
  - These are at most $`2\nu_{l'}^2`$ data, and $`2\nu_{l'}^2\sigma_{l'}<|X_l|=e^{-4l_0(l)}`$. So one point $`x_1\in X_l`$ is good for all of them.
  - At $`x_1`$ we get $`|ℛ_\epsilon[p_{J_i}]|\ge e^{-2l'^\beta}`$ after division by the bounded factors, and every mixed factor is at least $`e^{-2l'^\beta}`$. By (3.4), $`|ℛ_\epsilon[\hat p](x_1)|\ge e^{-4\nu_l^2l'^\beta}\ge e^{-l^{0.46}}`$.
  - Since $`|ℛ_\epsilon[p_J]-ℛ_\epsilon[\hat p]|\le e^{-\gamma w(l')/60}`$ with $`w(l')\approx l^{0.499}`$, (A) gives $`\log(80\varrho_l/|S_D|)\ge l^{0.43}\gg l^{c_2}`$.
- *O-data with some $`\epsilon_{jk}<\vartheta_l`$.* Step 2a, as in (B).
- *O-data with all $`\epsilon_{jk}\ge\vartheta_l`$.* The pairs of pieces of $`J_1,J_2`$ are O-data at scale $`l'`$, because $`\vartheta_l\ge\vartheta^O_{l'}`$. So one $`x_1\in X_l`$ is good for all of them. By Lemma 3.3 every factor at $`x_1`$ is at least $`\frac12e^{-2l'^\beta}`$, so $`q_1\le3\nu_l^2l'^\beta\le l^{0.46}`$, and (A) gives $`|S_O|<\sigma_l`$ as before. $`\square`$

**Uniformity as $`\epsilon\to0`$, checked independently.** Since $`Tx-x=\epsilon s_0(s'x+c')`$,
```math
K_\epsilon[p](x;z)=\int_0^1\big[s_0(s'x+c')\,\partial_xp-\lambda e'\,\partial_zp\big]\big(x+t(Tx-x);\,z-t\lambda\epsilon e'\big)\,dt .
```
So $`K_\epsilon`$ is linear in $`p`$ and bounded by the $`C^1`$ norm of $`p`$, uniformly in $`\epsilon\in[0,\vartheta_l)`$. The difference $`p_J-\hat p`$ is $`\le e^{-\gamma w(l')/3}`$ on a real interval, hence small in $`C^1`$ by two constants. No factor $`\epsilon^{-\nu}`$ appears, which is the point where a naive argument would fail.

Only the strict inequality $`|S|<\sigma_{l'}`$ passes from $`l'`$ to $`l`$, so nothing accumulates. This confirms Proposition 3.6 with the thresholds of the text.

## 5. Attempts to break the statements

**Examples.**
- *Lemma 7.3(a).* A thin neighbourhood of the hyperboloid $`|y|^2=r^2+A^2\omega^2`$, $`A\sim K`$, satisfies (7.1) and contains lines with all directions $`|k'|=A`$. So $`𝔇`$ can contain curves; this agrees with (a) and (b).
- *Exceptional $`u`$.* Surfaces ruled by the lines $`(u\omega+g(w),\,w\omega+c_2(w))`$ with fixed $`u`$ show that exceptional $`u`$ really can occur. So $`𝒦_0`$ and $`𝒫_0`$ are needed.

**Numerics (evidence, not proof).** The scripts are in `checks/independent-proof-audit-a`.
- *Algebra of Section 3 and (4.2).* (3.2), (3.3), (3.4) and the residue formula (4.2) hold up to rounding (relative errors between $`10^{-9}`$ and $`10^{-16}`$). In 60 random cases with $`m=8`$ the spectra lie on the correct sides of $`\Gamma`$.
- *Lemmas 1.1 and 1.3.* No violation in 400 and 300 random cases.
- *Section 2.* For the cosine with $`\lambda=20`$, $`L\le40`$ the probability of a large inverse decays exponentially at $`E=0`$, at the top edge, in the largest gap and at a typical energy. The measured decay rate is at least $`0.64\log\lambda`$ (claimed: $`0.5\log\lambda`$).
- *Flat resonances.* A search over 1500 parameters for each of 4 potentials found nothing flatter than triple zeros of the function in Lemma 1.6(d).
- *Transition near a symmetry (cosine, $`m=12`$, $`\lambda=15`$).* On the tubes the resonance holds for all sampled $`x`$. At distance $`\epsilon=10^{-2},10^{-3},10^{-4}`$ in $`c`$, the fraction of $`x`$ with a resonance closer than $`\epsilon`$ is $`0.12`$ to $`0.16`$, and it is about ten times smaller for $`\epsilon/10`$. So $`\epsilon`$ is the natural scale, as in the normalised resultants.
- *Double resonance.* With an exact resonance at distance 5 ($`\lambda=200`$) the clusters and the resultants of the long interval and of its pieces agree as in Lemma 3.3 and Step 3.
- *Exponents.* All exponent inequalities of Sections 2 to 4 and of my second derivation hold in exact rational arithmetic for the tested $`C_0\in[10,10^6]`$ and $`c_v\in[10^{-3},1]`$.

## 6. The interface with Part B

I compared every place where Part B uses a statement of Part A.

- **Section 5.**
  - l. 337 uses Lemma 4.1, Proposition 4.3(b) and (0.2) (see finding 11).
  - l. 339, 374 and 376 use Lemma 1.6(d) with $`\epsilon_1\ge cN^{-2}`$ or $`\epsilon_\tau\ge\lambda^{-c^\natural/2}`$.
  - l. 355 uses Proposition 4.3(a) with $`\tau=1`$, $`m=M_0`$, and $`N\le\varsigma_{M_0}^{-1/2}`$ holds.
  - l. 383 to 387 use Lemmas 1.1 and 1.4.
- **Section 6.**
  - l. 403 uses (1.2); l. 437 and 445 use Lemma 1.2; l. 462 and 468 use the function $`h`$ from the proof of Lemma 1.3.
  - l. 484, 486, 504 and 606 use Lemmas 1.6(c), 1.6(d) and 1.8.
  - l. 514 to 520 use Proposition 2.2(b), the proof of Lemma 3.1, and Lemma 1.9. The inner pieces are neatly cut at scale $`m_x`$ and have admissible lengths.
  - l. 533 and 556 use Lemma 2.3, with $`|V_1|\le g\le\lambda^{-3l_*}`$ in l. 556.
  - l. 544 and 546 use Lemma 4.4 with $`6g\le e^{-m_x^{b_1}}`$, and Proposition 4.3(a) with $`\tau=-1`$, $`E=0`$.
  - l. 567 uses Proposition 4.3(a) with $`\tau=1`$, $`E=0`$. In l. 544 and 567 the points are outside the tubes by (0.1), (0.2), (5.2) and (6.11).
  - l. 593 to 610 use Lemma 4.4 at all scales from $`L_0`$ to $`m_x`$; the translated intervals lie in $`I_{100l}`$, as required.
- **Section 7** uses Proposition 5.1(b) for the larger set defined by approximants, as announced in l. 333, and only for $`|\kappa|\le2N+R`$ (finding 15).
- **Section 8.** l. 739 uses Proposition 4.3(a) with $`m=M`$ and $`N^{30}\le\varsigma_M^{-1/2}`$, and Proposition 5.1(b) with $`N^{30}\le e^{M^{c_4}/4}`$. Both hold because $`C_M\ge4/c_4`$. l. 721 to 725 use Proposition 7.1 as stated.

In each case the hypotheses are satisfied and nothing stronger than the proved statement is used.

## 7. The theorem taken from [BK]

I compared the quotation in 0.4.2 with Theorem 5.1 and Remark 5.2 of arXiv:1811.09692v2 (24 December 2018). It is faithful. $`𝒜`$ is closed, the condition on segments is the same, the bound is $`(\deg𝒜)^CC'_\omega N^{3/4+3\delta}`$, and $`C'_\omega`$ is bounded in terms of the Diophantine constant. I also re-derived the proof given there and found no error. In its main step, four different lattice points with $`p_2-p_1=p_4-p_3`$ in a piece between two convex graphs force a segment in $`𝒜`$. My derivation of this does not even need the condition on the tangent direction.

## 8. What I did not check

- The proofs in Sections 5, 6, 8 and 9 (Part B). I read them completely, but only for the interface.
- The journal version of [BK]; I used arXiv v2.
- The classical facts (sa1) to (sa9), which I took as quoted.
