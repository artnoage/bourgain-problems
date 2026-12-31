*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the note. No human has checked it. The report is about the first version of `RESULT-SECOND-MOMENT.md`; the corrections are made in the present version. The programs are in `checks/moment-audit`. sha256 of the original report: e221d99a8e2bd0c9a09fb336bf8f9324c6df5fba479ee38b58d79fa14273afd8.*

*Display version of 31 December 2026: the formulas are written in the form that GitHub shows without damage. The content is unchanged.*

# Audit of RESULT-SECOND-MOMENT.md

30 December 2026. Object: the first version of `RESULT-SECOND-MOMENT.md`, sha256 5fffa1f97bcdfd156ec87129afc6bc59b83e1417ccc781c4f725917441c3b7a6 (checked at the start and at the end).

**What I did.** I read the whole note line by line and re-derived every lemma, proposition, theorem, corollary and remark by hand, three times, and then compared my derivation with the text once more. I ran six small numerical tests. I read the literature of Section 7.3 at the quoted places. I did not look for reports of other referees or helpers. As instructed, I did not check the proofs of the companion notes [V1] and [G], only what is quoted from them.

**Result.** The mathematics is correct as it stands. I found no gap, no wrong constant, no constant that is used before it is chosen, and no sentence that is stronger than what is proved. All findings concern references, credit and wording. No attempt to break a theorem succeeded.

**Condition.** Theorems 1 and 2 and Corollaries 1 and 2 rest on [V1, Lemma 3] in case (A), and on [G, Propositions 1 and 2] in case (B). If one of these fell, the corresponding case would fall with it. Theorem 3 and Proposition 2 depend on neither note.

## 1. Verdicts

| Item | Verdict |
|---|---|
| Trivial bound (Sections 0 and 4.5) | VALID |
| Reduction to $`\varepsilon=1`$ (Section 1) | VALID |
| Proposition 1 | VALID |
| Lemma 1 | VALID |
| (3.1)–(3.4) and Lemma 2 | VALID |
| Theorem 1, with "Fixed scale" and the tail of $`C_V`$ | VALID |
| Corollary 1 | VALID |
| Corollary 2, with (0.4), (a), (b) | VALID |
| Theorem 2 | VALID |
| Proposition 2 | VALID |
| Theorem 3(a) | VALID |
| Theorem 3(b), both cases | VALID |
| Remarks in Section 6; Sections 7.1 and 7.2 | VALID (Remark (ii) and 7.2 as the informal arguments they claim to be) |
| Sections 7.3, 7.4, reference list | VALID WITH MINOR FIXES |
| **The whole note** | **VALID WITH MINOR FIXES** (F1–F4 below; none touches a proof) |

## 2. Findings

**F1. Missing reference (7.3 and reference list). Minor.** The closest earlier bound for all times is the theorem of Bourgain and Wang. It is quoted through [B06, Theorem 3.1], correctly, but the original paper is not in the list. I found no open copy of it, so the note should say that it is quoted. Corrected text:

- 7.3: "Bourgain quotes a theorem of Bourgain and Wang [BW07] for $`D=1`$: …"
- List: "[BW07] J. Bourgain, W.-M. Wang, *Diffusion bound for a nonlinear Schrödinger equation*, in: Mathematical Aspects of Nonlinear Dispersive Equations, Ann. of Math. Stud. 163, Princeton Univ. Press, 2007, 21–42, doi:10.1515/9781400827794.21. Quoted from [B06, Theorem 3.1]."
- First line of the list: "All were read at the place cited, except [FSW] and [BW07], which are not openly available and are quoted from [GYZ] and [B06], and the paper of Fishman, Krivolapov and Soffer mentioned in 7.3."

**F2. Incomplete credit for solutions localized for all times (7.3, "For special data, and under smallness assumptions …"). Minor.** The sentence names Bourgain–Wang, Liu–Wang and Geng–You–Zhao. The first results are missing. [CSZ, Section 1] and [CSW, Section 1.1] describe the theorem of [FSW]: with high probability and for weak nonlinearity, super-exponentially localized data stay on invariant tori. The note cites [FSW] only for a conjecture. [BW, Section 1] quotes earlier time-periodic solutions of Albanese, Fröhlich and Spencer. Corrected text:

