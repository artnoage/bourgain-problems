*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version of `NOTE-DUNFORD-PETTIS-PLANE.md`, Sections 0 to 7 with Section S, read as a whole. The findings are carried out in the published version: 1, 3 and 6 with the texts of the items Q-17, Q-18 and Q-16 of the authors' own list of corrections, for 2 the missing assertion was added to [R] as Lemma 1(iv), 5 is carried out with the text of `AUDIT-DUNFORD-PETTIS-PLANE-3.md`, where the same finding stands, and 4 as proposed here. Section 8 contains a second derivation of Lemma S1 and of (S1) to (S4). Proposition G, Lemma G1 and the quoted statements of [R] and [P] are taken as given; `AUDIT-DUNFORD-PETTIS-PLANE-1.md` and `AUDIT-DUNFORD-PETTIS-PLANE-2.md` are about [G], `AUDIT-PLANE-UNIFORM-MODULI-4.md` and `AUDIT-PLANE-UNIFORM-MODULI-5.md` about [R] and [P]. sha256 of the original report: d2630d1827d88e050d4c95a3dd6fb316ad6ea5e60e7dbe901b51e583ac67a522.*

# Audit, part 6: `NOTE-DUNFORD-PETTIS-PLANE.md`, read as a whole

(31 December 2026; auditor 6, an AI agent. Object: the audited version of [Q] = `NOTE-DUNFORD-PETTIS-PLANE.md`, sha256 `f7fb7551…`, with the audited versions of [G] = `NOTE-LAW-FOR-RARE-LABELS.md`, sha256 `ed39939d…`, [R] = `NOTE-REDUCTION-TO-ARCS.md`, [P] = `NOTE-PLANE-UNIFORM-MODULI.md`, [V] = `NOTE-FLOWS-ARBITRARY-SLICES.md` and [BOX] = `NOTE-LAW-IN-A-BOX.md`. All hashes agree with the values that were given to me. I also had a list of corrections that the authors had made before, with the items Q-1 to Q-18 and G-1 to G-6; the entries are called Q-1, Q-2, … as there. Numbers of formulas and lemmas are those of [Q].)

## 1. Result

**Verdict for the part as a whole: VALID WITH MINOR FIXES.** I found no gap. Theorem Q′ follows from Proposition G and Lemma G1 of [G] and from the quoted statements of [R] and [P]. I took these statements as given. I went through Sections 1–7 and S completely six times and derived every step again by hand. I also checked Section 0.

**Q-17 (the proof of (1.1) and (1.2)): checked. The finding is right, and the proof given there is correct and complete.** [R] states its formulas (3.1), (3.2) without a proof. I had missed this. My own working table said that "the proofs in [R] carry over": I had derived the bounds myself and had not noticed that the cited proof does not exist. After that I looked again at every place where [Q] cites a *proof* of another text (Section 7 below). There is one more imprecise citation of this kind, a trivial one (finding 2).

**The crux** (Theorem S, Lemma 5.1: from "most strands, without condition" to "every remaining strand point, under every condition $`i_k=i`$") is correct. Section 8 gives a second derivation of (S1)–(S4) with other tools.

| Statement of [Q] | Verdict | Remark |
|---|---|---|
| Lemma 0.1, Lemma 0.2 | VALID | |
| Theorem Q, deduction from Theorem Q′ | VALID | |
| Corollary Q, deduction from Theorem Q′ | VALID WITH MINOR FIXES | wording only: Q-6, Q-7, Q-8 |
| 1.2 with (1.1), (1.2) | VALID WITH MINOR FIXES | missing proof, supplied by Q-17 |
| Lemma 1.1 | VALID | |
| Proposition 1.2 | VALID WITH MINOR FIXES | one citation, finding 2 |
| 1.4, order and consistency of the parameters | VALID | |
| Lemmas S0, S1, (S.6), Lemmas S2, S3, S4 | VALID | |
| Theorem S, (S1)–(S5) | VALID | finding 4 is an optional clarification |
| (2.1)–(2.5), Lemmas 2.1, 2.2, 2.3 | VALID | definition of "slope": Q-3 |
| Lemma 3.1 | VALID | |
| 4.1, 4.2 (the laws), Lemmas 4.1, 4.2, (4.5), (4.6) | VALID | with the precisions Q-12, Q-15 |
| (5.1), Lemma 5.1 | VALID WITH MINOR FIXES | convention Q-18 |
| Proposition 5.2 | VALID | |
| Lemma 6.1 | VALID WITH MINOR FIXES | convention Q-18 |
| (6.1), (6.5), Lemma 6.2 | VALID | |
| Section 7: (P1), (P2), (P3), conclusion | VALID | |
| **Theorem Q′ (whole proof), and with it Theorem Q** | **VALID WITH MINOR FIXES** | given [G], [R], [P] |

Proposition G and Lemma G1 themselves are not judged here; they are the part of other auditors.

## 2. Findings

None of them changes a statement or a constant.