> For special data, and under smallness assumptions, there are solutions that stay localized for all times. For random $`V`$ the first result is due to Fröhlich, Spencer and Wayne: with high probability and for weak nonlinearity, data that decay super-exponentially stay on invariant tori ([FSW], as described in [CSZ, Section 1] and [CSW, Section 1.1]). Time-periodic solutions were found by Albanese and Fröhlich and by Albanese, Fröhlich and Spencer (as quoted in [BW, Section 1]), quasi-periodic ones by Bourgain and Wang [BW] and by Liu and Wang [LW]. For quasi-periodic $`V`$ see [GYZ, Theorem 1].

**F3. Dependence of the constants in case (B) (Theorem 1). Wording only.** Theorem 1 says that $`c,s_0,C_0`$ depend only on $`p,D,\varepsilon,\rho`$. Section 1 adds "and on the constants in (LOC)". Both are right once $`C_{\rm loc},g`$ are fixed. Add to Theorem 1: "In case (B) we fix, for given $`D,\varepsilon,\rho`$, constants $`C_{\rm loc},g`$ for which (LOC) holds; so constants that depend on them depend only on $`D,\varepsilon,\rho`$."

**F4. The companion note [G] disagrees with this note about [CSW]. Minor, to be fixed in [G].** [G, Section 0, "Known results for long finite times", and its reference section] says that the paper of Cong, Shi and Wu is "not openly available, known to me only from the description in [MSWZ, Section 1]". The publisher's page shows the full text with Theorem 1.1 (read on 30 December 2026), and the present note describes the theorem correctly. Use the present description in [G] as well.

**F5. Related work that could be mentioned. Optional.**

- Fishman, Krivolapov and Soffer (arXiv:0901.4951v2, Section 1) already name the case that Corollary 2 leaves open: spreading "in a few fixed number of spikes that hop randomly to infinity. In this case, the nonlinear term is always relevant. It is this (possible) process that makes the proof of localization in the nonlinear case so elusive." See also S. Aubry, *Diffusion without spreading of a wave packet in nonlinear random models*, arXiv:2212.05771v1 (heuristic and numerical).
- Lemma 2 is a version, for dependent sites, of Kesten's estimate that long paths in first-passage percolation have a passage time proportional to their length. It is quoted in Auffinger, Damron and Hanson, *50 years of first passage percolation*, arXiv:1511.03262v2, proof of Theorem 4.6 (Kesten 1986, Proposition 5.8).
- [MLL, Definition C.5] allows failures of non-resonance on a small part of every path. This is related to the use of $`𝖳`$.
- For the case $`a=1`$: Baldwin, Ehrenberg, Guo and Gorshkov (arXiv:2208.05509v1) leave the threshold $`\alpha=1`$ open for random weak bonds: "It could be that an a.a. bound with arbitrarily small velocity holds for $`\alpha=1`$, but we have not succeeded in proving so." Theorem 3(b) with $`a=1`$ settles the analogous one-particle question for strong fields.

**F6. Two half-sentences that would help the reader. Optional.** In 4.2, say that sum and time integral can be exchanged because $`\Delta F`$ is bounded and $`\sum_bm_b\le n_1\nu`$; now this stands only in the remark after Section 5. In 4.4, say that for negative $`k`$ the bound is trivial with $`C=e^4`$.

## 3. Record of the re-derivation

**(a) Proposition 1.**
- "Good" is a condition on $`H_b`$ only, so it depends only on $`V`$ in $`\Lambda_R(b)`$.
- (G): by [G, (2.6)] it fails with probability at most $`Cn^2\gamma_0=Cn^{-2}`$.
- Case (A): the parameters are literally [V1, (4.1)] with $`\mu=s`$, and the box, $`n`$ and $`m`$ are the same. [V1, Lemma 3] gives (L), and (N) for all $`k`$ with $`0<|k|_1\le m`$. Its error $`\exp(-c(\log\frac1s)^{2/3})`$ is smaller than every power of $`R`$, because $`R\le C(\log\frac1s)^{5/3}`$.
- Case (B): $`K\ge3`$ gives $`R\le\frac{40}gK^2\log\frac1s`$. The three hypotheses of [G, Proposition 2] ($`m\ge2`$, $`R\ge C_*m^2\log R`$, $`\kappa\le R^{-C_*m^2}`$) hold. Its condition $`|x_i-b|\le R/2`$ covers (N), since $`(2K+1)r\le4(K+1)r=R/2`$. $`C_*`$ depends on $`A=2D`$ and not on $`c_0`$, and $`c_0`$ is chosen afterwards. (L) follows from (LOC) and Chebyshev's inequality with $`Cn^{5/2}\theta`$.

**(b) Lemma 1.**
- *Form.* The current is $`-i\sum[\varphi_i(b)\varphi_l(x)-\varphi_l(b)\varphi_i(x)]\bar a_ia_l`$, which is antisymmetric under the swap $`a\leftrightarrow\bar a`$.
- *Resonances.* $`J_j^*=-J_j`$ forces $`(J_j)_{\alpha\alpha}=0`$. Then $`U_j^*=U_j`$, because $`f_{-k}=-f_k`$, and $`J_{j+1}^*=-J_{j+1}`$, because $`\bar h_i=h_i^*`$. So no resonant term appears at any order. The only frequencies that occur are the combinations $`\sum_ik_iE_i`$, because the potential $`\lambda|u|^{2p}`$ is itself a polynomial in the $`a_i,\bar a_i`$.
- *Number of steps.* $`U_0,\dots,U_K`$ need only $`k=\alpha-\beta\neq0`$ with $`|k|_1\le2q_K=m`$ and centres in $`𝒩_K`$, which is exactly (N). Step 0 uses only (G).
- *Equation.* $`(-i)(-i)=-1`$ gives $`\frac d{dt}U_j=-J_j+J_{j+1}+ℱ_j+𝒢_j`$, and the sum telescopes to (2.10).
- *Far modes and boundary.* If $`i\in𝒩_j`$ and $`l\notin𝒩_{j+1}`$, the centres are more than $`2r`$ apart, so one factor is at most $`\theta`$ at every point; this gives (2.8). In $`e_i`$ the points $`y'`$ are different and at distance $`R+1`$, and $`|y-x_i|\ge r`$; this gives (2.4).
- *Local norm.* All polynomials have bidegree $`(q_j,q_j)`$, $`q_j\ge1`$. One factor $`m_b`$ is kept and the others are bounded by $`n_1\mu`$. Therefore only the norm near $`b`$ appears.
- *Constants.* $`\|U_j\|(n_1\mu)^{pj}\le\frac{2n}{\gamma_0}\Gamma^j`$, $`C_U=4n/\gamma_0`$ and $`\delta`$ are correct, and $`C_2`$ depends only on $`p,D`$.

**(c) Section 3 and Lemma 2.**
- (3.1)–(3.4) are correct. In (3.3) all good points after the last visit to $`|y|<d_0+R+1`$ are active.
- "Black" depends on $`\Lambda_{4R+1}(\ell z)`$, and $`4\ell=8R+4>2(4R+1)`$, so events at coarse distance at least 4 are independent.
- The greedy selections cost $`7^D`$ and $`5^D`$. The union over paths gives $`(4D\,p_D^{1/(2\cdot7^D)})^{N+1}=e^{-2(N+1)}`$, with sum at most $`e^{-k}`$.
- On the good event more than half of the $`N+1`$ coarse points are white. The selected boxes $`Q'`$ are disjoint. The path must leave each of them because $`|x|>3\ell`$, and it meets at least $`\ell`$ good points different from 0 in each. With $`|x|\le\ell(|z|+1)`$ this is the claim.
- *All $`s`$ at once.* For $`s_i=2^{-i}`$, $`2R_i+1\le3i^2`$ and $`\frac{y+i^5}{3i^2}\ge\frac13\sqrt y+\frac16i^2`$ give a summable bound and $`ℙ(C_V>y)\le Ce^{-\sqrt y/3}`$. For $`s_{i+1}<s\le s_i`$, (0.2) holds with $`s_i`$. The change of $`c`$ to $`c/3`$ suffices, because $`2^{-4/3}`$ and $`2^{-3/2}`$ exceed $`\frac13`$. The only random quantity is $`X_*^{(i)}`$, so $`C_V`$ does not depend on $`q,\lambda,d_0,u,t,s`$.