1. **1.2, formulas (1.1), (1.2)** (= Q-17). *Wrong:* the text cites proofs which do not exist in [R]. *How serious:* a missing proof of a few lines; the formulas are true. *Correction:* the text of Q-17. My check of it is in Section 3.
2. **Proof of Proposition 1.2**, "The arcs of a chain have the same length $`\rho`$, and two points of the chain have a distance at most $`4\rho`$ ([R], Lemma 1)". *Wrong:* this is not in the statement of [R], Lemma 1, only in its proof. *How serious:* trivial. *NEW:* "(proof of [R], Lemma 1: a chain is a single arc, or it consists of four arcs of equal length which form a closed polygon)". The distance is even at most $`2\rho`$.
3. **(G6) in 5.1 and (N3) in 6.2.** *Wrong:* they speak of $`\widehat W`$ and of (S5) in a square that may have no active points, hence no law. *How serious:* trivial. *Settled by Q-18.* I checked that nothing more is needed. In (G6), $`4\delta_j(x)\le\ell(P)`$ gives $`D(o)\le3\delta_j(x)<\ell(P)`$, so every $`o`$ in question is active. In Lemma 6.1, $`\rho_1\le\ell(P_0)`$, so every point to which (N3) is applied is active.
4. **(S5), Case A3** (optional). The step $`6\eta_S\rho_p/\theta_0\le\rho_p`$ needs $`\eta_S\le\theta_0/6`$. This is contained in $`\eta_S\le c\,\theta_0\eta`$ if $`c\le\frac16`$. *ADD* in (S5): "$`c\le\frac16`$".
5. **1.1**, "We omit the $`k`$ with $`c_k=0`$" (optional). *ADD:* "the other groups keep their numbers $`\eta_k`$". Reason: after a renumbering (0.2) would hold with other numbers.
6. **8.3**, source for $`W^{1,1}`$. *Settled by Q-16.*

*Remark, not a finding:* Proposition 1.2 uses $`\|y^J\|\le2\varepsilon_0`$ only in the mean over $`J`$.

## 3. The list of corrections of the authors

**Q-17, step by step.** $`-y^J`$ and $`y^J`$ together give a circulation, so it is a sum of weighted directed cycles, and the weight of an edge is the sum of the weights of the cycles through it.

* *Length of the cycles.* $`\sum_\Gamma w(\Gamma)L(\Gamma)=\sum_{\text{edges}}\text{weight}\cdot\text{length}\le\sum_kc_k+2\varepsilon_0\le\frac32`$, because $`\varepsilon_0\le\frac14`$.
* *(1.1).* By [R], Lemma 1(ii), the arcs cover every cycle exactly once up to finitely many points, in its orientation. So the total weight over a point of $`\sigma\in\Sigma_{i_k}`$ is $`c_k\pi_{i_k}(\sigma)`$, and $`A'(s)`$ is the direction of $`\sigma`$.
* *(1.2).* Part with the label $`\mu`$: edges $`\tau`$ at most $`2\varepsilon_0`$, additional segments at most $`2\varepsilon'\cdot\frac32`$. Total length: $`\frac32(1+2\varepsilon')\le\frac{15}8\le2`$, because $`\varepsilon'\le\frac18`$. Gaps: at most $`2\varepsilon'\cdot\frac32=3\varepsilon'`$ by [R], Lemma 1(iii).

A test with random weighted circulations agrees (Section 9, test 3).

**The other entries.**