**(d) Section 4.**
- $`H`$ is bounded, so $`u\in C^1(ℝ;\ell^2)`$. With a bounded weight, (4.1) is an absolutely convergent summation by parts. Only active points $`b`$ occur, so nothing is used about $`u`$ in $`|x|<d_0`$.
- (4.2) uses $`p-\frac14\ge\frac p2+\frac14`$.
- (4.4): with $`a=qD(R+1)`$, $`W_N(b)\le(1+\frac1q)W_N(y)`$, and $`(1+\frac1q)^{q-1}\le e`$ for every real $`q\ge1`$. Hölder's inequality gives $`qA_3\nu Y_N^{q-1}`$.
- The argument at the maximum point $`t'\le t`$ needs (0.2) on all of $`[0,t]`$, as assumed. The limit $`N\to\infty`$ is monotone. Finiteness of $`X_q(t)`$ is a result, not an assumption.
- The thresholds for $`s`$ and the constants do not depend on $`q`$. The explicit factor $`q`$ is the only dependence.
- The bookkeeping gives $`C_D=2D\,5^D`$ and $`C_0=13D+1`$. In 4.3 the factor 4 leaves enough room for the change of $`s`$ in the reduction to $`\varepsilon=1`$.

**(e) Corollaries.**
- $`\varrho_s(t)<\infty`$ by compactness of the orbit on $`[0,t]`$. With $`d_0=\varrho_s(t)+1`$, (0.3) is (0.4). This is legitimate because $`C_V`$ does not depend on $`d_0`$.
- (a): $`4\beta\le C_D\limsup\varrho_s(t)/t+\beta`$ gives $`\limsup\varrho_s(t)/t\ge3\beta/C_D>c_1`$. The times $`t_k`$ tend to infinity, because $`\varrho_s`$ is bounded on bounded intervals.
- (b): the order (first $`t\to\infty`$, then $`d\to\infty`$) is what the proof uses: $`\varrho_s(t)\le\max\{d,\varrho_s(\tau)\}`$.
- Corollary 1 is (0.3) with $`q=2`$, $`d_0=0`$. Negative times follow by complex conjugation.

**(f) Theorem 2.** (5.1) and (5.2) are correct. $`\eta(D(R+1)+1)\le1`$ holds. The drift balance is $`-v+\frac v4+\frac v2<0`$, so $`S(t)\le\frac53S(0)\le2S(0)`$. The first factor 2 comes from this, the second from $`F\ge\frac12`$ outside; so 4 and 4 are right. The weight is bounded, so no truncation and no moment is needed.

**(g) Section 6.**
- The equation for $`P_y`$, (6.2) and (6.3) are correct; the two squares do not contribute to $`\mathrm{Re}R_y`$.
- (6.4), (6.5), the case distinction at $`|\Delta_y|=1`$, and $`C=8e`$ are correct.
- For unbounded $`V`$ the mild solution, the equation at each site and the conservation of the norm are treated correctly.
- (a): $`𝔼|V_1-V_0|=\infty`$ by Fubini, then the law of large numbers for even and odd $`y`$.
- (b), $`a<1`$: Chernoff bound, Borel–Cantelli lemma over powers of 2, and $`A=|t|/\log\log|t|`$, which lies in $`[1,|t|]`$ for $`|t|\ge16`$. The exponents $`a`$ and $`1-a`$ are right.
- (b), $`a=1`$: comparison variables with tail $`c_1/\max\{v,v_1\}`$ and Chebyshev's inequality with $`\frac{96}{c_1}\frac An(\log A)^{-2}`$, which is summable over $`n\ge A`$ and then over $`A=2^m`$.
- $`\lambda`$ enters only through the factor $`1+|\varepsilon|+|\lambda|\nu^p`$, so every $`\lambda`$ is allowed. Only $`|V_y-V_{y-1}|`$ enters, so sign and one-sidedness of $`V`$ do not matter.
- *Comparison with Baldwin.* [Bal, (69)] and the three quotations are correct. $`\lambda|u|^{2p}`$ and its time derivative are bounded, so it is an admissible time-dependent field there. The note says correctly that the exponent for $`a<1`$ is not new.

**7.1.** The size of $`s_0`$ is right: for $`D=1`$, $`p_1=(e^{-2}/4)^{14}\approx2.6\cdot10^{-21}`$ forces $`R\gtrsim5\cdot10^{42}`$ with the written estimates, so $`\log\frac1{s_0}>10^{21}`$. The claim that a constant larger than 1, or a term like $`\log X_q(0)`$, is needed is also right.

**7.2.** I re-derived the counting argument. It is correct as an informal argument.

## 4. Attempts to break the theorems (h)

- **$`s`$ close to $`s_0`$.** $`s_0`$ is the minimum of finitely many thresholds that depend only on $`p,D,\rho`$ and (LOC), and every inequality holds for all smaller $`s`$. Nothing degenerates.
- **$`\lambda=0`$.** Then every $`s\le s_0`$ is allowed. The optimal $`s`$ gives a power of $`\log t`$, consistent with dynamical localization.
- **Very large $`q`$.** The factor $`q`$ is needed up to a logarithm: for $`u(0)=\delta_0`$ and a fixed small $`t>0`$, $`X_q(t)\ge cq/\log q`$ for large $`q`$, because $`|u(x,t)|`$ is about $`(|\varepsilon|t)^{|x|}/|x|!`$ far out. So the bound is not too strong.
- **$`d_0`$ of the size of the packet, or depending on $`u`$ and $`t`$.** Allowed, because the exceptional set and $`C_V`$ do not depend on $`d_0`$.
- **A large core that moves.** Once it leaves $`|x|<d_0`$, (0.2) fails and Theorem 1 says nothing. Corollary 2 is then the right statement, and its bound grows with the core.
- **$`D=2`$, channels of bad points.** Lemma 2 excludes them: every path from 0 to $`x`$ has at least $`(|x|-X_*)/50`$ good points.
- **Rare regions where $`V`$ is almost constant.** At distance $`X`$ they have length about $`(\log X)^{1-o(1)}`$, and a packet with outward momentum crosses them ballistically. If they are longer than the boxes, the points inside are bad and $`𝖳`$ does not change there; the factor $`C_D`$ covers this.
- **An external potential $`\Phi(x,t)`$ of size $`s^p`$ in place of $`\lambda|u|^{2p}`$.** Heuristically, driving with the frequencies $`E_i-E_l`$ gives linear growth with a slope of about the size $`s^p`$, so Theorem 1 should be false for it. The proof does not apply there: the antisymmetry survives, but $`\Phi`$ can contain these frequencies, and the second integration by parts in time would produce $`\partial_t\Phi`$, which is not small. So the proof uses the structure of the equation where it must. (`test_external_drive.py`: a resonant drive of size $`\delta`$ moves all the norm from one mode to another in a time of order $`1/\delta`$; a static one does not.)
- **Heavy tails of one sign, negative times, huge $`\lambda`$ in Theorem 3.** No problem.

## 5. Literature (i)

**Is one of the theorems already known?** I found no earlier bound of the moments for all times for the random equation with bounded $`V`$ and a nonlinearity that does not decay in space (arXiv and web searches up to December 2026).