* *Q-2:* noted that it is withdrawn. I made no claim about the page numbers, and I have not seen the paper.
* *Q-3, Q-4, Q-5:* right. For Q-4: $`K_2=\frac{100}{\varepsilon'\beta_1}`$ is needed in [P] only for its (4.7), Lemma 2.3 and the event Tr, which [Q] does not use.
* *Q-6:* right. $`\varphi\mapsto\mathrm{Re}\,\varphi`$ identifies $`(Z^*)_{ℝ}`$ with $`(Z_{ℝ})^*`$, so this can be iterated for all duals.
* *Q-7:* right. The continuous fields form a closed subspace, and the paragraph "Vector fields" proves exactly this statement.
* *Q-8:* right. Lemma 0.2(c) passes freedom from systems from $`Y`$ to $`X`$ for arbitrary Banach spaces.
* *Q-9:* right. I checked all places where $`V(Q)`$ occurs. It is a common number that cancels, or $`Q`$ is shown to be attached first.
* *Q-10:* right. $`1/\epsilon_2\ge2000K_6`$ is what gives $`c_\sigma s_{j-1}(x)\ge10K_6R`$ in the preparation.
* *Q-11, Q-12, Q-13:* right. *Q-14* is editorial.
* *Q-15:* right. A piece has length $`\le2K_A\beta_1h_0<h_1`$, because $`\beta_1<\frac12`$; an interval $`𝖨(p)`$ of another phase has length $`\ge2D(p)\ge h_1`$.
* *Q-16:* right, compared with both sources (p. 12 of Nazarov's notes; Theorem 1.2(ii) of arXiv:2612.15855v1). For $`n\ge3`$, $`\ell_2\to\ell_q`$, $`q>2`$, factors through $`W^{k,1}(𝕋^n)`$. The operator into $`\ell_q`$ is weakly compact and maps a weakly null sequence to vectors of norm 1, so the DPP fails. I did not check the proofs of the two sources.
* *Q-18:* right; it settles finding 3.
* *G-1 to G-5:* not my part, not checked. *G-6:* right, because $`\sum a_m^2\le(\sum|a_m|)^2`$.

## 4. (a) The logical skeleton: there is no circle

| Step | Object | Depends on | Does not depend on |
|---|---|---|---|
| 1 | $`\bar A,\hat A,A_2,A_3,A_0,K_2,c_D`$ | [G] with $`𝗌=1`$, $`f_*=0`$ | $`\delta`$ |
| 2 | $`\varepsilon',\varepsilon_0,\varkappa,\beta_0`$, then $`\theta_0,\beta_5,\beta`$ | $`\delta`$, step 1 | $`C_0`$, levels |
| 3 | $`K_A,\tau,C_0,\beta_1,K_0,\theta,K_3,K_4,K_6,\epsilon_2,m_0,K_7,K_8,\epsilon,K_9`$, then $`\eta,\kappa,\theta_3,\eta_S`$, then $`\nu_4,\nu_2,\nu_3`$, then $`(\eta_k)`$ | the preceding ones | the system |
| 4 | system: $`q,c_k,\pi_k,f_i,y_i`$; then $`h_0`$ | step 3 | |
| 5 | arcs of all $`J`$, $`\Lambda`$, $`r^*`$, $`𝒵`$, $`\lambda`$, $`\varpi_z`$ | step 4 | the random $`J`$ used later |
| 6 | $`𝒯_0,𝒯_1,𝒯,X_\times,𝒫`$ | step 5, probabilities over $`J`$ | $`J`$, $`\omega`$ |
| 7 | $`F_j`$, then $`s_j,D_j,\sigma_j,\delta_j`$ | $`B_1,\dots,B_{j-1}`$ | $`J`$, $`\omega`$ |
| 8 | squares $`𝒫_j,𝒬_j`$; the law in each $`P\in𝒫_j`$; admissibility, $`𝒩_{k,i},ℋ_{k,i},𝒜_*`$, Ref, $`\varphi_a`$ | step 7, $`\omega`$, probabilities over $`J`$ | $`J`$ |
| 9 | $`B_j=\{p\in F_j:ℙ_\omega(p\text{ not admissible})\le\nu_4\}`$ | step 8 for level $`j`$ | $`J`$, $`\omega`$ |
| 10 | $`K_p(J)`$, kept points, $`\widehat W`$, $`V`$, $`𝖴`$, good points, $`𝖦_J`$, $`𝖴_J`$ | all of this | |

The order is $`F_j\to`$ law of level $`j\to B_j\to F_{j+1}`$. The law of level $`j`$ enters level $`j+1`$ only through the deterministic set $`B_j`$. Lemma 3.1 holds for every choice $`B_j\subset F_j`$, so it needs nothing about the laws. In (4.6), $`V`$ on level $`j`$ uses $`V`$ on level $`j-1`$ only.

Which estimate is used under which probability:

| Estimate | Probability | Used for |
|---|---|---|
| (W0), (W3), (S2), (S3), (4.6), Proposition 5.2 | every $`J`$ (for kept or good points) | (P1), (P2) |
| (W1) | unconditional | Lemma S0 only |
| (W2) | $`ℙ^{k,i}`$, every $`(k,i)`$, at boundedly many places that depend on $`(k,i)`$ only | (S4), (S5) |
| Lemma 4.2 | unconditional in $`J`$, then Chebyshev in $`\omega`$, measured by $`\lambda`$ | points that are lost for all $`J`$ |
| $`𝒯_1`$, (2.5), (S1), (S4), (S5), Lemmas 5.1, 6.1 | $`ℙ^{k,i}`$, every $`(k,i)`$ | (P3) |

## 5. Six more points, (b) to (g)

**(b) The crux.**

* *Is the loss counted with $`\lambda`$?* Yes. Points outside of $`𝒯`$ or of $`\bigcup_jB_j`$ are lost for every $`J`$; their $`\lambda`$-measure is at most $`C\beta+\nu`$, and in (P3) they are integrated against $`d\lambda`$.
* *Is it multiplied by $`1/ℙ(i_k=i)`$?* No, at no place. $`\lambda`$ restricted to $`\{l(\zeta)=(k,i)\}`$ already contains the factor $`c_kℙ(i_k=i)`$, and Lemma 1.1 has the same factor on the other side. The only price is $`1/\varkappa`$.
* *What remains to be shown, and is shown:* for every remaining point and every $`(k,i)`$ the probability $`ℙ^{k,i}`$ of failure is at most $`32\theta+C\nu_4+\nu`$.
* *Why Theorem S is necessary.* (W1) does not exclude that $`W_J`$ is bad on all strands of the label $`i`$ as soon as $`i_k=i`$. In the mean over $`J`$ the measure of this bad set is only of the order $`\sum_kc_k\sum_iℙ(i_k=i)^2`$, and this is tiny, because (0.1) and (0.2) give $`\pi_k(i)\le\eta_k/\delta`$. Theorem S treats exactly these strands ($`p\in𝒩_{k,i}`$): there it uses $`W_{J\setminus k}`$, for which they are typical by (S.2), and a correction $`c_J(p)`$ from strands that are not exceptional for $`(k,i)`$.
* *Why the number $`q`$ of labels does not enter.* A union bound over the labels would give $`q\nu_3/\nu_2`$. Lemma S1 gives $`4\nu_3/\nu_2^2`$ by orthogonality.

**(c) (P2) in spite of the slope $`\hat A\theta_0`$.** It is within $`\beta_0`$, and $`\theta_0`$ is at our disposal. $`\hat A`$ depends only on $`\bar A`$, which is absolute. $`\theta_0\le\beta_0/(100\hat A)`$ is chosen before $`C_0`$ and all levels. The integral in (P2) is at most $`2(\eta_S+\hat A\theta_0+\sum_k\eta_k)`$, and $`2\hat A\theta_0\le\beta_0/50`$. There is no factor $`C_0`$, because only the last phase is differentiated: on each of the countably many sets $`𝖦'`$ the term $`V(Q_j(x(p)))`$ is constant. The own function $`f_i`$ may oscillate at will: $`c_J(p)`$ is a mean of values of $`𝖣_J`$ at reference points, where $`𝖣_J`$ is almost constant along the strand; laterally $`𝖣_J`$ has the Lipschitz constant $`2\bar A+1`$, and a strand moves laterally by at most $`2\theta_0|t-t'|`$.

**(d) (P1) for different labels, all scales, every $`J`$.** Correct.

* (S2) is a statement on all kept points of one law square, whatever their own labels are. If $`p,p'`$ have different exceptional labels, each of them is not exceptional for the label of the other one. So both have reference points at a distance of the order $`R`$, and both are compared with $`U_J(\hat x(p'))`$.
* Between the levels $`j`$ and $`j-1`$ only base points and flat places are used.
* $`\hat x(p)`$ against $`x(p)`$: (4.4) gives $`|\hat x(p)-x(p)|\le\beta_5D(p)`$, and (G7) the bound $`2D(p)`$ for $`f_J`$; both are $`\le2R`$.
* Transversal strands occur only when $`\sigma_j=c_DD_j`$ (Case I.2(ii)) or $`\sigma_{j-1}=c_DD_{j-1}`$ (Case III). Then the witnesses have phases which are long enough for Lemma 2.3.
* In Case I.1 the angle between the two points is automatically $`<\theta_0`$.

**(e) The final sum (P3).** The bound is $`C\beta+\nu+2C_0(32\theta+C\nu_4+\nu)+2m_0(\theta_1+\nu)`$. The conditions are $`C_0\theta\le c_0\beta_0`$, $`\nu_4\le c_0\beta_0/C_0`$, $`m_0\theta_1\le c_0\beta_0`$, $`\nu\le c_0\beta_0/(C_0+m_0)`$. $`C_0`$ depends on $`\varepsilon',\theta_0,K_A,\tau,\beta`$; $`m_0`$ on $`C_0,K_0,\epsilon_2`$. $`\theta,\theta_1,\nu_4,\nu`$ are chosen later. No circle.

**(f) Test cases.**

* *$`q=1`$.* Then $`c_1=1`$, and (0.3) says $`\|y_i\|\le\varepsilon_0<\delta`$, against (0.1); so there is no system, and the theorem is trivial. Theorem S can still be tested. $`ℙ^{1,i}(𝖲_J(p)^c)`$ is 0 or 1. If $`ℋ_{1,i}=\emptyset`$, then $`\widehat W=W_{(0)}`$ (label switched off), and $`f_i+W_{(0)}=U_{(0)}+f_i`$ is laterally $`(\bar A+1)`$-Lipschitz, as (S2) says.
* *Rare bumps on own strands.* $`W_J`$ must be nontrivial only where several labels of $`J`$ are active at the same place, and this is rare under every $`ℙ^{k,i}`$. On the bump of $`f_i`$, given $`i_k=i`$, the other labels are inactive with high probability, $`W_J`$ is almost constant there by (W2), and $`𝖴_J\approx f_i+\text{const}`$, as it must be. If $`W_J`$ is bad along these strands when $`i_k=i`$, they belong to $`𝒩_{k,i}`$, and $`\widehat W_J=W_{J\setminus k}+c_J`$ is used.
* *Lacunary oscillations at all scales.* Only a bounded number of places per point is used (five points in (G1), at most $`C`$ points in $`𝒪(p)`$, at most $`C_0`$ phases, at most $`m_0`$ exceptional scales), never all scales. The condition for all $`t'`$ in $`𝖲_J(p)`$ and $`𝖥_J(p)`$ comes from the maximal function in Lemma S0.
* *Strands of all lengths through one point.* This is controlled by Lemma 3.1(e), $`s_j(x(p))>0`$ on $`F_j`$. Base points with $`D\to0`$ near $`x(p)`$ are last phases with $`T=\ell_b\le T(p)`$; if they belonged to an earlier level, $`p`$ would belong to it, too.

**(g) Does the proof prove too much?** I found no conflict with known facts.

* *$`W^{1,1}`$ of the plane.* $`0\to N\to L^1(ℝ^2;ℝ^2)\toℱ(ℝ^2)\to0`$ is exact, where $`N`$ is the space of the divergence-free fields, isomorphic to $`\dot W^{1,1}(ℝ^2)`$ by a rotation. So $`\mathrm{Lip}_0(ℝ^2)=N^\perp\subset L^\infty`$, and $`N^*=L^\infty/\mathrm{Lip}_0(ℝ^2)`$. That $`N`$ and $`N^*`$ fail the DPP says nothing against the DPP of $`\mathrm{Lip}_0(ℝ^2)`$: $`\ell_2`$ is isomorphic to a subspace of $`L^1`$ and to a quotient of $`L^\infty`$.
* *The free space.* For $`y_k\inℱ(ℝ^2)`$ the statement for sequences is contained in the theorem of Mason. What is new is the finite form, with $`𝜼,\varepsilon_0`$ given before $`q`$.
* *Hilbert spaces.* Theorem Q′ implies that $`\mathrm{Lip}_0(ℝ^2)`$ has no uniformly complemented copies of $`\ell_2^n`$: these would give systems with $`\eta_k=N_k^{-1/2}`$, $`\varepsilon_0=q^{-1/2}`$. I know no fact against this. In $`\mathrm{Lip}_0(\ell_2^d)`$ the space $`\ell_2^d`$ is 1-complemented, so for $`ℝ^d`$ the constants must become worse with $`d`$. This is no conflict, because the proof uses $`d=2`$ in an essential way: one lateral dimension in [G], and curves of different directions which meet (Lemma 2.3).
* *Values in $`\ell_2`$.* $`f_i(x)=x_1e_i`$ gives systems with these numbers in $`\mathrm{Lip}_0(ℝ^2;\ell_2)`$, so the theorem is false there. The proof stops at the right places. (0.2) controls only single functionals, but (2.1), Lemma S0, (P2), Lemma G1 and (G.5) of [G] need $`𝔼|\partial f_{i_k}|\le\eta_k`$ at a point. For scalar functions $`\partial f_{i_k}(x)`$ is the value of one functional of norm 1; for $`\ell_2`$-valued functions $`𝔼\|\partial f_{i_k}(x)\|=\frac12`$. The step from $`y^J`$ to closed curves is scalar, too.

*A structural remark.* The trivial law $`W_J=-f_J+\text{const}`$ satisfies (W0), (W1), (W3), because $`𝔼|\partial_tf_J|^2\le C(\sum_k\eta_k^{1/2})^2`$ along strands. It fails only (W2). So (S1)–(S3) are true already for the trivial law. (W2) is used only for (S4) and (S5), that is, for the smallness and near constancy of $`\widehat W`$, which make it possible to pass from one square or scale to the next one. On the other hand, (W0), (W2), (W3) without (W1) are easy, too: clip $`\partial_yf_J`$ at every fixed $`t`$. So the strength of [G] lies in having (W1) and (W2) for the same function, and this is the place where an error in [G] would hurt [Q] most.

## 6. Six points that were given to all auditors

1. **Order of the choices.** Checked by hand, and by a computation in which every parameter is computed from the preceding ones only (test 1). No constant depends on $`q`$, $`c_k`$, $`\pi_k`$ or $`ℙ(i_k=i)`$. Sums over all labels that have to be estimated occur only in Lemma S0, Lemma 4.2, (2.1), (2.5), (n4), (G7), (P2), where they are controlled by $`\sum\eta_k`$ or $`\sum\eta_k^{1/2}`$, and in Lemma S1.
2. **Conditional probabilities.** See the second table in Section 4. "Does not depend on $`i_k`$" is right at all places: Lemma S0 and (2.1) (if the event fails, it fails with $`k_0=k`$), Lemma S1 ($`k'\ne k`$), (n4), (2.5), (G7). There is no hidden union over labels, over $`J`$, or over all scales. Unions are taken only over $`E\cup E'`$, $`𝒪(p)`$, $`\mathrm{Ref}(p)`$, the five points of (G1), the phases, and $`ℰ(\zeta)`$.
3. **Objects that must not depend on $`J`$ or $`\omega`$.** Not on $`J`$: strands, $`\lambda`$, $`r^*`$, $`\varpi_z`$, $`F_j`$, $`B_j`$, $`\sigma_j`$, $`\delta_j`$, and for fixed $`\omega`$ the squares, the data of the laws, $`𝒩_{k,i}`$, Ref, $`\varphi_a`$, $`o(Q)`$, $`E`$. Not on $`\omega`$: $`F_j`$, $`B_j`$, the witnesses. $`𝒪(p)`$ depends on $`𝒟_j'`$ only and admissibility on level $`j-1`$ on $`𝒟_{j-1}`$ only; these grids are independent, which Lemma 5.1 needs. The numbers $`v`$ in (S5) and Lemma 6.1 may depend on $`(J,\omega)`$; this is allowed.
4. **"For every $`J`$".** (S2), (S3) are proved for every $`J`$: kept points carry the needed events with them, also those of their reference points. Proposition 5.2 is a statement about good points for every $`(J,\omega)`$.
5. **Measurability.** Sufficient: countably many data, Borel sets in $`(t,D)`$, and the event $`𝒩'`$ at the end of S.5.
6. **Dangerous examples.** See (b) and (f). They are controlled by Lemma S1, by switching off the own label, and by Lemma 1.1.

## 7. The derivation, and the interfaces with the quoted texts

**Main steps with the numbers that I obtained.**

* *Proposition 1.2.* $`\frac\delta4\le\frac\delta{64}+\frac{6\delta}{400}+\frac\delta{128}+\frac\delta{32}<0.07\,\delta`$: contradiction.
* *Lemma S0.* The smallest interval that contains $`t,t',t''`$ has length $`\le\frac54\Delta`$. This gives the factor $`\frac45`$.
* *Lemma S2.* The quotient of the areas is at most $`4\cdot25^2=2500`$; the points $`z_a`$ lie within $`\frac73d(x)\le3d(x)`$.
* *Lemma S3.* In (o) the bound is $`(4\bar A+4)\|\hat x(z)-x'\|+2D(z)`$. In (b), if $`d>4m`$, the points $`z_a`$ lie within $`4d`$.
* *(S5).* A2: $`d(\hat x(p))\le8\rho`$, reference points within $`26\rho`$ of $`x_*`$, total error $`6c_1\eta\rho`$. A3: $`d(\hat x(p))\le2\rho_p`$, reference points within $`6\rho_p`$, lateral distance $`18\rho_p`$. B: the change of the weights, $`C\rho/d_*`$, times the oscillation $`4c_1\eta d_*`$ of $`𝖣_J`$ gives $`C\eta\rho`$.
* *Lemma 4.2.* In the other phases the $`s'`$ with $`|t(A(s'))-t_p|\le2D(p)`$ have a diameter $`\le CD(p)/\varepsilon'`$; then Vitali.
* *(5.1).* $`0.6\,\delta_j+2.4\,\delta_j=3\,\delta_j`$.
* *Proposition 5.2.* Case I.1: $`(2\hat A+4)R`$. I.2: $`\le5R`$ plus small terms. II(a): $`2\cdot5.1R+2\cdot9.6R=29.4R`$, so $`(12\hat A+30)R`$. II(b): $`\le3R`$. III: $`\le5R`$ plus small terms. All are $`\le A_2R`$.
* *Lemma 6.1.* (α): $`3\hat A+3+4\kappa`$. (β): $`D(o)\le\frac32\cdot60\rho=90\rho`$ if $`\ell(Q)<\rho`$, so $`90\hat A+1`$ plus small terms. All are $`\le A_3`$.
* *Lemma 6.2.* $`A_2+8A_3`$ and $`12A_3+2`$, both $`\le A_0`$.

**Interfaces.** I checked at the source that the statement says what is needed, and that its hypotheses hold here.

| Place in [Q] | Quoted | Result |
|---|---|---|
| 1.2 | [R], Lemma 1 | satisfied ($`\varepsilon'\le\frac18`$, closed polygons); see finding 2 |
| 1.2 | [R], (3.1), (3.2) | no proof in [R]; repaired by Q-17 |
| Lemma 2.1 | [P], Lemma 2.1; through it [R], Lemmas 1, 2 | proof exists and works for the new $`\theta_0`$; of the reduction it uses only (1.3) and the number of vertices; $`C_0`$ does not depend on $`\beta_1,h_0`$, and $`V_0`$ not on $`h_0`$ |
| (2.2) | [P], (2.3) | satisfied, needs $`12\tau K_A\le\theta_0\varepsilon'\beta_5/800`$ from 1.4 |
| Lemma 2.3 | [P], proof of Lemma 2.4, geometric part | proof exists; uses only (2.3) and an angle $`\ge\theta_0/2`$ |
| Lemma 3.1 | [P], Lemma 3.1 | proof exists and holds for arbitrary $`B_j\subset F_j`$ |
| 4.1 | [P], 4.1 | satisfied; $`\sigma_j`$ and $`\frac1{20}\delta_j`$ have Lipschitz constants $`\le\frac1{20}`$ |
| Lemma 4.1 | [P], Lemma 4.1(i) | proof exists and works for every $`K_2\ge2`$ |
| 6.1 | [P], 6.1 | proof exists; $`m_0`$ does not depend on $`K_7,K_8,\epsilon`$ |
| S.0, 4.2 | [G], Proposition G | satisfied: $`𝗌=1`$, $`f_*=0`$, $`c_1=1\ge2\theta_0`$, $`L=10\ell`$, strands defined on all of $`I_P`$, $`𝒲_P`$ finite with $`m_w>0`$, $`\sum\eta_k^{1/2}\le1`$, value 0 allowed as a label |
| (n4), (2.5) | [G], Lemma G1 | satisfied: functions defined on $`ℝ^2`$; the estimate for the index $`m`$ depends on the distribution of $`i_m`$ only |

## 8. Second derivation of the critical step

Notation of Section S. Fix $`(k,i)`$, $`i\ne0`$, and consider $`J`$ with $`i_k=i`$.

**8.1. Lemma S1 without Bessel's inequality.** Let $`\varphi=𝟏_{𝖲_J(p)^c}`$, $`X=\#K_p(J)`$, $`m=𝔼X`$. If $`k\in K_p(J)`$, then $`𝔼[\varphi|i_k] >\nu_2`$. So
```math
\nu_2m\le\sum_k𝔼[\varphi\,𝟏\{k\in K_p(J)\}]=𝔼[\varphi X]\le(𝔼\varphi)^{1/2}(𝔼X^2)^{1/2}\le\bigl(\nu_3(m+m^2)\bigr)^{1/2}.
```
The last step holds because $`X`$ is a sum of independent indicator functions. Hence $`\nu_2^2m\le\nu_3(1+m)`$, and $`m\le2\nu_3/\nu_2^2`$ if $`\nu_3\le\frac12\nu_2^2`$. For $`k'\ne k`$ the event $`k'\in K_p(J)`$ does not depend on $`i_k`$, so $`ℙ^{k,i}(K_p(J)\not\subset\{k\})\le m`$. The number $`q`$ does not occur.

**8.2. (S1)–(S4) with one reference point and McShane's extension, without a partition of unity.** Let $`\Lambda_0=4(\bar A+1)`$ and $`M=\frac12\eta\ell`$. Lemma S3(o) says: if $`𝖲_J(z),𝖲_{J\setminus k}(z)`$ occur, then $`|𝖣_J(\hat x(z))-𝖣_J(x')|\le\Lambda_0(\|\hat x(z)-x'\|+D(z))`$ for all $`x'`$. Let
```math
𝒢_J=\{z\inℋ_{k,i}:𝖲_J(z),\ 𝖲_{J\setminus k}(z)\text{ occur},\ |𝖣_J(\hat x(z))|\le M\},
```
```math
c_J(x)=\min\Bigl(M,\ \inf_{z\in𝒢_J}\bigl[𝖣_J(\hat x(z))+\Lambda_0(\|x-\hat x(z)\|+D(z))\bigr]\Bigr),\qquad c_J=0\ \text{ if }𝒢_J=\emptyset .
```

*For every $`J`$:* $`c_J`$ is $`\Lambda_0`$-Lipschitz for $`\|\cdot\|`$, $`|c_J|\le M`$, and for every $`z_0\in𝒢_J`$
```math
|c_J(x)-𝖣_J(\hat x(z_0))|\le\Lambda_0(\|x-\hat x(z_0)\|+D(z_0)).\qquad(*)
```
The upper bound is clear (take $`z=z_0`$). For the lower bound apply (o) to $`z_0`$ with $`x'=\hat x(z)`$ and use the triangle inequality. The minimum with $`M`$ does no harm, because $`|𝖣_J(\hat x(z_0))|\le M`$.

*Reference point and kept points.* For $`p\in𝒩_{k,i}\setminus𝒜_*`$ with $`ℋ_{k,i}\ne\emptyset`$ we have $`r(p)>0`$ by (S.6). Fix one $`z(p)\inℋ_{k,i}`$, by a rule as in S.2 and independent of $`J`$, with $`\max(\|\hat x(p)-\hat x(z(p))\|,D(z(p)))\le2r(p)`$. In case (ii) call $`p`$ kept if $`𝖥_J(p)`$ and $`𝖲_{J\setminus k}(p)`$ occur, $`K_p(J)=\{k\}`$, and $`z(p)\in𝒢_J`$ (no condition on $`z(p)`$ if $`ℋ_{k,i}=\emptyset`$). Let $`\widehat W_J(p)=W_{J\setminus k}(\hat x(p))+c_J(\hat x(p))`$.

* *(S1).* Besides the terms of [Q] we need $`|𝖣_J(\hat x(z(p)))|\le M`$. By (W3), (W2) and the two events at $`z(p)`$ it is at most $`\frac\eta5\ell+20\eta_S\ell`$, except with $`ℙ^{k,i}`$-probability $`C\varepsilon_*/\eta`$. So the failure probability is at most $`C(\nu_2+\nu_3\nu_2^{-2}+\varepsilon_*/\eta)`$, for every $`(k,i)`$.
* *(S2).* Call $`p`$ near if $`K_p(J)=\emptyset`$ or $`r(p)\le2R`$. If $`p`$ is near and exceptional for $`k`$, then (\*) and (o) with $`z_0=z(p)`$ give $`|c_J(\hat x(p))-𝖣_J(\hat x(p'))|\le18\Lambda_0R`$. So $`f_J(\hat x(p))+\widehat W_J(p)`$ differs from $`U_J(\hat x(p'))`$ by at most $`C(\bar A+1)R`$. If $`p`$ is not near, then $`d_{k,i}(\hat x(p))>2R`$, hence $`p'\in𝒩_{k,i}`$ and $`K_{p'}(J)=\{k\}`$; then $`|c_J(\hat x(p))-c_J(\hat x(p'))|\le1.01\Lambda_0R`$ by the Lipschitz property.
* *(S3).* The slope is at most $`\eta_S+3\theta_0\Lambda_0`$, since $`\|\hat x(p)-\hat x(p')\|\le3\theta_0|t-t'|`$ on one strand.
* *(S4).* $`|c_J|\le M`$ always, and $`|W_{J\setminus k}(\hat x(p))|\le\frac\eta5\ell`$ except with probability $`C\varepsilon_*/\eta`$.

**8.3. What this variant does not give.** In Case B of (S5), $`c_J`$ is only known to be $`\Lambda_0`$-Lipschitz, so its oscillation on the disc of radius $`\rho`$ is bounded by $`C\Lambda_0\rho`$, not by $`\eta\rho`$. The factor $`\eta`$ is necessary in Case II(b) of Proposition 5.2 (distances up to $`K_3R`$) and in Lemma 6.1(β) (distances up to $`10K_7\rho`$), because $`A_2`$ and $`A_3`$ must not depend on $`K_3,K_7`$. The weighted mean of [Q] gains the factor $`\rho/d_*`$ there; this is what the partition of unity is for. For (S5) I have no second proof, but I derived the proof of [Q] again, line by line; it is correct.

## 9. Tests by computer

These tests prove nothing. They check the book-keeping. The scripts and logs are in `checks/dunford-pettis-plane-6`.

1. **Parameters** (`test_parameters.py`). All parameters are computed in the order of 1.4, each from the preceding ones; then 54 inequalities which I used in Sections 1–7 and S are checked, for 24 sets of $`(\delta,C_*,\bar A,C)`$ with $`\delta\in\{1,0.1,0.001\}`$, $`C_*\in\{1,10^4\}`$, $`\bar A\in\{1,10^3\}`$, $`C\in\{10,10^5\}`$. No violation.
2. **Theorem S, (S2) and (S3)** (`test_theorem_S.py`). Complete enumeration of $`J`$ for $`q=1,2,3`$ with 12, 7, 4 values per label; the literal definitions of Section S; artificial functions $`W_J`$ that satisfy only (W0) and are bad on the strands of their own label; $`\nu_2=\frac12`$, $`\nu_3=\frac14`$, so that all cases occur. The numbers are maxima over 4 random configurations.

| $`q`$ | kept points (of these: case (ii)) | (S2): difference, divided by $`(\bar A+1)R`$ | (S3): slope, divided by $`\theta_0(\bar A+1)`$ | the same for the variant of 8.2 |
|---|---|---|---|---|
| 1 | 148707 (27913) | 1.69 | 5.35 | 8.05; 11.89 |
| 2 | 313959 (70431) | 1.23 | 3.24 | 7.88; 12.03 |
| 3 | 400641 (54534) | 0.29 | 1.61 | 7.97; 11.52 |

   If the conditions at the reference points are dropped, (S3) grows to 30.4 ($`q=2`$) and 12.8 ($`q=3`$); so the test can detect an error of this kind (for $`q=1`$ these conditions are satisfied automatically). For the trivial law $`W_J=-f_J`$ the numbers for [Q] are at most 0.57 and 0.67, in agreement with the structural remark in Section 5.
3. **Cycles and chains, (1.1), (1.2)** (`test_cycles_Q17.py`). The cutting procedure of [R], Lemma 1, for 267 cycles of 40 random weighted circulations (2235 chains). (1.1) holds up to rounding errors ($`7\cdot10^{-16}`$). The additional segments and the gaps are at most 0.41 of their bound, the $`\mu`$-part 0.83, the total length 0.91. The arcs of a chain have equal length, and the largest distance in a chain is $`2.0\rho`$.

## 10. What I did not check

* The proofs in [G], Sections 4 to 11 (I read Sections 0 to 3 critically and found them correct), and [V], [BOX]. My verdict depends on (W0)–(W3) and Lemma G1.
* The proofs in [R] and [P], except those on which [Q] relies as proofs (Section 7).
* The paper of Bourgain, and its page numbers.
* Literature that I used only for comparison; I read the statements, not the proofs: F. Mason, arXiv:2609.28842v1 (23 September 2026), Theorem 1, Corollary 2, Proposition 6; F. Nazarov, lecture notes *Absence of the Dunford-Pettis property for $`\dot W^{1,1}(\Omega)`$ and $`\dot{BV}(\Omega)`$ in dimensions > 1* (September 2026), p. 12; J. Pham, arXiv:2612.15855v1 (9 December 2026), Theorems 1.1 and 1.2. The citations of Mason in 0.1 and 8.3 of [Q] are accurate for its first version (v1).
* I did not look at reports of other readers.