- Bourgain–Wang 2007 needs a coefficient that decays like $`|j|^{-\tau}`$.
- The preprint of Cong and Shi (arXiv:2008.10171), which claimed more, was withdrawn on 6 March 2023, as the note says.
- Wang–Zhang, [CSZ], [CSW] and [MSWZ] are for finite times and vanishing hopping.
- [DHP] treats one bond with random constants. [DGHH] bounds the maximum, not the moments.
- A Zenodo preprint of 22 December 2026 (doi:10.5281/zenodo.25524527) treats only the linear, time-independent Anderson model, as far as its introduction shows.
- For Theorem 3, the exponent for $`a<1`$ follows from Baldwin's theorem, as the note says. I did not find elsewhere the rate for $`a=1`$, the general case $`𝔼|V_0|=\infty`$, the statement for all moments, or (6.1).

**"Nersesyan (long time localization …)".** I found no paper of this kind. The papers of V. Nersesyan that I found (Comm. Math. Phys. 290 (2009) 371–387; with Duca, arXiv:2101.12103) concern growth of Sobolev norms under random time-dependent forcing. They need not be cited.

**Quotations.** I compared the statements with the sources: [B06], [Bal], [BW], [CGK], [CSW], [CSZ], [DGHH], [DHP], [GYZ], [Huv], [LRZ], [LW], [MLL], [MSWZ], [Zh], arXiv:0805.3520, 0901.4951, 1909.07322, 2008.10171 and 2104.00968. Theorem numbers, hypotheses, literal quotations and dates are correct. In particular [MSWZ, Theorem 1.1] (factor 11, constant 6000, probability $`1-\epsilon^{\alpha/3}`$) and [CSW, Theorem 1.1] are described correctly.

**Is the credit fair?** Yes, apart from F1 and F2. The scheme and the antisymmetry are credited to [DGHH], [Huv] and [DHP], Minami's estimate to [CGK], and the exponent for $`a<1`$ to [Bal]. The list of what is new in 7.4 agrees with what I found.

## 6. Constants

The order of choice is $`D,p,\rho`$; then $`(C_{\rm loc},g)`$; then $`C_*`$ (with $`A=2D`$); then $`c_0`$; then the parameters as functions of $`s`$; then $`s_0`$; then $`c`$ and $`C_0`$; at the end $`C_V`$. $`p_D`$ depends only on $`D`$. No constant depends on a later one, and none depends on $`q,\lambda,d_0,u,t`$. In Theorem 3(b) $`C`$ may depend on the solution, and the statement says so.

## 7. Numerical tests (evidence, not proof; the scripts and logs are in `checks/moment-audit`)

- `test_lemma1.py` ($`D=1`$, $`p,K\in\{1,2\}`$) and `test_lemma1_D2.py` ($`D=2`$, $`n=81`$): the identity (2.10) holds up to rounding (residual at most $`3\cdot10^{-14}`$). Antisymmetry holds, and the resonant coefficients vanish, up to rounding. (2.2) holds in all runs with $`\Gamma\le\frac12`$.
- `test_lemma2.py` ($`D=2`$, box $`|x|\le150`$, dependent bad sets): (3.1)–(3.4) hold in all 16 runs. For a bad fraction up to 0.23, $`𝖳_0(x)\ge0.3|x|`$ for $`|x|\ge75`$; the proof needs $`|x|/50`$.
- `test_sections4_5.py` ($`D=1,2`$, arbitrary random active sets): (4.1) holds up to rounding for arbitrary weights. (4.4), for $`q`$ from 1 to 60, and (5.2) hold; the left side is at most 0.19 of the right side.
- `test_section6.py`: (6.2) holds up to rounding, and (6.3), (6.4) hold. In Remark (ii) the slope $`X_2(t)/t`$ agrees within 1.5 percent with $`\sqrt2\,|\varepsilon J_1(b/\Delta)|`$ for the driven case and with $`2\sqrt2\,\varepsilon^2/\Delta`$ for $`\Phi=0`$. The growth of $`T_A`$ is as in (6.7), (6.8).

## 8. Not checked

- The proofs of [V1] and [G] (as instructed).
- Papers that I could not open: Bourgain–Wang 2007, [FSW], and Fishman–Krivolapov–Soffer 2008. I know them only through the sources named above.
- Remark (ii) of Section 6 and Section 7.2 were checked as informal arguments, not turned into proofs.
